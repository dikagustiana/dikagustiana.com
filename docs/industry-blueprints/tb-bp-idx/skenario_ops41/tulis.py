# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-41 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops41/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E6'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for v in V: ang.append(['v', EN, v, ''])
for c in C: ang.append(['c', EN, c, ''])
for m in M: ang.append(['m', EN, m, f'L3.OPS41.KELOMPOK_INPUT={KELOMPOK[m]}'])
for g in G: ang.append(['g', EN, g, ''])
for k in K: ang.append(['k', 'L1', k, ''])
for u in ['PABRIK', 'JUAL', 'UMUM']: ang.append(['u', 'L1', u, ''])
for d in DEPT: ang.append(['d', 'L1', d, ''])
for a_ in A: ang.append(['a', 'L1', a_, f'L1.11.TUJUAN={AS[a_][0]}'])
ang.append(['l', 'L1', SEWA, f'L1.12.TUJUAN_SEWA={SEWA_TUJUAN}'])
ang.append(['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'])
ang.append(['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian.csv
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def addt(id_, idx, vs, nol=False):
    vs = list(vs)
    if len(set(vs)) == 1:
        if vs[0] != 0 or nol: add(id_, idx, '*', vs[0])
    else:
        for i, t in enumerate(T):
            if vs[i] != 0 or nol: add(id_, idx, t, vs[i])
def addv(id_, d):
    for v, x in d.items(): add(id_, ix(v=v), '*', x)
def addc(id_, d):
    for c, x in d.items(): add(id_, ix(c=c), '*', x)
def addvc(id_, d):
    for (v, c), x in d.items(): add(id_, ix(v=v, c=c), '*', x)
def addvt(id_, d):
    for (v, t), x in d.items(): add(id_, ix(v=v), t, x)

add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. armada, volume, tarif (lapis 3 mengisi sel engine)
addvt('L3.OPS41.PEMBELIAN_UNIT', BELI_UNIT)
addv('L3.OPS41.UMUR_LEPAS', UMUR_LEPAS); addv('L3.OPS41.KM_LEPAS', KM_LEPAS); addv('L3.OPS41.KM_ODO_BULAN', KM_ODO)
addv('L3.OPS41.HARI_SERVIS', HARI_SERVIS); addv('L3.OPS41.HARI_LIBUR_OPERASI', LIBUR_OPERASI)
addv('L3.OPS41.SOPIR_PER_UNIT', SOPIR); addv('L2.E6.LAYANAN_HARI', LAYANAN_HARI); addv('L3.OPS41.KURSI_UNIT', KURSI)
addv('L3.OPS41.CADANGAN_PCT', CADANGAN); addvc('L3.OPS41.PORSI_UNIT', PORSI_UNIT)
addc('L3.OPS41.DURASI_KONTRAK', DURASI); addc('L3.OPS41.HARI_JEDA', JEDA)
addvc('L2.E6.SUBKON_PCT', SUBKON)
addvc('L3.OPS41.TARIF_BULAN', TARIF_BULAN); addvc('L3.OPS41.TARIF_HARI', TARIF_HARI)
addvc('L2.E6.TAMBAHAN_UNIT', TAMBAHAN); addvc('L2.E6.JAM_LEWAT', JAM_LEWAT); addvc('L2.E6.TARIF_JAM_LEWAT', TARIF_LEWAT)
addvc('L2.E6.DISKON_PCT', DISKON); addvc('L2.E6.KLAIM_PCT', KLAIM)
for c, vs in BEBAN_JUAL_LAIN.items():
    for i, t in enumerate(T):
        if vs[i]: add('L2.E6.BEBAN_JUAL_LAIN', ix(c=c), t, vs[i])
# C. biaya operasi
addvc('L3.OPS41.KM_PER_HARI', KM_HARI); addc('L3.OPS41.PORSI_BBM_DITANGGUNG', PORSI_BBM); addv('L2.E6.KOSONG_PCT', KOSONG)
addv('L3.OPS41.LITER_PER_KM', LITER_KM)
for (v, m), x in STANDAR.items(): add('L2.E6.STANDAR', ix(v=v, m=m), '*', x)
for m, x in SELISIH.items(): add('L2.E6.SELISIH_PAKAI', ix(m=m), '*', x)
for i, t in enumerate(T): add('L3.OPS41.HARGA_BBM', '', t, HARGA_BBM[i])
for m, vs in HARGA_LOKAL.items(): addt('L2.E6.HARGA_LOKAL', ix(m=m), vs)
for m, x in PORSI_ENERGI.items(): add('L2.E6.PORSI_ENERGI', ix(m=m), '*', x)
for m, x in DIO.items(): add('L2.E6.DIO_INPUT', ix(m=m), '*', x)
addvc('L3.OPS41.UJ_HARI', UJ_HARI); addvc('L2.E6.RUTE_LAYANAN', RUTE); addvc('L3.OPS41.PENUMPANG_RATA', PENUMPANG)
addvc('L2.E6.TARIF_TANGANI', TARIF_TANGANI); add('L2.E6.HARI_KASBON', '', '*', HARI_KASBON)
addvc('L2.E6.TARIF_VENDOR', TARIF_VENDOR)
addv('L2.E6.SERVIS_KM', SERVIS_KM); addv('L3.OPS41.SERVIS_UNIT_BULAN', SERVIS_UNIT)
addvt('L3.OPS41.KERUSAKAN', KERUSAKAN); addv('L3.OPS41.KLAIM_PULIH_L3', KLAIM_PULIH); add('L3.OPS41.HARI_KLAIM_L3', '', '*', HARI_KLAIM)
# D. aset kelolaan engine
addvt('L2.E6.DOCKING_BAYAR', DOCK_BAYAR); addv('L2.E6.INTERVAL_DOCKING', DOCK_INTERVAL); addv('L2.E6.DOCKING_SISA_UMUR', DOCK_SISA)
addv('L3.OPS41.HARGA_BELI_UNIT', HARGA_BELI_UNIT); addv('L3.OPS41.UMUR_EKONOMIS', UMUR_EKONOMIS)
addv('L2.E6.UNIT_SISA_UMUR', UNIT_SISA_UMUR)
addvt('L2.E6.UNIT_LEPAS_KELOLA', LEPAS_KELOLA); addv('L3.OPS41.HARGA_JUAL_LEPAS', HARGA_JUAL_LEPAS)
# E. upah awak dan pool
addvc('L2.E6.JAM_ORANG_LAYANAN', JAM_ORANG); addvc('L2.E6.PREMI_LAYANAN', PREMI_AWAK)
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
addv('L3.OPS41.PREMI_UNIT', PREMI_UNIT)
add('L2.E6.PORSI_BERSAMA', '', '*', 1)
for g, x in POOL_DASAR.items(): add(POOL_ID[g], '', '*', x)
for g, vs in POOL_TARIF.items(): addt(POOL_TARIF_ID[g], '', vs)
for g, x in POOL_VAR.items(): add('L2.E6.POOL_VAR_PCT', ix(g=g), '*', x)
add('L2.E6.KAP_NORMAL', '', '*', KAPN)
# lapis umum
for k in K:
    add('L1.9.HC_DASAR', ix(k=k), '*', HC[k]); add('L1.9.GAJI_POKOK', ix(k=k), '*', GP[k]); add('L1.9.TUNJANGAN', ix(k=k), '*', TJ[k])
    if k in LEMBUR: add('L1.9.LEMBUR_PCT', ix(k=k), '*', LEMBUR[k])
    add('L1.9.FAKTOR_THR', ix(k=k), '*', FTHR[k]); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', FBON[k])
add('L1.9.BULAN_THR', '', '*', BULAN_THR); add('L1.9.BULAN_BONUS', '', '*', BULAN_BONUS)
add('L1.9.TARIF_KES', '', '*', TKES); add('L1.9.BATAS_KES', '', '*', BKES)
add('L1.9.TARIF_JHT', '', '*', TJHT); add('L1.9.TARIF_JKK', '', '*', TJKK); add('L1.9.TARIF_JKM', '', '*', TJKM)
add('L1.9.TARIF_JP', '', '*', TJP); add('L1.9.BATAS_JP', '', '*', BJP)
add('L1.9.HARI_BAYAR_GAJI', '', '*', HBG); add('L1.9.HARI_BAYAR_BPJS', '', '*', HBB); add('L1.12.HARI_AKRUAL', '', '*', HAKR)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, IMBAL)
for t, x in PESANGON.items(): add('L1.9.BAYAR_PESANGON', '', t, x)
for t, x in UKUR_ULANG.items(): add('L1.9.UKUR_ULANG', '', t, x)
for (id_, d), x in GA.items(): add(id_, ix(d=d), '*', x)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, BIAYA_BERSAMA)
add('L1.18.PORSI_ENTITAS', '', '*', PORSI_ENTITAS)
add('L1.8.PROMOSI_DASAR', '', '*', PROMOSI)
for c, x in LISTING.items():
    for t in T: add('L1.8.LISTING', ix(c=c), t, x)
