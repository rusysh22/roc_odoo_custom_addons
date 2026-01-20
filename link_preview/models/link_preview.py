# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, api
from odoo.http import request


class LinkPreview(models.AbstractModel):
    """
    Abstract model to add dynamic Open Graph and Twitter Card meta data
    to any page or record in Odoo.
    """
    _name = 'link.preview.mixin'
    _description = 'Link Preview Mixin'

    def get_link_preview_values(self):
        """
        Get the meta data values for link preview
        Override this method in concrete models to provide specific values
        """
        website = request.website if request else None
        return {
            'res_name': self.display_name if hasattr(self, 'display_name') else getattr(self, 'name', 'Odoo'),
            'res_description': getattr(self, 'description', 'Welcome to our Odoo website'),
            'res_image_url': website.image_url if website and hasattr(website, 'image_url') else '',
        }


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    def get_link_preview_values(self):
        """Override for product templates"""
        res = super(ProductTemplate, self).get_link_preview_values()
        # Gunakan gambar produk utama jika tersedia
        image_url = ''
        if self.image:
            image_url = "/web/image/product.template/{}/image".format(self.id)
        elif self.product_variant_ids and self.product_variant_ids[0].image:
            image_url = "/web/image/product.product/{}/image".format(self.product_variant_ids[0].id)
        
        res.update({
            'res_name': self.name,
            'res_description': self.description_sale or self.name,
            'res_image_url': image_url,
        })
        return res


class ProductProduct(models.Model):
    _inherit = 'product.product'

    def get_link_preview_values(self):
        """Override for product products"""
        res = super(ProductProduct, self).get_link_preview_values()
        # Gunakan gambar produk jika tersedia
        image_url = ''
        if self.image:
            image_url = "/web/image/product.product/{}/image".format(self.id)
        
        res.update({
            'res_name': self.name,
            'res_description': self.description_sale or self.name,
            'res_image_url': image_url,
        })
        return res


class WebsitePage(models.Model):
    _inherit = 'website.page'

    def get_link_preview_values(self):
        """Override for website pages"""
        res = super(WebsitePage, self).get_link_preview_values()
        # Ambil deskripsi dari konten halaman jika tersedia
        description = self.header or self.url or 'Check out this page'
        
        res.update({
            'res_name': self.name,
            'res_description': description,
            'res_image_url': self.website_image_url or '',
        })
        return res


# Tambahkan method ke model Website untuk integrasi dengan template
class Website(models.Model):
    _inherit = 'website'

    @api.multi
    def get_link_preview_context(self, record=None):
        """
        Method untuk mendapatkan konteks link preview berdasarkan record
        """
        context = {}
        
        if record:
            # Jika record memiliki mixin link preview, gunakan method tersebut
            if hasattr(record, 'get_link_preview_values'):
                context.update(record.get_link_preview_values())
            else:
                # Jika tidak, gunakan nilai default
                context.update({
                    'res_name': getattr(record, 'name', 'Odoo'),
                    'res_description': getattr(record, 'description', 'Welcome to our Odoo website'),
                })
        else:
            # Nilai default jika tidak ada record
            context.update({
                'res_name': self.name or 'Odoo Website',
                'res_description': 'Welcome to our Odoo website',
                'res_image_url': self.image_url if hasattr(self, 'image_url') else '',
            })
        
        return context


# Tambahkan method ke model Product untuk mengakses data dengan lebih mudah
class ProductPublic(models.Model):
    _inherit = 'product.template'

    @api.multi
    def _website_show_stock(self):
        """Method tambahan untuk kebutuhan website"""
        # Ini hanya untuk kompatibilitas jika diperlukan
        return self.website_published


class ProductProductPublic(models.Model):
    _inherit = 'product.product'

    @api.multi
    def _website_show_stock(self):
        """Method tambahan untuk kebutuhan website"""
        # Ini hanya untuk kompatibilitas jika diperlukan
        return self.website_published