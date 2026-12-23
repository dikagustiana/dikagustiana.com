# CATATAN PENYUSUN: skenario dan kunci OPS-67 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-67, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-41 (masukan, kebijakan, kunci, catatan penyusun, tiga skrip hitung tangan) sebagai pola format dan lapis umum. Skrip: `/home/claude/skenario_ops67/hitung.py`, `tulis.py`, `kunci_md.py`. Berkas ini ditulis paling akhir, sesudah semua berkas lain jadi.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `tugas/` selain berkas tugas sendiri, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. **Pelanggaran kecil yang diakui:** satu kali `ls /home/claude/backtest/OPS-41/masukan` di awal kerja (untuk melihat nama berkas masukan OPS-41). Hasilnya hanya lima nama berkas yang memang boleh dibaca (`anggota.csv`, `isian.csv`, `periode.csv`, `saldo_awal.csv`, `tb_awal.csv`). Selain itu, di folder OPS-67 hanya dipakai `test -e` pada sembilan nama berkas keluaran saya sendiri (untuk memastikan tidak menimpa apa pun; semuanya belum ada).
3. BP-SKEMA §1–§3 tidak dibaca (di `kerja/`). `PRD-03/masukan/anggota.csv` (disebut bagian P sebagai pola dimensi lapis umum) tidak dibaca karena tidak ada di daftar yang boleh; polanya diambil dari `OPS-41/masukan/anggota.csv`.
4. Lapis umum disalin dari `skenario_ops41/hitung.py`, lalu setiap K-nn bagian A dan F–N dibandingkan kalimat per kalimat dengan OPS-41 (lewat `diff` dua berkas kebijakan yang boleh dibaca); semua butir bertanda † dibaca ulang. Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Tanda baris `AKUN:`.** Debit positif, kredit negatif (sama dengan `tb_awal.csv` dan kunci OPS-41). Akun laba rugi kumulatif sejak Januari; akun neraca saldo akhir.
2. **Akun mana menampung apa (kebijakan tidak menyebut).** `K16_PDPT_KOMISI` = komisi saja; `K16_PDPT_INSENTIF` = insentif volume; `K16_POT_PROMO` = pengurang pendapatan K-15a butir 6 (bisa berisi promo, poin terbit, atau insentif mitra); `K16_BEBAN_PROMO` = K-15a butir 7; `K16_HPP_PAYMENT` = biaya kartu saja (kompensasi, selisih, penipuan di akun masing-masing); `K16_OVH_*` = pool 4–9 bagian dasar + bagian kegiatan; `K16_KAS_TITIPAN` = kas dibatasi K-24 semua kanal (termasuk bagian dana jamaah); `K16_UM_PELANGGAN` = uang muka engine K-26; `UPAH_HARIAN` = upah pemandu K-52; `PENY` = semua aset register (termasuk PABRIK); `JASA_MANAJEMEN` = alokasi biaya bersama; `IDLE` = beban menganggur kumulatif (reklasifikasi; dikeluarkan dari uji neraca saldo, pola OPS-41). `UM_BELI`, `UM_JUAL`, `UTANG_USAHA` ditulis nol. `AKUN:SALDO_LABA` tidak ditulis. Selisih di baris `AKUN:` dibaca sebagai beda penyajian lebih dulu.
3. **Isi beberapa baris `POS-RINCI` (label pendek):** `L2.E12.KOMISI` = komisi saja tanpa insentif volume; `L2.E12.BIAYA_PEMBAYARAN` = biaya kartu saja; `L2.E12.UPAH_VARIABEL` = upah pemandu harian (K-52), bukan upah variabel teralokasi; `L2.E12.SETOR_T` = setoran K-22 butir 4; `L2.E12.OVH_KANAL` = alokasi + bagian kegiatan; `L2.E12.BIAYA_LANGSUNG` = K-37 per kanal tanpa beban menganggur; `L2.E12.HARGA_RATA` kanal agen = saldo Rp ÷ stok (tanpa pembelian). Bila mesin memaksudkan lain, selisih penuh di baris itu saja.
4. **Isian "jebakan" yang sengaja diisi (menguji kalimat "hanya kanal …"):** tingkat komisi 5% di `paket tur grup` (prinsipal) diabaikan, komisi nol (bagian B); biaya akomodasi 50.000 per unit di `hotel dan akomodasi darat` (agen) memberi biaya tur nol karena unit blok dipakai nol (K-29). Bila mesin tidak menolnya, selisih di pendapatan, PPN, dana titipan, dan biaya langsung.
5. **K-12 dan K-22.** Komisi dipotong dari dana titipan memakai komisi neto (termasuk insentif volume, dikurangi komisi batal), seperti kalimat K-22 butir 2.
6. **K-15a.** Pendapatan sebelum imbalan memuat pendapatan poin kedaluwarsa (butir 5). Di `paket tur grup` (PENGGUNA) poin terbit ikut menjadi pengurang; insentif mitra di kanal itu seluruhnya beban promo. Promo visa Februari 6% membuat batas mengikat: pendapatan neto visa Februari tepat nol.
7. **K-21 dan K-23 di kanal tanpa kredit.** Kewajiban baru K-23 nol di tiket, hotel, visa (porsi kredit kosong), sehingga setoran K-23 nol di sana; syarat P butir 8 "setoran positif" saya baca berlaku di kanal yang punya arusnya (K-23 di korporat, K-27a di tiket). Kanal prinsipal tidak punya piutang refund atau dana titipan.
8. **K-24.** Kas dibatasi berubah karena refund **dibayar**; di `perjalanan ibadah` hanya suku dana jamaah yang hidup. Kenaikan kas dibatasi dikurangkan dari arus kas operasi, terpisah dari aset modal kerja.
9. **K-26.** Uang muka = NTB prinsipal bulan berikut × hari ÷ hari kalender bulan itu; Maret memakai NTB Maret (K-03).
10. **K-28 kanal agen.** Hari stok blok tidak diisi; target nol; pembelian max(0; hangus − stok awal) = 0; stok hanya turun karena hangus (tiket 10%, korporat 5%). Hotel dan visa tanpa hangus, stok tetap.
11. **K-28b.** Februari deposit dipakai dibatasi saldo (218,3 juta lawan 361,7 juta yang diminta); Maret saldo nol.
12. **K-29.** Biaya pihak ketiga di `paket tur grup` (prinsipal) memakai unit terjual sebelum pembatalan. Biaya tur memakai unit blok dipakai (sesudah pembatalan).
13. **K-29c.** Visa punya biaya pihak ketiga tetapi hari utang biaya kosong: utang biaya nol (dibayar tunai); dasar PPN masukan tetap memuatnya. Deposit dipakai mengurangi dasar utang, bukan dasar PPN.
14. **K-30, K-31.** Jam tersedia = (orang LANGSUNG × porsi bersama + pemandu) × jam kerja × hari kerja. Upah layanan per kanal = seluruh biaya SDM LANGSUNG (gaji, upah pemandu, THR, bonus, BPJS) menurut porsi jam layanan.
15. **K-32 pool 3** memuat penyusutan register PABRIK **dan** hak guna `kantor layanan` (tujuan PABRIK, mulai Februari).
16. **K-32a, K-34.** Bagian kegiatan dibebankan langsung (sistem menurut unit, pusat layanan menurut jam), tanpa faktor serap. Faktor serap dikenakan ke bagian tetap kesembilan pool, termasuk pool 1–3. Tarif pusat layanan Maret tidak ditulis (kosong), bukan nol.
17. **K-40, K-41.** Pengiriman memakai unit sebelum pembatalan. Komisi dibayar = pendapatan neto kanal × persen; tunai, tanpa PPN.
18. **K-80.** Dasar prinsipal = nilai ditagih = NTB − refund (biaya layanan nol di prinsipal). `perjalanan ibadah` porsi kena PPN 50%.
19. **K-52, K-56.** Upah pemandu diindeks upah, masuk dasar utang gaji LANGSUNG, tidak masuk dasar BPJS, THR, bonus.
20. **K-82.** Saldo PPN Februari −7,6 juta (lebih bayar) tetap di liabilitas modal kerja; setoran Maret nol.
21. **K-83.** Rugi fiskal awal 100 juta dikurangkan tiap bulan dari penghasilan kena pajak kumulatif.
22. **K-103.** Arus operasi dikurangi kerugian pengukuran kembali (15 juta, Maret) karena kenaikan liabilitas imbalan kerja itu nonkas (pola OPS-41 yang cocok penuh).
23. **Ditulis dua kali** (pola OPS-41): saldo pembuka aset register di `isian.csv` (`HARGA_AWAL`, `AKUM_AWAL`) dan `saldo_awal.csv` (`HARGA`, `AKUM`); tujuan aset, tujuan sewa, jenis fasilitas di atribut `anggota.csv` dan `isian.csv`. Dimensi `w` (AGEN, PRINSIPAL) ditulis di `anggota.csv` walau tidak ada isian berindeks `w`. Peran dan pelanggan menurut kontrak hanya di `isian.csv` (bagian P).
24. **Tidak ditulis** (kosong menurut kebijakan): `L1.14.UM_PELANGGAN`, `L1.14.UM_PEMASOK`, semua L1.17, `L2.E12.PORSI_INTERNAL`, semua sel L2.E12 yang diisi lapis 3, pembanding aktual. `L1.14.DPO_BAHAN` diisi 14 walau tidak berpengaruh (pembelian bahan nol).
25. **Saldo pembuka modal kerja** (piutang, utang lain, akrual, utang gaji dan BPJS, saldo engine) adalah angka rekaan bulat, tidak diturunkan dari rumus hari; hanya kas dibatasi pembuka diturunkan dari rumus P butir 21. Saldo laba pembuka adalah penyeimbang (1.153.300.000).

