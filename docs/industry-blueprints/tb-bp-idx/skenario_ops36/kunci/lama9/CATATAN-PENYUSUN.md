# CATATAN PENYUSUN KUNCI: OPS-36 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-36 dan `masukan/*.csv` apa adanya (masukan tidak diubah). Skrip: `/home/claude/skenario_ops36/kunci/hitung.py`, `tulis.py`, `kunci_md.py`; jalankan dengan `python3 -I`.

## A. Independensi

1. Isi registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, dan `skenario_ops36/tulis_masukan.py` tidak dibuka. Tidak ada mesin hitung yang dijalankan.
2. Dua sentuhan tanpa membaca isi: `wc` atas `OPS-36/*.md` ikut memperlihatkan jumlah baris dan ukuran `CATATAN-PAKET.md`; `ls` atas `skenario_ops36/` memperlihatkan nama `tulis_masukan.py`.
3. `hitung.py` awalnya ditulis penyusun kunci sebelumnya yang terputus. Isinya diperiksa baris demi baris terhadap KEBIJAKAN; tidak ditemukan salah hitung. Yang ditambahkan hanya pencatat masukan yang terpakai. `tulis.py` dan `kunci_md.py` baru. Pola lapis umum berasal dari `skenario_ops31/`, yang boleh dibaca.
4. KEBIJAKAN sendiri memuat angka hasil (utilisasi, pencapaian target, kas, revolver, beban menganggur). Kunci cocok dengan semuanya, tetapi kecocokan itu bukan bukti terpisah, karena asal angka di KEBIJAKAN tidak saya ketahui.
5. BP-SKEMA §1–§3 disebut KEBIJAKAN tetapi tidak dibaca (folder terlarang).

## B. Tafsiran yang dipakai

1. **`AKUN:SALDO_LABA` ditulis** sebagai saldo laba neraca (awal + laba bersih kumulatif − dividen, kredit), menurut O.2 "akun neraca lain = saldo neraca pos itu". Kunci OPS-31 tidak menulis baris ini. Bila TB mesin membiarkan saldo laba pada angka pembuka dikurangi dividen, selisihnya tepat laba bersih kumulatif: beda penyajian.
2. **`AKUN:IDLE`** berisi beban kapasitas menganggur kumulatif (hanya Maret), padahal biayanya juga sudah ada di akun menurut sifat (O.2 menyebut pencatatan dua kali ini). Uji neraca saldo mengeluarkan `IDLE`.
3. **Akun bernilai nol tetap ditulis 0** (mis. KIRIM, KOMISI, JUAL_KHUSUS, VARIANS_GUDANG, sembilan akun GA, DERIVATIF, KAS_DIBATASI_LAIN, PIUTANG_TALANGAN, UTANG_PPH_FINAL). Bila mesin tidak mengeluarkan baris itu, itu bukan selisih nilai.
4. **`UTANG_PPN` dan `UTANG_PPH` disajikan bruto**; `PPN_MASUK` dan `PPH25` kumulatif sejak Januari (O.2).
5. **K-27, pencapaian target** memakai unit dibeli kotor (termasuk yang diklaim saat terima), bulanan, tanpa batas atas; komponen dibagi 60/40 antar prinsipal.
6. **K-28c**: insentif, klaim, dan kompensasi dibagi menurut porsi pembelian; rabat memakai persen prinsipal sendiri. Jumlah kedua prinsipal sama dengan jumlah per produk (diuji).
7. **K-27, kompensasi** memakai stok unit akhir bulan lalu dan mengurangi nilai persediaan sebelum biaya rata-rata dihitung.
8. **K-15b**: jam awak per unit satu angka untuk semua produk. Ia menggeser porsi jam orang ke komponen, yang unitnya terbanyak; terpengaruh `UPAH_PRODUK` dan `OVH_PRODUK` per produk, bukan totalnya.
9. **K-31**: bagian tetap semua sepuluh pool terkena faktor serap, termasuk SDM tidak langsung, staf gudang, dan penyusutan.
10. **K-64**: nilai kini memakai 24 pembayaran 25 juta di muka walaupun isian pembayaran hanya ada untuk Februari dan Maret.
11. **K-65**: saldo pembuka 30 juta ÷ 12 bulan, karena sisa masa kosong.
12. **K-63**: laba pelepasan memakai nilai buku akhir Februari; Maret tanpa penyusutan kendaraan.
13. **K-103**: pengukuran kembali Maret (6 juta, liabilitas naik) dikurangkan dari arus kas operasi. Terbukti lewat kas metode langsung.
14. **Presentasi**: `kunci.csv` dibulatkan setengah menjauhi nol; `kunci_rinci.csv` dari pecahan tepat ke 6 desimal. Persen ditulis sebagai pecahan.

## C. Pos yang dilewati

- Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi.
- Akun `ELIMINASI` dan `MAP` tidak ditulis: jenis memo, KEBIJAKAN tidak memberi isinya selain "tanpa eliminasi".
- Masukan yang tidak dipakai hitungan, sesuai KEBIJAKAN: `L1.1.STATUS`, `L2.E1.HC_HARIAN` (memo), `L3.OPS36.KURS_ACUAN_PO` (memo). `L1.11.HARGA_AWAL`/`AKUM_AWAL` dan `L2.E1.BASIS_UPAH` di `isian.csv` adalah salinan; yang dipakai saldo di `saldo_awal.csv` dan atribut di `anggota.csv`.

## D. Yang tidak teruji oleh masukan ini

1. Cabang: plafon revolver mengikat, kebutuhan beli nol, PPN atau PPh lebih bayar, trip ditentukan muatan, utilisasi ruang sebagai acuan, utilisasi di atas 1, pelunasan revolver sebagian.
2. Input skenario L1.17, valas selain harga beli, PPh 29, rugi fiskal awal, bonus dibayar, biaya bersama entitas, provisi di luar isian kecil, derivatif, dan blok K-17.
3. Bulan aktual: varians dan semua pembanding aktual.
4. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan aritmetika, bukan hitungan kedua. Pemeriksaan yang terpisah: kas metode langsung, neraca saldo menurut sifat, dan hitung ulang lepas untuk server dan penyimpanan serta pencapaian target prinsipal perangkat Januari.
