# SELISIH back test OPS-40 (engine E5), 18 Des 2026

Kunci disusun penyusun terpisah dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin. md5 `kunci.csv` 6224d4ff, `kunci_rinci.csv` 3226749b; keduanya tidak diubah sesudah mesin dijalankan.

## Hasil
- Pos laporan dan akun TB: 291 cocok dari 294 (sebelum dan sesudah perbaikan tanda mesin dari OPS-31; paket ini tidak punya akun yang terkena).
- Pos rincian engine: 417 cocok dari 417.
- Uji mutasi (`backtest/uji_mutasi_kunci.py OPS-40`): 20 tertangkap dari 20.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | `AKUN:HPP`, tiga bulan | Kunci mengisi akun HPP dengan beban pokok tipe dan layanan; di model akun itu tidak menerima arus | **Beda penyajian (kebijakan diam)** | Dibiarkan; kunci tidak diubah |

Sebab: kebijakan tidak menyebut akun mana menampung apa. Penyusun kunci menganggap beban pokok ditampung akun `HPP` menurut fungsi (catatan penyusun butir 2, ditandai sebagai anggapan). Registry E5 menampung biaya gudang menurut sifat (gaji, energi, penyusutan, bahan), dan untuk paket ini tidak ada baris yang berakun `HPP`. Pos laporan beban pokok, laba kotor, dan seluruh neraca cocok, jadi jumlahnya benar; yang berbeda hanya akun penampung di neraca saldo.

**Belum selesai:** akun `HPP` ada di daftar akun usulan paket ini tetapi tidak punya driver yang mengisinya. Perlu diputuskan pemilik: dibuang dari daftar akun paket E5 jenis gudang, atau dibiarkan sebagai akun lapis keluarga yang kosong. Tidak kuubah.

## Yang perlu diketahui tentang kekuatan bukti ini
1. `KEBIJAKAN.md` bagian B sampai E ditulis oleh pihak yang sudah membaca rumus registry. Kunci membuktikan mesin menghitung sesuai kebijakan tertulis, bukan bahwa kebijakannya benar secara akuntansi.
2. Penyusun kunci tidak membuka berkas terlarang; hanya nama folder `paket` dan `tertutup` yang terlihat.
3. Kunci hanya memuat 57 akun: akun laba rugi menurut sifat yang sebagian masuk beban pokok (gaji, THR, BPJS, penyusutan, energi) sengaja tidak ditulis penyusun. Akun-akun itu belum terbukti lewat kunci.
4. Keraguan penulis kebijakan (pembayaran di muka, aset kontrak tidak mengurangi piutang) diikuti apa adanya oleh kunci; cocoknya kunci tidak menjawab keraguan itu. Lihat `tertutup/CATATAN-PENULIS.md`.
5. Tidak teruji: plafon rekening koran, tarif pool keenam, valas, rugi fiskal, bulan AKTUAL, minimum charge bertemu pro rata di tipe dan bulan yang sama.
6. Satu peringatan mesin: `L2.E5.STOK_TARGET` memakai nilai bulan terakhir sendiri di ujung horizon.
