# CATATAN PENYUSUN KUNCI OPS-44

Kunci dihitung dari `KEBIJAKAN.md` dan `masukan/` apa adanya (masukan tidak diubah). Skrip: `/home/claude/skenario_ops44/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`). Lapis umum mengikuti pola `skenario_ops41/hitung.py`, dibaca ulang butir demi butir; bagian B sampai E ditulis baru.

## A. Tafsiran yang dipakai

1. **Presisi dan pembulatan (K-01).** Semua hitungan pecahan penuh. Saldo pembuka dipakai seperti tertulis (sudah bulat rupiah). `kunci.csv` dibulatkan ke rupiah per baris, jadi jumlah baris yang dibulatkan bisa berselisih 1 rupiah dari baris totalnya.
2. **K-112 harga VO (diganti di revisi 11).** VO dinilai pada tarif efektif item bulan VO dikerjakan, tidak lagi pada sebaran anggaran. Pembagi progres dan amortisasi mobilisasi (K-113, K-126) memakai anggaran **termasuk** VO kumulatif (225,03 M sejak Februari).
3. **K-126 mobilisasi kontrak utama.** Januari dibagi 224,4 M, Februari dan Maret 225,03 M; amortisasi bulan lalu tidak dihitung ulang.
4. **K-114.** Sisa biaya langsung = (anggaran termasuk VO − nilai terpasang kumulatif) × 1,02 untuk kontrak utama; kenaikan 2% tidak dikenakan pada sisa overhead.
5. **K-119 pelunasan uang muka.** Porsi uang muka kontrak utama (5%) tetap memotong termin walaupun tanda tangannya sebelum horizon. Uang muka hauling = nilai kontrak **awal** Januari × 10%; terminnya dari nilai **efektif** (hauling tanpa VO, jadi tidak berpengaruh).
6. **K-119 retensi Maret kontrak sewa alat.** Ditagih = saldo lalu + ditahan Maret, masuk dasar piutang bulan itu dan dikalikan faktor PPN di piutang (K-90), tetapi tidak masuk dasar PPN keluaran (K-80). Dampaknya: piutang Maret memuat PPN 11% atas retensi yang tidak pernah terutang. Diikuti sesuai K-90.
7. **K-22 target stok.** Pembilang pemakaian bulan berikut (Maret memakai Maret sendiri), pembagi hari kalender bulan **itu**.
8. **K-28.** Penyusutan 4 unit baru penuh di Februari dan Maret; unit baru menambah kebutuhan operator, unit-hari siap, dan premi asuransi mulai Maret (unit tersedia = unit akhir bulan lalu).
9. **K-11 alat bantu Maret.** Unit keluar Maret tidak mengurangi unit tersedia Maret.
10. **K-38, K-66.** Overhead tunai armada memuat perbaikan kerusakan **bruto**. Mobilisasi dan demobilisasi tidak masuk akrual, utang, maupun PPN.
11. **K-62.** Kendaraan sarana lapangan tidak disusutkan pada bulan pelepasan (Maret); peralatan bengkel baru disusutkan penuh mulai Februari. Akumulasi pembuka dipakai apa adanya walaupun untuk beberapa aset tidak sama dengan umur berjalan × penyusutan bulanan.
12. **K-64.** Bunga sewa Februari nol; bunga Maret dari liabilitas sesudah pembayaran Februari.
13. **K-65.** Saldo pembuka 9 juta dibagi 3 bulan; pembayaran Januari 36 juta dibagi 12 bulan, keduanya mulai Januari.
14. **K-82, K-84.** Saldo PPN Februari dan Maret negatif tetap di liabilitas modal kerja; setoran Maret nol. Utang PPh positif di ketiga bulan.
15. **Akun TB (O.2).** Semua 139 akun ditulis. `SALDO_LABA` memuat laba berjalan dan dividen. Akun yang tidak punya arus atau saldo ditulis nol menurut kalimat "Akun lain di `AKUN-TB.csv` bernilai nol"; ini termasuk `HPP`, `ELIMINASI`, dan `MAP`, yang tidak disebut satu per satu di O.2. `IDLE` mencatat ulang biaya yang sudah ada di akun sifat, jadi dikeluarkan dari uji neraca saldo.
16. **`kunci_rinci.csv`.** Kombinasi tanpa isian (misalnya jam operasi excavator hauling, tarif efektif item yang tidak ada di kontrak) ditulis 0.000000. Utilisasi, progres, dan persentase penyelesaian ditulis sebagai pecahan.

## B. Pos yang dilewati

Tidak ada. 41 pos laporan × 3 bulan, 139 akun × 3 bulan, dan 40 pos rincian terisi semua.

## C. Tentang independensi

- Tidak ada registry, mesin, hasil, `paket/`, `CATATAN-PAKET.md`, atau `tulis_masukan.py` yang dibuka. Nama `tulis_masukan.py` terlihat saat memeriksa apakah folder skrip sudah ada; isinya tidak dibaca.
- `KEBIJAKAN.md` sendiri memuat sejumlah angka hasil (misalnya faktor serap, beban menganggur, nilai VO, biaya armada kontrak utama Januari, premi operator, retensi ditagih). Angka itu tidak dipakai sebagai masukan, tetapi sesudah hitungan jadi dibandingkan dan cocok. Untuk pos tersebut kunci **bukan** bukti yang sepenuhnya buta.

