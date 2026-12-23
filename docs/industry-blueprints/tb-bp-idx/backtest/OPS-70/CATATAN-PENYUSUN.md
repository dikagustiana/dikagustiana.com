# CATATAN PENYUSUN: kunci OPS-70 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` dan `masukan/*.csv` OPS-70 apa adanya; `masukan/` tidak diubah. Skrip: `/home/claude/skenario_ops70/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (pecahan penuh, dibulatkan hanya saat ditulis, `python3 -I`).

## A. Independensi

1. Berkas terlarang tidak dibuka isinya dan tidak ada mesin hitung yang dijalankan.
2. Satu kali `ls` pada `skenario_ops70/` (folder kerja sendiri) memperlihatkan nama `tulis_masukan.py`. Isinya tidak dibuka.
3. `TAMBAHAN-KUNCI-G.md`: dibaca bagian penyusun kunci; judul bagian lain ikut terlihat, isinya tidak.
4. Contoh OPS-31 yang dibuka: `tulis.py`, sebagian `hitung.py` dan `kunci_md.py`, `CATATAN-PENYUSUN.md`, dan beberapa baris awal kuncinya. Semua rumus OPS-70 ditulis baru dari kebijakan.

## B. Tafsiran yang dipakai

1. **K-90, piutang agen (DIGANTI, lihat bagian G).** Sebelum revisi 10 faktor 1,11 dikenakan pada seluruh tagihan kredit (nilai transaksi penuh + biaya layanan). Terpengaruh: `MK_ASET`, `AK_OPERASI`, `KAS`, `AKUN:PIUTANG`, `CKPN`.
2. **K-242, eliminasi internal.** Dasarnya pendapatan neto iklan sesudah insentif; dikurangkan penuh dari pendapatan, beban pokok, dan pembelian. Dasar piutang dan dasar PPN iklan memakai faktor (1 − 12%) atas nilai ditagih, yaitu sebelum insentif, sehingga dasarnya berbeda. Komisi, saldo iklan prabayar, dan biaya penayangan tidak dieliminasi.
3. **K-234, faktor serap E1.** Acuan = terbesar dari utilisasi aktivitas dan ruang. Februari: ruang 0,684905, tetapi aktivitas `terima` 0,749701 lebih tinggi sehingga menjadi acuan. Dalam skenario ini ruang simpan tidak pernah menjadi acuan.
4. **K-233 dan K-34, cakupan menganggur.** Bagian tetap mencakup semua pool, termasuk SDM dan penyusutan; bagian mengikuti kegiatan tidak ikut.
5. **K-212, jam orang tersedia.** Orang per lini × lini × shift × jam per shift × hari kerja; shift dihitung sekali dan tanpa faktor henti.
6. **K-26 (diperbarui revisi 11, lihat bagian H).** Iklan prabayar = NTB bulan berikut × (1 − porsi kredit) × 15 ÷ hari kalender bulan berjalan; Maret memakai NTB Maret.
7. **K-215.** Hari target dibagi hari kalender bulan berjalan, bukan bulan berikut.
8. **K-52.** Upah variabel E1 dan E12 dijumlah ke LANGSUNG lalu dibagi 0,6 dan 0,4. Pos rinci `UPAH_VARIABEL` tiap engine ditulis sebelum pembagian itu.
9. **K-221, hari tagih klaim.** Hari 30 di Februari (28 hari) membuat piutang pemasok utama melebihi klaim bersih sebulan. Tidak dibatasi. Hal yang sama berlaku untuk utang usaha dan utang lain-lain (30 ÷ 28).
10. **K-64.** Nilai kini memakai pembayaran bulan mulai untuk ke-36 pembayaran, dengan pembayaran pertama tidak didiskonto.
11. **Akun yang disebut bernilai nol di O.2** ditulis dengan nilai 0.
12. **Tanda.** Baris `AKUN:` debit positif, kredit negatif. Pos rinci dan pos laporan mengikuti tanda kebijakan.

## C. Kejanggalan yang dihitung apa adanya, tidak dibetulkan

