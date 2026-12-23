# CATATAN PENULIS KEBIJAKAN: PRD-21 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF, akun TB, POS-LAPORAN, dan BP-SKEMA paket ini identik byte per byte dengan PRD-24 (registry dibangun ulang 20 Des: kebutuhan operator dengan shift tambahan, baris kemasan lain netral), dan himpunan id input L1 di `masukan/` juga sama. Karena itu kalimat lapis umum dan uraian engine generik mengikuti KEBIJAKAN PRD-24 (kunci cocok penuh); yang ditulis ulang adalah lapis khusus PRD-21 dan blok engine yang hidup di sini tetapi tidak di PRD-24: **rework**, **bahan berbasis PROSES dengan dua stasiun titik pakai**, **klaim CMT**, **jam orang jahit dari SAM ÷ efisiensi lini**, energi uap; penghapusan barang jadi kini netral.

`tertutup/cek_operasi.py` menghitung ulang dari masukan menurut KEBIJAKAN: volume produksi, stok jadi, unit masuk dan keluar stasiun, input produksi, afal, klaim dan pendapatan neto, persen henti, jam tersedia, utilisasi, shift dan biaya shift, kebutuhan operator, jam mesin dan jam orang per produk, biaya shift per produk, energi, upah variabel per produk, bagian kegiatan pool, pemakaian per produk × bahan (MASUK dengan rework, PROSES, BAGUS), dan harga landed; lalu membandingkannya dengan keluaran mesin di `/tmp/p21` (berkas 20 Des 02:26, sesudah registry dibangun ulang: kebutuhan operator Maret sudah memuat shift tambahan): **552 sel, 0 beda**. Isi akun TB laba rugi O.2 dicocokkan dengan `/tmp/p21/tb_akhir.csv` untuk PENJUALAN, KLAIM, PDPT_SAMPINGAN, HPP, IDLE, AFKIR, ENERGI, OVH_LISTRIK, UPAH_HARIAN (kumulatif tiga bulan): semua cocok.

Angka pokok (dari hitung ulang): utilisasi jahit 82,5% / 91,1% / 120,5%; jahit stasiun penentu ketiga bulan; faktor serap Januari 0,971 (beban menganggur ±13,8 juta), Februari–Maret 1; satu shift cadangan jahit terbuka Maret (kekurangan 189 jam dari 923 jam per shift, dibulatkan ke 1), biaya 180 juta × 1,065 = 191,7 juta; cek jumlah orang Maret −113 (memo).

## 1. Keraguan dan kemungkinan celah registry

