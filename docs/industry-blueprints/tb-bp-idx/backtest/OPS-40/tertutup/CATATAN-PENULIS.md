# CATATAN PENULIS KEBIJAKAN: OPS-40 (engine E5)

Status: usulan. Ditulis dari kolom `rumus` registry paket; mesin hitung tidak dijalankan.

## 1. Keraguan dalam menafsirkan rumus

1. **Pembayaran diterima di muka (K-18).** Baris "pembayaran di muka diakui sebagai pendapatan" **tidak** dijumlahkan ke pendapatan. Ia hanya mengurangi dasar tagihan dan dasar PPN keluaran, dan mengurangi saldo liabilitas. Saya menulisnya sebagai "pembayaran di muka yang diperhitungkan". Label baris registry bisa menyesatkan penyusun kunci; kebijakan mengikuti rumus, bukan label.
2. **Saldo pembuka pendapatan diterima di muka** tidak pernah dilepas oleh rumus (pembagian rata hanya untuk penerimaan sejak Januari 2027). Ini ditulis apa adanya di K-18. Kemungkinan celah registry: lapis umum punya aturan amortisasi saldo pembuka untuk biaya dibayar di muka, engine E5 tidak.
3. **Masa pembayaran di muka** dibaca pada bulan penerimaan (MESIN §4, mode kohort). Bila masa diubah antarbulan, tiap penerimaan memakai masa bulannya sendiri. Skenario sebaiknya memakai masa tetap.
4. **Aset kontrak (K-19a)** dihitung dari pendapatan neto penyimpanan saja dan tidak mengurangi piutang usaha. Jadi pendapatan yang sama bisa muncul di piutang (lewat DSO) dan di aset kontrak (lewat hari belum bernota). Ditulis apa adanya; kemungkinan temuan registry.
5. **Klaim (K-12)** berbasis pendapatan kotor setelah potongan. Ini beda dari engine E3 (PRD-01), yang berbasis pendapatan kotor.
6. **Saringan basis upah BORONG** ditulis di rumus pada indeks pelanggan, padahal atribut basis upah berdimensi tipe. Dari kode mesin (dibaca, tidak dijalankan), saringan dievaluasi pada tipe yang sedang terikat, jadi maknanya "palet-hari terjual tipe berbasis BORONG". Kebijakan K-52 ditulis begitu.
7. **Upah borongan layanan** masuk upah harian dan borongan tanpa melihat basis upah tipe, lalu dialokasikan ke tipe posisi menurut jam orang. Lini layanan tidak menerima upah maupun overhead (K-33, K-32).
8. **Tarif pool air dan utilitas** berbasis palet-hari terjual, bukan jam alat (K-29a). Pool 4 dan 6 berbasis jam alat.
9. **Okupansi total** menjumlah palet-hari antartipe secara lurus, juga bila satuan tipe berbeda (mis. area dedicated). Faktor serap memakai angka ini.
10. **Ongkos kirim (K-40)** memakai palet-hari terjual per pelanggan. Untuk gudang, pos ini mungkin tidak bermakna; skenario boleh mengosongkan ongkos kirim.
11. **Putaran jual per hari** adalah input engine yang tidak diisi lapis khusus. Kosong berarti kapasitas nol dan pembagian dengan nol. K-20 dan syarat P-10 meminta nilai 1.
12. **Dimensi konsesi dan judul konten tanpa anggota.** Menurut MESIN §3.1 butir 3, catatan baris DIMENSI bisa terbaca sebagai satu anggota semu. Semua rumus blok itu bernilai nol bila inputnya kosong (pembagi dijaga), jadi tetap netral. Belum diuji dengan mesin.
13. **Lingkup anggota.** Saya menulis lingkup `E5` untuk dimensi engine, meniru PRD-01 (lingkup `E3`). Tidak diuji.
14. **Siaran pengisi lapis khusus.** Pengisi berdimensi lebih sedikit dari sel tujuan (mis. tarif listrik skalar ke harga energi jenis listrik) dianggap disiarkan sesuai MESIN §3.3.

## 2. Kalimat lapis umum yang diubah

Bertanda `[SESUAIKAN]` (diganti versi E5): K-01, K-07 (dua butir), K-08, K-40, K-44, K-52, K-80, K-81, K-90. Penanda saja yang dihapus, isi tetap: K-50, K-55, K-56, K-58 (kalimat pembuka).

Tidak bertanda tetapi diubah karena salah untuk paket ini:
- K-07 butir "diindeks inflasi": "pool overhead pabrik tunai dasar" menjadi "pool overhead operasi tunai dasar dan tarif pool (K-29, K-29a)", "harga energi proses" menjadi "biaya energi langsung".
- K-58 butir LANGSUNG: "ke biaya produk" menjadi "ke upah langsung per tipe posisi".
- K-62 butir PABRIK: tidak ada persediaan barang; penyusutan ke beban pokok tipe atau kapasitas menganggur.
- K-94: persediaan hanya bahan habis pakai.
- K-95: ditambah aset operasi lain engine (aset kontrak).
- K-96: "liabilitas operasi lain engine (nol)" menjadi pendapatan diterima di muka dan uang jaminan pelanggan.
- K-100: pendapatan lain-lain ditambah uang jaminan yang dipotong.
- Kepala: uraian jenis usaha dan uraian engine.

