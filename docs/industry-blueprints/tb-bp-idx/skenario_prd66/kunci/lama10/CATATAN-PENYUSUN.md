# CATATAN PENYUSUN KUNCI PRD-66

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd66/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`), dijalankan dengan `python3 -I`.
Bahan yang dibaca: `KONTRAK.md`, `PRD-66/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-66/masukan/*.csv` (tidak diubah), dan sebagai pola `skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py` serta `skenario_ops31/` (hanya baris yang memuat `AKUN`). Tidak ada berkas terlarang yang dibuka.

## 1. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **PPN hasil tembakau dan arus kas (K-16a, K-90, K-103).** PPN keluaran dihitung dari HJE, sedangkan piutang hanya memuat PPN umum atas pendapatan neto. Selisih PPN (Jan 19.866.984; Feb 27.723.395; Mar 21.138.184) menaikkan saldo PPN tanpa lawan di piutang atau beban. Dengan arus kas tidak langsung K-103 apa adanya, kenaikan saldo PPN itu menjadi kas masuk operasi. Kunci mengikuti K-103 harfiah. Pemeriksaan kas metode langsung hanya cocok bila suku ini ditambahkan sebagai "kas masuk"; secara ekonomi itu PPN yang dipungut dari pembeli tetapi tidak ditagih. Terpengaruh: AK_OPERASI, KAS, TOTAL_ASET, dan semua pos turunan kas.
2. **Energi proses di dasar PPN masukan, utang lain-lain, dan akrual (K-81, K-92, K-66 lawan K-38).** K-38 mendefinisikan overhead pabrik tunai = pool 4–10 + energi proses, sedangkan K-81 menulis "overhead pabrik tunai (K-38: pool 4–10 ...) + energi proses". Energi dihitung **sekali**. Terpengaruh: DASAR_BELI_LAIN, PPN_MASUKAN, UTANG_LAIN, AKRUAL, SALDO_PPN, kas.
3. **PERS_JADI di TB.** `tb_awal.csv` memasukkan cukai melekat ke PERS_JADI (467.250.000 + 1.950.425.000 = 2.417.675.000). Baris AKUN:PERS_JADI = barang jadi tanpa cukai + cukai melekat; K18_PERS_PITA = saldo pita; PENYISIHAN_PERS = − cadangan NRV.
4. **AKUN:SALDO_LABA tidak ditulis.** Dengan akun laba rugi kumulatif terpisah di TB, saldo laba TB bisa berarti saldo awal − dividen atau saldo SALDO_LABA termasuk laba berjalan (KONTRAK butir 9). Pos L1.13.SALDO_LABA (termasuk laba) tetap ada di kunci.
5. **UTANG_PPN dan UTANG_PPH bruto.** Mengikuti KONTRAK butir 9 dan pola PRD-03: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(saldo awal + beban pajak kini kumulatif), PPH25 = PPh 25 kumulatif.
6. **Jam mesin per pak berdesimal panjang** (mis. 0,000153846154; 0,000333333333) dipakai persis seperti tertulis di isian, bukan dibulatkan ke 1/6.500 atau 1/3.000. Pengaruhnya kecil sekali pada jam mesin, utilisasi, alokasi, dan bagian mengikuti kegiatan.
7. **Shift tambahan Februari.** Kekurangan jam kemas 28,21 ÷ 126 jam per shift, dibulatkan ke atas = 1 shift; biaya 60 jt × 1,06 = 63,6 jt. Maret utilisasi kemas 0,958, jadi tidak ada shift. Baris BIAYA_SHIFT dan SHIFT_AKTIF stasiun tanpa shift cadangan ditulis 0.
8. **Upah borongan ke produk mesin (K-33 bagian 1).** Diikuti harfiah: tarif stasiun rata-rata tertimbang (Jan 219,87; Feb 211,18; Mar 209,79 per pak) dikalikan unit keluar linting tiap produk, jadi kretek mesin dan rokok putih juga menerima upah borongan.
9. **Amortisasi saldo pembuka prepaid (K-65).** 20 jt ÷ masa manfaat 12 = 1.666.666,67 per bulan (sisa masa kosong), ditambah 48 jt ÷ 12 = 4 jt mulai Januari.
10. **Tanda AKUN:LAIN_LAIN.** Input L1.15.LAIN_LAIN 3 jt (Februari) dianggap pendapatan, jadi dicatat kredit (−3.000.000, kumulatif sejak Februari).
11. **Rata pungutan melekat rokok putih (K-35b, K-35e).** Pita terpakai hanya 80% produksi (20% dilunasi saat keluar), jadi rata melekat sekitar 10.733/pak; dasar NRV = biaya per pak + rata melekat itu (tanpa cukai keluar), sehingga timbul cadangan NRV rokok putih. Kretek mesin dan lintingan tangan tidak butuh cadangan.
12. **Pengukuran kembali imbalan kerja (K-103).** Arah penyesuaian (− ukur ulang di operasi) ditafsirkan; inputnya kosong sehingga tidak berpengaruh.
13. **Akun laba rugi OVH_*.** OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN = bagian dasar + bagian mengikuti kegiatan; pool 1–3 tidak punya akun OVH (biayanya di akun SDM, PENY, PENY_ROU). Akun GA_* ditulis untuk 14 jenis (11 bernilai nol).

## 2. Syarat P
Menurut tambahan mandor, bagian "hasilkan masukan" dan "syarat skenario" tidak berlaku. Bagian P PRD-66 tidak memuat syarat skenario bernomor. Pembagi yang wajib tidak nol (utilisasi normal, jumlah jam orang, hasil kali 1 − reject, tarif PPN umum) memang tidak nol di masukan.

## 3. Pemeriksaan sendiri (semua lulus, diuji di `tulis.py`)
- `tb_awal.csv` berjumlah nol dan selaras pos per pos dengan `saldo_awal.csv`; neraca pembuka seimbang.
- Aset = liabilitas + ekuitas tiap bulan (selisih 0). Kas akhir = kas awal + arus kas bersih. Kas metode langsung = kas tidak langsung, dengan suku PPN hasil tembakau di butir 1.
- Mutasi bahan, barang jadi, pita, dan cukai melekat menutup (saldo = unit × rata-rata). Pool habis teralokasi + beban menganggur = jumlah pool; bagian mengikuti kegiatan habis teralokasi; upah langsung produk = biaya SDM LANGSUNG.
- Semua id isian ada di DAFTAR-INPUT; id saldo_awal ada di POS-SALDO; pos kunci.csv ada di POS-LAPORAN atau `AKUN:` dari AKUN-TB; id kunci_rinci.csv sama dengan POS-RINCI.

## 4. Pos yang dilewati dan yang belum selesai
- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Tidak diberi baris AKUN: SALDO_LABA (butir 4), akun memo (ELIMINASI, MAP), akun neraca blok yang netral (K18_PROVISI_GARANSI, K20_*, K3_UTANG_ROYALTI, PIUTANG_TALANGAN, UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN; semuanya nol).
- Cabang yang tidak teruji oleh masukan ini: penarikan dan pelunasan rekening koran (kas selalu di atas minimum), beban kapasitas menganggur Februari–Maret (faktor serap 1), pelepasan aset, skenario, valas, kanal internal, rework, harga USD, stasiun JAM.
