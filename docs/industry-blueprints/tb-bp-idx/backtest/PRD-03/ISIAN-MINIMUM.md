# ISIAN MINIMUM PRD-03: 2 produk × 2 kanal × 3 bulan

Tujuan: membuat model PRD-03 menghasilkan laporan yang bermakna tanpa mengisi semua 204 input ASUMSI. Dokumen ini membagi input ke tiga kelas:
- **WAJIB:** tanpa input ini laporan kosong, tidak bermakna, atau terjadi pembagian dengan nol.
- **DIANJURKAN:** menghidupkan blok lapis umum agar back test mencakup kebijakan pentingnya.
- **AMAN KOSONG:** blok netral; kosong berarti nol.

Kebijakan hitung ada di `KEBIJAKAN.md` (nomor K-nn). Format berkas mengikuti `KONTRAK.md`.

Aturan umum isian:
- Isi pada lapis paling khusus. Bila ada baris L3 yang mengisi sel engine, isi baris L3-nya dan biarkan sel engine kosong. Daftar pasangan ada di bagian 3.
- Input yang tetap sepanjang horizon boleh diisi dengan `periode = *`.
- Nilai teks ditulis persis, tanpa tanda kutip:
  - status `BP`;
  - tujuan `PABRIK` / `JUAL` / `UMUM`;
  - jenis fasilitas `BERJANGKA` / `REVOLVER`;
  - basis upah `JAM` / `BORONG` / `BULANAN`;
  - kelompok bahan `ADONAN` / `MINYAK` / `KEMASAN`.
- Format bulan:
  - bulan siap pakai, bulan lepas, dan bulan mulai sewa memakai `YYYY-MM` (mis. `2027-02`);
  - tanggal perolehan aset lama memakai `YYYY-MM`;
  - bulan THR dan bulan bonus memakai nomor bulan `1`–`12`.

---

## 1. periode.csv

| periode | hari_kalender | status |
|---|---|---|
| 2027-01 | 31 | BP |
| 2027-02 | 28 | BP |
| 2027-03 | 31 | BP |

Isi juga `L1.1.STATUS` = `BP` untuk `*` di isian.csv.

---

## 2. anggota.csv: anggota dimensi yang diperlukan

Nama anggota yang dipakai selektor harus ditulis **persis** seperti di tabel (huruf kecil untuk bahan, stasiun, dan energi; huruf besar untuk enum). Atribut ditulis dengan kunci = id baris atribut. Nilai yang sama juga diisi di isian.csv (periode `*`).

