# CATATAN PENULIS KEBIJAKAN: OPS-42 (E1 + E6)

Berkas tertutup: memuat potongan rumus, jangan dibaca penyusun kunci.

## Cara kerja dan bukti
- Registry L1, L2-E1, dan L2-E6 paket ini identik byte dengan OPS-35 (E1) dan OPS-38 (E6). L2-IF dan L3 khusus paket ini dibaca baris per baris.
- `bangun_kebijakan.py` menggabung `bagian/*.md`; penanda `[[K-nn]]` diisi paragraf lapis umum yang sama dari OPS-35. Bila teks perlu diubah, ubah `bagian/`, lalu jalankan `bangun_kebijakan.py` dan `buat_pos_rinci.py`.
- `hitung_tangan.py` menghitung dari kebijakan dan `masukan/`, lalu membandingkan dengan `/tmp/s7/f/OPS-42/` (dibuat mandor; mesin tidak dijalankan penulis): POS-LAPORAN 123 dari 123, akun TB 420 dari 420 (140 akun × 3 bulan), POS-RINCI 357 dari 357 sel, seluruh sel yang dihitung 1.971 tanpa beda. Tidak ada selisih yang perlu dijelaskan.
- Batas bukti: skrip ini ditulis penulis yang membaca registry, dengan kerangka dari dua paket yang sudah lulus. Kecukupan kalimat bagi pembaca yang tidak melihat rumus baru terbukti oleh KUNCI.
- `periksa_penulis.py`: semua id sah, semua input engine dan L3 disebut, tidak ada nama fungsi rumus di kebijakan, semua `lama` mutasi ada di rumusnya.
- `bukti_mutasi.py`: 21 mutasi, semuanya mengubah pos laporan, akun TB, atau pos rinci menurut hitung tangan. Belum diuji dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-53, K-54, K-58, K-61, K-62, K-63, K-64, K-65, K-66, K-71, K-72, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.

## Shift dan tarif pool
Kedua engine tanpa blok shift. Tarif pool ada di keduanya: E1 per jam pompa (listrik, air, pemeliharaan pompa), E6 per unit-hari siap (pemeliharaan pool, utilitas).

## Mutasi yang lemah di pos laporan
- "faktor serap depot memakai utilisasi ruang saja": 0 pos laporan (hanya memindah biaya antara `IDLE` dan biaya layan, jumlah beban pokok tetap); tertangkap 3 sel akun TB `IDLE` dan 21 sel rinci.
- "unit armada baru tidak kena PPN masukan" dan "antarmuka beban keuangan lupa bunga stok": tertangkap laporan dan TB, tidak ada sel rinci.

## Keraguan atas rumus (kebijakan tetap menggambarkan rumus apa adanya)
1. **Skenario volume dua kali di trip** (celah 2 CATATAN-PAKET). `L3.OPS42.TRIP_BBM`/`TRIP_GAS` memakai `L2.E1.VOL_JUAL_BP` (sudah × (1+SKEN_VOL)), lalu `L2.E6.VOL_BP` mengalikan lagi. Ditulis di K-08, K-112.
2. **Klaim ditolak mengenai rabat dan insentif.** `L2.E1.KLAIM_DITOLAK = KLAIM_TERHITUNG × TOLAK_PCT`, dan `KLAIM_TERHITUNG` memuat rabat, insentif, dan kompensasi. Isian lapis khusus 30% dan 50% di CATATAN-PAKET dimaksudkan sebagai penolakan klaim **susut terima**, tetapi mengenai semuanya. Januari: 36,7 juta ditolak di pemasok utama dari klaim terhitung 122,5 juta.
3. **Biaya bersama tanpa penelusuran langsung.** `BIAYA_SDM[LANGSUNG]` memuat premi trip armada dan borongan depot, dan `PENY_TUJUAN[PABRIK]` memuat aset kedua engine; semuanya dibagi 40/60. Depot memikul 40% premi sopir dan penyusutan truk, armada 60% borongan depot dan penyusutan tangki. Laporan total benar, beban pokok per engine dan beban kapasitas menganggur ikut bergeser.
4. **Uang muka tebusan dan utang usaha hidup bersama.** Tebusan dibayar di muka (`L2.E1.UM_PRINSIPAL` 2,8 M), tetapi `L1.14.UTANG_BAHAN` tetap menghitung 7 hari utang atas **seluruh** pembelian. Keduanya isian berdiri sendiri; tidak ada baris yang memakai uang muka untuk melunasi pembelian.
5. **Tabung beredar tanpa basis overhead.** Unit-hari siap tabung dinolkan lewat hari servis = hari kerja (celah 1 CATATAN-PAKET). Akibat lain: premi asuransi tabung (4.000 × 30.000 ÷ 12 = 10 juta per bulan) masuk `POOL_ASURANSI` dan seluruhnya jatuh ke kelas truk.
6. **Tabung keluar tidak menghapus nilai buku.** 40 tabung per bulan hilang dari `UNIT_AKHIR`, tetapi nilai buku dan penyusutan register maupun unit baru tidak berubah.
7. **Alokasi pemasok membatasi penjualan, bukan pembelian.** `BELI_UNIT` tidak dibandingkan dengan `ALOKASI_PEMASOK`; di masukan ini pembelian LPG masih di bawah alokasi (492.352 lawan 500.000 kg di Maret), tetapi tidak ada cek. Skenario volume juga menembus alokasi.
8. **Susut angkut dua dasar.** Trip memakai volume ÷ (1 − susut), sedangkan stok memakai volume × susut (`SUSUT_PCT_GABUNG`). Contoh BBM pelanggan industri Januari: 2.103 lawan 2.100 liter. Kecil, tetapi liter keluar tangki dan liter dimuat tidak persis sama.
9. **`SUSUT_PCT_GABUNG` bernilai nol bila stok pembuka nol**, padahal susut angkut tetap terjadi dari barang yang dibeli bulan itu.

