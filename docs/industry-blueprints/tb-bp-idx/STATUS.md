# STATUS TB-BP (56 lama + 24 baru = 80 paket)

Diperbarui 22 Des 2026, titik simpan "Fase 7 kerja 11". Semua berstatus USULAN; data REKAAN. Angka dampak dalam juta rupiah (jt), urut Januari / Februari / Maret.

## Keadaan
| Bukti | Hasil |
|---|---|
| Bangun registry (`alat/bangun_semua.sh`) | 80 paket, 0 gagal; dua kali bangun md5 sama (b90b544c) |
| Revisi rumus di kerja 11 | dua tahap; 74 paket ditinjau ulang satu kali, 6 paket tidak kena |
| Kebijakan yang disesuaikan | 74 paket |
| Kunci yang diperbarui | 58 paket: 16 dihitung ulang seluruhnya, 42 hanya baris akun TB atau satu pos rinci |
| Penerimaan ulang oleh mandor | 74 dari 74 paket: 58 dengan kunci baru, 16 dengan kunci yang tetap |
| Pos laporan dan akun yang cocok dengan kunci, 80 paket | 35.235 dari 35.304 |
| Sel rinci yang cocok dengan kunci | 39.055 dari 39.060 |
| Uji mutasi (rumus sengaja dirusak, kunci harus menangkapnya) | 1.927 tertangkap dari 1.927 di 73 paket; PRD-03 tidak punya `MUTASI.csv`, dan uji mutasi lamanya (`uji_mutasi.csv`) tidak diulang di kerja 11 |
| Neraca dan kas | menutup di semua paket dan bulan, di mesin dan di kunci |
| Workbook tiga laporan lawan mesin | 89 workbook diuji, 0 galat rumus, 259.755 sel cocok dari 259.755 |

Pos yang tidak cocok: 69 pos. 60 di antaranya akun bernilai nol yang tidak dikeluarkan mesin, di 11 paket: OPS-28 (3), OPS-33 (6), OPS-42 (9), OPS-44 (9), OPS-49 (6), OPS-52 (6), OPS-69 (3), OPS-73 (3), OPS-74 (3), OPS-76 (9), PRD-60 (3). Sisanya 9 beda penyajian lama: OPS-64 (3, akun beban pendukung), PRD-07 (4, pajak lebih bayar di Februari), PRD-72 (2, akun potongan). Tidak ada selisih baru akibat kerja 11. Di kerja 10 ada 84 pos. Tiga beda lama OPS-40 hilang karena kebijakan kini mendefinisikan akun `HPP` dan kuncinya dihitung ulang menurut definisi itu.

Lima sel rinci yang tidak cocok semuanya lama, di pos upah variabel: PRD-02 (1), PRD-12 (1), PRD-18 (2), PRD-22 (1). Kunci memasukkan biaya shift tambahan ke pos itu, mesin menambahkannya di baris antarmuka; pos laporannya cocok.

Arti kerja 11 untuk angka: laporan berubah di 16 paket (OPS-32, 37, 38, 39, 42, 44, 62, 68, 70, 75, 79; PRD-13, 59, 66, 77, 80). Susunan akun TB berubah di 50 paket. Data rekaan berubah di PRD-59, 77, dan 80.

## Batas bukti
- Kunci membuktikan mesin menghitung sesuai kebijakan tertulis, bukan bahwa rumusnya benar secara akuntansi. Rumus yang masih dicurigai ada di C10 dan C11.
- Kunci 16 paket tidak dihitung ulang karena angkanya tidak berubah (OPS-27, 28, 29, 30, 31, 34, 35, 36, 41, 46, 63, 67, 69, 73; PRD-03, 60). Cabang rumus baru di paket itu tidak teruji.
- Di 42 paket hanya baris akun TB atau satu pos rinci yang diperbarui; baris lain tetap kunci lama.
- Kebijakan memuat sebagian angka hasil mesin, dan penyusun kunci memakai skrip hitung pendahulunya. Kemandirian kunci tidak mutlak.
- Yang diuji hanya 3 bulan data rekaan berstatus rencana. Bulan aktual dengan varians, dan cabang yang tidak terpakai di masukan, belum teruji.
- Jumlah akun laba rugi di TB kini sama dengan laba, kecuali sebesar akun reklasifikasi yang masih tanpa akun lawan (B15). Cek TB di mesin tidak menangkap selisih itu.
- Belum ada uji dengan data nyata.

