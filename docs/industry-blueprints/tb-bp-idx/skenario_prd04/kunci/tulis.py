# Menulis kunci.csv dan kunci_rinci.csv PRD-04 dari hitung.py (hitung tangan penyusun kunci). Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_prd04/kunci/hitung.py').read())

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(*pairs): return '|'.join(f'{k}={v}' for k, v in pairs)

# ---------------------------------------------------------------- kunci.csv
ZERO_BS = ['PIUTANG_TALANGAN', 'UM_BELI', 'UM_JUAL', 'PROVISI', 'ASET_PAJAK_TANGGUHAN', 'AKUM_OCI', 'UTANG_PPH_FINAL',
           'DERIVATIF', 'KAS_DIBATASI_LAIN', 'PENYISIHAN_PERS', 'K18_PERS_PITA', 'K18_UTANG_CUKAI', 'K18_UTANG_PAJAK_ROKOK',
           'K18_PROVISI_GARANSI', 'K18_ASET_PENGEMBANGAN', 'K18_KEMASAN_BEREDAR', 'K18_JAMINAN_KEMASAN', 'K20_LIAB_DISKON',
           'K20_LIAB_RETUR', 'K20_PIUTANG_BRUTO', 'K20_ASET_HAK_KEMBALI', 'K20_UTANG_PPNBM', 'K20_PIUTANG_PPNBM',
           'K3_ASET_ENGINE', 'K3_PROVISI_ENGINE', 'K3_ASET_KONTRAK', 'K3_LIAB_KONTRAK', 'K3_UTANG_ROYALTI']
ZERO_LR = ['VARIANS', 'PAJAK_TANGGUHAN', 'JASA_MANAJEMEN', 'PROVISI_BEBAN', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR',
           'BEBAN_NRV', 'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_GARANSI', 'K18_BEBAN_AMORT_PENGEMBANGAN',
           'K18_BEBAN_PENY_KEMASAN', 'K18_BEBAN_HAPUS_KEMASAN', 'K18_PDPT_JAMINAN_HANGUS', 'K20_BEBAN_HAK_KEMBALI',
           'K3_DEPLESI', 'K3_BEBAN_PROVISI', 'K3_AKRESI', 'K3_ROYALTI', 'K3_PDPT_PROGRES']
OVHAK = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
         'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan sanitasi': 'OVH_MUTU',
         'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
PROGAK = {'KES': 'BPJS_KES', 'JHT': 'BPJS_JHT', 'JKK': 'BPJS_JKK', 'JKM': 'BPJS_JKM', 'JP': 'BPJS_JP'}

def arus_lr(t):
    """arus bulanan akun laba rugi (debit +, kredit -), sebelum eliminasi (O.2)"""
    x = R[t]; a = {}
    revs = list(REV3[t].values()) + list(REV2[t].values())
    a['PENJUALAN'] = -sum(r['kot'] for r in revs)
    a['POTONGAN'] = sum(r['pot'] for r in revs); a['KLAIM'] = sum(r['kl'] for r in revs); a['RETUR'] = sum(r['ret'] for r in revs)
    a['PDPT_SAMPINGAN'] = -KR3[t]['pdpt']; a['JUAL_KHUSUS'] = KR3[t]['beban']
    a['HPP'] = CO3[t]['hpp'] + CO2[t]['hpp']; a['HPP_IKUTAN'] = KR3[t]['hpp']
    a['IDLE'] = CO3[t]['_']['idle'] + CO2[t]['_']['idle']; a['AFKIR'] = CO3[t]['afk'] + CO2[t]['afk']
    a['ENERGI'] = sum(EN3[t].values()) + sum(EN2[t].values())
    for g_, ak in OVHAK.items():
        a[ak] = sum(CO[t]['_']['pool'][g_] + CO[t]['_']['gerak_g'].get(g_, 0) for CO in (CO3, CO2))
    a['GAJI_POKOK'] = sum(SD[t][k]['gaji'] for k in K); a['UPAH_HARIAN'] = SD[t]['LANGSUNG']['harian']
    a['THR'] = sum(SD[t][k]['thr'] for k in K); a['BONUS'] = sum(SD[t][k]['bon'] for k in K)
    for pr, ak in PROGAK.items(): a[ak] = sum(SD[t][k]['prog'][pr] for k in K)
    a['IMBALAN'] = x['imbal']; a['PROMOSI'] = x['promosi']; a['LISTING'] = x['listing']; a['KIRIM'] = x['kirim']
    a['KOMISI'] = x['komisi']; a['CKPN_BEBAN'] = x['bck']; a['AMORT_PREPAID'] = PP[t]['amort']
    for id_, ak in GAID.items(): a[ak] = x['ga'][id_]
    a['PENY'] = sum(FA[t][a_]['peny'] for a_ in A); a['PENY_ROU'] = LS[t]['peny']
    a['BUNGA_BANK'] = x['bunga_ki'] + x['bunga_rk']; a['BUNGA_SEWA'] = LS[t]['bunga']; a['PDPT_BUNGA'] = -x['pdpt_bunga']
    a['LABA_JUAL_ASET'] = -x['laba_lepas']; a['LAIN_LAIN'] = -g('L1.15.LAIN_LAIN', t)
    a['PAJAK_KINI'] = x['pph']
    for ak in ZERO_LR: a[ak] = F(0)
    return a

