# CATATAN PAKET OPS-79 (dua engine: E5 + E6), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o79x.xlsx` sama dengan mesin sel demi sel (2871 dari 2871), hitung ulang
LibreOffice 0 galat (3481 rumus), cek neraca 0 dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_ops79.sh`,
`model/uji_ubah_ops79.py`). Data: `skenario_ops79/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Operator angkutan penyeberangan penumpang dan kendaraan, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Penjualan kapasitas (E5, kapasitas-km):** tempat penumpang (1.500 tempat x 200 km/hari; 1.750 di Maret, 250 tutup karena docking) dan ruang
  kendaraan (200 ruang x 180 km/hari). Kanal: penumpang berjadwal, barang kendaraan dan pos, layanan publik bersubsidi (lintas perintis).
  Tiket di muka, refund, pungutan jasa penumpang, pendapatan nontarif (tambahan, biaya refund, tiket kedaluwarsa), makanan penumpang, komisi agen
  dan biaya pembayaran per kanal (lapis khusus → beban penjualan khusus engine). Blok konsesi E5: kompensasi PSO (unit layanan x tarif, piutang
  subsidi), provisi kondisi pengembalian kapal roro sewa, kompensasi penumpang (denda pelayanan).
- **Operasi armada (E6):** 6 kapal penumpang (+1 dibeli Februari, 21 M, sebagian kredit investasi 14 M) dan 4 kapal roro (3 milik, 1 sewa sejak Juli
  2026 di lapis umum). Bahan bakar berharga USD x kurs bulanan; docking kapal penumpang Maret 2,4 M. Tanpa pendapatan.
- Februari sepi (cuaca, bulan pendek). Pendapatan 17,69 / 12,96 / 19,10 M; laba bersih 1,25 / −1,85 / 1,58 M; kas 13,97 / 9,46 / 6,00 M
  (Maret rekening koran 3,93 M karena dividen 3 M dan THR).
- **Kapasitas menganggur Februari di dua engine:** okupansi 0,545 < normal 0,60 (beban menganggur 50 jt); utilisasi armada 0,872 < 0,90 (37 jt).

## Aliran antar-engine (semua hidup)
1. **Biaya bersama lapis umum** (SDM langsung, tidak langsung, staf, penyusutan tujuan pabrik termasuk aset hak guna kapal sewa) dibagi 30% penjualan,
   70% armada: upah langsung 0,90 / 0,93 / 0,93 M dan 2,09 / 2,16 / 2,18 M; `CEK_PORSI_BERSAMA` dan `L1.9.CEK_SDM_BERSAMA` = 0. Satu kumpulan SDM
   langsung untuk awak dan petugas terminal (`L1.9.CEK_HC` = 0).
2. **Jadwal lawan kapasitas:** perjalanan E6 (640 / 536 / 660) x kapasitas per perjalanan x jarak dibatasi kapasitas-km E5 (`CEK_JADWAL_KAPASITAS`);
   permintaan kapasitas-km E5 disusun dari jadwal E6 (perjalanan x muatan x jarak). PSO: unit layanan = perjalanan kanal layanan publik kedua kelas.
3. **Kanal bersama** di lapis umum (piutang, CKPN, PPN) membaca `L2.IF` kedua engine; pos memo lapis khusus menggabungkan pendapatan E5 dan beban
   pokok E5 + E6 per perjalanan E6. Tidak ada penjualan internal (`PDPT_INTERNAL` = 0).
Uji ubah kasus 1–2 mengubah aliran ini (porsi 40/60 dan 70/60 tidak utuh, jadwal dan muatan, kapasitas tempat Februari di bawah jadwal).

