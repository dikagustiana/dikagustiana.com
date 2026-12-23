"""Menyusun bagian_OP.md: O.1, O.3, dan P ditulis untuk OPS-55; tabel akun TB (O.2) dan tabel P(a) lapis umum diambil dari OPS-48."""
T = '/home/claude/backtest/'
src = open(T + 'OPS-55/tertutup/sumber_OPS48_bagian_OP.md', encoding='utf-8').read()
o2 = src[src.index('### O.2'):src.index('### O.3')]
def g(a, b):
    global o2
    assert o2.count(a) == 1, (a, o2.count(a)); o2 = o2.replace(a, b)
g('pendapatan kotor kamar dan ruang pertemuan, semua kanal (K-10), **tanpa** layanan dan pungutan; kredit', 'pendapatan kotor tiket dan venue, semua kanal (K-10), **tanpa** belanja pengunjung dan pungutan; kredit')
g('pendapatan ketiga lini layanan (K-15); kredit', 'pendapatan ketiga lini belanja pengunjung (K-15); kredit')
g('| KLAIM | nol (K-12) |', '| KLAIM | kompensasi jam henti wahana (K-12); debit |')
g('energi langsung kamar **+** gas restoran dan banquet (K-28)', 'energi langsung kedua tipe (K-28); listrik dan air fasilitas **tidak** di sini')
g('**dan** no-show ditagih dari deposit, ketiga kanal (K-19); kredit', '**dan** tiket hangus ketiga kanal (K-19); kredit')
g('laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret', 'laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit**')
g('− saldo deposit jaminan (K-19); − saldo uang muka tamu (K-18; uang muka lapis umum nol)', '− saldo deposit (K-19; nol); − saldo uang muka tiket dan venue (K-18; uang muka lapis umum nol)')
# revisi 11: akun HPP kini berisi pemakaian bahan; akun KAPITALISASI_BUNGA baru (nol)
g('Nilai bahan yang dipakai tidak punya akun laba rugi; ia hanya mengurangi akun persediaan. Karena itu jumlah akun laba rugi TB tidak sama dengan laba rugi laporan, yang dihitung dari K-100. Paket ini satu engine; tidak ada eliminasi.',
  'Nilai bahan yang dipakai dicatat di akun HPP dan mengurangi akun persediaan. Paket ini satu engine; tidak ada eliminasi.\n\nKontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan: ia mencatat ulang bagian overhead tetap yang tidak terserap, yang biayanya sudah ada di akun SDM, penyusutan, dan K5_OPS_*.')
g('| HPP | tidak muncul di TB paket ini; beban pokok tersebar di akun ENERGI, K5_OPS_*, SDM, dan penyusutan |',
  '| HPP | **hanya** pemakaian bahan dalam Rp (K-24, K-27): bahan makanan minuman + stok merchandise + bahan kimia kolam = pemakaian × harga rata-rata; debit; **tanpa** upah, energi, overhead, dan beban menganggur, walaupun nama akunnya beban pokok. Beban pokok selebihnya ada di akun ENERGI, K5_OPS_*, SDM, dan penyusutan. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |\n| KAPITALISASI_BUNGA | nol (K-17); pengurang beban bunga untuk bunga yang dikapitalisasi, kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh |')
o1 = open(T + 'OPS-55/tertutup/bagian_O1.md', encoding='utf-8').read()
o3 = open(T + 'OPS-55/tertutup/bagian_O3P.md', encoding='utf-8').read()
open(T + 'OPS-55/tertutup/bagian_OP.md', 'w', encoding='utf-8').write(o1.rstrip() + '\n\n' + o2 + o3.rstrip() + '\n')
