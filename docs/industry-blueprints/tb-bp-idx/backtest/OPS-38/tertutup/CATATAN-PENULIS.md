# CATATAN PENULIS KEBIJAKAN OPS-38 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- `registry-L2-E6.csv` dan `registry-L2-IF.csv` identik byte demi byte dengan OPS-41; `registry-L1.csv` identik dengan OPS-34. (Sampai revisi 9; susunan sekarang lihat bagian Revisi 10.) `bangun_kebijakan.py` menyusun KEBIJAKAN dari `bagian/AE.md` (kepala, A–E, ditulis baru), bagian F–N OPS-41 yang diganti per kalimat (tiap penggantian harus kena tepat sekali), dan `bagian/OP.md` (O dan P, ditulis baru). Mengubah KEBIJAKAN: ubah berkas bagian lalu jalankan skrip itu.
- Pekerjaan penulis sebelumnya (`hitung_tangan.py`, `buat_mutasi.py`, `MUTASI.csv`, `buat_pos_rinci.py`, `POS-RINCI.csv`, `bukti_mutasi.py`) dibaca, dijalankan ulang, dan dipakai tanpa perubahan isi.
- `hitung_tangan.py` (Fraction, dari masukan) lawan keluaran mandor `/tmp/s7/f/OPS-38`; mesin tidak saya jalankan:
  - baris antara: 2.376 sel, 0 beda;
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan);
  - POS-RINCI: 40 pos, 474 dari 474 sel;
  - TB: 108 akun × 3 bulan = 324 sel, 0 beda.
