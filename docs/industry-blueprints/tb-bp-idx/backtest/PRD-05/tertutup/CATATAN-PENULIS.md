# CATATAN PENULIS KEBIJAKAN: PRD-05 (engine E3, pabrik pakan ternak)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, dan `masukan/` (tanpa mengubahnya). Mesin hitung **tidak** dijalankan; `periksa_penulis.py` hanya memakai parser rumus (`mesin/rumus.py`) untuk memastikan rumus hasil mutasi terbaca. Registry L1, L2-E3, dan L2-IF paket ini identik byte demi byte dengan paket PRD-01, jadi bagian B–E mengikuti PRD-01 dan diganti di bagian yang berbeda karena lapis khusus PRD-05.

## 1. Keraguan dan kemungkinan celah registry

1. **Kadar air sebagai refaksi persen.** `L3.PRD05.KA_BAHAN` berlabel "kadar air bahan basah", tetapi mengisi `L2.E3.REFAKSI_PCT[jagung]`; harga per ton bersih = harga dasar ÷ (1 − KA). Masukan mengisi 3–5% (susut sampai kadar simpan, bukan kadar air penuh). Di saat yang sama `REFAKSI_RP` juga mengoreksi kadar air lewat potongan harga. Dua koreksi untuk satu gejala; arti keduanya perlu diputuskan pemilik. Kebijakan menulisnya apa adanya (K-25) dan menyebut KA sebagai "susut kadar air".
2. **Satuan bercampur di label registry** (per kg lawan per ton: HARGA_JAGUNG, BBM_DRYER, PORSI_FORMULA, baris AKTUAL). Kebijakan menetapkan ton untuk semua (K-01), sesuai masukan. Biaya pengering = bahan bakar per ton basah × harga, ditambahkan ke harga per ton basah, lalu ikut dibagi (1 − KA): biaya pengering ikut "digrossup" oleh susut. Mungkin disengaja.
3. **Formula per ton campuran dipakai per ton masuk penggilingan.** `RESEP_MASUK` dikalikan input produksi (ton masuk tahap pertama), bukan ton masuk pencampuran. Selisihnya rendemen giling (loss + debu, ±1,2–1,5%). Ditulis apa adanya (K-24).
4. **Fines menggantikan bahan baru.** `FINES` mengisi `REWORK_PCT`, yang mengurangi pemakaian bahan formula; fines tidak menambah jam atau ton masuk pellet mill. Secara proses, fines yang kembali ke pellet mill menambah beban mesin, bukan menghemat bahan. Kemungkinan salah petik; ditulis apa adanya (K-24).
5. **Pembagi tanpa penjaga:** `FAKTOR_SERAP` (÷ kapasitas normal), `UPAH_PRODUK` dan `UPAH_VAR_PRODUK` (÷ jumlah jam orang), `VARIANS_P` (÷ jumlah biaya produksi), `HPP_VAR` (÷ volume produksi per produk, memo). Semuanya positif di masukan ini; tercatat di bagian P(b).
6. **Pos memo bertitel pos laporan.** `SELISIH_FORMULA_RP` (fsli "Barang dalam proses") dan `SELISIH_SHRINK_RP` (fsli "Beban pokok – varians") tidak tersambung ke BDP atau HPP, nol di BP. Bagian O menyatakannya.
7. **Laju pellet mill hanya ke kapasitas cek.** `LAJU_PELET` mengisi `KAP_JAM` pelet, sedangkan jam mesin pelet per ton (1/3) diisi terpisah di engine. Tidak ada keterkaitan otomatis; perubahan laju tidak mengubah laporan, kecuali penyusun juga mengubah jam mesin per ton.
8. **Energi tahap pencampuran dan pengemasan** tidak punya baris lapis khusus dan isian engine kosong, jadi nol. Kebijakan menyebutnya (K-28).
9. **PPN pakan.** Pakan ternak umumnya dibebaskan PPN; masukan memakai porsi kena PPN 1 di semua kanal dan produk ikutan selalu kena PPN penuh (tanpa porsi kanal). Ditulis apa adanya (K-80). Keputusan pemilik.
10. **Kebijakan PRD-01 sebagai pola belum memuat perlakuan bertanda.** Kartu menyebut K-82/84/85/95/96/102 di `PRD-01/KEBIJAKAN.md` sudah dicocokkan ke rumus L1, tetapi berkas itu masih memuat kalimat lama (lebih bayar disajikan sebagai aset, liabilitas pajak tangguhan tersendiri). Penulis mengikuti rumus L1 (`L1.15.MK_ASET`, `MK_LIAB`, `TOTAL_ASET`, `TOTAL_LIAB`) dan pola `OPS-67`: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset.
11. **Nilai kini sewa dihitung ulang tiap bulan** dari pembayaran sewa bulan itu (`MESIN.md` T-06), jadi penyusutan hak guna tiap bulan bergantung pada isian pembayaran bulan itu. Masukan mengisi 40 jt di Februari dan Maret (sama), jadi tidak berpengaruh. Kebijakan menyebutnya (K-64†).
12. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Sesuai kartu, mutasi ditulis hanya di `tertutup/`; mandor perlu menyalinnya ke `backtest/PRD-05/MUTASI.csv` sebelum menjalankan `uji_mutasi_kunci.py`.