| dimensi | lingkup | anggota | atribut | catatan |
|---|---|---|---|---|
| p | E2 | roti tawar | | produk panggang, tanpa minyak goreng |
| p | E2 | makanan ringan goreng | | produk goreng, memakai minyak |
| c | E2 | ritel modern | | DSO panjang |
| c | E2 | pasar tradisional | | DSO pendek |
| s | E2 | campur | `L2.E2.BASIS_UPAH=BULANAN` | stasiun pertama (hulu) |
| s | E2 | oven | `L2.E2.BASIS_UPAH=JAM` | nama wajib `oven` (dipakai selektor energi dan reject) |
| s | E2 | kemas | `L2.E2.BASIS_UPAH=BORONG` | nama wajib `kemas`; stasiun terakhir |
| m | E2 | tepung terigu | `L3.PRD03.KELOMPOK_BAHAN=ADONAN` | |
| m | E2 | gula | `L3.PRD03.KELOMPOK_BAHAN=ADONAN` | |
| m | E2 | minyak goreng | `L3.PRD03.KELOMPOK_BAHAN=MINYAK` | nama wajib `minyak goreng` |
| m | E2 | kemasan primer | `L3.PRD03.KELOMPOK_BAHAN=KEMASAN` | nama wajib `kemasan primer` |
| m | E2 | karton | `L3.PRD03.KELOMPOK_BAHAN=KEMASAN` | resep diisi langsung di engine |
| j | E2 | gas | | nama wajib `gas` |
| j | E2 | listrik | | nama wajib `listrik` |
| g | E2 | SDM tidak langsung | | 10 pool wajib, **urutan tetap** seperti baris ini sampai asuransi pabrik |
| g | E2 | staf pabrik | | |
| g | E2 | penyusutan pabrik | | |
| g | E2 | listrik pabrik | | |
| g | E2 | air dan utilitas | | |
| g | E2 | pemeliharaan mesin | | |
| g | E2 | pemeliharaan bangunan | | |
| g | E2 | rumah tangga pabrik | | |
| g | E2 | mutu dan sanitasi | | |
| g | E2 | asuransi pabrik | | |
| k | L1 | LANGSUNG | | lima nama enum wajib persis |
| k | L1 | TIDAK_LANGSUNG | | |
| k | L1 | STAF_PABRIK | | |
| k | L1 | JUAL | | |
| k | L1 | UMUM | | |
| u | L1 | PABRIK | | tiga nama enum wajib persis |
| u | L1 | JUAL | | |
| u | L1 | UMUM | | |
| d | L1 | keuangan dan umum | | satu departemen cukup |
| a | L1 | oven lini 1 | `L1.11.TUJUAN=PABRIK` | aset lama (register) |
| a | L1 | mesin kemas baru | `L1.11.TUJUAN=PABRIK` | capex Jan–Feb, siap pakai Feb (dianjurkan) |
| a | L1 | kendaraan distribusi | `L1.11.TUJUAN=JUAL` | aset lama; dilepas Mar (dianjurkan) |
| a | L1 | peralatan kantor | `L1.11.TUJUAN=UMUM` | aset lama |
| l | L1 | gudang barang jadi | `L1.12.TUJUAN_SEWA=PABRIK` | mulai Feb (dianjurkan) |
| f | L1 | kredit investasi | `L1.12.JENIS=BERJANGKA` | saldo pembuka, angsuran bulanan |
| f | L1 | rekening koran | `L1.12.JENIS=REVOLVER` | **hanya satu** fasilitas REVOLVER |

Tidak perlu: `n` (peta GL, hanya bulan aktual) dan `e` (entitas). Stasiun "fermentasi dan bentuk" boleh ditambahkan di antara campur dan oven, tetapi tidak diperlukan.

---

## 3. Pasangan lapis khusus → engine (isi baris L3, biarkan sel engine kosong)

| Isi baris ini | Mengisi |
|---|---|
| L3.PRD03.TRADE_SPEND[c] | persen potongan dagang semua produk di kanal itu |
| L3.PRD03.RETUR_PASAR[p,c] | persen retur |
| L3.PRD03.KEDALUWARSA[p] | persen penghapusan barang jadi |
| L3.PRD03.REJECT_OVEN[p] | reject stasiun `oven` |
| L3.PRD03.REJECT_KEMAS[p] | reject stasiun `kemas` |
| L3.PRD03.TRIM_PCT + L3.PRD03.REWORK_KEMAS | porsi rework |
| L3.PRD03.TAKARAN_BATCH[p,m ADONAN] + BERAT_ADONAN_BATCH + SUSUT_MASAK + BERAT_PAK + OVERWEIGHT | resep bahan ADONAN |
| L3.PRD03.OIL_UPTAKE[p] + BERAT_PAK | resep `minyak goreng` |
| L3.PRD03.KEMASAN_PAK[p] | resep `kemasan primer` |
| L3.PRD03.GAS_UNIT[p], LISTRIK_UNIT[p] + BERAT_PAK | energi `gas` dan `listrik` di stasiun `oven` |
| L3.PRD03.BIAYA_RETUR_PAK[c] | beban penjualan khusus engine per kanal |
| L3.PRD03.KELOMPOK_BAHAN[m] (atribut bahan) | basis pemakaian bahan: `KEMASAN` dipakai per pak bagus, `MINYAK` per unit yang keluar stasiun `oven`, `ADONAN` per unit masuk stasiun pertama |
| (tanpa isian; lapis khusus menandai sendiri) | stasiun `oven` sebagai titik pakai minyak |

Jadi **jangan** mengisi: L2.E2.DISKON_PCT, L2.E2.RETUR_PCT, L2.E2.PENGHAPUSAN_PCT, L2.E2.REWORK_PCT, L2.E2.BEBAN_JUAL_LAIN, L2.E2.REJECT_PCT[s=oven atau kemas], L2.E2.RESEP[m=ADONAN, minyak goreng, kemasan primer], L2.E2.ENERGI_UNIT[s=oven], L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES.

