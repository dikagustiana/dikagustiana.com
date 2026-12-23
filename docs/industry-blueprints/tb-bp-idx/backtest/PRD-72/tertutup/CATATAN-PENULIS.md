# CATATAN PENULIS KEBIJAKAN: PRD-72 (engine E11 + E5)

Status: usulan. Ditulis dari kolom `rumus` registry paket (`paket/`), `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Mesin hitung **tidak dijalankan**. Untuk memeriksa bahwa kalimat kebijakan cukup, `periksa_penulis.py` menghitung ulang engine E11 dengan tangan menurut kalimat B1–E1 dari `masukan/` lalu membandingkannya dengan keluaran mesin yang **sudah ada** di `/tmp/p72` (dibuat sesudah pengganjal dicabut; hanya dibaca). Hasil: 0 beda untuk pendapatan dan beban pokok properti per proyek × tipe, persediaan tanah cadangan, tanah dalam pengembangan, real estat, bunga dikapitalisasi, overhead tidak terserap, pendapatan per kelas, dan beban pokok E11, tiga bulan. Komposisi lapis umum (piutang per kelas, PPN keluaran, pendapatan internal, dasar pembelian non-bahan, PPN masukan, utang bahan, pendapatan, beban pokok, komisi, arus kas investasi) juga 0 beda terhadap nilai engine di keluaran itu. `lihat_hasil.py` hanya membaca keluaran yang ada.

## 1. Keraguan dalam menafsirkan rumus (lima terpenting di atas)

1. **Eliminasi penjualan internal (K-143).** Beban pokok dikurangi **pendapatan** internal, bukan biaya unit; dasar PPN masukan dan utang bahan juga dikurangi pendapatan internal walaupun E5 tidak membeli bahan dari E11. Utang usaha bahan menjadi negatif tiga bulan (−358 / −342 / −617 juta). Kebijakan menulisnya apa adanya (celah 2 CATATAN-PAKET). Penyusun kunci harus mengikuti ini; secara akuntansi ini salah.
2. **Piutang pembeli unit (K-90, K-118).** Tagihan sisa bulan itu menjadi dasar piutang lewat DSO lapis umum (× (1 + porsi kena PPN × tarif) × 30 ÷ hari), sedangkan kas atas tagihan yang sama diterima penuh bulan berikutnya lewat kas diterima. Posisi kontrak sudah mengeluarkan tagihan sisa. Jadi saldo piutang E11 tidak sama dengan tagihan sisa dan memuat PPN, padahal PPN E11 terutang atas kas. Ditulis apa adanya.
3. **PPN keluaran E11 atas kas diterima (K-80)** dengan porsi kena PPN per kelas (rumah tapak 60%: campuran rumah subsidi bebas PPN dan komersial). Porsi berlaku per kelas, bukan per tipe; tipe subsidi dan komersial dalam satu kelas memakai porsi yang sama. Iuran pengelolaan kena PPN penuh tanpa porsi.
4. **Biaya proyek dikapitalisasi (K-130) memakai tanah masuk ke pengembangan, bukan tanah pindah ke real estat.** Estimasi biaya total = biaya terkumpul + sisa biaya input. Konsistensi bergantung pada sisa biaya yang diisi pemakai; model tidak memeriksa apakah sisa biaya memuat tanah yang belum masuk pengembangan. Bunga dan overhead yang dikapitalisasi ikut menaikkan biaya per unit di bulan yang sama (tanpa sirkularitas karena bunga memakai saldo akhir bulan lalu).
5. **Sewa garis lurus (K-17a).** Tarif sewa per m² dibaca sebagai tarif **diakui**; selisih tarif positif berarti tagihan lebih kecil dari pendapatan. Selisih tidak menambah pendapatan, hanya mengurangi dasar tagihan dan dasar PPN serta menambah aset garis lurus. Saldo aset garis lurus tidak pernah dilepas (tidak ada cabang pembalikan). Bila pemilik bermaksud tarif input = tarif ditagih, pendapatan seharusnya ditambah selisih; rumus tidak melakukannya. Label registry ambigu.
6. Akresi atas uang muka (K-114) memakai uang muka terkumpul **akhir bulan lalu** saja; penerimaan bulan itu belum berbunga. Porsi uang muka jangka panjang per proyek, bukan per tipe.
7. Unit terjual kumulatif untuk sepanjang waktu (K-116) adalah neto batal tetapi **tidak** dikurangi serah; untuk proyek yang mencampur serah dan sepanjang waktu (porsi antara 0 dan 1) pendapatan bisa ganda. Di masukan porsi hanya 0 atau 1.
8. Komisi pada proyek sepanjang waktu (K-135) hanya diamortisasi saat serah atau batal, padahal pendapatannya diakui sepanjang waktu. Aset komisi kawasan apartemen menumpuk. Ditulis apa adanya; kemungkinan celah registry.
9. Uang muka lahan dipakai dibatasi **nilai tanah tanpa BPHTB dan izin** (K-125).
10. Utang kontraktor (K-127) dihitung ulang dari tagihan bulan itu, bukan saldo bergulir; saldo pembuka utang kontraktor (9,4 miliar) tidak pernah dibayar secara eksplisit, ia "hilang" di bulan pertama lewat perubahan modal kerja.
11. Pool SDM langsung proyek (pool 1 E11) bersifat TETAP menurut kolom sifat registry, tetapi porsi variabelnya diisi 60%. Kolom sifat tidak dipakai rumus; kebijakan memakai porsi variabel input. Hal yang sama untuk pool perizinan (TETAP, porsi variabel 50%).
12. Kelas penjualan tipe diisi sebagai input teks (bukan atribut anggota). Kebijakan K-110 dan P-a menyebutnya input.
13. Baris lapis khusus `PERMINTAAN_SEWA` memakai hari kalender, bukan hari jual (K-21). Di Maret zona perkantoran tutup 1 hari: permintaan 31 hari, kapasitas 30 hari. Tidak melampaui kapasitas di masukan ini.

## 2. Kemungkinan celah registry (tidak diubah; kebijakan menggambarkan rumus apa adanya)

- Celah 2 CATATAN-PAKET (eliminasi internal saat pembeli mengkapitalisasi) — lihat butir 1.1.
- Taksiran biaya penyelesaian (K-128) muncul bila beban pokok mendahului biaya; tidak ada pembalikan eksplisit ke persediaan selain lewat posisi neto. Tidak teruji (posisi neto selalu positif).
- Jumlah nilai jual rencana per proyek (K-130) adalah pembagi tanpa penjaga. Proyek tanpa rencana tapak atau tanpa harga akan galat.
- Faktor serap E11 dan E5 membagi dengan luas normal / okupansi normal tanpa penjaga.
- PPh final atas sewa dan penyusutan atau nilai wajar properti investasi belum dimodelkan (pos memo lapis khusus nol).
- Pemindahan unit ruko dari persediaan ke properti investasi (penjualan internal) tidak tertaut; perolehan properti investasi hanya input.
- Saldo pembuka sewa diterima di muka dan insentif ditangguhkan tidak dilepas oleh aturan kohort (sama dengan OPS-40).

## 3. Kalimat lapis umum yang diubah (†)

K-01, K-02, K-07, K-08, K-40, K-41, K-44, K-52, K-58, K-62, K-66, K-70, K-80, K-81, K-82, K-83, K-84, K-85, K-86, K-90, K-91, K-94, K-95, K-96, K-100, K-101, K-102, K-103, K-104. K-82, K-84, K-85, K-95, K-96, K-102 diganti dengan perlakuan **bertanda** sesuai rumus L1 (saldo PPN dan utang PPh tetap di liabilitas modal kerja walau lebih bayar; pajak tangguhan bertanda di jumlah aset): kerangka penyiap masih memuat kalimat lama "lebih bayar disajikan sebagai aset". Di masukan ini saldo PPN lebih bayar di Februari (−0,09 juta) dan utang PPh lebih bayar di Maret (−282 juta), jadi perbedaan penyajian itu teruji. Penanda saja yang dihapus (isi tetap): K-50, K-55, K-56. Bagian E5 (K-10 dst.) diadaptasi dari OPS-40 (registry E5 dan L1 identik dengan OPS-40); yang diubah untuk sewa diberi †.

## 4. Mutasi (MUTASI.csv, 26 baris)

Semua mengubah angka pada masukan yang ada (diperiksa dengan membaca nilai cabang di keluaran yang sudah ada; mutasi sendiri **tidak** dijalankan). Catatan:
- **Hanya tertangkap kunci rinci:** "tanah pindah ke real estat tanpa biaya prasarana" memindahkan nilai antara tanah dalam pengembangan dan real estat; jumlah persediaan, dasar bunga (jumlah keduanya), dan biaya proyek (memakai tanah masuk pengembangan) tidak berubah. Tertangkap lewat `KEMBANG_RP` dan `RE_RP` di POS-RINCI.
- Kemungkinan tertangkap terutama lewat rinci atau kas saja: "utang kontraktor tanpa PPN" dan "pengembalian pembeli tanpa porsi hangus" (laba tidak berubah; liabilitas modal kerja, kas, dan pos rinci berubah).
- "koreksi fiskal final tanpa beban pokok" mengubah PPh badan (PPh tahun berjalan menjadi nol); tertangkap di laporan.
- Mutasi `uji_mutasi_kunci.py` membaca `backtest/PRD-72/MUTASI.csv`, sedangkan kartu meminta `tertutup/MUTASI.csv`; mandor perlu menyalin sebelum menjalankan.
- Tidak ada mutasi shift atau tarif pool E11 (blok tidak ada). Tarif pool E5 sudah diuji mutasi di OPS-40; tidak diulang.

## 5. Cabang tak teruji oleh masukan ini

E11:
- Serah dibatasi selain rencana serah: di semua bulan serah = rencana (stok terjual, PPJB, dan unit siap tidak pernah mengikat). Batas nol stok PPJB dan unit selesai belum terjual hanya sebagian (komersial tahap awal).
- Akresi dilepas saat serah: nol (proyek yang menyerahkan tidak punya porsi uang muka jangka panjang dan akresi terkumpulnya nol).
- Taksiran biaya penyelesaian (posisi neto real estat negatif): tidak terjadi.
- Perpindahan sel dari liabilitas kontrak ke aset kontrak atau sebaliknya: tidak terjadi.
- Pemulihan penurunan nilai (beban negatif): tidak terjadi.
- Uang muka lahan melebihi nilai tanah; potongan uang muka kontraktor dibatasi saldo: tidak mengikat.
- Pool dengan basis nol (seluruhnya tidak terserap): tidak terjadi. Faktor serap < 1 hanya Februari.
- Bunga dikapitalisasi dibatasi bunga pinjaman: tidak mengikat.
- Porsi sepanjang waktu antara 0 dan 1 (campuran): tidak ada.
- Skenario (SKEN_VOL, SKEN_HARGA) pada unit dipesan dan harga: kosong.
- Porsi internal kelas penjualan rumah tapak: kosong.

E5:
- Permintaan melebihi kapasitas (pro rata, ditolak): tidak terjadi. Minimum ditagih, klaim, pungutan, porsi internal E5: kosong.
- Bahan dan energi per satuan layanan, upah harian dan borongan (semua zona BULANAN): nol.
- Saldo pembuka insentif dan aset garis lurus ritel: nol.

Lapis umum:
- Pelunasan rekening koran (hanya penarikan di Maret), pencairan pinjaman, setoran modal, dividen, ongkos kirim, uang muka pelanggan dan pemasok lapis umum, talangan, derivatif, valas, rugi fiskal: kosong.
- Komisi lapis umum untuk kelas penjualan unit (cek ganda): kosong.

## 6. Bagian yang sengaja tidak diuraikan

Memo dan cek engine serta lapis khusus disebut di bagian O tanpa cara hitung; pembanding aktual kosong pada bulan BP.

## 7. Belum selesai

- Mutasi belum dijalankan dengan mesin (dilarang bagi peran ini); status tertangkap menunggu mandor dan kunci.
- Pemeriksaan otomatis E5 tidak dibuat sebagai hitung tangan penuh; E5 identik dengan OPS-40 yang sudah teruji, dan kalimat sewa yang baru (garis lurus, insentif, properti investasi, permintaan dari luas terisi) dicocokkan lewat komposisi lapis umum.
- Nama generik diperiksa dengan membaca.

## Revisi 11
Jenis paket `tb`. Rincian yang boleh dibaca penyusun kunci: `../REVISI-11-KEBIJAKAN.md`. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`. Paket ini tidak punya perakit; KEBIJAKAN disunting langsung.

