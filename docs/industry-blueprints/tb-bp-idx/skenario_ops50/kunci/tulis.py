# Menulis kunci.csv dan kunci_rinci.csv OPS-50 dari hitung.py (hitung tangan penyusun). Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops50/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def d6(x):                                                # 6 desimal, pembulatan persis dari pecahan
    n = rnd(F(x) * 10**6); s = '-' if n < 0 else ''; n = abs(n)
    return f"{s}{n // 10**6}.{n % 10**6:06d}"

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {G4: 'K8_OVH_PEML_ALAT', G5: 'K8_OVH_KENDARAAN', G6: 'K8_OVH_LISENSI', G7: 'K8_OVH_UTIL_OPS',
       G8: 'K8_OVH_ASURANSI_OPS', G9: 'K8_OVH_PELATIHAN', G10: 'K8_OVH_PEML_FASILITAS'}
GAK = {n: 'GA_' + n for n in GAN}
NOL = ['UM_JUAL', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'VARIANS']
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
        'MODAL': -x['modal'], 'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K8_PDPT_JASA': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('disk', sum(v['disk'] for v in rv_)),
        'K8_POT_SLA': acc('sla', sum(v['sla'] for v in rv_)), 'K8_PDPT_ULANG': -acc('ulang', x['tagih_dinas']),
        'K8_DINAS': acc('dinas', x['dinas']), 'K8_SUBKON': acc('sub', x['sub']), 'K8_LAIN': acc('blain', x['blain']),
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
    for ak in NOL: akun[ak] = 0
    akun['K8_HPP'] = acc('_bahan', sum(BB[t][(p, m)] for p in P for m in M))      # biaya bahan saja (O.2)
    akun['KAPITALISASI_BIAYA'] = -acc('_kap', x['kapital'])
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang O.2: neraca saldo akhir dan hubungan akun laba rugi dengan laba bersih kumulatif.
    # IDLE dan K8_BENCH dicatat dua kali (sudah ada di akun sifat).
    jenis = {r['kunci']: r['jenis'] for r in baca(OUT + '/AKUN-TB.csv')}
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('beban', 'pendapatan'))
    nr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    assert nr == 0, (t, float(nr))
    assert lr == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'], (t, float(lr))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KRW = []
def kr(id_, idx, t, v): KRW.append([id_, idx, t, d6(v)])
def krp(id_, t, f):
    for p in P: kr(id_, ix(p=p), t, f(p))
