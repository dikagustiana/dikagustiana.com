# Menulis kunci.csv dan kunci_rinci.csv PRD-22 dari hitung.py (penyusun kunci). Tidak menyentuh masukan/.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hitung import *  # noqa
exec(open('/home/claude/skenario_prd22/kunci/tb11.py', encoding='utf-8').read())  # revisi 11: BIAYA_DISERAP dan kontrol TB

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

def d6(x):
    x = F(x)
    q = x * 10 ** 6
    n = int((q + F(1, 2)).__floor__()) if q >= 0 else -int((-q + F(1, 2)).__floor__())
    sgn = '-' if n < 0 else ''
    n = abs(n)
    return f"{sgn}{n // 10**6}.{n % 10**6:06d}"

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {k: F(0) for k in ['ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29', 'kot', 'pot', 'kl', 'ret', 'afal', 'kirim', 'komisi',
                         'promosi', 'listing', 'bck', 'imbal', 'amort', 'bunga_sewa', 'bunga_bank', 'pdpt_bunga', 'laba_lepas',
                         'lain_in'] + GA_ID}
POS = {}
for t in T:
    x = R[t]
    cum['ppn_k'] += x['ppn_k']; cum['setor'] += x['setor']; cum['ppn_m'] += x['ppn_m']; cum['pph'] += x['pph']
    cum['pph25'] += x['pph25']; cum['pph29'] += x['pph29']
    cum['kot'] += sum(r['kot'] for r in x['rev'].values()); cum['pot'] += sum(r['pot'] for r in x['rev'].values())
    cum['kl'] += sum(r['kl'] for r in x['rev'].values()); cum['ret'] += sum(r['ret'] for r in x['rev'].values())
    cum['afal'] += sum(x['afal'].values())
    for k_ in ['kirim', 'komisi', 'promosi', 'listing', 'bck', 'imbal', 'bunga_sewa', 'pdpt_bunga', 'laba_lepas', 'lain_in']:
        cum[k_] += x[k_]
    cum['amort'] += PP[t]['amort']; cum['bunga_bank'] += sum(x['bunga'].values())
    for g in GA_ID: cum[g] += x['ga'][g]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    POS[t] = pos
    akun = {
        # neraca: saldo akhir (debit +, kredit -)
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pinj'].values()),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'], 'MODAL': -x['modal'],
        # laba rugi: kumulatif sejak Januari (beban +, pendapatan -)
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'], 'PDPT_SAMPINGAN': -cum['afal'],
        'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'], 'LISTING': cum['listing'],
        'CKPN_BEBAN': cum['bck'], 'IMBALAN': cum['imbal'], 'AMORT_PREPAID': cum['amort'],
        'GA_SEWA_KANTOR': cum['L1.10.SEWA_KANTOR_DASAR'], 'GA_PROFESIONAL': cum['L1.10.PROFESIONAL_DASAR'],
        'GA_ATK': cum['L1.10.ATK_DASAR'], 'BUNGA_SEWA': cum['bunga_sewa'], 'BUNGA_BANK': cum['bunga_bank'],
        'PDPT_BUNGA': -cum['pdpt_bunga'], 'LABA_JUAL_ASET': -cum['laba_lepas'], 'LAIN_LAIN': -cum['lain_in'],
        'PAJAK_KINI': cum['pph']}
    akun['BIAYA_DISERAP'] = tb11_serap(t)
    # akun laba rugi yang dihitung untuk kontrol TB tetapi sengaja tidak ditulis ke kunci (CATATAN-PENYUSUN butir 9)
    s_ = lambda f_: sum(SD[u][k][f_] for u in T[:T.index(t) + 1] for k in K)
    tak_tulis = {'HPP': tb11_kum(t, 'hpp'), 'AFKIR': tb11_kum(t, 'afk'), 'IDLE': tb11_kum(t, 'idle'), 'ENERGI': tb11_kum(t, 'energi'),
                 'GAJI_POKOK': s_('gaji'), 'UPAH_HARIAN': s_('upahvar'), 'THR': s_('thr'), 'BONUS': s_('bon'), 'BPJS_KES': s_('kes'),
                 'BPJS_JHT': s_('jht'), 'BPJS_JKK': s_('jkk'), 'BPJS_JKM': s_('jkm'), 'BPJS_JP': s_('jp'),
                 'PENY': sum(FA[u][a]['peny'] for u in T[:T.index(t) + 1] for a in A),
                 'PENY_ROU': sum(LS[u][l]['peny'] for u in T[:T.index(t) + 1] for l in L_)}
    for a_o in POOL_OVH: tak_tulis[a_o] = tb11_kum(t, 'ovh_sifat', a_o)
    tb11_kontrol(t, akun, tak_tulis)
    assert rnd(akun['UTANG_PPN'] + akun['PPN_MASUK'] + x['ppn_akhir']) == 0
    assert rnd(akun['UTANG_PPH'] + akun['PPH25'] + x['pph_akhir']) == 0
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
tb11_simpan()

