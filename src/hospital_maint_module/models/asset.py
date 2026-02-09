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
