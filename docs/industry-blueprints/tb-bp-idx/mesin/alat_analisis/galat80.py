"""Jalankan hitung penuh (mode ketat) di 80 paket dengan isian acak benih 1; kumpulkan galat asal dan sirkular statis."""
import sys, os, glob, csv, threading, time
sys.path.insert(0, '/home/claude/mesin')
import hitung as H, uji_neraca_dim as U
from collections import Counter
def main():
    out = []
    for p in sorted(glob.glob('/home/claude/kerja/paket/*')):
        k = os.path.basename(p); t0 = time.time()
        P = H.Paket(p); M, _ = U.bangun_masukan(P, 1); m = H.Mesin(P, M)
        m.jalankan(); stat = m.sirkular_statis()
        n_galat = sum(1 for r in m.hasil if r[3] == 'GALAT')
        asal = {}
        for g in m.galat:
            if g[0] in ('galat', 'sirkular'):
                asal.setdefault((g[0], g[1], g[4][:60]), []).append(g[3])
        for (j, i, ps), per in asal.items():
            out.append([k, j, i, ps, len(per), min(per)])
        for c in stat:
            out.append([k, 'sirkular-statis', ';'.join(c), '', '', ''])
        print(k, len(m.hasil), 'sel GALAT', n_galat, 'asal', len(asal), 'scc', len(stat), f'{time.time()-t0:.1f}s', flush=True)
    with open('/home/claude/mesin/uji_neraca_dim/GALAT80.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['paket', 'jenis', 'id', 'pesan', 'jumlah_sel_periode', 'periode_pertama']); w.writerows(out)
sys.setrecursionlimit(1000000); threading.stack_size(1 << 29)
th = threading.Thread(target=main); th.start(); th.join()
