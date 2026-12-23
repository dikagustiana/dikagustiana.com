# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-67 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops67/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN_ = 'E12'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for c in C: ang.append(['c', EN_, c, ''])
for w_ in W_: ang.append(['w', EN_, w_, ''])
for m in M: ang.append(['m', EN_, m, ''])
for g in G: ang.append(['g', EN_, g, ''])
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
def addc(id_, d):
    for c in C:
        if c in d: add(id_, ix(c=c), '*', d[c])
def addct(id_, d):
    for c in C:
        if c in d: addt(id_, ix(c=c), d[c])
def addctp(id_, d):      # kunci (kanal, periode)
    for (c, t), x in d.items(): add(id_, ix(c=c), t, x)

add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. kanal, peran, volume, pendapatan (lapis 3 mengisi sel engine)
addc('L3.OPS67.PERAN_KANAL', PERAN); addc('L3.OPS67.PELANGGAN_KONTRAK_KANAL', PELANGGAN)
addct('L3.OPS67.VOL_PESANAN', VOL); addct('L3.OPS67.HARGA_JUAL_UNIT', HARGA)
addc('L3.OPS67.TAKE_RATE_KONTRAK', TAKE); addc('L3.OPS67.INSENTIF_VOLUME_PCT', INSV); addc('L3.OPS67.BIAYA_LAYANAN_UNIT', LAYANAN)
addc('L3.OPS67.TINGKAT_BATAL', BATAL); addc('L3.OPS67.PORSI_KOMISI_DIBALIK', BALIK)
addc('L3.OPS67.POIN_TERBIT_PCT', POIN); addc('L3.OPS67.TEBUS_POIN_L3', TEBUS); addc('L3.OPS67.HANGUS_POIN_L3', HANGUS_POIN)
addct('L3.OPS67.PROMO_PENGGUNA_PCT', PROMO); addc('L3.OPS67.INSENTIF_MITRA_L3', MITRA)
for c in C:
    if c in BEBAN_JUAL_LAIN:
        for i, t in enumerate(T):
            if BEBAN_JUAL_LAIN[c][i]: add('L2.E12.BEBAN_JUAL_LAIN', ix(c=c), t, BEBAN_JUAL_LAIN[c][i])
addc('L3.OPS67.KUOTA_BLOK', KUOTA)
# C. dana pelanggan
addc('L3.OPS67.PORSI_KREDIT_KORPORAT', PK); addc('L3.OPS67.HARI_REFUND_PEMASOK', HARI_REFUND)
addc('L3.OPS67.HARI_TITIP_L3', HARI_TITIP); addc('L3.OPS67.HARI_UTANG_PEMASOK_L3', HARI_UP)
addc('L3.OPS67.PORSI_PENAMPUNG_L3', PEN)
for c in C:
    if c in SETORAN_J:
        for i, t in enumerate(T): add('L2.E12.SETORAN_JAMAAH', ix(c=c), t, SETORAN_J[c][i])
addc('L3.OPS67.PORSI_JAMAAH_L3', PORSI_J); addc('L3.OPS67.HARI_MUKA_BAYAR', HARI_MUKA)
addc('L3.OPS67.DOMPET_PCT_L3', DOMPET); addc('L3.OPS67.HARI_DOMPET_L3', HARI_DOMPET)
addc('L3.OPS67.PUNGUTAN_TIKET_PCT', PUNG); addc('L3.OPS67.HARI_SETOR_PUNGUTAN_L3', HARI_PUNG)
# D. blok dan biaya langsung
addc('L3.OPS67.HANGUS_BLOK_PCT', HANGUS_BLOK); addc('L3.OPS67.HARI_STOK_BLOK_L3', HARI_STOK); addc('L3.OPS67.HARGA_BELI_NET', TARIF_NET)
addctp('L2.E12.DEPOSIT_BAYAR', DEP_BAYAR); addc('L3.OPS67.PORSI_DEPOSIT_BLOK', PORSI_DEP)
for c in C:
    for m in M:
        if (c, m) in BIAYA_TUR: add('L3.OPS67.BIAYA_TUR_KOMPONEN', ix(c=c, m=m), '*', BIAYA_TUR[(c, m)])
