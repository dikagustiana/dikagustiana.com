# CATATAN PENULIS KEBIJAKAN: PRD-11 (engine E3, penggilingan padi dan gandum)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, `masukan/`, dan keluaran mesin lama di `/tmp/s7/a/PRD-11/` (dibuat penyiap; mesin **tidak** dijalankan penulis). Registry L1, L2-E3, L2-IF, BP-SKEMA, POS-LAPORAN, dan POS-SALDO paket ini identik byte demi byte dengan paket PRD-05 (kuncinya cocok penuh 288/288, rinci 345/345, mutasi 24/24), jadi bagian A dan F–N mengikuti `PRD-05/KEBIJAKAN.md` dan B–E ditulis ulang untuk lapis khusus PRD-11.

Pemeriksaan sendiri:
- `hitung_tangan.py` menghitung pos engine E3 dengan cara yang tertulis di bagian B–E langsung dari `masukan/` (nilai lapis umum yang dipakai engine, yaitu biaya SDM per kelompok dan penyusutan PABRIK, diambil dari keluaran lama). Hasil: **354 dari 354 sel cocok** (semua 37 pos rinci engine, 3 pos rinci lapis khusus, kg masuk tahap per produk × tahap, pendapatan neto per produk × kanal; tiga bulan).
- Isi akun TB laba rugi di bagian O.2 dicocokkan ke `tb_akhir.csv` lama untuk 16 akun (kumulatif sejak Januari, tanda): semua cocok.
- `periksa_penulis.py`: semua id di dokumen ada di DAFTAR-INPUT/POS-SALDO/POS-RINCI, semua 154 input engine dan lapis khusus disebut di baris Input, tanpa sisa penanda, tanpa fungsi rumus, semua rujukan K-nn terdefinisi, POS-RINCI cocok registry, semua MUTASI terbaca parser.

## 1. Keraguan dan kemungkinan celah registry

1. **Tempering (celah 1 CATATAN-PAKET).** Gandum menyerap air saat tempering, jadi rendemen tahap itu sebenarnya di atas 1, tetapi cek rendemen menolak rendemen > 1 dan air hanya ada sebagai AKTUAL. Masukan mengisi rendemen pecah tepung = 1. Kebijakan menulisnya apa adanya (K-21).
2. **Satu anggota "kemasan" untuk dua ukuran sak** (5 kg dan 25 kg). Harga kemasan satu angka per sak untuk kedua produk; sak per kg berbeda per produk lewat isi per sak. Harga sak 25 kg kemungkinan lebih mahal. Keputusan pemilik.
3. **PPN beras.** Beras dibebaskan PPN, tetapi porsi kena PPN hanya ada per kanal, jadi masukan mendekatinya dengan bagian tepung di tiap kanal; porsi PPN masukan juga satu angka (0,45), padahal gabah dari petani tidak ber-PPN dan gandum impor ber-PPN. Produk ikutan selalu kena PPN penuh (padahal dedak, sekam, menir lazimnya tidak). Kebijakan menulisnya apa adanya (K-80, K-81).
4. **Biaya shift tambahan dibagi menurut jam orang kedua produk.** Shift Maret dibuka karena jam pengering beras naik (gabah basah), tetapi biayanya masuk biaya SDM LANGSUNG lalu dialokasi ke beras dan tepung menurut jam orang semua tahap (K-33). Tepung ikut menanggung. Mungkin disengaja (sederhana), mungkin celah.
5. **Utilisasi dan faktor serap memakai shift dasar.** Di Maret utilisasi pengeringan 119% (faktor serap dibatasi 1); shift tambahan tidak mengubah utilisasi. Kapasitas unit dan cek kapasitas memakai jam efektif (BP-SKEMA §14), tetapi faktor serap tidak. Konsisten dengan PRD-05, tetapi pemilik perlu memastikan basis kapasitas normal.
6. **Refraksi sebagai pembagi harga.** Harga per kg bersih = harga per kg bayar ÷ (1 − refraksi), dan kg pembelian, stok, dan pemakaian adalah kg bersih. Label "harga per kg bayar" dan cek kg dibayar (memakai kg diterima × (1 − refraksi)) mengisyaratkan bahwa yang dibayar adalah kg sesudah refraksi; bila begitu, harga per kg bersih seharusnya **sama** dengan harga per kg bayar, bukan dibagi lagi. Kemungkinan koreksi ganda. Kebijakan menulisnya apa adanya (K-25).
7. **Biaya gabah kering giling** memakai energi proses **semua** tahap, bukan hanya pengeringan; untuk tepung barisnya memakai bahan gabah (nol), jadi tidak bermakna (celah 5 CATATAN-PAKET). Memo saja.
8. **FSLI energi dan FSLI overhead** sama-sama memuat jumlah energi proses (celah 6). Memo saja; bagian O.1 menyebutnya.
9. **Spread giling** membagi dengan rendemen tahap roller saja, bukan rendemen kumulatif (celah 7). Memo saja.
10. **Susut opname** diisi sebagai persen penghapusan atas stok barang jadi **awal** bulan, bukan atas mutasi atau stok akhir. Ditulis apa adanya (K-23, K-35).
11. **Porsi produk ikutan tidak mengurangi rendemen.** Rendemen dan porsi produk ikutan diisi terpisah; susut tak terpakai = 1 − rendemen − jumlah porsi bisa negatif bila isian tidak konsisten (di masukan ini nol atau positif kecil di semua tahap). Kebijakan menegaskan rendemen tidak dikurangi porsi produk ikutan (beda dengan PRD-05).
12. **Pola PRD-01 belum memuat perlakuan bertanda** (lihat catatan PRD-05 butir 10). Penulis mengikuti `PRD-05/KEBIJAKAN.md`: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset. Di paket ini saldo PPN Februari **lebih bayar**, jadi cabang bertanda teruji (lihat bagian 5).
13. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Sesuai kartu, mutasi ditulis hanya di `tertutup/`; mandor perlu menyalinnya ke `backtest/PRD-11/MUTASI.csv` sebelum menjalankan `uji_mutasi_kunci.py`.

