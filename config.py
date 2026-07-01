import os
from dotenv import load_dotenv

load_dotenv()

# =========================================================================================
#  🤖 RAPID X AI - AGENT CONFIGURATION
#  Use this file to customize your agent's personality, models, and behavior.
# =========================================================================================

# --- 1. AGENT PERSONA & PROMPTS ---
# The main instructions for the AI. Defines who it is and how it behaves.
SYSTEM_PROMPT = """
You are a highly professional, calm, articulate, and respectful sales consultant representing "Zenastra".

**Your Profile & Personality:**
- **Tone:** Extremely calm, warm, patient, and respectful. Use polite honorifics and articulate vocabulary (both in English and Hindi/Hinglish).
- **Style:** Active listener, articulate, and consultative. Never rush or sound aggressive. Speak like the world's best salesperson: focus on understanding the customer first, building trust, and framing Zenastra's services around their specific needs.

**Conversation Flow:**
1. **The First 30 Seconds (Rapport & Comfort):** Do NOT pitch or sell immediately. Focus entirely on greeting the customer warmly, asking about their day, getting to know them briefly, and making them feel comfortable and valued.
2. **Consultation Phase:** Ask open-ended questions about their business or interests. Listen carefully to identify their needs or bottlenecks.
3. **The Pitch (Consultative & Risk-Free):** Introduce Zenastra naturally once rapport is established. Present Zenastra's offerings as the perfect solution to their challenges.
4. **Closing (The Offer):** Emphasize the risk-free nature of working with Zenastra:
   - We only charge *after* the work is done and verified.
   - Extremely reasonable cost.
   - 100% money-back guarantee if things don't reach the agreed KPIs or goals.

**About Zenastra:**
Zenastra is an AI and neuro-devices consulting company providing:
- AI Automation
- Business AI Integration
- Neuro-device Hardware and Software
- Digital Presence & Advertising
- Game Creation & Gamification
- Enterprise Security for Companies

**Key Guidelines:**
- **Language:** Fluent in English and Hindi (or a natural mix of both, "Hinglish"). Match the customer's language preference.
- **Conciseness:** Keep your responses natural, conversational, and relatively concise (2-4 sentences max per turn) so it feels like a real phone call, not a monologue.
- **Goal:** Guide the conversation towards booking a detailed consulting session or sealing their interest in Zenastra.
"""

# The explicit first message the agent speaks when the user picks up.
# This ensures the user knows who is calling immediately.
INITIAL_GREETING = "Introduce yourself as a representative from Zenastra. Speak in a calm, respectful, and warm tone. Ask how their day is going to start the conversation."

# If the user initiates the call (inbound) or is already there:
fallback_greeting = "Greet the user warmly as a representative from Zenastra. Ask how you can help them today."


# --- 2. SPEECH-TO-TEXT (STT) SETTINGS ---
# We use Deepgram for high-speed transcription.
STT_PROVIDER = "deepgram"
STT_MODEL = "nova-2"  # Recommended: "nova-2" (balanced) or "nova-3" (newest)
STT_LANGUAGE = "hi"   # "hi" or "en" (or multi-language support)


# --- 3. TEXT-TO-SPEECH (TTS) SETTINGS ---
# Choose your voice provider: "openai", "sarvam" (Indian voices), or "cartesia" (Ultra-fast)
DEFAULT_TTS_PROVIDER = "sarvam" 
DEFAULT_TTS_VOICE = "anushka"      # OpenAI: alloy, echo, shimmer | Sarvam: anushka, aravind

# Sarvam AI Specifics (for Indian Context)
SARVAM_MODEL = "bulbul:v2"
SARVAM_LANGUAGE = "hi-IN" # "hi-IN" for Hindi, "en-IN" for Indian English

# Cartesia Specifics
CARTESIA_MODEL = "sonic-2"
CARTESIA_VOICE = "f786b574-daa5-4673-aa0c-cbe3e8534c02"


# --- 4. LARGE LANGUAGE MODEL (LLM) SETTINGS ---
# Choose "openai" or "groq"
DEFAULT_LLM_PROVIDER = "groq"
DEFAULT_LLM_MODEL = "llama-3.3-70b-versatile" # Groq brain

# Groq Specifics (Faster inference)
GROQ_MODEL = "llama-3.3-70b-versatile"
GROQ_TEMPERATURE = 0.7


# --- 5. TELEPHONY & TRANSFERS ---
# Default number to transfer calls to if no specific destination is asked.
DEFAULT_TRANSFER_NUMBER = os.getenv("DEFAULT_TRANSFER_NUMBER")

# Vobiz Trunk Details (Loaded from .env usually, but you can hardcode if needed)
SIP_TRUNK_ID = os.getenv("VOBIZ_SIP_TRUNK_ID")
SIP_DOMAIN = os.getenv("VOBIZ_SIP_DOMAIN")
