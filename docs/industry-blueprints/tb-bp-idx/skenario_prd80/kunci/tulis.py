# Menulis kunci.csv dan kunci_rinci.csv PRD-80 dari hitung.py (hitung tangan penyusun kunci).
# Tidak menulis atau mengubah masukan/.
exec(open('/home/claude/skenario_prd80/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

ZERO_AKUN = ['PIUTANG_TALANGAN', 'UM_BELI', 'UM_JUAL', 'ASET_PAJAK_TANGGUHAN', 'UTANG_PPH_FINAL', 'DERIVATIF',
             'KAS_DIBATASI_LAIN', 'PROVISI', 'PENYISIHAN_PERS', 'K3_ASET_KONTRAK', 'K3_LIAB_KONTRAK', 'K3_UTANG_ROYALTI',
             'K18_PERS_PITA', 'K18_UTANG_CUKAI', 'K18_UTANG_PAJAK_ROKOK', 'K18_KEMASAN_BEREDAR', 'K18_JAMINAN_KEMASAN',
             # akun laba rugi yang nol di masukan ini (O.2)
             'RETUR', 'VARIANS', 'UPAH_HARIAN', 'KIRIM', 'KOMISI', 'LISTING', 'JASA_MANAJEMEN', 'PROVISI_BEBAN',
             'SELISIH_KURS', 'DERIVATIF_LR', 'PPH_FINAL', 'PAJAK_TANGGUHAN', 'BEBAN_NRV', 'K3_ROYALTI', 'K3_PDPT_PROGRES',
             'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_PENY_KEMASAN', 'K18_BEBAN_HAPUS_KEMASAN',
             'K18_PDPT_JAMINAN_HANGUS']
OVH_AKUN = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
            'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan sanitasi': 'OVH_MUTU',
            'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
LR_KEYS = (['PENJUALAN', 'POTONGAN', 'KLAIM', 'PDPT_SAMPINGAN', 'HPP', 'AFKIR', 'IDLE', 'HPP_IKUTAN', 'BIAYA_DISERAP', 'K3_DEPLESI', 'K3_BEBAN_HAK_BAHAN',
            'K3_BEBAN_PROVISI', 'K3_AKRESI', 'ENERGI'] + list(OVH_AKUN.values()) +
           ['GAJI_POKOK', 'THR', 'BONUS', 'BPJS_KES', 'BPJS_JHT', 'BPJS_JKK', 'BPJS_JKM', 'BPJS_JP', 'IMBALAN', 'PENY', 'PENY_ROU',
            'PROMOSI', 'CKPN_BEBAN', 'JUAL_KHUSUS'] + list(GA_ID.keys()) +
           ['AMORT_PREPAID', 'LABA_JUAL_ASET', 'LAIN_LAIN', 'PDPT_BUNGA', 'BUNGA_BANK', 'BUNGA_SEWA', 'PAJAK_KINI'])

def lr_bulan(t):
    """Arus bulanan akun laba rugi (O.2), debit positif."""
    x = R[t]; c_ = CO[t]['_']
    d = {'PENJUALAN': -sum(v['kot'] for v in x['rev'].values()), 'POTONGAN': sum(v['pot'] for v in x['rev'].values()),
         'KLAIM': sum(v['kl'] for v in x['rev'].values()), 'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'],
         'IDLE': x['idle'], 'HPP_IKUTAN': x['hpp_ik'], 'K3_DEPLESI': x['depl'],
         'BIAYA_DISERAP': -x['serap_konv'], 'K3_BEBAN_HAK_BAHAN': x['bhak'], 'K3_BEBAN_PROVISI': x['bprov'],
         'K3_AKRESI': x['akresi'], 'ENERGI': x['energi']}
    for g_, ak in OVH_AKUN.items(): d[ak] = c_['pool'][g_] + c_['gerak'].get(g_, 0)
    d['GAJI_POKOK'] = sum(SD[t][k]['gaji'] for k in K)
    d['THR'] = sum(SD[t][k]['thr'] for k in K); d['BONUS'] = sum(SD[t][k]['bon'] for k in K)
    for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): d['BPJS_' + pr] = sum(SD[t][k]['prog'][pr] for k in K)
    d['IMBALAN'] = x['imbal']; d['PENY'] = x['peny_fa']; d['PENY_ROU'] = LS[t]['peny']
    d['PROMOSI'] = x['promosi']; d['CKPN_BEBAN'] = x['bck']; d['JUAL_KHUSUS'] = x['jual_khusus']
    for k_ in GA_ID: d[k_] = x['ga'][k_]
    d['AMORT_PREPAID'] = PP[t]['amort']; d['LABA_JUAL_ASET'] = -x['laba_lepas']; d['LAIN_LAIN'] = -x['lain_in']
    d['PDPT_BUNGA'] = -x['pdpt_bunga']; d['BUNGA_BANK'] = x['bunga_ki'] + x['bunga_rk']; d['BUNGA_SEWA'] = LS[t]['bunga']
    d['PAJAK_KINI'] = x['pph']
    assert set(d) == set(LR_KEYS)
    return d

