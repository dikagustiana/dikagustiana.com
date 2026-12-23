"""Uji ubah asumsi workbook PRD-77 (dua engine: pembangkitan E3 + perjanjian jual beli tenaga listrik E5) 3 bulan. Butuh p77x.xlsx dan p77x.json
(lihat uji_prd77.sh). Kasus 1 dan 2 mengubah aliran antar-engine (energi diminta pembeli -> produksi E3 dan penjualan E5, hari henti overhaul
E5 -> waktu henti E3, porsi biaya bersama); kasus 3-5 menyentuh lapis khusus (tarif perjanjian, bahan bakar dan pembangkit, konsesi dan aset
kelolaan engine); kasus 6 lapis umum dan skenario."""
import sys, ubah_umum
K = 'L3.PRD77.'
BELI = 'c=pembeli tunggal tenaga listrik'
KAP, ENR = 't=kapasitas kontrak tersedia', 't=energi neto terkirim'
PPA = 'o=perjanjian jual beli tenaga listrik'
LST, UNIT = 'p=listrik neto terkirim', 's=unit pembangkit'
BBU = 'm=bahan bakar utama'
KASUS = {
 'antar-engine: energi diminta Feb 30 juta kWh (jauh di bawah minimum ambil-atau-bayar) dan Mar 62 juta kWh, porsi bersama pembangkitan 80% penagihan 20%':
  [(K+'KWH_DIMINTA', LST + '|' + BELI, 2, 30000000), (K+'KWH_DIMINTA', LST + '|' + BELI, 3, 62000000),
   (K+'PORSI_BERSAMA_E3', '', 1, .8), (K+'PORSI_BERSAMA_E5', '', 1, .2)],
 'antar-engine: overhaul Mar 4 hari (kapasitas perjanjian dan waktu henti pembangkit), henti paksa 5%, porsi bersama penagihan Mar 10% (tidak utuh)':
  [(K+'HARI_HENTI_OVERHAUL', KAP, 3, 4), (K+'HENTI_PAKSA_PCT', UNIT, None, .05), (K+'PORSI_BERSAMA_E5', '', 3, .1)],
 'tarif perjanjian: tarif kapasitas 420 rb per MW-jam, eskalasi tarif Feb 1%, porsi dijamin 50%, minimum ambil-atau-bayar 45 juta kWh, denda ketersediaan Feb 2%, sengketa energi 1%':
  [(K+'TARIF_KAPASITAS_DASAR', BELI, None, 420000), (K+'ESKALASI_TARIF', '', 2, .01), (K+'PORSI_JAMINAN', PPA, None, .5), (K+'TOP_KWH_MINIMUM', BELI, None, 45000000),
   (K+'DENDA_KETERSEDIAAN_PCT', BELI, 2, .02), (K+'SENGKETA_PCT', ENR + '|' + BELI, None, .01)],
 'bahan bakar dan pembangkit: heat rate 0,0105, harga bahan bakar Feb 58 rb, potongan mutu 2%, minimum beli 600 rb MMBtu, pemakaian sendiri 9%, kapasitas normal 85%, stok 20 hari':
  [(K+'HEAT_RATE_BRUTO', LST, None, .0105), (K+'HARGA_KONTRAK_BAHAN', BBU, 2, 58000), (K+'POTONGAN_MUTU_PCT', BBU, None, .02), (K+'MIN_BELI_BAHAN_BAKAR', '', None, 600000),
   (K+'PEMAKAIAN_SENDIRI_PCT', LST + '|' + UNIT, None, .09), (K+'KAP_NORMAL_PEMBANGKIT', '', None, .85), (K+'HARI_STOK_BAHAN', BBU, None, 20)],
 'konsesi dan aset kelolaan: konstruksi Feb 20 M margin 8%, suku bunga implisit 11%, porsi garis lurus hak 50%, bunga kapitalisasi 3%, komponen utama Mar 4 M, sisa umur komponen Mar 20 bulan, estimasi pembongkaran 33 M, diskonto 8%':
  [(K+'BIAYA_KONSTRUKSI_EPC', PPA, 2, 20000000000), (K+'MARGIN_KONSTRUKSI', PPA, None, .08), (K+'SUKU_BUNGA_IMPLISIT', PPA, None, .11),
   (K+'PORSI_GARIS_LURUS_HAK', PPA, None, .5), (K+'TARIF_BUNGA_KAPITAL', PPA, None, .03), (K+'KOMPONEN_UTAMA_DIGANTI', '', 3, 4000000000), (K+'SISA_UMUR_KOMPONEN', '', 3, 20),
   (K+'ESTIMASI_BONGKAR_NK', '', None, 33000000000), (K+'DISKONTO_BONGKAR', '', None, .08)],
 'lapis umum dan skenario: volume +5%, harga +3%, bahan +5%, operator langsung 45 orang, rekening cadangan Feb 50 M, DSO pembeli 35 hari':
  [('L1.17.SKEN_VOL', '', None, .05), ('L1.17.SKEN_HARGA', '', None, .03), ('L1.17.SKEN_BAHAN', '', None, .05), ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 45),
   ('L1.12.KAS_DIBATASI_LAIN', '', 2, 50000000000), ('L1.14.DSO', BELI, 1, 35)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-77/paket', '/home/claude/backtest/PRD-77/masukan', 'p77x.xlsx', 'p77x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p77u') else 1)
