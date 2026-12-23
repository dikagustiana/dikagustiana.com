# BP-SKEMA v2: standar business plan bulanan dari flowchart value creation

Status: USULAN. Tidak memuat angka, toleransi, nama perusahaan, orang, merek, atau kota.

Tujuannya agar setiap flowchart (56 sub-industri dan 10 modul emiten) bisa diterjemahkan ke model business plan bulanan yang setara rencana acuan. Kedalamannya: per bulan, per produk × kanal, per stasiun, per bahan, per pool biaya, per kelompok SDM, per aset, per kontrak sewa, dan per fasilitas pinjaman, sampai laba rugi, neraca, arus kas, dan rekonsiliasi aktual ke GL.

## 1. Lapisan

| Lapis | Berkas | Isi |
|---|---|---|
| 1 UMUM | `registry-L1.csv` | Konstanta konversi, kalender dan makro, analisis biaya, penjualan, SDM, umum, aset tetap, sewa, pinjaman, prepaid, akrual, provisi, pajak, ekuitas, modal kerja, laporan, aktual vs BP, skenario, antarperusahaan |
| Antarmuka | `registry-L2-IF.csv` (dirakit) | 38 kunci `L2.IF.*`, jumlah ekspor `L2.E<n>.IF_*` semua engine dalam paket; satu-satunya pintu lapis 1 ke engine |
| 2 ENGINE | `registry-L2-E<n>.csv` | Blok operasi per mesin hitung E1–E12. Id: `L2.E<n>.<kode>` |
| 3 KHUSUS | `registry-L3-<kode>.csv` | Anggota dimensi, driver khas sub-industri, simpul `ue_tree`, peta FSLI, cek `tie` |

Aturan rujukan:
- Lapis 1 hanya boleh merujuk L1 dan `L2.IF`.
- Engine boleh merujuk L1, `L2.IF`, dan dirinya sendiri, tidak boleh engine lain.
- Lapis 3 tidak dirujuk oleh siapa pun. Ia masuk ke engine lewat kolom `masuk_ke`, yang menggantikan sel ASUMSI engine dengan nilai atau rumus lapis 3.

Kalau satu sub-industri memakai dua engine, setiap baris `L2.IF` menjumlah kontribusi kedua engine.

## 2. Kolom registry

| Kolom | Isi |
|---|---|
| id | `L1.<bagian>.<kode>`, `L2.IF.<kode>`, `L2.E<n>.<kode>`, `L3.<KODE>.<kode>` |
| lapis, bagian | Sesuai id; nomor bagian menurut §3 |
| label_id, label_en | Nama dua bahasa |
| satuan | Rp, Rp/unit, %, hari, jam, orang, unit, satuan/unit, teks, dan sebagainya. Persen disimpan sebagai pecahan |
| tipe | ASUMSI (sel hijau), AKTUAL (dari GL atau data operasi), RUMUS, CEK (harus kosong atau nol), DIMENSI (daftar anggota), KONSTANTA (konversi, tidak dapat diubah pengguna) |
| arus_saldo | ARUS (mutasi bulan), SALDO (saldo akhir), SUBTOTAL (penjumlah, tanpa akun sendiri), TARIF (harga, rasio, per unit), KUANTITAS, MEMO (analisis atau dasar perhitungan), TEKS |
| rumus | Ekspresi simbolik; tata bahasa di §4 |
| dimensi | Lapis 1: k kelompok SDM, d departemen, u tujuan beban, a aset, l kontrak sewa, f fasilitas pinjaman, n akun GL, e entitas. Engine mendaftarkan sendiri hurufnya lewat baris DIMENSI (mis. p, s, c, m, g, j, h kohort, r proyek/prinsipal, i item RAP, v kelas armada/layanan, q lini layanan, t). Arti huruf engine berlaku dalam engine itu. Waktu (bulan) selalu ada |
| sifat | VAR, TETAP, SEMI |
| basis_alokasi | JAM_ORANG, JAM_MESIN, VOL_OUTPUT, LUAS, PENDAPATAN, LANGSUNG |
| masuk_ke | Untuk lapis 3: baris engine yang diisi, dengan selektor anggota bila perlu |
| ue_node | Id simpul `ue_tree` flowchart yang diwakili (lapis 3) |
| fsli_ref | Baris `fsli_map` flowchart yang diwakili, F1, F2, dan seterusnya (lapis 3) |
| langkah | `<SIKLUS> <kode halaman>` (mis. `R2C R-H`, `PRD PR-G`) atau langkah spec sub-industri (`PR-E4.3`). Dicocokkan ke flowchart |
| fsli | Pos laporan keuangan |
| akun_penampung | Akun dari `akun-tb-usulan.csv`. Kode final mengikuti templat TB di repo |
| sumber_aktual | Asal angka aktual (wajib untuk AKTUAL) |
| catatan | Cara mengisi default, tanpa angka |
| pemilik | Usulan pemilik baris, diisi `tambah_meta.py`: aktor langkah flowchart yang dipetakan (langkah spec), fungsi pemilik siklus (langkah siklus umum), atau `EKSTERNAL` untuk variabel luar (inflasi, kurs, tarif pajak dan iuran). Aktor adalah pelaku langkah; pemegang hak putus ditetapkan per klien. Wajib untuk ASUMSI |
| jenis_link | Hanya RUMUS: `DEFINISI` (benar menurut aljabar atau aturan akuntansi), `ALOKASI` (membagi jumlah bersama: `PILIH_BASIS`, bagian terhadap jumlah dimensi sendiri, porsi biaya bersama), `PERILAKU` (hubungan taksiran antar-driver; belum ada baris berjenis ini) |

## 3. Bagian model

0 konstanta · 1 kalender dan makro · 2 kapasitas · 3 volume, harga, pendapatan · 4 pool biaya dan alokasi · 5 bahan · 6 per produk: komposisi output, biaya produksi, WIP, barang jadi, unit economics, rekon · 7 biaya marjinal, impas, leverage · 8 penjualan · 9 SDM · 10 umum · 11 aset tetap · 12 sewa, pinjaman, prepaid, akrual, provisi · 13 pajak dan ekuitas · 14 modal kerja · 15 laporan · 16 aktual vs BP · 17 skenario · 18 antarperusahaan

## 4. Tata bahasa rumus

- Rujukan: id baris, dengan indeks dimensi di kurung siku: `L2.E2.RESEP[p,m]`.
- Selektor:
  - `[k=LANGSUNG]` mengambil satu anggota. Di baris yang berdimensi sama, rujukan itu hanya ikut di anggota tersebut.
  - `[a: L1.11.TUJUAN=d]` menyaring menurut baris atribut.
  - Anggota yang dipakai harus terdaftar di catatan baris DIMENSI-nya.
- Fungsi: `JUMLAH_x`, `MAKS_x`, `ARGMAKS_x`, `PRODUK_HILIR_x`, `PERTAMA_x`, `SUSUN_x`, `MIN`, `MAKS`, `JIKA`, `SAMA`, `AWAL` (nilai bulan sebelumnya, atau saldo pembukaan di bulan pertama), `BERIKUT` (nilai bulan berikutnya), `YTD`, `SEBELUM_YTD`, `BULAN_KE`, `KOSONG`, `HITUNG_KOSONG`, `BARIS_BP`, `MIN_BATAS` (batas kosong berarti tanpa batas), `NILAI_KINI`, `GARIS_LURUS`, `INDEKS_KUMULATIF`, `HARI_DALAM_BULAN`, `PILIH_BASIS`, `BULAT_ATAS` (bilangan bulat terkecil yang tidak kurang dari nilainya; untuk biaya berjenjang).
- Nilai enum yang boleh muncul: AKTUAL, BP, LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM, PABRIK, JAM, BORONG, BULANAN, REVOLVER, BERJANGKA, DEBIT, KREDIT.
- Tidak ada angka, teks bebas, atau token lain. Konstanta hanya lewat `L1.0.*`.

