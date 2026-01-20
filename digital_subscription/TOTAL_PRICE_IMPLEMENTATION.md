# Dokumentasi Implementasi Field Total Price with Tax

## Gambaran Umum
Dokumentasi ini menjelaskan implementasi field-field yang diperlukan untuk menghitung dan menampilkan harga total dengan pajak pada modul `digital_subscription` dalam model `product.digital`.

## Field-field yang Diimplementasi

### 1. `tax_percent` (Float Field)
- **Tipe Field**: `fields.Float`
- **Deskripsi**: Field untuk menyimpan persentase pajak yang akan diterapkan pada harga unit
- **Default Value**: 0.0
- **Validasi**: Tidak boleh negatif
- **Contoh**: 10.5 untuk 10.5% pajak

```python
tax_percent = fields.Float(
    string='Tax Percentage', 
    default=0.0, 
    help='Tax percentage to be applied to the unit price'
)
```

### 2. `total_price_with_tax` (Computed Field)
- **Tipe Field**: `fields.Float`
- **Deskripsi**: Field komputasi yang menyimpan harga total termasuk pajak
- **Computed Method**: `_compute_total_price_with_tax`
- **Dependencies**: `'price', 'tax_percent'`
- **Store**: True (disimpan di database)
- **Format**: 2 desimal

```python
total_price_with_tax = fields.Float(
    string='Total Price with Tax', 
    compute='_compute_total_price_with_tax',
    store=True,
    digits=(16, 2),
    help='Calculated total price including tax percentage (Unit Price × (1 + Tax % / 100))'
)
```

### 3. `total_price_with_tax_display` (HTML Field)
- **Tipe Field**: `fields.Html`
- **Deskripsi**: Field HTML khusus untuk menampilkan harga yang menunjukkan nilai pembulatan integer dengan nilai presisi saat di-hover
- **Computed Method**: `_compute_total_price_with_tax_display`
- **Dependencies**: `'price', 'tax_percent'`
- **Fungsionalitas**:
  - Menampilkan nilai integer yang sudah dibulatkan dengan pemisah ribuan (misalnya: 1,234)
  - Menampilkan nilai presisi dengan 2 desimal dan pemisah ribuan saat di-hover (misalnya: 1,234.56)

```python
total_price_with_tax_display = fields.Html(
    string='Total Price with Tax',
    compute='_compute_total_price_with_tax_display',
    help='Rounded total price with hover for full precision value'
)
```

## Method-method Komputasi

### 1. `_compute_total_price_with_tax`
- **Deskripsi**: Menghitung harga total termasuk pajak
- **Rumus**: `price * (1 + tax_percent / 100.0)`
- **Pembulatan**: 2 desimal
- **Dependencies**: `'price', 'tax_percent'`

### 2. `_compute_total_price_with_tax_display`
- **Deskripsi**: Menghasilkan HTML untuk menampilkan nilai dengan fitur hover
- **Logika Tampilan**: 
  - Menampilkan `int(round(hasil_komputasi))` sebagai nilai integer
  - Pemisah ribuan diterapkan dengan format `f"{value:,}"`
- **Logika Hover**:
  - Menampilkan nilai presisi dengan format `f"{value:,.2f}"`
  - Menggunakan atribut `title` untuk efek hover
  - Pemisah ribuan juga diterapkan pada nilai presisi

## Validasi Field

### 1. `_check_positive_tax_percent`
- **Deskripsi**: Memvalidasi bahwa persentase pajak tidak negatif
- **Trigger**: `@api.constrains('tax_percent')`
- **Kesalahan**: Jika nilai kurang dari 0, menampilkan pesan "Tax percentage cannot be negative."

### 2. `_check_positive_price`
- **Deskripsi**: Memvalidasi bahwa harga tidak negatif
- **Trigger**: `@api.constrains('price')`
- **Kesalahan**: Jika nilai kurang dari 0, menampilkan pesan "Price must be positive."

## Integrasi View

### 1. Form View
- Field yang ditampilkan: `total_price_with_tax_display`
- Menyediakan pengalaman pengguna dengan fitur hover

### 2. Tree View
- Field yang ditampilkan: `total_price_with_tax`
- Lebih cocok untuk tampilan list karena HTML field tidak tampil dengan baik di tree views

### 3. Search View
- Field yang disertakan: `tax_percent`
- Untuk kemudahan pencarian dan filter berdasarkan persentase pajak

## Contoh Penggunaan

Jika harga unit adalah 1,000 dan pajak adalah 10.5%:
- `price`: 1000.0
- `tax_percent`: 10.5
- `total_price_with_tax`: 1105.00
- `total_price_with_tax_display` menampilkan: 1,105
- Saat di-hover: "1,105.00"

## Catatan Teknis

1. Penggunaan HTML field untuk fitur hover hanya direkomendasikan untuk form view, bukan untuk tree view
2. Pemformatan ribuan menggunakan format Python `f"{value:,}"`
3. Field komputasi menggunakan `@api.depends` untuk menentukan dependensi
4. Pembulatan dilakukan dengan `round(value, 2)` untuk 2 desimal
5. Validasi field penting untuk menjaga integritas data