"""Susunan workbook OPS-40 (gudang berpendingin rekaan): lapis khusus dan skenario, di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py.
Skenario: back test tiga bulan `backtest/OPS-40/masukan`, yang punya kunci hitung tangan.

Bagian `perluas` menambah pos lapis umum yang belum ada di rangka susunan_umum (beban umum lain, alokasi biaya bersama,
provisi, pajak tangguhan, penghasilan komprehensif lain) dan pos engine di luar rangka dasar. Isinya tidak menyebut
OPS-40; kandidat pindah ke susunan_umum setelah paket lain memakainya.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, R, T, G, SW
from datetime import date

ENTITAS = 'GUDANG BERPENDINGIN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS40.'
E = 'L2.E5.'


# ---------- perluasan rangka tiga laporan (tidak menyebut lapis khusus)
UMUM_LAIN = [('UTIL', 'UTIL_KANTOR', 'Listrik dan air kantor'), ('KOMUNIKASI', 'KOMUNIKASI', 'Telepon dan internet'), ('PERJALANAN', 'PERJALANAN', 'Perjalanan dinas'),
             ('IZIN', 'IZIN', 'Perizinan dan retribusi'), ('ASURANSI', 'ASURANSI', 'Asuransi non-pabrik'), ('TI', 'TI', 'Langganan perangkat lunak dan TI'),
             ('PEML_KANTOR', 'PEML_KANTOR', 'Pemeliharaan kantor dan kendaraan'), ('REPRESENTASI', 'REPRESENTASI', 'Jamuan dan representasi'), ('SUMBANGAN', 'SUMBANGAN', 'Sumbangan dan CSR'),
             ('BANK', 'BANK', 'Biaya administrasi bank'), ('LAIN_UMUM', 'LAIN_UMUM', 'Beban umum lainnya')]


def perluas(b, aset_lancar=(), liab=(), pl_lain=()):
    """Dari baris rangka `b`, buat baris pengganti dan sisipan untuk pos di luar rangka dasar.
    aset_lancar: [(kode, rumus, label)] menjadi L1.90.<kode>; liab: menjadi L1.90.N_<kode>; pl_lain: menjadi L1.90.<kode>."""
    tambah = lambda i, ekor: dict(b[i], rumus=b[i]['rumus'] + ''.join(' + ' + x for x in ekor))
    n = {}
    # beban umum
    for k, r, lab in UMUM_LAIN: n[A + k] = R(f'JUMLAH_d(L1.10.{r}[d])', lab)
    n[A+'BERSAMA'] = R('L1.18.ALOKASI_DITERIMA', 'Alokasi biaya bersama')
    n['L1.15.BEBAN_UMUM'] = tambah('L1.15.BEBAN_UMUM', [A + k for k, _, _ in UMUM_LAIN] + [A+'BERSAMA'])
    # pendapatan (beban) lain-lain, beban keuangan, pajak tangguhan
    n[A+'PROVISI'] = R('L1.0.NOL - L1.12.PROVISI_BEBAN', 'Pembentukan provisi')
    for k, rm, lab in pl_lain: n[A + k] = R(rm, lab)
    n['L1.15.LAIN'] = dict(rumus=' + '.join([A+'LABA_ASET', A+'LAIN', A+'PROVISI'] + [A + k for k, _, _ in pl_lain]))
    n['L1.15.EBIT'] = dict(rumus='L1.15.LABA_KOTOR - L1.15.BEBAN_JUAL - L1.15.BEBAN_UMUM + L1.15.LAIN')
    n['L1.15.KEUANGAN'] = dict(rumus='L1.90.BUNGA + L1.90.BUNGA_SEWA - L1.90.JASA_GIRO')
    n['L1.15.LSP'] = dict(rumus='L1.15.EBIT - L1.15.KEUANGAN')
    n[A+'TANGGUHAN_SALDO'] = R('L1.13.PAJAK_TANGGUHAN_SALDO', 'Aset (liabilitas) pajak tangguhan neto', arus_saldo='SALDO')
    n['L1.13.PAJAK_TANGGUHAN'] = dict(rumus='AWAL(L1.90.TANGGUHAN_SALDO) - L1.90.TANGGUHAN_SALDO')
    n['L1.15.LABA_BERSIH'] = dict(rumus='L1.15.LSP - L1.90.PPH - L1.13.PAJAK_TANGGUHAN')
    # neraca
    for k, rm, lab in aset_lancar: n[A + k] = R(rm, lab)
    n[A+'N_LANCAR'] = tambah(A+'N_LANCAR', [A + k for k, _, _ in aset_lancar])
    n[A+'N_TANGGUHAN'] = R('L1.90.TANGGUHAN_SALDO', 'Aset pajak tangguhan')
    n[A+'N_TAKLANCAR'] = tambah(A+'N_TAKLANCAR', [A+'N_TANGGUHAN'])
    liab = [('PROVISI', 'L1.12.PROVISI', 'Provisi')] + list(liab)
    for k, rm, lab in liab: n[A + 'N_' + k] = R(rm, lab)
    n['L1.15.TOTAL_LIAB'] = tambah('L1.15.TOTAL_LIAB', [A + 'N_' + k for k, _, _ in liab])
    n['L1.15.EKUITAS'] = dict(rumus='L1.13.MODAL + L1.13.SALDO_LABA + L1.13.AKUM_OCI')
    # arus kas operasi
    n[A+'K_TANGGUHAN'] = R('L1.13.PAJAK_TANGGUHAN', 'Pajak tangguhan')
    for k, _, lab in aset_lancar: n[A + 'K_' + k] = R(f'AWAL({A}{k}) - {A}{k}', lab)
    for k, _, lab in liab: n[A + 'K_' + k] = R(f'{A}N_{k} - AWAL({A}N_{k})', lab)
    n[A+'K_OCI'] = R('L1.13.OCI_UKUR_ULANG', 'Pengukuran kembali imbalan kerja')
    kas = [A+'K_TANGGUHAN'] + [A + 'K_' + k for k, _, _ in aset_lancar] + [A + 'K_' + k for k, _, _ in liab] + [A+'K_OCI']
    n['L1.15.AK_OPERASI'] = tambah('L1.15.AK_OPERASI', kas)
    sisip = [
     ('Asumsi', 'SDM', 'L1.9.BAYAR_PESANGON', ['L1.9.UKUR_ULANG']),
     ('Asumsi', 'BEBAN JUAL DAN UMUM', 'L1.10.ATK_DASAR', [f'L1.10.{r}_DASAR' for _, r, _ in UMUM_LAIN] + ['L1.18.BIAYA_BERSAMA', 'L1.18.PORSI_ENTITAS']),
     ('Asumsi', 'BEBAN JUAL DAN UMUM', None, ['L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI']),
     ('Asumsi', 'PAJAK', None, ['L1.13.PAJAK_TANGGUHAN_SALDO']),
     ('Asumsi', 'SALDO AWAL', 'AWAL:L1.11.AKUM', SW('L1.11.ADP', 'L1.12.ROU', 'L1.13.PAJAK_TANGGUHAN_SALDO')),
     ('Asumsi', 'SALDO AWAL', 'AWAL:L1.9.UTANG_THR', SW('L1.9.UTANG_BONUS')),
     ('Asumsi', 'SALDO AWAL', 'AWAL:L1.13.SALDO_PPN', SW('L1.13.UTANG_PPH')),
     ('Asumsi', 'SALDO AWAL', 'AWAL:L1.9.LIAB_IMBALAN', SW('L1.12.PROVISI')),
     ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PINJAMAN', SW('L1.12.LIAB_SEWA')),
     ('Asumsi', 'SALDO AWAL', None, SW('L1.13.AKUM_OCI')),
     ('SDM dan Beban', 'BEBAN UMUM', 'L1.10.ATK', [f'L1.10.{r}' for _, r, _ in UMUM_LAIN]),
     ('SDM dan Beban', 'BEBAN UMUM', None, ['L1.18.ALOKASI_DITERIMA']),
     ('Laba Rugi', 'BEBAN UMUM DAN ADMINISTRASI', A+'ATK', [A + k for k, _, _ in UMUM_LAIN]),
     ('Laba Rugi', 'BEBAN UMUM DAN ADMINISTRASI', A+'PREPAID', [A+'BERSAMA']),
     ('Laba Rugi', 'PENDAPATAN LAIN', A+'LAIN', [A+'PROVISI'] + [A + k for k, _, _ in pl_lain] + [B('L1.15.LAIN', 'Jumlah pendapatan (beban) lain-lain', **T)]),
     ('Laba Rugi', 'KEUANGAN', A+'JASA_GIRO', [B('L1.15.KEUANGAN', **T)]),
     ('Laba Rugi', 'KEUANGAN', A+'PPH', ['L1.13.PAJAK_TANGGUHAN']),
     ('Neraca', 'ASET', A+'N_MUKA', [A + k for k, _, _ in aset_lancar]),
     ('Neraca', 'ASET', A+'N_ROU', [A+'N_TANGGUHAN']),
     ('Neraca', 'LIABILITAS', A+'N_IMBALAN', [A + 'N_' + k for k, _, _ in liab]),
     ('Neraca', 'EKUITAS', 'L1.13.SALDO_LABA', ['L1.13.AKUM_OCI']),
     ('Arus Kas', 'OPERASI', A+'K_IMBALAN', kas),
    ]
    blok = [
     ('Laba Rugi', 'KEUANGAN', ('PENGHASILAN KOMPREHENSIF LAIN', ['L1.13.OCI_UKUR_ULANG', B('L1.13.OCI', **T), B('L1.15.LABA_KOMPREHENSIF', 'LABA KOMPREHENSIF', **G)])),
     ('MK dan Pajak', 'PPH BADAN', ('PAJAK TANGGUHAN DAN PROVISI', [A+'TANGGUHAN_SALDO', 'L1.12.PROVISI'])),
     ('MK dan Pajak', 'PAJAK TANGGUHAN DAN PROVISI', ('MODAL KERJA', ['L1.15.MK_ASET', 'L1.15.MK_LIAB'])),
    ]
    lain = dict(BUKA_TETAP={A+'TANGGUHAN_SALDO': 'L1.13.PAJAK_TANGGUHAN_SALDO'},
                BULANAN={'L1.9.UKUR_ULANG', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.13.PAJAK_TANGGUHAN_SALDO'},
                TOTAL={'L1.13.PAJAK_TANGGUHAN_SALDO': 'akhir'},
                LABEL={'L1.18.ALOKASI_DITERIMA': 'Alokasi biaya bersama', 'L1.15.KEUANGAN': 'Beban keuangan bersih', 'L1.15.MK_ASET': 'Aset modal kerja', 'L1.15.MK_LIAB': 'Liabilitas modal kerja'})
    return n, sisip, blok, lain


# ---------- lapis khusus
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'POSISI_FISIK', K+'POSISI_TUTUP', K+'LUAS_POSISI']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'PALET_DIMINTA', K+'MINIMUM_CHARGE', K+'POSISI_SEWA_TETAP', K+'TARIF_PALET_HARI', K+'SEWA_AREA_BULAN', K+'DISKON_KONTRAK', K+'KLAIM_SUHU_PCT', K+'KLAIM_HILANG_PCT']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'LAMA_SIMPAN', K+'PORSI_BLAST', K+'KG_PER_PALET', K+'JASA_TAMBAHAN_POSISI', K+'TARIF_HANDLING_MASUK', K+'TARIF_HANDLING_KELUAR', K+'TARIF_BLASTING', K+'TARIF_JASA_TAMBAHAN']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_PALET', K+'JAM_KOMPRESOR', K+'KG_BATCH', K+'JAM_BATCH']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'REFRIGERAN_POSISI_HARI', K+'PEMBUNGKUS_PALET', K+'KWH_POSISI_HARI', K+'KWH_PER_KG_BLAST', K+'TARIF_LISTRIK']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', E+'TOLAK_PCT', [K+'MIN_EFEKTIF']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'TARIF_EFEKTIF', K+'KLAIM_TOTAL_PCT']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', None, [K+'PDPT_HILANG']),
 ('Penjualan', 'LAYANAN TAMBAHAN', '^', [K+'RASIO_MASUK', K+'RASIO_KELUAR', K+'KG_BLAST_POSISI_HARI']),
 ('Operasi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_POSISI_HARI', K+'KG_PER_JAM_BLAST', K+'JAM_BLAST_POSISI_HARI', K+'JAM_ALAT_GUDANG']),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', None, [K+'PDPT_PALET_HARI', K+'BIAYA_TETAP_PALET_HARI', K+'KLAIM_PALET_HARI']),
]
SISIP_BLOK = [
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_BEBAN_' + x for x in 'LISTRIK TENAGA PERBAIKAN PENY'.split()])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026', 'PER UNIT-WAKTU TERJUAL': 'PER PALET-HARI TERJUAL'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + x for x in 'MARGIN_PALET_HARI OKUPANSI_GUDANG PALET_HARI_DITOLAK RASIO_TOLAK BIAYA_PALET_HARI F_PDPT_SIMPAN F_PDPT_HANDLING F_MUKA F_PIUTANG'.split()}
PASANGAN = {('posisi palet dingin', 'pelanggan kontrak'), ('posisi palet dingin', 'pelanggan spot'), ('posisi palet beku', 'pelanggan kontrak'), ('posisi palet beku', 'pelanggan spot'),
            ('area dedicated', 'pelanggan dedicated')}                   # tipe x pelanggan yang dilayani
HIDUP = {K+'POSISI_TUTUP', K+'MINIMUM_CHARGE'}
SARING = {K+'MINIMUM_CHARGE': PASANGAN}
BULANAN = {K+'PALET_DIMINTA', K+'POSISI_TUTUP'}
_ue = 'PDPT_PALET_HARI BIAYA_TETAP_PALET_HARI KLAIM_PALET_HARI'.split()
TOTAL = dict({K + x: 'rumus' for x in _ue}, **{K+'PALET_DIMINTA': 'jumlah', K+'POSISI_TUTUP': '', K+'MIN_EFEKTIF': 'jumlah', K+'TARIF_EFEKTIF': '', K+'KLAIM_TOTAL_PCT': ''})
FORMAT = {K+'LUAS_POSISI': '#,##0.00', K+'KG_BATCH': '#,##0', K+'JAM_BATCH': '0', K+'LAMA_SIMPAN': '0', K+'PEMBUNGKUS_PALET': '0.0000', K+'KWH_PER_KG_BLAST': '0.0000',
          K+'REFRIGERAN_POSISI_HARI': '0.0000', K+'KWH_POSISI_HARI': '0.0000', K+'JASA_TAMBAHAN_POSISI': '0.0000', K+'JAM_KOMPRESOR': '0.0000', K+'JAM_ORANG_PALET': '0.0000',
          K+'KG_PER_JAM_BLAST': '#,##0', K+'KG_PER_PALET': '#,##0'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan dalam palet-hari', E+'PERMINTAAN_BP': 'Palet-hari diminta setelah skenario', E+'TERJUAL': 'Palet-hari terjual', E+'TAGIH': 'Palet-hari ditagih',
 E+'DITOLAK': 'Palet-hari ditolak karena penuh', E+'VOL_OUTPUT_T': 'Palet-hari terjual per tipe', E+'UNIT_TERSEDIA': 'Posisi tersedia', E+'LUAS_T': 'Luas tersedia per tipe',
 E+'PDPT_KOTOR': 'Pendapatan kotor penyimpanan', E+'PDPT_NETO': 'Pendapatan bersih penyimpanan', E+'TARIF_NETO': 'Tarif bersih per palet-hari terjual', E+'REVPAR': 'Pendapatan per palet-hari tersedia',
 E+'PDPT_NETO_KANAL': 'Pendapatan bersih per pelanggan', E+'BIAYA_TERJUAL': 'Biaya per palet-hari terjual', E+'BIAYA_TERSEDIA': 'Biaya per palet-hari tersedia', E+'MARGIN_T': 'Laba kotor per palet-hari terjual',
 E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per palet-hari terjual', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti palet-hari terjual',
 E+'JAM_ORANG_T': 'Jam orang dibutuhkan per tipe', A+'PDPT': 'Jasa penyimpanan', A+'LAYANAN': 'Handling, blasting, dan jasa tambahan', A+'HPP': 'Beban pokok penyimpanan',
 C+'KAP': 'Palet-hari ditagih di atas kapasitas', C+'TOLAK': 'Palet-hari ditolak karena penuh',
}
CATATAN = [
 'Data rekaan. Angka sama dengan back test OPS-40 yang punya kunci hitung tangan.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual adalah palet-hari per tipe posisi dan pelanggan. Permintaan di atas kapasitas tipe dipenuhi pro rata; sisanya ditolak.',
 'Palet-hari ditagih adalah yang lebih besar antara terjual dan minimum ditagih (minimum charge ditambah posisi disewa tetap kali hari jual).',
 'Tarif efektif adalah tarif per palet-hari ditambah sewa area tetap per posisi per bulan dibagi hari kalender.',
 'Volume handling, blasting, dan jasa tambahan mengikuti palet-hari terjual, lama simpan, dan porsi yang dibekukan cepat.',
 'Pembayaran di muka dibagi rata selama masanya mulai bulan penerimaan; tidak menambah pendapatan, mengurangi dasar tagihan.',
 'Seluruh biaya SDM langsung dibagi ke tipe posisi menurut jam orang. Bagian tetap overhead yang tidak terserap menjadi beban kapasitas menganggur.',
 'Listrik fasilitas dan air punya bagian yang mengikuti jam alat dan palet-hari terjual. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bahan bulan terakhir memakai pemakaian bulan itu sendiri.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-40 fase 6, mesin hitung berdimensi')