**Yang berubah.** K-139 (butir 4 dan 5: `IDLE` E11 kini pool dikurangi yang dikapitalisasi, hitungan daya serap menjadi baris memo `OVH_TAK_SERAP`), K-132 dan K-70 (rujukan akun), dan bagian baru O.1: tujuh baris akun TB dan hubungan kontrol. K-17, K-24, K-27, K-127, K-128, K-130, K-144 diperiksa dan tetap benar; batas utang kontraktor yang baru hanya ada di blok konsesi E5, yang kosong di paket ini, dan tidak mengenai utang kontraktor E11 (K-127).

**Pemeriksaan** (mesin tidak saya jalankan):
- `periksa_rev11.py`: 8.199 sel `hasil.csv` dan 447 sel `tb_akhir.csv` lama sama antara `/tmp/dasar11/PRD-72` dan `/tmp/s7/f/PRD-72`; yang baru hanya tiga baris engine dan tiga akun. Sepuluh akun O.1 dihitung dari komponennya: 30 dari 30 sel cocok. Komponennya diambil dari keluaran mesin, jadi yang terbukti adalah isi akun, bukan komponennya.
- Sisa TB = `IDLE` (0 / 41,788 / 41,788 juta) + `K15_HPP_OVH_IDLE` (0 / 312,330 / 312,330 juta); akun neraca berjumlah nol.
- `periksa_penulis.py /tmp/s7/f/PRD-72`: lulus, 0 beda.

**Mutasi (28 baris).** 26 mutasi lama masih terpasang tepat satu kali. Ditambah dua atas baris akun baru: "pengurang overhead dikapitalisasi tanpa proyek sepanjang waktu" dan "pengurang bunga dikapitalisasi tanpa proyek sepanjang waktu". Proyek sepanjang waktu (kawasan apartemen) punya overhead dan bunga dikapitalisasi tidak nol di ketiga bulan, jadi akun TB dan laba pasti bergerak; belum diuji dengan mesin.

**Keraguan.**
- Overhead proyek tak terserap E11 (312,3 juta sejak Februari) dan `IDLE` E5 masih tanpa akun lawan; menunggu keputusan pemilik.
- Celah lama di luar revisi ini, tidak diubah: kebijakan masih tidak menyebut bahwa `POTONGAN` memuat potongan kedua engine. Itu sebab dua sel beda di `SELISIH.md`. Akun laba rugi lain yang tidak kena revisi juga belum didefinisikan.
