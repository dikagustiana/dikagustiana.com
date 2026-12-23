# CATATAN PENYUSUN: skenario dan kunci OPS-54 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-54, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-41 (masukan, kebijakan, kunci, catatan penyusun, tiga skrip hitung tangan). Skrip: `/home/claude/skenario_ops54/hitung.py`, `tulis.py`, `kunci_md.py`. Berkas ini ditulis paling akhir.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada berkas lain di `/home/claude/tugas/` yang dibuka. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. Perintah `ls` yang dijalankan: `/home/claude/` (hanya nama folder tingkat atas; isi folder terlarang tidak dilihat), `/home/claude/skenario_ops31/`, `/home/claude/skenario_ops54/`, dan `OPS-41/masukan/`. Tidak ada `ls` pada folder paket di `backtest/`.
3. BP-SKEMA §1–§3 tidak dibaca (di `kerja/`). `PRD-03/masukan/anggota.csv` (disebut bagian P) tidak dibaca karena tidak ada di daftar yang boleh; pola dimensi lapis umum diambil dari `OPS-41/masukan/anggota.csv`.
4. Lapis umum disalin dari `skenario_ops41/hitung.py`, lalu bagian A dan F–N dibandingkan kalimat per kalimat dengan OPS-41 lewat `diff` dua berkas kebijakan. Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Tanda baris `AKUN:`.** Debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari; akun neraca saldo akhir.
2. **Akun SDM ditulis bruto** (`GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*` = semua kelompok, termasuk bagian TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi K-28). AKUN-TB tidak punya akun lawan kapitalisasi. Bila mesin mengurangkan kapitalisasi dari akun SDM, selisihnya sebesar kapitalisasi kumulatif (29,2 / 65,7 / 94,9 juta) di salah satu akun SDM. Terpengaruh: `AKUN:GAJI_POKOK` dan kawan-kawan.
3. **Akun yang sengaja tidak ditulis:** `K8_HPP` (tidak jelas isinya; nilai bahan dipakai tidak punya akun beban khusus, jadi ia hanya masuk uji neraca saldo internal), `VARIANS` (nol), `SALDO_LABA`, `UM_JUAL` (nol, K-93), `ADP` tetap ditulis. Uji neraca saldo: jumlah baris `AKUN:` (tanpa `IDLE` dan `K8_BENCH`) + nilai bahan dipakai kumulatif − kapitalisasi kumulatif − saldo laba pembuka + dividen kumulatif = 0.
4. **Pendapatan per akun.** `K8_PDPT_JASA` = pendapatan kotor (sebelum diskon dan potongan); `POTONGAN` = diskon kontrak; `K8_POT_SLA` = potongan keterlambatan; `K8_PDPT_ULANG` = penagihan ulang biaya perjalanan. Pendapatan yang diakui dari uang muka tidak dipisah akunnya.
5. **`K8_OVH_*`** = nilai pool 4–10 (bagian dasar + bagian bertarif), sebelum alokasi dan sebelum faktor serap. `IDLE` dan `K8_BENCH` ditulis sebagai reklasifikasi (pola OPS-41 untuk `IDLE`); `K8_BENCH` adalah tebakan baru.
6. **`L2.E8.POOL_SDM_TL`** ("Upah tidak langsung") ditafsirkan sebagai **nilai pool 1 sesudah dikurangi kapitalisasi** (SDM TIDAK_LANGSUNG × (1 − porsi dikapitalisasi)), bukan biaya SDM bruto. Bila mesin memaksudkan bruto, selisih Januari 13,0 juta.
7. **`L2.E8.UPAH_VARIABEL`** = upah harian K-52 sesudah indeks upah. **`L2.E8.BIAYA_SUBKON`** = subkontraktor saja (biaya langsung lain tidak termasuk). **`L2.E8.PAKAI`** = pemakaian rencana per lini termasuk selisih pemakaian (bunyi K-23). **`L2.E8.JAM_TERSEDIA`** = jam tersedia reguler (tanpa lembur). **`L2.E8.UTANG_GAJI`** = utang gaji tenaga jasa engine K-34 saja.
8. **K-19 butir 3.** "Saldo akhir bulan lalu + uang muka diterima bulan itu" memakai uang muka bulan yang sama. Januari kontrak kerangka: seluruh neto diakui dari uang muka, sehingga dasar tagihan = −kenaikan aset kontrak = +41,9 juta (aset kontrak turun). Komisi (K-41) tetap dihitung dari neto penuh.
9. **K-15.** Penagihan ulang dinas dianggap diterima tunai **termasuk PPN** (hanya memengaruhi uji kas metode langsung; arus kas tidak langsung tidak bergantung pada tafsiran ini).
10. **K-21.** Peran penentu = utilisasi total terbesar (penyebut reguler); porsi terserap memakai jam kapasitas (dengan lembur). Utilisasi tidak pernah di atas 1.
11. **K-31.** Faktor serap dikenakan pada bagian tetap **kesepuluh** pool, termasuk pool 1, 2, dan 3. Hanya bagian dasar pool 4, 5, 7 yang dipisah variabel/tetap; bagian bertarif langsung ke lini.
12. **K-29 pool 3** memuat penyusutan register PABRIK (peralatan uji lama, kendaraan operasi, peralatan laboratorium baru mulai Februari) **dan** penyusutan hak guna gedung laboratorium (tujuan PABRIK, mulai Februari).
13. **K-28.** Cicilan mulai bulan kapitalisasi; saldo pembuka 180 juta tidak diamortisasi. Kapitalisasi tanpa PPN, tanpa utang, di arus kas investasi; gaji yang dikapitalisasi tetap dibayar seperti biaya SDM lain.
14. **K-26.** Uang muka dinas memakai biaya dinas bruto (sesudah indeks inflasi, sebelum bagian yang ditagihkan ulang).
15. **K-12 butir 5.** Volume tanpa tagihan ikut unit dikerjakan, jadi juga ikut basis pool 6 (akreditasi dan lisensi) dan pemakaian bahan, dinas, subkontraktor.
16. **K-40.** Pengiriman memakai volume ditagih (setelah skenario), bukan unit dikerjakan.
17. **K-24.** Target stok memakai pemakaian rencana bulan berikut (sesudah selisih), dibagi hari kalender bulan itu; Maret memakai pemakaian Maret.
18. **K-56 dan K-34.** Utang gaji LANGSUNG lapis umum (5 hari) memuat upah harian; utang gaji tenaga jasa engine (3 hari) dihitung terpisah dari gaji LANGSUNG + upah harian, dan keduanya dijumlahkan di liabilitas modal kerja.
19. **K-65.** `SISA_MASA_AWAL` = 3: saldo pembuka 9 juta diamortisasi 3 juta Januari–Maret. Pembayaran Januari 36 juta memakai masa 12.
20. **Ditulis dua kali** (pola OPS-41): saldo pembuka aset register di `isian.csv` (`HARGA_AWAL`, `AKUM_AWAL`) dan `saldo_awal.csv` (`HARGA`, `AKUM`); tujuan aset, tujuan sewa, dan jenis fasilitas di atribut `anggota.csv` dan di `isian.csv`. Anggota engine tanpa atribut (bagian P).
21. **Saldo awal** `L2.E8.PDPT_MUKA` penugasan sekali jalan ditulis 0 (bagian P: dua-duanya diisi). Saldo pembuka modal kerja lain adalah angka rekaan bulat, tidak diturunkan dari rumus hari.

