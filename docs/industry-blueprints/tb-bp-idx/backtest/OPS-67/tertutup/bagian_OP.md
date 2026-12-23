## O. Engine dan lapis khusus OPS-67 yang tidak memengaruhi laporan
Pos analisis berikut adalah memo atau subtotal ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: NTB menurut peran, NTB prinsipal yang tidak dijual kredit (dasar K-26), pendapatan neto menurut peran dan rasionya terhadap NTB, rasio pendapatan neto terhadap NTB per kanal, laba kotor dan laba kotor per unit per kanal, bagian variabel beban pokok, upah variabel dan overhead variabel per kanal, kebutuhan staf layanan, penerimaan tunai dan penyelesaian ke pemasok seluruhnya, nilai refund menurut peran, cek kapasitas jam layanan, cek kuota blok (K-17), cek mutasi blok (saldo Rp = stok × harga rata-rata), cek struktur kas dibatasi lawan dana titipan, piutang refund, dan dana jamaah, dan cek alokasi habis;
- di lapis khusus: nilai penjualan bruto per kanal, biaya tur per peserta, titik impas unit, rasio dan margin per kanal, dan jumlah ulang per pos (komisi dan insentif, paket, biaya layanan, komisi batal dan refund paket, pendapatan neto, uang muka, biaya langsung, biaya pembayaran, biaya tur, biaya pihak ketiga, blok hangus, kompensasi, selisih tarif, kas dibatasi, kewajiban pemasok, deposit, kasbon, piutang refund, piutang korporat, dana jamaah, pungutan, dan refund peran agen).

**Pos rinci `L2.E12.UM_PELANGGAN`** (K-26): saldo akhir bulan uang muka pelanggan engine per kanal, dari NTB prinsipal bulan berikut yang tidak dijual kredit. **Tidak** termasuk bagian yang dijual kredit, dana jamaah (K-25), dana titipan kanal AGEN (K-22), PPN, atau uang muka pelanggan lapis umum (K-93). Di TB saldo ini ada di akun `K16_UM_PELANGGAN` (kredit), bukan `UM_JUAL`.

**Kontrol TB.** Jumlah semua akun neraca = nol (debit positif, kredit negatif). Akun laba rugi bersifat kumulatif sejak Januari. Akun `IDLE` (beban kapasitas menganggur, K-34) mencatat sekali lagi biaya yang sudah ada di akun sifatnya dan belum punya akun lawan. Karena itu jumlah semua akun laba rugi **tanpa** `IDLE` = − laba bersih kumulatif.

