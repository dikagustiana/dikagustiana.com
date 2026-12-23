"""Revisi 10, PRD-47. (1) Semua pos laporan, pos rinci, dan akun TB yang BERUBAH antara keluaran mesin sebelum dan sesudah revisi dicocokkan
dengan hitung tangan; (2) penelusuran sisa TB: jumlah akun laba rugi + laba bersih kumulatif. Mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/PRD-47/tertutup')
import hitung_tangan as h
D = h.D; T = h.T; R = h.hitung(); H = h.mesin()
def baca(p):
    o = {}
    for r in csv.DictReader(open(p + 'hasil.csv', encoding='utf-8')): o[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    for r in csv.DictReader(open(p + 'tb_akhir.csv', encoding='utf-8')): o[('TB', r['akun'], r['periode'])] = r['nilai']
    return o
A, B = baca('/tmp/dasar10/PRD-47/'), baca('/tmp/s7/f/PRD-47/')
pos = {r['id'] for f in ('POS-LAPORAN.csv', 'POS-RINCI.csv') for r in csv.DictReader(open(D + f, encoding='utf-8'))} | {'TB'}
def angka(x):
    try: return float(x)
    except (TypeError, ValueError): return 0.0
n = ok = 0
for k, b in B.items():
    if k[0] in pos and abs(angka(b) - angka(A.get(k))) > 0.5:
        n += 1; x = float(R[(k[0], k[1])][k[2]]); c = abs(x - float(b)) <= 0.5; ok += c
        print(f"{'cocok' if c else 'BEDA ':<6}{k[0]:<28}{k[1]:<34}{k[2]}  dulu {angka(A.get(k))/1e6:>12.3f}  mesin {float(b)/1e6:>12.3f}  tangan {x/1e6:>12.3f}")
print(f'pos berubah: {n}, cocok {ok}')
# (2) sisa TB
J = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
PAB = ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')
def m(i, t): return sum(float(v) for (a, _, u), v in B.items() if a == i and u == t) / 1e6
def ms(i, ix, t): return float(B[(i, ix, t)]) / 1e6
c = {}
def kum(k, x): c[k] = c.get(k, 0) + x; return c[k]
PB2 = float(h.v('L3.PRD47.PORSI_BERSAMA_E2'))
for t in T:
    s = sum(float(v) for (a, ak, u), v in B.items() if a == 'TB' and u == t and J[ak] in ('beban', 'pendapatan')) / 1e6 + kum('laba', m('L1.15.LABA_BERSIH', t))
    up, en, ov = kum('up', m('L2.E2.UPAH_PRODUK', t)), kum('en', m('L2.E2.ENERGI', t)), kum('ov', m('L2.E2.OVH_PRODUK', t))
    i2, i7 = kum('i2', m('L2.E2.IDLE', t)), kum('i7', m('L2.E7.IDLE', t))
    sd = {k: kum(k, PB2 * ms('L1.9.BIAYA_SDM', f'k={k}', t)) for k in PAB}
    py = kum('py', m('L2.E2.POOL_PENY', t)) if any(a == 'L2.E2.POOL_PENY' for a, _, _ in B) else float('nan')
    ovh = sum(float(B[('TB', a, t)]) for a in J if a.startswith('OVH_') and not a.startswith('OVH_LAP')) / 1e6
    entb = float(B[('TB', 'ENERGI', t)]) / 1e6
    print(f'{t} selisih {s:.3f} | menganggur plant {i2:.3f} kontrak {i7:.3f} | sisa {s-i2-i7:.3f} = upah {up:.3f} + energi {en:.3f} + overhead {ov:.3f} (jumlah {up+en+ov:.3f})')
    print('   menurut akun:', {k: round(x, 3) for k, x in sd.items()}, 'penyusutan', round(py, 3), 'OVH_*', round(ovh, 3), 'ENERGI', round(entb, 3),
          'jumlah', round(sum(sd.values()) + py + ovh + entb, 3), '= sisa + menganggur plant', round(s - i7, 3))
