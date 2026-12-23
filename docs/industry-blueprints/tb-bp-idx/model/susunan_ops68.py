"""Susunan workbook OPS-68 (agensi periklanan terpadu rekaan, DUA ENGINE): fee kreatif (engine E8, jam orang: retainer kreatif dan
proyek kampanye) dan media pihak ketiga (engine E12, perantara: televisi, digital, cetak dan radio sebagai agen; luar ruang sebagai
prinsipal) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e8.py dan
susunan_e12.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/OPS-68/masukan` (skenario_ops68/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji
ubah asumsi (uji_ops68.sh, uji_ubah_ops68.py).
Tidak ditampilkan: baris AKTUAL lapis khusus dan CEK yang merujuk data aktual (semua bulan BP); baris ringkasan lapis khusus yang menjumlah
huruf c (atau p dan c) dari dua engine dalam satu baris, karena mesin mengikat huruf itu ke satu lingkup per baris sehingga suku engine lain
hilang (PDPT_NETO_TOTAL, PDPT_AGENSI_TOTAL, PDPT_FEE_KOMISI_TOTAL, UANG_MUKA_PENGIKLAN, LABA_KOTOR_KAMPANYE; CATATAN-PAKET, celah dikenal).
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e8 as E8M, susunan_e12 as E12M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'AGENSI PERIKLANAN TERPADU REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E8, E12 = 'L3.OPS68.', 'L2.E8.', 'L2.E12.'
S8, S12 = 'Kreatif', 'Media'                     # nama lini: sheet 'Asumsi Kreatif', 'Operasi Media', dan seterusnya
A8, A12 = 'Asumsi ' + S8, 'Asumsi ' + S12

# isian lapis khusus ditempatkan tepat sesudah baris engine yang diisinya (sel engine itu sendiri menjadi rujukan ke lapis khusus)
_reg = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backtest', 'OPS-68', 'paket', 'registry-L3-OPS-68.csv')
_isi = [(r['id'], r['masuk_ke'].split('[')[0]) for r in csv.DictReader(open(_reg, encoding='utf-8'))
        if r['tipe'] == 'ASUMSI' and r['masuk_ke'].startswith('L2.E')]
_blok = {mod.E: {i: jd for jd, ids in mod.BLOK['Asumsi'] for i in ids} for mod in (E8M, E12M)}
_khusus_blok = {E8+'PORSI_BERSAMA': ('TENAGA LANGSUNG PER PERAN', None), E12+'PORSI_BERSAMA': ('LAYANAN STAF', None)}
SISIP = []
for l3, eng in _isi:
    e = E8 if eng.startswith(E8) else E12
    jd, sesudah = _khusus_blok.get(eng) or (_blok[e][eng], eng)
    SISIP.append((A8 if e == E8 else A12, jd, sesudah, [l3]))

# CEK_KEPEMILIKAN_KANAL tidak ditampilkan: semua sukunya merujuk kanal yang sengaja tidak ada di lingkup engine itu (anggota.csv per lingkup),
# jadi rumusnya nol menurut susunan (mesin: 0 dengan 6 peringatan) dan pembangkit membuang baris nol tetap.
CEK_L3 = ['CEK_PORSI_BERSAMA']
NAMA_CEK = {'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama kreatif + media = 100% (lapis khusus)'}
BARIS = {C + 'O68_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
SISIP += [
 ('Asumsi', 'SDM', None, [K+'JAM_PITCH', K+'JAM_PER_ORANG_PITCH', K+'HC_PITCH']),
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'O68_' + x for x in CEK_L3]),
]
RINGKAS = [K+'FEE_RETAINER_TOTAL', K+'KOMISI_MEDIA_TOTAL', K+'REBATE_TOTAL', K+'FEE_KINERJA_TOTAL', K+'MEDIA_BRUTO_TOTAL', B(K+'HPP_TOTAL', tebal=1),
           K+'BIAYA_ORANG_KREATIF', K+'BIAYA_PRODUKSI_PIHAK3', K+'BIAYA_MEDIA_BRUTO', K+'JAM_TERTAGIH_TOTAL', K+'UTILISASI_KREATIF']
POSISI = [K+'PIUTANG_PENGIKLAN', K+'UTANG_MEDIA_TOTAL', B(K+'SELISIH_MODAL_KERJA_MEDIA', tebal=1), K+'KLAIM_MEDIA_TOTAL', K+'ASET_KONTRAK_TOTAL']
SISIP_BLOK = [('Unit Economics', '^', ('RINGKASAN AGENSI (LAPIS KHUSUS)', RINGKAS)),
              ('Unit Economics', 'RINGKASAN AGENSI (LAPIS KHUSUS)', ('POSISI MODAL KERJA MEDIA (LAPIS KHUSUS)', POSISI))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'VOL_JUAL_E12', K+'HARGA_E12', K+'PROMO_PCT_E12', K+'PERMINTAAN_E8', K+'TOLAK_UNIT_E8', K+'VOL_TAK_TAGIH_E8', K+'HARGA_E8',
           K+'UM_KONTRAK_TERIMA_E8', K+'JAM_PITCH'}
_rasio = 'UTILISASI_KREATIF'.split()
TOTAL = {K + x: '' for x in _rasio}
TOTAL.update({K + x: 'akhir' for x in 'PIUTANG_PENGIKLAN UTANG_MEDIA_TOTAL SELISIH_MODAL_KERJA_MEDIA KLAIM_MEDIA_TOTAL ASET_KONTRAK_TOTAL'.split()})
TOTAL.update({K + x: 'jumlah' for x in 'JAM_PITCH JAM_TERTAGIH_TOTAL'.split()})
TOTAL.update({K + x: '' for x in 'JAM_PER_ORANG_PITCH HC_PITCH'.split()})
FORMAT = {K+'UTILISASI_KREATIF': '0.00%', K+'JAM_TERTAGIH_TOTAL': '#,##0.0', K+'JAM_PITCH': '#,##0', K+'JAM_PER_ORANG_PITCH': '#,##0', K+'HC_PITCH': '0.0',
          K+'JAM_LAYANAN_UNIT_E12': '0.000', K+'JAM_UNIT_E8': '#,##0.0', K+'JAM_SHIFT_E8': '0.0', K+'HARI_ABSEN_E8': '0.0', K+'HC_HARIAN_R_E8': '0.0'}
LABEL = {K+'VOL_JUAL_E12': 'Unit media terpesan (spot, seribu tayang, titik-bulan, pemuatan)', K+'HARGA_E12': 'Nilai media per unit menurut tarif acuan',
         K+'LAYANAN_UNIT_E12': 'Fee kinerja per seribu tayang (digital)', K+'REFUND_PCT_E12': 'Porsi nilai media kurang tayang dan dikembalikan',
         K+'PERMINTAAN_E8': 'Akun retainer dan kampanye diminta', E8+'PORSI_INTERNAL': 'Porsi fee proyek untuk lini media luar ruang sendiri (dieliminasi)',
         E12+'BIAYA_UNIT': 'Biaya langsung per titik luar ruang menurut komponen', E12+'PORSI_INTERNAL': 'Porsi penjualan media ke engine kreatif'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Dua engine dalam satu entitas: fee kreatif (jam orang: retainer kreatif bulanan dan proyek kampanye) dan media pihak ketiga (perantara). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Kanal media (televisi, digital dan performa, luar ruang, cetak dan radio) milik engine media; kanal retainer kreatif dan fee proyek kampanye milik engine kreatif. Piutang pengiklan, DSO, CKPN, komisi, dan PPN per kanal di lapis umum membaca kedua engine.',
 'Media berperan agen (televisi, digital, cetak dan radio): pendapatan = komisi agensi + rebate pemilik media + fee kinerja; tagihan bruto kepada pengiklan menjadi piutang, utang kepada pemilik media dicatat terpisah. Luar ruang berperan prinsipal: agensi membeli blok titik reklame dan menjual bruto.',
 'Sebagian fee proyek kampanye adalah materi kreatif untuk lini media luar ruang sendiri. Penjualan ini dieliminasi dari pendapatan, beban pokok, piutang, dan PPN (sisi pembeli tidak dimodelkan; lihat CATATAN-PAKET).',
 'Biaya SDM langsung, tidak langsung, staf, dan penyusutan bertujuan operasi di lapis umum dibagi 75% kreatif dan 25% media (cek di sheet Cek). Tenaga pitch masuk headcount penjualan.',
 'Orang langsung yang tidak terbagi ke peran kreatif adalah tim media; cek batas operasi "orang langsung tidak habis terbagi ke peran" adalah peringatan.',
 'Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur (Februari, kreatif dan media).',
 'Stok blok media di kanal agen diisi 1 unit bernilai nol supaya harga rata-rata blok tidak bagi nol (CATATAN-PAKET).',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E8M, S8, MM.spek(E8M)), (E12M, S12, MM.spek(E12M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-68, mesin hitung berdimensi')
