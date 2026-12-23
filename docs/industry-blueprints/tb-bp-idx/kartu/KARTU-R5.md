# KARTU R5: perbaikan engine E5 dan lapis 3 milik K5

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K5, dengan skrip `/home/claude/alat/kuli/bangun_K5.py`.

Sub-industri: OPS-40, OPS-43, OPS-48, OPS-51, OPS-55, OPS-56.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** HPP_T dan HPP_Q dijadikan SUBTOTAL tanpa akun, karena komponennya sudah berakun.
- **Wajib:** PPN atas uang muka. IF_DASAR_PPN mencakup uang muka yang diterima (TERIMA_MUKA) dan tidak dikurangi DIAKUI_MUKA.
- **Wajib:** perbaiki kegagalan OPS-43 F_TKBM dan semua kegagalan di bawah.
- **Sebaiknya:**
  - OPS-51: pendapatan uang pangkal bersumber dari DIAKUI_MUKA.
  - OPS-56: tarif tagih terpisah dari tarif akui (aset sewa garis lurus).
  - Baris FSLI neraca diwakili baris saldo, bukan arus (F_CITY_LEDGER, F_PIUTANG_SPP, F_PIUTANG, F_GEDUNG, F_PROPERTI).
  - OPS-48: KOMISI_KANAL tidak ganda dengan L1.8.KOMISI.

Kegagalan validator saat ini di paketmu:
- OPS-43 GAGAL L3.OPS43.F_TKBM: subtotal Beban pokok pendapatan – upah  tanpa sumber berakun
- OPS-56 GAGAL L3.OPS56.NILAI_PROPERTI: input Rp MEMO hanya mencapai CEK

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R5.zip` dan laporan.
