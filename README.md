# Hospital Asset Maintenance (Kamphaeng Saen Hospital)

ระบบบริหารจัดการและแจ้งซ่อมทรัพย์สินอัจฉริยะสำหรับโรงพยาบาลกำแพงแสน พัฒนาบนโครงสร้าง Odoo 18 และเชื่อมต่อกับ LINE Messaging API

## 🛠 มาตรฐานการพัฒนา (Development Standards)

* **OS:** ต้องรันผ่าน **WSL (Debian)** เท่านั้น
* **Containerization:** บริการทั้งหมดรันผ่าน **Docker Compose**
* **Security:** ห้าม Commit ไฟล์ `.env` หรือ API Token ขึ้น GitHub โดยเด็ดขาด

## 🌟 ฟีเจอร์หลัก (Key Features)

* **Asset Management:** ระบบลงทะเบียนและติดตามสถานะทรัพย์สิน/อุปกรณ์การแพทย์
* **Maintenance Ticket System:** 
    * ระบบแจ้งซ่อมผ่านหน้าจอ Odoo และ LINE OA
    * ระบบรันเลขที่ใบแจ้งซ่อมอัตโนมัติ (MT-XXXXX)
    * ติดตามสถานะงานซ่อม (รอดำเนินการ, กำลังซ่อม, เสร็จสิ้น)
* **LINE Integration:** รับข้อมูลแจ้งซ่อมจาก LINE Webhook และสร้าง Ticket ใน Odoo ทันที
* **Smart Dashboard:** 
    * **Kanban Board:** บริหารจัดการงานซ่อมแบบ Drag & Drop
    * **Analytics:** กราฟสรุปสัดส่วนทรัพย์สินและสถิติการซ่อม (Pie Chart / Bar Chart)
    * **Pivot Table:** ตารางสรุปข้อมูลเชิงลึก

## 🚀 ขั้นตอนการติดตั้ง (Setup Instructions)

1. **เตรียมไฟล์ Environment:**
คัดลอกไฟล์ตัวอย่างและตั้งค่า Key ต่างๆ (เช่น LINE Token, ฐานข้อมูล):
```bash
cp .env.example .env
```

2. **เริ่มต้นระบบด้วย Docker Compose:**
รันคำสั่งนี้ภายใน WSL (Debian):
```bash
./test_infrastructure.sh
```

3. **การเข้าใช้งาน:**
* **Odoo 18:** [http://localhost:8069](http://localhost:8069) (User: `admin` / Pass: `admin`)
* **LINE Gateway (Webhook):** [http://localhost:5000/callback](http://localhost:5000/callback)

## 📂 โครงสร้างโปรเจกต์ (Project Structure)

* `src/hospital_maint_module/`: โมเดล, หน้าจอ และ Dashboard ใน Odoo
* `src/hospital_maint_module/scripts/`: สคริปต์ Python สำหรับเชื่อมต่อ LINE Messaging API
* `Dockerfile.gateway`: ไฟล์สร้าง Container สำหรับระบบ Webhook

## 🔒 กฎความปลอดภัยและการ Commit (Git Workflow)

* ใช้ **Conventional Commits** (`feat:`, `fix:`, `docs:`)
* ตรวจสอบความลับด้วย `git status` ก่อน Commit ทุกครั้ง
* อัปเดตเอกสารและ `.env.example` เสมอเมื่อมีการเปลี่ยนแปลงโครงสร้าง

---
**สถานะปัจจุบัน:** ระบบสมบูรณ์พร้อมใช้งาน (Phase 1: Asset & Maintenance Tracking)
