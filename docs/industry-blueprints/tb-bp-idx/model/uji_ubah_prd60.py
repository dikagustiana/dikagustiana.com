"""Uji ubah asumsi workbook PRD-60 3 bulan. Butuh p60x.xlsx dan p60x.json (lihat uji_prd60.sh). Paket ini tanpa kunci hitung tangan."""
import sys, ubah_umum
K, E = 'L3.PRD60.', 'L2.E7.'
SRL, PTH, MRO = 'r=kontrak produksi serial', 'r=kontrak sistem pertahanan', 'r=kontrak purna jual dan perawatan'
RKY, PRO, UJI = 'i=rekayasa kontrak', 'i=produksi dan integrasi', 'i=uji penerimaan'
BHN, AVI, SCD = 'm=bahan baku dan komponen long-lead', 'm=elektronik dan avionik', 'm=suku cadang dan komponen purna jual'
MSN, FUJ = 's=mesin perkakas dan oven komposit', 's=fasilitas uji'
KASUS = {
 'harga dan denda: terlambat pertahanan Feb 60 hari, denda per hari pertahanan 0,08%, batas denda 4%, harga nominal serial 55 M, skenario harga +2%':
  [(K+'HARI_TERLAMBAT', PTH, 2, 60), (K+'TARIF_DENDA_HARI', PTH, None, .0008), (K+'BATAS_DENDA', PTH, None, .04), (K+'HARGA_NOMINAL', SRL, None, 55e9),
   ('L1.17.SKEN_HARGA', '', None, .02)],
 'progres dan estimasi: kurva produksi serial Mar 12%, rekayasa pertahanan Jan 8%, kelebihan biaya sisa pertahanan 45% (kontrak merugi), overhead anggaran serial 8 M, volume produksi purna jual 14':
  [(K+'KURVA_PENYELESAIAN', SRL + '|' + PRO, 3, .12), (K+'KURVA_PENYELESAIAN', PTH + '|' + RKY, 1, .08), (K+'OVERRUN_KONTRAK', PTH, None, .45),
   (K+'OVERHEAD_ANGGARAN', SRL, None, 8e9), (K+'VOL_ITEM', MRO + '|' + PRO, None, 14)],
 'bahan dan kurs: avionik Feb USD 13.000, kurs Mar 17.000, kurs catat 16.500, selisih pakai bahan baku 6%, hari stok suku cadang 90, usang suku cadang 10%, harga bahan baku Jan 340 jt':
  [(K+'HARGA_USD_M', AVI, 2, 13000), ('L1.1.KURS', '', 3, 17000), (K+'KURS_CATAT', '', None, 16500), (K+'SELISIH_PAKAI_M', BHN, None, .06), (K+'DIO_BAHAN_M', SCD, None, 90),
   (K+'USANG_BAHAN_M', SCD, None, .1), (K+'HARGA_LOKAL_M', BHN, 1, 340e6)],
 'kapasitas dan pool: mesin 3 unit, henti fasilitas uji 25%, sewa mesin 35% tarif 400 rb, kapasitas normal 75%, utilitas lini rakit 80 jt, tarif utilitas Feb 70 rb, energi +10%':
  [(K+'UNIT_ALAT', MSN, None, 3), (K+'HENTI_ALAT', FUJ, None, .25), (K+'PORSI_SEWA_ALAT', MSN, None, .35), (K+'TARIF_SEWA_ALAT', MSN, None, 400000),
   (K+'KAP_NORMAL_PABRIK', '', None, .75), (K+'UTIL_LAP', '', None, 80e6), (E+'POOL_UTIL_LAP_TARIF', '', 2, 70000), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'tagihan: termin purna jual Feb 50%, uang muka purna jual 30%, retensi pertahanan 10%, garansi serial 3%, perbaikan garansi serial Mar 60 jt, serah terima purna jual Feb 2027':
  [(K+'TERMIN_KONTRAK', MRO, 2, .5), (K+'UM_KONTRAK', MRO, None, .3), (K+'RETENSI_KONTRAK', PTH, None, .1), (K+'GARANSI_KONTRAK', SRL, None, .03),
   (K+'BIAYA_PERBAIKAN_GARANSI', SRL, 3, 60e6), (K+'BULAN_SERAH', MRO, None, '2027-02')],
 'pengembangan dan tenaga: kapitalisasi 30%, masa amortisasi 36 bulan, jam orang produksi 450, anggaran jam produksi serial 35 jt, subkon uji pertahanan 50%, karyawan langsung Feb 50, upah +5%':
  [(K+'PORSI_KAPITAL_PENG', '', None, .3), (K+'MASA_AMORT_PENG', '', None, 36), (K+'JAM_ORANG_ITEM', PRO, None, 450), (K+'JAM_ANGGARAN_UNIT', SRL + '|' + PRO, None, 35e6),
   (K+'PORSI_SUBKON_RI', PTH + '|' + UJI, None, .5), ('L1.9.HC_DASAR', 'k=LANGSUNG', 2, 50), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-60/paket', '/home/claude/backtest/PRD-60/masukan', 'p60x.xlsx', 'p60x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p60u') else 1)
