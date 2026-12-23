# CATATAN PENYUSUN KUNCI: OPS-58 (REKAAN)

Skrip: `/home/claude/skenario_ops58/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Masukan hanya dibaca, tidak diubah.

## A. Independensi

1. Yang dibaca: arahan 9 dan kartu kunci OPS-58, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G (judul bagian lain ikut terlihat, isinya tidak), `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv` (hanya kolom id, lewat skrip), `POS-*.csv`, `AKUN-TB.csv`, `masukan/*.csv`, serta contoh OPS-40 yang diizinkan (`hitung.py`, `tulis.py`, `kunci_md.py`, sebagian kunci dan catatannya).
2. Tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, atau berkas terlarang lain yang dibuka. `ls` atas `skenario_ops58/` memperlihatkan nama `tulis_masukan.py`; isinya tidak dibuka. `ls` atas `masukan/` dijalankan. `wc` atas `*.csv` di folder paket hanya mengenai lima daftar yang diizinkan (jumlah barisnya cocok dengan total).
3. BP-SKEMA §1–§3 disebut kebijakan sebagai pendamping, tetapi ada di folder terlarang, jadi tidak dibaca.
4. KEBIJAKAN memuat beberapa angka hasil (kapasitas, utilisasi, beban menganggur Januari dan Maret, nilai kini sewa, revolver, pajak kini Februari, laba pelepasan). Kunci cocok dengan semua angka itu, tetapi kecocokan itu bukan bukti yang terpisah dari kebijakan.

## B. Tafsiran yang dipakai

1. **K-19a dan K-90.** Aset kontrak dihitung ulang tiap bulan dan tidak mengurangi piutang, jadi sebagian pendapatan tercatat di keduanya. Diikuti apa adanya. Terpengaruh: `ASET_KONTRAK`, `MK_ASET`, `AK_OPERASI`, kas.
2. **K-18.** Bagian yang diperhitungkan memakai masa pada bulan penerimaan (3 bulan), mulai bulan penerimaan. Saldo pembuka 400 juta tidak bergerak. Terpengaruh: `DIAKUI_MUKA`, `SALDO_MUKA`, piutang, PPN keluaran.
3. **K-80.** PPN atas mobilisasi yang diterima di muka terutang saat diterima, sedangkan liabilitasnya dicatat tanpa PPN. PPN itu dianggap ikut diterima tunai; tidak ada penyesuaian tambahan di arus kas.
4. **K-31.** Untuk pool 7 dan 8: bagian tetap tak terserap + bagian variabel + bagian terserap, sehingga masuk penuh satu kali (tidak dihitung ganda).
5. **K-29a dan memo perawatan.** `PERAWATAN_PER_HARI_RIG` memakai seluruh pool 6 (dasar + kegiatan) sebelum faktor serap, ditambah suku cadang yang dipakai.
6. **K-64.** Nilai kini memakai pembayaran bulan mulai untuk 24 bulan, walau masukan mengisi Februari dan Maret saja. Bunga Maret = saldo akhir Februari × 1%.
7. **K-82 dan K-84.** Saldo PPN dan utang PPh bertanda, seluruhnya di liabilitas. Di masukan ini keduanya positif di ketiga bulan, jadi cabang lebih bayar tidak teruji.
8. **K-103.** Pengukuran kembali imbalan kerja Maret (5 juta) dikurangkan dari arus kas operasi.
9. **O.2, akun TB.** Debit positif, kredit negatif. Biaya operasi menurut sifat; `IDLE` tercatat lagi di akunnya sendiri. Akun neraca saja sudah berjumlah nol tiap bulan karena `SALDO_LABA` memuat laba berjalan; akun laba rugi di luar itu tidak menyambung ke laba laporan (sesuai O.2).
10. **`LAIN_LAIN`.** Hanya input lain-lain (kredit); laba pelepasan dan provisi di akunnya masing-masing.
11. **`POTONGAN_HENTI_PCT` dan `TARIF_LAYANAN_NETO`.** Porsi henti ditulis sama untuk ketiga kode tagih. `TARIF_LAYANAN_NETO` nol untuk sel tanpa tarif kontrak.
12. **`BACKLOG`.** Tarif operasi masukan, tanpa faktor skenario (kosong).
13. **Pembulatan.** Setengah menjauhi nol; `kunci.csv` ke rupiah, `kunci_rinci.csv` ke 6 desimal.

## C. Pos yang dilewati

- `AKUN:HPP`: O.2 menyatakan akun ini tidak muncul di TB paket ini.
- `AKUN:ELIMINASI` dan `AKUN:MAP`: akun memo yang tidak didefinisikan di kebijakan.

Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi. Akun yang disebut nol di O.2 ditulis nol.

## D. Tidak teruji oleh masukan ini

1. Saldo PPN dan PPh lebih bayar; plafon revolver mengikat; aset pajak tangguhan negatif.
2. Skenario L1.17, valas di luar mata bor, minimum tagihan, uang jaminan, uang muka lapis umum, semua blok K-17, PPh final, setoran modal, pencairan pinjaman, upah harian, luas rig.
3. Penerimaan mobilisasi yang habis masanya (horizon hanya tiga bulan); pembelian bahan yang terpotong menjadi nol; bulan aktual dan varians.
4. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi bukan hitungan kedua. Pemeriksaan silang yang terpisah hanya identitas di bagian 6 `KUNCI.md`, termasuk kas metode langsung.

Isian yang tidak dibaca `hitung.py`: hari libur, status, jenis fasilitas, tarif jam harian, jam dan jumlah pekerja harian (pembanding atau teks), dan hari kontrak tersisa (dibaca `tulis.py` untuk backlog).
