# Menulis kunci.csv dan kunci_rinci.csv PRD-09 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd09/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import sys
FOLDER_TULIS = sys.argv[1] if len(sys.argv) > 1 else OUT      # folder tulis (uji ke folder sementara lewat argumen)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def dec6(v):   # pembulatan eksak ke 6 desimal (setengah menjauhi nol)
    v = F(v); q = rnd(v * 10 ** 6)
    s = '-' if q < 0 else ''; q = abs(q)
    return f"{s}{q // 10**6}.{q % 10**6:06d}"

# ---------------------------------------------------------------- kunci.csv
# BIAYA_DISERAP (O.2, revisi 11): biaya konversi pabrik (E3) + budidaya (E4), sebelum kredit ikutan, tanpa bahan, tanpa kapasitas menganggur
DSR = {t: {'E3 upah langsung (K-33)': E3[t]['upah'], 'E3 energi proses (K-28)': E3[t]['energi'], 'E3 overhead per produk (K-32)': E3[t]['ovh'],
            'E4 upah langsung (K-133)': sum(E4[t]['blk'][h]['upah'] for h in H), 'E4 overhead per blok (K-132)': sum(E4[t]['blk'][h]['ovh'] for h in H)} for t in T}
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
GA_AKUN = {g: 'GA_' + g[len('L1.10.'):-len('_DASAR')] for g in GA_ID}
OVH3_AKUN = {'listrik PKS': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
             'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga PKS': 'OVH_RT_PABRIK', 'mutu dan laboratorium': 'OVH_MUTU',
             'asuransi PKS': 'OVH_ASURANSI_PABRIK'}
OVH4_AKUN = {'listrik dan air emplasemen': 'OVH_T_LISTRIK', 'pemeliharaan jalan dan jembatan': 'OVH_T_PEML_KDG',
             'pengendalian hama dan sanitasi': 'OVH_T_SANITASI', 'rumah tangga dan keamanan kebun': 'OVH_T_RT_FARM',
             'riset agronomi dan analisa daun': 'OVH_T_LAB_KESEHATAN', 'asuransi tanaman': 'OVH_T_ASURANSI_TERNAK'}
NOL_LR = ['VARIANS', 'UNTUNG_NW', 'BEBAN_NRV', 'PAJAK_TANGGUHAN', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'JASA_MANAJEMEN',
          'LISTING', 'PROVISI_BEBAN', 'K3_DEPLESI', 'K3_BEBAN_PROVISI', 'K3_AKRESI', 'K3_ROYALTI', 'K3_PDPT_PROGRES',
          'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_PENY_KEMASAN', 'K18_BEBAN_HAPUS_KEMASAN', 'K18_PDPT_JAMINAN_HANGUS']