## 5. Aturan validator (`periksa_bp.py`)

Validator berversi v3 dan memakai nomor aturan sampai 26, sedangkan daftar di bawah baru memuat aturan 1 sampai 17 (aturan 18 sampai 26 dan nilai atribut baru di §4 belum ditulis di sini; kode `periksa_bp.py` yang berlaku). Judul skema ini tetap v2.

1. Struktur: kolom sesuai skema, enum sah, lapis sesuai id, berkas wajib ada (L1, L2-IF, minimal satu engine, minimal satu lapis 3).
2. Tanpa angka di semua kolom teks. Pengecualian hanya untuk nama peraturan (PPh, PSAK) dan nama siklus R2C/P2P. Angka yang ditulis dengan kata dan kata toleransi/ambang/disetujui juga ditolak.
3. Tata bahasa rumus sesuai §4. Rujukan harus ada dan bukan DIMENSI (kecuali periode dan peta GL). Tidak boleh ada rumus sirkular dalam satu periode; rujukan di dalam `AWAL`, `BERIKUT`, dan `SEBELUM_YTD` dikecualikan.
4. Nilai Rp:
   - input wajib berakun, kecuali MEMO;
   - rumus wajib ber-FSLI;
   - rumus ARUS/SALDO wajib berakun;
   - akun wajib ada di daftar akun usulan.
5. **Prinsip 1**: setiap ASUMSI/AKTUAL harus menjangkau minimal satu baris berakun lewat rumus atau `masuk_ke`. Input yang hanya menjangkau CEK dihitung sebagai "kendala" dan dilaporkan.
6. ASUMSI wajib punya langkah; langkah harus ada di flowchart. AKTUAL wajib punya sumber.
7. CEK membandingkan dua baris berbeda, atau menghitung isian kosong.
8. Anggota pool (argumen `SUSUN_g`) wajib bersifat dan berbasis alokasi.
9. Semua antarmuka `L2.IF` wajib ada.
10. Lapis 3:
    - semua simpul `ue_tree` dan semua baris `fsli_map` terwakili;
    - jumlah CEK minimal sama dengan jumlah `tie` di spec;
    - `masuk_ke` mengarah ke baris ASUMSI atau DIMENSI engine.
11. Daftar nama terlarang (berkas lokal, tidak ikut paket) dipindai di semua .csv, .md, dan .txt paket. Validator gagal bila daftar itu tidak ada.

12. Arus berakun beban atau pendapatan harus sampai laba bersih tanpa lewat saldo.
13. Subtotal ber-FSLI beban, aset, provisi, pendapatan, persediaan, atau liabilitas butuh sumber berakun.
14. Input Rp MEMO tidak boleh hanya mencapai CEK. Driver biaya harus mendarat di akun beban atau akun kapitalisasi.
15. Saldo berakun harus masuk neraca lewat jalur saldo atau subtotal.
16. CEK yang satu sisinya definisi sisi lain ditolak. CEK `tie` yang selalu nol untuk isian acak (`evaluasi.py`) juga ditolak.
17. Kunci akun unik.

Uji negatif ada di `uji_periksa.py`. Setiap mutasi di sana harus membuat validator gagal.

## 6. Isi minimum engine lain (rancangan, belum dibangun)

Setiap engine mengisi semua antarmuka `L2.IF`, ditambah mutasi persediaan dalam unit dan Rp, kapasitas dan ceknya, serta pool dan alokasinya.

- **E1** arus persediaan: kategori × kanal × prinsipal, mutasi stok, hari stok, margin, rabat prinsipal (dengan piutang rabat), susut, retur, biaya layan, kapasitas gudang atau toko.
- **E3** konversi yield: bahan masuk, rendemen per tahap, neraca massa (CEK), produk ikutan dengan NRV atau alokasi biaya gabungan, energi per unit input, kapasitas tahap penentu.
- **E4** kohort biologis: populasi awal + masuk − mati − panen, FCR dan pakan, umur dan bobot panen, biaya terakumulasi per kohort, nilai wajar, tanaman belum vs sudah menghasilkan.
- **E5** kapasitas × waktu: unit tersedia × hari, okupansi, tarif per segmen, pendapatan tambahan, biaya per unit tersedia vs terjual, pendapatan diterima di muka dan deposit.
- **E6** armada dan trip: unit per kelas, hari siap operasi, trip, km, tarif, muatan balik, BBM per km, ban, perawatan per km, uang jalan, awak, capex dan pelepasan per unit, km kosong.
- **E7** proyek: nilai kontrak, RAP, kurva progres, pendapatan menurut progres, tagihan bruto, termin, retensi, uang muka, provisi rugi, WIP proyek.
- **E8** jam orang: headcount billable, jam tersedia, utilisasi, tarif, markup, bench, pekerjaan belum ditagih, rekon gaji vs tagihan.

## 7. Paket multi-engine (fase 3)
- `PORSI_BERSAMA` per engine membagi biaya bersama lapis 1 (SDM langsung, SDM pabrik, penyusutan pabrik). Jumlahnya diperiksa `L1.9.CEK_SDM_BERSAMA`.
- `PORSI_INTERNAL[c]` menandai kanal transfer ke engine lain. Lapis 1 mengeliminasinya dari pendapatan, beban pokok, pembelian, piutang, dan PPN. Laba antar-engine yang masih di persediaan akhir tidak dieliminasi (penyederhanaan).
- Aset tetap yang dikelola engine (docking, properti tambang, tanaman menghasilkan) keluar lewat `IF_ASET_TETAP_LAIN`, `IF_CAPEX_LAIN`, dan `IF_PENY_LAIN`. Beban bunga dan akresi keluar lewat `IF_BEBAN_KEUANGAN`.
- Urutan bangun:
  1. `bangun_registry.py` (L1, E2, PRD-03);
  2. `kuli/bangun_K<n>.py`;
  3. `tambal_engine.py`;
  4. `rakit_paket.py`;
  5. `periksa_bp.py`.

## 8. Konvensi aktual (putaran 4)
- **Cermin, bukan isian kedua.** Baris AKTUAL Rp yang berakun adalah cermin `L1.16.AKTUAL_GL` menurut kunci akun. Pembangkit TB hanya menghitung baris RUMUS dan ASUMSI sebagai pembawa akun, dan per akun hanya ada satu sumber aktual.
- **CEK yang merujuk AKTUAL** hanya dinilai bila `L1.1.STATUS = AKTUAL`. Pada bulan BP, CEK itu boleh bernilai tidak nol karena sisi aktualnya kosong, dan itu bukan kesalahan.
- **Angka aktual Rp tidak masuk baris model berakun** tanpa penjaga `L1.1.STATUS` (aturan 26). Pengecualiannya saldo pembuka lewat `AWAL`, dan aktual non-Rp seperti tanggal register.
- **masuk_ke:**
  - pengisi AKTUAL mengisi sel AKTUAL;
  - pengisi ASUMSI atau RUMUS mengisi sel ASUMSI;
  - pengisi DIMENSI mengisi DIMENSI;
  - ke lapis umum hanya ke sel yang catatannya "diisi lapis khusus" (`L1.9.HC_KHUSUS`, `L1.14.TALANGAN`, `L1.14.HARI_TAGIH_TALANGAN`).

