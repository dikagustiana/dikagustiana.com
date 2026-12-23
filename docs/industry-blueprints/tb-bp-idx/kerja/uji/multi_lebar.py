"""Uji multi-periode isian lebar (penasihat P7): 4 bulan, 12 benih x 2 mode, isian e^-3 sampai e^3.
Lulus bila selisih relatif CEK_NERACA terburuk di bawah 1e-9 dan tidak ada NaN.
Pakai: python3 -I multi_lebar.py <paket> [<paket> ...]"""
import sys, math, random; sys.path.insert(0,'/home/claude/kerja/uji'); import multi_periode as multi
class PerL(multi.Per):
    def R(s, key, perperiode=True):
        k = (s.seed, s.t if perperiode else -1, key)
        return math.exp(random.Random(repr(k)).uniform(-3, 3))
def jalan(d, n, mode, seed):
    rows = multi.muat(d); prev=None; ps=[]
    for t in range(n):
        p = PerL(rows, seed, t, prev, mode); ps.append(p); prev=p
    return ps
for d in sys.argv[1:]:
    multi.KODE.clear(); multi.TAB.clear(); worst=0; ws=None; nan=0
    for mode in 'FA':
        for seed in range(12):
            ps=jalan(d,4,mode,seed)
            for t,p in enumerate(ps):
                v=p.V('L1.15.CEK_NERACA'); a=abs(p.V('L1.15.TOTAL_ASET'))+abs(p.V('L1.15.TOTAL_LIAB'))
                if v!=v: nan+=1; continue
                rel=abs(v)/max(1,a)
                if rel>worst: worst=rel; ws=(mode,seed,t,v,a)
    print(d.split('/')[-1],'rel terburuk %.2e'%worst,'LULUS' if worst<1e-9 and nan==0 else 'GAGAL',ws,'nan',nan)
