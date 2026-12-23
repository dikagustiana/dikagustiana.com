# Tulis kunci.csv dan kunci_rinci.csv PRD-61 dari hitung.py (tidak menyentuh masukan/).
import csv, hashlib
_src = open('/home/claude/skenario_prd61/kunci/hitung.py', encoding='utf-8').read().replace("if __name__ == '__main__':", 'if False:')
exec(_src)

def W(path, header, rws):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rws)
def rnd(x, d=0):
    x = F(x) * (10 ** d)
    n = int((abs(x) + F(1, 2)).__floor__())
    n = n if x >= 0 else -n
    if d == 0: return str(n)
    s = f'{abs(n):0{d + 1}d}'
    return ('-' if n < 0 else '') + s[:-d] + '.' + s[-d:]

bad = [k for k, x in CHECK.items() if abs(x) > F(1, 10 ** 6)]
assert not bad, bad

# ------------------------------------------------------------------ kunci.csv
KU = []
cum = {k: F(0) for k in ['ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29']}
LR = {}
def addlr(k, x): LR[k] = LR.get(k, F(0)) + F(x)
for t in T:
    x = R[t]
    cum['ppn_k'] += x['ppn_k']; cum['setor'] += x['setor']; cum['ppn_m'] += x['ppn_m']; cum['pph'] += x['pph']
    cum['pph25'] += PPH25[t]; cum['pph29'] += PPH29[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['ptang_b'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    # ---- akun neraca: saldo akhir, debit positif
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PPH25': cum['pph25'], 'PPN_MASUK': cum['ppn_m'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PENYISIHAN_PERS': -(x['cadb'] + x['cadj']),
        'K20_PIUTANG_BRUTO': sum(EN[t][p]['bruto'] for p in P), 'K20_ASET_HAK_KEMBALI': sum(EN[t][p]['hak'] for p in P),
        'K20_PIUTANG_PPNBM': sum(EN[t][p]['piut_pb'] for p in P),
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']),
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['pph'] - cum['pph29']),
        'K18_PROVISI_GARANSI': -sum(EN[t][p]['gar'] for p in P), 'K20_LIAB_DISKON': -sum(EN[t][p]['liab_d'] for p in P),
        'K20_LIAB_RETUR': -sum(EN[t][p]['liab_r'] for p in P), 'K20_UTANG_PPNBM': -sum(EN[t][p]['utang_pb'] for p in P),
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'], 'MODAL': -x['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # ---- akun laba rugi: kumulatif (O.2)
    rv_ = REV[t]
    addlr('PENJUALAN', -sum(r['kot'] for r in rv_.values())); addlr('POTONGAN', sum(r['pot'] for r in rv_.values()))
    addlr('RETUR', sum(r['ret'] for r in rv_.values())); addlr('KLAIM', sum(r['kl'] for r in rv_.values())); addlr('PDPT_SAMPINGAN', 0)
    addlr('HPP', x['hpp_p']); addlr('IDLE', x['idle']); addlr('AFKIR', x['afk']); addlr('K18_BEBAN_GARANSI', x['bgar'])
    addlr('K20_BEBAN_HAK_KEMBALI', x['bhak']); addlr('BEBAN_NRV', x['usang'])
    for k0 in ['VARIANS', 'JUAL_KHUSUS', 'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_AMORT_PENGEMBANGAN', 'K3_ROYALTI']:
        addlr(k0, 0)
    addlr('BIAYA_DISERAP', -sum(CO[t][p]['upah']['tot'] + CO[t][p]['en'] + CO[t][p]['ovh'] for p in P))
    addlr('ENERGI', x['energi'])
    c_ = CO[t]['_']
    for g, ak in zip(G[3:], ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']):
        addlr(ak, c_['pool'][g] + c_['keg'][g])
    addlr('GAJI_POKOK', sum(SD[t][k]['gaji'] for k in K)); addlr('UPAH_HARIAN', SD[t]['LANGSUNG']['harian'])
    addlr('THR', sum(SD[t][k]['thr'] for k in K)); addlr('BONUS', sum(SD[t][k]['bon'] for k in K))
    for pg in PROG: addlr('BPJS_' + pg, sum(SD[t][k]['bp'][pg] for k in K))
    addlr('IMBALAN', IMBAL[t])
    addlr('KIRIM', x['kirim']); addlr('KOMISI', x['komisi']); addlr('PROMOSI', x['promosi']); addlr('LISTING', x['listing'])
    addlr('CKPN_BEBAN', x['bck'])
    for g in GA_IDS: addlr('GA_' + g, x['ga'][g])
    addlr('AMORT_PREPAID', PP[t]['amort']); addlr('PENY', sum(FA[t][a]['peny'] for a in A)); addlr('PENY_ROU', LS[t]['peny'])
    addlr('BUNGA_SEWA', LS[t]['bunga']); addlr('BUNGA_BANK', x['bunga_ki'] + x['bunga_rk']); addlr('PDPT_BUNGA', -PDPT_BUNGA[t])
    addlr('PAJAK_KINI', x['pph'])
    for k0 in ['LAIN_LAIN', 'LABA_JUAL_ASET', 'PAJAK_TANGGUHAN', 'PPH_FINAL', 'PROVISI_BEBAN', 'JASA_MANAJEMEN', 'SELISIH_KURS', 'DERIVATIF_LR']:
        addlr(k0, 0)
    # ---- revisi 11: kontrol TB (presisi penuh, sebelum pembulatan)
    _k = CO[t]['_']
    serap_t = sum(CO[t][p]['upah']['tot'] + CO[t][p]['en'] + CO[t][p]['ovh'] for p in P)                                # biaya konversi (K-34)
    LBK = LBK + x['lb'] if t != T[0] else F(0) + x['lb']
    sifat = (sum(SD[t][k]['tot'] for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']) - 0
             + sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0)
             + sum(_k['pool'][g] + _k['keg'][g] for g in G[3:]) + x['energi'])
    assert sum(akun.values()) - x['sl'] == 0, t                                             # neraca (SALDO_LABA tidak ditulis di kunci)
    assert sum(LR.values()) == -LBK + LR['IDLE'], t                                     # laba rugi = -laba kumulatif + IDLE
    assert serap_t == sifat - x['idle'], t                                                  # diserap = biaya menurut sifat - menganggur
    assert (sum(CO[t][p]['bahan'] for p in P) + serap_t == sum(CO[t][p]['hpp'] + CO[t][p]['afk'] + CO[t][p]['wip1'] - CO[t][p]['wip0']
            + CO[t][p]['fg1'] - CO[t][p]['fg0'] for p in P)), t                             # arus persediaan
    print('kontrol TB', t, 'lulus; BIAYA_DISERAP bulan ini', rnd(-serap_t), 'kumulatif', rnd(LR['BIAYA_DISERAP']), '; laba kumulatif', rnd(LBK), '; IDLE kumulatif', rnd(LR['IDLE']))
    for k_, v_ in pos.items(): KU.append([k_, t, rnd(v_)])
    for k_, v_ in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v_)])
    for k_, v_ in LR.items(): KU.append(['AKUN:' + k_, t, rnd(v_)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))]