## 9. Uji yang tersedia
| Uji | Berkas | Yang ditangkap | Batas |
|---|---|---|---|
| Struktur dan aturan 1–26 | `alat/periksa_bp.py` | tata bahasa, akun, penampung, langkah, CEK, nama terlarang | struktural |
| Uji negatif | `alat/uji_periksa.py` | 58 mutasi dan 3 uji dasar harus ditolak | hanya PRD-03 |
| CEK identitas | `alat/evaluasi.py` | CEK tie yang selalu nol atau tak terbaca | skalar, satu bulan |
| Neraca skalar | `uji/neraca_skalar.py`, `uji/sensitivitas.py` | arus kas atau laba rugi tanpa lawan neraca | satu bulan dari nol |
| Beda saldo pembuka | `uji/beda_awal.py <paket> L1.1.KURS` | arus yang digerakkan saldo awal (revaluasi kurs, efek kurs kas) | hanya kunci penggerak |
| Multi-periode isian lebar | `uji/multi_lebar.py` | ketidakseimbangan antarbulan (AWAL dari bulan sebelumnya), 4 bulan, 12 benih × 2 mode | satu anggota per dimensi; hitung ganda yang tetap seimbang tidak tertangkap |
| Format spec | `alat/cek_spec.py` | format spec56, jumlah minimum, rujukan langkah, nomor standar lama, nama terlarang | tidak menilai isi akuntansi |

Semua uji per paket: `alat/uji_semua.sh`. Pengecualian prinsip 1 hanya untuk daftar id tetap di `periksa_bp.py` (DIBACA_ENGINE, PENYAJIAN).

**BELUM:** uji REKAAN multi-periode berdimensi dengan hitungan tangan di KUNCI.md. Ini satu-satunya penjaga umum terhadap hitung ganda yang tetap seimbang (P7: 17 dari 22 mutasi salah lolos semua uji di atas).

## 10. Fase 5: cakupan IDX-IC (usulan)
- Cakupan: 130 kode IDX-IC; 73 memakai paket lama, 40 memakai 24 paket baru, 17 di luar lingkup (bank, pembiayaan, sekuritas, asuransi, produk investasi). Peta: `idx/PETA-IDX-IC.csv`, dengan kolom `paket_alternatif`.
- Engine baru: E9 holding dan investasi (TB entitas induk), E10 pendapatan berlangganan, E11 pengembang properti, E12 agen dan dana titipan. Blok tambahan: konsesi dan pustaka konten di E5; pungutan per unit (cukai), garansi, dan kapitalisasi pengembangan di E2 dan E3.
- Satu kanal satu engine pemilik pendapatan (`idx/KEPUTUSAN-P6.md`).
- Antarmuka baru: INVESTASI, PDPT_INVESTASI_USAHA, PDPT_INVESTASI_LAIN, NONKAS_INVESTASI, OCI_INVESTASI, ARUS_INVESTASI_NETO, PPH_FINAL_BEBAN, PPH_FINAL_SETOR, KOREKSI_FISKAL, KAS_DIBATASI, DASAR_PPN_MASUKAN (menggantikan CAPEX_LAIN sebagai dasar PPN masukan; bawaan engine lama = CAPEX_LAIN), BUNGA_DIKAPITALISASI.
- Lapis 1 baru: pajak final (beban dan saldo, aset bila lebih setor); OCI (pengukuran kembali imbalan kerja lewat liabilitas imbalan, lindung nilai arus kas, investasi NW_OCI) dan akumulasinya di ekuitas; selisih kurs (revaluasi pinjaman dan liabilitas sewa valas, efek kurs atas kas langsung ke kas); derivatif di luar modal kerja; kas dibatasi lain berarus investasi; cek bunga dikapitalisasi.
- Templat ini TB entitas. Eliminasi konsolidasi di luar templat.
- Uji tambahan: `uji/beda_awal.py` (beda saldo pembuka untuk kunci penggerak, mis. kurs) dan `alat/cek_spec.py` (format spec).

## 11. Fase 6 lanjutan: ambang kapasitas dan metadata pohon driver

**Blok shift tambahan (E2 dan E3, `tambal_kapasitas.py`, netral bila tidak diisi).**
- `JAM_TERSEDIA` tetap berarti kapasitas shift dasar. `KURANG_JAM` adalah kekurangannya terhadap `JAM_MESIN`.
- `SHIFT_AKTIF` = shift yang dibuka: `BULAT_ATAS(KURANG_JAM / JAM_PER_SHIFT)`, paling banyak `SHIFT_CADANGAN`.
- `BIAYA_SHIFT` = shift yang dibuka kali `BIAYA_SHIFT_DASAR`, diindeks upah. Biaya ini berjenjang, bukan per unit.
- Biaya keluar lewat `IF_UPAH_VARIABEL` (kas dan utang gaji kelompok LANGSUNG di lapis umum).
- E2: `SHIFT_PRODUK` menelusuri biaya ke produk menurut jam mesin di stasiun yang membuka shift, dan masuk `UPAH_PRODUK`. Bagian variabel (`UPAH_VAR_PRODUK`, `HPP_VAR`) tidak memuat biaya shift.
- E3: seluruh SDM langsung dibagi menurut jam orang, jadi biaya shift ikut terbagi di sana; `UPAH_VAR_PRODUK` tidak memuatnya.
- `CEK_KAP` membandingkan kebutuhan dengan `JAM_EFEKTIF` (shift dasar ditambah shift yang dibuka).
- `UTILISASI` dan `FAKTOR_SERAP` tetap diukur terhadap shift dasar: kapasitas normal tidak ikut naik saat shift cadangan dibuka.
- Belum: kebutuhan operator (`HC_STASIUN`) tidak ikut naik; engine lain belum punya blok ini. `KAP_BULAN` tetap kapasitas shift dasar; `CEK_KAP_UNIT` memakai `KAP_BULAN_EFEKTIF` sejak §14.

**Metadata (`tambah_meta.py`, semua registry).** Kolom `pemilik` dan `jenis_link` di §2. Validator menolak RUMUS tanpa `jenis_link`, `jenis_link` pada baris bukan RUMUS, rumus `PILIH_BASIS` yang tidak berjenis `ALOKASI`, dan ASUMSI tanpa `pemilik`.

**Uji.** `mesin/uji/uji_mesin.py` kasus k21 (`BULAT_ATAS`); `backtest/uji_ambang.py` (harapan dihitung dari besaran di luar blok, delapan mutasi dengan `--mutasi`); `uji_periksa.py` bertambah tujuh mutasi.

## 12. Fase 6 lanjutan: overhead yang mengikuti kegiatan

**Masalah.** Pool overhead tunai tadinya jumlah tetap per bulan. `POOL_VAR_PCT` hanya memilah jumlah itu menjadi bagian variabel dan tetap untuk faktor serap dan analisis impas, tetapi jumlahnya sendiri tidak ikut naik saat kegiatan naik. Akibatnya sensitivitas volume terlalu tinggi.

