from pathlib import Path

BASE = Path("workspace/rules")

DOCS = {
    "engineering/api_design.md": """# REST API Design Guidelines
Summary: Standards for designing, versioning, and documenting internal and external REST APIs.

## Rules
1. Always version APIs in the URL path (e.g., `/api/v1/users`).
2. Use plural nouns for resources (`/orders`, `/products`), never verbs (`/getOrders`).
3. Return standard HTTP status codes: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Internal Server Error.
4. All list endpoints MUST support pagination using `limit` and `offset` query parameters with a default `limit=20` and max `limit=100`.
5. Use `snake_case` for all JSON request and response keys.
6. Every error response must return JSON with `error_code`, `message`, and `request_id`.
7. Never expose internal database stack traces in API responses.
""",
    "engineering/git_workflow.md": """# Git & Pull Request Workflow
Summary: Branch naming, commit message conventions, and PR review requirements for engineers.

## Rules
1. Never push directly to `main` or `production`. Always create a feature branch.
2. Branch naming format: `feat/<ticket-id>-short-desc`, `fix/<ticket-id>-short-desc`, or `chore/<ticket-id>-short-desc`.
3. Follow Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`.
4. Every PR must have at least 1 approving review from a code owner before merging.
5. Squash and merge all feature branches to keep `main` history linear.
6. PR descriptions must include: What changed, Why it changed, and How it was tested.
""",
    "engineering/docker_standards.md": """# Docker & Containerization Standards
Summary: Best practices for writing secure, lightweight, production-ready Dockerfiles.

## Rules
1. Always use multi-stage builds to keep final image sizes under 200MB.
2. Never run containers as `root`; always create and switch to a non-root `appuser`.
3. Pin base image versions explicitly (e.g., `python:3.11-slim`), never use `:latest`.
4. Always include a `.dockerignore` file excluding `.env`, `.git`, `venv/`, and `__pycache__/`.
5. Define a `HEALTHCHECK` instruction for all web services.
""",
    "engineering/testing_policy.md": """# Automated Testing Policy
Summary: Unit, integration, and CI test coverage requirements for all repositories.

## Rules
1. Maintain a minimum of 80% unit test coverage on core business logic.
2. Use `pytest` for Python projects; mock all external API calls and database connections in unit tests.
3. Integration tests must run against an isolated test database container, never staging or production.
4. Every bug fix PR must include a regression test that fails before the fix and passes after.
""",
    "security/auth_policy.md": """# Authentication & Secrets Policy
Summary: Rules for password hashing, JWT tokens, API keys, and secrets management.

## Rules
1. Never hardcode API keys, passwords, or tokens in source code or commit `.env` files to Git.
2. Use Argon2id or bcrypt (cost factor >= 12) for password hashing; never use MD5 or SHA-1.
3. JWT access tokens must expire within 15 minutes; refresh tokens must be rotated on every use and stored in `HttpOnly`, `Secure` cookies.
4. Rotate all production service API keys every 90 days.
5. Enforce Multi-Factor Authentication (MFA) on all production cloud and database accounts.
""",
    "security/incident_response.md": """# Security Incident Response Plan
Summary: Step-by-step protocol for reporting and containing security breaches or data leaks.

## Rules
1. Report any suspected breach to `#sec-incidents` and `security@company.com` within 15 minutes of discovery.
2. Do NOT delete logs or shut down compromised servers; isolate them from the network to preserve forensic evidence.
3. Revoke compromised credentials and rotate affected API keys immediately.
4. A Post-Incident Review (PIR) document must be completed within 48 hours of resolution.
""",
    "security/data_privacy.md": """# Data Privacy & PII Handling
Summary: Guidelines for storing, logging, and anonymizing Personally Identifiable Information (PII).

## Rules
1. Never log raw PII (emails, phone numbers, SSNs, credit cards, passwords) in application logs.
2. Encrypt all PII at rest using AES-256 and in transit using TLS 1.3.
3. Honor user data deletion requests (GDPR/CCPA) within 30 days across primary DBs and backups.
4. Mask PII before copying any production datasets to staging or analytics environments.
""",
    "hr/leave_policy.md": """# Employee Leave & PTO Policy
Summary: Rules for requesting paid time off, sick leave, and public holidays.

## Rules
1. Full-time employees receive 20 days of Paid Time Off (PTO) and 10 days of paid sick leave per calendar year.
2. PTO requests of 3+ consecutive days must be submitted at least 2 weeks in advance in Workday.
3. Sick leave requires notifying your manager on Slack before 10:00 AM; a doctor's note is required for 3+ consecutive sick days.
4. Up to 5 unused PTO days can carry over into the next calendar year.
""",
    "hr/remote_work.md": """# Remote & Hybrid Work Guidelines
Summary: Expectations for working hours, communication, and home office stipends.

## Rules
1. Core collaboration hours are 10:30 AM to 4:00 PM IST; all team members must be reachable on Slack during these hours.
2. Keep your Google Calendar updated with focus blocks and OOO (Out of Office) status.
3. New hires receive a one-time ₹40,000 home office setup stipend (reimbursed via Expensify with receipts).
4. Working from an international location requires HR and IT approval at least 3 weeks in advance.
""",
    "hr/expense_policy.md": """# Travel & Expense Reimbursement Policy
Summary: Spending limits and receipt rules for business travel, meals, and software.

## Rules
1. Submit all expense reports via Expensify within 30 days of purchase with itemized receipts.
2. Daily meal allowance during business travel is capped at ₹2,500 per day (alcohol is not reimbursable).
3. Economy class is standard for all flights under 6 hours.
4. Any single software or hardware purchase over ₹10,000 requires prior written manager approval.
""",
    "sales/discount_policy.md": """# Pricing & Discount Approval Policy
Summary: Allowed discount tiers and approval matrix for sales reps closing deals.

## Rules
1. Sales reps may offer up to a 10% discount on annual plans without manager approval.
2. Discounts between 11% and 20% require Sales Manager approval in Salesforce.
3. Discounts above 20% require VP of Sales + Finance sign-off.
4. Never offer discounts on monthly billing plans; discounts apply strictly to annual or multi-year contracts.
""",
    "sales/cold_outreach.md": """# Cold Outreach & Follow-up Guidelines
Summary: Messaging rules, cadence, and compliance for prospecting emails.

## Rules
1. Keep cold emails under 100 words with a single, low-friction call to action.
2. Always personalize the first sentence based on the prospect's company or recent news.
3. Space follow-ups at least 3 business days apart; stop after 4 unanswered touchpoints.
4. Include a clear opt-out line in every outreach sequence to stay CAN-SPAM compliant.
""",
    "operations/onboarding_checklist.md": """# New Hire Onboarding Checklist
Summary: First-week setup tasks for IT, managers, and new employees.

## Rules
1. Day 1: Provision company email, Slack, GitHub, and SSO access; complete security awareness training.
2. Day 2: Set up local development environment and submit a small "hello world" documentation PR.
3. Day 3–5: Shadow two customer or team meetings and schedule 1:1s with core teammates.
4. End of Week 1: Manager conducts a 30-minute check-in to review 30-60-90 day goals.
""",
    "operations/meeting_etiquette.md": """# Internal Meeting Etiquette
Summary: Rules for scheduling, running, and documenting company meetings.

## Rules
1. No agenda, no meeting: every invite must include a 3-bullet agenda 24 hours in advance.
2. Default meeting lengths are 25 minutes (for 30-min slots) and 50 minutes (for 1-hour slots) to allow breaks.
3. Every meeting must have a designated note-taker who posts action items (with owners and deadlines) in Slack within 2 hours.
4. Decline meetings where your presence is not required; prefer async Loom videos or Slack updates for status reports.
""",
    "operations/vendor_procurement.md": """# Vendor & SaaS Procurement Policy
Summary: Process for evaluating, approving, and onboarding third-party software vendors.

## Rules
1. Any new SaaS tool handling customer data must pass a Security & SOC 2 review before signup.
2. Tools costing over ₹2,00,000/year require at least 2 competing vendor quotes.
3. All vendor contracts must be reviewed by Legal before signature; auto-renewal clauses must have a 30-day cancellation notice.
""",
}

for rel_path, content in DOCS.items():
    file_path = BASE / rel_path
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content.strip() + "\n", encoding="utf-8")

print(f"Created {len(DOCS)} docs inside {BASE}!")