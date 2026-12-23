# CATATAN PENULIS KEBIJAKAN: PRD-23 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, `CATATAN-PAKET.md`, dan `kerja/SISA-REGISTRY-7.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF, akun TB, dan BP-SKEMA paket ini identik byte per byte dengan PRD-24 dan PRD-61, dan himpunan id input L1 di `masukan/` sama dengan PRD-24. Karena itu kalimat lapis umum dan uraian engine mengikuti KEBIJAKAN PRD-24 (408/408 pos laporan dan 777/777 pos rinci cocok di back test-nya). Yang ditulis ulang: lapis khusus PRD-23, blok yang hidup di paket ini tetapi tidak di PRD-24 (rework, bahan basis PROSES dengan stasiun titik pakai, golongan stasiun untuk jam orang), blok yang mati di paket ini (penghapusan barang jadi, klaim), dan hasil bangun ulang registry 20 Des (kebutuhan operator dengan shift tambahan; baris kemasan lain yang netral).

**Keluaran mesin lama.** `/tmp/p23` bertanggal 20 Des 02:26 dan memuat 189 sel baris kemasan lain serta kebutuhan operator ekstrusi Maret 36 orang (= 3 × 3 × (3 + 1)), jadi ia sudah sesudah bangun ulang. `tertutup/cek_operasi.py` menghitung ulang dari masukan menurut kalimat KEBIJAKAN: volume, harga terikat tembaga, pendapatan, afal, unit masuk/keluar stasiun, input produksi, resep, jam orang per unit menurut golongan stasiun, jam tersedia, utilisasi, shift, kebutuhan operator, biaya shift, upah variabel, energi, upah langsung per produk, pemakaian (rework, PROSES, BAGUS), harga landed, pembelian, harga rata-rata, saldo bahan: **864 pemeriksaan, 0 beda**. `tertutup/cek_biaya.py` (pool, faktor serap, beban menganggur, alokasi, bagian mengikuti kegiatan, biaya produksi, WIP, biaya per unit, HPP, saldo jadi; masukan lapis umum dibaca dari keluaran lama): **120 pemeriksaan, 0 beda**. Ongkos kirim Januari (K-40, 60.351.180) dicocokkan dengan `tb_akhir.csv`.

Angka pokok: stasiun penentu stranding dan ekstrusi tiap bulan; utilisasi 88,0% / 80,05% / 114,1%; faktor serap 1 / 0,94171 / 1; beban kapasitas menganggur Februari 38.806.854; satu shift cadangan ekstrusi terbuka Maret (kekurangan 0,42 shift dibulatkan ke 1; 95 juta × 1,065 = 101.175.000); kebutuhan operator 79 / 79 / 88 orang lawan 80 LANGSUNG + 10 harian (cek jumlah orang 0).

## 1. Keraguan dan kemungkinan celah registry

