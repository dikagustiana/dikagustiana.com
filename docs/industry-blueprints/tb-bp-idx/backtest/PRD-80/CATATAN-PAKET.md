# CATATAN PAKET PRD-80 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Kompleks kilang dan pabrik pupuk. Tiga unit: proses utama (180 t/jam), blending dan tangki penerima, amonia dan urea (40 t/jam); operasi kontinu 3 giliran.
- **Umpan gabungan** = kapasitas unit utama x faktor operasi (92/80/90%) - umpan pelanggan jasa olah: 94,5 / 44,3 / 91,9 ribu ton. Hasil: ringan 30%, tengah 40%, berat 22%; belerang dan gas sisa jadi produk ikutan, sisanya loss dan suar bakar (4-5%).
- **Biaya gabungan** dibagi menurut nilai jual neto di titik pisah (bobot nilai jual relatif). Umpan USD 537-547/ton + biaya darat; kurs 16.200-16.300.
- **Pupuk urea** dari gas umpan 22 mmbtu/ton; **jasa olah** 25 / 15 / 25 ribu ton umpan pelanggan, tarif Rp 950 rb/ton.
- **Penugasan:** 40% produk tengah dan 70% urea ke kanal pemerintah pada HET + klaim subsidi (harga pokok x (1 + margin) - HET), koreksi verifikasi 2%. Subsidi Rp 71,9 / 39,2 / 62,4 M.
- **Februari:** turnaround 10 hari (henti 39%), Rp 60 M dikapitalisasi, Rp 9 M dibebankan, sisa inspeksi lama Rp 3 M dihapus, katalis baru Rp 45 M. Mulai ulang bertahap (faktor operasi 80%), utilisasi penentu 82% < normal 85%, sehingga **kapasitas menganggur Rp 0,87 M**. Gas umpan di bawah minimum kontrak: bayar ambil-atau-bayar Rp 18,1 M, Rp 3,6 M hangus; Maret gas susulan 30 rb mmbtu.
- **Angka per bulan:** pendapatan Rp 1.117 / 536 / 1.087 M; laba kotor 85,7 / 33,1 / 123,8 M; laba bersih 33,9 / 5,0 / 61,4 M; kas akhir 496 / 837 / 289 M (dividen Rp 150 M di Maret, tanpa rekening koran).
- Lapis umum disalin dari masukan PRD-01, anggota aset dan sewa dinamai ulang dan besaran disesuaikan; hari libur 0; saldo laba pembuka penyeimbang. Pembangkit `skenario_prd80/tulis_masukan.py` memeriksa tb_awal nol dan selaras saldo_awal, dimensi, anggota lapis 3, dan tidak ada sel engine terisi yang punya pengisi lapis 3.

## Input lapis khusus
- **Dihidupkan: 78 dari 78 ASUMSI.** Sebagian hanya untuk sebagian anggota: HET, margin subsidi, koreksi verifikasi, kuota, stok wajib (tengah, urea); RESEP_GAS (urea); REWORK (tengah, berat); DIO_IKUT (belerang); ONGKOS_DIST (komersial, pemerintah). HET kosong untuk produk lain dan diuji ISBLANK di Excel (sama dengan KOSONG() di mesin).
- **Tidak dihidupkan: 14 AKTUAL**, karena semua bulan BP.
- **Diisi di sel engine (tanpa baris lapis 3):** rendemen, jam mesin, dan jam orang unit blending; BASIS_UPAH (BULANAN); PORSI_BERSAMA; POOL_VAR_PCT; LUAS_PRODUK; **tiga tarif pool per jam unit** (listrik, air, pemeliharaan). Tidak diisi: SHIFT_CADANGAN (sudah 24 jam), DIO_BAHAN gas umpan (pipa, tanpa stok), SELISIH_PAKAI.

