# Hitung tangan KUNCI PRD-61 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-61 dan masukan/ apa adanya.
# Tidak membaca registry, paket, tertutup, mesin, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv, math
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-61'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

# ------------------------------------------------------------------ baca masukan
def rows(fn):
    with open(f'{MAS}/{fn}', encoding='utf-8') as f:
        return list(csv.DictReader(f))
PER = rows('periode.csv')
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rows('anggota.csv')
def mem(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
P, C, S, M, J, G, K = mem('p'), mem('c'), mem('s'), mem('m'), mem('j'), mem('g'), mem('k')
A, L_, FAS = mem('a'), mem('l'), mem('f')
ATR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}
UR, SC = P[0], P[1]            # unit rakitan, suku cadang purna jual
DR, PA = C[0], C[1]            # dealer resmi, penjualan armada

ISI = {}
for r in rows('isian.csv'):
    ISI.setdefault((r['id'], r['indeks']), {})[r['periode']] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, idx='', t=None):
    d = ISI.get((id_, idx))
    if not d: return None
    if t is not None and t in d: return d[t]
    return d.get('*')
def v(id_, idx='', t=None):
    x = raw(id_, idx, t)
    return F(0) if x in (None, '') else F(x)
def txt(id_, idx='', t=None):
    x = raw(id_, idx, t)
    return '' if x is None else x
SA = {}
for r in rows('saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rows('tb_awal.csv')}

def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < 2 else T[i]   # K-03

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07, K-08)
HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', '', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + v('L1.1.INFLASI', '', t); b_ *= 1 + v('L1.1.NAIK_UPAH', '', t); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: 1 + v('L1.17.SKEN_VOL', '', t) for t in T}
SKH = {t: 1 + v('L1.17.SKEN_HARGA', '', t) for t in T}
SKB = {t: 1 + v('L1.17.SKEN_BAHAN', '', t) for t in T}
SKE = {t: 1 + v('L1.17.SKEN_ENERGI', '', t) for t in T}
SKU = {t: 1 + v('L1.17.SKEN_UPAH', '', t) for t in T}
KURS = {t: v('L1.1.KURS', '', t) for t in T}

# ------------------------------------------------------------------ penjualan (K-10..K-16b)
VOL = {t: {(p, c): v('L3.PRD61.VOL_JUAL_PC', ix(p=p, c=c), t) * SKV[t] for p in P for c in C} for t in T}
HRG = {t: {(p, c): v('L3.PRD61.HARGA_DAFTAR', ix(p=p, c=c), t) * SKH[t] for p in P for c in C} for t in T}
INS = {t: {(p, c): v('L3.PRD61.INSENTIF_DEALER', ix(p=p, c=c), t) for p in P for c in C} for t in T}
RET = {(p, c): v('L3.PRD61.RETUR_DEALER', ix(p=p, c=c)) for p in P for c in C}
KLM = {(p, c): v('L2.E2.KLAIM_PCT', ix(p=p, c=c)) for p in P for c in C}
HARI_INS = {p: v('L3.PRD61.HARI_INSENTIF', ix(p=p)) for p in P}
HARI_RET = {p: v('L2.E2.HARI_LIAB_RETUR', ix(p=p)) for p in P}
HAK_PCT = {p: v('L2.E2.HAK_KEMBALI_PCT', ix(p=p)) for p in P}
PPNBM = {p: v('L3.PRD61.PPNBM_TARIF_PRODUK', ix(p=p)) for p in P}
HARI_PPNBM = {p: v('L3.PRD61.HARI_SETOR_PPNBM_PRODUK', ix(p=p)) for p in P}
PORSI_INT = {c: v('L3.PRD61.PORSI_INTERNAL_PC', ix(c=c)) for c in C}
GAR_UNIT = {p: v('L3.PRD61.GARANSI_PER_UNIT', ix(p=p)) + v('L3.PRD61.PELUANG_RECALL', ix(p=p)) * v('L3.PRD61.BIAYA_RECALL_UNIT', ix(p=p)) for p in P}
GAR_PAKAI = {p: v('L3.PRD61.GARANSI_PAKAI_PRODUK', ix(p=p)) for p in P}
GAR_PCT = {p: v('L2.E2.GARANSI_PCT', ix(p=p)) for p in P}
DSO = {c: v('L1.14.DSO', ix(c=c)) for c in C}

