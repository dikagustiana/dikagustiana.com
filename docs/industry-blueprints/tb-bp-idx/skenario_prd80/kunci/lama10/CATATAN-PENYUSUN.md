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
