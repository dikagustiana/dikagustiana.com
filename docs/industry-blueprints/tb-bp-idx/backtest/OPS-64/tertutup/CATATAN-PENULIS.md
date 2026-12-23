# CATATAN PENULIS KEBIJAKAN: OPS-64 (engine E9)

Status: usulan. Penulis membaca rumus registry (dan, untuk butir 1.1, potongan kode mesin `hitung.py` tentang pengisi lapis khusus dan atribut anggota, tanpa menjalankannya); penyusun kunci tidak. Mesin hitung tidak dijalankan; tidak ada angka uji di catatan ini.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **Metode investee lewat lapis khusus (P).** Saringan `[b: L2.E9.METODE=...]` membaca `L2.E9.METODE`, yang selnya diisi `L3.OPS64.METODE_INVESTEE` lewat `masuk_ke` (tanpa selektor, jadi selalu menang). Dari kode mesin, atribut anggota dicari dengan id baris yang sedang dihitung, yaitu id lapis khusus. Karena itu bagian P menyuruh kunci atribut `L3.OPS64.METODE_INVESTEE` di `anggota.csv`, sama dengan pola `L3.OPS41.KELOMPOK_INPUT` yang lulus di OPS-41. Bila penyusun menulis `L2.E9.METODE`, semua saringan bernilai nol: tidak ada akuisisi, dividen, bagian laba, nilai wajar, atau pelepasan, tanpa galat. Cadangan: isian `L3.OPS64.METODE_INVESTEE`, indeks `b=...`, periode `*`.
2. **Penyajian pendapatan investasi.** Pendapatan investasi neto tidak masuk pendapatan bersih atau beban pokok lapis umum; ia ditambahkan di laba usaha sesudah lain-lain (porsi usaha) dan sesudah beban keuangan (sisanya). Akibatnya: (a) akun TB "Beban pokok – jasa pendukung investasi" dan "Beban pokok – biaya transaksi investasi" tidak pernah muncul di pos beban pokok penjualan laporan (akun "Beban pokok – jasa pendukung investasi" juga menampung biaya bersama SDM yang memang di beban pokok); (b) "laba kotor investasi" lapis khusus berbeda dari laba kotor lapis umum; (c) analisis impas lapis umum (L1.7) hanya melihat jasa manajemen. Untuk holding murni laba kotor lapis umum = jasa manajemen − biaya bersama, yang mungkin bukan maksud flowchart. Kebijakan menulis apa adanya (K-16, K-36, K-37, K-100).
3. **Dividen dari laba bulanan investee.** Dividen per lembar = laba investee bulan itu × rasio pembayaran ÷ lembar beredar, jadi dividen timbul setiap bulan ada laba, tanpa tanggal pengumuman. Laba negatif dengan rasio terisi menghasilkan dividen **negatif** (tidak ada batas nol). Ditulis di K-24; syarat 7 menghindarinya.
4. **Dua dasar lembar yang berbeda.** Dividen memakai lembar awal bulan, sedangkan persentase kepemilikan untuk bagian laba memakai lembar akhir bulan (termasuk lembar dibeli bulan itu, tanpa prorata hari). Ditulis apa adanya (K-20, K-24, K-27).
5. **Piutang dividen.** Rumus `MIN` membuat seluruh piutang bulan lalu tertagih kapan pun butir (b) lebih kecil, terlepas dari tanggal hak dividen bulan lalu; bila hari tanggal hak ke kas lebih panjang dari sebulan, piutang lama baru tertagih sekaligus saat ada dividen baru yang lebih kecil. Ditulis di K-26.
6. **Biaya transaksi tanpa penjaga harga beli.** Lembar dibeli dijaga `KOSONG(harga beli)`, tetapi biaya transaksi = anggaran × persen tidak. Anggaran yang diisi tanpa harga beli menimbulkan biaya transaksi (dikapitalisasi atau dibebankan) tanpa lembar. Harga beli yang diisi nol menimbulkan galat bagi nol (bukan nol). Ditulis di K-21 dan P.
7. **Pelepasan atas saldo awal bulan.** Porsi dilepas = lembar dilepas ÷ lembar awal, paling banyak 1, dan nilai dilepas dari nilai awal bulan. Bila pelepasan melebihi lembar awal (karena ada pembelian bulan itu), porsi terpotong 1 dan nilai akuisisi bulan itu tetap utuh walau lembarnya ikut terjual. Lembar akhir negatif hanya dicek memo (`CEK_LEMBAR`). Syarat 19 melarangnya.
8. **NW_OCI tidak didaur ulang dan tidak dipindah ke saldo laba** saat dilepas (catatan registry sendiri mengakuinya). Hasil pelepasan NW_OCI di bursa tetap kena PPh final (K-34), dan PPh final itu masuk laba rugi walau keuntungannya di OCI.
9. **Koreksi fiskal (K-35).** Seluruh dividen dikecualikan tanpa syarat kepemilikan; perubahan nilai wajar NW_LR yang dikeluarkan saat belum terealisasi tidak dibalik saat dilepas (laba pelepasan NW_LR di luar bursa dikenai pajak hanya atas selisih terhadap nilai wajar awal bulan); biaya transaksi NW_LR dan biaya jasa pendukung tidak dikoreksi walau terkait penghasilan final atau dikecualikan. Catatan registry menyebut perlu konfirmasi konsultan pajak.
10. **PPh final: beban = setoran.** Dua baris memakai rumus identik, jadi saldo PPh final tidak pernah bergerak dari saldo pembukanya, dan saldo pembuka yang tidak nol tidak pernah lunas. Ditulis di K-34 dan K-86.
11. **Bunga obligasi** = nilai wajar awal bulan × suku efektif ÷ 12 (bukan nominal × kupon), dan tidak disaring metode (investee BIAYA atau EKUITAS dengan nilai wajar awal tidak nol akan berbunga). Tanpa piutang bunga. Sama untuk bunga pinjaman anak.
12. **Penurunan nilai:** jumlah terpulihkan "kosong" lawan "nol" berbeda total (nol menurunkan seluruh nilai). Tidak ada pemulihan. Untuk investee NW jumlah terpulihkan tidak berpengaruh (nilai penyertaan nol) tetapi memicu `CEK_METODE_ISIAN`.
13. **Harga pasar NW kosong** membuat nilai akhir nol (rugi nilai wajar penuh) tanpa galat. Ditulis di K-28.
14. **Titipan kas entitas anak** masuk liabilitas modal kerja, jadi arusnya di operasi; catatan registry mengakui klasifikasi pendanaan belum dimodelkan.
15. **Pembagi tanpa penjaga:** lembar beredar (persentase kepemilikan dan dividen per lembar, untuk setiap investee bermetode sah, juga obligasi); harga beli yang diisi nol; pos memo per investee yang dibagi nilai awal (hasil total, hasil dividen), hasil portofolio, rasio utang portofolio, rasio dividen dibayar, dan analisis impas lapis umum.
16. **Isian lapis umum yang mati di paket ini:** ongkos kirim per unit (unit terjual engine nol), tarif jam harian, hari utang bahan, skenario bahan dan energi. Kebijakan menyebutnya (K-08, K-40, K-52, K-91).
17. **Investee tanpa metode sah:** hasil pelepasannya tidak masuk kas, tetapi lembarnya tetap berkurang dan `CEK_PARTISI_DIV` tidak nol. Kebijakan mewajibkan metode sah (K-10).
18. **Pinjaman anak:** cadangan kerugian kredit hanya persen × pokok akhir, tanpa tahap; beban bisa negatif (pemulihan) dan ikut koreksi fiskal.
19. **Kapasitas pendanaan** (`KAP_DANA`, `CEK_KAP_DANA`) memo saja; tidak membatasi akuisisi atau pencairan.

