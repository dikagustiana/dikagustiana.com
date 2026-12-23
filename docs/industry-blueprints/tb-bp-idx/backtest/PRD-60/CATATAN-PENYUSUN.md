# CATATAN PENYUSUN KUNCI: PRD-60 (REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `PRD-60/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv` (hanya kepala), `AKUN-TB.csv`, `masukan/*.csv` PRD-60 (dibaca apa adanya, tidak diubah), dan pola OPS-46 yang diizinkan (`skenario_ops46/hitung.py`, `tulis.py`, `kunci_md.py`, `OPS-46/CATATAN-PENYUSUN.md` bagian awal, satu cuplikan `OPS-46/kunci_rinci.csv`). Skrip: `/home/claude/skenario_prd60/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`). Keluaran: `kunci.csv` (447 baris data sejak revisi 10; dulu 444), `kunci_rinci.csv` (306 baris data), `KUNCI.md`, berkas ini.

## A. Pengakuan soal independensi

1. Tidak ada isi berkas terlarang yang dibuka atau dibaca: tidak registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `banding*.csv`, `skenario_prd60/tulis_masukan.py`, dan tidak ada berkas lain di `/home/claude/tugas/` selain kartu dan bagian "Untuk PENYUSUN KUNCI" di `TAMBAHAN-KUNCI-G.md` (bagian lain hanya terlihat judulnya lewat `grep '^#'`). Tidak ada mesin hitung yang dijalankan.
2. Pengakuan jujur: satu perintah `wc -l` dengan glob `PRD-60/*.md PRD-60/*.csv OPS-46/*.md OPS-46/*.csv` sempat **mencantumkan nama dan jumlah baris** `PRD-60/CATATAN-PAKET.md`, `OPS-46/SELISIH.md`, `OPS-46/MUTASI.csv`, `OPS-46/banding.csv`, `OPS-46/banding_rinci.csv`. Isinya tidak dibaca. Tidak ada `ls` pada folder paket.
3. `masukan/` PRD-60 tidak dibuat ulang dan tidak diubah.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **(Tidak berlaku lagi sejak revisi 10, lihat bagian F.)** **Neraca saldo tidak seimbang sebesar kapitalisasi kumulatif (O.2, K-29b).** O.2 mencatat `GAJI_POKOK`, `THR`, `BONUS`, `BPJS_*` penuh "sebelum dibagi ke ... aset pengembangan", dan `K18_ASET_PENGEMBANGAN` = saldo aset pengembangan, tanpa akun lawan untuk kapitalisasi. Akibatnya jumlah baris `AKUN:` (tanpa `IDLE`) − saldo laba awal + dividen = kapitalisasi kumulatif − perbaikan garansi kumulatif. Kebijakan hanya menyebut selisih kedua (K18_PROVISI_GARANSI). Penyusun menulis akun persis seperti O.2 dan memeriksa bahwa selisihnya tepat sebesar itu. Terpengaruh: tidak ada pos laporan.
2. **(Tidak berlaku lagi sejak revisi 10: akun dihapus.)** **`AKUN:K18_PROVISI_GARANSI`** = −(biaya perbaikan garansi kumulatif), sesuai kalimat O.2, terpisah dari `PROVISI_PEMELIHARAAN` (= saldo provisi garansi yang sudah dikurangi perbaikan). Bila mesin tidak mengisi akun ini, selisih 40 / 95 juta di Feb / Mar.
3. **`AKUN:IDLE`** ditulis sebagai beban kapasitas menganggur kumulatif (reklasifikasi; ia tidak ikut uji neraca saldo).
4. **(SALDO_LABA ditulis sejak revisi 10; ELIMINASI dan MAP tetap dilewati.)** **`AKUN:SALDO_LABA` tidak ditulis.** O.2 tidak menyebut isinya; KONTRAK butir 9 bisa dibaca sebagai saldo laba laporan (sudah termasuk laba berjalan) atau saldo awal − dividen. Dilewati, seperti OPS-46. `ELIMINASI` dan `MAP` adalah akun memo; dilewati.
5. **Nilai kini sewa (K-64)** memakai pembayaran sewa bulan mulai (Februari 45 juta) sebagai pembayaran tetap sepanjang 36 bulan, anuitas di muka, tarif 11% ÷ 12.
6. **Amortisasi pengembangan (K-29b)** dimulai di bulan kapitalisasi itu sendiri: Jan = kap Jan ÷ 60; Feb = (kap Jan + Feb) ÷ 60; Mar = tiga bulan ÷ 60. Saldo pembuka aset pengembangan nol.
7. **`L3.PRD60.FSLI_19`** = Σ kontrak (pendapatan bulan itu ÷ nilai kontrak efektif bulan itu × estimasi denda bulan itu); hanya kontrak sistem pertahanan bukan nol.
8. **`L3.PRD60.TARIF_JAM_MEMO`** = (Σ upah langsung + Σ overhead kontrak) ÷ jam orang total semua item (apa pun basis upahnya).
9. **`L3.PRD60.KURS_BEDA_MEMO`** = Σ harga dolar × jumlah diterima (satuan, K-21) × (kurs bulan itu − 16.000).
10. **`L2.E7.HARGA_BAHAN`** untuk bahan rupiah = harga lokal; untuk elektronik = harga dolar × kurs bulan itu.
11. **Jam orang (K-27†)** = volume terpasang × jam orang per satuan (sudah dalam jam) × (1 − porsi subkon); jam orang per hari hanya memo. Upah harian (K-52) = jam orang item JAM (sesudah subkon) × tarif × indeks upah.
12. **Pool 3** = penyusutan register PABRIK (mesin perkakas, oven, sel uji mulai Feb) + penyusutan hak guna hanggar (PABRIK, mulai Feb). Kendaraan operasional pabrik sudah habis umur (2022-01 + 60 bulan), tidak disusutkan, dilepas Maret: laba 45 − (330 − 300) = 15 juta.
13. **Serah terima akhir purna jual Maret**: progres fisik dan POC tepat 1 di Maret (kurva tiap item berjumlah 100%), posisi neto kontrak nol; retensi ditahan Jan–Mar ditagih Maret bersama termin terakhir dan ikut dikalikan (1 + porsi kena PPN × tarif) di piutang (K-90).
14. **Uang muka purna jual** = nilai kontrak awal Jan 11 miliar × 20% = 2,2 miliar; pelunasan dari termin 330 / 770 / 1.100 juta menghabiskan saldo tepat di Maret.
15. **Tanda baris `AKUN:`**: debit positif, kredit negatif; `UTANG_PPN` bruto (saldo awal + keluaran kum − setoran kum) dengan `PPN_MASUK` terpisah; `UTANG_PPH` = utang laporan + PPh 25 kum dengan `PPH25` terpisah (O.2). Akun yang kosong menurut kebijakan ditulis nol (`PENJUALAN`, `KIRIM`, `VARIANS_KONTRAK`, `UM_JUAL`, `PIUTANG_TALANGAN`, `DERIVATIF`, `KAS_DIBATASI_LAIN`, `UTANG_PPH_FINAL`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`).

## C. Pos yang dilewati

- `AKUN:ELIMINASI`, `AKUN:MAP` (lihat B.4). Semua pos POS-LAPORAN dan POS-RINCI ditulis.

## D. Pemeriksaan sendiri (semua lulus, pecahan penuh)

- 156 identitas: aset = liabilitas + ekuitas tiap bulan; kas tidak langsung = kas langsung; kas akhir = kas awal + arus kas bersih; mutasi biaya kum, pendapatan kum, uang muka, retensi, posisi neto, provisi garansi, provisi kerugian, nilai terpasang, stok, saldo bahan, cadangan usang, aset pengembangan; pool (dasar) = alokasi + menganggur; bagian bertarif habis ke kontrak; SDM LANGSUNG = Σ upah langsung; SDM TL + staf = pool 1 + pool 2 + kapitalisasi.
- Neraca pembuka dari `saldo_awal.csv` seimbang (34.393.250.556) dan selaras dengan `tb_awal.csv` (jumlah nol).
- Jumlah aset = liabilitas + ekuitas: Jan 38.056.153.071; Feb 40.866.253.140; Mar 37.060.569.220. Kas akhir: Jan 10.140.632.700; Feb 5.111.766.385; Mar 1.500.000.000 (rekening koran ditarik 470.860.796).
- Pos kunci.csv ada di POS-LAPORAN atau AKUN-TB; id kunci_rinci.csv sama persis dengan POS-RINCI, jumlah baris per id sesuai dimensi × 3 bulan.

## E. Yang belum diuji / belum selesai

- Pembagi dijaga bernilai nol tidak terjadi di masukan ini (sesuai P(b)); cabang nolnya di skrip tidak teruji.
- Beban dan provisi kerugian kontrak nol sepanjang horizon (EAC < nilai kontrak), seperti dinyatakan K-19c.

## F. Revisi 10

Dikerjakan penyusun pengganti dari skrip lama, KEBIJAKAN yang direvisi, dan `masukan/` yang tidak berubah (md5 kelima berkas sama sebelum dan sesudah). Salinan kunci dan skrip lama: `/home/claude/skenario_prd60/kunci/lama9/`.

**K-nn yang diubah di hitungan**
- K-11: nilai kontrak langsung mengikuti isian tiap bulan; ditambah aturan kunci nilai kontrak dari anggaran dan penanda kontrak sudah berlaku. Ketiga kontrak bernilai langsung, jadi angkanya sama.
- K-12: tidak ada hitungan yang berubah; skrip kini memeriksa bahwa isian VO memang kosong.
- K-29b: kapitalisasi dihitung sebagai dua bagian (tenaga tidak langsung 46.829.494 dan staf 44.721.622 per bulan), masing-masing mengurangi pool 1 dan pool 2. Jumlahnya tetap 91.551.116 per bulan.
- O.2: susunan akun TB dan uji keseimbangannya.

**Baris kunci yang berubah (Januari / Februari / Maret)**
- Masuk `AKUN:KAPITALISASI_BIAYA`: -91.551.116 / -183.102.233 / -274.653.349.
- Masuk `AKUN:SALDO_LABA`: -7.120.918.895 / -8.312.996.056 / -8.573.978.197. Dulu dilewati karena isinya tidak disebut; kini O.2 menyebutnya sama dengan saldo laba laporan.
- Keluar `AKUN:K18_PROVISI_GARANSI`: 0 / -40.000.000 / -95.000.000.
- Tidak ada pos laporan, akun lain, atau baris `kunci_rinci.csv` yang berubah.

**Pemeriksaan**
- 156 identitas nol; `tb_awal` selaras dengan `saldo_awal`; saldo PPN dan utang PPh dari akun TB sama dengan laporan.
- Baru: jumlah akun neraca tepat nol tiap bulan; jumlah akun laba rugi = laba bersih kumulatif (berlawanan tanda) + saldo IDLE, tepat.

**Tafsiran yang berisiko**
- `REVISI-10-KEBIJAKAN.md` menyebut satu akun baru, sedangkan kunci menambah dua baris akun. `SALDO_LABA` ditulis karena isinya kini jelas di O.2; akun itu sendiri sudah lama ada di AKUN-TB.

**Cabang yang tidak teruji di masukan ini**
- Nilai kontrak dari anggaran dan penguncian nilainya (K-11), termasuk kontrak bersaldo buku pesanan dan kontrak lama tanpa buku pesanan.
- Perhitungan VO (K-12): isian kosong; skrip berhenti bila isian itu suatu saat diisi, karena rumus VO tidak ditulis.
- Porsi biaya bersama selain 1 pada kapitalisasi (K-29b).

**Pengakuan:** satu `ls -la` pada folder PRD-60 menampilkan nama dan ukuran berkas terlarang (antara lain `MUTASI.csv`, `SELISIH.md`, `banding*.csv`, `CATATAN-PAKET.md`); isinya tidak dibuka.
