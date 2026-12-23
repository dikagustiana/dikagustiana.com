"""Susunan workbook OPS-46 (jasa konstruksi rekaan: gedung dan perumahan, sipil jalan dan jembatan, MEP dan interior, design and build):
lapis khusus dan skenario, di atas lapis umum dan engine E7.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e7.py.
Skenario: back test tiga bulan `backtest/OPS-46/masukan`, yang punya kunci hitung tangan.
Pos memo lapis khusus yang galat di mesin (indeks biaya item, margin kotor proyek, margin VO: pembagi nol) tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e7 as E7, susunan_multi as MM
from susunan_umum import A, B, R, T, SW
from datetime import date

ENTITAS = 'JASA KONSTRUKSI REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS46.'
E = 'L2.E7.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KONTRAK DAN ANGGARAN', '^', [K+'VOL_TAKEOFF', K+'KOEF_AHS', K+'HARGA_AHS_BAHAN', K+'AHS_UPAH', K+'AHS_ALAT', K+'RAP_OVH_L3', K+'MARKUP_PENAWARAN', K+'POTONGAN_NEGOSIASI',
                                          K+'BULAN_TANDA_KONTRAK', K+'BULAN_SERAH_TERIMA_AKHIR']),
 ('Asumsi', 'PROGRES DAN PERUBAHAN PEKERJAAN', '^', [K+'KURVA_S_RENCANA', K+'VOL_VO_L3', K+'HARGA_VO_BARU', K+'VO_SAH_PCT_L3', K+'OVERRUN_SISA_L3', K+'MINGGU_TUNDA',
                                                     K+'BIAYA_PER_MINGGU']),
 ('Asumsi', 'TERMIN, UANG MUKA, RETENSI, DAN PEMELIHARAAN', '^', [K+'SKEMA_TERMIN', K+'UANG_MUKA_PCT', K+'RETENSI_PCT_KONTRAK', K+'GARANSI_PCT_L3', K+'CACAT_PHO', K+'BIAYA_PER_CACAT']),
 ('Asumsi', 'TENDER', '^', [K+'NILAI_DITAWAR_L3', K+'NILAI_DILEWATI_L3', K+'WIN_RATE_L3']),
 ('Asumsi', 'MATERIAL', '^', [K+'WASTE_PCT', K+'HARGA_BELI_MATERIAL', K+'HARI_STOK_LAPANGAN']),
 ('Asumsi', 'SUMBER DAYA, SUBKON, DAN SEWA ALAT', E+'HENTI_PCT', [K+'PORSI_ALAT_SEWA', K+'TARIF_SEWA_ALAT', K+'PORSI_SUBKON_L3', K+'HARGA_OPNAME_SUBKON']),
 ('Asumsi', 'TENAGA KERJA LAPANGAN', E+'JAM_HARI_ORANG', [K+'HARI_ORANG_UNIT', K+'JAM_ORANG_DARI_HARI', K+'TARIF_BORONG_ITEM']),
 ('Asumsi', 'SALDO AWAL', None, SW(K+'BUKU_PESANAN_TOTAL')),
 ('Kontrak', 'PEMELIHARAAN DAN KERUGIAN KONTRAK', E+'BEBAN_PEML', [K+'BIAYA_PERBAIKAN_CACAT']),
 ('Biaya Proyek', 'TENAGA KERJA DAN UPAH', E+'VOL_SENDIRI', [K+'PRODUKTIVITAS_TENAGA']),
 ('Biaya Proyek', 'BIAYA KONTRAK', '^', [K+'BIAYA_KETERLAMBATAN']),
 ('Unit Economics', 'PER PROYEK', None, [K+'MARGIN_RAB', K+'TURUN_MARGIN_RENCANA', K+'MARGIN_AKHIR', K+'FADE_MARGIN', K+'BIAYA_VO_TANPA_PDPT', K+'POSISI_KAS_PROYEK']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_PIPA_KONTRAK']),
]
SISIP_BLOK = [
 ('Unit Economics', 'PER PROYEK', ('BUKU PESANAN', [B(K+'BUKU_PESANAN_TOTAL', tebal=1), K+'BURN_RATE', K+'BOOK_TO_BILL'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
TANGGAL = {K+'BULAN_TANDA_KONTRAK', K+'BULAN_SERAH_TERIMA_AKHIR'}
BULANAN = {K+'KURVA_S_RENCANA', K+'VOL_VO_L3', K+'VO_SAH_PCT_L3', K+'MINGGU_TUNDA', K+'SKEMA_TERMIN', K+'CACAT_PHO', K+'NILAI_DITAWAR_L3', K+'NILAI_DILEWATI_L3',
           K+'HARGA_BELI_MATERIAL'}
TOTAL = {i: '' for i in [K + x for x in 'JAM_ORANG_DARI_HARI PRODUKTIVITAS_TENAGA MARGIN_RAB TURUN_MARGIN_RENCANA MARGIN_AKHIR FADE_MARGIN BURN_RATE BOOK_TO_BILL '
                                         'HARGA_BELI_MATERIAL'.split()]}
TOTAL.update({K+'BUKU_PESANAN_TOTAL': 'akhir', K+'POSISI_KAS_PROYEK': 'akhir', K+'BIAYA_VO_TANPA_PDPT': 'jumlah', K+'BIAYA_KETERLAMBATAN': 'jumlah',
              K+'BIAYA_PERBAIKAN_CACAT': 'jumlah', K+'CEK_PIPA_KONTRAK': 'jumlah', K+'VOL_VO_L3': 'jumlah', K+'MINGGU_TUNDA': 'jumlah', K+'CACAT_PHO': 'jumlah'})
FORMAT = {K+'KOEF_AHS': '0.0000', K+'VOL_TAKEOFF': '#,##0.00', K+'VOL_VO_L3': '#,##0.00', K+'HARI_ORANG_UNIT': '0.0000', K+'JAM_ORANG_DARI_HARI': '0.0000',
          K+'PRODUKTIVITAS_TENAGA': '#,##0.00', K+'BOOK_TO_BILL': '0.00', K+'MINGGU_TUNDA': '0.0', K+'CACAT_PHO': '#,##0', K+'HARI_STOK_LAPANGAN': '0'}
LABEL = {K+'HARGA_BELI_MATERIAL': 'Harga beli material', K+'BUKU_PESANAN_TOTAL': 'Buku pesanan total', 'AWAL:'+K+'BUKU_PESANAN_TOTAL': 'Buku pesanan total'}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-46 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Kelas pemilik per proyek dan basis upah per item (JAM, BORONG, BULANAN) diisi di daftar anggota, bukan di lembar ini.',
 'Nilai kontrak langsung yang diisi dipakai sebagai nilai kontrak awal; bila kosong, nilai kontrak awal = RAB dikurangi potongan negosiasi.',
 'Pendapatan diakui menurut persentase penyelesaian: biaya kontrak kumulatif dibagi estimasi biaya sampai selesai, paling tinggi 1.',
 'Termin, uang muka, dan retensi menjadi dasar piutang dan PPN keluaran; pendapatan tidak. Aset dan liabilitas kontrak dipisah per proyek.',
 'Uang muka diterima hanya di bulan kontrak ditandatangani; retensi ditagih hanya di bulan serah terima akhir.',
 'Persediaan material dinilai rata-rata tertimbang bulanan. Biaya material per proyek memakai harga rata-rata, bukan harga acuan anggaran.',
 'Pool listrik dan BBM, pemeliharaan alat, dan uji mutu punya bagian bertarif yang dibebankan langsung ke proyek. Hanya bagian dasar yang dipisah variabel-tetap dan terkena faktor serap.',
 'Uang muka pelanggan, uang muka pemasok, dan pajak tangguhan diisi sebagai saldo akhir bulan.',
 'Indeks biaya item, margin kotor proyek, dan margin VO tidak ditampilkan: pembaginya nol pada proyek atau item tanpa kegiatan.',
 'Pembanding aktual (opname, GL, kartu biaya) tidak ditampilkan karena semua bulan berstatus BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E7.PENDAPATAN, E7.BEBAN_POKOK, E7.PERSEDIAAN, E7.BEBAN_JUAL_LAIN), **E7.TAMBAH)))
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, TANGGAL=TANGGAL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL,
               LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E7, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])  # cek 'tetap' ikut Jumlah cek (Fase 7 paket 7)
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-46, mesin hitung berdimensi')