## Yang belum
1. Jawaban pemilik atas daftar di bawah. Yang paling perlu: B15, C10, dan C11.
2. Rumus yang dicurigai masih salah dari kerja 11 (`kerja/TEMUAN-KERJA-11.md` bagian 1).
3. Penggabungan 151 temuan rumus dan temuan kerja 11 ke satu daftar. Banyak yang masih klaim penulis.
4. Sisa registry, antara lain 63 pembagian uang tanpa pos sisa dan baris kemasan PRD-14, 21, 23 yang belum diisi data.
5. Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node di luar PRD-03.
6. Uji data nyata, dikerjakan pemilik di repo. Panduan dan templatnya di `datanyata/`.

## Keputusan pemilik
Pemilik belum memutuskan apa pun; kerja 10 dan 11 berjalan atas perintah "lanjut" dengan usulan mandor. Nomor butir dipertahankan, jadi butir yang pindah ke bagian A meninggalkan nomor kosong. "No. lama" adalah nomor di daftar 21 butir kerja 9; berkas rencana revisi memakai nomor itu. Dampak di bagian B sampai D adalah hitungan agen dari keluaran mesin atau catatan lama, belum diuji dengan memasang perbaikannya. Dampak PRD-80 di bagian B dan D dihitung sebelum kerja 11, kecuali B1.

### A. Sudah dikerjakan mandor, masih usulan
Pemilik bisa membatalkan per butir. Titik pulih: `LANJUTAN-FASE7-KERJA-9.zip` untuk A1 sampai A12, `LANJUTAN-FASE7-KERJA-10.zip` untuk A13 sampai A24. Bila dibatalkan, kebijakan dan kunci paketnya ditinjau ulang lagi. Bila setuju, tidak perlu menjawab.

**Kerja 10**

| No. | No. lama | Yang diubah | Butir | Dampak |
|---|---|---|---|---|
| A1 | 1 | PPN di piutang kanal agen kini hanya atas komisi dan layanan | R-b03 | piutang OPS-68 -1.179 / -949 / -1.395; OPS-73 -714 / -576 / -841; OPS-70 -544 / -481 / -633; OPS-67 -167 / -170 / -181 |
| A2 | baru | Uang jalan yang sudah dibayar tunai tidak lagi dicatat sebagai utang, akrual, dan PPN masukan | R-a17 | tujuh paket E6; utang lain OPS-37 -709 / -603 / -776 |
| A3 | 2 | Utang gaji tenaga jasa yang tercatat dua kali dibuang | R-b01 | delapan paket E8; liabilitas OPS-52 -271 / -297 / -276; saldo pembuka 820 dipindah ke saldo laba |
| A4 | 10, sebagian | Unit armada yang sudah dilepas tidak lagi disusutkan | R-a16 | OPS-38 -196 di Maret; OPS-37, 41, 62 sampai -12,5 per bulan |
| A5 | 11, sebagian | Kadar air PRD-13 tidak lagi dibebankan dua kali | R-a01 | pembelian -148 / -120 / -109 |
| A6 | baru | Insentif proyek khusus OPS-36 hanya atas unit di kanal itu | R-a04 | insentif -138 / -144 / -112 |
| A7 | 3 | Uang muka kontrak jasa kena PPN saat diterima | R-b02 | PPN OPS-54 +132 / 0 / +33; terbesar berikutnya OPS-68 +64 / 0 / +96 |
| A8 | baru | Nilai kontrak dari anggaran terkunci sejak kontrak berlaku | R-a20 | pendapatan PRD-47 -28 di Maret |
| A9 | baru | Biaya perjalanan ditagih ulang hanya untuk pekerjaan yang ditagih | R-b05 | pendapatan OPS-74 -9 / -5 / -9 |
| A10 | baru | Jam awak dibayar sesuai jam trip | R-a03 | upah OPS-27, 28, 29 naik paling banyak 3 per bulan |
| A11 | 12, sebagian | Akun TB: beban bahan E8, akun lawan biaya yang dikapitalisasi (E7, E8, E10), akun perbaikan garansi PRD-60 dan OPS-63 | R-b08, b09, b10, b13, a09, a21 | hanya TB; laporan tetap |
| A12 | 16, sebagian | Tanpa dampak sekarang: isian sisa masa saldo pembuka aset pengembangan E8, skenario volume dikali dua kali di OPS-39 dan 42, memo hari piutang OPS-62 | R-b17, a06, b14 | nol selama isian kosong |

