# KARTU K17: blok konsesi dan pustaka konten di E5 + paket OPS-75
Baca `ATURAN-F5.md` dulu.
Tulis alat `/home/claude/alat/tambal_e5_blok.py` (idempoten; menambah baris ke `registry-L2-E5.csv` dan menyunting rumus ekspor E5 bila perlu, netral bila tidak diisi), `bangun_K17.py` → `registry-L3-OPS-75.csv`, `akun-tambahan-K17.csv`, `PETA-OPS-75.csv`.
Isi: KEPUTUSAN-P6 (konsesi, pustaka konten) dan LAPORAN-P6 T8, T19, T16, T3. Wajib:
- Blok konsesi dengan mode ASET_TAKBERWUJUD, ASET_KEUANGAN, CAMPURAN, dan jurnal persis T8: TAKBERWUJUD → IF_CAPEX_LAIN = pendapatan konstruksi, biaya konstruksi hanya di IF_HPP, tidak lewat IF_BELI (dasar PPN masukan lewat DASAR_PPN_MASUKAN); ASET_KEUANGAN → piutang konsesi di IF_ASET_OPS_LAIN (awal + pendapatan konstruksi + bunga efektif − penerimaan), tidak ikut IF_DASAR_PIUTANG.
- Amortisasi menurut lalu lintas berbasis sisa (nilai tercatat × lalu lintas periode ÷ sisa lalu lintas proyeksi); liabilitas konsesi dengan akresi ke IF_BEBAN_KEUANGAN; provisi pemeliharaan berat dengan akresi; bagi hasil ke pemberi konsesi; bunga dikapitalisasi selama konstruksi lewat BUNGA_DIKAPITALISASI; CEK saldo hak konsesi nol di akhir masa.
- Blok pustaka konten: kapitalisasi biaya langsung per judul, amortisasi menurut pola tayang, penurunan nilai; aset di IF_ASET_TETAP_LAIN atau IF_ASET_OPS_LAIN (pilih satu dan tulis alasannya).
- Regresi: semua paket lama yang memakai E5 (lihat list-induk) tetap 0 gagal dan seimbang setelah tambal.
- Tambahkan baris pemanggilan alat tambalmu ke laporan supaya mandor memasukkannya ke `bangun_semua.sh` (setelah skrip kuli, sebelum `tambal_engine.py`).
