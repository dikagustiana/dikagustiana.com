# LAPORAN P7: tinjauan engine E9–E12, blok E2/E3/E5, lapis 1 baru, dan validator

Peninjau: penasihat. Tidak ada berkas di `/home/claude/kerja`, `/home/claude/alat`, atau `/home/claude/kartu` yang diubah. Coretan dan salinan mutasi ada di `/tmp/fable7`.

## 0. Cara periksa dan batasnya

- Yang dibaca: registry rakitan 7 paket (OPS-64, OPS-74, PRD-72, OPS-67, OPS-75, PRD-66, PRD-65; cap waktu berkas 15:06 UTC), `tambal_e2e3_blok.py`, `tambal_e5_blok.py`, `periksa_bp.py`, `evaluasi.py`, dua skrip uji, KEPUTUSAN-P6, ATURAN-F5, BP-SKEMA, log mandor Fase 5.
- Yang dijalankan: validator, `neraca_skalar.py`, `beda_awal.py L1.1.KURS` di 7 paket (semua 0 gagal, seimbang); 22 mutasi salah dan 1 uji perbaikan di salinan paket; uji multi-periode buatan saya (`/tmp/fable7/multi.py`, `lebar.py`).
- Uji multi-periode saya: evaluator skalar yang sama dengan `evaluasi.py`, tetapi `AWAL(x)` diisi nilai bulan sebelumnya dan `YTD` dijumlah. Sudah dicocokkan dulu ke paket lama (PRD-03, OPS-46, OPS-56, PRD-06, OPS-37, OPS-50, OPS-27: seimbang 4 bulan). Batasnya: satu anggota per dimensi, `KOSONG()` selalu salah, isian acak. Seimbang tidak berarti benar; hitung ganda yang seimbang tetap lolos (lihat §5).
- Yang TIDAK saya lakukan: membaca skrip `bangun_K13`–`K18` baris per baris (yang saya baca adalah keluarannya); membaca semua baris lapis 3 (hanya CEK, AKTUAL, dan pengisi yang terkait blok baru); menjalankan ulang `uji_periksa.py` (angka 59 dari 59 berasal dari log mandor).
- Selama tinjauan, `kerja/bp` dan `kerja/paket` masih ditulis proses lain (muncul K20, OPS-76, OPS-78). Tujuh paket yang saya tinjau tidak berubah selama itu.

## 1. Vonis

| Engine / blok | Paket uji | Vonis | Alasan singkat |
|---|---|---|---|
| E9 holding | OPS-64 | Diterima dengan perbaikan | Mutasi investasi menutup; biaya SDM yang dipikul engine hilang dari laba rugi (P7-3); koreksi fiskal dividen asosiasi dikurangkan dua kali (P7-4) |
| E10 berlangganan | OPS-74 | Diterima dengan perbaikan | Jurnal pendapatan, tagihan, dan kapitalisasi benar; amortisasi komisi masih masuk dasar PPN masukan dan utang opex (P7-5) |
| E11 pengembang | PRD-72 | Diterima dengan perbaikan | Liabilitas kontrak, KPR, retensi, bunga dikapitalisasi menutup; P7-5; pajak final dan beban pokok berbasis estimasi perlu dirapikan (P7-10, P7-11) |
| E12 agen dan dana titipan | OPS-67 | Diterima dengan perbaikan | Arus dana titipan benar; penebusan poin diakui sebagai pendapatan (P7-2); promo masuk dasar PPN masukan (P7-5) |
| Blok konsesi dan pustaka konten (E5) | OPS-75 | Diterima dengan perbaikan | Jurnal T8 terpenuhi, tiga mode menutup; kewajiban konsesi menggelembungkan arus operasi dan investasi (P7-13) |
| Blok cukai, PPN hasil tembakau (E2, E3) | PRD-66, PRD-65 | Diterima | T11 terpenuhi; hanya catatan (P7-18) |
| Blok garansi dan kapitalisasi pengembangan (E2) | PRD-66 | Diterima | T10 dan T26 terpenuhi |
| Blok kemasan beredar (E3) | PRD-65 | **Ditolak sampai P7-1 diperbaiki** | Neraca tidak seimbang mulai bulan kedua |
| Lapis 1 baru (bagian 12, 13, 15) | semua | Diterima dengan perbaikan | Arah neraca dan arus kas semua pos baru benar; penyajian dan reklasifikasi kurang (P7-14) |
| Pengecualian validator "hanya penyajian" | – | **Ditolak dalam bentuk sekarang** | Bisa dipakai memotong beban tanpa akun (P7-6, mutasi M01) |
| Pengecualian validator "dibaca engine" | – | Diterima dengan perbaikan | Bekerja sesuai rancangan, tetapi berbasis teks catatan dan lapis 1 di paket tidak diverifikasi (P7-8) |

### Status temuan P6

