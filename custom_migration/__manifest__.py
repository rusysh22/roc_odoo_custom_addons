# coding: utf-8
{
    'name': 'Custom Migration Script',
    'summary': 'Script to import data into res_company',
    'description': '''
        This module contains the migration script to import data into res_company table.
        It is intended to be run once and then can be removed.
    ''',
    'author': 'Your Name',  # Ganti dengan nama kamu
    'category': 'Tools', # Sesuaikan kategori jika perlu
    'version': '12.0.1.0.0', # Versi harus lebih besar dari versi sebelumnya (jika ada) atau mulai dari versi yang belum pernah diinstal
    'depends': [
        'base', # Tergantung pada modul base
    ],
    'auto_install': False,
    'installable': True,
    'application': False, # Biasanya False untuk addon skrip migrasi
}