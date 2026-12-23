# Menulis kunci.csv dan kunci_rinci.csv PRD-16 dari hitung.py (hitung tangan penyusun kunci). masukan/ TIDAK disentuh.
exec(open('/home/claude/skenario_prd16/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- pemeriksaan tb_awal lawan saldo_awal (hanya baca)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI',
         'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS',
         'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN',
         'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L2.E3.SALDO_ASET_KONTRAK': 'K3_ASET_KONTRAK', 'L2.E3.SALDO_LIAB_KONTRAK': 'K3_LIAB_KONTRAK'}
KREDIT_AKUN = {'CKPN', 'AKUM', 'LIAB_SEWA', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'UTANG_USAHA', 'UTANG_LAIN', 'UTANG_GAJI', 'UTANG_BPJS',
               'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'SALDO_LABA', 'AKUM_OCI', 'K3_LIAB_KONTRAK'}
sa_sum = {}
for (id_, idx), x in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], F(0)) + x
    else: assert x == 0 or id_ in ('L2.E3.STOK_UNIT', 'L2.E3.STOK_JADI_UNIT', 'L2.E3.STOK_IKUTAN_UNIT'), id_
for a, x in sa_sum.items():
    assert TB0.get(a, F(0)) == (-x if a in KREDIT_AKUN else x), (a, TB0.get(a), x)
