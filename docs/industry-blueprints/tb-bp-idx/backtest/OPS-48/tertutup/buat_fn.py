"""Menyusun bagian_FN.md: paragraf lapis umum yang isinya sama diambil dari OPS-43 (registry L1 dan L2-IF identik);
sisanya disesuaikan. Tiap penggantian harus kena tepat sekali."""
import re
T = '/home/claude/backtest/'
src = open(T + 'OPS-48/tertutup/sumber_OPS-43_bagian_FN.md', encoding='utf-8').read()


def para(k):
    m = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d+[a-z]?†? |^---$|\Z)', src)
    assert m, k; return m.group(0)


def ganti(k, *ps):
    global src
    p = q = para(k)
    for a, b in ps:
        assert q.count(a) == 1, (k, a, q.count(a)); q = q.replace(a, b)
    src = src.replace(p, q)


def tulis(k, teks):
    global src
    p = para(k); src = src.replace(p, teks.strip() + '\n\n')


ganti('K-40', ('Satuan waktu terjual per pelanggan', 'Malam dan sesi terjual per kanal'), ('OPS-43', 'OPS-48'))
tulis('K-41', '''**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu (di masukan hanya `kanal OTA`, 15%). Dasarnya **seluruh** pendapatan neto kanal: kamar **dan** layanan (restoran, minibar dan laundry) tamu OTA, sesudah potongan, tanpa pungutan, dan tanpa dikurangi uang muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Disajikan di beban penjualan.
Input: L1.8.KOMISI_PCT.''')
ganti('K-42', ('dasar 12 juta', 'dasar 40 juta'), ('Kena PPN masukan dan masuk', 'Masuk dasar PPN masukan (K-81) dan'))
ganti('K-43', ('per pelanggan per bulan', 'per kanal per bulan'), ('`pemilik barang kontrak`, 8 juta di Februari, misalnya biaya mengikuti tender', '`kanal OTA`, 15 juta di Februari'),
      ('Kena PPN masukan dan masuk', 'Masuk dasar PPN masukan (K-81) dan'))
ganti('K-45', ('dan delapan pos diisi: sewa kantor 15 juta, listrik dan air 4 juta, jasa profesional 25 juta, ATK 2,5 juta, TI 8 juta, telepon dan internet 3 juta, perjalanan 6 juta, perizinan 5 juta. Semuanya kena PPN masukan, masuk akrual,',
               'dan tujuh pos diisi: listrik dan air 6 juta, jasa profesional 30 juta, ATK 4 juta, TI 15 juta, telepon dan internet 5 juta, perjalanan 5 juta, perizinan 6 juta (jumlah dasar 71 juta). Semuanya masuk dasar PPN masukan, masuk akrual,'),
      ('40 juta × 25% per bulan', '60 juta × 25% = 15 juta per bulan'))
tulis('K-50', '''**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (housekeeping), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi hotel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-48, jadi 18, 20, 6, 5, dan 8 orang tetap sepanjang horizon. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan operator (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.''')
tulis('K-52', '''**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `kamar hotel`) × tarif jam harian (25.000) × indeks upah × (1 + skenario upah). Ruang pertemuan berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada tipe berbasis BORONG dan tidak ada tarif borongan layanan. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 2.850 × 8 ÷ 14 × 25.000 = 40.714.286.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).''')
ganti('K-55', ('lembur, upah harian, dan upah TKBM', 'lembur dan upah harian'))
ganti('K-56', ('upah harian dan TKBM bulan itu', 'upah harian bulan itu'))
ganti('K-58', ('upah harian dan TKBM (hanya LANGSUNG)', 'upah harian (hanya LANGSUNG)'))
ganti('K-61', ('Di masukan ini perlengkapan lapangan baru (tujuan PABRIK, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari.',
               'Di masukan ini renovasi kamar (tujuan PABRIK, umur 96 bulan, tanpa nilai sisa) dibelanjakan Januari (900 juta) dan Februari (600 juta) dan siap pakai Maret: 1,5 miliar tetap di AdP sampai akhir Februari.'))
ganti('K-62', ('(dermaga dan lapangan, alat bongkar muat utama, perlengkapan lapangan baru)', '(bangunan hotel, mesin dan instalasi gedung, renovasi kamar mulai Maret)'),
      ('Penyusutan per tujuan:', 'Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:'))
ganti('K-63', ('dengan hasil 150 juta.', 'dengan hasil 230 juta; nilai bukunya akhir Februari 232,5 juta, jadi **rugi** 2,5 juta.'))
ganti('K-64', ('alat angkat sewa (tujuan', 'kendaraan antar jemput sewa (tujuan'), ('12 juta per bulan untuk 24 bulan', '18 juta per bulan untuk 24 bulan'),
      ('Aset hak guna awal sama besar.', 'Aset hak guna awal sama besar (di masukan ini 386.204.780).'))
ganti('K-65', ('saldo pembuka 20 juta dibagi 12 bulan; pembayaran Januari 60 juta bermasa 12 bulan menambah 5 juta per bulan.',
               'saldo pembuka 30 juta dibagi 12 bulan = 2,5 juta per bulan; pembayaran Januari 180 juta bermasa 12 bulan menambah 15 juta per bulan.'))
