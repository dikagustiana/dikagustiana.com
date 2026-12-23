# Rumus yang dicurigai salah: memo keputusan untuk pemilik (Fase 7 paket 7, 20 Des 2026)

Status: USULAN. HANYA MEMO: tidak ada rumus registry yang diubah untuk butir di sini. Dampak dihitung pada SALINAN registry di /tmp
(`/tmp/s7/alat/dampak.py`, hasil `/tmp/s7/dampak_f*.txt`) terhadap data rekaan; "kunci berubah" = hasil banding kunci tangan bila
perbaikan diterapkan dan kunci tidak disesuaikan. Angka Rp rekaan, dibulatkan. Pilih per butir: YA (perbaiki registry, lalu kunci yang
disebut harus ditinjau ulang oleh penyusun kunci) atau TIDAK (biarkan, dicatat sebagai kebijakan).

## Ringkasan

| No | Butir | Jenis salah | Usulan | Paket rekaan berubah | Kunci tangan berubah |
|---|---|---|---|---|---|
| 1 | Utang gaji kelompok langsung tercatat dua kali (E8) | liabilitas dan kas lebih saji | buang utang gaji engine dari ekspor liabilitas | 8 paket E8 | OPS-54 (21 pos) |
| 2 | PPN atas uang muka kontrak tidak dipungut (E8) | PPN keluaran dan utang PPN kurang saji di bulan uang muka | uang muka masuk dasar PPN saat diterima (pola E5, E7, E10) | 8 paket E8 | OPS-54 (23 pos) |
| 3 | Piutang kanal agen dihitung dari nilai transaksi penuh + PPN (E12) | piutang lebih saji, kas kurang saji | PPN di piutang dihitung dari dasar PPN (komisi), bukan dari nilai tagihan | OPS-67; bila dibuat di lapis umum: 22 paket | OPS-67 (72 pos); versi lapis umum juga OPS-40, OPS-46, OPS-69, OPS-73, PRD-72 |
| 4 | Uang muka di E5: saldo pembuka tidak pernah diakui; tiket diakui garis lurus sejak diterima (OPS-55; kartu menyebut OPS-56) | liabilitas kontrak dan piutang/kas lebih saji; waktu pengakuan | saldo pembuka ikut diakui; tiket diakui di bulan kunjungan | 14 paket E5 bersaldo uang muka | OPS-40, OPS-69, PRD-72 (belum disimulasikan) |
| 5 | Saldo pembuka aset pengembangan tidak diamortisasi (E8, OPS-54) | beban amortisasi kurang saji | amortisasi saldo pembuka atas sisa masa (isian baru) | OPS-50, 52, 53, 54, 63 | OPS-54 |
| 6 | Dasar PPN keluaran tidak dikurangi promo (E12, OPS-67) | PPN keluaran lebih saji bila promo memotong harga di faktur | kurangi potongan promo dari dasar PPN | OPS-67, 68, 70, 73 | OPS-67 (31 pos), OPS-73 (35 pos) |
| 7 | Harga rata-rata blok kanal agen tanpa stok (E12, OPS-67) | dulu galat | sudah TERTUTUP (penjaga pembagi paket 1) | – | – |
| 8 | Bahan dapur INTERNAL tanpa produk asal dibeli harga nol (OPS-33) | biaya bahan kurang saji bila peta tidak diisi | pilih sumber harga, atau tetap nol dengan cek | OPS-33 (hanya bila peta kosong) | – (OPS-33 tanpa kunci) |

Keputusan lain yang sudah tercatat di SERAH-TERIMA §7 (PPN/PPh lebih bayar PRD-07, akun HPP OPS-40, reklasifikasi ganda di TB OPS-64)
tidak diulang di sini.

