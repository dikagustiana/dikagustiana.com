# CATATAN PENULIS KEBIJAKAN: PRD-26 (engine E2, percetakan offset)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; `mesin/hitung.py` tidak dijalankan. Berkas terlarang (`spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`) tidak dibuka.

## 0. Dasar dan pemeriksaan

- Registry L1, L2-E2, dan L2-IF paket ini **identik byte demi byte** dengan PRD-22 (kuncinya cocok 264/264 laporan, 659/660 rinci, 24/24 mutasi). Bagian A dan F–N disalin dari `PRD-22/KEBIJAKAN.md` (salinan di `tertutup/KEBIJAKAN-dasar-PRD22.md`) lalu disesuaikan; struktur isian L1/L2 kedua paket sama (beda hanya besaran, nama anggota, tidak ada kanal ekspor, tidak ada penanda rute).
- `tertutup/cek_hitung.py` menghitung bagian engine dan lapis khusus **menurut kalimat KEBIJAKAN** dari `masukan/` (termasuk biaya SDM dan penyusutan yang masuk pool), lalu dibandingkan dengan keluaran mesin lama di `/tmp/p26/hasil.csv` (diizinkan TAMBAHAN-KUNCI-G, Pelajaran gelombang 1): **549 sel × bulan cocok, 0 beda** (alur unit, jam, utilisasi, shift, faktor serap, beban menganggur, bahan, harga rata-rata, upah per produk, energi, overhead, WIP, beban pokok, saldo barang jadi, harga job, plate per pcs, jam mesin cetak, persen henti). Lapis umum (F–N) tidak dihitung ulang terpisah; kalimatnya warisan PRD-22 yang sudah cocok kunci. Isi akun TB laba rugi (O.3) dicocokkan sebagian dengan `/tmp/p26/tb_akhir.csv` (GAJI_POKOK, UPAH_HARIAN termasuk shift, OVH_LISTRIK = dasar + kegiatan, PENY semua tujuan, THR/BONUS akrual, tanda pendapatan dan pengurang).
- `tertutup/periksa_penulis.py`: 254 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; 155 input engine dan lapis khusus semuanya disebut; 87 nomor K tanpa rujukan yatim; tidak ada penanda `[SESUAIKAN]` dan tidak ada nama fungsi rumus; POS-RINCI 40 baris cocok registry dan semuanya punya definisi di O.2; 23 mutasi terpasang pada rumus dan terbaca parser.

## 1. Keraguan dan kemungkinan celah registry

1. **Pembagi lapis khusus kini berpenjaga, berbeda dengan CATATAN-PAKET celah 2.** Di registry paket ini `KERTAS_PCS`, `PLATE_PCS`, `TINTA_PCS`, `JAM_MESIN_CETAK`, dan `HARGA_JOB` semuanya memakai penjaga (nol bila up, pcs per job, atau lembar per jam nol). CATATAN-PAKET masih menyebutnya tanpa penjaga; kemungkinan registry dibangun ulang sesudah catatan itu. Kebijakan mengikuti registry (P(b)). Mandor perlu memastikan versi mana yang dipakai mesin saat uji.
2. **Porsi pakai ulang kertas mengurangi seluruh input, bukan hanya waste.** Label "porsi waste kertas dipakai ulang", tetapi rumus engine mengalikan (1 − porsi) ke **seluruh** input produksi × resep. Porsi 2% berarti kertas baru turun 2% dari input, walaupun waste kemasan ±8% dari input. Bila maksudnya porsi dari waste, kertas baru terlalu rendah. K-25 menulis rumus apa adanya.
3. **Make-ready terhitung dua kali di stasiun cetak.** Persen henti cetak sudah memuat setup (2 jam × 6 kali), dan jam mesin cetak per pcs juga memuat jam make-ready per job ÷ pcs per job. Bila setup dan make-ready adalah kegiatan yang sama, kapasitas cetak berkurang dua kali dan utilisasi (102% di Maret) terlalu tinggi, sehingga shift cadangan terbuka. Ditulis apa adanya (K-20, K-22).
4. **Film dan varnish dihitung dari unit keluar cetak** (basis PROSES dengan titik pakai hanya cetak), padahal laminasi dan varnish dikerjakan di finishing. Unit yang rusak di potong plano tidak ada di hulu cetak, tetapi waste finishing (2%) sesudah film terpasang tidak menambah film. Pilihan data; bisa dipindah dengan menandai finishing sebagai titik pakai, tetapi itu juga mengubah tinta.
5. **Pengisi engine memakai nama anggota tetap** (`cetak`, `uji dan kemas`, tujuh nama bahan) di samping golongan stasiun (celah 3 CATATAN-PAKET). Golongan QC tidak punya sumber jam mesin, jadi utilisasi uji dan kemas selalu nol walaupun energi dan jam orangnya diisi. Bila nama stasiun berbeda, reject cetak/cetak ulang dan jam mesin cetak menjadi nol tanpa galat. K-21 dan P(a) menulis ketergantungan nama ini.
6. Waste make-ready diberi label "terhadap lembar keluar" tetapi dipakai sebagai persen unit **masuk** cetak dan dijumlah dengan waste jalan (bukan dikalikan). Waste make-ready yang dalam praktik tetap per job menjadi persen tetap per pcs.
7. `CEK_REVISI` tidak berpusat di nol (celah 1 CATATAN-PAKET): revisi yang tidak ditagih tidak punya biaya di model (tidak ada jam pra-cetak tambahan), hanya muncul sebagai cek. K-10a dan O.1 menyebutnya.
8. `HARGA_JOB` berdimensi produk × kanal tetapi rumusnya hanya produk; harga sama di semua kanal.
9. Jasa subkon lewat persediaan bahan berbasis BAGUS (bayar per unit bagus akhir, termasuk tanpa memperhitungkan reject sesudah jilid), ikut utang usaha bahan dan PPN masukan.
10. Pool 1 (SDM tidak langsung) bersifat SEMI tetapi porsi variabelnya kosong, sehingga seluruhnya tetap dan ikut faktor serap; di Januari sebagian menjadi beban kapasitas menganggur.
11. **TB laba rugi menurut sifat dan menurut fungsi sekaligus** (MESIN §6): gaji pabrik, overhead, energi, dan penyusutan pabrik muncul di akun sifat dan lagi di HPP/IDLE. O.3 menyatakannya supaya penyusun kunci tidak menjumlah TB menjadi laba.
12. Catatan PRD-22 yang tetap berlaku: pembagi tanpa penjaga di engine (kapasitas normal, jumlah jam orang, hasil kali (1 − reject), jumlah biaya produksi di varians, volume produksi di memo bagian variabel beban pokok); aset hak guna dihitung ulang dari pembayaran sewa bulan itu (pembayaran Feb dan Mar sama, aman); saldo pembuka biaya dibayar di muka memakai masa manfaat pembayaran baru (sisa masa kosong); cek pembanding aktual lapis khusus tidak menjaga status bulan.

