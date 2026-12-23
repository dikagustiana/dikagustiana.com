# CATATAN PAKET OPS-62 (dua engine: E5 + E6), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o62x.xlsx` sama dengan mesin sel demi sel (2757 dari 2757), hitung ulang
LibreOffice 0 galat (3352 rumus), cek neraca 0 dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_ops62.sh`,
`model/uji_ubah_ops62.py`). Data: `skenario_ops62/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Pengelola limbah terpadu, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Fasilitas olah (E5, kapasitas ton per hari):** 2 jalur penimbunan dan insinerasi (200 ton/jalur/hari, lahan urug berizin 1,5 juta m³) dan
  1 jalur sortir dan daur ulang (150 ton/hari). Kanal: jasa limbah umum (kontrak kota, minimum 6.500 ton/bulan), jasa limbah industri berbahaya
  (uang muka 20%, uang jaminan, surcharge), material pulihan dan energi. Retainer bulanan dan surcharge sebagai layanan tambahan.
- **Armada angkut (E6):** 18 truk angkut limbah umum dan 6 truk khusus limbah berbahaya (+2 di Februari, 1 truk umum dilepas di Maret). Tanpa pendapatan.
- Februari sepi (curah hujan, bulan pendek). Pendapatan 7,28 / 5,86 / 8,09 M; laba bersih 1,22 / 0,24 / 1,40 M; kas 5,99 / 3,77 / 3,00 M
  (Maret rekening koran 1,10 M karena dividen 2 M).
- **Kapasitas menganggur Februari di dua engine:** okupansi fasilitas 0,72 < normal 0,75 (beban menganggur 36,5 jt); utilisasi armada 0,76 < 0,80 (31,2 jt).
- Lahan urug: penyisihan penutupan 216 / 171 / 236 jt (volume sel terpakai / kapasitas izin × estimasi 45 M), akresi 8%/tahun, pekerjaan penutupan
  Maret 350 jt; saldo provisi 6,76 / 6,98 / 6,91 M. Sanksi lingkungan Februari 2 × 75 jt. Dana jaminan reklamasi (kas dibatasi lapis umum) 1,95–2,05 M.

## Aliran antar-engine (semua hidup)
1. **Volume:** trip armada = porsi angkut × ton ditagih fasilitas per kanal / muatan per trip (`L3.OPS62.TRIP_ANGKUT` → `L2.E6.VOL_LAYANAN`):
   truk umum 879 / 751 / 956 trip, truk khusus 194 / 142 / 220. Huruf `t` dari E5 di baris L3 berlingkup E6 terbaca benar (kanal sama nama).
2. **Biaya bersama lapis umum** (SDM langsung, tidak langsung, staf, penyusutan aset pabrik) dibagi 55% fasilitas, 45% armada: diserap
   838 / 868 / 903 jt dan 685 / 710 / 739 jt; `L1.9.CEK_SDM_BERSAMA` dan `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama** di lapis umum (piutang, CKPN, komisi) membaca `L2.IF` kedua engine. Tidak ada penjualan internal (`PDPT_INTERNAL` = 0).
Uji ubah kasus 1–2 mengubah aliran ini (porsi angkut, muatan, ton di atas minimum tagih, porsi bersama 60/40 dan 55/35 yang tidak utuh).

## Input lapis khusus
- Hidup: 67 dari 67 ASUMSI L3, semuanya diisi di lapis khusus; `/home/claude/kerja_ops62/cek_masuk.py` memastikan 63 baris `masuk_ke` sampai ke sel engine.
- Tidak diisi: 6 baris AKTUAL (bulan BP); 6 CEK pembanding L3 tidak dinilai dan tidak ditampilkan. `CEK_E6_TANPA_PENDAPATAN` = 0 statis (rantai
  pendapatan E6 kosong), jadi tidak tampil.
- Engine diisi langsung karena tanpa pengisi L3: minimum tagih, luas, energi proses, pool air dan tarif pool mengikuti kegiatan, porsi variabel pool,
  uang jaminan, beban jual khusus; E6: pekerja harian, selisih pakai BBM, kasbon, kerusakan dan klaim, docking, sisa umur unit, pelepasan unit, pool lain.

## Galat memo
`L2.E6.MARGIN_PCT` bagi nol 6 sel (armada tanpa pendapatan; kelas celah "pembagi tanpa penjaga di pos memo"). Unit Economics armada menampilkan
margin per layanan = −beban pokok, karena tanpa pendapatan.

## Celah BARU (dengan bukti)
1. **Registry, `L3.OPS62.HARI_PIUTANG` salah urutan operasi:** `(F_PIUTANG × HARI_KAL) / F_JASA + F_MATERIAL`. Januari = 1.080.000.041,6
   (= F_MATERIAL 1.080.000.000 + 41,6 hari). Seharusnya `/ (F_JASA + F_MATERIAL)`. Memo; tidak ditampilkan.
2. **Registry, `F_ASET_SEL` dan `F_AMORT_KAPASITAS` menjumlah semua aset tetap**, bukan hanya lahan dan sel: Januari F_ASET_SEL 59,21 M = nilai buku
   sel 29,5 M + insinerator 26,53 M + kendaraan 0,49 M + kantor 0,29 M + ADP 2,4 M. Memo; amortisasi kapasitas tidak ditampilkan.
3. **Catatan desain:** satu `PORSI_BERSAMA` per engine berlaku juga untuk penyusutan aset pabrik (`L2.E6.POOL_PENY = PENY_TUJUAN[u=PABRIK] × PORSI`),
   jadi armada memikul 45% penyusutan sel penimbunan dan insinerator, padahal basis porsi di catatan registry adalah jam orang dan luas.
4. **Pembangkit (bukan registry):** (a) `susunan_multi.engine` tidak membawa `JUDUL` blok pilihan (KeyError 'Konsesi Fasilitas'); ditambal lokal di
   `susunan_ops62.py`. (b) `susunan_umum.ringkas_cek` menjumlah kolom Total saja, sehingga baris cek HITUNGAN yang jadi "tetap" (isian konstan)
   tidak ikut `Jumlah cek`; terlihat pada build pertama (`Jumlah cek = D58+SUM(H32:H57)`, cek porsi hanya di kolom D). Dihindari dengan membuat
   porsi bersama isian bulanan.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; provisi penutupan memakai akun provisi pemeliharaan besar (catatan registry); material pulihan tanpa persediaan. `LINGKUP-L3-SISA.md`
tidak memuat OPS-62.

## Berkas
Skenario `skenario_ops62/tulis_masukan.py`; susunan `model/susunan_ops62.py` (dana jaminan reklamasi diberi baris neraca dan arus kas investasi
secara lokal, pola PRD-57; label pos blok konsesi disesuaikan); uji `model/uji_ops62.sh`, `model/uji_ubah_ops62.py`. Berkas bersama tidak diubah.

## Belum selesai
- Kunci hitung tangan; KEBIJAKAN.md bagian B–E untuk E5, E6, OPS-62.
- Perbaikan celah 1–3 (keputusan pemilik) dan celah pembangkit 4a–4b di berkas bersama.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
