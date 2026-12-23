# CATATAN PENYUSUN KUNCI PRD-57

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Kunci dihitung dari `KEBIJAKAN.md` PRD-57 dan `masukan/` apa adanya (masukan tidak diubah). Skrip: `/home/claude/skenario_prd57/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (presisi penuh dengan Fraction).

Tidak ada berkas terlarang yang dibuka (registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, mesin, alat, keluaran, berkas `.xlsx`, `/tmp`). Dari `TAMBAHAN-KUNCI-G.md` hanya dibaca baris 1–21 (sebelum judul "Pelajaran gelombang 1").

## 1. Pemeriksaan silang terhadap masukan (menguatkan tafsiran bagian B dan K-39a)
- Uang muka pelanggan gas pipa yang diisi sama persis (selisih < 1e-17) dengan saldo ambil-atau-bayar model yang saya hitung sendiri dari K-19 (lifting gas pipa, harga jual gas pipa, gas susulan dan kedaluwarsa dinilai dengan harga jual gas pipa). Ini menguatkan hak kontraktor, lifting, eskalasi harga gas, dan kurs.
- Kas dibatasi yang diisi sama persis dengan 50% × saldo provisi pembongkaran akhir yang saya hitung (K-39a). Ini menguatkan estimasi nilai kini, penambahan per boe, cadangan dalam boe, akresi, dan realisasi.

## 2. Kalimat yang ambigu atau kurang, dan tafsiran yang dipakai
| No | Kalimat / butir | Tafsiran | Pos terpengaruh |
|---|---|---|---|
| 1 | K-39 langkah 5 dan K-39a: "jumlah cadangan terbukti dikembangkan awal bulan kedua produk (boe, diisi per bulan)" | `L3.PRD57.CAD_DEV_AWAL` sudah dalam boe, dijumlah langsung tanpa ÷ satuan per boe (penurunan bulanan isian ≈ produksi boe; dan cek kas dibatasi cocok) | TARIF_DEPLESI, DEPLESI_BULAN, SALDO_DEPL, PROVISI_BULAN, HPP, aset |
| 2 | K-39 langkah 5: komponen yang ditambahkan ke pembilang | Saldo dideplesi awal + pindah E&E + sumur sukses dipindah + belanja fasilitas + perawatan dikapitalisasi bulan itu; belanja fasilitas langsung ke komponen dideplesi (bukan AdP), biaya sumur pengembangan ke AdP | sama dengan no. 1 |
| 3 | K-39a faktor nilai kini 0,333333333333 | Dipakai persis sebagai desimal (estimasi NK = 139.999.999.999,86, bukan 140 M) | PROVISI_BULAN |
| 4 | K-60/K-62: nilai sisa `kendaraan dan alat berat lapangan` tidak diisi; akumulasi pembuka tidak sama dengan (bulan berjalan × penyusutan bulanan) untuk ketiga aset lama | Nilai sisa kosong = 0; penyusutan = (harga − nilai sisa) ÷ umur selama masih dalam umur dari bulan register, tanpa menyesuaikan akumulasi pembuka | pool penyusutan pabrik, beban jual/umum, aset tetap, laba lepas |
| 5 | K-63: laba pelepasan memakai akumulasi akhir Februari | Akum = 900 jt + 2 × 21.875.000; rugi = 1,1 M − (2,4 M − 943,75 jt) = −356,25 jt | lain-lain, LABA_JUAL_ASET |
| 6 | K-65: saldo pembuka prepaid | Cicilan 900 jt ÷ 12 = 75 jt/bulan (sisa masa kosong), ditambah 1,2 M ÷ 12 dari pembayaran Januari | beban umum, prepaid |
| 7 | K-13: eskalasi gas "dari Januari sampai dan termasuk bulan itu" | Januari sudah × 1,003 | harga, hak (pemulihan), royalti, DMO gas |
| 8 | K-14: persen DMO gas memakai harga acuan × indeks eskalasi | DMO gas berubah tiap bulan; berlaku sama di gas pipa dan kargo LNG | KLAIM_DMO, PDPT_NETO, NILAI_HAK |
| 9 | K-16 dan K-90 | Piutang dari pendapatan neto lifting; penyesuaian hak tidak ke piutang; posisi kontrak per jalur diselesaikan dengan saldo bulan lalu (satu jalur hanya punya salah satu sisi) | aset/liab kontrak, piutang, CKPN |
| 10 | K-22 pos rinci `L2.E3.JAM_ORANG_P` | Jam **orang** per produk (jumlah kedua tahap), bukan jam fasilitas | JAM_ORANG_P |
| 11 | K-29/K-29a: pool 4 dasar (listrik fasilitas) dan pool 6 dasar (60% perawatan) diindeks inflasi; bagian gerak = tarif × jumlah jam fasilitas semua produk dan tahap × indeks | Sesuai kalimat; hanya bagian dasar yang dipecah variabel/tetap dan terkena faktor serap | OVH_*, IDLE, biaya produksi |
| 12 | K-55: dasar upah LANGSUNG 12,6 jt melebihi batas Kes 12 jt dan batas JP 10 jt | min(dasar; batas) per program; JHT/JKK/JKM tanpa batas | biaya SDM, utang BPJS |
| 13 | K-23 / K-03: target stok minyak Maret | Lifting Maret × 12 ÷ 31 | VOL_PROD, stok, HPP minyak |
| 14 | K-39b: "biaya produksi kedua produk (K-34)" | Biaya produksi bulan itu (sebelum WIP dan persediaan), bukan HPP | TALANGAN_MITRA, piutang talangan |
| 15 | O.2 akun TB `UTANG_PPH` dan `UTANG_PPN` | Mengikuti KONTRAK butir 9 dan pola kunci PRD-01: UTANG_PPH = −(saldo awal + beban pajak kini kumulatif), PPH25 = angsuran kumulatif (debit); UTANG_PPN dan PPN_MASUK nol | AKUN:UTANG_PPH, AKUN:PPH25 |
| 16 | O.2 akun laba rugi menurut sifat | GAJI_POKOK/THR/BONUS/BPJS semua kelompok; OVH_* penuh termasuk bagian gerak; ENERGI penuh; HPP hanya beban pokok produk; K3_PDPT_PROGRES = −Σ penyesuaian hak | AKUN laba rugi |
| 17 | K-68 kenaikan kas dibatasi | Mengurangi arus kas investasi | AK_INVESTASI |
| 18 | `L3.PRD57.HARGA_REAL` untuk pasangan porsi nol | Diisi tetap (harga acuan × indeks × kurs × (1 + premi; premi kosong = 0)); `VOL_JUAL_BP` dan `PDPT_NETO` pasangan itu nol | kunci_rinci |

## 3. Syarat bagian P
Menurut tambahan mandor, bagian P tidak lagi memuat syarat skenario dan butir "syarat skenario" kartu tidak berlaku. Pernyataan keadaan masukan di KEBIJAKAN tetap saya periksa dan semuanya terpenuhi: faktor serap < 1 hanya Januari (0,688884), tahap fasilitas penentu di ketiga bulan, batas pemulihan biaya tidak mengikat, hak ÷ produksi 48,3–52,8%, utang PPh positif ketiga bulan, rekening koran ditarik Maret (16.571.319.262), semua pembagi tanpa penjaga positif.

## 4. Yang dilewati / tidak ditulis / belum selesai
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- `AKUN:SALDO_LABA` tidak ditulis: konvensi TB untuk saldo laba ketika akun laba rugi dibawa kumulatif tidak dinyatakan (apakah dikurangi dividen saja atau diperbarui). Akun neraca lain dan akun laba rugi O.2 ditulis (106 akun; banyak bernilai nol).
- Pos memo lapis khusus yang tidak ada di POS-RINCI (cadangan akhir model, per boe, peta FSLI, ambil-atau-bayar) tidak masuk kunci; ambil-atau-bayar hanya dipakai sebagai pemeriksaan silang (bagian 1).
- Tidak teruji oleh masukan ini: skenario (L1.17), penurunan nilai aset (nilai terpulihkan kosong), batas pemulihan mengikat, valas, PPN nonnol, shift tambahan, upah harian/borongan, produk ikutan, rugi fiskal.

## Revisi 11 (jenis `tb`)

- **Bahan:** `REVISI-11-KEBIJAKAN.md`, bagian O.2, dan K-28, K-31 sampai K-34 di `KEBIJAKAN.md`. K-nn yang kalimatnya berubah (K-19a, K-34, K-95) tidak mengubah hitungan. Skrip lama dijalankan dulu tanpa perubahan dan menghasilkan kunci lama byte demi byte. Salinan kunci dan skrip lama: `/home/claude/skenario_prd57/kunci/lama10/`.
- **Akun yang ditambah:** `BIAYA_DISERAP` = −(upah langsung + energi proses + overhead per produk), dari komponen yang sudah ada di `hitung.py`. Tidak memuat biaya bahan kimia dan jasa angkat, beban kapasitas menganggur, atau kredit produk ikutan. Saldo kumulatif: Januari -5.341.047.143; Februari -14.296.732.404; Maret -22.294.587.054. Jumlah bulanannya sama persis dengan pemeriksaan silang di `REVISI-11-KEBIJAKAN.md`.
- **Akun nol:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol menurut O.2 dan tidak ditulis.
- **Kontrol TB (pecahan penuh, `kontrol_tb` di `tulis.py`):** jumlah akun neraca tepat nol di ketiga bulan; jumlah akun laba rugi tepat = −laba bersih kumulatif + saldo `IDLE` di ketiga bulan (laba bersih bulanan 12.026.581.188; 7.360.042.862; 14.123.424.078; saldo `IDLE` 972.627.619; 972.627.619; 972.627.619). `SALDO_LABA` tetap tidak ditulis di kunci (bagian 4); untuk kontrol diisi dari saldo neraca akhir bulan (termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.
- **Bukti tidak ada yang ikut berubah:** semua 441 baris `kunci.csv` lama sama, ditambah 3 baris baru; `kunci_rinci.csv` sama byte demi byte; masukan tidak disentuh.
- **Tafsiran berisiko baru:** tidak ada; definisi akun cukup jelas dan kedua kontrol menutup tepat.
