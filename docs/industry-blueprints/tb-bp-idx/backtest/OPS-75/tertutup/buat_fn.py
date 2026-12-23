"""Menyusun bagian_FN.md dari sumber_OPS55_bagian_FN.md, salinan beku OPS-55 sebelum revisi 11 (registry L1, L2-IF, L2-E5 identik). Tiap penggantian harus kena tepat sekali."""
import re
T = '/home/claude/backtest/'
src = open(T + 'OPS-75/tertutup/sumber_OPS55_bagian_FN.md', encoding='utf-8').read()


def para(k):
    m = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d+[a-z]?†? |^---$|\Z)', src)
    assert m, k; return m.group(0)


def ganti(k, *ps):
    global src
    p = q = para(k)
    for a, b in ps:
        assert q.count(a) == 1, (k, a, q.count(a)); q = q.replace(a, b)
    src = src.replace(p, q)


def tulis(k, isi):
    global src
    src = src.replace(para(k), isi.strip() + '\n\n')


ganti('K-40', ('Pengunjung dan slot terjual per kanal', 'Satuan waktu terjual per kanal'), ('OPS-55', 'OPS-75'))
tulis('K-41', '''**K-41† Komisi.** Pendapatan bersih kanal (K-16) × persen komisi kanal itu. Di masukan hanya `pengguna uang elektronik` (0,2%), dan kanal itu tidak punya pendapatan konstruksi atau kompensasi, jadi dasarnya sama dengan pendapatan neto kanalnya: sesudah potongan langganan dan transaksi tak terbayar, tanpa PPN, dan tanpa dikurangi penerimaan di muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Disajikan di beban penjualan. Berbeda dari biaya layanan pembayaran 1% (K-35l) yang ada di beban pokok.
Input: L1.8.KOMISI_PCT.''')
ganti('K-42', ('(dasar 150, 70, dan 110 juta)', '(dasar 300, 200, dan 250 juta)'))
tulis('K-43', '''**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong (nol) di masukan ini.
Input: L1.8.LISTING (kosong).''')
ganti('K-44', ('komisi + promosi + listing +', 'komisi + promosi + listing (nol) +'), ('beban penjualan khusus engine (K-13).', 'beban penjualan khusus engine (K-13, nol).'))
ganti('K-45', ('dan tujuh pos diisi: listrik dan air 5 juta, jasa profesional 25 juta, ATK 3 juta, TI 18 juta, telepon dan internet 4 juta, perjalanan 4 juta, perizinan 8 juta (jumlah dasar 67 juta)',
               'dan sembilan pos diisi: listrik dan air 45 juta, telepon dan internet 40 juta, ATK 25 juta, perjalanan 60 juta, jasa profesional 350 juta, perizinan 50 juta, asuransi non-operasi 30 juta, TI 220 juta, administrasi bank 15 juta (jumlah dasar 835 juta)'),
      ('50 juta × 25% = 12,5 juta', '600 juta × 25% = 150 juta'))
ganti('K-50', ('LANGSUNG (petugas loket, gerbang, wahana, dan outlet)', 'LANGSUNG (petugas gerbang, jalur, dan terminal)'), ('staf operasi taman', 'staf operasi konsesi'), ('OPS-55', 'OPS-75'),
      ('60, 35, 8, 6, dan 9 orang', '90, 60, 25, 8, dan 30 orang'), ('Pekerja harian lepas tidak dihitung', 'Pekerja harian tidak dihitung'))
