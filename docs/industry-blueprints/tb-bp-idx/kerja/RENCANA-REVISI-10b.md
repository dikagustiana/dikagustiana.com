# Rencana revisi registry 10, bagian b: E5, E8, E12, E9, E10, E11 (antarmuka dan lapis khususnya)

Status: USULAN. Tidak ada registry, masukan, kebijakan, atau kunci yang diubah. Angka juta rupiah, urut Januari / Februari / Maret, data rekaan.
"Dihitung" berarti hitungan tangan dari `hasil.csv` atau `tb_akhir.csv`; mesin tidak dijalankan. Berkas ini memuat rumus, tertutup bagi penyusun kunci.

## 1. Ringkasan
1. KELAS A: 15 rencana (R-b01 sampai R-b15). Enam mengubah laporan keuangan, tujuh hanya akun TB, dua hanya pos memo.
2. KELAS C netral: 12 rencana (R-b16 sampai R-b27). Selama isian baru kosong, tidak ada angka yang berubah.
3. Tidak ada rumus L1 yang harus disentuh. Butir 3 memo dapat diselesaikan seluruhnya di dalam E12, jadi paket tanpa E12 tidak tersentuh.
4. Paket yang angkanya berubah karena KELAS A: 25 (tabel bagian 2). Di 12 paket laporannya berubah (8 paket E8, OPS-67, 70, 73, 75); di 13 paket hanya akun TB atau memo.
5. Dampak laporan terbesar: R-b03 di OPS-68 (piutang -1.179,0 / -949,3 / -1.394,5), lalu R-b04 di OPS-68 (uang muka -943,5 / -1.339,3 / -1.209,7).
6. Masukan rekaan wajib ikut berubah hanya untuk R-b01: 8 paket E8, saldo pembuka K8_UTANG_GAJI dipindah ke SALDO_LABA. Jumlahnya 820.
7. Temuan baru saat menyusun: kapitalisasi E10 (OPS-73, OPS-74) dan E11 (PRD-72) juga tidak punya akun lawan di TB (R-b10, R-b12).
8. Tiga butir yang di 9b diusulkan "perbaiki" sengaja ditaruh di KELAS B karena ada tafsiran kedua: tiket hangus OPS-55, luas perpanjangan OPS-56, trip OPS-62.
9. Registry `bp/*.csv` dibangun ulang oleh `alat/bangun_semua.sh`. Pasang revisi sebagai satu skrip tambal yang jalan paling akhir sebelum `gabung_spec.py`; suntingan langsung di CSV akan hilang.
10. Prioritas KELAS C bila ingin hemat: R-b16 sampai R-b20. Sisanya menambah baris isian di banyak paket dan boleh ditunda.

## 2. Matriks paket terdampak
L = laporan keuangan berubah, T = hanya akun TB, M = hanya memo, m = masukan rekaan harus diubah, 0 = baris engine berubah tetapi laporan tetap. Kosong = tidak kena.

| Paket | b01 | b02 | b03 | b04 | b05 | b06 | b07 | b08 | b09 | b10 | b11 | b12 | b13 | b14 | b15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OPS-33, 40, 43, 48, 55, 56, 76, 79 | | | | | | | T | | | | | | | | |
| OPS-49 | L m | 0 | | | | | T | T | | | | | | | |
| OPS-50 | L m | L | | | L | | | T | T | | | | | | |
| OPS-51 | | | | | | | T | | | | | | | | M |
| OPS-52 | L m | L | | | | | | T | T | | | | | | |
| OPS-53 | L m | L | | | L | | | T | T | | | | | | |
| OPS-54 | L m | L | | | L | | | T | T | | | | | | |
| OPS-58 | | | | | | | T | | | | | | | | 0 |
| OPS-62 | | | | | | | T | | | | | | | M | |
| OPS-63 | L m | L | | | L | | | T | T | | | | T | | |
| OPS-67 | | | L | | | | | | | | | | | | |
| OPS-68 | L m | L | L | L | L (Mar) | | | T | | | | | | | |
| OPS-70 | | | L | L | | | | | | | | | | | |
| OPS-73 | | | L | | | | | | | T | | | | | |
| OPS-74 | L m | L | | | L | | | T | T | T | | | | | |
| OPS-75 | | | | | | L (Mar) | T | | | | T | | | | |
| PRD-72 | | | | | | | T | | | | | T | | | |
| PRD-77 | | | | | | | T | | | | T | | | | |

R-b16 sampai R-b27 (KELAS C): kosong di semua paket selama isian tidak diisi. Paket yang relevan bila diisi disebut di bloknya. OPS-64, OPS-69, OPS-78 tidak kena KELAS A.

## 3. Blok per butir

### 3.1 `registry-L2-E8.csv`

**R-b01. Utang gaji tenaga langsung tercatat dua kali (memo butir 1; 9b butir 28)**
- Sekarang: `L2.E8.IF_LIAB_OPS_LAIN` = `JUMLAH_c(L2.E8.PDPT_MUKA[c]) + L2.E8.UTANG_GAJI`. `L1.9.UTANG_GAJI[k=LANGSUNG]` sudah memuat (`GAJI_BULANAN` + `UPAH_HARIAN`) x hari / hari kalender atas gaji yang sama; `UPAH_HARIAN[LANGSUNG]` = `L2.IF.UPAH_VARIABEL`, jadi upah variabel engine juga sudah ada di sana.
- Usul: `L2.E8.IF_LIAB_OPS_LAIN` = `JUMLAH_c(L2.E8.PDPT_MUKA[c])`.
- Hapus baris `L2.E8.UTANG_GAJI` dan `L2.E8.HARI_UTANG_GAJI`. Jangan dijadikan MEMO: `HARI_UTANG_GAJI` lalu menjadi isian yang tidak mencapai akun mana pun dan ditolak `periksa_bp.py` (prinsip 1); bila akunnya dibiarkan, TB tidak seimbang.
- Hapus akun `K8_UTANG_GAJI` di `akun-tambahan-K8.csv`.
- Lapis khusus yang ikut:
  - `L3.OPS52.UTANG_GAJI_BPJS` = `L1.9.UTANG_GAJI[k=LANGSUNG] + L1.9.UTANG_BPJS[k=LANGSUNG]`, label menjadi "Utang gaji dan utang BPJS tenaga langsung".
  - `L3.OPS52.SELISIH_HARI_KAS` = `L1.14.DSO[c] - L1.9.HARI_BAYAR_GAJI`.
  - Hapus `L3.OPS63.HARI_GAJI_E8`, `L3.OPS68.HARI_UTANG_GAJI_E8`, `L3.OPS74.HARI_UTANG_GAJI_E8`. Di `peta/PETA-OPS-52`, `-63`, `-68`, `-74` alihkan rujukannya ke `L1.9.HARI_BAYAR_GAJI`.
