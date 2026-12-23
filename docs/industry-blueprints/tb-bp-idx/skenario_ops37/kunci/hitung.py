# Hitung tangan KUNCI OPS-37 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-37 dan masukan/*.csv.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops41/hitung.py (contoh yang diizinkan) dengan membaca ulang tiap K-nn;
# bagian B, C, E, dan K-52 ditulis dari KEBIJAKAN OPS-37. Semua angka masukan dibaca dari CSV, tidak diketik ulang.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-37'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ MASUKAN
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in rd(MAS + '/anggota.csv'):
    ANG.setdefault(r['dimensi'], []).append(r['anggota'])
    ATR[(r['dimensi'], r['anggota'])] = dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv)
V, C, M, G, K, A, FAS, DEPT = (ANG[d] for d in 'vcmgkafd')
SEWA, = ANG['l']
KD, OS, MB = C
SOLAR, BAN, OLI = M
KELOMPOK = {m: ATR[('m', m)]['L3.OPS37.KELOMPOK_INPUT'] for m in M}
ISI = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd(MAS + '/isian.csv')}
IDS = {k[0] for k in ISI}
PAKAI_ID = set()
def raw(id_, idx='', t=None):
    PAKAI_ID.add(id_)
    if t is not None and (id_, idx, t) in ISI: return ISI[(id_, idx, t)]     # periode menimpa '*' (K-04)
    return ISI.get((id_, idx, '*'))
def g_(id_, idx='', t=None):                                                 # angka; kosong = nol
    x = raw(id_, idx, t)
    return F(x) if x not in (None, '') else F(0)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def vc(id_, v, c, t): return g_(id_, ix(v=v, c=c), t)
def gv(id_, v, t): return g_(id_, ix(v=v), t)
assert not any(i.startswith('L1.17.') for i in IDS)                          # skenario kosong (K-08)
SA = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def sa(id_, idx=''): return SA.get((id_, idx), F(0))
VC = [(v, c) for v in V for c in C]
LIBUR = {t: g_('L1.1.HARI_LIBUR', '', t) for t in T}
INFL = [g_('L1.1.INFLASI', '', t) for t in T]
NAIK_UPAH = [g_('L1.1.NAIK_UPAH', '', t) for t in T]

# pool (K-29)
assert len(G) == 9 and G[2] == 'penyusutan armada'
BASIS = ['orang', 'orang', 'unit', 'unit', 'unit', 'unit', 'unit', 'unit', 'orang']
POOL_BASIS = dict(zip(G, BASIS))
POOL_DASAR = {G[4]: g_('L2.E6.POOL_IZIN_DASAR'), G[5]: g_('L2.E6.POOL_BENGKEL_DASAR'), G[6]: g_('L2.E6.POOL_TELEMATIKA_DASAR'),
              G[7]: g_('L2.E6.POOL_UTILITAS_DASAR'), G[8]: g_('L2.E6.POOL_RT_DASAR')}
POOL_TARIF = {G[5]: [g_('L2.E6.POOL_BENGKEL_TARIF', '', t) for t in T], G[7]: [g_('L2.E6.POOL_UTILITAS_TARIF', '', t) for t in T]}
POOL_VAR = {p: g_('L2.E6.POOL_VAR_PCT', ix(g=p)) for p in G}
PREMI_UNIT = {v: gv('L2.E6.PREMI_UNIT_TAHUN', v, None) for v in V}
KAPN = g_('L2.E6.KAP_NORMAL'); PORSI_BERSAMA = g_('L2.E6.PORSI_BERSAMA')
assert PORSI_BERSAMA == 1 and KAPN != 0

# aset kelolaan engine (K-28..K-28b)
DOCK_BAYAR, DOCK_INTERVAL, DOCK_SISA = {}, {}, {}
assert not {'L2.E6.DOCKING_BAYAR', 'L2.E6.INTERVAL_DOCKING', 'L2.E6.DOCKING_SISA_UMUR'} & IDS
DOCK0 = {v: sa('L2.E6.DOCKING_SALDO', ix(v=v)) for v in V}
HARGA_BELI_UNIT = {v: gv('L2.E6.HARGA_UNIT', v, None) for v in V}
UMUR_EKONOMIS = {v: gv('L2.E6.UMUR_UNIT', v, None) for v in V}
UNIT_SISA_UMUR = {v: gv('L2.E6.UNIT_SISA_UMUR', v, None) for v in V if raw('L2.E6.UNIT_SISA_UMUR', ix(v=v))}
KELOLA0 = {v: sa('L2.E6.UNIT_KELOLA', ix(v=v)) for v in V}
NB0 = {v: sa('L2.E6.ASET_UNIT_SALDO', ix(v=v)) for v in V}
LEPAS_KELOLA = {(v, t): gv('L2.E6.UNIT_LEPAS_KELOLA', v, t) for v in V for t in T}
HARGA_JUAL_LEPAS = {v: gv('L2.E6.HASIL_LEPAS_UNIT', v, None) for v in V}

