## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas:
- **Engine stasiun (E5)**, penjualan kapasitas siaran: dua tipe unit jual, `detik slot iklan` dan `paket lisensi dan hak siar`, dijual ke kanal `agensi iklan dan sponsor` dan `mitra lisensi dan distributor hak`. Engine ini juga memegang hak frekuensi, royalti dan bagi hasil, serta pustaka konten. Nomor kebijakannya K-10 sampai K-38.
- **Engine platform (E10)**, pelanggan berulang: dua paket, `paket TV berbayar` di kanal `langganan TV berbayar` dan `paket layanan streaming` di kanal `langganan layanan streaming`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai keempat kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal yang diisi untuk engine itu; kanal yang dipakai engine lain bernilai nol di engine ini karena isiannya kosong.

### B.1 Engine stasiun (E5)

Satuan jual E5 adalah **unit-waktu** per tipe unit:
- `detik slot iklan`: satu detik tayang iklan; kapasitas dihitung per hari jual;
- `paket lisensi dan hak siar`: satu paket per bulan (paket-bulan).

Semua hitungan pendapatan per tipe × kanal `(t, c)`. Di masukan ini detik iklan hanya dijual ke kanal agensi, dan paket lisensi hanya ke kanal mitra lisensi. Pasangan lain tidak punya permintaan dan bernilai nol.

**K-10 Pendapatan kotor kapasitas.** Per tipe × kanal:
- Tarif setelah skenario = tarif per unit-waktu × (1 + skenario harga). Tarif diisi langsung dan tidak diindeks:
  - detik iklan: tarif neto per detik (sudah sesudah tarif dasar, tetapi **sebelum** potongan agensi K-11);
  - paket lisensi: harga kontrak per paket-bulan.
- Pendapatan kotor = unit-waktu **ditagih** (K-22) × tarif setelah skenario.

Pendapatan diakui pada bulan kapasitas dipakai atau ditagih minimum, bukan saat kas diterima.
Input: L3.OPS69.TARIF_DETIK (mengisi L2.E5.TARIF untuk detik iklan × agensi), L3.OPS69.TARIF_PAKET (mengisi L2.E5.TARIF untuk paket lisensi × mitra lisensi). Jangan mengisi L2.E5.TARIF.

