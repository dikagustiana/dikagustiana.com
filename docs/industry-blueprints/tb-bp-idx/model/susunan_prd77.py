"""Susunan workbook PRD-77 (produsen listrik swasta rekaan, DUA ENGINE): pembangkitan (engine E3, konversi rendemen: dua unit pembangkit
termal, bahan bakar utama dan penolong, pemakaian sendiri; blok PILIHAN aset kelolaan engine untuk komponen utama, provisi pembongkaran, dan
kekurangan ambil-atau-bayar bahan bakar) dan perjanjian jual beli tenaga listrik (engine E5, kapasitas per satuan waktu dengan blok PILIHAN
konsesi: kapasitas kontrak dan energi neto, model CAMPURAN aset keuangan dan hak, konstruksi) dalam satu workbook: sheet per engine, satu set
tiga laporan.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py dan
susunan_e5.py (dipakai apa adanya), penggabung multi-engine di susunan_multi.py (MULTI-ENGINE.md). Skenario: data REKAAN tiga bulan
`backtest/PRD-77/masukan` (skenario_prd77/tulis_masukan.py). Paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji
ubah asumsi (uji_prd77.sh, uji_ubah_prd77.py). Baris AKTUAL lapis khusus dan CEK yang merujuknya tidak ditampilkan (semua bulan BP).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3M, susunan_e5 as E5M, susunan_multi as MM
from susunan_umum import A, B, C, R, SW
from datetime import date

ENTITAS = 'PRODUSEN LISTRIK SWASTA REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K, E3, E5 = 'L3.PRD77.', 'L2.E3.', 'L2.E5.'
S3, S5 = 'Pembangkitan', 'Perjanjian'            # sheet 'Asumsi Pembangkitan', 'Produksi Pembangkitan', 'Penjualan Perjanjian', 'Konsesi Perjanjian'
A3, A5 = 'Asumsi ' + S3, 'Asumsi ' + S5

CEK_L3 = ['CEK_E3_TANPA_PENDAPATAN', 'CEK_PORSI_BERSAMA', 'CEK_ENERGI_KAPASITAS']
NAMA_CEK = {'CEK_E3_TANPA_PENDAPATAN': 'Cek pembangkitan tanpa pendapatan (lapis khusus)',
            'CEK_PORSI_BERSAMA': 'Cek porsi biaya bersama pembangkitan + penagihan utuh (lapis khusus)',
            'CEK_ENERGI_KAPASITAS': 'Cek energi diminta tidak melebihi kapasitas energi terpasang (lapis khusus)'}
BARIS = {C + 'P77_' + x: R(f'BULAT(ABS({K}{x}))', NAMA_CEK[x], tipe='CEK') for x in CEK_L3}
# rekening cadangan pembayaran utang = kas dibatasi lain lapis umum (L1.12.KAS_DIBATASI_LAIN): lengkapi hanya menambahkannya ke jumlah aset tanpa
# baris; di sini diberi baris neraca sendiri (aset tidak lancar) dan mutasinya di arus kas investasi, sama dengan registry (pola PRD-57, OPS-62)
BARIS[A+'N_KAS_CADANGAN'] = R('L1.12.KAS_DIBATASI_LAIN', 'Rekening cadangan pembayaran utang (kas dibatasi)')
BARIS[A+'K_KAS_CADANGAN'] = R('AWAL(L1.12.KAS_DIBATASI_LAIN) - L1.12.KAS_DIBATASI_LAIN', 'Penempatan rekening cadangan pembayaran utang')
# INDEKS_KUMULATIF ditulis berantai (pola L1.1.IDX_INFL): IDX_TARIF langsung; IDX_ENERGI menjumlah dua indeks, indeks bahan bakar diberi baris bantu
IDX_BB = A + 'P77_IDX_BAHAN_BAKAR'
BARIS[K+'IDX_TARIF'] = dict(rumus='AWAL(L3.PRD77.IDX_TARIF) * (L1.0.SATU + L3.PRD77.ESKALASI_TARIF)')
BARIS[IDX_BB] = R(f'AWAL({IDX_BB}) * (L1.0.SATU + L3.PRD77.ESKALASI_BAHAN_BAKAR)', 'Indeks kumulatif bahan bakar (bantu IDX_ENERGI)', satuan='indeks', arus_saldo='TARIF')
BARIS[K+'IDX_ENERGI'] = dict(rumus=f'(L1.0.SATU - L3.PRD77.PORSI_BAHAN_BAKAR_TARIF) * L3.PRD77.IDX_TARIF + L3.PRD77.PORSI_BAHAN_BAKAR_TARIF * {IDX_BB}')
BUKA_TETAP = {K+'IDX_TARIF': 1, IDX_BB: 1}
SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 # pembangkitan (E3)
 (A3, 'PENJUALAN', None, [K+'KWH_DIMINTA']),
 (A3, 'KAPASITAS DAN JAM', '^', [K+'LINI_UNIT', K+'KAP_JAM_UNIT', K+'JAM_SHIFT_OPS', K+'SHIFT_OPS', K+'HENTI_PAKSA_PCT', K+'KAP_NORMAL_PEMBANGKIT', K+'JAM_MESIN_PER_KWH',
                                 K+'ORANG_PER_UNIT_SHIFT', K+'BASIS_UPAH_PEMBANGKIT']),
 (A3, 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'PEMAKAIAN_SENDIRI_PCT']),
 (A3, 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'HEAT_RATE_BRUTO', K+'PAKAI_PENOLONG', K+'SUSUT_OPNAME_PCT']),
 (A3, 'HARGA BAHAN DAN ENERGI', '^', [K+'HARGA_KONTRAK_BAHAN', K+'POTONGAN_MUTU_PCT']),
 (A3, 'STOK', '^', [K+'HARI_STOK_BAHAN']),
 (A3, 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'PEML_MESIN_KONTRAK', K+'PEML_BANGUNAN', K+'AIR_UTILITAS', K+'KEAMANAN_PEMBANGKIT', K+'PEMANTAUAN_EMISI',
                                                       K+'ASURANSI_PEMBANGKIT']),
 (A3, 'SDM', None, [K+'PORSI_BERSAMA_E3']),
 ('Produksi ' + S3, 'RENCANA PRODUKSI', '^', [K+'REND_NETO']),
 ('Produksi ' + S3, 'KAPASITAS', '^', [K+'HENTI_TOTAL_PCT']),
 ('Produksi ' + S3, 'MUTASI BAHAN', '^', [K+'HARGA_BAHAN_EFEKTIF']),
 ('Produksi ' + S3, 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', '^', [K+'TOP_BAHAN_BAKAR', K+'DEPLESI_KOMPONEN', K+'PROVISI_BONGKAR_BULAN', K+'AKRESI_BONGKAR_BULAN']),
 # perjanjian jual beli tenaga listrik (E5)
 (A5, 'KAPASITAS', '^', [K+'KAP_KONTRAK_TERBUKTI', K+'KAP_NETO_TERPASANG', K+'JAM_PER_HARI', K+'MW_TUTUP_OVERHAUL', K+'HARI_HENTI_OVERHAUL', K+'UTIL_NORMAL']),
 (A5, 'PERMINTAAN DAN TARIF', '^', [K+'TARIF_KAPASITAS_DASAR', K+'TARIF_ENERGI_DASAR', K+'ESKALASI_TARIF', K+'PORSI_BAHAN_BAKAR_TARIF', K+'ESKALASI_BAHAN_BAKAR',
                                    K+'TOP_KWH_MINIMUM', K+'DENDA_KETERSEDIAAN_PCT', K+'SENGKETA_PCT']),
 (A5, 'PEMBAYARAN DI MUKA, UANG JAMINAN, DAN PENAGIHAN', '^', [K+'HARI_BELUM_BERNOTA']),
 (A5, 'KONSESI', '^', [K+'MODE_AKUNTANSI', K+'PORSI_JAMINAN', K+'BIAYA_KONSTRUKSI_EPC', K+'MARGIN_KONSTRUKSI', K+'PORSI_KANAL_KONSTRUKSI', K+'HARI_UTANG_KONTRAKTOR',
                       K+'TARIF_BUNGA_KAPITAL', K+'PORSI_ENERGI_PERJANJIAN', K+'SISA_ENERGI_PROYEKSI', K+'PORSI_GARIS_LURUS_HAK', K+'SISA_BULAN_PERJANJIAN',
                       K+'SUKU_BUNGA_IMPLISIT', K+'ECL_PCT']),
 (A5, 'SDM', None, [K+'PORSI_BERSAMA_E5']),
 ('Penjualan ' + S5, 'PERMINTAAN DAN OKUPANSI', '^', [K+'PERMINTAAN_KAPASITAS', K+'PERMINTAAN_ENERGI']),
 ('Penjualan ' + S5, 'PENDAPATAN KAPASITAS', '^', [K+'IDX_TARIF', IDX_BB, K+'IDX_ENERGI', K+'TARIF_KAPASITAS_EFEKTIF', K+'TARIF_ENERGI_EFEKTIF']),
 ('Konsesi ' + S5, 'ASET KEUANGAN KONSESI', '^', [K+'PENERIMAAN_KAPASITAS_DIJAMIN']),
 # lapis umum: nilai buku aset tetap (dirujuk F_ASET_PEMBANGKIT) dan rekening cadangan pembayaran utang
 ('Aset dan Utang', 'ASET TETAP', 'L1.11.AKUM', ['L1.11.NILAI_BUKU']),
 ('Asumsi', 'PENDANAAN', None, ['L1.12.KAS_DIBATASI_LAIN']),
 ('Asumsi', 'SALDO AWAL', 'AWAL:L1.12.PINJAMAN', SW('L1.12.KAS_DIBATASI_LAIN')),
 ('Neraca', 'ASET', A+'N_E5_HAK', [A+'N_KAS_CADANGAN']),
 ('Arus Kas', 'INVESTASI', A+'K_E5_HAK', [A+'K_KAS_CADANGAN']),
 # cek
 ('Cek', MM.BLOK_CEK, None, [K + x for x in CEK_L3]),
 ('Cek', 'HITUNGAN', None, [C + 'P77_' + x for x in CEK_L3]),
]
INPUT_ASET = [K+'MIN_BELI_BAHAN_BAKAR', K+'HARI_BAYAR_TOP', K+'KOMPONEN_UTAMA_DIGANTI', K+'SISA_UMUR_KOMPONEN', K+'PENGHAPUSAN_KOMPONEN', K+'ESTIMASI_BONGKAR_NK',
              K+'SISA_BULAN_UMUR_PEMBANGKIT', K+'DISKONTO_BONGKAR', K+'BONGKAR_DIBAYAR']
UE = [K+'KWH_JUAL', K+'TARIF_ENERGI_KWH', K+'KAPASITAS_KWH', B(K+'TARIF_RATA_KWH', tebal=1), K+'BUNGA_EFEKTIF_KWH', K+'BAHAN_BAKAR_PER_KWH', K+'SUSUT_PER_KWH', K+'OM_PER_KWH',
      K+'PENYUSUTAN_PER_KWH', K+'PENGHAPUSAN_PER_KWH', B(K+'BIAYA_PER_KWH', tebal=1), B(K+'LABA_KOTOR_KWH', tebal=1), K+'FAKTOR_KAPASITAS', K+'KETERSEDIAAN_UNIT']
FM = [K+'PDPT_USAHA'] + [K + 'F_' + x for x in 'ENERGI KAPASITAS PENYESUAIAN_TARIF DENDA_KETERSEDIAAN TOP_PEMBELI BAHAN_BAKAR SUSUT_BAHAN PEMELIHARAAN PENYUSUTAN PENGHAPUSAN BUNGA_EFEKTIF BUNGA_KAPITAL AKRESI_BONGKAR KERUGIAN_KREDIT'.split()]
FS = [K + 'F_' + x for x in 'PERSEDIAAN_BBM ASET_KONTRAK PIUTANG KAS_CADANGAN ADP PIUTANG_SEWA HAK_KONSESI ASET_PEMBANGKIT PROVISI_BONGKAR'.split()]
JM = 'POS LAPORAN MENURUT LAPIS KHUSUS (MEMO)'
SISIP_BLOK = [(A3, 'OVERHEAD PABRIK MENGIKUTI JAM MESIN', ('AMBIL-ATAU-BAYAR BAHAN BAKAR, KOMPONEN UTAMA, DAN PEMBONGKARAN', INPUT_ASET)),
              ('Unit Economics', '^', (JM, FM + FS)), ('Unit Economics', JM, ('PER KWH NETO TERJUAL (LAPIS KHUSUS)', UE))]
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
KOSONG_SEL = {K+'SISA_ENERGI_PROYEKSI', K+'SISA_BULAN_PERJANJIAN'}     # kosong berarti belum beroperasi, bukan nol: diuji ISBLANK per sel
BULANAN = {K+'KWH_DIMINTA', K+'ESKALASI_TARIF', K+'ESKALASI_BAHAN_BAKAR', K+'DENDA_KETERSEDIAAN_PCT', K+'MW_TUTUP_OVERHAUL', K+'HARI_HENTI_OVERHAUL', K+'BIAYA_KONSTRUKSI_EPC',
           K+'SISA_ENERGI_PROYEKSI', K+'SISA_BULAN_PERJANJIAN', K+'HARGA_KONTRAK_BAHAN', K+'KOMPONEN_UTAMA_DIGANTI', K+'SISA_UMUR_KOMPONEN', K+'PENGHAPUSAN_KOMPONEN', K+'SISA_BULAN_UMUR_PEMBANGKIT',
           K+'BONGKAR_DIBAYAR', K+'PORSI_BERSAMA_E3', K+'PORSI_BERSAMA_E5', 'L1.12.KAS_DIBATASI_LAIN'}
TOTAL = {i if isinstance(i, str) else i[0]: '' for i in UE[1:]}
TOTAL.update({K+'KWH_JUAL': 'jumlah', K+'KWH_DIMINTA': 'jumlah', K+'PERMINTAAN_KAPASITAS': 'jumlah', K+'PERMINTAAN_ENERGI': 'jumlah', K+'SISA_ENERGI_PROYEKSI': '',
              K+'SISA_BULAN_PERJANJIAN': '', K+'SISA_BULAN_UMUR_PEMBANGKIT': '', K+'IDX_TARIF': '', IDX_BB: '', K+'IDX_ENERGI': '', K+'TARIF_KAPASITAS_EFEKTIF': '',
              K+'TARIF_ENERGI_EFEKTIF': '', K+'HENTI_TOTAL_PCT': '', K+'REND_NETO': '', K+'HARGA_BAHAN_EFEKTIF': ''})
TOTAL.update({i: 'jumlah' for i in FM}); TOTAL.update({i: 'akhir' for i in FS})
TOTAL[K+'F_KERUGIAN_KREDIT'] = 'akhir'
FORMAT = {K+'HEAT_RATE_BRUTO': '0.0000', K+'PAKAI_PENOLONG': '0.0000', K+'JAM_MESIN_PER_KWH': '0.000000', K+'IDX_TARIF': '0.0000', IDX_BB: '0.0000', K+'IDX_ENERGI': '0.0000',
          K+'KWH_DIMINTA': '#,##0', K+'KWH_JUAL': '#,##0', K+'PERMINTAAN_ENERGI': '#,##0', K+'PERMINTAAN_KAPASITAS': '#,##0', K+'SISA_ENERGI_PROYEKSI': '#,##0',
          K+'TARIF_ENERGI_EFEKTIF': '#,##0.00', K+'HARGA_BAHAN_EFEKTIF': '#,##0.00', K+'FAKTOR_KAPASITAS': '0.0000', K+'KETERSEDIAAN_UNIT': '0.0000',
          K+'HENTI_TOTAL_PCT': '0.0000', K+'REND_NETO': '0.0000', E3+'KOEF_IKUTAN': '0.000000', E3+'ENERGI_UNIT': '0.0000', E5+'JAM_ORANG_UNIT': '0.000000',
          E5+'JAM_ALAT_UNIT': '0.000000', E5+'RESEP_UNIT': '0.000000', E5+'LUAS_UNIT': '#,##0.000'}
FORMAT.update({i if isinstance(i, str) else i[0]: '#,##0.00' for i in UE[1:12]})
LABEL = {E3+'PORSI_INTERNAL': 'Porsi penjualan ke engine perjanjian', E5+'PORSI_INTERNAL': 'Porsi penjualan ke engine pembangkitan',
         E5+'TERJUAL': 'MW-jam dan kWh terjual', E5+'KAP_BULAN': 'Kapasitas MW-jam dan kWh per bulan',
         'L1.12.KAS_DIBATASI_LAIN': 'Rekening cadangan pembayaran utang, saldo akhir bulan', 'AWAL:L1.12.KAS_DIBATASI_LAIN': 'Rekening cadangan pembayaran utang',
         # pos laporan blok engine dipakai untuk pembangkit: label disesuaikan (kode tetap)
         A+'E3_ROYALTI': 'Kekurangan ambil-atau-bayar bahan bakar, pembangkitan', A+'E3_DEPLESI': 'Penyusutan dan penghapusan komponen utama, pembangkitan',
         A+'E3_PROVISI_ENGINE': 'Penambahan provisi pembongkaran, pembangkitan', A+'N_E3_PROVISI_LAIN': 'Provisi pembongkaran, pembangkitan',
         A+'N_E3_UTANG_ROYALTI': 'Utang ambil-atau-bayar bahan bakar, pembangkitan', A+'N_E3_ASET_LAIN': 'Komponen utama dikapitalisasi, pembangkitan',
         A+'E3_AKRESI': 'Akresi provisi pembongkaran, pembangkitan', A+'K_E3_ASET_LAIN': 'Penggantian komponen utama, pembangkitan',
         A+'E5_PDPT': 'Pendapatan kapasitas dan energi, perjanjian', A+'E5_PDPT_KONSTR': 'Pendapatan konstruksi, perjanjian',
         A+'E5_HPP': 'Beban pokok penagihan dan pengelolaan perjanjian, perjanjian', A+'E5_BEBAN_KONSTR': 'Beban konstruksi, perjanjian',
         A+'E3_HPP': 'Beban pokok pembangkitan, pembangkitan', A+'N_E5_PIUT_KONS': 'Aset keuangan konsesi (piutang perjanjian dijamin), perjanjian'}
CATATAN = [
 'Data REKAAN. Paket ini TIDAK punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung sel demi sel dan lolos uji ubah asumsi. Status usulan.',
 'Dua engine dalam satu entitas: pembangkitan (dua unit pembangkit termal, konversi kWh bruto ke kWh neto) dan perjanjian jual beli tenaga listrik (kapasitas kontrak dan energi). Satu set laba rugi, neraca, dan arus kas.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Energi diminta pembeli menurut dispatch menjadi volume produksi pembangkitan dan permintaan energi perjanjian. Pembangkitan tidak punya pendapatan; pendapatan kapasitas dan energi milik engine perjanjian.',
 'Hari henti overhaul perjanjian menambah waktu henti pembangkit. Pembangkit beroperasi 24 jam: hari libur lapis umum nol, jadi hari kerja = hari kalender.',
 'Perjanjian dicatat CAMPURAN: 60% nilai konstruksi dijamin pembayaran kapasitas (aset keuangan berbunga efektif; bagian kapasitas itu bukan pendapatan), sisanya hak konsesi diamortisasi menurut energi dan garis lurus.',
 'Biaya SDM langsung, SDM tidak langsung, staf, dan penyusutan aset pembangkit lapis umum dibagi 85% pembangkitan dan 15% penagihan (cek di sheet Cek).',
 'Pendapatan konstruksi ditempatkan di kanal pembeli, bukan kanal konstruksi: lihat CATATAN-PAKET.md celah 1 (permintaan kapasitas tanpa kanal).',
 'Slot royalti, deplesi, dan provisi engine pembangkitan dipakai untuk kekurangan ambil-atau-bayar bahan bakar, komponen utama, dan provisi pembongkaran.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

SPEK3, SPEK5 = MM.spek(E3M, 'ASET_LAIN'), MM.spek(E5M, 'KONSESI')
_u3 = MM.engine(U, E3M, S3, SPEK3)[3]                 # urutan blok Asumsi engine pembangkitan, ditambah blok isian aset kelolaan engine
_u3 = _u3[:_u3.index('OVERHEAD PABRIK MENGIKUTI JAM MESIN') + 1] + [SISIP_BLOK[0][2][0]] + _u3[_u3.index('OVERHEAD PABRIK MENGIKUTI JAM MESIN') + 1:]
_khusus = dict(URUT_BLOK={A3: _u3}, BARIS=BARIS, BUKA_TETAP=BUKA_TETAP, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, KOSONG_SEL=KOSONG_SEL, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL,
               LABEL=LABEL)
globals().update(MM.gabung(U, [(E3M, S3, SPEK3), (E5M, S5, SPEK5)], _khusus, UT=UT))
BARIS['L1.15.TOTAL_ASET'] = dict(BARIS['L1.15.TOTAL_ASET'], rumus=BARIS['L1.15.TOTAL_ASET']['rumus'].replace(' + L1.12.KAS_DIBATASI_LAIN', ''))
BARIS[A+'N_TAKLANCAR'] = dict(BARIS[A+'N_TAKLANCAR'], rumus=BARIS[A+'N_TAKLANCAR']['rumus'] + ' + ' + A + 'N_KAS_CADANGAN')
# aset keuangan konsesi (piutang jangka panjang yang dilunasi pembayaran kapasitas sepanjang masa perjanjian): susunan_multi menaruhnya di aset
# lancar lain; di sini dipindah ke aset tidak lancar, sama dengan E5.konsesi_luas paket satu engine (OPS-75). Jumlah aset tidak berubah.
_PK = A + 'N_E5_PIUT_KONS'
BARIS[A+'N_LANCAR'] = dict(BARIS[A+'N_LANCAR'], rumus=BARIS[A+'N_LANCAR']['rumus'].replace(' + ' + _PK, ''))
BARIS[A+'N_TAKLANCAR'] = dict(BARIS[A+'N_TAKLANCAR'], rumus=BARIS[A+'N_TAKLANCAR']['rumus'].replace(A + 'N_E5_HAK', A + 'N_E5_HAK + ' + _PK))
for _sh, _bl in SHEET:
    if _sh != 'Neraca': continue
    _ids = dict(_bl)['ASET']; _q = next(q for q in _ids if U.idb(q) == _PK); _ids.remove(_q)
    _ids.insert(next(n for n, q in enumerate(_ids) if U.idb(q) == A + 'N_E5_HAK') + 1, _q)
BARIS['L1.15.AK_INVESTASI'] = dict(BARIS['L1.15.AK_INVESTASI'], rumus=BARIS['L1.15.AK_INVESTASI']['rumus'] + ' + ' + A + 'K_KAS_CADANGAN')


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    MM.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-77, mesin hitung berdimensi')
