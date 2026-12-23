# CATATAN PENYUSUN KUNCI OPS-43 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-43 dan `masukan/*.csv` yang sudah ada; masukan tidak dibuat ulang dan tidak diubah. Skrip: `/home/claude/skenario_ops43/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Independensi

1. Dibaca: arahan dan kartu tugas, bagian "Untuk PENYUSUN KUNCI" di `TAMBAHAN-KUNCI-G.md`, `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-*.csv`, `AKUN-TB.csv`, `masukan/`, serta contoh OPS-40 yang diizinkan (skrip hitung, `CATATAN-PENYUSUN.md`, sebagian `kunci.csv` dan `kunci_rinci.csv`).
2. Tidak ada berkas terlarang yang dibuka. Tidak ada mesin hitung yang dijalankan selain skrip penyusun.
3. BP-SKEMA disebut kebijakan sebagai bacaan pendamping tetapi berada di folder terlarang, jadi tidak dibaca.
4. Lapis umum mengikuti pola `skenario_ops40/hitung.py`, lalu diubah menurut butir bertanda † (antara lain saldo PPN, PPh, dan pajak tangguhan bertanda). Kesalahan pola yang sama-sama ada di OPS-40 tidak akan terlihat dari kunci ini.

## B. Tafsiran

1. **Akun bernilai nol (O.2).** Ditulis eksplisit bernilai 0: `VARIANS`, `KIRIM`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `UM_BELI`, `PIUTANG_TALANGAN`, `K5_UTANG_PUNGUT`, `K5_INSENTIF_TANGGUH`, `K5_ASET_SEWA_GL`, `K5_PROP_INV`, semua `K17_*`, dan enam akun GA yang tidak diisi. `UTANG_PPH_FINAL`, `DERIVATIF`, dan `KAS_DIBATASI_LAIN` tidak disebut satu per satu di O.2; ditulis 0 karena K-68 dan K-86 menyatakan bloknya tidak dipakai.
2. **`AKUN:SALDO_LABA`** ditulis sebagai saldo laba neraca akhir bulan (sudah memuat laba bersih berjalan dan dividen), menurut baris "akun neraca lain" di O.2. Karena itu akun neraca TB berjumlah nol sendiri, tanpa akun laba rugi. OPS-40 tidak menulis akun ini.
3. **`AKUN:LAIN_LAIN`** = input lain-lain + uang jaminan dipotong. Beban provisi hanya di `PROVISI_BEBAN`.
4. **K-20, ketersediaan.** Pembaginya hari jual × jam operasi satu unit. Jam turun dermaga Februari (24 jam) mengurangi seluruh 250 meter secara proporsional.
5. **K-10b.** Porsi hari bebas dihitung per pelanggan dari dwell tunggal 7 hari. Tarif diterapkan ke semua m²-hari terjual, termasuk hari bebas.
6. **K-18.** Penerimaan Januari Rp300 juta bermasa 3 diperhitungkan Rp100 juta per bulan mulai Januari. PPN atas penerimaan terutang di Januari, dan aritmetika arus kas tidak langsung membuat PPN itu ikut diterima tunai di Januari.
7. **K-19a.** Aset kontrak tidak mengurangi piutang, jadi bagian pendapatan itu tercatat di keduanya. Diikuti apa adanya.
8. **K-52.** Upah TKBM dihitung atas seluruh ton walaupun tipe alat berbasis JAM, jadi alat menimbulkan upah harian dan TKBM sekaligus.
9. **K-28.** Dasar solar adalah jam alat terjual, bukan jam alat K-23a; di masukan ini sama (faktor 1).
10. **K-29a dan K-31.** Faktor serap tidak dikenakan pada bagian mengikuti kegiatan. Bagian variabel pool 4 sampai 6 dihitung dari bagian dasar saja.
11. **K-64.** Pembayaran Februari Rp12 juta dipakai untuk 24 bulan dalam nilai kini; pembayaran Februari seluruhnya pokok.
12. **K-65.** Amortisasi = Rp20 juta ÷ 12 + Rp60 juta ÷ 12 per bulan sejak Januari.
13. **K-103.** Pengukuran kembali Rp5 juta (Maret) menjadi pengurang di arus kas operasi, supaya kenaikan liabilitas nonkas tidak menjadi kas.
14. **`L3.OPS43.F_PERAWATAN`** memakai pool 6 sesudah indeks inflasi, dasar dan mengikuti kegiatan, ditambah suku cadang yang dipakai.
15. **Pembulatan.** `kunci.csv` ke rupiah terdekat (setengah menjauhi nol); `kunci_rinci.csv` 6 desimal.

## C. Hal di masukan yang perlu diketahui

1. `L2.E5.HC_HARIAN` = 25, di bawah kebutuhan operator Januari (30,2) dan Februari (35,4). K-23a menyebutnya pembanding saja, jadi tidak memengaruhi kunci.
2. Rekening koran lunas di Januari dan tidak ditarik lagi, sesuai K-71.

## D. Pos dan akun yang dilewati

- Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi.
- Akun yang tidak ditulis: `KAPITALISASI_BUNGA` (nol, revisi 11), `ELIMINASI`, dan `MAP` (akun memo tanpa definisi isi).

## E. Tidak teruji oleh masukan ini

Skenario L1.17, valas, minimum kontrak, penarikan dan plafon rekening koran, saldo PPN atau PPh lebih bayar, rugi fiskal, pajak tangguhan negatif, pembayaran bonus, uang muka lapis umum, setoran modal, bulan AKTUAL, dan semua blok K-17.

`KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi bukan hitungan kedua. Pemeriksaan yang memakai jalur lain adalah kas metode langsung, beban pokok menurut sifat, dan laba rugi TB lawan laba bersih; ketiganya cocok tepat.

## Revisi 11

Tidak ada K-nn yang mengubah hitungan; yang berubah hanya isi akun TB (O.2). Skrip yang diubah: `tulis.py` dan `kunci_md.py`; `hitung.py` tetap.

**Akun ditambah.** `HPP` = suku cadang alat + air bersih jasa kapal yang dipakai, kumulatif sejak Januari, debit.

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 186.666.667 | 388.333.333 | 533.581.294 |

- `KAPITALISASI_BUNGA` nol di ketiga bulan, jadi tidak ditulis. Baris nol lama dibiarkan. Tidak ada baris akun lain yang berubah.
- Kontrol, tepat pada pecahan penuh tiap bulan: akun neraca berjumlah nol; akun laba rugi = −laba bersih kumulatif + `IDLE` (−629.178.779 | −1.290.924.496 | −1.494.111.141); `HPP` = stok pembuka + pembelian kumulatif − `PERS_BAHAN`.
- Bukti: ke-123 baris pos laporan di `kunci.csv` sama dengan kunci lama, dan `kunci_rinci.csv` sama byte demi byte. Kunci lama disimpan di `skenario_ops43/kunci/lama10/`. `masukan/` tidak berubah (md5 sama).
- Tafsiran baru yang berisiko: tidak ada.