## 2. Kalimat lapis umum yang diubah

- Terhadap kerangka penyiap: 22 nomor bertanda † sama dengan PRD-22 (K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103): saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset, biaya shift di upah harian LANGSUNG, overhead tunai termasuk bagian mengikuti kegiatan, jasa subkon di utang bahan, aturan sisa masa biaya dibayar di muka.
- Terhadap PRD-22: K-01 (satuan cetak), K-07 (yang tidak diindeks: harga job dan tarif revisi, harga bahan), K-08 (skenario bahan tidak mengubah harga job), K-64 (gudang kertas), K-80 dan K-90 (tidak ada kanal ekspor; semua kanal porsi 1), K-50/K-86/K-95 (nama paket saja).
- Tidak diubah: K-02 s.d. K-06, K-09, K-40 s.d. K-43, K-51, K-53 s.d. K-55, K-57, K-60 s.d. K-63, K-67, K-68, K-70 s.d. K-72, K-83, K-87, K-92 s.d. K-94, K-100, K-101, K-104.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya cetak yang punya shift cadangan (1, Rp35 jt dasar). Kekurangan jam Maret ±7,9 jam ÷ ±179 jam per shift = 0,044 → dibulatkan ke 1 shift (Rp37,1 jt dengan indeks upah 1,06). Januari dan Februari tanpa shift.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik, air dan utilitas, dan pemeliharaan mesin (K-29a), per jam mesin.
- Utilisasi penentu (cetak) ±0,81 / 0,97 / 1,02 → faktor serap ±0,953 / 1 / 1; beban kapasitas menganggur hanya Januari (±Rp9,38 jt).
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, penghapusan barang jadi, tarif borongan khusus produk, harga USD, penanda rute, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Rute: penanda "tidak lewat" kosong, jadi seluruh cabang rute (faktor hilir yang melompati stasiun, unit nol di stasiun tak dilewati) tidak teruji. Mutasi rute PRD-22 sengaja tidak dipakai karena tidak mengubah angka.
- Penjaga lapis khusus: up, pcs per job, lembar per jam bernilai nol; jam kerja kotor nol; reject pra-cetak dan jam mesin stasiun QC (isian yang diabaikan) tidak diisi.
- Shift: batas shift cadangan mengikat (kebutuhan > cadangan), stasiun lain tanpa cadangan, jam satu shift nol.
- Tarif borongan khusus produk; basis upah kosong; pool dengan jumlah basis nol; jumlah jam mesin nol.
- Penjaga harga rata-rata bahan dan biaya per unit barang jadi; pembelian bahan dan volume produksi pada batas nol (tidak diperiksa satu per satu).
- Afkir dan penghapusan barang jadi; varians produksi (bulan aktual); semua blok K-17; skenario L1.17; kurs dan valas.
- Lapis umum: derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan pada batas nol, pelunasan revolver (revolver baru ditarik Maret ±Rp288 jt) dan batas plafon, pembayaran bonus (Desember, di luar horizon), lembur STAF_PABRIK/JUAL/UMUM, batas BPJS JHT/JKK/JKM, beban umum selain sewa kantor, ATK, jasa profesional, alokasi biaya bersama antarentitas, porsi kena PPN di bawah 1.
- Yang **teruji**: saldo PPN lebih bayar Februari (±Rp4,7 jt) sehingga setoran Maret nol; pembayaran THR Maret; pelepasan kendaraan Maret (laba Rp10 jt); aset baru siap pakai Februari; sewa mulai Februari; penarikan revolver ke kas minimum Maret.
- Semua cek pembanding aktual.

