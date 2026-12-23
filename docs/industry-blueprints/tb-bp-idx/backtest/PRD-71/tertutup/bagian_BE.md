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
