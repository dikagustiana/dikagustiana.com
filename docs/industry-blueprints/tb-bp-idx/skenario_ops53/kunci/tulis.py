# Menulis kunci.csv dan kunci_rinci.csv OPS-53 dari hitung.py. masukan/ hanya dibaca.
exec(open('/home/claude/skenario_ops53/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
NOL = ['VARIANS', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'UM_JUAL', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN', 'DERIVATIF',
       'UTANG_PPH_FINAL', 'GA_PERJALANAN', 'GA_IZIN', 'GA_ASURANSI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_LAIN_UMUM']
assert {i_ for i_, _ in GA} <= {'L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
                                'L1.10.PROFESIONAL_DASAR', 'L1.10.TI_DASAR', 'L1.10.BANK_DASAR'}
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {G4: 'K8_OVH_PEML_ALAT', G5: 'K8_OVH_KENDARAAN', G6: 'K8_OVH_LISENSI', G7: 'K8_OVH_UTIL_OPS',
       G8: 'K8_OVH_ASURANSI_OPS', G9: 'K8_OVH_PELATIHAN', G10: 'K8_OVH_PEML_FASILITAS'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI', 'L1.10.BANK_DASAR': 'GA_BANK'}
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
    rv_ = x['rev'].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'K8_PERS_HABIS': x['pers'], 'K8_ASET_KONTRAK': x['ak_tot'], 'K8_UM_DINAS': x['umd'],
        'K18_ASET_PENGEMBANGAN': x['pengembangan'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'K8_LIAB_MUKA': -x['lk_tot'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl'],
        # akun yang menurut O.2 bernilai nol di masukan ini
        **{a_: 0 for a_ in NOL},
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K8_PDPT_JASA': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('disk', sum(v['disk'] for v in rv_)),
        'K8_POT_SLA': acc('sla', sum(v['sla'] for v in rv_)), 'K8_PDPT_ULANG': -acc('ulang', x['tagih_dinas']),
        'K8_DINAS': acc('dinas', x['dinas']), 'K8_SUBKON': acc('sub', x['sub']), 'K8_LAIN': acc('blain', x['blain']),
        'K8_HPP': acc('_bahan', sum(INV[t][m]['nilai_pakai'] for m in M)), 'KAPITALISASI_BIAYA': -acc('_kap', x['kapital']),
        'K18_BEBAN_AMORT_PENGEMBANGAN': acc('amortdev', x['amort']),
        'IDLE': acc('idle', x['idle']), 'K8_BENCH': acc('bench', x['bench']),
        'JUAL_KHUSUS': acc('khusus', x['jual_khusus']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir berjumlah nol. IDLE dan K8_BENCH dikeluarkan (reklasifikasi dari akun menurut sifat).
    tb = (sum(F(v) for k_, v in akun.items() if k_ not in ('IDLE', 'K8_BENCH', 'SALDO_LABA'))
          - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1]))
    assert tb == 0, (t, float(tb))
    # O.2: jumlah akun laba rugi = -(laba bersih kumulatif) + IDLE + K8_BENCH
    lrj = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8')) if r['jenis'] in ('pendapatan', 'beban')}
    assert sum(F(z) for k_, z in akun.items() if k_ in lrj) == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'], t
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KRW = []
def enam(x):
    x = F(x); n = abs(x) * 10**6; q_ = (n + F(1, 2)).__floor__(); s_ = '-' if x < 0 and q_ else ''
    return f"{s_}{q_ // 10**6}.{q_ % 10**6:06d}"
def kr(id_, idx, t, x): KRW.append([id_, idx, t, enam(x)])
for t in T:
    c_ = CO[t]['_']; x = R[t]; j = JM[t]
    for p, c in PC:
        r_ = REV[t][(p, c)]; i_ = ix(p=p, c=c)
        for id_, f_ in (('L3.OPS53.VOL_LAYANAN', 'minta'), ('L3.OPS53.HARGA_UNIT', 'harga'), ('L3.OPS53.POTONGAN_KPI_PCT', 'pct'),
                        ('L3.OPS53.TUGAS_TERJADWAL', 'tugas'), ('L2.E8.PDPT_KOTOR', 'kot'), ('L2.E8.POTONGAN_SLA', 'sla'),
                        ('L2.E8.PDPT_NETO', 'neto')): kr(id_, i_, t, r_[f_])
    for p in P:
        for r in RR: kr('L3.OPS53.JAM_UNIT_LOKASI', ix(p=p, r=r), t, JU[t][(p, r)])
        for m in M: kr('L2.E8.PAKAI', ix(p=p, m=m), t, PK[t][(p, m)])
        i_ = ix(p=p); d = DL[t][p]; h = CO[t][p]
        for id_, x_ in (('VOL_KERJA_P', VP[t][p]['kerja']), ('PDPT_TAGIH_DINAS', d['tagih']), ('JAM_ORANG_P', j['jo'][p]),
                        ('JAM_ALAT_P', j['ja'][p]), ('BIAYA_DINAS', d['dinas']), ('BIAYA_SUBKON', d['sub']), ('OVH_GERAK', h['ovh_gerak']),
                        ('OVH_PRODUK', h['ovh']), ('UPAH_PRODUK', h['upah']), ('HPP', h['hpp'])): kr('L2.E8.' + id_, i_, t, x_)
    for c in C:
        i_ = ix(c=c); k_ = KT[t][c]; l_ = LK[t][c]
        kr('L3.OPS53.JAM_RENCANA_LOKASI', i_, t, l_['jam']); kr('L3.OPS53.BIAYA_LOKASI', i_, t, l_['biaya']); kr('L3.OPS53.MARGIN_LOKASI', i_, t, l_['margin'])
        kr('L2.E8.ASET_BELUM_TAGIH', i_, t, k_['ak']); kr('L2.E8.DIAKUI_DARI_MUKA', i_, t, k_['diakui']); kr('L2.E8.TAGIHAN', i_, t, k_['tagihan']); kr('L2.E8.IF_DASAR_PPN', i_, t, k_['dppn'])
    for r in RR: kr('L2.E8.JAM_TERSEDIA', ix(r=r), t, TN[t][r]['reg']); kr('L2.E8.JAM_DIBUTUHKAN', ix(r=r), t, j['r'][r]['butuh'])
    for m in M:
        n = INV[t][m]; i_ = ix(m=m)
        kr('L2.E8.BELI_RP', i_, t, n['beli_rp']); kr('L2.E8.HARGA_RATA', i_, t, n['avg']); kr('L2.E8.SALDO_BAHAN', i_, t, n['ev'])
    for id_, x_ in (('UTIL_PENENTU', j['upen']), ('TERSERAP_PCT', j['serap']), ('KAPITAL_PENGEMBANGAN', DV[t]['kap']),
                    ('AMORT_PENGEMBANGAN', DV[t]['amort']), ('SALDO_PENGEMBANGAN', DV[t]['saldo']),
                    ('UPAH_VARIABEL', SD[t]['LANGSUNG']['harian']), ('FAKTOR_SERAP', c_['fs']), ('IDLE', c_['idle']),
                    ('BENCH', c_['bench'])): kr('L2.E8.' + id_, '', t, x_)
prr = {r['id']: r for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8'))}
uid = list(prr); KRW.sort(key=lambda r: uid.index(r[0]))        # urutan POS-RINCI, bulan tetap berurutan
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KRW)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rd('DAFTAR-INPUT.csv')}; ps = {r['id'] for r in rd('POS-SALDO.csv')}
assert {k_[0] for k_ in ISI} <= di and {k_[0] for k_ in SAW} <= ps
tb0 = {r['akun']: F(r['nilai']) for r in baca('tb_awal.csv')}
assert sum(tb0.values()) == 0
SEL = {'KAS': O['kas'], 'PIUTANG': sum(O['piutang'].values()), 'CKPN': -sum(O['ckpn'].values()), 'K8_ASET_KONTRAK': sum(O['aset_kontrak'].values()),
       'K8_LIAB_MUKA': -sum(O['liab_kontrak'].values()), 'K8_PERS_HABIS': sum(O['pers'].values()), 'K8_UM_DINAS': O['um_dinas'],
       'K18_ASET_PENGEMBANGAN': O['pengembangan'], 'ASET_TETAP': sum(AS[a_][4] for a_ in A),
       'AKUM': -sum(AS[a_][5] for a_ in A), 'UTANG_BANK': -sum(O['pinjaman'].values()), 'PREPAID': O['prepaid'], 'AKRUAL': -O['akrual'],
       'PROVISI': -O['provisi'], 'UTANG_USAHA': -O['utang_bahan'], 'UTANG_LAIN': -O['utang_lain'], 'UM_BELI': O['um_pemasok'],
       'UTANG_GAJI': -sum(O['gaji'].values()), 'UTANG_BPJS': -sum(O['bpjs'].values()), 'UTANG_THR': -sum(O['thr'].values()),
       'UTANG_BONUS': -sum(O['bonus'].values()), 'LIAB_IMBALAN': -O['imbalan'], 'UTANG_PPN': -O['ppn'], 'UTANG_PPH': -O['pph'],
       'ASET_PAJAK_TANGGUHAN': O['pt'], 'MODAL': -O['modal'], 'SALDO_LABA': -O['saldo_laba']}
assert SEL == tb0, {k_: (SEL.get(k_), tb0.get(k_)) for k_ in set(SEL) | set(tb0) if SEL.get(k_) != tb0.get(k_)}
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]; akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) == {k_ for k_ in kpos if not k_.startswith('AKUN:')}
assert {k_[5:] for k_ in kpos if k_.startswith('AKUN:')} <= akun_ok
print('akun tidak ditulis:', sorted(akun_ok - {k_[5:] for k_ in kpos if k_.startswith('AKUN:')}))
assert len(KU) == len({(r[0], r[1]) for r in KU}) == 3 * len(kpos)
assert {r[0] for r in KRW} == set(prr) and len({tuple(r[:3]) for r in KRW}) == len(KRW)
UK = {'p': P, 'c': C, 'r': RR, 'm': M}
for id_, r in prr.items():
    want = 3
    for d in r['dimensi'].split(','):
        if d and d != '-': want *= len(UK[d])
    assert sum(z[0] == id_ for z in KRW) == want, id_
# angka contoh yang tertulis di KEBIJAKAN, sebagai uji silang
def dekat(x, s, d): assert abs(F(x) - F(s)) <= F(1, 2 * 10**d) + F(1, 10**9), (float(x), s)
KC = 'lokasi kawasan komersial'; J, FB, MR = T
dekat(sum(NETO_C[J].values()), '2347328500', 0); dekat(R[J]['tagih_dinas'], '2259000', 0); dekat(KT[J][KC]['dppn'], '731448887.10', 2); dekat(KT[J][KC]['tagihan'], '431448887.10', 2)
dekat(KT[J][KC]['ak'], '209199612.90', 2); dekat(CO[FB]['_']['idle'], '25444421.59', 2); dekat(CO[FB]['_']['fs'], '0.910243', 6)
for t, a_, b_, c in zip(T, ('0.921809', '0.782489', '0.917163'), ('0.983884', '0.819218', '0.983884'), ('202747.49', '405494.98', '729890.96')):
    dekat(JM[t]['serap'], a_, 6); dekat(JM[t]['upen'], b_, 6); dekat(DV[t]['amort'], c, 2)
dekat(PV, '912257402.63', 2); dekat(R[J]['pph_ytd'], '48462951.25', 2); dekat(R[FB]['pph_ytd'], '8105563.45', 2); dekat(R[FB]['pph'], '-40357387.81', 2)
dekat(JM[J]['jo'][PTB], '881.4', 6); dekat(JM[J]['ja'][PTB], '532.35', 6); dekat(JM[J]['r'][RR[0]]['butuh'], '16950.96', 6)
dekat(PK[J][(P[0], M[0])], '1197.684', 6); dekat(INV[J][M[0]]['target'], '878.5568', 4); dekat(DL[J][PTB]['dinas'], '4698720', 6)
bad = [(t, n, float(z)) for t, n, z in periksa() if z != 0]; assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan + {len(kpos) - len(pl)} akun, x 3) | kunci_rinci.csv', len(KRW), '| identitas', len(periksa()), 'butir nol | angka contoh kebijakan cocok')
