"""Susunan workbook OPS-58 (kontraktor jasa pengeboran rekaan: rig darat dan rig lepas pantai dijual per hari rig; kode tagih tarif operasi,
tarif siaga, tarif pindah dan mobilisasi): lapis khusus dan skenario, di atas lapis umum dan engine E5.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e5.py (dipakai apa adanya).
Perluasan rangka tiga laporan memakai `perluas` dari susunan_ops40.py, sama dengan paket E5 lain.
Harga bahan valas: baris lapis khusus HARGA_BAHAN_USD (mengisi L2.E5.HARGA_USD) dan kurs L1.1.KURS ditempatkan di sini, seperti pola E7.
Skenario: data REKAAN tiga bulan `backtest/OPS-58/masukan` (skenario_ops58/tulis_masukan.py).
Paket ini TIDAK punya kunci hitung tangan. Baris AKTUAL lapis khusus dan baris CEK yang merujuknya tidak ditampilkan: semua bulan berstatus BP.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e5 as E5
from susunan_umum import A, B, C, T
from susunan_ops40 import perluas
from datetime import date

ENTITAS = 'KONTRAKTOR PENGEBORAN REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.OPS58.'
E = 'L2.E5.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS', '^', [K+'RIG_DIMILIKI', K+'RIG_PERAWATAN_BESAR', K+'HARI_HENTI_INSPEKSI', K+'HARI_RIG_PER_HARI', K+'UTIL_NORMAL']),
 ('Asumsi', 'PERMINTAAN DAN TARIF', '^', [K+'HARI_RIG_DIMINTA', K+'HARI_KONTRAK_SISA', K+'TARIF_HARIAN', K+'NPT_KONTRAKTOR', K+'SENGKETA_PCT']),
 ('Asumsi', 'LAYANAN TAMBAHAN', '^', [K+'LAYANAN_PER_HARI_RIG', K+'TARIF_LAYANAN_KONTRAK', K+'LAYANAN_DITOLAK_PCT']),
 ('Asumsi', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'PORSI_MOBILISASI_MUKA', K+'MASA_MOBILISASI', K+'HARI_BELUM_BERNOTA']),
 ('Asumsi', 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_ORANG_RIG', K+'JAM_ALAT_RIG']),
 ('Asumsi', 'BAHAN DAN ENERGI', '^', [K+'PAKAI_BAHAN_HARI_RIG', K+'PAKAI_BAHAN_LAYANAN', K+'HARGA_BAHAN_RP', K+'HARGA_BAHAN_USD', 'L1.1.KURS', K+'HARI_STOK_BAHAN']),
 ('Asumsi', 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'PEML_RIG_RUTIN', K+'BIAYA_MOBILISASI', K+'CAMP_KEAMANAN', K+'INSPEKSI_SERTIFIKASI', K+'ASURANSI_RIG',
                                                              K+'PORSI_BERSAMA_RIG']),
 ('Penjualan', 'KAPASITAS', None, [K+'KETERSEDIAAN_TEKNIS']),
 ('Penjualan', 'PERMINTAAN DAN OKUPANSI', None, [B(K+'HARI_RIG_TAGIH', tebal=1)]),
 ('Penjualan', 'PENDAPATAN KAPASITAS', '^', [K+'POTONGAN_HENTI_PCT']),
 ('Penjualan', 'LAYANAN TAMBAHAN', '^', [K+'TARIF_LAYANAN_NETO']),
 ('Penjualan', 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN ASET KONTRAK', '^', [K+'MOBILISASI_DITERIMA']),
 ('Cek', 'BATAS OPERASI', None, [K+'CEK_KONTRAK_CUKUP']),
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
]
SISIP_BLOK = [
 ('Penjualan', 'PENDAPATAN PER KANAL', ('PENDAPATAN MENURUT POS', [K + 'F_' + x for x in 'PDPT_TARIF LAYANAN POTONGAN_HENTI PEMBATAS KLAIM_DITOLAK'.split()])),
 ('Penjualan', 'PUNGUTAN ATAS NAMA PIHAK KETIGA', ('SALDO MENURUT POS', [K + 'F_' + x for x in 'PIUTANG TAGIHAN_BELUM LIAB_MOBILISASI PERSEDIAAN ASET_RIG'.split()])),
 ('Operasi', 'BEBAN POKOK', ('BEBAN POKOK MENURUT POS', [K + 'F_' + x for x in 'CREW BAHAN SUBKON PERAWATAN BEBAN_MOBILISASI PENY_RIG ASURANSI'.split()])),
 ('Unit Economics', 'PER UNIT-WAKTU TERJUAL', ('PER HARI RIG TERTAGIH', [K+'PDPT_PER_HARI_RIG', K+'TARIF_OPERASI', K+'RASIO_SIAGA_PINDAH', K+'LAYANAN_PER_HARI_PDPT', K+'POTONGAN_PCT_PDPT',
                                                                  K+'BIAYA_PER_HARI_RIG', B(K+'LABA_KOTOR_PER_HARI', tebal=1), K+'CREW_PER_HARI_RIG', K+'BAHAN_PER_HARI_RIG',
                                                                  K+'PERAWATAN_PER_HARI_RIG', K+'SUBKON_PER_HARI_RIG', K+'MOBILISASI_PER_HARI', K+'PENYUSUTAN_PER_HARI_RIG',
                                                                  K+'ASURANSI_PER_HARI_RIG', K+'BACKLOG'])),
]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K+'UTILISASI_RIG'}                         # sama dengan okupansi total engine
HIDUP = set()
SARING = {}
BULANAN = {K+'HARI_RIG_DIMINTA', K+'RIG_PERAWATAN_BESAR', K+'HARI_HENTI_INSPEKSI', K+'HARI_KONTRAK_SISA', K+'NPT_KONTRAKTOR', K+'HARGA_BAHAN_RP', K+'BIAYA_MOBILISASI',
           'L1.1.KURS', 'L1.8.PROMOSI_DASAR'}
_ue = ('PDPT_PER_HARI_RIG RASIO_SIAGA_PINDAH LAYANAN_PER_HARI_PDPT POTONGAN_PCT_PDPT BIAYA_PER_HARI_RIG LABA_KOTOR_PER_HARI CREW_PER_HARI_RIG BAHAN_PER_HARI_RIG '
       'PERAWATAN_PER_HARI_RIG SUBKON_PER_HARI_RIG MOBILISASI_PER_HARI PENYUSUTAN_PER_HARI_RIG ASURANSI_PER_HARI_RIG').split()
TOTAL = dict({K + x: 'rumus' for x in _ue + ['KETERSEDIAAN_TEKNIS']},
             **{K + x: 'jumlah' for x in 'HARI_RIG_DIMINTA HARI_RIG_TAGIH MOBILISASI_DITERIMA BIAYA_MOBILISASI'.split()})
TOTAL.update({K + x: '' for x in 'RIG_PERAWATAN_BESAR HARI_HENTI_INSPEKSI HARI_KONTRAK_SISA NPT_KONTRAKTOR POTONGAN_HENTI_PCT TARIF_LAYANAN_NETO TARIF_OPERASI BACKLOG CEK_KONTRAK_CUKUP'.split()})
TOTAL.update({'L1.1.KURS': ''})
FORMAT = {K+'NPT_KONTRAKTOR': '0.00%', K+'POTONGAN_HENTI_PCT': '0.00%', K+'SENGKETA_PCT': '0.00%', K+'LAYANAN_DITOLAK_PCT': '0.00%', K+'PORSI_MOBILISASI_MUKA': '0%',
          K+'UTIL_NORMAL': '0%', K+'PORSI_BERSAMA_RIG': '0%', K+'KETERSEDIAAN_TEKNIS': '0.00%', K+'RASIO_SIAGA_PINDAH': '0.00%', K+'POTONGAN_PCT_PDPT': '0.00%',
          K+'LAYANAN_PER_HARI_RIG': '0.00', K+'PAKAI_BAHAN_HARI_RIG': '#,##0.00', K+'PAKAI_BAHAN_LAYANAN': '0.00', K+'HARI_RIG_PER_HARI': '0.00', K+'MASA_MOBILISASI': '0',
          E+'LUAS_UNIT': '#,##0', E+'JAM_ORANG_UNIT': '0.00', E+'JAM_ALAT_UNIT': '0.00'}
LABEL = {
 E+'KAP_BULAN': 'Hari rig tersedia per bulan', E+'PERMINTAAN_BP': 'Hari rig diminta setelah skenario', E+'TERJUAL': 'Hari rig terjual per kode tagih',
 E+'TAGIH': 'Hari rig ditagih', E+'DITOLAK': 'Hari rig diminta yang tidak dapat dilayani', E+'VOL_OUTPUT_T': 'Hari rig terjual per kelas rig',
 E+'UNIT_TERSEDIA': 'Rig siap dijual', E+'HARI_JUAL': 'Hari dapat dijual per rig', E+'PDPT_KOTOR': 'Pendapatan kotor tarif harian',
 E+'DISKON': 'Potongan karena henti kontraktor', E+'KLAIM': 'Pembatas atas tagihan disengketakan', E+'PDPT_NETO': 'Pendapatan bersih tarif harian',
 E+'TARIF_NETO': 'Tarif bersih per hari rig', E+'REVPAR': 'Pendapatan per hari rig tersedia', E+'PDPT_NETO_KANAL': 'Pendapatan bersih per kode tagih',
 E+'BIAYA_TERJUAL': 'Biaya per hari rig terjual', E+'BIAYA_TERSEDIA': 'Biaya per hari rig tersedia', E+'MARGIN_T': 'Laba kotor per hari rig terjual',
 E+'POOL_AIR_TARIF': 'Air bersih lokasi per hari rig terjual', E+'POOL_AIR_GERAK': 'Air bersih lokasi, mengikuti hari rig terjual',
 E+'POOL_LISTRIK_TARIF': 'Listrik kamp per jam operasi rig', E+'POOL_PEML_ALAT_TARIF': 'Perawatan rig per jam operasi rig',
 E+'TERIMA_MUKA': 'Pendapatan mobilisasi diterima di muka', E+'DIAKUI_MUKA': 'Penerimaan mobilisasi di muka diperhitungkan', E+'SALDO_MUKA': 'Liabilitas kontrak mobilisasi',
 E+'ASET_KONTRAK': 'Pendapatan masih harus ditagih', E+'LUAS_UNIT': 'Luas lokasi sumur atau geladak per rig (m2)',
 A+'PDPT': 'Pendapatan jasa pengeboran tarif harian', A+'LAYANAN': 'Pendapatan layanan tambahan dan ditagih ulang', A+'HPP': 'Beban pokok jasa pengeboran',
 A+'HPP_LAYANAN': 'Beban pokok sub-kontrak dan sewa alat diteruskan', A+'N_MUKA_PLG': 'Liabilitas kontrak pendapatan mobilisasi', A+'K_MUKA_PLG': 'Liabilitas kontrak pendapatan mobilisasi',
 C+'KAP': 'Hari rig ditagih di atas kapasitas', C+'TOLAK': 'Hari rig diminta yang tidak dapat dilayani',
}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin hitung dan uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan jual: hari rig. Kode tagih (kanal) = tarif operasi, tarif siaga, tarif pindah dan mobilisasi. Permintaan di atas hari rig tersedia dipenuhi pro rata antarkode; sisanya tidak dilayani.',
 'Hari rig tersedia = (rig dimiliki - rig dalam perawatan besar) x (hari kalender - hari henti inspeksi) x hari rig per hari.',
 'Potongan henti kontraktor hanya atas tarif operasi = porsi jam henti kontraktor x pendapatan kotor. Tagihan disengketakan tidak diakui (pembatas pendapatan).',
 'Tarif layanan bersih = tarif kontrak x (1 - porsi ditolak operator). Klaim ditolak ditampilkan sebagai memo pengurang, sudah tercermin dalam tarif bersih.',
 'Penerimaan di muka mobilisasi = porsi di muka x pendapatan kotor kode pindah dan mobilisasi; diperhitungkan rata selama masanya mulai bulan diterima; mengurangi dasar tagihan, tidak menambah pendapatan.',
 'Biaya mobilisasi dan penyiapan lokasi dibebankan saat terjadi (pool area lokasi). Perawatan besar dan sertifikasi ulang dikapitalisasi lewat aset tetap.',
 'Harga mata bor dalam USD dikali kurs bulan itu. Porsi valas pinjaman, sewa, dan kas kosong: tidak ada revaluasi.',
 'Februari: satu rig darat sertifikasi ulang dan kontrak lepas pantai sepi; utilisasi di bawah normal sehingga sebagian biaya tetap menjadi kapasitas menganggur. Maret: rig darat penuh, sebagian permintaan tidak dilayani.',
 'Baris aktual (laporan harian dan faktur, buku besar, pemasok BBM, daftar hadir, register aset, faktur periode berikut) kosong di bulan rencana, sehingga cek pembandingnya tidak ditampilkan.',
 'Baris cek batas operasi (tidak dilayani, di atas kapasitas, jam orang, kecukupan hari kontrak) adalah peringatan dan tidak masuk jumlah cek.',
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
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-58 fase 6, mesin hitung berdimensi')
