# CATATAN PENULIS KEBIJAKAN: PRD-16 (engine E3, pabrik baja kecil)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, dan `masukan/` (tanpa mengubahnya). Mesin hitung **tidak** dijalankan. Registry L1, L2-E3, dan L2-IF paket ini identik byte demi byte dengan PRD-05 (yang kuncinya cocok penuh), jadi bagian A dan F–N serta kerangka B–E mengikuti `PRD-05/KEBIJAKAN.md`. Yang ditulis ulang: blok yang hidup di PRD-16 tetapi netral di PRD-05 (kontrak menurut progres, rute produk, shift tambahan yang benar-benar dibuka) dan seluruh lapis khusus.

Pemeriksaan kalimat: `cek_kalimat.py` menghitung ke-40 pos rinci (369 sel, 3 bulan) dengan tangan **menurut kalimat bagian B–E** dari `masukan/`, lalu membandingkannya dengan keluaran mesin yang sudah ada di `/tmp/p16/hasil.csv` (dibangkitkan penyusun workbook sesudah pengganjal dicabut; laba bersih 78,93 / 460,19 / 813,95 jt sama dengan CATATAN-PAKET). Hasil: 0 selisih di atas Rp 0,01. Angka lapis umum yang dipakai sebagai angka jadi (bukan diuji): hari kerja, indeks, biaya SDM per kelompok, penyusutan per tujuan. Perubahan lapis umum khas paket ini diperiksa titik demi titik untuk Januari: PPN keluaran (tanpa pendapatan progres), piutang kanal proyek, komisi, pendapatan bersih: cocok.

## 1. Keraguan dan kemungkinan celah registry

