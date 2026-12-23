# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-72 (pengembang properti: penjualan unit rumah tapak, apartemen, dan ruko; sewa ruang ritel dan perkantoran)

Paket: lapis 1 umum, dua engine, dan lapis khusus PRD-72:
- engine E11, penjualan unit properti: tanah, konstruksi lewat kontraktor, pemesanan dan serah terima unit, uang muka pembeli, pengakuan pendapatan saat serah atau sepanjang waktu;
- engine E5, penjualan kapasitas per satuan waktu: di paket ini sewa ruang per m²-hari, layanan penyewa, sewa diterima di muka, uang jaminan, sewa garis lurus, insentif penyewa, dan properti investasi.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang bertanda † diubah untuk paket ini. Bagian B sampai E ditulis per engine: K-110 sampai K-140 untuk E11, K-10 sampai K-38 untuk E5. Bagian E3 (K-141 sampai K-145) menjelaskan aliran antar-engine.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan E11: unit properti (rumah, unit apartemen, ruko) dan m² (luas tanah, luas bangunan jual, luas lokasi proyek). Satuan E5: m²-hari (satu meter persegi ruang sewa terpakai satu hari), satuan layanan (service charge per m²-hari, parkir per satuan), unit bahan, kWh, jam. Tidak ada pembulatan di langkah antara, juga untuk unit: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual unit, tarif sewa, tarif layanan, harga bahan, nilai kontrak, dan tarif jasa adalah harga **tanpa PPN**. Pembelian tanah tidak dikenai PPN.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, utang kontraktor, dan seterusnya).
Engine E11 juga memakai angka pembuka yang **bukan** pos neraca: stok unit (terjual belum serah, PPJB belum serah, dalam pembangunan, selesai belum serah), unit terjual dan diserahkan kumulatif, uang muka pembeli terkumpul, akresi terkumpul, posisi kontrak neto, tagihan sisa bulan lalu, tagihan kontraktor kumulatif, pendapatan dan beban pokok sepanjang waktu kumulatif, biaya proyek terkumpul, posisi neto persediaan real estat, dan luas tanah (cadangan, pengembangan, real estat). Semuanya ada di `saldo_awal.csv` dengan id di `POS-SALDO.csv`; sel yang tidak diisi bernilai nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians operasi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Februari sudah berlaku penuh di Februari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), empat pool overhead proyek tunai E11 (K-138), semua pool overhead operasi sewa E5 bagian dasar dan bagian bertarif (K-29, K-29a), dan energi langsung E5 (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan per tipe, dan tarif borongan per satuan layanan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual per m² dan harga unit, tanda jadi, uang muka, cicilan, harga dan biaya perolehan tanah, nilai kontrak, biaya pengelolaan kawasan, garansi per unit, NRV per unit, iuran per unit, tarif sewa per m², selisih tarif sewa garis lurus, tarif layanan, harga bahan, insentif penyewa, perolehan properti investasi, ongkos kirim, listing, beban penjualan khusus, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: unit dipesan E11 dan permintaan m²-hari E5 (SKEN_VOL; PPJB, batal, dan serah tidak ikut); harga unit E11, tarif sewa, tarif layanan, dan selisih tarif sewa garis lurus E5 (SKEN_HARGA); harga bahan E5 (SKEN_BAHAN); energi langsung E5 dan pool listrik E5, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B1. Engine E11: penjualan unit dan pendapatan

**K-110 Dimensi engine E11.** Semua hitungan unit dan uang dilakukan per **proyek × tipe unit** (dimensi r × y), untuk setiap pasangan, termasuk pasangan yang tidak punya unit (nilainya nol karena inputnya kosong). Hitungan tanah, kontraktor, dan biaya dilakukan per proyek. Setiap tipe unit dipetakan ke satu **kelas penjualan** (dimensi c) lewat input kelas tipe; kelas dipakai untuk PPN, piutang, komisi, dan porsi internal di lapis umum (K-122).
Input: L3.PRD72.KELAS_TIPE (mengisi L2.E11.KANAL_Y; jangan mengisi L2.E11.KANAL_Y).

**K-111 Harga unit.** Harga unit per proyek × tipe = harga jual per m² bangunan (bulan itu) × luas bangunan jual per unit tipe itu. Harga dipakai = harga unit × (1 + skenario harga). Harga tidak diindeks; perubahan harga per m² antarbulan langsung berlaku di bulan itu untuk **semua** hitungan yang memakai harga (pendapatan serah, pendapatan sepanjang waktu kumulatif, KPR, komisi, nilai jual rencana).
Input: L3.PRD72.HARGA_M2, L3.PRD72.LUAS_BANGUNAN_TIPE (mengisi L2.E11.LUAS_JUAL). Hasilnya mengisi L2.E11.HARGA_UNIT; jangan mengisi L2.E11.HARGA_UNIT dan L2.E11.LUAS_JUAL.

**K-112 Arus unit.** Per proyek × tipe, bulan itu:
- unit dipesan efektif = unit dipesan × (1 + skenario volume);
- terjual sebelum serah = stok terjual belum serah akhir bulan lalu + unit dipesan efektif;
- PPJB sebelum serah = stok PPJB belum serah akhir bulan lalu + unit masuk PPJB bulan itu;
- siap serah = stok selesai belum serah akhir bulan lalu + unit selesai dibangun bulan itu;
- **unit diserahterimakan** = nilai terkecil dari empat angka: rencana serah; terjual sebelum serah − batal; max(0; PPJB sebelum serah − batal); siap serah. Jadi serah hanya atas unit yang terjual, sudah PPJB, dan sudah selesai;
- stok terjual belum serah akhir = terjual sebelum serah − serah − batal (tidak dibatasi nol);
- stok PPJB belum serah akhir = max(0; PPJB sebelum serah − serah − batal);
- stok dalam pembangunan akhir = awal + mulai dibangun − selesai dibangun (hanya memo);
- stok selesai belum serah akhir = siap serah − serah;
- unit selesai belum terjual = max(0; stok selesai belum serah akhir − stok terjual belum serah akhir);
- unit terjual kumulatif = kumulatif bulan lalu + dipesan efektif − batal;
- unit diserahkan kumulatif = kumulatif bulan lalu + serah;
- **porsi serah** = serah ÷ terjual sebelum serah, dan **porsi batal** = batal ÷ terjual sebelum serah; keduanya nol bila terjual sebelum serah nol.

Input: L3.PRD72.PESAN_TIPE, L3.PRD72.PPJB_TIPE, L3.PRD72.BATAL_TIPE, L3.PRD72.SERAH_JADWAL, L3.PRD72.MULAI_BANGUN, L3.PRD72.SELESAI_BANGUN (mengisi L2.E11.PESAN_UNIT, PPJB_UNIT, BATAL_UNIT, SERAH_RENCANA, MULAI_UNIT, SELESAI_UNIT; jangan mengisi keenam baris engine itu).

**K-113 Uang muka pembeli.** Per proyek × tipe:
- uang muka diterima bulan itu = unit dipesan efektif × tanda jadi per unit + unit masuk PPJB bulan itu × uang muka awal per unit + **stok PPJB belum serah akhir bulan lalu** × cicilan uang muka per unit. Diterima tunai bulan itu;
- uang muka dilepas saat serah = (uang muka terkumpul akhir bulan lalu + uang muka diterima bulan itu) × porsi serah (K-112);
- uang muka dilepas saat batal = (uang muka terkumpul akhir bulan lalu + uang muka diterima bulan itu) × porsi batal;
- uang muka terkumpul akhir = awal + diterima − dilepas saat serah − dilepas saat batal.

Uang muka tidak menambah pendapatan; ia mengurangi posisi kontrak neto (K-119).
Input: L3.PRD72.TANDA_JADI_L3, L3.PRD72.DP_PPJB, L3.PRD72.CICILAN_DP (mengisi L2.E11.TANDA_JADI, DP_AWAL, ANGSURAN; jangan mengisi baris engine itu).

**K-114 Komponen pendanaan signifikan (akresi).** Per proyek × tipe:
- akresi bulan itu = uang muka terkumpul **akhir bulan lalu** × porsi uang muka jangka panjang proyek itu × suku diskonto tahunan ÷ 12. Disajikan di beban keuangan (K-100), nonkas;
- akresi dilepas saat serah = (akresi terkumpul akhir bulan lalu + akresi bulan itu) × porsi serah; menambah pendapatan penjualan properti (K-117);
- akresi dilepas saat batal = (akresi terkumpul akhir bulan lalu + akresi bulan itu) × porsi batal; menjadi pendapatan uang hangus (K-120);
- akresi terkumpul akhir = awal + akresi − dilepas saat serah − dilepas saat batal.

Input: L3.PRD72.TARIF_DISKONTO_L3, L3.PRD72.PORSI_UM_JAUH (mengisi L2.E11.TARIF_DISKONTO, PORSI_UM_PANJANG; jangan mengisi baris engine itu).

**K-115 Pendapatan saat serah (titik waktu).** Pendapatan nominal saat serah = (1 − porsi sepanjang waktu proyek) × unit diserahterimakan × harga unit (K-111). Proyek dengan porsi sepanjang waktu kosong mengakui seluruh pendapatannya saat serah.
Input: L3.PRD72.SEPANJANG_L3 (mengisi L2.E11.SEPANJANG; jangan mengisi L2.E11.SEPANJANG).

**K-116 Pendapatan sepanjang waktu.** Untuk proyek dengan porsi sepanjang waktu terisi:
- tagihan kontraktor kumulatif = kumulatif bulan lalu + tagihan bangunan + tagihan prasarana bulan itu (K-127; tanpa tanah, bunga, dan overhead);
- persentase penyelesaian = min(1; tagihan kontraktor kumulatif ÷ (nilai kontrak bangunan + nilai kontrak prasarana)); nol bila jumlah nilai kontrak nol;
- pendapatan sepanjang waktu kumulatif per tipe = porsi sepanjang waktu × persentase penyelesaian × unit terjual kumulatif (neto batal, K-112) × harga unit **bulan itu**;
- pendapatan sepanjang waktu bulan itu = kumulatif bulan itu − kumulatif bulan lalu (pembuka dari `saldo_awal.csv`).

Jadi perubahan harga, pesanan baru, pembatalan, dan kemajuan konstruksi semuanya ditangkap sebagai penyesuaian kumulatif. Pendapatan nominal = pendapatan saat serah + pendapatan sepanjang waktu bulan itu.

**K-117 Pendapatan penjualan properti.** Per proyek × tipe = pendapatan nominal (K-115, K-116) + akresi dilepas saat serah (K-114). Inilah pendapatan engine E11 per tipe; dijumlah per kelas penjualan (K-122).

**K-118 KPR, dana ditahan bank, tagihan sisa, dan kas diterima.** Per proyek × tipe:
- plafon KPR atas unit diserahkan = serah × harga unit × porsi KPR tipe;
- dana ditahan baru = plafon KPR × porsi ditahan tipe; KPR dicairkan = plafon − dana ditahan baru;
- pelepasan dana ditahan = saldo dana ditahan akhir bulan lalu × porsi dilepas per bulan;
- saldo dana KPR ditahan bank = awal + ditahan baru − pelepasan. Aset operasi lain (K-95);
- **tagihan sisa** ke pembeli = serah × harga unit − uang muka dilepas saat serah − plafon KPR. Dianggap lunas tunai **bulan berikutnya**;
- **kas diterima** dari pembeli dan bank = uang muka diterima (K-113) + KPR dicairkan + pelepasan dana ditahan + tagihan sisa **bulan lalu** (pembuka dari `saldo_awal.csv`).

Kas diterima adalah dasar PPN keluaran (K-80) dan setoran PPh final (K-137). Tagihan sisa bulan itu adalah dasar piutang di lapis umum (K-90).
Input: L3.PRD72.KPR_PORSI, L3.PRD72.TAHAN_BANK_PORSI, L3.PRD72.LEPAS_TAHAN_L3 (mengisi L2.E11.KPR_PCT, TAHAN_PCT, LEPAS_TAHAN_PCT; jangan mengisi baris engine itu).

**K-119 Posisi kontrak neto: aset kontrak dan liabilitas kontrak.** Per proyek × tipe:
- posisi kontrak neto akhir = posisi akhir bulan lalu + pendapatan penjualan properti (K-117) − uang muka diterima − akresi bulan itu − plafon KPR − tagihan sisa bulan itu + uang muka dilepas saat batal + akresi dilepas saat batal;
- bila positif: aset kontrak sebesar posisi itu, liabilitas kontrak nol; bila negatif: liabilitas kontrak sebesar nilai mutlaknya, aset kontrak nol.

Penyajian per sel proyek × tipe; aset dan liabilitas antarsel tidak dinetokan. Untuk proyek titik waktu, posisi ini praktis = −(uang muka terkumpul + akresi terkumpul). Untuk proyek sepanjang waktu, pendapatan yang melampaui uang muka menjadi aset kontrak.

**K-120 Pembatalan.** Per proyek × tipe:
- pengembalian baru = uang muka dilepas saat batal × (1 − porsi hangus tipe);
- utang pengembalian pembeli akhir = awal + pengembalian baru − awal × porsi dibayar per bulan. Pembayaran tunai;
- pendapatan uang hangus = uang muka dilepas saat batal × porsi hangus + akresi dilepas saat batal (K-114). Disajikan di pendapatan (beban) lain-lain (K-100), tanpa PPN.

Input: L3.PRD72.PORSI_HANGUS, L3.PRD72.BAYAR_REFUND_L3 (mengisi L2.E11.HANGUS_PCT, BAYAR_REFUND_PCT; jangan mengisi baris engine itu).

**K-121 Iuran pengelolaan lingkungan.** Per proyek × tipe = (unit diserahkan kumulatif akhir bulan lalu + serah bulan itu) × iuran per unit per bulan. Diakui sebagai pendapatan produk sampingan tunai: masuk pendapatan bersih, **seluruhnya** kena PPN keluaran tanpa porsi kena PPN (K-80), tidak menimbulkan piutang, tidak masuk kelas penjualan.
Input: L3.PRD72.IURAN_PER_UNIT (mengisi L2.E11.IURAN_UNIT; jangan mengisi L2.E11.IURAN_UNIT).

**K-122 Angka E11 per kelas penjualan.** Untuk setiap kelas c, jumlahkan atas semua proyek dan semua tipe yang kelasnya c:
- pendapatan kelas = jumlah pendapatan penjualan properti (K-117);
- dasar tagihan kelas = jumlah tagihan sisa bulan itu (K-118) × (1 − porsi internal kelas);
- dasar PPN keluaran kelas = jumlah kas diterima (K-118) × (1 − porsi internal kelas);
- unit terjual kelas (untuk ongkos kirim, K-40) = jumlah unit diserahterimakan;
- pendapatan internal E11 = jumlah atas kelas dari (pendapatan kelas × porsi internal kelas) (K-143).

Input: L3.PRD72.PORSI_INTERNAL_E11 (mengisi L2.E11.PORSI_INTERNAL; jangan mengisi L2.E11.PORSI_INTERNAL).

**K-123 Blok E11 yang tidak dipakai atau hanya memo.** Engine tidak punya aset tetap sendiri, pelepasan aset, investasi, kas dibatasi, pembelian bahan, upah harian, atau tarif pool mengikuti kegiatan; semua ekspor itu nol. Cek dan pembanding aktual engine (unit serah menurut berita acara, biaya menurut kartu biaya proyek, uang muka dan KPR menurut rekening koran) tidak memengaruhi laporan.
Input (kosong pada bulan BP): L2.E11.SERAH_REGISTER, L2.E11.BIAYA_KARTU, L2.E11.PEN_UM_BANK, L2.E11.KPR_BANK.

---

## C1. Engine E11: tanah dan konstruksi

**K-125 Tanah cadangan (bank tanah) dan uang muka lahan.** Per proyek:
- nilai tanah diperoleh = luas dibeli × harga per m² (tanpa PPN);
- BPHTB = nilai tanah × tarif BPHTB;
- biaya perolehan = nilai tanah + BPHTB + biaya izin dan pembebasan;
- uang muka lahan dipakai = min(saldo uang muka lahan akhir bulan lalu + uang muka dibayar bulan itu; nilai tanah); saldo uang muka lahan akhir = awal + dibayar − dipakai. Aset operasi lain (K-95);
- tanah cadangan (m²) akhir = awal + dibeli − dipindah ke pengembangan;
- biaya rata-rata tanah cadangan per m² = (saldo Rp akhir bulan lalu + biaya perolehan) ÷ (luas akhir bulan lalu + luas dibeli); nol bila penyebut nol;
- nilai dipindah ke pengembangan = luas dipindah × biaya rata-rata;
- persediaan tanah cadangan (Rp) akhir = awal + biaya perolehan − nilai dipindah.

Pembayaran tanah, BPHTB, izin, dan uang muka lahan dibayar tunai bulan itu dan tampil di arus kas operasi lewat kenaikan persediaan dan aset operasi lain. Tidak ada PPN masukan dan tidak ada utang atas tanah.
Input: L3.PRD72.LUAS_LAHAN_BELI, L3.PRD72.HARGA_LAHAN_M2, L3.PRD72.TARIF_BPHTB, L3.PRD72.BIAYA_IZIN, L3.PRD72.BAYAR_UM_LAHAN_L3, L3.PRD72.LAHAN_KE_KEMBANG (mengisi L2.E11.TANAH_BELI_M2, HARGA_TANAH_M2, BPHTB_PCT, IZIN_TANAH, BAYAR_UM_LAHAN, KE_KEMBANG_M2; jangan mengisi baris engine itu).

**K-126 Tanah dalam pengembangan.** Per proyek:
- luas dipindah ke real estat = jumlah atas tipe dari (unit mulai dibangun × luas tanah per unit tipe);
- tanah dalam pengembangan (m²) akhir = awal + masuk dari cadangan − dipindah ke real estat;
- nilai dipindah ke real estat = luas dipindah ke real estat × (saldo Rp akhir bulan lalu + nilai masuk dari cadangan + tagihan prasarana bulan itu) ÷ (luas akhir bulan lalu + luas masuk dari cadangan); nol bila penyebut nol. Penyebut **tidak** dikurangi luas yang dipindah bulan itu;
- persediaan tanah dalam pengembangan (Rp) akhir = awal + nilai masuk dari cadangan + tagihan prasarana bulan itu − nilai dipindah ke real estat.

Jadi biaya prasarana dan utilitas (K-127) menumpuk di tanah dalam pengembangan, lalu ikut pindah ke real estat menurut luas tanah unit yang mulai dibangun.
Input: L3.PRD72.LUAS_TANAH_TIPE (mengisi L2.E11.LUAS_TANAH_UNIT; jangan mengisi L2.E11.LUAS_TANAH_UNIT).

**K-127 Kontraktor.** Per proyek:
- tagihan bangunan = nilai kontrak bangunan × progres bangunan terverifikasi bulan itu; tagihan prasarana = nilai kontrak prasarana × progres prasarana bulan itu (keduanya tanpa PPN);
- retensi ditahan = (tagihan bangunan + tagihan prasarana) × porsi retensi; utang retensi akhir = awal + ditahan − awal × porsi retensi dibayar per bulan;
- uang muka kontraktor dipotong = min(saldo uang muka kontraktor akhir bulan lalu + uang muka dibayar bulan itu; (tagihan bangunan + tagihan prasarana) × porsi potong); saldo uang muka kontraktor akhir = awal + dibayar − dipotong (aset operasi lain, K-95; dibayar tunai);
- **utang kontraktor** akhir = ((tagihan bangunan + tagihan prasarana) × (1 + tarif PPN × porsi PPN masukan) − retensi ditahan − uang muka dipotong) × hari utang kontraktor ÷ hari kalender. Dihitung ulang setiap bulan dari tagihan bulan itu (bukan saldo bergulir);
- tagihan bangunan + tagihan prasarana masuk **dasar PPN masukan** (K-81).

Tagihan bangunan menambah persediaan real estat (K-128); tagihan prasarana menambah tanah dalam pengembangan (K-126). Pembayaran kontraktor tidak dihitung terpisah: ia tampil di arus kas operasi lewat perubahan persediaan, uang muka, dan utang.
Input: L3.PRD72.NILAI_KONTRAK_BANGUN, L3.PRD72.PROGRES_BANGUN, L3.PRD72.NILAI_KONTRAK_INFRA, L3.PRD72.PROGRES_INFRA, L3.PRD72.RETENSI_KONTRAKTOR, L3.PRD72.LEPAS_RETENSI_L3, L3.PRD72.UM_KONTRAKTOR_BAYAR, L3.PRD72.POTONG_UM_KONTRAKTOR, L3.PRD72.HARI_BAYAR_KONTRAKTOR (mengisi L2.E11.NILAI_KONTRAK_B, PROGRES_B, NILAI_KONTRAK_P, PROGRES_P, RETENSI_PCT, LEPAS_RETENSI_PCT, BAYAR_UM_KONTR, POTONG_PCT, HARI_BAYAR_KONTR; jangan mengisi baris engine itu).

**K-128 Persediaan real estat dan taksiran biaya penyelesaian.** Per proyek:
- posisi neto real estat akhir = posisi neto akhir bulan lalu (pembuka dari `saldo_awal.csv`) + nilai tanah dipindah ke real estat (K-126) + tagihan bangunan (K-127) + bunga dikapitalisasi proyek (K-132) + overhead proyek dikapitalisasi (K-139) − beban pokok penjualan properti semua tipe proyek itu (K-131);
- bila positif: persediaan real estat dalam pembangunan dan siap jual sebesar posisi itu, taksiran biaya penyelesaian nol; bila negatif: taksiran biaya penyelesaian (liabilitas, K-96) sebesar nilai mutlaknya, persediaan nol.

Beban garansi, penurunan nilai, dan beban pengelolaan kawasan **tidak** mengurangi persediaan real estat.

---

## D1. Engine E11: biaya proyek dan beban pokok

**K-130 Estimasi biaya dan biaya per unit.** Per proyek:
- biaya proyek dikapitalisasi bulan itu = nilai tanah masuk dari cadangan ke pengembangan (K-125) + tagihan bangunan + tagihan prasarana (K-127) + bunga dikapitalisasi proyek (K-132) + overhead dikapitalisasi proyek (K-139). Perhatikan: yang dihitung adalah tanah **masuk ke pengembangan**, bukan tanah pindah ke real estat;
- biaya proyek terkumpul akhir = awal + biaya dikapitalisasi bulan itu;
- estimasi biaya total proyek = biaya terkumpul akhir + sisa biaya sampai selesai (input bulan itu).

Per proyek × tipe:
- nilai jual rencana tipe = unit dalam rencana tapak × harga unit bulan itu (K-111);
- biaya dialokasikan ke tipe = estimasi biaya total proyek × nilai jual rencana tipe ÷ jumlah nilai jual rencana semua tipe proyek itu;
- biaya per m² jual = biaya dialokasikan ÷ (unit rencana × luas jual per unit); nol bila unit rencana × luas jual nol;
- **biaya per unit** = biaya per m² × luas jual per unit.

Biaya per unit dihitung ulang setiap bulan dari estimasi terbaru dan dipakai untuk beban pokok, sepanjang waktu, dan penurunan nilai bulan itu.
Input: L3.PRD72.UNIT_PER_TIPE, L3.PRD72.SISA_BIAYA_L3 (mengisi L2.E11.UNIT_RENCANA, SISA_BIAYA; jangan mengisi baris engine itu).

**K-131 Beban pokok penjualan properti.** Per proyek × tipe:
- saat serah = (1 − porsi sepanjang waktu) × unit diserahterimakan × biaya per unit;
- sepanjang waktu kumulatif = porsi sepanjang waktu × persentase penyelesaian (K-116) × unit terjual kumulatif × biaya per unit; beban bulan itu = kumulatif bulan itu − kumulatif bulan lalu (pembuka dari `saldo_awal.csv`);
- beban pokok penjualan properti = saat serah + sepanjang waktu bulan itu.

Akresi yang dilepas ke pendapatan tidak punya beban pokok.

**K-132 Kapitalisasi bunga pinjaman.** Per proyek:
- porsi terjual = jumlah unit terjual kumulatif semua tipe ÷ jumlah unit rencana semua tipe; nol bila unit rencana nol;
- dasar kapitalisasi = (persediaan tanah dalam pengembangan Rp **akhir bulan lalu** + persediaan real estat Rp **akhir bulan lalu**) × porsi bulan pengembangan aktif × (1 − porsi sepanjang waktu × porsi terjual). Tanah cadangan tidak ikut;
- suku bunga efektif bulan itu (satu angka untuk entitas) = jumlah bunga semua pinjaman bulan itu (K-70, K-71; tanpa bunga sewa) ÷ jumlah saldo pinjaman akhir bulan lalu; nol bila saldo nol;
- bunga potensial proyek = dasar × suku bunga efektif;
- bunga dikapitalisasi total = min(jumlah bunga potensial semua proyek; jumlah bunga pinjaman bulan itu);
- bunga dikapitalisasi proyek = total × bunga potensial proyek ÷ jumlah bunga potensial (nol bila jumlahnya nol).

Bunga dikapitalisasi menambah persediaan real estat (K-128) dan biaya proyek (K-130), dan **mengurangi** beban keuangan (K-100). Bunga pinjaman tetap dibayar tunai penuh (K-70). Di TB pengurang ini punya akun sendiri, KAPITALISASI_BUNGA (O.1).
Input: L3.PRD72.AKTIF_BANGUN (mengisi L2.E11.AKTIF_PCT; jangan mengisi L2.E11.AKTIF_PCT).

**K-133 Penurunan nilai persediaan (NRV).** Per proyek × tipe:
- cadangan dibutuhkan = unit selesai belum terjual (K-112) × max(0; biaya per unit (K-130) − nilai realisasi neto per unit);
- beban penurunan nilai = cadangan dibutuhkan − cadangan akhir bulan lalu (negatif berarti pemulihan); disajikan di beban pokok penjualan;
- cadangan akhir = cadangan dibutuhkan. Cadangan mengurangi persediaan (K-94).

Input: L3.PRD72.NRV_PER_UNIT (mengisi L2.E11.NRV_UNIT; jangan mengisi L2.E11.NRV_UNIT).

**K-134 Garansi bangunan.** Beban garansi per proyek × tipe = unit diserahterimakan × biaya garansi per unit; disajikan di beban pokok penjualan. Provisi garansi per proyek akhir = awal + beban garansi semua tipe − awal × porsi dipakai per bulan. Pemakaian dibayar tunai. Liabilitas operasi lain (K-96).
Input: L3.PRD72.GARANSI_PER_UNIT, L3.PRD72.PAKAI_GARANSI_L3 (mengisi L2.E11.GARANSI_UNIT, PAKAI_GARANSI_PCT; jangan mengisi baris engine itu).

**K-135 Komisi pemasaran dikapitalisasi.** Per proyek × tipe:
- komisi timbul = unit dipesan efektif × harga unit × persen komisi tipe; dibayar tunai bulan itu (tanpa PPN masukan, tanpa utang);
- amortisasi komisi = (aset komisi akhir bulan lalu + komisi timbul) × (porsi serah + porsi batal) (K-112);
- aset biaya memperoleh kontrak akhir = awal + timbul − amortisasi. Aset operasi lain (K-95).

Amortisasi disajikan di beban penjualan sebagai beban penjualan khusus engine yang **nonkas** (K-44, K-81). Proyek sepanjang waktu tanpa serah hanya mengamortisasi bagian yang batal. Komisi lapis umum untuk kelas penjualan unit dikosongkan agar tidak ganda (K-41).
Input: L3.PRD72.KOMISI_PCT_L3 (mengisi L2.E11.KOMISI_PCT_E; jangan mengisi L2.E11.KOMISI_PCT_E).

**K-136 Pengelolaan kawasan belum serah.** Nominal per proyek per bulan (tidak diindeks), disajikan di beban pokok penjualan. Dibayar dengan faktur: masuk overhead tunai engine, sehingga kena PPN masukan (K-81), masuk akrual (K-66), dan masuk utang lain-lain (K-92).
Input: L3.PRD72.BEBAN_KAWASAN_L3 (mengisi L2.E11.BEBAN_KAWASAN; jangan mengisi L2.E11.BEBAN_KAWASAN).

**K-137 PPh final penjualan tanah dan bangunan, dan koreksi fiskal.** Per proyek × tipe:
- beban PPh final = pendapatan nominal (K-115 + K-116, tanpa akresi) × tarif final tipe + uang muka dilepas saat batal × tarif final tipe (PPh final atas unit batal dibebankan, tidak dimintakan kembali);
- PPh final disetor = kas diterima (K-118) × tarif final tipe;
- koreksi fiskal bulan itu (dijumlah semua proyek dan tipe) = −(pendapatan nominal + akresi dilepas saat serah − akresi bulan itu − beban pokok penjualan properti − beban garansi − amortisasi komisi). Angka ini (biasanya negatif) masuk penghasilan kena pajak PPh badan kumulatif (K-83), karena penghasilan final dan biayanya dikeluarkan dari PPh badan. Beban lain (penurunan nilai, overhead tidak terserap, pengelolaan kawasan, beban usaha) tetap dapat dikurangkan.

Saldo PPh final lapis umum = awal + beban − setoran (K-86).
Input: L3.PRD72.TARIF_FINAL_L3 (mengisi L2.E11.TARIF_FINAL; jangan mengisi L2.E11.TARIF_FINAL).

## E1. Engine E11: overhead proyek

**K-138 Pool overhead proyek.** Delapan pool, berurutan:

| No | Pool | Isi | Basis alokasi ke proyek |
|---|---|---|---|
| 1 | SDM langsung proyek | Biaya SDM kelompok LANGSUNG × porsi biaya bersama E11 | jam orang tim proyek |
| 2 | SDM tidak langsung proyek | Biaya SDM kelompok TIDAK_LANGSUNG × porsi E11 | jam orang tim proyek |
| 3 | Staf proyek | Biaya SDM kelompok STAF_PABRIK × porsi E11 | jam orang tim proyek |
| 4 | Penyusutan alat dan fasilitas proyek | (Penyusutan aset tetap tujuan PABRIK + penyusutan aset hak guna tujuan PABRIK) × porsi E11 | jam alat proyek |
| 5 | Perizinan dan legalitas | Dasar × indeks inflasi | unit mulai dibangun + unit selesai dibangun proyek (semua tipe) |
| 6 | Keamanan dan kebersihan lokasi | Dasar × indeks inflasi | luas lokasi proyek aktif |
| 7 | Asuransi pekerjaan konstruksi | Dasar × indeks inflasi | luas lokasi proyek aktif |
| 8 | Pemeliharaan lokasi dan fasilitas sementara | Dasar × indeks inflasi | luas lokasi proyek aktif |

Porsi biaya bersama E11 diisi lapis khusus (K-142). Pool 5 sampai 8 adalah **overhead proyek tunai**: kena PPN masukan (K-81), masuk akrual (K-66) dan utang lain-lain (K-92).
Bagian variabel pool = nilai pool × porsi variabel pool itu (input per pool; kosong = seluruhnya tetap). Sisanya bagian tetap. Tidak ada bagian pool yang bertarif per satuan kegiatan di E11.
Input: L3.PRD72.BIAYA_PERIZINAN_DASAR, L3.PRD72.BIAYA_KEAMANAN_DASAR, L3.PRD72.BIAYA_ASURANSI_CAR_DASAR, L3.PRD72.BIAYA_PEML_LOKASI_DASAR (mengisi L2.E11.POOL_PERIZINAN_DASAR, POOL_KEAMANAN_DASAR, POOL_ASURANSI_DASAR, POOL_PEML_LOKASI_DASAR), L3.PRD72.JAM_TIM_PROYEK, L3.PRD72.JAM_ALAT_PROYEK, L3.PRD72.LUAS_LOKASI_AKTIF (mengisi L2.E11.JAM_ORANG_R, JAM_MESIN_R, LUAS_LOKASI), L2.E11.POOL_VAR_PCT. Jangan mengisi baris engine yang diisi lapis khusus.

**K-139 Faktor serap, overhead tidak terserap, dan kapitalisasi overhead.**
1. Faktor serap = min(1; jumlah luas lokasi proyek aktif semua proyek ÷ luas lokasi aktif normal). Luas normal wajib diisi (pembagi).
2. Bagian tetap diserap tiap pool = bagian tetap × faktor serap.
3. Untuk tiap pool, (bagian variabel + bagian tetap diserap) dialokasikan **langsung** ke proyek menurut basis proyek ÷ jumlah basis semua proyek. Bila jumlah basis pool itu nol bulan itu, seluruh (variabel + tetap diserap) pool itu tidak dialokasikan.
4. Overhead dikapitalisasi proyek = jumlah alokasi semua pool ke proyek itu. Masuk persediaan real estat (K-128) dan biaya proyek (K-130); tidak langsung menjadi beban. Di TB jumlah ketiga proyek dicatat sebagai pengurang beban di akun KAPITALISASI_BIAYA (O.1).
5. **Overhead proyek tidak terserap** = jumlah nilai kedelapan pool − overhead dikapitalisasi semua proyek (butir 4). Hasilnya sama dengan jumlah (bagian tetap − bagian tetap diserap) semua pool + jumlah (variabel + tetap diserap) pool yang basisnya nol; hitungan kedua ini hanya pembanding. Disajikan di beban pokok penjualan bulan itu.

Jumlah delapan pool = overhead dikapitalisasi semua proyek + overhead tidak terserap. Tidak ada alokasi bertahap antarpool.
Input: L3.PRD72.LUAS_LOKASI_NORMAL (mengisi L2.E11.KAP_NORMAL_M2; jangan mengisi L2.E11.KAP_NORMAL_M2).

**K-139a Shift dan tarif pool E11.** Engine E11 tidak punya blok shift dan tidak punya blok tarif pool mengikuti kegiatan. Engine E11 tidak menimbulkan upah harian atau borongan.

**K-140 Beban pokok E11 di laporan.** Jumlah beban pokok penjualan properti semua proyek dan tipe (K-131) + beban garansi (K-134) + beban penurunan nilai (K-133) + overhead proyek tidak terserap (K-139) + beban pengelolaan kawasan (K-136). Penjualan internal dieliminasi di lapis umum (K-143).

---

## B2. Engine E5: sewa ruang dan pendapatan

**K-10† Pengakuan pendapatan dan pendapatan sewa kotor.** Usaha ini menyewakan ruang ritel dan perkantoran. Satuan jualnya **m²-hari** (satu m² ruang terpakai satu hari), per zona ruang sewa (tipe t) × kelas sewa (c). Pendapatan diakui pada bulan ruang dipakai, bukan saat kas diterima.
Pendapatan sewa kotor per zona × kelas = m²-hari **ditagih** (K-22) × tarif per m²-hari × (1 + skenario harga). Tarif per m²-hari **tidak diisi langsung**; ia = tarif sewa per m² per bulan ÷ hari kalender bulan itu. Tarif tidak diindeks. Tarif ini adalah tarif yang **diakui** (garis lurus); selisih terhadap tarif yang ditagih diatur di K-17a.
Input: L3.PRD72.TARIF_SEWA_M2 (hasilnya mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11† Potongan sewa.** Potongan = pendapatan sewa kotor × persen potongan sewa dan masa bebas sewa, per zona × kelas, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD72.DISKON_SEWA (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12† Klaim penyewa.** Klaim = (pendapatan sewa kotor − potongan) × persen klaim. Persen klaim tidak diisi di paket ini, jadi klaim nol.
Input: L2.E5.KLAIM_PCT (kosong).

**K-13 Retur dan beban penjualan khusus.** Tidak ada retur. Beban penjualan khusus engine diisi sebagai nominal per kelas per bulan (tidak diindeks). Ia disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan sewa neto.** Per zona × kelas = pendapatan sewa kotor − potongan − klaim.

**K-15† Layanan penyewa.** Dua lini: service charge area bersama dan parkir. Volume tiap lini per kelas dihitung di K-23 dari m²-hari **terjual**. Pendapatan layanan per lini × kelas = volume × tarif layanan lini itu untuk kelas itu × (1 + skenario harga). Tidak ada potongan dan klaim atas layanan. Tarif tidak diindeks.
Input: L3.PRD72.TARIF_SC (mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16† Pendapatan neto per kelas sewa.** Pendapatan neto kelas = jumlah pendapatan sewa neto semua zona (K-14) + jumlah pendapatan layanan semua lini (K-15) − amortisasi insentif penyewa kelas itu (K-17b). Angka inilah pendapatan E5 per kelas di lapis umum dan dasar komisi (K-41). Dasar tagihan untuk piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini dan disesuaikan dengan sewa diterima di muka (K-18) dan selisih sewa garis lurus (K-17a). E5 tidak punya penjualan produk sampingan dan tidak punya penjualan internal (porsi internal E5 kosong).
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17† Blok E5 yang tidak dipakai.** Semuanya netral (input kosong, tidak menghasilkan angka):
- pungutan atas nama pihak ketiga;
- minimum ditagih (K-22) dan klaim (K-12);
- bahan dan energi per satuan layanan, upah borongan, pekerja harian;
- seluruh blok konsesi (konstruksi, hak konsesi, piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran);
- seluruh blok konten tayang.

Dimensi perjanjian konsesi dan judul konten tidak diberi anggota.
Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.MIN_TAGIH, L2.E5.KLAIM_PCT, L2.E5.RESEP_LAYANAN, L2.E5.ENERGI_UNIT_Q, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q, L2.E5.HC_HARIAN, L2.E5.HARGA_USD, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-17a Sewa garis lurus (masa bebas sewa).** Per kelas: selisih sewa garis lurus bulan itu = jumlah atas zona dari (m²-hari ditagih × selisih tarif per m²-hari zona × kelas) × (1 + skenario harga). Selisih positif berarti pendapatan diakui (K-10) **lebih besar** dari yang ditagih.
- Selisih **tidak** mengubah pendapatan; pendapatan tetap dari tarif diakui.
- Selisih mengurangi dasar tagihan (K-90) dan dasar PPN keluaran (K-80) kelas itu.
- Aset sewa garis lurus per kelas akhir = awal + selisih bulan itu. Tidak ada pelepasan di model ini. Aset operasi lain (K-95).

Input: L2.E5.TARIF_SELISIH (per zona × kelas, Rp per m²-hari).

**K-17b Insentif penyewa (kontribusi fit-out).** Insentif yang dibayar kepada penyewa dicatat sebagai aset "insentif kontrak ditangguhkan" per kelas, lalu diamortisasi garis lurus selama masanya, **mulai bulan pembayaran**: amortisasi bulan itu = jumlah (pembayaran ÷ masanya) atas semua pembayaran sejak Januari 2027 yang masanya masih berjalan (masa dibaca pada bulan pembayaran). Amortisasi mengurangi pendapatan neto kelas (K-16), dan karena itu juga dasar komisi, dasar tagihan, dan dasar PPN keluaran. Saldo insentif akhir = awal + dibayar − amortisasi. Saldo pembuka tidak diamortisasi oleh aturan ini. Pembayaran tunai bulan itu (arus kas operasi lewat kenaikan aset operasi lain, K-95), tanpa PPN masukan dan tanpa utang.
Input: L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF.

**K-17c Properti investasi.** Perolehan properti investasi bulan itu menambah saldo properti investasi pada harga perolehan. Saldo tidak disusutkan dan tidak dinilai ulang di model ini. Perolehan dibayar tunai bulan itu: tampil di arus kas **investasi** (K-103), masuk dasar PPN masukan (K-81), dan tidak menimbulkan utang. Saldo disajikan di jumlah aset sebagai aset tetap yang dikelola engine (K-102).
Input: L3.PRD72.PEROLEHAN_PROPERTI_SEWA (mengisi L2.E5.CAPEX_PROPERTI; jangan mengisi L2.E5.CAPEX_PROPERTI).

**K-18† Sewa diterima di muka.** Penyewa boleh membayar sewa di muka. Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per kelas pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Hasilnya disebut **sewa di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan** oleh aturan ini; ia tetap tercatat sebesar saldo pembukanya.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan kelas (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya masuk liabilitas modal kerja (K-96).

Yang diperhitungkan tidak dibatasi pendapatan neto kelas (hanya diperiksa).
Input: L3.PRD72.SEWA_DITERIMA_MUKA, L3.PRD72.MASA_SEWA_MUKA (mengisi L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA; jangan mengisi baris engine itu).

**K-19† Uang jaminan penyewa.** Saldo uang jaminan per kelas = saldo bulan lalu + diterima − dikembalikan − dipotong. Semua mutasi tunai pada bulan itu. Jumlah yang dipotong (hangus) diakui sebagai pendapatan lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya masuk liabilitas modal kerja (K-96).
Input: L3.PRD72.DEPOSIT_SEWA_TERIMA, L3.PRD72.DEPOSIT_SEWA_KEMBALI, L3.PRD72.DEPOSIT_SEWA_POTONG (mengisi L2.E5.DEPOSIT_TERIMA, DEPOSIT_KEMBALI, DEPOSIT_POTONG; jangan mengisi baris engine itu).

**K-19a Aset kontrak sewa (pendapatan belum ditagih).** Saldo per kelas = pendapatan sewa neto kelas itu bulan itu (jumlah semua zona, K-14; tanpa layanan dan tanpa insentif) × hari layanan belum bernota ÷ hari kalender. Dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.

## C2. Engine E5: kapasitas, permintaan, dan volume

**K-20† Kapasitas per zona.**
- Luas tersedia = luas ruang sewa − luas tidak dapat disewakan (m²).
- Hari jual zona = hari kalender − hari tidak tersedia zona itu.
- Kapasitas bulan itu (m²-hari) = luas tersedia × hari jual × putaran. Putaran = 1 dan luas per unit = 1 (ditetapkan lapis khusus, bukan input), karena satuan jual adalah m²-hari.
- Luas tersedia zona untuk basis alokasi = luas tersedia × 1.

Input: L3.PRD72.LUAS_SEWA (mengisi L2.E5.UNIT_FISIK), L3.PRD72.LUAS_TUTUP_SEWA (mengisi L2.E5.UNIT_TUTUP), L3.PRD72.HARI_TUTUP_SEWA (mengisi L2.E5.HARI_TUTUP). Jangan mengisi L2.E5.UNIT_FISIK, UNIT_TUTUP, HARI_TUTUP, PUTARAN, dan LUAS_UNIT.

**K-21† Permintaan, terjual, ditolak, okupansi.** Permintaan per zona × kelas (m²-hari) = luas terisi menurut kontrak × **hari kalender** bulan itu (bukan hari jual) × (1 + skenario volume).
- Bila jumlah permintaan semua kelas untuk suatu zona tidak melebihi kapasitas zona itu, m²-hari terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kelas = permintaan kelas × kapasitas zona ÷ jumlah permintaan zona. Tidak dibulatkan. Zona tanpa permintaan: terjual nol.
- Ditolak = permintaan − terjual.
- Okupansi zona = jumlah terjual zona ÷ kapasitas zona.
- Okupansi total = jumlah terjual semua zona ÷ jumlah kapasitas semua zona.

Yang dipakai di sini adalah **terjual**, bukan ditagih.
Input: L3.PRD72.LUAS_TERISI (hasilnya mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22† Ditagih.** m²-hari ditagih = yang lebih besar antara terjual dan minimum ditagih. Minimum ditagih tidak diisi di paket ini, jadi ditagih = terjual. Hanya pendapatan sewa kotor (K-10) dan selisih sewa garis lurus (K-17a) yang memakai m²-hari ditagih.

**K-22a Shift tambahan.** Engine E5 tidak punya blok shift. Tidak ada biaya berjenjang karena shift.

**K-23† Volume layanan penyewa.** Volume per lini × kelas = jumlah atas zona dari (m²-hari terjual zona × kelas × intensitas lini itu pada zona itu). Volume per lini = jumlah atas kelas. Intensitas (satuan layanan per m²-hari terjual) diisi per lini × zona.
Input: L3.PRD72.INTENSITAS_SC (mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a† Jam orang dan jam alat.** Jam orang zona = jumlah m²-hari terjual zona × jam orang per m²-hari zona. Jam alat zona = jumlah m²-hari terjual zona × jam alat per m²-hari zona. Keduanya input engine langsung.
Kebutuhan operator (jam orang semua zona ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding kapasitas; tidak memengaruhi laporan.
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI.

## D2. Engine E5: bahan dan energi

**K-24† Pemakaian bahan pemeliharaan.** Pemakaian per bahan = jumlah atas zona dari (m²-hari terjual zona × pemakaian bahan per m²-hari zona). Jalur per satuan layanan kosong (K-17).
Input: L2.E5.RESEP_UNIT.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Stok akhir = stok awal + pembelian − pemakaian. Pembelian (Rp) = pembelian satuan × harga bahan.
Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks inflasi.
Input: L2.E5.DIO_BAHAN, L2.E5.HARGA_LOKAL, L2.E5.HARGA_USD (kosong), L1.1.KURS.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila penyebut nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per zona = pemakaian zona × harga rata-rata.

**K-28† Energi langsung.** Dibebankan langsung sebagai biaya variabel, tidak lewat pool: per zona = jumlah m²-hari terjual zona × pemakaian energi per m²-hari × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas jenis energi. Jalur per satuan layanan kosong. Biaya ini dibayar dengan faktur: masuk dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI.

## E2. Engine E5: upah langsung dan overhead operasi sewa

**K-29† Pool overhead operasi sewa.** Sepuluh pool, dengan basis alokasi ke zona:

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E5 | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK × porsi E5 | jam orang |
| 3 | Penyusutan aset operasi | (Penyusutan aset tetap + aset hak guna tujuan PABRIK) × porsi E5 | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | m²-hari terjual |
| 6 | Pemeliharaan peralatan (lift dan mekanikal) | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | m²-hari terjual |
| 10 | Asuransi gedung | Dasar × indeks inflasi | jam alat |

Porsi biaya bersama E5 = 1 − porsi E11 (K-142). Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33).
Input: L3.PRD72.LISTRIK_SEWA_DASAR, L3.PRD72.AIR_SEWA_DASAR, L3.PRD72.PEML_ALAT_SEWA_DASAR, L3.PRD72.PEML_BANGUNAN_SEWA_DASAR, L3.PRD72.KEBERSIHAN_SEWA_DASAR, L3.PRD72.MUTU_SEWA_DASAR, L3.PRD72.ASURANSI_SEWA_DASAR (mengisi L2.E5.POOL_LISTRIK_DASAR, POOL_AIR_DASAR, POOL_PEML_ALAT_DASAR, POOL_PEML_BANG_DASAR, POOL_KEBERSIHAN_DASAR, POOL_MUTU_DASAR, POOL_ASURANSI_DASAR; jangan mengisi baris engine itu).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis, pada harga awal:
- pool 4 (listrik fasilitas): bagian mengikuti kegiatan = tarif × jumlah jam alat semua zona (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): tarif × jumlah m²-hari terjual semua zona × indeks inflasi;
- pool 6 (pemeliharaan peralatan): tarif × jumlah jam alat semua zona × indeks inflasi.

Ketentuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead operasi tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke zona menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat zona ÷ jumlah jam alat; pool 5 menurut m²-hari terjual zona ÷ jumlah m²-hari terjual. Seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per zona (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = min(1; okupansi total (K-21) ÷ okupansi normal). Bagian tetap yang diserap ke zona = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap dibebankan sebagai "beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak ke zona. Okupansi normal wajib diisi (pembagi).
Input: L3.PRD72.OKUPANSI_NORMAL_SEWA (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke zona menurut porsi basis zona itu terhadap jumlah basis semua zona: jam orang, jam alat (K-23a), m²-hari terjual (K-21), atau luas tersedia (K-20). Pool yang jumlah basisnya nol bulan itu tidak dialokasikan; seluruh (variabel + tetap terserap)-nya ikut beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per zona (K-29a). Hasilnya overhead per zona.

Tidak ada alokasi bertahap antarpool. Lini layanan tidak menerima alokasi pool. Energi langsung dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama E5 dialokasikan ke zona menurut jam orang zona ÷ jumlah jam orang semua zona. Tidak terkena faktor serap. Lini layanan tidak menerima upah langsung. Jumlah jam orang semua zona wajib tidak nol (pembagi).
Input: L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-34 Beban pokok per zona dan per layanan.**
- Per zona = biaya bahan zona (K-27) + upah langsung zona (K-33) + energi langsung zona (K-28) + overhead zona (K-32).
- Per lini layanan = biaya bahan layanan + energi langsung layanan (keduanya nol di paket ini).

Tidak ada barang dalam proses dan barang jadi: seluruh biaya operasi sewa bulan itu menjadi beban pokok bulan itu. Persediaan E5 hanya bahan pemeliharaan.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok E5 di laporan.** Jumlah beban pokok semua zona + jumlah beban pokok semua lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + blok tidak dipakai (nol, K-17).

**K-38 Padanan istilah lapis umum.** Di bagian F sampai N:
- "overhead tunai engine" berarti: untuk E5, pool 4 sampai 10 di K-29 termasuk bagian mengikuti kegiatan (K-29a) ditambah energi langsung (K-28); untuk E11, pool 5 sampai 8 di K-138 ditambah beban pengelolaan kawasan (K-136);
- "pembelian bahan" berarti pembelian bahan pemeliharaan E5 (K-26); E11 tidak membeli bahan;
- kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi yang dipakai bersama oleh proyek pengembangan (E11) dan gedung sewa (E5).

---

## E3. Aliran antar-engine

**K-141 Lingkup dimensi.** Kelas penjualan lapis umum ada empat: dua milik E11 (penjualan rumah tapak; penjualan apartemen dan ruko) dan dua milik E5 (sewa ritel; sewa perkantoran). Setiap engine hanya menghitung kelas miliknya; angka engine pada kelas milik engine lain nol. Input lapis umum per kelas (DSO, persen cadangan, porsi kena PPN, persen komisi, ongkos kirim, listing) berlaku untuk keempat kelas. Pool, proyek, tipe unit, zona, layanan, bahan, dan energi adalah dimensi engine masing-masing.

**K-142 Biaya bersama: SDM dan penyusutan operasi.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum lalu dibagi ke dua engine:
- E11 memikul porsi E11 (input) dan memasukkannya ke pool 1 sampai 4 (K-138); bagian ini dikapitalisasi ke persediaan real estat kecuali yang tidak terserap (K-139);
- E5 memikul porsi E5 = 1 − porsi E11: LANGSUNG menjadi upah langsung zona (K-33), TIDAK_LANGSUNG ke pool 1, STAF_PABRIK ke pool 2, penyusutan PABRIK ke pool 3 (K-29).

Jumlah yang diserap kedua engine = 100% biaya bersama (hanya diperiksa).
Input: L3.PRD72.PORSI_E11 (mengisi L2.E11.PORSI_BERSAMA; porsi E5 dihitung lapis khusus dan mengisi L2.E5.PORSI_BERSAMA; jangan mengisi kedua baris engine itu).

**K-143 Penjualan internal dan eliminasinya.** Porsi penjualan internal diisi per kelas (di paket ini hanya kelas penjualan apartemen dan ruko E11; E5 kosong). Pendapatan internal = jumlah atas kelas dari pendapatan kelas (K-122, K-16) × porsi internal. Eliminasi di lapis umum:
- pendapatan bersih dikurangi pendapatan internal (K-100);
- beban pokok penjualan **dikurangi pendapatan internal yang sama** (bukan biaya unit yang dijual internal; laba internal tidak dieliminasi dari aset pembeli);
- dasar tagihan dan dasar PPN keluaran kelas itu dikali (1 − porsi internal) (K-122);
- dasar PPN masukan dan dasar utang usaha bahan dikurangi pendapatan internal (K-81, K-91). Karena E5 tidak mencatat pembelian bahan dari E11, utang usaha bahan bisa **negatif** dan disajikan apa adanya.

Pembelian unit oleh pihak internal tidak dicatat di engine pembeli; perolehan properti investasi E5 hanya lewat inputnya sendiri (K-17c).

**K-144 Penjumlahan ekspor engine ke lapis umum.** Lapis umum memakai jumlah E11 + E5 untuk setiap pos berikut (rincian di bagian engine):

| Pos lapis umum | E11 | E5 |
|---|---|---|
| Pendapatan per kelas | K-122 | K-16 |
| Dasar tagihan per kelas | tagihan sisa × (1 − porsi internal) | K-90 |
| Dasar PPN keluaran per kelas | kas diterima × (1 − porsi internal) | K-80 |
| Pendapatan produk sampingan (tunai, kena PPN penuh) | iuran pengelolaan (K-121) | nol |
| Unit/volume jual per kelas | unit diserahkan | m²-hari terjual |
| Beban pokok penjualan | K-140 | K-37 |
| Pembelian bahan | nol | K-26 |
| Persediaan | tanah cadangan + tanah dalam pengembangan + real estat − cadangan NRV | bahan |
| Aset operasi lain | uang muka lahan, uang muka kontraktor, aset kontrak, aset komisi, dana KPR ditahan | aset kontrak sewa, insentif ditangguhkan, aset sewa garis lurus |
| Liabilitas operasi lain | liabilitas kontrak, utang pengembalian, utang kontraktor, utang retensi, provisi garansi, taksiran biaya penyelesaian | sewa diterima di muka, uang jaminan, pungutan (nol) |
| Pendapatan (beban) lain-lain | pendapatan uang hangus | uang jaminan dipotong |
| Overhead tunai | pool 5–8 + pengelolaan kawasan | pool 4–10 (termasuk bertarif) + energi langsung |
| Beban penjualan khusus engine | amortisasi komisi (seluruhnya nonkas) | beban penjualan khusus (tunai) |
| Beban keuangan lain | akresi | nol |
| Bunga dikapitalisasi | K-132 | nol |
| Beban dan setoran PPh final, koreksi fiskal | K-137 | nol |
| Dasar PPN masukan engine | tagihan kontraktor | perolehan properti investasi |
| Aset tetap engine dan pengeluarannya | nol | properti investasi dan perolehannya |
| Upah harian dan borongan | nol | nol (basis upah BULANAN) |

**K-145 Pemeriksaan antar-engine (memo).** Biaya bersama diserap 100% (K-142); komisi lapis umum kelas penjualan unit kosong (K-41); bunga dikapitalisasi tidak melebihi bunga pinjaman (K-132). Cek ini tidak mengubah angka laporan.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual kelas × ongkos kirim per unit kelas itu. Volume jual kelas = unit diserahterimakan untuk kelas E11, dan m²-hari terjual untuk kelas E5 (K-144). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Ongkos kirim tidak diisi di paket ini (nol).
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi lapis umum.** Pendapatan kelas (sebelum eliminasi internal, K-144) × persen komisi kelas itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang. Persen komisi kelas penjualan unit dikosongkan karena komisi penjualan unit dikapitalisasi engine (K-135).
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kelas per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi lapis umum + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine: amortisasi komisi E11 (K-135, nonkas) dan beban penjualan khusus E5 (K-13, tunai, kena PPN masukan, masuk utang lain-lain).

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-72). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan hanya dari E5 (E11 nol). Jumlahnya = (jam orang zona berbasis JAM (K-23a) × tarif jam harian + m²-hari terjual zona berbasis BORONG × tarif borongan zona + volume layanan tiap lini × tarif borongan per satuan layanan) × indeks upah × (1 + skenario upah). Di paket ini kedua zona berbasis BULANAN dan tarif borongan kosong, jadi upah harian dan borongan nol; pekerja langsung dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke proyek atau gedung sewa) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: porsi E11 ke pool SDM langsung proyek (K-138), porsi E5 ke upah langsung zona (K-33);
- TIDAK_LANGSUNG: porsi E11 ke pool 2 E11, porsi E5 ke pool 1 E5;
- STAF_PABRIK: porsi E11 ke pool 3 E11, porsi E5 ke pool 2 E5;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu. Properti investasi bukan bagian register (K-17c).
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK dibagi dua engine (K-142): porsi E11 ke pool penyusutan alat dan fasilitas proyek (lalu dikapitalisasi ke persediaan real estat atau tidak terserap), porsi E5 ke pool penyusutan aset operasi (lalu ke beban pokok zona atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini. Bunga sewa tidak ikut kapitalisasi bunga (K-132).
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine (K-38)) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70† Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai penuh bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan. Sebagian bunga dikapitalisasi ke persediaan real estat (K-132) dan tidak menjadi beban keuangan; di TB akun BUNGA_BANK tetap memuat bunga penuh dan pengurangnya ada di KAPITALISASI_BUNGA (O.1).
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** PPN keluaran = (jumlah atas kelas dari (dasar PPN kelas × porsi kena PPN kelas) + pendapatan produk sampingan) × tarif PPN. Dasar PPN per kelas:
- kelas E11: kas diterima dari pembeli dan bank (K-118) × (1 − porsi internal kelas). Jadi PPN E11 terutang saat kas diterima, bukan saat pendapatan diakui;
- kelas E5: (pendapatan neto kelas (K-16) − sewa di muka yang diperhitungkan bulan itu − selisih sewa garis lurus (K-17a) + sewa di muka yang diterima bulan itu (K-18)) × (1 − porsi internal E5, kosong).

Pendapatan produk sampingan = iuran pengelolaan lingkungan E11 (K-121), kena PPN penuh tanpa porsi. Uang jaminan, pendapatan uang hangus, dan hasil pelepasan aset tidak masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = (pembelian bahan − pendapatan internal (K-143)) + dasar pembelian non-bahan + belanja modal register aset (K-61) + dasar PPN masukan engine (tagihan kontraktor bangunan dan prasarana E11, K-127; perolehan properti investasi E5, K-17c). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-38) + pengiriman + promosi + listing + beban penjualan khusus engine − bagian nonkasnya (jadi amortisasi komisi E11 tidak masuk; beban penjualan khusus E5 masuk). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: tanah, BPHTB, izin tanah, gaji, upah, BPJS, komisi (lapis umum maupun engine), insentif penyewa, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal input kumulatif + koreksi fiskal pendapatan final E11 kumulatif (K-137) − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Beban PPh final bulan itu = beban PPh final E11 (K-137). Saldo PPh final akhir = saldo awal + beban − setoran (setoran = PPh final disetor atas kas diterima, K-137). Saldo positif adalah utang PPh final (liabilitas modal kerja, K-96); saldo negatif adalah PPh final dibayar di muka (aset modal kerja, K-95). Setoran masuk arus kas operasi lewat perubahan saldo itu. E5 tidak menghitung PPh final atas sewa.

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kelas = dasar tagihan kelas bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan:
- kelas E11: tagihan sisa bulan itu (K-118) × (1 − porsi internal kelas). Iuran pengelolaan tidak menimbulkan piutang;
- kelas E5: pendapatan neto kelas (K-16) − sewa di muka yang diperhitungkan (K-18) − selisih sewa garis lurus (K-17a).

Piutang termasuk PPN. Cadangan kerugian kelas = saldo piutang kelas × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = (pembelian bahan bulan itu − pendapatan internal (K-143)) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Bisa negatif bila pendapatan internal melebihi pembelian bahan; disajikan apa adanya.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, tagihan kontraktor (punya utang kontraktor sendiri, K-127), dan perolehan properti investasi tidak masuk utang ini.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan lapis umum (per kelas) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya menambah, bukan menggantikan, uang muka pembeli E11 dan sewa di muka E5. Di PRD-72 keduanya dikosongkan.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = bahan pemeliharaan E5 (K-27) + persediaan tanah cadangan (K-125) + persediaan tanah dalam pengembangan (K-126) + persediaan real estat (K-128) − cadangan penurunan nilai (K-133), semua proyek dan tipe.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-72; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (bila saldo PPh final negatif, K-86). **Aset operasi lain engine** = E11: uang muka lahan (K-125), uang muka kontraktor (K-127), aset kontrak (K-119), aset biaya memperoleh kontrak (K-135), dana KPR ditahan bank (K-118); E5: aset kontrak sewa (K-19a), insentif ditangguhkan (K-17b), aset sewa garis lurus (K-17a). PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk pos ini; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (bertanda, K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (bila saldo positif, K-86) + provisi + liabilitas operasi lain engine. **Liabilitas operasi lain engine** = E11: liabilitas kontrak (K-119), utang pengembalian pembeli (K-120), utang kontraktor (K-127), utang retensi (K-127), provisi garansi (K-134), taksiran biaya penyelesaian (K-128); E5: sewa diterima di muka (K-18), uang jaminan penyewa (K-19), utang pungutan (nol).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan kelas E11 (K-122) + pendapatan kelas E5 (K-16) + iuran pengelolaan (K-121) − pendapatan internal (K-143)
- − Beban pokok penjualan = beban pokok E11 (K-140) + beban pokok E5 (K-37) − pendapatan internal (K-143)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset + input lain-lain − beban provisi + pendapatan uang hangus (K-120) + uang jaminan dipotong (K-19)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi uang muka pembeli (K-114) − bunga dikapitalisasi (K-132) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang dikapitalisasi ke persediaan real estat lewat pool E11 dan bagian di kapasitas menganggur. Properti investasi tidak disusutkan dan engine tidak punya amortisasi aset sendiri (nol). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka, amortisasi komisi, dan amortisasi insentif penyewa bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + properti investasi pada harga perolehan (K-17c) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + investasi, kas dibatasi, dan nilai wajar derivatif (nol).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan tanah dan real estat, uang muka lahan dan kontraktor, aset kontrak, aset komisi, dana KPR ditahan, insentif penyewa, aset sewa garis lurus, piutang neto, biaya dibayar di muka, PPh final dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pembelian tanah, pembayaran kontraktor, uang muka pembeli, pencairan KPR, komisi, bunga pinjaman (termasuk yang dikapitalisasi), bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas perolehan properti investasi), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal register (tanpa PPN) − perolehan properti investasi (tanpa PPN, K-17c).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan, belanja modal, dan dasar PPN masukan engine).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- Beban PPh final dan saldo PPh final = K-86 (saldo bertanda: positif utang, negatif dibayar di muka).

---

## O. Pos memo engine dan lapis khusus PRD-72 yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, atau penjumlah ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- di E11: stok dalam pembangunan, uang muka dan akresi yang dilepas (selain sebagai langkah K-113, K-114), plafon dan pencairan KPR, posisi kontrak neto (memo; yang disajikan aset dan liabilitas kontrak), nilai tanah dan BPHTB per proyek, biaya proyek terkumpul dan estimasi biaya, nilai jual rencana, biaya per m², penggerak alokasi pool, dan semua cek engine (penjualan kumulatif melebihi rencana tapak, tanah cadangan dan tanah dalam pengembangan tidak negatif, taksiran biaya tidak melebihi sisa biaya, komisi lapis umum kosong, bunga dikapitalisasi tidak melebihi bunga pinjaman, pool habis terbagi);
- di E5: okupansi per zona, m²-hari ditolak dan porsi ditolak, tarif neto, pendapatan per m²-hari tersedia, margin per zona, biaya per m²-hari tersedia dan terjual, bagian variabel beban pokok, kebutuhan operator dan jam orang tersedia, dan semua cek engine (kapasitas, sewa di muka, uang jaminan, mutasi bahan, alokasi);
- di lapis khusus: pendapatan dan beban pokok penjualan properti seluruh proyek, pendapatan sewa dan service charge, beban operasi properti sewa, pendapatan operasi neto sewa, laba kotor gabungan, harga rata-rata per m², luas jual rencana, tingkat penjualan, biaya lahan, konstruksi, biaya bersama, dan bunga per m² unit mulai dibangun (nol bila tidak ada unit mulai dibangun), komisi per unit dipesan, persentase penyelesaian seluruh proyek, margin rencana dan margin proyek, beban PPh final, modal kerja proyek, garansi per unit, beban pendanaan, penyusutan atau nilai wajar properti investasi dan PPh final sewa (keduanya nol: belum dimodelkan engine), iuran dan uang hangus, dan jumlah ulang per pos neraca (uang muka lahan, persediaan lahan, persediaan properti dalam pengembangan, aset komisi, aset kontrak, liabilitas kontrak, utang pengembalian, utang retensi, piutang pembeli, uang jaminan sewa, properti investasi, provisi garansi, pajak final dibayar di muka).

Pembanding aktual dan cek yang merujuknya kosong pada bulan BP dan tidak dinilai: pendapatan dan liabilitas kontrak menurut buku besar, persediaan per proyek menurut buku besar, serah terima kumulatif menurut berita acara, luas terisi menurut daftar penyewa, penerimaan KPR menurut rekening koran, setoran PPh final menurut bukti setor, pendapatan dan biaya operasi E5 menurut GL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD72.PDPT_GL, L3.PRD72.LIAB_KONTRAK_GL, L3.PRD72.PERSEDIAAN_GL, L3.PRD72.SERAH_KUM_BA, L3.PRD72.LUAS_TERISI_DAFTAR, L3.PRD72.KPR_MUTASI_BANK, L3.PRD72.SETOR_FINAL_BUKTI, L2.E11.SERAH_REGISTER, L2.E11.BIAYA_KARTU, L2.E11.PEN_UM_BANK, L2.E11.KPR_BANK, L2.E5.PDPT_GL, L2.E5.PAKAI_GL, L2.E5.BIAYA_OPS_GL.

### O.1 Akun TB untuk bahan, kapitalisasi, dan overhead tidak terserap

Saldo akun laba rugi di TB = jumlah arus Januari sampai akhir bulan itu (kumulatif); debit positif, kredit negatif. Biaya dicatat menurut sifat: gaji, penyusutan, dan overhead dicatat penuh di akunnya masing-masing, termasuk bagian yang dikapitalisasi ke real estat. Bagian itu dikeluarkan lewat akun pengurang.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| HPP | nilai bahan pemeliharaan gedung yang dipakai E5: pemakaian satuan zona × harga rata-rata bulan itu (K-24, K-27), dijumlah kedua zona; debit. Bukan nilai pembelian dan bukan beban pokok laporan; E11 tidak mengisi akun ini (beban pokok properti di K15_HPP_PROPERTI) |
| KAPITALISASI_BIAYA | − overhead proyek E11 yang dikapitalisasi, jumlah ketiga proyek dan kedelapan pool (K-139 butir 4; sama dengan jumlah pos rinci L2.E11.OVH_KAPITAL); **kredit**, ditulis negatif. Tidak memuat tanah, tagihan kontraktor, bunga, dan komisi |
| KAPITALISASI_BUNGA | − bunga dikapitalisasi total E11 (K-132; pos rinci L2.E11.BUNGA_KAP_TOTAL); **kredit**, ditulis negatif. E5 tidak mengkapitalisasi bunga |
| BUNGA_BANK | bunga semua pinjaman secara penuh (K-70, K-71), **tidak** dikurangi bunga dikapitalisasi; debit |
| K15_OVH_PERIZINAN, K15_OVH_KEAMANAN, K15_OVH_ASURANSI, K15_OVH_PEML_LOKASI | pool 5 sampai 8 E11 secara penuh (K-138), **tidak** dikurangi bagian yang dikapitalisasi; debit |
| K15_HPP_OVH_IDLE | overhead proyek E11 yang tidak terserap (K-139 butir 5); debit; di masukan ini hanya Februari yang berisi. Mencatat ulang biaya yang sudah ada di akun gaji, penyusutan, dan K15_OVH_* |
| IDLE | beban kapasitas menganggur **E5 saja** (K-31); debit; hanya Februari yang berisi. Mencatat ulang biaya yang sudah ada di akun gaji, penyusutan, dan K5_OPS_* |

Hubungan kontrol setiap akhir bulan:
- jumlah semua akun **neraca** (termasuk PPN_MASUK dan PPH25, dan SALDO_LABA yang sudah memuat laba tahun berjalan) = nol;
- jumlah semua akun **laba rugi** = − laba bersih kumulatif sejak Januari (K-100) + saldo IDLE + saldo K15_HPP_OVH_IDLE. Kedua akun itu belum punya akun lawan, jadi selisihnya nol di Januari dan tetap sebesar beban Februari sejak akhir Februari. Pemberian akun lawan menunggu keputusan pemilik; sampai saat itu selisih ini bukan salah hitung, dan laba laporan tidak terpengaruh.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**P-a Dimensi, anggota, dan atribut yang dipakai `masukan/anggota.csv`.**
- E11, proyek `r` (tiga): `kluster rumah tapak tahap awal` (serah terima berjalan, saat serah), `kluster rumah tapak tahap lanjutan` (baru diluncurkan, membeli tanah tambahan, belum ada serah), `kawasan apartemen dan ruko` (sepanjang waktu, porsi 100%).
- E11, tipe unit `y` (empat): `rumah tapak subsidi`, `rumah tapak komersial`, `unit apartemen`, `ruko`. Kelas tiap tipe diisi lewat input kelas tipe (K-110), bukan atribut anggota: kedua rumah tapak ke `penjualan rumah tapak`, apartemen dan ruko ke `penjualan apartemen dan ruko`. Rencana tapak hanya mengisi pasangan nyata (rumah tapak di dua kluster, apartemen dan ruko di kawasan); enam pasangan lain tanpa unit.
- E11, kelas `c` (lingkup E11): `penjualan rumah tapak`, `penjualan apartemen dan ruko`.
- E11, pool `g`, delapan dan **berurutan** seperti tabel K-138: `SDM langsung proyek`, `SDM tidak langsung proyek`, `staf proyek`, `penyusutan alat dan fasilitas proyek`, `perizinan dan legalitas`, `keamanan dan kebersihan lokasi`, `asuransi pekerjaan konstruksi`, `pemeliharaan lokasi dan fasilitas sementara`. Urutan menentukan isi pool; porsi variabel diisi per nama.
- E5, zona `t`: `ruang sewa ritel`, `ruang sewa perkantoran`, keduanya beratribut basis upah `BULANAN`.
- E5, kelas `c` (lingkup E5): `sewa ritel`, `sewa perkantoran`. Zona ritel hanya dipakai kelas sewa ritel, zona perkantoran hanya kelas sewa perkantoran; pasangan silang tanpa luas terisi.
- E5, layanan `q`: `service charge area bersama`, `parkir`; bahan `m`: `bahan pemeliharaan gedung`; energi `j`: `listrik area bersama`.
- E5, pool `g`, sepuluh dan **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi`.
- Lapis umum: kelas `c` empat (gabungan kedua engine, K-141); kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u`: `PABRIK`, `JUAL`, `UMUM`; departemen `d`: `keuangan dan umum`; aset `a` beratribut tujuan (`kantor proyek dan galeri pemasaran` dan `kendaraan operasional` JUAL, `alat berat proyek` dan `alat berat baru` PABRIK, `peralatan kantor` UMUM); sewa `l`: `kendaraan proyek sewa` (PABRIK); fasilitas `f`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).
- Dimensi perjanjian konsesi `o` dan judul konten `w` E5 tidak diberi anggota (tidak ada sel).

Baris daftar anggota (tidak diisi angka): L2.E11.PROYEK, L2.E11.TIPE, L2.E11.KANAL, L2.E11.POOL, L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L3.PRD72.PROYEK, L3.PRD72.TIPE, L3.PRD72.KANAL_E11, L3.PRD72.UNIT_TIPE, L3.PRD72.KANAL_E5, L3.PRD72.LAYANAN, L3.PRD72.BAHAN_E5, L3.PRD72.ENERGI_E5.

**P-b Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Porsi serah dan porsi batal (K-112): terjual sebelum serah nol pada semua pasangan tanpa unit; porsi = nol. Uang muka, akresi, dan komisi yang dilepas karena itu nol.
- Persentase penyelesaian (K-116): nilai kontrak tidak pernah nol di masukan ini; bila nol, persentase nol.
- Biaya per m² (K-130): unit rencana × luas jual nol pada enam pasangan tanpa unit; biaya per m² dan biaya per unit nol. Jumlah nilai jual rencana per proyek tidak nol di masukan ini (pembagi ini tidak dijaga; bila nol, hitungan gagal).
- Biaya rata-rata tanah cadangan dan tanah dalam pengembangan (K-125, K-126): penyebut nol untuk proyek tanpa tanah cadangan (tahap awal, kawasan) atau tanpa tanah dalam pengembangan (kawasan); hasilnya nol, dan tidak ada tanah yang dipindah dari proyek itu.
- Porsi terjual dan suku bunga efektif (K-132): dijaga; nol bila penyebut nol. Pembagian bunga dikapitalisasi antarproyek: nol bila jumlah bunga potensial nol.
- Alokasi pool E11 (K-139): bila jumlah basis suatu pool nol, pool itu tidak dialokasikan dan seluruhnya masuk overhead tidak terserap. Di masukan ini setiap pool punya basis tidak nol setiap bulan (Februari tidak ada unit mulai dibangun, tetapi ada unit selesai di kluster tahap awal, sehingga pool perizinan tetap teralokasi).
- Faktor serap E11: luas lokasi normal tidak nol (tidak dijaga). Faktor serap E5: okupansi normal tidak nol (tidak dijaga).
- E5: kapasitas dan permintaan per zona tidak nol (dijaga; bila nol, terjual nol). Upah langsung per zona (K-33): jumlah jam orang tidak nol (tidak dijaga). Harga rata-rata bahan: stok awal tidak nol (dijaga). Masa sewa di muka dan masa insentif terisi pada bulan ada penerimaan atau pembayaran.
- Memo lapis khusus per m² unit mulai dibangun: nol di Februari (tidak ada unit mulai dibangun); bukan pos laporan.
