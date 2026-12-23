# CATATAN PAKET PRD-23 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Pabrik kabel listrik, panel listrik, dan lampu tanpa nama. Empat produk: kabel instalasi dan kabel daya (meter, harga terikat harga acuan tembaga), panel listrik (unit, nilai kontrak per pesanan), lampu dan perlengkapan (unit). Enam stasiun: drawing dan annealing, stranding dan ekstrusi, uji dan rilis kabel, fabrikasi box panel, perakitan dan FAT panel, perakitan lampu. Bahan: rod tembaga, compound, komponen panel, pelat baja, cat, komponen lampu, kemasan dan drum. Energi: listrik, gas. Empat kanal: distributor listrik, kontraktor dan proyek, pabrik pengguna, daring.
- Harga acuan tembaga 150 / 152 / 156 rb per kg; harga rod naik seiring. Harga kabel = premi konversi + kg tembaga per meter × acuan.
- Pendapatan 9,43 / 5,77 / 10,67 miliar. Laba kotor 1,08 / 0,63 / 1,63 miliar (10,8–15,3%). Laba bersih 362 / 117 / 716 juta. Margin per produk positif tiap bulan: kabel instalasi 3–8%, kabel daya 7–11%, panel 18–28%, lampu 25–31%.
- Februari sepi proyek. Maret ramai menjelang hari raya (libur 8 hari, THR dibayar).
- Stranding dan ekstrusi adalah stasiun penentu tiap bulan. Januari utilisasi 88% (di atas normal 85%). **Februari 80% < 85%: beban kapasitas menganggur 38,8 juta.** Maret 114%: satu shift cadangan ekstrusi terbuka (101 juta).
- Kas 1,0 / 4,67 / 1,0 miliar. Januari dan Maret di kas minimum 1 miliar. Rekening koran terpakai 99 juta di Januari, lunas di Februari, lalu 2,97 miliar di Maret (THR, dividen 600 juta, capex lini ekstrusi, stok naik).
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka adalah penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv` (jumlah nol).

Pembangkit: `skenario_prd23/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-21 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 44 baris ASUMSI L3**, termasuk GRUP_STASIUN, BASIS_UPAH_L3, KAP_JAM_L3 (hanya memo), dan JAM_ESTIMASI (hanya ke cek).
- **Tidak dihidupkan:** 19 baris AKTUAL (surat jalan, diterima, pemakaian, komponen kurang, neraca massa tembaga, biaya pesanan diserahkan, meter ekstrusi/rilis/grade B/potong, mutasi jadi GL, input/baik/reject fisik, pendapatan GL, kelompok GL). Semua bulan BP.
- Sengaja kosong secara bisnis: tembaga di resep panel dan lampu (busbar masuk komponen panel), afal panel (reject diperbaiki), cat kabel.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, BASIS_PAKAI, STASIUN_PROSES (cat di fabrikasi box), LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, pool dasar dan tarif. KLAIM_PCT dan PENGHAPUSAN_PCT kosong. Blok engine opsional (cukai, garansi, royalti, NRV, usang, pengembangan, PPnBM) tidak dihidupkan.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal 1e-17 di Maret). **Tidak ada galat sama sekali**, juga di memo. Hanya 3 peringatan biasa: BERIKUT di bulan terakhir.
- Cek engine yang dinilai: CEK_KAP, CEK_JAM_ORANG, CEK_HC, CEK_ALOKASI, CEK_UPAH_UTUH, mutasi bahan dan jadi = 0. Pengecualian: `L2.E2.CEK_KAP_UNIT` negatif di fabrikasi box, perakitan panel, dan perakitan lampu (celah 1; tidak ditampilkan di workbook).
- Cek lapis khusus: `CEK_JAM_ESTIMASI` dinilai mesin dan = 0 (estimasi diisi sama dengan jam teknisi). 11 cek lainnya pembanding AKTUAL; yang tidak nol di bulan BP ditandai mesin "TIDAK dinilai, merujuk AKTUAL" (PAKAI, KEKURANGAN, PESANAN_PANEL, BIAYA_JADI, BAIK_MODEL, PENDAPATAN, OVERHEAD); sisanya nol karena semua sukunya aktual.

