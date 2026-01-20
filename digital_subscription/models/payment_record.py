# -*- coding: utf-8 -*-
"""
Payment Record Model
"""

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
import re


class PaymentRecord(models.Model):
    """Model for payment records"""
    _name = 'payment.record'
    _description = 'Payment Record'
    _rec_name = 'ref'
    _order = 'date desc'
    
    @api.model
    def _get_next_reference(self):
        """Generate next payment reference"""
        return self.env['ir.sequence'].next_by_code('payment.record') or _('New')
    
    ref = fields.Char(
        string='Reference',
        required=True,
        default=_get_next_reference,
        copy=False
    )
    invoice_id = fields.Many2one(
        'subscription.invoice',
        string='Invoice',
        required=True
    )
    date = fields.Date(
        string='Payment Date',
        required=True,
        default=fields.Date.context_today
    )
    amount = fields.Float(
        string='Amount',
        required=True
    )
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('credit_card', 'Credit Card'),
        ('paypal', 'PayPal'),
        ('other', 'Other')
    ], string='Payment Method', default='other')
    
    @api.onchange('invoice_id')
    def _onchange_invoice_id(self):
        """Set default amount based on invoice total"""
        if self.invoice_id:
            # Calculate remaining balance from previous payments
            payments_for_invoice = self.search([('invoice_id', '=', self.invoice_id.id), ('id', '!=', self.id)])
            total_paid = sum(payment.amount for payment in payments_for_invoice)
            remaining_balance = self.invoice_id.amount_total - total_paid
            
            if remaining_balance > 0:
                self.amount = min(remaining_balance, self.invoice_id.amount_total)
            else:
                self.amount = 0.0
    
    @api.constrains('amount')
    def _check_amount(self):
        """Validate payment amount"""
        for record in self:
            if record.amount <= 0:
                raise ValidationError(_("Payment amount must be positive."))
    
    @api.constrains('invoice_id', 'amount')
    def _check_amount_vs_invoice(self):
        """Validate that payment doesn't exceed invoice balance"""
        for record in self:
            if record.invoice_id:
                # Calculate total payments made for this invoice (excluding this record if it's an update)
                payments_for_invoice = self.search([('invoice_id', '=', record.invoice_id.id)])
                if record.id:  # If this is an update, exclude current record from calculation
                    payments_for_invoice = payments_for_invoice.filtered(lambda p: p.id != record.id)
                
                total_paid = sum(payment.amount for payment in payments_for_invoice)
                remaining_balance = record.invoice_id.amount_total - total_paid
                
                if record.amount > remaining_balance:
                    raise ValidationError(_(
                        "Payment amount (%s) exceeds remaining invoice balance (%s)." % 
                        (record.amount, remaining_balance)
                    ))
    
    @api.multi
    def post_payment(self):
        """Post payment and update invoice status"""
        for record in self:
            if record.invoice_id:
                # Calculate total payments for this invoice
                payments_for_invoice = self.search([('invoice_id', '=', record.invoice_id.id)])
                total_payments = sum(payment.amount for payment in payments_for_invoice)
                
                # Update invoice status based on payment status
                if total_payments >= record.invoice_id.amount_total:
                    record.invoice_id.status = 'paid'
                elif total_payments > 0 and total_payments < record.invoice_id.amount_total:
                    record.invoice_id.status = 'open'
        
        return True
    
    @api.model
    def create(self, vals):
        """Override create to post payment after creation"""
        record = super(PaymentRecord, self).create(vals)
        record.post_payment()
        return record
    
    @api.multi
    def write(self, vals):
        """Override write to post payment after update"""
        result = super(PaymentRecord, self).write(vals)
        self.post_payment()
        return result