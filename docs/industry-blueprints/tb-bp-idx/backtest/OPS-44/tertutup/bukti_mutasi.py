"""Bukti penulis: tiap mutasi di MUTASI.csv dihitung ulang lewat hitung_tangan (bendera yang meniru mutasi), lalu dibandingkan
dengan hitungan dasar pada pos POS-LAPORAN dan POS-RINCI. Mesin hitung tidak dijalankan; mandor tetap menjalankan uji_mutasi_kunci.py."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-44/tertutup')
import hitung_tangan as h
from buat_mutasi import M
D = '/home/claude/backtest/OPS-44/'
PL = {r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))}
PR = {r['id']: r['satuan'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
B = h.hitung()
tangkap = 0
for nama, i, lama, baru, flag in M:
    X = h.hitung({flag})
    nl = nr = 0
    for (k, ix), d in B.items():
        for t, b in d.items():
            x = X[(k, ix)][t]
            if k in PL and abs(float(x - b)) > 1: nl += 1
            if k in PR and abs(float(x - b)) > max(0.5 if PR[k] == 'Rp' else 1e-6, 1e-6 * abs(float(b))): nr += 1
    na = sum(abs(float(X[(k, ix)][t] - b)) > 1 for (k, ix), d in B.items() if k.startswith('AKUN:') for t, b in d.items())
    ok = nl or nr or na; tangkap += bool(ok)
    print(f"{'TERTANGKAP' if ok else 'LOLOS':<11} laporan {nl:>3}  akun {na:>3}  rinci {nr:>3}  {nama}")
print(f'{tangkap} dari {len(M)} mengubah pos kunci')
