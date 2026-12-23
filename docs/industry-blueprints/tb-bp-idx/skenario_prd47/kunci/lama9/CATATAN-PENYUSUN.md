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
