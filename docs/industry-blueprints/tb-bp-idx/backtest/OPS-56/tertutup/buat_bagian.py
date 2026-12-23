"""Menyusun bagian_A.md, bagian_FN.md, bagian_OP.md (dari OPS-43: registry L1, L2-IF, L2-E5 identik, PPN hidup) dan menggabungkan ../KEBIJAKAN.md.
Tiap penggantian harus kena tepat sekali. Bagian B-E, O.1, O.3 ditulis tangan: bagian_BE.md, bagian_O1.md, bagian_O3.md."""
import re
T = '/home/claude/backtest/'; D = T + 'OPS-56/tertutup/'; S = D + 'beku_OPS-43_'      # salinan beku (revisi 11); berkas paket OPS-43 tidak dibaca lagi
baca = lambda p: open(p, encoding='utf-8').read()


class Teks:
    def __init__(s, t): s.t = t
    def g(s, a, b, n=1):
        assert s.t.count(a) == n, (a[:100], s.t.count(a)); s.t = s.t.replace(a, b)
    def para(s, k):
        m = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d+[a-z]?†? |^---$|\Z)', s.t); assert m, k; return m.group(0)
    def k(s, k, *ps):
        p = q = s.para(k)
        for a, b in ps:
            assert q.count(a) == 1, (k, a[:100], q.count(a)); q = q.replace(a, b)
        s.t = s.t.replace(p, q)
    def baris(s, awal, baru):
        i = s.t.index(awal); j = s.t.index('\n', i); s.t = s.t[:i] + baru + s.t[j:]


# ---------------- A
a = Teks(baca(S + 'bagian_A.md'))
a.baris('# KEBIJAKAN', '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-56 (pusat belanja dengan menara kantor: sewa ruang per m²-bulan, service charge, pemulihan listrik, bagi hasil omzet, parkir, dan area promosi)')
a.baris('Paket: lapis 1', 'Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-56 (sewa garis lurus setelah bulan bebas sewa, selisih terhadap tagihan, kontribusi fit-out, uang jaminan, sewa di muka, komisi agen atas nilai sewa seluruh masa, bagi hasil omzet, dan properti investasi). Satu engine, tanpa eliminasi antar-engine.')
i = a.t.index('- **tipe** = sumber daya'); j = a.t.index('\n---', i)
a.t = a.t[:i] + '''- **zona** = tipe ruang yang disewakan: `zona ritel`, `zona kantor`;
- **m²-bulan** = satu m² disewa selama satu bulan (satuan jual engine);
- **kategori penyewa** (atau "kategori") = `penyewa anchor`, `penyewa lini`, `penyewa kantor` ("kanal" di lapis umum). Anchor dan lini hanya di zona ritel; kantor hanya di zona kantor;
- **lini pendukung** = `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi`;
- **luas perjanjian baru** = luas perjanjian baru **dan perpanjangan** bulan itu (satu isian, `L3.OPS56.M2_BARU`), dibaca apa adanya. Luas diperpanjang (`L3.OPS56.M2_DIPERPANJANG`) adalah isian lain yang hanya dipakai untuk luas kosong dan jaminan keluar; jangan ditambahkan ke sini;
- **aset sewa garis lurus** = kumulatif pendapatan sewa diakui dikurangi tarif tagih (K-10b); **aset kontrak** = pendapatan yang belum bernota (K-19a). Keduanya pos yang berbeda.
''' + a.t[j:]
a.t = a.t.replace('OPS-43', 'OPS-56')
a.g('C (kapasitas dan volume), B (tarif dan pendapatan), D (bahan dan solar), H (SDM; butuh jam orang dan ton dari C)', 'C (luas dan volume; tarif K-10a lebih dulu untuk bagi hasil omzet), B (pendapatan, insentif, sewa di muka, uang jaminan, komisi agen), D (bahan dan energi), H (SDM; butuh jam orang dan jumlah kendaraan dari C)')
a.baris('**K-01†', '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual kapasitas adalah m²-bulan; satuan lini pendukung mengikuti K-23; bahan dalam satuan; energi dalam kWh dan m³. Tidak ada pembulatan di langkah antara: luas, kendaraan, hari atrium, dan stok boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif sewa, tarif pendukung, harga bahan, dan harga energi adalah harga **tanpa PPN**.')
a.g('pembanding kebutuhan operator (K-23a); kapasitas memakai hari jual (K-20) dan semua saldo berbasis hari memakai hari kalender', 'pembanding kebutuhan staf (K-23a); kapasitas tidak bergantung pada hari (K-20); luas tertunda, luas kosong (K-21a), dan semua saldo berbasis hari memakai hari kalender')
a.g('dan biaya solar (K-28)', 'dan energi langsung listrik dan air penyewa (K-28)')
a.g('tarif jam harian, dan upah TKBM per ton (K-52)', 'tarif jam harian, dan upah juru parkir per kendaraan (K-52)')
a.g('tarif tambat, tarif tumpuk, tarif ketiga layanan, harga air dan harga suku cadang, beban penjualan khusus,', 'semua tarif sewa, tarif kelima lini pendukung, omzet penyewa, harga bahan perawatan, kontribusi fit-out, komisi agen, perolehan properti,')
a.g('permintaan satuan waktu (SKEN_VOL); tarif efektif kapasitas dan tarif layanan (SKEN_HARGA); harga air dan suku cadang (SKEN_BAHAN); biaya solar dan pool listrik', 'permintaan m²-bulan (SKEN_VOL); sewa efektif, selisih sewa, dan tarif pendukung (SKEN_HARGA); harga bahan perawatan (SKEN_BAHAN); energi langsung dan pool listrik')
a.g('tarif jam harian, dan upah TKBM (SKEN_UPAH)', 'tarif jam harian, dan upah juru parkir (SKEN_UPAH)')