- L1: tidak disentuh. Paket tanpa E8 tidak memuat baris ini.
- Angka berubah di 8 paket. Liabilitas modal kerja turun sebesar utang engine:

| Paket | Utang engine Jan / Feb / Mar | Saldo pembuka K8_UTANG_GAJI | SALDO_LABA pembuka sekarang | SALDO_LABA pembuka baru |
|---|---|---|---|---|
| OPS-49 | 116,449 / 133,783 / 121,242 | 25 | 7.864,243440 | 7.889,243440 |
| OPS-50 | 41,558 / 45,757 / 41,558 | 40 | 736,940 | 776,940 |
| OPS-52 | 271,292 / 297,305 / 275,739 | 240 | 977,150 | 1.217,150 |
| OPS-53 | 99,288 / 109,519 / 99,288 | 85 | 2.581,500 | 2.666,500 |
| OPS-54 | 55,935 / 61,765 / 55,935 | 50 | 429,000 | 479,000 |
| OPS-63 | 231,816 / 256,323 / 232,412 | 30 | 1.863,641646 | 1.893,641646 |
| OPS-68 | 139,247 / 153,730 / 139,247 | 130 | 1.404,533870 | 1.534,533870 |
| OPS-74 | 241,835 / 277,707 / 251,846 | 220 | 6.352,645163 | 6.572,645163 |

- Masukan yang diubah di tiap paket: (1) buang baris `L2.E8.UTANG_GAJI` dari `saldo_awal.csv` dan `K8_UTANG_GAJI` dari `tb_awal.csv`; (2) naikkan `L1.13.SALDO_LABA` dan `SALDO_LABA` (TB, kredit) dengan jumlah sama; (3) buang isian `HARI_UTANG_GAJI` atau pengisi L3-nya. Sumbernya `skenario_ops<nn>/tulis_masukan.py` (OPS-54: `tulis.py`).
- Mengapa ke saldo laba, bukan ke utang gaji lapis umum: saldo pembuka `L1.9.UTANG_GAJI[LANGSUNG]` sudah ada tersendiri dan sebanding dengan angka modelnya (OPS-54: 85 lawan 93). Bila ditambahkan ke sana, Januari akan membayar kas untuk utang yang tidak pernah ada. Ini koreksi kesalahan saldo, jadi lawannya ekuitas.
- Kas berubah sebesar (saldo pembuka lama dikurangi utang engine) bila tidak ada revolver: OPS-54 -5,9 / -11,8 / -5,9; OPS-74 -21,8 / -57,7 / -31,8. Bila kas sudah di batas minimum, selisih pindah ke revolver dan bunga bulan berikutnya (OPS-49, 50, 52, 63, 68), sehingga laba OPS-52 bergeser sedikit.
- Uji: `CEK_NERACA` nol dan jumlah akun neraca di TB nol di 8 paket; laba Januari tidak berubah di semua paket dari butir ini; `L1.9.UTANG_GAJI` tidak berubah. `MUTASI.csv` tiap paket memuat satu mutasi atas baris yang dihapus: ganti. Pembangkit workbook yang menyebutnya: `model/susunan_e8.py`, `susunan_ops52.py`, `susunan_ops63.py`, `susunan_ops74.py`, dan `uji_ubah_ops54.py`.

**R-b02. Uang muka kontrak masuk dasar PPN keluaran saat diterima (memo butir 2)**
- Sekarang: `L2.E8.IF_DASAR_PPN[c]` = `L2.E8.IF_DASAR_PIUTANG[c]`.
- Usul: `L2.E8.IF_DASAR_PPN[c]` = `(L2.E8.TAGIHAN[c] + L2.E8.UM_KONTRAK_TERIMA[c]) * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])`. Label: "Ekspor: dasar PPN keluaran per kanal, termasuk uang muka diterima". Catatan sama dengan E5.
- Tidak kena dua kali: `L2.E8.TAGIHAN` sudah dikurangi `DIAKUI_DARI_MUKA`. Jumlah dasar PPN sampai bulan mana pun = pendapatan - kenaikan pekerjaan belum ditagih + kenaikan saldo uang muka, jadi tiap rupiah masuk tepat sekali.
- `IF_DASAR_PIUTANG` TIDAK diubah. Uang muka diterima tunai dan tidak boleh menambah piutang. Pola ini sama dengan E5 dan E10.
- L1: tidak disentuh; `L1.13.PPN_KELUARAN` tetap mengalikan `PORSI_KENA_PPN[c]` dan tarif.
- PPN keluaran bertambah (dihitung): OPS-50 27,5 / 16,5 / 0; OPS-52 0 / 0 / 13,2; OPS-53 33,0 / 0 / 16,5; OPS-54 132,0 / 0 / 33,0; OPS-63 59,4 / 0 / 39,6; OPS-68 64,02 / 0 / 96,03; OPS-74 52,8 / 0 / 39,6. OPS-49 nol karena porsi kena PPN nol; hanya baris dasar PPN yang berubah.
- Pos: `PPN_KELUARAN`, `SETOR_PPN` bulan berikut, `SALDO_PPN`, liabilitas modal kerja, kas atau revolver (akun UTANG_PPN). Laba tetap, kecuali bunga revolver.
- Masukan: tidak diubah. Saldo pembuka `PDPT_MUKA` dianggap sudah dipungut PPN-nya sebelum horizon (saldonya di `L1.13.SALDO_PPN` atau sudah disetor). Tulis andaian ini di kebijakan 8 paket.
- Uji: di paket dengan saldo muka habis (OPS-54 Maret), jumlah dasar PPN 3 bulan = jumlah pendapatan - kenaikan aset belum ditagih - saldo pembuka uang muka. Uji juga kanal berporsi internal (OPS-63 10%, OPS-68 3%, OPS-74 20%).

