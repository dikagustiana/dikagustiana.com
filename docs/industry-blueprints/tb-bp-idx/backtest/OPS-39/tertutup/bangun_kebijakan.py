"""Merakit KEBIJAKAN.md dari bagian_AE.md, bagian_FN.md, bagian_OP.md. Penanda [[K-nn]] diisi paragraf lapis umum dari
paragraf_umum.md di folder ini (sejak revisi 10; sebelumnya dibaca dari kebijakan OPS-38, isinya sama persis)."""
import re, sys
T = '/home/claude/backtest/OPS-39/tertutup/'
KELUAR = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/OPS-39/KEBIJAKAN.md'
src = open(T + 'paragraf_umum.md', encoding='utf-8').read()
par = {m.group(1): m.group(0).strip() for m in re.finditer(r'^\*\*(K-\d+[a-z]?)†? .*?(?=^\*\*K-\d|\Z)', src, re.S | re.M)}
t = ''.join(open(T + f, encoding='utf-8').read() for f in ('bagian_AE.md', 'bagian_FN.md', 'bagian_OP.md'))
t = re.sub(r'\[\[(K-\d+[a-z]?)\]\]', lambda m: par[m.group(1)], t)
assert '[[' not in t
open(KELUAR, 'w', encoding='utf-8').write(t)
print(t.count('\n'), 'baris')