# ---------------- F sampai N
f = Teks(baca(S + 'bagian_FN.md'))
f.k('K-40', ('Satuan waktu terjual per pelanggan (semua tipe)', 'm²-bulan disewa per kategori (kedua zona)'), ('OPS-43', 'OPS-56'))
p = f.para('K-41'); f.t = f.t.replace(p, '**K-41† Komisi lapis umum.** Pendapatan neto kategori (K-16) × persen komisi. Persennya sengaja kosong di OPS-56, jadi pos ini **nol**; komisi agen sewa dihitung dari nilai perjanjian di K-13. Mengisi keduanya membuat komisi terhitung dua kali.\nInput: L1.8.KOMISI_PCT (kosong).\n\n')
f.k('K-42', ('(dasar 12 juta per bulan)', '(dasar 120, 90, dan 140 juta)'))
f.k('K-43', ('Nominal per pelanggan per bulan', 'Nominal per kategori per bulan'), ('`pemilik barang kontrak`, 8 juta di Februari, misalnya biaya mengikuti tender', '`penyewa kantor`, 8 juta di Februari'))
f.k('K-44', ('+ komisi + promosi', '+ komisi lapis umum (nol) + promosi'), ('beban penjualan khusus engine (K-13)', 'komisi agen sewa ketiga kategori (K-13)'))
f.k('K-45', ('delapan pos diisi: sewa kantor 15 juta, listrik dan air 4 juta, jasa profesional 25 juta, ATK 2,5 juta, TI 8 juta, telepon dan internet 3 juta, perjalanan 6 juta, perizinan 5 juta',
             'tujuh pos diisi: listrik dan air 6 juta, jasa profesional 45 juta, ATK 4 juta, TI 20 juta, telepon dan internet 5 juta, perjalanan 6 juta, perizinan 10 juta (jumlah dasar 96 juta)'),
    ('(40 juta × 25% per bulan)', '(60 juta × 25% = 15 juta per bulan)'))
f.k('K-50', ('LANGSUNG (regu operasi), TIDAK_LANGSUNG (mekanik dan pengawas), STAF_PABRIK (staf operasi terminal)', 'LANGSUNG (petugas operasi gedung), TIDAK_LANGSUNG (teknisi dan pengawas), STAF_PABRIK (staf pengelola gedung)'), ('OPS-43', 'OPS-56'),
    ('14, 8, 6, 4, dan 8 orang', '14, 20, 10, 8, dan 12 orang'), ('Pekerja harian dan TKBM', 'Pekerja harian dan juru parkir'), ('kebutuhan operator', 'kebutuhan staf'))