addc('L1.8.KIRIM_UNIT', KIRIM_UNIT); addc('L1.8.KOMISI_PCT', KOMISI_PCT)
for c in C:
    if c in CKPN_PCT: add('L1.14.CKPN_PCT', ix(c=c), '*', CKPN_PCT[c])
    add('L1.14.DSO', ix(c=c), '*', DSO[c])
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
for c, vs in UM_PELANGGAN.items():
    for i, t in enumerate(T): add('L1.14.UM_PELANGGAN', ix(c=c), t, vs[i])
for i, t in enumerate(T): add('L1.14.UM_PEMASOK', '', t, UM_PEMASOK[i])
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    add('L1.11.TUJUAN', ix(a=a_), '*', tuj); add('L1.11.UMUR', ix(a=a_), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a_), '*', sisa)
    if tgl:
        add('L1.11.TGL', ix(a=a_), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a_), '*', h0); add('L1.11.AKUM_AWAL', ix(a=a_), '*', ak0)
for (a_, t), x in CAPEX.items(): add('L1.11.CAPEX', ix(a=a_), t, x)
for a_, t in SIAP.items(): add('L1.11.BULAN_SIAP', ix(a=a_), '*', t)
for a_, t in LEPAS.items(): add('L1.11.BULAN_LEPAS', ix(a=a_), '*', t)
for (a_, t), x in HASIL.items(): add('L1.11.HASIL_JUAL', ix(a=a_), t, x)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', SEWA_TUJUAN); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', SEWA_MULAI)
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', SEWA_MASA); add('L1.12.DISKONTO', ix(l=SEWA), '*', SEWA_DISK)
for t in T:
    if mi(t) >= mi(SEWA_MULAI): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, SEWA_BAYAR)
