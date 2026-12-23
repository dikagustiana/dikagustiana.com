# LAPORAN P8: kesiapan rilis TB-BP-IDX

Peninjau: penasihat. Tidak ada berkas di `/home/claude/kerja`, `/home/claude/alat`, `/home/claude/kartu`, `/tmp/rilis`, atau `/mnt/user-data` yang diubah. Semua salinan, mutasi, dan log ada di `/tmp/fable8`.

Jawaban pendek untuk pemilik: **siap dirilis sebagai USULAN setelah lima perbaikan kecil di dokumen dan perakit (tidak ada yang menyentuh isi registry); belum siap back test; belum siap klien.**

## 0. Yang diperiksa dan batasnya

- Objek: `/tmp/rilis/TB-BP-IDX` (1.019 berkas). Isi zip `/mnt/user-data/outputs/RILIS-TB-BP-IDX.zip` identik dengan folder itu (diff kosong).
- `/home/claude/kerja` **tidak lagi sama** dengan rilis: ada proses lain yang menulis ulang `kerja/bp` dan `kerja/peta` pada 15 Des 12:43 UTC saat saya bekerja. Isi `bp` sama, 4 berkas PETA berbeda (OPS-64, PRD-57, PRD-59, PRD-80). Karena itu semua uji saya jalankan pada salinan rilis `/tmp/fable8/R`, bukan pada `kerja`.
- Dijalankan sendiri: validator di 80 paket; `multi_lebar.py` di 80 paket (salinan) dan skrip asli `/home/claude/kerja/uji/multi_lebar.py` di 12 paket acak (7 baru, 5 lama); `neraca_skalar.py` dan `beda_awal.py L1.1.KURS` di 80 paket; `uji_periksa.py` (aman: ia menyalin paket ke folder sementara); `cek_spec.py` di 24 spec; bangun ulang penuh di lokasi lain (`/tmp/fable8/B`) tiga kali; 27 mutasi salah; pindaian nama dan angka di seluruh rilis; 60 baris lapis 3 dibaca terhadap langkah spec.
- Tidak dilakukan: membaca skrip kuli baris per baris; memeriksa ulang temuan SEBAIKNYA P7 satu per satu selain yang disebut di bawah; menilai kebenaran pajak.

## 1. Vonis tiga tingkat

| Tingkat | Vonis | Sudah terpenuhi (bukti) | Belum |
|---|---|---|---|
| (a) USULAN untuk ditinjau pemilik dan dipakai sebagai bahan | **Siap setelah 5 perbaikan kecil** (bagian 2) | 80/80 validator 0 gagal; 80/80 neraca satu bulan; 80/80 beda_awal kurs; 80/80 multi-periode; uji negatif 61/61; cek_spec 24/24; pindaian nama klien, kode emiten, merek, kota bersih; zip = folder rilis; bangun ulang di lokasi lain menghasilkan `bp` dan `paket` identik byte per byte dengan rilis | BACA-DULU mengklaim bisa dibangun ulang dari isinya, kenyataannya tidak; daftar akun per paket bukan per sub-industri; beberapa dokumen tidak sinkron; PETA tidak deterministik |
| (b) Siap back test dengan data aktual | **Belum** | Kerangka, antarmuka, dan arah jurnal engine sudah ditinjau P6 dan P7; 7 WAJIB P7 tertutup | Tidak ada mesin hitung berdimensi, tidak ada pembangkit TB atau workbook, tidak ada uji REKAAN dengan KUNCI. 20 dari 27 mutasi salah saya lolos semua uji, termasuk pembalikan 5 perbaikan P7 |
| (c) Siap dipakai klien | **Belum, jauh** | – | Semua syarat (b), lalu hasil back test nyata per engine, konfirmasi pajak, 8 keputusan pemilik, P7-13 sampai P7-16, dan bentuk pakai (workbook) |

### Hasil verifikasi klaim rilis