# ------------------------------------------------------------------ produksi (K-20..K-23)
LINI = {s: v('L3.PRD61.LINI_PUSAT', ix(s=s)) for s in S}
SHIFT = {s: v('L3.PRD61.SHIFT_PUSAT', ix(s=s)) for s in S}
JSH = {s: v('L3.PRD61.JAM_SHIFT_PUSAT', ix(s=s)) for s in S}
HENTI = {s: v('L3.PRD61.HENTI_PUSAT', ix(s=s)) for s in S}
LEWAT = {(p, s): txt('L2.E2.TIDAK_LEWAT', ix(p=p, s=s)).strip().upper() != 'YA' for p in P for s in S}
REJ = {(p, s): v('L3.PRD61.REJECT_PS', ix(p=p, s=s)) for p in P for s in S}
JMU = {(p, s): v('L3.PRD61.JAM_MESIN_UNIT_PS', ix(p=p, s=s)) for p in P for s in S}
JOU = {(p, s): v('L3.PRD61.JAM_ORANG_UNIT_PS', ix(p=p, s=s)) for p in P for s in S}
SH_CAD = {s: v('L2.E2.SHIFT_CADANGAN', ix(s=s)) for s in S}
SH_BIAYA = {s: v('L2.E2.BIAYA_SHIFT_DASAR', ix(s=s)) for s in S}
BASIS_UPAH = {s: txt('L2.E2.BASIS_UPAH', ix(s=s)).strip().upper() for s in S}
TARIF_JAM = v('L1.9.TARIF_JAM_HARIAN')
KAPN = v('L3.PRD61.KAP_NORMAL_PABRIK')
DIOJ = {p: v('L3.PRD61.DIO_JADI_PRODUK', ix(p=p)) for p in P}
HAPUS_PCT = {p: v('L3.PRD61.AFKIR_PRODUK', ix(p=p)) for p in P}
HARI_WIP = {p: v('L3.PRD61.HARI_WIP_PRODUK', ix(p=p)) for p in P}
USANG_J = {p: v('L3.PRD61.USANG_JADI', ix(p=p)) for p in P}
LUAS = {p: v('L2.E2.LUAS_PRODUK', ix(p=p)) for p in P}

# ------------------------------------------------------------------ bahan (K-24..K-28)
RESEP = {(p, m): F(0) for p in P for m in M}
RESEP[(UR, 'komponen lokal')] = v('L3.PRD61.RESEP_UNIT_LOKAL')
RESEP[(UR, 'kit terurai impor')] = v('L3.PRD61.RESEP_UNIT_KIT')
RESEP[(UR, 'cat dan bahan habis')] = v('L3.PRD61.RESEP_UNIT_CAT')
RESEP[(SC, 'suku cadang beli jadi')] = v('L3.PRD61.RESEP_SUKU_CADANG')
REWORK = {p: v('L3.PRD61.REWORK_PRODUK', ix(p=p)) for p in P}
SELISIH = {m: v('L3.PRD61.SELISIH_PAKAI_M', ix(m=m)) for m in M}
def harga_rp(m, t):
    if m == 'komponen lokal': return v('L3.PRD61.HARGA_KOMPONEN', '', t)
    if m == 'cat dan bahan habis': return v('L3.PRD61.HARGA_CAT', '', t)
    if m == 'suku cadang beli jadi': return v('L3.PRD61.HARGA_SUKU_CADANG_BELI', '', t)
    return F(0)
def harga_usd(m, t):
    if m == 'kit terurai impor':
        return v('L3.PRD61.HARGA_PABEAN_KIT', '', t) * (1 + v('L3.PRD61.TARIF_BEA_KIT', '', t))
    return F(0)
DIOB = {m: v('L3.PRD61.DIO_BAHAN_M', ix(m=m)) for m in M}
USANG_B = {m: v('L3.PRD61.USANG_BAHAN', ix(m=m)) for m in M}
EN_U = {(p, s): v('L3.PRD61.ENERGI_PS', ix(p=p, s=s, j=J[0])) for p in P for s in S}
H_EN = v('L3.PRD61.HARGA_LISTRIK', ix(j=J[0]))

# ------------------------------------------------------------------ pool (K-29..K-32)
POOL_DASAR = {G[3]: v('L3.PRD61.LISTRIK_POOL'), G[4]: v('L2.E2.POOL_AIR_DASAR'), G[5]: v('L3.PRD61.PEML_MESIN_POOL'),
              G[6]: v('L3.PRD61.PEML_BANGUNAN_POOL'), G[7]: v('L2.E2.POOL_RT_PABRIK_DASAR'), G[8]: v('L3.PRD61.MUTU_POOL'),
              G[9]: v('L3.PRD61.ASURANSI_POOL')}
POOL_TARIF = {G[3]: v('L2.E2.POOL_LISTRIK_TARIF'), G[4]: v('L2.E2.POOL_AIR_TARIF'), G[5]: v('L2.E2.POOL_PEML_MESIN_TARIF')}
POOL_VAR = {g: v('L2.E2.POOL_VAR_PCT', ix(g=g)) for g in G}
PBERSAMA = v('L3.PRD61.PORSI_BERSAMA_PABRIK')
BASIS_POOL = {G[0]: 'JO', G[1]: 'JO', G[2]: 'JM', G[3]: 'JM', G[4]: 'JM', G[5]: 'JM', G[6]: 'LUAS', G[7]: 'JO', G[8]: 'VOL', G[9]: 'JM'}

