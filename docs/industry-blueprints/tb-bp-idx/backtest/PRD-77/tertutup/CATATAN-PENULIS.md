# CATATAN PENULIS KEBIJAKAN: PRD-77 (engine E3 + E5)

Status: usulan. Ditulis dari kolom `rumus` registry paket (`paket/`), `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Mesin hitung **tidak dijalankan**.

Pemeriksaan sendiri: `hitung_tangan.py` menghitung seluruh model (E3, E5, perjanjian, lapis umum, akun TB) dengan Fraction dari `masukan/` menurut kalimat KEBIJAKAN, tanpa membaca registry, lalu membandingkannya dengan keluaran mesin yang **sudah** dibuat mandor di `/tmp/s7/f/PRD-77` (hasil.csv, tb_akhir.csv). Hasil terakhir: **pos laporan 123 dari 123** (41 pos × 3 bulan), **pos rinci dan pos antara 780 dari 780** (termasuk semua 39 pos POS-RINCI × indeks × 3 bulan), **akun TB 471 dari 471** (157 akun × 3 bulan, termasuk akun bernilai nol). Toleransi: 0,01 rupiah atau relatif 1e-12. Tidak ada selisih yang perlu dijelaskan. `periksa_penulis.py` memeriksa id, penanda, nama fungsi rumus, rujukan K-nn, POS-RINCI, dan MUTASI. `lihat_reg.py` hanya alat baca registry + keluaran yang ada.

## 1. Keraguan atas rumus (lima terpenting di atas)

1. **Satuan bercampur MW-jam + kWh (K-121, K-129, K-132, K-145).** Okupansi total E5, basis alokasi pool "satuan terjual" (air dan utilitas, mutu layanan), tarif pool air, dan **lalu lintas untuk amortisasi hak** menjumlah MW-jam kapasitas dengan kWh energi. Untuk okupansi dan pool akibatnya kecil karena kWh mendominasi, tetapi untuk amortisasi hak MW-jam ikut menambah "lalu lintas" (66.960 MW-jam di Januari dibaca sebagai 66.960 kWh). Kebijakan menulisnya apa adanya. Mutasi `lalu lintas hanya kWh` mengubah laporan, jadi kunci akan menangkap bila rumus dibetulkan.
2. **Penerimaan bagian dijamin tidak dikurangi denda ketersediaan (K-142; celah 3 CATATAN-PAKET).** Maret: denda 102,7 juta hanya memotong bagian pendapatan, penerimaan dijamin tetap 15,405 M. Selain itu penerimaan dijamin memakai MW-jam **ditagih** (sesudah overhaul dan derating, = terjual) dan tidak dikalikan skenario harga, sedangkan tarif bagian pendapatan dikalikan skenario harga. Ditulis apa adanya.
3. **Pendapatan konstruksi tanpa margin dikeluarkan dari dasar tagihan, tetapi margin ikut aset keuangan dan hak (K-141 sampai K-143).** Penambahan aset keuangan = pendapatan konstruksi termasuk margin × porsi dijamin; sisanya, juga termasuk margin, menjadi hak. Penambahan hak (termasuk margin dan bunga dikapitalisasi yang nonkas) tampil sebagai pengeluaran arus kas **investasi**, sementara margin itu masuk laba dan ikut arus kas operasi lewat laba bersih. Arus kas operasi dan investasi masing-masing tidak murni kas, walaupun jumlahnya benar. Ditulis apa adanya.
4. **Bunga efektif disajikan di pendapatan (beban) lain-lain (K-142, K-100),** bukan di pendapatan usaha atau beban keuangan, padahal nama akun TB-nya "Pendapatan keuangan – bunga efektif". Laba usaha memuat 14,4 M per bulan bunga efektif. Pos memo lapis khusus "laba kotor per kWh" dan "biaya per kWh" memakai beban pokok **termasuk** beban konstruksi tetapi pendapatan tanpa konstruksi (celah 2 CATATAN-PAKET), sehingga negatif. Hanya memo.
5. **Kekurangan ambil-atau-bayar bahan bakar (K-17a) memakai pembelian, bukan pemakaian,** dan dibebankan pada harga bahan bakar efektif bulan itu; utangnya dihitung ulang tiap bulan dari kekurangan bulan itu (bukan bergulir), jadi utang Januari dianggap lunas di Februari tanpa baris pembayaran eksplisit. Kekurangan Januari terjadi karena target stok Januari memakai pemakaian Februari yang rendah (dispatch 38 juta kWh). Kekurangan tidak masuk persediaan dan tidak kena PPN. Ditulis apa adanya.
6. Permintaan kapasitas (K-121) memakai hari kalender dan kapasitas terbukti penuh, sedangkan kapasitas dikurangi overhaul/derating; kapasitas "ditolak" 6.480 / 3.720 MW-jam Februari/Maret hanya memo, tetapi tagihan kapasitas memakai terjual (= kapasitas). Baris `PERMINTAAN_KAPASITAS` tanpa selektor kanal (celah 1 CATATAN-PAKET): dengan satu kanal tidak berdampak.
7. Deplesi komponen utama (K-17b) memakai saldo **akhir bulan lalu** ÷ sisa umur yang diisi tetap 36 bulan setiap bulan (bukan berkurang), sehingga deplesi bukan garis lurus atas harga perolehan: saldo menurun geometris. Penghapusan komponen lama (2,5 M) diambil dari saldo yang sama dan ikut penyusutan total (EBITDA). Ditulis apa adanya.
8. Provisi pembongkaran (K-17c): penambahan bulanan = (estimasi NK − saldo akhir bulan lalu) ÷ sisa bulan; akresi memakai saldo akhir bulan lalu. Saldo sudah 30 M (dekat estimasi 31,5 M), sehingga penambahan kecil dan menurun. Tidak ada aset pembongkaran lawan (biaya langsung ke beban pokok). Ditulis apa adanya.
9. Kerugian kredit ekspektasian atas aset keuangan (K-147) hanya memo (≈5 M), tidak dibukukan.
10. Porsi biaya bersama E3 dan E5 diisi terpisah (K-153) dan tidak dipaksa berjumlah 1 (CATATAN-PAKET uji ubah kasus 2: 85/10 tidak utuh). Di masukan ini 0,85 + 0,15 = 1.
11. Bunga dikapitalisasi (K-144) dibatasi bunga pinjaman bulan itu tetapi dihitung dari saldo hak (bukan dari pengeluaran konstruksi yang memenuhi syarat); `BUNGA_KAPITAL` atas seluruh hak (OPS-75, sudah dikenal). Akun TB bunga bank tetap bruto.
12. Utang kontraktor (K-141) dihitung ulang tiap bulan dari biaya bulan itu; saldo pembuka 14 M tidak dibayar eksplisit, ia "hilang" lewat perubahan modal kerja Januari.

## 2. Kemungkinan celah registry (tidak diubah; kebijakan menggambarkan rumus apa adanya)

- Celah 1–3 CATATAN-PAKET (selektor kanal permintaan kapasitas; memo laba kotor per kWh memuat beban konstruksi; denda tidak memotong bagian dijamin) — lihat butir 1.2, 1.4, 1.6.
- Satuan bercampur pada okupansi total, basis pool, dan lalu lintas amortisasi hak (butir 1.1). Lalu lintas amortisasi seharusnya memakai satuan yang sama dengan sisa lalu lintas proyeksi (kWh).
- Aset keuangan perjanjian berada di aset modal kerja (lewat aset operasi lain engine), sehingga perubahannya, termasuk bunga efektif nonkas, berada di arus kas operasi; penambahan hak di investasi. Kebijakan mengikuti registry (dicatat di CATATAN-PAKET sebagai keputusan pemilik).
- Pos memo margin per kWh E3 dan margin persen membagi pendapatan nol tanpa penjaga (galat memo, bukan laporan).
- Pembagi tanpa penjaga yang tidak nol di masukan ini: rendemen neto E3, faktor kapasitas normal kedua engine, jumlah jam orang E3 dan E5 (upah langsung).

## 3. Kalimat lapis umum yang diubah (†)

K-01, K-07, K-08, K-09, K-40, K-41, K-44, K-52, K-58, K-62, K-65, K-66, K-68, K-70, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-92, K-94, K-95, K-96, K-100, K-101, K-102, K-103, K-104.
- K-82, K-84, K-85, K-95, K-96, K-102 diganti dengan perlakuan **bertanda** sesuai rumus L1 (kerangka penyiap masih memuat "lebih bayar disajikan sebagai aset"). Saldo PPN lebih bayar Februari (−1,71 M) dan Maret (−1,55 M) teruji; pajak tangguhan negatif (−2,4 sampai −2,5 M) mengurangi jumlah aset, teruji.
- K-65: saldo pembuka biaya dibayar di muka diamortisasi dengan sisa masa (kosong → masa manfaat) dan dibatasi sisa saldo; kerangka lama tidak menyebut batas itu.
- K-68: kas dibatasi lain **hidup** (45 → 46 → 46 → 47 M); kenaikan di arus kas investasi. Kerangka lama "tidak dipakai".
- K-05: hari libur kosong (penanda saja tidak ada; kalimat diperjelas).
- Penanda saja yang dihapus (isi tetap): K-50, K-55, K-56.

## 4. Mutasi (`MUTASI.csv`, 20 baris)

`buat_mutasi.py` memeriksa bahwa `lama` ada **tepat sekali** di rumus baris `id` dan rumus hasil terbaca parser mesin (parser saja). `bukti_mutasi.py` menghitung ulang tiap mutasi dengan `hitung_tangan.py` (kebijakan diubah setempat sesuai mutasi; mesin tidak dijalankan) dan menghitung pos yang berubah > 1 rupiah:

| Mutasi | Pos laporan | Akun TB | Pos rinci |
|---|---|---|---|
| tarif kapasitas tanpa porsi dijamin | 68 | 32 | 6 |
| indeks energi tanpa indeks bahan bakar | 67 | 33 | 9 |
| ditagih tanpa minimum | 39 | 18 | 3 |
| penerimaan dijamin atas permintaan | 22 | 8 | 5 |
| aset keuangan tanpa margin | 40 | 14 | 5 |
| hak tanpa bunga kapital | 58 | 18 | 11 |
| bunga kapital tarif tahunan | 54 | 15 | 12 |
| amortisasi tanpa penambahan bulan itu | 51 | 15 | 11 |
| lalu lintas hanya kWh | 51 | 15 | 11 |
| utang kontraktor tanpa PPN | 16 | 6 | 3 |
| pendapatan tanpa konstruksi | 55 | 14 | 0 |
| henti tanpa henti paksa | **0** | 4 | 10 |
| rendemen tanpa pemakaian sendiri | 76 | 65 | 47 |
| potongan mutu menaikkan harga | 64 | 30 | 13 |
| ambil-atau-bayar atas pemakaian | 45 | 17 | 4 |
| deplesi tanpa penghapusan komponen | 30 | 10 | 4 |
| provisi bongkar atas estimasi penuh | 44 | 17 | 9 |
| akresi bongkar tahunan | 41 | 17 | 7 |
| pool pemeliharaan mesin memuat bagian bertarif | 53 | 20 | 10 |
| upah langsung pembangkit tanpa porsi bersama | 53 | 15 | 9 |

Catatan:
- **Tidak tertangkap pos laporan, hanya akun TB dan rinci:** `henti tanpa henti paksa`. Ia hanya mengubah faktor serap E3 Februari; beban kapasitas menganggur dan overhead produk berpindah di dalam beban pokok bulan yang sama (tidak ada persediaan barang jadi), jadi beban pokok total tidak berubah. Tertangkap lewat akun `IDLE` dan `HPP` serta POS-RINCI (`HENTI_TOTAL_PCT`, `JAM_TERSEDIA`, `FAKTOR_SERAP`, `OVH_PRODUK`, `IDLE`, `BIAYA_PROD`).
- `pendapatan tanpa konstruksi` tidak mengubah pos rinci (konstruksi tetap dihitung), tetapi mengubah pendapatan, laba, dan akun saldo laba.
- Tarif pool E3 diuji lewat `pool pemeliharaan mesin memuat bagian bertarif` (bagian bertarif masuk pemisahan variabel/tetap dan faktor serap sekaligus tetap dibebankan langsung). Blok shift E3 tidak bisa diuji (shift cadangan kosong: mutasi tidak mengubah angka).
- `uji_mutasi_kunci.py` membaca `backtest/PRD-77/MUTASI.csv`, sedangkan berkas ini ada di `tertutup/`; mandor perlu menyalin sebelum menjalankan.

## 5. Cabang tak teruji oleh masukan ini

E3:
- Shift tambahan (shift cadangan dan biaya shift kosong): biaya shift, jam efektif, dan kenaikan jumlah operator tidak teruji.
- Upah harian dan borongan (semua BULANAN); stok barang jadi, barang dalam proses, afkir, proses ulang, pemakaian per barang jadi, refaksi, harga USD.
- Pool dengan jumlah basis nol (seluruhnya ke beban kapasitas menganggur): tidak terjadi; hanya satu produk, sehingga pembagian antarproduk tidak teruji.
- Pool listrik pembangkit bagian dasar kosong (hanya bagian bertarif).
- Kekurangan ambil-atau-bayar hanya Januari; batas nol (pembelian di atas minimum) teruji Februari dan Maret.
- Pembelian bahan dibatasi nol (stok awal melebihi pemakaian + target): tidak terjadi.
- Provisi pembongkaran dengan estimasi di bawah saldo (penambahan nol oleh batas max): tidak terjadi. Sisa bulan nol: tidak terjadi.
- Pendapatan E3, potongan, klaim, retur, porsi internal: kosong (E3 tanpa pendapatan).

E5:
- Permintaan melebihi kapasitas teruji untuk tipe kapasitas (Februari overhaul, Maret derating) dengan **satu** kanal; pembagian pro rata antarkanal tidak teruji.
- Minimum ditagih energi mengikat hanya Februari.
- Denda ketersediaan hanya Maret; sengketa hanya energi; keduanya tidak pernah bersamaan pada tipe yang sama (urutan "klaim atas kotor − potongan" tidak teruji).
- Batas bunga dikapitalisasi oleh jumlah bunga pinjaman: tidak mengikat. Bagian lalu lintas amortisasi dibatasi 1: tidak mengikat. Sisa bulan/lalu lintas kosong: tidak terjadi.
- Model konsesi lain (ASET_TAKBERWUJUD, ASET_KEUANGAN murni), kewajiban konsesi dan akresinya, bagi hasil, provisi pemeliharaan besar, kompensasi, denda hari, biaya layanan pembayaran, konten: kosong.
- Layanan tambahan, pendapatan diterima di muka, uang jaminan, pungutan, sewa garis lurus, insentif, properti investasi, beban penjualan khusus E5, upah harian dan borongan E5: kosong.
- Faktor serap E5 < 1 hanya Februari.

Lapis umum:
- Revolver hanya ditarik (Maret, 20,6 M); cabang pelunasan revolver (kas di atas minimum dengan saldo revolver awal > 0) dan batas plafon tidak teruji.
- Utang PPh lebih bayar tidak terjadi (positif tiga bulan); PPh tahun berjalan nol (laba kumulatif negatif) tidak terjadi.
- Pelepasan aset (Maret, rugi) dan aset baru siap pakai (Maret) teruji; aset dengan umur habis di horizon tidak ada.
- Pinjaman berjangka tanpa pencairan; setoran modal kosong; uang muka pelanggan dan pemasok kosong; komisi, ongkos kirim, promosi, listing kosong; valas kosong; skenario kosong.
- THR dibayar Maret (bulan THR = 3) teruji; bonus tidak dibayar di horizon (bulan 12).

## 6. Yang belum selesai

Tidak ada untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi mesin (mandor) belum dibuat.

# Revisi 11 (22 Des 2026)

**Yang diubah.** KEBIJAKAN paket ini tidak punya perakit, jadi disunting langsung: K-17, K-17b, K-34, K-37, K-81, K-95, K-134, K-141, K-144, tabel ekspor K-155, O.1 (`DEPLESI_KOMPONEN`, `UTANG_KONTRAKTOR`), dan O.2. Tidak ada bahan paket lain yang perlu dibekukan. KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan** (`hitung_tangan.py` diperbarui; mesin tidak dijalankan), lawan `/tmp/s7/f/PRD-77` sesudah revisi: pos laporan 123 dari 123, pos rinci dan pos antara 783 dari 783, akun TB 483 dari 483. Hubungan kontrol TB cocok di ketiga bulan, dari hitung tangan maupun dari TB mesin: neraca nol, dan laba rugi + laba kumulatif = `IDLE`.

**Mutasi:** 24 baris. Mutasi `utang kontraktor tanpa PPN` diperbaiki: potongannya kini mencakup hari utang, sehingga muncul tepat satu kali dan hanya mengenai cabang yang mengikat. Empat ditambah. Dampak menurut `bukti_mutasi.py`:

| Mutasi | Pos laporan | Akun TB | Pos rinci |
|---|---|---|---|
| utang kontraktor tanpa PPN (diperbaiki) | 16 | 6 | 3 |
| batas utang kontraktor tanpa saldo awal | 16 | 6 | 3 |
| sisa umur komponen tidak termasuk bulan berjalan | 45 | 15 | 6 |
| biaya konversi pembangkit tanpa energi proses | 53 | 18 | 6 |
| bahan baca meter menurut satuan ditagih | 26 | 10 | 2 |

Bunga dikapitalisasi sudah diuji mutasi lama `bunga kapital tarif tahunan`, yang kini juga mengubah `KAPITALISASI_BUNGA`. Angka akun di tabel bagian 4 di atas adalah keadaan sebelum revisi 11; beberapa mutasi kini mengubah lebih banyak akun. Uji dengan mesin dilakukan mandor.

**Keraguan.**
1. Butir 1.7 (deplesi menurun geometris) selesai untuk sisa umur. Yang tersisa: komponen baru Februari (9 M) memakai sisa umur komponen lama, bukan umurnya sendiri. Isian harus diturunkan sendiri oleh pengisi tiap bulan; tidak ada cek bila lupa.
2. Hari utang kontraktor 45 lebih panjang daripada satu bulan, tetapi utang tetap dihitung dari biaya bulan itu saja. Batas baru hanya mencegah pembayaran negatif; bagian di atas satu bulan seharusnya berasal dari tagihan bulan lalu.
3. Upah, energi, dan overhead E5 tidak masuk `BIAYA_DISERAP`, karena E5 tidak membentuk persediaan. Akun `HPP` jadi mencampur biaya penuh listrik E3 dengan bahan saja dari E5.

**Cabang tak teruji baru:** hak ambil-atau-bayar bahan (pembayaran, pemakaian, hangus, saldo); batas utang kontraktor yang mengikat; bahan layanan tambahan E5 di akun `HPP`.
