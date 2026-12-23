# CATATAN PENYUSUN KUNCI PRD-22

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd22/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).
Bahan yang dibaca: `KONTRAK.md`, `PRD-22/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-22/masukan/*.csv` (tidak diubah), serta pola `skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py` (sebagian) dan `PRD-03/kunci.csv`.

## Kalimat kebijakan yang ambigu dan tafsiran yang dipakai

1. **K-10a, harga daftar.** "premi konversi + porsi perubahan harga bahan yang diteruskan × biaya bahan standar per unit". Dibaca harfiah: porsi diteruskan dikalikan ke **seluruh** biaya bahan standar bulan itu (bukan hanya ke selisih terhadap harga dasar). Untuk ban baru (porsi 0,9) ini menentukan harga. Terpengaruh: `L2.E2.HARGA_BP`, `PDPT_*`, pendapatan, PPN keluaran, piutang, komisi, dan semua pos turunan. Risiko tertinggi.
2. **`L2.E2.UPAH_VARIABEL` (POS-RINCI, label "Upah harian dan borongan").** Diisi angka K-52/K-38 = upah variabel semua produk **ditambah** biaya shift tambahan. `L2.E2.UPAH_VAR_PRODUK` diisi K-33 bagian 1 saja (tanpa shift; shift ada di `SHIFT_PRODUK`). Berbeda hanya di Maret (shift curing dibuka).
3. **`L2.E2.POOL_NILAI` (label "Nilai pool").** Untuk pool 4–6 diisi bagian dasar saja (K-32 butir 1); bagian mengikuti kegiatan ada di baris `POOL_*_GERAK`. Bila mesin memakai jumlah dasar + kegiatan, ketiga pool itu berbeda.
4. **K-22a, shift tambahan.** Jam satu shift memakai persen henti stasiun yang sama (termasuk bagian setup yang dihitung dari jam kerja kotor shift dasar). Pembulatan ke atas diterapkan pada kekurangan ÷ jam satu shift; kekurangan nol → nol shift. Maret: curing kurang ±95 jam → 1 shift (Rp60 jt × 1,06).
5. **K-65, saldo pembuka biaya dibayar di muka.** `SISA_MASA_AWAL` kosong, jadi cicilan = saldo pembuka ÷ `MASA_MANFAAT` (12) = Rp1.666.666,67 per bulan, dijumlah dengan cicilan pembayaran Januari Rp36 jt ÷ 12.
6. **K-25, selisih pemakaian.** Faktor (1 + selisih) dikalikan di semua basis (MASUK, PROSES, BAGUS); rework hanya di basis MASUK. Selisih pemakaian tidak masuk resep harga jual (K-10a).
7. **K-21a.** Reject di stasiun yang tidak dilewati diabaikan; unit masuk/keluar stasiun yang tidak dilewati ditulis 0 di `kunci_rinci.csv`. Utilisasi penentu diambil atas keenam stasiun.
8. **K-63, pelepasan kendaraan.** Akumulasi per akhir Februari (termasuk penyusutan Januari dan Februari) dihapus; tidak ada penyusutan Maret; laba = 300 jt − (480 jt − 200 jt) = 20 jt.
9. **Baris `AKUN:` laba rugi.** Ditulis kumulatif sejak Januari, beban positif, pendapatan negatif, hanya untuk akun yang pemetaannya jelas: PENJUALAN (pendapatan **kotor**), POTONGAN, KLAIM, RETUR (masing-masing debit terpisah), PDPT_SAMPINGAN (afal), KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN, IMBALAN, AMORT_PREPAID, GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK, BUNGA_SEWA, BUNGA_BANK, PDPT_BUNGA, LABA_JUAL_ASET, LAIN_LAIN, PAJAK_KINI. **Sengaja tidak ditulis**: HPP, IDLE, ENERGI, OVH_*, GAJI_POKOK/UPAH_HARIAN/THR/BONUS/BPJS_*, PENY, PENY_ROU, SALDO_LABA, karena kebijakan tidak menyebut apakah biaya pabrik dicatat menurut sifat di TB atau lewat persediaan ke beban pokok. Bila mesin memotong potongan/klaim/retur langsung di akun PENJUALAN, baris itu berbeda tanpa berarti pos laporan salah.
10. **Baris `AKUN:` neraca bertanda bruto** mengikuti KONTRAK §9 dan pola PRD-03: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(awal + beban pajak kini kumulatif), PPH25 = angsuran kumulatif. UTANG_BANK = kredit investasi + rekening koran.
11. **K-03 untuk bahan.** Target stok Maret memakai pemakaian Maret sendiri (pemakaian Maret dihitung dari produksi Maret, yang targetnya memakai penjualan Maret).
12. **K-103, pengukuran kembali imbalan.** Kosong di masukan; skrip menetralkan kenaikan liabilitas karena OCI dari arus kas operasi. Tidak berpengaruh pada angka.
13. **`L2.E2.HARGA_BP`** ditulis untuk semua pasangan produk × kanal (harga sama di empat kanal, K-10a), termasuk pasangan bervolume nol.

