{
    'name': 'DB Expiry Bypass (Local Dev Only)',
    'version': '1.0',
    'summary': 'Bypass Odoo Enterprise DB expiration warning',
    'description': 'Extends the database expiration date by 30 days monthly. For local/dev only.',
    'author': 'Your Name',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'data/cron.xml',
    ],
    'installable': True,
    'application': False,
}
