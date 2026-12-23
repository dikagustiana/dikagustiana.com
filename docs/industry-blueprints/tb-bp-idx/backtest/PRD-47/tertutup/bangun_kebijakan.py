"""Menyusun KEBIJAKAN.md PRD-47 dari kerangka penyiap (salinan di KEBIJAKAN-kerangka-asli.md) + bagian_BE.md + bagian_OP.md.
Tiap penggantian harus kena tepat sekali. Pola: PRD-04/tertutup/bangun_kebijakan.py (registry L1 paket ini sama persis dengan L1
PRD-04, PRD-24, OPS-46; kerangka penyiap sama selain kode paket); kalimat engine diganti untuk E2 (plant) + E7 (kontrak pasang)."""
D = '/home/claude/backtest/PRD-47/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1): G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-47\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-47 (plant beton siap pakai dan precast dengan kontrak pasang sendiri)\n')
g('Paket: lapis 1 umum, engine E2, E7, lapis khusus PRD-47.',
  'Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-47.\n'
  '- **E2 (plant, resep dan stasiun):** beton siap pakai mutu rendah dan mutu tinggi (m3), precast struktur dan precast pelat dan dinding (unit); stasiun batching, pencetakan precast, curing dan finishing; rute produk (beton siap pakai hanya batching); reject per stasiun; shift tambahan di pencetakan; pool overhead dengan tarif mengikuti kegiatan; penghapusan di yard; biaya kirim per kanal sebagai beban penjualan engine.\n'
  '- **E7 (kontrak pasang, persentase penyelesaian):** kontrak precast gedung (nilai langsung, serah terima Maret) dan kontrak precast infrastruktur (RAB, ditandatangani Februari); item ereksi struktur, ereksi pelat dan dinding, sambungan dan grouting; uang muka, termin, retensi; subkon, sewa crane, mobilisasi; pool lapangan dengan tarif mengikuti kegiatan.\n'
  '- **Aliran antar-engine:** semua elemen yang dipasang kontrak dipasok plant pada biaya per unit plant dan dieliminasi; biaya SDM pabrik dan penyusutan bertujuan PABRIK dibagi 70% plant, 30% kontrak.\n')
g('Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E2, E7 dan PRD-47.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-47, dengan subjudul per engine: plant (E2) memakai nomor K-10 sampai K-38, kontrak pasang (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Kata "kanal" di lapis umum berarti salah satu dari lima kanal paket (K-140): tiga kanal plant dan dua kelas pemilik kontrak.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk plant: **m3** untuk beton siap pakai dan **unit elemen** untuk precast; jumlah lintas produk (mis. volume produksi untuk pool mutu, K-29) menjumlahkan m3 dan unit apa adanya. Bahan plant: ton semen, m3 agregat, satuan admixture dan air, kg besi tulangan. Kontrak: item pekerjaan dalam satuannya sendiri, elemen dalam unit, grout dalam satuan. Jam berarti jam mesin, jam sumber daya, atau jam orang menurut konteks.\n\n'
  'Unit, satuan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan plant yang dibulatkan ke atas (K-22a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, nilai kontrak, termin, harga subkon, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.')
