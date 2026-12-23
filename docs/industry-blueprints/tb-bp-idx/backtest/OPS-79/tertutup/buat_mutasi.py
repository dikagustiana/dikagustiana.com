"""Daftar mutasi OPS-79 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
B12 = ' / L1.0.BULAN_PER_TAHUN'
M = [
 ('tiket di muka tidak dikurangi refund', 'L3.OPS79.TIKET_DIMUKA_NETO', ' * (L1.0.SATU - L3.OPS79.REFUND_PCT[c])', '', 'tiket di muka lupa refund'),
 ('dasar piutang tidak dikurangi tiket di muka yang diperhitungkan', 'L2.E5.IF_DASAR_PIUTANG', ' - L2.E5.DIAKUI_MUKA[c]', '', 'dasar piutang lupa tiket di muka'),
 ('dasar PPN keluaran lupa tiket di muka yang diterima', 'L2.E5.IF_DASAR_PPN', ' + L2.E5.TERIMA_MUKA[c]', '', 'PPN keluaran lupa tiket di muka diterima'),
 ('pungutan penumpang dihitung sebelum potongan', 'L2.E5.PUNGUT', ' - L2.E5.DISKON[t,c]', '', 'pungutan atas pendapatan kotor'),
 ('beban penjualan kanal lupa biaya pembayaran', 'L3.OPS79.BEBAN_PENJUALAN_KANAL', ' + L3.OPS79.BIAYA_PEMBAYARAN[c]', '', 'beban penjualan lupa biaya pembayaran'),
 ('aset kontrak dibagi hari kerja', 'L2.E5.ASET_KONTRAK', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'aset kontrak dibagi hari kerja'),
 ('penyisihan kondisi pengembalian lupa bagian yang diklaim dari deposit', 'L3.OPS79.PENYISIHAN_KEMBALI', ' - L3.OPS79.DEPOSIT_DIKLAIM_DIHARAPKAN', '', 'provisi lupa deposit'),
 ('akresi provisi setahun dibebankan sebulan', 'L2.E5.AKRESI_PROVISI', B12, '', 'akresi provisi setahun'),
 ('kompensasi penumpang tidak masuk laba rugi', 'L2.E5.BLOK_PL_LAIN', ' - JUMLAH_o(L2.E5.BEBAN_DENDA[o])', '', 'kompensasi penumpang tidak dibebankan'),
 ('PPN masukan lupa pekerjaan kondisi pengembalian', 'L2.E5.BLOK_PPN_MASUKAN', ' + L2.E5.PAKAI_PROVISI[o]', '', 'PPN masukan lupa pekerjaan pengembalian'),
 ('tarif air dikalikan jam alat', 'L2.E5.POOL_AIR_GERAK', 'L2.E5.VOL_OUTPUT_T[t]', 'L2.E5.JAM_MESIN_T[t]', 'tarif air dikali jam alat'),
 ('listrik langsung terminal lupa indeks inflasi', 'L2.E5.ENERGI_T', ' * L1.1.IDX_INFL', '', 'listrik langsung lupa indeks inflasi'),
 ('km posisi kosong sebagai tambahan persen atas km bermuatan', 'L2.E6.JARAK_TOTAL', 'L2.E6.JARAK_MUAT[v] / (L1.0.SATU - L2.E6.KOSONG_PCT[v])', 'L2.E6.JARAK_MUAT[v] * (L1.0.SATU + L2.E6.KOSONG_PCT[v])', 'km kosong sebagai tambahan persen'),
 ('target stok input armada memakai pemakaian bulan itu', 'L2.E6.STOK_TARGET', 'BERIKUT(L2.E6.PAKAI_M[m])', 'L2.E6.PAKAI_M[m]', 'target stok armada memakai pemakaian bulan itu'),
 ('beban input armada dinilai harga beli bulan itu', 'L2.E6.BIAYA_INPUT', 'L2.E6.HARGA_RATA[m]', 'L2.E6.HARGA_INPUT[m]', 'beban input dinilai harga beli'),
 ('kapal baru langsung tersedia di bulan pembelian', 'L2.E6.UNIT_TERSEDIA', 'AWAL(L2.E6.UNIT_AKHIR[v])', 'L2.E6.UNIT_AKHIR[v]', 'unit baru langsung tersedia'),
 ('amortisasi docking pembuka dihitung dari sisa saldo', 'L2.E6.DOCKING_AMORT_BUKA', 'L2.E6.DOCKING_BUKA_ASAL[v] / ', 'L2.E6.DOCKING_BUKA_AWAL[v] / ', 'amortisasi docking dari sisa saldo'),
 ('premi asuransi armada setahun dibebankan sebulan', 'L2.E6.POOL_ASURANSI', B12, '', 'asuransi armada setahun'),
 ('tarif bengkel dikalikan unit-hari terpakai', 'L2.E6.POOL_BENGKEL_GERAK', 'L2.E6.UNIT_HARI_SIAP[v]', 'L2.E6.HARI_JALAN[v]', 'tarif bengkel dikali unit-hari terpakai'),
 ('upah awak armada tanpa porsi biaya bersama', 'L2.E6.UPAH_ARMADA', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E6.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah awak lupa porsi bersama'),
 ('penyusutan hak guna di armada lupa porsi biaya bersama', 'L2.E6.POOL_PENY', '(L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E6.PORSI_BERSAMA)', 'L1.12.PENY_ROU_TUJUAN[u=PABRIK]', 'penyusutan hak guna di armada lupa porsi'),
 ('overhead tunai armada lupa jasa prasarana', 'L2.E6.IF_OVH_TUNAI', ' + L2.E6.BEBAN_RUTE[v]', '', 'overhead tunai lupa jasa prasarana'),
 ('PPN masukan lupa pembelian kapal dan docking', 'L2.E6.IF_DASAR_PPN_MASUKAN', 'L2.E6.IF_CAPEX_LAIN', 'L1.0.NOL', 'PPN masukan lupa kapal dan docking'),
 # revisi 10
 ('uang jalan ikut overhead tunai', 'L2.E6.IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v]', 'L2.E6.BEBAN_SERVIS[v] + L2.E6.BEBAN_UJ[v]', 'uang jalan di overhead tunai'),
 ('dasar penyusutan kapal baru memakai harga perolehan kumulatif', 'L2.E6.CAPEX_SUSUT', 'L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]', 'L2.E6.BRUTO_BARU[v]', 'dasar kapal baru kumulatif'),
 ('kapal baru memakai sisa umur kapal pembuka', 'L2.E6.PENY_UNIT_BARU', 'L2.E6.UMUR_UNIT[v]', 'L2.E6.UNIT_SISA_UMUR[v]', 'kapal baru memakai sisa umur'),
 # revisi 11
 ('piutang klaim tidak dibatasi sebesar klaimnya', 'L2.E6.PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'L2.E6.HARI_KLAIM / L1.1.HARI_KAL', 'klaim tanpa batas'),
 ('piutang klaim lupa sisa klaim bulan lalu', 'L2.E6.PIUTANG_KLAIM', 'AWAL(JUMLAH_v(L2.E6.KLAIM_PULIH[v]))', 'L1.0.NOL', 'klaim bulan lalu hilang'),
 ('sisa klaim bulan lalu dibagi hari kalender bulan itu', 'L2.E6.PIUTANG_KLAIM', 'AWAL(L1.1.HARI_KAL)', 'L1.1.HARI_KAL', 'klaim lalu dibagi hari bulan itu'),
 ('biaya makanan dinilai harga beli bulan itu', 'L2.E5.BIAYA_BAHAN_Q', 'L2.E5.HARGA_RATA[m]', 'L2.E5.HARGA_BAHAN[m]', 'bahan dinilai harga beli'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-79/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
