# CATATAN PENULIS KEBIJAKAN OPS-55 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E5 identik (`cmp`) dengan OPS-43, OPS-48, dan OPS-40. Bagian A dan F–N diambil dari OPS-48 lewat `buat_a.py` dan `buat_fn.py` (tiap penggantian harus kena tepat sekali); K-17 dan sebagian paragraf engine juga dari sana. Bagian B–E, O.1, O.3, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-55` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 345 dari 345 sel; TB 120 akun × 3 = 360 sel, 0 beda; semua baris yang dihitung 1.611 sel, 0 beda. 32 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin.
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan final. Lapis umumnya turunan skrip OPS-48. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 140 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, atau rujukan K-nn yatim. Satu temuan "fungsi rumus" adalah potongan id input porsi garis lurus, bukan rumus.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang disesuaikan
Dibanding OPS-48, isi yang berubah: K-01, 05, 07, 08, 40–43, 45, 50, 52, 61–65, 71, 80, 83–86, 90, 93, 94, 96, 100, 103. Yang khas paket ini: komisi agen atas tiket, venue, dan belanja (K-41); PPN nol penuh (K-80 sampai K-82); laba pelepasan (K-63); piutang loket nol (K-90); tiket hangus di pendapatan lain-lain (K-100). Tanda † di dokumen mengikuti OPS-48.

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **Tiket hangus diakui dua kali.** `TIKET_HANGUS` = porsi × `PDPT_KOTOR` tiket, padahal tiket itu tetap di `TERJUAL` dan pendapatannya penuh; `TIKET_HANGUS_TERIMA` menambah kas lagi. Tambahan laba sebelum pajak dan kas 66,1, 23,9, dan 42,8 juta (132,8 juta tiga bulan). (Celah 1 CATATAN-PAKET.)
2. **Petugas dibayar dua jalur.** 60 orang LANGSUNG digaji bulanan, lalu **seluruh** jam orang pengunjung dibayar lagi dengan tarif harian (204,6, 88,7, 151,6 juta), padahal kebutuhan staf hanya sekitar 51, 24, dan 36 orang. `HC_HARIAN` (25, 8, 15 orang lepas) tidak terkait dengan biaya apa pun.
3. **Uang muka tidak pernah mendahului penjualan.** `MUKA_TERIMA` = porsi × pendapatan **bulan yang sama**, lalu `GARIS_LURUS` sudah melepas ½ atau ⅓ di bulan itu. Saldo pembuka 700 juta tidak pernah dilepas, jadi menjadi liabilitas abadi. Dasarnya juga sebelum diskon dan kompensasi. (Celah 2 dan 3, ditambah soal saldo pembuka.)
4. **Komisi agen atas venue dan belanja.** `L1.8.KOMISI` memakai pendapatan neto kanal penuh. Januari komisi 149,6 juta, sekitar 77,4 juta di antaranya atas venue dan belanja. `TIKET_NETO` mengurangkan seluruhnya dari pendapatan tiket, jadi harga tiket neto terlalu rendah.
5. **Pajak hiburan dianggap diterima tunai dan tidak dikurangi kompensasi.** `PUNGUT` tidak masuk `IF_DASAR_PIUTANG`, padahal agen bertermin 30 hari dan online 3 hari; bila ikut termin, piutang Januari lebih tinggi sekitar 118 juta. Dasarnya kotor − diskon, sedangkan nilai yang dikembalikan ke pengunjung (`KLAIM`, 114,8 juta di Januari) tetap dikenai. Belanja pengunjung tidak dikenai pungutan daerah maupun PPN. Perlakuan pajak daerah tidak saya periksa ke peraturan.

Keraguan lain (lebih kecil):
- `RASIO_HENTI` satu wahana dipakai untuk seluruh tiket (celah 4); 40 jam henti di Februari memotong 8% tiket loket dan online.
- `ASET_KONTRAK` ditambahkan di atas piutang tanpa mengurangi dasar tagihan (berlaku untuk semua paket E5).
- Pembatasan `TERJUAL` memakai kapasitas sebulan. Kuota harian yang terlampaui di hari ramai tidak terlihat selama rata-rata bulanannya cukup.
- Listrik dan air ada di tiga tempat: energi langsung per satuan, pool dasar, dan tarif pool (celah 5); pemisahannya bergantung pada isian.
- Makanan minuman, merchandise, dan wahana berbayar tidak memikul upah, energi, dan overhead; beban pokok wahana berbayar nol. Jumlahnya benar, margin per lini terlalu bagus.
- Pool berbasis jumlah terjual (air, mutu) hampir seluruhnya jatuh ke pengunjung karena satu slot dihitung sama dengan satu pengunjung.
- PPN masukan yang tidak dapat dikreditkan hilang dari model; harga bahan dan beban perlu diisi termasuk PPN bila ingin biayanya penuh.
- `MARGIN_PENGUNJUNG` memuat venue dan tidak dikurangi komisi, jadi `PENGUNJUNG_IMPAS` (205, 295, 219 orang per hari) terlalu rendah. `BIAYA_TETAP_HARI` juga tidak memuat gaji bulanan LANGSUNG.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- "upah langsung dibagi menurut jam alat": hanya kunci rinci (`UPAH_T`, `HPP_T`).
- "kapasitas memakai hari kalender tanpa hari tutup" dan "faktor serap tanpa okupansi normal": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap karena hanya memindahkan angka antara overhead tipe dan beban menganggur.
- "utang pungutan tidak masuk liabilitas modal kerja", "dasar tagihan tidak dikurangi pembayaran di muka yang diperhitungkan", "tiket hangus tidak masuk pendapatan lain", dan "beban kapasitas menganggur tidak masuk beban pokok": laporan dan TB, tidak menyentuh pos rinci.

