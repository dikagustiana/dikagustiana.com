# CATATAN PENULIS KEBIJAKAN: PRD-06 (engine E4)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; penyusun kunci tidak. Mesin hitung tidak dijalankan. `masukan/` tidak diubah.

Registry L1, L2-E4, L2-IF, akun TB, dan BP-SKEMA paket ini identik (byte demi byte) dengan PRD-07, sehingga bagian A, F sampai N dan sebagian besar B sampai E mengikuti KEBIJAKAN PRD-07 yang sudah lulus kunci (368/372 pos, 483/483 rinci). Yang beda: lapis khusus PRD-06, isi masukan, dan perlakuan pajak bertanda.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **HDP dikalikan ekor-hari produktif.** Label `L3.PRD06.HDP` "butir per ekor hidup per hari", tetapi `HASIL_UNIT = EKOR_HARI_PROD × HASIL_EKOR_HARI`. K-22 menulis apa adanya (butir per ekor produktif). Bila pemilik memaksudkan per ekor hidup, produksi terpotong dua kali. Masukan mengisi per ekor produktif (CATATAN-PAKET celah 2).
2. **Flok tanpa penempatan kandang (kemitraan).** `KANDANG_H` kosong membuang flok dari `EKOR_HARI_S`, `JAM_ORANG_S`, dan borongan, tetapi flok itu tetap ikut `JUMLAH_h(EKOR_HARI)` untuk tarif pool listrik dan sanitasi (`POOL_*_GERAK`, `OVH_GERAK`), basis pool 1, 2, 4, 6, 7, 8, 9, dan basis `UPAH_H`. Artinya listrik, sanitasi, asuransi, dan upah anak kandang perusahaan ikut dibebankan ke flok yang dipelihara plasma. Secara bisnis meragukan (plasma menanggung kandangnya); ditulis apa adanya di K-18, K-29, K-29a, K-33. Luas kandang flok kemitraan kosong, jadi tidak menerima pool 3 dan 5.
3. **Umur dan bobot di-reset pada bulan ada ekor masuk** (`UMUR`, `BOBOT`: cabang `SAMA(MASUK, NOL)`). Di masukan ini kena dua kali: (a) `flok layer pengganti` Februari, 6.500 pullet lama memakai umur 129 + 14 dan bobot 1,45 + ADG × 14 dari 1.500 pullet beli; (b) broiler setiap bulan, sehingga ayam sisa bulan lalu dipanen pada bobot DOC baru + ADG × hari × porsi bulan. Dampak: sisa hari produksi dan amortisasi pullet, bobot panen, nilai wajar, dan PDPT_AFKIR. Celah yang sama dengan PRD-07 catatan 3.
4. **PPN keluaran atas penjualan ekor culling** (`L1.13.PPN_KELUARAN` menambah `PDPT_SAMPINGAN` tanpa porsi kena PPN). Di paket ini semua kanal bebas PPN, tetapi PPN tetap timbul ±Rp 1,6 jt/bulan. K-80 menyatakannya terang-terangan.
5. **Pajak bertanda (K-82, K-84, K-85, K-95, K-96, K-102).** Kalimat kerangka (lebih bayar disajikan sebagai aset; pajak tangguhan negatif sebagai liabilitas) bertentangan dengan rumus `L1.15.MK_ASET`, `MK_LIAB`, `TOTAL_ASET`, `TOTAL_LIAB`. Kebijakan ini mengikuti rumus (pola OPS-41), sesuai kartu tugas. Keputusan pemilik di SELISIH PRD-07 no. 1 masih terbuka; bila pemilik memilih (a), K-82 dan seterusnya di sini harus dibalik.
6. **Ekor culling lawan afkir terjadwal.** `PDPT_AFKIR` memakai `CULL` dan `HARGA_AFKIR` per flok (juga broiler dan pullet), sedangkan afkir layer terjadwal lewat `PORSI_PANEN` ke produk `ayam afkir layer` dengan harga grade dan biaya akumulasi. Dua jalur untuk ayam afkir yang sama, harga berbeda; K-14 menegaskan bedanya. `L3.PRD06.NILAI_AFKIR_EKOR` (memo) memakai harga bersih `ayam afkir layer` untuk semua flok (CATATAN-PAKET celah 3).
7. **Sekam dan litter lewat OVK** (`KONS_BAHAN` = pakan g ÷ 1.000 + OVK). Sekam bukan OVK tetapi hanya bisa diisi di situ; ikut nama bahan, tidak berpengaruh ke angka.
8. **Pembagi tanpa penjaga yang mematikan laporan:** `FAKTOR_SERAP` (÷ `KAP_NORMAL`), `UPAH_H` (÷ jumlah jam orang), `VARIANS_H` (÷ jumlah biaya kotor, walau varians nol). Pada masukan ini ketiganya tidak nol. `ALOKASI`, `BIAYA_EKOR`, `HPP_KG`, `HARGA_RATA`, `AMORT_PCT`, `OVH_GERAK` dijaga `JIKA`. Catatan: kebijakan PRD-07 K-32 menulis "jumlah basis wajib tidak nol", padahal `IDLE` punya cabang yang membuang pool tanpa basis ke beban kapasitas menganggur; K-32 di sini menuliskan cabang itu.
9. **Pos memo rasio lapis khusus.** CATATAN-PAKET melaporkan 23 sel galat (FCR_TELUR, AFKIR_PER_KG_TELUR, FCR_HIDUP, IP, dan empat rasio per kg). Registry yang sekarang memasang `JIKA` di semua baris itu, jadi mungkin registry sudah dibangun ulang sesudah catatan itu ditulis; mungkin juga galat timbul dari hal lain. Tidak diperiksa (mesin tidak dijalankan). Bagian O dan P(b) menyebutnya memo dan tidak masuk kunci.
10. **IP tanpa pengali skala** (±0,03, bukan ±300); memo.
11. **Harga per grade diisi langsung per kg**; tidak ada konversi butir ke kg di harga. Sel produk × kanal dengan porsi kanal tetapi tanpa harga memberi pendapatan nol tanpa peringatan (tidak terjadi di masukan ini; porsi dan harga berpasangan).
12. **Hal yang sama dengan PRD-07 dan tetap berlaku:** pembelian DOC dan pullet masuk "pembelian bahan" (PPN masukan, utang usaha, arus kas operasi); amortisasi aset biologis bukan penyusutan; saldo penyesuaian nilai wajar selalu sama dengan target; dasar klaim dan retur berbeda; upah jam kurang dan borongan bisa berganda per kandang; stok target produk tanpa `BERIKUT`.