ganti('K-71', ('kas minimum (1 miliar)', 'kas minimum (1,5 miliar)'), ('plafon 2 miliar', 'plafon 3 miliar'), ('saldo pembuka 300 juta', 'saldo pembuka 500 juta'),
      ('Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi.', 'Pada masukan ini revolver lunas di Januari, tidak bergerak di Februari, dan **ditarik lagi** di Maret (sekitar 1,02 miliar, karena dividen), sehingga kas akhir Maret tepat 1,5 miliar. Penarikan Maret belum berbunga di Maret.'))
tulis('K-80', '''**K-80† PPN keluaran.** Dasar per kanal = (pendapatan neto kanal (K-16) − uang muka yang diperhitungkan bulan itu + uang muka diterima bulan itu (K-18)) × porsi kena PPN kanal itu. PPN keluaran = jumlah dasar × tarif PPN (11%). Di masukan ini porsi kena PPN **nol** untuk ketiga kanal (jasa hotel dikenai pungutan daerah, K-19b), jadi PPN keluaran **nol**.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.''')
tulis('K-81', '''**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Di masukan ini porsinya **nol**, jadi PPN masukan **nol**. PPN yang tidak dapat dikreditkan tidak ditambahkan ke beban mana pun: harga dan beban dipakai apa adanya.

Dasar pembelian non-bahan tetap dihitung, karena ia pos laporan dan dasar utang lain-lain (K-92). Isinya: 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + beban penjualan khusus engine (K-13). **Tidak** termasuk: pembelian bahan, belanja modal, gaji, upah harian, BPJS, komisi, pungutan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Pembelian bahan = jumlah nilai pembelian ketiga bahan (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.''')
tulis('K-82', para('K-82').rstrip() + ' Di masukan ini saldo pembuka, PPN keluaran, PPN masukan, setoran, dan saldo PPN semuanya **nol** di ketiga bulan.')
ganti('K-83', ('(5 juta per bulan)', '(8 juta per bulan)'))
ganti('K-84', ('(150 juta per bulan)', '(180 juta per bulan)'), ('(100 juta di Maret)', '(150 juta di Maret)'))
ganti('K-85', ('(8, 9,5, 9 juta; saldo pembuka 8 juta)', '(12, 13, 12,5 juta; saldo pembuka 11 juta)'), ('nonkas. Saldo', 'nonkas. Jadi manfaat 1 juta di Januari dan Februari, beban 0,5 juta di Maret. Saldo'))
ganti('K-86', ('OPS-43', 'OPS-48'))
tulis('K-90', '''**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan neto kanal bulan itu (K-16) − uang muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN; di sini 1) × hari piutang (DSO) ÷ hari kalender. DSO 2 (langsung), 30 (OTA), 45 (korporat); faktor hari boleh di atas 1. **Pungutan (K-19b) tidak ditambahkan** ke piutang, komisi dan deposit jaminan tidak dikurangkan, dan aset kontrak (K-19a) tidak dikurangkan. Saldo cadangan kerugian per kanal = saldo piutang × persen cadangan (0,5%, 1%, 2%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.''')
ganti('K-91', ('Saldo = pembelian bahan', 'Saldo = nilai pembelian ketiga bahan'), ('porsi PPN masukan)', 'porsi PPN masukan; di sini 1)'))
ganti('K-92', ('dan solar)', 'dan energi langsung)'), ('porsi PPN masukan)', 'porsi PPN masukan; di sini 1)'))
ganti('K-93', ('adalah pembayaran di muka engine (K-18)', 'adalah uang muka tamu di engine (K-18)'))
tulis('K-94', '''**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp amenities dan linen, bahan makanan dan minuman, dan suku cadang (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.''')
ganti('K-96', ('(pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19)', '(uang muka tamu, K-18, + deposit jaminan, K-19, + utang pungutan, K-19b)'))
ganti('K-100', ('laba pelepasan aset tetap (K-63) + uang jaminan pelanggan yang dipotong (K-19)', 'laba (rugi) pelepasan aset tetap (K-63) + no-show ditagih dari deposit, ketiga kanal (K-19)'))
ganti('K-103', ('pembayaran di muka dan uang jaminan pelanggan,', 'uang muka tamu, no-show ditagih, pungutan yang diterima dan disetor,'), ('PPN atas pembelian (termasuk atas belanja modal), ', ''),
      ('(dividen 2,5 miliar di Maret)', '(dividen 2 miliar di Maret)'), ('− laba pelepasan aset tetap (K-63)', '− laba pelepasan aset tetap (K-63; rugi berarti ditambahkan)'))
sisa = re.findall(r'(?i)[^\n]{0,40}(?:pelanggan|solar|tkbm|dermaga|lapangan|OPS-43|air bersih|kontrak`|spot)[^\n]{0,40}', src)
for s in sisa: print('periksa:', s)
open(T + 'OPS-48/tertutup/bagian_FN.md', 'w', encoding='utf-8').write(src.rstrip() + '\n\n')
