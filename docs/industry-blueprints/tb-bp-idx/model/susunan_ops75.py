"""Susunan workbook OPS-75 (pemegang konsesi infrastruktur rekaan: jalan tol, jalur rel, dan bandara; tarif lalu lintas, aeronautika,
sewa komersial dan bagi hasil omzet, pendapatan konstruksi, kompensasi): lapis khusus dan skenario, di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (bagian dasar apa adanya, ditambah
blok PILIHAN konsesi `E5.KONSESI` yang pertama kali dihidupkan paket ini). Perluasan rangka tiga laporan memakai `perluas` dari
susunan_ops40.py, sama dengan paket E5 lain, lalu `E5.konsesi_luas`.
Skenario: data REKAAN tiga bulan `backtest/OPS-75/masukan` (skenario_ops75/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'PEMEGANG KONSESI INFRASTRUKTUR REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS75.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'LAJUR_KM', K+'KAP_TERMINAL', K+'RUANG_SEWA', K+'PUTARAN_HARI', K+'UTIL_NORMAL']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'LALIN_DIMINTA', K+'MIN_TAGIH_KONTRAK', K+'TARIF_LAMA', K+'TARIF_USUL', K+'SELISIH_TARIF_TUNDA', K+'DISKON_LANGGANAN', K+'KEBOCORAN_PCT']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'OMZET_PER_RUANG', K+'PERSEN_OMZET']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'TERIMA_MUKA_KANAL', K+'MASA_MUKA_KANAL', K+'JAMINAN_TERIMA', K+'JAMINAN_KEMBALI', K+'HARI_TAGIH_KOMERSIAL']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_UNIT', K+'JAM_ALAT_UNIT']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'PAKAI_MATERIAL', K+'HARGA_MATERIAL', K+'ENERGI_PER_UNIT', K+'HARGA_ENERGI_OPS']),
 ('Asumsi', 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K + x for x in 'LISTRIK_FASILITAS AIR_FASILITAS PEML_ALAT_RUTIN PEML_JALAN_REL KEAMANAN_KEBERSIHAN KESELAMATAN_LAYANAN ASURANSI_ASET'.split()]),
 ('Asumsi', 'KONSESI', '^', [K + x for x in '''MODE_AKUNTANSI PORSI_JAMINAN BIAYA_SERTIFIKAT MARGIN_KONSTR PORSI_KANAL_KONSTRUKSI HARI_UTANG_KONTRAKTOR TARIF_BUNGA_KAPITAL
                              KEWAJIBAN_TETAP PORSI_LALIN_KONSESI SISA_LALIN_PROYEKSI SISA_BULAN_MASA SUKU_EFEKTIF PEMBAYARAN_KETERSEDIAAN PERSEN_BAGI_HASIL TARIF_AKRESI BAYAR_TETAP
                              ESTIMASI_BESAR SIKLUS_PEML DISKONTO_PEML PEKERJAAN_BESAR KLAIM_KOMP PORSI_KANAL_KOMPENSASI TERIMA_KOMP HARI_LANGGAR DENDA_PER_HARI
                              PERSEN_BIAYA_PENERBIT'''.split()]),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', None, [K+'LALIN_TOTAL', K+'UTILISASI_KAP', K+'KOMPOSISI_GOLONGAN', K+'OKUPANSI_KOMERSIAL']),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'TARIF_BERLAKU', K+'KENAIKAN_TARIF']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'TOL AERO KOMERSIAL PDPT_KONSTRUKSI KOMPENSASI'.split()] + [K+'F_PIUT_PENERBIT', K+'F_MUKA', K+'F_CKPN'])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_' + x for x in 'OPERASI PEML_RUTIN PEML_PERIODIK BIAYA_BAYAR BEBAN_KONSTRUKSI AMORT BAGI_HASIL DENDA'.split()])),
 ('Konsesi', 'KOMPENSASI, DENDA, DAN BIAYA PEMBAYARAN', ('POS LAPORAN KONSESI', [K + 'F_' + x for x in 'ADP HAK ASET_KEUANGAN PIUT_KOMP LIAB_KONSESI PROVISI BUNGA_EFEKTIF AKRESI_PROVISI AKRESI_LIAB'.split()]
                                                                     + [K+'SISA_MASA', K+'MEMO_KONSTRUKSI', K+'MEMO_AKRESI', K+'PROVISI_TAHUN', K+'BIAYA_PER_UKURAN'])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER UNIT LALU LINTAS', [K+'TARIF_RATA_TERTIMBANG', K+'KOMERSIAL_PER_UNIT', K+'KOMPENSASI_PER_UNIT', K+'BUNGA_PER_UNIT', B(K+'YIELD_UNIT', tebal=1),
                                                                        K+'OPERASI_PER_UNIT', K+'AMORT_PER_UNIT', K+'BIAYA_UNIT', B(K+'LABA_KOTOR_UNIT', tebal=1), K+'PERSEN_BAGI_EFEKTIF',
                                                                        K+'PEML_RUTIN_LAJUR'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
HIDUP = set()
SARING = {}
KOSONG_SEL = {K+'TARIF_USUL', K+'SISA_LALIN_PROYEKSI', K+'SISA_BULAN_MASA'}     # kosong berarti tanpa usulan / belum beroperasi, bukan nol: diuji ISBLANK per sel
BULANAN = {'L1.8.PROMOSI_DASAR', K+'LALIN_DIMINTA', K+'MIN_TAGIH_KONTRAK', K+'TARIF_USUL', K+'HARGA_MATERIAL', K+'TERIMA_MUKA_KANAL', K+'JAMINAN_TERIMA', K+'JAMINAN_KEMBALI',
           K+'BIAYA_SERTIFIKAT', K+'KEWAJIBAN_TETAP', K+'SISA_LALIN_PROYEKSI', K+'SISA_BULAN_MASA', K+'PEMBAYARAN_KETERSEDIAAN', K+'BAYAR_TETAP', K+'PEKERJAAN_BESAR',
           K+'KLAIM_KOMP', K+'TERIMA_KOMP', K+'HARI_LANGGAR', K+'ESTIMASI_BESAR', E+'UNIT_TUTUP'}
_ue = 'TARIF_RATA_TERTIMBANG KOMERSIAL_PER_UNIT KOMPENSASI_PER_UNIT BUNGA_PER_UNIT YIELD_UNIT OPERASI_PER_UNIT AMORT_PER_UNIT BIAYA_UNIT LABA_KOTOR_UNIT PERSEN_BAGI_EFEKTIF PEML_RUTIN_LAJUR'
TOTAL = dict({K + x: 'rumus' for x in _ue.split() + ['UTILISASI_KAP', 'KOMPOSISI_GOLONGAN', 'OKUPANSI_KOMERSIAL', 'BIAYA_PER_UKURAN']},
             **{K + x: 'jumlah' for x in 'LALIN_DIMINTA LALIN_TOTAL MEMO_KONSTRUKSI MEMO_AKRESI'.split()})
TOTAL.update({K+'SISA_LALIN_PROYEKSI': '', K+'SISA_BULAN_MASA': '', K+'SISA_MASA': '', K+'TARIF_BERLAKU': '', K+'KENAIKAN_TARIF': '', K+'MIN_TAGIH_KONTRAK': 'jumlah',
              K+'PROVISI_TAHUN': '', K+'HARI_LANGGAR': 'jumlah'})
FORMAT = {K+'JAM_ORANG_UNIT': '0.0000', K+'JAM_ALAT_UNIT': '0.0000', K+'PAKAI_MATERIAL': '0.0000', K+'ENERGI_PER_UNIT': '0.00', K+'PUTARAN_HARI': '#,##0',
          K+'SISA_LALIN_PROYEKSI': '#,##0', K+'SISA_BULAN_MASA': '0', K+'SIKLUS_PEML': '0', K+'HARI_LANGGAR': '0', K+'HARI_UTANG_KONTRAKTOR': '0', K+'MASA_MUKA_KANAL': '0',
          K+'HARI_TAGIH_KOMERSIAL': '0', K+'SISA_MASA': '0', K+'LALIN_TOTAL': '#,##0', K+'PERSEN_OMZET': '0.00%', K+'TARIF_RATA_TERTIMBANG': '#,##0.00',
          K+'KOMERSIAL_PER_UNIT': '#,##0.00', K+'KOMPENSASI_PER_UNIT': '#,##0.00', K+'BUNGA_PER_UNIT': '#,##0.00', K+'YIELD_UNIT': '#,##0.00', K+'OPERASI_PER_UNIT': '#,##0.00',
          K+'AMORT_PER_UNIT': '#,##0.00', K+'BIAYA_UNIT': '#,##0.00', K+'LABA_KOTOR_UNIT': '#,##0.00', E+'LUAS_UNIT': '#,##0'}
LABEL = {
 E+'KAP_BULAN': 'Kapasitas per bulan (transaksi, penumpang, m2-hari)', E+'PERMINTAAN_BP': 'Lalu lintas atau sewa diminta setelah skenario', E+'TERJUAL': 'Lalu lintas dilayani atau ruang tersewa',
 E+'TAGIH': 'Lalu lintas atau ruang ditagih', E+'DITOLAK': 'Lalu lintas ditolak karena penuh', E+'VOL_OUTPUT_T': 'Lalu lintas atau ruang tersewa per tipe',
 E+'UNIT_TERSEDIA': 'Lajur-km, unit terminal, atau m2 tersedia', E+'PDPT_KOTOR': 'Pendapatan kotor tarif dan sewa', E+'PDPT_NETO': 'Pendapatan bersih tarif dan sewa',
 E+'TARIF_NETO': 'Tarif bersih per unit dilayani', E+'REVPAR': 'Pendapatan per unit kapasitas', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per kanal (tanpa konstruksi dan kompensasi)',
 E+'BIAYA_TERJUAL': 'Biaya per unit dilayani', E+'BIAYA_TERSEDIA': 'Biaya per unit kapasitas', E+'MARGIN_T': 'Laba kotor per unit dilayani',
 E+'POOL_AIR_TARIF': 'Air dan utilitas fasilitas per unit dilayani', E+'POOL_AIR_GERAK': 'Air dan utilitas fasilitas, mengikuti unit dilayani',
 E+'KLAIM': 'Transaksi tanpa bayar dan kartu gagal', E+'DISKON': 'Potongan langganan dan program', E+'SALDO_DEPOSIT': 'Jaminan sewa penyewa',
 A+'PDPT': 'Pendapatan tarif, aeronautika, dan sewa', A+'LAYANAN': 'Bagi hasil omzet penyewa', A+'HPP': 'Beban pokok operasi',
 A+'N_DEPOSIT': 'Jaminan sewa penyewa', A+'K_DEPOSIT': 'Jaminan sewa penyewa',
 C+'KAP': 'Lalu lintas atau ruang ditagih di atas kapasitas', C+'TOLAK': 'Lalu lintas ditolak karena penuh',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: transaksi atau kereta-km per lajur-km, penumpang per unit terminal, m2-hari untuk ruang komersial. Permintaan di atas kapasitas dipenuhi pro rata.',
 'Tarif berlaku = tarif usulan bila diisi pada bulan itu, selain itu tarif lama. Maret: penyesuaian tarif tol 5%.',
 'Ruang komersial ditagih paling sedikit minimum kontrak; bagi hasil omzet = ruang tersewa x omzet per m2-hari x persen bagi hasil.',
 'Konsesi jalan tol: aset takberwujud, diamortisasi menurut porsi lalu lintas terhadap sisa lalu lintas proyeksi. Lalu lintas engine mencakup seluruh tipe, termasuk m2-hari ruang komersial.',
 'Konsesi jalur rel: aset keuangan; pendapatan konstruksi seluruhnya menjadi piutang konsesi berbunga efektif, dikurangi pembayaran ketersediaan.',
 'Konsesi bandara: campuran (40% dijamin pemberi konsesi); terminal baru masih dibangun (sisa lalu lintas kosong, belum diamortisasi); bunga pinjaman dikapitalisasi atas saldo hak awal bulan.',
 'Provisi pemeliharaan besar = estimasi siklus / panjang siklus per bulan, ditambah akresi; pekerjaan besar Februari memakai provisi. Februari: 12 lajur-km ditutup untuk pelapisan ulang.',
 'Februari: utilisasi total di bawah utilisasi normal; sebagian biaya tetap menjadi kapasitas menganggur.',
 'Aset keuangan konsesi disajikan di aset tidak lancar, tetapi perubahannya tetap di arus kas operasi seperti ekspor engine. Penambahan hak konsesi di arus kas investasi.',
 'Baris aktual (rekap gerbang, settlement penerbit, pencacah, buku besar, rent roll, estimasi teknis) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi dan cek konsesi (porsi kanal, komisi, model akuntansi, saldo negatif, akhir masa, bunga dikapitalisasi) adalah peringatan dan tidak masuk jumlah cek.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_b, _bl = U.rangka(E5.PENDAPATAN + E5.PENDAPATAN_KONSESI, E5.BEBAN_POKOK + E5.BEBAN_POKOK_KONSESI, E5.PERSEDIAAN, E5.BEBAN_JUAL_LAIN)
_rangka = dict(BARIS=_b, BLOK=_bl)
_n, _sisip, _blok, _lain = perluas(_b, E5.ASET_LANCAR_LAIN + E5.ASET_LANCAR_KONSESI, E5.LIAB_LAIN + E5.LIAB_KONSESI, E5.PL_LAIN + E5.PL_KONSESI)
E5.konsesi_luas(_b, _n, _sisip)
_luas = dict(_lain, BARIS=_n, SISIP=_sisip, SISIP_BLOK=_blok)
_khusus = dict(SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, HIDUP=HIDUP, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, E5, _luas, E5.KONSESI, _khusus))
LEBUR.discard('L1.15.KEUANGAN')                     # ditampilkan sebagai subtotal di Laba Rugi
BUKA_RUMUS.discard('L1.13.AKUM_OCI')                # saldo pembukanya isian, seperti modal dan saldo laba


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-75 fase 6, mesin hitung berdimensi')