# ---------------------------------------------------------------- kunci_rinci.csv
DIM = {'p': P, 'c': C, 's': S, 'm': M, 'g': G}
def val(id_, t, k):
    cap, pr, co = CAP[t], PR[t], CO[t]
    if id_ == 'L2.E2.INPUT_STASIUN': return pr[k['p']]['uin'][k['s']]
    if id_ == 'L2.E2.OUTPUT_STASIUN': return pr[k['p']]['uout'][k['s']]
    if id_ == 'L2.E2.INPUT_UNIT': return pr[k['p']]['inp']
    if id_ == 'L2.E2.VOL_PROD': return pr[k['p']]['prod']
    if id_ == 'L2.E2.STOK_JADI_UNIT': return pr[k['p']]['akhir']
    if id_ == 'L2.E2.JAM_TERSEDIA': return cap['avail'][k['s']]
    if id_ == 'L2.E2.JAM_MESIN': return cap['jm_s'][k['s']]
    if id_ == 'L2.E2.JAM_MESIN_P': return cap['jm_p'][k['p']]
    if id_ == 'L2.E2.JAM_ORANG_P': return cap['jo_p'][k['p']]
    if id_ == 'L2.E2.UTIL_PENENTU': return cap['umax']
    if id_ == 'L2.E2.FAKTOR_SERAP': return cap['fs']
    if id_ == 'L2.E2.SHIFT_AKTIF': return cap['shift'][k['s']]
    if id_ == 'L2.E2.BIAYA_SHIFT': return cap['bshift'][k['s']]
    if id_ == 'L2.E2.SHIFT_PRODUK': return co['_']['shp'][k['p']]
    if id_ == 'L2.E2.HARGA_BP': return HARGA[t][k['p']]['bp']
    if id_ == 'L2.E2.PDPT_KOTOR': return R[t]['rev'][(k['p'], k['c'])]['kot']
    if id_ == 'L2.E2.PDPT_NETO': return R[t]['rev'][(k['p'], k['c'])]['neto']
    if id_ == 'L2.E2.PDPT_GRADE2': return R[t]['afal'][k['p']]
    if id_ == 'L2.E2.HARGA_BAHAN': return HB[t][k['m']]
    if id_ == 'L2.E2.PAKAI': return USE[t][(k['p'], k['m'])]
    if id_ == 'L2.E2.PAKAI_M': return BH[t][k['m']]['use']
    if id_ == 'L2.E2.BELI_RP': return BH[t][k['m']]['beli_rp']
    if id_ == 'L2.E2.HARGA_RATA': return BH[t][k['m']]['avg']
    if id_ == 'L2.E2.SALDO_BAHAN': return BH[t][k['m']]['ev']
    if id_ == 'L2.E2.UPAH_VARIABEL': return SD[t]['LANGSUNG']['upahvar']
    if id_ == 'L2.E2.UPAH_VAR_PRODUK': return UV[t][k['p']]['tot']
    if id_ == 'L2.E2.UPAH_PRODUK': return co[k['p']]['upah']['tot']
    if id_ == 'L2.E2.ENERGI': return co[k['p']]['en']['tot']
    if id_ == 'L2.E2.POOL_LISTRIK_GERAK': return co['_']['gerak']['listrik pabrik']
    if id_ == 'L2.E2.POOL_AIR_GERAK': return co['_']['gerak']['air dan utilitas']
    if id_ == 'L2.E2.POOL_PEML_MESIN_GERAK': return co['_']['gerak']['pemeliharaan mesin']
    if id_ == 'L2.E2.POOL_NILAI': return co['_']['pool'][k['g']]
    if id_ == 'L2.E2.IDLE': return co['_']['idle']
    if id_ == 'L2.E2.OVH_GERAK': return co[k['p']]['ovh_gerak']
    if id_ == 'L2.E2.OVH_PRODUK': return co[k['p']]['ovh']
    if id_ == 'L2.E2.BIAYA_PROD': return co[k['p']]['biaya']
    if id_ == 'L2.E2.SALDO_WIP': return co[k['p']]['wip1']
    if id_ == 'L2.E2.HPP_UNIT': return co[k['p']]['cpp']
    if id_ == 'L2.E2.HPP': return co[k['p']]['hpp']
    if id_ == 'L2.E2.SALDO_JADI': return co[k['p']]['fg1']
    raise KeyError(id_)

RI = []
for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8')):
    dims = [] if r['dimensi'] in ('-', '') else r['dimensi'].split(',')
    combos = [{}]
    for d in dims:
        combos = [dict(c_, **{d: mbr}) for c_ in combos for mbr in DIM[d]]
    for t in T:
        for kk in combos:
            RI.append([r['id'], '|'.join(f'{d}={kk[d]}' for d in dims), t, d6(val(r['id'], t, kk))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)

pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))]
akun_ok = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
ids = {r[0] for r in KU}
assert set(pl) <= ids, set(pl) - ids
assert all(i in pl or (i.startswith('AKUN:') and i[5:] in akun_ok) for i in ids), [i for i in ids if i not in pl and i[5:] not in akun_ok]
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris')