## Celah registry baru
Butir 2, 4, 7, 8, 9 di atas, ditambah:
- `L2.IF.VOL_JUAL[c]` menjumlah liter/kg E1 dengan **trip** E6. Tidak berakibat karena `L1.8.KIRIM_UNIT` kosong; bila diisi, ongkos kirim menghitung trip sebagai unit.
- `L3.OPS42.HARI_PIUTANG` (memo) membagi piutang termasuk PPN dengan pendapatan tanpa PPN, jadi menunjukkan 33,3 hari untuk isian 30 hari.
- `L3.OPS42.ANGKUT_PER_UNIT` (memo) satu angka rata-rata untuk semua produk, menjumlah liter dan kg, dan tanpa beban kapasitas menganggur armada.
- `L3.OPS42.ASET_TABUNG_TRUK` (memo) menjumlah **seluruh** register, termasuk tangki, kendaraan pemasaran, dan peralatan kantor; selain itu tidak memuat unit baru (celah 5 CATATAN-PAKET).

## Cabang tak teruji
- Lapis umum: semua skenario, kurs dan valas, sewa mulai sebelum horizon, setoran modal, derivatif, kas dibatasi, talangan, saldo PPN lebih bayar, plafon revolver mengikat, umur aset habis di tengah horizon, PPh final, pembanding aktual dan varians, orang khusus, batas upah JHT/JKK/JKM.
- E1: promo, retur (layak dan rusak) dan klaim barang rusak, penghapusan, penyisihan NRV, susut proses, biaya proses, harga USD dan bea, ongkos masuk, seluruh blok pengiriman, biaya saluran, beban penjualan khusus, garansi, jasa pendukung, basis upah JAM, kebutuhan beli dibatasi nol, utilisasi ruang sebagai penentu, basis pool nol, stok pembuka nol.
- E6: pendapatan, potongan, klaim pelanggan, armada pihak ketiga, biaya rute dan penanganan, input kelompok LAIN, harga input USD, pembelian dibatasi nol, docking, saldo pembuka dan pelepasan unit kelolaan, batas penyusutan unit baru, jam orang harian per trip, utilisasi di atas 1.
- Antar-engine: kapasitas isi yang mengikat muatan per trip, muatan efektif nol, penjualan internal dan eliminasi, porsi biaya bersama yang tidak berjumlah 1.

