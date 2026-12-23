# LAPORAN P6: tinjauan Fase 5 (peta IDX-IC, 23 spec, engine E9–E12, blok konsesi, lapis umum)

Peninjau: penasihat. Tidak ada berkas di `/home/claude/kerja` atau `/home/claude/alat` yang diubah. Dasar: RANCANG-FASE5.md, PETA-IDX-IC.csv, 23 spec, ATURAN-SPEC.md, spec56.json, BP-SKEMA.md, registry-L1, registry-L2-E3/E5/E6/E7, daftar IFK di bangun_registry.py.

Cara periksa: semua spec dibaca lewat ringkasan terstruktur (halaman, langkah, fsli, ue_tree, fsli_map, tie) dan dipindai mekanis (rujukan langkah, nomor standar, nama terlarang, tipe data). Yang TIDAK saya lakukan: menjalankan validator atau membangun registry; temuan hitung ganda di bagian C dan D adalah hasil penelusuran rumus L1, bukan hasil uji angka.

## 1. Vonis

| Bagian | Vonis | Satu kalimat |
|---|---|---|
| A. Peta cakupan | Layak dengan perbaikan | Pemetaan kode ke paket umumnya benar; yang kurang adalah aturan "siapa pemilik pendapatan" di paket multi-engine, OPS-69 tiga engine tanpa pemilik aset konten, dan 16 paket lama yang tidak terjangkau dari kode mana pun. |
| B. Mutu 23 spec | Layak dengan perbaikan (5 spec tidak layak sebelum diperbaiki: PRD-57, PRD-66, PRD-65, OPS-79, OPS-64) | Semua rujukan PSAK memakai nomor lama; ada hitung ganda cukai, kehilangan air/gas, dan WIP kontrak; beberapa fsli_map kehilangan baris beban utama. Tidak ada nama terlarang. |
| C. Engine E9–E12 dan blok konsesi | Layak dengan perbaikan | Arah rancangan benar, tetapi E9 tidak menutup arus kas (dividen asosiasi), E11 dan E12 pasti menggandakan piutang/utang bila antarmuka lama dipakai apa adanya, dan bunga dikapitalisasi belum punya jalur. |
| D. Tambahan lapis umum | Layak dengan perbaikan | Pajak final, OCI, kurs pinjaman benar di lapis umum; 7 antarmuka belum cukup (kurang minimal 3); OCI_LAIN tanpa lawan neraca akan memecah neraca; garansi dan biaya pengembangan sebaiknya di engine, cukai di blok engine. |

## 2. Temuan lintas bagian (A, C, D, dan B yang berlaku ke banyak spec), urut dari paling parah

Penomoran: T1–T38. Temuan WAJIB per spec ada di §3 dengan nomor B-xx.

### WAJIB

**T1. [C/D] E9 tidak menutup: dividen dari asosiasi (metode EKUITAS) hilang dari arus kas.**
Lokasi: RANCANG §2 E9 dan §3 baris NONKAS_INVESTASI, ARUS_INVESTASI_NETO.
Masalah: mutasi investasi dikurangi dividen EKUITAS, tetapi kas masuknya tidak ada di PDPT_INVESTASI (benar, bukan pendapatan), tidak ada di ARUS_INVESTASI_NETO (hanya akuisisi dan pelepasan), dan NONKAS hanya memuat bagian laba. Hasil: CEK_NERACA selisih sebesar dividen asosiasi setiap kali dividen diterima.
Perbaikan: definisikan NONKAS_INVESTASI = PDPT_INVESTASI − kas yang benar-benar diterima di operasi, atau masukkan dividen asosiasi ke ARUS_INVESTASI_NETO. Tambah CEK engine: ΔINVESTASI = −ARUS_INVESTASI_NETO + NONKAS_INVESTASI + OCI_INVESTASI.

**T2. [C/D] E11 dan E12 pasti menggandakan piutang dan utang bila memakai IF_DASAR_PIUTANG dan IF_BELI seperti engine lama.**
Lokasi: RANCANG §2 E11, E12; L1.14.PIUTANG, L1.14.UTANG_BAHAN, L1.13.PPN_MASUKAN.
Masalah: (a) E11: saat serah terima, liabilitas kontrak dilepas menjadi pendapatan. Kalau pendapatan itu ikut IF_DASAR_PIUTANG, L1 membentuk piutang DSO di atas kas yang sudah diterima. (b) E12 mode AGEN: piutang korporat dan utang pemasok atas nilai BRUTO, sedangkan PDPT_NETO hanya komisi; L1 menghitung piutang dari basis yang salah, dan engine juga mencatat utang pemasok sendiri. (c) IF_BELI menggerakkan dua hal sekaligus (PPN masukan dan utang usaha DPO); engine yang mengelola utang sendiri (kontraktor dan retensi di E11, merchant di E12) tidak bisa memisahkannya.
Perbaikan: tetapkan per engine satu jalur. E11 dan E12 mengekspor IF_DASAR_PIUTANG hanya untuk tagihan yang memang belum dibayar, mengelola utang sendiri di IF_LIAB_OPS_LAIN, dan IF_BELI = NOL. Tambah antarmuka baru DASAR_PPN_MASUKAN (dasar PPN masukan tanpa membentuk utang). L1.14.UM_PELANGGAN harus kosong untuk paket E11.

**T3. [C/D] Bunga pinjaman dikapitalisasi belum punya jalur; kalau diisi di engine saja akan terhitung dua kali.**
Lokasi: E11 (bunga ke persediaan), blok konsesi (masa konstruksi), dipakai juga PRD-77, OPS-76, PRD-57; L1.12.BUNGA dan L1.15.KEUANGAN.
Masalah: L1.12.BUNGA seluruhnya masuk beban keuangan. Engine yang menambah aset sebesar bunga tanpa kredit di laba rugi membuat bunga terbeban dan terkapitalisasi sekaligus.
Perbaikan: aturan tertulis: engine mengekspor IF_BEBAN_KEUANGAN negatif sebesar bunga dikapitalisasi (atau antarmuka baru BUNGA_DIKAPITALISASI), dengan CEK bunga dikapitalisasi tidak melebihi JUMLAH_f(L1.12.BUNGA). Untuk aset tetap engine, bunga tidak boleh ikut dasar PPN masukan (lihat T9).

**T4. [D] OCI_LAIN tanpa lawan neraca memecah neraca.**
Lokasi: RANCANG §3 "OCI (L1.13)".
Masalah: EKUITAS menambah AKUM_OCI, tetapi pengukuran kembali imbalan kerja tidak mengubah L1.9.LIAB_IMBALAN, dan selisih translasi tidak punya aset atau liabilitas lawan di TB satu entitas.
Perbaikan: pengukuran kembali harus menjadi mutasi L1.9.LIAB_IMBALAN. Selisih translasi dihapus dari templat entitas tunggal (hanya muncul di konsolidasi) atau diberi lawan eksplisit. OCI_LINDUNG sudah berpasangan dengan DERIVATIF_NW; beri CEK.

