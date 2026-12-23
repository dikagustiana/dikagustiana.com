"""Pindai nama terlarang; cetak hanya jalur berkas dan jumlah kata kena, tidak pernah katanya."""
import sys, os, re, zipfile
akar, lar = sys.argv[1], sys.argv[2]
LARANG = [l.strip() for l in open(lar, encoding='utf-8') if l.strip() and not l.startswith('#')]
pola = [re.compile(r'(?<![A-Za-z0-9])' + re.escape(w) + r'(?![A-Za-z0-9])', re.I) for w in LARANG]
def kena(t): return sum(1 for p in pola if p.search(t))
n = 0; hasil = []
def periksa(nama, data):
    global n
    n += 1
    a = kena(os.path.basename(nama)); b = kena(data.decode('utf-8', 'ignore'))
    if a or b: hasil.append((nama, a, b))
if os.path.isfile(akar):
    z = zipfile.ZipFile(akar)
    for i in z.infolist():
        if i.is_dir(): continue
        d = z.read(i)
        if i.filename.endswith('.xlsx'):
            import io
            zz = zipfile.ZipFile(io.BytesIO(d)); periksa(i.filename, b'')
            for j in zz.infolist(): periksa(i.filename + '!' + j.filename, zz.read(j))
        else: periksa(i.filename, d)
else:
    lewati = set(sys.argv[3:])
    for d, ds, fs in os.walk(akar):
        ds[:] = [x for x in ds if not x.startswith('.') and x not in lewati and x != '__pycache__']
        for f in fs:
            p = os.path.join(d, f)
            if f.endswith(('.xlsx', '.zip', '.pyc')): continue
            periksa(os.path.relpath(p, akar), open(p, 'rb').read())
for h in sorted(hasil): print('KENA', h[0], 'nama:%d isi:%d' % (h[1], h[2]))
print(f'{n} berkas dipindai; {len(hasil)} kena')