# ------------------------------------------------------------------ SDM (K-50..K-58)
HC = {k: v('L1.9.HC_DASAR', ix(k=k)) + v('L1.9.HC_KHUSUS', ix(k=k)) for k in K}
GP = {k: v('L1.9.GAJI_POKOK', ix(k=k)) for k in K}
TJ = {k: v('L1.9.TUNJANGAN', ix(k=k)) for k in K}
LEMBUR = {k: v('L1.9.LEMBUR_PCT', ix(k=k)) for k in K}
FTHR = {k: v('L1.9.FAKTOR_THR', ix(k=k)) for k in K}
FBON = {k: v('L1.9.FAKTOR_BONUS', ix(k=k)) for k in K}
BULAN_THR, BULAN_BON = int(v('L1.9.BULAN_THR')), int(v('L1.9.BULAN_BONUS'))
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
TBP = {pg: v(f'L1.9.TARIF_{pg}') for pg in PROG}
BBP = {pg: (v(f'L1.9.BATAS_{pg}') if raw(f'L1.9.BATAS_{pg}') not in (None, '') else None) for pg in PROG}
HBG, HBB = v('L1.9.HARI_BAYAR_GAJI'), v('L1.9.HARI_BAYAR_BPJS')
HAKR = v('L1.12.HARI_AKRUAL')
IMBAL = {t: v('L1.9.IMBALAN_KERJA', '', t) for t in T}
PESANGON = {t: v('L1.9.BAYAR_PESANGON', '', t) for t in T}
UKUR = {t: v('L1.9.UKUR_ULANG', '', t) for t in T}

# ------------------------------------------------------------------ lapis umum lain
GA_IDS = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
          'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
