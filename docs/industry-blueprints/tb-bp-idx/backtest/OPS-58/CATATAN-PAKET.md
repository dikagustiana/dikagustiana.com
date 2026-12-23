# CATATAN PAKET OPS-58 (engine E5): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Kontraktor jasa pengeboran dengan 4 rig darat dan 1 rig lepas pantai. Satuan jual: hari rig. Kanal adalah kode tagih: tarif operasi, tarif siaga, serta tarif pindah dan mobilisasi. Layanan tambahan:
- crew dan katering;
- sub-kontrak dan sewa alat yang diteruskan dengan mark-up;
- mobilisasi diamortisasi per hari rig.

Bahan: BBM, lumpur dan bahan kimia, mata bor impor (harga USD × kurs), suku cadang, dan jasa sub-kontrak. Crew bergaji bulanan (190 orang langsung) ditambah 20 roustabout harian.

Ringkasan per bulan (Jan / Feb / Mar):

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Hari rig tertagih | 139 | 83 | 151 |
| Pendapatan (Rp M) | 21,72 | 13,09 | 22,19 |
| Laba kotor (Rp M) | 7,68 | 1,19 | 7,34 |
| Laba bersih (Rp M) | 4,26 | −0,64 | 4,09 |
| Kas akhir (Rp M) | 8,00 | 16,32 | 8,00 |

Kas dijaga di minimum Rp8 M. Rekening koran Rp4,0 M di Januari, lunas di Februari, lalu ditarik Rp11,6 M di Maret karena THR, dividen Rp4 M, dan piutang naik. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan `masukan/` dibuat dengan `skenario_ops58/tulis_masukan.py`.
- Lapis umum disalin dari OPS-40 (baris tanpa kanal). Sewa diganti menjadi kamp lapangan. Ditulis ulang sesuai skala: SDM, beban umum, register aset (rig darat, rig lepas pantai, perawatan besar dikapitalisasi), pinjaman, pajak, dan dividen.
- `L1.1.KURS` diisi (16.000 / 16.150 / 16.300). Porsi valas pinjaman, sewa, dan kas kosong.
- Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras dengan `saldo_awal`. Skrip memeriksa ini, dan juga memeriksa bahwa tidak ada sel engine yang diisi langsung padahal sudah diisi lapis khusus.

## Input lapis khusus
- **Dihidupkan:** 30 dari 30 baris ASUMSI L3.OPS58. `BASIS_UPAH_CREW` (BULANAN) diisi lewat atribut anggota `t`. `HARGA_BAHAN_USD` hanya untuk mata bor; `HARGA_BAHAN_RP` untuk bahan lain, tidak keduanya.
- **Sel sengaja kosong:**
  - sengketa: hanya darat × operasi dan lepas pantai × siaga;
  - tarif sub-kontrak: hanya kode operasi;
  - mobilisasi diamortisasi: hanya operasi dan siaga;
  - porsi dan masa mobilisasi di muka: hanya kode pindah;
  - stok jasa sub-kontrak: 0 hari.
- **Tidak dihidupkan:** 6 baris AKTUAL. Semua bulan berstatus BP, jadi `CEK_HARI_RIG`, `CEK_PDPT_GL_TARIF`, `CEK_BBM_PEMASOK`, `CEK_CREW_HADIR`, `CEK_PENY_REGISTER`, dan `CEK_TAGIHAN_BELUM` "TIDAK dinilai" dan tidak ditampilkan.
- **Engine diisi langsung (tanpa pengisi L3):**
  - luas lokasi per rig (`LUAS_UNIT`, lihat celah 1);
  - jam orang per hari dan pekerja harian;
  - beban jual kanal operasi (jaminan penawaran);
  - pool listrik dan air dasar;
  - porsi variabel pool;
  - tarif pool mengikuti kegiatan: listrik dan perawatan per jam rig, air per hari rig.
- **Kapasitas:**
  - Februari: 1 rig darat sertifikasi ulang dan kontrak lepas pantai sepi. Utilisasi 74,1% di bawah normal 85%, faktor serap 0,872, kapasitas menganggur Rp597,0 jt.
  - Maret: rig darat penuh, 5 hari rig tidak dilayani (peringatan batas operasi).

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 2e-16).
- Tidak ada galat, termasuk di pos memo. Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai bernilai nol: engine, lapis umum, dan `L3.OPS58.CEK_KONTRAK_CUKUP`. Di workbook, `CEK_KONTRAK_CUKUP` ditaruh di BATAS OPERASI.
- `tb_rekon.csv`: beda hanya di `UTANG_PPH` (PPh 25 kumulatif) dan `UTANG_PPN`. Polanya sama dengan OPS-40 dan OPS-43.

## Bukti workbook (`model/`)
- `uji_ops58.sh`:
  - LibreOffice 0 galat (2511 rumus);
  - Excel lawan mesin: 2085 dari 2085 sel cocok;
  - tiap bulan: cek neraca 0 dan jumlah cek hitungan 0 (peringatan batas operasi Maret = 5 hari rig tidak dilayani).
