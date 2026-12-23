"""Menyusun bagian_FN.md: paragraf lapis umum diambil dari OPS-43 (registry L1, L2-IF, dan L2-E5 identik) lalu disesuaikan.
Tiap penggantian harus kena tepat sekali."""
import re
T = '/home/claude/backtest/'
src = open(T + 'OPS-58/tertutup/beku_OPS-43_bagian_FN.md', encoding='utf-8').read().replace('OPS-43', 'OPS-58')


def para(k):
    m = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d+[a-z]?†? |^---$|\Z)', src)
    assert m, k; return m.group(0)


def ganti(k, *ps):
    global src
    p = q = para(k)
    for a, b in ps:
        assert q.count(a) == 1, (k, a, q.count(a)); q = q.replace(a, b)
    src = src.replace(p, q)


def ulang(k, baru):
    """Menulis ulang isi paragraf, baris Input dan Saldo awal dipertahankan."""
    global src
    p = para(k); ekor = [x for x in p.split('\n') if x.startswith(('Input', 'Saldo awal'))]
    src = src.replace(p, baru + '\n' + '\n'.join(ekor) + '\n\n')


ulang('K-40', '**K-40† Pengiriman lapis umum.** Hari rig terjual per kode tagih × ongkos kirim per unit. Ongkosnya kosong, jadi pos ini **nol**.')
ulang('K-41', '**K-41† Komisi.** Pendapatan neto kode tagih (K-16) × persen komisi. Persennya kosong untuk ketiga kode tagih, jadi komisi **nol**.')
src = src.replace('Input: L1.8.KOMISI_PCT.', 'Input: L1.8.KOMISI_PCT (kosong).')
ganti('K-42', ('dasar 12 juta per bulan', 'dasar 40 juta per bulan'))
ganti('K-43', ('per pelanggan per bulan', 'per kode tagih per bulan'), ('hanya `pemilik barang kontrak`, 8 juta di Februari, misalnya biaya mengikuti tender', 'hanya `tarif operasi`, 180 juta di Februari, misalnya biaya mengikuti tender'))
ganti('K-44', ('+ komisi + promosi', '+ komisi (nol) + promosi'))
ganti('K-45', ('sewa kantor 15 juta, listrik dan air 4 juta, jasa profesional 25 juta, ATK 2,5 juta, TI 8 juta, telepon dan internet 3 juta, perjalanan 6 juta, perizinan 5 juta.',
               'sewa kantor 60 juta, listrik dan air 12 juta, jasa profesional 90 juta, ATK 8 juta, TI 35 juta, telepon dan internet 15 juta, perjalanan 40 juta, perizinan 25 juta (jumlah dasar 285 juta).'),
      ('(40 juta × 25% per bulan)', '(200 juta × 25% = 50 juta per bulan)'))
ganti('K-50', ('LANGSUNG (regu operasi)', 'LANGSUNG (crew rig)'), ('TIDAK_LANGSUNG (mekanik dan pengawas)', 'TIDAK_LANGSUNG (pendukung lapangan)'), ('staf operasi terminal', 'staf operasi rig'),
      ('14, 8, 6, 4, dan 8 orang', '190, 40, 25, 6, dan 22 orang'), ('Pekerja harian dan TKBM tidak dihitung per orang; biayanya mengikuti K-52.', 'Pekerja harian (20 orang) tidak termasuk di sini dan tidak menimbulkan biaya (K-52).'),
      ('kebutuhan operator', 'kebutuhan crew'))
ulang('K-52', '''**K-52† Upah harian.** Upah harian = jam orang kelas rig yang berbasis upah JAM × tarif jam harian × indeks upah × (1 + skenario upah), hanya untuk kelompok LANGSUNG. Di masukan ini **kedua** kelas rig berbasis `BULANAN`, jadi upah harian **nol** di semua bulan, walaupun tarif jam harian (30.000) dan jumlah pekerja harian (20) terisi. Seluruh crew dibayar lewat gaji bulanan (K-51). Tidak ada tarif borongan per hari rig maupun per layanan, dan engine ini tidak punya biaya shift tambahan (K-22a).''')
i = src.index('Input: L2.E5.BASIS_UPAH (juga'); j = src.index('\n', i)
src = src[:i] + 'Input: L3.OPS58.BASIS_UPAH_CREW (atribut di `anggota.csv`; mengisi L2.E5.BASIS_UPAH, jangan mengisi L2.E5.BASIS_UPAH), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).' + src[j:]
ganti('K-55', ('lembur, upah harian, dan upah TKBM', 'lembur dan upah harian'),
      ('Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM.',
       'Batas dibandingkan dengan dasar upah **sesudah** indeks upah. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM di semua bulan, dan untuk LANGSUNG mulai Februari (12 juta × 1,04; di Januari tepat sama dengan batas). Batas JP (10 juta) mengikat untuk semua kelompok kecuali TIDAK_LANGSUNG.'))
