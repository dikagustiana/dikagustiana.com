# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-71 (pabrik farmasi: obat produksi sendiri, obat lisensi prinsipal, jasa produksi maklon)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan tahap: reject per tahap, rework, pool overhead dengan tarif kegiatan, penghapusan kedaluwarsa, harga bahan USD, rabat dan retur terutang, hak pengembalian, royalti, cadangan usang, kapitalisasi pengembangan), lapis khusus PRD-71 (volume dan harga per kotak per kanal, resep tiga produk, harga bahan aktif impor dengan bea masuk, memo selisih kurs dan porsi menunggu rilis, pos penyajian farmasi).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-71. "Unit" berarti kotak; "tahap" sama dengan stasiun engine; "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah kotak (jasa maklon: kotak yang diproduksi untuk pemberi maklon); bahan memakai satuannya sendiri (kg untuk bahan aktif dan eksipien, set untuk kemasan). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan (rupiah dan USD), tarif jasa maklon, dan royalti adalah angka **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a); ketiga yang terakhir kosong di paket ini.
- Tidak diindeks (nilai nominal bulan itu): harga jual dan tarif jasa per kotak (K-10a), harga bahan rupiah dan USD (K-26), royalti minimum (K-16a), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar dan tarif jasa (SKEN_HARGA); harga bahan, termasuk bagian USD sesudah dikalikan kurs (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (di paket ini bahan aktif impor, K-26) dikonversi dengan kurs bulan itu; kurs diisi tiap bulan. Pembelian dicatat dengan kurs bulan pembelian dan utang usaha bahan tidak direvaluasi; selisih kurs bahan aktif hanya memo lapis khusus (bagian O), tidak dibukukan. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD (diisi lapis khusus, K-26), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Untuk jasa produksi maklon, pendapatan diakui pada bulan kotak hasil jasa diserahkan ke pemberi maklon; satu "unit terjual" jasa maklon adalah satu kotak yang diproduksi dan diserahkan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres.
- Volume jual per produk × kanal (kotak) diisi langsung per bulan. Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan berikut (pendapatan, retur dalam unit K-13b, pengiriman K-40, target stok K-23).
- Pendapatan kotor = volume jual setelah skenario × harga daftar setelah skenario (K-10a).

Di masukan ini obat produksi sendiri dan obat lisensi dijual ke distributor, rumah sakit dan program jaminan, serta apotek dan klinik; jasa produksi maklon hanya ke kanal pemberi maklon. Pasangan lain tanpa volume dan tanpa harga.
Input: L3.PRD71.VOL_JUAL_PC (mengisi L2.E2.VOL_JUAL; jangan mengisi L2.E2.VOL_JUAL).

**K-10a Harga daftar per produk × kanal.** Harga daftar per kotak diisi langsung per produk × kanal, tanpa PPN, dan tidak diindeks. Untuk jasa maklon, harga adalah tarif jasa per kotak (8.000). Isian berperiode menimpa isian semua bulan (`*`) untuk bulan itu saja: di paket ini harga obat produksi sendiri ke apotek dan klinik 36.000 di Januari–Februari dan 37.000 di Maret. Pasangan produk × kanal tanpa harga bernilai nol. Harga setelah skenario = harga daftar × (1 + skenario harga).
Input: L3.PRD71.HARGA_SALURAN (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Rabat (potongan dagang).** Rabat = pendapatan kotor × persen rabat produk × kanal. Mengurangi pendapatan dan dasar PPN pada bulan penjualan (diakui seluruhnya di bulan penjualan, walau sebagian baru dikreditkan ke pembeli kemudian, lihat K-13a). Isian berperiode menimpa `*`: rabat obat produksi sendiri ke distributor 10% di Januari dan 8% di Februari–Maret. Jasa maklon tanpa rabat.
Input: L3.PRD71.RABAT_SALURAN (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Bila diisi: persen dari pendapatan kotor per produk × kanal, mengurangi pendapatan dan dasar PPN. Di paket ini kosong, jadi klaim nol.
Input: L2.E2.KLAIM_PCT (kosong).

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − rabat), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Barang retur **tidak** kembali ke persediaan (umumnya dimusnahkan karena mendekati kedaluwarsa); beban pokok tetap dihitung dari volume yang dikirim (K-35). Bagian barang retur yang diperkirakan masih bernilai dicatat sebagai aset hak pengembalian (K-13b). Tidak ada biaya tarik atau musnah retur (beban penjualan khusus engine kosong). Jasa maklon tanpa retur.
Input: L3.PRD71.RETUR_SALURAN (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-13a Rabat dan retur terutang, dan tagihan bruto.** Sebagian rabat dan retur yang sudah mengurangi pendapatan (K-11, K-13) belum dikreditkan ke pembeli. Per produk, sebagai saldo akhir bulan (dihitung ulang tiap bulan, bukan dijumlah dari bulan ke bulan):
- liabilitas rabat terutang = jumlah rabat produk itu bulan itu (semua kanal) × hari rabat terutang ÷ hari kalender bulan itu (60 hari untuk kedua obat);
- liabilitas retur terutang = jumlah retur produk itu bulan itu (semua kanal) × hari retur terutang ÷ hari kalender (45 hari);
- tagihan bruto atas rabat dan retur terutang = liabilitas rabat terutang + liabilitas retur terutang. Piutang pembeli masih tercatat bruto sampai nota kredit terbit, jadi tagihan bruto sama besar dengan kedua liabilitas.

Tagihan bruto masuk aset operasi lain engine (K-95); kedua liabilitas masuk liabilitas operasi lain engine (K-96). Karena naik turun bersama, pengaruh bersihnya ke kas nol. Blok ini tidak mengubah laba rugi dan tidak mengubah piutang usaha K-90. Jasa maklon tanpa hari terutang (nol).
Input: L3.PRD71.HARI_RABAT (mengisi L2.E2.HARI_LIAB_DISKON), L3.PRD71.HARI_RETUR (mengisi L2.E2.HARI_LIAB_RETUR); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.LIAB_DISKON, L2.E2.LIAB_RETUR, L2.E2.PIUTANG_BRUTO.

**K-13b Aset hak pengembalian barang.** Per produk:
- unit retur = jumlah atas kanal dari volume jual setelah skenario × persen retur kanal itu (kotak);
- aset hak pengembalian (saldo akhir) = unit retur × biaya per kotak barang jadi bulan itu (K-35) × porsi barang retur yang dipulihkan × hari retur terutang (K-13a) ÷ hari kalender;
- beban (pemulihan) hak pengembalian bulan itu = aset hak pengembalian akhir bulan lalu (Januari: saldo pembuka) − aset hak pengembalian akhir bulan itu. Kenaikan aset menghasilkan angka negatif yang **mengurangi** beban pokok (K-37).

Porsi dipulihkan 20% untuk obat produksi sendiri dan 25% untuk obat lisensi; jasa maklon kosong (nol). Aset hak pengembalian masuk aset operasi lain engine (K-95). Barang yang dipulihkan tidak dikembalikan ke unit atau saldo barang jadi.
Input: L3.PRD71.HAK_KEMBALI (mengisi L2.E2.HAK_KEMBALI_PCT; jangan mengisi L2.E2.HAK_KEMBALI_PCT).
Saldo awal: L2.E2.ASET_HAK.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − rabat − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), komisi (K-41), dan royalti (K-16a).

**K-15 Penjualan afal dan reject.** Unit reject total produk bulan itu = input produksi (K-21a) − volume produksi (K-23). Bila porsi afal terjual dan harga bersih afal diisi, penjualan afal = unit reject × porsi × harga, tunai, kena PPN penuh. Di paket ini keduanya kosong: reject tidak dijual, penjualan afal nol, dan biaya reject menempel ke biaya per kotak unit bagus (K-35), bukan ke beban kerugian produksi abnormal.
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2 (keduanya kosong).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal, termasuk jasa maklon + penjualan afal (nol) − penjualan internal (nol). Tidak ada kanal internal: porsi penjualan ke engine lain dalam paket (satu angka per kanal, diisi langsung di engine; lapis khusus tidak lagi punya baris isian untuk ini) kosong, jadi eliminasi nol dan seluruh pendapatan neto menjadi dasar piutang dan PPN.
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-16a Royalti lisensi.** Royalti dihitung per produk setiap bulan:
- beban royalti = nilai **terbesar** dari (royalti minimum per bulan) dan (jumlah pendapatan neto produk itu semua kanal, K-14 × persen royalti). Minimum berlaku per bulan, tanpa kompensasi ke bulan lain;
- di paket ini hanya obat lisensi prinsipal yang berroyalti: 6% dari pendapatan neto, minimum 450 juta per bulan. Produk lain tanpa persen dan tanpa minimum, jadi royaltinya nol;
- beban royalti masuk beban pokok penjualan (K-37) pada bulan penjualan; ia tidak masuk biaya produksi atau persediaan;
- utang royalti (saldo akhir) = beban royalti bulan itu × hari bayar royalti (45) ÷ hari kalender bulan itu. Pembayaran royalti adalah selisihnya (tersirat lewat perubahan saldo di arus kas operasi). Royalti tidak masuk dasar PPN masukan, tidak masuk utang lain-lain, dan tidak masuk akrual.

Utang royalti masuk liabilitas operasi lain engine (K-96).
Input: L3.PRD71.ROYALTI_LISENSI (mengisi L2.E2.ROYALTI_PCT), L3.PRD71.ROYALTI_MINIMUM (mengisi L2.E2.ROYALTI_MIN), L3.PRD71.HARI_BAYAR_ROYALTI_LS (mengisi L2.E2.HARI_BAYAR_ROYALTI); jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E2.SALDO_UTANG_ROYALTI.

**K-17 Blok engine yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- garansi produk (persen pendapatan neto, nilai per unit terjual, porsi saldo provisi dipakai per bulan) ke beban pokok dan provisi garansi: kosong;
- PPnBM (tarif, hari setor) dengan utang dan piutang PPnBM: kosong;
- cukai, pita, pajak rokok, dan jaminan penundaannya; PPN hasil tembakau atas harga eceran: kosong;
- cadangan penurunan nilai barang jadi ke nilai bersih terealisasi per unit: kosong (cadangan usang **dipakai**, K-27a dan K-35a);
- shift tambahan (K-22a): shift cadangan dan biaya per shift kosong;
- rute: penanda "tidak lewat" kosong, jadi semua produk melewati ketiga tahap (K-21);
- basis upah stasiun, tarif borongan stasiun, dan tarif borongan khusus per produk (K-33): kosong;
- basis pakai bahan dan stasiun titik pakai bahan proses (K-25): kosong;
- pekerja harian (jumlah orang, hanya cek jumlah orang): kosong.

Blok yang **dipakai** di paket ini: rabat dan retur terutang dengan tagihan bruto (K-13a), hak pengembalian (K-13b), royalti (K-16a), harga bahan dalam USD (K-26), cadangan usang bahan dan barang jadi (K-27a, K-35a), porsi rework (K-25), penghapusan barang kedaluwarsa (K-23, K-35), dan kapitalisasi biaya pengembangan (K-29b).
Input: L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR, L2.E2.TIDAK_LEWAT, L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK, L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L2.E2.HC_HARIAN.

---

## C. Kapasitas, alur unit, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia tahap = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini × (1 − persen henti tahap). Persen henti diisi langsung per tahap (tanpa rincian setup). Di masukan ini ketiga tahap sama-sama dua lini, dua shift, 7,5 jam; henti 15% (granulasi dan pencampuran), 12% (kompresi dan pengisian), 10% (kemas).
Kapasitas nominal per jam dan operator per lini hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan).
Input: L3.PRD71.LINI_TAHAP (mengisi L2.E2.LINI), L3.PRD71.SHIFT_TAHAP (mengisi L2.E2.SHIFT), L3.PRD71.JAM_SHIFT_TAHAP (mengisi L2.E2.JAM_SHIFT), L3.PRD71.HENTI_TAHAP (mengisi L2.E2.HENTI_PCT); jangan mengisi keempat baris engine itu. Memo: L3.PRD71.KAP_JAM_TAHAP (mengisi L2.E2.KAP_JAM), L3.PRD71.ORANG_TAHAP (mengisi L2.E2.ORANG_PER_LINI); jangan mengisi kedua baris engine itu.

**K-21 Urutan tahap dan rute produk.** Tiga tahap, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): granulasi dan pencampuran, kompresi dan pengisian, kemas. Satu daftar berlaku untuk semua produk. Penanda "tidak lewat" kosong, jadi **ketiga produk melewati ketiga tahap**, termasuk jasa maklon.

