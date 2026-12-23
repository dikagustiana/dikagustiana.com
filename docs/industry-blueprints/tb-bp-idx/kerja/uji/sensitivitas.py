"""Cari isian yang menggeser CEK_NERACA: setiap isian yang membuat neraca bergeser adalah arus tanpa lawan."""
import sys; sys.path.insert(0, '/home/claude/kerja/uji'); from neraca_skalar import *
def jalan(d, cek='L1.15.CEK_NERACA', seed=0):
    rows = muat(d); ev = Ev(rows)
    base = ev.nilai(cek, seed); kunci = list(ev.rnd.keys()); out = []
    for k in kunci:
        v0 = ev.rnd[k]
        class E2(Ev):
            def R(s, key):
                if key == k: return v0 + 1.0
                return Ev.R(s, key)
        e2 = E2(rows); v = e2.nilai(cek, seed)
        if abs(v - base) > 1e-6: out.append((k, v - base))
    return base, out
if __name__ == '__main__':
    for d in sys.argv[1:]:
        b, o = jalan(d)
        print(d.split('/')[-1], 'CEK=%.4g' % b, 'isian penggeser:', len(o))
        for k, dv in sorted(o, key=lambda x: -abs(x[1]))[:25]: print('   %-70s %.4g' % (k[:70], dv))
