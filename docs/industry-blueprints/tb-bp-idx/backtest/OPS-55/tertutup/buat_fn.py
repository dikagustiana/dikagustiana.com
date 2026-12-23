"""Menyusun bagian_FN.md: paragraf lapis umum diambil dari OPS-48 (registry L1, L2-IF, dan L2-E5 identik) lalu disesuaikan.
Tiap penggantian harus kena tepat sekali."""
import re
T = '/home/claude/backtest/'
src = open(T + 'OPS-55/tertutup/sumber_OPS48_bagian_FN.md', encoding='utf-8').read()


def para(k):
    m = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d+[a-z]?†? |^---$|\Z)', src)
    assert m, k; return m.group(0)


def ganti(k, *ps):
    global src
    p = q = para(k)
    for a, b in ps:
        assert q.count(a) == 1, (k, a, q.count(a)); q = q.replace(a, b)
    src = src.replace(p, q)


ganti('K-40', ('Malam dan sesi terjual per kanal', 'Pengunjung dan slot terjual per kanal'), ('OPS-48', 'OPS-55'))
ganti('K-41', ('`kanal OTA`, 15%', '`kanal agen`, 10%'), ('kamar **dan** layanan (restoran, minibar dan laundry) tamu OTA, sesudah potongan,', 'tiket, sewa venue, **dan** belanja pengunjung rombongan agen, sesudah potongan dan kompensasi,'))
ganti('K-42', ('(dasar 40 juta per bulan)', '(dasar 150, 70, dan 110 juta)'))
ganti('K-43', ('`kanal OTA`, 15 juta di Februari', '`kanal online`, 12 juta di Maret'))
ganti('K-45', ('listrik dan air 6 juta, jasa profesional 30 juta, ATK 4 juta, TI 15 juta, telepon dan internet 5 juta, perjalanan 5 juta, perizinan 6 juta (jumlah dasar 71 juta)',
               'listrik dan air 5 juta, jasa profesional 25 juta, ATK 3 juta, TI 18 juta, telepon dan internet 4 juta, perjalanan 4 juta, perizinan 8 juta (jumlah dasar 67 juta)'),
      ('60 juta × 25% = 15 juta', '50 juta × 25% = 12,5 juta'))
ganti('K-50', ('LANGSUNG (housekeeping)', 'LANGSUNG (petugas loket, gerbang, wahana, dan outlet)'), ('staf operasi hotel', 'staf operasi taman'), ('OPS-48', 'OPS-55'),
      ('18, 20, 6, 5, dan 8 orang', '60, 35, 8, 6, dan 9 orang'), ('Pekerja harian tidak dihitung', 'Pekerja harian lepas tidak dihitung'), ('kebutuhan operator', 'kebutuhan staf'))
ganti('K-52', ('`kamar hotel`', '`kuota pengunjung`'), ('(25.000)', '(22.000)'), ('Ruang pertemuan berbasis', 'Slot venue berbasis'),
      ('Tidak ada tipe berbasis BORONG', 'Jumlah pekerja harian lepas (K-23a) **tidak** dipakai. Tidak ada tipe berbasis BORONG'),
      ('2.850 × 8 ÷ 14 × 25.000 = 40.714.286', '37.200 × 0,25 × 22.000 = 204.600.000'))
ganti('K-61', ('renovasi kamar (tujuan PABRIK, umur 96 bulan', 'wahana baru (tujuan PABRIK, umur 120 bulan'), ('Januari (900 juta) dan Februari (600 juta)', 'Januari (700 juta) dan Februari (1,1 miliar)'),
      ('1,5 miliar tetap', '1,8 miliar tetap'))
