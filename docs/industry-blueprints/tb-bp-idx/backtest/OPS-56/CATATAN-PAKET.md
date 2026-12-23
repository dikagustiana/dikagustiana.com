# CATATAN PAKET OPS-56 (engine E5) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Pusat belanja dengan menara kantor: NLA zona ritel 20.000 m² dan zona kantor 8.000 m². Kategori penyewa: anchor (sewa 10 tahun, bebas sewa 6 bulan), lini (3 tahun, bebas 2 bulan), kantor (3 tahun, bebas 3 bulan). Satuan jual engine m²-bulan (putaran = 1 / hari jual). Pendapatan pendukung: service charge, pemulihan listrik penyewa, sewa bagi hasil omzet (ritel), parkir, dan area promosi (atrium). Biaya gedung: listrik dan air area bersama, perawatan M&E dan bangunan, kebersihan dan keamanan, asuransi, bahan perawatan. Tanah dan bangunan di properti investasi engine (harga perolehan Rp420 M); sarana gedung (M&E, eskalator, chiller baru) di register aset tetap. Semua kategori kena PPN. Tanpa nama perusahaan, orang, merek, atau kota.
Pendapatan Rp9,37 M (Jan), 7,35 M (Feb), 8,87 M (Mar); laba bersih 1,71 M, 0,57 M, 1,04 M. Kas akhir 13,07 M, 11,04 M, 5,79 M (dividen 2,5 M di Maret); rekening koran tidak terpakai.

