# CATATAN PENYUSUN KUNCI PRD-61

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd61/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Python, `python3 -I`, Fraction penuh).

## Bahan yang dibaca
`KONTRAK.md`; `PRD-61/KEBIJAKAN.md`, `DAFTAR-INPUT.csv` (hanya untuk mencocokkan id), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`; `PRD-61/masukan/*.csv` (dibaca saja, tidak diubah); pola `skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py` (awal), dan contoh `PRD-03/kunci.csv`, `PRD-03/KUNCI.md` (awal). `masukan/tulis_masukan.py` **tidak** dibuka. Tidak ada registry, `paket/`, `tertutup/`, mesin, keluaran mesin, atau `/tmp` yang dibaca.

## Tafsiran yang dipakai (ambigu atau kurang di KEBIJAKAN)
1. **K-22a, shift Februari.** Jam mesin rakit dan uji akhir Februari 282,26 jam melawan jam dasar 282,00 jam (utilisasi 1,000923): kekurangan 0,26 jam membuka satu shift penuh (Rp191,7 jt). Maret juga satu shift. Pos: BIAYA_SHIFT, SHIFT_AKTIF, UPAH_PRODUK, UPAH_HARIAN, utang gaji, HPP, semua pos turunan. Sangat peka: selisih pembulatan kecil di mesin bisa menutup shift.
2. **Jam satu shift (K-22a)** memakai jumlah lini stasiun, sesuai kalimatnya; hanya rakit dan uji akhir yang punya shift cadangan, jadi lini press (2) tidak berpengaruh.
3. **Pool 9 (mutu) menurut volume produksi** yang menjumlah unit kendaraan dan unit suku cadang apa adanya (K-29): suku cadang menerima ±97% pool mutu. Dipakai persis seperti kalimat. Pos: OVH_PRODUK, BIAYA_PROD, HPP_UNIT kedua produk.
4. **Akun TB PPN dan PPh disajikan bruto** mengikuti KONTRAK butir 9 dan pola kunci PRD-03: `AKUN:UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), `AKUN:PPN_MASUK` = PPN masukan kumulatif; `AKUN:UTANG_PPH` = −(awal + beban pajak kini kumulatif − PPh 29), `AKUN:PPH25` = PPh 25 kumulatif. Pos laporan `L1.13.SALDO_PPN`/`UTANG_PPH` tetap saldo neto bertanda.
5. **Biaya dibayar di muka (K-65):** cicilan saldo pembuka = 400 jt ÷ masa manfaat 12 = 33,33 jt mulai Januari (sisa masa awal kosong), ditambah pembayaran Januari 1,44 miliar ÷ 12.
6. **Sewa (K-64):** PV anuitas di muka 36 × 120 jt pada 11%/12; Februari: aset dan liabilitas = PV, bayar pertama mengurangi liabilitas, bunga nol; Maret: bunga = saldo akhir Februari × 11%/12. Penyusutan hak guna PV/36 masuk pool 3 mulai Februari.
7. **Penyusutan aset lama** = (harga − nilai sisa) ÷ umur selama dalam umur sejak tanggal register, tanpa melihat akumulasi pembuka (lini rakit: akumulasi pembuka 14 miliar lebih besar dari 42 bulan × 291,67 jt; tetap disusutkan 291,67 jt/bulan).
8. **Aset hak pengembalian (K-13b)** memakai biaya per unit barang jadi bulan itu (sesudah biaya selesai bulan itu), unit retur pecahan; beban = saldo lalu − saldo kini.
9. **BPJS:** JHT, JKK, JKM tanpa batas (batas kosong); dasar tanpa lembur. Biaya shift tidak menambah dasar BPJS.
10. **Akun TB laba rugi** diisi menurut tabel O.2, termasuk akun yang nol. `AKUN:UPAH_HARIAN` termasuk biaya shift; `AKUN:HPP` hanya beban pokok produk; `AKUN:OVH_*` pool 4–6 = dasar + bagian kegiatan.
11. **`AKUN:SALDO_LABA`, `AKUN:PROVISI`, `AKUN:AKUM_OCI`, `AKUN:ASET_PAJAK_TANGGUHAN`, `AKUN:UM_BELI`, `AKUN:UM_JUAL`** tidak ditulis: SALDO_LABA di TB bergantung pada cara mesin menutup akun laba rugi (tidak dijelaskan KEBIJAKAN); sisanya nol tanpa mutasi (pola PRD-03).
12. **Kurs:** kit dihargai 8.250 USD × kurs bulan itu, bea masuk ikut harga; kurs catat 16.100 hanya memo, tidak ada selisih kurs di laba rugi.
13. **UTIL_PENENTU dan FAKTOR_SERAP** ditulis sebagai pecahan (1,000923 = 100,09%), sesuai KONTRAK (persen sebagai pecahan).
14. **Indeks `kunci_rinci.csv`:** semua kombinasi anggota ditulis, termasuk yang nol (suku cadang × stasiun, suku cadang × penjualan armada, cat pada cadangan usang).

## Syarat P
Menurut tambahan mandor, bagian P tidak memuat syarat skenario dan masukan tidak dibuat ulang; tidak ada syarat P yang dinilai. Pembagi bagian P(b) diperiksa: tidak satu pun bernilai nol pada masukan ini (semua stasiun punya jam tersedia, jumlah jam orang dan jam mesin positif, setiap bahan punya stok + pembelian, setiap produk punya stok + produksi).

## Pemeriksaan sendiri (semua selisih 0 dalam presisi pecahan)
tb_awal berjumlah nol dan selaras dengan saldo_awal (pemetaan per akun); neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode langsung = kas metode tidak langsung; pool (dasar + kegiatan) habis ke produk + beban menganggur; upah LANGSUNG habis terbagi; saldo bahan dan barang jadi = unit × harga rata-rata; mutasi provisi garansi menutup; tagihan bruto = liabilitas insentif + retur. Semua id isian ada di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci = POS-LAPORAN + `AKUN:` dari AKUN-TB, id kunci_rinci = POS-RINCI.

## Belum selesai / tidak teruji
- Tidak ada pos yang dilewati.
- Cabang yang tidak tersentuh masukan (skenario, revolver ditarik — kas tidak pernah di bawah minimum, pelepasan aset, pengukuran kembali imbalan, provisi umum, pajak tangguhan, PPh 29, valas) dihitung oleh skrip tetapi bernilai nol, jadi tidak teruji.

## Revisi 11
Dasar: `REVISI-11-KEBIJAKAN.md` dan KEBIJAKAN O.2, K-34. Jenis paket `tb`: hanya baris akun TB yang bertambah. Kunci dan skrip lama disimpan di `/home/claude/skenario_prd61/kunci/lama10/`; `hitung.py` tidak diubah, `tulis.py` dan `kunci_md.py` ditambah.

| Akun yang ditambah (kumulatif, rupiah) | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| BIAYA_DISERAP | -3.789.493.899 | -8.323.574.273 | -13.002.258.003 |

- Isi BIAYA_DISERAP: upah langsung K-33 (termasuk shift Februari dan Maret), energi K-28, overhead K-32; suku cadang hanya overhead. Per bulan: 3.789.493.899; 4.534.080.374; 4.678.683.731. Tanpa bahan dan tanpa beban kapasitas menganggur.
- KAPITALISASI_BIAYA nol menurut kebijakan; tidak ditulis (tidak menambah baris nol).
- Kontrol TB (pecahan penuh, selisih tepat nol tiap bulan, ada sebagai `assert` di `tulis.py`): jumlah akun neraca dengan saldo laba = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; BIAYA_DISERAP = biaya pabrik menurut sifat dikurangi menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi (sebelum cadangan usang).
- `AKUN:SALDO_LABA` tetap tidak ditulis di kunci; di kontrol neraca dipakai minus saldo laba laporan. Semua akun laba rugi yang bernilai ditulis di kunci.
- Bukti pos lain tetap: jumlah baris data `kunci.csv` 432 menjadi 435; beda dengan salinan lama hanya baris tambahan di atas; `kunci_rinci.csv` sama byte demi byte. Berkas `masukan/` tidak berubah (md5 sebelum dan sesudah sama).
- Tafsiran baru yang berisiko: tidak ada.