**Blok tarif pool (`tambal_gerak.py`, netral bila tidak diisi).** Tiap pool tunai bersifat SEMI yang basis alokasinya ukuran kegiatan (jam orang, jam mesin, atau volume keluaran) mendapat:
- `POOL_<x>_TARIF` (ASUMSI): rupiah per satuan basis alokasi pool itu, pada harga awal.
- `POOL_<x>_POKOK`: bagian dasar, yaitu rumus lama. Hanya bagian ini yang masuk `POOL_NILAI`, `POOL_VAR_PCT`, faktor serap, dan menganggur.
- `POOL_<x>_GERAK`: tarif kali jumlah basis pool itu, diindeks sama seperti bagian dasar.
- `POOL_<x>`: jumlah keduanya. Id lama dipertahankan karena dibaca `POOL_TUNAI` dan lapis khusus. Akun penampung pindah ke `POKOK` dan `GERAK`.
- `POOL_GERAK_TOTAL`: jumlah bagian mengikuti kegiatan semua pool.
- `OVH_GERAK`: bagian mengikuti kegiatan ditelusuri ke objek biaya menurut basis pool asalnya, tanpa faktor serap. Masuk overhead per objek biaya dan bagian variabelnya.
- CEK alokasi engine menambah `POOL_GERAK_TOTAL` di sisi pool.

**Cara mengisi.** Bila tarif diisi, `POOL_<x>_DASAR` hanya memuat bagian yang tidak mengikuti kegiatan, dan `POOL_VAR_PCT` pool itu hanya memilah bagian dasar. Mengisi tarif tanpa menurunkan dasar berarti biaya terhitung dua kali.

**Cakupan.** Semua engine yang punya pool tunai SEMI berbasis kegiatan: E1 sampai E8, E10, dan E12.
- E9 tidak punya blok pool.
- E11 tidak diberi blok: pool SEMI-nya berbasis luas, dan seluruh overhead-nya dikapitalisasi ke persediaan, sehingga arus beban baru tidak akan sampai laba rugi tanpa lewat saldo.
- Pool berbasis luas dan pool bersifat TETAP tidak diberi tarif.

**Uji.**
- `backtest/uji_gerak.py` (E2, PRD-03): harapan dihitung dari besaran di luar blok dan ditulis sebelum blok dipasang; mutasi dengan `--mutasi`.
- `mesin/uji_gerak_engine.py` (semua engine): isian acak berdimensi, bagian mengikuti kegiatan dihitung ulang dari tarif isian dan baris basis. Ini uji struktur dan hitung ulang, bukan kunci hitung tangan.
- `uji_periksa.py`: dua uji anggota pool diarahkan ke `POOL_AIR_POKOK` (anggota pool yang sekarang), ditambah empat uji negatif blok ini.

**Belum.** Kunci hitung tangan blok ini hanya ada di E2. Pool SDM tidak langsung dan penyusutan tidak ikut bergerak. Basis kegiatan di beberapa engine berupa ASUMSI (mis. jam per plan), sehingga di sana tarif hanya bergerak bila isian basisnya diubah.

## 13. Fase 6 lanjutan: penjaga pembagi nol

**Masalah.** Banyak rumus membagi tanpa penjaga. Bila pembaginya nol (produk yang tidak lewat suatu proses, kanal tanpa stok, engine tanpa armada sendiri, lini yang dikosongkan), mesin memberi galat yang merambat sampai neraca dan laba bersih, sehingga data rekaan memakai isian pengganjal.

**Tambal (`tambal_penjaga.py`, sesudah `tambal_gerak.py`; netral bila pembagi tidak nol).** Daftar baris dan rumus lama serta barunya ada di `alat/data/penjaga.csv`, dibangkitkan sekali oleh `alat/analisis_pembagi.py --rencana` dari registry sebelum tambal. Skrip menegaskan tiap rumus sama dengan rumus lama (lalu diganti) atau sudah sama dengan rumus baru (dilewati); selain itu berhenti.
- Kelas a (rasio, tarif, rata-rata, kuantitas, memo; pembilang ikut nol bila pembaginya nol): `a / d` menjadi `JIKA(d, a / d, L1.0.NOL)`. Hasilnya nol saat pembagi nol.
- Kelas b (alokasi pool engine yang membagi uang): `ALOKASI` dijaga dengan cara yang sama, dan pool yang jumlah driver-nya nol dibebankan penuh (bagian variabel dan tetap terserap) ke kapasitas menganggur engine itu, `IDLE`. Uang tetap sampai laporan dan `CEK_ALOKASI` tetap nol. Bagian variabel per objek biaya (memo) ikut dijaga.
- Tidak diubah (daftar dan alasan di `kerja/PENJAGA-PEMBAGI.csv`, kolom aksi `TETAP`): CEK (validator melarang konstanta nol di CEK); pembagian uang lain yang belum punya pos penampung sisa (upah langsung per objek biaya, varians, penyajian FSLI, nilai memo yang masuk engine, alokasi harga transaksi perangkat dan biaya per jam E10); uang per masa atau per cadangan (amortisasi, deplesi, pelepasan); kelas a yang ragu karena kosong punya arti lain atau hasil nol memindah uang menurut keputusan yang belum diambil (`INPUT_STASIUN` E2 dan E3, `BELI_UNIT` E1, `FAKTOR_SERAP` semua engine, `TERSERAP_PCT` E8, `PROGRES_KUM` E7, umur efektif dan pelepasan unit serta garansi dari servis di lapis khusus).

**Cara mengisi.** Isian pengganjal di data rekaan (luas kecil, cavity satu, stok diam, dan sejenisnya) tidak lagi dibutuhkan untuk baris yang dijaga. Pengganjal tidak dicabut di paket kerja ini supaya uji netral bisa persis; daftarnya di `kerja/PENJAGA-PEMBAGI.md`.

**Uji.** `backtest/uji_penjaga.py` (E2, PRD-03): kelas a harga rata-rata tanpa stok, kelas b pool tanpa basis luas; harapan hitung tangan dari KUNCI ditulis sebelum mesin dijalankan; mutasi dengan `--mutasi`. Netral: hasil mesin semua paket rekaan sama sel demi sel dengan garis dasar pada semua sel yang sebelumnya bukan galat.

**Belum.** Kelas b selain alokasi pool; pembagi di CEK; kelas a yang ragu. `INPUT_STASIUN` E2 dan E3 tetap tanpa penjaga pembagi; sejak §14 pembagi E3 tidak lagi nol karena rendemen kosong (rendemen kosong berarti penuh), dan pembagi E2 hanya nol bila reject penuh.

## 14. Fase 6 lanjutan: rute produk per stasiun dan tahap

**Masalah.** E2 (stasiun) dan E3 (tahap) menganggap semua produk melewati semua stasiun atau tahap. Produk yang tidak lewat tetap menjadi unit masuk di sana, sehingga `CEK_KAP_UNIT` negatif padahal kapasitas cukup, upah borongan dan energi stasiun itu ikut menghitungnya, dan reject stasiun itu ikut membesarkan unit masuk hulu. E3 juga membaca rendemen kosong sebagai nol (bagi nol), padahal catatan registry menyebut kosong sebagai rendemen penuh; data rekaan mengisi rendemen satu untuk tahap yang tidak dilalui. `CEK_KAP_UNIT` memakai kapasitas shift dasar walau shift tambahan sudah dibuka.

