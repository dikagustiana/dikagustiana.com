# CATATAN PENYUSUN KUNCI: PRD-16 (REKAAN)

Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-16 dan masukan yang sudah ada di `masukan/` (dibaca saja, tidak diubah; sesuai TAMBAHAN-KUNCI-G butir 1, butir "hasilkan masukan" dan "syarat skenario" kartu tidak berlaku). Bahan lain: `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta pola PRD-01 (`skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`, `PRD-01/CATATAN-PENYUSUN.md`, `PRD-01/kunci.csv`). Skrip: `/home/claude/skenario_prd16/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).

## A. Independensi

1. Tidak ada berkas `registry-*.csv`, folder `paket/`, `paket-lama/`, `tertutup/`, `CATATAN-PAKET.md`, isi `skenario_prd16/` selain folder `kunci/` buatan sendiri, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, berkas `.xlsx`, atau isi `/tmp` yang dibuka, dicari, atau dijalankan. Tidak ada mesin hitung yang dijalankan selain skrip sendiri.
2. Pengakuan: `TAMBAHAN-KUNCI-G.md` terbaca utuh dengan satu perintah `cat`, jadi bagian "Untuk PENULIS KEBIJAKAN" dan "Pelajaran gelombang 1" ikut terbaca walau tugas hanya mengizinkan bagian "Untuk PENYUSUN KUNCI". Isinya arahan proses (bukan rumus). Satu kalimat di "Pelajaran" (upah harian dan borongan engine tidak memuat biaya shift; biaya shift baru ditambahkan di lapis umum) sama dengan definisi `L2.E3.UPAH_VARIABEL` di KEBIJAKAN O.1, jadi tafsiran B-4 tidak bergantung padanya.

## B. Kalimat kebijakan yang ambigu atau kurang, tafsiran yang dipakai, pos terpengaruh

