# CATATAN PENULIS KEBIJAKAN OPS-44 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir (21 Des 2026). Registry L1, L2-E6, dan L2-E7 paket ini identik dengan OPS-37/OPS-38 (E6), PRD-60 dan PRD-47 (E7, L1); yang berbeda hanya L2-IF (jumlah dua engine) dan lapis khusus. Masukan tidak diubah. Mesin tidak dijalankan.

## Cara memeriksa kalimat sendiri
- `hitung_tangan.py` menghitung ulang seluruh paket dari masukan (armada, kontrak, aliran antar-engine, SDM, aset, sewa, pajak, modal kerja, kas) dan TB menurut bagian O.2. Pembanding: `/tmp/s7/f/OPS-44/hasil.csv` dan `tb_akhir.csv` (toleransi 0,5 rupiah atau 1e-9 relatif).
  - 1.137 sel baris: 0 beda.
  - POS-LAPORAN: 123 dari 123 (41 pos × 3 bulan). POS-RINCI: 40 pos, 351 dari 351 sel. TB: 405 sel (135 akun × 3), 0 beda.
- Batasnya: penulis skrip ini sudah membaca registry, jadi kecocokan membuktikan hitungan, bukan bahwa kalimat cukup bagi orang yang tidak membaca rumus. Itu baru teruji oleh kunci tangan.
- `periksa_penulis.py`: semua id ada di DAFTAR-INPUT/POS-SALDO/POS-RINCI; semua 202 input engine dan L3 disebut; tidak ada fungsi rumus; tidak ada rujukan K tanpa definisi (112 K).
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah pos kunci menurut hitung tangan. Pengujian dengan mesin (`uji_mutasi_kunci.py`) belum dijalankan.
- `bangun_kebijakan.py` menyusun KEBIJAKAN.md dari `bagian_A.md`, `bagian_BE.md`, `ganti_FN.md`, `bagian_OP.md`, dan 17 butir F–N dari KEBIJAKAN PRD-47 yang tidak menyebut engine. Ubah berkas bagian, lalu jalankan ulang; jangan mengubah KEBIJAKAN.md langsung.

## Lima keraguan terpenting
1. **Indeks solar menilai ulang seluruh kontrak** (celah 4 catatan paket). `NILAI_TARIF = JUMLAH_i(VOL_RAP × TARIF_EFEKTIF)` memakai seluruh volume, sehingga indeks Maret 1,08 berlaku surut ke pekerjaan yang sudah ditagih. Kontrak sewa alat yang selesai Maret nilainya naik 313 juta di bulan terakhir. K-111 menulisnya apa adanya.
2. **Biaya armada dibagi menurut nilai terpasang yang memuat bagian alat sewa pihak ketiga** (celah 5). `BIAYA_ARMADA_E7` memakai `EV_BULAN` penuh, jadi kontrak sewa alat (50% alat sewa) menarik biaya armada terlalu besar dan progresnya bergeser. K-142 menyebutnya.
3. **Mobilisasi** (celah 3). `BEBAN_MOBIL` benar hanya bila `BIAYA_MOBILISASI` diisi `*` sebagai jumlah kontrak; `MOBIL_SISA` menambahkannya tiap bulan. Kas keluar mengikuti amortisasi, tanpa aset di neraca; sisa mobilisasi dan demobilisasi tidak masuk EAC.
4. **Kapasitas menganggur armada tidak ikut progres kontrak.** `BIAYA_ARMADA_E7` memakai `JUMLAH_v(HPP)` tanpa `IDLE`. Konsisten dengan perlakuan idle kontrak, tetapi berarti laba Februari turun dua kali: beban idle, dan pendapatan lebih kecil karena biaya yang diserap lebih kecil.
5. **Satu porsi bersama untuk semua jenis biaya.** 15% penyusutan armada lama masuk pool lapangan kontrak dan dialokasikan menurut jam regu survei dan pengawas, bukan jam alat; 15% premi operator dibagi menurut jam orang kontrak. Tidak ada hitungan ganda (85% lewat biaya armada, 15% lewat biaya kontrak), tetapi bobot antarkontraknya berbeda.

