# CATATAN PENULIS KEBIJAKAN: PRD-07 (engine E4)

Status: usulan. Penulis membaca rumus registry; penyusun kunci tidak. Mesin hitung tidak dijalankan.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **Engine E4 tidak punya blok shift tambahan.** Tidak ada `BULAT_ATAS`, shift cadangan, atau biaya shift di registry-L2-E4. K-22a menyatakannya; syarat skenario nomor 16 kosong; MUTASI tidak punya mutasi shift. Pengganti terdekat: mutasi `JAM_ORANG_TERSEDIA` (hari kalender menggantikan hari kerja), yang mengubah jam kurang dan upah harian.
2. **Blok tarif pool ada, dua pool** (`POOL_LISTRIK_TARIF`, `POOL_SANITASI_TARIF`), keduanya per ekor-hari. Jumlah basis tarif adalah `JUMLAH_h(EKOR_HARI[h])` (semua kelompok), sedangkan utilisasi dan upah borongan memakai `EKOR_HARI_S` (hanya kelompok yang punya penempatan pen). Dua jumlah itu beda bila ada kelompok tanpa penempatan; K-18 mewajibkan penempatan supaya tidak timbul.
3. **Umur dan bobot di-reset pada bulan ada ekor masuk** (`UMUR`, `BOBOT`: cabang `SAMA(MASUK, NOL)`). Bila kelompok yang sudah berisi menerima ekor baru, umur dan bobot seluruh kelompok menjadi angka ekor masuk; populasi lama tidak dirata-ratakan. Akibatnya bobot hidup, nilai wajar, bobot dipanen, dan sisa hari produksi (amortisasi) bisa melompat. Tampak sebagai celah registry (kohort dimaksudkan "masuk bersama"). K-21 menulisnya apa adanya dan syarat 3 sengaja mengujinya.
4. **Pembagi tanpa penjaga yang mematikan laporan:**
   - `BIAYA_EKOR` dibagi `AWAL(POP) + MASUK`: kelompok yang dipanen habis (populasi nol) membuat bulan berikutnya galat dan merambat ke aset biologis, beban pokok, dan neraca. Kohort biologis secara alami berakhir, jadi ini celah nyata;
   - `HPP_KG` dibagi `AWAL(STOK_KG) + PROD_KG_P`: produk tanpa stok dan tanpa produksi pada suatu bulan → galat. Karena stok target memakai produksi bulan itu, bulan tanpa produksi mengosongkan stok, sehingga dua bulan berturut tanpa panen sudah cukup;
   - `HARGA_RATA` dibagi `AWAL(STOK_UNIT) + BELI_UNIT`, juga untuk bahan yang tidak dipakai;
   - `ALOKASI` dibagi `JUMLAH_h(DRIVER_KOHORT)`: pool 8 berbasis keluaran kg, jadi bulan tanpa susu dan tanpa panen → galat;
   - `UTIL_RATA`, `FAKTOR_SERAP` (`KAP_NORMAL`), `UPAH_H`, `VARIANS_H` (dibagi jumlah biaya kelompok walau varians nol), dan `L3.PRD07.HARGA_JUAL` (berat per liter `kelompok induk perah`).
   Semua ditulis di bagian P. Hanya `OVH_GERAK` yang punya penjaga.