---

## 4. WAJIB (60 input: 57 ASUMSI + 3 AKTUAL register aset)

### Kalender dan status
- L1.1.STATUS (`BP`), L1.1.HARI_LIBUR (per bulan; termasuk hari Minggu)

### Penjualan (per p × c, per bulan)
- L2.E2.VOL_JUAL, L2.E2.HARGA
- L3.PRD03.TRADE_SPEND[c], L3.PRD03.RETUR_PASAR[p,c]

### Kapasitas dan jam (per s, atau per p × s)
- L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT
- L2.E2.JAM_MESIN_UNIT[p,s] (> 0 minimal di satu stasiun per produk)
- L2.E2.JAM_ORANG_UNIT[p,s] (> 0 untuk semua stasiun yang berpekerja)
- L2.E2.KAP_NORMAL (> 0; persen dari jam tersedia)
- L2.E2.BASIS_UPAH[s] (lihat anggota)
- L2.E2.TARIF_BORONG[s=kemas], L1.9.TARIF_JAM_HARIAN

### Resep dan bahan (per p, per m, atau per p × m)
- L3.PRD03.BERAT_PAK, L3.PRD03.SUSUT_MASAK, L3.PRD03.BERAT_ADONAN_BATCH
- L3.PRD03.TAKARAN_BATCH[p,m ADONAN]
- L3.PRD03.KELOMPOK_BAHAN[m] (juga atribut anggota)
- L3.PRD03.OIL_UPTAKE[p=makanan ringan goreng] (roti tawar dibiarkan kosong)
- L3.PRD03.KEMASAN_PAK[p]
- L2.E2.RESEP[p, m=karton]
- L2.E2.HARGA_LOKAL[m], L2.E2.DIO_BAHAN[m]

### Reject
- L3.PRD03.REJECT_OVEN[p], L3.PRD03.REJECT_KEMAS[p]

### Energi
- L3.PRD03.GAS_UNIT[p], L3.PRD03.LISTRIK_UNIT[p]
- L2.E2.HARGA_ENERGI[j] (tingkat harga dasar Desember 2026; model mengindeks inflasi)

### Barang dalam proses dan barang jadi
- L2.E2.HARI_WIP[p], L2.E2.DIO_JADI[p]

### Overhead pabrik
- L2.E2.PORSI_BERSAMA = 1 (periode `*`)
- L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_MUTU_DASAR
- L2.E2.LUAS_PRODUK[p] (wajib > 0 bila pemeliharaan bangunan diisi)

### SDM (per k)
- L1.9.HC_DASAR, L1.9.GAJI_POKOK, L1.9.TUNJANGAN untuk kelima kelompok. LANGSUNG mewakili pekerja bulanan stasiun `campur`; isi juga TIDAK_LANGSUNG dan STAF_PABRIK agar pool 1–2 terisi.

### Beban umum
- Minimal dua pos dasar, mis. L1.10.SEWA_KANTOR_DASAR dan L1.10.PROFESIONAL_DASAR

### Aset tetap (aset lama: oven lini 1, kendaraan distribusi, peralatan kantor)
- L1.11.TUJUAN, L1.11.UMUR
- L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL (AKTUAL register; isi di isian.csv, periode `*`)

### Pajak
- L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN[c], L1.13.PORSI_PPN_MASUKAN, L1.13.TARIF_PPH

### Modal kerja
- L1.14.DSO[c] (berbeda antarkanal), L1.14.DPO_BAHAN, L1.14.DPO_LAIN

### Pendanaan
- L1.12.JENIS[f] (kedua fasilitas), L1.12.BUNGA_PCT[f], L1.12.ANGSURAN[f=kredit investasi]
- L1.12.PLAFON[f=rekening koran], L1.12.KAS_MIN

Catatan: jumlah 60 dihitung per id input (termasuk 3 AKTUAL register aset), bukan per sel. Sisa 147 ASUMSI ada di bagian 5 (dianjurkan) dan 6 (aman kosong).

---

## 5. DIANJURKAN (menghidupkan kebijakan penting lapis umum)

