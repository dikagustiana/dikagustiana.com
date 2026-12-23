# Menulis kunci.csv dan kunci_rinci.csv OPS-44 dari hitung.py
exec(open('/home/claude/skenario_ops44/kunci/hitung.py').read())
import hashlib
from collections import Counter
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]; assert not bad, bad
AK_ALL = {r['kunci']: r for r in rd(OUT + '/AKUN-TB.csv')}
KU, cum = [], {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OV6 = dict(zip(G6[3:], ['ASURANSI', 'IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT']))
OV7 = dict(zip(G7[3:], ['KANTOR_LAP', 'UTIL_LAP', 'PEML_ALAT', 'KESELAMATAN', 'ASURANSI_CAR', 'PENGAMANAN', 'UJI_MUTU']))
NOLKAN = set()
for i, t in enumerate(T):
    x, c6, k7 = R[t], CO[t]['_'], KO[t]
    pos = {'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph_b'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dbl'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci_b'],
        'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci_b'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['lk_kotor'], 'L1.15.BEBAN_JUAL': x['bj'],
        'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny'],
        'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
        'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci_b'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'],
        'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
        'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['akb']}
    ner = {'KAS': x['kas'], 'PIUTANG': x['piut'], 'CKPN': -x['ckpn'], 'PREPAID': x['prepaid'], 'UM_BELI': x['umpk'], 'ARM_PERS_OPS': x['pers'],
        'ARM_PIUTANG_KLAIM': x['pklaim'], 'ARM_ASET_UNIT': x['nb'], 'ASET_KONTRAK': x['ak'], 'LIAB_KONTRAK': -x['lk'],
        'PIUTANG_RETENSI': x['ret'], 'UM_KONTRAK': -x['um'], 'PROVISI_PEMELIHARAAN': -x['peml'], 'PROVISI_RUGI_KONTRAK': -x['rugi'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'LIAB_SEWA': -x['ls'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'],
        'UTANG_THR': -x['thr'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'PROVISI': -x['prov'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl']}
    ner['PPN_MASUK'] = acc('PPN_MASUK', x['ppn_m']); ner['UTANG_PPN'] = -(x['ppn'] + ner['PPN_MASUK'])
    ner['PPH25'] = acc('PPH25', x['pph25']); ner['UTANG_PPH'] = -(x['pph'] + ner['PPH25'])
    s_ = lambda z: sm(SD[t][k][z] for k in K)
    lr = {'PDPT_KONSTRUKSI': -x['pend'], 'ARM_PDPT_KLAIM': -x['pulih'], 'ARM_BBM': jv_(t, 'bbm'), 'ARM_BAHAN_AWAT': jv_(t, 'awat'),
        'ARM_SERVIS': jv_(t, 'servis'), 'ARM_DARURAT': jv_(t, 'rusak'), 'ARM_PENY_UNIT': x['peny_unit'], 'IDLE': c6['idle'] + k7['idle'],
        'HPP_SUBKON_KONTRAK': jr(t, 'sub'), 'K7_HPP_MOBIL_DEMOB': jr(t, 'mob'), 'HPP_PEMELIHARAAN': jr(t, 'b_peml'),
        'HPP_RUGI_KONTRAK': jr(t, 'b_rugi'), 'JUAL_KHUSUS': x['tender'], 'GAJI_POKOK': s_('gaji'), 'UPAH_HARIAN': s_('uhb'), 'THR': s_('thr'),
        'BONUS': s_('bon'), 'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'CKPN_BEBAN': x['bck'], 'KOMISI': x['komisi'], 'LISTING': x['listing'],
        'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': x['amort'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bunga_bank'],
        'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'], 'LAIN_LAIN': -x['ll'], 'LABA_JUAL_ASET': -x['laba_lepas'],
        'PROVISI_BEBAN': x['prov_b'], 'PAJAK_KINI': x['pph_b'], 'PAJAK_TANGGUHAN': x['b_pt']}
    for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): lr['BPJS_' + p] = sm(SD[t][k]['bp'][p] for k in K)
    for p, n in OV6.items(): lr['OVH_ARM_' + n] = c6['pool'][p] + c6['gerak'].get(p, 0)
    for p, n in OV7.items(): lr['OVH_LAP_' + n] = k7['pool'][p] + (k7['gt'] if p == G7[9] else 0)
    for n, v in x['ga'].items(): lr['GA_' + n] = v
    lr = {k_: acc(k_, v) for k_, v in lr.items()}
    akun = {**ner, **lr}; assert set(akun) <= set(AK_ALL), set(akun) - set(AK_ALL)
    # neraca saldo: akun neraca berjumlah nol (SALDO_LABA memuat laba berjalan); laba rugi tanpa IDLE = -laba kumulatif
    assert sm(ner.values()) == 0
    assert sm(v for k_, v in lr.items() if k_ != 'IDLE') == -sm(R[tt]['lb'] for tt in T[:i + 1])
    for k_ in AK_ALL:                       # O.2: "Akun lain di AKUN-TB.csv bernilai nol"
        if k_ not in akun: akun[k_] = F(0); NOLKAN.add(k_)
    KU += [[k_, t, rnd(v)] for k_, v in pos.items()] + [['AKUN:' + k_, t, rnd(akun[k_])] for k_ in AK_ALL]
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

KR = []
def kr(id_, idx, t, v):
    q = rnd(F(v) * 10**6); s = '-' if q < 0 else ''; q = abs(q); KR.append([id_, idx, t, f'{s}{q // 10**6}.{q % 10**6:06d}'])
E7R = {'L2.E7.NILAI_KONTRAK_AWAL': 'nk0', 'L2.E7.NILAI_VO_SAH': 'vo', 'L2.E7.EAC': 'eac', 'L2.E7.POC_KUM': 'poc', 'L2.E7.PDPT_POC': 'pdpt',
       'L2.E7.POTONG_UM': 'pot', 'L2.E7.RETENSI_CAIR': 'cair', 'L2.E7.TAGIH_PIUTANG': 'dp', 'L2.E7.ASET_KONTRAK': 'ak', 'L2.E7.LIAB_KONTRAK': 'lk',
       'L2.E7.BIAYA_SUBKON_SEWA': 'sub', 'L2.E7.UPAH_PROYEK': 'upah', 'L2.E7.OVH_PROYEK': 'ovh', 'L2.E7.BIAYA_KONTRAK': 'biaya',
       'L3.OPS44.BIAYA_ARMADA_E7': 'arm', 'L3.OPS44.BEBAN_MOBIL': 'mob'}
for t in T:
    c6, k7 = CO[t]['_'], KO[t]
    for v in V:
        fl, bo, co = FL[t][v], BO[t][v], CO[t][v]
        for c in JK: kr('L3.OPS44.JAM_OP_PLAN', ix(v=v, c=c), t, fl['plan'][c])
        for id_, z in (('L2.E6.UNIT_HARI_SIAP', fl['uhs']), ('L2.E6.HARI_JALAN', fl['hj']), ('L2.E6.BEBAN_BBM', bo['bbm']),
                       ('L2.E6.BEBAN_BAHAN_AWAT', bo['awat']), ('L2.E6.BEBAN_SERVIS', bo['servis']), ('L2.E6.PENY_UNIT', bo['pu']),
                       ('L2.E6.UPAH_ARMADA', co['upah']), ('L2.E6.OVH_ARMADA', co['ovh']), ('L2.E6.HPP', co['hpp'])): kr(id_, ix(v=v), t, z)
    for m in M: kr('L2.E6.BELI_RP', ix(m=m), t, INV[t][m]['rp']); kr('L2.E6.HARGA_RATA', ix(m=m), t, INV[t][m]['avg'])
    for id_, z in (('L2.E6.UTIL_ARMADA', c6['util']), ('L2.E6.FAKTOR_SERAP', c6['fs']), ('L2.E6.PIUTANG_KLAIM', R[t]['pklaim']),
                   ('L2.E6.UPAH_VARIABEL', SD[t]['LANGSUNG']['uhb']), ('L2.E6.POOL_GERAK_TOTAL', c6['gt']), ('L2.E6.IDLE', c6['idle']),
                   ('L2.E6.IF_OVH_TUNAI', c6['tunai']), ('L2.E7.UTIL_PENENTU', k7['util']), ('L2.E7.IDLE', k7['idle'])): kr(id_, '', t, z)
    for r in RK:
        for i in IT: kr('L3.OPS44.TARIF_EFEKTIF', ix(r=r, i=i), t, k7['r'][r]['tarif'][i])
        kr('L2.E7.EV_BULAN', ix(r=r), t, KT[t][r]['ev']); kr('L2.E7.PROGRES_KUM', ix(r=r), t, KT[t][r]['prog'])
        for id_, z in E7R.items(): kr(id_, ix(r=r), t, k7['r'][r][z])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# pemeriksaan berkas
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; kp = {r[0] for r in KU}
assert kp == set(pl) | {'AKUN:' + k_ for k_ in AK_ALL}, kp ^ set(pl)
assert len({(r[0], r[1]) for r in KU}) == len(KU) == 3 * (len(pl) + len(AK_ALL))
pr = {r['id']: r['dimensi'] for r in rd(OUT + '/POS-RINCI.csv')}
assert {r[0] for r in KR} == set(pr), {r[0] for r in KR} ^ set(pr)
NA = {'v': len(V), 'm': len(M), 'r': len(RK), 'i': len(IT), 'c': len(JK)}
for id_, n_ in Counter(r[0] for r in KR).items():
    dm = [] if pr[id_] == '-' else pr[id_].split(','); w = 3
    for d in dm: w *= NA[d]
    assert n_ == w, (id_, n_, w)
    assert all([kv.split('=')[0] for kv in r[1].split('|') if kv] == dm for r in KR if r[0] == id_)
assert len({tuple(r[:3]) for r in KR}) == len(KR)
if __name__ == '__main__':
    print('kunci.csv', len(KU), '=', len(pl), 'pos +', len(AK_ALL), 'akun x 3; kunci_rinci.csv', len(KR), 'identitas', len(periksa()))
    for f in ('kunci.csv', 'kunci_rinci.csv'): print(f, hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest())
    print('akun nol tanpa arus:', sorted(NOLKAN))
