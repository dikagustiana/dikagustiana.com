"""Uji beda saldo pembuka: semua isian acak dan semua AWAL acak, lalu satu AWAL tertentu diubah.
Perubahan CEK_NERACA antara dua putaran harus nol. Saldo pembuka acak tidak seimbang, jadi yang diuji
hanya bedanya. Hanya sah untuk kunci PENGGERAK yang bukan pos neraca (mis. L1.1.KURS); mengubah AWAL pos neraca
sendiri pasti menggeser cek pembuka.
Pakai: python3 -I beda_awal.py <folder paket> <kunci AWAL, mis. L1.1.KURS> [kunci lain ...]"""
import sys, csv, glob, random
sys.path.insert(0, '/home/claude/alat'); import evaluasi
_M = evaluasi._M
class Ev(evaluasi.Evaluator):
    geser = set(); faktor = 1.0
    def S(self, i, sel): return self.V(i)
    def R(self, key):
        if key.startswith('AWAL_') or key.startswith('SEBELUM_YTD_') or key.startswith('BERIKUT_'):
            random.seed(f'{self.seed}|{key}'); v = random.uniform(1, 100)
            return v * (self.faktor if key in self.geser else 1.0)
        return super().R(key)
d = sys.argv[1]
rows = []
for f in sorted(glob.glob(d + '/registry-*.csv')): rows += list(csv.DictReader(open(f, encoding='utf-8')))
gagal = 0
for kunci in sys.argv[2:]:
    for s in range(3):
        a = Ev(rows); a.geser = {f'AWAL_{_M(kunci)}_'}; a.faktor = 1.0
        b = Ev(rows); b.geser = a.geser; b.faktor = 1.37
        va, vb = a.nilai('L1.15.CEK_NERACA', s), b.nilai('L1.15.CEK_NERACA', s)
        beda = vb - va
        if abs(beda) > 1e-6 * max(1.0, abs(va)): gagal += 1
        print(kunci, s, '%.6g' % beda)
print('HASIL:', gagal, 'gagal')
