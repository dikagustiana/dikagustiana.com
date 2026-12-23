"""Menyusun KEBIJAKAN.md PRD-09 dari bag1_A.md (kepala + A), bag2_BE.md, bag3_FN.md, bag4_OP.md.
Kerangka penyiap disimpan di KEBIJAKAN-kerangka-asli.md; bagian lapis umum di bag1/bag3 adalah kerangka itu yang disesuaikan
(nomor bertanda †) mengikuti OPS-78/KEBIJAKAN.md (L1 identik byte demi byte)."""
D = '/home/claude/backtest/PRD-09/'
b = [open(D + 'tertutup/' + f, encoding='utf-8').read().strip('\n') for f in ['bag1_A.md', 'bag2_BE.md', 'bag3_FN.md', 'bag4_OP.md']]
t = b[0] + '\n\n' + b[1] + '\n\n---\n\n' + b[2] + '\n\n---\n\n' + b[3] + '\n'
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('baris', t.count('\n'))
