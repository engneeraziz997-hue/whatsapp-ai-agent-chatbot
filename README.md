# 🤖 WhatsApp AI Agent Chatbot

### Official WhatsApp Business Integration via Meta Cloud API | Multi-Model AI | Conversation Memory | FastAPI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Meta WhatsApp API](https://img.shields.io/badge/Meta-WhatsApp%20Cloud%20API-0080FF.svg?logo=meta&logoColor=white)](https://developers.facebook.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Features** · **Meta Developer Setup** · **Installation** · **Commands** · **License**

---

## 📖 About The Project

**WhatsApp AI Agent Chatbot** is an AI-powered WhatsApp automation application built with **Python 3.10+** and **FastAPI**, using the official **Meta WhatsApp Cloud API** to receive and send WhatsApp messages through Meta's supported business messaging infrastructure.

The chatbot integrates multiple AI providers and models, supports conversation context management, and provides configurable access controls and rate limiting to deliver an interactive and manageable AI-powered messaging experience.

### 💡 Why Meta WhatsApp Cloud API?

- 🟢 **Official API Integration:** Uses Meta's official WhatsApp Business API infrastructure rather than unofficial WhatsApp automation libraries or browser-based session emulation.
- ⚡ **Reliable Communication:** Uses Webhooks and REST APIs for structured message delivery and event handling.
- 🔐 **Business-Oriented Integration:** Supports an official integration model designed for WhatsApp Business messaging workflows.

---

## 🌟 Key Features

| Feature | Description |
|---|---|
| 🌐 **FastAPI Webhook Server** | A Python-based server that receives and processes incoming WhatsApp messages through Meta Webhooks, including webhook verification. |
| 🧠 **Conversation Context Memory** | Maintains conversation history and context separately for each user phone number, enabling more coherent multi-turn interactions. Users can clear their conversation memory using `!reset`. |
| 🛡️ **Spam & Rate Limiting Protection** | Implements a Sliding Window Rate Limiting mechanism to control the maximum number of requests per user within a defined time window and reduce unnecessary API consumption. |
| 🔒 **Whitelist & Admin Controls** | Supports restricted-access mode through an authorized phone-number whitelist, along with administrative command permissions. |
| 🤖 **Multi-Provider AI Integration** | Supports multiple AI services and models, including Google Gemini, OpenAI GPT-4o, DALL·E 3, Ollama, and Stability AI. |

---

## 🛠️ Meta Developer Account Setup

Follow these steps to configure the official WhatsApp Cloud API integration.

### 1. Create a Meta Developer Application

