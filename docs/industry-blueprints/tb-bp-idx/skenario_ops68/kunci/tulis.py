# Menulis kunci.csv dan kunci_rinci.csv OPS-68 dari hitung.py. masukan/ hanya dibaca.
import runpy
g = runpy.run_path('/home/claude/skenario_ops68/kunci/hitung.py', run_name='hitung')
globals().update({k: v for k, v in g.items() if not k.startswith('__')})
import csv, hashlib
def W(f, head, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(head); w.writerows(rows)
CUM = {}
def acc(n_, v): CUM[n_] = CUM.get(n_, F(0)) + v; return CUM[n_]

KU, POSV, AKV = [], {}, {}
for t in T:
    x = R[t]; m = MD[t]; em, ek = EM[t], EK[t]
    pos = {'L1.13.PPH_YTD': x['pphy'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['bpt'], 'L1.13.UTANG_PPH': x['uph'], 'L1.13.PPH_FINAL': 0,
           'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppnk'], 'L1.13.DASAR_BELI_LAIN': x['dbl'], 'L1.13.PPN_MASUKAN': x['ppnm'],
           'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
           'L1.13.AKUM_OCI': x['ao'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'],
           'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
           'L1.15.PENY_TOTAL': x['ptot'], 'L1.15.EBITDA': x['ebit'] + x['ptot'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
           'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'],
           'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
           'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    pm, p25 = acc('PPN_MASUK', x['ppnm']), acc('PPH25', x['p25'])
    ner = {'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ck'].values()), 'UM_BELI': x['ump'], 'PREPAID': PP[t]['akhir'], 'PPH25': p25,
           'PPN_MASUK': pm, 'ASET_TETAP': x['fh'], 'AKUM': -x['fk'], 'ADP': x['adp'], 'ROU': x['rou'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
           'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'UTANG_BONUS': -x['bon'],
           'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['uph'] + p25), 'UTANG_PPN': -(x['ppn'] + pm), 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['lsw'],
           'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['ao'], 'SALDO_LABA': -x['sl'],
           'K16_PERS_BLOK': x['blok'], 'K16_DEPOSIT_PEMASOK': x['sm']['dp'], 'K16_PIUT_REFUND': x['sm']['pr'], 'K16_DANA_TITIPAN': -x['sm']['dt'],
           'K16_UTANG_PEMASOK': -x['sm']['up'], 'K16_UTANG_BIAYA': -x['sm']['ubi'], 'K16_UM_PELANGGAN': -x['sm']['um'],
           'K8_ASET_KONTRAK': x['akt'], 'K8_LIAB_MUKA': -x['lkt'], 'K8_UM_DINAS': ek['umd'], 'K8_PERS_HABIS': INV[t]['ev']}
    smM = lambda n_: sum(m[c][n_] for c in CM)
    smK = lambda n_: sum(v[n_] for v in KR[t].values())
    sdk = lambda f: sum(f(SD[t][k]) for k in K)
    lr = {'K16_PDPT_KOMISI': -smM('kom'), 'K16_PDPT_INSENTIF': -smM('reb'), 'K16_PDPT_LAYANAN': -smM('fee'), 'K16_PDPT_PAKET': -smM('ntb_p'),
          'K16_POT_KOMISI_BATAL': smM('kbatal'), 'K16_POT_REFUND_PRINS': smM('ref_p'), 'K16_POT_PROMO': smM('kurang'), 'K16_BEBAN_PROMO': smM('bpromo'),
          'K16_HPP_BLOK': smM('hpp_blok'), 'K16_HPP_HANGUS': smM('hpp_hangus'), 'K16_HPP_TUR': smM('tur'), 'K16_HPP_SELISIH': smM('selisih'),
          'K8_PDPT_JASA': -smK('kot'), 'POTONGAN': smK('disk'), 'K8_POT_SLA': smK('sla'), 'K8_PDPT_ULANG': -ek['tagih'], 'K8_DINAS': ek['dinas'], 'K8_SUBKON': ek['sub'],
          'K8_HPP': sum(DL[t][p]['bahan'] for p in P), 'K8_LAIN': ek['lain'], 'K8_BENCH': ek['bench'], 'IDLE': em['idle'] + ek['idle'], 'JUAL_KHUSUS': x['khusus'],
          'GAJI_POKOK': sdk(lambda d: d['gaji']), 'UPAH_HARIAN': sdk(lambda d: d['har']), 'THR': sdk(lambda d: d['thr']), 'BONUS': sdk(lambda d: d['bon']),
          'IMBALAN': x['imbal'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
          'PENY': x['preg'], 'PENY_ROU': x['prou'], 'BUNGA_SEWA': x['bsw'], 'BUNGA_BANK': x['bki'] + x['brk'], 'PDPT_BUNGA': -x['pbg'], 'LABA_JUAL_ASET': -x['lepas'],
          'LAIN_LAIN': -x['ll'], 'PROVISI_BEBAN': x['pb'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['bpt'], 'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort']}
    for pr_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): lr['BPJS_' + pr_] = sum(SD[t][k]['ip'][pr_] for k in K)
    for g_, n_ in NDM.items(): lr['K16_OVH_' + n_] = em['pool'][g_] + em['ger'].get(g_, 0)
    for g_, n_ in NDK.items(): lr['K8_OVH_' + n_] = ek['pool'][g_] + ek['ger'].get(g_, 0)
    for n_ in GAN: lr['GA_' + n_] = x['ga'][n_]
    lr = {k_: acc(k_, F(v)) for k_, v in lr.items()}
    nol = {k_: F(0) for k_ in ('K16_PDPT_POIN K16_HPP_PIHAK3 K16_HPP_PAYMENT K16_HPP_KOMP K16_HPP_FRAUD K16_KAS_TITIPAN K16_UM_PEMANDU K16_DANA_JAMAAH K16_UTANG_PUNGUTAN '
           'K16_LIAB_POIN K16_LIAB_DOMPET VARIANS K18_ASET_PENGEMBANGAN K18_BEBAN_AMORT_PENGEMBANGAN KAPITALISASI_BIAYA UM_JUAL PIUTANG_TALANGAN KAS_DIBATASI_LAIN DERIVATIF DERIVATIF_LR '
           'SELISIH_KURS PPH_FINAL UTANG_PPH_FINAL').split()}
    akun = {**ner, **lr, **nol}; assert len(akun) == len(ner) + len(lr) + len(nol)
    # uji silang: akun neraca berjumlah nol; akun laba rugi menurut sifat (tanpa IDLE, K8_BENCH) = -laba kumulatif
    assert sum(ner.values()) == 0, (t, float(sum(ner.values())))
    laba = acc('_laba', x['lb'])
    assert sum(v for k_, v in lr.items() if k_ not in ('IDLE', 'K8_BENCH')) + laba == 0, t
    POSV[t], AKV[t] = pos, akun
    KU += [[k_, t, rnd(v)] for k_, v in pos.items()] + [['AKUN:' + k_, t, rnd(v)] for k_, v in akun.items()]

KRW = []
def kr(id_, ix, t, v): KRW.append([id_, '|'.join(f'{a}={b}' for a, b in ix.items()), t, f'{rnd(F(v) * 10**6) / 10**6:.6f}' if abs(v) < 10**8 else (lambda n: f"{'-' if n < 0 else ''}{abs(n) // 10**6}.{abs(n) % 10**6:06d}")(rnd(F(v) * 10**6))])
ME = {'KOMISI_BATAL': 'kbatal', 'PDPT_NETO': 'neto', 'TAGIH_KREDIT': 'tk', 'SETOR_T': 'setor', 'DANA_TITIPAN': 'dt', 'PIUT_REFUND': 'pr', 'UTANG_PEMASOK': 'up',
      'UM_PELANGGAN': 'um', 'SALDO_BLOK': 'ev', 'HANGUS_RP': 'hpp_hangus', 'DEPOSIT': 'dp', 'BIAYA_TUR': 'tur', 'UTANG_BIAYA': 'ubi', 'PPN_PIUTANG': 'ppnp'}
for t in T:
    x = R[t]; em, ek, j = EM[t], EK[t], JM[t]
    for n_, k_ in ME.items():
        for c in CM: kr('L2.E12.' + n_, dict(c=c), t, MD[t][c][k_])
    for n_, k_ in (('UPAH_KANAL', 'upah'), ('OVH_KANAL', 'ovh'), ('BIAYA_LANGSUNG', 'bl')):
        for c in CM: kr('L2.E12.' + n_, dict(c=c), t, em['c'][c][k_])
    kr('L2.E12.POOL_PUSAT_LAYANAN_GERAK', {}, t, em['ger'][GM[4]]); kr('L2.E12.FAKTOR_SERAP', {}, t, em['fs']); kr('L2.E12.IDLE', {}, t, em['idle'])
    for p in P:
        for n_, v in (('VOL_KERJA_P', VP[t][p]['kerja']), ('PDPT_TAGIH_DINAS', DL[t][p]['tagih']), ('JAM_ORANG_P', j['jo'][p]), ('JAM_ALAT_P', j['ja'][p]),
                      ('UPAH_PRODUK', ek['p'][p]['upah']), ('OVH_PRODUK', ek['p'][p]['ovh']), ('HPP', ek['p'][p]['hpp'])): kr('L2.E8.' + n_, dict(p=p), t, v)
        for c in CK: kr('L2.E8.PDPT_NETO', dict(p=p, c=c), t, KR[t][(p, c)]['neto'])
    for c in CK:
        for n_, k_ in (('ASET_BELUM_TAGIH', 'ak'), ('DIAKUI_DARI_MUKA', 'diakui'), ('TAGIHAN', 'tagihan')): kr('L2.E8.' + n_, dict(c=c), t, KT[t][c][k_])
    for r in RR: kr('L2.E8.JAM_DIBUTUHKAN', dict(r=r), t, j['r'][r]['butuh'])
    kr('L2.E8.HARGA_RATA', dict(m=BH), t, INV[t]['avg'])
    for n_, v in (('L2.E8.UTIL_PENENTU', j['upen']), ('L2.E8.TERSERAP_PCT', j['serap']), ('L2.E8.BENCH', ek['bench']), ('L2.E8.IDLE', ek['idle']),
                  ('L2.IF.PDPT_INTERNAL', x['internal']), ('L3.OPS68.HC_PITCH', PITCH[t]), ('L3.OPS68.SELISIH_MODAL_KERJA_MEDIA', x['smkm'])): kr(n_, {}, t, v)

# ---------------- pemeriksaan berkas
bad = [(a, b_, float(v)) for a, b_, v in periksa() if v]; assert not bad, bad
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; ak = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
for t in T:
    assert set(POSV[t]) == set(pl), set(pl) ^ set(POSV[t])
    assert set(ak) - set(AKV[t]) == {'ELIMINASI', 'MAP'} and set(AKV[t]) <= set(ak), (set(ak) ^ set(AKV[t]))
prr = {r['id']: r['dimensi'] for r in rd(OUT + '/POS-RINCI.csv')}
assert {r[0] for r in KRW} == set(prr), {r[0] for r in KRW} ^ set(prr)
from collections import Counter
cnt = Counter(r[0] for r in KRW)
for id_, dm in prr.items():
    lk = 'E12' if id_.startswith('L2.E12') else 'E8'; w_ = 3
    for d in [q_ for q_ in dm.split(',') if q_ != '-']: w_ *= len(ang(d, lk))
    assert cnt[id_] == w_, (id_, cnt[id_], w_)
    for r in KRW:
        if r[0] == id_: assert [kv.split('=')[0] for kv in r[1].split('|') if kv] == [q_ for q_ in dm.split(',') if q_ != '-'], r
assert len({tuple(r[:3]) for r in KRW}) == len(KRW) and len({tuple(r[:2]) for r in KU}) == len(KU)
# tb_awal selaras saldo_awal; setiap akun neraca pembuka dihitung ulang dari saldo_awal
_t0 = lambda *ids: sum(v for (i_, _), v in _SA.items() if i_ in ids)
for ak_, sg, ids in (('CKPN', -1, ['L1.14.CKPN_SALDO']), ('K16_PERS_BLOK', 1, ['L2.E12.SALDO_BLOK']), ('K16_DANA_TITIPAN', -1, ['L2.E12.DANA_TITIPAN']), ('K16_UTANG_PEMASOK', -1, ['L2.E12.UTANG_PEMASOK']),
                     ('K16_UTANG_BIAYA', -1, ['L2.E12.UTANG_BIAYA']), ('K16_UM_PELANGGAN', -1, ['L2.E12.UM_PELANGGAN']), ('K8_ASET_KONTRAK', 1, ['L2.E8.ASET_BELUM_TAGIH']), ('K8_LIAB_MUKA', -1, ['L2.E8.PDPT_MUKA']),
                     ('UTANG_BANK', -1, ['L1.12.PINJAMAN']), ('UTANG_BPJS', -1, ['L1.9.UTANG_BPJS']), ('MODAL', -1, ['L1.13.MODAL'])): assert TB0[ak_] == sg * _t0(*ids), ak_
assert set(TB0) <= set(ak)
assert TB0['KAS'] == O['kas'] and TB0['PIUTANG'] == O['piut'] and TB0['SALDO_LABA'] == -O['sl'] and TB0['UTANG_GAJI'] == -O['ug'] and TB0['UTANG_THR'] == -O['thr']

W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KRW)
if __name__ == '__main__':
    for f in ('kunci.csv', 'kunci_rinci.csv'):
        b_ = open(OUT + '/' + f, 'rb').read(); print(f, b_.count(b'\n') - 1, 'baris data', hashlib.md5(b_).hexdigest())
    print('akun per bulan', len(AKV[T[0]]), 'pos', len(pl), 'periksa', len(periksa()), 'butir nol')
    for t in T:
        em, ek = EM[t], EK[t]
        print(t, 'K-141 media', float(em['sdm'] + sum(em['pool'][g_] for g_ in GM[:3])), 'aset', rnd(R[t]['aset']), 'liab+ek', rnd(R[t]['liab'] + R[t]['ek']), 'kas', rnd(R[t]['kas']))