for t, x in PREPAID_BAYAR.items(): add('L1.12.PREPAID_BAYAR', '', t, x)
add('L1.12.MASA_MANFAAT', '', '*', MASA_MANFAAT); add('L1.12.SISA_MASA_AWAL', '', '*', SISA_MASA_AWAL)
for t, x in PROVISI_BEBAN.items(): add('L1.12.PROVISI_BEBAN', '', t, x)
for t, x in PROVISI_PAKAI.items(): add('L1.12.PROVISI_PAKAI', '', t, x)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
for f_ in FAS: add('L1.12.BUNGA_PCT', ix(f=f_), '*', BUNGA[f_])
for t, x in CAIR.items(): add('L1.12.CAIR', ix(f='kredit investasi'), t, x)
for t, x in ANGSURAN.items(): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, x)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', PLAFON); add('L1.12.KAS_MIN', '', '*', KAS_MIN)
add('L1.13.TARIF_PPN', '', '*', TPPN)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', PKENA[c])
add('L1.13.PORSI_PPN_MASUKAN', '', '*', PMASUK); add('L1.13.TARIF_PPH', '', '*', TPPH)
add('L1.13.RUGI_FISKAL_AWAL', '', '*', RUGI_FISKAL_AWAL)
for i, t in enumerate(T):
    add('L1.13.KOREKSI', '', t, KOREKSI); add('L1.13.PPH25', '', t, PPH25); add('L1.15.PDPT_BUNGA', '', t, PDPT_BUNGA)
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, PT_SALDO[i])
for t, x in BAYAR_PPH29.items(): add('L1.13.BAYAR_PPH29', '', t, x)
for t, x in LAIN_LAIN.items(): add('L1.15.LAIN_LAIN', '', t, x)
for t, x in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, x)
for t, x in SETOR_MODAL.items(): add('L1.13.SETOR_MODAL', '', t, x)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for v in V:
    sa('L2.E6.UNIT_AKHIR', ix(v=v), UNIT0[v]); sa('L2.E6.DOCKING_SALDO', ix(v=v), DOCK0[v])
    sa('L2.E6.UNIT_KELOLA', ix(v=v), KELOLA0[v]); sa('L2.E6.ASET_UNIT_SALDO', ix(v=v), NB0[v])
