# Menulis kunci.csv dan kunci_rinci.csv OPS-79 dari hitung.py, lalu memeriksa id dan indeks.
import csv, hashlib, sys
sys.path.insert(0, '/home/claude/skenario_ops79/kunci'); sys.dont_write_bytecode = True
from hitung import *

def W(p, kol, baris):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kol); w.writerows(baris)
def d6(v):
    n = rnd(F(v) * 10**6); s = '-' if n < 0 else ''; n = abs(n); return f'{s}{n // 10**6}.{n % 10**6:06d}'

def pos_laporan(t):
    x = R[t]
    return {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pphk'], 'L1.13.PAJAK_TANGGUHAN': x['btang'], 'L1.13.UTANG_PPH': x['pph'], 'L1.13.PPH_FINAL': 0,
        'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dnb'], 'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'],
        'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['ocib'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['ocib'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'],
        'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['lk_'], 'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'],
        'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['ocib'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'],
        'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['net']}

def rincian(t):
    e, s, c5, c6, x = E5[t], E6[t], CO5[t], CO6[t], R[t]; k = lambda d: {(a_,): v for a_, v in d.items()}; s0 = lambda v: {(): v}
    return {
        'L3.OPS79.TIKET_DIMUKA_NETO': k(e['terima']), 'L3.OPS79.BEBAN_PENJUALAN_KANAL': k(e['bjk']), 'L3.OPS79.PENYISIHAN_KEMBALI': s0(e['sisih']),
        'L2.E5.KAP_BULAN': k(e['kap']), 'L2.E5.TERJUAL': e['jual'], 'L2.E5.OKUPANSI_TOTAL': s0(e['okup']), 'L2.E5.PDPT_NETO': e['neto'], 'L2.E5.PDPT_LAYANAN': e['nont'],
        'L2.E5.PDPT_NETO_KANAL': k(e['neto_c']), 'L2.E5.SALDO_MUKA': k(e['muka']), 'L2.E5.SALDO_PUNGUT': k(e['pungut']), 'L2.E5.ASET_KONTRAK': k(e['ak']),
        'L2.E5.SALDO_PIUT_KOMP': {(o,): e['pkomp'] if o == 'kompensasi layanan publik' else F(0) for o in KO},
        'L2.E5.SALDO_PROVISI': {(o,): e['prov'] if o == 'kondisi pengembalian armada' else F(0) for o in KO},
        'L2.E5.SALDO_BAHAN': {(MK,): BH[t][MK]['ev']}, 'L2.E5.ENERGI_T': k(c5['energi']), 'L2.E5.UPAH_T': k(c5['upah']), 'L2.E5.OVH_GERAK': k(c5['gerak_o']),
        'L2.E5.OVH_T': k(c5['ovh']), 'L2.E5.IDLE': s0(c5['idle']), 'L2.E5.HPP_T': k(c5['hpp_t']), 'L2.E5.HPP_Q': k(c5['hpp_q']),
        'L2.E6.UNIT_HARI_SIAP': k(s['uhs']), 'L2.E6.JARAK_TOTAL': k(s['km']), 'L2.E6.BELI_UNIT': {(m,): BH[t][m]['beli'] for m in M6},
        'L2.E6.HARGA_RATA': {(m,): BH[t][m]['avg'] for m in M6}, 'L2.E6.BEBAN_BBM': k(c6['bbm']), 'L2.E6.BEBAN_SERVIS': k(s['servis']), 'L2.E6.BEBAN_RUTE': k(s['rute']),
        'L2.E6.UTIL_ARMADA': s0(s['util']), 'L2.E6.UPAH_VARIABEL': s0(s['premi']), 'L2.E6.UPAH_ARMADA': k(c6['upah']),
        'L2.E6.DOCKING_SALDO': {(v,): DK[t][v]['akhir'] for v in VK}, 'L2.E6.ASET_UNIT_SALDO': {(v,): KP[t][v]['akhir'] for v in VK}, 'L2.E6.PENY_UNIT': {(v,): KP[t][v]['peny'] for v in VK},
        'L2.E6.OVH_ARMADA': k(c6['ovh']), 'L2.E6.IDLE': s0(c6['idle']), 'L2.E6.HPP': k(c6['hpp_v']),
        'L3.OPS79.LABA_KOTOR_PER_PERJALANAN': s0(x['lk_trip']), 'L3.OPS79.PERAWATAN_PER_PERJALANAN': s0(x['rawat_trip'])}

if __name__ == '__main__':
    PL = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; PR = rd(OUT + '/POS-RINCI.csv'); AT = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
    bad = [z for z in periksa() if z[2] != 0]; assert not bad, bad
    KU, KR = [], []
    for t in T:
        pl = pos_laporan(t); assert set(pl) == set(PL), set(pl) ^ set(PL)
        KU += [[n, t, rnd(pl[n])] for n in PL]
        assert set(AK[t]) <= set(AT), set(AK[t]) - set(AT)
        KU += [['AKUN:' + n, t, rnd(AK[t][n])] for n in AT if n in AK[t]]
        ri = rincian(t); assert set(ri) == {r['id'] for r in PR}, set(ri) ^ {r['id'] for r in PR}
        for r in PR:
            dm = [d for d in r['dimensi'].split(',') if d not in ('', '-')]; ling = r['id'].split('.')[1] if r['id'].startswith('L2') else 'E5'
            for ix_, v in ri[r['id']].items():
                assert len(ix_) == len(dm) and all(ix_[n] in ANG[(ling, d)] for n, d in enumerate(dm)), (r['id'], ix_)
                KR.append([r['id'], '|'.join(f'{d}={a_}' for d, a_ in zip(dm, ix_)), t, d6(v)])
            n = 1
            for d in dm: n *= len(ANG[(ling, d)])
            assert n == len(ri[r['id']]), r['id']
    W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
    md5 = lambda f: hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest()
    print('kunci.csv', len(KU), 'baris', md5('kunci.csv')); print('kunci_rinci.csv', len(KR), 'baris', md5('kunci_rinci.csv'))
    print('akun ditulis', len(AK[T[0]]), 'dari', len(AT), '; tidak ditulis:', [n for n in AT if n not in AK[T[0]]])
    print('identitas', len(periksa()), 'butir, semua nol')
