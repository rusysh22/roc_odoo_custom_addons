# -*- coding: utf-8 -*-
"""
Subscription Order Model
"""

from odoo import api, fields, models, _
from datetime import datetime, timedelta
from odoo.exceptions import UserError, ValidationError


class SubscriptionOrder(models.Model):
    """Model for subscription orders"""
    _name = 'subscription.order'
    _description = 'Subscription Order'
    _order = 'reference desc'
    
    @api.model
    def _get_next_reference(self):
        """Generate next subscription reference"""
        return self.env['ir.sequence'].next_by_code('subscription.order') or _('New')
    
    reference = fields.Char(
        string='Reference',
        required=True,
        default=_get_next_reference,
        copy=False
    )
    customer_id = fields.Many2one(
        'customer.partner',
        string='Customer',
        required=True
    )
    product_id = fields.Many2one(
        'product.digital',
        string='Product',
        required=True
    )
    start_date = fields.Date(string='Start Date', required=True)
    end_date = fields.Date(string='End Date')
    period_months = fields.Integer(
        string='Period (Months)',
        required=True,
        default=1
    )
    recurring_price = fields.Float(
        string='Recurring Price',
        required=True
    )
    status = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True)
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Set recurring price to product price when product is selected"""
        if self.product_id:
            self.recurring_price = self.product_id.price
    
    @api.onchange('start_date', 'period_months')
    def _onchange_dates(self):
        """Auto-calculate end date based on start date and period"""
        if self.start_date and self.period_months:
            start_date = fields.Date.from_string(self.start_date)
            # Calculate end date based on period in months
            import calendar
            year = start_date.year
            month = start_date.month + self.period_months
            day = start_date.day
            
            # Handle year overflow
            while month > 12:
                year += 1
                month -= 12
            
            # Handle days in month overflow (e.g. Jan 31 + 1 month = Feb 28/29)
            max_day = calendar.monthrange(year, month)[1]
            if day > max_day:
                day = max_day
            
            end_date = fields.Date.to_string(fields.Date.new(year, month, day))
            self.end_date = end_date
    
    @api.constrains('start_date', 'end_date', 'period_months')
    def _check_dates(self):
        """Validate that dates are consistent"""
        for subscription in self:
            if subscription.start_date and subscription.end_date:
                if fields.Date.from_string(subscription.start_date) > fields.Date.from_string(subscription.end_date):
                    raise ValidationError(_("End date must be after start date."))
    
    @api.constrains('recurring_price')
    def _check_positive_price(self):
        """Validate that recurring price is positive"""
        for subscription in self:
            if subscription.recurring_price < 0:
                raise ValidationError(_("Recurring price must be positive."))
    
    def action_confirm(self):
        """Confirm subscription order"""
        for record in self:
            record.status = 'active'
    
    def action_start(self):
        """Start subscription"""
        for record in self:
            record.status = 'active'
    
    def action_pause(self):
        """Pause subscription"""
        for record in self:
            record.status = 'paused'
    
    def action_cancel(self):
        """Cancel subscription"""
        for record in self:
            record.status = 'cancelled'

    def action_generate_invoice(self):
        """Generate invoice for this subscription"""
        # This method is intended to be called by the cron job
        self.ensure_one()
        if self.status == 'active':
            # Check if today is the invoice generation date
            from datetime import datetime
            today = fields.Date.context_today(self)
            
            # Check if an invoice already exists for this subscription
            last_invoice = self.env['subscription.invoice'].search([
                ('subscription_id', '=', self.id)
            ], order='date_invoice desc', limit=1)
            
            if not last_invoice:
                # Generate first invoice based on start date
                next_invoice_date = self.start_date
            else:
                # Calculate next invoice date based on period
                import calendar
                last_date = fields.Date.from_string(last_invoice.date_invoice)
                next_month = last_date.month + self.period_months
                year = last_date.year
                
                while next_month > 12:
                    year += 1
                    next_month -= 12
                
                # Handle day overflow (e.g. Jan 31 -> Feb 28)
                day = last_date.day
                max_day = calendar.monthrange(year, next_month)[1]
                if day > max_day:
                    day = max_day
                
                next_invoice_date = fields.Date.to_string(fields.Date.new(year, next_month, day))
            
            # Only generate invoice if today is past or equal to the next invoice date
            if today >= next_invoice_date:
                self.env['subscription.invoice'].create({
                    'subscription_id': self.id,
                    'date_invoice': today,
                    'amount_total': self.recurring_price,
                    'ref': self.env['ir.sequence'].next_by_code('subscription.invoice') or _('New')
                })
    
    @api.model
    def cron_generate_invoices(self):
        """Cron job to generate invoices for all active subscriptions"""
        active_subscriptions = self.search([('status', '=', 'active')])
        for subscription in active_subscriptions:
            subscription.action_generate_invoice()