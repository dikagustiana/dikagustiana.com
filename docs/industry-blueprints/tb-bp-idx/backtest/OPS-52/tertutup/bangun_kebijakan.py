"""Menyusun ../KEBIJAKAN.md = kepala + A + bagian_BE + F-N + bagian_OP. Bagian A dan F-N: teks OPS-50 sebelum revisi 10, dibekukan di dasar_AFN.md;
K-nn-nya diganti teks ganti_AFN.md, istilahnya disesuaikan. Tanda † otomatis pada K-nn lapis umum yang isinya berbeda dari kerangka penyiap."""
import re
T = '/home/claude/backtest/OPS-52/tertutup/'
def blok(t):
    d = {}
    for m in re.finditer(r'(?ms)^(?:\[SESUAIKAN\] )?\*\*(K-\d+[a-z]?)†? .*?(?=^(?:\[SESUAIKAN\] )?\*\*K-\d|^---$|^## |\Z)', t):
        d[m[1]] = re.sub(r'^\*\*(K-\d+[a-z]?)†', r'**\1', m[0].replace('[SESUAIKAN] ', '')).strip()
    return d
baca = lambda p: open(p, encoding='utf-8').read()
GANTI = [('OPS-50', 'OPS-52'), ('jenis pelanggan', 'jenis klien'), ('lini jasa', 'lini penempatan'), ('gedung laboratorium', 'kantor cabang dan mes'),
         (' (penagihan ulang biaya perjalanan ada di pendapatan bersih, K-16)', ''), ('aset kontrak, uang muka dinas, dan biaya dibayar di muka', 'aset kontrak, dan biaya dibayar di muka')]
ker, gan = blok(baca(T + 'KEBIJAKAN-kerangka-asli.md')), blok(baca(T + 'ganti_AFN.md'))
o = baca(T + 'dasar_AFN.md')
A = o[o.index('## A. '):o.index('## B. ')]; FN = o[o.index('## F. '):o.index('## O. ')]
pakai, ubah = set(), []
def rakit(t):
    for k, isi in blok(t).items():
        asli = re.search(r'(?ms)^\*\*' + k + r'†? .*?(?=^\*\*K-\d|^---$|^## |\Z)', t)[0]
        baru = gan.get(k, isi); pakai.add(k)
        for a, b in GANTI: baru = baru.replace(a, b)
        if re.sub(r'\s+', ' ', baru) != re.sub(r'\s+', ' ', ker[k]):
            baru = baru.replace(f'**{k} ', f'**{k}† ', 1); ubah.append(k)
        assert t.count(asli) == 1, k
        t = t.replace(asli, baru + '\n\n')
    return t
A, FN = rakit(A), rakit(FN)
assert set(gan) <= pakai, set(gan) - pakai
t = baca(T + 'kepala.md') + A + baca(T + 'bagian_BE.md').strip() + '\n\n' + FN + baca(T + 'bagian_OP.md').strip() + '\n'
open(T + '../KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('K lapis umum:', len(pakai), '| bertanda †:', len(ubah), ', '.join(ubah))