Pembanding aktual (NTB menurut sistem reservasi, setoran menurut rekening koran penampung dan operasional, saldo rekening penampung, konfirmasi pemasok, nota komisi, uang muka, piutang refund, persediaan blok, dan deposit menurut buku besar, unit terbit dan unit disetel) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L3.OPS67.TIKET_TERBIT (mengisi L2.E12.TIKET_TERBIT_AKTUAL), L3.OPS67.TIKET_DISETEL (mengisi L2.E12.TIKET_SETEL_AKTUAL). Jangan mengisi L2.E12.TIKET_TERBIT_AKTUAL dan L2.E12.TIKET_SETEL_AKTUAL.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E12`; daftar ini mengisi L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL dan menggantikan daftar di L3.OPS67.KANAL, L3.OPS67.PERAN, L3.OPS67.KOMPONEN, L3.OPS67.POOL):
- kanal `c`: `tiket pesawat`, `hotel dan akomodasi darat`, `paket tur grup`, `visa dan dokumen perjalanan`, `perjalanan ibadah`, `korporat berkredit`;
- peran `w`: `AGEN`, `PRINSIPAL` (urutan ini);
- komponen biaya tur `m`: `akomodasi dan hotel`, `transportasi darat`, `makan dan tiket masuk`, `pemandu dan tip`, `transfer dan perlengkapan`;
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-32: `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan`. Porsi variabel pool (K-33) diisi menurut nama ini.

**Peran dan pelanggan menurut kontrak per kanal** ditulis di `isian.csv` (bukan di `anggota.csv`): id `L3.OPS67.PERAN_KANAL` dan `L3.OPS67.PELANGGAN_KONTRAK_KANAL`, indeks `c=<nama kanal>`, periode `*`, nilai teks persis. Isian ini wajib untuk keenam kanal:

| Kanal | Peran | Pelanggan menurut kontrak |
|---|---|---|
| tiket pesawat | AGEN | PENGGUNA |
| hotel dan akomodasi darat | AGEN | MERCHANT |
| paket tur grup | PRINSIPAL | PENGGUNA |
| visa dan dokumen perjalanan | AGEN | PENGGUNA |
| perjalanan ibadah | PRINSIPAL | PENGGUNA |
| korporat berkredit | AGEN | MERCHANT |

**Nama yang wajib persis** (dirujuk rumus engine):
- peran `w` (lingkup `E12`): `AGEN`, `PRINSIPAL`; nilai pelanggan menurut kontrak: `PENGGUNA`, `MERCHANT`;
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama kanal dan komponen tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Kanal `c` dipakai bersama lapis umum (piutang, porsi kena PPN, cadangan kerugian, uang muka pelanggan lapis umum, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- stok blok akhir bulan lalu + pembelian blok (unit) di **setiap kanal dan setiap bulan, termasuk kanal AGEN** (K-28a). Karena kanal AGEN tidak pernah membeli blok, setiap kanal AGEN wajib punya stok blok pembuka lebih dari nol (dengan saldo Rp-nya) dan porsi hangus di bawah 1;
- jam tersedia (K-30): jumlah orang LANGSUNG × porsi biaya bersama + pemandu harian, jam kerja per orang per hari, dan hari kerja, di setiap bulan;
- jumlah jam layanan semua kanal (K-31, K-35);
- jumlah unit terjual, jumlah jam sistem, dan jumlah luas ruang semua kanal (K-35), juga bila pool yang memakainya bernilai nol;
- utilisasi kapasitas normal (K-34);
- supaya pos memo tidak galat: NTB dan unit terjual setiap kanal tidak nol di setiap bulan, NTB setiap peran tidak nol, jumlah unit blok dipakai tidak nol, dan laba kotor semua kanal tidak nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Enam kanal, dua peran, lima komponen, sembilan pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Peran dan pelanggan menurut kontrak seperti tabel di atas. Unit terjual dan nilai per unit tidak nol di setiap kanal dan bulan. NTB prinsipal **berubah** antarbulan di kedua kanal PRINSIPAL (supaya "bulan berikut" di K-26 dan K-28 teruji).
3. Pendapatan agen: tingkat komisi tidak nol di semua kanal AGEN; insentif volume tidak nol di paling sedikit satu kanal AGEN; biaya layanan per unit tidak nol di paling sedikit satu kanal AGEN. Tingkat pembatalan tidak nol di paling sedikit dua kanal AGEN (salah satunya `korporat berkredit`) dengan porsi komisi dibalik di antara 0 dan 1 (bukan 0, bukan 1).
4. Prinsipal: tingkat pembatalan tidak nol di kedua kanal PRINSIPAL.
5. Poin: persen poin diterbitkan, ditebus, dan kedaluwarsa tidak nol di paling sedikit satu kanal AGEN dan satu kanal PRINSIPAL, masing-masing dengan saldo awal liabilitas poin tidak nol.
6. Promo dan insentif mitra (K-15a): promo tidak nol di paling sedikit satu kanal PENGGUNA dan di kanal MERCHANT `hotel dan akomodasi darat`; insentif mitra tidak nol di kedua kanal MERCHANT dan di paling sedikit satu kanal PENGGUNA. Di paling sedikit satu kanal dan bulan, imbalan kepada pelanggan menurut kontrak **melebihi** pendapatan sebelum imbalan (batas K-15a butir 6 mengikat). Di `hotel dan akomodasi darat`, pendapatan sebelum imbalan **lebih besar** dari insentif mitra (batas tidak mengikat). Paling sedikit satu kanal PRINSIPAL punya pengurang pendapatan tidak nol.
7. Tagihan dan piutang: porsi kredit di antara 0 dan 1 di `korporat berkredit` dan kosong di kanal lain. Hari piutang (DSO) tidak nol di `korporat berkredit`; porsi kena PPN tidak nol di semua kanal; persen biaya kartu tidak nol di `korporat berkredit` dan paling sedikit satu kanal lain.
8. Dana titipan: hari dana titipan tertahan, hari menunggu kredit refund, dan hari utang pemasok tidak nol di semua kanal AGEN. Porsi penampung 1 di paling sedikit dua kanal AGEN yang punya pembatalan (salah satunya `korporat berkredit`) dan di `perjalanan ibadah`, dan kosong di paling sedikit satu kanal AGEN lain. Setoran ke pemasok (K-22, K-23, K-27a) positif setiap bulan (batas minimal nol tidak terpicu).
9. Dana jamaah di `perjalanan ibadah`: saldo awal, setoran, dan porsi harga dibayar dari dana jamaah tidak nol. Di paling sedikit satu bulan, setoran bulan itu **lebih kecil** dari NTB prinsipal × porsi dana jamaah, sedangkan saldo bulan lalu + setoran lebih besar dari angka itu.
10. Uang muka pelanggan: hari membayar sebelum berangkat tidak nol di kedua kanal PRINSIPAL. Dompet: porsi dan hari mengendap tidak nol di paling sedikit satu kanal. Pungutan: persen dan hari ditahan tidak nol di `tiket pesawat`.
11. Blok kanal PRINSIPAL: tarif net, hari stok blok, dan porsi hangus tidak nol; pembelian blok positif setiap bulan; tarif net **berbeda** dari biaya per unit saldo awal (supaya harga rata-rata berbeda dari harga beli). Unit blok dipakai berubah antarbulan. Kanal AGEN: stok blok pembuka lebih dari nol, porsi hangus tidak nol di paling sedikit satu kanal AGEN (di bawah 1). Kuota blok boleh diisi (memo).
12. Deposit: saldo awal deposit dan porsi pembelian dilunasi deposit (di antara 0 dan 1) tidak nol di paling sedikit satu kanal PRINSIPAL; deposit dibayar tidak nol di paling sedikit satu bulan.
13. Biaya langsung: biaya per unit tidak nol untuk paling sedikit tiga komponen di kedua kanal PRINSIPAL; biaya pihak ketiga per unit tidak nol di `visa dan dokumen perjalanan` (AGEN) dan `perjalanan ibadah`; persen kompensasi, selisih tarif (kanal AGEN), dan kerugian penipuan tidak nol di paling sedikit satu kanal masing-masing; hari kasbon dan hari utang biaya tidak nol di kedua kanal PRINSIPAL.
14. Staf: jumlah orang LANGSUNG, gaji, jam kerja per orang per hari, pemandu harian, dan tarif jam harian tidak nol. Jam staf per unit **berbeda** antarkanal, sehingga porsi jam layanan berbeda dari porsi unit terjual. Porsi biaya bersama = 1.
15. Pool: keenam dasar pool tunai tidak nol. Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK tidak nol; ada aset register bertujuan PABRIK (penyusutan ke pool 3). Jam pemrosesan sistem per unit berbeda antarkanal dan tidak sebanding dengan jam staf per unit; luas ruang diisi untuk paling sedikit dua kanal. Porsi variabel diisi untuk pool SEMI (1, 4, 5) dan kosong untuk pool TETAP.
16. Tarif pool: tarif sistem reservasi diisi di semua bulan; tarif pusat layanan diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan.
17. Faktor serap di bawah 1 di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol.
18. Engine ini tidak punya shift tambahan (K-30a); tidak ada syarat shift.
19. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07).
20. Beban penjualan khusus engine (K-18) diisi di paling sedikit satu kanal. Porsi penjualan internal kosong (K-17). Uang muka pelanggan dan uang muka pemasok lapis umum (K-93) kosong. Pengiriman dan komisi lapis umum (K-40, K-41) boleh diisi atau kosong.
21. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk semua saldo engine di `POS-SALDO.csv` (blok, deposit, kasbon, piutang refund, kas dibatasi, dana titipan, utang pemasok, utang biaya, uang muka pelanggan engine, dana jamaah, pungutan, poin, dompet). Kas dibatasi pembuka per kanal = porsi penampung × (dana titipan − piutang refund + dana jamaah) pembuka, supaya cek struktur bernilai nol.
22. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif); perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
