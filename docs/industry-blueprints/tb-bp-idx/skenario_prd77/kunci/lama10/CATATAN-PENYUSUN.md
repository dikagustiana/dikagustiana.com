# CATATAN PENYUSUN KUNCI PRD-77

Kunci dihitung dari `KEBIJAKAN.md` PRD-77 dan `masukan/` apa adanya (masukan tidak dibuat ulang dan tidak diubah, sesuai TAMBAHAN-KUNCI-G). Skrip: `/home/claude/skenario_prd77/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Fraction presisi penuh, pembulatan hanya saat menulis). Berkas terlarang tidak dibuka.

## Pemeriksaan sendiri (semua selisih nol, presisi penuh)
- Neraca pembuka seimbang; `tb_awal.csv` berjumlah nol; saldo_awal selaras.
- Aset = liabilitas + ekuitas: Jan 2.893.221.891.525; Feb 2.889.402.644.373; Mar 2.905.055.554.043.
- Kas akhir = kas awal + arus kas bersih: 60.000.000.000 → 50.481.252.136 → 36.745.678.872 → 30.000.000.000 (Maret menarik rekening koran 20.612.766.800). Kas metode langsung sama dengan metode tidak langsung tiap bulan.
- Mutasi tutup: bahan E3 (dua bahan), abu, komponen utama, provisi pembongkaran, aset keuangan, hak.
- Pool E3 dan E5 habis teralokasi + beban menganggur; bagian bertarif E5 habis ke tipe; upah LANGSUNG × (0,85 + 0,15) = upah E3 + upah E5.
- Semua id isian ada di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci di POS-LAPORAN atau AKUN-TB, id kunci_rinci = POS-RINCI.

## Tafsiran yang dipakai (urut dari yang paling berisiko)
1. **Akun `SALDO_LABA`** ditulis = −(saldo laba akhir pos L1.13.SALDO_LABA, termasuk laba tahun berjalan), mengikuti O.2 "akun neraca: saldo akhir pos" dan KONTRAK butir 9. Karena akun laba rugi juga kumulatif, TB kunci tidak berjumlah nol (O.2 sudah menyatakan TB tidak seimbang). Bila mesin memakai saldo laba awal − dividen, akun ini berbeda sebesar laba bersih kumulatif.
2. **Pengukuran kembali imbalan kerja** (Mar 30.000.000, positif = liabilitas naik): OCI = −30.000.000; liabilitas imbalan naik 30.000.000; arus kas operasi dikurangi 30.000.000 (penyesuaian nonkas K-103, "+ penyesuaian" dibaca sebagai menambah OCI yang negatif). Terbukti oleh kas metode langsung. Akun `AKUM_OCI` = +30.000.000 (debit).
3. **Akun yang tidak disebut di O.2** (blok K18_, K3_ASET_KONTRAK/PDPT_PROGRES/LIAB_KONTRAK, K5_ dan K17_ lain, PERS_WIP, PERS_JADI, PENYISIHAN_PERS, BEBAN_NRV, RETUR, AFKIR, GA_ yang kosong, UM_, PIUTANG_TALANGAN, DERIVATIF, UTANG_PPH_FINAL) ditulis nol karena bloknya netral (K-17, K-118). `ELIMINASI` dan `MAP` (jenis memo) tidak ditulis.
4. **Kekurangan ambil-atau-bayar** dibandingkan dengan **pembelian** bahan bakar dalam satuan (K-17a), bukan pemakaian: hanya Januari (pembelian 511.674 MMBtu < 540.000). Utang dihitung ulang tiap bulan (Feb dan Mar nol).
5. **Lalu lintas amortisasi hak** memakai satuan **terjual** (Feb energi 38.000.000 kWh, bukan 40.000.000 ditagih), sesuai K-122/K-145; penerimaan bagian dijamin memakai MW-jam ditagih (= terjual untuk kapasitas, jadi Feb memakai 54.000 MW-jam sesudah overhaul).
6. Pemakaian bahan E3 dalam rupiah (pengurang stok dan biaya bahan) memakai pemakaian **rencana** termasuk susut opname 0,5% (K-24, K-27); target stok bahan memakai pemakaian rencana bulan berikut.
7. Hari henti overhaul hanya diisi untuk tipe kapasitas: hari jual energi = hari kalender; derating (5 MW, 5.000 kW) hanya mengurangi unit tersedia E5, tidak jam tersedia E3 (K-152).
8. Batas bunga dikapitalisasi = bunga kredit investasi + rekening koran bulan itu (tanpa bunga sewa); tidak pernah mengikat (≈1,58 miliar vs ≈11,8 miliar).
9. `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif); PPh 29 Maret 2.500.000.000 langsung mengurangi utang (tidak masuk akun PPH25).
10. Biaya dibayar di muka pembuka 400.000.000 diamortisasi ÷ 12 mulai Januari (sisa masa kosong); pembayaran Januari 2.400.000.000 ÷ 12 mulai Januari.
11. Register aset: akumulasi pembuka dipakai apa adanya (peralatan bengkel 3,9 miliar tidak dihitung ulang dari umur); kendaraan dilepas Maret tanpa penyusutan Maret, rugi 265.625.000. Sistem pemantauan emisi baru disusutkan mulai Maret (6 miliar ÷ 120).
12. Pos rinci `L2.E5.PDPT_KONSTRUKSI[o]` = pendapatan konstruksi penuh (porsi kanal 100%); `L3.PRD77.TARIF_ENERGI_EFEKTIF[c]` = tarif dasar × indeks energi (skenario kosong).
13. Bagian dasar pool 4 E3 (listrik pembangkit) nol; pool 4 E3 hanya bagian bertarif. Akun `OVH_*` dan `K5_OPS_*` = bagian dasar + bertarif.

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN, semua POS-RINCI, dan semua akun AKUN-TB non-memo dihitung.

## Syarat bagian P
Masukan bukan buatan penyusun kunci (sudah ada). Semua pembagi P-b tidak nol pada masukan ini (jam tersedia, rendemen, kapasitas normal, kapasitas/permintaan E5, jam orang, jam alat, luas, satuan terjual, sisa umur, sisa bulan perjanjian, sisa lalu lintas). Jumlah porsi biaya bersama = 1.

## Belum selesai
Tidak ada.
