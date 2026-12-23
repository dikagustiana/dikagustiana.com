# CATATAN PENULIS KEBIJAKAN OPS-34 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry `registry-L1.csv`, `registry-L2-E1.csv`, `registry-L2-IF.csv` paket ini identik byte demi byte dengan OPS-28, OPS-29, dan OPS-31. KEBIJAKAN dibangun oleh `bangun_kebijakan.py` dari `OPS-29/KEBIJAKAN.md`. Bagian B dan D ditulis ulang seluruhnya (`tertutup/bagian/B.md`, `D.md`). O.1, O.3, dan P juga ditulis ulang (`O1.md`, `O3.md`, `P.md`). Bagian A, C, E, dan F–N diganti per kalimat; tiap penggantian diperiksa harus kena tepat sekali. Tiap K-nn lapis umum tetap dibaca ulang terhadap masukan OPS-34.
- `hitung_tangan.py` menghitung dari kalimat KEBIJAKAN + `masukan/` dengan Fraction. Hasilnya dibandingkan dengan keluaran mesin `/tmp/s7/f/OPS-34` (dibuat mandor; mesin tidak saya jalankan):
  - semua baris antara yang dihitung: 2.088 sel, 0 beda;
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 39 pos, 465 dari 465 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda.
- `periksa_penulis.py`:
  - semua id di baris Input ada di DAFTAR-INPUT;
  - semua 134 input engine dan L3 disebut di baris Input;
  - tidak ada sisa `[SESUAIKAN]` dan tidak ada fungsi rumus registry di dokumen;
  - 91 K-nn, tidak ada rujukan yatim;
  - POS-RINCI cocok dengan registry (dimensi, satuan, label);
  - 22 MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 22 dari 22 mutasi mengubah angka di hitung tangan (lewat bendera yang meniru mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-34` dengan mesin.

## K-nn lapis umum yang disesuaikan (†) untuk paket ini
K-01, K-07, K-08 (unit campuran mobil dan butir; jam jasa; indeks bahan bengkel; SKEN_HARGA atas tarif jasa; SKEN_BAHAN tanpa biaya masuk), K-42, K-43, K-44 (mekanik di JUAL, penyusutan JUAL peralatan bengkel dan ROU ruang pamer, garansi), K-50, K-52, K-61, K-62, K-64 (sewa ruang pamer bertujuan JUAL, bukan PABRIK), K-71 (revolver hanya dilunasi), K-72, K-80 (PPN keluaran atas seluruh pendapatan jasa tanpa porsi kena PPN), K-81 (garansi masuk dasar; HPP jasa tidak), K-86, K-90 (jasa tidak masuk piutang), K-91, K-93, K-100. Di bagian engine yang diwarisi: K-29 (pool 3 tanpa ROU; pool 4/6 dasar diisi langsung), K-31, K-33, K-37.

## Keraguan atas rumus (tidak dibetulkan)
1. **Refund leasing masuk pendapatan usaha dan kena PPN keluaran penuh.** `L3.OPS34.REFUND_PER_UNIT` mengisi `L2.E1.TARIF_JASA[v=refund]`, sehingga refund masuk `IF_PDPT_SAMPINGAN` → `L1.15.PENDAPATAN` dan `L1.13.PPN_KELUARAN` (`+ L2.IF.PDPT_SAMPINGAN`, tanpa `PORSI_KENA_PPN`). Padahal `PENDAPATAN_REFUND` menunjuk FSLI "Pendapatan lain – insentif leasing". Volume refund berasal dari `UNIT_ENTRY_HARI[refund] × HARI_KAL × JAM_PER_ENTRY[refund]`, tidak terkait unit baru kanal leasing (Jan 40,3 lawan 38).
2. **Biaya mekanik di beban penjualan, dan memo bengkel memakai seluruh SDM JUAL.** `HC_MEKANIK` masuk `L1.9.HC_KHUSUS[k=JUAL]`, jadi gaji mekanik ada di beban penjualan, bukan beban pokok jasa. `BIAYA_MEKANIK_UNIT`, `LABA_BENGKEL`, dan `LABA_KOTOR_DILER` mengurangkan seluruh `L1.9.BIAYA_SDM[k=JUAL]`, termasuk 14 tenaga penjual (`HC_DASAR`).
3. **Pendapatan jasa dianggap tunai.** `IF_DASAR_PIUTANG` hanya memakai `PDPT_NETO`. Jam garansi yang ditagih ke prinsipal tidak menjadi piutang usaha maupun piutang prinsipal. `HPP_JASA` tidak masuk `DASAR_BELI_LAIN`, sehingga tidak masuk PPN masukan dan tidak masuk utang lain-lain.
4. **BBN dan memo laba unit baru.** Hanya `SELISIH_BBN_UNIT` yang dikapitalisasi lewat `BIAYA_MASUK_UNIT`; BBN dalam OTR tidak punya pasangan biaya. `MARGIN_UNIT_BARU` mengurangkan `SELISIH_BBN_UNIT[p=baru]` lagi, padahal selisih itu sudah ada di `HPP_UNIT` lewat `HARGA_BELI` (terhitung dua kali di memo). `MARGIN_UNIT_BARU` juga menambahkan `REFUND_PER_UNIT` ke setiap unit baru, termasuk unit tunai dan korporasi. `BUNGA_STOK_UNIT` memakai hari stok memo, bukan saldo wholesale.
5. **Satuan campuran.** `UNIT_KANAL`, `DROP`, `TRIP`, `UNIT_AKTIVITAS`, borongan `terima` (300 per unit, sama untuk mobil dan butir), dan basis pool 9 (unit terjual) menjumlahkan mobil dan butir suku cadang. Pool mutu dan opname hampir seluruhnya jatuh ke suku cadang. Ini sifat engine E1, bukan galat hitung.
6. Mutasi `faktor serap tanpa batas atas satu` tidak mengubah pos laporan: di Jan dan Feb faktor >1 membuat IDLE negatif dan alokasi naik sebesar yang sama. Mutasi ini hanya tertangkap oleh akun TB `IDLE` dan pos rinci `FAKTOR_SERAP`, `IDLE`, `OVH_PRODUK`. Mutasi `bunga wholesale dari saldo akhir` dan `PPN keluaran tanpa jasa` tidak menyentuh pos rinci; keduanya tertangkap oleh laporan dan TB.

## Celah registry baru (di luar daftar CATATAN-PAKET)
- `UTIL_MEKANIK` sekarang dijaga `JIKA(KAPASITAS_JASA[v], …)`. CATATAN-PAKET masih menyebut galat bagi nol untuk lini `refund`; di keluaran mandor `galat.csv` hanya berisi peringatan K-03, dan nilainya nol. KEBIJAKAN P(b) mengikuti keadaan sekarang.
- Butir 4 di atas: selisih BBN dikurangkan dua kali di `MARGIN_UNIT_BARU`.
- Butir 3 di atas: jam garansi yang ditagih ke prinsipal tidak menjadi piutang.

## Cabang tak teruji oleh masukan ini
- Semua skenario L1.17 kosong (faktor 1 + skenario tidak teruji).
- `KEBUTUHAN` minimal nol tidak pernah aktif. Di `TRIP`, hitungan muatan tidak pernah lebih besar (leasing sama besar).
- Pool dengan jumlah basis nol (masuk IDLE) tidak terjadi. Utilisasi ruang tidak pernah menentukan faktor serap.
- Revolver: penarikan dan batas plafon tidak teruji; hanya pelunasan penuh Januari.
- Saldo PPN lebih bayar dan PPh lebih bayar tidak terjadi. Beban PPh bulanan negatif dan rugi fiskal tidak teruji.
- Pembayaran bonus (bulan 12) tidak terjadi. Batas BPJS Kesehatan tidak mengikat; batas JP mengikat untuk UMUM.
- Valas dan bea, biaya proses, susut proses, porsi internal, beban penjualan khusus, `L1.8.KIRIM_UNIT`, `L1.8.KOMISI_PCT`, talangan, derivatif, dan PPh final semuanya kosong.
- Retur unit baru dan bekas, selisih terima unit bekas, dan insentif selain unit baru kosong. Karena itu mutasi insentif atas unit neto retur tidak bisa tertangkap dan tidak dipakai.
- `HC_MEKANIK` dengan jam hadir per mekanik nol (dijaga) tidak teruji.
- `UTIL_MEKANIK[refund]` dan `BIAYA_MEKANIK_UNIT[refund]` memakai cabang nol karena kapasitas kosong.
- Status AKTUAL tidak teruji: `VARIANS_GUDANG` dan tiga CEK L3 (`CEK_ARUS_STOK`, `CEK_RABAT`, `CEK_JAM_TERJUAL`) tidak dinilai.

## Revisi 11 (jenis `kalimat`)

### Yang berubah
- K-27; O.1 (`KLAIM_TERIMA_RP`); O.2 kalimat pembuka (hubungan kontrol TB); O.3 laba per unit baru (tanpa selisih BBN).
- MUTASI: 22 baris, tidak ada yang diganti atau ditambah. Mutasi atas suku biaya proses hasilnya sama; mutasi atas `L3.OPS34.MARGIN_UNIT_BARU` tidak mengenai pos yang dinilai.
- Rakitan: sebelum disunting, hasil perakit terbukti sama byte demi byte dengan KEBIJAKAN lama (bahan OPS-29 sudah beku sejak kerja 10). `bangun_kebijakan.py` kini menerima nama berkas sebagai argumen untuk merakit ke tempat lain.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN lama. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` 4.677 sel, 3 beda (semuanya `MARGIN_UNIT_BARU`); `tb_akhir.csv` 336 sel, 0 beda; K-27 9 dari 9; laba per unit baru 3 dari 3; kontrol TB 6 dari 6; mutasi 22 dari 22; rakitan sama.
- `hitung_tangan.py` disesuaikan: 2.088 sel, 0 beda; POS-LAPORAN 123 dari 123; POS-RINCI 465 dari 465; TB 336 sel, 0 beda. `bukti_mutasi.py` 22 dari 22 (hitung tangan, bukan mesin).

### Cabang yang tidak teruji
- Biaya proses sendiri per unit kosong.

### Keraguan
- Keraguan 4 di atas SELESAI untuk selisih BBN yang terhitung dua kali. Bagian lain tetap: refund ditambahkan ke setiap unit baru, dan bunga stok memakai hari stok memo.