1. (TIDAK BERLAKU LAGI sejak revisi 10, kecuali pada saldo pembuka.) Piutang agen memuat PPN 11% atas nilai transaksi penuh, padahal PPN keluaran agen hanya atas komisi neto dan biaya layanan. Piutang agen menjadi lebih tinggi dan kas lebih rendah.
2. Beban pokok gabungan dikurangi seluruh penjualan internal, walaupun E1 tidak mencatat beban iklan internal di pos mana pun. Laba kotor tetap, tetapi beban pokok dan pembelian barang dagang menjadi lebih kecil daripada yang benar-benar terjadi.
3. PPN masukan 10% yang tidak dapat dikreditkan tidak menjadi beban, sedangkan utang hanya memuat 9,9%. Porsi itu tidak muncul di laporan.
4. Utang usaha dihitung dari pembelian bruto, sedangkan klaim dan rabat menjadi piutang pemasok; keduanya tidak disalinghapuskan.
5. 40% upah borongan gudang dipikul E12 dan 60% upah tenaga lepas E12 dipikul E1.
6. Unit pesanan dan satuan tayang dijumlah sebagai satu basis alokasi pool E12.
7. PPN keluaran agen dan iklan tidak dikurangi insentif penjual, walaupun insentif itu mengurangi pendapatan.
8. PPh Februari negatif (−43.371.292) karena metode tahun berjalan; tidak ada aset pajak atas rugi selain saldo tangguhan yang diisi.
9. TB menurut sifat memuat `IDLE` sebagai pencatatan kedua. Tanpa `IDLE`, akun laba rugi cocok dengan laba bersih kumulatif; dengan `IDLE`, berlebih 136.154.029 sejak Februari.

## D. Pernyataan kebijakan yang dicocokkan dengan hasil

Cocok: beban umum dasar 298 juta; amortisasi 22,5 juta per bulan; laba pelepasan 10 juta; pemulihan nilai persediaan di Januari dan Maret; pemulihan kerugian piutang di Februari; hanya Februari di bawah kapasitas normal pada kedua engine; penghasilan kena pajak kumulatif Februari dan Maret negatif; utang PPh Februari dan Maret negatif; rekening koran tetap nol; batas insentif (K-15a butir 6) dan batas nol pencairan, pembayaran penjual, serta setoran pungutan tidak mengikat.

## E. Pos dilewati dan yang belum teruji

1. Tidak ada pos `POS-LAPORAN.csv` atau `POS-RINCI.csv` yang dilewati. Akun `ELIMINASI` dan `MAP` (jenis memo) tidak ditulis karena kebijakan tidak menyebut isinya.
2. Tidak teruji oleh masukan ini: input skenario, porsi valas, peran PENGGUNA, blok kuota, dana titipan jangka panjang, rekening koran bergerak, lebih bayar PPN, PPh 29, pembayaran bonus, varians dan data aktual.
3. Uji mandiri berupa identitas (neraca, kas, mutasi stok dan saldo, pool habis, upah habis, TB) dan, sejak perbaikan di bagian F, mutasi kumulatif enam saldo serta kas operasi metode langsung. Uji itu tidak menangkap salah tafsir yang konsisten di kedua sisi. Tidak ada hitungan kedua yang terpisah.

## F. Perbaikan sesudah tinjauan mandor

Kesalahan ini ditemukan oleh mandor lewat pembanding, bukan oleh saya. Mandor menunjuk baris dan sebabnya; angka mesin tidak diberikan dan tidak saya lihat. Perbaikan didasarkan pada K-84.

**Yang salah.** `hitung.py` baris 354 (nomor baris sebelum perbaikan) menghitung utang PPh akhir dari `z['pph']`. Pada saldo pembuka nama itu berisi saldo utang PPh, tetapi pada bulan lalu berisi beban pajak kini. Januari benar; Februari dan Maret memakai arus bulan lalu sebagai saldo awal. Ini salah hitung, bukan soal tafsir.

**Yang dibetulkan.** Saldo pembuka diberi nama `pph_s`, sama dengan saldo bulanan, dan baris itu memakai `z['pph_s']`. Rujukan yang sama di `tulis.py` dan `kunci_md.py` ikut diganti; di `KUNCI.md` angka awal utang PPh yang tertulis juga keliru sebelumnya.
- Februari: 73.371.292 − 43.371.292 − 90.000.000 = −60.000.000 (sebelumnya −90.000.000).
- Maret: −60.000.000 + 0 − 90.000.000 = −150.000.000 (sebelumnya −133.371.292).

**Pos `kunci.csv` yang berubah** (selisih baru − lama, rupiah):

