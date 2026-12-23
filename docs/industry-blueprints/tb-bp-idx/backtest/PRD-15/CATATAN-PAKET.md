# CATATAN PAKET PRD-15 (dua engine: E3 + E2)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p15x.xlsx` sama dengan mesin sel demi sel (4227 dari 4227),
hitung ulang LibreOffice 0 galat, cek neraca dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_prd15.sh`,
`model/uji_ubah_prd15.py`). Data REKAAN: `skenario_prd15/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Pabrik keramik dengan dua lini dalam satu entitas, Januari–Maret 2027 (BP):
- **Lini ubin (E3, konversi rendemen, satuan m² setara):** ubin keramik dan ubin granit porselen. Giling dan spray dryer, press, glasir dan
  dekorasi, kiln, sortir. Grade kedua dan afal dari sortir jadi produk ikutan (NRV); reject mentah dan regrind didaur ke body.
- **Lini sanitasi (E2, produksi diskret, satuan buah):** kloset, wastafel dan perlengkapan, paket kloset dan ubin proyek. Slip casting dengan
  cetakan gips (umur tuang), pengeringan, glasir, pembakaran, sortir; sebagian reject dijual sebagai produk KW.
- Kanal: toko bangunan dan distributor, proyek dan pengembang (dipakai kedua lini), ditambah kanal transfer internal lini ubin.
- Februari sepi (musim hujan, bulan pendek), Maret ramai. Pendapatan 5,64 / 4,57 / 6,37 miliar; laba bersih 493 / 430 / 749 juta;
  kas akhir 1,72 / 2,59 / 1,20 miliar (Maret menyentuh kas minimum, rekening koran 52 juta).
- Kapasitas: lini ubin menganggur di Januari (stok akhir tahun dihabiskan; utilisasi press 0,76 di bawah normal 0,85; faktor serap 0,90;
  beban menganggur 26,1 juta), shift tambahan press di Februari. Lini sanitasi shift tambahan sortir di Februari dan Maret.
- Tarif pool mengikuti jam mesin (listrik, air, pemeliharaan mesin) diisi di kedua engine.

## Aliran antar-engine (semua hidup)
1. **Penjualan internal dengan sisi pembeli:** lini ubin menjual ubin keramik lewat kanal `transfer ke lini sanitasi` (PORSI_INTERNAL 1,
   program dagang 20%, harga transfer 49.600/m²). Lini sanitasi membelinya sebagai bahan `ubin lantai paket proyek` (3 m² per paket, BASIS_PAKAI
   BAGUS, HARGA_PO_E2 = harga transfer). Volume transfer = rencana beli ubin lini sanitasi, dihitung tangan di `tulis_masukan.py` tanpa mesin;
   hasil mesin: `L2.IF.PDPT_INTERNAL` 50,4 / 63,0 / 67,2 juta = `L2.E2.BELI_RP[ubin]` persis. Dieliminasi dari pendapatan, beban pokok,
   piutang, utang bahan, dan PPN (rumus lapis umum).
2. **Biaya bersama lapis umum** dibagi 60% ubin, 40% sanitasi: diserap 495 / 582 / 552 juta dan 330 / 388 / 368 juta; `L1.9.CEK_SDM_BERSAMA` = 0.
3. **Kanal bersama:** pengiriman, komisi, listing, piutang, CKPN per kanal di lapis umum membaca `L2.IF.*` jumlah kedua engine.
Uji ubah kasus 1 (volume transfer, harga transfer, ubin per paket, porsi 70/30) dan kasus 2 (porsi 60/30 tidak habis, kanal bersama) cocok penuh.

## Input lapis khusus
Hidup: semua ASUMSI lapis khusus (harga landed kedua lini, resep body dan slip lewat KELOMPOK_BAHAN, kapasitas press dan tuang, rendemen,
grade kedua dan afal, energi gas dan listrik, porsi bersama, program dagang, retur). Tidak hidup: semua AKTUAL dan CEK pembandingnya
(stok fisik, kuantitas, gas tagihan, overhead GL, faktur) karena semua bulan BP; peta FSLI tidak ditampilkan.
Tambahan di luar daftar catatan DIMENSI registry (anggota.csv): produk `paket kloset dan ubin proyek`, bahan `ubin lantai paket proyek`, kanal transfer.

## Galat memo
Tidak ada galat; `galat.csv` hanya 7 peringatan BERIKUT bulan terakhir. Cek dinilai YA yang tidak nol hanya `CEK_KAP_UNIT` di tahap
dengan shift tambahan (press Feb, sortir sanitasi Feb–Mar): celah yang sudah dikenal.

## Celah registry/mesin
BARU (1):
1. **Upah variabel dan biaya shift tambahan milik satu engine ikut dibagi porsi biaya bersama.** `L2.E2/E3.UPAH_PRODUK` menjumlah ke
   `PORSI_BERSAMA × L1.9.BIAYA_SDM[LANGSUNG]`, dan `BIAYA_SDM[LANGSUNG]` memuat `L2.IF.UPAH_VARIABEL` semua engine (A-02). Bukti Februari:
   upah lini sanitasi 251,19 juta = 0,4 × 627,98 juta; shift tambahan press ubin 47,25 juta, 40% (18,9 juta) dibebankan ke produk sanitasi;
   upah variabel sanitasi 76,4 juta, 60% (45,8 juta) ke produk ubin. Paket satu engine tidak terkena (porsi 1).

Sudah dikenal, terlihat di paket ini: baris FSLI mencampur dua engine dengan huruf sama (FSLI_1 Januari = penjualan ubin saja 3.609.843.844;
FSLI_7 yang memakai huruf b dan p benar), sama dengan PRD-04 celah 2; `L1.8.KIRIM_UNIT` dikalikan volume campuran m² dan buah (Januari toko
bangunan 39.600 = 37.000 m² + 2.600 buah); laba antar-lini di persediaan tidak dieliminasi (di sini tidak nol: harga transfer 49.600 >
HPP ubin keramik 48.115–49.011; stok ubin di lini sanitasi Maret 453 m², selisih sekitar 0,3 juta); tidak ada baris registry yang menautkan
penjualan internal ke pembelian engine pembeli (PRD-04 celah 3; di sini ditutup lewat isian, kasus ubah 1 sengaja membuatnya tidak sama);
gugus AKTUAL `CEK_KUANTITAS_E2` salah lingkup (`kerja/LINGKUP-L3-SISA.md`); CEK_KAP_UNIT dan shift tambahan; cek pembanding aktual tidak
dijaga status bulan; pembagi tanpa penjaga di pos memo.

## Berkas bersama
Tidak ada yang diubah. `susunan_e2.py`, `susunan_e3.py`, `susunan_multi.py` dipakai apa adanya (tidak perlu blok PILIHAN).

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E, O, P untuk PRD-15.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Isian teks (BASIS_UPAH, KELOMPOK_BAHAN, BASIS_PAKAI) dibaca saat workbook dibangun, tidak tampil sebagai sel yang bisa diubah.
- Keputusan pemilik atas celah baru 1 dan celah antar-engine yang sudah dikenal.
