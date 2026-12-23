# CATATAN PENYUSUN KUNCI PRD-80

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd80/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`; dijalankan `python3 -I`).

## Sumber dan batas
- Dibaca: kartu `tugas/kunci-PRD-80.md`, bagian "Untuk PENYUSUN KUNCI" di `tugas/TAMBAHAN-KUNCI-G.md`, `backtest/KONTRAK.md`, `backtest/PRD-80/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`, dan `skenario_prd01/hitung.py`, `tulis.py` serta `PRD-01/kunci.csv`, `kunci_rinci.csv`, `KUNCI.md` (pola format).
- Tidak dibuka: registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_prd80/tulis_masukan.py`, berkas lain di `tugas/`. Folder `PRD-80/` tidak di-`ls`; hanya berkas bernama yang dibuka.
- `masukan/` dibaca apa adanya, tidak dibuat ulang atau diubah. Syarat skenario bagian P tidak dinilai (bukan tugas penyusun kunci menurut TAMBAHAN butir 1); semua pembagi tanpa penjaga positif pada masukan ini.

## Pemeriksaan sendiri (semua selisih nol, presisi Fraction)
- Neraca pembuka seimbang; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`.
- Aset = liabilitas + ekuitas: Jan 4.008.937.807.327; Feb 4.083.369.769.910; Mar 4.088.978.985.597.
- Kas akhir = kas awal + arus kas bersih: 350.000.000.000 → 495.980.503.427 → 836.892.551.431 → 289.184.881.025; sama dengan kas metode langsung (pemeriksaan independen).
- Mutasi menutup: barang jadi (unit dan Rp), WIP, bahan, produk ikutan, aset engine = katalis + turnaround + hak, provisi pembongkaran.
- Pool dasar = alokasi + beban kapasitas menganggur; bagian mengikuti kegiatan habis dialokasi; SDM LANGSUNG habis ke produk; kredit ikutan = nilai masuk persediaan ikutan; jumlah hasil × bobot RSV = 0,92.
- Narasi kebijakan cocok: utilisasi penentu 0,8834 / 0,8193 / 0,9058; faktor serap < 1 hanya Februari; ambil-atau-bayar hanya Februari; saldo PPN Jan kurang bayar, Feb dan Mar lebih bayar; utang PPh negatif ketiga bulan; kas sebelum rekening koran tidak pernah di bawah 200 M.

## Tafsiran atas kalimat yang ambigu
1. **K-39 langkah 3, turnaround Februari.** Diikuti harfiah: amortisasi = (saldo awal 3 M + dikapitalisasi 60 M) ÷ 48 = 1,3125 M, lalu inspeksi lama 3 M dihapus dari saldo (saldo akhir 58,6875 M). Jadi saldo lama 3 M ikut diamortisasi 1/48 sekaligus dihapus penuh. Tafsiran lain (amortisasi hanya atas 60 M) mengubah DEPLESI_TOTAL, K3_DEPLESI, HPP, laba, pajak, dan neraca Feb–Mar. Paling berisiko.
2. **AKUN:SALDO_LABA** ditulis = −(saldo laba akhir, termasuk laba berjalan dan dikurangi dividen), mengikuti KONTRAK butir 9 (akun neraca dengan baris SALDO = jumlah baris SALDO itu). Bila mesin menyajikan saldo laba awal − dividen (karena akun laba rugi kumulatif sudah memuat laba), baris ini berselisih sebesar laba kumulatif.
3. **AKUN:UTANG_PPN / PPN_MASUK, UTANG_PPH / PPH25** dipecah bruto seperti PRD-01: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(saldo awal + beban pajak kini kumulatif), PPH25 = PPh 25 kumulatif.
4. **Akun laba rugi nol** (RETUR, VARIANS, UPAH_HARIAN, KIRIM, KOMISI, LISTING, JASA_MANAJEMEN, PROVISI_BEBAN, SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN, BEBAN_NRV, K3_ROYALTI, K3_PDPT_PROGRES, K18_ laba rugi) dan akun neraca yang tidak dipakai (PIUTANG_TALANGAN, UM_BELI, UM_JUAL, ASET_PAJAK_TANGGUHAN, UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN, PROVISI, PENYISIHAN_PERS, K3_ASET_KONTRAK, K3_LIAB_KONTRAK, K3_UTANG_ROYALTI, K18_ neraca, AKUM_OCI) ditulis 0. Bila mesin tidak menulis akun-akun itu, perbandingan mungkin menandainya "tidak ada" walaupun nilainya cocok.
5. **Input produksi urea** = volume produksi ÷ 0,98 (blending 1 × unit pupuk 0,98; unit utama dianggap 1) dipakai untuk gas umpan 22 mmbtu/ton; unit masuk blending dan unit pupuk urea sama besar.
6. **Jam mesin/orang dasar** dipakai persis sebagai desimal yang diisi (0,005555555556 dan 0,003333333333), bukan 1/180 atau 1/300.
7. **Bobot RSV** memakai harga komersial K-11 sudah termasuk penyesuaian −1% dan kurs bulan itu; bobot dihitung ulang tiap bulan.
8. **Klaim kanal pemerintah**: persen klaim = 2% × subsidi/ton ÷ harga kanal, dikalikan pendapatan kotor kanal (= 2% × subsidi/ton × volume). Pendapatan kotor kanal pemerintah (HET + subsidi) masuk AKUN:PENJUALAN; koreksi verifikasi masuk AKUN:KLAIM.
9. **Pool 4 listrik dan bagian bertarif listrik** dikali (1 + skenario energi); skenario kosong, jadi tidak berdampak.
10. **Kas metode langsung** (pemeriksaan saja) menganggap PPN atas belanja aset tetap dan belanja aset engine dibayar sebesar porsi yang dapat dikreditkan, konsisten dengan PRD-01; tidak memengaruhi kunci.
11. **Peralatan kilang**: akumulasi pembuka (900 M) tidak sama dengan 60 bulan × 8 M sejak 2022-01; penyusutan tetap (2.400 M − 0) ÷ 300 = 8 M per bulan karena umur belum habis menurut tanggal register. Truk: rugi pelepasan Maret = 15 M − (30 M − 12,5625 M) = −2,4375 M.

## Pos yang dilewati
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Akun TB yang tidak ditulis: ELIMINASI dan MAP (jenis memo, tidak punya isi menurut O.2).

## Belum selesai / tidak teruji
- Kunci belum dibandingkan dengan mesin (di luar peran penyusun).
- Pos memo O.1 (uji NRV, selisih kurs utang bahan, piutang subsidi, rasio per umpan, peta FSLI) tidak dihitung karena bukan pos POS-LAPORAN/POS-RINCI.

## Revisi 11
Bagian ini menggantikan angka dan kalimat di atas yang bertentangan dengannya: angka pemeriksaan, "aset engine = katalis + turnaround + hak", "jumlah hasil × bobot = 0,92", dan utilisasi. Salinan skrip dan kunci lama: `skenario_prd80/kunci/lama10/`; pembanding: `banding_lama10.py`; perubahan skrip: `ubah_r11.py`. Tafsiran 1 (turnaround) dan pos yang dilewati tetap berlaku.

**K-nn yang diubah di hitungan (seluruh rantai dihitung ulang dari masukan):**
- K-24: bobot = NRV titik pisah ÷ rata-rata NRV yang ditimbang ton input produksi, sebelum olah ulang; dihitung sesudah rencana produksi. Mengalir ke K-22, K-24, K-28.
- K-28, K-07: gas bakar proses 6,5 USD × kurs tanpa indeks; listrik dan uap beli tetap diindeks.
- K-39: aset engine hanya katalis dan turnaround (pembuka 46 M). K-39b: hak ambil-atau-bayar tersendiri (pembuka 2 M; SALDO_TOP dan SALDO_HAK_BAHAN hak yang sama, tidak dijumlah).
- K-37 beban hak pos sendiri; K-81 pembayaran hak masuk dasar PPN masukan di luar dasar non-bahan; K-95 saldo hak di aset modal kerja, juga di neraca pembuka; K-101 dan K-103 beban dan pembayaran hak keluar dari penyusutan total dan investasi.
- O.2: akun baru BIAYA_DISERAP, K3_BEBAN_HAK_BAHAN, K3_HAK_BAHAN; K3_DEPLESI dan K3_ASET_ENGINE tanpa hak.

**Pemeriksaan (110 butir, semua selisih nol, Fraction):**
- Aset = liabilitas + ekuitas: Jan 4.006.108.512.011; Feb 4.088.960.585.038; Mar 4.094.604.479.383.
- Kas akhir: 497.466.086.209; 843.624.079.883; 295.387.777.569; sama dengan metode langsung.
- Mutasi menutup: barang jadi, WIP, bahan, produk ikutan, aset engine, hak ambil-atau-bayar, provisi, PPN, PPh. Pool dasar = alokasi + menganggur. Jumlah ton masuk × bobot = jumlah ton masuk.
- `tb_awal.csv` berjumlah nol dan tiap akunnya selaras dengan `saldo_awal.csv`.
- Kontrol TB: akun neraca nol; akun laba rugi Jan −37.521.579.795, Feb −42.316.773.282, Mar −104.015.418.182 = minus laba kumulatif + IDLE (0; 857.878.394; 857.878.394).
- Utilisasi penentu 0,877 / 0,820 / 0,906, sama dengan kalimat K-22.

**Pos utama yang berubah (baru − lama, Rp; Jan / Feb / Mar):**
| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Pendapatan | −1.208.599.397 | −263.821.291 | −242.863.564 |
| Beban pokok | −5.896.304.139 | −1.105.477.573 | −637.576.829 |
| Laba bersih | +3.658.435.001 | +654.956.064 | +307.793.860 |
| Penyusutan total | −500.000.000 | −3.613.021.745 | −2.586.824.916 |
| EBITDA | +4.190.301.283 | −2.773.334.484 | −2.192.217.403 |
| Arus kas operasi | +1.485.582.782 | −12.819.163.058 | −528.631.908 |
| Arus kas investasi | 0 | +18.065.108.727 | 0 |
| Kas akhir | +1.485.582.782 | +6.731.528.452 | +6.202.896.544 |
| Total aset | −2.829.295.316 | +5.590.815.128 | +5.625.493.786 |
| AKUN:BIAYA_DISERAP (baru) | −55.611.044.579 | −105.904.945.897 | −166.728.745.180 |
| AKUN:K3_BEBAN_HAK_BAHAN (baru) | 500.000.000 | 4.113.021.745 | 6.699.846.661 |
| AKUN:K3_HAK_BAHAN (baru) | 1.500.000.000 | 15.952.086.982 | 13.365.262.066 |
| AKUN:K3_DEPLESI | −500.000.000 | −4.113.021.745 | −6.699.846.661 |
| AKUN:K3_ASET_ENGINE | −1.500.000.000 | −15.952.086.982 | −13.365.262.066 |

Daftar penuh dicetak `banding_lama10.py`: 57 dari 166 kelompok pos `kunci.csv` dan 71 dari 167 kelompok `kunci_rinci.csv` berubah. Volume, alur massa, produk ikutan, harga beli bahan, gas umpan, BAYAR_TOP, distribusi, SDM, aset tetap, sewa, dan provisi pembongkaran tidak berubah.

**Tafsiran dan catatan:** tidak ada tafsiran baru yang berisiko. Bobot Maret memakai produksi Maret; pemakaian umpan "bulan berikut" (target stok) memakai bobot bulan berikut itu sendiri. Label POS-RINCI L2.E3.SALDO_ASET_LAIN dan L3.PRD80.BAYAR_TOP diikuti menurut definisi O.3.

**Berkas:** tidak membuka registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `SELISIH.md`, `MUTASI.csv`, `banding*.csv`, `CATATAN-PAKET.md`, atau `tulis_masukan.py`. Folder `PRD-80/` dan `skenario_prd80/` sempat di-`ls`, jadi nama berkas terlarang terlihat, isinya tidak.