**K-21a Alur unit antartahap dan reject.** Persen reject suatu tahap adalah persen dari unit yang **masuk** tahap itu. Untuk produk p:
- Faktor hilir tahap s = hasil kali (1 − reject) dari tahap s sampai tahap terakhir (kemas).
- Unit masuk tahap s = volume produksi (K-23) ÷ faktor hilir s.
- Unit keluar tahap = unit masuk × (1 − reject tahap). Unit keluar tahap kemas = volume produksi.
- **Input produksi** produk = unit masuk tahap pertama (granulasi dan pencampuran) = volume produksi ÷ hasil kali (1 − reject) ketiga tahap.
- Unit boleh pecahan; tidak ada pembulatan.

Reject di masukan ini: obat produksi sendiri dan obat lisensi 1%, 1,5%, 0,5%; jasa maklon 0,5%, 0,75%, 0,25%. Reject tidak dijual dan tidak dicatat terpisah (K-15).
Input: L3.PRD71.REJECT_PS (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin tahap = jumlah atas produk dari unit **masuk** tahap × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi tahap = jam mesin ÷ jam tersedia shift dasar (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara ketiga tahap (di masukan ini selalu tahap kemas: 69,8% Januari, 91,9% Februari, 83,5% Maret). Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap. Di masukan ini jam mesin dan jam orang per kotak sama untuk ketiga produk.
Input: L3.PRD71.JAM_MESIN_UNIT_PS (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD71.JAM_ORANG_UNIT_PS (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Bila shift cadangan suatu tahap diisi: kekurangan jam = max(0; jam mesin − jam tersedia shift dasar); shift dibuka = min(shift cadangan; kekurangan ÷ jam satu shift, dibulatkan ke atas); biaya = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), dibebankan ke produk menurut jam mesin di tahap itu dan dikirim ke lapis umum sebagai upah harian LANGSUNG. Di paket ini shift cadangan kosong di semua tahap: tidak ada shift dibuka dan biaya shift nol, walau utilisasi Februari di atas normal. Shift tambahan tidak pernah mengubah utilisasi dan faktor serap.

**K-23 Rencana barang jadi dan penghapusan kedaluwarsa.** Untuk tiap produk (kotak):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus (kedaluwarsa di gudang) = stok barang jadi **awal** bulan (= stok akhir bulan lalu; Januari: saldo pembuka) × persen kedaluwarsa produk itu. Persen diisi 0,2% (obat produksi sendiri) dan 0,3% (obat lisensi); jasa maklon kosong (nol).
- Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Unit yang dihapus diganti produksi bulan itu.
- Stok akhir = stok awal + produksi − jual − dihapus.

Hari stok barang jadi: 35 (obat produksi sendiri), 45 (obat lisensi), 6 (jasa maklon: kotak hasil jasa yang belum diserahkan).
Input: L3.PRD71.DIO_JADI_PRODUK (mengisi L2.E2.DIO_JADI), L3.PRD71.KEDALUWARSA_PRODUK (mengisi L2.E2.PENGHAPUSAN_PCT); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per kotak.** Koefisien bahan per kotak (dalam satuan beli, sudah termasuk faktor susut formula):

| Produk | Bahan aktif impor (kg) | Eksipien dan bahan pembantu (kg) | Kemasan primer dan sekunder (set) |
|---|---|---|---|
| obat produksi sendiri | 0,0031 | 0,006 | 1 |
| obat lisensi prinsipal | 0,009 | 0,008 | 1 |
| jasa produksi maklon | — | — | 0,25 |

Bahan aktif dan eksipien jasa maklon milik pemberi maklon: tidak dibeli, tidak dicatat, dan tidak ada biayanya. Sel tanpa angka bernilai nol.
Input: L3.PRD71.RESEP_SENDIRI_API, L3.PRD71.RESEP_SENDIRI_EKS, L3.PRD71.RESEP_SENDIRI_KMS, L3.PRD71.RESEP_LISENSI_API, L3.PRD71.RESEP_LISENSI_EKS, L3.PRD71.RESEP_LISENSI_KMS, L3.PRD71.RESEP_MAKLON_KMS (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan.** Basis pakai bahan kosong, sehingga **ketiga bahan** (termasuk kemasan) memakai basis MASUK: pemakaian standar produk × bahan = input produksi (K-21a) × (1 − porsi rework produk) × resep. Porsi rework adalah bagian input yang memakai ulang massa yang dikerjakan ulang, sehingga tidak memakai bahan baru: 0,5% untuk obat produksi sendiri, 0,4% untuk obat lisensi, kosong (nol) untuk jasa maklon.
Pemakaian rencana = pemakaian standar × (1 + selisih pemakaian bahan itu): 0,5% bahan aktif, 1% eksipien, 1,5% kemasan. Pemakaian per bahan = jumlah atas produk.
(Bila diisi, basis BAGUS memakai volume produksi, dan basis PROSES memakai unit keluar tahap bertanda titik pakai; keduanya tidak dipakai di sini.)
Input: L3.PRD71.REWORK_PRODUK (mengisi L2.E2.REWORK_PCT), L3.PRD71.SELISIH_PAKAI_M (mengisi L2.E2.SELISIH_PAKAI); jangan mengisi kedua baris engine itu.

**K-26 Harga bahan dan pembelian.**
- Bahan aktif impor dihargai dalam USD per kg: harga landed USD = harga pabean (80 USD/kg) × (1 + tarif bea masuk 5%) = 84 USD/kg. Harga bahan rupiah = harga landed USD × kurs **bulan itu** (16.200 / 16.350 / 16.300). Bea masuk ikut harga bahan, jadi ikut pembelian, utang usaha bahan, dan dasar PPN masukan.
- Eksipien dan bahan pembantu: 90.000 per kg. Kemasan primer dan sekunder: 2.200 per set di Januari–Februari, 2.300 di Maret. Harga rupiah tidak diindeks.
- Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu (75 hari bahan aktif, 30 hari eksipien dan kemasan).
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.

Input: L3.PRD71.HARGA_PABEAN_API, L3.PRD71.TARIF_BEA_API (hasilnya mengisi L2.E2.HARGA_USD; jangan mengisi L2.E2.HARGA_USD), L1.1.KURS, L3.PRD71.HARGA_EKSIPIEN, L3.PRD71.HARGA_KEMASAN (mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L3.PRD71.DIO_BAHAN_M (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan. Saldo bahan di sini **sebelum** cadangan usang (K-27a).
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-27a Cadangan usang bahan.** Cadangan usang bahan (saldo akhir) = saldo bahan akhir Rp (K-27) × persen usang bahan itu: 1% bahan aktif, 0,5% eksipien, 2% kemasan. Cadangan mengurangi persediaan di neraca (K-94) dan tidak mengubah harga rata-rata bahan. Beban usang bahan bulan itu = cadangan akhir − cadangan akhir bulan lalu (Januari: saldo pembuka); bisa negatif (pemulihan). Beban ini masuk beban pokok (K-37) bersama beban usang barang jadi (K-35a).
Input: L3.PRD71.USANG_BAHAN (mengisi L2.E2.USANG_BAHAN_PCT; jangan mengisi L2.E2.USANG_BAHAN_PCT).
Saldo awal: L2.E2.CAD_USANG_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** tahap × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap. Satu jenis energi (listrik dan gas ruang bersih), harga 1.600 per satuan, pada tingkat harga Desember 2026. Pemakaian per kotak sama untuk ketiga produk (0,08 / 0,06 / 0,03 di tiga tahap).
Input: L3.PRD71.ENERGI_PS (mengisi L2.E2.ENERGI_UNIT), L3.PRD71.HARGA_ENERGI_J (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

---

## E. Upah langsung, overhead pabrik, pengembangan, dan biaya produk

**K-29 Pool overhead pabrik.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama × (1 − porsi dikapitalisasi, K-29b) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama × (1 − porsi dikapitalisasi) | TETAP | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi (unit bagus) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Dasar per bulan: listrik 450 juta, air 70 juta, pemeliharaan mesin 220 juta, pemeliharaan bangunan 60 juta, rumah tangga 90 juta, mutu dan laboratorium 650 juta, asuransi 90 juta. Luas per produk: 2.400 / 1.400 / 1.200. Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 3 memuat penyusutan bangunan pabrik dan ruang bersih, mesin granulasi, cetak, dan kemas, peralatan laboratorium mutu, mesin kemas tambahan mulai bulan siap pakainya (Maret, K-61, K-62), dan penyusutan aset hak guna gudang karantina bahan mulai Februari (K-64).
Input: L3.PRD71.ENERGI_POOL (mengisi L2.E2.POOL_LISTRIK_DASAR), L2.E2.POOL_AIR_DASAR, L3.PRD71.PEML_MESIN_POOL (mengisi L2.E2.POOL_PEML_MESIN_DASAR), L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L3.PRD71.MUTU_POOL (mengisi L2.E2.POOL_MUTU_DASAR), L3.PRD71.ASURANSI_POOL (mengisi L2.E2.POOL_ASURANSI_PABRIK_DASAR), L2.E2.LUAS_PRODUK, L3.PRD71.PORSI_BERSAMA_PABRIK (= 1, mengisi L2.E2.PORSI_BERSAMA); jangan mengisi baris engine yang diisi lapis khusus (L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.PORSI_BERSAMA).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal: listrik 120.000, air dan utilitas 25.000, pemeliharaan mesin 60.000. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-29b Kapitalisasi dan amortisasi biaya pengembangan (PSAK 238).**
- Kapitalisasi bulan itu = (biaya SDM TIDAK_LANGSUNG + biaya SDM STAF_PABRIK, K-58) × porsi biaya bersama × porsi dikapitalisasi (15%). Bagian ini keluar dari pool 1 dan 2 (K-29), jadi tidak masuk biaya produk, persediaan, atau beban kapasitas menganggur. Kapitalisasi tidak lewat register aset tetap, tidak kena PPN masukan, dan tidak menimbulkan utang; ia adalah arus kas investasi keluar (K-103) karena biaya SDM-nya sudah dibayar lewat lapis umum. Di TB, akun SDM tetap mencatat biaya penuh dan bagian yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BIAYA (O.2).
- Amortisasi kapitalisasi baru: setiap kapitalisasi bulan j diamortisasi garis lurus = kapitalisasi bulan j ÷ masa amortisasi (60 bulan) per bulan, **mulai bulan j itu sendiri**, selama 60 bulan. Amortisasi bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masa amortisasinya masih berjalan.
- Amortisasi saldo pembuka: cicilan tetap = saldo pembuka aset pengembangan ÷ sisa masa saldo pembuka (40 bulan; bila kosong, memakai masa amortisasi). Cicilan dihitung sekali di Januari dan sama setiap bulan; bila sisa saldo pembuka yang belum diamortisasi lebih kecil dari cicilan, cicilan bulan itu = sisa itu (berhenti saat habis). Sisa saldo pembuka = sisa bulan lalu − cicilan bulan itu.
- Amortisasi pengembangan bulan itu = amortisasi kapitalisasi baru + cicilan saldo pembuka. Seluruhnya masuk **beban pokok penjualan** (K-37), bukan beban usaha, dan ikut penyusutan total (K-101).
- Saldo aset pengembangan akhir = saldo awal + kapitalisasi − amortisasi. Saldo ini masuk jumlah aset (K-102). Tidak ada uji penurunan nilai yang dibukukan.

Input: L3.PRD71.PORSI_KAPITAL_PENG (mengisi L2.E2.PORSI_KAPITAL), L3.PRD71.MASA_AMORT_PENG (mengisi L2.E2.MASA_AMORT_PENGEMBANGAN), L2.E2.SISA_MASA_PENGEMBANGAN_AWAL; jangan mengisi L2.E2.PORSI_KAPITAL dan L2.E2.MASA_AMORT_PENGEMBANGAN.
Saldo awal: L2.E2.SALDO_PENGEMBANGAN.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik (40%), air dan utilitas (30%), dan pemeliharaan mesin (30%), sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal (80%)). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Di masukan ini hanya Januari di bawah normal (faktor serap ±0,872). Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD71.KAP_NORMAL_PABRIK (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; pool 1 dan 2 sesudah kapitalisasi; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan** (jam orang di tahap berbasis JAM × tarif jam harian + unit keluar di tahap berbasis BORONG × tarif borongan, × indeks upah × (1 + skenario upah)). Di paket ini basis upah semua tahap kosong (bukan JAM dan bukan BORONG), jadi bagian ini **nol**; tidak memuat biaya shift.
2. **Biaya shift tambahan** (K-22a): nol di paket ini.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − (bagian 1 + bagian 2 semua produk). Di paket ini sisa = seluruh biaya SDM LANGSUNG (gaji bulanan termasuk lembur, THR, bonus, dan BPJS). Sisa dibagi menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + 2 + 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L1.9.TARIF_JAM_HARIAN (kosong).

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Tiga komponen selain bahan (upah langsung, energi proses, overhead per produk) bersama-sama disebut **biaya konversi**; jumlahnya untuk semua produk juga menjadi isi akun TB BIAYA_DISERAP (O.2). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu (4 hari kedua obat, 3 hari jasa maklon). WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD71.HARI_WIP_PRODUK (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kotak = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per kotak. Afkir = unit dihapus kedaluwarsa (K-23) × biaya per kotak yang sama, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir. Saldo barang jadi di sini **sebelum** cadangan usang (K-35a). Biaya per kotak yang sama dipakai aset hak pengembalian (K-13b).
Saldo awal: L2.E2.SALDO_JADI.

**K-35a Cadangan usang barang jadi.** Cadangan usang barang jadi (saldo akhir) = saldo barang jadi akhir Rp (K-35) × persen usang produk: 1% obat produksi sendiri, 1,5% obat lisensi, kosong (nol) jasa maklon. Cadangan mengurangi persediaan di neraca (K-94) dan tidak mengubah biaya per kotak. Beban usang bulan itu (satu angka untuk bahan dan barang jadi) = jumlah atas bahan (cadangan akhir − cadangan bulan lalu, K-27a) + jumlah atas produk (cadangan akhir − cadangan bulan lalu); bisa negatif. Masuk beban pokok (K-37).
Input: L3.PRD71.USANG_JADI (mengisi L2.E2.USANG_JADI_PCT; jangan mengisi L2.E2.USANG_JADI_PCT).
Saldo awal: L2.E2.CAD_USANG_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah dari:
- beban pokok semua produk (K-35), termasuk jasa maklon;
- beban kapasitas menganggur (K-31);
- afkir kedaluwarsa semua produk (K-35);
- varians (nol, K-36);
- amortisasi pengembangan (K-29b);
- beban royalti (K-16a);
- beban (pemulihan) hak pengembalian semua produk (K-13b; bisa negatif);
- beban usang bahan dan barang jadi (K-27a, K-35a; bisa negatif);
- pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai ke nilai bersih terealisasi, garansi).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah variabel (K-33 bagian 1) + biaya shift (K-22a) = **nol** di paket ini.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan, termasuk bea masuk bahan aktif, masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi − cadangan usang bahan − cadangan usang barang jadi.
- Aset operasi lain engine (K-95) = tagihan bruto atas rabat dan retur terutang (K-13a) + aset hak pengembalian (K-13b), semua produk.
- Liabilitas operasi lain engine (K-96) = utang royalti (K-16a) + liabilitas rabat terutang + liabilitas retur terutang (K-13a), semua produk.
- Aset tetap yang dikelola engine = saldo aset pengembangan (K-29b); pengeluaran aset engine = kapitalisasi bulan itu; penyusutan dan amortisasi aset engine = amortisasi pengembangan. Dasar PPN masukan tambahan dari engine nol (kapitalisasi internal dikeluarkan).
- Engine tidak punya beban keuangan, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, laba rugi lain, atau pelepasan aset di paket ini: semuanya nol.

---

## F. Beban penjualan

**K-40 Pengiriman.** Volume jual (unit dikirim, semua produk termasuk jasa maklon, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain. Royalti tidak di sini (beban pokok, K-16a).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-71). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM × tarif jam harian + unit keluar tahap berbasis BORONG × tarif borongan tahap itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua tahap (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38). Tahap tanpa basis JAM atau BORONG tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. **Di paket ini basis upah semua tahap kosong dan tidak ada shift tambahan, jadi upah harian dan borongan nol.** Pembebanan ke produk di K-33.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (semuanya kosong, lihat K-17 dan K-33).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG; nol di paket ini) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG; nol di paket ini) + THR + bonus + iuran BPJS (lima program). Bagian TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi sebagai aset pengembangan (K-29b) tetap termasuk biaya SDM kelompoknya; hanya tujuannya yang berpindah. Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1, kecuali porsi yang dikapitalisasi (K-29b);
- STAF_PABRIK ke pool 2, kecuali porsi yang dikapitalisasi (K-29b);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi pada bulan itu; di paket ini pembayaran sama setiap bulan sejak bulan mulai (85 juta mulai Februari), dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang karantina bahan bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Royalti tidak masuk akrual (punya utang sendiri, K-16a). Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk termasuk jasa maklon, setelah rabat, klaim, retur, dan dikurangi porsi internal (kosong)) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15; nol). PPN keluaran = dasar × tarif PPN. Keempat kanal berporsi kena PPN 1. Liabilitas rabat dan retur terutang (K-13a) tidak mengubah dasar ini.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, termasuk bea masuk yang melekat di harga bahan aktif) + dasar pembelian non-bahan + belanja modal aset tetap. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). Kapitalisasi pengembangan (K-29b) dan royalti (K-16a) tidak masuk dasar. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-71 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk (termasuk jasa maklon di kanal pemberi maklon) dikurangi porsi internal (kosong). Piutang termasuk PPN; penjualan afal (nol) tidak menimbulkan piutang. Tagihan bruto atas rabat dan retur terutang (K-13a) **bukan** bagian piutang ini; ia aset operasi lain engine (K-95) dan tidak dicadangkan. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan, termasuk bea masuk yang melekat di harga bahan aktif) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35), semua produk dan bahan, dikurangi cadangan usang bahan (K-27a) dan cadangan usang barang jadi (K-35a). Cadangan penurunan nilai ke nilai bersih terealisasi nol (K-17).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-71; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto (K-90) − cadangan kerugian piutang + persediaan (K-94, sesudah cadangan usang) + aset operasi lain engine (tagihan bruto atas rabat dan retur terutang, K-13a, + aset hak pengembalian, K-13b) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang royalti, K-16a, + liabilitas rabat terutang + liabilitas retur terutang, K-13a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi pengembangan (K-29b, saldo pembuka dan kapitalisasi baru), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo aset pengembangan (K-29b) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101, termasuk amortisasi pengembangan)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan sesudah cadangan usang, piutang neto, tagihan bruto rabat dan retur, aset hak pengembalian, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk utang royalti, liabilitas rabat dan retur terutang, dan perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN) − kapitalisasi pengembangan bulan itu (K-29b).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per tahap, tahap penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, unit retur (bagian dari K-13b), cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator). Bagian variabel beban pokok yang dipakai analisis kontribusi memuat royalti sebesar **persen** royalti × pendapatan neto, tanpa tambahan karena minimum.

