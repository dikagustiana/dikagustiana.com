"""Susunan workbook PRD-20 (industri kayu olahan dan mebel rekaan, DUA ENGINE): unit kayu olahan (engine E3, konversi rendemen) memasok
papan kayu kering ke unit mebel (engine E2, produksi diskret) dalam satu workbook: sheet per engine, satu set tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py, engine di susunan_e2.py dan susunan_e3.py (dipakai apa adanya),
penggabung multi-engine di susunan_multi.py (lihat MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan `backtest/PRD-20/masukan`
(skenario_prd20/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi
(uji_prd20.sh, uji_ubah_prd20.py). Volume, harga transfer, dan harga papan di unit mebel adalah rumus lapis khusus (TRANSFER_*), bukan isian.
Baris CEK lapis khusus yang membandingkan dengan data AKTUAL (stok fisik, tally, cutting list, overhead buku besar, faktur, kuantitas)
dan baris peta FSLI tidak ditampilkan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_e2 as E2M, susunan_e3 as E3M, susunan_multi as MM
from susunan_umum import B, C, R, T
from datetime import date

ENTITAS = 'INDUSTRI KAYU DAN MEBEL REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E2, E3 = 'L3.PRD20.', 'L2.E2.', 'L2.E3.'
S3, S2 = 'Kayu', 'Mebel'                         # nama unit: sheet 'Asumsi Kayu', 'Produksi Mebel', dan seterusnya
A3, A2 = 'Asumsi ' + S3, 'Asumsi ' + S2

CEK_L3 = ['CEK_PERS_JADI_E3', 'CEK_PINDAH_E3', 'CEK_PERS_JADI_E2', 'CEK_PINDAH_E2', 'CEK_TRANSFER_KUANTITAS', 'CEK_TRANSFER_NILAI']
NAMA_CEK = {'CEK_PERS_JADI_E3': 'Cek mutasi barang jadi (kayu olahan, lapis khusus)', 'CEK_PINDAH_E3': 'Cek komponen biaya = biaya selesai + perubahan BDP (kayu olahan, lapis khusus)',
            'CEK_PERS_JADI_E2': 'Cek mutasi barang jadi (mebel, lapis khusus)', 'CEK_PINDAH_E2': 'Cek komponen biaya = biaya selesai + perubahan BDP (mebel, lapis khusus)',
            'CEK_TRANSFER_KUANTITAS': 'Cek kuantitas transfer papan keluar = masuk (lapis khusus)',
            'CEK_TRANSFER_NILAI': 'Cek penjualan internal = pembelian papan unit mebel (lapis khusus)'}
BARIS = {C + 'P20_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK', **({'satuan': 'm3'} if 'KUANTITAS' in x else {})) for x in CEK_L3}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # unit kayu olahan (E3)
 (A3, 'PENJUALAN', None, [K+'TRADE_E3', K+'RETUR_E3', K+'PORSI_INTERNAL_E3', E3+'PORSI_INTERNAL']),
 (A3, 'KAPASITAS DAN JAM', E3+'HENTI_PCT', [E3+'KAP_JAM', K+'KAP_NORMAL_E3']),
 (A3, 'KAPASITAS DAN JAM', E3+'JAM_MESIN_UNIT', [K+'JAM_GERGAJI', K+'JAM_KILN_M3', K+'JAM_ORANG_E3', E3+'ORANG_PER_LINI', E3+'HC_HARIAN']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_GERGAJI', K+'SEBETAN_PCT', K+'SUSUT_KILN', K+'REND_KILN', K+'HARGA_SEBETAN', K+'BIAYA_SEBETAN']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', E3+'ENERGI_UNIT', [K+'BAKAR_BOILER']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PO_E3', K+'ONGKOS_E3', K+'POTONGAN_E3', K+'PORSI_POTONG_E3', K+'SUSUT_TERIMA_E3']),
 (A3, 'HARGA BAHAN DAN ENERGI', E3+'HARGA_ENERGI', [K+'HARGA_ENERGI_E3']),
 (A3, 'STOK', '^', [K+'HARI_STOK_E3']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'MUTASI BAHAN', '^', [K+'HARGA_LANDED_E3']),
 ('Produksi ' + S3, 'KAPASITAS', E3+'JAM_ORANG_P', [E3+'HC_STASIUN']),
 ('Produksi ' + S3, 'OVERHEAD PABRIK', None, [K+'OVH_TETAP_E3']),
 # unit mebel (E2)
 (A2, 'PENJUALAN', None, [K+'HARGA_KONTRAK_USD', 'L1.1.KURS', K+'HARGA_FOB', K+'TRADE_E2', K+'RETUR_E2', K+'GRADE_KW_E2', K+'NRV_KW_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'HENTI_PCT', [E2+'KAP_JAM', K+'KAP_NORMAL_E2']),
 (A2, 'KAPASITAS DAN JAM', E2+'JAM_MESIN_UNIT', [K+'JAM_MESIN_KOMP', K+'JAM_KOMPONEN', K+'JAM_RAKIT', K+'JAM_FINISH_DASAR', K+'JAM_FINISH', K+'JAM_KEMAS_E2',
                                                 K+'REJECT_KOMPONEN', K+'REJECT_RAKIT', K+'REJECT_FINISH', K+'DAUR_REJECT_E2', E2+'ORANG_PER_LINI', E2+'HC_HARIAN']),
 (A2, 'RESEP', '^', [K+'M3_BERSIH', K+'FAKTOR_SISA', K+'BOM_KOTOR', K+'SELISIH_KAYU', K+'HARDWARE_UNIT', K+'LEM_UNIT', K+'CAT_UNIT', K+'FINISH_ULANG', K+'CAT_TOTAL',
                     K+'AMPLAS_UNIT', K+'KEMASAN_MEBEL']),
 (A2, 'RESEP', None, [E2+'ENERGI_UNIT', K+'LISTRIK_E2']),
 (A2, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_PO_E2', K+'ONGKOS_E2', K+'POTONGAN_E2', K+'PORSI_POTONG_E2', K+'SUSUT_TERIMA_E2']),
 (A2, 'HARGA BAHAN DAN ENERGI', E2+'HARGA_ENERGI', [K+'HARGA_ENERGI_E2']),
 (A2, 'STOK', '^', [K+'HARI_STOK_E2']),
 (A2, 'SDM', None, [K+'TARIF_BORONG_RAKIT', K+'PORSI_BERSAMA_E2']),
 ('Produksi ' + S2, 'MUTASI BAHAN', '^', [K+'HARGA_LANDED_E2']),
 ('Produksi ' + S2, 'KAPASITAS', E2+'JAM_ORANG_P', [E2+'HC_STASIUN']),
 ('Produksi ' + S2, 'OVERHEAD PABRIK', None, [K+'OVH_UNIT_TETAP_E2']),
 # cek
 ('Cek', 'BATAS OPERASI', None, ['L1.9.CEK_HC']),
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P20_' + x for x in CEK_L3]),
]
UE3 = [K+'VOL_E3', K+'HARGA_JUAL_E3', K+'BAHAN_UNIT_E3', K+'BIAYA_KAYU_PAPAN', K+'ENERGI_RP_E3', K+'UPAH_UNIT_E3', K+'KREDIT_UNIT_E3', B(K+'BIAYA_UNIT_E3', **T),
       B(K+'MARGIN_UNIT_E3', tebal=1), K+'REND_KUM_E3', K+'UTIL_PENENTU_E3']
UE2 = [K+'VOL_E2', K+'HARGA_JUAL_E2', K+'KAYU_UNIT_E2', K+'HARDWARE_RP_E2', K+'ENERGI_RP_E2', K+'UPAH_UNIT_E2', B(K+'BIAYA_UNIT_E2', **T), B(K+'MARGIN_UNIT_E2', tebal=1),
       K+'MARGIN_MODEL', K+'REND_KUM_E2', K+'UTIL_PENENTU_E2']
TRANSFER = [B(K+'TRANSFER_VOL', tebal=1), K+'TRANSFER_HARGA', K+'TRANSFER_HARGA_E2']
SISIP_BLOK = [('Penjualan ' + S3, 'PENDAPATAN', ('TRANSFER PAPAN KE UNIT MEBEL', TRANSFER)),
              ('Unit Economics', '^', ('PER METER KUBIK PAPAN, UNIT KAYU OLAHAN', UE3)),
              ('Unit Economics', 'PER METER KUBIK PAPAN, UNIT KAYU OLAHAN', ('PER BUAH, UNIT MEBEL', UE2))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
BULANAN = {K+'HARGA_PO_E3', K+'HARGA_PO_E2', 'L1.1.KURS'}
_ue = [K + x + e for e in ('_E3', '_E2') for x in 'HARGA_JUAL BAHAN_UNIT ENERGI_RP UPAH_UNIT BIAYA_UNIT MARGIN_UNIT KREDIT_UNIT'.split()] + \
      [K+'BIAYA_KAYU_PAPAN', K+'KAYU_UNIT_E2', K+'HARDWARE_RP_E2']
TOTAL = {i: 'rumus' for i in _ue if i not in (K+'BAHAN_UNIT_E2', K+'KREDIT_UNIT_E2')}
TOTAL.update({K + x: '' for x in 'REND_KUM_E3 REND_KUM_E2 UTIL_PENENTU_E3 UTIL_PENENTU_E2 MARGIN_MODEL HARGA_LANDED_E3 HARGA_LANDED_E2 OVH_TETAP_E3 OVH_UNIT_TETAP_E2 '
                                 'HARGA_FOB REND_KILN BOM_KOTOR CAT_TOTAL JAM_FINISH TRANSFER_HARGA TRANSFER_HARGA_E2'.split()})
TOTAL.update({K+'VOL_E3': 'jumlah', K+'VOL_E2': 'jumlah', K+'TRANSFER_VOL': 'jumlah', 'L1.1.KURS': ''})
TOTAL.update({E3+'HC_HARIAN': '', E2+'HC_HARIAN': '', E3+'HC_STASIUN': '', E2+'HC_STASIUN': ''})
FORMAT = {K+'JAM_GERGAJI': '0.0000', K+'JAM_KILN_M3': '0.0000', K+'JAM_ORANG_E3': '0.0000', K+'BAKAR_BOILER': '0.00', K+'M3_BERSIH': '0.0000', K+'FAKTOR_SISA': '0.00',
          K+'BOM_KOTOR': '0.0000', K+'JAM_MESIN_KOMP': '0.0000', K+'JAM_KOMPONEN': '0.0000', K+'JAM_RAKIT': '0.0000', K+'JAM_FINISH_DASAR': '0.0000', K+'JAM_FINISH': '0.0000',
          K+'JAM_KEMAS_E2': '0.0000', K+'LEM_UNIT': '0.00', K+'CAT_UNIT': '0.00', K+'CAT_TOTAL': '0.000', K+'AMPLAS_UNIT': '0.0', K+'KEMASAN_MEBEL': '0.0',
          K+'HARGA_LANDED_E3': '#,##0.00', K+'HARGA_LANDED_E2': '#,##0.00', K+'TRANSFER_VOL': '#,##0.00', K+'TRANSFER_HARGA': '#,##0.00', K+'TRANSFER_HARGA_E2': '#,##0.00',
          'L1.1.KURS': '#,##0', E3+'ORANG_PER_LINI': '0', E2+'ORANG_PER_LINI': '0', E3+'HC_HARIAN': '0', E2+'HC_HARIAN': '0', E3+'HC_STASIUN': '0', E2+'HC_STASIUN': '0'}
LABEL = {K+'HARGA_LANDED_E3': 'Harga landed per satuan diterima', K+'HARGA_LANDED_E2': 'Harga landed per satuan diterima',
         E3+'PORSI_INTERNAL': 'Porsi penjualan ke unit mebel per kanal'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi.',
 'Dua engine dalam satu entitas: unit kayu olahan (konversi rendemen, satuan meter kubik papan) dan unit mebel (produksi diskret, satuan buah). '
 'Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi ke dua unit menurut porsi biaya bersama (jumlahnya 100%, cek di sheet Cek).',
 'Unit kayu olahan menjual papan kayu kering ke unit mebel lewat kanal transfer (porsi internal 100%). Volume transfer = pembelian papan unit mebel; '
 'harga transfer = biaya per meter kubik papan, sehingga tidak ada laba antar-unit di persediaan. Penjualan ini dieliminasi dari pendapatan, beban pokok, '
 'piutang, utang bahan, dan PPN.',
 'Kanal transfer tidak ditagih, tidak dikenai komisi atau ongkos kirim, dan tidak berpajak: parameter kanal lapis umumnya dikosongkan.',
 'Harga ekspor mebel = harga kontrak USD x kurs. Ekspor tidak dikenai PPN keluaran.',
 'Harga bahan landed: (harga PO + ongkos angkut - potongan x porsi potongan); unit mebel dibagi lagi dengan (1 - susut terima), '
 'unit kayu olahan memakai susut terima sebagai refaksi di engine.',
 'Kayu kotor per unit mebel = kayu bersih menurut cutting list x faktor sisa. Cat dan jam finishing ditambah porsi unit ulang finishing.',
 'Sebetan dan serbuk dari penggergajian dinilai pada nilai realisasi neto dan mengurangi biaya papan; reject mebel sebagian dijual sebagai produk KW.',
 'Shift tambahan terbuka bila jam mesin melebihi jam shift dasar, sampai sebanyak shift cadangan. Biayanya melompat per shift.',
 'Overhead tetap dibebankan ke produk sampai utilisasi normal; sisanya beban kapasitas menganggur.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Isian teks (basis upah tahap, kelompok bahan BELI/INTERNAL) dibaca saat workbook dibangun dan tidak tampil sebagai sel.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

LEBUR = {E2+'MARGIN_PCT', E2+'MARGIN_UNIT'}                    # dirujuk MARGIN_MODEL; dilebur seperti di E3 (susunan_e3.LEBUR)
_khusus = dict(LEBUR=LEBUR, BARIS=BARIS, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(MM.gabung(U, [(E3M, S3), (E2M, S2)], _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-20 fase 6, mesin hitung berdimensi')
