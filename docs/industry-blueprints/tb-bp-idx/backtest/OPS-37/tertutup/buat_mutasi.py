"""Daftar mutasi OPS-37; dijalankan langsung menulis MUTASI.csv. Kolom kelima = bendera peniru di hitung_tangan.hitung()."""
import csv
E = 'L2.E6.'; X = 'L3.OPS37.'
M = [
 ('hari siap memakai hari kalender bukan hari kerja', E+'HARI_SIAP', 'L1.1.HARI_KERJA + ', 'L1.1.HARI_KAL + ', 'hari siap memakai hari kalender'),
 ('tarif per ton dikali tonase bongkar bukan muatan efektif', X+'HARGA_TRIP', 'L2.E6.MUATAN_EFEKTIF[v,c]', 'L3.OPS37.TON_BONGKAR[v,c]', 'harga per ton memakai tonase bongkar'),
 ('surcharge hanya dari trip armada sendiri', E+'PDPT_TAMBAHAN', 'L2.E6.VOL_BP[v,c]', 'L2.E6.VOL_SENDIRI[v,c]', 'surcharge hanya dari trip armada sendiri'),
 ('klaim susut lupa rasio klaim terhadap tarif', X+'KLAIM_SUSUT_PCT', ' * L3.OPS37.PORSI_TANGGUNG[v,c]', '', 'klaim susut lupa rasio tanggung'),
 ('porsi km kosong lupa perjalanan balik yang dapat muatan', X+'KOSONG_BALIK', ' * (L1.0.SATU - L3.OPS37.ORDER_BALIK_PCT[v])', '', 'porsi kosong lupa porsi order balik'),
 ('km kosong ditambahkan sebagai persen km bermuatan', E+'JARAK_TOTAL', 'L2.E6.JARAK_MUAT[v] / (L1.0.SATU - L2.E6.KOSONG_PCT[v])', 'L2.E6.JARAK_MUAT[v] * (L1.0.SATU + L2.E6.KOSONG_PCT[v])', 'km kosong ditambahkan sebagai persen km bermuatan'),
 ('ban per km lupa jumlah ban per truk', X+'BAN_PER_KM', 'L3.OPS37.JUMLAH_BAN[v] / ', 'L1.0.SATU / ', 'ban per km lupa jumlah ban'),
 ('target stok memakai pemakaian bulan itu bukan bulan berikut', E+'STOK_TARGET', 'BERIKUT(L2.E6.PAKAI_M[m])', 'L2.E6.PAKAI_M[m]', 'target stok memakai pemakaian bulan itu'),
 ('beban input dinilai harga beli bulan itu bukan harga rata-rata', E+'BIAYA_INPUT', 'L2.E6.HARGA_RATA[m]', 'L2.E6.HARGA_INPUT[m]', 'beban input dinilai harga beli'),
 ('uang jalan dari seluruh trip termasuk trip vendor', E+'BEBAN_UJ', 'L2.E6.VOL_SENDIRI[v,c]', 'L2.E6.VOL_BP[v,c]', 'uang jalan dari seluruh trip termasuk vendor'),
 ('tarif vendor dikali seluruh trip', E+'SEWA_VENDOR', 'L2.E6.VOL_SUBKON[v,c]', 'L2.E6.VOL_BP[v,c]', 'tarif vendor dikali seluruh trip'),
 ('servis lupa indeks inflasi', E+'BEBAN_SERVIS', ' * L1.1.IDX_INFL', '', 'servis lupa indeks inflasi'),
 ('kasbon dibagi hari kerja bukan hari kalender', E+'KASBON_SALDO', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'kasbon dibagi hari kerja'),
 ('piutang klaim dari biaya darurat bruto', E+'PIUTANG_KLAIM', 'JUMLAH_v(L2.E6.KLAIM_PULIH[v]) * MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL) + JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.0.NOL, AWAL(JUMLAH_v(L2.E6.KLAIM_PULIH[v]))', 'JUMLAH_v(L2.E6.DARURAT[v]) * MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL) + JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.0.NOL, AWAL(JUMLAH_v(L2.E6.DARURAT[v]))', 'piutang klaim dari biaya darurat bruto'),
 ('laba pelepasan unit tanpa mengurangkan nilai buku', E+'LABA_LEPAS', ' - L2.E6.BUKU_LEPAS[v]', '', 'laba lepas tanpa nilai buku'),
 ('penyusutan saldo pembuka unit dari nilai buku bulan lalu', E+'PENY_UNIT_BUKA', 'L2.E6.UNIT_BUKA_ASAL[v] / L2.E6.UNIT_SISA_UMUR[v]', 'AWAL(L2.E6.ASET_UNIT_SALDO[v]) / L2.E6.UNIT_SISA_UMUR[v]', 'penyusutan saldo pembuka unit dari nilai buku bulan lalu'),
 ('pembelian truk tidak masuk dasar PPN masukan', E+'IF_DASAR_PPN_MASUKAN', 'L2.E6.IF_CAPEX_LAIN', 'L1.0.NOL', 'pengeluaran aset engine tidak masuk dasar PPN masukan'),
 ('jam awak lupa jam henti', X+'JAM_AWAK_TRIP', ' + L3.OPS37.JAM_HENTI_TRIP[v,c]', '', 'jam awak lupa jam henti'),
 ('upah harian dan premi lupa indeks upah', E+'UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah harian lupa indeks upah'),
 ('upah awak dibagi menurut unit tersedia bukan kebutuhan awak', E+'UPAH_ARMADA', 'L2.E6.HC_V[v] / JUMLAH_v(L2.E6.HC_V[v])', 'L2.E6.UNIT_TERSEDIA[v] / JUMLAH_v(L2.E6.UNIT_TERSEDIA[v])', 'upah awak dibagi menurut unit tersedia'),
 ('asuransi armada lupa dibagi dua belas', E+'POOL_ASURANSI', ' / L1.0.BULAN_PER_TAHUN', '', 'asuransi lupa dibagi dua belas'),
 ('tarif bengkel dikali hari jalan bukan unit-hari siap', E+'POOL_BENGKEL_GERAK', 'JUMLAH_v(L2.E6.UNIT_HARI_SIAP[v])', 'JUMLAH_v(L2.E6.HARI_JALAN[v])', 'tarif bengkel dikali unit-hari terpakai'),
 ('bagian mengikuti kegiatan tidak masuk overhead per kelas', E+'OVH_ARMADA', ' + L2.E6.OVH_GERAK[v]', '', 'bagian bertarif tidak masuk overhead per kelas'),
 ('utilisasi memakai seluruh trip termasuk trip vendor', E+'HARI_JALAN', 'L2.E6.VOL_SENDIRI_V[v]', 'L2.E6.VOL_JUAL_V[v]', 'utilisasi memakai seluruh volume termasuk vendor'),
 # revisi 10
 ('cicilan saldo pembuka unit tidak turun sesudah unit dilepas', E+'UNIT_BUKA_ASAL', ' * (L1.0.SATU - L2.E6.PORSI_LEPAS[v])', '', 'cicilan saldo pembuka tidak turun'),
 ('porsi unit dilepas dibagi seluruh armada bukan unit kelolaan', E+'PORSI_LEPAS', 'L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_KELOLA[v])', 'L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_AKHIR[v])', 'porsi lepas dibagi seluruh armada'),
 ('uang jalan ikut akrual utang lain dan PPN masukan', E+'IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v] + ', 'L2.E6.BEBAN_SERVIS[v] + L2.E6.BEBAN_UJ[v] + ', 'uang jalan ikut biaya operasi tunai'),
 # revisi 11
 ('piutang klaim tanpa sisa klaim bulan lalu', E+'PIUTANG_KLAIM', ' * MIN(L1.0.SATU, MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL))', ' * L1.0.NOL', 'piutang klaim tanpa sisa klaim bulan lalu'),
 ('porsi klaim bulan itu tidak dibatasi satu', E+'PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'L2.E6.HARI_KLAIM / L1.1.HARI_KAL', 'porsi klaim bulan itu tidak dibatasi satu'),
 ('kelebihan hari klaim dibagi hari kalender bulan itu', E+'PIUTANG_KLAIM', 'AWAL(L1.1.HARI_KAL)', 'L1.1.HARI_KAL', 'kelebihan hari klaim dibagi hari kalender bulan itu'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-37/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(m[:4] for m in M)
    print(len(M), 'mutasi')