1. **Rework mengurangi hanya bahan berbasis MASUK, dan besarnya mencolok untuk panel** (`PAKAI_STD`). Porsi rework panel 80% berarti pelat baja panel hanya 20% × input × 180 kg × 1,03. Jam, energi, upah, dan bahan BAGUS/PROSES tidak terpengaruh rework. Rumus apa adanya; isian 80% tampak lebih cocok sebagai "porsi reject yang diperbaiki" daripada "porsi input dari rework". Pengaruhnya ke biaya panel besar dan tidak terlihat di laporan sebagai pos tersendiri.
2. **Bahan PROSES dihitung atas unit keluar stasiun titik pakai, bukan unit bagus.** Cat panel = unit keluar fabrikasi box × 6 kg × 1,05, termasuk box yang kemudian ditolak di FAT (2%). Bila produk melewati dua stasiun titik pakai, pemakaiannya dijumlah (tidak terjadi: rute panel dan lampu masing-masing hanya punya satu). Rework tidak mengurangi bahan PROSES.
3. **Kemasan dan drum satu bahan, satu harga** (celah 2 CATATAN-PAKET, tetap). Panjang per drum panel 1 dan lampu 50 dibaca sebagai peti per panel dan karton per 50 lampu dengan harga drum 355.000. Baris kemasan lain (butir B SISA-REGISTRY-7) tersedia, tetapi masukan belum memakainya; K-24 menguraikan baris itu sebagai netral. Bila kelak dipakai, resep dan basis bahan bertanda berubah (BAGUS), angka laporan berubah, dan KEBIJAKAN perlu dibaca ulang.
4. **Satuan campur di basis lapis umum dan pool** (celah 8 CATATAN-PAKET dan sejenisnya): ongkos kirim per kanal dikali meter kabel + unit panel/lampu (K-40), dan pool mutu dan sanitasi dibagi menurut volume produksi yang menjumlah meter dan unit, sehingga 98,1–98,8% pool itu jatuh ke kabel (K-29). Ditulis tegas di kebijakan supaya penyusun kunci tidak "memperbaiki"-nya.
5. **Harga jual terikat acuan tembaga sama untuk semua kanal** (celah 4), dan harga acuan tidak terhubung ke harga beli rod (harga rod diisi sendiri per bulan). Selisih waktu harga tembaga hanya memo. Kg tembaga per meter dipakai dua kali (harga dan resep) dari isian yang sama.
6. **Kebutuhan operator kini memuat shift tambahan, tetapi jam orang tersedia tetap shift dasar** (butir A SISA-REGISTRY-7). Ekstrusi Maret: jam orang dibutuhkan 4.358 > tersedia shift dasar 4.347, < 5.796 termasuk operator shift tambahan; cek jam orang 0. Kebutuhan operator hanya memo (cek jumlah orang lapis umum), tidak menambah biaya; biaya operator shift tambahan masuk lewat biaya per shift (K-22a), bukan lewat jumlah orang LANGSUNG.
7. **Jam orang panel berasal dari dua sumber**: fabrikasi box (golongan LAIN, 20 jam per panel masuk, dibayar jam harian) dan FAT (golongan PANEL, jam teknisi 60 + perbaikan 4, dibayar bulanan). Jam estimasi hanya cek tanpa penjaga status bulan (celah 6). Isian jam orang LAIN untuk stasiun PANEL akan diabaikan diam-diam.
8. **Biaya shift Maret dibagi kabel instalasi dan kabel daya menurut jam mesin di ekstrusi**, sisa upah langsung menurut jam orang semua stasiun. Faktor serap tetap memakai jam shift dasar; bila jam shift ikut dihitung, utilisasi ekstrusi Maret 85,6% (masih ≥ normal, faktor serap tetap 1), jadi pilihan ini tidak mengubah laporan di masukan ini.
9. **Pembagi tanpa penjaga**: kapasitas normal, jumlah jam orang semua produk, hasil kali (1 − reject), jumlah biaya produksi (`VARIANS_P`, hanya bulan aktual), dan volume produksi di memo `HPP_VAR`. Tidak nol di masukan ini. `DRUM_PER_UNIT` kini dijaga.
10. **Memo**: biaya tunai per unit tidak mengurangi penyusutan aset hak guna pabrik (celah 3); `MARGIN_PANEL` merujuk baris engine margin per unit (di registry ada; di workbook dilebur); duplikat `UTIL_STASIUN`/`UTILISASI` dan `HARGA_LOT_TERPAKAI`/`HARGA_RATA` (celah 9). Tidak sampai laporan.
11. **TB laba rugi mencatat biaya pabrik dua kali** (menurut sifat dan lewat HPP/IDLE), seperti MESIN.md §6. Bagian O.2 menyebutnya.
12. `CATATAN-PAKET` bagian "Belum selesai" masih menyebut KEBIJAKAN B–E kerangka dan DAFTAR-INPUT tanpa `TIDAK_LEWAT`; DAFTAR-INPUT sekarang sudah memuat `TIDAK_LEWAT` dan dua input kemasan lain.

## 2. Kalimat lapis umum yang diubah