KU = []; AKUNROW = {}
cum = dict(ppn_k=F(0), setor=F(0), ppn_m=F(0), pph=F(0), pph25=F(0), pph29=F(0), div=F(0), diserap=F(0))
cum_lr = {}
for i, t in enumerate(T):
    x = R[t]
    cum['ppn_k'] += x['ppn_k']; cum['setor'] += x['setor']; cum['ppn_m'] += x['ppn_m']; cum['pph'] += x['pph']
    cum['pph25'] += x['pph25']; cum['pph29'] += x['pph29']; cum['div'] += x['div']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['ek'] - x['sl'] - x['akum_oci'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pb3'] + x['pb2'], 'PERS_WIP': x['pw'], 'PERS_JADI': x['pj'], 'PERS_IKUTAN': x['pk'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'],
        'MODAL': -(x['ek'] - x['sl'] - x['akum_oci'])}
    for ak in ZERO_BS: akun[ak] = F(0)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    lr = arus_lr(t)
    for k_, v in lr.items(): cum_lr[k_] = cum_lr.get(k_, F(0)) + v
    akun.update({k_: cum_lr[k_] for k_ in lr})
    # revisi 11 (O.2): pengurang beban, kredit = negatif, kumulatif sejak Januari
    assert sum(sum(k_) for k_ in biaya_diserap(t).values()) == biaya_diserap_uji(t), t
    cum['diserap'] += sum(sum(k_) for k_ in biaya_diserap(t).values())
    akun['BIAYA_DISERAP'] = -cum['diserap']
    # kontrol TB revisi 11 (bagian O), pecahan penuh; jenis akun dari AKUN-TB.csv, SALDO_LABA (tidak ditulis) diambil dari pos laporan
    jns = {r_['kunci']: r_['jenis'] for r_ in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    assert {jns[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
    s_ner = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('aset', 'liabilitas', 'ekuitas')) - x['sl']
    s_lr = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('pendapatan', 'beban'))
    LB_KUM = globals().get('LB_KUM', F(0)) + F(x['lb'])
    assert s_ner == 0, (t, 'neraca', float(s_ner))
    assert s_lr == -LB_KUM + akun['IDLE'], (t, 'laba rugi', float(s_lr + LB_KUM - akun['IDLE']))
    print('kontrol TB', t, '| neraca', float(s_ner), '| laba rugi', rnd(s_lr), '= -laba kumulatif', rnd(-LB_KUM), '+ IDLE', rnd(akun['IDLE']), '| BIAYA_DISERAP', rnd(akun['BIAYA_DISERAP']))
    AKUNROW[t] = akun
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    c3, c2 = CAP3[t], CAP2[t]
    kr('L3.PRD04.HARGA_SUSU_LITER', '', t, HSL[t])
    for p in P3: kr('L3.PRD04.REND_STD', ix(('p', p)), t, REND3[(p, S3[0])])
    for p in P3:
        for c in C: kr('L2.E3.PDPT_NETO', ix(('p', p), ('c', c)), t, REV3[t][(p, c)]['neto'])
    for p in P3: kr('L2.E3.VOL_PROD', ix(('p', p)), t, PR3[t][p]['prod'])
    for p in P3: kr('L2.E3.INPUT_UNIT', ix(('p', p)), t, PR3[t][p]['inp'])
    kr('L2.E3.UTIL_PENENTU', '', t, c3['umax'])
    for s in S3: kr('L2.E3.BIAYA_SHIFT', ix(('s', s)), t, c3['biaya_shift'][s])
    kr('L2.E3.UPAH_VARIABEL', '', t, UV3[t]['tot'])
    for m in M3: kr('L2.E3.BELI_RP', ix(('m', m)), t, BH3[t][m]['beli_rp'])
    for m in M3: kr('L2.E3.SALDO_BAHAN', ix(('m', m)), t, BH3[t][m]['ev'])
    for p in P3: kr('L2.E3.ENERGI', ix(('p', p)), t, EN3[t][p])
    for p in P3: kr('L2.E3.KREDIT_IKUTAN', ix(('p', p)), t, KR3[t]['kredit'][p])
    kr('L2.E3.PDPT_IKUTAN', ix(('b', KRIM)), t, KR3[t]['pdpt'])
    kr('L2.E3.HPP_IKUTAN', ix(('b', KRIM)), t, KR3[t]['hpp'])
    kr('L2.E3.IDLE', '', t, CO3[t]['_']['idle'])
    for p in P3: kr('L2.E3.OVH_PRODUK', ix(('p', p)), t, CO3[t][p]['ovh'])
    for p in P3: kr('L2.E3.UPAH_PRODUK', ix(('p', p)), t, CO3[t][p]['upah'])
    for p in P3: kr('L2.E3.BIAYA_PROD', ix(('p', p)), t, CO3[t][p]['biaya'])
    for p in P3: kr('L2.E3.HPP_UNIT', ix(('p', p)), t, CO3[t][p]['cpp'])
    for p in P3: kr('L2.E3.HPP', ix(('p', p)), t, CO3[t][p]['hpp'])
    kr('L2.E3.IF_PDPT_INTERNAL', '', t, R[t]['internal'])
    kr('L2.E3.IF_HPP', '', t, CO3[t]['if_hpp'])
    for m in M2: kr('L3.PRD04.HARGA_LANDED_E2', ix(('m', m)), t, LANDED[t][m])
    for p in P2:
        for c in C: kr('L2.E2.PDPT_NETO', ix(('p', p), ('c', c)), t, REV2[t][(p, c)]['neto'])
    for p in P2: kr('L2.E2.VOL_PROD', ix(('p', p)), t, PR2[t][p]['prod'])
    for p in P2:
        for s in S2: kr('L2.E2.INPUT_STASIUN', ix(('p', p), ('s', s)), t, PR2[t][p]['uin'][s])
    kr('L2.E2.UTIL_PENENTU', '', t, c2['umax'])
    for s in S2: kr('L2.E2.BIAYA_SHIFT', ix(('s', s)), t, c2['biaya_shift'][s])
    for p in P2: kr('L2.E2.SHIFT_PRODUK', ix(('p', p)), t, UV2[t]['shp'][p])
    kr('L2.E2.UPAH_VARIABEL', '', t, UV2[t]['tot'])
    for p in P2: kr('L2.E2.UPAH_VAR_PRODUK', ix(('p', p)), t, UV2[t]['per'][p])
    for p in P2: kr('L2.E2.UPAH_PRODUK', ix(('p', p)), t, CO2[t][p]['upah'])
    for m in M2: kr('L2.E2.PAKAI_M', ix(('m', m)), t, BH2[t][m]['use'])
    for m in M2: kr('L2.E2.BELI_RP', ix(('m', m)), t, BH2[t][m]['beli_rp'])
    for p in P2: kr('L2.E2.ENERGI', ix(('p', p)), t, EN2[t][p])
    for p in P2: kr('L2.E2.OVH_PRODUK', ix(('p', p)), t, CO2[t][p]['ovh'])
    for p in P2: kr('L2.E2.BIAYA_PROD', ix(('p', p)), t, CO2[t][p]['biaya'])
    for p in P2: kr('L2.E2.HPP_UNIT', ix(('p', p)), t, CO2[t][p]['cpp'])
    for p in P2: kr('L2.E2.HPP', ix(('p', p)), t, CO2[t][p]['hpp'])
    for p in P2: kr('L2.E2.AFKIR', ix(('p', p)), t, CO2[t][p]['afk'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for id_ in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, _) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a_ in TB0: assert a_ in akun_ok, a_
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E2.SALDO_BAHAN': 'PERS_BAHAN', 'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E2.SALDO_WIP': 'PERS_WIP',
         'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E2.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, _), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
for a_, v in TB0.items(): assert abs(sa_sum.get(a_, 0)) == abs(v), (a_, sa_sum.get(a_), v)
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
nakun = len(AKUNROW[T[0]])
print('kunci.csv', len(KU), f'baris ({len(pl)} pos x 3 + {nakun} akun x 3) | kunci_rinci.csv', len(KR), 'baris |',
      len(krid), 'id rinci | pemeriksaan', len(periksa()), 'butir semua nol')