ganti('K-56', ('(gaji bulanan + upah harian dan TKBM bulan itu, hanya LANGSUNG)', '(gaji bulanan termasuk lembur + upah harian, yang nol)'))
ganti('K-58', ('upah harian dan TKBM (hanya LANGSUNG)', 'upah harian (nol)'), ('upah langsung per tipe', 'upah langsung per kelas rig'))
ganti('K-61', ('perlengkapan lapangan baru (tujuan PABRIK, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari.',
               'perawatan besar rig darat yang dikapitalisasi (tujuan PABRIK, umur 48 bulan, tanpa nilai sisa) dibelanjakan Januari (3 miliar) dan Februari (5 miliar) dan siap pakai Maret. Selama Januari dan Februari ia aset dalam penyelesaian (3 dan 8 miliar), masuk aset, dan tidak disusutkan.'))
ganti('K-62', ('(dermaga dan lapangan, alat bongkar muat utama, perlengkapan lapangan baru)', '(rig darat dan peralatan, rig lepas pantai dan peralatan, perawatan besar rig darat mulai Maret)'), ('overhead per tipe', 'overhead per kelas rig'),
      ('dihitung dari bulan perolehan.', 'dihitung dari bulan perolehan. Rig yang sedang tidak bisa dijual tetap disusutkan.'))
ganti('K-63', ('dengan hasil 150 juta.', 'dengan hasil 320 juta; nilai bukunya akhir Februari 291,25 juta, jadi **laba** 28,75 juta.'))
ganti('K-64', ('alat angkat sewa', 'kamp lapangan sewa'), ('12 juta per bulan', '90 juta per bulan'), ('Aset hak guna awal sama besar.', 'Aset hak guna awal sama besar (di masukan ini 1.931.023.901,72).'))
ganti('K-65', ('saldo pembuka 20 juta dibagi 12 bulan; pembayaran Januari 60 juta bermasa 12 bulan menambah 5 juta per bulan.',
               'saldo pembuka 300 juta dibagi 12 bulan = 25 juta per bulan; pembayaran Januari 600 juta bermasa 12 bulan menambah 50 juta per bulan. Asuransi rig (pool 10, K-29) **tidak** diambil dari sini; ia pos biaya tersendiri.'))
ganti('K-71', ('kas minimum (1 miliar)', 'kas minimum (8 miliar)'), ('plafon 2 miliar', 'plafon 15 miliar'), ('saldo pembuka 300 juta', 'saldo pembuka 2 miliar'),
      ('Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi.', 'Pada masukan ini revolver ditarik di Januari (sekitar 2,01 miliar, saldo menjadi 4,01 miliar), lunas seluruhnya di Februari, dan ditarik lagi di Maret (sekitar 11,58 miliar). Kas akhir Januari dan Maret tepat 8 miliar; Februari di atasnya. Penarikan Maret belum berbunga di Maret.'))
ganti('K-80', ('jasa diserahkan atau pembayaran di muka diterima', 'jasa diserahkan atau tagihan mobilisasi diterima di muka'), ('Dasar per pelanggan = (pendapatan neto pelanggan (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × porsi kena PPN pelanggan itu.',
      'Dasar per kode tagih = (pendapatan neto kode tagih (K-16; tarif harian **dan** layanan) − mobilisasi di muka yang diperhitungkan bulan itu + mobilisasi yang diterima di muka bulan itu (K-18)) × porsi kena PPN kode tagih itu.'),
      ('jumlah dasar kedua pelanggan', 'jumlah dasar ketiga kode tagih'), ('porsi kena PPN 1 untuk keduanya. Uang jaminan, termasuk yang dipotong, hasil pelepasan aset, dan pendapatan lain tidak masuk dasar.',
       'porsi kena PPN 1 untuk ketiganya. Hasil pelepasan aset dan pendapatan lain tidak masuk dasar.'))
ganti('K-81', ('nilai pembelian air bersih dan suku cadang (K-26)', 'nilai pembelian kelima bahan (K-26), termasuk mata bor (dalam rupiah) dan jasa sub-kontrak'), ('gaji, upah harian dan TKBM, BPJS, komisi,', 'gaji, BPJS,'),
      ('+ biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-13).', '+ biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + beban penjualan khusus engine (K-13).'))
