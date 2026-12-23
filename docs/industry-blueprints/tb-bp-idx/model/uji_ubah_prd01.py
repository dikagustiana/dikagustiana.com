"""Uji ubah asumsi workbook PRD-01 3 bulan. Butuh p01x.xlsx dan p01x.json (lihat uji_prd01.sh)."""
import sys, ubah_umum
KASUS = {
 'volume +25%, shift cadangan proses utama 2': [('L1.17.SKEN_VOL', '', None, .25), ('L2.E3.SHIFT_CADANGAN', 's=proses utama', None, 2)],
 'tanpa shift cadangan': [('L2.E3.SHIFT_CADANGAN', 's=proses utama', None, 0), ('L2.E3.SHIFT_CADANGAN', 's=pengeringan', None, 0)],
 'tarif air 6 rb, tarif listrik nol, dasar listrik 30 jt': [('L2.E3.POOL_AIR_TARIF', '', None, 6000), ('L2.E3.POOL_LISTRIK_TARIF', '', None, 0), ('L2.E3.POOL_LISTRIK_DASAR', '', None, 30e6)],
 'harga -10%, bahan +8%, energi +15%, upah +4%': [('L1.17.SKEN_HARGA', '', None, -.1), ('L1.17.SKEN_BAHAN', '', None, .08), ('L1.17.SKEN_ENERGI', '', None, .15), ('L1.17.SKEN_UPAH', '', None, .04)],
 'kadar zat pati 36%, refaksi 7%, harga ampas Feb 700': [('L3.PRD01.KADAR_ZAT', 'p=pati', None, .36), ('L3.PRD01.REFAKSI', '', None, .07), ('L3.PRD01.HARGA_IKUTAN_L3', 'b=ampas dan bungkil', 2, 700)],
 'porsi kelas atas tepung 40%, tanpa proses ulang pati, koefisien ampas pati 30%': [('L3.PRD01.PORSI_GRADE_ATAS', 'p=tepung', None, .4), ('L3.PRD01.PROSES_ULANG', 'p=pati', None, 0), ('L3.PRD01.KOEF_AMPAS', 'p=pati', None, .3)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-01/paket', '/home/claude/backtest/PRD-01/masukan', 'p01x.xlsx', 'p01x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='v') else 1)
