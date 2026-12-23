"""Uji ubah asumsi workbook OPS-54 3 bulan. Butuh o54x.xlsx dan o54x.json (lihat uji_ops54.sh)."""
import sys, ubah_umum
K, E = 'L3.OPS54.', 'L2.E8.'
SK, IN = 'p=survei kargo', 'p=inspeksi teknis dan riksa uji keselamatan kerja'
NDT, SER = 'p=pengujian tanpa rusak', 'p=sertifikasi sistem'
KK, SJ = 'c=kontrak kerangka', 'c=penugasan sekali jalan'
LAP, PEN = 'r=inspektur lapangan', 'r=penyusun laporan dan reviewer'
KASUS = {
 'penugasan dan jam orang: survei kontrak Feb 90, ditolak survei sekali jalan Mar 8, hari per penugasan pengujian 4, tanpa tagihan Jan 10, jam lapangan sertifikasi 9, penyusunan pengujian 10':
  [(K+'PENUGASAN', SK + '|' + KK, 2, 90), (K+'PENUGASAN_TOLAK', SK + '|' + SJ, 3, 8), (K+'HARI_PER_PENUGASAN', NDT, None, 4), (E+'VOL_TAK_TAGIH', NDT + '|' + KK, 1, 10),
   (K+'JAM_LAPANGAN_HARI', SER + '|' + LAP, None, 9), (K+'JAM_PENYUSUNAN', NDT + '|' + PEN, None, 10)],
 'tarif: harian inspeksi kontrak 3,2 jt, tunggu survei sekali jalan 250 rb, jam tunggu tertagih 2, diskon sertifikasi 6%, potongan laporan pengujian 3%, skenario harga +5%':
  [(K+'TARIF_HARI', IN + '|' + KK, None, 3.2e6), (K+'TARIF_TUNGGU_JAM', SK + '|' + SJ, None, 250000), (K+'JAM_TUNGGU_TAGIH', SK, None, 2), (E+'DISKON_PCT', SER + '|' + KK, None, .06),
   (K+'POTONGAN_SLA_L3', NDT + '|' + SJ, None, .03), ('L1.17.SKEN_HARGA', '', None, .05)],
 'utilisasi: porsi peran 65/35, absen inspektur 4 hari, lembur penyusun nol, harian inspektur 4 orang, kapasitas normal 75%, revisi sertifikasi 6 jam, mutu pengujian 6%, perjalanan survei 20%':
  [(E+'PORSI_PERAN', LAP, None, .65), (E+'PORSI_PERAN', PEN, None, .35), (E+'HARI_ABSEN', LAP, None, 4), (E+'JAM_LEMBUR', PEN, None, 0), (E+'HC_HARIAN_R', LAP, None, 4),
   (E+'KAP_NORMAL', '', None, .75), (K+'JAM_REVISI', SER, None, 6), (E+'QC_PCT', NDT, None, .06), (K+'PORSI_PERJALANAN', SK, None, .2)],
 'uang muka kontrak Feb 500 jt dan Mar nol, hari belum tagih sekali jalan 15, hari uang muka dinas 10, dinas survei ditagih 80%, hari utang gaji 5':
  [(E+'UM_KONTRAK_TERIMA', KK, 2, 5e8), (E+'UM_KONTRAK_TERIMA', KK, 3, 0), (E+'HARI_BELUM_TAGIH', SJ, None, 15), (E+'HARI_UM_DINAS', '', None, 10), (K+'DINAS_TAGIH_PCT', SK, None, .8),
   ('L1.9.HARI_BAYAR_GAJI', '', None, 5)],
 'bahan dan alat: bahan pengujian 1,5 per hari, harga Feb 170 rb, selisih pakai 5%, hari stok 20, jam ultrasonik pengujian 8, kalibrator 1 unit, skenario bahan +10%':
  [(K+'BAHAN_HARI', NDT + '|m=bahan habis pakai pengujian', None, 1.5), (E+'HARGA_LOKAL', 'm=bahan habis pakai pengujian', 2, 170000), (E+'SELISIH_PAKAI', 'm=bahan habis pakai pengujian', None, .05),
   (E+'DIO_BAHAN', 'm=bahan habis pakai pengujian', None, 20), (K+'HARI_ALAT', NDT + '|s=alat ultrasonik', None, 8), (E+'UNIT_ALAT', 's=kalibrator', None, 1), ('L1.17.SKEN_BAHAN', '', None, .1)],
 'aset pengembangan: porsi dikapitalisasi Feb 40% dan Mar 10%, masa amortisasi 24 bulan, gaji pokok tidak langsung 6,5 jt':
  [(E+'PORSI_KAPITAL', '', 2, .4), (E+'PORSI_KAPITAL', '', 3, .1), (E+'MASA_AMORT_PENGEMBANGAN', '', None, 24), ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG', None, 6.5e6)],
 'tarif pool: pemeliharaan alat Jan 5 rb per jam alat, kendaraan Mar 2 rb per jam orang, utilitas Mar 4 rb, dasar utilitas 30 jt, variabel kendaraan 70%, luas survei 120, energi +10%':
  [(E+'POOL_PEML_ALAT_TARIF', '', 1, 5000), (E+'POOL_KENDARAAN_TARIF', '', 3, 2000), (E+'POOL_UTIL_OPS_TARIF', '', 3, 4000), (E+'POOL_UTIL_OPS_DASAR', '', None, 30e6),
   (E+'POOL_VAR_PCT', 'g=kendaraan operasional', None, .7), (E+'LUAS_JASA', SK, None, 120), ('L1.17.SKEN_ENERGI', '', None, .1)],
 'upah: gaji pokok langsung 7,5 jt, tarif jam harian 40 rb, jam kerja penyusun 7,5, subkontraktor pengujian naik, biaya dinas survei 600 rb, upah +4%':
  [('L1.9.GAJI_POKOK', 'k=LANGSUNG', None, 7.5e6), ('L1.9.TARIF_JAM_HARIAN', '', None, 40000), (E+'JAM_SHIFT', PEN, None, 7.5), (E+'SUBKON_UNIT', NDT, None, 1.2e6),
   (K+'BIAYA_DINAS_HARI', SK, None, 600000), ('L1.17.SKEN_UPAH', '', None, .04)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/OPS-54/paket', '/home/claude/backtest/OPS-54/masukan', 'o54x.xlsx', 'o54x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='o54u') else 1)
