# CATATAN PENULIS KEBIJAKAN OPS-75 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E5 identik (`cmp`) dengan OPS-40, 43, 48, 51, dan 55. Bagian A dan F–N diambil dari OPS-55 lewat `buat_a.py` dan `buat_fn.py` (tiap penggantian harus kena tepat sekali). Bagian B–E, O, dan P ditulis untuk paket ini. Blok konsesi (E.2, K-35a sampai K-35m) belum punya pola di paket E5 lain; ditulis langsung dari registry.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-75` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 633 dari 633 sel; TB 120 akun × 3 = 360 sel, 0 beda; semua baris yang dihitung 2.235 sel, 0 beda. 15 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin.
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, sebelum kalimat kebijakan final. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 167 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, atau rujukan K-nn yatim. Temuan "fungsi rumus" GARIS_LURUS adalah potongan id input porsi garis lurus, bukan rumus.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.
- `L3.OPS75.TARIF_BERLAKU` sengaja tidak dipakai di POS-RINCI: 39 selnya kosong di mesin (`JIKA` meneruskan kosong), bukan nol, sehingga kunci bernilai 0 akan dihitung tidak cocok. Gantinya `L2.E5.TARIF_BP`, yang selalu angka.

## K-nn lapis umum yang disesuaikan
Dibanding OPS-55, isi yang berubah: K-01, 04, 07, 08, 40–45, 50, 52, 55, 60–67, 70–72, 80–86, 90–96, 100–104. Yang khas paket ini: PPN hidup penuh dengan dasar konsesi (K-80 sampai K-82), bunga dikapitalisasi (K-70, K-100), piutang dan liabilitas konsesi di modal kerja (K-95, K-96), hak konsesi di aset dan investasi (K-102, K-103), amortisasi hak di penyusutan total (K-101).

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **Bagi hasil tidak memakai pendapatan perjanjian.** `BAGI_HASIL` = seluruh `PDPT_NETO_KANAL` × `PORSI_LALIN` × `PCT_BAGI`. Januari bandara: 302,7 juta, padahal aeronautika dan komersial (13,83 miliar) × 5% = 691,7 juta. Jalan tol 322,9 juta, padahal tarif tol saja (25,48 miliar) × 1% = 254,8 juta. (Celah 3 CATATAN-PAKET; angkanya baru.)
2. **Bandara: berpendapatan, tidak diamortisasi, dan bunganya dikapitalisasi atas seluruh hak.** `SISA_LALIN` kosong mematikan `AMORT_HAK` untuk seluruh hak, dan `BUNGA_KAPITAL` memakai `AWAL(SALDO_HAK)` utuh. Bunga dikapitalisasi 2,53, 2,61, dan 2,76 miliar (7,91 miliar tiga bulan) mengurangi beban keuangan. Satu perjanjian tidak dapat dipisah menjadi bagian beroperasi dan bagian dibangun. (Celah 4 dan 7.)
3. **Utang kontraktor bisa melebihi tagihan yang pernah terjadi.** `UTANG_KONTRAKTOR` = biaya bulan itu × 1,11 × 45 ÷ hari kalender, tanpa batas. Jalan tol baru mulai konstruksi di Maret: biaya 5 miliar (5,55 miliar dengan PPN), utangnya 8,06 miliar. Arus kas operasi terlalu tinggi sekitar 2,51 miliar untuk perjanjian itu saja. Saldo juga nol bila bulan itu tidak ada sertifikat, walau tagihan bulan lalu belum jatuh tempo.
4. **m²-hari ruang komersial ikut menjadi lalu lintas amortisasi.** `LALIN_PERIODE` menjumlah `TERJUAL` semua tipe. Amortisasi jalan tol lebih tinggi sekitar 557, 477, dan 576 juta (1,61 miliar tiga bulan) dibanding tanpa ruang komersial. Isian sisa lalu lintas turun 2,18 juta di Januari, jadi masukan ini disusun dengan ukuran yang sama. (Celah 2.)
5. **Kewajiban tetap nonkas disajikan sebagai arus kas.** `IF_CAPEX_LAIN` memuat `KEWAJIBAN_KONSESI`: 10 miliar di Februari keluar di investasi dan masuk di operasi. Kas total benar, tetapi operasi dan investasi masing-masing meleset 10 miliar. Konstruksi yang dijamin keluar di operasi, sedangkan yang tidak dijamin di investasi. (Bagian kedua: celah 6.)