| Temuan | Status | Keterangan |
|---|---|---|
| T1 dividen asosiasi | Terpenuhi | `NONKAS = PDPT_INV_TOTAL − KAS_TERIMA_OPS`; aljabar ΔINVESTASI saya turunkan tangan, menutup. Tidak dijaga uji satu bulan (M04) |
| T2 piutang dan utang ganda | Terpenuhi | E11, E12, blok konsesi: `IF_BELI = NOL`, dasar piutang hanya tagihan belum dibayar, utang di `IF_LIAB_OPS_LAIN`. Tidak ada CEK `L1.14.UM_PELANGGAN` kosong |
| T3 bunga dikapitalisasi | Terpenuhi | E11 dan blok konsesi; dibatasi bunga pinjaman; `L1.12.CEK_BUNGA_KAPITAL` ada |
| T4 OCI tanpa lawan | Terpenuhi | Ukur ulang lewat `L1.9.LIAB_IMBALAN`; translasi dibuang; lindung nilai berpasangan dengan derivatif |
| T5 pajak final | Sebagian | Tiga kunci ada dan arah kasnya benar. Saldo lebih setor tetap di sisi liabilitas (P7-14a). Sewa E5 di PRD-72 belum final (P7-10d). Paket lama: BELUM yang sudah diterima |
| T6 koreksi fiskal | Sebagian | Antarmuka ada; rumus E9 salah untuk dividen EKUITAS (P7-4) |
| T7 pemilik pendapatan | Terpenuhi di OPS-74 | `L3.OPS74.CEK_KEPEMILIKAN_KANAL` menjaga kanal engine lain kosong. Paket multi-engine lain di luar tinjauan ini |
| T8 konsesi | Terpenuhi | Beban konstruksi hanya di HPP, pendapatan konstruksi tidak ikut dasar piutang maupun PPN, tiga mode, liabilitas dengan akresi, CEK akhir masa. Sisa: P7-13 |
| T9 PPN masukan atas kapitalisasi internal | Terpenuhi | E2, E5, E10, E11 mengeluarkan gaji, bunga, margin dari `DASAR_PPN_MASUKAN` |
| T10 biaya pengembangan | Terpenuhi | E2 (`PORSI_KAPITAL` memotong pool), E10 (`DASAR_SDM` dibagi tiga, `CEK_KAPITAL`) |
| T11 cukai | Terpenuhi | Tidak lewat `IF_BELI`; saldo pita, cukai melekat, utang berjangka, pajak rokok, dua mode, PPN hasil tembakau |
| T20 isi E9 | Terpenuhi kecuali (d) | Pemindahan AKUM_OCI ke saldo laba belum ada (tercatat sebagai kandidat) |
| T21 isi E10 | Sebagian | Semua butir ada; komisi ganda hanya dijaga catatan, bukan CEK (P7-19); P7-5 |
| T22 isi E11 | Sebagian | (a)–(f), (h) ada; (g) dana KPR ditahan di aset operasi lain, bukan kas dibatasi; P7-5 |
| T23 isi E12 | Sebagian | (a), (b), (c), (e), (f) benar; (d) poin salah saat ditebus (P7-2) |
| T26 garansi | Terpenuhi | E2, E10, E11: beban ke `IF_HPP`, saldo ke `IF_LIAB_OPS_LAIN` |

## 2. Temuan WAJIB

**P7-1. Kemasan beredar: penghapusan kemasan hilang tidak ditambah balik; neraca pecah mulai bulan kedua.**
- Lokasi: `alat/tambal_e2e3_blok.py` fungsi `blok_kemasan`; `registry-L2-E3.csv` baris `L2.E3.KEM_HAPUS_RP`, `L2.E3.IF_PENY_LAIN`, `L2.E3.IF_HPP`.
- Masalah: `KEM_HAPUS_RP` masuk `IF_HPP` dan mengurangi `SALDO_KEMASAN` (di `IF_ASET_TETAP_LAIN`, luar modal kerja), tetapi tidak masuk `IF_PENY_LAIN` maupun `IF_LABA_LEPAS_LAIN`. Beban nonkas itu mengurangi kas lewat laba bersih sekaligus mengurangi aset. Uji satu bulan tidak melihatnya karena `KEM_HILANG = AWAL(KEM_PASAR) × persen` bernilai nol saat AWAL nol.
- Bukti: PRD-65, uji multi-periode, `CEK_NERACA` = 0; 13,65; −0,20; 56,97 (benih 0). Dengan `HILANG_PCT` nol kembali seimbang. Semua paket E3 kena bila blok diisi (PRD-01, 02, 04, 05, 08, 09, 10, 11, 12, 14, 15, 16, 19, 20, 45, 57, 80 menunjukkan selisih yang sama pada isian acak); pada paket lama blok kosong, jadi angka rilis tidak berubah.
- Perbaikan: di `blok_kemasan` tambah `t.suku('PENY_LAIN', 'JUMLAH_q({E}.KEM_HAPUS_RP[q])')`. Sudah saya uji di salinan (FIX1): validator 0 gagal, seimbang 4 bulan, isian lebar selisih relatif 1e-13. Bila tidak ingin penghapusan ikut EBITDA: keluarkan dari `IF_HPP`, masukkan negatif ke `IF_PL_LAIN` dan `IF_LABA_LEPAS_LAIN`.
- Siapa: kuli K18.

**P7-2. E12: poin loyalitas yang ditebus diakui sebagai pendapatan; laba dan kas lebih saji sebesar poin ditebus.**
- Lokasi: `registry-L2-E12.csv` `L2.E12.PDPT_POIN`, `POIN_TEBUS`, `LIAB_POIN`, `TERIMA_T`.
- Masalah: saat terbit, poin mengurangi pendapatan atau menjadi beban promo (benar). Saat ditebus, `PDPT_POIN = POIN_TEBUS + POIN_HANGUS` menambah pendapatan, padahal kas dari pelanggan tetap dihitung penuh (`TERIMA_T` dan penjualan paket memakai nilai transaksi bruto). Akibatnya biaya poin yang ditebus menjadi nol sepanjang umur. Yang benar: penebusan mengurangi liabilitas melawan kas (pelanggan membayar lebih sedikit, agen menutup selisihnya); hanya poin kedaluwarsa yang menjadi pendapatan.
- Bukti: OPS-67, tiga bulan, tingkat tebus 0 lawan 0,5: laba bersih bulan kedua naik persis sebesar `PDPT_POIN`. Neraca tetap seimbang, jadi tidak ada uji yang menangkap.
- Perbaikan: `PDPT_POIN = POIN_HANGUS[c]`. Penurunan `LIAB_POIN` karena tebus otomatis menjadi kas keluar lewat perubahan liabilitas operasi lain. Ganti label dan FSLI menjadi "pendapatan poin kedaluwarsa".
- Siapa: kuli K16.

