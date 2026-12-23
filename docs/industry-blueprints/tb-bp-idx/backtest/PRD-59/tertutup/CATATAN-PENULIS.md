# CATATAN PENULIS KEBIJAKAN PRD-59 (E3 pembibitan dan pabrik chip + E4 kebun HTI)

Ditulis paling akhir. Berkas terbuka: `KEBIJAKAN.md` (1193 baris, 36 nomor bertanda †), `POS-RINCI.csv` (40 pos). Berkas tertutup:
`MUTASI.csv` (22 mutasi), `bagian_BE.md`, `bagian_OP.md`, `bangun_kebijakan.py` (menyusun KEBIJAKAN dari `KEBIJAKAN-kerangka-asli.md`),
`bangun_pos_rinci.py`, `periksa_penulis.py`, `periksa_lapis_umum.py`, `hitung_tangan.py`. Berkas terlarang tidak dibuka. `masukan/`, registry,
paket, mesin, dan `alat/` tidak diubah. Mesin hitung tidak dijalankan.

## Cara memeriksa yang dipakai
- Registry L1, E3, E4, dan L2-IF paket ini identik (md5) dengan PRD-08, PRD-09, dan PRD-10. Kerangka penyiap identik dengan kerangka PRD-10
  kecuali kode paket. Karena itu kalimat lapis umum diambil dari `PRD-10/tertutup/bangun_kebijakan.py`, lalu setiap kalimat yang memuat nama
  kanal, aset, porsi, atau blok yang nol di PRD-10 tetapi hidup di PRD-59 ditulis ulang. Blok itu: pungutan, jalan hutan, nilai wajar,
  penjualan kayu jarangan, dan shift tambahan.
- `hitung_tangan.py` menghitung kedua engine dari `masukan/` menurut kalimat bagian B–E. Biaya SDM, penyusutan PABRIK, indeks, dan hari kerja
  lapis umum diambil dari keluaran mesin lama `/tmp/p59` (20 Des 02:26, **sesudah** registry dibangun ulang 20 Des 01:31; `HC_STASIUN`
  pengolahan Maret = 36 menunjukkan keluaran itu sudah memuat butir A SISA-REGISTRY-7). Hasilnya 582 sel engine cocok dan 0 beda (toleransi
  relatif 1e-6). Sel yang dibanding termasuk semua pos rinci, aset biologis, nilai wajar, harga transfer, shift, pungutan, dan jalan.
- `periksa_lapis_umum.py` memeriksa kalimat lapis umum yang disesuaikan, dengan angka engine diambil dari mesin. Yang diperiksa: pendapatan
  bersih dan beban pokok sesudah dua eliminasi, PPN keluaran dengan kayu jarangan, PPN masukan dengan belanja jalan, utang bahan, utang lain,
  akrual, pengiriman, komisi, piutang, upah harian dengan biaya shift, pendapatan lain-lain dengan keuntungan nilai wajar, penyusutan total
  dengan deplesi jalan, aset dan liabilitas operasi lain, aset tetap engine, arus kas investasi, dan beban penjualan. Hasilnya 0 beda.
- Lapis umum murni (THR, BPJS, sewa, pajak, revolver) tidak dihitung ulang tangan. Kalimatnya sama dengan PRD-10, yang kuncinya cocok penuh.

## Keraguan dan kemungkinan celah registry (kebijakan menggambarkan rumus apa adanya)
1. **Umur dan volume per pohon blok muda direset setiap bulan tanam** (CATATAN-PAKET celah BARU 1). K-121 menulis aturan ini terang-terangan.
   Dampak uang di masukan ini nol: blok muda porsi nilai wajarnya kosong dan tidak ditebang. Volume tegakan dan nilai wajar terukur blok muda
   tetap ikut terpengaruh, tetapi keduanya hanya memo/pos rinci (KG_HIDUP).
2. **Upah borongan dan harian kebun dibagi lagi dengan porsi bersama** (celah BARU 2). Sebanyak 15% upah tebang dan tanam masuk biaya bibit
   dan chip, dan 85% biaya shift pabrik masuk aset biologis. Hal ini ditulis di K-52, K-133, dan K-141. Penyusun yang "membetulkan" alur ini
   akan meleset di hampir semua pos.
3. **Deplesi jalan hutan bukan garis lurus.** Labelnya "garis lurus", tetapi sisa umur adalah isian tetap 90 bulan yang tidak berkurang, dan
   pembaginya saldo awal + belanja bulan itu. Akibatnya deplesi mengikuti saldo menurun, dan belanja bulan itu didepresiasi penuh pada bulan
   itu. K-17b dan O.1 menyebut perilaku ini. Kemungkinan maksud perancang: sisa umur berkurang tiap bulan, atau belanja mulai didepresiasi
   bulan berikut.
