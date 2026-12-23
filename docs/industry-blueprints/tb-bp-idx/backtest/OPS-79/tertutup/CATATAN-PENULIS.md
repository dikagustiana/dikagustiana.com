# CATATAN PENULIS KEBIJAKAN: OPS-79 (engine E5 + E6)

Status: usulan. Ditulis dari kolom `rumus` registry paket, `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Diperiksa dengan `cmp`: registry L1 identik dengan OPS-37, 38, 39, 40, 41, 43, 44, 58, PRD-77; L2-E5 identik dengan OPS-40, 43, 58, PRD-77; L2-E6 identik dengan OPS-37, 38, 39, 41, 44. Mesin hitung **tidak dijalankan**.

Pemeriksaan sendiri: `hitung_tangan.py` menghitung seluruh model dengan pecahan eksak dari `masukan/`, tanpa membaca registry, lalu membandingkan dengan keluaran mesin yang **sudah** dibuat mandor di `/tmp/s7/f/OPS-79`:
- pos laporan 123 dari 123 (41 × 3 bulan);
- POS-RINCI 285 dari 285 sel (40 pos; sama dengan jumlah sel mesin untuk id itu);
- akun TB 438 dari 438 (146 akun × 3 bulan);
- seluruhnya 1.578 sel dibanding, 0 beda.

Toleransi 1e-6 atau relatif 1e-11. Satu kalimat berubah karena perbandingan ini: akun LAIN_LAIN juga memuat uang jaminan yang dipotong. Batas bukti: skrip ditulis orang yang sama yang membaca rumus, dan kerangka lapis umumnya diambil dari skrip OPS-39. Jadi ia membuktikan cara hitungnya cocok, bukan bahwa kalimatnya cukup bagi pembaca yang belum melihat rumus; itu diuji penyusun kunci.

## 1. Keraguan atas rumus (lima terpenting di atas; kebijakan menggambarkan apa adanya)

1. **Tiket di muka dari dasar kotor** (celah 4 CATATAN-PAKET). `L3.OPS79.TIKET_DIMUKA_NETO` memakai `PDPT_KOTOR`, padahal pelanggan membayar tarif setelah potongan. Yang diperhitungkan lalu mengurangi `L2.E5.IF_DASAR_PIUTANG` yang memakai pendapatan neto, jadi piutang berjadwal terlalu rendah dan saldo tiket di muka terlalu tinggi.
2. **Tiket kedaluwarsa tidak melepas saldo tiket di muka.** Pendapatan `tiket kedaluwarsa` (84,1 juta di Januari, berjadwal) berasal dari intensitas × tarif, sedangkan `DIAKUI_MUKA` hanya garis lurus. Pendapatan itu kena PPN dan masuk dasar piutang usaha, padahal uangnya sudah diterima saat tiket dijual.
3. **Kapal baru disusutkan sebelum tersedia.** `UNIT_TERSEDIA` = armada akhir bulan lalu, tetapi `PENY_UNIT_BARU` mulai di bulan pembelian (87,5 juta di Februari).
4. **Satu porsi biaya bersama untuk semua jenis biaya** (juga di CATATAN-PAKET). 30% premi awak dan 30% penyusutan hak guna kapal sewa dipikul penjualan; 70% penyusutan dermaga dan terminal dipikul armada. Total beban pokok tidak berubah selama porsi berjumlah 1, tetapi biaya per tipe dan per kelas menyesatkan, dan bagian penyusutan yang tidak terserap memakai utilisasi engine yang bukan pemakainya.
5. **Penyisihan pengembalian memakai penyebut isian tetap.** `JAM_SAMPAI_KEMBALI` 24.000 di ketiga bulan dan estimasi penuh; tidak dikurangi jam berjalan maupun saldo provisi yang sudah ada (520 juta). Bila penyebut diisi menurun, penyisihan akan melebihi estimasi karena saldo lama tidak dikurangkan. Tidak ada cek saldo provisi lawan estimasi.
6. Kompensasi penumpang di pendapatan (beban) lain-lain, bukan pengurang pendapatan (sudah dicatat registry). Perlu keputusan pemilik menurut PSAK 115.
7. `UM_PEMASOK` untuk pembelian kapal turun 3,5 M di Februari sebagai arus kas operasi, sedangkan harga kapal 21 M penuh di investasi. Kas total benar, klasifikasinya tidak.
8. Pekerjaan pengembalian kapal sewa masuk dasar PPN masukan, tetapi pemakaian provisi umum tidak.

## 2. Celah registry baru

- **Biaya bahan E5 tidak punya akun beban di TB.** `L2.E5.PAKAI_RP` berakun `Persediaan bahan baku dan kemasan`; `BIAYA_BAHAN_T`, `BIAYA_BAHAN_Q`, dan `HPP_Q` tidak berakun. Beban makanan ada di laba rugi laporan tetapi tidak di akun TB mana pun: jumlah akun laba rugi berbeda dari laba sebesar 191.552.026; 328.209.778; 540.686.406 (kumulatif). E6 tidak kena karena `BEBAN_BBM` dan `BEBAN_BAHAN_AWAT` berakun. Dilihat dari registry, pola ini berlaku di semua paket E5 yang punya bahan. Bagian O.2 kebijakan menyebutnya. Usul: beri akun beban pada `HPP_Q` dan `BIAYA_BAHAN_T`.
- Celah 1 (`CEK_JADWAL_KAPASITAS` menjumlah satuan berbeda), 2 (amortisasi docking dua kali di rincian per perjalanan), dan 3 (`POIN_BEREDAR_MODEL` tidak bergulir) di CATATAN-PAKET sudah saya baca di rumusnya dan benar. Hanya memo atau cek; O.3 menyebut yang kedua.

## 3. Kebijakan lapis umum yang diubah (†)

K-01, K-02, K-03, K-04, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-54, K-56, K-58, K-61 sampai K-66, K-71, K-72, K-80 sampai K-86, K-90 sampai K-96, K-100 sampai K-103.
- K-82, K-84, K-85, K-95, K-96, K-102: perlakuan bertanda menggantikan kalimat kerangka "lebih bayar disajikan sebagai aset". PPN dan PPh lebih bayar teruji di Februari dan Maret.
- K-64: sewa mulai sebelum horizon; penyusutan dari nilai kini yang dihitung ulang, bukan dari saldo pembuka.
- K-65: sisa masa saldo awal kosong, jadi saldo pembuka dibagi masa manfaat.
- K-51, K-53, K-55, K-60, K-68, K-70, K-87, K-104 disalin utuh dari OPS-39; sejak revisi 10 salinannya ada di `potongan_umum.md` dan dibaca `bangun_kebijakan.py` dari sana.

## 4. Mutasi (`MUTASI.csv`, 23 baris)

`lama` ada tepat sekali di rumus tiap `id`; rumus hasil terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 23 dari 23 mengubah pos laporan dan akun TB. Uji dengan mesin adalah bagian mandor.
- Tidak mengubah pos rinci: dasar piutang, dasar PPN keluaran, kompensasi penumpang, PPN masukan pekerjaan pengembalian, overhead tunai armada, PPN masukan kapal dan docking.
- Tidak ada mutasi yang hanya tertangkap kunci rinci.
- Tarif pool kedua engine diuji (air di E5, bengkel di E6). Kedua engine tidak punya blok shift.

## 5. Cabang tak teruji oleh masukan ini

E5:
- Permintaan melebihi kapasitas (pro rata) dan permintaan ditolak; minimum tagihan; klaim pelanggan.
- Upah berbasis JAM dan BORONG; bahan menurut tipe; energi langsung per komponen nontarif; harga bahan USD.
- Dua penerimaan tiket di muka bermasa lebih dari dua bulan; saldo pembuka tiket di muka.
- Jam sampai pengembalian nol; saldo provisi negatif.
- Konstruksi, hak, piutang, bagi hasil, dan liabilitas konsesi; konten; insentif; sewa garis lurus; properti investasi.

E6:
- Seluruh blok pendapatan; pihak ketiga; penanganan muatan; input berkelompok LAIN; upah jam harian.
- Pelepasan kapal kelolaan dan kapal lama; batas "paling banyak" pada penyusutan dan amortisasi docking; docking baru di kelas kendaraan; sisa umur kosong.
- Batas nol jumlah dibeli; utilisasi armada di atas 1.

Kedua engine: pool dengan jumlah basis nol; porsi bersama yang tidak berjumlah 1; porsi penjualan internal.

Lapis umum:
- Pelunasan revolver, batas plafon, dan bunga revolver (ditarik baru di Maret); pembayaran bonus; rugi fiskal awal; aset habis umur; pelepasan aset; sewa yang mulai di dalam horizon atau bertujuan JUAL dan UMUM.
- Setoran modal, porsi valas, derivatif, kas dibatasi, PPh final, skenario, ongkos kirim, komisi, listing, dan talangan lapis umum: kosong.

## 6. Yang belum selesai

Tidak ada untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi dengan mesin (mandor) belum dibuat.

## 7. Revisi 10

Angka di bagian 1 sampai 6 menggambarkan keadaan sebelum revisi 10, kecuali yang diberi tanda.

**K-nn berubah.**
- R-a17: K-124, K-138, K-153, K-66, K-81, K-92.
- R-a16 (laten): K-128a; penegasan di K-118.
- Angka penanda saja: K-71, K-82.
- O.1, O.2, O.3, dan P(b) hanya mendapat keterangan. Tidak ada akun TB baru.

**Perakit.** `bangun_kebijakan.py` dulu membaca KEBIJAKAN OPS-39. Delapan paragraf umumnya disalin ke `potongan_umum.md`; sebelum penyuntingan, rakitan dari salinan itu sama byte demi byte dengan KEBIJAKAN lama.

**Pemeriksaan** (`hitung_tangan.py` diperbarui menurut kalimat baru, lawan `/tmp/s7/f/OPS-79` sesudah revisi; mesin tidak dijalankan):
- pos laporan 123 dari 123;
- POS-RINCI 285 dari 285 sel (40 pos, tidak ada yang diganti);
- akun TB 438 dari 438;
- seluruhnya 1.614 sel baris dibanding, 0 beda (toleransi 1e-6 atau relatif 1e-11).

Batas bukti sama seperti sebelumnya: orang yang membaca rumus juga yang menulis kalimat dan skripnya. Aturan pelepasan di K-128a hanya dibaca dari rumus; masukan ini tidak mengujinya.

**Mutasi.** 23 baris lama tetap terpasang dan tetap mengubah pos, termasuk `overhead tunai armada lupa jasa prasarana`. Tiga ditambah (jumlah 26): `IF_OVH_TUNAI`, `CAPEX_SUSUT`, `PENY_UNIT_BARU`. Di hitung tangan 26 dari 26 mengubah pos kunci; uji dengan mesin bagian mandor. Perubahan `UNIT_BUKA_ASAL`, `UNIT_BUKA_AWAL`, `PORSI_LEPAS`, dan `BRUTO_LEPAS` tidak diberi mutasi karena tidak ada kapal yang dilepas, jadi perusakannya tidak akan mengubah angka. OPS-62 menguji `UNIT_BUKA_ASAL` dan `PORSI_LEPAS`.

**Cabang baru yang tak teruji.** Seluruh rantai pelepasan kapal kelolaan, batas bawah nol penyusutan pembelian, dan faktor (1 - porsi) di saldo pembuka.

**Keraguan baru.**
1. **Pengurang penyusutan pembelian berumur lebih panjang dari kohort asalnya.** `CAPEX_SUSUT` negatif berjalan penuh `UMUR_UNIT` bulan sejak bulan lepas, sedangkan kohort yang dilepas habis lebih dulu. Bila ada pembelian lain yang masih disusutkan, ekornya mengurangi cicilan pembelian itu. Laten.
2. **Dua isian pelepasan terpisah.** `UNIT_LEPAS` mengubah jumlah kapal, `UNIT_LEPAS_KELOLA` mengubah nilai buku dan penyusutan; tidak ada cek yang membandingkannya. Laten.
3. **Tunjangan dan akomodasi awak dianggap seluruhnya tunai lewat kasbon.** Labelnya memuat akomodasi, yang dalam praktik bisa ditagih penyedia dengan faktur dan PPN. Bila begitu, bagian itu kini hilang dari utang lain dan PPN masukan. Perlu keputusan pemilik.
4. **Saldo pembuka akrual dan utang lain** tidak disesuaikan, jadi kas Januari bisa memuat penyesuaian sekali. Kebijakan menyebutnya.

## 8. Revisi 11

Angka dan jumlah di bagian 1 sampai 7 menggambarkan keadaan sebelum revisi 11. Celah "bahan E5 tanpa akun beban di TB" di bagian 2 selesai (R-b07).

**K-nn berubah.** K-71 (penanda), K-17c (laten), K-127. Bagian lain: O.2 (HPP, KAPITALISASI_BUNGA, kontrol TB, kalimat penutup) dan P(b). K-95 dan K-153 dibaca ulang; kalimatnya tetap benar.

**Perakit.** `bangun_kebijakan.py` hanya membaca `tertutup/` paket ini. Sebelum penyuntingan rakitannya sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Tidak ada yang perlu dibekukan.

**Pemeriksaan** (`hitung_tangan.py` diperbarui menurut kalimat baru, lawan `/tmp/s7/f/OPS-79`; mesin tidak dijalankan):
- pos laporan 123 dari 123; POS-RINCI 285 dari 285 sel; akun TB 444 dari 444 (148 akun);
- seluruhnya 1.623 sel baris dibanding, 0 beda.

`periksa_rev11.py` (keluaran sebelum lawan sesudah):
- sel laporan berubah 21 dari 6.165, semuanya turunan piutang klaim; akun TB lama berubah 4 dari 438 (`ARM_PIUTANG_KLAIM` dua bulan, `KAS`, `UTANG_BANK`);
- akun neraca berjumlah nol; akun laba rugi tanpa IDLE = minus laba bersih kumulatif di ketiga bulan; sisa IDLE 87.089.103 sejak Februari;
- akun HPP sama dengan jumlah biaya bahan E5 kumulatif.

Batas bukti sama seperti sebelumnya: orang yang membaca rumus juga yang menulis kalimat dan skripnya.

**POS-RINCI.** Tidak berubah; tidak ada id yang mati. Piutang klaim tidak menjadi pos rinci karena jumlahnya sudah 40 dan akun ARM_PIUTANG_KLAIM sudah menilainya.

**Mutasi.** 26 baris lama tetap ada tepat satu kali di rumusnya. Ditambah 4 (jumlah 30): `PIUTANG_KLAIM` tanpa batas, tanpa sisa klaim bulan lalu, dan dengan pembagi hari bulan itu; `BIAYA_BAHAN_Q` dengan harga beli. Di hitung tangan 30 dari 30 mengubah pos kunci; uji dengan mesin bagian mandor. Mutasi harga beli merusak beban bahan tanpa merusak persediaan, jadi neraca hasil mutasinya tidak seimbang; itu disengaja. `UTANG_KONTRAKTOR` tidak diberi mutasi karena isiannya kosong dan hasilnya akan sama.

**Tidak teruji.** Utang kontraktor. Saldo pembuka piutang klaim yang tidak nol. Batas "paling banyak 1" pada sisa klaim bulan lalu tidak mengikat.

**Keraguan baru.**
1. **Klaim lebih tua dari bulan lalu hilang dari piutang.** Hanya `CEK_HARI_KLAIM` (memo) yang memberi tanda, dan di sini nilainya nol. Laten.
2. **Saldo pembuka piutang klaim dianggap cair seluruhnya di Januari**, berapa pun hari klaimnya. Laten, karena saldonya nol.
3. **Nama akun HPP menyesatkan.** Di paket ini isinya hanya bahan E5, sedangkan namanya "Beban pokok penjualan – per produk". O.2 menyebutnya.
