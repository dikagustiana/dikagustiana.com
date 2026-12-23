# Menulis kunci.csv dan kunci_rinci.csv PRD-17 dari hitung.py (penyusun kunci). Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_prd17/kunci/hitung.py').read())

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def d6(x):
    q = rnd(F(x) * 10 ** 6)
    s = '-' if q < 0 else ''
    q = abs(q)
    return f"{s}{q // 10**6}.{q % 10**6:06d}"

# ---------------------------------------------------------------- konsistensi tb_awal lawan saldo_awal
assert sum(TBA.values()) == 0, 'tb_awal tidak nol'
mapsa = {'L1.15.KAS': ('KAS', 1), 'L1.14.PIUTANG': ('PIUTANG', 1), 'L1.14.CKPN_SALDO': ('CKPN', -1),
         'L2.E2.SALDO_BAHAN': ('PERS_BAHAN', 1), 'L2.E2.SALDO_WIP': ('PERS_WIP', 1), 'L2.E2.SALDO_JADI': ('PERS_JADI', 1),
         'L1.11.HARGA': ('ASET_TETAP', 1), 'L1.11.AKUM': ('AKUM', -1), 'L1.11.ADP': ('ADP', 1), 'L1.12.PINJAMAN': ('UTANG_BANK', -1),
         'L1.12.PREPAID_SALDO': ('PREPAID', 1), 'L1.12.AKRUAL': ('AKRUAL', -1), 'L1.14.UTANG_BAHAN': ('UTANG_USAHA', -1),
         'L1.14.UTANG_LAIN': ('UTANG_LAIN', -1), 'L1.9.UTANG_GAJI': ('UTANG_GAJI', -1), 'L1.9.UTANG_BPJS': ('UTANG_BPJS', -1),
         'L1.9.UTANG_THR': ('UTANG_THR', -1), 'L1.9.UTANG_BONUS': ('UTANG_BONUS', -1), 'L1.9.LIAB_IMBALAN': ('LIAB_IMBALAN', -1),
         'L1.13.SALDO_PPN': ('UTANG_PPN', -1), 'L1.13.UTANG_PPH': ('UTANG_PPH', -1), 'L1.13.MODAL': ('MODAL', -1),
         'L1.13.SALDO_LABA': ('SALDO_LABA', -1), 'L1.12.ROU': ('ROU', 1), 'L1.12.LIAB_SEWA': ('LIAB_SEWA', -1),
         'L1.12.PROVISI': ('PROVISI', -1), 'L1.13.AKUM_OCI': ('AKUM_OCI', -1),
         'L1.13.PAJAK_TANGGUHAN_SALDO': ('ASET_PAJAK_TANGGUHAN', 1)}
sa_sum = {}
for (id_, idx), v in SAW.items():
    if id_ in mapsa:
        ak, sg = mapsa[id_]; sa_sum[ak] = sa_sum.get(ak, F(0)) + sg * v
for ak in set(sa_sum) | set(TBA):
    assert sa_sum.get(ak, F(0)) == TBA.get(ak, F(0)), (ak, sa_sum.get(ak), TBA.get(ak))

# ---------------------------------------------------------------- kunci.csv

# revisi 11: biaya konversi yang diserap ke persediaan bulan itu (K-33 seluruhnya + K-28 + K-32), menurut produksi
DIS = {}
for t in T:
    d_ = dict(upah=sum(CO[t][p]['upah']['tot'] for p in P), energi=sum(CO[t][p]['en']['tot'] for p in P), ovh=sum(CO[t][p]['ovh'] for p in P))
    d_['tot'] = sum(d_.values()); DIS[t] = d_
