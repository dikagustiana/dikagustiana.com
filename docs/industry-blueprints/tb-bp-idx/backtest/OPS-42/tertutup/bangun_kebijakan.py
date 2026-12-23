"""Gabung bagian/*.md menjadi KEBIJAKAN.md; [[K-nn]] diisi paragraf lapis umum dari paragraf_umum.md di folder ini
(sejak revisi 10; sebelumnya dibaca dari kebijakan OPS-35 dengan penggantian kecil, isinya sama persis)."""
import re, glob, sys
D = '/home/claude/backtest/OPS-42/'
KELUAR = sys.argv[1] if len(sys.argv) > 1 else D + 'KEBIJAKAN.md'
src = open(D + 'tertutup/paragraf_umum.md', encoding='utf-8').read()
par = {m.group(1): m.group(0).strip() for m in re.finditer(r'^\*\*(K-\d+[a-z]?)†? .*?(?=^\*\*K-\d|\Z)', src, re.S | re.M)}
t = ''.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(D + 'tertutup/bagian/*.md')))
t = re.sub(r'\[\[(K-\d+[a-z]?)\]\]', lambda m: par[m.group(1)], t)
open(KELUAR, 'w', encoding='utf-8').write(t)
print('baris', t.count('\n'), 'sisa', re.findall(r'\[\[|SESUAIKAN', t))
