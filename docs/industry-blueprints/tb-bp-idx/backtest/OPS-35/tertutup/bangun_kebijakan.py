"""Membangun KEBIJAKAN.md OPS-35 dari kebijakan E1 OPS-29 (sudah lulus mandor; registry L1, L2-E1, L2-IF identik byte demi byte
dengan OPS-29, OPS-30, OPS-31, OPS-32, OPS-34). OPS-29 dipilih karena blok yang hidup paling mirip (jam awak, armada sendiri,
pesanan tertahan kredit, NRV, pembiayaan persediaan). Bagian B, D, O.1, O.3, P ditulis ulang (tertutup/bagian/); bagian lain
diganti per kalimat. Setiap penggantian diperiksa (teks lama harus ada tepat n kali)."""
import sys
T = '/home/claude/backtest/OPS-35/tertutup/bagian/'
# Bahan beku: salinan KEBIJAKAN OPS-29 sebelum revisi 10. Jangan diganti dengan berkas OPS-29 yang sekarang.
SRC = '/home/claude/backtest/OPS-35/tertutup/BAHAN-KEBIJAKAN-OPS-29-beku.md'
DST = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/OPS-35/KEBIJAKAN.md'  # argumen: tulis ke berkas lain untuk uji
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:150])
    s = s.replace(a, b)


def rep_blok(awal, akhir, baru):
    global s
    assert s.count(awal) == 1, awal
    i = s.index(awal); j = s.index(akhir, i)
    s = s[:i] + baru + s[j:]


def bag(n): return open(T + n, encoding='utf-8').read()


# ---------------- kepala
rep('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-29 (distributor farmasi dan alat kesehatan: beli dari dua prinsipal, simpan termasuk ruang pendingin, ambil dan kemas, kirim, jual ke tiga kanal)',
    '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-35 (distributor barang teknik industri: beli dalam USD dari pemasok impor dan lokal, satu gudang, ambil dan kemas, kirim, jual dengan harga penawaran ke tiga kanal)')
rep('lapis khusus OPS-29 (unit dipesan dan pesanan tertahan kredit, harga faktur dan diskon on-faktur prinsipal, angkut masuk, jam awak, retur menurut alasan, kedaluwarsa, rabat target prinsipal, insentif, klaim, listrik dan pemeliharaan ruang pendingin).',
    'lapis khusus OPS-35 (unit RFQ dan hit rate, pemenuhan dan pesanan tertahan kredit, landed cost penawaran dengan kurs penawaran dan markup kanal, diskon PO, harga USD, bea, freight, dan PPJK, stok pengaman dan tambahan, selisih terima dan opname, umur stok dan NRV, rabat dan uang muka pemasok, pinjaman modal kerja stok, armada sendiri dan jam awak).')
rep('Bagian B sampai E khusus engine E1 dan lapis khusus OPS-29. Urutan hitung yang aman: B (penjualan dan pengiriman), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D dan jam awak B),',
    'Bagian B sampai E khusus engine E1 dan lapis khusus OPS-35. Urutan hitung yang aman: B (penjualan dan pengiriman), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D dan trip B; jam awak per unit K-15b dihitung di sini, sesudah K-21),')

# ---------------- A
rep('Satuan produk adalah **unit** (kemasan jual terkecil yang dicatat; tidak ada konversi berat atau volume). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, trip, dan titik antar boleh pecahan. Harga jual, harga faktur prinsipal, angkut masuk, dan tarif jasa adalah harga **tanpa PPN**.',
    'Satuan produk adalah **unit** (satuan jual terkecil yang dicatat per produk; tidak ada konversi berat atau volume, dan unit keempat produk dijumlah apa adanya di unit terkirim per kanal, unit ditangani gudang, dan basis pool). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, trip, dan titik antar boleh pecahan. Harga dalam USD dikonversi ke rupiah dengan kurs yang disebut di K-10 dan K-26. Harga jual, harga beli, freight, PPJK, dan tarif jasa angkut adalah harga **tanpa PPN**.')
rep('pool gudang tunai dasar (termasuk listrik ruang pendingin dan pemeliharaan alat pendingin dari lapis khusus) dan ketiga tarif pool (K-29, K-29a)',
    'pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a)')
