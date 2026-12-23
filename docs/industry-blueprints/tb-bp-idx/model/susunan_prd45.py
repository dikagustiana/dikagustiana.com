"""Susunan workbook PRD-45 (tambang terbuka batubara atau bijih rekaan: penambangan dan angkutan oleh kontraktor, crushing dan
blending sendiri, pemuatan di pelabuhan sendiri): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py,
termasuk blok royalti, aset tetap kelolaan engine, dan provisi kelolaan engine (E3.ASET_LAIN).
Skenario: data REKAAN tiga bulan `backtest/PRD-45/masukan` (skenario_prd45/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd45.sh, uji_ubah_prd45.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3
from susunan_umum import A, B, R, T
from datetime import date

ENTITAS = 'TAMBANG TERBUKA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD45.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'PENJUALAN', '^', [K+'TARGET_JUAL', K+'HARGA_ACUAN', K+'KUALITAS_ACUAN', K+'KUALITAS_RENCANA', K+'KUALITAS_JUAL', K+'PREMI_KANAL']),
 ('Asumsi', 'PENJUALAN', None, [K+'TARIF_ROYALTI', K+'HARI_BAYAR_ROYALTI']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'HENTI_GALI', K+'HENTI_CRUSH', K+'HENTI_HAUL', K+'HENTI_LOAD', K+'KAP_NORMAL_L3']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_CRUSH', K+'JAM_HAUL', K+'JAM_LOAD', K+'JAM_ORANG_TAHAP', E+'ORANG_PER_LINI', E+'HC_HARIAN']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_GALI', K+'KOEF_LOWGRADE', K+'REND_CRUSH', K+'KOEF_FINES', K+'REND_HAUL', K+'REND_LOAD']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_JASA', K+'ANGKUT_TON']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'SOLAR_CRUSH', K+'LISTRIK_CRUSH']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'STRIP_RATIO', K+'TARIF_OB', K+'ESKALASI_BBM', K+'TARIF_GALI', K+'TARIF_ANGKUT']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_SOLAR', K+'HARGA_LISTRIK']),
 ('Asumsi', 'STOK', '^', [K+'HARI_ROM', K+'HARI_STOK_JADI', K+'SUSUT_OPNAME']),
 ('Penjualan', 'VOLUME', '^', [K+'DILUSI', K+'HARGA_DAFTAR']),
 ('Penjualan', 'VOLUME', None, [B(K+'VOL_JUAL_TOT', tebal=1)]),
 ('Produksi', 'MUTASI BAHAN', '^', [K+'OB_TON', K+'HARGA_JASA']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'BEBAN_ROYALTI', [K+'ROYALTI_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'DEPLESI_ASET_LAIN', [K+'TARIF_DEPLESI', K+'DEPLESI_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'BEBAN_PROVISI', [K+'TUTUP_TON', K+'RECL_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'AKRESI_LAIN', [K+'AKRESI_BULAN']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_KUOTA']),
]
SISIP_BLOK = [
 ('Asumsi', 'PENJUALAN', ('CADANGAN, KUOTA, DAN ANGKUT', [K+'CADANGAN_TON', K+'KUOTA_RKAB', K+'KAP_ANGKUT'])),
 ('Asumsi', 'STOK', ('PROPERTI TAMBANG DAN REKLAMASI', [K+'CAPEX_TAMBANG', K+'ESTIMASI_TUTUP', K+'LUAS_LAHAN', K+'REALISASI_RECL', K+'TARIF_AKRESI'])),
 ('Penjualan', 'VOLUME', ('BATAS VOLUME DAN CADANGAN', [K+'BATAS_VOLUME', K+'UMUR_CADANGAN'])),
 ('Unit Economics', '^', ('PER TON', [K+'HARGA_JUAL', K+'ENERGI_UNIT_RP', K+'PENGOLAHAN_TON', K+'ANGKUT_RP_TON', K+'ROYALTI_RP_TON', K+'DA_TON',
                                      B(K+'BIAYA_UNIT', **T), B(K+'MARGIN_UNIT', tebal=1), K+'REND_KUM'])),
]
URUT_BLOK = {'Asumsi': ['SKENARIO', 'PENJUALAN', 'CADANGAN, KUOTA, DAN ANGKUT', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM', 'RENDEMEN DAN PRODUK IKUTAN',
                        'PEMAKAIAN BAHAN DAN ENERGI', 'HARGA BAHAN DAN ENERGI', 'STOK', 'PROPERTI TAMBANG DAN REKLAMASI',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'UTANG_ROYALTI', K+'KAP_TERPAKAI', K+'VARIANS_TOTAL'} | {K + 'FSLI_' + x for x in '1 2 3 4 5 6 7 8 IKT PL'.split()}
SARING = {}
BULANAN = {K+'HARGA_ACUAN', K+'CADANGAN_TON', K+'STRIP_RATIO', K+'ESKALASI_BBM', K+'HARGA_SOLAR', K+'HENTI_GALI', K+'HENTI_CRUSH', K+'TARGET_JUAL',
           K+'CAPEX_TAMBANG', K+'LUAS_LAHAN', K+'REALISASI_RECL'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'HARGA_JUAL ENERGI_UNIT_RP PENGOLAHAN_TON ANGKUT_RP_TON ROYALTI_RP_TON DA_TON BIAYA_UNIT MARGIN_UNIT'.split()]}
TOTAL.update({K+'REND_KUM': '', K+'HARGA_DAFTAR': '', K+'DILUSI': '', K+'OB_TON': '', K+'HARGA_JASA': '', K+'TARIF_DEPLESI': '', K+'TUTUP_TON': '',
              K+'BATAS_VOLUME': '', K+'UMUR_CADANGAN': '', K+'VOL_JUAL_TOT': 'jumlah', K+'CEK_KUOTA': 'jumlah'})
FORMAT = {K+'JAM_CRUSH': '0.00000', K+'JAM_HAUL': '0.00000', K+'JAM_LOAD': '0.00000', K+'JAM_ORANG_TAHAP': '0.000', E+'ORANG_PER_LINI': '0', E+'HC_HARIAN': '0',
          K+'RESEP_JASA': '0.00', K+'ANGKUT_TON': '0.00', K+'SOLAR_CRUSH': '0.00', K+'LISTRIK_CRUSH': '0.00', K+'STRIP_RATIO': '0.00', K+'UMUR_CADANGAN': '0.0',
          K+'KUALITAS_ACUAN': '#,##0', K+'KUALITAS_RENCANA': '#,##0', K+'KUALITAS_JUAL': '#,##0', K+'TARIF_AKRESI': '0.00%', K+'LUAS_LAHAN': '#,##0',
          K+'BATAS_VOLUME': '#,##0', K+'CADANGAN_TON': '#,##0', K+'KUOTA_RKAB': '#,##0', K+'KAP_ANGKUT': '#,##0'}
LABEL = {A+'ROYALTI': 'Royalti dan iuran', A+'DEPLESI': 'Deplesi properti tambang', A+'PROVISI_ENGINE': 'Penambahan provisi reklamasi',
         A+'AKRESI': 'Akresi provisi reklamasi', A+'N_PROVISI_LAIN': 'Provisi reklamasi dan penutupan', A+'N_ASET_LAIN': 'Properti pertambangan',
         A+'K_ASET_LAIN': 'Pengembangan tambang', A+'K_PROVISI_LAIN': 'Provisi reklamasi dan penutupan',
         'AWAL:'+E+'SALDO_ASET_LAIN': 'Properti pertambangan', 'AWAL:'+E+'SALDO_PROVISI_LAIN': 'Provisi reklamasi dan penutupan'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk ton. Dua produk: kualitas utama dan blending kualitas rendah. Alir: penggalian, crushing dan blending, hauling ke pelabuhan, pemuatan.',
 'Penggalian dan pengupasan dikerjakan kontraktor: harga jasa per ton masuk = rasio pengupasan x tarif per bcm x (1 + eskalasi BBM) + tarif gali. Jasa tidak disimpan.',
 'Harga jual daftar = harga acuan x (kualitas jual / kualitas acuan) x (1 + penyesuaian kanal).',
 'Royalti = tarif x harga acuan x ton terjual; beban pokok tanpa persediaan. Utang royalti = beban bulan itu x hari bayar / hari kalender.',
 'Deplesi = (saldo properti awal + pengembangan) / cadangan tersisa x ton ROM. Reklamasi = sisa estimasi belum diprovisikan / cadangan x ton ROM.',
 'Akresi provisi masuk beban keuangan. Pencairan provisi mengurangi saldo provisi; kasnya keluar lewat arus kas operasi.',
 'Low grade dan fines dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk utama.',
 'Shift tambahan crushing terbuka bila jam mesin melebihi jam shift dasar. Biayanya melompat per shift.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Pembanding aktual (tiket timbang, survei, buku besar, sertifikat) tidak disusun: semua bulan BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E3.PENDAPATAN, E3.BEBAN_POKOK + E3.BEBAN_POKOK_ASET_LAIN, E3.PERSEDIAAN, E3.BEBAN_JUAL_LAIN),
                                                 **E3.TAMBAH_ASET_LAIN)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_BLOK=URUT_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN,
               FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E3, E3.ASET_LAIN, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-45 fase 6, mesin hitung berdimensi')