p = f.para('K-52'); f.t = f.t.replace(p, '''**K-52† Upah harian dan upah juru parkir.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya.
- Upah harian = jam orang zona yang berbasis upah JAM (K-23a; di masukan hanya `zona ritel`) × tarif jam harian (25.000).
- Upah juru parkir = jumlah kendaraan **ketiga** kategori, termasuk kendaraan penyewa kantor (volume parkir, K-23) × 250 per kendaraan. Dihitung apa pun basis upah zonanya.
- Jumlahnya × indeks upah × (1 + skenario upah).

Zona kantor berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada zona berbasis BORONG, jadi tarif borongan per m²-bulan kosong. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 1.600 × 25.000 + 89.769,35 × 250 = 62.442.339.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG_Q (hanya parkir), L2.E5.TARIF_BORONG (kosong).

''')
f.k('K-55', ('upah harian, dan upah TKBM', 'upah harian, dan upah juru parkir'), ('batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM',
             'batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK dan UMUM di semua bulan dan untuk JUAL mulai Februari; batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM'))
f.k('K-56', ('upah harian dan TKBM bulan itu', 'upah harian dan upah juru parkir bulan itu'))
f.k('K-58', ('upah harian dan TKBM (hanya LANGSUNG)', 'upah harian dan upah juru parkir (hanya LANGSUNG)'), ('upah langsung per tipe', 'upah langsung per zona'))
f.k('K-60', ('sama dengan saldo pembuka neraca untuk aset itu.', 'sama dengan saldo pembuka neraca untuk aset itu. Register ini berisi sarana gedung, kendaraan, dan peralatan; tanah dan bangunan **tidak** ada di sini, melainkan di properti investasi (K-16b).'))
f.k('K-61', ('perlengkapan lapangan baru (tujuan PABRIK, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari.',
             'chiller baru (tujuan PABRIK, umur 120 bulan, tanpa nilai sisa) dibelanjakan Januari (1,5 miliar) dan Februari (2 miliar) dan siap pakai Maret. Perolehan properti investasi (K-16b) **tidak** lewat jalur ini.'))
f.k('K-62', ('(dermaga dan lapangan, alat bongkar muat utama, perlengkapan lapangan baru)', '(mekanikal elektrikal gedung, eskalator dan lift, chiller baru mulai Maret)'), ('overhead per tipe', 'overhead per zona'))
f.k('K-63', ('dengan hasil 150 juta.', 'dengan hasil 230 juta; nilai bukunya akhir Februari 232,5 juta, jadi **rugi** 2,5 juta.'))
f.k('K-64', ('alat angkat sewa', 'genset sewa'), ('12 juta per bulan untuk 24 bulan', '35 juta per bulan untuk 24 bulan'), ('Aset hak guna awal sama besar.', 'Aset hak guna awal sama besar (di masukan ini 750.953.739).'))
f.k('K-65', ('saldo pembuka 20 juta dibagi 12 bulan; pembayaran Januari 60 juta bermasa 12 bulan menambah 5 juta per bulan', 'saldo pembuka 60 juta dibagi 12 bulan = 5 juta per bulan; pembayaran Januari 180 juta bermasa 12 bulan menambah 15 juta per bulan'))
f.k('K-66', ('beban penjualan khusus engine', 'komisi agen sewa, kontribusi fit-out, perolehan properti'))
f.k('K-71', ('kas minimum (1 miliar)', 'kas minimum (5 miliar)'), ('plafon 2 miliar', 'plafon 10 miliar'), ('saldo pembuka 300 juta', 'saldo pembuka nol'),
    ('Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi.', 'Pada masukan ini kas selalu di atas kas minimum, jadi revolver tidak pernah ditarik dan bunganya nol.'))
f.k('K-80', ('**K-80† PPN keluaran.** Terutang pada bulan jasa diserahkan atau pembayaran di muka diterima. Dasar per pelanggan = (pendapatan neto pelanggan (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × porsi kena PPN pelanggan itu.',
             '**K-80† PPN keluaran.** Terutang pada bulan jasa ditagih atau sewa di muka diterima. Dasar per kategori = (pendapatan neto kategori (K-16) − sewa di muka yang diperhitungkan bulan itu (K-18) − selisih sewa garis lurus bulan itu (K-10b, bertanda) + sewa di muka yang diterima bulan itu (K-18)) × porsi kena PPN kategori itu.'),
    ('kedua pelanggan', 'ketiga kategori'), ('Di masukan ini porsi kena PPN 1 untuk keduanya.', 'Di masukan ini porsi kena PPN 1 untuk ketiganya. Selisih sewa yang negatif **menambah** dasar. Amortisasi insentif ikut mengurangi dasar karena sudah dikurangkan di K-16.'))