Tidak diubah, dijembatani K-38: istilah "overhead pabrik tunai", "energi proses", STAF_PABRIK, PABRIK di K-66, K-81, K-92, K-29.

Catatan lapis umum yang tidak saya sentuh:
- K-65 tidak menyebut input L1.12.SISA_MASA_AWAL (sama seperti PRD-01). Kosong berarti sama dengan masa manfaat, sesuai kalimat K-65.
- K-101 masih menyebut "bagian yang masih melekat di persediaan"; di E5 tidak ada, tetapi kalimatnya tidak salah.
- K-102 dan K-103 tidak menyebut properti investasi engine; nilainya nol (K-17).

## 3. Bagian engine yang sengaja tidak dijelaskan karena netral

Hanya disebut di K-17 beserta id inputnya: pungutan pihak ketiga, sewa garis lurus, insentif kontrak, properti investasi, seluruh blok konsesi, seluruh blok konten tayang, porsi internal (K-16), harga USD (K-26).

Tidak dijelaskan karena memo atau cek: tarif neto, pendapatan per unit-waktu tersedia, margin, biaya per unit-waktu, bagian variabel beban pokok, kebutuhan operator, semua baris CEK engine, dan baris lapis khusus di bagian O.

## 4. Catatan untuk MUTASI.csv dan POS-RINCI.csv

- Tidak ada blok shift di E5, jadi tidak ada mutasi shift. K-22a menyatakan ini.
- Tiga mutasi hanya mengubah pembagian antartipe atau antara tipe dan kapasitas menganggur, tidak mengubah jumlah beban pokok laporan (semua biaya dibebankan bulan itu): "bagian listrik mengikuti kegiatan dibagi menurut palet-hari", "upah langsung dibagi menurut jam alat", dan "faktor serap tanpa okupansi normal". Ketiganya hanya tertangkap lewat kunci rinci (OVH_GERAK, UPAH_T, IDLE, OVH_T, HPP_T).
- Mutasi tarif pool memakai pool 4 dan 5 karena syarat P-5 mengosongkan tarif pool 6.
- Mutasi "terjual tidak dibatasi kapasitas" butuh syarat P-2; "kapasitas tanpa hari tutup" dan "minimum sewa tetap tanpa hari jual" butuh P-3 dan P-4; mutasi indeks butuh inflasi dan kenaikan upah tidak nol (P-8); mutasi pembayaran di muka butuh P-9.
- POS-RINCI memuat ASET_KONTRAK, SALDO_MUKA, SALDO_DEPOSIT: bernilai hanya bila P-8 dan P-9 dipenuhi.

## 5. Belum selesai

- Dokumen belum diuji dengan kunci maupun mesin. Semua butir bagian 1 adalah tafsiran yang belum terbukti.
- Tidak ada pemeriksaan otomatis untuk nama generik; diperiksa dengan membaca.

## Revisi 11
Jenis `tb`: angka laporan tetap; `L2.E5.BIAYA_BAHAN_T` dan `L2.E5.BIAYA_BAHAN_Q` kini berakun `HPP`.

- **Kebijakan:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, keduanya nol) dan O.2 (pengantar, hubungan kontrol, `HPP`, `KAPITALISASI_BUNGA`, `IDLE`, `BUNGA_BANK`). K-24 tidak disentuh: kalimatnya hanya tentang satuan bahan dan tidak menyebut akun.
- **Rakitan:** Tidak ada perakit; `KEBIJAKAN.md` disunting langsung. Keadaan lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Mutasi:** mutasi "terjual tidak dibatasi kapasitas" diganti potongan `lama`-nya, karena rumus `L2.E5.TERJUAL` kini memakai penjaga pembagi nol (sudah begitu sebelum revisi 11, tetapi mutasinya belum disesuaikan); satu mutasi baru atas `L2.E5.BIAYA_BAHAN_Q` (harga beli menggantikan harga rata-rata). Jumlah 21. `MUTASI.csv` di akar paket tidak disentuh.
- **Pemeriksaan** (`periksa_rev11.py`): 4.428 sel `hasil.csv` dan 360 sel TB lama sama; akun `HPP` 3 dari 3 bulan lewat dua jalan; 210 dari 210 sel akun laba rugi lain cocok dengan tabel O.2; hubungan kontrol cocok di ketiga bulan; mutasi 21 dari 21 terpasang. Mandor tetap perlu menguji mutasi dengan mesin.
- `POS-RINCI.csv` tidak berubah; semua id masih dihitung mesin.
- Tabel O.2 lebih luas dari yang berubah di revisi 11. Alasannya: tanpa isi akun lain, hubungan kontrol tidak bisa diperiksa penyusun kunci, dan SELISIH.md butir 1 berasal dari kebijakan yang diam soal akun.

Keraguan baru:
1. Nama akun `HPP` ("Beban pokok penjualan – per produk") menyesatkan di paket E5: isinya hanya bahan, jauh di bawah beban pokok laporan. Nama seperti "pemakaian bahan" lebih tepat; perlu keputusan pemilik.
2. `IDLE` tetap mencatat ulang biaya yang sudah ada di akun sifat, sehingga TB laba rugi berbeda dari laba sebesar saldonya. Menunggu keputusan akun lawan (REVISI-11b bagian 5).

Cabang tak teruji: batas utang kontraktor dan bunga dikapitalisasi (tidak ada konsesi).