5. **Pos memo yang bisa galat tanpa memengaruhi laporan:** `DEPLESI_KUM` (÷ ekor masuk kumulatif), `FCR` dan `L3.PRD07.FCR_HIDUP` (÷ pertambahan bobot, nol untuk induk yang bobotnya tetap), `HARGA_NETO` (÷ volume jual), `L3.PRD07.BIAYA_BAKALAN_KG_MASUK` (÷ bobot tiba, nol pada kelompok atau bulan tanpa isian bobot kirim), `L3.PRD07.BIAYA_KG_HIDUP`, `BIAYA_KG_JUAL`, `BIAYA_PER_LITER`. Bagian O memberi tahu penyusun kunci; belum diuji apakah galat memo ini mengganggu keluaran mesin (ringkas, galat.csv) di luar sel itu sendiri.
6. **Penempatan pen sebagai teks per bulan.** `KANDANG_H` diisi `L3.PRD07.PEN_KELOMPOK` lewat `masuk_ke`; saringan `[h: L2.E4.KANDANG_H=s]` membandingkan teks itu dengan nama anggota pen. Menurut kode mesin nilainya dibaca per bulan dari isian lapis 3 (atau atribut `anggota.csv` bila isian kosong). Syarat 6 meminta satu kelompok pindah pen; ini belum pernah diuji di paket lain.
7. **Harga susu dibagi berat per liter satu kelompok bernama tetap** (`[h=kelompok induk perah]`). Bila kelompok lain (kambing) juga menghasilkan susu dengan berat per liter berbeda, kg susunya memakai berat sendiri tetapi harganya memakai berat sapi perah. Ditulis apa adanya (K-11).
8. **Pembelian ternak masuk "pembelian bahan"** (`IF_BELI`), sehingga ikut PPN masukan dengan porsi yang sama dan utang usaha dengan hari yang sama dengan pakan. Dihitung dari ekor bruto (termasuk mati saat tiba) dan bobot **kirim**. Induk perah pun lewat jalur ini: tidak ada arus kas investasi untuk aset biologis; pembeliannya di arus kas operasi lewat perubahan aset modal kerja. Ditulis apa adanya (K-28, K-81, K-91, K-103).
9. **Amortisasi aset biologis bukan penyusutan** (`IF_PENY_LAIN` nol), jadi tidak ditambahkan kembali di EBITDA dan arus kas; netral lewat modal kerja. Keuntungan nilai wajar masuk lain-lain (di atas laba usaha) tanpa baris penyesuaian nonkas sendiri; netral lewat `ASET_OPS_LAIN`. Belum ada pajak tangguhan atau koreksi fiskal atas nilai wajar (`IF_KOREKSI_FISKAL` nol).
10. **Saldo penyesuaian nilai wajar selalu sama dengan target** (`ADJ_NW` = `ADJ_TARGET` setelah disubstitusi), jadi saldo awal penyesuaian hanya memengaruhi keuntungan Januari. Pengukuran nilai wajar memakai bobot dan biaya **seluruh** kelompok lalu dikali porsi; penyesuaian dilepas saat panen memakai bobot rata-rata akhir bulan.
11. **Dasar klaim dan retur tidak sama:** klaim dari pendapatan kotor, retur dari kotor dikurangi potongan, dan retur tidak dikurangi klaim. Retur tidak mengembalikan barang dan tidak mengurangi beban pokok.
12. **Penjualan ekor culling** memakai bobot rata-rata akhir bulan kelompok, seluruhnya kena PPN (tanpa porsi kena PPN), tunai, dan tidak mengurangi beban kematian. Tidak ada kanal.
13. **Volume jual tidak punya skenario volume.** `SKEN_VOL` hanya mengenai hasil berulang (liter). Stok target produk memakai produksi bulan itu, bukan bulan berikut (tanpa `BERIKUT`), berbeda dari stok target bahan.
14. **Upah harian dan borongan bisa berganda:** satu pen bisa membayar jam kurang (tarif jam) dan borongan per ekor-hari sekaligus; tidak ada basis upah per pen seperti engine lain. Kerangka K-52 menyebut `L2.E4.BASIS_UPAH` dan `L2.E4.TARIF_BORONG`, yang **tidak ada** di registry E4; diganti.
15. **Biaya langsung fase menghasilkan** (`BIAYA_LANGSUNG`) ikut bauran hasil berulang. Kelompok dengan porsi dikapitalisasi di bawah 1 tetapi tanpa bauran mutu kehilangan biayanya (hanya `CEK_BAURAN` yang menangkap). K-36a mewajibkan bauran berjumlah 1; syarat 5 memberi kambing dan domba hasil susu supaya cabang "di antara 0 dan 1" teruji tanpa biaya hilang.
16. **`SUSUT_PROSES` produk selain karkas** tetap dibaca dari isian engine (pengisi lapis khusus hanya untuk `p=karkas dan daging`). Kebijakan menyuruh mengosongkannya.
17. **Biaya kemitraan plasma** tidak masuk `BIAYA_PERIODE` atau aset biologis; langsung ke persediaan hasil saat panen, tanpa PPN, dengan utang sendiri yang dihitung ulang tiap bulan dari biaya bulan itu.
18. **Saldo awal yang perlu diisi untuk baris nonsaldo:** `UMUR`, `BOBOT`, `KG_HIDUP`, `MASUK_KUM`, `KELUAR_KUM`, `HASIL_KG_KUM` (KUANTITAS/TARIF, dirujuk `AWAL`). Kebijakan menyebut `UMUR`, `BOBOT`, `KG_HIDUP`, dan `MASUK_KUM`; dua lainnya hanya memo dan boleh nol.
19. **Lingkup anggota di `anggota.csv`** ditulis `E4` mengikuti pola OPS-31 (MESIN §3.1 juga menerima `L3`). Huruf `h`, `s`, `p`, `c`, `m` lapis khusus semuanya diarahkan ke E4 lewat `masuk_ke`.

