"""Uji ubah asumsi workbook PRD-02 3 bulan (data REKAAN). Butuh p02x.xlsx dan p02x.json (lihat uji_prd02.sh)."""
import sys, ubah_umum
D, I, S = 'daging olahan beku', 'ikan olahan beku', 'siap saji beku'
KASUS = {
 'glazing 8%, harga protein Feb 37 rb, takaran protein +2%': [('L3.PRD02.GLAZING', '', None, .08), ('L3.PRD02.HARGA_PROTEIN', '', 2, 37000),
                                                             ('L3.PRD02.SELISIH_TAKARAN', 'm=protein bahan baku', None, .02)],
 'drip daging 7%, susut masak ikan 11%, reject kemas siap saji 6%': [('L3.PRD02.DRIP', 'p=' + D, None, .07), ('L3.PRD02.LOSS_MASAK', 'p=' + I, None, .11),
                                                                     ('L3.PRD02.REJECT_KEMAS', 'p=' + S, None, .06)],
 'berat pak daging 250 g, karton per pak ikan 1/12, pengisi siap saji 45%': [('L3.PRD02.BERAT_PAK', 'p=' + D, None, 250), ('L3.PRD02.KARTON_PAK', 'p=' + I, None, 1 / 12),
                                                                             ('L3.PRD02.PORSI_PENGISI', 'p=' + S, None, .45)],
 'jam freezer daging +40%, tanpa shift cadangan masak, utilisasi normal 95%': [('L3.PRD02.JAM_BEKU', 'p=' + D, None, .0072 * 1.4), ('L2.E3.SHIFT_CADANGAN', 's=pemasakan', None, 0),
                                                                               ('L3.PRD02.KAP_NORMAL_L3', '', None, .95)],
 'hari stok jadi daging 25, kedaluwarsa ikan 3%, harga turun kelas Mar 20 rb': [('L3.PRD02.HARI_STOK_JADI', 'p=' + D, None, 25), ('L3.PRD02.KEDALUWARSA', 'p=' + I, None, .03),
                                                                                ('L3.PRD02.HARGA_IKUTAN_L3', 'b=produk turun kelas', 3, 20000)],
 'gas masak 10 rb/m3, listrik beku siap saji 0,45 kWh, henti pembekuan 15%': [('L3.PRD02.HARGA_ENERGI_L3', 'j=gas', None, 10000), ('L3.PRD02.LISTRIK_BEKU', 'p=' + S, None, .45),
                                                                               ('L3.PRD02.HENTI_TAHAP', 's=pembekuan', None, .15)],
 'volume +20%, harga -5%, tarif listrik per jam mesin 30 rb': [('L1.17.SKEN_VOL', '', None, .2), ('L1.17.SKEN_HARGA', '', None, -.05), ('L2.E3.POOL_LISTRIK_TARIF', '', None, 30000)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-02/paket', '/home/claude/backtest/PRD-02/masukan', 'p02x.xlsx', 'p02x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p02v') else 1)
