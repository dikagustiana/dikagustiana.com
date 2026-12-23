# KARTU R7: perbaikan engine E7 dan lapis 3 milik K7

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K7, dengan skrip `/home/claude/alat/kuli/bangun_K7.py`.

Sub-industri: OPS-46.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** BIAYA_SUBKON dan BIAYA_SEWA_I adalah subtotal beban tanpa sumber berakun.
- **Wajib:** PPN atas uang muka. IF_DASAR_PPN mencakup uang muka yang diterima.
- **Wajib:** CEK identitas (CEK_UPAH_ALOKASI, CEK_BIAYA_ITEM, CEK_KONTRAK_NETO, OPS-46 CEK_PDPT_KUM, CEK_KONTRAK_NETO_L3, CEK_MARGIN_LABA_KOTOR) diganti pembanding nyata.
- **Wajib:** tambahkan CEK TERMIN_KUM ≤ NILAI_EFEKTIF dan CEK kurva S kumulatif ≤ penuh.
- **Sebaiknya:**
  - NETO_KONTRAK dijadikan MEMO tanpa akun.
  - VARIANS_BIAYA dengan pembanding GL berakun.
  - UPAH_PROYEK dijaga terhadap pembagi nol.
  - Keputusan tanpa WIP proyek ditulis di catatan.
  - Biaya dari engine lain ke EAC ditulis sebagai kandidat naik lapis.

Kegagalan validator saat ini di paketmu:
- OPS-46 GAGAL L2.E7.BIAYA_SUBKON: subtotal Beban pokok pendapatan – subko tanpa sumber berakun
- OPS-46 GAGAL L2.E7.BIAYA_SEWA_I: subtotal Beban pokok pendapatan – sewa  tanpa sumber berakun
- OPS-46 GAGAL L3.OPS46.BIAYA_GL_PROYEK: input Rp MEMO hanya mencapai CEK
- OPS-46 GAGAL L3.OPS46.CEK_PDPT_KUM: CEK tautologis (satu sisi adalah definisi sisi lain)

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R7.zip` dan laporan.
