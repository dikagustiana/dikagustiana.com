"""Menyusun KEBIJAKAN.md OPS-46.
Bagian A dan F-N: berangkat dari teks lapis umum OPS-41, salinan beku sebelum revisi 10 di sumber-umum-OPS-41-beku.md (sudah dicocokkan ke rumus L1; registry-L1 kedua paket identik),
lalu kalimat yang khas engine diganti untuk E7. Tiap penggantian harus kena tepat sekali.
Tanda dagger dipasang otomatis: K-nn yang isinya berbeda dari kerangka penyiap OPS-46 (penanda dibuang)."""
import re, sys
D = '/home/claude/backtest/OPS-46/'
S = open(D + 'tertutup/sumber-umum-OPS-41-beku.md', encoding='utf-8').read()
K = open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read()
DG = '\u2020'
S = S.replace(DG, '')
iB, iF, iO = S.index('## B. '), S.index('## F. '), S.index('## O. ')
A, FN = S[:iB], S[iF:iO]
A = A.replace('OPS-41', 'OPS-46').replace('E6', 'E7')
FN = FN.replace('OPS-41', 'OPS-46').replace('E6', 'E7')
G = []


def g(lama, baru):
    G.append((lama, baru))


# ---------- kepala
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-46 (sewa kendaraan penumpang: kontrak korporat, sewa harian, sewa dengan sopir, dan shuttle karyawan)',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-46 (jasa konstruksi: gedung dan perumahan, sipil jalan dan jembatan, MEP dan interior, design and build)')
g('engine E7 (armada dan trip: unit armada, hari siap, layanan, dan biaya operasi per kelas unit)',
  'engine E7 (proyek dan kontrak: anggaran per item pekerjaan, progres, pendapatan menurut persentase penyelesaian, termin, dan biaya per proyek)')
g('Kata "kanal" di lapis umum berarti jenis sewa; "unit terjual" berarti hari sewa.',
  'Kata "kanal" di lapis umum berarti kelas pemilik proyek; "unit terjual" tidak ada di paket ini (K-40).')
# ---------- A
g('Satuan jual adalah hari sewa (satu unit tersewa satu hari); jumlah unit armada, hari sewa, dan km boleh pecahan.',
  'Tidak ada satuan jual tunggal: pekerjaan diukur per item pekerjaan dalam satuan item itu sendiri; volume, jam, hari orang, dan jumlah unit sumber daya boleh pecahan.')
g('Tarif sewa, harga input operasi, harga unit, dan tarif jasa adalah harga **tanpa PPN**.',
  'Nilai kontrak, termin, harga bahan, harga opname subkon, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.')
g('Varians beban pokok dan semua pembanding aktual bernilai nol pada bulan BP.',
  'Biaya langsung yang belum dibebankan ke proyek (varians, K-36) dan semua pembanding aktual bernilai nol pada bulan BP.')
g('- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool armada tunai dasar dan tarif pool (K-29, K-29a), premi asuransi per unit (K-29), uang jalan, biaya rute, dan biaya penanganan (K-24), serta servis per km dan per unit (K-26).',
  '- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta pool lapangan tunai dasar dan tarif pool (K-29, K-29a).')
g('- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan premi awak per hari sewa (K-52).',
  '- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan per satuan item (K-52).')
g('- Tidak diindeks (nilai nominal bulan itu): tarif sewa, tambahan tarif, tarif jam lewat, harga bahan bakar, ban, dan pelumas, tarif pihak ketiga, biaya perbaikan kerusakan, beban penjualan khusus engine, harga beli dan harga jual lepas unit, pengeluaran perawatan besar, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.',
  '- Tidak diindeks (nilai nominal bulan itu): harga bahan acuan, harga upah dan harga alat per satuan item, dan anggaran overhead lapangan dalam anggaran proyek; nilai kontrak langsung dan harga VO; harga beli material; harga opname subkon; tarif sewa alat; biaya overhead keterlambatan per minggu; biaya mobilisasi dan demobilisasi; biaya perbaikan per cacat; nilai tender; listing, sewa, angsuran, dan pos lain yang diisi per bulan.')