## C. Syarat skenario bagian P

Kedua puluh dua syarat terpenuhi; bukti angka di `KUNCI.md` bagian 8. Catatan tafsiran untuk butir 8 ada di B.7. Semua pembagi wajib tidak nol diuji dengan `assert` (stok + pembelian blok di setiap kanal dan bulan termasuk kanal agen, jam tersedia, jumlah jam layanan, unit, jam sistem, luas, NTB dan unit tiap kanal, NTB tiap peran, jumlah unit blok dipakai, laba kotor tiap kanal).

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Batas "minimal nol" di K-22, K-23, K-27a, dan K-28 butir 4 (kanal prinsipal) tidak pernah terpicu (memang diminta syarat P). Batas K-15a mengikat hanya di kanal PENGGUNA (visa); kasus mengikat di kanal MERCHANT dan pendapatan sebelum imbalan negatif tidak teruji.
2. Rekening koran hanya diuji pelunasan (Januari, lunas penuh); penarikan tidak teruji. Utilisasi tidak pernah di atas 1. PPh badan tidak pernah lebih bayar.
3. Porsi kredit hanya di satu kanal; uang muka pelanggan dan pemasok lapis umum, dana talangan, valas, skenario L1.17, derivatif, kas dibatasi lain, PPh final, `HC_KHUSUS`, sewa dengan saldo pembuka tidak teruji.
4. Hanya tiga bulan BP; pembanding aktual dan cek bagian O (kuota, kapasitas, struktur) tidak masuk kunci.
5. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan yang terpisah: 255 identitas di `KUNCI.md` bagian 7, neraca saldo dari baris `AKUN:` berjumlah nol, dan jumlah akun laba rugi = laba bersih kumulatif. Tidak ada uji kas metode langsung (berbeda dari OPS-41), karena model menetto PPN dan dana pelanggan sebagai sisa arus kas; kas hanya diuji lewat identitas neraca.

