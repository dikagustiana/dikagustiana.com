# CATATAN PENYUSUN KUNCI PRD-26

Penyusun kunci tangan (gelombang Fase 7). Masukan `masukan/*.csv` dipakai apa adanya dan tidak diubah (TAMBAHAN-KUNCI-G, butir 1); butir "hasilkan masukan" dan "syarat skenario" di kartu tidak berlaku. Skrip: `/home/claude/skenario_prd26/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Python `-I`, pecahan presisi penuh).

## 1. Bahan yang dibaca dan kejujuran baca
- Dibaca: `KONTRAK.md`, `PRD-26/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-26/masukan/*.csv`, `skenario_prd03/hitung.py`, `tulis.py`, bagian awal `kunci_md.py`, beberapa baris awal `PRD-03/kunci.csv`.
- Tidak ada isi berkas terlarang yang dibuka. Dua kejadian kecil yang hanya memperlihatkan **nama** berkas, bukan isinya: (a) `wc -l` dengan pola `PRD-26/*.md` ikut mencetak jumlah baris `CATATAN-PAKET.md`; (b) `ls -la backtest/PRD-03/` memperlihatkan nama folder `paket/`, `keluaran*/`, dan nama berkas `banding.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md` (isinya tidak dibuka; folder `paket/` tidak di-`ls`).
- `PRD-03/kunci_rinci.csv` dan `PRD-03/CATATAN-PENYUSUN.md` yang disebut kartu tidak ada di folder itu; format `kunci_rinci.csv` diambil dari kartu (6 desimal).

## 2. Tafsiran atas kalimat yang ambigu atau kurang
| No | Kalimat / celah | Tafsiran yang dipakai | Pos terpengaruh |
|---|---|---|---|
| 1 | K-22a "kekurangan jam ÷ jam satu shift, dibulatkan ke atas" | Maret: kekurangan 7,94 jam ÷ 179,25 → 1 shift; biaya penuh Rp37,1 jt (35 jt × 1,06) walau kekurangan kecil. Jan dan Feb tanpa shift (utilisasi cetak 81% dan 97% tetapi jam mesin < jam tersedia). | BIAYA_SHIFT, SHIFT_PRODUK, UPAH_PRODUK, UPAH_HARIAN, utang gaji, semua laba Maret |
| 2 | K-65 cicilan saldo pembuka biaya dibayar di muka | Rp10 jt ÷ masa manfaat 12 (sisa masa kosong) = Rp833.333/bulan mulai Januari; ditambah Rp24 jt ÷ 12 dari pembayaran Januari. | AMORT_PREPAID, BEBAN_UMUM, PREPAID |
| 3 | K-82/K-96 saldo PPN bertanda | Februari lebih bayar (−4,75 jt) tetap di liabilitas modal kerja sebagai negatif; setoran Maret = max(0; saldo Feb) = 0. | SALDO_PPN, SETOR_PPN, MK_LIAB, arus kas |
| 4 | K-25 basis MASUK "input produksi × resep × (1 − pakai ulang)" | Input produksi = unit masuk pra-cetak (stasiun pertama); pakai ulang hanya kemasan karton lipat 2% dan cetak komersial 3%. Basis PROSES = unit keluar cetak untuk tinta dan film. | PAKAI kertas, tinta, film; seluruh biaya bahan |
| 5 | K-33 butir 3 "sisa dibagi menurut jam orang (semua stasiun)" | Jam orang per produk = Σ unit masuk × jam orang per unit masuk atas lima stasiun, termasuk stasiun BULANAN. | UPAH_PRODUK, BIAYA_PROD, HPP |
| 6 | K-22 jam mesin uji dan kemas | Nol (golongan QC); utilisasi 0 tetapi ikut dibandingkan untuk utilisasi penentu (tidak berpengaruh). | JAM_MESIN, UTIL_PENENTU |
| 7 | K-15 afal: "unit rusak total = input produksi − volume produksi" | Dipakai apa adanya (pcs setara, termasuk waste potong yang secara fisik lembar); afal tunai, kena PPN 11% penuh, tanpa piutang. | PDPT_GRADE2, PENDAPATAN, PPN_KELUARAN, kas |
| 8 | K-10a/O.2 HARGA_JOB per p × c | Ditulis untuk keempat kanal setiap produk (12 baris per bulan), termasuk kombinasi tanpa volume. PDPT_KOTOR dan PDPT_NETO juga ditulis 12 kombinasi (nol bila tanpa volume). | kunci_rinci |
| 9 | L1.15.LAIN_LAIN tanda | Nilai positif Rp1,2 jt di Februari = pendapatan lain-lain (menambah laba). Akun TB `LAIN_LAIN` = −1,2 jt (kredit). | LAIN, EBIT, AKUN:LAIN_LAIN |
| 10 | O.3 akun TB laba rugi | Kumulatif sejak Januari; `HPP` hanya beban pokok produk (tanpa kapasitas menganggur); `UPAH_HARIAN` termasuk shift; `OVH_LISTRIK/AIR/PEML_MESIN` = dasar + mengikuti kegiatan; `PENY` termasuk PABRIK; `LABA_JUAL_ASET` = −10 jt di Maret. Akun yang O.3 sebut nol ditulis 0. | baris `AKUN:` laba rugi |
| 11 | Akun TB `SALDO_LABA` | **Tidak ditulis.** KONTRAK §9 akan memberinya jumlah baris SALDO (termasuk laba tahun berjalan), padahal akun laba rugi juga tidak ditutup; dua tafsiran (−saldo laba penuh atau −saldo pembuka + dividen) sama-sama wajar. | AKUN:SALDO_LABA dilewati |
| 12 | Akun TB PPN/PPh bruto | Mengikuti KONTRAK §9 dan kunci PRD-03: `UTANG_PPN` = −(awal + keluaran kumulatif − setoran kumulatif), `PPN_MASUK` = masukan kumulatif; `UTANG_PPH` = −(awal + pajak kini kumulatif − PPh 29), `PPH25` = angsuran kumulatif. | AKUN:UTANG_PPN, PPN_MASUK, UTANG_PPH, PPH25 |
| 13 | K-63 pelepasan | Kendaraan: nilai buku akhir Feb = 360 − 150 = 210 jt; tanpa penyusutan Maret; laba 10 jt; harga dan akumulasi dihapus dari ASET_TETAP dan AKUM. | LAIN, PENY_TOTAL Maret, AKUN:ASET_TETAP/AKUM |
| 14 | K-64 sewa | Anuitas di muka 24 × 12 jt, r = 1%/bulan; Februari tanpa bunga; penyusutan hak guna masuk pool 3 mulai Februari dan ikut PENY_TOTAL. | POOL_NILAI penyusutan pabrik, KEUANGAN, LIAB_SEWA, ROU |
| 15 | K-29a, K-38 overhead tunai | Pool 4–10 dibayar penuh (dasar + kegiatan) + energi proses masuk dasar PPN masukan, utang lain-lain, dan akrual; bagian kegiatan dialokasi menurut jam mesin per produk tanpa faktor serap. | DASAR_BELI_LAIN, PPN_MASUKAN, AKRUAL, OVH_GERAK |
| 16 | K-71 bunga revolver | Dari saldo akhir bulan lalu; saldo nol sampai Februari, jadi bunga rekening koran nol di horizon; penarikan Maret Rp287,7 jt baru berbunga April. | KEUANGAN |

## 3. Syarat P
Menurut TAMBAHAN-KUNCI-G, bagian P paket ini tidak memuat syarat skenario. Semua pembagi yang disebut "tanpa penjaga" (kapasitas normal 0,85, jumlah jam orang, hasil kali (1 − reject)) tidak nol; semua pembagi berpenjaga juga tidak nol pada masukan ini (diperiksa `assert` di skrip). Tidak ada syarat yang tidak terpenuhi.

## 4. Pemeriksaan sendiri (semua lulus)
- `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; neraca pembuka seimbang.
- Aset = liabilitas + ekuitas tiap bulan (selisih 0 pecahan); kas akhir = kas awal + arus kas bersih; kas metode langsung = kas metode tidak langsung.
- Mutasi bahan, BDP, barang jadi menutup; pool teralokasi + beban kapasitas menganggur = jumlah pool (bagian dasar); bagian kegiatan habis teralokasi; upah langsung habis terbagi.
- Semua id `isian.csv` ada di `DAFTAR-INPUT.csv`; id `saldo_awal.csv` ada di `POS-SALDO.csv`; pos `kunci.csv` ada di `POS-LAPORAN.csv` atau `AKUN:` di `AKUN-TB.csv`; id `kunci_rinci.csv` sama dengan `POS-RINCI.csv`.
- Isian yang tidak dipakai hitungan (memo, sesuai O.1 dan K-20): L1.1.STATUS, L2.E2.HC_HARIAN, L3.PRD26.KAP_JAM_L3, L3.PRD26.ORANG_LINI, L3.PRD26.REVISI_KALI.