| Klaim di BACA-DULU / TINJAUAN | Hasil saya |
|---|---|
| 80 dari 80 lulus validator | Benar (salinan rilis, 0 gagal di semua) |
| Uji negatif 61 dari 61 | Benar. Catatan: 58 mutasi + 3 uji dasar, bukan "61 mutasi" |
| Neraca skalar, beda_awal kurs 80 dari 80 | Benar |
| Multi-periode isian lebar 80 dari 80 | Benar. Selisih relatif terburuk 2,6e-10 (PRD-24, aset 2,7e16), hanya 4 kali di bawah ambang lulus 1e-9; itu galat pembulatan pada isian yang meledak, bukan ketidakseimbangan, tetapi ambangnya tipis |
| cek_spec 24 dari 24 | Benar, **hanya setelah** `larangan.txt` ditaruh di samping `cek_spec.py`; dari rilis apa adanya skrip berhenti dengan FileNotFoundError |
| Pindaian nama terlarang bersih | Benar untuk daftar larangan (19 nama, 6 kode). Pindaian saya yang lebih lebar (token empat huruf kapital, kata berhuruf besar di tengah kalimat, nama grup, kota, merek) juga tidak menemukan nama klien atau emiten |
| `bangun_semua.sh` membangun ulang dari sumber | **Tidak benar dari isi rilis saja** (bagian 2 butir 1) |

### Status temuan WAJIB P7

| Temuan | Status | Bukti | Dijaga uji? |
|---|---|---|---|
| P7-1 kemasan beredar | Tertutup | `L2.E3.IF_PENY_LAIN` memuat `KEM_HAPUS_RP`; PRD-65 lulus multi-periode | Ya (N01 tertangkap multi-periode) |
| P7-2 poin ditebus | Tertutup | `L2.E12.PDPT_POIN = POIN_HANGUS[c]`; akun dan FSLI diganti | Tidak (N02 lolos semua) |
| P7-3 biaya bersama E9 | Tertutup | `L2.E9.BEBAN_BERSAMA` berakun, `IF_HPP` menunjuk ke sana | Ya, validator (N03); varian halus tidak (N03b) |
| P7-4 koreksi fiskal dividen | Tertutup | `KOREKSI_TOTAL` memakai `DIV_PDPT` | Tidak (N04) |
| P7-5 `BEBAN_JUAL_NONKAS` | Tertutup di E10, E11, E12 | Ketiga ekspor terisi; lapis 1 mengurangkannya dari `DASAR_BELI_LAIN` | Tidak (N05, N05b, N09, N25) |
| P7-6 "hanya penyajian" | Tertutup untuk (a) dan (c); (b) tidak dikerjakan | Daftar id tetap `PENYAJIAN`; mutasi M01 masuk uji negatif; N19 tertangkap. Uji invarians numerik tidak ada | Sebagian |
| P7-7 multi-periode jadi syarat | Tertutup sebagian | `uji/multi_lebar.py` ada dan dipanggil `uji_semua.sh`. `kartu/ATURAN-F5.md` baris 45 masih menulis syarat selesai tanpa multi-periode; isian terarah per engine tidak dibuat | – |
| P7-8 "dibaca engine" (SEBAIKNYA) | Daftar id tetap: ya (N20 tertangkap). Hash lapis 1 dan gagal bila skenario mati: tidak (N07, N09, N21 lolos) | | |
| P7-14a PPh final lebih setor | Tertutup | `MAKS` di `L1.15.MK_ASET` dan `MK_LIAB` | Tidak (N06, N06b) |
| P7-12, P7-24, P7-10a/b, P7-11, P7-17, P7-18a/c, garis lurus konsesi, harga transfer bibit | Ada di registry sesuai log | Baris saya baca satu per satu | Tidak (N10, N11, N12, N14, N15, N17, N24) |

Perbaikan P7 tidak membuka ketidakseimbangan baru: semua 80 paket tetap seimbang di tiga uji. Satu cacat kecil baru di bagian 4 (pembagi nol `KEM_NBV_UNIT`).

## 2. Harus sebelum rilis tingkat (a)

Semua kecil. Tidak ada yang mengubah isi registry.

