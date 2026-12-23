# CATATAN PENULIS KEBIJAKAN OPS-63 (tertutup; boleh memuat potongan rumus)

Diperbarui 22 Des 2026 sesudah revisi registry 10; ringkasannya di bagian "Revisi 10" di akhir. Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md. Status: usulan.

## Dasar dan pemeriksaan sendiri
- `cmp`: registry L1, L2-E8, dan BP-SKEMA identik dengan OPS-50 dan OPS-52; L2-E7 identik dengan OPS-46, PRD-47, PRD-60 (diperiksa sebelum revisi 10). **L2-IF dan akun TB usulan berbeda** (dua engine), jadi K-nn yang membaca antarmuka ditulis ulang: K-40, 41, 44, 58, 66, 80, 81, 90, 91, 94, 95, 96, 100.
- `dasar_AFN.md` = salinan sekali dari OPS-52 (tidak dibaca ulang dari sana); 42 K-nn-nya diganti lewat `ganti_AFN.md`, 14 dipakai dengan penggantian istilah saja.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-63` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 291 dari 291 sel; TB 129 akun × 3 = 387 sel, 0 beda (9 akun bernilai nol tidak punya baris di hitung tangan); semua baris yang dihitung 1.804 sel, 0 beda.
- Batas bukti: skrip ditulis pihak yang membaca rumus dan selesai **sebelum** kalimat kebijakan ditulis; lapis umumnya disalin dari skrip OPS-52. Kecocokan membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 252 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, fungsi rumus, atau rujukan K-nn yatim.
- `bukti_mutasi.py`: 33 dari 33 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang diubah
† otomatis bila teks berbeda dari kerangka penyiap: 49 dari 56. Tidak berubah: K-03, 04, 67, 70, 72, 86, 87. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-41 (komisi atas pendapatan sebelum eliminasi), K-52, K-56, K-58, K-65, K-66, K-80 (dua cara uang muka), K-81 dan K-91 (pembelian bersih), K-82/84/85/95/96/102 (saldo bertanda), K-90 (dua dasar piutang), K-94, K-101, K-103.

## Blok shift dan tarif pool
Kedua engine tidak punya blok shift. Tarif pool mengikuti kegiatan diisi di keenam pool yang mendukungnya (E8: pemeliharaan, kendaraan, utilitas; E7: utilitas, pemeliharaan, uji mutu) dan teruji.

## Butir RUMUS-DICURIGAI 1, 2, 5 di paket ini
Butir 1 dan 2 **sudah diperbaiki** di registry (revisi 10). Butir 5 mendapat isian sisa masa, tetapi isiannya kosong di sini, jadi angkanya tetap: saldo pembuka 400 juta tidak diamortisasi. Dengan andaian sisa masa 36 bulan, beban bertambah 11,111 juta per bulan (tidak ada sisa masa di masukan).

## Keraguan atas rumus (urut penting, di luar butir 5)
1. **Tim proyek yang menganggur masuk biaya kontrak dan mempercepat pendapatan.** `L2.E7.UPAH_PROYEK` membebankan seluruh `BIAYA_SDM[LANGSUNG] × 0,35` menurut jam orang, tanpa padanan `L2.E8.BENCH`. 35% dari 130 orang = 45,5 orang, sedangkan `HC_LAPANGAN` 29,3 / 24,0 / 28,2 orang. Jadi sekitar 36% / 47% / 38% dari ±1,0 miliar per bulan adalah waktu tidak terpakai (sebelum cuti dan lembur) yang ikut `BIAYA_KUM`, `EAC`, dan `POC_KUM`. Persentase penyelesaian berbasis biaya seharusnya tidak memuat biaya yang tidak menggambarkan kemajuan.
2. **Layanan terkelola diakui menurut biaya, bukan menurut bulan terlayani.** Kontrak 20 × 350 juta, tetapi `PDPT_POC` 635,8 / 551,9 / 344,5 juta. Catatan registry `L3.OPS63.UM_E7` dan `FSLI_12` menyebut "diakui bulanan sesuai bulan terlayani". Selisih dari garis lurus: +285,8 / +201,9 / −5,5 juta, tertahan sebagai aset kontrak (482,2 juta di akhir Maret).
3. **Harga subkontraktor internal diisi tangan.** Tidak ada baris yang menautkan `L2.E7.HARGA_SUBKON` ke penjualan internal E8 (celah 1 CATATAN-PAKET). Bila salah satu berubah, eliminasi `L1.15.HPP` menghapus angka yang tidak sama.
4. **Eliminasi tidak sampai ke pekerjaan belum ditagih dan komisi.** `L2.E8.IF_ASET_OPS_LAIN` memuat `ASET_BELUM_TAGIH` penuh; 10%-nya (149,8 / 118,5 / 159,0 juta) adalah tagihan kepada proyek sendiri. Pembelian internal dibuang penuh dari `UTANG_BAHAN`, jadi aset itu tidak punya lawan dan ditutup kas. Komisi 1% juga dihitung atas penjualan internal (3,9 / 2,8 / 4,1 juta). Jam internal masuk biaya proyek pada tarif jual, sehingga laba internal ikut `EAC` dan `POC_KUM`.
5. **Upah tenaga lepas konsultasi 35% dipikul proyek** (20,5 / 19,4 / 22,6 juta), karena porsi bersama dikenakan pada seluruh `BIAYA_SDM[LANGSUNG]`. Sudah dikenal (OPS-49 no. 2).
6. **Akun biaya perbaikan garansi: SELESAI di revisi 10.** Jumlah akun neraca di TB sekarang nol di ketiga bulan.

Keraguan lain (lebih kecil):
- Porsi agen perangkat dan lisensi hanya neto: piutang, utang, dan PPN bruto tidak tercatat (celah 3 CATATAN-PAKET).
- `ULANG_PCT` perangkat 2% ikut menambah unit barang di `PAKAI`: jam perbaikan dibaca sebagai barang yang dipakai lagi.
- `POOL_LISENSI` dialokasi menurut `VOL_KERJA_P` yang mencampur jam dan unit; ±97% jatuh ke jam konsultasi.
- Pool penyusutan (termasuk sewa ruang proyek) dibagi 65/35 ke kedua engine; ruang bernama proyek 65% dipikul konsultasi.
- `BAC_KUM` memuat VO penuh, `NILAI_EFEKTIF` hanya 80%: margin proyek Maret turun karena VO yang belum sah.
- Akun pendapatan proyek jasa TI bernama "jasa konstruksi".

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- **TB dan rinci, tanpa pos laporan:** "jam menunggu klien tidak memakan kapasitas" dan "faktor serap konsultan tanpa batas atas 1" (jumlah beban pokok tetap, hanya pembagian lini lawan menganggur).
- **Laporan dan TB, tanpa pos rinci:** "penjualan internal tetap menjadi dasar piutang", "amortisasi pengembangan tidak masuk beban pokok", "penjualan internal tidak dieliminasi dari beban pokok", "utang usaha tanpa pengurangan pembelian internal", "PPN masukan atas pembelian internal ikut dikreditkan", "dasar PPN proyek tanpa uang muka diterima", "utang gaji langsung dicatat lagi di liabilitas engine", "perjalanan untuk pekerjaan tanpa tagihan ikut ditagih ulang".
- Dua mutasi VO dan mutasi overhead keterlambatan hanya hidup di Maret; mutasi order ditolak juga hanya Maret.

## Cabang tak teruji (masukan ini)
- **E8:** uang muka tersisa ke bulan berikut dan pengakuan yang dibatasi pendapatan (`MIN` selalu memilih uang muka); dasar tagihan negatif; utilisasi di atas 1 dan porsi terserap terpotong 1; peran penentu selain menengah; harga valas; porsi internal di kanal lain; pembelian terpotong nol; pool tanpa basis; amortisasi saldo pembuka pengembangan (sisa masa kosong).
- **E7:** nilai kontrak dari RAB (markup, potongan negosiasi) dan **aturan kuncinya** (revisi 10); harga VO kosong; VO negatif; kerugian kontrak; liabilitas kontrak pada akhir bulan (hanya saldo pembuka yang teruji); batas saldo uang muka pada pelunasan; retensi ditagih; basis upah JAM dan BORONG; kapitalisasi pengembangan dan akun lawannya (nol); biaya engine lain; porsi internal E7; progres di atas 1; lebih dari satu sumber daya.
- **Antar-engine:** penjualan internal yang tidak sama dengan biaya pembeli; porsi bersama yang tidak berjumlah 1.
- **Lapis umum:** pelunasan revolver, plafon habis, dan bunga revolver (saldo baru ada di akhir Maret); PPN lebih bayar; lantai nol PPh; rugi fiskal; pajak tangguhan negatif; pencairan pinjaman; setoran modal; uang muka pelanggan lapis umum; talangan; valas; derivatif; kas dibatasi; PPh final; skenario L1.17; porsi kena PPN di bawah 1; jumlah orang khusus; aset habis umur; rugi pelepasan. PPh lebih bayar (Maret) dan beban pajak kini negatif (Februari) **teruji**.
- Baris AKTUAL dan CEK yang merujuknya.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 1 (tidak ada beban tenaga menganggur di E7), keraguan 2 (langganan diakui menurut biaya), dan bagian pekerjaan belum ditagih dan komisi internal di keraguan 4.

## Berkas
`bangun_kebijakan.py` menyusun `../KEBIJAKAN.md` dari `kepala.md`, `dasar_AFN.md`, `ganti_AFN.md`, `bagian_BE.md`, `bagian_OP.md`, dan membandingkan dengan `KEBIJAKAN-kerangka-asli.md` untuk tanda †. Lainnya: `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `MUTASI.csv`. (`dampak_curiga.py` dihapus: andaiannya sudah menjadi rumus.)

