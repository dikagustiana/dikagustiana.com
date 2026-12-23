# CATATAN PENULIS KEBIJAKAN PRD-20 (tertutup; jangan dibaca penyusun kunci)

## Cara memeriksa kalimat sendiri
- Registry L1, L2-E2, L2-E3, dan L2-IF paket ini identik byte demi byte dengan PRD-04 (kunci E2 + E3 yang cocok penuh), dan kerangka penyiap sama kecuali kode paket. Bagian A dan F–N diturunkan dari kalimat PRD-04 yang sudah teruji, lalu angka dan rujukan khusus paket diganti (`bangun_kebijakan.py`; 34 nomor bertanda †).
- `hitung_tangan.py` menghitung ulang kedua engine, tautan transfer lapis khusus, SDM dan penyusutan pabrik lapis umum, ekspor IF, serta pendapatan, beban pokok, piutang, utang bahan, komisi, kirim, PPN keluaran, dan cek biaya bersama **hanya dari kalimat kebijakan**. Hasil: 1254 sel dibandingkan dengan keluaran mesin lama `/tmp/p20/hasil.csv`, 0 beda. Keluaran itu bertanggal 20 Des 02:26, sesudah registry dibangun ulang (paket 20 Des 01:31), jadi sudah memuat penjaga pembagi dan kebutuhan operator dengan shift. Mesin tidak dijalankan.
- Pos laporan lapis umum lain (pajak, arus kas, neraca) tidak dihitung ulang di skrip ini; kalimatnya sama dengan PRD-04 yang kuncinya cocok penuh, dengan data input paket ini.
- `bukti_mutasi.py`: ke-22 mutasi masing-masing dipetakan ke satu saklar hitung tangan dan semuanya mengubah angka; semua juga mengubah setidaknya satu pos laporan (beban pokok, pendapatan, persediaan, utang usaha, PPN, atau upah harian). Tidak ada mutasi yang hanya tertangkap kunci rinci. `penjualan internal tidak dieliminasi dari beban pokok` hanya mengubah pos laporan (0 pos rinci).
- `periksa_penulis.py`: semua 270 input engine dan lapis khusus disebut di baris Input; tidak ada id di luar DAFTAR-INPUT/POS-SALDO/POS-RINCI; tidak ada fungsi rumus di dokumen; POS-RINCI 40 baris cocok registry; MUTASI terpasang dan terbaca parser.

## Keraguan
1. **Unit reject yang didaur ulang juga dijual sebagai KW.** Penjualan KW memakai seluruh unit reject (input produksi − volume produksi), sedangkan porsi reject daur ulang (3%, 3%, 2%) juga mengurangi semua bahan. Unit yang sama tampak "dipakai dua kali". Kebijakan menulis rumus apa adanya (K-115, K-124) dan menyebut terang bahwa daur ulang tidak mengurangi unit reject. Mungkin celah desain, bukan kesalahan hitung.
2. **Porsi daur ulang mengurangi hardware, lem, kemasan.** Sama dengan pola PRD-04 (setel ulang mengurangi semua bahan). Secara fisik reject didaur ulang sebagai kayu, bukan hardware. Kebijakan mengikuti rumus.
3. **Harga transfer = biaya rata-rata per m³ bulan itu**, termasuk saldo barang jadi awal (708 juta untuk 120 m³). Penyusun harus menghitung rencana E2 sampai pembelian satuan papan **sebelum** E3 (volume transfer), lalu biaya E3, baru harga bahan papan E2. Urutan ini ditulis di K-23 dan K-125; risiko terbesar penyusun salah urut.
4. **Lapis umum K-08 skenario untuk transfer.** Kalimat penetralan (harga transfer dan harga papan E2 tidak berubah dengan skenario harga/bahan; volume transfer tetap sama dengan pembelian) dibaca dari rumus lapis khusus, tidak diuji karena semua skenario kosong.
5. **Komisi kanal transfer.** Lapis umum menghitung komisi dari pendapatan neto **sebelum** eliminasi; aman hanya karena persen komisi kanal transfer kosong. Bila kelak diisi, komisi atas penjualan internal muncul.

