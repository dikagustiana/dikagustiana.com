"""Menyusun KEBIJAKAN.md PRD-80 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali.
Pola: backtest/PRD-14/tertutup/bangun_kebijakan.py (lapis umum identik), ditambah butir aset dan provisi engine dari PRD-57."""
D = '/home/claude/backtest/PRD-80/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-80\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-80 (kompleks kilang dan pabrik pupuk: produk ringan, tengah, dan berat dari umpan gabungan, pupuk urea dari gas, jasa olah umpan pelanggan)\n')
g('Paket: lapis 1 umum, engine E3, lapis khusus PRD-80.',
  'Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-80 (tiga unit dengan rute per produk: unit proses utama, blending dan tangki penerima, unit amonia dan urea; volume dari umpan gabungan dan faktor operasi; biaya gabungan menurut nilai jual relatif di titik pisah; harga acuan dolar; kanal pemerintah pada HET ditambah klaim subsidi; jasa olah; dua produk ikutan; turnaround Februari; katalis dan turnaround sebagai aset kelolaan engine; hak ambil-atau-bayar gas sebagai aset operasi; provisi pembongkaran; beban distribusi per kanal).')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E3 dan PRD-80.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-01, PRD-14, dan PRD-57 (registry lapis umum, engine E3, dan antarmuka paket ini identik dengan keempatnya); kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-80. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk: **ton** untuk kelima produk (jasa olah: ton umpan pelanggan) dan kedua produk ikutan. Bahan: umpan olah dalam ton, gas umpan dalam mmbtu, katalis dan bahan kimia dalam satuan bahan. Energi: gas bakar dalam mmbtu, listrik dan uap dalam kWh. Harga acuan, premi, dan harga gas dalam USD per satuan; harga lain dalam rupiah per satuan. Unit dan jam boleh pecahan. Bila pos menjumlah ton beberapa produk (volume kanal, pool mutu), ton dijumlah apa adanya.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (termasuk perawatan turnaround yang dibebankan) dan tarif pool (K-29, K-29a), dan harga listrik dan uap beli untuk proses (K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan, dan biaya per shift tambahan (K-52, K-22a; ketiganya tidak terpakai di paket ini).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga acuan dan premi USD, kurs, HET dan margin subsidi, tarif olah, harga jual produk ikutan, biaya olah lanjut, harga bahan (umpan, biaya darat, gas umpan, bahan kimia), **harga gas bakar proses** (harga dolar × kurs, K-28), ongkos distribusi, katalis dipasang, biaya turnaround, estimasi dan realisasi pembongkaran, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual sesudah porsi kanal (SKEN_VOL); semua harga jual (komersial, kanal pemerintah, tarif olah), harga produk ikutan, NRV di titik pisah untuk bobot nilai jual relatif, dan harga uji nilai realisasi neto memo (SKEN_HARGA); harga bahan, sehingga juga pembayaran ambil-atau-bayar (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga acuan produk, harga umpan, dan harga gas dalam USD dikonversi dengan kurs bulan itu (16.200 / 16.300 / 16.250; kurs pembuka 16.100 hanya dipakai memo selisih kurs utang, O.1).')
g('Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.',
  'Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semua porsi valas lapis umum kosong, jadi tidak ada selisih kurs di laba rugi walaupun kurs berubah.')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu.',
  '**K-40† Pengiriman.** Volume jual (ton per kanal, sesudah skenario volume) × ongkos kirim per unit kanal itu. Ongkos kirim lapis umum kosong di masukan ini, jadi pengiriman nol; ongkos distribusi dihitung di engine (K-19).')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (truk tangki distribusi sampai dilepas Maret) + beban kerugian piutang (K-90) + **beban penjualan khusus engine** = beban distribusi (K-19) + beban penjualan produk ikutan (K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya retur.')
# G
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.**', '**K-50† Kelompok dan jumlah orang.**')
g('Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  'Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per unit (K-20) hanya dipakai cek jumlah orang (memo, O.1).')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + unit **keluar** tahap berbasis BORONG × tarif borongan yang berlaku) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), **ditambah** biaya shift tambahan (K-22a); biaya shift tidak pernah termasuk upah harian dan borongan engine dan baru ditambahkan di sini. Di paket ini ketiga unit berbasis BULANAN dan tidak ada shift tambahan, jadi upah harian dan borongan **nol** di semua bulan; pekerja unit dibayar lewat gaji bulanan kelompok LANGSUNG.')
g('Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG.\n',
  'Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).\n')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu termasuk biaya shift, hanya LANGSUNG, nol di paket ini)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.**', '**K-58 Biaya SDM per kelompok dan tujuannya.**')
# J
g('**K-64 Sewa (PSAK 116).**', '**K-64† Sewa (PSAK 116).**')
g('Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.',
  'Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Satu sewa, gudang pupuk sewaan, bertujuan PABRIK dan mulai Februari, sehingga penyusutan hak gunanya masuk pool penyusutan pabrik (K-29). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: cicilan bulanan = saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong); cicilan tidak melebihi sisa saldo pembuka yang belum diamortisasi, sehingga berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a) dan perawatan turnaround yang dibebankan, + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan, beban penjualan khusus engine (K-19, K-15), belanja aset kelolaan engine, pembayaran ambil-atau-bayar, dan realisasi pembongkaran tidak masuk dasar akrual.')
g('**K-67 Provisi umum.**', '**K-67† Provisi umum.**')
g('Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.',
  'Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi umum kosong di PRD-80; provisi pembongkaran adalah provisi yang dikelola engine (K-39a) dan tidak lewat pos ini.')
g('**K-71 Rekening koran (revolver) dan kas minimum.**', '**K-71† Rekening koran (revolver) dan kas minimum.**')
g('Penarikan dan pelunasan revolver masuk arus kas pendanaan.',
  'Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini kas sebelum revolver tidak pernah di bawah kas minimum (200 M) dan saldo rekening koran pembuka nol, jadi rekening koran tetap nol di ketiga bulan.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN).',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan dan klaim; kanal pemerintah termasuk klaim subsidi) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Porsi kena PPN 1 di ketiga kanal.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal aset tetap lapis umum + **belanja aset kelolaan engine** (K-39 langkah 3: katalis dipasang dan turnaround dikapitalisasi) + **pembayaran ambil-atau-bayar** bulan itu (K-39b langkah 2, termasuk bagian yang hangus). Dasar pembelian non-bahan (pos laporan "pembelian non-bahan kena PPN", juga dasar utang lain-lain K-92) = 14 pos beban umum tunai + overhead pabrik tunai pool 4–10 (bagian dasar **dan** bagian bertarif pool 4–6, termasuk perawatan turnaround yang dibebankan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (beban distribusi K-19 + beban penjualan produk ikutan K-15). Belanja aset kelolaan engine dan pembayaran ambil-atau-bayar menambah dasar PPN masukan tetapi tidak menimbulkan utang lain-lain dan tidak masuk dasar pembelian non-bahan. Amortisasi aset engine, pemakaian hak ambil-atau-bayar, provisi, akresi, dan realisasi pembongkaran tidak masuk dasar.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset. Di masukan ini saldo Januari kurang bayar (disetor Februari), sedangkan saldo Februari dan Maret **lebih bayar** (negatif; tidak disetor dan dikompensasikan), karena PPN masukan atas belanja turnaround, katalis, dan ambil-atau-bayar.')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini angsuran PPh 25 (25 M per bulan) melebihi beban pajak kini, sehingga saldo utang PPh **negatif** di ketiga bulan. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri. Di masukan ini kosong (nol).')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14; kanal pemerintah termasuk klaim subsidi) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO: pembeli komersial 30, pemerintah penugasan 60, pelanggan jasa olah 30; satu DSO berlaku untuk bagian HET maupun bagian subsidi. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang.')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol; uji nilai realisasi neto lapis khusus hanya memo, O.1). Katalis terpasang di unit bukan persediaan (K-39).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-80; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-80; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + **aset operasi lain engine (= saldo hak ambil-atau-bayar, K-39b langkah 6)** + piutang talangan (nol) + uang muka pemasok lapis umum (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (nol) + liabilitas operasi lain engine (= saldo provisi pembongkaran, K-39a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs',
  '- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pembongkaran (K-39a) − pendapatan bunga − laba selisih kurs')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol),',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + beban aset kelolaan engine (K-39 langkah 4: amortisasi katalis dan turnaround, inspeksi lama dihapus; **tanpa** pemakaian dan bagian hangus ambil-atau-bayar, yang mengurangi EBITDA seperti beban pokok lain),')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; nol) + **saldo aset kelolaan engine** (K-39) + investasi dan kas dibatasi engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk provisi pembongkaran) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, dan produk ikutan, piutang neto, biaya dibayar di muka, dan saldo hak ambil-atau-bayar; karena itu pembayaran ambil-atau-bayar berada di operasi)')
g('  - \\+ kenaikan liabilitas modal kerja (K-96)\n', '  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk saldo PPN dan utang PPh bertanda serta provisi pembongkaran; karena itu realisasi pembongkaran berada di operasi)\n')
g('- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '- **Investasi** = hasil pelepasan aset tetap − belanja modal aset tetap lapis umum (tanpa PPN) − belanja aset kelolaan engine (K-39 langkah 3, tanpa PPN; **tidak** termasuk pembayaran ambil-atau-bayar).')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', t.count('† '))