## 2. Kalimat lapis umum yang diubah

Lapis 1 paket ini identik dengan lapis 1 OPS-41 (dibandingkan kolom id sampai rumus), jadi rumusan OPS-41 untuk PPN dan PPh bertanda, pajak tangguhan bertanda, dan saldo pembuka biaya dibayar di muka dipakai lagi. Yang berbeda hanya isi antarmuka E9.

Bertanda † (34 nomor): K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-80, K-81, K-82, K-83, K-84, K-85, K-86, K-90, K-91, K-92, K-94, K-95, K-96, K-100, K-101, K-102, K-103, K-104.
- Kerangka menyebut id yang tidak ada di registry: `L2.E9.HARGA_USD` (K-09), `L2.E9.BASIS_UPAH` dan `L2.E9.TARIF_BORONG` (K-52). Dihapus.
- K-45: rujukan amortisasi biaya dibayar di muka K-63 dikoreksi menjadi K-65 (salah rujuk yang sama seperti di OPS-41).
- K-83: penghasilan kena pajak memuat koreksi fiskal dari engine (`L2.IF.KOREKSI_FISKAL`), yang di paket lain nol.
- K-86: PPh final hidup (bukan nol) dan saldonya tetap.
- K-100, K-102, K-103: letak pendapatan investasi neto (dua tempat), saldo investasi di jumlah aset, bagian nonkas investasi di operasi, arus investasi engine.
- Tidak diubah: K-02 sampai K-05 (K-03 tidak terpakai karena tidak ada target stok), K-42, K-43, K-51, K-53, K-54, K-55 (penanda dihapus), K-57, K-60, K-61, K-63, K-64, K-67, K-68, K-70, K-71, K-72, K-87, K-93.