ganti('K-62', ('(bangunan hotel, mesin dan instalasi gedung, renovasi kamar mulai Maret)', '(bangunan dan kolam, wahana dan mesin, wahana baru mulai Maret)'))
ganti('K-63', ('dengan hasil 230 juta; nilai bukunya akhir Februari 232,5 juta, jadi **rugi** 2,5 juta.', 'dengan hasil 200 juta; nilai bukunya akhir Februari sekitar 198,54 juta, jadi **laba** sekitar 1,46 juta.'))
ganti('K-64', ('kendaraan antar jemput sewa', 'kereta wisata sewa'), ('18 juta per bulan', '15 juta per bulan'), ('386.204.780', '321.837.317'))
ganti('K-65', ('saldo pembuka 30 juta dibagi 12 bulan = 2,5 juta per bulan; pembayaran Januari 180 juta bermasa 12 bulan menambah 15 juta per bulan.',
               'saldo pembuka 20 juta dibagi 12 bulan = 1.666.666,67 per bulan; pembayaran Januari 120 juta bermasa 12 bulan menambah 10 juta per bulan.'))
ganti('K-71', ('kas minimum (1,5 miliar)', 'kas minimum (1 miliar)'), ('plafon 3 miliar', 'plafon 2,5 miliar'), ('saldo pembuka 500 juta', 'saldo pembuka 400 juta'),
      ('Pada masukan ini revolver lunas di Januari, tidak bergerak di Februari, dan **ditarik lagi** di Maret (sekitar 1,02 miliar, karena dividen), sehingga kas akhir Maret tepat 1,5 miliar. Penarikan Maret belum berbunga di Maret.',
       'Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi; kas tetap di atas kas minimum walaupun ada dividen di Maret.'))
ganti('K-80', ('jasa hotel dikenai pungutan daerah', 'jasa hiburan dikenai pungutan daerah'))
ganti('K-83', ('(8 juta per bulan)', '(6 juta per bulan)'))
ganti('K-84', ('(180 juta per bulan)', '(250 juta per bulan)'), ('(150 juta di Maret)', '(120 juta di Maret)'))
ganti('K-85', ('(12, 13, 12,5 juta; saldo pembuka 11 juta)', '(9, 9,5, 10 juta; saldo pembuka 8,5 juta)'), ('Jadi manfaat 1 juta di Januari dan Februari, beban 0,5 juta di Maret.', 'Jadi manfaat 0,5 juta setiap bulan.'))
ganti('K-86', ('OPS-48', 'OPS-55'))
ganti('K-90', ('DSO 2 (langsung), 30 (OTA), 45 (korporat); faktor hari boleh di atas 1.', 'DSO 0 (loket; piutangnya selalu nol), 3 (online), 30 (agen); di Februari faktor hari agen 30/28, di atas 1.'),
      ('komisi dan deposit jaminan tidak dikurangkan', 'komisi dan tiket hangus tidak dikurangkan atau ditambahkan'), ('(0,5%, 1%, 2%)', '(loket kosong, online 0,2%, agen 1,5%)'))
ganti('K-93', ('uang muka tamu di engine', 'uang muka tiket dan venue di engine'))
ganti('K-94', ('amenities dan linen, bahan makanan dan minuman, dan suku cadang', 'bahan makanan minuman, stok merchandise, dan bahan kimia kolam'))
ganti('K-96', ('(uang muka tamu, K-18, + deposit jaminan, K-19, + utang pungutan, K-19b)', '(uang muka tiket dan venue, K-18, + deposit, K-19, nol, + utang pungutan, K-19b)'))
ganti('K-100', ('no-show ditagih dari deposit, ketiga kanal (K-19)', 'tiket hangus ketiga kanal (K-19)'))
ganti('K-103', ('uang muka tamu, no-show ditagih,', 'uang muka tiket dan venue, tiket hangus,'), ('(dividen 2 miliar di Maret)', '(dividen 3 miliar di Maret)'),
      ('; rugi berarti ditambahkan)', ')'))
for s in re.findall(r'(?i)[^\n]{0,40}(?:kamar|\bmalam|\bsesi|OTA\b|korporat|tamu\b|hotel|amenities|suku cadang|\bgas\b|no-show|jaminan|OPS-48|ruang|banquet|restoran|minibar)[^\n]{0,40}', src): print('periksa:', s)
open(T + 'OPS-55/tertutup/bagian_FN.md', 'w', encoding='utf-8').write(src.rstrip() + '\n\n')