1. **Pendapatan kanal proyek selalu = kemajuan × nilai kontrak (celah 4 paket).** Penagihan kontrak = pendapatan neto **semua produk** kanal proyek, dan pendapatan progres = kemajuan × nilai − penagihan. Jadi pendapatan baja batang dan lembaran yang dikirim ke kontraktor terhapus seluruhnya dari pendapatan; yang tersisa hanya kemajuan kontrak fabrikasi. Beban pokok batang dan lembaran itu tetap diakui. Label lapis khusus menyebut "kontrak proyek fabrikasi". Kebijakan menulisnya apa adanya (K-15a butir 1–2) dan menegaskan akibatnya.
2. **Biaya mengikuti pengiriman, bukan progres (celah 5).** Pendapatan progres masuk laba kotor tanpa biaya: laba kotor Januari tertekan dan Februari–Maret terangkat. Ditulis apa adanya (K-15a butir 4, K-35).
3. **Persen kemajuan adalah kemajuan bulan itu, bukan kumulatif.** Label "kemajuan kontrak proyek bulan berjalan" dan rumus mengalikan persen bulan itu dengan nilai kontrak penuh. Tidak ada batas kemajuan kumulatif 100%. Bila pemilik bermaksud persen kumulatif, angka berubah total. Kebijakan menegaskan "bukan kumulatif".
4. **Potongan lot menaikkan harga.** `POTONGAN_LOT` berlabel "potongan harga lot terima bersyarat" tetapi mengisi `REFAKSI_PCT`, dan engine membagi harga dengan (1 − persen). Billet 9,0 jt menjadi 9,09 jt per ton. Arti yang mungkin dimaksud (harga dikurangi) berlawanan arah. Kebijakan menulis apa adanya dan memberi catatan arti (K-25).
5. **Pekerjaan ulang fabrikasi mengurangi bahan (celah 6).** `ULANG_FAB` mengisi `REWORK_PCT`, yang mengurangi pemakaian plat dan profil; tidak ada biaya kerja ulang di upah, jam, atau ton masuk. Ditulis apa adanya (K-24).
6. **Komisi memakai pendapatan bersih kanal termasuk progres.** `L1.8.KOMISI` memakai antarmuka pendapatan bersih (penjualan + progres), sedangkan piutang dan PPN memakai dasar tagihan. Di masukan ini kanal proyek tanpa komisi, jadi tidak berpengaruh; bila diisi, komisi kanal proyek = persen × kemajuan × nilai kontrak. Ditulis di K-41†.
7. **Kapasitas jam (`KAP_JAM`) tanpa baris lapis 3 (celah 3 / rute no. 20)** dan hanya dipakai cek kapasitas unit. Tidak memengaruhi laporan; kebijakan menyebutnya input cek (K-20).
8. **Utilisasi dan faktor serap memakai jam shift dasar.** Februari–Maret utilisasi mill 101% dan 107% (shift dibuka), faktor serap 1. Bila pemilik ingin utilisasi terhadap jam termasuk shift tambahan, faktor serap tidak berubah (tetap ≥ 0,85) tetapi pos memo utilisasi berubah.
9. **Peta FSLI lapis khusus tidak mengikuti laporan.** FSLI "pendapatan usaha" tanpa pendapatan progres dan scrap; FSLI "penjualan afal" berlabel pendapatan lain-lain padahal laporan menyajikannya di pendapatan bersih. Dicatat di bagian O.
10. **Harga daftar terbentuk untuk baja struktur × distributor** (tanpa volume). Memo saja; tidak ada pendapatan.
11. **Pembagi tanpa penjaga:** `FAKTOR_SERAP` (÷ kapasitas normal), `UPAH_PRODUK` dan `UPAH_VAR_PRODUK` (÷ jumlah jam orang), `VARIANS_P` (÷ jumlah biaya produksi), `HPP_VAR` (÷ volume produksi, memo). Semuanya positif di masukan ini (bagian P(b)).
12. **POS-RINCI tetap empat kolom** (format PRD-01). Kalimat definisi tiap pos (pelajaran gelombang 1) ditulis di KEBIJAKAN bagian O.1, bukan kolom baru, supaya format berkas tidak berubah.
13. **Uji mutasi membaca `MUTASI.csv` di akar paket.** Sesuai kartu, mutasi hanya ditulis di `tertutup/`; mandor perlu menyalinnya ke `backtest/PRD-16/MUTASI.csv` sebelum menjalankan `uji_mutasi_kunci.py`.
14. CATATAN-PAKET menyebut `DAFTAR-INPUT.csv` belum memuat `L2.E3.TIDAK_LEWAT`; berkas yang ada sekarang sudah memuatnya (diperiksa), jadi kebijakan merujuknya.

## 2. Kalimat lapis umum yang diubah (bertanda †)
Sama dengan PRD-05: K-01 (ton, kWh, satuan gas), K-07 (tarif pool, biaya shift; daftar tidak diindeks untuk harga acuan, potongan lot, scrap, nilai kontrak), K-08 (skenario; nilai kontrak tidak terkena), K-40, K-44, K-45, K-52 (tahap JAM = slitting, BORONG = fabrikasi; biaya shift), K-56, K-64, K-65, K-66, K-81, K-82, K-84, K-85, K-94, K-102, K-103.
Khas PRD-16: **K-41** (dasar komisi termasuk pendapatan progres), **K-80** (dasar PPN keluaran tanpa progres), **K-90** (piutang tanpa progres), **K-95** (aset kontrak = aset operasi lain engine), **K-96** (liabilitas kontrak = liabilitas operasi lain engine), **K-100** (pendapatan bersih termasuk progres), **K-103** (aset dan liabilitas kontrak di modal kerja; progres nonkas).
Tanpa tanda tetapi penandanya dihapus: K-50, K-55, K-58. K-09 hanya ditambah "(di PRD-16 kosong)".

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: harga daftar dari acuan, premi, potongan pendek, dan grade; potongan, klaim, retur; kontrak menurut progres (liabilitas Januari–Februari, berbalik ke aset Maret); rute produk (8 pasangan tidak lewat); alur massa; jam mesin, jam orang, utilisasi; **shift tambahan mill dibuka Februari dan Maret** (1 shift, 47,25 jt); pool sepuluh dengan tarif ketiga pool SEMI; faktor serap < 1 (Januari, beban kapasitas menganggur ±45 jt) dan = 1 (Februari–Maret); bahan rata-rata tertimbang dengan potongan lot; energi gas (dengan tunda) dan listrik; upah BULANAN, JAM (slitting), BORONG (fabrikasi); scrap dari tiga tahap; WIP; barang jadi dengan susut opname.
- Netral (input kosong): royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, aset dan provisi engine, harga USD, selisih pakai, tarif borongan per produk, penjualan internal, beban penjualan khusus.
- Memo: lihat bagian O.