g('Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume hari sewa (SKEN_VOL, K-12); tarif sewa dasar saja, tidak termasuk tambahan tarif dan waktu lewat (SKEN_HARGA, K-13); harga input operasi, yaitu bagian harga yang tidak mengikuti energi (SKEN_BAHAN) dan bagian yang mengikuti energi (SKEN_ENERGI), keduanya di K-22; utilitas pool, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan premi awak (SKEN_UPAH).',
  'Bila diisi, faktor (1 + persen skenario) dikalikan ke: bagian volume terpasang yang berasal dari kurva S, tidak termasuk volume VO (SKEN_VOL, K-13); nilai RAB, sehingga tidak mengenai proyek bernilai kontrak langsung, harga VO yang diisi, dan nilai kontrak yang sudah terkunci (SKEN_HARGA, K-11); harga beli material, bukan harga bahan acuan anggaran (SKEN_BAHAN, K-21); pool listrik, air, dan bahan bakar kerja lapangan, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).')
g('Harga input operasi dalam USD dikonversi dengan kurs bulan itu; di OPS-46 tidak ada pembelian valas (K-17).',
  'Harga beli material dalam USD dikonversi dengan kurs bulan itu; di OPS-46 tidak ada pembelian valas (K-17).')
# ---------- F
g('**K-40 Pengiriman.** Volume (hari sewa, K-12 butir 5) per jenis sewa × ongkos kirim per hari sewa jenis sewa itu (mis. antar-jemput unit). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.',
  '**K-40 Pengiriman.** Engine proyek tidak punya satuan unit terjual, sehingga beban pengiriman lapis umum selalu **nol** di OPS-46, berapa pun ongkos kirim per unit diisi. Isian ini dikosongkan.')
g('**K-41 Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu.',
  '**K-41 Komisi.** Pendapatan neto kelas pemilik (K-16: pendapatan menurut progres proyek milik kelas itu, bukan termin; ikut negatif bila pendapatannya negatif) × persen komisi kelas itu.')
g('**K-44 Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-18, jumlah semua jenis sewa). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.',
  '**K-44 Isi beban penjualan.** Pengiriman (nol, K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban tender dan jaminan (K-18, jumlah semua kelas pemilik). Beban tender dan jaminan kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.')
# ---------- H
g('Lima kelompok: LANGSUNG (sopir dan awak), TIDAK_LANGSUNG, STAF_PABRIK (staf armada, pool, dan bengkel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-46). Jumlah sopir diisi sebagai jumlah orang kelompok LANGSUNG; kebutuhan awak (K-11) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.',
  'Lima kelompok: LANGSUNG (tenaga lapangan bergaji bulanan), TIDAK_LANGSUNG (mandor, logistik, dan pembantu lapangan), STAF_PABRIK (staf proyek), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-46). Kebutuhan tenaga lapangan (K-27) tidak mengubah jumlah orang. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.')
g('**K-52 Upah harian dan premi awak.** Hanya untuk kelompok LANGSUNG. Jam awak harian total = jumlah atas kelas dan jenis sewa dari (volume armada sendiri, K-12 butir 6 × jam awak harian per hari sewa). Upah harian dan premi = (jam awak harian total × tarif jam harian + jumlah atas kelas dan jenis sewa dari (volume armada sendiri × premi awak per hari sewa)) × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua kelas. Engine ini tidak punya basis upah per stasiun dan tidak punya biaya shift (K-11a).\nInput: L2.E7.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E7.PREMI_LAYANAN.',
  '**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Setiap item pekerjaan punya basis upah (K-28). Upah harian dan borongan = (jumlah jam orang semua item berbasis JAM, semua proyek (K-27) × tarif jam harian + jumlah atas item berbasis BORONG dari (volume dikerjakan sendiri item itu, K-27 × tarif borongan item itu)) × indeks upah × (1 + skenario upah). Item berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Tarif jam harian satu angka untuk semua item. Engine ini tidak punya biaya shift tambahan (K-11a).\nInput: L1.9.TARIF_JAM_HARIAN, L3.OPS46.BASIS_UPAH_ITEM, L3.OPS46.TARIF_BORONG_ITEM.')
g('**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;',
  '**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:\n- LANGSUNG ke upah langsung per proyek (K-33), lalu ke biaya kontrak (K-34) dan beban pokok penjualan bulan itu;')
# ---------- I
g('- PABRIK (unit armada lama, pool kendaraan, dan bengkel) ke pool penyusutan armada (pool 3, K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;',
  '- PABRIK (alat dan fasilitas lapangan) ke pool penyusutan alat dan fasilitas lapangan (pool 3, K-29), lalu ke biaya kontrak lewat overhead lapangan proyek atau ke beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;')