## 3. Blok engine: hidup, netral, memo

- **Shift: tidak ada di E9.** **Tarif pool mengikuti kegiatan: tidak ada** (E9 tidak punya pool, faktor serap, atau kapasitas menganggur). Bagian P menyatakannya; tidak ada syarat atau mutasi untuk keduanya.
- Hidup: jasa manajemen per kanal; lembar, akuisisi, biaya transaksi, dan pelepasan per investee untuk empat metode; dividen dan piutang dividen; bagian laba; nilai wajar LR dan OCI; bunga obligasi; penurunan nilai; pinjaman anak, bunga, dan cadangan kerugian kredit; titipan kas; PPh final; koreksi fiskal; posisi pendapatan investasi; biaya bersama ke beban pokok; biaya jasa pendukung.
- Netral: porsi penjualan internal. Ekspor engine yang selalu nol: pendapatan sampingan, unit terjual, bagian variabel beban pokok, pembelian, persediaan, aset operasi lain, laba rugi lain, upah variabel, kebutuhan operator dan pekerja harian, overhead tunai, beban penjualan engine, beban keuangan engine, aset tetap dan capex engine, pelepasan dan penyusutan aset engine, kas dibatasi, bunga dikapitalisasi, beban jual nonkas.

## 4. Mutasi

24 mutasi di `tertutup/MUTASI.csv` (format OPS-41). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (diperiksa `periksa_penulis.py`). Diperkirakan semuanya tertangkap kunci laporan bila syarat P dipenuhi; tidak ada yang dirancang hanya untuk kunci rinci.

**Bisa jatuh ke kunci rinci saja** bila syaratnya dilanggar:
- "biaya transaksi dibebankan untuk NW_OCI bukan NW_LR": bila biaya transaksi NW_LR dan NW_OCI sama besar di bulan yang sama, jumlah laba rugi dan kas tidak berubah (syarat 5 melarangnya).

**Bergantung pada syarat skenario** (lolos bila syaratnya dilanggar):
- persentase dari lembar awal (syarat 5 dan 9: akuisisi EKUITAS di bulan berlaba);
- dividen dari lembar akhir (syarat 7: dividen di bulan lembarnya berubah);
- batas piutang dividen (syarat 8: hari kas lebih panjang dari bulan, piutang lalu nol);
- pelepasan EKUITAS, NW_OCI ke laba rugi, selisih OCI pelepasan, dan PPh final saham dari seluruh hasil (syarat 6);
- nilai wajar dari lembar awal dan bunga obligasi dari nilai akhir (syarat 5, 6, 10);
- penurunan nilai dari nilai awal (syarat 11);
- bunga dan cadangan pinjaman anak dari pokok akhir atau awal (syarat 12);
- dua mutasi koreksi fiskal (syarat 15: penghasilan kena pajak positif; syarat 6: pelepasan di luar bursa berlaba);
- posisi pendapatan investasi (syarat 16);
- penyusutan aset hak guna pabrik di beban pokok (syarat 17).

## 5. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py` (salinan pola OPS-41): id di baris Input ada di DAFTAR-INPUT; id saldo awal ada di POS-SALDO; semua 55 input engine dan lapis khusus disebut di baris Input; tidak ada rujukan K tanpa definisi; POS-RINCI (40 baris) cocok registry; `lama` mutasi ada di rumus dan hasilnya terbaca parser; tidak ada penanda atau nama fungsi rumus di dokumen. Satu-satunya temuan: teks "L1.17" (nama bagian skenario, bukan id) di syarat 18, sama dengan OPS-41.
- Mesin hitung tidak dijalankan. Registry, paket, mesin, dan `alat/` tidak diubah. `MUTASI.csv` ada di `tertutup/`; `uji_mutasi_kunci.py` membaca `MUTASI.csv` di akar folder paket, jadi mandor menyalinnya ke sana setelah kunci dikunci.
