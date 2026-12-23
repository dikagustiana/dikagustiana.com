# CATATAN PENYUSUN KUNCI PRD-18

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd18/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`; `tulis.py` dan `kunci_md.py` memanggil `hitung.py`).

Bahan yang dibaca: `KONTRAK.md`; `PRD-18/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (lima CSV); pola PRD-03 (`skenario_prd03/hitung.py`, `tulis.py`, `kunci_md.py`, `PRD-03/kunci.csv`) dan `skenario_ops31/tulis.py`. Masukan tidak diubah (TAMBAHAN-KUNCI-G butir 1); butir "hasilkan masukan" dan "syarat skenario" kartu tidak berlaku.

## 1. Kalimat KEBIJAKAN yang ambigu dan tafsiran yang dipakai

| No | Kebijakan | Ambiguitas | Tafsiran dipakai | Pos terpengaruh |
|---|---|---|---|---|
| A-01 | K-52†, K-33, K-38 | `L2.E2.UPAH_VARIABEL` (label "Upah harian dan borongan"): K-52 mendefinisikan jumlah upah harian dan borongan **termasuk** biaya shift tambahan, sedangkan K-33/K-38 memakai "upah variabel" untuk bagian tanpa shift. | Pos rinci `L2.E2.UPAH_VARIABEL` = harian + borongan + biaya shift (Feb dan Mar +40.280.000). `L2.E2.UPAH_VAR_PRODUK` tanpa shift; `L2.E2.SHIFT_PRODUK` terpisah. Laporan tidak terpengaruh (shift tetap masuk SDM LANGSUNG dan upah langsung). | rinci `L2.E2.UPAH_VARIABEL` Feb, Mar |
| A-02 | K-29, K-29a | `L2.E2.POOL_NILAI` untuk pool 4–6: dengan atau tanpa bagian mengikuti kegiatan. | Tanpa (K-29a: "tidak masuk nilai pool di K-29"); bagian kegiatan di pos `*_GERAK` dan `OVH_GERAK`. | rinci `POOL_NILAI` g=listrik/air/pemeliharaan mesin |
| A-03 | K-22a | Pembulatan shift dibuka. | Dibulatkan ke atas persis seperti teks: Maret kekurangan dispersi hanya ±4,64 jam (≈0,03 shift) tetapi tetap membuka 1 shift (biaya 40,28 jt). Pembulatan biasa akan memberi 0. | Maret: upah langsung, HPP, persediaan, laba, pajak, kas |
| A-04 | K-22a, K-20 | Jam per shift tambahan memakai persen henti yang dihitung dari jam kerja kotor shift dasar (K-20a). | Ya; henti tidak dihitung ulang dengan shift tambahan. | `SHIFT_AKTIF` (hanya lewat batas, tidak mengubah angka di masukan ini) |
| A-05 | K-22 | `L2.E2.UTIL_PENENTU` boleh > 100%. | Ya, utilisasi = jam mesin ÷ jam shift dasar tanpa batas atas (Feb 125,05%, Mar 101,54%); faktor serap dibatasi 1 (K-31). | rinci `UTIL_PENENTU` |
| A-06 | K-15, K-21 | Reject untuk afal: semua stasiun yang dilewati. | Unit input produksi − produksi bagus (reject dispersi + let-down + blending + uji). | pendapatan afal, PPN keluaran, kas |
| A-07 | K-25 | Rework memengaruhi bahan aktif: kimia formulasi tanpa rework, jadi tidak teruji; liter masuk = unit input. | MASUK = unit input × resep × (1 − rework) × (1 + selisih). | biaya bahan |
| A-08 | K-26 | `L3.PRD18.HARGA_LANDED` sebelum atau sesudah skenario bahan/USD. | Sebelum (skenario dan USD kosong, jadi sama). | rinci `HARGA_LANDED` |
| A-09 | K-25/K-27 | `L2.E2.PAKAI_M`: pemakaian standar atau rencana. | Rencana (termasuk selisih pemakaian), karena itu yang dinilai dan dibeli. | rinci `PAKAI_M` |
| A-10 | K-65† | Saldo pembuka prepaid Rp15 jt ÷ masa manfaat 12 (sisa masa kosong) = 1,25 jt/bulan mulai Januari; pembayaran Januari Rp36 jt ÷ 12 = 3 jt/bulan mulai Januari. | Seperti teks. | beban umum, prepaid |
| A-11 | K-64 | Sewa mulai Januari: bunga Januari 0; penyusutan hak guna Januari penuh dan masuk pool 3 (PABRIK). | Seperti teks. | pool penyusutan pabrik, keuangan |
| A-12 | K-71 | Februari kas sebelum revolver di atas minimum → seluruh saldo revolver Januari dilunasi; kas akhir Februari di atas minimum. | Seperti teks. | pendanaan, kas, bunga Maret RK = 0 |
| A-13 | K-63 | Pelepasan kendaraan Februari: harga 480 jt dan akumulasi per akhir Januari (196 jt) dihapus; tanpa penyusutan Februari. Laba 16 jt di lain-lain; tidak kena PPN. | Seperti teks. | lain-lain, penyusutan JUAL, investasi |
| A-14 | KONTRAK §9, kartu | Baris `AKUN:` PPN dan PPh dipisah bruto: `UTANG_PPN` = −(awal + Σ keluaran − Σ setoran), `PPN_MASUK` = Σ masukan; `UTANG_PPH` = −(awal + Σ beban kini), `PPH25` = Σ angsuran. Jumlah keduanya = −saldo bertanda pos L1.13. | Seperti PRD-03. | `AKUN:UTANG_PPN`, `PPN_MASUK`, `UTANG_PPH`, `PPH25` |
| A-15 | KONTRAK §9 | Akun laba rugi menurut sifat yang sebagian terserap persediaan (GAJI_POKOK, UPAH_HARIAN, THR, BONUS, BPJS_*, PENY, PENY_ROU, ENERGI, OVH_*) — KEBIJAKAN tidak menjelaskan apakah TB mencatat bruto per sifat dengan lawan kapitalisasi. | **Dilewati** (tidak diberi baris AKUN). Yang diberi: akun neraca, pendapatan per jenis (PENJUALAN, POTONGAN, KLAIM, RETUR, PDPT_SAMPINGAN), HPP, IDLE, AFKIR, beban penjualan per jenis, GA_* yang diisi, IMBALAN, AMORT_PREPAID, BUNGA_*, PDPT_BUNGA, LABA_JUAL_ASET, LAIN_LAIN, PAJAK_KINI. `SALDO_LABA` juga dilewati (tutup buku tidak jelas). | baris AKUN |
| A-16 | K-23 | Target stok barang jadi dibagi hari kalender **bulan itu** (bukan bulan berikut); Maret memakai jual Maret. | Seperti teks. | produksi, semua biaya |
| A-17 | K-96† | Saldo PPN dan utang PPh selalu bertanda di liabilitas MK. | Pada masukan ini keduanya positif setiap bulan, jadi cabang lebih bayar tidak teruji. | MK_LIAB |
| A-18 | K-33 | Biaya shift per produk dibagi menurut jam mesin produk **di stasiun itu** (dispersi), bukan jam mesin total produk. | Seperti teks; kimia formulasi tidak menanggung shift. | `SHIFT_PRODUK`, `UPAH_PRODUK` |

