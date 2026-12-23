# Menulis kunci.csv dan kunci_rinci.csv PRD-10 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd10/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import sys
FOLDER_TULIS = sys.argv[1] if len(sys.argv) > 1 else OUT      # folder tulis (uji ke folder sementara lewat argumen)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
# BIAYA_DISERAP (O.2, revisi 11): biaya konversi pabrik (E3) + budidaya (E4), sebelum kredit ikutan, tanpa bahan, tanpa kapasitas menganggur
DSR = {t: {'E3 upah langsung (K-33)': sum(CO3[t][p]['upah'] for p in P3), 'E3 energi proses (K-28)': sum(CO3[t][p]['en']['tot'] for p in P3),
            'E3 overhead per produk (K-32)': sum(CO3[t][p]['ovh'] for p in P3),
            'E4 upah langsung (K-133)': sum(CO4[t][h]['upah'] for h in H4), 'E4 overhead per kohort (K-132)': sum(CO4[t][h]['ovh'] for h in H4)} for t in T}
for t in T:   # jalan kedua: seluruh SDM LANGSUNG + energi + pool kedua engine - kapasitas menganggur
    assert sum(DSR[t].values()) == (SD[t]['LANGSUNG']['tot'] + R[t]['energi'] + sum(CO3[t]['_']['pool'].values()) + CO3[t]['_']['gerak_tot'] + sum(CO4[t]['_']['pool'].values())
            + CO4[t]['_']['gerak_tot'] - CO3[t]['_']['idle'] - CO4[t]['_']['idle']), t
