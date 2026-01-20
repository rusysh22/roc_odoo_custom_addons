# -*- coding: utf-8 -*-
"""
Digital Product Model
"""

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ProductDigital(models.Model):
    """Model for digital products"""
    _name = 'product.digital'
    _description = 'Digital Product'
    _order = 'name'
    
    name = fields.Char(string='Product Name', required=True)
    code = fields.Char(string='Product Code', required=True, copy=False, unique=True)
    price = fields.Float(string='Unit Price', required=True)
    tax_percent = fields.Float(string='Tax Percentage', default=0.0, help='Tax percentage to be applied to the unit price')
    total_price_with_tax = fields.Float(
        string='Total Price with Tax',
        compute='_compute_total_price_with_tax',
        store=True,
        digits=(16, 2),
        help='Calculated total price including tax percentage (Unit Price × (1 + Tax % / 100))'
    )
    total_price_with_tax_display = fields.Html(
        string='Total Price with Tax',
        compute='_compute_total_price_with_tax_display',
        help='Rounded total price with hover for full precision value'
    )
    description = fields.Text(string='Description')
    delivery_method = fields.Selection([
        ('download', 'Download'),
        ('streaming', 'Streaming'),
        ('api_access', 'API Access')
    ], string='Delivery Method', default='download')
    
    @api.constrains('price')
    def _check_positive_price(self):
        """Validate that price is positive"""
        for product in self:
            if product.price < 0:
                raise ValidationError(_("Price must be positive."))

    @api.constrains('tax_percent')
    def _check_positive_tax_percent(self):
        """Validate that tax percentage is not negative"""
        for product in self:
            if product.tax_percent < 0:
                raise ValidationError(_("Tax percentage cannot be negative."))

    @api.multi
    @api.depends('price', 'tax_percent')
    def _compute_total_price_with_tax(self):
        """Compute total price including tax"""
        for product in self:
            if product.price and product.tax_percent >= 0:
                product.total_price_with_tax = round(product.price * (1 + product.tax_percent / 100.0), 2)
            else:
                product.total_price_with_tax = round(product.price, 2)

    @api.multi
    @api.depends('price', 'tax_percent')
    def _compute_total_price_with_tax_display(self):
        """Compute HTML for total price with tax that shows formula on hover"""
        for product in self:
            # Calculate the precise value without rounding for the tooltip
            precise_value = product.price * (1 + product.tax_percent / 100.0) if product.price and product.tax_percent >= 0 else product.price

            # Integer rounded value for display
            integer_value = int(round(precise_value))

            # Format both values with thousands separator
            formatted_display = f"{integer_value:,}"
            formatted_precise = f"{precise_value:,.2f}"  # Show 2 decimal places with thousands separator in tooltip

            product.total_price_with_tax_display = (
                f'<span title="Precise Value: {formatted_precise}" '
                f'style="cursor: pointer; font-weight: bold;">'
                f'{formatted_display}'
                f'</span>'
            )

    @api.model
    def create(self, vals):
        """Override create to ensure unique product codes"""
        if 'code' in vals:
            existing = self.search([('code', '=', vals['code'])])
            if existing:
                raise ValidationError(_("Product code must be unique."))
        return super(ProductDigital, self).create(vals)
    
    @api.multi
    def write(self, vals):
        """Override write to maintain unique product codes"""
        if 'code' in vals:
            existing = self.search([('code', '=', vals['code']), ('id', '!=', self.id)])
            if existing:
                raise ValidationError(_("Product code must be unique."))
        return super(ProductDigital, self).write(vals)
    
    @api.multi
    def name_get(self):
        """Custom display name that includes product code"""
        result = []
        for record in self:
            name = '[%s] %s' % (record.code, record.name)
            result.append((record.id, name))
        return result