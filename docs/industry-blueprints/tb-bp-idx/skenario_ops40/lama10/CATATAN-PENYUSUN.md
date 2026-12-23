# CATATAN PENYUSUN: skenario dan kunci OPS-40 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-40, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh PRD-01 (masukan, kebijakan, kunci, catatan, skrip hitung tangan) serta `skenario_prd03/tulis.py`. Skrip: `/home/claude/skenario_ops40/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Pengakuan soal independensi

1. Tidak ada berkas `registry-*.csv`, isi folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, folder `keluaran*`, `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, atau `banding_rinci.py` yang dibuka, dicari, atau dijalankan. Tidak ada mesin hitung yang dijalankan selain skrip saya sendiri.
2. Satu perintah `ls /home/claude/backtest/OPS-40/` memperlihatkan **nama** folder `paket` dan `tertutup` (hanya nama, isinya tidak dilihat).
3. BP-SKEMA §1–§3 disebut kebijakan sebagai bacaan pendamping, tetapi berada di folder terlarang, jadi tidak dibaca. Semua tafsiran di bawah murni dari teks kebijakan.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Tanda baris `AKUN:` di `kunci.csv`.** Dipakai debit positif dan kredit negatif, sama dengan `tb_awal.csv` (KONTRAK butir 4) dan dengan kunci PRD-01 dan PRD-03 yang sudah teruji (di sana utang dan penjualan negatif, potongan dan klaim positif). Instruksi tugas menyebut "saldo normal positif". Bila yang dimaksud benar-benar saldo normal positif untuk semua akun, akun liabilitas, ekuitas, pendapatan, dan `CKPN`/`AKUM` perlu dibalik tandanya; nilainya tidak berubah. Terpengaruh: semua 171 baris `AKUN:`.
2. **Pemetaan akun TB laba rugi (KONTRAK butir 9).** Kebijakan tidak menyebut akun mana menampung apa. Anggapan: `PENJUALAN` = pendapatan kotor penyimpanan; `POTONGAN`, `KLAIM` = pengurangnya; `K5_PDPT_LAYANAN` = pendapatan empat lini layanan; `HPP` = beban pokok semua tipe + semua lini layanan (tanpa menganggur); `IDLE` = beban kapasitas menganggur; `JASA_MANAJEMEN` = alokasi biaya bersama; `LABA_JUAL_ASET` = laba pelepasan (kredit). Akun menurut sifat yang sebagian masuk beban pokok (`GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*`, `PENY`, `PENY_ROU`, `ENERGI`, `K5_OPS_*`) **tidak ditulis**, karena tidak jelas apakah mesin membukukan menurut sifat atau lewat `HPP`. `LAIN_LAIN` juga tidak ditulis (lihat butir 12). `SALDO_LABA` tidak ditulis (pola PRD-01). Selisih di baris `AKUN:HPP` perlu dibaca sebagai beda penyajian lebih dulu.
3. **Akun PPN dan PPh.** Pola PRD-01: `UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif); `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = −(saldo awal + beban pajak kini kumulatif − pelunasan PPh 29 kumulatif); `PPH25` = angsuran kumulatif. `UM_JUAL` menampung saldo pendapatan diterima di muka (POS-SALDO: `L2.E5.SALDO_MUKA` berakun "Uang muka pelanggan"); `K5_JAMINAN` uang jaminan; `K5_ASET_KONTRAK` aset kontrak.
4. **K-18, masa pembayaran di muka.** "Masa yang berlaku pada bulan penerimaan" diisi sebagai `L2.E5.MASA_MUKA` per pelanggan dengan periode `*` (3 bulan untuk pelanggan dedicated, 2 bulan untuk pelanggan kontrak). Penerimaan Maret bermasa 2 hanya diperhitungkan satu kali dalam horizon (Maret). Terpengaruh: `DIAKUI_MUKA`, `SALDO_MUKA`, piutang, PPN keluaran.
5. **K-18 dan K-80, kas atas pembayaran di muka.** PPN keluaran dihitung atas penerimaan di muka, sedangkan saldo liabilitasnya bertambah sebesar penerimaan tanpa PPN. Akibat aritmetika arus kas tidak langsung: kas masuk bulan penerimaan = penerimaan + PPN-nya. Saya tidak menambah atau mengurangi apa pun; ini hanya dicatat. Terpengaruh: arus kas operasi Januari dan Maret.
6. **K-19a, aset kontrak.** Diikuti apa adanya: saldo dihitung ulang tiap bulan dan tidak mengurangi piutang. Artinya bagian pendapatan itu tercatat di piutang dan di aset kontrak sekaligus, dan kenaikan aset kontrak mengurangi arus kas operasi. Saldo pembuka aset kontrak adalah angka rekaan (tidak diturunkan dari rumus hari). Terpengaruh: `ASET_KONTRAK`, `MK_ASET`, `AK_OPERASI`, kas.
7. **K-21 dan K-22, kombinasi tipe × pelanggan tanpa permintaan.** Terjual, minimum, ditagih, dan pendapatannya nol; di `kunci_rinci.csv` tetap ditulis sebagai baris bernilai 0 (9 kombinasi per bulan).
8. **K-22, minimum pada bulan pro rata.** Di Februari posisi dingin terjual = kapasitas dan tidak ada minimum di tipe itu, jadi ditagih = kapasitas (tidak melebihi). Kasus "minimum melebihi bagian pro rata" tidak diuji.
9. **K-10, tarif efektif.** Sewa area dibagi hari kalender (31 di Maret) walaupun hari jual area dedicated Maret 30; minimum ditagih memakai hari jual (300 × 30). Tarif efektif hanya dihitung untuk kombinasi yang punya tarif.
10. **K-23, volume layanan per pelanggan.** = jumlah atas tipe (terjual tipe × pelanggan × intensitas tipe). Intensitas blasting posisi dingin nol karena porsi blast dikosongkan.
11. **K-52, borongan layanan.** Dihitung atas **seluruh** volume lini yang tarifnya diisi (handling masuk dan blasting), termasuk volume yang berasal dari tipe berbasis JAM dan BULANAN, sesuai kalimat "apa pun basis upah tipe". Jadi palet masuk posisi dingin dibayar jam orang (harian) **dan** borongan handling masuk. Terpengaruh: `UPAH_VARIABEL`, `UPAH_T`, utang gaji.
12. **K-19 dan K-100, uang jaminan dipotong.** Masuk `L1.15.LAIN` sebagai pendapatan, tanpa PPN, dan mengurangi saldo uang jaminan; netto kasnya nol. Akun TB penampung pendapatannya tidak disebut, jadi `AKUN:LAIN_LAIN` tidak ditulis.
13. **K-29 dan K-30, pool SEMI.** Porsi variabel diisi untuk pool 1 (20%), 4 (50%), 5 (40%), 6 (30%). Pool 3 berisi penyusutan aset tetap PABRIK ditambah penyusutan hak guna forklift (tujuan PABRIK).
14. **K-31, cakupan beban menganggur.** Bagian tetap kesepuluh pool (termasuk SDM tidak langsung, staf operasi, penyusutan) × (1 − faktor serap). Upah langsung, energi langsung, bahan, dan bagian mengikuti kegiatan tidak terkena.
15. **K-29a.** Bagian mengikuti kegiatan pool listrik dibagi menurut jam alat tipe, pool air menurut palet-hari terjual tipe. Keduanya ikut dasar akrual (K-66), dasar PPN masukan, dan utang lain-lain ("jumlah inilah yang dibayar").
16. **K-66, dasar akrual.** Hanya beban umum tunai + pool 4–10 tunai + energi langsung. Pengiriman, promosi, listing, dan beban penjualan khusus tidak diakru.
17. **K-57 dan K-103, pengukuran kembali imbalan kerja.** "Penyesuaian pengukuran kembali" ditafsirkan sebagai **pengurang** sebesar kerugian pengukuran kembali (sama dengan + OCI), supaya kenaikan liabilitas imbalan kerja yang nonkas tidak menjadi kas. Terpengaruh: `AK_OPERASI` Maret (beda Rp10 jt bila tandanya dibalik, Rp5 jt bila penyesuaian diabaikan). `L1.13.OCI_UKUR_ULANG` = −5.000.000; `AKUN:AKUM_OCI` = +5.000.000 (debit).
18. **K-85, pajak tangguhan.** Saldo akhir diisi tiap bulan (bila satu bulan kosong saldo dianggap nol). Saldo pembuka dari `saldo_awal.csv`. Beban = saldo lalu − saldo ini (Februari manfaat 1,5 jt; Maret beban 0,5 jt).
19. **K-84, PPh 29.** Pelunasan Maret mengurangi `L1.13.UTANG_PPH` bersama PPh 25. Saldo pembuka utang PPh Rp15 jt.
20. **K-45, biaya bersama.** `L1.18.BIAYA_BERSAMA` diisi per bulan dan `L1.18.PORSI_ENTITAS` 25%, tanpa anggota dimensi entitas `e` (kedua baris berdimensi `-`). Dibayar tunai, tanpa PPN, tanpa akrual.
21. **K-65, saldo pembuka biaya dibayar di muka.** Diamortisasi selama `MASA_MANFAAT` (12 bulan) mulai Januari; `L1.12.SISA_MASA_AWAL` dikosongkan.
22. **K-07 dan K-53.** Kenaikan upah diisi di Februari (bukan Januari), jadi indeks upah Januari 1. Saldo pembuka utang THR = 9/12 × upah lama; bonus pembuka nol. THR Maret membayar seluruh saldo + akrual Maret.
23. **K-26, bulan terakhir.** Target stok Maret memakai pemakaian Maret sendiri (K-03).
24. **K-23a, pembanding kapasitas.** `L2.E5.HC_HARIAN` diisi 30 supaya di atas kebutuhan operator (21,3 / 25,0 / 17,7 orang). Kebijakan menyebutnya memo; bila mesin memakainya untuk hal lain, hasil bisa berbeda.
25. **Saldo pembuka aset tetap dan basis upah.** Ditulis dua kali seperti PRD-01: aset di `isian.csv` (`L1.11.HARGA_AWAL`, `L1.11.AKUM_AWAL`) dan di `saldo_awal.csv` (`L1.11.HARGA`, `L1.11.AKUM`); basis upah sebagai atribut anggota tipe dan baris `L2.E5.BASIS_UPAH`.
26. **K-90, saldo pembuka.** Piutang, utang, akrual, utang gaji pembuka adalah angka rekaan, tidak diturunkan dari rumus hari; perubahan Januari dihitung dari saldo pembuka itu (K-02).
27. **`L2.E5.IF_HPP` dan `L2.E5.OVH_T`.** `IF_HPP` = beban pokok penjualan total termasuk menganggur (= `L1.15.HPP`). `OVH_T` = alokasi pool + bagian mengikuti kegiatan. `UPAH_VARIABEL` = upah harian + borongan tipe + borongan layanan. `JAM_MESIN_T` = jam alat tipe.

## C. Syarat skenario bagian P

Semua syarat 1–11 terpenuhi (angka bukti di laporan dan di `KUNCI.md`). Tidak ada yang gagal dipenuhi.

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Rekening koran tidak menyentuh plafon; kas minimum mengikat hanya di Maret.
2. Tarif pool 6 kosong (diminta syarat 5), jadi `POOL_PEML_ALAT_GERAK` selalu 0.
3. Tidak teruji: uang muka pelanggan dan pemasok lapis umum (K-93), valas, input skenario L1.17, rugi fiskal awal, derivatif, kas dibatasi, setoran modal, PPh final, semua blok K-17, sel lain `RESEP_UNIT`/`RESEP_LAYANAN`/`ENERGI_UNIT` yang boleh diisi langsung (semua kosong), harga USD.
4. Minimum charge dan pro rata tidak pernah bertemu di tipe dan bulan yang sama (B-8). Jumlah ditagih tidak pernah melebihi kapasitas.
5. Tidak ada bulan AKTUAL; varians dan pembanding aktual lapis khusus tidak teruji. Pos memo bagian O tidak masuk kunci.
6. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua yang terpisah. Pemeriksaan silang yang terpisah hanya identitas di bagian 7 `KUNCI.md` (neraca, kas metode langsung, mutasi saldo, alokasi habis).
