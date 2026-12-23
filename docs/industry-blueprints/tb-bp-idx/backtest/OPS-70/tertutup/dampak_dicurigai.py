"""Dampak rupiah butir 6 kerja/RUMUS-DICURIGAI.md di OPS-70 per bulan, dan pos kunci yang akan berubah. Simulasi lewat hitung_tangan; mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-70/tertutup')
import hitung_tangan as h
D = '/home/claude/backtest/OPS-70/'
PL = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]; PR = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
B = h.hitung(); BT = h.tb(B)
for s in ('SIM6',):
    X = h.hitung({s}); XT = h.tb(X); print('=====', s)
    n = lambda ids: [(i, ix) for (i, ix) in B if i in ids and any(abs(X[(i, ix)][t] - B[(i, ix)][t]) > 1 for t in h.T)]
    sel = lambda ids: sum(abs(X[k][t] - B[k][t]) > 1 for k in B if k[0] in ids for t in h.T)
    ak = sorted({a for (a, t) in BT if abs(XT[(a, t)] - BT[(a, t)]) > 1})
    print('laporan', len(n(PL)), 'pos', sel(PL), 'sel:', [i for i, _ in n(PL)]); print('TB', len(ak), 'akun', sum(abs(XT[q] - BT[q]) > 1 for q in BT), 'sel:', ak); print('rinci', sel(PR), 'sel:', n(PR))
    for i, ix in [('L1.14.PIUTANG', f'c={c}') for c in h.C2] + [(x, '') for x in ('L1.13.PPN_KELUARAN', 'L1.13.SETOR_PPN', 'L1.13.SALDO_PPN', 'L1.14.CKPN_BEBAN', 'L1.15.LABA_BERSIH', 'L1.15.AK_OPERASI', 'L1.15.KAS')]:
        print(f'{i} {ix}'.ljust(60), [f'{float(X[(i, ix)][t] - B[(i, ix)][t]):,.0f}' for t in h.T])
