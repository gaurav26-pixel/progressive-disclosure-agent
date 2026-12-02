# Git & Pull Request Workflow
Summary: Branch naming, commit message conventions, and PR review requirements for engineers.

## Rules
1. Never push directly to `main` or `production`. Always create a feature branch.
2. Branch naming format: `feat/<ticket-id>-short-desc`, `fix/<ticket-id>-short-desc`, or `chore/<ticket-id>-short-desc`.
3. Follow Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`.
4. Every PR must have at least 1 approving review from a code owner before merging.
5. Squash and merge all feature branches to keep `main` history linear.
6. PR descriptions must include: What changed, Why it changed, and How it was tested.
