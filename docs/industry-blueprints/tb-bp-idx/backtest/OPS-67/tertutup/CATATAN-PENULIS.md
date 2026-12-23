# CATATAN PENULIS KEBIJAKAN: OPS-67 (engine E12)

Status: usulan. Penulis membaca rumus registry (dan, untuk butir 1.2 dan 1.13, potongan `mesin/hitung.py` dan `mesin/uji_neraca_dim/` tanpa menjalankan mesin); penyusun kunci tidak.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **Isi paket berbeda dari ringkasan tugas.** Tugas menyebut OPS-67 sebagai "langganan dan kontrak berulang per kanal" (pelanggan, kontrak, churn, tagihan, pendapatan diterima di muka, biaya perolehan). Registry E12 dan L3 OPS-67 di paket ini adalah **agen dan biro perjalanan** (peran agen atau prinsipal, dana titipan, blok kuota, biaya tur, dana jamaah). Tidak ada baris churn, kohort pelanggan, pendapatan diterima di muka, atau kapitalisasi biaya perolehan. Kebijakan ditulis menurut registry. Mandor perlu memastikan kode paket benar.
2. **Harga rata-rata blok galat di kanal tanpa blok** (`L2.E12.HARGA_RATA`, pembagi stok awal + beli). Rumus berlaku di semua kanal, dan nol × galat tetap galat di mesin, sehingga kanal AGEN tanpa stok membuat beban pokok galat. Ini sudah tercatat di `mesin/uji_neraca_dim/GALAT80.csv` (OPS-67, 68, 70, 73). Bagian P memaksa stok blok pembuka di setiap kanal AGEN: tidak wajar secara bisnis (stok yang tidak pernah terpakai). Celah registry: pembagi tanpa penjaga.
3. **Piutang kanal AGEN** dihitung dari tagihan kredit = NTB penuh − refund + biaya layanan, lalu dikalikan (1 + porsi kena PPN × tarif). PPN keluaran kanal AGEN hanya atas komisi neto + biaya layanan, jadi tambahan PPN pada bagian pemasok di piutang tidak punya lawan PPN keluaran. Kemungkinan salah rumus; ditulis apa adanya (K-90). **Sudah diperbaiki di revisi registry 10** (bagian 6).
4. **Dasar PPN keluaran tidak sama dengan pendapatan.** Kanal PRINSIPAL: NTB − refund (tidak dikurangi promo atau poin yang menjadi pengurang pendapatan). Kanal AGEN: komisi neto + biaya layanan (juga tidak dikurangi pengurang). Pendapatan poin kedaluwarsa tidak kena PPN. Ditulis apa adanya (K-80).
5. **Penerimaan tunai tidak dikurangi refund**, sehingga biaya kartu dihitung juga atas nilai yang kemudian direfund (K-20, K-29a). Mungkin disengaja (biaya gerbang tidak kembali).
6. **Basis biaya langsung tidak seragam.** Biaya tur: unit blok dipakai (hanya PRINSIPAL, sesudah pembatalan). Biaya pihak ketiga: unit terjual kedua peran sebelum pembatalan, tanpa skenario bahan. Selisih tarif hanya NTB agen; kompensasi dan penipuan dari NTB semua kanal.
7. **Upah pemandu harian tidak mengikuti volume**: jumlah orang × jam × hari kerja × tarif. Ia masuk biaya SDM LANGSUNG lalu dibagi menurut jam layanan, bukan ke kanal tur. Pemandu harian juga menambah jam tersedia (utilisasi).
8. **Batas nol pada setoran** (dana titipan, utang pemasok, pungutan) dan batas dana jamaah atau deposit: syarat skenario hanya menguji cabang yang wajar; cabang setoran nol tidak diuji.
9. **Pengurang pendapatan dibatasi pendapatan kanal** (K-15a). Kelebihan imbalan menjadi beban promo, yang tanpa PPN, tanpa utang, dan tanpa akrual; padahal sebagian promo kepada pengguna dibayar tunai ke pihak ketiga. Di kanal MERCHANT, poin diterbitkan seluruhnya menjadi beban promo dengan lawan liabilitas poin.
10. **Uang muka pelanggan lapis umum dan uang muka pemasok lapis umum tetap hidup** di `L1.15.MK_LIAB` dan `MK_ASET`, berdampingan dengan uang muka pelanggan dan deposit engine. Kebijakan menyuruh mengosongkannya (K-93) supaya tidak ganda.
11. **Saldo dompet** adalah liabilitas tanpa kas dibatasi pasangannya (catatan registry sendiri: "belum dimasukkan ke kas dibatasi").
12. **Peran dan pelanggan menurut kontrak sebagai atribut saringan.** Saringan `PERAN=AGEN` membaca sel `L2.E12.PERAN`, yang diisi `L3.OPS67.PERAN_KANAL` lewat `masuk_ke`. Dari kode mesin, nilai pengisi dibaca dari `isian.csv` lebih dahulu; bagian P menyuruh menulis di `isian.csv` (id lapis khusus, indeks `c=`, periode `*`). Belum diuji jalan.
13. **Pembagi tanpa penjaga lain** (bagian P): jam tersedia, jumlah jam layanan, jumlah basis tiap pool (alokasi tetap dibagi walau pool nol), kapasitas normal. Memo yang galat bila data tipis: rasio pendapatan per peran (kalau satu peran tanpa NTB), biaya tur per peserta, titik impas, margin per unit.
14. **Daftar pool di catatan DIMENSI engine hanya tujuh nama**, sedangkan susunan pool berisi sembilan. Catatan DIMENSI lapis khusus berisi sembilan. Bagian P menyuruh menulis sembilan nama di `anggota.csv`.
15. **Skenario energi tidak dipakai engine**, dan tidak ada pool berbasis energi (K-08).
16. **Komisi lapis umum** (dibayar, beban) dan komisi engine (diterima, pendapatan) memakai kata yang sama; K-41 membedakannya.