rep('- Tidak diindeks (nilai nominal bulan itu): harga jual, harga faktur prinsipal, diskon on-faktur, angkut masuk, insentif dan kompensasi per unit, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.',
    '- Tidak diindeks (nilai nominal bulan itu): harga USD, kurs penawaran dan kurs aktual, bea, freight, PPJK, markup, harga jual, insentif dan kompensasi per unit, tarif jasa angkut per unit, biaya tol per trip, beban penjualan khusus, listing, uang muka pemasok, sewa, angsuran, dan pos lain yang diisi per bulan.')
rep('harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga faktur neto per unit (sesudah diskon on-faktur), **tidak** termasuk angkut masuk (SKEN_BAHAN);',
    'harga jual dasar hasil landed cost penawaran × markup dan tarif jasa pendukung (SKEN_HARGA); harga barang per unit dalam rupiah (harga USD × kurs aktual × (1 + bea)), **tidak** termasuk freight dan PPJK (SKEN_BAHAN; landed cost penawaran K-10 tidak terkena);')
rep('**K-09† Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dan bea masuk kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.',
    '**K-09† Valuta asing.** Model berbasis rupiah. Di paket ini semua pembelian ditagih dalam USD: harga beli memakai kurs aktual bulan itu (16.000, 16.350, 16.200; K-26), sedangkan harga jual memakai landed cost dengan kurs penawaran tetap 16.000 (K-10). Selisih kurs atas pembelian **dikapitalisasi** ke harga beli dan persediaan; tidak ada laba atau rugi selisih kurs di laba rugi, dan tidak ada utang valas yang direvaluasi (utang usaha dihitung dari hari, K-91). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; pada masukan ini porsi valas seluruhnya kosong, jadi revaluasi nol walaupun kurs berubah.')

# ---------------- B (ganti seluruhnya)
rep_blok('## B. Penjualan, pendapatan, dan beban penjualan engine', '## C. Kapasitas dan kegiatan gudang', bag('B.md'))

# ---------------- C
rep('Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` arus keluar penuh dan `muat dan kirim` 90% arus keluar; `retur` arus retur penuh dan `simpan` setengah arus retur.',
    'Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.')
rep('Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit dari K-15b (sama untuk semua produk); aktivitas lain diisi langsung per produk.',
    'Jam alat per unit aktivitas `muat dan kirim` dan `retur` kosong (nol). Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit ditangani dari K-15b (sama untuk semua produk). Karena pembaginya unit ditangani yang sama, jam orang aktivitas itu tepat sama dengan jumlah atas kanal dari (trip armada sendiri × jam awak per trip). Aktivitas lain (termasuk `retur`) diisi langsung per produk.')
rep('- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan: sekitar 0,858, 0,894, 0,670).',
    '- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan, dari rasio unit ditangani terhadap kapasitas unit: sekitar 0,873, 0,946, 0,705).')
rep('Jumlah pekerja harian (16) hanya dipakai cek kecukupan operator (memo).', 'Jumlah pekerja harian (3) hanya dipakai cek kecukupan operator (memo).')
rep('× ruang per unit. Utilisasi ruang', '× ruang per unit (bearing dan perkakas 0,002, valve dan kabel 0,012, bahan kimia 0,0012, alat safety dan suku cadang 0,004). Utilisasi ruang')
rep('Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,49, 0,47, 0,40), jadi tidak mengubah faktor serap.',
    'Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (1.600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,103, 0,094, 0,082), jadi tidak mengubah faktor serap.')

# ---------------- D (ganti seluruhnya)
rep_blok('## D. Pembelian, prinsipal, dan persediaan', '## E. Upah layan langsung, biaya gudang, dan beban pokok', bag('D.md'))

# ---------------- E
rep('| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini termasuk sewa gudang transit, K-64) | jam alat |',
    '| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini rak dan alat angkut gudang, serta forklift dan rak baru mulai Februari; sewa kantor penjualan cabang bertujuan JUAL) | jam alat |')
rep('| 4 | Listrik | Bagian dasar: listrik ruang dan kulkas pendingin (lapis khusus, 15 juta) × indeks inflasi × (1 + skenario energi) | jam alat |',
    '| 4 | Listrik | Bagian dasar: dasar (22 juta) × indeks inflasi × (1 + skenario energi) | jam alat |')
rep('| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |', '| 5 | Air dan utilitas | Bagian dasar: dasar (4 juta) × indeks inflasi | jam alat |')
rep('| 6 | Pemeliharaan alat | Bagian dasar: pemeliharaan alat pendingin dan logger suhu (lapis khusus, 6 juta) × indeks inflasi | jam alat |',
    '| 6 | Pemeliharaan alat | Bagian dasar: dasar (8 juta) × indeks inflasi | jam alat |')
