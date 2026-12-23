"""Menyusun KEBIJAKAN.md PRD-23 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/PRD-23/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-23\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-23 (pabrik kabel listrik, panel listrik, dan lampu: kabel instalasi, kabel daya, panel listrik, lampu dan perlengkapan)\n')
g('Paket: lapis 1 umum, engine E2, lapis khusus PRD-23.',
  'Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, rework, bahan berbasis titik pakai proses, shift tambahan, pool overhead dengan tarif kegiatan, upah jam harian dan borongan), lapis khusus PRD-23 (harga jual terikat harga acuan tembaga, resep tembaga, compound, komponen, pelat, cat, dan drum, jam teknisi panel, harga landed, setup).')
g('Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E2 dan PRD-23.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-23. "Unit" berarti meter untuk kabel dan unit untuk panel dan lampu; "jam" berarti jam mesin atau jam orang menurut konteks.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah meter untuk kabel instalasi dan kabel daya, dan unit untuk panel listrik dan lampu dan perlengkapan; bahan memakai satuannya sendiri (kg tembaga, compound, pelat, dan cat; satuan komponen; satu drum, peti, atau karton). Unit produk, unit bahan, dan jam boleh pecahan.')
g('Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  'Harga jual, harga pesanan bahan, ongkos angkut, harga afal, dan tarif jasa adalah harga **tanpa PPN**.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga konversi dan harga acuan tembaga yang membentuk harga jual (K-10a), harga pesanan bahan dan ongkos angkut (K-26), harga bersih afal (K-15), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar yang sudah dibentuk dari harga konversi dan harga acuan tembaga (SKEN_HARGA, K-10a); harga bahan (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).')
g('[SESUAIKAN] Input: L1.1.KURS, L2.E2.HARGA_USD,', 'Input: L1.1.KURS, L2.E2.HARGA_USD,')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal',
  '**K-40† Pengiriman.** Volume jual (unit dikirim, semua produk, sebelum retur) per kanal')
g('× ongkos kirim per unit kanal itu. Tidak diindeks.', '× ongkos kirim per unit kanal itu. Meter kabel dan unit panel atau lampu dijumlah apa adanya, dengan satu ongkos per unit untuk kanal itu (mis. distributor listrik: 60 × (meter kabel + unit lampu)). Tidak diindeks.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain.')
# G
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok', '**K-50 Kelompok')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\n[SESUAIKAN] Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38); angka engine "upah harian dan borongan" sendiri (pos rinci, K-33 bagian 1) tanpa biaya shift. Jam orang dan unit keluar dijumlah atas semua produk (K-22, K-21a). Di paket ini hanya fabrikasi box panel yang berbasis JAM dan hanya perakitan lampu yang berbasis BORONG (950 per lampu keluar). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.\nInput: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (ketiga baris engine diisi lapis khusus atau kosong, lihat K-33).')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program).',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program).')
# J
g('**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.',
  '**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai, dan sebelum bulan mulai tidak ada pembayaran.')
g('- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.',
  '- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang drum dan barang jadi bertujuan PABRIK dan mulai Februari, jadi penyusutannya masuk pool 3 (K-29) mulai Februari.')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN. Keempat kanal berporsi 1.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, semua bahan) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong).')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka).',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.**', '**K-90† Piutang usaha dan cadangan kerugian.**')
g('Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  'Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN; penjualan afal tidak menimbulkan piutang.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan)')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-23; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-23; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-102 Neraca.**', '**K-102† Neraca.**')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)')
# O dan P
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]\n', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read())

for lama, baru, n in G:
    k = t.count(lama)
    assert k == n, (k, lama[:80])
    t = t.replace(lama, baru)
assert '[SESUAIKAN]' not in t and 'DITULIS DI SINI' not in t
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('KEBIJAKAN.md:', t.count('\n'), 'baris;', len(G), 'penggantian')
