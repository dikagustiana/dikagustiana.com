# Menulis kunci.csv dan kunci_rinci.csv OPS-39 dari hitung.py (masukan tidak disentuh).
import sys, csv
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/skenario_ops39/kunci')
import hitung as H
from hitung import *

def W(f, head, rows):
    with open(OUT + '/' + f, 'w', newline='', encoding='utf-8') as h:
        w = csv.writer(h, lineterminator='\n'); w.writerow(head); w.writerows(rows)

cum = {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
NOL = ('PENJ_DAGANG PROMO_RAFAKSI RETUR HPP RUSAK_RETUR SUSUT_SELISIH AFKIR BEBAN_NRV BEBAN_KLAIM_TOLAK PENGURANG_PRINSIPAL PERS_DAGANG '
       'PENYISIHAN_PERS PIUTANG_PRINSIPAL UM_PRINSIPAL UTANG_PEMBIAYAAN BEBAN_BUNGA_STOK KIRIM_BBM KIRIM_PERAWATAN KIRIM_TOL KIRIM_JASA '
       'BIAYA_SALURAN BEBAN_GARANSI VARIANS_GUDANG ARM_TANGANI ARM_INPUT_LAIN ARM_DOCKING ARM_ASET_UNIT ARM_AMORT_DOCKING ARM_PENY_UNIT '
       'VARIANS KIRIM PPH_FINAL UTANG_PPH_FINAL SELISIH_KURS DERIVATIF DERIVATIF_LR KAS_DIBATASI_LAIN').split()
KU, KR = [], []
for t in T:
    x, e6, e1 = R[t], CO[t]['e6'], CO[t]['e1']; f = FR[t].values()
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pajak'], 'L1.13.PAJAK_TANGGUHAN': x['bpt'], 'L1.13.UTANG_PPH': x['pph'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dl'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['ocib'],
        'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['ocib'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['lk'], 'L1.15.BEBAN_JUAL': x['bj'],
        'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny'],
        'L1.15.EBITDA': x['ebit'] + x['peny'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
        'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['ocib'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'],
        'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
        'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['net']}
    mppn, m25 = acc('PPN_MASUK', x['ppn_m']), acc('PPH25', x['p25'])
    ner = {  # akun neraca: saldo akhir, debit positif
        'KAS': x['kas'], 'PIUTANG_TALANGAN': x['tal'], 'PIUTANG': x['piut'], 'CKPN': -x['ckpn'], 'UM_BELI': x['umpk'], 'PREPAID': x['prepaid'],
        'PPH25': m25, 'PPN_MASUK': mppn, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['ump'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'],
        'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPH': -(x['pph'] + m25), 'UTANG_PPN': -(x['ppn'] + mppn), 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['ls'],
        'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl'],
        'ARM_PERS_OPS': x['pers'], 'ARM_UM_OPS': x['kasbon'], 'ARM_PIUTANG_KLAIM': x['pklaim']}
    sd = lambda n: sum(SD[t][k][n] for k in K)
    arus = {  # akun laba rugi: arus bulan itu, debit positif
        'ARM_PDPT_DASAR': -sum(v['dasar'] for v in f), 'ARM_PDPT_TAMBAHAN': -sum(v['tamb'] for v in f), 'ARM_PDPT_LEWAT': -sum(v['lewat'] for v in f),
        'POTONGAN': sum(v['pot'] for v in f), 'KLAIM': sum(v['klaim'] for v in f), 'ARM_PDPT_KLAIM': -BA[t]['pulih'],
        'PDPT_JASA': -x['jasa'], 'HPP_JASA': e1['hj'], 'ARM_SEWA_VENDOR': BA[t]['vendor'], 'ARM_BBM': BA[t]['bbm'], 'ARM_BAHAN_AWAT': BA[t]['awat'],
        'ARM_SERVIS': BA[t]['servis'], 'ARM_DARURAT': BA[t]['darurat'], 'ARM_UJ': BA[t]['uj'], 'ARM_RUTE': BA[t]['rute'],
        'IDLE': e6['idle'] + e1['idle'], 'JUAL_KHUSUS': KHUSUS[t], 'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': sd('uh'), 'THR': sd('thr'), 'BONUS': sd('bon'),
        'IMBALAN': x['imbal'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'JASA_MANAJEMEN': x['alok'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pbunga'], 'LAIN_LAIN': -x['ll'],
        'LABA_JUAL_ASET': -x['lepas'], 'PROVISI_BEBAN': x['pb'], 'PAJAK_KINI': x['pajak'], 'PAJAK_TANGGUHAN': x['bpt']}
    for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): arus['BPJS_' + n] = sum(SD[t][k]['prg'][n] for k in K)
    for n in GAID: arus['GA_' + n] = x['ga'][n]
    for j, n in zip(range(3, 9), ('ASURANSI', 'IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT')):
        arus['OVH_ARM_' + n] = e6['pool'][G6[j]] + e6['ger'].get(G6[j], 0)
    for j, n in zip(range(3, 10), ('LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI')):
        arus['GDG_' + n] = e1['pool'][G1[j]] + e1['ger'].get(G1[j], 0)
    lr = {k: acc(k, v) for k, v in arus.items()}
    # kontrol TB bagian O.2
    assert sum(ner.values()) == 0, (t, float(sum(ner.values())))
    assert sum(v for k, v in lr.items() if k != 'IDLE') == -acc('_lb', x['lb']), t
    assert not (set(ner) & set(lr)) and not ((set(ner) | set(lr)) & set(NOL))
    KU += [[k, t, rnd(v)] for k, v in pos.items()]
    KU += [['AKUN:' + k, t, rnd(v)] for k, v in {**ner, **lr, **{n: 0 for n in NOL}}.items()]

    def d6(v):
        n = rnd(v, 6); s = f'{abs(n):07d}'
        return ('-' if n < 0 else '') + s[:-6] + '.' + s[-6:]
    def kr(id_, w, /, **kw): KR.append([id_, ix(**kw), t, d6(w)])
    for v in V6:
        for c in C:
            q = FR[t][v, c]
            for id_, k in (('L3.OPS39.CW_SHIPMENT', 'cw'), ('L3.OPS39.HARGA_SHIPMENT', 'hj'), ('L3.OPS39.BUY_SHIPMENT', 'hb'), ('L2.E6.VOL_SENDIRI', 'ns'),
                           ('L2.E6.PDPT_KOTOR', 'dasar'), ('L2.E6.PDPT_TAMBAHAN', 'tamb'), ('L2.E6.DISKON', 'pot'), ('L2.E6.PDPT_NETO', 'neto')):
                kr(id_, q[k], v=v, c=c)
        ar, ba, hv = AR[t]['v'][v], BA[t]['v'][v], e6['v'][v]
        for id_, w in (('SEWA_VENDOR', ba['vendor']), ('UNIT_HARI_SIAP', ar['uhs']), ('JARAK_TOTAL', ar['km']), ('BEBAN_SERVIS', ba['servis']),
                       ('BEBAN_UJ', ba['uj']), ('UPAH_ARMADA', hv['upah']), ('OVH_ARMADA', hv['ovh']), ('HPP', hv['hpp'])):
            kr('L2.E6.' + id_, w, v=v)
        for m in M: kr('L2.E6.PAKAI', BH[t][m]['pv'][v], v=v, m=m)
        kr('L3.OPS39.GP_PER_KG', GPKG[t][v], v=v)
    for m in M:
        for id_, k in (('BELI_UNIT', 'beli'), ('HARGA_RATA', 'avg'), ('SALDO_BAHAN', 'ev')): kr('L2.E6.' + id_, BH[t][m][k], m=m)
    kr('L2.E6.UPAH_VARIABEL', UH[t]['e6']); kr('L2.E6.UTIL_ARMADA', AR[t]['util']); kr('L2.E6.FAKTOR_SERAP', AR[t]['fs']); kr('L2.E6.IDLE', e6['idle'])
    for c in C:
        kr('L3.OPS39.M3_KONSOL', GD[t]['m3k'][c], c=c); kr('L2.E1.VOL_JUAL_BP', GD[t]['kel'][c], p=PR, c=c)
    kr('L2.E1.BELI_UNIT', IG[t]['terima'], p=PR); kr('L2.E1.STOK_UNIT', IG[t]['akhir'], p=PR)
    for s in S:
        kr('L2.E1.UNIT_AKTIVITAS', CG[t]['s'][s]['ua'], p=PR, s=s); kr('L2.E1.UTILISASI', CG[t]['s'][s]['util'], s=s)
    kr('L2.E1.UPAH_VARIABEL', UH[t]['e1']); kr('L2.E1.OVH_GERAK', sum(e1['ger'].values()), p=PR)
    kr('L2.E1.FAKTOR_SERAP', CG[t]['fs']); kr('L2.E1.IDLE', e1['idle']); kr('L2.E1.BIAYA_LAYAN', e1['layan'], p=PR)
    kr('L3.OPS39.VOL_KEPABEANAN', GD[t]['vj'][KPB]); kr('L3.OPS39.VOL_AGEN', GD[t]['vj'][AGN])
    for v in V1: kr('L2.E1.PDPT_JASA', GD[t]['pj'][v], v=v); kr('L2.E1.HPP_JASA', GD[t]['hj'][v], v=v)

bad = [(a, n, float(v)) for a, n, v in periksa() if v != 0]; assert not bad, bad
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; ak = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kp = {r[0] for r in KU}
assert {k for k in kp if not k.startswith('AKUN:')} == set(pl)
ka = {k[5:] for k in kp if k.startswith('AKUN:')}; assert ka <= ak, ka - ak
pr_ = {r['id']: [d for d in r['dimensi'].split(',') if d != '-'] for r in rd(OUT + '/POS-RINCI.csv')}
assert {r[0] for r in KR} == set(pr_)
for r in KR: assert [q.split('=')[0] for q in r[1].split('|') if q] == pr_[r[0]], r
assert len({tuple(r[:3]) for r in KR}) == len(KR) and len({tuple(r[:2]) for r in KU}) == len(KU)
W('kunci.csv', ['pos', 'periode', 'nilai'], KU)
W('kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
print('kunci.csv', len(KU), 'baris data:', len(pl), 'pos +', len(ka), 'akun; kunci_rinci.csv', len(KR), 'baris data; akun tak ditulis:', sorted(ak - ka))
