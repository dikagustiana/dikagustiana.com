# REVISI 10, KEBIJAKAN PRD-60

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Tidak ada pos laporan dan tidak ada pos rinci yang berubah angkanya. Yang berubah hanya akun TB dan beberapa kalimat.

## K-nn yang berubah
- **Pembuka bagian B.** Dulu tidak ada angka yang dikunci saat kontrak ditandatangani. Sekarang ada satu pengecualian, yaitu nilai kontrak awal yang berasal dari anggaran. Paket ini tidak memakainya.
- **K-11 Nilai kontrak awal.** Nilai kontrak langsung mengikuti isian tiap bulan dan tidak pernah terkunci; ketiga kontrak paket ini memakai cara itu, jadi penurunan harga karena denda tetap berlaku mulai bulan perubahan. Nilai kontrak dari anggaran terkunci pada nilai bulan kontrak berlaku (bulan tanda tangan); kontrak bersaldo pembuka buku pesanan terkunci pada nilai bulan pertama horizon.
- **K-12 Harga kontrak per satuan item dan VO.** Pembagian ke item tetap memakai anggaran bulan itu, dan nilai VO sah tidak ikut terkunci. Angka tidak berubah.
- **K-29b Kapitalisasi biaya pengembangan.** Kapitalisasi kini diuraikan menjadi dua bagian, yaitu tenaga tidak langsung dan staf. Tiap bagian mengurangi pool-nya sendiri, dan jumlahnya sama dengan dulu. Di TB kedua bagian dicatat sebagai pengurang beban (kredit), lawan dari penambahan aset pengembangan.

## Bagian O dan P
- **O.1:** definisi `L2.E7.NILAI_KONTRAK_AWAL` dan `L2.E7.KAPITAL_PENGEMBANGAN` diperjelas. Daftar pos rinci tetap 40 pos; tidak ada yang diganti.
- **O.2, akun baru:** `KAPITALISASI_BIAYA` = kapitalisasi biaya pengembangan (K-29b), kredit, dijumlah dari Januari seperti akun laba rugi lain, sebelum amortisasi.
- **O.2, akun dihapus:** `K18_PROVISI_GARANSI` tidak ada lagi di daftar akun paket. Biaya perbaikan garansi hanya mengurangi `PROVISI_PEMELIHARAAN`, yang isinya tidak berubah (saldo provisi garansi, K-19b).
- **O.2, kalimat keseimbangan TB:** jumlah akun neraca kini nol setiap bulan, dengan `SALDO_LABA` = saldo laba laporan yang sudah memuat laba berjalan. Jumlah akun laba rugi berbeda dari laba bersih kumulatif hanya sebesar saldo `IDLE`.
- **O.3:** penanda kontrak sudah berlaku disebut sebagai memo. Saldo pembuka buku pesanan kini ikut menentukan kontrak mana yang sudah berlaku.
- **P:** tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` kini memuat penanda kontrak sudah berlaku dan nilai kontrak awal; keduanya tidak diisi di `masukan/saldo_awal.csv`, jadi dianggap nol.
