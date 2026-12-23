# Menulis kunci.csv dan kunci_rinci.csv PRD-20 dari hitung.py (presisi penuh, pembulatan hanya di sini).
import csv
NS = {'__name__': 'hitung'}
exec(open('/home/claude/skenario_prd20/kunci/hitung.py', encoding='utf-8').read(), NS)
globals().update({k: v for k, v in NS.items() if not k.startswith('__')})

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def d6(x):
    """pembulatan eksak ke 6 desimal (setengah menjauhi nol)."""
    n = rnd(F(x) * 10 ** 6)
    sgn = '-' if n < 0 else ''
    n = abs(n)
    return f"{sgn}{n // 10**6}.{n % 10**6:06d}"

# ---------------------------------------------------------------- kunci.csv

# revisi 11: biaya konversi kedua engine yang diserap ke persediaan bulan itu (K-33 butir 2, K-133, K-28, K-128, K-32, K-132);
# kredit sebetan tidak dikurangkan, papan dari E3 (bahan E2) tidak termasuk
DIS = {}
for t in T:
    d_ = dict(upah3=CO3[t]['upah'], energi3=CO3[t]['energi'], ovh3=CO3[t]['ovh'],
              upah2=sum(CO2[t][p]['upah']['tot'] for p in P2), energi2=sum(CO2[t][p]['en'] for p in P2),
              ovh2=sum(CO2[t][p]['ovh'] for p in P2))
    d_['tot'] = sum(d_.values())
    for a_ in ('upah', 'energi', 'ovh'): d_[a_] = d_[a_ + '3'] + d_[a_ + '2']
    DIS[t] = d_
SEDIA_ = {t: CO3[t]['wip1'] + CO3[t]['fg1'] + sum(CO2[t][p]['wip1'] + CO2[t][p]['fg1'] for p in P2) for t in T}
SEDIA0_ = CO3[T[0]]['wip0'] + CO3[T[0]]['fg0'] + sum(CO2[T[0]][p]['wip0'] + CO2[T[0]][p]['fg0'] for p in P2)
BAHAN_ = {t: CO3[t]['bahan'] - CO3[t]['kredit'] + sum(CO2[t][p]['bahan'] for p in P2) for t in T}   # neto kredit sebetan
PENYP_ = PENY_PABRIK
TB_, TAMBAH = {}, {}
KU = []
cum = {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v)
AKUN_LR = {}
for t in T:
    x = R[t]; c3 = CO3[t]; c2 = CO2[t]['_']
    # arus laba rugi bulan ini per akun (debit +, kredit -) -- O.2
    kot = sum(REV3[t][c]['kot'] for c in C3) + sum(REV2[t][k_]['kot'] for k_ in REV2[t])
    pot = sum(REV3[t][c]['pot'] for c in C3) + sum(REV2[t][k_]['pot'] for k_ in REV2[t])
    kl = sum(REV3[t][c]['kl'] for c in C3) + sum(REV2[t][k_]['kl'] for k_ in REV2[t])
    ret = sum(REV3[t][c]['ret'] for c in C3) + sum(REV2[t][k_]['ret'] for k_ in REV2[t])
    ovh = {}
    for gg, key in POOLKEY.items():
        v = c3['pool'][gg] + c2['pool'][gg] + c3['keg'].get(gg, 0) + c2['keg'].get(gg, 0)
        ovh['OVH_' + key] = v
    arus = {
        'PENJUALAN': -kot, 'POTONGAN': pot, 'KLAIM': kl, 'RETUR': ret, 'PDPT_SAMPINGAN': -(x['seb'] + x['kw']),
        'JUAL_KHUSUS': x['jual_eng'], 'HPP': c3['hpp'] + sum(CO2[t][p]['hpp'] for p in P2), 'HPP_IKUTAN': SB[t]['hpp'],
        'IDLE': c3['idle'] + c2['idle'], 'BIAYA_DISERAP': -DIS[t]['tot'], 'AFKIR': 0, 'VARIANS': 0, 'ENERGI': c3['energi'] + c2['energi'],
        **ovh,
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['harian'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['bp']['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['bp']['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['bp']['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['bp']['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['bp']['jp'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'],
        'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'],
        'GA_SEWA_KANTOR': x['ga']['L1.10.SEWA_KANTOR_DASAR'], 'GA_PROFESIONAL': x['ga']['L1.10.PROFESIONAL_DASAR'],
        'GA_ATK': x['ga']['L1.10.ATK_DASAR'],
        'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': sum(x['bunga'].values()), 'BUNGA_SEWA': LS[t]['bunga'],
        'PDPT_BUNGA': -x['pbunga'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lainl'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': 0}
    for k_, v in arus.items(): acc('LR:' + k_, v)
    acc('ppn_k', x['ppn_k']); acc('setor', x['setor']); acc('ppn_m', x['ppn_m']); acc('pph', x['pph']); acc('pph25', x['pph25'])
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': 0, 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': 0, 'L1.13.AKUM_OCI': 0,
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b3'] + x['pers_b2'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'],
        'ADP': x['adp'], 'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pinj'].values()),
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum['pph']), 'PPH25': cum['pph25'], 'MODAL': -x['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_ in arus: akun[k_] = cum['LR:' + k_]
    AKUN_LR[t] = dict(akun)
    TB_[t] = dict(akun); TAMBAH[t] = {'SALDO_LABA': -x['sl']}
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
json.dump([{**{k: (v if k == 't' else str(F(v))) for k, v in c.items()}, **{a_: str(F(DIS[c['t']][a_])) for a_ in
            ('upah3', 'energi3', 'ovh3', 'upah2', 'energi2', 'ovh2')}} for c in KONTROL],
          open('/home/claude/skenario_prd20/kunci/kontrol11.json', 'w'), indent=1)
for c in KONTROL: print({k: (v if k == 't' else round(float(v), 2)) for k, v in c.items()})
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))]
akun_ok = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
ids = {r[0] for r in KU}
assert set(pl) <= ids, set(pl) - ids
for r in KU:
    assert r[0] in pl or (r[0].startswith('AKUN:') and r[0][5:] in akun_ok), r[0]