1. **BACA-DULU mengklaim rilis bisa dibangun ulang; dari isinya saja tidak bisa.**
   - Lokasi: `BACA-DULU.md` bagian "Yang tidak ikut" dan "Menjalankan"; `alat/bangun_semua.sh`; 44 berkas `.py`/`.sh` di `alat/` dan `uji/`.
   - Bukti: bangun di `/tmp/fable8/B` dengan hanya menambah tiga berkas yang disebut BACA-DULU (`spec56.json`, `scan.json`, `larangan.txt`) dan mengganti awalan jalur. Berhenti empat kali berturut-turut: folder `k13work` tidak ada (bangun_K13 baris 513); `k16work/PETA-OPS-67.asli.csv` tidak ada (bangun_K16 baris 636); `k23work/PETA-OPS-68/70/73.asli.csv` tidak ada (bangun_K23); `specs56/list56.json` tidak ada (gabung_spec, rakit_paket). Setelah lima bahan itu dipasok, bangun selesai: 80 paket 0 gagal, `bp` dan `paket` identik dengan rilis. Selain itu: semua skrip memakai jalur mutlak `/home/claude/...`; `cek_spec.py` mencari `larangan.txt` di foldernya sendiri; folder `peta/` adalah masukan sekaligus keluaran (tanpa PETA rilis, bangun_K2 gagal di PETA-PRD-17).
   - Perbaikan minimum (kecil): tulis di BACA-DULU daftar lengkap yang tidak ikut (tambah `list56.json`, empat PETA asli K16 dan K23, folder kerja K13), bahwa jalur skrip mutlak ke `/home/claude`, dan bahwa `peta/` ikut menjadi masukan. Perbaikan benar (sedang): pindahkan keempat PETA asli ke `alat/kuli/K16|K23/peta_asli` seperti K3 dan K8, sertakan `list56.json` (isinya hanya kode, engine, status), dan ganti jalur mutlak dengan jalur relatif terhadap letak skrip.

2. **Daftar akun tiap paket adalah gabungan seluruh 405 akun, bukan akun sub-industri itu.**
   - Lokasi: `alat/rakit_paket.py` (menggabung `akun-tb-usulan.csv` dan semua `akun-tambahan-*.csv`); `paket/*/akun-tb-usulan.csv`.
   - Bukti: semua 80 paket berisi tepat 405 akun; dari 32.400 baris akun, 22.358 (69%) tidak dirujuk registry paketnya. Paket roti memuat akun hak konsesi dan poin loyalitas.
   - Perbaikan (kecil): di `rakit_paket.py` tulis hanya akun lapis 1 ditambah akun yang dirujuk `akun_penampung` paket itu. Validator tidak terpengaruh (ia hanya menuntut akun yang dirujuk ada). Atau, kalau sengaja, tulis di BACA-DULU bahwa daftar akun adalah daftar induk.

3. **Kata "paket siap pakai" di BACA-DULU bertentangan dengan status.**
   - Lokasi: `BACA-DULU.md` baris `paket/<KODE>/`.
   - Bukti: tidak ada pembangkit TB atau workbook, tidak ada berkas TB berkolom saldo; daftar akun hanya `kunci,nama,lapis,jenis`; rumus ditulis dalam tata bahasa sendiri yang belum punya mesin hitung selain evaluator acak.
   - Perbaikan (kecil): ganti menjadi "satu paket registry per sub-industri (usulan; belum bisa dihitung)", dan tulis satu kalimat tentang apa yang bisa dan belum bisa dilakukan dengan paket.

