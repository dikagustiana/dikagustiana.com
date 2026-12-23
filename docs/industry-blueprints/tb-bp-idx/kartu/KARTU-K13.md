# KARTU K13: engine E9 holding dan investasi + paket OPS-64
Baca `ATURAN-F5.md` (dan tiga aturan yang dirujuknya) dulu.
Tulis `bangun_K13.py` → `registry-L2-E9.csv`, `registry-L3-OPS-64.csv`, `akun-tambahan-K13.csv`, dan `PETA-OPS-64.csv` versi tinjauan.
Isi E9: RANCANG §2 E9, dikoreksi LAPORAN-P6 T1, T6, T20, T27 dan KEPUTUSAN-P6. Wajib:
- Model TB entitas induk (PSAK 227), dimensi investee dengan atribut metode BIAYA, EKUITAS, NW_LR, NW_OCI; mutasi per investee dalam unit (lembar) dan Rp.
- T1: dividen dari investee metode EKUITAS mengurangi nilai tercatat dan masuk kas operasi; NONKAS_INVESTASI = pendapatan investasi − kas diterima. CEK: nilai tercatat lawan register penyertaan atau laporan investee (bukan identitas).
- Pinjaman ke anak masuk INVESTASI dan ARUS_INVESTASI_NETO; bunganya di PDPT_INVESTASI_USAHA. Jasa manajemen ke anak lewat IF_PDPT_NETO (kanal tersendiri, kena PPN).
- KOREKSI_FISKAL: dividen dikecualikan, bagian laba, nilai wajar belum terealisasi (negatif), penurunan nilai (positif). Catat di `catatan` bahwa perlakuan pajak perlu dikonfirmasi konsultan pajak.
- Penurunan nilai hanya BIAYA dan EKUITAS; nilai wajar hanya NW. Piutang dividen (tanggal hak lawan tanggal kas). Batas pendanaan (kas tersedia dan plafon) sebagai "kapasitas".
- Pendapatan investasi ekspor ke PDPT_INVESTASI_USAHA bila atribut posisi usaha pokok, ke _LAIN bila bukan (E9 bisa jadi engine pelengkap paket lain).
