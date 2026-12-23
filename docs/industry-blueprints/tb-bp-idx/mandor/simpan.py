"""Zip titik simpan. Pakai: python3 -I simpan.py <nomor>"""
import os, sys, zipfile
A = '/home/claude'; out = f'{A}/keluar/LANJUTAN-FASE7-KERJA-{sys.argv[1]}.zip'
def jalan():
    for d, ds, fs in os.walk(A):
        ds[:] = [x for x in ds if not x.startswith('.') and x not in ('__pycache__', 'fase7', 'keluar') and not x.startswith('keluaran')]
        for f in fs:
            n = os.path.relpath(os.path.join(d, f), A)
            if f.startswith('.') or n.endswith(('.zip', '.pyc')) or (n.startswith('model/') and n.endswith('.xlsx')): continue
            yield n
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(jalan()):
        try: z.write(os.path.join(A, n), n)
        except FileNotFoundError: pass
print(out, os.path.getsize(out) // 1000000, 'MB')
