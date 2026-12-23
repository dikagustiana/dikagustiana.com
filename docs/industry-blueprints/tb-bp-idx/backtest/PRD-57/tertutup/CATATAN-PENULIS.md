# CATATAN PENULIS KEBIJAKAN: PRD-57 (engine E3, operator blok hulu minyak dan gas)

Status: usulan. Penulis membaca rumus registry paket (L1, L2-E3, L2-IF, L3-PRD-57), `mesin/MESIN.md`, `CATATAN-PAKET.md`, `masukan/`, pola `PRD-45` dan `PRD-11` (E3, kunci cocok penuh), `kerja/SISA-REGISTRY-7.md`, `kerja/SISA7-SEL-BERUBAH.csv`, dan keluaran mesin lama di `/tmp/p57/` (dibuat 19 Des 16.05 atas masukan yang sama dengan `backtest/PRD-57/masukan/`, sesudah kondensat dicabut; mesin **tidak** dijalankan penulis). Registry L1, L2-E3, L2-IF paket ini identik byte demi byte dengan PRD-11 dan PRD-45 (md5 sama), jadi bagian A dan F–N mengikuti `PRD-45/KEBIJAKAN.md` dengan penyesuaian bertanda †; B–E, O, P ditulis baru.

**Registry dibangun ulang 20 Des 2026, sesudah keluaran lama dibuat.** Butir A (kebutuhan operator dengan shift) tidak mengubah angka PRD-57 karena shift tambahan nol; butir B–D menyentuh paket lain; `SISA7-SEL-BERUBAH.csv` tidak memuat baris PRD-57. `hitung_tangan.py` ditulis dari rumus registry **sesudah** rebuild dan cocok dengan keluaran lama, jadi rebuild tidak mengubah sel yang diperiksa. Pembagi yang disebut "tanpa penjaga" di P(b) dibaca ulang di registry sekarang: masih tanpa penjaga.

Pemeriksaan sendiri:
- `hitung_tangan.py /tmp/p57`: menghitung pos engine dan lapis khusus menurut bagian B–E langsung dari `masukan/` (biaya SDM per kelompok dan penyusutan PABRIK diambil dari keluaran lama). Hasil **579 dari 579 sel cocok**: semua 40 pos rinci, produksi lapangan dan hak (semua komponen bagi hasil dan gross split), harga dan DMO per jalur, lifting, klaim, penyesuaian hak dan saldo kontrak per jalur, utilisasi, jam orang per tahap, pembelian dan harga rata-rata bahan, biaya bahan per produk × bahan, biaya selesai, ambil-atau-bayar, komponen aset minyak dan gas, provisi dan akresi, royalti dan utangnya, tagihan mitra dan piutang talangan, beban pokok ekspor engine, biaya angkat per boe, 17 akun TB laba rugi engine (kumulatif, O.2) dan 9 saldo TB engine, tiga bulan.
- Fakta lapis umum yang ditulis dicocokkan ke keluaran lama: PPN keluaran, PPN masukan, dan saldo PPN nol; utang PPh positif tiap bulan; aset modal kerja = piutang − cadangan + persediaan + aset kontrak + piutang talangan + biaya dibayar di muka (selisih 0); penyusutan total memuat sumur kering (Feb); investasi Januari −30,94 M = −3 M − 27,5 M belanja aset migas − 0,44 M kenaikan kas dibatasi; beban keuangan Januari = bunga 0,4 M + akresi 0,768 M − bunga diterima 0,15 M; rekening koran ditarik Maret sehingga kas tepat 20 M; cek jumlah orang 0 (kebutuhan 33, LANGSUNG 40).
- `periksa_penulis.py`: semua id di dokumen sah dan hanya dari DAFTAR-INPUT/POS-SALDO/POS-RINCI; semua 185 input engine dan lapis khusus disebut di baris Input (13 baris DIMENSI disebut di P(a)); tanpa penanda, tanpa fungsi rumus; rujukan K-nn terdefinisi (92 K); POS-RINCI cocok registry; 26 MUTASI terbaca parser.

