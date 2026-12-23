"""Menyusun KEBIJAKAN.md PRD-59 dari kerangka penyiap (salinan di KEBIJAKAN-kerangka-asli.md) + bagian_BE.md + bagian_OP.md.
Tiap penggantian harus kena tepat sekali. Pola: PRD-10/tertutup/bangun_kebijakan.py (registry L1, E3, E4, dan L2-IF paket ini sama persis
dengan PRD-08, PRD-09, dan PRD-10; kerangka penyiap sama kecuali kode paket). Kalimat lapis umum yang memuat angka, nama, atau blok khusus
PRD-10 ditulis ulang untuk PRD-59 dan diperiksa dengan periksa_lapis_umum.py terhadap keluaran mesin lama /tmp/p59."""
D = '/home/claude/backtest/PRD-59/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1): G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-59\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-59 (hutan tanaman industri dengan pembibitan dan pabrik chip)\n')
g('Paket: lapis 1 umum, engine E3, E4, lapis khusus PRD-59.',
  'Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-59.\n'
  '- **E4 (kebun):** kohort tanaman (blok tanam muda, menengah, dan siap tebang) dalam pohon; tanam dan sulam, afkir bibit saat tanam, kematian, penjarangan, dan tebang; biaya dikapitalisasi penuh ke aset biologis; blok menengah dan siap tebang diukur pada nilai wajar; persediaan kayu bulat (m3); kayu dijual ke pabrik chip sendiri pada harga pokok dan ke pembeli log; kayu jarangan dijual sebagai produk sampingan.\n'
  '- **E3 (pabrik):** pembibitan (bibit siap tanam, hanya dijual ke kebun sendiri pada biaya bulan lalu) dan pengolahan log menjadi chip kayu (ton kering) dengan produk ikutan kulit kayu; shift tambahan pengolahan log; pungutan hasil hutan atas kayu tebang; jalan hutan sebagai aset tetap yang dikelola engine.\n')
g('Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.',
  'Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; kebijakan ini menerangkan cara menghitung dari masukan itu.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E3, E4 dan PRD-59.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-08, PRD-09, dan PRD-10 (lapis umum dan antarmuka kedua engine sama persis). Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-59, dengan subjudul per engine: pabrik (E3) bernomor K-10 sampai K-38, kebun (E4) bernomor K-110 sampai K-137, dan aliran antar-engine K-140 sampai K-143. Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:\n'
  '- bibit siap tanam: batang; chip kayu dan kulit kayu: **ton kering**;\n'
  '- kayu bulat (hasil tebang, persediaan kebun, bahan pabrik) dan jasa angkut dan penimbunan: **m3**;\n'
  '- media tanam, bahan penolong, pupuk, herbisida dan pestisida: satuan masing-masing; energi: kWh;\n'
  '- populasi kebun: **pohon**; pohon-hari = pohon × hari; volume per pohon: m3 per pohon;\n'
  '- luas: hektare; jam untuk jam mesin dan jam orang.\n\n'
  'Satuan, pohon, m3, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga bibit, harga wajar, dan tarif adalah harga **tanpa PPN**.')
