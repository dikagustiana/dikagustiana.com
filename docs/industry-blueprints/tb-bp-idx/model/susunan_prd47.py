"""Susunan workbook PRD-47 (plant beton siap pakai dan precast rekaan dengan kontrak pasang precast sendiri, DUA ENGINE): plant (engine E2,
produksi diskret) dan kontrak pasang (engine E7, proyek dan kontrak) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e2.py dan susunan_e7.py
(dipakai apa adanya; E2 dengan blok pilihan JUAL_KHUSUS untuk biaya kirim plant), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md).
Skenario: data REKAAN tiga bulan `backtest/PRD-47/masukan` (skenario_prd47/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya
Excel lawan mesin dan uji ubah asumsi (uji_prd47.sh, uji_ubah_prd47.py). Baris CEK lapis khusus yang membandingkan dengan data AKTUAL
(opname, tiket batch, tiket kirim, lembar cor) tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e2 as E2M, susunan_e7 as E7M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'PLANT BETON DAN PRECAST REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E2, E7 = 'L3.PRD47.', 'L2.E2.', 'L2.E7.'
S2, S7 = 'Plant', 'Pasang'                      # nama engine: sheet 'Asumsi Plant', 'Produksi Plant', 'Kontrak Pasang', dan seterusnya
A2, A7 = 'Asumsi ' + S2, 'Asumsi ' + S7

CEK_L3 = ['CEK_TRANSFER_STRUKTUR', 'CEK_TRANSFER_PELAT', 'CEK_ELIMINASI_INTERNAL']
NAMA_CEK = {'CEK_TRANSFER_STRUKTUR': 'Cek unit keluar plant = unit masuk kontrak (struktur)', 'CEK_TRANSFER_PELAT': 'Cek unit keluar plant = unit masuk kontrak (pelat dan dinding)',
            'CEK_ELIMINASI_INTERNAL': 'Cek penjualan internal plant = pembelian elemen kontrak'}
BARIS = {C + 'P47_' + x: R(f'BULAT(ABS({K}{x}))', f'{NAMA_CEK[x]} (lapis khusus)', tipe='CEK', **({} if x.endswith('INTERNAL') else dict(satuan='unit'))) for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # plant (E2)
 (A2, 'PENJUALAN', None, [K+'M3_DIMINTA', K+'TOLAK_PCT', K+'UNIT_PUTUS', K+'HARGA_MUTU', K+'DISKON_MUTU', K+'KLAIM_MUTU', K+'PORSI_INTERNAL_PASOK', K+'KIRIM_PER_M3']),
 (A2, 'KAPASITAS DAN JAM', '^', [K+'LINI', K+'KAP_PER_JAM', K+'SHIFT_HARI', K+'JAM_PER_SHIFT', K+'HENTI_STASIUN']),
 (A2, 'KAPASITAS DAN JAM', E2+'KAP_NORMAL', [K+'JAM_MESIN_UNIT', K+'ORANG_PER_LINI', K+'JAM_ORANG_UNIT', E2+'HC_HARIAN', K+'KEMBALI_PCT', K+'REJECT_CETAK',
                                            K+'REJECT_UJI']),
 (A2, 'RESEP', '^', [K+'MIX_DESIGN', K+'VARIAN_BAHAN', K+'ENERGI_UNIT']),
 (A2, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_BELI', K+'HARGA_ENERGI']),
 (A2, 'STOK', '^', [K+'HARI_STOK_BAHAN', K+'DIO_YARD', K+'HAPUS_YARD']),
 (A2, 'SDM', None, [K+'PORSI_BERSAMA_E2']),
 ('Penjualan ' + S2, 'VOLUME', '^', [K+'VOL_DITERIMA', K+'PASOK_STRUKTUR', K+'PASOK_PELAT']),
 ('Penjualan ' + S2, 'PENDAPATAN', '^', [K+'HARGA_PASOK_STRUKTUR', K+'HARGA_PASOK_PELAT']),
 ('Produksi ' + S2, 'KAPASITAS', E2+'JAM_ORANG_P', [E2+'HC_STASIUN']),
 # kontrak pasang (E7)
 (A7, 'KONTRAK DAN ANGGARAN', '^', [K+'VOL_PASANG', K+'KOEF_ELEMEN', K+'HARGA_GROUT', K+'RAP_PASANG', K+'RAP_ALAT_PASANG', K+'RAP_OVH_PASANG', K+'MARKUP_KONTRAK',
                                    K+'BULAN_TTD', K+'BULAN_SERAH']),
 (A7, 'PROGRES DAN PERUBAHAN PEKERJAAN', '^', [K+'PORSI_PASANG_BULAN']),
 (A7, 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', '^', [K+'PORSI_TERMIN', K+'PORSI_RETENSI']),
 (A7, 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', None, [K+'PORSI_SUBKON_PASANG', K+'HARGA_SUBKON_PASANG']),
 (A7, 'TENAGA KERJA LAPANGAN', None, [K+'PORSI_BERSAMA_E7']),
 ('Kontrak ' + S7, 'ANGGARAN BIAYA (RAP) DAN NILAI KONTRAK', '^', [K+'TRANSFER_STRUKTUR', K+'TRANSFER_PELAT']),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P47_' + x for x in CEK_L3]),
]
UE = [K+'BOM_STD', K+'VARIAN_RP', K+'OVH_PER_UNIT', K+'COGS_UNIT', B(K+'MARGIN_UNIT_TOTAL', tebal=1), K+'BAURAN_MUTU_TINGGI', K+'UTIL_PLANT']
PETA = [K+'PDPT_PRECAST', K+'BEBAN_BAHAN_PLANT', K+'BEBAN_REJECT', K+'PERSEDIAAN_PLANT', K+'ASET_KONTRAK_PRECAST']
SISIP_BLOK = [('Penjualan ' + S2, 'PENDAPATAN', ('BEBAN KIRIM DIPIKUL PLANT', [B(K+'KIRIM_TOTAL', tebal=1)])),
              ('Unit Economics', '^', ('PER UNIT, PLANT', UE)), ('Unit Economics', 'PER UNIT, PLANT', ('MEMO PRECAST DAN PLANT', PETA))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
TANGGAL = {K+'BULAN_TTD', K+'BULAN_SERAH'}
BULANAN = {K+'M3_DIMINTA', K+'UNIT_PUTUS', K+'HARGA_BELI', K+'PORSI_PASANG_BULAN', K+'PORSI_TERMIN'}
TOTAL = {i: '' for i in [K + x for x in 'BOM_STD VARIAN_RP OVH_PER_UNIT COGS_UNIT MARGIN_UNIT_TOTAL BAURAN_MUTU_TINGGI UTIL_PLANT TRANSFER_STRUKTUR TRANSFER_PELAT '
                                         'HARGA_PASOK_STRUKTUR HARGA_PASOK_PELAT PERSEDIAAN_PLANT ASET_KONTRAK_PRECAST'.split()]}
TOTAL.update({E2+'HC_STASIUN': '', E2+'HC_HARIAN': ''})
FORMAT = {K+'JAM_MESIN_UNIT': '0.000', K+'JAM_ORANG_UNIT': '0.000', K+'MIX_DESIGN': '#,##0.000', K+'ENERGI_UNIT': '0.00', K+'KOEF_ELEMEN': '#,##0.00',
          K+'TRANSFER_STRUKTUR': '#,##0.00', K+'TRANSFER_PELAT': '#,##0.00', K+'HARGA_PASOK_STRUKTUR': '#,##0.00', K+'HARGA_PASOK_PELAT': '#,##0.00',
          K+'VOL_DITERIMA': '#,##0.00', K+'PASOK_STRUKTUR': '#,##0.00', K+'PASOK_PELAT': '#,##0.00', K+'LINI': '0', K+'SHIFT_HARI': '0', K+'JAM_PER_SHIFT': '0',
          K+'ORANG_PER_LINI': '0', E2+'HC_STASIUN': '0', E2+'HC_HARIAN': '0', K+'BAURAN_MUTU_TINGGI': '0.0%', K+'UTIL_PLANT': '0.0%'}
LABEL = {K+'PORSI_INTERNAL_PASOK': 'Porsi kanal pasokan ke kontrak sendiri yang dieliminasi', E7+'HARGA_LOKAL': 'Harga beli material (elemen: diisi sebesar HPP per unit plant)'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: plant beton siap pakai dan precast (produksi diskret) dan kontrak pasang precast (persentase penyelesaian). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Basis upah per stasiun dan per item, dan kelas pemilik per kontrak, diisi di masukan (isian teks dan daftar anggota), bukan di lembar ini.',
 'Satuan produk: beton siap pakai m3, precast unit. Bahan: semen dan agregat ton, admixture liter, besi kg.',
 'Plant memasok elemen precast ke kontrak sendiri. Volume pasok = pemakaian elemen di kontrak; harga jual internal = harga transfer = HPP per unit plant.',
 'Penjualan internal itu dieliminasi dari pendapatan, beban pokok, piutang, PPN, dan utang bahan. Elemen masuk biaya kontrak lewat pembelian material kontrak.',
 'Harga beli elemen di kontrak diisi tangan sebesar HPP per unit plant: registry belum punya baris yang mengisinya (lihat CATATAN-PAKET).',
 'Biaya SDM langsung, SDM pabrik, dan penyusutan pabrik lapis umum dibagi ke plant dan kontrak menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Biaya kirim plant dipikul engine plant sebagai beban penjualan khusus; tarif kirim lapis umum dikosongkan supaya tidak terhitung dua kali.',
 'Shift tambahan pencetakan precast terbuka bila jam mesin melebihi jam shift dasar. Overhead tetap dibebankan sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Pendapatan kontrak menurut persentase penyelesaian; nilai kontrak infrastruktur dari RAP dan markup, sehingga ikut bergerak dengan harga transfer elemen.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, TANGGAL=TANGGAL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E2M, S2, MM.spek(E2M, 'JUAL_KHUSUS')), (E7M, S7, MM.spek(E7M))], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-47 fase 6, mesin hitung berdimensi')
