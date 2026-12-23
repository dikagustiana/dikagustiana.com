"""Dampak butir RUMUS-DICURIGAI.md yang masih terbuka sesudah revisi 10, menurut hitung tangan (andaian, rumus TIDAK diubah). Butir 1, 2, 3 sudah
diperbaiki di registry. CURIGA5: amortisasi saldo pembuka aset pengembangan (kosong di paket ini). CURIGA6: pengurang promo dikurangkan dari dasar PPN keluaran."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-68/tertutup')
import hitung_tangan as h
D = '/home/claude/backtest/OPS-68/'
PL = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]; PR = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
B = h.hitung(); BT = h.tb(B)
for f in ('CURIGA5', 'CURIGA6'):
    X = h.hitung({f}); XT = h.tb(X); n = 0; print('==', f)
    for (k, ix), d in X.items():
        if k in PL + PR + ['L1.14.PIUTANG']:
            z = [round(float(d[t] - B[(k, ix)][t]), 2) for t in h.T]
            if any(abs(y) > 1 for y in z):
                if k in PL + PR: n += sum(abs(y) > 1 for y in z)
                print(k, ix, z)
    for ak in sorted({a for a, _ in XT}):
        z = [round(float(XT[(ak, t)] - BT[(ak, t)]), 2) for t in h.T]
        if any(abs(y) > 1 for y in z): n += sum(abs(y) > 1 for y in z); print('AKUN:' + ak, z)
    print('sel kunci berubah:', n, '| neraca:', [float(X[('L1.15.TOTAL_ASET', '')][t] - X[('L1.15.TOTAL_LIAB', '')][t] - X[('L1.15.EKUITAS', '')][t]) for t in h.T])
