"""Menyusun KEBIJAKAN.md PRD-60 dari bagian-bagian di tertutup/ (A, B-E, F-N, O-P)."""
D = '/home/claude/backtest/PRD-60/'
teks = ''.join(open(D + 'tertutup/' + f, encoding='utf-8').read().rstrip('\n') + '\n\n' for f in ('bagian_A.md', 'bagian_BE.md', 'bagian_FN.md', 'bagian_OP.md'))
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(teks.rstrip('\n') + '\n')
print(teks.count('\n'), 'baris')