**T5. [D] DASAR_PPH_FINAL satu kunci dengan satu tarif tidak cukup, dan arahnya ke neraca terbalik untuk properti.**
Lokasi: RANCANG §3 baris DASAR_PPH_FINAL dan "Pajak final (L1.13)".
Masalah: (a) tarif final berbeda per jenis penghasilan (pengalihan tanah dan bangunan, sewa tanah dan bangunan, jasa konstruksi, pelayaran, penjualan saham di bursa); satu paket bisa punya dua jenis (PRD-72: jual dan sewa), dan penjumlahan antar-engine menghilangkan tarifnya. (b) Di properti, pajak final disetor atas kas yang diterima (uang muka, cicilan), sedangkan beban diakui saat pendapatan diakui; selisihnya pajak final dibayar di muka (aset), bukan utang.
Perbaikan: engine menghitung sendiri dan mengekspor tiga kunci: PPH_FINAL_BEBAN, PPH_FINAL_SETOR, PDPT_FINAL (dasar koreksi fiskal). L1 menyimpan saldo (bisa aset atau liabilitas) = AWAL + BEBAN − SETOR dengan tanda dibalik bila lebih setor. Paket lama yang kena final (OPS-46 konstruksi, sewa properti OPS-56, pelayaran OPS-38) perlu ditambal dengan nilai nyata, bukan NOL, supaya konsisten.

**T6. [C/D] Penghasilan yang bukan objek PPh badan dari engine belum mengalir ke koreksi fiskal.**
Lokasi: E9 (dividen dalam negeri, bagian laba asosiasi, perubahan nilai wajar belum terealisasi), E11 dan E5 (penghasilan final); L1.13.PPH_YTD.
Masalah: L1.13.KOREKSI adalah ASUMSI dan bukan sel "diisi lapis khusus"; tanpa jalur otomatis, PPh badan paket holding terlalu besar.
Perbaikan: antarmuka baru KOREKSI_FISKAL_ENGINE yang dijumlahkan ke dasar PPH_YTD. Isi E9: minus dividen yang dikecualikan, minus bagian laba, minus perubahan nilai wajar belum terealisasi, plus rugi penurunan nilai. Perlakuan pajak dividen dan nilai wajar harus dikonfirmasi ke konsultan pajak pemilik sebelum dikunci.

**T7. [A/C] Paket multi-engine belum menetapkan engine pemilik pendapatan; risiko pendapatan ganda.**
Lokasi: RANCANG §1 tabel engine: PRD-77 (E3, E10), OPS-78 (E3, E10), OPS-79 (E6, E5), OPS-62 (E6, E5), OPS-69 (E5, E7, E10), OPS-76 (E10, E5).
Masalah: E3 menghitung volume jual × harga, E10 menghitung pelanggan × pemakaian × tarif untuk volume yang sama. Kalau dua-duanya mengekspor IF_PDPT_NETO, pendapatan dua kali. E10 juga tidak bisa menghitung susut jaringan tanpa volume distribusi dari E3 (engine tidak boleh merujuk engine lain).
Perbaikan: tambah kolom "pemilik pendapatan" di tabel §1. Usul: PRD-77 dan OPS-78: E10 pemilik pendapatan ritel, E3 menjual ke E10 lewat PORSI_INTERNAL; E10 diberi masukan "biaya pasokan per unit dari engine lain" dan "volume terdistribusi". OPS-79 dan OPS-62: E5 pemilik pendapatan, E6 hanya biaya (harga nol). CEK silang volume E3 lawan E10 ditaruh di lapis 3.

**T8. [C] Blok konsesi: pendapatan konstruksi nonkas dan beban konstruksi akan terhitung ganda bila tidak diatur persis.**
Lokasi: RANCANG §2 blok konsesi; IF_CAPEX_LAIN, IF_HPP, IF_BELI, IF_OVH_TUNAI.
Masalah: model ASET_TAKBERWUJUD: aset bertambah sebesar pendapatan konstruksi (biaya + margin), bukan sebesar kas. Kalau biaya konstruksi masuk HPP dan juga CAPEX_LAIN sebagai kas, kas keluar dua kali; kalau biaya juga lewat IF_BELI atau OVH_TUNAI, PPN masukan dan utang dua kali.
Perbaikan: tulis jurnalnya di rancangan. Mode TAKBERWUJUD: IF_CAPEX_LAIN = pendapatan konstruksi; biaya konstruksi di IF_HPP saja; tidak lewat IF_BELI. Mode ASET_KEUANGAN: piutang konsesi di IF_ASET_OPS_LAIN dengan mutasi awal + pendapatan konstruksi + bunga efektif − penerimaan, dan TIDAK ikut IF_DASAR_PIUTANG. Tambah mode CAMPURAN (jaminan minimum), liabilitas konsesi (pembayaran tetap ke pemberi konsesi pada nilai kini, dengan akresi), dan CEK saldo hak konsesi nol di akhir masa.

**T9. [D] IF_CAPEX_LAIN ikut dasar PPN masukan; kapitalisasi internal (bunga, gaji, margin konstruksi) akan dikenai PPN masukan semu.**
Lokasi: L1.13.PPN_MASUKAN (memuat L2.IF.CAPEX_LAIN).
Masalah: tiga pemakaian baru CAPEX_LAIN (konsesi, biaya pengembangan, bunga) bukan pembelian ber-PPN.
Perbaikan: engine mengekspor porsi CAPEX_LAIN ber-PPN lewat DASAR_PPN_MASUKAN (antarmuka di T2) dan L1 berhenti memakai CAPEX_LAIN langsung sebagai dasar PPN.

**T10. [D] Biaya pengembangan dikapitalisasi lewat register L1.11 menggandakan biaya SDM.**
Lokasi: RANCANG §3 butir terakhir; L1.9.BIAYA_SDM, L1.11.CAPEX.
Masalah: gaji pengembang sudah menjadi beban lewat L1.9 (ke engine lewat SDM_DISERAP atau ke L1.10). L1.11.CAPEX adalah pembayaran kas baru; tidak ada baris kontra yang mengurangi beban SDM. L1.11 juga tidak punya kelas takberwujud.
Perbaikan: taruh di engine, meniru L2.E4.PORSI_KAPITAL: porsi pool SDM yang dikapitalisasi keluar dari HPP ke aset engine (IF_ASET_TETAP_LAIN, amortisasi di IF_PENY_LAIN). Berlaku untuk OPS-74, OPS-73, OPS-63, PRD-71, PRD-60, PRD-61 (perkakas tetap di L1.11 karena dibeli).

**T11. [D] Cukai sebagai "bahan engine" lewat IF_BELI salah arah ke PPN dan utang.**
Lokasi: RANCANG §3 "Cukai"; PRD-65, PRD-66.
Masalah: pita lewat BELI_RP masuk IF_BELI, lalu L1 mengenakan PPN masukan dan DPO_BAHAN atas cukai; utang cukai tidak punya akun sendiri; SKEN_BAHAN ikut menggeser tarif cukai. Alternatif blok L1.13 juga lemah: L1 tidak melihat volume produksi maupun cukai yang melekat di barang jadi.
Keputusan yang saya sarankan: **blok engine "pungutan per unit" (bukan bahan, bukan L1.13)**, dicetak sama ke E2 dan E3 oleh alat tambal. Isi: tarif per produk, pita ditebus, saldo pita, cukai melekat masuk biaya produk (ikut SALDO_JADI lalu HPP), utang cukai dengan hari tunda, pajak rokok sebagai persen cukai. Ekspor: saldo pita ke IF_SALDO_PERSEDIAAN, utang ke IF_LIAB_OPS_LAIN, beban ke IF_HPP; **tidak** lewat IF_BELI. Dua mode pemicu: saat tebus pita, dan saat barang keluar pabrik (untuk pelunasan dengan pembayaran). Preseden sudah ada: L2.E3.BEBAN_ROYALTI dan SALDO_UTANG_ROYALTI. PPN hasil tembakau memakai dasar harga jual eceran, jadi engine harus mengekspor IF_DASAR_PPN sendiri untuk produk itu.

**T12. [B, semua spec] Semua rujukan standar memakai nomor lama; satu salah arti.**
Lokasi: summary.sumber di 12 spec; connections OPS-64.
Masalah dan perbaikan (nomor berlaku sejak 1 Januari 2024):