## 1. Keraguan dan kemungkinan celah registry
1. **Pengurang DMO dikenakan ke semua jalur**, termasuk kargo LNG ekspor dan gas pipa (`KLAIM_DMO` berdimensi p,c tetapi rumusnya hanya bergantung p; celah 3 CATATAN-PAKET). Perlu penanda jalur domestik. Ditulis apa adanya (K-14).
2. **Volume engine adalah lifting hak, bukan produksi** (celah 4). Biaya angkat, energi, jam fasilitas, utilisasi, dan faktor serap mengikuti lifting (sekitar separuh produksi bagian entitas); biaya sendiri operasi bersama (dasar tagihan mitra) hanya sebesar biaya itu; biaya angkat per boe membagi biaya itu dengan produksi boe penuh. Sebaliknya deplesi, provisi, dan cadangan memakai produksi bagian entitas. Dua basis volume dalam satu paket.
3. **Ambil-atau-bayar dan dana pemulihan tidak mengalir ke buku** (celah 5). Uang muka pelanggan gas pipa dan kas dibatasi adalah isian lapis umum yang diselaraskan dengan hasil mesin. Kebijakan menyuruh penyusun kunci memakai isian apa adanya (K-93, K-68); bila asumsi gas atau provisi diubah, cek tidak nol lagi.
4. **Perawatan besar yang dibebankan diindeks inflasi** (masuk dasar pool 6, lalu × indeks), padahal perawatan diisi nominal per bulan dan bagian dikapitalisasinya tidak diindeks. Akibatnya bagian dibebankan 0,5% / 1,0% / 1,5% di atas nominalnya, dan beban + kapitalisasi ≠ perawatan total. Memo perawatan per boe memakai angka sebelum indeks. Ditulis apa adanya (K-07, K-29).
5. **Deplesi, sumur kering, dan provisi langsung ke beban pokok**, tidak lewat persediaan, walaupun dasarnya produksi boe; stok tangki minyak tidak memuat deplesi. Sumur kering ikut "penyusutan total", jadi EBITDA menambah balik penghapusan sumur. Pilihan desain untuk pemilik (K-37, K-101).
6. **Royalti atas hak kontraktor dan harga acuan** (tanpa premi jalur dan DMO), tidak atas lifting; over/underlifting tidak menggeser royalti (K-18).
7. **Tarif deplesi memakai cadangan dikembangkan awal yang diisi per bulan**, tidak dihubungkan dengan cadangan akhir model bulan lalu (cadangan akhir minyak Januari 7.965.037 boe, isian awal Februari 7.945.000). Revisi cadangan hanya memo.
8. **Penurunan nilai** dibandingkan dengan saldo aset engine total (termasuk komponen eksplorasi dan dalam penyelesaian), lalu dikurangkan seluruhnya dari komponen dideplesi. Cabang tidak teruji (nilai terpulihkan kosong).
9. **Cadangan kerugian kredit mitra hanya memo**, tidak dibukukan; piutang talangan = tagihan bulan itu × hari tagih ÷ hari kalender (tidak menumpuk).
10. **Faktor nilai kini 0,333333333333** membuat estimasi nilai kini 139.999.999.999,86, bukan 140 M; penyusun kunci harus memakai angka persis (penambahan provisi per boe peka terhadap selisih ini karena estimasi − saldo awal hanya sekitar 12 M).
11. **Kapasitas per jam 450 "satuan gabungan"** (celah 2): cek kapasitas menjumlah bbl dan mmbtu; memo saja.
12. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Mandor perlu menyalinnya ke `backtest/PRD-57/MUTASI.csv` sebelum `uji_mutasi_kunci.py` (penulis hanya boleh menulis di `tertutup/`).