g('Unit baru kelolaan engine dan perawatan besar tidak dicatat di register ini (K-28, K-28a).\n',
  'Jumlah unit sumber daya milik sendiri (K-25) diisi terpisah dan tidak dihitung dari register ini.\n')
g(' Pelepasan di register ini tidak mengubah jumlah unit armada di K-10.', ' Pelepasan di register ini tidak mengubah jumlah unit sumber daya di K-25.')
# ---------- J
g('**Overhead tunai engine** = pool armada tunai (pool 4–9, bagian dasar dan bagian bertarif, K-29a) + servis dan suku cadang (K-26) + uang jalan dan tol, biaya rute, dan penanganan (K-24) + sewa armada pihak ketiga (K-25) + biaya perbaikan kerusakan (K-27), semua kelas. Pembelian input operasi, beban penjualan, dan pengeluaran aset kelolaan engine tidak masuk dasar akrual.',
  '**Overhead tunai engine** = pool lapangan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a), tidak lebih. Penerimaan material, subkon, sewa alat, overhead keterlambatan, mobilisasi dan demobilisasi, biaya perbaikan cacat, dan beban tender tidak masuk dasar akrual.')
# ---------- L
g('**K-80 PPN keluaran.** Terutang pada bulan hari sewa terjadi. Dasar = pendapatan neto per jenis sewa (K-16: setelah potongan dan klaim pelanggan) × porsi kena PPN jenis sewa itu. PPN keluaran = dasar × tarif PPN. Klaim asuransi dan penyewa yang pulih (K-27) dan hasil pelepasan unit (K-28b, K-63) tidak dikenai PPN keluaran.',
  '**K-80 PPN keluaran.** Terutang saat uang muka diterima dan saat termin ditagih, **bukan** saat pendapatan diakui. Dasar per kelas pemilik = jumlah atas proyek milik kelas itu dari (uang muka diterima + termin bruto − pelunasan uang muka dari termin) (K-19), dikalikan porsi kena PPN kelas itu. Retensi yang ditahan tidak mengurangi dasar, dan retensi yang ditagih setelah serah terima akhir tidak dikenai PPN lagi. PPN keluaran = jumlah dasar semua kelas × tarif PPN. Hasil pelepasan aset (K-63) tidak dikenai PPN keluaran.')
g('Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal register aset (K-61) + pengeluaran aset kelolaan engine (pengeluaran perawatan besar dan pembelian unit, K-28c). Pembelian input operasi = jumlah nilai pembelian semua input (K-22). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18).',
  'Dasar = pembelian engine + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian engine = jumlah nilai material diterima semua material (K-21) + biaya subkon dan sewa alat semua proyek (K-24, K-25). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (pool 4–10, K-66) + pengiriman (nol, K-40) + promosi + listing + beban tender dan jaminan (K-18).')
g('Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.',
  'Tidak masuk dasar PPN masukan: gaji, upah (termasuk upah harian dan borongan), BPJS, komisi, overhead keterlambatan, biaya mobilisasi dan demobilisasi, biaya perbaikan cacat, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.')
# ---------- M
g('Saldo piutang per jenis sewa = pendapatan neto jenis sewa bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan.',
  'Saldo piutang per kelas pemilik = dasar piutang kelas itu bulan itu (K-19: termin neto setelah pelunasan uang muka dan retensi ditahan, ditambah retensi yang ditagih) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasarnya **termin, bukan pendapatan**; saldo dihitung ulang tiap bulan, jadi kelas pemilik yang bulan itu tidak punya termin bersaldo nol. Seluruh dasar piutang, termasuk retensi yang ditagih, dikalikan (1 + porsi kena PPN × tarif PPN).')
g('**K-91 Utang usaha (pembelian input operasi).** Saldo = pembelian input operasi bulan itu (K-22, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.',
  '**K-91 Utang usaha (material, subkon, dan sewa alat).** Saldo = pembelian engine bulan itu (K-81: nilai material diterima + biaya subkon dan sewa alat) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.')
g('Belanja modal dan pengeluaran aset kelolaan engine tidak menimbulkan utang.',
  'Belanja modal tidak menimbulkan utang. Overhead keterlambatan, biaya mobilisasi dan demobilisasi, dan biaya perbaikan cacat dibayar tunai bulan itu, tanpa utang.')
g('Uang muka pelanggan tidak dikenai PPN dalam model.',
  'Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kontrak proyek dihitung di K-19, bukan di sini; uang muka pelanggan lapis umum dikosongkan supaya tidak ganda.')
