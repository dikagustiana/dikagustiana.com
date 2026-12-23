# KARTU R8: perbaikan engine E8 dan lapis 3 milik K8

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K8, dengan skrip `/home/claude/alat/kuli/bangun_K8.py`.

Sub-industri: OPS-50, OPS-52, OPS-53, OPS-54.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** VARIANS, VARIANS_P, HPP, dan IF_HPP saling meniadakan. Varians harus sampai laba rugi.
- **Wajib:** HPP dijadikan SUBTOTAL tanpa akun.
- **Wajib:** OPS-52 tanpa anggota sumber daya `s`, sehingga pool berbasis JAM_MESIN terbagi nol. Beri basis lain atau anggota yang sah.
- **Wajib:** CEK_UPAH dan OPS-52 CEK_THR (identitas) diganti pembanding nyata.
- **Catatan:** label UTANG_GAJI tidak boleh menyebut BPJS bila rumusnya tanpa BPJS.

Kegagalan validator saat ini di paketmu:
- OPS-53 GAGAL L3.OPS53.POTONGAN_KPI_RP: subtotal Pendapatan – potongan SLA dan  tanpa sumber berakun

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R8.zip` dan laporan.