**Blok rute (`tambal_rute.py`, sesudah `tambal_penjaga.py`; netral bila tidak diisi).**
- `TIDAK_LEWAT[p,s]` (ASUMSI teks): `YA` bila produk tidak melewati stasiun atau tahap itu; kosong berarti lewat, sama seperti sebelum blok ini. Pola sama dengan `STASIUN_PROSES` (enum `YA` yang sudah ada; validator tidak diubah).
- `LEWAT[p,s]`: penanda angka dari isian rute, dipakai sebagai syarat `JIKA`.
- `INPUT_RANTAI[p,s]`: unit yang harus masuk rantai pada titik itu agar keluaran bagus tercapai. Reject (E2) dan rendemen (E3) hanya dihitung di stasiun atau tahap yang dilewati. Bila semua lewat, sama persis dengan rumus `INPUT_STASIUN` lama.
- `INPUT_STASIUN` = `INPUT_RANTAI` bila lewat, selain itu tanpa unit. Keluaran, jam mesin, jam orang, upah harian dan borongan, energi, biaya shift per produk, bahan berbasis proses, basis alokasi pool, dan kapasitas terpakai ikut tanpa rumus baru.
- `INPUT_UNIT` = unit masuk rantai di titik pertama (bukan unit masuk stasiun pertama, yang kosong bila stasiun pertama dilompati). Bahan berbasis unit masuk dan produk KW memakainya.
- E3 `REND_EF[p,s]`: rendemen efektif. Rendemen kosong berarti penuh; tahap yang tidak dilalui juga penuh. Dipakai rantai, keluaran, susut, dan `CEK_REND`. Isian rendemen yang terisi dipakai apa adanya, jadi hasil data lama tidak berubah. `CEK_REND` tidak memeriksa tahap yang tidak dilalui.
- `KAP_BULAN_EFEKTIF[s]` = `JAM_EFEKTIF` × `KAP_JAM`. `CEK_KAP_UNIT` membandingkan input dengan kapasitas ini, jadi shift tambahan yang dibuka ikut dihitung. `KAP_BULAN` tetap kapasitas shift dasar. Akibatnya hanya `CEK_KAP_UNIT` di bulan yang membuka shift tambahan yang berubah.

**Cara mengisi.** Tandai `YA` hanya untuk pasangan produk dan stasiun/tahap yang tidak dilewati. Isian per unit (jam, energi, reject, rendemen) di sel itu boleh dibiarkan; isian itu tidak lagi dipakai. Isian pengganjal yang kini bisa dicabut: `kerja/RUTE-PRODUK.md`.

**Workbook.** `TIDAK_LEWAT` tampil di Asumsi hanya bila terisi (susunan `TEKS_HIDUP`), dan rumus Excel merujuk sel itu secara hidup (`="YA"`); mengosongkannya di Excel mengembalikan hasil tanpa rute. `LEWAT`, `INPUT_RANTAI`, dan `REND_EF` dilebur ke rumus pemakainya.

**Uji.** `backtest/uji_rute.py` (PRD-03 untuk E2, PRD-01 untuk E3; harapan dari hitungan tangan penyusun KUNCI lewat `backtest/harapan_rute.py`, ditulis sebelum mesin dijalankan; mutasi dengan `--mutasi`); `model/uji_rute_workbook.sh` (workbook dengan rute terisi dan dikosongkan di Excel, lawan mesin); `alat/banding_rute.py` (netral terhadap garis dasar semua paket rekaan, kecuali `CEK_KAP_UNIT` di bulan dengan shift tambahan terbuka).

**Belum.** Rute di E1 (aktivitas gudang) tidak dibuat: arusnya dibobot per aktivitas, bukan rantai per produk, dan daftar celah belum memuat kasusnya. Pengganjal di data rekaan belum dicabut. Kapasitas unit E2 dengan shift tambahan baru teruji lewat banding garis dasar, belum lewat kunci hitung tangan.

## 15. Fase 7 lanjutan: sisa celah dari pencabutan pengganjal

**Masalah.** Pencabutan isian pengganjal (Des 2026) menyisakan celah: tarif memo yang membagi tanpa penjaga (`L3.PRD17.PENY_CETAKAN_UNIT`); mesin membuat anggota semu dari kalimat catatan baris DIMENSI; `CEK_JAM_ORANG` tidak menghitung operator shift tambahan yang sudah dibuka; tarif borongan hanya per stasiun atau tahap; catatan rendemen lapis khusus yang masih berkata "kosong berarti tidak dilalui"; pembangkit workbook membuang diam-diam baris yang membagi nol secara statis. Rincian: `kerja/SISA-CELAH.md`.

**Penjaga tarif memo (`tambal_penjaga.py`, §13).** `L3.PRD17.PENY_CETAKAN_UNIT` dan `L3.PRD57.DEV_BOE` (tarif memo per unit, tidak sampai laporan) dijaga kelas a dengan bentuk yang sama, lewat `alat/data/penjaga.csv`. Aturan `alat/analisis_pembagi.py` diperbaiki: pembagi berpola masa atau cadangan dianggap "uang per masa" hanya bila sampai laporan.

**Anggota dimensi (mesin, `mesin/MESIN.md` §3.1).** Bila masukan punya `anggota.csv`, dimensi yang tidak tercantum di sana tidak punya anggota (kosong). Catatan DIMENSI hanya menjadi daftar anggota bila masukan tidak punya `anggota.csv` sama sekali (registry mini, uji unit).

**Blok sisa (`tambal_sisa.py`, sesudah `tambal_rute.py`; netral bila tidak diisi).**
- E2 dan E3 `JAM_ORANG_EFEKTIF[s]` = `JAM_ORANG_TERSEDIA` ditambah operator shift tambahan yang dibuka (`SHIFT_AKTIF` × `ORANG_PER_LINI` × `LINI` × `JAM_SHIFT` × hari kerja). `CEK_JAM_ORANG` memakainya, sejalan dengan `CEK_KAP_UNIT` (§14). `JAM_ORANG_TERSEDIA` dan `HC_STASIUN` tetap shift dasar.
- E2 dan E3 `TARIF_BORONG_PRODUK[p,s]` (ASUMSI): tarif borongan produk di stasiun atau tahap; kosong berarti tarif stasiun `TARIF_BORONG[s]`. `TARIF_BORONG_SELISIH[p,s]` = tarif produk dikurangi tarif stasiun bila diisi, selain itu tanpa selisih. `UPAH_VARIABEL` menambah jumlah keluaran borongan × selisih; E2 `UPAH_VAR_PRODUK` memakai tarif stasiun ditambah selisih. Hanya berlaku di stasiun atau tahap berbasis BORONG. E3 tetap membagi seluruh SDM langsung menurut jam orang (§11).
- Catatan lapis khusus `L3.OPS78.REND_PCT_E3`, `L3.PRD10.REND_TAHAP`, `L3.PRD61.JAM_MESIN_UNIT_PS` disamakan dengan §14: kosong berarti rendemen penuh; tahap atau stasiun yang tidak dilalui ditandai di penanda rute engine. Hanya teks.

**Workbook.** Pembagian dengan pembagi nol statis tidak lagi menjadi nol diam-diam: sel itu tampil sebagai galat (`#N/A`), dan jumlah baris bergalat ikut `Jumlah cek`. `TARIF_BORONG_PRODUK` tampil di Asumsi hanya bila diisi; `TARIF_BORONG_SELISIH` dilebur ke rumus pemakainya. Mengubah nilai tarif produk yang terisi di Excel langsung dihitung ulang; mengosongkan atau mengisi sel yang semula kosong butuh bangun ulang workbook (sama dengan rendemen kosong E3), dan tarif produk yang diisi nol dibaca kosong oleh pembangkit.