## Celah registry baru (belum ada di CATATAN-PAKET)
- **Harga VO tidak memakai tarif kontrak.** `HARGA_VO` kosong → `HARGA_KONTRAK = NILAI_KONTRAK_AWAL × BIAYA_SATUAN_RAP / JUMLAH(RAP_LANGSUNG)`, yaitu nilai kontrak disebar menurut bobot RAP. Di kontrak bertarif, harga satuan sebenarnya sudah ada (`TARIF_EFEKTIF`): Februari 28.313,50 lawan 28.336 per satuan. Bedanya kecil di sini, tetapi besar bila margin antar-item berbeda; item mobilisasi (RAP nol) berharga nol.
- **Skenario volume tidak setara antar-engine.** E7: `VOL_RAP × KURVA × (1 + SKEN_VOL) + VOL_VO`; E6: `VOL_LAYANAN × (1 + SKEN_VOL)`, padahal `VOL_BCM` sudah memuat VO. Bila SKEN_VOL diisi, volume armada dan kontrak tidak lagi cocok sebesar VO × skenario. `VOL_BCM` juga diisi angka, tanpa cek terhadap volume kontrak.
- **Unit keluar tanpa jurnal.** `UNIT_KELUAR` alat bantu Maret hanya mengubah `UNIT_AKHIR`; armada lama satu aset di register, jadi harga perolehan dan penyusutan unit itu terus berjalan. Tidak ada cek yang mengingatkan.
- **Saldo tertinggal sesudah serah terima akhir.** Kontrak sewa alat (FHO Maret) masih punya aset kontrak 424 juta dan provisi pemeliharaan 134 juta; tidak ada rumus yang menagih sisa nilai atau membalik provisi.
- **Bulan tanpa nilai terpasang:** `BIAYA_ARMADA_E7` nol bila jumlah EV nol, sehingga biaya armada bulan itu hilang dari progres kontrak selamanya (bebannya tetap ada).

## Mutasi yang tidak tertangkap kunci rinci
Empat mutasi hanya mengubah pos laporan dan akun TB: pembelian unit tanpa PPN masukan, penyusutan unit baru di luar penyusutan total, dasar PPN tanpa uang muka, beban pemeliharaan dari termin. Tidak ada mutasi yang hanya tertangkap kunci rinci.

## Cabang tak teruji (rumus hidup yang tidak disentuh masukan ini)
- **Armada:** semua pendapatan armada; pihak ketiga; aktivitas kosong; uang jalan, rute, penanganan muatan, kasbon; servis tetap per unit; docking; saldo pembuka dan pelepasan unit kelolaan; batas penyusutan unit; input berkelompok LAIN; harga dolar; batas nol pembelian input; pool tanpa basis; varians aktual.
- **Kontrak:** material; sewa per jam; henti sumber daya; basis upah JAM dan BORONG; pool 5, 6, 8 dan tarif 5, 6; RAB, markup, dan negosiasi; harga VO diisi; kerugian kontrak; biaya perbaikan; overhead keterlambatan; kapitalisasi pengembangan; batas saldo uang muka; pendapatan negatif; EAC nol dan jam orang nol.
- **Aliran:** penjualan internal dan eliminasi (kosong menurut ALIRAN); jumlah nilai terpasang nol.
- **Lapis umum:** valas, derivatif, kas dibatasi, talangan, uang muka pelanggan, PPh final, rugi fiskal, setoran modal, PPh lebih bayar, revolver (kas selalu di atas minimum), pengiriman, komisi, listing, semua skenario. PPN lebih bayar **teruji** (Februari, Maret).

## Belum dikerjakan
- Uji mutasi dengan mesin dan kunci tangan (tugas mandor dan penyusun kunci).
- Celah 1–6 catatan paket dan celah baru di atas menunggu keputusan; kebijakan menggambarkan rumus apa adanya.

