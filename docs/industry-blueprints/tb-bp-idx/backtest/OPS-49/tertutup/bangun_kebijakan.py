"""Merakit ../KEBIJAKAN.md dari bagian_AE.md, bagian_FN.md, bagian_OP.md. Tidak membaca berkas paket lain."""
T = '/home/claude/backtest/OPS-49/tertutup/'
t = ''.join(open(T + f, encoding='utf-8').read() for f in ('bagian_AE.md', 'bagian_FN.md', 'bagian_OP.md'))
assert '[[' not in t
open('/home/claude/backtest/OPS-49/KEBIJAKAN.md', 'w', encoding='utf-8').write(t); print(t.count('\n'), 'baris')