## 5. Yang dilewati atau belum teruji
- Dilewati: `AKUN:SALDO_LABA` (lihat tafsiran 11); akun neraca blok kosong berawalan K18_/K20_/K3_ dan akun memo (ELIMINASI, MAP) tidak ditulis.
- Cabang yang tidak teruji oleh masukan ini: penanda tidak lewat, tarif borongan per produk, skenario, valas, pengukuran kembali imbalan kerja, provisi, setoran modal, PPh 29, pajak tangguhan, uang muka, rugi fiskal, faktor serap nol pada pool berbasis nol, dua shift atau lebih.
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.

## Revisi 11
Dasar: `REVISI-11-KEBIJAKAN.md` dan KEBIJAKAN O.3, K-34. Jenis paket `tb`: hanya baris akun TB yang bertambah. Kunci dan skrip lama disimpan di `/home/claude/skenario_prd26/kunci/lama10/`; `hitung.py` tidak diubah, `tulis.py` dan `kunci_md.py` ditambah.

| Akun yang ditambah (kumulatif, rupiah) | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| BIAYA_DISERAP | -506.677.848 | -1.052.027.622 | -1.661.101.514 |

- Isi BIAYA_DISERAP: upah langsung K-33 (termasuk shift Maret), energi K-28, overhead K-32. Per bulan: 506.677.848; 545.349.773; 609.073.892. Tanpa bahan dan tanpa beban kapasitas menganggur.
- KAPITALISASI_BIAYA nol menurut kebijakan; tidak ditulis (tidak menambah baris nol).
- Kontrol TB (pecahan penuh, selisih tepat nol tiap bulan, ada sebagai `assert` di `tulis.py`): jumlah akun neraca dengan saldo laba = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; BIAYA_DISERAP = biaya pabrik menurut sifat dikurangi menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi (sebelum cadangan usang).
- `AKUN:SALDO_LABA` tetap tidak ditulis di kunci; di kontrol neraca dipakai minus saldo laba laporan. Semua akun laba rugi yang bernilai ditulis di kunci.
- Bukti pos lain tetap: jumlah baris data `kunci.csv` 423 menjadi 426; beda dengan salinan lama hanya baris tambahan di atas; `kunci_rinci.csv` sama byte demi byte. Berkas `masukan/` tidak berubah (md5 sebelum dan sesudah sama).
- Tafsiran baru yang berisiko: tidak ada.
