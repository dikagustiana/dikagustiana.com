"""Mandor: bandingkan hasil jalan ulang penerimaan kunci (/tmp/terima_semua.txt) dengan catatan di SELISIH.md tiap paket.
Mencetak hanya yang BEDA atau yang catatannya tidak terbaca. Pakai: python3 -I banding_catatan.py [berkas]"""
import re, sys, os
f = sys.argv[1] if len(sys.argv) > 1 else '/tmp/terima_semua.txt'; A = '/home/claude/backtest'
LAMA = {'PRD-03': (201, 201), 'PRD-01': (231, 231), 'OPS-31': (387, 387), 'OPS-40': (291, 294), 'PRD-07': (368, 372), 'OPS-41': (396, 396), 'OPS-46': (396, 396), 'OPS-54': (378, 378), 'OPS-64': (366, 369), 'OPS-67': (423, 423)}
n = beda = 0
for ln in open(f, encoding='utf-8'):
    m = re.match(r'(\S+) md5 kunci (\w+) rinci (\w*) baris (\d+) HASIL: (\d+) cocok, \d+ tidak cocok dari (\d+) pos(?: RINCI: (\d+) cocok, \d+ tidak cocok dari (\d+) sel)?(?: MUTASI \S+ (\d+) tertangkap dari (\d+))?', ln)
    if not m: continue
    n += 1; K, md5, _, _, c, t, rc, rt, mc, mt = m.groups()
    s = open(f'{A}/{K}/SELISIH.md', encoding='utf-8').read() if os.path.exists(f'{A}/{K}/SELISIH.md') else ''
    cat = []
    a = re.search(r'Pos laporan dan akun: (\d+) dari (\d+)', s)
    if a: lap = (int(a.group(1)), int(a.group(2)))
    elif K in LAMA: lap = LAMA[K]
    else: lap = None
    if lap is None: cat.append('catatan pos laporan tidak terbaca')
    elif lap != (int(c), int(t)): cat.append(f'pos laporan kini {c}/{t}, catatan {lap[0]}/{lap[1]}')
    a = re.search(r'Pos rinci: (\d+) dari (\d+)', s)
    if a and rc and (int(a.group(1)), int(a.group(2))) != (int(rc), int(rt)): cat.append(f'rinci kini {rc}/{rt}, catatan {a.group(1)}/{a.group(2)}')
    a = re.search(r'Uji mutasi rumus: (\d+) (?:tertangkap dari|dari) (\d+)', s)
    if a and mc and (int(a.group(1)), int(a.group(2))) != (int(mc), int(mt)): cat.append(f'mutasi kini {mc}/{mt}, catatan {a.group(1)}/{a.group(2)}')
    a = re.search(r'berawalan `?(\w{8})', s)
    if a and a.group(1) != md5: cat.append(f'md5 kunci kini {md5}, catatan {a.group(1)}')
    if rc and rc != rt: cat.append(f'rinci tidak penuh {rc}/{rt}')
    if mc and mc != mt: cat.append(f'mutasi tidak penuh {mc}/{mt}')
    if cat: beda += 1; print(K, '|', '; '.join(cat))
print(f'{n} paket dibaca; {beda} dengan catatan')
