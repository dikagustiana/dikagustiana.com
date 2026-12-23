# Tambahan mandor untuk gelombang kunci tangan Fase 7 (berlaku di atas kartu; bila bertentangan, tambahan ini yang menang)

Keadaan paket-paket gelombang ini berbeda dari paket percontohan: workbook dan `masukan/` SUDAH ADA (dibuat penyusun workbook) dan sudah cocok dengan mesin. Karena itu:

## Untuk PENULIS KEBIJAKAN
1. `backtest/<KODE>/masukan/` TIDAK boleh diubah. Penyusun kunci akan menghitung dari masukan itu apa adanya. Kamu boleh membacanya, juga `backtest/<KODE>/CATATAN-PAKET.md` (uraian bisnis dan blok yang hidup).
2. Kebijakan harus cukup untuk menghitung SEMUA pos POS-LAPORAN dan POS-RINCI dari masukan yang ada, tanpa membaca rumus. Blok yang hidup di paket tetapi tidak tersentuh masukan tetap diuraikan singkat.
3. Bagian P diganti isinya: (a) nama dimensi, anggota, dan atribut yang dipakai masukan, dengan artinya; (b) pembagi yang bisa nol pada masukan ini dan perlakuannya; (c) TIDAK ada "syarat skenario". Cabang rumus yang tidak teruji oleh masukan ini didaftar di `tertutup/CATATAN-PENULIS.md` bagian "Cabang tak teruji".
4. `tertutup/MUTASI.csv`: hanya mutasi yang mengubah angka pada masukan yang ada.
5. Paket multi-engine: `paket/` berisi satu `registry-L2-E<n>.csv` per engine. Tulis bagian B–E per engine (beri subjudul per engine), lalu satu bagian aliran antar-engine (penjualan internal, biaya bersama, eliminasi, lingkup dimensi per engine). Pola tiap engine ada di paket percontohan engine itu: E1 OPS-31, E2 PRD-03, E3 PRD-01, E4 PRD-07, E5 OPS-40, E6 OPS-41, E7 OPS-46, E8 OPS-54, E9 OPS-64, E12 OPS-67. E10 dan E11 belum punya pola: tulis dari registry dengan teliti. Baca `mesin/MESIN.md` §3.1 dan `kerja/LINGKUP-L3-SISA.md`.
6. Paket E2: pola isi ada di `backtest/PRD-03/KEBIJAKAN.md`; pola format POS-RINCI, MUTASI, dan `tertutup/` ada di `backtest/PRD-01/` (MUTASI.csv) dan `backtest/OPS-67/tertutup/`.
7. Registry mungkin dibangun ulang oleh agen lain dengan blok baru yang netral; itu tidak mengubah hitungan. Jangan menjalankan `alat/siapkan_backtest.py` (menimpa KEBIJAKAN).
8. Agen lain bekerja bersamaan di paket lain. Sentuh hanya `backtest/<KODE>/KEBIJAKAN.md`, `POS-RINCI.csv`, dan `tertutup/` milik paketmu.

## Untuk PENYUSUN KUNCI
1. JANGAN membuat atau mengubah `masukan/`. Baca `backtest/<KODE>/masukan/*.csv` sebagai data skenario yang sudah ditetapkan, lalu hitung kunci dari KEBIJAKAN. Butir "hasilkan masukan" dan "syarat skenario" di kartu tidak berlaku.
2. Tambahan larangan baca: `backtest/<KODE>/CATATAN-PAKET.md`, `skenario_<kode>/tulis_masukan.py`, dan berkas lain yang sudah ada di `skenario_<kode>/` sebelum kamu mulai. Skripmu ditulis di `skenario_<kode>/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`).
3. `kunci.csv`, `kunci_rinci.csv`, `KUNCI.md`, `CATATAN-PENYUSUN.md` ditulis di `backtest/<KODE>/` seperti di kartu.
4. Agen lain bekerja bersamaan di paket lain. Sentuh hanya berkas kunci paketmu.
5. Bila kebijakan tidak cukup untuk menghitung suatu pos, JANGAN menebak dari berkas terlarang: lewati pos itu dan catat di CATATAN-PENYUSUN.md.

## Pelajaran gelombang 1 (untuk PENULIS KEBIJAKAN gelombang berikutnya)
- Tiap pos di POS-RINCI.csv harus punya satu kalimat definisi yang menyebut apa yang TERMASUK dan TIDAK. Contoh yang meleset di empat paket: baris upah harian dan borongan engine TIDAK memuat biaya shift tambahan; biaya shift baru ditambahkan di baris antarmuka ke lapis umum.
- Bagian O memuat isi tiap akun TB laba rugi yang bisa dihitung (di paket multi-engine: engine mana saja yang mengisi akun itu, sebelum atau sesudah eliminasi).
- Bila ada keluaran mesin lama di /tmp, penulis kebijakan boleh memakainya untuk memeriksa kalimatnya sendiri; penyusun kunci tidak boleh.
