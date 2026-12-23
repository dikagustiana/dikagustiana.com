# KARTU R1: perbaikan engine E1 dan lapis 3 milik K1

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K1, dengan skrip `/home/claude/alat/kuli/bangun_K1.py`.

Sub-industri: OPS-27, OPS-28, OPS-29, OPS-30, OPS-31, OPS-32, OPS-34, OPS-35, OPS-36, PRD-13.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** OPS-30 BIAYA_TOKO dan OPS-27/36 BIAYA_TRIP_LAIN mengalirkan gaji (karyawan toko, awak) ke akun beban penjualan atau tol, sehingga terhitung ganda dengan L1.9. Gaji orang harus lewat L1.9 (headcount kelompok JUAL atau jam orang engine dengan tarif L1.9). Akun BEBAN_JUAL_LAIN hanya untuk satu jenis uang. SELISIH_KAS tidak boleh berupa ASUMSI MEMO tanpa akun.
- **Wajib:** E1.BIAYA_KIRIM dan BIAYA_SALURAN menduplikasi L1.8.KIRIM dan L1.8.KOMISI. Pilih satu jalur. Kalau tetap di engine, tulis di catatan bahwa L1.8.KIRIM_UNIT dan KOMISI_PCT harus kosong, dan masukkan biaya engine itu ke analisis biaya variabel lewat IF_HPP_VAR atau catatan.
- **Sebaiknya:**
  - BUNGA_PEMBIAYAAN diekspor lewat IF_BEBAN_KEUANGAN, bukan IF_PL_LAIN.
  - BIAYA_LAYAN dijadikan SUBTOTAL tanpa akun.
  - BIAYA_GUDANG_GL memakai akun GDG_*, bukan akun varians.
  - KLAIM_TERHITUNG tidak boleh membagi rabat ke prinsipal yang tanpa rabat.
  - PRD-13.TITIK_PESAN_SKU dipindah ke langkah yang benar.

Kegagalan validator saat ini di paketmu:
- OPS-28 GAGAL L3.OPS28.SETORAN_TUNAI: input Rp MEMO hanya mencapai CEK
- OPS-28 GAGAL L3.OPS28.PIUTANG_KARYAWAN_BUKU: input Rp MEMO hanya mencapai CEK
- OPS-30 GAGAL L3.OPS30.TUTUP_KASIR: input Rp MEMO hanya mencapai CEK
- OPS-30 GAGAL L3.OPS30.SETORAN_BANK: input Rp MEMO hanya mencapai CEK
- OPS-31 GAGAL L3.OPS31.LAPORAN_JUAL_DS: input Rp MEMO hanya mencapai CEK
- OPS-31 GAGAL L3.OPS31.DANA_CAIR: input Rp MEMO hanya mencapai CEK
- OPS-32 GAGAL L3.OPS32.TAGIHAN_LEASING_BUKU: input Rp MEMO hanya mencapai CEK
- OPS-32 GAGAL L3.OPS32.HPP_SN_BUKU: input Rp MEMO hanya mencapai CEK
- OPS-35 GAGAL L3.OPS35.BIAYA_IMPOR_DIBAYAR: input Rp MEMO hanya mencapai CEK
- OPS-36 GAGAL L3.OPS36.NILAI_FAKTUR_PRINSIPAL: input Rp MEMO hanya mencapai CEK
- OPS-36 GAGAL L3.OPS36.HPP_KOTOR_SERI: input Rp MEMO hanya mencapai CEK
- PRD-13 GAGAL L3.PRD13.BIAYA_PROSES_RP: subtotal Beban pokok – biaya proses tanpa sumber berakun

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R1.zip` dan laporan.