tulis('K-52', '''**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `kapasitas terminal dan landasan`) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Lajur jalan atau rel dan ruang komersial berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada tipe berbasis BORONG dan tidak ada tarif borongan layanan. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 230.000 × 0,02 × 30.000 = 138.000.000; Februari: 160.000 × 0,02 × 30.000 × 1,04 = 99.840.000.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).''')
i = para('K-55')
ganti('K-55', ('mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM', 'mengikat untuk STAF_PABRIK dan UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM'))
tulis('K-60', '''**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu. Untuk `gedung kantor dan gerbang` dan `peralatan tol dan sistem`, akumulasi pembukanya lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang. Hak konsesi **bukan** aset register; ia dihitung di K-35d dan K-35e.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.''')
ganti('K-61', ('wahana baru (tujuan PABRIK, umur 120 bulan', '`peralatan gerbang baru` (tujuan PABRIK, umur 96 bulan'), ('Januari (700 juta) dan Februari (1,1 miliar)', 'Januari (4 miliar) dan Februari (3 miliar)'), ('1,8 miliar tetap', '7 miliar tetap'),
      ('Input: L1.11.CAPEX', 'Biaya konstruksi konsesi **tidak** termasuk belanja modal ini (K-35a).\nInput: L1.11.CAPEX'))
ganti('K-62', ('(bangunan dan kolam, wahana dan mesin, wahana baru mulai Maret)', '(gedung kantor dan gerbang, peralatan tol dan sistem, peralatan gerbang baru mulai Maret)'))
ganti('K-63', ('dengan hasil 200 juta; nilai bukunya akhir Februari sekitar 198,54 juta, jadi **laba** sekitar 1,46 juta.', 'dengan hasil 3,5 miliar; nilai bukunya akhir Februari 3.031.250.000, jadi **laba** 468.750.000.'))
ganti('K-64', ('kereta wisata sewa', 'kendaraan patroli sewa'), ('15 juta per bulan', '180 juta per bulan'), ('321.837.317', '3.862.047.803'))
ganti('K-65', ('saldo pembuka 20 juta dibagi 12 bulan = 1.666.666,67 per bulan; pembayaran Januari 120 juta bermasa 12 bulan menambah 10 juta per bulan.',
               'saldo pembuka 300 juta dibagi 12 bulan = 25 juta per bulan; pembayaran Januari 1,8 miliar bermasa 12 bulan menambah 150 juta per bulan.'))
ganti('K-66', ('pembelian bahan, komisi, promosi, listing,', 'pembelian bahan, biaya konstruksi, amortisasi hak, bagi hasil, tambahan provisi, pekerjaan pemeliharaan besar, denda, komisi, promosi, listing,'))
ganti('K-67', ('**K-67 Provisi umum.** ', '**K-67† Provisi umum.** Terpisah dari provisi pemeliharaan besar konsesi (K-35i). '))
ganti('K-70', ('**K-70 ', '**K-70† '), ('Bunga dibayar tunai bulan itu', 'Seluruh bunga dibayar tunai bulan itu'),
      ('dan disajikan di arus kas operasi;', 'dan disajikan di arus kas operasi, kecuali bagian yang dikapitalisasi ke hak konsesi (K-35c): bagian itu mengurangi beban keuangan (K-100) dan keluar di arus kas investasi sebagai bagian penambahan hak (K-103);'))
s = para('K-71'); i = s.index('kas minimum (1 miliar)')
ganti('K-71', ('kas minimum (1 miliar)', 'kas minimum (40 miliar)'), ('plafon 2,5 miliar', 'plafon 150 miliar'), ('saldo pembuka 400 juta', 'saldo pembuka nol'),
      ('Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi; kas tetap di atas kas minimum walaupun ada dividen di Maret.',
       'Pada masukan ini revolver tidak bergerak di Januari (kas 60,96 miliar, saldo revolver nol), lalu ditarik di Februari (sekitar 15,63 miliar) dan di Maret (sekitar 13,97 miliar), sehingga kas akhir kedua bulan itu tepat 40 miliar. Penarikan Februari baru berbunga di Maret; penarikan Maret belum berbunga.'))
