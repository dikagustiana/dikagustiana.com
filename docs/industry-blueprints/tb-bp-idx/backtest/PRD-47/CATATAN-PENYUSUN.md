# CATATAN PENYUSUN KUNCI PRD-47

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` selesai. Skrip: `/home/claude/skenario_prd47/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan `python3 -I`).

## Dasar kerja
- `masukan/` dipakai apa adanya, tidak dibuat ulang dan tidak diubah (TAMBAHAN-KUNCI-G, butir 1). Karena itu butir "hasilkan masukan" dan "syarat skenario bernomor P" di kartu tidak berlaku untuk penyusun kunci; tidak ada syarat P yang dinilai di sini.
- Berkas yang dibaca: kartu tugas, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G, KONTRAK.md, KEBIJAKAN.md, DAFTAR-INPUT.csv, POS-LAPORAN.csv, POS-RINCI.csv, POS-SALDO.csv, AKUN-TB.csv, `masukan/*.csv` PRD-47 (KEBIJAKAN PRD-03 tidak dibuka); `skenario_prd03/hitung.py` dan `tulis.py`, `PRD-03/kunci.csv`, `skenario_ops31/tulis.py` (pola format). Tidak ada berkas terlarang yang dibuka.
- Validasi silang yang kuat: biaya per unit precast hasil hitung tangan (K-35) sama dengan harga beli elemen yang diisi di `isian.csv` (L2.E7.HARGA_LOKAL) dengan selisih < 1e-20 rupiah di ketiga bulan. Artinya seluruh rantai plant (volume, reject, kapasitas, shift, bahan, SDM lapis umum, penyusutan, pool, upah) sama dengan hitungan penulis kebijakan sampai bulan Maret.

## Tafsiran yang dipakai (kalimat kurang tegas)
1. **Pemakaian bahan plant dan material kontrak = pemakaian rencana** (standar × (1 + selisih/waste)) untuk persediaan, pembelian, target stok bulan berikut, dan biaya produk/kontrak (K-25, K-120, K-122). Kalimat "pemakaian per bahan/material = jumlah atas produk/kontrak" tidak menyebut standar atau rencana; tafsiran ini satu-satunya yang membuat nilai material terpasang = biaya material kontrak. Pos: BELI_RP, HARGA_RATA, persediaan, beban pokok, PPN masukan, utang usaha.
2. **AKUN:UTANG_PPH** = −(saldo pembuka + beban pajak kini kumulatif − PPh 29 kumulatif); **AKUN:PPH25** = PPh 25 kumulatif (akun aset terpisah). Dasar: akun penampung L1.13.PPH25 = Pajak dibayar di muka, L1.13.BAYAR_PPH29 = Utang PPh badan (DAFTAR-INPUT). Jumlah kedua akun = −saldo L1.13.UTANG_PPH.
3. **AKUN:UTANG_PPN** = −(saldo pembuka + PPN keluaran kumulatif − setoran kumulatif); **AKUN:PPN_MASUK** = PPN masukan kumulatif (pola PRD-03/ops31).
4. **AKUN:SALDO_LABA** = saldo laba laporan (termasuk laba berjalan, dikurangi dividen), mengikuti KONTRAK butir 9 (akun neraca yang punya baris SALDO = baris SALDO itu). Bila TB mesin menahan laba berjalan di akun laba rugi, baris ini akan berselisih sebesar laba kumulatif: itu beda konvensi, bukan salah hitung.
5. **AKUN:AKUM_OCI** = −(akumulasi OCI); pengukuran kembali Maret 20 juta (liabilitas naik) memberi OCI −20 juta, jadi akun bernilai +20 juta (debit).
6. **AKUN:IDLE** = beban kapasitas menganggur plant + kontrak (O.2). **AKUN:PENYISIHAN_PERS** = −cadangan material usang kontrak; **AKUN:PERS_MATERIAL** = saldo material bruto.
7. **L1.13.OCI_UKUR_ULANG** bertanda negatif (−20 juta di Maret) menurut K-57 "tanda berlawanan".
8. **K-29a/K-129a:** tarif pool mengikuti kegiatan (termasuk tarif utilitas lapangan Maret 21.000) dikali indeks inflasi bulan itu, sebagaimana tertulis "pada harga Desember 2026".
9. **K-65:** cicilan saldo pembuka dibayar di muka = 12 juta ÷ sisa masa 3 = 4 juta per bulan; pembayaran Januari 36 juta ÷ 12 = 3 juta per bulan mulai Januari.
10. **Indeks kunci_rinci berdimensi dua** (L3.PRD47.VOL_DITERIMA, L2.E2.PDPT_NETO) ditulis untuk semua 4 produk × 3 kanal plant, pasangan tanpa isian bernilai nol; L2.E2.INPUT_STASIUN untuk 4 produk × 3 stasiun (beton di pencetakan dan curing nol). Dimensi engine memakai anggota lingkup engine (E2 atau E7), bukan kanal L1.
11. **Pemeriksaan kas metode langsung** (bukan kunci): PPN keluaran atas selisih dasar PPN dan dasar piutang kontrak (uang muka diterima, retensi ditahan, retensi ditagih) dianggap diterima tunai, karena kebijakan tidak menaruhnya di piutang. Konvensi ini hanya untuk cek; kunci dari metode tidak langsung (K-103).

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN × 3 bulan dan semua id POS-RINCI tertulis. Akun TB blok tidak hidup (K18_*, K20_*, K3_*, RETUR, VARIANS, KIRIM, dan lain-lain) ditulis nol.