## 5. Mutasi

23 mutasi di `tertutup/MUTASI.csv` (format PRD-01/PRD-22): 6 di lapis khusus (harga revisi, tinta per pcs, plate ulang, waste jalan, jam make-ready, kali setup) dan 17 di engine. Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser. Uji tangkap belum dijalankan (butuh kunci); `uji_mutasi_kunci.py` membaca `PRD-26/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Tiap mutasi diperiksa mengubah angka pada masukan ini dengan `cek_hitung.py --mutasi` (saklar yang meniru mutasi pada hitungan menurut kebijakan; dampak pada pendapatan, beban pokok + menganggur, persediaan, dan upah antarmuka). Mutasi "revisi terjadi" tidak diberi saklar; pasti mengubah pendapatan karena revisi terjadi > revisi ditagih di ketiga produk.

**Hanya atau terutama tertangkap kunci rinci:**
- "biaya shift per produk menurut jam orang": hanya Maret; jumlah upah langsung tetap, pergeseran ke beban pokok hanya ±Rp4,8 rb (rinci `SHIFT_PRODUK`, `UPAH_PRODUK` pasti beda).
- "sisa upah langsung dibagi menurut jam mesin": jumlah tetap, laporan bergeser ±Rp14–128 rb per bulan lewat persediaan.

**Bergantung pada bulan:** "shift tidak dibulatkan", "biaya shift tanpa indeks upah", "biaya shift tidak dibayar lewat upah", dan "faktor serap memakai jam termasuk shift" hanya mengubah Maret. "Overhead tetap diserap lebih dari 100%" hanya Februari dan Maret. "Target stok bahan memakai bulan berjalan" paling besar di Januari–Februari; Maret hanya ±Rp0,4 jt (bulan berikut = bulan itu). "Biaya shift tidak dibayar lewat upah" tidak mengubah persediaan, beban pokok, dan laba (sisa upah langsung menyesuaikan sehingga biaya produk tetap), tetapi mengubah utang gaji Maret (5/31 × Rp37,1 jt ≈ Rp6 jt; ikut liabilitas modal kerja, arus kas operasi, dan revolver) serta akun TB UPAH_HARIAN; jadi tertangkap di neraca dan arus kas, bukan di laba rugi.

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-dasar-PRD22.md` + `bagian_BE.md` + `bagian_OP.md` dengan 12 penggantian kalimat, tiap penggantian diperiksa kena tepat sekali dan tidak ada sisa "PRD-22".
- `tertutup/KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum ditimpa.
- Registry, paket, `masukan/`, mesin, `alat/`, dan berkas paket lain tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis `tb`: tidak ada angka laporan yang berubah. Dokumen untuk penyusun kunci: `REVISI-11-KEBIJAKAN.md`.

- **Kalimat yang diubah:** K-34, dan O.3 (paragraf pembuka, hubungan kontrol, baris BIAYA_DISERAP, KAPITALISASI_BIAYA, ENERGI). Diubah di `bagian_BE.md` dan `bagian_OP.md`, lalu dirakit ulang dengan `bangun_kebijakan.py` yang tidak diubah.
- **Rakitan:** sebelum disunting, hasil perakit sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Mutasi:** kini 24 baris, masing-masing terpasang tepat satu kali. Ditambah satu: energi tidak masuk biaya konversi diserap. Mutasi energi mengubah akun BIAYA_DISERAP dan juga biaya produksi, karena keduanya membaca baris yang sama. Perubahan `MUTASI.csv` hanya di `tertutup/`; uji tangkap dengan mesin belum dijalankan (tugas mandor).
- **Pos rinci:** tetap; tidak ada id yang mati.
- **Pemeriksaan (`periksa_rev11.py`):** semua sel lama sama sebelum dan sesudah revisi (batas 0,000001 rupiah, tanpa pengecualian selain baris dan akun yang memang baru). BIAYA_DISERAP, KAPITALISASI_BIAYA, kedua persamaan biaya konversi, jumlah akun neraca, dan jumlah akun laba rugi cocok di ketiga bulan. `periksa_penulis.py` tetap bersih.
- **Batas pemeriksaan:** komponen akun diambil dari baris engine di keluaran mesin, sesuai arahan jenis `tb`; ini bukan hitung tangan penuh.
- **Keraguan:** IDLE masih tanpa akun lawan, menunggu keputusan pemilik. Persamaan biaya konversi belum teruji untuk bulan aktual dengan varians produksi, dan untuk pool tanpa basis alokasi.
