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
8. **K-15b**: jam awak per unit satu angka untuk semua produk; sejak revisi 10 pembaginya unit ditangani `muat dan kirim`. Ia menggeser porsi jam orang ke komponen, yang unitnya terbanyak; terpengaruh `UPAH_PRODUK` dan `OVH_PRODUK` per produk, bukan totalnya.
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

1. Cabang: plafon revolver mengikat, kebutuhan beli nol, PPN lebih bayar (PPh lebih bayar teruji sejak revisi 10), trip ditentukan muatan, utilisasi ruang sebagai acuan, utilisasi di atas 1, pelunasan revolver sebagian.
2. Input skenario L1.17, valas selain harga beli, PPh 29, rugi fiskal awal, bonus dibayar, biaya bersama entitas, provisi di luar isian kecil, derivatif, dan blok K-17.
3. Bulan aktual: varians dan semua pembanding aktual.
4. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan aritmetika, bukan hitungan kedua. Pemeriksaan yang terpisah: kas metode langsung, neraca saldo menurut sifat, dan hitung ulang lepas untuk server dan penyimpanan serta pencapaian target prinsipal perangkat Januari.

## E. Revisi 10

Dikerjakan penyusun pengganti dari skrip dan catatan penyusun sebelumnya. Masukan tidak berubah (md5 kelima berkas sama sebelum dan sesudah). Kunci dan skrip lama disimpan di `/home/claude/skenario_ops36/kunci/lama9/`; perbandingan lama lawan baru: `banding_lama.py` di folder skrip.

**K-nn yang diubah di hitungan**

1. **K-28b**: insentif = unit terjual semua kanal × MDF + unit terjual kanal `proyek special bid` × backend, keduanya sebelum retur. Insentif per unit menjadi hasil bagi. K-28c, K-37, K-83, K-84, K-71, K-70, K-95, K-96, dan K-103 dihitung ulang lewat rantainya; rumusnya tidak diubah.
2. **K-15b dan K-22**: pembagi jam awak menjadi jumlah unit ditangani `muat dan kirim` (K-21). Hasilnya sama tepat dengan kunci lama di ketiga bulan (10.290,843; 10.585,958; 8.312,760 unit), karena bobot keluar 1 dan bobot lain kosong.

**Pos kunci yang berubah (baru dikurangi lama, rupiah; dari angka yang sudah dibulatkan, jadi bisa meleset 1 rupiah)**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Insentif prinsipal, jumlah | −138.404.970 | −144.008.340 | −112.486.920 |
| Insentif: laptop dan desktop | −67.890.300 | −70.154.280 | −55.441.320 |
| Insentif: server dan penyimpanan | −51.456.750 | −54.235.500 | −41.724.000 |
| Insentif: perangkat jaringan | −19.057.920 | −19.618.560 | −15.321.600 |
| Klaim terhitung, prinsipal perangkat | −119.347.050 | −124.389.780 | −97.165.320 |
| Klaim terhitung, prinsipal jaringan | −19.057.920 | −19.618.560 | −15.321.600 |
| Klaim ditolak | −3.149.257 | −3.272.538 | −2.556.170 |
| Piutang prinsipal | −205.191.648 | −236.272.084 | −166.694.025 |
| Beban pokok penjualan | +135.255.713 | +140.735.802 | +109.930.750 |
| Beban keuangan | 0 | 0 | +496.492 |
| Laba sebelum pajak | −135.255.712 | −140.735.802 | −110.427.243 |
| Beban pajak kini | −29.756.257 | −30.961.877 | −24.293.993 |
| Laba bersih | −105.499.455 | −109.773.926 | −86.133.249 |
| Saldo utang PPh | −29.756.257 | −60.718.133 | −85.012.127 |
| Arus kas operasi | +69.935.936 | −109.655.366 | −180.005.301 |
| Saldo revolver | 0 | +39.719.430 | 0 |
| Kas akhir | +69.935.936 | 0 | −219.724.732 |
| Jumlah aset | −135.255.712 | −236.272.084 | −386.418.757 |

Komponen tidak punya backend, jadi insentifnya tetap. Di `kunci.csv` berubah 81 dari 459 baris; di `kunci_rinci.csv` 21 dari 597 baris (INSENTIF_RP, KLAIM_TERHITUNG, PIUTANG_PRINSIPAL). Susunan baris kedua berkas sama dengan sebelumnya.

**Pemeriksaan tambahan** di `periksa()`: `tb_awal` lawan `saldo_awal` per akun; mutasi utang PPh, PPN, pinjaman, saldo laba, dan piutang prinsipal yang dirantai dari saldo pembuka; jam orang `muat dan kirim` lawan jumlah trip × jam per trip; insentif dihitung per kanal. Semuanya nol tepat.

**Tafsiran dan kejanggalan**

1. Tidak ada tafsiran baru yang berisiko; contoh K-28b (78.870.700) cocok.
2. Kas Januari naik walaupun laba turun. Penyebabnya hari tagih (45 dan 60 hari) lebih panjang dari 31 hari, sedangkan piutang prinsipal pembuka tetap: insentif yang hilang memotong piutang lebih besar dari klaimnya. Ini akibat cara hitung K-28c, bukan salah hitung.
3. Kini utang PPh lebih bayar di ketiga bulan (−5,4; −6,3; −70,1 juta) dan tetap di liabilitas modal kerja menurut K-84.
4. Backend dibagi ke prinsipal menurut porsi pembelian (K-28c). Di masukan ini produk ber-backend masing-masing hanya punya satu prinsipal, jadi pembagian itu tidak teruji untuk backend.

**Independensi**: berkas terlarang tidak dibuka. `ls` atas folder paket memperlihatkan nama, ukuran, dan tanggalnya saja. KEBIJAKAN memuat beberapa angka hasil (kas, revolver); kunci cocok, tetapi angka itu tidak dipakai sebagai acuan hitung.
