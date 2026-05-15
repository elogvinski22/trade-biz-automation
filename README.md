# Trade Business Automation Demo

A demo system for small trade businesses (plumbers, roofers, electricians, etc.) that automates:

- **Lead capture** — web form collects name, phone, job type, and urgency
- **Auto-SMS** — instant text to the lead confirming receipt within 60 seconds
- **Booking** — lead picks an available time slot; owner gets notified

## Stack

- `Python` — backend logic and API integrations
- `Claude API` — AI-generated personalized SMS responses
- `Twilio` — SMS delivery
- `Supabase` — lead and booking database
- `Lovable` — frontend lead capture form

## Project Structure

```
trade-biz-automation/
├── frontend/        # Lead capture form (Lovable export)
├── backend/         # Python API server
│   ├── leads.py     # Handle incoming leads
│   ├── sms.py       # Twilio SMS logic
│   └── booking.py   # Booking slot logic
├── agents/          # Claude-powered automation
│   └── responder.py # Generates personalized SMS via Claude API
├── .env.example     # Required environment variables
└── README.md
```

## Environment Variables

```
ANTHROPIC_API_KEY=
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
SUPABASE_URL=
SUPABASE_KEY=
```

## How It Works

1. Homeowner fills out form on contractor's website
2. Lead is saved to Supabase
3. Claude generates a personalized SMS based on job type and urgency
4. Twilio sends the SMS to the lead within 60 seconds
5. Lead replies or clicks a booking link to schedule
6. Owner receives a notification with full lead details
