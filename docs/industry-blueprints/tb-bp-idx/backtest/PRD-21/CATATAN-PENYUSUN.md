# CATATAN PENYUSUN KUNCI PRD-21

Ditulis paling akhir, sesudah `kunci.csv` (408 baris), `kunci_rinci.csv` (765 baris) dan `KUNCI.md` jadi. Skrip ada di `/home/claude/skenario_prd21/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`). Masukan `masukan/*.csv` dipakai apa adanya; tidak ada yang diubah (sesuai TAMBAHAN-KUNCI-G untuk penyusun kunci; butir "hasilkan masukan" dan "syarat skenario" di kartu tidak berlaku). Desimal panjang (mis. jam mesin 0,083333333333 dan 0,017741935484) dibaca sebagai pecahan eksak dari teksnya, tidak dibulatkan ke 1/12.

## Pemeriksaan sendiri
- tb_awal berjumlah 0; neraca pembuka dari saldo_awal seimbang (saldo laba pembuka 2.747.930.000 cocok).
- Tiap bulan: aset = liabilitas + ekuitas (selisih 0 eksak); kas akhir = kas awal + arus kas bersih; kas metode langsung = kas metode tidak langsung (selisih 0).
- Upah langsung habis terbagi ke produk (selisih 0); pool habis = alokasi + bagian kegiatan + beban menganggur (selisih 0).
- Semua id isian ada di DAFTAR-INPUT; semua id saldo_awal ada di POS-SALDO; semua pos POS-LAPORAN ada di kunci.csv; baris `AKUN:` semuanya ada di AKUN-TB; id kunci_rinci = POS-RINCI.

## Tafsiran yang dipakai (kalimat kurang jelas)
1. **K-64 nilai kini sewa**: pembayaran hanya diisi Feb dan Mar (horizon), masa 24 bulan. Dipakai PV anuitas di muka 24 × 18 jt pada 1%/bulan = 386.204.780,34 (kalimat "pembayaran sama setiap bulan sejak bulan mulai"). Pengaruh: hak guna, liabilitas sewa, penyusutan pool 3, bunga sewa Maret, arus pendanaan.
2. **K-65 dibayar di muka**: cicilan saldo pembuka = 15 jt ÷ masa manfaat 12 (sisa masa kosong) = 1,25 jt/bulan, ditambah 36 jt ÷ 12 untuk pembayaran Januari. Pengaruh: beban umum, aset modal kerja.
3. **K-21a/K-15**: reject total = input produksi − produksi, dari volume produksi ÷ hasil kali (1 − reject) stasiun yang dilewati; rework tidak mengubah unit. Afal hanya produk yang porsi dan harganya diisi.
4. **K-25 basis PROSES**: jumlah unit keluar semua stasiun titik pakai (washing dan finishing + celup kain) × resep, tanpa rework, × (1 + selisih pakai). Basis MASUK: input produksi × (1 − porsi rework) × resep × (1 + selisih).
5. **K-29/K-30/K-31**: pool 1 dan 2 (SDM) dan pool 3 seluruhnya tetap dan ikut faktor serap; di Januari faktor serap 0,9708 sehingga ada beban kapasitas menganggur 13.785.328; Feb dan Mar faktor serap 1. Bagian kegiatan pool 4–6 = tarif × jam mesin semua produk × indeks inflasi, dibebankan per porsi jam mesin produk.
6. **K-22a**: jam satu shift memakai persen henti stasiun termasuk bagian setup shift dasar. Maret: kekurangan jam jahit 189,01 ÷ 923,25 → dibulatkan ke atas = 1 shift; biaya 180 jt × 1,065 = 191,7 jt.
7. **K-33 bagian 3**: sisa = biaya SDM LANGSUNG (termasuk biaya shift, K-58) − upah variabel − biaya shift; dibagi menurut jam orang semua stasiun.
8. **Akun TB** (baris `AKUN:`): mengikuti pola kunci PRD-03 untuk akun neraca: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(saldo awal + beban pajak kini kumulatif) dan PPH25 = PPh 25 kumulatif. Akun laba rugi kumulatif sesuai tabel O.2 (UPAH_HARIAN termasuk biaya shift; HPP tanpa kapasitas menganggur; OVH_LISTRIK/AIR/PEML_MESIN = dasar + kegiatan). SALDO_LABA, AKUM_OCI, PROVISI, dan akun neraca blok netral **tidak** ditulis sebagai baris `AKUN:` karena cara TB menyajikan saldo laba (dengan laba rugi masih di akun laba rugi) tidak dijelaskan.
9. **K-103 pengukuran kembali imbalan kerja**: nol di masukan ini; di skrip diperlakukan sebagai pos nonkas yang dinetralkan (liabilitas naik, OCI, kas tidak berubah).
10. **K-07 tarif jam harian dan borongan** diindeks upah (indeks 1,065 sejak Januari); harga energi proses dan pool diindeks inflasi termasuk bulan itu.
11. **Pool 9** memakai volume produksi pcs + meter dijumlah apa adanya (sesuai K-29).