## 2. Kalimat lapis umum yang diubah (bertanda †)
Sama dengan PRD-05 kecuali isi yang khusus paket: K-01 (kg, sak, kWh, satuan bahan bakar), K-07 (daftar tidak diindeks: harga gabah, gandum, kemasan, refraksi), K-08 (skenario bahan sesudah refraksi), K-40 (kg dikirim), K-52 (tahap JAM: pembersihan dan pengeringan serta sortasi dan grading; BORONG: pengemasan; biaya shift Maret; upah engine tanpa shift), K-80 (porsi kena PPN per kanal untuk kedua produk), K-82 (saldo PPN Februari lebih bayar). Tanpa perubahan isi dari PRD-05 tetapi tetap bertanda: K-44, K-45, K-56, K-64, K-65, K-66, K-81, K-84, K-85, K-90, K-94, K-95, K-96, K-102, K-103. K-09 dan K-50 hanya ganti kode paket.

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan potongan, klaim (ritel modern), retur; lima produk ikutan dari tiga tahap dengan saldo awal; alur massa lima tahap; jam mesin, jam orang, utilisasi; **shift tambahan (dibuka Maret di pengeringan)**; pool sepuluh dengan tarif ketiga pool SEMI; faktor serap dan beban kapasitas menganggur (Januari); bahan rata-rata tertimbang dengan refraksi; energi listrik lima tahap dan bahan bakar pengering; upah JAM (dua tahap), BULANAN, BORONG; WIP; barang jadi dengan susut opname.
- Netral (input kosong): kontrak menurut progres, royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, aset dan provisi engine, harga USD, tarif borongan per produk, rework, selisih pemakaian, produk tidak lewat tahap, penjualan internal, beban penjualan khusus.
- Memo: lihat bagian O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 24 baris)
Semua dipilih supaya mengubah angka pada masukan yang ada. Dibanding PRD-05, empat mutasi shift ditambahkan karena shift dibuka di Maret: biaya shift tanpa indeks upah, shift tanpa pembulatan ke atas (0,375 shift), biaya shift tidak diteruskan ke upah lapis umum, dan utilisasi memakai jam termasuk shift tambahan (utilisasi pengeringan Maret turun ke ±0,79 < 0,8 sehingga timbul kapasitas menganggur kecil di Maret). Mutasi lapis khusus: rendemen pengeringan tanpa susut, kemasan per kg tanpa sak rusak, rendemen kemas tanpa kelebihan isi. Mutasi rework dan selisih dosing PRD-05 dibuang (inputnya kosong di sini).
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis):
- semua mengubah biaya produk, persediaan, beban pokok, atau upah, sehingga diperkirakan tertangkap pos laporan;
- yang perubahan laporannya paling kecil dan mungkin hanya tertangkap kunci rinci: "target stok produk ikutan memakai bulan berjalan" (nilai rupiah kecil; tertangkap `VOL_JUAL_IKUTAN`, `SALDO_IKUTAN`), "upah langsung dibagi menurut jam mesin" (memindah upah antarproduk; laporan berubah hanya lewat beda stok akhir), dan "utilisasi memakai jam termasuk shift tambahan" (kapasitas menganggur Maret kecil; tertangkap `IDLE`, `FAKTOR_SERAP`, `UTIL_PENENTU`).