| Blok | Input | Saran isi |
|---|---|---|
| Indeks | L1.1.INFLASI, L1.1.NAIK_UPAH | inflasi bulanan kecil tiap bulan; kenaikan upah di Januari saja |
| Lembur, THR, bonus | L1.9.LEMBUR_PCT, L1.9.FAKTOR_THR, L1.9.BULAN_THR, L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS | BULAN_THR = `3` agar pembayaran THR jatuh di horizon; bonus boleh di luar horizon |
| BPJS | L1.9.TARIF_KES, BATAS_KES, TARIF_JHT, TARIF_JKK, TARIF_JKM, TARIF_JP, BATAS_JP | isi batas hanya untuk Kesehatan dan JP; batas lain kosong (tanpa batas) |
| Hari bayar | L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS, L1.12.HARI_AKRUAL | |
| Imbalan kerja | L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON | beban tiap bulan; pesangon satu kali |
| Pool lain | L2.E2.POOL_AIR_DASAR, POOL_RT_PABRIK_DASAR, POOL_ASURANSI_PABRIK_DASAR, L2.E2.POOL_VAR_PCT[g] | porsi variabel untuk listrik, air, dan pemeliharaan mesin; pool lain kosong |
| Kapasitas | L2.E2.HENTI_PCT | pilih kapasitas normal sehingga minimal satu bulan di bawah normal (agar beban kapasitas menganggur muncul) |
| Bahan | L2.E2.SELISIH_PAKAI[m], L3.PRD03.OVERWEIGHT, L3.PRD03.TRIM_PCT, L3.PRD03.REWORK_KEMAS | |
| Kedaluwarsa | L3.PRD03.KEDALUWARSA[p] | perlu stok barang jadi pembuka > 0 |
| Penjualan | L2.E2.KLAIM_PCT, L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2, L3.PRD03.BIAYA_RETUR_PAK | |
| Beban jual | L1.8.KIRIM_UNIT[c], L1.8.KOMISI_PCT[c], L1.8.PROMOSI_DASAR, L1.8.LISTING[c] | |
| Piutang | L1.14.CKPN_PCT[c] | |
| Capex | L1.11.CAPEX[a=mesin kemas baru] (Jan dan Feb), L1.11.BULAN_SIAP (`2027-02`), L1.11.NILAI_SISA | |
| Pelepasan | L1.11.BULAN_LEPAS[a=kendaraan distribusi] (`2027-03`), L1.11.HASIL_JUAL (isi di bulan itu) | jangan melepas aset di Januari |
| Sewa | L1.12.TUJUAN_SEWA, MULAI_SEWA (`2027-02`), MASA_SEWA, BAYAR_SEWA (sama setiap bulan mulai Feb), DISKONTO | |
| Biaya dibayar di muka | L1.12.PREPAID_BAYAR (satu kali di Jan), L1.12.MASA_MANFAAT (`*`) | bila saldo pembuka biaya dibayar di muka tidak nol, isi juga L1.12.SISA_MASA_AWAL (sisa bulan manfaat saldo pembuka; kosong berarti sama dengan MASA_MANFAAT) |
| PPh | L1.13.PPH25 (tiap bulan), L1.13.KOREKSI | RUGI_FISKAL_AWAL bila diisi wajib periode `*` (nilai sama tiap bulan) |
| Lain-lain | L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA | |
| Ekuitas | L1.13.DIVIDEN atau L1.13.SETOR_MODAL (salah satu, satu bulan) | |

Sisanya, termasuk L1.9.BATAS_JHT, L1.9.BATAS_JKK, L1.9.BATAS_JKM (kosong = tanpa batas), L1.9.UKUR_ULANG, L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI, L1.13.BAYAR_PPH29, L1.13.PAJAK_TANGGUHAN_SALDO, L1.13.RUGI_FISKAL_AWAL, L1.12.CAIR, L1.18.BIAYA_BERSAMA/PORSI_ENTITAS, dan pos beban umum dasar lain (L1.10.UTIL_KANTOR_DASAR, KOMUNIKASI_DASAR, ATK_DASAR, PERJALANAN_DASAR, IZIN_DASAR, ASURANSI_DASAR, TI_DASAR, PEML_KANTOR_DASAR, REPRESENTASI_DASAR, SUMBANGAN_DASAR, BANK_DASAR, LAIN_UMUM_DASAR), boleh diisi bila penyusun ingin cakupan lebih luas.