## 1. Utang gaji kelompok langsung tercatat dua kali (E8)
- Rumus sekarang: lapis umum mencatat utang gaji tiap kelompok = (gaji bulanan + upah harian) × hari belum dibayar ÷ hari kalender,
  termasuk kelompok LANGSUNG. Engine jasa (E8) mencatat lagi utang gaji tenaga jasa = (gaji bulanan LANGSUNG + upah variabel engine)
  × hari utang ÷ hari kalender, lalu mengekspornya sebagai liabilitas operasi lain (`L2.E8.IF_LIAB_OPS_LAIN`).
- Mengapa dicurigai: gaji yang sama dua kali menjadi utang; tidak ada beban kedua, jadi selisihnya ditutup kas (kas naik sebesar
  kenaikan utang kedua). KUNCI OPS-54 sendiri menulis "berdiri di samping utang gaji lapis umum".
- Bukti angka (OPS-54): utang gaji lapis umum LANGSUNG 93,2 / 102,9 / 93,2 jt; utang gaji engine 55,9 / 61,8 / 55,9 jt (saldo pembuka
  50 jt). Bila dibuang dari ekspor: liabilitas turun 55,9 / 61,8 / 55,9 jt, kas turun 5,9 / 11,8 / 5,9 jt; neraca berselisih 50 jt karena
  saldo pembuka engine juga ada di data rekaan.
- Usulan: `L2.E8.IF_LIAB_OPS_LAIN` = liabilitas kontrak saja (baris utang gaji engine dibuang atau dijadikan memo), dan saldo pembuka
  utang gaji engine di data rekaan dikosongkan (data, oleh penyusun).
- Berubah: OPS-49, 50, 52, 53, 54, 63, 68, 74 (neraca masing-masing berselisih sebesar saldo pembuka engine sampai data disesuaikan).
  Kunci: OPS-54 21 pos dari 378.

## 2. PPN atas uang muka kontrak (E8)
- Rumus sekarang: dasar PPN keluaran E8 = dasar tagihan = pendapatan − kenaikan pekerjaan belum ditagih − pendapatan yang dilunasi dari
  uang muka. Uang muka saat diterima tidak masuk dasar PPN.
- Mengapa dicurigai: PPN terutang saat pembayaran (termasuk uang muka) diterima. Akibatnya bagian pendapatan yang dilunasi uang muka
  tidak pernah kena PPN. Engine lain sudah memasukkan uang muka ke dasar PPN: E5 (`+ TERIMA_MUKA`), E7 (`UM_DITERIMA`), E10
  (`TERIMA_MUKA`). E8 satu-satunya yang tidak.
- Bukti angka (OPS-54): uang muka Januari 1,2 M; PPN keluaran kurang 132 jt Januari dan 33 jt Maret; utang PPN dan kas berubah sama
  besar (PPN disetor bulan berikut).
- Usulan: `L2.E8.IF_DASAR_PPN` = (dasar tagihan + uang muka diterima) × (1 − porsi internal).
- Berubah: 8 paket E8 (OPS-49 sampai OPS-74 yang memuat E8; neraca tetap seimbang). Kunci: OPS-54 23 pos.

## 3. Piutang kanal agen (E12)
- Rumus sekarang: piutang (lapis umum) = dasar piutang × (1 + porsi kena PPN × tarif) × DSO ÷ hari. Untuk E12 dasar piutang kanal
  kredit = nilai tagihan penuh (nilai transaksi), sedangkan dasar PPN keluaran kanal AGEN hanya komisi dan layanan.
- Mengapa dicurigai: PPN di piutang dihitung atas nilai transaksi penuh, padahal PPN yang dipungut hanya atas komisi. Piutang lebih saji
  sebesar (nilai transaksi − komisi) × 11% × DSO ÷ hari.
- Bukti angka (OPS-67, kanal korporat berkredit): tagihan kredit Januari 1.663 jt, komisi 80 jt. Bila PPN piutang memakai dasar PPN: kas
  naik 163 / 166 / 177 jt (piutang turun), laba bergeser 1,3 jt / 19 rb / 87 rb (efek turunan), neraca tetap seimbang.