## Input lapis khusus
- Hidup: 74 dari 74 ASUMSI L3; 59 dari 59 baris `masuk_ke` sampai ke sel engine dengan nilai bukan nol (`/home/claude/kerja_ops79/cek_masuk.py`).
- Tidak diisi: 10 AKTUAL (bulan BP); CEK pembanding aktual tidak ditampilkan. `CEK_E6_TANPA_PENDAPATAN` = 0 statis, tidak tampil. Tidak tampil
  juga: `POIN_BEREDAR_MODEL`, `F_LIAB_LOYALITAS` (celah 3), `F_KURS`/`KURS_LINDUNG` (nol: tanpa valas sewa, kas valas, derivatif), `KELOMPOK_INPUT_ARMADA` (teks).
- Engine diisi langsung (tanpa pengisi L3): jam orang dan jam alat, luas, energi terminal, pool dasar dan tarif pool mengikuti kegiatan (E5 listrik,
  air, alat; E6 bengkel, utilitas per unit-hari siap), porsi variabel pool, hari belum ditagih, uang jaminan; E6: selisih pakai, porsi energi,
  kasbon, kerusakan dan klaim, sisa umur unit.

## Galat memo
`L2.E6.MARGIN_PCT` bagi nol 6 sel (armada tanpa pendapatan; kelas "pembagi tanpa penjaga di pos memo"), sama dengan OPS-62.

## Celah BARU (registry, semua memo atau cek; bukti dari `keluaran/hasil.csv`)
1. **`CEK_JADWAL_KAPASITAS` menjumlah semua t dan v** dalam satu angka, padahal satuannya beda (tempat-km penumpang lawan ruang-km kendaraan).
   Bukti: varian tempat penumpang Februari 1.190 → kapasitas 6.664.000 < jadwal kapal penumpang 268 x 250 x 100 = 6.700.000, tetapi cek = 0
   karena sisa ruang kendaraan 972.000 − 804.000 menutupinya.
2. **Amortisasi docking terhitung dua kali di rincian per perjalanan:** `F_PENYUSUTAN` memuat `DOCKING_AMORT` dan `PERAWATAN_PER_PERJALANAN`
   menambah `F_PENYUSUTAN_PERAWATAN` (= `DOCKING_AMORT`). Januari 326,7 jt / 640 perjalanan = 510 rb per perjalanan masuk ke dua komponen.
3. **`POIN_BEREDAR_MODEL` berangkat dari `POIN_AWAL` bertipe AKTUAL**, bukan `AWAL(POIN_BEREDAR_MODEL)`: di bulan BP tidak bergulir.
   Januari 650.000, Februari 310.000 (bukan 960.000). Akibatnya `F_LIAB_LOYALITAS` hanya arus bulan itu.
4. **`TIKET_DIMUKA_NETO` memakai `PDPT_KOTOR` (sebelum potongan kelas).** Januari berjadwal 0,55 x 0,97 x 8,99 M = 4,796 M; atas tarif setelah
   potongan 4% = 4,604 M (selisih 192 jt). Perlu keputusan pemilik: dasar kotor atau neto.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; satu `PORSI_BERSAMA` juga membagi penyusutan aset pabrik (terminal dan dermaga ikut ke `F_PENYUSUTAN` armada; OPS-62 catatan 3);
kompensasi penumpang di laba rugi lain (catatan registry); provisi memakai akun pemeliharaan besar; saldo pendapatan diterima di muka sebelum
horizon tidak diamortisasi (MESIN §4, saldo pembuka diisi nol). `LINGKUP-L3-SISA.md` tidak memuat OPS-79.

## Berkas
Skenario `skenario_ops79/tulis_masukan.py`; susunan `model/susunan_ops79.py` (saldo pembuka aset hak guna dan liabilitas sewa disisipkan di SALDO AWAL;
label pos blok konsesi disesuaikan); uji `model/uji_ops79.sh`, `model/uji_ubah_ops79.py`. Berkas bersama tidak diubah.

## Belum selesai
- Kunci hitung tangan; KEBIJAKAN.md bagian B–E untuk E5, E6, OPS-79.
- Keputusan pemilik atas celah 1–4.
- Valas liabilitas sewa, kas valas, dan derivatif bahan bakar belum dihidupkan (belum ada paket yang mengujinya di workbook).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