rep('| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |',
    '| 7 | Pemeliharaan bangunan | Dasar (7 juta) × indeks inflasi | luas per produk (bearing dan perkakas 300, valve dan kabel 900, bahan kimia 1.200, alat safety dan suku cadang 600) |')
rep('| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |', '| 8 | Keamanan dan kebersihan | Dasar (18 juta) × indeks inflasi | luas per produk |')
rep('| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |', '| 9 | Mutu dan opname | Dasar (6 juta) × indeks inflasi | unit terjual per produk (K-10) |')
rep('| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |', '| 10 | Asuransi persediaan | Dasar (20 juta) × indeks inflasi | luas per produk |')
rep('Isian lapis khusus listrik ruang pendingin dan pemeliharaan alat pendingin mengisi **seluruh** bagian dasar pool 4 dan pool 6; tidak ada listrik atau pemeliharaan alat dasar lain di luar keduanya. Bagian dasar pool lain (air, pemeliharaan bangunan, keamanan, mutu, asuransi persediaan) diisi langsung di engine.\n',
    'Semua bagian dasar pool diisi langsung di engine (lapis khusus OPS-35 tidak mengisi pool).\n')
rep('Input: L3.OPS29.LISTRIK_RANTAI_DINGIN (mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS29.PEMELIHARAAN_PENDINGIN (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_BANG_DASAR,',
    'Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR,')
rep('L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA. Jangan mengisi L2.E1.POOL_LISTRIK_DASAR dan L2.E1.POOL_PEML_ALAT_DASAR.',
    'L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.')
rep('(di masukan ini 9.000, 1.500, dan 4.000 per jam alat)', '(di masukan ini 12.000, 1.500, dan 6.000 per jam alat)')
rep('Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (50%), air dan utilitas (50%), dan pemeliharaan alat (40%).',
    'Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (40%), air dan utilitas (50%), dan pemeliharaan alat (40%).')
rep('dan sekitar 0,788 di Maret (beban kapasitas menganggur sekitar 24,6 juta).', 'dan sekitar 0,829 di Maret (beban kapasitas menganggur sekitar 25,6 juta).')
rep('Biaya pengiriman dan biaya saluran ada di beban penjualan, bukan beban pokok. Bunga pembiayaan persediaan ada di beban keuangan.',
    'Biaya pengiriman, biaya saluran, dan beban penjualan khusus ada di beban penjualan, bukan beban pokok. Bea, freight, PPJK, dan selisih kurs masuk beban pokok hanya lewat biaya rata-rata (K-26, K-28). Bunga pinjaman modal kerja stok ada di beban keuangan.')

# ---------------- F, G
rep('Di OPS-29 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)', 'Di OPS-35 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)')
rep('Di OPS-29 pos ini **kosong (nol)**: komisi kanal toko obat dan e-katalog dihitung engine sebagai biaya saluran (K-15).',
    'Di OPS-35 pos ini **kosong (nol)**: komisi kanal proyek dihitung engine sebagai biaya saluran dan beban penjualan khusus (K-15).')
rep('**K-42 Promosi.** Dasar promosi × indeks inflasi.', '**K-42† Promosi.** Dasar promosi (30 juta) × indeks inflasi.')
rep('Di masukan ini hanya kanal apotek, 2 juta per bulan.', 'Di masukan ini hanya kanal stockist dan reseller: 12, 12, dan 8 juta.')
rep('+ penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama, sampai bulan sebelum dilepas) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).',
    '+ penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama sampai bulan sebelum dilepas, aset hak guna kantor penjualan cabang mulai Februari) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, hanya kanal proyek) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran dan beban penjualan khusus, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).')

# ---------------- H
rep('**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak tetap), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di semua kelompok (K-18).',
    '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak tetap), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang), JUAL (sales engineer dan tenaga penjual), UMUM. Jumlah orang bulanan = jumlah dasar (LANGSUNG 10, TIDAK_LANGSUNG 4, STAF_PABRIK 4, JUAL 18, UMUM 9) + jumlah khusus; jumlah khusus kosong di semua kelompok (K-18).')
