# LiveKit AI Voice Agent & Calling Dashboard 📞

A comprehensive, production-ready system for managing AI-driven outbound/inbound phone calls. This repository combines a high-performance voice agent backend with a modern web dashboard.

---

## 📂 Repository Structure

The repository is structured as follows:

```
├── .env.example            # Template for environment variables (Agent & Dashboard)
├── agent.py                # Main Python LiveKit Agent entry point
├── config.py               # Central AI agent configuration (prompts, voices, models)
├── db_logger.py            # SQLite database logger for call sessions
├── make_call.py            # CLI script to manually initiate an outbound call
├── setup_trunk.py          # Script to configure/update LiveKit SIP Trunks
├── create_trunk.py         # Script to register a new SIP Outbound Trunk
├── list_trunks.py          # Script to list active SIP Trunks on LiveKit
├── Dockerfile              # Docker configuration for running the Agent
├── docker-compose.yml      # Docker Compose configuration for local Agent orchestration
├── requirements.txt        # Python dependency manifest
└── dashboard/              # Next.js web application for initiating and queueing calls
    ├── app/                # Next.js App Router (pages and API endpoints)
    ├── components/         # React UI components
    └── package.json        # Node.js dependency manifest
```

---

## 🚀 Key Features

* **Dual-Component Architecture**: A low-latency Python Agent backend teamed with an intuitive Next.js frontend dashboard.
* **Ultra-Fast LLM Inference**: Powered by **Groq** (`llama-3.3-70b-versatile`) for immediate conversational response.
* **Multi-Language Speech Processing**: Integrates **Deepgram** for high-speed transcription (STT) and **Sarvam AI** for premium localized Indian accents (TTS).
* **SIP Telephony Integration**: Fully compatible with PSTN dialing via **Vobiz** and LiveKit SIP trunking.
* **Robust Telephony Features**: Supports cold transfer (SIP REFER) via voice commands (e.g. *"Transfer me to a live agent"*).
* **Call Session Logging**: Automatically stores logs, status updates, and durations in a local SQLite database.

---

## 🛠️ Getting Started

### 1. Prerequisites
Before beginning, you will need active developer accounts with:
* [LiveKit Cloud](https://cloud.livekit.io/)
* [Groq Console](https://console.groq.com/)
* [Deepgram Console](https://console.deepgram.com/)
* [Sarvam AI](https://sarvam.ai/) (Optional, for localized Indian voices)
* A SIP trunking provider (e.g., Vobiz)

---

### 2. Configure Environment Variables
Copy [.env.example](file:///d:/VoiceAgent/LIvekitAIVoice-main/.env.example) to `.env` in the project root and fill in your actual credentials:

```bash
cp .env.example .env
```

The system automatically loads this file for both the Python agent and the Next.js dashboard.

---

### 3. Voice Agent Backend Setup (Python)

1. **Create and Activate a Virtual Environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify/Setup SIP Trunk:**
   If you have not registered or updated your Vobiz SIP Trunk with LiveKit, run:
   ```bash
   python setup_trunk.py
   ```
   *(You can also use `python list_trunks.py` or `python create_trunk.py` for trunk administration).*

4. **Start the Agent:**
   ```bash
   python agent.py dev
   ```

---

### 4. Web Dashboard Setup (Next.js)

1. **Navigate to the Dashboard Directory:**
   ```bash
   cd dashboard
   ```

2. **Install Dependencies:**
   ```bash
   npm install
   ```

3. **Run the Development Server:**
   ```bash
   npm run dev
   ```
   Open [http://localhost:3000](http://localhost:3000) to access the call console.

---

## 🏃‍♂️ Usage & Testing

### Initiating Outbound Calls
You have two ways to trigger outbound voice calls to a phone number:

#### Option A: Using the Web Dashboard (Recommended)
1. Open the web interface at `http://localhost:3000`.
2. Input a phone number with country code (e.g., `+91XXXXXXXXXX`).
3. Add an optional initial system prompt/instructions.
4. Click **Start Call** or add multiple numbers to the call queue.

#### Option B: Using the CLI
Run the helper script from the root project directory (with your Python `venv` active):
```bash
python make_call.py --to +91XXXXXXXXXX
```

---

## 🔧 Troubleshooting Guide

### ❌ Error: `model_decommissioned` (Groq/Llama)
* **Cause**: The configured Groq model is deprecated or disabled.
* **Fix**: Update the `GROQ_MODEL` variable in [config.py](file:///d:/VoiceAgent/LIvekitAIVoice-main/config.py) to a current model (e.g., `llama-3.3-70b-versatile` or `llama-3.1-8b-instant`), and restart the agent.

### ❌ Error: `404 Not Found` or `401 Unauthorized` (SIP Trunk)
* **Cause**: Missing or out-of-sync SIP trunk settings on the LiveKit server.
* **Fix**: Confirm that `VOBIZ_SIP_TRUNK_ID` in `.env` is correct. Run `python setup_trunk.py` to upload and synchronize the latest `.env` credentials with LiveKit.

### ❌ Port `8081` Already in Use
* **Cause**: Another Python agent worker is running in the background.
* **Fix**: Kill the background process:
  * **Windows**: `Stop-Process -Id (Get-NetTCPConnection -LocalPort 8081).OwningProcess -Force`
  * **Mac/Linux**: `kill -9 $(lsof -t -i:8081)` or `pkill -f "python agent.py"`
