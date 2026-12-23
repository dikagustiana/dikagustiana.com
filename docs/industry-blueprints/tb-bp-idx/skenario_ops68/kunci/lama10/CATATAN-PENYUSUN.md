# CATATAN PENYUSUN KUNCI OPS-68 (REKAAN)

Skrip: `/home/claude/skenario_ops68/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Berkas ini ditulis paling akhir. `masukan/` hanya dibaca, tidak diubah. Isi berkas ini berlaku untuk **revisi 10**; perubahan terhadap kunci sebelumnya ada di bagian F.

## A. Independensi

1. Dibaca: kartu tugas, arahan kerja 9, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G.md, `KONTRAK.md`, `KEBIJAKAN.md`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`, serta contoh OPS-54 (skrip, kunci, dan catatannya). `DAFTAR-INPUT.csv` tidak dibuka isinya.
2. Tidak ada berkas terlarang yang dibuka. Dua hal yang sempat terlihat: daftar judul bagian `TAMBAHAN-KUNCI-G.md` (hanya baris judul), dan nama berkas `skenario_ops68/tulis_masukan.py` lewat `ls` (isinya tidak dibuka).
3. **`KEBIJAKAN.md` sendiri memuat angka hasil** ("angka penanda", misalnya beban pokok kedua engine, beban menganggur, penarikan rekening koran Maret, utang PPh Februari). Angka itu terlihat sebelum skrip ditulis. Tidak satu pun dipakai sebagai masukan, tetapi kecocokan kunci dengan angka penanda bukan bukti independen bila penanda itu berasal dari mesin. Pencarian otomatis (revisi 10): 93 angka penanda; 87 ditemukan harfiah di keluaran kunci, 3 sama nilainya dan hanya beda jumlah desimal, 3 lagi (K-141) tidak ditulis di keluaran tetapi dicetak `tulis.py` dan sama.
4. Rumus lapis umum mengikuti pola hitung OPS-54, disesuaikan dengan setiap butir bertanda † di OPS-68. Bagian B sampai E ditulis baru.

## B. Tafsiran yang dipakai

1. **Baris `AKUN:`**: debit positif, kredit negatif; akun laba rugi kumulatif. Semua 139 akun yang isinya disebut O.2 ditulis, termasuk akun bernilai nol. `SALDO_LABA` = minus saldo laba akhir bulan yang sudah memuat laba berjalan dan dividen, jadi akun neraca saja sudah berjumlah nol.
2. **Pos rincian bersatuan %** (`UTIL_PENENTU`, `TERSERAP_PCT`) ditulis sebagai pecahan (0,872266), bukan 87,2266.
3. **`L2.E8.PDPT_NETO`** ditulis untuk semua pasangan lini × kanal; pasangan yang tidak dijual bernilai 0.
4. **Akrual beban, utang lain-lain, PPN masukan** memakai overhead tunai yang sama (K-66) untuk ketiganya; komisi, selisih tagihan, dan biaya bersama antarentitas tidak ikut.
5. **`L2.E12.UPAH_KANAL`** dan upah kreatif memakai biaya SDM LANGSUNG penuh (gaji, lembur, upah harian kedua engine, THR, bonus, BPJS).
6. **Sewa (K-64)**: nilai kini memakai pembayaran bulan mulai untuk 36 bulan walaupun pembayaran hanya diisi Februari dan Maret, sesuai bunyi kebijakan.
7. **Tersedia deposit (K-28b)**: deposit dibayar bulan itu ikut dapat dipakai bulan itu juga (Februari 300 juta habis).
8. **Rugi fiskal awal** dikurangkan sekali dari angka kumulatif, bukan tiap bulan.
9. **Register aset**: saldo pembuka `L1.11.HARGA` dan `L1.11.AKUM` diuji sama dengan `HARGA_AWAL` dan `AKUM_AWAL`.

## C. Perlakuan yang tampak janggal secara akuntansi (dihitung persis menurut kebijakan, tidak dibetulkan)

1. **K-142, penjualan internal mengurangi pembelian bahan** (70,56 / 35,28 / 80,262 juta), padahal tidak pernah ada di dalamnya. Akibatnya PPN masukan dan utang usaha bahan terlalu rendah. Contoh Januari: PPN masukan kurang 6.985.440 dan utang usaha 75.043.974.
2. (Dicabut di revisi 10: utang gaji engine K-134 dihapus.)
3. **K-90, saldo pembuka piutang agen masih memuat PPN atas nilai media penuh**, sedangkan saldo akhir bulan tidak. Selisihnya menjadi kas masuk Januari dan pemulihan cadangan Januari, padahal bukan kejadian usaha bulan itu.
4. **K-119 dan K-80, uang muka kontrak kena PPN hanya 97%** (dikalikan 1 − porsi internal), walaupun uangnya diterima penuh dari pelanggan. Uang muka pengiklan (K-26) tetap tanpa PPN dan tidak dikurangkan dari piutang luar ruang.
5. **K-15 dan K-20, promo mengurangi pendapatan tetapi tidak mengurangi tagihan, piutang, atau dasar PPN**.
6. **K-90, faktor hari di atas 1** (45 ÷ 28, 45 ÷ 31) dikenakan pada tagihan bulan itu saja, jadi saldo piutang ikut naik turun lebih tajam daripada tagihan sebenarnya.
7. **K-32, unit digital dalam satuan seribu tayang** dijumlah apa adanya dengan slot dan titik, sehingga digital menerima hampir seluruh pool 4, 6, dan 8 engine media.
8. **K-141, upah harian kedua engine dijumlah lalu dibagi 25 : 75**, sehingga tiap engine memikul sebagian upah harian engine lain.
9. **K-14, rebate tidak dibalik saat refund**, walaupun nilai media yang mendasarinya batal.
10. **K-81, PPN masukan yang tidak dapat dikreditkan (10%) tidak dibebankan ke pos mana pun**. Akun beban karena itu tanpa bagian PPN tersebut.
11. **K-17 dan K-22, dana titipan pengiklan tetap di kas biasa**; kas akhir Maret (2.181.945.140) memuat titipan pengiklan.

