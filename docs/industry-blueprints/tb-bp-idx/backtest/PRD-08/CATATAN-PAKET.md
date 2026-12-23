# CATATAN PAKET PRD-08 (dua engine: E4 + E3)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p08x.xlsx` sama dengan mesin sel demi sel (4338 dari 4338),
hitung ulang LibreOffice 0 galat, cek neraca dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_prd08.sh`,
`model/uji_ubah_prd08.py`). Data REKAAN: `skenario_prd08/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Tambak dan pabrik pembekuan hasil perairan dalam satu entitas, satuan kg, Januari–Maret 2027 (BP):
- **Tambak (E4, kohort biologis):** kolam udang intensif (panen habis Januari, kolam dikeringkan, tebar ulang Februari), kolam udang
  tradisional (tebar Januari, panen parsial Maret), kolam ikan (panen parsial Januari, panen habis Februari, tebar ulang Maret).
  Semua biaya kohort dikapitalisasi ke aset biologis (biaya akumulasi; nilai wajar tidak dipakai). Hasil segar dijual ke pasar segar
  dan pengepul atau ditransfer ke pabrik sendiri.
- **Pabrik (E3, konversi rendemen):** udang beku headless besar dan kecil, udang beku kupas, fillet ikan beku; tahap cuci dan potong
  kepala atau kupas, sortir ukuran, pembekuan, glazing dan kemas; kepala, kulit, dan tulang sebagai produk ikutan. Kanal ekspor dan distributor.
- Pendapatan 12,13 / 9,79 / 12,88 miliar; laba bersih 2,03 / 0,82 / 0,62 miliar. Rekening koran dipakai lagi di Maret (dividen 1 miliar).
- Kapasitas: tambak menganggur Januari (utilisasi 0,56 di bawah normal 0,65; beban 16,9 juta); pabrik menganggur Januari (pembekuan 0,78
  di bawah 0,85; beban 21,6 juta) karena stok barang jadi awal dihabiskan, lalu Februari shift tambahan pembekuan (utilisasi 1,07; 31,5 juta)
  untuk membangun stok kontrak ekspor Maret.

## Aliran antar-engine (semua hidup)
1. **Transfer hasil panen pada harga pokok, dieliminasi.** E4 menjual ke kanal `pabrik pengolahan sendiri` pada `HARGA_TRANSFER_* = HPP_KG`
   (udang 44.408 / 44.408 / 46.499, ikan 19.953 / 20.773 / 20.773 per kg); E3 membeli `* segar tambak sendiri` pada `HARGA_BAHAN_SENDIRI_*`
   (nilai sama). `PORSI_INTERNAL` kanal itu = 1 (rumus L3). `L2.IF.PDPT_INTERNAL` 2.575 / 451 / 82 juta dikurangkan dari pendapatan dan beban pokok,
   utang bahan, dan PPN masukan. Kg transfer: udang 51.529 / 1.804 / 1.386, ikan 14.368 / 17.865 / 866. `CEK_TRANSFER_UDANG/IKAN/RP` = 0.
2. **Biaya bersama lapis umum** dibagi 25% tambak, 75% pabrik (`PORSI_BERSAMA_E4/E3`): diserap 281 / 307 / 299 juta dan 842 / 921 / 896 juta;
   `L1.9.CEK_SDM_BERSAMA` dan `CEK_PORSI_BERSAMA` = 0.
3. **Kanal lapis umum** = gabungan empat kanal kedua engine (piutang, kirim, CKPN, PPN per kanal).
Uji ubah kasus 1 dan 2 mengubah aliran ini (volume transfer, porsi bahan sendiri, porsi bersama tidak habis, harga transfer lewat biaya tambak dan skenario harga).

## Galat memo (mesin, tidak ditampilkan)
18 galat bagi nol, semua pos memo lapis khusus (celah yang sudah dikenal): `BIAYA_BENUR_EKOR` (bulan tanpa tebar), `BIAYA_KG_BIOMASSA`
(kolam kosong sesudah panen habis), `BIAYA_MORTALITAS_KG` dan `BIAYA_KG_PANEN` (bulan tanpa panen). Tidak ada galat di baris laporan.

