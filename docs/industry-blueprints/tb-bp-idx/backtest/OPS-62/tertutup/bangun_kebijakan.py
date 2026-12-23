"""Merakit KEBIJAKAN.md dari bagian_AE.md, bagian_FN.md, bagian_OP.md. Penanda [[K-nn]] diisi paragraf lapis umum dari
potongan_umum.md (salinan paragraf OPS-39 sebelum revisi 10; registry L1 tidak berubah), jadi tidak bergantung pada paket lain."""
import re
B = '/home/claude/backtest/'; T = B + 'OPS-62/tertutup/'
src = open(T + 'potongan_umum.md', encoding='utf-8').read()
def ambil(k):
    m = re.search(r'\*\*' + k + r'†? .*?(?=\n\n\*\*K-|\n\n---|\n---)', src, re.S)
    assert m, k
    assert 'OPS-39' not in m.group(0) and '†' not in m.group(0)[:12], k
    return m.group(0).rstrip()
t = ''.join(open(T + f, encoding='utf-8').read() for f in ('bagian_AE.md', 'bagian_FN.md', 'bagian_OP.md'))
t = re.sub(r'\[\[(K-\d+[a-z]?)\]\]', lambda m: ambil(m.group(1)), t)
assert '[[' not in t
open(B + 'OPS-62/KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print(t.count('\n'), 'baris')
