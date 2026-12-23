"""Uji ubah asumsi workbook PRD-45 3 bulan (data REKAAN). Butuh p45x.xlsx dan p45x.json (lihat uji_prd45.sh)."""
import sys, ubah_umum
K = 'L3.PRD45.'
UT, RD = 'p=produk kualitas utama', 'p=produk blending kualitas rendah'
SPOT = 'c=pembeli spot'
KASUS = {
 'harga acuan Feb 950 rb, kualitas jual utama 5.000, penyesuaian spot utama 5%':
     [(K+'HARGA_ACUAN', '', 2, 950000), (K+'KUALITAS_JUAL', UT, None, 5000), (K+'PREMI_KANAL', UT + '|' + SPOT, None, .05)],
 'rasio kupas Mar 9, tarif OB 36 rb/bcm, eskalasi BBM Jan 5%, tarif gali 25 rb, resep jasa rendah 1,02':
     [(K+'STRIP_RATIO', '', 3, 9), (K+'TARIF_OB', '', None, 36000), (K+'ESKALASI_BBM', '', 1, .05), (K+'TARIF_GALI', '', None, 25000), (K+'RESEP_JASA', RD, None, 1.02)],
 'tarif royalti 10%, hari bayar royalti 45, kuota RKAB 20.000 t (cek kuota menyala)':
     [(K+'TARIF_ROYALTI', '', None, .10), (K+'HARI_BAYAR_ROYALTI', '', None, 45), (K+'KUOTA_RKAB', '', None, 20000)],
 'jam crushing utama 0,01 per ton (shift tambahan juga Januari), henti crushing Jan 30%, kapasitas normal 95%':
     [(K+'JAM_CRUSH', UT, None, .01), (K+'HENTI_CRUSH', '', 1, .3), (K+'KAP_NORMAL_L3', '', None, .95)],
 'estimasi penutupan 60 M, akresi 1%/bulan, pencairan Mar 2 M, pengembangan Feb 5 M, cadangan Mar 3 jt t':
     [(K+'ESTIMASI_TUTUP', '', None, 60000000000), (K+'TARIF_AKRESI', '', None, .01), (K+'REALISASI_RECL', '', 3, 2000000000),
      (K+'CAPEX_TAMBANG', '', 2, 5000000000), (K+'CADANGAN_TON', '', 3, 3000000)],
 'rendemen gali rendah 88%, low grade rendah 8%, rendemen crushing utama 90%, fines utama 5%, harga low grade 400 rb':
     [(K+'REND_GALI', RD, None, .88), (K+'KOEF_LOWGRADE', RD, None, .08), (K+'REND_CRUSH', UT, None, .9), (K+'KOEF_FINES', UT, None, .05),
      ('L2.E3.HARGA_IKUTAN', 'b=low grade dan fines terjual', None, 400000)],
 'solar utama 1,5 l/t, harga solar Feb 16.000, tarif angkut 120 rb, angkut rendah 1,05, stok pelabuhan utama 20 hari, susut opname rendah 1%':
     [(K+'SOLAR_CRUSH', UT, None, 1.5), (K+'HARGA_SOLAR', '', 2, 16000), (K+'TARIF_ANGKUT', '', None, 120000), (K+'ANGKUT_TON', RD, None, 1.05),
      (K+'HARI_STOK_JADI', UT, None, 20), (K+'SUSUT_OPNAME', RD, None, .01)],
 'target jual kontrak utama Mar 22.000 t, rendemen angkut utama 98%, jam orang crushing 0,02, henti gali Feb 40%':
     [(K+'TARGET_JUAL', UT + '|c=kontrak pembeli utama', 3, 22000), (K+'REND_HAUL', UT, None, .98),
      (K+'JAM_ORANG_TAHAP', UT + '|s=crushing screening dan blending', None, .02), (K+'HENTI_GALI', '', 2, .4)],
 'volume +5%, harga -10%, tarif pemeliharaan mesin per jam mesin 600 rb': [('L1.17.SKEN_VOL', '', None, .05), ('L1.17.SKEN_HARGA', '', None, -.1),
                                                                         ('L2.E3.POOL_PEML_MESIN_TARIF', '', None, 600000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-45/paket', '/home/claude/backtest/PRD-45/masukan', 'p45x.xlsx', 'p45x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p45v') else 1)
