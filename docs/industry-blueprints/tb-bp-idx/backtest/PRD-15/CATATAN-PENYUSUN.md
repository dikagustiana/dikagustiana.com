# CATATAN PENYUSUN KUNCI PRD-15

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd15/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`). Masukan dibaca apa adanya dari `masukan/` dan tidak diubah. Angka desimal panjang (volume transfer, resep kemasan 0,694444444444 dan 0,925925925926) dipakai persis seperti tertulis.

Bahan yang dibaca: `TAMBAHAN-KUNCI-G.md` (baris 1–21), kartu tugas, `KONTRAK.md`, `KEBIJAKAN.md` PRD-15, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`, serta pola PRD-03 (`skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py`, `PRD-03/kunci.csv`). Tidak ada berkas terlarang yang dibuka.

## Pemeriksaan sendiri
- `tb_awal.csv` berjumlah nol; setiap akun sama dengan jumlah baris `saldo_awal.csv` yang dipetakan; neraca pembuka seimbang.
- Tiap bulan: aset = liabilitas + ekuitas (selisih 0); kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung yang dihitung terpisah (selisih 0).
- Mutasi bahan, barang jadi, WIP, dan ikutan menutup; overhead per produk + beban menganggur = jumlah pool (dasar) + bagian kegiatan, untuk E3 dan E2; upah langsung E3 = 0,6 × SDM LANGSUNG dan E2 = 0,4 × SDM LANGSUNG.
- Semua id `isian.csv` ada di `DAFTAR-INPUT.csv`; id `saldo_awal.csv` ada di `POS-SALDO.csv`; semua pos `POS-LAPORAN.csv` ada di `kunci.csv` dan semua baris `AKUN:` memakai kunci `AKUN-TB.csv`; id `kunci_rinci.csv` sama persis dengan `POS-RINCI.csv`.
- Narasi KEBIJAKAN cocok dengan hitungan: utilisasi press Januari 0,762, faktor serap E3 Januari 0,896; satu shift press dibuka Februari; press Maret 0,995; sortir sanitasi 0,903 / 1,348 / 1,181 dengan shift Februari dan Maret; faktor serap E2 = 1; pembelian ubin lantai E2 (Rp) = penjualan internal E3 di ketiga bulan.

## Kalimat KEBIJAKAN yang ambigu dan tafsiran yang dipakai
1. **K-65, cicilan saldo pembuka biaya dibayar di muka.** Sisa masa saldo awal kosong, jadi cicilan = 24 juta ÷ masa manfaat 12 = 2 juta per bulan; ditambah cicilan bayaran Januari 48 juta ÷ 12 = 4 juta. Pos terpengaruh: BEBAN_UMUM, PREPAID, MK_ASET, AKUN:AMORT_PREPAID.
2. **K-62, lini press dan kiln.** Akumulasi awal register (5,3 miliar) tidak sama dengan 72 bulan × (16 miliar ÷ 180). Penyusutan tetap dihitung (harga perolehan − nilai sisa) ÷ umur = 88.888.888,89 per bulan, dan umur dihitung dari TGL 2021-01 (masih berjalan). Pos terpengaruh: pool 3 kedua engine, persediaan, HPP, PENY_TOTAL.
3. **K-63, truk pengiriman.** Dilepas Maret tanpa penyusutan Maret; akumulasi per akhir Februari 375.625.000; rugi = 520 juta − (900 juta − 375,625 juta) = −4.375.000 (masuk LAIN; AKUN:LABA_JUAL_ASET ditulis +4.375.000 karena saldo debit).
4. **Akun TB (KONTRAK §9 dan pola PRD-03).** AKUN:UTANG_PPN ditulis bruto = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), AKUN:PPN_MASUK = PPN masukan kumulatif; AKUN:UTANG_PPH = −(awal + beban pajak kini kumulatif), AKUN:PPH25 = PPh 25 kumulatif. AKUN:SALDO_LABA dan AKUN:AKUM_OCI tidak ditulis (isi akun saldo laba TB di tengah tahun tidak dijelaskan; OCI nol).
5. **Akun laba rugi O.2 (kumulatif sejak Januari).** GAJI_POKOK = gaji + tunjangan + lembur kelima kelompok; UPAH_HARIAN = upah harian dan borongan kedua engine + biaya shift kedua engine; OVH_LISTRIK/AIR/PEML_MESIN = bagian dasar + bagian kegiatan kedua engine; ENERGI = energi proses kedua engine; HPP = beban pokok produk kedua engine sebelum eliminasi; PENJUALAN memuat kanal transfer pada 62.000/m²; PENY = penyusutan register semua tujuan, PENY_ROU terpisah. Akun bernilai nol yang disebut O.2 (AFKIR, VARIANS, PAJAK_TANGGUHAN, JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR) ditulis 0.
6. **Pos rinci berdimensi.** Ditulis untuk semua kombinasi anggota engine itu, termasuk kombinasi tanpa volume (granit × transfer; paket × toko bangunan) yang bernilai 0, dan BIAYA_SHIFT untuk semua tahap/stasiun (0 bila tanpa shift cadangan). Indeks mengikuti urutan kolom `dimensi` (`p=…|c=…`, `p=…|s=…`); pos berdimensi `-` berindeks kosong. Utilisasi ditulis sebagai pecahan. HARGA_SERI, REND_SORTIR, REWORK_E3, RESEP_CETAKAN ditulis sama di tiap bulan.
7. **K-23b, "bulan berikut" untuk target stok ikutan di Maret** memakai m² terbentuk Maret sendiri (K-03).
8. **K-133 butir 1 per produk.** Upah harian per produk E2 = jam orang produk di pengeringan × 24.000 + unit keluar slip casting produk × 9.000, × indeks upah; jumlahnya = pos rinci UPAH_VARIABEL E2.
9. **Pembulatan.** `kunci.csv` dibulatkan ke rupiah, setengah menjauhi nol; `kunci_rinci.csv` 6 desimal dengan aturan yang sama.

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN dan POS-RINCI dihitung.