g('**K-94 Persediaan di neraca.** Persediaan = jumlah saldo persediaan input operasi (bahan bakar, ban, pelumas; K-23). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.',
  '**K-94 Persediaan di neraca.** Persediaan = jumlah saldo persediaan material semua material (K-22) − jumlah cadangan material usang (K-23). Tidak ada barang dalam proses atau barang jadi; pekerjaan yang sudah diakui pendapatannya tetapi belum ditagih disajikan sebagai aset kontrak (K-19a).')
g('+ aset operasi lain engine (kasbon sopir, K-24, dan piutang klaim, K-27) +',
  '+ aset operasi lain engine (aset kontrak, K-19a, + piutang retensi, K-19, semua proyek) +')
g('+ liabilitas operasi lain engine (nol). Saldo PPN',
  '+ liabilitas operasi lain engine (liabilitas kontrak, K-19a, + saldo uang muka kontrak, K-19, + provisi pemeliharaan, K-19b, + provisi kerugian kontrak, K-19c, semua proyek). Saldo PPN')
# ---------- N
g('- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi + klaim asuransi dan penyewa yang pulih (K-27) + laba (rugi) pelepasan unit kelolaan engine (K-28b)',
  '- \\+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum (K-67). Engine tidak menambah pos ini di OPS-46 (amortisasi aset pengembangan nol, K-17)')
g('Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset kelolaan engine (amortisasi perawatan besar, K-28, + penyusutan unit baru, K-28a), yaitu',
  'Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset kelolaan engine (nol, K-17), yaitu')
g('+ aset tetap kelolaan engine (K-28c) +', '+ aset tetap kelolaan engine (nol, K-17) +')
g('  - − laba (rugi) pelepasan aset register (K-63) dan pelepasan unit kelolaan engine (K-28b)\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, kasbon, piutang klaim, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96)',
  '  - − laba (rugi) pelepasan aset register (K-63)\n  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, piutang retensi, dan biaya dibayar di muka)\n  - \\+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak, uang muka kontrak, provisi pemeliharaan, dan provisi kerugian kontrak)')
g('  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas pengeluaran aset kelolaan engine), klaim yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap register + hasil kas pelepasan unit kelolaan engine (K-28b) − belanja modal register − pengeluaran perawatan besar (K-28) − pengeluaran pembelian unit (K-28a); semuanya tanpa PPN.',
  '  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak yang diterima, biaya perbaikan cacat, dan pembayaran biaya dibayar di muka berada di operasi.\n- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN). Engine tidak punya arus investasi di OPS-46 (K-17).')

t = A + open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read().rstrip('\n') + '\n\n' + FN + open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n') + '\n'
for lama, baru in G:
    c = t.count(lama)
    assert c == 1, (c, lama[:100])
    t = t.replace(lama, baru)

# ---------- dagger otomatis terhadap kerangka
def blok(teks):
    out = {}
    for m in re.finditer(r'^\*\*(K-\d+[a-z]?) (.*?)(?=^\*\*K-|^## |^---$|\Z)', teks, re.S | re.M):
        out[m.group(1)] = re.sub(r'\s+', ' ', m.group(2)).strip()
    return out


Kb = blok(K.replace('[SESUAIKAN] ', ''))
Tb = blok(t)
umum = [k for k in Tb if k in Kb]
ubah = [k for k in umum if Tb[k] != Kb[k]]
for k in ubah:
    assert t.count('**' + k + ' ') == 1, k
    t = t.replace('**' + k + ' ', '**' + k + DG + ' ')
assert not [k for k in Kb if k not in Tb], [k for k in Kb if k not in Tb]
assert t.count('diberi tanda  di nomornya') == 1
t = t.replace('diberi tanda  di nomornya', 'diberi tanda ' + DG + ' di nomornya')
assert 'SESUAIKAN' not in t and 'DITULIS DI SINI' not in t
for kata in ['sewa harian', 'armada', 'sopir', 'kasbon', 'hari sewa', 'jenis sewa', 'kelas unit', 'OPS-41', 'E6', 'bengkel', 'penumpang', 'awak']:
    assert kata not in t, (kata, [l[:120] for l in t.splitlines() if kata in l][:3])
open(sys.argv[1] if len(sys.argv) > 1 else D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)  # argumen: berkas keluaran lain untuk uji
print('baris:', t.count('\n'), '| K lapis umum:', len(umum), '| diubah (dagger):', len(ubah))
print(' '.join(ubah))
print('tidak diubah:', ' '.join(k for k in umum if k not in ubah))