f.k('K-81', ('+ belanja modal (K-61).', '+ belanja modal (K-61) + perolehan properti investasi (K-16b).'), ('nilai pembelian air bersih dan suku cadang (K-26)', 'nilai pembelian bahan perawatan gedung (K-26)'),
    ('beban penjualan khusus engine (K-13)', 'komisi agen sewa (K-13)'), ('(0,9)', '(0,95)'), ('upah harian dan TKBM, BPJS, komisi, biaya dibayar', 'upah harian dan upah juru parkir, BPJS, kontribusi fit-out (K-16a), biaya dibayar'))
f.k('K-83', ('(5 juta per bulan)', '(10 juta per bulan)'))
f.k('K-84', ('(150 juta per bulan)', '(300 juta per bulan)'), ('(100 juta di Maret)', '(300 juta di Maret)'))
f.k('K-85', ('(8, 9,5, 9 juta; saldo pembuka 8 juta)', '(15, 16, 17 juta; saldo pembuka 14 juta)'), ('; nonkas.', '; nonkas. Jadi manfaat 1 juta setiap bulan.'))
f.k('K-86', ('Tidak ada penghasilan final di OPS-43 (nol).', 'Nol di OPS-56. Seluruh laba, termasuk dari sewa ruang, dikenai PPh badan tarif umum (K-83).'))
f.k('K-90', ('Saldo piutang per pelanggan = (pendapatan neto pelanggan bulan itu (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18))', 'Saldo piutang per kategori = (pendapatan neto kategori bulan itu (K-16) − sewa di muka yang diperhitungkan bulan itu (K-18) − selisih sewa garis lurus bulan itu (K-10b, bertanda))'),
    ('DSO 30 (`pemilik barang kontrak`) dan 14 (`pemilik barang spot`); faktor hari boleh di atas 1.', 'DSO 30 (anchor), 15 (lini), 20 (kantor); di Februari faktor hari anchor 30/28, di atas 1. Selisih sewa yang negatif **menambah** piutang. Sewa di muka yang **diterima** bulan itu tidak masuk piutang.'),
    ('cadangan kerugian per pelanggan', 'cadangan kerugian per kategori'), ('(1% dan 2,5%)', '(0,2%, 1%, 0,5%)'), ('(boleh negatif = pemulihan)', '(negatif = pemulihan, terjadi di Februari)'), ('CKPN_SALDO per pelanggan', 'CKPN_SALDO per kategori'))
f.k('K-92', ('pool 4 sampai 10 dan solar', 'pool 4 sampai 10, energi langsung, dan komisi agen sewa'), ('hari utang lain (25)', 'hari utang lain (30)'), ('Belanja modal tidak', 'Belanja modal, perolehan properti, dan kontribusi fit-out tidak'))
f.k('K-93', ('pembayaran di muka engine (K-18)', 'sewa diterima di muka di engine (K-18)'))
f.k('K-94', ('jumlah saldo Rp air bersih dan suku cadang (K-27)', 'saldo Rp bahan perawatan gedung (K-27)'), ('persediaan solar', 'persediaan energi'))
f.k('K-95', ('(aset kontrak, K-19a)', '(aset kontrak, K-19a, + insentif sewa ditangguhkan, K-16a, + aset sewa garis lurus, K-10b)'))
f.k('K-96', ('(pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19)', '(sewa diterima di muka, K-18, + uang jaminan penyewa, K-19)'))
f.k('K-100', ('laba pelepasan aset tetap (K-63) + uang jaminan pelanggan', 'laba (rugi) pelepasan aset tetap (K-63) + uang jaminan penyewa'))
f.k('K-101', ('penyusutan aset hak guna.', 'penyusutan aset hak guna. Properti investasi tidak disusutkan (K-16b). Amortisasi insentif sewa mengurangi pendapatan dan **tidak** ditambahkan kembali.'))
f.k('K-102', ('aset dalam penyelesaian + aset hak guna +', 'aset dalam penyelesaian + aset hak guna + properti investasi (K-16b) +'))
f.k('K-103', ('− laba pelepasan aset tetap (K-63)', '− laba pelepasan aset tetap (K-63; rugi berarti ditambahkan)'), ('(termasuk atas belanja modal), pembayaran di muka dan uang jaminan pelanggan,', '(termasuk atas belanja modal dan perolehan properti), sewa di muka, uang jaminan penyewa, kontribusi fit-out, selisih sewa garis lurus (nonkas, lewat kenaikan aset modal kerja),'),
    ('− belanja modal (tanpa PPN)', '− belanja modal − perolehan properti investasi (keduanya tanpa PPN)'))
