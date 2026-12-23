## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Label registry kebun memakai kata peternakan:
- "ekor" berarti pohon;
- "kandang" berarti hamparan;
- "kg" dan "bobot" berarti m3 kayu dan m3 per pohon;
- "culling" berarti penjarangan;
- "panen" berarti tebang.

Label registry pabrik memakai "unit"; untuk bibit satuannya batang, untuk chip ton kering. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD59.TANAM_POHON | Pohon masuk kohort bulan itu (K-118a) = luas tanam × pohon per ha × (1 + persen sulam), bruto; **tidak** dikurangi bibit mati saat tanam. Hanya blok tanam muda yang berisi. |
| L2.E4.MATI | Pohon mati per kohort (K-119 butir 3) = bibit mati saat tanam + populasi tersedia × persen mati bulanan; **tidak** termasuk pohon dijarangkan dan ditebang. |
| L2.E4.CULL | Pohon dijarangkan per kohort (K-119 butir 4) = populasi tersedia × persen penjarangan; **tidak** termasuk pohon mati. Hanya blok menengah di Februari. |
| L2.E4.PANEN | Pohon ditebang per kohort (K-119 butir 6) = sisa hidup sesudah mati dan penjarangan × porsi tebang; **tidak** dalam m3. |
| L2.E4.POP | Populasi pohon akhir bulan per kohort (K-119 butir 7); termasuk pohon masuk bulan itu; **tidak** termasuk pohon mati, dijarangkan, dan ditebang bulan itu. |
| L2.E4.EKOR_HARI | Pohon-hari terisi per kohort (K-120) = (populasi awal + mutasi bersih × porsi bulan) × hari kalender; **tidak** memakai hari kerja. |
| L2.E4.BOBOT | Volume per pohon (m3) akhir bulan per kohort (K-121); pada bulan ada pohon masuk = volume saat tanam + riap × hari × porsi bulan untuk **seluruh** kohort; **tidak** dirata-ratakan dengan pohon lama. |
| L2.E4.KG_HIDUP | Volume tegakan (m3) akhir bulan per kohort (K-121) = populasi akhir × volume per pohon akhir; **tidak** termasuk m3 ditebang bulan itu. Dasar nilai wajar (K-135a). |
| L2.E4.PANEN_KG | M3 tebang per kohort (K-121) = pohon ditebang × volume per pohon akhir bulan; **sebelum** susut tebang 5% (K-136a). Dasar pungutan hasil hutan (K-17a). |
| L2.E4.UTIL_RATA | Utilisasi rata-rata hamparan (K-123) = jumlah pohon-hari terisi ÷ jumlah kapasitas pohon-hari (dengan hari kosong); **tidak** sama dengan rata-rata utilisasi per hamparan dan tidak terkait utilisasi pabrik. |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan kebun (K-133) = (jam kurang × tarif jam harian + pohon-hari terisi hamparan × tarif borongan hamparan) × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik dan biaya shift, dan **tidak** dibagi porsi bersama. |
| L2.E4.BELI_MASUK | Pembelian bibit per kohort (K-128) = pohon masuk bruto × biaya per bibit pabrik bulan lalu; **tidak** termasuk pupuk dan herbisida, dan tidak lewat persediaan bahan. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG seluruhnya × 0,85 × porsi jam orang kohort; termasuk upah harian kedua engine dan biaya shift yang ada di biaya SDM LANGSUNG; **tidak** termasuk bagian pabrik 0,15. |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, bahan, dan bibit. |
| L2.E4.KEMATIAN_RP | Beban kematian dan penjarangan per kohort (K-135 butir 3) = (pohon mati termasuk bibit mati saat tanam + pohon dijarangkan) × biaya per pohon; **tidak** termasuk biaya pohon ditebang dan **tidak** dikurangi penjualan kayu jarangan. |
| L2.E4.BIO_BIAYA | Saldo aset biologis biaya akumulasi akhir per kohort (K-135 butir 7), termasuk bibit dan biaya dikapitalisasi; **tidak** termasuk penyesuaian nilai wajar dan persediaan kayu. |
| L2.E4.ADJ_LEPAS | Penyesuaian nilai wajar dilepas saat tebang per kohort (K-135a butir 2) = porsi nilai wajar × (m3 tebang × harga wajar × (1 − biaya jual) − biaya tebang); **tidak** termasuk biaya tebang itu sendiri. Masuk persediaan kayu. |
| L2.E4.UBAH_NW | Keuntungan (kerugian) nilai wajar bulan itu per kohort (K-135a butir 4); **tidak** termasuk penyesuaian yang dilepas ke persediaan kayu. Nol untuk blok tanam muda. |
| L2.E4.PDPT_AFKIR | Penjualan kayu jarangan per kohort (K-114) = pohon dijarangkan × volume per pohon akhir × porsi dijual × harga × (1 + skenario harga); **tidak** dikurangi beban penjarangan. |
| L2.E4.JUAL_P | Volume jual kayu bulat (m3, K-136b), semua kanal termasuk ke pabrik sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Harga pokok rata-rata per m3 kayu bulat (K-136b), juga harga transfer ke pabrik; termasuk penyesuaian nilai wajar yang dilepas; **tidak** termasuk beban kematian, susut, dan pungutan hasil hutan. |
| L2.E4.SALDO_HASIL | Saldo persediaan kayu bulat kebun akhir dalam rupiah (K-136b); **tidak** termasuk kayu bulat yang sudah diterima pabrik (persediaan bahan pabrik). |
| L2.E3.VOL_PROD | Volume produksi barang jadi per produk (K-23): batang bibit, ton chip; **tidak** termasuk produk ikutan dan barang dalam proses. |
| L2.E3.INPUT_STASIUN | Satuan masuk per produk per tahap (K-21); nol di tahap yang tidak dilalui; **tidak** sama dengan satuan keluar tahap. |
| L2.E3.SHIFT_AKTIF | Jumlah shift tambahan yang dibuka per tahap (K-22a), bilangan bulat hasil pembulatan ke atas, paling banyak shift cadangan; **tidak** termasuk shift dasar. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap (K-22a) = shift dibuka × biaya dasar per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap pabrik (K-31), paling besar 1, dari utilisasi shift dasar; **tidak** terkait faktor serap kebun. |
| L2.E3.IDLE | Beban kapasitas menganggur pabrik (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik per bahan (K-26), termasuk kayu bulat kebun sendiri pada harga transfer; **tidak** dikurangi eliminasi dan tidak termasuk pembelian kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian pabrik (K-33) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan dan upah borongan kebun. |
| L2.E3.OVH_PRODUK | Overhead per produk pabrik (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, upah langsung, pungutan, dan deplesi jalan. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses, pungutan, dan deplesi jalan. |
| L2.E3.HPP_UNIT | Biaya rata-rata per satuan barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan afkir. Biaya per bibit bulan ini = harga bibit bulan berikut. |
| L2.E3.AFKIR | Beban afkir barang jadi (K-35) = stok awal × persen afkir × biaya per satuan bulan itu; hanya bibit; **tidak** termasuk bibit mati saat tanam di kebun. |
| L2.E3.SALDO_JADI | Saldo barang jadi pabrik akhir per produk (K-35); **tidak** termasuk barang dalam proses dan produk ikutan. |
| L2.E3.PDPT_NETO | Pendapatan neto pabrik per produk dan kanal (K-14), termasuk bibit ke kanal `kebun tanam sendiri`; **tidak** termasuk penjualan produk ikutan dan tidak dikurangi eliminasi. |
| L3.PRD59.PUNGUTAN_BULAN | Beban pungutan hasil hutan bulan itu (K-17a) = tarif × m3 tebang semua kohort sebelum susut; **tidak** termasuk utang pungutan. |
| L3.PRD59.PENY_JALAN | Deplesi jalan hutan bulan itu (K-17b) = (saldo awal + belanja jalan bulan itu) ÷ sisa umur bulan itu (90, 89, 88; termasuk bulan berjalan); **termasuk** satu bulan deplesi atas belanja bulan itu; **tidak** termasuk penyusutan register aset. |
| L2.E3.SALDO_ASET_LAIN | Saldo jalan hutan akhir (K-17b) = awal + belanja − deplesi; **tidak** termasuk aset tetap register dan aset dalam penyelesaian. |
| L2.IF.PDPT_INTERNAL | Penjualan internal yang dieliminasi (K-142) = pendapatan neto kanal `kebun tanam sendiri` (bibit) + pendapatan neto kanal `pabrik chip sendiri` (kayu); **tidak** termasuk penjualan ke pabrik pulp dan pembeli log. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit).
- TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat bruto, sebelum eliminasi (K-142), untuk kedua transfer. Eliminasi mengurangi pendapatan dan beban pokok sama besar, jadi jumlah akun laba rugi tidak terpengaruh.
- Biaya SDM, penyusutan, overhead kedua engine, dan energi dicatat di akunnya menurut sifat. Bagian yang dibebankan ke produk pabrik dan kohort kebun dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP` (saldo kredit), lalu kembali menjadi beban lewat `HPP`, `AFKIR`, `BEBAN_DEPLESI`, atau `SUSUT_PERS` ketika barang terjual, diafkir, mati, dijarangkan, atau susut. Jadi biaya konversi **tidak** lagi tercatat dua kali di TB.
- Hubungan kontrol: jumlah semua akun neraca nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat menurut sifat dan tidak ikut `BIAYA_DISERAP`.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor pabrik (K-10, **termasuk** bibit ke kebun) + kebun (K-111, **termasuk** kayu ke pabrik chip) |
| POTONGAN | E3 + E4 | potongan mutu chip (K-11) + potongan mutu kayu bulat ke pembeli log (K-112) |
| RETUR | E3 + E4 | retur chip (K-13) + retur kayu bulat ke pembeli log (K-112) |
| KLAIM | E3 + E4 | nol pada masukan ini |
| PDPT_SAMPINGAN | E3 + E4 | penjualan kulit kayu dan limbah (K-15) + penjualan kayu jarangan (K-114) |
| JUAL_KHUSUS | E3 (+ E4, nol) | beban olah dan jual produk ikutan (K-15) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan terjual (K-23b) |
| HPP | E3 + E4 | beban pokok bibit dan chip (K-35, termasuk bibit ke kebun) + beban pokok kayu bulat terjual (K-136b, termasuk kayu ke pabrik chip) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, **saldo kredit (ditulis negatif)** = −(biaya konversi pabrik, jumlah kedua produk (K-34: upah langsung + energi proses + overhead per produk) + biaya konversi kebun, jumlah ketiga kohort (K-134: upah langsung + overhead per kohort)). Menurut biaya yang dibebankan bulan itu, bukan menurut penjualan. **Tidak** termasuk bahan, pupuk, bibit, beban kapasitas menganggur, pungutan, dan deplesi jalan; **tidak** dikurangi kredit produk ikutan |
| AFKIR | E3 | afkir bibit di pembibitan (K-35) |
| IDLE | E3 + E4 | beban kapasitas menganggur pabrik (K-31) + kebun (K-131, nol); mencatat ulang biaya yang sudah ada menurut sifat, tanpa akun lawan |
| K3_ROYALTI | E3 | beban pungutan hasil hutan (K-17a) |
| K3_DEPLESI | E3 | deplesi jalan hutan (K-17b) |
| K3_BEBAN_HAK_BAHAN | E3 | pemakaian dan bagian hangus hak ambil-atau-bayar bahan; nol pada masukan ini (K-17). Akun neraca pasangannya, `K3_HAK_BAHAN` (saldo hak, aset), juga nol |
| BEBAN_DEPLESI | E4 | beban kematian dan penjarangan pohon (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan kayu (K-136b) |
| UNTUNG_NW | E4 | keuntungan (kerugian) nilai wajar (K-135a); keuntungan bersaldo kredit |
| ENERGI | E3 | energi proses chip (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 pabrik: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 pabrik (OVH_RT_PABRIK = iuran izin + keamanan) |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 (listrik dan air kebun) dan pool 6 (perlindungan hutan): bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5 (pemeliharaan jalan dan alat), 7 (kamp dan logistik), 8 (inventarisasi dan plot ukur), 9 (asuransi tanaman) |
| VARIANS | E3, E4 | nol pada masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum | upah harian pabrik + biaya shift tambahan pabrik + upah harian dan borongan kebun (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk deplesi jalan hutan |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_ lain, BEBAN_NRV | lapis umum dan E3 | nol pada masukan ini |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di pabrik (E3):** kapasitas input per bulan, jam orang tersedia dan efektif, kebutuhan operator, tahap penentu, satuan keluar dan susut per tahap, harga neto dan margin per produk, bagian variabel beban pokok, cek kapasitas, cek jam orang, cek rendemen, cek massa, cek kredit ikutan, dan cek mutasi persediaan (K-38).

**Memo di kebun (E4):**
- pohon masuk dan keluar kumulatif, deplesi kumulatif, dan persen hidup;
- pertambahan volume dan nilai wajar terukur blok muda (K-135a butir 1);
- kapasitas, utilisasi, dan cek kapasitas per hamparan;
- kebutuhan pekerja bulanan;
- rasio konversi pakan (nol: tidak ada bahan bertanda pakan);
- tanaman belum menghasilkan dan menghasilkan (porsi menghasilkan nol, jadi seluruh aset biologis tercatat sebagai belum menghasilkan);
- bagian variabel beban pokok, harga neto per m3;
- cek bauran, cek alokasi, dan cek mutasi.

**Memo di lapis khusus:**
- volume tebang, volume terjual, m3 per ha tebang, riap tahunan per ha, persen hidup, persen limbah tebang, rendemen chip;
- harga log rata-rata, potongan rata-rata, biaya per m3, margin per m3, nilai wajar saat tebang per m3, biaya tanam per ha, pemeliharaan per m3, upah tebang per m3, pungutan per m3, iuran izin per m3, jalan per m3;
- perubahan nilai wajar (penjumlah ulang K-135a);
- penjumlah ulang FSLI: persediaan bibit, afkir bibit, aset biologis biaya, beban pemeliharaan (nol karena dikapitalisasi penuh), beban kematian, keuntungan nilai wajar, aset biologis total, persediaan kayu kebun dan pabrik, persediaan chip, pungutan dan utangnya, susut kayu, pendapatan dan potongan (lihat catatan di bawah), beban pokok, piutang, jalan dan deplesinya, dan iuran izin;
- klaim asuransi tanaman = persen klaim × beban kematian. Angka ini hanya memo; tidak ada piutang klaim dan tidak ada pendapatan klaim di laporan;
- upah tebang per m3 dan penjumlah ulang upah tebang memakai tarif borongan per pohon-hari **tanpa** indeks upah, ditambah jasa angkut di pabrik, jadi tidak sama dengan upah harian kebun di laporan;
- penjumlah ulang pendapatan, potongan, dan beban pokok FSLI mencampur kanal kebun dan pabrik dalam satu baris; jangan dipakai sebagai pembanding laporan;
- cek transfer bibit dan kayu (kuantitas dan nilai), cek porsi bersama, dan cek luas izin. Semua cek ini nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- pabrik: susut terukur, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya;
- kebun: pemakaian bahan menurut buku besar, biaya kohort menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan menurut rekap;
- lapis khusus: luas peta, nilai penilai, inventarisasi tegakan, laporan hasil tebang, opname kayu, tiket terima chip, pendapatan, pungutan, aset jalan, dan klaim menurut buku.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

Input yang hanya membentuk memo atau cek (tidak memengaruhi laporan): L3.PRD59.LUAS_IZIN (cek luas izin), L3.PRD59.KLAIM_ASURANSI_PCT (memo klaim asuransi tanaman); pembanding aktual lapis khusus (kosong): L3.PRD59.LUAS_PETA_AKT, L3.PRD59.NW_PENILAI_AKT, L3.PRD59.BIO_GL_AKT, L3.PRD59.INVENTARISASI_AKT, L3.PRD59.LHP_AKT, L3.PRD59.OPNAME_KAYU_AKT, L3.PRD59.TIKET_TERIMA_AKT, L3.PRD59.PDPT_GL_AKT, L3.PRD59.PUNGUTAN_GL_AKT, L3.PRD59.ASET_JALAN_AKT, L3.PRD59.KLAIM_AKT.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan catatan baris DIMENSI lapis khusus. Nama dicocokkan tanpa membedakan huruf besar kecil.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `kebun tanam sendiri`, `pabrik pulp dan pembeli chip`, `pabrik chip sendiri`, `pembeli log pihak ketiga` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `kebun tanam sendiri`, `pabrik pulp dan pembeli chip` | kanal pabrik (K-10); yang pertama kanal internal dan wajib persis karena dirujuk rumus volume dan harga bibit |
| kanal `c` | E4 | `pabrik chip sendiri`, `pembeli log pihak ketiga` | kanal kebun (K-110); yang pertama kanal internal; keduanya wajib persis karena dirujuk rumus lapis khusus |
| produk `p` | E3 | `bibit siap tanam`, `chip kayu` | K-10, K-21; wajib persis |
| tahap `s` | E3 | `pembibitan`, `pengolahan log menjadi chip` (**berurutan**); atribut basis upah `BULANAN` untuk pembibitan dan `JAM` untuk pengolahan log | K-20 sampai K-22a, K-33 |
| bahan `m` | E3 | `media tanam dan bahan bibit`, `kayu bulat kebun sendiri`, `jasa angkut dan penimbunan kayu`, `bahan penolong pabrik chip` | K-24 sampai K-27; wajib persis karena dirujuk pengisi lapis khusus |
| ikutan `b` | E3 | `kulit kayu dan limbah` | K-15, K-23a |
| energi `j` | E3 | `listrik dan solar pabrik chip` | K-28 |
| pool `g` | E3 | sepuluh nama pool K-29 (**berurutan**) | porsi variabel diisi per nama |
| kohort `h` | E4 | `blok tanam muda`, `blok tanam menengah`, `blok tanam siap tebang` | K-118 sampai K-122 |
| hamparan `s` | E4 | `hamparan tanam dan pemeliharaan`, `hamparan tebang` | K-118, K-123, K-123a |
| bahan `m` | E4 | `pupuk`, `herbisida dan pestisida` | K-124 sampai K-127; keduanya wajib persis karena dirujuk pengisi harga lapis khusus |
| produk `p` | E4 | `kayu bulat hasil tebang` | K-136a; wajib persis karena dirujuk rumus harga transfer |
| pool `g` | E4 | sembilan nama pool K-129 (**berurutan**) | porsi variabel diisi per nama |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mesin chipper dan konveyor`, `bangunan pembibitan dan pabrik chip`, `alat berat kebun baru` (atribut `L1.11.TUJUAN=PABRIK`; alat berat dibangun Januari–Februari dan siap Februari), `truk pengangkut chip` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `lapangan penimbunan sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD59.BLOK, L3.PRD59.HAMPARAN, L3.PRD59.BAHAN_K, L3.PRD59.PRODUK_K, L3.PRD59.KANAL_K, L3.PRD59.TAHAP, L3.PRD59.PRODUK_M, L3.PRD59.KANAL_M, L3.PRD59.BAHAN_M, L3.PRD59.ENERGI, L3.PRD59.IKUTAN (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap pabrik hanya diisi sebagai atribut anggota `s` E3, dengan teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E3.TIDAK_LEWAT diisi teks persis `YA` per pasangan produk dan tahap (2 sel, K-21). Sel tanpa penanda berarti tahap dilalui.
- Hamparan tiap kohort (L3.PRD59.HAMPARAN_BLOK) diisi teks nama anggota hamparan E4, ejaan persis.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda. Isian diarahkan ke engine tujuannya; misalnya L3.PRD59.DIO_BAHAN_KEBUN berindeks bahan kebun, L3.PRD59.DIO_KAYU_PABRIK berindeks bahan pabrik, dan L2.E3.SELISIH_PAKAI berindeks bahan pabrik sedangkan L2.E4.SELISIH_PAKAI berindeks bahan kebun.
- Beberapa isian diisi langsung di sel engine karena tidak punya pengisi lapis khusus: dasar dan tarif pool tertentu, porsi variabel pool, hari kosong, pekerja harian, selisih pemakaian, bauran hasil, refaksi, shift cadangan dan biayanya, luas per produk, serta biaya jual dan hari stok produk ikutan. Semuanya sudah disebut di baris Input kebijakan yang bersangkutan.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang nol pada baris laporan atau pos rinci:
- populasi awal + pohon masuk tiap kohort tidak nol (biaya per pohon, K-135);
- stok + pembelian setiap bahan, stok + produksi setiap barang jadi, stok + m3 masuk kayu, dan stok + terbentuk produk ikutan tidak nol;
- jumlah basis tiap pool kebun dan pabrik tidak nol, termasuk keluaran kohort untuk pool 8 kebun (hanya blok siap tebang yang berisi);
- jumlah pohon-hari dan jumlah jam mesin tidak nol (bagian mengikuti kegiatan);
- jam tersedia dan jam satu shift tiap tahap tidak nol (utilisasi, shift dibuka);
- sisa hari produksi paling sedikit hari kalender;
- harga transfer kayu dan bibit bila (1 + skenario harga) nol, harga kayu bulat pabrik bila (1 + skenario bahan) nol, volume bibit bila (1 + skenario volume) nol;
- harga bahan bila (1 − refaksi) nol; jam orang per pohon-hari bila pohon per ha kosong.

Beberapa pembagi dijaga ada di memo lapis khusus (luas blok, volume tebang, input chip, volume jual ke pembeli log). Semuanya tidak nol di masukan ini, kecuali m3 tebang per ha blok muda dan menengah, yang bernilai nol karena tidak ada tebang (bukan karena pembagi nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- utilisasi normal pabrik (K-31) dan kebun (K-131);
- sisa umur jalan hutan (K-17b);
- jumlah jam orang semua produk pabrik (K-33) dan semua kohort kebun (K-133);
- jumlah biaya produksi semua produk dan jumlah biaya kohort (pembagi varians, K-36, K-136);
- rendemen tahap pada rute tiap produk (K-21);
- volume produksi tiap produk pabrik (memo bagian variabel beban pokok);
- hari kalender (target stok, barang dalam proses, pemakaian per pohon-hari, jam orang per pohon-hari, utang pungutan);
- jumlah iuran izin dan keamanan pabrik (memo iuran izin per m3 dan penjumlah ulangnya).
