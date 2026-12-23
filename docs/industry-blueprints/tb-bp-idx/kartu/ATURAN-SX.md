# ATURAN REVISI SPEC (fase 5): berlaku untuk kartu SX1–SX5

Peran: KULI. Bahasa Indonesia. Kerjakan hanya berkas di kartumu.

## Bahan (baca dulu, urut)
1. `/home/claude/kerja/idx/ATURAN-SPEC.md`: format spec, wajib sama dengan entri `/home/claude/kerja/spec56.json`.
2. `/home/claude/kerja/idx/KEPUTUSAN-P6.md`: engine final per paket dan pemilik pendapatan. `summary.cara_baca` tiap spec wajib disesuaikan dengan tabel ini (hapus usul engine lama yang bertentangan).
3. `/home/claude/kerja/idx/LAPORAN-P6.md`: tinjauan penasihat. Kerjakan **semua temuan WAJIB** untuk spec-mu (bagian 3, B-xx) dan temuan lintas spec yang menyebut spec-mu: T12 (nomor PSAK/ISAK baru), T13 (akar ue_tree = laba kotor dengan batas HPP tertulis), T14 (format), T28 (tie identitas diganti pembanding nyata), T29 dan T31 (langkah bernilai uang wajib ber-fsli dan masuk fsli_map). Kerjakan SEBAIKNYA bila jelas dan tidak menambah siklus baru yang besar; yang tidak dikerjakan, sebut di laporan.

## Aturan isi
- Format persis spec56: `parent` akar = null; `steps` simpul ue_tree = string (`"OP-E2.3; OP-E4.1"`) atau null; satu baris fsli_map = satu pos, `lk` hanya `P&L` atau `BS`; akar ue_tree ber-fsli "Laba kotor".
- 6–8 halaman, 5–7 langkah per halaman, ≥12 simpul ue_tree, ≥10 baris fsli_map, ≥3 tie pembanding nyata (data terukur atau dokumen pihak luar lawan model atau GL; bukan definisi).
- Nomor langkah boleh diubah (spec belum dirujuk registry), tetapi setiap rujukan `PID.n` di ue_tree dan fsli_map harus tetap valid.
- Nomor standar yang berlaku sejak 2024: PSAK 115 pendapatan, 116 sewa, 109 instrumen keuangan, 216 aset tetap, 237 provisi, 106 eksplorasi, 238 takberwujud, 202 persediaan, 241 agrikultur, 102 pembayaran berbasis saham, 110 konsolidasi, 227 laporan tersendiri, 228 asosiasi dan ventura bersama, 111 pengaturan bersama, 223 biaya pinjaman, 220 hibah pemerintah, 236 penurunan nilai, ISAK 112 konsesi jasa.
- Generik: tanpa nama perusahaan, merek, orang, kota, kode emiten, atau data klien.
- Jangan menyentuh berkas di luar kartumu, `/home/claude/alat`, `/home/claude/kerja/bp`, atau spec56.json.

## Selesai bila
```
python3 -I /home/claude/alat/cek_spec.py /home/claude/kerja/idx/spec/<berkas>.json
```
keluar `0 gagal` untuk setiap berkas milikmu (pemeriksa format, jumlah minimum, rujukan langkah, dan nama terlarang). Lalu laporan pendek: per spec jumlah halaman/langkah/simpul/rows/tie, daftar B-xx dan T-xx yang dikerjakan, yang tidak dikerjakan beserta alasan, dan hal yang ragu.
