# CATATAN PAKET PRD-17 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Bukan back test.

## Cerita bisnis rekaan
Pabrik kemasan plastik tanpa nama. Tiga produk (satuan pcs): ember dan tutup (cetak injeksi), botol dan jeriken (cetak tiup), kantong film cetak (ekstrusi, cetak dan laminasi, potong). Enam stasiun: pencampuran, molding, ekstrusi film, cetak dan laminasi, potong dan kantong, uji dan kemas. Bahan: resin, masterbatch, tinta cetak, film laminasi, perekat. Tiga kanal: distributor dan grosir, pabrik pengguna kemasan, ritel modern.
- Harga jual = premi konversi + porsi diteruskan × harga landed resin × resin per pcs. Harga PO resin naik di Februari, turun sedikit di Maret.
- Pendapatan 2,65 / 2,23 / 3,27 miliar; laba kotor 15–16%; laba bersih 72 / 30 / 138 juta.
- Molding stasiun penentu. Januari utilisasi 81% < normal 85%: beban kapasitas menganggur ±10,1 juta. Februari dan Maret di atas 100%: satu shift cadangan molding terbuka.
- Kas 1,58 / 1,68 miliar, Maret turun ke kas minimum 400 juta (dividen, capex mesin ekstrusi, piutang naik) dan rekening koran terpakai ±111 juta.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka adalah penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.

Pembangkit: `skenario_prd17/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 47 baris ASUMSI L3**, termasuk yang tidak mengisi engine: setup, waktu henti lain, cavity, siklus, ketebalan film, densitas, luas film, premi konversi, porsi diteruskan, umur shot, porsi cetakan. Atribut AKTUAL `KELAS_CETAKAN` juga diisi (aset "cetakan dan silinder cetak"), karena dipakai rumus model nilai cetakan.
- **Tidak dihidupkan:** semua baris AKTUAL lain (surat jalan, diterima, pemakaian, berat aktual, nilai dan penyusutan cetakan register, mutasi GL barang jadi, fisik input/baik/reject, penjualan GL, kelompok GL, kWh meter/tagihan). Semua bulan berstatus BP.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, KLAIM_PCT, BASIS_PAKAI, STASIUN_PROSES, LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, pool dasar dan tarif.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal ≤ 1e-17). Tidak ada galat.
- **Galat memo: tidak ada.** Hanya peringatan BERIKUT di bulan terakhir.
- `L2.E2.CEK_KAP_UNIT[s=molding]` negatif (±1,1–1,3 juta unit). Penyebabnya bukan data: lihat celah 2. Cek ini tidak ditampilkan di workbook.
- Cek lapis khusus lain tidak nol di bulan BP: CEK_PAKAI, CEK_GRAM_BOM, CEK_NILAI_CETAKAN, CEK_PENY_CETAKAN, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD. Semuanya membandingkan dengan baris AKTUAL yang kosong (mesin menandainya "TIDAK dinilai, merujuk AKTUAL"). CEK_BERAT_FILM = 0 dan ditampilkan.

## Celah registry yang ditemui (registry tidak diubah)
1. `L3.PRD17.JAM_MESIN_MOLDING = WAKTU_SIKLUS[p] / CAVITY_AKTIF[p]` tanpa penjaga. Produk yang tidak lewat molding (kantong) membuat bagi nol, lalu galat merambat ke laba rugi dan neraca. **Dicatat, bukan disembunyikan:** kantong diisi cavity 1 dan siklus kosong supaya jam mesin molding-nya nol. Usul: `JIKA(CAVITY_AKTIF[p], …, NOL)`.
2. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute. Produk yang tidak lewat stasiun tetap punya unit masuk di stasiun itu. Akibatnya:
   - `CEK_KAP_UNIT` molding negatif;
   - upah borongan dan bahan berbasis PROSES ikut dihitung untuk produk yang tidak lewat stasiunnya. Karena itu skenario menaruh borongan di "uji dan kemas" (dilewati semua produk) dan resep tinta, perekat, dan film laminasi hanya untuk kantong.
   Jam mesin, jam orang, energi, dan reject aman karena isiannya nol untuk stasiun yang tidak dilewati.
3. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status, sehingga di bulan BP nilainya tidak nol. Mesin memang tidak menilainya, tetapi workbook tidak bisa menampilkannya di jumlah cek.
4. `REWORK_PCT` (dari REGRIND_PCT) mengurangi semua bahan berbasis MASUK, termasuk masterbatch, bukan hanya resin baru.
5. `BERAT_FILM_PCS` hanya cocok dengan gram bila satuannya mikron × gram/cm³ × m². Faktor ini tidak tertulis di registry selain "faktor satuan ada pada isian".
6. `HARGA_JUAL_RESIN` berdimensi p dan mengisi `L2.E2.HARGA[p,c]`: harga daftar sama untuk semua kanal. Beda kanal hanya lewat potongan. Ini sesuai catatan registry, bukan galat.
7. `KAP_JAM_L3` dan `ORANG_LINI` hanya menggerakkan cek memo (KAP_BULAN, HC_STASIUN, CEK_HC), tidak laporan.

## Workbook
- `model/susunan_prd17.py` memakai `susunan_e2.py` apa adanya. Tidak ada berkas bersama yang diubah.
- `model/uji_prd17.sh` menghasilkan `p17x.xlsx`/`p17x.json`; mesin ke `/tmp/p17`.
- `model/uji_ubah_prd17.py`: 6 kasus, 5 menyentuh input lapis khusus.
- Baris teks (kelompok bahan, golongan stasiun, basis upah, basis pakai, kelompok aset) dilebur ke rumus dan tidak bisa diubah dari Asumsi.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` §4 no. 5 dan `kerja/RUTE-PRODUK.md` §5 no. 11 (BP-SKEMA §13, §14). Registry, paket, dan mesin tidak diubah. Bagian lama di atas (celah 1–2, "Galat memo: tidak ada", `CEK_KAP_UNIT` molding negatif) menggambarkan keadaan sebelum pencabutan.

