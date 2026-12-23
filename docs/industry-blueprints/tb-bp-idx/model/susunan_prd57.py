"""Susunan workbook PRD-57 (kontraktor hulu minyak dan gas rekaan: operator blok dengan mitra, bagi hasil biaya pulih dan gross split,
minyak ke pembeli minyak mentah, gas ke pembeli pipa dan kargo LNG): lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py,
termasuk blok kontrak menurut progres (E3.KONTRAK, di sini penyesuaian hak lifting) dan blok royalti, aset kelolaan engine, dan provisi
(E3.ASET_LAIN). Kas dibatasi dana pemulihan disusun di berkas ini.
Skenario: data REKAAN tiga bulan `backtest/PRD-57/masukan` (skenario_prd57/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd57.sh, uji_ubah_prd57.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3
from susunan_umum import A, B, C, R, T, SW
from datetime import date

ENTITAS = 'KONTRAKTOR HULU MINYAK DAN GAS REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD57.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', E+'HENTI_PCT', [K+'LINI_FAS', K+'KAP_JAM_FAS', K+'SHIFT_FAS', K+'JAM_SHIFT_FAS', K+'HENTI_FAS', K+'KAP_NORMAL_FAS']),
 ('Asumsi', 'KAPASITAS DAN JAM', E+'JAM_MESIN_UNIT', [K+'JAM_FAS_UNIT', E+'ORANG_PER_LINI']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_KIMIA', K+'RESEP_JASA']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', E+'ENERGI_UNIT', [K+'LISTRIK_UNIT', K+'GAS_BAKAR_UNIT']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_KIMIA', K+'TARIF_JASA']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', E+'HARGA_ENERGI', [K+'HARGA_LISTRIK', K+'HARGA_GAS_BAKAR']),
 ('Asumsi', 'STOK', '^', [K+'DIO_STOK']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_FAS', K+'KEAMANAN_LOKASI', K+'UJI_METER', K+'ASURANSI_ASET', K+'PERAWATAN_TOTAL', K+'KAPITAL_PCT']),
 ('Asumsi', 'SALDO AWAL', None, SW('L1.14.PIUTANG_TALANGAN', 'L1.12.KAS_DIBATASI_LAIN', K+'SALDO_EE', K+'SALDO_AID', K+'SALDO_DEPL', K+'ESTIMASI_NK', K+'SALDO_TOP')),
 ('Produksi', 'OVERHEAD PABRIK', '^', [K+'PERAWATAN_BEBAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'BEBAN_ROYALTI', [K+'ROYALTI_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'CAPEX_ASET_LAIN', [K+'CAPEX_TOTAL', K+'DEPLESI_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'BEBAN_PROVISI', [K+'PROVISI_BULAN', K+'AKRESI_BULAN']),
 ('MK dan Pajak', 'PIUTANG', None, ['L1.14.PIUTANG_TALANGAN']),
]
SISIP_BLOK = [
 ('Asumsi', 'SKENARIO', ('LAPANGAN DAN CADANGAN', [K+'HAK_PARTISIPASI', K+'LAJU_AWAL', K+'TAMBAH_LAJU', K+'TURUN_BULANAN', K+'KONV_BOE', K+'CAD_DEV_AWAL',
                                                   K+'CAD_2P_AWAL', K+'REVISI_CAD'])),
 ('Asumsi', 'LAPANGAN DAN CADANGAN', ('HARGA DAN BAGI HASIL', ['L1.1.KURS', K+'HARGA_REF_USD', K+'ESK_HARGA', K+'PREMI_KANAL', K+'HARGA_DOMESTIK_USD', K+'DMO_PCT',
                                     K+'BIAYA_PULIH_RP', K+'ALOK_PULIH', K+'BATAS_PULIH_PCT', K+'FTP_PCT', K+'BAGIAN_KONTR_FTP', K+'BAGIAN_KONTR_EKUITAS',
                                     K+'BAGIAN_DASAR_GS', K+'KOMPONEN_GS', K+'BOBOT_GS', K+'TARIF_ROYALTI', K+'TARIF_PUNGUTAN', K+'REZIM_NON_BH', K+'HARI_BAYAR_ROY'])),
 ('Asumsi', 'HARGA DAN BAGI HASIL', ('LIFTING DAN GAS PIPA', [K+'SHARE_KANAL', K+'DEV_LIFT', K+'DCQ_HARIAN', K+'TOP_PCT', K+'NILAI_KALOR', K+'PULIH_TOP_VOL',
                                                            K+'LAPSE_TOP_VOL'])),
 ('Asumsi', 'STOK', ('OPERASI BERSAMA, ASET MIGAS, DAN PEMBONGKARAN', [K+'CASH_CALL_PCT', K+'HARI_TAGIH_MITRA', K+'ECL_PCT', K+'BIAYA_EKSPLORASI', K+'HAPUS_SUMUR',
                    K+'PINDAH_EE', K+'HARI_BOR', K+'HARI_NPT', K+'TARIF_RIG', K+'JASA_MATERIAL_SUMUR', K+'PINDAH_AID', K+'CAPEX_FASILITAS', K+'NILAI_PULIH',
                    K+'ESTIMASI_BONGKAR', K+'FAKTOR_NK', K+'TARIF_AKRESI', K+'REALISASI_BONGKAR', K+'PORSI_DANA', 'L1.12.KAS_DIBATASI_LAIN'])),
 ('Unit Economics', '^', ('PER BOE', [K+'BOE_JUAL', K+'HARGA_BOE', K+'HARGA_GAS', K+'LIFTING_BOE', K+'PERAWATAN_BOE', K+'ROYALTI_BOE', K+'DDA_BOE', B(K+'BIAYA_BOE', **T),
                                      B(K+'MARGIN_BOE', tebal=1)])),
 ('Cek', 'BATAS OPERASI', ('LAPIS KHUSUS (MODEL LAWAN ISIAN BUKU)', [K+'CEK_TOP_UM', K+'CEK_DANA', K+'CEK_ASET_KOMPONEN'])),
]
BLOK = {
 'Lapangan': [
  ('PRODUKSI', [K+'IDX_TURUN', K+'PRODUKSI_LAP', K+'PRODUKSI_ENT', B(K+'PRODUKSI_BOE', tebal=1)]),
  ('CADANGAN', [K+'CAD_AKHIR', K+'UMUR_2P']),
  ('HARGA', [K+'IDX_HARGA', K+'HARGA_REF_RP', K+'HARGA_REAL', K+'KLAIM_DMO', K+'FAKTOR_NETO']),
  ('BAGI HASIL', [K+'FTP_VOL', K+'PULIH_VOL', K+'EKUITAS_VOL', K+'HAK_BH_VOL', K+'HAK_GS_VOL', B(K+'HAK_VOL', tebal=1), K+'HAK_PCT']),
  ('LIFTING DAN HAK', [K+'LIFT_VOL', K+'NILAI_HAK', K+'PCT_HAK', K+'HAK_TERJUAL', B(K+'POSISI_LIFT', tebal=1)]),
  ('GAS PIPA AMBIL-ATAU-BAYAR', [K+'GAS_TERSERAH', K+'KURANG_TOP', K+'TAGIHAN_TOP', B(K+'SALDO_TOP', tebal=1)]),
 ],
 'Aset Migas': [
  ('OPERASI BERSAMA', [K+'BIAYA_SENDIRI', K+'BAGIAN_MITRA', B(K+'TALANGAN_MITRA', tebal=1), K+'FSLI_17', K+'FSLI_18', K+'FSLI_19']),
  ('EKSPLORASI DAN PENGEMBANGAN', [K+'BIAYA_BOR', K+'PERAWATAN_KAPITAL', B(K+'CAPEX_TOTAL', tebal=1), K+'SALDO_EE', K+'SALDO_AID', K+'SALDO_DEPL', B(K+'TOTAL_KOMP', tebal=1)]),
  ('DEPLESI DAN PENURUNAN NILAI', [K+'TARIF_DEPLESI', K+'DEPLESI_UOP', K+'PENURUNAN_NILAI', K+'DEV_BOE', K+'FIND_BOE']),
  ('PEMBONGKARAN DAN RESTORASI', [K+'ESTIMASI_NK', K+'PERUBAHAN_ESTIMASI', K+'ARO_BOE', K+'KEBUTUHAN_DANA']),
 ],
}
URUT_SHEET = ['Asumsi', 'Lapangan', 'Penjualan', 'Produksi', 'Aset Migas', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas',
              'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'LAPANGAN DAN CADANGAN', 'HARGA DAN BAGI HASIL', 'LIFTING DAN GAS PIPA', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM',
                        'RENDEMEN DAN PRODUK IKUTAN', 'PEMAKAIAN BAHAN DAN ENERGI', 'HARGA BAHAN DAN ENERGI', 'STOK', 'OPERASI BERSAMA, ASET MIGAS, DAN PEMBONGKARAN',
                        'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA',
                        'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL = {'Lapangan': 'LAPANGAN, BAGI HASIL, DAN LIFTING', 'Aset Migas': 'ASET MINYAK DAN GAS, OPERASI BERSAMA, DAN PEMBONGKARAN'}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = set()
SARING = {}
BULANAN = {K+'TAMBAH_LAJU', K+'CAD_DEV_AWAL', K+'CAD_2P_AWAL', K+'REVISI_CAD', K+'HARGA_REF_USD', K+'BIAYA_PULIH_RP', K+'DEV_LIFT', K+'PULIH_TOP_VOL', K+'LAPSE_TOP_VOL',
           K+'HENTI_FAS', K+'PERAWATAN_TOTAL', K+'BIAYA_EKSPLORASI', K+'HAPUS_SUMUR', K+'PINDAH_EE', K+'HARI_BOR', K+'HARI_NPT', K+'JASA_MATERIAL_SUMUR',
           K+'PINDAH_AID', K+'CAPEX_FASILITAS', K+'NILAI_PULIH', K+'REALISASI_BONGKAR', 'L1.12.KAS_DIBATASI_LAIN', E+'HARGA_IKUTAN'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'BOE_JUAL HARGA_BOE HARGA_GAS LIFTING_BOE PERAWATAN_BOE ROYALTI_BOE DDA_BOE BIAYA_BOE MARGIN_BOE'.split()]}
TOTAL.update({K+x: '' for x in 'IDX_TURUN IDX_HARGA HARGA_REF_RP HARGA_REAL KLAIM_DMO FAKTOR_NETO HAK_PCT PCT_HAK UMUR_2P CAD_AKHIR TARIF_DEPLESI DEV_BOE FIND_BOE ARO_BOE'.split()})
TOTAL.update({K+x: 'akhir' for x in 'SALDO_TOP SALDO_EE SALDO_AID SALDO_DEPL TOTAL_KOMP ESTIMASI_NK KEBUTUHAN_DANA FSLI_17 FSLI_18 FSLI_19'.split()})
TOTAL.update({K+x: 'jumlah' for x in 'PRODUKSI_LAP PRODUKSI_ENT FTP_VOL PULIH_VOL EKUITAS_VOL HAK_BH_VOL HAK_GS_VOL HAK_VOL LIFT_VOL HAK_TERJUAL POSISI_LIFT GAS_TERSERAH KURANG_TOP'.split()})
FORMAT = {K+'KONV_BOE': '0.0', K+'JAM_FAS_UNIT': '0.00000', K+'RESEP_KIMIA': '0.000', K+'RESEP_JASA': '0.000', K+'LISTRIK_UNIT': '0.00', K+'GAS_BAKAR_UNIT': '0.000',
          K+'HARGA_REF_USD': '#,##0.00', K+'HARGA_DOMESTIK_USD': '#,##0.00', K+'UMUR_2P': '0.0', E+'ORANG_PER_LINI': '0', K+'PRODUKSI_BOE': '#,##0', K+'BOE_JUAL': '#,##0',
          K+'CAD_AKHIR': '#,##0', K+'CAD_DEV_AWAL': '#,##0', K+'CAD_2P_AWAL': '#,##0', K+'REVISI_CAD': '#,##0', 'L1.1.KURS': '#,##0'}
LABEL = {A+'PROGRES': 'Penyesuaian hak lifting (over/underlifting)', A+'ROYALTI': 'Royalti dan pungutan', A+'DEPLESI': 'Deplesi, penghapusan sumur, dan penurunan nilai',
         A+'PROVISI_ENGINE': 'Penambahan provisi pembongkaran', A+'AKRESI': 'Pelepasan diskonto provisi', A+'N_ASET_LAIN': 'Aset minyak dan gas',
         A+'N_PROVISI_LAIN': 'Provisi pembongkaran dan restorasi', A+'N_ASET_KONTRAK': 'Piutang underlifting', A+'N_LIAB_KONTRAK': 'Liabilitas overlifting',
         A+'N_UM_PELANGGAN': 'Uang muka pembeli gas (ambil-atau-bayar)', A+'N_TALANGAN': 'Piutang operasi bersama', A+'N_UTANG_ROYALTI': 'Utang royalti dan pungutan',
         A+'K_ASET_LAIN': 'Belanja aset minyak dan gas', A+'K_ASET_KONTRAK': 'Piutang underlifting', A+'K_LIAB_KONTRAK': 'Liabilitas overlifting',
         A+'K_TALANGAN': 'Piutang operasi bersama', A+'K_UM_PELANGGAN': 'Uang muka pembeli gas', A+'K_PROVISI_LAIN': 'Provisi pembongkaran dan restorasi',
         A+'K_UTANG_ROYALTI': 'Utang royalti dan pungutan', A+'N_PERS_JADI': 'Persediaan minyak di tangki',
         'AWAL:'+E+'SALDO_ASET_LAIN': 'Aset minyak dan gas', 'AWAL:'+E+'SALDO_PROVISI_LAIN': 'Provisi pembongkaran', 'AWAL:'+E+'SALDO_UTANG_ROYALTI': 'Utang royalti',
         'AWAL:'+E+'STOK_JADI_UNIT': 'Stok minyak di tangki', 'AWAL:L1.14.PIUTANG_TALANGAN': 'Piutang operasi bersama',
         'AWAL:L1.12.KAS_DIBATASI_LAIN': 'Kas dibatasi dana pemulihan', 'L1.12.KAS_DIBATASI_LAIN': 'Kas dibatasi dana pemulihan, saldo akhir bulan',
         'L1.14.PIUTANG_TALANGAN': 'Piutang operasi bersama (tagihan ke mitra)', E+'POOL_PEML_MESIN_TARIF': 'Pemeliharaan fasilitas per jam fasilitas',
         E+'POOL_LISTRIK_TARIF': 'Listrik fasilitas per jam fasilitas', E+'POOL_AIR_TARIF': 'Air dan utilitas per jam fasilitas',
         E+'TERMIN_BULAN': 'Penjualan lifting bulan ini per jalur', E+'PDPT_PROGRES': 'Penyesuaian ke nilai hak (over/underlifting)',
         E+'SALDO_ASET_KONTRAK': 'Piutang underlifting', E+'SALDO_LIAB_KONTRAK': 'Liabilitas overlifting'}
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan alami: minyak dalam barel, gas dalam mmbtu; boe memakai faktor konversi per produk. Tidak ada produk ikutan (kondensat tidak dimodelkan).',
 'Produksi lapangan = (laju awal x indeks penurunan + tambahan laju) x hari kalender; bagian entitas = produksi lapangan x hak partisipasi.',
 'Hak kontraktor = campuran bagi hasil biaya pulih (tahap pertama, pemulihan biaya berbatas, bagian ekuitas) dan gross split menurut porsi wilayah kerja.',
 'Volume jual = hak x porsi jalur x (1 + penyimpangan lifting). Pendapatan diakui sebesar nilai hak; selisih terhadap lifting menjadi piutang underlifting'
 ' atau liabilitas overlifting (blok kontrak menurut progres engine).',
 'Kewajiban pasar domestik mengurangi pendapatan lewat klaim per jalur. Royalti dan pungutan hanya atas porsi rezim non-bagi-hasil.',
 'Biaya angkat di engine mengikuti volume produksi engine (lifting ditambah perubahan stok tangki), bukan produksi lapangan.',
 'Deplesi satuan produksi = (saldo dideplesi awal + pemindahan + belanja fasilitas + perawatan dikapitalisasi) / cadangan dikembangkan x produksi boe.',
 'Provisi pembongkaran ditambah per boe sampai nilai kini estimasi; pelepasan diskonto masuk beban keuangan. Kas dibatasi = porsi wajib didanai x provisi.',
 'Operator membayar seluruh biaya bersama; bagian mitra yang belum ditutup cash call menjadi piutang operasi bersama.',
 'Uang muka pembeli gas dan kas dibatasi adalah isian buku yang diselaraskan dengan model pada skenario dasar; cek lapis khusus membandingkannya.',
 'Overhead fasilitas punya bagian yang mengikuti jam fasilitas. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Pembanding aktual (meter fiskal, dokumen pengapalan, penilai cadangan, buku besar) tidak disusun: semua bulan BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_T = E3.TAMBAH_ASET_LAIN
_b, _bl = UT.lengkapi(*U.rangka(E3.PENDAPATAN_KONTRAK, E3.BEBAN_POKOK + E3.BEBAN_POKOK_ASET_LAIN, E3.PERSEDIAAN, E3.BEBAN_JUAL_LAIN),
                      keuangan_lain=_T['keuangan_lain'], aset_lancar_lain=E3.ASET_LANCAR_LAIN, liab_lain=E3.LIAB_LAIN + _T['liab_lain'],
                      aset_tetap_lain=_T['aset_tetap_lain'],
                      investasi_lain=_T['investasi_lain'] + [('KAS_DIBATASI', 'AWAL(L1.12.KAS_DIBATASI_LAIN) - L1.12.KAS_DIBATASI_LAIN', 'Kas dibatasi dana pemulihan')])
# kas dibatasi lapis umum: baris neraca sendiri di aset tidak lancar (lengkapi hanya menambahkannya ke jumlah aset tanpa baris)
_b[A+'N_KAS_DIBATASI'] = R('L1.12.KAS_DIBATASI_LAIN', 'Kas dibatasi dana pemulihan')
_b['L1.15.TOTAL_ASET']['rumus'] = _b['L1.15.TOTAL_ASET']['rumus'].replace(' + L1.12.KAS_DIBATASI_LAIN', '')
_b[A+'N_TAKLANCAR']['rumus'] += ' + ' + A + 'N_KAS_DIBATASI'
_isi = next(x[1] for x in _bl['Neraca'] if x[0] == 'ASET'); _isi.insert([U.idb(q) for q in _isi].index(A+'N_TAKLANCAR'), A+'N_KAS_DIBATASI')
# blok kontrak dan blok aset kelolaan engine hidup bersama: satu cek liabilitas operasi lain untuk keduanya
BARIS = {K+'IDX_TURUN': dict(rumus='AWAL(L3.PRD57.IDX_TURUN[p]) * (L1.0.SATU + L3.PRD57.TURUN_BULANAN[p])'),     # INDEKS_KUMULATIF, pola L1.1.IDX_INFL
         K+'IDX_HARGA': dict(rumus='AWAL(L3.PRD57.IDX_HARGA[p]) * (L1.0.SATU + L3.PRD57.ESK_HARGA[p])'),
         C+'REKON_LIAB': R('BULAT(ABS(L1.90.N_LIAB_KONTRAK + L1.90.N_PROVISI_LAIN + L1.90.N_UTANG_ROYALTI - L2.E3.IF_LIAB_OPS_LAIN))',
                           'Cek liabilitas operasi lain = ekspor engine', tipe='CEK')}
BUKA_TETAP = {K+'IDX_TURUN': 1, K+'IDX_HARGA': 1}
HIDUP = {K+'NILAI_PULIH'}                  # tampil walau kosong: kosong berarti tidak ada indikasi penurunan nilai
KOSONG_SEL = {K+'NILAI_PULIH'}             # diuji ISBLANK per sel, sama dengan KOSONG() di mesin
_khusus = dict(BARIS=BARIS, BUKA_TETAP=BUKA_TETAP, HIDUP=HIDUP, BLOK=BLOK, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_SHEET=URUT_SHEET, URUT_BLOK=URUT_BLOK, JUDUL=JUDUL, JUDUL_BLOK=JUDUL_BLOK,
               KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, dict(BARIS=_b, BLOK=_bl), UT, E3, E3.KONTRAK, E3.ASET_LAIN, _khusus))
for _sh, _bls in SHEET:
    if _sh == 'Cek':
        for _jd, _ids in _bls: _ids[:] = [q for q in _ids if U.idb(q) != C+'REKON_LIAB_LAIN']


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-57 fase 6, mesin hitung berdimensi')