---

## 6. AMAN KOSONG (blok netral; kosong = nol)

- **Valas dan skenario:**
  - L1.1.KURS, L2.E2.HARGA_USD
  - L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS
  - L1.17.SKEN_VOL, SKEN_HARGA, SKEN_BAHAN, SKEN_ENERGI, SKEN_UPAH
- **Derivatif dan kas dibatasi:** L1.12.DERIVATIF_NW, DERIVATIF_KAS, PORSI_LINDUNG, KAS_DIBATASI_LAIN
- **Talangan dan uang muka:** L1.14.TALANGAN, HARI_TAGIH_TALANGAN, UM_PELANGGAN, UM_PEMASOK
- **SDM khusus dan sel CEK saja:**
  - L1.9.HC_KHUSUS
  - L2.E2.KAP_JAM, L2.E2.ORANG_PER_LINI, L2.E2.HC_HARIAN, L3.PRD03.UMUR_SIMPAN
- **Sel engine yang sudah diisi L3 (jangan diisi):**
  - L2.E2.DISKON_PCT, RETUR_PCT, PENGHAPUSAN_PCT, REWORK_PCT, BEBAN_JUAL_LAIN
  - L2.E2.REJECT_PCT (selain stasiun campur, opsional)
  - L2.E2.ENERGI_UNIT (selain stasiun oven, opsional)
  - L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES (kosong berarti semua bahan dipakai per unit masuk stasiun pertama)
- **Internal dan kapitalisasi:** L2.E2.PORSI_INTERNAL, PORSI_KAPITAL, MASA_AMORT_PENGEMBANGAN, SISA_MASA_PENGEMBANGAN_AWAL (sisa masa amortisasi saldo pembuka; kosong berarti sama dengan masa amortisasi)
- **Shift tambahan:** L2.E2.SHIFT_CADANGAN[s], L2.E2.BIAYA_SHIFT_DASAR[s]. Kosong berarti tidak ada shift yang bisa dibuka. Bila diisi, biaya per shift ditulis pada tingkat upah awal; model mengindeks sendiri.
- **Overhead mengikuti kegiatan:** L2.E2.POOL_LISTRIK_TARIF, POOL_AIR_TARIF, POOL_PEML_MESIN_TARIF (Rp per jam mesin, harga awal). Kosong berarti pool itu jumlah tetap per bulan. Bila diisi:
  - POOL_*_DASAR pool itu hanya memuat bagian yang tidak mengikuti jam mesin, supaya tidak terhitung dua kali;
  - L2.E2.POOL_VAR_PCT pool itu hanya memilah bagian dasar; bagian bertarif selalu dihitung variabel dan tidak kena faktor serap;
  - biaya energi proses per produk (L3.PRD03.GAS_UNIT, LISTRIK_UNIT) adalah jalur lain; jangan memasukkan listrik yang sama di dua jalur.
- **Cukai dan pita:** L2.E2.PUNGUT_TARIF, PUNGUT_PAJAK_PCT, PUNGUT_PORSI_KELUAR, PUNGUT_RUSAK_PCT, PUNGUT_DIO_PITA, PUNGUT_TUNDA_PCT, PUNGUT_HARI_TUNDA, PUNGUT_JAMINAN_PCT, PUNGUT_REFUND_PCT
- **PPN hasil tembakau, NRV, garansi:** L2.E2.PPN_HT_HJE, PPN_HT_TARIF, CAD_NRV_UNIT, GARANSI_PCT, GARANSI_UNIT, GARANSI_PAKAI_PCT
- **Royalti, rabat, retur, PPnBM, usang:** L2.E2.ROYALTI_PCT, ROYALTI_MIN, HARI_BAYAR_ROYALTI, HARI_LIAB_DISKON, HARI_LIAB_RETUR, HAK_KEMBALI_PCT, PPNBM_TARIF, HARI_SETOR_PPNBM, USANG_BAHAN_PCT, USANG_JADI_PCT
- **Semua AKTUAL selain register aset:** L1.11.PENY_GL, L1.16.POSISI, L1.16.AKTUAL_GL, L2.E2.PAKAI_GL, COGM_KARTU, COGM_GL, GARANSI_PAKAI_GL, L3.PRD03.TIMBANG_AKTUAL, POTONG_AKTUAL, REJECT_AKTUAL, PAK_BAGUS_AKTUAL, RETUR_R2C