- Batas bukti: skrip hitung ditulis sebelum kalimat final, oleh orang yang boleh membaca rumus. Cocoknya angka membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT; semua 109 input engine dan L3 disebut; tidak ada sisa `[SESUAIKAN]`, fungsi rumus, atau rujukan K-nn yatim (88 K-nn); POS-RINCI cocok dengan registry; 23 mutasi terpasang dan terbaca parser.
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah angka di hitung tangan, lewat bendera yang meniru mutasi. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang disesuaikan (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-58, K-61, K-62, K-63, K-64, K-65, K-66, K-71, K-72, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103. Saldo PPN lebih bayar **benar-benar terjadi** di sini (Februari dan Maret), jadi K-82, K-95, dan K-96 teruji pada tanda negatifnya.

## Mutasi yang tidak menyentuh pos laporan
- `bagian bertarif bengkel dibagi menurut orang-hari`: hanya pos rinci (overhead dan beban pokok per kelas); jumlahnya tetap.
- `utilisasi memakai seluruh volume`: hanya akun IDLE (2 sel) dan pos rinci; beban menganggur dan alokasi saling meniadakan di beban pokok total.
- `pengeluaran aset engine tidak kena PPN masukan`: laporan dan TB, tidak menyentuh pos rinci.

## Keraguan atas rumus (tidak dibetulkan)
1. **Hari ballast tidak memakan waktu kapal.** `HARI_VOYAGE` hanya kaki bermuatan, sedangkan `JARAK_TOTAL` memuat ballast. Tug dan tongkang Januari: terpakai 272 + ballast 114 = 386 hari, padahal siap 305. `CEK_KAP` tetap 0; utilisasi, faktor serap, dan TCE terlalu bagus. Sewa per hari juga tidak menagih hari ballast.
2. **TCE mencampur kapal carteran masuk.** `TCE_HARI` memakai `PDPT_KOTOR` dan `PDPT_LEWAT` seluruh voyage, tetapi `SEWA_VENDOR` tidak dikurangkan dan harinya tidak ada di `HARI_JALAN`. Kapal kargo umum Januari: 1,5 voyage carteran menyumbang 2,511 M ÷ 105 hari = 23,9 juta dari TCE 86,9 juta per hari.
3. (Selesai di revisi 11.) **Piutang klaim dengan hari proses lebih dari sebulan.** `PIUTANG_KLAIM = JUMLAH_v(KLAIM_PULIH) * HARI_KLAIM / HARI_KAL` dengan 60 hari memberi saldo Februari 2,25 M dari klaim 1,05 M, lalu Maret 0,58 M (hanya klaim Maret). Saldo melebihi klaim yang pernah diakui (ditambah saldo pembuka 0,3 M) dan klaim Februari dianggap lunas sebelum 60 hari. Arus kas operasi ikut terpengaruh.
4. (Bagian penyusutan selesai di revisi 10; rata-rata nilai buku tetap.) **Pelepasan kapal kelolaan.** Nilai buku per unit merata-ratakan unit lama dan baru, sehingga timbul rugi 2,87 M. `PENY_UNIT_BUKA` dan `PENY_UNIT_BARU` tidak turun setelah satu dari tiga unit dilepas (588,9 juta tetap penuh di Maret), jadi unit yang sudah dijual terus disusutkan sampai batas nilai buku.
5. **Sewa berjangka menanggung bunker**, dan laytime diizinkan yang kosong dibaca nol sehingga `JAM_LEWAT_LAYTIME` sewa berjangka 64 dan 44 jam. Rupiahnya nol hanya karena tarif demurrage kosong.
6. **Memo biaya kapal per hari tidak memuat kapal kelolaan.** `PENY_HARI` dan `BIAYA_KAPAL_HARI` memakai alokasi pool 3 dan docking, tanpa `PENY_UNIT`, sehingga biaya tug dan tongkang terlalu rendah. `MARGIN_HARI_KAPAL` memakai beban pokok penuh, jadi memo-memo itu tidak menyambung.
7. `BBM_VOYAGE` tidak memakai `SELISIH_PAKAI` dan `BIAYA_VOYAGE` memakai biaya pelabuhan tanpa indeks inflasi; keduanya tidak menyambung ke `BEBAN_BBM` dan `BEBAN_RUTE`.
8. Upah awak dialokasikan menurut jumlah awak, termasuk premi dan jam harian yang sumber kelasnya diketahui. Premi tug dan tongkang ikut membebani kapal kontainer.
9. Pendapatan voyage diakui penuh di bulan voyage dicatat, tanpa pengakuan bertahap atas voyage lintas bulan. Ini rancangan model; perlu dilihat bila dipakai untuk laporan menurut PSAK 115.

## Celah registry baru (di luar daftar CATATAN-PAKET)
- Butir 2 (TCE dan kapal carteran masuk), butir 3 (piutang klaim lebih dari sebulan), butir 6, dan butir 7 di atas belum ada di CATATAN-PAKET. Butir 1, 5, dan bagian rata-rata di butir 4 sudah tercatat di sana.

## Cabang tak teruji oleh masukan ini
- Semua skenario L1.17 kosong; valas, sewa valas, derivatif, kas dibatasi, talangan, dan PPh final kosong.
- Tambahan tarif per voyage, porsi internal, luas per kelas, input berkelompok `LAIN`, ongkos kirim lapis umum, jumlah orang khusus.
- Tarif sewa per hari yang diisi nol (beda dari kosong); sel yang mengisi tarif per ton **dan** tarif sewa sekaligus.
- Potongan pada sel selain tug dan tongkang, kontrak angkut; porsi carteran selain kapal kargo umum, voyage spot.
- Penjaga pembagi nol (jam per hari, mil per hari, porsi ballast 1, kelas tanpa voyage sendiri, stok nol, jumlah unit-hari nol) dan pool tanpa basis yang masuk beban menganggur.
- Batas unit kelolaan dilepas (isian melebihi unit kelolaan), batas "paling banyak" penyusutan dan amortisasi, sisa umur kosong dengan saldo tidak nol, dan cicilan yang habis di dalam horizon.
- Pelepasan armada lama lewat register: kapal yang dilepas adalah unit kelolaan; yang dilepas lewat register hanya kendaraan pemasaran.
- Revolver: penarikan dan batas plafon tidak teruji; hanya pelunasan penuh Januari. Utang PPh lebih bayar dan beban PPh bulanan negatif tidak terjadi.
- Status AKTUAL: varians beban pokok dan semua cek yang merujuk baris aktual.

## Revisi 10
Dasar: `kerja/REVISI-10b.md` butir R-a16 dan R-a17; tahap 1 tidak mengenai paket ini. Masukan tidak berubah.

**K-nn yang berubah:** K-24, K-28a, K-28b, K-66, K-81, K-92; angka contoh di K-71 dan K-82. Bagian O: definisi `PENY_UNIT`, daftar memo engine. Bagian P: porsi unit dilepas. POS-RINCI tetap 40 pos, tidak ada yang diganti.

**Cara merakit berubah.** `bangun_kebijakan.py` dulu menurunkan bagian F sampai N dari KEBIJAKAN OPS-41 lewat penggantian per kalimat. OPS-41 ikut direvisi, jadi hasilnya bisa gagal atau berubah tanpa disengaja. Bagian itu kini disimpan di `bagian/FN.md`, dan skrip hanya menggabungkan `AE.md`, `FN.md`, `OP.md`. Sebelum disunting, gabungan ketiganya terbukti sama dengan KEBIJAKAN lama.

**Pemeriksaan** (`hitung_tangan.py` diperbarui, lawan `/tmp/s7/f/OPS-38` sesudah revisi; mesin tidak saya jalankan):
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 474 dari 474 sel; TB 324 dari 324 sel; semua baris yang dihitung 2.430 dari 2.430 sel, termasuk `PORSI_LEPAS`, `BRUTO_LEPAS`, `BRUTO_BARU`, dan `CAPEX_SUSUT`. Sebelum skrip diperbarui, TB beda 19 sel.
- Batas bukti sama seperti di atas: skrip ditulis oleh pihak yang membaca rumus.

**Mutasi:** 23 mutasi lama masih terpasang. Empat ditambahkan: cicilan saldo pembuka tidak turun (`UNIT_BUKA_ASAL`), cicilan pembelian tidak turun (`CAPEX_SUSUT`), porsi lepas dibagi seluruh armada (`PORSI_LEPAS`), dan uang jalan ikut akrual, utang lain, dan PPN masukan (`IF_OVH_TUNAI`). Di hitung tangan 27 dari 27 mengubah pos kunci; uji dengan mesin tetap tugas mandor. Mutasi atas `IF_OVH_TUNAI` tidak mengenai pos rinci, hanya laporan dan TB.

**Cabang tak teruji, tambahan:** batas bawah nol di `PENY_UNIT_BARU`, batas sisa saldo pembuka, dan pelepasan lebih dari sekali.

**Keraguan baru atas rumus:**
1. **Pengurang penyusutan memakai jendela umur yang salah letak.** `CAPEX_SUSUT` negatif disusutkan penuh `UMUR_UNIT` (180 bulan) sejak Maret, sedangkan pembelian asalnya habis satu bulan lebih dulu. Di kelas dengan beberapa pembelian, sisa pengurang memotong penyusutan pembelian lain. Batas bawah nol hanya mencegah angka negatif. Baru terasa bila horizon melewati umur unit.
2. **Kapal yang dilepas masih bekerja sebulan penuh tanpa penyusutan.** `UNIT_TERSEDIA` memakai armada akhir bulan lalu, jadi kapal yang dilepas Maret menghasilkan pendapatan Maret, tetapi penyusutannya berhenti di Maret.
3. **Dasar saldo pembuka akrual dan utang lain tidak terbaca dari masukan.** Kebijakan menyebutnya "cara lama" sesuai arahan. Angkanya sendiri (akrual 2.000 juta, utang lain 6.000 juta) tidak sama dengan Januari menurut cara mana pun (akrual 1.715,1 lama dan 1.655,9 baru; utang lain 8.065,4 lama dan 7.792,6 baru). Jadi besar "penyesuaian sekali" di kas Januari tidak bisa disimpulkan dari saldo pembuka saja.
4. **Porsi rata-rata bisa jauh dari kapal yang benar-benar dijual.** Kapal pembuka bernilai buku 21,6 miliar dan kapal baru 33,8 miliar per unit di akhir Februari. Rata-ratanya dipakai untuk nilai buku lepas (rugi 2,87 miliar) dan sekarang juga untuk cicilan berikutnya. Untuk aset sebesar kapal, pelepasan per unit lebih tepat; ini batas rancangan model.

## Revisi 11
Dasar: `kerja/REVISI-11.md` butir R-a15; tahap b tidak mengenai paket ini. Masukan tidak berubah.

**Rakitan.** `bangun_kebijakan.py` hanya membaca `bagian/` paket ini. Gabungannya terbukti sama byte demi byte dengan KEBIJAKAN sebelum disunting; tidak ada yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Yang berubah:** K-27; angka contoh kas di K-71; O.1 `PIUTANG_KLAIM`; O.3 cek hari klaim. K-95 diperiksa, kalimatnya tetap benar. Kontrol TB di O.2 sudah tepat. POS-RINCI tetap 40 pos.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-38` sesudah revisi; mesin tidak saya jalankan):
- `hitung_tangan.py` diperbarui: POS-LAPORAN 123 dari 123; POS-RINCI 474 dari 474; TB 324 dari 324; semua baris 2.433 dari 2.433 sel, termasuk `CEK_HARI_KLAIM` (0 / -1 / -1). Sebelum diperbarui 14 sel beda.
- `periksa_rev11.py`: 16 sel `hasil.csv` dan 4 sel `tb_akhir.csv` berubah, semuanya di pos yang diharapkan; jumlah akun laba rugi tanpa `IDLE` + laba kumulatif nol di ketiga bulan.
- Batas bukti sama: skrip ditulis oleh pihak yang membaca rumus.

**Mutasi:** 27 mutasi lama masih terpasang tepat sekali. Ditambah empat: tanpa sisa klaim bulan lalu, porsi klaim bulan itu tidak dibatasi satu, kelebihan hari dibagi hari kalender bulan itu, dan porsi klaim bulan lalu tidak dibatasi satu. Jumlah 31; di hitung tangan keempatnya mengubah pos laporan, TB, dan pos rinci. Uji dengan mesin tetap tugas mandor.

**Cabang tak teruji:** porsi klaim bulan lalu di antara nol dan satu (teruji di OPS-37); hari klaim di bawah satu bulan.

**Keraguan baru:**
1. `CEK_HARI_KLAIM` tetap -1 hari di Februari dan Maret. Hari yang tidak terhitung di Maret mengenai klaim Januari, yang nol di masukan ini; di Februari mengenai klaim Desember.
2. Saldo pembuka (300 juta) dianggap cair seluruhnya di Januari. Dengan 60 hari, klaim Desember seharusnya baru cair sampai akhir Februari, jadi kas Januari bisa terlalu tinggi, paling banyak 300 juta.