## Revisi 10

Dikerjakan oleh penyusun lanjutan dari `REVISI-10-KEBIJAKAN.md`, K-20, K-80, K-90 di `KEBIJAKAN.md`, dan skrip pendahulu. Salinan kunci dan skrip lama ada di `/home/claude/skenario_ops67/lama/`. Skrip lama dijalankan dulu ke folder sementara dan menghasilkan kunci lama serta kelima berkas masukan sama byte demi byte, jadi semua beda di bawah berasal dari perubahan revisi 10 saja.

**K-nn yang diubah di hitungan**
- K-20: ditambah PPN di dalam tagihan kredit = dasar PPN keluaran kanal (K-80) × porsi kredit × porsi kena PPN × tarif PPN. Korporat berkredit: 9.879.408 / 9.056.124 / 10.702.692 (Januari / Februari / Maret).
- K-90: piutang = (tagihan kredit + PPN di dalam tagihan kredit) × 30 ÷ hari kalender. Saldo pembuka piutang 1.750.000.000 dan cadangan 17.500.000 dipakai apa adanya.

**Pos kunci yang berubah (baru dikurangi lama, Rp)**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| AKUN:PIUTANG | -167.489.605 | -169.982.010 | -181.447.072 |
| L1.15.KAS, AKUN:KAS | +167.489.605 | +169.982.010 | +181.447.072 |
| L1.15.MK_ASET | -165.814.709 | -168.282.190 | -179.632.601 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | +167.489.605 | +2.492.405 | +11.465.062 |
| AKUN:CKPN (kredit mengecil) | +1.674.896 | +1.699.820 | +1.814.470 |
| AKUN:CKPN_BEBAN (kumulatif) | -1.674.896 | -1.699.820 | -1.814.470 |
| L1.15.BEBAN_JUAL | -1.674.896 | -24.924 | -114.650 |
| L1.15.EBIT, EBITDA, LSP | +1.674.896 | +24.924 | +114.650 |
| L1.13.PPH | +368.477 | +5.484 | +25.223 |
| L1.13.PPH_YTD, L1.13.UTANG_PPH, L1.15.MK_LIAB, L1.15.TOTAL_LIAB, AKUN:PAJAK_KINI; AKUN:UTANG_PPH dengan tanda terbalik | +368.477 | +373.960 | +399.184 |
| L1.15.LABA_BERSIH, L1.15.LABA_KOMPREHENSIF | +1.306.419 | +19.441 | +89.428 |
| L1.13.SALDO_LABA, L1.15.EKUITAS | +1.306.419 | +1.325.860 | +1.415.288 |
| L1.15.TOTAL_ASET | +1.674.896 | +1.699.820 | +1.814.471 |

