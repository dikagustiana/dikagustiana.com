# CATATAN PENYUSUN KUNCI: OPS-28 (REKAAN)

Bahan: `KEBIJAKAN.md` OPS-28, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca apa adanya, tidak diubah), dan contoh OPS-31 (`skenario_ops31/hitung.py`, `tulis.py`, `kunci_md.py`, `OPS-31/kunci.csv`, `OPS-31/CATATAN-PENYUSUN.md`) sebagai pola. Skrip: `/home/claude/skenario_ops28/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Semua input dibaca langsung dari `masukan/isian.csv` dan `saldo_awal.csv` lewat pemuat (isian berperiode menimpa `*`, kosong = 0).

## A. Independensi

Tidak ada berkas terlarang yang dibuka, dicari, di-`ls`, atau dijalankan (registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_ops28/tulis_masukan.py` atau berkas lain di `skenario_ops28/` di luar `kunci/`). Dari `TAMBAHAN-KUNCI-G.md` hanya bagian "Untuk PENYUSUN KUNCI" yang dibaca (ditambah satu `grep` judul bagian untuk menemukannya). BP-SKEMA tidak dibaca (ada di `kerja/`).

## B. Kalimat ambigu dan tafsiran yang dipakai

1. **K-15b/K-22, jam awak `muat dan kirim`.** Sejak revisi 10 pembaginya unit ditangani aktivitas itu (= 0,9 × unit terjual, K-21), jadi jam orang `muat dan kirim` = Σ(trip × jam per trip) penuh; tidak ada lagi tafsiran di butir ini (dulu 90%-nya, lihat bagian F). Terpengaruh: `JAM_ORANG`, `UTILISASI` muat dan kirim, `UPAH_VARIABEL`, jam orang per produk (pool 1–2 dan upah layan), `L1.15.HPP`.
2. **K-15b, berat rata-rata dan pembagi kapasitas muat.** Berat rata dihitung atas volume jual kanal (sesudah tidak terkirim, sebelum retur). Kapasitas muat dalam unit hanya dipakai di hitungan trip butir 2 (selalu kalah dari hitungan titik antar).
3. **K-15a, indeks.** BBM = km × liter/km × harga BBM × indeks inflasi; perawatan × indeks inflasi; tol dan jasa angkut nominal.
4. **K-29, pool penyusutan.** Memuat penyusutan rak lama, rak tambahan (mulai Februari), dan aset hak guna gudang transit (PABRIK, mulai Februari); seluruhnya tetap, kena faktor serap. Terpengaruh: `IDLE` Maret.
5. **K-29a/K-30/K-31.** Bagian ikut kegiatan (tarif × jam alat semua produk × indeks inflasi) dialokasi langsung per porsi jam alat, di luar pemisahan variabel/tetap dan di luar `IDLE`; tetapi masuk akun `GDG_*`, dasar PPN masukan, utang lain-lain, dan akrual.
6. **K-31, cakupan beban menganggur.** Bagian tetap kesepuluh pool (termasuk SDM tidak langsung 80%, staf gudang 100%, penyusutan 100%).
7. **K-64, sewa.** PV anuitas di muka 24 bulan, 1% per bulan, memakai pembayaran Februari (15 juta). Februari: liabilitas = PV − 15 juta, bunga 0. Maret: bunga = saldo akhir Februari × 1%. Pokok di pendanaan, bunga di operasi (tetapi bunga sudah lewat laba bersih).
8. **K-65.** Amortisasi saldo pembuka 6 juta ÷ 12 = 0,5 juta per bulan; pembayaran Januari 12 juta ÷ 12 = 1 juta mulai Januari.
9. **K-82/K-84/K-85, saldo bertanda.** PPN dan PPh badan seluruhnya di liabilitas modal kerja (bertanda), pajak tangguhan bertanda di jumlah aset. Di masukan ini semuanya positif, jadi tidak ada beda dengan tafsiran yang memecah tanda.
10. **Baris `AKUN:`.** Tanda debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari, menurut sifat (O.2). `UTANG_PPN` = −(saldo PPN + PPN masukan kumulatif); `UTANG_PPH` = −(utang PPh + PPh 25 kumulatif). Akun yang menurut O.2 nol ditulis nol (`KIRIM`, `KOMISI`, `JUAL_KHUSUS`, `BEBAN_GARANSI`, `VARIANS_GUDANG`, `PDPT_JASA`, `HPP_JASA`, `JASA_MANAJEMEN`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `K1_PIUTANG_KARYAWAN`, sembilan GA lain, ditambah akun neraca kosong `PIUTANG_TALANGAN`, `UTANG_PPH_FINAL`, `DERIVATIF`, `KAS_DIBATASI_LAIN`).
11. **`AKUN:IDLE`** berisi beban menganggur kumulatif (25.902.670 di Maret). Ia reklasifikasi dari akun sifat (gaji, penyusutan, `GDG_*`); uji neraca saldo mengecualikannya. Beda penyajian mungkin.
12. **`AKUN:SALDO_LABA` tidak ditulis** (mengikuti OPS-31): tidak jelas apakah TB memuat saldo laba pembuka − dividen atau saldo laba neraca. Pos `L1.13.SALDO_LABA` tetap ada. `ELIMINASI` dan `MAP` (memo) tidak ditulis.
13. **K-25.** "Minimal nol" diterapkan; di masukan ini kebutuhan selalu positif, jadi target stok selalu tercapai persis.
14. **K-21.** Arus masuk memakai unit dibeli (termasuk yang diklaim); arus retur memakai seluruh unit retur.
15. **K-52.** Upah harian = jam orang aktivitas JAM (`ambil dan kemas`, `muat dan kirim`, `retur`) × 18.000 × indeks upah; borongan = unit ditangani `terima` × 250 × indeks upah. Masuk dasar utang gaji LANGSUNG, tidak menambah BPJS/THR/bonus.
16. **K-90.** Beban kerugian piutang Januari dihitung dari cadangan pembuka (7.950.000); Maret negatif.

