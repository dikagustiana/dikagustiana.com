# CATATAN PENULIS KEBIJAKAN OPS-52 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md. Status: usulan.

## Dasar dan pemeriksaan sendiri
- Saat ditulis pertama kali, registry L1, L2-E8, dan L2-IF identik (`cmp`) dengan OPS-50. Bagian A dan F–N disusun dari teks OPS-50 waktu itu (dibekukan di `dasar_AFN.md`) dengan K-nn yang diganti lewat `ganti_AFN.md`. Bagian B–E, O, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor sesudah revisi 10 `/tmp/s7/f/OPS-52` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 798 dari 798 sel; TB 103 akun × 3 = 309 sel, 0 beda (8 akun bernilai nol tidak punya baris di hitung tangan); semua baris yang dihitung 2.664 sel, 0 beda.
- Batas bukti: skrip itu ditulis pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan ditulis. Untuk revisi 10 kalimat dan skrip disesuaikan bersamaan sesudah membaca rumus baru. Lapis umumnya disalin dari skrip OPS-50. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 89 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, fungsi rumus, atau rujukan K-nn yatim.
- `bukti_mutasi.py`: 30 dari 30 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang diubah
Tanda † diberikan otomatis oleh `bangun_kebijakan.py` bila teksnya berbeda dari kerangka penyiap: 49 dari 56 nomor. Yang tidak berubah: K-03, 04, 67, 70, 72, 86, 87. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-41, K-44, K-52 (jam pengganti dihitung), K-56, K-58, K-65, K-66 (rekrutmen masuk overhead tunai), K-80 dan K-90 (dasar tagihan), K-81, K-82/84/85/95/96/102 (saldo bertanda), K-94, K-101, K-103 (kapitalisasi di investasi).

## Blok shift dan tarif pool
Engine E8 tidak punya blok shift. Tarif pool pemeliharaan alat, kendaraan, dan utilitas ketiganya diisi dan teruji.

## Butir RUMUS-DICURIGAI 1, 2, 5
Tabel dampak sebelum revisi dihapus dari catatan ini. Butir 1 dan 2 sudah diperbaiki di revisi registry 10; perubahan nyatanya tercatat di `kerja/REVISI-10.md` bagian 3 dan sama dengan perkiraan tabel lama. Butir 5: isian sisa masa sudah tersedia, tetapi kosong di masukan ini, jadi angkanya tetap. Lihat bagian "Revisi 10".

## Keraguan atas rumus (urut penting)
1. **Lembur tertagih tidak menjadi pendapatan.** `JAM_LEMBUR_TERTAGIH` (1.200 / 1.000 / 1.450 jam) hanya mengisi memo. Pada pendapatan rata-rata per jam tertagih nilainya sekitar 48 / 44 / 59 juta per bulan, sedangkan biaya lembur LANGSUNG 5% (sekitar 121 / 121 / 123 juta) tetap dibebankan. (Celah 3 CATATAN-PAKET.)
2. **Jam lembur dibayar menjadi beban tenaga menganggur.** `JAM_LEMBUR` menambah penyebut `TERSERAP_PCT` tanpa menambah jam dibutuhkan. `BENCH` 58,1 / 148,5 / 66,8 juta; tanpa jam lembur di penyebut 11,7 / 106,2 / 14,3 juta. Jumlah beban pokok tidak berubah, hanya pembagian lini lawan menganggur. (Celah 3.)
3. **Faktor serap tidak pernah di bawah 1.** `HC_PENGGANTI` diturunkan dari kebutuhan, jadi `UTIL_TOTAL` pengganti selalu 1 dan `UTIL_PENENTU` ≥ 1. Di masukan ini tenaga tetap sendiri juga di atas utilisasi normal 0,90, jadi angkanya belum salah; ia salah begitu utilisasi tenaga tetap turun di bawah 0,90. (Celah 2.)
4. **Penyusutan kantor cabang sewa dan seluruh kendaraan dibagi menurut jam alat.** `ALOKASI` pool 3 memakai jam peralatan pos yang dijumlah lurus dengan jam kendaraan, sehingga satpam menyerap 94% pool (54,0 dari 57,3 juta di Februari); tenaga administrasi dan promotor penjualan nol. Hanya memengaruhi beban pokok per lini.
5. **Kapasitas tenaga tetap tidak memakai jam per shift lini.** `JAM_TERSEDIA` = 8 jam × hari hadir, sedangkan `JAM_ORANG_BULAN` = jam per shift × shift per bulan per lini (pengemudi 9 jam). Keselarasannya bergantung pada isian. (Celah 4.)

