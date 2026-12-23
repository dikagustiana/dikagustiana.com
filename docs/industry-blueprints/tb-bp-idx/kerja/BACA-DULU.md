# TB-BP-IDX: templat neraca saldo dan business plan berlapis, cakupan IDX-IC (USULAN)

Status: **usulan**. Tidak ada angka di registry; spec memuat angka contoh operasional generik (bukan data klien). Tidak ada toleransi atau status disetujui.

## Isi
- `bp/`: registry lapis 1 (umum), lapis 2 (engine E1–E12), lapis 3 (80 sub-industri), akun TB usulan, `BP-SKEMA.md` (aturan; §9 uji; §10 fase 5).
- `paket/<KODE>/`: satu paket registry per sub-industri (80), usulan dan belum bisa dihitung: belum ada pembangkit TB atau workbook dan belum ada mesin hitung berdimensi. Yang bisa dilakukan: validasi struktur dan uji neraca skalar serta multi-periode (evaluator memciutkan dimensi ke skalar). Daftar akun per paket adalah akun lapis 1 ditambah akun yang dirujuk registry paket itu.
- `peta/`: peta dua arah langkah flowchart ↔ baris registry.
- `idx/`: peta 130 kode IDX-IC (`PETA-IDX-IC.csv`, dengan paket alternatif), 24 spec flowchart baru, rancangan, laporan penasihat P6 dan P7, keputusan mandor.
- `alat/`: `bangun_semua.sh` (bangun ulang dari sumber), validator, alat tambal blok, uji negatif, pemeriksa spec, skrip kuli di `kuli/`.
- `uji/`: neraca skalar, beda saldo pembuka, multi-periode, sensitivitas.
- `kartu/`: kartu kerja dan aturan kuli.
- `TINJAUAN.md`: log tinjauan, keputusan, dan **daftar BELUM**.

## Yang tidak ikut
`spec56.json`, `spec-induk.json`, `scan.json`, dan `larangan.txt`. Tiga berkas pertama turunan langsung dari berkas flowchart dan memuat nama pembanding; dibuat ulang dengan `alat/ekstrak_spec.py` dan `alat/scan.py` dari Flowchart Factory, lalu `alat/gabung_spec.py`. `larangan.txt` disusun lokal. `cek_spec.py` mencari `larangan.txt` di foldernya sendiri.

Yang ikut dan dibutuhkan bangun ulang: `alat/data/list56.json` (kode, engine, status), PETA asli di `alat/kuli/K<n>/peta_asli` (K1, K3, K8, K9, K10, K13, K16, K23), dan folder `peta/`, yang sekaligus masukan dan keluaran.

Asumsi lokasi: alat mengandaikan akar `/home/claude` (jalur mutlak di skrip); `kerja/`, `alat/`, `kartu/`, dan `specs56/` (tempat `list-induk.json` ditulis) berada di bawahnya. Folder `peta/` juga masukan: tanpa PETA rilis, `bangun_K2` gagal.

## Menjalankan
```
bash alat/bangun_semua.sh          # bangun, rakit, dan validasi semua paket
bash alat/uji_semua.sh             # neraca skalar, beda kurs, multi-periode
python3 -I alat/uji_periksa.py paket/PRD-03 spec-induk.json scan.json larangan.txt
```

## Hasil saat dirilis
80 dari 80 paket lulus validator (0 gagal), neraca skalar, beda saldo pembuka kurs, dan uji multi-periode. Uji negatif 61 dari 61 (58 mutasi dan 3 uji dasar). Uji REKAAN dengan KUNCI.md **belum ada**; lihat TINJAUAN.md.