## 2. Kalimat lapis umum yang diubah

33 nomor bertanda †: K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-68, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.
- K-09: baris Input kerangka menyebut `L2.E12.HARGA_USD` yang tidak ada di registry; dihapus. K-52: kerangka menyebut `L2.E12.BASIS_UPAH` dan `L2.E12.TARIF_BORONG` yang tidak ada; diganti.
- K-82, K-84, K-85, K-95, K-96, K-102: saldo PPN dan PPh bertanda di liabilitas, pajak tangguhan bertanda di aset (sama dengan OPS-41; L1 paket ini identik dengan L1 OPS-41).
- K-95, K-96, K-102, K-103: aset dan liabilitas operasi lain engine dirinci; kas dibatasi rekening penampung di jumlah aset dan arus kas operasi.
- K-45: rujukan amortisasi biaya dibayar di muka K-63 dikoreksi ke K-65. K-55 hanya dihapus penandanya.
- Tidak diubah: K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-55, K-57, K-60, K-61, K-63, K-64, K-67, K-70 sampai K-72, K-83, K-86, K-87, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: tidak ada di E12** (K-30a; syarat 18 kosong).
- **Tarif pool mengikuti kegiatan: ada**, pada sistem reservasi (per unit terjual) dan pusat layanan pelanggan (per jam layanan) (K-32a; syarat 16; dua mutasi).
- Hidup: peran per kanal, komisi, insentif, biaya layanan, paket, refund dan komisi batal, poin, promo dan insentif mitra dengan batas, tagihan kredit, dana titipan, piutang refund, utang pemasok, kas dibatasi, dana jamaah, uang muka, dompet, pungutan, blok kuota dan hangus, deposit, biaya tur, pihak ketiga, biaya pembayaran, kompensasi, selisih tarif, penipuan, kasbon, utang biaya, upah pemandu, sembilan pool.
- Netral: porsi penjualan internal. Hanya cek: kuota blok. Ekspor engine yang nol: pendapatan sampingan, pembelian bahan, laba rugi lain, beban keuangan, aset tetap engine dan arusnya, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi.

