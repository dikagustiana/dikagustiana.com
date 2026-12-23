"""Uji REKAAN skalar: bulan pertama dari nol (AWAL = 0), satu anggota per dimensi, isian acak.
Neraca harus seimbang (L1.15.CEK_NERACA = 0) bila semua arus punya lawan."""
import sys, csv, glob, math
sys.path.insert(0, '/home/claude/alat'); import evaluasi
class Ev(evaluasi.Evaluator):
    def S(self, i, sel):  # satu anggota per dimensi: selektor tidak mengubah nilai
        return self.V(i)
    def R(self, key):
        if key.startswith('AWAL_') or key.startswith('SEBELUM_YTD_') or key.startswith('BERIKUT_'): return 0.0
        return super().R(key)
def muat(d):
    rows = []
    for f in sorted(glob.glob(d + '/registry-*.csv')): rows += list(csv.DictReader(open(f, encoding='utf-8')))
    return rows
if __name__ == '__main__':
    for d in sys.argv[1:]:
        rows = muat(d); ev = Ev(rows); hasil = []
        for s in range(3):
            v = ev.nilai('L1.15.CEK_NERACA', s); hasil.append(v)
        print(d.split('/')[-1], ['%.4g' % x for x in hasil])
