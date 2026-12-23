"""Susunan workbook OPS-73 (platform digital terpadu rekaan, DUA ENGINE): marketplace transaksi (engine E12, perantara: komisi transaksi,
dana titipan mitra di rekening penampung, dompet, poin, voucher dan subsidi mitra) dan langganan konsumen serta iklan tayang (engine E10,
pelanggan berlangganan: langganan bulanan dan tahunan prabayar, pengguna gratis dengan iklan berjenjang, tenaga teknologi dan perangkat lunak
dikapitalisasi) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e12.py dan
susunan_e10.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-73/masukan` (skenario_ops73/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan, dan engine E10 belum pernah diuji
dengan kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi (uji_ops73.sh, uji_ubah_ops73.py).
Tidak ditampilkan: baris AKTUAL lapis khusus dan CEK yang merujuk data aktual (semua bulan BP); baris ringkasan lapis khusus yang menjumlah
huruf c dari dua engine dalam satu baris (PDPT_NETO_TOTAL kehilangan suku E10, maka ARPU_TOTAL dan LABA_KOTOR_PER_PENGGUNA ikut salah;
celah yang sudah dikenal, CATATAN-PAKET).
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e12 as E12M, susunan_e10 as E10M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PLATFORM DIGITAL TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E12, E10 = 'L3.OPS73.', 'L2.E12.', 'L2.E10.'
S12, S10 = 'Marketplace', 'Langganan'             # nama lini: sheet 'Asumsi Marketplace', 'Operasi Langganan', dan seterusnya
A12, A10 = 'Asumsi ' + S12, 'Asumsi ' + S10

# isian lapis khusus ditempatkan tepat sesudah baris engine yang diisinya (sel engine itu sendiri menjadi rujukan ke lapis khusus)
_reg = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backtest', 'OPS-73', 'paket', 'registry-L3-OPS-73.csv')
_isi = [(r['id'], r['masuk_ke'].split('[')[0]) for r in csv.DictReader(open(_reg, encoding='utf-8')) if r['tipe'] == 'ASUMSI' and r['masuk_ke']]
_blok = {mod.E: {i: jd for jd, ids in mod.BLOK['Asumsi'] for i in ids} for mod in (E12M, E10M)}
_porsi = {E12+'PORSI_BERSAMA', E10+'PORSI_BERSAMA'}                 # porsi biaya bersama: di blok SDM lapis umum, berdampingan
SISIP = []
for l3, eng in _isi:
    if eng in _porsi: continue
    e = E12 if eng.startswith(E12) else E10
    SISIP.append((A12 if e == E12 else A10, _blok[e][eng], eng, [l3]))

CEK_L3 = ['CEK_PORSI_BERSAMA', 'CEK_KEPEMILIKAN_KANAL']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama marketplace + langganan = 100% (lapis khusus)',
            'CEK_KEPEMILIKAN_KANAL': 'Cek komisi hanya di marketplace, langganan dan iklan hanya di langganan (lapis khusus)'}
BARIS = {C + 'O73_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP += [
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E12', K+'PORSI_BERSAMA_E10']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O73_' + x for x in CEK_L3]),
]
RINGKAS = [K+'PDPT_KOMISI_TOTAL', K+'TAKE_RATE_TRANSAKSI', K+'INSENTIF_TOTAL', K+'PDPT_LANGGANAN_TOTAL', K+'PDPT_IKLAN_TOTAL', K+'PDPT_IKLAN_PER_TAYANG',
           K+'PENGGUNA_AKTIF', K+'RETENSI_BULANAN', B(K+'HPP_TOTAL', tebal=1), K+'BIAYA_HOSTING', K+'BIAYA_HOSTING_PER_MAU', K+'BIAYA_VERIFIKASI', K+'BIAYA_MODERASI',
           K+'BIAYA_DUKUNGAN_TOTAL', K+'BIAYA_PEMBAYARAN_TOTAL', K+'KERUGIAN_FRAUD_TOTAL', K+'BEBAN_PEMASARAN_TOTAL', K+'CAC_PER_PENGGUNA', K+'RD_BEBAN',
           K+'AMORT_PL_TOTAL', K+'MEMO_DI_LUAR_LABA_KOTOR']
POSISI = [K+'SALDO_MUKA_TOTAL', K+'DOMPET_TOTAL', K+'UTANG_MITRA_TOTAL', B(K+'DANA_PENGGUNA_MITRA_TOTAL', tebal=1), K+'KAS_DIBATASI_TOTAL', K+'ASET_PL_DEV_TOTAL',
          K+'ASET_PL_SIAP_TOTAL', K+'PROVISI_LAPIS_UMUM', K+'UTANG_PAJAK_TOTAL']
SISIP_BLOK = [('Unit Economics', '^', ('RINGKASAN PLATFORM (LAPIS KHUSUS)', RINGKAS)),
              ('Unit Economics', 'RINGKASAN PLATFORM (LAPIS KHUSUS)', ('POSISI DANA DAN ASET PLATFORM (LAPIS KHUSUS)', POSISI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K + x for x in ('VOL_JUAL_E12 HARGA_E12 PROMO_PCT_E12 PEL_BARU_E10 CHURN_PCT_E10 ARPU_E10 VOL_PEL_E10 DISKON_PCT_E10 MENIT_HENTI_E10 JAM_FASE_E10 '
                           'JAM_OPERASI_E10 PORSI_RILIS_E10 KAP_JARINGAN_E10 JAM_MESIN_PLAN_E10').split()} | \
          {'L1.8.PROMOSI_DASAR', E12+'BEBAN_JUAL_LAIN', E12+'POOL_PUSAT_LAYANAN_TARIF', E10+'VOL_DISTRIBUSI', E10+'BEBAN_RUGI_KONTRAK', E10+'PAKAI_RUGI_KONTRAK'}
_rasio = ('TAKE_RATE_TRANSAKSI PDPT_IKLAN_PER_TAYANG RETENSI_BULANAN BIAYA_HOSTING_PER_MAU CAC_PER_PENGGUNA PENGGUNA_AKTIF HARGA_E12 TAKE_RATE_E12 REFUND_PCT_E12 '
          'PORSI_KOMISI_BALIK_E12 PROMO_PCT_E12 INSENTIF_MITRA_PCT_E12 DOMPET_PCT_E12 HARI_DOMPET_E12 KARTU_PCT_E12 FRAUD_PCT_E12 PUNGUTAN_PCT_E12 '
          'HARI_SETOR_PUNGUTAN_E12 HARI_TITIP_E12 HARI_UTANG_PEMASOK_E12 PORSI_PENAMPUNG_E12 JAM_LAYANAN_UNIT_E12 CHURN_PCT_E10 PORSI_AKTIF_BARU_E10 ARPU_E10 '
          'VOL_PEL_E10 BATAS_BAWAH_E10 BATAS_ATAS_E10 TARIF_JENJANG_E10 DISKON_PCT_E10 MENIT_TARGET_E10 TARIF_KREDIT_E10 UMUR_PELANGGAN_E10 PORSI_PRABAYAR_E10 '
          'HARI_MUKA_E10 PORSI_KEDALUWARSA_E10 HARI_BELUM_TAGIH_E10 JAM_PRODUKTIF_E10 PORSI_KAPITAL_E10 PORSI_RILIS_E10 UMUR_MANFAAT_E10 PAKAI_BIAYA_E10 '
          'HARGA_BIAYA_E10 TIKET_PER_PEL_E10 BIAYA_TIKET_E10 MUATAN_PEL_E10 PORSI_SEGMEN_E10 KAP_JARINGAN_E10 JAM_ORANG_PLAN_E10 LUAS_PLAN_E10 KAP_NORMAL_E10').split()
TOTAL = {K + x: '' for x in _rasio}
TOTAL.update({K + x: 'akhir' for x in 'SALDO_MUKA_TOTAL DOMPET_TOTAL UTANG_MITRA_TOTAL DANA_PENGGUNA_MITRA_TOTAL KAS_DIBATASI_TOTAL ASET_PL_DEV_TOTAL ASET_PL_SIAP_TOTAL '
                                       'PROVISI_LAPIS_UMUM UTANG_PAJAK_TOTAL'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'VOL_JUAL_E12 PEL_BARU_E10 MENIT_HENTI_E10 JAM_FASE_E10 JAM_OPERASI_E10 JAM_MESIN_PLAN_E10'.split()})
FORMAT = {K+'TAKE_RATE_TRANSAKSI': '0.00%', K+'RETENSI_BULANAN': '0.00%', K+'PDPT_IKLAN_PER_TAYANG': '#,##0.00', K+'BIAYA_HOSTING_PER_MAU': '#,##0.00',
          K+'CAC_PER_PENGGUNA': '#,##0', K+'PENGGUNA_AKTIF': '#,##0', K+'JAM_LAYANAN_UNIT_E12': '0.0000', K+'PAKAI_BIAYA_E10': '0.00', K+'TIKET_PER_PEL_E10': '0.000',
          K+'MUATAN_PEL_E10': '0.00', E10+'VOL_DISTRIBUSI': '#,##0.00'}
LABEL = {K+'HARGA_E12': 'Nilai pesanan rata-rata', K+'VOL_JUAL_E12': 'Pesanan selesai', E12+'PORSI_INTERNAL': 'Porsi komisi atas voucher langganan sendiri (dieliminasi)',
         E10+'VOL_DISTRIBUSI': 'Voucher langganan terjual lewat marketplace', E10+'BIAYA_PASOKAN_UNIT': 'Komisi marketplace per voucher (antar-engine)',
         E10+'BIAYA_PASOKAN': 'Komisi marketplace atas voucher langganan (antar-engine)', K+'HPP_TOTAL': 'Beban pokok kedua engine sebelum eliminasi internal'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Engine langganan (E10, pelanggan berlangganan) belum pernah diuji dengan kunci hitung tangan.',
 'Dua engine dalam satu entitas: marketplace transaksi (perantara) dan langganan konsumen serta iklan tayang (pelanggan berlangganan). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Kanal komisi transaksi milik marketplace; kanal langganan konsumen dan iklan tayang milik langganan. Piutang, CKPN, komisi, dan PPN per kanal di lapis umum membaca kedua engine.',
 'Marketplace berperan agen: pendapatan = komisi dan biaya layanan; dana pembeli untuk mitra ditampung di rekening penampung (kas dibatasi) sampai dicairkan. Subsidi mitra mengurangi pendapatan; voucher pembeli dan poin menjadi beban pemasaran.',
 'Voucher langganan dijual lewat marketplace; komisi marketplace atasnya dicatat langganan sebagai biaya pasokan dan dieliminasi sekali dari pendapatan dan beban pokok.',
 'Langganan tahunan dibayar di muka dan diakui bulanan; iklan ditagih ke pengiklan sesudah tayang (aset kontrak belum ditagih). Jam pengembangan yang memenuhi syarat dikapitalisasi, lalu diamortisasi sesudah rilis.',
 'Biaya SDM dan penyusutan bertujuan operasi di lapis umum dibagi ke marketplace dan langganan menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (marketplace Februari, langganan Maret).',
 'Stok blok marketplace dan stok perangkat langganan nol; harga rata-rata dijaga registry saat stok nol. Harga jual dan umur perangkat masih diisi 1 supaya alokasi bundel dan penyusutan perangkat tidak bagi nol; tanpa angka akibat (CATATAN-PAKET).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E12M, S12, MM.spek(E12M)), (E10M, S10, MM.spek(E10M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-73, mesin hitung berdimensi')
