# CATATAN PENULIS KEBIJAKAN: PRD-02 (engine E3)

Status: usulan. Penulis membaca rumus registry paket (L1, L2-E3, L2-IF, L3-PRD-02), `masukan/`, dan `CATATAN-PAKET.md`, serta potongan `mesin/hitung.py` (semantik `JIKA`) tanpa menjalankan mesin. Penyusun kunci tidak membaca berkas di folder ini. Paket ini mengikuti TAMBAHAN-KUNCI-G: masukan sudah ada dan tidak diubah, bagian P tanpa syarat skenario.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **Koefisien turun kelas** (`L3.PRD02.KOEF_TURUN_KELAS`). Label: "porsi reject kemas dijual turun kelas". Rumus: pengisi `L2.E3.KOEF_IKUTAN[p,b=produk turun kelas,s=pengemasan]`, yaitu porsi dari **masuk tahap pengemasan**. Kebijakan K-23a menulis arti menurut rumus dan memperingatkan bahwa labelnya menyesatkan. Masukan mengisi 0,015–0,025, di bawah reject kemas, jadi cek rendemen tidak negatif. Sama dengan celah 1 di `CATATAN-PAKET.md`; menunggu keputusan pemilik.
2. **Massa pengisi dan minyak tidak ikut rantai rendemen.** Pengisi, bumbu, dan minyak dipakai per kg barang jadi (`RESEP_KELUAR`), sedangkan protein per kg masuk thawing. Akibatnya input produksi hanya massa protein, padahal resep protein bernilai 0,6–0,85 "kg protein per kg masuk tahap pertama" (artinya kabur: kalau massa masuk tahap pertama adalah protein, angkanya seharusnya 1). Rework bentuk hanya mengurangi protein, tidak mengurangi pengisi. Kebijakan K-21 dan K-24 menulisnya apa adanya.
3. **Energi tanpa baris lapis khusus.** Uap di pemasakan (hanya siap saji) dan listrik pembekuan di pengemasan diisi langsung di sel `L2.E3.ENERGI_UNIT`. Harga ketiga jenis energi tetap dari `HARGA_ENERGI_L3`. Kebijakan K-28 memisahkan sumbernya supaya penyusun tidak mencari baris yang tidak ada.
4. **Upah langsung tidak ditelusuri per tahap.** Seluruh biaya SDM LANGSUNG (termasuk biaya shift tambahan pemasakan) dibagi menurut jam orang semua tahap, termasuk tahap berbasis BULANAN. Pembagian `L2.E3.UPAH_PRODUK` tidak dijaga pembagi nol (jumlah jam orang). Wajar untuk masukan ini, tetapi galat bila jam orang kosong.
5. **Persen susut tak terjelaskan sudah dijaga.** `CATATAN-PAKET.md` menyebut 9 galat `L3.PRD02.LOSS_TAK_JELAS` karena pembagian dengan bahan keluar aktual yang kosong. Registry yang sekarang membungkusnya dengan `JIKA(KELUAR_AKTUAL, …, NOL)`, dan mesin menilai kosong sebagai salah, jadi hasilnya nol. Kemungkinan registry dibangun ulang sesudah catatan paket ditulis. Kebijakan K-113 menulis "nol bila bahan keluar aktual kosong". Mandor perlu memastikan dari keluaran mesin.
6. **Baris ganda dan komponen per pak** (celah 4 dan 6 catatan paket): `REND_KUM` dan `REND_PROTEIN_KUM` sama persis; komponen per pak tidak berjumlah ke biaya per pak (kredit produk ikutan tidak punya baris; biaya per pak memakai biaya rata-rata stok). Ditulis di K-111 dan K-112.
7. **Harga produk ikutan bulan berjalan.** NRV (kredit dan nilai masuk persediaan) dan pendapatan memakai harga bulan itu. Harga trimming naik di Maret, sehingga nilai rata-rata persediaan ikutan berbeda dari NRV Maret. Konsisten, tetapi beban pokok ikutan bukan NRV.
8. **"Bulan berikut" di Maret** memakai Maret sendiri (K-03); target stok Maret tidak mencerminkan musim sesudah hari raya. Keterbatasan horizon, bukan salah rumus.
9. **Bagian variabel pool memo (`HPP_VAR`, `OVH_VAR_PRODUK`, `UPAH_VAR_PRODUK`)** hanya dipakai analisis impas lapis umum (L1.7). `HPP_VAR` membagi dengan volume produksi tanpa penjaga. Tidak masuk kunci.
10. **Basis upah diisi dua kali** (atribut `anggota.csv` dan `isian.csv`) dengan nilai sama; menurut MESIN §3.2 isian menang. Tidak berpengaruh.

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †: K-01, K-07, K-08, K-40, K-44, K-45, K-52, K-56, K-58, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-94, K-95, K-96, K-102, K-103.
- K-82, K-84, K-85, K-95, K-96, K-102, K-103: saldo PPN dan utang PPh bertanda di liabilitas modal kerja (`L1.15.MK_LIAB` memuat `SALDO_PPN` dan `UTANG_PPH` tanpa `MAKS`; `MK_ASET` tidak memuat keduanya), pajak tangguhan bertanda di jumlah aset (`TOTAL_ASET` memuat `PAJAK_TANGGUHAN_SALDO` langsung; tidak ada di `TOTAL_LIAB`). Wording mengikuti OPS-64.
- K-44, K-80, K-81, K-90: kerangka penyiap menyebut "biaya tarik dan musnah retur" dan "produk KW" dari paket lain. Registry paket ini tidak punya biaya retur; beban penjualan khusus engine = beban olah dan jual produk ikutan + `BEBAN_JUAL_LAIN` (kosong), dan penjualan sampingan adalah produk ikutan.
- K-94: kerangka tidak memasukkan persediaan produk ikutan; `IF_SALDO_PERSEDIAAN` memuatnya.
- K-07, K-08: tarif pool, biaya shift, harga produk ikutan; "biaya retur per pak" dan "NRV produk KW" dihapus.
- K-45: rujukan amortisasi biaya dibayar di muka K-63 dikoreksi ke K-65. K-65: ditambah sisa masa saldo pembuka (`SISA_MASA_AWAL`, `PREPAID_AMORT_AWAL` dengan batas sisa saldo).
- K-52, K-56, K-58: biaya shift tambahan di upah harian (`IF_UPAH_VARIABEL`); "stasiun" dan "pak" diganti "tahap" dan "kg".
- K-50 dan K-55 hanya dihapus penandanya. Tidak diubah: K-02 sampai K-06, K-09, K-41 sampai K-43, K-51, K-53, K-54, K-57, K-60 sampai K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-91 sampai K-93, K-100, K-101, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: ada.** Cadangan satu shift di pemasakan dan pembekuan. Menurut hitung periksa penulis (`periksa_volume.py`, bukan kunci): pemasakan butuh 406,5 jam lawan 382,7 jam tersedia di Maret (utilisasi 106%), kekurangan 23,8 jam ÷ 191,4 jam per shift = 0,124, dibulatkan ke atas menjadi 1 shift. Januari dan Februari tidak membuka shift; pembekuan tidak pernah.
- **Tarif pool mengikuti kegiatan: ada**, ketiganya diisi (listrik 18.000, air 4.000, pemeliharaan mesin 7.000 per jam mesin).
- Faktor serap: Januari 0,942 (utilisasi penentu 77,3% lawan normal 82%), Februari dan Maret 1. Tahap penentu selalu pemasakan.
- Hidup: enam tahap, rantai rendemen, dua produk ikutan, lima bahan, empat pasangan energi, sepuluh pool, upah JAM, BULANAN, BORONG.
- Netral: kontrak progres, royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV barang jadi, kemasan beredar, aset dan provisi engine, beban penjualan khusus per kanal, tarif borongan per produk, penjualan internal.
- Memo dan cek: semua pos per pak, pembanding aktual, cek massa dan kapasitas.

