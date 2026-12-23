# CATATAN PENYUSUN KUNCI PRD-71

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd71/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`), dijalankan dengan `python3 -I`. `masukan/` dibaca apa adanya dan tidak diubah.

## 1. Pemeriksaan sendiri (semua lulus, selisih tepat nol dalam pecahan)
- `tb_awal.csv` berjumlah 0; neraca pembuka dari `saldo_awal.csv` seimbang (aset = liabilitas + ekuitas) dan selaras dengan `tb_awal.csv`.
- Aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung (dihitung terpisah).
- Mutasi menutup: bahan (Rp dan satuan, saldo Rp = satuan × harga rata-rata), barang jadi (unit dan Rp, saldo = unit × biaya per kotak), WIP, aset pengembangan, THR/bonus, sewa, prepaid.
- Pool habis teralokasi + beban kapasitas menganggur = jumlah pool; bagian kegiatan habis terbagi; upah langsung habis terbagi.
- Semua id `isian.csv` ada di DAFTAR-INPUT; id `saldo_awal.csv` ada di POS-SALDO; pos `kunci.csv` ada di POS-LAPORAN atau `AKUN:` di AKUN-TB; id `kunci_rinci.csv` sama persis dengan POS-RINCI.
- Utilisasi penentu cocok dengan angka di K-22 (69,8% / 91,9% / 83,5%) dan faktor serap Januari ±0,872 (K-31).

## 2. Tafsiran yang dipakai (kalimat kurang tegas)
1. **TB saldo laba tidak ditulis.** KONTRAK no. 9 bisa dibaca bahwa akun SALDO_LABA = baris SALDO (termasuk laba berjalan) atau = tb_awal − dividen (laba masih di akun laba rugi). Karena ambigu, `AKUN:SALDO_LABA` dilewati. Pos `L1.13.SALDO_LABA` (laporan) ditulis = awal + laba bersih − dividen.
2. **PPN dan PPh di TB bruto** mengikuti pola kunci PRD-03: `AKUN:UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), `AKUN:PPN_MASUK` = PPN masukan kumulatif; `AKUN:UTANG_PPH` = −(awal + beban pajak kini kumulatif), `AKUN:PPH25` = PPh 25 kumulatif. Jumlah pasangan = saldo bertanda K-82/K-84.
3. **Bagian pool mengikuti kegiatan (K-29a)**: jumlah ketiga bagian kegiatan dibagi ke produk menurut porsi jam mesin; tidak kena faktor serap, jadi tidak masuk beban menganggur Januari. `POOL_NILAI` pool 4–6 hanya bagian dasar; akun `OVH_LISTRIK/AIR/PEML_MESIN` = dasar + kegiatan. Overhead tunai (akrual K-66, dasar PPN K-81, utang lain K-92) memakai dasar + kegiatan pool 4–10 + energi.
4. **Aset hak pengembalian (K-13b)** memakai biaya per kotak bulan itu (K-35) dan hari retur terutang produk (45). Beban hak per produk = saldo bulan lalu − saldo bulan itu (Januari dari saldo pembuka 9 jt / 12 jt).
5. **Beban usang (K-35a)** satu angka = Δ cadangan tiga bahan + Δ cadangan tiga produk (maklon 0), bertanda; Februari dan Maret negatif (pemulihan).
6. **Pool 3** = penyusutan aset tetap PABRIK + penyusutan hak guna gudang karantina (mulai Februari) × porsi bersama 1; mesin kemas tambahan disusutkan mulai Maret (4 M ÷ 120). Pool 1 dan 2 = biaya SDM kelompok (gaji+lembur, THR, bonus, BPJS) × 85%.
7. **Kapitalisasi pengembangan** = (biaya SDM TIDAK_LANGSUNG + STAF_PABRIK) × 15%; amortisasi kapitalisasi baru mulai bulan yang sama (÷60); cicilan saldo pembuka 6 M ÷ 40 = 150 jt. Amortisasi masuk beban pokok dan penyusutan total; kapitalisasi di arus kas investasi.
8. **Sewa (K-64)**: nilai kini anuitas di muka 36 × 85 jt dengan 11%/12; Februari bunga 0, pembayaran pertama langsung mengurangi liabilitas; Maret bunga = liabilitas akhir Februari × 11%/12. Penyusutan hak guna = nilai kini ÷ 36.
9. **Prepaid (K-65)**: saldo pembuka 300 jt ÷ 12 (masa manfaat, karena sisa masa kosong) = 25 jt/bulan mulai Januari; pembayaran Januari 960 jt ÷ 12 = 80 jt/bulan mulai Januari.
10. **THR** dibayar Maret = utang THR pembuka + akrual Januari–Maret (dasar upah sudah naik 6,5%). Bonus diakru, tidak dibayar dalam horizon.
11. **BPJS**: JHT, JKK, JKM tanpa batas (batas kosong); dasar iuran tanpa lembur.
12. **Target stok (K-03)**: Maret memakai jual Maret untuk barang jadi, dan pemakaian Maret untuk target bahan; target bahan Februari memakai pemakaian Maret hasil rencana produksi Maret.
13. **Pembulatan**: setengah menjauhi nol, hanya saat menulis; `kunci_rinci.csv` 6 desimal. `UTIL_PENENTU` dan `FAKTOR_SERAP` ditulis sebagai pecahan (0,697896…), bukan persen.
14. **Indeks rinci**: baris berdimensi ditulis untuk semua anggota, termasuk kombinasi bernilai nol (mis. royalti produk tanpa lisensi, pasangan produk × kanal tanpa volume).
15. **Akun laba rugi TB** ditulis kumulatif sejak Januari sesuai O.2 (beban pokok produk saja di `HPP`; menganggur, afkir, royalti, amortisasi, hak pengembalian, usang di akunnya masing-masing; SDM penuh termasuk bagian dikapitalisasi).

