# CATATAN PAKET OPS-53 (engine E8) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Jasa manajemen fasilitas terpadu di tiga lokasi pelanggan (gedung perkantoran, pabrik, kawasan komersial). Ada lima lingkup kontrak bulanan bersatuan m² (kebersihan, keamanan, mekanikal elektrikal, taman, pest control) dan satu lingkup pekerjaan tambahan bersatuan order. Tenaganya 150 orang tim lokasi ditambah 7 orang harian, dalam empat peran. Peralatannya mesin poles, genset portabel, dan kendaraan lokasi. Bahannya bahan kimia kebersihan serta material dan suku cadang. Fumigasi serta perawatan lift dan chiller disubkontrakkan.
- Februari: separuh kawasan komersial direnovasi, sehingga luas dilayani di lokasi itu turun separuh.
- Maret: order tambahan melonjak, 10 order ditolak, dan lembur menutup kekurangan jam.
- Pendapatan Rp2,35 M (Jan), 1,91 M (Feb), 2,38 M (Mar). Laba kotor 601 / 166 / 579 jt. Laba bersih 216 / −150 / 165 jt.
- Kas akhir 3,27 / 2,19 / 1,09 M. Bonus dibayar Februari, THR dan dividen Maret. Rekening koran tidak terpakai.
- Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops53/tulis_masukan.py`.
- Lapis umum disalin dari OPS-54. Nama aset dan sewa diganti nama generik jasa fasilitas, dan SDM langsung ditulis ulang (150 orang, gaji 5 jt).
- Utang gaji, BPJS, THR, dan bonus langsung pembuka dua kali OPS-54. Baris berkanal (DSO, CKPN, PPN) ditulis baru untuk tiga lokasi.
- Saldo laba pembuka adalah penyeimbang (Rp2.581,5 jt). `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).
- Skrip menolak sel engine yang diisi langsung padahal diisi lapis khusus lewat `masuk_ke`.

## Input lapis khusus
- Dihidupkan: semua 16 baris ASUMSI L3.OPS53, yaitu luas dilayani, aset dilayani, jam operasi lokasi, order tambahan, biaya dasar per satuan, markup, produktivitas m², jam per order tambahan, jam pos kosong, potongan per jam, lembur, tugas per aset, material per satuan, subkon per satuan, jam alat per satuan, dan order tanpa tagihan.
- Sel yang sengaja kosong:
  - luas untuk pekerjaan tambahan dan order untuk lingkup kontrak;
  - produktivitas untuk pasangan lingkup × peran yang tidak relevan;
  - aset dan tugas untuk kebersihan, taman, dan pekerjaan tambahan;
  - pos kosong di luar tiga pasangan.
- Tidak dihidupkan: 4 baris AKTUAL (jam orang per lokasi, PPM selesai, order selesai, stok material). Semua bulan BP, sehingga CEK yang merujuknya "TIDAK dinilai" dan tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3):
  - tenaga: porsi peran, jam shift (keamanan 12 jam), absen, harian;
  - peralatan: unit, jam operasi, dan henti alat;
  - order dan jam: order tambahan ditolak di bulan Maret, ulang, QC, tunggu;
  - dinas: biaya dinas per order tambahan beserta porsi yang ditagih ulang;
  - penagihan: hari belum tagih, uang muka kontrak, beban tender;
  - biaya lain, harga beli, hari stok, dan selisih pakai bahan;
  - kapitalisasi SOP;
  - pool dan tarif pool.
- Kapasitas:
  - Februari: utilisasi penentu 0,819 < kapasitas normal 0,90, faktor serap 0,910, kapasitas menganggur Rp25,4 jt, tenaga menganggur Rp267,0 jt.
  - Maret: jam teknisi 0,964 dari jam tersedia, lembur menutup, dan `CEK_JAM` 0 tiap bulan.
  - Tarif pool mengikuti kegiatan diisi ketiganya: pemeliharaan alat dan utilitas per jam alat, kendaraan per jam orang.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-18). Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Galat hanya di pos memo `L3.OPS53.KEPATUHAN_PPM`, 27 sel (kebersihan, taman, dan pekerjaan tambahan × 3 lokasi × 3 bulan). Pembaginya, tugas terjadwal, bernilai nol. Ini celah yang sudah dikenal: pembagi tanpa penjaga di pos memo. Baris ini tidak tampil di workbook.