**R-b05. Biaya perjalanan atas pekerjaan tanpa tagihan ikut ditagih ulang (9b butir 33)**
- Sekarang: `L2.E8.PDPT_TAGIH_DINAS[p]` = `L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p]`, sedangkan `BIAYA_DINAS` memakai `VOL_KERJA_P` yang memuat volume tanpa tagihan. Catatan `VOL_TAK_TAGIH`: memakai jam dan bahan tetapi tidak menghasilkan pendapatan.
- Usul: `L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p] * JIKA(L2.E8.VOL_KERJA_P[p], L2.E8.VOL_JUAL_P[p] / L2.E8.VOL_KERJA_P[p], L1.0.NOL)`.
- L1: tidak. Masukan: tidak. Honor subkontraktor atas pekerjaan itu tetap dibebankan (kebijakan).
- Pendapatan berubah (dihitung): OPS-50 -0,188 / -0,142 / -0,190; OPS-53 -0,090 / -0,030 / -0,152; OPS-54 -1,205 / -0,808 / -1,218; OPS-63 -1,580 / -1,269 / -1,909; OPS-68 0 / 0 / -4,263; OPS-74 -9,036 / -4,532 / -9,108. OPS-49 dan OPS-52 nol: ada volume tanpa tagihan, tetapi porsi tagih ulangnya kosong.
- Pos: pendapatan (akun K8_PDPT_ULANG), PPN keluaran 11% dari selisih, PPh, laba, kas. Uji: paket dengan `VOL_TAK_TAGIH` nol tidak berubah.

**R-b08. Pemakaian bahan E8 tanpa akun beban (9b butir 49)**
- Sekarang: `L2.E8.BIAYA_BAHAN[p,m]` bertipe SUBTOTAL tanpa akun; `PAKAI_RP` hanya mengurangi akun persediaan.
- Usul: rumus tetap; `arus_saldo` = ARUS, `akun_penampung` = "TB:Beban pokok jasa – per lini jasa" (K8_HPP, sudah ada dan belum punya pengisi).
- L1: tidak. Masukan: tidak. Laporan tidak berubah. Kena 8 paket; akun K8_HPP kumulatif: OPS-49 1.968,2 / 3.526,6 / 5.755,5; OPS-63 1.375,9 / 2.235,4 / 4.036,0; OPS-50 272,3 / 495,5 / 808,3; OPS-68 204,2 / 316,7 / 556,8; OPS-74 122,3 / 216,0 / 354,2; OPS-53 109,3 / 195,7 / 312,0; OPS-54 62,8 / 116,9 / 184,5; OPS-52 16,6 / 32,9 / 65,0.
- Uji: akun laba rugi + laba bersih kumulatif = `BENCH` kumulatif saja, setelah R-b09 (sisa itu butir KELAS B nomor 6).

**R-b09. Biaya pengembangan E8 dikapitalisasi tanpa akun lawan (9b butir 52)**
- Sekarang: `KAPITAL_PENGEMBANGAN` menambah aset; `POOL_SDM_TL` dan `POOL_STAF` dikali (1 - `PORSI_KAPITAL`); akun gaji di TB tetap penuh.
- Baris baru, ARUS, akun baru lapis 2 `KAPITALISASI_BIAYA` "Pengurang beban – biaya dikapitalisasi ke aset" (jenis beban; awalan "Pengurang beban" membuat mesin memberi saldo normal kredit):
  - `L2.E8.KAPITAL_SDM_TL` = `L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E8.PORSI_BERSAMA * L2.E8.PORSI_KAPITAL`
  - `L2.E8.KAPITAL_STAF` = `L1.9.BIAYA_SDM[k=STAF_PABRIK] * L2.E8.PORSI_BERSAMA * L2.E8.PORSI_KAPITAL`
- Diubah, nilainya sama: `POOL_SDM_TL` = `(L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E8.PORSI_BERSAMA) - L2.E8.KAPITAL_SDM_TL`; `POOL_STAF` = `(L1.9.BIAYA_SDM[k=STAF_PABRIK] * L2.E8.PORSI_BERSAMA) - L2.E8.KAPITAL_STAF`; `KAPITAL_PENGEMBANGAN` = `L2.E8.KAPITAL_SDM_TL + L2.E8.KAPITAL_STAF`.
- L1: tidak; masukan: tidak; laporan tetap. Akun baru kumulatif (kredit): OPS-50 21,9 / 51,1 / 65,7; OPS-52 14,6 / 29,2 / 29,2; OPS-53 7,3 / 14,6 / 26,3; OPS-54 29,2 / 65,7 / 94,9; OPS-63 52,3 / 104,5 / 156,8; OPS-74 0 / 35,7 / 71,3. OPS-49 dan OPS-68 nol, tetapi daftar akunnya bertambah satu.
- Uji: tulis rumus di tambalan sesudah `tambal_engine.py`, supaya pembungkus `PORSI_BERSAMA` tidak dipasang dua kali. Cacat yang sama ada di E2 dan E7 (OPS-63 bagian E7, PRD-60): pakai akun yang sama; dikerjakan rencana 10a.

### 3.2 `registry-L2-E12.csv`

**R-b03. PPN di piutang kanal kredit dihitung dari dasar PPN (memo butir 3 pilihan a)**
- Sekarang: `L2.E12.IF_DASAR_PIUTANG[c]` = `L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c])`; lapis umum mengalikannya dengan (1 + porsi kena PPN x tarif). Di kanal AGEN itu berarti PPN atas nilai transaksi penuh, padahal `IF_DASAR_PPN` hanya komisi dan layanan.
- Usul utama, seluruhnya di E12:
  - Baris baru `L2.E12.PPN_PIUTANG[c]`, Rp, RUMUS, SUBTOTAL, fsli "Piutang usaha – dasar tagihan", label "PPN di dalam tagihan kredit" = `L2.E12.IF_DASAR_PPN[c] * L2.E12.PORSI_KREDIT[c] * L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN`.
  - `L2.E12.IF_DASAR_PIUTANG[c]` = `(L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c]) + L2.E12.PPN_PIUTANG[c]) / (L1.0.SATU + L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN)`.
  - Label ekspor: "Ekspor: dasar tagihan per kanal, setara sebelum PPN". Catatan: "Dibagi (1 + porsi kena PPN x tarif) karena lapis umum mengalikannya lagi; hasilnya piutang = nilai tagihan kredit + PPN di dalam tagihan".