for a in TB0: assert a in sa_sum, a
assert sum(TB0.values()) == 0

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, x): cum[k_] = cum.get(k_, F(0)) + x
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    acc('ppn_k', x['ppn_k']); acc('setor', x['setor']); acc('ppn_m', x['ppn_m']); acc('pph', x['pph']); acc('pph25', x['pph25'] + x['pph29'])
    for k_ in ('kot', 'pot', 'kl', 'ret'): acc(k_, sum(r_[k_] for r_ in x['rev'].values()))
    for k_ in ('prog_tot', 'pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik', 'energi', 'kirim', 'komisi', 'promosi', 'listing', 'bck', 'olah_ik',
               'imbal', 'laba_lepas', 'lain_in', 'pdpt_bunga', 'b_ptg'):
        acc(k_, x[k_])
    for g in POOL_DASAR: acc('pool:' + g, c_['pool'][g] + c_['gerak'].get(g, F(0)))
    for k_ in ('gaji', 'upah_hb', 'thr', 'bon', 'kes', 'jht', 'jkk', 'jkm', 'jp'): acc('sd:' + k_, sum(SD[t][k][k_] for k in K))
    acc('peny_fa', sum(FA[t][a]['peny'] for a in A)); acc('peny_rou', LS[t]['peny']); acc('bunga_bank', x['bunga_ki'] + x['bunga_rk'])
    acc('bunga_sewa', LS[t]['bunga']); acc('amort', PP[t]['amort'])
    for gid, gx in x['ga'].items(): acc('ga:' + gid, gx)
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': 0, 'L1.13.AKUM_OCI': O['oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # neraca: saldo akhir
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'PREPAID': x['prepaid'],
        'K3_ASET_KONTRAK': x['ak_kon'], 'K3_LIAB_KONTRAK': -x['lb_kon'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'], 'MODAL': -O['modal'],
        # laba rugi: kumulatif sejak Januari, debit positif, kredit negatif (KEBIJAKAN O.2)
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'],
        'K3_PDPT_PROGRES': -cum['prog_tot'], 'PDPT_SAMPINGAN': -cum['pd_ik'],
        'HPP': cum['hpp_p'], 'IDLE': cum['idle'], 'BIAYA_DISERAP': -sum(DISERAP[t_]['tot'] for t_ in T[:i + 1]), 'AFKIR': cum['afk'], 'HPP_IKUTAN': cum['hpp_ik'], 'ENERGI': cum['energi'],
        'OVH_LISTRIK': cum['pool:listrik pabrik'], 'OVH_AIR': cum['pool:air dan utilitas'], 'OVH_PEML_MESIN': cum['pool:pemeliharaan mesin'],
        'OVH_PEML_BANG': cum['pool:pemeliharaan bangunan'], 'OVH_RT_PABRIK': cum['pool:rumah tangga pabrik'],
        'OVH_MUTU': cum['pool:mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': cum['pool:asuransi pabrik'],
        'GAJI_POKOK': cum['sd:gaji'], 'UPAH_HARIAN': cum['sd:upah_hb'], 'THR': cum['sd:thr'], 'BONUS': cum['sd:bon'],
        'BPJS_KES': cum['sd:kes'], 'BPJS_JHT': cum['sd:jht'], 'BPJS_JKK': cum['sd:jkk'], 'BPJS_JKM': cum['sd:jkm'], 'BPJS_JP': cum['sd:jp'],
        'IMBALAN': cum['imbal'], 'PENY': cum['peny_fa'], 'PENY_ROU': cum['peny_rou'],
        'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'], 'CKPN_BEBAN': cum['bck'], 'JUAL_KHUSUS': cum['olah_ik'],
        'AMORT_PREPAID': cum['amort'], 'LABA_JUAL_ASET': -cum['laba_lepas'], 'LAIN_LAIN': -cum['lain_in'],
        'BUNGA_BANK': cum['bunga_bank'], 'BUNGA_SEWA': cum['bunga_sewa'], 'PDPT_BUNGA': -cum['pdpt_bunga'], 'PAJAK_KINI': cum['pph']}
    for gid in GA: akun[GA_AKUN[gid]] = cum['ga:' + gid]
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
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P: kr('L2.E3.INPUT_UNIT', ix(p=p), t, PR[t][p]['input'])
    for p in P: kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S:
        kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s]); kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
        kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for p in P:
        kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p]); kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    for b in B:
        k_ = IK[t][b]
        kr('L2.E3.VOL_IKUTAN', ix(b=b), t, k_['bentuk']); kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=b), t, k_['ju'])
        kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, k_['pdpt']); kr('L2.E3.HPP_IKUTAN', ix(b=b), t, k_['hpp'])
        kr('L2.E3.SALDO_IKUTAN', ix(b=b), t, k_['ev'])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, h['h'])
        kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp']); kr('L2.E3.SALDO_BAHAN', ix(m=m), t, h['ev'])
    kr('L2.E3.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_var'])
    kr('L2.E3.POOL_GERAK_TOTAL', '', t, c_['gerak_tot'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, c['kredit']); kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot'])
        kr('L2.E3.UPAH_PRODUK', ix(p=p), t, c['upah']); kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh'])
        kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya']); kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1'])
        kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp']); kr('L2.E3.HPP', ix(p=p), t, c['hpp'])
        kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
        kr('L3.PRD16.GAS_EFEKTIF', ix(p=p), t, GAS_EF[t][p])
        for cc in C:
            kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
            kr('L3.PRD16.HARGA_DAFTAR', ix(p=p, c=cc), t, HD[t][(p, cc)])
    for cc in C:
        k_ = x['kon'][cc]
        kr('L2.E3.TERMIN_BULAN', ix(c=cc), t, k_['termin']); kr('L2.E3.PDPT_PROGRES', ix(c=cc), t, k_['prog'])
        kr('L2.E3.SALDO_ASET_KONTRAK', ix(c=cc), t, k_['ak']); kr('L2.E3.SALDO_LIAB_KONTRAK', ix(c=cc), t, k_['lb'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: rd(OUT + '/' + f)
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
def dims_of(r): return [d for d in r['dimensi'].split(',') if d and d != '-']
for (id_, idx), d in ISI.items():
    assert id_ in di, id_
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims_of(di[id_]), (id_, got)
ps = {r['id']: r for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA:
    assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(a['dimensi'], a['anggota']) for a in ANG}
for id_, idx, t, val in KR:
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims_of(prr[id_]), (id_, got)
    for kv in (idx.split('|') if idx else []):
        dd, vv = kv.split('=', 1); assert (dd, vv) in angset, (id_, kv)
# kelengkapan: tiap id rinci x semua kombinasi anggota x 3 bulan
for id_, r in prr.items():
    n_ = 1
    for dd in dims_of(r): n_ *= len([a for a in ANG if a['dimensi'] == dd])
    assert sum(1 for q in KR if q[0] == id_) == n_ * len(T), id_
bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x {len(T)} + {len(akun)} akun x {len(T)})', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
