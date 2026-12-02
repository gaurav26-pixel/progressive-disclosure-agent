# Data Privacy & PII Handling
Summary: Guidelines for storing, logging, and anonymizing Personally Identifiable Information (PII).

## Rules
1. Never log raw PII (emails, phone numbers, SSNs, credit cards, passwords) in application logs.
2. Encrypt all PII at rest using AES-256 and in transit using TLS 1.3.
3. Honor user data deletion requests (GDPR/CCPA) within 30 days across primary DBs and backups.
4. Mask PII before copying any production datasets to staging or analytics environments.