- Hasil di lapis umum: piutang = (tagihan kredit + dasar PPN x porsi kredit x porsi kena x tarif) x DSO / hari kalender.
- Porsi internal sudah ada di `IF_DASAR_PPN`; jangan dikalikan lagi. Tidak melingkar: `IF_DASAR_PPN` E12 punya rumus sendiri dan tidak membaca `IF_DASAR_PIUTANG`.
- Kanal PRINSIPAL tidak berubah: dasar PPN = nilai tagihan, sehingga hasilnya kembali ke rumus lama (beda pembulatan jauh di bawah satu rupiah).
- L1: tidak disentuh. Satu-satunya pembaca `L2.IF.DASAR_PIUTANG` adalah `L1.14.PIUTANG`, jadi 76 paket tanpa E12 tidak berubah.
- Cadangan bila mandor ingin dasar tagihan tetap terbaca apa adanya: ekspor baru `IF_SELISIH_PPN_PIUTANG[c]`, nol di 11 engine lain, dan `L1.14.PIUTANG` = `(L2.IF.DASAR_PIUTANG[c] * (L1.0.SATU + L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN) - L2.IF.SELISIH_PPN_PIUTANG[c]) * L1.14.DSO[c] / L1.1.HARI_KAL`. Ini "L1, SEMUA PAKET KENA": angkanya netral, tetapi rumus, antarmuka, kebijakan, dan workbook 80 paket berubah. Tidak disarankan.
- Piutang berubah (dihitung): OPS-67 -167,5 / -170,0 / -181,4; OPS-68 -1.179,0 / -949,3 / -1.394,5; OPS-70 -544,4 / -480,7 / -633,0; OPS-73 -713,9 / -576,1 / -841,3. Untuk OPS-68 dan OPS-70 sama dengan 9b. Memo menyebut 163 / 166 / 177 di OPS-67 karena belum memakai porsi kredit.
- Pos: piutang, cadangan kerugian piutang dan bebannya, PPh, laba (kecil), kas atau revolver. PPN keluaran tidak berubah.
- Masukan: saldo pembuka piutang tidak perlu diubah; neraca tetap seimbang. Akibatnya kas Januari ikut memuat penyesuaian dari saldo pembuka yang dibuat menurut rumus lama; sebut ini di kebijakan.
- Lapis khusus: `L3.OPS67.PIUTANG_KORPORAT` membaca `TAGIH_KREDIT`, tidak berubah. Uji: kanal PRINSIPAL OPS-68 (media luar ruang) dan OPS-70 (iklan penjual) sama persis; kanal tanpa kredit nol; porsi kena PPN nol memberi piutang = tagihan kredit x DSO / hari.

**R-b04. Uang muka prinsipal menghitung bagian yang dijual kredit (9b butir 8, sebagian)**
- Sekarang: `L2.E12.UM_PELANGGAN[c]` = `BERIKUT(L2.E12.GTV_P[c]) * L2.E12.HARI_MUKA[c] / L1.1.HARI_KAL`.
- Dasar KELAS A: catatan `TAGIH_KREDIT` menyebut nilainya "belum dibayar", dan kanal AGEN memakai (1 - `PORSI_KREDIT`) di `TERIMA_T`. Nilai yang sama tidak bisa sudah dibayar di muka sekaligus belum dibayar.
- Usul: baris baru MEMO (fsli Analisis) `L2.E12.GTV_P_TUNAI[c]` = `L2.E12.GTV_P[c] * (L1.0.SATU - L2.E12.PORSI_KREDIT[c])`, dan `L2.E12.UM_PELANGGAN[c]` = `BERIKUT(L2.E12.GTV_P_TUNAI[c]) * L2.E12.HARI_MUKA[c] / L1.1.HARI_KAL`. Baris perantara dipakai karena di seluruh registry `BERIKUT` hanya membungkus satu rujukan.
- L1: tidak. Uang muka berubah: OPS-68 -943,5 / -1.339,3 / -1.209,7; OPS-70 -123,4 / -208,3 / -188,1. OPS-67 nol (porsi kredit kanal prinsipal nol), OPS-73 nol (tidak ada kanal prinsipal).
- Pos: uang muka pelanggan (liabilitas), kas atau revolver, bunga. Masukan: saldo pembuka (OPS-68 1.900, OPS-70 480) boleh dibiarkan; Januari lalu menanggung penyesuaian sekitar 950 dan 144.
- Porsi internal dan PPN atas uang muka ini tidak ikut (KELAS B nomor 3).

### 3.3 `registry-L2-E5.csv`

**R-b06. Utang kontraktor melebihi tagihan yang pernah terjadi (9b butir 6)**
- Sekarang: `L2.E5.UTANG_KONTRAKTOR[o]` = biaya konstruksi x (1 + PPN) x hari / hari kalender. Dengan 45 hari dan bulan pertama konstruksi, utang 1,45 kali tagihan; setoran ke kontraktor menjadi negatif.
- Usul: `MIN(AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN), L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L2.E5.HARI_BAYAR_KONTRAKTOR / L1.1.HARI_KAL)`. E12 menjaga hal yang sama di `SETOR_K` dan `SETOR_T`.
- L1: tidak. Masukan: tidak. Berubah hanya OPS-75 Maret, konsesi jalan tol: 8.056,452 menjadi 5.550,000 (-2.506,452). Perjanjian lain di OPS-75 dan PRD-77 punya saldo pembuka cukup, jadi batas tidak mengikat.
- Pos: utang kontraktor (liabilitas), arus kas operasi, kas atau revolver. Uji: PRD-77 sama persis; paket tanpa konsesi nol.

