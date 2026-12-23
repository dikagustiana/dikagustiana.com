## O. Engine dan lapis khusus OPS-64 yang tidak memengaruhi laporan
Analisis berikut adalah memo atau subtotal ulang dan tidak mengubah laporan: kapasitas pendanaan investasi (kas di atas kas minimum + penerimaan dari investasi + sisa plafon rekening koran) lawan kebutuhan dana (akuisisi yang dikapitalisasi + pencairan pinjaman anak) dan ceknya; persentase kepemilikan untuk investee selain EKUITAS; batas alokasi per investee terhadap nilai portofolio dan ceknya; hasil total, hasil dividen, dan hasil yang diminta per investee dan ceknya; hasil portofolio; rasio utang induk terhadap nilai portofolio; rasio dividen dibayar terhadap laba bersih; jumlah ulang per jenis hasil (jasa manajemen, bunga, bagian laba, nilai wajar, pelepasan, penurunan nilai, biaya transaksi, kas akuisisi); "laba kotor investasi" lapis khusus (pendapatan investasi usaha dikurangi penurunan nilai dan biaya transaksi; **bukan** laba kotor laporan, K-100); nilai tercatat, piutang dan utang pihak berelasi, utang induk, beban pendanaan, beban pajak, dan pos di bawah laba kotor (jumlah ulang lapis umum); serta cek lembar tidak negatif, cek partisi dividen menurut metode, cek isian di luar metode, cek penurunan nilai tidak melebihi nilai tercatat, cek pelunasan pinjaman, cek pengembalian titipan, dan cek mutasi saldo investasi (K-38). Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`. Hasil per investee yang dibagi nilai tercatat awal bulan boleh galat untuk investee yang nilai awalnya nol; galat itu tidak merambat ke laporan.
Input (memo): L3.OPS64.BATAS_ALOKASI, L3.OPS64.HASIL_DIMINTA.

Pembanding aktual (nilai tercatat menurut register penyertaan, laporan investee, dan register efek; ekuitas investee menurut laporannya; harga penutup bursa; saldo nilai wajar menurut GL; kas dividen menurut rekening koran; konfirmasi saldo pinjaman anak dan utang induk; nota bunga) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E9.REGISTER_PNY, L2.E9.REGISTER_NW, L3.OPS64.REK_KORAN_DIVIDEN, L3.OPS64.EKUITAS_INVESTEE_LAPORAN, L3.OPS64.HARGA_BURSA, L3.OPS64.NW_GL, L3.OPS64.KONFIRMASI_SALDO_ANAK, L3.OPS64.KONFIRMASI_UTANG_INDUK, L3.OPS64.NOTA_BUNGA. Baris AKTUAL bersaldo ini juga **tidak diisi** di `saldo_awal.csv`.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E9`; daftar ini mengisi L2.E9.INVESTEE, L2.E9.PINJAMAN, L2.E9.KANAL dan menggantikan daftar di L3.OPS64.INVESTEE, L3.OPS64.PINJAMAN, L3.OPS64.KANAL):
- investee `b`, tujuh anggota, masing-masing dengan atribut metode: `entitas anak operasi` (`BIAYA`), `entitas anak jasa` (`BIAYA`), `asosiasi` (`EKUITAS`), `ventura bersama` (`EKUITAS`), `saham tercatat nilai wajar laba rugi` (`NW_LR`), `saham tercatat nilai wajar OCI` (`NW_OCI`), `obligasi tercatat nilai wajar` (`NW_OCI`). Metode ditulis sebagai atribut anggota dengan kunci `L3.OPS64.METODE_INVESTEE`, mis. `L3.OPS64.METODE_INVESTEE=BIAYA` (kunci dan nilai wajib persis; **bukan** kunci `L2.E9.METODE`, yang tidak terbaca karena sel itu diisi lapis khusus; jangan ditulis juga di `isian.csv`);
- pinjaman `q`: `pinjaman modal kerja ke entitas anak`, `pinjaman investasi ke entitas anak`;
- kanal `c`: `jasa manajemen ke entitas anak`, `jasa pendukung ke pihak berelasi lain`.

**Nama yang wajib persis** (dirujuk rumus):
- nilai metode investee: `BIAYA`, `EKUITAS`, `NW_LR`, `NW_OCI`;
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama investee, pinjaman, dan kanal tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Kanal `c` dipakai bersama lapis umum (piutang, porsi kena PPN, komisi, uang muka pelanggan, listing).

