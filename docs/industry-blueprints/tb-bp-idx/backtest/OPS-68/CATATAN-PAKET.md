# CATATAN PAKET OPS-68 (dua engine: E8 + E12), workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya ini:
- workbook `model/o68x.xlsx` sama dengan mesin sel demi sel (3057 dari 3057);
- hitung ulang LibreOffice 0 galat (3632 rumus);
- cek neraca 0 (pembuka dan tiap bulan), semua baris HITUNGAN 0 tiap bulan, jumlah cek 0;
- 7 kasus ubah asumsi cocok penuh (`model/uji_ops68.sh`, `model/uji_ubah_ops68.py`).

Data REKAAN: `skenario_ops68/tulis_masukan.py` → `masukan/`. Status usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Agensi periklanan terpadu, Januari–Maret 2027 (BP), tanpa nama perusahaan, orang, merek, atau kota.
- **Fee kreatif (E8, jam orang):** retainer kreatif bulanan (14–15 akun, 80 jt, diskon 5%) dan proyek kampanye (12 / 6 / 15 diminta,
  Maret 2 ditolak; 200–210 jt, potongan KPI 2%, uang muka 30%). Peran: perencana strategi, kreator dan desainer (+4 lepas, lembur),
  manajer akun. Produksi pihak ketiga 65 jt per kampanye, perjalanan syuting 60% ditagih ulang.
- **Media pihak ketiga (E12, perantara):** televisi, digital dan performa, cetak dan radio berperan AGEN (komisi 8% / 7% / 10%,
  rebate pemilik media, fee kinerja digital per seribu tayang, utang kepada pemilik media atas tagihan kredit); media luar ruang
  berperan PRINSIPAL (blok titik reklame dibeli 38 jt, dijual 50 jt, stok 10 hari, hangus 3%, deposit 25%, uang muka pengiklan 15 hari).
- Angka: pendapatan 8,98 / 6,92 / 10,08 M; laba kotor 1,62 / 0,51 / 2,04 M; laba bersih 568 / −253 / 836 jt; kas 3,08 / 3,58 / 2,00 M
  (Maret rekening koran 1,29 M untuk dividen 1,5 M). Selisih modal kerja media (piutang pengiklan − utang media) 8,19 / 7,84 / 8,34 M.
- Kapasitas menganggur: Februari kreatif utilisasi penentu 0,73 (normal 0,85), beban menganggur 68,9 jt dan tenaga menganggur 498 jt;
  media utilisasi 0,73, beban 31,0 jt (Januari 5,3 jt). Tarif pool mengikuti kegiatan diisi: E8 alat, kendaraan, utilitas; E12 sistem, pusat layanan.

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** 3% fee proyek kampanye adalah materi kreatif untuk lini luar ruang sendiri (`L2.E8.PORSI_INTERNAL[c=fee proyek kampanye]`).
   `L2.IF.PDPT_INTERNAL` 70,6 / 35,3 / 80,3 jt dieliminasi sekali (ELIM `susunan_multi`) dari pendapatan, beban pokok, piutang, PPN.
2. **Biaya bersama lapis umum** dibagi 75% kreatif / 25% media (`L3.OPS68.PORSI_BERSAMA_E8/_E12`): diserap 1,65 / 1,68 / 1,69 M dan
   550 / 561 / 562 jt; `L1.9.CEK_SDM_BERSAMA` = 0. Jam tersedia media = orang langsung × 25%; porsi peran kreatif berjumlah 75%.
3. **Kanal bersama:** lapis umum memakai gabungan enam kanal (piutang pengiklan, DSO, CKPN, komisi, PPN). Kepemilikan kanal per lingkup
   di `anggota.csv`: kanal media hanya `c,E12`, retainer dan fee proyek hanya `c,E8`.
Uji ubah kasus 1 dan 2 mengubah aliran ini (internal 10% dan 0%, porsi 70/30 dan 70/20 tidak habis, DSO, CKPN, komisi kanal).

