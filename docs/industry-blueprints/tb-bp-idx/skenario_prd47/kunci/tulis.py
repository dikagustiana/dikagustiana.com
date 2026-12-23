# Menulis kunci.csv dan kunci_rinci.csv PRD-47 dari hitung.py. Pembulatan hanya di sini.
exec(open('/home/claude/skenario_prd47/kunci/hitung.py').read())

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH2 = {'listrik plant umum': 'OVH_LISTRIK', 'air dan utilitas plant': 'OVH_AIR', 'pemeliharaan mesin plant': 'OVH_PEML_MESIN',
        'pemeliharaan bangunan plant': 'OVH_PEML_BANG', 'rumah tangga plant': 'OVH_RT_PABRIK', 'mutu dan laboratorium': 'OVH_MUTU',
        'asuransi plant': 'OVH_ASURANSI_PABRIK'}
OVH7 = {G7[3]: 'OVH_LAP_KANTOR_LAP', G7[4]: 'OVH_LAP_UTIL_LAP', G7[5]: 'OVH_LAP_PEML_ALAT', G7[6]: 'OVH_LAP_KESELAMATAN',
        G7[7]: 'OVH_LAP_ASURANSI_CAR', G7[8]: 'OVH_LAP_PENGAMANAN', G7[9]: 'OVH_LAP_UJI_MUTU'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
       'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
       'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
       'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI', 'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN',
       'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
KONTROL = {}; DISERAP = {}
NOL_AKUN = ['RETUR', 'PDPT_SAMPINGAN', 'VARIANS', 'VARIANS_KONTRAK', 'HPP_OVH_TUNDA', 'HPP_RUGI_KONTRAK', 'KIRIM', 'PPH_FINAL',
            'SELISIH_KURS', 'DERIVATIF_LR', 'UM_JUAL', 'PIUTANG_TALANGAN', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN',
            'K18_PERS_PITA', 'K18_UTANG_CUKAI', 'K18_UTANG_PAJAK_ROKOK', 'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_GARANSI',
            'K18_PROVISI_GARANSI', 'K18_ASET_PENGEMBANGAN', 'K18_BEBAN_AMORT_PENGEMBANGAN', 'K20_LIAB_DISKON', 'K20_LIAB_RETUR',
            'K20_PIUTANG_BRUTO', 'K20_ASET_HAK_KEMBALI', 'K20_BEBAN_HAK_KEMBALI', 'K20_UTANG_PPNBM', 'K20_PIUTANG_PPNBM',
            'K20_BEBAN_AMORT_LUAR_HPP', 'K3_ROYALTI', 'K3_UTANG_ROYALTI']
for i, t in enumerate(T):
    x = R[t]; pv = PV_[t]; c2 = CO[t]['_']; k7 = KC[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'] + x['setor_modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    rv_ = pv['rev'].values()
    akun = {
        # neraca: saldo akhir, debit positif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'PERS_BAHAN': sum(pv['bh'][m]['ev'] for m in M2), 'PERS_WIP': sum(CO[t][p]['wip1'] for p in P),
        'PERS_JADI': sum(CO[t][p]['fg1'] for p in P), 'PERS_MATERIAL': k7['pers_mat'], 'PENYISIHAN_PERS': -k7['cad_mat'],
        'ASET_KONTRAK': sum(k7['aset_k'].values()), 'PIUTANG_RETENSI': sum(k7['ret'].values()),
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'LIAB_KONTRAK': -sum(k7['liab_k'].values()), 'UM_KONTRAK': -sum(k7['um'].values()),
        'PROVISI_PEMELIHARAAN': -sum(k7['peml'].values()), 'PROVISI_RUGI_KONTRAK': -sum(k7['rugi'].values()),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', x['pph25']),
        'MODAL': -(O['modal'] + acc('setor_modal', x['setor_modal'])), 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl'],
        # laba rugi: kumulatif sejak Januari, debit positif
        'PENJUALAN': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'KLAIM': acc('kl', sum(v['kl'] for v in rv_)), 'PDPT_KONSTRUKSI': -acc('pk', sum(k7['pdpt'].values())),
        'HPP': acc('hpp_p', c2['hpp_p']), 'AFKIR': acc('afk', c2['afk']), 'IDLE': acc('idle', c2['idle'] + k7['idle']),
        'BEBAN_NRV': acc('nrv', k7['nrv']), 'ENERGI': acc('en', sum(pv['en_p'].values())),
        'HPP_BAHAN_KONTRAK': acc('bmat', sum(k7['bmat_r'].values())),
        'HPP_SUBKON_KONTRAK': acc('sub', sum(CV[t]['subkon'].values())), 'HPP_SEWA_ALAT_KONTRAK': acc('sewa', sum(CV[t]['sewa'].values())),
        'K7_HPP_MOBIL_DEMOB': acc('mob', sum(CV[t]['mobil'].values())), 'HPP_PEMELIHARAAN': acc('peml', sum(k7['peml_b'].values())),
        'JUAL_KHUSUS': acc('jk', x['jual_khusus']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', SD[t]['LANGSUNG']['harian']),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'KOMISI': acc('kom', x['komisi']), 'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']),
        'CKPN_BEBAN': acc('bck', x['bck']), 'JASA_MANAJEMEN': acc('jasa', x['jasa']), 'AMORT_PREPAID': acc('amort', PPD[t]['amort']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']), 'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LAIN_LAIN': -acc('lain', x['lain_in']),
        'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt'])}
    for g_, ak in OVH2.items(): akun[ak] = acc(ak, c2['pool'][g_] + c2['gerak'].get(g_, 0))
    for g_, ak in OVH7.items(): akun[ak] = acc(ak, k7['pool'][g_] + k7['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    # revisi 11, O.2: biaya konversi plant diserap = -(K-33 + K-28 + K-32) menurut produksi
    DISERAP[t] = {'upah': sum(CO[t][p]['upah'] for p in P), 'energi': sum(pv['en_p'][p] for p in P), 'ovh': sum(CO[t][p]['ovh'] for p in P)}
    akun['BIAYA_DISERAP'] = -acc('diserap', sum(DISERAP[t].values()))
    for ak in NOL_AKUN: akun[ak] = F(0)
    # kontrol TB: neraca nol; jumlah laba rugi = -laba bersih kumulatif + IDLE. KAPITALISASI_BIAYA nol, tidak diberi baris.
    KONTROL[t] = (sum(v for k_, v in akun.items() if JENIS[k_] in ('aset', 'liabilitas', 'ekuitas')),
                  sum(v for k_, v in akun.items() if JENIS[k_] in ('pendapatan', 'beban')), acc('lb', x['lb']), akun['IDLE'])
    assert {JENIS[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
    assert KONTROL[t][0] == 0 and KONTROL[t][1] == -KONTROL[t][2] + KONTROL[t][3], (t, [float(v) for v in KONTROL[t]])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    pv = PV_[t]; c2 = CO[t]['_']; k7 = KC[t]; cv = CV[t]
    for p in P:
        for c in C2: kr('L3.PRD47.VOL_DITERIMA', ix(p=p, c=c), t, pv['diterima'][(p, c)])
    f_ = 1 + SK[t]['VOL']
    kr('L3.PRD47.PASOK_STRUKTUR', '', t, cv['pakai_m'][EL_S] / f_ if f_ else 0)
    for p in P:
        for s in S2: kr('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, pv['uin'][(p, s)])
    for p in P: kr('L2.E2.VOL_PROD', ix(p=p), t, pv['fg'][p]['prod'])
    kr('L2.E2.UTIL_PENENTU', '', t, pv['umax']); kr('L2.E2.FAKTOR_SERAP', '', t, pv['fs'])
    for s in S2: kr('L2.E2.SHIFT_AKTIF', ix(s=s), t, pv['shift'][s])
    for s in S2: kr('L2.E2.BIAYA_SHIFT', ix(s=s), t, pv['bshift'][s])
    for p in P: kr('L2.E2.SHIFT_PRODUK', ix(p=p), t, pv['shift_p'][p])
    for p in P:
        for c in C2: kr('L2.E2.PDPT_NETO', ix(p=p, c=c), t, pv['rev'][(p, c)]['neto'])
    for c in C2: kr('L3.PRD47.KIRIM_TOTAL', ix(c=c), t, pv['kirim_c'][c])
    for m in M2: kr('L2.E2.BELI_RP', ix(m=m), t, pv['bh'][m]['beli_rp'])
    for m in M2: kr('L2.E2.HARGA_RATA', ix(m=m), t, pv['bh'][m]['avg'])
    kr('L2.E2.UPAH_VARIABEL', '', t, pv['uvar']); kr('L2.E2.IF_UPAH_VARIABEL', '', t, pv['uvar'] + pv['shift_tot'])
    for p in P: kr('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    for p in P: kr('L2.E2.ENERGI', ix(p=p), t, pv['en_p'][p])
    kr('L2.E2.POOL_LISTRIK_GERAK', '', t, c2['gerak']['listrik plant umum']); kr('L2.E2.IDLE', '', t, c2['idle'])
    for p in P: kr('L2.E2.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: kr('L2.E2.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: kr('L2.E2.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: kr('L2.E2.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
    kr('L2.E2.IF_PDPT_INTERNAL', '', t, pv['internal'])
    for r in R7:
        kr('L2.E7.RAP_TOTAL', ix(r=r), t, k7['rap'][r]); kr('L2.E7.NILAI_KONTRAK_AWAL', ix(r=r), t, k7['nka'][r])
        kr('L2.E7.NILAI_VO_SAH', ix(r=r), t, k7['vo_sah'][r]); kr('L2.E7.PROGRES_KUM', ix(r=r), t, k7['prog'][r])
        kr('L2.E7.EAC', ix(r=r), t, k7['eac'][r]); kr('L2.E7.POC_KUM', ix(r=r), t, k7['poc'][r])
        kr('L2.E7.PDPT_POC', ix(r=r), t, k7['pdpt'][r]); kr('L2.E7.POTONG_UM', ix(r=r), t, k7['pel'][r])
        kr('L2.E7.TAGIH_PIUTANG', ix(r=r), t, k7['dpiut'][r]); kr('L2.E7.ASET_KONTRAK', ix(r=r), t, k7['aset_k'][r])
    for m in M7: kr('L2.E7.BELI_RP', ix(m=m), t, k7['mat'][m]['nilai'])
    kr('L2.E7.UPAH_VARIABEL', '', t, cv['upah_var'])
    for r in R7: kr('L2.E7.UPAH_PROYEK', ix(r=r), t, k7['upah_r'][r])
    kr('L2.E7.IDLE', '', t, k7['idle'])
    for r in R7: kr('L2.E7.BIAYA_KONTRAK', ix(r=r), t, k7['biaya'][r])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
assert set(TB0) <= {k[5:] for k in kpos if k.startswith('AKUN:')}, set(TB0) - {k[5:] for k in kpos}
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(KR), 'baris; pemeriksaan', len(periksa()), 'butir semua nol')