Keraguan lain (lebih kecil):
- Bunga dikapitalisasi bertipe MEMO tanpa akun: `BUNGA_BANK` di TB tetap bruto. Akun `K17_HAK_KONSESI` dan `K17_UTANG_KONTRAKTOR` tidak muncul di `tb_rekon.csv`, jadi mutasinya tidak terjaga rekonsiliasi arus lawan saldo.
- Batas `BUNGA_KAPITAL` diperiksa per perjanjian; bila lebih dari satu perjanjian mengkapitalisasi, jumlahnya bisa melebihi bunga pinjaman (hanya ditandai `CEK_BUNGA_KAPITAL`).
- Bunga efektif masuk laba usaha dan EBITDA lewat pendapatan lain-lain, sedangkan akresi liabilitas di bawah laba usaha.
- Label `MODE_KONSESI` tidak menggerakkan hitungan; porsi dijamin yang salah hanya tertangkap cek.
- Saldo pembuka penerimaan di muka (800 juta) tidak pernah dilepas (`GARIS_LURUS` hanya membaca penerimaan dalam horizon).
- `ASET_KONTRAK` ditambahkan di atas piutang tanpa mengurangi dasar tagihan (berlaku untuk semua paket E5); piutang maskapai Januari 13,1 miliar dan aset kontrak 3,9 miliar menghitung sebagian pendapatan yang sama.
- Piutang kompensasi dan piutang konsesi tidak punya cadangan kerugian.
- Tarif 1.500 energi diindeks dan listrik ada di tiga tempat (energi langsung, pool dasar, tarif pool); pemisahannya bergantung pada isian.
- Pool berbasis satuan waktu terjual menyamakan transaksi, unit layanan, dan m²-hari; hanya sekitar 8% jatuh ke terminal.
- `PEML_RUTIN_LAJUR` membagi **seluruh** pool pemeliharaan (termasuk terminal) dengan lajur-km saja, tetapi materialnya hanya material lajur.
- Pungutan: denda dan pembayaran tetap dianggap tunai di bulan yang sama.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- "lajur tutup tidak mengurangi kapasitas" dan "faktor serap tanpa utilisasi normal": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap karena hanya memindahkan angka antara overhead tipe dan beban menganggur.
- Tanpa kunci rinci (hanya laporan dan TB): "dasar tagihan tidak dikurangi penerimaan di muka yang diperhitungkan", "bagi hasil disetor bulan itu juga", "akresi provisi tidak masuk beban keuangan", "denda pelayanan tidak mengurangi laba lain", "biaya layanan pembayaran tidak masuk biaya operasi tunai", "PPN masukan tanpa pekerjaan pemeliharaan besar".

## Cabang tak teruji (masukan ini)
- Permintaan melebihi kapasitas (pro rata) dan ditolak; hari tutup; pembelian material terpotong nol; harga USD.
- Tarif usulan pada tipe selain lajur; potongan pada penyewa komersial; minimum kontrak selain ruang komersial (yang teruji: mengikat di Februari, tidak mengikat di Januari dan Maret).
- Basis upah BORONG, tarif borongan layanan, energi dan bahan per layanan, omzet dari tipe lain, pool tanpa basis.
- Deposit dipotong; pungutan pihak ketiga; selisih tarif tertunda; insentif kontrak; properti investasi; porsi internal; seluruh blok konten.
- Batas bunga dikapitalisasi oleh bunga pinjaman (hanya disentuh lewat mutasi "setahun penuh"); kapitalisasi di lebih dari satu perjanjian.
- Porsi garis lurus; porsi amortisasi terpotong 1; bulan terakhir masa konsesi dan keempat cek akhir masa; hak negatif; pekerjaan melebihi provisi; cek mode yang gagal.
- Porsi kanal konstruksi atau kompensasi yang terbagi ke lebih dari satu kanal; komisi pada kanal itu.
- Revolver: penarikan **teruji** (Februari dan Maret); pelunasan dan batas plafon tidak.
- PPN lebih bayar **teruji** (akhir Februari); porsi PPN masukan di bawah 1 dan porsi kena PPN pecahan tidak.
- Utang PPh dan pajak tangguhan negatif; lantai nol PPh; rugi fiskal awal; beban pajak kini negatif; setoran modal; dividen; pencairan pinjaman; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; uang muka, pengiriman, dan listing lapis umum; jumlah orang khusus; aset yang umurnya habis dalam horizon; rugi pelepasan (yang teruji laba).
- Semua input skenario L1.17 kosong. Delapan baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET:
- utang kontraktor tanpa batas dan tanpa sisa tagihan bulan lalu (keraguan 3);
- kewajiban tetap nonkas di arus kas investasi (keraguan 5);
- bunga dikapitalisasi tanpa akun TB, serta akun hak konsesi dan utang kontraktor di luar rekonsiliasi TB;
- `SISA_LALIN` dan `SIKLUS_BULAN` hanya dijaga terhadap kosong (`KOSONG`), tidak terhadap angka nol: isian 0 menghasilkan galat bagi nol yang merambat;
- pembilang dan pembagi `PEML_RUTIN_LAJUR` tidak selingkup.