**Kerja 11**

| No. | Asal | Yang diubah | Butir | Dampak |
|---|---|---|---|---|
| A13 | B2 (lama 4) | PRD-80: bayar gas ambil-atau-bayar menjadi uang muka di aset operasi, lalu beban pokok saat dipakai atau hangus; bukan lagi belanja modal | R-a11 | arus operasi -18.065 dan arus investasi +18.065 di Februari; EBITDA -500 / -3.613 / -2.587; laba tetap |
| A14 | B7 (lama 8) | PRD-80: biaya umpan gabungan dibagi menurut umpan yang masuk unit, jadi jumlah umpan tidak lagi mengikuti nilai jual | R-a12 | beban pokok -5.805 / -1.007 / -301; laba +3.620 / +613 / +171 |
| A15 | C3 | Utang kontraktor konsesi E5 tidak bisa melebihi saldo awal ditambah tagihan bulan itu | R-b06 | OPS-75 -2.506 di Maret |
| A16 | C1, sebagian | Uang muka pengiklan E12 tidak lagi memuat bagian yang dijual kredit | R-b04 | OPS-68 -944 / -1.339 / -1.210; OPS-70 -123 / -208 / -188 |
| A17 | C3 | Piutang klaim E6 paling banyak memuat klaim bulan ini dan bulan lalu | R-a15 | OPS-38 0 / -1.200 / +769; enam paket lain paling banyak 110 |
| A18 | B10 (lama 11), sebagian | OPS-44: kenaikan indeks solar hanya untuk volume yang belum dikerjakan; pekerjaan tambah memakai tarif kontrak | R-a18, a19 | pendapatan -1.023 di Maret |
| A19 | C3 | PRD-80: gas bakar tidak lagi dikali indeks inflasi | R-a13 | energi -110 / -114 / -374 |
| A20 | C3 | PRD-66: upah borongan hanya dipikul produk lintingan tangan | R-a08 | 100 / 127 / 109 pindah antarproduk; laba +6 / +3 / +1 |
| A21 | C3 | PRD-59 dan PRD-77: isian sisa umur menurun tiap bulan (data rekaan berubah) | R-a14 | penyusutan PRD-77 0 / +19 / +47; PRD-59 0 / +1 / +2 |
| A22 | C3 | OPS-32: kompensasi harga dari pemasok dibaca kumulatif. E1: klaim ke pemasok tidak memuat biaya proses sendiri | R-a05, a02 | beban pokok OPS-32 -8 di Maret; laba PRD-13 turun paling banyak 0,7 per bulan |
| A23 | B14 (lama 12 sisa, 20) dan C2 | Akun TB: bahan E5 masuk akun `HPP`; akun lawan biaya konversi yang masuk persediaan (E2, E3, E4); akun lawan bunga dan overhead yang dikapitalisasi (E2, E5, E11) | R-b07, b11, b12, a09, dan akun baru `BIAYA_DISERAP` | hanya TB, 50 paket; laporan tetap |
| A24 | C3 | Tanpa dampak laporan sekarang: harga penawaran OPS-35, porsi internal PRD-60, 61, 71, tenaga langsung saat jam orang nol di E7, dan memo di OPS-30, 34, 36, 51, 58 | R-a07, a10, a22, b15, a23 | nol di laporan |