# SDM (K-50..K-57)
def kk(id_): return {k: g_(id_, ix(k=k)) for k in K}
HC, GP, TJ, LEMBUR, FTHR, FBON = (kk('L1.9.' + s) for s in ('HC_DASAR', 'GAJI_POKOK', 'TUNJANGAN', 'LEMBUR_PCT', 'FAKTOR_THR', 'FAKTOR_BONUS'))
BULAN_THR, BULAN_BONUS = int(g_('L1.9.BULAN_THR')), int(g_('L1.9.BULAN_BONUS'))
TKES, BKES, TJHT, TJKK, TJKM, TJP, BJP = (g_('L1.9.' + s) for s in ('TARIF_KES', 'BATAS_KES', 'TARIF_JHT', 'TARIF_JKK', 'TARIF_JKM', 'TARIF_JP', 'BATAS_JP'))
assert not {'L1.9.BATAS_JHT', 'L1.9.BATAS_JKK', 'L1.9.BATAS_JKM', 'L1.9.HC_KHUSUS'} & IDS
HBG, HBB, HAKR = g_('L1.9.HARI_BAYAR_GAJI'), g_('L1.9.HARI_BAYAR_BPJS'), g_('L1.12.HARI_AKRUAL')
TARIF_JAM = g_('L1.9.TARIF_JAM_HARIAN')
def pt_(id_, idx=''): return {t: g_(id_, idx, t) for t in T}
IMBAL_T, PESANGON, UKUR_ULANG = pt_('L1.9.IMBALAN_KERJA'), pt_('L1.9.BAYAR_PESANGON'), pt_('L1.9.UKUR_ULANG')

# beban (K-40..K-45)
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA = {('L1.10.' + s + '_DASAR', d): g_('L1.10.' + s + '_DASAR', ix(d=d)) for s in GA_ID for d in DEPT
      if g_('L1.10.' + s + '_DASAR', ix(d=d))}
BERSAMA_T, PORSI_ENTITAS = pt_('L1.18.BIAYA_BERSAMA'), g_('L1.18.PORSI_ENTITAS')
PROMOSI = g_('L1.8.PROMOSI_DASAR')
LISTING_T = {(c, t): g_('L1.8.LISTING', ix(c=c), t) for c in C for t in T}
KIRIM_UNIT = {c: g_('L1.8.KIRIM_UNIT', ix(c=c)) for c in C}
KOMISI_PCT = {c: g_('L1.8.KOMISI_PCT', ix(c=c)) for c in C}
BEBAN_JUAL_LAIN = {c: [g_('L2.E6.BEBAN_JUAL_LAIN', ix(c=c), t) for t in T] for c in C}
CKPN_PCT = {c: g_('L1.14.CKPN_PCT', ix(c=c)) for c in C}
DSO = {c: g_('L1.14.DSO', ix(c=c)) for c in C}
DPO_B, DPO_L = g_('L1.14.DPO_BAHAN'), g_('L1.14.DPO_LAIN')
UM_PELANGGAN = {c: [g_('L1.14.UM_PELANGGAN', ix(c=c), t) for t in T] for c in C}
UM_PEMASOK = [g_('L1.14.UM_PEMASOK', '', t) for t in T]

# aset register, sewa, dibayar di muka, provisi, pendanaan, pajak
AS = {}
for a_ in A:
    q_ = ix(a=a_)
    tuj_ = raw('L1.11.TUJUAN', q_); assert tuj_ == ATR[('a', a_)]['L1.11.TUJUAN']
    AS[a_] = (tuj_, g_('L1.11.UMUR', q_), g_('L1.11.NILAI_SISA', q_), raw('L1.11.TGL', q_), g_('L1.11.HARGA_AWAL', q_), g_('L1.11.AKUM_AWAL', q_))
    assert AS[a_][4] == sa('L1.11.HARGA', q_) and AS[a_][5] == sa('L1.11.AKUM', q_) and sa('L1.11.ADP', q_) == 0
