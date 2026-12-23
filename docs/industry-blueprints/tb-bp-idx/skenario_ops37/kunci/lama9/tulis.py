# Menulis kunci.csv dan kunci_rinci.csv OPS-37 dari hitung.py. masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops37/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(path, header, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w_ = csv.writer(f, lineterminator='\n'); w_.writerow(header); w_.writerows(rows)
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
assert sum(TB0.values()) == 0

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {'asuransi armada': 'OVH_ARM_ASURANSI', 'izin dan uji berkala': 'OVH_ARM_IZIN', 'pemeliharaan pool': 'OVH_ARM_BENGKEL',
       'telematika': 'OVH_ARM_TELEMATIKA', 'utilitas pool': 'OVH_ARM_UTILITAS', 'rumah tangga pool': 'OVH_ARM_RT'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI', 'L1.10.BANK_DASAR': 'GA_BANK'}
assert GAK == {'L1.10.' + s + '_DASAR': 'GA_' + s for s in GA_ID if 'L1.10.' + s + '_DASAR' in {i for i, _ in GA}}
# akun yang menurut O.2 (atau K-95, K-68) bernilai nol di paket ini
NOL = ['ARM_INPUT_LAIN', 'VARIANS', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'PIUTANG_TALANGAN', 'UTANG_PPH_FINAL', 'DERIVATIF',
       'KAS_DIBATASI_LAIN'] + ['GA_' + s for s in GA_ID if 'L1.10.' + s + '_DASAR' not in {i for i, _ in GA}]
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    rv_ = x['rev'].values(); bo = BO[t].values(); ea = EA[t].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'ARM_PERS_OPS': x['pers'], 'ARM_UM_OPS': x['kasbon'], 'ARM_PIUTANG_KLAIM': x['pklaim'],
        'ARM_DOCKING': x['dock_saldo'], 'ARM_ASET_UNIT': x['nb_unit'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25_T[t]),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'ARM_PDPT_DASAR': -acc('kot', sum(v['kot'] for v in rv_)), 'ARM_PDPT_TAMBAHAN': -acc('tamb', sum(v['tamb'] for v in rv_)),
        'ARM_PDPT_LEWAT': -acc('lewat', sum(v['lewat'] for v in rv_)),
        'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)), 'KLAIM': acc('klaim', sum(v['klaim'] for v in rv_)),
        'ARM_PDPT_KLAIM': -acc('pulih', x['pulih']),
        'ARM_BBM': acc('bbm', sum(b['bbm'] for b in bo)), 'ARM_BAHAN_AWAT': acc('awat', sum(b['awat'] for b in bo)),
        'ARM_SERVIS': acc('servis', x['servis']), 'ARM_DARURAT': acc('rusak', x['rusak']), 'ARM_UJ': acc('uj', x['uj']),
        'ARM_RUTE': acc('rute', x['rute']), 'ARM_TANGANI': acc('tangani', x['tangani']),
        'ARM_SEWA_VENDOR': acc('vendor', x['vendor']), 'ARM_AMORT_DOCKING': acc('adock', x['amort_dock']),
        'ARM_PENY_UNIT': acc('punit', x['peny_unit']), 'IDLE': acc('idle', x['idle']),
        'JUAL_KHUSUS': acc('khusus', x['jual_khusus']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL_T[t]),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA_T[t]), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas'] + x['laba_lepas_unit']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for p_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][p_] + c_['gerak'].get(p_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    # AKUN:IDLE dikeluarkan dari uji ini: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
    KU.append(['AKUN:SALDO_LABA', t, rnd(-x['sl'])])
    for ak in NOL: KU.append(['AKUN:' + ak, t, 0])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
r_ = lambda f: (lambda t, d: REV[t][(d['v'], d['c'])][f])
f_ = lambda f: (lambda t, d: FL[t][d['v']][f])
b_ = lambda f: (lambda t, d: BO[t][d['v']][f])
e_ = lambda f: (lambda t, d: EA[t][d['v']][f])
k_ = lambda f: (lambda t, d: CO[t][d['v']][f])
n_ = lambda f: (lambda t, d: INV[t][d['m']][f])
def mt_km(t, d):                                                             # O.1: tanpa indeks inflasi, tanpa servis tetap
    o = OPS[t][d['v']]
    return o['std'][BAN] * INV[t][BAN]['avg'] + o['servis_km'] + CO[t][d['v']]['alok'][G[2]] / o['total']
