"""Menulis MUTASI.csv; `lama` harus muncul tepat sekali di rumus registry."""
import csv
D = '/home/claude/backtest/OPS-68/'
reg = {r['id']: r['rumus'] for f in ('L1', 'L2-E8', 'L2-E12', 'L2-IF', 'L3-OPS-68') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
E, Q, I = 'L2.E8.', 'L2.E12.', ' - L2.IF.PDPT_INTERNAL'
MUT = [
 ('komisi batal tidak mengurangi pendapatan', Q + 'PDPT_SEBELUM_PROMO', ' - L2.E12.KOMISI_BATAL[c]', ''),
 ('nilai ditagih tidak dikurangi refund', Q + 'NILAI_TAGIH', ' - L2.E12.REFUND_GTV[c]', ''),
 ('dasar PPN prinsipal memakai penjualan sebelum refund', Q + 'IF_DASAR_PPN', 'L2.E12.NILAI_TAGIH[c: L2.E12.PERAN=PRINSIPAL]', 'L2.E12.PAKET[c: L2.E12.PERAN=PRINSIPAL]'),
 ('target dana titipan tidak dikurangi komisi dipotong', Q + 'SETOR_T', '(L2.E12.TERIMA_T[c] - L2.E12.KOMISI_T[c]) * L2.E12.HARI_TITIP[c]', 'L2.E12.TERIMA_T[c] * L2.E12.HARI_TITIP[c]'),
 ('kewajiban baru ke pemilik media tidak dikurangi komisi neto', Q + 'BARU_K', ' - L2.E12.KOMISI_NETO[c]', ''),
 ('uang muka pengiklan dari penjualan bulan itu bukan bulan berikut', Q + 'UM_PELANGGAN', 'BERIKUT(L2.E12.GTV_P_TUNAI[c])', 'L2.E12.GTV_P_TUNAI[c]'),
 ('uang muka pengiklan memuat bagian yang dijual kredit', Q + 'GTV_P_TUNAI', ' * (L1.0.SATU - L2.E12.PORSI_KREDIT[c])', ''),
 ('unit batal tidak kembali ke blok', Q + 'UNIT_PAKAI', ' * (L1.0.SATU - L2.E12.REFUND_PCT[c])', ''),
 ('utang biaya langsung tidak dikurangi deposit dipakai', Q + 'UTANG_BIAYA', ' - L2.E12.DEPOSIT_PAKAI[c]', ''),
 ('jam tersedia engine media tanpa porsi biaya bersama', Q + 'JAM_TERSEDIA', ' * L2.E12.PORSI_BERSAMA', ''),
 ('penyusutan ruang engine media tanpa porsi biaya bersama', Q + 'POOL_PENY', '(L1.11.PENY_TUJUAN[u=PABRIK] * L2.E12.PORSI_BERSAMA) + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E12.PORSI_BERSAMA)', 'L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]'),
 ('tarif pusat layanan dikali unit terjual bukan jam layanan', Q + 'POOL_PUSAT_LAYANAN_GERAK', 'JUMLAH_c(L2.E12.JAM_PROSES[c])', 'JUMLAH_c(L2.E12.VOL_JUAL_BP[c])'),
 ('upah layanan dibagi menurut unit terjual bukan jam layanan', Q + 'UPAH_KANAL', 'L2.E12.JAM_PROSES[c] / JUMLAH_c(L2.E12.JAM_PROSES[c])', 'L2.E12.VOL_JUAL_BP[c] / JUMLAH_c(L2.E12.VOL_JUAL_BP[c])'),
 ('diskon kontrak retainer tidak dihitung', E + 'DISKON', ' * L2.E8.DISKON_PCT[p,c]', ' * L1.0.NOL'),
 ('dasar tagihan lupa mengurangkan pendapatan dari uang muka', E + 'TAGIHAN', ' - L2.E8.DIAKUI_DARI_MUKA[c]', ''),
 ('penjualan internal tidak mengurangi dasar piutang', E + 'IF_DASAR_PIUTANG', ' * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])', ''),
 ('faktor serap memakai utilisasi tertagih bukan utilisasi total', E + 'UTIL_PENENTU', 'L2.E8.UTIL_TOTAL[r]', 'L2.E8.UTIL_TAGIH[r]'),
 ('porsi kapasitas terserap memakai jam tersedia tanpa lembur', E + 'TERSERAP_PCT', '/ JUMLAH_r(L2.E8.JAM_KAPASITAS[r])', '/ JUMLAH_r(L2.E8.JAM_TERSEDIA[r])'),
 ('biaya dinas dari order ditagih bukan dikerjakan', E + 'BIAYA_DINAS', 'L2.E8.VOL_KERJA_P[p]', 'L2.E8.VOL_JUAL_P[p]'),
 ('beban tenaga menganggur tanpa porsi biaya bersama', E + 'BENCH', ' * L2.E8.PORSI_BERSAMA', ''),
 ('utang gaji kelompok langsung tercatat dua kali', E + 'IF_LIAB_OPS_LAIN', 'JUMLAH_c(L2.E8.PDPT_MUKA[c])', 'JUMLAH_c(L2.E8.PDPT_MUKA[c]) + L1.9.UTANG_GAJI[k=LANGSUNG]'),
 ('uang muka kontrak tidak masuk dasar PPN', E + 'IF_DASAR_PPN', ' + L2.E8.UM_KONTRAK_TERIMA[c]', ''),
 ('penjualan internal tidak mengurangi dasar PPN', E + 'IF_DASAR_PPN', ' * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])', ''),
 ('tagih ulang perjalanan memuat pekerjaan tanpa tagihan', E + 'PDPT_TAGIH_DINAS', 'L2.E8.VOL_JUAL_P[p] / L2.E8.VOL_KERJA_P[p]', 'L1.0.SATU'),
 ('biaya bahan dinilai harga beli bulan itu bukan harga rata-rata', E + 'BIAYA_BAHAN', 'L2.E8.HARGA_RATA[m]', 'L2.E8.HARGA_BAHAN[m]'),
 ('PPN piutang kanal media dihitung dari nilai tagihan penuh', Q + 'PPN_PIUTANG', 'L2.E12.IF_DASAR_PPN[c]', 'L2.E12.NILAI_TAGIH[c]'),
 ('piutang kanal media tanpa PPN', Q + 'IF_DASAR_PIUTANG', ' + L2.E12.PPN_PIUTANG[c]', ''),
 ('pendapatan tidak dieliminasi penjualan internal', 'L1.15.PENDAPATAN', I, ''),
 ('beban pokok tidak dieliminasi penjualan internal', 'L1.15.HPP', I, ''),
 ('utang bahan tidak dikurangi penjualan internal', 'L1.14.UTANG_BAHAN', I, ''),
 ('upah harian engine media tidak masuk biaya SDM', 'L2.IF.UPAH_VARIABEL', 'L2.E12.IF_UPAH_VARIABEL + ', ''),
 ('tenaga pitch tidak menambah orang kelompok penjualan', 'L1.9.HC', ' + L1.9.HC_KHUSUS[k]', ''),
]
w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['nama', 'id', 'lama', 'baru'])
for m in MUT: assert reg[m[1]].count(m[2]) == 1, (m, reg[m[1]]); w.writerow(m)
print(len(MUT))
