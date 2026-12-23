# Menulis kunci.csv dan kunci_rinci.csv OPS-75 dari hitung.py, lalu memeriksa berkasnya. masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops75/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(p, h, rows):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(h); w.writerows(rows)
def d6(x):
    n = rnd(F(x) * 10**6); s = '-' if n < 0 else ''; n = abs(n); return f'{s}{n // 10**6}.{n % 10**6:06d}'
KU, cum = [], {}
NOL = ['UM_BELI', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'K5_UTANG_PUNGUT', 'K5_INSENTIF_TANGGUH', 'K5_ASET_SEWA_GL',
       'K5_PROP_INV', 'K17_ASET_KONTEN', 'KIRIM', 'LISTING', 'JUAL_KHUSUS', 'VARIANS', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR',
       'K17_BEBAN_AMORT_KONTEN', 'K17_BEBAN_TURUN_KONTEN']
for t in T:
    x, co = R[t], CO[t]; sk = lambda n: sum(SD[t][k][n] for k in K); r_ = lambda n: sum(z[n] for z in x['rev'].values())
    pos = {'PPH_YTD': x['pph_y'], 'PPH': x['pphb'], 'PAJAK_TANGGUHAN': x['bt_'], 'UTANG_PPH': x['pph'], 'PPH_FINAL': 0, 'SALDO_PPH_FINAL': 0,
           'PPN_KELUARAN': x['ppk'], 'DASAR_BELI_LAIN': x['dl'], 'PPN_MASUKAN': x['ppm'], 'SETOR_PPN': x['setor'], 'SALDO_PPN': x['ppn'],
           'OCI_UKUR_ULANG': x['ocib'], 'OCI_LINDUNG': 0, 'OCI': x['ocib'], 'AKUM_OCI': x['oci'], 'MODAL': x['modal'], 'SALDO_LABA': x['sl']}
    pos = {'L1.13.' + k: v for k, v in pos.items()}
    pos.update({'L1.15.' + k: v for k, v in {
        'PENDAPATAN': x['pend'], 'HPP': x['hpp'], 'LABA_KOTOR': x['pend'] - x['hpp'], 'BEBAN_JUAL': x['bj'], 'BEBAN_UMUM': x['bu'], 'LAIN': x['lain'],
        'EBIT': x['ebit'], 'PENY_TOTAL': x['peny'], 'EBITDA': x['ebit'] + x['peny'], 'KEUANGAN': x['keu'], 'LSP': x['lsp'], 'LABA_BERSIH': x['lb'],
        'LABA_KOMPREHENSIF': x['lb'] + x['ocib'], 'KAS': x['kas'], 'MK_ASET': x['mka'], 'MK_LIAB': x['mkl'], 'TOTAL_ASET': x['aset'],
        'TOTAL_LIAB': x['liab'], 'EKUITAS': x['ek'], 'AK_OPERASI': x['op'], 'AK_INVESTASI': x['inv'], 'AK_PENDANAAN_DASAR': x['fin0'],
        'AK_PENDANAAN': x['fin'], 'ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}.items()})
    arus = {  # laba rugi menurut sifat (O.2) + arus akun pajak dibayar di muka
        'PENJUALAN': -r_('kot'), 'K5_PDPT_LAYANAN': -sm(x['lay']), 'POTONGAN': r_('pot'), 'KLAIM': r_('kl'), 'K17_PDPT_KONSTRUKSI': -sm(x['pk']),
        'K17_PDPT_KOMPENSASI': -sm(x['kk']), 'K17_PDPT_BUNGA_EFEKTIF': -sm(x['be']), 'K17_BEBAN_KONSTRUKSI': sm(x['bk']),
        'K17_BEBAN_AMORT_HAK': sm(x['am']), 'K17_BEBAN_BAGI_HASIL': sm(x['bh']), 'K17_BEBAN_PEML_PERIODIK': sm(x['tp']),
        'K17_BEBAN_AKRESI_LIAB': sm(x['akl']), 'K17_BEBAN_AKRESI_PROVISI': sm(x['akp']), 'K17_BEBAN_DENDA': x['denda'],
        'K17_BEBAN_LAYANAN_BAYAR': sm(x['blb']), 'ENERGI': sm(co['en']), 'IDLE': co['idle'],
        **dict(zip(['K5_OPS_LISTRIK', 'K5_OPS_AIR', 'K5_OPS_PEML_ALAT', 'K5_OPS_PEML_BANG', 'K5_OPS_KEBERSIHAN', 'K5_OPS_MUTU', 'K5_OPS_ASURANSI'],
                   [co['tunai'][q] for q in G[3:]])),
        'GAJI_POKOK': sk('gaji'), 'UPAH_HARIAN': sk('har'), 'THR': sk('thr'), 'BONUS': sk('bon'),
        **{'BPJS_' + p: sum(SD[t][k]['bp'][p] for k in K) for p in ['KES', 'JHT', 'JKK', 'JKM', 'JP']},
        'IMBALAN': x['imbb'], 'CKPN_BEBAN': x['bck'], 'KOMISI': x['kom'], 'PROMOSI': x['pro'], **{'GA_' + k: v for k, v in x['ga'].items()},
        'JASA_MANAJEMEN': x['bsm'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_at'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdb'], 'LAIN_LAIN': -x['inl'],
        'LABA_JUAL_ASET': -x['llep'], 'PROVISI_BEBAN': x['pvb'], 'PAJAK_KINI': x['pphb'], 'PAJAK_TANGGUHAN': x['bt_'],
        'PPN_MASUK': x['ppm'], 'PPH25': x['p25']}
    for k, v in arus.items(): cum[k] = cum.get(k, F(0)) + v
    ak = dict(cum)
    ak.update({'UTANG_PPN': -(x['ppn'] + cum['PPN_MASUK']), 'UTANG_PPH': -(x['pph'] + cum['PPH25']),
        'KAS': x['kas'], 'PIUTANG': sm(x['piut']), 'CKPN': -sm(x['ckpn']), 'PERS_BAHAN': x['pers'], 'K5_ASET_KONTRAK': sm(x['ak']), 'PREPAID': x['prepaid'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'K17_HAK_KONSESI': sm(x['HAK']),
        'K17_PIUT_KONSESI': sm(x['PIUT_KONS']), 'K17_PIUT_KOMPENSASI': sm(x['PIUT_KOMP']), 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
        'UM_JUAL': -sm(x['muka']), 'K5_JAMINAN': -sm(x['dep']), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'PROVISI': -x['prov'], 'K17_UTANG_KONTRAKTOR': -sm(x['uk']),
        'K17_UTANG_PEMBERI': -sm(x['UTANG_BAGI']), 'K17_LIAB_KONSESI': -sm(x['LIAB_KONS']), 'K17_PROVISI_PEML': -sm(x['PROVISI']),
        'UTANG_BANK': -x['ki'] - x['rk'], 'LIAB_SEWA': -x['liab_sewa'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl']})
    ak.update({k: 0 for k in NOL})
    jenis = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    assert sum(v for k, v in ak.items() if jenis[k] in ('aset', 'liabilitas', 'ekuitas')) == 0, t    # TB neraca menutup
    # laba rugi TB - bunga dikapitalisasi - material dipakai - menganggur (dicatat ganda) = laba laporan (penjelasan O.2)
    lr = -sum(v for k, v in cum.items() if jenis[k] in ('beban', 'pendapatan'))
    sel = lr + cum['IDLE'] - sum(BH[z]['urp'] for z in T[:T.index(t) + 1]) + sum(sm(R[z]['bkap']) for z in T[:T.index(t) + 1])
    assert sel == x['sl'] - BUKA['sl'], (t, float(sel - x['sl'] + BUKA['sl']))
    KU += [[k, t, rnd(v)] for k, v in pos.items()] + [['AKUN:' + k, t, rnd(v)] for k, v in ak.items()]
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

KR = []
for t in T:
    v, x, co = V[t], R[t], CO[t]
    d1 = lambda f, d: {(k,): f[k] for k in d}
    isi = {'TARIF_BP': {k: z['tr'] for k, z in x['rev'].items()}, 'KAP_BULAN': d1(v['kap'], TP), 'TERJUAL': v['jual'], 'TAGIH': v['tagih'],
           'OKUPANSI_TOTAL': v['okup'], 'PDPT_KOTOR': {k: z['kot'] for k, z in x['rev'].items()}, 'KLAIM': {k: z['kl'] for k, z in x['rev'].items()},
           'PDPT_NETO': {k: z['neto'] for k, z in x['rev'].items()}, 'PDPT_LAYANAN': {(BHO, c): x['lay'][c] for c in C},
           'PDPT_NETO_KANAL': d1(x['neto'], C), 'IF_PDPT_NETO': d1(x['bersih'], C), 'DIAKUI_MUKA': d1(x['dia'], C), 'SALDO_MUKA': d1(x['muka'], C),
           'ASET_KONTRAK': d1(x['ak'], C), 'JAM_ORANG_T': d1(v['jo'], TP), 'UPAH_VARIABEL': SD[t]['LANGSUNG']['har'], 'UPAH_T': d1(co['upah'], TP),
           'BELI_RP': {(MAT,): BH[t]['brp']}, 'ENERGI_T': d1(co['en'], TP), 'FAKTOR_SERAP': v['fs'], 'IDLE': co['idle'], 'OVH_T': d1(co['ovh'], TP),
           'HPP_T': d1(co['hpt'], TP), 'BUNGA_KAPITAL': d1(x['bkap'], O), 'TAMBAH_HAK': d1(x['th'], O), 'LALIN_PERIODE': d1(x['ll'], O),
           'AMORT_HAK': d1(x['am'], O), 'SALDO_HAK': d1(x['HAK'], O), 'BUNGA_EFEKTIF': d1(x['be'], O), 'SALDO_PIUT_KONS': d1(x['PIUT_KONS'], O),
           'UTANG_KONTRAKTOR': d1(x['uk'], O), 'BAGI_HASIL': d1(x['bh'], O), 'SALDO_LIAB_KONS': d1(x['LIAB_KONS'], O),
           'SALDO_PROVISI': d1(x['PROVISI'], O), 'BIAYA_PEMBAYARAN': d1(x['blb'], C)}
    isi = {E5 + k: z for k, z in isi.items()}
    isi.update({L3 + 'LALIN_TOTAL': v['lalin'], L3 + 'YIELD_UNIT': x['yield'], L3 + 'BIAYA_UNIT': x['biaya'], L3 + 'PEML_RUTIN_LAJUR': x['pml'], L3 + 'F_ADP': x['fadp']})
    for r in rd(OUT + '/POS-RINCI.csv'):
        dims = [] if r['dimensi'] == '-' else r['dimensi'].split(','); z = isi.pop(r['id'])
        if not dims: KR.append([r['id'], '', t, d6(z)])
        else:
            for k, w_ in z.items():
                assert len(k) == len(dims) and all(a_ in ANG[d] for a_, d in zip(k, dims))
                KR.append([r['id'], '|'.join(f'{d}={a_}' for d, a_ in zip(dims, k)), t, d6(w_)])
    assert not isi, isi.keys()
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

pl = {r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')}; at = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kp = {r[0] for r in KU}; ka = {k[5:] for k in kp if k.startswith('AKUN:')}
assert {k for k in kp if not k.startswith('AKUN:')} == pl and ka <= at
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({tuple(r[:3]) for r in KR}) == len(KR)
bad = [z for z in periksa() if z[2]]; assert not bad, bad
di = {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')}; ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
print('id isian di luar DAFTAR-INPUT:', {k[0] for k in IS} - di, '| id saldo di luar POS-SALDO:', {k[0] for k in SA} - ps)
print('kunci.csv', len(KU), 'baris; akun', len(ka), '; akun dilewati', sorted(at - ka)); print('kunci_rinci.csv', len(KR), 'baris')
for f in ('kunci.csv', 'kunci_rinci.csv'): print(f, hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest())
