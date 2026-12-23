"""Membangun KEBIJAKAN.md OPS-29 dari kebijakan E1 OPS-27 (sudah lulus mandor; registry L1/L2-E1/L2-IF identik),
dengan mengganti bagian yang berbeda: lapis khusus OPS-29, isian engine, dan angka lapis umum yang berubah.
Setiap penggantian diperiksa (teks lama harus ada tepat satu kali).
Revisi 10: sumbernya salinan beku KEBIJAKAN OPS-27 di tertutup/ paket ini; perubahan revisi 10 ada di teks K-15b, K-71, bagian P, dan blok "revisi 10".
Hasil sebelum revisi 10 disimpan di KEBIJAKAN-sebelum-revisi10.md.
Revisi 11: blok "revisi 11" (K-27, O.1, O.2); hasil sebelumnya di KEBIJAKAN-sebelum-revisi11.md."""
SRC = '/home/claude/backtest/OPS-29/tertutup/BAHAN-KEBIJAKAN-OPS-27-beku.md'  # salinan beku KEBIJAKAN OPS-27 sebelum revisi 10
DST = '/home/claude/backtest/OPS-29/KEBIJAKAN.md'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120])
    s = s.replace(a, b)


def rep_blok(awal, akhir, baru):
    """Ganti teks dari `awal` (termasuk) sampai sebelum `akhir`."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    assert s.count(awal) == 1
    s = s[:i] + baru + s[j:]


# ---------------- kepala
rep('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-27 (distributor barang dagang: beli dari prinsipal, simpan, ambil dan kemas, kirim, jual ke tiga kanal)',
    '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-29 (distributor farmasi dan alat kesehatan: beli dari dua prinsipal, simpan termasuk ruang pendingin, ambil dan kemas, kirim, jual ke tiga kanal)')
rep('lapis khusus OPS-27 (pesanan dan pesanan tertahan kredit, berat dan muatan armada, jam awak, retur menurut alasan, rabat target prinsipal, insentif, klaim).',
    'lapis khusus OPS-29 (unit dipesan dan pesanan tertahan kredit, harga faktur dan diskon on-faktur prinsipal, angkut masuk, jam awak, retur menurut alasan, kedaluwarsa, rabat target prinsipal, insentif, klaim, listrik dan pemeliharaan ruang pendingin).')
rep('Bagian B sampai E khusus engine E1 dan lapis khusus OPS-27.', 'Bagian B sampai E khusus engine E1 dan lapis khusus OPS-29.')

# ---------------- A
rep('**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **pak** (kata "unit" di dokumen ini berarti pak). Berat dipakai hanya untuk muatan armada dan tarif jasa angkut (K-15b), dalam kg per pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Trip, titik antar, dan unit per pesanan boleh pecahan. Harga jual, harga beli, ongkos masuk, dan tarif jasa adalah harga **tanpa PPN**.',
    '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **unit** (kemasan jual terkecil yang dicatat; tidak ada konversi berat atau volume). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, trip, dan titik antar boleh pecahan. Harga jual, harga faktur prinsipal, angkut masuk, dan tarif jasa adalah harga **tanpa PPN**.')
rep('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).',
    '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar (termasuk listrik ruang pendingin dan pemeliharaan alat pendingin dari lapis khusus) dan ketiga tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).')
rep('- Tidak diindeks (nilai nominal bulan itu): harga jual, harga beli dan ongkos masuk, insentif dan kompensasi per unit, tarif jasa angkut per kg, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.',
    '- Tidak diindeks (nilai nominal bulan itu): harga jual, harga faktur prinsipal, diskon on-faktur, angkut masuk, insentif dan kompensasi per unit, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.')
rep('harga beli per unit, **tidak** termasuk ongkos masuk (SKEN_BAHAN)',
    'harga faktur neto per unit (sesudah diskon on-faktur), **tidak** termasuk angkut masuk (SKEN_BAHAN)')

# ---------------- B
rep('''- Volume terpenuhi per produk × kanal = volume dipesan (unit) × tingkat pemenuhan. Volume dipesan diisi langsung di engine untuk ke-12 pasangan produk × kanal.''',
    '''- Volume terpenuhi per produk × kanal = unit dipesan pelanggan × tingkat pemenuhan. Unit dipesan diisi di lapis khusus per bulan untuk ke-12 pasangan produk × kanal (tidak diisi langsung di engine).''')
rep('Harga daftar barang cepat laku di kanal toko dan pengecer diisi per bulan (29.500, 29.500, 30.500); pasangan lain satu harga untuk ketiga bulan.',
    'Harga daftar obat keras di kanal apotek diisi per bulan (72.500, 72.500, 74.000); pasangan lain satu harga untuk ketiga bulan.')
rep('Contoh: barang cepat laku ke toko dan pengecer Januari: 12.000 × 0,98 × (1 − 0,01) = 11.642,4 unit.\nInput: L2.E1.VOL_PESAN, L3.OPS27.PEMENUHAN_STOK,',
    'Contoh: obat keras ke apotek Januari: 6.000 × 0,98 × (1 − 0,01) = 5.821,2 unit.\nInput: L3.OPS29.UNIT_PESAN (mengisi L2.E1.VOL_PESAN; jangan mengisi L2.E1.VOL_PESAN), L3.OPS29.PEMENUHAN_STOK,')
rep('Di masukan ini hanya dua pasangan yang berpromo: barang cepat laku × toko dan pengecer (1%) dan barang menengah × grosir (1,5%); pasangan lain nol.',
    'Di masukan ini hanya dua pasangan yang berpromo: obat bebas × apotek (1%) dan obat bebas × toko obat dan e-katalog (1,5%); pasangan lain nol.')
rep('Alasan yang kosong untuk suatu pasangan bernilai nol (di masukan ini kanal proyek dan kontraktor tidak punya retur salah kirim, dan hanya kanal grosir yang punya retur kelebihan stok, kecuali barang proyek).',
    'Alasan yang kosong untuk suatu pasangan bernilai nol. Di masukan ini kanal rumah sakit dan klinik tidak punya retur salah kirim; retur rusak diisi untuk ke-12 pasangan; retur kelebihan stok hanya obat bebas × apotek (0,6%), obat bebas × toko obat dan e-katalog (1%), dan obat keras × toko obat dan e-katalog (0,5%).')
rep('Di masukan ini hanya kanal `grosir` yang berkomisi (1%).', 'Di masukan ini hanya kanal `toko obat dan e-katalog` yang berkomisi (1,5%).')

rep_blok('**K-15a Biaya pengiriman.**', '**K-16 Pendapatan total.**', '''**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan). Ukuran drop (unit per titik antar), kapasitas muat per trip (unit), dan tarif jasa angkut per unit **diisi langsung di engine** per kanal (lapis khusus OPS-29 tidak punya baris untuk ketiganya).
1. Titik antar = unit terkirim kanal ÷ ukuran drop kanal itu (apotek 20, rumah sakit dan klinik 60, toko obat dan e-katalog 40). Bila ukuran drop nol, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per rute) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip; 600, 900, 700). Hitungan yang pembaginya nol bernilai nol.
3. Jarak tempuh = trip × km per rute.
4. BBM = jarak tempuh × liter BBM per km × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal (10.000 per liter), pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km kanal itu × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit kanal itu (rumah sakit dan klinik 1.500, toko obat dan e-katalog 1.000). Tidak diindeks. Kanal `apotek` (porsi armada sendiri 1, tarif kosong) tidak memakai jasa angkut.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Contoh trip Januari: apotek 15.670,71 unit ÷ 20 = 783,54 titik antar × 1 ÷ 15 = 52,24; rumah sakit dan klinik 6.764,24 ÷ 60 = 112,74 × 0,8 ÷ 5 = 18,04; toko obat dan e-katalog 8.881,74 ÷ 40 = 222,04 × 0,4 ÷ 8 = 11,10. Di masukan ini hitungan titik antar selalu lebih besar dari hitungan muatan (muatan per trip = titik antar per rute × ukuran drop = 300, 300, 320 unit, di bawah kapasitas muat).
Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji sopir tidak dihitung di sini (lewat K-51); upah awak harian lewat jam awak (K-15b, K-52).
Input: L3.OPS29.PORSI_ARMADA_SENDIRI (mengisi L2.E1.PORSI_SENDIRI), L3.OPS29.DROP_RUTE (mengisi L2.E1.DROP_TRIP), L3.OPS29.KM_RUTE (mengisi L2.E1.KM_TRIP), L3.OPS29.BBM_KM (mengisi L2.E1.LITER_KM), L3.OPS29.TOL_PER_TRIP (mengisi L2.E1.TOL_TRIP), L2.E1.UKURAN_DROP, L2.E1.KAP_MUAT, L2.E1.TARIF_ANGKUT, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM (kelimanya diisi langsung). Jangan mengisi L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.TOL_TRIP.

**K-15b Jam awak (lapis khusus).** Jam awak per unit ditangani **tidak diisi langsung**, satu angka per bulan untuk semua kanal dan produk = jumlah atas kanal dari (trip armada sendiri K-15a × jam awak per trip kanal itu) ÷ jumlah atas produk dari **unit ditangani** aktivitas `muat dan kirim` (K-21); nol bila jumlah unit ditangani itu nol. Pembaginya **unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim** (di masukan ini 90% dari unit terkirim), sehingga jam orang aktivitas itu sama dengan jumlah trip × jam awak per trip. Angka ini **menggantikan** jam orang per unit aktivitas `muat dan kirim` untuk **setiap** produk (produk tidak dibedakan) dan dipakai di K-22 dan K-52. Contoh Januari: (52,24 × 8 + 18,04 × 6 + 11,10 × 7) ÷ (31.316,69 unit terkirim × 0,9) ≈ 0,02142 jam per unit.
Input: L3.OPS29.JAM_TRIP (hasilnya mengisi L2.E1.JAM_ORANG_UNIT untuk aktivitas `muat dan kirim`). Jangan mengisi L2.E1.JAM_ORANG_UNIT untuk `muat dan kirim`.

''')
rep('Blok yang **dipakai**: ongkos kirim masuk (K-26), rabat,', 'Blok yang **dipakai**: angkut masuk (K-26), rabat,')

# ---------------- C
rep('- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `muat dan kirim` di ketiga bulan).',
    '- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan: sekitar 0,858, 0,894, 0,670).')
rep('Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (900); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,66, 0,66, 0,56), jadi tidak mengubah faktor serap.',
    'Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,49, 0,47, 0,40), jadi tidak mengubah faktor serap.')

# ---------------- D
rep('Unit dihapus (usang atau rusak di gudang) = stok unit akhir bulan lalu × persen penghapusan; di masukan ini hanya barang lambat (0,5%).\nInput: L3.OPS27.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT (diisi langsung).',
    'Unit dihapus (kedaluwarsa atau rusak di gudang) = stok unit akhir bulan lalu × persen penghapusan kedaluwarsa; di masukan ini obat keras 0,2%, obat bebas 0,3%, produk rantai dingin 0,8%, alat kesehatan kosong (nol).\nInput: L3.OPS29.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT), L3.OPS29.HAPUS_KADALUWARSA (mengisi L2.E1.HAPUS_PCT). Jangan mengisi L2.E1.SUSUT_PCT dan L2.E1.HAPUS_PCT.')
rep('hari stok tambahan untuk mengejar target (diisi untuk barang cepat laku: 0, 5, 0; dan barang proyek: 2 setiap bulan)',
    'hari stok tambahan untuk mengejar target (diisi untuk obat keras: 0, 4, 0; dan produk rantai dingin: 2 setiap bulan; produk lain kosong)')
rep_blok('**K-26 Harga perolehan dan nilai pembelian.**', '**K-27 Pengurang nilai persediaan dari prinsipal.**', '''**K-26 Harga perolehan dan nilai pembelian.**
- Harga faktur neto per unit **tidak diisi langsung** = harga faktur prinsipal × (1 − diskon on-faktur). Harga faktur obat keras diisi per bulan (50.000, 50.000, 51.000); produk lain satu harga (obat bebas 14.000, alat kesehatan 120.000, produk rantai dingin 210.000). Diskon on-faktur: obat keras 3%, obat bebas 2%, produk rantai dingin 4%, alat kesehatan kosong (nol). Diskon on-faktur langsung mengurangi harga; ia **bukan** rabat (K-27) dan tidak masuk klaim prinsipal.
- Harga perolehan per unit = harga faktur neto × (1 + skenario bahan) + angkut masuk per unit (obat keras 300, obat bebas 150, alat kesehatan 800, produk rantai dingin 2.500). Tidak diindeks inflasi.
- Nilai pembelian per produk = unit dibeli × harga perolehan. Dasarnya unit **dibeli** (termasuk yang nanti diklaim), bruto sebelum rabat dan klaim.

Nilai pembelian menambah persediaan (K-28) dan adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS29.HARGA_FAKTUR, L3.OPS29.DISKON_ONFAKTUR (hasilnya mengisi L2.E1.HARGA_LOKAL), L3.OPS29.ANGKUT_MASUK_UNIT (mengisi L2.E1.ONGKOS_MASUK). Jangan mengisi L2.E1.HARGA_LOKAL dan L2.E1.ONGKOS_MASUK.

''')
rep('Di masukan ini: prinsipal utama 1,05 × 2% = 2,1%; prinsipal pendukung 0,9 × 1,5% = 1,35%.',
    'Di masukan ini: prinsipal obat 1,02 × 1,5% = 1,53%; prinsipal alat kesehatan 0,95 × 2% = 1,9%.')
rep('Di masukan ini hanya barang menengah di Februari (1.000 per unit).', 'Di masukan ini hanya obat bebas di Februari (300 per unit).')
rep('Porsi pembelian per produk dari kedua prinsipal: barang cepat laku 100% utama; barang menengah 70% utama dan 30% pendukung; barang lambat 100% pendukung; barang proyek 50% dan 50%.',
    'Porsi pembelian per produk dari kedua prinsipal: obat keras dan obat bebas 100% prinsipal obat; alat kesehatan 100% prinsipal alat kesehatan; produk rantai dingin 70% prinsipal obat dan 30% prinsipal alat kesehatan.')
rep('(boleh negatif = pemulihan; di masukan ini negatif ketiga bulan)', '(boleh negatif = pemulihan; di masukan ini positif di Januari dan negatif di Februari dan Maret)')
rep('Di masukan ini barang cepat laku 200 dan barang menengah 500 per unit.', 'Di masukan ini obat bebas 150 dan produk rantai dingin 2.000 per unit; produk lain kosong.')
rep('- Klaim ditolak = klaim terhitung × persen klaim ditolak prinsipal itu (utama 5%, pendukung 10%).',
    '- Klaim ditolak = klaim terhitung × persen klaim ditolak prinsipal itu (diisi langsung di engine: prinsipal obat 5%, prinsipal alat kesehatan 8%).')
rep('(utama 45 hari, pendukung 30 hari)', '(prinsipal obat 60 hari, prinsipal alat kesehatan 45 hari)')
rep('(prinsipal utama 40, 50, 30 juta; pendukung kosong = nol)', '(prinsipal alat kesehatan 30, 40, 25 juta; prinsipal obat kosong = nol)')
rep('Input: L3.OPS27.KLAIM_DITOLAK_PCT (mengisi L2.E1.TOLAK_PCT), L3.OPS27.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM), L2.E1.UM_PRINSIPAL (diisi langsung). Jangan mengisi L2.E1.TOLAK_PCT dan L2.E1.HARI_TAGIH_KLAIM.\nSaldo awal: L2.E1.PIUTANG_PRINSIPAL per prinsipal (55 juta dan 15 juta); L2.E1.UM_PRINSIPAL per prinsipal (40 juta dan nol).',
    'Input: L2.E1.TOLAK_PCT, L2.E1.UM_PRINSIPAL (keduanya diisi langsung), L3.OPS29.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM; jangan mengisi L2.E1.HARI_TAGIH_KLAIM).\nSaldo awal: L2.E1.PIUTANG_PRINSIPAL per prinsipal (prinsipal obat 45 juta, prinsipal alat kesehatan 20 juta); L2.E1.UM_PRINSIPAL per prinsipal (nol dan 30 juta).')
rep('Porsi dibiayai diisi untuk barang lambat (30%) dan barang proyek (50%). Bunga = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12 (Januari: 350 juta × 11% ÷ 12).',
    'Porsi dibiayai diisi untuk alat kesehatan (30%) dan produk rantai dingin (40%). Bunga = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12 (Januari: 250 juta × 11% ÷ 12).')
rep('Saldo awal: L2.E1.SALDO_PEMBIAYAAN (350 juta).', 'Saldo awal: L2.E1.SALDO_PEMBIAYAAN (250 juta).')

# ---------------- E
rep('| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |',
    '| 4 | Listrik | Bagian dasar: listrik ruang dan kulkas pendingin (lapis khusus, 15 juta) × indeks inflasi × (1 + skenario energi) | jam alat |')
rep('| 6 | Pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | jam alat |',
    '| 6 | Pemeliharaan alat | Bagian dasar: pemeliharaan alat pendingin dan logger suhu (lapis khusus, 6 juta) × indeks inflasi | jam alat |')
rep('Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol).\nInput: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR,',
    'Isian lapis khusus listrik ruang pendingin dan pemeliharaan alat pendingin mengisi **seluruh** bagian dasar pool 4 dan pool 6; tidak ada listrik atau pemeliharaan alat dasar lain di luar keduanya. Bagian dasar pool lain (air, pemeliharaan bangunan, keamanan, mutu, asuransi persediaan) diisi langsung di engine.\nPorsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol).\nInput: L3.OPS29.LISTRIK_RANTAI_DINGIN (mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS29.PEMELIHARAAN_PENDINGIN (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_BANG_DASAR,')
rep('L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.',
    'L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA. Jangan mengisi L2.E1.POOL_LISTRIK_DASAR dan L2.E1.POOL_PEML_ALAT_DASAR.')
rep('(di masukan ini 8.000, 1.500, dan 5.000 per jam alat)', '(di masukan ini 9.000, 1.500, dan 4.000 per jam alat)')
rep('Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (60%), air dan utilitas (50%), dan pemeliharaan alat (40%).',
    'Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (50%), air dan utilitas (50%), dan pemeliharaan alat (40%).')
rep('Di masukan ini faktor serap sedikit di bawah 1 di Januari (sekitar 0,984), tepat 1 di Februari, dan sekitar 0,81 di Maret.',
    'Di masukan ini faktor serap tepat 1 di Januari dan Februari (utilisasi penentu di atas 0,85) dan sekitar 0,788 di Maret (beban kapasitas menganggur sekitar 24,6 juta).')

# ---------------- F, G
rep('Di OPS-27 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)', 'Di OPS-29 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a)')
rep('Di OPS-27 pos ini **kosong (nol)**: komisi grosir dihitung engine sebagai biaya saluran (K-15).', 'Di OPS-29 pos ini **kosong (nol)**: komisi kanal toko obat dan e-katalog dihitung engine sebagai biaya saluran (K-15).')
rep('Di masukan ini hanya kanal toko dan pengecer, 3 juta per bulan.', 'Di masukan ini hanya kanal apotek, 2 juta per bulan.')

# ---------------- I
rep('Di masukan ini rak tambahan gudang dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.',
    'Di masukan ini ruang pendingin tambahan dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.')
rep('Contoh: rak tambahan gudang (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.', 'Contoh: ruang pendingin tambahan (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari.')
rep('- PABRIK (rak dan alat angkut gudang, rak tambahan gudang) ke pool penyusutan', '- PABRIK (rak dan alat angkut gudang, ruang pendingin tambahan) ke pool penyusutan')

# ---------------- K
rep('Di masukan ini revolver ditarik di Januari dan Februari dan sebagian dilunasi di Maret; kas akhir tepat sama dengan kas minimum setiap bulan dan plafon tidak tercapai.',
    'Di masukan ini saldo pembuka revolver 100 juta; revolver sebagian dilunasi di Januari (sekitar 64 juta), ditarik di Februari (sekitar 502 juta), dan sebagian dilunasi di Maret (sekitar 84 juta); kas akhir tepat sama dengan kas minimum (300 juta) setiap bulan dan plafon (1,5 M) tidak tercapai.')

# ---------------- L
rep('Di masukan ini saldo Maret negatif. Pembayaran pajak masuk arus kas operasi.', 'Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.')
rep('**K-86† PPh final.** Tidak ada penghasilan final di OPS-27 (nol).', '**K-86† PPh final.** Tidak ada penghasilan final di OPS-29 (nol).')

# ---------------- M
rep('Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (kosong untuk toko dan pengecer).',
    'Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (rumah sakit dan klinik 1%, toko obat dan e-katalog 0,5%, apotek kosong).')

# ---------------- O.1 pos rincian lapis khusus
rep_blok('| L3.OPS27.PEMENUHAN_GABUNG |', '### O.2 Isi akun TB', """| L3.OPS29.PEMENUHAN_GABUNG | Tingkat pemenuhan per produk × kanal (K-10) = pemenuhan dari stok × (1 − porsi pesanan ditahan kanal); **tidak** termasuk skenario volume. |
| L3.OPS29.RETUR_TOTAL | Tingkat retur per produk × kanal (K-13) = salah kirim + rusak + kelebihan stok; **bukan** porsi retur layak. |
| L3.OPS29.HARGA_FAKTUR_NETO | Harga faktur neto per produk (K-26) = harga faktur × (1 − diskon on-faktur); **tidak** termasuk angkut masuk, skenario bahan, dan rabat target. |
| L3.OPS29.KIRIM_PER_UNIT | Biaya kirim per unit per kanal (K-15a) = (biaya pengiriman kanal ÷ titik antar) ÷ ukuran drop, yaitu biaya pengiriman kanal ÷ unit terkirim kanal (nol bila titik antar atau ukuran drop nol); **termasuk** jasa angkut pihak ketiga, **tidak** termasuk biaya saluran, gaji sopir, dan upah awak. |
| L3.OPS29.JAM_AWAK_UNIT | Jam awak per unit ditangani muat dan kirim (K-15b) = Σ(trip × jam per trip) ÷ Σ unit ditangani aktivitas `muat dan kirim` semua produk (K-21, sudah berbobot), **bukan** ÷ unit terkirim; satu angka untuk semua produk; **tidak** termasuk jam orang aktivitas lain. |
| L3.OPS29.HPP_PER_UNIT | Beban pokok barang per unit, satu angka untuk semua produk = jumlah beban pokok barang terjual semua produk (K-28, sudah bersih retur) ÷ jumlah unit terjual semua produk **sebelum** retur (K-10); **tidak** termasuk biaya gudang dan layan, susut, barang rusak, penghapusan, insentif, dan klaim (label "landed cost dikurangi pendapatan prinsipal ditambah susut" tidak sesuai isi). |