g('**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  '**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi pabrik (K-36), varians biaya kohort kebun (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool pabrik (K-29, K-29a), harga energi proses (K-28), serta dasar pool tunai dan tarif pool kebun (K-129, K-129a).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (kedua engine), biaya dasar shift tambahan pabrik (K-22a), dan tarif borongan per pohon-hari kebun (K-123a, K-133).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu):\n'
  '  - harga jual chip, kayu bulat, kayu jarangan, dan produk ikutan;\n'
  '  - harga bahan pabrik (media tanam, jasa angkut dan penimbunan, bahan penolong) dan persen refaksi;\n'
  '  - harga pupuk, herbisida dan pestisida, dan bibit;\n'
  '  - harga wajar per m3 dan persen biaya untuk menjual, tarif pungutan hasil hutan, belanja jalan hutan;\n'
  '  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:\n'
  '- SKEN_VOL: volume jual chip (K-10) dan hasil berulang kebun (tidak dipakai). Volume jual bibit dinetralkan sehingga tetap = pohon masuk kebun (K-10). M3 tebang tidak ikut, dan kuantitas transfer kayu tidak menyesuaikan sendiri (K-142);\n'
  '- SKEN_HARGA: harga jual chip, produk ikutan, kayu bulat ke pembeli log, dan kayu jarangan. Harga transfer kayu dan harga bibit dinetralkan sehingga tetap = harga pokok per m3 kebun dan biaya per bibit bulan lalu (K-10, K-111). Harga wajar tidak ikut;\n'
  '- SKEN_BAHAN: harga bahan pabrik (K-25; untuk kayu bulat kebun sendiri dinetralkan) dan harga pupuk dan herbisida (K-126). Harga bibit tidak ikut;\n'
  '- SKEN_ENERGI: harga energi proses (K-28), pool listrik pabrik bagian dasar dan bagian bertarif (K-29, K-29a), dan pool listrik dan air kebun bagian dasar dan bagian bertarif (K-129, K-129a);\n'
  '- SKEN_UPAH: dasar upah bulanan, tarif jam harian, biaya shift tambahan pabrik, dan upah harian dan borongan kebun (K-51, K-22a, K-33, K-133).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (pabrik dan kebun) dikonversi dengan kurs bulan itu; di paket ini keduanya kosong.')
g('Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS',
  'Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read().rstrip('\n') + '\n\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Volume terjual per kanal (K-140) × ongkos kirim per satuan kanal itu:\n'
  '- kanal pabrik: volume jual (sesudah skenario volume, sebelum retur): bibit dalam batang, chip dalam ton;\n'
  '- kanal kebun: volume jual kayu bulat (m3).\n\n'
  'Di masukan ini ongkos kirim hanya diisi untuk `pabrik pulp dan pembeli chip` (per ton chip) dan `pembeli log pihak ketiga` (per m3); kedua kanal internal tanpa ongkos kirim. Penjualan produk ikutan dan kayu jarangan tidak menimbulkan ongkos kirim. Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar',
  '**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-113, K-142) × persen komisi kanal itu. Di masukan ini komisi hanya diisi untuk `pembeli log pihak ketiga`. Komisi dibayar')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:\n'
  '- pengiriman (K-40), komisi (K-41), promosi, dan listing;\n'
  '- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL (truk pengangkut chip sampai dilepas, K-63);\n'
  '- beban kerugian piutang (K-90);\n'
  '- beban penjualan engine (K-143): beban olah dan jual produk ikutan pabrik (K-15) + beban penjualan khusus pabrik dan kebun (kosong).\n\n'
  'Beban penjualan engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.')
# G
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-59). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok:\n'
  '- LANGSUNG: operator pembibitan dan pabrik chip serta pekerja kebun bulanan, dipikul kedua engine (K-141);\n'
  '- TIDAK_LANGSUNG: mandor, supervisor, dan administrasi operasi, dipikul kedua engine;\n'
  '- STAF_PABRIK: staf teknik pabrik dan kebun, dipikul kedua engine;\n'
  '- JUAL;\n- UMUM.\n\n'
  'Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-59). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator pabrik (termasuk shift dibuka, K-22a), kebutuhan pekerja kebun, dan jumlah pekerja harian hanya dipakai cek jumlah orang (memo).')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan berasal dari kedua engine. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga bagian:\n'
  '1. upah harian pabrik (K-33): jam orang di tahap berbasis JAM (pengolahan log) × tarif jam harian × indeks upah × (1 + skenario upah). Tahap BULANAN (pembibitan) tidak menimbulkan upah harian, dan tidak ada tahap BORONG;\n'
  '2. biaya shift tambahan pabrik (K-22a): shift dibuka × biaya dasar per shift × indeks upah × (1 + skenario upah). Di masukan ini hanya terisi di Maret;\n'
  '3. upah harian dan borongan kebun (K-133): (jam kurang semua hamparan × tarif jam harian + pohon-hari terisi per hamparan × tarif borongan per pohon-hari hamparan itu) × indeks upah × (1 + skenario upah).\n\n'
  'Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): 15% ke pabrik dan 85% ke kebun, apa pun asal engine-nya.\n'
  'Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN; biaya shift: K-22a; tarif borongan kebun: K-123a; tarif borongan pabrik (kosong): K-17.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55† BPJS')