**R-b07. Pemakaian bahan E5 tanpa akun beban (9b butir 49)**
- Baris `L2.E5.BIAYA_BAHAN_T[t,m]` dan `L2.E5.BIAYA_BAHAN_Q[q,m]`: rumus tetap; `arus_saldo` SUBTOTAL menjadi ARUS; akun "TB:Beban pokok penjualan – per produk" (HPP). Jangan di `HPP_Q`, karena baris itu juga memuat energi yang sudah berakun.
- Perbaiki catatan `HPP_T` dan `HPP_Q`: "bahan lewat akun HPP".
- L1: tidak; masukan: tidak; laporan tetap. Kena 15 paket (OPS-69 tidak: bahannya nol). Tambahan akun HPP kumulatif: OPS-58 5.420,0 / 8.789,6 / 14.493,8; OPS-55 751,4 / 1.064,5 / 1.610,9; OPS-49 590,3 / 995,4 / 1.696,9; OPS-62 434,8 / 777,5 / 1.258,8; OPS-48 379,5 / 640,8 / 1.150,2; OPS-75 336,9 / 585,8 / 920,8; OPS-76 224,7 / 441,9 / 673,4; OPS-79 191,6 / 328,2 / 540,7; OPS-43 186,7 / 388,3 / 533,6; OPS-51 181,1 / 331,9 / 483,7; OPS-56 179,3 / 321,6 / 494,9; PRD-72 144,9 / 271,5 / 427,6; OPS-40 64,8 / 134,1 / 193,0; PRD-77 27,5 / 46,5 / 75,0; OPS-33 6,7 / 12,6 / 20,1.
- Menutup juga keputusan pemilik nomor 20 (akun HPP OPS-40 tanpa pengisi). Uji: akun laba rugi + laba = 0 di OPS-40, 43, 48, 51, 55, 56, 58, 62, 76, 79.

**R-b11. Bunga dikapitalisasi E5 tanpa akun lawan (9b butir 50)**
- Baris `L2.E5.BUNGA_KAPITAL[o]`: rumus tetap; MEMO menjadi ARUS; fsli "Beban keuangan – bunga dikapitalisasi"; akun baru lapis 2 `KAPITALISASI_BUNGA` "Pengurang beban bunga – bunga dikapitalisasi ke aset" (jenis beban).
- Laporan tetap. Akun baru kumulatif (kredit): OPS-75 2.533,3 / 5.146,0 / 7.907,9; PRD-77 1.583,3 / 3.170,1 / 4.759,4. L1: tidak; masukan: tidak.
- Uji: akun hak konsesi tidak berubah (dibaca dari baris SALDO), dan akun laba rugi + laba = 0 di OPS-75 setelah R-b07.

### 3.4 `registry-L2-E10.csv` dan `registry-L2-E11.csv`

**R-b10. Biaya pengembangan E10 dikapitalisasi tanpa akun lawan (temuan baru; pola 9b butir 52)**
- Baris baru `L2.E10.KAPITAL_PENGURANG`, ARUS, akun `KAPITALISASI_BIAYA` = `L2.E10.KAPITAL_TOTAL`.
- `L2.E10.POOL_SDM_OPS` = `L2.E10.DASAR_SDM - L2.E10.KAPITAL_PENGURANG - L2.E10.RD_TOTAL` (nilai sama).
- Laporan tetap; L1 dan masukan tidak. Akun kumulatif (kredit): OPS-73 518,8 / 1.051,2 / 1.605,0; OPS-74 521,2 / 1.118,2 / 1.615,1. OPS-69, 76, 78 nol.
- Sisa selisih TB sesudahnya persis akun beban penelitian (`K14_BEBAN_RD`), yang juga pencatatan ulang gaji: KELAS B nomor 6.

**R-b12. Bunga dan overhead proyek E11 dikapitalisasi tanpa akun lawan (temuan baru)**
- Baris baru, ARUS: `L2.E11.BUNGA_KAP_PENGURANG` = `L2.E11.BUNGA_KAP_TOTAL`, akun `KAPITALISASI_BUNGA`; `L2.E11.OVH_KAP_PENGURANG` = `JUMLAH_r(L2.E11.OVH_KAPITAL[r])`, akun `KAPITALISASI_BIAYA`.
- `L2.E11.IF_BUNGA_DIKAPITALISASI` = `L2.E11.BUNGA_KAP_PENGURANG`.
- `L2.E11.IDLE` = `JUMLAH_g(L2.E11.POOL_NILAI[g]) - L2.E11.OVH_KAP_PENGURANG` (nilai sama; membuat baris baru sampai ke laba). Agar `CEK_ALOKASI` tidak menjadi cek terhadap dirinya sendiri, ganti suku `L2.E11.IDLE` di cek itu dengan rumus `IDLE` yang lama.
- Laporan tetap; L1 dan masukan tidak. PRD-72 kumulatif: bunga 571,2 / 1.122,7 / 1.740,0; overhead 1.845,4 / 3.441,8 / 5.380,8. Sisa TB sesudahnya = `IDLE` E11 312,3 sejak Februari (KELAS B nomor 6).

### 3.5 Lapis khusus

**R-b13. Akun perbaikan garansi OPS-63 tanpa lawan (9b butir 53).** `registry-L3-OPS-63.csv`, `L3.OPS63.BIAYA_PERBAIKAN_E7`: akun menjadi "TB:Provisi biaya pemeliharaan", sama dengan sel tujuannya `L2.E7.BIAYA_PERBAIKAN`; mesin lalu melewati baris pengisi. Laporan tetap; `K18_PROVISI_GARANSI` hilang dan jumlah akun neraca Maret -15 menjadi 0. Cacat yang sama di PRD-60 ada di lingkup 10a. Hindari dikerjakan dua kali bila 10a juga mencatat OPS-63.

**R-b14. Hari piutang OPS-62 salah kurung (CELAH-REGISTRY OPS-62 no. 1; memo).** `L3.OPS62.HARI_PIUTANG` = `JIKA(L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL, (L3.OPS62.F_PIUTANG * L1.1.HARI_KAL) / (L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL), L1.0.NOL)`. Nilai sekarang 1.080 juta "hari"; seharusnya 35,6 / 34,7 / 33,9 hari.

