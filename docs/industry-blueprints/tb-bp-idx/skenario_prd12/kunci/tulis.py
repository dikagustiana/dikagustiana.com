# Menulis kunci.csv dan kunci_rinci.csv PRD-12 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd12/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {k_: F(0) for k_ in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'kot', 'pot', 'kl', 'ret', 'pd_ik', 'hpp_p', 'idle', 'afk',
                           'hpp_ik', 'kirim', 'komisi', 'promosi', 'listing', 'bck', 'bunga_ki', 'bunga_rk', 'bunga_sewa', 'pdpt_bunga',
                           'laba_lepas', 'lain_in', 'imbal', 'amort', 'dt_beban')}
cum_ga = {k_: F(0) for k_ in GA_IDS}
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.ATK_DASAR': 'GA_ATK'}
for i, t in enumerate(T):
    x = R[t]
    for k_ in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik', 'kirim', 'komisi', 'promosi',
               'listing', 'bck', 'bunga_ki', 'bunga_rk', 'pdpt_bunga', 'laba_lepas', 'lain_in', 'imbal', 'dt_beban'):
        cum[k_] += x[k_]
    cum['bunga_sewa'] += LS[t]['bunga']; cum['amort'] += PP[t]['amort']
    for k_ in ('kot', 'pot', 'kl', 'ret'): cum[k_] += sum(v[k_] for v in x['rev'].values())
    for k_ in GA_IDS: cum_ga[k_] += x['ga'][k_]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['dt_beban'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'], 'MODAL': -x['modal'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'],
        'PDPT_SAMPINGAN': -cum['pd_ik'], 'HPP': cum['hpp_p'], 'IDLE': cum['idle'], 'BIAYA_DISERAP': -sum(DISERAP[t_]['tot'] for t_ in T[:i + 1]), 'AFKIR': cum['afk'],
        'HPP_IKUTAN': cum['hpp_ik'], 'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'],
        'LISTING': cum['listing'], 'CKPN_BEBAN': cum['bck'], 'BUNGA_BANK': cum['bunga_ki'] + cum['bunga_rk'],
        'BUNGA_SEWA': cum['bunga_sewa'], 'PDPT_BUNGA': -cum['pdpt_bunga'], 'LABA_JUAL_ASET': -cum['laba_lepas'],
        'LAIN_LAIN': -cum['lain_in'], 'PAJAK_KINI': cum['pph'], 'IMBALAN': cum['imbal'], 'AMORT_PREPAID': cum['amort']}
    for k_, a_ in GA_AKUN.items(): akun[a_] = cum_ga[k_]
    _k = list(akun); _n = _k.index('MODAL') + 1   # akun neraca ditulis lebih dulu, sampai MODAL
    NER_AK = {k_: akun[k_] for k_ in _k[:_n]}; LR_AK = {k_: akun[k_] for k_ in _k[_n:]}
    # akun laba rugi yang sengaja tidak ditulis di kunci sejak semula: dihitung hanya untuk kontrol
    for t_ in T[:i + 1]:
        q = CO[t_]['_']; sd = lambda f_: sum(SD[t_][k][f_] for k in K)
        for a_, v_ in {'ENERGI': R[t_]['energi'], 'OVERHEAD (tujuh akun OVH_)': R[t_]['pool_tunai'], 'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': sd('upah_hb'),
                       'THR': sd('thr'), 'BONUS': sd('bon'), 'BPJS (lima akun)': sd('bpjs'), 'PENY': sum(FA[t_][a]['peny'] for a in A),
                       'PENY_ROU': LS[t_]['peny'], 'JUAL_KHUSUS': R[t_]['olah_ik'], 'PAJAK_TANGGUHAN': R[t_]['dt_beban'],
                       'JASA_MANAJEMEN': R[t_]['bersama'], 'PROVISI_BEBAN': R[t_]['prov_beban']}.items():
            LR_AK[a_] = LR_AK.get(a_, F(0)) + v_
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
    assert all(cum_ga[k_] == 0 for k_ in GA_IDS if k_ not in GA_AKUN)
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; Lg = SD[t]['LANGSUNG']
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
        kr('L2.E3.INPUT_UNIT', ix(p=p), t, PR[t][p]['input'])
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S:
        kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s]); kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for s in S:
        kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    kr('L2.E3.UPAH_VARIABEL', '', t, Lg['upah_hb'])
    for b in B:
        k = IK[t][b]
        kr('L2.E3.VOL_IKUTAN', ix(b=b), t, k['bentuk']); kr('L2.E3.NRV_IKUTAN', ix(b=b), t, k['nrv'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, CO[t][p]['kredit'])
    for b in B:
        k = IK[t][b]
        kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=b), t, k['ju']); kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, k['pdpt'])
        kr('L2.E3.HPP_IKUTAN', ix(b=b), t, k['hpp']); kr('L2.E3.SALDO_IKUTAN', ix(b=b), t, k['ev'])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, h['h'])
        kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp']); kr('L2.E3.SALDO_BAHAN', ix(m=m), t, h['ev'])
    for p in P:
        for m in M: kr('L2.E3.BIAYA_BAHAN', ix(p=p, m=m), t, CO[t][p]['bahan_m'][m])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    for p in P: kr('L2.E3.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    kr('L2.E3.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E3.POOL_AIR_GERAK', '', t, c_['gerak']['air dan utilitas'])
    kr('L2.E3.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    kr('L2.E3.POOL_TUNAI', '', t, x['pool_tunai'])
    for p in P: kr('L2.E3.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1']); kr('L2.E3.HPP', ix(p=p), t, c['hpp'])
        kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: rd(OUT + '/' + f)
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for id_, d in ISI.items():
    assert id_ in di, id_
    for (idx, per) in d:
        dims = [x_ for x_ in di[id_]['dimensi'].split(',') if x_ and x_ != '-']
        got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
        assert got == dims, (id_, got, dims)
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [x_ for x_ in prr[id_]['dimensi'].split(',') if x_ and x_ != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
# basis upah isian sama dengan atribut anggota
for s in S: assert raw('L2.E3.BASIS_UPAH', ix(s=s)) == BASIS[s], s
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI',
         'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         'L1.13.AKUM_OCI': 'AKUM_OCI'}
ASET_AKUN = {'KAS', 'PIUTANG', 'PERS_BAHAN', 'PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN', 'ASET_TETAP', 'ADP', 'ROU', 'PREPAID', 'ASET_PAJAK_TANGGUHAN'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa:
        a_ = mapsa[id_]; sa_sum[a_] = sa_sum.get(a_, 0) + (v if a_ in ASET_AKUN else -v)
    else:
        assert v == 0 or id_.endswith('_UNIT'), id_
for a_ in set(sa_sum) | set(TB0): assert sa_sum.get(a_, 0) == TB0.get(a_, 0), (a_, sa_sum.get(a_), TB0.get(a_))
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x {len(T)} + {len(akun)} akun x {len(T)})', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('tb_awal jumlah', sum(TB0.values()), '| identitas:', len(periksa()), 'butir, semua nol')
