"""Menyusun KEBIJAKAN.md OPS-44 = bagian_A.md + bagian_BE.md + F..N + bagian_OP.md.
F..N: naskah lapis umum PRD-47 dari salinan beku sebelum revisi 10, sumber-umum-PRD-47-beku.md (registry L1 identik, sudah lulus) dibaca per butir K-nn; butir yang menyebut engine diganti dari ganti_FN.md."""
import re, sys
B = '/home/claude/backtest/'; D = B + 'OPS-44/tertutup/'
def baca(p): return open(p, encoding='utf-8').read()
s = baca(D + 'sumber-umum-PRD-47-beku.md'); fn = s[s.index('## F. Beban penjualan'):s.index('## O. Pos rincian')]
PEC = re.compile(r'(?m)^(?=\*\*K-\d+[a-z]?†? |## [F-N]\. |---$)')
def potong(t): return [x for x in PEC.split(t) if x.strip()]
def kode(b): m = re.match(r'\*\*(K-\d+[a-z]?)†? ', b); return m.group(1) if m else None
G = {kode(b): b.rstrip('\n') + '\n\n' for b in potong(baca(D + "ganti_FN.md")) if kode(b)}
out, pakai = [], set()
for b in potong(fn):
    k = kode(b)
    if k in G: out.append(G[k]); pakai.add(k)
    else:
        assert not (k and re.search(r'PRD-47|plant|precast|elemen|crane', b)), b[:300]
        out.append(b)
assert pakai == set(G), set(G) - pakai
hasil = baca(D + 'bagian_A.md') + baca(D + 'bagian_BE.md') + ''.join(out) + baca(D + 'bagian_OP.md')
open(sys.argv[1] if len(sys.argv) > 1 else B + 'OPS-44/KEBIJAKAN.md', 'w', encoding='utf-8').write(hasil)  # argumen: berkas keluaran lain untuk uji
print(hasil.count('\n'), 'baris; butir F-N dari naskah umum:', sorted(k for k in map(kode, potong(fn)) if k and k not in G))