**K-11 Potongan (komisi agensi dan diskon volume).** Potongan = pendapatan kotor × persen potongan, per tipe × kanal, dipotong di faktur. Potongan mengurangi pendapatan dan dasar PPN. Di masukan ini potongan hanya diisi untuk detik iklan × agensi.
Input: L3.OPS69.DISKON_PCT_E5 (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan (spot tidak tayang sesuai order).** Klaim = (pendapatan kotor − potongan) × persen klaim, per tipe × kanal. Jadi dasarnya pendapatan **setelah** potongan. Klaim mengurangi pendapatan dan dasar PPN pada bulan itu.
Input: L3.OPS69.KLAIM_PCT_E5 (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Retur dan beban penjualan khusus E5.** Tidak ada retur. Beban penjualan khusus diisi sebagai rupiah per kanal per bulan dan tidak diindeks. Pos ini disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto per tipe × kanal.** Pendapatan neto = pendapatan kotor − potongan − klaim.

**K-15 Layanan tambahan (tidak hidup).** Satu-satunya anggota layanan adalah `layanan tambahan tidak dipakai`. Intensitas, tarif layanan, dan tarif borongan layanan kosong, jadi volume dan pendapatan layanan nol.
Input: L2.E5.INTENSITAS, L2.E5.TARIF_LAYANAN (kosong).

**K-16 Pendapatan neto E5 per kanal.** Pendapatan neto kanal = jumlah pendapatan neto semua tipe di kanal itu (K-14) + pendapatan layanan (nol, K-15) − amortisasi insentif kontrak (nol, K-17). Angka ini, **sebelum** eliminasi internal, dipakai sebagai:
- pendapatan E5 per kanal di lapis umum;
- dasar komisi lapis umum (K-41);
- dasar royalti dan bagi hasil (K-25b);
- dasar penjualan internal (K-242).

Dasar piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini lalu disesuaikan dengan pembayaran di muka (K-18) dan porsi penjualan internal (K-242). E5 tidak punya penjualan produk sampingan.

**K-17 Blok E5 yang tidak hidup di masukan ini.** Semuanya netral (input kosong, tidak menghasilkan angka):
- pungutan atas nama pihak ketiga;
- pendapatan sewa garis lurus di atas tagihan;
- insentif kontrak yang ditangguhkan;
- properti investasi yang dikelola engine;
- bahan habis pakai (K-24 sampai K-27), upah harian dan borongan (K-33), dan energi per satuan layanan;
- bagian blok konsesi yang tidak dipakai (K-25c).

Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI.

**K-18 Pembayaran diterima di muka (iklan dibayar di depan).** Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per kanal pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Hasilnya disebut **pembayaran di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan** oleh aturan ini; ia tetap tercatat sebesar saldo pembukanya sepanjang horizon.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan kanal (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya adalah liabilitas operasi lain engine (K-96).

Masa wajib diisi (lebih dari nol) pada bulan ada penerimaan. Yang diperhitungkan tidak dibatasi pendapatan neto kanal (hanya diperiksa, memo).
Input: L3.OPS69.TERIMA_MUKA_E5 (mengisi L2.E5.TERIMA_MUKA), L3.OPS69.MASA_MUKA_E5 (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Uang jaminan pelanggan.** Saldo uang jaminan per kanal = saldo bulan lalu + diterima − dikembalikan − dipotong. Semua mutasi tunai pada bulan itu. Jumlah yang dipotong (hangus) diakui sebagai pendapatan (beban) lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS69.DEPOSIT_TERIMA_E5 (mengisi L2.E5.DEPOSIT_TERIMA), L3.OPS69.DEPOSIT_KEMBALI_E5 (mengisi L2.E5.DEPOSIT_KEMBALI), L3.OPS69.DEPOSIT_POTONG_E5 (mengisi L2.E5.DEPOSIT_POTONG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (pendapatan belum ditagih).** Saldo per kanal = jumlah pendapatan neto semua tipe kanal itu bulan itu (K-14; tanpa layanan dan tanpa amortisasi insentif) × hari layanan selesai belum bernota ÷ hari kalender bulan itu. Saldo dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Saldonya adalah aset operasi lain engine (K-95).
Input: L3.OPS69.HARI_BELUM_TAGIH_E5 (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

### B.2 Engine platform (E10)

Objek biaya E10 adalah **paket** (plan) `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada dua paket:
- `paket TV berbayar` di kanal `langganan TV berbayar`;
- `paket layanan streaming` di kanal `langganan layanan streaming`.

Pasangan paket dan kanal lain tidak diisi dan bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (film pay-per-view) yang memakai satuan pemakaian. Pelanggan boleh pecahan. Tidak ada angka E10 yang diindeks inflasi kecuali biaya dukungan (K-229) dan pool (K-231, K-232).

**K-210 Mode tagih per paket.** Mode tagih ditentukan oleh porsi prabayar paket:
- porsi prabayar 1: paket **prabayar**; seluruh pendapatan berulangnya diakui dari saldo diterima di muka (K-220) dan tidak menimbulkan tagihan;
- porsi prabayar kosong: paket **pascabayar**; pendapatan berulangnya ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu. Bagian prabayar mengikuti K-220, bagian pascabayar mengikuti K-221.

Di masukan ini kedua paket berporsi di antara 0 dan 1 (TV berbayar sebagian kecil prabayar, streaming sebagian besar prabayar). Pendapatan berulang (K-216) memuat pendapatan paket tetap **dan** pendapatan pemakaian (K-213), sesudah diskon, kredit SLA, dan realisasi bundel; seluruhnya dibagi menurut porsi ini. Pendapatan perangkat, aktivasi, dan kedaluwarsa (K-215, K-220) bukan pendapatan berulang dan tidak dibagi.
Input: L3.OPS69.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti hanya dikenakan pada pelanggan awal, tidak pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih bulan itu = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih (butir 4) adalah dasar pendapatan tetap, pemakaian, kredit SLA, biaya dukungan, beban kapasitas, dan pool. Pelanggan akhir (butir 3) dipakai untuk saldo bulan berikutnya, dan pelanggan akhir **bulan lalu** menjadi dasar komisi perpanjangan (K-223). Pelanggan baru setelah skenario (butir 1) adalah dasar perangkat bundel, aktivasi, komisi dikapitalisasi, dan kebutuhan perangkat (K-215, K-223, K-228). Pelanggan berhenti dihitung penuh pada bulan itu.
Input: L3.OPS69.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS69.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS69.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan (ARPU) × (1 + skenario harga). Tidak diindeks.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Input: L3.OPS69.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang (film pay-per-view).** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang **kosong** berarti tanpa batas, jadi pemakaian per pelanggan dipakai penuh. Batas bawah kosong berarti nol.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan (pos memo; tidak dibatasi jenjang).

Di masukan ini hanya ada satu jenjang (`jenjang dasar`) tanpa batas, dan pemakaian hanya diisi untuk paket TV berbayar (film pay-per-view per pelanggan per bulan). Jadi tagihan pemakaian per pelanggan = pemakaian per pelanggan × tarif jenjang.
Input: L2.E10.VOL_PEL, L2.E10.BATAS_BAWAH, L2.E10.BATAS_ATAS, L2.E10.TARIF_JENJANG (batas bawah dan batas atas kosong).

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon. Pendapatan perangkat dan aktivasi tidak didiskon.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti layanan paket itu − menit target SLA; bila negatif dipakai nol.

Keduanya mengurangi pendapatan (K-216) dan pendapatan berulang. Keduanya bukan beban dan tidak menimbulkan kas tersendiri.
Input: L3.OPS69.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT; jangan mengisi L2.E10.DISKON_PCT), L2.E10.MENIT_HENTI, L2.E10.MENIT_TARGET, L2.E10.TARIF_KREDIT.

**K-215 Perangkat bundel dan aktivasi.** Per paket dan kanal, dengan jenis perangkat `v`:
- **Perangkat bundel (alokasi harga transaksi).**
  - Harga perangkat hasil alokasi per paket dan jenis = (harga perangkat ditagih + imbalan layanan berulang selama masa komitmen) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang paket itu).
  - Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi perangkat dijual lewat bundel.
  - Pendapatan perangkat = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat hasil alokasi). Diakui pada bulan penyerahan.
  - Perangkat ditagih = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat ditagih).
  - Realisasi aset kontrak bundel = aset kontrak bundel akhir **bulan lalu** ÷ umur pelanggan paket itu. Realisasi mengurangi pendapatan berulang (K-216).
  - Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo negatif berarti liabilitas kontrak (di masukan ini positif). Saldonya adalah aset operasi lain engine (K-95).
- **Aktivasi.**
  - Biaya aktivasi ditagih = pelanggan baru setelah skenario × biaya aktivasi per pelanggan baru.
  - Pendapatan aktivasi = saldo aktivasi ditangguhkan akhir **bulan lalu** ÷ umur pelanggan paket itu. Aktivasi yang ditagih bulan itu baru diakui mulai bulan berikutnya.
  - Saldo aktivasi akhir = saldo bulan lalu + aktivasi ditagih − pendapatan aktivasi. Saldonya adalah liabilitas operasi lain engine (K-96).

Perangkat ditagih dan aktivasi ditagih masuk tagihan terbit lewat K-222 (perubahan saldo aset bundel dan saldo aktivasi). Di masukan ini perangkat bundel dan aktivasi hanya ada di paket TV berbayar. Harga jual berdiri sendiri perangkat + layanan berulang adalah **pembagi** dan wajib tidak nol untuk setiap paket dan jenis perangkat (bagian P). Umur pelanggan juga pembagi (K-223).
Input: L3.OPS69.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS69.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS69.BAYAR_PERANGKAT_E10 (mengisi L2.E10.BAYAR_PERANGKAT), L3.OPS69.SSP_PERANGKAT_E10 (mengisi L2.E10.SSP_PERANGKAT), L3.OPS69.SSP_BERULANG_E10 (mengisi L2.E10.SSP_BERULANG), L3.OPS69.KOMITMEN_KONTRAK_E10 (mengisi L2.E10.KOMITMEN_KONTRAK), L3.OPS69.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI). Jangan mengisi ketujuh baris L2 itu.
Saldo awal: L2.E10.ASET_BUNDEL, L2.E10.SALDO_AKTIVASI per paket dan kanal.

**K-215a Blok pendapatan E10 yang tidak hidup.** Bernilai nol karena isiannya kosong. Aturannya dicatat untuk kelengkapan:
- **Kompensasi tarif** = volume tertagih × kompensasi per satuan. Masuk pendapatan pascabayar (K-221).
- **Lisensi perpetual dan pemeliharaan.**
  - Pendapatan lisensi = lisensi baru × (1 + skenario volume) × harga lisensi × (1 + skenario harga).
  - Lisensi terpasang akhir = lisensi terpasang akhir bulan lalu + lisensi diserahkan.
  - Pendapatan pemeliharaan = lisensi terpasang akhir bulan lalu × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.

Input: L2.E10.KOMPENSASI_UNIT, L2.E10.LIS_BARU, L2.E10.HARGA_LISENSI, L2.E10.PORSI_PEMELIHARAAN (kosong).
Saldo awal: L2.E10.LIS_TERPASANG (nol).

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per paket dan kanal:
- Pendapatan berulang = pendapatan paket tetap + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = pendapatan paket tetap + pendapatan pemakaian + kompensasi tarif + lisensi + pemeliharaan + **pendapatan perangkat** + **pendapatan aktivasi** + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah pendapatan neto atas paket di kanal itu. Angka ini adalah pendapatan E10 per kanal di lapis umum dan dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). Pendapatan kotor adalah dasar pungutan regulator (K-224). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Kapasitas, tagihan, dan kewajiban

Semua saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine stasiun (E5)

**K-20 Kapasitas per tipe unit.**
- Unit tersedia = unit fisik tersedia − unit tidak dapat dijual.
- Hari jual tipe = hari kalender − hari tidak buka tipe itu.
- Kapasitas bulan itu (unit-waktu) = unit tersedia × hari jual × putaran per unit per hari.
- Luas tersedia tipe = unit tersedia × luas per unit. Angka ini hanya basis alokasi pool (K-32).

Isi per tipe di paket ini:
- detik iklan: unit fisik = detik slot iklan tersedia per hari; putaran per hari diisi (1). Kapasitas = detik tersedia per hari × hari jual.
- paket lisensi: unit fisik = jumlah paket lisensi tersedia; putaran **ditetapkan lapis khusus** = 1 ÷ hari jual tipe itu (nol bila hari jual nol). Akibatnya kapasitas = paket tersedia, tidak bergantung pada hari.

Input: L3.OPS69.DETIK_IKLAN_TERSEDIA (mengisi L2.E5.UNIT_FISIK untuk detik iklan), L3.OPS69.PAKET_LISENSI_TERSEDIA (mengisi L2.E5.UNIT_FISIK untuk paket lisensi), L3.OPS69.PUTARAN_IKLAN (mengisi L2.E5.PUTARAN untuk detik iklan), L3.OPS69.UNIT_TUTUP_E5 (mengisi L2.E5.UNIT_TUTUP), L3.OPS69.HARI_TUTUP_E5 (mengisi L2.E5.HARI_TUTUP), L3.OPS69.LUAS_UNIT_E5 (mengisi L2.E5.LUAS_UNIT). Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.PUTARAN, L2.E5.UNIT_TUTUP, L2.E5.HARI_TUTUP, dan L2.E5.LUAS_UNIT.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × kanal = unit-waktu diminta bulan itu × (1 + skenario volume). Untuk detik iklan, permintaan adalah jumlah detik tayang yang dipesan agensi **dalam sebulan**; untuk paket lisensi, jumlah paket yang dipesan mitra.
- Bila jumlah permintaan semua kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kanal = permintaan kanal × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Tipe tanpa permintaan: terjual nol.
- Ditolak = permintaan − terjual (memo).
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe (memo).
- **Okupansi total** = jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe. Unit-waktu kedua tipe **dijumlah lurus** walaupun satuannya berbeda (detik dan paket); karena paket sangat sedikit, okupansi total praktis sama dengan okupansi detik iklan.

Yang dipakai di sini adalah **terjual**, bukan ditagih.
Input: L3.OPS69.DETIK_DIPESAN (mengisi L2.E5.PERMINTAAN untuk detik iklan × agensi), L3.OPS69.PAKET_DIPESAN (mengisi L2.E5.PERMINTAAN untuk paket lisensi × mitra lisensi). Jangan mengisi L2.E5.PERMINTAAN.

**K-22 Minimum ditagih dan unit ditagih.** Unit-waktu ditagih per tipe × kanal = yang lebih besar antara terjual dan minimum kontrak (unit-waktu). Hanya pendapatan kotor (K-10) yang memakai unit ditagih. Jam orang, jam alat, energi, okupansi, pool, dan unit terjual untuk lapis umum memakai unit **terjual**. Di masukan ini minimum kontrak hanya diisi untuk paket lisensi × mitra lisensi. Jumlah ditagih suatu tipe seharusnya tidak melebihi kapasitasnya (hanya diperiksa, memo).
Input: L3.OPS69.MIN_TAGIH_E5 (mengisi L2.E5.MIN_TAGIH; jangan mengisi L2.E5.MIN_TAGIH).

**K-22a Shift tambahan.** Engine E5 tidak punya blok shift. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan.** Volume layanan per lini × kanal = jumlah atas tipe dari (terjual × intensitas). Di masukan ini intensitas kosong (K-15), jadi volume layanan nol.

**K-23a Jam orang dan jam alat.** Jam orang tipe = jumlah terjual tipe × jam orang per unit-waktu. Jam alat tipe = jumlah terjual tipe × jam alat per unit-waktu. Keduanya diisi langsung di engine. Kebutuhan operator (jam orang semua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding kapasitas (memo).
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN (kosong).

**K-25 Hak penggunaan frekuensi (model aset takberwujud).** Dimensi perjanjian `o` E5 berisi tiga anggota: `hak penggunaan frekuensi siaran`, `royalti hak cipta musik`, dan `bagi hasil pemilik hak lisensi`. Per perjanjian:
1. Penambahan hak bulan itu = kewajiban pembayaran tetap yang diakui sebagai bagian hak bulan itu + bagian pendapatan konstruksi yang tidak dijamin (nol, K-25c) + bunga pinjaman dikapitalisasi (nol, K-25c).
2. Amortisasi = (saldo hak akhir bulan lalu + penambahan bulan itu) × faktor amortisasi. Faktor amortisasi = porsi garis lurus × (1 ÷ sisa bulan masa termasuk bulan itu) + (1 − porsi garis lurus) × yang lebih kecil antara 1 dan (lalu lintas bulan itu ÷ sisa lalu lintas). Bagian garis lurus nol bila sisa bulan **kosong**; bagian lalu lintas nol bila sisa lalu lintas **kosong**.
3. Saldo hak akhir = saldo bulan lalu + penambahan − amortisasi.

Isi di paket ini:
- Hak frekuensi: porsi garis lurus **ditetapkan lapis khusus** = 1, dan sisa bulan diisi lewat sisa masa izin frekuensi. Jadi amortisasi = (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa izin bulan itu. Penambahan Januari ikut diamortisasi sejak Januari.
- Royalti dan bagi hasil: tidak punya saldo hak dan sisa bulan kosong, jadi amortisasinya nol.
- "Lalu lintas bulan itu" = jumlah unit terjual semua tipe × porsi pendapatan yang dikaitkan ke perjanjian itu (K-25b). Angka ini memo, karena bagian lalu lintas nol di semua perjanjian.

Penyajian:
- Amortisasi hak masuk beban pokok E5 (K-37) dan penyusutan total (K-101).
- Saldo hak adalah **aset tetap engine** di jumlah aset (K-102), bukan aset modal kerja dan bukan register aset lapis umum.
- Penambahan hak adalah **belanja aset tetap engine** di arus kas investasi (K-103), walaupun kewajibannya belum dibayar. Lawannya, kenaikan liabilitas konsesi (K-25a), menambah arus kas operasi. Penambahan hak tidak dikenai PPN masukan.
- Model akuntansi konsesi (teks `ASET_TAKBERWUJUD`) hanya dipakai cek memo.

Input: L3.OPS69.MODE_KONSESI_E5 (mengisi L2.E5.MODE_KONSESI), L3.OPS69.KEWAJIBAN_KONSESI_E5 (mengisi L2.E5.KEWAJIBAN_KONSESI), L3.OPS69.SISA_MASA_HAK (mengisi L2.E5.SISA_BULAN untuk hak frekuensi), L3.OPS69.SISA_BULAN_E5 (mengisi L2.E5.SISA_BULAN untuk perjanjian lain; kosong). Jangan mengisi L2.E5.MODE_KONSESI, L2.E5.KEWAJIBAN_KONSESI, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, dan L2.E5.PORSI_LALIN. Bila sisa masa izin dan sisa bulan lapis khusus sama-sama diisi untuk hak frekuensi, sisa masa izin yang dipakai.
Saldo awal: L2.E5.SALDO_HAK per perjanjian.

**K-25a Liabilitas konsesi dan akresi.** Per perjanjian:
- Akresi = saldo liabilitas konsesi akhir **bulan lalu** × tingkat akresi tahunan ÷ 12. Kewajiban yang diakui bulan itu belum berakresi pada bulan itu.
- Saldo liabilitas akhir = saldo bulan lalu + kewajiban baru (K-25 butir 1) + akresi − pembayaran tetap bulan itu.

Akresi adalah **beban keuangan** (K-100: beban keuangan bersih), bukan beban pokok. Pembayaran tetap dibayar tunai bulan itu, tanpa PPN. Liabilitas konsesi adalah liabilitas operasi lain engine (K-96), sehingga kewajiban baru menambah dan pembayaran mengurangi arus kas operasi lewat perubahan liabilitas modal kerja (K-103).
Input: L3.OPS69.TARIF_AKRESI_LIAB_E5 (mengisi L2.E5.TARIF_AKRESI_LIAB), L3.OPS69.BAYAR_KONSESI_E5 (mengisi L2.E5.BAYAR_KONSESI). Jangan mengisi L2.E5.TARIF_AKRESI_LIAB dan L2.E5.BAYAR_KONSESI.
Saldo awal: L2.E5.SALDO_LIAB_KONS per perjanjian.

**K-25b Royalti dan bagi hasil.** Per perjanjian:
- Bagi hasil = jumlah pendapatan neto E5 **semua kanal** (K-16, sebelum eliminasi internal) × porsi pendapatan yang dikaitkan ke perjanjian itu × persen bagi hasil. Porsi pendapatan yang dikaitkan **ditetapkan lapis khusus** = 1 untuk ketiga perjanjian. Dasarnya mencakup pendapatan iklan neto dan pendapatan lisensi, termasuk bagian lisensi yang dijual ke platform (K-242).
- Setoran bulan itu = saldo utang bagi hasil akhir **bulan lalu** (seluruhnya disetor bulan berikutnya).
- Saldo utang bagi hasil akhir = saldo bulan lalu + bagi hasil − setoran, jadi sama dengan bagi hasil bulan itu.

Bagi hasil masuk beban pokok E5 (K-37). Ia tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Utang bagi hasil adalah liabilitas operasi lain engine (K-96). Di masukan ini persen diisi untuk royalti musik dan bagi hasil pemilik hak lisensi; hak frekuensi tanpa persen, jadi bagi hasilnya nol.
Input: L3.OPS69.PCT_BAGI_E5 (mengisi L2.E5.PCT_BAGI; jangan mengisi L2.E5.PCT_BAGI).
Saldo awal: L2.E5.SALDO_UTANG_BAGI per perjanjian.

**K-25c Bagian blok konsesi yang tidak hidup.** Bernilai nol karena isiannya kosong:
- pendapatan dan beban konstruksi, utang kontraktor, dan porsi yang dijamin pemberi konsesi. Bila hidup, tagihan kontraktor bulan itu = biaya konstruksi × (1 + tarif PPN × porsi PPN masukan), dan utang kontraktor akhir bulan = yang **lebih kecil** antara (a) utang akhir bulan lalu + tagihan bulan itu dan (b) tagihan bulan itu × hari bayar kontraktor ÷ hari kalender. Jadi utang tidak pernah melebihi yang benar-benar pernah ditagih, dan pembayaran ke kontraktor tidak pernah negatif;
- bunga pinjaman dikapitalisasi ke hak (tingkat kapitalisasi kosong). Bila hidup, di TB akun `BUNGA_BANK` tetap memuat bunga penuh dan bagian yang dikapitalisasi dicatat di akun `KAPITALISASI_BUNGA` sebagai pengurang beban (kredit), lawan dari penambahan hak (bagian O.3);
- piutang konsesi (model aset keuangan), bunga efektif, dan pembayaran ketersediaan;
- provisi pemeliharaan besar dan akresinya;
- kompensasi dan subsidi, denda pelayanan, dan biaya layanan pembayaran;
- amortisasi menurut lalu lintas (sisa lalu lintas kosong).

Input (semuanya kosong): L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.SISA_LALIN, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR.
Saldo awal: L2.E5.UTANG_KONTRAKTOR, L2.E5.SALDO_PIUT_KONS, L2.E5.SALDO_PROVISI, L2.E5.SALDO_PIUT_KOMP, L2.E5.SALDO_PUNGUT, L2.E5.SALDO_SEWA_GL, L2.E5.SALDO_INSENTIF, L2.E5.SALDO_PROPERTI (nol).

### C.2 Engine platform (E10)

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, dihitung berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan saldo prabayar kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Pendapatan ini masuk pendapatan kotor (K-216).
3. Saldo prabayar yang dijaga (target) = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo prabayar akhir bulan lalu + butir 1 + butir 2. Bila hasilnya negatif, kas diterima nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222), tetapi tidak menimbulkan piutang.
Input: L3.OPS69.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS69.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi L2.E10.HARI_MUKA dan L2.E10.PORSI_KEDALUWARSA.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-215a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan. Paket tanpa hari belum ditagih bersaldo nol.

Saldo ini adalah aset operasi lain engine (aset kontrak, K-95).
Input: L3.OPS69.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215)
- − kenaikan aset kontrak bundel (K-215).

Penurunan saldo masuk dengan tanda sebaliknya. Hasilnya sama dengan: pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif − kenaikan saldo pendapatan belum ditagih + aktivasi ditagih + perangkat ditagih (K-215). Jadi pendapatan perangkat hasil alokasi dan pendapatan aktivasi yang diakui tidak ditagih langsung; yang ditagih adalah harga perangkat dan biaya aktivasi.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi, karena kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan rata-rata paket itu (bulan). Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + komisi dikapitalisasi − amortisasi. Saldo ini adalah aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92), sedangkan amortisasi tidak. Keduanya tidak masuk akrual. Umur pelanggan juga dipakai realisasi bundel dan pendapatan aktivasi (K-215).
Input: L3.OPS69.KOMISI_UNIT_E10 (mengisi L2.E10.KOMISI_UNIT), L3.OPS69.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN), L2.E10.PORSI_PERPANJANG, L2.E10.KOMISI_PERP_UNIT. Jangan mengisi L2.E10.KOMISI_UNIT dan L2.E10.UMUR_PELANGGAN.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator.**
- Pungutan per paket dan kanal = pendapatan kotor (K-216) × persen pungutan kanal itu. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan semua paket dan kanal bulan itu × hari belum disetor ÷ hari kalender. Dihitung ulang setiap bulan; saldo pembuka hanya dipakai sebagai saldo bulan lalu untuk arus kas.

Saldo utang pungutan adalah liabilitas operasi lain engine (K-96). Pungutan tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Di masukan ini persen pungutan hanya diisi untuk kanal TV berbayar.
Input: L2.E10.PUNGUTAN_PCT, L2.E10.HARI_BAYAR_PUNGUTAN.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

---

## D. Persediaan, aset engine, dan biaya langsung

### D.1 Engine stasiun (E5)

**K-24 Pemakaian bahan (tidak hidup).** Pemakaian per bahan = jumlah atas tipe dari (terjual tipe × pemakaian bahan per unit-waktu) + jumlah atas lini dari (volume layanan × pemakaian per satuan layanan). Satu-satunya anggota bahan adalah `perlengkapan siaran tidak dipakai`, dan semua isiannya kosong, jadi pemakaian nol. Bila hidup, biaya bahan (pemakaian × harga rata-rata) dicatat di TB di akun `HPP` (bagian O.3).
Input: L2.E5.RESEP_UNIT, L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian bahan (tidak hidup).** Target stok akhir = pemakaian bulan berikut (K-03) × hari stok ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target − stok awal, minimal nol. Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Di masukan ini semuanya nol.
Input: L2.E5.DIO_BAHAN, L2.E5.HARGA_LOKAL, L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT, L2.E5.SALDO_BAHAN (nol).

**K-27 Harga rata-rata bahan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan). Bila penyebutnya nol, harga rata-rata **nol** (pembagi dijaga). Di masukan ini stok dan pembelian nol, jadi harga rata-rata, biaya bahan, dan saldo persediaan bahan E5 nol.

**K-28 Energi langsung.** Dibebankan langsung sebagai biaya variabel, tidak lewat pool. Per tipe = jumlah terjual tipe × pemakaian energi per unit-waktu × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas jenis energi. Jalur per satuan layanan nol. Di masukan ini listrik pemancar hanya dipakai per detik iklan.

Energi langsung masuk beban pokok tipe (K-34) dan overhead tunai E5: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI, L2.E5.ENERGI_UNIT_Q (kosong).

**K-28a Pustaka konten (program dan film).** Per judul `w` (`judul produksi sendiri`, `judul lisensi pihak ketiga`), dihitung berurutan:
1. Biaya langsung dikapitalisasi bulan itu (input) menambah nilai tercatat judul.
2. Amortisasi = (saldo konten akhir bulan lalu + kapitalisasi bulan itu) × yang lebih kecil antara 1 dan (penayangan bulan itu ÷ sisa penayangan proyeksi termasuk bulan itu). Bila sisa penayangan **kosong (tidak diisi)** pada bulan itu, amortisasi nol: judul dianggap masih dalam proses.
3. Penurunan nilai (K-28b).
4. Saldo konten akhir = saldo bulan lalu + kapitalisasi − amortisasi − penurunan nilai.

Penyajian:
- Amortisasi masuk beban pokok E5 (K-37). Amortisasi konten **bukan** bagian penyusutan total (K-101), jadi ia mengurangi EBITDA.
- Saldo konten adalah **aset operasi lain engine** (aset modal kerja, K-95), bukan aset tetap.
- Kapitalisasi dibayar tunai bulan itu. Ia keluar di **arus kas operasi** lewat kenaikan aset modal kerja (K-103), masuk dasar PPN masukan engine (K-81), dan tidak menimbulkan utang atau akrual.

Input: L3.OPS69.KAP_KONTEN_E5 (mengisi L2.E5.KAP_KONTEN), L3.OPS69.TAYANG_E5 (mengisi L2.E5.TAYANG), L3.OPS69.SISA_TAYANG_E5 (mengisi L2.E5.SISA_TAYANG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.SALDO_KONTEN per judul.

**K-28b Penurunan nilai konten.** Per judul, hanya pada bulan nilai terpulihkan **diisi**:
- penurunan nilai = yang lebih besar antara 0 dan (saldo konten akhir bulan lalu + kapitalisasi − amortisasi bulan itu − nilai terpulihkan).

Pada bulan nilai terpulihkan kosong, penurunan nilai nol. Nilai terpulihkan yang diisi **0** bukan kosong: judul itu diturunkan sampai nol. Penurunan nilai masuk beban pokok E5 (K-37), tanpa kas dan tanpa PPN. Di masukan ini nilai terpulihkan hanya diisi untuk judul lisensi pihak ketiga pada Maret.
Input: L3.OPS69.NILAI_PULIH_E5 (mengisi L2.E5.NILAI_PULIH; jangan mengisi L2.E5.NILAI_PULIH).

### D.2 Engine platform (E10)

**K-228 Perangkat penerima dan dekoder.** Per jenis perangkat `v`:
1. Kebutuhan perangkat = jumlah atas paket dari (pelanggan baru setelah skenario semua kanal paket itu × perangkat per pelanggan baru).
2. Perangkat dijual lewat bundel = kebutuhan × porsi dijual. Perangkat dipasang dan tetap dimiliki penyedia = kebutuhan × (1 − porsi dijual).
3. Harga beli setelah kurs dan skenario = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks.
4. Target stok akhir = perangkat dijual **bulan berikut** × hari stok ÷ hari kalender bulan itu. Untuk Maret dipakai perangkat dijual Maret (K-03).
5. Pembelian unit = perangkat dijual + target − stok akhir bulan lalu. Bila hasilnya negatif, pembelian nol. Nilai pembelian = pembelian unit × harga beli.
6. Harga rata-rata tertimbang = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + pembelian unit). Bila penyebutnya nol, harga rata-rata nol.
7. Beban pokok perangkat bundel = perangkat dijual × harga rata-rata.
8. Stok akhir = stok bulan lalu + pembelian − dijual. Saldo Rp akhir = saldo bulan lalu + nilai pembelian − beban pokok perangkat.

Perangkat dipasang:
- Pengadaan perangkat dipasang = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Ini aset tetap engine yang dibayar tunai bulan itu, keluar di arus kas investasi (K-103), dan masuk dasar PPN masukan engine (K-81) tanpa utang.
- Penyusutan perangkat dipasang = nilai buku akhir **bulan lalu** ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan mulai bulan berikutnya. Sisa umur wajib tidak nol (bagian P).
- Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Penyajian:
- Saldo Rp perangkat adalah persediaan (K-94). Nilai pembelian adalah "pembelian engine" untuk PPN masukan dan utang usaha bahan (K-81, K-91).
- Beban pokok perangkat dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237). Penyusutan perangkat juga masuk penyusutan total (K-101).
- Nilai buku perangkat dipasang adalah aset tetap engine (K-102).

Input: L3.OPS69.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS69.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS69.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS69.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS69.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT). Jangan mengisi kelima baris L2 itu. Perangkat per pelanggan baru dan porsi dijual: K-215.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian (sewa transponder dan menara) dan dukungan pelanggan.** Per paket:
- Biaya per pemakaian = pelanggan ditagih per paket (K-211 butir 5) × pemakaian per pelanggan jenis biaya itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya. **Tidak diindeks inflasi.**
- Di paket ini satu-satunya jenis biaya adalah `sewa transponder dan menara`, harga per satuan adalah sewa per transponder per bulan, dan pemakaian per pelanggan **ditetapkan lapis khusus** = transponder disewa × porsi transponder paket itu ÷ pelanggan ditagih paket itu (nol bila pelanggan ditagih nol). Akibatnya biaya per pemakaian paket = transponder disewa × porsi paket × sewa per transponder × (1 + skenario bahan), tidak bergantung pada jumlah pelanggan.
- Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237) dan overhead tunai engine: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS69.TRANSPONDER_DISEWA, L3.OPS69.PORSI_TRANSPONDER, L3.OPS69.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA; jangan mengisi L2.E10.HARGA_BIAYA dan L2.E10.PAKAI_BIAYA), L2.E10.TIKET_PER_PEL, L2.E10.BIAYA_TIKET.

**K-229a Biaya pasokan dari engine lain.** Biaya pasokan = volume terdistribusi dari engine pasokan × biaya pasokan per satuan. Nilainya tidak diindeks dan tidak terkena skenario.
- Di paket ini volume terdistribusi adalah **paket lisensi dan hak siar yang dipasok stasiun** untuk layanan streaming, dan biaya per satuan adalah harga per paket.
- Biaya pasokan masuk beban pokok E10 (K-237) dan "pembelian engine" (K-81, K-91), lalu dieliminasi di lapis umum (K-242).
- Susut jaringan = volume terdistribusi − volume tertagih (K-213). Ini pos memo yang tidak bermakna di paket ini, karena kedua volume memakai satuan berbeda (bagian O).

Input: L2.E10.VOL_DISTRIBUSI, L2.E10.BIAYA_PASOKAN_UNIT.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga teknologi dan layanan E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini wajib tidak nol.
3. Per fase `h`: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi fase itu.
4. Per fase `h`: beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi).
5. Pengurang biaya SDM karena dikapitalisasi = jumlah biaya dikapitalisasi (butir 3) semua fase.
6. Biaya SDM operasi layanan = butir 1 − pengurang butir 5 − jumlah beban penelitian dan pengembangan. Jumlah ini menjadi pool 1 E10 (K-231).

Di masukan ini satu-satunya fase adalah `fase teknologi tidak dipakai` tanpa jam, jadi kapitalisasi, pengurangnya, dan beban riset nol, dan **seluruh** butir 1 menjadi pool 1. Bila hidup:
- biaya dikapitalisasi menambah perangkat lunak dalam pengembangan (K-229c) dan keluar di arus kas investasi (K-103), tanpa PPN;
- di TB, akun gaji lapis umum tetap memuat biaya SDM penuh, dan pengurang butir 5 dicatat di akun `KAPITALISASI_BIAYA` sebagai pengurang beban (kredit), lawan dari penambahan aset (bagian O.3);
- beban penelitian dan pengembangan disajikan di pendapatan (beban) lain-lain (K-100).

Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.
Input: L2.E10.JAM_OPERASI, L2.E10.JAM_PRODUKTIF, L2.E10.JAM_FASE, L2.E10.PORSI_KAPITAL (dua yang terakhir kosong).

**K-229c Perangkat lunak dalam pengembangan, rilis, dan amortisasi.**
- Rilis ke siap pakai = (saldo perangkat lunak dalam pengembangan akhir bulan lalu + biaya dikapitalisasi bulan itu) × porsi rilis bulan itu. Di masukan ini porsi rilis kosong dan saldo dalam pengembangan nol.
- Saldo perangkat lunak dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan). Jadi amortisasi Januari sampai Maret dihitung dari saldo yang terus turun, bukan dari harga perolehan.
- Saldo perangkat lunak siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Penyajian:
- Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101).
- Kedua saldo adalah aset tetap engine di jumlah aset (K-102), bukan register aset lapis umum.

Input: L2.E10.PORSI_RILIS (kosong), L2.E10.UMUR_MANFAAT.
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi dan provisi kontrak merugi.**
- **Garansi.**
  - Beban garansi per paket = (pendapatan lisensi + pendapatan perangkat, K-215, K-215a) × tingkat klaim garansi paket itu. Dasarnya pendapatan perangkat hasil alokasi, bukan perangkat ditagih. Beban ini masuk beban pokok paket (K-237).
  - Klaim diselesaikan = saldo provisi garansi akhir **bulan lalu** × porsi diselesaikan. Klaim dibayar tunai (lewat penurunan liabilitas).
  - Saldo provisi garansi akhir = saldo bulan lalu + jumlah beban garansi semua paket − klaim diselesaikan.
- **Provisi kontrak merugi.**
  - Penambahan provisi diisi dalam rupiah pada bulan kontrak diketahui merugi. Seluruhnya langsung masuk beban pokok E10 (K-237).
  - Pemakaian provisi diisi dalam rupiah dan mengurangi saldo serta kas operasi.
  - Saldo provisi akhir = saldo bulan lalu + penambahan − pemakaian.

Kedua saldo adalah liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67). Beban garansi dan penambahan provisi tidak lewat PPN, utang, atau akrual.
Input: L2.E10.GARANSI_PCT, L2.E10.PORSI_SELESAI_GARANSI, L2.E10.BEBAN_RUGI_KONTRAK, L2.E10.PAKAI_RUGI_KONTRAK.
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

---

## E. Pool biaya dan beban pokok

### E.1 Engine stasiun (E5)

**K-29 Pool overhead siaran.** Sepuluh pool, dengan sifat dan basis alokasi ke tipe unit. Nama pool mengikuti anggota `g` lingkup E5 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung siaran | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E5 | SEMI | jam orang |
| 2 | Gaji staf siaran | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E5 | TETAP | jam orang |
| 3 | Penyusutan peralatan siaran | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E5 | TETAP | jam alat |
| 4 | Listrik pemancar | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air fasilitas siaran | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 6 | Pemeliharaan peralatan siaran | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan studio | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan studio | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Kepatuhan dan mutu siaran | Dasar × indeks inflasi | TETAP | unit terjual |
| 10 | Asuransi siaran | Dasar × indeks inflasi | TETAP | jam alat |

Basis per tipe:
- jam orang dan jam alat (K-23a);
- unit terjual tipe (K-21), dalam satuannya sendiri (detik atau paket), dijumlah lurus antartipe;
- luas tersedia tipe (K-20).

Pool 4 sampai 10 adalah **pool tunai E5**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-29a), ditambah energi langsung (K-28), menjadi overhead tunai E5 (K-66, K-81, K-92). Porsi biaya bersama E5: K-241.
Input: L3.OPS69.POOL_LISTRIK_DASAR_E5 (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS69.POOL_AIR_DASAR_E5 (mengisi L2.E5.POOL_AIR_DASAR), L3.OPS69.POOL_PEML_ALAT_DASAR_E5 (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS69.POOL_PEML_BANG_DASAR_E5 (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS69.POOL_KEBERSIHAN_DASAR_E5 (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L3.OPS69.POOL_MUTU_DASAR_E5 (mengisi L2.E5.POOL_MUTU_DASAR), L3.OPS69.POOL_ASURANSI_DASAR_E5 (mengisi L2.E5.POOL_ASURANSI_DASAR). Jangan mengisi ketujuh baris L2 itu.

**K-29a Bagian pool E5 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis pada harga Desember 2026. Basisnya **berbeda antarpool**:
- pool 4 (listrik pemancar): bagian mengikuti kegiatan = tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi × (1 + skenario energi);
- pool 5 (air fasilitas siaran): tarif per unit terjual × jumlah unit terjual semua tipe × indeks inflasi;
- pool 6 (pemeliharaan peralatan siaran): tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar (overhead tunai E5).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe tanpa faktor serap: pool 4 dan 6 menurut porsi jam alat tipe, pool 5 menurut porsi unit terjual tipe. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Porsi variabel diisi per nama pool.
Input: L3.OPS69.POOL_VAR_PCT_E5 (mengisi L2.E5.POOL_VAR_PCT; jangan mengisi L2.E5.POOL_VAR_PCT).

**K-31 Okupansi normal dan beban kapasitas menganggur E5.**
- Faktor serap = yang lebih kecil antara 1 dan (okupansi total (K-21) ÷ okupansi normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap = jumlah bagian tetap semua pool − jumlah yang diserap. Bagian ini menjadi beban kapasitas menganggur E5 di beban pokok bulan itu, tidak dibebankan ke tipe.

Okupansi normal wajib tidak nol (bagian P).
Input: L3.OPS69.OKUPANSI_NORMAL_E5 (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi pool E5 ke tipe unit.**
1. Kumpulkan sepuluh pool (K-29; pool 4 sampai 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis semua tipe. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu tidak dialokasikan dan ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya adalah **overhead per tipe**.

Tidak ada alokasi bertahap antarpool. Energi langsung dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua tipe + beban kapasitas menganggur = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E5.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E5 dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang semua tipe. Upah ini tidak terkena faktor serap. Jumlah jam orang semua tipe wajib tidak nol (bagian P).

Kedua tipe berbasis upah `BULANAN` (atribut anggota), jadi E5 tidak menimbulkan upah harian atau borongan (K-52). Upah harian E5 hanya timbul untuk tipe berbasis `JAM` (jam orang × tarif jam harian) atau `BORONG` (terjual × tarif borongan), ditambah volume layanan × tarif borongan layanan, semuanya × indeks upah × (1 + skenario upah).
Input: L2.E5.BASIS_UPAH, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (dua yang terakhir kosong).

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (nol, K-27) + upah langsung tipe (K-33) + energi langsung tipe (K-28) + overhead tipe (K-32).
- Per lini layanan = biaya bahan layanan + energi langsung layanan (keduanya nol).

Tidak ada barang dalam proses atau barang jadi: seluruh biaya operasi siaran bulan itu menjadi beban pokok bulan itu.

**K-36 Varians biaya operasi E5.** Varians hanya dihitung di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (pembanding aktual; kosong).

**K-37 Beban pokok E5.** Beban pokok E5 = jumlah beban pokok semua tipe (K-34)
- \+ jumlah beban pokok semua lini layanan (nol)
- \+ beban kapasitas menganggur E5 (K-31)
- \+ varians (nol)
- \+ amortisasi hak frekuensi (K-25)
- \+ royalti dan bagi hasil (K-25b)
- \+ amortisasi dan penurunan nilai konten (K-28a, K-28b)
- \+ pos blok konsesi yang tidak hidup (nol, K-25c).

Akresi liabilitas konsesi **tidak** masuk beban pokok (K-25a). Beban pokok di laporan dibentuk di K-242.

**K-38 Padanan istilah lapis umum untuk E5.** Di bagian F sampai N:
- "overhead tunai E5" berarti pool 4 sampai 10 di K-29 termasuk bagian mengikuti kegiatan (K-29a), ditambah energi langsung (K-28);
- "pembelian bahan E5" berarti pembelian bahan K-26 (nol);
- kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi siaran dan platform yang dipakai bersama kedua engine (K-241).

### E.2 Engine platform (E10)

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w`:
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu. Bila kapasitas kosong, utilisasi nol.
- Utilisasi penentu = utilisasi segmen **tertinggi**. Segmen penentu adalah segmen dengan utilisasi itu (memo).
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Di masukan ini hanya ada satu segmen (`platform siaran dan streaming`).
Input: L2.E10.MUATAN_PEL, L2.E10.PORSI_SEGMEN, L2.E10.KAP_JARINGAN.

**K-231 Pool biaya layanan E10.** Delapan pool, dengan sifat dan basis alokasi ke paket. Nama pool mengikuti anggota `g` lingkup E10 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Biaya SDM operasi platform | Biaya SDM operasi layanan (K-229b butir 6) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung platform | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf platform | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas platform | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan distribusi digital | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan siber | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan platform | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi platform | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi);
- pelanggan ditagih per paket (K-211 butir 5).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS69.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS69.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS69.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS69.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS69.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS69.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS69.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026:
- pool 5 (pusat data), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi);
- pool 7 (pemeliharaan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap: pool 5 menurut porsi jam server paket, pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu, dan sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap, **termasuk pool 1** (biaya SDM operasi platform) di masukan ini walaupun sifatnya SEMI.
Input: L3.OPS69.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu (K-230) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 berbeda dari faktor serap E5. Dasarnya utilisasi kapasitas segmen (pelanggan × beban kapasitas), bukan okupansi slot siaran.
Input: L3.OPS69.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; wajib tidak nol).

**K-235 Alokasi pool E10 ke paket.**
1. Kumpulkan delapan pool (K-231; pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke paket menurut porsi basis paket itu terhadap jumlah basis semua paket. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per paket (K-232). Hasilnya adalah **overhead per paket**.

Kontrol: jumlah overhead semua paket + beban kapasitas menganggur = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per paket, **hanya** di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per paket = biaya per pemakaian + biaya dukungan (K-229) + overhead per paket (K-235) + pungutan regulator paket itu (K-224) + beban garansi paket itu (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua paket
  - \+ beban pokok perangkat bundel (K-228)
  - \+ biaya pasokan (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d).

Beban penelitian dan pengembangan, amortisasi komisi, dan komisi perpanjangan **tidak** masuk beban pokok (K-229b, K-223). Beban pokok di laporan dibentuk di K-242.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai keempat kanal, dengan urutan `agensi iklan dan sponsor`, `mitra lisensi dan distributor hak`, `langganan TV berbayar`, `langganan layanan streaming`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, DSO, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Keempat kanal terdaftar juga di kedua engine, tetapi isian engine membuat E5 hanya berpendapatan di kanal agensi dan mitra lisensi, dan E10 hanya di kanal TV berbayar dan streaming.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E5 kanal itu + angka E10 kanal itu.
- "Unit terjual" per kanal untuk pengiriman: unit-waktu terjual E5 (K-21) atau pelanggan ditagih E10 (K-211 butir 4).
- Cek kepemilikan kanal (pendapatan E10 di kanal E5 dan sebaliknya) adalah memo dan bernilai nol di masukan ini.

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E5 dan porsi biaya bersama E10 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E5: LANGSUNG ke upah langsung per tipe (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29).
- E10: LANGSUNG ke tenaga teknologi (K-229b), di masukan ini seluruhnya ke pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.OPS69.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS69.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal dan eliminasi.** Sebagian paket lisensi yang ditagih stasiun di kanal mitra lisensi dipasok ke platform streaming.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto E5 kanal itu (K-16) × porsi penjualan internal E5 kanal itu) + jumlah yang sama untuk E10 (porsi E10 kosong). Di masukan ini porsi internal hanya diisi untuk kanal mitra lisensi.
- Di sisi E10, pasokan itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine − penjualan internal.
- Beban pokok = beban pokok E5 + beban pokok E10 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-80, K-90, K-222).
- Pembelian engine untuk PPN masukan dan utang usaha bahan = pembelian bahan E5 (nol) + pembelian perangkat E10 (K-228) + biaya pasokan E10 − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian engine bersih sama dengan pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (bisa negatif) yang dikenai PPN masukan dan utang usaha bahan.

Yang **tidak** dieliminasi:
- komisi lapis umum (K-41) memakai pendapatan neto kanal sebelum eliminasi;
- royalti dan bagi hasil (K-25b) memakai pendapatan neto E5 sebelum eliminasi;
- aset kontrak E5 (K-19a) dan pos memo lapis khusus memakai pendapatan sebelum eliminasi.

Input: L2.E5.PORSI_INTERNAL, L2.E10.PORSI_INTERNAL (E10 kosong).

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E5 dan E10:

| Angka di lapis umum | E5 | E10 |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-216 |
| Dasar piutang per kanal | (pendapatan neto − pembayaran di muka diperhitungkan) × (1 − porsi internal) | tagihan terbit × (1 − porsi internal) |
| Dasar PPN keluaran per kanal | dasar piutang + pembayaran di muka diterima × (1 − porsi internal) | (tagihan terbit + kas prabayar diterima) × (1 − porsi internal) |
| Unit terjual per kanal | unit-waktu terjual | pelanggan ditagih |
| Beban pokok | K-37 | K-237 |
| Beban penjualan engine (K-44) | beban penjualan khusus | amortisasi komisi + komisi perpanjangan |
| Bagian beban penjualan engine tanpa PPN dan utang | nol | amortisasi komisi |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi langsung | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan |
| Pembelian (K-81, K-91) | bahan (nol) | pembelian perangkat + biaya pasokan |
| Dasar PPN masukan engine (tanpa utang) | kapitalisasi konten (K-28a) | pengadaan perangkat dipasang (K-228) |
| Persediaan (K-94) | bahan (nol) | saldo perangkat |
| Aset operasi lain (K-95) | aset kontrak (K-19a) + saldo konten (K-28a) | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak |
| Liabilitas operasi lain (K-96) | pendapatan diterima di muka + uang jaminan + utang bagi hasil + liabilitas konsesi | saldo prabayar + aktivasi ditangguhkan + utang pungutan regulator + provisi garansi + provisi kontrak merugi |
| Aset tetap engine (K-102) | saldo hak frekuensi | perangkat lunak dalam pengembangan + siap pakai + nilai buku perangkat dipasang |
| Belanja aset tetap engine (K-103) | penambahan hak (K-25) | biaya dikapitalisasi (nol) + pengadaan perangkat dipasang |
| Penyusutan engine (K-101) | amortisasi hak frekuensi | amortisasi perangkat lunak + penyusutan perangkat dipasang |
| Beban keuangan engine (K-100) | akresi liabilitas konsesi | nol |
| Pendapatan (beban) lain-lain engine (K-100) | uang jaminan dipotong (K-19) | − beban penelitian dan pengembangan (nol) |
| Upah harian dan pekerja harian (K-52) | nol (basis upah BULANAN) | nol |
| Biaya bersama yang diserap (memo) | porsi E5 × biaya bersama | porsi E10 × biaya bersama |

Pos ekspor lain (pendapatan sampingan, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi, kas dibatasi, pelepasan aset engine) nol di kedua engine.