## 3. Syarat bagian P yang tidak terpenuhi
Tidak ada. Menurut tambahan mandor, bagian P tidak memuat syarat skenario; semua pembagi yang disebut "tidak nol" memang tidak nol pada masukan ini.

## 4. Pos yang dilewati
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Akun TB yang tidak ditulis: `SALDO_LABA` (tafsiran 1), dan akun memo/blok netral tanpa angka (`MAP`, `ELIMINASI`, `DERIVATIF`, `KAS_DIBATASI_LAIN`, `K18_PERS_PITA`, `K18_UTANG_CUKAI`, `K18_UTANG_PAJAK_ROKOK`, `K18_PROVISI_GARANSI`, `K20_UTANG_PPNBM`, `K20_PIUTANG_PPNBM`).

## 5. Cabang yang tidak teruji oleh masukan ini
Rekening koran tidak pernah ditarik (kas selalu di atas 5 M); saldo PPN dan utang PPh tidak pernah negatif; beban pajak kini tidak pernah negatif; tanpa pelepasan aset, skenario, valas, shift tambahan, upah harian/borongan, pesangon, pengukuran kembali, provisi; royalti minimum hanya mengikat di Januari; faktor serap 1 di Februari–Maret; amortisasi saldo pembuka belum habis.

## 6. Yang belum selesai
Tidak ada untuk lingkup kunci ini. Memo lapis khusus (FSLI, selisih kurs memo, porsi menunggu rilis) tidak dihitung karena tidak ada di POS-LAPORAN maupun POS-RINCI.

## Revisi 11
Dasar: `REVISI-11-KEBIJAKAN.md` dan KEBIJAKAN O.2, K-34, K-29b. Jenis paket `tb`: hanya baris akun TB yang bertambah. Kunci dan skrip lama disimpan di `/home/claude/skenario_prd71/kunci/lama10/`; `hitung.py` tidak diubah, `tulis.py` dan `kunci_md.py` ditambah.

| Akun yang ditambah (kumulatif, rupiah) | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| BIAYA_DISERAP | -3.638.431.329 | -7.809.826.757 | -11.931.678.505 |
| KAPITALISASI_BIAYA | -138.503.239 | -277.006.478 | -415.509.716 |

- Isi BIAYA_DISERAP: upah langsung K-33, energi K-28, overhead K-32 (pool 1 dan 2 sesudah kapitalisasi). Per bulan: 3.638.431.329; 4.171.395.428; 4.121.851.748. Tanpa bahan dan tanpa beban kapasitas menganggur.
- Isi KAPITALISASI_BIAYA: (SDM TIDAK_LANGSUNG 380.160.270 + SDM STAF_PABRIK 543.194.655) × porsi biaya bersama × 15% = 138.503.238,75 tiap bulan. Dulu akun ini tidak ditulis di kunci.
- Kontrol TB (pecahan penuh, selisih tepat nol tiap bulan, ada sebagai `assert` di `tulis.py`): jumlah akun neraca dengan saldo laba = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; BIAYA_DISERAP = biaya pabrik menurut sifat sesudah kapitalisasi dikurangi menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi (sebelum cadangan usang).
- `AKUN:SALDO_LABA` tetap tidak ditulis di kunci; di kontrol neraca dipakai minus saldo laba laporan. Semua akun laba rugi yang bernilai ditulis di kunci.
- Bukti pos lain tetap: jumlah baris data `kunci.csv` 450 menjadi 456; beda dengan salinan lama hanya baris tambahan di atas; `kunci_rinci.csv` sama byte demi byte. Berkas `masukan/` tidak berubah (md5 sebelum dan sesudah sama).
- Tafsiran baru yang berisiko: tidak ada.
