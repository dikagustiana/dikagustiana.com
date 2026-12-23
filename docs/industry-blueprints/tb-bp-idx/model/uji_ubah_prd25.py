"""Uji ubah asumsi workbook PRD-25 3 bulan. Butuh p25x.xlsx dan p25x.json (lihat uji_prd25.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD25.', 'L2.E2.'
CR, BB, SB, MK = 'p=produk cair (sampo dan sabun cair)', 'p=deterjen bubuk', 'p=sabun batangan', 'p=maklon private label'
MIX, FIL, PLD, PCK = 's=penimbangan dan mixing bulk', 's=filling dan capping', 's=plodding dan stamping', 's=labeling dan packing'
KASUS = {
 'harga dan kanal: harga cair ritel Feb 24,5 rb, harga maklon Jan 19 rb, potongan ritel 13%, retur bubuk ritel 2%, afal sabun 70% pada 1.000, volume cair ritel Mar 40 rb':
  [(K+'HARGA_DAFTAR', CR + '|c=ritel modern', 2, 24500), (K+'HARGA_DAFTAR', MK + '|c=pemilik merek maklon', 1, 19000), (K+'DISKON_KANAL', 'c=ritel modern', None, .13),
   (K+'RETUR_KANAL', BB + '|c=ritel modern', None, .02), (K+'AFAL_JUAL_PCT', SB, None, .7), (K+'NRV_AFAL', SB, None, 1000), (E+'VOL_JUAL', CR + '|c=ritel modern', 3, 40000)],
 'takaran dan bulk: takaran cair 0,45, overfill cair 3%, rendemen maklon 94%, takaran bubuk 0,6, pewangi cair 0,006, regrind sabun 8%':
  [(K+'TAKARAN_ISI', CR, None, .45), (K+'OVERFILL', CR, None, .03), (K+'RENDEMEN_BULK', MK, None, .94), (K+'TAKARAN_ISI', BB, None, .6),
   (K+'PEWANGI_PCS', CR, None, .006), (K+'REWORK_L3', SB, None, .08)],
 'kemasan: kemasan cair 1,8, label maklon 1,05, pcs per karton sabun 96, karton cair 12, noodle per batang 0,1, selisih pakai label 3%':
  [(K+'KEMASAN_PCS', CR, None, 1.8), (K+'LABEL_PCS', MK, None, 1.05), (K+'PCS_PER_KARTON', SB, None, 96), (K+'PCS_PER_KARTON', CR, None, 12),
   (K+'NOODLE_PCS', SB, None, .1), (K+'SELISIH_PAKAI_STD', 'm=label', None, .03)],
 'lini filling: kapasitas 700 per jam, setup 30 kali 2 jam, henti lain 10%, jam mesin cair 0,002, reject filling bubuk 3%, shift plodding 3':
  [(K+'KAP_JAM_L3', FIL, None, 700), (K+'SETUP_KALI', FIL, None, 30), (K+'SETUP_JAM', FIL, None, 2), (K+'HENTI_LAIN_PCT', FIL, None, .1),
   (K+'JAM_MESIN_STD', CR + '|' + FIL, None, .002), (K+'REJECT_STASIUN', BB + '|' + FIL, None, .03), (K+'SHIFT_L3', PLD, None, 3)],
 'harga bahan dan stok: PO bulk Feb 12,5 rb, potongan lot kemasan 3%, susut noodle 1%, angkut pewangi 5 rb, hari stok bulk 30, hari jadi sabun 30, BDP cair 4, hapus maklon 1%':
  [(K+'HARGA_PO', 'm=bahan baku bulk', 2, 12500), (K+'POTONGAN_LOT', 'm=kemasan primer', None, .03), (K+'SUSUT_TERIMA', 'm=noodle sabun', None, .01),
   (K+'ONGKOS_ANGKUT', 'm=pewangi dan aktif', None, 5000), (K+'HARI_STOK', 'm=bahan baku bulk', None, 30), (K+'HARI_FG', SB, None, 30),
   (K+'HARI_BDP', CR, None, 4), (K+'HAPUS_PCT', MK, None, .01)],
 'upah, energi, overhead: borongan packing 60, jam orang filling maklon 0,015, uap mixing cair 0,4, harga uap 520, utilitas normal 80%, porsi variabel listrik 60%, shift cadangan filling 0, upah +4%':
  [(K+'TARIF_BORONG_L3', PCK, None, 60), (K+'JAM_ORANG_STD', MK + '|' + FIL, None, .015), (K+'ENERGI_STD', CR + '|' + MIX + '|j=uap', None, .4),
   (K+'HARGA_ENERGI_L3', 'j=uap', None, 520), (K+'UTIL_NORMAL', '', None, .8), (K+'POOL_VAR_L3', 'g=listrik pabrik', None, .6), (E+'SHIFT_CADANGAN', FIL, None, 0),
   ('L1.17.SKEN_UPAH', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-25/paket', '/home/claude/backtest/PRD-25/masukan', 'p25x.xlsx', 'p25x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p25u') else 1)
