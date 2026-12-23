# KARTU SX3: revisi spec batch jasa dan transportasi
Baca `/home/claude/kartu/ATURAN-SX.md` dulu.
Berkas: `/home/claude/kerja/idx/spec/` OPS-62, OPS-63, OPS-64, OPS-67, OPS-68, OPS-79.
Temuan: B-31 sampai B-43; T12 (OPS-64), T13, T28, T29.
Khusus:
- OPS-64: lingkup **TB entitas induk** (laporan tersendiri, PSAK 227). Buang goodwill, kepentingan nonpengendali, dan langkah eliminasi. Metode per investee: biaya, ekuitas, nilai wajar lewat laba rugi, nilai wajar lewat OCI; varian entitas investasi (G512). Pinjaman ke anak dan bunganya, jasa manajemen ke anak sebagai pendapatan usaha.
- OPS-79: menjadi **angkutan berjadwal** (udara, kapal penumpang, kereta). Tulis berkas baru `OPS-79-scheduled-passenger-transport.json` (slug, file_code, title ikut) dan hapus `OPS-79-airlines.json`. Istilah netral kapasitas-km.
- OPS-68: engine E12 + E8; media luar ruang milik sendiri di luar paket (tulis di `batas`).
- OPS-67: refund pada peran agen mengurangi dana titipan dan utang pemasok, bukan pendapatan (B-38).
