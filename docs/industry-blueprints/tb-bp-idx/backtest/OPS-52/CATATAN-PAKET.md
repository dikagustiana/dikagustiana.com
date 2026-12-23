# CATATAN PAKET OPS-52 (engine E8) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Penyedia tenaga alih daya. Lini penempatan: satpam, petugas kebersihan, pengemudi, tenaga administrasi, tenaga produksi dan gudang, promotor penjualan. Klien: manufaktur, perkantoran, ritel, jasa keuangan. Satuan jual = orang-bulan ditempatkan (± 485–510 per bulan). Tenaga tetap di daftar gaji 484 / 484 / 492 orang; tenaga pengganti dan harian ± 40 orang setara, dibayar per jam. Upah minimum naik 6% di Januari. Eskalasi tarif 6%: manufaktur dan jasa keuangan Januari, perkantoran Februari, ritel Maret, sehingga jeda eskalasi menggerus margin. Februari klien ritel menunda promosi (posisi promotor 40 → 22); promotor tetap digaji sehingga tenaga tetap menganggur. Maret ada kontrak satpam baru di perkantoran (+10 posisi) dan THR Lebaran dibayar (Rp2,33 M untuk tenaga langsung).
Pendapatan Rp4,07 M (Jan), 3,99 M (Feb), 4,25 M (Mar). Laba kotor 516 / 430 / 566 jt. Laba bersih 140 / 63 / 166 jt. Kas dijaga di minimum 1 M; rekening koran 116 jt / 253 jt / 2,39 M (Maret karena THR; plafon dinaikkan ke 3,5 M). Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops52/tulis_masukan.py`. Lapis umum disalin dari OPS-54. Yang ditulis ulang: SDM langsung (HC per bulan, gaji 4,3 jt + tunjangan 0,4 jt, tanpa bonus); tarif harian 30 rb per jam; promosi; imbalan kerja; pesangon; plafon rekening koran. Nama register aset dan sewa laboratorium diganti dengan nama usaha alih daya, dan besaran peralatan serta pinjaman disesuaikan. Baris berkanal (DSO, CKPN, PPN, komisi) ditulis baru. Saldo laba pembuka adalah penyeimbang (Rp977,15 jt); `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip). Skrip juga memeriksa bahwa tidak ada sel engine yang diisi langsung padahal diisi lapis khusus lewat `masuk_ke`.

## Input lapis khusus
- Dihidupkan: semua 17 baris ASUMSI L3.OPS52, yaitu posisi kontrak, orang-hari kosong, biaya per orang, markup, eskalasi, potongan SLA, jam per shift, shift per bulan, porsi pengganti, jam peralatan, kandidat, biaya per kandidat, tenaga keluar, penambahan, set seragam, lembur dibayar, dan lembur tertagih.
- Sengaja kosong:
  - lembur dibayar dan tertagih untuk tenaga pengganti: pengganti dibayar per jam aktual, dan lembur pengganti hanya akan menjadi jam menganggur (celah 3);
  - jam peralatan untuk lini yang tidak memakai alat pos atau kendaraan;
  - orang-hari kosong untuk sebagian kecil lini × klien.
- Tidak dihidupkan: 2 baris AKTUAL (orang-bulan digaji per klien, utang THR menurut daftar akrual). Semua bulan BP, sehingga `CEK_ORANG_BULAN` dan `CEK_THR` berstatus "TIDAK dinilai" dan tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3):
  - tenaga: porsi peran (tetap 1, pengganti 0), jam shift, hari absen;
  - alat: unit, jam operasi, dan henti alat;
  - satpam cadangan tak tertagih (`VOL_TAK_TAGIH`);
  - penagihan dan kontrak: hari belum tagih, uang muka program promosi ritel (Maret), beban tender;
  - bahan: selisih pakai, harga, dan hari stok seragam;
  - kapitalisasi sistem absensi dan penggajian;
  - pool dan tarif pool mengikuti kegiatan (pemeliharaan alat dan utilitas per jam alat, kendaraan per jam orang).

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-18). Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Galat: tidak ada, juga tidak di pos memo.
- Semua CEK engine dan lapis umum yang dinilai bernilai nol: `CEK_JAM`, `CEK_KAP_ALAT`, `CEK_HC_PERAN`, `CEK_MUTASI_BAHAN`, `L1.9.CEK_HC`, dan `CEK_LEMBUR` lapis khusus.
- Pengecualian: `L3.OPS52.CEK_FEE` dinilai tetapi tidak nol (−0,06 s.d. −0,28). Baris ini adalah pembanding, bukan cek nol (celah 5). Di workbook ia ditaruh di Unit Economics, tidak di sheet Cek.
- Kapasitas menganggur:
  - Februari: utilisasi tenaga tetap 0,964, terserap 0,954, beban tenaga menganggur Rp148,5 jt (4.416 jam).
  - Januari dan Maret: terserap 0,982 dan 0,980, beban tenaga menganggur 58 jt dan 67 jt, hampir seluruhnya jam lembur dibayar (celah 3).
  - Faktor serap pool selalu 1 dan `IDLE` pool selalu 0 (celah 2).

