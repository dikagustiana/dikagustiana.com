# CATATAN PENYUSUN KUNCI: PRD-06 (REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-06, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan (`masukan/anggota.csv`, `isian.csv`, `saldo_awal.csv`, `tb_awal.csv`, `periode.csv`, dibaca apa adanya dan **tidak diubah**), serta contoh yang diizinkan (`PRD-07/KEBIJAKAN.md`, `PRD-07/CATATAN-PENYUSUN.md`, `skenario_prd07/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_prd06/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`; `hitung.py` membaca masukan langsung dari CSV). Semua angka REKAAN.

## A. Pengakuan soal independensi

1. Tidak dibuka, dibaca, atau dijalankan: `registry-*.csv`, folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, `hasil.csv`, `TEMUAN-KEBIJAKAN.md`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, `tulis_masukan.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. Yang perlu diakui:
   - Satu perintah `wc -l` atas `PRD-07/*.md` dan `PRD-07/*.csv` ikut menghitung baris `PRD-07/SELISIH.md`, `PRD-07/MUTASI.csv`, `PRD-07/banding.csv`, dan `PRD-07/banding_rinci.csv`. Yang tampil hanya jumlah baris; isinya tidak ditampilkan dan tidak dibaca.
   - Satu `ls` atas `backtest/PRD-06/masukan/` dan `skenario_prd06/` memperlihatkan nama berkas `tulis_masukan.py`. Berkas itu tidak dibuka.
3. BP-SKEMA tidak dibaca (berada di `kerja/`). Semua tafsiran berasal dari KEBIJAKAN PRD-06 saja.
4. Lapis umum disalin dari `skenario_prd07/hitung.py`, lalu disesuaikan sesudah membandingkan setiap butir K-01..K-09 dan K-40..K-104 PRD-06 dengan PRD-07 kalimat per kalimat (diff otomatis atas teks kebijakan). Perubahan yang diterapkan:
   - saldo PPN dan utang PPh bertanda seluruhnya masuk liabilitas modal kerja (K-82†, K-84†, K-95†, K-96†);
   - saldo pajak tangguhan bertanda masuk jumlah aset (K-85†, K-102†);
   - akrual tidak memuat pembelian DOC dan pullet (K-66†).

   Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

**Engine (B–E)**

1. **K-21, bulan dengan ekor masuk.** Dipakai harfiah: seluruh flok memakai angka ekor masuk.
   - `flok layer pengganti`, Februari: umur = 129 + 28 × 0,5 = 143 hari; bobot = 1,45 + 0,01 × 28 × 0,5 = 1,59 kg. Bobot lama (1,31 kg) dibuang, padahal flok berisi 6.435 ekor lama dan 1.497 ekor baru.
   - Flok broiler: umur saat masuk kosong berarti 0, sehingga umur = hari × porsi bulan (29,45 / 28 / 29,45).
   - Terpengaruh: `BOBOT`, `UMUR`, `PANEN_KG`, `PDPT_AFKIR`, sisa hari produksi dan amortisasi pengganti, serta `ADJ_NW` dan `UBAH_NW` broiler mandiri.
2. **K-20, porsi bulan.** Dikalikan ke mutasi bersih (masuk bruto − mati, termasuk mati saat tiba, − culling − panen).
3. **K-22.** Butir = ekor-hari terisi × fase produksi × HDP; kg = butir × berat (g) ÷ 1.000. HDP dikalikan ke ekor produktif. Label DAFTAR-INPUT "per ekor hidup" bertentangan dengan kebijakan; yang dipakai kebijakan.
4. **K-24.** Pemakaian per ekor-hari dihitung per bulan karena isian pakan berbeda antarbulan. Contohnya pengganti di Maret: pakan pullet 30 g + pakan layer 75 g.
5. **K-25, dosis per ekor masuk.** Dikalikan ke ekor masuk **bruto**: vaksin dan obat broiler, serta vaksin pullet Februari.
6. **K-26.** Stok target memakai pemakaian bulan berikut × hari stok bulan itu ÷ hari kalender bulan itu; Maret memakai pemakaian Maret sendiri. Batas nol unit dibeli tidak pernah mengikat.
7. **K-23.** Kapasitas kandang pullet tetap masuk pembagi utilisasi di Maret walau kandang itu kosong. Flok kemitraan tidak masuk pembilang. Faktor serap: 1 / 0,952381 / 1.
8. **K-23a, K-52.** Jam kurang dihitung per kandang memakai hari kerja (26 / 24 / 26). Hanya kandang broiler yang kurang (Januari 170,1 jam, Maret 177,4 jam).
   - Borongan: kandang pullet 15 dan kandang broiler 25 per ekor-hari; kandang layer kosong.
   - Di Maret ekor-hari pengganti ada di kandang layer, sehingga tidak dibayar borongan.
   - Upah harian dan borongan masuk biaya SDM LANGSUNG dan dasar utang gaji, tetapi tidak menambah dasar BPJS, THR, atau bonus.
9. **K-29, pool 3.** Memuat penyusutan kandang dan instalasi (17,5 juta per bulan), mesin grading baru (4 juta, mulai Februari), dan aset hak guna lahan kandang (PV ÷ 24, mulai Februari). Basis luas: flok kemitraan tanpa luas, jadi tidak mendapat bagian pool 3 dan pool 5.
10. **K-29a.** Tarif × ekor-hari **semua** flok (termasuk kemitraan) × indeks inflasi. Bagian ini dibagi ke flok menurut ekor-hari; tarif sanitasi kosong di Februari berarti nol.
11. **K-31.** Beban menganggur mencakup bagian tetap kesembilan pool, termasuk SDM dan penyusutan. Hanya Februari yang tidak nol: 5.073.650.
12. **K-32, pool 8.** Basis = telur kg + bobot hidup dipanen.
    - Pengganti di Januari basisnya nol, jadi tidak mendapat bagian.
    - Kemitraan mendapat bagian pool 8 lewat panennya.
13. **K-33.** Upah langsung = seluruh biaya SDM LANGSUNG × porsi bersama (1) × jam orang flok ÷ jam orang semua flok, termasuk kemitraan.
14. **K-34.** Porsi kapitalisasi kosong pada layer berjalan berarti 0, sehingga seluruh biaya flok menjadi biaya telur.
15. **K-35, butir 5–7.**
    - Sisa hari produksi memakai umur akhir bulan itu.
    - Porsi amortisasi memakai porsi fase produksi isian, bukan rasio ekor-hari.
    - Pengganti mulai diamortisasi di Februari (fase 10%), atas dasar biaya tersedia setelah dikurangi kematian. Dasar itu termasuk biaya pullet baru.
    - Batas bawah sisa hari tidak pernah mengikat.
16. **K-35a.** Saldo awal penyesuaian broiler mandiri adalah 24.000.000 (dari masukan); rumus atas saldo pembuka akan memberi angka lain. Selisihnya masuk keuntungan nilai wajar Januari.
    - "Dilepas saat panen" positif di ketiga bulan.
    - Kerugian nilai wajar Februari (−23.349.785) timbul karena bobot akhir Februari lebih rendah (porsi bulan 1, hari 28).
17. **K-35b.** Utang plasma = biaya kemitraan bulan itu × 14 ÷ hari. Kas dibayar = biaya − kenaikan utang.
18. **K-36a.** Biaya telur pengganti di Januari nol (kapitalisasi 100%, tanpa amortisasi). Bauran grade pengganti tetap tidak menimbulkan kg atau biaya di Januari.
19. **K-36b.** Produk ayam tanpa hari stok tidak disimpan. Susut dihitung atas stok awal. Batas nol volume jual tidak pernah mengikat.
20. **K-14.** Penjualan ekor culling dihitung untuk keempat flok dengan bobot akhir bulan itu, lalu diterima tunai berikut PPN 11% penuh.
21. **K-11.** Harga grade dipakai apa adanya. Semua sel produk × kanal yang berporsi punya harga.

**Lapis umum (A, F–N)**

22. **K-65.** Saldo pembuka dibayar di muka (6 juta) diamortisasi 1/12 per bulan (`L1.12.SISA_MASA_AWAL` kosong; masa manfaat isian 12). Pembayaran Januari 12 juta diamortisasi 1 juta per bulan.
23. **K-62, K-63.**
    - Nilai sisa kosong berarti nol.
    - Kendaraan lama dijual Maret: tidak disusutkan di Maret. Buku per akhir Februari = 240 − 100 = 140 juta; laba 10 juta.
    - Mesin grading disusutkan (400 − 16) ÷ 96 = 4 juta mulai Februari.
24. **K-81, K-91, K-92.** Porsi PPN masukan dapat dikreditkan = 0, sehingga PPN masukan nol dan faktor utang = 1. Belanja modal dibayar tunai tanpa tambahan PPN (faktor 1 + 11% × 0).
25. **K-80, K-82.** PPN keluaran hanya dari culling. Saldo PPN awal 2.000.000 kurang bayar disetor di Januari; tiap bulan setoran = saldo bulan lalu. Saldo PPN tidak pernah negatif, jadi perlakuan bertanda tidak teruji.
26. **K-83.** Koreksi fiskal 2 juta per bulan, kumulatif; rugi fiskal awal kosong. Utang PPh selalu positif.
27. **K-85.** Pajak tangguhan 10 / 12 / 9 juta, sehingga bebannya 0 / −2 juta / 3 juta. Saldo selalu positif.
28. **K-45.** Biaya bersama 10 juta × 30% = 3 juta: tunai, tanpa PPN, tidak masuk akrual dan utang lain. Akun TB-nya `JASA_MANAJEMEN` (tebakan, mengikuti PRD-07).
29. **K-71.** Revolver 200 juta dilunasi penuh di Januari; Februari dan Maret tidak bergerak (kas di atas minimum, saldo nol).
30. **K-103.** Pengukuran kembali imbalan kerja (6 juta, Maret) dikurangkan di arus kas operasi; terbukti lewat uji kas metode langsung.

**Baris AKUN (pola PRD-07)**

31. **Tanda.** Debit positif, kredit negatif. Akun neraca berisi saldo akhir; akun laba rugi berisi kumulatif sejak Januari.
32. **Akun laba rugi.** Diisi menurut sifat:
    - SDM, pool 4–9 (`OVH_T_*` = dasar + bertarif), `PENY`, `PENY_ROU`, dan `GA_*`. `GA_*` hanya untuk enam pos yang diisi.
    - Juga menurut fungsi: `HPP`, `IDLE`, `BEBAN_DEPLESI`, `SUSUT_PERS`.

    Karena itu jumlah semua baris `AKUN:` tidak nol (biaya farm dikapitalisasi). Yang diuji nol adalah akun neraca + laba rugi menurut pos laporan − saldo laba awal + dividen.
33. **Akun pajak.**
    - `UTANG_PPN` = saldo awal + keluaran kumulatif − setoran kumulatif.
    - `PPN_MASUK` = masukan kumulatif (nol).
    - `UTANG_PPH` = saldo awal + beban pajak kini kumulatif.
    - `PPH25` = angsuran kumulatif.
34. **Akun yang tidak ditulis.** `AKUN:SALDO_LABA` dan `AKUN:VARIANS` (nol) tidak ditulis. `PDPT_SAMPINGAN` ditulis = penjualan ekor culling (kredit).

**Berkas**

35. `kunci_rinci.csv`:
    - `L2.E4.PDPT_NETO` ditulis untuk semua 24 sel produk × kanal; sel tanpa porsi bernilai nol.
    - `PAKAI` = pemakaian rencana sesudah selisih pakai.
    - `HASIL_KG` = telur dalam kg.
    - `HPP_KG` = biaya rata-rata tertimbang bulan itu.
    - `UPAH_VARIABEL` dihitung sesudah indeks upah.
    - `IDLE` sudah termasuk pool tanpa basis (nol di sini).
36. Pembulatan `kunci.csv`: setengah menjauhi nol, hanya saat menulis.

## C. Syarat bagian P

Menurut tambahan mandor, bagian P tidak lagi memuat "syarat skenario", dan butir syarat di kartu tidak berlaku bagi penyusun kunci. Yang diperiksa adalah pembagi P(b), dan semuanya terbukti tidak nol tiap bulan:
- harga rata-rata tiap bahan;
- biaya per ekor tiap flok;
- biaya per kg tiap produk;
- jam orang semua flok;
- utilisasi normal;
- basis tiap pool.

Pernyataan P(b) tentang pool 8 pengganti di Januari dan kandang pullet kosong di Maret cocok dengan hitungan.

## D. Belum selesai atau tidak teruji oleh masukan ini

1. Tidak ada pos yang dilewati: semua 41 pos POS-LAPORAN dan 40 id POS-RINCI terhitung.
2. Saldo PPN, utang PPh, dan pajak tangguhan negatif tidak teruji, sehingga perlakuan bertanda K-95†/K-96†/K-102† hanya teruji di sisi positif.
3. Tidak pernah mengikat atau tidak terjadi:
   - plafon rekening koran dan penarikan revolver;
   - batas nol unit dibeli dan volume jual;
   - batas bawah sisa hari produksi;
   - pool tanpa basis.
4. Tidak teruji: valas, input skenario L1.17, rugi fiskal awal, PPh 29, derivatif, kas dibatasi, dana talangan, kanal internal (K-17), bonus dibayar (bulan 12), jumlah orang khusus, susut pengolahan, dan varians (bulan BP).
5. `KUNCI.md` dibangkitkan dari pecahan yang sama dengan `kunci.csv`, jadi bukan hitungan kedua. Pemeriksaan yang terpisah adalah:
   - 292 identitas (`hitung.py: periksa`), termasuk kas metode langsung dan biaya farm menurut sifat = biaya flok + menganggur;
   - neraca saldo menurut fungsi di `tulis.py`.
6. Baris `AKUN:` laba rugi adalah usulan penyajian (lihat B-32). Selisih di baris itu dibaca sebagai beda penyajian lebih dulu.

## Revisi 11

- Perubahan: satu akun TB baru, `AKUN:BIAYA_DISERAP`. K-34 hanya berubah kalimat; hitungan lain tidak disentuh.
- Isi: upah langsung per flok (K-33) + overhead per flok (K-32, termasuk K-29a), keempat flok termasuk kemitraan. Ditulis negatif, kumulatif sejak Januari. Diuji lewat jalan kedua (bagian O, butir Pemeriksaan): SDM LANGSUNG + sembilan pool + bagian mengikuti kegiatan − menganggur. Selisih nol tepat tiap bulan.
- B-32 dan D-6 (jumlah semua baris `AKUN:` tidak nol; baris laba rugi hanya usulan penyajian) tidak berlaku lagi untuk jumlahnya: kini diuji dengan hubungan di bawah.

| Bulan | `AKUN:BIAYA_DISERAP` | Jumlah akun neraca | Jumlah akun laba rugi | Minus laba bersih kumulatif | Saldo `IDLE` |
|---|---|---|---|---|---|
| 2027-01 | -290.388.582 | 0 | -131.257.778 | -131.257.779 | 0 |
| 2027-02 | -557.674.732 | 0 | -133.037.824 | -138.111.474 | 5.073.650 |
| 2027-03 | -859.126.535 | 0 | -357.074.202 | -362.147.852 | 5.073.650 |

- Kontrol TB lulus tepat (pecahan penuh) di `tulis.py`: akun neraca berjumlah nol; akun laba rugi = minus laba bersih kumulatif + `IDLE`. `SALDO_LABA` tetap tidak ditulis di `kunci.csv`; di kontrol neraca nilainya diambil dari pos `L1.13.SALDO_LABA`. Akun lain di `AKUN-TB.csv` yang tidak ditulis bernilai nol; bila tidak, kontrol ini gagal.
- Bukti tidak ada yang ikut berubah: dibanding salinan lama (`/home/claude/skenario_prd06/kunci/lama10/`), `kunci.csv` hanya bertambah tiga baris itu, dan `kunci_rinci.csv` sama byte demi byte.
- Tafsiran baru yang berisiko: tidak ada. Masukan tidak diubah. Tidak ada berkas terlarang yang dibuka. Yang perlu diakui: `ls` atas folder paket memperlihatkan nama (bukan isi) berkas terlarang, dan bagian penulis kebijakan di `tugas/TAMBAHAN-KUNCI-G.md` ikut terbaca (aturan kerja umum, tanpa rumus atau angka).
