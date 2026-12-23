"""Menggabungkan bagian_*.md menjadi ../KEBIJAKAN.md dan menyusun ../POS-RINCI.csv dari tabel O.1. Mengubah kebijakan: ubah berkas bagian, lalu jalankan ini.
{1:X,Y} / {2:X,Y} diurai menjadi id isian E1 / E12, lewat baris lapis khusus bila ada. Tanda † di bagian A dan F-N dipasang otomatis:
nomor yang isinya berbeda dari kerangka penyiap (KEBIJAKAN-kerangka-asli.md)."""
import csv, re
D = '/home/claude/backtest/OPS-70/'
DI = {r['id'] for r in csv.DictReader(open(D + 'DAFTAR-INPUT.csv', encoding='utf-8'))}


def urai(m):
    n = {'1': 'E1', '2': 'E12'}[m.group(1)]; out = []
    for x in m.group(2).split(','):
        l2, l3 = f'L2.{n}.{x}', f'L3.OPS70.{x}_{n}'
        assert l2 in DI, l2
        out.append(f'{l3} (mengisi {l2})' if l3 in DI else l2)
    return ', '.join(out)


def blok(t):
    """isi tiap K-nn sampai K-nn, garis, atau judul berikutnya"""
    return {m.group(1): re.sub(r'\s+', ' ', m.group(2)).strip()
            for m in re.finditer(r'(?ms)^(?:\[SESUAIKAN\] )?\*\*(K-\d+[a-z]?)†? (.*?)(?=^(?:\[SESUAIKAN\] )?\*\*K-|^---|^## |\Z)', t)}


ker = blok(open(D + 'tertutup/KEBIJAKAN-kerangka-asli.md', encoding='utf-8').read())
ubah = []


def tanda(t):
    b = blok(t)
    def f(m):
        beda = b[m.group(1)] != ker.get(m.group(1))
        if beda: ubah.append(m.group(1))
        return f"**{m.group(1)}{'†' if beda else ''} "
    return re.sub(r'(?m)^\*\*(K-\d+[a-z]?)†? ', f, t)


t = ''
for b in ('A', 'B', 'DE', 'FN', 'OP'):
    x = re.sub(r'\{([12]):([A-Z0-9_,]+)\}', urai, open(D + f'tertutup/bagian_{b}.md', encoding='utf-8').read()).rstrip()
    t += (tanda(x) if b in ('A', 'FN') else x) + '\n\n'
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t.rstrip() + '\n')
reg = {r['id']: r for f in ('L2-E1', 'L2-E12', 'L2-IF', 'L3-OPS-70') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
ids = re.findall(r'(?m)^\| (L[23]\.\S+) \|', t); assert len(ids) == len(set(ids))
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n'); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ids: w.writerow([i, reg[i]['dimensi'] or '-', reg[i]['satuan'], reg[i]['label_id']])
print('baris KEBIJAKAN', t.count('\n'), '| POS-RINCI', len(ids), '| K lapis umum diubah', len(ubah), ', '.join(ubah))
print('tidak diubah:', ', '.join(k for k in ker if k not in ubah))
