# CATATAN PENULIS KEBIJAKAN PRD-60 (tertutup; tidak dibaca penyusun kunci)

Data REKAAN. Engine E7 tunggal + lapis khusus PRD-60. Registry E7, L1, dan L2-IF paket ini identik dengan OPS-46 (diperiksa dengan diff); yang baru hanya lapis khusus (denda, harga dolar, kapitalisasi pengembangan, jam orang langsung dalam jam) dan blok yang hidup.

## Berkas
- `KEBIJAKAN.md` disusun `bangun_kebijakan.py` dari `bagian_A.md`, `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md`. Kerangka asli disimpan di `KEBIJAKAN-kerangka-asli.md`.
- `POS-RINCI.csv` (40 pos) ditulis `buat_pos_rinci.py`; label, dimensi, satuan disalin dari registry.
- `MUTASI.csv` (22 mutasi; 27 sejak revisi 10) ditulis `buat_mutasi.py`; `bukti_mutasi.py` menghitung ulang tiap mutasi lewat bendera di `hitung_tangan.py`: 22 dari 22 mengubah pos laporan (dan sebagian pos rinci). Ini bukti hitung tangan, bukan mesin; mandor tetap menjalankan `uji_mutasi_kunci.py`.
- `periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT, id Saldo awal ada di POS-SALDO, semua 144 input engine dan L3 disebut, tanpa penanda dan tanpa fungsi rumus di dokumen, POS-RINCI cocok registry, MUTASI terbaca parser.

## Hitung tangan lawan mesin
`hitung_tangan.py` menghitung dari kalimat KEBIJAKAN dan `masukan/` (tanpa membaca rumus registry), lalu dibandingkan dengan `/tmp/s7/f/PRD-60/hasil.csv` dan `tb_akhir.csv` buatan mandor. Mesin tidak dijalankan.
- POS-LAPORAN: 41 pos × 3 bulan = 123 sel, **123 cocok**.
- POS-RINCI: 40 pos, 306 sel (semua sel yang ada di hasil mesin), **306 cocok**.
- Akun TB laba rugi (arus bulanan dari tb_akhir): 64 akun × 3 = 192 sel, **192 cocok**.
- Pos antara lain (biaya SDM, pool, memo lapis khusus, dsb.): 261 sel, cocok.
Toleransi 0,5 rupiah. Tidak ada selisih yang perlu dijelaskan.

Kalimat yang dibetulkan selama pemeriksaan: tidak ada yang beda angka; kalimat disusun dari pola OPS-46 lalu disesuaikan dengan registry paket ini sebelum hitung tangan, dan hitung tangan langsung cocok.

## Keraguan atas rumus (rumus tidak diubah; kebijakan menggambarkan apa adanya)
1. **Denda mengurangi setiap termin dan dasar uang muka.** `HARGA_KONTRAK_NETO` mengisi `NILAI_KONTRAK_LANGSUNG`, jadi `TERMIN_BRUTO` = nilai efektif neto denda × porsi termin dan `UM_DITERIMA` = nilai awal neto denda × porsi. Dalam praktik denda biasanya dipotong di pembayaran akhir, dan uang muka dihitung dari harga nominal. Mutasi "termin dari harga nominal" menangkap pilihan ini.
2. **Memo denda tidak konsisten dengan pengakuan pendapatan.** `FSLI_19` ("pengurang pendapatan – denda") = Σ PDPT_POC ÷ NILAI_EFEKTIF × DENDA_ESTIMASI; ia tidak memuat penyesuaian kumulatif saat denda naik di Februari (penurunan 300 jt × persentase penyelesaian kumulatif diakui sekaligus lewat PDPT_POC). `FSLI_15` berlabel "liabilitas denda" padahal tidak ada saldo liabilitas. Keduanya memo.
3. **(Selesai di revisi 10; keadaan lama.) TB tidak seimbang karena biaya perbaikan garansi.** `L3.PRD60.BIAYA_PERBAIKAN_GARANSI` punya akun penampung "Provisi garansi produk" (`K18_PROVISI_GARANSI`), padahal nilainya sudah mengurangi `L2.E7.PROVISI_PEML` (akun `PROVISI_PEMELIHARAAN`). Akibatnya TB akhir menyimpang −40 jt (Feb) dan −95 jt (Mar); pos laporan dan cek neraca tidak terdampak. Kebijakan O.2 menyebutnya supaya penyusun kunci tidak bingung bila menulis baris `AKUN:`.
4. **Saldo pembuka aset pengembangan tidak pernah diamortisasi** (GARIS_LURUS mode kohort hanya mengamortisasi kapitalisasi dalam horizon). Saldo pembuka 0 di masukan ini, jadi tidak terdampak; ditulis di K-29b.
5. **Kebutuhan bahan tidak berdimensi kontrak** (`KOEF[i,m]`): kontrak purna jual memakai kit, avionik, dan suku cadang yang sama per unit produksi dengan kontrak serial, sehingga peta persediaan suku cadang (`FSLI_8`) tidak memisahkan bahan purna jual.
6. `L3.PRD60.PORSI_INTERNAL_C` berlabel "pihak berelasi dalam grup" tetapi mengisi `L2.E7.PORSI_INTERNAL` (eliminasi antar-engine: dikurangkan dari pendapatan, beban pokok, piutang, utang, PPN). Kosong di masukan; kebijakan O.3 menyebut akibatnya bila diisi.
7. Efek kurs bahan impor (`KURS_BEDA_MEMO`, `FSLI_16` "beban selisih kurs") tidak pernah masuk laba rugi; harga bahan sudah memakai kurs bulan itu, jadi persediaan dinilai pada kurs bayar. Konsisten, tetapi label peta menyesatkan.
8. Kapitalisasi pengembangan diambil dari pool 1 dan 2 **sebelum** pemisahan tetap/variabel dan faktor serap: bagian yang dikapitalisasi tidak ikut beban kapasitas menganggur di Januari (utilisasi di bawah normal). Termasuk THR, bonus, dan BPJS kelompok itu.
9. `PEMILIK_R1..R3` terikat ke nama kontrak lewat `masuk_ke` (`L2.E7.PEMILIK[r=kontrak produksi serial]`, dst.); mengganti nama anggota kontrak memutus isian kelompok pelanggan tanpa galat (selektor ke anggota tak ada menjadi 0 + peringatan).
10. Celah lama yang hanya dirujuk: cek pembanding L3 tidak dijaga status bulan; pembagi tanpa jaga di memo (`TARIF_JAM_MEMO` dijaga, `FSLI_19` dijaga, tetapi `PROGRES_KUM`, `HARGA_KONTRAK`, `FAKTOR_SERAP` tidak).

## Mutasi yang hanya tertangkap pos laporan (tidak oleh pos rinci)
- amortisasi pengembangan tidak masuk laba rugi lain;
- amortisasi pengembangan tidak masuk penyusutan total;
- kapitalisasi pengembangan dikenai PPN masukan;
- dasar PPN keluaran tanpa uang muka diterima.
Tidak ada mutasi yang hanya tertangkap pos rinci.

## Cabang tak teruji (oleh masukan ini)
- Nilai kontrak dari RAB (nilai kontrak langsung kosong) dan pengunciannya sejak kontrak berlaku, markup, potongan negosiasi, skenario harga: ketiga kontrak selalu bernilai langsung dari lapis khusus.
- Seluruh blok VO (volume, harga VO kosong lawan diisi, porsi sah) dan VO kumulatif.
- Batas denda mengikat (denda terbesar 4% < batas 5%); perubahan denda pada bulan tanda tangan (kontrak purna jual tanpa denda).
- Batas atas persentase penyelesaian 1 (kontrak purna jual mencapai tepat 1 karena progres 100% membuat sisa nol, bukan karena dibatasi) dan EAC nol.
- Kerugian kontrak: EAC selalu di bawah nilai efektif; beban dan provisi kerugian nol, pembalikan tidak teruji.
- Batas pelunasan uang muka mengikat secara ketat (Maret purna jual: saldo = termin × porsi, sama besar).
- Jumlah bahan diterima dibatasi nol (penerimaan selalu positif); harga rata-rata dengan pembagi nol.
- Item berbasis BORONG dan tarif borongan.
- Pool tanpa basis (masuk beban kapasitas menganggur) dan bagian mengikuti kegiatan tanpa basis; jam tersedia nol.
- Biaya dari engine lain, porsi penjualan internal, varians biaya (bulan AKTUAL), semua pembanding dan cek AKTUAL.
- Masa amortisasi pengembangan kosong; saldo pembuka aset pengembangan tidak nol.
- Pendapatan bulanan negatif (dan komisi serta beban garansi negatif); provisi garansi negatif.
- Pelunasan revolver dari saldo positif (revolver baru ditarik Maret); dua revolver.
- Revaluasi valas pinjaman, sewa, dan kas (porsi valas kosong); laba selisih kurs lapis umum.
- PPh badan lebih bayar (PPN lebih bayar teruji di Februari); rugi fiskal awal; PPh final.
- Semua input skenario (L1.17), setoran modal, derivatif, kas dibatasi, piutang talangan, uang muka pelanggan lapis umum.
- Shift tambahan: engine E7 tidak punya blok ini.

## Revisi 10
Bagian ini mengalahkan bagian di atas bila bertentangan. Angka di atas (192 sel akun, 22 mutasi) adalah keadaan sebelum revisi.

**K-nn yang berubah:** pembuka bagian B, K-11, K-12, K-29b; O.1 (definisi `NILAI_KONTRAK_AWAL` dan `KAPITAL_PENGEMBANGAN`), O.2 (akun `KAPITALISASI_BIAYA` masuk, `K18_PROVISI_GARANSI` keluar, kalimat keseimbangan TB dan isi `SALDO_LABA`), O.3 (penanda kontrak berlaku, saldo awal memo). Potongan `bagian_BE.md` dan `bagian_OP.md` yang diubah, lalu dirakit ulang; sebelum disunting, rakitan sama byte demi byte dengan KEBIJAKAN lama. Perakit hanya membaca `tertutup/` paket ini. Salinan lama: `KEBIJAKAN-sebelum-revisi10.md`.

**Pos rinci:** tidak ada yang diganti; 40 id masih hidup dan cocok registry.

**Mutasi (27):** dua diganti (pool SDM tidak langsung tidak dikurangi kapitalisasi; kapitalisasi tanpa SDM staf). Lima baru: pool staf tidak dikurangi kapitalisasi; bagian tenaga tidak langsung tanpa porsi kapitalisasi; bagian staf memakai biaya SDM umum; nilai kontrak langsung ikut terkunci; perbaikan garansi tidak mengurangi provisi. Semua potongan `lama` ada di rumus sekarang dan rumus hasilnya terbaca parser; menurut hitung tangan 27 dari 27 mengubah pos laporan. Mesin tidak dijalankan. `MUTASI.csv` di akar paket masih salinan lama; tidak disentuh.
Pengunciannya sendiri (cabang dari anggaran, `KONTRAK_BERLAKU`) tidak bisa dimutasi dengan akibat angka, karena ketiga kontrak bernilai langsung. Mutasi "nilai langsung ikut terkunci" menguji kebalikannya.

**Hitung tangan lawan mesin sesudah revisi** (`hitung_tangan.py` diperbarui; kini juga menghitung akun neraca):
- pos laporan 123 dari 123; pos rinci 306 dari 306;
- akun TB laba rugi 195 dari 195 (65 akun, termasuk `KAPITALISASI_BIAYA`); akun TB neraca 126 dari 126 (42 akun, saldo akhir);
- tidak ada akun TB mesin yang tanpa hitung tangan, dan sebaliknya.
- `KAPITALISASI_BIAYA` kumulatif: 91.551.116 / 183.102.233 / 274.653.349 (kredit).
- Pembanding `/tmp/dasar10` dan `/tmp/s7/f`: selain dua akun itu tidak ada akun TB yang berubah, dan tidak ada nilai lama di `hasil.csv` yang berubah; hanya bertambah tiga baris baru.

**Sisa selisih TB:**
- Jumlah akun neraca nol di ketiga bulan (dulu -40 juta di Februari dan -95 juta di Maret karena `K18_PROVISI_GARANSI`).
- Jumlah akun laba rugi + laba bersih kumulatif = 339.516.789 di ketiga bulan, persis saldo `IDLE`. Angka ini **kumulatif**: beban menganggur hanya timbul di Januari (faktor serap 0,585), sedangkan Februari dan Maret nol. Jadi bukan 339,5 juta baru tiap bulan. Bagian pool yang tidak terserap sudah ada di akun sifatnya, lalu dicatat sekali lagi di `IDLE` tanpa akun lawan. Menunggu keputusan pemilik; pos laporan tidak terdampak.

**Keraguan baru atas rumus:**
1. Penanda kontrak berlaku di bulan pertama bergantung pada saldo pembuka buku pesanan yang tidak nol. Kontrak lama yang buku pesanannya sudah habis, atau yang saldo pembukanya lupa diisi, tidak pernah terkunci, sehingga nilai kontrak dari anggarannya tetap bergerak.
2. Kontrak bersaldo pembuka terkunci pada nilai anggaran Januari, bukan pada harga kontrak yang sebenarnya disepakati. Mengisi saldo pembuka nilai kontrak awal saja tidak berpengaruh; penanda berlaku pembukanya harus ikut diisi 1.
3. Bila nilai kontrak langsung hanya diisi di sebagian bulan, bulan yang kosong sesudah kontrak berlaku memakai nilai bulan sebelumnya. Di paket ini tidak terjadi karena lapis khusus selalu mengisinya.
Ketiganya laten di masukan ini.

## Revisi 11 (kalimat saja)

**K-nn yang berubah:** K-17 (R-a10); K-31, K-33, K-37 (R-a22); K-14 hanya kalimat. O.1 dan O.2 baris `IDLE`, O.3 paragraf porsi penjualan internal, P(b) upah langsung. Keraguan 6 di atas selesai: `L3.PRD60.PORSI_INTERNAL_C` sudah dihapus dari registry.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN.md yang ada. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Naskah lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan.** `periksa_rev11.py`: 5.160 sel lama dibanding, 0 beda; 6 sel hilang, semuanya `PORSI_INTERNAL_C` yang dulu nol; 3 sel baru (`SDM_TANPA_JAM`), nol. Beban menganggur per bulan dan akun `IDLE` kumulatif: 6 dari 6. Jumlah akun neraca nol dan sisa akun laba rugi = `IDLE` di ketiga bulan. Kalimat lawan rumus registry pada angka coba-coba, termasuk jam orang nol: 9 dari 9; mesin tidak dijalankan untuk cabang itu. `hitung_tangan.py` (K-31 diperbarui): laporan 123 dari 123, rinci 306 dari 306, akun laba rugi 195 dari 195, akun neraca 126 dari 126. `periksa_penulis.py` lulus.

**Mutasi:** 27 lama masih terpasang tepat sekali. Ditambah satu: "tenaga langsung masuk beban menganggur walau ada jam orang". `bukti_mutasi.py`: 28 dari 28 mengubah pos kunci menurut hitung tangan. Uji dengan mesin bagian mandor.

**Keraguan baru.**
1. Ambangnya tajam. Satu jam orang saja sudah memindahkan seluruh biaya tenaga langsung ke kontrak, sedangkan nol jam memindahkannya seluruhnya ke beban menganggur. Bulan dengan sedikit jam tetap membebani kontrak dengan waktu yang tidak terpakai dan ikut menaikkan persentase penyelesaian.
2. Bila cabang ini hidup, biaya tenaga itu tercatat dua kali di TB (akun gaji dan `IDLE`), seperti isi `IDLE` yang lain, sehingga sisa TB laba rugi membesar. Menunggu keputusan pemilik soal akun lawan.
