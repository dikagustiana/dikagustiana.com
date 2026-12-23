"""Menyusun KEBIJAKAN.md OPS-33 = bagian_AE.md + bagian_FP.md. Penanda {{K-nn}} diisi paragraf lapis umum yang sama kata demi kata
dari KEBIJAKAN PRD-47 yang sudah diterima (registry-L1.csv kedua paket identik menurut cmp)."""
import re
D = '/home/claude/backtest/OPS-33/'
src = open(D + 'tertutup/BAHAN-KEBIJAKAN-PRD-47-beku.md', encoding='utf-8').read()  # salinan beku KEBIJAKAN PRD-47 sesudah revisi 10
def para(k):
    m = re.search(r'^\*\*' + re.escape(k) + r'†? .*?(?=^\*\*K-|^---|^#)', src, re.S | re.M); assert m, k
    x = m.group(0).strip(); assert 'PRD' not in x and 'plant' not in x and 'kontrak' not in x, (k, x); return x
t = open(D + 'tertutup/bagian_AE.md', encoding='utf-8').read() + open(D + 'tertutup/bagian_FP.md', encoding='utf-8').read()
t = re.sub(r'\{\{(K-\d+)\}\}', lambda m: para(m.group(1)), t)
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t); print(t.count('\n'), 'baris')
