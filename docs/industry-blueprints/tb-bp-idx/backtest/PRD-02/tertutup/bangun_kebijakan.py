"""Membangun KEBIJAKAN.md PRD-02 dari kerangka penyiap (tertutup/KEBIJAKAN-kerangka-asli.md), bagian_BE.md, dan bagian_OP.md.
Tiap penggantian lapis umum harus kena tepat satu kali. Pakai: python3 -I bangun_kebijakan.py"""
D = '/home/claude/backtest/PRD-02/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
GANTI = []


def g(lama, baru):
    GANTI.append((lama, baru))


def paragraf(awal):
    """Paragraf kerangka (sampai baris kosong) yang diawali teks `awal`."""
    i = t.index(awal); j = t.index('\n\n', i)
    return t[i:j]


g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-02\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-02 (pengolahan makanan beku berbasis rendemen)\n')
g('Paket: lapis 1 umum, engine E3, lapis khusus PRD-02.',
  'Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-02.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E3 dan PRD-02.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; nomor bertanda † disesuaikan dengan rumus lapis umum dan antarmuka engine paket ini. Bagian B sampai E khusus engine E3 dan PRD-02; bagian O memuat pos memo dan bagian P anggota dimensi.')

g(paragraf('[SESUAIKAN] **K-01'),
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg barang jadi**: volume jual, produksi, stok, harga jual, ongkos kirim, dan tarif borongan semuanya per kg. Pak (berat per pak dalam gram) hanya dipakai untuk mengubah resep kemasan per pak menjadi per kg (K-24) dan untuk pos memo per pak (bagian O). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).\n[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).\n[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar dan tarif pool (K-29, K-29a), dan harga energi proses (K-28).\n- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).\n- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan (termasuk harga protein), harga jual produk ikutan, ongkos kirim per kg, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('**K-07 Indeks inflasi', '**K-07† Indeks inflasi')
g(paragraf('[SESUAIKAN] **K-08'),
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar dan harga jual produk ikutan (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).\nInput: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read())

g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu.',
  '**K-40† Pengiriman.** Volume jual (kg dikirim, sebelum retur, jumlah semua produk) per kanal × ongkos kirim per kg kanal itu.')
g(paragraf('[SESUAIKAN] **K-44'),
  '**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine, yaitu beban olah dan jual produk ikutan (K-15) ditambah beban penjualan khusus per kanal (kosong, K-13). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain.')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('[SESUAIKAN] **K-50 Kelompok', '**K-50 Kelompok')
g(paragraf('[SESUAIKAN] **K-52'),
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM × tarif jam harian + kg keluar tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan (K-22a)**. Jam orang tahap = jumlah atas produk dari kg masuk tahap × jam orang per kg masuk (K-22). Kg keluar tahap pengemasan = volume produksi. Tahap berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Tarif borongan per produk (kosong) bila diisi menggantikan tarif tahap untuk produk itu.\nInput: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (termasuk biaya shift tambahan, hanya LANGSUNG) + THR')
g('- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '- TIDAK_LANGSUNG ke pool 1 (K-29);\n- STAF_PABRIK ke pool 2;')

g(paragraf('**K-65 Biaya dibayar di muka.**'),
  '**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Saldo pembuka biaya dibayar di muka diamortisasi sama rata mulai Januari: cicilan bulanan = saldo pembuka ÷ sisa masa saldo pembuka (bila kosong, masa manfaat), dan tidak melebihi sisa saldo pembuka yang belum diamortisasi. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses)',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan K-29a, + energi proses)')

g(paragraf('[SESUAIKAN] **K-80'),
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.\nInput: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10, termasuk bagian bertarif pool 4–6, K-29a) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (beban olah dan jual produk ikutan, K-15).')
g(paragraf('**K-82 Setoran dan saldo PPN.**'),
  '**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g(paragraf('**K-84 Pembayaran PPh dan utang PPh.**'),
  '**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.\nInput: L1.13.PPH25, L1.13.BAYAR_PPH29.')
g(paragraf('**K-85 Pajak tangguhan.**'),
  '**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di paket ini saldo kosong (nol) di semua bulan.\nInput: L1.13.PAJAK_TANGGUHAN_SALDO.')

g(paragraf('[SESUAIKAN] **K-90'),
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (semua produk) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.\nInput: L1.14.DSO, L1.14.CKPN_PCT.')
g(paragraf('**K-94 Persediaan di neraca.**'),
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan (semua bahan) + barang dalam proses + barang jadi (semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol). Persediaan pita dan cukai melekat nol (K-17).')
g(paragraf('**K-95 Aset modal kerja.**'),
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-02; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak dan hak ambil-atau-bayar bahan, nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (saldo PPh final bila negatif; nol, K-86). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g(paragraf('**K-96 Liabilitas modal kerja.**'),
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (saldo PPh final bila positif; nol) + provisi + liabilitas operasi lain engine (provisi engine, liabilitas kontrak, utang royalti, utang cukai dan pajak rokok, jaminan kemasan; semuanya nol, K-17). Saldo PPN atau PPh badan yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap yang dikelola engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + investasi, kas dibatasi, dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka)')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru in GANTI:
    n = t.count(lama)
    assert n == 1, (n, lama[:80])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t if t.endswith('\n') else t + '\n')
print('KEBIJAKAN.md ditulis:', t.count('\n') + 1, 'baris;', len(GANTI), 'penggantian')