**Dicabut (2 butir):**
1. Cavity satu kantong: `CAVITY_AKTIF[kantong]` tidak diisi lagi (siklus tetap kosong). `JAM_MESIN_MOLDING` kini dijaga (nol).
2. Rute: `L2.E2.TIDAK_LEWAT = YA` untuk 7 pasangan (ember dan botol × ekstrusi film, cetak dan laminasi, potong dan kantong; kantong × molding). Borongan dikembalikan ke potong dan kantong (`BASIS_UPAH_L3` JAM → BORONG, `TARIF_BORONG_L3` 20 Rp per pcs keluar, REKAAN, setara jam orang standar 0,0009 × tarif harian 22.000). Borongan uji dan kemas tetap (dilewati semua produk, bukan isian paksa). **Penempatan borongan di potong dan kantong adalah tafsiran pencabut** (pola sama dengan pengantongan PRD-14); catatan lama tidak menyebut stasiun asalnya. Perlu dikonfirmasi pemilik.

**Dibiarkan:** tidak ada butir PRD-17 berstatus BELUM. Resep tinta, perekat, dan film laminasi hanya untuk kantong dibiarkan: itu resep nyata, bukan pengganjal.

**Dikembalikan:** tidak ada.

**Pengaruh** (mesin atas masukan lama di `/tmp/p17cabut/lama` lawan `keluaran/`):

| Bulan | Laba bersih lama | baru | Jumlah aset lama | baru |
|---|---|---|---|---|
| Jan | 72.004.141 | 72.283.568 | 9.224.537.347 | 9.224.813.896 |
| Feb | 30.092.368 | 30.406.916 | 10.258.804.998 | 10.259.474.253 |
| Mar | 138.405.117 | 138.841.630 | 9.662.385.519 | 9.662.133.391 |

- Cavity dan rute saja (uji varian di /tmp, potong tetap JAM): laba bersih dan jumlah aset **sama persis**. Yang berubah hanya `INPUT_STASIUN`/`OUTPUT_STASIUN` di 7 pasangan (jadi nol) dan `CEK_KAP_UNIT` molding (−1,08 s.d. −1,17 juta unit → 0).
- Seluruh selisih angka berasal dari borongan potong: upah variabel turun 0,51 / 0,52 / 0,55 juta per bulan (tarif 20 per pcs keluar lawan 0,0009 jam × 22.000 per pcs masuk). Sebagian tertahan di persediaan kantong, jadi laba naik 0,28 / 0,31 / 0,44 juta; aset Maret turun 0,25 juta karena nilai persediaan kantong per pcs lebih rendah.
- Cek neraca 0 tiap bulan; tidak ada galat di baris laporan.

**Celah yang tersisa (registry, tidak diubah):**
- `L3.PRD17.PENY_CETAKAN_UNIT = NILAI_CETAKAN_MODEL / (UMUR_SHOT × CAVITY_AKTIF)` tanpa penjaga: kantong kini GALAT (memo) di mesin, dan `CEK_PENY_CETAKAN` (CEK "Hanya bulan AKTUAL") ikut GALAT. Tidak sampai laporan. Workbook tidak menampilkan baris kantong itu (`bangun_excel.py` mencatat "bagi nol statis"); baris ember dan botol tetap. Usul: jaga dengan `JIKA(CAVITY_AKTIF[p], …, NOL)` atau putuskan apakah "cavity" silinder cetak kantong (pcs per putaran) memang data nyata yang harus diisi.

**Workbook:** `susunan_prd17.py` hanya catatan (penanda rute sudah tampil di Asumsi lewat `susunan_e2.py`); `uji_ubah_prd17.py` kasus upah ditambah borongan potong 24. `bash model/uji_prd17.sh`: 0 galat rumus dari 2.821, cocok 2.805 dari 2.805, cek neraca dan jumlah cek 0. `uji_ubah_prd17.py`: 6 kasus cocok penuh dari 6.