## Kemungkinan celah registry dan catatan paket yang usang
1. `CEK_PDPT_E3` memakai harga neto campuran termasuk kanal transfer (sudah dicatat di CATATAN-PAKET sebagai celah baru 1). Hanya bulan AKTUAL.
2. **CATATAN-PAKET sebagian usang sesudah registry dibangun ulang 20 Des.** Paket menyebut satu-satunya cek dinilai YA yang tidak nol adalah `CEK_KAP_UNIT[komponen]` Februari −243 dan Maret −120. Di keluaran `/tmp/p20` sesudah bangun ulang, `CEK_KAP_UNIT` nol (kapasitas efektif kini termasuk shift) dan yang tidak nol adalah `L1.9.CEK_HC` −9 di Februari dan Maret: 135 orang LANGSUNG + 19 pekerja harian < 163 operator dibutuhkan setelah shift komponen menambah 24 orang. Ini memo; laporan tidak berubah. Ditulis di O.3.
3. Baris FSLI lapis khusus mencampur dua engine (celah PRD-04 nomor 2): `FSLI_1` Januari 3.409.349.697 = pendapatan neto E3 saja (termasuk transfer), suku E2 nol; `FSLI_2` dan `FSLI_6` juga hanya E3. `FSLI_7` kebetulan berisi jumlah sebetan + KW. Hanya memo; tidak ditampilkan.
4. `HARGA_LANDED_E2` menyaring kelompok BELI hanya pada suku harga pesanan; ongkos dan potongan bahan INTERNAL tetap ikut bila kelak diisi. Hasilnya hanya dipakai lewat `masuk_ke` bersaring BELI, jadi tidak berdampak; pos rinci papan bernilai 0.
5. Upah borongan E3 dan biaya shift E2 ikut dibagi porsi bersama ke engine lain (celah PRD-15 nomor 1, sudah dikenal). Di sini 35% shift komponen mebel (14,7 juta per bulan) dipikul papan, dan 65% borongan gergaji dipikul mebel. Kebijakan menulisnya terang (K-33, K-133).
6. Cek pembanding aktual tidak dijaga status bulan (`CEK_ALOKASI_E2/E3`, `CEK_PDPT_E2/E3`, `CEK_STOK_E2/E3`, `CEK_PAKAI_GL`, `CEK_MASSA`): tidak nol di bulan BP, dinilai TIDAK. Sudah dikenal.
7. Gugus AKTUAL `*_AKT_E2` dan `CEK_KUANTITAS_E2` salah lingkup (`kerja/LINGKUP-L3-SISA.md`); tidak menyentuh angka BP.

## Mutasi yang ditimbang tetapi tidak dimasukkan
- Bagian internal kanal transfer tetap menjadi dasar piutang dan PPN (`L2.E3.IF_DASAR_PIUTANG` tanpa `(1 − PORSI_INTERNAL)`): **lolos** di masukan ini, karena hari piutang dan porsi kena PPN kanal transfer kosong. Penjagaan ganda; tidak dimasukkan (aturan tambahan butir 4).
- Pembelian bersih tanpa pengurangan internal di utang usaha: tertangkap, tetapi mirip dengan mutasi eliminasi beban pokok; dibuang agar daftar sekitar 20.
- Ulang finishing tidak menambah jam orang: tertangkap (hitung tangan), dibuang karena serupa mutasi cat.