**P7-3. E9: biaya bersama yang dipikul engine tidak pernah dibebankan.**
- Lokasi: `registry-L2-E9.csv` `L2.E9.IF_SDM_DISERAP`, `L2.E9.IF_HPP` (= `L1.0.NOL`), `L2.E9.PORSI_BERSAMA` (catatan: isi penuh).
- Masalah: `IF_SDM_DISERAP` menyerap SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan bertujuan PABRIK sehingga `L1.9.CEK_SDM_BERSAMA` lolos, tetapi tidak ada baris E9 yang membebankannya. Di OPS-64 satu-satunya konsumen `L1.9.BIAYA_SDM[k=LANGSUNG]` adalah ekspor itu. Kalau pengguna mengisi karyawan di kelompok itu (tim investasi) atau aset bertujuan PABRIK, biayanya hilang dari laba rugi dan kas. E10, E11, E12 tidak kena (masing-masing punya pool).
- Perbaikan: tambah baris `L2.E9.BEBAN_BERSAMA` (ARUS, akun beban pokok jasa pendukung) = isi `IF_SDM_DISERAP`, lalu `IF_HPP = L2.E9.BEBAN_BERSAMA`. Penyusutannya sudah ditambah balik lapis 1 lewat `PENY_TOTAL`, jadi tidak perlu `IF_PENY_LAIN`.
- Siapa: kuli K13.

**P7-4. E9: koreksi fiskal mengurangkan dividen asosiasi yang tidak pernah masuk laba.**
- Lokasi: `L2.E9.KOREKSI_TOTAL` suku `− JUMLAH_b(L2.E9.DIV_DEKL[b])`.
- Masalah: `DIV_DEKL = DIV_PDPT + DIV_POTONG`. Dividen investee EKUITAS (`DIV_POTONG`) mengurangi nilai tercatat dan tidak ada di laba sebelum pajak; yang ada di laba adalah `BAGIAN_LABA`, dan itu sudah dikurangkan tersendiri. Laba kena pajak jadi terlalu rendah sebesar dividen asosiasi.
- Perbaikan: ganti menjadi `− JUMLAH_b(L2.E9.DIV_PDPT[b])`.
- Siapa: kuli K13. Perlakuan pajak dividen tetap perlu dikonfirmasi konsultan pajak pemilik (catatan baris itu sudah menyebutnya).

**P7-5. `IF_BEBAN_JUAL_NONKAS` belum diekspor E10, E11, E12; PPN masukan dan utang opex semu.**
- Lokasi: `L2.E10.IF_BEBAN_JUAL_NONKAS`, `L2.E11.IF_BEBAN_JUAL_NONKAS`, `L2.E12.IF_BEBAN_JUAL_NONKAS` (ketiganya `L1.0.NOL`); `L1.13.DASAR_BELI_LAIN`, `L1.13.PPN_MASUKAN`, `L1.14.UTANG_LAIN`.
- Masalah: amortisasi komisi (E10, E11) dan beban promo termasuk poin terbit (E12) keluar lewat `IF_BEBAN_JUAL_ENGINE`, masuk dasar PPN masukan dan utang opex. Hasilnya PPN masukan atas beban nonkas atau atas promo ke pengguna, saldo PPN terlalu rendah, kas terlalu tinggi. Di E12 nilainya besar. Log mandor sudah mencatat ini sebagai putaran perbaikan; di paket rakitan belum dikerjakan.
- Perbaikan: E10 `= JUMLAH_o(JUMLAH_c(L2.E10.AMORT_KOMISI[o,c]))`; E11 `= JUMLAH_r(JUMLAH_y(L2.E11.AMORT_KOMISI[r,y]))`; E12 `= JUMLAH_c(L2.E12.BEBAN_PROMO[c])`.
- Siapa: kuli K14, K15, K16.

**P7-6. Validator: pengecualian "hanya penyajian" menerima input yang mengubah laba.**
- Lokasi: `alat/periksa_bp.py`, cabang `'hanya penyajian' in r['catatan'] and jangkau(..., berhenti=False)[2]`.
- Masalah: syaratnya hanya teks catatan dan terjangkaunya baris terminal. Tidak ada pemeriksaan bahwa input itu sekadar memindah klasifikasi. Berlaku untuk lapis mana pun.
- Bukti: M01. ASUMSI baru `L2.E12.FAKTOR_SAJI` bercatatan "hanya penyajian", dikalikan ke `IF_HPP` sebagai `(1 − faktor)`: validator 0 gagal (INFO input penyajian), neraca seimbang. Beban pokok terpotong tanpa akun.
- Perbaikan: (a) daftar putih id di validator (sekarang hanya `L2.E9.POSISI_USAHA`), bukan teks bebas; (b) uji invarians numerik dengan `evaluasi.py`: nilai `L1.15.LABA_BERSIH`, `TOTAL_ASET`, `TOTAL_LIAB`, `EKUITAS`, `ARUS_KAS_BERSIH` harus sama untuk dua nilai acak input itu; kalau beda, gagal; (c) tambah M01 ke `uji_periksa.py`.
- Siapa: mandor.

**P7-7. Uji neraca satu bulan dari nol tidak menjaga arus yang bergantung saldo awal; jadikan uji multi-periode syarat terima.**
- Lokasi: `kerja/uji/neraca_skalar.py`; BP-SKEMA §9 (BELUM).
- Masalah: 7 sampai 16 arus berakun per paket bernilai nol di uji itu (daftar di §4), termasuk seluruh blok kurs lapis 1. P7-1 lolos karena ini. M03 (amortisasi perangkat lunak dibuang dari `IF_PENY_LAIN`) dan M04 (kas dividen dibuang, regresi T1) juga lolos validator dan uji satu bulan.
- Perbaikan: tambah uji multi-periode ke syarat "selesai" di ATURAN-F5. `/tmp/fable7/multi.py` boleh dipakai sebagai bahan awal (subkelas evaluator; AWAL dari periode sebelumnya; mode SAMA acak; isian lebar di `lebar.py`). Tambahkan juga isian terarah per engine, karena isian acak murni membuat sebagian cabang `MIN`/`MAKS` mati (M04 baru terlihat setelah `LEMBAR_JUAL` dipaksa nol).
- Siapa: mandor.

