{
    'name': 'Burqan Invoice Report',
    'version': '18.0.1.2.0',
    'category': 'Accounting/Accounting',
    'summary': 'Custom bilingual invoice PDF report for Burqan',
    'description': """
        Redesigns the customer invoice PDF report with a bilingual
        Arabic/English layout matching the Burqan brand guidelines.
    """,
    'depends': ['account', 'l10n_jo_edi'],
    'data': [
        'views/report_invoice.xml',
        'views/report_invoice_standard.xml',
        'views/report_invoice_jofotara.xml',
    ],
    'assets': {},
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
