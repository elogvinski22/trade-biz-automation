"""
FastAPI server — receives leads from the Lovable form and triggers the SMS responder.

Run locally:
    uvicorn backend.api:app --reload --port 8000

Then set your Lovable form's submit URL to:
    http://localhost:8000/leads   (local dev)
    https://your-domain.com/leads (production)
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from backend.leads import handle_new_lead

load_dotenv()

app = FastAPI(title="Trade Biz Automation")

# Allow the Lovable frontend to call this API from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)


class LeadRequest(BaseModel):
    name: str
    phone: str
    job_type: str
    urgency: str
    description: str = ""
    business_name: str = "Peak Plumbing & Drain"


class LeadResponse(BaseModel):
    success: bool
    message: str
    sms_preview: str = ""


@app.post("/leads", response_model=LeadResponse)
def create_lead(lead: LeadRequest):
    """
    Receives a form submission, generates a personalized SMS via Claude,
    and sends it to the lead via Twilio — all within ~2 seconds.
    """
    result = handle_new_lead(lead.model_dump())

    if not result["sms_sent"]:
        raise HTTPException(status_code=500, detail=f"SMS delivery failed: {result.get('error')}")

    return LeadResponse(
        success=True,
        message="Lead received and SMS sent.",
        sms_preview=result["sms_text"],
    )


@app.get("/health")
def health():
    return {"status": "ok"}
