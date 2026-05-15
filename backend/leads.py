"""
Handles incoming leads from the Lovable frontend form.
Flow: form submit → save to Supabase → trigger SMS responder → send via Twilio
"""

from agents.responder import generate_sms
from backend.sms import send_sms


def handle_new_lead(lead: dict) -> dict:
    """
    Process a new lead from the frontend form.

    Expected lead dict keys:
        name, phone, job_type, urgency, business_name
    """
    name = lead.get("name", "there")
    phone = lead["phone"]
    job_type = lead.get("job_type", "your job request")
    urgency = lead.get("urgency", "standard")
    business_name = lead.get("business_name", "our team")

    # Generate personalized SMS via Claude
    sms_text = generate_sms(
        lead_name=name,
        job_type=job_type,
        urgency=urgency,
        business_name=business_name,
    )

    # Send via Twilio
    result = send_sms(to=phone, body=sms_text)

    return {
        "lead": lead,
        "sms_sent": result["success"],
        "sms_text": sms_text,
        "sid": result.get("sid"),
    }
