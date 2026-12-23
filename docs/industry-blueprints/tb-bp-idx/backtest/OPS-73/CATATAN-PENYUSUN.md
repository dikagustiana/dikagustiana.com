# CATATAN PENYUSUN KUNCI: OPS-73 (REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-73, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` OPS-73 (dibaca apa adanya, tidak diubah), ditambah pola OPS-67 (`KEBIJAKAN.md`, `KUNCI.md`, `kunci.csv`, `CATATAN-PENYUSUN.md`, `skenario_ops67/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_ops73/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (semua dijalankan dengan `python3 -I`). Berkas ini ditulis paling akhir.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, berkas tugas lain, `keluaran*`, hasil mesin, `CATATAN-PAKET.md`, `tulis_masukan.py`. Tidak ada berkas `.xlsx` yang dibuka. Tidak ada apa pun di `/tmp` yang dibaca.
2. **Diakui:** `ls /home/claude/backtest/OPS-73/` dan `ls .../OPS-73/masukan/` dijalankan sekali; keluarannya memperlihatkan **nama** `paket`, `tertutup`, `CATATAN-PAKET.md`, dan `masukan/tulis_masukan.py`. `ls /home/claude/skenario_ops73/` memperlihatkan nama `tulis_masukan.py`. Tidak satu pun dari berkas atau folder itu dibuka atau di-`ls` isinya.
3. Lapis umum disalin dari `skenario_ops67/hitung.py` lalu dicocokkan dengan setiap K-nn OPS-73 (terutama yang bertanda †). Bagian B–E (E12 satu kanal, E10 tiga paket) dan aliran antar-engine K-240..K-243 ditulis baru. Semua angka masukan dibaca dari `masukan/` oleh skrip, bukan diketik ulang.

## B. Kalimat ambigu atau kurang, tafsiran yang dipakai, pos terpengaruh

1. **Baris `AKUN:` untuk biaya SDM dan tenaga teknologi E10 (paling berisiko).** (Digantikan revisi 10, lihat bagian E: akun lawan sekarang ada dan neraca saldo tertutup nol.) Kebijakan tidak menyebut akun TB untuk biaya yang dikapitalisasi. Saya menulis akun SDM menurut sifat (`GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*`) bruto seluruh kelompok, `K14_BEBAN_RD` = beban penelitian dan pengembangan, dan `IDLE` = beban menganggur E12 + E10. `IDLE` dan `K14_BEBAN_RD` diperlakukan sebagai reklasifikasi biaya yang sudah ada di akun SDM/penyusutan/overhead (pola OPS-67). Akibatnya neraca saldo dari baris `AKUN:` tertutup dengan selisih tepat sebesar biaya pengembangan yang dikapitalisasi kumulatif (diuji `assert`), karena tidak ada akun lawan kapitalisasi di AKUN-TB. Pos `L1.15.*` tidak terpengaruh. Selisih di baris-baris ini dibaca sebagai beda penyajian lebih dulu.
2. **Eliminasi.** `AKUN:ELIMINASI` (jenis memo) tidak ditulis. `K16_PDPT_KOMISI` memuat komisi atas voucher (sebelum eliminasi) dan `K14_HPP_PASOKAN` memuat biaya pasokan bruto; karena keduanya sama, eliminasi tidak mengubah laba.
3. **`L2.E12.UPAH_VARIABEL`** (label "upah pemandu dan tenaga lepas harian") = upah harian K-52 **penuh**, sebelum dibagi 45/55 (K-243 menyebut ekspor upah harian E12 tanpa porsi). Bila mesin memakai bagian E12 saja, selisihnya 55% di pos ini saja.
4. **`L2.E12.TAGIH_KREDIT`** = tagihan kredit K-20 **sebelum** × (1 − porsi penjualan internal 3%). Dasar piutang lapis umum memakai sesudah dikali 97%.
5. **K-30.** Jam tersedia = (orang LANGSUNG × 45% + 20 tenaga lepas) × 8 × hari kerja. Utilisasi Januari dan Maret di atas normal (faktor serap 1), Februari 0,8414 (menganggur E12 295,4 juta).
6. **K-229b.** Biaya SDM LANGSUNG yang dibagi ke E10 memuat upah harian, THR, bonus, BPJS (K-58); biaya per jam memakai jam operasi + ketiga fase. Riset dan pemeliharaan seluruhnya beban penelitian dan pengembangan.
7. **K-233/K-234.** Faktor serap E10 dikenakan ke bagian tetap kedelapan pool, termasuk pool 1–4 (biaya SDM operasi, upah tidak langsung 90% tetap, staf, penyusutan). Utilisasi penentu memakai pelanggan **ditagih** per paket (bukan pelanggan akhir).
8. **K-232.** Bagian kegiatan pool 7 = 25 × jumlah pelanggan ditagih **semua** paket (termasuk pengguna gratis), dibagi menurut pelanggan ditagih; pool 5 menurut jam server.
9. **K-231 pool 4 / K-32 pool 3** memuat penyusutan aset register PABRIK **dan** penyusutan hak guna `ruang pusat data sewa` (mulai Februari), dibagi 55/45. Klaster server baru disusutkan mulai Maret (bulan siap).
10. **K-214.** Kredit SLA per pasangan paket–kanal = menit lebih × tarif × pelanggan ditagih pasangan itu; hanya Februari (150 − 45 = 105 menit) di kedua paket berbayar.
11. **K-220.** Porsi kedaluwarsa hanya diisi untuk paket bulanan; paket tahunan tanpa kedaluwarsa. Kas diterima di muka tidak pernah terpotong batas nol, jadi saldo akhir = target.
12. **K-222/K-80.** Tagihan terbit paket prabayar tepat nol (diuji). Dasar PPN kanal langganan = kas diterima di muka; kanal iklan = tagihan terbit; kanal komisi = (komisi neto + layanan) × 97%.
13. **K-41.** Komisi dibayar lapis umum hanya kanal iklan (3% × pendapatan neto paket gratis, sebelum eliminasi).
14. **K-229.** Biaya dukungan diindeks inflasi; biaya per pemakaian tidak. Keduanya memakai pelanggan ditagih per paket.
15. **K-65.** Sisa masa saldo awal kosong, jadi saldo pembuka biaya dibayar di muka diamortisasi 200.000.000 ÷ 12 per bulan; pembayaran Januari 900.000.000 ÷ 12 mulai Januari.
16. **K-63.** Kendaraan dilepas Maret: tidak disusutkan di Maret; laba = 500.000.000 − (900.000.000 − 466.666.667) = 66.666.667 (dibulatkan).
17. **K-103.** Arus operasi dikurangi kerugian pengukuran kembali 25 juta (Maret) karena kenaikan liabilitas imbalan itu nonkas (pola OPS-67 yang cocok penuh).
18. **`L2.E10.HPP_O`** = biaya per pemakaian + dukungan + overhead paket (pungutan dan garansi nol); tanpa pasokan, amortisasi perangkat lunak, menganggur, dan provisi kontrak merugi (itu tingkat engine). `L2.E10.OVH_PLAN` = alokasi + bagian kegiatan.
19. **`L2.E10.PEL_TAGIH` dkk. berdimensi `o,c`** ditulis untuk keenam pasangan paket × kanal E10; pasangan yang tidak sesuai bernilai nol. Baris `c` E12 hanya satu kanal.
20. **Biaya pasokan = penjualan internal** tepat sama di ketiga bulan dengan pecahan penuh, jadi pembelian engine bersih, PPN masukan atasnya, dan utang usaha bahan nol.

