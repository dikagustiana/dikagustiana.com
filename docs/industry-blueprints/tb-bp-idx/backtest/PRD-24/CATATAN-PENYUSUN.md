# CATATAN PENYUSUN KUNCI PRD-24

Kunci dihitung dari `KEBIJAKAN.md` PRD-24 dan `masukan/*.csv` apa adanya (masukan tidak diubah; menurut TAMBAHAN-KUNCI-G butir "hasilkan masukan" dan "syarat skenario" di kartu tidak berlaku). Skrip: `/home/claude/skenario_prd24/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Fraction, pembulatan hanya saat menulis). Lapis umum disalin polanya dari `skenario_prd03/hitung.py` lalu dibaca ulang butir per butir; butir † diterapkan: saldo PPN dan utang PPh bertanda seluruhnya di liabilitas modal kerja (PRD-03 memecahnya ke aset bila negatif), biaya shift tambahan masuk upah harian ke lapis umum, utang gaji, dan biaya SDM LANGSUNG, tanpa biaya tarik retur.

## Tafsiran atas kalimat yang ambigu atau kurang

1. **Persen henti dengan setup (K-20).** Jumlah setup diperlakukan sebagai jumlah per bulan untuk seluruh stasiun (bukan per lini atau per shift): henti = henti lain + jam setup × kali ÷ jam kerja kotor. Inspeksi dan kemas tanpa setup. Terpengaruh: JAM_TERSEDIA, UTIL_PENENTU, FAKTOR_SERAP, IDLE, shift tambahan, dan seluruh biaya produk.
2. **Shift tambahan (K-22a).** Kekurangan jam dihitung dari jam mesin dibutuhkan lini celup (unit masuk × jam mesin per unit masuk) lawan jam tersedia shift dasar, tanpa pembulatan; Februari kekurangan 38,76 jam → 1 shift, biaya 75 juta × 1,065. Biaya shift masuk utang gaji tetapi tidak masuk dasar BPJS. Terpengaruh: BIAYA_SHIFT, SHIFT_PRODUK, UPAH_PRODUK, AKUN:UPAH_HARIAN, utang gaji.
3. **Pool 1 dan 2 (K-29, K-58).** Nilai pool = seluruh biaya SDM kelompok (gaji + lembur + THR + bonus + BPJS) × porsi bersama 1. Pool 3 = penyusutan aset PABRIK + penyusutan aset hak guna gudang (tujuan PABRIK).
4. **Bagian mengikuti kegiatan (K-29a).** Tarif × jumlah jam mesin **semua produk** (bukan per stasiun) × indeks inflasi; tidak kena faktor serap; masuk overhead tunai, akrual, utang lain-lain, dan PPN masukan; akun OVH_LISTRIK/AIR/PEML_MESIN = bagian dasar + bagian mengikuti kegiatan. POS rinci POOL_NILAI pool 4–6 hanya bagian dasar.
5. **Afal (K-15).** Reject total = input produksi − produksi bagus (semua stasiun termasuk inspeksi), unit dihapus tidak termasuk; afal tunai, kena PPN 11% penuh, tidak menimbulkan piutang.
6. **Penghapusan barang jadi (K-23, K-35).** Unit dihapus = stok awal × persen; biaya per box afkir sama dengan biaya rata-rata bulan itu (dari stok awal + produksi).
7. **Biaya dibayar di muka (K-65).** Saldo pembuka 15 juta diamortisasi ÷ masa manfaat yang diisi (12) = 1,25 juta per bulan karena sisa masa kosong; pembayaran Januari 36 juta ÷ 12 = 3 juta per bulan mulai Januari.
8. **Pelepasan kendaraan (K-63).** Maret: tanpa penyusutan; harga 400 juta dan akumulasi 166,67 juta (per akhir Februari) dihapus; laba = 250 − 233,33 = 16,67 juta di lain-lain.
9. **Sewa (K-64).** Nilai kini anuitas di muka 24 × 15 juta pada 1% per bulan; Februari bunga nol dan pembayaran pertama langsung mengurangi liabilitas; Maret bunga = saldo akhir Februari × 1%.
10. **Satuan pos rinci.** UTIL_PENENTU dan FAKTOR_SERAP ditulis sebagai pecahan (0,724017 = 72,4%), mengikuti KONTRAK "persen sebagai pecahan". SHIFT_AKTIF bilangan bulat. `kunci_rinci.csv` memuat semua kombinasi anggota termasuk yang nol (mis. stasiun tidak dilewati, pasangan produk × kanal tanpa harga).
11. **Baris AKUN.** Akun neraca mengikuti pola PRD-03: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), PPN_MASUK = PPN masukan kumulatif; UTANG_PPH = −(saldo awal + beban kini kumulatif), PPH25 = PPh 25 + PPh 29 kumulatif; UTANG_BANK = kredit investasi + rekening koran. Akun laba rugi mengikuti tabel O.2, kumulatif sejak Januari, debit positif (PENJUALAN, PDPT_SAMPINGAN, PDPT_BUNGA, LAIN_LAIN, LABA_JUAL_ASET negatif). SALDO_LABA dan AKUM_OCI tidak ditulis sebagai baris AKUN karena konvensi TB-nya (laba ditutup atau tidak) tidak dinyatakan; nilai saldo laba ada di pos L1.13.SALDO_LABA.
12. **Pajak tangguhan (K-85).** Input saldo kosong dibaca sebagai nol setiap bulan (saldo awal nol), jadi beban tangguhan nol.

## Pembagi yang wajib tidak nol (bagian P(b))

Semua terpenuhi pada masukan ini: utilisasi normal 0,85; jumlah jam orang semua produk positif tiap bulan; hasil kali (1 − reject) positif. Pembagi nol yang ada hanya box per palet × palet per siklus untuk tiga produk non-steril (resep jasa sterilisasi EO nol, sesuai P(b)). Harga rata-rata jasa sterilisasi EO tidak pernah menghadapi pembagi nol karena pembeliannya selalu positif.

## Syarat P yang tidak terpenuhi

Tidak ada: bagian P paket ini tidak memuat syarat skenario (TAMBAHAN butir 3c), dan masukan sudah ditetapkan.

## Pos yang dilewati / belum selesai

- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Semua 41 pos laporan × 3 bulan dan 40 pos rinci × anggota × 3 bulan terisi.
- Tidak ditulis: baris AKUN untuk akun neraca yang tidak dipakai (UM_BELI, UM_JUAL, PROVISI, ASET_PAJAK_TANGGUHAN, blok K18/K20/K3 neraca), SALDO_LABA, AKUM_OCI.
- Tidak teruji oleh masukan ini (nilainya nol atau cabangnya tidak terpakai): skenario SKEN_*, valas, basis pakai PROSES, rework, tarif borongan khusus produk, uang muka, provisi, pengukuran kembali imbalan kerja, PPh 29, rugi fiskal, cabang pembagi nol pool, pembulatan ke atas shift > 1.

## Revisi 11
Skrip: `tb11.py` (baru), `tulis.py` dan `kunci_md.py` (ditambah). `hitung.py` tidak diubah; salinan kunci dan skrip lama ada di `/home/claude/skenario_prd24/kunci/lama10/`. Tidak ada K-nn yang berubah di hitungan.

- **Akun ditambah: `AKUN:BIAYA_DISERAP`** = minus kumulatif (upah langsung per produk K-33 + energi proses K-28 + overhead per produk K-32/K-29a), menurut produksi, tanpa bahan dan tanpa kapasitas menganggur. Saldo: Januari -1.547.969.337; Februari -3.463.888.034; Maret -5.237.901.990.
- **KAPITALISASI_BIAYA** nol (K-17) dan tidak ditulis sebagai baris nol, sesuai arahan revisi 11 untuk paket `tb`.
- **Kontrol TB** (pecahan penuh, tiap bulan, semuanya tepat nol): jumlah akun neraca (dengan saldo laba akhir); jumlah akun laba rugi = minus laba bersih kumulatif + IDLE (-320.885.682; -775.500.136; -1.279.750.309); BIAYA_DISERAP lawan akun menurut sifat dikurangi IDLE; beban pokok lawan bahan, biaya diserap, dan kenaikan barang dalam proses dan barang jadi.
- **Bukti tidak ada yang ikut berubah**: dibandingkan baris demi baris dengan kunci lama, 408 baris lama `kunci.csv` (123 baris pos laporan) sama semua dan hanya 3 baris BIAYA_DISERAP yang bertambah; `kunci_rinci.csv` (777 baris) sama persis.
- **AKUN:SALDO_LABA** tetap tidak ditulis, seperti di kunci lama. Bagian O kini menyebut isinya (sudah memuat laba tahun berjalan), dan kontrol neraca memakai isi itu; daftar perubahan revisi 11 hanya meminta baris akun pengurang beban.
- Tafsiran baru yang berisiko: tidak ada. Berkas terlarang: tidak ada yang dibuka; daftar isi folder paket sempat menampilkan nama berkas dan folder terlarang, isinya tidak dibaca. `masukan/` tidak berubah.
