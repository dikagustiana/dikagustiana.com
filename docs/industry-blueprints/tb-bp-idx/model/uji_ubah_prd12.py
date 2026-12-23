"""Uji ubah asumsi workbook PRD-12 3 bulan (data REKAAN). Butuh p12x.xlsx dan p12x.json (lihat uji_prd12.sh)."""
import sys, ubah_umum
K = 'L3.PRD12.'
PT, MK, JG, KC = 'p=produk pati', 'p=produk minyak kasar', 'p=produk jagung olahan', 'p=produk kacang olahan'
KASUS = {
 'kadar pati 36%, zat tersisa di ampas pati 15%, porsi ampas pati 35%': [(K+'KADAR_UTAMA', PT, None, .36), (K+'SISA_AMPAS', PT, None, .15), (K+'KOEF_AMPAS', PT, None, .35)],
 'rafaksi 8%, harga bahan segar Feb 2.900, harga kemasan 7.500': [(K+'RAFAKSI', '', None, .08), (K+'HARGA_BAHAN_L3', '', 2, 2900), (K+'HARGA_KEMASAN', '', None, 7500)],
 'susut air jagung 18%, bahan bakar pengering pati 0,30 kg, harga bahan bakar 1.500': [(K+'SUSUT_AIR', JG, None, .18), (K+'BBM_KERING', PT, None, .30),
                                                                                       (K+'HARGA_ENERGI_L3', 'j=bahan bakar pengering', None, 1500)],
 'isi jeriken minyak 18 kg, sak rusak kacang 3%, grade utama kacang 88% dan grade bawah 10%': [(K+'ISI_SAK', MK, None, 18), (K+'SAK_RUSAK', KC, None, .03),
                                                                                              (K+'PORSI_GRADE_UTAMA', KC, None, .88), (K+'KOEF_GRADE_BAWAH', KC, None, .10)],
 'jam pengepresan minyak +30%, tanpa shift cadangan ekstraksi, utilisasi normal 95%': [(K+'JAM_EKSTRAKSI', MK, None, .0028 * 1.3), ('L2.E3.SHIFT_CADANGAN', 's=ekstraksi atau pengepresan', None, 0),
                                                                                      (K+'KAP_NORMAL_L3', '', None, .95)],
 'hari stok jadi pati 20, susut opname kacang 3%, harga bungkil Mar 2.500': [(K+'HARI_STOK_JADI', PT, None, 20), (K+'SUSUT_OPNAME', KC, None, .03),
                                                                             (K+'HARGA_IKUTAN_L3', 'b=bungkil', 3, 2500)],
 'bungkil minyak 38%, kulit kacang 25%, henti pengeringan 15%, jam orang persiapan pati 0,002': [(K+'KOEF_BUNGKIL', MK, None, .38), (K+'KOEF_KULIT', KC, None, .25),
                                                                                                 (K+'HENTI_TAHAP', 's=pengeringan', None, .15),
                                                                                                 (K+'JAM_ORANG_TAHAP', PT + '|s=persiapan bahan', None, .002)],
 'volume +20%, harga -5%, tarif air per jam mesin 6.000': [('L1.17.SKEN_VOL', '', None, .2), ('L1.17.SKEN_HARGA', '', None, -.05), ('L2.E3.POOL_AIR_TARIF', '', None, 6000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-12/paket', '/home/claude/backtest/PRD-12/masukan', 'p12x.xlsx', 'p12x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p12v') else 1)