## 2. Kalimat lapis umum yang diubah (bertanda †)
K-01 (ton, lembar, kWh), K-07 (tarif pool diindeks inflasi; biaya shift diindeks upah; daftar tidak diindeks), K-08 (skenario harga ke produk ikutan, energi ke bagian bertarif listrik, upah ke biaya shift), K-40 (ton dikirim), K-44 (beban olah dan jual produk ikutan; tanpa biaya retur), K-45 (rujukan amortisasi K-65, bukan K-63), K-52 (biaya shift, tahap JAM/BORONG paket ini, tarif borongan per produk), K-56 (utang gaji memuat biaya shift), K-64 (nilai kini dihitung ulang bulanan), K-65 (sisa masa saldo awal dan batas cicilan), K-66 (dasar akrual memuat bagian bertarif pool), K-80 (produk ikutan), K-81 (beban olah ikutan; pool bertarif), K-82, K-84, K-85, K-95, K-96, K-102 (saldo bertanda), K-90 (produk ikutan tanpa piutang), K-94 (persediaan produk ikutan), K-103 (tanpa pajak dibayar di muka di aset modal kerja). Tanpa tanda tetapi penandanya dihapus: K-50 (tambah satu kalimat cek), K-55, K-58. K-09 hanya ditambah "(di PRD-05 kosong)".

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan potongan, klaim, retur; produk ikutan (satu jenis, saldo awal, terjual); alur massa empat tahap; jam mesin, jam orang, utilisasi; pool sepuluh dengan tarif ketiga pool SEMI; faktor serap dan beban kapasitas menganggur (Januari); bahan rata-rata tertimbang dengan susut kadar air; energi listrik dan uap; upah JAM, BULANAN, BORONG; WIP; barang jadi dengan penghapusan.
- Hidup tetapi tidak terpicu: shift tambahan (cadangan 1 shift di pelet, tidak dibuka karena jam mesin < jam tersedia shift dasar).
- Netral (input kosong): kontrak menurut progres, royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, aset dan provisi engine, harga USD, tarif borongan per produk, produk tidak lewat tahap, penjualan internal, beban penjualan khusus.
- Memo: lihat bagian O.

## 4. Mutasi (`tertutup/MUTASI.csv`, 24 baris)
Semua dipilih supaya mengubah angka pada masukan yang ada (cabang yang hanya hidup bila shift dibuka, seperti pembulatan shift dan faktor serap dengan jam efektif, sengaja **tidak** dimasukkan karena tidak mengubah angka). Mutasi lapis khusus: tanpa biaya pengering, refaksi Rp ditambahkan, rendemen giling tanpa debu, rendemen kemas tanpa kelebihan berat, rendemen pelet memakai fines.
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis):
- semua mengubah biaya produk atau persediaan, sehingga diperkirakan tertangkap pos laporan (beban pokok, persediaan lewat aset modal kerja, laba);
- yang perubahan laporannya paling kecil dan mungkin hanya tertangkap kunci rinci: "upah langsung dibagi menurut jam mesin" (hanya memindah upah antarproduk; jumlah laporan berubah hanya lewat beda stok akhir antarproduk), "tarif listrik memakai jam orang" (terutama `POOL_LISTRIK_GERAK` dan `OVH_GERAK`), dan "target stok produk ikutan memakai bulan berjalan" (nilai rupiah produk ikutan kecil, ±Rp 1–3 jt per bulan).

