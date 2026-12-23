# Menulis kunci.csv dan kunci_rinci.csv PRD-06 dari hitung.py (hitung tangan penyusun kunci). DATA REKAAN.
# masukan/ TIDAK ditulis (sudah ditetapkan); di sini hanya diperiksa.
import sys
sys.path.insert(0, '/home/claude/skenario_prd06/kunci')
from hitung import *          # noqa: F401,F403
import hitung as HT

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f_:
        w = csv.writer(f_, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, x): cum[k_] = cum.get(k_, Z) + F(x); return cum[k_]
OVH_AK = {'listrik dan air kandang': 'OVH_T_LISTRIK', 'pemeliharaan kandang': 'OVH_T_PEML_KDG',
          'sanitasi dan biosekuriti': 'OVH_T_SANITASI', 'rumah tangga farm': 'OVH_T_RT_FARM',
          'laboratorium kesehatan': 'OVH_T_LAB_KESEHATAN', 'asuransi ternak': 'OVH_T_ASURANSI_TERNAK'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
       'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
       'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
       'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
NERACA = ['KAS', 'PIUTANG', 'CKPN', 'UM_BELI', 'PREPAID', 'PERS_BAHAN', 'PERS_PANEN', 'ASET_BIO_BIAYA', 'ASET_BIO_NW', 'ASET_TETAP',
          'AKUM', 'ADP', 'ROU', 'ASET_PAJAK_TANGGUHAN', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'LIAB_SEWA', 'UTANG_BANK', 'PROVISI', 'UTANG_PLASMA', 'UTANG_PPN',
          'PPN_MASUK', 'UTANG_PPH', 'PPH25', 'MODAL', 'AKUM_OCI']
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
        'PREPAID': x['prepaid'], 'PERS_BAHAN': x['pers_bahan'], 'PERS_PANEN': x['pers_hasil'],
        'ASET_BIO_BIAYA': x['bio_biaya'], 'ASET_BIO_NW': x['bio_adj'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['pin'].values()), 'PROVISI': -x['prov'],
        'UTANG_PLASMA': -x['plasma'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari, debit positif, kredit negatif
        'PENJUALAN': -acc('kot', sum(r['kot'] for r in rv_)), 'POTONGAN': acc('pot', sum(r['pot'] for r in rv_)),
        'KLAIM': acc('kl', sum(r['kl'] for r in rv_)), 'RETUR': acc('ret', sum(r['ret'] for r in rv_)),
        'PDPT_SAMPINGAN': -acc('afkir', x['afkir']),
        'HPP': acc('hpp_p', x['hpp_p']), 'IDLE': acc('idle', x['idle']), 'BEBAN_DEPLESI': acc('mati', x['kematian']),
        'SUSUT_PERS': acc('susut', x['susut']), 'UNTUNG_NW': -acc('nw', x['ubah_nw']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', sum(LS[t][l]['peny'] for l in SEWA_L)),
        'BUNGA_SEWA': acc('bsewa', x['bunga_sewa']), 'BUNGA_BANK': acc('bbank', sum(x['bunga_f'].values())),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH_AK.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items():
        if any(raw(id_, ix(d=d_), tt) for d_ in DEPTS for tt in T): akun[ak] = acc(ak, x['ga'][id_])
    # revisi 11 (bagian O): pengurang beban, kredit = negatif, kumulatif sejak Januari
    assert sum(biaya_diserap(t)) == biaya_diserap_uji(t), t
    akun['BIAYA_DISERAP'] = -acc('diserap', sum(biaya_diserap(t)))
    # kontrol TB revisi 11 (bagian O), pecahan penuh; jenis akun dari AKUN-TB.csv, SALDO_LABA (tidak ditulis) diambil dari pos laporan
    jns = {r_['kunci']: r_['jenis'] for r_ in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    assert {jns[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
    s_ner = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('aset', 'liabilitas', 'ekuitas')) - x['sl']
    s_lr = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('pendapatan', 'beban'))
    LB_KUM = globals().get('LB_KUM', F(0)) + F(x['lb'])
    assert s_ner == 0, (t, 'neraca', float(s_ner))
    assert s_lr == -LB_KUM + akun['IDLE'], (t, 'laba rugi', float(s_lr + LB_KUM - akun['IDLE']))
    print('kontrol TB', t, '| neraca', float(s_ner), '| laba rugi', rnd(s_lr), '= -laba kumulatif', rnd(-LB_KUM), '+ IDLE', rnd(akun['IDLE']), '| BIAYA_DISERAP', rnd(akun['BIAYA_DISERAP']))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
    # uji silang neraca saldo menurut FUNGSI: akun neraca + laba rugi kumulatif menurut pos laporan - saldo laba awal + dividen = 0
    lr = acc('f_lr', -x['pend'] + x['hpp'] + x['bj'] + x['bu'] - x['lain'] + x['keu'] + x['pph'] + x['b_pt'])
    tb = sum(F(akun[k_]) for k_ in NERACA) + lr - O['saldo_laba'] + sum(R[tt]['dividen'] for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, val): KR.append([id_, idx, t, f"{float(F(val)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for h in H:
        q = POPL[t][h]; b_ = BIO[t][h]; c = CO[t][h]
        for id_, val in (('POP', q['pop']), ('PANEN', q['panen']), ('EKOR_HARI', q['eh']), ('UMUR', q['umur']), ('BOBOT', q['bobot']),
                         ('PANEN_KG', q['panen_kg']), ('HASIL_KG', q['telur_kg']), ('OVH_GERAK', c['ovh_gerak']), ('OVH_H', c['ovh']),
                         ('UPAH_H', c['upah']), ('BELI_MASUK', b_['beli']), ('KAPITAL', c['kapital']), ('BIAYA_EKOR', b_['per_ekor']),
                         ('KEMATIAN_RP', b_['kematian']), ('PANEN_RP', b_['panen_rp']), ('AMORT', b_['amort']), ('BIO_BIAYA', b_['bio']),
                         ('ADJ_NW', b_['adj']), ('UBAH_NW', b_['ubah']), ('BIAYA_PLASMA', b_['plasma']), ('PDPT_AFKIR', AFK[t][h])):
            kr('L2.E4.' + id_, ix(h=h), t, val)
        for m in M: kr('L2.E4.PAKAI', ix(h=h, m=m), t, USE[t][(h, m)]['ren'])
    kr('L2.E4.UTIL_RATA', '', t, cap['util'])
    for s in S: kr('L2.E4.JAM_KURANG', ix(s=s), t, cap['kurang'][s])
    for m in M:
        v_ = BHN[t][m]
        kr('L2.E4.STOK_TARGET', ix(m=m), t, v_['target']); kr('L2.E4.BELI_RP', ix(m=m), t, v_['beli_rp'])
        kr('L2.E4.HARGA_RATA', ix(m=m), t, v_['avg']); kr('L2.E4.SALDO_BAHAN', ix(m=m), t, v_['ev'])
    kr('L2.E4.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E4.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik dan air kandang'])
    kr('L2.E4.POOL_SANITASI_GERAK', '', t, c_['gerak']['sanitasi dan biosekuriti'])
    kr('L2.E4.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E4.IDLE', '', t, c_['idle'])
    for p in P:
        v_ = HSL[t][p]
        kr('L2.E4.PROD_KG_P', ix(p=p), t, v_['prod']); kr('L2.E4.BIAYA_MASUK_P', ix(p=p), t, v_['masuk_rp'])
        kr('L2.E4.JUAL_P', ix(p=p), t, v_['jual']); kr('L2.E4.HPP_KG', ix(p=p), t, v_['avg']); kr('L2.E4.HPP', ix(p=p), t, v_['hpp'])
        kr('L2.E4.SALDO_HASIL', ix(p=p), t, v_['ev'])
        for c in C: kr('L2.E4.PDPT_NETO', ix(p=p, c=c), t, x['rev'][(p, c)]['neto'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas (masukan dibaca, tidak diubah)
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
TERLARANG = {r['masuk_ke'] for r in di.values() if r['masuk_ke']}
for (id_, idx, per), val in ISI.items():
    assert id_ in di, id_
    assert id_ not in TERLARANG, ('sel engine diisi langsung padahal ada pengisi lapis 3', id_)
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, idx) in SAW:
    assert id_ in ps, id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, val in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(a, b, c) for a, b, c, _ in KR}) == len(KR)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for (id_, idx, per) in ISI:
    if idx:
        for kv in idx.split('|'):
            d, vv = kv.split('=', 1); assert (d, vv) in angset, (id_, kv)
for id_, idx, t, val in KR:
    if idx:
        for kv in idx.split('|'):
            d, vv = kv.split('=', 1); assert (d, vv) in angset, (id_, kv)
# tb_awal selaras dengan saldo_awal (per akun penampung)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E4.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E4.SALDO_HASIL': 'PERS_PANEN', 'L2.E4.BIO_BIAYA': 'ASET_BIO_BIAYA', 'L2.E4.ADJ_NW': 'ASET_BIO_NW',
         'L2.E4.UTANG_PLASMA': 'UTANG_PLASMA', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         'L1.13.AKUM_OCI': 'AKUM_OCI'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_PLASMA', 'UTANG_BANK', 'LIAB_SEWA', 'AKRUAL', 'PROVISI', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL',
          'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'SALDO_LABA', 'AKUM_OCI'}
sa_sum = {}
for (id_, idx), val in SAW.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], Z) + val
for akn in set(sa_sum) | set(TB0):
    exp = -sa_sum.get(akn, Z) if akn in KREDIT else sa_sum.get(akn, Z)
    assert exp == TB0.get(akn, Z), (akn, exp, TB0.get(akn))
assert sum(TB0.values()) == 0
chk = periksa()
bad = [(t, n, float(val)) for t, n, val in chk if val != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan:', len(chk), 'butir identitas semua nol; tb_awal nol dan selaras saldo_awal; neraca saldo menurut fungsi nol tiap bulan')
