"""Membangun KEBIJAKAN.md OPS-34 dari kebijakan E1 OPS-29 (sudah lulus mandor; registry L1, L2-E1, L2-IF identik byte demi byte
dengan OPS-28, OPS-29, OPS-31). Bagian B dan D ditulis ulang (berkas /tmp/k34 disalin ke tertutup/bagian/), bagian lain diganti
per kalimat. Setiap penggantian diperiksa (teks lama harus ada tepat sekali)."""
import os, sys
T = '/home/claude/backtest/OPS-34/tertutup/bagian/'
SRC = '/home/claude/backtest/OPS-34/tertutup/BAHAN-KEBIJAKAN-OPS-29-beku.md'  # salinan beku KEBIJAKAN OPS-29 sebelum revisi 10
DST = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/OPS-34/KEBIJAKAN.md'  # argumen: tulis ke berkas lain untuk uji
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
    '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-34 (diler mobil: unit baru dari prinsipal dengan wholesale financing, unit bekas tukar tambah, suku cadang, bengkel servis dan garansi, refund leasing; tiga kanal)')
rep('lapis khusus OPS-29 (unit dipesan dan pesanan tertahan kredit, harga faktur dan diskon on-faktur prinsipal, angkut masuk, jam awak, retur menurut alasan, kedaluwarsa, rabat target prinsipal, insentif, klaim, listrik dan pemeliharaan ruang pendingin).',
    'lapis khusus OPS-34 (SPK dan konversi ke faktur, harga daftar dan diskon, harga faktur atau appraisal, biaya masuk PDI, rekondisi, dan selisih BBN, stok pengaman dan tambahan, selisih terima dan opname, umur stok dan NRV, rabat target dan insentif prinsipal, hari tagih klaim, wholesale financing, jam jasa bengkel dan mekanik, tarif servis dan garansi, refund leasing).')
rep('Bagian B sampai E khusus engine E1 dan lapis khusus OPS-29. Urutan hitung yang aman: B (penjualan dan pengiriman), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D dan jam awak B), H (SDM, butuh jam orang C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.',
    'Bagian B sampai E khusus engine E1 dan lapis khusus OPS-34. Urutan hitung yang aman: B (penjualan, pengiriman, jasa bengkel, jumlah mekanik), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D), H (SDM, butuh jam orang C dan jumlah mekanik B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.')

# ---------------- A
rep('**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **unit** (kemasan jual terkecil yang dicatat; tidak ada konversi berat atau volume). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, trip, dan titik antar boleh pecahan. Harga jual, harga faktur prinsipal, angkut masuk, dan tarif jasa adalah harga **tanpa PPN**.',
    '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **unit**: satu mobil untuk unit baru dan unit bekas, satu butir untuk suku cadang. Engine menjumlahkan unit ketiga produk apa adanya (tanpa konversi) di unit terkirim per kanal, unit ditangani gudang, dan basis pool. Satuan lini jasa adalah **jam** (untuk `refund`: unit yang menghasilkan refund). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, jam, trip, titik antar, dan jumlah mekanik boleh pecahan. Harga jual, harga faktur, appraisal, biaya masuk, ongkos masuk, dan tarif jasa adalah harga **tanpa PPN**.')
rep('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar (termasuk listrik ruang pendingin dan pemeliharaan alat pendingin dari lapis khusus) dan ketiga tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).',
    '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), harga BBM dan perawatan armada per km (K-15a), serta bahan habis pakai bengkel per unit jasa (K-17).')
rep('- Tidak diindeks (nilai nominal bulan itu): harga jual, harga faktur prinsipal, diskon on-faktur, angkut masuk, insentif dan kompensasi per unit, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.',
    '- Tidak diindeks (nilai nominal bulan itu): harga jual, harga faktur dan appraisal, biaya PDI, rekondisi, BBN, ongkos masuk, insentif dan kompensasi per unit, tarif servis, tarif garansi, nilai pembiayaan dan persen refund, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.')
rep('harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga faktur neto per unit (sesudah diskon on-faktur), **tidak** termasuk angkut masuk (SKEN_BAHAN);',
    'harga jual daftar dan tarif ketiga lini jasa termasuk refund (SKEN_HARGA); harga faktur atau appraisal per unit, **tidak** termasuk ongkos masuk dan biaya masuk PDI, rekondisi, dan selisih BBN (SKEN_BAHAN);')
