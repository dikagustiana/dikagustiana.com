# CATATAN PENYUSUN KUNCI OPS-76

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_ops76/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).
Bahan yang dibaca: kartu `tugas/kunci-OPS-76.md`, bagian "Untuk PENYUSUN KUNCI" di `tugas/TAMBAHAN-KUNCI-G.md`, `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` OPS-76 (hanya dibaca, tidak diubah), serta `skenario_ops40/hitung.py`, `tulis.py`, `kunci_md.py`, `OPS-40/kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` sebagai pola.
Tidak ada registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, isi lama `skenario_ops76/`, mesin, alat, keluaran mesin, `/tmp`, atau berkas `.xlsx` yang dibuka.

## 1. Kalimat ambigu atau kurang dan tafsiran yang dipakai

| No | Kalimat / tempat | Tafsiran yang dipakai | Pos terpengaruh |
|---|---|---|---|
| 1 | K-222: daftar butir tagihan terbit lawan kalimat "Hasilnya sama dengan: pendapatan berulang × (1 − porsi prabayar) + … + perangkat ditagih". Kedua rumusan berbeda sebesar **realisasi aset kontrak bundel**: daftar butir (dengan "− kenaikan aset kontrak bundel") menghasilkan berulang × (1 − porsi) **+ realisasi** − kenaikan belum ditagih + aktivasi ditagih + perangkat ditagih. | Dipakai **daftar butir** (definisi utama; secara ekonomi realisasi bukan potongan tagihan). Selisih lawan kalimat ringkas = realisasi: pascabayar 40,0 jt / 46,9 jt / 52,7 jt, broadband 4,2 jt / 5,8 jt / 7,1 jt per bulan. | L2.E10.TAGIH (pascabayar, broadband), piutang dan cadangan kanal pascabayar dan broadband, beban kerugian piutang, PPN keluaran, saldo PPN, MK, arus kas operasi, kas, aset, PPh (lewat CKPN), saldo laba |
| 2 | K-215: "(harga perangkat ditagih + imbalan layanan berulang selama masa komitmen)". Imbalannya diisi Rp/pelanggan (`KOMITMEN_KONTRAK_E10`), sedangkan rumus per unit perangkat; pascabayar hanya 0,3 perangkat per pelanggan baru. | Nilai `KOMITMEN_KONTRAK_E10` paket itu ditambahkan langsung ke harga perangkat per unit, tanpa dibagi perangkat per pelanggan. Handset 2.663.101,60; modem 547.368,42 per unit. | L2.E10.PDPT_PERANGKAT, ASET_BUNDEL, realisasi, PDPT_NETO, pungutan E10, beban garansi, tagihan terbit, semua turunan |
| 3 | K-229: menit keluar mitra "ditetapkan lapis khusus = menit keluar per mitra". | `MENIT_KELUAR_MITRA` (label "per mitra") dipakai sebagai pemakaian per mitra, dikali 14 mitra ditagih: 14 × 350.000 × Rp150 = Rp735 jt per bulan. | L2.E10.BIAYA_PAKAI_O mitra, HPP_O, beban pokok, overhead tunai E10, akrual, PPN masukan, utang lain-lain |
| 4 | K-80, K-90, K-243: faktor (1 − porsi penjualan internal) di kanal grosir. | Dikalikan ke **seluruh** dasar kanal itu, termasuk pembayaran di muka yang diperhitungkan dan yang diterima (bunyi rumus apa adanya), bukan hanya ke pendapatan neto. | Piutang dan dasar PPN kanal grosir |
| 5 | O.3 akun TB berdasarkan sifat: `GAJI_POKOK` ("komponen biaya SDM"), `POTONGAN` (+ amortisasi insentif), `LAIN_LAIN`. | `GAJI_POKOK` = gaji bulanan semua kelompok termasuk tunjangan dan lembur (label AKUN-TB "gaji, tunjangan, lembur"); BPJS dasar tanpa lembur. `LAIN_LAIN` = −(input lain-lain + jaminan dipotong) karena pendapatan bertanda kredit. Uji silang: seluruh akun TB kunci + saldo laba TB (awal − dividen) − IDLE = 0 tiap bulan (O.3, sejak Revisi 11 akun `HPP` memuat pemakaian suku cadang). | Baris `AKUN:` laba rugi |
| 6 | K-65: saldo pembuka biaya dibayar di muka; `SISA_MASA_AWAL` kosong. | Kosong = sama dengan masa manfaat (catatan DAFTAR-INPUT): 240 jt ÷ 12 = 20 jt per bulan, ditambah 960 jt ÷ 12 = 80 jt. | Beban umum, prepaid, AMORT_PREPAID |
| 7 | K-103: "penyesuaian pengukuran kembali imbalan kerja". | Sama dengan pola OPS-40 yang cocok penuh: kenaikan liabilitas imbalan dari pengukuran kembali (30 jt Maret) dikeluarkan dari arus kas operasi (tidak berkas). | Arus kas operasi Maret |
| 8 | K-25: penambahan hak bulan itu ikut diamortisasi; sisa masa hak lapis khusus diisi, `SISA_BULAN_E5` kosong. | Amortisasi = (saldo lalu + penambahan) ÷ sisa masa hak; 220 jt tiap bulan. Pungutan regulator: sisa bulan kosong, amortisasi nol. | AMORT_HAK, saldo hak, penyusutan total, EBITDA |
| 9 | K-63: aset dijual Maret. | Tidak disusutkan Maret; laba = 950 jt − (1.800 jt − 933,33 jt) = 83,33 jt. | Lain-lain, LABA_JUAL_ASET, aset tetap |
| 10 | K-64: tujuan sewa PABRIK. | Penyusutan aset hak guna masuk pool 3 E5 (35%) dan pool 4 E10 (65%); bunga sewa Februari nol. | Pool, beban pokok, beban keuangan |
| 11 | Akun TB `SALDO_LABA` (laba belum ditutup lawan saldo SALDO_LABA). | Tidak ditulis di kunci (sama dengan OPS-40), hanya dipakai di uji silang TB. `UTANG_PPN`/`PPN_MASUK` dan `UTANG_PPH`/`PPH25` ditulis bruto mengikuti KONTRAK butir 9 dan pola OPS-40. | – |
| 12 | `kunci_rinci.csv` "per anggota dimensi". | Ditulis untuk seluruh kombinasi anggota (t × c = 12, o × c = 24), kombinasi tak hidup bernilai nol. | kunci_rinci.csv |

