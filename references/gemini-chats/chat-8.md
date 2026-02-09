เพื่อให้เป็นไปตามกฎเหล็กใน `AGENTS.md` และ `workflow.md` ที่เราวางไว้ ผมจะเริ่มดำเนินการสร้างระบบเชื่อมต่อกับ **LINE Messaging API** ภายในสภาพแวดล้อม **WSL (Debian)** เพื่อรองรับการแจ้งซ่อมจากเจ้าหน้าที่โรงพยาบาลกำแพงแสนครับ

### 🛠️ สิ่งที่ต้องดำเนินการใน WSL (Debian)

รันคำสั่งเพื่อสร้างโฟลเดอร์สำหรับเก็บสคริปต์เชื่อมต่อภายนอก:

```bash
mkdir -p src/hospital_maint_module/scripts

```

---

### 1. อัปเดต `.env.example` (Security First)

เราต้องระบุตัวแปรสำหรับ LINE OA ไว้ในไฟล์ตัวอย่างตามกฎการจัดการความลับ:

```text
# LINE Messaging API
LINE_CHANNEL_ACCESS_TOKEN=your_channel_access_token_here
LINE_CHANNEL_SECRET=your_channel_secret_here

# Odoo Connection (สำหรับ Script ภายนอก)
ODOO_URL=http://localhost:8069
ODOO_DB=odoo
ODOO_USER=admin
ODOO_PASSWORD=admin_password

```

---

### 2. สร้างไฟล์เชื่อมต่อ LINE OA (`src/hospital_maint_module/scripts/line_handler.py`)

สคริปต์นี้จะทำหน้าที่รับ Webhook จาก LINE และส่งข้อมูลเข้าสู่ระบบ Odoo:

```python
import os
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import xmlrpc.client

app = Flask(__name__)

# ดึงค่าจาก Environment Variables ตามกฎ Security
line_bot_api = LineBotApi(os.getenv('LINE_CHANNEL_ACCESS_TOKEN'))
handler = WebhookHandler(os.getenv('LINE_CHANNEL_SECRET'))

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    msg_text = event.message.text
    # ตัวอย่าง Logic: ถ้าพิมพ์ "แจ้งซ่อม: [รหัสทรัพย์สิน] [อาการ]"
    if msg_text.startswith("แจ้งซ่อม:"):
        # เชื่อมต่อ Odoo ผ่าน XML-RPC
        common = xmlrpc.client.ServerProxy(f"{os.getenv('ODOO_URL')}/xmlrpc/2/common")
        uid = common.authenticate(os.getenv('ODOO_DB'), os.getenv('ODOO_USER'), os.getenv('ODOO_PASSWORD'), {})
        
        # Logic การสร้าง Ticket ใน Odoo จะอยู่ตรงนี้
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text="ระบบได้รับข้อมูลการแจ้งซ่อมของท่านแล้ว กำลังดำเนินการตรวจสอบครับ")
        )

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

```

---

### 3. อัปเดต `docker-compose.yml` สำหรับระบบ Webhook

เพิ่ม Service สำหรับรัน Line Handler ร่วมกับ Odoo:

```yaml
  line-gateway:
    build:
      context: .
      dockerfile: Dockerfile.gateway
    environment:
      - LINE_CHANNEL_ACCESS_TOKEN=${LINE_CHANNEL_ACCESS_TOKEN}
      - LINE_CHANNEL_SECRET=${LINE_CHANNEL_SECRET}
    ports:
      - "5000:5000"
    networks:
      - hospital_network

```

---

### 🔒 ตรวจสอบความเรียบร้อยก่อน Push (Pre-push Checklist)

ตามกฎใน `workflow.md`:

1. **Verify Secrets**: ตรวจสอบว่าไม่มี API Key จริงหลุดเข้าไปในโค้ด
2. **Update README.md**: เพิ่มวิธีการตั้งค่า Webhook URL ใน LINE Developers Console
3. **Git Commit**: ใช้คำสั่ง `git commit -m "feat: add line messaging api gateway for maintenance tickets"`

**ตอนนี้ระบบพื้นฐานพร้อมสำหรับการทดสอบแล้วครับ** คุณต้องการให้ผมช่วยเขียนไฟล์ **`Dockerfile.gateway`** เพื่อสร้าง Container สำหรับตัวเชื่อมต่อ LINE นี้เลยไหมครับ? สั่ง "ลุย" ได้เลยจ้า!