## 3. Temuan SEBAIKNYA

**P7-8. Validator: "dibaca engine" berbasis teks, dan lapis 1 di paket tidak diverifikasi.**
- Bukti: M02 (SKEN_VOL diputus dari E12: hanya INFO; skenario volume mati diam-diam). M20 (di salinan `registry-L1.csv`, `PORSI_KAS_VALAS` diputus dari `EFEK_KURS_KAS` lalu ditandai "dibaca engine": 0 gagal). M19 (`DASAR_PPN_MASUKAN` dibuang dari `L1.13.PPN_MASUKAN` di salinan paket: 0 gagal).
- Perbaikan: daftar putih id tetap (`L1.17.SKEN_*`, `L1.9.TARIF_JAM_HARIAN`, `L1.1.HARI_LIBUR`, `L1.1.STATUS`); validator membandingkan hash `registry-L1.csv` paket dengan hash kanonik; INFO "tidak dipakai" untuk `SKEN_VOL` dan `SKEN_HARGA` dinaikkan menjadi gagal bila paket punya pendapatan.
- Siapa: mandor.

**P7-9. Hitung ganda yang seimbang lolos semua uji.**
- Bukti: M05 (tagihan kontraktor E11 ikut `IF_BELI`), M06 (dasar piutang E12 atas kas yang sudah diterima), M07 (komisi dikapitalisasi dan dibebankan), M09 (pita cukai ikut `IF_BELI`), M14 (bunga dikapitalisasi tetapi tetap dibebankan), M16 (PPN masukan atas gaji dikapitalisasi), M17 (kas dibatasi diekspor dua kali), M18 (pendapatan konstruksi ikut dasar piutang). Semua: validator 0 gagal, neraca seimbang, beda_awal 0 gagal, multi-periode seimbang.
- Artinya temuan P6 T2, T3, T8, T9, T11, T21a saat ini benar karena kuli mengerjakannya benar, bukan karena ada penjaga.
- Perbaikan: (a) uji REKAAN dengan KUNCI hitung tangan per engine (BELUM di §9) adalah satu-satunya penjaga umum; minimal satu kasus kecil per engine baru; (b) CEK murah: aturan validator "engine yang `IF_DASAR_PPN_MASUKAN`-nya tidak merujuk `IF_CAPEX_LAIN` wajib `IF_BELI = L1.0.NOL`"; CEK `L1.14.UM_PELANGGAN` kosong bila paket memuat E11; P7-19.
- Siapa: mandor (uji, aturan), kuli (CEK engine).

**P7-10. E11 dan PRD-72: pajak final dan koreksi fiskal belum lengkap.**
- (a) `L2.E11.PPH_FINAL_SETOR_R` menyetor atas semua kas diterima, termasuk uang muka unit yang kemudian batal; bebannya tidak pernah diakui dan tidak diminta kembali, sehingga saldo dibayar di muka menumpuk. Tambah pelepasan saat batal: beban (atau piutang restitusi) = `UM_LEPAS_BATAL × TARIF_FINAL`.
- (b) `L2.E11.KOREKSI_R` mengeluarkan pendapatan nominal, beban pokok, garansi, dan komisi. `AKRESI` (beban keuangan) dan `AKRESI_LEPAS_SERAH` (pendapatan) tetap di dasar PPh badan; keduanya bagian dari penghasilan final. Masukkan ke koreksi.
- (c) Beban lain terkait penghasilan final (penurunan nilai, overhead tidak terserap, pengelolaan kawasan, beban jual dan umum yang terkait) masih dapat dikurangkan. Untuk pengembang murni hasilnya rugi fiskal (tidak berdampak karena `MAKS`), tetapi di PRD-72 rugi itu menutupi penghasilan nonfinal. Beri input porsi beban terkait final, atau tulis sebagai batas.
- (d) Sewa di E5 (PRD-72) masih kena PPh badan: `L2.E5.IF_PPH_FINAL_*` dan `IF_KOREKSI_FISKAL` nol. Properti investasi E5 juga tanpa penyusutan dan tanpa nilai wajar (`SALDO_PROPERTI = AWAL + CAPEX`). Keduanya sudah dicatat BELUM oleh mandor; PRD-72 belum boleh disebut final sebelum ini selesai.
- Siapa: kuli K15; (d) kuli pemilik E5 atau mandor.

**P7-11. E11: beban pokok memakai estimasi biaya total, persediaan bisa negatif; progres memuat tanah dan bunga.**
- Lokasi: `L2.E11.BIAYA_UNIT`, `HPP_TITIK`, `RE_RP`, `CEK_RE_RP`, `PCT_SELESAI`, `KUM_BIAYA`.
- Masalah: `HPP = unit serah × biaya per unit dari EST_BIAYA` (termasuk `SISA_BIAYA` yang belum terjadi), dibebankan ke `RE_RP` yang hanya berisi biaya terjadi; tanah yang belum dipindah masih di `KEMBANG_RP`. Serah terima sebelum prasarana selesai membuat `RE_RP` negatif; hanya CEK yang berbunyi. `PCT_SELESAI = KUM_BIAYA / EST_BIAYA` memuat tanah dan bunga dikapitalisasi, yang tidak mencerminkan pengalihan ke pembeli.
- Perbaikan: pecah saldo negatif menjadi liabilitas "taksiran biaya penyelesaian" dengan pola `MAKS` seperti `ASET_KONTRAK`/`LIAB_KONTRAK`; ukur progres dari `TAGIHAN_B + TAGIHAN_P` kumulatif terhadap nilai kontrak.
- Siapa: kuli K15.

