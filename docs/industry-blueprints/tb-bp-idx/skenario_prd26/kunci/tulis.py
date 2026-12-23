exec(open('/home/claude/skenario_prd26/kunci/hitung.py').read())
import hashlib

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v)
PL_AKUN = []   # urutan akun laba rugi
for i, t in enumerate(T):
    x = R[t]; _ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_dt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    # arus akun laba rugi bulan itu (O.3), lalu kumulatif
    fl = {
        'PENJUALAN': -x['kot_tot'], 'POTONGAN': x['pot_tot'], 'KLAIM': x['kl_tot'], 'RETUR': x['ret_tot'],
        'PDPT_SAMPINGAN': -sum(x['afal'].values()), 'HPP': x['hpp_p'], 'IDLE': x['idle'],
        'BIAYA_DISERAP': -sum(CO[t][p]['upah']['tot'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P), 'ENERGI': x['energi'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['harian'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'IMBALAN': x['imbal'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'],
        'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': sum(FA[t][a]['peny'] for a in A),
        'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': sum(x['bunga'].values()), 'BUNGA_SEWA': LS[t]['bunga'],
        'PDPT_BUNGA': -x['pdpt_bunga'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_dt']}
    for pr in ['KES', 'JHT', 'JKK', 'JKM', 'JP']:
        fl['BPJS_' + pr] = sum(SD[t][k]['bp'][pr] for k in K)
    for g_, kk in POOL_ID.items():
        fl['OVH_' + kk] = _['pool_bayar'][g_]
    for gid in GA_ID:
        fl['GA_' + gid] = x['ga'][gid]
    for z in ['AFKIR', 'VARIANS', 'JUAL_KHUSUS', 'PROVISI_BEBAN', 'PPH_FINAL', 'JASA_MANAJEMEN', 'SELISIH_KURS', 'DERIVATIF_LR',
              'BEBAN_NRV', 'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_GARANSI', 'K18_BEBAN_AMORT_PENGEMBANGAN',
              'K20_BEBAN_HAK_KEMBALI', 'K3_ROYALTI']:
        fl[z] = 0
    if not PL_AKUN: PL_AKUN = list(fl)
    for k_, v in fl.items(): acc(k_, v)
    acc('ppn_k', x['ppn_k']); acc('setor', x['setor']); acc('ppn_m', x['ppn_m']); acc('pph', x['pph'])
    acc('pph25', x['pph25']); acc('pph29', x['pph29'])
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UM_BELI': x['um_pem'], 'ASET_PAJAK_TANGGUHAN': x['dt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['um_pel'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pin'].values()), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    lrk = {k_: cum[k_] for k_ in PL_AKUN}
    # ---- revisi 11: kontrol TB (presisi penuh, sebelum pembulatan)
    _k = CO[t]['_']
    serap_t = sum(CO[t][p]['upah']['tot'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P)                                # biaya konversi (K-34)
    LBK = LBK + x['lb'] if t != T[0] else F(0) + x['lb']
    sifat = (sum(SD[t][k]['tot'] for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']) - 0
             + sum(FA[t][a]['peny'] for a in A if TUJ_A[a] == 'PABRIK') + (LS[t]['peny'] if S_TUJ == 'PABRIK' else 0)
             + sum(_k['pool_bayar'].values()) + x['energi'])
    assert sum(akun.values()) - x['sl'] == 0, t                                             # neraca (SALDO_LABA tidak ditulis di kunci)
    assert sum(lrk.values()) == -LBK + lrk['IDLE'], t                                     # laba rugi = -laba kumulatif + IDLE
    assert serap_t == sifat - x['idle'], t                                                  # diserap = biaya menurut sifat - menganggur
    assert (sum(CO[t][p]['bahan'] for p in P) + serap_t == sum(CO[t][p]['hpp'] + CO[t][p]['afk'] + CO[t][p]['wip1'] - CO[t][p]['wip0']
            + CO[t][p]['fg1'] - CO[t][p]['fg0'] for p in P)), t                             # arus persediaan
    print('kontrol TB', t, 'lulus; BIAYA_DISERAP bulan ini', rnd(-serap_t), 'kumulatif', rnd(lrk['BIAYA_DISERAP']), '; laba kumulatif', rnd(LBK), '; IDLE kumulatif', rnd(lrk['IDLE']))
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    for k_ in PL_AKUN: KU.append(['AKUN:' + k_, t, rnd(cum[k_])])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
RI = []
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def r6(v): return f"{float(F(v)):.6f}" if F(v).denominator != 1 else f"{int(F(v))}.000000"
def put(id_, idx, t, v): RI.append([id_, idx, t, f"{F(v).__round__(6):.6f}" if False else fmt6(v)])
def fmt6(v):
    v = F(v); q = (abs(v) * 10**6 + F(1, 2)).__floor__()
    s = f"{q // 10**6}.{q % 10**6:06d}"
    return ('-' + s) if v < 0 and q != 0 else s
for t in T:
    cap = CAP[t]; x = R[t]; _ = CO[t]['_']
    for p in P:
        for c in C: put('L3.PRD26.HARGA_JOB', ix(p=p, c=c), t, HARGA_JOB[p])
    for p in P: put('L3.PRD26.PLATE_PCS', ix(p=p), t, PLATE_PCS[p])
    for p in P: put('L3.PRD26.JAM_MESIN_CETAK', ix(p=p), t, JM_CETAK[p]['tot'])
    for s in S: put('L3.PRD26.HENTI_TOTAL', ix(s=s), t, cap['henti'][s])
    for p in P:
        for s in S: put('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P:
        for s in S: put('L2.E2.OUTPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uout'][s])
    for p in P: put('L2.E2.INPUT_UNIT', ix(p=p), t, PR[t][p]['input'])
    for p in P: put('L2.E2.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for p in P: put('L2.E2.STOK_JADI_UNIT', ix(p=p), t, PR[t][p]['akhir'])
    for s in S: put('L2.E2.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    for s in S: put('L2.E2.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for p in P: put('L2.E2.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
    for p in P: put('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    put('L2.E2.UTIL_PENENTU', '', t, cap['umax'])
    put('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for s in S: put('L2.E2.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
    for s in S: put('L2.E2.BIAYA_SHIFT', ix(s=s), t, cap['bshift'][s])
    for p in P: put('L2.E2.SHIFT_PRODUK', ix(p=p), t, cap['shift_p'][p])
    for p in P:
        for c in C: put('L2.E2.PDPT_KOTOR', ix(p=p, c=c), t, x['rev'][(p, c)]['kot'])
    for p in P:
        for c in C: put('L2.E2.PDPT_NETO', ix(p=p, c=c), t, x['rev'][(p, c)]['neto'])
    for p in P: put('L2.E2.PDPT_GRADE2', ix(p=p), t, x['afal'][p])
    for p in P:
        for m in M: put('L2.E2.PAKAI', ix(p=p, m=m), t, USE[t][(p, m)])
    for m in M: put('L2.E2.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: put('L2.E2.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: put('L2.E2.HARGA_RATA', ix(m=m), t, BH[t][m]['avg'])
    for m in M: put('L2.E2.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    put('L2.E2.UPAH_VARIABEL', '', t, cap['uv_tot'])
    for p in P: put('L2.E2.UPAH_VAR_PRODUK', ix(p=p), t, CO[t][p]['upah']['u1'])
    for p in P: put('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah']['tot'])
    for p in P: put('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    put('L2.E2.POOL_LISTRIK_GERAK', '', t, _['gerak']['listrik pabrik'])
    for g_ in G: put('L2.E2.POOL_NILAI', ix(g=g_), t, _['pool'][g_])
    put('L2.E2.IDLE', '', t, _['idle'])
    for p in P: put('L2.E2.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    for p in P: put('L2.E2.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: put('L2.E2.BIAYA_PROD', ix(p=p), t, CO[t][p]['biaya'])
    for p in P: put('L2.E2.SALDO_WIP', ix(p=p), t, CO[t][p]['wip1'])
    for p in P: put('L2.E2.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: put('L2.E2.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: put('L2.E2.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)

# ---------------------------------------------------------------- pemeriksaan kelengkapan
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_tb = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
ku_pos = {r[0] for r in KU}
assert set(pl) <= ku_pos, set(pl) - ku_pos
for p_ in ku_pos:
    assert p_ in pl or (p_.startswith('AKUN:') and p_[5:] in akun_tb), p_
assert len(KU) == len({(r[0], r[1]) for r in KU})
pr_ids = [r['id'] for r in rd(OUT + '/POS-RINCI.csv')]
assert set(pr_ids) == {r[0] for r in RI}, set(pr_ids) ^ {r[0] for r in RI}
assert len(RI) == len({(r[0], r[1], r[2]) for r in RI})
di = {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')}
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
isi_ids = {k[0] for k in ISI}
assert isi_ids <= di, isi_ids - di
assert {k[0] for k in SA} <= ps, {k[0] for k in SA} - ps
tak_terpakai = sorted({k[0] for k in ISI} - {k[0] for k in DIPAKAI})
# tb_awal selaras saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E2.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E2.SALDO_WIP': 'PERS_WIP', 'L2.E2.SALDO_JADI': 'PERS_JADI', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
ss = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: ss[mapsa[id_]] = ss.get(mapsa[id_], 0) + v
for a, v in TB0.items(): assert abs(ss.get(a, 0)) == abs(v), (a, ss.get(a), v)
md5 = lambda p_: hashlib.md5(open(p_, 'rb').read()).hexdigest()
print('kunci.csv', len(KU), 'baris', md5(OUT + '/kunci.csv'))
print('kunci_rinci.csv', len(RI), 'baris', md5(OUT + '/kunci_rinci.csv'))
print('isian tak terpakai:', tak_terpakai)
print('cek:', [(c['t'], float(c['neraca']), float(c['kas']), float(c['kas_langsung'])) for c in CHECK])
