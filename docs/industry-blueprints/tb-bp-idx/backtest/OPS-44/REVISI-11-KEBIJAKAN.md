# REVISI 11, KEBIJAKAN OPS-44

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: `penuh`.

**Ada angka yang berubah, di Februari dan Maret. Januari tetap.** Tiga aturan mengubah angka: piutang klaim armada, nilai kontrak saat indeks solar berubah, dan harga pekerjaan tambah. Satu aturan lagi (tenaga langsung tanpa jam orang) tidak mengubah angka apa pun di masukan ini. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang aturannya berubah
- **K-27 Piutang klaim.** Dulu klaim bulan itu dikalikan 60 hari dibagi hari kalender, sehingga saldo bisa lebih besar dari klaimnya. Sekarang klaim bulan itu dihitung paling banyak penuh, ditambah bagian klaim bulan lalu yang belum cair, juga paling banyak penuh. Klaim sebelum horizon dianggap cair di Januari.
- **K-111 Nilai kontrak awal.** Dulu seluruh volume kontrak dinilai ulang pada tarif bulan itu. Sekarang Januari dihitung penuh, dan sesudahnya perubahan tarif hanya mengenai volume yang belum dikerjakan di awal bulan, memakai porsi volume kumulatif sampai akhir bulan lalu. Pendapatan tetap diakui menurut persentase penyelesaian (K-115 tidak berubah).
- **K-112 Pekerjaan tambah.** Dulu harganya hasil sebaran nilai kontrak menurut bobot anggaran. Sekarang harganya tarif efektif kontrak untuk item itu di bulan pekerjaan tambah dikerjakan. Harga sebaran tinggal memo.
- **K-131 dan K-133 Tenaga langsung tanpa jam orang (tidak teruji).** Bila jam orang ketiga kontrak nol, biaya tenaga langsung bagian kontrak masuk beban kapasitas menganggur kontrak. Jam orang di masukan ini tidak nol, jadi tambahannya nol.

## Cek hari klaim bernilai minus 1 hari: bukan salah hitung
Cek memo baru di K-27 bernilai 0 di Januari, **minus 1 hari di Februari, dan minus 1 hari di Maret**. Sebabnya hari klaim 60 hari, sedangkan bulan itu ditambah bulan lalu hanya 59 hari kalender (Februari 28 + 31, Maret 31 + 28). Ini peringatan bahwa klaim yang lebih tua dari bulan lalu tidak ikut dihitung. Cek ini tidak masuk laporan dan tidak perlu dikoreksi.

## K-nn yang hanya kalimat atau angka contohnya disesuaikan
- **Uraian paket di pembuka, pembuka bagian B, K-08, K-110:** mengikuti K-111 dan K-112.
- **K-113:** saldo pembuka porsi volume kumulatif (`L2.E7.KURVA_S_KUM`) kini dipakai K-111, tidak lagi hanya cek memo. Progres tidak berubah caranya.
- **K-119:** angka contoh retensi ditagih Maret kontrak sewa alat.

Angka di K-95, K-100 sampai K-104, K-114 sampai K-119b, K-80 sampai K-84, dan K-90 ikut berubah lewat aturan di atas, tetapi caranya tetap.

## Bagian O dan P
- **O.1:** daftar pos rinci tetap 40, tidak ada yang diganti. Definisi yang berubah: `L2.E6.PIUTANG_KLAIM`, `L3.OPS44.TARIF_EFEKTIF` (nilainya tetap), `L2.E7.NILAI_KONTRAK_AWAL`, `L2.E7.NILAI_VO_SAH`, `L2.E7.IDLE` (nilainya tetap).
- **O.2:** tidak ada akun baru, dihapus, atau berganti nama. `ARM_PIUTANG_KLAIM` mengikuti K-27 yang baru. `IDLE` juga memuat tenaga langsung tanpa jam orang (nol di sini). Hubungan kontrol dinyatakan: jumlah akun neraca nol; jumlah akun laba rugi = saldo `IDLE` dikurangi laba bersih kumulatif. `IDLE` satu-satunya akun reklasifikasi tanpa lawan.
- **O.3:** memo baru cek hari klaim dan tenaga langsung tanpa jam orang kontrak.
- **P(b):** ditambah pembagi hari kalender bulan lalu (K-27); jumlah anggaran biaya langsung kini hanya untuk memo harga kontrak per item.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat empat baris tambahan: `L1.1.HARI_KAL`, `L2.E7.VOL_RAP`, `L3.OPS44.NILAI_TARIF`, dan `L3.OPS44.TARIF_EFEKTIF`. Keempatnya tidak diisi di `masukan/saldo_awal.csv` dan tidak dibutuhkan, karena Januari tidak memakai nilai bulan lalu untuk keempatnya. `L2.E7.KURVA_S_KUM` sudah ada di `masukan/saldo_awal.csv` dan kini wajib dibaca.
