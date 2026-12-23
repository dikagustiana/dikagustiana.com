# CATATAN PENYUSUN: kunci OPS-63 (REKAAN)

Isi berkas ini sudah disesuaikan dengan revisi 10 (bagian F). Kunci dihitung dari `KEBIJAKAN.md` OPS-63 dan `masukan/` apa adanya. Skrip: `/home/claude/skenario_ops63/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Kebijakan diikuti persis, juga bila perlakuannya janggal; kejanggalan dicatat di bagian C dan tidak dibetulkan.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka atau dijalankan. Yang dibaca: arahan dan kartu tugas, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G.md, KONTRAK.md, KEBIJAKAN dan lima daftar CSV OPS-63, `masukan/*.csv` OPS-63, serta contoh OPS-46 yang diizinkan.
2. `ls` dijalankan pada `/home/claude/skenario_ops63/` untuk mengecek folder skrip. Nama `tulis_masukan.py` terlihat; isinya tidak dibuka. Daftar judul TAMBAHAN-KUNCI-G.md juga terlihat, tanpa isi bagian lain.
3. KEBIJAKAN memuat beberapa angka hasil sebagai contoh (faktor serap, beban menganggur Februari, beban pajak kini Februari, kas Maret, dan lain-lain). Angka itu tidak dipakai sebagai masukan, hanya dibandingkan sesudah hitungan selesai, dan yang dibandingkan cocok. Jadi untuk pos tersebut kunci tidak sepenuhnya buta terhadap contoh.

## B. Tafsiran yang dipakai

1. **Celah kas pada penjualan internal (K-142, K-19, K-103).** Arus kas mengikuti metode tidak langsung K-103 apa adanya. Lihat C.1. Terpengaruh: kas, arus kas operasi, saldo revolver Maret, jumlah aset, jumlah liabilitas.
2. **Harga VO kosong (K-112).** "Kosong" dibaca sebagai nilai nol atau tidak diisi, lalu diganti harga kontrak per satuan item. Tidak berpengaruh, karena satu-satunya VO punya harga isian.
3. **Porsi VO sah** hanya mengenai VO bulan itu; tidak ada pengesahan susulan atas VO bulan lalu.
4. **`L3.OPS63.FSLI_11`** hanya memuat uang muka proyek harga tetap, sesuai O.1; uang muka layanan terkelola tidak ikut.
5. **Sewa (K-64).** Bunga bulan mulai nol. Nilai kini memakai pembayaran Februari untuk seluruh 24 bulan.
6. **Akun `IDLE` dan `K8_BENCH`** ditulis walau isinya juga ada di akun sifat, sesuai O.2.
7. (Dihapus di revisi 10: akun `K18_PROVISI_GARANSI` tidak ada lagi.)
8. **Akun bernilai nol** (derivatif, talangan, tujuh akun GA, varians, dan sejenisnya) ditulis nol. Lima akun yang menurut O.2 tidak muncul (`HPP_JASA`, `PENJUALAN`, `PERS_BAHAN`, `ELIMINASI`, `MAP`) tidak ditulis.
9. **`kunci_rinci.csv`** memuat semua kombinasi anggota, termasuk yang nol (mis. `PDPT_NETO` lini × kanal yang tidak dipakai).

## C. Kejanggalan akuntansi yang diikuti, tidak dibetulkan

1. **Eliminasi internal memakai dua dasar berbeda.** Pendapatan dan pembelian dikurangi 10% dari pendapatan neto, tetapi piutang dan PPN hanya dikurangi 10% dari dasar tagihan. Pekerjaan belum ditagih dan pengakuan uang muka tidak dieliminasi. Bedanya, 10% × (kenaikan pekerjaan belum ditagih + pendapatan dari uang muka), masuk ke kas lewat metode tidak langsung tanpa ada pembayaran nyata: kas lebih rendah 109.848.955 di Januari, lebih tinggi 31.345.955 di Februari, lebih rendah 80.520.381 di Maret (jumlah tiga bulan 159.023.381 lebih rendah). Neraca tetap seimbang. Kas metode langsung hanya cocok sesudah celah ini dimasukkan. Di Maret celah kumulatif ini ikut menentukan besar penarikan revolver.
2. (Selesai di revisi 10: utang gaji engine dihapus, tinggal satu utang gaji, K-56.)
3. **Porsi internal ikut mengurangi dasar PPN uang muka konsultasi** (K-19 butir 7). 10% uang muka yang diterima (60 juta di Januari, 40 juta di Maret) masuk kas dan liabilitas penuh, tetapi tidak kena PPN keluaran: 6,6 juta dan 4,4 juta.
4. **PPN masukan 10% yang tidak dapat dikreditkan** tidak dibebankan ke mana pun dan tidak menjadi bagian utang (K-81).
5. **Saldo pembuka aset pengembangan 400 juta tidak diamortisasi** (K-28).
6. **Unsur laba dalam jam internal** tidak dieliminasi: yang dikurangkan nilai jual, dan biaya proyek kumulatif memakai nilai jual penuh (K-142).
7. **35% upah tenaga lepas konsultasi dibebankan ke proyek** (K-143), dan seluruh 35% SDM LANGSUNG selalu masuk biaya kontrak tanpa beban menganggur (K-133). Karena pendapatan proyek mengikuti biaya, biaya menganggur ikut menaikkan persentase penyelesaian.
8. (Selesai di revisi 10: jumlah akun neraca TB nol di ketiga bulan.)
9. **Pajak lebih bayar Maret** tetap mengurangi liabilitas, tidak dipindah ke aset (K-84).

## D. Pemeriksaan

- 113 butir identitas tepat nol dalam pecahan penuh (neraca, mutasi saldo termasuk utang PPh dan PPN, pool, eliminasi, kas).
- `tb_awal.csv` berjumlah nol dan sama dengan `saldo_awal.csv` untuk semua akun.
- Laba dari akun laba rugi TB berbeda dari laba bersih tepat sebesar `K8_BENCH` + `IDLE` (O.2); jumlah akun neraca TB tepat nol tiap bulan.
- Semua baris `isian.csv` terpakai di hitungan, kecuali `L1.12.JENIS`: jenis fasilitas ditetapkan dari urutan anggota (`kredit investasi` berjangka, `rekening koran` revolver) dan sama dengan isiannya.

## E. Dilewati dan tidak teruji

- Tidak ada pos yang dilewati: 41 pos laporan, 129 akun, dan 40 pos rincian terisi untuk tiga bulan.
- Tidak teruji oleh data ini: skenario, valuta asing, kerugian kontrak, posisi liabilitas kontrak sesudah pembuka, retensi ditagih, pelunasan revolver, PPN lebih bayar, porsi terserap di atas 1.
- `KUNCI.md` dan kedua CSV memakai hitungan yang sama, jadi KUNCI.md bukan bukti terpisah.

## F. Revisi 10

**K-nn yang diubah di hitungan:** K-15 (dikali unit ditagih ÷ unit dikerjakan), K-19 butir 7 dan K-80 (dasar PPN keluaran tersendiri, memuat uang muka diterima), K-34 dan K-96 (utang gaji engine dihapus), K-28 (cicilan saldo pembuka disiapkan, nol karena sisa masa kosong), O.1 dan O.2. K-111 tidak mengubah hitungan karena kedua kontrak memakai harga langsung.

**Pos yang berubah (baru − lama, rupiah; dari angka yang sudah dibulatkan):**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN; juga LABA_KOTOR, EBIT, EBITDA, LSP (beda paling banyak 1 rupiah karena pembulatan) | -1.579.725 | -1.268.835 | -1.908.962 |
| PPH | -347.539 | -279.144 | -419.972 |
| PPH_YTD, UTANG_PPH | -347.539 | -626.683 | -1.046.654 |
| LABA_BERSIH, LABA_KOMPREHENSIF | -1.232.185 | -989.691 | -1.488.991 |
| PPN_KELUARAN | 59.226.230 | -139.572 | 39.390.014 |
| SETOR_PPN | 0 | 59.226.230 | -139.572 |
| SALDO_PPN | 59.226.230 | -139.572 | 39.390.015 |
| SALDO_LABA, EKUITAS (termasuk +30 juta saldo pembuka) | 28.767.815 | 27.778.123 | 26.289.132 |
| KAS, TOTAL_ASET (beda paling banyak 1 rupiah) | -144.169.340 | -229.311.218 | 0 |
| MK_LIAB | -172.937.154 | -257.089.341 | -194.068.925 |
| TOTAL_LIAB | -172.937.154 | -257.089.341 | -26.289.132 |
| AK_OPERASI | -144.169.340 | -85.141.878 | 61.531.425 |
| AK_PENDANAAN (penarikan revolver) | 0 | 0 | 167.779.792 |
| ARUS_KAS_BERSIH | -144.169.340 | -85.141.877 | 229.311.218 |

Pos laporan lain tidak berubah. Akun TB `KAS`, `UTANG_PPH`, `UTANG_PPN`, `UTANG_BANK`, `SALDO_LABA`, `PAJAK_KINI`, dan `K8_PDPT_ULANG` ikut berubah. Akun baru: `K8_HPP` dan `KAPITALISASI_BIAYA`. Akun dihapus: `K8_UTANG_GAJI` dan `K18_PROVISI_GARANSI`. Di kunci rinci hanya `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`; pos lain sama.

**Tafsiran baru yang berisiko:**
1. `K8_HPP` diisi kumulatif biaya barang yang dipakai semua lini (K-25), termasuk pengerjaan ulang dan selisih pakai.
2. Perbandingan unit di K-15 memakai jumlah unit lini atas semua kanal.
3. `KAPITALISASI_BIAYA` kredit kumulatif sejak Januari, tanpa dikurangi amortisasi.

**Kejanggalan yang tetap:** celah kas C.1 tidak disentuh revisi ini dan besarnya sama.

**Independensi revisi 10:** `ls` atas `backtest/OPS-63/*.csv` memperlihatkan nama dan ukuran `MUTASI.csv`, `banding.csv`, dan `banding_rinci.csv`; ketiganya tidak dibuka. Contoh baru di KEBIJAKAN (dasar PPN Januari, penagihan ulang Januari, pajak kini Februari, kas Maret sebelum revolver sekitar -99 juta) dibaca sebelum hitungan diulang, dan hasilnya cocok. Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_ops63/kunci/lama9/`.
