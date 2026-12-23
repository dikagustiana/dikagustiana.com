"""Uji ubah asumsi workbook PRD-65 3 bulan (data REKAAN). Butuh p65x.xlsx dan p65x.json (lihat uji_prd65.sh)."""
import sys, ubah_umum
K = 'L3.PRD65.'
BIR, ANG, SPI = 'p=bir dan malt', 'p=anggur', 'p=spirit dan minuman campuran'
KASUS = {
 'cukai: tarif spirit 160 rb/l, bir 80% lunas keluar, pita rusak anggur 1%, hari pita spirit 45':
     [(K+'TARIF_LITER', SPI, None, 160000), (K+'PORSI_LUNAS_KELUAR', BIR, None, .8), (K+'PITA_RUSAK', ANG, None, .01), (K+'HARI_PITA', SPI, None, 45)],
 'penundaan: tunda bir 50%, hari tunda anggur 90, jaminan bank 2%/th, refund bir nol':
     [(K+'TUNDA_PCT', BIR, None, .5), (K+'HARI_TUNDA', ANG, None, 90), (K+'JAMINAN_PCT', '', None, .02), (K+'REFUND_PCT', BIR, None, 0)],
 'NRV: anggur Maret 45 rb, spirit 110 rb (cadangan spirit), afkir anggur 1%':
     [(K+'NRV_BOTOL', ANG, 3, 45000), (K+'NRV_BOTOL', SPI, 1, 110000), (K+'AFKIR_PCT', ANG, None, .01)],
 'kemasan: botol kembali 70%, hilang 6%, putaran krat 40, jaminan keg 1,2 jt, beli botol Feb 40 rb, keg 0,001 per botol':
     [(K+'KEMBALI_PCT', 'q=botol beredar', None, .7), (K+'HILANG_PCT', 'q=botol beredar', None, .06), (K+'PUTARAN', 'q=krat', None, 40),
      (K+'JAMINAN_UNIT', 'q=keg', None, 1200000), (K+'BELI_KEMASAN', 'q=botol beredar', 2, 40000), (K+'KEMASAN_PER_BOTOL', 'q=keg', None, .001)],
 'resep dan yield: yield bir 5,5 l/kg, malt bir 90%, fermentasi spirit 80%, penguapan anggur 4%, ampas bir 8%, harga CO2 400':
     [(K+'YIELD_ALKOHOL', BIR, None, 5.5), (K+'KOMPOSISI_MALT', BIR, None, .9), (K+'REND_FERMENTASI', SPI, None, .8), (K+'SUSUT_PENGUAPAN', ANG, None, .04),
      (K+'KOEF_AMPAS', BIR, None, .08), (K+'HARGA_CO2', '', None, 400)],
 'impor: malt USD 0,95, kurs Feb 17.000, bea ragi 15%, harga buah Maret 14 rb, selisih pakai buah 4%':
     [(K+'HARGA_IMPOR', 'm=malt dan biji-bijian', None, .95), ('L1.1.KURS', '', 2, 17000), (K+'BEA_ANGKUT', 'm=ragi dan bahan pembantu', None, .15),
      (K+'HARGA_BAHAN_LOKAL', 'm=buah dan anggur', 3, 14000), (K+'SELISIH_BAHAN', 'm=buah dan anggur', None, .04)],
 'stok dan kapasitas: matang spirit 60 hari, stok jadi bir 20 hari, jam shift pembotolan 9, kapasitas normal 90%, henti fermentasi 10%':
     [(K+'HARI_MATANG', SPI, None, 60), (K+'HARI_JADI', BIR, None, 20), (K+'JAM_SHIFT_ST', 's=pembotolan dan pita', None, 9), (K+'KAP_NORMAL_PABRIK', '', None, .9),
      (K+'HENTI_ST', 's=fermentasi dan distilasi', None, .1)],
 'penjualan: volume bir distributor Maret 200 rb, harga anggur pengecer Feb 70 rb, diskon distributor 5%, uap spirit 4 kg, volume +10%':
     [(K+'VOL_BOTOL', BIR + '|c=distributor berizin', 3, 200000), (K+'HARGA_BOTOL', ANG + '|c=pengecer berizin', 2, 70000), (K+'DISKON_KANAL', 'c=distributor berizin', None, .05),
      (K+'ENERGI_BOTOL_UAP', SPI + '|s=fermentasi dan distilasi', None, 4), ('L1.17.SKEN_VOL', '', None, .1)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-65/paket', '/home/claude/backtest/PRD-65/masukan', 'p65x.xlsx', 'p65x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p65v') else 1)