4. **Bibit dijual ke kebun pada biaya bulan lalu, tetapi beban pokoknya di pabrik memakai biaya bulan ini.** Eliminasi mengurangi nilai
   penjualan internal, bukan beban pokok pabrik. Selisih keduanya tertinggal di laba kotor gabungan (K-142a). Aset biologis mencatat bibit
   pada harga transfer.
5. **Harga transfer kayu memuat penyesuaian nilai wajar saat tebang** (K-136b). Persediaan kayu di pabrik dan chip memuat nilai wajar,
   sedangkan keuntungan nilai wajar sudah diakui di kebun. Ini sesuai pola produk agrikultur pada titik panen, tetapi penyusun perlu sadar
   bahwa harga pokok per m3 (sekitar 308 ribu) bukan biaya historis.
6. **Pungutan hasil hutan memakai m3 tebang sebelum susut 5%** dan dibebankan di beban pokok pabrik, bukan di biaya kayu atau biaya chip.
   Saldo utangnya = beban bulan itu × 30 ÷ hari kalender, tidak menumpuk. Pungutan tidak masuk PPN masukan, akrual, atau utang lain.
7. **Beban penjarangan dan penjualan kayu jarangan tidak saling hapus.** Biaya pohon dijarangkan masuk beban kematian (beban pokok), dan
   penjualannya masuk pendapatan sampingan tanpa beban pokok tersendiri (K-114, K-135).
8. **Harga wajar blok muda diisi, tetapi porsi nilai wajarnya kosong**, jadi blok muda tetap pada biaya akumulasi. Ini sejalan dengan cerita
   paket. Risiko: penyusun menerapkan nilai wajar ke blok muda. K-135a menyebutnya.
9. **Basis volume produksi pool mutu pabrik menjumlah batang bibit dengan ton chip** (K-29), sehingga lebih dari 90% pool mutu jatuh ke bibit setiap bulan.
   Polanya sama dengan populasi-hari campuran di PRD-10.
10. **Memo FSLI_15/16/17 dan CEK_PDPT_GL mencampur huruf `p` E4 dan E3** (celah dikenal PRD-04 no. 2). Memo FSLI_21 membagi dengan jumlah iuran
    izin dan keamanan tanpa penjaga (tidak nol di sini). Memo klaim asuransi tidak punya piutang (akun ARM_PIUTANG_KLAIM tidak terisi). Semua
    hanya memo (O.3).
11. **Cek jumlah orang Maret −11** (L1.9.CEK_HC). Penyebabnya: kebutuhan operator kini memuat shift dibuka (registry 20 Des), sedangkan jumlah
    orang LANGSUNG tidak bertambah. Ini hanya memo, tanpa uang.
12. **Label registry E4 masih istilah peternakan** (ekor, kandang, kg, culling, panen). POS-RINCI wajib memakai label registry, jadi O.1
    menerangkan artinya.
13. **Kuantitas transfer kayu tidak ditautkan** (PRD-08 no. 2). Porsi kanal diisi 34 digit; penyusun harus memakai isian apa adanya.

## Mutasi yang hanya tertangkap kunci rinci
- Menurut perkiraan, tidak ada: ke-22 mutasi dipilih yang menggerakkan rupiah di masukan ini (laba, neraca, atau arus kas). Beberapa memakai
  cabang yang hanya hidup di satu bulan dan tetap tertangkap laporan: penjarangan dan kayu jarangan (Februari), pembulatan shift dan biaya shift
  (Maret), dan stok target bibit dan chip dari jual bulan ini (Januari dan Februari; Maret sama karena K-03).
- Mutasi yang **sengaja tidak dipakai** karena tidak menggerakkan uang di masukan ini, sehingga hanya akan tertangkap kunci rinci:
  - hari hamparan kosong dihapus: utilisasi turun naik tetapi tetap di atas normal, jadi faktor serap tetap 1;
  - volume saat tanam dihapus dari volume per pohon: hanya mengubah volume dan nilai wajar memo blok muda;
  - persen penjarangan dihapus dari sisa hidup: blok menengah tidak ditebang.
- Mutasi `harga bibit dari biaya bulan ini` **tidak** dipakai: mutasi ini membuat lingkaran baris (biaya bibit → harga kayu → biaya tebang →
  biaya per pohon → pembelian bibit).
- Mutasi belum diuji dengan mesin (penulis dilarang menjalankannya). `uji_mutasi_kunci.py` membaca `MUTASI.csv` di **akar** paket, jadi mandor
  perlu menyalin `tertutup/MUTASI.csv` ke sana sesudah kunci ada.

