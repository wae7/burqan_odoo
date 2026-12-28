{
    'name': 'Burqan Customer Price List',
    'version': '18.0.1.0.0',
    'category': 'Sales/Sales',
    'summary': 'Create, manage, and print customer price lists',
    'description': """
Customer Price List
===================
Standalone customer price lists under Sales → Reporting.
Independent from Odoo product pricelists, with a printable PDF
matching the Burqan price list layout.
    """,
    'author': 'Burqan',
    'license': 'LGPL-3',
    'depends': ['sale', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence.xml',
        'report/burqan_price_list_report.xml',
        'report/burqan_price_list_templates.xml',
        'views/burqan_price_list_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
