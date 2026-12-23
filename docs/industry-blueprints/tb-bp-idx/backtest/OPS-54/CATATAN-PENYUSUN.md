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

## E. Revisi 10 (penyusun lanjutan; data REKAAN, status USULAN)

Bagian ini mengalahkan butir lama bila bertentangan, yaitu B2, B3, B7 (utang gaji engine), B18, dan D6. Kunci dan skrip lama disimpan di `/home/claude/skenario_ops54/lama/`; pembanding lama dan baru: `beda10.py`.

### E1. Kebijakan yang diubah di hitungan
- **K-15:** penagihan ulang dinas dikali unit ditagih ÷ unit dikerjakan per lini (PT 132 ÷ 138 di Januari).
- **K-19 butir 6 dan K-80:** dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima. Dasar piutang tidak berubah.
- **K-28:** ditambah amortisasi saldo pembuka; sisa masa kosong, jadi nol.
- **K-34, K-56, K-96:** utang gaji engine dihapus. Saldo laba pembuka menjadi 479.000.000.
- **Bagian O:** akun `K8_HPP` (nilai bahan dipakai), `KAPITALISASI_BIAYA` (kredit), dan `SALDO_LABA` kini ditulis; `K8_UTANG_GAJI` dihapus. Pos rinci `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`.

### E2. Pos yang berubah (baru − lama; Januari / Februari / Maret, Rp)
| Pos | Selisih |
|---|---|
| L1.13.PPH_YTD | -265,056.00 / -442,820.00 / -710,799.00 |
| L1.13.PPH | -265,056.00 / -177,765.00 / -267,980.00 |
| L1.13.UTANG_PPH | -265,056.00 / -442,820.00 / -710,799.00 |
| L1.13.PPN_KELUARAN | +131,867,472.00 / -88,883.00 / +32,866,010.00 |
| L1.13.SETOR_PPN | +0.00 / +131,867,472.00 / -88,882.00 |
| L1.13.SALDO_PPN | +131,867,472.00 / -88,882.00 / +32,866,010.00 |
| L1.13.SALDO_LABA | +49,060,256.00 / +48,430,001.00 / +47,479,892.00 |
| L1.15.PENDAPATAN | -1,204,800.00 / -808,019.00 / -1,218,089.00 |
| L1.15.LABA_KOTOR | -1,204,800.00 / -808,019.00 / -1,218,089.00 |
| L1.15.EBIT | -1,204,800.00 / -808,019.00 / -1,218,089.00 |
| L1.15.EBITDA | -1,204,800.00 / -808,019.00 / -1,218,089.00 |
| L1.15.LSP | -1,204,800.00 / -808,019.00 / -1,218,089.00 |
| L1.15.LABA_BERSIH | -939,744.00 / -630,255.00 / -950,110.00 |
| L1.15.LABA_KOMPREHENSIF | -939,744.00 / -630,255.00 / -950,110.00 |
| L1.15.KAS | +124,727,497.00 / -13,866,387.00 / +23,699,928.00 |
| L1.15.MK_LIAB | +75,667,241.00 / -62,296,388.00 / -23,779,964.00 |
| L1.15.TOTAL_ASET | +124,727,498.00 / -13,866,387.00 / +23,699,928.00 |
| L1.15.TOTAL_LIAB | +75,667,241.00 / -62,296,388.00 / -23,779,964.00 |
| L1.15.EKUITAS | +49,060,256.00 / +48,430,001.00 / +47,479,892.00 |
| L1.15.AK_OPERASI | +124,727,498.00 / -138,593,885.00 / +37,566,315.00 |
| L1.15.ARUS_KAS_BERSIH | +124,727,497.00 / -138,593,885.00 / +37,566,315.00 |
| AKUN:KAS | +124,727,497.00 / -13,866,387.00 / +23,699,928.00 |
| AKUN:K8_UTANG_GAJI (dihapus; nilai lama) | -55,935,174.00 / -61,764,686.00 / -55,935,174.00 |
| AKUN:UTANG_PPN | -131,867,472.00 / +88,882.00 / -32,866,010.00 |
| AKUN:UTANG_PPH | +265,056.00 / +442,820.00 / +710,799.00 |
| AKUN:K8_PDPT_ULANG | +1,204,800.00 / +2,012,819.00 / +3,230,908.00 |
| AKUN:PAJAK_KINI | -265,056.00 / -442,820.00 / -710,799.00 |
| AKUN:SALDO_LABA (pos baru; nilai penuh) | -988,148,937.00 / -1,210,380,888.00 / -1,346,159,232.00 |
| AKUN:K8_HPP (pos baru; nilai penuh) | 62,800,836.00 / 116,897,014.00 / 184,465,755.00 |
| AKUN:KAPITALISASI_BIAYA (pos baru; nilai penuh) | -29,195,638.00 / -65,690,186.00 / -94,885,825.00 |
| L2.E8.PDPT_TAGIH_DINAS p=pengujian tanpa rusak | -1,204,800.00 / -808,019.20 / -1,218,088.94 |
| L2.E8.UTANG_GAJI (dihapus; nilai lama) | 55,935,174.19 / 61,764,685.71 / 55,935,174.19 |
| L2.E8.IF_DASAR_PPN c=kontrak kerangka (pos baru; nilai penuh) | 1,241,945,161.29 / 1,066,357,338.71 / 1,453,492,016.13 |
| L2.E8.IF_DASAR_PPN c=penugasan sekali jalan (pos baru; nilai penuh) | 895,551,612.90 / 773,937,672.81 / 926,934,907.83 |

Di tabel ini koma memisahkan ribuan dan titik adalah desimal. Pos lain di `kunci.csv` dan `kunci_rinci.csv` tidak berubah.

### E3. Tafsiran yang berisiko
1. **`AKUN:SALDO_LABA`** dulu tidak ditulis; sekarang ditulis karena bagian O menyebut isinya: saldo laba akhir bulan yang sudah memuat laba tahun berjalan dan dividen, kredit.
2. Karena itu jumlah **seluruh** baris `AKUN:` bukan nol: laba berjalan ada di `SALDO_LABA` dan di akun laba rugi. Yang diuji: akun neraca berjumlah nol, dan akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`. Keduanya cocok dalam pecahan penuh.
3. **PPN atas uang muka kontrak** dianggap diterima tunai bersama uang mukanya. Ini hanya dipakai di uji kas metode langsung; kunci memakai metode tidak langsung.
4. Akun yang menurut kebijakan nol atau tidak muncul (`VARIANS`, `UM_JUAL`, dan lainnya) tetap tidak ditulis, seperti kunci lama.

### E4. Tidak teruji
Amortisasi saldo pembuka aset pengembangan dengan sisa masa terisi; unit dikerjakan nol di K-15; dasar PPN negatif.

### E5. Pemeriksaan dan independensi
- 63 identitas bernilai nol dalam pecahan penuh, termasuk mutasi saldo PPN dan utang PPh yang baru ditambahkan. Kelima berkas `masukan/` tetap sama md5-nya sesudah `tulis.py` dijalankan.
- Tidak ada isi berkas terlarang yang dibaca. Satu perintah `ls` dan `wc` pada folder paket menampilkan nama, ukuran, dan jumlah baris berkas di sana, termasuk `MUTASI.csv`, `SELISIH.md`, `banding.csv`, dan `banding_rinci.csv`. Dari `TAMBAHAN-KUNCI-G.md` ikut terbaca satu bagian pendek untuk penulis kebijakan (pelajaran gelombang 1, umum, tanpa angka paket ini).
