import os
import anthropic

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Cached — this never changes between requests, so it gets reused across leads
SYSTEM_PROMPT = """You write SMS responses on behalf of small trade businesses (contractors, plumbers, electricians, roofers, HVAC techs, etc.).

Your job: write a short, warm, professional text to a homeowner who just submitted a job request.

Rules:
- 160 characters MAX (one SMS) — count carefully, this is a hard limit
- Sound human, not robotic or sales-y
- Confirm you got their request
- Set expectation: someone will follow up soon with a quote or call
- Use the lead's first name
- Do NOT include URLs, hashtags, or promotional language
- Return ONLY the SMS text — no quotes, no labels, nothing else"""


def generate_sms(
    lead_name: str,
    job_type: str,
    urgency: str,
    business_name: str = "our team",
) -> str:
    """
    Generate a personalized SMS for a new trade business lead.

    Args:
        lead_name:     Homeowner's first name
        job_type:      Type of work requested (e.g. "leaking roof", "AC not working")
        urgency:       How urgent the request is (e.g. "emergency", "this week", "no rush")
        business_name: Contractor's business name shown in the text

    Returns:
        SMS text string, ready to send via Twilio
    """
    prompt = (
        f"New lead details:\n"
        f"- Name: {lead_name}\n"
        f"- Job: {job_type}\n"
        f"- Urgency: {urgency}\n"
        f"- Business: {business_name}\n\n"
        f"Write the SMS response."
    )

    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=100,
        # Cache the system prompt — it's the same for every lead, so this
        # saves ~90% on input tokens after the first request
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": prompt}],
    )

    return response.content[0].text.strip()


if __name__ == "__main__":
    # Quick test — run with: python agents/responder.py
    test_cases = [
        {
            "lead_name": "Mike",
            "job_type": "roof leaking after storm",
            "urgency": "emergency",
            "business_name": "Peak Roofing",
        },
        {
            "lead_name": "Sarah",
            "job_type": "kitchen sink clog",
            "urgency": "this week",
            "business_name": "Rapid Plumbing",
        },
        {
            "lead_name": "Tom",
            "job_type": "AC not cooling",
            "urgency": "ASAP, it's 95 degrees",
            "business_name": "CoolAir HVAC",
        },
    ]

    for lead in test_cases:
        sms = generate_sms(**lead)
        print(f"\nLead: {lead['lead_name']} — {lead['job_type']}")
        print(f"SMS ({len(sms)} chars): {sms}")
