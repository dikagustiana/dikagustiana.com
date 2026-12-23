# Hitung tangan KUNCI PRD-02 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-02 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (butir bertanda † dibaca ulang: saldo PPN dan PPh bertanda di
# liabilitas modal kerja, pajak tangguhan bertanda di aset, amortisasi saldo pembuka dibayar di muka).
# Bagian B-E (penjualan, rendemen enam tahap, ikutan, bahan, energi, shift, pool) ditulis baru dari KEBIJAKAN PRD-02.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-02'
MAS = OUT + '/masukan'

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan (apa adanya)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def members(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, B, J, G, K = (members(x) for x in 'pcsmbjgk')
A, FAS = members('a'), members('f')
DEPT = members('d')[0]; SEWA = members('l')[0]
ATR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
BASIS = {s: ATR[('s', s)]['L2.E3.BASIS_UPAH'] for s in S}

def val(v):
    try: return F(v)
    except (ValueError, ZeroDivisionError): return v
V = {}
for r in rd(MAS + '/isian.csv'):
    d = V.setdefault((r['id'], r['indeks']), {})
    if r['periode'] == '*':
        for t in T: d.setdefault(t, val(r['nilai']))
    else:
        d[r['periode']] = val(r['nilai'])
USED = set()
def g(id_, t=None, **ix):
    """Nilai input; kosong = 0 (K-04). t None -> nilai bulan pertama (input konstan)."""
    key = (id_, '|'.join(f'{k}={v}' for k, v in ix.items()))
    USED.add(key)
    d = V.get(key)
    if not d: return F(0)
    return d.get(t if t else T[0], F(0))
SA = {}
for r in rd(MAS + '/saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def s0(id_, **ix): return SA.get((id_, '|'.join(f'{k}={v}' for k, v in ix.items())), F(0))
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = str(ym).split('-'); return int(y) * 12 + int(m) - 1
def div(a, b): return F(a) / F(b) if b else F(0)

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08, semua kosong)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {k: {t: g('L1.17.' + k, t) for t in T} for k in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
LIBUR = {t: g('L1.1.HARI_LIBUR', t) for t in T}

# ------------------------------------------------------------------ parameter engine
def rend(p):   # K-21
    r = {'thawing': 1 - g('L3.PRD02.DRIP', p=p), 'penggilingan': g('L3.PRD02.REND_GILING', p=p),
         'pembentukan': g('L3.PRD02.REND_BENTUK', p=p), 'pemasakan': 1 - g('L3.PRD02.LOSS_MASAK', p=p),
         'pembekuan': g('L3.PRD02.REND_BEKU', p=p), 'pengemasan': 1 - g('L3.PRD02.REJECT_KEMAS', p=p)}
    return {s: (r[s] if r[s] else F(1)) for s in S}
REND = {p: rend(p) for p in P}
def jm_unit(p, s):   # K-22
    if s == 'penggilingan': return g('L3.PRD02.JAM_GILING', p=p)
    if s == 'pembekuan': return g('L3.PRD02.JAM_BEKU', p=p)
    return g('L2.E3.JAM_MESIN_UNIT', p=p, s=s)
JM = {(p, s): jm_unit(p, s) for p in P for s in S}
JO = {(p, s): g('L3.PRD02.JAM_ORANG_TAHAP', p=p, s=s) for p in P for s in S}
LINI = {s: g('L2.E3.LINI', s=s) for s in S}
SHIFT = {s: g('L2.E3.SHIFT', s=s) for s in S}
JAMSHIFT = {s: g('L2.E3.JAM_SHIFT', s=s) for s in S}
HENTI = {s: g('L3.PRD02.HENTI_TAHAP', s=s) for s in S}
SHIFT_CAD = {s: g('L2.E3.SHIFT_CADANGAN', s=s) for s in S}
BIAYA_SHIFT_DASAR = {s: g('L2.E3.BIAYA_SHIFT_DASAR', s=s) for s in S}
KAPN = g('L3.PRD02.KAP_NORMAL_L3')
TARIF_BORONG = {s: g('L2.E3.TARIF_BORONG', s=s) for s in S}
TARIF_JAM = g('L1.9.TARIF_JAM_HARIAN')
TAHAP_IKUTAN = {'trimming dan potongan': 'penggilingan', 'produk turun kelas': 'pengemasan'}
KOEF = {('trimming dan potongan', p): g('L3.PRD02.KOEF_TRIMMING', p=p) for p in P}
KOEF.update({('produk turun kelas', p): g('L3.PRD02.KOEF_TURUN_KELAS', p=p) for p in P})
BERAT = {p: g('L3.PRD02.BERAT_PAK', p=p) for p in P}
PAK_PER_KG = {p: div(1000, BERAT[p]) for p in P}
RESEP_PROTEIN = {p: g('L3.PRD02.RESEP_PROTEIN', p=p) for p in P}
REWORK = {p: g('L3.PRD02.REWORK_BENTUK', p=p) for p in P}
RESEP_KELUAR = {}
for p in P:
    RESEP_KELUAR[(p, 'bahan pengisi dan bumbu')] = g('L3.PRD02.PORSI_PENGISI', p=p)
    RESEP_KELUAR[(p, 'minyak goreng')] = g('L3.PRD02.MINYAK_KG', p=p)
    RESEP_KELUAR[(p, 'kemasan primer')] = g('L3.PRD02.KEMASAN_PAK', p=p) * PAK_PER_KG[p] if BERAT[p] else F(0)
    RESEP_KELUAR[(p, 'karton kemasan')] = g('L3.PRD02.KARTON_PAK', p=p) * PAK_PER_KG[p] if BERAT[p] else F(0)
SELISIH = {m: g('L3.PRD02.SELISIH_TAKARAN', m=m) for m in M}
GLAZING = g('L3.PRD02.GLAZING')
def harga_bahan(m, t):   # K-26
    if m == 'protein bahan baku': rp, ref = g('L3.PRD02.HARGA_PROTEIN', t), GLAZING
    else: rp, ref = g('L2.E3.HARGA_LOKAL', t, m=m), g('L2.E3.REFAKSI_PCT', t, m=m)
    if ref == 1: return F(0)
    return (rp + g('L2.E3.HARGA_USD', t, m=m) * g('L1.1.KURS', t)) / (1 - ref) * (1 + SK['SKEN_BAHAN'][t])
DIOB = {m: g('L2.E3.DIO_BAHAN', m=m) for m in M}
EN_UNIT = {}
for p in P:
    EN_UNIT[(p, 'pemasakan', 'gas')] = g('L3.PRD02.GAS_KG', p=p)
    EN_UNIT[(p, 'pembekuan', 'listrik pembekuan')] = g('L3.PRD02.LISTRIK_BEKU', p=p)
    for s in S:
        for j in J:
            v = g('L2.E3.ENERGI_UNIT', p=p, s=s, j=j)
            if v: EN_UNIT[(p, s, j)] = v
EN_UNIT = {k: v for k, v in EN_UNIT.items() if v}
HENERGI = {j: g('L3.PRD02.HARGA_ENERGI_L3', j=j) for j in J}
HARI_WIP = {p: g('L2.E3.HARI_WIP', p=p) for p in P}
DIOJ = {p: g('L3.PRD02.HARI_STOK_JADI', p=p) for p in P}
HAPUS_PCT = {p: g('L3.PRD02.KEDALUWARSA', p=p) for p in P}
LUAS = {p: g('L2.E3.LUAS_PRODUK', p=p) for p in P}
PORSI_BERSAMA = g('L2.E3.PORSI_BERSAMA')
POOL_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L2.E3.POOL_AIR_DASAR',
           'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_DASAR', 'pemeliharaan bangunan': 'L2.E3.POOL_PEML_BANG_DASAR',
           'rumah tangga pabrik': 'L2.E3.POOL_RT_PABRIK_DASAR', 'mutu dan sanitasi': 'L2.E3.POOL_MUTU_DASAR',
           'asuransi pabrik': 'L2.E3.POOL_ASURANSI_PABRIK_DASAR'}
POOL_DASAR = {gg: g(i) for gg, i in POOL_ID.items()}
POOL_TARIF_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_TARIF', 'air dan utilitas': 'L2.E3.POOL_AIR_TARIF',
                 'pemeliharaan mesin': 'L2.E3.POOL_PEML_MESIN_TARIF'}
