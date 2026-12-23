# CATATAN PENULIS KEBIJAKAN OPS-48 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E5 identik (md5 atau cmp) dengan OPS-43. Paragraf lapis umum yang isinya sama diambil dari `OPS-43/tertutup/bagian_FN.md` lewat `buat_fn.py` (tiap penggantian harus kena tepat sekali); bagian A, B–E, O, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-48` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 363 dari 363 sel (semua sel mesin untuk pos itu); TB 120 akun × 3 = 360 sel, 0 beda; semua baris antara yang dihitung 1.656 sel, 0 beda. 32 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin.
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan final. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 138 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, atau rujukan K-nn yatim. Satu temuan "fungsi rumus" adalah potongan id input porsi garis lurus, bukan rumus.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang disesuaikan (†)
K-01, 03, 05, 07, 08, 40–45, 50, 52, 54–56, 58, 60–66, 71, 80–86, 90–96, 100–103. Yang khas paket ini: komisi OTA atas seluruh pendapatan neto kanal (K-41); PPN nol penuh (K-80 sampai K-82); revolver lunas lalu ditarik lagi (K-71); piutang tanpa pungutan (K-90); utang pungutan di liabilitas modal kerja (K-96); no-show di pendapatan lain-lain (K-100).

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **No-show berpotensi diakui dua kali.** `NOSHOW_TAGIH` = porsi × `PDPT_KOTOR` kamar, padahal malam no-show tetap di `TERJUAL` dan pendapatannya penuh. Tambahan pendapatan lain-lain 64,9, 47,0, dan 82,4 juta (194,3 juta tiga bulan). (Celah 5 CATATAN-PAKET.)
2. **Pungutan dianggap diterima tunai.** `PUNGUT` tidak masuk `IF_DASAR_PIUTANG`, padahal OTA dan korporat bertermin 30 dan 45 hari. Bila ikut termin, piutang Januari lebih tinggi sekitar 310 juta (150,6 × 30/31 + 113,2 × 45/31) dan kas lebih rendah sebesar itu; penarikan revolver Maret ikut berubah. (Celah 2.)
3. **Komisi OTA atas makanan, minuman, dan minibar.** `L1.8.KOMISI` memakai `PDPT_NETO` kanal penuh. Januari komisi 173,6 juta, sekitar 23 juta di antaranya atas layanan, padahal label lapis khusus "komisi kanal atas kamar". `ADR_BERSIH` mengurangkan seluruhnya dari pendapatan kamar. (Celah 6.)
4. **Uang muka tidak pernah mendahului penjualan.** `MUKA_TERIMA` = porsi × pendapatan **bulan yang sama**, lalu `GARIS_LURUS` sudah melepas ½ atau ⅓ di bulan itu. Label "bulan dari uang muka sampai tamu menginap" tidak cocok dengan perlakuan ini. Saldo pembuka 180 juta tidak pernah dilepas, jadi menjadi liabilitas abadi.
5. **Housekeeping dibayar dua jalur.** 18 orang LANGSUNG digaji bulanan, lalu **seluruh** jam orang kamar dibayar lagi dengan tarif harian (40,7, 30,5, 54,8 juta), padahal kebutuhan operator hanya 9,6, 7,4, dan 12,1 orang. `HC_HARIAN` tidak terkait dengan biaya.

Keraguan lain (lebih kecil):
- `ASET_KONTRAK` ditambahkan di atas piutang tanpa mengurangi dasar tagihan (berlaku untuk semua paket E5).
- `SALDO_DEPOSIT` tidak pernah bergerak (celah 4). Mutasi pada `DEPOSIT_KEMBALI` tidak akan terlihat sebagai beda saldo selama pasangannya ikut berubah.
- Listrik kamar dihitung lewat kWh per kamar **dan** lewat tarif pool per jam alat (10 jam alat per kamar = Rp15.000 per malam); pemisahannya bergantung pada isian. Hal yang sama untuk air (0,6 m³ per kamar dan Rp1.000 per malam di pool 5) dan suku cadang terhadap pool 6.
- Restoran dan banquet tidak memikul upah maupun overhead, jadi beban pokok dan margin per lini terlalu bagus dan beban pokok kamar terlalu berat. Jumlahnya benar.
- Okupansi total dan basis pool air menjumlah malam dan sesi (celah 9).
- PPN masukan yang tidak dapat dikreditkan hilang dari model (celah 8); harga bahan dan beban perlu diisi termasuk PPN bila ingin biayanya penuh.
- Pajak daerah dan service charge tidak dikenakan atas restoran, banquet, dan minibar (celah 1); pajak dihitung atas harga sebelum service charge. Perlakuan pajak daerah tidak saya periksa ke peraturan.
- `F_LAIN` mencampur pendapatan bersih (minibar dan laundry) dan pendapatan lain-lain (no-show), jadi tidak menyambung ke satu baris laporan.
- Margin makanan dan minuman serta food cost tidak memuat gas dapur, padahal beban pokok layanan memuatnya.

## Catatan atas CATATAN-PAKET (tidak diubah)
- Celah 7 (bagi nol pada jam orang per kamar) sudah tidak berlaku: registry kini menjaga pembagi `KAMAR_PER_ATTENDANT`; tipe yang kosong menghasilkan nol jam orang.
- Basis upah, tujuan aset, tujuan sewa, dan jenis fasilitas ditulis dua kali (atribut `anggota.csv` dan `isian.csv`), nilainya sama.