- Usulan (pilih): (a) sempit, hanya E12: ekspor baru "PPN dalam tagihan" per kanal dari E12 dan dipakai piutang lapis umum; (b) lapis umum:
  PPN di piutang = dasar PPN × porsi × tarif untuk semua engine. Simulasi (b): 22 paket berubah, termasuk paket E5/E7/E10/E11 yang dasar
  PPN-nya memuat uang muka atau termin (contoh PRD-72 kas −1,14 M Januari). (b) mengubah arti piutang di engine lain, jadi disarankan (a).
- Kunci: (a) OPS-67 72 pos dari 423 (dan paket multi-engine berisi E12: OPS-68, OPS-70, OPS-73); (b) juga OPS-40 59 pos, OPS-46 58,
  OPS-69 78, OPS-73 75, PRD-72 68.

## 4. Uang muka E5: saldo pembuka dan waktu pengakuan tiket (OPS-55; kartu menyebut OPS-56)
- Rumus sekarang: uang muka diterima = porsi di muka × pendapatan kotor bulan itu; diakui = garis lurus selama masa uang muka mulai bulan
  diterima (kohort dalam horizon). Saldo uang muka pembuka tidak ikut garis lurus.
- Mengapa dicurigai: (a) saldo pembuka tidak pernah turun, jadi liabilitas kontrak tetap dan pelanggan "ditagih lagi" atas jasa yang
  sudah dibayar (piutang/kas lebih saji); (b) label OPS-55 "bulan dari pembelian sampai kunjungan" berarti tiket diakui sekaligus di
  bulan kunjungan, bukan dibagi rata sejak dibeli.
- Bukti angka: OPS-55 saldo pembuka 700 jt (online 450, agen 250) tetap ada sampai Maret; Januari online diterima 1.078 jt, diakui 539 jt
  (separuh, masa 2 bulan) padahal kunjungan dua bulan kemudian. OPS-56 saldo pembuka sewa di muka 1,9 M dan insentif 2,5 M tidak turun.
  Paket E5 lain dengan saldo pembuka: OPS-40 12 jt, OPS-48 180 jt, OPS-49 40 jt, OPS-51 3,75 M, OPS-58 400 jt, OPS-62 1,3 M, OPS-69 900 jt,
  OPS-75 800 jt, OPS-76 5,4 M, PRD-72 2,6 M.
- Usulan: (a) isian baru "sisa masa saldo pembuka" dan pengakuan saldo pembuka atas sisa masa itu; (b) untuk tiket, mode pengakuan
  "sekaligus di bulan ke-n" di samping garis lurus (butuh rujukan bulan ke-n, mis. isian porsi per bulan sesudah diterima).
- Berubah: 14 paket E5 bersaldo atau bertransaksi uang muka; kunci OPS-40, OPS-69, PRD-72 (belum disimulasikan; butuh isian baru).

## 5. Saldo pembuka aset pengembangan tidak diamortisasi (E8, OPS-54)
- Rumus sekarang: amortisasi = garis lurus atas kapitalisasi bulan berjalan saja (kohort dalam horizon).
- Bukti angka (OPS-54): saldo pembuka 180 jt, masa 36 bulan: beban amortisasi kurang ±5 jt per bulan (amortisasi model 0,8 / 1,8 /
  2,6 jt hanya dari kapitalisasi baru). OPS-50 150 jt, OPS-52 60 jt, OPS-53 60 jt, OPS-63 400 jt.
- Usulan: isian sisa masa saldo pembuka; amortisasi saldo pembuka = saldo pembuka ÷ sisa masa sampai habis. Kunci: OPS-54.

## 6. Dasar PPN keluaran E12 tidak dikurangi promo (OPS-67)
- Rumus sekarang: dasar PPN = komisi neto + layanan (kanal AGEN) + nilai tagihan (kanal PRINSIPAL); pengurang promo pendapatan tidak
  dikurangkan.