## Revisi 10
Hanya tahap 2 (R-a17, R-a06, R-a16) yang mengenai paket ini; masukan tidak berubah.
- **K-nn berubah arti:** K-124, K-152, K-66, K-81, K-92 (uang jalan keluar dari overhead tunai); K-150, K-112, K-08 (skenario volume satu kali); K-128, K-128a (unit dilepas). **Hanya angka penanda:** K-71, K-83, K-84. O.1 (`TRIP_BBM`, `TRIP_GAS`, `BEBAN_UJ`, `L2.IF.OVH_TUNAI`), O.3, dan P-b disesuaikan. Tidak ada pos rinci yang diganti.
- **Perakitan:** `bangun_kebijakan.py` tidak lagi membaca kebijakan OPS-35. Tiga belas paragrafnya, sesudah penggantian kecil yang lama, disimpan di `paragraf_umum.md`; rakitan terbukti sama byte dengan KEBIJAKAN lama sebelum disunting.
- **Pemeriksaan:** `hitung_tangan.py` diubah menurut kebijakan baru, lalu dibandingkan dengan `/tmp/s7/f/OPS-42` sesudah revisi: laporan 123 dari 123, TB 420 dari 420, pos rinci 357 dari 357, semua sel 1.971 tanpa beda.
- **Batas bukti:** pelepasan unit kelolaan dan skenario volume tidak hidup di masukan ini, jadi kalimatnya hanya dicocokkan dengan rumus, bukan dengan angka mesin.
- **Mutasi:** 21 lama tetap terpasang tepat satu kali. Ditambah tiga: uang jalan masuk lagi ke overhead tunai dan servis hilang dari overhead tunai (`L2.E6.IF_OVH_TUNAI`), serta cicilan unit baru dihitung dari seluruh harga perolehan tiap bulan (`L2.E6.PENY_UNIT_BARU`). 24 dari 24 mengubah pos kunci menurut hitung tangan; belum diuji dengan mesin. `TRIP_BBM` dan `TRIP_GAS` sudah punya mutasi hidup; mutasi skenario ganda tidak dibuat karena tidak mengubah angka di masukan ini.
- **Keraguan lama yang selesai:** butir 1 (skenario volume dua kali di trip).
- **Keraguan baru:**
  1. Saldo pembuka akrual (260 juta) dan utang lain-lain (1,2 M) tidak ditata ulang; keduanya jauh di atas saldo model Januari, jadi arus kas operasi Januari memuat penyesuaian definisi yang ditutup revolver.
  2. Tabung keluar (40 per bulan) tidak masuk unit kelolaan dilepas, sehingga aturan baru tidak menyentuhnya; tabung yang hilang tetap disusutkan (butir 6 di atas).
  3. Trip dasar menjadi nol tanpa galat bila skenario volume diisi −100%; wajar, hanya dicatat.

## Revisi 11
Hanya tahap a (R-a15, dan R-a02 laten) yang mengenai paket ini; akun TB tidak bertambah dan masukan tidak berubah.
- **K-nn berubah arti:** K-127 (piutang klaim asuransi dua bagian). **Laten:** K-27 (klaim saat terima tanpa biaya proses sendiri). **Hanya angka penanda:** K-84 (utang PPh Maret −327,7 juta). K-28c diperiksa dan tidak berubah. O.2 (`ARM_PIUTANG_KLAIM`, kontrol TB) dan O.3 (cek hari klaim) disesuaikan. Pos rinci tetap 40.
- **Perakitan:** rakitan dari `tertutup/` sama byte dengan KEBIJAKAN lama sebelum disunting; tidak ada bahan paket lain yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan:** `hitung_tangan.py` menurut kebijakan baru lawan `/tmp/s7/f/OPS-42` sesudah revisi: laporan 123 dari 123, TB 420 dari 420, pos rinci 357 dari 357, semua sel 1.974 tanpa beda. Kontrol TB diperiksa di ketiga bulan: akun neraca nol, sisa laba rugi sama dengan `IDLE`.
- **Mutasi:** 24 lama tetap terpasang tepat satu kali. Ditambah dua: batas satu kali klaim dihapus (`L2.E6.PIUTANG_KLAIM`) dan klaim saat terima tidak mengurangi persediaan (`L2.E1.KLAIM_TERIMA_RP`). 26 dari 26 mengubah pos kunci menurut hitung tangan; belum diuji dengan mesin. Mutasi yang mengembalikan biaya proses ke klaim, atau yang menghapus sisa klaim bulan lalu, tidak dibuat karena tidak mengubah angka di masukan ini.
- **Cabang tak teruji:** sisa klaim bulan lalu (30 hari tidak melebihi 31 hari di Maret); saldo pembuka piutang klaim yang tidak nol; hari klaim lebih dari dua bulan; biaya proses sendiri.
- **Keraguan baru:**
  1. Piutang klaim **pemasok** (`L2.E1.PIUTANG_PRINSIPAL`) masih memakai cara lama tanpa batas, padahal pemasok pendukung berhari tagih 45. Cacatnya sama dengan yang diperbaiki di E6: saldo bisa melebihi klaim bulan itu, dan sisa klaim bulan lalu tidak terbawa.
  2. Sisa klaim bulan lalu memakai hari klaim bulan berjalan; bila hari klaim diubah di tengah horizon, klaim lama ikut dihitung dengan hari yang baru.
