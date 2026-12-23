"""Susunan workbook OPS-70 (platform belanja daring rekaan, DUA ENGINE): ritel sendiri lewat kanal penjualan langsung (engine E1,
perdagangan dan distribusi) dan marketplace penjual pihak ketiga serta iklan penjual (engine E12, perantara) dalam satu workbook:
sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e1.py dan
susunan_e12.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-70/masukan` (skenario_ops70/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji
ubah asumsi (uji_ops70.sh, uji_ubah_ops70.py).
Tidak ditampilkan: baris AKTUAL lapis khusus dan CEK yang merujuk data aktual (semua bulan BP); baris ringkasan lapis khusus yang
menjumlah huruf c (atau p dan c) dari dua engine dalam satu baris, karena mesin mengikat huruf itu ke satu lingkup per baris sehingga
suku engine lain hilang (PDPT_NETO_TOTAL, VOUCHER_SUBSIDI_TOTAL, RETUR_REFUND_TOTAL, BIAYA_PEMBAYARAN_TOTAL, LABA_KOTOR_PER_PESANAN;
CATATAN-PAKET, celah yang sudah dikenal).
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e1 as E1M, susunan_e12 as E12M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PLATFORM BELANJA DARING REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E1, E12 = 'L3.OPS70.', 'L2.E1.', 'L2.E12.'
S1, S12 = 'Ritel', 'Marketplace'                 # nama lini: sheet 'Asumsi Ritel', 'Operasi Marketplace', dan seterusnya
A1, A12 = 'Asumsi ' + S1, 'Asumsi ' + S12

# isian lapis khusus ditempatkan tepat sesudah baris engine yang diisinya (sel engine itu sendiri menjadi rujukan ke lapis khusus)
_reg = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backtest', 'OPS-70', 'paket', 'registry-L3-OPS-70.csv')
_isi = [(r['id'], r['masuk_ke'].split('[')[0]) for r in csv.DictReader(open(_reg, encoding='utf-8')) if r['tipe'] == 'ASUMSI' and r['masuk_ke']]
_blok = {mod.E: {i: jd for jd, ids in mod.BLOK['Asumsi'] for i in ids} for mod in (E1M, E12M)}
_khusus_blok = {E1+'BASIS_UPAH': ('SDM', E1+'TARIF_BORONG'), E1+'TARIF_BORONG': ('SDM', E1+'TARIF_BORONG'), E1+'PORSI_BERSAMA': ('SDM', None), E12+'PORSI_BERSAMA': ('LAYANAN STAF', None)}
SISIP = []
for l3, eng in _isi:
    e = E1 if eng.startswith(E1) else E12
    jd, sesudah = _khusus_blok.get(eng) or (_blok[e][eng], eng)
    SISIP.append((A1 if e == E1 else A12, jd, sesudah, [l3]))

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama ritel + marketplace = 100% (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek kanal langsung hanya di ritel, marketplace dan iklan hanya di marketplace (lapis khusus)'}
BARIS = {C + 'O70_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
# uang muka kepada pemasok diisi lewat lapis khusus; dijadikan baris rumus supaya saldo pembukanya terbaca dari SALDO AWAL (pola OPS-31)
BARIS[E1+'UM_PRINSIPAL'] = dict(tipe='RUMUS', rumus=K+'UM_PRINSIPAL_E1[r]')
SISIP += [
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O70_' + x for x in CEK_L3]),
]
RINGKAS = [K+'PDPT_LANGSUNG_TOTAL', K+'PDPT_MARKETPLACE_TOTAL', K+'PDPT_KOMISI_LAYANAN', K+'PDPT_IKLAN', B(K+'HPP_TOTAL', tebal=1), K+'MEMO_DI_LUAR_LABA_KOTOR',
           K+'PESANAN_TOTAL', K+'GMV_MARKETPLACE', K+'PESANAN_MARKETPLACE', K+'NILAI_PESANAN_RATA', K+'TAKE_RATE_MARKETPLACE', K+'PDPT_IKLAN_PER_TAYANG',
           K+'TINGKAT_RETUR', K+'BIAYA_PEMBELIAN_BARANG', K+'SUSUT_PERSEDIAAN_RP', K+'SUSUT_PERSEDIAAN_PCT', K+'PERSEDIAAN_TOTAL', K+'HARI_PERSEDIAAN',
           K+'BIAYA_PENGIRIMAN_TOTAL', K+'BEBAN_PEMASARAN_TOTAL']
POSISI = [K+'KAS_DIBATASI_TOTAL', K+'PIUTANG_MITRA_BAYAR', K+'UTANG_PENJUAL_TOTAL', K+'PROVISI_RETUR', K+'POIN_LOYALITAS_TOTAL', K+'DOMPET_TOTAL',
          K+'SALDO_IKLAN_PENJUAL', K+'PAJAK_DIPUNGUT_TOTAL']
SISIP_BLOK = [('Unit Economics', '^', ('RINGKASAN PLATFORM (LAPIS KHUSUS)', RINGKAS)),
              ('Unit Economics', 'RINGKASAN PLATFORM (LAPIS KHUSUS)', ('POSISI DANA PLATFORM (LAPIS KHUSUS)', POSISI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {E1+'VOL_JASA', E1+'POOL_PEML_ALAT_TARIF', K+'VOL_PESAN_E1', K+'HARGA_E1', K+'HARGA_LOKAL_E1', K+'UM_PRINSIPAL_E1', K+'VOL_JUAL_E12', K+'HARGA_E12', K+'PROMO_PCT_E12'}
_rasio = 'NILAI_PESANAN_RATA TAKE_RATE_MARKETPLACE PDPT_IKLAN_PER_TAYANG TINGKAT_RETUR SUSUT_PERSEDIAAN_PCT HARI_PERSEDIAAN'.split()
TOTAL = {K + x: '' for x in _rasio}
TOTAL.update({K + x: 'akhir' for x in 'PERSEDIAAN_TOTAL KAS_DIBATASI_TOTAL PIUTANG_MITRA_BAYAR UTANG_PENJUAL_TOTAL PROVISI_RETUR POIN_LOYALITAS_TOTAL DOMPET_TOTAL '
                                       'SALDO_IKLAN_PENJUAL PAJAK_DIPUNGUT_TOTAL'.split()})
TOTAL.update({K+'UM_PRINSIPAL_E1': 'akhir'})
FORMAT = {K+'TAKE_RATE_MARKETPLACE': '0.00%', K+'TINGKAT_RETUR': '0.00%', K+'SUSUT_PERSEDIAAN_PCT': '0.00%', K+'HARI_PERSEDIAAN': '0.0', K+'NILAI_PESANAN_RATA': '#,##0',
          K+'JAM_MESIN_UNIT_E1': '0.0000', K+'JAM_ORANG_UNIT_E1': '0.0000', K+'RUANG_UNIT_E1': '0.000', K+'JAM_LAYANAN_UNIT_E12': '0.000', K+'UKURAN_DROP_E1': '0.0',
          K+'LITER_KM_E1': '0.00'}
LABEL = {K+'UM_PRINSIPAL_E1': 'Uang muka kepada pemasok, saldo akhir bulan', K+'HARGA_E12': 'Nilai pesanan rata-rata (iklan: harga per seribu tayang)',
         K+'VOL_JUAL_E12': 'Pesanan selesai (iklan: seribu tayang)', E12+'PORSI_INTERNAL': 'Porsi iklan dibeli ritel sendiri (dieliminasi)',
         E12+'BIAYA_UNIT': 'Biaya langsung per seribu tayang menurut komponen'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: ritel sendiri (perdagangan, kanal penjualan langsung) dan marketplace penjual pihak ketiga serta iklan penjual (perantara). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Kanal penjualan langsung (situs dan aplikasi; siaran langsung dan homeshop) milik ritel; kanal marketplace dan iklan penjual milik marketplace. Piutang mitra pembayaran, CKPN, komisi, dan PPN per kanal di lapis umum membaca kedua engine.',
 'Marketplace berperan agen: pendapatan = komisi + biaya layanan; dana pembeli untuk penjual ditampung di rekening penampung (kas dibatasi) sampai dicairkan. Iklan penjual berperan prinsipal: pendapatan bruto per seribu tayang.',
 'Pelanggan menurut kontrak adalah penjual: subsidi kepada penjual mengurangi pendapatan; voucher pembeli dan poin menjadi beban pemasaran.',
 'Sebagian iklan penjual dibeli ritel sendiri. Penjualan ini dieliminasi dari pendapatan, beban pokok, piutang, dan PPN (beban iklan di sisi ritel tidak dimodelkan).',
 'Biaya SDM dan penyusutan bertujuan operasi di lapis umum dibagi ke ritel dan marketplace menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Persediaan barang dagang dinilai rata-rata tertimbang bulanan. Elektronik diimpor (harga USD, kurs, bea masuk) dan sebagian dibiayai pemberi pinjaman.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, gudang dan layanan).',
 'Kanal agen marketplace tanpa stok blok: harga rata-rata blok tanpa stok bernilai nol (penjaga pembagi registry).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E1M, S1, MM.spek(E1M)), (E12M, S12, MM.spek(E12M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-70, mesin hitung berdimensi')
