"""Menyusun bagian_A.md dari OPS-48 (registry L1, L2-IF, L2-E5 identik); tiap penggantian harus kena tepat sekali."""
T = '/home/claude/backtest/'
s = open(T + 'OPS-55/tertutup/sumber_OPS48_bagian_A.md', encoding='utf-8').read()
def g(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
g('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-48 (hotel: kamar per malam dan ruang pertemuan per sesi, dengan restoran, banquet, serta minibar dan laundry)',
  '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-55 (taman rekreasi air dan wahana: kuota pengunjung per hari dan slot venue acara, dengan belanja pengunjung)')
i = s.index('Paket: lapis 1'); j = s.index('\n', i)
s = s[:i] + 'Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-55 (harga tiket dengan premi musim, kompensasi jam henti wahana, penerimaan di muka tiket dan venue dari porsi penjualan, tiket hangus, belanja per pengunjung, komisi agen). Satu engine, tanpa eliminasi antar-engine.' + s[j:]
i = s.index('- **tipe** = sumber daya'); j = s.index('\n---', i)
s = s[:i] + '''- **tipe** = sumber daya yang dijual: `kuota pengunjung`, `slot venue`;
- **satuan waktu** = satu pengunjung selama satu hari (orang-hari, selanjutnya "pengunjung") untuk kuota; satu slot acara untuk venue;
- **kanal** = `kanal loket`, `kanal online`, `kanal agen`;
- **lini layanan** (belanja pengunjung) = `makanan dan minuman`, `merchandise`, `wahana berbayar`, semuanya dalam transaksi;
- **pungutan** = pajak hiburan daerah atas tiket dan sewa venue;
- **uang muka** = tiket online, tiket agen, dan sewa venue yang dibayar di muka; **tiket hangus** = tiket yang tidak dipakai (K-19). Keduanya pos yang berbeda;
- **kompensasi** = pengembalian sebagian nilai tiket karena wahana berhenti; di engine disebut klaim (K-12).
''' + s[j:]
s = s.replace('OPS-48', 'OPS-55')
g('Satuan jual kapasitas adalah malam dan sesi; satuan layanan adalah cover, pax, dan transaksi; bahan dalam satuan masing-masing; energi dalam kWh, m³, dan kg. Tidak ada pembulatan di langkah antara: kamar, malam terjual, cover, dan orang boleh pecahan.',
  'Satuan jual kapasitas adalah pengunjung (orang-hari) dan slot; satuan layanan adalah transaksi; bahan dalam satuan masing-masing (bahan kimia dalam kg); energi dalam kWh dan m³. Tidak ada pembulatan di langkah antara: pengunjung, slot, transaksi, dan stok boleh pecahan.')
g('uang muka, deposit, pungutan', 'kompensasi, uang muka, tiket hangus, pungutan')
g('pembanding kebutuhan operator', 'pembanding kebutuhan staf')
g('dan energi langsung listrik, air, dan gas (K-28)', 'dan energi langsung listrik dan air (K-28)')
g('tarif kamar dan ruang, tarif ketiga layanan, harga ketiga bahan, beban penjualan khusus,', 'harga tiket (kenaikan musiman masuk lewat premi musim, K-10), tarif venue, harga ketiga belanja, harga ketiga bahan, beban penjualan khusus,')
g('permintaan malam dan sesi (SKEN_VOL); tarif kamar, tarif ruang, dan tarif layanan (SKEN_HARGA)', 'permintaan pengunjung dan slot (SKEN_VOL); harga tiket efektif, tarif venue, dan harga belanja (SKEN_HARGA)')
open(T + 'OPS-55/tertutup/bagian_A.md', 'w', encoding='utf-8').write(s)
