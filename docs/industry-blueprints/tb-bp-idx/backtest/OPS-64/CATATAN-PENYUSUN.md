# CATATAN PENYUSUN: skenario dan kunci OPS-64 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-64, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-41 (`KEBIJAKAN.md`, `CATATAN-PENYUSUN.md`, `kunci.csv`, `kunci_rinci.csv`, `masukan/*.csv`, tiga skrip `skenario_ops41/*.py`). Skrip: `/home/claude/skenario_ops64/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak isi folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. **Satu kelalaian kecil:** sekali saya menjalankan `ls /home/claude/backtest/OPS-64/` (tingkat atas paket ini, untuk memastikan `masukan/` kosong). Keluarannya memuat **nama** folder `paket` dan `tertutup`; isinya tidak dibuka dan tidak di-`ls`. `ls` lain hanya pada `skenario_ops31/`, `skenario_ops64/`, dan `OPS-64/masukan/` (kosong).
3. BP-SKEMA §1–§3 tidak dibaca (di `kerja/`). `PRD-03/masukan/anggota.csv` (disebut bagian P) tidak dibaca karena tidak ada di daftar boleh; pola dimensi lapis umum diambil dari `OPS-41/masukan/anggota.csv`.
4. Lapis umum disalin dari `skenario_ops41/hitung.py`, lalu setiap K-nn bagian A dan F–N dibandingkan kalimat per kalimat dengan OPS-41 (`diff` dua berkas kebijakan). Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, tafsiran yang dipakai, dan pos yang terpengaruh

