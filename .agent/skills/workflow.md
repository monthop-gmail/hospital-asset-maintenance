# Workflow Rules

## Environment
- All services MUST run via `docker-compose.yml`.
- Execute all commands inside **WSL (Debian)**. If on Windows, prefix with `wsl -d Debian`.

## Pre-commit Checklist
1. Update `README.md` or relevant docs if behavior changed.
2. Sync `.env.example` if new environment variables were added.
3. Run `git status` to verify no sensitive files are staged.

## Commit Convention
- Use Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`, etc.

## Security
- NEVER commit `.env` or files containing API tokens/keys.
- When adding a new secret, add a placeholder to `.env.example` immediately.
