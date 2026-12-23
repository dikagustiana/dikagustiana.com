exec(open('/home/claude/skenario_prd21/kunci/hitung.py').read().replace("if __name__ == '__main__':", "if False:"))

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv

# revisi 11: biaya konversi yang diserap ke persediaan bulan itu (K-33 seluruhnya + K-28 + K-32), menurut produksi
DIS = {}
for t in T:
    d_ = dict(upah=sum(CO[t][p]['upah']['tot'] for p in P), energi=sum(CO[t][p]['en'] for p in P), ovh=sum(CO[t][p]['ovh'] for p in P))
    d_['tot'] = sum(d_.values()); DIS[t] = d_
SEDIA_ = {t: sum(CO[t][p]['wip1'] + CO[t][p]['fg1'] for p in P) for t in T}
SEDIA0_ = sum(CO[T[0]][p]['wip0'] + CO[T[0]][p]['fg0'] for p in P)
BAHAN_ = {t: sum(CO[t][p]['bahan'] for p in P) for t in T}
PENYP_ = {t: CO[t]['_']['peny_pabrik'] for t in T}
TB_, TAMBAH = {}, {}
KU = []
cum = {}
def acc(k, v):
    cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
for t in T:
    x = R[t]; cu = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'],
        'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
        'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pin'].values()),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']),
        'MODAL': -x['modal'],
    }
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    rv_ = REV[t]
    lr = {  # akun laba rugi: bulan ini, debit positif (O.2), lalu dikumulatifkan
        'PENJUALAN': -sum(r['kot'] for r in rv_.values()), 'POTONGAN': sum(r['pot'] for r in rv_.values()),
        'KLAIM': sum(r['kl'] for r in rv_.values()), 'RETUR': sum(r['ret'] for r in rv_.values()),
        'PDPT_SAMPINGAN': -sum(x['afal'].values()), 'HPP': x['hpp_p'], 'IDLE': x['idle'], 'BIAYA_DISERAP': -DIS[t]['tot'], 'AFKIR': x['afk'],
        'VARIANS': 0, 'BEBAN_NRV': 0, 'JUAL_KHUSUS': x['jual_khusus'], 'K18_BEBAN_CUKAI': 0, 'K18_BEBAN_JAMINAN_CUKAI': 0,
        'K18_BEBAN_GARANSI': 0, 'K18_BEBAN_AMORT_PENGEMBANGAN': 0, 'K3_ROYALTI': 0, 'K20_BEBAN_HAK_KEMBALI': 0,
        'ENERGI': cu['energi'],
        'OVH_LISTRIK': cu['pool']['listrik pabrik'] + cu['gerak']['listrik pabrik'],
        'OVH_AIR': cu['pool']['air dan utilitas'] + cu['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': cu['pool']['pemeliharaan mesin'] + cu['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': cu['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': cu['pool']['rumah tangga pabrik'],
        'OVH_MUTU': cu['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': cu['pool']['asuransi pabrik'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['harian'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['jp'] for k in K), 'IMBALAN': x['imbal'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_fa'], 'PENY_ROU': x['peny_rou'], 'BUNGA_SEWA': x['bunga_sewa'],
        'BUNGA_BANK': x['bunga_bank'], 'PDPT_BUNGA': -x['pdpt_bunga'], 'LAIN_LAIN': -x['lain_in'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['ptg'], 'PPH_FINAL': 0,
        'PROVISI_BEBAN': x['prov_beban'], 'JASA_MANAJEMEN': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g in GA_IDS: lr['GA_' + g] = x['ga'][g]
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    lrk = {k_: acc('LR:' + k_, v) for k_, v in lr.items()}
    for k_, v in lrk.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # revisi 11: akun neraca yang tetap tidak ditulis di kunci.csv, hanya untuk kontrol TB
    TB_[t] = {**akun, **lrk}
    TAMBAH[t] = {'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci'], 'PROVISI': -x['prov']}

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
          open('/home/claude/skenario_prd21/kunci/kontrol11.json', 'w'), indent=1)
for c in KONTROL: print({k: (v if k == 't' else round(float(v), 2)) for k, v in c.items()})
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
RI = []
def add(id_, idx, t, v): RI.append([id_, idx, t, rnd6(v)])
for t in T:
    cap = CAP[t]; cu = CO[t]['_']
    for p in P:
        for s in S: add('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P:
        for s in S: add('L2.E2.OUTPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uout'][s])
    for p in P: add('L2.E2.INPUT_UNIT', ix(p=p), t, PR[t][p]['inp'])
    for p in P: add('L2.E2.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for p in P: add('L2.E2.STOK_JADI_UNIT', ix(p=p), t, PR[t][p]['akhir'])
    for s in S: add('L3.PRD21.HENTI_TOTAL', ix(s=s), t, cap['henti'][s])
    for s in S: add('L2.E2.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    for s in S: add('L2.E2.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for p in P: add('L2.E2.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
    for p in P: add('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    add('L2.E2.UTIL_PENENTU', '', t, cap['umax'])
    add('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for s in S: add('L2.E2.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s])
    for s in S: add('L2.E2.BIAYA_SHIFT', ix(s=s), t, cap['bshift'][s])
    for p in P: add('L2.E2.SHIFT_PRODUK', ix(p=p), t, CO[t][p]['upah']['shift'])
    for p in P:
        for c in C: add('L2.E2.PDPT_KOTOR', ix(p=p, c=c), t, REV[t][(p, c)]['kot'])
    for p in P:
        for c in C: add('L2.E2.KLAIM', ix(p=p, c=c), t, REV[t][(p, c)]['kl'])
    for p in P:
        for c in C: add('L2.E2.PDPT_NETO', ix(p=p, c=c), t, REV[t][(p, c)]['neto'])
    for p in P: add('L2.E2.PDPT_GRADE2', ix(p=p), t, R[t]['afal'][p])
    for m in M: add('L2.E2.HARGA_BAHAN', ix(m=m), t, BH[t][m]['h'])
    for p in P:
        for m in M: add('L2.E2.PAKAI', ix(p=p, m=m), t, USE[t][(p, m)])
    for m in M: add('L2.E2.PAKAI_M', ix(m=m), t, BH[t][m]['use'])
    for m in M: add('L2.E2.BELI_RP', ix(m=m), t, BH[t][m]['beli_rp'])
    for m in M: add('L2.E2.HARGA_RATA', ix(m=m), t, BH[t][m]['avg'])
    for m in M: add('L2.E2.SALDO_BAHAN', ix(m=m), t, BH[t][m]['ev'])
    add('L2.E2.UPAH_VARIABEL', '', t, SD[t]['_']['uv'])
    for p in P: add('L2.E2.UPAH_VAR_PRODUK', ix(p=p), t, CO[t][p]['upah']['var'])
    for p in P: add('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah']['tot'])
    for p in P: add('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en'])
    add('L2.E2.POOL_LISTRIK_GERAK', '', t, cu['gerak']['listrik pabrik'])
    add('L2.E2.POOL_PEML_MESIN_GERAK', '', t, cu['gerak']['pemeliharaan mesin'])
    for g in G: add('L2.E2.POOL_NILAI', ix(g=g), t, cu['pool'][g])
    add('L2.E2.IDLE', '', t, cu['idle'])
    for p in P: add('L2.E2.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    for p in P: add('L2.E2.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: add('L2.E2.BIAYA_PROD', ix(p=p), t, CO[t][p]['biaya'])
    for p in P: add('L2.E2.SALDO_WIP', ix(p=p), t, CO[t][p]['wip1'])
    for p in P: add('L2.E2.HPP_UNIT', ix(p=p), t, CO[t][p]['cpp'])
    for p in P: add('L2.E2.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for p in P: add('L2.E2.SALDO_JADI', ix(p=p), t, CO[t][p]['fg1'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)

# ---------------------------------------------------------------- pemeriksaan id
pl = [r['id'] for r in rcsv(OUT + '/POS-LAPORAN.csv')]
akun_tb = {r['kunci'] for r in rcsv(OUT + '/AKUN-TB.csv')}
princi = [r['id'] for r in rcsv(OUT + '/POS-RINCI.csv')]
di = {r['id'] for r in rcsv(OUT + '/DAFTAR-INPUT.csv')}
ps = {r['id'] for r in rcsv(OUT + '/POS-SALDO.csv')}
ku_ids = {r[0] for r in KU}
assert set(pl) <= ku_ids, set(pl) - ku_ids
bad = [k for k in ku_ids if not (k in pl or (k.startswith('AKUN:') and k[5:] in akun_tb))]
assert not bad, bad
assert {r[0] for r in RI} == set(princi), set(princi) ^ {r[0] for r in RI}
miss_isi = sorted({k[0] for k in ISI} - di)
miss_sa = sorted({k[0] for k in SA} - ps)
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris')
print('id isian tak ada di DAFTAR-INPUT:', miss_isi, '; id saldo_awal tak ada di POS-SALDO:', miss_sa)