## 2. Kalimat lapis umum yang diubah (bertanda †)
Dari pola PRD-45, isi khusus paket: K-01 (bbl, mmbtu, boe, USD), K-07 (perawatan dibebankan ikut indeks; yang tidak diindeks: harga acuan, kurs, bahan, belanja migas, pembongkaran), K-08 (skenario volume di produksi lapangan, tidak dua kali di lifting; skenario harga ke harga acuan rupiah untuk pemulihan dan royalti), K-09 (harga acuan USD × kurs; tanpa selisih kurs), K-40 (ongkos kirim kosong), K-44 (isi beban jual paket ini), K-52 (kedua tahap BULANAN, upah harian nol), K-56, K-64 (sewa kantor bertujuan PABRIK), K-66, K-67, **K-68 (kas dibatasi dipakai: aset terpisah, mutasi di investasi)**, **K-80 (PPN keluaran nol)**, **K-81 (porsi PPN masukan 0; dasar non-bahan tetap dihitung untuk utang lain-lain; belanja migas masuk dasar)**, K-82 (saldo PPN nol), K-84 (utang PPh positif), K-85, **K-90 (piutang tanpa penyesuaian hak)**, **K-93 (uang muka pelanggan gas pipa = liabilitas ambil-atau-bayar)**, K-94, **K-95 (aset kontrak dan piutang talangan dipakai)**, **K-96 (liabilitas kontrak masuk liabilitas operasi lain)**, K-100 (akresi), **K-101 (sumur kering di penyusutan total)**, **K-102 (aset migas dan kas dibatasi)**, **K-103 (investasi memuat belanja migas dan kenaikan kas dibatasi)**. Bertanda tanpa perubahan isi dari PRD-45: K-45, K-65.

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan harga dari acuan USD, premi jalur, dan klaim DMO; **kontrak menurut progres sebagai penyesuaian hak lifting** (aset dan liabilitas kontrak per jalur, berpindah sisi di Februari); alur volume dua tahap; jam fasilitas, jam orang, utilisasi; pool sepuluh dengan tarif ketiga pool SEMI; faktor serap dan kapasitas menganggur (Januari); bahan kimia dengan persediaan dan jasa tanpa persediaan; energi listrik (tahap angkat) dan gas bakar (tahap fasilitas); upah BULANAN; WIP minyak; stok tangki minyak; royalti dan utang royalti; aset tetap engine (aset migas) dan deplesi; provisi engine dan akresi.
- Netral (input kosong): **shift tambahan (tidak ada shift cadangan)**, produk ikutan (dimensi tanpa anggota), cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, harga USD bahan, refraksi, susut opname, tarif borongan, resep masuk, rework, selisih pemakaian, produk tidak lewat tahap, penjualan internal, potongan, retur, beban penjualan khusus.
- Memo: bagian O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 26 baris)
Semua dipilih supaya mengubah angka pada masukan ini: produksi dan hak (hak partisipasi, tambahan laju, porsi pemulihan, ekuitas, komponen gross split), lifting dan harga (penyimpangan jalur, premi, porsi DMO), penyesuaian hak (faktor neto, masuk pendapatan, penetoan posisi jalur), royalti (rezim, basis hak), aset migas (perawatan dibebankan penuh, kapitalisasi di belanja dan di tarif deplesi, sumur kering), provisi (pengurang saldo awal, realisasi), mitra (cash call, belanja di biaya sendiri), dan engine umum (target stok tangki dan bahan bulan berjalan, faktor serap tanpa batas, bagian bertarif, energi tanpa indeks). Belum diuji jalan (mesin tidak dijalankan penulis).
Perkiraan tangkapan: semuanya mengubah pos laporan atau akun TB. Yang perubahan laporannya paling kecil dan mungkin hanya tertangkap lewat neraca/arus kas atau kunci rinci: "aset kontrak tanpa menetto liabilitas bulan lalu" (hanya aset modal kerja Feb–Mar dan arus kas operasi; tertangkap `SALDO_ASET_KONTRAK`), "biaya sendiri tanpa belanja modal" dan "tagihan mitra tanpa pengurang cash call" (hanya piutang talangan dan kas; tertangkap `TALANGAN_MITRA`, akun PIUTANG_TALANGAN), "pemulihan biaya tanpa porsi produk" (lewat hak; tertangkap `PULIH_VOL`). Tidak ada mutasi atas pos memo (ambil-atau-bayar, FSLI, per boe), karena memo tidak masuk kunci.