### B. Masih terbuka dari daftar lama
B2, B7, dan B14 sudah pindah ke A13, A14, dan A23.

| No. | No. lama | Soal | Dampak | Saran |
|---|---|---|---|---|
| B1 | 13 | Pajak lebih bayar tampil negatif di liabilitas, atau dipindah ke aset? | PPN PRD-80 29.097 di Februari | sajikan sebagai aset (kena semua paket) |
| B3 | 9 | E5: pendapatan belum bernota bisa tercatat di aset kontrak dan piutang | saldo sampai 17.939 (PRD-77) dan 7.511 (OPS-58); batas atas, bukan koreksi pasti | pakai pola E8 bila hari piutang dihitung sejak layanan selesai |
| B4 | 5 | PRD-77: bunga aset konsesi masuk pendapatan lain-lain dan ikut laba usaha | sekitar 14.500 per bulan | pindahkan ke pendapatan keuangan |
| B5 | 6 | Arus kas salah golongan: kewajiban konsesi tanpa kas, dan uang muka kapal | OPS-75 10.000 dan OPS-79 3.500 di Februari; OPS-76 2.400 dan OPS-69 1.200 di Januari | perbaiki; kas total tidak berubah |
| B6 | 7 | PRD-80: bagian subsidi ikut kena PPN keluaran | 7.905 / 4.307 / 6.863 | pastikan perlakuan pajaknya, lalu isi porsi di luar PPN (R-a35) |
| B8 | 14 | Saldo pembuka uang muka dan insentif E5 tidak pernah dilepas; tiket diakui garis lurus atau di bulan kunjungan? | saldo OPS-56 4.400; tiket OPS-55 539 di Januari | tambah isian sisa masa (R-b16); tiket diakui di bulan kunjungan |
| B9 | 10, sisa | OPS-38: nilai buku kapal yang dijual memakai rata-rata unit lama dan baru | laba Maret bisa bergeser 4.070 | hitung per kelompok unit (R-a32) |
| B10 | 11, sisa | OPS-44: kenaikan nilai kontrak karena solar diakui menurut persentase penyelesaian, jadi sebagian masih mengenai pekerjaan lama (bagian berlaku surut sudah selesai, A18) | sekitar 850 di Maret, taksiran rencana 10a | diakui langsung per volume bila kontraknya menagih per volume |
| B11 | 15 | Penjualan antar-engine tidak ditautkan ke sisi pembeli | PRD-72 504 / 447 / 734; laba OPS-70 lebih 115 / 98 / 149 | pasang cek dulu, lalu tautkan per paket |
| B12 | 17 | Biaya mobilisasi dan kamp OPS-58 masuk kapasitas menganggur dan punya tiga jalur pengakuan | 516 / 304 / 562 | pakai hari rig; isi dasar pembagi di paket lain |
| B13 | 16, sisa | Promo mengurangi dasar PPN atau tidak; berapa sisa masa aset pengembangan lama? | PPN OPS-67 -24 / -23 / -51 dan OPS-70 -31 / -25 / -37; amortisasi sampai 11 per bulan (OPS-63, andaian 36 bulan) | promo ikut cara faktur dibuat; isi sisa masa |
| B15 | 18 | Lima akun reklasifikasi mencatat ulang biaya yang sudah ada di TB: kapasitas menganggur, tenaga jasa menganggur, beban riset, overhead proyek E11 tak terserap, biaya bersama E9 | hanya TB, kumulatif Maret: OPS-73 3.137; OPS-58 2.672; OPS-74 2.617; ini satu-satunya sisa beda TB dengan laba | satu keputusan untuk semua: beri akun lawan seperti `BIAYA_DISERAP`, atau jadikan pos laporan tanpa akun |
| B16 | 19 | Aset konsesi dan sewa: lancar atau tidak lancar? | penyajian | bagian di atas satu tahun masuk tidak lancar |
| B17 | 21 | Tarif borongan rekaan PRD-14, 16, 17, 23, 47 dan volume Maret PRD-21 adalah tafsiran agen | belum dihitung | pakai sementara, ganti saat data nyata masuk |

