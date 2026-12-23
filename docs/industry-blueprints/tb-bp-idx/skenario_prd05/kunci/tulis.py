# Menulis kunci.csv dan kunci_rinci.csv PRD-05 dari hitung.py (hitung tangan penyusun kunci).
# masukan/ TIDAK ditulis (sudah ditetapkan); hanya dibaca dan diperiksa.
exec(open('/home/claude/skenario_prd05/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
KONTROL_TB = []
cum = {k: F(0) for k in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'kot', 'pot', 'kl', 'ret', 'pd_ik', 'hpp_p', 'idle', 'afk',
                         'hpp_ik', 'pdpt_bunga', 'lain_in', 'laba_lepas', 'bunga_bank', 'bunga_sewa', 'komisi', 'kirim', 'promosi',
                         'imbal', 'amort', 'bck', 'b_tg', 'sewa_kantor', 'profesional', 'atk')}
for t in T:
    x = R[t]
    cum['ppn_k'] += x['ppn_k']; cum['setor'] += x['setor']; cum['ppn_m'] += x['ppn_m']; cum['pph'] += x['pph']
    cum['pph25'] += x['pph25']
    for k_ in ('kot', 'pot', 'kl', 'ret'): cum[k_] += sum(v[k_] for v in x['rev'].values())
    for k_ in ('pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik', 'pdpt_bunga', 'lain_in', 'laba_lepas', 'komisi', 'kirim', 'promosi',
               'imbal', 'bck', 'b_tg'):
        cum[k_] += x[k_]
    cum['bunga_bank'] += x['bunga_ki'] + x['bunga_rk']; cum['bunga_sewa'] += LS[t]['bunga']; cum['amort'] += PP[t]['amort']
    cum['sewa_kantor'] += x['ga']['L1.10.SEWA_KANTOR_DASAR']; cum['profesional'] += x['ga']['L1.10.PROFESIONAL_DASAR']
    cum['atk'] += x['ga']['L1.10.ATK_DASAR']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # akun neraca: saldo akhir; debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        # TB bruto (KONTRAK butir 9): PPN masukan dan PPh 25 ditambahkan kembali ke akun utang
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'], 'MODAL': -x['modal'],
        'PROVISI': -x['prov'], 'AKUM_OCI': -x['akum_oci'], 'ASET_PAJAK_TANGGUHAN': x['ptg'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol)
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'],
        'PDPT_SAMPINGAN': -cum['pd_ik'], 'HPP': cum['hpp_p'], 'IDLE': cum['idle'], 'AFKIR': cum['afk'],
        'HPP_IKUTAN': cum['hpp_ik'],
        'PAJAK_KINI': cum['pph'], 'PAJAK_TANGGUHAN': cum['b_tg'], 'PDPT_BUNGA': -cum['pdpt_bunga'], 'LAIN_LAIN': -cum['lain_in'],
        'LABA_JUAL_ASET': -cum['laba_lepas'], 'BUNGA_BANK': cum['bunga_bank'], 'BUNGA_SEWA': cum['bunga_sewa'],
        'KOMISI': cum['komisi'], 'KIRIM': cum['kirim'], 'PROMOSI': cum['promosi'], 'IMBALAN': cum['imbal'],
        'AMORT_PREPAID': cum['amort'], 'CKPN_BEBAN': cum['bck'], 'GA_SEWA_KANTOR': cum['sewa_kantor'],
        'GA_PROFESIONAL': cum['profesional'], 'GA_ATK': cum['atk']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # Revisi 11: akun biaya konversi diserap dan hubungan kontrol TB (KEBIJAKAN bagian O)
    akun['BIAYA_DISERAP'] = DISERAP[t]
    AKUN_NERACA = {'KAS', 'PIUTANG', 'CKPN', 'PERS_BAHAN', 'PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'PREPAID',
                   'UTANG_USAHA', 'UTANG_LAIN', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'LIAB_SEWA',
                   'UTANG_BANK', 'UTANG_PPN', 'PPN_MASUK', 'UTANG_PPH', 'PPH25', 'MODAL', 'PROVISI', 'AKUM_OCI', 'ASET_PAJAK_TANGGUHAN'}
    assert sum(v for k_, v in akun.items() if k_ in AKUN_NERACA) - x['sl'] == 0, t      # SALDO_LABA (kredit) tidak ditulis di kunci, dihitung di sini
    for k_, nl_ in akun.items():                                                         # akun laba rugi yang ditulis = hitungan lengkap di hitung.py
        if k_ in LRK[t]: assert nl_ == LRK[t][k_], (t, k_)
        else: assert k_ in AKUN_NERACA or k_.startswith(('GA_', 'OVH_', 'BPJS_')), (t, k_)
    KONTROL_TB.append((t, sum(LRK[t][k_] for k_ in LRK[t] if k_ != '_lb_kum'), LRK[t]['_lb_kum'], LRK[t]['IDLE']))
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; k = IK[t]
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S:
        kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s]); kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
        kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for p in P:
        kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p]); kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E3.VOL_IKUTAN', ix(b=DEBU), t, k['bentuk']); kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=DEBU), t, k['ju'])
    kr('L2.E3.PDPT_IKUTAN', ix(b=DEBU), t, k['pdpt']); kr('L2.E3.HPP_IKUTAN', ix(b=DEBU), t, k['hpp'])
    kr('L2.E3.SALDO_IKUTAN', ix(b=DEBU), t, k['ev'])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, h['h']); kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp'])
        kr('L2.E3.HARGA_RATA', ix(m=m), t, h['avg']); kr('L2.E3.SALDO_BAHAN', ix(m=m), t, h['ev'])
    kr('L2.E3.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E3.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E3.POOL_AIR_GERAK', '', t, c_['gerak']['air dan utilitas'])
    kr('L2.E3.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, c['kredit']); kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot'])
        kr('L2.E3.UPAH_PRODUK', ix(p=p), t, c['upah']); kr('L2.E3.OVH_GERAK', ix(p=p), t, c['ovh_gerak'])
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1']); kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp']); kr('L2.E3.HPP', ix(p=p), t, c['hpp'])
        kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
    kr('L3.PRD05.HARGA_JAGUNG_ALL_IN', '', t, jagung_all_in(t))
    for p in P: kr('L3.PRD05.REND_KEMAS', ix(p=p), t, REND_KEMAS[p])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: rd(OUT + '/' + f)
