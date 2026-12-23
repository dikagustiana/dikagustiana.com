"""Hitung tangan PRD-80 oleh PENULIS KEBIJAKAN: menghitung semua pos POS-LAPORAN, akun TB, dan POS-RINCI dari KEBIJAKAN.md
(bagian B-E ditulis dari kalimat kebijakan, bukan dari rumus) dan masukan/ apa adanya, lalu membandingkannya dengan keluaran
mesin yang SUDAH dibuat mandor di /tmp/s7/f/PRD-80 (mesin tidak dijalankan di sini).
Kerangka lapis umum disalin dari skenario_prd14/kunci/hitung.py (kunci PRD-14 yang cocok penuh; registry L1/E3/IF identik),
lalu disesuaikan untuk butir bertanda dagger di KEBIJAKAN PRD-80.
Pemakaian: python3 -I hitung_tangan.py [folder keluaran mesin]"""
import csv, math, sys
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-80'
MAS = OUT + '/masukan'
MES = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s7/f/PRD-80'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K, A, FAS = (mem(x) for x in 'pcsmbjgkaf')
DEPT = mem('d')[0]; SEWA = mem('l')[0]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def num(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v
def ix(*pairs): return '|'.join(f'{d}={v}' for d, v in pairs)
def g(id_, t=None, idx=''):
    """nilai isian; kosong = 0 (K-04)."""
    d = ISI.get((id_, idx))
    if not d: return F(0)
    if t is not None and t in d: return num(d[t])
    if '*' in d: return num(d['*'])
    return F(0)
def kosong(id_, t, idx=''):
    d = ISI.get((id_, idx))
    return not d or (t not in d and '*' not in d)
def gs(id_, idx=''):
    d = ISI.get((id_, idx)); return d.get('*') if d else None

SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

P_RINGAN, P_TENGAH, P_BERAT, P_UREA, P_JASA = P
C_KOM, C_PEM, C_JASA = C
S_UTAMA, S_BLEND, S_PUPUK = S
M_UMPAN, M_GAS, M_KIMIA = M
J_GAS, J_LIS = J
BASIS = {s: gs('L2.E3.BASIS_UPAH', ix(('s', s))) for s in S}
for s in S: assert BASIS[s] == ATTR[('s', s)]['L2.E3.BASIS_UPAH']
L3 = 'L3.PRD80.'
def g3(nm, t=None, idx=''): return g(L3 + nm, t, idx)

def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# indeks (K-07), skenario (K-08 kosong)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: g('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
HK = {t: DAYS[t] - g('L1.1.HARI_LIBUR', t) for t in T}
KURS = {t: g('L1.1.KURS', t) for t in T}
