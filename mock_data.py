from datetime import datetime, timedelta
import random

# ── Leads ──────────────────────────────────────────────────────────

LEADS = [
    {
        "company_name": "Greenfield Staffing",
        "website": "https://www.greenfield-staffing.com",
        "address": "Toronto, Canada",
        "description": "A mid-sized healthcare staffing agency that places nurses and physicians across Canadian hospitals.",
        "ai_opportunity": "AI agents could automate candidate sourcing and client follow-up for their staffing workflow.",
        "is_aligned": True,
        "emails": ["info@greenfield-staffing.com", "contact@greenfield-staffing.com"],
        "status": "response_received",
        "last_updated": datetime.now() - timedelta(days=1),
        "source_query": "healthcare staffing agencies in Toronto, Canada",
    },
    {
        "company_name": "Meridian Accounting",
        "website": "https://www.meridian-accounting.com",
        "address": "Sydney, Australia",
        "description": "A boutique accounting firm serving small businesses across New South Wales.",
        "ai_opportunity": "AI could automate bookkeeping data entry and monthly reporting for their SMB clients.",
        "is_aligned": True,
        "emails": ["hello@meridian-accounting.com"],
        "status": "email_sent",
        "last_updated": datetime.now() - timedelta(days=32),
        "source_query": "small accounting firms in Sydney, Australia",
    },
    {
        "company_name": "Vertex PR Agency",
        "website": "https://www.vertexpr.co.uk",
        "address": "London, UK",
        "description": "A independent PR agency specializing in tech and fintech clients across Europe.",
        "ai_opportunity": "AI agents could handle media monitoring, press release drafting, and journalist outreach tracking.",
        "is_aligned": True,
        "emails": ["team@vertexpr.co.uk", "newbusiness@vertexpr.co.uk"],
        "status": "followup_email_sent",
        "last_updated": datetime.now() - timedelta(days=5),
        "source_query": "independent PR agencies in London, UK",
    },
    {
        "company_name": "Bridgepoint Logistics",
        "website": "https://www.bridgepointlogistics.ie",
        "address": "Dublin, Ireland",
        "description": "A regional logistics company managing freight and last-mile delivery across Ireland.",
        "ai_opportunity": "AI could automate shipment tracking updates, driver scheduling, and client status emails.",
        "is_aligned": True,
        "emails": ["ops@bridgepointlogistics.ie"],
        "status": "email_sent",
        "last_updated": datetime.now() - timedelta(days=18),
        "source_query": "logistics companies in Dublin, Ireland",
    },
    {
        "company_name": "Halcyon Recruitment",
        "website": "https://www.halcyonrecruitment.com.au",
        "address": "Melbourne, Australia",
        "description": "A specialist recruitment agency focused on placing engineers and project managers in infrastructure projects.",
        "ai_opportunity": "AI agents could automate candidate screening, interview scheduling, and client pipeline reporting.",
        "is_aligned": True,
        "emails": ["info@halcyonrecruitment.com.au", "sarah.jones@halcyonrecruitment.com.au"],
        "status": "new",
        "last_updated": datetime.now() - timedelta(hours=3),
        "source_query": "engineering recruitment agencies in Melbourne, Australia",
    },
    {
        "company_name": "Pinnacle Financial Advisors",
        "website": "https://www.pinnaclefa.com",
        "address": "Auckland, New Zealand",
        "description": "An independent financial advisory firm serving high-net-worth individuals and family offices.",
        "ai_opportunity": "AI could automate portfolio reporting, client onboarding documents, and compliance checklists.",
        "is_aligned": True,
        "emails": ["contact@pinnaclefa.com"],
        "status": "new",
        "last_updated": datetime.now() - timedelta(hours=5),
        "source_query": "financial advisors in Auckland, New Zealand",
    },
    {
        "company_name": "Clearpath Management Consulting",
        "website": "https://www.clearpathmc.com",
        "address": "Amsterdam, Netherlands",
        "description": "A boutique management consultancy helping mid-sized European companies with operational strategy.",
        "ai_opportunity": "AI agents could automate client research, proposal drafting, and project status reporting.",
        "is_aligned": True,
        "emails": ["info@clearpathmc.com", "partners@clearpathmc.com"],
        "status": "qualified",
        "last_updated": datetime.now() - timedelta(days=2),
        "source_query": "management consultancies in Amsterdam, Netherlands",
    },
    {
        "company_name": "Saffron Events",
        "website": "https://www.saffroneventsmgt.com",
        "address": "Dubai, UAE",
        "description": "A corporate events management company running conferences and product launches across the Gulf.",
        "ai_opportunity": "AI could automate vendor coordination, attendee communication, and post-event reporting.",
        "is_aligned": True,
        "emails": ["hello@saffroneventsmgt.com"],
        "status": "closed_won",
        "last_updated": datetime.now() - timedelta(days=10),
        "source_query": "event management companies in Dubai, UAE",
    },
    {
        "company_name": "Ironclad IT Staffing",
        "website": "https://www.ironcladitstaffing.com",
        "address": "Singapore",
        "description": "An IT staffing agency placing software engineers and DevOps professionals across Southeast Asia.",
        "ai_opportunity": "AI agents could automate job matching, candidate outreach, and client reporting workflows.",
        "is_aligned": True,
        "emails": ["hire@ironcladitstaffing.com"],
        "status": "closed_lost",
        "last_updated": datetime.now() - timedelta(days=14),
        "source_query": "IT staffing agencies in Singapore",
    },
    {
        "company_name": "Northgate Property Management",
        "website": "https://www.northgateproperty.co.uk",
        "address": "Manchester, UK",
        "description": "A property management firm overseeing residential and commercial portfolios across Northern England.",
        "ai_opportunity": "AI could automate tenant communication, maintenance scheduling, and rent collection reminders.",
        "is_aligned": True,
        "emails": ["info@northgateproperty.co.uk", "tenants@northgateproperty.co.uk"],
        "status": "no_emails",
        "last_updated": datetime.now() - timedelta(days=7),
        "source_query": "property management firms in Manchester, UK",
    },
]