Keraguan lain (lebih kecil):
- Upah harian pengganti ikut dikalikan `TERSERAP_PCT`, walau jam pengganti terpakai penuh; sebagian upahnya jatuh ke beban menganggur.
- Satu tarif upah rata-rata per jam untuk semua lini dan kedua peran (`UPAH_PRODUK`).
- `HC_DASAR` tidak terkait `KELUAR_ORANG` dan `PENAMBAHAN_ORANG`; di masukan ini penambahan Maret 10 orang, sedangkan HC naik 8.
- Biaya rekrutmen hilang bila tidak ada tenaga baru diterima walau ada kandidat (`JIKA(DITERIMA_ORANG …, NOL)`): penjaga pembagi mengubah galat menjadi biaya nol yang diam.
- `CEK_FEE` membandingkan dua dasar yang berbeda, jadi tidak pernah nol (celah 5).
- PPN keluaran atas seluruh tagihan; untuk jasa tenaga kerja, dasar pengenaan bisa berbeda (hanya atas imbalan jasa). Rumus hanya punya `PORSI_KENA_PPN` per klien. Ini keputusan pajak pemilik, belum saya periksa ke peraturan.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- **Hanya kunci rinci:** "bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang" (`OVH_GERAK`, `OVH_PRODUK`, `HPP`), "utang gaji dan BPJS tenaga langsung tanpa utang BPJS", dan "selisih hari kas memakai hari setor BPJS" (keduanya baris memo).
- **Akun TB dan kunci rinci, tanpa pos laporan:** "jam tersedia memakai hari kalender" dan "porsi kapasitas terserap tanpa lembur" (K8_BENCH).
- **Laporan dan TB, tanpa pos rinci:** "kapitalisasi pengembangan masuk dasar PPN masukan", "amortisasi pengembangan tidak masuk beban pokok", "uang muka kontrak diterima tidak masuk dasar PPN", dan "utang gaji tenaga langsung dicatat dua kali lewat engine".

## Cabang tak teruji (masukan ini)
- Faktor serap di bawah 1 dan beban kapasitas menganggur (`IDLE` nol di ketiga bulan); peran penentu tenaga tetap; porsi terserap terpotong 1.
- Uang muka kontrak yang tersisa ke bulan berikut, saldo pembuka liabilitas kontrak, dan pengakuan yang dibatasi pendapatan (`MIN` selalu memilih uang muka); dasar tagihan negatif.
- Sisa masa saldo pembuka aset pengembangan terisi; saldo pembuka uang muka kontrak terhadap PPN; porsi tagih ulang perjalanan menurut unit ditagih.
- Diskon kontrak; perjalanan dinas dan penagihan ulangnya; subkontraktor; porsi ulang, mutu, dan tunggu; order ditolak; lembur tenaga pengganti.
- Penjaga pembagi: lini × klien tanpa posisi, lini tanpa tenaga baru diterima, dan semua pembagi lain.
- Porsi kena PPN di bawah 1; PPN lebih bayar; lantai nol PPh. PPh lebih bayar (Februari, Maret) **teruji**.
- Pembelian terpotong nol: jumlah dibeli positif di ketiga bulan.
- Skenario L1.17; valas; penjualan internal; pengiriman; listing; uang muka pelanggan lapis umum; talangan; PPh final; derivatif; kas dibatasi; jumlah orang khusus.
- Masa amortisasi berubah antarbulan, habis dalam horizon, atau kosong; aset habis umur; rugi pelepasan; pencairan pinjaman; revolver menyentuh plafon atau lunas penuh. Pelunasan sebagian (Januari) dan penarikan **teruji**.
- Baris AKTUAL dan CEK yang merujuknya.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 4 (penyusutan kantor cabang dan kendaraan mengikuti jam alat yang dijumlah lurus), upah pengganti ikut dikalikan porsi terserap, dan biaya rekrutmen yang hilang diam-diam bila tenaga baru diterima nol. Celah 1 CATATAN-PAKET (pembagi tanpa penjaga di `FILL_RATE` dan `BIAYA_REKRUT_ORANG`) sudah tertutup oleh penjaga pembagi di registry sekarang.