g('Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).',
  'Iuran atas pekerja harian, borongan kebun, dan biaya shift tambahan tidak dihitung (lingkup model).')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan kelompok itu bulan itu (K-52, termasuk biaya shift; hanya LANGSUNG))')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-141). Tujuannya:\n'
  '- LANGSUNG: bagian pabrik ke upah langsung per produk (K-33), bagian kebun ke upah langsung per kohort (K-133);\n'
  '- TIDAK_LANGSUNG: ke pool 1 pabrik (K-29) dan pool 1 kebun (K-129);\n'
  '- STAF_PABRIK: ke pool 2 pabrik dan pool 2 kebun;')
# I
g('**K-61 Belanja modal dan aset dalam penyelesaian.**', '**K-61† Belanja modal dan aset dalam penyelesaian.**')
g('Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.',
  'Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini alat berat kebun baru dibangun Januari–Februari dan siap pakai Februari. Belanja jalan hutan **bukan** belanja register ini; jalan hutan dikelola engine pabrik (K-17b), tetapi diperlakukan sama: tunai, tanpa utang, kena PPN masukan, dan masuk arus kas investasi.')
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (mesin chipper dan konveyor, bangunan pembibitan dan pabrik chip, alat berat kebun baru): dibagi ke pool 3 pabrik dan pool 3 kebun menurut porsi biaya bersama (K-141). Bagian pabrik lalu ke biaya produk atau beban kapasitas menganggur; bagian kebun ke biaya kohort, lalu ke aset biologis;')
g('Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)',
  'Aset biologis kebun (K-135) dan jalan hutan (K-17b) bukan bagian register ini.\nInput: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)')
# J
g('**K-64 Sewa (PSAK 116).**', '**K-64† Sewa (PSAK 116).**')
g('Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.',
  'Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai. Penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa, mulai bulan mulai sewa. Lapangan penimbunan sewaan mulai Februari dan bertujuan PABRIK, jadi penyusutannya ikut dibagi ke kedua engine (K-141). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong). Cicilan tidak melebihi sisa saldo pembuka, sehingga berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.\n\n'
  '**Overhead tunai engine** terdiri atas:\n'
  '- pabrik: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);\n'
  '- kebun: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-129, K-129a).\n\n'
  'Yang **tidak** masuk dasar akrual: pembelian bahan, pupuk, herbisida, dan bibit, upah dan biaya shift, beban olah dan jual produk ikutan, pungutan hasil hutan (K-17a), dan belanja serta deplesi jalan hutan (K-17b). Akrual tanpa PPN.')
g('**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.',
  '**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu):\n'
  '- kanal pabrik: pendapatan neto (K-14); kanal `kebun tanam sendiri` berdasar nol;\n'
  '- kanal kebun: pendapatan neto (K-113); kanal `pabrik chip sendiri` berdasar nol.\n\n'
  'PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan produk sampingan (produk ikutan pabrik, K-15, dan kayu jarangan kebun, K-114), seluruhnya kena PPN) × tarif PPN. Di masukan ini porsi kena PPN: `pabrik pulp dan pembeli chip` 1, `pembeli log pihak ketiga` 1; kedua kanal internal kosong. Hasil pelepasan aset tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:\n'
  '- pembelian engine bersih = pembelian bahan pabrik (K-26, termasuk kayu bulat kebun sendiri) + pembelian pupuk dan herbisida (K-126) + pembelian bibit (K-128) − penjualan internal pabrik dan kebun (K-142). Karena pembelian kayu bulat kebun sendiri = penjualan internal kebun dan pembelian bibit = penjualan internal pabrik, angka ini = pembelian media tanam, jasa angkut dan penimbunan, dan bahan penolong + pembelian pupuk dan herbisida;\n'
  '- dasar pembelian non-bahan;\n'
  '- belanja modal register aset (K-61) + belanja jalan hutan (K-17b) + pembayaran hak ambil-atau-bayar bahan (nol, K-17).\n\n'
  'Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (K-44).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka,',
  'Tidak masuk dasar PPN masukan: gaji, upah harian dan borongan, biaya shift, BPJS, komisi, pungutan hasil hutan, deplesi jalan hutan, biaya dibayar di muka,')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo Februari negatif (angsuran PPh 25 bulan itu melebihi saldo awal ditambah beban pajak kini bulan itu). Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan = pendapatan neto kanal × (1 − porsi penjualan internal), jadi kedua kanal internal (`kebun tanam sendiri`, `pabrik chip sendiri`) tidak berpiutang (K-14, K-113). Piutang termasuk PPN; penjualan produk sampingan tidak menimbulkan piutang.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan pabrik + pembelian pupuk, herbisida, dan bibit kebun − kedua penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Pembelian kayu bulat kebun sendiri dan bibit tidak menimbulkan utang karena tereliminasi.')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Belanja modal, termasuk belanja jalan hutan, tidak menimbulkan utang. Dasar ini memuat overhead tunai kedua engine dan beban olah dan jual produk ikutan, tetapi tidak memuat pungutan hasil hutan (utangnya tersendiri, K-17a).')