1. **Rework dikalikan ke seluruh input produksi, bukan ke unit reject** (`PAKAI_STD`, basis MASUK). Label lapis khusus `REWORK_L3` = "porsi pcs reject diperbaiki dan dipakai ulang", label engine = "porsi rework menggantikan bahan baru". Dengan isian 30% (garmen) dan 10% (kain jadi), pemakaian kain utama garmen FOB dan benang kain jadi turun 30% dan 10% dari input produksi, padahal reject total garmen hanya ±3–5% dari input. Bila maksudnya porsi reject, besarnya jauh berbeda. Rumus ditulis apa adanya di K-25, dengan kalimat tegas "dikalikan ke seluruh input". Kemungkinan celah registry atau salah isian rekaan; perlu keputusan pemilik.
2. **Rework tidak mengurangi reject dan afal.** Unit reject tetap dijual sebagai afal (K-15) walau sebagian dianggap "diperbaiki"; rework juga tidak menyentuh bahan PROSES (zat warna) dan BAGUS (aksesori, karton). Konsisten dengan catatan `BASIS_PAKAI`, tetapi berpotensi menghitung manfaat dua kali.
3. **Kemasan kain jadi memakai baris "pcs per karton" sebagai meter per gulungan** (celah CATATAN-PAKET yang dibiarkan). Blok kemasan lain (Sisa registry 7 butir B) ada tetapi netral. Bila kelak karton dan kemasan ditandai kemasan lain, `KARTON_PER_PCS` (anggota tetap, bobot 2) tetap menang atas `KEMASAN_LAIN_RESEP` (saringan, bobot 1), jadi pencabutan butuh pengosongan pcs per karton kain jadi atau anggota bahan baru (sesuai catatan baris `KELOMPOK_KEMASAN`).
4. **Klaim CMT dibagi harga setelah skenario untuk semua pasangan** (`KLAIM_CMT`). Kini dijaga (harga nol → 0); sembilan pasangan tanpa harga tanpa volume, jadi netral. Klaim dari pendapatan kotor, retur dari kotor − potongan; kanal pembeli CMT tanpa potongan sehingga asimetri ini tidak terasa. Klaim per pcs tidak berubah oleh skenario harga (K-08, K-12).
5. **Zat warna PROSES dihitung dari unit keluar titik pakai** (washing dan finishing untuk garmen; celup kain untuk kain jadi): unit yang ditolak di celup (3%) atau washing tidak memakai zat warna, dan reject hilir (uji dan kemas) tetap memakai. Benar menurut rumus; penanda rute dan titik pakai celup harus dipasang bersama (CATATAN-PAKET).
6. **Borongan satu tarif 220 per unit keluar uji dan kemas untuk pcs dan meter** (dibiarkan CATATAN-PAKET, keputusan pemilik). Basis pool 9 (volume produksi) dan bauran produk menjumlah pcs dan meter apa adanya.
7. **Utilisasi dan faktor serap tetap memakai jam shift dasar** walau shift Maret dibayar. Bila jam shift ikut dihitung, utilisasi jahit Maret turun ke ±60% dan penentu pindah ke washing dan finishing (93,0%), faktor serap tetap 1: laporan tidak berubah di masukan ini.
8. **Cek jumlah orang Maret −113** (memo): sesudah registry dibangun ulang kebutuhan operator memuat shift tambahan (jahit 20 × 6 × 2 = 240; total 323), sedangkan jumlah orang LANGSUNG (180) + harian (30) tetap. Tidak masuk laporan; data rekaan tidak menambah orang untuk shift kedua, padahal biaya shift dibayar sebagai lump sum. Konsisten secara biaya, janggal secara jumlah orang.
9. **Persen henti dihitung dari jam kerja kotor shift dasar** dan dipakai juga untuk jam satu shift tambahan (setup tidak bertambah saat shift dibuka). Rumus apa adanya.
10. **Pool 1 bersifat SEMI tanpa porsi variabel** (seluruhnya tetap, ikut faktor serap). Pilihan data.
11. **Pembagi tanpa penjaga**: kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), jumlah biaya produksi (`VARIANS_P`, hanya bulan aktual), volume produksi di memo `HPP_VAR`. Tidak nol di masukan ini.
12. Celah tetap (CATATAN-PAKET): `KAP_JAM_L3` washing tidak selaras dengan jam mesin standar (cek kapasitas unit negatif, memo); cek pembanding aktual L3 tidak dijaga status bulan; `KELOMPOK_GL` atribut akun GL bulan aktual; `BIAYA_KAIN_M` dihitung untuk semua produk (memo).
13. **TB laba rugi mencatat biaya pabrik dua kali** (menurut sifat dan lewat HPP/IDLE), MESIN.md §6; disebut di O.2.

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †, sama dengan PRD-24 karena registry L1 dan antarmuka identik: K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103.
- K-82, K-84, K-85, K-95, K-96, K-102, K-103: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset (dicocokkan ke rumus L1).
- K-44, K-80, K-81, K-90: biaya retur dan "produk KW" diganti beban penjualan khusus engine (kosong) dan penjualan afal; K-80 keempat kanal kena PPN penuh. K-81, K-66: overhead tunai termasuk bagian mengikuti kegiatan.
- K-52, K-56, K-58: biaya shift tambahan masuk upah harian LANGSUNG; K-52 menyebut tegas penjumlahan terjadi di angka antarmuka, bukan di baris engine (pelajaran gelombang 1).
- K-01 (pcs dan meter), K-07 (harga jual, harga kain pembeli, harga PO tidak diindeks), K-08 (SKEN_VOL atas volume isian; klaim per pcs tetap terhadap SKEN_HARGA), K-64 (sewa gudang barang jadi, PABRIK), K-45 (rujukan K-65), K-65 (sisa masa saldo awal kosong), K-91 (semua bahan).

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya jahit (cadangan 1, biaya dasar 180 juta); terbuka Maret.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik (8.000), air dan utilitas (1.500), pemeliharaan mesin (3.000) per jam mesin (K-29a).
- Hidup: rute (10 sel), reject per stasiun, rework, basis MASUK/PROSES/BAGUS dengan dua titik pakai, harga landed (harga PO berperiode), harga per produk × kanal, klaim CMT, setup, tiga basis upah (JAM potong, BORONG uji dan kemas), sepuluh pool, faktor serap, WIP hari, rata-rata tertimbang, penjualan afal, potongan, retur, energi tiga jenis.
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, penghapusan barang jadi, tarif borongan khusus produk, harga USD, kemasan lain lapis khusus, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Shift: batas shift cadangan mengikat (kekurangan > cadangan); lebih dari satu shift; stasiun lain tanpa cadangan; jam satu shift nol.
- Rute: reject, jam, energi, dan jam orang di sel yang tidak dilewati kosong, sehingga penanda rute hanya mengubah angka lewat unit masuk/keluar dan bahan PROSES (zat warna); faktor hilir dengan reject di sel tak dilewati tidak teruji.
- Basis pakai kosong atau nilai lain (bawaan MASUK); stasiun titik pakai yang dilewati dua kali oleh satu produk.
- Klaim: cabang konsumsi ≤ jatah (MAKS ke nol) dan klaim untuk produk selain CMT; penjaga harga nol hanya teruji di pasangan tanpa volume.
- Golongan stasiun selain JAHIT/LAIN; efisiensi lini kosong untuk produk yang lewat jahit; efisiensi marker kosong untuk produk yang memotong kain sendiri.
- Penghapusan barang jadi dan afkir; tarif borongan khusus produk; harga USD; kemasan lain (tanda dan pemakaian kemasan lain); porsi internal.
- Pool dengan jumlah basis nol; jumlah jam mesin nol; jam mesin stasiun nol pada biaya shift; penjaga harga rata-rata bahan, biaya per unit barang jadi, dan susut 100%; pembelian bahan dan volume produksi pada batas nol (tidak ada yang mengikat di masukan ini).
- Teruji: faktor serap di bawah dan di atas normal; shift dibuka dan tidak dibuka; isian berperiode menimpa `*` (harga PO kain utama dan benang); penjaga efisiensi marker, efisiensi lini, dan harga klaim bernilai nol.
- Varians produksi (bulan aktual); semua blok K-17; skenario L1.17.
- Lapis umum: kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, saldo PPN lebih bayar, pelunasan revolver (revolver baru ditarik Maret) dan batas plafon, pembayaran bonus (Desember, di luar horizon), lembur kelompok STAF_PABRIK, JUAL, UMUM, batas JHT/JKK/JKM (kosong), beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, pajak tangguhan.
- Semua cek pembanding aktual L3.

