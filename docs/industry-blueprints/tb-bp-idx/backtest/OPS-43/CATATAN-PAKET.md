# CATATAN PAKET OPS-43 (engine E5) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Terminal bongkar muat curah dan umum dengan tiga sumber daya yang dijual per satuan waktu: dermaga tambat 250 m (meter-jam), tiga alat bongkar muat (jam alat), dan lapangan penumpukan 12.000 m² (m²-hari). Pelanggan: pemilik barang kontrak dan spot. Layanan: jasa kapal (per kunjungan), bongkar muat (per ton, tenaga TKBM borongan per ton), timbang dan gerbang (per truk). Pendapatan sekitar Rp3,57 M (Jan), 3,82 M (Feb), 2,71 M (Mar); laba bersih 629 jt, 662 jt, 251 jt. Kas akhir 2,88 M, 3,00 M, 1,11 M (dividen 2,5 M di Maret); rekening koran lunas di Januari, kas di atas minimum. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops43/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-40 (baris tanpa kanal); nama aset dan sewa diganti, besaran SDM, beban umum, register aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala terminal. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 34 baris ASUMSI L3.OPS43 (kapasitas fisik, jam operasi, luas, jam turun dan jam henti alat, porsi henti karena pelanggan, permintaan, produktivitas alat, meter dan GT kapal, jam tambat, etmal, tarif jasa kapal, air per kunjungan, tarif tambat, regu dan jam mekanik, tarif bongkar muat, TKBM, solar dan harganya, suku cadang dan harganya, ton per truk, tarif gerbang, kepadatan, dwell, hari bebas, porsi hari lanjut, tarif tumpuk dasar dan lanjut, diskon nota, hari belum bernota, klaim susut).
- Sel yang sengaja kosong: jam turun hanya alat (dan dermaga Feb), jam henti dan porsi henti hanya alat, GT per meter hanya dermaga, tarif tumpuk hanya lapangan, diskon nota hanya kontrak, klaim susut hanya lapangan.
- Tidak dihidupkan: 9 baris AKTUAL (jam tunggu kapal, jam dijadwalkan, GT-etmal lembar waktu, ton tally, m²-hari lot, dwell aktual, saldo fisik dan sistem lapangan, jam dermaga nota). Semua bulan BP, sehingga 9 baris CEK lapis khusus berstatus "TIDAK dinilai" di `keluaran/cek.csv` dan tidak ditampilkan di workbook.
- Engine yang diisi langsung (tanpa pengisi L3): hari tutup (lapangan Mar 2 hari), basis upah, jam orang dermaga dan lapangan, jam alat, jam orang per hari, HC harian, harga air, DIO bahan, pembayaran di muka, uang jaminan, beban jual lain, porsi bersama, pool overhead.
- Kapasitas: Februari lapangan penuh, 24.000 m²-hari ditolak. Maret faktor serap 0,911, kapasitas menganggur Rp47,6 jt. Tarif pool mengikuti kegiatan diisi untuk listrik dan pemeliharaan alat (per jam alat) dan air (per satuan waktu terjual).

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal 1e-17). `tb_rekon.csv` beda 0.
- Galat memo: `L2.E5.MARGIN_PCT[t=alat bongkar muat]` pembagian dengan nol di tiga bulan (alat tidak punya pendapatan kapasitas, `TARIF_NETO` = 0). Bukan pos laporan; di workbook barisnya tidak ditampilkan (pembangun menghapus pembagi nol statis). Peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK engine dan lapis umum yang dinilai bernilai nol. CEK lapis khusus: semuanya merujuk AKTUAL, tidak dinilai.

## Bukti workbook (`model/`)
- `uji_ops43.sh`: LibreOffice 0 galat (2354 rumus); Excel lawan mesin 1962 dari 1962 sel cocok; cek neraca 0 dan jumlah cek hitungan 0 tiap bulan (peringatan batas operasi Feb = 24.000 m²-hari ditolak).
- `uji_ubah_ops43.py`: 7 kasus, semua cocok penuh; 6 kasus menyentuh input lapis khusus.
- `susunan_e5.py` dipakai apa adanya; `perluas` diimpor dari `susunan_ops40.py` (tidak diubah). Tidak ada berkas bersama yang diubah.
- Regresi `uji_ops40.sh` sesudahnya: 2187 dari 2187 lawan mesin, 114 dari 114 lawan kunci.

## Celah registry yang ditemui (tidak diubah)
1. `JAM_OPERASI_HARI` (satuan jam/hari) mengisi `PUTARAN[t]` untuk semua tipe, padahal lapangan bersatuan m²-hari. Lapangan harus diisi 1; registry tidak menyatakannya.
2. `KETERSEDIAAN_FISIK` membagi jam turun dan jam hilang dengan hari jual × jam operasi satu unit. Untuk alat lebih dari satu unit, isian harus rata-rata per unit; registry tidak menyatakannya. Di skenario diisi per unit.
3. Truk timbang dan gerbang dihitung dari dua sumber (jam alat × truk per jam alat, dan m²-hari lapangan × truk per m²-hari). Barang yang dibongkar ke lapangan lalu keluar dengan truk terhitung dua kali, kecuali tafsirannya bongkar alat selalu langsung ke truk.
4. Diskon nota, klaim susut, dan hari belum bernota hanya menjangkau pendapatan kapasitas (tambat dan tumpuk), karena dasar engine `PDPT_NETO[t,c]`. Pendapatan bongkar muat (sekitar 70% pendapatan) tidak bisa didiskon dan tidak ikut aset kontrak.
5. `CEK_ANTREAN[t]` mengurangkan jam tunggu kapal dengan permintaan ditolak semua tipe (jam alat, m²-hari). Satuan bercampur; seharusnya hanya dermaga.
6. `F_TKBM` menyebut sewa alat, tetapi registry mencatat sewa alat belum punya baris. Upah TKBM masuk upah langsung dan dibagi ke tipe menurut jam orang, sehingga sebagian jatuh ke beban pokok dermaga dan lapangan; `HPP_Q[bongkar muat]` = 0.
7. Engine: `OKUPANSI_TOTAL` (dasar faktor serap) dan basis pool air menjumlah meter-jam, jam alat, dan m²-hari. Faktor serap didominasi lapangan. `MARGIN_T` per tipe tidak memasukkan pendapatan layanan, sehingga margin per jam alat negatif dan `MARGIN_PCT` alat bagi nol.

## Yang belum selesai
- Kunci hitung tangan OPS-43: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-43 belum ada.
- Workbook menampilkan hanya input yang terisi; sel yang kosong di skenario (mis. jam turun lapangan) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
