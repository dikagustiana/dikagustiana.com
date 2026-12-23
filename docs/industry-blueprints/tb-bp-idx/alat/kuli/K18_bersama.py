"""K18: definisi bersama (akun tambahan) untuk tambal_e2e3_blok.py dan bangun_K18.py.
Dimuat dengan exec(open(...).read()); tanpa angka bisnis. Kunci akun berawalan K18_."""
AKUN_K18 = [
    ("K18_PERS_PITA", "Persediaan pita cukai", 2, "aset"),
    ("K18_UTANG_CUKAI", "Utang cukai", 2, "liabilitas"),
    ("K18_UTANG_PAJAK_ROKOK", "Utang pajak rokok", 2, "liabilitas"),
    ("K18_BEBAN_CUKAI", "Beban pokok – cukai dan pajak rokok", 2, "beban"),
    ("K18_BEBAN_JAMINAN_CUKAI", "Beban keuangan – jaminan penundaan cukai", 2, "beban"),
    ("K18_BEBAN_GARANSI", "Beban pokok – garansi produk", 2, "beban"),
    ("K18_PROVISI_GARANSI", "Provisi garansi produk", 2, "liabilitas"),
    ("K18_ASET_PENGEMBANGAN", "Aset pengembangan produk – nilai tercatat neto", 2, "aset"),
    ("K18_BEBAN_AMORT_PENGEMBANGAN", "Beban pokok – amortisasi pengembangan produk", 2, "beban"),
    ("K18_KEMASAN_BEREDAR", "Kemasan beredar – nilai tercatat neto", 2, "aset"),
    ("K18_BEBAN_PENY_KEMASAN", "Beban pokok – penyusutan kemasan beredar", 2, "beban"),
    ("K18_BEBAN_HAPUS_KEMASAN", "Beban pokok – penghapusan kemasan beredar", 2, "beban"),
    ("K18_JAMINAN_KEMASAN", "Jaminan kemasan dari distributor", 2, "liabilitas"),
    ("K18_PDPT_JAMINAN_HANGUS", "Pendapatan – jaminan kemasan hangus", 2, "pendapatan"),
]
