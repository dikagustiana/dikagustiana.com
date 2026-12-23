# KARTU K20: lapis 3 E2, E7, E8: PRD-61, PRD-71, PRD-60, OPS-63
Baca `ATURAN-F5.md` dulu. Tidak membangun engine baru. Blok garansi dan kapitalisasi pengembangan di E2 dibuat K18 (`alat/tambal_e2e3_blok.py`); pakai bila ada.
Tulis `bangun_K20.py` → `registry-L3-PRD-61.csv`, `registry-L3-PRD-71.csv`, `registry-L3-PRD-60.csv`, `registry-L3-OPS-63.csv`, `akun-tambahan-K20.csv`, dan PETA keempatnya.
- PRD-61 perakitan (E2): CKD/kit impor, garansi dan recall (blok E2), suku cadang, perkakas di L1.11, persediaan usang, PPnBM sebagai liabilitas pungutan.
- PRD-71 farmasi (E2): royalti (beban dan utang), aset hak pengembalian dan retur, maklon sebagai kanal, kapitalisasi pengembangan (blok E2), kedaluwarsa.
- PRD-60 kedirgantaraan (E7): kontrak sepanjang waktu (biaya langsung jadi beban pokok kontrak), denda sebagai imbalan variabel, garansi E7, tonggak tagihan.
- OPS-63 konsultan dan TI (E8 + E7): E8 pemilik kanal jam orang, E7 pemilik kanal harga tetap; penjualan perangkat dan lisensi pihak ketiga dengan penilaian prinsipal atau agen; PORSI_BERSAMA dan CEK-nya.