1. **K-100, pos `L1.15.LAIN`.** Urutan K-100 menaruh "pendapatan investasi neto × porsi usaha pokok" sebagai baris sendiri sesudah lain-lain. Tafsiran: `L1.15.LAIN` = laba pelepasan aset register + input lain-lain − provisi saja; bagian investasi masuk `L1.15.EBIT` langsung. Terpengaruh: `L1.15.LAIN` (bila mesin memasukkannya, selisih = pendapatan investasi neto × porsi: 1.052 juta / 462 juta / 148 juta).
2. **K-101, EBITDA** = laba usaha (sudah memuat bagian investasi usaha pokok) + penyusutan total. Penurunan nilai dan kerugian kredit tidak ditambahkan kembali.
3. **Akun beban kerugian kredit pinjaman anak.** `AKUN-TB.csv` tidak punya akun beban untuk itu (hanya `K13_CKPN_PINJ` sebagai pengurang aset). Ditaruh di `AKUN:K13_BEBAN_PENURUNAN` bersama penurunan nilai penyertaan. Tebakan paling lemah; selisih di baris ini (beban bulanan 2,5 juta / 20 juta / −7,5 juta; kumulatif Maret 15 juta) dibaca sebagai beda penyajian lebih dulu.
4. **Label akun `K13_BEBAN_TRANS` dan `K13_BEBAN_PENDUKUNG`** berbunyi "Beban pokok – …", tetapi K-37 melarang keduanya masuk beban pokok penjualan. Tafsiran: akun TB menampung biayanya menurut sifat; pos `L1.15.HPP` tidak memuatnya (keduanya mengurangi pendapatan investasi neto).
5. **`L3.OPS64.PENURUNAN_MODEL`** ("tercatat dikurangi terpulihkan") ditulis sama dengan `L2.E9.BEBAN_PENURUNAN`, yaitu max(0; sebelum − terpulihkan) bila terpulihkan diisi, nol bila kosong. Bila mesin menulis selisih mentah, baris entitas anak operasi Februari akan −4.490.000.000 lawan 0 di kunci.
6. **`L3.OPS64.PERSEN_DIMILIKI`** ditulis untuk ketujuh investee (lembar akhir ÷ lembar beredar), walau hanya EKUITAS yang memakainya (bagian O menyebutnya memo untuk yang lain).
7. **Baris rinci per investee yang tidak berlaku untuk metodenya** ditulis nol: `UBAH_LR` untuk NW_OCI, `OCI_NW` untuk selain NW_OCI, `NILAI_PNY` untuk NW, `NILAI_NW` untuk BIAYA/EKUITAS, `DIV_POTONG` untuk selain EKUITAS, `BAGIAN_LABA` untuk selain EKUITAS.
8. **K-21, NW_OCI.** Kas akuisisi dikapitalisasi (`KAS_AKUIS`, arus kas investasi) = harga akuisisi + biaya transaksi; biaya transaksi 1.085.000 lalu muncul sebagai pengurang perubahan nilai wajar di OCI Februari.
9. **K-26 dengan hari ke kas > hari kalender.** Butir (b) = dividen × 45 ÷ 31 (lebih besar dari dividen); butir (a) mengikat, sehingga seluruh dividen menjadi piutang dan kas nol (entitas anak jasa Januari dan Maret). Hari ke kas kosong untuk obligasi dianggap nol.
10. **K-29.** Bunga obligasi atas nilai NW akhir bulan lalu (bukan nominal); PPh final bunga = 10% × bunga itu.
11. **K-34 dan K-86, saldo PPh final.** Saldo pembuka −3.000.000 (dibayar di muka) dan tetap −3.000.000 tiap bulan; masuk aset modal kerja sebagai +3.000.000. `L1.13.SALDO_PPH_FINAL` ditulis −3.000.000 (bertanda). `AKUN:UTANG_PPH_FINAL` = +3.000.000 (debit) tetap; `AKUN:PPH_FINAL` = beban kumulatif.
12. **K-35, tanda `L2.E9.KOREKSI_TOTAL`.** Positif menambah penghasilan kena pajak; nilainya negatif tiap bulan (−1.006 juta / −602 juta / −147 juta).
13. **`L1.13.OCI`** = pengukuran kembali (dengan tanda berlawanan) + OCI investasi NW_OCI termasuk selisih pelepasannya; `L1.13.OCI_UKUR_ULANG` hanya bagian imbalan kerja.
14. **`L2.E9.BEBAN_BERSAMA`** (rinci) = beban pokok penjualan K-37 (porsi 1 × SDM tiga kelompok + penyusutan register dan hak guna PABRIK).
15. **K-91.** `L1.14.DPO_BAHAN` diisi 14 hari dan utang usaha pembuka 12.000.000; utang usaha nol mulai Januari dan pelunasannya masuk arus kas operasi Januari.
16. **Pinjaman ke entitas anak** dan **piutang dividen** berada di saldo investasi (`L2.E9.INVESTASI_TOTAL`), bukan di aset modal kerja; titipan kas di liabilitas modal kerja. Akun TB: `K13_PINJ_ANAK`, `K13_CKPN_PINJ` (negatif), `K13_PIUT_DIV`, `K13_UTANG_BERELASI` (negatif).
17. **Saldo pembuka utang THR dan bonus** = orang × (pokok + tunjangan) × faktor × 9/12 dan × 10/12, **dibulatkan ke rupiah** supaya `tb_awal.csv` bulat (mis. bonus TIDAK_LANGSUNG 19.166.667).
18. **`L3.OPS64.BATAS_ALOKASI` dan `HASIL_DIMINTA`** (memo, bagian O) tidak diisi. Bila mesin membutuhkannya untuk cek memo, cek itu bisa galat; tidak merambat ke laporan.
19. **Ditulis dua kali** (pola OPS-41): saldo pembuka aset register di `isian.csv` (`L1.11.HARGA_AWAL`, `AKUM_AWAL`) dan `saldo_awal.csv` (`L1.11.HARGA`, `AKUM`); tujuan aset, tujuan sewa, dan jenis fasilitas di atribut `anggota.csv` dan di `isian.csv`. Metode investee **hanya** di atribut anggota `b` (`L3.OPS64.METODE_INVESTEE=…`), tidak di `isian.csv`.
20. **Saldo pembuka nilai nol ditulis eksplisit** di `saldo_awal.csv` (`NILAI_PNY` untuk investee NW, `NILAI_NW` untuk BIAYA/EKUITAS, `PIUT_DIV` nol). Baris `NILAI_TOTAL`, `INVESTASI_TOTAL`, `IF_INVESTASI`, `REGISTER_*`, dan baris AKTUAL lapis 3 tidak diisi.
21. **Tanda baris `AKUN:`**: debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari; akun neraca saldo akhir. `AKUN:UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan `AKUN:PPN_MASUK` = PPN masukan kumulatif; `AKUN:UTANG_PPH` dan `AKUN:PPH25` dengan pola sama (KONTRAK butir 9, pola OPS-41). `AKUN:SALDO_LABA` tidak ditulis. Jumlah semua baris `AKUN:` + saldo laba pembuka − dividen kumulatif = nol tiap bulan.
22. **K-71.** Februari kas sebelum rekening koran 213,5 juta < kas minimum 500 juta: ditarik 286,5 juta; Maret dilunasi seluruhnya.

## C. Syarat skenario bagian P

Kedua puluh syarat terpenuhi; bukti angka ada di `KUNCI.md` bagian 8. Syarat 20 hanya "boleh": di skenario ini saldo PPN dan utang PPh **tidak** pernah lebih bayar, jadi perlakuan lebih bayar (K-82, K-84, K-96) tidak teruji di OPS-64. Pembagi wajib tidak nol terpenuhi: lembar beredar diisi `*` untuk ketujuh investee; harga beli hanya diisi > 0 di bulan akuisisi; umur aset, masa sewa, dan masa manfaat diisi.

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Anggaran dengan harga beli kosong (biaya transaksi tanpa lembar, K-21) tidak diuji; ambigu apakah biaya itu dikapitalisasi untuk BIAYA/EKUITAS/NW_OCI.
2. Tidak teruji: dividen negatif, porsi bursa pecahan, pelepasan rugi, pelepasan BIAYA atau obligasi, akuisisi obligasi, harga pasar kosong, terpulihkan berulang di bulan berikutnya, posisi usaha kosong, saldo PPh final positif, PPN/PPh lebih bayar, setoran modal, rugi fiskal yang membuat PPh nol, valas, input L1.17, derivatif, kas dibatasi, talangan, porsi internal, sewa dengan saldo pembuka.
3. Pos analisis bagian O (memo dan cek) tidak masuk kunci kecuali yang ada di `POS-RINCI.csv`.
4. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan yang benar-benar terpisah: 135 identitas (`KUNCI.md` bagian 7), kas metode langsung, kontrol mutasi saldo investasi K-38, dan neraca saldo dari baris `AKUN:`.