rep('Harga beli dalam USD dan bea masuk kosong di paket ini (K-17).', 'Harga beli dalam USD dan bea masuk kosong di paket ini (K-17a).')

# ---------------- B (ganti seluruhnya)
rep_blok('## B. Penjualan, pendapatan, dan beban penjualan engine', '## C. Kapasitas dan kegiatan gudang', bag('B.md'))

# ---------------- C
rep('Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` arus keluar penuh dan `muat dan kirim` 90% arus keluar; `retur` arus retur penuh dan `simpan` setengah arus retur.',
    'Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.')
rep('Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit dari K-15b (sama untuk semua produk); aktivitas lain diisi langsung per produk.',
    'Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit diisi langsung per produk untuk semua aktivitas termasuk `muat dan kirim`; aktivitas `retur` hanya diisi untuk suku cadang. Jam alat dan jam orang per unit mobil jauh lebih besar dari per butir suku cadang (mis. `ambil dan kemas` 2,3 jam orang per mobil lawan 0,025 per butir).')
rep('- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan: sekitar 0,858, 0,894, 0,670).',
    '- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan, dari rasio jam orang: sekitar 0,893, 0,945, 0,696). Jam mekanik bengkel (K-17, K-18) tidak masuk kapasitas gudang.')
rep('Jumlah pekerja harian (16) hanya dipakai cek kecukupan operator (memo).\nInput: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT (untuk aktivitas selain `muat dan kirim`), L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.',
    'Jumlah pekerja harian (8) hanya dipakai cek kecukupan operator (memo).\nInput: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.')
rep('Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,49, 0,47, 0,40), jadi tidak mengubah faktor serap.',
    'Ruang per unit: 12 untuk mobil baru dan bekas, 0,005 per butir suku cadang. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (1.600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,50, 0,48, 0,38), jadi tidak mengubah faktor serap.')

# ---------------- D (ganti seluruhnya)
rep_blok('## D. Pembelian, prinsipal, dan persediaan', '## E. Upah layan langsung, biaya gudang, dan beban pokok', bag('D.md'))

# ---------------- E
rep('| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini termasuk sewa gudang transit, K-64) | jam alat |',
    '| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini hanya rak dan alat angkut gudang; sewa ruang pamer dan peralatan bengkel bertujuan JUAL) | jam alat |')
rep('| 4 | Listrik | Bagian dasar: listrik ruang dan kulkas pendingin (lapis khusus, 15 juta) × indeks inflasi × (1 + skenario energi) | jam alat |',
    '| 4 | Listrik | Bagian dasar: dasar (25 juta) × indeks inflasi × (1 + skenario energi) | jam alat |')
rep('| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |', '| 5 | Air dan utilitas | Bagian dasar: dasar (5 juta) × indeks inflasi | jam alat |')
rep('| 6 | Pemeliharaan alat | Bagian dasar: pemeliharaan alat pendingin dan logger suhu (lapis khusus, 6 juta) × indeks inflasi | jam alat |',
    '| 6 | Pemeliharaan alat | Bagian dasar: dasar (8 juta) × indeks inflasi | jam alat |')
rep('| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |', '| 7 | Pemeliharaan bangunan | Dasar (10 juta) × indeks inflasi | luas per produk (unit baru 800, unit bekas 300, suku cadang 200) |')
rep('| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |', '| 8 | Keamanan dan kebersihan | Dasar (15 juta) × indeks inflasi | luas per produk |')
rep('| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |', '| 9 | Mutu dan opname | Dasar (3 juta) × indeks inflasi | unit terjual per produk (K-10; butir suku cadang mendominasi) |')
rep('| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |', '| 10 | Asuransi persediaan | Dasar (12 juta) × indeks inflasi | luas per produk |')
rep('Isian lapis khusus listrik ruang pendingin dan pemeliharaan alat pendingin mengisi **seluruh** bagian dasar pool 4 dan pool 6; tidak ada listrik atau pemeliharaan alat dasar lain di luar keduanya. Bagian dasar pool lain (air, pemeliharaan bangunan, keamanan, mutu, asuransi persediaan) diisi langsung di engine.\n',
    'Semua bagian dasar pool diisi langsung di engine (lapis khusus OPS-34 tidak mengisi pool). Biaya bengkel di luar bahan habis pakai (K-17) tidak punya pool sendiri.\n')
