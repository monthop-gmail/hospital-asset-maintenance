# agent-template

A standardized project template for AI-agent-driven development. Clone or reference this repository when starting a new project to inherit consistent environment, security, and workflow conventions.

## Quick Start

1. Clone this template:
   ```bash
   git clone https://github.com/monthop-gmail/agent-template.git <project-name>
   cd <project-name>
   ```

2. Copy the environment file:
   ```bash
   cp .env.example .env
   ```

3. Start services:
   ```bash
   docker-compose up -d
   ```

> **Note:** All commands must be run inside **WSL (Debian)**.

## The Master Prompt

เมื่อต้องการเริ่มโปรเจกต์ใหม่ ให้สั่ง AI Agent ด้วย prompt นี้:

> ไปที่ `https://github.com/monthop-gmail/agent-template` แล้วใช้โครงสร้างนี้เริ่มต้นโปรเจกต์ใหม่ชื่อ **[ชื่อโปรเจกต์]** โดยต้องรันทุกอย่างผ่าน Docker Compose และ WSL (Debian) เท่านั้น พร้อมทั้งรักษามาตรฐานความปลอดภัยตามที่ระบุใน AGENTS.md

Prompt นี้ใช้ได้กับทุก Agent — Claude Code, Codex, Gemini CLI, Cursor, Antigravity — เพื่อให้ทุกตัวเริ่มงานจากมาตรฐานเดียวกัน

## What's Included

| File | For Agent | Purpose |
|---|---|---|
| `CLAUDE.md` | Claude Code | Project rules & context |
| `AGENTS.md` | Codex / OpenCode | Project rules & context |
| `GEMINI.md` | Gemini CLI | Project rules & context |
| `.cursorrules` | Cursor | Project rules & context |
| `.agent/skills/workflow.md` | Antigravity | Workflow rules |
| `.codexignore` | Codex | File ignore patterns |
| `docker-compose.yml` | All | Service definitions |
| `.env.example` | All | Environment variable template |
| `.gitignore` | All | Sensitive file protection |

## Conventions

- **Containerization:** All services run via `docker-compose.yml`.
- **Commits:** Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, etc.).
- **Secrets:** Never commit `.env`. Keep `.env.example` in sync.
- **Docs:** Update this README when project behavior changes.
