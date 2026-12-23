# REVISI 10, KEBIJAKAN OPS-44

Berkas ini boleh dibaca penyusun kunci. Status: USULAN.

**Tidak ada angka yang berubah.** Beberapa aturan engine armada (E6) dan kontrak (E7) diperbaiki, tetapi cabang yang diperbaiki tidak tersentuh masukan ini. Semua pos laporan, pos rinci, dan akun TB yang sudah ada tetap sama, jadi kunci tidak perlu dihitung ulang. Yang berubah hanya kalimat, ditambah satu akun TB baru bernilai nol. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **Pembuka bagian B.** Dulu tidak ada angka yang dikunci saat kontrak ditandatangani. Sekarang nilai kontrak yang berasal dari anggaran bisa terkunci; di paket ini nilai kontrak diisi langsung, jadi tidak ada yang terkunci.
- **K-14 Blok armada yang tidak hidup.** Ditambah dua aturan untuk blok yang kosong. Pertama, unit kelolaan yang dilepas tidak disusutkan lagi mulai bulan lepas itu sendiri; porsi yang dilepas dihitung rata-rata per kelas alat. Kedua, uang jalan dibayar tunai lewat kasbon, jadi tidak berakrual, tidak berutang, dan tidak berPPN masukan; bebannya tetap di beban pokok.
- **K-38 Angka armada yang dipakai lapis umum.** Ditegaskan bahwa uang jalan tidak termasuk overhead tunai armada.
- **K-111 Tarif efektif dan nilai kontrak awal.** Nilai kontrak langsung mengikuti isian tiap bulan dan tidak pernah terkunci. Nilai kontrak dari anggaran terkunci pada nilai bulan kontrak berlaku; kontrak bersaldo pembuka terkunci pada nilai bulan pertama horizon. Angka nilai kontrak di masukan ini tetap, termasuk kenaikan Maret karena indeks solar.
- **K-117 Blok kontrak yang tidak hidup** dan **K-144 Penjumlahan ekspor.** Kapitalisasi biaya pengembangan kontrak kini punya akun pengurang beban sendiri. Porsinya kosong, jadi nilainya nol.

## Bagian O dan P
- **O.1:** daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E6.PENY_UNIT`, `L2.E6.IF_OVH_TUNAI`, dan `L2.E7.NILAI_KONTRAK_AWAL` diberi keterangan tambahan; nilainya tetap.
- **O.2:** akun baru `KAPITALISASI_BIAYA` (kontrak, pengurang beban, kredit), nol di ketiga bulan.
- **O.3:** memo armada ditambah porsi unit kelolaan dilepas, harga perolehan yang ikut dilepas, harga perolehan yang masih dimiliki, dan dasar penyusutannya; memo kontrak ditambah penanda kontrak sudah berlaku.
- **P(b):** porsi unit dilepas memakai pembagi yang sama dengan nilai buku per unit, dan nol pada keadaan yang sama.

## Cabang yang tidak teruji masukan ini
- pelepasan unit kelolaan: tidak ada unit kelolaan yang dilepas (unit keluar alat bantu di Maret adalah unit lama);
- uang jalan dan kasbon: kosong;
- nilai kontrak dari anggaran dan kuncinya: ketiga kontrak bernilai langsung;
- kapitalisasi biaya pengembangan: porsinya kosong.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat tiga baris memo baru: `L2.E6.BRUTO_BARU`, `L2.E7.KONTRAK_BERLAKU`, dan `L2.E7.NILAI_KONTRAK_AWAL`. Ketiganya tidak diisi di `masukan/saldo_awal.csv` dan dianggap nol.