for t in T:
    c_ = CO[t]['_']; x = R[t]; j = JM[t]
    for p in P:
        for cc in C:
            rr = REV[t][(p, cc)]
            for id_, k_ in (('L3.OPS50.SAMPEL_UJI', 'uji'), ('L2.E8.PDPT_KOTOR', 'kot'), ('L2.E8.POTONGAN_SLA', 'sla'), ('L2.E8.PDPT_NETO', 'neto')):
                kr(id_, ix(p=p, c=cc), t, rr[k_])
        for m in M: kr('L2.E8.PAKAI', ix(p=p, m=m), t, PK[t][(p, m)])
    for s in S: kr('L3.OPS50.HENTI_PCT', ix(s=s), t, AL[t][s]['henti'])
    krp('L3.OPS50.JAM_ANALIS_PARAM', t, lambda p: JU[(p, AN)]); krp('L3.OPS50.JAM_SAMPLING_PARAM', t, lambda p: JU[(p, PS)])
    krp('L3.OPS50.PORSI_QC', t, lambda p: QCP[p]); krp('L3.OPS50.KM_PER_PARAM', t, lambda p: KMP[p])
    krp('L3.OPS50.GAS_PER_PARAM', t, lambda p: RESEP[(p, GS)]); krp('L2.E8.VOL_KERJA_P', t, lambda p: VP[t][p]['kerja'])
    krp('L2.E8.PDPT_TAGIH_DINAS', t, lambda p: DL[t][p]['tagih']); krp('L2.E8.JAM_ORANG_P', t, lambda p: j['jo'][p])
    krp('L2.E8.JAM_ALAT_P', t, lambda p: j['ja'][p]); krp('L2.E8.BIAYA_DINAS', t, lambda p: DL[t][p]['dinas'])
    krp('L2.E8.BIAYA_SUBKON', t, lambda p: DL[t][p]['sub']); krp('L2.E8.OVH_GERAK', t, lambda p: CO[t][p]['ovh_gerak'])
    krp('L2.E8.OVH_PRODUK', t, lambda p: CO[t][p]['ovh']); krp('L2.E8.UPAH_PRODUK', t, lambda p: CO[t][p]['upah'])
    krp('L2.E8.HPP', t, lambda p: CO[t][p]['hpp'])
    for r in RR:
        kr('L2.E8.JAM_TERSEDIA', ix(r=r), t, TN[t][r]['reg']); kr('L2.E8.JAM_DIBUTUHKAN', ix(r=r), t, j['r'][r]['butuh'])
    for cc in C:
        for id_, k_ in (('ASET_BELUM_TAGIH', 'ak'), ('DIAKUI_DARI_MUKA', 'diakui'), ('PDPT_MUKA', 'lk'), ('TAGIHAN', 'tagihan'), ('IF_DASAR_PPN', 'dppn')):
            kr('L2.E8.' + id_, ix(c=cc), t, KT[t][cc][k_])
    for m in M:
        for id_, k_ in (('BELI_RP', 'beli_rp'), ('HARGA_RATA', 'avg'), ('SALDO_BAHAN', 'ev')): kr('L2.E8.' + id_, ix(m=m), t, INV[t][m][k_])
    for id_, v in (('UTIL_PENENTU', j['upen']), ('TERSERAP_PCT', j['serap']), ('KAPITAL_PENGEMBANGAN', DV[t]['kap']),
                   ('AMORT_PENGEMBANGAN', DV[t]['amort']), ('SALDO_PENGEMBANGAN', DV[t]['saldo']), ('UPAH_VARIABEL', SD[t]['LANGSUNG']['harian']),
                   ('FAKTOR_SERAP', c_['fs']), ('IDLE', c_['idle']), ('BENCH', c_['bench'])):
        kr('L2.E8.' + id_, '', t, v)
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KRW)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: baca(OUT + '/' + f)
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for id_, idx, per in ISI:
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    assert [kv.split('=')[0] for kv in idx.split('|') if kv] == dims, (id_, idx)
TB0 = {r['akun']: F(r['nilai']) for r in rd('masukan/tb_awal.csv')}
assert sum(TB0.values()) == 0
sumv = lambda d: sum(d.values())
TBS = {'KAS': O['kas'], 'PIUTANG': sumv(O['piutang']), 'CKPN': -sumv(O['ckpn']), 'K8_ASET_KONTRAK': sumv(O['aset_kontrak']),
       'K8_LIAB_MUKA': -sumv(O['liab_kontrak']), 'K8_PERS_HABIS': sumv(O['pers']), 'K8_UM_DINAS': O['um_dinas'],
       'K18_ASET_PENGEMBANGAN': O['pengembangan'], 'ASET_TETAP': sum(AS[a][4] for a in A), 'AKUM': -sum(AS[a][5] for a in A),
       'UTANG_BANK': -sumv(O['pinjaman']), 'PREPAID': O['prepaid'], 'AKRUAL': -O['akrual'], 'PROVISI': -O['provisi'],
       'UTANG_USAHA': -O['utang_bahan'], 'UTANG_LAIN': -O['utang_lain'], 'UM_BELI': O['um_pemasok'], 'UTANG_GAJI': -sumv(O['gaji']),
       'UTANG_BPJS': -sumv(O['bpjs']), 'UTANG_THR': -sumv(O['thr']), 'UTANG_BONUS': -sumv(O['bonus']), 'LIAB_IMBALAN': -O['imbalan'],
       'UTANG_PPN': -O['ppn'], 'UTANG_PPH': -O['pph'], 'ASET_PAJAK_TANGGUHAN': O['pt'], 'MODAL': -O['modal'], 'SALDO_LABA': -O['saldo_laba']}
assert TBS == TB0, {k: (TBS.get(k), TB0.get(k)) for k in set(TBS) | set(TB0) if TBS.get(k) != TB0.get(k)}
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert kpos == set(pl) | {'AKUN:' + a for a in akun_ok - {'ELIMINASI', 'MAP'}}, kpos ^ (set(pl) | {'AKUN:' + a for a in akun_ok})
assert len({(a, b) for a, b, _ in KU}) == len(KU) == 3 * len(kpos)
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
assert {r[0] for r in KRW} == set(prr), {r[0] for r in KRW} ^ set(prr)
from collections import Counter
cnt = Counter(r[0] for r in KRW)
for id_, idx, t, v in KRW:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    assert [kv.split('=')[0] for kv in idx.split('|') if kv] == dims, (id_, idx)
for id_, n_ in cnt.items():
    want = 3
    for d in prr[id_]['dimensi'].split(','): want *= len(ANG[d]) if d != '-' else 1
    assert n_ == want, (id_, n_, want)
assert len({tuple(r[:3]) for r in KRW}) == len(KRW)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
# angka contoh yang tertulis di KEBIJAKAN
Jn, Fb, Mr = T
assert VP[Jn][P[0]]['tag'] == F('4229.2') and VP[Jn][P[0]]['kerja'] == F('4269.2')
assert NETO_C[Jn][C[2]] == F('260473334.80') and KT[Jn][C[2]]['lk'] == F('69526665.20')
assert SD[Jn]['LANGSUNG']['harian'] == 29383200 and round(float(PV), 2) == 912257402.63
assert round(float(JM[Mr]['upen']), 4) == 1.0285 and round(float(CO[Fb]['_']['fs']), 4) == 0.9465
assert R[Mr]['laba_lepas'] == 10000000 and sum(GA.values()) == 57500000 and R[Mr]['kas'] == 10**9
print('kunci.csv', len(KU), f'({len(pl)} pos + {len(akun)} akun) x 3 | kunci_rinci.csv', len(KRW), '| id rinci', len(cnt))
print('identitas:', len(periksa()), 'butir nol; tb_awal seimbang dan selaras saldo_awal; akun neraca berjumlah nol dan akun laba rugi = -(laba kumulatif) + IDLE + K8_BENCH tiap bulan; angka contoh KEBIJAKAN cocok')
