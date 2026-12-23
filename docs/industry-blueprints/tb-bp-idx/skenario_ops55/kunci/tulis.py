# Menulis kunci.csv dan kunci_rinci.csv OPS-55 dari hitung.py. Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops55/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
KU, cum = [], {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + v; return cum[k_]
NOL = ['UM_BELI', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'K5_INSENTIF_TANGGUH', 'K5_ASET_SEWA_GL', 'K5_PROP_INV',
       'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'VARIANS']
AKUN_OK = [r_['kunci'] for r_ in rd(OUT + '/AKUN-TB.csv')]
NOL += [k_ for k_ in AKUN_OK if k_.startswith('K17_')]
for t in T:
    x, v, p, co = R[t], V[t], P[t], CO[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['tangguh'], 'L1.13.UTANG_PPH': x['ut_pph'], 'L1.13.PPH_FINAL': 0,
        'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'],
        'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
        'L1.13.AKUM_OCI': x['aoci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': p['pend'], 'L1.15.HPP': co['hpp'],
        'L1.15.LABA_KOTOR': p['pend'] - co['hpp'], 'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
        'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'],
        'L1.15.TOTAL_LIAB': x['tliab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    sdm = lambda f_: sum(f_(SD[t][k]) for k in K)
    lr = {  # akun laba rugi: arus bulan itu, debit positif
        'PENJUALAN': -sum(r_['kot'] for r_ in p['rev'].values()), 'K5_PDPT_LAYANAN': -sum(p['lay_c'].values()), 'POTONGAN': sum(r_['pot'] for r_ in p['rev'].values()),
        'KLAIM': sum(r_['kl'] for r_ in p['rev'].values()), 'ENERGI': co['energi'], 'K5_OPS_LISTRIK': co['pool'][G[3]] + co['gerak'][G[3]],
        'K5_OPS_AIR': co['pool'][G[4]] + co['gerak'][G[4]], 'K5_OPS_PEML_ALAT': co['pool'][G[5]] + co['gerak'][G[5]], 'K5_OPS_PEML_BANG': co['pool'][G[6]],
        'K5_OPS_KEBERSIHAN': co['pool'][G[7]], 'K5_OPS_MUTU': co['pool'][G[8]], 'K5_OPS_ASURANSI': co['pool'][G[9]], 'IDLE': co['idle'], 'JUAL_KHUSUS': x['khusus'],
        'HPP': sum(BH[t][m]['use_rp'] for m in M),   # revisi 11, O.2: hanya pemakaian bahan (K-24, K-27)
        'GAJI_POKOK': sdm(lambda s: s['gaji']), 'UPAH_HARIAN': sdm(lambda s: s['harian']), 'THR': sdm(lambda s: s['thr']), 'BONUS': sdm(lambda s: s['bon']),
        **{'BPJS_' + z: sdm(lambda s: s['bp'][z]) for z in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}, 'IMBALAN': x['imbal'], 'CKPN_BEBAN': x['bck'], 'KIRIM': x['kirim'],
        'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], **{GA_AKUN[k_]: x['ga'][k_] for k_ in GA_AKUN}, 'JASA_MANAJEMEN': x['bersama'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_at'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'],
        'PDPT_BUNGA': -x['p_bunga'], 'LAIN_LAIN': -(x['lain_in'] + x['hangus']), 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['pr_b'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['tangguh']}
    akun = {k_: acc(k_, F(val)) for k_, val in lr.items()}
    p25, ppnm = acc('PPH25', x['pph25']), acc('PPN_MASUK', x['ppn_m'])
    akun.update({'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': PP[t]['akhir'], 'PPH25': p25, 'PPN_MASUK': ppnm,
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': LS[t]['rou'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'PERS_BAHAN': x['pers'],
        'K5_ASET_KONTRAK': sum(p['kontrak'].values()), 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(p['muka'].values()),
        'K5_JAMINAN': -sum(p['dep'].values()), 'K5_UTANG_PUNGUT': -sum(p['s_pungut'].values()), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['ut_pph'] + p25), 'UTANG_PPN': -(x['ppn'] + ppnm),
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -LS[t]['liab'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['aoci'], 'SALDO_LABA': -x['sl']})
    neraca = ['KAS', 'PIUTANG', 'CKPN', 'PREPAID', 'PPH25', 'PPN_MASUK', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'ASET_PAJAK_TANGGUHAN', 'PERS_BAHAN', 'K5_ASET_KONTRAK',
              'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN',
              'UTANG_PPH', 'UTANG_PPN', 'UTANG_BANK', 'LIAB_SEWA', 'PROVISI', 'MODAL', 'AKUM_OCI', 'SALDO_LABA']
    assert sum(akun[k_] for k_ in neraca) == 0, t                       # akun neraca (saldo laba sudah memuat laba berjalan) berjumlah nol
    assert set(akun) == set(neraca) | set(lr)
    assert sum(akun[k_] for k_ in lr) == -sum(R[z]['lb'] for z in T if z <= t) + akun['IDLE'], t      # kontrol TB butir 2
    assert akun['HPP'] == TB0['PERS_BAHAN'] + sum(R[z]['beli'] for z in T if z <= t) - akun['PERS_BAHAN'], t   # pemeriksaan silang O.2
    for k_ in NOL: akun[k_] = F(0)
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_ in AKUN_OK:
        if k_ in akun: KU.append(['AKUN:' + k_, t, rnd(akun[k_])])
    LEWAT = [k_ for k_ in AKUN_OK if k_ not in akun]; assert set(akun) <= set(AKUN_OK)
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    x, v, p, co = R[t], V[t], P[t], CO[t]
    for c in C:
        for id_, val in [(L3 + 'HARGA_EFEKTIF', p['hef']), (L3 + 'KLAIM_HENTI', p['klp']), (L5 + 'PDPT_NETO_KANAL', p['neto_c']), (L3 + 'MUKA_TERIMA', p['terima']),
                         (L5 + 'DIAKUI_MUKA', p['diakui']), (L5 + 'SALDO_MUKA', p['muka']), (L3 + 'TIKET_HANGUS', p['hangus']), (L5 + 'PUNGUT', p['pungut']),
                         (L5 + 'SALDO_PUNGUT', p['s_pungut']), (L5 + 'ASET_KONTRAK', p['kontrak'])]: kr(id_, ix(c=c), t, val[c])
        for q in Q: kr(L5 + 'PDPT_LAYANAN', ix(q=q, c=c), t, p['lay'][q][c])
    for tp in TP:
        for id_, val in [('KAP_BULAN', v['kap']), ('JAM_ORANG_T', v['jo']), ('JAM_MESIN_T', v['ja']), ('UPAH_T', co['upah']), ('ENERGI_T', co['en_t']),
                         ('OVH_T', co['ovh']), ('HPP_T', co['hpp_t'])]: kr(L5 + id_, ix(t=tp), t, val[tp])
        for c in C:
            r_ = p['rev'][(tp, c)]
            for id_, val in [('TERJUAL', v['jual'][(tp, c)]), ('DITOLAK', v['tolak'][(tp, c)]), ('PDPT_KOTOR', r_['kot']), ('DISKON', r_['pot']), ('KLAIM', r_['kl']),
                             ('PDPT_NETO', r_['neto'])]: kr(L5 + id_, ix(t=tp, c=c), t, val)
    for m in M:
        h = BH[t][m]
        for id_, val in [('PAKAI_M', h['use']), ('BELI_RP', h['beli_rp']), ('HARGA_RATA', h['avg']), ('SALDO_BAHAN', h['ev'])]: kr(L5 + id_, ix(m=m), t, val)
    for q in Q: kr(L5 + 'HPP_Q', ix(q=q), t, co['hpp_q'][q])
    for id_, val in [(L5 + 'OKUPANSI_TOTAL', v['okup']), (L5 + 'UPAH_VARIABEL', SD[t]['LANGSUNG']['harian']), (L5 + 'POOL_LISTRIK_GERAK', co['gerak'][G[3]]),
                     (L5 + 'POOL_AIR_GERAK', co['gerak'][G[4]]), (L5 + 'POOL_PEML_ALAT_GERAK', co['gerak'][G[5]]), (L5 + 'FAKTOR_SERAP', v['fs']), (L5 + 'IDLE', co['idle']),
                     (L3 + 'TIKET_NETO', x['tiket_neto']), (L3 + 'BIAYA_TETAP_HARI', x['tetap_hari']), (L3 + 'MARGIN_PENGUNJUNG', x['margin']),
                     (L3 + 'PENGUNJUNG_IMPAS', x['impas'])]: kr(id_, '', t, val)
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r_['id'] for r_ in rd(OUT + '/DAFTAR-INPUT.csv')}; ps = {r_['id'] for r_ in rd(OUT + '/POS-SALDO.csv')}
assert {k_[0] for k_ in ISI} <= di and {k_[0] for k_ in SA} <= ps and set(TB0) <= set(AKUN_OK)
pl = [r_['id'] for r_ in rd(OUT + '/POS-LAPORAN.csv')]
assert set(pl) == {r_[0] for r_ in KU if not r_[0].startswith('AKUN:')}
assert len({(r_[0], r_[1]) for r_ in KU}) == len(KU) and len({tuple(r_[:3]) for r_ in KR}) == len(KR)
prr = {r_['id']: [d for d in r_['dimensi'].split(',') if d != '-'] for r_ in rd(OUT + '/POS-RINCI.csv')}
assert set(prr) == {r_[0] for r_ in KR}
from math import prod
for id_, ds in prr.items():
    rs = [r_ for r_ in KR if r_[0] == id_]
    assert len(rs) == 3 * prod(len(dim(d)) for d in ds), id_
    for r_ in rs: assert ([z.split('=')[0] for z in r_[1].split('|')] if r_[1] else []) == ds, r_
assert all(c == 0 for _, _, c in periksa())
md5 = lambda f_: hashlib.md5(open(OUT + '/' + f_, 'rb').read()).hexdigest()
print('kunci.csv', len(KU), 'baris', md5('kunci.csv'), '|', len(pl), 'pos +', len(KU) // 3 - len(pl), 'akun; akun dilewati:', LEWAT)
print('kunci_rinci.csv', len(KR), 'baris', md5('kunci_rinci.csv'), '|', len(prr), 'id')
print('identitas:', len(periksa()), 'butir, semua nol')