4. **Dokumen tidak sinkron.**
   - `bp/BP-SKEMA.md` §1 menulis 37 kunci antarmuka; paket berisi 38 (`BEBAN_JUAL_NONKAS`).
   - `bp/BP-SKEMA.md` §9 menulis "61 mutasi"; yang benar 58 mutasi dan 3 uji dasar.
   - `bp/BP-SKEMA.md` §5 berisi 17 aturan; validator memakai nomor sampai 26 dan menyebut diri v3 sedangkan judul skema v2. §4 belum memuat nilai atribut baru (sudah dicatat P7-22).
   - `kartu/ATURAN-F5.md` baris 45: syarat selesai belum memuat multi-periode.
   - `uji/sensitivitas.py` rusak: `sys.path` menunjuk `/home/claude/uji` yang tidak ada (ModuleNotFoundError), padahal disebut di §9.
   - BACA-DULU menulis "tidak ada angka": 24 spec baru memuat sekitar 20 angka contoh operasional (misalnya di OPS-69 cadangan anggaran, komisi agensi, porsi amortisasi tayang pertama; OPS-70 aturan poin dan jendela retur; OPS-74 target SLA dan umur manfaat; OPS-76 hari tunggakan dan umur aset). Bukan data klien, tetapi klaimnya tidak tepat.
   - Perbaikan (kecil): betulkan enam butir itu; untuk angka contoh, hapus atau ubah klaim menjadi "tidak ada angka di registry".

5. **PETA tidak deterministik.**
   - Lokasi: skrip kuli yang memilih `bagian_bp` dengan `max(set(bag), key=bag.count)` (contoh `alat/kuli/bangun_K19.py` baris 755).
   - Bukti: tiga bangun ulang menghasilkan 5 sampai 6 PETA yang berbeda dari rilis pada kolom `bagian_bp` dan `nama_bagian` (OPS-68, OPS-70, PRD-57, PRD-59, PRD-80; di `kerja` juga OPS-64). Urutan `set` string berubah tiap proses.
   - Perbaikan (kecil): pemutus seri tetap, misalnya `max(sorted(set(bag)), key=bag.count)`, lalu bangun ulang dan rilis PETA hasil itu.

## 3. Harus sebelum back test

Urut paling parah.

1. **Belum ada yang bisa menghitung model dengan data nyata** (besar). Registry memuat 4.828 RUMUS, 2.483 di antaranya berdimensi dan 735 berselektor anggota atau atribut. Satu-satunya evaluator menciutkan semua dimensi ke skalar, menganggap `KOSONG()` dan `BULAN_PERTAMA()` selalu salah, dan memalsukan `NILAI_KINI` (a × n), `GARIS_LURUS`, `INDEKS_KUMULATIF`, `PILIH_BASIS`, `ARGMAKS`. Back test membutuhkan mesin hitung berdimensi atau pembangkit workbook, pemuat TB ke saldo pembuka, dan uji neraca pembuka. Ini sudah tercatat BELUM; saya menegaskan bahwa tanpa ini back test tidak bisa dimulai sama sekali.

2. **Uji REKAAN dengan KUNCI hitung tangan per engine** (besar; 12 engine dan blok tambal). Bukti kebutuhannya: 20 dari 27 mutasi salah saya lolos validator dan ketiga uji neraca. Termasuk pembalikan perbaikan P7-2, P7-4, P7-5, P7-14a, P7-17, P7-10a, P7-12, tanda koreksi fiskal E11, amortisasi garis lurus yang dikali bukan dibagi (N12), dan eliminasi transfer bibit yang dimatikan (N14). Artinya perbaikan putaran P7 saat ini benar karena dikerjakan benar, bukan karena ada penjaga.

3. **Uji neraca buta terhadap seluruh pos modal kerja** (sedang). Arus kas operasi diturunkan dari perubahan `MK_ASET` dan `MK_LIAB`, jadi pos apa pun yang dibuang dari sana hanya berpindah ke kas dan neraca tetap seimbang. Bukti: N06 (aset PPh final lebih setor dibuang dari `MK_ASET`): saldo terbukti negatif di uji (−17; −6.996), `CEK_NERACA` tetap nol. Yang sama berlaku untuk semua `IF_ASET_OPS_LAIN`, `IF_LIAB_OPS_LAIN`, persediaan. KUNCI harus memuat angka kas, bukan hanya cek seimbang.