rep('Di masukan ini `terima` berbasis BORONG (250 per unit ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM (tarif 18.000 per jam).',
    'Di masukan ini `terima` berbasis BORONG (400 per unit ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM (tarif 18.000 per jam).')

rep('Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit (K-15b).',  # revisi 10
    'Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit ditangani (K-15b), yaitu seluruh jam awak semua trip armada sendiri.')

# ---------------- I, J
rep('Di masukan ini ruang pendingin tambahan dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.',
    'Di masukan ini forklift dan rak baru (tujuan PABRIK) dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.')
rep('Contoh: ruang pendingin tambahan (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.', 'Contoh: forklift dan rak baru (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.')
rep('- PABRIK (rak dan alat angkut gudang, ruang pendingin tambahan) ke pool penyusutan', '- PABRIK (rak dan alat angkut gudang, forklift dan rak baru) ke pool penyusutan')
rep('Di masukan ini sewa gudang transit (tujuan **PABRIK**) mulai Februari, 15 juta per bulan untuk 24 bulan, diskonto 12% setahun;',
    'Di masukan ini sewa kantor penjualan cabang (tujuan **JUAL**) mulai Februari, 15 juta per bulan untuk 24 bulan, diskonto 12% setahun;')
rep('Karena tujuannya PABRIK, penyusutan aset hak guna masuk **pool penyusutan gudang** (pool 3, K-29), bukan beban penjualan atau umum.',
    'Karena tujuannya JUAL, penyusutan aset hak guna masuk **beban penjualan** (K-44), bukan pool penyusutan gudang atau beban umum.')

# ---------------- K
rep('Di masukan ini saldo pembuka revolver 100 juta; revolver sebagian dilunasi di Januari (sekitar 65 juta), ditarik di Februari (sekitar 501 juta), dan sebagian dilunasi di Maret (sekitar 85 juta); kas akhir tepat sama dengan kas minimum (300 juta) setiap bulan dan plafon (1,5 M) tidak tercapai.',
    'Di masukan ini saldo pembuka revolver 1 M dilunasi penuh di Januari; Februari dan Maret tidak ada penarikan maupun saldo. Kas akhir di atas kas minimum (1,5 M) setiap bulan (sekitar 1,59 M, 1,86 M, 3,77 M); plafon 3 M tidak terpakai. Pinjaman berjangka (kredit investasi) 1,2 M, bunga 12% setahun, angsuran 10 juta per bulan. Pinjaman modal kerja stok (K-28d) bukan fasilitas di sini.')
rep('**K-72 Ekuitas.**', '**K-72† Ekuitas.**')
rep('Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.\nInput: L1.13.SETOR_MODAL, L1.13.DIVIDEN.',
    'Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 500 juta dibayar Maret; tidak ada setoran modal.\nInput: L1.13.SETOR_MODAL, L1.13.DIVIDEN.')

# ---------------- L
rep('- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26), bruto sebelum rabat dan klaim saat terima.',
    '- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26, termasuk bea, freight, PPJK, dan selisih kurs), bruto sebelum rabat dan klaim saat terima. Satu dasar dan satu tarif PPN untuk semua pembelian (tidak ada perlakuan PPN impor terpisah).')
rep('bunga (termasuk bunga pembiayaan persediaan), imbalan kerja, alokasi antarperusahaan, uang muka prinsipal, dan pajak.',
    'bunga (termasuk bunga pinjaman modal kerja stok), imbalan kerja, alokasi antarperusahaan, uang muka pemasok (engine dan lapis umum), dan pajak.')
rep('Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.',
    'Di masukan ini saldo positif di Januari dan Februari dan negatif (lebih bayar sekitar 12,8 juta) di Maret, karena PPh 25 (70 juta per bulan) melebihi beban pajak kini kumulatif; saldo negatif itu tetap di liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.')
rep('**K-86† PPh final.** Tidak ada penghasilan final di OPS-29 (nol).', '**K-86† PPh final.** Tidak ada penghasilan final di OPS-35 (nol).')

# ---------------- M
rep('Piutang termasuk PPN dan tidak dikurangi biaya saluran. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (rumah sakit dan klinik 1%, toko obat dan e-katalog 0,5%, apotek kosong).',
    'Hari piutang: pabrik 45, proyek 60, stockist dan reseller 30. Piutang termasuk PPN dan tidak dikurangi biaya saluran. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (pabrik 0,3%, proyek 1%, stockist dan reseller 0,5%).')