- `uji_ubah_ops58.py`: 6 kasus, semua cocok penuh (2085/2085 tiap kasus).
  - Kasus 1–5 menyentuh input lapis khusus: kapasitas, permintaan dan tarif, layanan dan mobilisasi, bahan dan valas, crew dan overhead. Kasus 4 juga menyentuh kurs.
  - Kasus 6: engine dan skenario.
- `susunan_e5.py` dipakai apa adanya. `HARGA_BAHAN_USD` dan `L1.1.KURS` ditempatkan di `susunan_ops58.py` (pola E7), begitu pula `L1.11.NILAI_BUKU` (dirujuk `F_ASET_RIG`). `perluas` diimpor dari `susunan_ops40.py`. Tidak ada berkas bersama yang diubah.
- Regresi `uji_ops40.sh` di akhir: 2187/2187 lawan mesin, 114/114 lawan kunci.

## Celah registry yang ditemui (tidak diubah)
Yang sudah dikenal cukup dirujuk: pembagi tanpa penjaga di pos memo (di sini tidak memicu galat); pola beda `UTANG_PPN` dan `UTANG_PPH` di `tb_rekon` seperti OPS-40 dan OPS-43.

Baru:
1. **Pool berbasis LUAS tanpa pengisi luas.** `BIAYA_MOBILISASI` (→ `POOL_PEML_BANG_DASAR`) dan `CAMP_KEAMANAN` (→ `POOL_KEBERSIHAN_DASAR`) dialokasikan menurut LUAS, tetapi tidak ada baris L3 yang mengisi `LUAS_UNIT`.
   - Bukti: sebelum `LUAS_UNIT` diisi, mesin galat bagi nol di `ALOKASI` dan `OVH_VAR_T`, dan `CEK_NERACA` = GALAT ketiga bulan.
   - Diatasi dengan isian engine langsung (luas lokasi sumur atau geladak), tanpa menyembunyikan apa pun.
   - Luas juga dasar yang janggal untuk biaya mobilisasi.
2. **Pendapatan mobilisasi tidak benar-benar ditangguhkan.** Catatan `PORSI_MOBILISASI_MUKA` dan label `F_LIAB_MOBILISASI` menyebut pendapatan mobilisasi ditangguhkan dan diakui sepanjang kontrak. Kenyataannya:
   - Seluruh `PDPT_KOTOR` kode pindah sudah diakui sebagai pendapatan di bulan hari pindah.
   - `TERIMA_MUKA` hanya kas di muka yang mengurangi dasar piutang secara garis lurus.
   - Layanan "mobilisasi diamortisasi" (q) dapat menagih mobilisasi lagi per hari rig, sehingga ada risiko dihitung dua kali.
3. **`F_KLAIM_DITOLAK` tidak ikut skenario harga.** Pos ini memakai `TARIF_LAYANAN_KONTRAK` tanpa faktor `SKEN_HARGA`, sedangkan `PDPT_LAYANAN` memakai `TARIF_LAYANAN_BP`. Memo pengurang tidak konsisten bila skenario harga diisi.
4. **`KETERSEDIAAN_TEKNIS` mengabaikan rig dalam perawatan besar.** Rumusnya hanya `HARI_TUTUP/HARI_KAL`, tanpa `UNIT_TUTUP`. Akibatnya Februari rig darat tampil 100% padahal 1 dari 4 rig sedang sertifikasi ulang.
5. **`CEK_KONTRAK_CUKUP` mencampur saldo dan arus.** Saldo hari kontrak tersisa dibandingkan dengan permintaan satu bulan, dan dijumlah lintas kelas rig. Kekurangan kontrak rig darat bisa tertutup surplus lepas pantai.
6. **Tarif layanan tidak membedakan kelas rig.** `TARIF_LAYANAN_KONTRAK` berdimensi q,c (engine `TARIF_LAYANAN[q,c]`), padahal volume layanan berasal dari kedua kelas rig. Katering dan sub-kontrak bertarif sama untuk darat dan lepas pantai.
7. **Satuan `HARGA_BAHAN_USD` keliru.** Tertulis "Rp/satuan", padahal isinya USD per satuan yang dikali kurs.

Catatan lain: `POTONGAN_HENTI_PCT` dihitung untuk semua kode tagih, tetapi hanya sel tarif operasi yang mengalir ke `DISKON_PCT`.