f.k('K-104', ('(tanpa pembelian bahan dan belanja modal)', '(tanpa pembelian bahan, belanja modal, dan perolehan properti)'))
for x in re.findall(r'(?i)[^\n]{0,50}(?:solar|TKBM|terminal|dermaga|lapangan|suku cadang|air bersih|OPS-43|pemilik barang|kunjungan|kedua pelanggan|per pelanggan|satuan waktu|\btipe\b|operator)[^\n]{0,50}', a.t + f.t): print('periksa:', x)

# ---------------- O.2 dan P
src = baca(S + 'bagian_OP.md'); o2 = Teks(src[src.index('### O.2'):src.index('### O.3')]); P = Teks(src[src.index('## P. '):])
def r(akun, isi): o2.baris(f'| {akun} |', f'| {akun} | {isi} |')
r('PENJUALAN', 'pendapatan kotor sewa garis lurus, kedua zona dan ketiga kategori (K-10), **tanpa** pendapatan pendukung; **termasuk** selisih sewa garis lurus; kredit')
r('K5_PDPT_LAYANAN', 'pendapatan kelima lini pendukung (K-15); kredit')
r('POTONGAN, KLAIM', 'POTONGAN = potongan sewa (K-11) **+ amortisasi insentif sewa** (K-16a), debit; KLAIM nol')
r('ENERGI', 'listrik dan air **penyewa** kedua zona (K-28); listrik dan air area bersama **tidak** di sini')
r('IDLE', 'beban kapasitas menganggur (K-31); hanya Februari yang berisi')
r('JUAL_KHUSUS', 'komisi agen sewa ketiga kategori (K-13)')
r('UPAH_HARIAN', 'upah harian dan upah juru parkir (K-52)')
r('KOMISI, PROMOSI, LISTING', 'KOMISI nol (K-41); K-42; K-43')
o2.g('GA_SEWA_KANTOR, GA_UTIL_KANTOR', 'GA_UTIL_KANTOR'); o2.g('enam akun GA lain nol', 'tujuh akun GA lain nol')
o2.g('| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |', '| BUNGA_BANK, BUNGA_SEWA | bunga kredit investasi (K-70; revolver nol); bunga sewa (K-64) |')
r('LAIN_LAIN', 'input lain-lain **dan** uang jaminan penyewa yang dipotong (K-19); kredit')
r('LABA_JUAL_ASET', 'laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret')
r('PAJAK_KINI, PAJAK_TANGGUHAN', 'K-83, K-85 (manfaat = kredit)')
o2.baris('| akun neraca lain |', '| K5_ASET_SEWA_GL, K5_INSENTIF_TANGGUH, K5_PROP_INV | saldo aset sewa garis lurus (K-10b), saldo insentif sewa ditangguhkan (K-16a), saldo properti investasi (K-16b); debit |\n'
         '| UM_JUAL, K5_JAMINAN | − saldo sewa diterima di muka (K-18; uang muka lapis umum nol); − saldo uang jaminan penyewa (K-19) |\n'
         '| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |\n'
         '| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PERS_BAHAN (K-27), K5_ASET_KONTRAK (K-19a), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |\n'
         '| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_UTANG_PUNGUT | nol |')
# revisi 11: bahan lewat akun HPP, akun KAPITALISASI_BUNGA, hubungan kontrol TB
o2.g('bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai bahan yang dipakai tidak punya akun laba rugi; ia hanya mengurangi akun persediaan. Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100. Paket ini satu engine; tidak ada eliminasi.',
     'bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.\n\nHubungan yang berlaku di TB setiap akhir bulan:\n- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);\n- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.')
