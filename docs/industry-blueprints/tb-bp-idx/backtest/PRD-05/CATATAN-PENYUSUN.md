# CATATAN PENYUSUN KUNCI PRD-05

Ditulis paling akhir, sesudah `kunci.csv` (288 baris data), `kunci_rinci.csv` (345 baris data, 39 id), dan `KUNCI.md` jadi.
Skrip: `/home/claude/skenario_prd05/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalan dengan `python3 -I`).
Masukan `masukan/*.csv` dibaca apa adanya dan tidak diubah (TAMBAHAN-KUNCI-G butir 1). Butir "hasilkan masukan" dan "syarat skenario" kartu tidak berlaku.

## 1. Kalimat kebijakan yang ambigu atau kurang, tafsiran yang dipakai, pos yang terpengaruh

| No | Kalimat / sumber | Tafsiran dipakai | Pos terpengaruh |
|---|---|---|---|
| 1 | KONTRAK: indeks `x=..|y=..` "urutan huruf seperti kolom dimensi" | Urutan menurut kolom `dimensi` (mis. `p=..|c=..`, `p=..|s=..`, `p=..|m=..`), bukan urutan abjad. | Semua pembacaan isian berdimensi dua; `kunci_rinci.csv` (`INPUT_STASIUN`, `PDPT_NETO`) |
| 2 | `L2.E3.JAM_MESIN_UNIT` diisi `0.166666666667` dan `0.333333333333`; `L3.PRD05.KARUNG_TON` akuakultur `33.333333333333` | Dipakai persis sebagai desimal tertulis (bukan 1/6, 1/3, 100/3). Bedanya < 1e-9 rupiah per pos. | Jam mesin, utilisasi, faktor serap, alokasi; pemakaian karung |
| 3 | DAFTAR-INPUT memberi label `L3.PRD05.HARGA_JAGUNG` "per kg", K-01/K-25 menyebut per ton | Per ton (5,2 jt per ton wajar; satuan bahan formula ton). | Harga jagung, pembelian, persediaan bahan, HPP |
| 4 | K-25: susut kadar air "membagi" harga dasar | Harga per ton bersih = (harga basah − refaksi Rp + BBM pengering × harga BBM) ÷ (1 − kadar air); tonase pakai/beli/stok adalah ton bersih. `L3.PRD05.HARGA_JAGUNG_ALL_IN` = harga dasar sebelum dibagi. `L2.E3.HARGA_BAHAN` = harga per ton bersih. | Bahan, rinci `HARGA_BAHAN`, `HARGA_JAGUNG_ALL_IN` |
| 5 | K-24: fines kembali "menggantikan bahan baru hanya di jalur ini" | Faktor (1 − fines) hanya pada tiga bahan formula; karung tidak. Tonase masuk tahap (K-21) tidak dikurangi fines. | Pemakaian dan pembelian bahan |
| 6 | K-22a: jam tersedia "termasuk shift tambahan" hanya cek | `L2.E3.JAM_TERSEDIA` = jam tersedia shift dasar. Tidak ada shift dibuka, jadi kedua tafsiran sama. | `JAM_TERSEDIA` |
| 7 | `L2.E3.UPAH_VARIABEL` (label "Upah harian dan borongan") | Upah harian + borongan + biaya shift tambahan kelompok LANGSUNG (K-52†). Biaya shift nol, jadi sama dengan tanpa shift. | `UPAH_VARIABEL` |
| 8 | `L2.E3.HPP_UNIT` | Biaya rata-rata per ton barang jadi K-35 (dipakai untuk beban pokok dan afkir). | `HPP_UNIT` |
| 9 | K-23b: target stok produk ikutan memakai "ton terbentuk bulan berikut" | Jumlah debu terbentuk semua produk bulan berikut × hari stok ÷ hari kalender bulan itu; Maret memakai Maret (K-03). | Produk ikutan, kredit, HPP ikutan, pendapatan |
| 10 | K-62: aset lama disusutkan "dari tanggal register"; akumulasi awal hammer mill (2.000 jt) lebih kecil dari 66 bulan × 33,33 jt | Penyusutan garis lurus (harga − sisa) ÷ umur, berjalan selama `mi(TGL) ≤ bulan < mi(TGL)+umur`, tidak dikoreksi terhadap akumulasi awal. | Penyusutan pabrik, pool 3, persediaan, HPP |
| 11 | K-63: pelepasan truk Maret | Harga 900 jt dan akumulasi per akhir Februari (350 + 2 × 8,125 = 366,25 jt) dihapus; tanpa penyusutan Maret; laba = 540 − 533,75 = 6,25 jt di lain-lain. | Lain-lain, beban penjualan, arus investasi |
| 12 | K-64†: nilai kini dihitung ulang tiap bulan | Anuitas di muka atas pembayaran bulan itu (40 jt, 24 bulan, 1%/bulan) = 858.232.845,21; tambah hanya di bulan mulai; penyusutan hak guna = nilai kini bulan itu ÷ 24. Pembayaran sama tiap bulan, jadi konstan. | Hak guna, liabilitas sewa, bunga sewa, pool 3 |
| 13 | K-65†: cicilan saldo pembuka | 18 jt ÷ 12 = 1,5 jt per bulan (sisa masa awal kosong), dibatasi sisa saldo pembuka. Pembayaran Jan 36 jt ÷ 12 = 3 jt per bulan mulai Januari. | Beban umum, biaya dibayar di muka |
| 14 | K-90: komisi dan piutang memakai "pendapatan neto kanal" | Tanpa penjualan produk ikutan (ikutan tunai, tanpa piutang, tanpa komisi). | Komisi, piutang, cadangan |
| 15 | K-40†: pengiriman | Volume dikirim per kanal (semua produk, sebelum retur) × ongkos per ton kanal. | Beban penjualan, PPN masukan, utang lain |
| 16 | K-82†/K-84†/K-96†: saldo PPN dan PPh bertanda | Saldo PPN Februari negatif (lebih bayar −61,93 jt) tetap di liabilitas MK sebagai angka negatif; setoran Maret = max(0; saldo Februari) = 0. | MK_LIAB, TOTAL_LIAB, AK_OPERASI, SETOR_PPN |
| 17 | KONTRAK butir 9: TB bruto untuk akun lawan | `AKUN:UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif); `AKUN:PPN_MASUK` = PPN masukan kumulatif. `AKUN:UTANG_PPH` = −(saldo awal + beban pajak kini kumulatif); `AKUN:PPH25` = PPh 25 kumulatif. Sama dengan pola kunci PRD-01. | Baris AKUN tersebut |
| 18 | Akun TB laba rugi di luar pola PRD-01 | Ditambah karena pemetaannya jelas dari nama akun: `PAJAK_KINI`, `PAJAK_TANGGUHAN`, `PDPT_BUNGA`, `LAIN_LAIN`, `LABA_JUAL_ASET`, `BUNGA_BANK`, `BUNGA_SEWA`, `KOMISI`, `KIRIM`, `PROMOSI`, `IMBALAN`, `AMORT_PREPAID`, `CKPN_BEBAN`, `GA_SEWA_KANTOR`, `GA_PROFESIONAL`, `GA_ATK`; dan akun neraca `PROVISI`, `AKUM_OCI`, `ASET_PAJAK_TANGGUHAN` (nol). Bila salah satu berselisih, periksa pemetaan akun dulu sebelum menyalahkan model. Akun yang sebagian biayanya dikapitalisasi ke persediaan (`ENERGI`, `OVH_*`, `GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*`, `PENY`, `PENY_ROU`) TIDAK diberi kunci karena kebijakan tidak menyebut akun mana yang menampung arus sebelum kapitalisasi. | Baris `AKUN:` tambahan |
| 19 | K-31: utilisasi penentu | Maksimum atas keempat tahap (pelet dan pendinginan tiap bulan). Januari 0,8347 < 0,85 → faktor serap 0,98200 dan beban kapasitas menganggur 3.151.289,72; Februari dan Maret faktor serap 1. | IDLE, HPP, overhead per produk |
| 20 | K-29: pool 4–6 | Hanya bagian dasar yang dipecah variabel/tetap dan diserap; bagian bertarif (listrik 25.000, air 3.000, pemeliharaan 15.000 per jam mesin × indeks inflasi) langsung ke produk menurut jam mesin. Keduanya masuk dasar PPN masukan, utang lain, dan akrual. | Overhead, PPN, utang lain, akrual |
| 21 | Pasangan `pakan ruminansia × peternak mitra` | Volume dan harga kosong → `PDPT_NETO` ditulis 0 di `kunci_rinci.csv`. | `PDPT_NETO` |
| 22 | Input yang tidak memengaruhi laporan (K-20, K-06) | `L2.E3.KAP_JAM`, `L3.PRD05.LAJU_PELET`, `L2.E3.ORANG_PER_LINI`, `L2.E3.HC_HARIAN`, `L1.1.STATUS` dibaca tetapi tidak dipakai hitungan. | tidak ada |

## 2. Syarat P yang tidak terpenuhi
Tidak berlaku: bagian P PRD-05 tidak memuat syarat skenario (TAMBAHAN-KUNCI-G). Pembagi tanpa penjaga di P(b) (kapasitas normal 0,85; jumlah jam orang; hari kalender) positif pada masukan ini; pembagi rata-rata bahan, produk ikutan, dan barang jadi tidak nol.

## 3. Pemeriksaan sendiri (semua lulus, selisih tepat nol dalam pecahan)
- `tb_awal.csv` berjumlah 0 dan selaras per akun dengan `saldo_awal.csv`; neraca pembuka seimbang.
- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung; saldo laba menutup.
- Mutasi bahan (Rp), WIP, barang jadi (ton dan Rp), produk ikutan (Rp) menutup; kredit ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; biaya SDM LANGSUNG habis ke produk; susut tak terpakai tiap tahap ≥ 0.
- Id `isian.csv` ada di DAFTAR-INPUT dengan dimensi cocok; id `saldo_awal.csv` ada di POS-SALDO; pos `kunci.csv` = semua POS-LAPORAN + `AKUN:` yang ada di AKUN-TB; id `kunci_rinci.csv` = POS-RINCI (39 id) dengan dimensi cocok; semua anggota indeks ada di `anggota.csv`.

## 4. Pos yang dilewati dan yang belum selesai
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Tidak teruji oleh masukan ini (nol atau netral): skenario L1.17, valas, shift tambahan yang benar-benar dibuka (K-22a), revolver ditarik (hanya pelunasan Januari), provisi, pengukuran kembali imbalan kerja / OCI, pajak tangguhan, uang muka, PPh 29, rugi fiskal, listing, alokasi biaya bersama, blok engine K-17.

## Revisi 11

Jenis paket `tb`: angka laporan dan pos rinci tidak berubah. Dikerjakan penyusun lanjutan dari skrip pendahulu (`skenario_prd05/kunci/`); salinan lama ada di `lama10/` di folder itu.

1. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (bagian O, K-34). Dihitung dari komponen yang sudah ada di `hitung.py`: upah langsung (K-33) + energi proses (K-28) + overhead per produk, yaitu alokasi pool dan bagian mengikuti kegiatan (K-32, K-29a), semua produk, kumulatif sejak Januari, tanda negatif.

| Bulan | Saldo kumulatif di `kunci.csv` |
|---|---|
| 2027-01 | -448.216.117 |
| 2027-02 | -935.795.766 |
| 2027-03 | -1.445.366.399 |

2. **`K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`** nol di ketiga bulan (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
3. **Kontrol, semua tepat nol dalam pecahan penuh, tiap bulan:** biaya konversi per produk = SDM LANGSUNG + sepuluh pool (dasar dan mengikuti kegiatan) + energi proses − kapasitas menganggur; jumlah akun neraca termasuk SALDO_LABA = 0; jumlah akun laba rugi = − laba bersih kumulatif + saldo IDLE. Saldo IDLE: 3.151.290 / 3.151.290 / 3.151.290. Akun laba rugi yang TIDAK ditulis di `kunci.csv` (tetap seperti kunci lama, tetapi dihitung untuk kontrol di `hitung.py`): ENERGI, OVH_*, GAJI_POKOK, UPAH_HARIAN, THR, BONUS, BPJS_*, PENY, PENY_ROU, JUAL_KHUSUS, dan akun yang nol. Alasan butir 18 di atas (kebijakan tidak menyebut akun penampung kapitalisasi) kini terjawab oleh BIAYA_DISERAP, tetapi akun lama itu tidak diminta ditambah, jadi dibiarkan.
4. **Bukti baris lama tidak berubah:** 288 baris lama `kunci.csv` sama persis dengan salinan lama; yang bertambah hanya 3 baris BIAYA_DISERAP. `kunci_rinci.csv` hasil jalan ulang sama byte demi byte dengan yang lama. `KUNCI.md` hanya bertambah (bagian akun BIAYA_DISERAP), tidak ada baris yang berganti.
5. **Tafsiran.** `SALDO_LABA` tidak ditulis sebagai baris kunci, seperti kunci lama; saldonya (sesudah laba berjalan dan dividen) dihitung di skrip untuk kontrol neraca. Tidak ada tafsiran baru yang berisiko.
