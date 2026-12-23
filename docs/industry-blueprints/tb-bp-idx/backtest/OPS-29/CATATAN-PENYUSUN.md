# CATATAN PENYUSUN KUNCI OPS-29

Ditulis paling akhir, sesudah `kunci.csv` (456 baris data), `kunci_rinci.csv` (615 baris data) dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_ops29/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (pecahan penuh; masukan dibaca langsung dari `masukan/`, tidak diubah).

## Sumber yang dibaca
KEBIJAKAN.md, DAFTAR-INPUT.csv (hanya id dan kolom dimensi untuk pemeriksaan), POS-LAPORAN.csv, POS-RINCI.csv, POS-SALDO.csv, AKUN-TB.csv, masukan/*.csv OPS-29; KONTRAK.md; contoh OPS-31 (KEBIJAKAN, skrip skenario_ops31 hitung/tulis/kunci_md). Tidak ada berkas terlarang yang dibuka (tidak ada registry, paket/, tertutup/, alat/, mesin/, model/, kerja/, mandor/, keluaran*, CATATAN-PAKET.md, tulis_masukan.py; folder OPS-29 tidak di-`ls`, hanya berkas bernama yang diuji keberadaannya).

## Tafsiran (kalimat ambigu atau kurang) dan pos terpengaruh
1. **K-64 sewa di bulan mulai.** Liabilitas akhir Feb = 0 + PV − pembayaran Feb (bunga Feb nol), PV = anuitas di muka 24 × 15 jt pada 1%/bln = 321.837.317. Bunga Maret = saldo akhir Feb × 1%. Penyusutan ROU = PV ÷ 24 masuk pool penyusutan (PABRIK). Pos: L1.15.KEUANGAN, HPP (lewat pool 3), AK_PENDANAAN_DASAR, TOTAL_LIAB, AKUN:LIAB_SEWA/ROU/PENY_ROU/BUNGA_SEWA.
2. **K-82/K-84/K-85 saldo bertanda.** Saldo PPN dan utang PPh seluruhnya di liabilitas modal kerja (bertanda); pajak tangguhan bertanda di jumlah aset. Di masukan ini semuanya positif, jadi tafsiran pemisahan tidak berpengaruh angka.
3. **AKUN:UTANG_PPN / UTANG_PPH** mengikuti O.2 harfiah: −(saldo bertanda + saldo akun PPN_MASUK / PPH25 kumulatif).
4. **AKUN:SALDO_LABA tidak ditulis** (seperti kunci OPS-31): O.2 tidak merumuskan isi akun ini di tengah tahun. Uji silang memakai saldo laba pembuka − dividen dan neraca saldo berjumlah nol tiap bulan (IDLE dikeluarkan sebagai reklasifikasi). Akun yang O.2 sebut nol (KIRIM, KOMISI, JUAL_KHUSUS, BEBAN_GARANSI, VARIANS_GUDANG, PDPT_JASA, HPP_JASA, JASA_MANAJEMEN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, sembilan GA lain) dan akun neraca tanpa isian (PIUTANG_TALANGAN, UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN) ditulis 0. ELIMINASI dan MAP tidak ditulis.
5. **K-15b/K-22 jam awak.** Jam awak per unit menggantikan jam orang per unit `muat dan kirim` untuk semua produk; sejak revisi 10 pembaginya unit ditangani aktivitas itu (90% unit terjual), jadi jam orangnya = Σ(trip × jam per trip) penuh; tidak ada lagi tafsiran di butir ini (dulu 90%-nya, lihat bagian Revisi 10). Jam alat `muat dan kirim` tetap dari isian langsung. Pos: JAM_ORANG, UTILISASI, UPAH_VARIABEL, UPAH_PRODUK, pool berbasis jam orang.
6. **K-22 utilisasi** memakai jam tersedia dengan henti kosong = 0 (simpan, retur) dan jam orang tersedia tanpa henti. Hasil cocok dengan angka acuan KEBIJAKAN (0,858 / 0,894 / 0,670).
7. **L3.OPS29.KIRIM_PER_UNIT** = biaya pengiriman kanal ÷ unit terkirim kanal (sama dengan (biaya ÷ titik) ÷ ukuran drop), termasuk jasa angkut pihak ketiga.
8. **L3.OPS29.HPP_PER_UNIT** = Σ beban pokok barang (bersih retur) ÷ Σ unit terjual sebelum retur, mengikuti definisi O.1, bukan labelnya.
9. **K-65 prepaid pembuka**: 6 jt ÷ 12 = 0,5 jt/bln (sisa masa kosong) + 1 jt/bln dari pembayaran Januari.
10. **K-28c klaim terhitung** memuat kompensasi penurunan harga (obat bebas Feb, stok akhir Jan × 300) menurut porsi prinsipal; piutang prinsipal = (terhitung − ditolak) × hari tagih ÷ hari kalender bulan itu.
11. **K-31 beban menganggur** hanya bagian tetap tak terserap; tidak ada pool berbasis nol. Bagian mengikuti kegiatan pool 4–6 tidak masuk menganggur.
12. **K-55 JP** kelompok UMUM: dasar 10,5 jt dibatasi 10 jt; Kesehatan tidak terbatasi (semua dasar < 12 jt).
13. **K-03 target Maret** memakai penjualan Maret sendiri dan hari kalender Maret.

## Syarat bagian P
Masukan sudah ditetapkan mandor (TAMBAHAN-KUNCI-G butir 1); syarat skenario tidak dinilai oleh penyusun kunci. Yang teramati: tidak ada pembagi dijaga bernilai nol; kebutuhan unit positif semua produk semua bulan; angka acuan di KEBIJAKAN (trip, jam awak 0,02142, utilisasi, ruang 0,49/0,47/0,40, faktor serap 0,788, menganggur 24,6 jt, revolver −64/+502/−84 jt, kas akhir = 300 jt, NRV + lalu −, saldo PPN dan PPh positif) semuanya terpenuhi oleh hitungan ini.

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN × 3 bulan dan semua 40 id POS-RINCI ditulis.

## Pemeriksaan sendiri (semua nol dalam pecahan penuh)
Neraca seimbang tiap bulan; kas langsung = kas tidak langsung; kas awal + arus kas bersih = kas akhir; mutasi unit dan Rp persediaan menutup dan saldo Rp = stok × biaya rata-rata; target stok tercapai; rabat per produk = per prinsipal; klaim terhitung = komponennya; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan habis teralokasi; SDM LANGSUNG = upah produk; tb_awal berjumlah nol dan selaras dengan saldo_awal; neraca saldo akhir dari baris AKUN berjumlah nol.

## Belum selesai / tidak teruji
- Isi akun SALDO_LABA di tb mesin (lihat butir 4).
- Pembulatan: pos subtotal dibulatkan sendiri-sendiri, jadi TOTAL_LIAB + EKUITAS bisa berbeda 1 rupiah dari TOTAL_ASET di kunci.csv.

## Revisi 10

Penyusun revisi ini agen lain dari penyusun semula; yang dibaca hanya arahan mandor, `REVISI-10-KEBIJAKAN.md`, `KEBIJAKAN.md`, `POS-RINCI.csv`, masukan, berkas kunci lama, dan skrip kunci lama. Salinan kunci dan skrip lama: `/home/claude/skenario_ops29/kunci/lama9/`; pembandingnya `banding_lama9.py`. Sebelum diubah, skrip lama dijalankan ulang dan menghasilkan md5 kunci lama yang sama.

**K-nn yang diubah di hitungan.** Hanya K-15b: jam awak per unit = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` (K-21), dihitung di bagian kapasitas sesudah K-21. K-22, K-52, K-71 tidak berubah cara hitungnya; angkanya ikut. Pemeriksaan baru: jam orang `muat dan kirim` = jam awak semua trip (tepat nol ketiga bulan). Masukan tidak berubah.

**Pos yang berubah (baru − lama, rupiah).**

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Upah harian dan borongan (bulan itu) | +1.141.236 | +1.098.223 | +889.851 |
| HPP (laba kotor, EBIT, EBITDA kebalikannya) | +1.141.236 | +1.098.223 | +889.851 |
| Beban keuangan | 0 | +11.965 | +25.692 |
| Laba sebelum pajak | −1.141.236 | −1.110.187 | −915.542 |
| PPh | −251.072 | −244.241 | −201.419 |
| Laba bersih | −890.165 | −865.946 | −714.123 |
| Utang PPh (saldo) | −251.072 | −495.313 | −696.732 |
| Utang gaji (saldo, nilai liabilitas) | +184.071 | +196.112 | +143.525 |
| Liabilitas modal kerja | −67.001 | −299.202 | −553.208 |
| Arus kas operasi (pendanaan kebalikannya) | −957.166 | −1.098.147 | −968.129 |
| Utang bank (rekening koran, saldo) | +957.166 | +2.055.313 | +3.023.442 |
| Total liabilitas (ekuitas kebalikannya) | +890.164 | +1.756.111 | +2.470.234 |

Total aset, kas akhir, penjualan, pengiriman, pembelian, persediaan, PPN, faktor serap, dan beban menganggur tidak berubah. Rinci yang berubah: jam awak per unit; jam orang `muat dan kirim`; `UPAH_VARIABEL`; `OVH_PRODUK` (hanya pembagian antarproduk, jumlahnya tetap) dan `UPAH_PRODUK` semua produk. `UTILISASI` `muat dan kirim` tidak berubah karena rasio unit terhadap kapasitas tetap yang terbesar.

**Tafsiran baru yang berisiko.** Tidak ada; contoh Januari di K-15b (0,02142) dan perkiraan revolver K-71 (64 / 502 / 84 juta) cocok.
