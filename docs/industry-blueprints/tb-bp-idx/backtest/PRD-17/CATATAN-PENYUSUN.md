# CATATAN PENYUSUN KUNCI PRD-17

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd17/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`), dijalankan dengan `python3 -I`.

## Bahan dan independensi
- Dibaca: `KONTRAK.md`, `PRD-17/KEBIJAKAN.md`, `DAFTAR-INPUT.csv` (hanya baris judul dan daftar id untuk cek), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-17/masukan/*.csv` (apa adanya, tidak diubah), serta pola PRD-03 (`skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py`, `PRD-03/kunci.csv`).
- Tidak dibuka: registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, keluaran mesin, berkas `.xlsx`, dan apa pun di `/tmp`. Satu-satunya perintah yang memakai glob di folder paket adalah `wc -l PRD-17/*.csv` (hanya hitung baris); yang tercocok hanya lima berkas yang diizinkan (AKUN-TB, DAFTAR-INPUT, POS-LAPORAN, POS-RINCI, POS-SALDO).
- `PRD-03/kunci_rinci.csv` dan `PRD-03/CATATAN-PENYUSUN.md` yang disebut kartu tidak ada di disk; format rinci diambil dari kartu (`id,indeks,periode,nilai`, 6 desimal).

## Tafsiran yang dipakai (kalimat KEBIJAKAN ambigu atau kurang)
1. **Jam satu shift (K-22a)** memakai persen henti total stasiun (henti lain + bagian setup yang dihitung dari jam kotor shift dasar), persis kalimat K-22a. Pos: `L2.E2.SHIFT_AKTIF`, `L2.E2.BIAYA_SHIFT`, `L2.E2.SHIFT_PRODUK`, upah langsung, UPAH_HARIAN, utang gaji, semua laporan Feb–Mar. (Kekurangan jam molding Feb 22,48 dan Mar 25,22 jauh di bawah satu shift, jadi tafsiran lain atas pembagi tidak mengubah jumlah shift = 1.)
2. **Pembulatan ke atas** jumlah shift dilakukan pada pecahan tepat; kekurangan nol → 0 shift (Januari).
3. **Biaya shift ke produk (K-33 butir 2)** dibagi menurut jam mesin produk di molding saja (unit masuk molding × siklus ÷ cavity), bukan jam mesin produk semua stasiun.
4. **Afal (K-15)**: unit reject = input produksi − volume produksi (semua stasiun yang dilewati), tanpa dikurangi regrind; dianggap tunai, PPN 11% penuh, tanpa piutang.
5. **Resep MASUK (K-25)**: input produksi × resep × (1 − regrind) × (1 + selisih); PROSES: unit keluar `cetak dan laminasi` × resep × (1 + selisih). Bahan PROSES tidak dikurangi regrind.
6. **Harga landed (K-26)**: porsi lot dan susut kosong = 0; harga bahan = landed (USD kosong, skenario kosong). Harga jual resin memakai harga landed resin bulan itu (bukan rata-rata persediaan), resep resin tanpa regrind dan tanpa selisih pakai.
7. **Pool 1 (SEMI)** tanpa porsi variabel → seluruhnya tetap dan ikut faktor serap; jadi beban kapasitas menganggur Januari memuat bagian SDM tidak langsung dan staf pabrik. Bagian mengikuti kegiatan pool 4–6 tidak ikut faktor serap dan dibagi menurut jam mesin semua stasiun.
8. **Jam orang (basis pool 1, 2, 8 dan sisa upah)** dijumlah atas semua stasiun termasuk BULANAN dan BORONG (O.2 `JAM_ORANG_P`).
9. **Target stok barang jadi dan bahan (K-03, K-23, K-26)**: Maret memakai nilai Maret sendiri; pembagi = hari kalender bulan berjalan.
10. **Sewa (K-64)**: nilai kini = 15 jt × anuitas di muka 24 bulan pada 1%/bulan, memakai pembayaran bulan mulai; bunga Februari nol; aset hak guna disusutkan nilai awal ÷ 24 mulai Februari ke pool 3.
11. **Prepaid (K-65)**: saldo pembuka 12 jt ÷ masa manfaat 12 = 1 jt/bulan (sisa masa awal kosong) + pembayaran Januari 24 jt ÷ 12 = 2 jt/bulan mulai Januari.
12. **Pelepasan kendaraan (K-63)**: tidak disusutkan di Maret; akumulasi yang dihapus = per akhir Februari (150 jt); laba = 230 − (360 − 150) = 20 jt, di lain-lain dan dikurangkan di arus kas operasi.
13. **Saldo PPN dan utang PPh bertanda** masuk liabilitas modal kerja tanpa dipindah ke aset (K-82, K-84, K-96). Pada masukan ini keduanya tetap positif di tiga bulan, jadi cabang negatif tidak teruji.
14. **Tanda pos `kunci.csv`**: pos laba rugi positif menurut labelnya (beban positif = beban; `L1.15.LAIN` positif = pendapatan; `L1.15.KEUANGAN` positif = beban bersih), sama seperti kunci PRD-03.
15. **Akun TB (O.3)**: akun laba rugi kumulatif sejak Januari; `HPP` tanpa beban menganggur; `OVH_LISTRIK/AIR/PEML_MESIN` = dasar × indeks + bagian mengikuti kegiatan; `UPAH_HARIAN` = borongan engine + biaya shift; `PENY` semua aset tetap termasuk pabrik; `SALDO_LABA` = saldo pos saldo laba termasuk laba berjalan (bulan berjalan, dikurangi dividen), tanda negatif; `UTANG_PPN` = −(saldo PPN + PPN masukan kumulatif); `UTANG_PPH` = −(utang PPh + PPh 25 kumulatif). Ditambahkan juga akun bernilai nol yang disebut O.3 (PROVISI, AKUM_OCI, ASET_PAJAK_TANGGUHAN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, VARIANS, AFKIR, BEBAN_NRV, JUAL_KHUSUS, JASA_MANAJEMEN, PAJAK_TANGGUHAN). Kunci PRD-03 tidak memuat SALDO_LABA dan akun laba rugi; baris itu di sini berdasar O.3 saja.
16. **`kunci_rinci.csv`**: satu baris untuk setiap kombinasi anggota dimensi pos (termasuk sel stasiun yang tidak dilewati = 0, bahan non-CAMPURAN di `RESEP_CAMPURAN` = 0); indeks berurutan seperti kolom `dimensi`; persen (`HENTI_TOTAL`, `UTIL_PENENTU`) sebagai pecahan; 6 desimal dibulatkan setengah menjauhi nol.
17. **Faktor serap** memakai utilisasi penentu tanpa shift tambahan (Feb dan Mar > 85% → 1; tidak ada beban menganggur).