Memo lapis khusus (dihitung dari angka engine; tidak mengubah laporan):

| Memo | Isi |
|---|---|
| Margin, harga neto, dan biaya per kotak obat produksi sendiri | Harga bersih per kotak (pendapatan neto ÷ volume jual), biaya per kotak barang jadi (K-35), dan selisihnya |
| Bahan aktif per kotak; eksipien dan kemasan per kotak | Biaya bahan obat produksi sendiri (K-27) ÷ volume produksi; nol bila volume produksi nol |
| Yield | Volume produksi ÷ input produksi obat produksi sendiri (K-21a) |
| Biaya konversi per kotak | (Overhead + upah langsung + energi) obat produksi sendiri ÷ volume produksi |
| Tarif maklon | Harga bersih per kotak jasa produksi maklon |
| Beban pemasaran dan detailing | Promosi (K-42) + biaya SDM kelompok JUAL; sudah termasuk di beban penjualan |
| Selisih kurs bahan aktif | Harga USD bahan aktif **termasuk bea masuk** × pembelian satuan bahan aktif bulan itu × (kurs bulan itu − kurs catat 16.100). Memo saja; laba rugi kurs lapis umum tetap nol |
| Porsi menunggu rilis | min(1; hari rilis QA ÷ hari stok barang jadi) per produk; nol bila hari rilis kosong atau hari stok nol |
| Pos penyajian FSLI_1–FSLI_20 | Pendapatan tanpa jasa maklon; beban pokok obat produksi sendiri + obat lisensi (tanpa jasa maklon, usang, dan hak pengembalian); saldo bahan; WIP; barang jadi dipecah menunggu rilis dan sisanya menurut porsi di atas; cadangan usang; piutang usaha; liabilitas rabat; liabilitas retur; utang royalti; aset pengembangan; amortisasi pengembangan; afkir + kapasitas menganggur + varians; selisih kurs memo; beban royalti; aset hak pengembalian; pendapatan jasa maklon; beban pemasaran; penurunan nilai pengembangan = max(0; saldo aset pengembangan − nilai terpulihkan aktual), dengan nilai terpulihkan kosong di bulan BP |