| Pos | Februari | Maret |
|---|---|---|
| L1.13.UTANG_PPH, L1.15.MK_LIAB, L1.15.TOTAL_LIAB, L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | +30.000.000 | −16.628.708 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | +30.000.000 | −46.628.708 |
| AKUN:UTANG_PPH (kredit negatif) | −30.000.000 | +16.628.708 |

Selisih satu rupiah pada beberapa pos berasal dari pembulatan. Januari, laba rugi, ekuitas, dan seluruh `kunci_rinci.csv` tidak berubah.

**Pola yang sama di pos lain.** Semua nama yang dibaca dari bulan lalu diperiksa satu per satu (kas, kas dibatasi, modal kerja, penyisihan, cadangan, PPN, provisi, imbalan kerja, pinjaman, rekening koran, pajak tangguhan, modal, saldo laba, OCI). Semuanya saldo di kedua sisi; hanya PPh yang salah.

**Mengapa pemeriksaan sebelumnya tidak menangkapnya.** Kas dihitung dengan metode tidak langsung dari perubahan liabilitas modal kerja. Saldo utang PPh yang salah mengubah liabilitas dan kas sebesar jumlah yang sama, sehingga aset = liabilitas + ekuitas, kas akhir, dan jumlah TB tetap nol. Akun TB utang PPh diturunkan dari saldo yang sama, jadi bukan uji terpisah. Tidak ada uji mutasi khusus utang PPh, dan laporan pertama saya tidak menyebut celah itu.

**Uji yang ditambahkan.** Mutasi kumulatif utang PPh, PPN, imbalan kerja, provisi, pinjaman, dan saldo laba dari saldo pembuka; serta kas operasi metode langsung yang memakai pajak yang benar-benar disetor. Terhadap hitungan lama, uji utang PPh dan kas langsung gagal di Februari dan Maret; terhadap hitungan baru semuanya nol.

## G. Revisi 10

**Yang diubah di hitungan.** K-20 dan K-90 saja: PPN di piutang kanal E12 = dasar PPN keluaran kanal (K-80) × porsi kredit × porsi kena PPN × 11%, ditambahkan ke tagihan kredit sesudah eliminasi internal, lalu × hari piutang ÷ hari kalender. Dulu seluruh tagihan kredit dikali 1,11. Kanal ritel tidak berubah; kanal iklan diuji tetap sama dengan cara lama. Saldo pembuka dipakai apa adanya. Masukan tidak berubah. Uji keselarasan `tb_awal` dengan `saldo_awal` diperluas ke semua akun.

**Pos `kunci.csv` yang berubah** (baru − lama, rupiah; lama = kunci sesudah perbaikan bagian F; beda satu rupiah karena pembulatan):

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.15.KAS, AKUN:KAS; AKUN:PIUTANG bertanda terbalik | +544.392.186 | +480.677.670 | +633.015.261 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | +544.392.186 | −63.714.516 | +152.337.591 |
| L1.15.MK_ASET | −543.379.415 | −479.782.143 | −631.841.008 |
| L1.15.TOTAL_ASET | +1.012.771 | +895.527 | +1.174.252 |
| L1.13.UTANG_PPH, L1.15.MK_LIAB, L1.15.TOTAL_LIAB; AKUN:UTANG_PPH bertanda terbalik | +222.809 | 0 | 0 |
| L1.15.EKUITAS, L1.13.SALDO_LABA; AKUN:SALDO_LABA bertanda terbalik | +789.961 | +895.528 | +1.174.252 |
| AKUN:CKPN; AKUN:CKPN_BEBAN (kumulatif) bertanda terbalik | +1.012.771 | +895.528 | +1.174.253 |
| L1.15.BEBAN_JUAL | −1.012.771 | +117.244 | −278.726 |
| L1.15.EBIT, L1.15.EBITDA, L1.15.LSP | +1.012.771 | −117.243 | +278.726 |
| L1.13.PPH | +222.809 | −222.809 | 0 |
| L1.13.PPH_YTD, AKUN:PAJAK_KINI (kumulatif) | +222.809 | 0 | 0 |
| L1.15.LABA_BERSIH, L1.15.LABA_KOMPREHENSIF | +789.961 | +105.566 | +278.726 |

`kunci_rinci.csv` tidak berubah: tidak ada pos rinci yang memuat piutang, dan `TAGIH_KREDIT` tetap tanpa PPN.

