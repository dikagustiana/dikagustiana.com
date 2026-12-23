"""Uji ubah asumsi workbook PRD-09 (dua engine: kebun E4, PKS E3) 3 bulan. Butuh p09x.xlsx dan p09x.json (lihat uji_prd09.sh).
Kasus 1 dan 2 mengubah aliran antar-engine (volume transfer TBS dan porsi biaya bersama; harga transfer lewat biaya kebun dan skenario);
kasus 3-6 menyentuh lapis khusus kebun dan PKS, engine, dan lapis umum."""
import sys, ubah_umum
K, E3, E4 = 'L3.PRD09.', 'L2.E3.', 'L2.E4.'
TBM, MUDA, PRIMA, TUA = ('h=blok tanaman belum menghasilkan', 'h=blok tanaman menghasilkan muda', 'h=blok tanaman menghasilkan prima',
                         'h=blok tanaman menghasilkan tua')
HTBM, HTM = 's=hamparan tanaman belum menghasilkan', 's=hamparan tanaman menghasilkan'
CPO = 'p=CPO'
TBS_PKS, TBS_LUAR = 'p=TBS panen kebun|c=PKS sendiri', 'p=TBS panen kebun|c=pabrik kelapa sawit pihak ketiga'
ST1, ST2, ST3 = 's=sterilisasi dan perontokan', 's=pengepresan dan pemisahan inti', 's=klarifikasi dan pemurnian minyak'
BM = lambda m: CPO + '|m=' + m
KASUS = {
 'antar-engine: PKS ambil 60% TBS kebun sendiri Januari (plasma 22%, pihak ketiga 18%, angkut 82%), kanal PKS sendiri Januari 97%, porsi bersama kebun 70% dan PKS 30%':
  [(K+'PORSI_BAHAN_MASUK', BM('TBS kebun sendiri'), 1, .6), (K+'PORSI_BAHAN_MASUK', BM('TBS plasma'), 1, .22),
   (K+'PORSI_BAHAN_MASUK', BM('TBS pihak ketiga'), 1, .18), (K+'PORSI_BAHAN_MASUK', BM('jasa angkut TBS'), 1, .82),
   (K+'PORSI_KANAL_TBS', TBS_PKS, 1, .97), (K+'PORSI_KANAL_TBS', TBS_LUAR, 1, .03), (K+'PORSI_BERSAMA_E4', '', None, .7), (K+'PORSI_BERSAMA_E3', '', None, .3)],
 'antar-engine: harga transfer naik lewat biaya kebun (pupuk Jan 8.500, dosis pupuk prima 9 kg), refaksi TBS sendiri 2%, skenario harga +5%, bahan +3%, porsi bersama tidak habis (kebun 60%)':
  [(K+'HARGA_PUPUK', '', 1, 8500), (K+'DOSIS_TAHUN', PRIMA + '|m=pupuk', None, 9), (E3+'REFAKSI_PCT', 'm=TBS kebun sendiri', None, .02),
   ('L1.17.SKEN_HARGA', '', None, .05), ('L1.17.SKEN_BAHAN', '', None, .03), (K+'PORSI_BERSAMA_E4', '', None, .6)],
 'blok tanaman: tanam baru Februari 80 ha, harga bibit 50 rb, janjang prima Februari 0,022, BJR tua 27 kg, pokok mati tua 0,1%, umur ekonomis 26 tahun, porsi TM muda 90%':
  [(K+'LUAS_TANAM', TBM, 2, 80), (K+'HARGA_BIBIT', TBM, None, 50000), (K+'JANJANG_POKOK_HARI', PRIMA, 2, .022), (K+'BJR', TUA, None, 27),
   (K+'MORT_POKOK', TUA, None, .001), (K+'UMUR_EKONOMIS', MUDA, None, 9490), (K+'PORSI_TM', MUDA, None, .9)],
 'tenaga dan overhead kebun: pemanen 0,35 per ancak TM, HK prima 55 per ha, premi janjang 450, borongan rawat TBM 5, utilisasi normal kebun 95%, harga TBS luar Februari 2.700, stok TBS kebun 1 hari':
  [(K+'PEMANEN_ANCAK', HTM, None, .35), (K+'HK_HA_TAHUN', PRIMA, None, 55), (K+'PREMI_JANJANG', HTM, None, 450), (K+'BORONG_RAWAT', HTBM, None, 5),
   (E4+'KAP_NORMAL', '', 1, .95), (K+'HARGA_TBS_LUAR', 'p=TBS panen kebun', 2, 2700), (K+'DIO_TBS_KEBUN', 'p=TBS panen kebun', None, 1)],
 'rendemen dan bahan PKS: kehilangan klarifikasi 24%, inti 8%, harga TBS plasma Februari 2.700, potongan pihak ketiga 5%, harga inti 8.200, bahan kimia 0,0004, solar sterilisasi 0,001':
  [(K+'LOSS_TAHAP', ST3, None, .24), (K+'KOEF_IKUTAN_TAHAP', 'b=inti sawit|' + ST2, None, .08), (K+'HARGA_TBS_PLASMA', '', 2, 2700),
   (K+'POTONGAN_PIHAK3', '', None, .05), (K+'HARGA_IKUTAN_L3', 'b=inti sawit', None, 8200), *[(K+'PORSI_BAHAN_MASUK', BM('bahan kimia dan penolong PKS'), m, .0004) for m in (1, 2, 3)],
   (K+'ENERGI_KG', CPO + '|' + ST1 + '|j=solar', None, .001)],
 'kapasitas dan penjualan PKS: kapasitas sterilisasi 28 t/jam (jam mesin ikut), henti 10%, jual CPO ekspor Maret 900 t, harga domestik 13.000, diskon FFA ekspor 1,5%, stok CPO 15 hari, kirim ekspor 300, operator langsung Januari 460':
  [(K+'KAP_JAM_TAHAP', ST1, None, 28000), (K+'JAM_MESIN_KG', CPO + '|' + ST1, None, 1 / 28000), (K+'HENTI_TAHAP', ST1, None, .1),
   (K+'VOL_JUAL_CPO', CPO + '|c=pembeli ekspor', 3, 900000), (K+'HARGA_CPO', CPO + '|c=kilang dan pembeli domestik', 1, 13000),
   (K+'POTONGAN_FFA', CPO + '|c=pembeli ekspor', None, .015), (K+'DIO_JADI_L3', CPO, None, 15), ('L1.8.KIRIM_UNIT', 'c=pembeli ekspor', None, 300),
   ('L1.9.HC_DASAR', 'k=LANGSUNG', 1, 460)],
}
sys.exit(0 if ubah_umum.jalan('/home/claude/backtest/PRD-09/paket', '/home/claude/backtest/PRD-09/masukan', 'p09x.xlsx', 'p09x.json', ['2027-01', '2027-02', '2027-03'], KASUS, awalan='p09u') else 1)
