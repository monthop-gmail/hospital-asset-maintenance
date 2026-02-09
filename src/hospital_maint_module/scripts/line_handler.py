import os
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import xmlrpc.client

app = Flask(__name__)

# ดึงค่าจาก Environment Variables
LINE_CHANNEL_ACCESS_TOKEN = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
LINE_CHANNEL_SECRET = os.getenv('LINE_CHANNEL_SECRET')
ODOO_URL = os.getenv('ODOO_URL')
ODOO_DB = os.getenv('ODOO_DB')
ODOO_USER = os.getenv('ODOO_USER')
ODOO_PASSWORD = os.getenv('ODOO_PASSWORD')

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

def get_odoo_client():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(ODOO_DB, ODOO_USER, ODOO_PASSWORD, {})
    models = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/object")
    return uid, models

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
    # รูปแบบ: "แจ้งซ่อม: [รหัสทรัพย์สิน] [อาการ]"
    if msg_text.startswith("แจ้งซ่อม:"):
        try:
            parts = msg_text.replace("แจ้งซ่อม:", "").strip().split(" ", 1)
            if len(parts) < 2:
                line_bot_api.reply_message(
                    event.reply_token,
                    TextSendMessage(text="กรุณาระบุรูปแบบ: แจ้งซ่อม: [รหัสทรัพย์สิน] [อาการเสีย]")
                )
                return

            asset_code = parts[0]
            issue_description = parts[1]

            uid, models = get_odoo_client()
            
            # ค้นหา Asset ID จาก Asset Code
            asset_ids = models.execute_kw(ODOO_DB, uid, ODOO_PASSWORD, 'hospital.asset', 'search', [[['asset_code', '=', asset_code]]])
            
            if not asset_ids:
                line_bot_api.reply_message(
                    event.reply_token,
                    TextSendMessage(text=f"ไม่พบรหัสทรัพย์สิน: {asset_code} ในระบบ")
                )
                return

            # สร้าง Maintenance Ticket
            ticket_id = models.execute_kw(ODOO_DB, uid, ODOO_PASSWORD, 'hospital.maintenance.ticket', 'create', [{
                'asset_id': asset_ids[0],
                'description': issue_description,
                'reporter_name': 'แจ้งผ่าน LINE OA'
            }])

            # ดึงเลขที่ใบแจ้งซ่อมที่สร้างขึ้น
            ticket_data = models.execute_kw(ODOO_DB, uid, ODOO_PASSWORD, 'hospital.maintenance.ticket', 'read', [ticket_id], {'fields': ['name']})
            ticket_name = ticket_data[0]['name']

            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text=f"รับแจ้งซ่อมเรียบร้อย! เลขที่ใบแจ้งซ่อม: {ticket_name}\nรหัสทรัพย์สิน: {asset_code}\nอาการ: {issue_description}")
            )

        except Exception as e:
            print(f"Error: {str(e)}")
            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text="ขออภัย ระบบขัดข้องชั่วคราว กรุณาลองใหม่ภายหลัง")
            )

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)