- Mengapa dicurigai: bila promo memotong harga di faktur, dasar PPN adalah harga setelah potongan. Bila promo dibiayai sebagai biaya
  pemasaran (faktur tetap penuh), rumus sekarang benar. Ini keputusan fakta per klien.
- Bukti angka (OPS-67): pengurang promo Januari 215 jt; PPN keluaran turun 23,6 / 22,9 / 51,4 jt bila dikurangkan.
- Usulan: kurangi `PENGURANG_PROMO` dari dasar PPN (opsional per kanal lewat isian penanda). Berubah: OPS-67, OPS-68, OPS-70, OPS-73;
  kunci OPS-67 31 pos, OPS-73 35 pos.

## 7. Harga rata-rata blok kanal agen tanpa stok (E12, OPS-67) — tertutup
`L2.E12.HARGA_RATA` kini `JIKA(stok awal + beli, …, nol)` (penjaga pembagi paket 1). Isian stok pembuka pengganjal tidak lagi perlu.

## 8. Bahan dapur INTERNAL tanpa produk asal (OPS-33)
- Rumus sekarang: harga beli bahan INTERNAL = harga transfer = biaya per unit gudang produk asalnya; produk asal kosong → harga nol.
- Mengapa dicurigai: kesalahan isian (bahan ditandai internal tetapi peta kosong) membuat biaya bahan nol diam-diam; hanya terlihat di cek
  kuantitas keluar-masuk.
- Pilihan: (a) bahan tanpa produk asal dianggap beli luar pada harga isian engine (butuh atribut turunan di saringan pengisi, belum didukung
  pembangkit workbook); (b) tetap nol, ditambah cek rupiah. Di data rekaan peta lengkap, jadi tidak ada angka yang berubah.

## G. Usulan rancangan: sisi pembeli penjualan antar-engine
Masalah: lapis umum mengeliminasi penjualan internal dari pendapatan, beban pokok, utang bahan, dan PPN masukan
(`L1.15.HPP = IF_HPP − PDPT_INTERNAL`, `UTANG_BAHAN` dan `PPN_MASUKAN` memakai `IF_BELI − PDPT_INTERNAL`), dengan anggapan engine pembeli
sudah mencatat pembelian internal sebesar itu. Di registry tidak ada yang menautkan: harga dan kuantitas beli diisi tangan per paket.
Bila tidak sama, laba kotor gabungan bergeser dan utang bahan bisa negatif (PRD-04 celah 3; 12 paket rekaan memakai porsi internal:
OPS-63, OPS-68, OPS-69, OPS-70, OPS-73, OPS-74, OPS-76, PRD-04, PRD-15, PRD-20, PRD-47, PRD-72; OPS-33 sudah ditautkan lewat peta).

| Pilihan | Cara | Akibat |
|---|---|---|
| A. Tautan di lapis khusus tiap paket (pola OPS-33) | baris L3: peta anggota penjual → anggota pembeli, kuantitas beli = kiriman penjual, harga beli = harga jual internal | tanpa perubahan mesin, validator, lapis umum; dikerjakan per paket (12 paket); data rekaan dan workbook paket itu berubah; kunci OPS-69, OPS-73, PRD-72 perlu ditinjau |
| B. Antarmuka umum di lapis umum | engine penjual mengekspor penjualan internal per tujuan; engine pembeli membaca lewat L2.IF | aturan validator "engine tidak boleh merujuk antarmuka" harus diubah; menyentuh semua engine; paling rapi untuk jangka panjang tetapi paling mahal |
| C. Tetap diisi tangan, ditambah cek | cek lapis umum: pembelian internal engine pembeli = penjualan internal engine penjual (rupiah dan kuantitas) | tidak ada angka berubah; kesalahan isian menjadi terlihat, bukan diperbaiki |

Saran: C segera (murah, netral), lalu A per paket saat paket itu mendapat kunci tangan. B hanya bila pemilik ingin model multi-engine
generik untuk klien.
