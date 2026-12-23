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