POOL_TARIF = {gg: g(i) for gg, i in POOL_TARIF_ID.items()}
POOL_VAR = {gg: g('L2.E3.POOL_VAR_PCT', g=gg) for gg in G}
H_IKUTAN = {b: {t: g('L3.PRD02.HARGA_IKUTAN_L3', t, b=b) for t in T} for b in B}
OLAH_IKUTAN = {b: g('L3.PRD02.BIAYA_OLAH_IKUTAN', b=b) for b in B}
DIO_IKUTAN = {b: g('L2.E3.DIO_IKUTAN', b=b) for b in B}

# penjualan
VOL = {(p, c): [g('L2.E3.VOL_JUAL', t, p=p, c=c) * (1 + SK['SKEN_VOL'][t]) for t in T] for p in P for c in C}
HARGA = {(p, c): {t: g('L2.E3.HARGA', t, p=p, c=c) for t in T} for p in P for c in C}
DISKON = {(p, c): g('L2.E3.DISKON_PCT', p=p, c=c) for p in P for c in C}
KLAIM = {(p, c): g('L2.E3.KLAIM_PCT', p=p, c=c) for p in P for c in C}
RETUR = {(p, c): g('L2.E3.RETUR_PCT', p=p, c=c) for p in P for c in C}

# lapis umum
HC = {k: g('L1.9.HC_DASAR', k=k) + g('L1.9.HC_KHUSUS', k=k) for k in K}
GP = {k: g('L1.9.GAJI_POKOK', k=k) for k in K}
TJ = {k: g('L1.9.TUNJANGAN', k=k) for k in K}
LEMBUR = {k: g('L1.9.LEMBUR_PCT', k=k) for k in K}
FTHR = {k: g('L1.9.FAKTOR_THR', k=k) for k in K}; BULAN_THR = int(g('L1.9.BULAN_THR'))
FBON = {k: g('L1.9.FAKTOR_BONUS', k=k) for k in K}; BULAN_BONUS = int(g('L1.9.BULAN_BONUS'))
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
TARIF_BPJS = {x: g('L1.9.TARIF_' + x) for x in PROG}
BATAS_BPJS = {x: g('L1.9.BATAS_' + x) for x in PROG}   # 0 = tanpa batas (K-04)
HBG, HBB, HAKR = g('L1.9.HARI_BAYAR_GAJI'), g('L1.9.HARI_BAYAR_BPJS'), g('L1.12.HARI_AKRUAL')
IMBAL = {t: g('L1.9.IMBALAN_KERJA', t) for t in T}
PESANGON = {t: g('L1.9.BAYAR_PESANGON', t) for t in T}
UKUR_ULANG = {t: g('L1.9.UKUR_ULANG', t) for t in T}
GA_IDS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
          'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA = {x: g(f'L1.10.{x}_DASAR', d=DEPT) for x in GA_IDS}