g('**K-93 Uang muka.**', '**K-93 Uang muka.** (Di masukan ini keduanya kosong.)')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan pabrik (K-27) + barang dalam proses (K-34) + barang jadi bibit dan chip (K-35) + produk ikutan (K-23b) + pita dan cukai (nol) − cadangan penurunan nilai (nol) + saldo pupuk dan herbisida (K-127) + persediaan kayu bulat kebun (K-136b). Aset biologis **bukan** bagian persediaan (K-95).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-59; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-59; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).\n\n'
  '**Aset operasi lain engine** = aset biologis kebun semua kohort (biaya akumulasi K-135 + penyesuaian nilai wajar K-135a) + aset kontrak pabrik (nol) + hak ambil-atau-bayar bahan pabrik (nol, K-17).\n\n'
  '**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Jalan hutan (K-17b) juga tidak masuk pos ini.')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine. Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.\n\n'
  '**Liabilitas operasi lain engine** = utang pungutan hasil hutan (K-17a) + utang plasma kebun, provisi engine, liabilitas kontrak, cukai, dan jaminan pabrik (semuanya nol).')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- Pendapatan bersih (K-16)', '- Pendapatan bersih (K-142: pendapatan neto kedua engine + penjualan produk sampingan − penjualan internal bibit dan kayu)')
g('- − Beban pokok penjualan (K-37)', '- − Beban pokok penjualan (K-142: beban pokok pabrik K-37 + beban pokok kebun K-137 − penjualan internal bibit dan kayu)')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum + laba rugi lain engine (keuntungan nilai wajar aset biologis K-135a, dan jaminan hangus pabrik, nol, K-143)')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan.',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi jalan hutan (K-17b). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang dipikul kebun dan masih melekat di aset biologis, persediaan kayu, barang dalam proses, atau barang jadi. Amortisasi aset biologis (nol di sini) dan biaya pohon mati, dijarangkan, atau ditebang **bukan** penyusutan dan tidak masuk angka ini.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n'
  '- Jumlah aset = kas + aset modal kerja (K-95, termasuk aset biologis) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap yang dikelola engine (saldo jalan hutan, K-17b) + investasi dan kas dibatasi engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).\n'
  '- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine, aset biologis termasuk penyesuaian nilai wajar, piutang neto, dan biaya dibayar di muka)')
g('  - \\+ kenaikan liabilitas modal kerja (K-96)\n', '  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda serta utang pungutan hasil hutan)\n')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan belanja jalan hutan), pembayaran biaya dibayar di muka, dan pembayaran pungutan hasil hutan berada di operasi. Keuntungan nilai wajar tidak punya baris penyesuaian sendiri: ia nonkas dan ternetralkan lewat kenaikan aset biologis di aset modal kerja.')
g('- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '- **Investasi** = hasil pelepasan aset tetap − belanja modal register (tanpa PPN) − belanja jalan hutan (K-17b, tanpa PPN).')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n') + 1, '| bertanda †:', t.count('† '))