## C. Pos yang dilewati

Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Hanya `AKUN:SALDO_LABA`, `AKUN:ELIMINASI`, `AKUN:MAP` yang tidak ditulis (butir B.12).

## D. Syarat bagian P (diperiksa terhadap masukan apa adanya)

Masukan bukan buatan saya, jadi syarat skenario tidak berlaku sebagai kewajiban; hasil pengecekan: tidak ada pembagi dijaga yang nol; hitungan titik antar selalu lebih besar; penentu utilisasi `muat dan kirim` ketiga bulan; utilisasi ruang 0,4455 / 0,4210 / 0,3459; faktor serap 1 (dibatasi) / 1 (dibatasi) / 0,7657; beban NRV Februari dan Maret negatif; kerugian piutang Maret negatif; revolver ditarik Januari dan Februari, dilunasi sebagian Maret; saldo PPN positif ketiga bulan. Semua sesuai uraian KEBIJAKAN.

## E. Tidak teruji

Plafon revolver tidak mengikat; kebutuhan beli tidak pernah nol; cabang PPN/PPh lebih bayar; valas, skenario L1.17, biaya bersama, rugi fiskal, PPh 29, derivatif, talangan, blok K-17, bonus dibayar; bulan aktual dan varians. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv` (bukan hitungan kedua); pemeriksaan terpisah adalah identitas neraca, kas metode langsung, dan neraca saldo baris `AKUN:`.

## F. Revisi 10

Penyusun revisi ini agen lain dari penyusun semula; yang dibaca hanya arahan mandor, `REVISI-10-KEBIJAKAN.md`, `KEBIJAKAN.md`, `POS-RINCI.csv`, masukan, berkas kunci lama, dan skrip kunci lama. Salinan kunci dan skrip lama: `/home/claude/skenario_ops28/kunci/lama9/`; pembandingnya `banding_lama9.py`. Sebelum diubah, skrip lama dijalankan ulang dan menghasilkan md5 kunci lama yang sama.

**K-nn yang diubah di hitungan.** Hanya K-15b: jam awak per unit = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` (K-21), dihitung di bagian C sesudah K-21. K-22, K-31, K-52 tidak berubah cara hitungnya; angkanya ikut. Pemeriksaan baru: jam orang `muat dan kirim` = jam awak semua trip (tepat nol ketiga bulan). Masukan tidak berubah.

**Pos yang berubah (baru − lama, rupiah).**

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Upah harian dan borongan (bulan itu) | +2.795.144 | +2.659.605 | +2.046.925 |
| Beban kapasitas menganggur (rinci `L2.E1.IDLE`) | −3.869.790 | 0 | −4.546.910 |
| HPP (laba kotor, EBIT, EBITDA kebalikannya) | +2.795.144 | +2.659.605 | +2.046.925 |
| Beban keuangan | 0 | +29.304 | +62.614 |
| Laba sebelum pajak | −2.795.144 | −2.688.909 | −2.109.539 |
| PPh | −614.931 | −591.560 | −464.099 |
| Laba bersih | −2.180.212 | −2.097.349 | −1.645.440 |
| Utang PPh (saldo) | −614.931 | −1.206.492 | −1.670.590 |
| Utang gaji (saldo, nilai liabilitas) | +450.830 | +474.929 | +330.149 |
| Liabilitas modal kerja | −164.102 | −731.562 | −1.340.441 |
| Arus kas operasi (pendanaan kebalikannya) | −2.344.314 | −2.664.809 | −2.254.319 |
| Utang bank (rekening koran, saldo) | +2.344.314 | +5.009.123 | +7.263.443 |
| Total liabilitas (ekuitas kebalikannya) | +2.180.212 | +4.277.561 | +5.923.001 |

Total aset, kas akhir, penjualan, pengiriman, pembelian, persediaan, PPN tidak berubah. Rinci yang berubah: jam awak per unit; jam orang dan utilisasi `muat dan kirim`; `UPAH_VARIABEL`; `FAKTOR_SERAP` (0,958 / 1 / 0,725 menjadi 1 / 1 / 0,766); `IDLE`; `OVH_PRODUK`, `UPAH_PRODUK`, dan `BIAYA_LAYAN` semua produk.

Beban menganggur turun tetapi HPP hanya bergerak sebesar upah harian, karena bagian yang tidak lagi menganggur pindah ke biaya gudang per produk dan keduanya sama-sama di beban pokok bulan itu.

**Tafsiran baru yang berisiko.** Tidak ada; keadaan di K-22 (penentu `muat dan kirim` ketiga bulan) dan K-31 (1 / 1 / di bawah 1) cocok.
