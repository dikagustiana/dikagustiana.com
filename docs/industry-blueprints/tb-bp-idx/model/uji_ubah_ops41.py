"""Uji ubah asumsi workbook OPS-41 3 bulan. Butuh o41x.xlsx dan o41x.json (lihat uji_ops41.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS41.', 'L2.E6.'
KASUS = {
 'jumlah unit: beli mobil Mar 6 dan minibus Feb 5, harga beli minibus 420 jt, umur ekonomis mobil 48 bulan':
  [(K+'PEMBELIAN_UNIT', 'v=mobil penumpang', 3, 6), (K+'PEMBELIAN_UNIT', 'v=minibus dan van', 2, 5), (K+'HARGA_BELI_UNIT', 'v=minibus dan van', None, 420e6),
   (K+'UMUR_EKONOMIS', 'v=mobil penumpang', None, 48)],
 'utilisasi dan hari sewa: cadangan mobil 8%, jeda sewa harian 3 hari, durasi sewa dengan sopir 0,75 bulan, porsi minibus shuttle 30%, hari servis bus 3, libur operasi minibus 2, kapasitas normal 80%':
  [(K+'CADANGAN_PCT', 'v=mobil penumpang', None, .08), (K+'HARI_JEDA', 'c=sewa harian', None, 3), (K+'DURASI_KONTRAK', 'c=sewa dengan sopir', None, .75),
   (K+'PORSI_UNIT', 'v=minibus dan van|c=shuttle karyawan', None, .3), (K+'HARI_SERVIS', 'v=bus pariwisata', None, 3), (K+'HARI_LIBUR_OPERASI', 'v=minibus dan van', None, 2),
   (E+'KAP_NORMAL', '', None, .8)],
 'tarif sewa: bulanan mobil kontrak 10,5 jt, harian bus dengan sopir 3,2 jt, tambahan minibus 60 rb, potongan mobil kontrak 5%, klaim minibus shuttle 2%, skenario harga +5%':
  [(K+'TARIF_BULAN', 'v=mobil penumpang|c=kontrak korporat', None, 10.5e6), (K+'TARIF_HARI', 'v=bus pariwisata|c=sewa dengan sopir', None, 3.2e6),
   (E+'TAMBAHAN_UNIT', 'v=minibus dan van|c=sewa dengan sopir', None, 60000), (E+'DISKON_PCT', 'v=mobil penumpang|c=kontrak korporat', None, .05),
   (E+'KLAIM_PCT', 'v=minibus dan van|c=shuttle karyawan', None, .02), ('L1.17.SKEN_HARGA', '', None, .05)],
 'pemeliharaan dan kerusakan: servis bus 1,2 jt per unit, servis mobil 250 per km, kerusakan minibus Feb 30 jt, klaim pulih bus 60%, hari klaim 40, perawatan besar bus Feb 150 jt interval 18':
  [(K+'SERVIS_UNIT_BULAN', 'v=bus pariwisata', None, 1.2e6), (E+'SERVIS_KM', 'v=mobil penumpang', None, 250), (K+'KERUSAKAN', 'v=minibus dan van', 2, 30e6),
   (K+'KLAIM_PULIH_L3', 'v=bus pariwisata', None, .6), (K+'HARI_KLAIM_L3', '', None, 40), (E+'DOCKING_BAYAR', 'v=bus pariwisata', 2, 150e6), (E+'INTERVAL_DOCKING', 'v=bus pariwisata', None, 18)],
 'tarif pool: bengkel 3 rb per unit-hari siap, utilitas Mar 2,5 rb, dasar utilitas 30 jt, porsi variabel pemeliharaan 50%, energi +10%':
  [(E+'POOL_BENGKEL_TARIF', '', 1, 3000), (E+'POOL_UTILITAS_TARIF', '', 3, 2500), (E+'POOL_UTILITAS_DASAR', '', None, 30e6), (E+'POOL_VAR_PCT', 'g=pemeliharaan pool', None, .5),
   ('L1.17.SKEN_ENERGI', '', None, .1)],
 'pelepasan unit: umur lepas mobil 48, km lepas bus 500 rb, km per bulan minibus 5 rb, unit kelolaan mobil dilepas Mar 3, harga jual mobil 150 jt, sisa umur mobil 30':
  [(K+'UMUR_LEPAS', 'v=mobil penumpang', None, 48), (K+'KM_LEPAS', 'v=bus pariwisata', None, 500000), (K+'KM_ODO_BULAN', 'v=minibus dan van', None, 5000),
   (E+'UNIT_LEPAS_KELOLA', 'v=mobil penumpang', 3, 3), (K+'HARGA_JUAL_LEPAS', 'v=mobil penumpang', None, 150e6), (E+'UNIT_SISA_UMUR', 'v=mobil penumpang', None, 30)],
 'upah: gaji pokok awak 4,6 jt, tarif jam harian 25 rb, premi minibus dengan sopir 90 rb, jam orang bus shuttle 3, sopir per unit bus 1,5, upah +5%':
  [('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 4.6e6), ('L1.9.TARIF_JAM_HARIAN', '', None, 25000), (E+'PREMI_LAYANAN', 'v=minibus dan van|c=sewa dengan sopir', None, 90000),
   (E+'JAM_ORANG_LAYANAN', 'v=bus pariwisata|c=shuttle karyawan', None, 3), (K+'SOPIR_PER_UNIT', 'v=bus pariwisata', None, 1.5), ('L1.17.SKEN_UPAH', '', None, .05)],
 'input operasi: harga BBM Feb 11 rb, liter per km bus 0,3, selisih pakai BBM 5%, hari stok ban 20, km minibus shuttle 140, km kosong bus 20%, bahan +5%':
  [(K+'HARGA_BBM', '', 2, 11000), (K+'LITER_PER_KM', 'v=bus pariwisata', None, .3), (E+'SELISIH_PAKAI', 'm=bahan bakar', None, .05), (E+'DIO_INPUT', 'm=ban', None, 20),
   (K+'KM_PER_HARI', 'v=minibus dan van|c=shuttle karyawan', None, 140), (E+'KOSONG_PCT', 'v=bus pariwisata', None, .2), ('L1.17.SKEN_BAHAN', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-41/paket', '/home/claude/backtest/OPS-41/masukan', 'o41x.xlsx', 'o41x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o41u') else 1)