for i, t in enumerate(T):
    x = R[t]; e3 = E3[t]; e4 = E4[t]
    kan_all = list(e3['kan'].values()) + list(e4['kan'].values())
    flows = {
        'PENJUALAN': -sum(k['kot'] for k in kan_all), 'POTONGAN': sum(k['pot'] for k in kan_all), 'KLAIM': sum(k['kl'] for k in kan_all),
        'RETUR': sum(k['ret'] for k in kan_all), 'PDPT_SAMPINGAN': -x['pd_ik'], 'JUAL_KHUSUS': x['olah_ik'],
        'HPP': e3['hpp'] + e4['hpp_tbs'], 'HPP_IKUTAN': e3['hpp_ik'], 'AFKIR': e3['afk'], 'IDLE': e3['idle'] + e4['idle'],
        'BIAYA_DISERAP': -sum(DSR[t].values()),
        'ENERGI': e3['energi'], 'BEBAN_DEPLESI': e4['mati_tot'], 'SUSUT_PERS': e4['susut_rp'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['upah'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K), 'BPJS_JP': sum(SD[t][k]['jp'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'],
        'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LSW[t]['peny'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LSW[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PAJAK_KINI': x['pph']}
    for g, ak in OVH3_AKUN.items(): flows[ak] = e3['pool'][g] + e3['gerak'].get(g, 0)
    for g, ak in OVH4_AKUN.items(): flows[ak] = e4['pool'][g] + e4['gerak'].get(g, 0)
    for g, ak in GA_AKUN.items(): flows[ak] = x['ga'][g]
    for ak in NOL_LR: flows.setdefault(ak, F(0))
    for k_, v in flows.items(): acc(k_, v)
    acc('_ppn_k', x['ppn_k']); acc('_setor', x['setor']); acc('_ppn_m', x['ppn_m']); acc('_pph', x['pph']); acc('_pph25', x['pph25'])
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': 0, 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': 0, 'L1.13.AKUM_OCI': O['oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': sum(BH3[t][m]['ev'] for m in M3) + sum(BH4[t][m]['ev'] for m in M4), 'PERS_WIP': e3['wip1'],
        'PERS_JADI': e3['fg1'], 'PERS_IKUTAN': sum(IK[t][b]['ev'] for b in B), 'PERS_PANEN': e4['tv1'],
        'ASET_BIO_BIAYA': e4['bio'], 'ASET_BIO_NW': 0,
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -O['provisi'], 'UTANG_PLASMA': 0,
        'UTANG_PPN': -(O['ppn'] + cum['_ppn_k'] - cum['_setor']), 'PPN_MASUK': cum['_ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['_pph']), 'PPH25': cum['_pph25'], 'MODAL': -O['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_ in flows: akun[k_] = cum[k_]
    LBK += x['lb']; KTB[t] = kontrol_tb(akun, x['sl'], O['oci'], LBK)
    assert abs(KTB[t][0]) < F(1, 10**6) and abs(KTB[t][1]) < F(1, 10**6), (t, [float(v) for v in KTB[t]])
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(FOLDER_TULIS + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, dec6(v)])
for t in T:
    e3 = E3[t]; e4 = E4[t]
    for h in H:
        po = PO[t][h]; b_ = e4['blk'][h]
        kr('L2.E4.POP', ix(h=h), t, po['akhir']); kr('L2.E4.EKOR_HARI', ix(h=h), t, po['ph']); kr('L2.E4.UMUR', ix(h=h), t, po['umur'])
        kr('L2.E4.HASIL_KG', ix(h=h), t, po['kg']); kr('L2.E4.JAM_ORANG_H', ix(h=h), t, po['jo'])
    for s in SH: kr('L2.E4.JAM_KURANG', ix(s=s), t, HM[t][s]['kurang'])
    kr('L2.E4.SALDO_HASIL', ix(p=P4), t, e4['tv1'])
    kr('L2.E4.UPAH_VARIABEL', '', t, UPAH4[t]['tot'])
    for m in M4: kr('L2.E4.PAKAI_M', ix(m=m), t, BH4[t][m]['use']); kr('L2.E4.BELI_RP', ix(m=m), t, BH4[t][m]['beli_rp'])
    kr('L2.E4.UTIL_RATA', '', t, UPAH4[t]['util'])
    for h in H:
        b_ = e4['blk'][h]
        kr('L2.E4.UPAH_H', ix(h=h), t, b_['upah']); kr('L2.E4.OVH_H', ix(h=h), t, b_['ovh']); kr('L2.E4.KAPITAL', ix(h=h), t, b_['kapital'])
        kr('L2.E4.KEMATIAN_RP', ix(h=h), t, b_['mati_rp']); kr('L2.E4.AMORT', ix(h=h), t, b_['amort']); kr('L2.E4.BIO_BIAYA', ix(h=h), t, b_['bio1'])
    kr('L2.E4.HPP_KG', ix(p=P4), t, e4['hppkg']); kr('L2.E4.JUAL_P', ix(p=P4), t, e4['jual']); kr('L2.E4.IF_HPP', '', t, e4['if_hpp'])
    kr('L2.E3.VOL_PROD', ix(p=CPO), t, PR[t]['prod']); kr('L2.E3.INPUT_UNIT', ix(p=CPO), t, PR[t]['input'])
    kr('L2.E3.UTIL_PENENTU', '', t, CAP[t]['umax']); kr('L2.E3.FAKTOR_SERAP', '', t, CAP[t]['fs'])
    kr('L2.E3.UPAH_VARIABEL', '', t, UPAH3[t]['tot'])
    for m in M3:
        kr('L2.E3.PAKAI_M', ix(m=m), t, BH3[t][m]['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, BH3[t][m]['h'])
        kr('L2.E3.BELI_RP', ix(m=m), t, BH3[t][m]['beli_rp'])
    for b in B:
        kr('L2.E3.VOL_IKUTAN', ix(b=b), t, IK[t][b]['bentuk']); kr('L2.E3.PDPT_IKUTAN', ix(b=b), t, IK[t][b]['pdpt'])
        kr('L2.E3.SALDO_IKUTAN', ix(b=b), t, IK[t][b]['ev'])
    kr('L2.E3.KREDIT_IKUTAN', ix(p=CPO), t, e3['kredit']); kr('L2.E3.OVH_PRODUK', ix(p=CPO), t, e3['ovh'])
    kr('L2.E3.BIAYA_PROD', ix(p=CPO), t, e3['biaya']); kr('L2.E3.HPP_UNIT', ix(p=CPO), t, e3['cpp'])
    kr('L2.E3.IDLE', '', t, e3['idle']); kr('L2.E3.IF_HPP', '', t, e3['if_hpp'])
    kr('L2.IF.PDPT_INTERNAL', '', t, R[t]['internal']); kr('L2.IF.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah'])
W(FOLDER_TULIS + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx), d in ISI.items():
    assert id_ in di, id_
    dims = [x_ for x_ in di[id_]['dimensi'].split(',') if x_ and x_ != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SAL: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [x_ for x_ in prr[id_]['dimensi'].split(',') if x_ and x_ != '-']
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
for (id_, idx), v in SAL.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], F(0)) + v
for a, v in TB0.items(): assert abs(sa_sum.get(a, 0)) == abs(v), (a, sa_sum.get(a), v)
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
akun_n = len({r[0] for r in KU if r[0].startswith('AKUN:')})
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {akun_n} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; tb_awal jumlah', sum(TB0.values()))
for t in T: print('cek transfer TBS (kg, Rp)', t, [float(v) for v in cek_transfer(t)])
for t in T: print('kontrol TB', t, 'neraca', float(KTB[t][0]), '| laba rugi + laba bersih kum - IDLE', float(KTB[t][1]), '| jumlah LR', rnd(KTB[t][2]), 'IDLE kum', [r[2] for r in KU if r[0] == 'AKUN:IDLE' and r[1] == t][0], '| BIAYA_DISERAP', [r[2] for r in KU if r[0] == 'AKUN:BIAYA_DISERAP' and r[1] == t][0])
