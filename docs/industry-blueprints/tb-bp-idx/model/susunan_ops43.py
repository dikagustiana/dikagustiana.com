"""Susunan workbook OPS-43 (terminal bongkar muat rekaan: dermaga tambat, alat bongkar muat, lapangan penumpukan): lapis khusus dan skenario,
di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (dipakai apa adanya). Perluasan rangka
tiga laporan (beban umum lain, provisi, pajak tangguhan, OCI, pos engine di luar rangka dasar) memakai `perluas` dari susunan_ops40.py,
sama dengan paket E5 percontohan. Skenario: data REKAAN tiga bulan `backtest/OPS-43/masukan` (skenario_ops43/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'TERMINAL BONGKAR MUAT REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS43.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'KAPASITAS_FISIK', K+'JAM_OPERASI_HARI', K+'LUAS_PER_UNIT', K+'JAM_TURUN_ALAT', K+'JAM_HENTI_ALAT', K+'PORSI_HENTI_PELANGGAN']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'JAM_DIMINTA', K+'METER_PER_KAPAL', K+'GT_PER_METER', K+'JAM_TAMBAT_KUNJUNGAN', K+'JAM_ETMAL', K+'TARIF_TAMBAT',
                                          K+'KEPADATAN_TUMPUK', K+'DWELL_RATA', K+'HARI_BEBAS', K+'PORSI_HARI_LANJUT', K+'TARIF_TUMPUK_DASAR', K+'TARIF_TUMPUK_LANJUT',
                                          K+'DISKON_NOTA', K+'KLAIM_SUSUT_PCT']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'PRODUKTIVITAS_ALAT', K+'TON_PER_TRUK', K+'TARIF_JASA_KAPAL', K+'TARIF_BONGKAR_MUAT', K+'TARIF_GERBANG']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'HARI_BELUM_NOTA']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'ORANG_PER_REGU', K+'JAM_MEKANIK_PER_JAM']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'AIR_PER_KUNJUNGAN', K+'SUKU_CADANG_PER_JAM', K+'HARGA_SUKU_CADANG', K+'SOLAR_PER_JAM', K+'HARGA_SOLAR']),
 ('Asumsi', 'SDM', E+'TARIF_BORONG_Q', [K+'TARIF_TKBM']),
 ('Penjualan', 'KAPASITAS', '^', [K+'JAM_HILANG_TERMINAL', K+'KETERSEDIAAN_FISIK', K+'KAPASITAS_TUTUP']),
 ('Penjualan', 'KAPASITAS', None, [K+'KAP_EFEKTIF_TON']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', None, [K+'TON_MASUK_LAPANGAN', K+'TON_DITOLAK_LAPANGAN']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'TARIF_DERMAGA', K+'PORSI_HARI_BEBAS', K+'TARIF_TUMPUK_EFEKTIF', K+'TARIF_EFEKTIF']),
 ('Penjualan', 'LAYANAN TAMBAHAN', '^', [K+'KUNJUNGAN_PER_METER_JAM', K+'TRUK_PER_JAM_ALAT', K+'TRUK_PER_M2_HARI']),
 ('Penjualan', 'LAYANAN TAMBAHAN', None, [B(K+'TON_DITANGANI', tebal=1)]),
 ('Operasi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_ALAT']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'TAMBAT BONGKAR TUMPUK KAPAL_GERBANG'.split()])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_' + x for x in 'BBM TKBM PERAWATAN PENY KLAIM'.split()])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER TON DITANGANI', [K+'YIELD_PER_TON', K+'BIAYA_PER_TON', B(K+'MARGIN_PER_TON', tebal=1), K+'BIAYA_TETAP_TON', K+'DISKON_PER_TON',
                                                                 K+'BBM_PER_TON', K+'BIAYA_PERAWATAN_TON', K+'SUSUT_PER_TON', K+'PDPT_PER_METER_JAM'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + x for x in 'JAM_DITOLAK RASIO_TOLAK LOAD_FACTOR METER_JAM_TERPAKAI F_BELUM_TAGIH'.split()}
HIDUP = set()
SARING = {}
BULANAN = {K+'JAM_DIMINTA', K+'JAM_TURUN_ALAT', K+'JAM_HENTI_ALAT'}
_ue = 'YIELD_PER_TON BIAYA_PER_TON MARGIN_PER_TON BIAYA_TETAP_TON DISKON_PER_TON BIAYA_PERAWATAN_TON SUSUT_PER_TON PDPT_PER_METER_JAM'.split()
TOTAL = dict({K + x: 'rumus' for x in _ue}, **{K + x: 'jumlah' for x in 'JAM_DIMINTA KAP_EFEKTIF_TON TON_MASUK_LAPANGAN TON_DITOLAK_LAPANGAN TON_DITANGANI'.split()})
TOTAL.update({K + x: '' for x in 'KAPASITAS_TUTUP KETERSEDIAAN_FISIK TARIF_DERMAGA TARIF_TUMPUK_EFEKTIF TARIF_EFEKTIF'.split()})
FORMAT = {K+'JAM_MEKANIK_PER_JAM': '0.00', K+'JAM_ORANG_ALAT': '0.00', K+'SUKU_CADANG_PER_JAM': '0.00', K+'KEPADATAN_TUMPUK': '0.00', K+'PORSI_HENTI_PELANGGAN': '0%',
          K+'KETERSEDIAAN_FISIK': '0.00%', K+'KAPASITAS_TUTUP': '#,##0.00', K+'KUNJUNGAN_PER_METER_JAM': '0.000000', K+'TRUK_PER_M2_HARI': '0.000000',
          K+'TRUK_PER_JAM_ALAT': '0.00', K+'PORSI_HARI_BEBAS': '0.00%', K+'TARIF_DERMAGA': '#,##0.00', K+'TARIF_TUMPUK_EFEKTIF': '#,##0.00', K+'TARIF_EFEKTIF': '#,##0.00',
          K+'JAM_HILANG_TERMINAL': '#,##0.0', E+'JAM_ORANG_UNIT': '0.0000'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan (meter-jam, jam alat, m²-hari)', E+'PERMINTAAN_BP': 'Permintaan setelah skenario', E+'TERJUAL': 'Satuan waktu terjual',
 E+'TAGIH': 'Satuan waktu ditagih', E+'DITOLAK': 'Permintaan ditolak karena kapasitas', E+'VOL_OUTPUT_T': 'Satuan waktu terjual per tipe',
 E+'UNIT_TERSEDIA': 'Kapasitas siap (meter, unit alat, m²)', E+'PDPT_KOTOR': 'Pendapatan kotor tambat dan penumpukan', E+'PDPT_NETO': 'Pendapatan bersih tambat dan penumpukan',
 E+'PDPT_NETO_KANAL': 'Pendapatan bersih per pemilik barang', A+'PDPT': 'Jasa tambat dan penumpukan', A+'LAYANAN': 'Jasa kapal, bongkar muat, timbang dan gerbang',
 A+'HPP': 'Beban pokok dermaga, alat, dan lapangan', C+'KAP': 'Satuan waktu ditagih di atas kapasitas', C+'TOLAK': 'Permintaan ditolak karena kapasitas',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual per tipe: dermaga dalam meter-jam, alat dalam jam alat, lapangan dalam m²-hari. Permintaan di atas kapasitas tipe dipenuhi pro rata; sisanya ditolak.',
 'Kapasitas tidak siap = kapasitas fisik x (1 - ketersediaan); ketersediaan dihitung dari jam turun perawatan dan jam henti karena terminal per unit.',
 'Tarif dermaga = tarif tambat per GT-etmal x GT per meter / jam per etmal. Tarif tumpuk efektif memperhitungkan hari bebas dan porsi hari tarif lanjut.',
 'Ton ditangani = jam alat terjual x produktivitas alat. Kunjungan kapal, truk timbang dan gerbang, dan ton masuk lapangan diturunkan dari satuan waktu terjual.',
 'Upah TKBM per ton masuk upah harian langsung dan dibagi ke tipe menurut jam orang. Solar dan suku cadang mengikuti jam alat.',
 'Pembayaran di muka dibagi rata selama masanya mulai bulan penerimaan; tidak menambah pendapatan, mengurangi dasar tagihan.',
 'Maret: kegiatan turun di bawah okupansi normal, sehingga sebagian biaya tetap operasi menjadi kapasitas menganggur. Februari: lapangan penuh, sebagian permintaan ditolak.',
 'Baris aktual (tally, lembar waktu kapal, kartu lot, opname lapangan, nota) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi (ditolak, di atas kapasitas, jam orang) adalah peringatan dan tidak masuk jumlah cek.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), U.rangka(E5.PENDAPATAN, E5.BEBAN_POKOK, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)))
_n, _sisip, _blok, _lain = perluas(_rangka['BARIS'], E5.ASET_LANCAR_LAIN, E5.LIAB_LAIN, E5.PL_LAIN)
_luas = dict(_lain, BARIS=_n, SISIP=_sisip, SISIP_BLOK=_blok)
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, HIDUP=HIDUP, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E5, _luas, _khusus))
LEBUR.discard('L1.15.KEUANGAN')                     # ditampilkan sebagai subtotal di Laba Rugi
BUKA_RUMUS.discard('L1.13.AKUM_OCI')                # saldo pembukanya isian, seperti modal dan saldo laba


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-43 fase 6, mesin hitung berdimensi')