## Mutasi yang hanya tertangkap sebagian kunci
- "upah langsung dibagi menurut jam alat": hanya kunci rinci (`UPAH_T`, `HPP_T`).
- "kapasitas memakai hari kalender tanpa hari tutup" dan "faktor serap tanpa okupansi normal": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap karena hanya memindahkan angka antara overhead tipe dan beban menganggur.
- "utang pungutan tidak masuk liabilitas modal kerja", "dasar tagihan tidak dikurangi pembayaran di muka yang diperhitungkan", "no-show ditagih tidak masuk pendapatan lain", dan "beban kapasitas menganggur tidak masuk beban pokok": laporan dan TB, tidak menyentuh pos rinci.

## Cabang tak teruji (masukan ini)
- Minimum tagihan; klaim; permintaan melebihi kapasitas pada ruang pertemuan (pada kamar **teruji**, Maret); pembelian terpotong nol; harga USD.
- Basis upah BORONG dan tarif borongan layanan; energi langsung ruang pertemuan; bahan ruang pertemuan; pool tanpa basis; unit per attendant kosong.
- Porsi no-show ditagih lebih besar dari porsi jaminan (deposit kembali negatif).
- Tarif dan intensitas pada sel yang sengaja kosong (ruang × OTA, banquet OTA).
- Porsi penjualan internal, sewa garis lurus, insentif, properti investasi, blok konsesi, blok konten.
- Revolver: pelunasan penuh (Januari) dan penarikan (Maret) **teruji**; pelunasan sebagian dan batas plafon tidak.
- Seluruh jalur PPN (keluaran, masukan, setoran, saldo): bernilai nol. Mutasi rumus PPN tidak akan tertangkap di paket ini.
- Utang PPh dan pajak tangguhan negatif; lantai nol PPh; rugi fiskal awal; beban pajak kini negatif; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; uang muka dan pengiriman lapis umum; jumlah orang khusus; aset yang umurnya habis dalam horizon; laba pelepasan (yang teruji **rugi**).
- Semua input skenario L1.17 kosong. Empat baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 4 (uang muka atas penjualan bulan yang sama dan saldo pembuka yang tidak pernah dilepas), keraguan 5 (housekeeping dibayar lewat gaji dan jam harian), aset kontrak di atas piutang (sudah dicatat di OPS-40 dan OPS-43), kemungkinan listrik dan air kamar terhitung di dua jalur, serta `F_LAIN` yang mencampur dua baris laporan.

## Berkas
`bagian_A.md`, `bagian_BE.md`, `bagian_FN.md` (dari `buat_fn.py`), `bagian_OP.md` digabung oleh `gabung.py` menjadi `../KEBIJAKAN.md`; `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 11
Jenis `tb`: angka laporan tetap; `L2.E5.BIAYA_BAHAN_T` dan `L2.E5.BIAYA_BAHAN_Q` kini berakun `HPP`.

- **Kebijakan:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, keduanya nol) dan O.2 (pengantar, hubungan kontrol, `HPP`, `KAPITALISASI_BUNGA`, `IDLE`, `BUNGA_BANK`). K-24 tidak disentuh: kalimatnya hanya tentang satuan bahan dan tidak menyebut akun.
- **Rakitan:** `buat_fn.py` dulu membaca `OPS-43/tertutup/bagian_FN.md`. Bahan itu dibekukan ke `sumber_OPS-43_bagian_FN.md` dan perakit kini hanya membaca folder ini. Sebelum disunting: hasil `buat_fn.py` sama byte demi byte dengan `bagian_FN.md`, dan gabungan cara `gabung.py` sama dengan `KEBIJAKAN.md`. Yang disunting: `bagian_BE.md` (K-17) dan `bagian_OP.md` (O.2). Paket lain ada yang membaca potongan paket ini; versi lamanya disimpan sebagai `bagian_BE-sebelum-revisi11.md`, `bagian_OP-sebelum-revisi11.md`, dan `KEBIJAKAN-sebelum-revisi11.md`. `bagian_A.md` dan `bagian_FN.md` tidak berubah.
- **Mutasi:** satu mutasi baru atas `L2.E5.BIAYA_BAHAN_Q` (harga beli menggantikan harga rata-rata; berbeda di Februari dan Maret). Jumlah 25; yang lama semuanya masih terpasang.
- **Pemeriksaan** (`periksa_rev11.py`): 3.876 sel `hasil.csv` dan 360 sel TB lama sama; akun `HPP` 3 dari 3 bulan lewat dua jalan; hubungan kontrol cocok. `hitung_tangan.py` (kini memuat akun `HPP`): laporan 123 dari 123, rinci 363 dari 363, TB 366 dari 366. `bukti_mutasi.py`: 25 dari 25. Mandor tetap perlu menguji mutasi dengan mesin.
- `POS-RINCI.csv` tidak berubah; semua id masih dihitung mesin.

Keraguan baru:
1. Nama akun `HPP` ("Beban pokok penjualan – per produk") menyesatkan di paket E5: isinya hanya bahan, jauh di bawah beban pokok laporan. Nama seperti "pemakaian bahan" lebih tepat; perlu keputusan pemilik.
2. `IDLE` tetap mencatat ulang biaya yang sudah ada di akun sifat, sehingga TB laba rugi berbeda dari laba sebesar saldonya. Menunggu keputusan akun lawan (REVISI-11b bagian 5).

Cabang tak teruji: batas utang kontraktor dan bunga dikapitalisasi (tidak ada konsesi).
