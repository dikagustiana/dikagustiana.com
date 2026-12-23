"""Daftar mutasi OPS-62 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
E, W, X = 'L2.E5.', 'L2.E6.', 'L3.OPS62.'
M = [
 ('ton ditagih lupa minimum tagih', E + 'TAGIH', E + 'MIN_TAGIH[t,c]', 'L1.0.NOL', 'minimum tagih'),
 ('klaim dihitung sebelum potongan', E + 'KLAIM', f'({E}PDPT_KOTOR[t,c] - {E}DISKON[t,c])', f'{E}PDPT_KOTOR[t,c]', 'klaim sebelum potongan'),
 ('retainer dan surcharge dari ton ditagih', E + 'VOL_LAYANAN', E + 'TERJUAL[t,c]', E + 'TAGIH[t,c]', 'layanan dari ton ditagih'),
 ('uang muka dihitung dari pendapatan neto', X + 'UANG_MUKA_TERIMA', E + 'PDPT_KOTOR[t,c]', E + 'PDPT_NETO[t,c]', 'uang muka dari neto'),
 ('dasar piutang tidak dikurangi uang muka diperhitungkan', E + 'IF_DASAR_PIUTANG', f' - {E}DIAKUI_MUKA[c]', '', 'piutang tanpa uang muka'),
 ('uang muka diterima tanpa PPN keluaran', E + 'IF_DASAR_PPN', f' + {E}TERIMA_MUKA[c]', '', 'PPN tanpa uang muka'),
 ('pungutan titipan dihitung setelah klaim', E + 'PUNGUT', f'{E}PDPT_KOTOR[t,c] - {E}DISKON[t,c]', f'{E}PDPT_NETO[t,c]', 'pungutan dari neto'),
 ('aset kontrak dibagi hari kerja', E + 'ASET_KONTRAK', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'aset kontrak hari kerja'),
 ('ton ditimbun lupa residu jalur sortir', X + 'TON_TIMBUN', f' + {X}RESIDU_SORTIR_PCT * JUMLAH_c({E}TERJUAL[t=jalur sortir dan daur ulang,c])', '', 'lupa residu sortir'),
 ('volume sel dikali kepadatan', X + 'M3_TERPAKAI_MODEL', f') / {X}KEPADATAN_URUG)', f') * {X}KEPADATAN_URUG)', 'volume sel dikali kepadatan'),
 ('akresi provisi setahun dibebankan sebulan', E + 'AKRESI_PROVISI', ' / L1.0.BULAN_PER_TAHUN', '', 'akresi setahun'),
 ('PPN masukan lupa pekerjaan penutupan', E + 'BLOK_PPN_MASUKAN', f' + {E}PAKAI_PROVISI[o]', '', 'PPN masukan tanpa pekerjaan penutupan'),
 ('sanksi tidak masuk pendapatan beban lain', E + 'BLOK_PL_LAIN', f' - JUMLAH_o({E}BEBAN_DENDA[o])', '', 'denda tidak masuk laba rugi'),
 ('target stok bahan olah memakai pemakaian bulan itu', E + 'STOK_TARGET', f'BERIKUT({E}PAKAI_M[m])', f'{E}PAKAI_M[m]', 'target stok bulan itu'),
 ('tarif pool air dikalikan jam alat', E + 'POOL_AIR_GERAK', E + 'VOL_OUTPUT_T[t]', E + 'JAM_MESIN_T[t]', 'tarif air jam alat'),
 ('upah operator tanpa porsi biaya bersama', E + 'UPAH_T', f'(L1.9.BIAYA_SDM[k=LANGSUNG] * {E}PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah fasilitas lupa porsi'),
 ('trip dihitung dari ton terolah', X + 'TRIP_ANGKUT', E + 'TAGIH[t,c]', E + 'TERJUAL[t,c]', 'trip dari ton terolah'),
 ('angkutan pihak ketiga dari seluruh trip', W + 'SEWA_VENDOR', W + 'VOL_SUBKON[v,c]', W + 'VOL_BP[v,c]', 'vendor seluruh trip'),
 ('truk tersedia memakai unit akhir bulan itu', W + 'UNIT_TERSEDIA', f'AWAL({W}UNIT_AKHIR[v])', f'{W}UNIT_AKHIR[v]', 'unit tersedia akhir bulan'),
 ('km kosong sebagai tambahan persen', W + 'JARAK_TOTAL', f'{W}JARAK_MUAT[v] / (L1.0.SATU - {W}KOSONG_PCT[v])', f'{W}JARAK_MUAT[v] * (L1.0.SATU + {W}KOSONG_PCT[v])', 'km kosong tambahan persen'),
 ('utilisasi armada memakai seluruh trip', W + 'HARI_JALAN', W + 'VOL_SENDIRI_V[v]', W + 'VOL_JUAL_V[v]', 'utilisasi seluruh trip'),
 ('tarif bengkel dikalikan unit-hari terpakai', W + 'POOL_BENGKEL_GERAK', W + 'UNIT_HARI_SIAP[v]', W + 'HARI_JALAN[v]', 'tarif bengkel hari terpakai'),
 ('amortisasi docking lupa saldo pembuka', W + 'DOCKING_AMORT', f' + {W}DOCKING_AMORT_BUKA[v]', '', 'docking lupa saldo pembuka'),
 ('laba pelepasan truk lupa nilai buku', W + 'LABA_LEPAS', f' - {W}BUKU_LEPAS[v]', '', 'laba lepas lupa nilai buku'),
 ('PPN masukan lupa pembelian truk dan docking', W + 'IF_DASAR_PPN_MASUKAN', W + 'IF_CAPEX_LAIN', 'L1.0.NOL', 'PPN masukan tanpa unit baru'),
 # revisi 10
 ('uang jalan ikut overhead tunai', W + 'IF_OVH_TUNAI', f'{W}BEBAN_SERVIS[v]', f'{W}BEBAN_SERVIS[v] + {W}BEBAN_UJ[v]', 'uang jalan di overhead tunai'),
 ('truk yang dilepas tetap disusutkan', W + 'UNIT_BUKA_ASAL', f' * (L1.0.SATU - {W}PORSI_LEPAS[v])', '', 'unit lepas tetap disusutkan'),
 ('porsi unit dilepas dibagi unit akhir bulan itu', W + 'PORSI_LEPAS', f' / AWAL({W}UNIT_KELOLA[v])', f' / {W}UNIT_KELOLA[v]', 'porsi lepas dari unit akhir'),
 ('dasar penyusutan truk baru memakai harga perolehan kumulatif', W + 'CAPEX_SUSUT', f'{W}CAPEX_UNIT[v] - {W}BRUTO_LEPAS[v]', f'{W}BRUTO_BARU[v]', 'dasar unit baru kumulatif'),
 ('truk baru memakai sisa umur truk pembuka', W + 'PENY_UNIT_BARU', f'{W}UMUR_UNIT[v]', f'{W}UNIT_SISA_UMUR[v]', 'unit baru memakai sisa umur'),
 ('hari piutang tanpa pendapatan material', X + 'HARI_PIUTANG', f' / ({X}F_JASA + {X}F_MATERIAL)', f' / {X}F_JASA', 'hari piutang tanpa material'),
 # revisi 11
 ('piutang klaim tidak dibatasi sebesar klaimnya', 'L2.E6.PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'L2.E6.HARI_KLAIM / L1.1.HARI_KAL', 'klaim tanpa batas'),
 ('beban bahan olah dinilai harga beli bulan itu', 'L2.E5.BIAYA_BAHAN_T', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'bahan dinilai harga beli'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-62/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
