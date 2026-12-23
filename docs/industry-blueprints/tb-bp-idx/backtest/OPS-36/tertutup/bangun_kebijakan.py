"""Membangun KEBIJAKAN.md OPS-36 dari kebijakan E1 OPS-29 (sudah lulus mandor; registry L1/L2-E1/L2-IF identik),
dengan mengganti bagian B-E seluruhnya (bagian_BE.md), angka lapis umum yang berubah, serta bagian O dan P (bagian_OP.md).
Setiap penggantian diperiksa (teks lama harus ada tepat satu kali)."""
TT = '/home/claude/backtest/OPS-36/tertutup/'
SRC = TT + 'BAHAN-KEBIJAKAN-OPS-29-beku.md'  # salinan beku OPS-29 sebelum revisi 10
import sys
DST = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/OPS-36/KEBIJAKAN.md'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120])
    s = s.replace(a, b)


def rep_blok(awal, akhir, baru):
    global s
    assert s.count(awal) == 1, awal
    i = s.index(awal); j = s.index(akhir, i)
    s = s[:i] + baru + s[j:]


# ---------------- kepala
rep_blok('# KEBIJAKAN AKUNTANSI', '\nPembaca:', '''# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-36 (distributor perangkat TI dua tingkat: impor dalam USD dari dua prinsipal, satu gudang pusat, jual ke reseller, proyek special bid, dan system integrator)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus OPS-36 (harga daftar dan diskon, pemenuhan dan pesanan tertahan kredit, RMA dan layak jual, garansi, rute armada dan jam awak, harga USD dengan bea dan angkut impor, stok pengaman dan tambahan target sell-in, selisih terima dan opname, umur stok dan NRV, rebate target sell-in, MDF dan backend special bid, price protection, klaim rusak dan klaim ditolak, hari tagih klaim).''')
rep('Bagian B sampai E khusus engine E1 dan lapis khusus OPS-29.', 'Bagian B sampai E khusus engine E1 dan lapis khusus OPS-36.')

rep('(kapasitas, butuh unit dibeli D dan jam awak B)', '(kapasitas, butuh unit dibeli D dan trip B; jam awak per unit K-15b dihitung di sini, sesudah K-21)')

# ---------------- A
rep('Satuan produk adalah **unit** (kemasan jual terkecil yang dicatat; tidak ada konversi berat atau volume).',
    'Satuan produk adalah **unit** (satu perangkat atau satu kemasan komponen; tidak ada konversi berat atau volume).')
rep('Harga jual, harga faktur prinsipal, angkut masuk, dan tarif jasa adalah harga **tanpa PPN**.',
    'Harga jual, harga beli USD, bea masuk, angkut impor, dan tarif jasa adalah harga **tanpa PPN**.')
rep('pool gudang tunai dasar (termasuk listrik ruang pendingin dan pemeliharaan alat pendingin dari lapis khusus) dan ketiga tarif pool',
    'pool gudang tunai dasar dan ketiga tarif pool')
rep('harga jual, harga faktur prinsipal, diskon on-faktur, angkut masuk, insentif dan kompensasi per unit, tarif jasa angkut per unit,',
    'harga jual, harga beli USD, kurs, bea masuk, angkut impor, insentif (MDF dan backend) dan kompensasi per unit, tarif jasa angkut per unit,')
rep('harga faktur neto per unit (sesudah diskon on-faktur), **tidak** termasuk angkut masuk (SKEN_BAHAN)',
    'harga beli impor per unit (harga USD × kurs × (1 + bea masuk)), **tidak** termasuk angkut impor (SKEN_BAHAN)')
rep_blok('**K-09† Valuta asing.**', '\n---', '''**K-09† Valuta asing.** Model berbasis rupiah. Kurs per bulan (16.000, 16.250, 16.150 rupiah per USD) hanya dipakai untuk mengubah harga beli USD menjadi harga perolehan rupiah pada bulan pembelian (K-26). Utang usaha kepada prinsipal dihitung dalam rupiah dari nilai pembelian (K-91) dan **tidak** direvaluasi; tidak ada laba rugi selisih kurs atas pembelian. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; pada masukan ini porsi valas seluruhnya kosong, jadi laba selisih kurs nol.
Input: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.
''')

# ---------------- B sampai E diganti seluruhnya
rep_blok('## B. Penjualan, pendapatan, dan beban penjualan engine', '## F. Beban penjualan',
         open(TT + 'bagian_BE.md', encoding='utf-8').read())

# ---------------- F
rep('Di OPS-29 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)', 'Di OPS-36 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)')
rep('Di OPS-29 pos ini **kosong (nol)**: komisi kanal toko obat dan e-katalog dihitung engine sebagai biaya saluran (K-15).',
    'Di OPS-36 pos ini **kosong (nol)**: komisi ketiga kanal dihitung engine sebagai biaya saluran (K-15).')