**P7-12. E11: iuran pengelolaan lingkungan di lain-lain, tanpa PPN, sedangkan biayanya di beban pokok.**
- Lokasi: `L2.E11.PDPT_IURAN` → `IF_PL_LAIN`; `L2.E11.BEBAN_KAWASAN` → `IF_HPP`.
- Perbaikan: pindah `PDPT_IURAN` ke `IF_PDPT_SAMPINGAN` (lapis 1 sudah mengenakan PPN keluaran atasnya dan memasukkannya ke pendapatan).
- Siapa: kuli K15.

**P7-13. Blok konsesi: jurnal nonkas lewat `IF_CAPEX_LAIN` menggelembungkan arus operasi dan investasi.**
- Lokasi: `L2.E5.TAMBAH_HAK` (memuat `KEWAJIBAN_KONSESI` dan `BUNGA_KAPITAL`), `BLOK_CAPEX`, `BAYAR_KONSESI`.
- Masalah: pengakuan awal liabilitas konsesi (nilai kini seluruh pembayaran tetap) tampil sebagai arus operasi masuk (kenaikan liabilitas) dan arus investasi keluar (capex) sebesar itu, padahal tanpa kas. Pembayaran tetap dan pokok liabilitas sesudahnya tampil di operasi. Total kas benar, klasifikasinya salah dan nilainya material pada bulan pengakuan. Margin konstruksi juga tampil bruto (ini sudah diterima di T8).
- Perbaikan: antarmuka baru untuk penambahan aset engine tanpa kas (dikurangkan dari kedua sisi), dan antarmuka arus pendanaan dari engine (kandidat K17). Sampai ada, tulis di `batas` OPS-75.
- Siapa: mandor (antarmuka), kuli K17 (ekspor).

**P7-14. Lapis 1 baru: arah benar, penyajian dan reklasifikasi kurang.**
Hasil periksa arah (diturunkan tangan dan diuji multi-periode): pajak final (beban menurunkan laba, kas keluar sebesar setor lewat saldo), OCI ukur ulang (liabilitas naik, OCI turun, nonkas dinetralkan `+ OCI_UKUR_ULANG`), revaluasi pinjaman dan sewa valas (nonkas, dikeluarkan lewat `− SELISIH_KURS`), efek kurs kas (langsung ke kas, ikut `KAS_SEBELUM_REVOLVER`), derivatif (ΔNW + kas = perubahan nilai wajar; LR dan OCI membagi habis), kas dibatasi operasi dan lain (keluar dari kas, masing-masing di operasi dan investasi), investasi (identitas ΔINVESTASI), `BUNGA_DIKAPITALISASI`, `DASAR_PPN_MASUKAN`, `BEBAN_JUAL_NONKAS`: semuanya menutup. Yang kurang:
- (a) `L1.13.SALDO_PPH_FINAL` negatif (lebih setor) tetap di `MK_LIAB`; KEPUTUSAN menyebut "aset bila lebih setor". Di PRD-72 saldo ini hampir selalu negatif, jadi total aset dan total liabilitas sama-sama kurang saji. Pecah dengan `MAKS` ke `MK_ASET` dan `MK_LIAB`.
- (b) `L1.12.DERIVATIF_LR` masuk `L1.15.LAIN` (di dalam laba usaha), sedangkan `SELISIH_KURS` pinjaman masuk beban keuangan. Lindung nilai pinjaman valas akan mendistorsi laba usaha. Beri input porsi derivatif pendanaan yang diarahkan ke `L1.15.KEUANGAN`; kas penyelesaiannya ke pendanaan.
- (c) Reklasifikasi lindung nilai arus kas belum ada: hasil lindung nilai tinggal selamanya di `AKUM_OCI` dan tidak pernah masuk laba rugi. Tambah `L1.12.REKLAS_LINDUNG` (ASUMSI ARUS): dikurangkan dari `OCI_LINDUNG`, ditambahkan ke `DERIVATIF_LR`; keduanya nonkas, neraca tetap menutup.
- (d) Pemindahan `AKUM_OCI` ke saldo laba saat pelepasan NW_OCI (T20d) belum ada; saldo OCI investee yang sudah dilepas menggantung.
- (e) Pajak tangguhan atas OCI tidak dipisah: `PAJAK_TANGGUHAN = AWAL(saldo) − saldo` seluruhnya ke laba rugi.
- Siapa: mandor.