Beda antarpos dalam satu baris paling banyak Rp 1 karena pembulatan. `kunci_rinci.csv` tidak berubah: `L2.E12.TAGIH_KREDIT` tetap tanpa PPN dan tidak ada pos rinci lain yang bergantung pada piutang.

**Pemeriksaan.** 255 identitas nol dalam pecahan penuh; neraca saldo dari baris `AKUN:` berjumlah nol; `tb_awal.csv` selaras dengan `saldo_awal.csv`; md5 kelima berkas masukan tidak berubah. Piutang tiga bulan juga dihitung ulang terpisah dari volume dan harga, hasilnya sama.

**Tafsiran dan kejanggalan**
1. PPN di dalam tagihan kredit memakai dasar K-80, jadi tidak dikurangi pengurang pendapatan (insentif mitra korporat).
2. Beban kerugian piutang Januari menjadi -1.308.909 (pemulihan) karena saldo pembuka masih cara lama. Ini penyesuaian sekali yang disebut K-90; tidak dibetulkan.
3. `REVISI-10-KEBIJAKAN.md` menyebut akun TB SALDO_LABA ikut berubah, tetapi kunci ini sejak semula tidak menulis baris `AKUN:SALDO_LABA` (bagian B butir 2). Tetap tidak ditulis; saldo laba diuji lewat `L1.13.SALDO_LABA`.
