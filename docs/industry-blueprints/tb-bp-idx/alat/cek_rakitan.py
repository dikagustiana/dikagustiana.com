#!/usr/bin/env python3
"""Pemeriksa rakitan KEBIJAKAN.md untuk semua paket di backtest/.

Pakai:  python3 -I /home/claude/alat/cek_rakitan.py            (semua paket, tabel)
        python3 -I /home/claude/alat/cek_rakitan.py OPS-34 ... (paket tertentu)
        python3 -I /home/claude/alat/cek_rakitan.py --json     (hasil lengkap JSON)
        python3 -I /home/claude/alat/cek_rakitan.py --beda OPS-34  (diff rakitan lawan berkas)
        python3 -I /home/claude/alat/cek_rakitan.py --pembantu     (pembuat bagian di hulu: buat_a, buat_fn, buat_op, buat_bagian)
Keluar 0 bila setiap rakitan sama byte demi byte dan tidak ada bangun_kebijakan.py yang membaca
paket lain; selain itu 1. Perakit bernama lain yang membaca paket lain ditampilkan tetapi tidak menggagalkan.

Tidak menulis apa pun di backtest/: perakit dijalankan di proses terpisah, semua
penulisan berkas ditampung di memori, dan kait audit menolak tulis, hapus, ganti nama,
serta menjalankan program lain. Setiap berkas yang dibaca dicatat.
"""
import sys, os, io, json, re, subprocess, hashlib, difflib
B = '/home/claude/backtest/'
NAMA = ('bangun_kebijakan.py', 'susun_kebijakan.py', 'gabung.py', 'buat_bagian.py')  # yang pertama ditemukan dipakai
PEMBANTU = ('buat_a.py', 'buat_fn.py', 'buat_op.py', 'buat_bagian.py')  # pembuat bagian_*.md di hulu perakit


def perakit(k):
    for n in NAMA:
        if os.path.isfile(B + k + '/tertutup/' + n):
            return B + k + '/tertutup/' + n


def satu(k, nama=None):
    """Dijalankan di proses anak: jalankan perakit paket k, kembalikan jejak dan hasilnya."""
    import builtins
    p = B + k + '/tertutup/' + nama if nama else perakit(k); asli = io.open; tampung = {}; baca = []; larang = []
    sys.dont_write_bytecode = True

    def norm(f):
        return os.path.normpath(os.path.join(os.getcwd(), os.fsdecode(f)))

    def buka(f, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None):
        if isinstance(f, int):
            return asli(f, mode, buffering, encoding, errors, newline, closefd, opener)
        q = norm(f); biner = 'b' in mode
        tulis = any(c in mode for c in 'wax+')
        if not tulis and q not in tampung:
            return asli(f, mode, buffering, encoding, errors, newline, closefd, opener)
        awal = b'' if 'w' in mode else tampung.get(q)
        if awal is None:
            awal = asli(q, 'rb').read() if os.path.exists(q) else b''

        class Raw(io.BytesIO):
            def close(s):
                if not s.closed and tulis:
                    tampung[q] = s.getvalue()
                super().close()
        r = Raw(awal)
        if 'a' in mode:
            r.seek(0, 2)
        return r if biner else io.TextIOWrapper(r, encoding=encoding or 'utf-8', errors=errors, newline=newline)

    TOLAK = ('os.remove', 'os.rename', 'os.rmdir', 'os.mkdir', 'os.truncate', 'os.link', 'os.symlink',
             'os.chmod', 'os.system', 'os.exec', 'os.posix_spawn', 'subprocess.Popen', 'shutil.', 'socket.connect')

    def kait(ev, a):
        if ev == 'open' and isinstance(a[0], (str, bytes)):
            q = norm(a[0]); fl = a[2] if isinstance(a[2], int) else 0
            if fl & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
                larang.append('tulis ' + q); raise PermissionError('tulis ditolak: ' + q)
            if q.startswith('/home/claude/') and q not in baca:
                baca.append(q)
        elif ev.startswith(TOLAK):
            larang.append(ev); raise PermissionError('ditolak: ' + ev)

    kode = asli(p, encoding='utf-8').read()
    galat = None; so = sys.stdout; sys.stdout = io.StringIO()
    os.chdir(os.path.dirname(p)); sys.argv = [p]
    builtins.open = io.open = buka
    sys.addaudithook(kait)
    try:
        exec(compile(kode, p, 'exec'), {'__name__': '__main__', '__file__': p})
    except SystemExit as e:
        if e.code not in (None, 0):
            galat = 'SystemExit: %s' % e.code
    except BaseException as e:
        galat = '%s: %s' % (type(e).__name__, str(e)[:300])
    import gc; gc.collect()
    sys.stdout = so
    tujuan = B + k + '/KEBIJAKAN.md'
    h = tampung.get(tujuan)
    print(json.dumps({'baca': baca, 'tulis': sorted(tampung), 'larang': larang, 'galat': galat,
                      'hasil': None if h is None else h.decode('utf-8', 'surrogateescape'),
                      'sama_semua': {q: os.path.exists(q) and asli(q, 'rb').read() == v for q, v in tampung.items()}}))