""")
rep('Satuan `unit` berarti pak.', 'Satuan `unit` adalah unit kemasan jual (K-01).')

# ---------------- O.3 memo
rep_blok('**Memo lapis khusus:**', '**Pembanding aktual**', """**Memo lapis khusus** (dihitung, tidak masuk laporan; semuanya per bulan):
- Penjualan rata-rata per hari per produk = unit terjual (K-10) ÷ hari kalender. Hari stok per produk = stok akhir unit ÷ penjualan rata-rata per hari (nol bila penjualan nol). Usulan unit beli = unit dibeli (K-25). Titik pesan ulang per produk = unit terjual × (hari tunggu + hari pengaman dasar + hari tambahan) ÷ hari kalender (tanpa hari siklus).
- Nilai bersih mengejar target per produk = harga perolehan (K-26) × Σ(porsi prinsipal × persen rabat prinsipal) − biaya rata-rata (K-28) × (bunga pembiayaan setahun ÷ 12 × hari stok tambahan ÷ hari kalender + persen penghapusan kedaluwarsa).
- Komitmen pembelian terbuka = Σ produk (nilai pembelian × hari tunggu) ÷ hari kalender.
- Unit diklaim saat terima, rabat per unit dibeli (= rabat ÷ unit dibeli) dan harga beli neto (= harga perolehan − rabat per unit), nilai unit masuk (= unit layak × harga perolehan), nilai stok lama (= saldo persediaan × porsi umur lama), susut dan rusak per unit terjual, nilai susut + rusak + penghapusan, kerugian rusak setelah klaim, penyisihan total, persediaan total, beban pokok barang total.
- Harga jual neto per unit per produk = Σ kanal pendapatan neto ÷ unit terjual; margin kotor per unit = harga jual neto − biaya rata-rata (K-28); kontribusi per unit = margin kotor per unit − jumlah biaya pengiriman semua kanal ÷ jumlah unit terkirim semua kanal.
- Porsi pendapatan per kanal = pendapatan neto kanal ÷ pendapatan neto semua kanal; penjualan tertunda karena pesanan tertahan = Σ kanal [Σ produk (unit dipesan × harga jual K-10) × porsi pesanan ditahan kanal]; fill rate per produk = unit terjual ÷ Σ kanal unit dipesan.
- Drop size dan unit per faktur per kanal = ukuran drop (K-15a, dua baris kembar); utilisasi muatan = muatan per trip ÷ kapasitas muat; biaya kirim per drop = biaya pengiriman kanal ÷ titik antar; biaya pengiriman total; volume terealisasi dan unit diambil per kanal = unit terkirim kanal (dua baris kembar).
- Pendapatan neto total, retur total Rp, piutang usaha total (= Σ saldo piutang kanal K-90, sebelum cadangan), piutang rabat (= Σ piutang prinsipal), nilai klaim per prinsipal (= klaim terhitung), klaim terbuka per prinsipal (= piutang prinsipal), persen rabat per prinsipal, pendapatan dari prinsipal per unit (= (rabat + insentif) ÷ unit terjual) dan totalnya (= Σ rabat + insentif).
- Siklus kas per kanal = hari stok rata-rata tertimbang unit terjual [Σ produk (stok akhir unit ÷ unit terjual × hari kalender × unit terjual) ÷ Σ unit terjual] + hari piutang kanal − hari utang bahan.

