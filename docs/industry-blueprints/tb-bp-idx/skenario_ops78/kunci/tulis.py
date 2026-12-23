# Menulis kunci.csv dan kunci_rinci.csv OPS-78 dari hitung.py (hitung tangan penyusun kunci),
# lalu memeriksa masukan (hanya dibaca, tidak diubah) dan berkas kunci terhadap daftar pos.
exec(open('/home/claude/skenario_ops78/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- revisi 11: BIAYA_DISERAP dan kontrol TB (O.2)
JENIS_AKUN = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
KTRL = {'lb': F(0), 'teks': []}
def biaya_diserap(t):
    """Biaya konversi bulan t: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), semua produk E3."""
    v = sum(CO[t][p]['upah'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P)
    c = CO[t]['_']
    silang = CO[t]['_']['Lg3'] + sum(CO[t][p]['en']['tot'] for p in P) + sum(c['pool'].values()) + c['gerak_tot'] - c['idle']
    assert v == silang, (t, v, silang)
    return v
def kontrol_tb(t, akun):
    """Kontrol O.2 dalam pecahan penuh. Akun ekuitas yang tidak ditulis di kunci ditambahkan hanya di sini."""
    a = dict(akun)
    a.setdefault('SALDO_LABA', -R[t]['sl']); a.setdefault('AKUM_OCI', -R[t].get('akum_oci', F(0)))
    KTRL['lb'] += R[t]['lb']
    ner = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr_ = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('pendapatan', 'beban'))
    assert all(F(v) == 0 for k_, v in a.items() if JENIS_AKUN[k_] not in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'))
    sel = lr_ + KTRL['lb'] - F(a['IDLE'])
    KTRL['teks'].append(f"kontrol TB {t}: neraca {ner} | laba rugi {rnd(lr_)} = -laba kum {rnd(KTRL['lb'])} + IDLE {rnd(a['IDLE'])}, selisih {sel} | BIAYA_DISERAP kum {rnd(a['BIAYA_DISERAP'])}")
    assert ner == 0 and sel == 0, KTRL['teks'][-1]

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def ac(k_, v):
    cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
AKUN_LIST = None
for i, t in enumerate(T):
    x = R[t]; e3 = E3[t]; e = E10[t]; c3 = CO[t]['_']; k17 = K17[t]
    oci = x['oci']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['btg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': oci, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': oci, 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + oci, 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    rev = e3['rev'].values(); rv10 = RV[t].values(); sd = SD[t]
    # akun laba rugi: kumulatif sejak Januari (tb_awal tidak memuat akun laba rugi), debit positif
    lr = {
        'PENJUALAN': -sum(r['kot'] for r in rev), 'POTONGAN': sum(r['pot'] for r in rev), 'KLAIM': sum(r['kl'] for r in rev),
        'RETUR': sum(r['ret'] for r in rev), 'PDPT_SAMPINGAN': 0, 'JUAL_KHUSUS': 0, 'HPP_IKUTAN': 0,
        'HPP': e3['hpp_p'], 'IDLE': c3['idle'] + e['idle'], 'VARIANS': 0, 'AFKIR': sum(CO[t][p]['afk'] for p in P),
        'ENERGI': c3['energi'],
        'OVH_LISTRIK': c3['pool']['listrik instalasi'] + c3['gerak']['listrik instalasi'],
        'OVH_AIR': c3['pool']['air instalasi'] + c3['gerak']['air instalasi'],
        'OVH_PEML_MESIN': c3['pool']['pemeliharaan mesin instalasi'] + c3['gerak']['pemeliharaan mesin instalasi'],
        'OVH_PEML_BANG': c3['pool']['pemeliharaan bangunan instalasi'], 'OVH_RT_PABRIK': c3['pool']['rumah tangga instalasi'],
        'OVH_MUTU': c3['pool']['mutu dan laboratorium'], 'OVH_ASURANSI_PABRIK': c3['pool']['asuransi instalasi'],
        'K3_DEPLESI': k17['depl'], 'K3_BEBAN_PROVISI': k17['bprov'], 'K3_AKRESI': k17['akr'], 'K3_ROYALTI': k17['retr'],
        'K14_PDPT_LANGGANAN': -sum(r['abon'] for r in rv10), 'K14_PDPT_PEMAKAIAN': -sum(r['pakai'] for r in rv10),
        'K14_PDPT_KOMPENSASI': -sum(r['komp'] for r in rv10), 'K14_PDPT_PERANGKAT': -sum(r['pdpt_dev'] for r in rv10),
        'K14_POT_BUNDEL': sum(r['real'] for r in rv10), 'K14_PDPT_AKTIVASI': -sum(r['aktiv_pdpt'] for r in rv10),
        'K14_PDPT_KEDALUWARSA': -sum(r['kedal'] for r in rv10), 'K14_POT_DISKON': sum(r['disk'] for r in rv10),
        'K14_POT_SLA': sum(r['sla'] for r in rv10),
        'K14_HPP_PEMAKAIAN': sum(e['perpakai'].values()), 'K14_HPP_DUKUNGAN': sum(e['dukung'].values()),
        'K14_HPP_PASOKAN': e['pasokan'], 'K14_HPP_PERANGKAT': e['hpp_dev'], 'K14_PENY_PERANGKAT': e['peny_dev'],
        'K14_AMORT_PL': e['amort_pl'], 'K14_BEBAN_GARANSI': sum(e['gar_o'].values()), 'K14_HPP_PUNGUTAN': e['iur_tot'],
        'K14_OVH_PUSAT_DATA': e['pool']['pusat data tagihan'] + e['gerak']['pusat data tagihan'],
        'K14_OVH_PEML_PLATFORM': e['pool']['pemeliharaan jaringan distribusi umum'] + e['gerak']['pemeliharaan jaringan distribusi umum'],
        'K14_OVH_KEAMANAN': e['pool']['keamanan jaringan'], 'K14_OVH_ASURANSI': e['pool']['asuransi jaringan'],
        'K14_KOMISI_AMORT': e['kom_amort'], 'K14_PDPT_LISENSI': 0, 'K14_PDPT_PEMELIHARAAN': 0, 'K14_HPP_RUGI': 0,
        'K14_BEBAN_RD': e['rd'], 'K14_KOMISI_PERP': e['kom_perp'],
        'GAJI_POKOK': sum(sd[k]['gaji'] for k in K), 'UPAH_HARIAN': sum(sd[k]['upah'] for k in K),
        'THR': sum(sd[k]['thr'] for k in K), 'BONUS': sum(sd[k]['bon'] for k in K),
        'BPJS_KES': sum(sd[k]['prog']['kes'] for k in K), 'BPJS_JHT': sum(sd[k]['prog']['jht'] for k in K),
        'BPJS_JKK': sum(sd[k]['prog']['jkk'] for k in K), 'BPJS_JKM': sum(sd[k]['prog']['jkm'] for k in K),
        'BPJS_JP': sum(sd[k]['prog']['jp'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'],
        'JASA_MANAJEMEN': x['alokasi'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': x['prov_beban'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['btg'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'LISTING': x['listing'], 'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for gid, ak in zip(GA_IDS, GA_AKUN): lr[ak] = x['ga'][gid]
    lr['BIAYA_DISERAP'] = -biaya_diserap(t)
    lrc = {k_: ac(k_, v) for k_, v in lr.items()}
    for k_, v in (('ppn_k', x['ppn_k']), ('setor', x['setor']), ('ppn_m', x['ppn_m']), ('pph', x['pph']), ('pph25', x['pph25']), ('pph29', x['pph29'])):
        ac('_' + k_, v)
    nr = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'],
        'K3_ASET_ENGINE': k17['aset1'], 'K3_PROVISI_ENGINE': -k17['prov1'], 'K3_UTANG_ROYALTI': -k17['ut1'],
        'K14_ASET_BUNDEL': e['bundel'], 'K14_LIAB_AKTIVASI': -e['aktiv'], 'K14_LIAB_MUKA': -e['muka'],
        'K14_ASET_BELUM_TAGIH': e['belum'], 'K14_ASET_KOMISI': e['komisi'], 'K14_UTANG_PUNGUTAN': -e['ut_iur1'],
        'K14_PERS_PERANGKAT': e['pers'], 'K14_ASET_PERANGKAT': e['nb_dev'], 'K14_ASET_PL_SIAP': e['siap1'],
        'K14_ASET_PL_DEV': e['pldev1'], 'K14_PROVISI_GARANSI': -e['gar1'], 'K14_PROVISI_RUGI': -e['prov_rugi'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'AKRUAL': -x['akr'], 'PROVISI': -x['prov'], 'UTANG_USAHA': -x['ub'],
        'UTANG_LAIN': -x['ul'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_THR': -x['thr'],
        'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['_ppn_k'] - cum['_setor']), 'PPN_MASUK': cum['_ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['_pph'] - cum['_pph29']), 'PPH25': cum['_pph25'],
        'ASET_PAJAK_TANGGUHAN': x['ptg1'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci']}
    assert nr['UTANG_PPN'] + nr['PPN_MASUK'] == -x['ppn_akhir']
    assert nr['UTANG_PPH'] + nr['PPH25'] == -x['pph_akhir']
    kontrol_tb(t, {**nr, **lrc})
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in list(nr.items()) + list(lrc.items()): KU.append(['AKUN:' + k_, t, rnd(v)])
    AKUN_LIST = list(nr) + list(lrc)
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
C3 = mem('c', 'E3'); C10 = mem('c', 'E10')
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c3 = CO[t]['_']; e = E10[t]
    for p in P:
        for c in C3: kr('L2.E3.PDPT_NETO', ix(p=p, c=c), t, E3[t]['rev'][(p, c)]['neto'] if (p, c) in E3[t]['rev'] else 0)
    for p in P: kr('L2.E3.INPUT_UNIT', ix(p=p), t, PR[t][p]['input'])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax']); kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c3['idle'])
    kr('L2.E3.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'])
    for m in M: kr('L2.E3.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: kr('L2.E3.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: kr('L2.E3.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E3.POOL_GERAK_TOTAL', '', t, c3['gerak_tot'])
    for nm, key in (('OVH_PRODUK', 'ovh'), ('UPAH_PRODUK', 'upah'), ('BIAYA_PROD', 'biaya'), ('SALDO_WIP', 'wip1'), ('HPP_UNIT', 'cpp'), ('HPP', 'hpp')):
        for p in P: kr('L2.E3.' + nm, ix(p=p), t, CO[t][p][key])
    kr('L3.OPS78.RETRIBUSI_AIR', '', t, K17[t]['retr'])
    kr('L2.E3.SALDO_ASET_LAIN', '', t, K17[t]['aset1']); kr('L2.E3.SALDO_PROVISI_LAIN', '', t, K17[t]['prov1'])
    kr('L2.E3.IF_PDPT_INTERNAL', '', t, E3[t]['internal']); kr('L2.E3.IF_HPP', '', t, E3[t]['hpp'])
    for nm, key in (('PEL_TAGIH', 'tagih'), ('PDPT_PAKAI', 'pakai'), ('PDPT_KOMPENSASI', 'komp'), ('PDPT_PERANGKAT', 'pdpt_dev'),
                    ('ASET_BUNDEL', 'bundel1'), ('PDPT_AKTIVASI', 'aktiv_pdpt'), ('PDPT_NETO', 'neto'), ('SALDO_MUKA', 'muka1'),
                    ('ASET_BELUM_TAGIH', 'belum1'), ('TAGIH', 'tagih_rp'), ('ASET_KOMISI', 'komisi1'), ('PUNGUTAN', 'iuran')):
        for o in O_:
            for c in C10: kr('L2.E10.' + nm, ix(o=o, c=c), t, RV[t][(o, c)][key] if (o, c) in RV[t] else 0)
    for v in V: kr('L2.E10.HPP_PERANGKAT', ix(v=v), t, INV10[t][v]['hpp'])
    for v in V: kr('L2.E10.ASET_PERANGKAT', ix(v=v), t, INV10[t][v]['nb1'])
    for o in O_: kr('L2.E10.OVH_PLAN', ix(o=o), t, e['ovh_o'][o])
    kr('L2.E10.IDLE', '', t, e['idle']); kr('L2.E10.IF_HPP', '', t, e['hpp'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas (masukan hanya dibaca)
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
ISR = rd(MAS + '/isian.csv'); SAR = rd(MAS + '/saldo_awal.csv'); TBR = rd(MAS + '/tb_awal.csv')
miss_isi = sorted({r['id'] for r in ISR if r['id'] not in di})
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
miss_sa = sorted({r['id'] for r in SAR if r['id'] not in ps})
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
tb_sum = sum(F(r['nilai']) for r in TBR)
# keselarasan tb_awal dengan saldo_awal
cek_tb = {
    'KAS': sa('L1.15.KAS'), 'PIUTANG': sum(sa('L1.14.PIUTANG', ix(c=c)) for c in C), 'CKPN': -sum(sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C),
    'PERS_BAHAN': sum(sa('L2.E3.SALDO_BAHAN', ix(m=m)) for m in M), 'PERS_WIP': sum(sa('L2.E3.SALDO_WIP', ix(p=p)) for p in P),
    'K3_ASET_ENGINE': sa('L2.E3.SALDO_ASET_LAIN'), 'K3_PROVISI_ENGINE': -sa('L2.E3.SALDO_PROVISI_LAIN'),
    'K3_UTANG_ROYALTI': -sa('L2.E3.SALDO_UTANG_ROYALTI'),
    'K14_ASET_BUNDEL': sum(sa('L2.E10.ASET_BUNDEL', ix(o=o, c=c)) for (o, c) in OC),
    'K14_LIAB_AKTIVASI': -sum(sa('L2.E10.SALDO_AKTIVASI', ix(o=o, c=c)) for (o, c) in OC),
    'K14_LIAB_MUKA': -sum(sa('L2.E10.SALDO_MUKA', ix(o=o, c=c)) for (o, c) in OC),
    'K14_ASET_BELUM_TAGIH': sum(sa('L2.E10.ASET_BELUM_TAGIH', ix(o=o, c=c)) for (o, c) in OC),
    'K14_ASET_KOMISI': sum(sa('L2.E10.ASET_KOMISI', ix(o=o, c=c)) for (o, c) in OC), 'K14_UTANG_PUNGUTAN': -sa('L2.E10.SALDO_PUNGUTAN'),
    'K14_PERS_PERANGKAT': sum(sa('L2.E10.SALDO_PERANGKAT', ix(v=v)) for v in V),
    'K14_ASET_PERANGKAT': sum(sa('L2.E10.ASET_PERANGKAT', ix(v=v)) for v in V), 'K14_ASET_PL_SIAP': sa('L2.E10.ASET_PL_SIAP'),
    'K14_PROVISI_GARANSI': -sa('L2.E10.SALDO_GARANSI'), 'ASET_TETAP': sum(AS[a]['h0'] for a in A), 'AKUM': -sum(AS[a]['ak0'] for a in A),
    'UTANG_BANK': -sum(sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS), 'PREPAID': sa('L1.12.PREPAID_SALDO'), 'AKRUAL': -sa('L1.12.AKRUAL'),
    'PROVISI': -sa('L1.12.PROVISI'), 'UTANG_USAHA': -sa('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -sa('L1.14.UTANG_LAIN'),
    'UTANG_GAJI': -sum(sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K), 'UTANG_BPJS': -sum(sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K),
    'UTANG_THR': -sum(sa('L1.9.UTANG_THR', ix(k=k)) for k in K), 'LIAB_IMBALAN': -sa('L1.9.LIAB_IMBALAN'),
    'UTANG_PPN': -sa('L1.13.SALDO_PPN'), 'UTANG_PPH': -sa('L1.13.UTANG_PPH'), 'ASET_PAJAK_TANGGUHAN': sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
    'MODAL': -sa('L1.13.MODAL'), 'SALDO_LABA': -sa('L1.13.SALDO_LABA')}
tb_beda = {r['akun']: F(r['nilai']) - cek_tb.get(r['akun'], F(0)) for r in TBR if F(r['nilai']) != cek_tb.get(r['akun'], F(0))}
tb_bukan_akun = [r['akun'] for r in TBR if r['akun'] not in akun_ok]
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
if __name__ == '__main__':
    print('isian id tak ada di DAFTAR-INPUT:', miss_isi)
    print('saldo_awal id tak ada di POS-SALDO:', miss_sa)
    print('tb_awal jumlah:', tb_sum, '| beda tb_awal vs saldo_awal:', tb_beda, '| akun tb_awal di luar AKUN-TB:', tb_bukan_akun)
    print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(AKUN_LIST)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
    print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
for b_ in KTRL['teks']: print(b_)