CAPEX = {(a_, t): g_('L1.11.CAPEX', ix(a=a_), t) for a_ in A for t in T}
SIAP = {a_: raw('L1.11.BULAN_SIAP', ix(a=a_)) for a_ in A if raw('L1.11.BULAN_SIAP', ix(a=a_))}
LEPAS = {a_: raw('L1.11.BULAN_LEPAS', ix(a=a_)) for a_ in A if raw('L1.11.BULAN_LEPAS', ix(a=a_))}
HASIL = {(a_, t): g_('L1.11.HASIL_JUAL', ix(a=a_), t) for a_ in A for t in T}
_l = ix(l=SEWA)
SEWA_TUJUAN, SEWA_MULAI, SEWA_MASA, SEWA_DISK = raw('L1.12.TUJUAN_SEWA', _l), raw('L1.12.MULAI_SEWA', _l), int(g_('L1.12.MASA_SEWA', _l)), g_('L1.12.DISKONTO', _l)
SEWA_BAYAR_T = pt_('L1.12.BAYAR_SEWA', _l); SEWA_BAYAR = SEWA_BAYAR_T[SEWA_MULAI]
assert sa('L1.12.ROU', _l) == 0 and sa('L1.12.LIAB_SEWA', _l) == 0
PREPAID_BAYAR = {t: x for t, x in pt_('L1.12.PREPAID_BAYAR').items() if x}
MASA_MANFAAT, SISA_MASA_AWAL = int(g_('L1.12.MASA_MANFAAT')), int(g_('L1.12.SISA_MASA_AWAL'))
PROVISI_BEBAN, PROVISI_PAKAI = pt_('L1.12.PROVISI_BEBAN'), pt_('L1.12.PROVISI_PAKAI')
KI, RK = FAS
assert raw('L1.12.JENIS', ix(f=KI)) == 'BERJANGKA' and raw('L1.12.JENIS', ix(f=RK)) == 'REVOLVER'
BUNGA = {f: g_('L1.12.BUNGA_PCT', ix(f=f)) for f in FAS}
CAIR, ANGSURAN = pt_('L1.12.CAIR', ix(f=KI)), pt_('L1.12.ANGSURAN', ix(f=KI))
PLAFON, KAS_MIN = g_('L1.12.PLAFON', ix(f=RK)), g_('L1.12.KAS_MIN')
TPPN, PMASUK, TPPH, RUGI_FISKAL_AWAL = (g_('L1.13.' + s) for s in ('TARIF_PPN', 'PORSI_PPN_MASUKAN', 'TARIF_PPH', 'RUGI_FISKAL_AWAL'))
PKENA = {c: g_('L1.13.PORSI_KENA_PPN', ix(c=c)) for c in C}
KOREKSI_T, PPH25_T, BAYAR_PPH29 = pt_('L1.13.KOREKSI'), pt_('L1.13.PPH25'), pt_('L1.13.BAYAR_PPH29')
PT_SALDO = [g_('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) for t in T]
LAIN_LAIN, PDPT_BUNGA_T = pt_('L1.15.LAIN_LAIN'), pt_('L1.15.PDPT_BUNGA')
DIVIDEN, SETOR_MODAL = pt_('L1.13.DIVIDEN'), pt_('L1.13.SETOR_MODAL')

# saldo awal 31 Des 2026
O = dict(kas=sa('L1.15.KAS'),
         piutang={c: sa('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
         stok={m: sa('L2.E6.STOK_UNIT', ix(m=m)) for m in M}, pers={m: sa('L2.E6.SALDO_BAHAN', ix(m=m)) for m in M},
         kasbon=sa('L2.E6.KASBON_SALDO'), piut_klaim=sa('L2.E6.PIUTANG_KLAIM'),
         um_pelanggan={c: sa('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, um_pemasok=sa('L1.14.UM_PEMASOK'),
         pinjaman={f: sa('L1.12.PINJAMAN', ix(f=f)) for f in FAS},
         prepaid=sa('L1.12.PREPAID_SALDO'), akrual=sa('L1.12.AKRUAL'), utang_bahan=sa('L1.14.UTANG_BAHAN'), utang_lain=sa('L1.14.UTANG_LAIN'),
         gaji={k: sa('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, bpjs={k: sa('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
         thr={k: sa('L1.9.UTANG_THR', ix(k=k)) for k in K}, bonus={k: sa('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
         imbalan=sa('L1.9.LIAB_IMBALAN'), provisi=sa('L1.12.PROVISI'), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
         pt=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=sa('L1.13.MODAL'), akum_oci=sa('L1.13.AKUM_OCI'), saldo_laba=sa('L1.13.SALDO_LABA'))

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b


# ------------------------------------------------------------------ armada (K-10, K-11)
FL = {t: {} for t in T}
for v in V:
    akhir = sa('L2.E6.UNIT_AKHIR', ix(v=v))
    for t in T:
        hk = DAYS[t] - LIBUR[t]
        sedia = akhir
        beli = gv('L3.OPS37.PEMBELIAN_TRUK', v, t); keluar = gv('L3.OPS37.PELEPASAN_TRUK', v, t)
        akhir = sedia + beli - keluar
        lib = gv('L3.OPS37.HARI_LIBUR_OPERASI', v, t); srv = gv('L3.OPS37.HARI_SERVIS', v, t)
        hs = hk + lib - srv
        sopir = gv('L3.OPS37.SOPIR_PER_TRUK', v, t); tph = gv('L3.OPS37.TRIP_PER_HARI', v, t)
        awak = sedia * sopir
        FL[t][v] = dict(hk=hk, sedia=sedia, beli=beli, keluar=keluar, akhir=akhir, lib=lib, srv=srv, hs=hs, uhs=sedia * hs,
                        sopir=sopir, tph=tph, awak=awak, ohs=awak * hs)

# ------------------------------------------------------------------ trip dan pendapatan (K-12..K-16)
REV = {t: {} for t in T}
for t in T:
    for (v, c) in VC:
        vol = vc('L3.OPS37.VOL_TRIP', v, c, t)                              # skenario volume kosong
        pv = vc('L3.OPS37.PORSI_VENDOR', v, c, t)
        sub = vol * pv; sendiri = vol - sub
        ton, kap = vc('L3.OPS37.TONASE_TRIP', v, c, t), gv('L3.OPS37.KAP_TONASE', v, t)
        muat = min(ton, kap)
        kontrak = raw('L3.OPS37.TARIF_TRIP_KONTRAK', ix(v=v, c=c), t)
        tton = vc('L3.OPS37.TARIF_TON', v, c, t)
        tarif = F(kontrak) if kontrak not in (None, '') else tton * muat    # K-13
        kot = vol * tarif                                                   # skenario harga kosong
        sur = vc('L3.OPS37.SURCHARGE_TRIP', v, c, t); tamb = vol * sur
        jl, tl = vc('L2.E6.JAM_LEWAT', v, c, t), vc('L2.E6.TARIF_JAM_LEWAT', v, c, t)
        lewat = vol * jl * tl
        dp = vc('L2.E6.DISKON_PCT', v, c, t); pot = kot * dp
        susut, tg = vc('L3.OPS37.SUSUT_PCT', v, c, t), vc('L3.OPS37.PORSI_TANGGUNG', v, c, t)
        klaim = kot * (susut * tg)
        lf = ton * (1 - susut) / kap
        REV[t][(v, c)] = dict(vol=vol, pv=pv, sub=sub, sendiri=sendiri, ton=ton, kap=kap, muat=muat, kontrak=kontrak, tton=tton, tarif=tarif,
                              kot=kot, sur=sur, tamb=tamb, jl=jl, tl=tl, lewat=lewat, dp=dp, pot=pot, susut=susut, tg=tg, klaim=klaim, lf=lf,
                              jarak=vc('L3.OPS37.JARAK_TRIP', v, c, t), jj=vc('L3.OPS37.JAM_JALAN_TRIP', v, c, t),
                              jh=vc('L3.OPS37.JAM_HENTI_TRIP', v, c, t), prm=vc('L3.OPS37.PREMI_SOPIR_TRIP', v, c, t),
                              ujt=vc('L3.OPS37.UJ_TRIP', v, c, t), rutet=vc('L2.E6.RUTE_LAYANAN', v, c, t),
                              tangt=vc('L2.E6.TARIF_TANGANI', v, c, t), vendt=vc('L3.OPS37.TARIF_VENDOR_TRIP', v, c, t),
                              neto=kot + tamb + lewat - pot - klaim)
NETO_C = {t: {c: sum(REV[t][(v, c)]['neto'] for v in V) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(v, c)]['vol'] for v in V) for c in C} for t in T}
SENDIRI_V = {t: {v: sum(REV[t][(v, c)]['sendiri'] for c in C) for v in V} for t in T}

# ------------------------------------------------------------------ km dan pemakaian input (K-20, K-21)
SELISIH = {m: g_('L2.E6.SELISIH_PAKAI', ix(m=m)) for m in M}
DIO = {m: g_('L2.E6.DIO_INPUT', ix(m=m)) for m in M}
OPS = {t: {} for t in T}
for t in T:
    for v in V:
        muat = sum(REV[t][(v, c)]['sendiri'] * REV[t][(v, c)]['jarak'] for c in C)
        pb, ob = gv('L3.OPS37.PORSI_JARAK_BALIK', v, t), gv('L3.OPS37.ORDER_BALIK_PCT', v, t)
        kosong = pb * (1 - ob); assert kosong < 1
        total = muat / (1 - kosong)
        jb, ub_ = gv('L3.OPS37.JUMLAH_BAN', v, t), gv('L3.OPS37.UMUR_BAN_KM', v, t)
        std = {SOLAR: gv('L3.OPS37.KONSUMSI_BBM', v, t), BAN: jb / ub_ if ub_ else F(0), OLI: g_('L2.E6.STANDAR', ix(v=v, m=OLI), t)}
        pstd = {m: total * std[m] for m in M}
        pakai = {m: pstd[m] * (1 + SELISIH[m]) for m in M}
        bs, ks = gv('L3.OPS37.BIAYA_SERVIS_EVENT', v, t), gv('L3.OPS37.KM_INTERVAL_SERVIS', v, t)
        OPS[t][v] = dict(muat=muat, pb=pb, ob=ob, kosong=kosong, total=total, jb=jb, umur_ban=ub_, std=std, pstd=pstd, pakai=pakai,
                         bs=bs, ks=ks, servis_km=bs / ks if ks else F(0), servis_unit=gv('L2.E6.SERVIS_BULAN_UNIT', v, t))
PAKAI_M = {t: {m: sum(OPS[t][v]['pakai'][m] for v in V) for m in M} for t in T}

# ------------------------------------------------------------------ pembelian dan persediaan input (K-22, K-23)
def harga_beli(m, t):
    if m == SOLAR: return g_('L3.OPS37.HARGA_SOLAR', '', t)
    if m == BAN: return g_('L3.OPS37.HARGA_BAN', '', t)
    return g_('L2.E6.HARGA_LOKAL', ix(m=m), t)
raw('L2.E6.PORSI_ENERGI', ix(m=SOLAR))                                      # tanpa pengaruh: skenario kosong
INV = {t: {} for t in T}
for m in M:
    su, sv = O['stok'][m], O['pers'][m]
    for i, t in enumerate(T):
        harga = harga_beli(m, t)
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[T[nxt_i(i)]][m]
        target = pakai_n * DIO[m] / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev)
        su, sv = akhir, ev

# ------------------------------------------------------------------ biaya operasi per kelas (K-23..K-27)
HARI_KASBON, HARI_KLAIM = g_('L3.OPS37.HARI_KASBON_SOPIR'), g_('L3.OPS37.HARI_KLAIM_ASURANSI')
BO = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for v in V:
        o = OPS[t][v]; fl = FL[t][v]; rr = {c: REV[t][(v, c)] for c in C}
        b_in = {m: o['pakai'][m] * INV[t][m]['avg'] for m in M}
        bbm = sum(b_in[m] for m in M if KELOMPOK[m] == 'BBM')
        awat = sum(b_in[m] for m in M if KELOMPOK[m] == 'PERAWATAN')
        lain_in = sum(b_in[m] for m in M if KELOMPOK[m] == 'LAIN')
        uj = sum(rr[c]['sendiri'] * rr[c]['ujt'] for c in C) * I
        rute = sum(rr[c]['sendiri'] * rr[c]['rutet'] for c in C) * I
        tangani = sum(rr[c]['sendiri'] * rr[c]['muat'] * rr[c]['tangt'] for c in C) * I
        vendor = sum(rr[c]['sub'] * rr[c]['vendt'] for c in C)
        servis = (o['total'] * o['servis_km'] + fl['sedia'] * o['servis_unit']) * I
        rusak = gv('L3.OPS37.DARURAT_JALAN', v, t); kp = gv('L3.OPS37.KLAIM_ASURANSI_PCT', v, t)
        BO[t][v] = dict(b_in=b_in, bbm=bbm, awat=awat, lain_in=lain_in, uj=uj, rute=rute, tangani=tangani,
                        vendor=vendor, servis=servis, rusak=rusak, kp=kp, pulih=rusak * kp)

# ------------------------------------------------------------------ aset kelolaan engine (K-28, K-28a, K-28b)
EA = {t: {} for t in T}
for v in V:
    dsaldo = F(DOCK0[v]); dbuka = F(DOCK0[v]); dbuka_sisa = dbuka
    nb = F(NB0[v]); uk = F(KELOLA0[v]); ubuka = F(NB0[v]); ubuka_sisa = ubuka
    bruto = F(0); potong = []                                              # harga perolehan pembelian yang masih dimiliki (K-28b)
    for t in T:
        # K-28 perawatan besar
        bayar = F(DOCK_BAYAR.get((v, t), 0))
        cic_d = [(tb, F(val) / DOCK_INTERVAL[v]) for (vv, tb), val in DOCK_BAYAR.items()
                 if vv == v and mi(tb) <= mi(t) < mi(tb) + DOCK_INTERVAL[v]]
        am_baru = sum(x for _, x in cic_d)
        am_buka = min(dbuka / DOCK_SISA[v], dbuka_sisa) if v in DOCK_SISA else F(0)
        assert DOCK0[v] == 0
        d0 = dsaldo; dsisa0 = dbuka_sisa
        dbuka_sisa -= am_buka
        dsaldo = dsaldo + bayar - am_baru - am_buka
        # K-28b pelepasan
        isi = F(LEPAS_KELOLA.get((v, t), 0))
        lepas_u = min(isi, uk)
        porsi = lepas_u / uk if uk else F(0)                                # porsi unit dilepas
        bruto0 = bruto; bruto_lepas = porsi * bruto
        nb_unit = nb / uk if uk else F(0)
        nb_lepas = lepas_u * nb_unit
        hasil = lepas_u * HARGA_JUAL_LEPAS.get(v, 0)
        laba = hasil - nb_lepas
        # K-28a pembelian dan penyusutan
        ubeli = FL[t][v]['beli']
        beli_rp = ubeli * HARGA_BELI_UNIT.get(v, 0)
        bruto = bruto + beli_rp - bruto_lepas
        dasar0 = ubuka; ubuka = ubuka * (1 - porsi)                         # dasar saldo pembuka turun sejak bulan lepas
        cicil_buka = ubuka / UNIT_SISA_UMUR[v] if v in UNIT_SISA_UMUR else F(0)
        batas_a = ubuka_sisa * (1 - porsi); batas_b = nb - nb_lepas
        p_buka = min(cicil_buka, batas_a, batas_b) if v in UNIT_SISA_UMUR else F(0)
        cic_u = [(tb, FL[tb][v]['beli'] * HARGA_BELI_UNIT[v] / UMUR_EKONOMIS[v]) for tb in T
                 if FL[tb][v]['beli'] and HARGA_BELI_UNIT[v] and mi(tb) <= mi(t) < mi(tb) + UMUR_EKONOMIS[v]]
        cicil_baru = sum(x for _, x in cic_u)
        if bruto_lepas: potong.append((t, bruto_lepas))                     # cicilan pembelian yang ikut dilepas
        kurang_baru = sum((x / UMUR_EKONOMIS[v] for tl, x in potong if mi(tl) <= mi(t) < mi(tl) + UMUR_EKONOMIS[v]), F(0))
        batas_baru = nb + beli_rp - nb_lepas - p_buka
        p_baru = min(max(F(0), cicil_baru - kurang_baru), batas_baru)
        nb0, uk0, usisa0 = nb, uk, ubuka_sisa
        ubuka_sisa = batas_a - p_buka
        nb = nb + beli_rp - p_buka - p_baru - nb_lepas
        uk = uk + ubeli - lepas_u
        EA[t][v] = dict(d0=d0, bayar=bayar, cic_d=cic_d, am_baru=am_baru, am_buka=am_buka, dsisa0=dsisa0, amort=am_baru + am_buka,
                        dsaldo=dsaldo, isi=isi, lepas_u=lepas_u, nb_unit=nb_unit, nb_lepas=nb_lepas, hasil=hasil, laba=laba,
                        ubeli=ubeli, beli_rp=beli_rp, cicil_buka=cicil_buka, batas_a=batas_a, batas_b=batas_b, p_buka=p_buka,
                        cic_u=cic_u, cicil_baru=cicil_baru, batas_baru=batas_baru, p_baru=p_baru, peny=p_buka + p_baru,
                        nb0=nb0, uk0=uk0, usisa0=usisa0, nb=nb, uk=uk, porsi=porsi, dasar0=dasar0, dasar=ubuka, usisa=ubuka_sisa,
                        bruto0=bruto0, bruto_lepas=bruto_lepas, bruto=bruto, kurang_baru=kurang_baru)

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    harga, akum, adp = F(h0), F(ak0), F(0)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=F(CAPEX.get((a_, t), 0)), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(HASIL.get((a_, t), 0)), laba=F(0), pindah=F(0))
        adp += d['capex']
        if SIAP.get(a_) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if LEPAS.get(a_) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else SIAP.get(a_)
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
rs = SEWA_DISK / 12
PV = SEWA_BAYAR * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = F(0), F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = SEWA_BAYAR_T[t]; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for i, t in enumerate(T):
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(F(O['prepaid']) / pembagi, pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += F(v_) / MASA_MANFAAT
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        jam = harian = premi = F(0)
        if k == 'LANGSUNG':   # K-52
            jam = sum(REV[t][x]['sendiri'] * (REV[t][x]['jj'] + REV[t][x]['jh']) for x in VC)
            harian = jam * TARIF_JAM * IUPAH[t]
            premi = sum(REV[t][x]['sendiri'] * REV[t][x]['prm'] for x in VC) * IUPAH[t]
        upah_hb = harian + premi
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        kes = HC[k] * min(dasar, BKES) * TKES
        jht = HC[k] * dasar * TJHT; jkk = HC[k] * dasar * TJKK; jkm = HC[k] * dasar * TJKM
        jp = HC[k] * min(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, jam=jam, harian=harian, premi=premi, upah_hb=upah_hb, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ pool, utilisasi, alokasi, upah awak (K-29..K-33)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]
    uhs = {v: FL[t][v]['uhs'] for v in V}; ohs = {v: FL[t][v]['ohs'] for v in V}; awak = {v: FL[t][v]['awak'] for v in V}
    uhs_tot = sum(uhs.values()); ohs_tot = sum(ohs.values()); awak_tot = sum(awak.values())
    asuransi = sum(FL[t][v]['sedia'] * PREMI_UNIT[v] for v in V) / 12 * I
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'], G[1]: SD[t]['STAF_PABRIK']['tot'],
            G[2]: peny_tuj(t, 'PABRIK'), G[3]: asuransi}
    for p_, v_ in POOL_DASAR.items(): pool[p_] = v_ * I                 # skenario energi kosong
    gerak = {p_: POOL_TARIF[p_][i] * uhs_tot * I for p_ in POOL_TARIF}  # K-29a
    gerak_tot = sum(gerak.values())
    ovh_gerak = {v: (gerak_tot * uhs[v] / uhs_tot if uhs_tot else F(0)) for v in V}
    terpakai = {v: SENDIRI_V[t][v] / FL[t][v]['tph'] for v in V}        # K-31
    util = sum(terpakai.values()) / uhs_tot
    fs = min(F(1), util / KAPN)
    bas = {'orang': ohs, 'unit': uhs}
    var = {p_: pool[p_] * POOL_VAR.get(p_, 0) for p_ in G}
    tet = {p_: pool[p_] - var[p_] for p_ in G}
    serap = {p_: tet[p_] * fs for p_ in G}
    idle = sum(tet[p_] - serap[p_] for p_ in G)
    alok = {v: {p_: (var[p_] + serap[p_]) * bas[POOL_BASIS[p_]][v] / sum(bas[POOL_BASIS[p_]].values()) for p_ in G} for v in V}
    Lg = SD[t]['LANGSUNG']
    for v in V:
        upah = Lg['tot'] * awak[v] / awak_tot                           # K-33
        ovh_alok = sum(alok[v].values())
        ovh = ovh_alok + ovh_gerak[v]
        b = BO[t][v]; e = EA[t][v]
        hpp = (upah + b['bbm'] + b['awat'] + b['lain_in'] + b['servis'] + b['rusak'] + b['uj'] + b['rute'] + b['tangani']
               + b['vendor'] + e['amort'] + e['peny'] + ovh)            # K-37
        CO[t][v] = dict(upah=upah, alok=alok[v], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[v], ovh=ovh, hpp=hpp,
                        terpakai=terpakai[v])
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle, uhs_tot=uhs_tot,
                      ohs_tot=ohs_tot, awak_tot=awak_tot, util=util, fs=fs, asuransi=asuransi,
                      terpakai_tot=sum(terpakai.values()))

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman'][KI]), rk=F(O['pinjaman'][RK]),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          ump={c: F(O['um_pelanggan'][c]) for c in C}, umpk=F(O['um_pemasok']), kasbon=F(O['kasbon']),
          pklaim=F(O['piut_klaim']))

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['pers'].values())
    lain_e = O['kasbon'] + O['piut_klaim']
    mka = piut - ck + pers + lain_e + O['um_pemasok'] + O['prepaid']                     # K-95: tanpa PPN/PPh lebih bayar
    mkl = (O['utang_bahan'] + O['utang_lain'] + sum(O['um_pelanggan'].values()) + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'])                                          # K-96: saldo bertanda
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    kelola = sum(DOCK0.values()) + sum(NB0.values())
    aset = O['kas'] + mka + fa + kelola + O['pt']                                         # K-102: pajak tangguhan bertanda
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa), kelola=F(kelola))
OPEN = bs_open()
assert O['saldo_laba'] == OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']   # neraca pembuka seimbang
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]; c_ = CO[t]['_']
    pend = sum(neto_c.values())                                              # K-16
    # beban pokok (K-37)
    hpp_kelas = sum(CO[t][v]['hpp'] for v in V); idle = c_['idle']
    hpp = hpp_kelas + idle
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING_T[(c, t)] for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BERSAMA_T[t] * PORSI_ENTITAS; IMBAL = IMBAL_T[t]; PDPT_BUNGA = PDPT_BUNGA_T[t]; KOREKSI = KOREKSI_T[t]; PPH25 = PPH25_T[t]
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    laba_lepas_unit = sum(EA[t][v]['laba'] for v in V)
    pulih = sum(BO[t][v]['pulih'] for v in V)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b + pulih + laba_lepas_unit
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    amort_dock = sum(EA[t][v]['amort'] for v in V); peny_unit = sum(EA[t][v]['peny'] for v in V)
    peny_tot = peny_reg + LS[t]['peny'] + amort_dock + peny_unit            # K-101
    bunga_ki = st['ki'] * BUNGA[KI] / 12
    bunga_rk = st['rk'] * BUNGA[RK] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][p_] for p_ in G[3:]) + c_['gerak_tot']
    servis = sum(BO[t][v]['servis'] for v in V); uj = sum(BO[t][v]['uj'] for v in V); rute = sum(BO[t][v]['rute'] for v in V)
    tangani = sum(BO[t][v]['tangani'] for v in V); vendor = sum(BO[t][v]['vendor'] for v in V)
    rusak = sum(BO[t][v]['rusak'] for v in V)
    ovh_tunai = pool_tunai + servis + rute + tangani + vendor + rusak        # K-66: tanpa uang jalan (kasbon, K-24)
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    dock_bayar = sum(EA[t][v]['bayar'] for v in V); beli_unit = sum(EA[t][v]['beli_rp'] for v in V)
    ppn_m = (beli_b + dasar_lain + capex + dock_bayar + beli_unit) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + ovh_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = sum(INV[t][m]['ev'] for m in M)
    kasbon = uj * HARI_KASBON / D
    # K-27 (revisi 11): klaim bulan itu (porsi paling banyak 1) + sisa klaim bulan lalu; Januari tanpa bagian bulan lalu
    HK = F(HARI_KLAIM)
    porsi_ini = min(F(1), HK / D); lebih = max(F(0), HK - D)
    D_lalu = DAYS[T[i - 1]] if i else None; pulih_lalu = R[T[i - 1]]['pulih'] if i else F(0)
    porsi_lalu = min(F(1), lebih / D_lalu) if i else F(0)
    pklaim_ini = pulih * porsi_ini; pklaim_lalu = pulih_lalu * porsi_lalu
    pklaim = pklaim_ini + pklaim_lalu
    assert 0 <= pklaim <= pulih + pulih_lalu
    cek_klaim = min(F(0), D + D_lalu - HK) if i else F(0)                    # memo, tidak masuk kunci
    ump = {c: F(UM_PELANGGAN.get(c, [0, 0, 0])[i]) for c in C}; umpk = F(UM_PEMASOK[i])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + kasbon + pklaim + umpk + PP[t]['akhir']
    mkl = (ub + ul + sum(ump.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - laba_lepas_unit - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); hasil_unit = sum(EA[t][v]['hasil'] for v in V)
    inv = hasil + hasil_unit - capex - dock_bayar - beli_unit
    cair = F(CAIR.get(t, 0)); angs = F(ANGSURAN.get(t, 0)); setor_modal = F(SETOR_MODAL.get(t, 0)); div = F(DIVIDEN.get(t, 0))
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    sisa_plafon = PLAFON - st['rk']
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, sisa_plafon)
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(neto_c[c] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + (sum(ump.values()) - sum(st['ump'].values()))
             + pulih - (pklaim - st['pklaim'])
             + hasil + hasil_unit + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + uj + (kasbon - st['kasbon']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + (capex + dock_bayar + beli_unit) * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    dock_saldo = sum(EA[t][v]['dsaldo'] for v in V); nb_unit = sum(EA[t][v]['nb'] for v in V)
    kelola = dock_saldo + nb_unit
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + kelola + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, pend=pend, hpp_kelas=hpp_kelas, idle=idle, hpp=hpp, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas, laba_lepas_unit=laba_lepas_unit, pulih=pulih,
                prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_reg=peny_reg, amort_dock=amort_dock, peny_unit=peny_unit, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                servis=servis, uj=uj, rute=rute, tangani=tangani, vendor=vendor, rusak=rusak, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, dock_bayar=dock_bayar, beli_unit=beli_unit, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pers=pers, kasbon=kasbon, pklaim=pklaim, pklaim_ini=pklaim_ini, pklaim_lalu=pklaim_lalu,
                porsi_ini=porsi_ini, porsi_lalu=porsi_lalu, lebih=lebih, D_lalu=D_lalu, pulih_lalu=pulih_lalu, cek_klaim=cek_klaim, ump=ump, umpk=umpk,
                thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil,
                hasil_unit=hasil_unit, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, dock_saldo=dock_saldo, nb_unit=nb_unit,
                kelola=kelola, ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              ump=ump, umpk=umpk, kasbon=kasbon, pklaim=pklaim, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'mutasi saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', x['pph_awal'] + x['pph'] - PPH25_T[t] - x['pph29'] - x['pph_akhir']))
        for v in V:
            f = FL[t][v]; e = EA[t][v]
            awal = sa('L2.E6.UNIT_AKHIR', ix(v=v)) if i == 0 else FL[T[i - 1]][v]['akhir']
            out.append((t, f'mutasi unit armada {v}', awal + f['beli'] - f['keluar'] - f['akhir']))
            out.append((t, f'mutasi nilai buku unit baru {v}', e['nb0'] + e['beli_rp'] - e['peny'] - e['nb_lepas'] - e['nb']))
            out.append((t, f'mutasi unit kelolaan {v}', e['uk0'] + e['ubeli'] - e['lepas_u'] - e['uk']))
            out.append((t, f'mutasi perawatan besar {v}', e['d0'] + e['bayar'] - e['amort'] - e['dsaldo']))
            out.append((t, f'laba lepas = hasil - nilai buku {v}', e['hasil'] - e['nb_lepas'] - e['laba']))
            out.append((t, f'mutasi harga perolehan pembelian {v}', e['bruto0'] + e['beli_rp'] - e['bruto_lepas'] - e['bruto']))
            assert e['nb'] >= 0 and e['dsaldo'] >= 0 and f['sedia'] > 0 and f['hs'] > 0 and OPS[t][v]['total'] > 0
            assert sum(REV[t][(v, c)]['vol'] for c in C) > 0
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'target stok tercapai {m}', n['akhir'] - n['target']))
            out.append((t, f'nilai dipakai = beban per kelas {m}', n['nilai_pakai'] - sum(BO[t][v]['b_in'][m] for v in V)))
            assert n['beli'] > 0, (t, m)
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][v]['ovh_alok'] for v in V) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][v]['ovh_gerak'] for v in V)))
        out.append((t, 'kontrol K-37: overhead kelas + menganggur - (pool + bertarif)',
                    sum(CO[t][v]['ovh'] for v in V) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM langsung - upah awak kelas', SD[t]['LANGSUNG']['tot'] - sum(CO[t][v]['upah'] for v in V)))
        out.append((t, 'volume = sendiri + pihak ketiga', sum(r['vol'] - r['sendiri'] - r['sub'] for r in REV[t].values())))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'IINF', float(IINF[t]))
        for v in V:
            f = FL[t][v]; e = EA[t][v]
            print('  ', v, 'sedia', float(f['sedia']), 'keluar', round(float(f['keluar']), 4), 'akhir', round(float(f['akhir']), 4),
                  'uhs', float(f['uhs']), 'terpakai', round(float(CO[t][v]['terpakai']), 1), 'km', round(float(OPS[t][v]['total'])),
                  'hpp', rnd(CO[t][v]['hpp']), 'nb', rnd(e['nb']), 'dock', rnd(e['dsaldo']), 'laba', rnd(e['laba']))
        for m in M:
            n = INV[t][m]
            print('  ', m, 'pakai', round(float(n['pakai']), 2), 'target', round(float(n['target']), 2), 'beli', round(float(n['beli']), 2),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' util', round(float(c_['util']), 5), 'fs', round(float(c_['fs']), 5), 'idle', rnd(c_['idle']),
              'pool', {p_: rnd(v_) for p_, v_ in c_['pool'].items()}, 'gerak', {p_: rnd(v_) for p_, v_ in c_['gerak'].items()})
        print(' neto', {c: rnd(v_) for c, v_ in x['neto_c'].items()})
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'premi', rnd(SD[t]['LANGSUNG']['premi']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']))
        print(' piut', {c: rnd(v_) for c, v_ in x['piut'].items()}, 'ub', rnd(x['ub']), 'ul', rnd(x['ul']), 'akr', rnd(x['akr']),
              'ug', rnd(x['ug']), 'ubp', rnd(x['ubp']), 'kasbon', rnd(x['kasbon']), 'pklaim', rnd(x['pklaim']),
              'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('id isian tidak dibaca:', sorted(IDS - PAKAI_ID))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