""")
rep('Input (kosong pada bulan BP): L3.OPS27.STOK_OPNAME, L3.OPS27.UNIT_FAKTUR, L3.OPS27.RABAT_DITERIMA, L2.E1.STOK_AKTUAL_GL.',
    'Input (kosong pada bulan BP): L3.OPS29.STOK_OPNAME, L3.OPS29.UNIT_FAKTUR, L3.OPS29.RABAT_DITERIMA, L2.E1.STOK_AKTUAL_GL.')

# ---------------- P
rep("| produk `p` | E1 | `barang cepat laku`, `barang menengah`, `barang lambat`, `barang proyek` | K-10; satuan pak; berat 5, 10, 15, 40 kg |",
    "| produk `p` | E1 | `obat keras`, `obat bebas`, `alat kesehatan`, `produk rantai dingin` | K-10; satuan unit |")
rep("| kanal `c` | E1 | `toko dan pengecer`, `proyek dan kontraktor`, `grosir` | K-10, K-15a; keempat produk dijual ke ketiga kanal |",
    "| kanal `c` | E1 | `apotek`, `rumah sakit dan klinik`, `toko obat dan e-katalog` | K-10, K-15a; keempat produk dijual ke ketiga kanal |")
rep("| prinsipal `r` | E1 | `prinsipal utama`, `prinsipal pendukung` | K-27, K-28c |",
    "| prinsipal `r` | E1 | `prinsipal obat`, `prinsipal alat kesehatan` | K-27, K-28c |")
rep("`rak tambahan gudang` (`PABRIK`; belanja Jan dan Feb, siap Feb)", "`ruang pendingin tambahan` (`PABRIK`; belanja Jan dan Feb, siap Feb)")
rep("Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol. Daftarnya: pesanan per bulan (K-15b), unit terkirim per kanal dan jumlah unit terkirim (berat rata-rata, jam awak, K-15b), berat rata-rata (kapasitas muat, K-15b), unit per titik antar, titik antar per rute, dan kapasitas muat (K-15a),",
    "Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol. Daftarnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jumlah unit ditangani `muat dan kirim` (jam awak, K-15b),")
rep("stok lalu + unit layak tiap produk (K-28).", "stok lalu + unit layak tiap produk (K-28); untuk memo: unit terjual, unit dibeli, titik antar, unit dipesan, dan pendapatan neto total.")

rep('| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a); kredit di masukan ini |',
    '| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini debit di Januari dan Februari dan kredit tipis di Maret |')

# ---------------- revisi 10: jam awak dibagi unit ditangani muat dan kirim (kalimat yang berasal dari bahan beku OPS-27)
rep('butuh unit dibeli D dan jam awak B)',
    'butuh unit dibeli D dan trip B; jam awak per unit K-15b dihitung di sini, sesudah K-21)')
rep('Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit dari K-15b (sama untuk semua produk); aktivitas lain diisi langsung per produk.',
    'Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit ditangani dari K-15b (sama untuk semua produk). Karena pembaginya unit ditangani yang sama, jam orang aktivitas itu tepat sama dengan jumlah atas kanal dari (trip armada sendiri × jam awak per trip). Aktivitas lain diisi langsung per produk.')
rep('Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit (K-15b).',
    'Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit ditangani (K-15b), yaitu seluruh jam awak semua trip armada sendiri.')
rep('untuk `muat dan kirim` jam per unit = jam awak K-15b; **tidak** termasuk jam alat.',
    'untuk `muat dan kirim` jam per unit = jam awak per unit ditangani K-15b, sehingga jumlahnya = Σ(trip × jam awak per trip); **tidak** termasuk jam alat.')

# ---------------- revisi 11: klaim saat terima tanpa biaya proses sendiri; hubungan kontrol TB
rep('- Klaim saat terima = unit diklaim saat terima (K-25) × harga perolehan per unit (K-26).\n',
    '- Klaim saat terima = unit diklaim saat terima (K-25) × (harga perolehan per unit (K-26) − biaya proses sendiri per unit). Biaya proses sendiri tidak ditagihkan ke prinsipal, sama seperti pada nilai pembelian. Di masukan ini biaya proses per unit kosong (nol) untuk semua produk, jadi pengalinya sama dengan harga perolehan per unit.\n')
rep('= unit dibeli × selisih terima × harga perolehan; **tidak** termasuk klaim barang rusak dari retur.',
    '= unit dibeli × selisih terima × (harga perolehan − biaya proses sendiri per unit, nol di masukan ini); **tidak** termasuk klaim barang rusak dari retur.')
rep('biaya gudang dicatat di akun SDM, penyusutan, dan pool **dan juga** lewat biaya layan yang dibebankan ke beban pokok laporan; ',
    'biaya gudang dicatat di akun SDM, penyusutan, dan pool. Biaya layan yang dibebankan ke beban pokok laporan **tidak** punya akun sendiri, jadi biaya itu tidak tercatat dua kali; ')
rep('Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100. ',
    'Satu-satunya yang tercatat dua kali adalah beban kapasitas menganggur: akun IDLE mencatat ulang biaya tetap yang sudah ada di akun menurut sifat, tanpa akun lawan (akun reklasifikasi). Hubungan kontrol di tiap akhir bulan: jumlah semua akun neraca = nol; jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. ')
rep('| IDLE | beban kapasitas menganggur (K-31) |',
    '| IDLE | beban kapasitas menganggur (K-31); debit; akun reklasifikasi tanpa akun lawan |')

s = s.replace('L3.OPS27.', 'L3.OPS29.')
open(DST, 'w', encoding='utf-8').write(s)
print('tahap 1 selesai; sisa OPS27:', s.count('OPS27') + s.count('OPS-27'))
