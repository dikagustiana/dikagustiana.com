# KARTU K21: lapis 3 E5, E6, dan konsesi: OPS-58, OPS-62, OPS-79, PRD-77
Baca `ATURAN-F5.md` dulu. Tidak membangun engine baru. Blok konsesi E5 dibuat K17 (`alat/tambal_e5_blok.py`); pakai.
Tulis `bangun_K21.py` → `registry-L3-OPS-58.csv`, `registry-L3-OPS-62.csv`, `registry-L3-OPS-79.csv`, `registry-L3-PRD-77.csv`, `akun-tambahan-K21.csv`, dan PETA keempatnya.
- OPS-58 jasa pengeboran (E5): tarif harian rig, mobilisasi ditangguhkan, penyusutan rig, perawatan besar dikapitalisasi; batas templat Rp untuk mata uang fungsional USD di catatan.
- OPS-62 limbah (E6 + E5): E5 pemilik pendapatan, E6 hanya biaya armada (harga nol); provisi penutupan dengan akresi; jaminan reklamasi sebagai kas dibatasi lain (catatan, L1.12.KAS_DIBATASI_LAIN).
- OPS-79 angkutan berjadwal (E6 + E5): E5 pemilik pendapatan (kapasitas-km), E6 biaya armada; tiket terjual di muka, refund dan kedaluwarsa; deposit pemeliharaan ke lessor sebagai aset; pungutan bandara titipan; liabilitas sewa valas lewat L1.12.PORSI_VALAS_SEWA.
- PRD-77 listrik (E3 + E5): E5 pemilik pendapatan kapasitas dan energi menurut perjanjian (blok konsesi mode aset keuangan atau takberwujud), E3 biaya pembangkitan (harga nol); take-or-pay bahan bakar; kontrak pemeliharaan jangka panjang.