**R-b15. Honor guru dan upah regu dijumlah dua kali (9b butir 65; memo).** `L3.OPS51.F_GURU` = `L2.E5.UPAH_T[t=kursi kelas]`; `L3.OPS51.BIAYA_GURU_KURSI` = `JIKA(L2.E5.UNIT_TERSEDIA[t=kursi kelas], L2.E5.UPAH_T[t=kursi kelas] / L2.E5.UNIT_TERSEDIA[t=kursi kelas], L1.0.NOL)`; `L3.OPS58.F_CREW` = `JUMLAH_t(L2.E5.UPAH_T[t])`. `UPAH_T` sudah memuat upah variabel lewat biaya SDM langsung. F_GURU OPS-51 berubah -14,4 / -17,4 / -20,3 (dihitung); OPS-58 nol.

### 3.6 KELAS C, netral selama isian baru kosong
Semua: L1 tidak disentuh, masukan tidak diubah, paket berubah sekarang = tidak ada. Uji bersama: jalankan 80 paket sebelum dan sesudah, selisih harus nol; lalu isi di salinan dan cocokkan tangan.

**R-b16. Saldo pembuka uang muka dan insentif E5 dilepas (memo butir 4a; 9b butir 3 dan 18).** Pola `L1.12.PREPAID_AMORT_AWAL`:
- Isian baru `L2.E5.SISA_MASA_MUKA[c]` (bulan, KUANTITAS).
- `L2.E5.MUKA_AWAL_LEPAS[c]` (MEMO) = `MIN(JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E5.SALDO_MUKA[c]), AWAL(L2.E5.MUKA_AWAL_SISA[c])), JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA(L2.E5.SISA_MASA_MUKA[c], AWAL(L2.E5.SALDO_MUKA[c]) / L2.E5.SISA_MASA_MUKA[c], L1.0.NOL), AWAL(L2.E5.MUKA_AWAL_LEPAS[c])))`
- `L2.E5.MUKA_AWAL_SISA[c]` (MEMO) = `JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E5.SALDO_MUKA[c]), AWAL(L2.E5.MUKA_AWAL_SISA[c])) - L2.E5.MUKA_AWAL_LEPAS[c]`
- `L2.E5.DIAKUI_MUKA[c]` = `GARIS_LURUS(L2.E5.TERIMA_MUKA[c], L2.E5.MASA_MUKA[c], L1.1.PERIODE) + L2.E5.MUKA_AWAL_LEPAS[c]`
- Insentif, bentuk sama: `SISA_MASA_INSENTIF[c]`, `INSENTIF_AWAL_LEPAS[c]`, `INSENTIF_AWAL_SISA[c]` atas `SALDO_INSENTIF[c]`; `INSENTIF_AMORT[c]` = `GARIS_LURUS(L2.E5.INSENTIF_BAYAR[c], L2.E5.MASA_INSENTIF[c], L1.1.PERIODE) + L2.E5.INSENTIF_AWAL_LEPAS[c]`.
- Bila diisi: OPS-40, 48, 49, 51, 55, 56, 58, 62, 69, 75, 76, PRD-72. Dasar piutang dan dasar PPN turun, saldo muka turun; insentif menurunkan pendapatan.

**R-b17. Saldo pembuka aset pengembangan E8 diamortisasi (memo butir 5).** Isian `L2.E8.SISA_MASA_PENGEMBANGAN`; baris `PENGEMBANGAN_AWAL_LEPAS` dan `PENGEMBANGAN_AWAL_SISA` dengan rumus R-b16 atas `L2.E8.SALDO_PENGEMBANGAN` tanpa indeks; `L2.E8.AMORT_PENGEMBANGAN` = rumus sekarang `+ L2.E8.PENGEMBANGAN_AWAL_LEPAS`. Bila diisi 36 bulan: beban per bulan OPS-50 4,2; OPS-52 1,7; OPS-53 1,7; OPS-54 5,0; OPS-63 11,1.

**R-b18. Bunga hanya atas hak yang masih dibangun (9b butir 5).** Isian `L2.E5.PORSI_HAK_BEROPERASI[o]` (%). `L2.E5.BUNGA_KAPITAL[o]` = `MIN(AWAL(L2.E5.SALDO_HAK[o]) * (L1.0.SATU - L2.E5.PORSI_HAK_BEROPERASI[o]) * L2.E5.TARIF_KAPITAL[o] / L1.0.BULAN_PER_TAHUN, JUMLAH_f(L1.12.BUNGA[f]))`. Bila diisi: OPS-75, PRD-77 (PRD-77 sudah mengamortisasi hak yang sama).

**R-b19. Ruang komersial keluar dari lalu lintas (9b butir 12).** Isian `L2.E5.PORSI_BUKAN_LALIN[t]` (%). `L2.E5.LALIN_PERIODE[o]` = `JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c]) * (L1.0.SATU - L2.E5.PORSI_BUKAN_LALIN[t])) * L2.E5.PORSI_LALIN[o]`. Sejalan dengan catatan `L3.OPS75.LALIN_TOTAL`. Bila OPS-75 diisi satu untuk ruang komersial: amortisasi turun 556,9 / 476,5 / 575,6 (klaim 9b).

**R-b20. Bagi hasil dari pendapatan perjanjiannya (9b butir 15).** Isian `L2.E5.PORSI_PDPT_KONSESI[o,c]` (%). `L2.E5.BAGI_HASIL[o]` = `JIKA(JUMLAH_c(L2.E5.PORSI_PDPT_KONSESI[o,c]), JUMLAH_c(L2.E5.PDPT_NETO_KANAL[c] * L2.E5.PORSI_PDPT_KONSESI[o,c]), JUMLAH_c(L2.E5.PDPT_NETO_KANAL[c]) * L2.E5.PORSI_LALIN[o]) * L2.E5.PCT_BAGI[o]`. Bila diisi: OPS-75.

