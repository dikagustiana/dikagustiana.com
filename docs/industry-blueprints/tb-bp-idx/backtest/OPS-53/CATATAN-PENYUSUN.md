# CATATAN PENYUSUN: kunci OPS-53 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-53 dan `masukan/*.csv` yang sudah ada; `masukan/` hanya dibaca. Skrip: `/home/claude/skenario_ops53/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`, berurutan). Berkas ini ditulis paling akhir.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka isinya atau dijalankan. `skenario_ops53/tulis_masukan.py` dan `CATATAN-PAKET.md` tidak dibuka.
2. Satu perintah `ls` di awal menunjuk ke `skenario_ops53/` dan ke `*.csv`, `*.md` di `backtest/OPS-53/`. Keluarannya terpotong sebelum bagian itu tampil, jadi daftar nama berkasnya tidak terlihat; berkas hasil perintah yang tersimpan juga tidak dibuka. `ls` pada `masukan/` dilakukan.
3. Dari `TAMBAHAN-KUNCI-G.md` yang dibaca hanya judul-judul bagian dan isi bagian "Untuk PENYUSUN KUNCI".
4. BP-SKEMA (disebut di kepala KEBIJAKAN) tidak dibaca karena berada di folder terlarang.
5. Lapis umum disalin dari `skenario_ops54/hitung.py` (diizinkan kartu) lalu dicocokkan dengan tiap K-nn OPS-53. Bagian B sampai E, K-38, dan pembacaan masukan ditulis baru.
6. KEBIJAKAN memuat contoh angka hasil hitung. Contoh itu dipakai sebagai uji silang sesudah hitungan jadi (daftarnya di akhir `tulis.py`), bukan sebagai masukan. Karena itu kecocokan dengan contoh menunjukkan kebijakan dan kunci selaras, bukan bukti yang terpisah dari dokumen kebijakan.

## B. Tafsiran yang dipakai

1. **Baris `AKUN:`.** Debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari, akun neraca saldo akhir. `AKUN:SALDO_LABA` ditulis (O.2: sudah memuat laba tahun berjalan dan dividen), berbeda dari kunci OPS-54 yang tidak menulisnya.
2. **Akun bernilai nol ditulis 0**, bukan dilewati: `VARIANS`, `POTONGAN`, `KIRIM`, `KOMISI`, `LISTING`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `UM_JUAL`, `PIUTANG_TALANGAN`, `KAS_DIBATASI_LAIN`, `DERIVATIF`, `UTANG_PPH_FINAL`, `K8_LIAB_MUKA`, dan tujuh akun GA yang kosong. Bila pembanding menganggap akun yang tidak ada sebagai beda, itu soal format.
3. **Akun SDM bruto** (kelima kelompok, tanpa dikurangi kapitalisasi), sesuai O.2.
4. **`L3.OPS53.POTONGAN_KPI_PCT` ditulis sebagai pecahan** (0,018462 = 1,8462%), sesuai O.1, walau satuan di POS-RINCI tertulis `%`. Sama untuk `UTIL_PENENTU` dan `TERSERAP_PCT`.
5. **`L3.OPS53.VOL_LAYANAN` Maret** pekerjaan tambahan memakai order masuk (32, 36, 34), sebelum 10 order ditolak.
6. **`L3.OPS53.TUGAS_TERJADWAL`** = aset × tugas per aset per sel, tetap tiap bulan, nol untuk kebersihan, taman, dan pekerjaan tambahan.
7. **K-38.** Porsi memakai volume ditagih; beban pokok lingkup yang dibagi sudah memuat biaya order tanpa tagihan. Pabrik, yang tidak punya order tanpa tagihan, ikut menanggungnya.
8. **K-24.** Target stok Januari dan Februari memakai pemakaian bulan berikut dibagi hari kalender bulan berjalan.
9. **K-15.** Penagihan ulang dinas dianggap diterima tunai termasuk PPN-nya. Hanya uji kas metode langsung yang bergantung pada ini.
10. **K-64.** Nilai kini sewa memakai pembayaran bulan mulai untuk seluruh 36 bulan.
11. **Urutan baris `kunci_rinci.csv`** mengikuti urutan `POS-RINCI.csv`. Nilai dibulatkan setengah menjauhi nol dari pecahan penuh.

## C. Perlakuan yang tampak janggal secara akuntansi (dihitung apa adanya)

1. (Gugur di revisi 10: uang muka kontrak kini kena PPN saat diterima.)
2. Uang muka dan saldo pembuka liabilitas kontrak diakui sekaligus sebesar pendapatan lokasi, tanpa melihat periode layanan yang dibayar (K-19 butir 3).
3. (Gugur di revisi 10: utang gaji engine dihapus, tinggal utang gaji lapis umum.)
4. Saldo pembuka aset pengembangan 60 juta tidak pernah diamortisasi (K-28).
5. Saldo PPh lebih bayar (Februari dan Maret) tetap di liabilitas modal kerja sebagai angka negatif, dan pajak tangguhan negatif Maret mengurangi jumlah aset (K-84, K-85).
6. PPN masukan yang tidak dapat dikreditkan (10%) tidak dibebankan ke mana pun (K-81).
7. Pos keamanan 24 jam dihitung dengan hari kerja, bukan hari kalender (K-20), sehingga jam dibutuhkan lebih rendah dari operasi 7 hari seminggu.
8. Basis pool 6 menjumlahkan m² dan order (K-29), sehingga pekerjaan tambahan hampir tidak menerima biaya lisensi.
9. Biaya dinas dan subkontraktor masuk dasar akrual 5 hari sekaligus dasar utang lain-lain 20 hari, dan biaya dinas juga punya saldo uang muka dinas (K-26, K-66, K-92). Kebijakan menyebut akrual dan utang sebagai periode berurutan.
10. Lembur dibayar sebagai persen gaji (K-51) dan tidak terkait dengan jam lembur yang menambah kapasitas (K-10).
11. Beban tenaga menganggur dan beban kapasitas menganggur memakai dua ukuran pemakaian yang berbeda (K-21).