1. **K-15a, nilai kontrak skalar.** `L3.PRD16.NILAI_KONTRAK` dan `PCT_SELESAI` tidak berindeks; dipakai hanya untuk kanal proyek dan kontraktor (sesuai `masuk_ke`). Kanal distributor: penagihan, progres, aset dan liabilitas kontrak nol. Penagihan kanal proyek = neto semua produk kanal itu (batang + lembaran + struktur). Terpengaruh: `PDPT_PROGRES`, `TERMIN_BULAN`, `SALDO_*_KONTRAK`, `L1.15.PENDAPATAN`, MK aset/liabilitas, akun `K3_*`.
2. **K-31, cakupan bagian tetap.** Faktor serap Januari 0,8171 dikenakan ke bagian tetap kesepuluh pool (termasuk 80% SDM tidak langsung, staf pabrik, penyusutan pabrik termasuk hak guna). Bagian mengikuti kegiatan, upah langsung, dan energi tidak terkena. Terpengaruh: `IDLE`, `OVH_PRODUK`, `L1.15.HPP` Januari.
3. **K-22a, shift.** Jam per shift memakai jumlah lini; shift dibuka = min(cadangan; ⌈kekurangan ÷ jam per shift⌉); biaya = 45 jt × indeks upah 1,05. Terbuka 1 shift rolling mill di Februari dan Maret (sesuai kalimat kebijakan). Terpengaruh: `SHIFT_AKTIF`, `BIAYA_SHIFT`, `UPAH_PRODUK`, utang gaji, akun `UPAH_HARIAN`.
4. **K-52 lawan O.1 `UPAH_VARIABEL`.** `UPAH_VARIABEL` = upah harian slitting + borongan fabrikasi tanpa biaya shift; akun `UPAH_HARIAN` dan dasar utang gaji memuat biaya shift. Biaya shift tidak menambah dasar BPJS, THR, bonus.
5. **K-52, ton keluar BORONG.** Ton keluar fabrikasi = volume produksi baja struktur (tahap terakhir). Tarif borongan per produk kosong.
6. **K-21/K-20a, tahap tak dilalui.** Ton masuk, jam, energi, scrap nol; `INPUT_STASIUN` ditulis nol untuk delapan pasangan itu. Rendemen furnace = 1 − scale loss hanya untuk baja batang.
7. **K-24, pekerjaan ulang.** Faktor (1 − 3%) hanya pada bahan utama plat dan profil; kawat las dan kemasan dihitung dari volume produksi penuh. Terpengaruh: `PAKAI_M`, `BELI_RP`, `SALDO_BAHAN` plat.
8. **K-25, potongan lot.** Harga = harga ÷ (1 − lot), hanya billet (1%) dan coil (0,5%); tonase tidak berubah. `HARGA_BAHAN` adalah harga beli bulan itu, bukan rata-rata.
9. **K-26, hari stok billet.** Target stok akhir memakai hari stok bulan itu (25 / 25 / 30) dan pemakaian bulan berikut (Maret: Maret sendiri).
10. **K-23a/K-23b, NRV.** NRV memakai harga scrap bulan terbentuk; saldo awal scrap bercampur lewat rata-rata tertimbang. Pendapatan scrap pada harga penuh; beban olah 8% dari pendapatan, masuk beban penjualan, dasar PPN masukan dan utang lain-lain, **tidak** masuk dasar akrual (K-66 tidak menyebutnya).
11. **K-29a/K-66/K-81.** Bagian mengikuti kegiatan pool 4–6 masuk overhead tunai, akrual, PPN masukan, utang lain-lain, dan akun `OVH_LISTRIK`, `OVH_AIR`, `OVH_PEML_MESIN`. Pengiriman dan promosi tidak masuk akrual.
12. **K-82†, K-84†.** Saldo PPN dan utang PPh bertanda seluruhnya di liabilitas modal kerja (beda dari PRD-01 yang memecah ke aset). Setoran PPN = kurang bayar bulan lalu bila positif. Terpengaruh: `MK_ASET`, `MK_LIAB`, arus kas operasi, `SALDO_PPN`, `UTANG_PPH`.
13. **K-65†, dibayar di muka pembuka.** Cicilan = 24 jt ÷ masa manfaat 12 = 2 jt per bulan (sisa masa awal kosong), ditambah 36 jt ÷ 12 dari pembayaran Januari.
14. **K-62/K-63.** Mesin las disusutkan mulai Februari: (650 jt − 50 jt) ÷ 96. Truk dilepas Maret tanpa penyusutan Maret; rugi = 450 jt − (900 jt − 366,67 jt). Penyusutan lini furnace berjalan dari register (akumulasi awal diterima apa adanya walau tidak sama dengan umur berjalan).
15. **K-64†.** Nilai kini anuitas di muka dihitung dari pembayaran bulan itu; pembayaran sama di Februari dan Maret sehingga nilainya tetap.
16. **K-55, batas kosong.** JHT, JKK, JKM tanpa batas; Kesehatan dibatasi 12 jt, JP 10 jt (mengikat untuk UMUM: dasar 10,5 jt).
17. **K-10a, pasangan tanpa volume.** Harga daftar baja struktur × distributor = (23 jt + premi kosong 0) × 0,998 = 22.954.000 (memo); `PDPT_NETO` pasangan itu nol.
18. **Saldo pembuka aset tetap** dibaca dari `saldo_awal.csv` (`L1.11.HARGA`, `L1.11.AKUM`); nilainya sama dengan `L1.11.HARGA_AWAL`/`AKUM_AWAL` di `isian.csv`.
19. **Akun TB (`AKUN:`).** Neraca: saldo akhir; laba rugi: kumulatif sejak Januari menurut O.2, debit positif. `UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = −(awal + beban pajak kini kumulatif) dan `PPH25` = angsuran kumulatif (pola PRD-01, KONTRAK butir 9). `GAJI_POKOK` termasuk lembur lima kelompok. `LABA_JUAL_ASET` rugi tampil debit. Akun bernilai nol sepanjang horizon (LISTING, VARIANS, PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, JASA_MANAJEMEN, PROVISI_BEBAN, akun blok tak dipakai) dan `SALDO_LABA`, `ASET_PAJAK_TANGGUHAN`, `PROVISI`, `AKUM_OCI` **tidak** ditulis. Selisih pada baris `AKUN:` laba rugi sebaiknya dibaca dulu sebagai beda penyajian.
20. **K-103.** Arus kas operasi memakai perubahan MK bertanda (termasuk aset/liabilitas kontrak dan PPN/PPh bertanda); kas Januari dihitung dari neraca pembuka.

## C. Pos yang dilewati

Tidak ada. Semua 41 pos POS-LAPORAN × 3 bulan dan 40 id POS-RINCI × semua anggota × 3 bulan terhitung. Pos memo bagian O di luar POS-RINCI tidak ditulis (bukan kewajiban kunci).

## D. Syarat P

Tidak berlaku (TAMBAHAN-KUNCI-G butir 1). Pembagi wajib tidak nol pada masukan ini (kapasitas normal 0,85, jam orang total, hari kalender) positif; tidak ada pembagi rata-rata yang nol.

## E. Tidak teruji oleh masukan ini, atau belum selesai

1. Skenario L1.17, valas, PPh 29, rugi fiskal, pajak tangguhan, provisi, uang muka, pengukuran kembali imbalan kerja, setoran modal, pencairan pinjaman, biaya bersama entitas: semuanya kosong; kode menanganinya menurut kebijakan tetapi tidak teruji.
2. Batas shift cadangan tidak mengikat (kebutuhan 1, cadangan 1). Hanya rolling mill punya cadangan.
3. Posisi kontrak berpindah dari liabilitas ke aset di Maret (teruji); kanal distributor tanpa kontrak.
4. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; pemeriksaan silang yang benar-benar terpisah hanya identitas di bagian 7 (neraca, kas metode langsung, neraca massa, mutasi, alokasi habis, kontrak).

## Revisi 11

1. **Yang berubah di kebijakan.** K-34 dan K-17 berganti kalimat saja; bagian O menambah akun BIAYA_DISERAP. Cara menghitung biaya produksi tetap, dan masukan tidak berubah.
2. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (pengurang beban, kredit, kumulatif, tanpa saldo pembuka), Januari / Februari / Maret: -636.419.051 / -1.432.370.221 / -2.291.227.116. Arus sebulan = minus (upah langsung ke produk + energi proses + alokasi sepuluh pool + bagian mengikuti kegiatan) semua produk; rinciannya di bagian terakhir `KUNCI.md`. K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol, tidak ditulis.
3. **Kontrol TB (pecahan penuh, semua selisih nol tiap bulan).** (1) Jumlah akun neraca termasuk saldo laba = 0. (2) Jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif: -78.928.169 / -539.122.927 / -1.353.068.876 (dari laba bulanan yang sudah dibulatkan; bisa beda satu rupiah dari pembulatan jumlahnya). (3) HPP + AFKIR + HPP_IKUTAN = pemakaian bahan + biaya konversi − kenaikan barang dalam proses, barang jadi, dan produk ikutan. (4) Arus BIAYA_DISERAP = biaya SDM LANGSUNG + energi + sepuluh pool − beban menganggur. Semua akun laba rugi yang bernilai memang sudah ditulis di kunci lama, jadi kontrol butir 2 dihitung langsung atas akun yang ditulis (sebelum dibulatkan).
4. **Bukti yang lain tidak berubah.** Semua 345 baris `kunci.csv` lama (pos laporan dan akun) sama persis dengan yang baru; tambahannya hanya tiga baris BIAYA_DISERAP. `kunci_rinci.csv` sama byte demi byte. Salinan lama: `/home/claude/skenario_prd16/lama10/`.
5. **Skrip.** `hitung.py` (DISERAP dan dua kontrol per bulan di `periksa()`), `tulis.py` (akun baru dan kontrol TB), `kunci_md.py` (bagian baru). `masukan/` tidak disentuh.
6. **Tafsiran.** Tidak ada tafsiran baru yang berisiko: isi akun didefinisikan lengkap dan cocok dari dua arah. Saldo laba tetap tidak ditulis sebagai baris akun, tetapi ikut dijumlah di kontrol neraca.
7. **Berkas terlarang.** Tidak ada yang dibuka. Nama berkas di folder paket dan `skenario_prd16/` (termasuk `tulis_masukan.py`) terlihat lewat daftar isi folder; isinya tidak dibaca.
