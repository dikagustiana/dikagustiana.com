# CATATAN PENYUSUN KUNCI PRD-14

Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-14 dan `masukan/` yang sudah ditetapkan (tidak diubah; angka dibaca apa adanya sebagai pecahan penuh). Skrip: `/home/claude/skenario_prd14/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Lapis umum disesuaikan dari `skenario_prd01/hitung.py`; butir bertanda † dibaca ulang. Bagian B–E ditulis baru.

Bahan yang dibaca: kartu tugas, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G (dibaca berbatas baris 1–21), `KONTRAK.md`, `PRD-14/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `PRD-14/masukan/*.csv`, `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py` (80 baris pertama). Tidak ada berkas terlarang yang dibuka (tanpa registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, isi lama `skenario_prd14/`, mesin, keluaran, `.xlsx`, atau `/tmp`).

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN × 3 bulan dan semua pos POS-RINCI dapat dihitung dari KEBIJAKAN.

## Tafsiran atas kalimat yang ambigu atau kurang

1. **TB akun PPN dan PPh (pos `AKUN:UTANG_PPN`, `AKUN:PPN_MASUK`, `AKUN:UTANG_PPH`, `AKUN:PPH25`).** KEBIJAKAN tidak menyebut cara saldo bertanda dipecah ke akun TB. Dipakai pola kunci PRD-01 dan KONTRAK butir 9 (bruto per akun): UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(saldo awal + beban pajak kini kumulatif), PPH25 = PPh 25 kumulatif. Jumlah pasangan = saldo bertanda di laporan (diperiksa).
2. **Energi boiler (K-28).** `BOILER_M3` ("per m³ bata ringan") dikalikan unit **masuk tahap autoklaf**, karena K-28 menyatakan energi = unit masuk tahap × pemakaian per unit masuk dan input itu mengisi sel ENERGI_UNIT tahap autoklaf. Memengaruhi L2.E3.ENERGI bata ringan, biaya produk, akrual, PPN masukan, utang lain.
3. **Batubara (K-28).** Ton batubara = ton masuk kiln (umpan) × (panas spesifik ÷ nilai kalor × ton klinker per ton umpan); nilai kalor skalar per bulan berlaku untuk kedua semen.
4. **Rendemen kiln dan klinker beli bergantung bulan.** Porsi klinker beli Maret 0,15 mengubah faktor rendemen kiln dan klinker beli per ton di Maret; target stok bahan Februari memakai pemakaian Maret (dengan porsi baru), sehingga pembelian klinker beli Februari melonjak. Ini akibat langsung K-26/K-03, dicatat karena sensitif.
5. **Aset tanpa NILAI_SISA (kiln, peralatan kantor) = nilai sisa nol** (K-04). Akumulasi pembuka kiln (30 M) tidak sama dengan 90 bulan × penyusutan garis lurus; dipakai apa adanya dari register, penyusutan tetap (95 M − 0) ÷ 240 per bulan.
6. **Pelepasan truk curah Maret (K-63).** Harga dan akumulasi per akhir Februari dihapus, tanpa penyusutan Maret; rugi 743.750.000 di lain-lain; `AKUN:LABA_JUAL_ASET` bertanda positif (rugi).
7. **Biaya dibayar di muka pembuka (K-65†).** Cicilan = 60 jt ÷ MASA_MANFAAT 12 (sisa masa awal kosong) = 5 jt per bulan, ditambah 120 jt ÷ 12 dari pembayaran Januari.
8. **Biaya shift tambahan (K-22a, K-52†, K-56†).** Masuk upah harian dan borongan kelompok LANGSUNG dan akun UPAH_HARIAN, ikut dasar utang gaji, tidak menambah dasar BPJS, dialokasi ke produk menurut jam orang; tidak masuk L2.E3.UPAH_VARIABEL.
9. **Jam orang upah harian (K-52).** Jam orang tahap JAM = unit masuk tahap × jam orang per unit masuk di tahap pencetakan dan pencampuran (bukan jam orang produk total).
10. **Shift tambahan (K-22a).** min(shift cadangan; ceil(kekurangan ÷ jam satu shift)), dengan jam satu shift memakai persen henti tahap; Maret pengantongan: ceil(24,03 ÷ 197,6) = 1.
11. **Akun laba rugi yang ditulis.** Hanya akun di tabel O.2 yang bernilai atau disebut eksplisit (termasuk VARIANS, LISTING, JASA_MANAJEMEN, PROVISI_BEBAN, PAJAK_TANGGUHAN bernilai nol). GA_ selain sewa kantor, ATK, jasa profesional, serta akun "nol di masukan ini" (SELISIH_KURS, K3_, K18_, dst.) tidak ditulis. `AKUN:SALDO_LABA` tidak ditulis karena konvensi penutupan TB laba rugi ke saldo laba tidak diatur (sama dengan kunci PRD-01).
12. **Pool listrik/air/pemeliharaan mesin (K-29a).** Bagian gerak = tarif × jam mesin semua produk dan tahap × indeks inflasi, dibebankan ke produk menurut jam mesin produk; ikut overhead tunai (PPN masukan, utang lain, akrual) dan akun OVH_ terkait.
13. **Klaim (K-12)** dari pendapatan kotor; **retur (K-13)** dari (kotor − potongan); pengiriman memakai volume dikirim sebelum retur.
14. **Faktor serap Januari.** Utilisasi kiln 0,8593 > 0,85, jadi faktor serap 1 (sesuai narasi K-31); Februari pencetakan 0,777 → 0,91411.

## Syarat P
Tidak berlaku untuk gelombang ini (tambahan butir 1: tidak ada syarat skenario). Pembagi bagian P(b) diperiksa: semua pembagi tanpa penjaga positif; rendemen kiln bata ringan dan mortar nol dan tidak dipakai sebagai pembagi.

## Pemeriksaan sendiri (semua selisih nol, presisi pecahan)
tb_awal berjumlah nol dan selaras dengan saldo_awal; neraca pembuka seimbang; aset = liabilitas + ekuitas tiap bulan; kas metode tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; alur massa antartahap dan unit keluar tahap terakhir = produksi; mutasi unit dan Rp barang jadi, mutasi bahan, biaya bahan per produk = pemakaian Rp; kredit produk ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + beban menganggur; bagian gerak habis dialokasi; SDM LANGSUNG habis dialokasi; mutasi saldo PPN. Semua id isian/saldo_awal ada di DAFTAR-INPUT/POS-SALDO; pos kunci.csv di POS-LAPORAN atau AKUN-TB; id kunci_rinci.csv sama dengan POS-RINCI.

## Yang belum selesai atau tidak teruji
- Cabang PPN lebih bayar, PPh lebih bayar, revolver ditarik (kas selalu di atas minimum setelah Januari), skenario L1.17, valas, provisi, uang muka, dan pajak tangguhan tidak teruji oleh masukan ini.
- Pos memo lapis khusus O.1 (biaya per ton klinker, peta FSLI, dsb.) tidak masuk POS-RINCI dan tidak dihitung.
