{
    'name': 'Custom Invoice Payment Info',
    'version': '11.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Enhance Payment Info Widget on Customer Invoice form',
    'description': """
        This module enhances the payment info widget on customer invoice form
        to display detailed payment status including draft state and credit note indicators.
    """,
    'author': 'Custom Development',
    'depends': [
        'account',
    ],
    'data': [
    ],
    'qweb': [
        'static/src/xml/account_payment.xml'
    ],
    'installable': True,
    'auto_install': False,
}