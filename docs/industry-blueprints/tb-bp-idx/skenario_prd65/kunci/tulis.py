# Menulis kunci.csv dan kunci_rinci.csv PRD-65 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd65/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- konsistensi masukan (hanya dibaca)
for a in A: assert txt('L1.11.TUJUAN', a=a) == ATTR[('a', a)]['L1.11.TUJUAN'], a
assert txt('L1.12.TUJUAN_SEWA', l=SEWA) == SEWA_TUJ
for f_ in FAS: assert txt('L1.12.JENIS', f=f_) == ATTR[('f', f_)]['L1.12.JENIS']
# tb_awal selaras dengan saldo_awal
tbchk = {
    'KAS': o('L1.15.KAS'), 'PIUTANG': sum(o('L1.14.PIUTANG', c=c) for c in C), 'CKPN': -sum(o('L1.14.CKPN_SALDO', c=c) for c in C),
    'PREPAID': o('L1.12.PREPAID_SALDO'), 'PERS_BAHAN': sum(o('L2.E3.SALDO_BAHAN', m=m) for m in M),
    'PERS_WIP': sum(o('L2.E3.SALDO_WIP', p=p) for p in P),
    'PERS_JADI': sum(o('L2.E3.SALDO_JADI', p=p) + o('L2.E3.CUKAI_JADI_SALDO', p=p) for p in P),
    'PERS_IKUTAN': sum(o('L2.E3.SALDO_IKUTAN', b=b) for b in B), 'K18_PERS_PITA': sum(o('L2.E3.PITA_SALDO', p=p) for p in P),
    'K18_KEMASAN_BEREDAR': sum(o('L2.E3.SALDO_KEMASAN', q=q) for q in Q), 'ASET_TETAP': sum(o('L1.11.HARGA', a=a) for a in A),
    'AKUM': -sum(o('L1.11.AKUM', a=a) for a in A), 'UTANG_USAHA': -o('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -o('L1.14.UTANG_LAIN'),
    'AKRUAL': -o('L1.12.AKRUAL'), 'UTANG_THR': -sum(o('L1.9.UTANG_THR', k=k) for k in K),
    'UTANG_GAJI': -sum(o('L1.9.UTANG_GAJI', k=k) for k in K), 'UTANG_BPJS': -sum(o('L1.9.UTANG_BPJS', k=k) for k in K),
    'LIAB_IMBALAN': -o('L1.9.LIAB_IMBALAN'), 'UTANG_PPN': -o('L1.13.SALDO_PPN'),
    'K18_UTANG_CUKAI': -sum(o('L2.E3.UTANG_CUKAI', p=p) for p in P), 'K18_JAMINAN_KEMASAN': -sum(o('L2.E3.SALDO_JAMINAN', q=q) for q in Q),
    'UTANG_BANK': -sum(o('L1.12.PINJAMAN', f=f_) for f_ in FAS), 'MODAL': -o('L1.13.MODAL'), 'SALDO_LABA': -o('L1.13.SALDO_LABA')}
assert sum(TB0.values()) == 0
for a, val in TB0.items(): assert tbchk.get(a) == val, (a, tbchk.get(a), val)
for a, val in tbchk.items(): assert val == 0 or a in TB0, a

# ---------------------------------------------------------------- revisi 11: BIAYA_DISERAP dan kontrol TB (O.2)
JENIS_AKUN = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
KTRL = {'lb': F(0), 'teks': []}
def biaya_diserap(t):
    """Biaya konversi bulan t: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), semua produk E3."""
    v_ = sum(CO[t][p]['upah'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P)
    c = CO[t]['_']
    silang = SD[t]['LANGSUNG']['tot'] * v('L3.PRD65.PORSI_BERSAMA_PABRIK', t) + sum(CO[t][p]['en']['tot'] for p in P) + sum(c['pool'].values()) + c['gerak_tot'] - c['idle']
    assert v_ == silang, (t, v_, silang)
    return v_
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
def ac(k, x): cum[k] = cum.get(k, F(0)) + F(x); return cum[k]
OVH_AKUN = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
            'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan sanitasi': 'OVH_MUTU',
            'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL'}
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    rv_ = x['rev'].values()
    sdm = lambda key: sum(SD[t][k][key] for k in K)
    lr = {  # arus bulanan akun laba rugi (debit +, kredit -), O.2
        'PENJUALAN': -sum(r['kot'] for r in rv_), 'POTONGAN': sum(r['pot'] for r in rv_), 'KLAIM': sum(r['kl'] for r in rv_),
        'RETUR': sum(r['ret'] for r in rv_), 'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'], 'IDLE': x['idle'],
        'VARIANS': 0, 'HPP_IKUTAN': x['hpp_ik'], 'K18_BEBAN_CUKAI': x['ck_tot'], 'BEBAN_NRV': x['b_nrv'],
        'K18_BEBAN_PENY_KEMASAN': x['kem_peny'], 'K18_BEBAN_HAPUS_KEMASAN': x['kem_hapus'], 'K18_PDPT_JAMINAN_HANGUS': -x['hangus'],
        'K18_BEBAN_JAMINAN_CUKAI': x['jam_cukai'], 'ENERGI': x['energi'],
        'GAJI_POKOK': sdm('gaji'), 'UPAH_HARIAN': sdm('harian'), 'THR': sdm('thr'), 'BONUS': sdm('bon'),
        'BPJS_KES': sdm('kes'), 'BPJS_JHT': sdm('jht'), 'BPJS_JKK': sdm('jkk'), 'BPJS_JKM': sdm('jkm'), 'BPJS_JP': sdm('jp'),
        'IMBALAN': x['imbal'], 'PENY': x['peny_fa'], 'PENY_ROU': LS[t]['peny'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'],
        'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'], 'JUAL_KHUSUS': x['olah_ik'],
        'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'],
        'PROVISI_BEBAN': x['prov_beban'], 'PDPT_BUNGA': -x['pdpt_bunga'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'],
        'BUNGA_SEWA': LS[t]['bunga'], 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0, 'PPH_FINAL': 0, 'PAJAK_TANGGUHAN': x['b_ptg'],
        'PAJAK_KINI': x['pph']}
    for g, ak in OVH_AKUN.items(): lr[ak] = c_['pool'][g] + c_['gerak'].get(g, 0)
    for id_, ak in GA_AKUN.items(): lr[ak] = x['ga'][id_]
    lr['BIAYA_DISERAP'] = -biaya_diserap(t)
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_fg'] + x['pers_cj'], 'PERS_IKUTAN': x['pers_i'],
        'K18_PERS_PITA': x['pers_pita'], 'PENYISIHAN_PERS': -x['cad'], 'K18_KEMASAN_BEREDAR': x['kem'],
        'K18_JAMINAN_KEMASAN': -x['jam_kem'], 'K18_UTANG_CUKAI': -x['u_cukai'], 'K18_UTANG_PAJAK_ROKOK': 0,
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        'SALDO_LABA': -x['sl'],
        'PPN_MASUK': ac('ppn_m', x['ppn_m']), 'PPH25': ac('pph25', x['pph25'])}
    akun['UTANG_PPN'] = -(x['ppn_akhir'] + cum['ppn_m'])
    akun['UTANG_PPH'] = -(x['pph_akhir'] + cum['pph25'])
    for k_, val in lr.items(): akun[k_] = ac('lr_' + k_, val)
    kontrol_tb(t, akun)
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
    for p in P: kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    for b in B: kr('L2.E3.VOL_IKUTAN', ix(b=b), t, IK[t][b]['bentuk'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT[t][p])
    for m in M: kr('L2.E3.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: kr('L2.E3.HARGA_BAHAN', ix(m=m), t, BH[t][m]['h'])
    for m in M: kr('L2.E3.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: kr('L2.E3.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E3.UPAH_VARIABEL', '', t, UPAH_VAR[t])
    for p in P: kr('L2.E3.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    for p in P: kr('L2.E3.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs'])
    kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P: kr('L2.E3.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: kr('L2.E3.BIAYA_PROD', ix(p=p), t, CO[t][p]['biaya'])
    for p in P: kr('L2.E3.SALDO_WIP', ix(p=p), t, CO[t][p]['wip1'])
    for p in P: kr('L2.E3.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: kr('L2.E3.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: kr('L2.E3.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
    for p in P:
        for c in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=c), t, x['rev'][(p, c)]['neto'])
    for p in P: kr('L2.E3.PITA_TEBUS_UNIT', ix(p=p), t, CK[t][p]['tebus'])
    for p in P: kr('L2.E3.PITA_SALDO', ix(p=p), t, CK[t][p]['pv1'])
    for p in P: kr('L2.E3.RATA_JADI_PUNGUT', ix(p=p), t, CK[t][p]['cavg'])
    for p in P: kr('L2.E3.BEBAN_CUKAI_JUAL', ix(p=p), t, CK[t][p]['b_jual'])
    for p in P: kr('L2.E3.BEBAN_CUKAI_KELUAR', ix(p=p), t, CK[t][p]['b_keluar'])
    for p in P: kr('L2.E3.BEBAN_CUKAI_HAPUS', ix(p=p), t, CK[t][p]['b_hapus'])
    for p in P: kr('L2.E3.CUKAI_JADI_SALDO', ix(p=p), t, CK[t][p]['cj1'])
    for p in P: kr('L2.E3.UTANG_CUKAI', ix(p=p), t, CK[t][p]['utang'])
    kr('L2.E3.BEBAN_JAMINAN_CUKAI', '', t, JAM_CUKAI[t])
    for p in P: kr('L2.E3.CAD_NRV', ix(p=p), t, CK[t][p]['cad1'])
    for q in Q: kr('L2.E3.KEM_PENY', ix(q=q), t, KM[t][q]['peny'])
    for q in Q: kr('L2.E3.KEM_HAPUS_RP', ix(q=q), t, KM[t][q]['hapus'])
    for q in Q: kr('L2.E3.SALDO_KEMASAN', ix(q=q), t, KM[t][q]['saldo1'])
    for q in Q: kr('L2.E3.SALDO_JAMINAN', ix(q=q), t, KM[t][q]['jam1'])
    for p in P: kr('L3.PRD65.CUKAI_BOTOL', ix(p=p), t, TARIF[p])
    for p in P: kr('L3.PRD65.HARI_BDP_TOTAL', ix(p=p), t, CO[t][p]['hari_wip'])
    for q in Q: kr('L3.PRD65.KEMASAN_KELUAR', ix(q=q), t, KM[t][q]['keluar'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for (id_, key), d in ISI.items(): assert id_ in di, id_
ps = {r['id'] for r in rd('POS-SALDO.csv')}
for (id_, key) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, val in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); assert a in ANG[d], (id_, kv)
assert len({(r[0], r[1]) for r in KU}) == len(KU)
assert len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
assert not bad, bad
n_akun = len({r[0] for r in KU if r[0].startswith('AKUN:')})
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {n_akun} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; tb_awal = 0 dan selaras saldo_awal')
for b_ in KTRL['teks']: print(b_)