## Revisi 10
- **K-nn yang aturannya berubah:** K-15, K-19 (butir 6 dan 7), K-34 (dihapus), K-80, K-96, K-142, K-144. **Bertambah tanpa mengubah angka:** K-28, K-111 (dan pembuka B.2), K-119. **Hanya kalimat atau contoh:** K-02, K-56, K-71, K-83. Bagian O.1, O.2, dan P(b) ikut. Daftar untuk penyusun kunci: `../REVISI-10-KEBIJAKAN.md`.
- **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`.
- **Mutasi:** satu diganti (utang gaji tenaga jasa), satu disesuaikan potongannya (`KAPITAL_PENGEMBANGAN`), tujuh baru: `IF_LIAB_OPS_LAIN`, `IF_DASAR_PPN`, `PDPT_TAGIH_DINAS`, `KAPITAL_SDM_TL`, `PENGEMBANGAN_AWAL_LEPAS`, `BIAYA_BAHAN` (E8), `NILAI_KONTRAK_AWAL` (E7). Jumlah 33. Mutasi E7 itu hanya menguji cabang nilai langsung; kunci bulan berlaku tidak dapat diuji dengan masukan ini. `KAPITAL_SDM_TL` dan `KAPITAL_STAF` E7 bernilai nol, jadi tidak bermutasi.
- **Pemeriksaan:** hitung tangan lawan `/tmp/s7/f/OPS-63` sesudah revisi: laporan 123 dari 123, TB 387 dari 387, rinci 291 dari 291. Akun laba rugi TB + laba bersih kumulatif = K8_BENCH + IDLE, dan jumlah akun neraca nol, di ketiga bulan.
- **Batas bukti:** saya sudah membaca rumus baru sebelum menulis kalimatnya.

Keraguan baru atau yang masih terbuka sesudah revisi:
1. **Porsi internal memotong PPN uang muka.** `IF_DASAR_PPN` mengalikan `UM_KONTRAK_TERIMA` dengan (1 − 10%), padahal uang muka itu tagihan ke pelanggan luar. Bila memang seluruhnya dari luar, PPN keluaran kurang 6,6 juta (Januari) dan 4,4 juta (Maret).
2. **Celah kas penjualan internal masih ada** (keraguan 4): `ASET_BELUM_TAGIH` dan `DIAKUI_DARI_MUKA` tidak dikurangi porsi internal, sedangkan pendapatan dan pembelian dikurangi. Penyusun kunci menghitungnya 159,0 juta kas lebih rendah selama tiga bulan (CATATAN-PENYUSUN C.1, sebelum revisi); rumus yang membentuknya tidak diubah revisi 10.
3. **Kunci nilai kontrak bergantung pada saldo pembuka buku pesanan.** Di `KONTRAK_BERLAKU`, kontrak dari anggaran yang ditandatangani sebelum horizon tetapi `BUKU_PESANAN` pembukanya kosong tidak pernah terkunci. Tidak hidup di sini.

## Revisi 11 (kalimat saja)

**K-nn yang berubah:** K-131 dan K-133 (R-a22); K-114 dan K-137 hanya kalimat. O.1 dan O.2 baris `IDLE`, P(b) jumlah jam orang proyek. K-31 dan K-37 milik konsultasi dan tidak berubah.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN.md yang ada. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Naskah lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan.** `periksa_rev11.py`: 6.654 sel lama, 0 hilang, 0 beda; 3 sel baru (`SDM_TANPA_JAM`), nol. Beban menganggur proyek per bulan dan akun `IDLE` kumulatif kedua engine: 6 dari 6. Jumlah akun neraca nol dan sisa akun laba rugi = `K8_BENCH` + `IDLE` di ketiga bulan. Kalimat lawan rumus registry pada angka coba-coba, termasuk jam orang nol: 9 dari 9; mesin tidak dijalankan untuk cabang itu. `hitung_tangan.py` (K-131 diperbarui): laporan 123 dari 123, TB 387 dari 387, rinci 291 dari 291. `periksa_penulis.py` lulus.

**Mutasi:** 33 lama masih terpasang tepat sekali. Ditambah satu: "tenaga langsung masuk beban menganggur walau ada jam orang". `bukti_mutasi.py`: 34 dari 34 mengubah pos kunci menurut hitung tangan. Uji dengan mesin bagian mandor.

**Keraguan baru.**
1. Ambangnya tajam. Satu jam orang saja sudah memindahkan seluruh biaya tenaga langsung ke kontrak, sedangkan nol jam memindahkannya seluruhnya ke beban menganggur. Bulan dengan sedikit jam tetap membebani kontrak dengan waktu yang tidak terpakai dan ikut menaikkan persentase penyelesaian.
2. Bila cabang ini hidup, biaya tenaga itu tercatat dua kali di TB (akun gaji dan `IDLE`), seperti isi `IDLE` yang lain, sehingga sisa TB laba rugi membesar. Menunggu keputusan pemilik soal akun lawan.
3. Perbaikan ini tidak menyentuh keraguan 1 di atas: waktu tim proyek yang menganggur tetap masuk biaya kontrak selama masih ada jam orang.
