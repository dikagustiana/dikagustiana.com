# CATATAN PAKET PRD-66 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Pabrik rokok tanpa nama. Satuan produk pak. Tiga produk:
- kretek mesin (12 batang);
- kretek lintingan tangan (12 batang, dilinting pelinting borongan);
- rokok putih mesin (16 batang, tanpa cengkeh).

Semua produk lewat tiga stasiun: racik dan saus → linting → kemas dan pita. Lima bahan: tembakau daun, cengkeh, saus dan perisa, kertas rokok dan filter, kemasan pak dan karton. Dua saluran: distributor wilayah serta grosir dan pengecer besar.

Angka bisnis:
- Tarif cukai, pajak rokok (10% cukai), PPN hasil tembakau (9,9% atas harga jual eceran), dan harga jual eceran adalah **angka rekaan**, bukan aturan berlaku.
- Februari puncak menjelang hari raya. Maret banyak hari libur.
- Pendapatan 7,03 / 9,98 / 8,99 miliar. Laba kotor 761 / 995 / 795 juta (±10%; cukai dan pajak rokok 4,6 / 6,6 / 5,9 miliar di beban pokok). Laba bersih 119 / 244 / 116 juta.
- Stasiun kemas menjadi penentu:
  - Januari utilisasi 79% < normal 85%, sehingga ada beban kapasitas menganggur 33,1 juta.
  - Februari 111%: satu shift kemas cadangan terbuka (63,6 juta).
  - Maret 96%.
- Pita cukai ditebus 20–25 hari di muka. Utang cukai ditunda 60 hari untuk 80% (kretek tangan 50%) dengan jaminan bank 1,5% per tahun. Sebagian kecil rokok putih (20%) dilunasi saat keluar pabrik tanpa pita.
- Rokok putih punya NRV 12.800 per pak di bawah biaya per pak bercukai melekat, sehingga cadangan NRV 9 / 20 / 24 juta.
- Daun disimpan 150 hari ditambah matang 90 hari (saldo daun ±3,5–4 miliar). Uang muka pembelian daun 300 / 300 / 450 juta.
- Kas 2,96 / 3,06 / 1,17 miliar (minimum 1 miliar; dividen Maret 600 juta). Rekening koran tidak terpakai.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka sebagai penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv` (jumlah nol). Akun yang dipakai termasuk pita, utang cukai, utang pajak rokok, penyisihan persediaan, dan uang muka pembelian.

Pembangkit: `skenario_prd66/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-24 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 63 baris ASUMSI L3.**
  - `BASIS_UPAH_ST` diisi teks (linting BORONG, lainnya BULANAN). Teks ini dilebur ke rumus, tidak tampil sebagai isian.
  - `PORSI_BERSAMA_PABRIK` = 1. Workbook memakai SATUKAN, sehingga baris ini tidak tampil.
- `PORSI_LUNAS_KELUAR` dihidupkan dengan varian rekaan (rokok putih 20%) supaya jalur beban cukai keluar teruji.
- **Tidak dihidupkan:** 10 baris AKTUAL (pak baik, pita rusak, cukai dibayar, dokumen cukai, utang cukai GL, opname daun, upah borongan GL, dokumen pita, setoran PPN HT, penyisihan GL). Semua bulan BP.
- Sengaja kosong secara bisnis: porsi cengkeh rokok putih; jam mesin linting kretek tangan; tarif borongan produk mesin.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3:
  - BASIS_PAKAI (daun, cengkeh, saus MASUK; kertas PROSES; kemasan BAGUS);
  - STASIUN_PROSES (linting = YA);
  - SHIFT_CADANGAN dan BIAYA_SHIFT_DASAR kemas, HC_HARIAN (72 pelinting);
  - pool dasar air, pemeliharaan bangunan, rumah tangga, asuransi; tarif pool; POOL_VAR_PCT; LUAS_PRODUK.
- Blok engine lain (garansi, royalti, PPnBM, usang, pengembangan, rabat dan retur terutang, USD) tidak dihidupkan.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-17). **Tidak ada galat, termasuk galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek engine bernilai nol:
  - CEK_KAP, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_MUTASI_JADI, CEK_ALOKASI, CEK_UPAH_UTUH;
  - CEK_PITA_MUTASI, CEK_CUKAI_JADI, CEK_CAD_NRV;
  - L1.9.CEK_HC.
- Pengecualian: `L2.E2.CEK_KAP_UNIT` kemas Februari −75.307 pak. Ini celah yang sudah dikenal: CEK_KAP_UNIT tidak menghitung shift tambahan, padahal shift tambahan sudah terbuka.
- Cek L3 semuanya tidak nol, karena merujuk baris AKTUAL yang kosong: CEK_PITA_PAKAI, CEK_CUKAI_TIMBUL, CEK_CUKAI_BAYAR, CEK_UTANG_CUKAI, CEK_BERAT_DAUN, CEK_UPAH_BORONG, CEK_PITA_TEBUS, CEK_PPN_HT, CEK_CADANGAN. Hal yang sama berlaku untuk L2.E2.CEK_PAKAI_GL. Ini celah yang sudah dikenal: cek pembanding aktual tidak dijaga status bulan.

