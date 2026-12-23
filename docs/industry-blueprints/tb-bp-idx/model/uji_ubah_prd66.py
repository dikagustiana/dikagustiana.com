"""Uji ubah asumsi workbook PRD-66 3 bulan. Butuh p66x.xlsx dan p66x.json (lihat uji_prd66.sh). Sebagian besar kasus menyentuh input lapis khusus."""
import sys, ubah_umum
K, E = 'L3.PRD66.', 'L2.E2.'
KM, KT, PM = 'p=kretek mesin', 'p=kretek lintingan tangan', 'p=rokok putih mesin'
DST, GRS = 'c=distributor wilayah', 'c=grosir dan pengecer besar'
RCK, LNT, KMS = 's=racik dan saus', 's=linting', 's=kemas dan pita'
KASUS = {
 'penjualan: pak kretek mesin distributor Feb 400 rb, harga rokok putih grosir 17,5 rb, diskon grosir 2%, retur kretek tangan distributor 0,6%':
  [(K+'VOL_PAK', KM + '|' + DST, 2, 400000), (K+'HARGA_PAK', PM + '|' + GRS, 1, 17500), (K+'DISKON_KANAL', GRS, None, .02), (K+'RETUR_PAK', KT + '|' + DST, None, .006)],
 'cukai: tarif kretek mesin 800, pajak rokok kretek tangan 12%, lunas keluar rokok putih 50%, pita rusak kretek mesin 0,6%, hari pita kretek tangan 30, '
 'tunda kretek mesin 60%, hari tunda rokok putih 45, jaminan 2%, refund kretek tangan 80%':
  [(K+'TARIF_BATANG', KM, None, 800), (K+'PAJAK_ROKOK_PCT', KT, None, .12), (K+'PORSI_LUNAS_KELUAR', PM, None, .5), (K+'PITA_RUSAK', KM, None, .006),
   (K+'HARI_PITA', KT, None, 30), (K+'TUNDA_PCT', KM, None, .6), (K+'HARI_TUNDA', PM, None, 45), (K+'JAMINAN_PCT', '', None, .02), (K+'REFUND_PCT', KT, None, .8)],
 'PPN hasil tembakau dan NRV: HJE kretek mesin 1.400 per batang, tarif PPN HT rokok putih 10,7%, NRV rokok putih 12 rb, NRV kretek tangan 7 rb, afkir rokok putih 1%':
  [(K+'HJE_BATANG', KM, None, 1400), (K+'TARIF_PPN_HT', PM, None, .107), (K+'NRV_PAK', PM, None, 12000), (K+'NRV_PAK', KT, None, 7000), (K+'AFKIR_PCT', PM, None, .01)],
 'resep dan bahan: gram kretek tangan 1,2, cengkeh kretek mesin 30%, saus rokok putih 0,5 g, susut racik kretek tangan 6%, cacat linting kretek mesin 2%, selisih gram 2%, '
 'harga daun Mar 75 rb, cengkeh 140 rb, hari matang 120, hari cengkeh 90':
  [(K+'GRAM_BATANG', KT, None, 1.2), (K+'PORSI_CENGKEH', KM, None, .3), (K+'SAUS_PAK', PM, None, .0005), (K+'SUSUT_RACIK', KT, None, .06), (K+'REJECT_LINTING', KM, None, .02),
   (K+'SELISIH_GRAM', '', None, .02), (K+'HARGA_DAUN', '', 3, 75000), (K+'HARGA_CENGKEH', '', None, 140000), (K+'HARI_MATANG', '', None, 120), (K+'HARI_CENGKEH', '', None, 90)],
 'kapasitas dan upah: kemas 2.600 pak per jam, henti racik 12%, 50 rb batang per jam, jam mesin kemas kretek mesin 1/2.600, borongan kretek tangan 65 rb per seribu batang, '
 'orang linting 16, utilisasi normal 80%, shift cadangan kemas 2':
  [(K+'KAP_JAM_KEMAS', '', None, 2600), (K+'HENTI_ST', RCK, None, .12), (K+'BATANG_PER_JAM', '', None, 50000), (K+'JAM_MESIN_PAK', KM + '|' + KMS, None, 1 / 2600),
   (K+'TARIF_SATUAN_BORONG', KT, None, 65000), (K+'ORANG_STASIUN', LNT, None, 16), (K+'KAP_NORMAL_PABRIK', '', None, .8), (E+'SHIFT_CADANGAN', KMS, None, 2)],
 'overhead, energi, stok, skenario: listrik pabrik 60 jt, mutu 50 jt, listrik linting kretek mesin 0,03, harga listrik 1.600, hari jadi rokok putih 30, hari BDP kretek tangan 4, volume +5%':
  [(K+'LISTRIK_PABRIK', '', None, 60000000), (K+'MUTU_PABRIK', '', None, 50000000), (K+'ENERGI_PAK', KM + '|' + LNT, None, .03), (K+'HARGA_LISTRIK', '', None, 1600),
   (K+'HARI_JADI', PM, None, 30), (K+'HARI_BDP', KT, None, 4), ('L1.17.SKEN_VOL', '', None, .05)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-66/paket', '/home/claude/backtest/PRD-66/masukan', 'p66x.xlsx', 'p66x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p66u') else 1)