## Berkas
`bangun_kebijakan.py` menyusun `../KEBIJAKAN.md` dari `kepala.md`, `bagian_BE.md`, `ganti_AFN.md`, `bagian_OP.md`, dan `dasar_AFN.md`; ia tidak lagi membaca paket lain. Lainnya: `hitung_tangan.py`, `periksa_penulis.py`, `bukti_mutasi.py`, `MUTASI.csv`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 10 (22 Des 2026)
- **K-nn yang berubah:** K-02, K-15, K-19, K-28, K-34 (dihapus; nomornya tidak dipakai lagi), K-56, K-80, K-90 (penegasan saja), K-96, K-103; bagian O.1, O.2, O.3; bagian P (b).
- **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L3.OPS52.UTANG_GAJI_BPJS`; ditambah `L3.OPS52.SELISIH_HARI_KAS`. Jumlah 40.
- **Mutasi:** `L2.E8.UTANG_GAJI` dibuang; `L2.E8.POOL_SDM_TL` ditulis ulang untuk rumus baru; enam baru: `IF_DASAR_PPN`, `IF_LIAB_OPS_LAIN`, `KAPITAL_STAF`, `PENGEMBANGAN_AWAL_LEPAS`, `UTANG_GAJI_BPJS`, `SELISIH_HARI_KAS`. Jumlah 30.
- **Tidak bisa dimutasi di paket ini:** `PDPT_TAGIH_DINAS` (biaya perjalanan nol, jadi tidak ada angka yang berubah). Perubahan akun penampung `BIAYA_BAHAN` ke K8_HPP bukan rumus; isinya terjaga lewat mutasi harga rata-rata dan pemakaian seragam.
- **Pemeriksaan:** hasil di bagian pertama catatan ini. Selain itu, jumlah akun laba rugi TB ditambah laba bersih laporan kumulatif dikurangi saldo K8_BENCH = 0 di ketiga bulan, dan jumlah akun neraca TB = 0. Kalimat O.2 tentang selisih TB lawan laba laporan sekarang bertumpu pada hitungan itu.

Keraguan baru atas rumus sesudah revisi:
1. **Uang muka dianggap di luar PPN.** `IF_DASAR_PPN` mengenakan 11% di atas `UM_KONTRAK_TERIMA`. Bila 120 juta di kontrak sudah termasuk PPN, dasarnya 108,1 juta dan PPN-nya 11,9 juta, bukan 13,2 juta. Label isian tidak menyebut yang mana.
2. **Saldo pembuka aset pengembangan tetap 60 juta selamanya** selama `SISA_MASA_PENGEMBANGAN` kosong. Dengan andaian 36 bulan, beban kurang 1,667 juta per bulan.
3. `PENGEMBANGAN_AWAL_LEPAS` dan `PENGEMBANGAN_AWAL_SISA` tercantum di `POS-SALDO.csv` seolah butuh saldo pembuka, padahal di bulan pertama rumus mengambil `SALDO_PENGEMBANGAN`; isian di sana diabaikan.
4. `SELISIH_HARI_KAS` tidak menghitung hari pekerjaan belum ditagih (3 sampai 5 hari), jadi jeda antara bayar gaji dan terima kas lebih pendek daripada sebenarnya. Hanya memo.