23 nomor bertanda †: K-01, K-07, K-08, K-40, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103.
- Sama dengan PRD-24 (registry identik): K-82, K-84, K-85, K-95, K-96, K-102, K-103 (saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset); K-44, K-80, K-81, K-90 (beban penjualan khusus engine dan penjualan afal menggantikan biaya retur dan produk KW); K-66, K-81 (overhead tunai termasuk bagian mengikuti kegiatan); K-52, K-56, K-58 (biaya shift masuk upah harian LANGSUNG di angka antarmuka, bukan di baris engine); K-45 (rujukan K-65); K-65 (sisa masa saldo awal).
- Khusus PRD-23: K-01 (meter dan unit), K-07 (harga konversi dan acuan tembaga tidak diindeks), K-08 (skenario harga dikalikan sesudah harga terikat tembaga; tanpa SKU tertahan), K-40† (meter dan unit dijumlah apa adanya, dengan contoh), K-52 (hanya fabrikasi box JAM, hanya perakitan lampu BORONG 950), K-64 (sewa gudang drum dan barang jadi mulai Februari), K-80 (empat kanal berporsi 1, tanpa ekspor), K-81 dan K-91 (tanpa jasa sterilisasi), K-90 (tanpa kanal ekspor).
- K-09, K-50, K-55: hanya penanda dihapus.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya stranding dan ekstrusi (cadangan 1, biaya dasar 95 juta); terbuka Maret. Kebutuhan operator memakai shift tambahan (memo).
- **Tarif pool mengikuti kegiatan: ada** untuk listrik (9.000), air dan utilitas (1.200), pemeliharaan mesin (4.000) per jam mesin (K-29a).
- Hidup: rute (15 sel), reject per stasiun, rework, basis pakai MASUK/PROSES/BAGUS dengan dua stasiun titik pakai, harga landed (rod dan komponen panel berperiode), harga terikat tembaga, setup, tiga basis upah (BULANAN, JAM, BORONG), golongan stasiun untuk jam orang, sepuluh pool, faktor serap di bawah dan di atas normal, WIP hari, rata-rata tertimbang bahan dan barang jadi, penjualan afal, potongan, retur.
- Netral (K-17): klaim, penghapusan barang jadi, rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, tarif borongan khusus produk, harga USD, penjualan internal, beban penjualan khusus engine; di lapis khusus: baris kemasan lain.

## 4. Cabang tak teruji oleh masukan ini

- Shift: batas shift cadangan mengikat (kekurangan > cadangan); shift lebih dari satu; jam satu shift nol; stasiun lain dengan cadangan.
- Kemasan lain (`KELOMPOK_KEMASAN`, `KEMASAN_LAIN_UNIT`, basis BAGUS paksa); penjaga panjang per drum nol.
- Klaim; penghapusan barang jadi dan afkir; tarif borongan khusus produk; basis upah kosong; basis pakai kosong atau lain; produk melewati dua stasiun titik pakai; stasiun JAM atau BORONG yang dilewati lebih dari satu produk.
- Pool dengan jumlah basis nol; jumlah jam mesin nol pada bagian mengikuti kegiatan; jam mesin stasiun nol pada biaya shift; harga rata-rata dan biaya per unit dengan pembagi nol (semua bahan dan produk punya stok awal); harga landed dengan susut 100%.
- Teruji: rework (empat produk), PROSES (panel dan lampu), isian berperiode menimpa `*` (harga pesanan rod dan komponen panel, acuan tembaga), golongan PANEL/LAIN, utilisasi di bawah dan di atas normal, shift dibuka di satu bulan.
- Varians produksi (bulan aktual); semua blok K-17; skenario L1.17.
- Lapis umum: kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, saldo PPN lebih bayar, batas plafon revolver, pembayaran bonus (Desember, di luar horizon), lembur kelompok STAF_PABRIK, JUAL, UMUM, batas JHT/JKK/JKM (kosong), beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, pajak tangguhan.
- Semua cek pembanding aktual L3 (neraca massa tembaga, biaya pesanan panel, meter ekstrusi, dan lainnya).

