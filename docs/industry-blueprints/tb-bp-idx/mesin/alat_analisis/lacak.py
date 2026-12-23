"""Lacak satu sel: python3 -I lacak.py <KODE> <id> [t] — memakai masukan acak uji_neraca_dim benih 1."""
import sys, os, threading
sys.path.insert(0, '/home/claude/mesin')
import hitung as H, uji_neraca_dim as U
from rumus import jelajah
def main():
    kode, rid = sys.argv[1], sys.argv[2]; t = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    P = H.Paket('/home/claude/kerja/paket/' + kode); M, _ = U.bangun_masukan(P, 1)
    m = H.Mesin(P, M)
    def tampil(i, depth=0, seen=set()):
        if i in seen or depth > 3: return
        seen.add(i)
        print('  ' * depth + i, P.dims[i], P.rows[i]['tipe'], P.rows[i]['rumus'][:200])
        for idx in m.sel_semua(i)[:6]:
            try: v = m.nilai(i, idx, t)
            except H.Bergantung: v = 'GALAT'
            print('  ' * depth + '   ', idx, H.fmt(v) if v != 'GALAT' else v, 'pengisi=' + str(m.pengisi(i, idx, t)) if P.rows[i]['tipe'] in ('ASUMSI','AKTUAL') else '')
        if i in P.ast:
            for n in jelajah(P.ast[i]):
                if n[0] == 'ref' and n[1] in P.rows: tampil(n[1], depth + 1, seen)
    tampil(rid)
sys.setrecursionlimit(100000); threading.stack_size(1 << 28)
th = threading.Thread(target=main); th.start(); th.join()