rep('Di masukan ini hanya kanal apotek, 2 juta per bulan.', 'Di masukan ini hanya kanal reseller, 40 juta per bulan.')
rep('+ penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama, sampai bulan sebelum dilepas) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).',
    '+ penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama sampai bulan sebelum dilepas, dan aset hak guna kantor cabang penjualan mulai Februari, K-64) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + jumlah atas produk dari beban garansi (K-15c). **Seluruh** beban penjualan engine, termasuk biaya saluran dan garansi, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).')

# ---------------- H
rep('Di masukan ini `terima` berbasis BORONG (250 per unit ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM (tarif 18.000 per jam). Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit (K-15b). Aktivitas berbasis BULANAN tidak menimbulkan upah harian.',
    'Di masukan ini `terima` berbasis BORONG (500 per unit ditangani), `simpan` dan `muat dan kirim` BULANAN, dan `ambil dan kemas` dan `retur` berbasis JAM (tarif 18.000 per jam). Aktivitas berbasis BULANAN tidak menimbulkan upah harian; karena itu jam awak (K-15b) tidak menimbulkan upah harian di paket ini.')
rep('(gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG)', '(gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG)')

# ---------------- I
rep('Di masukan ini ruang pendingin tambahan dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.',
    'Di masukan ini rak gudang tambahan dibelanjakan Januari (400 juta) dan Februari (300 juta) dan siap pakai Februari.')
rep('Contoh: ruang pendingin tambahan (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.',
    'Contoh: rak gudang tambahan (700 − 30 juta) ÷ 60 ≈ 11,17 juta per bulan mulai Februari.')
rep('- PABRIK (rak dan alat angkut gudang, ruang pendingin tambahan) ke pool penyusutan',
    '- PABRIK (rak dan alat angkut gudang, rak gudang tambahan) ke pool penyusutan')
rep('- JUAL (kendaraan operasional lama) ke beban penjualan;', '- JUAL (kendaraan operasional lama) ke beban penjualan, bersama penyusutan aset hak guna kantor cabang penjualan (K-64);')

# ---------------- J
rep_blok('**K-64† Sewa (PSAK 116).**', '- Arus kas:', '''**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa kantor cabang penjualan (tujuan **JUAL**) mulai Februari, 25 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena tujuannya JUAL, penyusutan aset hak guna masuk **beban penjualan** (K-44), bukan pool gudang.
''')
rep('(di masukan ini sisa masa kosong: 6 juta ÷ 12 = 0,5 juta per bulan)', '(di masukan ini sisa masa kosong: 30 juta ÷ 12 = 2,5 juta per bulan)')

# ---------------- K
rep_blok('Di masukan ini saldo pembuka revolver 100 juta;', '\nInput: L1.12.JENIS (= REVOLVER)',
         'Di masukan ini saldo pembuka revolver nol. Januari: kas sebelum revolver di atas kas minimum dan tidak ada saldo untuk dilunasi, jadi revolver tidak bergerak (kas akhir sekitar 4,21 M). Februari: revolver ditarik sekitar 2,76 M sehingga kas akhir tepat sama dengan kas minimum (3 M). Maret: seluruh saldo revolver dilunasi dan kas akhir di atas minimum (sekitar 6,40 M). Plafon (15 M) tidak tercapai.')

# ---------------- L
rep('Di masukan ini saldo PPN positif di ketiga bulan.', 'Di masukan ini saldo PPN positif di ketiga bulan.')
rep('Di masukan ini saldo positif di ketiga bulan.', 'Di masukan ini saldo negatif (lebih bayar) di ketiga bulan, karena angsuran PPh 25 (150 juta per bulan) lebih besar dari beban pajak kini; saldo negatif itu tetap mengurangi liabilitas modal kerja.')
rep('Tidak ada penghasilan final di OPS-29 (nol).', 'Tidak ada penghasilan final di OPS-36 (nol).')
rep('+ seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus).',
    '+ seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban garansi, beban penjualan khusus).')

# ---------------- M
rep('Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (rumah sakit dan klinik 1%, toko obat dan e-katalog 0,5%, apotek kosong).',
    'Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (reseller 0,4%, proyek special bid 0,2%, system integrator 0,3%).')
rep('Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi.',
    'Uang muka pelanggan (per kanal; di masukan ini hanya uang muka proyek special bid 500, 600, 400 juta) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi.')

# ---------------- O dan P diganti seluruhnya
i = s.index('## O. Pos rincian, akun TB laba rugi, dan pos memo')
s = s[:i] + open(TT + 'bagian_OP.md', encoding='utf-8').read()

assert 'OPS-29' not in s and 'OPS29' not in s, [l for l in s.splitlines() if 'OPS-29' in l or 'OPS29' in l]
for kata in ['apotek', 'rumah sakit', 'toko obat', 'pendingin', 'gudang transit', 'obat keras']:
    assert kata not in s, kata
open(DST, 'w', encoding='utf-8').write(s)
print('baris', s.count('\n'))
