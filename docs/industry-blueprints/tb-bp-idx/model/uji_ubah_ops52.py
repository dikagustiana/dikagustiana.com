"""Uji ubah asumsi workbook OPS-52 3 bulan. Butuh o52x.xlsx dan o52x.json (lihat uji_ops52.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS52.', 'L2.E8.'
SP, KB, PG, AD, PR, PM = 'p=satpam', 'p=petugas kebersihan', 'p=pengemudi', 'p=tenaga administrasi', 'p=tenaga produksi dan gudang', 'p=promotor penjualan'
MF, KT, RT, KU = 'c=klien manufaktur', 'c=klien perkantoran', 'c=klien ritel', 'c=klien jasa keuangan'
TT = 'r=tenaga penempatan tetap'
POSK, KEND = 's=peralatan pos dan komunikasi', 's=kendaraan antar-jemput dan patroli'
SRG = 'm=seragam dan perlengkapan'
KASUS = {
 'posisi: satpam perkantoran Feb 45, promotor ritel Mar 30, pengemudi manufaktur dari Jan 10, kosong kebersihan perkantoran Jan 60, kosong promotor ritel Feb 40':
  [(K+'POS_KONTRAK', SP + '|' + KT, 2, 45), (K+'POS_KONTRAK', PM + '|' + RT, 3, 30), (K+'POS_KONTRAK', PG + '|' + MF, 1, 10),
   (K+'POSISI_KOSONG_HARI', KB + '|' + KT, 1, 60), (K+'POSISI_KOSONG_HARI', PM + '|' + RT, 2, 40)],
 'tarif: biaya satpam manufaktur 7,3 jt, markup promotor ritel 20%, eskalasi ritel Feb 4%, eskalasi perkantoran Feb batal, SLA administrasi keuangan dari Jan 3%, skenario harga +3%':
  [(K+'BIAYA_ORANG', SP + '|' + MF, None, 7300000), (K+'MARKUP_FEE', PM + '|' + RT, None, .2), (K+'ESKALASI_TARIF', RT, 2, .04),
   (K+'ESKALASI_TARIF', KT, 2, 0), (K+'POTONGAN_SLA_PCT', AD + '|' + KU, 1, .03), ('L1.17.SKEN_HARGA', '', None, .03)],
 'jam: shift pengemudi 8 jam, shift satpam Feb 25, porsi pengganti kebersihan 15%, satpam 5%, absen tenaga tetap 2 hari':
  [(K+'JAM_PER_SHIFT', PG, None, 8), (K+'SHIFT_PER_BULAN', SP, 2, 25), (K+'PORSI_PENGGANTI', KB, None, .15), (K+'PORSI_PENGGANTI', SP, None, .05),
   (E+'HARI_ABSEN', TT, None, 2)],
 'rekrutmen: kandidat satpam Mar 90, biaya per kandidat kebersihan 150 rb, keluar produksi Jan 10, tambahan satpam Mar 15, seragam promotor 4 set, harga seragam Feb 380 rb':
  [(K+'KANDIDAT_DIPROSES', SP, 3, 90), (K+'BIAYA_PER_KANDIDAT', KB, None, 150000), (K+'KELUAR_ORANG', PR, 1, 10), (K+'PENAMBAHAN_ORANG', SP, 3, 15),
   (K+'SET_SERAGAM_ORANG', PM, None, 4), (E+'HARGA_LOKAL', SRG, 2, 380000)],
 'lembur dan alat: lembur dibayar Jan 2.000 jam, tertagih Feb 1.300 jam, alat pos satpam 200 jam, kendaraan produksi 10 jam, unit alat pos 60, tarif kendaraan dari Jan 200':
  [(K+'JAM_LEMBUR_DIBAYAR', TT, 1, 2000), (K+'JAM_LEMBUR_TERTAGIH', TT, 2, 1300), (K+'JAM_ALAT_PENEMPATAN', SP + '|' + POSK, None, 200),
   (K+'JAM_ALAT_PENEMPATAN', PR + '|' + KEND, None, 10), (E+'UNIT_ALAT', POSK, None, 60), (E+'POOL_KENDARAAN_TARIF', '', 1, 200)],
 'engine dan umum: tenaga tetap Feb 500, gaji pokok langsung 4,4 jt, tarif jam harian 32 rb, kapasitas normal 85%, hari belum tagih keuangan 10, DSO ritel 75':
  [('L1.9.HC_DASAR', 'k=LANGSUNG', 2, 500), ('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 4400000), ('L1.9.TARIF_JAM_HARIAN', '', None, 32000),
   (E+'KAP_NORMAL', '', None, .85), (E+'HARI_BELUM_TAGIH', KU, None, 10), ('L1.14.DSO', RT, 1, 75)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-52/paket', '/home/claude/backtest/OPS-52/masukan', 'o52x.xlsx', 'o52x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o52u') else 1)