## Celah registry BARU (registry tidak diubah)
1. **Borongan linting salah bagi ke produk.**
   - Engine memakai satu `TARIF_BORONG[s]` per stasiun. Registry L3 menyiasatinya dengan `TARIF_BORONG_LINTING`, yaitu tarif per produk dibobot output linting. Total upah borongan benar, tetapi `UPAH_VAR_PRODUK` membagi borongan ke semua produk menurut output linting.
   - Bukti, Januari: hanya kretek tangan yang dibayar borongan, tetapi kretek mesin menerima 89,5 juta dan rokok putih 18,2 juta. Kretek tangan hanya menerima 53,2 juta.
   - Akibatnya biaya per pak kretek mesin terlalu tinggi dan kretek tangan terlalu rendah. Ini masuk ke laporan lewat HPP per produk dan saldo barang jadi, walaupun jumlah total benar.
   - Usul: tarif borongan berdimensi p,s di engine.
2. **Biaya per pak, margin per pak, dan target NRV tidak memuat porsi lunas keluar.**
   - `BIAYA_PAK` memakai HPP_UNIT + RATA_JADI_PUNGUT, dan `CAD_TARGET` memakai dasar yang sama. Keduanya tidak memasukkan `BEBAN_CUKAI_KELUAR`.
   - Bukti: rokok putih memiliki MARGIN_PAK ±3.500, padahal margin sesudah cukai keluar (0,2 × 13.376 = 2.675) hanya ±850.
   - Karena itu NRV harus diisi bersih dari cukai yang masih dibayar saat keluar. Catatan registry tidak menyebut hal ini.
3. **Stasiun linting mencampur mesin dan tangan.**
   - `KAP_JAM_LINTING` hanya kapasitas mesin, tetapi `INPUT_STASIUN` kretek tangan ikut dijumlah di CEK_KAP_UNIT linting.
   - `HC_STASIUN` linting juga mencampur operator mesin dan pelinting.
   - Di skenario ini tidak menimbulkan angka salah karena kapasitas mesin jauh di atas volume. Tetapi cek kapasitas linting tidak bermakna untuk kretek tangan.
4. **Catatan `FSLI_13` usang.** Catatannya menyebut "saldo liabilitas belum ada baris engine", padahal engine sudah punya `L2.E2.LIAB_DISKON` (dengan HARI_LIAB_DISKON). Registry L3 tidak menautkannya.
5. **Satuan beberapa CEK L3 salah.** `CEK_BERAT_DAUN` (kg) dan `CEK_PITA_PAKAI` (keping) bersatuan Rp di registry.

Celah yang sudah dikenal dan hanya dirujuk: CEK_KAP_UNIT tanpa shift tambahan (E2); cek pembanding aktual tidak dijaga status; pembagi tanpa penjaga di pos memo (`TARIF_BORONG_LINTING`, `RACIKAN_PAK`, `KONVERSI_PAK`, `PORSI_MATANG_DAUN`); timing PPN hasil tembakau dibayar di muka belum dimodelkan (FSLI_17 memo, sudah ditulis registry).

## Workbook
- `model/susunan_prd66.py` memakai lapis umum, `susunan_umum_tambah.lengkapi`, E2 dengan `E2.OPSI`, dan blok baru `E2.CUKAI`.
- **Berkas bersama yang diubah: `model/susunan_e2.py`.** Bagian baru ditambahkan di akhir berkas, tanpa mengubah baris yang sudah ada, dan dipakai hanya oleh paket yang memanggilnya. Isinya:
  - `BEBAN_POKOK_CUKAI`, `PERSEDIAAN_CUKAI`, `KEUANGAN_CUKAI`, `LIAB_CUKAI`;
  - `CUKAI` berisi isian cukai/PPN HT/NRV, blok Produksi (pita cukai; cukai melekat, beban cukai, dan NRV; utang cukai dan jaminan), dasar PPN hasil tembakau di Penjualan, saldo awal, cek mutasi pita, cukai melekat, dan NRV, cek REKON beban keuangan, serta cek REKON persediaan dan liabilitas yang diganti versi bercukai.
  - Alasan: blok ini dihidupkan PRD-66 dan belum disusun. Sebelumnya `susunan_e2.py` sendiri menyebut "Blok yang belum disusun: cukai dan pita, PPN hasil tembakau, cadangan NRV".
- `model/uji_prd66.sh` menghasilkan `p66x.xlsx`/`p66x.json`; mesin ke `/tmp/p66`.
  - LibreOffice: 0 galat dari 2929 rumus.
  - Excel lawan mesin: 2640 dari 2640 sel cocok.
  - Lembar Cek: neraca 0 dan semua baris cek 0 tiap bulan (termasuk REKON pendapatan, HPP, persediaan, liabilitas, beban keuangan); jumlah cek 0.
