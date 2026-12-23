# Peran dalam back test rekaan satu engine (pola PRD-01, OPS-31, OPS-40)

Urutan dan pemisahan peran. Pemisahan ini yang membuat kunci berarti: penyusun kunci tidak boleh tahu rumus.

1. **Penyiap (skrip).** `python3 -I alat/siapkan_backtest.py <KODE> <ENGINE>` membuat `backtest/<KODE>/` berisi salinan paket, DAFTAR-INPUT, POS-LAPORAN, POS-SALDO, AKUN-TB, dan KEBIJAKAN.md berisi bagian lapis umum.
2. **Penulis kebijakan (boleh membaca rumus).** Menulis KEBIJAKAN bagian B sampai E, O, P; POS-RINCI.csv; MUTASI.csv; CATATAN-PENULIS.md. Tidak membuat masukan atau kunci dan tidak menjalankan mesin.
3. **Penyusun skenario dan kunci (dilarang membaca rumus, mesin, dan keluaran mesin; juga BP-SKEMA).** Membuat `masukan/`, `kunci.csv`, `kunci_rinci.csv`, `KUNCI.md`, `CATATAN-PENYUSUN.md`, dan skrip hitung tangan di `skenario_<kode>/`. Boleh menyalin pola lapis umum dari `skenario_prd01/`.
4. **Mandor.** Mencatat md5 kunci, menjalankan mesin, `bandingkan.py`, `banding_rinci.py`, `uji_mutasi_kunci.py`, lalu mengklasifikasi tiap selisih di `SELISIH.md`: salah model, salah kunci, atau beda kebijakan. Kunci tidak diubah supaya cocok; kunci hanya diperbaiki penyusunnya bila terbukti salah hitung, dengan alasan tertulis.
5. **Penyusun workbook.** `model/susunan_e<n>.py` dan susunan paket, lalu Excel lawan mesin, lawan kunci, dan uji ubah asumsi.