**Engine ini tidak punya blok shift** (tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas) **dan tidak punya pool overhead**, sehingga tidak ada tarif pool yang mengikuti kegiatan, faktor serap, atau beban kapasitas menganggur. Tidak ada syarat skenario untuk keduanya.

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- lembar beredar di **setiap** investee setiap bulan, termasuk obligasi dan investee tanpa dividen (K-20, K-24);
- harga beli per lembar: diisi lebih dari nol atau dikosongkan, **tidak diisi nol** (K-21), juga di bulan tanpa anggaran;
- umur aset register, masa sewa, dan masa manfaat biaya dibayar di muka bila ada saldo atau pembayaran (K-62, K-64, K-65);
- untuk pos memo saja (tidak merambat ke laporan): nilai tercatat awal bulan tiap investee, saldo investasi awal bulan, saldo investasi akhir bulan, laba bersih, pendapatan bersih, dan laba usaha.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tujuh investee, dua pinjaman, dua kanal. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Saldo awal: setiap investee punya lembar dan nilai tercatat pembuka lebih dari nol (penyertaan untuk BIAYA dan EKUITAS, nilai wajar untuk NW), dengan nilai tercatat per lembar berbeda dari harga beli dan harga jual yang dipakai. Piutang dividen awal tidak nol di paling sedikit satu investee dan nol di paling sedikit satu investee lain.
3. Jasa manajemen: dasar dan persen jasa tidak nol di kedua kanal setiap bulan dan dasar berubah antarbulan; porsi kena PPN 1 di satu kanal dan di antara 0 dan 1 di kanal lain; hari piutang tidak nol.
4. Biaya jasa pendukung tidak nol setiap bulan; inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07).
5. Akuisisi pada Januari atau Februari, dengan anggaran, harga beli, dan persen biaya transaksi tidak nol, di paling sedikit: satu investee BIAYA, satu EKUITAS, satu NW_LR, dan satu NW_OCI. Biaya transaksi NW_LR dan NW_OCI berbeda nilainya bila jatuh di bulan yang sama. Di bulan tanpa akuisisi harga beli dikosongkan.
6. Pelepasan sebagian (porsi dilepas di antara 0 dan 1) dengan harga jual berbeda dari nilai tercatat per lembar awal bulan di paling sedikit: satu investee EKUITAS, satu NW_LR, dan satu NW_OCI. Pelepasan EKUITAS di luar bursa (porsi bursa kosong) dengan laba (rugi) pelepasan tidak nol; pelepasan NW_LR dan NW_OCI melalui bursa (porsi bursa 1). Paling sedikit satu pelepasan terjadi di bulan yang sama dengan akuisisi pada investee yang sama.
7. Dividen: laba investee dan rasio pembayaran (di antara 0 dan 1) tidak nol di paling sedikit satu investee BIAYA, satu EKUITAS, satu NW_LR, dan satu NW_OCI saham, dan paling sedikit satu di antaranya di bulan yang lembarnya berubah (dibeli atau dilepas) pada investee itu. Laba investee dan rasio pembayaran obligasi dikosongkan. Laba investee negatif hanya di bulan yang rasio pembayarannya kosong.
8. Hari dari tanggal hak ke kas dividen: tidak nol dan lebih kecil dari hari kalender di paling sedikit satu investee; lebih besar dari hari kalender di paling sedikit satu investee yang piutang dividen bulan lalunya nol pada bulan berdividen (supaya batas K-26 butir (a) teruji). Paling sedikit satu investee berpiutang dividen bulan lalu tidak nol pada bulan tanpa dividen.
9. Bagian laba: laba investee tidak nol di kedua investee EKUITAS setiap bulan; laba negatif (bagian rugi) di paling sedikit satu bulan pada salah satunya. Lembar beredar berbeda antarinvestee.
10. Nilai wajar: harga pasar diisi setiap bulan untuk ketiga investee NW dan berubah antarbulan, baik naik maupun turun. Suku bunga obligasi tidak nol; suku bunga saham kosong. Harga pasar kosong untuk BIAYA dan EKUITAS.
11. Penurunan nilai: jumlah terpulihkan diisi di paling sedikit satu bulan pada satu investee EKUITAS atau BIAYA dengan nilai di bawah nilai sebelum penurunan nilai, pada bulan yang nilai sebelum penurunan nilainya berbeda dari nilai akhir bulan lalu (ada bagian laba, dividen EKUITAS, akuisisi, atau pelepasan). Di satu investee lain jumlah terpulihkan diisi di atas nilai sebelum penurunan nilai (hasilnya nol). Bulan dan investee lain kosong (bukan nol).
12. Pinjaman anak: pokok awal tidak nol di kedua pinjaman; pencairan di satu pinjaman dan pelunasan di pinjaman lain, masing-masing di paling sedikit satu bulan; suku acuan dan margin tidak nol; tingkat kerugian kredit tidak nol dan cadangan awal tidak sama dengan pokok awal × tingkat itu di paling sedikit satu pinjaman.
13. Titipan kas: saldo awal, titipan diterima, dan titipan dikembalikan tidak nol di paling sedikit satu bulan masing-masing.
14. PPh final: tarif final bunga dan tarif final saham tidak nol. Saldo awal PPh final boleh nol atau tidak nol; bila tidak nol, tulis di KUNCI.md bahwa saldonya tetap.
15. PPh badan: tarif PPh tidak nol dan penghasilan kena pajak tahun berjalan positif di setiap bulan (supaya koreksi fiskal K-35 terlihat di beban pajak).
16. Porsi pendapatan investasi sebagai usaha pokok: 1 di paling sedikit satu bulan dan pecahan di antara 0 dan 1 yang tidak sama dengan setengah di paling sedikit satu bulan lain.
17. SDM: jumlah orang tidak nol di kelima kelompok. Paling sedikit satu aset register dan satu kontrak sewa bertujuan PABRIK, selain aset bertujuan UMUM. Porsi biaya bersama engine = 1. Upah harian, pekerja harian, pengiriman per unit, dan porsi internal dikosongkan.
18. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk nilai tercatat penyertaan dan nilai wajar, piutang dividen, pokok pinjaman anak dikurangi cadangannya, titipan kas, dan saldo PPh final.
19. Tidak ada lembar dilepas melebihi lembar bulan lalu + lembar dibeli, pelunasan melebihi pokok, atau pengembalian titipan melebihi saldo.
20. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif); perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
