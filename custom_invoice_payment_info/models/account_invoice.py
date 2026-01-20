from odoo import api, models

class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    @api.multi
    def _get_payments_vals(self):
        # 1. Ambil data original
        original_vals = super(AccountInvoice, self)._get_payments_vals()
        
        for vals in original_vals:
            # Pastikan mengambil ID yang benar
            payment_id = vals.get('account_payment_id')
            
            if payment_id:
                payment = self.env['account.payment'].browse(payment_id)
                if payment.exists():
                    # Inject State
                    vals['state'] = payment.state
                    
                    # --- PERBAIKAN LOGIC CREDIT NOTE ---
                    # Cek apakah ini Refund berdasarkan arah uang dan partner
                    is_customer_refund = (payment.partner_type == 'customer' and payment.payment_type == 'outbound')
                    is_vendor_refund   = (payment.partner_type == 'supplier' and payment.payment_type == 'inbound')
                    
                    vals['is_credit_note'] = is_customer_refund or is_vendor_refund
                    # -----------------------------------

                    vals['payment_name'] = payment.name 
                    
                    # DEBUG (Hapus nanti)
                    print("DEBUG INJECTED:", vals['state'], vals['is_credit_note'])
                    
        return original_vals