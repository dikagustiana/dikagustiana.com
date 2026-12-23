"""Menyusun bagian_A.md dari OPS-43 (registry L1, L2-IF, L2-E5 identik); tiap penggantian harus kena tepat sekali."""
T = '/home/claude/backtest/'
s = open(T + 'OPS-58/tertutup/beku_OPS-43_bagian_A.md', encoding='utf-8').read()
def g(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
def blok(awal, akhir, baru):
    global s
    i = s.index(awal); j = s.index(akhir, i); s = s[:i] + baru + s[j:]
blok('# KEBIJAKAN', '\n', '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-58 (jasa pengeboran per hari rig: rig darat dan rig lepas pantai, dengan layanan crew dan katering, sub-kontrak yang diteruskan, serta mobilisasi)')
blok('Paket: lapis 1', '\n', 'Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-58 (hari rig per kode tagih, potongan henti kontraktor, tagihan disengketakan, layanan ditolak operator, mobilisasi diterima di muka, bahan rupiah dan dolar, biaya pool rig). Satu engine, tanpa eliminasi antar-engine.')
blok('- **tipe** = sumber daya', '\n---', '''- **kelas rig** = sumber daya yang dijual: `rig darat`, `rig lepas pantai` ("tipe" di engine);
- **hari rig** = satu rig selama satu hari; satuan jual untuk kedua kelas;
- **kode tagih** = `tarif operasi`, `tarif siaga`, `tarif pindah dan mobilisasi` (selanjutnya "kode pindah"). Kode tagih menempati dimensi "kanal" di lapis umum: piutang, PPN, dan aset kontrak dihitung per kode tagih, bukan per pelanggan;
- **operator** = pelanggan yang menyewa rig;
- **lini layanan** = `layanan tambahan crew dan katering`, `sub-kontrak dan sewa alat diteruskan`, `mobilisasi diamortisasi`;
- **mobilisasi** muncul di tiga tempat yang berbeda: tagihan hari pindah (K-10, kode pindah), lini layanan `mobilisasi diamortisasi` per hari rig (K-15), dan **biaya** mobilisasi (pool 7, K-29).
''')
s = s.replace('OPS-43', 'OPS-58')
g('B (tarif dan pendapatan), D (bahan dan solar), H (SDM; butuh jam orang dan ton dari C)', 'B (pendapatan, mobilisasi di muka, aset kontrak), D (bahan), H (SDM)')
g('Satuan jual kapasitas adalah satuan waktu per tipe (lihat istilah di atas); satuan layanan adalah kunjungan kapal, ton, dan truk; bahan dalam ton (air) dan satuan (suku cadang); solar dalam liter. Tidak ada pembulatan di langkah antara: unit, kunjungan, truk, dan orang boleh pecahan.',
  'Satuan jual adalah hari rig; satuan layanan mengikuti lini masing-masing; bahan dalam satuan masing-masing (BBM dalam liter). Tidak ada pembulatan di langkah antara: hari rig, satuan layanan, mata bor, dan stok boleh pecahan.')
g('Tarif jasa, harga bahan, dan harga solar adalah harga **tanpa PPN**.', 'Tarif harian, tarif layanan, dan harga bahan adalah harga **tanpa PPN**.')
g('pembanding kebutuhan operator (K-23a)', 'pembanding kebutuhan crew (K-23a)')
g('kapasitas memakai hari jual (K-20)', 'kapasitas memakai hari kalender dikurangi hari henti inspeksi (K-20)')
g(' dan ketiga tarif pool (K-29, K-29a), dan biaya solar (K-28).', ' dan ketiga tarif pool (K-29, K-29a).')
g('gaji pokok + tunjangan (K-51), tarif jam harian, dan upah TKBM per ton (K-52).', 'gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52; tidak menghasilkan angka di masukan ini).')
g('tarif tambat, tarif tumpuk, tarif ketiga layanan, harga air dan harga suku cadang, beban', 'tarif harian, tarif layanan, harga kelima bahan (rupiah maupun dolar), beban')
g('permintaan satuan waktu (SKEN_VOL); tarif efektif kapasitas dan tarif layanan (SKEN_HARGA); harga air dan suku cadang (SKEN_BAHAN); biaya solar dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah TKBM (SKEN_UPAH).',
  'hari rig diminta (SKEN_VOL); tarif harian dan tarif layanan (SKEN_HARGA); harga bahan (SKEN_BAHAN); pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).')
blok('**K-09 Valuta', '\nInput: L1.1.KURS', '**K-09† Valuta asing.** Model berbasis rupiah. Kurs diisi 16.000, 16.150, dan 16.300 rupiah per USD (Jan, Feb, Mar) dan di masukan ini hanya dipakai untuk **harga beli mata bor**: harga dolar × kurs bulan pembelian (K-26). BBM, tarif harian, dan pos lain sudah dalam rupiah. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; semuanya kosong, jadi laba selisih kurs nol. Utang usaha atas mata bor juga tidak direvaluasi.')
g('Input: L1.1.KURS, L2.E5.HARGA_USD, ', 'Input: L1.1.KURS, L3.OPS58.HARGA_BAHAN_USD (mengisi L2.E5.HARGA_USD; jangan mengisi L2.E5.HARGA_USD), ')
open(T + 'OPS-58/tertutup/bagian_A.md', 'w', encoding='utf-8').write(s)
