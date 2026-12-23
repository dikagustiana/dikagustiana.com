"""Menyusun KEBIJAKAN.md OPS-64 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/OPS-64/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-64\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-64 (induk usaha: penyertaan pada entitas anak, asosiasi, dan ventura bersama, investasi nilai wajar, pinjaman kepada entitas anak, dan jasa manajemen)\n')
g('Paket: lapis 1 umum, engine E9, lapis khusus OPS-64.',
  'Paket: lapis 1 umum, engine E9 (investasi dan induk usaha: kepemilikan, dividen, bagian laba, nilai wajar, dan pinjaman per investee), lapis khusus OPS-64.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E9 dan OPS-64.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-41; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E9 dan OPS-64. Kata "kanal" di lapis umum berarti kanal jasa kepada pihak berelasi (K-10); "pendapatan neto kanal" berarti pendapatan jasa manajemen kanal itu (K-12, K-16).')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Tidak ada satuan produk; satuan kepemilikan adalah lembar (K-11), dan lembar boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Pendapatan jasa manajemen dan biaya jasa adalah nilai **tanpa PPN**; harga beli, harga jual, dan harga pasar lembar tidak mengenal PPN.')
g('**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  '**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Semua pembanding aktual (register penyertaan dan efek, laporan investee, harga bursa, konfirmasi, nota bunga, rekening koran) bernilai kosong pada bulan BP. Tidak ada varians produksi.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dan biaya jasa pendukung investasi (K-18).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51). Tidak ada upah harian atau borongan (K-52).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): dasar dan persen jasa manajemen, anggaran investasi, harga beli, harga jual, dan harga pasar per lembar, laba investee, suku bunga, pencairan dan pelunasan pinjaman anak, titipan kas, jumlah terpulihkan, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: pendapatan jasa manajemen, dua kali, sekali untuk volume (SKEN_VOL) dan sekali untuk harga (SKEN_HARGA) (K-12); dasar upah bulanan (SKEN_UPAH, K-51). Skenario bahan dan energi (SKEN_BAHAN, SKEN_ENERGI) tidak mengubah angka apa pun di paket ini. Hasil investasi (dividen, nilai wajar, bunga) tidak terkena skenario.')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.\nInput: L1.1.KURS, L2.E9.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Engine ini tidak punya harga valas: investasi, dividen, dan pinjaman anak dicatat dalam rupiah. Revaluasi pinjaman induk, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.\nInput: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Pengiriman = unit terjual per kanal × ongkos kirim per unit. Engine ini tidak punya unit terjual (K-17), jadi pengiriman **selalu nol** walaupun ongkos kirim diisi.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu.', '**K-41† Komisi.** Pendapatan neto kanal (pendapatan jasa manajemen, K-16) × persen komisi kanal itu.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (nol, K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang usaha (K-90). Tidak ada biaya retur dan tidak ada beban penjualan khusus engine. Beban kerugian kredit pinjaman anak **tidak** di sini (K-32, K-36).')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).',
  'Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92). Biaya jasa pendukung investasi tidak di sini (K-18).')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-64). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tim investasi dan jasa manajemen yang langsung melayani investee dan entitas anak), TIDAK_LANGSUNG (pendukung tim investasi), STAF_PABRIK (staf portofolio, treasuri investasi, dan administrasi investee), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-64). Tidak ada pekerja harian atau borongan (K-52).')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E9.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E9.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Engine ini tidak punya stasiun, jam kerja harian, atau borongan, jadi upah harian dan borongan **selalu nol** untuk semua kelompok, walaupun tarif jam harian diisi. Kelompok LANGSUNG dibayar lewat gaji bulanan (K-51).\nInput (tidak berpengaruh): L1.9.TARIF_JAM_HARIAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender.',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, yang nol di paket ini) × hari gaji belum dibayar ÷ hari kalender.')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + THR + bonus + iuran BPJS (lima program); upah harian dan borongan nol (K-52). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK ke beban pokok penjualan bulan itu, dikali porsi biaya bersama (= 1), tanpa pool dan tanpa persediaan (K-37);')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (aset unit pengelola investasi dan jasa manajemen) langsung ke beban pokok penjualan bulan itu, dikali porsi biaya bersama (= 1) (K-37); tidak ada pool, persediaan, atau kapasitas menganggur;')
# J
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = beban umum tunai (14 pos K-45) bulan itu × hari akrual ÷ hari kalender. Engine ini tidak punya overhead tunai; biaya jasa pendukung investasi, biaya transaksi, dan beban penjualan tidak masuk dasar akrual. Akrual tanpa PPN.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan jasa manajemen diakui. Dasar = pendapatan jasa manajemen per kanal (K-16) × porsi kena PPN kanal itu. PPN keluaran = dasar × tarif PPN. Dividen, bunga, bagian laba, nilai wajar, hasil pelepasan investasi, dan hasil pelepasan aset tetap tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = dasar pembelian non-bahan + belanja modal register aset (K-61). Tidak ada pembelian bahan. Dasar pembelian non-bahan = 14 pos beban umum tunai + pengiriman (nol) + promosi + listing.')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, pajak, biaya jasa pendukung investasi (K-18), akuisisi dan biaya transaksi investasi (K-21), dan pencairan pinjaman anak.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan).',
  '**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (input) + koreksi fiskal dari investasi kumulatif (K-35) − rugi fiskal awal tahun (dikompensasikan).')
g('Koreksi fiskal positif menambah penghasilan kena pajak.',
  'Koreksi fiskal positif menambah penghasilan kena pajak. Laba sebelum pajak di sini sudah memuat seluruh pendapatan investasi neto (K-36), baik bagian di atas maupun di bawah laba usaha.')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
g('**K-86 PPh final.** Tidak ada penghasilan final di OPS-64 (nol).',
  '**K-86† PPh final.** Beban PPh final = PPh final atas bunga obligasi dan hasil penjualan saham di bursa (K-34). Disetor tunai bulan itu sebesar bebannya, sehingga saldo utang (dibayar di muka) PPh final tetap sebesar saldo pembuka: saldo positif masuk liabilitas modal kerja (K-96), saldo negatif masuk aset modal kerja sebagai PPh final dibayar di muka (K-95).')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan jasa manajemen kanal bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi. Piutang dividen (K-26) dan pinjaman anak (K-32) bukan piutang usaha.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Engine ini tidak membeli bahan, jadi saldo ini **selalu nol** walaupun hari utang bahan diisi; saldo pembuka, bila ada, lunas di Januari.')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Belanja modal, akuisisi investasi, dan biaya jasa pendukung tidak menimbulkan utang.')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Tidak ada persediaan (nol). Investasi bukan persediaan (K-38).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-64; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-64; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (nol) + aset operasi lain engine (nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (saldo PPh final bila negatif, K-86). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Piutang dividen dan pinjaman anak tidak di sini (K-38).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan (nol, K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (saldo PPh final bila positif, K-86) + provisi + liabilitas operasi lain engine (titipan kas entitas anak, K-33). Saldo PPN atau PPh badan yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- Pendapatan bersih (K-16)\n- − Beban pokok penjualan (K-37)',
  '- Pendapatan bersih (jasa manajemen, K-16)\n- − Beban pokok penjualan (biaya bersama, K-37)')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi\n- = Laba usaha\n- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs\n- = Laba sebelum pajak\n- − Pajak (K-87)',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi\n- \\+ Pendapatan investasi neto × porsi usaha pokok (K-36)\n- = Laba usaha\n- − Beban keuangan bersih: bunga pinjaman induk + bunga sewa − pendapatan bunga bank (deposito) − laba selisih kurs\n- \\+ Pendapatan investasi neto × (1 − porsi usaha pokok) (K-36)\n- = Laba sebelum pajak\n- − Pajak: PPh badan kini, pajak tangguhan, dan PPh final (K-87)')
g('- \\+ Penghasilan komprehensif lain\n- = Laba komprehensif',
  '- \\+ Penghasilan komprehensif lain: pengukuran kembali imbalan kerja (K-57), lindung nilai (nol, K-68), dan nilai wajar investasi NW_OCI termasuk selisih pelepasannya (K-28)\n- = Laba komprehensif')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan.',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu. Penurunan nilai penyertaan dan kerugian kredit bukan penyusutan.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + saldo investasi (K-38: penyertaan, nilai wajar, pinjaman anak neto cadangan, dan piutang dividen) + kas dibatasi dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk titipan kas entitas anak) + pinjaman induk (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.',
  '- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain (termasuk nilai wajar investasi NW_OCI).')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − laba pelepasan aset\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − laba (rugi) pelepasan aset register (K-63)\n  - − bagian nonkas pendapatan investasi neto (pendapatan investasi neto − kas diterima dari investasi, K-38)\n  - − kenaikan aset modal kerja (K-95, termasuk piutang usaha neto, biaya dibayar di muka, dan PPh final dibayar di muka)')
g('  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk titipan kas entitas anak)')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '  Karena itu bunga pinjaman, bunga sewa, pajak (termasuk PPh final), PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, kas dividen semua metode, bunga pinjaman anak dan obligasi, biaya transaksi NW_LR, biaya jasa pendukung, dan titipan kas berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap register − belanja modal (tanpa PPN) + arus kas investasi engine (K-38: hasil pelepasan investasi − kas akuisisi yang dikapitalisasi − pencairan pinjaman anak + pelunasan pinjaman anak) − kenaikan kas dibatasi lain (nol).')
g('**K-104 Pos memo.**', '**K-104† Pos memo.**')
g('- Utang PPh = saldo bertanda di K-84.', '- Utang PPh = saldo bertanda di K-84.\n- Saldo PPh final = saldo bertanda di K-86 (tetap sebesar saldo pembuka).')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', t.count('† '))
