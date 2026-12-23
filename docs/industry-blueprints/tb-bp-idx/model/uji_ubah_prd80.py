"""Uji ubah asumsi workbook PRD-80 3 bulan (data REKAAN). Butuh p80x.xlsx dan p80x.json (lihat uji_prd80.sh)."""
import sys, ubah_umum
K = 'L3.PRD80.'
RNG, TGH, BRT, UREA, JASA = 'p=produk ringan', 'p=produk tengah', 'p=produk berat', 'p=pupuk urea', 'p=jasa olah umpan pelanggan'
KOM, PEM = 'c=pembeli komersial', 'c=pemerintah penugasan'
UTAMA, BLEND, PUPUK = 's=unit proses utama', 's=blending dan tangki penerima', 's=unit amonia dan urea'
SULFUR = 'b=belerang'
KASUS = {
 'harga dan subsidi: acuan tengah Feb 650 USD, HET urea 1,8 jt, margin subsidi tengah 8%, koreksi verifikasi urea 10%, penyesuaian ringan -3%, diskon berat 3%':
     [(K+'HARGA_ACUAN_USD', TGH, 2, 650), (K+'HET', UREA, 1, 1800000), (K+'MARGIN_SUBSIDI', TGH, None, .08), (K+'KOREKSI_VERIF', UREA, None, .1),
      (K+'PENYESUAIAN_HARGA', RNG, None, -.03), (K+'DISKON_VOLUME', BRT, None, .03)],
 'umpan dan hasil: hasil ringan 33% dan berat 19%, faktor operasi Mar 85%, acuan umpan Feb 600 USD, biaya olah lanjut tengah 500 rb, belerang berat 2%':
     [(K+'HASIL_PCT', RNG, None, .33), (K+'HASIL_PCT', BRT, None, .19), (K+'FAKTOR_OPERASI', '', 3, .85), (K+'ACUAN_UMPAN_USD', '', 2, 600),
      (K+'BIAYA_LANJUT', TGH, None, 500000), (K+'KOEF_IKUT', BRT + '|' + SULFUR, None, .02)],
 'gas ambil-atau-bayar: minimum harian 20.000, 95%, porsi dapat diambil 50%, gas susulan Mar 60.000, harga gas 7,5 USD':
     [(K+'MIN_GAS_HARIAN', '', None, 20000), (K+'MIN_GAS_PCT', '', None, .95), (K+'PORSI_BISA_DIAMBIL', '', None, .5), (K+'PAKAI_SUSULAN', '', 3, 60000),
      (K+'HARGA_GAS_USD', '', None, 7.5)],
 'katalis dan turnaround: katalis Feb 60 M, umur katalis Jan 900 rb ton, turnaround dikapitalisasi 80 M, dihapus 5 M, dibebankan 12 M, sisa bulan Feb 36':
     [(K+'KATALIS_PASANG', '', 2, 60000000000), (K+'KAP_KATALIS', '', 1, 900000), (K+'TA_BIAYA_KAP', '', 2, 80000000000), (K+'TA_HAPUS_SISA', '', 2, 5000000000),
      (K+'TA_BIAYA_BEBAN', '', 2, 12000000000), (K+'SISA_BULAN_TA', '', 2, 36)],
 'waktu henti dan kapasitas: turnaround Feb 14 hari, henti lain unit utama 6%, kapasitas normal 90%, umpan pelanggan Mar 30.000, kapasitas pupuk 45 ton/jam':
     [(K+'HARI_HENTI_TA', '', 2, 14), (K+'HENTI_LAIN', UTAMA, None, .06), (K+'KAP_NORMAL_PROSES', '', None, .9), (K+'TARGET_LAIN', JASA, 3, 30000),
      (K+'KAP_JAM_PROSES', PUPUK, None, 45)],
 'pembongkaran, distribusi, kurs: estimasi 800 M, akresi 0,7%, realisasi Feb 1 M, ongkos distribusi penugasan 500 rb, porsi utang valas 80%, kurs Feb 17.000':
     [(K+'ESTIMASI_BONGKAR', '', None, 800000000000), (K+'TARIF_AKRESI', '', None, .007), (K+'REALISASI_BONGKAR', '', 2, 1000000000),
      (K+'ONGKOS_DIST', PEM, None, 500000), (K+'PORSI_VALAS_UTANG', '', None, .8), ('L1.1.KURS', '', 2, 17000)],
 'stok dan penurunan nilai: biaya jual NRV berat 40%, stok wajib tengah 15.000, kuota tengah 10.000, hari stok urea Jan 15, susut tangki ringan 1%':
     [(K+'BIAYA_JUAL_NRV', BRT, None, .4), (K+'STOK_WAJIB', TGH, None, 15000), (K+'KUOTA_PENUGASAN', TGH, None, 10000), (K+'DIO_PRODUK', UREA, 1, 15),
      (K+'SUSUT_TANGKI', RNG, None, .01)],
 'energi dan jam: gas bakar unit utama 1,2, listrik 50 kWh, gas bakar pupuk 6, jam dasar pupuk 0,03, orang unit utama 0,08, tarif olah 1,1 jt':
     [(K+'ENERGI_GAS_UTAMA', '', None, 1.2), (K+'ENERGI_LISTRIK_UTAMA', '', None, 50), (K+'ENERGI_GAS_PUPUK', '', None, 6), (K+'JAM_DASAR_PUPUK', '', None, .03),
      (K+'ORANG_DASAR_UTAMA', '', None, .08), (K+'TARIF_OLAH', '', None, 1100000)],
 'volume +5%, harga -5%, tarif listrik pabrik per jam 1,5 jt, rendemen blending ringan 99%':
     [('L1.17.SKEN_VOL', '', None, .05), ('L1.17.SKEN_HARGA', '', None, -.05), ('L2.E3.POOL_LISTRIK_TARIF', '', None, 1500000),
      ('L2.E3.REND_PCT', RNG + '|' + BLEND, None, .99)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-80/paket', '/home/claude/backtest/PRD-80/masukan', 'p80x.xlsx', 'p80x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p80v') else 1)
