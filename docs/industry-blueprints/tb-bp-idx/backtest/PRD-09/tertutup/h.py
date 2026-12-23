"""Lihat nilai mesin lama (/tmp/p09, identik dengan registry 20 Des untuk PRD-09) per id. Pakai: python3 h.py POLA [POLA...]"""
import csv, sys, re
H = list(csv.DictReader(open('/tmp/p09/hasil.csv', encoding='utf-8')))
for pat in sys.argv[1:]:
    for r in H:
        if re.fullmatch(pat, r['id']):
            try: v = f"{float(r['nilai']):,.4f}"
            except ValueError: v = r['nilai']
            print(r['id'], r['indeks'], r['periode'], v)
