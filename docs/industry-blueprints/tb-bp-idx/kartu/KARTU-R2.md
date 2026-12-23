# KARTU R2: perbaikan engine — dan lapis 3 milik K2

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K2, dengan skrip `/home/claude/alat/kuli/bangun_K2.py`.

Sub-industri: PRD-17, PRD-18, PRD-21, PRD-22, PRD-23, PRD-24, PRD-25, PRD-26.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** pembanding GL (PDPT_GL, OVH_GL, GL_MUTASI_JADI, BIAYA_JOB_DIKIRIM, BIAYA_PESANAN_SERAH, PENY_CETAKAN_REGISTER, dan sejenisnya) dijadikan AKTUAL berakun sesuai akun yang dicerminkan (ARUS atau SALDO).
- **Wajib:** CEK `tie` yang identitas diganti pembanding nyata.
- **Sebaiknya:** jasa luar (subkon, sterilisasi) jangan lewat persediaan bahan. Kalau E2 tidak punya jalur lain, tulis sebagai kandidat naik lapis dan biarkan seperti sekarang dengan catatan.

Kegagalan validator saat ini di paketmu:
- PRD-17 GAGAL L3.PRD17.NILAI_CETAKAN: input Rp MEMO hanya mencapai CEK
- PRD-17 GAGAL L3.PRD17.PENY_CETAKAN_REGISTER: input Rp MEMO hanya mencapai CEK
- PRD-17 GAGAL L3.PRD17.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-17 GAGAL L3.PRD17.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-17 GAGAL L3.PRD17.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-18 GAGAL L3.PRD18.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-18 GAGAL L3.PRD18.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-18 GAGAL L3.PRD18.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-21 GAGAL L3.PRD21.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-21 GAGAL L3.PRD21.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-21 GAGAL L3.PRD21.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-22 GAGAL L3.PRD22.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-22 GAGAL L3.PRD22.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-22 GAGAL L3.PRD22.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-23 GAGAL L3.PRD23.BIAYA_PESANAN_SERAH: input Rp MEMO hanya mencapai CEK
- PRD-23 GAGAL L3.PRD23.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-23 GAGAL L3.PRD23.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-23 GAGAL L3.PRD23.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-24 GAGAL L3.PRD24.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-24 GAGAL L3.PRD24.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-24 GAGAL L3.PRD24.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-25 GAGAL L3.PRD25.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-25 GAGAL L3.PRD25.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-25 GAGAL L3.PRD25.OVH_GL: input Rp MEMO hanya mencapai CEK
- PRD-26 GAGAL L3.PRD26.BIAYA_JOB_DIKIRIM: input Rp MEMO hanya mencapai CEK
- PRD-26 GAGAL L3.PRD26.GL_MUTASI_JADI: input Rp MEMO hanya mencapai CEK
- PRD-26 GAGAL L3.PRD26.PDPT_GL: input Rp MEMO hanya mencapai CEK
- PRD-26 GAGAL L3.PRD26.OVH_GL: input Rp MEMO hanya mencapai CEK

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R2.zip` dan laporan.