### C. Keputusan baru dari kerja 10 dan 11
C2 dan C3 sudah pindah ke bagian A. C10 sampai C17 baru dari kerja 11; rinciannya di `kerja/TEMUAN-KERJA-11.md`.

| No. | Soal | Dampak | Saran |
|---|---|---|---|
| C1 | Uang muka pengiklan (E12, kanal prinsipal) tidak kena PPN, sedangkan uang muka jasa E8 kena (bagian penjualan kredit sudah selesai, A16) | saldo tanpa PPN OPS-67 sampai 9.932 | tunggu kepastian skema pajaknya |
| C4 | Saldo pembuka piutang dan uang muka E12, dan utang lain E6, di data rekaan masih menurut rumus lama, jadi kas Januari memuat penyesuaian sekali | piutang E12: +167 sampai +1.179; uang muka E12: sekitar -950 (OPS-68) dan -144 (OPS-70), perkiraan; E6: arus kas operasi Januari -17 sampai -768 | biarkan; bukan salah rumus, dan data nyata akan menggantikannya |
| C5 | PRD-13: harga harian itu per kg basah atau per kg setara kering? Revisi memakai per kg basah | bila per kg kering, nilai beli lebih rendah lagi; belum dihitung | cek ke nota timbang; pakai kg basah sampai ada kepastian |
| C6 | E8: porsi internal ikut memotong uang muka di dasar PPN, padahal kasnya diterima penuh | PPN kurang di Januari: OPS-74 13,2; OPS-63 6,6 | porsi internal jangan mengurangi PPN bila faktur tetap terbit |
| C7 | E6: unit yang dijual masih menghasilkan pendapatan di bulan pelepasan, tetapi tidak disusutkan; pengurang penyusutannya bisa melewati umur aset asal | belum dihitung; terasa di horizon panjang | perbaiki sebelum skenario 12 bulan |
| C8 | OPS-36: rumus insentif menyebut nama kanal `proyek special bid`; nama diganti berarti insentif nol tanpa galat | nol sekarang | ganti dengan isian penanda kanal; sampai itu, jangan mengganti nama kanal |
| C9 | Tiga keadaan salah tanpa cek: sisa masa pengembangan E8 kosong, bobot muat dan kirim E1 nol padahal ada trip, kontrak lama E7 tanpa saldo buku pesanan | nol atau kecil sekarang | tambah baris cek |
| C10 | PRD-80: gas susulan yang sudah dibayar di muka dibeli lagi pada harga penuh, dan haknya juga dibebankan | nilai gas yang dibeli lagi 527 / 0 / 3.169, hitungan penulis kebijakan; sudah ada sebelum kerja 11 | perbaiki: pembelian gas dikurangi volume susulan |
| C11 | Bolehkah rumus lain yang dicurigai salah dikerjakan? Utang kontraktor E5 di atas sebulan; piutang klaim pemasok E1; saldo pembuka klaim E6; belanja baru memakai umur aset lama (PRD-59, 77); biaya proses kg yang ditolak (PRD-13); upah ganda di memo OPS-58; pembagi nol di E2 | klaim E6: kas Januari lebih paling banyak 300 (OPS-38); lainnya laten, kecil, atau belum dihitung | ya |
| C12 | Akun `HPP` bernama "beban pokok penjualan per produk", padahal di paket E5 isinya hanya bahan | hanya nama akun di TB | pakai akun sendiri "pemakaian bahan layanan" |
| C13 | PRD-13: klaim ke pemasok ikut menagih kemasan dan ongkos pindah gudang | belum dihitung | keluarkan, kecuali pemasok memang menggantinya |
| C14 | PRD-66: produk lintingan tangan memikul upah borongan penuh dan bagian terbesar gaji bulanan, karena gaji dibagi menurut jam orang | belum dihitung | keluarkan jam orang yang dibayar borongan dari dasar pembagi |
| C15 | E7: tenaga langsung masuk beban menganggur hanya bila jam orang tepat nol; satu jam saja sudah memindahkan semuanya ke kontrak | nol sekarang | bagi menurut jam terpakai; putuskan bersama butir D untuk OPS-63 |
| C16 | OPS-32: kompensasi harga dari pemasok menumpuk dan tidak pernah turun, juga sesudah stok lama habis | tidak terasa di 3 bulan | nolkan saat stok lama habis, sebelum skenario 12 bulan |
| C17 | OPS-70: 12 persen iklan dibeli ritel sendiri, tetapi saldo iklan prabayarnya tidak dieliminasi | belum dihitung | eliminasi seperti penjualan internal lain |

