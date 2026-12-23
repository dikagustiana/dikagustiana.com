# KARTU R3: perbaikan engine E3 dan lapis 3 milik K3

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K3, dengan skrip `/home/claude/alat/kuli/bangun_K3.py`.

Sub-industri: PRD-01, PRD-02, PRD-05, PRD-11, PRD-12, PRD-14, PRD-16, PRD-19, PRD-45.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** PRD-45 DEPLESI, AKRESI, PROPERTI_TAMBANG, ESTIMASI_TUTUP, dan PROVISI_AKT.
  - Properti tambang menjadi saldo lewat IF_ASET_TETAP_LAIN dan IF_CAPEX_LAIN; deplesi masuk beban pokok dan IF_PENY_LAIN.
  - Akresi lewat IF_BEBAN_KEUANGAN.
  - Provisi reklamasi menjadi saldo liabilitas lewat IF_LIAB_OPS_LAIN, dengan beban reklamasi per ton.
  - Hapus penjumlahan model + aktual di FSLI_8.
- **Wajib:** royalti bukan bahan. Jadikan beban pokok sebesar tarif × pendapatan (atau harga acuan sesuai spec), tanpa persediaan dan tanpa skenario bahan. Jasa penambangan dan angkutan sebaiknya dibebankan langsung ke biaya produksi.
- **Wajib:** PRD-16 aset kontrak harus berakun dengan lawan pendapatan (pendapatan menurut progres untuk pesanan fabrikasi). Kalau E3 tidak bisa, keluarkan aset kontrak dan tulis sebagai BELUM.
- **Wajib:** neraca massa E3 tautologis karena susut adalah sisa. Tambahkan susut terukur (AKTUAL) dan CEK model lawan terukur.
- **Wajib:** CEK identitas (CEK_PINDAH_BDP, CEK_PERS_HPP, CEK_BIAYA_TRANSFER, CEK_PINDAH, CEK_PDPT, CEK_OVH, CEK_PERS_JADI, CEK_BIAYA_PERS) diganti pembanding nyata. Pembanding GL berupa input Rp MEMO dijadikan AKTUAL berakun.
- **Catatan:** HPP_IKUTAN ikut IF_HPP_VAR.

Kegagalan validator saat ini di paketmu:
- PRD-01 GAGAL L3.PRD01.CEK_PINDAH_BDP: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-05 GAGAL L3.PRD05.CEK_PINDAH_BDP: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-11 GAGAL L3.PRD11.CEK_BIAYA_TRANSFER: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-12 GAGAL L3.PRD12.CEK_BIAYA_TRANSFER: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-14 GAGAL L3.PRD14.CEK_BIAYA_TRANSFER: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-16 GAGAL L3.PRD16.ASET_KONTRAK: subtotal Aset kontrak tanpa sumber berakun
- PRD-16 GAGAL L3.PRD16.FSLI_8: subtotal Aset kontrak (fabrikasi berbas tanpa sumber berakun
- PRD-16 GAGAL L3.PRD16.NILAI_KONTRAK: input Rp MEMO hanya mencapai CEK
- PRD-16 GAGAL L3.PRD16.TERMIN_DITAGIH: input Rp MEMO hanya mencapai CEK
- PRD-16 GAGAL L3.PRD16.ASET_KONTRAK_AKT: input Rp MEMO hanya mencapai CEK
- PRD-16 GAGAL L3.PRD16.CEK_PINDAH: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-16 GAGAL L3.PRD16.CEK_PDPT: CEK tie selalu nol untuk isian acak (identitas)
- PRD-19 GAGAL L3.PRD19.CEK_PINDAH: CEK tautologis (satu sisi adalah definisi sisi lain)
- PRD-19 GAGAL L3.PRD19.CEK_PDPT: CEK tie selalu nol untuk isian acak (identitas)
- PRD-45 GAGAL L3.PRD45.DEPLESI_BULAN: subtotal Beban pokok penjualan – deples tanpa sumber berakun
- PRD-45 GAGAL L3.PRD45.AKRESI_BULAN: subtotal Beban keuangan – akresi provis tanpa sumber berakun
- PRD-45 GAGAL L3.PRD45.PROPERTI_TAMBANG: input Rp MEMO hanya mencapai CEK
- PRD-45 GAGAL L3.PRD45.DEPLESI_BUKU_AKT: input Rp MEMO hanya mencapai CEK
- PRD-45 GAGAL L3.PRD45.ESTIMASI_TUTUP: input Rp MEMO hanya mencapai CEK
- PRD-45 GAGAL L3.PRD45.PROVISI_AKT: input Rp MEMO hanya mencapai CEK
- PRD-45 GAGAL L3.PRD45.AKRESI_BUKU_AKT: input Rp MEMO hanya mencapai CEK

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R3.zip` dan laporan.
