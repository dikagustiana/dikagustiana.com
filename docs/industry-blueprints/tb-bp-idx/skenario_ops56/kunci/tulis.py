# Menulis kunci.csv dan kunci_rinci.csv OPS-56 dari hitung.py. masukan/ hanya dibaca.
import hashlib, collections
exec(open('/home/claude/skenario_ops56/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def s6(x):
    n = rnd(F(x) * 10**6); s = '-' if n < 0 else ''; n = abs(n)
    return f'{s}{n // 10**6}.{n % 10**6:06d}'

AKUN = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
# akun yang menurut kebijakan bagian O.2 bernilai nol
NOL = (['KLAIM', 'VARIANS', 'KIRIM', 'KOMISI', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'UM_BELI', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN',
        'DERIVATIF', 'UTANG_PPH_FINAL', 'K5_UTANG_PUNGUT'] + [a_ for a_ in AKUN if a_.startswith('K17_')])
LEWAT = {'KAPITALISASI_BUNGA', 'MAP', 'ELIMINASI'}   # revisi 11: KAPITALISASI_BUNGA nol (O.2), tidak diberi baris; MAP dan ELIMINASI memo
KU, AK, POS = [], {}, {}
cum = collections.defaultdict(F)
for t in T:
    x = P[t]; r = R[t]; co = CO[t]; s = SD[t]
    pos = {'PPH_YTD': r['pph_ytd'], 'PPH': r['pphb'], 'PAJAK_TANGGUHAN': r['btg'], 'UTANG_PPH': r['upph'], 'PPH_FINAL': 0, 'SALDO_PPH_FINAL': 0,
           'PPN_KELUARAN': r['ppn_k'], 'DASAR_BELI_LAIN': r['dasar_lain'], 'PPN_MASUKAN': r['ppn_m'], 'SETOR_PPN': r['setor'], 'SALDO_PPN': r['ppn'],
           'OCI_UKUR_ULANG': r['ocib'], 'OCI_LINDUNG': 0, 'OCI': r['ocib'], 'AKUM_OCI': r['aoci'], 'MODAL': r['modal'], 'SALDO_LABA': r['sl']}
    pos = {'L1.13.' + k: v for k, v in pos.items()}
    pos.update({'L1.15.' + k: v for k, v in {
        'PENDAPATAN': x['pend'], 'HPP': co['hpp'], 'LABA_KOTOR': x['pend'] - co['hpp'], 'BEBAN_JUAL': r['bj'], 'BEBAN_UMUM': r['bu'], 'LAIN': r['lain'],
        'EBIT': r['ebit'], 'PENY_TOTAL': r['peny'], 'EBITDA': r['ebit'] + r['peny'], 'KEUANGAN': r['keu'], 'LSP': r['lsp'], 'LABA_BERSIH': r['lb'],
        'LABA_KOMPREHENSIF': r['lb'] + r['ocib'], 'KAS': r['kas'], 'MK_ASET': r['mka'], 'MK_LIAB': r['mkl'], 'TOTAL_ASET': r['aset'],
        'TOTAL_LIAB': r['liab'], 'EKUITAS': r['ek'], 'AK_OPERASI': r['op'], 'AK_INVESTASI': r['inv'], 'AK_PENDANAAN_DASAR': r['fin0'],
        'AK_PENDANAAN': r['fin'], 'ARUS_KAS_BERSIH': r['op'] + r['inv'] + r['fin']}.items()})
    j = lambda d: sum(d.values())
    arus = {'PENJUALAN': -j(x['kotor']), 'K5_PDPT_LAYANAN': -j(x['lay']), 'POTONGAN': j(x['pot']) + j(x['amort']), 'ENERGI': co['energi'],
            'K5_OPS_LISTRIK': co['penuh'][P4], 'K5_OPS_AIR': co['penuh'][P5], 'K5_OPS_PEML_ALAT': co['penuh'][P6], 'K5_OPS_PEML_BANG': co['penuh'][P7],
            'K5_OPS_KEBERSIHAN': co['penuh'][P8], 'K5_OPS_MUTU': co['penuh'][P9], 'K5_OPS_ASURANSI': co['penuh'][P10], 'IDLE': co['idle'],
            'JUAL_KHUSUS': r['komisi'], 'GAJI_POKOK': sum(s[k]['gaji'] for k in K), 'THR': sum(s[k]['thr'] for k in K), 'BONUS': sum(s[k]['bon'] for k in K),
            'UPAH_HARIAN': s['LANGSUNG']['uv'], 'IMBALAN': r['imbal'], 'CKPN_BEBAN': r['bck'], 'PROMOSI': r['promosi'], 'LISTING': r['listing'],
            'JASA_MANAJEMEN': r['bersama'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': r['peny_at'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': r['b_ki'] + r['b_rk'],
            'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -r['pbunga'], 'LAIN_LAIN': -(r['ll'] + r['dpot']), 'LABA_JUAL_ASET': -r['lepas'],
            'PROVISI_BEBAN': r['prb'], 'PAJAK_KINI': r['pphb'], 'PAJAK_TANGGUHAN': r['btg'], 'PPN_MASUK': r['ppn_m'], 'PPH25': r['pph25'],
            'HPP': BH[t]['use_rp']}      # revisi 11: pemakaian bahan kedua zona (K-24, K-27)
    for p in PROG: arus['BPJS_' + p] = sum(s[k]['bp'][p] for k in K)
    for n in GA_ID: arus['GA_' + n] = r['ga'][n]
    for k, v in arus.items(): cum[k] += v
    ak = {k: cum[k] for k in arus}
    ak.update({'UTANG_PPN': -(r['ppn'] + cum['PPN_MASUK']), 'UTANG_PPH': -(r['upph'] + cum['PPH25']), 'K5_ASET_SEWA_GL': j(x['gl']),
               'K5_INSENTIF_TANGGUH': j(x['ins']), 'K5_PROP_INV': x['pr'], 'UM_JUAL': -j(x['mk']), 'K5_JAMINAN': -j(x['dp']), 'SALDO_LABA': -r['sl'],
               'KAS': r['kas'], 'PIUTANG': j(r['piut']), 'CKPN': -j(r['ckpn']), 'PERS_BAHAN': BH[t]['ev'], 'K5_ASET_KONTRAK': j(x['ak']),
               'PREPAID': PP[t]['akhir'], 'ASET_TETAP': r['fh'], 'AKUM': -r['fk'], 'ADP': r['adp'], 'ROU': LS[t]['rou'], 'ASET_PAJAK_TANGGUHAN': r['dta'],
               'UTANG_USAHA': -r['ub'], 'UTANG_LAIN': -r['ul'], 'AKRUAL': -r['akr'], 'UTANG_GAJI': -r['ug'], 'UTANG_BPJS': -r['ubp'], 'UTANG_THR': -r['thr'],
               'UTANG_BONUS': -r['bon'], 'LIAB_IMBALAN': -r['imb'], 'PROVISI': -r['prov'], 'UTANG_BANK': -(r['ki'] + r['rk']), 'LIAB_SEWA': -LS[t]['liab'],
               'MODAL': -r['modal'], 'AKUM_OCI': -r['aoci']})
    ak.update({a_: F(0) for a_ in NOL})
    assert set(ak) == set(AKUN) - LEWAT, set(ak) ^ (set(AKUN) - LEWAT)
    # TB (O.2): akun neraca nol; semua akun laba rugi = -laba bersih kumulatif + saldo IDLE
    jenis = {r_['kunci']: r_['jenis'] for r_ in rd(OUT + '/AKUN-TB.csv')}
    assert sum(v for k, v in ak.items() if jenis[k] in ('aset', 'liabilitas', 'ekuitas')) == 0
    cum['_beli'] += BH[t]['beli_rp']; cum['_lb'] += r['lb']
    assert sum(v for k, v in ak.items() if jenis[k] in ('beban', 'pendapatan')) == -cum['_lb'] + ak['IDLE']
    assert ak['HPP'] == BH[T[0]]['sv'] + cum['_beli'] - BH[t]['ev']      # pembanding: saldo awal + pembelian - saldo akhir
    KU += [[k, t, rnd(v)] for k, v in pos.items()] + [['AKUN:' + a_, t, rnd(ak[a_])] for a_ in AKUN if a_ in ak]
    AK[t] = ak; POS[t] = pos
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
for t in T:
    v = V[t]; x = P[t]; co = CO[t]; bh = BH[t]
    tc = {'L3.OPS56.SEWA_EFEKTIF': v['efektif'], 'L3.OPS56.TARIF_TAGIH': v['tagih'], 'L3.OPS56.M2_PERMINTAAN': v['minta'], 'L2.E5.TERJUAL': v['sewa'],
          'L2.E5.DITOLAK': v['tolak'], 'L2.E5.PDPT_KOTOR': x['kotor'], 'L2.E5.DISKON': x['pot'], 'L2.E5.PDPT_NETO': x['neto']}
    qc = {'L2.E5.VOL_LAYANAN': v['vol'], 'L2.E5.PDPT_LAYANAN': x['lay']}
    pc = {'L3.OPS56.TOR_TARIF': v['tor'], 'L2.E5.PDPT_NETO_KANAL': x['neto_c'], 'L2.E5.SELISIH_SEWA': x['selisih'], 'L2.E5.SALDO_SEWA_GL': x['gl'],
          'L2.E5.INSENTIF_AMORT': x['amort'], 'L2.E5.SALDO_INSENTIF': x['ins'], 'L3.OPS56.MUKA_SEWA': x['terima'], 'L2.E5.DIAKUI_MUKA': x['diakui'],
          'L2.E5.SALDO_MUKA': x['mk'], 'L3.OPS56.DEPOSIT_MASUK': x['d_in'], 'L3.OPS56.DEPOSIT_KELUAR': x['d_out'], 'L2.E5.SALDO_DEPOSIT': x['dp'],
          'L2.E5.ASET_KONTRAK': x['ak'], 'L3.OPS56.KOMISI_AGEN': x['komisi']}
    pt = {'L2.E5.KAP_BULAN': v['kap'], 'L2.E5.UPAH_T': co['upah'], 'L2.E5.ENERGI_T': co['en'], 'L2.E5.OVH_T': co['ovh'], 'L2.E5.HPP_T': co['hpp_z']}
    pm = {'L2.E5.PAKAI_M': bh['use'], 'L2.E5.HARGA_RATA': bh['avg'], 'L2.E5.SALDO_BAHAN': bh['ev']}
    sk = {'L2.E5.OKUPANSI_TOTAL': v['okup'], 'L2.E5.SALDO_PROPERTI': x['pr'], 'L2.E5.UPAH_VARIABEL': SD[t]['LANGSUNG']['uv'],
          'L2.E5.POOL_AIR_GERAK': co['gerak'][P5], 'L2.E5.FAKTOR_SERAP': v['fs'], 'L2.E5.IDLE': co['idle'], 'L3.OPS56.BIAYA_OPS_GEDUNG': co['gedung'],
          'L3.OPS56.NOI_BULAN': co['noi']}
    for d in rd(OUT + '/POS-RINCI.csv'):
        id_ = d['id']; dim = d['dimensi']
        if id_ in tc: assert dim == 't,c'; KR += [[id_, zc(z, c), t, s6(tc[id_][z, c])] for z in Z for c in C]
        elif id_ in qc: assert dim == 'q,c'; KR += [[id_, f'q={q}|c={c}', t, s6(qc[id_][q, c])] for q in Q for c in C]
        elif id_ in pc: assert dim == 'c'; KR += [[id_, 'c=' + c, t, s6(pc[id_][c])] for c in C]
        elif id_ in pt: assert dim == 't'; KR += [[id_, 't=' + z, t, s6(pt[id_][z])] for z in Z]
        elif id_ in pm: assert dim == 'm'; KR.append([id_, 'm=' + BHN, t, s6(pm[id_])])
        else: assert dim == '-'; KR.append([id_, '', t, s6(sk[id_])])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')}; ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
assert {k[0] for k in ISI} <= di and {k[0] for k in SAW} <= ps
pl = {r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')}
assert {r[0] for r in KU if not r[0].startswith('AKUN:')} == pl
assert {r[0] for r in KR} == {r['id'] for r in rd(OUT + '/POS-RINCI.csv')}
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({tuple(r[:3]) for r in KR}) == len(KR)
bad = [(q_, float(y)) for *q_, y in periksa() if y != 0]; assert not bad, bad
# saldo awal selaras dengan tb_awal
def ju(id_): return sum(v for (i, _), v in SAW.items() if i == id_)
peta = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1), 'PERS_BAHAN': ('L2.E5.SALDO_BAHAN', 1),
        'K5_ASET_KONTRAK': ('L2.E5.ASET_KONTRAK', 1), 'UM_JUAL': ('L2.E5.SALDO_MUKA', -1), 'K5_JAMINAN': ('L2.E5.SALDO_DEPOSIT', -1),
        'K5_ASET_SEWA_GL': ('L2.E5.SALDO_SEWA_GL', 1), 'K5_INSENTIF_TANGGUH': ('L2.E5.SALDO_INSENTIF', 1), 'K5_PROP_INV': ('L2.E5.SALDO_PROPERTI', 1),
        'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
        'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
        'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1), 'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1),
        'UTANG_PPN': ('L1.13.SALDO_PPN', -1), 'UTANG_PPH': ('L1.13.UTANG_PPH', -1), 'ASET_PAJAK_TANGGUHAN': ('L1.13.PAJAK_TANGGUHAN_SALDO', 1),
        'MODAL': ('L1.13.MODAL', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
assert set(peta) == set(TBA) and all(TBA[a_] == ju(i) * tanda for a_, (i, tanda) in peta.items())
if __name__ == '__main__':
    md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
    print('kunci.csv', len(KU), 'baris', md5(OUT + '/kunci.csv')); print('kunci_rinci.csv', len(KR), 'baris', md5(OUT + '/kunci_rinci.csv'))
    print('identitas', len(periksa()), 'butir, semua nol; TB neraca nol dan TB laba rugi tertutup tiap bulan')
