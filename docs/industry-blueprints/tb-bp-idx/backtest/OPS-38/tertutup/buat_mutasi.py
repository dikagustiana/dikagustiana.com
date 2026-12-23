"""Tulis MUTASI.csv OPS-38 dan periksa bahwa tiap `lama` ada persis di rumus registry baris itu."""
import csv, sys
sys.path.insert(0, '/home/claude/mesin')
import rumus
D = '/home/claude/backtest/OPS-38/'
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E6.csv', 'registry-L2-IF.csv', 'registry-L3-OPS-38.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
MUT = [
    ('hari voyage lupa hari tunda', 'L3.OPS38.HARI_VOYAGE', ' + L3.OPS38.HARI_TUNDA[v,c]', ''),
    ('hari tidak siap lupa hari docking', 'L3.OPS38.HARI_TIDAK_SIAP', ' + L3.OPS38.HARI_DOCKING[v]', ''),
    ('sewa per hari dikali hari layar saja', 'L3.OPS38.HARGA_VOYAGE', 'L3.OPS38.TARIF_SEWA_HARI[v,c] * L3.OPS38.HARI_VOYAGE[v,c]', 'L3.OPS38.TARIF_SEWA_HARI[v,c] * L3.OPS38.HARI_LAYAR[v,c]'),
    ('muatan efektif tidak dibatasi kapasitas', 'L2.E6.MUATAN_EFEKTIF', 'MIN(L2.E6.MUATAN_LAYANAN[v,c], L2.E6.KAP_MUATAN[v])', 'L2.E6.MUATAN_LAYANAN[v,c]'),
    ('hari siap memakai hari kalender', 'L2.E6.HARI_SIAP', 'L1.1.HARI_KERJA + ', 'L1.1.HARI_KAL + '),
    ('klaim susut setelah potongan', 'L2.E6.KLAIM', 'L2.E6.PDPT_KOTOR[v,c] * L2.E6.KLAIM_PCT[v,c]', '(L2.E6.PDPT_KOTOR[v,c] - L2.E6.DISKON[v,c]) * L2.E6.KLAIM_PCT[v,c]'),
    ('demurrage hanya armada sendiri', 'L2.E6.PDPT_LEWAT', 'L2.E6.VOL_BP[v,c]', 'L2.E6.VOL_SENDIRI[v,c]'),
    ('ballast ditambahkan sebagai persen hari bermuatan', 'L2.E6.JARAK_TOTAL', 'L2.E6.JARAK_MUAT[v] / (L1.0.SATU - L2.E6.KOSONG_PCT[v])', 'L2.E6.JARAK_MUAT[v] * (L1.0.SATU + L2.E6.KOSONG_PCT[v])'),
    ('target stok memakai pemakaian bulan itu', 'L2.E6.STOK_TARGET', 'BERIKUT(L2.E6.PAKAI_M[m])', 'L2.E6.PAKAI_M[m]'),
    ('beban input dinilai harga beli', 'L2.E6.BIAYA_INPUT', 'L2.E6.HARGA_RATA[m]', 'L2.E6.HARGA_INPUT[m]'),
    ('uang jalan lupa indeks inflasi', 'L2.E6.BEBAN_UJ', ' * L1.1.IDX_INFL', ''),
    ('biaya pelabuhan dari seluruh voyage', 'L2.E6.BEBAN_RUTE', 'L2.E6.VOL_SENDIRI[v,c] * L2.E6.RUTE_LAYANAN[v,c]', 'L2.E6.VOL_BP[v,c] * L2.E6.RUTE_LAYANAN[v,c]'),
    ('servis per hari layar dari hari bermuatan', 'L2.E6.BEBAN_SERVIS', 'L2.E6.JARAK_TOTAL[v] * L2.E6.SERVIS_KM[v]', 'L2.E6.JARAK_MUAT[v] * L2.E6.SERVIS_KM[v]'),
    ('amortisasi docking pembuka dari sisa saldo', 'L2.E6.DOCKING_AMORT_BUKA', 'L2.E6.DOCKING_BUKA_ASAL[v] / L2.E6.DOCKING_SISA_UMUR[v]', 'L2.E6.DOCKING_BUKA_AWAL[v] / L2.E6.DOCKING_SISA_UMUR[v]'),
    ('nilai buku per unit memakai unit armada', 'L2.E6.BUKU_PER_UNIT', 'AWAL(L2.E6.ASET_UNIT_SALDO[v]) / AWAL(L2.E6.UNIT_KELOLA[v])', 'AWAL(L2.E6.ASET_UNIT_SALDO[v]) / AWAL(L2.E6.UNIT_AKHIR[v])'),
    ('pengeluaran aset engine tidak kena PPN masukan', 'L2.E6.IF_DASAR_PPN_MASUKAN', 'L2.E6.IF_CAPEX_LAIN', 'L1.0.NOL'),
    ('upah variabel lupa indeks upah', 'L2.E6.UPAH_VARIABEL', ' * L1.1.IDX_UPAH * ', ' * '),
    ('asuransi lupa dibagi dua belas', 'L2.E6.POOL_ASURANSI', ' / L1.0.BULAN_PER_TAHUN', ''),
    ('tarif bengkel dikali unit-hari terpakai', 'L2.E6.POOL_BENGKEL_GERAK', 'JUMLAH_v(L2.E6.UNIT_HARI_SIAP[v])', 'JUMLAH_v(L2.E6.HARI_JALAN[v])'),
    ('bagian bertarif bengkel dibagi menurut orang-hari', 'L2.E6.OVH_GERAK', 'L2.E6.POOL_BENGKEL_GERAK * L2.E6.UNIT_HARI_SIAP[v] / JUMLAH_v(L2.E6.UNIT_HARI_SIAP[v])', 'L2.E6.POOL_BENGKEL_GERAK * L2.E6.HARI_ORANG[v] / JUMLAH_v(L2.E6.HARI_ORANG[v])'),
    ('bagian mengikuti kegiatan ikut nilai pool', 'L2.E6.POOL_NILAI', 'L2.E6.POOL_BENGKEL_POKOK', 'L2.E6.POOL_BENGKEL'),
    ('bagian mengikuti kegiatan tidak masuk overhead', 'L2.E6.OVH_ARMADA', ' + L2.E6.OVH_GERAK[v]', ''),
    ('utilisasi memakai seluruh volume', 'L2.E6.HARI_JALAN', 'L2.E6.VOL_SENDIRI_V[v]', 'L2.E6.VOL_JUAL_V[v]'),
    # revisi 10
    ('cicilan saldo pembuka unit tidak turun sesudah unit dilepas', 'L2.E6.UNIT_BUKA_ASAL', ' * (L1.0.SATU - L2.E6.PORSI_LEPAS[v])', ''),
    ('cicilan pembelian tidak turun sesudah unit dilepas', 'L2.E6.CAPEX_SUSUT', ' - L2.E6.BRUTO_LEPAS[v]', ''),
    ('porsi unit dilepas dibagi seluruh armada bukan unit kelolaan', 'L2.E6.PORSI_LEPAS', 'L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_KELOLA[v])', 'L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_AKHIR[v])'),
    ('uang jalan ikut akrual utang lain dan PPN masukan', 'L2.E6.IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v] + ', 'L2.E6.BEBAN_SERVIS[v] + L2.E6.BEBAN_UJ[v] + '),
    # revisi 11
    ('piutang klaim tanpa sisa klaim bulan lalu', 'L2.E6.PIUTANG_KLAIM', ' * MIN(L1.0.SATU, MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL))', ' * L1.0.NOL'),
    ('porsi klaim bulan itu tidak dibatasi satu', 'L2.E6.PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'L2.E6.HARI_KLAIM / L1.1.HARI_KAL'),
    ('kelebihan hari klaim dibagi hari kalender bulan itu', 'L2.E6.PIUTANG_KLAIM', 'AWAL(L1.1.HARI_KAL)', 'L1.1.HARI_KAL'),
    ('porsi klaim bulan lalu tidak dibatasi satu', 'L2.E6.PIUTANG_KLAIM', ' * MIN(L1.0.SATU, MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL))', ' * MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL)'),
]
with open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['nama', 'id', 'lama', 'baru'])
    for nm, i, lama, baru in MUT:
        ru = reg[i]['rumus']
        assert ru.count(lama) == 1, (nm, ru)
        rumus.parse(ru.replace(lama, baru, 1))
        w.writerow([nm, i, lama, baru])
print(len(MUT), 'mutasi ditulis')