## Celah registry yang ditemui (registry tidak diubah)
1. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17/PRD-21). Kabel "masuk" stasiun panel dan lampu, panel dan lampu "masuk" stasiun kabel. Akibatnya:
   - `CEK_KAP_UNIT` negatif di stasiun panel dan lampu: meter kabel ikut dijumlah dengan unit.
   - Upah borongan per stasiun dikalikan keluaran SEMUA produk. Borongan di perakitan lampu membuat kabel instalasi menanggung ±2,2 miliar per bulan (dicoba, lalu dibatalkan). Isian: perakitan lampu BULANAN; borongan ditaruh di uji dan rilis kabel (12 per meter). Panel dan lampu ikut terhitung ±0,1 juta per bulan.
   - Basis pakai PROSES (cat) dijumlah atas keluaran semua produk di fabrikasi box. Aman karena resep cat kabel kosong.
   - Jam mesin, jam orang, energi, dan reject aman karena isiannya per produk dan stasiun.
2. **Bagi nol tanpa penjaga yang masuk laporan; diakali dengan isian dan DICATAT di sini:** `DRUM_PER_UNIT = 1 / PANJANG_DRUM[p]` untuk semua produk, lalu masuk `RESEP[p, kemasan dan drum]`. Panel dan lampu tidak punya "panjang kabel per drum". Isian: panel 1 (satu peti per unit), lampu 50 (unit per karton). Harga satu bahan "kemasan dan drum" dipakai untuk drum dan karton. Usul: `JIKA(PANJANG_DRUM, …, NOL)` dan bahan kemasan terpisah dari drum.
3. `PENY_UNIT` hanya memakai `L1.11.PENY_TUJUAN[u=PABRIK]`. Penyusutan aset hak guna pabrik (`L1.12.PENY_ROU_TUJUAN`, gudang sewaan mulai Februari) masuk pool penyusutan engine, tetapi tidak dikurangkan di `CASH_COST_U`. Biaya tunai per unit sedikit terlalu tinggi.
4. `HARGA_JUAL_TEMBAGA` berdimensi p saja, lalu masuk `L2.E2.HARGA[p,c]`. Harga daftar sama untuk semua kanal. `DISKON_KANAL` juga per kanal saja.
5. `MARGIN_PANEL` merujuk `L2.E2.MARGIN_UNIT`, yang tidak disusun di `susunan_e2.py`. Di workbook baris itu dilebur (LEBUR di `susunan_prd23.py`); nilainya sama dengan MARGIN_U panel.
6. `CEK_JAM_ESTIMASI` membandingkan dua ASUMSI tanpa catatan "Hanya bulan AKTUAL". Di bulan BP nilainya hanya selisih dua isian rencana.
7. `L2.E2.CEK_JAM_ORANG` tidak menghitung operator shift cadangan (celah 4 PRD-21). Skenario Maret dijaga: jam orang ekstrusi masih di bawah jam orang shift dasar.
8. Lapis umum: `L1.8.KIRIM_UNIT` per kanal dikalikan volume jual semua produk. Meter kabel dan unit panel atau lampu dicampur dalam satu tarif.
9. Duplikat ringan: `UTIL_STASIUN` sama dengan `L2.E2.UTILISASI`, dan `HARGA_LOT_TERPAKAI` sama dengan `L2.E2.HARGA_RATA`. `KELOMPOK_GL` dan `OVH_GL` AKTUAL tidak diisi.

