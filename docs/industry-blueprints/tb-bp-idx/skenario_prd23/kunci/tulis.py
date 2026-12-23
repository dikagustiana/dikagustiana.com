exec(open('/home/claude/skenario_prd23/kunci/hitung.py').read())
exec(open('/home/claude/skenario_prd23/kunci/tb11.py', encoding='utf-8').read())  # revisi 11: BIAYA_DISERAP dan kontrol TB

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k, x): cum[k] = cum.get(k, F(0)) + F(x); return cum[k]
for i, t in enumerate(T):
    x = R[t]; co = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['beban_dt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    sdm = lambda f_: sum(SD[t][k][f_] for k in K)
    akun = {
        # neraca: saldo akhir
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pinj'].values()),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -x['modal'],
        # laba rugi: kumulatif sejak Januari, debit positif (O.2)
        'PENJUALAN': -acc('kot', x['kot_tot']), 'POTONGAN': acc('pot', x['pot_tot']), 'KLAIM': acc('kl', x['kl_tot']),
        'RETUR': acc('ret', x['ret_tot']), 'PDPT_SAMPINGAN': -acc('kw', sum(x['kw'].values())),
        'HPP': acc('hpp', x['hpp_p']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('afk', x['afk']), 'VARIANS': 0,
        'BEBAN_NRV': 0, 'JUAL_KHUSUS': acc('jk', x['jual_khusus']), 'K3_ROYALTI': 0, 'K20_BEBAN_HAK_KEMBALI': 0,
        'K18_BEBAN_CUKAI': 0, 'K18_BEBAN_JAMINAN_CUKAI': 0, 'K18_BEBAN_GARANSI': 0, 'K18_BEBAN_AMORT_PENGEMBANGAN': 0,
        'ENERGI': acc('en', co['energi']),
        'OVH_LISTRIK': acc('ol', co['pool']['listrik pabrik'] + co['gerak']['listrik pabrik']),
        'OVH_AIR': acc('oa', co['pool']['air dan utilitas'] + co['gerak']['air dan utilitas']),
        'OVH_PEML_MESIN': acc('om', co['pool']['pemeliharaan mesin'] + co['gerak']['pemeliharaan mesin']),
        'OVH_PEML_BANG': acc('ob', co['pool']['pemeliharaan bangunan']), 'OVH_RT_PABRIK': acc('or', co['pool']['rumah tangga pabrik']),
        'OVH_MUTU': acc('ou', co['pool']['mutu dan sanitasi']), 'OVH_ASURANSI_PABRIK': acc('os', co['pool']['asuransi pabrik']),
        'GAJI_POKOK': acc('gaji', sdm('gaji')), 'UPAH_HARIAN': acc('harian', sdm('harian')), 'THR': acc('thr', sdm('thr')),
        'BONUS': acc('bon', sdm('bon')), 'BPJS_KES': acc('kes', sdm('kes')), 'BPJS_JHT': acc('jht', sdm('jht')),
        'BPJS_JKK': acc('jkk', sdm('jkk')), 'BPJS_JKM': acc('jkm', sdm('jkm')), 'BPJS_JP': acc('jp', sdm('jp')),
        'IMBALAN': acc('imbal', x['imbal']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'AMORT_PREPAID': acc('amort', PP[t]['amort']), 'PENY': acc('peny', x['peny_fa']), 'PENY_ROU': acc('penyrou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', sum(x['bunga'].values())),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LAIN_LAIN': -acc('lain', x['lain_in']),
        'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']), 'PAJAK_KINI': acc('pph_k', x['pph']),
        'PAJAK_TANGGUHAN': acc('dt', x['beban_dt']), 'PPH_FINAL': 0, 'PROVISI_BEBAN': acc('prov', x['prov_beban']),
        'JASA_MANAJEMEN': acc('jm', x['alok_bersama']), 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for gid, ak in zip(GA_ID, GA_AKUN): akun[ak] = acc(ak, x['ga'][gid])
    akun['BIAYA_DISERAP'] = tb11_serap(t)
    tb11_kontrol(t, akun)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
tb11_simpan()
pl = [r['id'] for r in rcsv(OUT + '/POS-LAPORAN.csv')]
akun_tb = {r['kunci'] for r in rcsv(OUT + '/AKUN-TB.csv')}
assert set(pl) <= {r[0] for r in KU}, set(pl) - {r[0] for r in KU}
for r in KU:
    assert r[0] in pl or (r[0].startswith('AKUN:') and r[0][5:] in akun_tb), r[0]

# ---------------------------------------------------------------- kunci_rinci.csv
def ixs(dims, vals): return '|'.join(f'{d}={n}' for d, n in zip(dims, vals))
def r6(x): return f"{float(F(x)):.6f}" if F(x).denominator != 1 else f"{F(x).numerator}.000000"
def r6x(x):
    x = F(x); q = x * 10**6
    n = int((q + F(1, 2)).__floor__()) if q >= 0 else -int((-q + F(1, 2)).__floor__())
    s = '-' if n < 0 else ''; n = abs(n)
    return f"{s}{n // 10**6}.{n % 10**6:06d}"
RI = []
for t in T:
    cp = CAP[t]; co = CO[t]['_']
    val = {
        'L2.E2.INPUT_STASIUN': lambda p, s: PR[t][p]['uin'][s], 'L2.E2.OUTPUT_STASIUN': lambda p, s: PR[t][p]['uout'][s],
        'L2.E2.INPUT_UNIT': lambda p: PR[t][p]['inp'], 'L2.E2.VOL_PROD': lambda p: PR[t][p]['prod'],
        'L2.E2.STOK_JADI_UNIT': lambda p: PR[t][p]['akhir'], 'L2.E2.JAM_TERSEDIA': lambda s: cp['avail'][s],
        'L2.E2.JAM_MESIN': lambda s: cp['jm_s'][s], 'L2.E2.JAM_ORANG': lambda s: cp['jo_s'][s],
        'L2.E2.JAM_MESIN_P': lambda p: cp['jm_p'][p], 'L2.E2.JAM_ORANG_P': lambda p: cp['jo_p'][p],
        'L2.E2.UTIL_PENENTU': lambda: cp['umax'], 'L2.E2.FAKTOR_SERAP': lambda: cp['fs'],
        'L2.E2.SHIFT_AKTIF': lambda s: cp['buka'][s], 'L2.E2.BIAYA_SHIFT': lambda s: cp['bshift'][s],
        'L2.E2.HC_STASIUN': lambda s: cp['hc'][s], 'L2.E2.SHIFT_PRODUK': lambda p: co['shift_p'][p],
        'L2.E2.PDPT_KOTOR': lambda p, c: REV[t][(p, c)]['kot'], 'L2.E2.PDPT_NETO': lambda p, c: REV[t][(p, c)]['neto'],
        'L2.E2.PDPT_GRADE2': lambda p: R[t]['kw'][p], 'L2.E2.HARGA_BAHAN': lambda m: HB[t][m],
        'L2.E2.PAKAI_STD': lambda p, m: USE_STD[t][(p, m)], 'L2.E2.PAKAI': lambda p, m: USE[t][(p, m)],
        'L2.E2.PAKAI_M': lambda m: BH[t][m]['use'], 'L2.E2.BELI_RP': lambda m: BH[t][m]['beli_rp'],
        'L2.E2.HARGA_RATA': lambda m: BH[t][m]['avg'], 'L2.E2.SALDO_BAHAN': lambda m: BH[t][m]['ev'],
        'L2.E2.UPAH_VARIABEL': lambda: UV[t]['tot'], 'L2.E2.UPAH_VAR_PRODUK': lambda p: CO[t][p]['upah']['b1'],
        'L2.E2.UPAH_PRODUK': lambda p: CO[t][p]['upah']['tot'], 'L2.E2.ENERGI': lambda p: CO[t][p]['en']['tot'],
        'L2.E2.POOL_LISTRIK_GERAK': lambda: co['gerak']['listrik pabrik'], 'L2.E2.POOL_NILAI': lambda g: co['pool'][g],
        'L2.E2.IDLE': lambda: co['idle'], 'L2.E2.OVH_GERAK': lambda p: CO[t][p]['ogerak'],
        'L2.E2.OVH_PRODUK': lambda p: CO[t][p]['ovh'], 'L2.E2.BIAYA_PROD': lambda p: CO[t][p]['biaya'],
        'L2.E2.SALDO_WIP': lambda p: CO[t][p]['wip1'], 'L2.E2.HPP_UNIT': lambda p: CO[t][p]['cpp'],
        'L2.E2.HPP': lambda p: CO[t][p]['hpp'], 'L2.E2.SALDO_JADI': lambda p: CO[t][p]['fg1']}
    MEMB = {'p': P, 'c': C, 's': S, 'm': M, 'g': G, 'j': J}
    for r in rcsv(OUT + '/POS-RINCI.csv'):
        id_, dim = r['id'], r['dimensi']
        fn = val[id_]
        if dim in ('-', ''):
            RI.append([id_, '', t, r6x(fn())])
        else:
            dims = dim.split(',')
            if len(dims) == 1:
                for a in MEMB[dims[0]]: RI.append([id_, ixs(dims, [a]), t, r6x(fn(a))])
            else:
                for a in MEMB[dims[0]]:
                    for b in MEMB[dims[1]]: RI.append([id_, ixs(dims, [a, b]), t, r6x(fn(a, b))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
assert {r[0] for r in RI} == {r['id'] for r in rcsv(OUT + '/POS-RINCI.csv')}
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris')