**R-b21. Penyusutan bangunan properti investasi (9b butir 7).** Isian `PORSI_BANGUNAN` dan `SISA_MASA_PROPERTI`; `L2.E5.PENY_PROPERTI` = `JIKA(L2.E5.SISA_MASA_PROPERTI, MIN(L2.E5.SALDO_PROPERTI * L2.E5.PORSI_BANGUNAN / L2.E5.SISA_MASA_PROPERTI, L2.E5.SALDO_PROPERTI * L2.E5.PORSI_BANGUNAN - AWAL(L2.E5.AKUM_PROPERTI)), L1.0.NOL)` (ARUS, akun beban penyusutan); `L2.E5.AKUM_PROPERTI` = `AWAL(L2.E5.AKUM_PROPERTI) + L2.E5.PENY_PROPERTI` (SALDO, akun baru "Akumulasi penyusutan properti investasi"). Tambah `+ L2.E5.PENY_PROPERTI` ke `IF_HPP` dan `IF_PENY_LAIN`, kurangkan `AKUM_PROPERTI` dari `IF_ASET_TETAP_LAIN`. Bila diisi: OPS-56, OPS-76, PRD-72. Kapitalisasi baru ikut disusutkan atas masa yang sama; terima sebagai penyederhanaan.

**R-b22. Layanan tidak dipakai di kode tagih tertentu (9b butir 20).** Isian `L2.E5.PORSI_TANPA_LAYANAN[q,c]`. `L2.E5.VOL_LAYANAN[q,c]` = `JUMLAH_t(L2.E5.TERJUAL[t,c] * L2.E5.INTENSITAS[q,t]) * (L1.0.SATU - L2.E5.PORSI_TANPA_LAYANAN[q,c])`. Bila diisi: OPS-58.

**R-b23. Honor yang sudah berupa porsi tarif tidak diindeks lagi (9b butir 29).** Isian `L2.E8.PORSI_SUBKON_TANPA_INDEKS[p]` dan `L2.E5.PORSI_BORONG_TANPA_INDEKS[q]`. `L2.E8.BIAYA_SUBKON[p]` = `L2.E8.VOL_KERJA_P[p] * L2.E8.SUBKON_UNIT[p] * (L1.1.IDX_INFL * (L1.0.SATU - L2.E8.PORSI_SUBKON_TANPA_INDEKS[p]) + L2.E8.PORSI_SUBKON_TANPA_INDEKS[p])`. Di `L2.E5.UPAH_VARIABEL` keluarkan suku borongan layanan dari kurung indeks dan kalikan dengan `((L1.0.SATU - L2.E5.PORSI_BORONG_TANPA_INDEKS[q]) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH) + L2.E5.PORSI_BORONG_TANPA_INDEKS[q])` di dalam `JUMLAH_q`. Bila diisi: OPS-49, -6,2 / -17,4 / -35,9 (klaim 9b).

**R-b24. PPh final sewa (9b butir 39).** Isian `L2.E5.TARIF_PPH_FINAL[c]`. `L2.E5.IF_PPH_FINAL_BEBAN` dan `IF_PPH_FINAL_SETOR` = `JUMLAH_c(L2.E5.PDPT_NETO_KANAL[c] * L2.E5.TARIF_PPH_FINAL[c])`. Laba atas sewa final harus dikeluarkan dari PPh badan lewat isian `L1.13.KOREKSI`; tulis di catatan. Bila diisi: OPS-56, PRD-72. Tarif dan dasar pajaknya belum diperiksa ke peraturan.

**R-b25. Lembur tertagih menjadi pendapatan (9b butir 27).** Isian L3 `L3.OPS52.TARIF_LEMBUR_TAGIH[r]` dan `L3.OPS52.PORSI_LEMBUR_PELANGGAN[c]`; baris L3 `PDPT_LEMBUR` = `JUMLAH_r(L3.OPS52.JAM_LEMBUR_TERTAGIH[r] * L3.OPS52.TARIF_LEMBUR_TAGIH[r]) * L3.OPS52.PORSI_LEMBUR_PELANGGAN[c]` mengisi baris engine baru `L2.E8.PDPT_TAMBAHAN[c]` (ASUMSI, ARUS, akun K8_PDPT_JASA). Tambahkan `+ L2.E8.PDPT_TAMBAHAN[c]` ke `IF_PDPT_NETO`, `TAGIHAN`, dan suku pembatas `DIAKUI_DARI_MUKA`. Bila diisi: OPS-52, sekitar 48 / 44 / 59 (klaim 9b). Pastikan dulu harga kontrak belum memuat lembur.

**R-b26. Cadangan piutang konsesi dan kompensasi (9b butir 44).** Isian `L2.E5.PCT_CADANGAN_KONS[o]`; `CAD_KONS[o]` = `(L2.E5.SALDO_PIUT_KONS[o] + L2.E5.SALDO_PIUT_KOMP[o]) * L2.E5.PCT_CADANGAN_KONS[o]` (SALDO, akun baru "Cadangan kerugian piutang konsesi"); `BEBAN_CAD_KONS[o]` = `L2.E5.CAD_KONS[o] - AWAL(L2.E5.CAD_KONS[o])` (ARUS, akun beban kerugian piutang). Kurangkan cadangan di `BLOK_ASET_OPS` dan beban di `BLOK_PL_LAIN`. Bila diisi: OPS-75, OPS-79, PRD-77.

**R-b27. Cek jam dibayar lawan jam tersedia di E5 (9b butir 9).** Baris CEK baru `L2.E5.CEK_JAM_DIBAYAR` = `MIN(L1.0.NOL, L2.E5.HC_HARIAN * L2.E5.JAM_ORANG_HARI * L1.1.HARI_KERJA - JUMLAH_t(L2.E5.JAM_ORANG_T[t: L2.E5.BASIS_UPAH=JAM]))`. Negatif berarti jam dibayar per jam melebihi jam pekerja harian (regu bulanan dibayar lagi). Tidak mengubah angka laporan, tetapi jumlah cek akan tidak nol di sebagian paket; jadikan peringatan, jangan ikut jumlah cek.