akun_tb = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
assert set(pl) == {r[0] for r in KU if not r[0].startswith('AKUN:')}
assert {r[0][5:] for r in KU if r[0].startswith('AKUN:')} <= akun_tb, {r[0][5:] for r in KU if r[0].startswith('AKUN:')} - akun_tb

# ------------------------------------------------------------------ kunci_rinci.csv
RI = []
def put(id_, idx, t, x): RI.append([id_, idx, t, rnd(x, 6)])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']
    for p in P:
        for s in S: put('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P: put('L2.E2.INPUT_UNIT', ix(p=p), t, PR[t][p]['inp'])
    for p in P: put('L2.E2.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for p in P: put('L2.E2.UNIT_HAPUS', ix(p=p), t, PR[t][p]['hapus'])
    for s in S: put('L2.E2.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for p in P: put('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    put('L2.E2.UTIL_PENENTU', '', t, cap['umax'])
    put('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for s in S: put('L2.E2.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
    for s in S: put('L2.E2.BIAYA_SHIFT', ix(s=s), t, cap['bshift'][s])
    for key, fld in [('L2.E2.PDPT_KOTOR', 'kot'), ('L2.E2.DISKON', 'pot'), ('L2.E2.PDPT_NETO', 'neto')]:
        for p in P:
            for c in C: put(key, ix(p=p, c=c), t, REV[t][(p, c)][fld])
    for m in M: put('L2.E2.HARGA_BAHAN', ix(m=m), t, BH[t][m]['h'])
    for m in M: put('L2.E2.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: put('L2.E2.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: put('L2.E2.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    put('L2.E2.UPAH_VARIABEL', '', t, sum(UPAH_VAR[t].values()))
    for p in P: put('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah']['tot'])
    for p in P: put('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en'])
    for g in G: put('L2.E2.POOL_NILAI', ix(g=g), t, c_['pool'][g])
    put('L2.E2.IDLE', '', t, c_['idle'])
    for p in P: put('L2.E2.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: put('L2.E2.BIAYA_PROD', ix(p=p), t, CO[t][p]['biaya'])
    for p in P: put('L2.E2.SALDO_WIP', ix(p=p), t, CO[t][p]['wip1'])
    for p in P: put('L2.E2.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: put('L2.E2.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: put('L2.E2.AFKIR', ix(p=p), t, CO[t][p]['afk'])
    for p in P: put('L2.E2.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
    for m in M: put('L2.E2.CAD_USANG_BAHAN', ix(m=m), t, BH[t][m]['cad'])
    for p in P: put('L2.E2.CAD_USANG_JADI', ix(p=p), t, CO[t][p]['cadj'])
    put('L2.E2.BEBAN_USANG', '', t, c_['usang'])
    for key, fld in [('L2.E2.BEBAN_GARANSI', 'bgar'), ('L2.E2.SALDO_GARANSI', 'gar'), ('L2.E2.LIAB_DISKON', 'liab_d'),
                     ('L2.E2.LIAB_RETUR', 'liab_r'), ('L2.E2.ASET_HAK', 'hak'), ('L2.E2.BEBAN_HAK_KEMBALI', 'bhak'),
                     ('L2.E2.UTANG_PPNBM', 'utang_pb'), ('L2.E2.PIUTANG_PPNBM', 'piut_pb')]:
        for p in P: put(key, ix(p=p), t, EN[t][p][fld])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
pr = [r['id'] for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8'))]
assert set(pr) == {r[0] for r in RI}, set(pr) ^ {r[0] for r in RI}

# ------------------------------------------------------------------ pemeriksaan id masukan (baca saja)
di = {r['id'] for r in csv.DictReader(open(OUT + '/DAFTAR-INPUT.csv', encoding='utf-8'))}
ps = {r['id'] for r in csv.DictReader(open(OUT + '/POS-SALDO.csv', encoding='utf-8'))}
miss_i = {k[0] for k in ISI} - di
miss_s = {k[0] for k in SA} - ps
print('id isian di luar DAFTAR-INPUT:', miss_i or '-')
print('id saldo_awal di luar POS-SALDO:', miss_s or '-')
for fn in ['kunci.csv', 'kunci_rinci.csv']:
    b = open(f'{OUT}/{fn}', 'rb').read()
    print(fn, b.count(b'\n'), 'baris (termasuk judul)', hashlib.md5(b).hexdigest())
