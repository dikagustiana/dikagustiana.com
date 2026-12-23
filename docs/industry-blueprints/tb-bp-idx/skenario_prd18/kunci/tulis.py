# Menulis kunci.csv dan kunci_rinci.csv PRD-18 dari hitung.py, lalu memeriksa berkas.
# Masukan/ hanya dibaca, tidak ditulis.
import sys
sys.argv = ['hitung']
exec(open('/home/claude/skenario_prd18/kunci/hitung.py').read())

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv

# revisi 11: biaya konversi yang diserap ke persediaan bulan itu (K-33 seluruhnya + K-28 + K-32), menurut produksi
DIS = {}
for t in T:
    d_ = dict(upah=sum(CO[t][p]['upah']['tot'] for p in P), energi=sum(CO[t][p]['en']['tot'] for p in P), ovh=sum(CO[t][p]['ovh'] for p in P))
    d_['tot'] = sum(d_.values()); DIS[t] = d_
SEDIA_ = {t: sum(CO[t][p]['wip1'] + CO[t][p]['fg1'] for p in P) for t in T}
SEDIA0_ = sum(CO[T[0]][p]['wip0'] + CO[T[0]][p]['fg0'] for p in P)
BAHAN_ = {t: sum(CO[t][p]['bahan'] for p in P) for t in T}
PENYP_ = {t: CO[t]['_']['peny_pabrik'] for t in T}
TB_, TAMBAH = {}, {}
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
GA_ISI = [g for g in GA_ID if has(g, d=DEPT)]
O_PPN, O_PPH = O['ppn'], O['pph']
for i, t in enumerate(T):
    x = R[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    rv_ = x['rev'].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pinj'].values()),
        'UTANG_PPN': -(O_PPN + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O_PPH + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25']), 'MODAL': -x['modal'],
        # akun laba rugi: mutasi kumulatif sejak Januari, debit positif, kredit negatif (hanya akun yang isinya jelas)
        'PENJUALAN': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'KLAIM': acc('kl', sum(v['kl'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'PDPT_SAMPINGAN': -acc('kw', sum(x['kw'].values())),
        'HPP': acc('hpp_p', x['hpp_p']), 'IDLE': acc('idle', x['idle']), 'BIAYA_DISERAP': -acc('dis', DIS[t]['tot']), 'AFKIR': acc('afk', x['afk']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']), 'PROMOSI': acc('promosi', x['promosi']),
        'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'IMBALAN': acc('imbal', x['imbal']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', sum(x['bunga'].values())),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PAJAK_KINI': acc('pph_b', x['pph'])}
    for g in GA_ISI: akun[GAK[g]] = acc(GAK[g], x['ga'][g])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # revisi 11: akun yang tetap tidak ditulis di kunci.csv (A-15), dihitung hanya untuk kontrol TB
    c_ = CO[t]['_']
    ov = lambda g: c_['pool'][g] + c_['gerak'].get(g, F(0))
    TB_[t] = dict(akun)
    TAMBAH[t] = {
        'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci'], 'PROVISI': -x['prov'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'UM_JUAL': -x['ump'],
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('har', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        **{'BPJS_' + b.upper(): acc('b' + b, sum(SD[t][k][b] for k in K)) for b in ('kes', 'jht', 'jkk', 'jkm', 'jp')},
        'ENERGI': acc('en', x['energi']), 'OVH_LISTRIK': acc('o1', ov('listrik pabrik')), 'OVH_AIR': acc('o2', ov('air dan utilitas')),
        'OVH_PEML_MESIN': acc('o3', ov('pemeliharaan mesin')), 'OVH_PEML_BANG': acc('o4', ov('pemeliharaan bangunan')),
        'OVH_RT_PABRIK': acc('o5', ov('rumah tangga pabrik')), 'OVH_MUTU': acc('o6', ov('mutu dan sanitasi')),
        'OVH_ASURANSI_PABRIK': acc('o7', ov('asuransi pabrik')),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('prou', LS[t]['peny']),
        'PROVISI_BEBAN': acc('prb', x['prov_b']), 'PAJAK_TANGGUHAN': acc('ptg', x['b_pt'])}
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])

# ---------------------------------------------------------------- revisi 11: kontrol TB (kebijakan bagian O, "Hubungan kontrol TB")
# TB_[t] = semua akun kunci (pecahan tepat); TAMBAH[t] = akun yang tidak ditulis di kunci.csv, hanya untuk kontrol.
import json
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
OVH7 = ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']
KONTROL = []; lb_k = sdm_k = peny_k = bahan_k = F(0)
for t in T:
    assert not set(TB_[t]) & set(TAMBAH[t])
    ak = {**TB_[t], **TAMBAH[t]}
    ner = sum(F(v) for a, v in ak.items() if JENIS[a] in ('aset', 'liabilitas', 'ekuitas'))
    lrs = sum(F(v) for a, v in ak.items() if JENIS[a] not in ('aset', 'liabilitas', 'ekuitas'))
    lb_k += R[t]['lb']; bahan_k += BAHAN_[t]
    sdm_k += sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')); peny_k += PENYP_[t]
    dis = -ak['BIAYA_DISERAP']
    silang = sdm_k + peny_k + sum(ak[a] for a in OVH7) + ak['ENERGI'] - ak['IDLE']
    hpp_s = bahan_k + dis - (SEDIA_[t] - SEDIA0_)
    c = dict(t=t, neraca=ner, lr=lrs, lb_kum=lb_k, idle_kum=F(ak['IDLE']), selisih_lr=lrs + lb_k - ak['IDLE'],
             silang=dis - silang, hpp=ak['HPP'] + ak.get('AFKIR', 0) - hpp_s,
             upah=DIS[t]['upah'], energi=DIS[t]['energi'], ovh=DIS[t]['ovh'], bulan=DIS[t]['tot'], diserap=dis)
    assert ner == 0 and c['selisih_lr'] == 0 and c['silang'] == 0 and c['hpp'] == 0, {k: str(v) for k, v in c.items()}
    KONTROL.append(c)
json.dump([{k: (v if k == 't' else str(F(v))) for k, v in c.items()} for c in KONTROL],
          open('/home/claude/skenario_prd18/kunci/kontrol11.json', 'w'), indent=1)
for c in KONTROL: print({k: (v if k == 't' else round(float(v), 2)) for k, v in c.items()})
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C: kr('L2.E2.PDPT_NETO', ix(p=p, c=c), t, x['rev'][(p, c)]['neto'])
    for p in P:
        kr('L2.E2.PDPT_GRADE2', ix(p=p), t, x['kw'][p])
        kr('L2.E2.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
        kr('L2.E2.STOK_JADI_UNIT', ix(p=p), t, PR[t][p]['akhir'])
    for p in P:
        for s in S: kr('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P: kr('L2.E2.INPUT_UNIT', ix(p=p), t, PR[t][p]['inp'])
    for s in S:
        kr('L3.PRD18.HENTI_TOTAL', ix(s=s), t, cap['henti'][s])
        kr('L2.E2.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
        kr('L2.E2.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for p in P: kr('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E2.UTIL_PENENTU', '', t, cap['umax'])
    for s in S:
        kr('L2.E2.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
        kr('L2.E2.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    for m in M:
        b = BH[t][m]
        kr('L3.PRD18.HARGA_LANDED', ix(m=m), t, b['hl']); kr('L2.E2.PAKAI_M', ix(m=m), t, b['use'])
        kr('L2.E2.BELI_RP', ix(m=m), t, b['beli_rp']); kr('L2.E2.HARGA_RATA', ix(m=m), t, b['avg'])
        kr('L2.E2.SALDO_BAHAN', ix(m=m), t, b['ev'])
    for p in P:
        for m in M: kr('L2.E2.BIAYA_BAHAN', ix(p=p, m=m), t, CO[t][p]['bahan_m'][m])
    for p in P: kr('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E2.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'])
    for p in P:
        u = CO[t][p]['upah']
        kr('L2.E2.UPAH_VAR_PRODUK', ix(p=p), t, u['var']); kr('L2.E2.SHIFT_PRODUK', ix(p=p), t, u['shift'])
        kr('L2.E2.UPAH_PRODUK', ix(p=p), t, u['tot'])
    for g in G: kr('L2.E2.POOL_NILAI', ix(g=g), t, c_['pool'][g])
    kr('L2.E2.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E2.POOL_AIR_GERAK', '', t, c_['gerak']['air dan utilitas'])
    kr('L2.E2.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    for p in P: kr('L2.E2.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E2.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E2.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E2.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E2.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E2.SALDO_WIP', ix(p=p), t, c['wip1']); kr('L2.E2.HPP_UNIT', ix(p=p), t, c['cpp'])
        kr('L2.E2.HPP', ix(p=p), t, c['hpp']); kr('L2.E2.AFKIR', ix(p=p), t, c['afk'])
        kr('L2.E2.SALDO_JADI', ix(p=p), t, c['fg1'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI:
    assert id_ in di, id_
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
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
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(a, b, c) for a, b, c, _ in KR}) == len(KR)
assert len({(a, b) for a, b, _ in KU}) == len(KU)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E2.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E2.SALDO_WIP': 'PERS_WIP', 'L2.E2.SALDO_JADI': 'PERS_JADI', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA', 'L1.11.ADP': 'ADP', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.PROVISI': 'PROVISI', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN',
         'L1.13.AKUM_OCI': 'AKUM_OCI'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
    else: assert id_ == 'L2.E2.STOK_UNIT' or id_ == 'L2.E2.STOK_JADI_UNIT', id_
for a, v in sa_sum.items(): assert abs(TB0.get(a, F(0))) == abs(v), (a, v, TB0.get(a))
for a in TB0: assert a in sa_sum, a
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
