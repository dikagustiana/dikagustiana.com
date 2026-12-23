"""Tulis MUTASI.csv (nama,id,lama,baru). Tiap 'lama' potongan persis kolom rumus; nama sama dengan cabang di hitung_tangan.py."""
import csv
D = '/home/claude/backtest/OPS-42/'
S42 = 'L3.OPS42.SUSUT_ANGKUT_PCT[p=BBM industri]'
MUT = [
 ('pemenuhan memakai yang lebih besar', 'L3.OPS42.PEMENUHAN_ALOKASI', 'MIN(', 'MAKS('),
 ('susut gabungan lupa susut angkut', 'L3.OPS42.SUSUT_PCT_GABUNG', ' + L3.OPS42.SUSUT_ANGKUT_PCT[p]', ''),
 ('trip truk tangki tanpa susut angkut', 'L3.OPS42.TRIP_BBM', f'L2.E1.VOL_JUAL_BP[p=BBM industri,c] / (L1.0.SATU - {S42})', 'L2.E1.VOL_JUAL_BP[p=BBM industri,c]'),
 ('trip truk gas lupa gas curah', 'L3.OPS42.TRIP_GAS', 'L2.E1.VOL_JUAL_BP[p=gas curah,c] / (L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p=gas curah])', 'L1.0.NOL'),
 ('target stok depot memakai penjualan bulan itu', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]'),
 ('biaya rata-rata lupa rabat', 'L2.E1.HPP_UNIT', ' - L2.E1.RABAT_BELI_RP[p]', ''),
 ('kompensasi dari stok akhir', 'L2.E1.PP_RP', 'AWAL(L2.E1.STOK_UNIT[p])', 'L2.E1.STOK_UNIT[p]'),
 ('piutang klaim pemasok tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', ' - L2.E1.KLAIM_DITOLAK[r]', ''),
 ('bunga pembiayaan stok dari saldo akhir', 'L2.E1.BUNGA_PEMBIAYAAN', 'AWAL(L2.E1.SALDO_PEMBIAYAAN)', 'L2.E1.SALDO_PEMBIAYAAN'),
 ('faktor serap depot memakai utilisasi ruang saja', 'L2.E1.FAKTOR_SERAP', 'MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG)', 'L2.E1.UTIL_RUANG'),
 ('bagian bertarif depot tidak masuk biaya layan', 'L2.E1.OVH_PRODUK', ' + L2.E1.OVH_GERAK[p]', ''),
 ('borongan depot lupa indeks upah', 'L2.E1.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', ''),
 ('hari siap armada memakai hari kalender', 'L2.E6.HARI_SIAP', 'L1.1.HARI_KERJA', 'L1.1.HARI_KAL'),
 ('jarak kosong sebagai persen jarak bermuatan', 'L2.E6.JARAK_TOTAL', 'L2.E6.JARAK_MUAT[v] / (L1.0.SATU - L2.E6.KOSONG_PCT[v])', 'L2.E6.JARAK_MUAT[v] * (L1.0.SATU + L2.E6.KOSONG_PCT[v])'),
 ('target input armada memakai pemakaian bulan itu', 'L2.E6.STOK_TARGET', 'BERIKUT(L2.E6.PAKAI_M[m])', 'L2.E6.PAKAI_M[m]'),
 ('uang jalan lupa indeks inflasi', 'L2.E6.BEBAN_UJ', ' * L1.1.IDX_INFL', ''),
 ('asuransi armada lupa dibagi dua belas', 'L2.E6.POOL_ASURANSI', ' / L1.0.BULAN_PER_TAHUN', ''),
 ('penyusutan bersama di pool armada tanpa porsi', 'L2.E6.POOL_PENY', '(L1.11.PENY_TUJUAN[u=PABRIK] * L2.E6.PORSI_BERSAMA) + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E6.PORSI_BERSAMA)', 'L1.11.PENY_TUJUAN[u=PABRIK] + L1.12.PENY_ROU_TUJUAN[u=PABRIK]'),
 ('unit armada baru tidak kena PPN masukan', 'L2.E6.IF_DASAR_PPN_MASUKAN', 'L2.E6.IF_CAPEX_LAIN', 'L1.0.NOL'),
 ('uang jalan masuk lagi ke overhead tunai', 'L2.E6.IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v]', 'L2.E6.BEBAN_SERVIS[v] + L2.E6.BEBAN_UJ[v]'),
 ('overhead tunai lupa servis armada', 'L2.E6.IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v] + ', ''),
 ('cicilan unit baru dari seluruh harga perolehan tiap bulan', 'L2.E6.PENY_UNIT_BARU', 'L2.E6.CAPEX_SUSUT[v]', 'L2.E6.BRUTO_BARU[v]'),
 ('piutang klaim asuransi melebihi klaim bulan itu', 'L2.E6.PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', '(L2.E6.HARI_KLAIM / L1.1.HARI_KAL)'),
 ('klaim saat terima tidak mengurangi persediaan', 'L2.E1.KLAIM_TERIMA_RP', 'L2.E1.UNIT_KLAIM_TERIMA[p]', 'L1.0.NOL'),
 ('antarmuka upah lupa premi armada', 'L2.IF.UPAH_VARIABEL', ' + L2.E6.IF_UPAH_VARIABEL', ''),
 ('antarmuka beban keuangan lupa bunga stok', 'L2.IF.BEBAN_KEUANGAN', 'L2.E1.IF_BEBAN_KEUANGAN', 'L1.0.NOL'),
]
w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n'); w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(MUT)
print(len(MUT))
