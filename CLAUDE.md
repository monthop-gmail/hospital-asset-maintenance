# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Environment Standards
- **Containerization:** MUST use `docker-compose.yml` for all services (App, DB, Cache).
- **OS Platform:** Windows users MUST execute commands via **WSL (Debian)**.
- **Command Prefix:** Prefix shell commands with `wsl -d Debian` if not already inside WSL.

## Documentation & Git Workflow
- **Pre-commit:** Before any commit, you MUST:
    1. Update `README.md` or relevant docs in `/docs`.
    2. Sync `.env.example` if new environment variables were added.
- **Commit Pattern:** Use Conventional Commits (e.g., `feat:`, `fix:`, `docs:`).
- **Target Repo:** `https://github.com/monthop-gmail/<current-project-name>`

## Security & Secret Management
- **Secrets:** NEVER commit `.env` or any file containing API Tokens.
- **Verification:** Always run `git status` to ensure no sensitive data is staged.
- **Template:** If you create a new secret key, add it to `.env.example` immediately.