def periksa(k):
    r = {'kode': k, 'perakit': None}
    p = perakit(k)
    if not p:
        return r
    r['perakit'] = os.path.basename(p)
    o = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), '--satu', k], capture_output=True, text=True)
    try:
        d = json.loads(o.stdout)
    except ValueError:
        r.update(status='GALAT', galat='proses anak gagal: ' + o.stderr[-300:], luar=[], sendiri=[]); return r
    akar = B + k + '/'
    r['luar'] = [x[len(B):] if x.startswith(B) else x for x in d['baca'] if not x.startswith(akar)]
    r['sendiri'] = [x[len(akar):] for x in d['baca'] if x.startswith(akar) and x != p]
    r['tulis_lain'] = [x for x in d['tulis'] if x != akar + 'KEBIJAKAN.md']
    r['larang'] = d['larang']; r['galat'] = d['galat']
    ada = open(akar + 'KEBIJAKAN.md', 'rb').read()
    if d['galat']:
        r['status'] = 'GALAT'
    elif d['hasil'] is None:
        r['status'] = 'TIDAK MENULIS'
    else:
        h = d['hasil'].encode('utf-8', 'surrogateescape')
        r['status'] = 'sama' if h == ada else 'BEDA'
        if h != ada:
            r['diff'] = list(difflib.unified_diff(ada.decode('utf-8').splitlines(), d['hasil'].splitlines(),
                                                  'KEBIJAKAN.md yang ada', 'hasil rakitan', lineterm='', n=0))
    r['md5_ada'] = hashlib.md5(ada).hexdigest()
    return r


def main():
    a = sys.argv[1:]
    if a[:1] == ['--satu']:
        return satu(*a[1:3])
    kode = [x for x in a if not x.startswith('--')] or sorted(
        d for d in os.listdir(B) if re.fullmatch(r'(OPS|PRD)-\d+', d) and os.path.isfile(B + d + '/KEBIJAKAN.md'))
    if '--pembantu' in a:
        for k in kode:
            for n in PEMBANTU:
                if os.path.isfile(B + k + '/tertutup/' + n):
                    o = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), '--satu', k, n], capture_output=True, text=True)
                    d = json.loads(o.stdout)
                    luar = [x[len(B):] for x in d['baca'] if x.startswith(B) and not x.startswith(B + k + '/')]
                    beda = [x[len(B):] for x, y in d['sama_semua'].items() if not y]
                    print(k, '|', n, '| paket lain:', ', '.join(luar) or 'tidak', '|', d['galat'] or ('BEDA: ' + ', '.join(beda) if beda else 'sama'))
        return
    R = [periksa(k) for k in kode]
    if '--json' in a:
        print(json.dumps(R, ensure_ascii=False, indent=1))
    else:
        for r in R:
            if not r['perakit']:
                print(r['kode'], '| tidak ada perakit'); continue
            print(r['kode'], '|', r['perakit'], '|', r['status'], '| paket lain:', ', '.join(r['luar']) or 'tidak',
                  '|', r['galat'] or '', ('%d baris diff' % len(r['diff'])) if r.get('diff') else '')
            if '--beda' in a:
                print('\n'.join(r.get('diff', [])))
        P = [r for r in R if r['perakit']]
        print('RINGKAS: %d paket, %d punya perakit, %d sama, %d tidak sama atau galat, %d membaca paket lain' % (
            len(R), len(P), sum(r['status'] == 'sama' for r in P), sum(r['status'] != 'sama' for r in P),
            sum(bool(r['luar']) for r in P)))
    sys.exit(any(r['perakit'] and (r['status'] != 'sama' or (r['luar'] and r['perakit'] == NAMA[0])) for r in R))


main()