## Hasil pemeriksaan sendiri
116 butir, semua nol dalam presisi penuh: tb_awal berjumlah nol; neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = metode langsung; pool plant dan kontrak habis teralokasi + beban menganggur; upah langsung utuh 0,7/0,3; mutasi bahan, WIP, barang jadi (Rp dan unit), material, uang muka, retensi, provisi pemeliharaan, posisi neto kontrak, dan aset tetap menutup; unit pasokan plant = pemakaian elemen kontrak.

## Yang belum diuji
- Kerugian kontrak (K-119c), VO berharga, skenario, valas, dan pool tanpa basis bernilai nol/tidak terjadi di masukan ini, jadi rumusnya tidak teruji angka.
- Konvensi TB mesin untuk SALDO_LABA dan PPh 29 (tafsiran 2 dan 4) belum pernah dibandingkan.

## Revisi 10
Status: USULAN. Kunci lama disimpan di `/home/claude/skenario_prd47/kunci/lama9/`; pembanding lama lawan baru: `beda_lama9.py`. Masukan tidak berubah.

**K-nn yang diubah di hitungan:** hanya K-111 (dan lewat itu K-112). Nilai kontrak dari anggaran dipakai ulang dari bulan lalu bila kontrak sudah berlaku pada akhir bulan lalu; kontrak mulai berlaku di bulan tanda tangan, atau di Januari bila saldo pembuka buku pesanan tidak nol. Nilai langsung tetap mengikuti isian. Seluruh rantai sesudahnya dihitung ulang, bukan ditambal. Pemeriksaan ditambah tujuh butir: mutasi utang PPh dan saldo PPN tiap bulan, dan nilai kontrak infrastruktur Maret = Februari. Jumlahnya kini 123 butir, semua nol.

**Pos yang berubah.** Januari dan Februari: tidak ada. Maret: 33 baris `kunci.csv` dan 5 baris `kunci_rinci.csv` (rupiah, baru dikurangi lama):

| Pos | Lama | Baru | Selisih |
|---|---|---|---|
| L1.13.PPH_YTD | 275.330.251 | 269.123.932 | -6.206.319 |
| L1.13.PPH | 84.244.381 | 78.038.062 | -6.206.319 |
| L1.13.UTANG_PPH | 35.330.251 | 29.123.932 | -6.206.319 |
| L1.13.PPN_KELUARAN | 1.309.682.229 | 1.308.519.736 | -1.162.493 |
| L1.13.SALDO_PPN | 312.258.478 | 311.095.985 | -1.162.493 |
| L1.13.SALDO_LABA | 2.115.270.889 | 2.093.266.667 | -22.004.222 |
| L1.15.PENDAPATAN | 12.375.552.940 | 12.347.057.444 | -28.495.496 |
| L1.15.HPP | 10.801.759.281 | 10.801.474.326 | -284.955 |
| L1.15.LABA_KOTOR | 1.573.793.658 | 1.545.583.118 | -28.210.540 |
| L1.15.EBIT | 448.732.418 | 420.521.877 | -28.210.541 |
| L1.15.EBITDA | 590.114.694 | 561.904.154 | -28.210.540 |
| L1.15.LSP | 372.929.005 | 344.718.464 | -28.210.541 |
| L1.15.LABA_BERSIH | 272.684.624 | 250.680.402 | -22.004.222 |
| L1.15.LABA_KOMPREHENSIF | 252.684.624 | 230.680.402 | -22.004.222 |
| L1.15.MK_ASET | 22.961.727.304 | 22.923.674.385 | -38.052.919 |
| L1.15.MK_LIAB | 13.969.849.553 | 13.964.060.748 | -5.788.805 |
| L1.15.TOTAL_ASET | 35.180.137.385 | 35.142.084.466 | -38.052.919 |
| L1.15.TOTAL_LIAB | 25.084.866.496 | 25.068.817.799 | -16.048.697 |
| L1.15.EKUITAS | 10.095.270.889 | 10.073.266.667 | -22.004.222 |
| L1.15.AK_OPERASI | -3.539.408.685 | -3.529.148.792 | 10.259.893 |
| L1.15.AK_PENDANAAN | 1.101.342.309 | 1.091.082.416 | -10.259.893 |
| AKUN:PIUTANG | 15.575.971.903 | 15.554.603.059 | -21.368.844 |
| AKUN:ASET_KONTRAK | 1.565.959.205 | 1.549.896.783 | -16.062.422 |
| AKUN:PIUTANG_RETENSI | 36.675.011 | 36.053.357 | -621.654 |
| AKUN:UTANG_BANK | -10.525.205.563 | -10.514.945.670 | 10.259.893 |
| AKUN:UM_KONTRAK | -2.129.189.953 | -2.131.054.914 | -1.864.961 |
| AKUN:PROVISI_PEMELIHARAAN | -166.493.237 | -166.208.282 | 284.955 |
| AKUN:UTANG_PPN | -3.325.475.565 | -3.324.313.072 | 1.162.493 |
| AKUN:UTANG_PPH | -395.330.251 | -389.123.932 | 6.206.319 |
| AKUN:SALDO_LABA | -2.115.270.889 | -2.093.266.667 | 22.004.222 |
| AKUN:PDPT_KONSTRUKSI | -6.649.323.698 | -6.620.828.202 | 28.495.496 |
| AKUN:HPP_PEMELIHARAAN | 66.493.237 | 66.208.282 | -284.955 |
| AKUN:PAJAK_KINI | 275.330.251 | 269.123.932 | -6.206.319 |
| L2.E7.NILAI_KONTRAK_AWAL (kontrak precast infrastruktur) | 14.670.004.226 | 14.421.342.753 | -248.661.473 |
| L2.E7.PDPT_POC (kontrak precast infrastruktur) | 942.637.506 | 914.142.011 | -28.495.495 |
| L2.E7.POTONG_UM (kontrak precast infrastruktur) | 110.025.032 | 108.160.071 | -1.864.961 |
| L2.E7.TAGIH_PIUTANG (kontrak precast infrastruktur) | 586.800.169 | 576.853.710 | -9.946.459 |
| L2.E7.ASET_KONTRAK (kontrak precast infrastruktur) | 947.616.818 | 931.554.397 | -16.062.422 |