## Cabang tak teruji (masukan ini)
- Unit tidak tersedia; minimum tagihan; putaran jual selain 1; permintaan melebihi kapasitas pada slot venue (pada kuota pengunjung **teruji**, Januari); pembelian terpotong nol; harga USD.
- Hari tutup yang berbeda antartipe (Februari 3 hari untuk keduanya); premi musim yang berbeda antarkanal.
- Basis upah BORONG dan tarif borongan layanan; energi per layanan; bahan untuk slot venue dan wahana berbayar; intensitas belanja slot venue; pool tanpa basis.
- Deposit dikembalikan dan saldo deposit tidak nol.
- Tarif dan permintaan pada sel yang sengaja kosong (venue × loket); potongan dan kompensasi venue.
- Kemampuan wahana di bawah kuota harian (cek bernilai nol; kemampuan 2.500, kuota 1.200).
- Porsi penjualan internal, sewa garis lurus, insentif, properti investasi, blok konsesi, blok konten.
- Revolver: pelunasan penuh **teruji** (Januari); penarikan, pelunasan sebagian, dan batas plafon tidak.
- Seluruh jalur PPN (keluaran, masukan, setoran, saldo): bernilai nol. Mutasi rumus PPN tidak akan tertangkap di paket ini.
- Utang PPh dan pajak tangguhan negatif; lantai nol PPh; rugi fiskal awal; beban pajak kini negatif; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; uang muka dan pengiriman lapis umum; jumlah orang khusus; aset yang umurnya habis dalam horizon; rugi pelepasan (yang teruji laba).
- Semua input skenario L1.17 kosong. Dua baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 2 (petugas dibayar lewat gaji dan jam harian; jumlah harian lepas tidak dipakai), saldo pembuka uang muka yang tidak pernah dilepas (keraguan 3), pungutan yang tidak ikut piutang dan tidak dikurangi kompensasi (keraguan 5), serta pembatasan kapasitas per bulan untuk kuota yang sifatnya harian.

## Berkas
`bagian_A.md` (dari `buat_a.py`), `bagian_BE.md`, `bagian_FN.md` (dari `buat_fn.py`), `bagian_O1.md` dan `bagian_O3P.md` (digabung `buat_op.py` menjadi `bagian_OP.md`) digabung oleh `gabung.py` menjadi `../KEBIJAKAN.md`; `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`. `buat_a.py`, `buat_fn.py`, dan `buat_op.py` membaca berkas bagian OPS-48; bila berkas itu berubah, jangan dijalankan ulang tanpa memeriksa hasilnya.

## Revisi 11

Jenis `tb` (`kerja/REVISI-11.md` R-b06; `kerja/REVISI-11b.md` R-b07 dan R-b11). KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Yang berubah:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, laten), K-27 (pemakaian bahan ke akun `HPP`). O.1 tetap. O.2: `HPP` berisi pemakaian bahan, `KAPITALISASI_BUNGA` baru (nol), kalimat kontrol TB. K-24 diperiksa: hanya memuat satuan, jadi tidak diubah.

**Rakitan:** `buat_a.py`, `buat_fn.py`, dan `buat_op.py` dulu membaca potongan OPS-48. Bahannya dibekukan ke `sumber_OPS48_bagian_A.md`, `_FN.md`, `_OP.md`, dan skrip kini hanya membaca `tertutup/` paket ini; hasil rakitan sama byte demi byte dengan KEBIJAKAN lama sebelum disunting. Peringatan di bagian Berkas tentang OPS-48 dengan ini tidak berlaku. Perubahan O.2 ditulis sebagai penggantian di `buat_op.py`. OPS-58 dulu membaca `bagian_OP.md` paket ini dan sudah membekukan salinannya sendiri; isi lamanya juga disimpan di `bagian_OP-sebelum-revisi11.md`.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-55`, mesin tidak dijalankan):
- `periksa_rev11.py`: semua cocok. 3.783 sel `hasil.csv` lama dan 360 sel TB lama sama. `HPP` cocok 3 dari 3 bulan lewat dua cara (pemakaian × harga rata-rata; saldo pembuka + pembelian − saldo akhir). Akun neraca nol dan akun laba rugi = − laba kumulatif + `IDLE`, 3 dari 3.
- `hitung_tangan.py` diperbarui: pos laporan 123 dari 123; pos rinci 345 dari 345 sel; akun TB 366 dari 366 (122 akun × 3); 0 beda.

**Mutasi:** 26 baris. Ditambah dua: bahan kimia kolam tidak menjadi beban, dan bahan belanja pengunjung dinilai harga beli (keduanya mengubah `HPP`). Tidak ada yang diganti. `bukti_mutasi.py`: 26 dari 26 mengubah pos kunci; belum diuji dengan mesin. Semua `lama` terpasang tepat satu kali. `KAPITALISASI_BUNGA` dan batas utang kontraktor tidak bisa dimutasi di sini karena selalu nol.

**Nasib keraguan lama:** kelima keraguan utama tetap berlaku; tidak satu pun disentuh revisi 11.

**Keraguan baru:**
1. Akun `HPP` bernama "Beban pokok penjualan – per produk" tetapi hanya memuat bahan. Pembaca TB bisa mengira itu seluruh beban pokok. O.2 memberi peringatan.
2. `IDLE` masih tanpa akun lawan, jadi jumlah akun laba rugi TB belum sama dengan laba. Menunggu keputusan pemilik (REVISI-11b bagian 5).
3. Batas baru utang kontraktor (E5) hanya melihat tagihan bulan itu: di bulan tanpa tagihan utangnya menjadi nol walaupun hari bayarnya lebih dari sebulan. Laten di paket ini.