def dims_of(row): return [d for d in row['dimensi'].split(',') if d and d != '-']
def keys_of(idx): return [kv.split('=')[0] for kv in idx.split('|')] if idx else []
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx, per), v in ISI.items():
    assert id_ in di, id_
    assert keys_of(idx) == dims_of(di[id_]), (id_, idx)
ps = {r['id']: r for r in rdo('POS-SALDO.csv')}
for (id_, idx), v in SAW.items():
    assert id_ in ps, id_
    assert keys_of(idx) == dims_of(ps[id_]), (id_, idx)
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR: assert keys_of(idx) == dims_of(prr[id_]), (id_, idx)
angset = {(a['dimensi'], a['anggota']) for a in ANG}
for (id_, idx, per) in ISI:
    for kv in (idx.split('|') if idx else []):
        d, v = kv.split('=', 1); assert (d, v) in angset, (id_, kv)
for id_, idx, t, v in KR:
    for kv in (idx.split('|') if idx else []):
        d, v = kv.split('=', 1); assert (d, v) in angset, (id_, kv)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SAW.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
    else: assert v == 0 or id_ in ('L2.E3.STOK_UNIT', 'L2.E3.STOK_JADI_UNIT', 'L2.E3.STOK_IKUTAN_UNIT'), id_
for a, v in TB0.items(): assert abs(sa_sum.get(a, 0)) == abs(v), (a, sa_sum.get(a), v)
for a, v in sa_sum.items(): assert abs(TB0.get(a, 0)) == abs(v), (a, v)
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
tak_dipakai = sorted({k[0] for k in ISI} - USED)
print('kunci.csv', len(KU), '| kunci_rinci.csv', len(KR), '| id rinci', len(krid), '| pos laporan', len(pl))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
print('input yang tidak dipakai hitungan:', tak_dipakai)
for t_, s_, lb_, id_ in KONTROL_TB: print('kontrol TB', t_, 'neraca 0 | jumlah laba rugi', rnd(s_), '= -', rnd(lb_), '+ IDLE', rnd(id_), '| BIAYA_DISERAP', rnd(DISERAP[t_]), '| aset', rnd(R[t_]['aset']), 'liab+ek', rnd(R[t_]['liab'] + R[t_]['ek']), 'kas', rnd(R[t_]['kas']))
