# CATATAN PAKET OPS-76 (dua engine: E5 + E10), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan. Engine E10 belum pernah diuji dengan kunci hitung tangan** (susunan_e10.py dari OPS-69 dipakai apa adanya).
Buktinya hanya: workbook `model/o76x.xlsx` sama dengan mesin sel demi sel (3315 dari 3315), hitung ulang LibreOffice 0 galat (3873 rumus), cek neraca 0
dan jumlah cek 0 tiap bulan, uji ubah 6 dari 7 kasus cocok penuh, kasus 7: 3314 dari 3315, residu titik mengambang (lihat bawah) (`model/uji_ops76.sh`, `model/uji_ubah_ops76.py`).
Data: `skenario_ops76/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Operator telekomunikasi terpadu, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Grosir dan menara (E5):** 400 jalur sewa dan hak guna (9 jt/unit-bulan, minimum kontrak 280 unit, hak guna dibayar di muka diakui 36 bulan) dan
  600–610 situs × 3 slot menara (1,75–1,76 penyewa/situs, 11 jt/slot-bulan, potongan penyewa jangkar 4%, sewa garis lurus +350 rb/slot, insentif
  penyewa 240 jt Februari, menara baru 1,5 M dan 2 M sebagai properti investasi). Hak frekuensi (aset takberwujud 24 M, garis lurus atas sisa masa
  izin 120 bulan, cicilan izin 2,4 M terutang Januari dibayar Maret, akresi 8%); pungutan regulator 1,75% pendapatan grosir. Suku cadang situs,
  listrik dan genset per unit, perawatan slot borongan.
- **Pelanggan (E10):** prabayar 180 rb (ARPU 38–39 rb, data di atas 10 GB 4 rb/GB, marjin distributor 8%, pulsa kedaluwarsa 2%), pascabayar 25 rb
  (145 rb, ponsel bundel 30% pelanggan baru), fixed broadband 30 rb (330 rb, modem 80% dipasang/20% dijual, 25% prabayar, kredit SLA Februari
  146,6 jt), 14 mitra interkoneksi (biaya port 15 jt, menit masuk berjenjang). Pool jaringan dengan tarif per jam server dan per pelanggan.
- Pendapatan 35,65 / 35,34 / 36,76 M; laba bersih 6,46 / 6,28 / 6,64 M; kas 25,1 / 29,2 / 19,2 M (Maret dividen 8 M dan PPh 29); tanpa rekening koran.
- **Kapasitas menganggur:** grosir Februari (okupansi 0,591 < normal 0,61; 58,3 jt), pelanggan Maret (akses tetap ditambah 25%, utilisasi 0,695 < 0,72; 188,9 jt).

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** 30% jalur sewa ditagih kanal grosir (`L2.E5.PORSI_INTERNAL`) dipakai jaringan ritel sebagai backhaul; E10 mencatat
   `VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT` = 891 / 756 / 931,5 jt = `L2.IF.PDPT_INTERNAL` (Februari minimum tagih 280); dieliminasi sekali (susunan_multi).
2. **Biaya bersama lapis umum** 35% grosir, 65% pelanggan: diserap 2.106 / 2.200 / 2.219 jt dan 3.912 / 4.086 / 4.120 jt; `CEK_SDM_BERSAMA`, `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama:** keenam kanal terdaftar di lapis umum dan kedua engine; piutang, CKPN, PPN per kanal membaca L2.IF; `CEK_KEPEMILIKAN_KANAL` = 0.
4. **Pita, situs, listrik:** `LEBAR_PITA`, `SITUS_DISEWA`, `KWH_SITUS` × porsi per paket → `L2.E10.PAKAI_BIAYA` (1.125 / 3.200 / 2.178–2.386 jt);
   `F_BEBAN_LISTRIK`, `F_BEBAN_PERAWATAN`, `F_PENYUSUTAN`, `F_PUNGUTAN`, `F_ASET_KONTRAK` menjumlah kedua engine.
Uji ubah kasus 1–2 mengubah aliran ini (porsi internal 45% dengan biaya pasokan yang tidak sama; porsi bersama 50/45 tidak utuh, situs, pita).

## Input lapis khusus
- Hidup: 103 dari 104 ASUMSI L3; cek `kerja_ops69/cek_masuk.py backtest/OPS-76`: 103 baris `masuk_ke` sampai ke sel engine, semua bukan nol.
- Tidak diisi: `SISA_BULAN_E5` (untuk hak frekuensi tertimpa `SISA_MASA_HAK` yang lebih khusus; pungutan regulator tidak diamortisasi).
  8 baris AKTUAL tidak diisi (bulan BP); 8 CEK pembanding L3 tidak ditampilkan. `BASIS_UPAH_E5` diisi lewat isian dan atribut anggota (sama).
