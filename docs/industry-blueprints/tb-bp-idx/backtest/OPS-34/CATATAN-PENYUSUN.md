# CATATAN PENYUSUN KUNCI OPS-34

Kunci dihitung dari `KEBIJAKAN.md` OPS-34 dan `masukan/` apa adanya (tidak diubah; dibaca langsung oleh `skenario_ops34/kunci/hitung.py`). Skrip: `skenario_ops34/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Fraction penuh; pembulatan hanya saat menulis). Berkas terlarang tidak dibuka. Catatan: `ls /home/claude/skenario_ops34` sempat menampilkan nama berkas `tulis_masukan.py`; isinya tidak dibuka.

## Pemeriksaan sendiri (semua lulus, selisih nol pecahan)
- tb_awal berjumlah nol dan selaras pos per pos dengan saldo_awal; neraca pembuka seimbang (aset 23.886.896.000).
- Aset = liabilitas + ekuitas: Jan 24.769.511.293; Feb 26.584.659.409; Mar 22.517.572.788.
- Kas akhir = kas awal + arus kas bersih: 2.500.000.000 + 1.591.353.817 = 4.091.353.817; + 302.874.533 = 4.394.228.349; + 1.642.056.003 = 6.036.284.353. Kas metode langsung (dihitung terpisah) sama.
- Mutasi unit dan Rp persediaan per produk menutup; saldo Rp = stok akhir × biaya rata-rata; rabat per produk = rabat per prinsipal; klaim terhitung = komponennya.
- Pool dasar habis = alokasi + beban menganggur (Mar 20.596.573, faktor serap 0,8189); bagian mengikuti kegiatan habis teralokasi; SDM LANGSUNG habis ke upah produk; mutasi THR dan liabilitas sewa menutup.
- Neraca saldo dari baris `AKUN:` (tanpa IDLE) + saldo laba awal − dividen = 0 tiap bulan.
- Angka penanda di KEBIJAKAN cocok: utilisasi penentu 0,893 / 0,945 / 0,696; utilisasi ruang 0,50 / 0,48 / 0,38; bunga wholesale Jan 68.640.000; beban pokok jasa servis Jan 29.879.040; trip contoh; kas sekitar 4,09 / 4,39 / 6,04 M.

## Tafsiran yang dipakai (kalimat kurang tegas)
1. **Baris `AKUN:`** — mengikuti pola OPS-31: akun laba rugi kumulatif, akun neraca saldo akhir. `SALDO_LABA` tidak ditulis (OPS-31 juga tidak; TB laba rugi kumulatif sudah memuat laba tahun berjalan). Akun bernilai nol yang disebut eksplisit di O.2 ditulis (KIRIM, KOMISI, JUAL_KHUSUS, VARIANS_GUDANG, sembilan GA nol, JASA_MANAJEMEN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR). Akun neraca nol yang tidak disebut (UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN, PIUTANG_TALANGAN) tidak ditulis. `IDLE` ditulis sebagai beban kapasitas menganggur kumulatif (reklasifikasi; dikeluarkan dari uji jumlah TB).
2. **UTANG_PPN / UTANG_PPH** — O.2: UTANG_PPN = −(saldo PPN bertanda + PPN_MASUK kumulatif); UTANG_PPH = −(utang PPh bertanda + PPH25 kumulatif). Saldo PPN dan PPh bertanda seluruhnya di liabilitas modal kerja (positif di ketiga bulan, jadi tidak ada beda dengan pemisahan aset/liabilitas).
3. **Sewa (K-64)** — anuitas di muka 24 × 30.000.000 pada 1% per bulan; bunga bulan mulai nol, Maret = saldo akhir Februari × 1%; penyusutan hak guna ke beban penjualan (JUAL).
4. **Kompensasi penurunan harga (K-27)** — Februari = stok akhir Januari unit baru (pecahan 52,857…) × 1.500.000; tidak dibulatkan.
5. **Basis pool** — dipetakan menurut urutan anggota `g` (wajib sepuluh berurutan); pool 9 (mutu dan opname) berbasis unit terjual campuran mobil dan butir (K-01), sehingga hampir seluruhnya jatuh ke suku cadang.
6. **Upah borongan (K-52)** — unit ditangani `terima` semua produk (mobil + butir) × 300 × indeks upah; jam orang `ambil dan kemas` + `retur` × 18.000 × indeks upah.
7. **Jam orang tersedia (K-22)** — tanpa faktor henti; jam tersedia (jam alat) dengan faktor henti; henti kosong = nol.
8. **Jasa (K-17)** — pendapatan jasa tunai bulan itu (tidak ke piutang), seluruhnya dasar PPN keluaran; beban pokok jasa tunai, tanpa PPN masukan, tanpa utang. Volume refund pecahan dipakai apa adanya.
9. **Target stok (K-25)** — penjualan bulan berikut × hari (bulan itu) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. Kebutuhan positif di semua bulan, sehingga stok akhir = target.
10. **Prepaid (K-65)** — saldo pembuka 6.000.000 ÷ 12 = 500.000 per bulan (sisa masa kosong); pembayaran Januari 12.000.000 ÷ 12.
11. **Revolver (K-71)** — kelebihan kas Januari melunasi seluruh saldo 100.000.000; bunga revolver Januari dari saldo pembuka (1.250.000).

## Syarat P
Masukan sudah ditetapkan (tidak dibuat penyusun kunci); daftar anggota, atribut, dan urutan pool sesuai P(a). Pembagi tidak dijaga semua tidak nol. Pembagi dijaga yang nol hanya kapasitas jasa lini `refund` (memo, tidak masuk kunci).

## Pos yang dilewati / belum selesai
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Pos memo O.3 tidak dihitung (bukan bagian kunci).
