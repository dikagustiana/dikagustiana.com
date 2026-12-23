# SELISIH back test PRD-01 (engine E3), 18 Des 2026

Kunci disusun penyusun terpisah dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin. md5 `kunci.csv` 29c85b8a, `kunci_rinci.csv` e17af7f6; keduanya tidak diubah sesudah mesin dijalankan.

## Jalan pertama
- Pos laporan dan akun TB: 228 cocok dari 231.
- Pos rincian engine: 225 cocok dari 225.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | `AKUN:KLAIM`, tiga bulan | Tanda terbalik: kunci debit, mesin kredit | **Salah model (mesin)** | Diperbaiki |

Sebab: `mesin/hitung.py` menetapkan saldo normal akun berjenis pendapatan sebagai kredit, kecuali nama akunnya berawalan potongan atau retur. Klaim pelanggan juga pengurang pendapatan, jadi saldo normalnya debit. Laba rugi, neraca, dan arus kas tidak terpengaruh; yang salah hanya penyajian akun itu di `tb_akhir.csv`. Cacat yang sama ada di PRD-03 dan tidak tertangkap di sana karena kuncinya tidak memuat `AKUN:KLAIM`.

Perbaikan: awalan nama akun pengurang pendapatan ditambah klaim, pengurang pendapatan, dan promo dan rafaksi. Hanya klaim yang dibuktikan kunci; dua awalan lain berpola sama dan belum punya kunci.

## Sesudah perbaikan
- Pos laporan dan akun TB: 231 cocok dari 231.
- Pos rincian engine: 225 cocok dari 225.
- Uji mutasi (`backtest/uji_mutasi_kunci.py PRD-01`): 18 tertangkap dari 18. Satu mutasi (faktor serap memakai jam termasuk shift tambahan) hanya tertangkap oleh kunci rinci, karena di bulan shift terbuka faktor serap tetap penuh.

## Yang perlu diketahui tentang kekuatan bukti ini
1. `KEBIJAKAN.md` bagian B sampai E ditulis oleh pihak yang sudah membaca rumus registry. Jadi kunci ini membuktikan mesin dan registry menghitung sesuai kebijakan tertulis, bukan bahwa kebijakannya sendiri benar secara akuntansi.
2. Penyusun kunci tidak sengaja membaca BP-SKEMA §10 sampai §12 (uraian blok shift dan tarif pool, tanpa rumus). Dua tafsiran bisa terpengaruh: jam tersedia berarti shift dasar, dan pembulatan ke atas. Keduanya juga tertulis di KEBIJAKAN K-22 dan K-22a.
3. Lapis umum kunci ini menyalin pola hitung tangan PRD-03 yang sudah teruji, jadi bukan pengujian baru atas lapis umum.
4. Yang tidak teruji skenario ini ada di `CATATAN-PENYUSUN.md` bagian C: batas shift cadangan tidak pernah mengikat, tahap penentu tidak berganti, plafon rekening koran tidak tersentuh, tidak ada bulan AKTUAL, harga USD dan kurs kosong.
5. Enam galat mesin `L3.PRD01.LOSS_TAK_JELAS` (pembagian dengan nol) muncul karena pembanding aktual kosong di bulan BP. Baris itu memo dan tidak masuk laporan.
