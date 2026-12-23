# CATATAN PAKET PRD-26 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Percetakan offset tanpa nama. Tiga produk, satuan pcs hasil cetak:
- kemasan karton lipat (6 up per lembar plano);
- label dan stiker (40 up);
- cetak komersial dan buku (up 0,5, artinya dua lembar plano per pcs; jilid hard cover lewat subkon).

Lima stasiun: pra-cetak dan plate, potong plano, cetak, finishing, uji dan kemas. Semua produk melewati kelima stasiun, jadi celah rute E2 tidak muncul. Tujuh bahan: kertas dan karton, plate, tinta, film dan varnish, lem dan bahan finishing, jasa subkon, karton kemas. Empat kanal: pelanggan merek dan korporasi, penerbit dan agen, instansi dan lembaga, daring.

- Pendapatan 2,11 / 1,79 / 2,62 miliar. Laba kotor ±14–15%. Laba bersih 59 / 21 / 99 juta.
- Mesin cetak adalah stasiun penentu, dengan utilisasi 81% / 97% / 102%.
  - Januari di bawah normal 85%, sehingga ada beban kapasitas menganggur ±9,4 juta.
  - Maret di atas 100%, sehingga satu shift cadangan cetak terbuka.
- Kas 923 juta / 1,17 miliar. Maret turun ke kas minimum 350 juta karena dividen 150 juta, piutang naik, dan stok naik. Rekening koran terpakai ±288 juta.
- Tarif pool yang mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang, dengan saldo laba pembuka sebagai penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.

Pembangkit masukan: `skenario_prd26/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03 (lewat PRD-17) dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua baris ASUMSI L3.** Termasuk yang hanya menggerakkan memo: kapasitas per jam, operator per lini, setup, waktu henti lain, dan revisi terjadi.
  - Lem tidak diisi untuk label, karena perekat sudah ada di bahan stiker.
  - Jasa subkon hanya diisi untuk buku.
  - REJECT_LAIN tidak diisi untuk pra-cetak.
- **Tidak dihidupkan:** semua baris AKTUAL, karena semua bulan berstatus BP. Baris itu: pemakaian, biaya job dikirim, lembar keluar/lolos/waste/sisa, jam terbebankan/menganggur, mutasi GL barang jadi, fisik input/baik/reject, penjualan GL, dan kelompok GL.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, KLAIM_PCT, BASIS_PAKAI, STASIUN_PROSES, LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, serta pool dasar dan tarif.
- Basis pemakaian bahan:
  - kertas: MASUK, sehingga rework mengurangi kertas;
  - tinta, film, dan varnish: PROSES, dengan stasiun cetak bertanda YA;
  - plate, lem, subkon, dan karton kemas: BAGUS.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal ≤ 1e-18).
- **Galat: tidak ada, termasuk galat memo.** Yang muncul hanya 3 peringatan BERIKUT di bulan terakhir.
- `L2.E2.CEK_KAP_UNIT` dan `L1.9.CEK_HC` bernilai 0 di semua bulan.
- `L3.PRD26.CEK_REVISI` bernilai +2 / +1,5 / +2 (dinilai YA). Ini adalah revisi yang tidak ditagih dan ditanggung percetakan, jadi wajar. Lihat celah 1. Di workbook baris ini ditaruh di BATAS OPERASI dan tidak ikut jumlah cek.
- Cek lapis khusus lain tidak nol di bulan BP: CEK_PAKAI, CEK_BIAYA_JOB, CEK_JAM_MESIN, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD. Semuanya membandingkan dengan baris AKTUAL yang kosong. Mesin menandainya "TIDAK dinilai". Ini termasuk celah yang sudah dikenal (cek pembanding aktual tidak dijaga status bulan). CEK_KERTAS dan CEK_KESEIMBANGAN bernilai 0 karena semua isiannya kosong.

## Celah registry BARU (registry tidak diubah)
1. `CEK_REVISI = REVISI_KALI − REVISI_DITAGIH` tidak berpusat di nol. Labelnya "ditagih tidak melebihi terjadi", tetapi setiap revisi yang tidak ditagih membuat cek ini tidak nol, dan mesin menilainya. Usul: `MIN(NOL, REVISI_KALI − REVISI_DITAGIH)`.
2. Pembagi tanpa penjaga di baris yang masuk laporan, bukan memo: `KERTAS_PCS` (÷UP), `PLATE_PCS` (÷PCS_PER_JOB), `TINTA_PCS` (÷UP), `JAM_MESIN_CETAK` (÷LEMBAR_PER_JAM, ÷PCS_PER_JOB), dan `HARGA_JOB` (÷PCS_PER_JOB). Produk yang tidak dicetak, misalnya jasa finishing saja, akan menimbulkan galat yang merambat ke laba rugi. Di skenario ini celah tersebut tidak terpicu karena semua produk dicetak.
3. Pengisi engine memakai nama anggota tetap: `[s=cetak]`, `[s=uji dan kemas]`, `[m=kertas dan karton]`, `[m=plate]`, `[m=tinta]`, dan seterusnya. Kalau nama stasiun atau bahan di anggota.csv berbeda, isian itu tidak masuk ke engine tanpa galat. Mesin hanya memberi peringatan dan nilai 0. Jadi templat generik bergantung pada ejaan anggota.

Catatan, bukan galat:
- `HARGA_JOB` berdimensi p,c tetapi rumusnya hanya p, sehingga harga daftar sama untuk semua kanal.
- `JAM_MESIN_LAIN` dan `REJECT_LAIN` untuk stasiun bergolongan QC diabaikan oleh selektor.
- Jasa subkon lewat persediaan bahan; registry sudah mencatatnya sebagai kandidat naik lapis.

## Workbook
- `model/susunan_prd26.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd26.sh` membangun `p26x.xlsx`/`p26x.json`, dengan keluaran mesin ke `/tmp/p26`. Hasil: LibreOffice 0 galat dari 2.923 rumus; Excel lawan mesin cocok 2.937 dari 2.937 sel; cek neraca 0 tiap bulan; jumlah cek 0.
- `model/uji_ubah_prd26.py`: 6 kasus, semuanya menyentuh input lapis khusus, dan 6 dari 6 cocok penuh.
- Regresi `bash uji.sh` (PRD-03): mesin cocok 7.800 dari 7.800 dan 1.968 dari 1.968; kunci cocok 87 dari 87.
- Baris teks (golongan stasiun, basis upah, basis pakai) dilebur ke rumus, sehingga tidak bisa diubah dari Asumsi.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, dan Register Node, serta tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
