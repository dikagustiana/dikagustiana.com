"""Uji ubah asumsi workbook PRD-21 3 bulan. Butuh p21x.xlsx dan p21x.json (lihat uji_prd21.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD21.', 'L2.E2.'
ATS, BWH, CMT, KJ = 'p=garmen FOB atasan', 'p=garmen FOB bawahan', 'p=garmen CMT', 'p=kain jadi'
KASUS = {
 'harga dan klaim: FOB atasan 78 rb, ongkos CMT 26 rb, konsumsi CMT 1,36 m, harga kain pembeli 32 rb, potongan ritel 15%, retur bawahan ritel 5%':
  [(K+'HARGA_FOB_CMT', ATS + '|c=pembeli merek FOB', None, 78000), (K+'HARGA_FOB_CMT', CMT + '|c=pembeli CMT', None, 26000), (K+'KONSUMSI_CMT', CMT, None, 1.36),
   (K+'HARGA_KAIN_PEMBELI', CMT, None, 32000), (K+'DISKON_KANAL', 'c=ritel dan daring', None, .15), (K+'RETUR_KANAL', BWH + '|c=ritel dan daring', None, .05)],
 'jahit: SAM atasan 0,25 jam, efisiensi bawahan 55%, setup jahit 40 kali, jam mesin bawahan di jahit 0,03, shift cadangan 2, biaya shift 200 jt':
  [(K+'SAM_JAM', ATS, None, .25), (K+'EFISIENSI_LINI', BWH, None, .55), (K+'SETUP_KALI', 's=jahit', None, 40), (K+'JAM_MESIN_STD', BWH + '|s=jahit', None, .03),
   (E+'SHIFT_CADANGAN', 's=jahit', None, 2), (E+'BIAYA_SHIFT_DASAR', 's=jahit', None, 2e8)],
 'resep: pola atasan 1,10 m, marker bawahan 82%, aksesori bawahan 11, karton atasan 50 pcs, kimia bawahan 0,07 kg, celup ulang kain 10%, benang 0,17 kg/m':
  [(K+'METER_PCS_STD', ATS, None, 1.10), (K+'MARKER_EFF', BWH, None, .82), (K+'AKSESORI_PCS', BWH, None, 11), (K+'PCS_PER_KARTON', ATS, None, 50),
   (K+'KIMIA_UNIT', BWH, None, .07), (K+'ULANG_CELUP_PCT', KJ, None, .10), (K+'BENANG_METER', KJ, None, .17)],
 'harga bahan: PO kain utama Feb 28 rb, susut terima benang 1%, potongan lot aksesori 5%, angkut kimia 800, selisih pakai kain 3%, volume +8%':
  [(K+'HARGA_PO', 'm=kain utama', 2, 28000), (K+'SUSUT_TERIMA', 'm=benang', None, .01), (K+'POTONGAN_LOT', 'm=aksesori', None, .05), (K+'ONGKOS_ANGKUT', 'm=zat warna dan kimia', None, 800),
   (K+'SELISIH_PAKAI_STD', 'm=kain utama', None, .03), ('L1.17.SKEN_VOL', '', None, .08)],
 'reject dan afal: reject jahit atasan 4%, reject celup 5%, rework bawahan 50%, afal kain terjual 80% pada 7.000, utilisasi normal 92%':
  [(K+'REJECT_STASIUN', ATS + '|s=jahit', None, .04), (K+'REJECT_STASIUN', KJ + '|s=celup kain', None, .05), (K+'REWORK_L3', BWH, None, .5),
   (K+'AFAL_JUAL_PCT', KJ, None, .8), (K+'NRV_AFAL', KJ, None, 7000), (K+'UTIL_NORMAL', '', None, .92)],
 'energi, upah, dan stok: uap 520/kg, uap celup 4,5 kg/m, borongan kemas 260, jam orang rajut 0,05, porsi variabel listrik 70%, hari stok kain 30, hari jadi atasan 15, upah +5%':
  [(K+'HARGA_ENERGI_L3', 'j=uap', None, 520), (K+'ENERGI_STD', KJ + '|s=celup kain|j=uap', None, 4.5), (K+'TARIF_BORONG_L3', 's=uji dan kemas', None, 260),
   (K+'JAM_ORANG_LAIN', KJ + '|s=tenun atau rajut', None, .05), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .7), (K+'HARI_STOK', 'm=kain utama', None, 30),
   (K+'HARI_FG', ATS, None, 15), ('L1.17.SKEN_UPAH', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-21/paket', '/home/claude/backtest/PRD-21/masukan', 'p21x.xlsx', 'p21x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p21u') else 1)