## 5. Mutasi

27 mutasi di `tertutup/MUTASI.csv` (format PRD-01/PRD-24). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). Bila `uji_mutasi_kunci.py` membaca `PRD-21/MUTASI.csv`, mandor perlu menyalinnya dari `tertutup/`.

Dari pola PRD-24 dibuang enam mutasi yang tidak berlaku atau tidak mengubah angka di sini: SKU tertahan, siklus EO, hari karantina, penghapusan dari target stok, unit dihapus tidak diganti (penghapusan netral), dan klaim dari pendapatan setelah potongan (kanal CMT tanpa potongan, angka tidak berubah). Sembilan belas mutasi pola PRD-24 dipakai (termasuk setup, harga landed, potongan lot dengan id lapis khusus PRD-21, dan bahan BAGUS dari input produksi: aksesori dan karton). Ditambah delapan: upah harian memakai jam mesin (potong berbasis JAM), rework diabaikan, bahan proses dari unit masuk titik pakai, target stok barang jadi memakai bulan berjalan, konsumsi kain tanpa efisiensi marker, zat warna tanpa celup ulang, jam orang jahit tanpa efisiensi lini, dan klaim tanpa jatah.

**Hanya tertangkap kunci rinci:**
- "utilisasi memakai jam termasuk shift tambahan": hanya utilisasi penentu Maret berubah (120,5% → washing 93,0%); faktor serap tetap 1 (keraguan 7).

