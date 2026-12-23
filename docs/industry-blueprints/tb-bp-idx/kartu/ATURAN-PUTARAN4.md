# ATURAN PUTARAN 4 (kartu R13 sampai R18)

`ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` tetap berlaku. Tambahannya di bawah ini.

## Aturan validator baru
- **Pengisi dan sel harus sejenis.** Pengisi AKTUAL hanya boleh mengisi sel AKTUAL. Pengisi ASUMSI atau RUMUS hanya boleh mengisi sel ASUMSI.
- **Mengisi lapis umum.** `masuk_ke` ke lapis umum hanya boleh ke sel yang catatannya memuat "diisi lapis khusus". Contohnya `L1.9.HC_KHUSUS[k]` dan `L1.14.TALANGAN`.
- **Penjaga bulan aktual.** Angka aktual Rp tidak boleh mengalir ke baris model berakun tanpa penjaga `L1.1.STATUS`.
- **Evaluator.** Evaluator kini menilai sel yang punya satu pengisi sama dengan nilai pengisinya. CEK tie yang tidak bisa dinilai dihitung gagal.

## Antarmuka baru
- `IF_PELEPASAN_LAIN` berisi hasil kas pelepasan aset engine dan masuk arus kas investasi.
- `IF_LABA_LEPAS_LAIN` berisi laba atau rugi pelepasan. Angka ini tetap ikut `IF_PL_LAIN`, dan lapis 1 mengeluarkannya dari arus kas operasi.

## Konvensi aktual (BP-SKEMA §8)
Baris AKTUAL Rp yang berakun adalah **cermin** `L1.16.AKTUAL_GL` menurut kunci akun, bukan isian kedua. Pembangkit TB hanya menghitung baris RUMUS dan ASUMSI sebagai pembawa akun. Jangan menambah baris AKTUAL berakun baru, kecuali sebagai pembanding CEK.

## Urutan menjalankan
Sama seperti sebelumnya:
1. jalankan skrip pembangunmu;
2. jalankan `tambal_engine.py` **hanya untuk engine milikmu**;
3. jalankan `rakit_paket.py`;
4. jalankan `periksa_bp.py`.

Pakai folder kerja sementara sendiri (`/home/claude/r<n>work`), bukan `/tmp`.