## 2. Syarat P

Menurut TAMBAHAN-KUNCI-G (berlaku di atas kartu), masukan sudah ditetapkan dan tidak ada syarat skenario bernomor. Pembagi tidak dijaga yang dipakai (okupansi normal, jam orang, masa di muka dan insentif, sisa masa hak, umur pelanggan, SSP, sisa umur perangkat, umur manfaat PL, jam operasi, utilisasi normal, hari kalender) semuanya tidak nol pada masukan ini.

## 3. Pos yang dilewati dan yang belum selesai

- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
- Akun TB yang tidak ditulis: `SALDO_LABA` (lihat no. 11), `KAPITALISASI_BIAYA` dan `KAPITALISASI_BUNGA` (nol, lihat Revisi 11), `ELIMINASI` dan `MAP` (memo).
- Cabang yang tidak teruji oleh masukan ini (tidak muncul di kunci): pro rata permintaan melebihi kapasitas E5, batas nol kas prabayar E10, penarikan rekening koran (kas selalu di atas minimum), pool tanpa basis, valas, skenario L1.17, blok tak hidup (layanan, konten, konsesi selain hak dan pungutan, fase teknologi, lisensi, kompensasi).
- Pemeriksaan kas metode langsung tidak dibuat; yang dibuat: neraca seimbang tiap bulan dan saldo pembuka, kas akhir = kas awal + arus kas bersih, semua mutasi saldo engine, pool habis teralokasi + menganggur, biaya bersama terbagi habis ke dua engine, biaya pasokan = penjualan internal, dan TB lengkap menutup.

## Revisi 11

Skrip yang dilanjutkan adalah versi kerja 9. Revisi 10 hanya mengubah kalimat dan menambah satu akun nol, jadi kunci tidak dihitung ulang waktu itu.

1. **Akun yang berganti isi.** `AKUN:HPP`, dulu nol, kini nilai suku cadang situs E5 yang dipakai kedua tipe (K-24) pada harga rata-rata (K-27), kumulatif, debit. Januari 224.706.109; Februari 441.945.693; Maret 673.392.218. Tidak memuat perangkat E10. Komponennya sudah ada di hitungan lama; tidak ada K-nn lain yang diubah di skrip. Pembandingnya tepat sama: saldo awal persediaan + pembelian kumulatif − saldo akhir.
2. **Akun nol yang tidak diberi baris.** `KAPITALISASI_BUNGA` (revisi 11) dan `KAPITALISASI_BIAYA` (revisi 10), nol di ketiga bulan. `REVISI-11-KEBIJAKAN.md` menyebut yang pertama perlu ditambahkan, tetapi `arahan11-kunci-tb.md` butir 5 dan pesan tugas melarang menambah baris nol. Yang kedua diikuti.
3. **Kontrol TB, pecahan penuh.** Jumlah akun neraca, termasuk saldo laba yang dihitung di skrip tetapi tidak ditulis di kunci, tepat nol tiap bulan. Jumlah semua akun laba rugi tepat sama dengan negatif laba bersih kumulatif + saldo `IDLE` (0; 58.284.723; 247.200.006).
4. **Bukti tidak ada yang lain berubah.** Dibandingkan dengan salinan lama di `skenario_ops76/kunci/lama10/`: beda `kunci.csv` hanya nilai tiga baris `AKUN:HPP`; `kunci_rinci.csv` sama byte demi byte.
5. **Tambahan K-25c** (batas utang kontraktor, bunga dikapitalisasi) nol dan tidak teruji di masukan ini. Tidak ada tafsiran baru yang berisiko.