## Berkas
`bagian_A.md` (dari `buat_a.py`), `bagian_BE.md`, `bagian_FN.md` (dari `buat_fn.py`), dan `bagian_OP.md` digabung oleh `gabung.py` menjadi `../KEBIJAKAN.md`. `hitung_tangan.py` dirakit `buat_hitung.py` dari `bagian_engine.py`, `bagian_pool.py`, `bagian_memo.py`, dan skrip OPS-55. Lainnya: `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`. `buat_a.py`, `buat_fn.py`, dan `buat_hitung.py` membaca berkas OPS-55; bila berkas itu berubah, jangan dijalankan ulang tanpa memeriksa hasilnya.

## Revisi 11
Jenis paket `penuh`. Rincian yang boleh dibaca penyusun kunci: `../REVISI-11-KEBIJAKAN.md`.

**Yang berubah.** K-35b (batas saldo bulan lalu + tagihan bulan itu), K-35c (kalimat akun TB), K-71 (contoh penarikan Maret, 11,47 menjadi 13,97 miliar); O.1 `UTANG_KONTRAKTOR`; O.2 `HPP`, `KAPITALISASI_BUNGA`, `BUNGA_BANK`, `IDLE`, dan hubungan kontrol TB. K-24, K-27, K-34, K-35d, K-35m, K-70, K-92, K-96 diperiksa dan tetap benar. `POS-RINCI.csv` tetap 40 pos; tidak ada id mati.

**Pemeriksaan** (mesin tidak saya jalankan; pembanding `/tmp/s7/f/OPS-75`):
- `hitung_tangan.py`: pos laporan 123 dari 123; pos rinci 633 dari 633; TB 122 akun × 3 = 366 sel, 0 beda (15 akun tanpa baris hitung tangan bernilai nol di mesin); 2.235 sel baris, 0 beda. Batas bukti lama tetap berlaku: penulisnya membaca rumus.
- `periksa_rev11.py`: 10 sel `hasil.csv` berubah terhadap `/tmp/dasar11`, semuanya Maret; akun TB yang berubah hanya `HPP`, `KAPITALISASI_BUNGA`, `K17_UTANG_KONTRAKTOR`, `UTANG_BANK`; akun neraca berjumlah nol; akun laba rugi + laba kumulatif = `IDLE` (0 / 228.975.780 / 228.975.780).
- `periksa_penulis.py`: bersih. `bukti_mutasi.py`: 26 dari 26 mengubah pos kunci di hitung tangan; uji mesin tetap tugas mandor.

**Mutasi (26 baris).** "utang kontraktor tanpa PPN" kini mengganti rumus utuh, karena faktor PPN muncul dua kali. Baru: "utang kontraktor tanpa batas tagihan" (hanya sel Maret jalan tol dan turunannya) dan "batas utang kontraktor tanpa saldo bulan lalu". `buat_mutasi.py` kini mensyaratkan tiap potongan ada tepat satu kali.

**Keraguan lama yang selesai.** Keraguan 3 bagian pertama (utang melebihi tagihan yang pernah terjadi); "bunga dikapitalisasi bertipe MEMO tanpa akun"; dan butir yang sama di "Celah registry baru".

**Keraguan yang tersisa.**
- Bagian kedua keraguan 3 tetap: saldo menjadi nol di bulan tanpa sertifikat, walau tagihan bulan lalu belum jatuh tempo.
- Dengan 45 hari, sisa tagihan bulan lalu tidak ikut dihitung sendiri; bagian di atas satu bulan ditaksir dari tagihan bulan **ini**. Bila tagihan naik, utang ditaksir terlalu tinggi sampai batasnya; bila turun, terlalu rendah.
- `IDLE` masih tanpa akun lawan (menunggu keputusan pemilik).

**Pembekuan rakitan.** Sebelum menyunting, `gabung.py` menghasilkan KEBIJAKAN yang sama byte demi byte. `buat_a.py`, `buat_fn.py`, dan `buat_hitung.py` dulu membaca OPS-55; kini membaca `sumber_OPS55_*` di folder ini (diambil dari zip KERJA-10) dan terbukti merakit ulang `bagian_A.md`, `bagian_FN.md`, dan `hitung_tangan.py` lama sama byte demi byte. Kalimat penutup bagian "Berkas" di atas tentang membaca OPS-55 tidak berlaku lagi. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
