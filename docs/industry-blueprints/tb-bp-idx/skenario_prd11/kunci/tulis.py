# Menulis kunci.csv dan kunci_rinci.csv PRD-11 dari hitung.py (hitung tangan penyusun kunci).
# masukan/ hanya dibaca, tidak ditulis.
exec(open('/home/claude/skenario_prd11/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
KONTROL_TB = []
cum = {}
def acc(k_, val): cum[k_] = cum.get(k_, F(0)) + F(val)
for i, t in enumerate(T):
    x = R[t]
    for k_ in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pd_ik', 'hpp_p', 'idle', 'afk', 'hpp_ik', 'energi', 'kirim', 'komisi',
               'promosi', 'listing', 'bck', 'olah_ik', 'imbal', 'bunga_bank', 'bunga_sewa', 'pdpt_bunga', 'laba_lepas', 'lain_in',
               'peny_fa', 'peny_rou', 'jasa', 'pjk_tgh'):
        acc(k_, x[k_])
    for k_ in ('kot', 'pot', 'kl', 'ret'): acc(k_, sum(r_[k_] for r_ in x['rev'].values()))
    pool = CO[t]['_']['pool']; ger = CO[t]['_']['gerak']
    acc('OVH_LISTRIK', pool['listrik pabrik'] + ger['listrik pabrik']); acc('OVH_AIR', pool['air dan utilitas'] + ger['air dan utilitas'])
    acc('OVH_PEML_MESIN', pool['pemeliharaan mesin'] + ger['pemeliharaan mesin'])
    acc('OVH_PEML_BANG', pool['pemeliharaan bangunan']); acc('OVH_RT_PABRIK', pool['rumah tangga pabrik'])
    acc('OVH_MUTU', pool['mutu dan sanitasi']); acc('OVH_ASURANSI_PABRIK', pool['asuransi pabrik'])
    acc('GAJI_POKOK', sum(SD[t][k]['gaji'] for k in K)); acc('UPAH_HARIAN', sum(SD[t][k]['upah_hb'] for k in K))
    acc('THR', sum(SD[t][k]['thr'] for k in K)); acc('BONUS', sum(SD[t][k]['bon'] for k in K))
    for pg in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): acc('BPJS_' + pg, sum(SD[t][k]['bp'][pg] for k in K))
    for g in GA_ID: acc(GA_AKUN[g], x['ga'][g])
    acc('AMORT_PREPAID', PP[t]['amort'])
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pjk_tgh'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci_t'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci_t'], 'L1.13.AKUM_OCI': x['oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci_t'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # neraca: saldo akhir
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -sum(x['pin'].values()), 'PROVISI': -x['provisi'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['pph']), 'PPH25': cum['pph25'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'],
        # laba rugi: kumulatif sejak Januari (KEBIJAKAN O.2), debit positif, kredit negatif
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'RETUR': cum['ret'], 'PDPT_SAMPINGAN': -cum['pd_ik'],
        'HPP': cum['hpp_p'], 'AFKIR': cum['afk'], 'IDLE': cum['idle'], 'VARIANS': 0, 'HPP_IKUTAN': cum['hpp_ik'],
        'ENERGI': cum['energi'],
        'OVH_LISTRIK': cum['OVH_LISTRIK'], 'OVH_AIR': cum['OVH_AIR'], 'OVH_PEML_MESIN': cum['OVH_PEML_MESIN'],
        'OVH_PEML_BANG': cum['OVH_PEML_BANG'], 'OVH_RT_PABRIK': cum['OVH_RT_PABRIK'], 'OVH_MUTU': cum['OVH_MUTU'],
        'OVH_ASURANSI_PABRIK': cum['OVH_ASURANSI_PABRIK'],
        'GAJI_POKOK': cum['GAJI_POKOK'], 'UPAH_HARIAN': cum['UPAH_HARIAN'], 'THR': cum['THR'], 'BONUS': cum['BONUS'],
        'BPJS_KES': cum['BPJS_KES'], 'BPJS_JHT': cum['BPJS_JHT'], 'BPJS_JKK': cum['BPJS_JKK'], 'BPJS_JKM': cum['BPJS_JKM'],
        'BPJS_JP': cum['BPJS_JP'], 'IMBALAN': cum['imbal'], 'PENY': cum['peny_fa'], 'PENY_ROU': cum['peny_rou'],
        'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'], 'LISTING': cum['listing'],
        'CKPN_BEBAN': cum['bck'], 'JUAL_KHUSUS': cum['olah_ik']}
    for g in GA_ID: akun[GA_AKUN[g]] = cum[GA_AKUN[g]]
    akun.update({'AMORT_PREPAID': cum['AMORT_PREPAID'], 'JASA_MANAJEMEN': cum['jasa'], 'LABA_JUAL_ASET': -cum['laba_lepas'],
                 'LAIN_LAIN': -cum['lain_in'], 'PROVISI_BEBAN': 0, 'PDPT_BUNGA': -cum['pdpt_bunga'], 'BUNGA_BANK': cum['bunga_bank'],
                 'BUNGA_SEWA': cum['bunga_sewa'], 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0, 'PPH_FINAL': 0,
                 'PAJAK_TANGGUHAN': cum['pjk_tgh'], 'PAJAK_KINI': cum['pph']})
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
        else: assert k_ in AKUN_NERACA or k_.startswith(('GA_', 'OVH_', 'BPJS_')) or k_ in ('VARIANS', 'SELISIH_KURS', 'DERIVATIF_LR', 'PPH_FINAL'), (t, k_)
    KONTROL_TB.append((t, sum(LRK[t][k_] for k_ in LRK[t] if k_ != '_lb_kum'), LRK[t]['_lb_kum'], LRK[t]['IDLE']))
    lr11 = sum(v for k_, v in akun.items() if k_ not in AKUN_NERACA)                    # di paket ini semua akun laba rugi ditulis
    assert lr11 == -LRK[t]['_lb_kum'] + LRK[t]['IDLE'], (t, float(lr11))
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
    for s in S: kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for s in S: kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for s in S: kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
    for s in S: kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    for p in P: kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    for b in B: kr('L2.E3.VOL_IKUTAN', ix(b=b), t, IK[t][b]['bentuk'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT[t][p])
    for b in B: kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=b), t, IK[t][b]['ju'])
    for b in B: kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, IK[t][b]['pdpt'])
    for b in B: kr('L2.E3.HPP_IKUTAN', ix(b=b), t, IK[t][b]['hpp'])
    for b in B: kr('L2.E3.SALDO_IKUTAN', ix(b=b), t, IK[t][b]['ev'])
    for m in M: kr('L2.E3.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: kr('L2.E3.HARGA_BAHAN', ix(m=m), t, BH[t][m]['h'])
    for m in M: kr('L2.E3.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: kr('L2.E3.HARGA_RATA', ix(m=m), t, BH[t][m]['avg'])
    for m in M: kr('L2.E3.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E3.UPAH_VARIABEL', '', t, UPAH_VAR[t])
    for p in P: kr('L2.E3.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    kr('L2.E3.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E3.POOL_AIR_GERAK', '', t, c_['gerak']['air dan utilitas'])
    kr('L2.E3.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    for p in P: kr('L2.E3.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs'])
    kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P: kr('L2.E3.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: kr('L2.E3.BIAYA_PROD', ix(p=p), t, CO[t][p]['biaya'])
    for p in P: kr('L2.E3.SALDO_WIP', ix(p=p), t, CO[t][p]['wip1'])
    for p in P: kr('L2.E3.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: kr('L2.E3.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: kr('L2.E3.AFKIR', ix(p=p), t, CO[t][p]['afk'])
    for p in P: kr('L2.E3.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
    for p in P:
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
    for p in P: kr('L3.PRD11.REND_KERING', ix(p=p), t, REND[t][p][S_KER])
    for p in P: kr('L3.PRD11.KEMASAN_KG', ix(p=p), t, kemasan_kg(t, p))
    for p in P: kr('L3.PRD11.REND_KEMAS', ix(p=p), t, REND[t][p][S_KEM])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
def dims_of(s): return [d for d in s.split(',') if d and d != '-']
def idx_dims(idx): return [kv.split('=')[0] for kv in idx.split('|')] if idx else []
for (id_, idx, per) in ISI:
    assert id_ in di, id_
    assert idx_dims(idx) == dims_of(di[id_]['dimensi']), (id_, idx, di[id_]['dimensi'])
ps = {r['id']: r for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA:
    assert id_ in ps, id_
    assert idx_dims(idx) == dims_of(ps[id_]['dimensi']), (id_, idx)
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, val in KR: assert idx_dims(idx) == dims_of(prr[id_]['dimensi']), (id_, idx)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for row in [[k[0], k[1]] for k in ISI] + [[k[0], k[1]] for k in SA] + KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, val = kv.split('=', 1); assert (d, val) in angset, (row[0], kv)
# tiap baris KR: satu kombinasi anggota lengkap per bulan
from itertools import product
need = 0
for id_, r in prr.items():
    ds = dims_of(r['dimensi']); need += len(T) * (math.prod(len(mem(d)) for d in ds) if ds else 1)
assert need == len(KR), (need, len(KR))
assert len(KU) == len({(r[0], r[1]) for r in KU})
bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x {len(T)} + {len(akun)} akun x {len(T)})', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
for t_, s_, lb_, id_ in KONTROL_TB: print('kontrol TB', t_, 'neraca 0 | jumlah laba rugi', rnd(s_), '= -', rnd(lb_), '+ IDLE', rnd(id_), '| BIAYA_DISERAP', rnd(DISERAP[t_]), '| aset', rnd(R[t_]['aset']), 'liab+ek', rnd(R[t_]['liab'] + R[t_]['ek']), 'kas', rnd(R[t_]['kas']))
