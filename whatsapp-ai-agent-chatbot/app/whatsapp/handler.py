import asyncio
from typing import Dict, Any, Optional
from app.config import settings
from app.utils.logger import logger
from app.utils.helpers import extract_command_and_prompt, clean_phone_number
from app.core.memory import memory_manager
from app.core.rate_limiter import rate_limiter
from app.core.access_control import access_control
from app.services.ai.gemini_provider import GeminiProvider
from app.services.ai.openai_provider import OpenAIProvider
from app.services.ai.ollama_provider import OllamaProvider
from app.services.ai.image_provider import ImageProvider
from app.services.audio.voice_processor import voice_processor

class MessageHandler:
    def __init__(self):
        self.gemini = GeminiProvider()
        self.openai = OpenAIProvider()
        self.ollama = OllamaProvider()
        self.image_provider = ImageProvider()

    async def handle_incoming_message(self, client: Any, msg_data: Dict[str, Any]):
        """
        Main Controller for all incoming WhatsApp messages.
        Handles text, audio, image prompts, commands, memory, and rate limiting.
        """
        sender_jid = msg_data.get("sender", "")
        text = msg_data.get("text", "").strip()
        has_image = msg_data.get("has_image", False)
        image_bytes = msg_data.get("image_bytes", None)
        has_audio = msg_data.get("has_audio", False)
        audio_bytes = msg_data.get("audio_bytes", None)

        clean_sender = clean_phone_number(sender_jid)
        logger.info(f"Received message from {clean_sender}: {text[:50] if text else '[Media]'}")

        # 1. Check Access Control (Whitelist & Admins)
        if not access_control.is_allowed(sender_jid):
            logger.warning(f"Access denied for {clean_sender}")
            return

        # 2. Check Rate Limiter
        if not rate_limiter.is_allowed(sender_jid):
            wait_time = rate_limiter.remaining_time(sender_jid)
            reply = f"⚠️ تم تجاوز حد الطلبات المسموح! يرجى الانتظار {wait_time} ثواني ثم إعادة المحاولة."
            await self._send_reply(client, sender_jid, reply)
            return

        # 3. Handle Voice Messages (Audio STT)
        if has_audio and audio_bytes:
            await self._send_reply(client, sender_jid, "🎧 جاري تفريغ الملاحظة الصوتية والاستجابة...")
            transcribed_text = await voice_processor.transcribe_audio_bytes(audio_bytes)
            if transcribed_text:
                text = transcribed_text
                await self._send_reply(client, sender_jid, f"📝 النص المفرغ: \"{text}\"")
            else:
                await self._send_reply(client, sender_jid, "❌ تعذر تفريغ الرسالة الصوتية.")
                return

        # 4. Extract Commands & Prefixes
        command, prompt = extract_command_and_prompt(text, settings.DEFAULT_PREFIX)

        # 5. Handle System & Admin Commands
        if command:
            if command == "reset" or command == "clear":
                memory_manager.clear(sender_jid)
                await self._send_reply(client, sender_jid, "🧹 تم مسح سجل وإعادة ضبط ذاكرة المحادثة بنجاح.")
                return

            elif command == "help":
                help_text = (
                    "🤖 *أوامر بوت الذكاء الاصطناعي*\n\n"
                    "• `!gemini <نص>`: المحادثة عبر Google Gemini.\n"
                    "• `!chatgpt <نص>`: المحادثة عبر ChatGPT (OpenAI).\n"
                    "• `!dalle <وصف>`: توليد صورة عبر DALL-E 3.\n"
                    "• `!stability <وصف>`: توليد صورة عبر Stability AI.\n"
                    "• `!ollama <نص>`: استخدام نموذج Ollama المحلي.\n"
                    "• `!reset`: مسح ذاكرة المحادثة وإعادة الضبط.\n"
                    "• `!help`: عرض قائمة الأوامر.\n"
                )
                await self._send_reply(client, sender_jid, help_text)
                return

            elif command == "whitelist" and access_control.is_admin(sender_jid):
                parts = prompt.split()
                if len(parts) >= 2 and parts[0] == "add":
                    access_control.add_to_whitelist(parts[1])
                    await self._send_reply(client, sender_jid, f"✅ تم إضافة الرقم {parts[1]} للقائمة البيضاء.")
                    return

        # 6. Route to Appropriate AI Model
        model_name = command if command in ["gemini", "chatgpt", "ollama", "dalle", "stability"] else settings.DEFAULT_MODEL

        # Add user prompt to memory if text
        if prompt and model_name not in ["dalle", "stability"]:
            memory_manager.add_user_message(sender_jid, prompt)

        context_history = memory_manager.get_formatted_context(sender_jid)

        # Process Request
        response_text = ""
        image_response = None

        if has_image and image_bytes:
            await self._send_reply(client, sender_jid, "🔍 جاري تحليل الصورة بالذكاء الاصطناعي...")
            if model_name == "chatgpt":
                response_text = await self.openai.generate_vision_response(prompt, image_bytes)
            else:
                response_text = await self.gemini.generate_vision_response(prompt, image_bytes)

        elif model_name == "dalle":
            await self._send_reply(client, sender_jid, "🎨 جاري رسم وتوليد الصورة عبر DALL-E 3...")
            img_url = await self.openai.generate_dalle_image(prompt)
            if img_url:
                await self._send_reply(client, sender_jid, f"🖼️ تم توليد الصورة بنجاح:\n{img_url}")
                return
            else:
                response_text = "❌ تعذر توليد الصورة عبر DALL-E."

        elif model_name == "stability":
            await self._send_reply(client, sender_jid, "🎨 جاري رسم الصورة عبر Stability AI...")
            img_bytes = await self.image_provider.generate_stability_image(prompt)
            if img_bytes:
                await self._send_media(client, sender_jid, img_bytes, "generated_image.png")
                return
            else:
                response_text = "❌ تعذر توليد الصورة عبر Stability AI."

        elif model_name == "chatgpt":
            response_text = await self.openai.generate_response(prompt, history=context_history)

        elif model_name == "ollama":
            response_text = await self.ollama.generate_response(prompt, history=context_history)

        else: # Default Gemini
            response_text = await self.gemini.generate_response(prompt, history=context_history)

        # Save assistant response to memory
        if response_text:
            memory_manager.add_assistant_message(sender_jid, response_text)
            await self._send_reply(client, sender_jid, response_text)

    async def _send_reply(self, client: Any, sender_jid: str, text: str):
        """Sends text message reply to WhatsApp client."""
        logger.info(f"Replying to {clean_phone_number(sender_jid)}: {text[:60]}")
        if hasattr(client, "send_message"):
            await client.send_message(sender_jid, text)
        else:
            print(f"[{clean_phone_number(sender_jid)} Bot Reply]:\n{text}\n")

    async def _send_media(self, client: Any, sender_jid: str, media_bytes: bytes, filename: str):
        """Sends media message reply to WhatsApp client."""
        logger.info(f"Sending media to {clean_phone_number(sender_jid)}")
        if hasattr(client, "send_media"):
            await client.send_media(sender_jid, media_bytes, filename)
        else:
            print(f"[{clean_phone_number(sender_jid)} Sent Media File: {filename}]\n")

message_handler = MessageHandler()
