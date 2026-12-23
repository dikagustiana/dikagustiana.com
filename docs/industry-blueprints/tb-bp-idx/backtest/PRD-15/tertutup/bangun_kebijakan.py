"""Menyusun KEBIJAKAN.md PRD-15 dari kerangka penyiap (salinan di KEBIJAKAN-kerangka-asli.md) + bagian_BE.md + bagian_OP.md.
Tiap penggantian harus kena tepat sekali. Pola: PRD-04/tertutup/bangun_kebijakan.py (registry L1, L2-E2, L2-E3, L2-IF paket ini sama persis dengan
PRD-04); kalimat engine diganti untuk lini ubin (E3) dan lini sanitasi (E2)."""
D = '/home/claude/backtest/PRD-15/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1): G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-15\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-15 (pabrik keramik dua lini: ubin dan sanitasi)\n')
g('Paket: lapis 1 umum, engine E2, E3, lapis khusus PRD-15.',
  'Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-15.\n- **E3 (lini ubin, konversi rendemen):** ubin keramik dan ubin granit porselen dalam m² setara; bahan body dan glasir dengan harga landed; sortir menghasilkan ubin grade kedua dan afal sebagai produk ikutan; reject mentah dan regrind didaur ke body; shift tambahan press di Februari; kapasitas menganggur di Januari; seluruh kanal transfer adalah penjualan internal ke lini sanitasi.\n- **E2 (lini sanitasi, resep dan stasiun):** kloset, wastafel dan perlengkapan, paket kloset dan ubin proyek dalam buah; slip casting dengan cetakan gips; reject per stasiun dan produk KW; ubin lantai dibeli dari lini ubin; shift tambahan sortir sanitasi di Februari dan Maret.\n')
g('Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E2, E3 dan PRD-15.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-15, dengan subjudul per engine: E3 memakai nomor K-10 sampai K-37, E2 memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-143). Kata "kanal" di lapis umum berarti salah satu dari tiga kanal paket (K-140).')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk E3 adalah **meter persegi setara** (m²; ubin dan produk ikutannya), satuan produk E2 adalah **buah** (unit sanitasi). Bahan memakai satuannya sendiri: kg untuk bahan body, slip, dan glasir; liter untuk tinta digital; satuan untuk kemasan dan karton; buah untuk cetakan gips; m² untuk ubin lantai yang dibeli lini sanitasi. Jam berarti jam mesin atau jam orang menurut konteks.\n\nM², buah, satuan bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a, K-122a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga produk ikutan dan produk KW, dan tarif jasa adalah harga **tanpa PPN**.')
g('**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  '**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi kedua engine (K-36, K-136) dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), dan harga energi proses kedua engine (K-28, K-128).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan kedua engine (K-33, K-133, K-52), dan biaya per shift tambahan kedua engine (K-22a, K-122a).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga jual per m² dan per buah (K-10, K-110), harga ikutan dan harga bersih produk KW (K-15, K-115), harga pesanan, ongkos angkut, dan potongan lot bahan kedua engine (K-25, K-125), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:\n- SKEN_VOL: volume jual kedua engine semua kanal, termasuk kanal transfer (K-10, K-110);\n- SKEN_HARGA: harga jual daftar kedua engine (K-10, K-110) dan harga ikutan E3, baik untuk pendapatan ikutan maupun nilai realisasi netonya (K-15, K-23a); harga bersih produk KW E2 **tidak** dikali skenario harga (K-115);\n- SKEN_BAHAN: harga bahan kedua engine (K-25, K-125);\n- SKEN_ENERGI: harga energi proses kedua engine (K-28, K-128) dan pool listrik pabrik kedua engine, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a, K-129, K-129a);\n- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan kedua engine (K-51, K-33, K-133, K-22a, K-122a).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kedua engine) dikonversi dengan kurs bulan itu; di masukan ini harga USD kosong.')
g('[SESUAIKAN] Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS',
  'Input: L1.1.KURS, L2.E2.HARGA_USD, L2.E3.HARGA_USD, L1.12.PORSI_VALAS')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read().rstrip('\n') + '\n\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Unit terjual per kanal (K-140: volume jual E3 dalam m² + volume jual E2 dalam buah, dijumlah apa adanya, sebelum retur dan termasuk kanal transfer) × ongkos kirim per unit kanal itu. Di masukan ini kanal transfer tidak punya ongkos kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar',
  '**K-41† Komisi.** Pendapatan neto kanal kedua engine **sebelum** eliminasi internal (K-14, K-114, K-142) × persen komisi kanal itu. Penjualan ikutan dan produk KW tidak dikenai komisi. Di masukan ini hanya kanal toko bangunan dan distributor yang berkomisi (1,5%). Komisi ini dibayar')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:\n- pengiriman (K-40), komisi (K-41), promosi, dan listing;\n- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;\n- beban kerugian piutang (K-90);\n- beban penjualan engine (K-143): beban olah dan jual ikutan E3 (K-15); beban penjualan khusus per kanal kedua engine kosong.\n\nBeban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya tarik dan musnah retur.')
