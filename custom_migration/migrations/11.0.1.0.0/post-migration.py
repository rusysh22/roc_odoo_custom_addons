# coding: utf-8
# Migration script untuk mengimpor res_company
import logging
from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)
_logger.setLevel(logging.DEBUG)

def run_company_import(env):
    """
    Fungsi utama untuk mengimpor data res_company.
    Dipanggil dari shell.
    """
    _logger.info("=== STARTING MANUAL COMPANY IMPORT SCRIPT ===")

    # --- GANTI DATA INI DENGAN DATA KAMU ---
    companies_to_create = [
        {
            'name': 'Company Gamma',
            'email': 'info@gamma.com',
            'phone': '+1111111111',
        },
        # Tambahkan lebih banyak dictionary untuk setiap company
    ]

    # --- AKSI ---
    created_count = 0
    for company_data in companies_to_create:
        try:
            company = env['res.company'].create(company_data)
            _logger.info(f"Created company: {company.name} (ID: {company.id})")
            created_count += 1
        except Exception as e:
            _logger.error(f"Error creating company with data {company_data}: {e}", exc_info=True)

    _logger.info(f"=== MANUAL COMPANY IMPORT COMPLETED. Created {created_count} companies. ===")


# Fungsi migrate tetap ada untuk kompatibilitas migrasi, tapi tidak digunakan dalam pendekatan manual ini.
def migrate(cr, version):
    _logger.info("Migration script loaded, but not executed automatically.")
    # Fungsi ini tidak akan dipanggil otomatis dalam skenario ini.