Pembanding aktual (unit diterima gudang, unit reject, stok bahan fisik, pendapatan menurut GL, liabilitas retur menurut nota, selisih kurs menurut GL, nilai terpulihkan pengembangan, persediaan menunggu rilis menurut catatan karantina, dan pemakaian garansi menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input memo: L3.PRD71.KURS_CATAT, L3.PRD71.HARI_RILIS_QA.
Input (kosong pada bulan BP): L3.PRD71.UNIT_GUDANG_AKT, L3.PRD71.UNIT_REJECT_AKT, L3.PRD71.STOK_BAHAN_FISIK, L3.PRD71.PDPT_GL, L3.PRD71.LIAB_RETUR_NOTA, L3.PRD71.KURS_GL, L3.PRD71.TERPULIH_AKT, L3.PRD71.TUNGGU_RILIS_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan bertanda negatif. Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian biaya SDM yang dikapitalisasi (K-29b) tetap tercatat penuh di akun SDM; pengurangnya ada di akun KAPITALISASI_BIAYA, dan asetnya di akun neraca aset pengembangan. Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP dan AFKIR) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (dua yang terakhir sesudah dikurangi bagian yang dikapitalisasi), penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + afkir + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah sebelum cadangan usang).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), **termasuk jasa maklon**, sebelum rabat dan retur; kredit |
| POTONGAN, RETUR | Rabat (K-11) dan retur (K-13) semua produk × kanal; masing-masing debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per kotak), semua produk termasuk jasa maklon; tanpa kapasitas menganggur, afkir, royalti, amortisasi, usang, dan hak pengembalian |
| IDLE | Beban kapasitas menganggur (K-31); hanya Januari tidak nol |
| AFKIR | Afkir barang kedaluwarsa semua produk (K-35) |
| K3_ROYALTI | Beban royalti (K-16a) |
| K18_BEBAN_AMORT_PENGEMBANGAN | Amortisasi pengembangan (K-29b), saldo pembuka dan kapitalisasi baru |
| K20_BEBAN_HAK_KEMBALI | Beban (pemulihan) hak pengembalian semua produk (K-13b); kumulatifnya bisa negatif |
| BEBAN_NRV | Beban usang bahan dan barang jadi (K-27a, K-35a); bisa negatif di suatu bulan |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_CUKAI, K18_BEBAN_JAMINAN_CUKAI, K18_BEBAN_GARANSI | Nol (K-36, K-17) |
| BIAYA_DISERAP | Biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. Overhead di sini sudah tanpa bagian yang dikapitalisasi, karena pool 1 dan 2 dihitung sesudah kapitalisasi (K-29) |
| KAPITALISASI_BIAYA | Kapitalisasi pengembangan bulan itu (K-29b): (biaya SDM TIDAK_LANGSUNG + biaya SDM STAF_PABRIK) × porsi biaya bersama × porsi dikapitalisasi. Amortisasinya **tidak** di sini (K18_BEBAN_AMORT_PENGEMBANGAN). Pengurang beban: kredit, ditulis negatif |
| ENERGI | Energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan yang dikirim engine (K-38, K-52): nol |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, ATK, dan perizinan yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| LABA_JUAL_ASET | Laba (rugi) pelepasan aset tetap (K-63); nol di masukan ini |
| PAJAK_KINI | Beban pajak kini (K-83) |
| PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini (selisih kurs memo lapis khusus tidak dibukukan) |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif, kecuali saldo (akhir bulan).

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk tahap per produk × tahap = volume produksi ÷ faktor hilir tahap itu (K-21a) | — |
| L2.E2.INPUT_UNIT | Input produksi = unit masuk tahap granulasi dan pencampuran (K-21a) | Unit dihapus kedaluwarsa |
| L2.E2.VOL_PROD | Unit bagus diproduksi, termasuk pengganti unit dihapus (K-23) | Reject |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen kedaluwarsa (K-23) | Reject proses, unit retur |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, ketiga tahap (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, ketiga tahap (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tahap, terhadap jam shift dasar (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ kapasitas normal) (K-31) | — |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga setelah skenario, per produk × kanal (K-10) | Afal |
| L2.E2.DISKON | Rabat = kotor × persen rabat, per produk × kanal (K-11) | Retur |
| L2.E2.RETUR | (Kotor − rabat) × persen retur, per produk × kanal (K-13) | Biaya tarik dan musnah |
| L2.E2.PDPT_NETO | Kotor − rabat − klaim − retur, per produk × kanal (K-14) | Afal; PPN |
| L2.E2.LIAB_DISKON | Saldo rabat terutang: rabat bulan itu × hari rabat ÷ hari kalender (K-13a) | Rabat bulan lalu |
| L2.E2.LIAB_RETUR | Saldo retur terutang: retur bulan itu × hari retur ÷ hari kalender (K-13a) | Aset hak pengembalian |
| L2.E2.ASET_HAK | Saldo aset hak pengembalian: unit retur × biaya per kotak × porsi dipulihkan × hari retur ÷ hari kalender (K-13b) | Barang retur yang dimusnahkan |
| L2.E2.BEBAN_HAK_KEMBALI | Aset hak pengembalian bulan lalu − bulan itu; negatif bila aset naik (K-13b) | — |
| L2.E2.BEBAN_ROYALTI | max(minimum; neto produk × persen royalti) (K-16a) | PPN; produk tanpa lisensi (nol) |
| L2.E2.SALDO_UTANG_ROYALTI | Beban royalti bulan itu × hari bayar ÷ hari kalender (K-16a) | — |
| L2.E2.HARGA_BAHAN | Harga per satuan: harga rupiah + harga USD (termasuk bea masuk) × kurs, setelah skenario (K-26) | PPN |
| L2.E2.PAKAI_M | Pemakaian rencana per bahan, jumlah atas produk, sesudah rework dan selisih pemakaian (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulan itu (K-27) | Cadangan usang |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) sebelum cadangan usang (K-27) | Cadangan usang |
| L2.E2.CAD_USANG_BAHAN | Saldo bahan akhir × persen usang bahan (K-27a) | — |
| L2.E2.CAD_USANG_JADI | Saldo barang jadi akhir × persen usang produk (K-35a) | — |
| L2.E2.BEBAN_USANG | Perubahan cadangan usang bahan + barang jadi (K-35a) | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; pool 1–2 sesudah kapitalisasi, pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan; bagian dikapitalisasi |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 (di paket ini seluruhnya bagian 3) | Pool SDM tidak langsung dan staf pabrik |
| L2.E2.KAPITAL_PENGEMBANGAN | (Biaya SDM tidak langsung + staf pabrik) × porsi bersama × porsi dikapitalisasi (K-29b) | PPN |
| L2.E2.AMORT_PENGEMBANGAN | Amortisasi kapitalisasi baru + cicilan saldo pembuka (K-29b) | — |
| L2.E2.SALDO_PENGEMBANGAN | Saldo aset pengembangan akhir (K-29b) | Penurunan nilai |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per kotak barang jadi bulan itu (K-35) | Royalti, usang |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per kotak (K-35) | Afkir, kapasitas menganggur, royalti, amortisasi, usang, hak pengembalian |
| L2.E2.AFKIR | Unit dihapus kedaluwarsa × biaya per kotak (K-35) | — |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) sebelum cadangan usang (K-35) | Cadangan usang |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD71.PRODUK, L3.PRD71.KANAL, L3.PRD71.STASIUN, L3.PRD71.BAHAN, L3.PRD71.ENERGI):
- produk `p` (satuan kotak): `obat produksi sendiri`, `obat lisensi prinsipal`, `jasa produksi maklon`. Ketiga nama dirujuk langsung oleh rumus lapis khusus (resep, royalti, memo) dan wajib persis;
- kanal `c`: `distributor`, `rumah sakit dan program jaminan`, `apotek dan klinik`, `pemberi maklon`. Semua kena PPN keluaran penuh. Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- tahap `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `granulasi dan pencampuran`, `kompresi dan pengisian`, `kemas`. Tidak ada atribut tahap;
- bahan `m`: `bahan aktif impor` (kg, harga USD), `eksipien dan bahan pembantu` (kg), `kemasan primer dan sekunder` (set). Ketiga nama dirujuk langsung oleh rumus lapis khusus dan wajib persis;
- energi `j`: `listrik dan gas ruang bersih`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini; sifat dan basis mengikuti urutan, bukan nama.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `bangunan pabrik dan ruang bersih`, `mesin granulasi, cetak, dan kemas`, `peralatan laboratorium mutu` (ketiganya PABRIK, aset lama), `mesin kemas tambahan` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Maret), `kendaraan operasional` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan;
- sewa `l`: `gudang karantina bahan`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); tujuan aset dan sewa serta jenis fasilitas seperti di atas; bulan (`YYYY-MM`) di tanggal perolehan, bulan siap pakai, dan mulai sewa. Tidak ada isian teks engine (rute, basis pakai, basis upah, titik pakai kosong). Isian berperiode menimpa isian `*` untuk bulan itu (K-10a, K-11, K-26).

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini **tidak ada** pembagi yang bernilai nol. Perlakuan bila nol:
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per kotak nol (aset hak pengembalian juga nol);
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin tahap (K-33 bagian 2): biaya shift tahap itu tidak dialokasi;
- sisa masa saldo pembuka pengembangan (K-29b): cicilan saldo pembuka nol; sisa masa kosong memakai masa amortisasi;
- volume jual produk (harga bersih per kotak, memo) dan volume produksi obat produksi sendiri (memo per kotak lapis khusus): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) (K-21a; reject 100%), masa amortisasi pengembangan bila kapitalisasi tidak nol (K-29b), dan volume produksi di bagian variabel beban pokok (memo). Semuanya tidak nol di masukan ini.