## C. Syarat P

Tambahan mandor: syarat skenario tidak berlaku dan masukan tidak dibuat penyusun kunci. Semua pembagi "tidak dijaga" di P(b) diperiksa tidak nol oleh skrip (umur pelanggan tiap paket, umur manfaat, jam operasi + fase, utilisasi normal E10 dan E12, umur perangkat, jumlah jam layanan E12, hari kalender). Porsi biaya bersama 0,45 + 0,55 = 1.

## D. Pos yang dilewati dan yang belum teruji

1. Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Baris `AKUN:SALDO_LABA` dan `AKUN:ELIMINASI` tidak ditulis (pola OPS-67).
2. Tidak teruji oleh masukan ini: peran PRINSIPAL dan pelanggan PENGGUNA, blok kuota, deposit, biaya tur, dana jamaah, uang muka pembeli; batas pengurang K-15a mengikat; batas nol setoran K-22/K-23/K-27a dan kas prabayar K-220; blok E10 lisensi, perangkat bundel, aktivasi, kompensasi tarif, pungutan regulator, garansi, perangkat dipasang; porsi prabayar pecahan; penjualan internal E10; pasokan ≠ penjualan internal; varians bulan aktual; rekening koran (tidak ditarik maupun dilunasi); PPN dan PPh lebih bayar; valas; skenario L1.17.
3. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetika tetapi bukan hitungan kedua. Pemeriksaan terpisah: 168 identitas (semua nol), tb_awal = saldo_awal per akun, neraca saldo dari baris `AKUN:` (lihat B.1), dan cek kasar Januari dengan kalkulator (beban pokok E10 dan E12, pendapatan neto E10) yang cocok.

## E. Revisi 10

Dikerjakan dari `REVISI-10-KEBIJAKAN.md`, `KEBIJAKAN.md`, `masukan/` (tidak berubah), dan skrip kunci lama. Salinan kunci dan skrip lama: `/home/claude/skenario_ops73/kunci/lama9/`.