### D. Pilihan kebijakan dari dua rencana revisi
Ada 41 pilihan di luar butir A sampai C, di `kerja/RENCANA-REVISI-10a.md` dan `-10b.md` bagian 4. Rumus sekarang tidak salah jelas; artinya bergantung pada kebiasaan perusahaan. Saran: biarkan sampai paketnya dipakai. Yang 100 jt atau lebih sebulan:

| Paket | Soal | Dampak terbesar |
|---|---|---|
| PRD-80 | porsi olah ulang mengurangi bahan baru atau tidak | 3.397 |
| OPS-36 | pembiayaan persediaan di arus operasi atau pendanaan | 2.916 |
| OPS-70 | piutang platform bruto atau neto; saldo dompet sebagai kas | 2.200 |
| PRD-80 | PPN masukan atas pembayaran ambil-atau-bayar | 1.788 |
| PRD-77 | kekurangan ambil-atau-bayar dihitung dari pembelian atau pemakaian | 1.542 |
| OPS-44 | biaya armada dibagi menurut nilai terpasang, termasuk alat sewa | 1.313 |
| OPS-36, PRD-13 | pesanan yang ditahan kredit hilang atau tertunda; porsi kontrak | 722 |
| OPS-56 | komisi agen sewa dibebankan sekaligus atau ditangguhkan | 602 |
| OPS-63 | tenaga proyek menganggur ikut biaya kontrak | 470 |
| OPS-36 | rabat tanpa ambang | 367 |
| OPS-48, 55 | pajak daerah dan pungutan masuk piutang atau tidak | 310 |
| OPS-63 | langganan diakui menurut biaya atau garis lurus | 286 |
| OPS-79 dan lima paket sewa atau tiket | penerimaan di muka dari tarif kotor atau neto | 192 |
| OPS-37, 38, 42, 62 | bulan mulai susut unit baru | 189 |
| OPS-30 | listrik toko di beban pokok atau beban penjualan | 171 |
| OPS-34 | refund pembiayaan: pendapatan usaha atau lain-lain | 171 |
| PRD-47, 59 | upah variabel satu engine dibagi porsi bersama | 101 |

Sisanya 24 pilihan di bawah 100 jt atau tidak dihitung: 13 di rencana 10a (nomor 17 sampai 29) dan 11 di rencana 10b (nomor 11, 13, 14, dan 16 sampai 23).