KIRIM = {c: g('L1.8.KIRIM_UNIT', c=c) for c in C}
KOMISI = {c: g('L1.8.KOMISI_PCT', c=c) for c in C}
PROMOSI = g('L1.8.PROMOSI_DASAR')
LISTING = {c: {t: g('L1.8.LISTING', t, c=c) for t in T} for c in C}
CKPN_PCT = {c: g('L1.14.CKPN_PCT', c=c) for c in C}
DSO = {c: g('L1.14.DSO', c=c) for c in C}
DPO_B, DPO_L = g('L1.14.DPO_BAHAN'), g('L1.14.DPO_LAIN')
AS = {}
for a in A:
    AS[a] = dict(tuj=ATR[('a', a)]['L1.11.TUJUAN'], umur=g('L1.11.UMUR', a=a), sisa=g('L1.11.NILAI_SISA', a=a),
                 tgl=V.get(('L1.11.TGL', f'a={a}'), {}).get(T[0]), h0=s0('L1.11.HARGA', a=a), ak0=s0('L1.11.AKUM', a=a),
                 siap=V.get(('L1.11.BULAN_SIAP', f'a={a}'), {}).get(T[0]), lepas=V.get(('L1.11.BULAN_LEPAS', f'a={a}'), {}).get(T[0]),
                 capex={t: g('L1.11.CAPEX', t, a=a) for t in T}, hasil={t: g('L1.11.HASIL_JUAL', t, a=a) for t in T})
    assert AS[a]['h0'] == g('L1.11.HARGA_AWAL', a=a) and AS[a]['ak0'] == g('L1.11.AKUM_AWAL', a=a), a
SEWA_TUJ = ATR[('l', SEWA)]['L1.12.TUJUAN_SEWA']
SEWA_MULAI = V[('L1.12.MULAI_SEWA', f'l={SEWA}')][T[0]]
SEWA_MASA = int(g('L1.12.MASA_SEWA', l=SEWA)); SEWA_DISK = g('L1.12.DISKONTO', l=SEWA)
SEWA_BAYAR = {t: g('L1.12.BAYAR_SEWA', t, l=SEWA) for t in T}
SEWA_BAYAR_TETAP = SEWA_BAYAR[SEWA_MULAI]
PREPAID_BAYAR = {t: g('L1.12.PREPAID_BAYAR', t) for t in T}
MASA_MANFAAT = int(g('L1.12.MASA_MANFAAT')); SISA_MASA_AWAL = int(g('L1.12.SISA_MASA_AWAL')) or MASA_MANFAAT
JENIS = {f: ATR[('f', f)]['L1.12.JENIS'] for f in FAS}
KI = [f for f in FAS if JENIS[f] == 'BERJANGKA'][0]; RK = [f for f in FAS if JENIS[f] == 'REVOLVER'][0]
BUNGA = {f: g('L1.12.BUNGA_PCT', f=f) for f in FAS}
ANGSURAN = {t: g('L1.12.ANGSURAN', t, f=KI) for t in T}
CAIR = {t: g('L1.12.CAIR', t, f=KI) for t in T}
PLAFON = g('L1.12.PLAFON', f=RK); KAS_MIN = g('L1.12.KAS_MIN')
TPPN, PMASUK, TPPH = g('L1.13.TARIF_PPN'), g('L1.13.PORSI_PPN_MASUKAN'), g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
KOREKSI = {t: g('L1.13.KOREKSI', t) for t in T}; RUGI_FISKAL = g('L1.13.RUGI_FISKAL_AWAL')
PPH25 = {t: g('L1.13.PPH25', t) for t in T}; PPH29 = {t: g('L1.13.BAYAR_PPH29', t) for t in T}
PDPT_BUNGA = {t: g('L1.15.PDPT_BUNGA', t) for t in T}; LAIN_LAIN = {t: g('L1.15.LAIN_LAIN', t) for t in T}
DIVIDEN = {t: g('L1.13.DIVIDEN', t) for t in T}; SETOR_MODAL = {t: g('L1.13.SETOR_MODAL', t) for t in T}
PROV_BEBAN = {t: g('L1.12.PROVISI_BEBAN', t) for t in T}; PROV_PAKAI = {t: g('L1.12.PROVISI_PAKAI', t) for t in T}
BIAYA_BERSAMA = {t: g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t) for t in T}
PT_SALDO = {t: g('L1.13.PAJAK_TANGGUHAN_SALDO', t) for t in T}

