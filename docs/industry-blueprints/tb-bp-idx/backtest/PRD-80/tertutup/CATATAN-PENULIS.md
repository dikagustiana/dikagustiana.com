# CATATAN PENULIS KEBIJAKAN PRD-80 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir, 21 Des 2026. Registry, paket, mesin, `alat/`, dan `masukan/` tidak diubah; mesin tidak dijalankan. Keluaran mesin pembanding: `/tmp/s7/f/PRD-80/` (hasil.csv, tb_akhir.csv) yang dibuat mandor dengan registry dan masukan terkini.

## Berkas
- `KEBIJAKAN.md` (633 baris, 90 K-nn, 29 bertanda †) disusun oleh `bangun_kebijakan.py` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md`. Lapis umum mengikuti PRD-14 (registry L1/E3/IF identik dengan PRD-01, PRD-14, PRD-57), ditambah butir aset dan provisi engine dari PRD-57.
- `POS-RINCI.csv` (40 pos) dari `bangun_pos_rinci.py`; `MUTASI.csv` (24 mutasi) dari `tulis_mutasi.py`.
- `hitung_tangan.py` = gabungan `bagian/a_kepala.py … f_banding.py`. Lapis umum disalin dari kunci PRD-14 (cocok penuh), engine dan lapis khusus ditulis menurut bagian B–E. Tidak membaca registry.
- `periksa_penulis.py`: id di kebijakan, POS-RINCI lawan registry, MUTASI terpasang dan terbaca parser.

## Hasil hitung tangan lawan mesin
`python3 -I hitung_tangan.py` (toleransi 0,001 mutlak atau 1e-9 relatif):
- POS-LAPORAN: 123 dari 123 (41 pos × 3 bulan);
- akun TB: 300 dari 300 (akun laba rugi kumulatif + akun neraca, 100 akun × 3 bulan; akun lain di tb_akhir nol);
- POS-RINCI: 501 dari 501 sel (40 pos × indeks × 3 bulan);
- sel engine dan lapis khusus lain yang ikut dihitung: 1.194 dari 1.194.
Tidak ada selisih yang perlu dijelaskan. Kalimat kebijakan yang sempat menyimpang selama penulisan: tidak ada yang perlu dibetulkan sesudah perbandingan (hitung tangan cocok sejak pertama), tetapi satu rujukan id memo (upah variabel engine) dihapus dari K-33 karena bukan id isian/POS-RINCI.

## Keraguan atas rumus (kebijakan menggambarkan rumus apa adanya)
1. **Hari henti turnaround berlaku untuk ketiga unit.** `L3.PRD80.HENTI_TOTAL = HENTI_LAIN[s] + HARI_HENTI_TA / L1.1.HARI_KAL` tidak dibatasi ke unit proses utama, sehingga blending dan unit amonia-urea ikut kehilangan 10 hari di Februari. Kalau turnaround hanya untuk kilang, jam tersedia dua unit lain terlalu rendah (memengaruhi utilisasi, bukan laporan, karena penentu tetap unit utama).
2. **Harga gas bakar dalam USD tetap diindeks inflasi.** `HARGA_ENERGI[j=gas bakar] = HARGA_GAS_USD * KURS` lalu `L2.E3.ENERGI` mengalikan `IDX_INFL`. Perubahan harga terhitung dua kali (kurs bulan berjalan dan inflasi), sedangkan gas umpan (harga bahan) tidak diindeks.
3. **Volume jual dari umpan, produksi dari rencana stok, dan pemakaian umpan dari bobot nilai.** Volume jual produk kilang = `UMPAN_OLAH × HASIL_PCT`; produksi mengikuti jual + target stok; pemakaian umpan = `INPUT_UNIT × BOBOT_RSV × (1 − REWORK)`. Ketiganya tidak saling mengunci: Januari umpan diolah 94.510 ton tetapi umpan dipakai 89.399 ton. `RESEP_UMPAN = BOBOT_RSV` membuat ton umpan fisik per produk mengikuti nilai jual (berat 0,70 ton per ton masuk, ringan 1,10); total umpan benar hanya bila bauran produksi sama dengan bauran hasil. Juga `REWORK_PCT` **mengurangi** pemakaian umpan (bukan menambah unit masuk); arah ini perlu dipastikan pemilik.
4. **Klaim subsidi memakai biaya per unit bulan berjalan yang sudah dirata-rata dengan stok awal**, dan bagian subsidi ikut kena PPN (porsi kena PPN kanal pemerintah 1) serta satu DSO 60 hari (celah 4 CATATAN-PAKET). Koreksi verifikasi dibukukan sebagai klaim pelanggan, sehingga ikut mengurangi dasar PPN.
5. **Ambil-atau-bayar.** `GAS_DIAMBIL = PAKAI_M[gas umpan]` saja (gas bakar tidak memenuhi minimum; celah 3). Pembayaran ambil-atau-bayar dicatat sebagai belanja aset engine (`CAPEX_TOTAL`), sehingga masuk arus kas **investasi** dan dasar **PPN masukan** (`IF_DASAR_PPN_MASUKAN = IF_CAPEX_LAIN`), termasuk bagian yang langsung hangus; bagian hangus juga masuk `PENY_TOTAL` sehingga menaikkan EBITDA. `AMORT_TOP` membagi dengan `SISA_SUSULAN` tanpa penjaga (Februari diisi 190.000 walau pemakaian kosong).
6. Amortisasi katalis memakai `UMPAN_OLAH` (tanpa umpan jasa olah, padahal jasa olah memakai unit utama dan diberi bahan kimia), dan katalis lama tidak dihapus saat katalis baru dipasang Februari (CATATAN-PAKET menyebutnya bukan celah). `SISA_BULAN_TA` dan `KAP_KATALIS` harus diisi ulang tiap bulan dan tanpa penjaga.
7. **Pos memo yang tidak dibukukan:** penurunan nilai persediaan (`FSLI_14`, `PENURUNAN_NRV`) dan selisih kurs utang bahan (`FSLI_17`, porsi valas 60%) dihitung tetapi tidak masuk laporan karena `CAD_NRV_UNIT` dan porsi valas lapis umum kosong. Pembaca peta FSLI bisa mengira keduanya dibukukan.
8. `L2.E3.BOBOT_RSV` untuk jasa olah = 1 dan `BOBOT_UTAMA` jasa olah = 1, sedangkan rata-rata tertimbang produk kilang per ton masuk adalah Σ hasil × bobot ÷ 0,92 = 1; jadi konsisten, tetapi jam, gas bakar, dan listrik unit utama per ton jasa olah sama dengan rata-rata umpan sendiri.
9. Urutan tahap membuat urea melewati blending **sebelum** unit amonia-urea; rendemen hilir urea dihitung dari blending. Tidak memengaruhi angka (rendemen blending urea 1).
10. Dari CATATAN-PAKET (dirujuk saja): `CEK_UMPAN_TAGIHAN` membandingkan pemakaian dengan tagihan (celah 2), `CEK_MASSA_GABUNGAN` mengabaikan susut blending dan olah ulang (celah 5), pembagi tanpa penjaga di FSLI_5/6/9/11/12.

## Cabang tak teruji oleh masukan ini
- Shift tambahan (cadangan kosong), upah harian berbasis JAM dan borongan (ketiga unit BULANAN), tarif borongan per produk.
- Rekening koran: kas tidak pernah di bawah kas minimum, saldo nol; bunga revolver nol.
- PPh badan kurang bayar (saldo selalu negatif); PPN: kurang bayar (Januari, disetor Februari) dan lebih bayar (Februari–Maret) **keduanya teruji**.
- `SUBSIDI_TON` cabang `MAKS(0, …)` bernilai nol (biaya per unit × margin selalu di atas HET untuk tengah dan urea); cabang HET kosong teruji hanya pada pasangan tanpa volume.
- `BOBOT_RSV` dengan `S_RSV` nol; `PORSI_SUBSIDI_HARGA` dengan harga nol.
- `PROVISI_BULAN` cabang nol (estimasi nilai kini 150 M selalu di atas saldo); realisasi pembongkaran hanya Maret.
- `KURANG_GAS` positif hanya Februari; Januari dan Maret nol (kedua cabang teruji). Pemakaian hak saat `PAKAI_SUSULAN` kosong teruji (Februari).
- `VOL_PROD`, `BELI_UNIT`, `VOL_JUAL_IKUTAN` cabang `MAKS(0, …)` bernilai nol tidak terjadi; target stok ikutan nol (gas sisa, DIO kosong) teruji.
- Rendemen kosong di tahap yang dilalui (dianggap 1) tidak terjadi; tanda tidak lewat teruji (lima pasangan).
- Beban kapasitas menganggur dari pool tanpa basis tidak terjadi; faktor serap < 1 teruji (Februari); faktor serap terpotong 1 teruji (Januari, Maret).
- Refraksi, selisih pemakaian, harga bahan lokal + USD sekaligus teruji (umpan), cadangan NRV engine, royalti, kontrak, cukai, kemasan, kas dibatasi, talangan, uang muka, derivatif, porsi valas, pajak tangguhan, PPh final: netral.
- Pembayaran bonus (bulan 12) di luar horizon; THR dibayar Maret teruji.
- Skenario (K-08) seluruhnya kosong.

## Mutasi
24 mutasi di `MUTASI.csv`, semua pada engine dan lapis khusus, dipilih hanya bila suku yang diubah tidak nol pada masukan ini (alasan di komentar `tulis_mutasi.py`). Mesin tidak dijalankan, jadi "tertangkap" belum dibuktikan; menurut hitung tangan semua mengubah pos laporan, bukan hanya pos rinci. Yang paling mungkin hanya tertangkap kunci rinci bila efeknya kecil: `HENTI_TOTAL` (hanya Februari, lewat umpan dan jam), `FAKTOR_SERAP` tanpa batas satu (Januari dan Maret; beban kapasitas menganggur negatif sebagian terkapitalisasi), dan `IKUTAN_STASIUN` dari unit keluar (porsi ikutan kecil).

## Untuk dicatat ke memori (bukan dari memori)
- Registry L1/E3/IF PRD-80 identik dengan PRD-01, PRD-14, PRD-57 (cmp, 21 Des 2026).

## Revisi 11
Ditulis 22 Des 2026. Bahan: `kerja/REVISI-11.md` (R-a11, R-a12, R-a13) dan `kerja/REVISI-11b.md` (BIAYA_DISERAP). Bagian di atas ini adalah catatan sebelum revisi dan dibiarkan apa adanya. Registry, `paket/`, `masukan/`, mesin, dan kunci tidak diubah; mesin tidak dijalankan.

**Berkas.** Sebelum menyunting, rakitan `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN lama; perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`. Yang diubah: `bagian_BE.md`, `bagian_OP.md`, penggantian di `bangun_kebijakan.py`, `tulis_mutasi.py`, `hitung_tangan.py`; lalu KEBIJAKAN, `POS-RINCI.csv`, dan `MUTASI.csv` dibangun ulang. Potongan lama di `bagian/` TIDAK diperbarui; skrip yang berlaku hanya `hitung_tangan.py`.

**K-nn yang berubah.** Rumus: K-24, K-28 (dan K-07), K-39, K-39b (baru), K-81, K-95, K-101, K-103. Angka di kalimat: K-22, K-31. Kalimat: kepala, K-17, K-32, K-34, K-37, K-66. O.1, O.2 (akun BIAYA_DISERAP, K3_HAK_BAHAN, K3_BEBAN_HAK_BAHAN; isi K3_DEPLESI, K3_ASET_ENGINE; hubungan kontrol TB), O.3 (9 definisi), P(b).

**Hitung tangan lawan mesin sesudah revisi** (`python3 -I hitung_tangan.py`, pembanding `/tmp/s7/f/PRD-80`, toleransi 0,001 rupiah atau 1e-9 relatif):
- pos laporan 123 dari 123; akun TB 309 dari 309 (103 akun x 3 bulan); pos rinci 501 dari 501; sel engine dan lapis khusus lain 1.242 dari 1.242;
- skrip kini juga gagal bila ada pos laporan, sel pos rinci, atau akun bersaldo di mesin yang tidak ikut dihitung: tidak ada;
- kontrol TB 12 dari 12 (dua hubungan x 3 bulan, atas angka tangan dan atas `tb_akhir.csv`); neraca seimbang dan kas metode langsung = kas metode tidak langsung di ketiga bulan.

**Pos rinci.** Tidak ada id mati, tetap 40 pos; hanya label `L3.PRD80.DEPLESI_TOTAL` mengikuti registry.

**Mutasi.** 24 menjadi 33. Baris 14 lama (pembayaran bukan belanja engine) dihapus karena kini perilaku yang benar; diganti kebalikannya. Tambahan: enam untuk hak bahan (termasuk pengganti baris 14), dua untuk bobot (`INPUT_GABUNG`, `S_RSV`), satu untuk indeks gas bakar, satu untuk `BIAYA_KONVERSI`. Semua potongan `lama` ada tepat satu kali dan hasilnya terbaca parser. Belum diuji dengan mesin; itu bagian mandor.

**Keraguan lama yang terjawab.** No. 2 (gas bakar diindeks) selesai. No. 3 sebagian: jumlah umpan menurut bobot kini sama dengan umpan masuk unit, tetapi volume jual, produksi, dan umpan diolah tetap tidak saling mengunci, dan olah ulang tetap MENGURANGI umpan. No. 5 sebagian: bukan lagi belanja investasi dan tidak lagi menaikkan EBITDA; sisanya di bawah.

**Keraguan baru.**
1. **Gas susulan dibebankan dua kali.** `PAKAI_SUSULAN` tidak mengurangi pembelian gas: `BELI_UNIT[m=gas umpan]` = seluruh pemakaian, dibayar pada harga penuh, sedangkan `AMORT_TOP` membebankan hak untuk volume susulan yang sama. Januari 5.000 mmbtu dan Maret 30.000 mmbtu, pada harga gas bulan itu 526,5 juta dan 3.168,75 juta, dibeli lagi walau sudah dibayar di muka. Cacat ini sudah ada sebelum revisi 11, tetapi kini tampak langsung di beban pokok dan EBITDA. Kebijakan menggambarkan apa adanya.
2. PPN masukan diakui atas seluruh pembayaran ambil-atau-bayar, termasuk 20 persen yang langsung hangus; perlakuan pajaknya belum diputuskan (juga keraguan 2 di REVISI-11).
3. Hak yang sama punya dua saldo pembuka (`L2.E3.SALDO_HAK_BAHAN` dan `L3.PRD80.SALDO_TOP`). Bila hanya satu yang diisi, laporan memakai saldo engine sedangkan pemakaian hak dihitung dari saldo lapis khusus; hanya `CEK_HAK_BAHAN` yang memberi tahu.
4. `HARGA_GAS_BAKAR` berisi harga yang sudah dibagi indeks (supaya hilang saat dikalikan lagi di engine). Label barisnya "Harga gas bakar dalam rupiah", jadi pembaca akan melihat harga di bawah harga dolar x kurs.
5. Saldo pembuka persediaan tidak dihitung ulang dengan bobot baru, sehingga laba Januari memuat pergeseran satu kali (juga keraguan 5 di REVISI-11).

**Cabang tak teruji tambahan.** Bobot nol karena nilai jual relatif nol; indeks inflasi nol di pembagi harga gas bakar; pembayaran dan pemakaian hak di bulan yang sama (Februari bayar tanpa pemakaian, Januari dan Maret pemakaian tanpa bayar).