## 2. Kalimat lapis umum yang diubah (bertanda † di KEBIJAKAN)

K-01, K-03, K-06, K-07, K-08, K-09, K-40, K-44, K-45 (rujukan K-63 menjadi K-65), K-50, K-52, K-58, K-62, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-94, K-95, K-96, K-100, K-101, K-102, K-103 (28 kebijakan). K-55 dan K-56 hanya dihapus penanda `[SESUAIKAN]`.
Dibanding KEBIJAKAN PRD-07, yang baru: K-82, K-84, K-85, K-95, K-96, K-102, dan butir kenaikan aset modal kerja di K-103 (pajak bertanda, mengikuti rumus L1); K-80 (PPN culling walau kanal bebas PPN); K-40 (culling tanpa ongkos kirim). Semua penggantian ada di `susun_kebijakan.py` (tiap kalimat lama harus ditemukan tepat sekali).

## 3. Cabang tak teruji oleh masukan ini

Engine dan lapis khusus:
- Pool dengan jumlah basis nol (cabang `IDLE` tambahan dan `ALOKASI` = 0): tidak terjadi; pool 8 Januari hanya satu flok yang nol.
- Pembagi nol di `BIAYA_EKOR` (flok kosong), `HPP_KG` (produk tanpa stok dan produksi), `HARGA_RATA` (bahan tanpa stok dan pembelian).
- Susut pengolahan (`SUSUT_PROSES` kosong di semua produk); mutasi K-36a atas susut pengolahan tidak akan menggerakkan angka, jadi tidak dipakai.
- Skenario L1.17 (semua kosong), kanal internal dan harga USD (K-17), varians bulan AKTUAL (K-36), semua pembanding aktual.
- Porsi bulan kosong (semua flok terisi); flok dipanen habis.
- `JUAL_P` terpotong nol dan `BELI_UNIT` terpotong nol: tidak dipastikan (bergantung angka; tidak dihitung penulis).
- PPN masukan: `PORSI_PPN_MASUKAN` = 0, sehingga seluruh susunan dasar PPN masukan (K-81) dan faktor PPN di utang usaha dan utang lain-lain (K-91, K-92) bernilai nol atau 1; kesalahan di dasar PPN masukan tidak akan tertangkap. PPN keluaran kanal juga nol (porsi kena PPN 0); hanya PPN culling yang teruji.
- Saldo PPN dan utang PPh lebih bayar (negatif): kemungkinan tidak terjadi (saldo PPN awal positif dan hanya bertambah dari PPN culling; PPh kini Januari jauh di atas PPh 25). Jadi perlakuan bertanda K-82/K-84 belum teruji di sini.
- Penarikan rekening koran (hanya pelunasan saldo awal yang mungkin teruji), pencairan pinjaman, PPh 29, rugi fiskal awal, bonus dibayar (bulan bonus 12), PPh final, talangan, derivatif, revaluasi valas, jumlah orang khusus.

## 4. Mutasi

24 mutasi di `MUTASI.csv` (23 engine, 1 lapis khusus), dipilih supaya masing-masing mengubah angka pada masukan yang ada:

