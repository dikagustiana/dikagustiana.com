# CATATAN PAKET OPS-70 (dua engine: E1 + E12)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o70x.xlsx` sama dengan mesin sel demi sel (3630 dari 3630 sejak pencabutan pengganjal Des 2026; dulu 3642),
hitung ulang LibreOffice 0 galat (4001 rumus), cek neraca 0 tiap bulan dan semua baris HITUNGAN 0 tiap bulan (jumlah cek 0), dan 7 kasus
ubah asumsi cocok penuh (`model/uji_ops70.sh`, `model/uji_ubah_ops70.py`). Data REKAAN: `skenario_ops70/tulis_masukan.py` → `masukan/`.
KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`. Status: usulan.

## Cerita bisnis rekaan
Platform belanja daring, Januari–Maret 2027 (BP), tanpa nama perusahaan, orang, merek, atau kota:
- **Ritel sendiri (E1):** tiga kategori (barang konsumen cepat laku; elektronik dan rumah tangga, impor USD + bea masuk, 40% persediaan
  dibiayai; fashion) lewat dua kanal penjualan langsung (situs dan aplikasi; siaran langsung dan homeshop). Gudang pemenuhan lima aktivitas,
  kurir pihak ketiga; 30% paket siaran langsung diantar van sendiri. Jasa pemenuhan untuk penjual marketplace (pendapatan jasa pendukung).
- **Marketplace (E12):** barang konsumen dan elektronik berperan AGEN (komisi 8% / 4%, biaya layanan per pesanan, dana penjual di rekening
  penampung = kas dibatasi 13,1 / 11,5 / 15,3 M); iklan penjual berperan PRINSIPAL (bruto per seribu tayang, biaya penayangan di beban pokok,
  saldo iklan prabayar). Pelanggan menurut kontrak = penjual (subsidi penjual mengurangi pendapatan; voucher pembeli jadi beban pemasaran).
- Pendapatan 11,10 / 8,81 / 13,28 M; laba kotor 3,29 / 2,00 / 4,39 M; laba bersih 141 / −759 / 555 jt; kas 29,2 / 29,3 / 28,2 M.
  Februari sepi (rugi karena biaya tetap platform), Maret ramai menjelang bulan puasa.
- Kapasitas menganggur hanya Februari: gudang utilisasi penentu 0,75 (normal 0,80), beban 27,0 jt; layanan marketplace utilisasi 0,73,
  beban 109,1 jt. Tarif pool mengikuti kegiatan diisi: E1 listrik, air, alat per jam mesin; E12 sistem per pesanan, pusat layanan per jam.

## Aliran antar-engine (semua hidup)
1. **Penjualan internal yang dieliminasi:** 12% iklan penjual dibeli ritel sendiri (`L2.E12.PORSI_INTERNAL[c=iklan penjual]`);
   `L2.IF.PDPT_INTERNAL` 115,2 / 97,9 / 149,3 jt dikurangkan dari pendapatan dan beban pokok (eliminasi `susunan_multi`, sekali).
2. **Biaya bersama lapis umum** dibagi 60% ritel / 40% marketplace: diserap 680 / 722 / 744 jt dan 453 / 481 / 496 jt; `CEK_SDM_BERSAMA` = 0.
3. **Kanal bersama:** lapis umum memakai gabungan lima kanal (piutang mitra pembayaran, DSO, CKPN, komisi, listing, PPN per kanal).
   Kepemilikan kanal per lingkup di `anggota.csv`: kanal langsung hanya `c,E1`, marketplace dan iklan hanya `c,E12`; `CEK_KEPEMILIKAN_KANAL` = 0.
Uji ubah kasus 1 dan 2 mengubah aliran ini (internal 30% dan 0%, porsi 50/50 dan 60/30 tidak habis, DSO/CKPN/komisi kanal).

## Input lapis khusus
- Hidup: 89 dari 89 ASUMSI L3.OPS70 (termasuk teks PERAN, PELANGGAN_KONTRAK, BASIS_UPAH; BASIS_UPAH juga sebagai atribut anggota).
- Tidak hidup: AKTUAL `PIUTANG_MITRA_LAPORAN`, `TAGIHAN_KURIR` (bulan BP). CEK pembanding aktual (`CEK_KAS_PENAMPUNG`, `CEK_DANA_DICAIRKAN`,
  `CEK_PIUTANG_MITRA`, `CEK_KURIR`, `CEK_PERSEDIAAN_OPNAME`) tidak nol di BP (celah dikenal) dan tidak ditampilkan.
- `E1.UM_PRINSIPAL` dijadikan baris rumus dari lapis khusus supaya saldo pembuka terbaca (pola OPS-31; tanpa itu kas Excel selisih 330 jt).

## Galat memo
Tidak ada galat (galat.csv: 0 galat, 8 peringatan: 5 anggota kanal yang sengaja tidak ada di lingkup lain pada `CEK_KEPEMILIKAN_KANAL`, 3 BERIKUT).

## Celah registry/mesin BARU (bukti)
1. **`L2.E12.HARGA_RATA` = (saldo blok + beli) / (stok awal + beli unit) tanpa penjaga.** Kanal AGEN tanpa blok kuota (marketplace) → bagi nol,
   GALAT merambat ke beban pokok dan `CEK_NERACA` GALAT tiga bulan. Bukti: `/tmp/o70exp` (masukan dengan `STOK_UNIT` E12 = 0): 2 galat
   (`HARGA_RATA` kedua kanal marketplace, Jan), CEK_NERACA = GALAT Jan–Mar. Skenario mengisi `STOK_UNIT` awal 1 unit bernilai 0 di dua kanal
   marketplace (tanpa akibat angka; ditulis di catatan workbook). Pola sama dengan celah E2 PRD-22, kini di E12. Usul: `JIKA(penyebut, …, NOL)`.
   **Tertutup Des 2026** oleh penjaga pembagi registry (BP-SKEMA §13); pengganjal dicabut, lihat bagian "Pengganjal dicabut (Des 2026)".
2. **Catatan `L3.OPS70.TARIF_ANGKUT_E1` "per paket", rumus `L2.E1.BIAYA_ANGKUT` per unit** (UNIT_KANAL × tarif). Skenario mengisi per unit.

Celah yang sudah dikenal, mengenai paket ini: baris lapis khusus yang menjumlah huruf c dari dua engine (pola PRD-04 celah 2):
`PDPT_NETO_TOTAL` Jan 5.369.837.055 = E1 saja (E12 5.777.660.000 hilang); `VOUCHER_SUBSIDI_TOTAL`, `BIAYA_PEMBAYARAN_TOTAL` kehilangan suku E12,
`RETUR_REFUND_TOTAL` kehilangan suku E1 (220.380.361); `LABA_KOTOR_PER_PESANAN` ikut salah. Tidak ditampilkan. Sisi pembeli penjualan internal
tidak dimodelkan (PRD-04 celah 3: beban iklan di ritel tidak ada). Nama baris E12 bernuansa perjalanan (TINJAUAN K23). `kerja/LINGKUP-L3-SISA.md`
tidak memuat OPS-70. Pembagi tanpa penjaga di memo; Excel menulis 0 saat mesin galat.

## Berkas
`skenario_ops70/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/susunan_ops70.py`, `model/uji_ops70.sh`, `model/uji_ubah_ops70.py`.
Berkas bersama tidak diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops31.sh` (E1) 2307/2307 dan kunci 111/111, `uji_ops67.sh` (E12) 2832/2832 dan kunci 111/111.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk OPS-70.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah baru 1–2 dan baris ringkasan lapis khusus yang mencampur dua engine (registry atau mesin).

