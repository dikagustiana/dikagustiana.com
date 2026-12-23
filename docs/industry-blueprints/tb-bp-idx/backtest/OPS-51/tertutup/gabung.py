"""Merakit ../KEBIJAKAN.md dari bagian_A.md, bagian_BE.md, bagian_FN.md, bagian_OP.md (digabung apa adanya). Tidak membaca berkas paket lain."""
T = '/home/claude/backtest/OPS-51/'
t = ''.join(open(T + 'tertutup/bagian_' + b + '.md', encoding='utf-8').read() for b in ('A', 'BE', 'FN', 'OP'))
open(T + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t); print(t.count('\n'), 'baris')