ganti('K-82', ('Setoran bulan itu =', 'Saldo pembuka 1,8 miliar disetor di Januari. Setoran bulan itu ='))
ganti('K-83', ('(5 juta per bulan)', '(40 juta per bulan)'), ('(di Januari: seluruh PPh tahun berjalan Januari)', '(di Januari: seluruh PPh tahun berjalan Januari). Selisih itu boleh **negatif**: di Februari ada rugi sebelum pajak, PPh tahun berjalan turun, dan beban pajak kini Februari menjadi manfaat (sekitar −173,7 juta)'))
ganti('K-84', ('(150 juta per bulan)', '(450 juta per bulan)'), ('(100 juta di Maret)', '(900 juta di Maret)'), ('kini − PPh 25', 'kini (Februari negatif) − PPh 25'))
ganti('K-85', ('(8, 9,5, 9 juta; saldo pembuka 8 juta)', '(450, 470, 460 juta; saldo pembuka 450 juta)'), ('; nonkas. Saldo', '; nonkas. Jadi nol di Januari, manfaat 20 juta di Februari, dan beban 10 juta di Maret. Saldo'))
ganti('K-90', ('Saldo piutang per pelanggan = (pendapatan neto pelanggan bulan itu (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18))', 'Saldo piutang per kode tagih = (pendapatan neto kode tagih bulan itu (K-16) − mobilisasi di muka yang diperhitungkan bulan itu (K-18))'),
      ('DSO 30 (`pemilik barang kontrak`) dan 14 (`pemilik barang spot`); faktor hari boleh di atas 1.', 'DSO 60 (operasi), 75 (siaga), dan 45 hari (pindah), jadi faktor harinya di atas 1 di semua bulan; pendapatan **bulan itu saja** yang dikalikan, bukan pendapatan bulan sebelumnya.'),
      ('Aset kontrak (K-19a) tidak dikurangkan.', 'Aset kontrak (K-19a) tidak dikurangkan, dan yang dikurangkan adalah mobilisasi yang **diperhitungkan**, bukan yang diterima.'), ('kerugian per pelanggan', 'kerugian per kode tagih'), ('(1% dan 2,5%)', '(1%, 2%, 1%)'), ('(boleh negatif = pemulihan)', '(negatif = pemulihan, terjadi di Februari)'))
src = src.replace('Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per pelanggan.', 'Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kode tagih.')
ganti('K-91', ('hari utang bahan (30)', 'hari utang bahan (45)'), ('pembelian bahan bulan itu (K-81)', 'pembelian kelima bahan bulan itu, termasuk jasa sub-kontrak (K-81),'))
ganti('K-92', ('pool 4 sampai 10 dan solar', 'pool 4 sampai 10'), ('hari utang lain (25)', 'hari utang lain (30)'))
ganti('K-93', ('pembayaran di muka engine (K-18)', 'mobilisasi diterima di muka di engine (K-18)'))
ganti('K-94', ('saldo Rp air bersih dan suku cadang (K-27). Tidak ada barang dalam proses, barang jadi, persediaan solar, dan cadangan penurunan nilai.',
               'saldo Rp kelima bahan (K-27): BBM, lumpur dan bahan kimia, mata bor, suku cadang, dan jasa sub-kontrak (selalu nol karena hari stoknya nol). Tidak ada barang dalam proses, barang jadi, dan cadangan penurunan nilai.'))
ganti('K-96', ('(pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19)', '(mobilisasi diterima di muka, K-18; uang jaminan nol, K-19)'))
ganti('K-100', (' + uang jaminan pelanggan yang dipotong (K-19) + input lain-lain', ' + input lain-lain'), ('Pendapatan bunga dan lain-lain diterima', 'Sengketa, potongan henti, dan layanan ditolak sudah mengurangi pendapatan (K-11, K-12, K-15), jadi tidak muncul lagi di sini. Pendapatan bunga dan lain-lain diterima'))
ganti('K-103', ('pembayaran di muka dan uang jaminan pelanggan, dan pembayaran biaya', 'mobilisasi diterima di muka, dan pembayaran biaya'), ('(dividen 2,5 miliar di Maret)', '(dividen 4 miliar di Maret; angsuran 2,5 miliar per bulan)'))
for s in re.findall(r'(?i)[^\n]{0,40}(?:pelanggan|terminal|dermaga|lapangan penumpukan|tkbm|solar|\bton\b|jaminan|kunjungan|air bersih|per tipe|alat bongkar|tambat|OPS-43)[^\n]{0,40}', src): print('periksa:', s)
open(T + 'OPS-58/tertutup/bagian_FN.md', 'w', encoding='utf-8').write(src.rstrip() + '\n\n')
