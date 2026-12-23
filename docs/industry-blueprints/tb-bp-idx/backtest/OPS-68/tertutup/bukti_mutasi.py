"""Bukti penulis: tiap mutasi di MUTASI.csv dihitung ulang lewat hitung_tangan (bendera yang meniru mutasi), lalu dibandingkan
dengan hitungan dasar pada pos POS-LAPORAN, akun TB, dan POS-RINCI. Mesin hitung tidak dijalankan; mandor menjalankan uji_mutasi_kunci.py."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-68/tertutup')
import hitung_tangan as h
D = '/home/claude/backtest/OPS-68/'
PL = {r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))}
PR = {r['id']: r['satuan'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
M = [tuple(r.values()) for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8'))]
B = h.hitung(); BT = h.tb(B)
tangkap = 0
for nama, i, lama, baru in M:
    X = h.hitung({nama}); XT = h.tb(X)
    nl = nr = 0
    for (k, ix), d in B.items():
        for t, b in d.items():
            x = X[(k, ix)][t]
            if k in PL and abs(float(x - b)) > 1: nl += 1
            if k in PR and abs(float(x - b)) > max(0.5 if PR[k] == 'Rp' else 1e-6, 1e-6 * abs(float(b))): nr += 1
    nt = sum(1 for q in BT if abs(float(XT[q] - BT[q])) > 1)
    ok = nl or nr or nt; tangkap += bool(ok)
    print(f"{'TERTANGKAP' if ok else 'LOLOS':<11} laporan {nl:>3}  TB {nt:>3}  rinci {nr:>3}  {nama}")
print(f'{tangkap} dari {len(M)} mengubah pos kunci')