---

## 7. saldo_awal.csv (per 31 Des 2026): baris yang perlu saldo pembuka

Saldo pembuka harus sama dengan `tb_awal.csv`, dan neraca pembuka harus seimbang (aset = liabilitas + ekuitas). Baris yang tidak diisi bernilai nol. Isi dengan nilai yang wajar untuk bulan Desember. Pos modal kerja yang dihitung dari hari tetap perlu saldo pembuka, karena arus kas Januari memakai perubahannya.

| id | indeks | isi |
|---|---|---|
| L1.15.KAS | | kas dan bank |
| L1.14.PIUTANG | c | piutang usaha termasuk PPN |
| L1.14.CKPN_SALDO | c | cadangan kerugian piutang (positif) |
| L2.E2.STOK_UNIT | m | stok bahan dalam satuan (kuantitas) |
| L2.E2.SALDO_BAHAN | m | nilai stok bahan; = stok satuan × harga rata-rata Desember |
| L2.E2.SALDO_WIP | p | barang dalam proses |
| L2.E2.STOK_JADI_UNIT | p | stok barang jadi (pak, kuantitas) |
| L2.E2.SALDO_JADI | p | nilai barang jadi; = stok pak × biaya per pak Desember |
| L1.11.HARGA | a | **sama dengan** L1.11.HARGA_AWAL aset itu |
| L1.11.AKUM | a | **sama dengan** L1.11.AKUM_AWAL aset itu (positif) |
| L1.11.ADP | a | 0 (kecuali ada AdP pembuka) |
| L1.12.PINJAMAN | f | saldo kredit investasi; saldo rekening koran (boleh 0) |
| L1.12.ROU, L1.12.LIAB_SEWA | l | 0 bila sewa mulai Februari |
| L1.12.PREPAID_SALDO | | 0 |
| L1.12.AKRUAL | | beban akrual Desember |
| L1.12.PROVISI | | 0 atau saldo provisi |
| L1.14.UTANG_BAHAN | | utang usaha bahan termasuk PPN |
| L1.14.UTANG_LAIN | | utang opex termasuk PPN |
| L1.9.UTANG_GAJI | k | utang gaji per kelompok |
| L1.9.UTANG_BPJS | k | utang iuran per kelompok |
| L1.9.UTANG_THR | k | THR terakru sejak pembayaran terakhir |
| L1.9.UTANG_BONUS | k | bonus terakru |
| L1.9.LIAB_IMBALAN | | liabilitas imbalan kerja |
| L1.13.SALDO_PPN | | PPN kurang bayar Desember (disetor Januari) |
| L1.13.UTANG_PPH | | utang PPh badan (boleh 0) |
| L1.13.PAJAK_TANGGUHAN_SALDO | | 0 atau saldo neto |
| L1.13.MODAL | | modal disetor |
| L1.13.SALDO_LABA | | penyeimbang neraca pembuka |
| L1.13.AKUM_OCI | | 0 |

Bila ada, isi juga L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK, dan L1.12.KAS_DIBATASI_LAIN (selain itu 0).

---

## 8. Hal yang harus dihindari skenario
- Pembagian dengan nol:
  - jam orang total produk = 0;
  - jumlah basis pool = 0 untuk pool yang terisi (mis. luas produk kosong padahal pemeliharaan bangunan diisi);
  - kapasitas normal kosong;
  - stok + produksi = 0 untuk produk yang dijual;
  - stok + pembelian = 0 untuk bahan yang dipakai.
- Lebih dari satu fasilitas REVOLVER.
- Pelepasan aset di bulan pertama.
- Pembayaran sewa yang berubah di tengah masa sewa.
- Harga energi, tarif jam harian, tarif borongan, biaya per shift tambahan, dan tarif pool yang sudah memasukkan inflasi; model mengindeks sendiri (K-07).