DEPT = mem('d')
GA_DASAR = {g: sum((v(f'L1.10.{g}_DASAR', ix(d=d)) for d in DEPT), F(0)) for g in GA_IDS}
KIRIM_U = {c: v('L1.8.KIRIM_UNIT', ix(c=c)) for c in C}
KOMISI = {c: v('L1.8.KOMISI_PCT', ix(c=c)) for c in C}
PROMOSI = v('L1.8.PROMOSI_DASAR')
LISTING = {t: {c: v('L1.8.LISTING', ix(c=c), t) for c in C} for t in T}
CKPN_PCT = {c: v('L1.14.CKPN_PCT', ix(c=c)) for c in C}
PKENA = {c: v('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
DPO_B, DPO_L = v('L1.14.DPO_BAHAN'), v('L1.14.DPO_LAIN')
TPPN, PMASUK = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN')
TPPH = v('L1.13.TARIF_PPH')
RUGI_FISKAL = v('L1.13.RUGI_FISKAL_AWAL')
BIAYA_BERSAMA = {t: v('L1.18.BIAYA_BERSAMA', '', t) * v('L1.18.PORSI_ENTITAS', '', t) for t in T}

AS = {}
for a in A:
    q = ix(a=a)
    AS[a] = dict(tuj=txt('L1.11.TUJUAN', q) or ATR[('a', a)].get('L1.11.TUJUAN', ''), umur=v('L1.11.UMUR', q),
                 sisa=v('L1.11.NILAI_SISA', q), tgl=txt('L1.11.TGL', q), siap=txt('L1.11.BULAN_SIAP', q),
                 h0=sa('L1.11.HARGA', q), ak0=sa('L1.11.AKUM', q), adp0=sa('L1.11.ADP', q),
                 lepas=txt('L1.11.BULAN_LEPAS', q))
    assert AS[a]['h0'] == v('L1.11.HARGA_AWAL', q) and AS[a]['ak0'] == v('L1.11.AKUM_AWAL', q), a
CAPEX = {(a, t): v('L1.11.CAPEX', ix(a=a), t) for a in A for t in T}
HASIL = {(a, t): v('L1.11.HASIL_JUAL', ix(a=a), t) for a in A for t in T}

SW = L_[0]
SW_TUJ = txt('L1.12.TUJUAN_SEWA', ix(l=SW)) or ATR[('l', SW)].get('L1.12.TUJUAN_SEWA', '')
SW_MULAI, SW_MASA, SW_DISK = txt('L1.12.MULAI_SEWA', ix(l=SW)), int(v('L1.12.MASA_SEWA', ix(l=SW))), v('L1.12.DISKONTO', ix(l=SW))
SW_BAYAR = {t: v('L1.12.BAYAR_SEWA', ix(l=SW), t) for t in T}
PREPAID_BAYAR = {t: v('L1.12.PREPAID_BAYAR', '', t) for t in T}
MASA_MANFAAT = int(v('L1.12.MASA_MANFAAT'))
SISA_MASA_AWAL = v('L1.12.SISA_MASA_AWAL')

KI, RK = FAS[0], FAS[1]
BUNGA = {f: v('L1.12.BUNGA_PCT', ix(f=f)) for f in FAS}
CAIR = {t: v('L1.12.CAIR', ix(f=KI), t) for t in T}
ANGS = {t: v('L1.12.ANGSURAN', ix(f=KI), t) for t in T}
PLAFON, KAS_MIN = v('L1.12.PLAFON', ix(f=RK)), v('L1.12.KAS_MIN')
SETOR_MODAL = {t: v('L1.13.SETOR_MODAL', '', t) for t in T}
DIVIDEN = {t: v('L1.13.DIVIDEN', '', t) for t in T}
KOREKSI = {t: v('L1.13.KOREKSI', '', t) for t in T}
PPH25 = {t: v('L1.13.PPH25', '', t) for t in T}
PPH29 = {t: v('L1.13.BAYAR_PPH29', '', t) for t in T}
PDPT_BUNGA = {t: v('L1.15.PDPT_BUNGA', '', t) for t in T}
LAIN_LAIN = {t: v('L1.15.LAIN_LAIN', '', t) for t in T}
PROV_BEBAN = {t: v('L1.12.PROVISI_BEBAN', '', t) for t in T}
PROV_PAKAI = {t: v('L1.12.PROVISI_PAKAI', '', t) for t in T}
UM_PEL = {t: sum((v('L1.14.UM_PELANGGAN', ix(c=c), t) for c in C), F(0)) for t in T}
UM_PEM = {t: v('L1.14.UM_PEMASOK', '', t) for t in T}
PTANG = {t: v('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) for t in T}

# ================================================================== HITUNG
# ---- penjualan per produk × kanal
REV = {}
for t in T:
    d = {}
    for p in P:
        for c in C:
            vol = VOL[t][(p, c)]; kot = vol * HRG[t][(p, c)]
            pot = kot * INS[t][(p, c)]; kl = kot * KLM[(p, c)]
            ret = RET[(p, c)] * (kot - pot)
            neto = kot - pot - kl - ret
            png = neto * PPNBM[p] * (1 - PORSI_INT[c])
            d[(p, c)] = dict(vol=vol, harga=HRG[t][(p, c)], kot=kot, pot=pot, kl=kl, ret=ret, neto=neto, ppnbm=png,
                             uret=vol * RET[(p, c)])
    REV[t] = d
JUAL = {t: {p: sum(VOL[t][(p, c)] for c in C) for p in P} for t in T}

# ---- rencana barang jadi (K-23) dan alur unit (K-21a)
PR = {t: {} for t in T}
for p in P:
    awal = sa('L2.E2.STOK_JADI_UNIT', ix(p=p))
    for i, t in enumerate(T):
        target = JUAL[nxt(i)][p] * DIOJ[p] / DAYS[t]
        hapus = awal * HAPUS_PCT[p]
        prod = max(F(0), JUAL[t][p] + target + hapus - awal)
        akhir = awal + prod - JUAL[t][p] - hapus
        fh, uin, uout = {}, {}, {}
        for k_, s in enumerate(S):
            f_ = F(1)
            for s2 in S[k_:]:
                if LEWAT[(p, s2)]: f_ *= 1 - REJ[(p, s2)]
            fh[s] = f_
            uin[s] = prod / f_ if LEWAT[(p, s)] else F(0)
            uout[s] = uin[s] * (1 - REJ[(p, s)]) if LEWAT[(p, s)] else F(0)
        inp = prod / fh[S[0]]
        PR[t][p] = dict(awal=awal, jual=JUAL[t][p], target=target, hapus=hapus, prod=prod, akhir=akhir, fh=fh,
                        uin=uin, uout=uout, inp=inp)
        awal = akhir

# ---- kapasitas, jam, shift (K-20, K-22, K-22a)
CAP = {}
for t in T:
    hk = HK[t]
    avail = {s: hk * SHIFT[s] * JSH[s] * LINI[s] * (1 - HENTI[s]) for s in S}
    jm_ps = {(p, s): PR[t][p]['uin'][s] * JMU[(p, s)] for p in P for s in S}
    jo_ps = {(p, s): PR[t][p]['uin'][s] * JOU[(p, s)] for p in P for s in S}
    jm_s = {s: sum(jm_ps[(p, s)] for p in P) for s in S}
    jo_s = {s: sum(jo_ps[(p, s)] for p in P) for s in S}
    util = {s: (jm_s[s] / avail[s] if avail[s] else F(0)) for s in S}
    umax = max(util.values())
    fs = min(F(1), umax / KAPN)
    jm_p = {p: sum(jm_ps[(p, s)] for s in S) for p in P}
    jo_p = {p: sum(jo_ps[(p, s)] for s in S) for p in P}
    satu = {s: hk * JSH[s] * LINI[s] * (1 - HENTI[s]) for s in S}
    kurang = {s: max(F(0), jm_s[s] - avail[s]) for s in S}
    shift = {}
    for s in S:
        if SH_CAD[s] == 0 or satu[s] == 0: shift[s] = 0
        else: shift[s] = min(int(SH_CAD[s]), math.ceil(kurang[s] / satu[s]))
    bshift = {s: shift[s] * SH_BIAYA[s] * IUPAH[t] * SKU[t] for s in S}
    CAP[t] = dict(hk=hk, avail=avail, jm_ps=jm_ps, jo_ps=jo_ps, jm_s=jm_s, jo_s=jo_s, util=util, umax=umax, fs=fs,
                  jm_p=jm_p, jo_p=jo_p, satu=satu, kurang=kurang, shift=shift, bshift=bshift)

# ---- bahan (K-25..K-27a)
USE = {t: {} for t in T}
for t in T:
    for p in P:
        for m in M:
            USE[t][(p, m)] = PR[t][p]['inp'] * (1 - REWORK[p]) * RESEP[(p, m)] * (1 + SELISIH[m])
BH = {t: {} for t in T}
for m in M:
    sq, sv = sa('L2.E2.STOK_UNIT', ix(m=m)), sa('L2.E2.SALDO_BAHAN', ix(m=m))
    cad0 = sa('L2.E2.CAD_USANG_BAHAN', ix(m=m))
    for i, t in enumerate(T):
        use = sum(USE[t][(p, m)] for p in P)
        use_n = sum(USE[nxt(i)][(p, m)] for p in P)
        target = use_n * DIOB[m] / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (harga_rp(m, t) + harga_usd(m, t) * KURS[t]) * SKB[t]
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        eq, ev = sq + beli - use, sv + beli_rp - use_rp
        cad = ev * USANG_B[m]
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                        use_rp=use_rp, eq=eq, ev=ev, cad0=cad0, cad=cad, usd=harga_usd(m, t))
        sq, sv, cad0 = eq, ev, cad

# ---- aset tetap (K-60..K-63), sewa (K-64), dibayar di muka (K-65)
FA = {t: {} for t in T}
for a in A:
    x = AS[a]; harga, akum, adp = x['h0'], x['ak0'], x['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=CAPEX[(a, t)], peny=F(0), pindah=F(0),
                 hasil=HASIL[(a, t)], laba=F(0))
        adp += d['capex']
        if x['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if x['lepas'] == t:
            d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
        else:
            start = x['tgl'] or x['siap']
            if harga > 0 and start and x['umur'] and mi(start) <= mi(t) < mi(start) + int(x['umur']):
                d['peny'] = (harga - x['sisa']) / x['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=x['tuj'])
        FA[t][a] = d
rr = SW_DISK / 12
BAYAR_TETAP = SW_BAYAR[SW_MULAI]
PV = BAYAR_TETAP * (1 - (1 + rr) ** (-SW_MASA)) / rr * (1 + rr)
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', ix(l=SW)), sa('L1.12.ROU', ix(l=SW))
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        if t == SW_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rr; liab += d['bunga']
        d['bayar'] = SW_BAYAR[t]; liab -= d['bayar']
        d['peny'] = PV / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa_awal = pre0
for i, t in enumerate(T):
    cic = pre0 / (SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT)
    am0 = min(cic, sisa_awal); sisa_awal -= am0
    amort = am0
    for tb in T:
        if PREPAID_BAYAR[tb] and mi(tb) <= mi(t) < mi(tb) + MASA_MANFAAT:
            amort += PREPAID_BAYAR[tb] / MASA_MANFAAT
    bayar = PREPAID_BAYAR[t]
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, am0=am0, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# ---- SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}
bon_b = {k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K}
UPAH_VAR = {}
for t in T:
    nmon = int(t[-2:])
    # K-33 bagian 1 / K-52: upah jam harian stasiun JAM + borongan (tidak ada); tanpa biaya shift
    uv = {}
    for p in P:
        x_ = F(0)
        for s in S:
            if BASIS_UPAH[s] == 'JAM': x_ += CAP[t]['jo_ps'][(p, s)] * TARIF_JAM
        uv[p] = x_ * IUPAH[t] * SKU[t]
    UPAH_VAR[t] = uv
    shift_tot = sum(CAP[t]['bshift'].values())
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t] * SKU[t]
        gaji = HC[k] * dasar * (1 + LEMBUR[k])
        harian = (sum(uv.values()) + shift_tot) if k == 'LANGSUNG' else F(0)
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        bp = {pg: HC[k] * (min(dasar, BBP[pg]) if BBP[pg] is not None else dasar) * TBP[pg] for pg in PROG}
        bpjs = sum(bp.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=tot, ug=ug, ub=ub,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ---- biaya produksi (K-28..K-35a)
CO = {t: {} for t in T}
wip_b = {p: sa('L2.E2.SALDO_WIP', ix(p=p)) for p in P}
fgv_b = {p: sa('L2.E2.SALDO_JADI', ix(p=p)) for p in P}
cadj_b = {p: sa('L2.E2.CAD_USANG_JADI', ix(p=p)) for p in P}
for t in T:
    I = IINF[t]; cap = CAP[t]
    en = {p: sum(PR[t][p]['uout'][s] * EN_U[(p, s)] for s in S) * H_EN * I * SKE[t] for p in P}
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SW_TUJ == 'PABRIK' else 0)
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PBERSAMA, G[1]: SD[t]['STAF_PABRIK']['tot'] * PBERSAMA,
            G[2]: peny_pabrik * PBERSAMA}
    for g, d0 in POOL_DASAR.items():
        pool[g] = d0 * I * (SKE[t] if g == G[3] else 1)
    jm_tot = sum(cap['jm_p'].values())
    keg = {g: POOL_TARIF.get(g, F(0)) * jm_tot * I * (SKE[t] if g == G[3] else 1) for g in G}
    basis = {}
    for g in G:
        b = BASIS_POOL[g]
        basis[g] = cap['jo_p'] if b == 'JO' else cap['jm_p'] if b == 'JM' else LUAS if b == 'LUAS' else {p: PR[t][p]['prod'] for p in P}
    var = {g: pool[g] * POOL_VAR[g] for g in G}
    tet = {g: pool[g] - var[g] for g in G}
    serap = {g: tet[g] * cap['fs'] for g in G}
    idle = sum(tet[g] - serap[g] for g in G)
    alok = {p: {g: (var[g] + serap[g]) * basis[g][p] / sum(basis[g].values()) for g in G} for p in P}
    kegp = {p: sum(keg.values()) * cap['jm_p'][p] / jm_tot for p in P}
    # upah langsung (K-33)
    Lk = SD[t]['LANGSUNG']
    shift_p = {p: sum((cap['bshift'][s] * cap['jm_ps'][(p, s)] / cap['jm_s'][s]) if cap['jm_s'][s] else F(0) for s in S) for p in P}
    sisa = Lk['tot'] * PBERSAMA - (sum(UPAH_VAR[t].values()) + sum(cap['bshift'].values()))
    jo_tot = sum(cap['jo_p'].values())
    upah = {p: dict(var=UPAH_VAR[t][p], shift=shift_p[p], sisa=sisa * cap['jo_p'][p] / jo_tot) for p in P}
    for p in P: upah[p]['tot'] = upah[p]['var'] + upah[p]['shift'] + upah[p]['sisa']
    for p in P:
        bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M)
        ovh = sum(alok[p].values()) + kegp[p]
        biaya = bahan + upah[p]['tot'] + en[p] + ovh
        wip1 = biaya * HARI_WIP[p] / DAYS[t]
        sel = biaya + wip_b[p] - wip1
        r_ = PR[t][p]
        den = r_['awal'] + r_['prod']
        cpp = (fgv_b[p] + sel) / den if den else F(0)
        hpp = r_['jual'] * cpp; afk = r_['hapus'] * cpp
        fg1 = fgv_b[p] + sel - hpp - afk
        cadj = fg1 * USANG_J[p]
        CO[t][p] = dict(bahan=bahan, upah=upah[p], en=en[p], alok=alok[p], kegp=kegp[p], ovh=ovh, biaya=biaya, wip0=wip_b[p],
                        wip1=wip1, sel=sel, fg0=fgv_b[p], cpp=cpp, hpp=hpp, afk=afk, fg1=fg1, cadj0=cadj_b[p], cadj=cadj)
        wip_b[p] = wip1; fgv_b[p] = fg1; cadj_b[p] = cadj
    cadb = sum(BH[t][m]['cad'] for m in M); cadb0 = sum(BH[t][m]['cad0'] for m in M)
    usang = (cadb - cadb0) + sum(CO[t][p]['cadj'] - CO[t][p]['cadj0'] for p in P)
    CO[t]['_'] = dict(pool=pool, keg=keg, jm_tot=jm_tot, var=var, tet=tet, serap=serap, idle=idle, basis=basis, sisa=sisa,
                      jo_tot=jo_tot, peny_pabrik=peny_pabrik, usang=usang, cadb=cadb, cadb0=cadb0)

# ---- engine: garansi, insentif/retur terutang, hak pengembalian, PPnBM (K-13a, K-13b, K-16a, K-16b)
EN = {t: {} for t in T}
gar_b = {p: sa('L2.E2.SALDO_GARANSI', ix(p=p)) for p in P}
hak_b = {p: sa('L2.E2.ASET_HAK', ix(p=p)) for p in P}
for t in T:
    D = DAYS[t]
    for p in P:
        ins = sum(REV[t][(p, c)]['pot'] for c in C); ret = sum(REV[t][(p, c)]['ret'] for c in C)
        neto = sum(REV[t][(p, c)]['neto'] for c in C)
        liab_d = ins * HARI_INS[p] / D; liab_r = ret * HARI_RET[p] / D
        uret = sum(REV[t][(p, c)]['uret'] for c in C)
        hak = uret * CO[t][p]['cpp'] * HAK_PCT[p] * HARI_RET[p] / D
        bhak = hak_b[p] - hak
        bgar = JUAL[t][p] * GAR_UNIT[p] + neto * GAR_PCT[p]
        pakai = gar_b[p] * GAR_PAKAI[p]
        gar1 = gar_b[p] + bgar - pakai
        png = sum(REV[t][(p, c)]['ppnbm'] for c in C)
        utang_pb = png * HARI_PPNBM[p] / D
        piut_pb = sum(REV[t][(p, c)]['ppnbm'] * DSO[c] for c in C) / D
        EN[t][p] = dict(ins=ins, ret=ret, liab_d=liab_d, liab_r=liab_r, bruto=liab_d + liab_r, uret=uret, hak0=hak_b[p], hak=hak,
                        bhak=bhak, bgar=bgar, gar0=gar_b[p], pakai=pakai, gar=gar1, png=png, utang_pb=utang_pb, piut_pb=piut_pb)
        gar_b[p] = gar1; hak_b[p] = hak

# ---- neraca pembuka
def open_bs():
    piut = sum(sa('L1.14.PIUTANG', ix(c=c)) for c in C); ck = sum(sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C)
    pers = (sum(sa('L2.E2.SALDO_BAHAN', ix(m=m)) - sa('L2.E2.CAD_USANG_BAHAN', ix(m=m)) for m in M)
            + sum(sa('L2.E2.SALDO_WIP', ix(p=p)) + sa('L2.E2.SALDO_JADI', ix(p=p)) - sa('L2.E2.CAD_USANG_JADI', ix(p=p)) for p in P))
    aol = sum(sa('L2.E2.PIUTANG_BRUTO', ix(p=p)) + sa('L2.E2.ASET_HAK', ix(p=p)) + sa('L2.E2.PIUTANG_PPNBM', ix(p=p)) for p in P)
    lol = sum(sa('L2.E2.SALDO_GARANSI', ix(p=p)) + sa('L2.E2.LIAB_DISKON', ix(p=p)) + sa('L2.E2.LIAB_RETUR', ix(p=p))
              + sa('L2.E2.UTANG_PPNBM', ix(p=p)) for p in P)
    mka = piut - ck + pers + aol + sa('L1.12.PREPAID_SALDO')
    mkl = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sa('L1.12.AKRUAL')
           + sum(sa('L1.9.UTANG_THR', ix(k=k)) + sa('L1.9.UTANG_GAJI', ix(k=k)) + sa('L1.9.UTANG_BPJS', ix(k=k)) + sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K)
           + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI') + lol)
    fa = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
    aset = sa('L1.15.KAS') + mka + fa + sa('L1.12.ROU', ix(l=SW)) + sa('L1.13.PAJAK_TANGGUHAN_SALDO')
    liab = mkl + sum(sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS) + sa('L1.12.LIAB_SEWA', ix(l=SW))
    ek = sa('L1.13.MODAL') + sa('L1.13.SALDO_LABA') + sa('L1.13.AKUM_OCI')
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, aol=aol, lol=lol, pers=pers)
OPEN = open_bs()

# ---- lapis umum per bulan
R = {}
st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C}, imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', ix(f=KI)), rk=sa('L1.12.PINJAMAN', ix(f=RK)),
          modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), ptang=sa('L1.13.PAJAK_TANGGUHAN_SALDO'))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; rv_ = REV[t]
    neto_c = {c: sum(rv_[(p, c)]['neto'] for p in P) for c in C}
    pend = sum(neto_c.values())                                   # afal nol (K-15)
    hpp_p = sum(CO[t][p]['hpp'] for p in P); afk = sum(CO[t][p]['afk'] for p in P); idle = CO[t]['_']['idle']
    bgar = sum(EN[t][p]['bgar'] for p in P); bhak = sum(EN[t][p]['bhak'] for p in P); usang = CO[t]['_']['usang']
    hpp = hpp_p + idle + afk + bgar + bhak + usang
    vol_c = {c: sum(VOL[t][(p, c)] for p in P) for c in C}
    kirim = sum(vol_c[c] * KIRIM_U[c] for c in C)
    komisi = sum(neto_c[c] * KOMISI[c] for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING[t].values())
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'JUAL') + (LS[t]['peny'] if SW_TUJ == 'JUAL' else 0)
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck
    ga = {g: GA_DASAR[g] * I for g in GA_IDS}; ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == 'UMUM') + (LS[t]['peny'] if SW_TUJ == 'UMUM' else 0)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL[t] + PP[t]['amort'] + BIAYA_BERSAMA[t]
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    lain = laba_lepas + LAIN_LAIN[t] - PROV_BEBAN[t]
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
    bunga_ki = st['ki'] * BUNGA[KI] / 12; bunga_rk = st['rk'] * BUNGA[RK] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA[t]
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI[t]
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    ptang_b = st['ptang'] - PTANG[t]
    lb = lsp - pph - ptang_b
    oci = -UKUR[t]
    # PPN
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(CO[t]['_']['pool'][g] + CO[t]['_']['keg'][g] for g in G[3:])
    energi = sum(CO[t][p]['en'] for p in P)
    ovh_tunai = pool_tunai + energi
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph_akhir = st['pph'] + pph - PPH25[t] - PPH29[t]
    # modal kerja
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + ovh_tunai) * HAKR / D
    imb = st['imb'] + IMBAL[t] - PESANGON[t] + UKUR[t]
    prov = st['prov'] + PROV_BEBAN[t] - PROV_PAKAI[t]
    pers_b = sum(BH[t][m]['ev'] for m in M); pers_w = sum(CO[t][p]['wip1'] for p in P); pers_j = sum(CO[t][p]['fg1'] for p in P)
    cadb = CO[t]['_']['cadb']; cadj = sum(CO[t][p]['cadj'] for p in P)
    pers = pers_b + pers_w + pers_j - cadb - cadj
    aol = sum(EN[t][p]['bruto'] + EN[t][p]['hak'] + EN[t][p]['piut_pb'] for p in P)
    lol = sum(EN[t][p]['gar'] + EN[t][p]['liab_d'] + EN[t][p]['liab_r'] + EN[t][p]['utang_pb'] for p in P)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + UM_PEM[t] + PP[t]['akhir']
    mkl = ub + ul + UM_PEL[t] + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lol
    # arus kas (K-103)
    op = lb + peny_tot + ptang_b - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - UKUR[t]
    # catatan: + penyesuaian pengukuran kembali = -UKUR (UKUR menaikkan liabilitas tanpa kas; nol di masukan ini)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex
    fin0 = CAIR[t] - ANGS[t] - LS[t]['pokok'] + SETOR_MODAL[t] - DIVIDEN[t]
    kas_pre = st['kas'] + op + inv + fin0
    if kas_pre < KAS_MIN: rv = min(KAS_MIN - kas_pre, PLAFON - st['rk'])
    else: rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv; kas = kas_pre + rv
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + CAIR[t] - ANGS[t]; rk = st['rk'] + rv
    sl = st['sl'] + lb - DIVIDEN[t]; modal = st['modal'] + SETOR_MODAL[t]; akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + PTANG[t]
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, pend=pend, hpp_p=hpp_p, afk=afk, idle=idle, bgar=bgar, bhak=bhak, usang=usang, hpp=hpp,
                vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, piut=piut, ckpn=ckpn, bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, lain=lain,
                ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp,
                pkp=pkp, pph_ytd=pph_ytd, pph=pph, ptang_b=ptang_b, lb=lb, oci=oci, ppn_k=ppn_k, beli_b=beli_b,
                pool_tunai=pool_tunai, energi=energi, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m,
                setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul,
                akr=akr, imb=imb, prov=prov, pers_b=pers_b, pers_w=pers_w, pers_j=pers_j, cadb=cadb, cadj=cadj, pers=pers,
                aol=aol, lol=lol, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'],
                op=op, hasil=hasil, inv=inv, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki0=st['ki'], rk0=st['rk'], ki=ki, rk=rk, sl0=st['sl'], sl=sl, modal=modal,
                akum_oci=akum_oci, aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'],
                ptang=PTANG[t])
    st.update(kas=kas, ckpn=ckpn, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl, modal=modal, oci=akum_oci,
              prov=prov, ptang=PTANG[t])
    prev = dict(mka=mka, mkl=mkl)

