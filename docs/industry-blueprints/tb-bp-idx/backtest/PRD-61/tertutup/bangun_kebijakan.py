"""Menyusun KEBIJAKAN.md PRD-61 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/PRD-61/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-61\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-61 (pabrik perakitan kendaraan bermotor: unit rakitan dan suku cadang purna jual)\n')
g('Paket: lapis 1 umum, engine E2, lapis khusus PRD-61.',
  'Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan pusat kerja: rute produk, reject per pusat kerja, rework, shift tambahan, pool overhead dengan tarif kegiatan, penghapusan barang jadi, insentif dan retur terutang, hak pengembalian, PPnBM, garansi, cadangan usang, harga bahan dalam USD), lapis khusus PRD-61 (unit diserahkan per kanal, harga daftar, insentif dealer, kit terurai impor dengan bea masuk, garansi dan recall, memo peta pos dan efek kurs).')
g('Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E2 dan PRD-61.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-24; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-61. "Unit" berarti satu kendaraan rakitan atau satu suku cadang; "stasiun" sama dengan pusat kerja; "jam" berarti jam mesin atau jam orang menurut konteks.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah unit (satu kendaraan rakitan atau satu suku cadang); bahan memakai satuannya sendiri (set komponen lokal, kit, unit suku cadang beli jadi, liter cat). Unit produk, unit bahan, dan jam boleh pecahan.')
g('Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  'Harga jual, harga bahan, nilai pabean kit, dan tarif jasa adalah harga **tanpa PPN**; harga jual juga tanpa PPnBM.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga jual per unit (K-10a), harga bahan lokal dan nilai pabean kit dalam USD (K-26), provisi garansi dan recall per unit (K-16b), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar (SKEN_HARGA); harga bahan, termasuk kit sesudah dikonversi dengan kurs (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (di paket ini hanya kit terurai impor, termasuk bea masuk) dikonversi dengan kurs bulan itu: 16.200 (Januari), 16.350 (Februari), 16.300 (Maret); lihat K-26. Tidak ada utang atau kas valas, jadi tidak ada laba (rugi) selisih kurs di laporan; selisih antara kurs bulan itu dan kurs pencatatan kit hanya memo (O.1).')
g('[SESUAIKAN] Input: L1.1.KURS, L2.E2.HARGA_USD,', 'Input: L1.1.KURS, L2.E2.HARGA_USD,')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu.',
  '**K-40† Pengiriman.** Volume jual (unit dikirim, semua produk, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di paket ini ongkos kirim hanya diisi untuk penjualan armada (1,2 juta per unit), dan kanal itu hanya berisi unit rakitan; kanal dealer resmi tanpa ongkos kirim.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90, boleh negatif bila cadangan turun) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Insentif dealer bukan beban penjualan (mengurangi pendapatan, K-11); garansi bukan beban penjualan (beban pokok, K-16b).')
# G
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok', '**K-50 Kelompok')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\n[SESUAIKAN] Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38); angka engine "upah harian dan borongan" sendiri (pos rinci, K-33 bagian 1) tanpa biaya shift. Jam orang dijumlah atas semua produk (K-22). Di paket ini hanya stasiun cat yang berbasis JAM; tidak ada stasiun BORONG. Stasiun berbasis BULANAN atau berbasis kosong tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.\nInput: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (kedua tarif borongan kosong, lihat K-33).')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program).',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program).')
# I
g('**K-63 Pelepasan aset tetap.**', '**K-63† Pelepasan aset tetap.** Tidak ada pelepasan di paket ini (bulan lepas dan hasil jual kosong), jadi laba pelepasan nol. Bila diisi:')
# J
g('**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.',
  '**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai, dan sebelum bulan mulai tidak ada pembayaran.')
g('- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.',
  '- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang suku cadang bertujuan PABRIK dan mulai Februari, jadi penyusutannya masuk pool 3 (K-29) mulai Februari.')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah insentif, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (nol, K-15). PPN keluaran = dasar × tarif PPN. Kedua kanal berporsi 1. PPnBM (K-16a) tidak masuk dasar PPN.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, semua bahan; untuk kit termasuk bea masuk di harganya) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). Pemakaian provisi garansi tidak masuk dasar ini.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96). PPnBM disetor terpisah menurut K-16a dan tidak masuk saldo ini.')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka).',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.**', '**K-90† Piutang usaha dan cadangan kerugian.**')
g('Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  'Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN; PPnBM yang ditagih bersama faktur dicatat terpisah sebagai piutang PPnBM (K-16a), dan tagihan bruto atas insentif dan retur terutang juga terpisah (K-13a); keduanya tidak dicadangkan.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan, termasuk kit impor dengan bea masuknya)')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35), semua bahan dan produk, dikurangi cadangan usang bahan (K-27a) dan cadangan usang barang jadi (K-35a). Cadangan penurunan nilai ke nilai bersih terealisasi nol (K-17).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-61; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-61; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha (K-90) − cadangan kerugian piutang + persediaan (K-94, neto cadangan usang) + aset operasi lain engine (K-38: tagihan bruto atas insentif dan retur terutang K-13a + aset hak pengembalian K-13b + piutang PPnBM K-16a) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67) + liabilitas operasi lain engine (K-38: provisi garansi dan recall K-16b + liabilitas insentif terutang + liabilitas retur terutang K-13a + utang PPnBM K-16a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-102 Neraca.**', '**K-102† Neraca.**')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan neto cadangan usang, piutang neto, aset operasi lain engine, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda, provisi garansi, liabilitas insentif dan retur, dan utang PPnBM)')
# O dan P
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]\n', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read())

for lama, baru, n in G:
    k = t.count(lama)
    assert k == n, (k, lama[:80])
    t = t.replace(lama, baru)
assert '[SESUAIKAN]' not in t and 'DITULIS DI SINI' not in t
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('KEBIJAKAN.md:', t.count('\n'), 'baris;', len(G), 'penggantian')