## Syarat P yang tidak terpenuhi
Tidak ada. Menurut TAMBAHAN-KUNCI-G, bagian P tidak memuat syarat skenario dan masukan tidak dibuat atau diubah penyusun kunci. Pembagi yang bisa nol (P(b)) memang tidak nol pada masukan ini; pembagi tanpa penjaga (utilisasi normal 0,85; jam orang total; Π(1 − reject)) semuanya positif. Faktor serap Januari 0,9278 (ada beban menganggur), Februari–Maret 1. Saldo PPN akhir Februari bertanda negatif (lebih bayar ±Rp2,04 jt), sehingga setoran Maret nol: cabang saldo bertanda teruji.

## Pos yang dilewati
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Yang dilewati hanya baris `AKUN:` laba rugi yang disebut di butir 9.

## Belum selesai / tidak teruji
- Kunci belum dibandingkan dengan keluaran mesin (di luar peran penyusun kunci).
- Cabang yang tidak tersentuh masukan (skenario SKEN_*, valas, blok K-17, rugi fiskal, UM pelanggan/pemasok, provisi, PPh 29, pajak tangguhan) hanya ditulis umum di skrip dan tidak teruji angka.

## Berkas terlarang
Tidak ada berkas terlarang yang dibuka. Catatan jujur: perintah `ls /home/claude/skenario_prd22/` di awal (sebelum folder `kunci/` dibuat) menampilkan **nama** berkas `tulis_masukan.py`; isinya tidak dibuka, dibaca, atau dijalankan.

## Revisi 11
Skrip: `tb11.py` (baru), `tulis.py` dan `kunci_md.py` (ditambah). `hitung.py` tidak diubah; salinan kunci dan skrip lama ada di `/home/claude/skenario_prd22/kunci/lama10/`. Tidak ada K-nn yang berubah di hitungan.

- **Akun ditambah: `AKUN:BIAYA_DISERAP`** = minus kumulatif (upah langsung per produk K-33 + energi proses K-28 + overhead per produk K-32/K-29a), menurut produksi, tanpa bahan dan tanpa kapasitas menganggur. Saldo: Januari -1.903.103.401; Februari -3.892.939.019; Maret -6.085.581.828.
- **KAPITALISASI_BIAYA** nol (K-17) dan tidak ditulis sebagai baris nol, sesuai arahan revisi 11 untuk paket `tb`.
- **Kontrol TB** (pecahan penuh, tiap bulan, semuanya tepat nol): jumlah akun neraca (dengan saldo laba akhir); jumlah akun laba rugi = minus laba bersih kumulatif + IDLE (-173.002.666; -304.305.238; -665.900.517); BIAYA_DISERAP lawan akun menurut sifat dikurangi IDLE; beban pokok lawan bahan, biaya diserap, dan kenaikan barang dalam proses dan barang jadi.
- **Bukti tidak ada yang ikut berubah**: dibandingkan baris demi baris dengan kunci lama, 264 baris lama `kunci.csv` (123 baris pos laporan) sama semua dan hanya 3 baris BIAYA_DISERAP yang bertambah; `kunci_rinci.csv` (660 baris) sama persis.
- **AKUN:SALDO_LABA** tetap tidak ditulis, seperti di kunci lama. Bagian O kini menyebut isinya (sudah memuat laba tahun berjalan), dan kontrol neraca memakai isi itu; daftar perubahan revisi 11 hanya meminta baris akun pengurang beban.
- **Akun laba rugi yang dihitung untuk kontrol tetapi tetap tidak ditulis** (butir 9 di atas): HPP, AFKIR, IDLE, ENERGI, tujuh akun OVH_, GAJI_POKOK, UPAH_HARIAN, THR, BONUS, lima akun BPJS_, PENY, PENY_ROU. Bagian O kini mendefinisikan akun-akun itu, sehingga alasan lama di butir 9 tidak berlaku lagi; akunnya tetap tidak ditulis karena arahan mandor.
- Tafsiran baru yang berisiko: tidak ada. Berkas terlarang: tidak ada yang dibuka; daftar isi folder paket sempat menampilkan nama berkas dan folder terlarang, isinya tidak dibaca. `masukan/` tidak berubah.