- `model/uji_ubah_prd66.py`: 6 kasus; lima di antaranya hampir seluruhnya input L3 (penjualan; cukai dan pita; PPN HT dan NRV; resep dan bahan; kapasitas dan upah). Kasus keenam juga skenario volume. **6 dari 6 cocok penuh** (2640/2640).
- Regresi `bash uji.sh` sesudahnya: 7800/7800, 1968/1968, kunci 87/87. `uji_prd24.sh` juga tetap 3258/3258.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md (bagian B–E masih kerangka, di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Celah baru 1 dan 2 belum diperbaiki di engine/registry.

## Pengganjal dicabut (Des 2026)

Sumber: `kerja/PENJAGA-PEMBAGI.md` bagian 4, `kerja/RUTE-PRODUK.md` bagian 5, catatan paket ini. Paket sudah memakai registry baru (penjaga pembagi BP-SKEMA §13, rute E2/E3 §14).

**Dicabut: 0. Dibiarkan: 1. Dikembalikan: 0.** `skenario_prd66/tulis_masukan.py` tidak diubah.

- Penjaga pembagi (bagian 4): tidak ada butir PRD-66. Empat pembagi memo yang dulu dicatat tanpa penjaga (`TARIF_BORONG_LINTING`, `RACIKAN_PAK`, `KONVERSI_PAK`, `PORSI_MATANG_DAUN`) kini dijaga kelas a (`kerja/PENJAGA-PEMBAGI.csv`), tetapi di skenario ini tidak ada isian yang dipasang untuk menghindari pembaginya; tidak ada yang dicabut.
- Rute (bagian 5 no. 23) **dibiarkan**: linting mencampur mesin dan tangan; tarif borongan per produk. Status daftar BELUM, bukan rute: kretek lintingan tangan memang melewati linting (tangan), jadi `TIDAK_LEWAT` tidak tepat. Perlu tarif borongan berdimensi p,s di engine atau stasiun linting tangan terpisah (celah baru 1 dan 3 di atas). `TIDAK_LEWAT` tidak diisi di paket ini.
- Bukan pengganjal (diperiksa, tidak dicabut): isian kosong yang disengaja (porsi cengkeh rokok putih, jam mesin linting kretek tangan, tarif borongan produk mesin) dan isian engine langsung (`BASIS_PAKAI`, `STASIUN_PROSES`, shift kemas, `HC_HARIAN`, pool dasar dan tarif, `POOL_VAR_PCT`, `LUAS_PRODUK`) adalah masukan bisnis karena engine tanpa pengisi lapis 3. `LUAS_PRODUK` PRD-66 tidak ada di daftar bagian 4 no. 30.

Pengaruh ke angka (masukan dibangkitkan ulang, sama byte demi byte dengan yang lama; mesin ke `keluaran/`):

| Bulan | Laba bersih sebelum = sesudah | Jumlah aset sebelum = sesudah | Cek neraca |
|---|---|---|---|
| Jan 2027 | 119.340.053 | 25.869.190.713 | 0 |
| Feb 2027 | 243.553.676 | 28.723.304.633 | 1e-17 |
| Mar 2027 | 116.320.822 | 24.335.901.568 | 6e-18 |

- Pembanding "sebelum": mesin atas masukan lama ke `/tmp/c66/sebelum` (paket baru) dan keluaran lama (paket lama). Paket baru lawan lama: 1 sel berubah, 90 sel baru, 0 hilang. Sel berubah: `L2.E2.CEK_KAP_UNIT[kemas dan pita]` Feb −75.307 → 0 (shift tambahan kini dihitung lewat `KAP_BULAN_EFEKTIF`; celah "CEK_KAP_UNIT tanpa shift tambahan" di bagian Hasil mesin tertutup untuk paket ini). Sel baru hanya baris rute (`TIDAK_LEWAT` kosong, `LEWAT` satu, `INPUT_RANTAI` = `INPUT_STASIUN`, `KAP_BULAN_EFEKTIF`).
- Galat: 0; peringatan 3 BERIKUT di bulan terakhir (sama).
- Workbook: `susunan_prd66.py` dan `uji_ubah_prd66.py` tidak diubah. `bash model/uji_prd66.sh`: 0 galat dari 2929 rumus; Excel lawan mesin 2640/2640; lembar Cek: neraca 0 tiap bulan, semua baris cek 0, jumlah cek 0. `p66x.json` sama dengan sebelumnya. `python3 model/uji_ubah_prd66.py`: 6 dari 6 cocok penuh (2640/2640), seperti sebelumnya.
- Belum: butir 23 menunggu perubahan engine/registry (tarif borongan p,s atau stasiun terpisah).