**P7-15. Akun cermin pada pembanding non-GL tidak bermakna; aturan 4 dan 21 memaksanya.**
- Masalah: menurut §8, AKTUAL Rp berakun adalah cermin `L1.16.AKTUAL_GL` per akun, satu sumber per akun. Pembanding dari luar buku besar (rekening koran, konfirmasi, sistem operasi) terpaksa diberi akun supaya lolos "input Rp MEMO hanya mencapai CEK". Kalau cermin dijalankan, CEK-nya membandingkan model dengan GL, bukan dengan bukti luar; beberapa akun punya dua atau tiga baris AKTUAL berbeda arti. M13: mengganti akun `GTV_SISTEM_AKTUAL` menjadi Kas dan bank tetap 0 gagal.
- Daftar (non-GL berakun): OPS-64 `L2.E9.REGISTER_PNY`, `REGISTER_NW`, `L3.OPS64.REK_KORAN_DIVIDEN`, `EKUITAS_INVESTEE_LAPORAN` (ekuitas investee dicermin ke akun investasi), `KONFIRMASI_SALDO_ANAK`, `KONFIRMASI_UTANG_INDUK`, `NOTA_BUNGA`. OPS-74 `L2.E10.PDPT_BILLING`, `BIAYA_KARTU`, `L2.E8.BIAYA_KARTU`, `UPAH_KARTU`, `L3.OPS74.LIAB_KONTRAK_TAGIHAN`, `ASET_KONTRAK_TONGGAK`, `TAGIHAN_CLOUD`, `PIUTANG_KONFIRMASI`, `PDPT_TIMESHEET`. PRD-72 `L2.E11.BIAYA_KARTU`, `PEN_UM_BANK`, `KPR_BANK`, `L3.PRD72.KPR_MUTASI_BANK`, `SETOR_FINAL_BUKTI`. OPS-67 `L2.E12.GTV_SISTEM_AKTUAL`, `SETOR_BANK_TITIPAN_AKTUAL`, `SETOR_BANK_OPERASI_AKTUAL`, `KONFIRMASI_PEMASOK_AKTUAL` (tiga yang terakhir plus GTV berbagi akun utang pemasok), `SALDO_PENAMPUNG_AKTUAL`, `DEPOSIT_KONFIRMASI_AKTUAL`. OPS-75 `L3.OPS75.SETTLEMENT_PENERBIT` (satu kanal lawan seluruh akun piutang usaha), `PIUT_PEMBERI`, `PROVISI_TEKNIK`. PRD-66/65 `COGM_KARTU`, `CUKAI_BAYAR_AKT`, `PITA_DOKUMEN_AKT`, `PPN_HT_SETOR_AKT`, `JAMINAN_GL`; `L3.PRD65.KURS_GL` (seluruh akun selisih kurs lawan memo bahan impor).
- Perbaikan: kelas baru di validator: AKTUAL Rp `arus_saldo = MEMO`, tanpa akun, `sumber_aktual` wajib, catatan "pembanding non-GL"; dikecualikan dari aturan 21 bila hanya mencapai CEK. Pembangkit TB mengabaikannya.
- Siapa: mandor (aturan), lalu kuli membersihkan akun.

**P7-16. E9: laba nilai wajar NW_LR tidak pernah dipajaki saat dilepas di luar bursa; beban terkait penghasilan dikecualikan tetap dikurangkan.**
- Lokasi: `L2.E9.KOREKSI_TOTAL`, `UBAH_LR`, `LABA_LEPAS`.
- Masalah: `UBAH_LR` dikeluarkan dari dasar pajak tiap bulan; saat dilepas, laba akuntansi = hasil − nilai wajar tercatat, sehingga akumulasi kenaikan nilai tidak pernah masuk dasar pajak. Hal serupa: pelepasan NW_OCI (laba ke OCI), bagian laba terakumulasi pada pelepasan EKUITAS, pembalikan penurunan nilai. `BEBAN_TRANS` dan `BEBAN_PENDUKUNG` yang terkait penghasilan final atau dikecualikan masih dapat dikurangkan.
- Perbaikan: lacak harga perolehan fiskal per investee (lembar × harga beli rata-rata); koreksi saat lepas = (hasil − perolehan fiskal) − laba akuntansi, untuk porsi di luar bursa. Atau tulis sebagai batas dengan input koreksi manual.
- Siapa: kuli K13, setelah konfirmasi pajak.

**P7-17. E12: dasar PPN peran agen memakai nilai tagih bruto.**
- Lokasi: `L2.E12.IF_DASAR_PPN = NILAI_TAGIH` untuk semua peran.
- Masalah: untuk agen, PPN terutang atas komisi dan biaya layanan (atau atas dasar nilai lain untuk jasa biro perjalanan), bukan atas nilai transaksi. Pengguna harus menyetel `L1.13.PORSI_KENA_PPN[c]` menjadi rasio komisi supaya benar; porsi itu juga dipakai menggelembungkan piutang.
- Perbaikan: `IF_DASAR_PPN[c]` = komisi neto + biaya layanan untuk kanal AGEN, nilai tagih untuk PRINSIPAL; dasar nilai lain lewat porsi. Perlu konfirmasi aturan berlaku.
- Siapa: kuli K16.

**P7-18. Cukai dan PPN hasil tembakau: tiga kekurangan kecil.**
- (a) `L3.PRD66.CEK_CUKAI_BAYAR` dan `L3.PRD65.CEK_CUKAI_BAYAR` membandingkan cukai timbul (akrual) dengan cukai dibayar (kas). Dengan penundaan, keduanya beda setiap bulan. Bandingkan cukai timbul dengan dokumen pemesanan pita, dan cukai dibayar dengan `ALIRAN − Δ(UTANG_CUKAI)`.
- (b) `L1.14.PIUTANG` menggelembungkan `DASAR_PIUTANG` dengan PPN umum, sedangkan PPN keluaran produk tembakau dihitung dari harga eceran lewat `PPN_HT_SELISIH`. PPN di piutang tidak sama dengan PPN terutang. Kandidat lapis 1: piutang memakai `DASAR_PPN[c] × tarif` untuk bagian PPN.
- (c) Cadangan penurunan nilai persediaan (`L3.PRD66.FSLI_15`, `L3.PRD65.FSLI_14`) hanya memo; baris FSLI-nya ada di spec tetapi bebannya tidak pernah masuk laba rugi. E11 sudah punya polanya (`CAD_NRV`); cetak ke E2 dan E3.
- Siapa: kuli K18; (b) mandor.

**P7-19. Komisi lapis 1 atas kanal yang komisinya dikelola engine hanya dijaga catatan.**
- Lokasi: `L1.8.KOMISI[c] = PDPT_NETO[c] × KOMISI_PCT[c]`; kanal E10 dan E11 (komisi dikapitalisasi), kanal konstruksi dan kompensasi blok konsesi.
- Perbaikan: CEK engine, contoh E10: `MIN(L1.8.KOMISI[c], JUMLAH_o(L2.E10.KOMISI_KAPITAL[o,c]))` harus nol; blok konsesi: `L1.8.KOMISI[c] × PORSI_KANAL_KONSTR[c]` dalam bentuk `MIN` yang sama.
- Siapa: kuli K14, K15, K17.

