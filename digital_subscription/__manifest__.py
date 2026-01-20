{
    'name': 'Digital Subscription Manager',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Manage digital products, customers, subscriptions, invoices and payments',
    'description': """
    A standalone module to manage digital subscriptions without dependencies on standard Odoo modules.
    Includes products, customers, subscriptions, invoices, and payment records.
    """,
    'author': 'Your Name',
    'depends': [
        'base',
    ],
    'data': [
        # Security files
        'security/res_groups.xml',
        'security/ir.model.access.csv',

        # Views - Actions must be loaded before menu items that reference them
        'views/product_digital_views.xml',
        'views/customer_partner_views.xml',
        'views/subscription_order_views.xml',
        'views/subscription_invoice_views.xml',
        'views/payment_record_views.xml',
        'views/reports.xml',
        'views/menu.xml',

        # Data files
        'data/cron_data.xml',
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}