addc('L3.OPS67.PIHAK3_PER_UNIT', P3)
addc('L3.OPS67.BIAYA_KARTU_PCT', KARTU); addc('L3.OPS67.KOMP_KELUHAN_PCT', KOMP); addc('L3.OPS67.SELISIH_TARIF_L3', SELISIH)
addc('L3.OPS67.FRAUD_PCT_L3', FRAUD); addc('L3.OPS67.HARI_KASBON_L3', HARI_KASBON); addc('L3.OPS67.HARI_UTANG_BIAYA_L3', HARI_UB)
# E. layanan dan pool
addc('L3.OPS67.JAM_LAYANAN_PENAWARAN', JAM_LAYANAN)
add('L2.E12.JAM_KERJA_ORANG', '', '*', JAM_KERJA); add('L3.OPS67.PEMANDU_HARIAN', '', '*', PEMANDU)
add('L2.E12.PORSI_BERSAMA', '', '*', PB); add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
for g, x in POOL_DASAR.items(): add(POOL_ID[g], '', '*', x)
addt('L2.E12.POOL_SISTEM_TARIF', '', TARIF_SIS); addt('L2.E12.POOL_PUSAT_LAYANAN_TARIF', '', TARIF_PUS)
for g in G:
    if g in POOL_VAR: add('L2.E12.POOL_VAR_PCT', ix(g=g), '*', POOL_VAR[g])
add('L2.E12.KAP_NORMAL', '', '*', KAPN)
addc('L2.E12.JAM_SISTEM_UNIT', JAM_SISTEM); addc('L2.E12.LUAS_KANAL', LUAS)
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
addc('L1.14.CKPN_PCT', CKPN_PCT); addc('L1.14.DSO', DSO)
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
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
ESA = [('L2.E12.STOK_UNIT', 'stok'), ('L2.E12.SALDO_BLOK', 'blok'), ('L2.E12.DEPOSIT', 'dep'), ('L2.E12.UM_PEMANDU', 'kasbon'),
       ('L2.E12.PIUT_REFUND', 'piut_ref'), ('L2.E12.KAS_DIBATASI_E', 'kasdib'), ('L2.E12.DANA_TITIPAN', 'titip'),
       ('L2.E12.UTANG_PEMASOK', 'up'), ('L2.E12.UTANG_BIAYA', 'ub'), ('L2.E12.UM_PELANGGAN', 'um'),
       ('L2.E12.DANA_JAMAAH', 'jamaah'), ('L2.E12.UTANG_PUNGUTAN', 'pung'), ('L2.E12.LIAB_POIN', 'liab_poin'),
       ('L2.E12.LIAB_DOMPET', 'dompet')]
for id_, k_ in ESA:
    for c in C: sa(id_, ix(c=c), O[k_][c])
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

def tot(k_): return sum(O[k_].values())
TB0 = [
    ('KAS', O['kas']), ('PIUTANG', tot('piutang')), ('CKPN', -tot('ckpn')), ('PREPAID', O['prepaid']),
    ('K16_PERS_BLOK', tot('blok')), ('K16_KAS_TITIPAN', tot('kasdib')), ('K16_DEPOSIT_PEMASOK', tot('dep')),
    ('K16_PIUT_REFUND', tot('piut_ref')), ('K16_UM_PEMANDU', tot('kasbon')),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())),
    ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())), ('UTANG_BONUS', -sum(O['bonus'].values())),
    ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']),
    ('K16_DANA_TITIPAN', -tot('titip')), ('K16_UTANG_PEMASOK', -tot('up')), ('K16_UTANG_BIAYA', -tot('ub')),
    ('K16_UM_PELANGGAN', -tot('um')), ('K16_DANA_JAMAAH', -tot('jamaah')), ('K16_UTANG_PUNGUTAN', -tot('pung')),
    ('K16_LIAB_POIN', -tot('liab_poin')), ('K16_LIAB_DOMPET', -tot('dompet')),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