## 5. Cabang tak teruji oleh masukan ini
- Shift tambahan dibuka: pembulatan ke atas, batas shift cadangan, biaya shift di upah harian, utang gaji, dan upah langsung; jam tersedia efektif di cek kapasitas.
- Faktor serap tepat 1 di Februari dan Maret (batas min terpakai); di atas 1 tidak mungkin. Pool dengan jumlah basis nol ke beban kapasitas menganggur.
- Batas minimal nol pada volume produksi, pembelian bahan, dan produk ikutan terjual; pembagi rata-rata nol; harga jagung dengan (1 − KA) = 0; rendemen kosong (dianggap 1); produk tidak lewat tahap; tarif borongan per produk.
- Harga USD dan kurs, revaluasi valas pinjaman, sewa, kas.
- Rekening koran: hanya pelunasan (Januari, sampai saldo habis); penarikan dan batas plafon tidak teruji.
- Bonus dibayar (bulan 12 di luar horizon); THR dibayar Maret teruji.
- PPh tahun berjalan dengan penghasilan kena pajak negatif, rugi fiskal awal, PPh 29; PPN atau PPh lebih bayar (perkiraan kasar penulis: saldo PPN tetap kurang bayar dan utang PPh positif di ketiga bulan, tidak dihitung mesin); pajak tangguhan; PPh final.
- Batas cicilan amortisasi saldo awal biaya dibayar di muka; sisa masa saldo awal.
- Batas BPJS KES tidak mengikat (dasar upah tertinggi 10,5 jt < 12 jt); batas JP hanya mengikat kelompok UMUM (10,5 jt > 10 jt); JHT, JKK, JKM tanpa batas (cabang "batas diisi dan mengikat" untuk program itu tidak teruji).
- Komisi di kanal selain distributor; listing; uang muka pelanggan dan pemasok; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.
- Energi tahap pencampuran dan pengemasan; tarif pool kosong.

## 6. Alat
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (39 baris) dengan label, dimensi, dan satuan disalin dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: memeriksa id di dokumen terhadap DAFTAR-INPUT/POS-SALDO/POS-RINCI/registry, sisa penanda, fungsi rumus di dokumen, rujukan K-nn, POS-RINCI lawan registry, dan MUTASI terbaca parser. Hasil terakhir: semua bersih.

## Revisi 11 (jenis `tb`)

- **Berubah:** K-17, K-34, dan bagian O, subbagian baru "Isi akun TB: biaya konversi yang diserap dan hubungan kontrol". KEBIJAKAN lama disimpan di `tertutup/KEBIJAKAN-sebelum-revisi11.md`.
- **Rakitan:** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN lama. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Suntingan dibuat di potongan, lalu dirakit ulang.
- **Pos rinci:** tetap (39 baris, semua id masih dihitung mesin).
- **Mutasi:** semua mutasi lama masih terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses" atas `L2.E3.BIAYA_KONVERSI`; mengubah akun BIAYA_DISERAP dan juga biaya produksi. Jumlah kini 25. `tulis_mutasi.py` ikut diperbarui. Belum diuji dengan mesin.
- **Pemeriksaan (`periksa_rev11.py`):** sel lama 5316 dari 5316 di `hasil.csv` dan 366 dari 366 di `tb_akhir.csv` sama, tanpa pengecualian; akun TB menurut kalimat kebijakan 18 dari 18 (BIAYA_DISERAP dengan dua cara, HPP, IDLE, dua akun hak bahan, tiga bulan); hubungan kontrol 9 dari 9. Komponen diambil dari baris engine, bukan hitung tangan penuh.
- **Keraguan:**
1. IDLE masih mencatat ulang biaya yang sudah ada menurut sifat, menunggu keputusan pemilik soal akun lawan (`REVISI-11b.md` bagian 5).
- **Tidak teruji di masukan ini:** hak ambil-atau-bayar bahan (kosong); varians produksi pada bulan AKTUAL.