## Hasil mesin dan galat memo
- **Galat: 0.** Peringatan 4, semuanya BERIKUT di bulan terakhir. CEK_NERACA 0 di Februari dan Maret; Januari -1e-15 (sisa presisi Decimal; di workbook 0).
- CEK yang dinilai YA bernilai 0 (sisa presisi <=1e-16 di CEK_MUTASI_*, CEK_KREDIT_IKUTAN, CEK_ASET_KOMPONEN), **kecuali CEK_KAP_UNIT** unit utama (-5,2 / 0 / -13,6 rb ton) dan unit pupuk (-99 / -51 / -107 rb ton): lihat celah 1. Tanpa input lewat, keduanya positif (sisa 16,0 / 10,6 / 12,2 dan 7,4 / 5,6 / 2,8 rb ton).
- CEK lapis khusus (kuota, stok wajib, komponen aset engine) 0. CEK yang merujuk AKTUAL tidak nol di bulan BP dan tidak dinilai (11 di lapis 3, CEK_MASSA/SUSUT_UKUR/MASSA_RANTAI/PAKAI_GL di engine, L1.11.CEK_PENY).
- Galat memo: tidak ada di skenario dasar. Pos memo FSLI_5/6/9/11/12 membagi dengan TOTAL_KOMP atau DEPLESI_TOTAL tanpa penjaga (celah dikenal).

## Bukti workbook (`model/susunan_prd80.py`, `uji_prd80.sh`, `uji_ubah_prd80.py`)
- LibreOffice menghitung ulang 3.197 rumus, 0 galat. Excel lawan mesin: **2.952 dari 2.952 sel cocok**.
- Cek neraca 0 (pembuka dan tiap bulan), jumlah cek 0, termasuk rekonsiliasi beban pokok, aset kelolaan engine, dan liabilitas operasi lain lawan ekspor engine.
- Uji ubah asumsi: **9 dari 9 kasus cocok penuh**; delapan menyentuh input lapis khusus (harga dan subsidi, umpan dan hasil, ambil-atau-bayar, katalis dan turnaround, waktu henti dan kapasitas, pembongkaran dan kurs, stok dan NRV, energi dan jam).
- Regresi `uji_prd01.sh`: 2.091 dari 2.091 sel lawan mesin, 87 dari 87 lawan kunci.
- **Berkas bersama diubah: `susunan_e3.py`**, satu blok pilihan di akhir: `BEBAN_JUAL_KHUSUS` (baris laporan `JUMLAH_c(L2.E3.BEBAN_JUAL_LAIN[c])`). Paket ini mengisi BEBAN_JUAL_LAIN lewat BEBAN_DIST; tanpa baris itu beban penjualan workbook tidak sama dengan mesin. Baris lama tidak berubah.

## Celah registry yang ditemui (registry dan mesin tidak diubah); 5 baru
1. **Produk yang lewat unit tanpa diolah dihitung sebagai input unit (E3).** REND_UTAMA dan REND_PUPUK_P memberi rendemen penuh pada produk yang tidak memakai unit itu, sehingga INPUT_STASIUN memuat urea di unit utama dan produk kilang plus jasa olah di unit pupuk. Jam dan energi benar (bobotnya 0), tetapi CEK_KAP_UNIT negatif. Sejenis celah dikenal "CEK_KAP_UNIT tidak mengenal rute" (E2), kini juga di E3. Butuh penanda rute atau rendemen kosong = tidak lewat yang dihormati rumus L3.
2. **CEK_UMPAN_TAGIHAN membandingkan pemakaian (PAKAI_M) dengan volume tagihan pemasok.** Tagihan mengikuti pembelian (BELI_UNIT); selisih stok umpan akan tampil sebagai selisih.
3. **Ambil-atau-bayar hanya menghitung gas umpan.** GAS_DIAMBIL = PAKAI_M[gas umpan], padahal HARGA_GAS_USD berlaku untuk gas umpan dan gas bakar; gas bakar (energi) tidak ikut memenuhi minimum kontrak.
4. **Piutang kanal pemerintah satu DSO.** Catatan HARGA_PEM menyebut bagian HET dan bagian klaim subsidi punya hari tagih berbeda, tetapi lapis umum hanya punya L1.14.DSO per kanal.
5. **CEK_MASSA_GABUNGAN mengabaikan susut blending dan olah ulang.** Rumus memakai VOL_PROD (sesudah blending) dan loss terukur unit utama saja; susut tangki penerima (rendemen blending engine) dan REWORK akan tampil sebagai selisih neraca massa.
- **Dirujuk saja (dikenal):** pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.
- **Catatan, bukan celah:** katalis lama tidak dihapus saat katalis baru dipasang (AMORT_KAT memakai saldo awal + pasang dibagi umur sisa); umur sisa harus diisi ulang per bulan.