- Semua CEK yang dinilai bernilai nol. `L3.OPS53.CEK_MARGIN_LOKASI` tidak nol menurut rancangan registry (lihat celah 4). Mesin menandainya TIDAK dinilai karena laba kotor merujuk varians AKTUAL. Nilainya sama dengan tenaga menganggur + kapasitas menganggur + amortisasi − penagihan ulang dinas (Jan 94,1 jt; Feb 291,3 jt; Mar 99,8 jt).

## Bukti workbook (`model/`)
- `uji_ops53.sh`: LibreOffice 0 galat (3607 rumus). Excel lawan mesin 3252 dari 3252 sel cocok. Cek neraca 0 dan semua baris cek 0 tiap bulan; jumlah cek 0.
- `uji_ubah_ops53.py`: 6 kasus, semua cocok penuh (3252/3252). Lima kasus didominasi input lapis khusus (volume, tarif, jam, potongan KPI, material/alat/subkon). Kasus keenam mencampur lapis khusus (aset dan tugas PPM) dengan engine dan lapis umum.
- Regresi `uji_ops54.sh` di akhir: 2391/2391 lawan mesin, 111/111 lawan kunci.
- Berkas bersama: tidak ada yang diubah. `susunan_e8.py` dipakai apa adanya, karena paket ini tidak menghidupkan blok engine baru.

## Celah registry yang ditemui (tidak diubah)
1. **Baru. Pembagi tanpa penjaga di jalur `masuk_ke`:** `POTONGAN_KPI_PCT` dibagi (`PDPT_KOTOR − DISKON`) dan mengisi `POTONGAN_SLA_PCT` di **semua** sel lingkup × lokasi.
   - Akibatnya, satu pasangan lingkup × lokasi yang tidak dilayani membuat laporan galat.
   - Bukti: menghapus luas taman × lokasi pabrik saja membuat `LABA_BERSIH` dan `CEK_NERACA` GALAT ketiga bulan (270 sel galat).
   - Skenario ini karena itu melayani semua 18 pasangan.
2. **Baru. Hari kerja untuk pos 24 jam:** `JAM_UNIT_LOKASI` memakai `L1.1.HARI_KERJA` (hari kalender − libur).
   - Pos keamanan 24 jam × 7 hari tetap dijaga di hari libur, jadi jam keamanan dan pos lain yang buka setiap hari terlalu kecil.
   - Rumus `JAM_UNIT_LOKASI` tidak punya pilihan hari kalender.
3. **Baru. Dua satuan dalam satu dimensi:** `VOL_LAYANAN` menjumlah m² (kontrak) dan order (tambahan) di dimensi lingkup yang sama.
   - Pool lisensi berbasis `VOL_OUTPUT` membandingkan m² dengan order, sehingga pekerjaan tambahan hampir tidak menanggung pool itu.
   - `MATERIAL_PER_M2` memasukkan material pekerjaan tambahan ke pembilang, tetapi pembaginya hanya luas.
4. **Baru. CEK yang tidak nol menurut rancangan:** `CEK_MARGIN_LOKASI` bertipe CEK, tetapi catatannya sendiri menyatakan selisihnya wajar (tenaga dan kapasitas menganggur). Di workbook baris ini akan merah terus, maka tidak ditampilkan. Lebih cocok sebagai RUMUS rekonsiliasi.
5. **Baru.** Biaya per lokasi (`BIAYA_ORANG_LOKASI`, `BIAYA_LOKASI`, `PENY_LOKASI`, `JAM_RENCANA_LOKASI`) dibagi menurut volume ditagih. Order tanpa tagihan dan jam pos kosong tidak memengaruhi pembagian itu, dan jam pos kosong tidak mengurangi jam dibutuhkan.
6. **Baru (catatan).** Tarif = biaya dasar input × (1 + markup). Biaya dasar tidak terhubung ke biaya per unit model (`BIAYA_UNIT`), sehingga perubahan produktivitas atau upah tidak mengubah tarif.
7. **Dikenal:** pembagi tanpa penjaga di pos memo (`KEPATUHAN_PPM`); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## Yang belum selesai
- Kunci hitung tangan OPS-53: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-53 belum ada.
- Workbook hanya menampilkan baris yang terisi. Sel kosong (mis. produktivitas untuk pasangan yang tidak relevan) tidak punya baris di Excel, sehingga tidak bisa diubah langsung dari workbook.