## Cabang tak teruji oleh masukan ini
- Shift tambahan E3 (penggergajian tidak pernah melampaui jam tersedia; biaya shift E3 nol). Pembulatan ke atas, batas shift cadangan, dan pembagian biaya shift E3 hanya teruji lewat E2.
- Faktor serap E2 di bawah 1 dan beban kapasitas menganggur E2 (utilisasi penentu E2 selalu > 0,80). Faktor serap E3 = 1 di Februari dan Maret (batas atas teruji), < 1 di Januari.
- Pool tanpa basis (semua jumlah basis tidak nol); E3 hanya satu produk, jadi pembagian antarproduk di E3 (basis jam orang, jam mesin, luas, volume) tidak teruji.
- Tahap E3 berbasis JAM; tarif borongan per produk kedua engine; basis pakai BAGUS/PROSES dan stasiun titik pakai E2; penanda tidak lewat kedua engine; bahan E3 yang mengikuti produk jadi; proses ulang E3.
- Penghapusan barang jadi dan afkir kedua engine (persen kosong); cadangan NRV, usang, garansi, royalti, PPnBM, cukai, kemasan beredar, kontrak progres, aset dan provisi engine.
- Semua skenario (penetralan transfer terhadap skenario harga, bahan, dan volume; skenario upah dan energi).
- Porsi penjualan internal E2; bahan INTERNAL selain papan; komisi, ongkos kirim, piutang, dan PPN kanal transfer (semua parameter kosong).
- Harga bahan USD; revaluasi valas pinjaman, sewa, dan kas.
- Cabang MAKS(0, …) pada volume produksi, pembelian bahan, dan penjualan sebetan (tidak ada yang negatif).
- Semua pembanding dan cek bulan AKTUAL (termasuk celah `CEK_PDPT_E3`).
- Lapis umum: pajak tangguhan, PPh final, derivatif, provisi, uang muka, talangan, alokasi antarentitas, setoran modal. Yang teruji: PPN lebih bayar (Februari, saldo bertanda negatif), revolver dilunasi (Januari) dan ditarik (Maret, kas minimum), pelepasan aset dengan rugi (Maret), THR dibayar (Maret), sewa mulai Februari, aset baru siap Februari.

## Revisi 11

Jenis `tb`. Status: USULAN.

- **Kebijakan.** K-34 dan K-134 (istilah biaya konversi), K-17 (blok hak bahan E3); bagian O.2: akun `BIAYA_DISERAP`, `KAPITALISASI_BIAYA`, `K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`, alur biaya pabrik di TB, dan hubungan kontrol TB.
- **Rakitan.** Sebelum disunting, `bangun_kebijakan.py` menghasilkan dokumen yang sama byte demi byte dengan KEBIJAKAN lama; perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Yang diubah `bagian_BE.md` dan `bagian_OP.md`. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan** (`periksa_rev11.py`): 7020 dari 7020 sel lama `hasil.csv` dan 399 dari 399 sel lama `tb_akhir.csv` sama; 12 sel TB baru. `BIAYA_DISERAP` cocok di ketiga bulan; akun nol memang nol; jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif + `IDLE`; pemeriksaan silang besar `BIAYA_DISERAP` cocok.
- **Mutasi** (24 baris): baris 19 "penjualan KW mengurangi biaya produksi mebel" ditulis ulang di `L2.E2.BIAYA_PROD` atas suku biaya konversi; artinya tetap. Ditambah dua: "energi mebel tidak ikut biaya konversi yang diserap" dan "kredit sebetan mengurangi biaya konversi yang diserap". `bukti_mutasi.py`: semua 24 mengubah angka pada hitung tangan; belum diuji dengan mesin.
- `hitung_tangan.py` kini juga menghitung biaya konversi per produk dan membandingkan dengan keluaran sesudah revisi: 1.266 sel, 0 beda.
- **Cabang tak teruji yang baru:** kapitalisasi biaya pengembangan dan hak ambil-atau-bayar bahan; `BIAYA_DISERAP` di bulan AKTUAL dengan varians produksi.
- **Keraguan baru:** di bulan AKTUAL varians produksi masuk akun `VARIANS`, sedangkan `BIAYA_DISERAP` tetap menurut biaya rencana; apakah hubungan kontrol laba rugi tetap berlaku belum terbukti.
