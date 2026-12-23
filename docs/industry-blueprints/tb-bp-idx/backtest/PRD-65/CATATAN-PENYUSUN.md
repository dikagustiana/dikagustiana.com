# CATATAN PENYUSUN KUNCI PRD-65

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd65/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).
Masukan (`masukan/*.csv`) dibaca apa adanya dan tidak diubah (TAMBAHAN-KUNCI-G butir 1). Bahan yang dibaca: `KONTRAK.md`, `KEBIJAKAN.md` PRD-65, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan PRD-65, dan skrip pola `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`. Tidak ada registry, paket, mesin, `tertutup/`, `CATATAN-PAKET.md`, atau berkas lama di `skenario_prd65/` yang dibuka.

## 1. Kalimat yang ambigu atau kurang, tafsiran yang dipakai, pos terpengaruh

1. **K-19 pembanding NRV.** "biaya rata-rata per botol (K-35) + cukai melekat rata-rata (K-18a)" dibaca sebagai rata-rata bulan itu (dihitung sebelum afkir dan penjualan, pembagi stok awal + produksi), dikalikan stok barang jadi **akhir** bulan. Terpengaruh: CAD_NRV anggur Februari (14.098.744,43), BEBAN_NRV, HPP Februari dan Maret, persediaan.
2. **K-18c target stok pita.** "pita terpakai bulan berikut" = produksi bulan berikut × (1 + persen rusak) × (1 − porsi lunas keluar), dibagi hari kalender bulan itu; Maret memakai pita terpakai Maret (K-03). Terpengaruh: PITA_TEBUS_UNIT, PITA_SALDO, utang cukai, biaya jaminan, kas.
3. **K-18a bagian refund.** Botol afkir mengurangi saldo cukai melekat sebesar botol × rata-rata penuh; beban hanya (1 − refund). Bagian refund tidak dibukukan ke laba rugi maupun piutang, sehingga muncul sebagai kas masuk operasi lewat turunnya persediaan (dicek dengan kas metode langsung: refund dihitung sebagai penerimaan kas). Terpengaruh: BEBAN_CUKAI_HAPUS, CUKAI_JADI_SALDO, arus kas operasi.
4. **K-18b utang cukai Januari.** Saldo akhir dihitung dari cukai timbul Januari saja; saldo awal 5,52 M hanya dipakai untuk perubahan liabilitas modal kerja. Biaya jaminan memakai saldo **akhir** bulan itu.
5. **K-19a kemasan.** Kembali dan hilang dihitung dari kemasan di pasar awal bulan; nilai buku per unit = (saldo awal + pembelian − penyusutan bulan itu) ÷ (dimiliki awal + dibeli), dipakai untuk penghapusan kemasan hilang. Kemasan keluar = jumlah botol terjual semua produk (sebelum retur) × koefisien. Penghapusan kemasan ikut "penyusutan total" (K-101) dan ditambahkan kembali di arus kas operasi. Jaminan hangus = pendapatan lain-lain.
6. **Koefisien desimal di masukan.** Jam mesin pembotolan bir 0,000588235294 dan kemasan krat per botol 0,070833333333 dipakai persis seperti tertulis (bukan 1/1700 dan 17/240). Bila mesin memakai pecahan tepat, selisihnya kecil tetapi bisa di atas Rp 1 pada jam mesin, gerak overhead, dan kemasan krat.
7. **K-21 rendemen pematangan** = 1 − susut penguapan, tidak dikalikan lama pematangan (sesuai kalimat kebijakan).
8. **K-23b produk ikutan.** Target stok akhir memakai unit terbentuk bulan berikut (dari produksi bulan berikut).
9. **K-29 pool 3** memuat penyusutan tangki, lini baru (mulai Februari), dan hak guna gudang (tujuan PABRIK, mulai Februari).
10. **K-55 batas BPJS.** Batas JP 10 jt mengikat untuk kelompok UMUM (dasar upah 10,5 jt sesudah kenaikan); batas Kes 12 jt tidak mengikat.
11. **K-65 prepaid pembuka** diamortisasi 40 jt ÷ 12 (masa manfaat diisi, sisa masa kosong) per bulan, ditambah 60 jt ÷ 12 untuk pembayaran Januari.
12. **K-64 sewa.** Nilai kini anuitas di muka dari pembayaran bulan itu (40 jt, 24 bulan, 1% per bulan) = 858.232.845,21; bunga Februari nol, bunga Maret dari liabilitas akhir Februari.
13. **K-83/K-87.** Pajak tangguhan kosong (nol); laba komprehensif = laba bersih (OCI nol).
14. **PPN masukan tidak dapat dikreditkan (5%)** tidak dibukukan ke mana pun; utang usaha, utang lain, dan pembayaran capex/kemasan memakai faktor (1 + 11% × 95%), mengikuti pola PRD-01 yang teruji.
15. **Akun TB.** `AKUN:SALDO_LABA` = −(saldo awal + laba bersih kumulatif − dividen) sesuai O.2b, sehingga jumlah seluruh baris AKUN tidak nol (akun laba rugi kumulatif juga dicatat menurut sifat sebelum kapitalisasi). `AKUN:OVH_LISTRIK/AIR/PEML_MESIN` = bagian dasar + bagian mengikuti kegiatan. `AKUN:PENY` hanya aset tetap; `PENY_ROU` terpisah; penyusutan kemasan di `K18_BEBAN_PENY_KEMASAN`. Akun GA_ lain yang nol dan akun K3_ tidak ditulis; akun nol yang disebut eksplisit di tabel O.2/O.2b (KLAIM, VARIANS, JASA_MANAJEMEN, PROVISI_BEBAN, SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN, PROVISI, AKUM_OCI, K18_UTANG_PAJAK_ROKOK) ditulis nol. UTANG_BONUS dan ADP ditulis (nol pada akhir Maret untuk ADP).
16. **Pos rinci UPAH_VARIABEL** = jam orang pembotolan × 22.000 × indeks upah (tanpa shift tambahan, nol).