| Tertulis | Seharusnya | Spec |
|---|---|---|
| PSAK 72 (pendapatan) | PSAK 115 | PRD-57, OPS-58, PRD-59, PRD-77, OPS-78, OPS-75, OPS-69, OPS-70, OPS-73, OPS-74, OPS-76 |
| PSAK 73 (sewa) | PSAK 116 | PRD-77, OPS-76 |
| PSAK 71 (instrumen keuangan) | PSAK 109 | OPS-70, OPS-74, OPS-76, OPS-64 |
| PSAK 16 (aset tetap) | PSAK 216 | PRD-57, OPS-58, PRD-77, OPS-78 |
| PSAK 57 (provisi) | PSAK 237 | PRD-57, PRD-77, OPS-78, OPS-75, OPS-76 |
| PSAK 64 (eksplorasi) | PSAK 106 | PRD-57 |
| PSAK 19 (takberwujud) | PSAK 238 | OPS-69, OPS-73, OPS-74 |
| PSAK 14 (persediaan) | PSAK 202 | PRD-59, OPS-69 |
| PSAK 69 (agrikultur) | PSAK 241 | PRD-59 |
| PSAK 53 (pembayaran berbasis saham) | PSAK 102 | OPS-73 |
| PSAK 65, 15 (konsolidasi, asosiasi) | PSAK 110, PSAK 228 (tambah PSAK 227 laporan tersendiri) | OPS-64 |
| ISAK 16 (konsesi jasa) | **ISAK 112** | OPS-75 |
| **PSAK 111 (biaya pinjaman)** | **PSAK 223**. PSAK 111 adalah pengaturan bersama | OPS-75 |