SEDIA_ = {t: sum(CO[t][p]['wip1'] + CO[t][p]['fg1'] for p in P) for t in T}
SEDIA0_ = sum(CO[T[0]][p]['wip0'] + CO[T[0]][p]['fg0'] for p in P)
BAHAN_ = {t: sum(CO[t][p]['bahan'] for p in P) for t in T}
PENYP_ = {t: CO[t]['_']['peny_pabrik_fa'] + LSX[t]['peny_pabrik'] for t in T}
TB_, TAMBAH = {}, {}
KU = []
cum = {}
def ac(k_, v): cum[k_] = cum.get(k_, F(0)) + v; return cum[k_]
for t in T:
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    SDt = SD[t]
    akun = {
        # neraca: saldo akhir
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'],
        'ADP': x['adp'], 'ROU': x['rou'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pinj'].values()), 'PROVISI': -x['prov'],
        'MODAL': -x['modal'], 'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci'], 'ASET_PAJAK_TANGGUHAN': x['tangg'],
        'PPN_MASUK': ac('ppn_m', x['ppn_m']), 'PPH25': ac('pph25', x['pph25']),
        # laba rugi: kumulatif sejak Januari
        'PENJUALAN': -ac('kot', x['kot_tot']), 'POTONGAN': ac('pot', x['pot_tot']), 'KLAIM': ac('kl', x['kl_tot']),
        'RETUR': ac('ret', x['ret_tot']), 'PDPT_SAMPINGAN': -ac('kw', sum(x['kw'].values())), 'HPP': ac('hpp', x['hpp_p']),
        'IDLE': ac('idle', x['idle']), 'BIAYA_DISERAP': -ac('dis', DIS[t]['tot']), 'ENERGI': ac('en', x['energi']),
        'OVH_LISTRIK': ac('ol', c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik']),
        'OVH_AIR': ac('oa', c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas']),
        'OVH_PEML_MESIN': ac('om', c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin']),
        'OVH_PEML_BANG': ac('ob', c_['pool']['pemeliharaan bangunan']), 'OVH_RT_PABRIK': ac('or', c_['pool']['rumah tangga pabrik']),
        'OVH_MUTU': ac('ou', c_['pool']['mutu dan sanitasi']), 'OVH_ASURANSI_PABRIK': ac('os', c_['pool']['asuransi pabrik']),
        'GAJI_POKOK': ac('gaji', sum(SDt[k]['gaji'] for k in K)), 'UPAH_HARIAN': ac('har', SDt['LANGSUNG']['harian']),
        'THR': ac('thr', sum(SDt[k]['thr'] for k in K)), 'BONUS': ac('bon', sum(SDt[k]['bon'] for k in K)),
        'BPJS_KES': ac('kes', sum(SDt[k]['kes'] for k in K)), 'BPJS_JHT': ac('jht', sum(SDt[k]['jht'] for k in K)),
        'BPJS_JKK': ac('jkk', sum(SDt[k]['jkk'] for k in K)), 'BPJS_JKM': ac('jkm', sum(SDt[k]['jkm'] for k in K)),
        'BPJS_JP': ac('jp', sum(SDt[k]['jp'] for k in K)), 'IMBALAN': ac('imbal', x['imbal']),
        'KIRIM': ac('kirim', x['kirim']), 'KOMISI': ac('komisi', x['komisi']), 'PROMOSI': ac('promosi', x['promosi']),
        'LISTING': ac('listing', x['listing']), 'CKPN_BEBAN': ac('bck', x['bck']),
        'GA_SEWA_KANTOR': ac('gs', x['ga']['L1.10.SEWA_KANTOR_DASAR']), 'GA_ATK': ac('gat', x['ga']['L1.10.ATK_DASAR']),
        'GA_PROFESIONAL': ac('gp', x['ga']['L1.10.PROFESIONAL_DASAR']),
        'PENY': ac('peny', x['peny_fa']), 'PENY_ROU': ac('rou', LSX[t]['peny']), 'AMORT_PREPAID': ac('amp', PP[t]['amort']),
        'BUNGA_BANK': ac('bb', sum(x['bunga'].values())), 'BUNGA_SEWA': ac('bs', LSX[t]['bunga']),
        'PDPT_BUNGA': -ac('pb', x['pdpt_bunga']), 'LAIN_LAIN': -ac('ll', x['lain_in']), 'LABA_JUAL_ASET': -ac('lja', x['laba_lepas']),
        'PAJAK_KINI': ac('pk', x['pph']), 'PAJAK_TANGGUHAN': ac('ptg', x['b_tangg']),
        'PROVISI_BEBAN': 0, 'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'VARIANS': 0, 'AFKIR': ac('afk', x['afk']), 'BEBAN_NRV': 0,
        'JUAL_KHUSUS': 0, 'JASA_MANAJEMEN': 0}
    akun['UTANG_PPN'] = -(x['ppn_akhir'] + akun['PPN_MASUK'])
    akun['UTANG_PPH'] = -(x['pph_akhir'] + akun['PPH25'])
    TB_[t] = dict(akun); TAMBAH[t] = {}
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])

# ---------------------------------------------------------------- revisi 11: kontrol TB (kebijakan bagian O, "Hubungan kontrol TB")
# TB_[t] = semua akun kunci (pecahan tepat); TAMBAH[t] = akun yang tidak ditulis di kunci.csv, hanya untuk kontrol.
import json
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
OVH7 = ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']
KONTROL = []; lb_k = sdm_k = peny_k = bahan_k = F(0)
for t in T:
    assert not set(TB_[t]) & set(TAMBAH[t])
    ak = {**TB_[t], **TAMBAH[t]}
    ner = sum(F(v) for a, v in ak.items() if JENIS[a] in ('aset', 'liabilitas', 'ekuitas'))
    lrs = sum(F(v) for a, v in ak.items() if JENIS[a] not in ('aset', 'liabilitas', 'ekuitas'))
    lb_k += R[t]['lb']; bahan_k += BAHAN_[t]
    sdm_k += sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')); peny_k += PENYP_[t]
    dis = -ak['BIAYA_DISERAP']
    silang = sdm_k + peny_k + sum(ak[a] for a in OVH7) + ak['ENERGI'] - ak['IDLE']
    hpp_s = bahan_k + dis - (SEDIA_[t] - SEDIA0_)
    c = dict(t=t, neraca=ner, lr=lrs, lb_kum=lb_k, idle_kum=F(ak['IDLE']), selisih_lr=lrs + lb_k - ak['IDLE'],
             silang=dis - silang, hpp=ak['HPP'] + ak.get('AFKIR', 0) - hpp_s,
             upah=DIS[t]['upah'], energi=DIS[t]['energi'], ovh=DIS[t]['ovh'], bulan=DIS[t]['tot'], diserap=dis)
    assert ner == 0 and c['selisih_lr'] == 0 and c['silang'] == 0 and c['hpp'] == 0, {k: str(v) for k, v in c.items()}
    KONTROL.append(c)
json.dump([{k: (v if k == 't' else str(F(v))) for k, v in c.items()} for c in KONTROL],
          open('/home/claude/skenario_prd17/kunci/kontrol11.json', 'w'), indent=1)
for c in KONTROL: print({k: (v if k == 't' else round(float(v), 2)) for k, v in c.items()})
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_tb = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for r in KU:
    if r[0].startswith('AKUN:'): assert r[0][5:] in akun_tb, r[0]
    else: assert r[0] in pl, r[0]
assert set(pl) <= {r[0] for r in KU}, set(pl) - {r[0] for r in KU}

# ---------------------------------------------------------------- kunci_rinci.csv
RI = []
DIMS = {'p': P, 'c': C, 's': S, 'm': M, 'j': J, 'g': G}
def val(id_, t, ix):
    p = ix.get('p'); s = ix.get('s'); c = ix.get('c'); m = ix.get('m'); g = ix.get('g')
    cap = CAP[t]; pr = PR[t].get(p) if p else None; co = CO[t].get(p) if p else None; c_ = CO[t]['_']
    return {
        'L2.E2.INPUT_STASIUN': lambda: pr['uin'][s], 'L2.E2.OUTPUT_STASIUN': lambda: pr['uout'][s],
        'L2.E2.INPUT_UNIT': lambda: pr['inp'], 'L2.E2.VOL_PROD': lambda: pr['prod'], 'L2.E2.STOK_JADI_UNIT': lambda: pr['akhir'],
        'L3.PRD17.HENTI_TOTAL': lambda: cap['henti'][s], 'L2.E2.JAM_TERSEDIA': lambda: cap['avail'][s],
        'L2.E2.JAM_MESIN': lambda: cap['jm_s'][s], 'L2.E2.JAM_MESIN_P': lambda: cap['jm_p'][p], 'L2.E2.JAM_ORANG_P': lambda: cap['jo_p'][p],
        'L2.E2.UTIL_PENENTU': lambda: cap['umax'], 'L2.E2.FAKTOR_SERAP': lambda: cap['fs'],
        'L2.E2.SHIFT_AKTIF': lambda: F(cap['shift'][s]), 'L2.E2.BIAYA_SHIFT': lambda: cap['bshift'][s],
        'L2.E2.SHIFT_PRODUK': lambda: co['upah']['shift'], 'L3.PRD17.HARGA_JUAL_RESIN': lambda: HJ[t][p],
        'L2.E2.PDPT_KOTOR': lambda: REV[t][(p, c)]['kot'], 'L2.E2.PDPT_NETO': lambda: REV[t][(p, c)]['neto'],
        'L2.E2.PDPT_GRADE2': lambda: R[t]['kw'][p], 'L3.PRD17.RESEP_CAMPURAN': lambda: RESEP_CAMP[t][(p, m)],
        'L3.PRD17.HARGA_LANDED': lambda: LANDED[t][m], 'L2.E2.PAKAI': lambda: USE[t][(p, m)], 'L2.E2.PAKAI_M': lambda: BH[t][m]['use'],
        'L2.E2.BELI_RP': lambda: BH[t][m]['beli_rp'], 'L2.E2.HARGA_RATA': lambda: BH[t][m]['avg'], 'L2.E2.SALDO_BAHAN': lambda: BH[t][m]['ev'],
        'L2.E2.UPAH_VARIABEL': lambda: SD[t]['LANGSUNG']['upah_eng'], 'L2.E2.UPAH_VAR_PRODUK': lambda: co['upah']['var'],
        'L2.E2.UPAH_PRODUK': lambda: co['upah']['tot'], 'L2.E2.ENERGI': lambda: co['en']['tot'],
        'L2.E2.POOL_LISTRIK_GERAK': lambda: c_['gerak']['listrik pabrik'], 'L2.E2.POOL_NILAI': lambda: c_['pool'][g],
        'L2.E2.IDLE': lambda: c_['idle'], 'L2.E2.OVH_GERAK': lambda: co['gerak'], 'L2.E2.OVH_PRODUK': lambda: co['ovh'],
        'L2.E2.BIAYA_PROD': lambda: co['biaya'], 'L2.E2.SALDO_WIP': lambda: co['wip1'], 'L2.E2.HPP_UNIT': lambda: co['cpp'],
        'L2.E2.HPP': lambda: co['hpp'], 'L2.E2.SALDO_JADI': lambda: co['fg1']}[id_]()
POSR = rd(OUT + '/POS-RINCI.csv')
import itertools
for r in POSR:
    dims = [] if r['dimensi'] in ('-', '') else r['dimensi'].split(',')
    combos = list(itertools.product(*[DIMS[d] for d in dims])) if dims else [()]
    for cb in combos:
        ix = dict(zip(dims, cb))
        idx = '|'.join(f'{d}={ix[d]}' for d in dims)
        for t in T:
            RI.append([r['id'], idx, t, d6(val(r['id'], t, ix))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
assert {r[0] for r in RI} == {r['id'] for r in POSR}
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris')
bad = [(n, float(v)) for n, v in CHECK if abs(v) > F(1, 10 ** 6)]
print('pemeriksaan:', len(CHECK), 'butir;', 'gagal', bad if bad else 0)