## D. Yang tidak teruji oleh masukan ini

- Kerugian kontrak (K-119c), batas pembelian nol (K-22), revolver (K-71), rugi fiskal awal, dan PPh negatif tidak pernah aktif.
- Pelunasan uang muka selalu ditentukan termin × porsi; batas saldo uang muka tidak pernah mengikat.
- Persen penyelesaian 1 hanya terjadi karena sisa biaya nol, bukan karena dibatasi.
- Input skenario, valas, bulan aktual, varians, komisi, listing, dan blok K-14/K-17 kosong.
- `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan langkah, bukan hitungan kedua. Pemeriksaan terpisahnya: kas metode langsung, neraca saldo dari baris akun, dan identitas K-141.

## Revisi 11

Status: USULAN. Kunci dihitung ulang seluruhnya dari `KEBIJAKAN.md` dan `masukan/` yang sekarang; masukan tidak berubah (md5 sama sebelum dan sesudah). Skrip dan kunci sebelum revisi ada di `/home/claude/skenario_ops44/kunci/lama10/`; pembandingnya `banding_lama.py`.

**K-nn yang diubah di hitungan**
- K-27: piutang klaim = klaim bulan itu (paling banyak penuh) + bagian klaim bulan lalu (paling banyak penuh). Hasil 0; 96.000.000; 206.000.000. Cek hari klaim (memo) 0; -1; -1 hari, sesuai kebijakan.
- K-111: Januari penuh; sesudahnya nilai bulan lalu + kenaikan tarif × volume yang belum dikerjakan di awal bulan. `L2.E7.KURVA_S_KUM` dibaca dari `saldo_awal.csv`.
- K-112: VO dinilai pada tarif efektif bulan VO.
- K-131 dan K-133: tenaga langsung tanpa jam orang ditambahkan ke beban menganggur kontrak; nol di ketiga bulan. Bila kelak jam orang total nol, pembagian pool berbasis jam orang (K-132) di skrip juga perlu diatur; keadaan itu tidak ada di masukan ini.

**Butir revisi 10 yang ikut diperiksa.** Unit kelolaan dilepas, uang jalan dan kasbon, nilai kontrak dari anggaran beserta kuncinya, dan kapitalisasi biaya pengembangan tidak dihitung, tetapi skrip berhenti bila salah satu masukannya terisi. Akun baru `KAPITALISASI_BIAYA` ditulis nol di ketiga bulan.

**Pos yang berubah (kunci baru dikurangi kunci lama).** Januari tidak berubah.

| Pos | Februari | Maret |
|---|---|---|
| Nilai kontrak awal utama / hauling / sewa alat | 0 | -1.529.160.000 / -53.235.000 / -294.408.000 |
| Nilai VO sah kontrak utama | +472.444 | 0 |
| Piutang klaim | -109.714.286 | -6.903.226 |
| Pendapatan | +202.477 | -1.023.365.496 |
| Beban pokok (pemeliharaan sewa alat) | 0 | -1.472.040 |
| Laba sebelum pajak | +202.341 | -1.021.470.402 |
| Laba bersih | +157.825 | -796.746.913 |
| Kas akhir | +109.704.063 | +49.190.879 |
| Jumlah aset | +203.267 | -1.023.801.079 |

Pos lain yang ikut berubah: PPh, PPN keluaran dan saldo PPN, cadangan piutang, dasar piutang, pelunasan uang muka, retensi, aset dan liabilitas kontrak. EAC, persentase penyelesaian, progres, dan seluruh biaya armada maupun biaya kontrak tidak berubah.

**Pemeriksaan.** 111 identitas nol persis: aset = liabilitas + ekuitas, kas metode langsung, mutasi saldo, pool habis teralokasi ditambah menganggur, dan nilai kontrak awal yang dihitung lagi dengan jalan kedua (volume tiap bulan pada tarif saat dikerjakan + sisa volume pada tarif bulan itu). Jumlah akun neraca nol; jumlah akun laba rugi = saldo `IDLE` dikurangi laba bersih kumulatif.

**Tafsiran yang berisiko**
- Porsi volume kumulatif memakai isian porsi volume tanpa skenario dan tanpa VO, jadi VO 30.000 satuan tidak mengurangi volume yang belum dikerjakan.
- Item mobilisasi hauling dianggap selesai di Januari (porsi 1), jadi tidak ada sisa volumenya; tarifnya juga tanpa eskalasi.

**Independensi.** `KEBIJAKAN.md` memuat angka hasil untuk K-27, K-111, K-112, retensi Maret, dan beban menganggur. Angka itu dibandingkan sesudah hitungan jadi dan cocok, jadi untuk pos tersebut kunci bukan bukti yang sepenuhnya buta. Tidak ada berkas terlarang yang dibuka; nama berkas terlarang hanya terlihat di daftar isi folder paket.
