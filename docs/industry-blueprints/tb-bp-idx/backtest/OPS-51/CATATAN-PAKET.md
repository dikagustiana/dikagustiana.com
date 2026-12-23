# CATATAN PAKET OPS-51 (engine E5) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Sekolah berasrama: 24 rombel × 30 kursi (Februari dibuka 1 rombel tambahan untuk daftar tunggu), asrama 60 kamar × 4 tempat tidur. Golongan siswa (kanal): reguler (potongan saudara 2%) dan beasiswa (potongan 50%, termin 45 hari). Pendapatan: SPP + uang pangkal per bulan masa studi (3 tahun), asrama, ekstrakurikuler, katering, buku dan seragam. Guru dan pengasuh bergaji bulanan (SDM langsung), honor jam lebih per kursi (borongan), pelatih per peserta. Jasa pendidikan bukan objek PPN: porsi kena PPN dan PPN masukan diisi nol.
Pendapatan Rp2,09 M (Jan), 2,04 M (Feb), 1,87 M (Mar); laba bersih 0,48 M, 0,44 M, 0,30 M. Kas akhir 2,25 M, 2,81 M, 2,04 M (dividen 1 M di Maret). Tanpa nama perusahaan, orang, merek, atau kota.

Masukan dibuat `skenario_ops51/tulis_masukan.py`. Lapis umum disalin dari OPS-40 (baris tanpa kanal); SDM, beban umum, register aset, pinjaman, pajak, dividen ditulis ulang. Saldo laba pembuka = penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: 31 dari 31 baris ASUMSI L3.OPS51. `LULUS_PCT` diisi nol (tidak ada kelulusan Jan–Mar) tetapi dibuat isian hidup di workbook (`HIDUP`) dan diuji di uji ubah (Mar 10%).
- Siswa awal Feb dan Mar diisi sama dengan siswa aktif bulan sebelumnya, dihitung di skrip dengan rumus registry lalu dibulatkan (lihat celah 1).
- Tidak dihidupkan: 5 baris AKTUAL (kuota PPDB, siswa sistem, siswa lunas, siswa menunggak, jam mengajar tercatat). Semua bulan BP, sehingga 4 CEK lapis khusus dan `PORSI_MENUNGGAK` tidak dinilai dan tidak tampil.
- Engine diisi langsung (tanpa pengisi L3): basis upah, hari tutup asrama (Mar 3 hari), luas, jam alat per unit, jam orang per tempat tidur asrama, jam orang per hari, HC harian, DIO bahan, gas per peserta katering, beban jual reguler (tes calon siswa), porsi bersama, pool overhead.
- Kapasitas: Januari kursi penuh, 6,5 calon siswa ditolak. Maret okupansi gabungan 88,2% < normal 90%, faktor serap 0,980, kapasitas menganggur Rp8,4 jt. Tarif pool mengikuti kegiatan diisi: listrik dan pemeliharaan per jam alat, air per unit-waktu terjual.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal 1e-17). Galat: tidak ada, termasuk di pos memo. Satu peringatan: `STOK_TARGET` BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai bernilai nol (mutasi bahan sisa 1e-20). CEK lapis khusus dan CEK pembanding GL bernilai tidak nol tetapi berstatus "TIDAK dinilai" (merujuk AKTUAL kosong; celah dikenal: tidak dijaga status bulan).
- `tb_rekon.csv`: beda hanya `UTANG_PPH` sebesar PPh 25 kumulatif (pola sama OPS-40/43/48).

## Bukti workbook (`model/`)
- `uji_ops51.sh`: LibreOffice 0 galat (2141 rumus); Excel lawan mesin 1776 dari 1776 sel cocok; cek neraca 0 dan jumlah cek hitungan 0 tiap bulan (peringatan batas operasi Jan = 7, calon siswa ditolak dibulatkan).
- `uji_ubah_ops51.py`: 6 kasus, semua cocok penuh; 5 kasus menyentuh input lapis khusus, kasus ke-6 engine dan skenario.
- Regresi `uji_ops40.sh` di akhir: 2187/2187 lawan mesin, 114/114 lawan kunci.
- Berkas bersama: tidak ada yang diubah. `susunan_ops51.py` melebur `L1.11.NILAI_BUKU` (hanya di susunan paket) agar `F_GEDUNG` dapat ditampilkan.

## Celah registry yang ditemui (tidak diubah)
1. `SISWA_AWAL[c]` isian bulanan, tidak terhubung ke siswa aktif (`TERJUAL`) bulan lalu. Penyusun harus menyalin sendiri; tanpa itu keluar, lulus, dan ditolak tidak terbawa ke bulan berikut.
2. Uang pangkal dihitung dua kali di penagihan: `TARIF_EFEKTIF` memasukkan `UP_BULAN` untuk SEMUA siswa, tetapi `IF_DASAR_PIUTANG` hanya mengurangkan `DIAKUI_MUKA`, yang (GARIS_LURUS mode kohort) hanya mengamortisasi uang pangkal yang diterima di dalam horizon. Bagian uang pangkal siswa lama (sudah dibayar, ada di saldo pembuka `SALDO_MUKA`) ditagih lagi sebagai piutang SPP: sekitar Rp220 jt per bulan di skenario ini, dan diakui muka hanya Rp9–13 jt. Akibatnya `SALDO_MUKA` pembuka Rp3,75 M tidak pernah turun, sementara piutang dan kas terlalu besar. Tidak diakali dengan angka masukan.
3. Akibat celah 2: `F_SPP + F_PANGKAL` (Rp1,02–1,03 M) tidak sama dengan pendapatan kursi (Rp1,23–1,24 M); pos menurut fungsi tidak menjumlah ke laporan.
4. `UANG_PANGKAL_TERIMA = UANG_PANGKAL × SISWA_BARU` tidak dikurangi `POTONGAN_PCT` dan tidak mengikuti siswa baru yang ditolak karena kursi penuh (dasarnya siswa baru sebelum penjatahan kapasitas).
5. `CEK_KUOTA` memakai kursi tersedia dikurangi siswa lanjut, sehingga di bulan BP bernilai sisa kursi (mis. 22,68 di Januari), bukan nol; ikut celah dikenal tentang cek pembanding aktual.
6. `GURU_FTE = L1.9.HC[k=LANGSUNG]` juga menghitung pengasuh asrama (SDM langsung yang sama), sehingga `SISWA_PER_GURU` terlalu kecil. Registry tidak memisahkan guru dari pengasuh.
7. Lapis umum: PPN per kanal, bukan per layanan; buku dan seragam koperasi tidak dapat dikenai PPN terpisah dari jasa pendidikan (sama dengan celah 8 OPS-48 untuk PPN masukan).

Celah dikenal (dirujuk saja): pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## Yang belum selesai
- Kunci hitung tangan OPS-51: belum ada.
- `KEBIJAKAN.md` masih kerangka (bagian B–E belum ditulis; bukan bagian tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-51 belum ada.
- Celah 2 perlu keputusan pemilik registry (mis. dasar tagihan mengurangkan seluruh `UP_BULAN`, atau amortisasi saldo muka pembuka).
