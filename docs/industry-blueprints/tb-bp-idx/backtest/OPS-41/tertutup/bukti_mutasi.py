"""Bukti penulis: tiap baris MUTASI.csv (a) terpasang di rumus registry dan terbaca parser, (b) ditiru di hitung_tangan (nama mutasi
menjadi bendera) dan mengubah pos POS-LAPORAN, akun TB, atau POS-RINCI. Mesin hitung tidak dijalankan; uji dengan mesin tetap di mandor."""
import csv, sys
D = '/home/claude/backtest/OPS-41/'
sys.dont_write_bytecode = True
sys.path[:0] = [D + 'tertutup', '/home/claude/mesin']
import hitung_tangan as h, rumus
KODE = open(D + 'tertutup/hitung_tangan.py', encoding='utf-8').read()
baca = lambda p: list(csv.DictReader(open(D + p, encoding='utf-8')))
REG = {r['id']: r['rumus'] for p in ('registry-L1', 'registry-L2-E6', 'registry-L2-IF', 'registry-L3-OPS-41') for r in baca(f'paket/{p}.csv')}
PL = {r['id'] for r in baca('POS-LAPORAN.csv')}; PR = {r['id']: r['satuan'] for r in baca('POS-RINCI.csv')}
B = h.hitung(); BT = h.tb(B); M = baca('tertutup/MUTASI.csv'); tangkap = 0
for m in M:
    ru = REG[m['id']]; assert ru.count(m['lama']) >= 1, m
    baru = ru.replace(m['lama'], m['baru']); assert baru != ru; rumus.parse(baru)
    assert f"'{m['nama']}'" in KODE, ('tanpa bendera', m['nama'])
    X = h.hitung({m['nama']}); XT = h.tb(X); nl = nr = 0
    for k, d in B.items():
        for t, b in d.items():
            beda = abs(float(X[k][t] - b))
            nl += k[0] in PL and beda > 1
            nr += k[0] in PR and beda > max(0.5 if PR[k[0]] == 'Rp' else 1e-6, 1e-6 * abs(float(b)))
    nt = sum(abs(float(XT[q] - BT[q])) > 1 for q in BT); ok = nl or nr or nt; tangkap += bool(ok)
    print(f"{'TERTANGKAP' if ok else 'LOLOS':<11} laporan {nl:>3}  TB {nt:>3}  rinci {nr:>3}  terpasang {ru.count(m['lama'])}x  {m['nama']}")
print(f'{tangkap} dari {len(M)} mengubah pos kunci')