## Workbook
- `model/susunan_prd23.py` memakai `susunan_e2.py` apa adanya. Satu-satunya tambahan: LEBUR `L2.E2.MARGIN_UNIT` di berkas paket sendiri. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd23.sh` menghasilkan `p23x.xlsx`/`p23x.json`; mesin ke `/tmp/p23`.
  - Hitung ulang LibreOffice: 0 galat (3240 rumus).
  - Excel lawan mesin: 3099 dari 3099 sel cocok.
  - Lembar Cek: neraca 0 dan semua baris cek 0 tiap bulan, jumlah cek 0.
- `CEK_JAM_ESTIMASI` tampil di Asumsi di bawah jam estimasi, bukan di lembar Cek. Baris itu tetap (kolom D), sehingga tidak masuk jumlah cek bulanan.
- `model/uji_ubah_prd23.py`: 6 kasus. Semuanya menyentuh input lapis khusus; dua juga menyentuh engine atau skenario. 6 dari 6 cocok penuh (3099/3099).
- Regresi `model/uji.sh` setelahnya: 7800/7800, 1968/1968, kunci 87/87.
- Tidak ditampilkan: semua baris AKTUAL, cek pembanding aktual, OVH_GL, dan CEK_KAP_UNIT. Golongan stasiun, basis upah, dan basis pakai dilebur ke rumus.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 (butir 15, 21) dan `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 10); BP-SKEMA §13–§14. Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd23/tulis_masukan.py`, lalu masukan dan keluaran dibangkitkan ulang. Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir: RUTE no. 15, celah 1):**
- 15 penanda `L2.E2.TIDAK_LEWAT[p,s] = YA` (tabel `RUTE` di pembangkit). Kabel hanya lewat drawing, ekstrusi, dan uji. Panel hanya lewat fabrikasi box dan FAT. Lampu hanya lewat perakitan lampu.
- Penempatan borongan dikembalikan ke stasiun semestinya. Perakitan lampu memakai basis BORONG dengan `TARIF_BORONG_L3` Rp 950 per lampu keluar (REKAAN). Uji dan rilis kabel kembali ke BULANAN, seperti drawing dan ekstrusi; tarif 12 per meter dicabut. Tarif 950 dipilih supaya borongan Januari dekat borongan kabel lama (8,76 lawan 9,17 juta). Basis upah tetap keputusan pemilik: kembali ke pola lama cukup dua baris (`BASIS_UPAH` dan `TARIF_BORONG_L3`).
- Tambahan yang diperlukan rute: `L2.E2.STASIUN_PROSES[perakitan lampu] = YA`. Cat lampu (`CAT_UNIT` 0,02) dulu terhitung lewat keluaran semu lampu di fabrikasi box. Tanpa titik pakai ini, cat lampu menjadi nol. Kini cat lampu dihitung atas keluaran perakitan lampu, sedangkan cat panel tetap di fabrikasi box.

**Dibiarkan (2 butir):**
- `PANJANG_DRUM` panel 1 dan lampu 50 (PENJAGA no. 10, "bisa"). `DRUM_PER_UNIT` kini dijaga, tetapi isian ini mewakili peti panel dan karton lampu nyata. Kalau dicabut, biaya kemasan panel dan lampu hilang. Pencabutan yang benar butuh bahan kemasan terpisah dari drum, dengan resep dan harganya sendiri (baris L3 baru; perubahan registry). Celah 2 tetap; usul bahan terpisah tetap.
- Maret dijaga di bawah batas jam orang shift dasar (RUTE no. 21, BELUM). `CEK_JAM_ORANG` belum menghitung operator shift cadangan. Celah 7 tetap.

**Dikembalikan:** tidak ada. Sesudah pencabutan: CEK_NERACA ≤ 1e-17 tiap bulan (workbook 0). Tidak ada galat; tetap hanya 3 peringatan "BERIKUT". Margin per produk tetap positif tiap bulan.

**Pengaruh ke angka.** Pembanding: masukan lama dijalankan ke `/tmp/p23c/lama`. "Rute saja" (penanda dan titik cat, borongan tetap di uji) dijalankan ke `/tmp/p23c/rute`.

| Bulan | Laba bersih lama | Laba bersih baru | Selisih | Total aset lama | Total aset baru | Selisih |
|---|---|---|---|---|---|---|
| Jan | 361.564.760 | 363.170.567 | +1.605.808 | 31.061.070.539 | 31.062.186.422 | +1.115.884 |
| Feb | 116.671.367 | 116.050.449 | −620.917 | 33.449.049.830 | 33.450.749.190 | +1.699.360 |
| Mar | 715.577.014 | 715.311.643 | −265.371 | 36.064.586.107 | 36.068.642.023 | +4.055.916 |

- **Rute saja:** laba bersih +0,14 / +0,18 / +0,30 juta; total aset −0,35 / +0,10 / −0,50 juta. Dua sumber:
  - borongan semu panel dan lampu di uji hilang (0,11–0,15 juta per bulan);
  - cat lampu kini atas keluaran perakitan lampu, bukan keluaran semu fabrikasi box. Keluaran semu itu lebih besar karena reject perakitan lampu 1,5%. Pemakaian cat turun 2,8 / 3,6 / 3,6 kg.
  
  `CEK_KAP_UNIT` fabrikasi box, FAT, dan perakitan lampu kini 0 tiap bulan; dulu −0,56 sampai −0,84 juta, dari meter kabel yang ikut terjumlah. Memo `YIELD_TEMBAGA` panel dan lampu kini 0, karena keduanya tidak lewat drawing; dulu 1. Pendapatan tidak berubah.
- **Borongan dipindah ke lampu** adalah sumber selisih utama. Upah variabel menjadi 21,8 / 23,2 / 28,1 juta (lama 22,4 / 19,2 / 27,6). Borongan kabel lama (9,2 / 7,4 / 10,6 juta) hilang dari HPP kabel, yang hampir seluruhnya terjual. Borongan lampu (8,8 / 11,5 / 11,3 juta) mengikuti produksi lampu. Februari tinggi karena stok lampu dibangun, dan sebagian upah itu tertahan di persediaan lampu: saldo jadi lampu +2,7 / +7,0 / +7,1 juta. Karena itu laba Januari naik, Februari–Maret turun, dan total aset naik. Selisih terbesar 0,53% laba bersih (Februari) dan di bawah 0,02% total aset.
- `L2.E2.UPAH_PRODUK` per produk bergeser: kabel instalasi −7 sampai −10 juta, lampu +9 sampai +11 juta per bulan. Margin lampu turun 0,5–0,9 poin dan kabel instalasi naik 0,2–0,3 poin. Panel praktis tetap.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd23.sh`: 3.240 rumus, 0 galat. Excel lawan mesin **3.144 dari 3.144** sel cocok; dulu 3.099, dan tambahannya 45 sel penanda rute. Neraca: cek 0 di pembuka dan tiap bulan. Lembar Cek: semua baris 0 tiap bulan, jumlah cek 0.
- `python3 model/uji_ubah_prd23.py`: **6 dari 6 kasus** cocok penuh (3.144/3.144).
- `susunan_prd23.py`: hanya dua kalimat di lembar Catatan, tentang titik pakai cat dan rute/borongan; rumus tidak berubah. Penanda rute tampil sendiri di Asumsi lewat `susunan_e2.py`: 15 baris "Tidak melewati stasiun (YA)". `uji_ubah_prd23.py`: kasus 6 kini mengubah borongan perakitan lampu ke 1.200, bukan borongan uji ke 15, karena uji tidak lagi berborongan.
- `CEK_KAP_UNIT` tetap tidak ditampilkan di workbook. Menampilkannya kini mungkin (nilainya 0), tetapi itu perubahan susunan di luar keperluan pencabutan.