g('**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  '**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi plant (K-36), varians biaya kontrak (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), dan harga energi proses plant (K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan kedua engine (K-33, K-128, K-52), dan biaya per shift tambahan plant (K-22a).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga jual plant termasuk harga transfer (K-10a), harga beli bahan plant (K-26), harga beli material kontrak (K-121), biaya kirim plant per unit (K-18), anggaran kontrak (harga acuan grout, upah dan alat rencana, overhead lapangan; K-110), nilai kontrak langsung, harga subkon, tarif sewa alat, mobilisasi dan demobilisasi, biaya perbaikan, nilai tender, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:\n'
  '- SKEN_VOL: volume jual plant kanal ready mix dan precast putus (K-10) dan bagian volume terpasang kontrak yang berasal dari porsi pasang bulanan, tidak termasuk VO (K-113). Volume pasokan plant mengikuti pemakaian elemen kontrak, sehingga tidak dikalikan dua kali (K-10);\n'
  '- SKEN_HARGA: harga jual plant ketiga kanal, termasuk harga transfer (K-10a), dan nilai RAB kontrak (K-111);\n'
  '- SKEN_BAHAN: harga beli bahan plant (K-26) dan harga beli material kontrak termasuk elemen (K-121); bukan harga acuan anggaran;\n'
  '- SKEN_ENERGI: energi proses plant (K-28), pool listrik plant umum (K-29, K-29a), dan pool utilitas lapangan kontrak (K-129, K-129a), bagian dasar dan bagian mengikuti kegiatan;\n'
  '- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan kedua engine, dan biaya shift plant (K-51, K-33, K-128, K-22a).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dan material dalam USD (kedua engine) dikonversi dengan kurs bulan itu; di masukan ini harga USD kosong.')
g('[SESUAIKAN] Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS',
  'Input: L1.1.KURS, L2.E2.HARGA_USD, L2.E7.HARGA_USD, L1.12.PORSI_VALAS')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read().rstrip('\n') + '\n\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman lapis umum.** Volume jual per kanal (K-144: volume jual plant; kontrak tidak punya volume jual) × ongkos kirim per unit lapis umum kanal itu. Ongkos kirim lapis umum kosong di kelima kanal, jadi pengiriman lapis umum **nol**; biaya kirim plant dihitung di engine (K-18) supaya tidak ganda. Bila diisi: tidak diindeks, kena PPN masukan, dan masuk utang lain-lain.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar',
  '**K-41† Komisi.** Pendapatan neto kanal **sebelum** eliminasi internal (kanal plant: K-14; kelas pemilik: pendapatan menurut progres K-116, ikut negatif bila negatif) × persen komisi kanal itu. Di masukan ini hanya kanal `penjualan precast putus` yang berkomisi (1%). Komisi ini dibayar')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:\n'
  '- pengiriman lapis umum (nol, K-40), komisi (K-41), promosi, dan listing;\n'
  '- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;\n'
  '- beban kerugian piutang (K-90);\n'
  '- beban penjualan engine (K-144): biaya kirim plant (K-18) + beban tender dan jaminan kontrak (K-118).\n\n'
  'Beban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya tarik dan musnah retur.')
# G
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-47). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok:\n'
  '- LANGSUNG: operator plant dan kru ereksi kontrak bergaji bulanan, dipikul kedua engine (K-143);\n'
  '- TIDAK_LANGSUNG: supervisor plant dan mandor lapangan, dipikul kedua engine;\n'
  '- STAF_PABRIK: staf teknik, mutu, dan proyek, dipikul kedua engine;\n'
  '- JUAL;\n'
  '- UMUM.\n\n'
  'Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-47). Kebutuhan operator plant dan kebutuhan tenaga lapangan kontrak tidak mengubah jumlah orang. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\n[SESUAIKAN] Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga angka:\n'
  '1. upah harian dan borongan plant (K-33 butir 1): jam orang stasiun JAM × tarif jam harian + unit **keluar** stasiun BORONG × tarif borongan stasiun, × indeks upah × (1 + skenario upah);\n'
  '2. biaya shift tambahan plant (K-22a);\n'
  '3. upah harian dan borongan kontrak (K-128): jam orang item JAM × tarif jam harian + volume dikerjakan sendiri item BORONG × tarif borongan item, × indeks upah × (1 + skenario upah).\n\n'
  'Stasiun atau item berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" plant tidak memuat biaya shift; biaya shift baru ditambahkan di angka yang dikirim plant ke lapis umum (K-38).\n\n'
  'Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-143): plant lewat K-33, kontrak lewat K-133.\n'
  'Input: L3.PRD47.BASIS_UPAH, L2.E2.TARIF_BORONG, L2.E7.BASIS_UPAH, L2.E7.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55† BPJS')
g('Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).',
  'Iuran atas pekerja harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52, termasuk biaya shift plant dan upah harian kontrak; hanya LANGSUNG) bulan itu)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-143). Tujuannya:\n'
  '- LANGSUNG: 70% ke upah langsung produk plant (K-33), 30% ke upah langsung kontrak (K-133);\n'
  '- TIDAK_LANGSUNG: ke pool 1 plant dan pool 1 kontrak (K-29, K-129);\n'
  '- STAF_PABRIK: ke pool 2 plant dan pool 2 kontrak;')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (batching plant dan cetakan, truk mixer dan pompa, crane ereksi baru mulai Februari, kendaraan operasional lapangan yang sudah habis disusutkan): dibagi ke pool 3 plant (70%) dan pool 3 kontrak (30%) (K-143); bagian plant ke biaya produk (sebagian melekat di persediaan) atau beban kapasitas menganggur, bagian kontrak ke biaya kontrak atau beban kapasitas menganggur kontrak;')
# J
g('**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.',
  '**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa lahan yard mulai Februari, 30 juta per bulan untuk 24 bulan dengan diskonto 12% setahun, dan sebelum bulan mulai tidak ada pembayaran.')
