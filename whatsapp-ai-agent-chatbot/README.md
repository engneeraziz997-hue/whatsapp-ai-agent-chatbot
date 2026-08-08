<div align="center">

# 🤖 WhatsApp AI Agent Chatbot (Meta Cloud API - Python)

### بوت واتساب رسمى عبر Meta WhatsApp Cloud API | متعدد النماذج | ذاكرة محادثة | FastAPI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Meta WhatsApp API](https://img.shields.io/badge/Meta-WhatsApp%20Cloud%20API-0080FF.svg?logo=meta&logoColor=white)](https://developers.facebook.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[المميزات](#-الميزات-الرئيسية) • [إعداد Meta Developer](#-إعداد-حساب-meta-developer) • [طريقة التثبيت](#-طريقة-التثبيت-والتشغيل) • [جدول الأوامر](#-جدول-الأوامر-والاستخدام) • [الترخيص](#-الترخيص)

</div>

---

## 📖 عن المشروع (About The Project)

مشروع **WhatsApp AI Agent Chatbot** هو تطبيق بوت واتساب رسمي يعتمد على **Meta WhatsApp Cloud API (الواجهة الرسمية المعتمدة من شركة مِيتا)** ومبني بلغة **بايثون (Python 3.10+)** مع **FastAPI**.

### 💡 لماذا Meta Cloud API؟
* 🟢 **رسمي 100% ومضمون:** لا يوجد أي خطر للحظر أو استعادة الجلسات، لأنه يعمل عبر الواجهة الرسمية من Meta.
* ⚡ **استقرار وسرعة فائقة:** يعتمد على Webhooks و REST APIs بدون محاكاة متصفحات أو بروتوكولات غير رسمية.

---

## 🌟 الميزات الرئيسية (Key Features)

| الميزة | الشرح |
| :--- | :--- |
| 🌐 **FastAPI Webhook Server** | سيرفر سري في بايثون لاستقبال والتحقق من رسائل Meta أوتوماتيكياً عبر الـ Webhook. |
| 🧠 **ذاكرة سياق المحادثة** | حفظ تاريخ وسياق الحوار لكل رقم مستخدم لتقديم إجابات مترابطة مع إمكانية مسح الذاكرة بـ `!reset`. |
| 🛡️ **نظام الحماية من السبام** | تقنية Sliding Window Rate Limiting لتحديد أقصى عدد طلبات بالدقيقة لكل مستخدم وحماية رصيد API. |
| 🔒 **القائمة البيضاء والأدمن** | دعم نمط Whitelist المقتصر على الأرقام المصرحة والتحكم بالأوامر الإدارية لـ Admins. |
| 🤖 **تعدد المزودين** | دعم Google Gemini, OpenAI GPT-4o, DALL-E 3, Ollama, و Stability AI. |

---

## 🛠️ إعداد حساب Meta Developer (Meta Setup Guide)

1. **إنشاء تطبيق على Meta:**
   * اذهب إلى [Meta Developer Portal](https://developers.facebook.com/).
   * اضغط على **Create App** واختر نوع التطبيق **Business** أو **Other**.
   * أضف منتج **WhatsApp** إلى التطبيق.

2. **الحصول على المعرفات والمفاتيح:**
   * **Phone Number ID**: معرف رقم الهاتف الخاص بك في شاشة إعدادات WhatsApp API.
   * **Permanent Access Token**: رميز الوصول الدائم (System User Token).
   * **Webhook Verify Token**: رمز التحقق الخاص بك (مثلاً: `my_meta_webhook_secret`).

3. **إعداد الـ Webhook في Meta:**
   * في لوحة تحكم Meta -> WhatsApp -> Configuration -> Webhook:
   * **Callback URL**: رابط سيرفرك المباشر (مثلاً `https://your-domain.com/webhook` أو عبر `ngrok`).
   * **Verify Token**: الرمز المحدد في ملف `.env`.
   * اشترك في حدث `messages`.

---

## 🚀 طريقة التثبيت والتشغيل (Quick Start)

### 1️⃣ تثبيت الاعتماديات:
```bash
git clone https://github.com/YOUR_USERNAME/whatsapp-ai-agent-chatbot.git
cd whatsapp-ai-agent-chatbot
pip install -r requirements.txt
```

### 2️⃣ إعداد المتغيرات البيئية (`.env`):
قم بنسخ `.env.example` إلى `.env` وضبط المفاتيح:
```bash
cp .env.example .env
```
افتح `.env` وأضف مفاتيح Meta و AI:
```env
META_PHONE_NUMBER_ID="your_phone_number_id"
META_ACCESS_TOKEN="your_meta_token"
META_VERIFY_TOKEN="my_meta_webhook_secret"

GEMINI_API_KEY="AIzaSy..."
OPENAI_API_KEY="sk-proj-..."
DEFAULT_MODEL="gemini"
```

### 3️⃣ تشغيل السيرفر:
```bash
python main.py
```
سيعمل السيرفر فوراً على المنفذ `8000` باستجابة جاهزة للـ Webhook!

---

## 🎮 جدول الأوامر (Commands)

| الأمر | الوصف | مثال |
| :--- | :--- | :--- |
| `!gemini` | المحادثة مع نموذج Google Gemini 1.5 | `!gemini ما هي أحدث اكتشافات الفضاء؟` |
| `!chatgpt` | المحادثة مع نموذج OpenAI GPT-4o | `!chatgpt اكتب كود بايثون لفرز قائمة` |
| `!dalle` | توليد ورسم صورة بدقة عالية عبر DALL-E 3 | `!dalle قطة ترتدي نظارة شمسية` |
| `!stability` | توليد صورة فنية عبر Stability AI | `!stability لوحة زيتية لشروق الشمس` |
| `!ollama` | التحدث مع النموذج المحلي أوفلاين | `!ollama أشرح لي مفهوم الخوارزمية` |
| `!reset` | مسح ذاكرة وسياق المحادثة الجارية | `!reset` |
| `!help` | عرض قائمة الأوامر المتاحة | `!help` |

---

## 📄 الترخيص (License)
MIT License - مشروع مفتوح المصدر للتطوير والاستخدام الحر.