rep('Input: L3.OPS29.LISTRIK_RANTAI_DINGIN (mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS29.PEMELIHARAAN_PENDINGIN (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_BANG_DASAR,',
    'Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR,')
rep('L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA. Jangan mengisi L2.E1.POOL_LISTRIK_DASAR dan L2.E1.POOL_PEML_ALAT_DASAR.',
    'L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.')
rep('(di masukan ini 9.000, 1.500, dan 4.000 per jam alat)', '(di masukan ini 1.500, 300, dan 1.000 per jam alat)')
rep('Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (50%), air dan utilitas (50%), dan pemeliharaan alat (40%).',
    'Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (30%), air dan utilitas (50%), dan pemeliharaan alat (40%).')
rep('Di masukan ini faktor serap tepat 1 di Januari dan Februari (utilisasi penentu di atas 0,85) dan sekitar 0,788 di Maret (beban kapasitas menganggur sekitar 24,6 juta).',
    'Di masukan ini faktor serap tepat 1 di Januari dan Februari (utilisasi penentu di atas 0,85) dan sekitar 0,819 di Maret (beban kapasitas menganggur sekitar 20,6 juta). Utilisasi mekanik (memo, O.3) tidak ikut.')
rep(' Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31). Jam orang per produk sudah memuat jam awak aktivitas `muat dan kirim` (K-15b).',
    ' Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31).')
rep('dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22, termasuk jam awak) terhadap jumlah jam orang semua produk.',
    'dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22) terhadap jumlah jam orang semua produk. Mekanik bengkel bukan kelompok LANGSUNG (K-18).')
rep('- \\+ beban pokok jasa pendukung (nol, K-17) + varians (nol, K-36).', '- \\+ beban pokok jasa ketiga lini (K-17) + varians (nol, K-36).')
rep('Biaya pengiriman dan biaya saluran ada di beban penjualan, bukan beban pokok. Bunga pembiayaan persediaan ada di beban keuangan.',
    'Biaya pengiriman, biaya saluran, beban garansi diler (K-15c), dan biaya mekanik (K-18) ada di beban penjualan, bukan beban pokok. Bunga wholesale financing ada di beban keuangan.')

# ---------------- F, G
rep('Di OPS-29 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)', 'Di OPS-34 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)')
rep('Di OPS-29 pos ini **kosong (nol)**: komisi kanal toko obat dan e-katalog dihitung engine sebagai biaya saluran (K-15).', 'Di OPS-34 pos ini **kosong (nol)**: komisi ketiga kanal dihitung engine sebagai biaya saluran (K-15).')
rep('**K-42 Promosi.** Dasar promosi × indeks inflasi.', '**K-42† Promosi.** Dasar promosi (120 juta) × indeks inflasi.')
rep('Di masukan ini hanya kanal apotek, 2 juta per bulan.', 'Di masukan ini program armada (listing) hanya kanal korporasi, 10 juta per bulan.')
rep('+ biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama, sampai bulan sebelum dilepas) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + beban garansi (nol, K-17).',
    '+ biaya SDM kelompok JUAL (tenaga penjual **dan** mekanik bengkel, K-18) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (peralatan bengkel baru mulai Februari, kendaraan operasional lama sampai bulan sebelum dilepas, aset hak guna ruang pamer mulai Februari) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + jumlah atas produk dari beban garansi diler (K-15c).')
rep('**Seluruh** beban penjualan engine, termasuk biaya saluran, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).',
    '**Seluruh** beban penjualan engine, termasuk biaya saluran dan beban garansi, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).')

# ---------------- H
rep('**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak tetap), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di semua kelompok (K-18).',
    '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan toko), JUAL (tenaga penjual dan mekanik bengkel), UMUM. Jumlah orang bulanan = jumlah dasar (LANGSUNG 6, TIDAK_LANGSUNG 2, STAF_PABRIK 3, JUAL 14, UMUM 8) + jumlah khusus. Jumlah khusus hanya kelompok JUAL = jumlah mekanik dari lapis khusus (K-18; 10 orang); kelompok lain nol.')
