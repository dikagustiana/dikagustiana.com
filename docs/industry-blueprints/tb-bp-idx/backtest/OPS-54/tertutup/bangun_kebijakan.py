"""Menyusun KEBIJAKAN.md OPS-54 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/OPS-54/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-54\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-54 (jasa inspeksi, survei, pengujian, dan sertifikasi berbasis hari-inspektur)\n')
g('Paket: lapis 1 umum, engine E8, lapis khusus OPS-54.',
  'Paket: lapis 1 umum, engine E8 (jasa berbasis orang dan penugasan: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-54.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E8 dan OPS-54.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan OPS-54. Kata "kanal" di lapis umum berarti jenis penugasan; "unit terjual" berarti hari-inspektur ditagih.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah hari-inspektur (satu inspektur bertugas satu hari); jumlah orang, hari-inspektur, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per hari-inspektur, tarif tunggu, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.')
g('**K-02 Bulan pertama dan saldo pembuka.**', '**K-02† Bulan pertama dan saldo pembuka.**')
g('termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).',
  'termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, aset kontrak, uang muka dinas, dan seterusnya). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya dianggap nol.')
g('Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.', 'Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool layanan tunai dasar dan tarif pool (K-29, K-29a), biaya perjalanan dinas (K-26), dan biaya subkontraktor (K-27).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): tarif per hari-inspektur, tarif tunggu per jam, harga bahan, biaya langsung lain, beban penjualan khusus engine, uang muka kontrak diterima, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk volume dikerjakan tanpa tagihan (SKEN_VOL, K-12); harga per hari-inspektur termasuk bagian tunggu tertagih (SKEN_HARGA, K-13); harga beli bahan (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-54 tidak ada pembelian valas (K-17).')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read())
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Volume setelah skenario (hari-inspektur ditagih, K-12 butir 4) per jenis penugasan × ongkos kirim per hari-inspektur jenis penugasan itu (mis. pengiriman laporan dan sampel). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu.',
  '**K-41† Komisi.** Pendapatan neto jenis penugasan (K-16, jumlah atas lini jasa; tidak termasuk penagihan ulang biaya perjalanan dan tidak dikurangi bagian yang belum ditagih) × persen komisi jenis penugasan itu.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-18, jumlah semua jenis penugasan). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-54). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (inspektur lapangan, penyusun laporan, dan reviewer), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia dan laboratorium), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-54). Jumlah orang kelompok LANGSUNG dibagi ke peran dengan porsi peran (K-10). Pekerja harian dan pengganti diisi per peran di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E8.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E8.TARIF_BORONG.',
  '**K-52† Upah harian dan pengganti.** Hanya untuk kelompok LANGSUNG. Upah harian = jumlah jam pekerja harian semua peran (K-10) × tarif jam harian × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua peran. Jam pekerja harian mengikuti hari hadir (K-10), bukan jam yang benar-benar dibutuhkan. Tenaga bulanan dibayar lewat gaji bulanan (K-51). Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a).\nInput: L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L1.9.TARIF_JAM_HARIAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender.',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu) × hari gaji belum dibayar ÷ hari kalender, untuk kelima kelompok termasuk LANGSUNG. Inilah satu-satunya utang gaji; engine tidak mencatat utang gaji sendiri.')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke upah langsung per lini jasa dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;\n- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);\n- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (peralatan uji, laboratorium, dan kendaraan operasi) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini jasa atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;')
g('Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)',
  'Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan uji di K-11 diisi tersendiri dan tidak dihitung dari register ini.\nInput: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)')
# J
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya perjalanan dinas (K-26) + biaya subkontraktor dan biaya langsung lain (K-27), semua lini jasa. Pembelian bahan, beban penjualan, biaya SDM, dan kapitalisasi aset pengembangan tidak masuk dasar akrual. Akrual tanpa PPN.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan uang itu **diterima**. Dasar = **dasar PPN keluaran** per jenis penugasan (K-19 butir 6: dasar tagihan + uang muka kontrak diterima bulan itu; bukan pendapatan neto) × porsi kena PPN jenis penugasan itu, ditambah pendapatan penagihan ulang biaya perjalanan (K-15, seluruhnya kena PPN, tanpa porsi). PPN keluaran = dasar × tarif PPN. Dasar yang negatif menghasilkan PPN keluaran negatif untuk jenis penugasan itu. Pendapatan yang diakui dari uang muka dan saldo pembuka uang muka kontrak tidak dikenai PPN keluaran lagi (K-19).')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian bahan = jumlah nilai pembelian semua bahan (K-24). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66: pool 4–10, perjalanan dinas, subkontraktor, biaya langsung lain) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18). Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar.')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis penugasan = **dasar tagihan** jenis penugasan bulan itu (K-19 butir 5, bukan pendapatan neto) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; penagihan ulang biaya perjalanan (K-15) tidak menimbulkan piutang. Dasar tagihan yang negatif menghasilkan saldo piutang (dan cadangan) negatif; tidak dibatasi nol.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu ×',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan habis pakai bulan itu (K-24, K-81) ×')
g('Belanja modal tidak menimbulkan utang.', 'Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('**K-93 Uang muka.**', '**K-93† Uang muka.**')
g('Uang muka pelanggan tidak dikenai PPN dalam model.', 'Uang muka pelanggan tidak dikenai PPN dalam model. Di OPS-54 uang muka pelanggan lapis umum dikosongkan; uang muka kontrak dicatat di engine (K-19).')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan habis pakai (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-54; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-54; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis penugasan, K-19, dan uang muka dinas, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak semua jenis penugasan, K-19). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi; engine tidak menyumbang pos ini (penagihan ulang biaya perjalanan ada di pendapatan bersih, K-16)')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan.',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset pengembangan kelolaan engine (K-28), yaitu **seluruh** penyusutan dan amortisasi yang terjadi bulan itu.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset pengembangan kelolaan engine (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − laba pelepasan aset\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − laba (rugi) pelepasan aset register (K-63)\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, uang muka dinas, dan biaya dibayar di muka)')
g('  - \\+ kenaikan liabilitas modal kerja (K-96)', '  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak)')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak diterima dan PPN atasnya, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.\n- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', sorted(set(__import__('re').findall(r'\*\*(K-\d+[a-z]?)† ', t))))
