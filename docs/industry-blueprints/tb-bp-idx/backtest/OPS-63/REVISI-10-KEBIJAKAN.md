# REVISI 10: perubahan kebijakan OPS-63

Berkas ini boleh dibaca penyusun kunci. Isinya hanya perubahan terhadap KEBIJAKAN sebelum revisi; aturan lengkapnya ada di `KEBIJAKAN.md`. Bagian yang tidak disebut di sini tidak berubah.

## K-nn yang aturannya berubah
- **K-15 Penagihan ulang biaya perjalanan.** Hanya perjalanan untuk pekerjaan yang ditagih yang ditagih balik. Biaya perjalanan dikalikan porsi tagih balik **dan** perbandingan unit ditagih terhadap unit dikerjakan lini itu.
- **K-19 Penagihan di muka konsultasi.** Dasar piutang tetap. Dasar PPN keluaran sekarang butir tersendiri (butir 7): dasar tagihan ditambah penagihan di muka yang diterima bulan itu, keduanya dikurangi porsi penjualan internal. Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon.
- **K-34 Utang gaji tenaga jasa di engine.** Dihapus seluruhnya; nomornya tidak dipakai lagi.
- **K-56 Utang gaji.** Rumusnya tetap, tetapi sekarang satu-satunya utang gaji di model.
- **K-80 PPN keluaran.** Kanal konsultasi memakai K-19 butir 7. Uang muka kedua engine kena PPN sekali, pada bulan diterima, dan saldo pembukanya tidak kena lagi.
- **K-96 Liabilitas modal kerja.** Utang gaji tenaga jasa engine tidak ada lagi di dalamnya.
- **K-142 dan K-144 Eliminasi dan penjumlahan engine.** Dasar piutang dan dasar PPN kanal jam orang sekarang dua angka yang berbeda. Liabilitas operasi lain konsultasi hanya liabilitas kontrak.

## K-nn yang aturannya bertambah tetapi tidak mengubah angka di masukan ini
- **K-28 Aset pengembangan.** Saldo pembuka diamortisasi hanya bila isian sisa masa diisi. Isian itu kosong, jadi saldo pembuka tetap tidak diamortisasi. Kapitalisasi sekarang punya akun lawan di TB.
- **K-111 Nilai kontrak awal.** Nilai kontrak yang berasal dari anggaran terkunci pada nilai bulan kontrak berlaku (kontrak bersaldo pembuka: bulan pertama horizon). Nilai kontrak langsung tetap mengikuti isian tiap bulan; kedua kontrak di paket ini memakai nilai langsung. Kalimat pembuka B.2 disesuaikan.
- **K-119 Uang muka proyek.** Hanya ditambah pernyataan bahwa saldo pembuka uang muka sudah dipungut PPN-nya sebelum horizon.

## K-nn yang hanya kalimat atau angka contohnya disesuaikan
- **K-02:** utang gaji tenaga jasa keluar dari daftar saldo pembuka.
- **K-71:** keterangan kas Maret sebelum penarikan rekening koran.
- **K-83:** contoh beban pajak kini Februari.

## Bagian O dan P
- **Akun TB baru:** `KAPITALISASI_BIAYA` (pengurang beban, kredit) sebesar biaya SDM yang dikapitalisasi.
- **Akun TB berganti isi:** `K8_HPP` sekarang berisi biaya perangkat dan lisensi yang dipakai (sebelumnya tidak muncul). `K8_PDPT_ULANG` mengikuti K-15.
- **Akun TB dihapus:** `K8_UTANG_GAJI` dan `K18_PROVISI_GARANSI`. Biaya perbaikan garansi hanya mengurangi `PROVISI_PEMELIHARAAN`.
- **Hubungan TB dengan laporan:** jumlah akun laba rugi sekarang berbeda dari laba bersih hanya sebesar beban tenaga menganggur dan beban kapasitas menganggur; jumlah akun neraca nol.
- **Pos rincian:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (dasar PPN keluaran konsultasi per kanal). Jumlahnya tetap 40.
- **Bagian P(b):** dua pembagi dijaga ditambahkan (unit dikerjakan di K-15, sisa masa di K-28).

## Berkas masukan yang berubah
- `isian.csv`: baris `L3.OPS63.HARI_GAJI_E8` (3 hari) dibuang.
- `saldo_awal.csv`: baris `L2.E8.UTANG_GAJI` (30.000.000) dibuang; `L1.13.SALDO_LABA` dari 1.863.641.646 menjadi 1.893.641.646.
- `tb_awal.csv`: baris `K8_UTANG_GAJI` (kredit 30.000.000) dibuang; `SALDO_LABA` kredit dari 1.863.641.646 menjadi 1.893.641.646.
- `anggota.csv` dan `periode.csv` tidak berubah.

`DAFTAR-INPUT.csv`, `POS-SALDO.csv`, dan `AKUN-TB.csv` disegarkan menurut perubahan di atas.