## 2. Syarat bagian P

Menurut TAMBAHAN-KUNCI-G butir 1, butir "hasilkan masukan" dan "syarat skenario" kartu tidak berlaku; bagian P PRD-65 tidak memuat syarat bernomor. Pernyataan faktual bagian P dan kebijakan yang dicek terhadap hasil hitung: utilisasi penentu pembotolan Januari 0,7602 / Februari 0,9994 / Maret 0,8760 (sesuai "±0,76, ±0,999, ±0,88"); faktor serap < 1 hanya Januari; cadangan NRV hanya anggur Februari dan dibalik penuh Maret (BEBAN_NRV kumulatif Maret 0); saldo PPN kurang bayar di ketiga bulan; pembagi nilai pita bir nol dan hasilnya nol; pembagi lain tidak nol.

## 3. Pos yang dilewati dan yang belum selesai

- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati: 41 pos × 3 bulan, 94 akun TB × 3 bulan (405 baris), dan 40 id rinci (378 baris).
- Pemeriksaan sendiri (98 butir, semua nol): tb_awal berjumlah nol dan selaras dengan saldo_awal; neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih = kas metode langsung; mutasi bahan, barang jadi (unit dan Rp), pita, cukai melekat, kemasan menutup; kredit ikutan = nilai masuk persediaan ikutan; pool habis teralokasi + beban menganggur; SDM LANGSUNG habis dialokasi; susut tak terpakai tidak negatif.
- Cabang yang tidak teruji masukan ini: input skenario L1.17, valas, tahap BORONG dan shift tambahan, rugi fiskal, PPh 29, penarikan rekening koran (hanya pelunasan Januari), saldo PPN/PPh lebih bayar, cadangan NRV bir dan spirit, refund spirit, provisi, uang muka, pajak tangguhan.

## Revisi 11 (jenis `tb`)

- **Bahan:** `REVISI-11-KEBIJAKAN.md`, bagian O.2, dan K-28, K-31 sampai K-34 di `KEBIJAKAN.md`. K-nn yang kalimatnya berubah (K-17, K-34, K-95) tidak mengubah hitungan. Skrip lama dijalankan dulu tanpa perubahan dan menghasilkan kunci lama byte demi byte. Salinan kunci dan skrip lama: `/home/claude/skenario_prd65/kunci/lama10/`.
- **Akun yang ditambah:** `BIAYA_DISERAP` = −(upah langsung + energi proses + overhead per produk), dari komponen yang sudah ada di `hitung.py`. Tidak memuat biaya bahan, cukai dan pita, kemasan beredar, beban kapasitas menganggur, atau kredit produk ikutan. Saldo kumulatif: Januari -680.214.235; Februari -1.480.508.364; Maret -2.283.060.922. Jumlah bulanannya sama persis dengan pemeriksaan silang di `REVISI-11-KEBIJAKAN.md`.
- **Akun nol:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol menurut O.2 dan tidak ditulis.
- **Kontrol TB (pecahan penuh, `kontrol_tb` di `tulis.py`):** jumlah akun neraca tepat nol di ketiga bulan; jumlah akun laba rugi tepat = −laba bersih kumulatif + saldo `IDLE` di ketiga bulan (laba bersih bulanan 1.053.829.270; 946.175.886; 1.114.540.049; saldo `IDLE` 28.929.427; 28.929.427; 28.929.427). Semua akun yang dipakai kontrol sudah tertulis di kunci, termasuk `SALDO_LABA`.
- **Bukti tidak ada yang ikut berubah:** semua 405 baris `kunci.csv` lama sama, ditambah 3 baris baru; `kunci_rinci.csv` sama byte demi byte; masukan tidak disentuh.
- **Tafsiran berisiko baru:** tidak ada; definisi akun cukup jelas dan kedua kontrol menutup tepat. Butir 15 di atas (akun laba rugi "sebelum kapitalisasi") kini dibaca bersama O.2 baru: akun menurut sifat tetap penuh, dan bagian yang diserap produk dikeluarkan lewat `BIAYA_DISERAP`. Jumlah baris di bagian 3 menjadi 95 akun dan 408 baris.
