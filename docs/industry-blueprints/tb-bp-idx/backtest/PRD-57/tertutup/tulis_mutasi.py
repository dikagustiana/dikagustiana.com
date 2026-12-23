"""Menulis tertutup/MUTASI.csv PRD-57: hanya mutasi yang mengubah angka pada masukan yang ada."""
import csv
M = [
 ('produksi entitas tanpa hak partisipasi', 'L3.PRD57.PRODUKSI_ENT', ' * L3.PRD57.HAK_PARTISIPASI', ''),
 ('produksi lapangan tanpa tambahan laju sumur baru', 'L3.PRD57.PRODUKSI_LAP', ' + L3.PRD57.TAMBAH_LAJU[p]', ''),
 ('pemulihan biaya tanpa porsi produk', 'L3.PRD57.PULIH_VOL', ' * L3.PRD57.ALOK_PULIH[p]', ''),
 ('ekuitas tidak dikurangi volume pemulihan', 'L3.PRD57.EKUITAS_VOL', ' - L3.PRD57.PULIH_VOL[p]', ''),
 ('hak gross split tanpa komponen variabel', 'L3.PRD57.HAK_GS_VOL', ' + L3.PRD57.KOMPONEN_GS[p]', ''),
 ('lifting tanpa penyimpangan jalur', 'L3.PRD57.LIFT_VOL', ' * (L1.0.SATU + L3.PRD57.DEV_LIFT[c])', ''),
 ('harga realisasi tanpa premi jalur', 'L3.PRD57.HARGA_REAL', ' * (L1.0.SATU + L3.PRD57.PREMI_KANAL[p,c])', ''),
 ('pengurang DMO tanpa porsi DMO', 'L3.PRD57.KLAIM_DMO', 'L3.PRD57.DMO_PCT[p] * ', ''),
 ('nilai hak tanpa faktor neto', 'L3.PRD57.NILAI_HAK', ' * L3.PRD57.FAKTOR_NETO[p,c]', ''),
 ('penyesuaian hak tidak masuk pendapatan', 'L2.E3.IF_PDPT_NETO', ' + L2.E3.PDPT_PROGRES[c]', ''),
 ('aset kontrak tanpa menetto liabilitas bulan lalu', 'L2.E3.SALDO_ASET_KONTRAK', ' - AWAL(L2.E3.SALDO_LIAB_KONTRAK[c])', ''),
 ('royalti atas seluruh rezim', 'L3.PRD57.ROYALTI_BULAN', ' * L3.PRD57.REZIM_NON_BH[p]', ''),
 ('royalti atas produksi entitas, bukan hak', 'L3.PRD57.ROYALTI_BULAN', 'L3.PRD57.HAK_VOL[p]', 'L3.PRD57.PRODUKSI_ENT[p]'),
 ('perawatan dibebankan penuh', 'L3.PRD57.PERAWATAN_BEBAN', ' * (L1.0.SATU - L3.PRD57.KAPITAL_PCT)', ''),
 ('belanja aset tanpa perawatan dikapitalisasi', 'L3.PRD57.CAPEX_TOTAL', ' + L3.PRD57.PERAWATAN_KAPITAL', ''),
 ('tarif deplesi tanpa perawatan dikapitalisasi', 'L3.PRD57.TARIF_DEPLESI', ' + L3.PRD57.PERAWATAN_KAPITAL) /', ') /'),
 ('sumur kering tidak dibebankan', 'L3.PRD57.DEPLESI_BULAN', ' + L3.PRD57.HAPUS_SUMUR', ''),
 ('provisi per boe tanpa pengurang saldo awal', 'L3.PRD57.ARO_BOE', ' - AWAL(L2.E3.SALDO_PROVISI_LAIN)', ''),
 ('provisi tanpa realisasi pembongkaran', 'L2.E3.SALDO_PROVISI_LAIN', ' - L2.E3.REALISASI_PROVISI', ''),
 ('tagihan mitra tanpa pengurang cash call', 'L3.PRD57.TALANGAN_MITRA', ' * (L1.0.SATU - L3.PRD57.CASH_CALL_PCT)', ''),
 ('biaya sendiri tanpa belanja modal', 'L3.PRD57.BIAYA_SENDIRI', ' + L2.E3.CAPEX_ASET_LAIN', ''),
 ('target stok tangki memakai bulan berjalan', 'L2.E3.STOK_JADI_TARGET', 'BERIKUT(L2.E3.VOL_JUAL_P[p])', 'L2.E3.VOL_JUAL_P[p]'),
 ('target stok bahan memakai bulan berjalan', 'L2.E3.STOK_TARGET', 'BERIKUT(L2.E3.PAKAI_M[m])', 'L2.E3.PAKAI_M[m]'),
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 ('energi tanpa indeks inflasi', 'L2.E3.ENERGI', ' * L1.1.IDX_INFL', ''),
 ('biaya konversi diserap tanpa energi proses', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-57/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
