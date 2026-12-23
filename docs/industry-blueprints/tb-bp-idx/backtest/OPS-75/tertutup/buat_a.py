"""Menyusun bagian_A.md dari sumber_OPS55_bagian_A.md, salinan beku OPS-55 sebelum revisi 11 (registry L1, L2-IF, L2-E5 identik); tiap penggantian harus kena tepat sekali."""
T = '/home/claude/backtest/'
s = open(T + 'OPS-75/tertutup/sumber_OPS55_bagian_A.md', encoding='utf-8').read()
def g(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
i = s.index('# KEBIJAKAN'); j = s.index('\n', i)
s = s[:i] + '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-75 (pemegang tiga konsesi jasa: jalan tol, jalur rel, dan bandara)' + s[j:]
i = s.index('Paket: lapis 1'); j = s.index('\n', i)
s = s[:i] + 'Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu, ditambah blok perjanjian konsesi), lapis khusus OPS-75 (tarif lama dan tarif usulan, potongan langganan, transaksi tak terbayar, sewa komersial dengan minimum kontrak dan bagi hasil omzet, serta seluruh isian konsesi). Satu engine, tanpa eliminasi antar-engine.' + s[j:]
i = s.index('Bagian B sampai E khusus engine'); j = s.index('\n', i)
s = s[:i] + 'Bagian B sampai E khusus engine E5 dan lapis khusus OPS-75; perjanjian konsesi ada di E.2 (K-35a sampai K-35m). Urutan hitung yang aman: C (kapasitas dan volume), B (pendapatan dan penerimaan di muka), D (bahan dan energi), H (SDM; butuh jam orang dari C), I dan J (aset, sewa), E.1 (pool dan beban pokok operasi), E.2 (konsesi; bunga dikapitalisasi butuh saldo pinjaman akhir bulan lalu dari K), lalu F, G, dan K sampai N. Putaran K dan E.2 dihitung bulan demi bulan.' + s[j:]
i = s.index('- **tipe** = sumber daya'); j = s.index('\n---', i)
s = s[:i] + '''- **tipe** = sumber daya yang dijual: `kapasitas lajur jalan atau rel`, `kapasitas terminal dan landasan`, `ruang komersial`;
- **satuan waktu** = satu transaksi atau satu kereta-km untuk lajur, satu unit layanan aeronautika untuk terminal dan landasan, satu m²-hari untuk ruang komersial;
- **kanal** = `pengguna tunai`, `pengguna uang elektronik`, `maskapai dan operator kereta`, `penyewa komersial`, `pemberi konsesi`, `konstruksi`;
- **perjanjian** = `konsesi jalan tol`, `konsesi jalur rel`, `konsesi bandara`. Tipe dan perjanjian adalah dua pembagian yang **berbeda**: pendapatan dan beban operasi dihitung per tipe dan kanal, sedangkan hak, piutang, dan liabilitas konsesi dihitung per perjanjian. Penghubungnya hanya porsi lalu lintas (K-35e, K-35g);
- **pendapatan neto kanal** = tarif, sewa, dan bagi hasil omzet; **pendapatan bersih kanal** = pendapatan neto kanal + pendapatan konstruksi + kompensasi (K-16). Kedua istilah ini dipakai berbeda di seluruh dokumen;
- **transaksi tak terbayar** = transaksi tanpa bayar dan kartu gagal; di engine disebut klaim (K-12);
- **hak konsesi** = aset takberwujud; **piutang konsesi** = aset keuangan; **piutang kompensasi** = tagihan selisih tarif atau subsidi. Ketiganya saldo yang berbeda.
''' + s[j:]
s = s.replace('OPS-55', 'OPS-75')
g('Satuan jual kapasitas adalah pengunjung (orang-hari) dan slot; satuan layanan adalah transaksi; bahan dalam satuan masing-masing (bahan kimia dalam kg); energi dalam kWh dan m³. Tidak ada pembulatan di langkah antara: pengunjung, slot, transaksi, dan stok boleh pecahan.',
  'Satuan layanan adalah omzet penyewa dalam rupiah; material pemeliharaan dan energi dalam satuannya masing-masing. Tidak ada pembulatan di langkah antara: lalu lintas, stok, dan jam boleh pecahan.')
g('Semua tarif jual adalah harga **tanpa pungutan** dan tanpa PPN;', 'Semua tarif jual, biaya konstruksi, dan pekerjaan pemeliharaan besar adalah nilai **tanpa** PPN;')
g('Blok yang seluruh inputnya kosong', 'Dua kekosongan lain punya arti: tarif usulan yang kosong berarti tarif lama tetap berlaku (K-10), dan sisa lalu lintas proyeksi yang kosong berarti hak perjanjian itu belum diamortisasi (K-35e). Blok yang seluruh inputnya kosong')
g('dan energi langsung listrik dan air (K-28)', 'dan energi langsung (K-28)')
g('harga tiket (kenaikan musiman masuk lewat premi musim, K-10), tarif venue, harga ketiga belanja, harga ketiga bahan, beban penjualan khusus, listing, biaya bersama,', 'tarif tol, rel, aeronautika, dan sewa (kenaikan masuk lewat tarif usulan, K-10), omzet penyewa dan persen bagi hasilnya, harga material pemeliharaan, seluruh isian konsesi (E.2), biaya bersama,')
g('permintaan pengunjung dan slot (SKEN_VOL); harga tiket efektif, tarif venue, dan harga belanja (SKEN_HARGA); harga bahan (SKEN_BAHAN)', 'lalu lintas dan ruang diminta (SKEN_VOL; minimum kontrak tidak ikut); tarif yang berlaku dan persen bagi hasil omzet (SKEN_HARGA); harga material pemeliharaan (SKEN_BAHAN)')
open(T + 'OPS-75/tertutup/bagian_A.md', 'w', encoding='utf-8').write(s)