# G
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-15). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok:\n- LANGSUNG: operator kedua lini, dipikul kedua engine (K-141);\n- TIDAK_LANGSUNG: supervisor dan pekerja tidak langsung pabrik, dipikul kedua engine;\n- STAF_PABRIK: staf teknik dan mutu pabrik, dipikul kedua engine;\n- JUAL;\n- UMUM.\n\nJumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-15). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\n[SESUAIKAN] Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah empat angka:\n1. upah harian dan borongan engine E3 (K-33 butir 1);\n2. biaya shift tambahan E3 (K-22a);\n3. upah harian dan borongan engine E2 (K-133 butir 1);\n4. biaya shift tambahan E2 (K-122a).\n\nAngka 1 dan 3 masing-masing = (jam orang di tahap atau stasiun berbasis JAM × tarif jam harian + m² atau buah **keluar** tahap atau stasiun berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Tahap atau stasiun berbasis BULANAN tidak menimbulkan upah harian; operatornya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" tiap engine tidak memuat biaya shift.\n\nUpah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): E3 lewat K-33 butir 2, E2 lewat K-133.\nInput: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55† BPJS')
g('Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).',
  'Iuran atas pekerja harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52, termasuk biaya shift kedua engine; hanya LANGSUNG) bulan itu)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-141). Tujuannya:\n- LANGSUNG: 60% ke upah langsung produk ubin (K-33 butir 2), 40% ke upah langsung produk sanitasi (K-133);\n- TIDAK_LANGSUNG: ke pool 1 E3 dan pool 1 E2 (K-29, K-129);\n- STAF_PABRIK: ke pool 2 E3 dan pool 2 E2;')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (lini press dan kiln; kiln sanitasi baru mulai Februari): dibagi ke pool 3 E3 (60%) dan pool 3 E2 (40%) (K-141), lalu ke biaya produk (sebagian melekat di persediaan), beban pokok, atau beban kapasitas menganggur;')
# J
g('**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.',
  '**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa gudang barang jadi mulai Februari, 45 juta per bulan untuk 24 bulan dengan diskonto 12% setahun, dan sebelum bulan mulai tidak ada pembayaran.')
g('- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.',
  '- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Gudang barang jadi bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-141).')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di masukan ini). Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.\n\n**Overhead tunai engine** = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses, untuk E3 (K-29, K-29a, K-28) dan E2 (K-129, K-129a, K-128).\n\nYang **tidak** masuk dasar akrual: pembelian bahan, beban olah dan jual ikutan, upah, dan biaya shift. Akrual tanpa PPN.')
g('**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.',
  '**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Kanal `transfer ke lini sanitasi` berporsi internal 1, jadi dasarnya nol.\n\nPPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + pendapatan sampingan (penjualan ikutan E3, K-15, dan penjualan KW E2, K-115; seluruhnya kena PPN)) × tarif PPN. Di masukan ini ketiga kanal berporsi kena PPN 1. Hasil pelepasan aset tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:\n- pembelian bersih: pembelian bahan E3 (K-26) + pembelian bahan E2 (K-126) − penjualan internal (K-142);\n- dasar pembelian non-bahan;\n- belanja modal register aset (K-61).\n\nDasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (beban olah dan jual ikutan, K-44).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah, biaya shift, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Kanal transfer tidak menimbulkan piutang (dasar nol; hari piutang dan persen cadangan kanal itu juga kosong). Piutang termasuk PPN; penjualan ikutan dan produk KW tidak menimbulkan piutang.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91† Utang usaha bahan.** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan E3 + pembelian bahan E2 − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Dasar pembelian non-bahan memuat beban olah dan jual ikutan (K-81). Belanja modal tidak menimbulkan utang.')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi kedua engine (K-27, K-34, K-35, K-127, K-134, K-135) + persediaan ikutan (K-23b) + pita dan pungutan melekat (nol) − cadangan penurunan nilai dan cadangan usang (nol).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-15; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-15; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17, K-117) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).\n\n**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17, K-117). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- Pendapatan bersih (K-16)', '- Pendapatan bersih (K-142: jumlah pendapatan neto kedua engine + penjualan ikutan dan KW − penjualan internal)')
g('- − Beban pokok penjualan (K-37)', '- − Beban pokok penjualan (K-142: beban pokok E3 + beban pokok E2 − penjualan internal)')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset tetap engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine dan ikutan, piutang neto, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n') + 1, '| bertanda †:', t.count('† '))