## 4. Mutasi

23 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). Semua dipilih supaya mengubah angka pada masukan yang ada; tidak ada yang membuat sirkular.

**Kemungkinan hanya tertangkap kunci rinci** (jumlah laporan bisa tetap atau berubah kecil):
- "basis jam orang dan jam mesin tertukar": alokasi pool antarproduk berubah, jumlah alokasi + menganggur tetap; laporan hanya berubah lewat beda biaya rata-rata antarproduk di persediaan.

**Hanya mengubah satu bulan** (lolos bila bulan itu tidak dibandingkan):
- "shift tambahan tidak dibulatkan ke atas" dan "biaya shift tanpa indeks upah": hanya Maret;
- "alokasi pool memakai nilai pool penuh": hanya Januari (faktor serap di bawah 1);
- "faktor serap tanpa batas atas 1": hanya Februari dan Maret.

**Tidak dipakai sebagai mutasi** karena tidak mengubah angka pada masukan ini: batas shift cadangan (`MIN` dengan cadangan; rasio 0,124 dibulatkan tepat sama dengan cadangan 1), utilisasi memakai jam termasuk shift (faktor serap Maret tetap 1; hanya utilisasi penentu yang berubah), nilai rata-rata produk ikutan diganti NRV (sama di Januari dan Februari karena saldo pembuka dinilai pada NRV).

