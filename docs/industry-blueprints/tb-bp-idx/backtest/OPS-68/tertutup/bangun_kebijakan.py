"""Menyusun ../KEBIJAKAN.md = kepala + bagian_A + bagian_BE + bagian_FN + bagian_OP. bagian_FN berasal dari teks OPS-53 (registry L1 identik)
yang sudah disesuaikan ke masukan OPS-68; berkas paket lain tidak dibaca saat skrip dijalankan. Tanda † otomatis pada K-nn lapis umum
yang isinya berbeda dari kerangka penyiap."""
import re
T = '/home/claude/backtest/OPS-68/tertutup/'
baca = lambda p: open(T + p, encoding='utf-8').read()
POLA = r'(?ms)^(?:\[SESUAIKAN\] )?\*\*(K-\d+[a-z]?) .*?(?=^(?:\[SESUAIKAN\] )?\*\*K-\d|^---$|^## |\Z)'
rapi = lambda t: re.sub(r'\s+', ' ', t.replace('[SESUAIKAN] ', '')).strip()
ker = {m[1]: rapi(m[0]) for m in re.finditer(POLA, baca('KEBIJAKAN-kerangka-asli.md'))}
semua, ubah = [], []
def tanda(m):
    semua.append(m[1])
    if rapi(m[0]) == ker.get(m[1]): return m[0]
    ubah.append(m[1]); return m[0].replace(f'**{m[1]} ', f'**{m[1]}† ', 1)
A, FN = (re.sub(POLA, tanda, baca(x)) for x in ('bagian_A.md', 'bagian_FN.md'))
t = '\n\n'.join(x.strip() for x in (baca('kepala.md'), A, baca('bagian_BE.md'), FN, baca('bagian_OP.md'))) + '\n'
open(T + '../KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('K lapis umum:', len(semua), '| bertanda †:', len(ubah), ', '.join(ubah), '| tetap:', [k for k in semua if k not in ubah])