## Celah registry, mesin, dan pembangkit (dengan bukti)
BARU:
1. **`LUAS_KOLAM` dipakai untuk dua hal** (registry L3): `TEBAR = LUAS_KOLAM × KEPADATAN` (→ `MASUK`) dan `masuk_ke L2.E4.LUAS_H` (basis alokasi LUAS).
   Bulan tanpa tebar harus diberi luas 0 (kepadatan 0 membuat `DOSIS_PERSIAPAN = PERSIAPAN_M2 / KEPADATAN` galat; uji: kepadatan intensif
   0/120/0 dengan luas tetap → `L1.15.CEK_NERACA` GALAT tiga bulan). Akibatnya pool berbasis LUAS (penyusutan tambak, pemeliharaan kolam)
   jatuh seluruhnya ke kohort yang menebar bulan itu (hasil.csv `L2.E4.ALOKASI[g=penyusutan tambak]`: Jan 23,2 juta semua ke tradisional,
   Feb 42,5 juta semua ke intensif, Mar semua ke ikan), dan bulan tanpa kohort menebar akan galat (`ALOKASI` dibagi `JUMLAH_h(LUAS_H)` = 0).
   Rekaan ini sengaja memberi satu kohort menebar per bulan. Butuh luas kolam terpakai terpisah dari luas tebar.
2. **Kuantitas transfer tidak ditautkan** (registry): `L2.E3.BELI_UNIT[m=* tambak sendiri]` dan `L2.E4.VOL_JUAL_BP[c=pabrik pengolahan sendiri]`
   dihitung terpisah; hanya `CEK_TRANSFER_*` yang menjaganya. Rekaan ini mengisi `PORSI_KANAL_PANEN` pabrik = kebutuhan bahan sendiri /
   `JUAL_P` dari jalan mesin sementara (`tulis_masukan.py`, presisi Decimal 34 digit). Bila berbeda (uji ubah kasus 1), eliminasi memakai sisi tambak
   sedangkan pembelian pabrik memakai sisi pabrik, sehingga utang bahan dan PPN masukan bergeser.
3. **Pembangkit, bukan registry: eliminasi internal ganda** di `susunan_multi.gabung` untuk engine yang daftar rangkanya sudah memuat
   `L1.0.NOL - L2.E<n>.IF_PDPT_INTERNAL` (E1, E4, E8, E9, E12: baris `INTERNAL`/`HPP_INTERNAL`), karena gabung menambah `ELIM` gabungan.
   Bukti: tanpa penyaring, banding 4314 dari 4338 (`L1.15.PENDAPATAN` Jan Excel 9.554 juta, mesin 12.129 juta; beda = `PDPT_INTERNAL`).
   Diatasi di `susunan_prd08.py` (spek E4 disaring); `susunan_multi.py` tidak diubah. Paket multi lain dengan engine itu kena hal yang sama.
Yang sudah dikenal, mengenai paket ini:
- `BEBAN_KERUGIAN_BIO` mencampur `JUMLAH_p` E4 dan E3 dalam satu baris L3: suku E3 (`AFKIR`) = 0 (Jan 196,6 juta = kematian 195,1 + susut 1,5;
  afkir pabrik 9,9 juta tidak ikut). Sama dengan PRD-04 celah 2 (MESIN.md §3.1). Tidak ditampilkan.
- `CEK_KAP_UNIT[pembekuan]` Feb −4.995 kg: tidak mengenal shift tambahan (sama dengan celah E2 yang dikenal, di E3).
- Cek pembanding aktual (`CEK_KOHORT_TUTUP`, `CEK_TERIMA`, `CEK_BIAYA_TAHAP`, `CEK_FCR`, `CEK_PAKAI_GL`, `CEK_MASSA`) tidak nol di bulan BP; tidak ditampilkan.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-08.

## Input lapis khusus
Hidup: 67 dari 67 ASUMSI lapis khusus. Tidak diisi: `KG_TERIMA_TIMBANG` (AKTUAL). Nilai wajar, plasma, hasil berulang (E4) dan blok pilihan E3 tidak dipakai.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk PRD-08.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah 1–3 (registry L3 PRD-08 dan `susunan_multi.py`).