## Yang belum selesai
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada (sama dengan paket E5 lain).
- Celah 1–7 di atas menunggu keputusan pemilik registry.
- Baris AKTUAL belum diuji karena tidak ada bulan berstatus aktual.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 30, satu-satunya butir OPS-58) dan BP-SKEMA §13. `kerja/RUTE-PRODUK.md` bagian 5 tidak memuat OPS-58 (E5 tidak punya rute produk), jadi tidak ada penanda `TIDAK_LEWAT`. Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir):** `L2.E5.LUAS_UNIT` (rig darat 12.000, lepas pantai 4.000 m², isian engine langsung; celah 1 di atas) dihapus dari `skenario_ops58/tulis_masukan.py`. Isian berkurang 2 baris (263 → 261), berkas masukan lain identik. Tanpa luas, `ALOKASI` kini dijaga: dua pool berbasis LUAS, pemeliharaan bangunan (`BIAYA_MOBILISASI`) dan kebersihan dan keamanan (`CAMP_KEAMANAN`), tidak punya driver dan dibebankan penuh ke `L2.E5.IDLE`.
- **Keputusan pemilik terbuka:** daftar menyebut akibat ini sebagai keputusan pemilik. Akibatnya "kapasitas menganggur" kini memuat biaya mobilisasi dan kamp, juga di bulan rig penuh (Jan, Mar). Ini bukan menganggur dalam arti ekonomi; yang tepat adalah basis alokasi lain (hari rig) untuk kedua pool, yang butuh perubahan registry (L3 `masuk_ke`/basis pool). Bila pemilik memilih tetap dialokasikan menurut luas, kembalikan satu baris `LUAS_UNIT` itu.

**Dibiarkan:** tidak ada. **Dikembalikan:** tidak ada. Sesudah pencabutan: `CEK_NERACA` 0 / 0 / −2e-16 (sama dengan sebelumnya), tidak ada galat, tetap satu peringatan `STOK_TARGET` BERIKUT. `CEK_ALOKASI` 0 (sisa 1e-18).

**Pengaruh ke angka** (pembanding: masukan lama `/tmp/o58_masukan_lama` dijalankan ke `/tmp/o58_lama`):

| Bulan | Laba bersih lama | Laba bersih baru | Total aset lama | Total aset baru | IDLE lama | IDLE baru |
|---|---|---|---|---|---|---|
| Jan | 4.264.330.017 | 4.264.330.017 | 548.812.007.324 | 548.812.007.324 | 0 | 732.920.000 |
| Feb | −635.893.069 | −635.893.069 | 545.553.818.502 | 545.553.818.502 | 597.040.266 | 1.150.156.416 |
| Mar | 4.091.585.788 | 4.091.585.788 | 552.493.209.515 | 552.493.209.515 | 0 | 789.396.707 |

- Laba kotor, laba bersih, total aset, kas, pajak: sama (beda ≤ 1e-17, pembulatan Decimal). Pool overhead E5 tidak masuk persediaan, jadi pemindahan dari HPP per tipe rig ke IDLE tidak mengubah jumlah beban pokok.
- Yang berubah (75 sel, semuanya di E5): `ALOKASI`, `DRIVER_T`, dan `LUAS_T` kedua pool menjadi 0; `OVH_T` dan `HPP_T` turun (rig darat −676,5 / −497,8 / −728,7 jt; lepas pantai −56,4 / −55,3 / −60,7 jt), dan `IDLE` naik sebesar itu; memo `BIAYA_TERSEDIA`, `BIAYA_TERJUAL`, `MARGIN_T`, `MARGIN_PCT` per hari rig ikut naik (margin darat Jan 16,1% → 22,8%, Feb −11,7% → −3,2%).
- Ringkasan "kapasitas menganggur Rp597,0 jt" di bagian Kapasitas kini Rp1.150,2 jt (597,0 jt menganggur sungguhan + 553,1 jt pool tanpa driver). Faktor serap 0,872 tidak berubah.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_ops58.sh`: 2.491 rumus, 0 galat. Excel lawan mesin **2.061 dari 2.061** sel cocok (dulu 2.085: 24 sel `LUAS_UNIT`, `LUAS_T`, dan `DRIVER_T` pool luas tidak lagi tampil karena kosong). Tiap bulan cek neraca 0 dan jumlah cek hitungan 0; peringatan batas operasi Maret tetap 5 hari rig.
- `python3 model/uji_ubah_ops58.py`: **6 dari 6 kasus** cocok penuh (2.061/2.061). Kasus 6 dulu mengubah `LUAS_UNIT` lepas pantai ke 6.000 m²; sel itu kini tidak ada di workbook (KeyError), jadi diganti `POOL_LISTRIK_DASAR` 120 jt (tetap input engine). Kasus 5 (mobilisasi Feb, kamp) kini menguji jalur pool tanpa driver ke IDLE, dan cocok.
- `susunan_ops58.py` tidak diubah. Entri format dan label `LUAS_UNIT` di sana kini tidak terpakai; dibiarkan supaya tetap berlaku bila pemilik mengembalikan isian luas.

**Bagian lama yang kini usang:** "Engine diisi langsung: luas lokasi per rig" dan celah 1 "Diatasi dengan isian engine langsung" (isian itu sudah dicabut; celah 1 tentang basis luas yang janggal untuk mobilisasi tetap terbuka). Angka kapasitas menganggur Februari dan jumlah sel bukti workbook (2.085) di bagian atas adalah angka sebelum pencabutan.

**Perlu registry (tidak diubah di sini):** basis alokasi `BIAYA_MOBILISASI` dan `CAMP_KEAMANAN` (mis. hari rig, bukan LUAS) atau pengisi `LUAS_UNIT` di L3.OPS58.
