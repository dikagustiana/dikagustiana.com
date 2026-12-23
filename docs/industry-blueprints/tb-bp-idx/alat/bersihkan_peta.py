"""Hapus potongan benchmark dan kode emiten dari kolom sumber PETA. Pakai: python3 -I bersihkan_peta.py <folder peta>"""
import csv, glob, os, re, sys
SEG = re.compile(r'\s*(\||\n)?\s*[^|\n]*benchmark[^|\n]*', re.I)
LAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'larangan.txt')
TICK = re.compile(r'(?<![A-Za-z0-9])(' + '|'.join(re.escape(l.strip()) for l in open(LAR, encoding='utf-8') if l.strip() and not l.startswith('#')) + r')(?![A-Za-z0-9])')
n = 0
for f in glob.glob(os.path.join(sys.argv[1], 'PETA-*.csv')):
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
    for r in rows:
        for k in kol:
            v = r[k] or ''
            if k in ('baris_bp', 'status', 'langkah', 'sub_industri'): continue
            w = SEG.sub('', v); w = TICK.sub('[emiten]', w)
            if w != v: r[k] = w; n += 1
    w = csv.DictWriter(open(f, 'w', newline='', encoding='utf-8'), fieldnames=kol); w.writeheader(); w.writerows(rows)
print('sel dibersihkan:', n)
