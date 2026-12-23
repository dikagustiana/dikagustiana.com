# CATATAN PENYUSUN KUNCI: OPS-74 (REKAAN; E10 + E8)

Bahan: `KONTRAK.md`, `OPS-74/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `OPS-74/masukan/*.csv` (dibaca saja, tidak diubah), pola `OPS-54` (KEBIJAKAN, KUNCI, kunci.csv, kunci_rinci.csv, CATATAN-PENYUSUN) dan `skenario_ops54/hitung.py`, `tulis.py`. Skrip: `/home/claude/skenario_ops74/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (semua masukan dibaca langsung dari `masukan/`). Berkas ini ditulis paling akhir.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari, di-`ls`, atau dijalankan: tidak `registry-*.csv`, `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, `keluaran*`, `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, tidak berkas `.xlsx`, tidak berkas lain di `skenario_ops74/` di luar `kunci/`, dan tidak berkas `/tmp` buatan orang lain. `TAMBAHAN-KUNCI-G.md` dibaca sampai sebelum judul "Pelajaran gelombang 1" (perintah `grep -n` mencetak seluruh berkas ke layar, termasuk tiga butir sesudah judul itu, yang tidak dipakai).
2. `ls` yang dijalankan: `backtest/OPS-74/masukan/`, `skenario_ops31/`, dan `skenario_ops74/kunci` (belum ada). Dua berkas sementara buatan sendiri di `/tmp` (potongan diff kebijakan OPS-54 lawan OPS-74) sudah dihapus.
3. Lapis umum disalin dari pola `skenario_ops54/hitung.py`, lalu bagian F–N dibandingkan dengan `diff` terhadap OPS-54; semua butir bertanda † dibaca ulang. Bagian B–E (E8, E10, K-240..K-243) ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, tafsiran yang dipakai, pos terpengaruh

1. **K-222 dan realisasi aset kontrak bundel.** Rumus tagihan dipakai persis seperti daftar K-222. Akibatnya tagihan terbit = pascabayar − kenaikan belum ditagih + lisensi + pemeliharaan + aktivasi ditagih + perangkat ditagih **+ realisasi bundel** (realisasi mengurangi pendapatan berulang tetapi ditambahkan kembali lewat penurunan aset bundel). Kalimat "isi tagihan" di K-222 tidak menyebut realisasi. Terpengaruh: `L2.E10.TAGIH`, piutang, PPN keluaran (10 jt + 5 jt per bulan dan seterusnya).
2. **K-220 dasar prabayar** = pendapatan berulang **sesudah** diskon, kredit SLA, dan realisasi bundel (bunyi K-216). Kedaluwarsa dihitung dari saldo awal bulan; kas di muka tidak pernah terpotong nol.
3. **K-214 kredit SLA** = menit di atas target × tarif × pelanggan ditagih pasangan paket-kanal (hanya Feb, paket perusahaan).
4. **K-215 pemeliharaan** memakai harga lisensi bulan itu dan lisensi terpasang akhir bulan lalu **kanal yang sama** (kanal lisensi mulai Feb 30 jt, Mar 45 jt; kanal pemeliharaan 1,2 M).
5. **K-224 pungutan** atas pendapatan kotor termasuk kedaluwarsa dan kompensasi; utang pungutan = jumlah × 30 ÷ hari kalender.
6. **K-229 dan K-230 pelanggan paket lisensi** = pelanggan pemeliharaan (159,2 / 158,4 / 157,6) dipakai untuk biaya per pemakaian, dukungan, beban kapasitas, dan basis pool 7.
7. **K-229b** biaya per jam memakai seluruh SDM LANGSUNG (termasuk upah harian E8) × 0,55. Beban riset dicatat di `AKUN:K14_BEBAN_RD`, sedangkan akun SDM tetap bruto (O.2).
8. **K-62/K-29/K-231 pool penyusutan** = penyusutan register PABRIK (server, perangkat kerja, kluster baru mulai Maret) + penyusutan hak guna kantor operasi (PABRIK, mulai Feb), dibagi 0,55/0,45.
9. **Register aset**: akumulasi pembuka dari `saldo_awal.csv`; penyusutan berbasis bulan sejak tanggal register, tidak dibatasi akumulasi (akumulasi pembuka kendaraan dan server tidak sama dengan bulan berjalan × tarif; diabaikan). Laba pelepasan kendaraan Maret = 600 jt − (1,1 M − akumulasi akhir Feb).
10. **K-65**: sisa masa saldo pembuka kosong → 90 jt ÷ 12 = 7,5 jt per bulan; pembayaran Jan 360 jt ÷ 12.
11. **K-34**: utang gaji tenaga jasa = (gaji LANGSUNG seluruhnya + upah harian) × 3 ÷ hari kalender, di samping utang gaji lapis umum (4 hari).
12. **K-19**: aset kontrak dan pengakuan uang muka dari neto sebelum porsi internal; dasar piutang/PPN kanal implementasi × 0,8.
13. **K-228**: perangkat gerbang tidak pernah dibeli (stok 15 cukup); harga rata-rata = saldo ÷ stok. Penyusutan perangkat dipasang = nilai buku bulan lalu ÷ 48 / 36 setiap bulan.
14. **Baris AKUN**: akun SDM, penyusutan, dan overhead tunai ditulis menurut sifat (bruto, sebelum kapitalisasi dan sebelum dibagi engine); `IDLE` = E10 + E8; `K8_BENCH` dan `K14_BEBAN_RD` reklasifikasi; `K8_PDPT_JASA` = kotor termasuk bagian internal; `K14_HPP_PASOKAN` sebelum eliminasi; `K8_HPP`, `VARIANS`, `K14_HPP_KARTU`, `KIRIM`, `KOMISI`, `LISTING`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR` ditulis nol. `SALDO_LABA` dan `UM_JUAL` tidak ditulis (pola OPS-54). Uji: jumlah baris AKUN (tanpa IDLE, K8_BENCH, K14_BEBAN_RD) + nilai bahan E8 dipakai kumulatif − kapitalisasi SDM E8 dan E10 kumulatif − saldo laba pembuka + dividen kumulatif = 0 tiap bulan.
15. **Pos rinci**: `L2.E8.UPAH_VARIABEL` = upah harian penuh (tidak × porsi E8); `L2.E8.JAM_TERSEDIA` tanpa lembur; pos E10 berdimensi o,c ditulis untuk 18 pasangan (yang tidak sesuai nol); `L2.E10.OVH_PLAN` termasuk bagian bertarif.
16. **Utang PPh Maret** lebih bayar (−262,7 jt) tetap di liabilitas modal kerja (K-84).

## C. Syarat P

Butir "syarat skenario" tidak berlaku (masukan sudah ditetapkan). Pembagi tidak dijaga dicek `assert`: umur pelanggan setiap paket, SSP perangkat + layanan setiap pasangan, jam operasi + fase, jam orang E8, masa amortisasi, kapasitas normal.

## D. Pos dilewati, belum selesai, tidak teruji

1. Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
2. Tidak teruji oleh masukan ini: penarikan rekening koran (kas selalu di atas 3 M), saldo PPN lebih bayar, dasar tagihan negatif, kas prabayar terpotong nol, alokasi pool dengan basis nol, skenario L1.17, valas/revaluasi, derivatif, PPh final, pencairan pinjaman, porsi internal E10.
3. Faktor serap < 1 teruji di E8 Februari dan E10 Maret saja.
4. `KUNCI.md` dibangkitkan dari pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetika, bukan hitungan kedua. Pemeriksaan terpisah: 281 identitas nol dan neraca saldo dari baris AKUN.

## E. Revisi 10

Disusun oleh penyusun lanjutan dari skrip dan catatan di atas, menurut `REVISI-10-KEBIJAKAN.md` dan `KEBIJAKAN.md` yang sekarang. Kunci, KUNCI.md, catatan, dan skrip lama disimpan di `/home/claude/skenario_ops74/kunci/lama9/`; pembandingnya `banding_lama.py` di folder skrip. `masukan/` tidak disentuh (md5 kelima berkas sama sebelum dan sesudah).

**Butir di atas yang tidak berlaku lagi:** B.11 (utang gaji tenaga jasa E8), bagian B.12 tentang dasar PPN, dan di B.14 keterangan `K8_HPP` nol serta rumus uji neraca saldo.

**K-nn yang diubah di hitungan**
1. K-15: penagihan ulang dinas × (unit ditagih ÷ unit dikerjakan): 45 ÷ 47, 35 ÷ 36, 50 ÷ 52.
2. K-19 butir 6 dan 7, K-80: dasar PPN E8 dipisah dari dasar piutang dan ditambah uang muka diterima × (1 − porsi internal). Saldo pembuka 400 juta tidak masuk dasar PPN.
3. K-28: cabang amortisasi saldo pembuka ditambahkan dan membaca `L2.E8.SISA_MASA_PENGEMBANGAN`; hasilnya nol (sisa masa kosong, saldo pembuka nol).
4. K-34 dihapus, K-96, K-241, K-243: utang gaji E8 keluar dari liabilitas dan dari neraca pembuka.
5. O.2: `KAPITALISASI_BIAYA` baru (kredit, E10 + E8, kumulatif), `K8_HPP` = nilai bahan dipakai kumulatif, `K8_UTANG_GAJI` dibuang. Pos rinci `L2.E8.IF_DASAR_PPN` menggantikan `L2.E8.UTANG_GAJI`.

Skrip sudah membaca saldo pembuka dan TB awal dari berkas, jadi tidak ada angka masukan di dalam kode hitung yang perlu diganti. Kalimat cerita di `kunci_md.py` memuat angka masukan yang tidak berubah.

**Pos kunci yang berubah (baru − lama, Rp; Januari / Februari / Maret)**

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Pendapatan, laba kotor, EBIT, EBITDA, laba sebelum pajak; `L2.E8.PDPT_TAGIH_DINAS` implementasi | −9.036.000 | −4.531.554 | −9.108.424 |
| PPh bulan ini | −1.987.920 | −996.942 | −2.003.853 |
| PPh tahun berjalan, utang PPh | −1.987.920 | −2.984.862 | −4.988.715 |
| Laba bersih, laba komprehensif | −7.048.080 | −3.534.612 | −7.104.571 |
| PPN keluaran | +51.806.040 | −498.470 | +38.598.073 |
| Setoran PPN | 0 | +51.806.040 | −498.471 |
| Saldo PPN | +51.806.040 | −498.471 | +38.598.073 |
| Saldo laba, ekuitas (pembuka +220.000.000) | +212.951.920 | +209.417.308 | +202.312.738 |
| Liabilitas modal kerja, jumlah liabilitas | −192.016.719 | −281.190.075 | −218.237.041 |
| Arus kas operasi, arus kas bersih | +20.935.202 | −92.707.969 | +55.848.464 |
| Kas, jumlah aset | +20.935.202 | −71.772.768 | −15.924.305 |
| AKUN:K8_PDPT_ULANG | +9.036.000 | +13.567.554 | +22.675.977 |
| AKUN:K8_HPP (dari nol) | 122.318.910 | 216.009.990 | 354.224.000 |
| AKUN:KAPITALISASI_BIAYA (baru) | −521.195.429 | −1.153.849.277 | −1.686.465.442 |
| AKUN:K8_UTANG_GAJI (dibuang; nilai lama) | −241.834.839 | −277.706.743 | −251.846.400 |
| `L2.E8.IF_DASAR_PPN` implementasi (baru) | 1.645.100.645 | 1.689.259.355 | 2.060.605.161 |
| `L2.E8.IF_DASAR_PPN` dukungan per jam (baru) | 422.132.258 | 413.767.742 | 447.604.839 |

`AKUN:KAS`, `AKUN:UTANG_PPN`, `AKUN:UTANG_PPH`, dan `AKUN:PAJAK_KINI` mengikuti pos laporannya. Angka yang dibulatkan per pos bisa berselisih 1 rupiah. Semua pos lain sama dengan kunci lama.

**Pemeriksaan:** 338 identitas nol, termasuk yang baru: mutasi saldo PPN, utang PPh, saldo laba, imbalan kerja, provisi, dan pinjaman dari saldo pembuka dan arus kumulatif; dasar PPN E8 dihitung dari dua sisi. Neraca saldo dari baris AKUN nol tiap bulan tanpa penyesuaian bahan dan kapitalisasi. Hubungan O.2 (jumlah akun laba rugi = −laba bersih kumulatif + IDLE + K8_BENCH + K14_BEBAN_RD) terpenuhi tiap bulan.

**Tafsiran dan kejanggalan**
1. Dasar PPN Januari memakai uang muka 600 juta × 0,8, bukan 600 juta penuh, walaupun kasnya diterima penuh. Ini bunyi K-19 dan diikuti apa adanya.
2. `KAPITALISASI_BIAYA` ditulis kumulatif seperti akun laba rugi lain, karena jenisnya `beban` di `AKUN-TB.csv`.
3. `L2.E8.IF_DASAR_PPN` ditulis untuk keenam kanal; empat kanal E10 bernilai nol.
4. `SALDO_LABA` dan `UM_JUAL` tetap tidak ditulis di baris AKUN, seperti kunci sebelumnya.
5. Tidak ada pos yang dilewati.

**Independensi revisi 10:** tidak ada berkas terlarang yang dibuka. `ls` folder `backtest/OPS-74/` memperlihatkan nama berkas terlarang tanpa isinya. `TAMBAHAN-KUNCI-G.md` tercetak seluruhnya, termasuk bagian untuk penulis kebijakan; isinya tidak memuat rumus paket ini.