- Engine diisi langsung (tanpa pengisi L3): E5 porsi internal, tarif pool; E10 menit keluar paket ritel, SLA, garansi, kontrak merugi, komisi
  perpanjangan, tiket, jam operasi, umur perangkat lunak, tarif pool, pasokan.
- Tidak hidup: layanan tambahan, judul konten, fase teknologi (anggota "tidak dipakai" dari registry); lisensi, pemeliharaan, kompensasi E10.

## Galat memo
Tidak ada galat mesin (hanya 2 peringatan BERIKUT bulan terakhir). `SUSUT_JARINGAN`/`SUSUT_PCT` E10 tampil tetapi tidak bermakna (celah 3 OPS-69).

## Celah BARU (dengan bukti)
1. **Pembangkit, blok E5 KONSESI + SEWA bersama** (pertama kali dipakai bersama): `E5_REKON_HAK` membandingkan hak saja, `E5_REKON_PROPERTI` dan
   `E5_REKON_CAPEX_PROPERTI` properti saja, dengan ekspor `IF_ASET_TETAP_LAIN`/`IF_CAPEX_LAIN` yang memuat keduanya. Build pertama: jumlah cek
   70,6 / 71,0 / 73,2 M (42,0 M = properti, 26,2 M = hak, 2,4 M = kewajiban hak Januari). Diganti satu cek gabungan; kini terpusat di
   `susunan_e5.konsesi_sewa` lewat `MM.spek(E5M, 'KONSESI', 'SEWA')` (tambalan lokal `susunan_ops76.py` dibuang, workbook sel demi sel sama).
2. **Registry L3, `PDPT_NETO_TOTAL`, `HPP_TOTAL`, `LABA_KOTOR` dan `F_PDPT_KAPASITAS` tanpa eliminasi internal:** `PDPT_NETO_TOTAL` 36.541,6 jt
   lawan pendapatan laporan 35.650,6 jt Januari (selisih 891 jt = penjualan internal); `HPP_TOTAL` 22.043,5 lawan 21.152,5 jt. Memo.
3. **Registry L3, `F_PIUTANG_PASCA` = `JUMLAH_c(L1.14.PIUTANG[c])`** menjumlah semua kanal (grosir, menara, interkoneksi) padahal berlabel
   pascabayar dan tumpang tindih dengan `F_PIUTANG_IC`: 33.709 jt lawan piutang pascabayar 4.566 jt Januari. Memo.
Catatan tanpa nomor celah: `F_UTANG_IC` = seluruh `L1.14.UTANG_LAIN` (15,6 M) sudah diakui di kolom catatan registry; `F_PIUTANG_DISTRIBUTOR`
hanya memo (piutang kanal prabayar di neraca 0).
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; `VOL_DISTRIBUSI` dua arti (OPS-69 celah 3). `LINGKUP-L3-SISA.md` tidak memuat OPS-76.

## Uji ubah kasus 7: residu titik mengambang
Skenario volume +10%, harga +5%, bahan +5%, operator langsung 200, DSO menara 60, kurs 17.000: 3314 dari 3315. Satu sel tidak cocok:
`L1.9.CEK_SDM_BERSAMA` Maret (cek registry tanpa pembulatan), Excel −1,6e-6 lawan mesin 0. Suku-sukunya sekitar 7e9, jadi ini sisa pembulatan
Excel, bukan beda model. Versi bulatnya di HITUNGAN = 0. Toleransi `banding.py` tidak diubah (sama dengan temuan OPS-75). Perlu keputusan pemilik.

## Berkas
Skenario `skenario_ops76/tulis_masukan.py`; susunan `model/susunan_ops76.py`; uji `model/uji_ops76.sh`, `model/uji_ubah_ops76.py`.
Berkas bersama: tidak ada yang diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops40.sh` 2187/2187 + kunci 114/114, `uji_ops69.sh` 2535/2535 (cek 0).

## Belum selesai
- Kunci hitung tangan untuk E10 dan OPS-76; KEBIJAKAN.md bagian B–E.
- Perbaikan celah 2–3 registry (keputusan pemilik). Celah 1 sudah dipindah ke susunan_e5/susunan_multi.
- Residu titik mengambang kasus 7 (keputusan toleransi pemilik).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