for m in M: sa('L2.E6.STOK_UNIT', ix(m=m), O['stok'][m]); sa('L2.E6.SALDO_BAHAN', ix(m=m), O['pers'][m])
sa('L2.E6.KASBON_SALDO', '', O['kasbon']); sa('L2.E6.PIUTANG_KLAIM', '', O['piut_klaim'])
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.14.UM_PEMASOK', '', O['um_pemasok'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
    ('ARM_PERS_OPS', sum(O['pers'].values())), ('ARM_UM_OPS', O['kasbon']), ('ARM_PIUTANG_KLAIM', O['piut_klaim']),
    ('ARM_DOCKING', sum(DOCK0.values())), ('ARM_ASET_UNIT', sum(NB0.values())),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('UM_JUAL', -sum(O['um_pelanggan'].values())),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('UTANG_BONUS', -sum(O['bonus'].values())), ('LIAB_IMBALAN', -O['imbalan']),
    ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
for _, v in TB0: assert F(v).denominator == 1
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E6.SALDO_BAHAN': 'ARM_PERS_OPS',
         'L2.E6.KASBON_SALDO': 'ARM_UM_OPS', 'L2.E6.PIUTANG_KLAIM': 'ARM_PIUTANG_KLAIM', 'L2.E6.DOCKING_SALDO': 'ARM_DOCKING',
         'L2.E6.ASET_UNIT_SALDO': 'ARM_ASET_UNIT',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANTITAS = {'L2.E6.STOK_UNIT', 'L2.E6.UNIT_AKHIR', 'L2.E6.UNIT_KELOLA'}