## Pos yang dilewati
Tidak ada. Semua pos POS-LAPORAN (41) dan POS-RINCI (40 id) terhitung untuk ketiga bulan.

## Syarat P
Tidak berlaku untuk gelombang ini (bagian P tanpa syarat skenario). Pembagi bernilai nol yang tercantum di P(b) diperlakukan sesuai teks; pembagi "tanpa penjaga" (utilisasi normal, jam orang total, hasil kali 1 − reject) tidak nol di masukan ini.

## Yang tidak teruji oleh masukan ini
Skenario (SKEN_*), valas, PPh 29, rugi fiskal, pajak tangguhan, provisi, pengukuran kembali, uang muka, biaya bersama antarentitas, tarif borongan khusus produk, penghapusan barang jadi, dan semua blok K-17 bernilai nol; cabang kode untuk itu ada di skrip tetapi tidak diuji angka.

## Kejujuran soal berkas
Tidak ada berkas terlarang yang dibuka atau dibaca isinya. Satu `ls` pada `/home/claude/skenario_prd21/` memperlihatkan nama `tulis_masukan.py` (hanya nama, isinya tidak dibuka). Bagian TAMBAHAN-KUNCI-G hanya dibaca baris 1–21.

## Revisi 11
- Kebijakan yang dibaca ulang: K-34 dan O.2. Hitungan laporan tidak berubah; `hitung.py` tidak disentuh. `tulis.py` menambah akun dan kontrol, `kunci_md.py` menambah satu bagian di akhir `KUNCI.md`. Salinan skrip dan kunci lama: `/home/claude/skenario_prd21/kunci/lama10/`.
- Akun yang ditambah: `BIAYA_DISERAP` = −(K-33 + K-28 + K-32), kumulatif sejak Januari, saldo kredit.

| | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Diserap bulan itu (Rp) | 2.114.325.478 | 2.187.445.866 | 2.418.873.008 |
| `AKUN:BIAYA_DISERAP` (Rp) | -2.114.325.478 | -4.301.771.344 | -6.720.644.352 |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -281.769.977 | -452.733.378 | -981.036.033 |
| −laba bersih kumulatif + IDLE | -281.769.977 | -452.733.378 | -981.036.033 |

- Kontrol TB lulus tepat (pecahan) di ketiga bulan: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`; besar `BIAYA_DISERAP` = SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK + penyusutan PABRIK + tujuh akun OVH_ + ENERGI − IDLE; dan hubungan ke beban pokok lewat kenaikan persediaan.
- Bukti pos lain tidak berubah: semua 408 baris `kunci.csv` lama tetap ada dengan nilai dan urutan sama, hanya bertambah 3 baris `AKUN:BIAYA_DISERAP`; `kunci_rinci.csv` sama byte demi byte. Jumlah baris rinci UPAH_PRODUK + ENERGI + OVH_PRODUK yang tertulis cocok dengan akun ini (beda di bawah Rp1).
- Tidak ditulis: `KAPITALISASI_BIAYA` (nol). `SALDO_LABA`, `AKUM_OCI`, `PROVISI` tetap tidak ditulis seperti kunci lama; dipakai hanya di kontrol.
- Butir 8 di atas menyebut penyajian saldo laba tidak dijelaskan; O.2 kini menyatakan `SALDO_LABA` sudah memuat laba berjalan. Barisnya tetap tidak ditambah karena bukan perubahan revisi ini.
- Tafsiran baru yang berisiko: tidak ada; isi dan tanda akun ditulis tegas di kebijakan.
- Masukan tidak berubah. Tidak ada berkas terlarang yang dibuka; `ls` folder hanya memperlihatkan nama berkasnya.