# ================================================================== PEMERIKSAAN
CHECK = {}
def _chk():
    out = {}
    tb_sum = sum(TB0.values())
    out['tb_awal_nol'] = tb_sum
    out['neraca_pembuka'] = OPEN['aset'] - OPEN['liab'] - OPEN['ek']
    for t in T:
        x = R[t]
        out[f'{t} neraca'] = x['aset'] - x['liab'] - x['ek']
        out[f'{t} kas'] = x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']
        # pool habis teralokasi + idle
        c_ = CO[t]['_']
        tot_pool = sum(c_['pool'].values()) + sum(c_['keg'].values())
        out[f'{t} pool'] = tot_pool - sum(CO[t][p]['ovh'] for p in P) - c_['idle']
        out[f'{t} upah'] = SD[t]['LANGSUNG']['tot'] - sum(CO[t][p]['upah']['tot'] for p in P)
        for m in M:
            b = BH[t][m]; out[f'{t} bahan {m}'] = b['ev'] - b['eq'] * b['avg']
        for p in P:
            c = CO[t][p]; r_ = PR[t][p]
            out[f'{t} jadi {p}'] = c['fg1'] - r_['akhir'] * c['cpp']
            e = EN[t][p]; out[f'{t} garansi {p}'] = e['gar0'] + e['bgar'] - e['pakai'] - e['gar']
            out[f'{t} bruto {p}'] = e['bruto'] - e['liab_d'] - e['liab_r']
    return out