## Cabang tak teruji oleh masukan ini
- **E3:**
  - tahap BORONG, tarif borongan per tahap dan per produk, rework, harga USD;
  - kontrak progres, cukai dan pita, PPN harga eceran, cadangan NRV, kemasan beredar, provisi engine, beban penjualan khusus, klaim pelanggan;
  - rendemen kosong di tahap yang dilalui; lebih dari satu produk per tahap; pool tanpa basis yang masuk beban kapasitas menganggur;
  - shift: kekurangan jam melebihi shift cadangan (batas `min` tidak mengikat karena kekurangan Maret hanya 0,03 shift), dan shift di tahap
    tanpa shift cadangan.
- **E4:**
  - hasil berulang, porsi menghasilkan dan amortisasi, batas bawah sisa hari produksi, porsi dikapitalisasi di bawah 1 (biaya langsung nol);
  - kemitraan plasma, harga USD, klaim kebun, beban penjualan khusus;
  - faktor serap kebun di bawah 1, jam kurang (nol di semua bulan dan hamparan), dan pool kebun tanpa basis;
  - kerugian nilai wajar (keuntungan positif di semua bulan), porsi nilai wajar antara 0 dan 1, dan tebang pada kohort yang sekaligus ditanami;
  - lebih dari satu produk kayu, dan bauran hasil berulang.
- **Lapis umum:**
  - uang muka pelanggan dan pemasok, piutang talangan, listing;
  - PPh 29, rugi fiskal, pajak tangguhan, PPh final, saldo PPN lebih bayar (saldo PPN kurang bayar di ketiga bulan);
  - setoran modal, pencairan pinjaman, provisi umum, derivatif, valas, alokasi biaya bersama entitas, jumlah orang khusus, pengukuran kembali
    imbalan kerja.

## Yang belum dikerjakan
- Uji mutasi dengan mesin, dan penyalinan MUTASI.csv ke akar paket (tugas mandor).
- Hitung ulang tangan penuh lapis umum murni (hanya kalimat yang disesuaikan yang diperiksa terhadap keluaran mesin).

# Revisi 11 (22 Des 2026)

**Yang diubah.** Potongan `bagian_BE.md` (K-17, K-17b, K-34, K-134, tabel K-143), `bagian_OP.md` (O.1 `PENY_JALAN`, O.2), dan dua kalimat di `bangun_kebijakan.py` (K-81, K-95); KEBIJAKAN dirakit ulang. Sebelum menyunting, rakitan terbukti sama byte demi byte dengan KEBIJAKAN lama (md5 64d4efe3...); perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`. K-37 tidak diubah: baris "pos blok yang tidak dipakai (nol, K-17)" sudah mencakup pemakaian dan bagian hangus hak bahan.

**Pemeriksaan** (`hitung_tangan.py` diperbarui, `periksa_rev11.py` baru; mesin tidak dijalankan):
- engine: 612 sel cocok, 0 beda;
- pos laporan 123 dari 123: 15 pos yang berubah dihitung ulang dari kebijakan, sisanya dibanding dengan keluaran sebelum revisi yang sudah cocok dengan kunci;
- pos rinci 273 dari 273 sel (40 pos); tiga pos lapis khusus kini ikut dihitung;
- akun TB 414 dari 414: 10 akun dihitung dari komponen, sisanya dibanding dengan keluaran sebelum revisi;
- sel lama yang berubah hanya yang didaftar di skrip (akibat K-17b, dan memo titik impas lapis umum serta penjumlah ulang jalan);
- jumlah akun neraca nol; jumlah akun laba rugi + laba kumulatif = `IDLE` di ketiga bulan.

**Mutasi:** 22 lama tetap cocok satu kali; 3 ditambah (sisa umur tanpa bulan berjalan, biaya konversi pabrik tanpa energi, biaya konversi kebun tanpa overhead). Belum diuji dengan mesin. Blok hak bahan tidak diberi mutasi karena semua isiannya kosong.

**Keraguan.** Butir 3 daftar keraguan di atas (deplesi jalan bukan garis lurus) selesai untuk sisa umur. Yang tersisa: belanja bulan itu dibagi sisa umur jalan lama dan didepresiasi satu bulan penuh, jadi belanja baru tidak punya umur sendiri. Isian sisa umur harus diturunkan sendiri oleh pengisi tiap bulan; tidak ada cek bila lupa.

**Cabang tak teruji baru:** hak ambil-atau-bayar bahan (pembayaran, pemakaian, hangus, saldo).