**Uji.** `backtest/uji_sisa.py` (PRD-03 untuk E2, PRD-01 untuk E3; harapan hitung tangan dari KUNCI ditulis sebelum mesin dijalankan; mutasi dengan `--mutasi`); `mesin/uji/uji_mesin.py` kasus k22; `model/uji_galat_statis.py`; `model/uji_borong_workbook.sh`; `alat/banding_sisa.py` (netral terhadap garis dasar semua paket rekaan).

**Belum.** `HC_STASIUN` (kebutuhan operator untuk cek operator lapis umum) belum menghitung shift tambahan. Baris kemasan terpisah PRD-14, PRD-21, PRD-23 belum dibuat (usulan di `kerja/SISA-CELAH.md`). Kunci tangan `CEK_JAM_ORANG` dan tarif borongan per produk hanya di PRD-03 dan PRD-01.

## 16. Fase 7 lanjutan: peta bahan dapur ke produk gudang (OPS-33)

**Masalah.** `L3.OPS33.KIRIM_KE_DAPUR` (dimensi produk gudang `p`, engine persediaan) merujuk pembelian bahan dapur berdimensi `m` (engine BOM) tanpa peta `p` ke `m`, dan `L3.OPS33.HARGA_TRANSFER` (dimensi `m`) merujuk biaya per unit gudang berdimensi `p`. Mesin memberi galat indeks tak terikat apa pun datanya, sehingga OPS-33 tidak bisa dihitung.

**Penghubung (`tambal_ops33.py`, sesudah `tambal_sisa.py`; netral bila tidak diisi).**
- `L3.OPS33.PRODUK_ASAL[m]` (ASUMSI teks): nama anggota produk gudang yang memasok bahan dapur itu. Pola atribut anggota yang sudah ada (`L2.E4.KANDANG_H[h]` berisi anggota `s`, `L2.E7.PEMILIK[r]` berisi anggota `c`). Tiap bahan paling banyak bersumber dari sebuah produk; sebuah produk boleh memasok beberapa bahan. Diisi hanya untuk bahan yang `ASAL_BAHAN`-nya transfer internal.
- `KIRIM_KE_DAPUR[p]` = jumlah `BELI_UNIT` bahan dapur yang `PRODUK_ASAL`-nya `p` (saringan `[m: L3.OPS33.PRODUK_ASAL=p]`), dibagi faktor skenario volume seperti sebelumnya.
- `HARGA_TRANSFER[m]` = jumlah `HPP_UNIT` gudang atas produk `p` yang menjadi `PRODUK_ASAL` bahan `m` (saringan `[p: L3.OPS33.PRODUK_ASAL=p]`; karena tiap bahan punya paling banyak satu produk asal, tepat satu suku), dibagi faktor skenario bahan seperti sebelumnya.
- Kosong berarti bahan tidak dipasok gudang: tanpa kiriman dan tanpa harga transfer (nol, bukan galat). Bahan INTERNAL tanpa peta terlihat di `CEK_BAHAN_KELUAR_MASUK`.
- Tidak ada perlakuan akuntansi baru: kanal dapur outlet tetap transfer internal (`PORSI_INTERNAL`), dieliminasi sekali di lapis umum seperti paket multi-engine lain. Mesin, validator, dan pembangkit workbook tidak diubah; saringan atribut dengan huruf sudah didukung.

**Workbook.** Rumus kiriman dan harga transfer dibentuk menurut peta saat workbook dibangun (atribut statis, sama dengan atribut anggota lain); mengubah peta butuh bangun ulang workbook. Harga transfer merujuk biaya gudang secara hidup.

**Uji.** `backtest/uji_ops33.py` (harapan kiriman, harga transfer, eliminasi, pendapatan konsolidasi, dan selisih laba dihitung tangan sebelum mesin; varian kenaikan harga gudang, peta dikosongkan sebagian, dua bahan satu produk, skenario bahan, skenario volume; `--mutasi`); `model/uji_ops33.sh`, `model/uji_ubah_ops33.py`; `mesin/uji_neraca_dim.py` (domain atribut berhuruf tidak lagi ditimpa huruf yang hanya terikat `JUMLAH_x`).

**Belum.** Gudang tanpa kegiatan sama sekali (peta dikosongkan semua) memicu bagi nol `L2.E1.UPAH_PRODUK` (kelas b tanpa pos sisa, §13). Memo biaya resep dan skenario volume ganda diperbaiki di §17; bahan INTERNAL tanpa produk asal tetap berharga nol.

## 17. Fase 7 lanjutan: sisa registry (paket kerja ketujuh)

**Tambal (`tambal_sisa7.py`, sesudah `tambal_ops33.py`; netral bila tidak diisi).** Rincian dan bukti: `kerja/SISA-REGISTRY-7.md`.
- **Kebutuhan operator dengan shift tambahan (E2, E3).** `HC_STASIUN` = orang per lini × lini × (shift dasar + `SHIFT_AKTIF`), sejalan dengan `CEK_KAP_UNIT` (§14) dan `CEK_JAM_ORANG` (§15). `JAM_ORANG_TERSEDIA` tetap shift dasar dan tidak lagi lewat `HC_STASIUN`. Yang berubah hanya kebutuhan operator, ekspornya, dan cek operator lapis umum di bulan yang membuka shift tambahan.
- **Kemasan lain (lapis khusus PRD-14, PRD-21, PRD-23).** `KELOMPOK_KEMASAN[m]` (teks `KEMASAN_LAIN`) menandai bahan kemasan lain; `KEMASAN_LAIN_UNIT[p,m]` = pemakaian per unit keluar bagus (termasuk pecah); `KEMASAN_LAIN_RESEP` meneruskannya ke resep engine hanya untuk bahan bertanda (E2 `RESEP`, E3 `RESEP_KELUAR`); E2 `BASIS_KEMASAN_LAIN` memaksa basis pakai bahan itu `BAGUS`. Anggota kemasan yang sudah punya pengisi anggota tetap tetap memakainya. Isian lama yang mewakili kemasan lain (pcs per karton kain jadi, panjang drum panel dan lampu, isi sak curah dan bata) dapat dikosongkan sesudah bahan baru diisi; data rekaan belum diubah.
- **Penjaga pembagi.** `L2.E8.TERSERAP_PCT` dijaga (tanpa jam kapasitas seluruh upah langsung ke bench). Tujuh pembagi di CEK lapis khusus dijaga dengan bentuk baku §13.
- **OPS-33.** Porsi makan di tempat dibagi faktor skenario volume (cover sudah bersekenario); memo biaya resep per porsi memakai harga bahan engine untuk semua bahan.

**Validator.** CEK boleh memuat konstanta nol hanya sebagai cabang tidak dari penjaga baku `JIKA(d, a / d, L1.0.NOL)`: syarat persis sama dengan pembagi, pembagian di tingkat atas argumen kedua, tanpa konstanta nol lain. Bentuk lain tetap ditolak (`uji_periksa.py`: satu kontrol positif, enam mutasi negatif).

**Uji.** `backtest/uji_sisa7.py` (harapan hitung tangan dari KUNCI dan isian uji, ditulis sebelum mesin; `--mutasi`); `alat/banding_sisa7.py` (netral terhadap garis dasar 80 paket; selisih yang diizinkan dihitung ulang persis).

