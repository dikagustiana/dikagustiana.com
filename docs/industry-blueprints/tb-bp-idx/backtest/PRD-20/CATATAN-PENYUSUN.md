# CATATAN PENYUSUN KUNCI PRD-20

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd20/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Python `-I`, Fraction penuh). Masukan `masukan/*.csv` dibaca apa adanya dan tidak diubah (TAMBAHAN-KUNCI-G butir 1); butir kartu "hasilkan masukan" dan "syarat skenario" tidak berlaku.

## Sumber yang dibaca
`KONTRAK.md`; `PRD-20/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`; pola PRD-03: `skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py` (80 baris pertama), `PRD-03/kunci.csv` (baris AKUN). Tidak ada berkas terlarang yang terbuka (registry, `paket/`, `tertutup/`, `mesin/`, `alat/`, `kerja/`, `CATATAN-PAKET.md`, isi lama `skenario_prd20/`, `.xlsx`, `/tmp`).

## Tafsiran yang dipakai (kalimat kurang tegas)
1. **Akun TB laba rugi (O.2).** Ditulis kumulatif Jan–bulan itu, debit positif: PENJUALAN (kotor termasuk transfer, kredit), POTONGAN/KLAIM/RETUR (debit), PDPT_SAMPINGAN, JUAL_KHUSUS, HPP (papan E3 termasuk transfer + mebel E2, tanpa sebetan dan idle), HPP_IKUTAN, IDLE, ENERGI, OVH_* (pool dasar + bagian mengikuti kegiatan kedua engine), GAJI_POKOK (gaji + lembur semua kelompok), UPAH_HARIAN, THR, BONUS, BPJS_* per program, IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID, tiga GA, PENY (register semua tujuan), PENY_ROU, BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA (kredit), LABA_JUAL_ASET (rugi Maret ditulis debit +4.375.000), LAIN_LAIN (kredit), PAJAK_KINI; AFKIR, VARIANS, PAJAK_TANGGUHAN nol. Pos terpengaruh: baris `AKUN:` saja.
2. **Akun TB neraca.** Pola PRD-03: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(awal + beban kini kumulatif), PPH25 = PPh 25 kumulatif. ROU ditulis neto (tidak ada akun akumulasi hak guna). PERS_BAHAN memuat papan E2; PERS_IKUTAN = persediaan sebetan. AKUN:SALDO_LABA **tidak** ditulis (konvensi TB untuk saldo laba berjalan tidak tegas; PRD-03 juga tidak menulisnya); PROVISI, UM_*, dan akun blok K18/K20/K3 tidak ditulis (nol).
3. **Saldo PPN dan utang PPh bertanda** masuk liabilitas modal kerja apa adanya (K-82, K-84, K-96), berbeda dengan skrip PRD-03 yang memindah saldo negatif ke aset. Februari saldo PPN −142,78 juta mengurangi MK_LIAB.
4. **Bahan penolong E3**: susut terima dan potongan kosong, jadi harga = landed = 42.000 (K-25). HARGA_LANDED_E3 kayu bulat ditulis sebelum dibagi 0,98.
5. **Sebetan** (K-23b): target bulan Maret memakai sebetan terbentuk Maret (K-03). Nilai rata-rata = 136.000 tiap bulan karena saldo awal 12.240.000 ÷ 90 = 136.000 juga.
6. **Pembelian papan E2 = volume transfer**: target stok papan = pemakaian papan bulan berikut × 12 ÷ hari kalender; pemakaian papan memakai input komponen × kayu kotor × (1 − daur) × 1,02 (K-124). Hasilnya cocok dengan contoh K-23 (244,12 dan 342,42 m³).
7. **Upah langsung papan** = seluruh biaya SDM LANGSUNG (termasuk upah harian E2 dan shift E2) × 0,35, tanpa faktor serap (K-33 butir 2, dibaca harfiah).
8. **Shift E2**: shift dibuka = min(cadangan 1; ceil(kekurangan ÷ jam per shift)) di komponen Februari dan Maret, biaya 40 juta × 1,05; dibagi ke produk menurut jam mesin komponen (K-133 butir 2); masuk dasar utang gaji, tidak masuk BPJS (K-56).
9. **Rute dan reject**: kemas tanpa reject; unit masuk kemas = volume produksi. Unit reject KW = input komponen − produksi.
10. **Aset tetap**: CNC 650 juta (Jan) di AdP, pindah 1.050 juta di Februari, susut (1.050 − 100) ÷ 120 mulai Februari. Truk: Maret tidak disusutkan; harga dan akumulasi akhir Februari (375,625 juta) dihapus; rugi 4,375 juta. Akumulasi awal lini gergaji dipakai dari register apa adanya.
11. **Sewa**: nilai kini anuitas di muka 24 × 40 juta pada 1%/bulan = 858.232.845,21; bunga mulai Maret; penyusutan hak guna ÷ 24 mulai Februari, tujuan PABRIK → pool 3 kedua engine.
12. **Biaya dibayar di muka**: 24 juta ÷ 12 + 48 juta ÷ 12 = 6 juta/bulan.
13. **Rinci**: `UTIL_PENENTU` ditulis sebagai pecahan; `KREDIT_IKUTAN` ditulis positif; `BIAYA_SHIFT` ditulis untuk keempat stasiun (nol selain komponen); `L2.E3.PDPT_NETO` dan `L2.E3.HPP` memuat kanal transfer; urutan indeks mengikuti kolom `dimensi` (p lalu c; p lalu s).
14. Skenario (SKEN_*) kosong: faktor (1 + skenario) = 1 tidak dimasukkan ke skrip; tautan netralisasi K-142 tidak diuji.

