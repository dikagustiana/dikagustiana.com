"""Menyusun KEBIJAKAN.md PRD-71 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali.
Pola: PRD-24/tertutup/bangun_kebijakan.py (registry L1, L2-E2, L2-IF identik byte per byte)."""
D = '/home/claude/backtest/PRD-71/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-71\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-71 (pabrik farmasi: obat produksi sendiri, obat lisensi prinsipal, jasa produksi maklon)\n')
g('Paket: lapis 1 umum, engine E2, lapis khusus PRD-71.',
  'Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan tahap: reject per tahap, rework, pool overhead dengan tarif kegiatan, penghapusan kedaluwarsa, harga bahan USD, rabat dan retur terutang, hak pengembalian, royalti, cadangan usang, kapitalisasi pengembangan), lapis khusus PRD-71 (volume dan harga per kotak per kanal, resep tiga produk, harga bahan aktif impor dengan bea masuk, memo selisih kurs dan porsi menunggu rilis, pos penyajian farmasi).')
g('Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E2 dan PRD-71.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-71. "Unit" berarti kotak; "tahap" sama dengan stasiun engine; "jam" berarti jam mesin atau jam orang menurut konteks.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah kotak (jasa maklon: kotak yang diproduksi untuk pemberi maklon); bahan memakai satuannya sendiri (kg untuk bahan aktif dan eksipien, set untuk kemasan). Unit produk, unit bahan, dan jam boleh pecahan.')
g('Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  'Harga jual, harga bahan (rupiah dan USD), tarif jasa maklon, dan royalti adalah angka **tanpa PPN**.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a); ketiga yang terakhir kosong di paket ini.')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga jual dan tarif jasa per kotak (K-10a), harga bahan rupiah dan USD (K-26), royalti minimum (K-16a), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar dan tarif jasa (SKEN_HARGA); harga bahan, termasuk bagian USD sesudah dikalikan kurs (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (di paket ini bahan aktif impor, K-26) dikonversi dengan kurs bulan itu; kurs diisi tiap bulan. Pembelian dicatat dengan kurs bulan pembelian dan utang usaha bahan tidak direvaluasi; selisih kurs bahan aktif hanya memo lapis khusus (bagian O), tidak dibukukan.')
g('[SESUAIKAN] Input: L1.1.KURS, L2.E2.HARGA_USD,', 'Input: L1.1.KURS, L2.E2.HARGA_USD (diisi lapis khusus, K-26),')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal',
  '**K-40 Pengiriman.** Volume jual (unit dikirim, semua produk termasuk jasa maklon, sebelum retur) per kanal')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain. Royalti tidak di sini (beban pokok, K-16a).')
# G
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok', '**K-50 Kelompok')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\n[SESUAIKAN] Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM × tarif jam harian + unit keluar tahap berbasis BORONG × tarif borongan tahap itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua tahap (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38). Tahap tanpa basis JAM atau BORONG tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. **Di paket ini basis upah semua tahap kosong dan tidak ada shift tambahan, jadi upah harian dan borongan nol.** Pembebanan ke produk di K-33.\nInput: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (semuanya kosong, lihat K-17 dan K-33).')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG; nol di paket ini)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program).',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG; nol di paket ini) + THR + bonus + iuran BPJS (lima program). Bagian TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi sebagai aset pengembangan (K-29b) tetap termasuk biaya SDM kelompoknya; hanya tujuannya yang berpindah.')
g('- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '- TIDAK_LANGSUNG ke pool 1, kecuali porsi yang dikapitalisasi (K-29b);\n- STAF_PABRIK ke pool 2, kecuali porsi yang dikapitalisasi (K-29b);')
# J
g('**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.',
  '**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi pada bulan itu; di paket ini pembayaran sama setiap bulan sejak bulan mulai (85 juta mulai Februari), dan sebelum bulan mulai tidak ada pembayaran.')
g('- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.',
  '- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang karantina bahan bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Royalti tidak masuk akrual (punya utang sendiri, K-16a).')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk termasuk jasa maklon, setelah rabat, klaim, retur, dan dikurangi porsi internal (kosong)) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15; nol). PPN keluaran = dasar × tarif PPN. Keempat kanal berporsi kena PPN 1. Liabilitas rabat dan retur terutang (K-13a) tidak mengubah dasar ini.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, termasuk bea masuk yang melekat di harga bahan aktif) + dasar pembelian non-bahan + belanja modal aset tetap. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). Kapitalisasi pengembangan (K-29b) dan royalti (K-16a) tidak masuk dasar.')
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
  'Pendapatan neto kanal adalah jumlah semua produk (termasuk jasa maklon di kanal pemberi maklon) dikurangi porsi internal (kosong). Piutang termasuk PPN; penjualan afal (nol) tidak menimbulkan piutang. Tagihan bruto atas rabat dan retur terutang (K-13a) **bukan** bagian piutang ini; ia aset operasi lain engine (K-95) dan tidak dicadangkan.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan, termasuk bea masuk yang melekat di harga bahan aktif)')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35), semua produk dan bahan, dikurangi cadangan usang bahan (K-27a) dan cadangan usang barang jadi (K-35a). Cadangan penurunan nilai ke nilai bersih terealisasi nol (K-17).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-71; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-71; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto (K-90) − cadangan kerugian piutang + persediaan (K-94, sesudah cadangan usang) + aset operasi lain engine (tagihan bruto atas rabat dan retur terutang, K-13a, + aset hak pengembalian, K-13b) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang royalti, K-16a, + liabilitas rabat terutang + liabilitas retur terutang, K-13a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol),',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi pengembangan (K-29b, saldo pembuka dan kapitalisasi baru),')
g('- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo aset pengembangan (K-29b) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-102 Neraca.**', '**K-102† Neraca.**')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - \\+ penyusutan total (K-101)\n', '  - \\+ penyusutan total (K-101, termasuk amortisasi pengembangan)\n')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan sesudah cadangan usang, piutang neto, tagihan bruto rabat dan retur, aset hak pengembalian, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk utang royalti, liabilitas rabat dan retur terutang, dan perubahan saldo PPN dan utang PPh bertanda)')
g('- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN) − kapitalisasi pengembangan bulan itu (K-29b).')
# O dan P
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]\n', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read())

for lama, baru, n in G:
    k = t.count(lama)
    assert k == n, (k, lama[:80])
    t = t.replace(lama, baru)
assert '[SESUAIKAN]' not in t and 'DITULIS DI SINI' not in t
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('KEBIJAKAN.md:', t.count('\n'), 'baris;', len(G), 'penggantian')
