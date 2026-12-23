"""Susunan workbook OPS-49 (rumah sakit umum rekaan, DUA ENGINE): rawat inap (engine E5, kapasitas tempat tidur per hari rawat)
dan layanan rawat jalan, penunjang, kamar operasi, dan farmasi (engine E8, jam tenaga layanan) dalam satu workbook: sheet per
engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e5.py dan
susunan_e8.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md). E5 di paket satu engine memakai
`perluas` (susunan_ops40); di paket multi-engine dinyatakan lewat daftar lengkapi setara (MM.spek). Skenario: data REKAAN tiga bulan
`backtest/OPS-49/masukan` (skenario_ops49/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin
dan uji ubah asumsi (uji_ops49.sh, uji_ubah_ops49.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan.

Baris PENJUALAN KE ENGINE LAIN milik E8 (`INTERNAL`, `HPP_INTERNAL`, = -L2.E8.IF_PDPT_INTERNAL) dibuang dari spek E8: di workbook
multi-engine eliminasi sudah dibuat sekali oleh susunan_multi (`ELIM_PDPT`/`ELIM_HPP` = -L2.IF.PDPT_INTERNAL, sama dengan rumus
registry L1.15.PENDAPATAN dan L1.15.HPP). Tanpa ini penjualan internal E8 dieliminasi dua kali (bukti: uji ubah kasus 2).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e5 as E5M, susunan_e8 as E8M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'RUMAH SAKIT UMUM REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E5, E8 = 'L3.OPS49.', 'L2.E5.', 'L2.E8.'
S5, S8 = 'Rawat Inap', 'Layanan'                 # sheet 'Asumsi Rawat Inap', 'Operasi Layanan', dan seterusnya
A5, A8 = 'Asumsi ' + S5, 'Asumsi ' + S8

SPEK5 = MM.spek(E5M)
SPEK8 = MM.spek(E8M)
for _k in ('pendapatan', 'beban_pokok'):         # eliminasi penjualan antar-engine cukup sekali (ELIM_PDPT/ELIM_HPP susunan_multi)
    SPEK8[_k] = [x for x in SPEK8[_k] if x[0] not in ('INTERNAL', 'HPP_INTERNAL')]

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # rawat inap (E5)
 (A5, 'KAPASITAS', '^', [K+'TEMPAT_TIDUR', K+'TT_TUTUP', K+'PUTARAN_HARI', K+'BOR_NORMAL']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'ADMISI', K+'ALOS', K+'HARI_RAWAT_MINTA', K+'TARIF_KAMAR', K+'DISKON_KAMAR', K+'TARIF_PAKET_KASUS', K+'KLAIM_DITOLAK',
                                    K+'GAP_TARIF', K+'SELISIH_KLAIM']),
 (A5, 'PERMINTAAN DAN TARIF', None, [E5+'PORSI_INTERNAL']),
 (A5, 'LAYANAN TAMBAHAN', '^', [K+'VISITE_PER_HARI', K+'TARIF_VISITE', K+'RASIO_JASA_VISITE']),
 (A5, 'JAM ORANG DAN JAM ALAT', '^', [K+'JAM_PERAWAT_HARI']),
 (A5, 'BAHAN DAN ENERGI', '^', [K+'BMHP_HARI', K+'HARGA_BMHP_BANGSAL', K+'HARI_STOK_BANGSAL', K+'ENERGI_HARI', K+'HARGA_ENERGI_RS']),
 (A5, 'OVERHEAD OPERASI, BAGIAN DASAR PER BULAN', '^', [K+'POOL_AIR_RS', K+'POOL_BANGUNAN_RS', K+'POOL_BERSIH_RS', K+'POOL_ASURANSI_RS']),
 (A5, 'SDM', None, [K+'JASA_VISITE']),
 ('Penjualan ' + S5, 'PERMINTAAN DAN OKUPANSI', E5+'OKUPANSI', [K+'BOR']),
 # layanan (E8)
 (A8, 'TENAGA LANGSUNG PER PERAN', '^', [K+'PORSI_PERAN', K+'JAM_KERJA_ORANG', K+'HARI_ABSEN_RS']),
 (A8, 'PERALATAN', '^', [K+'UNIT_ALAT_RS', K+'JAM_ALAT_HARI', K+'HENTI_ALAT_RS', K+'JAM_ALAT_LAYANAN']),
 (A8, 'PERMINTAAN, TARIF, DAN POTONGAN', '^', [K+'PERMINTAAN_LAYANAN', K+'DITOLAK_LAYANAN', K+'TARIF_LAYANAN_RS', K+'DISKON_LAYANAN', K+'TARIF_PAKET_LAYANAN',
                                               K+'KLAIM_DITOLAK_LAYANAN', K+'SELISIH_KLAIM_LAYANAN']),
 (A8, 'KONTRAK DAN PENAGIHAN', '^', [K+'HARI_BELUM_KLAIM']),
 (A8, 'JAM ORANG PER UNIT', '^', [K+'JAM_PER_LAYANAN']),
 (A8, 'BAHAN HABIS PAKAI', '^', [K+'PAKAI_LAYANAN_STD', K+'SUSUT_ED', K+'HARGA_OBAT_BMHP', K+'HARI_STOK_OBAT']),
 (A8, 'PERJALANAN DINAS, SUBKONTRAKTOR, DAN BIAYA LAIN', '^', [K+'RASIO_JASA_MEDIS', K+'JASA_MEDIS_UNIT']),
 (A8, 'POOL BIAYA LAYANAN, BAGIAN DASAR PER BULAN', '^', [K+'POOL_ALAT_MEDIS', K+'POOL_LISENSI_RS', K+'UTIL_NORMAL_RS']),
 ('Operasi ' + S8, 'PERALATAN', None, [K+'UTIL_OK']),
 # biaya bersama lapis umum dibagi ke dua engine
 ('Asumsi', 'SDM', None, [K+'PORSI_BERSAMA_E5', K+'PORSI_BERSAMA_E8']),
]
RINGKAS = [K+'PDPT_INAP', K+'ARPOB', K+'PDPT_JALAN', K+'PDPT_PENUNJANG', K+'PENGURANG_KLAIM', K+'JASA_MEDIS_TOTAL', K+'BIAYA_LAYANAN_TOTAL',
           K+'BIAYA_TETAP_LAYANAN', B(K+'MARGIN_LAYANAN', tebal=1), K+'PIUTANG_KLAIM']
SISIP_BLOK = [('Unit Economics', '^', ('RINGKASAN RUMAH SAKIT', RINGKAS))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
# Blok konsesi E5 tidak dipakai paket ini, tetapi ekspor E5 IF_ASET_TETAP_LAIN dan IF_BUNGA_DIKAPITALISASI (dirujuk lengkapi multi-engine)
# menjumlah baris berdimensi o. Mesin memberi o satu anggota hantu dari catatan DIMENSI L2.E5.KONSESI ('Anggota ditulis di lapis khusus'),
# bernilai 0 (CATATAN-PAKET.md). Workbook menulis bagian konsesi itu sebagai 0 dan tidak menampilkan baris konsesi.
LEBUR = {E5+'BLOK_ASET_TETAP', E5+'BLOK_BUNGA_KAP'}
BARIS = {E5+'BLOK_ASET_TETAP': dict(rumus='L1.0.NOL'), E5+'BLOK_BUNGA_KAP': dict(rumus='L1.0.NOL')}
HIDUP = {E5+'PORSI_INTERNAL', E8+'PORSI_INTERNAL'}   # kosong di skenario (tidak ada penjualan antar-engine), tetap tampil sebagai isian dan jalur eliminasi
BULANAN = {K+'ADMISI', K+'TT_TUTUP', K+'HARGA_BMHP_BANGSAL', K+'UNIT_ALAT_RS', K+'PERMINTAAN_LAYANAN', K+'DITOLAK_LAYANAN', K+'HARGA_OBAT_BMHP'}
_tarif = ('TEMPAT_TIDUR TT_TUTUP PUTARAN_HARI ALOS TARIF_KAMAR DISKON_KAMAR TARIF_PAKET_KASUS KLAIM_DITOLAK GAP_TARIF SELISIH_KLAIM VISITE_PER_HARI TARIF_VISITE '
          'RASIO_JASA_VISITE JASA_VISITE JAM_PERAWAT_HARI BMHP_HARI HARGA_BMHP_BANGSAL HARI_STOK_BANGSAL ENERGI_HARI HARGA_ENERGI_RS PORSI_PERAN JAM_KERJA_ORANG '
          'HARI_ABSEN_RS JAM_PER_LAYANAN UNIT_ALAT_RS JAM_ALAT_HARI HENTI_ALAT_RS JAM_ALAT_LAYANAN TARIF_LAYANAN_RS DISKON_LAYANAN TARIF_PAKET_LAYANAN '
          'KLAIM_DITOLAK_LAYANAN SELISIH_KLAIM_LAYANAN HARI_BELUM_KLAIM PAKAI_LAYANAN_STD SUSUT_ED HARGA_OBAT_BMHP HARI_STOK_OBAT RASIO_JASA_MEDIS JASA_MEDIS_UNIT').split()
TOTAL = {K + x: '' for x in _tarif}
TOTAL.update({K + x: 'jumlah' for x in 'ADMISI HARI_RAWAT_MINTA PERMINTAAN_LAYANAN DITOLAK_LAYANAN'.split()})
TOTAL.update({K + x: 'rumus' for x in 'BOR UTIL_OK ARPOB'.split()})
TOTAL.update({K+'PIUTANG_KLAIM': 'akhir'})
_d2, _d4 = '0.00', '0.0000'
FORMAT = {K+'ALOS': _d2, K+'PUTARAN_HARI': _d2, K+'VISITE_PER_HARI': _d2, K+'JAM_PERAWAT_HARI': _d2, K+'BMHP_HARI': _d2, K+'ENERGI_HARI': _d2, K+'JAM_KERJA_ORANG': '0.0',
          K+'HARI_ABSEN_RS': '0.0', K+'JAM_PER_LAYANAN': _d2, K+'JAM_ALAT_HARI': '0.0', K+'JAM_ALAT_LAYANAN': _d2, K+'PAKAI_LAYANAN_STD': _d2, K+'TEMPAT_TIDUR': '0',
          K+'TT_TUTUP': '0', K+'UNIT_ALAT_RS': '0', K+'HARI_STOK_BANGSAL': '0', K+'HARI_STOK_OBAT': '0', K+'HARI_BELUM_KLAIM': '0', K+'ADMISI': '#,##0',
          K+'HARI_RAWAT_MINTA': '#,##0.0', K+'JASA_VISITE': '#,##0', K+'JASA_MEDIS_UNIT': '#,##0', K+'ARPOB': '#,##0'}
LABEL = {K+'HARI_RAWAT_MINTA': 'Hari rawat diminta (admisi x lama rawat)', K+'PUTARAN_HARI': 'Putaran jual per tempat tidur per hari',
         E5+'KAP_BULAN': 'Kapasitas hari rawat per bulan', E5+'TERJUAL': 'Hari rawat terlayani', E5+'DITOLAK': 'Hari rawat ditolak karena penuh',
         E5+'PDPT_KOTOR': 'Pendapatan kamar kotor', E5+'PDPT_NETO': 'Pendapatan kamar bersih', E5+'KLAIM': 'Selisih tarif paket dan klaim ditolak, kamar',
         E8+'POTONGAN_SLA': 'Selisih tarif paket dan klaim ditolak, layanan', E8+'BIAYA_SUBKON': 'Jasa medis dokter mitra',
         E5+'TARIF_BORONG_Q': 'Jasa dokter per layanan harian (borongan)', E5+'PORSI_INTERNAL': 'Porsi penjualan ke engine layanan',
         E8+'PORSI_INTERNAL': 'Porsi penjualan ke engine rawat inap'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Dua engine dalam satu entitas: rawat inap (kapasitas tempat tidur per hari rawat) dan layanan (rawat jalan, laboratorium, radiologi, kamar operasi, farmasi; jam tenaga). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Penjamin (BPJS, asuransi swasta, perusahaan, pasien umum) dipakai kedua engine: piutang, CKPN, fee TPA, dan listing per penjamin menjumlah kedua engine.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan gedung dan alat dibagi 45% rawat inap dan 55% layanan (cek di sheet Cek). Tidak ada penjualan antar-engine: pemeriksaan penunjang pasien rawat inap ditagih penuh di engine layanan.',
 'Hari rawat diminta = admisi x lama rawat. Permintaan di atas kapasitas tempat tidur ditolak (Maret: ruang intensif penuh).',
 'Selisih klaim = selisih tarif rumah sakit terhadap paket penjamin per hari (atau per layanan) + porsi klaim ditolak; dikurangkan dari pendapatan.',
 'Jasa visite dokter = tarif visite rata-rata x porsi jasa dokter, dibayar borongan; jasa medis dokter mitra di layanan = tarif rata-rata x porsi jasa medis.',
 'Jasa kesehatan bukan objek PPN: porsi kena PPN dan porsi PPN masukan dikreditkan nol.',
 'Februari sepi: okupansi di bawah normal dan utilisasi tenaga layanan di bawah normal, sebagian biaya tetap menjadi kapasitas menganggur. Maret: CT scan baru siap, kamar operasi dan poli BPJS penuh.',
 'Beban obat dan BMHP serta persediaan obat lapis khusus tidak ditampilkan: mesin hanya menjumlah bahan engine layanan (lihat CATATAN-PAKET.md).',
 'Baris cek batas operasi adalah peringatan dan tidak masuk jumlah cek. Orang langsung yang tidak terbagi ke peran layanan adalah perawat bangsal rawat inap.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_khusus = dict(BARIS=BARIS, LEBUR=LEBUR, HIDUP=HIDUP, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E5M, S5, SPEK5), (E8M, S8, SPEK8)], _khusus, UT=UT))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket OPS-49, mesin hitung berdimensi')
