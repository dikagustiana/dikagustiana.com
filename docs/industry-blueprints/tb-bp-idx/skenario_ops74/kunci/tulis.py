# Menulis kunci.csv dan kunci_rinci.csv OPS-74 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops74/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def Wr(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH8 = {G4: 'K8_OVH_PEML_ALAT', G5: 'K8_OVH_KENDARAAN', G6: 'K8_OVH_LISENSI', G7: 'K8_OVH_UTIL_OPS', G8: 'K8_OVH_ASURANSI_OPS',
        G9: 'K8_OVH_PELATIHAN', G10: 'K8_OVH_PEML_FASILITAS'}
OVH10 = {Q5: 'K14_OVH_PUSAT_DATA', Q6: 'K14_OVH_KEAMANAN', Q7: 'K14_OVH_PEML_PLATFORM', Q8: 'K14_OVH_ASURANSI'}
def Es(t, f): return sum(E[t][oc][f] for oc in OC)
PPN0, PPH0 = S0('L1.13.SALDO_PPN'), S0('L1.13.UTANG_PPH')
for i, t in enumerate(T):
    x = R[t]; c8 = CO8[t]['_']; c10 = CO10[t]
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
    r8 = [REV8[t][pc] for pc in REV8[t]]
    akun = {
        # akun neraca: saldo akhir (debit +, kredit -)
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(PPN0 + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(PPH0 + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', x['pph25']),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        'K8_ASET_KONTRAK': x['ak8'], 'K8_LIAB_MUKA': -x['lk8'], 'K8_UM_DINAS': c8['umd'], 
        'K8_PERS_HABIS': c8['pers'], 'K18_ASET_PENGEMBANGAN': DV[t]['saldo'],
        'K14_PERS_PERANGKAT': c10['pers'], 'K14_ASET_PERANGKAT': c10['nb_pr'], 'K14_ASET_PL_DEV': TK[t]['dev'],
        'K14_ASET_PL_SIAP': TK[t]['siap'], 'K14_ASET_KOMISI': x['kom10'], 'K14_ASET_BELUM_TAGIH': x['blm10'],
        'K14_ASET_BUNDEL': x['bund10'], 'K14_LIAB_MUKA': -x['muka10'], 'K14_LIAB_AKTIVASI': -x['akt10'],
        'K14_UTANG_PUNGUTAN': -PUNG[t]['saldo'], 'K14_PROVISI_GARANSI': -GR[t]['gar'], 'K14_PROVISI_RUGI': -GR[t]['rug'],
        # akun laba rugi: kumulatif sejak Januari (debit +, kredit -), sebelum eliminasi internal (O.2)
        'K8_PDPT_JASA': -acc('kot8', sum(v['kot'] for v in r8)), 'POTONGAN': acc('disk8', sum(v['disk'] for v in r8)),
        'K8_POT_SLA': acc('sla8', sum(v['sla'] for v in r8)), 'K8_PDPT_ULANG': -acc('ulang', x['tagih_dinas']),
        'K8_DINAS': acc('dinas', c8['dinas']), 'K8_SUBKON': acc('sub', c8['sub']), 'K8_LAIN': acc('blain', c8['blain']),
        'K8_BENCH': acc('bench', c8['bench']),
        'K8_HPP': acc('bahan8', sum(INV8[t][m]['nilai_pakai'] for m in M)),                # rev 10: nilai bahan dipakai saja
        'KAPITALISASI_BIAYA': -acc('kapbiaya', TK[t]['kap_t'] + DV[t]['kap']),            # rev 10: E10 + E8, kredit
        'K18_BEBAN_AMORT_PENGEMBANGAN': acc('amortdev', DV[t]['amort']),
        'JUAL_KHUSUS': acc('khusus', c8['jual']), 'IDLE': acc('idle', c8['idle'] + c10['idle']), 'VARIANS': 0,
        'K14_PDPT_LANGGANAN': -acc('tetap', Es(t, 'tetap')), 'K14_PDPT_PEMAKAIAN': -acc('pakai', Es(t, 'pakai')),
        'K14_PDPT_KOMPENSASI': -acc('komp', Es(t, 'komp')), 'K14_PDPT_LISENSI': -acc('lis', Es(t, 'pdpt_lis')),
        'K14_PDPT_PEMELIHARAAN': -acc('pemel', Es(t, 'pemel')), 'K14_PDPT_PERANGKAT': -acc('pr', Es(t, 'pdpt_pr')),
        'K14_POT_BUNDEL': acc('realis', Es(t, 'realis')), 'K14_PDPT_AKTIVASI': -acc('aktp', Es(t, 'akt_pdpt')),
        'K14_PDPT_KEDALUWARSA': -acc('kedal', Es(t, 'kedal')), 'K14_POT_DISKON': acc('disk10', Es(t, 'diskon')),
        'K14_POT_SLA': acc('sla10', Es(t, 'sla')),
        'K14_HPP_PEMAKAIAN': acc('bpakai', sum(BP[t][o]['pakai'] for o in O)),
        'K14_HPP_DUKUNGAN': acc('bdukung', sum(BP[t][o]['dukung'] for o in O)), 'K14_HPP_PASOKAN': acc('pasok', PAS[t]['biaya']),
        'K14_HPP_PERANGKAT': acc('hpppr', c10['hpp_pr']), 'K14_PENY_PERANGKAT': acc('penypr', c10['peny_pr']),
        'K14_AMORT_PL': acc('amortpl', TK[t]['amort']), 'K14_BEBAN_GARANSI': acc('gar', GR[t]['beban']),
        'K14_HPP_PUNGUTAN': acc('pung', PUNG[t]['tot']), 'K14_HPP_RUGI': acc('rugi', GR[t]['tambah']), 'K14_HPP_KARTU': 0,
        'K14_BEBAN_RD': acc('rd', TK[t]['rd_t']), 'K14_KOMISI_AMORT': acc('komam', c10['kom_am']),
        'K14_KOMISI_PERP': acc('komperp', c10['kom_perp']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'PROMOSI': acc('promosi', x['promosi']), 'CKPN_BEBAN': acc('bck', x['bck']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']), 'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']),
        'PDPT_BUNGA': -acc('pbunga', x['pbunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lainin']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']), 'LISTING': acc('listing', x['listing']),
        'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g, ak in OVH8.items(): akun[ak] = acc(ak, c8['pool'][g] + c8['gerak'].get(g, 0))
    for g, ak in OVH10.items(): akun[ak] = acc(ak, c10['pool'][g] + c10['gerak'].get(g, 0))
    GAK = {g: 'GA_' + g for g in GA_ITEMS}
    for g, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][g])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang neraca saldo: jumlah baris AKUN (tanpa reklasifikasi IDLE, K8_BENCH, K14_BEBAN_RD)
    # - saldo laba pembuka + dividen kumulatif = 0
    tb = (sum(F(v) for k_, v in akun.items() if k_ not in ('IDLE', 'K8_BENCH', 'K14_BEBAN_RD'))
          - S0('L1.13.SALDO_LABA') + sum(V('L1.13.DIVIDEN', tt) for tt in T[:i + 1]))
    assert tb == 0, (t, float(tb))
    # O.2: jumlah akun laba rugi TB = -(laba bersih kumulatif) + IDLE + K8_BENCH + K14_BEBAN_RD
    jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('pendapatan', 'beban'))
    assert lr == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'] + akun['K14_BEBAN_RD'], (t, float(lr))
Wr(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KRW = []
def kr(id_, idx, t, v): KRW.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    c8 = CO8[t]['_']; c10 = CO10[t]; j = JM[t]
    for r in RR: kr('L2.E8.JAM_TERSEDIA', ix(r=r), t, TN[t][r]['reg'])
    for p in P: kr('L2.E8.VOL_KERJA_P', ix(p=p), t, VP[t][p]['kerja'])
    for p in P:
        for c in C: kr('L2.E8.PDPT_NETO', ix(p=p, c=c), t, REV8[t][(p, c)]['neto'])
    for p in P: kr('L2.E8.PDPT_TAGIH_DINAS', ix(p=p), t, DL[t][p]['tagih'])
    for c in C: kr('L2.E8.ASET_BELUM_TAGIH', ix(c=c), t, KT[t][c]['ak'])
    for c in C: kr('L2.E8.DIAKUI_DARI_MUKA', ix(c=c), t, KT[t][c]['diakui'])
    for c in C: kr('L2.E8.TAGIHAN', ix(c=c), t, KT[t][c]['tagihan'])
    for r in RR: kr('L2.E8.JAM_DIBUTUHKAN', ix(r=r), t, j['r'][r]['butuh'])
    kr('L2.E8.UTIL_PENENTU', '', t, j['upen']); kr('L2.E8.TERSERAP_PCT', '', t, j['serap'])
    for m in M: kr('L2.E8.HARGA_RATA', ix(m=m), t, INV8[t][m]['avg'])
    kr('L2.E8.KAPITAL_PENGEMBANGAN', '', t, DV[t]['kap']); kr('L2.E8.AMORT_PENGEMBANGAN', '', t, DV[t]['amort'])
    kr('L2.E8.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'])
    for p in P: kr('L2.E8.OVH_GERAK', ix(p=p), t, CO8[t][p]['ovh_gerak'])
    kr('L2.E8.IDLE', '', t, c8['idle'])
    for p in P: kr('L2.E8.UPAH_PRODUK', ix(p=p), t, CO8[t][p]['upah'])
    kr('L2.E8.BENCH', '', t, c8['bench'])
    for c in C: kr('L2.E8.IF_DASAR_PPN', ix(c=c), t, KT[t][c]['dasar_ppn'])
    for p in P: kr('L2.E8.HPP', ix(p=p), t, CO8[t][p]['hpp'])
    kr('L2.E8.IF_PDPT_INTERNAL', '', t, c8['internal'])
    for fld, id_ in [('tagih', 'PEL_TAGIH'), ('pakai', 'PDPT_PAKAI'), ('komp', 'PDPT_KOMPENSASI'), ('pemel', 'PDPT_PEMELIHARAAN'),
                     ('pdpt_pr', 'PDPT_PERANGKAT'), ('bundel', 'ASET_BUNDEL'), ('akt_pdpt', 'PDPT_AKTIVASI'), ('neto', 'PDPT_NETO'),
                     ('muka', 'SALDO_MUKA'), ('tagihan', 'TAGIH'), ('kom', 'ASET_KOMISI'), ('pung', 'PUNGUTAN')]:
        for (o, c) in OC: kr('L2.E10.' + id_, ix(o=o, c=c), t, E[t][(o, c)][fld])
    for v in VV: kr('L2.E10.HPP_PERANGKAT', ix(v=v), t, DEV[t][v]['hpp'])
    for v in VV: kr('L2.E10.ASET_PERANGKAT', ix(v=v), t, DEV[t][v]['nb'])
    kr('L2.E10.KAPITAL_TOTAL', '', t, TK[t]['kap_t']); kr('L2.E10.RD_TOTAL', '', t, TK[t]['rd_t'])
    kr('L2.E10.ASET_PL_SIAP', '', t, TK[t]['siap'])
    for o in O: kr('L2.E10.OVH_PLAN', ix(o=o), t, c10['ovh'][o])
    kr('L2.E10.IDLE', '', t, c10['idle'])
Wr(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KRW)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for id_ in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for id_ in SA: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
assert all(('AKUN:' + a) in kpos for a in TB0 if a != 'SALDO_LABA'), [a for a in TB0 if 'AKUN:' + a not in kpos]
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KRW}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
from collections import Counter
nd = {'r': len(RR), 'p': len(P), 'c': len(C), 'm': len(M), 'o': len(O), 'v': len(VV)}
cnt = Counter(r[0] for r in KRW)
for id_, n_ in cnt.items():
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= nd[d]
    assert n_ == want, (id_, n_, want)
    for r in KRW:
        if r[0] == id_:
            got = [kv.split('=')[0] for kv in r[1].split('|')] if r[1] else []
            assert got == dims, (id_, got, dims)
# tb_awal selaras dengan saldo_awal (akun yang punya baris SALDO)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': '-CKPN', 'L2.E8.SALDO_BAHAN': 'K8_PERS_HABIS',
         'L2.E8.ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', 'L2.E8.PDPT_MUKA': '-K8_LIAB_MUKA', 'L2.E8.UM_DINAS': 'K8_UM_DINAS',
         'L2.E8.SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L2.E10.ASET_BUNDEL': 'K14_ASET_BUNDEL', 'L2.E10.SALDO_AKTIVASI': '-K14_LIAB_AKTIVASI', 'L2.E10.SALDO_MUKA': '-K14_LIAB_MUKA',
         'L2.E10.ASET_BELUM_TAGIH': 'K14_ASET_BELUM_TAGIH', 'L2.E10.ASET_KOMISI': 'K14_ASET_KOMISI',
         'L2.E10.SALDO_PUNGUTAN': '-K14_UTANG_PUNGUTAN', 'L2.E10.SALDO_PERANGKAT': 'K14_PERS_PERANGKAT',
         'L2.E10.ASET_PERANGKAT': 'K14_ASET_PERANGKAT', 'L2.E10.ASET_PL_SIAP': 'K14_ASET_PL_SIAP', 'L2.E10.ASET_PL_DEV': 'K14_ASET_PL_DEV',
         'L2.E10.SALDO_GARANSI': '-K14_PROVISI_GARANSI', 'L2.E10.PROVISI_RUGI': '-K14_PROVISI_RUGI',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': '-AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': '-UTANG_BANK', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': '-LIAB_SEWA', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': '-AKRUAL', 'L1.12.PROVISI': '-PROVISI',
         'L1.14.UTANG_BAHAN': '-UTANG_USAHA', 'L1.14.UTANG_LAIN': '-UTANG_LAIN', 'L1.9.UTANG_GAJI': '-UTANG_GAJI',
         'L1.9.UTANG_BPJS': '-UTANG_BPJS', 'L1.9.UTANG_THR': '-UTANG_THR', 'L1.9.UTANG_BONUS': '-UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': '-LIAB_IMBALAN', 'L1.13.UTANG_PPH': '-UTANG_PPH', 'L1.13.SALDO_PPN': '-UTANG_PPN',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': '-MODAL', 'L1.13.SALDO_LABA': '-SALDO_LABA',
         'L1.13.AKUM_OCI': '-AKUM_OCI'}
sa_sum = defaultdict(F)
for id_, d in SA.items():
    if id_ in mapsa:
        a = mapsa[id_]; sg = -1 if a.startswith('-') else 1
        sa_sum[a.lstrip('-')] += sg * sum(v for v in d.values() if not isinstance(v, str))
selaras = {a: (sa_sum[a], TB0.get(a, F(0))) for a in set(sa_sum) | set(TB0) if sa_sum[a] != TB0.get(a, F(0))}
assert not selaras, selaras
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(KU)//3 - len(pl)} akun x 3)', '| kunci_rinci.csv', len(KRW), '| id rinci', len(krid))
print('pemeriksaan:', len(periksa()), 'identitas nol; tb_awal = 0 dan selaras saldo_awal; neraca saldo dari baris AKUN nol tiap bulan')