## 5. Cabang tak teruji

Cabang rumus yang tidak tersentuh masukan ini (angka kunci tidak bisa membedakan rumus benar dari salah di cabang ini):
1. Batas shift cadangan mengikat (kebutuhan lebih dari satu shift); shift pembekuan; jam per shift nol.
2. Tahap penentu berganti; utilisasi di bawah normal lebih dari satu bulan.
3. Batas bawah nol pada volume produksi, pembelian bahan, dan penjualan produk ikutan (kemungkinan besar tidak mengikat; mesin tidak dijalankan untuk memastikan).
4. Penanda produk tidak melewati tahap; rendemen tahap kosong (dianggap 1); tarif borongan per produk.
5. Pool dengan jumlah basis nol (dibebankan ke kapasitas menganggur).
6. Harga USD dan kurs; refaksi = 1; semua blok netral K-17; penjualan internal.
7. Semua input skenario (L1.17); bulan berstatus AKTUAL beserta varians produksi dan pembanding aktual.
8. Lapis umum: sisa masa saldo pembuka biaya dibayar di muka, pajak tangguhan tidak nol, PPh final, rugi fiskal, PPh 29, setoran modal, pencairan pinjaman, pengukuran kembali imbalan kerja, uang muka, talangan, derivatif, valas, provisi, alokasi biaya bersama, jumlah orang khusus, batas BPJS selain JP (batas JP mengikat di kelompok UMUM; batas Kesehatan tidak mengikat).
9. Plafon rekening koran mengikat; menurut catatan paket penarikan Maret 473 jt dari plafon 800 jt. Apakah ada bulan pelunasan, dan apakah saldo PPN atau utang PPh menjadi lebih bayar, tidak diketahui penulis (mesin tidak dijalankan); K-71, K-82, dan K-84 sudah menulis kedua arah.

## 6. Alat

- `bangun_kebijakan.py`: membangun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap), `bagian_BE.md`, dan `bagian_OP.md`. Setiap penggantian lapis umum harus kena tepat satu kali.
- `periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT, id saldo awal ada di POS-SALDO, tidak ada id asing atau fungsi rumus di dokumen, rujukan K-nn terdefinisi, POS-RINCI cocok registry, MUTASI terpasang dan terbaca parser.
- `periksa_volume.py`: hitung periksa rencana volume, rantai massa, jam mesin, utilisasi, shift, dan faktor serap dari masukan menurut bagian C. Bukan kunci.
- Catatan untuk mandor: `uji_mutasi_kunci.py` membaca `backtest/PRD-02/MUTASI.csv` (akar paket), sedangkan berkas ini di `tertutup/`. Salin sebelum uji.

## Revisi 11 (jenis `tb`)

- **Berubah:** K-17, K-34, K-95, dan bagian O, subbagian baru "Isi akun TB: biaya konversi yang diserap dan hubungan kontrol". KEBIJAKAN lama disimpan di `tertutup/KEBIJAKAN-sebelum-revisi11.md`.
- **Rakitan:** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN lama. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Suntingan dibuat di potongan dan di perakit (K-95), lalu dirakit ulang.
- **Pos rinci:** tetap (39 baris, semua id masih dihitung mesin).
- **Mutasi:** semua mutasi lama masih terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses" atas `L2.E3.BIAYA_KONVERSI`; mengubah akun BIAYA_DISERAP dan juga biaya produksi. Jumlah kini 24. Ditambahkan langsung ke CSV. Belum diuji dengan mesin.
- **Pemeriksaan (`periksa_rev11.py`):** sel lama 6468 dari 6468 di `hasil.csv` dan 366 dari 366 di `tb_akhir.csv` sama, tanpa pengecualian; akun TB menurut kalimat kebijakan 18 dari 18 (BIAYA_DISERAP dengan dua cara, HPP, IDLE, dua akun hak bahan, tiga bulan); hubungan kontrol 9 dari 9. Komponen diambil dari baris engine, bukan hitung tangan penuh.
- **Keraguan:**
1. IDLE masih mencatat ulang biaya yang sudah ada menurut sifat, menunggu keputusan pemilik soal akun lawan (`REVISI-11b.md` bagian 5).
- **Tidak teruji di masukan ini:** hak ambil-atau-bayar bahan (kosong); varians produksi pada bulan AKTUAL.
