# CATATAN PENYUSUN KUNCI PRD-25

Ditulis terakhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd25/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`). `masukan/` dibaca apa adanya dan tidak diubah (TAMBAHAN-KUNCI-G butir 1).

## 1. Sumber yang dibaca
`backtest/KONTRAK.md`; `backtest/PRD-25/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`; pola `skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py`, `backtest/PRD-03/kunci.csv`, `skenario_ops31/tulis.py` (bagian kunci dan rinci). Tidak ada registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, skrip mesin, keluaran mesin, berkas `/tmp`, atau `.xlsx` yang dibuka.

Pengakuan: (a) perintah `wc -l backtest/PRD-25/*.csv` memperluas glob di folder akar PRD-25; yang terbaca hanya lima CSV yang diizinkan (tidak ada registry di sana). (b) `ls backtest/PRD-03/` menampilkan nama isi folder PRD-03 (termasuk nama folder `paket`, `keluaran*`, dan berkas `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `banding.csv`); hanya nama, isinya tidak dibuka. (c) `mkdir -p skenario_prd25/kunci` membuat folder; isi lain `skenario_prd25/` tidak dilihat.

## 2. Tafsiran atas kalimat yang ambigu atau kurang

| No | Kalimat / butir | Tafsiran yang dipakai | Pos terpengaruh |
|---|---|---|---|
| 1 | K-22a "jam mesin satu shift = hari kerja × jam per shift × lini × (1 − persen henti)" | Persen henti sama dengan K-20, termasuk bagian setup yang dihitung terhadap jam kerja kotor shift dasar (setup tidak diulang per shift tambahan). Februari kurang 15,08 jam ÷ 139,92 → 1 shift (tidak peka). **Maret utilisasi filling 0,99731**: bila mesin menghitung jam tersedia sedikit lebih kecil (mis. setup per shift atau per lini) shift Maret bisa terbuka dan biaya shift Rp63,9 jt berpindah. | SHIFT_AKTIF, BIAYA_SHIFT, SHIFT_PRODUK, UPAH_HARIAN, upah langsung, biaya produksi, HPP, laba Maret |
| 2 | K-20 "jam per setup × jumlah setup per bulan" | Jumlah setup per bulan per stasiun (bukan per lini atau per shift); uji dan rilis tanpa setup. | JAM_TERSEDIA, utilisasi, faktor serap Jan, beban menganggur Jan |
| 3 | K-29a "jumlah jam mesin semua produk" | Jumlah jam mesin semua produk di semua stasiun (= Σ JAM_MESIN_P). | POOL_LISTRIK_GERAK, OVH_PRODUK, OVH_LISTRIK/AIR/PEML_MESIN |
| 4 | K-31 beban menganggur | Hanya bagian tetap pool 1–10 (pool 4–6 bagian dasar) × (1 − faktor serap). Faktor serap Jan 0,95186; Feb dan Mar 1 (idle nol). | IDLE, HPP laporan |
| 5 | K-33 butir 2 | Biaya shift filling dibagi menurut jam mesin produk di filling saja; sabun batangan nol. | SHIFT_PRODUK, UPAH_PRODUK |
| 6 | K-15 reject total | Input produksi − produksi bagus (semua stasiun yang dilewati); dijual hanya deterjen dan sabun. | PDPT_GRADE2, pendapatan, PPN keluaran |
| 7 | K-24 karton dan bulk | Resep dihitung tanpa selisih pakai dan rework (pos rinci BULK_PER_PCS, KARTON_PCS); bulk sabun nol karena rendemen kosong. | BULK_PER_PCS, KARTON_PCS, PAKAI |
| 8 | K-26 HARGA_LANDED (label Rp/kg) | Ditulis Rp per satuan bahan (kg atau unit) untuk keenam bahan, sebelum skenario bahan. Label: (150 + 2) ÷ 1 = 152. | HARGA_LANDED |
| 9 | K-03 target stok bahan Maret | Pemakaian bahan Maret sendiri sebagai "bulan berikut". | BELI_RP Maret, saldo bahan, utang bahan |
| 10 | K-55 batas BPJS JHT/JKK/JKM kosong | Tanpa batas. JP dibatasi Rp10 jt (berlaku untuk STAF_PABRIK dan UMUM), Kesehatan Rp12 jt (tidak mengikat). | BPJS_*, biaya SDM, utang BPJS |
| 11 | K-65 saldo pembuka prepaid | Rp12 jt ÷ masa manfaat 12 = Rp1 jt/bulan (sisa masa kosong) ditambah Rp36 jt ÷ 12. | AMORT_PREPAID, beban umum |
| 12 | K-64 sewa | Anuitas di muka, tarif 1%/bulan; penyusutan hak guna masuk pool 3 (PABRIK) dan **juga** dijumlah ke penyusutan total (K-101). Akun PENY hanya aset tetap; PENY_ROU terpisah. | POOL_NILAI penyusutan pabrik, PENY_TOTAL, EBITDA, AKUN:PENY, AKUN:PENY_ROU |
| 13 | K-81/K-66 "overhead pabrik tunai (K-38 …) + energi proses" | Energi dihitung sekali (K-38 menyebut energi di dalam overhead tunai, K-81 menyebutnya terpisah; dijumlah satu kali). | DASAR_BELI_LAIN, PPN masukan, utang lain, akrual |
| 14 | KONTRAK butir 9 (TB bruto) | AKUN:UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), AKUN:PPN_MASUK = PPN masukan kumulatif; AKUN:UTANG_PPH = −(saldo awal + beban kumulatif), AKUN:PPH25 = angsuran kumulatif (pola PRD-03). | baris AKUN pajak |
| 15 | O.2 akun laba rugi | Kumulatif sejak Januari; HPP tanpa afkir dan menganggur; OVH_LISTRIK/AIR/PEML_MESIN = dasar + gerak; GAJI_POKOK semua kelompok; UPAH_HARIAN termasuk biaya shift. Akun blok netral dan akun bernilai nol (VARIANS, JUAL_KHUSUS, BEBAN_NRV, K18_/K20_/K3_, dsb.) ditulis 0. | baris AKUN |
| 16 | AKUN:SALDO_LABA | Tidak ditulis: di neraca saldo dengan akun laba rugi kumulatif, isi akun saldo laba (awal − dividen, atau termasuk laba berjalan) tidak ditetapkan KEBIJAKAN. Pos laporan L1.13.SALDO_LABA ditulis (awal + laba − dividen). | — |
| 17 | POS-RINCI berdimensi | Semua kombinasi anggota ditulis, termasuk nol (pendapatan produk × kanal yang tidak dijual, shift di stasiun tanpa cadangan, unit di stasiun yang tidak dilewati). UTIL_PENENTU ditulis sebagai pecahan (O.3), bukan persen. | kunci_rinci.csv |
| 18 | K-23 unit dihapus | Dari stok awal bulan (boleh pecahan; Feb/Mar memakai stok akhir pecahan bulan lalu). | UNIT_HAPUS, AFKIR, VOL_PROD |

## 3. Syarat P
Menurut TAMBAHAN-KUNCI-G (penyusun kunci, butir 1) bagian P tidak memuat syarat skenario dan butir "hasilkan masukan" tidak berlaku. Pembagi wajib tidak nol (utilisasi normal, jam orang semua produk, hasil kali 1 − reject) memang tidak nol pada masukan ini.

## 4. Pos yang dilewati
Tidak ada. Semua 41 pos POS-LAPORAN × 3 bulan dan 40 pos POS-RINCI per anggota × 3 bulan dihitung.

## 5. Cabang yang tidak teruji oleh masukan ini
Rekening koran (kas sebelum rekening koran selalu di atas Rp600 jt: tidak ada penarikan atau pelunasan), provisi, PPh 29, pengukuran kembali imbalan, pajak tangguhan, uang muka, skenario (SKEN_*), harga USD dan valas, basis pakai PROSES, tarif borongan khusus produk, pool tanpa basis, rugi fiskal, bonus dibayar (bulan 12), kenaikan stok yang membuat pembelian atau produksi nol. Faktor serap < 1 hanya teruji di Januari.

## 6. Pemeriksaan sendiri
107 identitas (pecahan penuh) nol: neraca pembuka dan tiap bulan seimbang; tb_awal berjumlah nol dan selaras dengan saldo_awal; kas tidak langsung = kas metode langsung; kas akhir = kas awal + arus bersih; pool dasar = alokasi + menganggur; bagian gerak habis; upah langsung habis terbagi; mutasi bahan dan barang jadi menutup (saldo = unit × rata-rata); mutasi PPN, PPh, saldo laba, sewa, prepaid menutup; akun neraca TB + laba kumulatif − saldo laba awal + dividen = 0. Semua id isian ada di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci di POS-LAPORAN atau AKUN-TB, id rinci sama dengan POS-RINCI.

## 7. Belum selesai
Tidak ada yang tertunda dari sisi penyusun kunci. Perbandingan dengan mesin bukan tugas penyusun kunci dan tidak dijalankan.

## Revisi 11
Skrip: `tb11.py` (baru), `tulis.py` dan `kunci_md.py` (ditambah). `hitung.py` tidak diubah; salinan kunci dan skrip lama ada di `/home/claude/skenario_prd25/kunci/lama10/`. Tidak ada K-nn yang berubah di hitungan.

- **Akun ditambah: `AKUN:BIAYA_DISERAP`** = minus kumulatif (upah langsung per produk K-33 + energi proses K-28 + overhead per produk K-32/K-29a), menurut produksi, tanpa bahan dan tanpa kapasitas menganggur. Saldo: Januari -826.001.411; Februari -1.766.180.610; Maret -2.637.059.855.
- **KAPITALISASI_BIAYA** nol (K-17) dan tidak ditulis sebagai baris nol, sesuai arahan revisi 11 untuk paket `tb`.
- **Kontrol TB** (pecahan penuh, tiap bulan, semuanya tepat nol): jumlah akun neraca (dengan saldo laba akhir); jumlah akun laba rugi = minus laba bersih kumulatif + IDLE (-308.851.839; -752.466.109; -1.212.492.969); BIAYA_DISERAP lawan akun menurut sifat dikurangi IDLE; beban pokok lawan bahan, biaya diserap, dan kenaikan barang dalam proses dan barang jadi.
- **Bukti tidak ada yang ikut berubah**: dibandingkan baris demi baris dengan kunci lama, 474 baris lama `kunci.csv` (123 baris pos laporan) sama semua dan hanya 3 baris BIAYA_DISERAP yang bertambah; `kunci_rinci.csv` (723 baris) sama persis.
- **AKUN:SALDO_LABA** tetap tidak ditulis, seperti di kunci lama. Bagian O kini menyebut isinya (sudah memuat laba tahun berjalan), dan kontrol neraca memakai isi itu; daftar perubahan revisi 11 hanya meminta baris akun pengurang beban.
- Tafsiran baru yang berisiko: tidak ada. Berkas terlarang: tidak ada yang dibuka; daftar isi folder paket sempat menampilkan nama berkas dan folder terlarang, isinya tidak dibaca. `masukan/` tidak berubah.
