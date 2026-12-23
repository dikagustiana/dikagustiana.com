# KARTU K14: engine E10 pendapatan berlangganan + paket OPS-74
Baca `ATURAN-F5.md` dulu.
Tulis `bangun_K14.py` → `registry-L2-E10.csv`, `registry-L3-OPS-74.csv` (OPS-74 = E10 + E8; E8 sudah ada), `akun-tambahan-K14.csv`, `PETA-OPS-74.csv`.
Isi E10: RANCANG §2 E10, dikoreksi LAPORAN-P6 T21, T10, T7 dan KEPUTUSAN-P6. Wajib:
- Dimensi paket/plan; pelanggan awal + baru − berhenti; ARPU; mode tagih PRABAYAR (kas dulu, diterima di muka, IF_DASAR_PPN atas kas diterima, dasar piutang nol) dan PASCABAYAR (IF_DASAR_PIUTANG hanya tagihan terbit; belum ditagih di IF_ASET_OPS_LAIN).
- Mode pemakaian untuk utilitas: volume per pelanggan × tarif berjenjang, susut jaringan sebagai CEK lawan meter, volume terdistribusi dan biaya pasokan per unit dari engine lain sebagai ASUMSI yang diisi lapis 3.
- Komisi inkremental dikapitalisasi dan diamortisasi lewat IF_BEBAN_JUAL_ENGINE; tulis di catatan bahwa KOMISI_PCT kanal E10 di L1.8 harus kosong.
- Perangkat pelanggan lewat aset engine (IF_ASET_TETAP_LAIN, IF_CAPEX_LAIN, IF_PENY_LAIN; dasar PPN masukan lewat DASAR_PPN_MASUKAN), persediaan perangkat dan HPP perangkat bundel, alokasi harga bundel, pendapatan aktivasi ditangguhkan, kedaluwarsa saldo prabayar, kapasitas jaringan dan CEK, pungutan regulator atas pendapatan kotor.
- Biaya pengembangan dikapitalisasi (T10): porsi pool SDM yang dikapitalisasi ke aset engine, diamortisasi; tidak lewat L1.11.
- CEK pembanding nyata: pelanggan model lawan sistem billing; pendapatan lawan billing; saldo diterima di muka lawan GL.
- OPS-74: E10 pemilik kanal langganan dan lisensi; E8 pemilik kanal implementasi. PORSI_BERSAMA kedua engine dan CEK-nya.