## 5. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci; `uji_mutasi_kunci.py` membaca `PRD-23/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/`). Penilaian "mengubah angka pada masukan ini" dilakukan dengan nalar atas isian, bukan dengan mesin.

Dari pola PRD-24 dibuang lima mutasi yang tidak mengubah angka di sini (SKU tertahan, siklus EO, hari karantina, dua mutasi penghapusan, klaim) dan satu yang hanya mengubah utilisasi penentu (faktor serap memakai jam termasuk shift). Ditambah tujuh: kebutuhan operator tanpa shift tambahan, rework diabaikan, bahan PROSES dari unit masuk, harga jual tanpa bagian tembaga, jam perbaikan panel diabaikan, komponen tambahan diabaikan, drum per unit memakai panjang drum.

**Hanya tertangkap kunci rinci:**
- "kebutuhan operator tanpa shift tambahan" (kebutuhan operator ekstrusi Maret 36 → 27; cek jumlah orang tetap 0 karena 79 dan 88 sama-sama ≤ 90).

**Pasti tertangkap kunci rinci, laporan bergantung pada besarnya pergeseran persediaan antarproduk:**
- "sisa upah langsung dibagi menurut jam mesin" dan "jam perbaikan panel tidak menambah jam orang" (jumlah upah langsung tetap; pergeseran ke produk lewat jam orang juga menggeser pool berbasis jam orang).

**Bergantung pada bulan atau produk:** tiga mutasi shift hanya mengubah Maret; "target stok bahan memakai bulan berjalan" tidak mengubah Maret; "overhead tetap diserap lebih dari 100%" mengubah Januari dan Maret; "bahan PROSES dari unit masuk" hanya cat; "komponen tambahan" hanya panel; "harga jual tanpa bagian tembaga" hanya kabel; "rute diabaikan" mengubah laporan lewat borongan perakitan lampu dan cat (kabel dan panel ikut keluar di stasiun lampu).

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 46 penggantian, tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: 259 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; semua 160 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 87 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py` dan `tertutup/cek_biaya.py`: hitung kasar dari masukan menurut kebijakan, dibandingkan dengan `/tmp/p23` (0 beda).
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis paket `tb`; tahap a tidak menyentuh registry paket ini, tahap b menambah akun TB.
- K-nn: tidak ada yang berubah. Susunan rumus biaya produksi berubah (biaya konversi kini baris sendiri), nilainya sama, jadi K-34 dibiarkan.
- Diubah: bagian O.2 (lewat `bagian_OP.md`, lalu dirakit ulang). Akun BIAYA_DISERAP dan KAPITALISASI_BIAYA didefinisikan, hubungan kontrol TB ditulis.
- Bagian 1 butir 11 (biaya pabrik tercatat dua kali di TB) tidak berlaku lagi untuk biaya konversi; yang tersisa hanya IDLE.
- Rakitan: sebelum disunting, `bangun_kebijakan.py` menghasilkan KEBIJAKAN lama byte demi byte. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- `POS-RINCI.csv` tidak diubah; 40 id masih hidup.
- `MUTASI.csv` (hanya di `tertutup/`): baris lama tetap, semua potongannya masih ada tepat satu kali; ditambah satu, "energi proses tidak ikut biaya konversi diserap". Karena biaya produksi membaca baris itu, mutasi ini mengubah akun BIAYA_DISERAP dan juga persediaan serta beban pokok. Belum diuji dengan mesin.
- `periksa_rev11.py`: semua sel lama sama sebelum dan sesudah revisi; 33 dari 33 pemeriksaan akun dan hubungan kontrol cocok (11 per bulan, tiga bulan). Sisa jumlah akun laba rugi = IDLE.
- Keraguan: (1) IDLE masih tanpa akun lawan, menunggu keputusan pemilik; (2) lawan varians produksi di bulan aktual belum teruji, semua bulan berstatus BP; (3) kapitalisasi pengembangan kosong, jadi akun KAPITALISASI_BIAYA hanya teruji pada nilai nol.
