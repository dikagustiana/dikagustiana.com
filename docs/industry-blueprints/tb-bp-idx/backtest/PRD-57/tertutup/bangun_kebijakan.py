"""Menyusun KEBIJAKAN.md PRD-57 dari kerangka penyiap + bagian B-E dan O-P. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/PRD-57/'
t = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
G = []
def g(lama, baru, n=1):
    G.append((lama, baru, n))

# kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-57\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-57 (operator blok hulu minyak dan gas: minyak mentah dan gas bumi, bagi hasil biaya pulih dan gross split)\n')
g('Paket: lapis 1 umum, engine E3, lapis khusus PRD-57.',
  'Paket: lapis 1 umum, engine E3 (konversi rendemen: satuan masuk, rendemen per tahap), lapis khusus PRD-57 (produksi lapangan dan hak partisipasi, hak kontraktor menurut bagi hasil biaya pulih dan gross split, lifting per jalur dengan over dan underlifting, harga acuan dolar dan pengurang pasar domestik, royalti porsi gross split, fasilitas angkat dan pengolahan, aset minyak dan gas dengan deplesi satuan produksi, provisi pembongkaran, tagihan mitra operasi bersama).')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E3 dan PRD-57.',
  'Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-01, PRD-11, dan PRD-45 (registry lapis umum, engine E3, dan antarmuka paket ini identik dengan PRD-11 dan PRD-45); kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-57. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.')
# A
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak.',
  '**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan alami produk: minyak mentah dalam **bbl**, gas bumi dalam **mmbtu**; cadangan, deplesi per boe, dan provisi per boe dalam **boe** (barel setara minyak); laju produksi per hari; harga acuan dalam USD per satuan alami; bahan kimia dan jasa angkat dalam satuannya sendiri; listrik dalam kWh. Harga dan tarif per satuan berarti per satuan alami (atau per satuan bahan, per kWh, per jam, per hari rig). Volume dan jam boleh pecahan.')
g('**K-07 Indeks inflasi dan indeks upah.**', '**K-07† Indeks inflasi dan indeks upah.**')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead tunai dasar termasuk perawatan besar yang dibebankan dan tarif pool (K-29, K-29a), dan harga energi proses (listrik dan gas bakar, K-28).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan (K-52; tidak terpakai di paket ini).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks inflasi (nilai nominal bulan itu): harga acuan dolar dan harga domestik (harga acuan gas punya eskalasi sendiri, K-13), kurs, harga bahan kimia dan tarif jasa angkat, biaya pulih, belanja aset minyak dan gas (eksplorasi, rig, material sumur, fasilitas), perawatan besar yang dikapitalisasi, estimasi pembongkaran dan realisasinya, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: produksi lapangan (SKEN_VOL; lewat hak ikut menggerakkan lifting, royalti, deplesi, dan provisi, tetapi tidak dikalikan dua kali pada lifting, K-12); harga jual engine dan harga acuan rupiah untuk pemulihan biaya dan royalti (SKEN_HARGA); harga bahan kimia dan tarif jasa angkat (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09† Valuta asing.** Model berbasis rupiah. Harga acuan minyak dan gas diisi dalam USD dan dikonversi dengan kurs bulan itu (16.200, sama ketiga bulan; K-13). Harga bahan dalam USD kosong.')
g('Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.',
  'Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semua porsi valas kosong, jadi tidak ada selisih kurs walaupun kurs diisi.')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]\n\n---\n', '---\n\n' + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read() + '\n---\n')
# F
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu.',
  '**K-40† Pengiriman.** Lifting per jalur (semua produk, sesudah skenario volume) × ongkos kirim per satuan jalur itu. Ongkos kirim kosong di masukan ini (penyerahan di titik serah), jadi pengiriman nol.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan kantor sampai dilepas) + beban kerugian piutang (K-90) + beban penjualan khusus engine (kosong). Royalti **bukan** beban penjualan (K-18). Tidak ada biaya retur dan tidak ada beban produk ikutan.')
# G
g('**K-45 Isi beban umum.**', '**K-45† Isi beban umum.**')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
# H
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.**', '**K-50 Kelompok dan jumlah orang.**')
g('Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.',
  'Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap (K-22a) hanya dipakai cek jumlah orang.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.',
  '**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + satuan **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), ditambah biaya shift tambahan (K-22a). Di paket ini kedua tahap berbasis BULANAN dan tidak ada shift tambahan, jadi upah harian dan borongan **nol** di semua bulan; pekerja lapangan dibayar lewat gaji bulanan kelompok LANGSUNG.')
g('Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG.\n',
  'Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).\n')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu)',
  '**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, nol di paket ini)')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.**', '**K-58 Biaya SDM per kelompok dan tujuannya.**')
# J
g('**K-64 Sewa (PSAK 116).**', '**K-64† Sewa (PSAK 116).**')
g('Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.',
  'Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Satu sewa di paket ini, kantor pusat sewaan, bertujuan PABRIK, sehingga penyusutan hak gunanya masuk pool penyusutan pabrik (K-29). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.')
g('**K-65 Biaya dibayar di muka.**', '**K-65† Biaya dibayar di muka.**')
g('Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.',
  'Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: cicilan bulanan = saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong); cicilan tidak melebihi sisa saldo pembuka yang belum diamortisasi, sehingga berhenti saat saldo pembuka habis.\nInput: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender.',
  '**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a) dan perawatan besar yang dibebankan, + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan, belanja aset minyak dan gas, royalti, dan realisasi pembongkaran tidak masuk dasar akrual.')
g('**K-67 Provisi umum.**', '**K-67† Provisi umum.**')
g('Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.',
  'Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi umum ini kosong di PRD-57; provisi pembongkaran dan restorasi adalah provisi yang dikelola engine (K-39a) dan tidak lewat pos ini.')
g('**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.',
  '**K-68† Derivatif dan kas dibatasi.** Derivatif tidak dipakai. **Kas dibatasi lain (dana pemulihan lokasi) dipakai:** saldonya diisi per akhir bulan (saldo pembuka 64 M; diisi sama dengan kebutuhan dana pemulihan menurut model, K-39a). Saldo itu masuk jumlah aset (K-102) terpisah dari kas dan setara kas; kenaikan saldo mengurangi arus kas **investasi** dan penurunannya menambah (K-103). Kas dibatasi tidak ikut dasar kas minimum rekening koran (K-71) dan tidak berbunga.')
# L
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN).',
  '**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per jalur (setelah potongan, klaim DMO, retur; **tanpa** penyesuaian hak K-16) × porsi kena PPN jalur itu, ditambah penjualan produk ikutan (nol). Minyak dan gas bukan objek PPN: porsi kena PPN kosong di ketiga jalur, sehingga PPN keluaran **nol** di semua bulan.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur.',
  '**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan (pos laporan "pembelian non-bahan kena PPN", tetap dihitung walaupun PPN-nya nol, karena juga menjadi dasar utang lain-lain K-92) = 14 pos beban umum tunai + overhead tunai pool 4–10 (bagian dasar **dan** bagian bertarif pool 4–6, K-29a; termasuk perawatan besar yang dibebankan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine. Belanja modal mencakup belanja modal aset tetap lapis umum **dan** belanja aset minyak dan gas (K-39); yang terakhir menambah dasar PPN masukan tetapi tidak menimbulkan utang lain-lain. Royalti, deplesi, provisi, akresi, realisasi pembongkaran, dan tagihan mitra tidak masuk dasar. Porsi pembelian yang membawa PPN dapat dikreditkan diisi **0** (PPN masukan diganti lewat kontrak, di luar model), sehingga PPN masukan **nol** di semua bulan.')
g('**K-82 Setoran dan saldo PPN.**', '**K-82† Setoran dan saldo PPN.**')
g('Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).',
  'Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96). Di masukan ini saldo pembuka, PPN keluaran, dan PPN masukan semuanya nol, sehingga saldo PPN dan setoran **nol** di semua bulan.')
g('**K-84 Pembayaran PPh dan utang PPh.**', '**K-84† Pembayaran PPh dan utang PPh.**')
g('Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.',
  'Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini tarif PPh 40% dan angsuran PPh 25 6 M per bulan; saldo utang PPh positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.')
g('**K-85 Pajak tangguhan.**', '**K-85† Pajak tangguhan.**')
g('nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.',
  'nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri. Di masukan ini kosong (nol).')
# M
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jalur = pendapatan neto jalur bulan itu (K-15, nilai yang diangkat; **tanpa** penyesuaian hak K-16) × (1 + porsi kena PPN × tarif PPN; porsi nol) × hari piutang (DSO) ÷ hari kalender. DSO: pembeli minyak mentah dan gas pipa 30, kargo LNG 15.')
g('**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi.',
  '**K-93† Uang muka.** Uang muka pelanggan (per jalur) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Di paket ini hanya uang muka pelanggan jalur `pembeli gas pipa` yang diisi (saldo pembuka 0,8 M; diisi per bulan sama dengan saldo ambil-atau-bayar menurut model, K-19): itulah liabilitas ambil-atau-bayar di neraca. Pakai angka isian apa adanya; jangan menghitungnya ulang dari K-19.')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27; bahan kimia, jasa nol) + barang dalam proses (K-34; minyak) + barang jadi (K-35; stok tangki minyak) + produk ikutan (nol), dikurangi cadangan penurunan nilai (nol).')
g('**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-57; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).',
  '**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (jumlah aset kontrak ketiga jalur = piutang underlifting, K-16; hak ambil-atau-bayar bahan nol, K-19a) + piutang dana talangan (= piutang operasi bersama dari mitra, K-39b; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN diisi lewat lapis khusus) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja (K-96).')
g('**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).',
  '**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan (K-93) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82; nol) + utang PPh final (nol) + provisi umum (K-67; nol) + liabilitas operasi lain engine (saldo provisi pembongkaran K-39a + jumlah liabilitas kontrak ketiga jalur = liabilitas overlifting K-16 + utang royalti K-18).')
# N
g('**K-102 Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).',
  '**K-102† Neraca.**\n- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; nol) + aset tetap yang dikelola engine (saldo aset minyak dan gas, K-39) + investasi dan kas dibatasi yang dikelola engine (nol) + **kas dibatasi lain** (K-68) + nilai wajar derivatif (nol).\n- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan rekening koran) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.')
g('**K-103 Arus kas metode tidak langsung.**', '**K-103† Arus kas metode tidak langsung.**')
g('  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)',
  '  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, piutang operasi bersama, dan biaya dibayar di muka)')
g('  - \\+ kenaikan liabilitas modal kerja (K-96)\n', '  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk utang PPh bertanda, uang muka pelanggan, provisi pembongkaran, liabilitas kontrak, dan utang royalti; karena itu setoran royalti dan realisasi pembongkaran berada di operasi)\n')
g('- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs',
  '- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pembongkaran (K-39a) − pendapatan bunga − laba selisih kurs')
g('**K-100 Laba rugi.**', '**K-100† Laba rugi.**')
g('**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol),',
  '**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + beban aset minyak dan gas engine (K-39 langkah 8: deplesi satuan produksi **ditambah sumur kering dihapus dan penurunan nilai**),')
g('- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).',
  '- **Investasi** = hasil pelepasan aset tetap − belanja modal aset tetap lapis umum (tanpa PPN) − belanja aset minyak dan gas (K-39 langkah 2, tanpa PPN) − kenaikan kas dibatasi lain (K-68).')
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n'))

for lama, baru, n in G:
    c = t.count(lama)
    assert c == n, (c, lama[:90])
    t = t.replace(lama, baru)
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t, [l for l in t.splitlines() if 'SESUAIKAN' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip('\n') + '\n')
print('baris:', t.count('\n'), '| bertanda †:', t.count('† '))
