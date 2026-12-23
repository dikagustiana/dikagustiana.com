# CATATAN PENYUSUN: kunci OPS-39 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-39 dan `masukan/` apa adanya; `masukan/` tidak dibuat ulang dan tidak diubah. Skrip: `/home/claude/skenario_ops39/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tanda baris `AKUN:`: debit positif, kredit negatif.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka. Yang dibuka di `backtest/OPS-39/` hanya berkas yang diizinkan kartu. Satu perintah `wc` dengan pola `backtest/OPS-39/*.csv` sempat menampilkan nama berkas CSV di akar folder paket; yang muncul hanya lima berkas yang memang diizinkan. Berkas lain di `skenario_ops39/` tidak dilihat.
2. `KEBIJAKAN.md` sendiri memuat banyak angka hasil ("di masukan ini ..."). Angka itu saya lihat sebelum menghitung dan saya pakai sebagai pemeriksa sesudahnya, bukan sebagai masukan. Yang saya bandingkan (pendapatan, beban pokok, overhead tunai, utilisasi, faktor serap, menganggur, PPN, talangan, sewa, upah harian, kas) cocok pada pembulatan yang tertulis. Akibatnya, kecocokan pada pos-pos itu bukan bukti independen penuh: bila angka di kebijakan berasal dari mesin yang salah menafsirkan kalimatnya sendiri, kunci ini hanya membuktikan kalimat dan angkanya konsisten.
3. Lapis umum mengikuti pola `skenario_ops31/hitung.py`, dibaca ulang butir per butir terhadap OPS-39. Yang berbeda: PPN dan PPh bertanda tinggal di liabilitas, komisi, alokasi entitas, sisa masa saldo awal dibayar di muka, pencairan pinjaman, PPh 29, talangan, dan pendapatan tunai tanpa kanal.

## B. Kalimat yang ambigu atau kurang, dan tafsiran yang dipakai

1. **GP per kg (O.1).** Pembaginya jumlah muatan efektif per shipment kontrak + spot tanpa ditimbang shipment, sesuai kalimat kebijakan. Secara ekonomi ini bukan laba per kg (kira-kira setengahnya). Pos: `L3.OPS39.GP_PER_KG`. Tidak memengaruhi laporan.
2. **Nilai kini sewa (K-64).** Pembayaran diisi hanya Februari dan Maret; nilai kini memakai 40 juta (pembayaran bulan mulai) untuk 36 bulan, anuitas di muka, 11% ÷ 12. Pos: hak guna, liabilitas sewa, penyusutan, bunga, pool 3 kedua engine.
3. **Dasar hari utang dan akrual.** Selalu dibagi hari kalender bulan itu, termasuk hari yang melebihi satu bulan (piutang kontrak 45 hari, utang lain 30 hari di Februari). Tidak dibatasi. Piutang klaim asuransi dikecualikan sejak revisi 11 (bagian H).
4. **Isi gudang dan target stok (K-22, K-122).** Pembagi target adalah hari kalender bulan berjalan, bukan bulan berikut, sesuai kebijakan. Untuk Maret "bulan berikut" = Maret.
5. **Utilisasi 'jam alat ÷ jam tersedia' (K-121).** Jam tersedia sudah dikali jumlah titik kerja dan faktor henti; jam orang tersedia tanpa faktor henti.
6. **Umur aset lama (K-62).** Penghentian penyusutan dihitung dari tanggal register + umur, bukan dari akumulasi. Akumulasi pembuka armada pickup (875 juta) dan forklift dan rak gudang (506,25 juta) lebih besar daripada tanggal register × penyusutan bulanan (840 juta dan 472,5 juta). Dipakai apa adanya; tidak berpengaruh dalam tiga bulan ini.
7. **Akun GA dan akun nol.** Semua akun yang disebut nol di bagian O.2 dan tujuh akun GA lain ditulis dengan nilai 0.
8. **IDLE.** Jumlah kedua engine, kumulatif. Akun ini tidak ikut kontrol jumlah TB.
9. **Batas nol dan batas atas.** Batas pembelian minimal nol, kapasitas ruang carrier, batas upah BPJS Kesehatan dan JP, kas minimum, dan plafon diterapkan di skrip. Di masukan ini kapasitas ruang, batas pembelian, dan revolver tidak pernah mengikat, jadi cabangnya tidak teruji.

## C. Yang tidak ditulis

- `AKUN:ELIMINASI` dan `AKUN:MAP`: akun memo; bagian O.2 tidak menyebut isinya. Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.

## D. Isian yang tidak memengaruhi kunci

`L1.1.STATUS`, `L1.12.JENIS` (dibaca lewat atribut anggota), `L1.12.PLAFON` (revolver tidak ditarik), `L2.E6.HC_HARIAN`, `L2.E1.HC_HARIAN`, `L3.OPS39.PORSI_BELUM_TAGIH` (memo), `L2.E1.LUAS_PRODUK` (satu produk, alokasi 100%), `L2.E6.PORSI_ENERGI` (skenario kosong).

## E. Yang tidak teruji oleh masukan ini

Skenario (L1.17), valas, revolver, rugi fiskal, penghasilan kena pajak negatif, pajak tangguhan negatif, PPh lebih bayar, setoran modal, upah gudang berbasis jam, docking dan unit kelolaan, pembelian dan pelepasan unit, pool dengan basis nol, varians bulan aktual, dan seluruh blok barang E1 (K-112).

## F. Pemeriksaan sendiri