## 4. Mutasi (`tertutup/MUTASI.csv`, 26 baris)
Semua dipilih supaya mengubah angka pada masukan yang ada. Kelompok: kontrak (6), rute (1), shift (3), upah (3), lapis khusus (5), engine umum (8). Rumus hasil mutasi terbaca parser (`periksa_penulis.py`).
Perkiraan tangkapan (belum diuji jalan):
- hampir semua mengubah pendapatan, beban pokok, persediaan, atau modal kerja, sehingga diperkirakan tertangkap pos laporan;
- "penagihan kontrak hanya baja struktur" **tidak** mengubah pendapatan bersih (pendapatan kanal proyek tetap = kemajuan × nilai), hanya penagihan, pendapatan progres, dan posisi aset atau liabilitas kontrak; tertangkap lewat aset atau liabilitas modal kerja dan kunci rinci kontrak;
- yang mungkin hanya tertangkap kunci rinci atau perubahan laporannya sangat kecil: "upah langsung dibagi menurut jam mesin" (memindah upah antarproduk; laporan berubah hanya lewat beda stok akhir antarproduk), "aset kontrak mengabaikan liabilitas kontrak awal" (Januari tidak berubah; mulai Februari aset modal kerja naik), "susut opname dari volume jual" (beda beberapa ton).

## 5. Cabang tak teruji oleh masukan ini
- Kontrak: saldo aset kontrak pembuka tidak nol; posisi berbalik dari aset ke liabilitas (yang teruji hanya liabilitas → aset di Maret); komisi di kanal kontrak; skenario harga atau volume pada kanal kontrak; lebih dari satu kanal kontrak.
- Shift tambahan: shift cadangan > 1 (batas min tidak mengikat karena kebutuhan selalu 1 shift); shift di tahap selain mill; kekurangan jam lebih dari satu shift.
- Pool dengan jumlah basis nol ke beban kapasitas menganggur; tarif pool kosong.
- Rendemen kosong untuk tahap yang dilalui (dianggap 1); rendemen terisi di tahap yang tidak dilalui (diabaikan); tarif borongan per produk; selisih pakai; harga USD dan kurs, revaluasi valas.
- Batas minimal nol pada volume produksi, pembelian bahan, dan scrap terjual; pembagi rata-rata nol; (1 − potongan lot) = 0.
- Rekening koran: batas plafon (penarikan Maret 2,17 M di bawah plafon 4 M). Pelunasan penuh (Januari) dan penarikan (Maret) teruji.
- Bonus dibayar (bulan 12, di luar horizon); THR Maret teruji.
- PPh: penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final. (Utang PPh lebih bayar Januari–Februari dan PPN lebih bayar Februari teruji.)
- Batas cicilan amortisasi saldo awal biaya dibayar di muka; sisa masa saldo awal.
- Batas BPJS: KES tidak mengikat (dasar tertinggi 10,5 jt < 12 jt); JP hanya mengikat kelompok UMUM; JHT, JKK, JKM tanpa batas.
- Komisi kanal proyek; listing; uang muka pelanggan dan pemasok; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.

