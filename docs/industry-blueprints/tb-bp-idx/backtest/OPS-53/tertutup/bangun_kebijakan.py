"""Menyusun ../KEBIJAKAN.md = kepala + bagian_A + bagian_BE + bagian_FN + bagian_OP. bagian_A dan bagian_FN adalah SALINAN teks OPS-50
(registry L1, L2-IF, L2-E8 identik) yang sudah disesuaikan ke masukan OPS-53; berkas paket lain tidak dibaca saat skrip dijalankan.
Tanda † otomatis pada K-nn lapis umum yang isinya berbeda dari kerangka penyiap."""
import re
T = '/home/claude/backtest/OPS-53/tertutup/'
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
t = baca('kepala.md') + A.strip() + '\n\n' + baca('bagian_BE.md').strip() + '\n\n' + FN.strip() + '\n\n' + baca('bagian_OP.md').strip() + '\n'
open(T + '../KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('K lapis umum:', len(semua), '| bertanda †:', len(ubah), ', '.join(ubah), '| tetap:', [k for k in semua if k not in ubah])
