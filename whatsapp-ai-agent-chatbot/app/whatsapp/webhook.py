from fastapi import FastAPI, Request, Response, HTTPException, Query
from pydantic import BaseModel
import asyncio
from app.config import settings
from app.utils.logger import logger
from app.whatsapp.handler import message_handler
from app.whatsapp.meta_client import meta_client

app = FastAPI(
    title=f"{settings.BOT_NAME} - Meta Cloud API Server",
    description="Official Meta WhatsApp Cloud API Webhook and Local REST Testing API"
)

class ChatRequest(BaseModel):
    sender: str = "1234567890"
    message: str

@app.get("/")
async def root():
    return {
        "bot": settings.BOT_NAME,
        "status": "online",
        "provider": "Meta WhatsApp Cloud API",
        "default_model": settings.DEFAULT_MODEL,
        "docs_url": "/docs"
    }

@app.get("/webhook")
async def verify_webhook(
    mode: str = Query(None, alias="hub.mode"),
    token: str = Query(None, alias="hub.verify_token"),
    challenge: str = Query(None, alias="hub.challenge")
):
    """
    Meta Webhook Verification endpoint.
    Meta Developer Portal sends GET request to verify Webhook URL.
    """
    if mode is None and token is None:
        return {
            "status": "active",
            "message": "Meta Webhook Verification Endpoint is online. Pass hub.mode, hub.verify_token, and hub.challenge for Meta verification."
        }

    logger.info(f"Webhook Verification Attempt: mode={mode}, token={token}")
    if mode == "subscribe" and token == settings.META_VERIFY_TOKEN:
        logger.info("Webhook Verification Success!")
        return Response(content=challenge, media_type="text/plain")
    else:
        logger.error("Webhook Verification Failed: Token mismatch.")
        raise HTTPException(status_code=403, detail="Verification token mismatch")

@app.post("/webhook")
async def receive_webhook(request: Request):
    """
    Meta Webhook Listener endpoint for incoming WhatsApp messages.
    """
    try:
        body = await request.json()
    except Exception as e:
        logger.error(f"Invalid JSON payload: {e}")
        return {"status": "error"}

    # Process Meta WhatsApp Inbound Message Event
    try:
        entries = body.get("entry", [])
        for entry in entries:
            changes = entry.get("changes", [])
            for change in changes:
                value = change.get("value", {})
                messages = value.get("messages", [])
                for message in messages:
                    sender_id = message.get("from") # Phone number
                    msg_type = message.get("type")
                    text_content = ""

                    if msg_type == "text":
                        text_content = message.get("text", {}).get("body", "")
                    elif msg_type == "interactive":
                        interactive = message.get("interactive", {})
                        if interactive.get("type") == "button_reply":
                            text_content = interactive.get("button_reply", {}).get("title", "")
                        elif interactive.get("type") == "list_reply":
                            text_content = interactive.get("list_reply", {}).get("title", "")

                    if sender_id and text_content:
                        asyncio.create_task(
                            message_handler.handle_incoming_message(
                                client=meta_client,
                                msg_data={
                                    "sender": sender_id,
                                    "text": text_content,
                                    "has_image": False,
                                    "has_audio": False
                                }
                            )
                        )

    except Exception as e:
        logger.error(f"Error processing Meta webhook payload: {e}", exc_info=True)

    return {"status": "success"}

@app.post("/api/chat")
@app.post("/chat")
async def local_chat_endpoint(chat_data: ChatRequest):
    """
    Direct REST API endpoint for local testing and debugging.
    Send JSON: {"sender": "1234567890", "message": "!gemini hello"}
    """
    asyncio.create_task(
        message_handler.handle_incoming_message(
            client=meta_client,
            msg_data={
                "sender": chat_data.sender,
                "text": chat_data.message,
                "has_image": False,
                "has_audio": False
            }
        )
    )
    return {
        "status": "processed",
        "sender": chat_data.sender,
        "message": chat_data.message
    }
