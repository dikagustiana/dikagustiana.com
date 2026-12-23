# Menulis kunci.csv dan kunci_rinci.csv PRD-19 dari hitung.py (hitung tangan penyusun kunci). masukan/ TIDAK disentuh.
exec(open('/home/claude/skenario_prd19/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v_}' for k, v_ in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
CUM_KEYS = ['ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29', 'kot', 'pot', 'kl', 'ret', 'pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik',
            'energi', 'gaji', 'upah_harian', 'thr', 'bon', 'imbal', 'peny_fa', 'peny_rou', 'kirim', 'komisi', 'promosi', 'listing',
            'bck', 'olah_ik', 'amort', 'jasa_man', 'laba_lepas', 'lain_in', 'prov_beban', 'pdpt_bunga', 'bunga_bank', 'bunga_sewa']
cum = {k: F(0) for k in CUM_KEYS}
cum.update({'OVH:' + g: F(0) for g in POOL_DASAR}); cum.update({'BPJS:' + g: F(0) for g in BPJS_PROG})
cum.update({'GA:' + g: F(0) for g in GA_ID})
OVH_AKUN = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
            'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan sanitasi': 'OVH_MUTU',
            'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
GA_AKTIF = [g for g in GA_ID if GA[g]]
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    for k_ in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29', 'pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik', 'energi', 'imbal',
               'peny_fa', 'kirim', 'komisi', 'promosi', 'listing', 'bck', 'olah_ik', 'jasa_man', 'laba_lepas', 'lain_in',
               'prov_beban', 'pdpt_bunga'):
        cum[k_] += x[k_]
    for k_ in ('kot', 'pot', 'kl', 'ret'): cum[k_] += sum(r[k_] for r in x['rev'].values())
    cum['gaji'] += sum(SD[t][k]['gaji'] for k in K)
    cum['upah_harian'] += sum(SD[t][k]['upah_hb'] for k in K)
    cum['thr'] += sum(SD[t][k]['thr'] for k in K); cum['bon'] += sum(SD[t][k]['bon'] for k in K)
    for g in BPJS_PROG: cum['BPJS:' + g] += sum(SD[t][k]['bp'][g] for k in K)
    for g in POOL_DASAR: cum['OVH:' + g] += c_['pool'][g] + c_['gerak'].get(g, 0)
    for g in GA_ID: cum['GA:' + g] += x['ga'][g]
    cum['peny_rou'] += LS[t]['peny']; cum['amort'] += PP[t]['amort']
    cum['bunga_bank'] += x['bunga_ki'] + x['bunga_rk']; cum['bunga_sewa'] += LS[t]['bunga']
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
    akun = {
        # akun neraca: saldo akhir (debit +, kredit -); PPN dan PPh disajikan bruto per akun (KONTRAK butir 9)
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'], 'MODAL': -x['modal'],
        # akun laba rugi: kumulatif sejak Januari (KEBIJAKAN O.2)
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'], 'PDPT_SAMPINGAN': -cum['pd_ik'],
        'HPP': cum['hpp_p'], 'AFKIR': cum['afk'], 'IDLE': cum['idle'], 'BIAYA_DISERAP': -sum(DISERAP[t_]['tot'] for t_ in T[:i + 1]), 'VARIANS': 0, 'HPP_IKUTAN': cum['hpp_ik'],
        'ENERGI': cum['energi'], 'GAJI_POKOK': cum['gaji'], 'UPAH_HARIAN': cum['upah_harian'], 'THR': cum['thr'], 'BONUS': cum['bon'],
        'IMBALAN': cum['imbal'], 'PENY': cum['peny_fa'], 'PENY_ROU': cum['peny_rou'], 'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'],
        'PROMOSI': cum['promosi'], 'LISTING': cum['listing'], 'CKPN_BEBAN': cum['bck'], 'JUAL_KHUSUS': cum['olah_ik'],
        'AMORT_PREPAID': cum['amort'], 'JASA_MANAJEMEN': cum['jasa_man'], 'LABA_JUAL_ASET': -cum['laba_lepas'],
        'LAIN_LAIN': -cum['lain_in'], 'PROVISI_BEBAN': cum['prov_beban'], 'PDPT_BUNGA': -cum['pdpt_bunga'],
        'BUNGA_BANK': cum['bunga_bank'], 'BUNGA_SEWA': cum['bunga_sewa'], 'PAJAK_KINI': cum['pph']}
    for g in POOL_DASAR: akun[OVH_AKUN[g]] = cum['OVH:' + g]
    for g in BPJS_PROG: akun['BPJS_' + g] = cum['BPJS:' + g]
    for g in GA_AKTIF: akun['GA_' + g] = cum['GA:' + g]
    _k = list(akun); _n = _k.index('MODAL') + 1   # akun neraca ditulis lebih dulu, sampai MODAL
    NER_AK = {k_: akun[k_] for k_ in _k[:_n]}; LR_AK = {k_: akun[k_] for k_ in _k[_n:]}
    # revisi 11: kontrol TB (bagian O), atas pecahan penuh
    lb_kum = sum(R[t_]['lb'] for t_ in T[:i + 1])
    s_ner = sum(NER_AK.values()) - x['sl']   # saldo laba tidak ditulis di kunci, ikut dijumlah di sini
    s_lr = sum(LR_AK.values()) - LR_AK['IDLE']
    assert s_ner == 0, (t, 'akun neraca', float(s_ner))
    assert s_lr + lb_kum == 0, (t, 'akun laba rugi selain IDLE', float(s_lr + lb_kum))
    print(t, 'akun neraca', s_ner, '| laba rugi selain IDLE', rnd(s_lr), '= - laba kumulatif', rnd(lb_kum), '| IDLE', rnd(LR_AK['IDLE']),
          '| BIAYA_DISERAP', rnd(LR_AK['BIAYA_DISERAP']))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, val): KR.append([id_, idx, t, f"{float(F(val)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; k = IK[t]
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P: kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S: kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for s in S: kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
    for s in S: kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    for p in P: kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E3.VOL_IKUTAN', ix(b=BIK), t, k['bentuk'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT[t][p])
    kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=BIK), t, k['ju'])
    kr('L2.E3.PDPT_IKUTAN', ix(b=BIK), t, k['pdpt'])
    kr('L2.E3.HPP_IKUTAN', ix(b=BIK), t, k['hpp'])
    kr('L2.E3.SALDO_IKUTAN', ix(b=BIK), t, k['ev'])
    for m in M: kr('L2.E3.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: kr('L2.E3.HARGA_BAHAN', ix(m=m), t, BH[t][m]['h'])
    for m in M: kr('L2.E3.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: kr('L2.E3.HARGA_RATA', ix(m=m), t, BH[t][m]['avg'])
    for m in M: kr('L2.E3.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E3.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'] + SD[t]['LANGSUNG']['borong'])
    for p in P: kr('L2.E3.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    kr('L2.E3.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E3.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    for p in P: kr('L2.E3.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs'])
    kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1']); kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp'])
        kr('L2.E3.HPP', ix(p=p), t, c['hpp']); kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
    for p in P:
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
    for p in P:
        kr('L3.PRD19.REND_STOCK', ix(p=p), t, REND_STOCK[p]); kr('L3.PRD19.JAM_MESIN_KERTAS', ix(p=p), t, JMK[p])
        kr('L3.PRD19.BBM_TON', ix(p=p), t, BBM_TON[p]); kr('L3.PRD19.RESEP_KERTAS', ix(p=p), t, RESEP_KERTAS[p])
    for p in P:
        for cc in C: kr('L3.PRD19.HARGA_DAFTAR', ix(p=p, c=cc), t, HDAFTAR[(p, cc)])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for id_, idx, t, val in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d, vv = kv.split('=', 1); assert (d, vv) in angset, (id_, kv)
assert len(KR) == len({(r[0], r[1], r[2]) for r in KR})
bad = [(t, n, float(vv)) for t, n, vv in periksa() if vv != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