## Input lapis khusus
- Hidup: 55 dari 55 ASUMSI L3.OPS68 (termasuk teks PERAN dan PELANGGAN_KONTRAK; tenaga pitch masuk `L1.9.HC_KHUSUS[k=JUAL]`, 3 / 2 / 4 orang).
- Tidak hidup: 5 AKTUAL (`TIKET_TERBIT_AKTUAL_E12`, `TIKET_SETEL_AKTUAL_E12`, `JAM_TERTAGIH_AKTUAL_E8`, `FAKTUR_MEDIA_BLOK`, `ASET_KONTRAK_GL`);
  semua bulan BP, jadi 6 cek pembandingnya tidak ditampilkan (celah dikenal: tidak dijaga status bulan).
- Tidak ditampilkan: `CEK_KEPEMILIKAN_KANAL` (semua sukunya kanal yang sengaja tidak ada di lingkup itu; nol menurut susunan, 6 peringatan mesin).

## Galat memo
Tidak ada galat. `galat.csv`: 9 peringatan (6 anggota kanal pada `CEK_KEPEMILIKAN_KANAL`, 3 BERIKUT bulan terakhir).

## Celah BARU (registry), dengan bukti
1. **Eliminasi penjualan internal dari `L2.IF.BELI` membuat utang bahan negatif bila engine pembeli tidak mengekspor pembelian lewat IF_BELI.**
   `L1.14.UTANG_BAHAN = (L2.IF.BELI − L2.IF.PDPT_INTERNAL) × …`, dan `L1.13.PPN_MASUKAN` sama. Di sini pembeli internal adalah E12, yang
   `IF_BELI = L1.0.NOL` (pembelian blok lewat `IF_DASAR_PPN_MASUKAN` dan `UTANG_BIAYA`), jadi pengurangnya hanya mengenai bahan E8.
   Bukti (`/tmp/o68exp`, porsi internal 10%): `UTANG_BAHAN` −48,8 / 107,3 / −43,9 jt; `L2.IF.BELI` 189 / 209 / 226 jt lawan
   `PDPT_INTERNAL` 235 / 118 / 268 jt. Skenario dasar memakai 3% (utang bahan 126 / 204 / 155 jt, positif); uji ubah kasus 1 (10%)
   tetap cocok penuh Excel lawan mesin, tetapi neracanya memuat utang bahan negatif. Perluasan PRD-04 celah 3 (sisi pembeli tidak dimodelkan).

## Celah yang sudah dikenal, mengenai paket ini
- Baris lapis khusus yang mencampur huruf c dua engine (PRD-04 no. 2): `PDPT_NETO_TOTAL` Jan 5.585.940.000 = E12 saja (E8 3.416 jt hilang);
  `PDPT_AGENSI_TOTAL`, `PDPT_FEE_KOMISI_TOTAL` kehilangan suku E8; `UANG_MUKA_PENGIKLAN` = 0 padahal `E12.UM_PELANGGAN` luar ruang
  1.887 / 2.679 / 2.419 jt; `LABA_KOTOR_KAMPANYE` ikut salah (−1,84 M). Kelimanya tidak ditampilkan. `kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-68.
- `E12.HARGA_RATA` tanpa penjaga bagi nol (OPS-70 no. 1): kanal agen diberi stok blok awal 1 unit bernilai 0.
- Orang langsung tidak dibagi per engine (OPS-49 no. 3): cek batas "orang langsung tidak habis terbagi ke peran" = 20 orang (tim media).
- Upah harian kedua engine ikut dibagi porsi bersama (OPS-49 no. 2): `L1.9.UPAH_HARIAN[LANGSUNG]` 61,1 jt = E8 39,7 + E12 21,4 jt.
- Sisi pembeli penjualan internal tidak dimodelkan (PRD-04 no. 3); cek pembanding aktual tidak dijaga status bulan.

## Berkas
`skenario_ops68/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/susunan_ops68.py`, `model/uji_ops68.sh`, `model/uji_ubah_ops68.py`.
Berkas bersama tidak diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops54.sh` (E8) 2391/2391 dan kunci 111/111, `uji_ops67.sh` (E12) 2832/2832 dan kunci 111/111.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk OPS-68.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah baru 1 dan baris lapis khusus yang mencampur dua engine (registry atau mesin).
