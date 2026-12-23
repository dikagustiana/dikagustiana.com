"""Bandingkan KUNCI hitung tangan dengan hasil mesin hitung.
Pakai: python3 -I bandingkan.py <folder paket back test>   (berisi kunci.csv dan keluaran/hasil.csv, keluaran/tb_akhir.csv)
Pos `L1.xx.YY` dicocokkan ke baris hasil.csv berindeks kosong; pos `AKUN:<kunci>` ke tb_akhir.csv.
Lulus bila |selisih| <= 1 rupiah. Keluaran: tabel selisih di layar dan banding.csv."""
import csv, os, sys
from decimal import Decimal, InvalidOperation
D = sys.argv[1]
OUT = os.path.join(D, 'keluaran')
def dec(x):
    try: return Decimal(str(x).strip())
    except (InvalidOperation, ValueError): return None
hasil = {}
for r in csv.DictReader(open(os.path.join(OUT, 'hasil.csv'), encoding='utf-8')):
    if not r['indeks']: hasil[(r['id'], r['periode'])] = r['nilai']
tb = {}
p = os.path.join(OUT, 'tb_akhir.csv')
if os.path.exists(p):
    for r in csv.DictReader(open(p, encoding='utf-8')): tb[('AKUN:' + r['akun'], r['periode'])] = r['nilai']
baris, gagal = [], 0
for r in csv.DictReader(open(os.path.join(D, 'kunci.csv'), encoding='utf-8')):
    k = (r['pos'], r['periode'])
    model = tb.get(k) if r['pos'].startswith('AKUN:') else hasil.get(k)
    a, b = dec(r['nilai']), dec(model) if model is not None else None
    if b is None: status, sel = 'TIDAK ADA DI MODEL', ''
    elif a is None: status, sel = 'KUNCI BUKAN ANGKA', ''
    else:
        sel = b - a
        status = 'OK' if abs(sel) <= 1 else 'SELISIH'
    if status != 'OK': gagal += 1
    baris.append(dict(pos=r['pos'], periode=r['periode'], kunci=r['nilai'], model=model if model is not None else '', selisih=str(sel), status=status))
w = csv.DictWriter(open(os.path.join(D, 'banding.csv'), 'w', newline='', encoding='utf-8'), fieldnames=list(baris[0]) if baris else ['pos'])
w.writeheader(); w.writerows(baris)
for x in baris:
    if x['status'] != 'OK': print(f"{x['status']:<20} {x['pos']:<34} {x['periode']}  kunci {x['kunci']:>20}  model {x['model']:>20}  selisih {x['selisih']}")
print(f'HASIL: {len(baris) - gagal} cocok, {gagal} tidak cocok dari {len(baris)} pos')
sys.exit(1 if gagal else 0)