4. **Cakupan uji multi-periode berlubang** (sedang). 393 dari 11.172 baris berakun (3,5%) bernilai nol di semua 24 putaran × 4 bulan. Yang penting: stok barang jadi selalu nol di uji untuk semua paket E2 dan E3 (35 paket), sehingga afkir, cukai barang hapus, cukai melekat, dan blok cadangan penurunan nilai persediaan yang baru (K18) tidak pernah bergerak; begitu juga blok persediaan usang E7 (K20), `L2.E10.SALDO_PERANGKAT`, `L2.E6.PENY_UNIT_BUKA`, `L2.E12.UM_PELANGGAN`. Bukti: N18 (beban penurunan nilai ditambahkan ke tambah-balik penyusutan) lolos karena nilainya nol. Perlu isian terarah per engine (sudah disarankan P7-7, belum dibuat). Daftar per paket: jalankan `/tmp/fable8/cover.py <paket> -v`.

5. **Dimensi tidak pernah diuji** (masuk butir 1 dan 2). N16: selektor `k=STAF_PABRIK` diganti `k=JUAL` di `L2.E9.IF_SDM_DISERAP` (biaya staf penjualan terbeban ganda) lolos semua uji.

6. **Akun cermin pembanding non-GL, P7-15** (sedang). Dengan GL nyata, CEK atas pembanding non-GL berakun akan membandingkan model dengan GL, bukan dengan bukti luar; hasil back test di baris itu menyesatkan. Selesaikan kelas pembanding non-GL sebelum data aktual masuk.

7. **Skenario dan upah harian bisa mati diam-diam** (kecil). N07 (`SKEN_VOL` diputus dari E12) dan N21 (`TARIF_JAM_HARIAN` diganti nol di E2 PRD-03, upah harian hilang) hanya menghasilkan INFO. Naikkan menjadi gagal bila paket punya pendapatan atau basis upah JAM.

8. **Lapis 1 di paket tidak dikunci** (kecil). N09: `BEBAN_JUAL_NONKAS` dibuang dari `L1.13.DASAR_BELI_LAIN` di salinan paket, 0 gagal. Saat ini 80 salinan lapis 1 identik (satu md5), jadi cukup validator membandingkan hash dengan `bp/registry-L1.csv`.

9. **Keputusan pemilik dan konfirmasi pajak** yang sudah didaftar di status akhir (8 butir) harus terjawab untuk engine yang akan di-back-test. Untuk back test pertama pilih engine lama yang tidak bergantung pada butir itu.

10. **BELUM yang memengaruhi angka back test bila paketnya dipilih**: P7-10d (PRD-72 sewa), P7-13 (konsesi: arus operasi dan investasi menggelembung), P7-14b–e, P7-16, P7-18b, serta 57 langkah spec berstatus BELUM di PETA.

Saran urutan: mesin hitung dan pembangkit TB dulu pada satu paket lama berengine tunggal (PRD-03 atau paket E1), KUNCI untuk paket itu, baru back test; engine baru menyusul satu per satu.

## 4. Catatan lain