## 5. Cabang tak teruji oleh masukan ini
- Batas pemulihan biaya mengikat (volume pemulihan selalu di bawah 90% sisa produksi); volume ekuitas nol; harga acuan nol (pemulihan dan DMO nol); harga domestik di atas harga acuan (DMO nol karena batas minimal); satuan per boe nol.
- Skenario L1.17 (termasuk skenario volume yang dibatalkan di lifting, skenario harga ke pemulihan dan royalti); porsi gross split 0 atau 1.
- Posisi kontrak yang berpindah sisi dua kali dalam satu jalur sudah teruji sebagian (minyak: aset → liabilitas → aset; LNG: liabilitas → aset → liabilitas); jalur tanpa lifting sama sekali tidak teruji.
- Ambil-atau-bayar: kekurangan serah dan pemulihan gas susulan diisi, tetapi tidak membukukan apa pun; uang muka pelanggan berbeda dari model (cek tidak nol) tidak teruji.
- Penurunan nilai (nilai terpulihkan kosong); cadangan dikembangkan nol (tanpa penjaga); estimasi pembongkaran di bawah saldo provisi (cabang minimal nol); hak partisipasi nol (tanpa penjaga).
- Shift tambahan dan biayanya; upah JAM dan BORONG; tahap dengan jam tersedia nol; pool dengan basis nol; tarif pool kosong; batas minimal nol volume produksi dan pembelian; pembagi rata-rata nol; rendemen kosong; produk tidak lewat tahap; produk ikutan; susut opname.
- PPN keluaran dan masukan bukan nol (porsi nol), PPN lebih bayar, PPh lebih bayar, penghasilan kena pajak negatif, rugi fiskal, PPh 29, pajak tangguhan, PPh final.
- Rekening koran: penarikan teruji (Maret); pelunasan dan batas plafon tidak.
- Bonus dibayar (bulan 12), valas, derivatif, setoran modal, pencairan pinjaman, pengukuran kembali imbalan kerja, biaya bersama antarentitas, provisi umum, uang muka pemasok, ongkos kirim, komisi, listing, aset yang umurnya habis, sisa masa saldo awal biaya dibayar di muka.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris) dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan menurut kebijakan, dibandingkan dengan keluaran mesin lama. Tidak boleh dipakai penyusun kunci.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** jenis `tb`. Registry dibandingkan dengan versi sebelum revisi (arsip kerja 10): hanya engine E3 dan daftar akun yang berbeda; lapis umum, antarmuka, dan lapis khusus sama.
- Akun `BIAYA_DISERAP` lewat baris baru `L2.E3.BIAYA_KONVERSI`; `L2.E3.BIAYA_PROD` kini membaca baris itu, nilainya sama.
- Blok hak ambil-atau-bayar bahan (empat baris baru, dua akun baru), kosong. `IF_HPP`, `IF_ASET_OPS_LAIN`, dan `IF_DASAR_PPN_MASUKAN` ditambah suku yang nol di sini.

**Dokumen yang berubah:** K-19a, K-34, K-95, dan O.2 (pembuka, baris `BIAYA_DISERAP`, kalimat dua akun nol, Kontrol TB). K-39 dan K-101 (deplesi) diperiksa: kalimatnya tidak pernah memuat pembayaran ambil-atau-bayar, jadi tidak diubah. K-19 (ambil-atau-bayar gas pipa, sisi penjualan) juga tetap. Potongan di `tertutup/` disunting lalu dirakit ulang; rakitan sebelum disunting sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Perakit tidak membaca paket lain.

**Pemeriksaan (`periksa_rev11.py`, tanpa menjalankan mesin):**
- Sel lama sama: 4212 dari 4212 di `hasil.csv`, 366 dari 366 di `tb_akhir.csv`.
- `BIAYA_DISERAP` cocok 3 dari 3 bulan dengan dua cara: dari komponen per produk, dan dari biaya menurut sifat dikurangi kapasitas menganggur.
- Jumlah akun neraca nol, dan akun laba rugi + laba bersih kumulatif = `IDLE`, masing-masing 3 dari 3.

**Mutasi:** 27 baris, semua terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses". Mutasi ini juga mengubah biaya produksi, karena `BIAYA_PROD` membaca baris yang sama; belum diuji dengan mesin. `POS-RINCI.csv` tetap (tidak ada id yang mati).

**Keraguan:**
- `IDLE` masih tercatat dua kali di TB; menunggu keputusan pemilik tentang akun lawannya.
- Pembayaran hak ambil-atau-bayar masuk dasar PPN masukan saat dibayar. Perlakuan pajaknya belum diputuskan dan tidak teruji di paket ini.