## 4. KELAS B: pilihan pemilik (urut dampak bulanan atau saldo terbesar)
1. Pendapatan belum bernota E5 di aset kontrak dan dasar piutang (9b 2): saldo sampai 17.939 (PRD-77) dan 7.511 (OPS-58). Benar bila hari piutang dihitung sejak nota terbit; bila sejak layanan selesai, pakai pola E8.
2. Kewajiban konsesi tanpa kas disajikan di arus kas (9b 1): OPS-75 10.000 di Februari; juga OPS-76 2.400 dan OPS-69 1.200 di Januari. Catatan registry memilih penyajian bruto. Rumus siap: buang `KEWAJIBAN_KONSESI` dari `BLOK_CAPEX`, dan isi `IF_NONKAS_INVESTASI` E5 dengan jumlahnya; tanpa L1.
3. Uang muka prinsipal E12 di luar dasar PPN dan belum dikurangi porsi internal (sisa 9b 8): saldo OPS-67 sampai 9.932; PPN paket perjalanan bergantung skema pajaknya.
4. Piutang platform bruto atau neto dan saldo dompet di kas biasa (9b 43): dompet OPS-70 1.600 sampai 2.200, penyajian.
5. Penjualan antar-engine tanpa pasangan di sisi pembeli, termasuk aset belum ditagih, komisi, dan pembelian properti PRD-72 (9b 21 dan 22; memo bagian G): PRD-72 503,8 / 447,2 / 734,2; laba OPS-70 115 / 98 / 149.
6. Akun reklasifikasi tercatat ulang di TB (9b 51; keputusan 18): `BENCH` sampai 673,6 (OPS-63), beban penelitian E10 sampai 635,8 (OPS-73), beban bersama E9 317,4 (OPS-64), `IDLE` semua engine. Pilihannya akun lawan atau pos tanpa akun; hanya TB.
7. Komisi agen sewa OPS-56 dibebankan sekaligus atau ditangguhkan (9b 10): 264,6 / 163,6 / 601,8.
8. Mobilisasi OPS-58 punya tiga jalur pengakuan (9b 13): 516 / 304 / 562.
9. Tiket di muka diakui garis lurus atau sekaligus di bulan kunjungan (memo 4b): OPS-55 Januari 538,9 di kanal online.
10. Pajak daerah dan pungutan tidak masuk piutang (9b 16): sekitar 310 (OPS-48) dan 118 (OPS-55).
11. Luas perpanjangan OPS-56 ikut deposit, fit-out, komisi, dan luas tertunda (9b 38). Mengurangkannya tidak bisa sekarang: di masukan, luas diperpanjang melebihi `M2_BARU` (Maret 2.000 lawan 500), jadi isian memperlakukan `M2_BARU` sebagai luas baru saja. Putuskan arti isian lebih dulu.
12. Penerimaan di muka dari tarif kotor atau neto potongan (9b 19): OPS-79 192 di Januari; pola sama di OPS-48, 55, 56, 58, 62.
13. Tiket kedaluwarsa OPS-79 (9b 24): 84,1 di Januari. Kas total tetap benar karena seluruh penerimaan muka sudah dilepas garis lurus.
14. No-show OPS-48 (64,9 / 47,0 / 82,4) dan tiket hangus OPS-55 (66,1 / 23,9 / 42,8) (9b 25): ganda hanya bila volume terjual memuat yang tidak datang.
15. Promo mengurangi dasar PPN E12 atau tidak (memo 6): PPN OPS-67 -23,6 / -22,9 / -51,4; OPS-70 -31,3 / -24,9 / -37,3.
16. Lisensi baru menghasilkan pemeliharaan di kanal lisensi, bukan kanal pemeliharaan (OPS-74): 0 / 30 / 45, hanya pembagian kanal.
17. Sanksi lingkungan dapat dikurangkan pajak atau tidak (9b 30): pajak sekitar 33 (OPS-62).
18. Sampel mutu OPS-50 memakai bahan atau sudah termasuk standar pemakaian (9b 31): 23,9 / 19,4 / 27,5.
19. Trip OPS-62 menurut ton ditagih atau ton terolah (9b 36): 45,5 trip di Februari; catatan registry menyebut ton ditagih.
20. Truk timbang OPS-43 dari dua sumber (9b 37): rupiah tidak dihitung.
21. Dasar penyisihan penutupan dan pengembalian kapal (9b 40): tidak dihitung.
22. Klaim tertunda OPS-49 dipotong permanen atau dipulihkan (9b 41): tidak dihitung.
23. Premi asuransi rig OPS-58 dibebankan atau diamortisasi (9b 42): laten.

## 5. KELAS D dan butir di luar lingkup
- KELAS D dari 9b: 20 butir (48, 55, 57 sampai 64, 66 sampai 75). Tidak dikerjakan; dua perbaikan memo yang salah jelas dan murah sudah di R-b14 dan R-b15.
- Untuk 10a (L1 atau engine lain), 14 butir 9b: 4, 11, 14, 17, 23, 26, 32, 34, 35, 45, 46, 47, 54, 56.
- Pembagian 75 butir 9b: KELAS A 9 (6, 8, 28, 33, 49, 50, 52, 53, 65), KELAS C 12 (3, 5, 7, 9, 12, 15, 18, 20, 27, 29, 39, 44), KELAS B 20, KELAS D 20, lingkup 10a 14.

## 6. Urutan dan uji sesudah pemasangan
1. Pasang yang hanya TB dan memo dulu (R-b07 sampai R-b15 tanpa R-b06): `hasil.csv` semua pos laporan harus sama persis.
2. Pasang KELAS C: selisih 80 paket nol.
3. Pasang R-b01 bersama perubahan masukan, lalu R-b02, b05, b06, b03, b04 satu per satu dengan banding ke angka di blok.
4. Akun baru berlapis 2 supaya hanya masuk daftar akun paket yang memakainya: `KAPITALISASI_BIAYA`, `KAPITALISASI_BUNGA`.
5. Tambah uji tetap di luar registry: jumlah akun neraca TB = 0, dan akun laba rugi + laba = nilai akun reklasifikasi yang masih menunggu keputusan (KELAS B nomor 6).
6. Tinjau ulang kunci: 25 paket KELAS A, karena akun atau pos TB ikut masuk kunci.