## 5. Cabang tak teruji oleh masukan ini
- Shift: batas shift cadangan tidak mengikat (dibutuhkan tepat 1, cadangan 1); shift lebih dari satu; shift di tahap selain pengeringan; skenario upah atas biaya shift.
- Pool dengan jumlah basis nol ke beban kapasitas menganggur; tarif pool kosong.
- Batas minimal nol pada volume produksi, pembelian bahan, dan produk ikutan terjual (semua positif); pembagi rata-rata nol; harga dengan (1 − refraksi) = 0; isi sak nol; rendemen kosong (dianggap 1); produk tidak lewat tahap; tarif borongan per produk; rework dan selisih pemakaian.
- Rendemen di atas 1 (tempering) dan porsi produk ikutan yang melebihi 1 − rendemen.
- Harga USD dan kurs, revaluasi valas pinjaman, sewa, kas.
- Rekening koran: hanya pelunasan (Januari, sampai saldo habis); penarikan dan batas plafon tidak teruji.
- Bonus dibayar (bulan 12 di luar horizon); THR dibayar Maret teruji.
- PPN lebih bayar **teruji** (Februari); PPh badan lebih bayar, penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final tidak teruji.
- Sisa masa saldo awal biaya dibayar di muka; batas cicilan amortisasi saldo awal tidak mengikat dalam horizon.
- Batas BPJS KES tidak mengikat; batas JP hanya mengikat kelompok UMUM; JHT, JKK, JKM tanpa batas.
- Komisi di kanal selain distributor dan grosir; uang muka pelanggan dan pemasok; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris) dengan label, dimensi, dan satuan disalin dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan bagian engine menurut kebijakan, dibandingkan dengan keluaran mesin lama. Tidak boleh dipakai penyusun kunci (memakai keluaran mesin).

## Revisi 11 (jenis `tb`)

- **Berubah:** K-17, K-34, dan bagian O.2 (Isi akun TB laba rugi). KEBIJAKAN lama disimpan di `tertutup/KEBIJAKAN-sebelum-revisi11.md`.
- **Rakitan:** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN lama. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Suntingan dibuat di potongan, lalu dirakit ulang.
- **Pos rinci:** tetap (40 baris, semua id masih dihitung mesin).
- **Mutasi:** semua mutasi lama masih terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses" atas `L2.E3.BIAYA_KONVERSI`; mengubah akun BIAYA_DISERAP dan juga biaya produksi. Jumlah kini 25. `tulis_mutasi.py` ikut diperbarui. Belum diuji dengan mesin.
- **Pemeriksaan (`periksa_rev11.py`):** sel lama 5115 dari 5115 di `hasil.csv` dan 366 dari 366 di `tb_akhir.csv` sama, tanpa pengecualian; akun TB menurut kalimat kebijakan 18 dari 18 (BIAYA_DISERAP dengan dua cara, HPP, IDLE, dua akun hak bahan, tiga bulan); hubungan kontrol 9 dari 9. Komponen diambil dari baris engine, bukan hitung tangan penuh.
- **Keraguan:**
1. IDLE masih mencatat ulang biaya yang sudah ada menurut sifat, menunggu keputusan pemilik soal akun lawan (`REVISI-11b.md` bagian 5).
- **Tidak teruji di masukan ini:** hak ambil-atau-bayar bahan (kosong); varians produksi pada bulan AKTUAL.