- **Sampel isi lapis 3** (benih acak tetap; OPS-76, PRD-57, PRD-71 baru; OPS-46 lama; 15 baris masing-masing). PRD-57, PRD-71, OPS-46: cocok. Yang lemah: `L3.PRD71.KAP_JAM_TAHAP` di PR-E1.2 (perencanaan batch), `L3.PRD57.JAM_SHIFT_FAS` di PR-E3.1, `L3.OPS46.BIAYA_PER_MINGGU` (overhead lapangan) ditempel ke OP-E4.3 opname progres dan ASUMSI itu berisi `sumber_aktual`. OPS-76: 5 dari 15 dipaksakan: `POOL_PUSAT_DATA_DASAR_E10`, `BASIS_UPAH_E5`, `HARGA_USD_E5` semuanya ke OP-E7.2 (perawatan situs); `KAP_JARINGAN_E10` ke OP-E7.1 (pantau alarm); `BEBAN_JUAL_LAIN_E5` ke OP-E8.1 (penawaran kapasitas).
- **Pola di balik itu**: pada 8 paket baru multi-engine (OPS-74, 70, 76, 78, 63, 69, 73, 68), 85% sampai 100% ASUMSI lapis 3 adalah pengisi polos berakhiran `_E<n>`: meneruskan sel engine satu banding satu, label sama ditambah "– engine …", tanpa `ue_node`, tanpa selektor anggota. Di OPS-74 semua 116 ASUMSI begitu. Langkah spec-nya ditempel menumpuk: OPS-76 punya 27 ASUMSI di OP-E7.2; OPS-68, 70, 74 masing-masing 20 di satu langkah. Kekhususan sub-industri di paket itu hanya ada di anggota dimensi, baris FSLI, dan CEK. Dampak ke PETA terbatas: 4 sampai 7 langkah per paket berstatus TERPETAKAN hanya lewat pengisi polos (OPS-63: 19 dari 70). Untuk tingkat (a) cukup ditulis di TINJAUAN; sebelum klien, langkah pengisi polos perlu ditinjau atau diberi tanda.
- **Nama perusahaan di registry lama**: "PLN" di `L3.OPS40.KWH_PLN`, `L3.OPS56.HARGA_PLN`, `L3.OPS56.KWH_PLN`, `CEK_PEMULIHAN`, dan tiga PETA. Bukan klien; ganti dengan "pemasok listrik" bila aturan nama perusahaan dibaca ketat.
- **Daftar larangan tipis** (19 nama, 6 kode) dan disusun ulang, mungkin tidak sama dengan versi asli. Pindaian lebar saya tidak menemukan apa pun, tetapi pemilik sebaiknya mencocokkan daftar itu dengan versi aslinya sekali.
- **Cacat kecil baru dari perbaikan P7-1**: `L2.E3.KEM_NBV_UNIT` dijaga `KOSONG(KEM_HARGA)`, sedangkan pembaginya `AWAL(KEM_MILIK) + KEM_BELI`. Harga terisi tetapi belum ada kemasan berarti bagi nol, dan itu mengalir ke `IF_HPP`. Jaga pembaginya.
- **`L2.E9.POSISI_USAHA`** tetap satu-satunya id di daftar penyajian tanpa uji invarians; N03b menunjukkan id itu bisa dipakai memotong beban. Risiko sempit (satu id, satu engine).
- **`L2.E11.KPR_CAIR`** sudah MEMO (P7-24), tetapi validator tidak melarang arus berakun Kas di engine (N15 lolos). Tambah aturan saat pembangkit TB dibuat.
- **Ambang lulus multi-periode** 1e-9 relatif nyaris tersentuh galat pembulatan (PRD-24: 2,6e-10). Batasi rentang isian atau pakai pecahan eksak supaya lulus atau gagal tidak bergantung pada pembulatan.
- **`kerja` sedang berubah**. Sebelum rilis berikut, bekukan `kerja`, bangun sekali, dan buat zip dari hasil itu; saat ini zip (13 Des) dan `kerja` (15 Des) sudah berbeda di PETA.
- Tidak ada fakta dari memori pengguna yang dipakai dalam temuan; hanya gaya laporan (lugas, terstruktur).

## 5. Mutasi dan hasil

Semua di `/tmp/fable8/mut/<kode>/<paket>`; skrip `mut.py`, `mut1.py`, `mut2.py`. "Lolos" berarti kesalahan TIDAK tertangkap.