## 4. Mutasi

27 mutasi di `tertutup/MUTASI.csv` (format OPS-41); empat terakhir ditambah di revisi 10 (bagian 6). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py`. Uji tangkap belum dijalankan (butuh kunci).

**Hanya tertangkap kunci rinci** (jumlah beban pokok tidak berubah karena alokasi + menganggur selalu sama dengan nilai pool):
- "upah layanan dibagi menurut unit terjual bukan jam layanan" (UPAH_KANAL, BIAYA_LANGSUNG);
- "pool berbasis jam layanan dialokasi menurut jam sistem" (OVH_KANAL, BIAYA_LANGSUNG).

**Bergantung pada syarat skenario** (lolos bila syaratnya dilanggar):
- komisi batal penuh (syarat 3: porsi dibalik di antara 0 dan 1);
- batas pengurang pendapatan dan promo di kanal merchant (syarat 6, dua kalimat tentang batas mengikat dan tidak mengikat);
- dasar PPN prinsipal (syarat 5 dan 6: poin dan pengurang di kanal PRINSIPAL);
- dana titipan, refund dibayar, kewajiban baru ke pemasok (syarat 3, 7, 8);
- dana jamaah dari setoran bulan itu (syarat 9);
- uang muka dan target stok "bulan berikut" (syarat 2 dan 11: NTB dan pemakaian berubah antarbulan);
- harga rata-rata lawan harga beli (syarat 11); deposit di utang biaya (syarat 12);
- pihak ketiga dari unit blok (syarat 13: pihak ketiga di kanal AGEN); penerimaan termasuk kredit (syarat 7: biaya kartu di kanal kredit);
- tarif pusat layanan (syarat 16); beban promo ber-PPN (syarat 6: beban promo tidak nol);
- dua mutasi rinci (syarat 14 dan 15: jam per unit dan jam sistem tidak sebanding).

## 5. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT (222 id); id saldo awal ada di POS-SALDO (14); semua 120 input engine dan lapis khusus disebut; tidak ada rujukan K tanpa definisi; POS-RINCI (39 baris) cocok registry; `lama` mutasi ada di rumus dan hasil mutasi terbaca parser; tidak ada penanda atau nama fungsi rumus di dokumen. Satu-satunya temuan: "L1.17" (nama bagian skenario) dibaca sebagai id; sama dengan OPS-41.
- Mesin hitung tidak dijalankan. Registry, paket, mesin, dan `alat/` tidak diubah. `MUTASI.csv` hanya di `tertutup/`; uji mutasi membaca `OPS-67/MUTASI.csv`, jadi mandor perlu menyalinnya saat uji.

## 6. Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b03 (E12). Semua sel yang berubah antara `/tmp/dasar10/OPS-67` dan `/tmp/s7/f/OPS-67` turun dari piutang kanal `korporat berkredit`. Masukan tidak berubah. Rumus baru: `L2.E12.PPN_PIUTANG` = `IF_DASAR_PPN` x `PORSI_KREDIT` x porsi kena PPN x tarif; `L2.E12.IF_DASAR_PIUTANG` = (`TAGIH_KREDIT` x (1 - porsi internal) + `PPN_PIUTANG`) / (1 + porsi kena PPN x tarif). Lapis umum mengalikan faktor PPN itu lagi, jadi kebijakan menjelaskan piutang langsung sebagai tagihan + PPN; hasilnya sama.

**K-nn yang berubah:** K-20 (PPN di dalam tagihan kredit) dan K-90 (isi piutang, saldo pembuka). K-16, K-80, bagian O, bagian P, dan POS-RINCI diperiksa dan tetap benar.

**Pemeriksaan (`tertutup/periksa_rev10.py`):** paket ini tidak punya hitung tangan penuh, jadi skrip menghitung dari kebijakan dan masukan hanya sel yang berubah: 126 dari 126 cocok (POS-LAPORAN 54, akun TB 21, sisanya baris antara dan memo). Rantai piutang dihitung penuh dari masukan. Pos hilir memakai komponen yang tidak berubah dari keluaran lama, yang dulu cocok penuh dengan kunci tangan; skrip berhenti bila komponen itu ternyata berubah. Sel lain sama dengan keluaran lama: POS-LAPORAN 69, akun TB 324, POS-RINCI 627. Neraca hitung tangan seimbang.

**Mutasi:** 23 mutasi lama tetap terpasang tepat sekali; tidak ada yang diganti. Empat ditambah: PPN piutang tanpa porsi kredit, PPN piutang dari nilai tagihan penuh (perilaku lama), piutang tanpa PPN di dalam tagihan kredit, dan dasar piutang yang tidak disetarakan ke sebelum PPN. Tiruan di hitung tangan: keempatnya mengubah piutang di tiga bulan (paling kecil Rp4,1 juta). Uji lewat mesin belum dijalankan; mandor perlu menyalin daftar baru ke `OPS-67/MUTASI.csv`.

**Keraguan baru:**
1. **Saldo pembuka belum disetarakan.** Piutang pembuka 1.750 jt masih menurut cara lama. Bila susunannya sama dengan Januari, kelebihannya kira-kira 164 jt (perkiraan: 1.750 x 167,5 / 1.786,6). Sebesar itu kas operasi Januari terbantu sekali, dan beban kerugian piutang Januari menjadi pemulihan. Perbaikan bersih: turunkan saldo pembuka piutang dan cadangannya, lawan saldo laba. Itu mengubah masukan dan kunci.
2. **PPN piutang memakai dasar PPN sesudah komisi batal**, jadi keraguan atas dasar PPN (butir 1.4) kini ikut memengaruhi piutang, tidak hanya PPN keluaran.

## 7. Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b04 (E12). Baris memo baru `L2.E12.GTV_P_TUNAI` = `GTV_P` x (1 - `PORSI_KREDIT`); `L2.E12.UM_PELANGGAN` kini membaca baris itu. Jenis paket `kalimat`: tidak ada angka yang berubah. Masukan tidak berubah.

**Yang berubah di dokumen:** K-26, K-96 (keterangan komponen), bagian O (definisi pos rinci `UM_PELANGGAN`, pos memo baru, kontrol TB). K-13, K-20, K-90, K-93, dan bagian P diperiksa dan tetap benar. POS-RINCI tetap 39 pos.

**Pemeriksaan (`tertutup/periksa_rev11.py`):** 6.666 dari 6.666 sel lama sama; sel baru hanya `GTV_P_TUNAI`. Uang muka menurut kalimat K-26: 39 dari 39 cocok (dasar, saldo per kanal, dan akun `K16_UM_PELANGGAN`). Jumlah akun neraca nol; sisa akun laba rugi sama dengan `IDLE` di tiga bulan.

**Mutasi:** baris 13 diganti: potongan lamanya kini `BERIKUT(L2.E12.GTV_P_TUNAI[c])`, maksudnya sama (uang muka dari bulan itu, bukan bulan berikut). Hitung tangan menunjukkan uang muka berubah. 27 dari 27 terpasang tepat sekali. Mutasi "tanpa porsi kredit" tidak ditambahkan karena hasilnya sama dengan rumus sekarang. Uji lewat mesin belum dijalankan; mandor perlu menyalin daftar ke `OPS-67/MUTASI.csv`.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini, jadi tidak ada yang perlu dibekukan.

**Keraguan baru:** dasar uang muka memakai porsi kredit bulan berikut. Bila porsi kredit kanal PRINSIPAL kelak diisi, saldo pembuka uang muka perlu disetarakan; kalau tidak, kas Januari memuat penyesuaian sekali.