## Pos yang dilewati
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Yang tidak ditulis hanya akun TB yang disebut di butir 2.

## Pemeriksaan sendiri (semua lulus, selisih 0 dalam pecahan)
Neraca pembuka seimbang; tb_awal berjumlah nol dan selaras dengan saldo_awal (persediaan bahan, sebetan, pinjaman, kas, saldo laba); aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih dan sama dengan kas metode langsung; overhead + idle = jumlah pool + bagian kegiatan (kedua engine); upah langsung papan + mebel = biaya SDM LANGSUNG; cek kuantitas dan nilai transfer nol; mutasi barang jadi E3 menutup; semua id isian ada di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci di POS-LAPORAN atau AKUN-TB, id rinci = POS-RINCI.

## Yang tidak teruji / belum selesai
Cabang skenario (SKEN_*), shift E3 dibuka, pool tanpa basis, faktor serap E2 < 1, revaluasi valas, pinjaman cair, setoran modal, provisi, dan PPh 29 tidak terbuka di masukan ini. Rekonsiliasi akun TB laba rugi ke laba sebelum pajak tidak dibuat (TB tidak seimbang menurut fungsi, O.2).

## Revisi 11
- Kebijakan yang dibaca ulang: K-34, K-134, K-17 dan O.2. Hitungan laporan tidak berubah; `hitung.py` tidak disentuh. `tulis.py` menambah akun dan kontrol, `kunci_md.py` menambah satu bagian di akhir `KUNCI.md`. Salinan skrip dan kunci lama: `/home/claude/skenario_prd20/kunci/lama10/`.
- Akun yang ditambah: `BIAYA_DISERAP` = −(K-33 butir 2 + K-133 + K-28 + K-128 + K-32 + K-132, kedua engine), kumulatif sejak Januari, saldo kredit.

| | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Diserap bulan itu (Rp) | 1.835.115.252 | 2.003.172.047 | 2.051.226.348 |
| `AKUN:BIAYA_DISERAP` (Rp) | -1.835.115.252 | -3.838.287.299 | -5.889.513.647 |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -586.404.478 | -1.206.877.081 | -2.068.180.341 |
| −laba bersih kumulatif + IDLE | -586.404.478 | -1.206.877.081 | -2.068.180.341 |

- Kontrol TB lulus tepat (pecahan) di ketiga bulan: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`; besar `BIAYA_DISERAP` = SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK + penyusutan PABRIK + tujuh akun OVH_ + ENERGI − IDLE; dan hubungan ke beban pokok lewat kenaikan persediaan.
- Bukti pos lain tidak berubah: semua 345 baris `kunci.csv` lama tetap ada dengan nilai dan urutan sama, hanya bertambah 3 baris `AKUN:BIAYA_DISERAP`; `kunci_rinci.csv` sama byte demi byte. Jumlah baris rinci UPAH_PRODUK + ENERGI + OVH_PRODUK yang tertulis cocok dengan akun ini (beda di bawah Rp1).
- Tidak ditulis: `KAPITALISASI_BIAYA`, `K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN` (nol; tidak ditambah baris nol). `SALDO_LABA` tetap tidak ditulis seperti kunci lama; dipakai hanya di kontrol.
- Kalimat lama di catatan ini bahwa rekonsiliasi akun laba rugi ke laba tidak dibuat karena TB tidak seimbang tidak berlaku lagi: rekonsiliasinya kini dibuat dan menutup.
- Kredit sebetan tidak dikurangkan dari `BIAYA_DISERAP`, dan papan dari E3 di E2 adalah bahan, jadi tidak termasuk (O.2).
- Tafsiran baru yang berisiko: tidak ada; isi dan tanda akun ditulis tegas di kebijakan.
- Masukan tidak berubah. Tidak ada berkas terlarang yang dibuka; `ls` folder hanya memperlihatkan nama berkasnya.