Masukan: `masukan/` dibuat `skenario_ops56/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-40 (baris tanpa kanal); nama aset dan sewa diganti; SDM, beban umum, register aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 45 baris ASUMSI L3.OPS56 (NLA, luas tidak disewakan, luas diminta, baru, habis, diperpanjang, hari terlambat dan kosong, tarif acuan, lama, baru, porsi baru, masa sewa, bulan bebas, porsi bebas berjalan, potongan sewa, fit-out, deposit dan potongannya, porsi dan bulan di muka, komisi agen, service charge, listrik dan pemulihannya, air, harga pemasok, omzet dan persen bagi hasil, porsi bagi hasil, kendaraan dan tarif parkir, hari dan tarif atrium, enam biaya gedung, bahan perawatan dan harganya, perolehan properti).
- Sel sengaja kosong: pasangan zona × kategori yang tidak ada (ritel × kantor, kantor × anchor dan lini); omzet dan atrium penyewa kantor; potongan sewa anchor.
- Tidak dihidupkan: 6 baris AKTUAL (daftar unit, okupansi akhir, batas zona, kWh meter, kWh pemasok, luas menunggak). Semua bulan BP, sehingga `CEK_NLA`, `CEK_OKUPANSI`, `CEK_BATAS_ZONA`, `CEK_METER`, `CEK_PEMULIHAN`, `CEK_TUNGGAKAN` "TIDAK dinilai" dan tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3): basis upah, luas per m² (1), jam orang dan jam alat per m², jam orang per hari, juru parkir borongan per kendaraan, DIO bahan, hari belum ditagih (kantor), porsi bersama, pool mutu, porsi variabel pool, tarif pool mengikuti kegiatan (listrik dan M&E per jam alat, air per m²-bulan terisi), okupansi normal 90%. `L1.8.KOMISI_PCT` sengaja kosong (catatan registry `KOMISI_AGEN`).
- Kapasitas: Januari zona ritel penuh, 174 m²-bulan ditolak (peringatan batas operasi). Februari renovasi 500 m² ritel dan penyewa kantor keluar; okupansi 75,7%, faktor serap 0,841, kapasitas menganggur Rp422,8 jt. Maret okupansi 91,4%.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan. Tidak ada galat pada baris laporan.
- Galat memo: `L3.OPS56.REVERSION` 9 sel (pasangan zona × kategori yang tidak ada, 3 bulan), bagi nol tanpa penjaga (celah yang sudah dikenal). Tidak ditampilkan di workbook. Peringatan `STOK_TARGET` bulan terakhir (K-03).
- `tb_rekon.csv`: beda hanya `UTANG_PPH` (PPh 25 kumulatif) dan `UTANG_PPN` (PPN masukan kumulatif), pola sama dengan OPS-40.
- Semua CEK engine dan lapis umum yang dinilai bernilai nol; `CEK_NILAI` nol. `CEK_ACUAN` dinilai dan TIDAK nol (−6,4 rb sampai −32,4 rb per m²): sewa efektif di bawah tarif acuan karena bebas sewa. Menurut catatan registry ini dasar target tarif rata-rata, bukan cek yang harus nol (lihat celah 4); di workbook ditampilkan sebagai memo di sheet Penjualan.

## Bukti workbook (`model/`)
- `uji_ops56.sh`: LibreOffice 0 galat (2529 rumus); Excel lawan mesin 2145 dari 2145 sel cocok; cek neraca 0 dan jumlah cek hitungan 0 tiap bulan (peringatan batas operasi Jan = 174 m² ditolak).
- `uji_ubah_ops56.py`: 7 kasus, semua cocok penuh (2145/2145 tiap kasus); 6 kasus seluruhnya input lapis khusus, kasus ke-7 engine dan skenario.
- `susunan_e5.py`: ditambah blok PILIHAN `SEWA` di akhir berkas (sewa garis lurus, insentif sewa, properti investasi: `PENDAPATAN_SEWA`, `ASET_LANCAR_SEWA`, `properti()`, cek rekonsiliasi aset operasi lain, properti, dan perolehannya). Baris lama tidak berubah. `perluas` diimpor dari `susunan_ops40.py`.
- Regresi akhir: `uji_ops40.sh` 2187/2187 lawan mesin, 114/114 lawan kunci; OPS-43, 48, 51, 55 tetap cocok penuh.

## Celah registry yang ditemui (tidak diubah)
Yang sudah dikenal (cukup dirujuk): pembagi tanpa penjaga di pos memo (`REVERSION`, juga `ATRIUM_INTENSITAS` bila ritel kosong); saldo pembuka tidak ikut `GARIS_LURUS` kohort (pola OPS-51 no. 2), di sini berlaku untuk `SALDO_MUKA` pembuka Rp1,9 M dan `SALDO_INSENTIF` pembuka Rp2,5 M yang tidak pernah turun.
Baru:
1. Properti investasi tanpa penyusutan. `SALDO_PROPERTI` hanya bertambah perolehan, sedangkan `PENYUSUTAN_PROPERTI` ("Penyusutan bangunan") dan `CEK_NILAI` memakai `POOL_PENY` dari register aset tetap tujuan PABRIK. Bangunan harus dipilih di salah satu tempat: di properti (tidak pernah disusutkan) atau di register (lalu `NILAI_PROPERTI`, `F_PROPERTI`, `IMPLIED_CAP` tidak memuatnya). Di keduanya, bangunan tercatat dua kali.
2. `M2_BARU` mencampur perjanjian baru dan perpanjangan, tetapi dipakai untuk luas tertunda serah terima (`M2_TUNDA`), kontribusi fit-out, deposit masuk penuh, dan komisi. Perpanjangan ikut menunda luas, dan deposit barunya diterima tanpa deposit lama dikembalikan (`DEPOSIT_KELUAR` hanya atas habis − diperpanjang), sehingga saldo jaminan menggelembung.
3. `BATAS_ZONA` (kebijakan batas tarif zona) bertipe AKTUAL, sehingga `CEK_BATAS_ZONA` tidak pernah dinilai di bulan rencana.
4. `CEK_ACUAN` bertipe CEK tetapi tidak dimaksudkan nol (catatannya: dasar target tarif rata-rata). Mesin menilainya dan bernilai tidak nol tiap bulan; mestinya memo.
5. `TOR_PER_M2` berdimensi t,c, tetapi omzet dan persen hanya per kategori. Di zona kantor (tanpa sewa efektif) nilainya omzet × persen penuh (kantor × anchor 102 rb, kantor × lini 350 rb per m²). Tidak dipakai `TOR_TARIF`, tetapi menyesatkan. Di workbook dilebur.
6. Label pos F tidak cocok dengan rumusnya: `F_PROPERTI` berlabel "Insentif sewa ditangguhkan" tetapi menjumlah nilai properti dan saldo insentif; `F_PIUTANG` berlabel "piutang dan cadangan" tetapi tanpa cadangan.
7. PPh final sewa tanah dan bangunan (atas bruto) tidak punya baris: L3 tanpa baris, `IF_PPH_FINAL_BEBAN` E5 nol. Paket dikenai PPh badan tarif umum.
8. Komisi agen sewa (`KOMISI_AGEN` → `BEBAN_JUAL_LAIN`) dibebankan sekaligus saat perjanjian atas nilai sewa seluruh masa, bukan biaya langsung awal yang ditangguhkan selama masa sewa. Maret: Rp601,8 jt (7% pendapatan).
9. Luas terisi tidak bergulir dari perjanjian: `M2_DIMINTA` diisi terpisah, dan luas baru, habis, serta diperpanjang hanya mengurangi lewat luas tertunda dan kosong. Konsistensi luas diminta dengan arus perjanjian tidak dicek.

## Yang belum selesai
- Kunci hitung tangan OPS-56: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-56 belum ada.
- Aset sewa garis lurus dan insentif sewa tampil sebagai aset lancar, karena `perluas` hanya punya aset lancar lain; pemisahan lancar dan tidak lancar belum disusun.
- Workbook menampilkan hanya input yang terisi; sel kosong di skenario tidak punya baris di Excel. `REVERSION` dan baris AKTUAL beserta ceknya tidak ditampilkan.
