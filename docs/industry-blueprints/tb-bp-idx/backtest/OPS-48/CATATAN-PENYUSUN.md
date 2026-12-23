# CATATAN PENYUSUN: kunci OPS-48 (REKAAN)

Skrip: `/home/claude/skenario_ops48/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan `python3 -I`). `masukan/` dibaca apa adanya dan tidak diubah.

## A. Independensi

1. Tidak ada berkas terlarang yang isinya dibuka: registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`. Dari `skenario_ops48/tulis_masukan.py` hanya nama dan ukurannya yang terlihat lewat `ls`.
2. KEBIJAKAN menyebut BP-SKEMA §1–§3 sebagai bacaan pendamping. Berkas itu ada di folder terlarang, jadi tidak dibaca.
3. Lapis umum mengikuti pola `skenario_ops40/hitung.py` (diizinkan kartu), jadi tidak sepenuhnya mandiri dari kunci OPS-40. Bagian B sampai E ditulis baru.
4. KEBIJAKAN memuat beberapa angka hasil (kapasitas, malam terjual Maret, upah harian Januari, nilai kini sewa, penarikan rekening koran sekitar 1,02 miliar, kas Maret 1,5 miliar). Angka itu tidak dimasukkan ke skrip, tetapi terbaca sebelum menghitung. Hasil hitung cocok dengan semuanya.

## B. Tafsiran yang dipakai

1. **Tanda baris `AKUN:`.** Debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari.
2. **Akun bernilai nol.** Akun yang disebut nol di O.2 (termasuk semua `K17_*` dan tujuh akun `GA_*` yang tidak diisi) ditulis 0, bukan dilewati. Bila hasil mesin tidak memuat akun itu, bacalah sebagai nol.
3. **K-18, masa uang muka.** Masa yang dipakai adalah masa pada bulan penerimaan. Di masukan ini sama setiap bulan, jadi tidak berpengaruh.
4. **K-21, sel ruang pertemuan × OTA.** Ditulis 0 di `kunci_rinci.csv`, begitu juga banquet × OTA dan semua sel kosong lain.
5. **K-19a dan K-90.** Aset kontrak tidak mengurangi piutang. Akibatnya pendapatan kapasitas beberapa hari tercatat di keduanya. Diikuti apa adanya; memengaruhi `MK_ASET`, `AK_OPERASI`, dan kas.
6. **K-26, pembelian minimal nol.** Batas ini tidak pernah mengikat di ketiga bulan.
7. **K-31.** Faktor serap dikenakan ke bagian tetap semua sepuluh pool, termasuk penyusutan aset hak guna di pool 3.
8. **K-54, saldo pembuka utang bonus.** Nol di masukan; akrual mulai Januari.
9. **K-63.** Kendaraan operasional tidak disusutkan pada bulan pelepasan (Maret).
10. **K-64.** Nilai kini memakai pembayaran bulan mulai (18 juta) untuk 24 bulan walaupun isian `BAYAR_SEWA` hanya Februari dan Maret.
11. **K-84 dan akun PPh.** `UTANG_PPH` = −(utang PPh bertanda + saldo akun `PPH25`). PPh 29 mengurangi `UTANG_PPH`, tidak masuk `PPH25`.
12. **O.2, `SALDO_LABA`.** Memuat laba tahun berjalan dan dividen, jadi akun neraca TB saja sudah berjumlah nol. Jumlah seluruh akun TB, termasuk laba rugi, memang tidak nol.
13. **Kebijakan O.1, `BIAYA_OPS_KAMAR`.** Pembilangnya memuat beban pokok ruang pertemuan dan layanan, sedangkan pembaginya kapasitas kamar saja. Diikuti apa adanya.

## C. Yang dilewati

- `AKUN:KAPITALISASI_BUNGA`: nol di paket ini (revisi 11). `AKUN:HPP` sejak revisi 11 ditulis.
- `AKUN:ELIMINASI` dan `AKUN:MAP`: akun memo tanpa definisi isi di kebijakan.
- Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terhitung; tidak ada yang dilewati.

## D. Yang tidak teruji oleh masukan ini

- PPN (semua nol), skenario L1.17, valas, klaim, minimum tagihan, blok K-17, upah borongan, dan pembayaran bonus.
- Plafon rekening koran tidak pernah mengikat, dan PPh lebih bayar tidak terjadi.
- Isian `HARI_LIBUR`, `STATUS`, `JAM_ORANG_HARI`, dan `HC_HARIAN` tidak menggerakkan angka mana pun di kunci (K-05, K-06, K-23a).

## Revisi 11

Tidak ada K-nn yang mengubah hitungan; yang berubah hanya isi akun TB (O.2). Skrip yang diubah: `tulis.py` dan `kunci_md.py`; `hitung.py` tetap.

**Akun ditambah.** `HPP` = amenities, linen, dan suku cadang kamar + bahan makanan dan minuman restoran dan banquet yang dipakai, kumulatif sejak Januari, debit.

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 379.500.000 | 640.813.363 | 1.150.239.980 |

- `KAPITALISASI_BUNGA` nol di ketiga bulan, jadi tidak ditulis. Baris nol lama dibiarkan. Tidak ada baris akun lain yang berubah.
- Kontrol, tepat pada pecahan penuh tiap bulan: akun neraca berjumlah nol; akun laba rugi = −laba bersih kumulatif + `IDLE` (−1.141.589.442 | −1.511.150.842 | −3.290.113.783); `HPP` = stok pembuka + pembelian kumulatif − `PERS_BAHAN`.
- Bukti: ke-123 baris pos laporan di `kunci.csv` sama dengan kunci lama, dan `kunci_rinci.csv` sama byte demi byte. Kunci lama disimpan di `skenario_ops48/kunci/lama10/`. `masukan/` tidak berubah (md5 sama).
- Tafsiran baru yang berisiko: tidak ada.