ganti('K-72', ('Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.', 'Setoran modal dan dividen kosong di masukan ini.\nInput: L1.13.SETOR_MODAL, L1.13.DIVIDEN (keduanya kosong).'))
tulis('K-80', '''**K-80† PPN keluaran.** Dasar per kanal = (pendapatan **neto** kanal (K-16) − penerimaan di muka yang diperhitungkan bulan itu + penerimaan di muka yang diterima bulan itu (K-18)) × porsi kena PPN kanal itu. PPN keluaran = jumlah dasar keenam kanal × tarif PPN (11%). Porsi kena PPN 1 untuk pengguna tunai, uang elektronik, maskapai dan operator kereta, dan penyewa komersial; 0 untuk pemberi konsesi dan konstruksi. Pendapatan konstruksi, kompensasi, bunga efektif, pembayaran ketersediaan, uang jaminan, dan hasil pelepasan aset **tidak** masuk dasar. Contoh Januari: (40.361.310.000 − 500.000.000 + 2.700.000.000) × 11% = 4.681.744.100.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.''')
tulis('K-81', '''**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61) + dasar PPN masukan konsesi) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (di sini 1).
- Pembelian bahan = nilai pembelian material pemeliharaan (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan (pos laporan, juga dasar utang lain-lain K-92) = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38, **termasuk** biaya layanan pembayaran) + pengiriman lapis umum (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (nol).
- Dasar PPN masukan konsesi = biaya konstruksi ketiga perjanjian (K-35a, **biaya**, bukan pendapatan konstruksi) + pekerjaan pemeliharaan besar yang dibayar (K-35i). Bagian ini **tidak** masuk pos "pembelian non-bahan" dan tidak menimbulkan utang lain-lain.

Tidak masuk dasar mana pun: gaji, upah harian, BPJS, komisi, bagi hasil, kewajiban dan pembayaran tetap kepada pemberi konsesi, denda, bunga (termasuk yang dikapitalisasi), margin konstruksi, biaya dibayar di muka, sewa PSAK 116, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.''')
s = para('K-82'); i = s.index(' Di masukan ini saldo pembuka, PPN keluaran')
ganti('K-82', (s[i:].rstrip(), ' Di masukan ini saldo pembuka 3 miliar disetor di Januari, saldo akhir Januari 1.383.123.494 disetor di Februari, saldo akhir Februari **negatif** (−129.100.248, lebih bayar) sehingga setoran Maret nol dan lebih bayar itu mengurangi saldo Maret.\nSaldo awal: L1.13.SALDO_PPN.'))
ganti('K-83', ('(6 juta per bulan)', '(150 juta per bulan)'))
ganti('K-84', ('(250 juta per bulan)', '(2,8 miliar per bulan)'), ('(120 juta di Maret)', '(4 miliar di Maret)'))
ganti('K-85', ('(9, 9,5, 10 juta; saldo pembuka 8,5 juta)', '(210, 230, 240 juta; saldo pembuka 200 juta)'), ('Jadi manfaat 0,5 juta setiap bulan.', 'Jadi manfaat 10 juta di Januari, 20 juta di Februari, dan 10 juta di Maret.'))
ganti('K-86', ('OPS-55', 'OPS-75'))
tulis('K-90', '''**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan **neto** kanal bulan itu (K-16) − penerimaan di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN; di sini 1,11) × hari piutang (DSO) ÷ hari kalender. DSO 1 (tunai), 2 (uang elektronik), 30 (maskapai dan operator kereta; di Februari 30/28, di atas 1), 15 (penyewa komersial). Kanal pemberi konsesi dan konstruksi tidak pernah punya piutang usaha: piutangnya dihitung di K-35f dan K-35j. Aset kontrak (K-19a) dan biaya layanan pembayaran (K-35l) tidak dikurangkan. Saldo cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (maskapai dan operator kereta 1%, penyewa komersial 2%, kanal lain kosong). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Januari dan Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Transaksi tak terbayar (K-12) mengurangi pendapatan, bukan lewat cadangan ini.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.''')
ganti('K-91', ('nilai pembelian ketiga bahan bulan itu', 'nilai pembelian material pemeliharaan bulan itu'), ('di sini 1)', 'di sini 1,11)'))
ganti('K-92', ('jadi termasuk pool 4 sampai 10 dan energi langsung', 'jadi termasuk pool 4 sampai 10, energi langsung, dan biaya layanan pembayaran'), ('di sini 1)', 'di sini 1,11)'), ('hari utang lain (25)', 'hari utang lain (30)'),
      ('Belanja modal tidak menimbulkan utang.', 'Belanja modal tidak menimbulkan utang. Utang kontraktor konstruksi dihitung terpisah (K-35b).'))