**Belum.** Bahan INTERNAL OPS-33 tanpa produk asal tetap berharga nol (keputusan pemilik). 63 pembagian uang tanpa pos sisa: usulan di `kerja/PENJAGA-PEMBAGI.md` §6. Rumus yang dicurigai salah dan sisi pembeli antar-engine: memo `kerja/RUMUS-DICURIGAI.md`. Isian teks baru (penanda kemasan lain, rute, peta) butuh bangun ulang workbook.

## 18. Revisi 10, tahap 1: utang gaji, PPN, dan akun lawan (E8, E10, E12)

**Tambal (`tambal_revisi10.py`, sesudah `tambal_sisa7.py`).** Berbeda dari §11 sampai §17, tahap ini mengubah angka di paket yang kena. Rincian, dampak, dan bukti: `kerja/REVISI-10.md`. Lapis umum tidak disentuh.
- **Utang gaji tenaga langsung hanya di lapis umum (R-b01).** `L2.E8.UTANG_GAJI`, `L2.E8.HARI_UTANG_GAJI`, dan akun `K8_UTANG_GAJI` dihapus. `L1.9.UTANG_GAJI[k=LANGSUNG]` sudah memuat gaji bulanan dan upah variabel engine. Hari terutang diisi di `L1.9.HARI_BAYAR_GAJI`.
- **PPN keluaran E8 terutang saat uang muka diterima (R-b02).** `IF_DASAR_PPN` = (tagihan + uang muka diterima) × (1 - porsi internal). `IF_DASAR_PIUTANG` tidak memuat uang muka. Pola yang sama dengan E5, E7, dan E10. Saldo pembuka uang muka dianggap sudah dipungut PPN-nya sebelum horizon.
- **PPN di piutang E12 mengikuti dasar PPN (R-b03).** `PPN_PIUTANG[c]` = dasar PPN × porsi kredit × porsi kena PPN × tarif. `IF_DASAR_PIUTANG` = (tagihan kredit + PPN itu) ÷ (1 + porsi kena × tarif), karena lapis umum mengalikan faktor yang sama. Baris itu setara nilai sebelum PPN, bukan nilai tagihan apa adanya. Kanal prinsipal tidak berubah.
- **Penagihan ulang perjalanan E8 (R-b05)** dikalikan porsi unit ditagih terhadap unit dikerjakan.
- **Akun lawan di TB, tanpa mengubah laporan.** `L2.E8.BIAYA_BAHAN` berakun `K8_HPP` (R-b08). Kapitalisasi pengembangan E8 (`KAPITAL_SDM_TL`, `KAPITAL_STAF`; R-b09) dan E10 (`KAPITAL_PENGURANG`; R-b10) masuk akun baru `KAPITALISASI_BIAYA` "Pengurang beban – biaya dikapitalisasi ke aset", bersaldo normal kredit. Pengisi biaya perbaikan garansi OPS-63 dan PRD-60 berakun sama dengan sel tujuannya (R-b13, R-a21), sehingga mesin tidak mencatatnya dua kali.
- **Saldo pembuka aset pengembangan E8 (R-b17).** `SISA_MASA_PENGEMBANGAN` diisi: saldo pembuka diamortisasi garis lurus, berhenti saat habis. Kosong: tidak diamortisasi (netral). Beda dengan E2, yang memakai masa amortisasi bila sisa masa kosong.

**Aturan yang ditarik.** Pengisi lapis 3 bernilai Rp ke sel berakun wajib memakai akun dan jenis arus yang sama dengan sel itu; bila beda, mesin membukukan dua kali. Biaya yang dipindah dari akun beban lapis umum ke aset wajib punya baris ARUS berakun pengurang beban.

**Belum.** Akun reklasifikasi yang mencatat ulang gaji atau pool (`BENCH`, `IDLE`, beban penelitian E10) masih menunggu keputusan pemilik. Kapitalisasi E2 (blok pengembangan), E5, dan E11 belum punya akun lawan; E7 selesai di §19.

## 19. Revisi 10, tahap 2: armada, kontrak, dan lapis khusus perdagangan (E6, E7, lapis 3 E1)

**Tambal (`tambal_revisi10b.py`, sesudah `tambal_revisi10.py`).** Mengubah angka di paket yang kena. Rincian, dampak, dan bukti: `kerja/REVISI-10b.md`. Lapis umum dan masukan tidak disentuh; tidak ada baris yang dihapus.
- **Unit kelolaan yang dilepas berhenti disusutkan (E6, R-a16).** `PORSI_LEPAS[v]` = unit dilepas ÷ unit kelolaan awal bulan, dasar yang sama dengan `BUKU_LEPAS`. Saldo pembuka (`UNIT_BUKA_ASAL`, `UNIT_BUKA_AWAL`) berkurang menurut porsi itu. Untuk pembelian model, `CAPEX_SUSUT` = pembelian - `BRUTO_LEPAS` menjadi dasar garis lurus. `PENY_UNIT_BARU` dibatasi nilai buku dan tidak boleh negatif. Unit yang dilepas tidak disusutkan di bulan lepas. Tepat selama horizon tidak melewati umur unit; sesudah itu bagian negatifnya bisa berakhir lebih lambat daripada kohort asalnya.
- **Uang jalan keluar dari overhead tunai (E6, R-a17).** `IF_OVH_TUNAI` tidak memuat `BEBAN_UJ`, karena uang jalan dibayar tunai lewat kasbon. Akrual, utang lain, dan dasar PPN masukan turun; beban pokok tetap.
- **Nilai kontrak dari anggaran terkunci (E7, R-a20).** `KONTRAK_BERLAKU[r]` = bulan kontrak sudah lewat, atau saldo pembuka buku pesanan ada. Sejak bulan sesudah kontrak berlaku, `NILAI_KONTRAK_AWAL` memakai nilai bulan lalu. Nilai kontrak langsung tetap dibaca apa adanya tiap bulan.
- **Akun lawan kapitalisasi E7 (R-a09).** `KAPITAL_SDM_TL` dan `KAPITAL_STAF` ke akun `KAPITALISASI_BIAYA`, pola E8 (§18). Hanya TB.
- **Harga beli per kg basah (PRD-13, R-a01).** Pasangan `BELI_UNIT` yang berupa kg basah adalah `HARGA_BELI_BASAH`; susut kadar air hanya lewat rendemen proses. `HARGA_BELI_KERING` tinggal tampilan. Kadar air terima dan standar kini hanya dipakai `CEK_KADAR_AIR_JUAL`.
- **Jam awak (OPS-27, 28, 29, 30, 35, 36; R-a03).** Pembagi `JAM_AWAK_UNIT` = unit yang ditangani aktivitas muat dan kirim, pasangan pengalinya di `JAM_ORANG`.
- **Backend special bid (OPS-36, R-a04)** hanya atas unit kanal `proyek special bid`. Nama kanal tertulis di rumus.
- **Skenario volume antar-engine (OPS-39, OPS-42; R-a06).** Kuantitas yang mengisi volume engine lain harus sebelum skenario, karena engine penerima mengalikannya lagi (pola OPS-33, §17).
- **Hari piutang OPS-62 (R-b14)** dibagi jumlah pendapatan jasa dan material.

**Aturan yang ditarik.** Rasio yang dikalikan kembali di engine harus memakai penyebut yang sama dengan pengalinya. Baris yang sudah dibayar lewat akun uang muka tidak boleh ikut dasar utang dan akrual.

**Belum.** Baris OPS-36, OPS-39, dan OPS-42 yang memakai nama anggota tetap bernilai nol tanpa galat bila anggotanya diganti nama.