rep('Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.', 'Input: L1.9.HC_DASAR, L1.9.KELOMPOK. L1.9.HC_KHUSUS diisi lapis khusus (K-18), jangan diisi.')
rep('Di masukan ini `terima` berbasis BORONG (250 per unit ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM (tarif 18.000 per jam). Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit (K-15b). Aktivitas berbasis BULANAN tidak menimbulkan upah harian.',
    'Di masukan ini `terima` berbasis BORONG (300 per unit ditangani, mobil dan butir sama), `simpan` dan `muat dan kirim` BULANAN, `ambil dan kemas` dan `retur` berbasis JAM (tarif 18.000 per jam). Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Mekanik bengkel tidak menimbulkan upah harian (K-18).')
rep('- JUAL ke beban penjualan;', '- JUAL (termasuk mekanik bengkel) ke beban penjualan;')

# ---------------- I, J
rep('Di masukan ini ruang pendingin tambahan dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.',
    'Di masukan ini peralatan bengkel baru (tujuan JUAL) dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.')
rep('Contoh: ruang pendingin tambahan (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.', 'Contoh: peralatan bengkel baru (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.')
rep('- PABRIK (rak dan alat angkut gudang, ruang pendingin tambahan) ke pool penyusutan', '- PABRIK (rak dan alat angkut gudang) ke pool penyusutan')
rep('- JUAL (kendaraan operasional lama) ke beban penjualan;', '- JUAL (peralatan bengkel baru, kendaraan operasional lama) ke beban penjualan;')
rep('Di masukan ini sewa gudang transit (tujuan **PABRIK**) mulai Februari, 15 juta per bulan untuk 24 bulan, diskonto 12% setahun;',
    'Di masukan ini sewa ruang pamer tambahan (tujuan **JUAL**) mulai Februari, 30 juta per bulan untuk 24 bulan, diskonto 12% setahun;')
rep('Karena tujuannya PABRIK, penyusutan aset hak guna masuk **pool penyusutan gudang** (pool 3, K-29), bukan beban penjualan atau umum.',
    'Karena tujuannya JUAL, penyusutan aset hak guna masuk **beban penjualan** (K-44), bukan pool penyusutan gudang atau beban umum.')

# ---------------- K
rep('Di masukan ini saldo pembuka revolver 100 juta; revolver sebagian dilunasi di Januari (sekitar 65 juta), ditarik di Februari (sekitar 501 juta), dan sebagian dilunasi di Maret (sekitar 85 juta); kas akhir tepat sama dengan kas minimum (300 juta) setiap bulan dan plafon (1,5 M) tidak tercapai.',
    'Di masukan ini saldo pembuka revolver 100 juta dilunasi penuh di Januari; Februari dan Maret tidak ada penarikan maupun saldo. Kas akhir di atas kas minimum (1 M) setiap bulan (sekitar 4,09 M, 4,39 M, 6,04 M); plafon 500 juta tidak terpakai.')
rep('**K-72 Ekuitas.**', '**K-72† Ekuitas.**')
rep('Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.\nInput: L1.13.SETOR_MODAL, L1.13.DIVIDEN.',
    'Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 400 juta dibayar Maret; tidak ada setoran modal.\nInput: L1.13.SETOR_MODAL, L1.13.DIVIDEN.')

# ---------------- L
rep('ditambah pendapatan jasa pendukung (nol, K-17). PPN keluaran = dasar × tarif PPN. Biaya saluran tidak mengubah dasar ini.',
    'ditambah **seluruh** pendapatan jasa ketiga lini (servis, garansi, refund; K-17), tanpa porsi kena PPN. PPN keluaran = dasar × tarif PPN. Biaya saluran tidak mengubah dasar ini. Uang muka pelanggan (tanda jadi SPK) tidak dikenai PPN dalam model.')
rep('- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26), bruto sebelum rabat dan klaim saat terima.',
    '- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26, termasuk ongkos masuk dan biaya masuk PDI, rekondisi, selisih BBN), bruto sebelum rabat dan klaim saat terima.')
rep('+ promosi + listing + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus).',
    '+ promosi + listing + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus, beban garansi diler).')
rep('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga (termasuk bunga pembiayaan persediaan), imbalan kerja, alokasi antarperusahaan, uang muka prinsipal, dan pajak.',
    'Tidak masuk dasar PPN masukan: gaji, upah, BPJS (termasuk mekanik), beban pokok jasa bengkel (K-17), komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga (termasuk bunga wholesale financing), imbalan kerja, alokasi antarperusahaan, uang muka prinsipal, dan pajak.')
