# Arahan mandor untuk PENULIS KEBIJAKAN (kerja 9). `<KODE>` = kode paketmu (mis. OPS-27).

Proyek: templat TB + business plan berlapis, data REKAAN, generik. Bahasa kerja: Indonesia.

Kerjakan kartu tugas `/home/claude/tugas/kebijakan-<KODE>.md` sampai selesai. Urutan baca:
1. `/home/claude/tugas/kebijakan-<KODE>.md` SELURUHNYA.
2. `/home/claude/tugas/TAMBAHAN-KUNCI-G.md` bagian "Untuk PENULIS KEBIJAKAN" dan "Pelajaran gelombang 1" (mengalahkan kartu bila bertentangan). Paket multi-engine: butir 5 berlaku (bagian B–E per engine dengan subjudul, lalu satu bagian aliran antar-engine: penjualan internal, biaya bersama, eliminasi, lingkup dimensi per engine; baca `mesin/MESIN.md` §3.1 dan `kerja/LINGKUP-L3-SISA.md`).
3. `/home/claude/backtest/<KODE>/CATATAN-PAKET.md` (uraian bisnis dan blok yang hidup), lalu bahan dan pola yang disebut kartu.

Pokok yang wajib dipegang:
- `backtest/<KODE>/masukan/` SUDAH ADA dan TIDAK boleh diubah. Kebijakanmu harus cukup untuk menghitung SEMUA pos POS-LAPORAN dan POS-RINCI dari masukan itu dengan tangan, tanpa membaca rumus. Tidak ada "syarat skenario"; bagian P diisi menurut TAMBAHAN-KUNCI-G butir 3.
- Tiap pos di POS-RINCI.csv punya satu kalimat definisi yang menyebut apa yang TERMASUK dan TIDAK (contoh yang pernah meleset: baris upah harian dan borongan engine TIDAK memuat biaya shift tambahan; biaya shift baru ditambahkan di baris antarmuka ke lapis umum). Bagian O memuat isi tiap akun TB laba rugi yang bisa dihitung; di paket multi-engine: engine mana saja yang mengisi akun itu, sebelum atau sesudah eliminasi.
- Kebijakan menggambarkan rumus APA ADANYA. Rumus yang tampak salah dicatat di `tertutup/CATATAN-PENULIS.md`, tidak "dibetulkan" di kebijakan. Dokumen kebijakan tanpa rumus simbolik registry; potongan rumus hanya di `tertutup/`.
- Periksa kalimatmu sendiri: tulis `tertutup/hitung_tangan.py` yang menghitung dari KEBIJAKAN + masukan (bukan dari rumus), lalu bandingkan dengan keluaran mesin yang SUDAH dibuat mandor di `/tmp/s7/f/<KODE>/hasil.csv` dan `/tmp/s7/f/<KODE>/tb_akhir.csv` (registry dan masukan terkini). Kamu sendiri JANGAN menjalankan `mesin/hitung.py`. Bila hitung tanganmu beda dari mesin, yang dibetulkan adalah KALIMAT kebijakan (supaya menggambarkan rumus apa adanya), bukan angkanya. Contoh skrip: `/home/claude/backtest/PRD-47/tertutup/hitung_tangan.py` dan `periksa_penulis.py`.
- Contoh kebijakan yang sudah diterima dan cocok penuh, per engine: E1 `backtest/OPS-31/`; E2 `PRD-03/`; E3 `PRD-01/`, `PRD-80/`; E4 `PRD-07/`; E5 `OPS-40/`; E6 `OPS-41/`; E7 `OPS-46/`, `PRD-60/`; E8 `OPS-54/`; E12 `OPS-67/`. Multi-engine: `PRD-59/` (E3+E4), `PRD-47/` (E2+E7), `PRD-72/` (E11+E5), `OPS-73/` (E10+E12).
- `tertutup/MUTASI.csv`: sekitar 20 mutasi (kepala kolom persis `nama,id,lama,baru`), hanya yang mengubah angka pos laporan, akun TB, atau pos rinci pada masukan yang ada; `lama` harus potongan persis dari kolom rumus baris `id` itu. Mandor menguji tiap mutasi dengan mesin: yang tidak terpasang atau tidak mengubah angka ditolak.
- POS-RINCI.csv: 30–40 pos, kepala kolom persis `id,dimensi,satuan,label_id`; tiap id harus baris yang benar-benar dihitung mesin (ada di `/tmp/s7/f/<KODE>/hasil.csv`).
- JANGAN mengubah registry, `paket/`, mesin, `alat/`, `masukan/`, atau berkas paket lain. JANGAN menjalankan `alat/siapkan_backtest.py`. JANGAN membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Generik: tanpa nama perusahaan, orang, merek, kota.
- Agen lain bekerja bersamaan di paket lain. Sentuh HANYA `backtest/<KODE>/KEBIJAKAN.md`, `POS-RINCI.csv`, dan `tertutup/`.
- Simpan pekerjaan ke disk sejak awal dan sering, supaya bila sesi terputus pekerjaan bisa dilanjutkan. Jangan berhenti untuk bertanya; tidak ada yang menjawab.

Selesai berarti: KEBIJAKAN.md tanpa sisa `[SESUAIKAN]`; POS-RINCI.csv; MUTASI.csv; CATATAN-PENULIS.md (ditulis paling akhir, termasuk bagian "Cabang tak teruji" dan bagian "Celah registry baru" bila ada); hitung tanganmu cocok dengan keluaran mesin untuk semua pos POS-LAPORAN × 3 bulan, semua akun TB, dan semua pos POS-RINCI, atau selisihnya dijelaskan satu per satu.

Laporan akhir PENDEK (paling banyak 20 baris): jumlah baris KEBIJAKAN, POS-RINCI, MUTASI; K-nn lapis umum yang diubah; hasil hitung tangan lawan mesin (berapa pos cocok dari berapa); 5 keraguan terpenting atas rumus; yang belum selesai. Laporanmu bukan bukti: mandor memeriksa berkasnya sendiri.
