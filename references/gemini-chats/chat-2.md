เพื่อให้สอดคล้องกับยุทธศาสตร์ที่คุณวางไว้ (Docker Compose + WSL + Auto-docs + Security) นี่คือโครงสร้างไฟล์และเนื้อหาสำหรับ **`agent-template`** ที่คุณสามารถนำไปสร้างเป็น Repository บน GitHub ของคุณ เพื่อใช้เป็นต้นแบบให้ AI Agent ทุกตัวเดินตามมาตรฐานเดียวกันครับ

### 📂 โครงสร้าง Repository (Project Structure)

```text
agent-template/
├── .agent/                  # สำหรับ Antigravity
│   └── skills/
│       └── workflow.md      # กฎการทำงานร่วมกับ Docker/WSL
├── .cursorrules             # สำหรับ Cursor
├── .claude/                 # สำหรับ Claude Code
│   └── settings.json
├── .codexignore             # สำหรับ Codex
├── .gitignore               # ระบบป้องกัน Token หลุด
├── AGENTS.md                # สำหรับ Codex / OpenCode
├── CLAUDE.md                # สำหรับ Claude Code
├── GEMINI.md                # สำหรับ Gemini CLI
├── docker-compose.yml       # ไฟล์หลักสำหรับ Dev Environment
├── .env.example             # เทมเพลต Environment Variables
└── README.md                # เอกสารหลักที่ Agent ต้องอัพเดท

```

---

### 1️⃣ ไฟล์หัวใจหลัก: `CLAUDE.md` / `AGENTS.md` / `GEMINI.md`

(เนื้อหาเหมือนกันในทั้ง 3 ไฟล์ เพื่อให้ Agent ทุกตัวได้รับคำสั่งเดียวกัน)

```markdown
# Project Intelligence & Rules

## 🛠 Environment Standards
- **Containerization:** MUST use `docker-compose.yml` for all services (App, DB, Cache).
- **OS Platform:** Windows users MUST execute commands via **WSL (Ubuntu)**.
- **Command Prefix:** Prefix shell commands with `wsl -d Ubuntu` if not already inside WSL.

## 📝 Documentation & Git Workflow
- **Pre-commit:** Before any commit, you MUST:
    1. Update `README.md` or relevant docs in `/docs`.
    2. Sync `.env.example` if new environment variables were added.
- **Commit Pattern:** Use Conventional Commits (e.g., `feat:`, `fix:`, `docs:`).
- **Target Repo:** `https://github.com/monthop-gmail/<current-project-name>`

## 🔒 Security & Secret Management
- **Secrets:** NEVER commit `.env` or any file containing API Tokens.
- **Verification:** Always run `git status` to ensure no sensitive data is staged.
- **Template:** If you create a new secret key, add it to `.env.example` immediately.

```

---

### 2️⃣ ไฟล์ป้องกันความปลอดภัย: `.gitignore`

ตัวนี้ออกแบบมาเพื่อป้องกัน AI Agent ทำ Token หลุดโดยเฉพาะ:

```text
# --- AI Agent & Environment ---
.env
.env.*
!.env.example
*.pem
*.key
credentials.json
settings.local.json

# --- Docker ---
.docker/
data/
db_data/

# --- System & Logs ---
node_modules/
__pycache__/
*.log
.DS_Store
Thumbs.db

# --- Agent Specific ---
.claude/memory.md
.cursor/

```

---

### 3️⃣ ไฟล์ต้นแบบ Environment: `docker-compose.yml`

ใส่โครงสร้างพื้นฐานไว้เพื่อให้ Agent ขยายความต่อได้ง่าย:

```yaml
services:
  app:
    build: .
    volumes:
      - .:/app
    environment:
      - NODE_ENV=development
    # บังคับให้ใช้ Network เดียวกันเพื่อความปลอดภัย
    networks:
      - internal_network

networks:
  internal_network:
    driver: bridge

```

---

### 4️⃣ ไฟล์เฉพาะสำหรับ Cursor: `.cursorrules`

Cursor จะเน้นการให้บริบทแบบ Interactive:

```json
{
  "instruction": "All development happens in Docker + WSL. Always check for .env.example before creating a .env file. Update README.md before pushing to github.com/monthop-gmail.",
  "preferred_tools": ["terminal", "docker-compose"],
  "security_warnings": "Do not include API keys in code or commits."
}

```

---

### 💡 วิธีใช้งาน (The Master Prompt)

เมื่อคุณสร้าง Repo นี้เสร็จแล้ว เวลาเริ่มโปรเจกต์ใหม่ ให้สั่ง AI Agent ว่า:

> "ไปที่ `https://github.com/monthop-gmail/agent-template` แล้วใช้โครงสร้างนี้เริ่มต้นโปรเจกต์ใหม่ชื่อ [ชื่อโปรเจกต์] โดยต้องรันทุกอย่างผ่าน Docker Compose และ WSL เท่านั้น พร้อมทั้งรักษามาตรฐานความปลอดภัยตามที่ระบุใน AGENTS.md"

การทำแบบนี้จะทำให้คุณในฐานะ **Head of Strategy** คุมคุณภาพงาน (Standardization) ได้จากศูนย์กลาง ไม่ว่าทีมงานหรือ AI ตัวไหนจะเป็นคนเขียนโค้ดครับ