ganti('K-93', ('uang muka tiket dan venue di engine', 'penerimaan di muka di engine'))
tulis('K-94', '''**K-94† Persediaan di neraca.** Persediaan = saldo Rp material pemeliharaan jalan dan rel (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.''')
ganti('K-95', ('aset operasi lain engine (aset kontrak, K-19a)', 'aset operasi lain engine (aset kontrak, K-19a, + **piutang konsesi**, K-35f, + **piutang kompensasi**, K-35j)'))
s = para('K-96'); i = s.index('liabilitas operasi lain engine')
ganti('K-96', (s[i:].rstrip(), 'liabilitas operasi lain engine: penerimaan di muka (K-18) + uang jaminan (K-19) + utang pungutan (nol) + **utang kontraktor** (K-35b) + **utang bagi hasil** (K-35g) + **liabilitas konsesi** (K-35h) + **provisi pemeliharaan besar** (K-35i).'))
ganti('K-100', ('- Pendapatan bersih (K-16)', '- Pendapatan bersih (K-16; **termasuk** pendapatan konstruksi dan kompensasi)'),
      ('+ tiket hangus ketiga kanal (K-19) + input lain-lain, dikurangi beban provisi (K-67)', '+ bunga efektif piutang konsesi (K-35f) − denda pelayanan (K-35k) + input lain-lain − beban provisi umum (K-67)'),
      ('+ bunga sewa − pendapatan bunga', '+ bunga sewa + akresi liabilitas konsesi (K-35h) + akresi provisi pemeliharaan besar (K-35i) − bunga dikapitalisasi (K-35c) − pendapatan bunga (input)'))
ganti('K-101', ('(semua tujuan) + penyusutan aset hak guna.', '(semua tujuan) + penyusutan aset hak guna + **amortisasi hak konsesi** (K-35e).'))
ganti('K-102', ('+ aset hak guna + saldo pajak tangguhan', '+ aset hak guna + **saldo hak konsesi ketiga perjanjian** (K-35d) + saldo pajak tangguhan'))
ganti('K-103', ('Karena itu bunga, pajak, uang muka tiket dan venue, tiket hangus, pungutan yang diterima dan disetor, dan pembayaran biaya dibayar di muka berada di operasi.',
                'Karena itu bunga yang dibebankan, pajak, penerimaan di muka, uang jaminan, pembayaran biaya dibayar di muka, bagi hasil, pekerjaan pemeliharaan besar, pembayaran tetap kepada pemberi konsesi, dan semua perubahan piutang konsesi dan piutang kompensasi berada di operasi. Penambahan piutang konsesi dari konstruksi **mengurangi** arus kas operasi lewat kenaikan aset modal kerja.'),
      ('hasil pelepasan aset tetap − belanja modal (tanpa PPN).', 'hasil pelepasan aset tetap − belanja modal (tanpa PPN) − **penambahan hak konsesi** (K-35d) seluruhnya, yaitu bagian takberwujud pendapatan konstruksi termasuk marginnya, bunga dikapitalisasi, **dan** kewajiban tetap yang baru diakui walaupun nonkas (lawannya kenaikan liabilitas konsesi, ada di operasi).'),
      (' (dividen 3 miliar di Maret)', ' (setoran modal dan dividen nol)'))
ganti('K-104', ('(tanpa pembelian bahan dan belanja modal)', '(tanpa pembelian bahan, belanja modal, dan dasar PPN masukan konsesi)'))
src = src.replace('uang muka yang diperhitungkan', 'penerimaan di muka yang diperhitungkan')
for x in re.findall(r'(?i)[^\n]{0,40}(?:pengunjung|\bslot|venue|tiket|wahana|\bagen\b|loket|kimia|merchandise|OPS-55|ketiga kanal|kedua tipe|pungutan|K-1[0-9][a-z]?\b)[^\n]{0,40}', src): print('periksa:', x)
open(T + 'OPS-75/tertutup/bagian_FN.md', 'w', encoding='utf-8').write(src.rstrip() + '\n\n')