## D. Pos dan akun yang tidak ditulis

- Akun `ELIMINASI` dan `MAP`: menurut O.2 tidak dihitung di TB paket ini.
- Semua 41 pos laporan dan 40 pos rincian ditulis untuk ketiga bulan. Tidak ada yang dilewati.

## E. Tidak teruji oleh masukan ini

- Batas nol pada setoran titipan (K-22), setoran utang pemilik media (K-23), pembelian blok, dan pembelian bahan (tidak pernah mengikat, kecuali pembelian blok di tiga kanal agen yang stok pembukanya 1 unit).
- Penarikan rekening koran (K-71; sejak revisi 10 tidak terjadi lagi), beban promo di atas pendapatan kanal (K-15), sisa liabilitas kontrak di akhir bulan, saldo PPN lebih bayar, plafon rekening koran yang mengikat, PPh tahun berjalan yang terpotong nol.
- Skenario, valas, pengiriman, listing, aset pengembangan, dan blok engine media di K-17 (semuanya kosong).
- Uji kas metode langsung yang terpisah tidak dibuat. Yang diuji: neraca seimbang, akun neraca TB berjumlah nol, dan laba dari akun menurut sifat sama dengan laba laporan sesudah alokasi.

## F. Revisi 10

Kunci sebelumnya disimpan di `skenario_ops68/kunci/kunci_rev9.csv` dan `kunci_rinci_rev9.csv` untuk perbandingan ini.

**K-nn yang diubah di hitungan:** K-20 dan K-90 (PPN di dalam piutang media = dasar PPN × porsi kredit × tarif), K-80 dan K-119 (uang muka kontrak masuk dasar PPN keluaran), K-115 (× unit ditagih ÷ unit dikerjakan), K-134 dan K-96 (utang gaji engine dibuang). Akun `K8_HPP` diisi biaya bahan, `KAPITALISASI_BIAYA` ditulis nol karena O.2 menyebutnya, `K8_UTANG_GAJI` dibuang. K-128 tidak mengubah angka.

**Perubahan utama terhadap kunci lama (baru − lama, Rp):**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 0 | 0 | −4.263.311 |
| Beban penjualan | −7.533.151 | 1.360.132 | −2.704.763 |
| Laba usaha dan laba sebelum pajak | 7.533.151 | −1.360.133 | −1.558.548 |
| Beban PPh | 1.657.293 | −299.229 | −342.881 |
| Laba bersih | 5.875.858 | −1.060.903 | −1.215.667 |
| PPN keluaran | 64.020.000 | 0 | 95.561.036 |
| Setoran PPN | 0 | 64.020.000 | 0 |
| Saldo PPN | 64.020.000 | 0 | 95.561.036 |
| Utang PPh | 1.657.293 | 1.358.064 | 1.015.184 |
| Kas | 1.233.816.517 | 925.603.461 | 181.945.140 |
| Aset modal kerja | −1.171.510.437 | −943.160.728 | −1.385.643.628 |
| Liabilitas modal kerja | −73.569.778 | −152.372.222 | −42.670.851 |
| Jumlah aset | 62.306.079 | −17.557.268 | −1.203.698.488 |
| Jumlah liabilitas | −73.569.778 | −152.372.221 | −1.337.297.775 |
| Ekuitas | 135.875.858 | 134.814.954 | 133.599.286 |
| Arus kas operasi | 1.233.816.517 | −308.213.056 | 550.968.601 |
| Arus kas pendanaan | 0 | 0 | −1.294.626.923 |

EBITDA berubah sebesar laba usaha (beda pembulatan paling banyak 1 rupiah). Ekuitas memuat kenaikan saldo laba pembuka 130.000.000 dari masukan. Penarikan rekening koran Maret (1.294.626.923) hilang.

Pos rinci yang berubah: `L2.E8.PDPT_TAGIH_DINAS` proyek (Maret −4.263.311), `L3.OPS68.SELISIH_MODAL_KERJA_MEDIA` (−1.179.043.587; −949.333.746; −1.394.521.409); `L2.E12.PPN_PIUTANG` baru; `L2.E8.UTANG_GAJI` dibuang.

**Tafsiran baru yang berisiko:**
1. `L2.E12.PPN_PIUTANG` luar ruang memakai nilai ditagih penuh × porsi kredit × 11%, jadi piutangnya tetap tagihan kredit × 1,11.
2. Porsi internal (3%) dikenakan juga pada uang muka kontrak diterima, sesuai bunyi K-119.
3. `KAPITALISASI_BIAYA` ditulis sebagai baris nol karena tercantum di tabel O.2; `ELIMINASI` dan `MAP` tetap tidak ditulis.

**Uji tambahan:** mutasi saldo PPN, utang PPh, imbalan kerja, provisi, pinjaman, sewa, biaya dibayar di muka, THR dan bonus; jumlah identitas menjadi 147, semuanya nol. Akun laba rugi TB tanpa `IDLE` dan `K8_BENCH` kini tepat sama dengan minus laba bersih kumulatif tanpa koreksi bahan.

**Independensi:** tidak ada berkas terlarang yang dibuka untuk revisi ini. Angka penanda baru di `KEBIJAKAN.md` (kas sebelum rekening koran, PPh, cadangan, PPN tagihan) terbaca sebelum skrip diubah dan tidak dipakai sebagai masukan.
