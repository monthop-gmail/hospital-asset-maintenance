# Hospital Asset Maintenance (Kamphaeng Saen Hospital)

ระบบบริหารจัดการและแจ้งซ่อมทรัพย์สินอัจฉริยะสำหรับโรงพยาบาลกำแพงแสน พัฒนาบนโครงสร้าง Odoo 18 และเชื่อมต่อกับ LINE Messaging API

## 🛠 มาตรฐานการพัฒนา (Development Standards)

* **OS:** ต้องรันผ่าน **WSL (Debian)** เท่านั้น
* **Containerization:** บริการทั้งหมดรันผ่าน **Docker Compose**
* **Security:** ห้าม Commit ไฟล์ `.env` หรือ API Token ขึ้น GitHub โดยเด็ดขาด

## 🚀 ขั้นตอนการติดตั้ง (Setup Instructions)

1. **เตรียมไฟล์ Environment:**
คัดลอกไฟล์ตัวอย่างและตั้งค่า Key ต่างๆ (เช่น LINE Token, ฐานข้อมูล):
```bash
cp .env.example .env
```

2. **เริ่มต้นระบบด้วย Docker Compose:**
รันคำสั่งนี้ภายใน WSL (Debian):
```bash
docker-compose up -d --build
```

3. **การเข้าใช้งาน:**
* **Odoo 18:** [http://localhost:8069](http://localhost:8069)
* **LINE Gateway (Webhook):** [http://localhost:5000/callback](http://localhost:5000/callback) (ต้องทำ Port Forwarding หรือใช้ ngrok เพื่อรับค่าจาก LINE)

## 📂 โครงสร้างโปรเจกต์ (Project Structure)

* `src/hospital_maint_module/`: โมเดลและหน้าจอจัดการทรัพย์สินใน Odoo
* `src/hospital_maint_module/scripts/`: สคริปต์ Python สำหรับเชื่อมต่อ LINE Messaging API
* `Dockerfile.gateway`: ไฟล์สร้าง Container สำหรับระบบ Webhook

## 🔒 กฎความปลอดภัยและการ Commit (Git Workflow)

* ใช้ **Conventional Commits** เช่น `feat:`, `fix:`, `docs:`
* ก่อนทำการ Commit ต้องรัน `git status` เพื่อตรวจสอบว่าไม่มีความลับหลุดเข้าไปใน Stage
* อัปเดต `README.md` และ `.env.example` ทุกครั้งหากมีการเปลี่ยนแปลงโครงสร้างระบบ

---

**สถานะปัจจุบัน:**
โครงสร้างพื้นฐาน กฎระเบียบ และคู่มือการติดตั้งเสร็จสมบูรณ์ตามแผนที่วางไว้ใน Chat 1-11