Semua selisih nol pada presisi penuh: TB dan neraca pembuka; tiap bulan aset lawan liabilitas + ekuitas, kas lawan kas metode langsung yang disusun terpisah, mutasi solar, pelumas, dan isi gudang, pool lawan alokasi + menganggur kedua engine, dan biaya bersama lawan E6 + E1. Jumlah akun neraca nol dan jumlah akun laba rugi tanpa IDLE = −laba bersih kumulatif. Penyusun tidak menjalankan pembanding terhadap mesin.

## G. Revisi 10

Masukan tidak berubah. Kunci dan skrip lama disimpan di `/home/claude/skenario_ops39/kunci/lama9/`; pembanding lama lawan baru: `beda_lama9.py` di folder skrip.

1. **Yang diubah di hitungan.**
   - K-24, K-66, K-155, K-81, K-92: uang jalan keluar dari overhead tunai E6, jadi tidak berakrual, tidak berutang, dan tidak berPPN masukan. Biaya rute tetap di dalam. Di uji kas metode langsung uang jalan menjadi pembayaran tunai tersendiri. Beban pokok dan kasbon tetap.
   - K-150, K-110, K-08, K-111, K-151: m3 konsolidasi dari shipment yang diisi; faktor skenario volume dikalikan sekali di shipment dan sekali di m3 keluar.
   - K-28: tetap nol; skrip berhenti bila isian unit kelolaan atau docking terisi, jadi rumus pelepasannya tidak ditulis.
2. **Pos kunci yang berubah** (baru dikurangi lama, rupiah; Januari / Februari / Maret).

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.DASAR_BELI_LAIN | -14.698.560 | -11.559.725 | -16.223.422 |
| L1.13.PPN_MASUKAN | -1.455.158 | -1.144.412 | -1.606.119 |
| L1.13.SALDO_PPN | 1.455.157 | 2.599.570 | 4.205.689 |
| Saldo utang lain-lain (turun) | -15.632.630 | -13.611.575 | -17.254.395 |
| Saldo akrual (turun) | -2.370.735 | -2.064.237 | -2.616.681 |
| L1.15.KAS, TOTAL_ASET, TOTAL_LIAB, MK_LIAB | -16.548.208 | -13.076.242 | -15.665.387 |
| L1.15.AK_OPERASI dan ARUS_KAS_BERSIH | -16.548.208 | 3.471.966 | -2.589.145 |

   Selisih satu rupiah antarpos (misalnya MK_LIAB Maret -15.665.386, AK_OPERASI Maret -2.589.144) berasal dari pembulatan. Akun TB yang ikut: KAS, AKRUAL, UTANG_LAIN, PPN_MASUK. `kunci_rinci.csv` tidak berubah satu baris pun.
3. **Tidak teruji.** Skenario volume dan pelepasan unit kelolaan kosong. Uji coba di luar kunci: dengan skenario volume 10%, m3 keluar dan volume ketiga jasa naik tepat 10% dan semua identitas tetap nol.
4. **Tafsiran.** Tidak ada tafsiran baru yang memengaruhi angka. `KEBIJAKAN.md` memuat angka penanda baru (overhead tunai, kas, saldo PPN) yang terlihat sebelum menghitung; hasilnya cocok tanpa penyesuaian, tetapi itu bukan bukti independen.
5. **Independensi.** Tidak ada berkas terlarang yang dibuka.

## H. Revisi 11

Masukan tidak berubah (md5 kelima berkas sama sebelum dan sesudah). Kunci dan skrip lama disimpan di `/home/claude/skenario_ops39/kunci/lama10/`.

1. **Yang diubah di hitungan.**
   - K-27: piutang klaim = klaim bulan itu × 45 ÷ hari kalender, paling banyak sebesar klaimnya, ditambah klaim bulan lalu × (45 − hari kalender bulan itu, minimal nol) ÷ hari kalender bulan lalu, paling banyak sebesar klaim bulan lalu; bagian kedua nol di Januari.
   - K-122: klaim selisih terima dinilai tanpa biaya proses sendiri. Harga beli kosong, jadi nilainya nol; skrip berhenti bila harga beli, bea, atau ongkos masuk E1 terisi, dan rumus nilainya tidak ditulis.
2. **Pos kunci yang berubah** (baru dikurangi lama, rupiah; Januari tidak berubah).

| Pos | Februari | Maret |
|---|---|---|
| AKUN:ARM_PIUTANG_KLAIM (kini 3.000.000 dan 1.500.000) | -1.821.429 | 1.500.000 |
| L1.15.MK_ASET | -1.821.429 | 1.500.000 |
| L1.15.KAS dan AKUN:KAS | 1.821.428 | -1.500.000 |
| L1.15.AK_OPERASI dan ARUS_KAS_BERSIH | 1.821.428 | -3.321.428 |

   Beda satu rupiah berasal dari pembulatan. Jumlah aset, liabilitas, ekuitas, laba rugi, dan seluruh `kunci_rinci.csv` tidak berubah.
3. **Kontrol.** 47 pemeriksaan bernilai nol pada presisi penuh. Tiap bulan jumlah akun neraca nol dan jumlah akun laba rugi tanpa `IDLE` sama dengan minus laba bersih kumulatif.
4. **Tidak teruji.** Batas atas sisa klaim bulan lalu (tidak mengikat), saldo pembuka klaim (nol), dan nilai klaim selisih terima.
5. **Tafsiran.** Hari klaim yang dipakai untuk sisa klaim bulan lalu adalah isian bulan berjalan; isiannya sama di semua bulan, jadi tidak berpengaruh. Angka penanda di K-27 terlihat sebelum menghitung, jadi kecocokannya bukan bukti independen.
6. **Independensi.** Tidak ada isi berkas terlarang yang dibuka. Satu perintah `ls` menampilkan nama berkas di folder `/home/claude/kerja/`, dan satu lagi nama berkas di akar folder paket ini.