r('HPP', 'nilai pemakaian bahan perawatan gedung kedua zona pada harga rata-rata (K-24, K-27); debit. Sama dengan pembelian bahan (K-26) dikurangi kenaikan saldo persediaan bahan. **Tidak** memuat upah, energi, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun ENERGI, K5_OPS_*, SDM, dan penyusutan')
o2.baris('| PPN_MASUK, PPH25 |', '| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |' + '\n' + next(x for x in o2.t.split('\n') if x.startswith('| PPN_MASUK, PPH25 |')))
def b(awal, baru): P.baris(awal, baru)
b('| tipe `t` |', '| zona `t` | E5 | `zona ritel`, `zona kantor`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | "tipe" di engine; K-20 sampai K-34 |')
b('| pelanggan `c` |', '| kategori penyewa `c` | E5 | `penyewa anchor`, `penyewa lini`, `penyewa kantor` | "kanal" di lapis umum; K-10 sampai K-21, K-43, K-80, K-90 |')
b('| lini layanan `q` |', '| lini pendukung `q` | E5 | `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi` | K-15, K-23 |')
b('| bahan `m` |', '| bahan `m` | E5 | `bahan perawatan gedung` | K-24 sampai K-27 |')
b('| energi `j` |', '| energi `j` | E5 | `listrik`, `air` | K-28 |')
b('| aset `a` |', '| aset `a` | L1 | `mekanikal elektrikal gedung`, `eskalator dan lift`, `chiller baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |')
b('| sewa `l` |', '| sewa `l` | L1 | `genset sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 (sebagai **penyewa**, bukan pemberi sewa) |')
P.t = P.t.replace('OPS43', 'OPS56').replace('OPS-43', 'OPS-56')
b('- Nama ketiga tipe', '- Nama kedua zona, kelima lini pendukung, `bahan perawatan gedung`, `listrik`, dan `air` dirujuk langsung oleh lapis khusus (K-15, K-23, K-24, K-28), jadi harus persis. Nama kategori penyewa tidak dirujuk.')
b('- Dimensi perjanjian', '- Tidak semua pasangan zona × kategori hidup: hanya ritel × anchor, ritel × lini, dan kantor × kantor. Pasangan lain tidak punya isian luas dan tarif, jadi semua angkanya nol.\n- Dimensi perjanjian konsesi dan judul konten tidak diberi anggota (K-17).')
i = P.t.index('**(b) Pembagi.**')
P.t = P.t[:i] + '''**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): hari jual (K-20), jumlah permintaan dan kapasitas per zona (K-21), jumlah m²-bulan disewa zona ritel (area promosi, K-23), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah disewa kedua zona (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali tarif lama pada pasangan zona × kategori yang tidak hidup (hanya memo reversi sewa, O.3).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): masa sewa penyewa per kategori (K-10a), okupansi normal (K-31), jumlah jam orang kedua zona (K-33), hari kalender, umur aset, dan masa sewa genset (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa insentif (= masa sewa) dan bulan sewa dibayar di muka wajib diisi pada bulan ada pembayaran atau penerimaan (K-16a, K-18); ketiga kategori terisi.
'''
for x in re.findall(r'(?i)[^\n]{0,50}(?:solar|TKBM|dermaga|lapangan|suku cadang|OPS-?43|pemilik barang|pelanggan|satuan waktu|\btipe\b)[^\n]{0,50}', o2.t + P.t): print('periksa OP:', x)
tulis = lambda n, t: open(D + n, 'w', encoding='utf-8').write(t.rstrip() + '\n\n')
tulis('bagian_A.md', a.t); tulis('bagian_FN.md', f.t); tulis('bagian_OP.md', baca(D + 'bagian_O1.md').rstrip() + '\n\n' + o2.t + baca(D + 'bagian_O3.md').rstrip() + '\n\n' + P.t)
open(T + 'OPS-56/KEBIJAKAN.md', 'w', encoding='utf-8').write(''.join(baca(D + f'bagian_{x}.md').rstrip() + '\n\n' for x in ('A', 'BE', 'FN', 'OP')).rstrip() + '\n')