| Kode | Paket | Mutasi salah | Validator | 1 bulan | beda_awal | Multi-periode |
|---|---|---|---|---|---|---|
| N01 | PRD-65 | Balik P7-1: `KEM_HAPUS_RP` dibuang dari `IF_PENY_LAIN` | Lolos | Lolos | Lolos | **Tertangkap** (0,24) |
| N02 | OPS-67 | Balik P7-2: poin ditebus kembali jadi pendapatan | Lolos | Lolos | Lolos | Lolos |
| N03 | OPS-64 | Balik P7-3: `L2.E9.IF_HPP` = nol | **Tertangkap** | Lolos | Lolos | Lolos |
| N03b | OPS-64 | `BEBAN_BERSAMA` dikali `POSISI_USAHA` (id daftar penyajian) | Lolos | Lolos | Lolos | Lolos |
| N04 | OPS-64 | Balik P7-4: koreksi fiskal memakai `DIV_DEKL` | Lolos | Lolos | Lolos | Lolos |
| N05 | OPS-67 | Balik P7-5: `L2.E12.IF_BEBAN_JUAL_NONKAS` = nol | Lolos | Lolos | Lolos | Lolos |
| N05b | OPS-74 | Ekspor nonkas E10 digelembungkan (ditambah komisi perpanjangan dan overhead tunai) | Lolos | Lolos | Lolos | Lolos |
| N06 | PRD-72 | Balik P7-14a: aset PPh final lebih setor dibuang dari `MK_ASET` | Lolos | Lolos | Lolos | Lolos |
| N06b | PRD-72 | `MAKS` di `MK_LIAB` dilepas (saldo negatif di aset dan liabilitas sekaligus) | Lolos | Lolos | Lolos | Lolos |
| N07 | OPS-67 | `SKEN_VOL` diputus dari E12 | Lolos (INFO) | Lolos | Lolos | Lolos |
| N09 | OPS-67 | Lapis 1 di paket: `BEBAN_JUAL_NONKAS` dibuang dari `DASAR_BELI_LAIN` | Lolos | Lolos | Lolos | Lolos |
| N10 | OPS-67 | Balik P7-17: dasar PPN agen = nilai tagih | Lolos | Lolos | Lolos | Lolos |
| N11 | PRD-72 | Balik P7-10a: PPh final uang muka batal tidak dibebankan | Lolos | Lolos | Lolos | Lolos |
| N12 | OPS-75 | Amortisasi garis lurus dikali sisa bulan, bukan dibagi | Lolos | Lolos | Lolos | Lolos |
| N13 | PRD-66 | Beban penurunan nilai persediaan dibuang dari `IF_HPP` | **Tertangkap** | Lolos | Lolos | Lolos |
| N13b | PRD-66 | Cadangan penurunan nilai dibuang dari saldo persediaan | **Tertangkap** | Lolos | Lolos | Lolos |
| N14 | PRD-59 | Porsi internal transfer bibit = nol (eliminasi mati) | Lolos | Lolos | Lolos | Lolos |
| N15 | PRD-72 | Balik P7-24: `KPR_CAIR` jadi ARUS berakun Kas | Lolos | Lolos | Lolos | Lolos |
| N16 | OPS-64 | Selektor `k=STAF_PABRIK` diganti `k=JUAL` (beban ganda) | Lolos | Lolos | Lolos | Lolos |
| N17 | PRD-72 | Tanda `L2.E11.IF_KOREKSI_FISKAL` dibalik | Lolos | Lolos | Lolos | Lolos |
| N18 | PRD-65 | Beban penurunan nilai ditambahkan ke `IF_PENY_LAIN` | Lolos | Lolos | Lolos | Lolos (baris nol di uji) |
| N19 | OPS-67 | ASUMSI baru bercatatan "hanya penyajian" memotong `IF_HPP` (M01 lama) | **Tertangkap** | Lolos | Lolos | Lolos |
| N20 | OPS-67 | Input yatim bercatatan "dibaca engine" | **Tertangkap** | Lolos | Lolos | Lolos |
| N21 | PRD-03 | `TARIF_JAM_HARIAN` diganti nol di E2 (upah harian hilang) | Lolos (INFO) | Lolos | Lolos | Lolos |
| N23 | PRD-03 | `EFEK_KURS_KAS` dibuang dari `L1.15.KAS` (kontrol positif) | Lolos | Lolos | **Tertangkap** | **Tertangkap** |
| N24 | PRD-72 | Balik P7-12: iuran lingkungan kembali ke `IF_PL_LAIN` tanpa PPN | Lolos | Lolos | Lolos | Lolos |
| N25 | OPS-74 | Ekspor nonkas E10 diisi komisi perpanjangan (kas) alih-alih amortisasi | Lolos | Lolos | Lolos | Lolos |

Ringkas: 27 mutasi. Validator menangkap 5 (dua di antaranya uji perbaikan daftar putih P7-6 dan P7-8, yang bekerja). Multi-periode menangkap 2, beda_awal 1 dari yang sama. Uji neraca satu bulan tidak menangkap satu pun. **Dua puluh lolos semuanya**, semuanya jenis "seimbang tetapi salah" atau jalur yang nol di uji.