## 2. Pos yang dilewati

- Tidak ada pos `POS-LAPORAN.csv` atau `POS-RINCI.csv` yang dilewati: 41 pos × 3 bulan dan 38 id rinci (666 baris) lengkap.
- Baris `AKUN:` untuk akun biaya menurut sifat dan `SALDO_LABA` sengaja tidak diberikan (A-15). Akun bernilai nol tanpa saldo pembuka (PROVISI, ASET_PAJAK_TANGGUHAN, AKUM_OCI, UM_JUAL, UM_BELI, VARIANS) juga tidak diberikan.

## 3. Syarat P

Bagian P PRD-18 tidak memuat syarat skenario (TAMBAHAN-KUNCI-G). Pembagi wajib tidak nol pada masukan ini terpenuhi: utilisasi normal 85%; jumlah jam orang > 0 tiap bulan; produksi bagus tiap produk > 0 tiap bulan; jumlah biaya produksi > 0.

## 4. Cabang tidak teruji oleh masukan ini

Pool tanpa basis (beban menganggur tambahan), faktor serap < 1 hanya Januari (Feb–Mar = 1), PPN/PPh lebih bayar, batas plafon revolver, bonus dibayar, provisi, OCI/pengukuran kembali, pajak tangguhan, setoran modal, skenario L1.17, valas, susut terima 100%, liter per batch nol, tarif borongan per produk, uang muka, alokasi biaya bersama, rugi fiskal, PPh 29, rework bahan aktif.