## 2. Kalimat lapis umum yang diubah

Bertanda `[SESUAIKAN]` (14 penanda; diganti, penanda dihapus): K-01, K-07 (dua butir), K-08, K-40, K-44, K-50, K-52, K-58, K-80, K-81, K-90. K-55 dan K-56 hanya dihapus penandanya (isi tetap berlaku).

**Tidak bertanda tetapi diubah karena salah untuk paket ini:**
- Kepala: judul, baris Paket, dan kalimat "sama dengan kebijakan lapis umum" diberi keterangan penyesuaian.
- K-03: "beberapa target stok" menjadi stok target bahan (K-26); stok target produk tidak memakai bulan berikut.
- K-06: "varians produksi" menjadi varians biaya kelompok ternak (K-36).
- K-07 butir "Diindeks inflasi": energi proses dihapus, tarif pool ditambah.
- K-09: ditambah bahwa pembelian valas kosong di paket ini.
- K-45: rujukan amortisasi biaya dibayar di muka dibetulkan dari K-63 ke K-65 (salah rujuk di kerangka, juga di paket lain).
- K-58: tujuan LANGSUNG, pool 1, pool 2 diberi rujukan engine ini.
- K-62: tujuan PABRIK ke pool 3 lalu aset biologis, persediaan hasil, atau kapasitas menganggur.
- K-66: dasar akrual pool 4–9 termasuk bagian bertarif, tanpa energi proses; ditegaskan yang tidak masuk.
- K-81 kalimat "Tidak masuk dasar": ditambah biaya kemitraan plasma.
- K-91: pembelian bahan **dan ternak**.
- K-94: isi persediaan (bahan + hasil; tanpa barang dalam proses; aset biologis di luar persediaan).
- K-95: ditambah aset operasi lain engine (aset biologis tercatat).
- K-96: liabilitas operasi lain engine = utang plasma (tidak nol).
- K-100: lain-lain ditambah keuntungan (kerugian) nilai wajar.
- K-101: "melekat di aset biologis dan persediaan"; amortisasi aset biologis bukan penyusutan.
- K-103: daftar "berada di operasi" ditambah pembelian ternak dan pembayaran plasma; catatan pos nonkas engine.

Tidak diubah: K-41 (komisi lapis umum tetap boleh dipakai; engine tidak punya biaya saluran sendiri), K-55, K-56, K-57 ("tidak dialokasi ke pabrik"), dan sisanya.

## 3. Bagian yang sengaja tidak dijelaskan

- Netral di K-17: kanal internal, harga USD.
- Memo atau analisis (bagian O): kumulatif masuk dan keluar, deplesi, pertambahan bobot, konversi pakan, utilisasi per pen, kebutuhan anak kandang, pemisahan aset biologis belum menghasilkan dan menghasilkan, `NW`, `RASIO_PANEN`, `HARGA_NETO`, `HPP_VAR_RASIO`, `OVH_VAR_H`, semua baris CEK, pembanding aktual, dan ekspor engine bernilai nol (aset tetap engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, beban keuangan engine).

## 4. Mutasi

24 mutasi di `MUTASI.csv`: 21 baris engine E4 dan 3 baris lapis khusus. Tiap mutasi punya syarat skenario pemicunya di bagian P:

| Mutasi | Syarat pemicu |
|---|---|
| EKOR_HARI, BOBOT, PAKAI_STD, BIAYA_EKOR, BOBOT_TIBA, HARGA_BAKALAN_EKOR | 3 (ekor masuk, mati tiba, susut perjalanan, porsi bulan, dosis) |
| PANEN, KEMATIAN_RP | 2, 4 |
| PAKAI, STOK_TARGET | 8 |
| JAM_ORANG_TERSEDIA, UPAH_VARIABEL, UPAH_H | 7, 15 |
| POOL_LISTRIK_GERAK, OVH_GERAK, POOL_NILAI, OVH_H | 9, 15 (blok tarif pool) |
| FAKTOR_SERAP | 6 |
| SISA_HARI_PRODUKSI | 5 |
| NW_UKUR, ADJ_LEPAS | 10 |
| PROD_KG | 4 (persentase karkas) |
| RETUR | 13 |
| HARGA_JUAL | 5 (berat per liter tidak sama dengan 1) |