## Belum selesai
- Tidak ada kunci hitung tangan; KEBIJAKAN.md tetap kerangka (memang tidak dikerjakan).
- Skenario 12 bulan, lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Celah 1-5 menunggu keputusan pemilik.
- Pos FSLI lapis 3 (kecuali FSLI_17 dan FSLI_19 di sheet Kilang) tidak tampil sebagai baris sendiri; laporan memakai baris rangka engine.
- Asumsi rekaan yang perlu dipastikan pemilik: HET, margin subsidi, PPN penuh di semua kanal, tarif pajak 22%.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 butir 9 (satu-satunya butir PRD-80; `kerja/PENJAGA-PEMBAGI.md` bagian 4 tidak memuat PRD-80); BP-SKEMA §14. Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Yang diubah hanya `skenario_prd80/tulis_masukan.py` (konstanta `TIDAK_LEWAT`, satu loop isian, dan pemeriksaan berkas membaca baris registry E3 yang lebih baru dari `DAFTAR-INPUT.csv`, pola sama dengan PRD-14), lalu masukan dan keluaran dibangkitkan ulang. Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir):** rute (RUTE no. 9 = celah 1 paket ini). Lima penanda `L2.E3.TIDAK_LEWAT[p,s] = YA`: pupuk urea tidak lewat unit proses utama; produk ringan, tengah, berat, dan jasa olah tidak lewat unit amonia dan urea. Tidak ada isian angka yang perlu dihapus: rendemen penuh di sel itu datang dari rumus L3 `REND_UTAMA` dan `REND_PUPUK_P`, yang menurut daftar boleh tetap (tahap yang ditandai memakai `REND_EF` = 1). Unit blending tidak ditandai: semua produk diberi jam mesin dan jam orang di sana, dan daftar tidak memuatnya.

**Dibiarkan:** tidak ada butir PRD-80 lain di kedua daftar. Celah 2-5 bukan pengganjal isian dan tetap.

**Dikembalikan:** tidak ada. Sesudah pencabutan: galat 0, tetap hanya 4 peringatan BERIKUT; CEK_NERACA Jan -1e-15 (sisa Decimal, sama dengan sebelumnya), Feb dan Mar 0.

**Pengaruh ke angka** (pembanding: masukan lama dijalankan ke `/tmp/p80lama/out`): semua baris laporan identik sampai digit terakhir.

| Bulan | Laba bersih lama = baru | Total aset lama = baru |
|---|---|---|
| Jan | 33.863.144.794 | 4.008.937.807.327 |
| Feb | 4.998.115.816 | 4.083.369.769.910 |
| Mar | 61.390.851.040 | 4.088.978.985.596 |

- Yang berubah hanya 65 sel: `TIDAK_LEWAT`, `LEWAT`, `INPUT_STASIUN`, dan `OUTPUT_STASIUN` di lima pasangan itu (15 sel masing-masing; arus semu menjadi 0), serta `CEK_KAP_UNIT` unit utama (-5,2 / 0 / -13,6 rb ton) dan unit pupuk (-99 / -51 / -107 rb ton), yang kini 0 di ketiga bulan. Ini memastikan catatan lama bahwa kapasitas cukup bila dihitung dengan produk yang benar-benar lewat. Jam, energi, upah, dan biaya tidak berubah karena bobotnya di sel itu memang sudah 0.
- Bagian lama yang kini usang: kalimat "kecuali CEK_KAP_UNIT ... lihat celah 1" di Hasil mesin, celah 1 di daftar celah, dan jumlah sel workbook 2.952 (kini 2.967).

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd80.sh`: 3.197 rumus, 0 galat. Excel lawan mesin **2.967 dari 2.967** sel cocok (tambah 15 = lima penanda rute x 3 bulan). Di sheet Neraca, cek 0 pembuka dan tiap bulan; jumlah cek 0.
- `python3 model/uji_ubah_prd80.py`: **9 dari 9 kasus** cocok penuh (sama dengan sebelumnya).
- `susunan_prd80.py` dan `uji_ubah_prd80.py` tidak diubah. Penanda rute tampil sendiri di Asumsi (5 baris "Tidak melalui tahap (YA)") lewat `susunan_e3.py`.
