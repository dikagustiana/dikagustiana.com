# CATATAN PENYUSUN KUNCI: OPS-30 (data rekaan, engine E1)

Bahan: `KONTRAK.md`, `KEBIJAKAN.md` OPS-30, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` OPS-30 (hanya dibaca, tidak diubah), dan contoh OPS-31 yang diizinkan (`KEBIJAKAN.md`, `CATATAN-PENYUSUN.md`, `kunci.csv` untuk daftar akun, `skenario_ops31/hitung.py` dan `tulis.py`). Skrip: `/home/claude/skenario_ops30/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. `hitung.py` membaca `masukan/` langsung (bukan menyalin angka), sehingga nilai kunci sama persis dengan masukan.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA), `kartu/`, `specs56/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_ops30/tulis_masukan.py`, atau berkas lain yang sudah ada di `skenario_ops30/`. Di `tugas/` hanya kartu, arahan, dan bagian "Untuk PENYUSUN KUNCI" (plus judul berkas) dari `TAMBAHAN-KUNCI-G.md` yang dibaca.
2. Untuk membandingkan lapis umum, saya membuat dua salinan sementara bagian F–N KEBIJAKAN OPS-31 dan OPS-30 di `/tmp` (buatan sendiri, sudah dihapus).
3. `ls` dijalankan hanya pada `backtest/OPS-30/masukan/`, `skenario_ops30/kunci/` (belum ada), dan `skenario_ops31/`.

## B. Kalimat kebijakan yang ambigu dan tafsiran yang dipakai

1. **K-82†, K-84†, K-85† (saldo bertanda).** Saldo PPN dan utang PPh masuk liabilitas modal kerja apa adanya (bertanda), pajak tangguhan masuk jumlah aset bertanda. Pada masukan ini ketiganya positif tiap bulan, jadi tafsiran ini tidak menggeser angka. Terpengaruh bila salah: `L1.15.MK_LIAB`, `TOTAL_ASET`.
2. **K-15b dan K-32 (jam awak dalam basis).** Jam awak per unit dikirim dipakai sebagai jam orang per unit `muat dan kirim` untuk tiap produk, sehingga ikut jam orang per produk (basis pool 1–2 dan upah layan K-33), jam orang aktivitas (utilisasi), dan upah harian (K-52). Terpengaruh: `OVH_PRODUK`, `BIAYA_LAYAN`, `UPAH_VARIABEL`, `UTILISASI`, `L1.15.HPP`.
3. **K-18 dan K-29/K-30/K-31 (listrik toko di pool listrik).** Bagian dasar pool listrik = listrik toko + DC × indeks inflasi, dipecah 30% variabel / 70% tetap, ikut faktor serap; bagian tetapnya menambah beban menganggur Maret. Bagian bertarif (2.500 per jam alat) tidak ikut pemisahan. Terpengaruh: `IDLE` Maret (12.552.685), `OVH_PRODUK`.
4. **K-31 (cakupan bagian tetap).** Bagian tetap kesepuluh pool (termasuk SDM tidak langsung, staf, penyusutan PABRIK) dikali faktor serap. Faktor serap Maret = 0,805791… ÷ 0,85 = 0,947990.
5. **K-65† (saldo pembuka prepaid).** 6 juta ÷ 12 = 0,5 juta per bulan sejak Januari, berhenti bila habis; ditambah 1 juta per bulan dari pembayaran Januari. Terpengaruh: `BEBAN_UMUM`, `AKUN:AMORT_PREPAID`, `AKUN:PREPAID`.
6. **K-64† (sewa).** Nilai kini = anuitas di muka 24 × 15 juta pada 1% per bulan; bunga Februari nol, bunga Maret dari saldo akhir Februari; pembayaran sesuai isian per bulan. Penyusutan hak guna mulai Februari, masuk beban penjualan.
7. **K-56 (utang gaji).** Upah harian dan borongan ikut dasar utang gaji LANGSUNG, tidak ikut dasar BPJS, THR, bonus.
8. **K-28c.** Klaim terhitung memuat kompensasi penurunan harga (hanya barang berpendingin Februari) menurut porsi pemasok; unit hilang trimming tidak diklaim. Kas dari pemasok = klaim bersih − kenaikan piutang.
9. **K-25.** Hari tunggu, siklus, pengaman, dan stok tambahan memakai isian bulan itu; Maret memakai penjualan Maret (K-03). Kebutuhan positif di semua produk dan bulan (batas nol tidak menyentuh).
10. **Baris `AKUN:`.** Debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari menurut sifat (O.2): `HPP` hanya HPP barang; `GDG_*` = bagian dasar + bagian bertarif; SDM semua kelompok termasuk karyawan toko. `IDLE` adalah reklasifikasi dari akun sifat, jadi dikeluarkan dari uji neraca saldo (sama dengan OPS-31). `AKUN:SALDO_LABA` tidak ditulis (mengikuti OPS-31). `PPH25` = PPh 25 + PPh 29 kumulatif (PPh 29 kosong). Akun yang menurut O.2 bernilai nol ditulis 0: `KIRIM`, `KOMISI`, `LISTING`, `CKPN`, `CKPN_BEBAN`, sembilan akun GA kosong, `BEBAN_GARANSI`, `VARIANS_GUDANG`, `PDPT_JASA`, `HPP_JASA`, `JASA_MANAJEMEN`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `PIUTANG_TALANGAN`, `UTANG_PPH_FINAL`, `DERIVATIF`, `KAS_DIBATASI_LAIN`. `ADP` ditulis menurut saldo (100 juta di Januari, nol sesudah siap pakai). Neraca saldo dari baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen = nol tiap bulan.
11. **K-71†.** Januari: kas sebelum RK jauh di atas 400 juta, RK 100 juta dilunasi penuh; bunga RK Januari = 100 juta × 15% ÷ 12.

## C. Hasil pemeriksaan sendiri (semua selisih nol, presisi pecahan)

- Aset = liabilitas + ekuitas: Jan 5.877.057.918; Feb 7.140.814.306; Mar 5.693.805.637.
- Kas: 2.600.000.000 → 3.209.625.188 → 3.737.574.685 → 2.859.285.454; kas awal + arus kas bersih = kas akhir, dan sama dengan kas metode langsung.
- Mutasi unit dan Rp persediaan menutup; unit layak = kebutuhan; saldo Rp = stok × biaya rata-rata; pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; SDM LANGSUNG = upah layan produk; jam awak = jam orang `muat dan kirim`.
- `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; neraca pembuka seimbang dengan saldo laba pembuka 314.011.200.
- Angka kendali KEBIJAKAN cocok: karyawan toko 76/82, listrik 189/201 juta, ruang 2.340/2.490; penentu `muat dan kirim` (Jan, Mar) dan `simpan` (Feb); utilisasi ruang 0,2015 / 0,2092 / 0,1723; faktor serap 1 / 1 / 0,9480; beban NRV negatif Jan dan Mar, positif Feb; hitungan titik antar selalu lebih besar; saldo PPN positif; contoh harga perolehan 11.300 dan 19.250.

## D. Pos yang dilewati dan yang tidak teruji

- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Tidak teruji oleh masukan ini: skenario L1.17, valas, CKPN, listing, pengiriman dan komisi lapis umum, PPh 29, rugi fiskal, saldo PPN/PPh negatif, penarikan revolver, batas kebutuhan nol, pool tanpa basis, blok K-17. Rumusnya tetap ditulis di `hitung.py` tetapi bernilai nol.
- `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama; ia memperlihatkan aritmetika, bukan hitungan kedua.
