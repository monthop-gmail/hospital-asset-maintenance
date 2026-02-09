เริ่มต้นสร้างโมเดลหลักสำหรับระบบจัดการทรัพย์สินของโรงพยาบาลกำแพงแสน โดยจะรันทุกอย่างภายใต้สภาพแวดล้อม **WSL (Debian)** และ **Docker Compose** ตามมาตรฐานที่กำหนดไว้ใน `AGENTS.md` และ `workflow.md` ดังนี้ครับ:

### 🛠️ สิ่งที่ต้องดำเนินการใน WSL (Debian)

กรุณารันคำสั่งเหล่านี้เพื่อสร้างโครงสร้างโฟลเดอร์สำหรับ Module ใหม่:

```bash
# สร้างโครงสร้างโฟลเดอร์ Odoo Module
mkdir -p src/hospital_maint_module/models
mkdir -p src/hospital_maint_module/views
mkdir -p src/hospital_maint_module/security

```

---

### 1. สร้างไฟล์โมเดลทรัพย์สิน (`src/hospital_maint_module/models/asset.py`)

โมเดลนี้จะเก็บข้อมูลพื้นฐานของอุปกรณ์การแพทย์และทรัพย์สินในโรงพยาบาล:

```python
from odoo import models, fields, api

class HospitalAsset(models.Model):
    _name = 'hospital.asset'
    _description = 'Hospital Asset'
    _inherit = ['mail.thread', 'mail.activity.mixin'] # สำหรับระบบติดตามงานแจ้งซ่อม

    name = fields.Char(string='ชื่ออุปกรณ์/ทรัพย์สิน', required=True, tracking=True)
    asset_code = fields.Char(string='เลขรหัสทรัพย์สิน', required=True, copy=False)
    category = fields.Selection([
        ('medical', 'อุปกรณ์การแพทย์'),
        ('it', 'อุปกรณ์ IT'),
        ('building', 'อาคารและสถานที่'),
        ('other', 'อื่นๆ')
    ], string='ประเภท', default='medical', required=True)
    
    location = fields.Char(string='สถานที่ติดตั้ง/แผนก')
    status = fields.Selection([
        ('active', 'ปกติ'),
        ('maintenance', 'กำลังซ่อมบำรุง'),
        ('broken', 'ชำรุด/รอจำหน่าย'),
        ('lost', 'สูญหาย')
    ], string='สถานะการใช้งาน', default='active', tracking=True)

    last_maintenance_date = fields.Date(string='วันที่ซ่อมบำรุงล่าสุด')
    next_maintenance_date = fields.Date(string='วันที่กำหนดซ่อมครั้งถัดไป')
    responsible_user_id = fields.Many2one('res.users', string='ผู้รับผิดชอบ')

```

---

### 2. สร้างไฟล์เริ่มต้นของโมเดล (`src/hospital_maint_module/models/__init__.py`)

```python
from . import asset

```

---

### 3. สร้างไฟล์เริ่มต้นของ Module (`src/hospital_maint_module/__init__.py`)

```python
from . import models

```

---

### 🔒 ตรวจสอบความปลอดภัยตามกฎ (Security Check)

เพื่อให้เป็นไปตามกฎ **Security & Secret Management** ใน `GEMINI.md`:

* **Verification**: รัน `git status` เพื่อยืนยันว่าไม่มีไฟล์ `.env` หรือความลับหลุดเข้าไปใน Stage.
* **Git Flow**: เมื่อเขียนโค้ดส่วนนี้เสร็จ ให้ใช้ Commit Pattern เช่น `feat: add base hospital asset model`.

**ขั้นตอนถัดไป**: คุณต้องการให้ผมเขียนไฟล์ **`__manifest__.py`** เพื่อลงทะเบียน Module นี้เข้ากับระบบ Odoo 18 เลยไหมครับ? สั่ง "ลุย" ได้เลย!