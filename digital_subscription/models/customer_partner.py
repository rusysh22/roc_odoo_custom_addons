# -*- coding: utf-8 -*-
"""
Customer Partner Model
"""

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import re


class CustomerPartner(models.Model):
    """Model for customers"""
    _name = 'customer.partner'
    _description = 'Customer Partner'
    _order = 'name'
    
    name = fields.Char(string='Customer Name', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    billing_address = fields.Text(string='Billing Address')
    
    @api.constrains('email')
    def _validate_email(self):
        """Validate email format"""
        for customer in self:
            if customer.email:
                # Simple email validation regex
                pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                if not re.match(pattern, customer.email):
                    raise ValidationError(_("Please enter a valid email address."))
    
    @api.constrains('phone')
    def _validate_phone(self):
        """Validate phone format"""
        for customer in self:
            if customer.phone:
                # Remove spaces, hyphens, parentheses, and plus signs for validation
                clean_phone = re.sub(r'[\s\-\(\)\+]', '', customer.phone)
                if not clean_phone.isdigit():
                    raise ValidationError(_("Phone number should only contain digits and standard separators (+, -, space, parentheses)."))
    
    @api.multi
    def name_get(self):
        """Custom display name that includes customer email if available"""
        result = []
        for record in self:
            name = record.name
            if record.email:
                name = '%s (%s)' % (record.name, record.email)
            result.append((record.id, name))
        return result