**Bagian lama yang kini usang:**
- celah 1 (rute dan borongan), yang tertutup untuk paket ini lewat BP-SKEMA §14;
- "Pengecualian `CEK_KAP_UNIT` negatif";
- "cat di fabrikasi box" sebagai satu-satunya titik pakai;
- hitungan "3099 dari 3099" sel.

Celah 2 (drum/peti/karton) dan celah 7 (jam orang shift cadangan) tetap.

`DAFTAR-INPUT.csv` belum dibangkitkan ulang. Berkas itu tidak memuat `TIDAK_LEWAT`, dan dibuat oleh `alat/siapkan_backtest.py`, yang di luar lingkup ini.

## Pengganjal dicabut, gelombang kedua (Des 2026)
Dasar: `kerja/SISA-CELAH.md` bagian 3 (baris PRD-23) dan BP-SKEMA §15 (`JAM_ORANG_EFEKTIF`, `TARIF_BORONG_PRODUK`). Registry, paket, mesin, `alat/`, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd23/tulis_masukan.py` (satu isian), `model/susunan_prd23.py` (tiga baris tampilan), lalu masukan dan keluaran dibangkitkan ulang. Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir: RUTE no. 21, celah 7).**
- Isian pengganjalnya (tafsiran pencabut): `L3.PRD23.JAM_ORANG_LAIN[kabel daya, stranding dan ekstrusi]` = 0,045. Nilai ini di bawah jam orang yang tersirat dari isian lain di stasiun yang sama: 3 operator per lini (`ORANG_LINI`) × 1/42 lini-jam per meter (`JAM_MESIN_STD`) = 0,0714. Kabel instalasi di ekstrusi sudah tepat 3 × 1/1200 = 0,0025, dan di stasiun kabel lain jam orang ≥ operator × jam mesin. Dengan 0,0714, Maret melewati jam orang shift dasar.
- Isian baru: 3/42 (0,071428571429), REKAAN. Jam orang ekstrusi menjadi 3.667 / 3.057 / 4.358 jam (dulu 2.963 / 2.468 / 3.501).
- Maret 4.358 > jam orang shift dasar 4.347, tetapi < 5.796 termasuk operator shift cadangan yang dibuka (`SHIFT_AKTIF` 1). `CEK_JAM_ORANG` tetap 0 tiap bulan. Dengan rumus lama (pembanding shift dasar) Maret akan −11,3 jam. Januari dan Februari di bawah shift dasar.
- `L1.9.CEK_HC` (lewat `HC_STASIUN`, masih shift dasar) tetap 0: kebutuhan operator tidak bergantung pada jam orang.

**Dibiarkan (1 butir):** `PANJANG_DRUM` panel 1 dan lampu 50 (celah 2). Butuh bahan kemasan terpisah dari drum (baris L3 baru dan anggota bahan baru); usulan di `kerja/SISA-CELAH.md` bagian 4. Bukan wewenang paket ini.

**Tarif borongan per produk: tidak dipakai.** Sesudah gelombang pertama, borongan hanya di perakitan lampu, dan hanya lampu yang lewat stasiun itu. Tidak ada borongan yang dipindah stasiun atau dirata-ratakan lagi. `TARIF_BORONG_PRODUK` kosong, jadi tidak ada kasus ubah baru untuknya.

**Dikembalikan:** tidak ada. Sesudah pencabutan: CEK_NERACA ≤ 1e-17 tiap bulan (workbook 0). Tidak ada galat; tetap hanya 3 peringatan "BERIKUT". Semua cek yang dinilai mesin 0. Margin per produk tetap positif tiap bulan.

**Pengaruh ke angka.** Pembanding: masukan sebelum gelombang ini dijalankan ke `/tmp/c2p23/lama`.

| Bulan | Laba bersih sebelum | Laba bersih sesudah | Selisih | Total aset sebelum | Total aset sesudah | Selisih |
|---|---|---|---|---|---|---|
| Jan | 363.170.567 | 360.365.647 | −2.804.920 | 31.062.186.422 | 31.058.590.370 | −3.596.052 |
| Feb | 116.050.449 | 120.096.805 | +4.046.355 | 33.450.749.190 | 33.452.340.773 | +1.591.583 |
| Mar | 715.311.643 | 713.376.814 | −1.934.829 | 36.068.642.023 | 36.067.753.056 | −888.967 |

- Perubahannya berarti (Februari +3,5% laba bersih), karena pengganjal ini membawa angka: jam orang menjadi kunci pembagian upah langsung bulanan ke produk (`UPAH_PRODUK` memakai `JAM_ORANG_P`).
- Upah langsung total (`BIAYA_SDM[LANGSUNG]`) dan upah variabel tidak berubah. Hanya pembagiannya ke produk yang bergeser. Jam orang kabel daya naik 704 / 609 / 857 jam per bulan. Upah kabel daya naik 36,6 / 35,2 / 36,5 juta per bulan. Bagian produk lain turun: kabel instalasi −15 sampai −18 juta, panel −10 sampai −12 juta, lampu −7 sampai −10 juta.
- Laba dan aset berubah hanya lewat persediaan (BDP dan jadi): biaya yang tertahan di stok mengikuti porsi produk. Kas tidak berubah.
  - Saldo jadi kabel daya naik +7,0 / +26,2 / +20,7 juta, karena stoknya besar dan sedang dibangun. Saldo jadi produk lain turun.
  - BDP total turun −2,7 / −2,4 / −3,1 juta, karena BDP panel yang besar menanggung upah lebih sedikit.
  - Jadi total berubah −0,9 / +4,0 / +2,2 juta.
  - Persediaan total berubah −3,6 / +1,6 / −0,9 juta, sama dengan selisih total aset. Laba sebelum pajak bergerak searah; selisih PPh −0,8 / +0,4 / −0,2 juta.
  - Februari naik karena stok kabel daya dibangun paling banyak, sehingga upah yang tertahan di persediaan naik.
  - Selisih total aset di bawah 0,012%.
- Margin kabel daya turun: 6,4 / 5,1 / 9,4% (dulu 7,5 / 7,0 / 11,0%). Margin produk lain naik 0,6–1,5 poin. Pendapatan tidak berubah. Sel berubah > 0,5: 321, di 46 id (rantai HPP, persediaan, laba, pajak, dan unit economics); tidak ada sel baru atau hilang.

**Bukti workbook sesudah pencabutan.**
- `susunan_prd23.py` kini menampilkan `L2.E2.JAM_ORANG_TERSEDIA` dan `L2.E2.JAM_ORANG_EFEKTIF` di Produksi, sesudah `HC_STASIUN`, serta `L2.E2.CEK_JAM_ORANG` di Cek, bagian BATAS OPERASI. Tujuannya supaya cek yang dulu dijaga isian bisa dilihat di Excel. Ini hanya penempatan; rumusnya dari `susunan_e2.py`/registry.
- `bash model/uji_prd23.sh`: 3.312 rumus, 0 galat. Excel lawan mesin **3.198 dari 3.198** sel cocok. Angka sebelumnya 3.144; tambahannya 54 sel, yaitu 18 baris × 3 bulan.
- Lembar Cek: semua baris 0 tiap bulan, termasuk enam baris "Cek jam orang". Cek neraca 0, jumlah cek 0.
- Ekstrusi Maret di Excel: tersedia 4.347, termasuk shift tambahan 5.796, dibutuhkan 4.358.
- `python3 model/uji_ubah_prd23.py`: **6 dari 6 kasus** cocok penuh (3.198/3.198). Kasus tidak diubah.

**Bagian lama yang kini usang:**
- celah 7 (tertutup lewat BP-SKEMA §15);
- butir "Dibiarkan: Maret dijaga …" di gelombang pertama;
- margin kabel daya "7–11%" di cerita bisnis;
- laba bersih 360 / 120 / 713 juta, bukan 362 / 117 / 716;
- hitungan "3.144 dari 3.144".

`DAFTAR-INPUT.csv` tidak dibangkitkan ulang (tidak ada id baru; pembuatnya `alat/siapkan_backtest.py` di luar lingkup).

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini). Bagian A masih menyebut satuan "pak" ([SESUAIKAN]).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga 11 cek pembanding aktual L3 (termasuk neraca massa tembaga dan biaya pesanan panel) belum teruji.
