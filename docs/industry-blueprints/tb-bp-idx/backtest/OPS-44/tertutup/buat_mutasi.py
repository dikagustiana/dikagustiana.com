"""Menulis tertutup/MUTASI.csv OPS-44 (nama,id,lama,baru). Kolom kelima = bendera hitung_tangan untuk bukti_mutasi.py."""
import csv
D = '/home/claude/backtest/OPS-44/'
E6, E7, L3 = 'L2.E6.', 'L2.E7.', 'L3.OPS44.'
M = [
 ('unit armada baru langsung beroperasi bulan pembelian', E6 + 'UNIT_TERSEDIA', 'AWAL(L2.E6.UNIT_AKHIR[v])', 'L2.E6.UNIT_AKHIR[v]', 'unit baru langsung beroperasi'),
 ('hari libur yang tetap bekerja tidak dihitung hari siap', E6 + 'HARI_SIAP', ' + L2.E6.HARI_LIBUR_JALAN[v]', '', 'libur kerja diabaikan'),
 ('pemakaian solar tanpa selisih pemakaian', E6 + 'PAKAI', ' * (L1.0.SATU + L2.E6.SELISIH_PAKAI[m])', '', 'tanpa selisih pakai'),
 ('beban input pada harga beli bulan itu, bukan rata-rata', E6 + 'BIAYA_INPUT', 'L2.E6.HARGA_RATA[m]', 'L2.E6.HARGA_INPUT[m]', 'biaya input pada harga beli'),
 ('servis dan suku cadang tanpa indeks inflasi', E6 + 'BEBAN_SERVIS', ' * L1.1.IDX_INFL', '', 'servis tanpa indeks'),
 ('premi operator dan upah harian tanpa indeks upah', E6 + 'UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'premi tanpa indeks upah'),
 ('upah operator armada tanpa porsi biaya bersama', E6 + 'UPAH_ARMADA', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E6.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah armada tanpa porsi'),
 ('faktor serap armada tanpa batas atas 1', E6 + 'FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E6.UTIL_ARMADA / L2.E6.KAP_NORMAL)', 'L2.E6.UTIL_ARMADA / L2.E6.KAP_NORMAL', 'serap armada tanpa batas'),
 ('bagian mengikuti kegiatan armada tidak masuk overhead kelas', E6 + 'OVH_ARMADA', ' + L2.E6.OVH_GERAK[v]', '', 'gerak armada tidak ke kelas'),
 ('pembelian unit armada tidak masuk dasar PPN masukan', E6 + 'IF_DASAR_PPN_MASUKAN', 'L2.E6.IF_CAPEX_LAIN', 'L1.0.NOL', 'unit armada tanpa ppn masukan'),
 ('penyusutan unit armada baru tidak masuk penyusutan total', E6 + 'IF_PENY_LAIN', ' + L2.E6.PENY_UNIT[v]', '', 'penyusutan unit baru bukan penyusutan'),
 ('biaya armada tidak masuk biaya kontrak kumulatif', E7 + 'BIAYA_KUM', ' + L2.E7.BIAYA_ENGINE_LAIN[r]', '', 'biaya armada tidak masuk progres'),
 ('beban kapasitas menganggur armada ikut dibagi ke kontrak', L3 + 'BIAYA_ARMADA_E7', 'JUMLAH_v(L2.E6.HPP[v]) *', '(JUMLAH_v(L2.E6.HPP[v]) + L2.E6.IDLE) *', 'biaya armada dengan menganggur'),
 ('nilai kontrak tanpa eskalasi solar', L3 + 'TARIF_EFEKTIF', ' + L3.OPS44.ESKALASI_BBM[r,i]', '', 'tanpa eskalasi solar'),
 ('demobilisasi tidak diakui saat serah terima akhir', L3 + 'BEBAN_MOBIL', 'SAMA(L1.1.PERIODE, L2.E7.BULAN_FHO[r]), L1.0.SATU, L1.0.NOL', 'SAMA(L1.1.PERIODE, L2.E7.BULAN_FHO[r]), L1.0.NOL, L1.0.NOL', 'demobilisasi tidak diakui'),
 ('seluruh pekerjaan tambah dianggap sah', E7 + 'NILAI_VO_SAH', ' * L2.E7.VO_SAH_PCT[r]', '', 'vo sah penuh'),
 ('jam orang kontrak tidak dikurangi porsi alat sewa', E7 + 'JAM_ORANG', ' * (L1.0.SATU - L2.E7.PORSI_SUBKON[r,i])', '', 'jam orang tanpa subkon'),
 ('upah langsung kontrak tanpa porsi biaya bersama', E7 + 'UPAH_PROYEK', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah kontrak tanpa porsi'),
 ('faktor serap kontrak tanpa batas atas 1', E7 + 'FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL)', 'L2.E7.UTIL_PENENTU / L2.E7.KAP_NORMAL', 'serap kontrak tanpa batas'),
 ('sisa overhead lapangan tidak dikurangi progres', E7 + 'SISA_OVH', ' * (L1.0.SATU - L2.E7.PROGRES_KUM[r])', '', 'sisa ovh tanpa progres'),
 ('retensi ditagih tanpa retensi ditahan bulan itu', E7 + 'RETENSI_CAIR', ' + L2.E7.RETENSI_DITAHAN[r]', '', 'retensi cair tanpa bulan itu'),
 ('dasar PPN kontrak tanpa uang muka diterima', E7 + 'IF_DASAR_PPN', 'L2.E7.UM_DITERIMA[r: L2.E7.PEMILIK=c] + ', '', 'dasar ppn tanpa uang muka'),
 ('beban pemeliharaan dari termin, bukan pendapatan', E7 + 'BEBAN_PEML', 'L2.E7.PDPT_POC[r]', 'L2.E7.TERMIN_BRUTO[r]', 'pemeliharaan dari termin'),
 # revisi 10
 ('nilai kontrak langsung ikut terkunci sejak kontrak berlaku', E7 + 'NILAI_KONTRAK_AWAL', 'JIKA(KOSONG(L2.E7.NILAI_KONTRAK_LANGSUNG[r]), JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r])), L2.E7.NILAI_KONTRAK_LANGSUNG[r])', 'JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_KONTRAK_LANGSUNG[r])', 'nilai langsung terkunci'),
 ('dasar penyusutan unit baru memakai seluruh harga perolehan, bukan tambahan bulan itu', E6 + 'CAPEX_SUSUT', 'L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]', 'L2.E6.BRUTO_BARU[v]', 'susut dari harga perolehan kumulatif'),
 ('servis dan suku cadang tidak masuk overhead tunai armada', E6 + 'IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v] + ', '', 'servis bukan overhead tunai'),
 ('seluruh upah tidak langsung lapangan dikapitalisasi sebagai pengembangan', E7 + 'KAPITAL_SDM_TL', ' * L2.E7.PORSI_KAPITAL', '', 'upah tl dikapitalisasi penuh'),
 # revisi 11
 ('piutang klaim tanpa batas satu bulan klaim', E6 + 'PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'L2.E6.HARI_KLAIM / L1.1.HARI_KAL', 'piutang klaim tanpa batas satu bulan'),
 ('sisa klaim bulan lalu tidak ikut piutang klaim', E6 + 'PIUTANG_KLAIM', 'L2.E6.HARI_KLAIM - L1.1.HARI_KAL', 'L1.0.NOL', 'klaim bulan lalu tidak ikut'),
 ('kenaikan tarif berlaku surut atas seluruh volume kontrak', L3 + 'NILAI_TARIF', ' * (L1.0.SATU - AWAL(L2.E7.KURVA_S_KUM[r,i]))', '', 'indeks solar berlaku surut'),
 ('volume bulan itu dianggap sudah dikerjakan saat tarif naik', L3 + 'NILAI_TARIF', 'AWAL(L2.E7.KURVA_S_KUM[r,i])', 'L2.E7.KURVA_S_KUM[r,i]', 'volume bulan itu dianggap selesai'),
 ('pekerjaan tambah dinilai pada harga sebaran anggaran', E7 + 'HARGA_VO_EFEKTIF', 'JIKA(KOSONG(L2.E7.HARGA_VO[r,i]), L2.E7.HARGA_KONTRAK[r,i], L2.E7.HARGA_VO[r,i])', 'L2.E7.HARGA_KONTRAK[r,i]', 'vo pada harga sebaran'),
 ('tenaga langsung kontrak masuk beban menganggur walau ada jam orang', E7 + 'SDM_TANPA_JAM', 'JIKA(SAMA(L2.E7.JAM_ORANG_TOTAL, L1.0.NOL), L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)', 'L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA', 'tenaga langsung juga menganggur'),
]
if __name__ == '__main__':
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['nama', 'id', 'lama', 'baru'])
    for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
