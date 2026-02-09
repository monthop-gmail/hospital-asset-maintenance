from odoo import models, fields, api

class HospitalMaintenanceTicket(models.Model):
    _name = 'hospital.maintenance.ticket'
    _description = 'Maintenance Ticket'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='เลขที่ใบแจ้งซ่อม', required=True, copy=False, readonly=True, default='New')
    asset_id = fields.Many2one('hospital.asset', string='ทรัพย์สิน', required=True, tracking=True)
    asset_code = fields.Char(related='asset_id.asset_code', string='รหัสทรัพย์สิน', readonly=True)
    
    description = fields.Text(string='อาการเสีย/รายละเอียด', required=True)
    reporter_name = fields.Char(string='ชื่อผู้แจ้งซ่อม')
    priority = fields.Selection([
        ('0', 'ปกติ'),
        ('1', 'เร่งด่วน'),
        ('2', 'ฉุกเฉิน')
    ], string='ความสำคัญ', default='0', tracking=True)
    
    state = fields.Selection([
        ('draft', 'รอดำเนินการ'),
        ('in_progress', 'กำลังซ่อม'),
        ('repaired', 'ซ่อมเสร็จสิ้น'),
        ('cancelled', 'ยกเลิก')
    ], string='สถานะ', default='draft', tracking=True)

    date_reported = fields.Datetime(string='วันที่แจ้ง', default=fields.Datetime.now)
    date_finished = fields.Datetime(string='วันที่ซ่อมเสร็จ')

    def action_in_progress(self):
        self.write({'state': 'in_progress'})

    def action_done(self):
        self.write({
            'state': 'repaired',
            'date_finished': fields.Datetime.now()
        })

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('hospital.maintenance.ticket') or 'New'
        return super().create(vals_list)
