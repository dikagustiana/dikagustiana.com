# Menulis kunci.csv dan kunci_rinci.csv OPS-33 dari hitung.py. masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops33/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def rd(f): return baca(OUT + '/' + f)
PL = [r['id'] for r in rd('POS-LAPORAN.csv')]
AK = rd('AKUN-TB.csv'); AKK = [r['kunci'] for r in AK]; JENIS = {r['kunci']: r['jenis'] for r in AK}
TANPA_BARIS = ['KAPITALISASI_BIAYA', 'KAPITALISASI_BUNGA']            # revisi 11: akun baru bernilai nol, tidak diberi baris
AKK = [k_ for k_ in AKK if k_ not in TANPA_BARIS]

cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
AKUN = {}; POS = {}; KONTROL = {}
for t in T:
    x = R[t]; s = x['s']; c1, c2, c5 = (CO[t][e] for e in ('E1', 'E2', 'E5'))
    z0 = F(0)
    POS[t] = {
        'L1.13.PPH_YTD': x['pph_y'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': s['pph'],
        'L1.13.PPH_FINAL': z0, 'L1.13.SALDO_PPH_FINAL': z0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': s['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'],
        'L1.13.OCI_LINDUNG': z0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': s['oci'], 'L1.13.MODAL': s['modal'], 'L1.13.SALDO_LABA': s['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'],
        'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny'],
        'L1.15.EBITDA': x['ebit'] + x['peny'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
        'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': s['kas'], 'L1.15.MK_ASET': s['mka'], 'L1.15.MK_LIAB': s['mkl'],
        'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
        'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['net']}
    assert set(POS[t]) == set(PL), set(POS[t]) ^ set(PL)
    kot = sum(v['kot'] for v in REV[t].values()); lay = sum(RM[t][z]['neto'] for z in Z5)
    ak = {  # neraca: saldo akhir; debit positif, kredit negatif
        'KAS': s['kas'], 'PIUTANG': s['piut'], 'CKPN': -s['ckpn'], 'PREPAID': PP[t]['akhir'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'],
        'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': s['pt'], 'PERS_DAGANG': sum(GD[t][p]['ev'] for p in B1),
        'PERS_BAHAN': sum(BD[t][m]['ev'] for m in B2) + sum(BP5[t][m]['ev'] for m in B5),
        'UTANG_USAHA': -s['ub'], 'UTANG_LAIN': -s['ul'], 'AKRUAL': -s['akr'], 'UTANG_GAJI': -s['ug'], 'UTANG_BPJS': -s['ubp'],
        'UTANG_THR': -s['thr'], 'UTANG_BONUS': -s['bon'], 'LIAB_IMBALAN': -s['imb'], 'UTANG_BANK': -(s['ki'] + s['rk']), 'LIAB_SEWA': -x['ls'],
        'MODAL': -s['modal'], 'AKUM_OCI': -s['oci'], 'SALDO_LABA': -s['sl'], 'PPN_MASUK': acc('PPN_MASUK', x['ppn_m']), 'PPH25': acc('PPH25', x['pph25'])}
    ak['UTANG_PPN'] = -(s['ppn'] + ak['PPN_MASUK']); ak['UTANG_PPH'] = -(s['pph'] + ak['PPH25'])
    assert all(JENIS[k_] in ('aset', 'liabilitas', 'ekuitas') for k_ in ak) and sum(ak.values()) == 0, t
    lr = {  # laba rugi: arus bulan itu, dikumulatifkan di bawah
        'PENJ_DAGANG': -INTERNAL[t], 'PENJUALAN': -(kot + lay), 'POTONGAN': sum(v['pot'] for v in REV[t].values()),
        'RETUR': sum(v['ret'] for v in REV[t].values()), 'HPP': INTERNAL[t] + sum(JUAL2[t][p] * c2['unit'][p] for p in M2)
               + sum(v['pakai_rp'] for v in BP5[t].values()),         # revisi 11: + perlengkapan meja K-226
        'BIAYA_DISERAP': -sum(c2['upah'][p] + DP[t]['energi'][p] + c2['ovh'][p] for p in M2),   # K-133 + K-128 + K-132
        'SUSUT_SELISIH': c1['susut'], 'AFKIR': c1['buang'], 'IDLE': c1['idle'] + c2['idle'] + c5['idle'],
        'ENERGI': sum(DP[t]['energi'].values()) + sum(RM[t][z]['energi'] for z in Z5), 'JUAL_KHUSUS': KOMISI[t],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'], 'AMORT_PREPAID': PP[t]['amort'],
        'PENY': x['peny_at'], 'PENY_ROU': x['peny_rou'], 'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': x['b_sewa'], 'PDPT_BUNGA': -x['pb'],
        'LAIN_LAIN': -x['ll'], 'LABA_JUAL_ASET': -x['lepas'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_pt']}
    for r in BPR: lr['BPJS_' + r] = sum(SD[t][k]['iur'][r] for k in K)
    lr.update(x['ga'])
    for e, nm in (('E1', ['GDG_LISTRIK', 'GDG_AIR', 'GDG_PEML_ALAT', 'GDG_PEML_BANG', 'GDG_KEAMANAN', 'GDG_MUTU', 'GDG_ASURANSI']),
                  ('E2', ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']),
                  ('E5', ['K5_OPS_LISTRIK', 'K5_OPS_AIR', 'K5_OPS_PEML_ALAT', 'K5_OPS_PEML_BANG', 'K5_OPS_KEBERSIHAN', 'K5_OPS_MUTU', 'K5_OPS_ASURANSI'])):
        lr.update(zip(nm, CO[t][e]['nil'][3:]))
    assert set(lr) | set(ak) <= set(AKK), (set(lr) | set(ak)) - set(AKK)
    for k_, v in lr.items(): ak[k_] = acc('LR' + k_, v)
    # kontrol TB revisi 11 (O.2): jumlah laba rugi kumulatif = -laba bersih kumulatif + IDLE
    KONTROL[t] = (sum(ak[k_] for k_ in ak if k_ not in lr), sum(ak[k_] for k_ in lr), acc('lb', x['lb']), ak['IDLE'])
    assert KONTROL[t][0] == 0 and KONTROL[t][1] == -KONTROL[t][2] + KONTROL[t][3], (t, [float(v) for v in KONTROL[t]])
    AKUN[t] = {k_: ak.get(k_, F(0)) for k_ in AKK}                      # akun lain nol (O.2)
for k_, v in TBA.items():                                               # tb_awal selaras saldo_awal
    m_ = {'KAS': OPEN['kas'], 'PIUTANG': OPEN['piut'], 'CKPN': -OPEN['ckpn'], 'UTANG_THR': -OPEN['thr'], 'UTANG_GAJI': -OPEN['ug'],
          'UTANG_BPJS': -OPEN['ubp'], 'SALDO_LABA': -OPEN['sl'], 'UTANG_USAHA': -OPEN['ub'], 'UTANG_LAIN': -OPEN['ul'], 'PREPAID': OPEN['pre']}
    assert k_ not in m_ or m_[k_] == v, k_
assert TBA['PERS_DAGANG'] + TBA['PERS_BAHAN'] == OPEN['pers']
KU = [[k_, t, rnd(POS[t][k_])] for t in T for k_ in PL] + [['AKUN:' + k_, t, rnd(AKUN[t][k_])] for t in T for k_ in AKK]

KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    c1, c2, c5 = (CO[t][e] for e in ('E1', 'E2', 'E5'))
    for p in M2: kr('L3.OPS33.VOL_DINE_IN', ix(p=p), t, VOL[t][(p, 'dine-in')])
    for p in B1:
        g = GD[t][p]
        for id_, v in (('L3.OPS33.KIRIM_KE_DAPUR', KIRIM[t][p]), ('L3.OPS33.HARGA_JUAL_TRANSFER', g['avg']), ('L2.E1.STOK_TARGET', g['target']),
                       ('L2.E1.BELI_UNIT', g['beli']), ('L2.E1.HPP_UNIT', g['avg']), ('L2.E1.STOK_UNIT', g['akhir']), ('L2.E1.SUSUT_RP', g['b_susut']),
                       ('L2.E1.AFKIR', g['b_buang']), ('L2.E1.SALDO_DAGANG', g['ev']), ('L2.E1.OVH_PRODUK', c1['ovh'][p]), ('L2.E1.UPAH_PRODUK', c1['upah'][p])):
            kr(id_, ix(p=p), t, v)
    for s in S1: kr('L2.E1.UTILISASI', ix(s=s), t, CG[t]['util'][s])
    for id_, v in (('L3.OPS33.KOMISI_PLATFORM', KOMISI[t]), ('L2.E1.IF_PDPT_INTERNAL', INTERNAL[t]), ('L2.E1.IDLE', c1['idle']),
                   ('L2.E2.UTIL_PENENTU', DP[t]['umax']), ('L2.E2.IDLE', c2['idle']), ('L2.E5.OKUPANSI_TOTAL', OKUP[t]),
                   ('L2.E5.FAKTOR_SERAP', c5['fs']), ('L2.E5.IDLE', c5['idle'])): kr(id_, '', t, v)
    for p in M2:
        for s in S2: kr('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, DP[t]['masuk'][(p, s)])
        for c in C2: kr('L2.E2.PDPT_NETO', ix(p=p, c=c), t, REV[t][(p, c)]['neto'])
        for id_, v in (('UPAH_PRODUK', c2['upah'][p]), ('ENERGI', DP[t]['energi'][p]), ('OVH_PRODUK', c2['ovh'][p]), ('HPP_UNIT', c2['unit'][p])):
            kr('L2.E2.' + id_, ix(p=p), t, v)
    for m in B2:
        d = BD[t][m]
        for id_, v in (('PAKAI_M', d['pakai']), ('BELI_RP', d['beli_rp']), ('HARGA_RATA', d['rata']), ('SALDO_BAHAN', d['ev'])): kr('L2.E2.' + id_, ix(m=m), t, v)
    for z in Z5:
        d = RM[t][z]
        for c in C5: kr('L2.E5.TERJUAL', ix(t=z, c=c), t, d['cov']); kr('L2.E5.PDPT_NETO', ix(t=z, c=c), t, d['neto'])
        for id_, v in (('KAP_BULAN', d['kap']), ('ENERGI_T', d['energi']), ('UPAH_T', c5['upah'][z]), ('OVH_T', c5['ovh'][z]), ('HPP_T', c5['hpp'][z])):
            kr('L2.E5.' + id_, ix(t=z), t, v)
    for m in B5: kr('L2.E5.BELI_RP', ix(m=m), t, BP5[t][m]['beli_rp'])

if __name__ == '__main__':
    prr = {r['id']: r for r in rd('POS-RINCI.csv')}; urut = {k_: i for i, k_ in enumerate(prr)}
    assert {r[0] for r in KR} == set(prr), {r[0] for r in KR} ^ set(prr)
    for id_, idx, t, v in KR:
        dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
        assert [kv.split('=')[0] for kv in idx.split('|') if kv] == dims, (id_, idx, dims)
    assert len({tuple(r[:3]) for r in KR}) == len(KR) and len({tuple(r[:2]) for r in KU}) == len(KU)
    di = {r['id'] for r in rd('DAFTAR-INPUT.csv')}; ps = {r['id'] for r in rd('POS-SALDO.csv')}
    print('id isian di luar DAFTAR-INPUT:', sorted({k_[0] for k_ in IS} - di), '| id saldo awal di luar POS-SALDO:', sorted({k_[0] for k_ in SAW} - ps))
    KR.sort(key=lambda r: (T.index(r[2]), urut[r[0]]))
    pr = periksa(); assert not [1 for _, _, v in pr if v != 0]
    W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
    for f in ('kunci.csv', 'kunci_rinci.csv'):
        b_ = open(OUT + '/' + f, 'rb').read(); print(f, b_.count(b'\n') - 1, 'baris data, md5', hashlib.md5(b_).hexdigest())
    print(len(PL), 'pos laporan;', len(AKK), 'akun;', sum(1 for k_ in AKK if any(AKUN[t][k_] for t in T)), 'akun berisi;', len(prr), 'pos rinci;', len(pr), 'pemeriksaan nol')
