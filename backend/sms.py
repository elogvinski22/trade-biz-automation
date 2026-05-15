"""
Twilio SMS delivery. Reads credentials from environment variables.
"""

import os
from twilio.rest import Client


def send_sms(to: str, body: str) -> dict:
    """
    Send an SMS via Twilio.

    Args:
        to:   Recipient phone number in E.164 format, e.g. "+12035551234"
        body: SMS text content

    Returns:
        {"success": True, "sid": "SM..."} or {"success": False, "error": "..."}
    """
    try:
        twilio = Client(
            os.environ["TWILIO_ACCOUNT_SID"],
            os.environ["TWILIO_AUTH_TOKEN"],
        )
        message = twilio.messages.create(
            to=f"whatsapp:{to}",
            from_="whatsapp:+14155238886",
            body=body,
        )
        return {"success": True, "sid": message.sid}
    except Exception as e:
        return {"success": False, "error": str(e)}
