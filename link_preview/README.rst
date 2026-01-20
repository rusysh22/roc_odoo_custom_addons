<!-- 
Petunjuk Manual untuk Link Preview di Odoo 11

Karena struktur template di Odoo 11 berbeda dan tidak bisa menggunakan inheritance 
secara langsung ke elemen head dari website.layout, kita menyediakan template 
yang bisa dipanggil secara manual di halaman-halaman tertentu.

CARA PENGGUNAAN:

Untuk menambahkan link preview ke halaman produk, edit template produk Anda dan 
tambahkan panggilan ke template link preview:

1. Untuk halaman produk:
Tambahkan di dalam tag <head> template produk Anda:
<t t-call="link_preview.link_preview_product_meta_tags_manual" />

2. Untuk halaman umum:
Tambahkan di dalam tag <head> template Anda:
<t t-call="link_preview.link_preview_general_meta_tags_manual" />

Pastikan juga untuk mengatur variabel konteks yang dibutuhkan:
- Untuk produk: pastikan variabel 'product' tersedia
- Untuk halaman umum: pastikan variabel 'res_name', 'res_description', 'res_image_url' tersedia

Contoh implementasi untuk produk:
<t t-call="website.layout">
    <t t-call="link_preview.link_preview_product_meta_tags_manual" />
    <!-- Konten halaman Anda -->
</t>

Atau, tambahkan ke template yang sudah ada dengan inheritance:
<template id="custom_product_page" inherit_id="website_sale.product" name="Custom Product Page">
    <xpath expr="//t[@t-call='website.layout']" position="replace">
        <t t-call="website.layout">
            <t t-call="link_preview.link_preview_product_meta_tags_manual" />
            <!-- Simpan konten asli atau ganti dengan konten Anda -->
        </t>
    </xpath>
</template>
-->