rep('**K-91† Utang usaha (prinsipal).**', '**K-91† Utang usaha (pemasok).**')
rep('Rabat dan klaim tidak mengurangi dasar ini.\nInput: L1.14.DPO_BAHAN.',
    'Rabat dan klaim tidak mengurangi dasar ini. Hari utang bahan di masukan ini 30. Utang dihitung dalam rupiah dari nilai pembelian bulan itu; tidak ada revaluasi kurs atas saldo utang (K-09).\nInput: L1.14.DPO_BAHAN.')
rep('**K-93 Uang muka.**', '**K-93† Uang muka.**')
rep('Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kepada prinsipal diisi di engine (K-28c), bukan di sini.',
    'Uang muka pelanggan hanya kanal proyek: 250, 400, 200 juta (pembuka 300 juta). Uang muka pemasok lapis umum 20, 20, 15 juta (pembuka 10 juta). Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka atau LC kepada pemasok engine diisi lapis khusus (K-28c), bukan di sini.')
rep('+ liabilitas operasi lain engine (utang pembiayaan persediaan, K-28d).', '+ liabilitas operasi lain engine (pinjaman modal kerja stok, K-28d).')

# ---------------- N
rep('+ bunga pembiayaan persediaan (K-28d) − pendapatan bunga − laba selisih kurs (nol)', '+ bunga pinjaman modal kerja stok (K-28d) − pendapatan bunga − laba selisih kurs (nol; selisih kurs atas pembelian dikapitalisasi, K-26)')
rep('(K-96, termasuk utang pembiayaan persediaan)', '(K-96, termasuk pinjaman modal kerja stok)')
rep('perubahan utang pembiayaan persediaan, dan pembayaran', 'perubahan pinjaman modal kerja stok, dan pembayaran')
rep('piutang prinsipal, utang pembiayaan persediaan, dan seterusnya', 'piutang pemasok, pinjaman modal kerja stok, dan seterusnya')

# ---------------- O.1, O.2, O.3
rep_blok('| Pos | Definisi: termasuk dan tidak termasuk |', '### O.2 Isi akun TB', bag('O1.md') + '\n')
rep('| JUAL_KHUSUS, BEBAN_GARANSI | nol |', '| JUAL_KHUSUS | beban penjualan khusus kanal proyek (K-15); debit |\n| BEBAN_GARANSI | nol |')
rep('| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini debit di Januari dan Februari dan kredit tipis di Maret |',
    '| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini kredit di ketiga bulan |')
rep('| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |', '| BEBAN_BUNGA_STOK | bunga pinjaman modal kerja stok (K-28d) |')
rep('| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |', '| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol (SELISIH_KURS nol karena selisih kurs atas pembelian ada di akun persediaan dan HPP, K-26) |')
rep('PIUTANG_PRINSIPAL dan UM_PRINSIPAL dari K-28c; UTANG_PEMBIAYAAN dari K-28d;', 'PIUTANG_PRINSIPAL dan UM_PRINSIPAL (piutang dan uang muka pemasok engine) dari K-28c; UTANG_PEMBIAYAAN (pinjaman modal kerja stok) dari K-28d;')
rep_blok('**Memo lapis khusus**', '## P.', bag('O3.md'))
rep('**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan per trip,',
    '**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, unit dipesan dan volume terpenuhi sebelum skenario, muatan per trip,')

# ---------------- revisi 11: hubungan kontrol TB (O.2)
rep('biaya gudang dicatat di akun SDM, penyusutan, dan pool **dan juga** lewat biaya layan yang dibebankan ke beban pokok laporan; rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100.',
    'biaya gudang dan upah layan dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, dan akun HPP hanya memuat barang. Rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). **Hubungan kontrol TB:** jumlah semua akun neraca nol; jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya kapasitas menganggur sudah ada di akun SDM, penyusutan, dan pool.')

# ---------------- P
i = s.index('## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini')
s = s[:i] + bag('P.md')

assert 'OPS29' not in s and 'OPS-29' not in s, [l for l in s.splitlines() if 'OPS29' in l or 'OPS-29' in l][:5]
for w in ['apotek', 'obat', 'pendingin', 'rantai dingin', 'gudang transit', 'alat kesehatan']:
    assert w not in s, (w, [l[:120] for l in s.splitlines() if w in l][:3])
open(DST, 'w', encoding='utf-8').write(s)
print('selesai', s.count('\n'), 'baris')