# ── Activity Feed ──────────────────────────────────────────────────

ACTIVITY = [
    {
        "timestamp": datetime.now() - timedelta(minutes=12),
        "agent": "Support Agent",
        "action": "Classified reply from Greenfield Staffing as 'interested' and created draft response",
        "type": "support",
    },
    {
        "timestamp": datetime.now() - timedelta(minutes=45),
        "agent": "Orchestrator",
        "action": "Woke early from sleep — new email notification received via Pub/Sub",
        "type": "orchestrator",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=1, minutes=10),
        "agent": "Outreach Agent",
        "action": "Sent cold email to info@halcyonrecruitment.com.au and sarah.jones@halcyonrecruitment.com.au",
        "type": "outreach",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=1, minutes=30),
        "agent": "Outreach Agent",
        "action": "Sent cold email to contact@pinnaclefa.com",
        "type": "outreach",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=2),
        "agent": "Search Agent",
        "action": "Found 6 leads (4 aligned) from query: 'engineering recruitment agencies in Melbourne, Australia'",
        "type": "search",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=2, minutes=40),
        "agent": "Orchestrator",
        "action": "Checked database — 2 new leads waiting, triggered outreach agent",
        "type": "orchestrator",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=5),
        "agent": "Outreach Agent",
        "action": "Sent follow-up email to team@vertexpr.co.uk (30-day follow-up)",
        "type": "outreach",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=6),
        "agent": "Support Agent",
        "action": "Marked bounce from Northgate Property Management — lead status updated to no_emails",
        "type": "support",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=8),
        "agent": "Search Agent",
        "action": "Found 8 leads (5 aligned) from query: 'financial advisors in Auckland, New Zealand'",
        "type": "search",
    },
    {
        "timestamp": datetime.now() - timedelta(hours=10),
        "agent": "Orchestrator",
        "action": "All workflows complete — sleeping until next even hour",
        "type": "orchestrator",
    },
]


# ── Agent Runs ─────────────────────────────────────────────────────

AGENT_RUNS = [
    {
        "agent": "Orchestrator",
        "last_run": datetime.now() - timedelta(minutes=12),
        "status": "running",
        "runs_today": 24,
        "description": "Coordinates all agents in a continuous ReAct loop",
    },
    {
        "agent": "Search Agent",
        "last_run": datetime.now() - timedelta(hours=2),
        "status": "idle",
        "runs_today": 3,
        "description": "Finds and qualifies new B2B leads from the web",
    },
    {
        "agent": "Outreach Agent",
        "last_run": datetime.now() - timedelta(hours=1, minutes=10),
        "status": "idle",
        "runs_today": 4,
        "description": "Sends personalized cold emails and follow-ups",
    },
    {
        "agent": "Support Agent",
        "last_run": datetime.now() - timedelta(minutes=12),
        "status": "idle",
        "runs_today": 8,
        "description": "Monitors inbox, classifies replies, drafts responses",
    },
]


# ── Human Review Queue ─────────────────────────────────────────────

REVIEW_QUEUE = [
    {
        "id": "review_001",
        "from": "james.whitfield@greenfield-staffing.com",
        "company": "Greenfield Staffing",
        "subject": "Re: Automating your candidate follow-up at Greenfield",
        "original_message": "Hi, thanks for reaching out. We are actually looking into automation options right now. Can you tell me more about what you have built and what it would cost for a company our size?",
        "category": "interested",
        "draft_reply": """Hi James,

Great to hear you are already exploring this. For a staffing agency your size, we would typically build an AI agent that handles candidate follow-up emails, interview scheduling confirmations, and weekly pipeline reports automatically.

Pricing depends on the exact scope, but similar projects have ranged from $800 to $1,500. Happy to walk you through a quick 20-minute call if that works.

Would Thursday or Friday this week suit you?""",
        "received_at": datetime.now() - timedelta(minutes=12),
        "status": "pending",
    },
    {
        "id": "review_002",
        "from": "partners@clearpathmc.com",
        "company": "Clearpath Management Consulting",
        "subject": "Re: Your client research workflow at Clearpath",
        "original_message": "Interesting timing on this email. We have been manually pulling together client research for proposals and it takes our team hours every week. What exactly does your system do?",
        "category": "client_query",
        "draft_reply": """Hi,

Good question. The system we would build for you is an AI agent that automatically researches a company when you add them as a prospect: pulls their recent news, financials summary, key decision-makers, and competitors, then formats it into a structured brief ready for your proposal.

Your team inputs the company name. The agent does the rest in minutes rather than hours.

Would a short demo call make sense this week?""",
        "received_at": datetime.now() - timedelta(hours=3),
        "status": "pending",
    },
]


# ── Pipeline Summary ───────────────────────────────────────────────

def get_pipeline_summary():
    status_counts = {}
    for lead in LEADS:
        s = lead["status"]
        status_counts[s] = status_counts.get(s, 0) + 1
    return status_counts


def get_followup_due():
    cutoff = datetime.now() - timedelta(days=30)
    return [l for l in LEADS if l["status"] == "email_sent" and l["last_updated"] < cutoff]