| Mutasi | Pemicu di masukan |
|---|---|
| EKOR_HARI, BOBOT, UMUR | porsi bulan 0,5 dan 0,95; ekor masuk broiler tiap bulan, pullet Februari |
| PANEN, KEMATIAN_RP, BIAYA_EKOR | porsi panen, culling, dan mati saat tiba tidak nol |
| PAKAI_STD, PAKAI, STOK_TARGET, KONS_BAHAN | dosis vaksin per ekor masuk, selisih pemakaian, pemakaian beda antarbulan, OVK per ekor-hari |
| JAM_ORANG_TERSEDIA, UPAH_VARIABEL, UPAH_H | jam kurang kandang broiler Januari, kenaikan upah Januari, jam orang beda antarflok |
| POOL_LISTRIK_GERAK, OVH_GERAK, POOL_NILAI | tarif listrik tiga bulan, inflasi tiap bulan |
| FAKTOR_SERAP | faktor serap Februari 0,95 (CATATAN-PAKET); bulan lain diduga terpotong 1 (taksiran kasar penulis: utilisasi Januari ±0,80) |
| SISA_HARI_PRODUKSI, AMORT_PCT | layer berjalan umur ±480 hari, afkir 640; pullet fase produksi 0,1 dan 0,4; broiler tanpa fase |
| NW_UKUR, ADJ_LEPAS | broiler mandiri porsi nilai wajar 50 %, biaya menjual 2 % |
| STOK_TARGET_P | produksi telur beda antarbulan, hari stok telur 2 dan 4 |
| RETUR | potongan dan retur bersama di ritel modern |
| PDPT_AFKIR | culling dan panen beda |

**Mutasi yang mungkin hanya tertangkap kunci rinci:**
- `OVH_GERAK` dan `UPAH_H`: menggeser biaya antarflok; pengaruh ke laba hanya lewat beda porsi dikapitalisasi dan bagian yang masih di aset biologis atau stok. Pasti tertangkap di `OVH_GERAK`, `OVH_H`, `UPAH_H`, `KAPITAL`.
- `UMUR`: pengaruh ke laporan hanya lewat amortisasi pullet Februari–Maret (kecil); pasti tertangkap di `UMUR` dan `AMORT`.
- `SISA_HARI_PRODUKSI` dan `AMORT_PCT` tidak punya pos rinci sendiri; tertangkap lewat `AMORT`.

## 5. Catatan alat

- `KEBIJAKAN-kerangka.md`: salinan kerangka penyiap sebelum diubah. `bagian_BE.md`, `bagian_OP.md`: tulisan penulis. `susun_kebijakan.py`: menggabungkan kerangka, penggantian kalimat lapis umum, tanda †, dan dua bagian itu menjadi `KEBIJAKAN.md`.
- `periksa_penulis.py` (salinan PRD-07, disesuaikan untuk PRD06 dan tanda †): semua id di KEBIJAKAN ada di registry dan di DAFTAR-INPUT, POS-RINCI, POS-SALDO, atau POS-LAPORAN; semua input engine dan lapis khusus disebut; tidak ada nama fungsi rumus atau penanda tersisa; semua rujukan K-nn punya definisi; POS-RINCI bertipe RUMUS dengan dimensi dan satuan sama dengan registry; `lama` tiap mutasi ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (hanya parser). Hasil terakhir: salah 0.
- Bahwa tiap mutasi mengubah angka pada masukan ini dinalar dari isian, **tidak** dibuktikan dengan mesin.
- `MUTASI.csv` hanya ada di `tertutup/`; uji mutasi membacanya dari folder paket, jadi mandor perlu menyalinnya sesudah kunci selesai.

## Revisi 11 (tahap b, akun TB)

Jenis paket `tb`. Registry: baris baru `L2.E4.BIAYA_KONVERSI[h] = UPAH_H + OVH_H` (akun `BIAYA_DISERAP`), dibaca `BIAYA_KOTOR`.
- **Kebijakan.** K-34 (satu kalimat istilah biaya konversi) dan paragraf baru di akhir bagian O (isi `BIAYA_DISERAP`, hubungan kontrol TB). KEBIJAKAN paket ini tidak punya tabel akun TB dan tidak punya kalimat lama tentang biaya yang tercatat dua kali.
- **Mutasi.** 24 baris lama masih terpasang tepat satu kali. Ditambah satu: overhead tidak ikut biaya konversi. Mutasi itu mengubah `BIAYA_DISERAP`, juga aset biologis dan beban pokok, karena `BIAYA_KOTOR` membaca baris yang sama. Belum dijalankan dengan mesin (tugas mandor).
- **Pemeriksaan.** `periksa_rev11.py` LULUS: semua sel lama `hasil.csv` dan `tb_akhir.csv` sama (batas 1e-6); `BIAYA_DISERAP` cocok di tiga bulan lewat dua jalan (komponen; biaya menurut sifat dikurangi kapasitas menganggur); akun neraca nol; akun laba rugi + laba kumulatif = `IDLE`.
- **Rakitan.** `susun_kebijakan.py` hanya membaca `tertutup/` paket ini. Sebelum disunting hasilnya sama byte demi byte dengan KEBIJAKAN lama (disimpan di `KEBIJAKAN-sebelum-revisi11.md`).
- **Keraguan baru.** Hubungan kontrol belum teruji untuk bulan AKTUAL dengan varians. `IDLE` masih mencatat ulang biaya; menunggu keputusan pemilik.
