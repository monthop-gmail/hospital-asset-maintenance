{
    'name': 'Hospital Asset Maintenance (KPS)',
    'version': '18.0.1.0.0',
    'summary': 'ระบบจัดการและซ่อมบำรุงทรัพย์สิน โรงพยาบาลกำแพงแสน',
    'author': 'monthop-gmail',
    'website': 'https://github.com/monthop-gmail/hospital-asset-maintenance',
    'category': 'Operations',
    'depends': ['base', 'mail', 'board'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/asset_views.xml',
        'views/maintenance_ticket_views.xml',
        'views/dashboard_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
