# Menulis kunci.csv dan kunci_rinci.csv PRD-08 dari hitung.py (hitung tangan penyusun kunci).
# masukan/ hanya dibaca, tidak ditulis.
exec(open('/home/claude/skenario_prd08/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import sys
FOLDER_TULIS = sys.argv[1] if len(sys.argv) > 1 else OUT      # folder tulis (uji ke folder sementara lewat argumen)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
# BIAYA_DISERAP (O.2, revisi 11): biaya konversi pabrik (E3) + budidaya (E4), sebelum kredit ikutan, tanpa bahan, tanpa kapasitas menganggur
DSR = {t: {'E3 upah langsung (K-33)': sum(E3[t]['co'][p]['upah'] for p in P3), 'E3 energi proses (K-28)': sum(E3[t]['co'][p]['en']['tot'] for p in P3),
            'E3 overhead per produk (K-32)': sum(E3[t]['co'][p]['ovh'] for p in P3),
            'E4 upah langsung (K-133)': sum(E4[t]['co'][h]['upah'] for h in H), 'E4 overhead per kohort (K-132)': sum(E4[t]['co'][h]['ovh'] for h in H)} for t in T}
for t in T:   # jalan kedua: seluruh SDM LANGSUNG + energi + pool kedua engine - kapasitas menganggur
    assert sum(DSR[t].values()) == (SD[t]['LANGSUNG']['tot'] + E3[t]['energi'] + sum(E3[t]['pool'].values()) + E3[t]['gerak_tot'] + sum(E4[t]['pool'].values())
            + E4[t]['gerak_tot'] - E3[t]['idle'] - E4[t]['idle']), t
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
for i, t in enumerate(T):
    x = R[t]; e3 = E3[t]; e4 = E4[t]; c4 = e4['co']
    # arus bulanan untuk akun TB laba rugi (O.2; tanpa eliminasi)
    kot3 = sum(v['kot'] for v in e3['rev'].values()); pot3 = sum(v['pot'] for v in e3['rev'].values())
    kl3 = sum(v['kl'] for v in e3['rev'].values()); ret3 = sum(v['ret'] for v in e3['rev'].values())
    kot4 = sum(e4['hp'][p]['kanal'][c]['kot'] for p in P4 for c in C4)
    pot4 = sum(e4['hp'][p]['kanal'][c]['pot'] for p in P4 for c in C4)
    kl4 = sum(e4['hp'][p]['kanal'][c]['kl'] for p in P4 for c in C4)
    ret4 = sum(e4['hp'][p]['kanal'][c]['ret'] for p in P4 for c in C4)
    acc('PENJUALAN', -(kot3 + kot4)); acc('POTONGAN', pot3 + pot4); acc('KLAIM', kl3 + kl4); acc('RETUR', ret3 + ret4)
    acc('PDPT_SAMPINGAN', -x['pd_samp']); acc('JUAL_KHUSUS', e3['olah'])
    acc('HPP', e3['hpp_p'] + e4['hpp_hasil']); acc('IDLE', e3['idle'] + e4['idle']); acc('BIAYA_DISERAP', -sum(DSR[t].values())); acc('AFKIR', e3['afk'])
    acc('HPP_IKUTAN', e3['hpp_ik']); acc('BEBAN_DEPLESI', e4['mati']); acc('SUSUT_PERS', e4['susut'])
    acc('VARIANS', 0); acc('UNTUNG_NW', 0)
    acc('ENERGI', e3['energi'])
    for g, ak in [('listrik pabrik', 'OVH_LISTRIK'), ('air dan utilitas', 'OVH_AIR'), ('pemeliharaan mesin', 'OVH_PEML_MESIN')]:
        acc(ak, e3['pool'][g] + e3['gerak'][g])
    for g, ak in [('pemeliharaan bangunan', 'OVH_PEML_BANG'), ('rumah tangga pabrik', 'OVH_RT_PABRIK'), ('mutu dan sanitasi', 'OVH_MUTU'),
                  ('asuransi pabrik', 'OVH_ASURANSI_PABRIK')]:
        acc(ak, e3['pool'][g])
    acc('OVH_T_LISTRIK', e4['pool']['listrik dan aerasi'] + e4['gerak']['listrik dan aerasi'])
    acc('OVH_T_SANITASI', e4['pool']['sanitasi dan biosekuriti'] + e4['gerak']['sanitasi dan biosekuriti'])
    for g, ak in [('pemeliharaan kolam', 'OVH_T_PEML_KDG'), ('rumah tangga tambak', 'OVH_T_RT_FARM'),
                  ('laboratorium kualitas air', 'OVH_T_LAB_KESEHATAN'), ('asuransi tambak', 'OVH_T_ASURANSI_TERNAK')]:
        acc(ak, e4['pool'][g])
    acc('GAJI_POKOK', sum(SD[t][k]['gaji'] for k in K)); acc('UPAH_HARIAN', sum(SD[t][k]['harian'] for k in K))
    acc('THR', sum(SD[t][k]['thr'] for k in K)); acc('BONUS', sum(SD[t][k]['bon'] for k in K))
    for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): acc('BPJS_' + pr, sum(SD[t][k]['bp'][pr] for k in K))
    acc('KIRIM', x['kirim']); acc('KOMISI', x['komisi']); acc('PROMOSI', x['promosi']); acc('LISTING', x['listing'])
    acc('CKPN_BEBAN', x['bck']); acc('IMBALAN', x['imbal']); acc('AMORT_PREPAID', PP[t]['amort']); acc('JASA_MANAJEMEN', x['jasa'])
    for id_ in GA_ID: acc(GA_AKUN[id_], x['ga'][id_])
    acc('PENY', x['peny_reg']); acc('PENY_ROU', LS[t]['peny'])
    acc('BUNGA_BANK', sum(x['bunga'].values())); acc('BUNGA_SEWA', LS[t]['bunga']); acc('PDPT_BUNGA', -x['pdpt_bunga'])
    acc('LABA_JUAL_ASET', -x['laba_lepas']); acc('LAIN_LAIN', -x['lain_in']); acc('PROVISI_BEBAN', 0)
    acc('PAJAK_KINI', x['pph']); acc('PAJAK_TANGGUHAN', x['pajak_tg'])
    acc('_ppn_k', x['ppn_k']); acc('_setor', x['setor']); acc('_ppn_m', x['ppn_m']); acc('_pph', x['pph']); acc('_pph25', x['pph25'])
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pajak_tg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['oci_ak'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': sum(BH3[t][m]['ev'] for m in M3) + e4['pers_b'],
        'PERS_WIP': sum(e3['co'][p]['wip1'] for p in P3), 'PERS_JADI': sum(e3['co'][p]['fg1'] for p in P3),
        'PERS_IKUTAN': sum(IK[t][b]['ev'] for b in B3), 'PERS_PANEN': e4['pers_h'], 'ASET_BIO_BIAYA': e4['bio'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -sum(x['pin'].values()),
        'UTANG_PPN': -(S0('L1.13.SALDO_PPN') + cum['_ppn_k'] - cum['_setor']), 'PPN_MASUK': cum['_ppn_m'],
        'UTANG_PPH': -(S0('L1.13.UTANG_PPH') + cum['_pph']), 'PPH25': cum['_pph25'], 'MODAL': -x['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in cum.items():
        if not k_.startswith('_'): akun[k_] = v
    LBK += x['lb']; KTB[t] = kontrol_tb(akun, x['sl'], x['oci_ak'], LBK)
    assert abs(KTB[t][0]) < F(1, 10**6) and abs(KTB[t][1]) < F(1, 10**6), (t, [float(v) for v in KTB[t]])
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(FOLDER_TULIS + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    e3 = E3[t]; e4 = E4[t]; c3 = CAP3[t]; k4 = KAP4[t]
    # E4
    for h in H:
        x_ = POP[t][h]; c = e4['co'][h]
        kr('L3.PRD08.TEBAR', ix(h=h), t, x_['masuk']); kr('L2.E4.EKOR_HARI', ix(h=h), t, x_['eh'])
        kr('L2.E4.PANEN_KG', ix(h=h), t, x_['panen_kg']); kr('L2.E4.OVH_H', ix(h=h), t, c['ovh'])
        kr('L2.E4.UPAH_H', ix(h=h), t, c['upah']); kr('L2.E4.BELI_MASUK', ix(h=h), t, c['benur'])
        kr('L2.E4.KEMATIAN_RP', ix(h=h), t, c['mati_rp']); kr('L2.E4.BIO_BIAYA', ix(h=h), t, c['bio1'])
        kr('L2.E4.PDPT_AFKIR', ix(h=h), t, c['afkir'])
    kr('L2.E4.UTIL_RATA', '', t, k4['util'])
    for s in S4: kr('L2.E4.JAM_KURANG', ix(s=s), t, k4['kurang'][s])
    kr('L2.E4.UPAH_VARIABEL', '', t, k4['upah'])
    for m in M4: kr('L2.E4.BELI_RP', ix(m=m), t, BH4[t][m]['beli_rp'])
    kr('L2.E4.FAKTOR_SERAP', '', t, k4['fs']); kr('L2.E4.IDLE', '', t, e4['idle'])
    for p in P4:
        hp = e4['hp'][p]
        kr('L2.E4.PROD_KG_P', ix(p=p), t, hp['kgm']); kr('L2.E4.JUAL_P', ix(p=p), t, hp['jual'])
        kr('L2.E4.HPP_KG', ix(p=p), t, hp['avg']); kr('L2.E4.SALDO_HASIL', ix(p=p), t, hp['v1'])
        for c in C4: kr('L2.E4.PDPT_NETO', ix(p=p, c=c), t, hp['kanal'][c]['neto'])
    kr('L3.PRD08.HARGA_TRANSFER_UDANG', '', t, e4['hp'][UDANG4]['transfer'])
    kr('L3.PRD08.HARGA_TRANSFER_IKAN', '', t, e4['hp'][IKAN4]['transfer'])
    kr('L2.E4.IF_PDPT_INTERNAL', '', t, e4['internal']); kr('L2.E4.IF_HPP', '', t, e4['hpp'])
    # E3
    for p in P3:
        for c in C3: kr('L2.E3.PDPT_NETO', ix(p=p, c=c), t, e3['rev'][(p, c)]['neto'])
        kr('L2.E3.INPUT_UNIT', ix(p=p), t, PR[t][p]['uin'][CUCI])
    kr('L2.E3.UTIL_PENENTU', '', t, c3['umax']); kr('L2.E3.FAKTOR_SERAP', '', t, c3['fs']); kr('L2.E3.IDLE', '', t, e3['idle'])
    kr('L2.E3.UPAH_VARIABEL', '', t, c3['upvar'])
    for s in S3: kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, c3['biaya_shift'][s])
    for m in M3: kr('L2.E3.BELI_UNIT', ix(m=m), t, BH3[t][m]['beli']); kr('L2.E3.BELI_RP', ix(m=m), t, BH3[t][m]['beli_rp'])
    for p in P3:
        c = e3['co'][p]
        kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot']); kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, c['kredit'])
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.UPAH_PRODUK', ix(p=p), t, c['upah'])
        kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya']); kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp'])
    kr('L2.E3.IF_HPP', '', t, e3['hpp'])
W(FOLDER_TULIS + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI:
    assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SAW: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L2.E3.SALDO_BAHAN': 'PERS_BAHAN', 'L2.E4.SALDO_BAHAN': 'PERS_BAHAN', 'L2.E3.SALDO_WIP': 'PERS_WIP',
         'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN', 'L2.E4.SALDO_HASIL': 'PERS_PANEN',
         'L2.E4.BIO_BIAYA': 'ASET_BIO_BIAYA', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.12.AKRUAL': 'AKRUAL', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SAW.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], F(0)) + v
for a, v in TB0.items(): assert abs(sa_sum.get(a, F(0))) == abs(v), (a, sa_sum.get(a), v)
bad = [(t, n, float(v)) for t, n, v in periksa() if abs(v) > F(1, 10**6)]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(KU)//3 - len(pl)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('tb_awal jumlah', sum(TB0.values()), '| pemeriksaan identitas', len(periksa()), 'butir, semua |selisih| <= 1e-6')
for t in T: print('kontrol TB', t, 'neraca', float(KTB[t][0]), '| laba rugi + laba bersih kum - IDLE', float(KTB[t][1]), '| jumlah LR', rnd(KTB[t][2]), 'IDLE kum', [r[2] for r in KU if r[0] == 'AKUN:IDLE' and r[1] == t][0], '| BIAYA_DISERAP', [r[2] for r in KU if r[0] == 'AKUN:BIAYA_DISERAP' and r[1] == t][0])