## Syarat P
Tidak berlaku untuk penyusun kunci di gelombang ini (TAMBAHAN-KUNCI-G butir 1); masukan tidak dibuat atau diubah. Pembagi pada bagian P(b): hanya cavity aktif kantong yang nol, dan kantong tidak lewat molding, sehingga tidak ada pembagi nol yang dipakai di jalur laporan.

## Pos yang dilewati
Tidak ada. Semua 41 pos POS-LAPORAN × 3 bulan dan semua 40 pos POS-RINCI per anggota per bulan dihitung. Memo O.1 (analisis per pcs, cek kapasitas, cetakan) tidak dihitung karena tidak ada di POS-RINCI.

## Cabang tak teruji oleh masukan ini
Saldo PPN/PPh negatif; rekening koran dilunasi (hanya ditarik di Maret, bunga revolver nol di horizon); stasiun basis JAM (tarif jam harian tidak terpakai); basis BAGUS; tarif borongan khusus produk; pool tanpa basis; susut terima 100%; skenario; valas; bonus dibayar; pengukuran kembali imbalan kerja; provisi; pajak tangguhan.

## Pemeriksaan sendiri (semua lulus, selisih ≤ 1e-6)
`tb_awal` berjumlah nol dan sama per akun dengan `saldo_awal`; neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = metode langsung; pool habis teralokasi + beban menganggur; bagian mengikuti kegiatan habis; upah langsung habis terbagi; mutasi bahan dan barang jadi menutup (saldo = unit × harga rata-rata); unit keluar stasiun terakhir = volume produksi; id isian ⊂ DAFTAR-INPUT, id saldo_awal ⊂ POS-SALDO, pos kunci ⊂ POS-LAPORAN ∪ AKUN-TB, id rinci = POS-RINCI.

## Belum selesai
Tidak ada yang tertunda dari sisi penyusun kunci. Perbandingan dengan mesin belum dijalankan (bukan tugas penyusun kunci).

## Revisi 11
- Kebijakan yang dibaca ulang: K-34 dan O.3. Hitungan laporan tidak berubah; `hitung.py` tidak disentuh. `tulis.py` menambah akun dan kontrol, `kunci_md.py` menambah satu bagian di akhir `KUNCI.md`. Salinan skrip dan kunci lama: `/home/claude/skenario_prd17/kunci/lama10/`.
- Akun yang ditambah: `BIAYA_DISERAP` = −(K-33 + K-28 + K-32), kumulatif sejak Januari, saldo kredit.

| | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Diserap bulan itu (Rp) | 679.678.297 | 773.546.887 | 800.885.348 |
| `AKUN:BIAYA_DISERAP` (Rp) | -679.678.297 | -1.453.225.185 | -2.254.110.532 |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -62.137.215 | -92.544.132 | -231.385.761 |
| −laba bersih kumulatif + IDLE | -62.137.215 | -92.544.132 | -231.385.761 |

- Kontrol TB lulus tepat (pecahan) di ketiga bulan: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`; besar `BIAYA_DISERAP` = SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK + penyusutan PABRIK + tujuh akun OVH_ + ENERGI − IDLE; dan hubungan ke beban pokok lewat kenaikan persediaan.
- Bukti pos lain tidak berubah: semua 366 baris `kunci.csv` lama tetap ada dengan nilai dan urutan sama, hanya bertambah 3 baris `AKUN:BIAYA_DISERAP`; `kunci_rinci.csv` sama byte demi byte. Jumlah baris rinci UPAH_PRODUK + ENERGI + OVH_PRODUK yang tertulis cocok dengan akun ini (beda di bawah Rp1).
- Tidak ditulis: `KAPITALISASI_BIAYA` (nol menurut kebijakan; tidak ditambah baris nol).
- Tafsiran baru yang berisiko: tidak ada; isi dan tanda akun ditulis tegas di kebijakan.
- Masukan tidak berubah. Tidak ada berkas terlarang yang dibuka; `ls` folder hanya memperlihatkan nama berkasnya.
