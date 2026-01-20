# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import http, _
from odoo.http import request
import json


class LinkPreviewController(http.Controller):
    """
    Controller untuk menangani permintaan link preview
    Biasanya digunakan oleh platform yang tidak bisa rendering JavaScript
    """
    
    @http.route('/link_preview', type='json', auth='public', methods=['POST'], csrf=False)
    def get_link_preview_data(self, url, **kwargs):
        """
        Endpoint untuk mendapatkan data link preview dalam format JSON
        Ini berguna untuk platform yang meminta data preview secara eksplisit
        """
        # Dalam implementasi nyata, Anda mungkin ingin mengambil data dari halaman yang dituju
        # Tapi untuk sekarang kita kembalikan data basic
        return {
            'title': 'Odoo Website',
            'description': 'Welcome to our Odoo website',
            'image': request.website.image_url if request.website and hasattr(request.website, 'image_url') else '',
            'url': url,
        }
    
    # Tambahkan method untuk menggabungkan meta tags dengan response
    def add_link_preview_to_response(self, response, record=None):
        """
        Tambahkan meta tags link preview ke response HTML
        """
        if hasattr(request, 'website') and request.website:
            # Dapatkan konteks link preview dari website
            link_preview_context = request.website.get_link_preview_context(record)
            
            # Gabungkan dengan context response
            if hasattr(response, 'template'):
                # Update template context
                response.qcontext.update(link_preview_context)
            elif hasattr(response, 'render_values'):
                # Update render values untuk template response
                response.render_values.update(link_preview_context)
        
        return response