## Revisi 10 (22 Des 2026, kalimat saja)

**Yang berubah.** Pembuka B, K-14 (R-a16, R-a17), K-38 (R-a17), K-111 (R-a20), K-117 dan K-144 (R-a09 bagian E7), O.1 (tiga definisi), O.2 (`KAPITALISASI_BIAYA`), O.3, P(b). Petunjuk perevisi menyebut K-14 untuk R-a09, tetapi K-14 hanya memuat blok armada; blok kapitalisasi kontrak ada di K-117, jadi kalimatnya ditaruh di sana.

**Rakitan.** `bangun_kebijakan.py` dulu membaca `PRD-47/KEBIJAKAN.md`. Naskah itu dibekukan ke `tertutup/sumber-umum-PRD-47-beku.md` (keadaan sebelum revisi 10) dan perakit kini hanya membaca `tertutup/` paket ini. Sebelum menyunting, rakitan sama byte demi byte dengan KEBIJAKAN yang ada; naskah lama disimpan sebagai `KEBIJAKAN-sebelum-revisi10.md`. Perakit menerima nama berkas keluaran lain sebagai argumen untuk uji.

**Pemeriksaan.**
- `periksa_rev10.py`: 7.782 sel lama, 0 hilang, 0 beda. 54 sel baru; 36 bersatuan rupiah, 33 nol. Tiga yang tidak nol adalah memo dump truck sebesar pembelian Februari, 9,6 M (`BRUTO_BARU` Februari dan Maret, `CAPEX_SUSUT` Februari). `KONTRAK_BERLAKU` 1 di sembilan sel. `KAPITALISASI_BIAYA` nol.
- `hitung_tangan.py` lawan mesin sesudah revisi: 1.137 sel, 0 beda; POS-LAPORAN 123 dari 123; POS-RINCI 351 dari 351; TB 408 sel (136 akun), 0 beda.
- `periksa_penulis.py` lulus.

**Mutasi.** 23 mutasi lama masih terpasang dan masih mengubah pos menurut hitung tangan. Ditambah empat, jadi 27; semuanya mengubah pos menurut `bukti_mutasi.py` dan belum diuji dengan mesin. Cabang yang diperbaiki sendiri tidak bisa diuji di masukan ini, jadi mutasi baru merusak baris yang sama di bagian yang hidup:
- nilai kontrak langsung ikut terkunci (R-a20): 23 sel laporan, 15 sel rinci;
- dasar penyusutan unit baru memakai seluruh harga perolehan (R-a16): 18 dan 14;
- servis tidak masuk overhead tunai (R-a17): 28 dan 3;
- seluruh upah tidak langsung lapangan dikapitalisasi (R-a09): 57 dan 53.

`MUTASI.csv` di luar `tertutup/` adalah salinan mandor dan belum disegarkan.

**Cabang tak teruji sesudah revisi.** Pelepasan unit kelolaan, batas bawah nol penyusutannya, uang jalan, nilai kontrak dari anggaran dan kuncinya, kapitalisasi pengembangan E7.

**Keraguan baru.**
1. Aturan kunci tidak menyentuh keraguan nomor 1 di atas: nilai langsung (volume × tarif × indeks solar) tetap menilai ulang seluruh kontrak tiap bulan, termasuk pekerjaan yang sudah ditagih.
2. `KONTRAK_BERLAKU` di awal horizon disimpulkan dari saldo pembuka buku pesanan. Kontrak berjalan yang saldo buku pesanannya lupa diisi atau sudah nol tidak dianggap berlaku, jadi nilai anggarannya terus dihitung ulang tanpa cek yang mengingatkan. Laten di sini.

## Revisi 11 (22 Des 2026, jenis penuh)