## 6. Alat (`tertutup/`)
- `KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum diubah.
- `bagian_BE.md`, `bagian_OP.md`: bagian B–E dan O–P.
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris; label, dimensi, satuan dari registry).
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: id di dokumen lawan DAFTAR-INPUT/POS-SALDO/POS-RINCI/registry, sisa penanda, fungsi rumus di dokumen, rujukan K-nn, POS-RINCI lawan registry, MUTASI terbaca parser. Hasil terakhir: bersih.
- `cek_kalimat.py`: hitung tangan ke-40 pos rinci menurut kalimat kebijakan, lawan keluaran mesin lama di `/tmp/p16` (boleh untuk penulis, **tidak** untuk penyusun kunci). Hasil terakhir: 0 selisih.

## Revisi 11 (jenis `tb`)

**Berubah:** K-34 (nama "biaya konversi" dan rujukan ke akun BIAYA_DISERAP), K-17 (blok hak ambil-atau-bayar bahan, kosong), dan bagian O.2. Potongan `bagian_BE.md` dan `bagian_OP.md` yang disunting, lalu `bangun_kebijakan.py` dijalankan.

**Rakitan:** sebelum disunting, rakitan sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Naskah lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`.

**Mutasi:** semua mutasi lama masih terpasang. Ditambah satu: "biaya konversi diserap tanpa energi proses" (`L2.E3.BIAYA_KONVERSI`), sehingga menjadi 27. Ditambahkan lewat `tulis_mutasi.py`. Baris itu juga dibaca biaya produksi, jadi mutasinya mengubah akun BIAYA_DISERAP sekaligus persediaan dan beban pokok. Uji tangkap dengan mesin belum dijalankan. `MUTASI.csv` di akar paket belum memuat baris ini.

**Pemeriksaan** (`periksa_rev11.py`):

```
COCOK hasil.csv: 5412 dari 5412 sel lama sama; id baru: ['L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.BIAYA_KONVERSI', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN']
COCOK tb_akhir.csv: 366 dari 366 sel lama sama; id baru: ['BIAYA_DISERAP', 'K3_BEBAN_HAK_BAHAN', 'K3_HAK_BAHAN']
COCOK BIAYA_DISERAP = minus (upah langsung + energi + overhead per produk): 3 dari 3 bulan 
COCOK BIAYA_DISERAP arah kedua (SDM LANGSUNG + energi + pool - menganggur): 3 dari 3 bulan 
COCOK K3_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK K3_BEBAN_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK semua akun TB ada di AKUN-TB.csv
COCOK jumlah akun neraca nol: 3 dari 3 bulan 
COCOK jumlah akun laba rugi + laba bersih kumulatif = saldo IDLE: 3 dari 3 bulan 
      sisa (juta): [44.994, 44.994, 44.994] | BIAYA_DISERAP (juta): [-636.419, -1432.37, -2291.227]
COCOK HPP + AFKIR + HPP_IKUTAN = bahan + konversi - kenaikan persediaan: 3 dari 3 bulan 
COCOK isi akun laba rugi menurut bagian O (akun lain nol): 228 dari 228 sel
COCOK mutasi: 27 dari 27 potongan ada tepat satu kali 
COCOK pos rinci hidup: 40 dari 40 
COCOK baris lama KEBIJAKAN yang diubah: 6, semuanya di K-17, K-34, dan isi akun TB 
SELESAI: semua cocok
```

Nilai BIAYA_DISERAP dihitung dari baris engine menurut kalimat kebijakan, dari dua arah. Ini bukan hitung tangan penuh dari masukan.

**Batas dan keraguan:**
- IDLE tetap tanpa akun lawan. Selisihnya menunggu keputusan pemilik (`REVISI-11b.md` bagian 5).
- Blok hak ambil-atau-bayar bahan kosong, jadi cabangnya tidak teruji di masukan ini.
- Varians produksi nol di bulan BP. Hubungan akun BIAYA_DISERAP dengan varians di bulan aktual tidak teruji.