**Tafsiran dan kejanggalan baru.**
1. Dasar PPN iklan (K-80) sudah sesudah eliminasi internal, jadi PPN di dalam tagihan kredit tidak dikalikan (1 − 12%) lagi.
2. Porsi kredit yang sama dipakai untuk nilai transaksi dan untuk PPN atas komisi dan biaya layanan.
3. Piutang pembuka agen masih memuat PPN atas nilai transaksi penuh, sehingga kas Januari dan beban kerugian piutang Januari memuat penyesuaian sekali. Dihitung apa adanya; besarnya tidak dipisahkan karena susunan saldo pembuka tidak diberikan.

## H. Revisi 11

Kunci dan skrip sebelumnya disimpan di `skenario_ops70/kunci/lama10/`. Sebelum diubah, skrip lama dijalankan ulang di folder sementara dan menghasilkan kunci lama yang sama byte demi byte.

**Yang diubah di hitungan.**
- **K-26:** saldo iklan prabayar = NTB iklan bulan berikut × (1 − porsi kredit 30%) × 15 ÷ hari kalender bulan itu. Porsi internal tidak dikurangkan. Saldo pembuka 480.000.000 dipakai apa adanya.
- **K-217:** klaim saat terima tanpa biaya proses sendiri. Harga perolehan di skrip memang tidak pernah memuat biaya proses, jadi rumusnya tetap. Ditambah penjaga yang menghentikan skrip bila `L2.E1.BIAYA_PROSES_UNIT` atau `L2.E1.SUSUT_PROSES_PCT` terisi. Keduanya kosong; cabang ini tidak teruji.
- K-96 hanya berganti keterangan. Masukan tidak berubah.

| Bulan | NTB iklan bulan berikut | × (1 − 30%) | × hari | Saldo baru | Saldo lama |
|---|---|---|---|---|---|
| Januari | 850.000.000 | 595.000.000 | 15 ÷ 31 | 287.903.225,81 | 411.290.322,58 |
| Februari | 1.296.000.000 | 907.200.000 | 15 ÷ 28 | 486.000.000,00 | 694.285.714,29 |
| Maret (memakai Maret sendiri) | 1.296.000.000 | 907.200.000 | 15 ÷ 31 | 438.967.741,94 | 627.096.774,19 |

**Pos `kunci.csv` yang berubah** (baru − lama, rupiah; beda satu rupiah karena pembulatan). Semua 24 baris yang berubah ada di tabel ini:

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.15.KAS, AKUN:KAS, L1.15.MK_LIAB, L1.15.TOTAL_ASET, L1.15.TOTAL_LIAB; AKUN:K16_UM_PELANGGAN bertanda terbalik | −123.387.097 | −208.285.714 | −188.129.032 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | −123.387.096 | −84.898.618 | +20.156.682 |

`kunci_rinci.csv`: hanya `L2.E12.UM_PELANGGAN` kanal iklan penjual, tiga bulan. Laba rugi, pajak, PPN, piutang, pinjaman, dan ekuitas sama baris demi baris. Rekening koran tetap nol.

**Kontrol.** 74 identitas dan 6 uji TB tepat nol pada pecahan penuh, termasuk kas operasi metode langsung, jumlah akun neraca, dan akun laba rugi tanpa `IDLE` terhadap minus laba bersih kumulatif.

**Tafsiran dan kejanggalan.**
1. Porsi kredit yang dipakai adalah porsi bulan yang NTB-nya dihitung (bulan berikut). Porsinya tetap 30%, jadi pilihan itu tidak mengubah angka dan tidak teruji.
2. Saldo turun 192.096.774,19 di Januari. Kebijakan menyatakan saldo pembuka memakai cara lama, sehingga penurunan itu bercampur antara perbedaan cara dan gerak usaha. Dihitung apa adanya dan tidak dipisahkan.
3. Saldo ini tidak dikurangi porsi internal, padahal 12% iklan dibeli ritel sendiri dan tidak dibayar pihak luar. Sesuai bunyi K-26, dibiarkan.

**Independensi:** tidak ada berkas terlarang yang dibuka untuk revisi ini. `KEBIJAKAN.md` menyebut angka contoh Januari (287.903.225,81), yang terbaca sebelum skrip diubah dan tidak dipakai sebagai masukan.
Untuk revisi 11 `TAMBAHAN-KUNCI-G.md` terbaca seluruhnya, termasuk bagian penulis kebijakan; isinya aturan kerja, tanpa rumus atau angka paket ini. Daftar nama berkas di folder paket juga terlihat lewat `ls`, isinya tidak dibuka.