## C. Syarat skenario bagian P

Kesembilan belas syarat terpenuhi; bukti angka ada di `KUNCI.md` bagian 8. Semua pembagi wajib tidak nol diuji dengan `assert` (jam tersedia reguler tiap peran, jumlah jam kapasitas, jam orang, jam alat, unit dikerjakan, luas, stok awal + dibeli, unit ditagih tiap lini tiap bulan, jam alat tersedia tiap alat, hari per penugasan, jumlah jam penyusunan + review per lini).

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Saldo PPN dan utang PPh selalu positif (kurang bayar); saldo bertanda negatif tidak teruji di OPS-54. Dasar tagihan negatif juga tidak teruji (yang terkecil +41,9 juta).
2. Rekening koran hanya dilunasi (Januari); penarikan dan batas plafon tidak teruji. Utilisasi tidak pernah di atas 1; porsi terserap tidak pernah mengenai batas 1; jumlah dibeli tidak pernah nol; masa amortisasi kosong tidak teruji.
3. Tidak teruji: valas, input L1.17, derivatif, kas dibatasi, dana talangan, blok K-17, PPh final, `HC_KHUSUS`, pelepasan aset bertujuan PABRIK, pencairan pinjaman.
4. Hanya tiga bulan BP; varians, pembanding aktual, dan pos analisis bagian O tidak masuk kunci.
5. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan terpisah: 54 identitas (bagian 7), kas metode langsung, dan neraca saldo dari baris `AKUN:`.
6. `AKUN:K8_HPP`, `AKUN:VARIANS`, `AKUN:SALDO_LABA`, `AKUN:UM_JUAL` tidak ada di `kunci.csv`.