## Bukti workbook (`model/`)
- `uji_ops52.sh`:
  - LibreOffice 0 galat (3946 rumus);
  - Excel lawan mesin 3483 dari 3483 sel cocok;
  - cek neraca di sheet Neraca 0 tiap bulan; semua baris HITUNGAN di sheet Cek 0 tiap bulan; jumlah cek 0.
- `uji_ubah_ops52.py`: 6 kasus, semua cocok penuh (3483/3483). Kasus 1–5 didominasi input lapis khusus (posisi, tarif dan eskalasi, jam dan pengganti, rekrutmen dan seragam, lembur dan alat). Kasus 6 menguji engine dan lapis umum.
- Regresi `uji_ops54.sh` di akhir: 2391/2391 lawan mesin, 111/111 lawan kunci.
- Berkas bersama: tidak ada yang diubah. `susunan_e8.py` dipakai apa adanya. `INDEKS_KUMULATIF` (untuk `IDX_TARIF`) tidak didukung `bangun_excel.py`, sehingga ditulis ulang di `susunan_ops52.py` sebagai `AWAL(IDX) × (1 + eskalasi)`, mengikuti pola PRD-57.

## Celah registry yang ditemui (tidak diubah)
1. **Baru.** Pembagi tanpa penjaga di jalur `masuk_ke`.
   - `FILL_RATE` membagi dengan `POS_KONTRAK[p,c] × HARI_KAL`, lalu mengalir ke `ORANG_BULAN` dan `PERMINTAAN`. Satu lini × klien tanpa posisi membuat laporan galat. Bukti: dengan 17 kombinasi saja, terjadi 21 galat dan `CEK_NERACA` GALAT ketiga bulan. Skenario ini terpaksa mengisi ke-24 kombinasi; 7 kombinasi kecil yang kurang lazim (mis. promotor di klien perkantoran) diisi hanya karena celah ini.
   - `BIAYA_REKRUT_ORANG` membagi dengan `DITERIMA_ORANG`, lalu mengalir ke `BIAYA_LAIN`. Bukti: pengemudi tanpa keluar dan tanpa penambahan → `CEK_NERACA` GALAT ketiga bulan.
2. **Baru.** `HC_PENGGANTI` menghitung tenaga harian persis dari jam yang dibutuhkan. Akibatnya `UTIL_TOTAL[pengganti]` selalu 1, `UTIL_PENENTU` ≥ 1, `FAKTOR_SERAP` selalu 1, dan kapasitas menganggur pool tidak pernah muncul; menganggur hanya tampak sebagai beban tenaga menganggur. `HC_PENGGANTI` juga tidak mengurangi tenaga pengganti bulanan (`PORSI_PERAN[pengganti]` > 0 menggandakan kapasitas).
3. **Baru.** Lembur:
   - `JAM_LEMBUR` hanya menambah kapasitas. Jam dibutuhkan tidak memuat permintaan lembur, dan lembur tertagih tidak menghasilkan pendapatan: `JAM_LEMBUR_TERTAGIH` hanya mengisi memo.
   - `L1.9.CEK_HC` tidak menghitung lembur. Kalau headcount dipasang agar `CEK_HC` = 0, jam lembur dibayar pasti menjadi jam menganggur.
4. **Baru (mirip celah E1 yang dikenal).** Kapasitas tenaga tetap memakai `JAM_SHIFT[r]` × (`HARI_KERJA` lapis umum − absen), sedangkan jam dibutuhkan memakai `JAM_PER_SHIFT[p]` × `SHIFT_PER_BULAN[p]`. Akibatnya:
   - shift per lini (mis. satpam 12 jam, pengemudi 9 jam) tidak masuk kapasitas;
   - shift per bulan harus diselaraskan tangan dengan hari kerja.
5. **Baru.** `CEK_FEE` membandingkan markup kontrak per lini × klien (atas biaya per orang kontrak) dengan `MARKUP_TENAGA` per lini (atas upah terserap). Basis dan dimensinya berbeda, sehingga tidak pernah nol, padahal bertipe CEK dan dinilai di bulan BP.
6. Dikenal:
   - cek pembanding aktual tidak dijaga status bulan (`CEK_ORANG_BULAN`, `CEK_THR`);
   - `UTANG_GAJI_BPJS` belum mencakup utang BPJS (sudah ditandai BELUM di registry);
   - Excel menulis 0 saat mesin galat bagi nol (tidak terjadi di skenario ini).

## Yang belum selesai
- Kunci hitung tangan OPS-52: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-52 belum ada.
- Workbook hanya menampilkan baris yang terisi.
- Pendapatan lembur tertagih tidak dimodelkan (celah 3). Skenario tidak mengakalinya dengan angka; lembur tertagih tetap diisi dan hanya tampil sebagai memo.