Catatan untuk kartu tugas: konsesi jasa adalah **ISAK 112**, bukan ISAK 116. ISAK 116 adalah lindung nilai investasi neto dalam kegiatan usaha luar negeri. Hibah pemerintah PSAK 220 benar. Sumber: daftar "Perubahan Penomoran PSAK ISAK dalam SAK Indonesia" IAI (https://web.iaiglobal.or.id/assets/files/file_publikasi/Perubahan_Penomoran_PSAK_ISAK_dalam_SAK_Indonesia.pdf); pemetaan nomor lama ke baru selain ISAK 112, ISAK 116, dan PSAK 220 dari pengetahuan saya, belum saya cocokkan satu per satu ke dokumen itu. spec56.json sendiri masih memuat satu "PSAK 72".

**T13. [B, 6 spec] ue_tree tidak menutup ke laba kotor karena akarnya laba usaha atau laba sebelum pajak.**
Lokasi: OPS-69, OPS-70, OPS-73, OPS-74, OPS-76 (akar "Laba usaha"), OPS-79 ("Laba usaha", memuat bunga), OPS-64 ("Laba sebelum pajak", memuat pajak).
Masalah: L1.15.LABA_KOTOR = PENDAPATAN − HPP. Spec tidak menetapkan biaya mana yang masuk IF_HPP dan mana ke L1.8 atau L1.10; pembangun registry akan menebak.
Perbaikan: akar tiap pohon = laba kotor dengan batas tertulis (contoh OPS-76: HPP = biaya situs, interkoneksi, penyusutan dan amortisasi jaringan, hak frekuensi; di luar HPP = akuisisi pelanggan, pemasaran). Simpul di bawah laba kotor (bunga, pajak, kurs, modal kerja, CAC) diberi induk terpisah atau ditandai memo. OPS-64: akar = pendapatan investasi neto sebelum biaya pendanaan.

**T14. [B, 5 spec] Format batch digital menyimpang dari spec56.**
Lokasi: OPS-69, OPS-70, OPS-73, OPS-74, OPS-76.
Masalah: `steps` di simpul ue_tree bertipe list (spec56: string atau null); `parent` akar berupa string kosong (spec56: null); baris fsli_map menggabung pos neraca dan laba rugi dengan `lk` "P&L / BS" (aturan: satu baris satu pos, lk P&L atau BS). Akar PRD-61 juga memakai string kosong. Akar PRD-60, PRD-65, PRD-66, PRD-71, PRD-72 tanpa `fsli` dan `steps` kosong.
Perbaikan: samakan tipe; pecah baris gabungan (OPS-69: 3 baris, OPS-73: 2, OPS-74: 3, OPS-76: 6, OPS-70: 1); isi akar dengan fsli "Laba kotor".

**T15. [A/B] Peta dan spec tidak sinkron dengan keputusan rancangan.**
Lokasi: PETA-IDX-IC.csv; spec PRD-57, OPS-79, OPS-78.
Masalah: (a) PRD-57 masih berjudul dan berisi hulu + kilang (PR-E4, PR-E5, 5 simpul kilang, 5 baris fsli); (b) OPS-79 hanya maskapai, padahal K121 kapal penumpang dan K131 kereta sudah dipetakan ke sana; (c) rancangan memindahkan pipa transmisi dan terminal tangki (A112) ke OPS-78, tetapi CSV hanya punya baris A112 → OPS-42 dan spec OPS-78 tidak punya varian transmisi atau terminal; (d) nama OPS-79 di CSV berbeda antar baris (K111 "Maskapai penerbangan"); 13 baris BARU tanpa nama paket.
Perbaikan: lihat B-01, B-40, B-13; tambah baris kedua A112 di CSV; seragamkan nama.

### SEBAIKNYA

**T16. [A] OPS-69 tiga engine: pecah, dan tetapkan pemilik aset konten.**
Masalah: biaya inti ketiga varian adalah pustaka konten (kapitalisasi, amortisasi menurut pola tayang atau pendapatan, penurunan nilai). Tidak satu pun dari E5, E7, E10 memilikinya; E7 mengakui pendapatan menurut progres, bukan lisensi.
Usul: OPS-69 = E5 (slot iklan dan blok "pustaka konten" sebagai aset kelolaan engine) + E10 (langganan, untuk E613). E7 hanya bila ada produksi pesanan pihak ketiga; jadikan opsional, bukan bawaan. Bioskop (bagian E621) petakan ke OPS-55 yang sudah ada (E5).

**T17. [A] Paket yang sebaiknya ganti atau kurang engine.**
- PRD-77: pembangkit swasta dengan perjanjian jual beli jangka panjang butuh pendapatan kapasitas dan model aset keuangan atau sewa. Usul E3 + E5 (dengan blok konsesi); E10 hanya untuk varian ritel.
- OPS-68: E12 saja tidak memuat fee berbasis jam kreatif; usul E12 + E8. Pemilik media luar ruang (titik reklame × okupansi × tarif) adalah E5; petakan ke OPS-69 sebagai varian pemilik inventori iklan.
- PRD-60: cukup E7 sebagai bawaan; E2 opsional untuk produk serial dan suku cadang.
- PRD-57 dengan E3: bisa, karena E3 sudah punya aset kelolaan, deplesi, provisi, dan royalti, tetapi semuanya ASUMSI skalar. Lapis 3 PRD-57 wajib mengisi cadangan, kurva penurunan, tarif unit produksi, dan hak kontraktor; kalau tidak, E3 hanya jadi cangkang.
- OPS-78 gas: yield hampir satu; E3 dipakai hanya untuk kehilangan dan biaya olah. Diterima, dengan aturan T7.

**T18. [A] Enam belas paket lama tidak terjangkau dari kode IDX-IC mana pun.**
Daftar: OPS-27, OPS-36, OPS-37, OPS-38, OPS-40, OPS-54, OPS-56, PRD-01, PRD-03, PRD-05, PRD-07, PRD-08, PRD-10, PRD-11, PRD-13, PRD-47.
Masalah: peta satu kode satu paket, padahal kode IDX-IC menggolongkan sektor, bukan model usaha.
Perbaikan: tambah kolom `paket_alternatif`. Minimal: K211 → OPS-37, OPS-38, OPS-40; H111 → OPS-56; I121 dan I221 → OPS-36; D231 → PRD-07, PRD-08; D232 → PRD-10; D222 → PRD-03, PRD-05, PRD-11; B121 → PRD-47; C224 → OPS-54; C222 → OPS-53 (bagian jasa sarana); B112 → PRD-18 (formulasi pestisida dan pupuk campuran); E621 → OPS-55 (bioskop); K121 → OPS-38.

**T19. [C] Blok konsesi hanya ada di E5, padahal dibutuhkan paket ber-engine lain.**
Lokasi: RANCANG §2. Pengguna: OPS-75, PRD-77 (pembangkit swasta), OPS-78 (air curah BOT), OPS-62 (pengolahan limbah BOT), OPS-43 (pelabuhan, paket lama).
Usul: jadikan engine kecil tersendiri (aset konsesi, provisi, konstruksi) yang bisa ditambahkan ke paket mana pun; amortisasi menurut lalu lintas membaca L2.IF.VOL_JUAL, jadi tidak melanggar aturan rujukan. Kalau tetap di E5, paket-paket di atas harus memuat E5.

**T20. [C] E9: isi minimum yang kurang.**
(a) Pinjaman ke anak masuk IF_INVESTASI dan arusnya ke ARUS_INVESTASI_NETO, bukan IF_ASET_OPS_LAIN (kalau di modal kerja, arus kas operasi terdistorsi). (b) Bunga pinjaman ke anak dan obligasi berpotensi ganda dengan L1.15.PDPT_BUNGA; tetapkan L1.15.PDPT_BUNGA hanya bunga bank. (c) Jasa manajemen ke anak lewat IF_PDPT_NETO (kena PPN, punya DSO), bukan PDPT_INVESTASI. (d) Pelepasan NW_OCI: laba ke OCI dan perlu baris pindah AKUM_OCI ke SALDO_LABA; tanpa itu saldo OCI menggantung. (e) Mutasi dalam unit (lembar × harga) untuk NW, supaya kontrak engine "unit dan Rp" terpenuhi. (f) CEK metode: penurunan nilai hanya untuk BIAYA dan EKUITAS, nilai wajar hanya untuk NW. (g) Piutang dividen (tanggal hak lawan tanggal kas). (h) Pengecualian entitas investasi (anak diukur NW_LR) untuk G512. (i) "Kapasitas dan cek" untuk holding: batas pendanaan (kas tersedia dan plafon), bukan kapasitas fisik.

**T21. [C] E10: hitung ganda dan isi minimum.**
(a) Komisi dikapitalisasi lawan L1.8.KOMISI (PDPT_NETO × KOMISI_PCT): kanal E10 harus KOMISI_PCT nol, amortisasi keluar lewat IF_BEBAN_JUAL_ENGINE. (b) PASCABAYAR: IF_DASAR_PIUTANG hanya tagihan terbit; belum ditagih di IF_ASET_OPS_LAIN; PRABAYAR dasar piutang nol dan IF_DASAR_PPN atas kas diterima (seperti L2.E5.TERIMA_MUKA). (c) Perangkat pelanggan: pilih engine atau L1.11, jangan dua. (d) Belum ada: persediaan perangkat dan HPP perangkat untuk bundel, aset kontrak bundel, pendapatan aktivasi ditangguhkan, kedaluwarsa saldo prabayar, kapasitas jaringan dan ceknya, pungutan atas pendapatan (kontribusi regulator). (e) Subsidi atau kompensasi: lebih sederhana sebagai kanal "pemerintah" dengan DSO dan porsi PPN sendiri daripada aset khusus.

**T22. [C] E11: isi minimum yang kurang.**
(a) Komponen pendanaan signifikan atas uang muka pembeli lebih dari satu tahun (beban bunga, menambah liabilitas kontrak). (b) IF_DASAR_PPN atas kas diterima, bukan atas pendapatan. (c) Bank tanah dibeli tanpa PPN dan dengan BPHTB; jangan lewat IF_BELI (lihat T2). (d) Utang retensi dan uang muka kontraktor. (e) Mode sepanjang waktu: tanpa kapitalisasi bunga atas unit yang sudah terjual; aset kontrak. (f) Uang hangus pembatalan dan refund. (g) Dana KPR yang ditahan bank sampai sertifikat terbit (kas dibatasi). (h) Unit jadi belum terjual dan uji nilai realisasi neto. (i) Aset untuk disewakan dibangun langsung di E5 (CAPEX_PROPERTI); pindah dari persediaan E11 ke E5 tidak didukung aturan antar-engine, nyatakan sebagai batas.

**T23. [C] E12: isi minimum yang kurang.**
(a) Mutasi dana titipan tertulis: awal + terima − setor ke pemasok − refund − komisi dipotong; CEK KAS_DIBATASI lawan dana titipan + utang merchant. (b) Mode tanpa rekening penampung (agen perjalanan biasa): dana mengambang tetap kas biasa. (c) Promo: aturan PSAK 115 adalah "imbalan yang dibayarkan kepada pelanggan"; untuk AGEN, pelanggan adalah merchant, jadi perlu atribut siapa pelanggan menurut kontrak, dan batas pendapatan negatif (kelebihan ke beban pemasaran). (d) Poin loyalitas, saldo dompet, kerugian penipuan dan chargeback, pajak dipungut dari merchant (liabilitas pungutan). (e) Mode PRINSIPAL butuh mutasi persediaan blok (kuota hangus) untuk OPS-67 yang hanya E12. (f) Tumpang tindih dengan L1.14.TALANGAN; tetapkan satu.

**T24. [D] KAS_DIBATASI perlu klasifikasi arus.**
Masalah: arah ke AK_OPERASI benar untuk dana titipan E12. Kas dibatasi jenis lain bukan operasi: rekening cadangan pembayaran utang, jaminan reklamasi dan penutupan (OPS-62), dana pemulihan lokasi (PRD-57), dana KPR ditahan.
Perbaikan: atribut klasifikasi (OPERASI, INVESTASI, PENDANAAN), atau KAS_DIBATASI khusus titipan dan satu baris L1 "kas dibatasi lain" berarus investasi. L1.12.KAS_MIN dan REVOLVER sudah otomatis mengecualikannya; pertahankan.

**T25. [D] Selisih kurs: perlu aturan pasangan per pos.**
Masalah: REVAL_PINJAMAN nonkas (ditambah balik) benar. Selisih kurs kas valas TIDAK boleh ditambah balik (mengubah kas). Pos moneter lain "memo" berarti tidak diakui; untuk maskapai dan migas, liabilitas sewa valas dan utang usaha valas adalah eksposur terbesar.
Perbaikan: tambahkan REVAL untuk L1.12.LIAB_SEWA[l]; untuk piutang dan utang valas masukkan ke saldo modal kerja (otomatis berpasangan lewat ΔMK); tulis aturan tambah-balik per pos. Paket bermata uang fungsional USD (migas hulu, pengeboran, maskapai): nyatakan batas templat Rp.

**T26. [D] Garansi lewat L1.12.PROVISI tidak tepat.**
Masalah: L1.12.PROVISI_BEBAN adalah ASUMSI skalar dan mendarat di "lain-lain" (L1.15.LAIN), bukan HPP atau beban jual; satu saldo mencampur semua provisi. E7 sudah punya garansi sendiri (GARANSI_PCT, PROVISI_PEML).
Perbaikan: garansi di engine (E2, E7, E11) dengan dasar unit atau pendapatan, beban ke IF_HPP, saldo ke IF_LIAB_OPS_LAIN. Kalau ingin di L1, L1.12.PROVISI harus berdimensi jenis dengan atribut dasar dan tujuan beban.

**T27. [D] PDPT_INVESTASI "di atas EBIT" hanya benar untuk holding.**
Perbaikan: untuk paket non-holding yang punya asosiasi, bagian laba di bawah laba usaha. Beri atribut posisi atau dua kunci (usaha dan non-usaha). E9 sebaiknya bisa ditambahkan ke paket mana pun sebagai engine pelengkap dengan PORSI_BERSAMA nol.

**T28. [B] Cek tie yang identitas atau hampir identitas.**
| Spec | Tie | Mengapa | Ganti dengan |
|---|---|---|---|
| PRD-77 | #2 heat rate × kWh = bahan bakar | heat rate didefinisikan dari bahan bakar ÷ kWh | heat rate uji kinerja atau kontrak × kWh lawan kartu stok dan meter alir |
| PRD-77 | #4 susut = masuk − terjual | definisi susut | susut teknis hitung beban lawan susut terukur per penyulang |
| OPS-78 | #1 masuk = terjual + kehilangan | kehilangan adalah sisa | volume tagihan pemasok lawan meter intake sendiri |
| PRD-59 | #5 rekonsiliasi nilai wajar | perubahan nilai wajar adalah angka penutup | volume tegakan model (luas × riap × umur) lawan hasil inventarisasi; nilai wajar lawan laporan penilai |
| PRD-72 | #4 Σ alokasi = biaya proyek | alokasi habis menurut rumus | unit serah terima model lawan register berita acara; KPR cair lawan rekening koran |
| OPS-79 | #1 terjual = terbang + di muka | saldo di muka didefinisikan dari selisih, tanpa refund dan kedaluwarsa | pendapatan penumpang model lawan GL; BBM model lawan tagihan pemasok |
| OPS-64 | #2 investasi lawan kertas kerja ekuitas | GL dibukukan dari kertas kerja itu | ekuitas investee × persen kepemilikan (laporan investee) lawan nilai tercatat |
Lemah tetapi masih sah (sub-ledger lawan GL "harus 0 setelah jurnal"): OPS-62 #3, OPS-63 #2 dan #4, OPS-79 #4, OPS-67 #4 dan #5, OPS-68 #4. OPS-63 dan OPS-79 tinggal dua pembanding kuat; tambah satu (lihat B-33, B-42).

**T29. [B] Langkah bernilai uang tanpa fsli (di luar yang sudah masuk §3).**
PRD-57 PR-E7.5 (penyesuaian provisi ke aset); OPS-78 OP-E7.5; PRD-77 PR-E7.5; OPS-64 OP-E2.6 dan OP-E7.5 (kas akuisisi dan divestasi); PRD-65 PR-E6.1 dan PRD-66 PR-E6.1 (bayar pita); PRD-66 PR-E1.3 (bayar pemasok); PRD-61 PR-E8.5 dan PRD-71 PR-E8.4 (penurunan nilai); PRD-72 PR-E1.4 (biaya izin), PR-E3.3 (terima uang muka), PR-E8.3 (iuran pengelolaan); PRD-60 PR-E7.1 (tagihan tonggak); OPS-69 OP-E4.7. Langkah OPS-69 OP-E1.3 memberi fsli "komitmen di luar neraca"; itu bukan pos, hapus fsli-nya.

### CATATAN

**T30.** Tidak ada nama terlarang, kode emiten, nama perusahaan, merek, atau kota di 23 spec (pindai larangan.txt ditambah daftar kota dan merek umum; satu-satunya kena adalah kata umum "Tiket"). "Komdigi", "BI", "DJP" adalah regulator, boleh.
**T31.** Jumlah minimum terpenuhi di semua spec (6–8 halaman, 5–7 langkah, ≥12 simpul, ≥10 baris, ≥3 tie); tidak ada rujukan langkah rusak. Empat langkah ber-fsli tidak masuk fsli_map: OPS-69 OP-E1.3 dan OP-E7.5, OPS-70 OP-E5.3, OPS-76 OP-E8.3.
**T32.** Dokumen tidak sepakat jumlah antarmuka: BP-SKEMA menulis 23 dan 13, RANCANG menulis 25, IFK memuat 25. Dengan usulan ini menjadi 32 ditambah yang saya sarankan (DASAR_PPN_MASUKAN, KOREKSI_FISKAL_ENGINE, pecahan pajak final).
**T33.** L1.18 hanya memuat alokasi biaya bersama; kalimat "konsolidasi tetap di L1.18" di E9 menjanjikan lebih dari yang ada. Tulis terus terang: templat ini TB entitas; eliminasi di luar.
**T34.** Urutan saji pajak final (setelah laba sebelum pajak) dapat diterima selama L1.15.LSP yang dipakai PPH_YTD tetap sebelum pajak final dan pendapatan final dikoreksi.
**T35.** PPN khusus yang akan muncul di lapis 3: hasil tembakau (dasar harga eceran), listrik dan air (sebagian dibebaskan), tiket internasional, agen perjalanan (dasar tertentu), rumah sederhana. L1.13.PORSI_KENA_PPN[c] cukup untuk porsi, tidak untuk dasar yang berbeda.
**T36.** Kompensasi berbasis saham (OPS-73 menyebut PSAK 53/102) tidak punya langkah, fsli, maupun baris L1 (beban nonkas berlawanan ekuitas). Putuskan masuk atau tidak.
**T37.** Derivatif: tetapkan DERIVATIF_NW masuk aset atau liabilitas di luar modal kerja, dan klasifikasi kas penyelesaian.
**T38.** Subsidi dan kompensasi tarif listrik (PRD-77) praktis hanya untuk badan usaha penugasan; biarkan sebagai varian, bukan inti.

## 3. Bagian B: temuan WAJIB per spec, per batch kuli

### Batch energi

**PRD-57 migas hulu**
- B-01. Buang kilang: hapus PR-E4, PR-E5, simpul cr, oc, yl, ut, ls, ta, dan 5 baris fsli kilang; pindah ke PRD-80. Ganti judul, file_code, slug. Setelah dibuang tinggal 5 halaman; tambah minimal 2: (i) gas: perjanjian jual beli gas, ambil-atau-bayar dan gas susulan, LNG; (ii) operasi bersama: hak partisipasi, cash call, tagihan ke mitra, piutang dan utang mitra (PSAK 111).
- B-02. PR-E6.3 dan simpul `sh`: rumus hak kontraktor salah. "1 − porsi pemerintah − pemulihan biaya yang bukan hak" membalik arti: pemulihan biaya adalah bagian hak kontraktor. Tulis: hak kontraktor = pemulihan biaya + bagian ekuitas kontraktor − kewajiban pasar domestik (skema cost recovery), atau bagian menurut gross split.
- B-03. PR-E6.3 fsli "Beban royalti dan pungutan": pada kontrak bagi hasil, porsi pemerintah bukan beban; pendapatan sudah neto hak. Baris ini menggandakan pengurang. Batasi untuk rezim non-bagi-hasil, atau ganti dengan penyesuaian harga kewajiban pasar domestik.
- B-04. ue_tree mencampur Rp/boe (hulu) dan Rp/barel olah (kilang) di bawah satu simpul biaya; selesai dengan B-01. Tambah simpul beban eksplorasi (sumur kering) sebagai memo di luar laba kotor.
- SEBAIKNYA: PR-E2.6 "sumur gagal dihapus" tanpa fsli beban; deplesi atas cadangan terbukti dikembangkan untuk biaya sumur; "persediaan underlifting" lebih tepat aset lain atau piutang; dana pemulihan lokasi sebagai kas dibatasi; penurunan nilai aset migas.

**OPS-58 jasa pengeboran**
- B-05. Penyusutan rig tidak ada: tidak ada langkah, simpul, maupun baris fsli, padahal biaya terbesar. Simpul `c` = crew + perawatan + bahan + subkon tidak menutup ke laba kotor. Tambah langkah di OP-E5, simpul, dan baris "Beban pokok – penyusutan rig"; tambah asuransi rig.
- B-06. OP-E5.2 perawatan besar dan sertifikasi ulang "dikapitalisasi" tanpa fsli aset dan tanpa amortisasinya.
- SEBAIKNYA: OP-E6.4 "Pendapatan ditangguhkan – sengketa" salah jenis (tagihan disengketakan adalah pembatas pendapatan, bukan liabilitas, kecuali kas sudah diterima); OP-E4.5 "beban penurunan pendapatan" seharusnya pengurang pendapatan; cara_baca menyebut "E6 kontrak berjalan" padahal E6 adalah armada; biaya mobilisasi ditangguhkan belum ada di E5 (E5 hanya punya insentif dan terima di muka).

**PRD-59 hutan tanaman industri**
- B-07. ue_tree tidak menutup: beban pokok = nilai wajar saat panen + tebang-angkut + olah + pungutan, tetapi beban pemeliharaan (PR-E3.2) dan pembibitan (PR-E2.2) juga dibebankan ke laba rugi dan tidak ada di pohon. Pilih satu kebijakan dan tulis: biaya pemeliharaan dikapitalisasi ke aset biologis (terserap di perubahan nilai wajar), atau dibebankan dan masuk pohon. Simpul `ar` (perubahan nilai wajar) jangan di bawah margin kas; jadikan akar memo.
- B-08. PR-E2.2 biaya pembibitan langsung "Beban pokok – pembibitan": seharusnya ke persediaan bibit lalu aset biologis saat ditanam.
- B-09. Tie #5 identitas (lihat T28).
- SEBAIKNYA: jalan dan prasarana hutan (aset, amortisasi), iuran izin pemanfaatan hutan, kemitraan.

**PRD-77 utilitas listrik**
- B-10. Model akuntansi pembangkit swasta tidak punya halaman: hanya disebut di catatan. Tambah varian dan langkah: komponen tarif (pemulihan modal, operasi tetap, bahan bakar, operasi variabel), penetapan model (aset tetap, sewa PSAK 116, atau konsesi jasa ISAK 112), piutang sewa pembiayaan atau aset keuangan konsesi dengan pendapatan bunga efektif, masa konstruksi dan tanggal operasi komersial. Baris fsli baru: aset keuangan konsesi atau piutang sewa pembiayaan, pendapatan keuangan.
- B-11. Tie #2 dan #4 identitas (T28).
- SEBAIKNYA: varian panas bumi (eksplorasi dan sumur uap, PSAK 106); PR-E2.5 potongan harga bahan bakar mengurangi nilai persediaan, bukan langsung beban pokok; rekening cadangan utang; simpul susut bahan bakar.

**OPS-78 utilitas gas dan air**
- B-12. Hitung ganda biaya: OP-E4.5 "Beban pokok – kehilangan air dan gas = volume hilang × biaya per unit" dan OP-E3.5 "produk off-spec" dibukukan di atas biaya pasokan dan olah yang sudah penuh dibebankan (OP-E2.2, OP-E3.2); OP-E3.6 "Beban pokok pendapatan" total juga mengulang komponennya. Kehilangan menaikkan biaya per unit, bukan beban tambahan. Jadikan ketiganya memo (ue) tanpa fsli, atau reklasifikasi yang jelas bukan tambahan.
- B-13. Varian yang dijanjikan rancangan tidak ada: transmisi gas (biaya angkut per volume, kirim-atau-bayar) dan terminal tangki (sewa kapasitas, biaya lewat). Tambah satu halaman dan baris fsli pendapatan transmisi dan penyimpanan.
- B-14. Tie #1 identitas (T28).
- SEBAIKNYA: varian air curah dengan perjanjian BOT (ISAK 112); simpul retribusi sumber daya belum ada di pohon; OP-E1.4 piutang kompensasi hanya bila hak kontraktual ada.

**OPS-75 konsesi tol, rel, bandara**
- B-15. Model aset keuangan tidak punya mekanik: tidak ada langkah maupun fsli untuk pendapatan bunga efektif atas aset keuangan konsesi dan penerimaan pembayaran ketersediaan yang mengurangi piutang, padahal varian "pembayaran ketersediaan" dicantumkan. Tambah di OP-E6 atau OP-E7 dan di fsli_map.
- B-16. Rujukan standar salah (T12): ISAK 16 → ISAK 112; PSAK 111 bukan biaya pinjaman (PSAK 223).
- SEBAIKNYA: OP-E5.3 provisi "estimasi ÷ siklus" tanpa nilai kini dan akresi (tambah "Beban keuangan – akresi provisi"); OP-E7.6 saldo uang elektronik pengguna bukan liabilitas operator tol (milik penerbit), sisakan tiket dan langganan; dana talangan pengadaan tanah (petakan ke L1.14.TALANGAN); "Beban usaha – gaji, energi, operasi" dimasukkan simpul biaya pokok, samakan klasifikasinya.

### Batch manufaktur dan properti

**PRD-60 kedirgantaraan dan pertahanan**
- B-17. WIP ganda: kontrak diakui sepanjang waktu (cost-to-cost), tetapi biaya juga ditahan di "Persediaan barang dalam proses per kontrak" (PR-E3.6, PR-E4.6, simpul `cogs` ber-fsli persediaan) sambil mengakui aset kontrak. Untuk kontrak sepanjang waktu, biaya terjadi langsung menjadi beban pokok kontrak; BDP hanya untuk produk titik-waktu dan material belum terpasang.
- B-18. fsli_map tidak punya beban pokok kontrak utama (bahan, upah, overhead); hanya "subkontrak dan jasa uji". Tambah.
- SEBAIKNYA: denda keterlambatan adalah pengurang pendapatan (imbalan variabel), bukan provisi; beban garansi tanpa baris P&L.

**PRD-61 perakitan kendaraan dan mesin**
- B-19. Baris laba rugi hilang untuk langkah yang jelas berbeban: beban garansi dan recall (PR-E7.3 hanya provisi di neraca), beban pokok suku cadang (PR-E7.5), cadangan dan beban penurunan nilai persediaan usang (PR-E1.4, PR-E7.4), penurunan nilai perkakas (PR-E8.5).
- B-20. Simpul `cu` memasukkan garansi ke "biaya unit": garansi bukan biaya persediaan. Pisahkan (beban saat jual). Akar: parent string kosong, fsli "Pendapatan" (harus laba kotor).
- SEBAIKNYA: pajak penjualan barang mewah dipungut pabrikan saat penyerahan (liabilitas pungutan, bukan pendapatan), bukan atas kit impor seperti tertulis di PR-E2.2; royalti dan bantuan teknis ke prinsipal; varian sewa alat berat.

**PRD-65 minuman beralkohol**
- B-21. Cukai terhitung sampai tiga kali: pita di simpul `pk` (kemasan + pita), cukai per botol di simpul `exc`, dan aset "Cukai dibayar di muka = stok jadi × cukai" di samping "Persediaan pita cukai". PR-E6.4 membiarkan kebijakan terbuka. Tetapkan satu alur per mode pelunasan: (pita) tebus pita → persediaan pita → melekat ke barang jadi → beban pokok saat jual; utang cukai timbul saat tebus dengan penundaan. Hapus pita dari simpul kemasan.
- B-22. Kemasan beredar (botol, krat, keg yang kembali) tidak ada: aset kemasan beredar dan penyusutannya, liabilitas jaminan kemasan. Ini siklus khas bir.
- SEBAIKNYA: akar tanpa fsli dan steps; mode pelunasan cukai per golongan (pita atau pembayaran saat keluar pabrik) perlu dikonfirmasi ke aturan cukai yang berlaku, saya tidak memverifikasinya.

**PRD-66 rokok**
- B-23. Cukai dan pita terhitung ganda: PR-E6.1 membeli pita (nilainya adalah cukai), PR-E6.3 menghitung lagi "cukai terutang = batang keluar × tarif", simpul `pk` memuat pita dan simpul `tax` memuat cukai. Satukan seperti B-21: utang cukai timbul saat pemesanan pita dengan penundaan, bukan saat barang keluar.
- B-24. PPN hasil tembakau tidak ada sama sekali (dipungut sekali di tingkat pabrikan, dasar harga jual eceran, dibayar saat tebus pita). Tambah langkah dan baris fsli.
- B-25. ue_tree tidak menutup: biaya per pak = racikan + upah + kemasan + pita, tanpa overhead pabrik dan penyusutan mesin. Tambah simpul konversi. Akar tanpa fsli dan steps.
- SEBAIKNYA: usul E3 dan E8 di cara_baca tidak dipakai rancangan (E2 saja); pastikan upah borongan pelinting tertampung L2.E2.UPAH_VARIABEL.

**PRD-71 farmasi**
- B-26. Beban royalti tidak punya baris laba rugi (hanya "Utang royalti" di neraca) padahal menjadi pengurang di rumus inti. Tambah juga "aset hak pengembalian" yang disebut di PR-E7.2.
- SEBAIKNYA: jasa maklon (pendapatan jasa produksi untuk pihak lain); beban pemasaran dan detailing (biaya operasi terbesar, ke L1.8); akar tanpa fsli.

**PRD-72 pengembang real estat**
- B-27. Pajak final: PR-E6.4 hanya mengakui beban saat pengalihan. Tambah langkah setor atas uang muka dan cicilan serta baris "Pajak final dibayar di muka" (lihat T5).
- B-28. fsli_map tidak lengkap untuk langkah berlaba-rugi: penyusutan atau perubahan nilai wajar properti investasi (PR-E7.4 hanya neraca), beban garansi (PR-E8.2), amortisasi biaya memperoleh kontrak (PR-E3.5), pendapatan uang hangus pembatalan (PR-E3.6), pendapatan iuran pengelolaan (PR-E8.3).
- B-29. Komponen pendanaan signifikan atas uang muka pembeli tidak ada (langkah, fsli, simpul).
- B-30. Tie #4 identitas (T28).
- SEBAIKNYA: bawaan pengakuan dibalik menjadi titik waktu saat serah terima (sesuai rancangan E11), sepanjang waktu sebagai mode; kapitalisasi bunga hanya untuk unit yang belum terjual pada mode sepanjang waktu; kerja sama dengan pemilik lahan; simpul pajak, komisi, sewa jangan di bawah margin kotor proyek.

### Batch jasa dan transportasi

**OPS-62 limbah dan lingkungan**
- B-31. Provisi penutupan tidak punya beban: hanya baris neraca. Tambah "Beban pokok – penyisihan penutupan dan pasca-penutupan" dan "Beban keuangan – akresi provisi"; simpul `env` jangan ber-fsli provisi.
- SEBAIKNYA: "tipping fee" (OP-E3.4) dan "jasa pengelolaan limbah" (OP-E6.2) berisiko mengakui pendapatan yang sama dua kali; jadikan OP-E3.4 dasar tagihan tanpa fsli pendapatan. Dana jaminan reklamasi adalah kas dibatasi berarus investasi (T24). Varian BOT dengan pemerintah daerah. Tambah tie pendapatan model lawan GL.

**OPS-63 konsultan dan jasa TI**
- B-32. Penjualan perangkat dan lisensi pihak ketiga: ada persediaan (OP-E7.1) tetapi tidak ada pendapatan dan beban pokoknya, dan tidak ada penilaian prinsipal atau agen (bruto lawan neto). Tambah langkah dan dua baris fsli.
- B-33. Pembanding kuat tinggal dua (#1, #3). Tambah: pendapatan proyek model lawan GL, atau tagihan subkontraktor lawan faktur pemasok.

**OPS-64 holding dan investasi**
- B-34. Tentukan lingkup TB entitas induk dan buang pos konsolidasian: Goodwill, Kepentingan nonpengendali, langkah eliminasi OP-E5.4, OP-E2.5. Tanpa itu spec tidak cocok dengan E9.
- B-35. OP-E2.3 salah: "kepemilikan di atas 50% atau kendali bersama menentukan konsolidasi". Kendali (bukan persentase saja) menentukan anak; kendali bersama → ventura bersama dengan metode ekuitas, bukan konsolidasi. Di laporan tersendiri: biaya, ekuitas, atau nilai wajar (PSAK 227).
- B-36. Baris "Penghasilan komprehensif lain – nilai wajar" berlabel `lk` P&L; itu OCI. Pohon: akar "Laba sebelum pajak" tetapi memuat pajak, pembagian dividen, dan saldo antar entitas; keluarkan.
- B-37. Tie #2 identitas (T28).
- SEBAIKNYA: entitas investasi (anak pada nilai wajar lewat laba rugi) untuk G512; pajak atas dividen, penjualan saham di bursa, bunga.

**OPS-67 agen perjalanan**
- B-38. OP-E6.4 "Pengurang pendapatan – refund dibayar": untuk peran agen, refund harga tiket mengurangi dana titipan dan utang pemasok, bukan pendapatan. Yang berkurang hanya komisi yang batal. Perbaiki langkah, baris fsli, dan simpul `ref`.
- B-39. Piutang usaha (pelanggan korporat berkredit) tidak ada di fsli_map, padahal E12 memuatnya.
- SEBAIKNYA: dana jamaah umrah dan haji (titipan jangka panjang); pajak dan pungutan tiket sebagai liabilitas pungutan; cara_baca masih mengusulkan E1.

**OPS-68 periklanan**
- Tidak ada WAJIB isi. SEBAIKNYA: cara_baca (E8 + E7) bertentangan dengan rancangan (E12); selaraskan dengan T17. Tambah varian pemilik media luar ruang atau nyatakan di luar paket.

**OPS-79 angkutan berjadwal**
- B-40. Cakupan: tambah varian kapal penumpang (penumpang dan kendaraan, docking berkala, subsidi layanan perintis) dan kereta (kewajiban layanan publik, biaya akses prasarana, angkutan barang). Ganti judul, file_code, slug. Pohon dan fsli_map memakai istilah netral (kursi-km atau kapasitas-km).
- B-41. Akar pohon "Laba usaha" dan simpul `own` memuat bunga; simpul `sell` memuat beban penjualan. Tutup ke laba kotor (T13).
- B-42. Tie #1 identitas, #4 lemah (T28); tambah pendapatan model lawan GL dan BBM lawan tagihan pemasok.
- B-43. "Cadangan perawatan (maintenance reserve)" yang dibayar ke lessor adalah aset (uang muka atau deposit), bukan cadangan; beri nama dan sisi yang benar.
- SEBAIKNYA: pungutan jasa penumpang bandara dan iuran wajib sebagai liabilitas pungutan (E5.PUNGUT); penyelesaian antar-maskapai; selisih kurs liabilitas sewa (T25).

### Batch digital dan media

**OPS-69 media siaran dan film**
- B-44. Format (T14) dan akar pohon (T13). Pecah 3 baris gabungan; hapus fsli OP-E1.3; petakan OP-E7.5.
- B-45. Sisi bioskop (penjualan tiket dan makanan-minuman oleh pengelola layar) tidak ada; hanya bagian distributor. Tambah, atau keluarkan bioskop dari paket (T16) dan tulis di `batas`.
- SEBAIKNYA: OP-E2.3 "pra-produksi tidak dikapitalisasi" terlalu mutlak; biaya langsung per judul dikapitalisasi.

**OPS-70 ritel online dan marketplace**
- B-46. Beban pokok penjualan barang dagang (penjualan langsung) tidak punya baris fsli_map; hanya baris susut. OP-E4.5 sudah ber-fsli "Beban pokok penjualan". Tambah baris; petakan OP-E5.3.
- B-47. Format dan akar pohon (T13, T14); cara_baca menyebut E10, rancangan E12; selaraskan.

**OPS-73 aplikasi dan platform internet**
- B-48. Format dan akar pohon (T13, T14); pecah baris "Aset takberwujud; Beban amortisasi" dan "Beban kerugian penipuan; Provisi".
- SEBAIKNYA: kompensasi berbasis saham (T36); item virtual dan saldo permainan (pendapatan ditangguhkan).

**OPS-74 perangkat lunak**
- B-49. Format dan akar pohon (T13, T14); pecah 3 baris gabungan.
- SEBAIKNYA: penjualan ulang lisensi pihak ketiga (prinsipal atau agen).

**OPS-76 telekomunikasi**
- B-50. Format dan akar pohon (T13, T14); pecah 6 baris gabungan; petakan OP-E8.3.
- SEBAIKNYA: pungutan regulator atas pendapatan kotor (biaya hak penyelenggaraan dan kontribusi layanan universal) belum ada; komisi inkremental dikapitalisasi (E10) belum tercermin (sekarang seluruhnya pengurang pendapatan); varian penyedia menara dan serat (pesewa, rasio penyewaan, sewa lahan) bila emiten sejenis masuk kode J3xx, saya tidak memverifikasi klasifikasinya.

## 4. Isi minimum spec baru PRD-80 (kilang, petrokimia, pupuk)

Kode: A111 (bagian penyulingan), B111, B112. Engine E3. Varian wajib: kilang minyak · petrokimia (olefin, aromatik, polimer) · kimia dasar · pupuk (amonia-urea, majemuk) dengan dan tanpa penugasan bersubsidi · jasa olah (tolling).

Halaman (8):
1. **PR-E1 Rencana produksi dan kontrak bahan baku.** Campuran umpan (minyak mentah, nafta, gas alam), model optimasi, perjanjian pasok gas dengan ambil-atau-bayar dan harga gas khusus, rumus harga, alokasi produksi penugasan.
2. **PR-E2 Penerimaan dan persediaan bahan baku.** Kapal atau pipa, ukur tangki, uji mutu, biaya pendaratan, bea, barang dalam perjalanan, selisih kurs, aset hak ambil-atau-bayar.
3. **PR-E3 Proses kontinu dan neraca massa.** Unit proses, yield per produk, produk gabungan dan alokasi biaya gabungan (nilai jual relatif), produk ikutan (kredit nilai realisasi neto), loss dan suar bakar, konsumsi energi spesifik per ton.
4. **PR-E4 Utilitas, katalis, dan bahan kimia.** Uap dan listrik sendiri, katalis sebagai aset yang diamortisasi menurut umur pakai, logam mulia dalam katalis, bahan penolong.
5. **PR-E5 Tangki, gudang, blending, dan mutu.** Opname tangki dan gudang curah, off-spec dan turun kelas, susut, penilaian biaya atau nilai realisasi neto saat harga komoditas turun.
6. **PR-E6 Turnaround dan pemeliharaan besar.** Kapitalisasi komponen inspeksi besar dan amortisasi antar-turnaround, biaya tetap tak terserap saat henti (beban periode), suku cadang kritis.
7. **PR-E7 Penjualan dan pengakuan pendapatan.** Komersial (harga rumus, ekspor, harga sementara dan penyesuaian akhir), penugasan bersubsidi (harga eceran tertinggi lawan harga pokok + margin, klaim subsidi, verifikasi, piutang subsidi pemerintah, koreksi hasil audit), jasa olah, potongan dan klaim mutu.
8. **PR-E8 Distribusi, lingkungan, dan provisi.** Gudang lini dan stok wajib, pengantongan, angkutan dan susut distribusi; limbah dan emisi; provisi pembongkaran dan pemulihan lokasi dengan akresi.

Baris fsli_map wajib: persediaan bahan baku · persediaan barang dalam proses · persediaan produk · persediaan katalis dan suku cadang · aset hak ambil-atau-bayar · beban pokok bahan baku · beban pokok energi dan utilitas · beban pokok katalis dan bahan kimia · beban pokok konversi dan penyusutan · beban pokok turnaround (amortisasi) · aset turnaround dikapitalisasi · beban kapasitas menganggur · penurunan nilai persediaan · pendapatan komersial · pendapatan subsidi atau kompensasi · piutang subsidi pemerintah · pendapatan jasa olah · pendapatan produk ikutan · beban distribusi · provisi pembongkaran · beban keuangan akresi · piutang usaha · utang usaha.

ue_tree (akar laba kotor per ton atau per barel): harga realisasi (komersial, subsidi per ton) − [bahan baku ÷ yield + energi spesifik × harga energi + katalis dan kimia + konversi + penyusutan + turnaround per ton − kredit produk ikutan]. Simpul penggerak: selisih harga produk terhadap umpan, utilisasi dan faktor operasi, yield produk bernilai tinggi, loss, konsumsi gas per ton, hari henti turnaround.

Tie (pembanding nyata, minimal 5): neraca massa (meter umpan lawan produk + ikutan + loss terukur) · opname tangki dan gudang lawan buku dan GL · konsumsi gas atau umpan model lawan tagihan pemasok · pendapatan model lawan GL · klaim subsidi model lawan berita acara verifikasi · energi model lawan meter.

Dua hal yang harus diputuskan sebelum kuli menulis: (a) cara E3 menampung produk gabungan dari satu umpan (REND_PCT per produk per tahap mengandaikan tiap produk punya umpan sendiri; alokasi biaya gabungan mungkin perlu di lapis 3 dengan CEK massa gabungan); (b) subsidi sebagai kanal "pemerintah" (DSO dan porsi PPN sendiri), bukan aset khusus.

## 5. Ringkasan untuk pembagian kerja

- Kuli energi: B-01 s.d. B-16, T12, T28.
- Kuli manufaktur dan properti: B-17 s.d. B-30; T12 tidak berlaku (batch ini tidak menulis nomor standar); T14 untuk akar pohon; T28 untuk PRD-72.
- Kuli jasa dan transportasi: B-31 s.d. B-43, T12 (OPS-64), T13, T28.
- Kuli digital dan media: B-44 s.d. B-50, T12, T13, T14.
- Perancang (sebelum registry dibangun): T1–T11, T16, T17, T19–T27, dan keputusan PRD-80.
- Urutan yang saya sarankan: putuskan T2, T3, T5, T7, T11 lebih dulu, karena mengubah daftar antarmuka yang dipakai semua engine baru.
