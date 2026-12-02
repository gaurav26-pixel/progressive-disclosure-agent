# Rules for writing safe, read-only PostgreSQL queries.

## Safety
- Never use SELECT *. Always name columns explicitly.
- Always include a LIMIT clause (default 100) on exploratory queries.