## 4. Pos yang tidak teruji antarbulan (tugas 4)

Uji satu bulan dengan AWAL nol membuat arus berikut bernilai nol, jadi salah arah atau salah lawan tidak akan terlihat:

| Paket | Arus berakun yang nol di uji satu bulan |
|---|---|
| Lapis 1 (semua) | `BUNGA`, `BUNGA_SEWA`, `REVAL_PINJAMAN`, `REVAL_SEWA`, `EFEK_KURS_KAS`, `SELISIH_KURS`, `SETOR_PPN`. Blok kurs hanya dijaga `beda_awal.py` |
| OPS-64 (E9) | `DIV_PDPT` dan kas dividen, `BUNGA_SURAT`, `BUNGA_ANAK`, semua pelepasan (`LEPAS_PNY`, `LEPAS_NW`, `LABA_LEPAS` bagian nilai tercatat), PPh final |
| OPS-74 (E10) | `AMORT_PL`, `PENY_PERANGKAT`, `AMORT_KOMISI`, `KOMISI_PERP`, `PDPT_AKTIVASI`, `REALISASI_BUNDEL`, `KEDALUWARSA`, `PDPT_PEMELIHARAAN`, `PAKAI_GARANSI`, pelanggan berhenti |
| PRD-72 (E11, E5) | `AKRESI`, `BUNGA_KAP_TOTAL`, `PELEPASAN_TAHAN`, pembayaran refund dan retensi, pemakaian garansi, angsuran atas PPJB awal; `BUNGA_EFEKTIF`, `AKRESI_LIAB`, `AKRESI_PROVISI`, `SETOR_BAGI` |
| OPS-67 (E12) | `POIN_TEBUS`, `POIN_HANGUS`, `PDPT_POIN`, `HANGUS_RP` |
| OPS-75 (E5) | `BUNGA_KAPITAL`, `BUNGA_EFEKTIF`, `AKRESI_LIAB`, `AKRESI_PROVISI`, `SETOR_BAGI` |
| PRD-66 (E2) | `GARANSI_PAKAI` |
| PRD-65 (E3) | `KEM_HAPUS_RP`, `JAMINAN_HANGUS`, kemasan kembali dan hilang |

Hasil uji multi-periode saya (4 bulan; 12 benih × 2 mode kondisi; isian lebar e^−3 sampai e^3): OPS-64, OPS-74, PRD-72, OPS-67, OPS-75, PRD-66 seimbang (selisih relatif terburuk 3,5e-14). PRD-65 tidak seimbang (relatif 0,24), seluruhnya dari P7-1. Tidak ada pos lain yang saya temukan tidak seimbang antarbulan. Ingat batas uji di §0.

## 5. Catatan

- **P7-20. CEK identitas.** Menurut evaluator (di luar lapis 1): OPS-64 `CEK_REGISTER`; OPS-74 `CEK_MUTASI_PERANGKAT`, `CEK_ALOKASI` (E10 dan E8), `CEK_MUTASI_BAHAN`; PRD-72 `CEK_ALOKASI` (dua), `CEK_MUTASI_BAHAN`, `CEK_HAK_AKHIR`, `CEK_PIUT_AKHIR`, `CEK_LIAB_AKHIR`; OPS-67 `CEK_MUTASI_BLOK`, `CEK_ALOKASI`; OPS-75 `CEK_MUTASI_BAHAN`, `CEK_ALOKASI`, tiga CEK akhir masa; PRD-66 `CEK_ALOKASI`, `CEK_MUTASI_BAHAN`, `CEK_MUTASI_JADI`, `CEK_PITA_MUTASI`, `CEK_CUKAI_JADI`; PRD-65 itu semua ditambah `CEK_KREDIT_IKUTAN`, `CEK_MUTASI_IKUTAN`, `CEK_KEM_MUTASI`. Dua titik buta evaluator: (a) `SAMA()` dua nilai acak selalu salah, sehingga CEK berpenjaga STATUS atau `AKHIR_MASA` (`CEK_REGISTER`, tiga CEK akhir masa) terbaca identitas padahal bukan; (b) `AWAL` diisi acak, sehingga CEK mutasi yang identitas menurut aljabar tidak terbaca: `L2.E9.CEK_MUTASI_INVESTASI` nol menurut konstruksi (saya turunkan tangan). `CEK_MUTASI_INVESTASI` tetap berguna sebagai penjaga regresi, tetapi bukan pembanding data; pembanding datanya `CEK_REGISTER`.
- **P7-21. CEK lapis 3 yang hanya menjumlah CEK engine.** OPS-67: `CEK_TIKET_TERBIT_SETEL`, `CEK_UTANG_KONFIRMASI_T`, `CEK_UM_PESANAN`, `CEK_REFUND_MENUNGGU`, `CEK_KOMISI_T`, `CEK_DANA_BANK` mengulang CEK E12 dalam bentuk jumlah. Memenuhi hitungan tie, tidak menambah kendali. M21: CEK tie yang membandingkan Rp dengan jumlah hari tetap 0 gagal (validator tidak memeriksa satuan dua sisi).
- **P7-22. Dokumen.** BP-SKEMA §4 belum memuat nilai atribut baru (BIAYA, EKUITAS, NW_LR, NW_OCI, AGEN, PRINSIPAL, PENGGUNA, MERCHANT, ASET_TAKBERWUJUD, ASET_KEUANGAN, CAMPURAN); validator menerimanya lewat catatan baris atribut. §9 menulis 57 mutasi, log menulis 59. `L1.15.PDPT_BUNGA` belum bercatatan "hanya bunga bank".
- **P7-23. Penyederhanaan yang perlu ditulis di `batas`.** E10: amortisasi aktivasi, komisi, perangkat, dan perangkat lunak memakai saldo awal dibagi umur (saldo menurun, tidak pernah habis); aset kontrak bundel tidak dihapus saat pelanggan berhenti. E11: dana KPR ditahan di aset operasi lain (klasifikasi operasi dapat dipertahankan, tetapi bukan kas dibatasi). E9: titipan kas anak di operasi; jasa pendukung tanpa PPN masukan. E3/E2: pengembalian cukai barang musnah dianggap kas seketika; PPN hasil tembakau diakui saat jual, bukan saat tebus pita. Blok konsesi: pembayaran ketersediaan seluruhnya mengurangi piutang (pendapatan jasa operasi harus lewat kanal biasa); pajak tangguhan atas margin konstruksi tidak ada. Kemasan: penyusutan per putaran memakai harga beli kini, tanpa batas bawah nilai buku.
- **P7-24. Baris arus berakun Kas di engine.** `L2.E11.KPR_CAIR` berakun "Kas dan bank" (ARUS). Kas sudah dibentuk `L1.15.KAS`; pembangkit TB yang menghitung RUMUS berakun bisa menggandakannya. Jadikan MEMO.
- **P7-25. STATUS tidak dipakai di OPS-67.** CEK "hanya bulan AKTUAL" di E12 tidak berpenjaga `L1.1.STATUS`; sah menurut §8, tetapi berbeda dari E9 yang memakai penjaga eksplisit. Seragamkan.

