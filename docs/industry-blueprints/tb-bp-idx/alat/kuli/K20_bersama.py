"""K20: definisi bersama (akun tambahan) untuk tambal_k20_blok.py dan bangun_K20.py.
Dimuat dengan exec(open(...).read()); tanpa angka bisnis. Kunci akun berawalan K20_."""
AKUN_K20 = [
    ("K20_LIAB_DISKON", "Liabilitas rabat, insentif, dan potongan dagang terutang", 2, "liabilitas"),
    ("K20_LIAB_RETUR", "Liabilitas pengembalian dan retur terutang", 2, "liabilitas"),
    ("K20_PIUTANG_BRUTO", "Piutang usaha – tagihan bruto atas rabat dan retur terutang", 2, "aset"),
    ("K20_ASET_HAK_KEMBALI", "Aset hak pengembalian barang", 2, "aset"),
    ("K20_BEBAN_HAK_KEMBALI", "Beban pokok – penyesuaian hak pengembalian barang", 2, "beban"),
    ("K20_UTANG_PPNBM", "Utang PPnBM dipungut dari pembeli", 2, "liabilitas"),
    ("K20_PIUTANG_PPNBM", "Piutang PPnBM dari pembeli", 2, "aset"),
    ("K20_BEBAN_AMORT_LUAR_HPP", "Beban amortisasi pengembangan produk di luar beban pokok", 2, "beban"),
]
