"""Susun zip rilis dan zip titik simpan. Pakai: python3 -I rilis.py <zip asal> <folder keluar>"""
import sys, os, re, zipfile
asal, keluar = sys.argv[1], sys.argv[2]
A = '/home/claude'; os.makedirs(keluar, exist_ok=True)
nama = [n for n in zipfile.ZipFile(asal).namelist() if not n.endswith('/')]
def buang_umum(n):
    b = n.split('/')
    return b[0].startswith('.') or '__pycache__' in b or n.endswith(('.zip', '.pyc')) or (b[0] == 'model' and n.endswith('.xlsx'))
SENS = {'kerja/spec56.json', 'kerja/spec-induk.json', 'alat/scan.json', 'alat/larangan.txt'}
def buang_rilis(n):
    b = n.split('/')
    return (n in SENS or b[0].startswith('kerja_') or n in ('SERAH-TERIMA.md', 'BACA-LANJUTAN.md')
            or (b[0] == 'backtest' and len(b) > 2 and (b[2].startswith('keluaran') or b[2] == 'paket-lama')))
# titik simpan: semua berkas proyek di disk sekarang (termasuk yang baru), tanpa keluaran dan xlsx
def jalan():
    for d, ds, fs in os.walk(A):
        ds[:] = [x for x in ds if not x.startswith('.') and x not in ('__pycache__', 'fase7', 'keluar') and not x.startswith('keluaran')]
        for f in fs:
            n = os.path.relpath(os.path.join(d, f), A)
            if not buang_umum(n): yield n
simpan = sorted(jalan())
with zipfile.ZipFile(keluar + '/LANJUTAN-FASE7-KERJA-5.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in simpan: z.write(os.path.join(A, n), n)
# rilis: hanya jalur yang ada di zip asal, isi dari disk
rilis = sorted(n for n in nama if not buang_umum(n) and not buang_rilis(n) and os.path.exists(os.path.join(A, n)))
def kode(f):
    m = re.fullmatch(r'([op])(\d\d)x\.xlsx', f)
    if m: return ('OPS-' if m.group(1) == 'o' else 'PRD-') + m.group(2) + '.xlsx'
    return {'m3x.xlsx': 'PRD-03.xlsx', 'm12x.xlsx': 'PRD-03-12bulan.xlsx'}[f]
wb = sorted(f for f in os.listdir(A + '/model') if f.endswith('.xlsx'))
with zipfile.ZipFile(keluar + '/RILIS-TB-BP-IDX-FASE7.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in rilis: z.write(os.path.join(A, n), n)
    for f in wb: z.write(A + '/model/' + f, 'workbook/' + kode(f))
    z.write(A + '/mandor/BACA-RILIS.md', 'BACA-RILIS.md'); z.write(A + '/mandor/STATUS-TB-BP-56.md', 'STATUS.md')
print('titik simpan', len(simpan), 'berkas; rilis', len(rilis) + len(wb) + 2, 'berkas;', len(wb), 'workbook')
