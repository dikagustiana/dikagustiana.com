# CATATAN PAKET OPS-73 (dua engine: E12 + E10), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan. Engine E10 juga belum pernah diuji dengan kunci hitung tangan** (`model/susunan_e10.py` dari OPS-69,
dipakai apa adanya). Buktinya hanya: workbook `model/o73x.xlsx` sama dengan mesin sel demi sel (2463 dari 2463), hitung ulang LibreOffice 0 galat
(2935 rumus; sesudah pencabutan pengganjal 2451/2451 dan 2913 rumus, lihat bagian di bawah), cek neraca 0 dan jumlah cek 0 tiap bulan, 7 kasus ubah asumsi cocok penuh (`model/uji_ops73.sh`, `model/uji_ubah_ops73.py`).
Data: `skenario_ops73/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Platform digital terpadu, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Marketplace (E12, AGEN):** 1,10 / 0,82 / 1,25 juta pesanan, nilai rata-rata 135 / 132 / 140 rb; take rate 4,5%, biaya layanan 1.000 per pesanan,
  refund 2,5% (komisi dibalik), subsidi mitra 0,4% (pelanggan menurut kontrak = MERCHANT, mengurangi pendapatan), voucher pembeli 0,6% (Maret 1,2%)
  dan poin jadi beban pemasaran. Dana pembeli di rekening penampung (kas dibatasi 21,0 / 16,9 / 24,7 M), dompet 15% transaksi, 5% pembeli korporat berkredit.
- **Langganan (E10):** bulanan (220 rb pelanggan, 39 rb naik 42 rb Maret), tahunan prabayar (90 rb, 37,5 rb/bulan, saldo muka ±170 hari), pengguna
  gratis dengan iklan (2,6 juta; tayang berjenjang 12 lalu 8 per tayang di atas 100 tayang, diskon agensi 12%). Hosting, verifikasi, moderasi per
  pemakaian; tenaga teknologi riset/pengembangan (75% dikapitalisasi)/pemeliharaan; rilis 60% Maret (2,46 M ke perangkat lunak siap pakai);
  kredit SLA gangguan Februari 98 jt; kontrak lisensi musik merugi Februari 90 jt.
- Pendapatan 21,55 / 19,58 / 24,21 M; laba kotor 9,87 / 8,04 / 11,78 M; laba bersih 2,49 / 1,52 / 2,60 M; kas 47,2 / 51,7 / 44,1 M (Maret dividen 5 M).
- **Kapasitas menganggur:** marketplace Februari (utilisasi layanan 0,547 < normal 0,65; 295,4 jt), langganan Maret (klaster server baru,
  utilisasi 0,519 < 0,75; 961,9 jt). Tarif pool mengikuti kegiatan diisi: E12 sistem per pesanan dan pusat layanan per jam; E10 pusat data per jam server
  dan pemeliharaan platform per pengguna ditagih.

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** voucher langganan dijual lewat checkout marketplace; 3% pendapatan kanal komisi (`L2.E12.PORSI_INTERNAL`) adalah komisi atas
   voucher itu, dicatat E10 sebagai biaya pasokan `VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT` (2.000 per voucher) = `L2.IF.PDPT_INTERNAL`
   210,8 / 154,4 / 247,2 jt, sama persis; dieliminasi sekali (`susunan_multi`).
2. **Biaya bersama lapis umum** 45% marketplace, 55% langganan: diserap 2.485 / 2.616 / 2.660 jt dan 3.037 / 3.197 / 3.251 jt; `CEK_SDM_BERSAMA`, `CEK_PORSI_BERSAMA` = 0.
3. **Kanal:** lapis umum memakai ketiga kanal (piutang, DSO, CKPN, komisi penjual iklan, PPN per kanal membaca L2.IF). Kepemilikan per lingkup di
   `anggota.csv` (komisi hanya `c,E12`; langganan dan iklan hanya `c,E10`), jadi `CEK_KEPEMILIKAN_KANAL` = 0 secara struktural (3 peringatan mesin
   "anggota tidak ada di dimensi"; pembangkit tidak menampilkan baris yang statis nol).
Uji ubah kasus 1–2 mengubah aliran ini (internal 6% dengan biaya pasokan yang tidak sama; porsi 60/35 tidak utuh).

## Input lapis khusus
- Hidup: 60 dari 60 ASUMSI L3; 318 sel L3 dengan `masuk_ke` sampai ke sel engine dengan nilai sama (`hasil.csv`).
- Tidak diisi: 3 AKTUAL (`PEL_BILLING_E10`, `TAGIHAN_CLOUD`, `PL_DEV_GL`; bulan BP); 6 CEK pembanding L3 tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3): E12 porsi internal, biaya layanan, porsi kredit, hari refund, poin, kompensasi, beban jual khusus, tenaga harian,
  pool; E10 komisi afiliasi, perpanjangan, kontrak merugi, tarif pool, pasokan, perangkat dummy.
- Tidak hidup (tanpa baris L3, bukan bisnis ini): E10 lisensi/pemeliharaan, perangkat bundel dan dipasang, aktivasi, kompensasi, garansi, pungutan
  regulator; E12 blok kuota, deposit, biaya tur, pihak ketiga, dana jamaah, uang muka keberangkatan.

## Galat memo
`L2.E10.NRR[pengguna gratis]` (ARR awal 0) dan `L2.E12.TAKE_NETO_PERAN[PRINSIPAL]` (tanpa kanal prinsipal) bagi nol tiga bulan; Excel menulis 0
(celah dikenal: pembagi tanpa penjaga di memo). Tidak ada galat di baris laporan.

## Celah BARU (dengan bukti)
1. **Registry E10, blok perangkat tanpa penjaga bagi nol:** `HARGA_RATA[v]`, `ALOK_PERANGKAT[o,v]` (SSP_PERANGKAT + SSP_BERULANG), `PENY_PERANGKAT[v]`
   (÷ UMUR_PERANGKAT). Lapis khusus OPS-73 tidak punya DIMENSI perangkat, jadi paket tanpa perangkat tetap harus mengisi anggota v. Bukti `/tmp/o73exp/k`
   (stok perangkat 0, SSP dan umur tidak diisi; registry sebelum penjaga Des 2026): 11 galat asal (`HARGA_RATA`, `PENY_PERANGKAT` Jan, `ALOK_PERANGKAT` 3 plan × 3 bulan), `CEK_NERACA` GALAT
   Jan–Mar. Skenario mengisi SSP 1, umur 1 (tanpa akibat angka); stok 1 unit dicabut Des 2026 sesudah `HARGA_RATA` dijaga. Sama polanya dengan E12 `HARGA_RATA` (celah OPS-70, juga diakali
   di sini: bukti `/tmp/o73exp/k2`, CEK_NERACA GALAT). Usul: `JIKA(penyebut, …, NOL)`.
2. **Registry L3, `HPP_TOTAL` = `E12.IF_HPP + E10.IF_HPP`** sebelum eliminasi internal: Jan 11.890,3 jt lawan beban pokok laporan 11.679,5 jt (selisih 210,8 jt
   = penjualan internal). Memo; label workbook menyebut "sebelum eliminasi".
3. **Catatan registry L3:** `BEBAN_PEMASARAN_TOTAL` (dasar `CAC_PER_PENGGUNA`) hanya beban jual engine, tanpa promosi lapis umum: Jan 1.422,7 jt lawan
   beban penjualan laporan 3.892,5 jt; CAC juga membagi beban promosi marketplace dengan pengguna baru langganan. Memo.
Sudah dikenal, hanya dirujuk: baris L3 yang menjumlah huruf c dua engine (`PDPT_NETO_TOTAL` Jan 7.027,4 jt = E12 saja, suku E10 14.728,7 jt hilang;
`ARPU_TOTAL`, `LABA_KOTOR_PER_PENGGUNA` ikut salah; tidak ditampilkan); `VOL_DISTRIBUSI` E10 dua arti (OPS-69 celah 3: `SUSUT_JARINGAN` tak bermakna; uji ubah
dengan voucher 0 memberi `SUSUT_PCT` GALAT di mesin, 0 di Excel); nama pool E12 bernuansa perjalanan; Excel menulis 0 saat mesin galat bagi nol.
`kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-73.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` §4 (butir 20/21 dan 34; BP-SKEMA §13). `kerja/RUTE-PRODUK.md` tidak memuat OPS-73 (tidak ada pengganjal rute).
- **Dicabut (2):**
  1. E10 stok perangkat 1 unit bernilai 0 (`saldo_awal` `L2.E10.STOK_UNIT[v=perangkat pelanggan tidak dipakai]` 1 → 0); `L2.E10.HARGA_RATA` kini `JIKA(penyebut, …, NOL)` (butir 21).
  2. E12 stok blok 1 unit bernilai 0 (`L2.E12.STOK_UNIT[c=komisi transaksi platform]` 1 → 0); pola sama dengan butir 20 (OPS-70), `L2.E12.HARGA_RATA` kini dijaga.
- **Dibiarkan (1):** E10 `SSP_PERANGKAT` 1 dan `UMUR_PERANGKAT` 1 untuk anggota perangkat "tidak dipakai" (butir 34 BELUM, kelas b: `ALOK_PERANGKAT`, `PENY_PERANGKAT` membagi uang, penjaga belum dipasang). Celah 1 di atas untuk bagian ini tetap terbuka.
- **Dikembalikan:** tidak ada.
- **Pengaruh angka:** mesin atas masukan lama (`/tmp/o73lama/out`) lawan baru (`keluaran/`): 5301 sel sama himpunannya; yang berubah hanya 6 sel `STOK_UNIT` itu sendiri (1 → 0). `HARGA_RATA` 0 sebelum (0 ÷ 1) dan sesudah (penjaga). GALAT 0 lawan 0; cek neraca 0 tiap bulan.
  Laba bersih Jan/Feb/Mar 2.493.767.741 / 1.519.204.866 / 2.604.854.032 dan jumlah aset 109.399.222.810 / 113.384.708.161 / 116.605.278.205 sama persis sebelum dan sesudah.
- **Workbook:** `bash model/uji_ops73.sh` 0 galat rumus (2913 rumus, sebelumnya 2935), mesin cocok 2451 dari 2451 (sebelumnya 2463); cek neraca dan jumlah cek 0 tiap bulan.
  Berkurang 5 baris karena pembangkit tidak menampilkan baris yang statis nol: `STOK_UNIT` dan `BELI_UNIT` E10/E12 dan `L1.91.E12_KUOTA`. Teks catatan di `model/susunan_ops73.py` disesuaikan; `uji_ubah_ops73.py` tidak diubah.
- **Uji ubah:** `python3 model/uji_ubah_ops73.py` 7 kasus cocok penuh dari 7 (seperti sebelumnya).

## Berkas
Skenario `skenario_ops73/tulis_masukan.py`; susunan `model/susunan_ops73.py`; uji `model/uji_ops73.sh`, `model/uji_ubah_ops73.py`.
Berkas bersama **tidak diubah** (susunan_e10, susunan_e12, susunan_multi dipakai apa adanya). Regresi sesudahnya: `uji_prd04.sh` 3912/3912,
`uji_ops67.sh` (E12) 2832/2832 + kunci 111/111, `uji_ops69.sh` (E10) 2535/2535, `uji_ops70.sh` (E1+E12) 3642/3642.

## Belum selesai
- Kunci hitung tangan untuk OPS-73 dan E10; KEBIJAKAN.md bagian B–E.
- Blok pembanding aktual E10/E12 dan CEK aktual L3; keputusan pemilik atas celah 1–3 dan baris L3 yang mencampur dua engine.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