**Mutasi yang mungkin hanya tertangkap kunci rinci:** tidak ada yang dirancang begitu, karena di E4 alokasi antar-kelompok mengubah pembagian antara aset biologis, persediaan hasil, dan beban pokok (beda dengan engine dagang). Yang paling rawan kecil di pos laporan:
- `OVH_GERAK` dan `UPAH_H` (hanya menggeser biaya antar-kelompok): pengaruh ke laba hanya sebesar beda porsi dikapitalisasi dan beda bagian yang masih di stok. Kunci rinci `OVH_GERAK`, `OVH_H`, `UPAH_H`, `KAPITAL` menangkapnya pasti.
- `FAKTOR_SERAP`: menggeser biaya antara beban kapasitas menganggur (beban bulan itu) dan kelompok; tertangkap pasti di `FAKTOR_SERAP` dan `IDLE`.
- `JAM_ORANG_TERSEDIA`: hanya berpengaruh bila jam kurang berubah (syarat 7); tertangkap pasti di `JAM_KURANG`.
- `SISA_HARI_PRODUKSI` tidak punya pos rinci sendiri; tertangkap lewat `AMORT`.

## 5. Catatan alat

- `KEBIJAKAN-kerangka.md`: salinan kerangka penyiap sebelum diubah. `bagian_BE.md`, `bagian_OP.md`: tulisan penulis. `susun_kebijakan.py`: menggabungkan kerangka, penggantian kalimat lapis umum (tiap kalimat lama harus ditemukan tepat sekali), dan dua bagian itu menjadi `KEBIJAKAN.md`.
- `periksa_penulis.py`: semua id di KEBIJAKAN ada di registry dan di DAFTAR-INPUT, POS-RINCI, POS-SALDO, atau POS-LAPORAN; semua input engine dan lapis khusus disebut; tidak ada nama fungsi rumus atau penanda tersisa; semua rujukan K-nn punya definisi; POS-RINCI bertipe RUMUS dengan dimensi dan satuan sama dengan registry; `lama` tiap mutasi ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (hanya parser). Hasil terakhir: salah 0.
- `MUTASI.csv` hanya ada di `tertutup/`; uji mutasi membacanya dari folder paket, jadi mandor perlu menyalinnya sesudah kunci selesai.

## Revisi 11 (tahap b, akun TB)

Jenis paket `tb`. Registry: baris baru `L2.E4.BIAYA_KONVERSI[h] = UPAH_H + OVH_H` (akun `BIAYA_DISERAP`), dibaca `BIAYA_KOTOR`.
- **Kebijakan.** K-34 (satu kalimat istilah biaya konversi) dan paragraf baru di akhir bagian O (isi `BIAYA_DISERAP`, hubungan kontrol TB). KEBIJAKAN paket ini tidak punya tabel akun TB dan tidak punya kalimat lama tentang biaya yang tercatat dua kali.
- **Mutasi.** 24 baris lama masih terpasang tepat satu kali. Ditambah satu: overhead tidak ikut biaya konversi. Mutasi itu mengubah `BIAYA_DISERAP`, juga aset biologis dan beban pokok, karena `BIAYA_KOTOR` membaca baris yang sama. Belum dijalankan dengan mesin (tugas mandor).
- **Pemeriksaan.** `periksa_rev11.py` LULUS: semua sel lama `hasil.csv` dan `tb_akhir.csv` sama (batas 1e-6); `BIAYA_DISERAP` cocok di tiga bulan lewat dua jalan (komponen; biaya menurut sifat dikurangi kapasitas menganggur); akun neraca nol; akun laba rugi + laba kumulatif = `IDLE`.
- **Rakitan.** `susun_kebijakan.py` hanya membaca `tertutup/` paket ini. Sebelum disunting hasilnya sama byte demi byte dengan KEBIJAKAN lama (disimpan di `KEBIJAKAN-sebelum-revisi11.md`).
- **Keraguan baru.** Hubungan kontrol belum teruji untuk bulan AKTUAL dengan varians. `IDLE` masih mencatat ulang biaya; menunggu keputusan pemilik.
- Beda penyajian lama dengan kunci (4 pos, pajak lebih bayar Februari; lihat `SELISIH.md`) tidak disentuh.