# ---------------------------------------------------------------- kunci_rinci.csv
RI = []
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def add(id_, idx, t, v): RI.append([id_, idx, t, d6(v)])
for t in T:
    for m in M3: add('L3.PRD20.HARGA_LANDED_E3', ix(m=m), t, BH3[t][m]['landed'])
    for m in M2: add('L3.PRD20.HARGA_LANDED_E2', ix(m=m), t, BH2[t][m]['landed'])
    add('L3.PRD20.TRANSFER_HARGA', '', t, CO3[t]['cpp'])
    add('L3.PRD20.TRANSFER_VOL', '', t, TRVOL[t])
    for p in P2: add('L3.PRD20.BOM_KOTOR', ix(p=p), t, resep2(p, 'papan kayu kering'))
    for p in P2: add('L3.PRD20.HARGA_FOB', ix(p=p), t, harga2(t, p, EKS))
    for c in C3: add('L2.E3.PDPT_NETO', ix(p=PAPAN, c=c), t, REV3[t][c]['neto'])
    add('L2.E3.VOL_PROD', ix(p=PAPAN), t, PR3[t]['prod'])
    add('L2.E3.INPUT_UNIT', ix(p=PAPAN), t, PR3[t]['inp'])
    add('L2.E3.UTIL_PENENTU', '', t, CAP3[t]['umax'])
    add('L2.E3.UPAH_VARIABEL', '', t, CAP3[t]['uv'])
    for m in M3: add('L2.E3.BELI_RP', ix(m=m), t, BH3[t][m]['beli_rp'])
    add('L2.E3.ENERGI', ix(p=PAPAN), t, CO3[t]['energi'])
    add('L2.E3.KREDIT_IKUTAN', ix(p=PAPAN), t, CO3[t]['kredit'])
    add('L2.E3.PDPT_IKUTAN', ix(b=SEB), t, SB[t]['pdpt'])
    add('L2.E3.HPP_IKUTAN', ix(b=SEB), t, SB[t]['hpp'])
    add('L2.E3.IDLE', '', t, CO3[t]['idle'])
    add('L2.E3.OVH_PRODUK', ix(p=PAPAN), t, CO3[t]['ovh'])
    add('L2.E3.UPAH_PRODUK', ix(p=PAPAN), t, CO3[t]['upah'])
    add('L2.E3.BIAYA_PROD', ix(p=PAPAN), t, CO3[t]['biaya'])
    add('L2.E3.HPP_UNIT', ix(p=PAPAN), t, CO3[t]['cpp'])
    add('L2.E3.HPP', ix(p=PAPAN), t, CO3[t]['hpp'])
    add('L2.E3.IF_PDPT_INTERNAL', '', t, R[t]['internal'])
    add('L2.E3.IF_HPP', '', t, CO3[t]['if_hpp'])
    for p in P2:
        for c in C2: add('L2.E2.PDPT_NETO', ix(p=p, c=c), t, REV2[t][(p, c)]['neto'])
    for p in P2: add('L2.E2.VOL_PROD', ix(p=p), t, PR2[t][p]['prod'])
    for p in P2:
        for s in S2: add('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR2[t][p]['uin'][s])
    add('L2.E2.UTIL_PENENTU', '', t, CAP2[t]['umax'])
    for s in S2: add('L2.E2.BIAYA_SHIFT', ix(s=s), t, CAP2[t]['shift'][s]['biaya'])
    for p in P2: add('L2.E2.SHIFT_PRODUK', ix(p=p), t, CAP2[t]['shp'][p])
    add('L2.E2.UPAH_VARIABEL', '', t, CAP2[t]['uv_tot'])
    for p in P2: add('L2.E2.UPAH_PRODUK', ix(p=p), t, CO2[t][p]['upah']['tot'])
    for m in M2: add('L2.E2.PAKAI_M', ix(m=m), t, QB2[t][m]['use'])
    for m in M2: add('L2.E2.BELI_UNIT', ix(m=m), t, QB2[t][m]['beli'])
    for m in M2: add('L2.E2.BELI_RP', ix(m=m), t, BH2[t][m]['beli_rp'])
    for p in P2: add('L2.E2.ENERGI', ix(p=p), t, CO2[t][p]['en'])
    for p in P2: add('L2.E2.OVH_PRODUK', ix(p=p), t, CO2[t][p]['ovh'])
    for p in P2: add('L2.E2.PDPT_GRADE2', ix(p=p), t, CO2[t]['_']['kw'][p])
    for p in P2: add('L2.E2.BIAYA_PROD', ix(p=p), t, CO2[t][p]['biaya'])
    for p in P2: add('L2.E2.HPP', ix(p=p), t, CO2[t][p]['hpp'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
pr = [r['id'] for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8'))]
assert set(pr) == {r[0] for r in RI}, (set(pr) ^ {r[0] for r in RI})

# ---------------------------------------------------------------- pemeriksaan sendiri tambahan
# tb_awal berjumlah nol dan selaras dengan saldo_awal
assert sum(TB0.values()) == 0
assert TB0['PERS_BAHAN'] == sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M2)
assert TB0['PERS_IKUTAN'] == sa('L2.E3.SALDO_IKUTAN', b=SEB)
assert TB0['UTANG_BANK'] == -sum(sa('L1.12.PINJAMAN', f=f_) for f_ in FAS)
assert TB0['SALDO_LABA'] == -sa('L1.13.SALDO_LABA') and TB0['KAS'] == sa('L1.15.KAS')
# id masukan ada di daftar
di = {r['id'] for r in csv.DictReader(open(OUT + '/DAFTAR-INPUT.csv', encoding='utf-8'))}
ps = {r['id'] for r in csv.DictReader(open(OUT + '/POS-SALDO.csv', encoding='utf-8'))}
miss_i = {k[0] for k in ISI} - di
miss_s = {k[0] for k in SA} - ps
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris; id isian di luar DAFTAR-INPUT:', miss_i or '-',
      '; id saldo_awal di luar POS-SALDO:', miss_s or '-')
for c in CHECK: print({k: (round(float(v), 6) if k != 't' else v) for k, v in c.items()})
