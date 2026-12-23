"""Analisis statis rumus 80 paket: parse, indeks tak terikat, rujukan implisit."""
import sys, csv, glob, os, re, collections
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse, jelajah, GalatParse
C = collections.Counter(); contoh = {}
def catat(k, v):
    C[k] += 1
    contoh.setdefault(k, []).append(v) if len(contoh.get(k, [])) < 4 else None
for pk in sorted(glob.glob('/home/claude/kerja/paket/*')):
    rows = {}
    for f in sorted(glob.glob(pk + '/registry-*.csv')):
        for r in csv.DictReader(open(f, encoding='utf-8')): rows[r['id']] = r
    D = lambda i: [x for x in rows[i]['dimensi'].split(',') if x.strip() and x != '-'] if i in rows else []
    for i, r in rows.items():
        if not r['rumus'].strip(): continue
        try: ast = parse(r['rumus'])
        except GalatParse as e: catat('parse', (pk[-6:], i, str(e)[:100])); continue
        rd = set(D(i))
        def jalan(n, ikat):
            k = n[0]
            if k == 'ref':
                td = D(n[1]); sel = n[2]
                sebut = {a for a, b in sel.item} if sel else set()
                for x in td:
                    if x in sebut: 
                        b = dict(sel.item)[x]
                        if b is None and x not in ikat: catat('sel_tak_terikat', (pk[-6:], i, r['rumus'][:120]))
                    elif x in ikat:
                        if sel: catat('sebagian_implisit', (pk[-6:], i, n[1], sel.teks))
                        else: catat('implisit', (pk[-6:], i, n[1], tuple(td)))
                    else:
                        catat('tak_terikat', (pk[-6:], i, rows[i]['dimensi'], n[1], tuple(td), r['rumus'][:150]))
                for x in sebut - set(td): catat('huruf_lebih', (pk[-6:], i, n[1], sel.teks))
                if sel and sel.saring:
                    a, v = sel.saring
                    catat('saring:' + ('huruf' if re.fullmatch('[a-z]', v) else 'lit'), (pk[-6:], i, sel.teks, tuple(D(a))))
                return
            if k == 'fn' and n[2]:
                for a in n[3]: jalan(a, ikat | {n[2]})
                if n[2] not in ikat and n[1] in ('PRODUK_HILIR', 'SUSUN'): catat('fn_dim_tak_terikat', (pk[-6:], i, n[1]))
                if n[2] in ikat and n[1] not in ('PRODUK_HILIR','SUSUN'): catat('fn_dim_bayang', (pk[-6:], i, n[1], n[2]))
                return
            if k == 'neg': jalan(n[1], ikat)
            elif k == 'bin': jalan(n[2], ikat); jalan(n[3], ikat)
            elif k == 'fn':
                for a in n[3]: jalan(a, ikat)
                if n[1] in ('KOSONG',) and n[3][0][0] != 'ref': catat('kosong_bukan_ref', (pk[-6:], i))
                if n[1] == 'KOSONG' and n[3][0][0] == 'ref': catat('kosong_tipe:' + rows.get(n[3][0][1], {}).get('tipe', '?'), (pk[-6:], i))
            elif k == 'huruf' and n[1] not in ikat: catat('huruf_tak_terikat', (pk[-6:], i, r['rumus'][:100]))
        jalan(ast, rd)
    # masuk_ke
    for i, r in rows.items():
        if r['masuk_ke']:
            m = re.match(r'([^\[]+)(?:\[(.*)\])?$', r['masuk_ke'])
            t = m.group(1); td = D(t); sd = D(i)
            if set(sd) - set(td): catat('masuk_ke_sumber_lebih', (pk[-6:], i, sd, t, td, r['tipe']))
            if r['tipe'] == 'DIMENSI': continue
            from rumus import Sel
            s = Sel(m.group(2)) if m.group(2) else None
            for a, b in (s.item if s else []):
                if a not in td: catat('masuk_ke_huruf_asing', (pk[-6:], i, r['masuk_ke']))
for k, v in sorted(C.items()): print(k, v); [print('    ', x) for x in contoh[k]]