g('- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.',
  '- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Lahan yard bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-143).')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila sisa masa itu diisi, atau ÷ masa manfaat yang diisi bila tidak. Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan. Di masukan ini sisa masa saldo awal 3 bulan (saldo pembuka 12 juta, jadi 4 juta per bulan Januari sampai Maret) dan pembayaran Januari 36 juta bermasa 12 bulan (3 juta per bulan).\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.\n\n'
  '**Overhead tunai engine:** plant = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses (K-29, K-29a, K-28); kontrak = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) (K-129, K-129a).\n\n'
  'Yang **tidak** masuk dasar akrual: pembelian bahan dan material, subkon, sewa alat, mobilisasi dan demobilisasi, biaya perbaikan, biaya kirim plant, beban tender, upah, dan biaya shift. Akrual tanpa PPN.')
g('**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.',
  '**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Dasar per kanal:\n'
  '- kanal plant: pendapatan neto kanal × (1 − porsi penjualan internal kanal itu) (K-14), terutang pada bulan penjualan; kanal pasokan nol;\n'
  '- kelas pemilik: jumlah atas kontrak milik kelas itu dari (uang muka diterima + termin bruto − pelunasan uang muka) (K-119), terutang saat uang muka diterima dan termin ditagih, **bukan** saat pendapatan diakui. Retensi ditahan tidak mengurangi dasar dan retensi ditagih tidak menambahnya.\n\n'
  'PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN (+ penjualan produk sampingan, nol). Di masukan ini kelima kanal berporsi kena PPN 1. Hasil pelepasan aset tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:\n'
  '- pembelian bersih: pembelian bahan plant (K-26) + pembelian kontrak (nilai material diterima termasuk elemen, K-121, + biaya subkon dan sewa alat, K-124, K-125) − penjualan internal (K-142);\n'
  '- dasar pembelian non-bahan;\n'
  '- belanja modal register aset (K-61).\n\n'
  'Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan engine (biaya kirim plant K-18 + beban tender K-118).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah (termasuk upah harian dan borongan kedua engine), biaya shift, BPJS, komisi, mobilisasi dan demobilisasi, biaya perbaikan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldo Maret negatif (−4 juta).')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal:\n'
  '- kanal plant: pendapatan neto kanal × (1 − porsi penjualan internal) (K-14); kanal pasokan nol;\n'
  '- kelas pemilik: dasar piutang kontrak milik kelas itu (K-119: termin neto + retensi ditagih), **bukan** pendapatan. Seluruh dasar, termasuk retensi ditagih, dikalikan (1 + porsi kena PPN × tarif PPN).\n\n'
  'Saldo dihitung ulang tiap bulan, jadi kelas pemilik tanpa termin bulan itu bersaldo nol (pemilik pemerintah di Januari dan Februari).')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91† Utang usaha (bahan, material, subkon, sewa alat).** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan plant + pembelian kontrak − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Dasar pembelian non-bahan memuat biaya kirim plant dan beban tender (K-81). Belanja modal tidak menimbulkan utang. Mobilisasi dan demobilisasi serta biaya perbaikan dibayar tunai bulan itu, tanpa utang.')
g('Uang muka pelanggan tidak dikenai PPN dalam model.',
  'Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kontrak dihitung di K-119, bukan di sini; uang muka pelanggan lapis umum kosong supaya tidak ganda.')
g('**K-93 Uang muka.**', '**K-93† Uang muka.**')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi plant (K-27, K-34, K-35) + saldo material kontrak (K-122) − cadangan material usang (K-123) + pita dan pungutan melekat plant (nol) − cadangan penurunan nilai dan cadangan usang plant (nol). Pekerjaan kontrak yang sudah diakui pendapatannya tetapi belum ditagih adalah aset kontrak (K-119a), bukan persediaan.')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-47; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-47; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-119a, + piutang retensi, K-119, semua kontrak; plant nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).\n\n'
  '**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha (K-91) + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (liabilitas kontrak, K-119a, + saldo uang muka kontrak, K-119, + provisi pemeliharaan, K-119b, + provisi kerugian kontrak, K-119c, semua kontrak; plant nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- Pendapatan bersih (K-16)', '- Pendapatan bersih (K-142: pendapatan neto plant semua kanal + pendapatan kontrak − penjualan internal)')
g('- − Beban pokok penjualan (K-37)', '- − Beban pokok penjualan (K-142: beban pokok plant K-37 + beban pokok kontrak K-137 − penjualan internal)')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset tetap engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan plant dan material kontrak, piutang neto, aset kontrak, piutang retensi, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak, uang muka kontrak, provisi pemeliharaan, provisi kerugian kontrak, dan perubahan saldo PPN dan utang PPh bertanda)')
g('Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.',
  'Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak yang diterima, biaya perbaikan, dan pembayaran biaya dibayar di muka berada di operasi.')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n') + 1, '| bertanda †:', t.count('† '))