**K-nn yang diubah di hitungan**
- K-20 dan K-90 (penjelasan K-240, K-242): piutang kanal `komisi transaksi platform` = (tagihan kredit × 97% + PPN di dalam tagihan kredit) × 30 ÷ hari kalender. PPN itu = dasar PPN keluaran kanal (K-80, sudah × 97%) × 5% × 100% × 11%. Piutang kanal E10 tidak berubah.
- K-90 saldo pembuka: piutang 7.000.000.000 dan cadangan 70.000.000 dipakai apa adanya; penyesuaian sekali masuk Januari.
- K-229b dan bagian O: baris baru `AKUN:KAPITALISASI_BIAYA`, kredit, kumulatif sejak Januari. Jumlah kapitalisasi tidak berubah.

**Pos yang berubah (baru dikurangi lama, rupiah)**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.PPH_YTD | 1.570.548 | 1.267.407 | 1.850.814 |
| L1.13.PPH | 1.570.548 | -303.141 | 583.407 |
| L1.13.UTANG_PPH | 1.570.548 | 1.267.407 | 1.850.814 |
| L1.13.SALDO_LABA | 5.568.305 | 4.493.534 | 6.561.975 |
| L1.15.BEBAN_JUAL | -7.138.852 | 1.377.912 | -2.651.849 |
| L1.15.EBIT | 7.138.853 | -1.377.912 | 2.651.849 |
| L1.15.EBITDA | 7.138.853 | -1.377.912 | 2.651.848 |
| L1.15.LSP | 7.138.853 | -1.377.911 | 2.651.848 |
| L1.15.LABA_BERSIH | 5.568.305 | -1.074.772 | 2.068.442 |
| L1.15.LABA_KOMPREHENSIF | 5.568.305 | -1.074.772 | 2.068.442 |
| L1.15.KAS | 713.885.278 | 576.094.087 | 841.278.946 |
| L1.15.MK_ASET | -706.746.425 | -570.333.147 | -832.866.157 |
| L1.15.MK_LIAB | 1.570.548 | 1.267.407 | 1.850.813 |
| L1.15.TOTAL_ASET | 7.138.853 | 5.760.941 | 8.412.789 |
| L1.15.TOTAL_LIAB | 1.570.548 | 1.267.407 | 1.850.814 |
| L1.15.EKUITAS | 5.568.305 | 4.493.534 | 6.561.975 |
| L1.15.AK_OPERASI | 713.885.278 | -137.791.190 | 265.184.859 |
| L1.15.ARUS_KAS_BERSIH | 713.885.278 | -137.791.190 | 265.184.859 |
| AKUN:KAS | 713.885.278 | 576.094.087 | 841.278.946 |
| AKUN:PIUTANG | -713.885.278 | -576.094.088 | -841.278.946 |
| AKUN:CKPN | 7.138.852 | 5.760.941 | 8.412.790 |
| AKUN:UTANG_PPH | -1.570.548 | -1.267.407 | -1.850.814 |
| AKUN:KAPITALISASI_BIAYA (baris baru) | -518.792.428 | -1.051.213.249 | -1.605.006.306 |
| AKUN:CKPN_BEBAN | -7.138.852 | -5.760.941 | -8.412.790 |
| AKUN:PAJAK_KINI | 1.570.548 | 1.267.407 | 1.850.814 |

`kunci_rinci.csv` tidak berubah (`L2.E12.TAGIH_KREDIT` tetap tanpa PPN dan sebelum eliminasi).

**Pemeriksaan:** 177 identitas dengan pecahan penuh, semua nol (tambahan: mutasi saldo PPN, mutasi cadangan, dan PPN di piutang E12 = PPN keluaran kanal × porsi kredit). Neraca saldo dari baris `AKUN:` tanpa `K14_BEBAN_RD` dan `IDLE` sekarang tertutup nol, dan jumlah akun laba rugi = − laba bersih kumulatif.

**Tafsiran dan kejanggalan**
1. `SALDO_LABA` disebut di daftar akun yang ikut berubah, tetapi barisnya tetap tidak ditulis, sama seperti kunci sebelumnya. Pos `L1.13.SALDO_LABA` memuat perubahannya.
2. Akun yang tidak hidup di paket ini tidak ditambahkan sebagai baris nol baru.
3. `KAPITALISASI_BIAYA` ditulis kumulatif, bukan arus bulanan, sesuai kalimat bagian O.
4. Pembalikan sekali di Januari menaikkan kas dan menurunkan beban kerugian piutang karena saldo pembuka masih cara lama. Ini dicatat, tidak dibetulkan.

**Independensi:** tidak ada isi berkas terlarang yang dibuka. `ls` atas folder paket memperlihatkan nama berkas dan folder terlarang (`CATATAN-PAKET.md`, `MUTASI.csv`, `SELISIH.md`, `banding*.csv`, `keluaran`, `paket`, `tertutup`), hanya namanya.