for _, v in TB0: assert F(v).denominator == 1, v
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L2.E12.SALDO_BLOK': 'K16_PERS_BLOK', 'L2.E12.KAS_DIBATASI_E': 'K16_KAS_TITIPAN', 'L2.E12.DEPOSIT': 'K16_DEPOSIT_PEMASOK',
         'L2.E12.PIUT_REFUND': 'K16_PIUT_REFUND', 'L2.E12.UM_PEMANDU': 'K16_UM_PEMANDU',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA', 'L2.E12.DANA_TITIPAN': 'K16_DANA_TITIPAN', 'L2.E12.UTANG_PEMASOK': 'K16_UTANG_PEMASOK',
         'L2.E12.UTANG_BIAYA': 'K16_UTANG_BIAYA', 'L2.E12.UM_PELANGGAN': 'K16_UM_PELANGGAN', 'L2.E12.DANA_JAMAAH': 'K16_DANA_JAMAAH',
         'L2.E12.UTANG_PUNGUTAN': 'K16_UTANG_PUNGUTAN', 'L2.E12.LIAB_POIN': 'K16_LIAB_POIN', 'L2.E12.LIAB_DOMPET': 'K16_LIAB_DOMPET'}
KUANTITAS = {'L2.E12.STOK_UNIT'}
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
OVH = {G[3]: 'K16_OVH_SISTEM', G[4]: 'K16_OVH_PUSAT_LAYANAN', G[5]: 'K16_OVH_GATEWAY', G[6]: 'K16_OVH_PLATFORM',
       G[7]: 'K16_OVH_JAMINAN', G[8]: 'K16_OVH_RUANG'}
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
    s = lambda k_: S(t, k_)
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': 0,
        'PREPAID': x['prepaid'], 'K16_PERS_BLOK': x['pers'], 'K16_KAS_TITIPAN': x['kd'], 'K16_DEPOSIT_PEMASOK': s('dep'),
        'K16_PIUT_REFUND': s('piut_ref'), 'K16_UM_PEMANDU': s('kasbon'),
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': 0, 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        'K16_DANA_TITIPAN': -s('titip'), 'K16_UTANG_PEMASOK': -s('up'), 'K16_UTANG_BIAYA': -s('ub'), 'K16_UM_PELANGGAN': -s('um'),
        'K16_DANA_JAMAAH': -s('jamaah'), 'K16_UTANG_PUNGUTAN': -s('pung'), 'K16_LIAB_POIN': -s('poin'), 'K16_LIAB_DOMPET': -s('dompet'),
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K16_PDPT_KOMISI': -acc('komisi_e', s('komisi')), 'K16_PDPT_INSENTIF': -acc('ins', s('ins')),
        'K16_PDPT_LAYANAN': -acc('lay', s('lay')), 'K16_PDPT_PAKET': -acc('paket', s('paket')),
        'K16_PDPT_POIN': -acc('hpoin', s('hangus_poin')), 'K16_POT_PROMO': acc('peng', s('pengurang')),
        'K16_POT_KOMISI_BATAL': acc('kbatal', s('kbatal')), 'K16_POT_REFUND_PRINS': acc('refp', s('ref_p')),
        'K16_HPP_BLOK': acc('hblok', s('hpp_blok')), 'K16_HPP_HANGUS': acc('hhang', s('rugi_hangus')),
        'K16_HPP_TUR': acc('tur', s('tur')), 'K16_HPP_PIHAK3': acc('p3', s('p3')), 'K16_HPP_PAYMENT': acc('kartu', s('kartu')),
        'K16_HPP_KOMP': acc('komp', s('komp')), 'K16_HPP_SELISIH': acc('sel', s('selisih')), 'K16_HPP_FRAUD': acc('fraud', s('fraud')),
        'K16_BEBAN_PROMO': acc('bpromo', x['beban_promo']), 'IDLE': acc('idle', x['idle']),
        'JUAL_KHUSUS': acc('khusus', x['jual_khusus']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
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
    # AKUN:IDLE dikeluarkan: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat (pola OPS-41)
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
    # uji silang laba bersih kumulatif dari akun laba rugi
    lr = [k_ for k_ in akun if k_ not in ('IDLE',) and (k_.startswith('K16_PDPT') or k_.startswith('K16_POT') or k_.startswith('K16_HPP')
          or k_.startswith('K16_OVH') or k_.startswith('GA_') or k_ in ('K16_BEBAN_PROMO', 'JUAL_KHUSUS', 'KIRIM', 'KOMISI', 'GAJI_POKOK',
          'UPAH_HARIAN', 'THR', 'BONUS', 'BPJS_KES', 'BPJS_JHT', 'BPJS_JKK', 'BPJS_JKM', 'BPJS_JP', 'IMBALAN', 'PROMOSI', 'LISTING',
          'CKPN_BEBAN', 'PENY', 'PENY_ROU', 'BUNGA_SEWA', 'BUNGA_BANK', 'PDPT_BUNGA', 'LABA_JUAL_ASET', 'LAIN_LAIN', 'PROVISI_BEBAN',
          'PAJAK_KINI', 'PAJAK_TANGGUHAN', 'AMORT_PREPAID', 'JASA_MANAJEMEN'))]
    assert -sum(F(akun[k_]) for k_ in lr) == sum(R[tt]['lb'] for tt in T[:i + 1])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
RC = [('VOL_JUAL_BP', 'unit'), ('GTV', 'ntb'), ('KOMISI', 'komisi'), ('LAYANAN', 'lay'), ('PAKET', 'paket'),
      ('KOMISI_BATAL', 'kbatal'), ('REFUND_PRINS', 'ref_p'), ('LIAB_POIN', 'poin'), ('PDPT_POIN', 'hangus_poin'),
      ('PENGURANG_PROMO', 'pengurang'), ('BEBAN_PROMO', 'beban_promo'), ('PDPT_NETO', 'neto'), ('TAGIH_KREDIT', 'tagih'),
      ('SETOR_T', 'setor_t'), ('DANA_TITIPAN', 'titip'), ('PIUT_REFUND', 'piut_ref'), ('UTANG_PEMASOK', 'up'),
      ('KAS_DIBATASI_E', 'kasdib'), ('DANA_JAMAAH', 'jamaah'), ('UM_PELANGGAN', 'um'), ('UTANG_PUNGUTAN', 'pung'),
      ('BELI_UNIT', 'beli'), ('HARGA_RATA', 'avg'), ('HPP_BLOK_RP', 'hpp_blok'), ('HANGUS_RP', 'rugi_hangus'),
      ('SALDO_BLOK', 'blok'), ('DEPOSIT', 'dep'), ('BIAYA_TUR', 'tur'), ('BIAYA_PIHAK3', 'p3'), ('BIAYA_PEMBAYARAN', 'kartu'),
      ('UTANG_BIAYA', 'ub')]
for t in T:
    c_ = CO[t]['_']
    for c in C:
        e = EN[t][c]; co = CO[t][c]
        for id_, k_ in RC: kr('L2.E12.' + id_, ix(c=c), t, e[k_])
        kr('L2.E12.UPAH_KANAL', ix(c=c), t, co['upah']); kr('L2.E12.OVH_KANAL', ix(c=c), t, co['ovh'])
        kr('L2.E12.BIAYA_LANGSUNG', ix(c=c), t, co['bl'])
    kr('L2.E12.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'])
    kr('L2.E12.POOL_SISTEM_GERAK', '', t, c_['gerak'][G_SIS]); kr('L2.E12.POOL_PUSAT_LAYANAN_GERAK', '', t, c_['gerak'][G_PUS])
    kr('L2.E12.FAKTOR_SERAP', '', t, c_['fs']); kr('L2.E12.IDLE', '', t, c_['idle'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
DIISI_L3 = {r['masuk_ke'].split('[')[0] for r in di.values() if r['masuk_ke']}
TERLARANG = DIISI_L3 | {'L2.E12.PORSI_INTERNAL', 'L1.9.HC_KHUSUS', 'L1.14.TALANGAN', 'L1.14.HARI_TAGIH_TALANGAN', 'L1.1.KURS',
                        'L1.14.UM_PELANGGAN', 'L1.14.UM_PEMASOK', 'L1.12.KAS_DIBATASI_LAIN', 'L1.12.DERIVATIF_NW',
                        'L1.12.DERIVATIF_KAS', 'L1.12.PORSI_LINDUNG', 'L1.16.POSISI', 'L1.16.AKTUAL_GL', 'L1.11.PENY_GL',
                        'L3.OPS67.TIKET_TERBIT', 'L3.OPS67.TIKET_DISETEL'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in TERLARANG and not id_.startswith('L1.17.') and not id_.endswith('_AKTUAL'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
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
# syarat P: peran dan pelanggan menurut kontrak wajib untuk keenam kanal
for id_ in ('L3.OPS67.PERAN_KANAL', 'L3.OPS67.PELANGGAN_KONTRAK_KANAL'):
    assert sorted(r[1] for r in IS if r[0] == id_) == sorted(f'c={c}' for c in C)
assert [a[2] for a in ang if a[0] == 'g'] == G and [a[2] for a in ang if a[0] == 'w'] == ['AGEN', 'PRINSIPAL']
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
