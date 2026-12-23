# Menulis kunci.csv dan kunci_rinci.csv OPS-38 dari hitung.py. masukan/ hanya dibaca.
from collections import Counter
exec(open('/home/claude/skenario_ops38/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
def W(p, kepala, baris):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w_ = csv.writer(f, lineterminator='\n'); w_.writerow(kepala); w_.writerows(baris)

# tb_awal selaras saldo_awal
TB0 = {r['akun']: F(r['nilai']) for r in baca(MAS + '/tb_awal.csv')}
assert sum(TB0.values()) == 0
_buka = {'KAS': O['kas'], 'PIUTANG': sum(O['piutang'].values()), 'CKPN': -sum(O['ckpn'].values()), 'ARM_DOCKING': sum(DOCK0.values()),
         'ARM_ASET_UNIT': sum(NB0.values()), 'ARM_PERS_OPS': sum(O['pers'].values()), 'ARM_UM_OPS': O['kasbon'], 'ARM_PIUTANG_KLAIM': O['piut_klaim'],
         'ASET_TETAP': sum(AS[a_][4] for a_ in A), 'AKUM': -sum(AS[a_][5] for a_ in A), 'UTANG_BANK': -sum(O['pinjaman'].values()), 'PREPAID': O['prepaid'],
         'AKRUAL': -O['akrual'], 'PROVISI': -O['provisi'], 'UTANG_USAHA': -O['utang_bahan'], 'UTANG_LAIN': -O['utang_lain'],
         'UM_JUAL': -sum(O['um_pelanggan'].values()), 'UM_BELI': O['um_pemasok'], 'UTANG_GAJI': -sum(O['gaji'].values()), 'UTANG_BPJS': -sum(O['bpjs'].values()),
         'UTANG_THR': -sum(O['thr'].values()), 'UTANG_BONUS': -sum(O['bonus'].values()), 'LIAB_IMBALAN': -O['imbalan'], 'UTANG_PPN': -O['ppn'],
         'UTANG_PPH': -O['pph'], 'ASET_PAJAK_TANGGUHAN': O['pt'], 'MODAL': -O['modal'], 'SALDO_LABA': -O['saldo_laba']}
assert _buka == TB0, {k_: (_buka.get(k_), TB0.get(k_)) for k_ in set(_buka) | set(TB0) if _buka.get(k_) != TB0.get(k_)}
KU, cum = [], {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {'asuransi armada': 'OVH_ARM_ASURANSI', 'izin dan uji berkala': 'OVH_ARM_IZIN', 'pemeliharaan pool': 'OVH_ARM_BENGKEL',
       'telematika': 'OVH_ARM_TELEMATIKA', 'utilitas pool': 'OVH_ARM_UTILITAS', 'rumah tangga pool': 'OVH_ARM_RT'}
TBK = []
lb_kum = F(0)
def neraca_akun(t):
    x = R[t]
    return {'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'PPN_MASUK': acc('ppn_m', x['ppn_m']), 'PPH25': acc('pph25', PPH25[t]),
        'ARM_PERS_OPS': x['pers'], 'ARM_UM_OPS': x['kasbon'], 'ARM_PIUTANG_KLAIM': x['pklaim'],
        'ARM_DOCKING': x['dock_saldo'], 'ARM_ASET_UNIT': x['nb_unit'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0,
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPN': -(x['ppn_akhir'] + cum['ppn_m']), 'UTANG_PPH': -(x['pph_akhir'] + cum['pph25']), 'UTANG_PPH_FINAL': 0,
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl']}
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
    ner = neraca_akun(t)
    rv_ = list(x['rev'].values()); bo = list(BO[t].values()); sd = list(SD[t].values())
    arus = {
        'ARM_PDPT_DASAR': -sum(r['kot'] for r in rv_), 'ARM_PDPT_TAMBAHAN': -sum(r['tamb'] for r in rv_), 'ARM_PDPT_LEWAT': -sum(r['lewat'] for r in rv_),
        'POTONGAN': sum(r['pot'] for r in rv_), 'KLAIM': sum(r['klaim'] for r in rv_), 'ARM_PDPT_KLAIM': -x['pulih'],
        'ARM_BBM': sum(b['bbm'] for b in bo), 'ARM_BAHAN_AWAT': sum(b['awat'] for b in bo), 'ARM_INPUT_LAIN': sum(b['lain_in'] for b in bo),
        'ARM_SERVIS': x['servis'], 'ARM_DARURAT': x['rusak'], 'ARM_UJ': x['uj'], 'ARM_RUTE': x['rute'], 'ARM_TANGANI': x['tangani'],
        'ARM_SEWA_VENDOR': x['vendor'], 'ARM_AMORT_DOCKING': x['amort_dock'], 'ARM_PENY_UNIT': x['peny_unit'], 'IDLE': x['idle'], 'VARIANS': 0,
        'GAJI_POKOK': sum(d['gaji'] for d in sd), 'UPAH_HARIAN': sum(d['upah_hb'] for d in sd), 'THR': sum(d['thr'] for d in sd),
        'BONUS': sum(d['bon'] for d in sd), 'BPJS_KES': sum(d['kes'] for d in sd), 'BPJS_JHT': sum(d['jht'] for d in sd),
        'BPJS_JKK': sum(d['jkk'] for d in sd), 'BPJS_JKM': sum(d['jkm'] for d in sd), 'BPJS_JP': sum(d['jp'] for d in sd),
        'IMBALAN': IMBAL[t], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'],
        'JUAL_KHUSUS': x['jual_khusus'], 'CKPN_BEBAN': x['bck'], 'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort'],
        'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'],
        'PDPT_BUNGA': -PDPT_BUNGA[t], 'LAIN_LAIN': -LAIN_LAIN[t], 'LABA_JUAL_ASET': -(x['laba_lepas'] + x['laba_lepas_unit']),
        'PROVISI_BEBAN': x['prov_b'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_pt'],
        'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_, ak in OVH.items(): arus[ak] = c_['pool'][g_] + c_['gerak'].get(g_, 0)
    for g_ in GA_ID: arus['GA_' + g_] = sum((v for (i2, d), v in x['ga'].items() if i2 == f'L1.10.{g_}_DASAR'), F(0))
    lr = {k_: acc('LR.' + k_, v) for k_, v in arus.items()}
    lb_kum += x['lb']
    TBK.append((t, sum(F(v) for v in ner.values()), sum(v for k_, v in lr.items() if k_ != 'IDLE') + lb_kum))
    assert TBK[-1][1] == 0 and TBK[-1][2] == 0, TBK[-1]                              # kontrol TB (O.2)
    if i == 0:                                                                        # akun pembuka selaras saldo_awal: mutasi diuji lewat kas
        assert TB0['SALDO_LABA'] == -x['sl0'] and TB0['KAS'] == x['kas0'] and TB0['UTANG_PPN'] == -x['ppn_awal'] and TB0['UTANG_PPH'] == -x['pph_awal']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in {**ner, **lr}.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
def d6(x):
    n_ = rnd(F(x) * 10 ** 6); s = f'{abs(n_):07d}'
    return ('-' if n_ < 0 else '') + s[:-6] + '.' + s[-6:]
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, d6(v)])
E, O8 = 'L2.E6.', 'L3.OPS38.'
for t in T:
    c_ = CO[t]['_']; x = R[t]
    for v in V:
        f = FL[t][v]; o = OPS[t][v]; b = BO[t][v]; e = EA[t][v]; k_ = CO[t][v]; iv = ix(v=v)
        for id_, val in ((O8 + 'HARI_TIDAK_SIAP', f['tdk']), (E + 'UNIT_HARI_SIAP', f['uhs']), (O8 + 'HARI_VOYAGE_RATA', HVR[t][v]),
                         (E + 'JARAK_TOTAL', o['total']), (E + 'BEBAN_BBM', b['bbm']), (E + 'BEBAN_RUTE', b['rute']), (E + 'BEBAN_TANGANI', b['tangani']),
                         (E + 'SEWA_VENDOR', b['vendor']), (E + 'BEBAN_SERVIS', b['servis']), (E + 'DOCKING_AMORT', e['amort']),
                         (E + 'DOCKING_SALDO', e['dsaldo']), (E + 'PENY_UNIT', e['peny']), (E + 'LABA_LEPAS', e['laba']),
                         (E + 'ASET_UNIT_SALDO', e['nb']), (E + 'UPAH_ARMADA', k_['upah']), (E + 'HARI_JALAN', k_['terpakai']),
                         (E + 'OVH_ARMADA', k_['ovh']), (E + 'HPP', k_['hpp']), (O8 + 'TCE_HARI', TCE[t][v])): kr(id_, iv, t, val)
        for m in M: kr(E + 'PAKAI', ix(v=v, m=m), t, o['pakai'][m])
        for c in C:
            r = x['rev'][(v, c)]
            for id_, val in ((O8 + 'HARI_LAYAR', r['hlayar']), (O8 + 'HARI_VOYAGE', r['hvoy']), (O8 + 'HARGA_VOYAGE', r['frt']), (E + 'MUATAN_EFEKTIF', r['mef']),
                             (E + 'PDPT_KOTOR', r['kot']), (O8 + 'JAM_LEWAT_LAYTIME', r['jl']), (E + 'PDPT_LEWAT', r['lewat']), (E + 'KLAIM', r['klaim']),
                             (E + 'PDPT_NETO', r['neto'])): kr(id_, ix(v=v, c=c), t, val)
    for m in M:
        n = INV[t][m]
        kr(E + 'BELI_UNIT', ix(m=m), t, n['beli']); kr(E + 'HARGA_RATA', ix(m=m), t, n['avg']); kr(E + 'SALDO_BAHAN', ix(m=m), t, n['ev'])
    for id_, val in (('KASBON_SALDO', x['kasbon']), ('PIUTANG_KLAIM', x['pklaim']), ('UPAH_VARIABEL', SD[t]['LANGSUNG']['upah_hb']),
                     ('POOL_ASURANSI', c_['asuransi']), ('POOL_BENGKEL_GERAK', c_['gerak']['pemeliharaan pool']),
                     ('POOL_UTILITAS_GERAK', c_['gerak']['utilitas pool']), ('FAKTOR_SERAP', c_['fs']), ('IDLE', c_['idle'])): kr(E + id_, '', t, val)
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
pl = [r['id'] for r in baca(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in baca(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos and all(p in pl or p[5:] in akun_ok for p in kpos)
assert set(TB0) <= {p[5:] for p in kpos if p.startswith('AKUN:')}
assert len({(r[0], r[1]) for r in KU}) == len(KU) == 3 * len(kpos)
prr = {r['id']: [d for d in r['dimensi'].split(',') if d != '-'] for r in baca(OUT + '/POS-RINCI.csv')}
cnt = Counter(r[0] for r in KR)
assert set(cnt) == set(prr), set(cnt) ^ set(prr)
for id_, dims in prr.items():
    want = 3
    for d in dims: want *= len(ANG[d])
    assert cnt[id_] == want, id_
assert all([kv.split('=')[0] for kv in idx.split('|') if kv] == prr[id_] for id_, idx, _, _ in KR)
assert len({tuple(r[:3]) for r in KR}) == len(KR)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'baris ({len(pl)} pos laporan + {len(kpos) - len(pl)} akun, x 3)', '| kunci_rinci.csv', len(KR), 'baris,', len(cnt), 'id')
print('akun tidak ditulis:', sorted(akun_ok - {p[5:] for p in kpos}))
print('identitas', len(periksa()), 'butir nol; kontrol TB nol tiap bulan')