## Pengganjal dicabut (Des 2026)
Sumber daftar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (OPS-70 hanya no. 20) dan `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir OPS-70;
E1 dan E12 tidak punya rantai stasiun, jadi `TIDAK_LEWAT` tidak berlaku). Paket di `backtest/OPS-70/paket/` sudah yang baru.
- **Dicabut (1):** `L2.E12.STOK_UNIT` saldo awal 1 unit bernilai 0 di kanal AGEN `marketplace barang konsumen` dan
  `marketplace elektronik dan rumah tangga` → kini 0 (sama dengan kanal iklan). `skenario_ops70/tulis_masukan.py` baris `E12SA` dan komentarnya.
  `L2.E12.HARGA_RATA` kini dijaga (`JIKA(penyebut, …, NOL)`), bernilai 0 seperti sebelumnya.
- **Dibiarkan (0):** tidak ada butir OPS-70 berstatus BELUM. **Dikembalikan (0).**
- Isian lain diperiksa dan bukan pengganjal: `KUOTA_MAKS` iklan (kapasitas slot nyata), `TARIF_ANGKUT_E1` per unit (celah catatan no. 2,
  bukan pembagi; tidak diubah).

Pengaruh (mesin, masukan lama di `/tmp/o70_lama/k` lawan `keluaran/`): dari 6.963 sel hanya 6 berubah, yaitu `STOK_UNIT` dua kanal × 3 bulan
(1 → 0). `cek.csv` dan `tb_akhir.csv` identik; galat 0 (8 peringatan sama).

| Bulan | Laba bersih sebelum = sesudah | Jumlah aset sebelum = sesudah |
|---|---|---|
| Jan 2027 | 140.770.943 | 59.293.495.783 |
| Feb 2027 | −759.437.061 | 62.319.139.399 |
| Mar 2027 | 555.417.579 | 66.279.787.084 |

`CEK_NERACA` 0 tiap bulan. Workbook: `model/uji_ops70.sh` 0 galat rumus (4001), mesin cocok 3630 dari 3630; Neraca baris Cek 0 tiap bulan,
semua baris HITUNGAN sheet Cek 0 tiap bulan, Jumlah cek 0. Turun dari 3642 karena enam baris bernilai nol untuk kanal agen tidak lagi
dibangun (`E12.BELI_UNIT`, `E12.STOK_UNIT`, cek kuota `L1.91.E12_KUOTA` × dua kanal marketplace); tidak ada sel yang berbeda.
`model/uji_ubah_ops70.py`: 7 kasus cocok penuh dari 7 (sama). `model/susunan_ops70.py`: hanya satu kalimat CATATAN workbook diganti
(stok 1 unit → harga rata-rata tanpa stok bernilai nol oleh penjaga). Tidak ada perubahan registry, paket, mesin, atau berkas bersama yang dibutuhkan.