## 5. Pemeriksaan sendiri

89 identitas eksak (pecahan) bernilai nol: tb_awal = 0; neraca pembuka dan tiap bulan seimbang; kas awal + arus bersih = kas akhir; kas tidak langsung = kas langsung (rekonstruksi penerimaan dan pengeluaran); mutasi bahan, WIP, barang jadi (Rp dan liter) menutup; pool + bagian kegiatan = alokasi + menganggur; upah langsung habis teralokasi; liter keluar stasiun terakhir = produksi bagus. Semua id isian di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci di POS-LAPORAN atau AKUN-TB, id rinci = POS-RINCI, dimensi indeks sesuai; saldo_awal per akun = tb_awal; register aset (HARGA_AWAL, AKUM_AWAL) = saldo pembuka.

## 6. Kepatuhan larangan baca

Tidak ada berkas terlarang yang dibuka atau dibaca isinya. Catatan jujur: (1) `ls /home/claude/backtest/PRD-03/` sempat menampilkan **nama** isi folder itu (termasuk nama folder `paket`, `paket-lama`, `keluaran*`, berkas `banding.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`), tanpa membuka isinya; (2) `ls /home/claude/skenario_prd18/` menampilkan nama `tulis_masukan.py` (sudah ada sebelum saya mulai, terlarang); berkas itu tidak dibuka.

## 7. Belum selesai

Tidak ada. Pembandingan dengan mesin belum dilakukan (bukan tugas penyusun kunci).

## Revisi 11
- Kebijakan yang dibaca ulang: K-34 dan bagian O. Hitungan laporan tidak berubah; `hitung.py` tidak disentuh. `tulis.py` menambah akun dan kontrol, `kunci_md.py` menambah satu bagian di akhir `KUNCI.md`. Salinan skrip dan kunci lama: `/home/claude/skenario_prd18/kunci/lama10/`.
- Akun yang ditambah: `BIAYA_DISERAP` = −(K-33 + K-28 + K-32), kumulatif sejak Januari, saldo kredit.

| | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Diserap bulan itu (Rp) | 572.012.307 | 682.905.142 | 682.675.350 |
| `AKUN:BIAYA_DISERAP` (Rp) | -572.012.307 | -1.254.917.449 | -1.937.592.799 |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -274.281.460 | -827.301.374 | -1.523.178.931 |
| −laba bersih kumulatif + IDLE | -274.281.460 | -827.301.374 | -1.523.178.931 |

- Kontrol TB lulus tepat (pecahan) di ketiga bulan: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`; besar `BIAYA_DISERAP` = SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK + penyusutan PABRIK + tujuh akun OVH_ + ENERGI − IDLE; dan hubungan ke beban pokok lewat kenaikan persediaan.
- Bukti pos lain tidak berubah: semua 273 baris `kunci.csv` lama tetap ada dengan nilai dan urutan sama, hanya bertambah 3 baris `AKUN:BIAYA_DISERAP`; `kunci_rinci.csv` sama byte demi byte. Jumlah baris rinci UPAH_PRODUK + ENERGI + OVH_PRODUK yang tertulis cocok dengan akun ini (beda di bawah Rp1).
- Tidak ditulis: `KAPITALISASI_BIAYA` (nol). Akun biaya menurut sifat dan `SALDO_LABA` tetap tidak ditulis seperti kunci lama (A-15), walau bagian O kini menjelaskan isinya; nilainya dihitung di `tulis.py` hanya untuk kontrol. Jadi jumlah baris `AKUN:` laba rugi di `kunci.csv` sendiri tidak sama dengan minus laba.
- Tafsiran baru yang berisiko: tidak ada; isi dan tanda akun ditulis tegas di kebijakan.
- Masukan tidak berubah. Tidak ada berkas terlarang yang dibuka; `ls` folder hanya memperlihatkan nama berkasnya.
