{
    "name": "Link Preview",
    "summary": "Rich Link Preview for Odoo 11",
    "description": """
Rich Link Preview
=================

This module adds Open Graph and Twitter Card meta tags to Odoo pages
to enable rich previews when links are shared on social media or messaging apps.

Due to differences in template structure in Odoo 11, this module provides 
templates that can be manually called in your page templates.
    """,
    "category": "Website",
    "version": "1.0",
    "depends": [
        "base",
        "website",
        "website_sale",  # Tambahkan website_sale untuk support e-commerce
    ],
    "data": [
        "views/website_link_preview_templates.xml",
        "views/website_link_preview_direct_template.xml",
        "data/link_preview_data.xml",
    ],
    "installable": True,
    "auto_install": False,
}