# saldo awal 31 Des 2026
O = dict(
    kas=s0('L1.15.KAS'),
    piutang={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
    stok={m: s0('L2.E3.STOK_UNIT', m=m) for m in M}, bahan={m: s0('L2.E3.SALDO_BAHAN', m=m) for m in M},
    wip={p: s0('L2.E3.SALDO_WIP', p=p) for p in P}, fgu={p: s0('L2.E3.STOK_JADI_UNIT', p=p) for p in P},
    fg={p: s0('L2.E3.SALDO_JADI', p=p) for p in P},
    iku={b: s0('L2.E3.STOK_IKUTAN_UNIT', b=b) for b in B}, ikv={b: s0('L2.E3.SALDO_IKUTAN', b=b) for b in B},
    pinjaman={f: s0('L1.12.PINJAMAN', f=f) for f in FAS},
    prepaid=s0('L1.12.PREPAID_SALDO'), akrual=s0('L1.12.AKRUAL'), provisi=s0('L1.12.PROVISI'),
    utang_bahan=s0('L1.14.UTANG_BAHAN'), utang_lain=s0('L1.14.UTANG_LAIN'),
    gaji={k: s0('L1.9.UTANG_GAJI', k=k) for k in K}, bpjs={k: s0('L1.9.UTANG_BPJS', k=k) for k in K},
    thr={k: s0('L1.9.UTANG_THR', k=k) for k in K}, bonus={k: s0('L1.9.UTANG_BONUS', k=k) for k in K},
    imbalan=s0('L1.9.LIAB_IMBALAN'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
    pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), saldo_laba=s0('L1.13.SALDO_LABA'),
    oci=s0('L1.13.AKUM_OCI'), rou=s0('L1.12.ROU', l=SEWA), liab_sewa=s0('L1.12.LIAB_SEWA', l=SEWA))

# ------------------------------------------------------------------ rencana barang jadi (K-23) + alur massa (K-21)
jual = {p: [sum(VOL[(p, c)][i] for c in C) for i in range(len(T))] for p in P}
PR = {t: {} for t in T}
for p in P:
    awal = O['fgu'][p]
    for i, t in enumerate(T):
        nxt = jual[p][i + 1] if i < len(T) - 1 else jual[p][i]
        target = nxt * DIOJ[p] / DAYS[t]
        hapus = awal * HAPUS_PCT[p]
        prod = max(F(0), jual[p][i] + target + hapus - awal)
        akhir = awal + prod - jual[p][i] - hapus
        uin, uout = {}, {}
        x = prod
        for s in reversed(S):      # dari hilir ke hulu: masuk = keluar / rendemen
            uout[s] = x
            uin[s] = x / REND[p][s]
            x = uin[s]
        ik = {b: uin[TAHAP_IKUTAN[b]] * KOEF[(b, p)] for b in B}
        susut = {s: uin[s] - uout[s] - sum(ik[b] for b in B if TAHAP_IKUTAN[b] == s) for s in S}
        PR[t][p] = dict(awal=awal, jual=jual[p][i], target=target, hapus=hapus, prod=prod, akhir=akhir,
                        nxt=nxt, uin=uin, uout=uout, ik=ik, susut=susut)
        awal = akhir

# ------------------------------------------------------------------ jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
CAP = {t: {} for t in T}
for t in T:
    hk = DAYS[t] - LIBUR[t]
    jps = {s: hk * JAMSHIFT[s] * LINI[s] * (1 - HENTI[s]) for s in S}      # jam mesin satu shift
    avail = {s: SHIFT[s] * jps[s] for s in S}                              # shift dasar
    jm_s = {s: sum(PR[t][p]['uin'][s] * JM[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(PR[t][p]['uin'][s] * JO[(p, s)] for p in P) for s in S}
    util = {s: div(jm_s[s], avail[s]) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift_buka = {s: (min(int(SHIFT_CAD[s]), math.ceil(kurang[s] / jps[s])) if SHIFT_CAD[s] and jps[s] else 0) for s in S}
    biaya_shift = {s: shift_buka[s] * BIAYA_SHIFT_DASAR[s] * IUPAH[t] * (1 + SK['SKEN_UPAH'][t]) for s in S}
    efektif = {s: avail[s] + shift_buka[s] * jps[s] for s in S}
    jm_p = {p: sum(PR[t][p]['uin'][s] * JM[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(PR[t][p]['uin'][s] * JO[(p, s)] for s in S) for p in P}
    CAP[t] = dict(hk=hk, jps=jps, avail=avail, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs, kurang=kurang,
                  shift=shift_buka, biaya_shift=biaya_shift, efektif=efektif, jm_p=jm_p, jo_p=jo_p,
                  jm_tot=sum(jm_p.values()), jo_tot=sum(jo_p.values()))

# ------------------------------------------------------------------ produk ikutan (K-23a, K-23b, K-15)
IK = {t: {} for t in T}
for b in B:
    su, sv = O['iku'][b], O['ikv'][b]
    for i, t in enumerate(T):
        harga = H_IKUTAN[b][t] * (1 + SK['SKEN_HARGA'][t])
        nrv = harga * (1 - OLAH_IKUTAN[b])
        per_p = {p: PR[t][p]['ik'][b] for p in P}
        bentuk = sum(per_p.values())
        bentuk_n = sum(PR[nxt_t(i)][p]['ik'][b] for p in P)
        masuk = bentuk * nrv
        target = bentuk_n * DIO_IKUTAN[b] / DAYS[t]
        ju = max(F(0), su + bentuk - target)
        avg = div(sv + masuk, su + bentuk)
        hpp = ju * avg
        pdpt = ju * harga
        olah = pdpt * OLAH_IKUTAN[b]
        IK[t][b] = dict(su=su, sv=sv, harga=harga, nrv=nrv, per_p=per_p, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk,
                        target=target, ju=ju, avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
        su, sv = su + bentuk - ju, sv + masuk - hpp
KREDIT = {t: {p: sum(PR[t][p]['ik'][b] * IK[t][b]['nrv'] for b in B) for p in P} for t in T}

# ------------------------------------------------------------------ bahan (K-24..K-27)
def pakai_qty(t, p, m):
    r = PR[t][p]
    q = F(0)
    if m == 'protein bahan baku':
        q += r['uin'][S[0]] * RESEP_PROTEIN[p] * (1 - REWORK[p])
    q += r['prod'] * RESEP_KELUAR.get((p, m), 0)
    return q * (1 + SELISIH[m])
USE = {t: {(p, m): pakai_qty(t, p, m) for p in P for m in M} for t in T}
BH = {t: {} for t in T}
for m in M:
    sq, sv = O['stok'][m], O['bahan'][m]
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt_t(i)][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = harga_bahan(m, t)
        beli_rp = beli * h
        avg = div(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ aset tetap, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    d0 = AS[a]
    harga, akum, adp = d0['h0'], d0['ak0'], s0('L1.11.ADP', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=d0['capex'][t], peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=d0['hasil'][t], laba=F(0), pindah=F(0))
        adp += d['capex']
        if d0['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if d0['lepas'] == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = d0['tgl'] if d0['tgl'] else d0['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + d0['umur']:
                d['peny'] = (harga - d0['sisa']) / d0['umur']
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=d0['tuj'])
        FA[t][a] = d
r_ = SEWA_DISK / 12
PV = SEWA_BAYAR_TETAP * (1 - (1 + r_) ** (-SEWA_MASA)) / r_ * (1 + r_)
LS = {}
liab, rou = O['liab_sewa'], O['rou']
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_; liab += d['bunga']
        d['bayar'] = SEWA_BAYAR[t]; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = O['prepaid']; sisa_awal = O['prepaid']
for i, t in enumerate(T):
    am_awal = min(O['prepaid'] / SISA_MASA_AWAL, sisa_awal)     # K-65†
    sisa_awal -= am_awal
    amort = am_awal
    for tb in T:
        v = PREPAID_BAYAR[tb]
        if v and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = PREPAID_BAYAR[t]
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am_awal=am_awal, sisa_awal=sisa_awal, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = dict(O['thr']); bon_b = dict(O['bonus'])
def capb(x, prog): return min(x, BATAS_BPJS[prog]) if BATAS_BPJS[prog] else x
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
        gaji = HC[k] * dasar * (1 + LEMBUR[k])
        harian = borong = shiftb = F(0)
        if k == 'LANGSUNG':   # K-52
            harian = sum(CAP[t]['jo_s'][s] for s in S if BASIS[s] == 'JAM') * TARIF_JAM * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
            borong = sum(sum(PR[t][p]['uout'][s] for p in P) * TARIF_BORONG[s] for s in S if BASIS[s] == 'BORONG') * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
            shiftb = sum(CAP[t]['biaya_shift'].values())
        upah_hb = harian + borong + shiftb
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        bp = {x: HC[k] * capb(dasar, x) * TARIF_BPJS[x] for x in PROG}
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, borong=borong, shiftb=shiftb, upah_hb=upah_hb, thr=thr, bon=bon,
                        bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ biaya produksi (K-28..K-35)
CO = {t: {} for t in T}
wip_b = dict(O['wip']); fgv_b = dict(O['fg'])
for t in T:
    I = IINF[t]; cap = CAP[t]; EN = 1 + SK['SKEN_ENERGI'][t]
    en = {}
    for p in P:
        d = {}
        for (pp, s, j), q in EN_UNIT.items():
            if pp == p: d[(s, j)] = PR[t][p]['uin'][s] * q * HENERGI[j] * I * EN
        en[p] = dict(rinci=d, tot=sum(d.values()))
    peny_pabrik = (sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)) * PORSI_BERSAMA
    pool = {'SDM tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_BERSAMA,
            'staf pabrik': SD[t]['STAF_PABRIK']['tot'] * PORSI_BERSAMA, 'penyusutan pabrik': peny_pabrik}
    for gg, v in POOL_DASAR.items():
        pool[gg] = v * I * (EN if gg == 'listrik pabrik' else 1)
    gerak = {gg: POOL_TARIF[gg] * cap['jm_tot'] * I * (EN if gg == 'listrik pabrik' else 1) for gg in POOL_TARIF}
    gerak_tot = sum(gerak.values())
    ovh_gerak = {p: gerak_tot * div(cap['jm_p'][p], cap['jm_tot']) for p in P}
    basis = {}
    for gg in G:
        if gg in ('SDM tidak langsung', 'staf pabrik', 'rumah tangga pabrik'): basis[gg] = cap['jo_p']
        elif gg == 'pemeliharaan bangunan': basis[gg] = dict(LUAS)
        elif gg == 'mutu dan sanitasi': basis[gg] = {p: PR[t][p]['prod'] for p in P}
        else: basis[gg] = cap['jm_p']
    var = {gg: pool[gg] * POOL_VAR[gg] for gg in G}
    tet = {gg: pool[gg] - var[gg] for gg in G}
    serap = {gg: tet[gg] * cap['fs'] for gg in G}
    idle = sum(tet[gg] - serap[gg] for gg in G)
    for gg in G:
        if sum(basis[gg].values()) == 0: idle += var[gg] + serap[gg]
    alok = {p: {gg: (var[gg] + serap[gg]) * div(basis[gg][p], sum(basis[gg].values())) for gg in G} for p in P}
    Lg = SD[t]['LANGSUNG']
    upah = {p: Lg['tot'] * PORSI_BERSAMA * cap['jo_p'][p] / cap['jo_tot'] for p in P}
    for p in P:
        bahan_m = {m: USE[t][(p, m)] * BH[t][m]['avg'] for m in M}
        bahan = sum(bahan_m.values())
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        biaya = bahan + upah[p] + en[p]['tot'] + ovh - KREDIT[t][p]
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r = PR[t][p]
        cpp = div(fgv_b[p] + sel, r['awal'] + r['prod'])
        hpp = r['jual'] * cpp; afk = r['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        CO[t][p] = dict(bahan=bahan, bahan_m=bahan_m, upah=upah[p], en=en[p], ovh=ovh, ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p],
                        alok=alok[p], kredit=KREDIT[t][p], biaya=biaya, wip0=wip_b[p], wip1=wip1,
                        sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
        wip_b[p] = wip1; fgv_b[p] = fg1
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis,
                      peny_pabrik=peny_pabrik)

# ------------------------------------------------------------------ penjualan, beban, pajak, kas
R = {}
st = dict(kas=O['kas'], piut=dict(O['piutang']), ckpn=dict(O['ckpn']), akr=O['akrual'], ub=O['utang_bahan'], ul=O['utang_lain'],
          imb=O['imbalan'], ppn=O['ppn'], pph=O['pph'], ki=O['pinjaman'][KI], rk=O['pinjaman'][RK], modal=O['modal'],
          ug=dict(O['gaji']), ubp=dict(O['bpjs']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), sl=O['saldo_laba'],
          oci=O['oci'], prov=O['provisi'], pt=O['pt'])

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['bahan'].values()) + sum(O['wip'].values()) + sum(O['fg'].values()) + sum(O['ikv'].values())
    mka = piut - ck + pers + O['prepaid']
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values()) + sum(O['gaji'].values()) +
           sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan'] + O['pph'] + O['ppn'] + O['provisi'])
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] for a in A)
    aset = O['kas'] + mka + fa + O['rou'] + O['pt']
    liab = mkl + sum(O['pinjaman'].values()) + O['liab_sewa']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, pers=pers, fa=fa, ek=O['modal'] + O['saldo_laba'] + O['oci'])
OPEN = bs_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = {}
    for p in P:
        for c in C:
            v = VOL[(p, c)][i]; h = HARGA[(p, c)][t] * (1 + SK['SKEN_HARGA'][t]); kot = v * h
            pot = kot * DISKON[(p, c)]; kl = kot * KLAIM[(p, c)]; ret = RETUR[(p, c)] * (kot - pot)
            rev[(p, c)] = dict(v=v, h=h, kot=kot, pot=pot, kl=kl, ret=ret, neto=kot - pot - kl - ret)
    neto_c = {c: sum(rev[(p, c)]['neto'] for p in P) for c in C}
    neto_p = {p: sum(rev[(p, c)]['neto'] for c in C) for p in P}
    hbersih = {p: div(neto_p[p], sum(rev[(p, c)]['v'] for c in C)) for p in P}
    pd_ik = sum(IK[t][b]['pdpt'] for b in B)
    pend = sum(neto_c.values()) + pd_ik
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    hpp_ik = sum(IK[t][b]['hpp'] for b in B)
    hpp = hpp_p + idle + afk + hpp_ik
    vol_c = {c: sum(VOL[(p, c)][i] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI[c] for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING[c][t] for c in C)
    olah_ik = sum(IK[t][b]['olah'] for b in B)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SEWA_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah_ik
    ga = {k_: v * I for k_, v in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SEWA_TUJ == 'UMUM' else 0)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL[t] + PP[t]['amort'] + BIAYA_BERSAMA[t]
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain = laba_lepas + LAIN_LAIN[t] - PROV_BEBAN[t]
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[KI] / 12
    bunga_rk = st['rk'] * BUNGA[RK] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA[t]
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI[t]
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt_beban = st['pt'] - PT_SALDO[t]
    lb = lsp - pph - pt_beban
    oci = -UKUR_ULANG[t]
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN + pd_ik * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][gg] for gg in POOL_DASAR) + CO[t]['_']['gerak_tot']
    energi = sum(CO[t][p]['en']['tot'] for p in P)
    dasar_lain = ga_tot + pool_tunai + energi + kirim + promosi + listing + olah_ik
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - PPH25[t] - PPH29[t]
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + pool_tunai + energi) * HAKR / D
    imb = st['imb'] + IMBAL[t] - PESANGON[t] + UKUR_ULANG[t]
    prov = st['prov'] + PROV_BEBAN[t] - PROV_PAKAI[t]
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    pers_i = sum(IK[t][b]['ev'] for b in B)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers_b + pers_w + pers_j + pers_i + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
    op = lb + peny_tot + pt_beban - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - UKUR_ULANG[t]
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    fin0 = CAIR[t] - ANGSURAN[t] - LS[t]['pokok'] + SETOR_MODAL[t] - DIVIDEN[t]
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + pd_ik * (1 + TPPN) + hasil + PDPT_BUNGA[t] + LAIN_LAIN[t] + max(F(0), rv) + CAIR[t] + SETOR_MODAL[t])
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + PESANGON[t] + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar']
              + bunga_ki + bunga_rk + ANGSURAN[t] + setor + PPH25[t] + PPH29[t] + DIVIDEN[t] + max(F(0), -rv)
              + PROV_PAKAI[t] + BIAYA_BERSAMA[t])
    kas_langsung = st['kas'] + masuk - keluar
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + CAIR[t] - ANGSURAN[t]; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN[t]
    akum_oci = st['oci'] + oci
    modal = st['modal'] + SETOR_MODAL[t]
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + PT_SALDO[t]
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, neto_p=neto_p, hbersih=hbersih, pd_ik=pd_ik, pend=pend, hpp_p=hpp_p, idle=idle, afk=afk,
                hpp_ik=hpp_ik, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, olah_ik=olah_ik,
                piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual,
                bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, lain=lain, ebit=ebit,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, pkp=pkp,
                pph_ytd=pph_ytd, pph=pph, pt_beban=pt_beban, lb=lb, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b,
                pool_tunai=pool_tunai, energi=energi, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, pers_i=pers_i, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka,
                mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv,
                fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak,
                adp=adp, ki=ki, rk=rk, sl=sl, sl0=st['sl'], modal=modal, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'], rk0=st['rk'], sdm_kas=sdm_kas, imb0=st['imb'],
                pt=PT_SALDO[t])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, oci=akum_oci, prov=prov, pt=PT_SALDO[t],
              modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('2026-12', 'tb_awal berjumlah nol', sum(TB_AWAL.values())))
    out.append(('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for p in P:
            r = PR[t][p]
            out.append((t, f'mutasi stok jadi {p}', r['awal'] + r['prod'] - r['jual'] - r['hapus'] - r['akhir']))
            c = CO[t][p]
            out.append((t, f'mutasi barang jadi Rp {p}', c['fg0'] + c['sel'] - c['hpp'] - c['afk'] - c['fg1']))
            for s in S:
                ik = sum(r['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
                out.append((t, f'neraca massa {p}/{s}', r['uin'][s] - r['uout'][s] - ik - r['susut'][s]))
                assert r['susut'][s] >= 0, (t, p, s)
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan Rp {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            out.append((t, f'bahan dipakai Rp = biaya bahan produk {m}', h['use_rp'] - sum(CO[t][p]['bahan_m'][m] for p in P)))
            assert h['eq'] >= 0
        for b in B:
            k = IK[t][b]
            out.append((t, f'mutasi ikutan Rp {b}', k['sv'] + k['masuk'] - k['hpp'] - k['ev']))
        out.append((t, 'kredit ikutan - nilai masuk persediaan ikutan',
                    sum(KREDIT[t].values()) - sum(IK[t][b]['masuk'] for b in B)))
        c_ = CO[t]['_']
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'gerak - alokasi gerak', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'SDM langsung - upah produk', SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah'] for p in P)))
    return out

# ------------------------------------------------------------------ Revisi 11: biaya konversi diserap (KEBIJAKAN bagian O, K-34)
KONV, DISERAP, LRK = {}, {}, {}      # per bulan: biaya konversi per produk; saldo kumulatif BIAYA_DISERAP; akun laba rugi lengkap kumulatif
_ser, _lr, _lbk = F(0), {}, F(0)
for t in T:
    x = R[t]; c_ = CO[t]['_']
    # K-33 upah langsung + K-28 energi proses + K-32/K-29a overhead (alokasi pool + bagian mengikuti kegiatan)
    KONV[t] = {p: dict(upah=CO[t][p]['upah'], energi=CO[t][p]['en']['tot'], alok=CO[t][p]['ovh_alok'], gerak=CO[t][p]['ovh_gerak']) for p in P}
    konv = sum(sum(d.values()) for d in KONV[t].values())
    # pemeriksaan silang dari sisi sifat biaya
    silang = SD[t]['LANGSUNG']['tot'] + sum(c_['pool'].values()) + c_['gerak_tot'] + x['energi'] - c_['idle']
    assert konv == silang, (t, konv, silang)
    _ser -= konv; DISERAP[t] = _ser
    # akun laba rugi lengkap menurut sifat, untuk hubungan kontrol TB (2); yang tidak ditulis di kunci.csv tetap dihitung di sini
    bulan = {'PENJUALAN': -sum(r_['kot'] for r_ in x['rev'].values()), 'POTONGAN': sum(r_['pot'] for r_ in x['rev'].values()),
             'KLAIM': sum(r_['kl'] for r_ in x['rev'].values()), 'RETUR': sum(r_['ret'] for r_ in x['rev'].values()),
             'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'HPP_IKUTAN': x['hpp_ik'],
             'ENERGI': x['energi'], 'OVH_* (tujuh pool tunai)': x['pool_tunai'],
             'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
             'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K), 'BPJS_*': sum(SD[t][k]['bpjs'] for k in K),
             'IMBALAN': IMBAL[t], 'PENY': sum(FA[t][a_]['peny'] for a_ in A), 'PENY_ROU': LS[t]['peny'],
             'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
             'JUAL_KHUSUS': x['olah_ik'], 'GA_*': x['ga_tot'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': BIAYA_BERSAMA[t],
             'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -(LAIN_LAIN[t]), 'PROVISI_BEBAN': PROV_BEBAN[t], 'PDPT_BUNGA': -(PDPT_BUNGA[t]),
             'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pt_beban'],
             'BIAYA_DISERAP': -konv}
    for k_, v_ in bulan.items(): _lr[k_] = _lr.get(k_, F(0)) + v_
    LRK[t] = dict(_lr); _lbk += x['lb']
    assert sum(LRK[t].values()) == -_lbk + LRK[t]['IDLE'], (t, float(sum(LRK[t].values()) + _lbk - LRK[t]['IDLE']))
    LRK[t]['_lb_kum'] = _lbk

if __name__ == '__main__':
    for t in T:
        x = R[t]; cap = CAP[t]
        print('==', t)
        print(' prod', {p: round(float(PR[t][p]['prod']), 1) for p in P})
        print(' util', {s: round(float(cap['util'][s]), 4) for s in S}, 'fs', round(float(cap['fs']), 4), 'shift', cap['shift'])
        print(' kurang', {s: round(float(v), 2) for s, v in cap['kurang'].items()})
        print(' cpp', {p: round(float(CO[t][p]['cpp'])) for p in P})
        for b in B:
            k = IK[t][b]
            print('  ', b, 'bentuk', round(float(k['bentuk'])), 'jual', round(float(k['ju'])), 'avg', round(float(k['avg']), 2), 'akhir', round(float(k['eu'])))
        for m in M:
            h = BH[t][m]
            print('  ', m, 'pakai', round(float(h['use'])), 'beli', round(float(h['beli'])), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq'])))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']),
              'ebit', rnd(x['ebit']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
    unused = sorted(set(V) - USED)
    print('baris isian yang tidak dibaca skrip:', unused)