KU = []
cum = {k: F(0) for k in LR_KEYS}
cpp = dict(ppn_k=F(0), setor=F(0), ppn_m=F(0), pph=F(0), pph25=F(0))
AKUN = {}
for i, t in enumerate(T):
    x = R[t]
    for k_, v in lr_bulan(t).items(): cum[k_] += v
    cpp['ppn_k'] += x['ppn_k']; cpp['setor'] += x['setor']; cpp['ppn_m'] += x['ppn_m']; cpp['pph'] += x['pph']; cpp['pph25'] += x['pph25'] + x['pph29']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': 0, 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'K3_ASET_ENGINE': x['ea1'], 'K3_HAK_BAHAN': x['hak1'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'K3_PROVISI_ENGINE': -x['prov_eng'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cpp['ppn_k'] - cpp['setor']), 'PPN_MASUK': cpp['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cpp['pph']), 'PPH25': cpp['pph25'],
        'MODAL': -x['modal'], 'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # kontrol TB (O.2)
    LBK = sum(R[u]['lb'] for u in T[:i + 1])
    assert sum(akun.values()) == 0, ('akun neraca', t, float(sum(akun.values())))
    assert sum(cum.values()) == -LBK + cum['IDLE'], ('akun laba rugi', t, float(sum(cum.values()) + LBK - cum['IDLE']))
    print('kontrol TB', t, 'akun neraca 0; akun laba rugi', rnd(sum(cum.values())), '= -laba kumulatif', rnd(-LBK), '+ IDLE', rnd(cum['IDLE']))
    for k_ in LR_KEYS: akun[k_] = cum[k_]
    for k_ in ZERO_AKUN: akun[k_] = F(0)
    AKUN[t] = akun
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P: kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S: kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for s in S: kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for p in P: kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    for b in B: kr('L2.E3.VOL_IKUTAN', ix(b=b), t, IK[t][b]['bentuk'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT[t][p])
    for b in B:
        k = IK[t][b]
        kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=b), t, k['ju']); kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, k['pdpt'])
        kr('L2.E3.HPP_IKUTAN', ix(b=b), t, k['hpp']); kr('L2.E3.SALDO_IKUTAN', ix(b=b), t, k['ev'])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, h['h'])
        kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp']); kr('L2.E3.HARGA_RATA', ix(m=m), t, h['avg'])
        kr('L2.E3.SALDO_BAHAN', ix(m=m), t, h['ev'])
    for p in P:
        for m in M: kr('L2.E3.BIAYA_BAHAN', ix(p=p, m=m), t, CO[t][p]['bahan_m'][m])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot']); kr('L2.E3.UPAH_PRODUK', ix(p=p), t, c['upah'])
        kr('L2.E3.OVH_GERAK', ix(p=p), t, c['ovh_gerak']); kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh'])
        kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya']); kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1'])
        kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp']); kr('L2.E3.HPP', ix(p=p), t, c['hpp'])
        kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
    kr('L2.E3.SALDO_ASET_LAIN', '', t, EA[t]['ea1']); kr('L2.E3.SALDO_PROVISI_LAIN', '', t, PVS[t]['akhir'])
    kr('L3.PRD80.UMPAN_OLAH', '', t, UMPAN_OLAH[t])
    for p in P: kr('L3.PRD80.BOBOT_RSV', ix(p=p), t, BOBOT[(t, p)])
    for p in P: kr('L3.PRD80.SUBSIDI_TON', ix(p=p), t, SUB[t][p])
    kr('L3.PRD80.BAYAR_TOP', '', t, HAK[t]['bayar']); kr('L3.PRD80.DEPLESI_TOTAL', '', t, EA[t]['beban'])
    for c in C: kr('L3.PRD80.BEBAN_DIST', ix(c=c), t, DIST[t][c])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
def rdo(f): return list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for (id_, _), _v in ISI.items(): assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, _), _v in SAW.items(): assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d_, v_ = kv.split('=', 1); assert (d_, v_) in angset, (row[0], kv)
# tb_awal selaras saldo pembuka akun neraca
def js(id_): return sum((F(v) for (i_, _), v in SAW.items() if i_ == id_), F(0))
TB_CEK = {'KAS': js('L1.15.KAS'), 'PIUTANG': js('L1.14.PIUTANG'), 'CKPN': -js('L1.14.CKPN_SALDO'), 'PREPAID': pre0,
          'PERS_BAHAN': js('L2.E3.SALDO_BAHAN'), 'PERS_WIP': js('L2.E3.SALDO_WIP'), 'PERS_JADI': js('L2.E3.SALDO_JADI'),
          'PERS_IKUTAN': js('L2.E3.SALDO_IKUTAN'), 'ASET_TETAP': js('L1.11.HARGA'), 'AKUM': -js('L1.11.AKUM'), 'ADP': js('L1.11.ADP'),
          'ROU': js('L1.12.ROU'), 'LIAB_SEWA': -js('L1.12.LIAB_SEWA'), 'K3_ASET_ENGINE': ea0, 'K3_HAK_BAHAN': hak0,
          'UTANG_USAHA': -js('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -js('L1.14.UTANG_LAIN'), 'AKRUAL': -js('L1.12.AKRUAL'),
          'UTANG_PPN': -js('L1.13.SALDO_PPN'), 'UTANG_PPH': -js('L1.13.UTANG_PPH'), 'UTANG_THR': -js('L1.9.UTANG_THR'),
          'UTANG_GAJI': -js('L1.9.UTANG_GAJI'), 'UTANG_BPJS': -js('L1.9.UTANG_BPJS'), 'UTANG_BONUS': -js('L1.9.UTANG_BONUS'),
          'LIAB_IMBALAN': -js('L1.9.LIAB_IMBALAN'), 'K3_PROVISI_ENGINE': -js('L2.E3.SALDO_PROVISI_LAIN'),
          'UTANG_BANK': -js('L1.12.PINJAMAN'), 'MODAL': -js('L1.13.MODAL'), 'SALDO_LABA': -js('L1.13.SALDO_LABA')}
assert set(TB0) <= set(TB_CEK)
for a_k, v_k in TB_CEK.items(): assert TB0.get(a_k, F(0)) == v_k, a_k
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
akun_tdk = sorted(akun_ok - {k[5:] for k in kpos if k.startswith('AKUN:')})
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(AKUN[T[0]])} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('akun TB tidak ditulis:', akun_tdk)
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