## 6. Daftar mutasi dan hasil

Semua di `/tmp/fable7/mut/<kode>/<paket>`. "Lolos" berarti kesalahan TIDAK tertangkap.

| Kode | Paket | Mutasi salah | Validator | Neraca 1 bulan | Multi-periode |
|---|---|---|---|---|---|
| M01 | OPS-67 | ASUMSI baru bercatatan "hanya penyajian" memotong `IF_HPP` | Lolos (INFO) | Lolos | Lolos |
| M02 | OPS-67 | `SKEN_VOL` diputus dari engine | Lolos (INFO) | Lolos | Lolos |
| M03 | OPS-74 | `AMORT_PL` dibuang dari `IF_PENY_LAIN` | Lolos | Lolos | **Tertangkap** (−87, −159, −299) |
| M04 | OPS-64 | Kas dividen dibuang dari `KAS_TERIMA_OPS` (regresi T1) | Lolos | Lolos | Tertangkap hanya dengan isian terarah (`LEMBAR_JUAL` nol); isian acak murni lolos |
| M05 | PRD-72 | Tagihan kontraktor juga lewat `IF_BELI` (T2) | Lolos | Lolos | Lolos |
| M06 | OPS-67 | Dasar piutang = seluruh nilai tagih (T2) | Lolos | Lolos | Lolos |
| M07 | OPS-74 | Komisi dikapitalisasi dan dibebankan sekaligus (T21a) | Lolos | Lolos | Lolos |
| M08 | PRD-72 | Tanda koreksi fiskal pendapatan final dibalik | Lolos | Lolos | Lolos |
| M09 | PRD-66 | Pita cukai ikut `IF_BELI` (T11) | Lolos | Lolos | Lolos |
| M10 | OPS-75 | Biaya konstruksi ditambah ke `BLOK_CAPEX` (T8) | Lolos | **Tertangkap** | Tertangkap |
| M11 | PRD-72 | PPh final tidak pernah disetor | Lolos | Lolos | Lolos |
| M12 | OPS-64 | `IF_OCI_INVESTASI` dinolkan | **Tertangkap** (berakun tidak sampai laporan) | Tertangkap | Tertangkap |
| M13 | OPS-67 | Pembanding non-GL diberi akun Kas dan bank | Lolos | Lolos | Lolos |
| M14 | PRD-72 | `IF_BUNGA_DIKAPITALISASI` dinolkan, bunga tetap masuk persediaan (T3) | Lolos | Lolos | Lolos |
| M16 | OPS-74 | `DASAR_PPN_MASUKAN` = seluruh `IF_CAPEX_LAIN` (T9) | Lolos | Lolos | Lolos |
| M17 | OPS-67 | Kas dibatasi diekspor dua kali | Lolos | Lolos | Lolos |
| M18 | OPS-75 | Pendapatan konstruksi ikut dasar piutang (T8) | Lolos | Lolos | Lolos |
| M19 | PRD-72 | Lapis 1 di salinan paket: `DASAR_PPN_MASUKAN` dibuang dari PPN masukan | Lolos | Lolos | Lolos |
| M20 | OPS-64 | Lapis 1 di salinan paket: input diputus lalu ditandai "dibaca engine" | Lolos (INFO) | Lolos | Lolos |
| M21 | PRD-72 | CEK tie membandingkan Rp dengan jumlah hari | Lolos | – | – |
| M22 | OPS-64 | Bagian laba asosiasi tidak dikoreksi fiskal (T6) | Lolos | Lolos | Lolos |
| M23 | PRD-65 | Cukai mode keluar pabrik dibuang dari `IF_HPP` | **Tertangkap** (arus beban tidak sampai laba) | Lolos | (tercampur P7-1) |
| FIX1 | PRD-65 | Perbaikan usulan P7-1 (bukan mutasi salah) | 0 gagal | Seimbang | Seimbang |

Ringkas: dari 22 mutasi salah, validator menangkap 2, uji neraca satu bulan menangkap 2, uji multi-periode menambah 2. Tujuh belas lolos semuanya; semuanya jenis "seimbang tetapi salah" (hitung ganda, salah pajak, salah klasifikasi) atau celah pengecualian validator.
