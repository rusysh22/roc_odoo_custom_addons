# -*- coding: utf-8 -*-
"""
Subscription Invoice Model
"""

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class SubscriptionInvoice(models.Model):
    """Model for subscription invoices"""
    _name = 'subscription.invoice'
    _description = 'Subscription Invoice'
    _rec_name = 'ref'
    _order = 'date_invoice desc'
    
    @api.model
    def _get_next_reference(self):
        """Generate next invoice reference"""
        return self.env['ir.sequence'].next_by_code('subscription.invoice') or _('New')
    
    ref = fields.Char(
        string='Reference',
        required=True,
        default=_get_next_reference,
        copy=False
    )
    subscription_id = fields.Many2one(
        'subscription.order',
        string='Subscription',
        required=True
    )
    date_invoice = fields.Date(
        string='Invoice Date',
        required=True,
        default=fields.Date.context_today
    )
    amount_total = fields.Float(
        string='Total Amount',
        required=True
    )
    status = fields.Selection([
        ('open', 'Open'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue')
    ], string='Status', default='open', required=True)
    
    @api.onchange('subscription_id')
    def _onchange_subscription_id(self):
        """Set amount total based on subscription recurring price"""
        if self.subscription_id:
            self.amount_total = self.subscription_id.recurring_price
    
    @api.constrains('amount_total')
    def _check_positive_amount(self):
        """Validate that amount is positive"""
        for invoice in self:
            if invoice.amount_total < 0:
                raise ValidationError(_("Invoice amount must be positive."))
    
    def action_paid(self):
        """Mark invoice as paid"""
        for record in self:
            record.status = 'paid'
    
    def action_open(self):
        """Mark invoice as open"""
        for record in self:
            record.status = 'open'
    
    def action_overdue(self):
        """Mark invoice as overdue"""
        for record in self:
            record.status = 'overdue'
    
    @api.model
    def cron_check_overdue_invoices(self):
        """Cron job to check for overdue invoices"""
        from datetime import datetime, timedelta
        today = fields.Date.context_today(self)
        
        # Find invoices that are still open and past their due date
        overdue_invoices = self.search([
            ('status', '=', 'open'),
            ('date_invoice', '<', today)
        ])
        
        for invoice in overdue_invoices:
            # Calculate overdue period (for example, 30 days after invoice date)
            invoice_date = fields.Date.from_string(invoice.date_invoice)
            due_date = invoice_date + timedelta(days=30)  # 30 days credit period
            
            if today > due_date:
                invoice.status = 'overdue'