sa_sum = {}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)
for id_, idx, v in SA:
    assert id_ in mapsa or F(v) == 0 or id_ in KUANTITAS, id_

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {'asuransi armada': 'OVH_ARM_ASURANSI', 'izin dan uji berkala': 'OVH_ARM_IZIN', 'pemeliharaan pool': 'OVH_ARM_BENGKEL',
       'telematika': 'OVH_ARM_TELEMATIKA', 'utilitas pool': 'OVH_ARM_UTILITAS', 'rumah tangga pool': 'OVH_ARM_RT'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI', 'L1.10.BANK_DASAR': 'GA_BANK'}
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    rv_ = x['rev'].values(); bo = BO[t].values(); ea = EA[t].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'ARM_PERS_OPS': x['pers'], 'ARM_UM_OPS': x['kasbon'], 'ARM_PIUTANG_KLAIM': x['pklaim'],
        'ARM_DOCKING': x['dock_saldo'], 'ARM_ASET_UNIT': x['nb_unit'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'ARM_PDPT_DASAR': -acc('kot', sum(v['kot'] for v in rv_)), 'ARM_PDPT_TAMBAHAN': -acc('tamb', sum(v['tamb'] for v in rv_)),
        'ARM_PDPT_LEWAT': -acc('lewat', sum(v['lewat'] for v in rv_)),
        'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)), 'KLAIM': acc('klaim', sum(v['klaim'] for v in rv_)),
        'ARM_PDPT_KLAIM': -acc('pulih', x['pulih']),
        'ARM_BBM': acc('bbm', sum(b['bbm'] for b in bo)), 'ARM_BAHAN_AWAT': acc('awat', sum(b['awat'] for b in bo)),
        'ARM_SERVIS': acc('servis', x['servis']), 'ARM_DARURAT': acc('rusak', x['rusak']), 'ARM_UJ': acc('uj', x['uj']),
        'ARM_RUTE': acc('rute', x['rute']), 'ARM_TANGANI': acc('tangani', x['tangani']),
        'ARM_SEWA_VENDOR': acc('vendor', x['vendor']), 'ARM_AMORT_DOCKING': acc('adock', x['amort_dock']),
        'ARM_PENY_UNIT': acc('punit', x['peny_unit']), 'IDLE': acc('idle', x['idle']),
        'JUAL_KHUSUS': acc('khusus', x['jual_khusus']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas'] + x['laba_lepas_unit']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    # AKUN:IDLE dikeluarkan dari uji ini: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    c_ = CO[t]['_']; x = R[t]
    for v in V:
        f = FL[t][v]; o = OPS[t][v]; b = BO[t][v]; e = EA[t][v]; c = CO[t][v]
        kr('L3.OPS41.PELEPASAN_UNIT', ix(v=v), t, f['keluar']); kr('L2.E6.UNIT_AKHIR', ix(v=v), t, f['akhir'])
        kr('L2.E6.UNIT_HARI_SIAP', ix(v=v), t, f['uhs']); kr('L2.E6.JARAK_TOTAL', ix(v=v), t, o['total'])
        for m in M: kr('L2.E6.PAKAI', ix(v=v, m=m), t, o['pakai'][m])
        kr('L2.E6.BEBAN_BBM', ix(v=v), t, b['bbm']); kr('L2.E6.BEBAN_BAHAN_AWAT', ix(v=v), t, b['awat'])
        kr('L2.E6.BEBAN_UJ', ix(v=v), t, b['uj']); kr('L2.E6.BEBAN_TANGANI', ix(v=v), t, b['tangani'])
        kr('L2.E6.SEWA_VENDOR', ix(v=v), t, b['vendor']); kr('L2.E6.BEBAN_SERVIS', ix(v=v), t, b['servis'])
        kr('L2.E6.KLAIM_PULIH', ix(v=v), t, b['pulih'])
        kr('L2.E6.DOCKING_AMORT', ix(v=v), t, e['amort']); kr('L2.E6.DOCKING_SALDO', ix(v=v), t, e['dsaldo'])
        kr('L2.E6.LABA_LEPAS', ix(v=v), t, e['laba']); kr('L2.E6.PENY_UNIT', ix(v=v), t, e['peny'])
        kr('L2.E6.ASET_UNIT_SALDO', ix(v=v), t, e['nb'])
        kr('L2.E6.UPAH_ARMADA', ix(v=v), t, c['upah']); kr('L2.E6.OVH_GERAK', ix(v=v), t, c['ovh_gerak'])
        kr('L2.E6.OVH_ARMADA', ix(v=v), t, c['ovh']); kr('L2.E6.HPP', ix(v=v), t, c['hpp'])
        for cc in C:
            r = x['rev'][(v, cc)]
            kr('L3.OPS41.VOL_HARI_SEWA', ix(v=v, c=cc), t, r['hsewa']); kr('L3.OPS41.HARGA_HARI', ix(v=v, c=cc), t, r['tarif'])
            kr('L2.E6.PDPT_KOTOR', ix(v=v, c=cc), t, r['kot']); kr('L2.E6.PDPT_LEWAT', ix(v=v, c=cc), t, r['lewat'])
            kr('L2.E6.KLAIM', ix(v=v, c=cc), t, r['klaim']); kr('L2.E6.PDPT_NETO', ix(v=v, c=cc), t, r['neto'])
    for m in M:
        n = INV[t][m]
        kr('L2.E6.BELI_UNIT', ix(m=m), t, n['beli']); kr('L2.E6.BELI_RP', ix(m=m), t, n['beli_rp'])
        kr('L2.E6.HARGA_RATA', ix(m=m), t, n['avg']); kr('L2.E6.SALDO_BAHAN', ix(m=m), t, n['ev'])
    kr('L2.E6.KASBON_SALDO', '', t, x['kasbon']); kr('L2.E6.PIUTANG_KLAIM', '', t, x['pklaim'])
    kr('L2.E6.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E6.POOL_ASURANSI', '', t, c_['asuransi'])
    kr('L2.E6.POOL_BENGKEL_GERAK', '', t, c_['gerak']['pemeliharaan pool'])
    kr('L2.E6.POOL_UTILITAS_GERAK', '', t, c_['gerak']['utilitas pool'])
    kr('L2.E6.UTIL_ARMADA', '', t, c_['util']); kr('L2.E6.FAKTOR_SERAP', '', t, c_['fs']); kr('L2.E6.IDLE', '', t, c_['idle'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E6.UNIT_BELI', 'L2.E6.UNIT_LEPAS', 'L2.E6.HARI_OFF', 'L2.E6.HARI_LIBUR_JALAN', 'L2.E6.AWAK_UNIT',
             'L2.E6.VOL_LAYANAN', 'L2.E6.HARGA', 'L2.E6.JARAK_LAYANAN', 'L2.E6.JENIS_INPUT', 'L3.OPS41.KELOMPOK_INPUT',
             'L2.E6.UJ_LAYANAN', 'L2.E6.MUATAN_LAYANAN', 'L2.E6.KAP_MUATAN', 'L2.E6.SERVIS_BULAN_UNIT', 'L2.E6.DARURAT',
             'L2.E6.KLAIM_PULIH_PCT', 'L2.E6.HARI_KLAIM', 'L2.E6.HARGA_UNIT', 'L2.E6.UMUR_UNIT', 'L2.E6.HASIL_LEPAS_UNIT',
             'L2.E6.PREMI_UNIT_TAHUN', 'L2.E6.PORSI_INTERNAL', 'L2.E6.HARGA_USD', 'L2.E6.LUAS_ARMADA', 'L2.E6.HC_HARIAN',
             'L1.9.HC_KHUSUS', 'L1.14.TALANGAN', 'L1.14.HARI_TAGIH_TALANGAN', 'L1.1.KURS'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in TERLARANG and not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
    if id_ in ('L2.E6.STANDAR', 'L2.E6.HARGA_LOKAL'): assert 'm=bahan bakar' not in idx
assert len({(a, b_, c) for a, b_, c, _ in IS}) == len(IS)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for id_, idx, v in SA:
    assert id_ in ps, id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a, v in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(a[0], a[2]) for a in ang}
nang = {}
for a in ang: nang[a[0]] = nang.get(a[0], 0) + 1
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
from collections import Counter
cnt = Counter(r[0] for r in KR)
for id_, n_ in cnt.items():
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= nang[d]
    assert n_ == want, (id_, n_, want)
for row in IS + [[r[0], r[1]] for r in SA] + KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
