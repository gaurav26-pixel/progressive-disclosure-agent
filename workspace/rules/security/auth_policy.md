# Authentication & Secrets Policy
Summary: Rules for password hashing, JWT tokens, API keys, and secrets management.

## Rules
1. Never hardcode API keys, passwords, or tokens in source code or commit `.env` files to Git.
2. Use Argon2id or bcrypt (cost factor >= 12) for password hashing; never use MD5 or SHA-1.
3. JWT access tokens must expire within 15 minutes; refresh tokens must be rotated on every use and stored in `HttpOnly`, `Secure` cookies.
4. Rotate all production service API keys every 90 days.
5. Enforce Multi-Factor Authentication (MFA) on all production cloud and database accounts.