CHECK = _chk()

# kas metode langsung (pemeriksaan independen terhadap arus kas tidak langsung)
def _kas_langsung():
    out = {}
    prv = dict(piut=sum(sa('L1.14.PIUTANG', ix(c=c)) for c in C), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'),
               akr=sa('L1.12.AKRUAL'), ug={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, ubp={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
               ppb=sum(sa('L2.E2.PIUTANG_PPNBM', ix(p=p)) for p in P), upb=sum(sa('L2.E2.UTANG_PPNBM', ix(p=p)) for p in P),
               kas=sa('L1.15.KAS'))
    q = TPPN * PMASUK
    for t in T:
        x = R[t]
        png = sum(EN[t][p]['png'] for p in P)
        ppb = sum(EN[t][p]['piut_pb'] for p in P); upb = sum(EN[t][p]['utang_pb'] for p in P)
        sdm = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - prv['ug'][k]) + SD[t][k]['bpjs'] - (SD[t][k]['ub'] - prv['ubp'][k])
                  + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
        masuk = (sum(x['neto_c'][c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(x['piut'].values()) - prv['piut'])
                 + png - (ppb - prv['ppb']) + PDPT_BUNGA[t] + x['hasil'] + LAIN_LAIN[t] + CAIR[t] + SETOR_MODAL[t] + max(F(0), x['rv']))
        keluar = (x['beli_b'] * (1 + q) - (x['ub'] - prv['ub']) + x['dasar_lain'] * (1 + q) - (x['ul'] - prv['ul']) - (x['akr'] - prv['akr'])
                  + x['komisi'] + sdm + PESANGON[t] + PP[t]['bayar'] + x['capex'] * (1 + q) + LS[t]['bayar'] + x['bunga_ki'] + x['bunga_rk']
                  + ANGS[t] + x['setor'] + PPH25[t] + PPH29[t] + DIVIDEN[t] + sum(EN[t][p]['pakai'] for p in P)
                  + png - (upb - prv['upb']) + BIAYA_BERSAMA[t] + PROV_PAKAI[t] + max(F(0), -x['rv']))
        kas = prv['kas'] + masuk - keluar
        out[f'{t} kas langsung'] = kas - x['kas']
        prv = dict(piut=sum(x['piut'].values()), ub=x['ub'], ul=x['ul'], akr=x['akr'], ug={k: SD[t][k]['ug'] for k in K},
                   ubp={k: SD[t][k]['ub'] for k in K}, ppb=ppb, upb=upb, kas=x['kas'])
    return out
CHECK.update(_kas_langsung())

if __name__ == '__main__':
    for k_, x in CHECK.items():
        print(f'{k_:40s} {float(x): .6f}')
    for t in T:
        print(t, 'shift', CAP[t]['shift'], 'util', {s: round(float(u), 4) for s, u in CAP[t]['util'].items()},
              'fs', float(CAP[t]['fs']), 'rv', float(R[t]['rv']), 'kas', float(R[t]['kas']), 'lb', float(R[t]['lb']))
