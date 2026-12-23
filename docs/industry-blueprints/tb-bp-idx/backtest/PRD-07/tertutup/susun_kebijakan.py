"""Menyusun KEBIJAKAN.md PRD-07 dari kerangka penyiap + bagian B-E dan O-P tulisan penulis.
Pakai: python3 -I susun_kebijakan.py   (tidak menjalankan mesin hitung)"""
import os
D = os.path.dirname(os.path.abspath(__file__))
src = open(D + '/KEBIJAKAN-kerangka.md', encoding='utf-8').read()
BE = open(D + '/bagian_BE.md', encoding='utf-8').read().rstrip('\n')
OP = open(D + '/bagian_OP.md', encoding='utf-8').read().rstrip('\n')

G = []  # (lama, baru)


def g(lama, baru):
    G.append((lama, baru))


g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-07\n',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-07 (peternakan ruminansia: penggemukan sapi, sapi perah, serta kambing dan domba)\n')
g('Paket: lapis 1 umum, engine E4, lapis khusus PRD-07.',
  'Paket: lapis 1 umum, engine E4 (kohort biologis: kelompok ternak dipelihara, tumbuh, menghasilkan, lalu dipanen), lapis khusus PRD-07.')
g('Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E4 dan PRD-07.',
  'Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03, dengan penyesuaian pada kalimat yang menyebut apa yang diekspor engine; bagian B sampai E khusus engine E4 dan PRD-07.')
g('[SESUAIKAN] **K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.',
  '**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg** (susu diukur dalam liter lalu diubah ke kg); ternak dihitung dalam ekor dan ekor-hari; ransum dalam kg segar; obat dan vaksin dalam satuan belinya. Tidak ada pembulatan di langkah antara (ekor boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga bakalan, dan tarif jasa adalah harga **tanpa PPN**.')
g('**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya.',
  '**K-03 Nilai bulan berikut di bulan terakhir.** Stok target bahan (K-26) memakai pemakaian bulan berikutnya.')
g('Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.',
  'Varians biaya kelompok ternak (K-36) dan semua pembanding aktual bernilai nol pada bulan BP.')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dan semua pool overhead peternakan tunai, baik dasar maupun tarif pool (K-29, K-29a).')
g('[SESUAIKAN] - Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan upah borongan per ekor-hari (K-52).')
g('[SESUAIKAN] - Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, harga bakalan, harga jual afkir, harga wajar per kg hidup, tarif kemitraan plasma, ongkos kirim per kg, listing, beban penjualan khusus engine, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('[SESUAIKAN] **K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).',
  '**K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: hasil berulang dalam liter (SKEN_VOL; **bukan** ke ekor dipanen dan bukan langsung ke volume jual); harga jual daftar dan harga jual afkir (SKEN_HARGA); harga bahan, tidak termasuk harga bakalan (SKEN_BAHAN); pool listrik dan air kandang, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah borongan per ekor-hari (SKEN_UPAH).')
g('**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu.',
  '**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di PRD-07 tidak ada pembelian valas (K-17).')
g('[SESUAIKAN] **K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.',
  '**K-40 Pengiriman.** Volume jual per kanal (K-10: jumlah kg semua produk di kanal itu; retur tidak mengurangi kg) × ongkos kirim per kg kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.')
g('[SESUAIKAN] **K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.',
  '**K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine semua kanal (K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Engine ini tidak punya biaya tarik atau musnah retur.')
g('- Amortisasi biaya dibayar di muka (K-63).', '- Amortisasi biaya dibayar di muka (K-65).')
g('[SESUAIKAN] **K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM.',
  '**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (anak kandang bulanan), TIDAK_LANGSUNG, STAF_PABRIK (staf farm), JUAL, UMUM.')
g('[SESUAIKAN] **K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.\nInput: L2.E4.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E4.TARIF_BORONG.',
  '**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam kurang semua pen (K-23a) × tarif jam harian + jumlah atas pen dari (ekor-hari terisi pen itu, K-23 × upah borongan per ekor-hari pen itu)) × indeks upah × (1 + skenario upah). Engine ini tidak mengenal basis upah per pen: kedua bagian dihitung untuk setiap pen, dan pen tanpa upah borongan dikosongkan tarifnya. Jam yang tertutup anak kandang bulanan tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Engine ini tidak punya biaya shift tambahan (K-22a).\nInput: L1.9.TARIF_JAM_HARIAN, L3.PRD07.UPAH_EKOR_HARI_TARIF (mengisi L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR).')
