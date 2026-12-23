"""Susunan workbook PRD-80 (kompleks kilang dan pabrik pupuk rekaan: umpan gabungan diolah menjadi produk ringan, tengah, dan berat dengan
biaya gabungan menurut nilai jual relatif; pupuk urea dari gas umpan; jasa olah umpan pelanggan; penugasan pemerintah dengan klaim subsidi):
lapis khusus dan skenario, di atas lapis umum dan engine E3.

Berkas ini yang dibaca bangun_excel.py. Lapis umum ada di susunan_umum.py dan susunan_umum_tambah.py, engine di susunan_e3.py,
termasuk blok aset kelolaan engine dan provisi (E3.ASET_LAIN: katalis, turnaround, pembongkaran), hak ambil-atau-bayar
bahan (E3.HAK_BAHAN), dan beban
penjualan khusus per kanal (E3.BEBAN_JUAL_KHUSUS: distribusi dan pengantongan).
Skenario: data REKAAN tiga bulan `backtest/PRD-80/masukan` (skenario_prd80/tulis_masukan.py). Paket ini TIDAK punya kunci
hitung tangan; buktinya workbook lawan mesin dan uji ubah asumsi (uji_prd80.sh, uji_ubah_prd80.py).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import susunan_umum as U, susunan_umum_tambah as UT, susunan_e3 as E3
from susunan_umum import A, B, C, R, T, SW
from datetime import date

ENTITAS = 'KOMPLEKS KILANG DAN PUPUK REKAAN'
PERIODE_TEKS, TOTAL_TEKS = 'JANUARI - MARET 2027', 'Total'
K = 'L3.PRD80.'
E = 'L2.E3.'

SISIP = [  # (sheet, blok, sesudah baris, baris lapis khusus)
 ('Asumsi', 'KAPASITAS DAN JAM', '^', [K+'LINI_PROSES', K+'KAP_JAM_PROSES', K+'SHIFT_PROSES', K+'JAM_SHIFT_PROSES', K+'HENTI_LAIN', K+'HARI_HENTI_TA',
                                       K+'KAP_NORMAL_PROSES', K+'ORANG_LINI', K+'JAM_DASAR_UTAMA', K+'JAM_DASAR_PUPUK', K+'ORANG_DASAR_UTAMA', K+'ORANG_DASAR_PUPUK']),
 ('Asumsi', 'RENDEMEN DAN PRODUK IKUTAN', '^', [K+'REND_PUPUK', K+'KOEF_IKUT', K+'HARGA_IKUT', K+'BIAYA_JUAL_IKUT', K+'DIO_IKUT']),
 ('Asumsi', 'PEMAKAIAN BAHAN DAN ENERGI', '^', [K+'RESEP_GAS', K+'RESEP_KIMIA', K+'REWORK_OFFSPEC', K+'ENERGI_GAS_UTAMA', K+'ENERGI_LISTRIK_UTAMA', K+'ENERGI_GAS_PUPUK']),
 ('Asumsi', 'HARGA BAHAN DAN ENERGI', '^', [K+'ACUAN_UMPAN_USD', K+'PREMI_UMPAN_USD', K+'BIAYA_DARAT_UMPAN', K+'HARGA_GAS_USD', K+'HARGA_KIMIA', K+'HARGA_LISTRIK_BELI']),
 ('Asumsi', 'STOK', '^', [K+'DIO_UMPAN', K+'DIO_KIMIA', K+'HARI_WIP_P', K+'DIO_PRODUK', K+'SUSUT_TANGKI', K+'STOK_WAJIB', K+'BIAYA_JUAL_NRV']),
 ('Asumsi', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN', '^', [K+'LISTRIK_TETAP', K+'AIR_UTILITAS', K+'PEML_RUTIN', K+'PEML_BANGUNAN', K+'LINGKUNGAN_LIMBAH', K+'MUTU_LAB',
                                                             K+'ASURANSI_PABRIK']),
 ('Asumsi', 'SALDO AWAL', None, SW(K+'SALDO_KAT', K+'SALDO_TA', K+'SALDO_TOP')),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'CAPEX_ASET_LAIN', [K+'CAPEX_TOTAL']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'DEPLESI_ASET_LAIN', [K+'DEPLESI_TOTAL']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'BEBAN_PROVISI', [K+'PROVISI_BULAN']),
 ('Produksi', 'ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI', E+'AKRESI_LAIN', [K+'AKRESI_BULAN']),
]
SISIP_BLOK = [
 ('Asumsi', 'SKENARIO', ('UMPAN GABUNGAN DAN RENCANA PRODUK', [K+'FAKTOR_OPERASI', K+'TARGET_LAIN', K+'HASIL_PCT', K+'GABUNGAN', K+'PORSI_UTAMA', K+'SHARE_KANAL',
                                                              K+'KUOTA_PENUGASAN', K+'BIAYA_LANJUT'])),
 ('Asumsi', 'UMPAN GABUNGAN DAN RENCANA PRODUK', ('HARGA, PENUGASAN, DAN SUBSIDI', ['L1.1.KURS', K+'HARGA_ACUAN_USD', K+'PREMI_USD', K+'PENYESUAIAN_HARGA', K+'DISKON_VOLUME',
                                                  K+'KLAIM_MUTU', K+'HET', K+'MARGIN_SUBSIDI', K+'KOREKSI_VERIF', K+'TARIF_OLAH', K+'ONGKOS_DIST', K+'PORSI_VALAS_UTANG'])),
 ('Asumsi', 'STOK', ('GAS AMBIL-ATAU-BAYAR, KATALIS, TURNAROUND, DAN PEMBONGKARAN', [
  K+'MIN_GAS_HARIAN', K+'MIN_GAS_PCT', K+'PORSI_BISA_DIAMBIL', K+'SISA_SUSULAN', K+'PAKAI_SUSULAN', K+'KATALIS_PASANG', K+'KAP_KATALIS', K+'TA_BIAYA_KAP', K+'TA_BIAYA_BEBAN',
  K+'SISA_BULAN_TA', K+'TA_HAPUS_SISA', K+'ESTIMASI_BONGKAR', K+'FAKTOR_NK', K+'SISA_BULAN_ARO', K+'TARIF_AKRESI', K+'REALISASI_BONGKAR'])),
 ('Unit Economics', '^', ('PER TON UMPAN', [K+'UMPAN_TON', K+'REV_TON', K+'HARGA_KOM_RATA', K+'SPREAD_UMPAN', K+'SUBSIDI_RATA', K+'UMPAN_RP_TON', K+'ENERGI_RP_TON',
                                           K+'KATALIS_RP_TON', K+'KONVERSI_RP_TON', K+'IDLE_TON', K+'IKUT_TON', B(K+'HPP_TON', **T), B(K+'MARGIN_TON', tebal=1),
                                           K+'GAS_TON_PRODUK', K+'LOSS_PCT'])),
 ('Cek', 'BATAS OPERASI', ('LAPIS KHUSUS', [K+'CEK_KUOTA', K+'CEK_STOK_WAJIB', K+'CEK_ASET_KOMPONEN', K+'CEK_HAK_BAHAN'])),
]
BLOK = {
 'Kilang': [
  ('WAKTU HENTI DAN UMPAN', [K+'HENTI_TOTAL', E+'KAP_BULAN', K+'UMPAN_OLAH', K+'Y_GABUNG', K+'VOL_DASAR', K+'TARGET_JUAL', K+'REND_UTAMA', K+'REND_PUPUK_P']),
  ('BIAYA GABUNGAN MENURUT NILAI JUAL RELATIF', [K+'NRV_P', K+'INPUT_GABUNG', K+'S_RSV', K+'BOBOT_RSV', K+'BOBOT_UTAMA', K+'RESEP_UMPAN', K+'HARGA_UMPAN_USD']),
  ('JAM DAN ENERGI MENURUT PRODUK', [K+'JAM_UTAMA_P', K+'JAM_PUPUK_P', K+'ORANG_UTAMA_P', K+'ORANG_PUPUK_P', K+'ENERGI_GAS_UTAMA_P', K+'ENERGI_LISTRIK_UTAMA_P',
                                     K+'ENERGI_GAS_PUPUK_P', K+'HARGA_GAS_BAKAR', K+'ENERGI_MODEL', K+'PEML_MESIN_TOTAL']),
  ('HARGA, SUBSIDI, DAN DISTRIBUSI', [K+'HARGA_KOM', K+'SUBSIDI_TON', K+'HARGA_PEM', K+'PORSI_SUBSIDI_HARGA', K+'KLAIM_PEM', B(K+'FSLI_19', tebal=1), K+'BEBAN_DIST',
                                      K+'NRV_BERSIH', K+'PENURUNAN_NRV', 'L1.12.FAKTOR_KURS', K+'FSLI_17']),
  ('GAS AMBIL-ATAU-BAYAR', [K+'GAS_DIAMBIL', K+'KURANG_GAS', K+'BAYAR_TOP', K+'HANGUS_TOP', K+'AMORT_TOP', B(K+'SALDO_TOP', tebal=1)]),
  ('KATALIS DAN TURNAROUND', [K+'AMORT_KAT', B(K+'SALDO_KAT', tebal=1), K+'AMORT_TA', B(K+'SALDO_TA', tebal=1), K+'TA_TON', B(K+'TOTAL_KOMP', tebal=1)]),
  ('PEMBONGKARAN', [K+'ESTIMASI_NK']),
 ],
}
URUT_SHEET = ['Asumsi', 'Kilang', 'Penjualan', 'Produksi', 'SDM dan Beban', 'Aset dan Utang', 'MK dan Pajak', 'Laba Rugi', 'Neraca', 'Arus Kas', 'Unit Economics', 'Cek']
URUT_BLOK = {'Asumsi': ['SKENARIO', 'UMPAN GABUNGAN DAN RENCANA PRODUK', 'HARGA, PENUGASAN, DAN SUBSIDI', 'PENJUALAN', 'KALENDER DAN INDEKS', 'KAPASITAS DAN JAM',
                        'RENDEMEN DAN PRODUK IKUTAN', 'PEMAKAIAN BAHAN DAN ENERGI', 'HARGA BAHAN DAN ENERGI', 'STOK',
                        'GAS AMBIL-ATAU-BAYAR, KATALIS, TURNAROUND, DAN PEMBONGKARAN', 'OVERHEAD PABRIK, BAGIAN DASAR PER BULAN',
                        'OVERHEAD PABRIK MENGIKUTI JAM MESIN', 'SDM', 'BEBAN JUAL DAN UMUM', 'ASET TETAP DAN SEWA', 'PENDANAAN', 'MODAL KERJA', 'PAJAK', 'SALDO AWAL']}
JUDUL = {'Kilang': 'KILANG, BIAYA GABUNGAN, SUBSIDI, DAN ASET KELOLAAN ENGINE'}
JUDUL_BLOK = {'SALDO AWAL': 'SALDO 31 DESEMBER 2026'}
KOLD = {'Neraca': date(2026, 12, 1)}
LEBUR = {K + 'FSLI_' + str(x) for x in range(1, 29) if x not in (17, 19)} | {K+'CEK_AMORT', K+'CEK_ASET_BUKU', K+'CEK_PROVISI', K+'CEK_NRV', K+'CEK_KURS_UTANG',
         K+'CEK_MASSA_GABUNGAN', K+'CEK_OPNAME', K+'CEK_PERS_GL', K+'CEK_UMPAN_TAGIHAN', K+'CEK_ENERGI_METER', K+'CEK_PDPT_GL', K+'CEK_SUBSIDI'}
SARING = {}
BULANAN = {K+'FAKTOR_OPERASI', K+'TARGET_LAIN', K+'HARGA_ACUAN_USD', K+'ACUAN_UMPAN_USD', K+'HARGA_IKUT', K+'DIO_PRODUK', K+'HARI_HENTI_TA', K+'SISA_SUSULAN',
           K+'PAKAI_SUSULAN', K+'KATALIS_PASANG', K+'KAP_KATALIS', K+'TA_BIAYA_KAP', K+'TA_BIAYA_BEBAN', K+'SISA_BULAN_TA', K+'TA_HAPUS_SISA', K+'REALISASI_BONGKAR',
           'L1.1.KURS', K+'HET'}
TOTAL = {i: 'rumus' for i in [K + x for x in 'REV_TON HARGA_KOM_RATA SPREAD_UMPAN SUBSIDI_RATA UMPAN_RP_TON ENERGI_RP_TON KATALIS_RP_TON KONVERSI_RP_TON IDLE_TON IKUT_TON HPP_TON MARGIN_TON GAS_TON_PRODUK LOSS_PCT'.split()]}
TOTAL.update({K+x: '' for x in 'HENTI_TOTAL Y_GABUNG REND_UTAMA REND_PUPUK_P NRV_P S_RSV BOBOT_RSV BOBOT_UTAMA RESEP_UMPAN HARGA_UMPAN_USD JAM_UTAMA_P JAM_PUPUK_P ORANG_UTAMA_P ORANG_PUPUK_P ENERGI_GAS_UTAMA_P ENERGI_LISTRIK_UTAMA_P ENERGI_GAS_PUPUK_P HARGA_GAS_BAKAR HARGA_KOM SUBSIDI_TON HARGA_PEM PORSI_SUBSIDI_HARGA KLAIM_PEM NRV_BERSIH TA_TON ESTIMASI_NK'.split()})
TOTAL.update({K+x: 'akhir' for x in 'SALDO_TOP SALDO_KAT SALDO_TA TOTAL_KOMP PENURUNAN_NRV'.split()})
TOTAL.update({K+x: 'jumlah' for x in 'UMPAN_OLAH UMPAN_TON VOL_DASAR TARGET_JUAL GAS_DIAMBIL KURANG_GAS ENERGI_MODEL CEK_KUOTA CEK_STOK_WAJIB'.split()})
FORMAT = {K+'JAM_DASAR_UTAMA': '0.00000', K+'JAM_DASAR_PUPUK': '0.00000', K+'ORANG_DASAR_UTAMA': '0.000', K+'ORANG_DASAR_PUPUK': '0.000', K+'JAM_UTAMA_P': '0.00000',
          K+'JAM_PUPUK_P': '0.00000', K+'ORANG_UTAMA_P': '0.000', K+'ORANG_PUPUK_P': '0.000', K+'RESEP_GAS': '0.00', K+'RESEP_KIMIA': '0.00', K+'RESEP_UMPAN': '0.0000',
          K+'BOBOT_RSV': '0.0000', K+'BOBOT_UTAMA': '0.0000', K+'ENERGI_GAS_UTAMA': '0.00', K+'ENERGI_LISTRIK_UTAMA': '0.0', K+'ENERGI_GAS_PUPUK': '0.00',
          K+'ENERGI_GAS_UTAMA_P': '0.000', K+'ENERGI_LISTRIK_UTAMA_P': '0.00', K+'ENERGI_GAS_PUPUK_P': '0.00', K+'HARGA_GAS_USD': '0.00', K+'HARGA_UMPAN_USD': '#,##0.00',
          K+'ACUAN_UMPAN_USD': '#,##0.00', K+'PREMI_UMPAN_USD': '#,##0.00', K+'HARGA_ACUAN_USD': '#,##0.00', K+'PREMI_USD': '#,##0.00', K+'GAS_TON_PRODUK': '0.00',
          K+'LOSS_PCT': '0.00%', K+'HENTI_TOTAL': '0.00%', K+'Y_GABUNG': '0.00%', K+'REND_UTAMA': '0.00%', K+'REND_PUPUK_P': '0.00%', K+'TARIF_AKRESI': '0.00%',
          K+'LINI_PROSES': '0', K+'SHIFT_PROSES': '0', K+'JAM_SHIFT_PROSES': '0', K+'ORANG_LINI': '0', 'L1.1.KURS': '#,##0'}
LABEL = {A+'DEPLESI': 'Amortisasi katalis dan turnaround', A+'PROVISI_ENGINE': 'Penambahan provisi pembongkaran', A+'AKRESI': 'Akresi provisi pembongkaran',
         A+'N_ASET_LAIN': 'Katalis dan turnaround', A+'N_PROVISI_LAIN': 'Provisi pembongkaran', A+'K_ASET_LAIN': 'Katalis dan turnaround',
         A+'K_PROVISI_LAIN': 'Provisi pembongkaran', A+'JUAL_KHUSUS': 'Distribusi dan pengantongan', A+'IKUTAN': 'Penjualan produk ikutan (belerang, gas sisa)',
         'AWAL:'+E+'SALDO_ASET_LAIN': 'Katalis dan turnaround', 'AWAL:'+E+'SALDO_HAK_BAHAN': 'Hak ambil-atau-bayar gas', 'AWAL:'+E+'SALDO_PROVISI_LAIN': 'Provisi pembongkaran',
         'AWAL:'+K+'SALDO_KAT': 'Katalis dalam unit (komponen)', 'AWAL:'+K+'SALDO_TA': 'Turnaround dikapitalisasi (komponen)',
         'AWAL:'+K+'SALDO_TOP': 'Hak ambil-atau-bayar gas (komponen)', 'L1.1.KURS': 'Kurs Rp per USD',
         E+'POOL_LISTRIK_TARIF': 'Listrik pabrik per jam unit', E+'POOL_AIR_TARIF': 'Air dan utilitas per jam unit', E+'POOL_PEML_MESIN_TARIF': 'Pemeliharaan unit per jam unit'}
HIDUP = {K+'HET'}                 # tampil walau kosong: kosong berarti produk bukan produk penugasan
KOSONG_SEL = {K+'HET'}            # diuji ISBLANK per sel, sama dengan KOSONG() di mesin
CATATAN = [
 'Data REKAAN. Paket ini tidak punya kunci hitung tangan; angka dibuktikan sama dengan mesin hitung dan lolos uji ubah asumsi.',
 'Harga eceran tertinggi, margin subsidi, dan tarif di sini angka ilustrasi rekaan, bukan angka yang berlaku.',
 'Kuning: isian tetap atau isian bulan pertama. Biru: isian per bulan. Lainnya rumus.',
 'Sel bulan yang berisi rumus mengikuti bulan sebelumnya. Timpa dengan angka untuk mengubah dari bulan itu.',
 'Satuan produk ton; gas dalam mmbtu; listrik dan uap dalam kWh setara. Tiga unit: proses utama, blending dan tangki penerima, amonia dan urea.',
 'Umpan gabungan = kapasitas unit utama x faktor operasi - umpan pelanggan jasa olah. Waktu henti = henti lain + hari turnaround / hari kalender.',
 'Produk gabungan = umpan gabungan x hasil; biaya gabungan dibagi menurut nilai jual neto di titik pisah (bobot nilai jual relatif), jumlah umpan fisik tetap.',
 'Pupuk urea memakai gas umpan di unit amonia dan urea; jasa olah memakai jam dan energi unit utama tanpa umpan sendiri.',
 'Harga kanal pemerintah = harga eceran tertinggi + klaim subsidi (harga pokok x (1 + margin) - harga eceran tertinggi); koreksi verifikasi menjadi klaim.',
 'Katalis diamortisasi menurut umpan diolah; turnaround garis lurus sampai turnaround berikutnya; kekurangan ambil gas di bawah minimum kontrak dibayar'
 ' menjadi hak ambil-atau-bayar: aset operasi (arus kas operasi), dipakai dan hangusnya di beban pokok, tidak ikut penyusutan.',
 'Provisi pembongkaran ditambah sampai nilai kini estimasi dibagi sisa bulan; akresi masuk beban keuangan.',
 'Produk ikutan (belerang, gas sisa) dinilai pada nilai realisasi neto saat terbentuk dan mengurangi biaya produk gabungan.',
 'Listrik, air, dan pemeliharaan unit punya bagian yang mengikuti jam unit. Bagian dasar overhead tetap jumlah per bulan.',
 'Target stok bulan terakhir memakai volume bulan itu sendiri.',
 'Pembanding aktual (meter, opname tangki, tagihan pemasok, berita acara verifikasi, buku besar) tidak disusun: semua bulan BP.',
 'Tiga bulan saja. Lembar Ringkasan, Sensitivitas, dan Register Node belum ada untuk paket ini.',
]

_T = E3.TAMBAH_ASET_LAIN
_rangka = dict(zip(('BARIS', 'BLOK'), UT.lengkapi(*U.rangka(E3.PENDAPATAN, E3.BEBAN_POKOK + E3.BEBAN_POKOK_ASET_LAIN + E3.BEBAN_POKOK_HAK_BAHAN, E3.PERSEDIAAN,
                                                            E3.BEBAN_JUAL_LAIN + E3.BEBAN_JUAL_KHUSUS), aset_lancar_lain=E3.ASET_LANCAR_HAK_BAHAN, **_T)))
_khusus = dict(HIDUP=HIDUP, KOSONG_SEL=KOSONG_SEL, BLOK=BLOK, SISIP=SISIP, SISIP_BLOK=SISIP_BLOK, URUT_SHEET=URUT_SHEET, URUT_BLOK=URUT_BLOK, JUDUL=JUDUL,
               JUDUL_BLOK=JUDUL_BLOK, KOLD=KOLD, LEBUR=LEBUR, SARING=SARING, BULANAN=BULANAN, FORMAT=FORMAT, TOTAL=TOTAL, LABEL=LABEL)
globals().update(U.gabung(U, _rangka, UT, E3, E3.ASET_LAIN, E3.HAK_BAHAN, _khusus))


def SELESAI(wb, peta, g):
    a = U.alat(wb, peta, g, ENTITAS, PERIODE_TEKS)
    U.ringkas_cek(wb, peta, g, a, [U.idb(q) for jd, ids in dict(SHEET)['Cek'] if jd == 'HITUNGAN' for q in ids])
    U.lembar_catatan(wb, g, ENTITAS, CATATAN, 'Sumber: registry TB/BP paket PRD-80 fase 6, mesin hitung berdimensi')