## 20. Revisi 11, tahap a: sisa butir engine dan lapis khusus (E1, E3, E5, E6, E7, E12)

**Tambal (`tambal_revisi11.py`, sesudah `tambal_revisi10b.py`).** Mengubah angka di paket yang kena. Rincian, dampak, dan bukti: `kerja/REVISI-11.md`. Lapis umum tidak disentuh.
- **Utang kontraktor konsesi (E5, R-b06)** paling besar saldo awal + tagihan bulan ini termasuk PPN, jadi setoran ke kontraktor tidak pernah negatif.
- **Uang muka prinsipal (E12, R-b04).** `GTV_P_TUNAI[c]` = nilai transaksi prinsipal × (1 - porsi kredit) menjadi dasar `UM_PELANGGAN`. Bagian kredit masuk piutang saja.
- **Piutang klaim (E6, R-a15)** = klaim bulan ini × min(1; hari klaim ÷ hari kalender) + klaim bulan lalu × min(1; kelebihan hari ÷ hari kalender bulan lalu). Bulan pertama tanpa suku kedua: saldo pembuka dianggap cair. Umur klaim paling lama bulan ini ditambah bulan lalu; `CEK_HARI_KLAIM` negatif bila hari klaim lebih panjang.
- **Hak ambil-atau-bayar bahan (E3, R-a11).** `BAYAR_`, `PAKAI_`, `HANGUS_HAK_BAHAN` (isian, kosong berarti tidak ada) dan `SALDO_HAK_BAHAN`. Saldo adalah aset operasi (akun `K3_HAK_BAHAN`), pembayarannya arus kas operasi; pemakaian dan bagian hangus masuk beban pokok (akun `K3_BEBAN_HAK_BAHAN`) dan tidak ditambahkan kembali di EBITDA. Pembayaran masuk dasar PPN masukan saat dibayar. PRD-80 mengisinya; `CAPEX_TOTAL`, `DEPLESI_TOTAL`, dan `TOTAL_KOMP` tinggal katalis dan turnaround.
- **Bobot biaya gabungan (PRD-80, R-a12)** dinormalkan dengan umpan masuk unit (`INPUT_GABUNG`), kuantitas yang sama dengan pengalinya, sehingga jumlah umpan tetap utuh.
- **Gas bakar (PRD-80, R-a13)** tidak ikut indeks inflasi; harga dibagi indeks karena engine mengalikannya kembali.
- **Tarif kontrak berindeks (OPS-44, R-a18).** Perubahan tarif hanya berlaku untuk volume yang belum dikerjakan di awal bulan; tambahan volume kontrak dinilai dengan tarif bulan itu. Tarif yang sama mengisi `L2.E7.HARGA_VO` (R-a19).
- **Upah borongan per produk (PRD-66, R-a08).** `TARIF_PAK_BORONG[p]` mengisi `L2.E2.TARIF_BORONG_PRODUK[p,s=linting]`. Tarif stasiun sengaja kosong: pembangkit workbook membaca tarif produk nol sebagai kosong lalu memakai tarif stasiun, jadi tarif stasiun yang terisi akan membebani produk mesin di workbook.
- **Kompensasi harga (OPS-32, R-a05).** `PP_KUM_UNIT` menjumlah kompensasi sejak awal horizon. Potongan nilai realisasi dibagi biaya rata-rata persediaan, dasar yang sama dengan saldo. `PENURUNAN_HARGA_UNIT` dibaca sebagai penurunan kumulatif yang masih berlaku.
- **Klaim terima (E1, R-a02)** tidak memuat biaya proses sendiri, sama dengan `BELI_RP`.
- **Sisa umur (PRD-59, PRD-77, R-a14)** termasuk bulan ini dan harus diisi berkurang tiap bulan.
- **Laten.** Harga rupiah masuk harga penawaran OPS-35 (R-a07). Pengisi `PORSI_INTERNAL` di PRD-60, PRD-61, PRD-71 dihapus, karena sel itu hanya untuk penjualan antar-engine yang dieliminasi (R-a10). `L2.E7.SDM_TANPA_JAM`: tenaga langsung masuk beban menganggur bila tidak ada jam orang kontrak (R-a22).
- **Memo.** OPS-51 dan OPS-58 tidak menjumlah upah variabel dua kali (R-b15); OPS-30, OPS-34, OPS-36 (R-a23).

**Aturan yang ditarik.** Saldo yang dihitung dari hari tidak boleh melebihi arus yang pernah terjadi. Bobot alokasi dinormalkan dengan kuantitas yang benar-benar dikalikannya. Perubahan harga tidak berlaku surut atas volume yang sudah selesai.

**Belum.** Akun lawan bahan E5 dan kapitalisasi E2, E5, E11 (tahap b). Pembayaran hak bahan belum punya porsi berfaktur sendiri.

## 21. Revisi 11, tahap b: akun lawan di neraca saldo (E2, E3, E4, E5, E11)

**Tambal (`tambal_revisi11b.py`, sesudah `tambal_revisi11.py`).** Tidak ada angka laporan yang berubah; yang berubah hanya akun laba rugi di TB. Rincian dan bukti: `kerja/REVISI-11b.md`. Lapis umum dan masukan tidak disentuh.
- **Biaya konversi diserap.** Gaji, penyusutan, overhead, dan energi tercatat penuh menurut sifat, lalu masuk beban pokok lagi lewat persediaan. `L2.E2.BIAYA_KONVERSI[p]` dan `L2.E3.BIAYA_KONVERSI[p]` (upah + energi + overhead) serta `L2.E4.BIAYA_KONVERSI[h]` (upah + overhead) berakun `BIAYA_DISERAP` "Pengurang beban – biaya konversi diserap ke persediaan dan aset biologis". `BIAYA_PROD` dan `BIAYA_KOTOR` membaca baris itu; nilainya sama.
- **Bahan E5 (R-b07).** `BIAYA_BAHAN_T` dan `BIAYA_BAHAN_Q` berakun `HPP`, karena E5 tidak punya persediaan jadi.
- **Bunga dikapitalisasi (R-b11, R-b12).** `L2.E5.BUNGA_KAPITAL` dan `L2.E11.BUNGA_KAP_PENGURANG` berakun `KAPITALISASI_BUNGA` "Pengurang beban bunga – bunga dikapitalisasi ke aset".
- **Kapitalisasi pengembangan E2 (R-a09)** memakai pola E7 dan E8: `KAPITAL_SDM_TL` dan `KAPITAL_STAF` ke `KAPITALISASI_BIAYA`. Overhead proyek E11 (`OVH_KAP_PENGURANG`) memakai akun yang sama.
- **E11.** `IDLE` = jumlah pool - `OVH_KAP_PENGURANG`. Hitungan lama menurut daya serap pindah ke `OVH_TAK_SERAP` dan menjadi pembanding di `CEK_ALOKASI`.

**Aturan yang ditarik.** Jumlah akun laba rugi TB + laba bersih kumulatif = jumlah akun reklasifikasi. Akun reklasifikasi: `IDLE`, `K8_BENCH`, `K14_BEBAN_RD`, overhead proyek tidak terserap E11, dan `BEBAN_BERSAMA` E9. Engine baru yang memasukkan biaya ke persediaan atau aset wajib punya baris pengurang beban. Uji tetap: `alat/banding_revisi11b.py`.

**Belum.** Akun reklasifikasi mencatat ulang biaya yang sudah ada menurut sifat dan menunggu keputusan pemilik.