**Pasti tertangkap kunci rinci, laporan bergantung pada pergeseran persediaan antarproduk:**
- "sisa upah langsung dibagi menurut jam mesin" dan "jam orang jahit tanpa efisiensi lini" (jumlah upah langsung tetap; yang berubah pembagian antarproduk dan basis jam orang pool 1, 2, 8).

**Bergantung pada bulan atau produk:** mutasi shift ("tidak dibulatkan", "tanpa indeks upah", "tidak dibayar lewat upah") hanya mengubah Maret (dan saldo sesudahnya); "overhead tetap diserap lebih dari 100%" hanya Februari–Maret; "target stok … bulan berjalan" tidak mengubah target Maret; "konsumsi kain" hanya garmen FOB; "zat warna tanpa celup ulang" hanya garmen FOB bawahan dan kain jadi; "klaim tanpa jatah" hanya garmen CMT (klaim naik dari 3,6% ke 159,6% ongkos jahit); "rute diabaikan" mengubah laporan lewat zat warna (garmen masuk celup kain, kain jadi masuk washing).

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 45 penggantian, tiap penggantian diperiksa kena tepat sekali. Diturunkan dari skrip PRD-24 dengan penggantian kalimat khusus paket.
- `tertutup/periksa_penulis.py`: 262 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; semua 163 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 87 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py`: hitung ulang alur engine dari masukan, dibandingkan dengan `/tmp/p21` (552 sel, 0 beda). Overhead, upah sisa, WIP, dan barang jadi tidak dihitung ulang sendiri (kalimatnya generik dari PRD-24); kecocokannya hanya diperiksa lewat akun TB O.2.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis `tb`. Status: USULAN.

- **Kebijakan.** K-34 (istilah biaya konversi); bagian O.2: akun `BIAYA_DISERAP`, `KAPITALISASI_BIAYA`, alur biaya pabrik di TB, dan hubungan kontrol TB.
- **Rakitan.** Sebelum disunting, `bangun_kebijakan.py` menghasilkan dokumen yang sama byte demi byte dengan KEBIJAKAN lama; perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Yang diubah `bagian_BE.md` dan `bagian_OP.md`. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan** (`periksa_rev11.py`): 8226 dari 8226 sel lama `hasil.csv` dan 354 dari 354 sel lama `tb_akhir.csv` sama; 6 sel TB baru. `BIAYA_DISERAP` cocok di ketiga bulan; akun nol memang nol; jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif + `IDLE`; pemeriksaan silang besar `BIAYA_DISERAP` dan hubungannya dengan `HPP` cocok.
- **Mutasi** (28 baris): ditambah satu, "energi proses tidak ikut biaya konversi yang diserap". Baris lain masih terpasang tepat satu kali. Mutasi baru pasti mengubah `BIAYA_DISERAP` karena energi proses tidak nol; belum diuji dengan mesin.
- **Cabang tak teruji yang baru:** kapitalisasi biaya pengembangan; `BIAYA_DISERAP` di bulan AKTUAL dengan varians produksi.
- **Keraguan baru:** di bulan AKTUAL varians produksi masuk akun `VARIANS`, sedangkan `BIAYA_DISERAP` tetap menurut biaya rencana; apakah hubungan kontrol laba rugi tetap berlaku belum terbukti.
