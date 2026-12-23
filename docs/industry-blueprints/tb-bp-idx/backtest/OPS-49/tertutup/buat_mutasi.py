"""Daftar mutasi OPS-49 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
E, W, X = 'L2.E5.', 'L2.E8.', 'L3.OPS49.'
M = [
 ('kapasitas kamar lupa tempat tidur tutup', E + 'UNIT_TERSEDIA', f' - {E}UNIT_TUTUP[t]', '', 'tempat tidur tutup diabaikan'),
 ('hari rawat tidak dibatasi kapasitas', E + 'TERJUAL', f'{E}KAP_BULAN[t] / JUMLAH_c({E}PERMINTAAN_BP[t,c])', 'L1.0.SATU', 'hari rawat tidak dibatasi kapasitas'),
 ('paket per kasus tidak dibagi lama rawat', X + 'GAP_TARIF', f'{X}TARIF_PAKET_KASUS[t,c] / {X}ALOS[t]', f'{X}TARIF_PAKET_KASUS[t,c]', 'paket per kasus tidak dibagi lama rawat'),
 ('selisih klaim kamar dihitung sebelum potongan', E + 'KLAIM', f'({E}PDPT_KOTOR[t,c] - {E}DISKON[t,c])', f'{E}PDPT_KOTOR[t,c]', 'klaim kamar sebelum potongan'),
 ('aset kontrak kamar dibagi hari kerja', E + 'ASET_KONTRAK', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'aset kontrak kamar hari kerja'),
 ('dasar piutang kamar tidak dikurangi uang muka diperhitungkan', E + 'IF_DASAR_PIUTANG', f' - {E}DIAKUI_MUKA[c]', '', 'piutang kamar tanpa uang muka'),
 ('jasa visite tidak masuk upah borongan', E + 'UPAH_VARIABEL', f' + JUMLAH_q({E}VOL_LAYANAN_Q[q] * {E}TARIF_BORONG_Q[q])', '', 'jasa visite tidak masuk upah borongan'),
 ('upah harian bangsal dan jasa visite tanpa indeks upah', E + 'UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah harian bangsal tanpa indeks upah'),
 ('BMHP untuk tindakan keperawatan tidak dihitung', E + 'PAKAI_LAYANAN', f'{E}RESEP_LAYANAN[q,m]', 'L1.0.NOL', 'BMHP tindakan keperawatan tidak dihitung'),
 ('tarif pool air bangsal dikalikan jam alat', E + 'POOL_AIR_GERAK', E + 'VOL_OUTPUT_T[t]', E + 'JAM_MESIN_T[t]', 'tarif air jam alat'),
 ('upah langsung bangsal tanpa porsi biaya bersama', E + 'UPAH_T', f'(L1.9.BIAYA_SDM[k=LANGSUNG] * {E}PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah bangsal lupa porsi'),
 ('layanan ditolak tidak dikurangkan dari permintaan', W + 'VOL_JUAL', f' - {W}TOLAK_UNIT[p,c]', '', 'layanan ditolak tidak dikurangkan'),
 ('layanan tanpa tagihan tidak ikut dikerjakan', W + 'VOL_KERJA_P', f' + {W}VOL_BOCOR_P[p]', '', 'layanan tanpa tagihan tidak ikut dikerjakan'),
 ('selisih klaim layanan tanpa porsi klaim ditolak', X + 'SELISIH_KLAIM_LAYANAN', f' + {X}KLAIM_DITOLAK_LAYANAN[p,c]', '', 'selisih klaim layanan tanpa klaim ditolak'),
 ('dasar tagihan mengurangkan saldo aset kontrak bukan kenaikannya', W + 'TAGIHAN', f' - AWAL({W}ASET_BELUM_TAGIH[c])', '', 'dasar tagihan mengurangkan saldo aset kontrak'),
 ('dasar tagihan lupa mengurangkan pendapatan dari uang muka', W + 'TAGIHAN', f' - {W}DIAKUI_DARI_MUKA[c]', '', 'dasar tagihan lupa uang muka'),
 ('jasa medis dihitung dari pendapatan neto', X + 'JASA_MEDIS_UNIT', f'{W}PDPT_KOTOR[p,c]', f'{W}PDPT_NETO[p,c]', 'jasa medis dari pendapatan neto'),
 ('jasa medis tanpa indeks inflasi', W + 'BIAYA_SUBKON', ' * L1.1.IDX_INFL', '', 'jasa medis tanpa indeks inflasi'),
 ('pemakaian bahan layanan lupa susut dan kedaluwarsa', W + 'PAKAI', f' * (L1.0.SATU + {W}SELISIH_PAKAI[m])', '', 'bahan layanan lupa susut kedaluwarsa'),
 ('target stok bahan layanan memakai pemakaian bulan itu', W + 'STOK_TARGET', f'BERIKUT({W}PAKAI_M[m])', f'{W}PAKAI_M[m]', 'target stok obat bulan itu'),
 ('jam alat lini lupa porsi pekerjaan ulang', W + 'JAM_ALAT_P', f' * (L1.0.SATU + {W}ULANG_PCT[p])', '', 'jam alat lini lupa porsi ulang'),
 ('faktor serap layanan memakai utilisasi tertagih', W + 'UTIL_PENENTU', W + 'UTIL_TOTAL[r]', W + 'UTIL_TAGIH[r]', 'faktor serap memakai utilisasi tertagih'),
 ('porsi terserap memakai jam tersedia tanpa lembur', W + 'TERSERAP_PCT', f'JUMLAH_r({W}JAM_DIBUTUHKAN[r]) / JUMLAH_r({W}JAM_KAPASITAS[r])', f'JUMLAH_r({W}JAM_DIBUTUHKAN[r]) / JUMLAH_r({W}JAM_TERSEDIA[r])', 'porsi terserap tanpa jam lembur'),
 ('tarif pool kendaraan dikalikan jam alat', W + 'POOL_KENDARAAN_GERAK', W + 'JAM_ORANG_P[p]', W + 'JAM_ALAT_P[p]', 'tarif kendaraan jam alat'),
 ('upah harian layanan tidak masuk lapis umum', 'L2.IF.UPAH_VARIABEL', f' + {W}IF_UPAH_VARIABEL', '', 'upah harian layanan tidak masuk lapis umum'),
 ('utang gaji kelompok langsung dicatat lagi di engine layanan', W + 'IF_LIAB_OPS_LAIN', f'JUMLAH_c({W}PDPT_MUKA[c])', f'JUMLAH_c({W}PDPT_MUKA[c]) + L1.9.UTANG_GAJI[k=LANGSUNG]', 'utang gaji langsung dicatat lagi'),
 ('uang muka kontrak diterima tidak masuk dasar PPN', W + 'IF_DASAR_PPN', f' + {W}UM_KONTRAK_TERIMA[c]', '', 'uang muka kontrak tidak masuk dasar PPN'),
 ('biaya bahan layanan memakai harga beli bukan harga rata-rata', W + 'BIAYA_BAHAN', f'{W}HARGA_RATA[m]', f'{W}HARGA_BAHAN[m]', 'biaya bahan layanan memakai harga beli'),
 ('biaya bahan bangsal per kamar memakai harga beli bukan harga rata-rata', E + 'BIAYA_BAHAN_T', f'{E}HARGA_RATA[m]', f'{E}HARGA_BAHAN[m]', 'biaya bahan bangsal memakai harga beli'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-49/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
