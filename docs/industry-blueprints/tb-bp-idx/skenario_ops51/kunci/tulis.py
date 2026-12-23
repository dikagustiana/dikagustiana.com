# Menulis kunci.csv dan kunci_rinci.csv OPS-51 dari hitung.py. Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops51/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(p, h, rows):
    with open(p, 'w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(h); w.writerows(rows)
def d6(x):
    n = rnd(F(x) * 10**6); s = '-' if n < 0 else ''; n = abs(n); return f'{s}{n // 10**6}.{n % 10**6:06d}'

AKUN_NOL = ['KLAIM', 'VARIANS', 'KIRIM', 'KOMISI', 'LISTING', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'PIUTANG_TALANGAN', 'UM_BELI',
            'DERIVATIF', 'KAS_DIBATASI_LAIN', 'UTANG_PPH_FINAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'K5_ASET_KONTRAK', 'K5_INSENTIF_TANGGUH',
            'K5_ASET_SEWA_GL', 'K5_PROP_INV'] + [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv') if r['kunci'].startswith('K17_')]
KU, KR, cum = [], [], {}
def cu(n, v): cum[n] = cum.get(n, F(0)) + F(v); return cum[n]
def ringkas(t):
    x = R[t]
    return {
     'L1.13.PPH_YTD': x['pytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['btg'], 'L1.13.UTANG_PPH': x['uph'], 'L1.13.PPH_FINAL': 0,
     'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppnk'], 'L1.13.DASAR_BELI_LAIN': x['dasar'], 'L1.13.PPN_MASUKAN': x['ppnm'],
     'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
     'L1.13.AKUM_OCI': x['aoci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'],
     'L1.15.LABA_KOTOR': x['lk_'], 'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
     'L1.15.PENY_TOTAL': x['peny_t'], 'L1.15.EBITDA': x['ebit'] + x['peny_t'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
     'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
     'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
     'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
     'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
for t in T:
    x, v, p, co, sd = R[t], V[t], P[t], CO[t], SD[t]
    pos = ringkas(t)
    sj = lambda f: sum(f(d) for d in sd.values())
    lr = {  # arus bulanan, debit positif (O.2)
     'PENJUALAN': -sum(p['kot'].values()), 'K5_PDPT_LAYANAN': -sum(p['lay'].values()), 'POTONGAN': sum(p['pot'].values()), 'ENERGI': co['en'],
     'HPP': sum(co['bq'].values()),   # revisi 11, O.2: hanya pemakaian bahan (K-24, K-27)
     'IDLE': co['idle'], 'JUAL_KHUSUS': x['khusus'], 'GAJI_POKOK': sj(lambda d: d['gaji']), 'UPAH_HARIAN': sj(lambda d: d['hon']),
     'THR': sj(lambda d: d['thr']), 'BONUS': sj(lambda d: d['bon']), 'IMBALAN': x['imbal'], 'CKPN_BEBAN': x['bck'], 'PROMOSI': x['promosi'],
     'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bki'] + x['brk'],
     'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pbunga'], 'LAIN_LAIN': -x['lainin'], 'LABA_JUAL_ASET': -x['laba_l'], 'PROVISI_BEBAN': x['pb'],
     'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['btg'], 'PPH25': x['p25'], 'PPN_MASUK': x['ppnm']}
    for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): lr['BPJS_' + pr] = sj(lambda d: d['bp'][pr])
    for n, a_ in zip(PID, ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI']): lr['K5_OPS_' + a_] = co['pool'][n] + co['grk'].get(n, 0)
    for n in GAID: lr['GA_' + n] = x['ga'][n]
    akun = {n: cu(n, val) for n, val in lr.items()}
    akun.update({
     'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': PP[t]['akhir'], 'PERS_BAHAN': x['pers'],
     'ASET_TETAP': x['fh'], 'AKUM': -x['fak'], 'ADP': x['adp'], 'ROU': LS[t]['rou'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'UTANG_USAHA': -x['ub'],
     'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(p['muka'].values()), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['s_uthr'], 'UTANG_GAJI': -x['s_ug'],
     'UTANG_BPJS': -x['s_ub'], 'UTANG_BONUS': -x['s_ubon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['uph'] + akun['PPH25']),
     'UTANG_PPN': -(x['ppn'] + akun['PPN_MASUK']), 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -LS[t]['liab'], 'PROVISI': -x['prov'],
     'MODAL': -x['modal'], 'AKUM_OCI': -x['aoci'], 'SALDO_LABA': -x['sl']})
    assert sum(akun[n] for n in ('KAS', 'PIUTANG', 'CKPN', 'PREPAID', 'PERS_BAHAN', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'ASET_PAJAK_TANGGUHAN', 'UTANG_USAHA',
       'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPH', 'PPH25', 'UTANG_PPN',
       'PPN_MASUK', 'UTANG_BANK', 'LIAB_SEWA', 'PROVISI', 'MODAL', 'AKUM_OCI', 'SALDO_LABA')) == 0
    # kontrol TB butir 2 dan pemeriksaan silang HPP (O.2)
    lbk = sum(R[s]['lb'] for s in T if s <= t)
    assert sum(akun[n] for n in lr if n not in ('PPH25', 'PPN_MASUK')) == -lbk + akun['IDLE'], t
    assert akun['HPP'] == TB0['PERS_BAHAN'] + sum(BH[s][m]['br'] for s in T if s <= t for m in M) - akun['PERS_BAHAN'], t
    for n in AKUN_NOL: assert n not in akun; akun[n] = 0
    KU += [[n, t, rnd(val)] for n, val in pos.items()] + [['AKUN:' + n, t, rnd(val)] for n, val in akun.items()]
    def kr(id_, idx, val): KR.append([id_, idx, t, d6(val)])
    for c in C:
        ic = f'c={c}'
        for n, val in (('SISWA_LANJUT', v['lanjut']), ('SISWA_BARU', v['baru']), ('SISWA_DIMINTA', v['diminta']), ('UP_BULAN', p['upb']),
                       ('TARIF_EFEKTIF', p['tef']), ('UANG_PANGKAL_TERIMA', p['terima'])): kr(O5 + n, ic, val[c])
        for n, val in (('PDPT_NETO_KANAL', p['netc']), ('DIAKUI_MUKA', p['akui']), ('SALDO_MUKA', p['muka'])): kr('L2.E5.' + n, ic, val[c])
    kr(O5 + 'HONOR_PER_KURSI', '', v['hpk'])
    for tp in TP:
        for n, val in (('KAP_BULAN', v['kap']), ('JAM_ORANG_T', v['jo']), ('JAM_MESIN_T', v['ja']), ('UPAH_T', co['upah']), ('OVH_GERAK', co['og']),
                       ('OVH_T', co['ovh']), ('HPP_T', co['ht'])): kr('L2.E5.' + n, f't={tp}', val[tp])
        for c in C:
            for n, val in (('TERJUAL', v['jual']), ('DITOLAK', v['tolak']), ('PDPT_KOTOR', p['kot']), ('DISKON', p['pot']), ('PDPT_NETO', p['net'])):
                kr('L2.E5.' + n, f't={tp}|c={c}', val[tp, c])
    for q in Q:
        for c in C: kr('L2.E5.VOL_LAYANAN', f'q={q}|c={c}', v['vol'][q, c]); kr('L2.E5.PDPT_LAYANAN', f'q={q}|c={c}', p['lay'][q, c])
        kr('L2.E5.ENERGI_Q', f'q={q}', EN[t][q]); kr('L2.E5.HPP_Q', f'q={q}', co['hq'][q])
    for m in M:
        for n, k_ in (('PAKAI_M', 'use'), ('BELI_RP', 'br'), ('HARGA_RATA', 'avg'), ('SALDO_BAHAN', 'ev')): kr('L2.E5.' + n, f'm={m}', BH[t][m][k_])
    for n, val in (('OKUPANSI_TOTAL', v['okup']), ('UPAH_VARIABEL', sd['LANGSUNG']['hon']), ('POOL_LISTRIK_GERAK', co['grk'][G[3]]),
                   ('POOL_AIR_GERAK', co['grk'][G[4]]), ('POOL_PEML_ALAT_GERAK', co['grk'][G[5]]), ('FAKTOR_SERAP', v['fs']), ('IDLE', co['idle'])): kr('L2.E5.' + n, '', val)
    for n, val in (('F_SPP', p['fspp']), ('F_GURU', co['guru']), ('BIAYA_PER_KURSI', co['per_kursi'])): kr(O5 + n, '', val)

bad = [q for q in periksa() if q[2] != 0]; assert not bad, bad
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; ak = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
kp = {r[0] for r in KU}; assert set(pl) == {n for n in kp if not n.startswith('AKUN:')}
ta = {n[5:] for n in kp if n.startswith('AKUN:')}; assert ta <= set(ak)
rin = {r['id']: [d for d in r['dimensi'].split(',') if d != '-'] for r in rd(OUT + '/POS-RINCI.csv')}
assert set(rin) == {r[0] for r in KR}
for id_, idx, t, _ in KR: assert [k.split('=')[0] for k in idx.split('|') if k] == rin[id_]
for id_, dims in rin.items():
    n = len(T)
    for d in dims: n *= len(ANG[d])
    assert sum(r[0] == id_ for r in KR) == n
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({tuple(r[:3]) for r in KR}) == len(KR)
if __name__ == '__main__':
    W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
    for f in ('kunci.csv', 'kunci_rinci.csv'): print(f, len(rd(OUT + '/' + f)), hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest())
    print('akun ditulis', len(ta), 'tidak ditulis', sorted(set(ak) - ta), '| periksa', len(periksa()), 'butir nol semua')