g('[SESUAIKAN] **K-55 BPJS', '**K-55 BPJS')
g('[SESUAIKAN] **K-56 Utang gaji', '**K-56 Utang gaji')
g('[SESUAIKAN] **K-58 Biaya SDM per kelompok dan tujuannya.**', '**K-58 Biaya SDM per kelompok dan tujuannya.**')
g('- LANGSUNG ke biaya produk (K-33);\n- TIDAK_LANGSUNG ke pool 1;\n- STAF_PABRIK ke pool 2;',
  '- LANGSUNG ke upah langsung per kelompok ternak (K-33), lalu ke aset biologis atau biaya hasil (K-34);\n- TIDAK_LANGSUNG ke pool 1 (K-29);\n- STAF_PABRIK ke pool 2 (K-29);')
g('- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);',
  '- PABRIK (kandang dan peralatan farm) ke pool penyusutan (pool 3, K-29), lalu lewat overhead per kelompok ke aset biologis atau persediaan hasil, atau ke beban kapasitas menganggur;')
g('**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN.',
  '**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead peternakan tunai, yaitu pool 4–9 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan khusus engine, pembelian ternak, dan biaya kemitraan tidak masuk dasar akrual. Akrual tanpa PPN.')
g('[SESUAIKAN] **K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.',
  '**K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-13: setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan ekor culling (K-14, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.')
g('[SESUAIKAN] **K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur. PPN masukan',
  '**K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan dan ternak + dasar pembelian non-bahan + belanja modal. Pembelian bahan dan ternak = jumlah nilai pembelian semua bahan (K-26) + jumlah pembelian ternak semua kelompok (K-28). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead peternakan tunai (pool 4–9, bagian dasar dan bagian bertarif K-29a) + pengiriman + promosi + listing + beban penjualan khusus engine (K-15). PPN masukan')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka,',
  'Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya kemitraan plasma, biaya dibayar di muka,')
g('[SESUAIKAN] **K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang.',
  '**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-13) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan ekor culling (K-14) tidak menimbulkan piutang.')
g('**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu ×',
  '**K-91 Utang usaha bahan dan ternak.** Saldo = pembelian bahan dan ternak bulan itu (K-81: nilai pembelian bahan + pembelian ternak) ×')
g('**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).',
  '**K-94 Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan semua bahan (K-27) + jumlah saldo persediaan hasil semua produk (K-36b). Tidak ada barang dalam proses dan tidak ada cadangan penurunan nilai. Aset biologis **bukan** bagian persediaan (K-95).')
g('Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol)',
  'Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset biologis tercatat semua kelompok: biaya akumulasi + penyesuaian nilai wajar, K-35 dan K-35a) + piutang talangan (nol)')
g('+ provisi + liabilitas operasi lain engine (nol).', '+ provisi + liabilitas operasi lain engine (utang plasma, K-35b).')
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi, ditambah keuntungan (kerugian) nilai wajar aset biologis semua kelompok (K-35a)')
g('yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.',
  'yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di aset biologis dan persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka dan amortisasi aset biologis (K-35) bukan bagian penyusutan.')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, pembelian ternak (termasuk induk), dan pembayaran plasma berada di operasi. Amortisasi aset biologis dan keuntungan (kerugian) nilai wajar tidak punya baris penyesuaian sendiri: keduanya nonkas dan ternetralkan lewat perubahan aset modal kerja (aset biologis dan persediaan hasil).')
g('---\n\n---\n\n[BAGIAN B SAMPAI E DITULIS DI SINI]', '---\n\n' + BE)
g('---\n\n---\n\n[BAGIAN O DAN P DITULIS DI SINI]', '---\n\n' + OP)

out = src
for lama, baru in G:
    n = out.count(lama)
    assert n == 1, (n, lama[:70])
    out = out.replace(lama, baru)
assert '[SESUAIKAN]' not in out and 'DITULIS DI SINI' not in out
open(os.path.dirname(D) + '/KEBIJAKAN.md', 'w', encoding='utf-8').write(out.rstrip('\n') + '\n')
print('baris:', out.count('\n'))
