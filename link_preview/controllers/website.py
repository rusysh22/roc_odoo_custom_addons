# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import http
from odoo.http import request
from odoo.addons.website.models.website import slug


class LinkPreviewWebsiteController(http.Controller):
    """
    Controller untuk menangani link preview di semua halaman website
    """
    
    @http.route(['/*'], type='http', auth="public", website=True)
    def render_with_link_preview(self, **kwargs):
        """
        Ini adalah catch-all route untuk menambahkan meta tags preview ke semua halaman
        """
        # Fungsi ini akan dijalankan untuk setiap halaman website
        # Tapi karena ini terlalu umum, kita tidak bisa menggunakannya secara langsung
        # Kita hanya perlu mengembalikan pemrosesan ke handler aslinya
        pass


# Kita akan menggunakan method override di class Website untuk menangani hal ini
# Tapi karena Odoo 11 tidak support override di controller secara langsung,
# kita perlu menambahkan method ke model website