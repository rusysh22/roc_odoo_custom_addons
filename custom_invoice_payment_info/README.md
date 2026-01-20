Custom Invoice Payment Info Module
===================================

Overview
--------
This module enhances the payment info widget on the customer invoice form in Odoo 11 to display detailed payment status information.

Features
--------
- Shows "(Waiting Confirm)" in orange for payments in 'draft' state
- Displays "[Credit Note]" in red for refund payments
- Maintains original functionality for all other payment states

Files Included
--------------
1. `__manifest__.py` - Module manifest with dependencies and assets
2. `__init__.py` - Module initialization
3. `models/__init__.py` - Models initialization
4. `models/account_invoice.py` - Enhanced _get_payments_vals method
5. `static/src/xml/account_payment.xml` - Extended payment info template

Installation
------------
1. Place the module folder in your addons path (custom_addons)
2. Restart Odoo server
3. Update the Apps list in Odoo interface
4. Install the "Custom Invoice Payment Info" module

Usage
-----
Once installed, the payment info widget (the 'i' icon on invoices) will display enhanced information:
- Regular posted payments appear normally (black text)
- Draft payments appear in orange with "(Waiting Confirm)" indicator
- Credit note payments appear in red with "[Credit Note]" indicator
- Draft credit note payments appear in red with "[Credit Note] (Waiting Confirm)"

Technical Details
-----------------
- Extends the `account.invoice` model
- Overrides the `_get_payments_vals` method to inject payment state and type
- Uses QWeb template extension to customize the payment info display
- Compatible with Odoo 11.0