## Syarat P
Menurut TAMBAHAN-KUNCI-G, bagian P tidak lagi memuat syarat skenario dan masukan sudah ditetapkan; tidak ada syarat yang perlu dipenuhi penyusun kunci. Semua pembagi yang "tidak dijaga" bernilai tidak nol pada masukan ini.

## Belum diuji oleh masukan ini
Skenario (SKEN_*) dan valas; PPN atau PPh lebih bayar (saldo negatif); laba kumulatif negatif; pembagi dijaga yang bernilai nol (pool tanpa basis, jam tersedia nol, stok nol); uang muka, provisi, derivatif, kas dibatasi, pengukuran kembali imbalan kerja; varians aktual; blok engine tidak hidup (K-17, K-117).

## Revisi 11

- Perubahan: satu akun TB baru, `AKUN:BIAYA_DISERAP`. K-34 dan K-134 hanya berubah kalimat; hitungan lain tidak disentuh.
- Isi: upah langsung + energi proses + overhead per produk, kedua engine (K-33, K-28, K-32, K-133, K-128, K-132); kredit ikutan tidak dikurangkan. Ditulis negatif, kumulatif sejak Januari. Diuji lewat jalan kedua (bagian O, butir Pemeriksaan): SDM tiga kelompok pabrik + penyusutan PABRIK + overhead tunai K-66 (termasuk energi) − menganggur. Selisih nol tepat tiap bulan.
- `KAPITALISASI_BIAYA`, `K3_HAK_BAHAN`, dan `K3_BEBAN_HAK_BAHAN` masuk `AKUN-TB.csv` tetapi bernilai nol menurut kebijakan; barisnya tidak ditambahkan. K-17 hanya menambah blok kosong, tidak dihitung.

| Bulan | `AKUN:BIAYA_DISERAP` | Jumlah akun neraca | Jumlah akun laba rugi | Minus laba bersih kumulatif | Saldo `IDLE` |
|---|---|---|---|---|---|
| 2027-01 | -1.900.961.022 | 0 | -467.135.831 | -493.261.976 | 26.126.144 |
| 2027-02 | -4.345.893.245 | 0 | -897.398.664 | -923.524.808 | 26.126.144 |
| 2027-03 | -6.703.930.521 | 0 | -1.646.639.518 | -1.672.765.666 | 26.126.144 |

- Kontrol TB lulus tepat (pecahan penuh) di `tulis.py`: akun neraca berjumlah nol; akun laba rugi = minus laba bersih kumulatif + `IDLE`. `SALDO_LABA` tetap tidak ditulis di `kunci.csv`; di kontrol neraca nilainya diambil dari pos `L1.13.SALDO_LABA`. Akun lain di `AKUN-TB.csv` yang tidak ditulis bernilai nol; bila tidak, kontrol ini gagal.
- Bukti tidak ada yang ikut berubah: dibanding salinan lama (`/home/claude/skenario_prd15/kunci/lama10/`), `kunci.csv` hanya bertambah tiga baris itu, dan `kunci_rinci.csv` sama byte demi byte.
- Tafsiran baru yang berisiko: tidak ada. Masukan tidak diubah. Tidak ada berkas terlarang yang dibuka. Yang perlu diakui: `ls` atas folder paket memperlihatkan nama (bukan isi) berkas terlarang, dan bagian penulis kebijakan di `tugas/TAMBAHAN-KUNCI-G.md` ikut terbaca (aturan kerja umum, tanpa rumus atau angka).
