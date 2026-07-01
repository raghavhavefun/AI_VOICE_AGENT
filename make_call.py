import os
import certifi

# Fix for macOS SSL Certificate errors - MUST be before other imports
os.environ['SSL_CERT_FILE'] = certifi.where()

import argparse
import asyncio
import random
import json
import logging
from dotenv import load_dotenv
from livekit import api

# Load environment variables
load_dotenv(".env")

async def main():
    parser = argparse.ArgumentParser(description="Make an outbound call via LiveKit Agent.")
    parser.add_argument("--to", required=True, help="The phone number to call (e.g., +91...)")
    args = parser.parse_args()

    # 1. Validation
    phone_number = args.to.strip()
    if not phone_number.startswith("+"):
        print("Error: Phone number must start with '+' and country code.")
        return

    if len(phone_number) < 8:
        print(f"Error: Phone number '{phone_number}' looks too short.")
        return

    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")

    if not (url and api_key and api_secret):
        print("Error: LiveKit credentials missing in .env.local")
        return

    # 2. Setup API Client
    lk_api = api.LiveKitAPI(url=url, api_key=api_key, api_secret=api_secret)

    # 3. Create a unique room for this call
    # We use a random suffix to ensure room names are unique
    room_name = f"call-{phone_number.replace('+', '')}-{random.randint(1000, 9999)}"

    print(f"Initating call to {phone_number}...")
    print(f"Session Room: {room_name}")

    try:
        # 4. Dial out the SIP participant directly
        # This will create the room and trigger the agent to join automatically
        sip_trunk_id = os.getenv("VOBIZ_SIP_TRUNK_ID")
        if not sip_trunk_id:
             print("Error: VOBIZ_SIP_TRUNK_ID is missing in .env")
             return

        from livekit.protocol.sip import CreateSIPParticipantRequest
        print(f"Dialing {phone_number} via trunk {sip_trunk_id}...")
        
        await lk_api.sip.create_sip_participant(
            CreateSIPParticipantRequest(
                room_name=room_name,
                sip_trunk_id=sip_trunk_id,
                sip_call_to=phone_number,
                participant_identity=f"sip_{phone_number}",
                wait_until_answered=False
            )
        )

        print("\n[SUCCESS] Call Initiated Successfully!")
        print(f"Session Room: {room_name}")
        print("-" * 40)
        print("The LiveKit server is dialing the number. The agent will join the room automatically.")
        print("Check your agent terminal for logs.")
        
    except Exception as e:
        print(f"\n[ERROR] Error dispatching call: {e}")
    
    finally:
        await lk_api.aclose()

if __name__ == "__main__":
    asyncio.run(main())