1. Visit the [Meta for Developers Portal](https://developers.facebook.com/).
2. Sign in using your Meta developer account.
3. Select **Create App**.
4. Choose the appropriate application type, such as **Business**, according to the available setup options.
5. Add the **WhatsApp** product to your application.

### 2. Obtain API Credentials and Identifiers

You will need the following configuration values:

| Credential | Description |
|---|---|
| `META_PHONE_NUMBER_ID` | The unique Phone Number ID associated with your WhatsApp Business API phone number. |
| `META_ACCESS_TOKEN` | A Meta access token, preferably a properly configured System User token for long-term server-side integration. |
| `META_VERIFY_TOKEN` | A custom verification string used to validate incoming webhook subscription requests. |

Example webhook verification token:

```text
my_meta_webhook_secret
```

### 3. Configure the Meta Webhook

Navigate to:

**Meta Developer Dashboard → WhatsApp → Configuration → Webhooks**

Configure the following settings:

- **Callback URL:** Your publicly accessible webhook endpoint.

  Example:

  ```text
  https://your-domain.com/webhook
  ```

  During local development, you can expose your local server using a tunneling service such as ngrok.

- **Verify Token:** Enter the same value configured in your `.env` file as `META_VERIFY_TOKEN`.
- **Webhook Subscription:** Subscribe to the `messages` field to receive incoming WhatsApp message events.

Make sure your webhook endpoint is publicly accessible over HTTPS when deploying the application.

---

## 🚀 Installation & Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/engneeraziz997-hue/whatsapp-ai-agent-chatbot.git

cd whatsapp-ai-agent-chatbot
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy the example environment configuration file:

```bash
cp .env.example .env
```

Open `.env` and configure your Meta and AI provider credentials:

```env
# Meta WhatsApp Cloud API
META_PHONE_NUMBER_ID="your_phone_number_id"
META_ACCESS_TOKEN="your_meta_access_token"
META_VERIFY_TOKEN="my_meta_webhook_secret"

# AI Provider Credentials
GEMINI_API_KEY="your_gemini_api_key"
OPENAI_API_KEY="your_openai_api_key"

# Default AI Model
DEFAULT_MODEL="gemini"
```

**Security Notice:**

- Never commit your `.env` file to a public GitHub repository.
- Add `.env` to `.gitignore`.
- Use secure environment variables in production deployments.
- Keep API tokens and credentials private.
- Use appropriately scoped and managed Meta access tokens.

### 4. Start the Application

Run the application using:

```bash
python main.py
```

The FastAPI server will start on port `8000`, assuming the application is configured with that port.

The webhook endpoint should then be available at the configured application route.

---

## 🎮 Available Commands & Usage

The chatbot supports command-based model selection and conversation management.

| Command | Description | Example |
|---|---|---|
| `!gemini` | Interact with Google Gemini 1.5. | `!gemini What are the latest discoveries in space?` |
| `!chatgpt` | Interact with OpenAI GPT-4o. | `!chatgpt Write Python code to sort a list.` |
| `!dalle` | Generate images using DALL·E 3. | `!dalle A cat wearing sunglasses.` |
| `!stability` | Generate artistic images using Stability AI. | `!stability An oil painting of a sunrise.` |
| `!ollama` | Interact with a locally hosted AI model through Ollama. | `!ollama Explain the concept of algorithms.` |
| `!reset` | Clear the current user's conversation memory and context. | `!reset` |
| `!help` | Display the available chatbot commands and usage instructions. | `!help` |

### Command Examples

Select a specific AI provider by prefixing your message with the corresponding command.

For example:

```text
!gemini Explain how machine learning works.
```

Or use OpenAI:

```text
!chatgpt Write a Python function to calculate factorial.
```

To clear the current conversation context:

```text
!reset
```

---

## 🏗️ System Architecture

The application follows a webhook-driven architecture that connects WhatsApp users with multiple AI providers.

```text
                  WhatsApp User
                        |
                        v
              Meta WhatsApp Cloud API
                        |
                        v
                  Meta Webhook
                        |
                        v
                 FastAPI Server
                        |
                        v
              Incoming Message Handler
                        |
                        v
              Access Control & Rate Limit
                        |
                        v
              Command / Model Selection
                        |
             +----------+----------+
             |          |          |
             v          v          v
          Gemini      OpenAI     Ollama
             |          |          |
             +----------+----------+
                        |
                        v
               Conversation Memory
                        |
                        v
                 Response Handler
                        |
                        v
              Meta WhatsApp Cloud API
                        |
                        v
                  WhatsApp User
```

*Note: This diagram represents the application's high-level logical workflow. The exact internal processing order and component implementation depend on the project source code.*

---

## 🔐 Security & Operational Considerations

The application includes several mechanisms designed to improve operational control:

- **Official API Integration:** Uses Meta's WhatsApp Cloud API rather than unofficial browser automation.
- **Webhook Verification:** Supports a custom verification token for webhook subscription verification.
- **Rate Limiting:** Helps reduce excessive requests through a per-user sliding window mechanism.
- **Access Control:** Supports authorized phone-number restrictions and administrator-only commands.
- **Environment-Based Configuration:** Stores API credentials and configuration values in environment variables rather than embedding them directly into application logic.

### Recommended Production Improvements

Before deploying the chatbot in a production environment, consider implementing and verifying the following:

- Validate Meta webhook request signatures using the appropriate `X-Hub-Signature-256` verification mechanism.
- Use HTTPS for all externally accessible webhook endpoints.
- Implement persistent conversation storage if memory must survive application restarts.
- Add structured logging and monitoring for webhook events and AI provider failures.
- Implement retry handling and appropriate error recovery for external API requests.
- Protect administrative operations with strict authorization checks.
- Configure secure secret management and token rotation.
- Respect Meta messaging policies, including applicable customer-service windows and message template requirements.
- Implement webhook event deduplication to prevent duplicate message processing.
- Monitor API usage, provider quotas, and request timeouts.

---

## 📄 License

This project is distributed under the **MIT License**.

You are free to use, modify, and distribute the project in accordance with the terms of the license.

See the `LICENSE` file for additional information.

---

## 👨‍💻 Developer

**Abdulaziz Alzomor**

**Focus Areas:** AI Systems Development | Python | FastAPI | AI Agents | API Integration | Backend Development