Kas akhir Maret tetap 3.000.000.000 (saldo kas minimum); turunnya kebutuhan kas ditampung revolver.

**Tafsiran yang berisiko:**
- Akun baru `KAPITALISASI_BIAYA` bernilai nol (K-117, O.2) dan sengaja tidak diberi baris di `kunci.csv`, mengikuti arahan mandor. Ini mengecualikan kalimat lama "akun blok tidak hidup ditulis nol". `ELIMINASI` dan `MAP` juga tetap tanpa baris, seperti kunci lama.
- Porsi termin Maret dan pendapatan kumulatif memakai nilai kontrak terkunci, sedangkan EAC dan progres tetap memakai anggaran Maret (K-112, K-114).

**Yang belum teruji angka:** kunci untuk kontrak bersaldo pembuka buku pesanan tanpa nilai langsung, dan pembuka `L2.E7.KONTRAK_BERLAKU` / `L2.E7.NILAI_KONTRAK_AWAL` yang terisi (tidak ada di masukan ini).

## Revisi 11
Status: USULAN. Jenis `tb`: hanya akun TB. Kunci lama (hasil revisi 10) disimpan di `/home/claude/skenario_prd47/kunci/lama10/`. Masukan tidak berubah.

**Akun yang ditambah (O.2):** BIAYA_DISERAP, saldo kumulatif -826.756.615; -1.796.063.760; -2.760.240.209. Arus bulan = minus jumlah keempat produk dari:

| Komponen | Januari | Februari | Maret |
|---|---|---|---|
| Upah langsung (K-33, tiga butir) | 318.744.098 | 372.810.041 | 351.510.408 |
| Energi proses (K-28) | 115.590.709 | 124.295.326 | 139.592.355 |
| Overhead per produk (K-32, termasuk bagian mengikuti kegiatan) | 392.421.807 | 472.201.778 | 473.073.685 |
| Jumlah | 826.756.615 | 969.307.145 | 964.176.448 |

Semua komponennya sudah ada di `hitung.py`; berkas itu tidak diubah. Yang diubah hanya `tulis.py` dan `kunci_md.py` (KUNCI.md mendapat bagian 5).

**Kontrol TB (sekarang assert di `tulis.py`, presisi penuh):** jumlah akun neraca = 0 tiap bulan. Jumlah akun laba rugi = minus laba bersih kumulatif + IDLE: -325.815.133; -578.031.425; -828.711.828, selisih nol. Akun yang tidak ditulis: KAPITALISASI_BIAYA (nol), ELIMINASI, dan MAP (memo).

**Bukti pos lain tetap:** perbandingan dengan salinan lama hanya menunjukkan 3 baris BIAYA_DISERAP baru (549 menjadi 552 baris). Semua pos laporan dan akun lama sama; `kunci_rinci.csv` sama byte demi byte. 123 pemeriksaan tetap nol.

**Catatan:** perubahan K-131 dan K-133 (jam orang kontrak nol) tidak diterapkan di skrip karena keadaannya tidak terjadi di masukan ini; bila masukan berganti, bagian itu harus ditambahkan. Tidak ada tafsiran baru yang berisiko.