JENIS_AK = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
def kontrol_tb(akun, sl, oci, lb_kum):
    """Sisa kontrol TB: (jumlah akun neraca; jumlah akun laba rugi + laba bersih kumulatif - IDLE). Saldo laba dan OCI tidak ditulis di kunci."""
    ner = sum(F(v) for a, v in akun.items() if JENIS_AK[a] in ('aset', 'liabilitas', 'ekuitas')) - sl - oci
    lr = sum(F(v) for a, v in akun.items() if JENIS_AK[a] in ('pendapatan', 'beban'))
    assert all(JENIS_AK[a] in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban') for a in akun)
    return ner, lr + lb_kum - F(akun['IDLE']), lr
KTB = {}; LBK = F(0)

KU = []
cum = {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v)
GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
           'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
           'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
           'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
           'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
OVH3_AKUN = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
             'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan laboratorium': 'OVH_MUTU',
             'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
OVH4_AKUN = {'listrik dan air kebun': 'OVH_T_LISTRIK', 'pemeliharaan jalan dan saluran': 'OVH_T_PEML_KDG',
             'pengendalian hama dan limbah': 'OVH_T_SANITASI', 'rumah tangga dan keamanan kebun': 'OVH_T_RT_FARM',
             'laboratorium tanah dan daun': 'OVH_T_LAB_KESEHATAN', 'asuransi tanaman': 'OVH_T_ASURANSI_TERNAK'}
AKUN_ROWS = {}
for i, t in enumerate(T):
    x = R[t]
    # arus bulanan akun laba rugi (debit positif, kredit negatif) dan akun neraca bruto PPN/PPh
    fl = {
        'PENJUALAN': -(sum(v['kot'] for v in REV3[t].values()) + sum(v['kot'] for v in REV4[t].values())),
        'POTONGAN': sum(v['pot'] for v in REV3[t].values()) + sum(v['pot'] for v in REV4[t].values()),
        'KLAIM': sum(v['kl'] for v in REV3[t].values()) + sum(v['kl'] for v in REV4[t].values()),
        'RETUR': sum(v['ret'] for v in REV3[t].values()) + sum(v['ret'] for v in REV4[t].values()),
        'PDPT_SAMPINGAN': -x['pd_ik'], 'JUAL_KHUSUS': x['olah_ik'], 'HPP_IKUTAN': x['hpp_ik'],
        'HPP': x['hpp3_p'] + x['hpp4_p'], 'IDLE': x['idle3'] + x['idle4'], 'BIAYA_DISERAP': -sum(DSR[t].values()), 'AFKIR': x['afk'],
        'BEBAN_DEPLESI': x['mati4'], 'SUSUT_PERS': x['susut4'], 'ENERGI': x['energi'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['jp'] for k in K),
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'IMBALAN': x['imbal'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': sum(x['bunga_f'].values()), 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PAJAK_KINI': x['pph'],
        'PPN_MASUK': x['ppn_m'], 'PPH25': x['pph25']}
    for id_, ak in GA_AKUN.items():
        if x['ga'][id_]: fl[ak] = x['ga'][id_]
    for g, ak in OVH3_AKUN.items():
        fl[ak] = CO3[t]['_']['pool'][g] + CO3[t]['_']['gerak'].get(g, 0)
    for g, ak in OVH4_AKUN.items():
        fl[ak] = CO4[t]['_']['pool'][g] + CO4[t]['_']['gerak'].get(g, 0)
    for k_, v in fl.items(): acc(k_, v)
    acc('_ppn_k', x['ppn_k']); acc('_setor', x['setor']); acc('_pph', x['pph'])
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['ptg_beban'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': -V('L1.9.UKUR_ULANG', '', t), 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': -V('L1.9.UKUR_ULANG', '', t),
        'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['ek'] - x['sl'] - x['oci'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] - V('L1.9.UKUR_ULANG', '', t), 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b3'] + x['pers_b4'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'PERS_PANEN': x['pers_h'], 'ASET_BIO_BIAYA': x['bio'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -sum(x['pin'].values()),
        'UTANG_PPN': -(S0('L1.13.SALDO_PPN') + cum['_ppn_k'] - cum['_setor']), 'PPN_MASUK': cum['PPN_MASUK'],
        'UTANG_PPH': -(S0('L1.13.UTANG_PPH') + cum['_pph']), 'PPH25': cum['PPH25'], 'MODAL': -(x['ek'] - x['sl'] - x['oci'])}
    for k_ in fl:
        if k_ not in ('PPN_MASUK', 'PPH25'): akun[k_] = cum[k_]
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    AKUN_ROWS[t] = akun
    LBK += x['lb']; KTB[t] = kontrol_tb(akun, x['sl'], x['oci'], LBK)
    assert abs(KTB[t][0]) < F(1, 10**6) and abs(KTB[t][1]) < F(1, 10**6), (t, [float(v) for v in KTB[t]])
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(FOLDER_TULIS + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    q = Q4[t]; hq = HQ[t]; cap = CAP[t]
    for h in H4:
        kr('L2.E4.POP', ix(h=h), t, q[h]['akhir']); kr('L2.E4.EKOR_HARI', ix(h=h), t, q[h]['eh'])
        kr('L2.E4.UMUR', ix(h=h), t, q[h]['umur']); kr('L2.E4.BOBOT', ix(h=h), t, q[h]['bobot'])
        kr('L2.E4.PANEN_KG', ix(h=h), t, q[h]['panen_kg']); kr('L2.E4.HASIL_KG', ix(h=h), t, q[h]['hasil'])
    kr('L2.E4.UTIL_RATA', '', t, hq['_']['util'])
    for s in S4:
        kr('L2.E4.JAM_KURANG', ix(s=s), t, hq[s]['kurang']); kr('L3.PRD10.TARIF_UPAH_POPULASI', ix(s=s), t, hq[s]['tarif'])
    kr('L2.E4.UPAH_VARIABEL', '', t, hq['_']['upah'])
    for m in M4: kr('L2.E4.BELI_RP', ix(m=m), t, BH4[t][m]['beli_rp'])
    for h in H4:
        c = CO4[t][h]
        kr('L2.E4.BELI_MASUK', ix(h=h), t, c['bibit']); kr('L2.E4.UPAH_H', ix(h=h), t, c['upah'])
        kr('L2.E4.OVH_H', ix(h=h), t, c['ovh']); kr('L2.E4.BIAYA_PERIODE', ix(h=h), t, c['biaya'])
        kr('L2.E4.KEMATIAN_RP', ix(h=h), t, c['mati_rp']); kr('L2.E4.AMORT', ix(h=h), t, c['amort'])
        kr('L2.E4.BIO_BIAYA', ix(h=h), t, c['bio1'])
    for p in P4:
        kr('L2.E4.JUAL_P', ix(p=p), t, HS[t][p]['jual']); kr('L2.E4.HPP_KG', ix(p=p), t, HS[t][p]['hpp_kg'])
        kr('L2.E4.SALDO_HASIL', ix(p=p), t, HS[t][p]['ev'])
    for p in P4:
        for c in C4: kr('L2.E4.PDPT_NETO', ix(p=p, c=c), t, REV4[t][(p, c)]['neto'])
    for p in P3:
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
        for s in S3: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax']); kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, CO3[t]['_']['idle'])
    for m in M3: kr('L2.E3.HARGA_BAHAN', ix(m=m), t, BH3[t][m]['h']); kr('L2.E3.BELI_RP', ix(m=m), t, BH3[t][m]['beli_rp'])
    kr('L2.E3.UPAH_VARIABEL', '', t, cap['harian'])
    for p in P3:
        c = CO3[t][p]
        kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot']); kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, c['kredit'])
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
    for b in B3: kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, IK[t][b]['pdpt'])
    for p in P3:
        for c in C3: kr('L2.E3.PDPT_NETO', ix(p=p, c=c), t, REV3[t][(p, c)]['neto'])
    kr('L2.IF.PDPT_INTERNAL', '', t, R[t]['internal'])
W(FOLDER_TULIS + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for (id_, idx) in _IS: assert id_ in di, id_
ps = {r['id'] for r in rd('POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E4.SALDO_BAHAN': 'PERS_BAHAN', 'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI',
         'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN', 'L2.E4.SALDO_HASIL': 'PERS_PANEN', 'L2.E4.BIO_BIAYA': 'ASET_BIO_BIAYA',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
for a, v in TB0.items(): assert abs(sa_sum[a]) == abs(v), (a, sa_sum[a], v)
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if abs(v) > F(1, 10**12)]
assert not bad, bad
unused = sorted(k for k in _IS if k not in USED)
print('kunci.csv', len(KU), '| kunci_rinci.csv', len(KR), '| id rinci', len(krid), '| pos laporan', len(pl))
print('pemeriksaan identitas:', len(periksa()), 'butir, |selisih| <= 1e-12')
print('isian tidak terbaca skrip:', unused)
for t in T: print('kontrol TB', t, 'neraca', float(KTB[t][0]), '| laba rugi + laba bersih kum - IDLE', float(KTB[t][1]), '| jumlah LR', rnd(KTB[t][2]), 'IDLE kum', [r[2] for r in KU if r[0] == 'AKUN:IDLE' and r[1] == t][0], '| BIAYA_DISERAP', [r[2] for r in KU if r[0] == 'AKUN:BIAYA_DISERAP' and r[1] == t][0])
