# Menulis kunci.csv dan kunci_rinci.csv PRD-14 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd14/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': O['oci'] + acc('oci', x['oci']),
        'L1.13.MODAL': O['modal'] + acc('setor_modal', x['setor_modal']), 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    sd = lambda key, ks=K: sum(SD[t][k][key] for k in ks)
    lr = {  # arus bulanan akun laba rugi (O.2), debit positif
        'PENJUALAN': -sum(v['kot'] for v in x['rev'].values()), 'POTONGAN': sum(v['pot'] for v in x['rev'].values()),
        'KLAIM': sum(v['kl'] for v in x['rev'].values()), 'RETUR': sum(v['ret'] for v in x['rev'].values()),
        'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'], 'IDLE': x['idle'], 'BIAYA_DISERAP': -DISERAP[t]['tot'], 'VARIANS': 0, 'HPP_IKUTAN': x['hpp_ik'],
        'ENERGI': x['energi'],
        'OVH_LISTRIK': c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik'],
        'OVH_AIR': c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': c_['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': c_['pool']['rumah tangga pabrik'],
        'OVH_MUTU': c_['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': c_['pool']['asuransi pabrik'],
        'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': SD[t]['LANGSUNG']['upah_hb'], 'THR': sd('thr'), 'BONUS': sd('bon'),
        'BPJS_KES': sd('kes'), 'BPJS_JHT': sd('jht'), 'BPJS_JKK': sd('jkk'), 'BPJS_JKM': sd('jkm'), 'BPJS_JP': sd('jp'),
        'IMBALAN': x['imbal'], 'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'JUAL_KHUSUS': x['olah_ik'],
        **{GA_AKUN[id_]: x['ga'][id_] for id_ in ('L1.10.SEWA_KANTOR_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PROFESIONAL_DASAR')},
        'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'],
        'PROVISI_BEBAN': x['prov_beban'], 'PDPT_BUNGA': -x['pdpt_bunga'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'],
        'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pt']}
    nr = {  # akun neraca: saldo akhir (bruto per akun, seperti kunci PRD-01 dan KONTRAK 9)
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -pos['L1.13.MODAL']}
    assert nr['UTANG_PPN'] + nr['PPN_MASUK'] == -x['ppn_akhir']
    assert nr['UTANG_PPH'] + nr['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in nr.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    LR_AK = {k_: acc('lr_' + k_, v) for k_, v in lr.items()}; NER_AK = nr
    # revisi 11: kontrol TB (bagian O), atas pecahan penuh
    lb_kum = sum(R[t_]['lb'] for t_ in T[:i + 1])
    s_ner = sum(NER_AK.values()) - x['sl']   # saldo laba tidak ditulis di kunci, ikut dijumlah di sini
    s_lr = sum(LR_AK.values()) - LR_AK['IDLE']
    assert s_ner == 0, (t, 'akun neraca', float(s_ner))
    assert s_lr + lb_kum == 0, (t, 'akun laba rugi selain IDLE', float(s_lr + lb_kum))
    print(t, 'akun neraca', s_ner, '| laba rugi selain IDLE', rnd(s_lr), '= - laba kumulatif', rnd(lb_kum), '| IDLE', rnd(LR_AK['IDLE']),
          '| BIAYA_DISERAP', rnd(LR_AK['BIAYA_DISERAP']))
    for k_, v in LR_AK.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
def rinci(id_, t):
    """kembalikan daftar (indeks, nilai) untuk pos rinci id_ di bulan t"""
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; k = IK[t]
    pp = lambda f: [(ix(('p', p)), f(p)) for p in P]
    ss = lambda f: [(ix(('s', s)), f(s)) for s in S]
    mm = lambda f: [(ix(('m', m)), f(m)) for m in M]
    bb = lambda v: [(ix(('b', IKB)), v)]
    return {
        'L2.E3.INPUT_STASIUN': lambda: [(ix(('p', p), ('s', s)), PR[t][p]['uin'][s]) for p in P for s in S],
        'L2.E3.VOL_PROD': lambda: pp(lambda p: PR[t][p]['prod']),
        'L2.E3.JAM_MESIN': lambda: ss(lambda s: cap['jm_s'][s]),
        'L2.E3.JAM_TERSEDIA': lambda: ss(lambda s: cap['avail'][s]),
        'L2.E3.UTIL_PENENTU': lambda: [('', cap['umax'])],
        'L2.E3.SHIFT_AKTIF': lambda: ss(lambda s: cap['shift'][s]),
        'L2.E3.BIAYA_SHIFT': lambda: ss(lambda s: cap['biaya_shift'][s]),
        'L2.E3.JAM_MESIN_P': lambda: pp(lambda p: cap['jm_p'][p]),
        'L2.E3.JAM_ORANG_P': lambda: pp(lambda p: cap['jo_p'][p]),
        'L2.E3.VOL_IKUTAN': lambda: bb(k['bentuk']),
        'L2.E3.KREDIT_IKUTAN': lambda: pp(lambda p: KREDIT[t][p]),
        'L2.E3.VOL_JUAL_IKUTAN': lambda: bb(k['ju']),
        'L2.E3.PDPT_IKUTAN': lambda: bb(k['pdpt']),
        'L2.E3.HPP_IKUTAN': lambda: bb(k['hpp']),
        'L2.E3.SALDO_IKUTAN': lambda: bb(k['ev']),
        'L2.E3.PAKAI_M': lambda: mm(lambda m: BH[t][m]['use']),
        'L2.E3.HARGA_BAHAN': lambda: mm(lambda m: BH[t][m]['h']),
        'L2.E3.BELI_RP': lambda: mm(lambda m: BH[t][m]['beli_rp']),
        'L2.E3.HARGA_RATA': lambda: mm(lambda m: BH[t][m]['avg']),
        'L2.E3.SALDO_BAHAN': lambda: mm(lambda m: BH[t][m]['ev']),
        'L2.E3.BIAYA_BAHAN': lambda: [(ix(('p', p), ('m', m)), CO[t][p]['bahan_m'][m]) for p in P for m in M],
        'L2.E3.ENERGI': lambda: pp(lambda p: EN[t][p]['tot']),
        'L2.E3.UPAH_VARIABEL': lambda: [('', UPAHVAR[t]['tot'])],
        'L2.E3.UPAH_PRODUK': lambda: pp(lambda p: CO[t][p]['upah']),
        'L2.E3.POOL_LISTRIK_GERAK': lambda: [('', c_['gerak']['listrik pabrik'])],
        'L2.E3.OVH_GERAK': lambda: pp(lambda p: CO[t][p]['ovh_gerak']),
        'L2.E3.FAKTOR_SERAP': lambda: [('', cap['fs'])],
        'L2.E3.IDLE': lambda: [('', c_['idle'])],
        'L2.E3.OVH_PRODUK': lambda: pp(lambda p: CO[t][p]['ovh']),
        'L2.E3.BIAYA_PROD': lambda: pp(lambda p: CO[t][p]['biaya']),
        'L2.E3.SALDO_WIP': lambda: pp(lambda p: CO[t][p]['wip1']),
        'L2.E3.HPP_UNIT': lambda: pp(lambda p: CO[t][p]['cpp']),
        'L2.E3.HPP': lambda: pp(lambda p: CO[t][p]['hpp']),
        'L2.E3.AFKIR': lambda: pp(lambda p: CO[t][p]['afk']),
        'L2.E3.SALDO_JADI': lambda: pp(lambda p: CO[t][p]['fg1']),
        'L2.E3.PDPT_NETO': lambda: [(ix(('p', p), ('c', c)), x['rev'][(p, c)]['neto']) for p in P for c in C],
        'L3.PRD14.REND_KILN': lambda: pp(lambda p: rend_kiln(p, t)),
        'L3.PRD14.KLINKER_BELI_TON': lambda: pp(lambda p: klinker_beli_ton(p, t)),
        'L3.PRD14.KANTONG_RESEP': lambda: pp(lambda p: kantong_resep(p, t)),
        'L3.PRD14.BATUBARA_UMPAN': lambda: pp(lambda p: batubara_umpan(p, t)),
    }[id_]()
PRR = rd(OUT + '/POS-RINCI.csv')
KR = []
for t in T:
    for r in PRR:
        for idx, v in rinci(r['id'], t): KR.append([r['id'], idx, t, f"{float(F(v)):.6f}"])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, idx) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in PRR}
assert {r[0] for r in KR} == set(prr)
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
for a, v in TB0.items(): assert abs(sa_sum[a]) == abs(v), (a, sa_sum[a], v)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), 'baris |', 'kunci_rinci.csv', len(KR), 'baris |', 'pemeriksaan', len(periksa()), 'butir, semua nol')
