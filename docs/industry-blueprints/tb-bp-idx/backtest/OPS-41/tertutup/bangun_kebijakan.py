"""Menyusun KEBIJAKAN.md OPS-41 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/OPS-41/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-41\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-41 (sewa kendaraan penumpang: kontrak korporat, sewa harian, sewa dengan sopir, dan shuttle karyawan)\n')
g('Paket: lapis 1 umum, engine E6, lapis khusus OPS-41.',
  'Paket: lapis 1 umum, engine E6 (armada dan trip: unit armada, hari siap, layanan, dan biaya operasi per kelas unit), lapis khusus OPS-41.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E6 dan OPS-41.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E6 dan OPS-41. Kata "kanal" di lapis umum berarti jenis sewa; "unit terjual" berarti hari sewa.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah hari sewa (satu unit tersewa satu hari); jumlah unit armada, hari sewa, dan km boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif sewa, harga input operasi, harga unit, dan tarif jasa adalah harga **tanpa PPN**.')
g('Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.', 'Varians beban pokok dan semua pembanding aktual bernilai nol pada bulan BP.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool armada tunai dasar dan tarif pool (K-29, K-29a), premi asuransi per unit (K-29), uang jalan, biaya rute, dan biaya penanganan (K-24), serta servis per km dan per unit (K-26).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan premi awak per hari sewa (K-52).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): tarif sewa, tambahan tarif, tarif jam lewat, harga bahan bakar, ban, dan pelumas, tarif pihak ketiga, biaya perbaikan kerusakan, beban penjualan khusus engine, harga beli dan harga jual lepas unit, pengeluaran perawatan besar, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume hari sewa (SKEN_VOL, K-12); tarif sewa dasar saja, tidak termasuk tambahan tarif dan waktu lewat (SKEN_HARGA, K-13); harga input operasi, yaitu bagian harga yang tidak mengikuti energi (SKEN_BAHAN) dan bagian yang mengikuti energi (SKEN_ENERGI), keduanya di K-22; utilitas pool, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan premi awak (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga input operasi dalam USD dikonversi dengan kurs bulan itu; di OPS-41 tidak ada pembelian valas (K-17).')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read())
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40† Pengiriman.** Volume (hari sewa, K-12 butir 5) per jenis sewa × ongkos kirim per hari sewa jenis sewa itu (mis. antar-jemput unit). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.')
g('**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu.', '**K-41 Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-18, jumlah semua jenis sewa). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-41). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  '**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (sopir dan awak), TIDAK_LANGSUNG, STAF_PABRIK (staf armada, pool, dan bengkel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-41). Jumlah sopir diisi sebagai jumlah orang kelompok LANGSUNG; kebutuhan awak (K-11) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E6.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E6.TARIF_BORONG.',
  '**K-52† Upah harian dan premi awak.** Hanya untuk kelompok LANGSUNG. Jam awak harian total = jumlah atas kelas dan jenis sewa dari (volume armada sendiri, K-12 butir 6 × jam awak harian per hari sewa). Upah harian dan premi = (jam awak harian total × tarif jam harian + jumlah atas kelas dan jenis sewa dari (volume armada sendiri × premi awak per hari sewa)) × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua kelas. Engine ini tidak punya basis upah per stasiun dan tidak punya biaya shift (K-11a).\nInput: L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E6.PREMI_LAYANAN.')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji', '**K-56 Utang gaji')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;\n- TIDAK_LANGSUNG ke pool 1 (K-29);\n- STAF_PABRIK ke pool 2 (K-29);')
# I
g('**K-62 Penyusutan.**', '**K-62† Penyusutan.**')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (unit armada lama, pool kendaraan, dan bengkel) ke pool penyusutan armada (pool 3, K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;')
g('Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)',
  'Unit baru kelolaan engine dan perawatan besar tidak dicatat di register ini (K-28, K-28a).\nInput: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)')
g('Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.',
  'Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Pelepasan di register ini tidak mengubah jumlah unit armada di K-10.')
# J
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool armada tunai (pool 4–9, bagian dasar dan bagian bertarif, K-29a) + servis dan suku cadang (K-26) + biaya rute dan penanganan (K-24) + sewa armada pihak ketiga (K-25) + biaya perbaikan kerusakan (K-27), semua kelas. **Uang jalan dan tol tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Pembelian input operasi, beban penjualan, dan pengeluaran aset kelolaan engine juga tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dipakai apa adanya dari masukan dan tidak dihitung ulang; bila saldo itu disusun dengan uang jalan di dalamnya, perubahan saldo Januari memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92).')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80† PPN keluaran.** Terutang pada bulan hari sewa terjadi. Dasar = pendapatan neto per jenis sewa (K-16: setelah potongan dan klaim pelanggan) × porsi kena PPN jenis sewa itu. PPN keluaran = dasar × tarif PPN. Klaim asuransi dan penyewa yang pulih (K-27) dan hasil pelepasan unit (K-28b, K-63) tidak dikenai PPN keluaran.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal register aset (K-61) + pengeluaran aset kelolaan engine (pengeluaran perawatan besar dan pembelian unit, K-28c). Pembelian input operasi = jumlah nilai pembelian semua input (K-22). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66, tanpa uang jalan dan tol) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.',
  'Tidak masuk dasar PPN masukan: uang jalan dan tol (K-24), gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.')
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
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis sewa = pendapatan neto jenis sewa bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu ×',
  '**K-91† Utang usaha (pembelian input operasi).** Saldo = pembelian input operasi bulan itu (K-22, K-81) ×')
g('**K-92 Utang lain-lain (opex).**', '**K-92† Utang lain-lain (opex).**')
g('Belanja modal tidak menimbulkan utang.', 'Belanja modal, pengeluaran aset kelolaan engine, serta uang jalan dan tol (K-24) tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan, sehingga kas Januari bisa memuat penyesuaian sekali (K-66).')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan input operasi (bahan bakar, ban, pelumas; K-23). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-41; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-41; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon sopir, K-24, dan saldo piutang klaim, K-27: klaim bulan itu ditambah klaim bulan lalu yang belum diterima) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.')
# N
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi + klaim asuransi dan penyewa yang pulih (K-27) + laba (rugi) pelepasan unit kelolaan engine (K-28b)')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan.',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset kelolaan engine (amortisasi perawatan besar, K-28, + penyusutan unit baru, K-28a), yaitu **seluruh** penyusutan yang terjadi bulan itu.')
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − laba pelepasan aset\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − laba (rugi) pelepasan aset register (K-63) dan pelepasan unit kelolaan engine (K-28b)\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, kasbon, piutang klaim, dan biaya dibayar di muka)')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas pengeluaran aset kelolaan engine), klaim yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap register + hasil kas pelepasan unit kelolaan engine (K-28b) − belanja modal register − pengeluaran perawatan besar (K-28) − pengeluaran pembelian unit (K-28a); semuanya tanpa PPN.')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', t.count('† '))