**Yang berubah.** Aturan: K-27 (R-a15), K-111 (R-a18), K-112 (R-a19), K-131 dan K-133 (R-a22, laten). Kalimat atau angka contoh: uraian paket dan pembuka B, K-08, K-110, K-113, K-119. Bagian O.1 (lima definisi), O.2 (`IDLE`, hubungan kontrol TB), O.3, P(b). Diperiksa dan tidak diubah: K-07, K-31, K-37, K-95, K-114, K-144. K-31 dan K-37 di paket ini milik armada; padanan kontraknya K-131 dan K-137.

**Rakitan.** Perakit hanya membaca `tertutup/` paket ini (sudah dibekukan di revisi 10). Sebelum menyunting, rakitan sama byte demi byte dengan KEBIJAKAN yang ada. Naskah lama disimpan sebagai `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan.** Hitung tangan diperbarui menurut kalimat baru, lalu dibandingkan dengan `/tmp/s7/f/OPS-44`:
- `hitung_tangan.py`: 1.269 sel, 0 beda; POS-LAPORAN 123 dari 123; POS-RINCI 351 dari 351; TB 408 sel (136 akun), 0 beda.
- `periksa_rev11.py`: 247 sel berubah dan 6 sel baru dibanding `/tmp/dasar11`. 168 di antaranya punya hitung tangan, semuanya cocok; sisanya memo atau penjumlah ulang, bukan pos laporan, pos rinci, atau akun TB. Hubungan kontrol TB berlaku di ketiga bulan.
- `periksa_penulis.py` lulus. `periksa_rev10.py` tidak berlaku lagi sesudah revisi ini, karena keluaran mesin memang berubah.
- Pendapatan Maret turun 1.023,4 juta: kontrak utama 723,2; hauling 5,8; sewa alat 294,4.

**Cek hari klaim.** Minus 1 hari di Februari dan Maret, karena 60 hari melebihi 59 hari kalender dua bulan. Bukan salah hitung; dinyatakan di K-27, O.3, dan `REVISI-11-KEBIJAKAN.md`.

**Mutasi.** 27 mutasi lama masih terpasang tepat satu kali. Ditambah enam, jadi 33; semuanya mengubah pos menurut `bukti_mutasi.py`, belum diuji dengan mesin:
- R-a15: klaim bulan itu tanpa batas penuh; sisa klaim bulan lalu tidak ikut;
- R-a18: kenaikan tarif berlaku surut; volume bulan itu dianggap sudah dikerjakan;
- R-a19: pekerjaan tambah pada harga sebaran anggaran;
- R-a22: cabang jam orang nol tidak hidup di masukan ini, jadi mutasinya membuat tenaga langsung selalu masuk beban menganggur.

Mutasi lama "nilai kontrak tanpa eskalasi solar" kini juga mengubah harga pekerjaan tambah. `MUTASI.csv` di luar `tertutup/` adalah salinan mandor dan belum disegarkan.

**Keraguan lama yang terjawab.** Keraguan nomor 1 (indeks solar berlaku surut), keraguan baru nomor 1 di Revisi 10, dan celah harga VO sudah diperbaiki registry.

**Keraguan baru.**
1. Kenaikan nilai kontrak hanya untuk volume yang belum dikerjakan, tetapi diakui menurut persentase penyelesaian kumulatif. Jadi sebagian kenaikan diakui seolah milik pekerjaan lama. Pengakuan per volume butuh aturan pendapatan lain.
2. Porsi volume kumulatif tidak memuat skenario volume. Bila SKEN_VOL diisi, volume terpasang berubah tetapi volume yang dianggap belum dikerjakan tidak.
3. Bila porsi kumulatif melebihi 1, volume yang belum dikerjakan menjadi negatif dan kenaikan tarif menurunkan nilai kontrak. Hanya cek kurva S yang mengingatkan. Laten di sini.
4. Buku pesanan tetap tidak memuat kenaikan nilai kontrak karena indeks, jadi kontrak sewa alat Maret masih negatif (18,8 juta, dulu 313,2 juta).

**Cabang tak teruji.** Volume kontrak yang berubah di tengah horizon, hari klaim di bawah satu bulan, klaim di Januari, dan jam orang nol.
