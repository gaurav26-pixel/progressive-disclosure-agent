# Automated Testing Policy
Summary: Unit, integration, and CI test coverage requirements for all repositories.

## Rules
1. Maintain a minimum of 80% unit test coverage on core business logic.
2. Use `pytest` for Python projects; mock all external API calls and database connections in unit tests.
3. Integration tests must run against an isolated test database container, never staging or production.
4. Every bug fix PR must include a regression test that fails before the fix and passes after.