RIN = {
    'L3.OPS37.HARGA_TRIP': r_('tarif'), 'L2.E6.UNIT_AKHIR': f_('akhir'), 'L2.E6.UNIT_HARI_SIAP': f_('uhs'), 'L2.E6.VOL_SENDIRI': r_('sendiri'),
    'L2.E6.PDPT_KOTOR': r_('kot'), 'L2.E6.PDPT_TAMBAHAN': r_('tamb'), 'L2.E6.PDPT_LEWAT': r_('lewat'), 'L2.E6.DISKON': r_('pot'),
    'L2.E6.KLAIM': r_('klaim'), 'L2.E6.PDPT_NETO': r_('neto'), 'L3.OPS37.LF': r_('lf'),
    'L2.E6.JARAK_TOTAL': lambda t, d: OPS[t][d['v']]['total'], 'L2.E6.PAKAI': lambda t, d: OPS[t][d['v']]['pakai'][d['m']],
    'L2.E6.BELI_UNIT': n_('beli'), 'L2.E6.HARGA_RATA': n_('avg'), 'L2.E6.SALDO_BAHAN': n_('ev'),
    'L2.E6.BEBAN_BBM': b_('bbm'), 'L2.E6.BEBAN_BAHAN_AWAT': b_('awat'), 'L2.E6.BEBAN_UJ': b_('uj'), 'L2.E6.BEBAN_RUTE': b_('rute'),
    'L2.E6.BEBAN_TANGANI': b_('tangani'), 'L2.E6.KASBON_SALDO': lambda t, d: R[t]['kasbon'], 'L2.E6.SEWA_VENDOR': b_('vendor'),
    'L2.E6.BEBAN_SERVIS': b_('servis'), 'L2.E6.KLAIM_PULIH': b_('pulih'), 'L2.E6.PIUTANG_KLAIM': lambda t, d: R[t]['pklaim'],
    'L2.E6.LABA_LEPAS': e_('laba'), 'L2.E6.PENY_UNIT': e_('peny'), 'L2.E6.ASET_UNIT_SALDO': e_('nb'),
    'L2.E6.UPAH_VARIABEL': lambda t, d: SD[t]['LANGSUNG']['upah_hb'], 'L2.E6.UPAH_ARMADA': k_('upah'),
    'L2.E6.POOL_ASURANSI': lambda t, d: CO[t]['_']['asuransi'],
    'L2.E6.POOL_BENGKEL_GERAK': lambda t, d: CO[t]['_']['gerak'][G[5]], 'L2.E6.POOL_UTILITAS_GERAK': lambda t, d: CO[t]['_']['gerak'][G[7]],
    'L2.E6.UTIL_ARMADA': lambda t, d: CO[t]['_']['util'], 'L2.E6.FAKTOR_SERAP': lambda t, d: CO[t]['_']['fs'],
    'L2.E6.IDLE': lambda t, d: CO[t]['_']['idle'], 'L2.E6.OVH_ARMADA': k_('ovh'), 'L2.E6.HPP': k_('hpp'), 'L3.OPS37.MT_KM': mt_km}
def d6(x):                                                                   # enam desimal, tepat dari pecahan
    x = F(x); n = rnd(abs(x) * 10**6); s = f"{n // 10**6}.{n % 10**6:06d}"
    return '-' + s if x < 0 and n else s
import itertools
prr = rd(OUT + '/POS-RINCI.csv')
assert {r['id'] for r in prr} == set(RIN)
KR = []
for t in T:
    for r in prr:
        dims = [d for d in r['dimensi'].split(',') if d and d != '-']
        for komb in itertools.product(*[ANG[d] for d in dims]):
            d = dict(zip(dims, komb))
            KR.append([r['id'], ix(**d), t, d6(RIN[r['id']](t, d))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; akun_ok = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
kpos = {r[0] for r in KU}
assert len({(p, t) for p, t, _ in KU}) == len(KU) and set(pl) == {p for p in kpos if not p.startswith('AKUN:')}
assert {p[5:] for p in kpos if p.startswith('AKUN:')} <= set(akun_ok)
print('akun TB tidak ditulis:', [k for k in akun_ok if 'AKUN:' + k not in kpos])
# saldo awal lawan tb_awal per akun neraca (yang ditulis kunci)
buka = {'KAS': O['kas'], 'PIUTANG': sum(O['piutang'].values()), 'CKPN': -sum(O['ckpn'].values()), 'ARM_ASET_UNIT': sum(NB0.values()),
        'ARM_PERS_OPS': sum(O['pers'].values()), 'ARM_UM_OPS': O['kasbon'], 'ARM_PIUTANG_KLAIM': O['piut_klaim'],
        'ASET_TETAP': sum(AS[a][4] for a in A), 'AKUM': -sum(AS[a][5] for a in A), 'UTANG_BANK': -sum(O['pinjaman'].values()),
        'PREPAID': O['prepaid'], 'AKRUAL': -O['akrual'], 'PROVISI': -O['provisi'], 'UTANG_USAHA': -O['utang_bahan'], 'UTANG_LAIN': -O['utang_lain'],
        'UM_JUAL': -sum(O['um_pelanggan'].values()), 'UM_BELI': O['um_pemasok'], 'UTANG_GAJI': -sum(O['gaji'].values()),
        'UTANG_BPJS': -sum(O['bpjs'].values()), 'UTANG_THR': -sum(O['thr'].values()), 'UTANG_BONUS': -sum(O['bonus'].values()),
        'LIAB_IMBALAN': -O['imbalan'], 'UTANG_PPN': -O['ppn'], 'UTANG_PPH': -O['pph'], 'ASET_PAJAK_TANGGUHAN': O['pt'], 'MODAL': -O['modal'],
        'SALDO_LABA': -O['saldo_laba']}
assert buka == TB0, {k: (buka.get(k), TB0.get(k)) for k in set(buka) | set(TB0) if buka.get(k) != TB0.get(k)}
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]; assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos + {len(kpos) - len(pl)} akun, x 3)', '| kunci_rinci.csv', len(KR), f'({len(prr)} pos)', '| identitas', len(periksa()), 'butir nol')
for f in ('kunci.csv', 'kunci_rinci.csv'): print(f, hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest())
for t in T:
    x = R[t]; print(t, 'aset', rnd(x['aset']), 'liab+ekuitas', rnd(x['liab'] + x['ek']), 'kas', rnd(x['kas']), 'kas langsung', rnd(x['kas_langsung']))