rep('**K-86† PPh final.** Tidak ada penghasilan final di OPS-29 (nol).', '**K-86† PPh final.** Tidak ada penghasilan final di OPS-34 (nol).')

# ---------------- M
rep('Piutang termasuk PPN dan tidak dikurangi biaya saluran. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (rumah sakit dan klinik 1%, toko obat dan e-katalog 0,5%, apotek kosong).',
    'Hari piutang: tunai 1, leasing 12, korporasi 30. Piutang termasuk PPN dan tidak dikurangi biaya saluran. Pendapatan jasa bengkel dan refund (K-17) **tidak** masuk piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (korporasi 0,5%; tunai dan leasing kosong).')
rep('Rabat dan klaim tidak mengurangi dasar ini.\nInput: L1.14.DPO_BAHAN.', 'Rabat dan klaim tidak mengurangi dasar ini. Hari utang bahan di masukan ini 7.\nInput: L1.14.DPO_BAHAN.')
rep('**K-91† Utang usaha (prinsipal).**', '**K-91† Utang usaha (prinsipal dan pemasok unit).**')
rep('Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kepada prinsipal diisi di engine (K-28c), bukan di sini.',
    'Uang muka pelanggan adalah tanda jadi SPK: kanal tunai 400, 450, 300 juta dan kanal leasing 200, 220, 150 juta (korporasi kosong). Uang muka pemasok 20, 20, 15 juta. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kepada prinsipal diisi di engine (K-28c), bukan di sini.')
rep('**K-93 Uang muka.**', '**K-93† Uang muka.**')
rep('+ liabilitas operasi lain engine (utang pembiayaan persediaan, K-28d).', '+ liabilitas operasi lain engine (utang wholesale financing, K-28d).')

# ---------------- N
rep('+ bunga pembiayaan persediaan (K-28d) − pendapatan bunga', '+ bunga wholesale financing (K-28d) − pendapatan bunga')
rep('- Pendapatan bersih (K-16)', '- Pendapatan bersih (K-16; termasuk jasa bengkel dan refund leasing)')

# ---------------- O.1, O.2, O.3
rep_blok('| Pos | Definisi: termasuk dan tidak termasuk |', '### O.2 Isi akun TB', bag('O1.md') + '\n')
rep('Satuan `unit` adalah unit kemasan jual (K-01).', 'Satuan `unit` adalah mobil atau butir suku cadang (K-01); satuan `unit jasa` adalah jam (K-17).')
rep('| JUAL_KHUSUS, BEBAN_GARANSI | nol |', '| JUAL_KHUSUS | nol |\n| BEBAN_GARANSI | beban garansi diler semua produk (K-15c); debit |')
rep('| VARIANS_GUDANG, PDPT_JASA, HPP_JASA | nol |', '| PDPT_JASA | pendapatan jasa ketiga lini termasuk refund leasing (K-17); kredit |\n| HPP_JASA | beban pokok jasa ketiga lini (K-17); debit |\n| VARIANS_GUDANG | nol |')
rep('| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini debit di Januari dan Februari dan kredit tipis di Maret |',
    '| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini kredit di ketiga bulan |')
rep('| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |', '| BEBAN_BUNGA_STOK | bunga wholesale financing (K-28d) |')
rep('| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55) |',
    '| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55), termasuk mekanik di JUAL |')
rep_blok('**Memo lapis khusus**', '---\n\n## P.', bag('O3.md'))
rep('**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit,',
    '**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, volume faktur dan penjualan terpenuhi sebelum skenario,')

# ---------------- revisi 11: hubungan kontrol TB (O.2)
rep('biaya gudang dicatat di akun SDM, penyusutan, dan pool **dan juga** lewat biaya layan yang dibebankan ke beban pokok laporan; rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100.',
    'biaya gudang dan upah layan dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, dan akun HPP hanya memuat barang. Rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). **Hubungan kontrol TB:** jumlah semua akun neraca nol; jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya kapasitas menganggur sudah ada di akun SDM, penyusutan, dan pool.')

# ---------------- P
rep_blok('## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini', '\x00', '') if False else None
i = s.index('## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini')
s = s[:i] + bag('P.md')

assert 'OPS29' not in s and 'OPS-29' not in s, [l for l in s.splitlines() if 'OPS29' in l or 'OPS-29' in l][:5]
open(DST, 'w', encoding='utf-8').write(s)
print('selesai', s.count('\n'), 'baris')