## D. Pos yang dilewati dan yang tidak teruji

1. Tidak ditulis: `AKUN:ELIMINASI` dan `AKUN:MAP`. O.2 menyatakan keduanya tidak muncul di TB paket ini. Semua pos POS-LAPORAN dan POS-RINCI terisi.
2. Tidak teruji oleh masukan ini: penarikan dan batas plafon rekening koran, porsi terserap yang mencapai 1, pembelian material nol, liabilitas kontrak akhir di atas nol, dasar tagihan negatif, saldo PPN lebih bayar, diskon kontrak, komisi, pengiriman, listing, input skenario, valas, PPh final, derivatif, dan basis pool nol.
3. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; ia menunjukkan aritmetika, bukan hitungan kedua. Pemeriksaan yang lebih terpisah: kas metode langsung dan neraca saldo dari baris `AKUN:` (keduanya selisih nol).

## Revisi 10

Kunci lama disimpan di `skenario_ops53/kunci/kunci_lama.csv` dan `kunci_rinci_lama.csv` sebagai pembanding. Tidak ada berkas terlarang yang dibuka untuk revisi ini.

**K-nn yang diubah di hitungan.** K-15 (penagihan ulang dinas × unit ditagih ÷ unit dikerjakan), K-19 butir 6 dan K-80 (dasar PPN = dasar tagihan + uang muka diterima), K-34 dihapus beserta bagiannya di K-96 dan K-103. K-28 mendapat jalur amortisasi saldo pembuka, yang hasilnya nol karena sisa masa kosong. K-02, K-16, K-56, dan K-83 tidak mengubah rumus. Saldo laba pembuka dibaca dari masukan baru (2.666.500.000).

**Perubahan terhadap kunci lama (baru − lama, rupiah).**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN, LABA_KOTOR, EBIT, EBITDA, LSP | −90.360 | −30.301 | −152.261 |
| PPH (beban pajak kini) | −19.879 | −6.666 | −33.497 |
| PPH_YTD, UTANG_PPH | −19.879 | −26.546 | −60.043 |
| LABA_BERSIH, LABA_KOMPREHENSIF | −70.481 | −23.635 | −118.764 |
| PPN_KELUARAN, SALDO_PPN | +32.990.060 | −3.333 | +16.483.251 |
| SETOR_PPN | 0 | +32.990.060 | −3.333 |
| MK_LIAB, TOTAL_LIAB | −66.318.036 | −109.549.079 | −82.865.008 |
| SALDO_LABA, EKUITAS | +84.929.519 | +84.905.885 | +84.787.121 |
| AK_OPERASI, ARUS_KAS_BERSIH | +18.611.484 | −43.254.677 | +26.565.306 |
| KAS, TOTAL_ASET | +18.611.484 | −24.643.194 | +1.922.113 |

Selisih Rp1 antarpos di satu baris berasal dari pembulatan. Akun baru: `K8_HPP` (109.256.601; 195.682.167; 312.025.024) dan `KAPITALISASI_BIAYA` (−7.298.910; −14.597.819; −26.276.075), keduanya kumulatif. `K8_UTANG_GAJI` dihapus. Akun KAS, UTANG_PPN, UTANG_PPH, SALDO_LABA, K8_PDPT_ULANG, dan PAJAK_KINI ikut berubah. Pos rinci: `PDPT_TAGIH_DINAS` pekerjaan tambahan turun 90.360; 30.300,72; 152.261,12. `UTANG_GAJI` diganti `IF_DASAR_PPN`.

**Pemeriksaan tambahan.** Mutasi saldo PPN dan utang PPh menutup. Jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`. Neraca saldo dari baris `AKUN:` kini menutup tanpa koreksi material dan kapitalisasi.

**Tafsiran baru yang berisiko.**
1. PPN atas uang muka dianggap diterima tunai bulan itu di atas nominalnya. Saldo piutang tidak berubah.
2. `IF_DASAR_PPN` ditulis sebelum porsi kena PPN. Semua porsi bernilai 1, jadi masukan ini tidak bisa membedakan sebelum dan sesudah porsi.
3. Sisa masa kosong dibaca sebagai tanpa amortisasi saldo pembuka. Jalur sisa masa terisi ada di skrip tetapi tidak teruji.

**Janggal, dihitung apa adanya.** Penghapusan utang gaji pembuka 85 juta menambah saldo laba pembuka dengan jumlah yang sama. Saldo pembuka uang muka kontrak 150 juta dianggap sudah dipungut PPN-nya tanpa bukti di masukan.
