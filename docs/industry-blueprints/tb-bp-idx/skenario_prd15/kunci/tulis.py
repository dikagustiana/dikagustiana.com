# Tulis kunci.csv dan kunci_rinci.csv PRD-15 dari hitung.py (pembulatan hanya di sini).
import csv
from fractions import Fraction as F
_ns = {'__name__': 'hitung'}
exec(open('/home/claude/skenario_prd15/kunci/hitung.py', encoding='utf-8').read(), _ns)
globals().update({k: v_ for k, v_ in _ns.items() if not k.startswith('__')})

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def f6(x):
    # pembulatan setengah ke atas pada 6 desimal
    q = F(x) * 10**6
    n = int((q + F(1, 2)).__floor__()) if q >= 0 else -int((-q + F(1, 2)).__floor__())
    sign = '-' if n < 0 else ''
    n = abs(n)
    return f"{sign}{n // 10**6}.{n % 10**6:06d}"

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k, x): cum[k] = cum.get(k, F(0)) + F(x); return cum[k]
for t in T:
    x = R[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguhan'],
        'L1.13.UTANG_PPH': x['pph_akhir'], 'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0,
        'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'],
        'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    # akun neraca: saldo akhir; tanda debit +, kredit −
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -sum(x['pinj'].values()), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])),
        'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']),
        'MODAL': -x['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # akun laba rugi: kumulatif sejak Januari (KEBIJAKAN O.2)
    kot = sum(r['kot'] for r in REV3[t].values()) + sum(r['kot'] for r in REV2[t].values())
    pot = sum(r['pot'] for r in REV3[t].values()) + sum(r['pot'] for r in REV2[t].values())
    kl = sum(r['kl'] for r in REV3[t].values()) + sum(r['kl'] for r in REV2[t].values())
    ret = sum(r['ret'] for r in REV3[t].values()) + sum(r['ret'] for r in REV2[t].values())
    def ovh(g):
        a = CO3[t]['_']['pool'][g] + CO2[t]['_']['pool'][g]
        return a + CO3[t]['_']['keg'].get(g, 0) + CO2[t]['_']['keg'].get(g, 0)
    lr = {
        'PENJUALAN': -kot, 'POTONGAN': pot, 'KLAIM': kl, 'RETUR': ret, 'PDPT_SAMPINGAN': -(x['pdpt_ik'] + x['pdpt_kw']),
        'JUAL_KHUSUS': x['olah'],
        'HPP': sum(CO3[t][p]['hpp'] for p in P3) + sum(CO2[t][p]['hpp'] for p in P2),
        'HPP_IKUTAN': sum(IK[t][b]['hpp'] for b in B3), 'IDLE': CO3[t]['_']['idle'] + CO2[t]['_']['idle'],
        'AFKIR': 0, 'VARIANS': 0,
        'ENERGI': sum(EN3[t][p]['tot'] for p in P3) + sum(EN2[t][p]['tot'] for p in P2),
        'OVH_LISTRIK': ovh('listrik pabrik'), 'OVH_AIR': ovh('air dan utilitas'), 'OVH_PEML_MESIN': ovh('pemeliharaan mesin'),
        'OVH_PEML_BANG': ovh('pemeliharaan bangunan'), 'OVH_RT_PABRIK': ovh('rumah tangga pabrik'),
        'OVH_MUTU': ovh('mutu dan laboratorium'), 'OVH_ASURANSI_PABRIK': ovh('asuransi pabrik'),
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['harian'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['bp']['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['bp']['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['bp']['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['bp']['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['bp']['jp'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'],
        'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'],
        'GA_SEWA_KANTOR': x['ga']['SEWA_KANTOR'], 'GA_PROFESIONAL': x['ga']['PROFESIONAL'], 'GA_ATK': x['ga']['ATK'],
        'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': sum(x['bunga'].values()), 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -v('L1.15.LAIN_LAIN', t),
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_tangguhan'],
        'JASA_MANAJEMEN': 0, 'PROVISI_BEBAN': v('L1.12.PROVISI_BEBAN', t), 'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for k_ in lr: akun[k_] = acc('LR:' + k_, lr[k_])
    # revisi 11 (O.2): pengurang beban, kredit = negatif, kumulatif sejak Januari
    assert sum(sum(k_) for k_ in biaya_diserap(t).values()) == biaya_diserap_uji(t), t
    akun['BIAYA_DISERAP'] = -acc('diserap', sum(sum(k_) for k_ in biaya_diserap(t).values()))
    # kontrol TB revisi 11 (bagian O), pecahan penuh; jenis akun dari AKUN-TB.csv, SALDO_LABA (tidak ditulis) diambil dari pos laporan
    jns = {r_['kunci']: r_['jenis'] for r_ in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    assert {jns[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
    s_ner = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('aset', 'liabilitas', 'ekuitas')) - x['sl']
    s_lr = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('pendapatan', 'beban'))
    LB_KUM = globals().get('LB_KUM', F(0)) + F(x['lb'])
    assert s_ner == 0, (t, 'neraca', float(s_ner))
    assert s_lr == -LB_KUM + akun['IDLE'], (t, 'laba rugi', float(s_lr + LB_KUM - akun['IDLE']))
    print('kontrol TB', t, '| neraca', float(s_ner), '| laba rugi', rnd(s_lr), '= -laba kumulatif', rnd(-LB_KUM), '+ IDLE', rnd(akun['IDLE']), '| BIAYA_DISERAP', rnd(akun['BIAYA_DISERAP']))
    for k_, v_ in pos.items(): KU.append([k_, t, rnd(v_)])
    for k_, v_ in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v_)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))]
akun_tb = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
ids = {r[0] for r in KU}
assert set(pl) <= ids, set(pl) - ids
bad = [i for i in ids if not (i in pl or (i.startswith('AKUN:') and i[5:] in akun_tb))]
assert not bad, bad

# ---------------------------------------------------------------- kunci_rinci.csv
def ix(**kw): return '|'.join(f'{k}={v_}' for k, v_ in kw.items())
RI = []
def add(id_, idx, t, val): RI.append([id_, idx, t, f6(val)])
for t in T:
    for p in P3: add('L3.PRD15.HARGA_SERI', ix(p=p), t, HSERI[p])
    for p in P3: add('L3.PRD15.REND_SORTIR', ix(p=p), t, REND3[(p, 'sortir')])
    for p in P3: add('L3.PRD15.REWORK_E3', ix(p=p), t, REWORK3[p])
    for m in M3: add('L3.PRD15.HARGA_LANDED_E3', ix(m=m), t, LANDED3[t][m])
    for m in M2: add('L3.PRD15.HARGA_LANDED_E2', ix(m=m), t, LANDED2[t][m])
    for p in P2: add('L3.PRD15.RESEP_CETAKAN', ix(p=p), t, CETAKAN2[p])
    for p in P3:
        for c in C3: add('L2.E3.PDPT_NETO', ix(p=p, c=c), t, REV3[t][(p, c)]['neto'])
    for p in P3: add('L2.E3.VOL_PROD', ix(p=p), t, PR3[t][p]['prod'])
    for p in P3: add('L2.E3.INPUT_UNIT', ix(p=p), t, PR3[t][p]['inp'])
    add('L2.E3.UTIL_PENENTU', '', t, CAP3[t]['umax'])
    for s in S3: add('L2.E3.BIAYA_SHIFT', ix(s=s), t, CAP3[t]['shift'][s]['biaya'])
    add('L2.E3.UPAH_VARIABEL', '', t, UV3[t]['tot'])
    for m in M3: add('L2.E3.BELI_RP', ix(m=m), t, BH3[t][m]['beli_rp'])
    for p in P3: add('L2.E3.ENERGI', ix(p=p), t, EN3[t][p]['tot'])
    for b in B3: add('L2.E3.VOL_IKUTAN', ix(b=b), t, VB[t][b]['vol'])
    for p in P3: add('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT3[t][p])
    for b in B3: add('L2.E3.PDPT_IKUTAN', ix(b=b), t, IK[t][b]['pdpt'])
    for b in B3: add('L2.E3.HPP_IKUTAN', ix(b=b), t, IK[t][b]['hpp'])
    add('L2.E3.IDLE', '', t, CO3[t]['_']['idle'])
    for p in P3: add('L2.E3.OVH_PRODUK', ix(p=p), t, CO3[t][p]['ovh'])
    for p in P3: add('L2.E3.UPAH_PRODUK', ix(p=p), t, CO3[t][p]['upah'])
    for p in P3: add('L2.E3.HPP_UNIT', ix(p=p), t, CO3[t][p]['cpp'])
    for p in P3: add('L2.E3.HPP', ix(p=p), t, CO3[t][p]['hpp'])
    add('L2.E3.IF_PDPT_INTERNAL', '', t, INTERNAL3[t])
    add('L2.E3.IF_HPP', '', t, BP3[t])
    for p in P2:
        for c in C2: add('L2.E2.PDPT_NETO', ix(p=p, c=c), t, REV2[t][(p, c)]['neto'])
    for p in P2: add('L2.E2.VOL_PROD', ix(p=p), t, PR2[t][p]['prod'])
    for p in P2:
        for s in S2: add('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR2[t][p]['masuk'][s])
    add('L2.E2.UTIL_PENENTU', '', t, CAP2[t]['umax'])
    for s in S2: add('L2.E2.BIAYA_SHIFT', ix(s=s), t, CAP2[t]['shift'][s]['biaya'])
    for p in P2: add('L2.E2.SHIFT_PRODUK', ix(p=p), t, CAP2[t]['shift_p'][p])
    add('L2.E2.UPAH_VARIABEL', '', t, UV2[t]['tot'])
    for p in P2: add('L2.E2.UPAH_PRODUK', ix(p=p), t, CO2[t][p]['upah'])
    for m in M2: add('L2.E2.PAKAI_M', ix(m=m), t, BH2[t][m]['use'])
    for m in M2: add('L2.E2.BELI_RP', ix(m=m), t, BH2[t][m]['beli_rp'])
    for p in P2: add('L2.E2.ENERGI', ix(p=p), t, EN2[t][p]['tot'])
    for p in P2: add('L2.E2.PDPT_GRADE2', ix(p=p), t, KW2[t][p])
    for p in P2: add('L2.E2.OVH_PRODUK', ix(p=p), t, CO2[t][p]['ovh'])
    for p in P2: add('L2.E2.HPP_UNIT', ix(p=p), t, CO2[t][p]['cpp'])
    for p in P2: add('L2.E2.HPP', ix(p=p), t, CO2[t][p]['hpp'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
rinci_ids = [r['id'] for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8'))]
assert set(rinci_ids) == {r[0] for r in RI}, set(rinci_ids) ^ {r[0] for r in RI}
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris')
