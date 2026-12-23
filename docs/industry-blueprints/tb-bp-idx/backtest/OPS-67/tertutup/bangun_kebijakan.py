"""Menyusun KEBIJAKAN.md OPS-67 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/OPS-67/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-67\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-67 (agen dan biro perjalanan: tiket, hotel, paket tur grup, visa, perjalanan ibadah, dan korporat berkredit)\n')
g('Paket: lapis 1 umum, engine E12, lapis khusus OPS-67.',
  'Paket: lapis 1 umum, engine E12 (agen perjalanan dan platform: peran agen atau prinsipal per kanal, dana titipan pelanggan, blok kuota, dan biaya layanan), lapis khusus OPS-67.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E12 dan OPS-67.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E12 dan OPS-67. Kata "kanal" di lapis umum berarti kanal atau lini jual engine (K-10); "unit terjual" berarti unit terjual engine (K-11).')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah unit terjual (tiket, kamar-malam, peserta tur, atau dokumen); unit, stok blok, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai transaksi per unit, biaya layanan per unit, tarif net blok, biaya tur, dan tarif jasa adalah harga **tanpa PPN**.')
g('**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  '**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Engine ini tidak punya varians beban pokok (K-36), dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai engine dan tarif pool (K-32, K-32a), biaya tur per unit, dan biaya pihak ketiga per unit (K-29).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pemandu harian (K-52).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): nilai transaksi per unit, biaya layanan per unit, tarif net blok, semua persen engine (komisi, insentif, promo, poin, pembatalan, biaya kartu, kompensasi, selisih tarif, penipuan, pungutan), setoran jamaah, deposit dibayar, beban penjualan khusus engine, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: unit terjual (SKEN_VOL, K-11); nilai transaksi per unit, dan lewat itu semua pos yang dihitung dari NTB (SKEN_HARGA, K-11); tarif net blok dan biaya tur, tetapi tidak biaya pihak ketiga (SKEN_BAHAN, K-28a, K-29); dasar upah bulanan dan upah pemandu harian (SKEN_UPAH, K-51, K-52). Skenario energi (SKEN_ENERGI) tidak dipakai di paket ini.')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.\nInput: L1.1.KURS, L2.E12.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Engine E12 tidak punya harga dalam valuta asing: nilai transaksi, tarif net blok, dan biaya tur diisi dalam rupiah. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.\nInput: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read())
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Unit terjual (K-11, sesudah skenario, sebelum pembatalan) per kanal × ongkos kirim per unit kanal itu (mis. kirim dokumen perjalanan). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu.',
  '**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu. Ini komisi yang **dibayar** kepada penjual atau sub-agen (beban penjualan), berbeda dari komisi yang **diterima** dari pemasok (pendapatan, K-12).')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban promo engine (K-15a) + beban penjualan khusus engine (K-18), keduanya jumlah semua kanal. Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain; beban promo engine tidak. Tidak ada biaya retur.')
# G
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-67). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (staf reservasi dan konsultan perjalanan), TIDAK_LANGSUNG (supervisor dan administrasi operasi), STAF_PABRIK (staf layanan dan operasi tur), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-67). Jumlah orang LANGSUNG juga menentukan jam tersedia (K-30). Pemandu dan tenaga lepas harian tidak dihitung per orang di lapis umum; biayanya mengikuti K-52.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E12.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E12.TARIF_BORONG.',
  '**K-52† Upah pemandu dan tenaga lepas harian.** Hanya untuk kelompok LANGSUNG. Upah harian = jumlah pemandu harian × jam kerja per orang per hari × hari kerja (K-05) × tarif jam harian × indeks upah × (1 + skenario upah). Upah ini **tidak** bergantung pada unit terjual atau biaya tur. Engine ini tidak punya basis upah per stasiun, tarif borongan, atau biaya shift (K-30a).\nInput: L3.OPS67.PEMANDU_HARIAN (mengisi L2.E12.HC_HARIAN), L2.E12.JAM_KERJA_ORANG, L1.9.TARIF_JAM_HARIAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah pemandu harian (K-52, hanya LANGSUNG) bulan itu)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah pemandu harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke upah layanan per kanal (K-31), lalu ke beban pokok penjualan bulan itu;\n- TIDAK_LANGSUNG ke pool 1 (K-32);\n- STAF_PABRIK ke pool 2 (K-32);')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (ruang dan peralatan layanan) ke pool penyusutan ruang dan peralatan layanan (pool 3, K-32), lalu ke beban pokok lewat overhead per kanal atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;')
# J
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool tunai engine) bulan itu × hari akrual ÷ hari kalender. **Pool tunai engine** = pool 4 sampai 9 (K-32), bagian dasar dan bagian mengikuti kegiatan (K-32a). Pembelian blok, biaya tur, biaya pihak ketiga, biaya pembayaran, kompensasi, selisih tarif, penipuan, beban penjualan engine, dan promo tidak masuk dasar akrual. Akrual tanpa PPN.')
g('**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.',
  '**K-68† Derivatif dan kas dibatasi lain.** Tidak dipakai di skenario dasar. Kas dibatasi lain di sini terpisah dari kas dibatasi di rekening penampung engine (K-24), yang dipakai.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan unit terjual. Dasar per kanal menurut peran:\n- kanal AGEN: komisi neto (komisi + insentif volume − komisi batal, K-12, K-14) + biaya layanan (K-12);\n- kanal PRINSIPAL: nilai ditagih (NTB − nilai refund, K-20).\n\nDasar **tidak** dikurangi pengurang pendapatan (promo dan poin, K-15a) dan tidak memuat pendapatan poin kedaluwarsa (K-15); jadi dasar PPN tidak sama dengan pendapatan neto. PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN. Pungutan pihak ketiga (K-27a), dana titipan, dan hasil pelepasan aset tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = dasar PPN masukan engine (nilai pembelian blok + biaya tur + biaya pihak ketiga, semua kanal, K-29c) + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian bahan lapis umum nol di paket ini. Dasar pembelian non-bahan = 14 pos beban umum tunai + pool tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, beban promo engine (K-15a), biaya pembayaran, kompensasi, selisih tarif, penipuan (K-29a), deposit, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.')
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
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (tagihan kredit kanal bulan itu + PPN di dalam tagihan kredit itu, keduanya K-20) × hari piutang (DSO) ÷ hari kalender. Dasarnya **bukan** pendapatan neto: di kanal AGEN tagihan kredit memuat NTB penuh (termasuk bagian pemasok) dan biaya layanan, sesudah refund. PPN di kanal AGEN **tidak** dihitung dari tagihan penuh itu: hanya bagian kredit dari PPN atas komisi neto dan biaya layanan yang ikut menjadi piutang. Kanal tanpa porsi kredit tidak menimbulkan piutang.\n\n**Saldo pembuka piutang.** Saldo piutang dan cadangan pembuka 31 Des 2026 di kanal kredit (`korporat berkredit`) masih disusun menurut cara lama, yaitu PPN dihitung dari seluruh tagihan kredit, dan dipakai **apa adanya**; jangan dihitung ulang. Akibatnya perubahan piutang Januari, arus kas operasi dan kas Januari, serta beban kerugian piutang Januari memuat penyesuaian sekali atas perbedaan cara itu. Februari dan Maret tidak memuat penyesuaian lagi.\n\n')
g('memuat penyesuaian lagi.\n\n Cadangan', 'memuat penyesuaian lagi.\n\nCadangan')
g('Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan).',
  'Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; negatif berarti pemulihan).')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bahan lapis umum bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Di paket ini pembelian bahan lapis umum nol, jadi utang ini nol; utang kepada pemasok blok dan biaya langsung dihitung engine (K-29c).')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Belanja modal tidak menimbulkan utang. Beban promo engine (K-15a) tidak masuk dasar ini.')
g('**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.',
  '**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, uang muka pelanggan engine (K-26) dan deposit kepada pemasok (K-28b). Di OPS-67 keduanya dikosongkan.')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp blok kuota semua kanal (K-28a). Tidak ada bahan, barang dalam proses, barang jadi, atau penyisihan penurunan nilai.')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-67; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-67; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan blok (K-94) + aset operasi lain engine (deposit kepada pemasok, K-28b; piutang refund, K-21; kasbon pemandu, K-29b) + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol). **Kas dibatasi (K-24), PPN lebih bayar, dan PPh badan lebih bayar tidak masuk pos ini**; PPN dan PPh lebih bayar tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan (nol, K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine. **Liabilitas operasi lain engine** = dana titipan (K-22) + utang pemasok atas penjualan kredit (K-23) + utang biaya langsung (K-29c) + uang muka pelanggan engine (K-26, hanya bagian yang tidak dijual kredit) + dana jamaah (K-25) + utang pungutan (K-27a) + liabilitas poin (K-15) + saldo dompet (K-27), semua kanal. Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi. Engine tidak menambah pos lain-lain; pendapatan poin kedaluwarsa masuk pendapatan bersih (K-15, K-16)')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan.',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk yang dibebankan lewat pool 3 dan beban kapasitas menganggur. Engine tidak punya aset tetap sendiri.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + kas dibatasi di rekening penampung (K-24, semua kanal) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan blok, piutang neto, deposit, piutang refund, kasbon, dan biaya dibayar di muka)\n  - − kenaikan kas dibatasi di rekening penampung (K-24)')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dana pelanggan (dana titipan, dana jamaah, pungutan, dompet), deposit kepada pemasok, dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN). Engine tidak punya arus investasi.')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', t.count('† '))
