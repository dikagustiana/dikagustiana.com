# KARTU R4: perbaikan engine E4 dan lapis 3 milik K4

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K4, dengan skrip `/home/claude/alat/kuli/bangun_K4.py`.

Sub-industri: PRD-06, PRD-07.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** L2.E4.NW (nilai wajar aset biologis) adalah subtotal tanpa sumber berakun. Jadikan saldo berakun atau pastikan sumber berakunnya ada.
- **Wajib:** CEK_BIAYA_KOHORT, CEK_BIAYA_FLOK, dan CEK_BIAYA_KELOMPOK yang identitas diganti pembanding nyata.
- **Sebaiknya:**
  - ADJ_LEPAS pada nilai wajar saat panen.
  - BIAYA_PLASMA masuk biaya persediaan hasil.
  - CULL dengan hasil jual afkir lewat IF_PDPT_SAMPINGAN.
  - FCR sebagai baris engine.
  - Tanaman menghasilkan lewat IF_ASET_TETAP_LAIN bila dipakai sub-industri tanaman.

Kegagalan validator saat ini di paketmu:
- PRD-06 GAGAL L2.E4.NW: subtotal Aset biologis – nilai wajar tanpa sumber berakun
- PRD-07 GAGAL L2.E4.NW: subtotal Aset biologis – nilai wajar tanpa sumber berakun

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R4.zip` dan laporan.
