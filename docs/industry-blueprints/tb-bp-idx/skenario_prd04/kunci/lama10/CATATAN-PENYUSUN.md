# CATATAN PENYUSUN KUNCI PRD-04

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd04/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`), dijalankan dengan `python3 -I`. Masukan (`masukan/*.csv`) dibaca apa adanya dan tidak diubah.

## 1. Bahan yang dibaca
`KONTRAK.md`, `PRD-04/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-04/masukan/*.csv`, serta pola PRD-03 (`skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py`, `PRD-03/kunci.csv`) dan `skenario_ops31/tulis.py`. Tidak ada registry, paket, `tertutup/`, mesin, keluaran mesin, atau `/tmp` yang dibuka.

## 2. Kalimat ambigu atau kurang, tafsiran yang dipakai, pos terpengaruh

| No | Kebijakan | Masalah | Tafsiran dipakai | Pos terpengaruh |
|---|---|---|---|---|
| 1 | K-24, K-124 (resep 1/48, 1/24, 1/96, 2/3) | Masukan berisi desimal terpotong (0,020833333333; 0,666666666667; dst.), bukan pecahan tepat. | Dipakai angka masukan apa adanya. Beda dengan pecahan tepat < 1e-11 relatif, tidak terlihat di rupiah. | bahan, pembelian, persediaan |
| 2 | K-33 butir 2 | Upah langsung E3 tidak ditelusuri; seluruh SDM LANGSUNG × 0,55 dibagi menurut jam orang (semua tahap, liter masuk × jam orang/liter masuk). | Persis begitu, termasuk 55% upah harian dan biaya shift E2. | L2.E3.UPAH_PRODUK, biaya produksi E3, HPP |
| 3 | K-33 butir 1, K-133 butir 1 | "Liter keluar tahap BORONG" untuk tahap terakhir. | Liter keluar pengemasan = volume produksi; jam orang tahap JAM = liter masuk tahap × jam orang per liter masuk. | UPAH_VARIABEL kedua engine, UPAH_HARIAN |
| 4 | K-121a butir 3 | Input produksi air minum yang tidak lewat pencampuran. | Faktor hilir pencampuran untuk air minum = faktor hilir pengisian (stasiun tak dilewati bernilai 1), jadi input = liter masuk pengisian. Liter masuk pencampuran air minum = 0. | bahan E2, INPUT_STASIUN |
| 5 | K-22a, K-122a | Biaya shift dikali indeks upah (1,05). | Shift dibuka = min(cadangan, ⌈kekurangan ÷ jam per shift⌉); biaya = shift × biaya dasar × 1,05. E3: 25,2 jt Maret; E2: 21 jt Februari dan Maret. | BIAYA_SHIFT, UPAH_HARIAN, utang gaji |
| 6 | O.2 akun laba rugi | Isi AKUN:HPP dan OVH_*. | AKUN:HPP = beban pokok per produk kedua engine saja (tanpa idle, afkir, krim; masing-masing di IDLE, AFKIR, HPP_IKUTAN), sebelum eliminasi. OVH_LISTRIK/AIR/PEML_MESIN = bagian dasar + bagian mengikuti kegiatan kedua engine. PENJUALAN = kotor termasuk bagian internal. Tanda: debit +, kredit −; laba pelepasan (rugi di Maret) di LABA_JUAL_ASET bertanda debit. | baris AKUN laba rugi |
| 7 | KONTRAK butir 9 dan pola PRD-03 | Penyajian bruto PPN dan PPh di TB. | AKUN:UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), AKUN:PPN_MASUK = PPN masukan kumulatif; AKUN:UTANG_PPH = −(saldo awal + beban kini kumulatif − PPh 29), AKUN:PPH25 = PPh 25 kumulatif. | AKUN:UTANG_PPN, PPN_MASUK, UTANG_PPH, PPH25 |
| 8 | KONTRAK butir 9 | AKUN:SALDO_LABA ambigu: baris SALDO (memuat laba berjalan) atau saldo pembuka − dividen (laba berjalan di akun laba rugi). | AKUN:SALDO_LABA **tidak ditulis** (sama dengan PRD-03). Pos L1.13.SALDO_LABA ditulis (saldo awal + laba bersih − dividen). | — |
| 9 | O.2 "TB tidak seimbang menurut fungsi" | Besar ketidakseimbangan tidak disebut. | Diuji: jumlah semua baris AKUN − saldo laba pembuka + dividen = energi + OVH_* + biaya SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK + penyusutan PABRIK (aset + hak guna), kumulatif. Lulus tepat di ketiga bulan. Eliminasi internal saling hapus di TB (penjualan internal tanpa piutang lawan pembelian bersih yang dikurangi internal). | uji silang baris AKUN |
| 10 | K-60, K-62 | Lini proses: register 2022-01, umur 120, harga 4,2 M, akumulasi pembuka 1,5 M (60 bulan × 35 jt = 2,1 M; tidak selaras). | Akumulasi pembuka dari register apa adanya; penyusutan tetap (4,2 M − 0) ÷ 120 = 35 jt/bulan karena masih dalam umur menurut tanggal. Tidak dihitung ulang dari sisa nilai buku. | PENY, pool 3, AKUM, neraca |
| 11 | K-63 | Pelepasan kendaraan Maret. | Harga dan akumulasi per akhir Februari dihapus (240 jt + 2 × 5,3125 jt); tanpa penyusutan Maret; rugi = 330 − (600 − 250,625) = −19,375 jt di lain-lain; arus kas operasi menambah kembali rugi itu. | LAIN, EBIT, AK_OPERASI, AK_INVESTASI |
| 12 | K-65 | Amortisasi saldo pembuka biaya dibayar di muka. | SISA_MASA_AWAL kosong → 15 jt ÷ masa manfaat 12 = 1,25 jt/bulan; pembayaran Januari 30 jt ÷ 12 = 2,5 jt/bulan mulai Januari. | AMORT_PREPAID, beban umum, prepaid |
| 13 | K-23b | Target krim memakai "krim terbentuk bulan berikut"; Maret pakai Maret (K-03). Nilai rata-rata krim termasuk saldo awal 18,8 jt / 800 liter. | Seperti tertulis. | PDPT_IKUTAN, HPP_IKUTAN, PERS_IKUTAN |
| 14 | K-15, K-80, K-81 | Beban olah dan jual krim. | Masuk beban penjualan, dasar PPN masukan dan utang lain-lain, tidak masuk akrual; pendapatan krim tunai dan kena PPN keluaran penuh. | BEBAN_JUAL, PPN, UTANG_LAIN |
| 15 | K-96, K-95 | Saldo PPN dan utang PPh bertanda di liabilitas MK. | Keduanya positif di ketiga bulan, jadi tafsiran ini tidak teruji arah negatifnya. | MK_LIAB |
| 16 | K-31 | Faktor serap memakai jam tersedia shift dasar. | Ya; Februari E3 = 0,878589 ÷ 0,90 = 0,976210, idle E3 3.196.567,85; E2 selalu 1. | IDLE, HPP |
| 17 | K-133 butir 2 | Pembagian biaya shift E2 ke produk. | Menurut liter masuk × jam mesin per liter masuk di stasiun pengisian minuman. | SHIFT_PRODUK, UPAH_PRODUK E2 |

## 3. Syarat bagian P
Menurut tambahan mandor, "syarat skenario" tidak berlaku untuk paket ini (masukan sudah ditetapkan). Semua pembagi "tidak dijaga" di P(b) bernilai tidak nol pada masukan ini (diperiksa lewat jalannya hitungan tanpa pembagian nol). Narasi kebijakan cocok dengan hasil hitung tangan: tahap penentu E3 perlakuan panas (0,9056 / 0,8786 / 1,0463), shift E3 hanya Maret, idle E3 hanya Februari; stasiun penentu E2 pengisian (0,8613 / 1,0142 / 1,0142), shift E2 Februari dan Maret, faktor serap E2 = 1.

## 4. Pemeriksaan sendiri
tb_awal berjumlah nol dan selaras dengan saldo_awal per akun; neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung; mutasi bahan, krim, dan liter barang jadi menutup; alokasi overhead habis (overhead produk + idle = pool + bagian mengikuti kegiatan) di kedua engine; upah langsung E3 dan E2 utuh terhadap SDM LANGSUNG × porsi. Semua selisih nol (pecahan tepat). Semua id isian ada di DAFTAR-INPUT, id saldo_awal ada di POS-SALDO, pos kunci.csv ada di POS-LAPORAN atau AKUN-TB, id kunci_rinci.csv sama dengan POS-RINCI dan urutan dimensi indeksnya sesuai.

## 5. Yang tidak teruji atau belum selesai
- Cabang yang input-nya kosong: semua SKEN_*, valas, pool tanpa basis, pembayaran bonus (Desember), pengukuran kembali imbalan kerja, provisi, uang muka, setoran modal, pencairan pinjaman, PPh 29, rugi fiskal, pajak tangguhan, saldo PPN/PPh negatif, revolver menyentuh plafon.
- Blok tidak hidup (K-17, K-117) ditulis nol di baris AKUN terkait tanpa dihitung.
- Tidak ada pos yang dilewati; semua pos POS-LAPORAN dan POS-RINCI terhitung. AKUN:SALDO_LABA sengaja tidak ditulis (butir 8).
