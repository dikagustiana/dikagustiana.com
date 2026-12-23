"""Pemeriksa spec flowchart fase 5 (format spec56, jumlah minimum, rujukan langkah, nomor standar, nama terlarang).
Pakai: python3 -I cek_spec.py <spec.json> [<spec.json> ...]"""
import json, os, re, sys
LAR_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'larangan.txt')
LAR = [l.strip() for l in open(LAR_F, encoding='utf-8') if l.strip() and not l.startswith('#')]
LAMA = {'PSAK 72', 'PSAK 73', 'PSAK 71', 'PSAK 16', 'PSAK 57', 'PSAK 64', 'PSAK 19', 'PSAK 14', 'PSAK 69', 'PSAK 53',
        'PSAK 65', 'PSAK 15', 'PSAK 66', 'PSAK 61', 'PSAK 26', 'PSAK 48', 'PSAK 13', 'PSAK 46', 'PSAK 24', 'PSAK 10',
        'ISAK 16'}
TOP = ['slug', 'file_code', 'title', 'summary', 'connections', 'pages', 'ue_tree', 'fsli_map']
SUM = ['ringkasan', 'batas', 'varian', 'sumber', 'cara_baca']
PG = ['pid', 'name', 'tujuan', 'start', 'end', 'steps']
ST = ['n', 'lane', 'actor', 'text', 'data']
ND = ['label', 'formula', 'i']
total = 0
for p in sys.argv[1:]:
    err = []
    def G(m): err.append(m)
    try:
        d = json.load(open(p, encoding='utf-8'))
    except Exception as e:
        print(f'{p}: GAGAL JSON tidak valid: {e}'); total += 1; continue
    for k in TOP:
        if k not in d: G(f'kunci tingkat atas hilang: {k}')
    fc = d.get('file_code', '')
    if os.path.basename(p) != fc + '.json': G(f'nama berkas tidak sama dengan file_code ({fc})')
    awal = 'PR-E' if fc.startswith('PRD') else 'OP-E'
    for k in SUM:
        if not str((d.get('summary') or {}).get(k) or '').strip(): G(f'summary.{k} kosong')
    pages = d.get('pages') or []
    if not 6 <= len(pages) <= 8: G(f'jumlah halaman {len(pages)} (harus 6–8)')
    langkah = set()
    for pg in pages:
        for k in PG:
            if k not in pg: G(f'halaman {pg.get("pid")}: kunci {k} hilang')
        if pg.get('_t') != 'P': G(f'halaman {pg.get("pid")}: _t bukan "P"')
        if not re.fullmatch(awal + r'\d+', str(pg.get('pid'))): G(f'pid {pg.get("pid")} harus berawalan {awal}')
        sts = pg.get('steps') or []
        if not 5 <= len(sts) <= 7: G(f'halaman {pg.get("pid")}: {len(sts)} langkah (harus 5–7)')
        for s in sts:
            wajib = {'S': ST, 'A': ['n', 'lane', 'text', 'data'], 'D': ['n', 'lane', 'q', 'yes', 'no']}.get(s.get('_t'))
            if wajib is None: G(f'{pg.get("pid")}.{s.get("n")}: _t harus S, A, atau D')
            for k in wajib or []:
                if k not in s: G(f'{pg.get("pid")}.{s.get("n")}: kunci {k} hilang')
            if s.get('_t') == 'D':
                nn = {x.get('n') for x in sts}
                for k in ('yes', 'no'):
                    if s.get(k) not in nn and s.get(k) is not None: G(f'{pg.get("pid")}.{s.get("n")}: cabang {k} ke langkah {s.get(k)} yang tidak ada')
            langkah.add(f'{pg.get("pid")}.{s.get("n")}')
    def cek_ref(teks, asal):
        for t in re.findall(r'(?:PR|OP)-E\d+\.\d+', teks or ''):
            if t not in langkah: G(f'{asal}: rujukan langkah {t} tidak ada')
    ue = d.get('ue_tree') or {}
    nodes = ue.get('nodes') or []
    if len(nodes) < 12: G(f'ue_tree hanya {len(nodes)} simpul (minimal 12)')
    ids = {n.get('id') or n.get('i') for n in nodes}
    akar = [n for n in nodes if n.get('parent') in (None, '')]
    def nid(n): return n.get('id') or n.get('i')
    if len(akar) != 1: G(f'ue_tree harus punya tepat satu akar (ada {len(akar)})')
    for n in nodes:
        for k in ND:
            if k not in n: G(f'simpul {nid(n)}: kunci {k} hilang')
        if n.get('_t') != 'N': G(f'simpul {nid(n)}: _t bukan "N"')
        if n.get('parent') == '': G(f'simpul {nid(n)}: parent string kosong (harus null)')
        if n.get('parent') not in (None, '') and n.get('parent') not in ids: G(f'simpul {nid(n)}: induk {n.get("parent")} tidak ada')
        if n.get('steps') is not None and not isinstance(n.get('steps'), str): G(f'simpul {nid(n)}: steps harus string atau null')
        cek_ref(n.get('steps') if isinstance(n.get('steps'), str) else '', f'simpul {nid(n)}')
    for a in akar:
        if 'laba kotor' not in str(a.get('fsli') or '').lower(): G(f'akar {nid(a)}: fsli harus "Laba kotor"')
    fm = d.get('fsli_map') or {}
    rows = fm.get('rows') or []
    if len(rows) < 10: G(f'fsli_map.rows hanya {len(rows)} (minimal 10)')
    for k, r in enumerate(rows, 1):
        for c in ['fsli', 'lk', 'steps', 'driver', 'var']:
            if c not in r: G(f'fsli_map F{k}: kolom {c} hilang')
        if r.get('lk') not in ('P&L', 'BS'): G(f'fsli_map F{k}: lk "{r.get("lk")}" (harus P&L atau BS)')
        if ';' in str(r.get('fsli') or ''): G(f'fsli_map F{k}: satu baris memuat lebih dari satu pos')
        cek_ref(str(r.get('steps') or ''), f'fsli_map F{k}')
    tie = fm.get('tie') or []
    if len(tie) < 3: G(f'fsli_map.tie hanya {len(tie)} (minimal 3)')
    for k, t in enumerate(tie, 1):
        for c in ['cek', 'model', 'lapor', 'selisih', 'status']:
            if c not in t: G(f'tie T{k}: kolom {c} hilang')
    # langkah ber-fsli wajib ada di fsli_map
    dirujuk = set(re.findall(r'(?:PR|OP)-E\d+\.\d+', ' '.join(str(r.get('steps') or '') for r in rows)))
    for pg in pages:
        for s in pg.get('steps') or []:
            ref = f'{pg.get("pid")}.{s.get("n")}'
            if str(s.get('fsli') or '').strip() and ref not in dirujuk: G(f'{ref}: langkah ber-fsli tidak dirujuk fsli_map')
    teks = json.dumps(d, ensure_ascii=False)
    for w in LAR:
        if re.search(r'(?<![A-Za-z0-9])' + re.escape(w) + r'(?![A-Za-z0-9])', teks, re.I): G(f'nama terlarang: {w}')
    for w in LAMA:
        if re.search(re.escape(w) + r'(?!\d)', teks): G(f'nomor standar lama: {w}')
    for e in err: print(f'{os.path.basename(p)}: GAGAL {e}')
    print(f'{os.path.basename(p)}: {len(err)} gagal')
    total += len(err)
sys.exit(1 if total else 0)
