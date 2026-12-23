# Hitung tangan KUNCI OPS-38, langsung dari KEBIJAKAN.md OPS-38 dan masukan/ (dibaca apa adanya).
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Bagian B, C, E (armada, hari voyage, pendapatan, biaya kapal, pool) ditulis baru dari KEBIJAKAN OPS-38.
# Bagian D dan lapis umum disesuaikan dari skenario_ops41/hitung.py setelah tiap butir K-nn dibaca ulang.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-38'
MAS = OUT + '/masukan'
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def ix(**kw): return '|'.join(f'{a}={b}' for a, b in kw.items())

# ------------------------------------------------------------------ MASUKAN
PER = baca(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in baca(MAS + '/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
ATR = {(r['dimensi'], r['anggota']): dict(kv.split('=') for kv in r['atribut'].split(';') if kv) for r in baca(MAS + '/anggota.csv')}
V, C, M, G, K, A, FAS, DEPT = (ANG[d] for d in 'vcmgkafd')
TT, KON, KRG = V
KAK, SBH, SPOT = C
BBM, OLI = M
SEWA = ANG['l'][0]
_IS = {}
for r in baca(MAS + '/isian.csv'):
    k_ = (r['id'], r['indeks'], r['periode'])
    assert k_ not in _IS, k_
    _IS[k_] = r['nilai']
DIBACA = set()
def mentah(id_, idx='', t='*'):
    for p in (t, '*'):
        if (id_, idx, p) in _IS:
            DIBACA.add((id_, idx, p)); return _IS[(id_, idx, p)]
    return None
def N(id_, idx='', t='*'):
    x = mentah(id_, idx, t); return F(x) if x not in (None, '') else F(0)
def ada(id_, idx='', t='*'): return mentah(id_, idx, t) not in (None, '')
def I1(x):
    x = F(x); return int(x) if x.denominator == 1 else x
_SA = {(r['id'], r['indeks']): I1(r['nilai']) for r in baca(MAS + '/saldo_awal.csv')}
def S0(id_, idx=''): return _SA.get((id_, idx), 0)
KELOMPOK = {m: ATR[('m', m)]['L3.OPS38.KELOMPOK_INPUT'] for m in M}
assert all(mentah('L1.1.STATUS', '', t) == 'BP' for t in T)
VC = [(v, c) for v in V for c in C]
JPH = N('L3.OPS38.JAM_PER_HARI')
LIBUR = {t: I1(N('L1.1.HARI_LIBUR', '', t)) for t in T}
SK = {n: {t: N('L1.17.SKEN_' + n, '', t) for t in T} for n in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH')}
def Lv(id_, v, t='*'): return N(id_, ix(v=v), t)
def Lc(id_, v, c, t='*'): return N(id_, ix(v=v, c=c), t)

UNIT0 = {v: S0('L2.E6.UNIT_AKHIR', ix(v=v)) for v in V}
KAP = {v: Lv('L3.OPS38.KAP_TON', v) for v in V}
AWAK = {v: Lv('L3.OPS38.AWAK_PER_KAPAL', v) for v in V}
BALLAST = {v: Lv('L3.OPS38.BALLAST_PCT', v) for v in V}
STD = {(v, m): (Lv('L3.OPS38.BBM_PER_HARI', v) if m == BBM else N('L2.E6.STANDAR', ix(v=v, m=m))) for v in V for m in M}
SELISIH = {m: N('L2.E6.SELISIH_PAKAI', ix(m=m)) for m in M}
DIO = {m: I1(N('L3.OPS38.HARI_ROB', ix(m=m))) for m in M}
HARI_KASBON = I1(N('L2.E6.HARI_KASBON')); HARI_KLAIM = I1(N('L2.E6.HARI_KLAIM'))
KLAIM_PULIH = {v: Lv('L2.E6.KLAIM_PULIH_PCT', v) for v in V}
SERVIS_KM = {v: Lv('L2.E6.SERVIS_KM', v) for v in V}
SERVIS_UNIT = {v: Lv('L3.OPS38.SERVIS_BULAN_KAPAL', v) for v in V}
DOCK_BAYAR = {(v, t): Lv('L3.OPS38.ANGGARAN_DOCKING', v, t) for v in V for t in T if Lv('L3.OPS38.ANGGARAN_DOCKING', v, t)}
DOCK_INTERVAL = {v: I1(Lv('L3.OPS38.INTERVAL_DOCK', v)) for v in V}
DOCK_SISA = {v: Lv('L2.E6.DOCKING_SISA_UMUR', v) for v in V if ada('L2.E6.DOCKING_SISA_UMUR', ix(v=v))}
DOCK0 = {v: S0('L2.E6.DOCKING_SALDO', ix(v=v)) for v in V}
HARGA_BELI_UNIT = {v: Lv('L2.E6.HARGA_UNIT', v) for v in V if ada('L2.E6.HARGA_UNIT', ix(v=v))}
UMUR_EKONOMIS = {v: I1(Lv('L2.E6.UMUR_UNIT', v)) for v in V if ada('L2.E6.UMUR_UNIT', ix(v=v))}
UNIT_SISA_UMUR = {v: Lv('L2.E6.UNIT_SISA_UMUR', v) for v in V if ada('L2.E6.UNIT_SISA_UMUR', ix(v=v))}
KELOLA0 = {v: S0('L2.E6.UNIT_KELOLA', ix(v=v)) for v in V}
NB0 = {v: S0('L2.E6.ASET_UNIT_SALDO', ix(v=v)) for v in V}
LEPAS_KELOLA = {(v, t): Lv('L2.E6.UNIT_LEPAS_KELOLA', v, t) for v in V for t in T if Lv('L2.E6.UNIT_LEPAS_KELOLA', v, t)}
HARGA_JUAL_LEPAS = {v: Lv('L2.E6.HASIL_LEPAS_UNIT', v) for v in V if ada('L2.E6.HASIL_LEPAS_UNIT', ix(v=v))}
PREMI_UNIT = {v: Lv('L3.OPS38.PREMI_KAPAL', v) for v in V}
assert G == ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan uji berkala',
             'pemeliharaan pool', 'telematika', 'utilitas pool', 'rumah tangga pool']
POOL_DASAR = {'izin dan uji berkala': N('L2.E6.POOL_IZIN_DASAR'), 'pemeliharaan pool': N('L2.E6.POOL_BENGKEL_DASAR'),
              'telematika': N('L2.E6.POOL_TELEMATIKA_DASAR'), 'utilitas pool': N('L2.E6.POOL_UTILITAS_DASAR'),
              'rumah tangga pool': N('L2.E6.POOL_RT_DASAR')}
POOL_TARIF = {'pemeliharaan pool': [N('L2.E6.POOL_BENGKEL_TARIF', '', t) for t in T],
              'utilitas pool': [N('L2.E6.POOL_UTILITAS_TARIF', '', t) for t in T]}
POOL_VAR = {g_: N('L2.E6.POOL_VAR_PCT', ix(g=g_)) for g_ in G if ada('L2.E6.POOL_VAR_PCT', ix(g=g_))}
POOL_BASIS = {g_: ('orang' if g_ in ('sdm tidak langsung', 'staf armada', 'rumah tangga pool') else 'unit') for g_ in G}
KAPN = N('L2.E6.KAP_NORMAL'); BERSAMA_E = N('L2.E6.PORSI_BERSAMA')
TARIF_JAM = N('L1.9.TARIF_JAM_HARIAN')

# lapis umum
INFL = [N('L1.1.INFLASI', '', t) for t in T]; NAIK_UPAH = [N('L1.1.NAIK_UPAH', '', t) for t in T]
def Lk(id_): return {k: N(id_, ix(k=k)) for k in K}
HC = {k: N('L1.9.HC_DASAR', ix(k=k)) + N('L1.9.HC_KHUSUS', ix(k=k)) for k in K}
GP, TJ, LEMBUR = Lk('L1.9.GAJI_POKOK'), Lk('L1.9.TUNJANGAN'), Lk('L1.9.LEMBUR_PCT')
FTHR, FBON = Lk('L1.9.FAKTOR_THR'), Lk('L1.9.FAKTOR_BONUS')
BULAN_THR, BULAN_BONUS = I1(N('L1.9.BULAN_THR')), I1(N('L1.9.BULAN_BONUS'))
TKES, TJHT, TJKK, TJKM, TJP = (N('L1.9.TARIF_' + p) for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'))
BATAS = {p: (N('L1.9.BATAS_' + p) if ada('L1.9.BATAS_' + p) else F(10) ** 18) for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
BKES, BJP = BATAS['KES'], BATAS['JP']
HBG, HBB, HAKR = I1(N('L1.9.HARI_BAYAR_GAJI')), I1(N('L1.9.HARI_BAYAR_BPJS')), I1(N('L1.12.HARI_AKRUAL'))
def Lt(id_, idx=''): return {t: N(id_, idx, t) for t in T}
IMBAL, PESANGON, UKUR_ULANG = Lt('L1.9.IMBALAN_KERJA'), Lt('L1.9.BAYAR_PESANGON'), Lt('L1.9.UKUR_ULANG')
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI',
         'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA = {(f'L1.10.{g_}_DASAR', d): N(f'L1.10.{g_}_DASAR', ix(d=d)) for g_ in GA_ID for d in DEPT if ada(f'L1.10.{g_}_DASAR', ix(d=d))}
BERSAMA = {t: N('L1.18.BIAYA_BERSAMA', '', t) * N('L1.18.PORSI_ENTITAS', '', t) for t in T}
PROMOSI = N('L1.8.PROMOSI_DASAR')
def Lcc(id_): return {c: N(id_, ix(c=c)) for c in C}
KIRIM_UNIT, KOMISI_PCT, CKPN_PCT = Lcc('L1.8.KIRIM_UNIT'), Lcc('L1.8.KOMISI_PCT'), Lcc('L1.14.CKPN_PCT')
DSO = {c: I1(N('L1.14.DSO', ix(c=c))) for c in C}; PKENA = Lcc('L1.13.PORSI_KENA_PPN')
LISTING = {t: sum(N('L1.8.LISTING', ix(c=c), t) for c in C) for t in T}
JUAL_KHUSUS = {t: sum(N('L2.E6.BEBAN_JUAL_LAIN', ix(c=c), t) for c in C) for t in T}
DPO_B, DPO_L = I1(N('L1.14.DPO_BAHAN')), I1(N('L1.14.DPO_LAIN'))
UM_PELANGGAN = {c: [N('L1.14.UM_PELANGGAN', ix(c=c), t) for t in T] for c in C}
UM_PEMASOK = [N('L1.14.UM_PEMASOK', '', t) for t in T]
AS = {}
for a_ in A:
    q_ = ix(a=a_)
    AS[a_] = (mentah('L1.11.TUJUAN', q_), I1(N('L1.11.UMUR', q_)), N('L1.11.NILAI_SISA', q_), mentah('L1.11.TGL', q_),
              N('L1.11.HARGA_AWAL', q_), N('L1.11.AKUM_AWAL', q_))
    assert AS[a_][0] == ATR[('a', a_)]['L1.11.TUJUAN'] and AS[a_][4] == S0('L1.11.HARGA', q_) and AS[a_][5] == S0('L1.11.AKUM', q_)
    assert S0('L1.11.ADP', q_) == 0
CAPEX = {(a_, t): N('L1.11.CAPEX', ix(a=a_), t) for a_ in A for t in T if N('L1.11.CAPEX', ix(a=a_), t)}
SIAP = {a_: mentah('L1.11.BULAN_SIAP', ix(a=a_)) for a_ in A if ada('L1.11.BULAN_SIAP', ix(a=a_))}
LEPAS = {a_: mentah('L1.11.BULAN_LEPAS', ix(a=a_)) for a_ in A if ada('L1.11.BULAN_LEPAS', ix(a=a_))}
HASIL = {(a_, t): N('L1.11.HASIL_JUAL', ix(a=a_), t) for a_ in A for t in T if N('L1.11.HASIL_JUAL', ix(a=a_), t)}
q_ = ix(l=SEWA)
SEWA_TUJUAN, SEWA_MULAI = mentah('L1.12.TUJUAN_SEWA', q_), mentah('L1.12.MULAI_SEWA', q_)
SEWA_MASA, SEWA_DISK, SEWA_BAYAR = I1(N('L1.12.MASA_SEWA', q_)), N('L1.12.DISKONTO', q_), N('L1.12.BAYAR_SEWA', q_, SEWA_MULAI)
assert all(N('L1.12.BAYAR_SEWA', q_, t) == (SEWA_BAYAR if t >= SEWA_MULAI else 0) for t in T)
PREPAID_BAYAR = {t: N('L1.12.PREPAID_BAYAR', '', t) for t in T if N('L1.12.PREPAID_BAYAR', '', t)}
MASA_MANFAAT, SISA_MASA_AWAL = I1(N('L1.12.MASA_MANFAAT')), I1(N('L1.12.SISA_MASA_AWAL'))
PROVISI_BEBAN, PROVISI_PAKAI = Lt('L1.12.PROVISI_BEBAN'), Lt('L1.12.PROVISI_PAKAI')
KI, RK = FAS
assert mentah('L1.12.JENIS', ix(f=KI)) == 'BERJANGKA' and mentah('L1.12.JENIS', ix(f=RK)) == 'REVOLVER'
BUNGA = {f: N('L1.12.BUNGA_PCT', ix(f=f)) for f in FAS}
CAIR, ANGSURAN = Lt('L1.12.CAIR', ix(f=KI)), Lt('L1.12.ANGSURAN', ix(f=KI))
PLAFON, KAS_MIN = N('L1.12.PLAFON', ix(f=RK)), N('L1.12.KAS_MIN')
TPPN, PMASUK, TPPH, RUGI_FISKAL_AWAL = N('L1.13.TARIF_PPN'), N('L1.13.PORSI_PPN_MASUKAN'), N('L1.13.TARIF_PPH'), N('L1.13.RUGI_FISKAL_AWAL')
KOREKSI, PPH25, BAYAR_PPH29 = Lt('L1.13.KOREKSI'), Lt('L1.13.PPH25'), Lt('L1.13.BAYAR_PPH29')
PT_SALDO = [N('L1.13.PAJAK_TANGGUHAN_SALDO', '', t) for t in T]
LAIN_LAIN, PDPT_BUNGA = Lt('L1.15.LAIN_LAIN'), Lt('L1.15.PDPT_BUNGA')
DIVIDEN, SETOR_MODAL = Lt('L1.13.DIVIDEN'), Lt('L1.13.SETOR_MODAL')

# saldo awal 31 Des 2026 (saldo_awal.csv apa adanya)
O = dict(
    kas=S0('L1.15.KAS'), piutang={c: S0('L1.14.PIUTANG', ix(c=c)) for c in C}, ckpn={c: S0('L1.14.CKPN_SALDO', ix(c=c)) for c in C},
    stok={m: S0('L2.E6.STOK_UNIT', ix(m=m)) for m in M}, pers={m: S0('L2.E6.SALDO_BAHAN', ix(m=m)) for m in M},
    kasbon=S0('L2.E6.KASBON_SALDO'), piut_klaim=S0('L2.E6.PIUTANG_KLAIM'),
    um_pelanggan={c: S0('L1.14.UM_PELANGGAN', ix(c=c)) for c in C}, um_pemasok=S0('L1.14.UM_PEMASOK'),
    pinjaman={f: S0('L1.12.PINJAMAN', ix(f=f)) for f in FAS}, prepaid=S0('L1.12.PREPAID_SALDO'), akrual=S0('L1.12.AKRUAL'),
    utang_bahan=S0('L1.14.UTANG_BAHAN'), utang_lain=S0('L1.14.UTANG_LAIN'),
    gaji={k: S0('L1.9.UTANG_GAJI', ix(k=k)) for k in K}, bpjs={k: S0('L1.9.UTANG_BPJS', ix(k=k)) for k in K},
    thr={k: S0('L1.9.UTANG_THR', ix(k=k)) for k in K}, bonus={k: S0('L1.9.UTANG_BONUS', ix(k=k)) for k in K},
    imbalan=S0('L1.9.LIAB_IMBALAN'), provisi=S0('L1.12.PROVISI'), ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'),
    pt=S0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=S0('L1.13.MODAL'), akum_oci=S0('L1.13.AKUM_OCI'))
assert S0('L1.12.ROU', q_) == 0 and S0('L1.12.LIAB_SEWA', q_) == 0

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    n_ = rnd(x * 10 ** d); s = f"{abs(n_):0{d + 1}d}"
    b_, k_ = (s[:-d], s[-d:]) if d else (s, '')
    return ('-' if n_ < 0 else '') + f"{int(b_):,}".replace(',', '.') + (',' + k_ if d else '')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def bagi(a, b): return F(a) / b if b else F(0)           # pembagi yang dijaga (bagian P)

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ armada dan hari siap (K-10, K-11)
FL = {t: {} for t in T}
for v in V:
    akhir = F(UNIT0[v])
    for t in T:
        hk = DAYS[t] - LIBUR[t]
        sedia = akhir
        beli, keluar = Lv('L3.OPS38.PEMBELIAN_KAPAL', v, t), Lv('L3.OPS38.PELEPASAN_KAPAL', v, t)
        akhir = sedia + beli - keluar
        joff, hdock, hlib = Lv('L3.OPS38.JAM_OFF_HIRE', v, t), Lv('L3.OPS38.HARI_DOCKING', v, t), Lv('L3.OPS38.HARI_LIBUR_OPERASI', v, t)
        tdk = bagi(joff, JPH) + hdock
        hs = hk + hlib - tdk
        awak = sedia * AWAK[v]
        FL[t][v] = dict(hk=hk, sedia=sedia, beli=beli, keluar=keluar, akhir=akhir, joff=joff, hdock=hdock, hlib=hlib, tdk=tdk, hs=hs,
                        uhs=sedia * hs, awak=awak, ohs=awak * hs)

# ------------------------------------------------------------------ hari voyage, pendapatan (K-11b..K-16)
REV = {t: {} for t in T}
for t in T:
    for (v, c) in VC:
        L_ = lambda n_, lap='L3.OPS38.': Lc(lap + n_, v, c, t)
        mil = L_('MIL_VOYAGE'); mph = Lv('L3.OPS38.MIL_PER_HARI', v, t)
        hlayar = bagi(mil, mph)
        jam = [L_('JAM_NOR'), L_('JAM_MUAT'), L_('JAM_TUNGGU'), L_('JAM_BONGKAR')]
        lay = sum(jam); tunda = L_('JAM_TUNDA')
        hvoy = hlayar + bagi(lay, JPH) + bagi(tunda, JPH)
        vol = L_('VOL_VOYAGE') * (1 + SK['VOL'][t])
        subp = L_('SUBKON_PCT', 'L2.E6.')
        sub = vol * subp; sendiri = vol - sub
        ton = L_('TON_MUAT'); mef = min(ton, KAP[v])
        sewa_isi = ada('L3.OPS38.TARIF_SEWA_HARI', ix(v=v, c=c), t)
        tarif = L_('TARIF_SEWA_HARI') if sewa_isi else L_('TARIF_TON')
        frt = tarif * (hvoy if sewa_isi else mef)
        kot = vol * frt * (1 + SK['HARGA'][t])
        izin = L_('JAM_IZIN'); jl = max(F(0), lay - izin); tdem = L_('TARIF_DEM_HARI')
        lewat = vol * jl * bagi(tdem, JPH)
        tamb = vol * L_('TAMBAHAN_UNIT', 'L2.E6.')
        dis = L_('DISKON_PCT', 'L2.E6.'); pot = kot * dis
        kp = L_('SUSUT_PCT') * L_('PORSI_TANGGUNG'); klaim = kot * kp
        REV[t][(v, c)] = dict(mil=mil, mph=mph, hlayar=hlayar, jam=jam, lay=lay, tunda=tunda, hvoy=hvoy, vol=vol, subp=subp, sub=sub,
                              sendiri=sendiri, ton=ton, mef=mef, sewa_isi=sewa_isi, tarif=tarif, frt=frt, kot=kot, izin=izin, jl=jl,
                              tdem=tdem, lewat=lewat, tamb=tamb, dis=dis, pot=pot, kp=kp, klaim=klaim,
                              neto=kot + tamb + lewat - pot - klaim)
NETO_C = {t: {c: sum(REV[t][(v, c)]['neto'] for v in V) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(v, c)]['vol'] for v in V) for c in C} for t in T}
SENDIRI_V = {t: {v: sum(REV[t][(v, c)]['sendiri'] for c in C) for v in V} for t in T}
HVR = {t: {v: bagi(sum(REV[t][(v, c)]['sendiri'] * REV[t][(v, c)]['hvoy'] for c in C), SENDIRI_V[t][v]) for v in V} for t in T}   # K-11c
VPH = {t: {v: bagi(1, HVR[t][v]) for v in V} for t in T}

# ------------------------------------------------------------------ hari layar total dan pemakaian input (K-20, K-21)
OPS = {t: {} for t in T}
for t in T:
    for v in V:
        muat = sum(REV[t][(v, c)]['sendiri'] * REV[t][(v, c)]['hlayar'] for c in C)
        total = bagi(muat, 1 - BALLAST[v])
        OPS[t][v] = dict(muat=muat, total=total, pakai={m: total * STD[(v, m)] * (1 + SELISIH[m]) for m in M})
PAKAI_M = {t: {m: sum(OPS[t][v]['pakai'][m] for v in V) for m in M} for t in T}

# ------------------------------------------------------------------ pembelian dan persediaan input (K-22, K-23)
INV = {t: {} for t in T}
for m in M:
    su, sv = F(O['stok'][m]), F(O['pers'][m])
    pe = N('L2.E6.PORSI_ENERGI', ix(m=m))
    for i, t in enumerate(T):
        h0 = N('L3.OPS38.HARGA_BUNKER', '', t) if m == BBM else N('L2.E6.HARGA_LOKAL', ix(m=m), t)
        harga = h0 * (1 + SK['BAHAN'][t] * (1 - pe) + SK['ENERGI'][t] * pe)
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[T[nxt_i(i)]][m]
        target = pakai_n * DIO[m] / DAYS[t]
        mau = pakai + target - su
        beli = max(F(0), mau)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = bagi(sv + beli_rp, su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, mau=mau, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev)
        su, sv = akhir, ev

# ------------------------------------------------------------------ biaya kapal per kelas (K-23..K-27)
BO = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for v in V:
        o = OPS[t][v]; fl = FL[t][v]
        b_in = {m: o['pakai'][m] * INV[t][m]['avg'] for m in M}
        kel = lambda n_: sum((b_in[m] for m in M if KELOMPOK[m] == n_), F(0))
        s_ = {c: REV[t][(v, c)]['sendiri'] for c in C}
        uj = sum(s_[c] * Lc('L2.E6.UJ_LAYANAN', v, c, t) for c in C) * I
        rute = sum(s_[c] * Lc('L3.OPS38.PELABUHAN_VOYAGE', v, c, t) for c in C) * I
        tangani = sum(s_[c] * REV[t][(v, c)]['mef'] * Lc('L2.E6.TARIF_TANGANI', v, c, t) for c in C) * I
        vendor = sum(REV[t][(v, c)]['sub'] * Lc('L2.E6.TARIF_VENDOR', v, c, t) for c in C)
        servis = (o['total'] * SERVIS_KM[v] + fl['sedia'] * SERVIS_UNIT[v]) * I
        rusak = Lv('L2.E6.DARURAT', v, t)
        BO[t][v] = dict(b_in=b_in, bbm=kel('BBM'), awat=kel('PERAWATAN'), lain_in=kel('LAIN'), uj=uj, rute=rute, tangani=tangani,
                        vendor=vendor, servis=servis, rusak=rusak, pulih=rusak * KLAIM_PULIH[v])

# ------------------------------------------------------------------ aset kelolaan engine (K-28, K-28a, K-28b)
EA = {t: {} for t in T}
for v in V:
    dsaldo = F(DOCK0[v]); dbuka = F(DOCK0[v]); dbuka_sisa = dbuka
    nb = F(NB0[v]); uk = F(KELOLA0[v]); ubuka = F(NB0[v]); ubuka_sisa = ubuka
    bruto = F(0); potong = []                                              # harga perolehan pembelian yang masih dimiliki (K-28b)
    for t in T:
        # K-28 perawatan besar
        bayar = F(DOCK_BAYAR.get((v, t), 0))
        cic_d = [(tb, F(val, DOCK_INTERVAL[v])) for (vv, tb), val in DOCK_BAYAR.items()
                 if vv == v and mi(tb) <= mi(t) < mi(tb) + DOCK_INTERVAL[v]]
        am_baru = sum(x for _, x in cic_d)
        am_buka = min(dbuka / DOCK_SISA[v], dbuka_sisa) if v in DOCK_SISA else F(0)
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
                 if FL[tb][v]['beli'] and mi(tb) <= mi(t) < mi(tb) + UMUR_EKONOMIS[v]]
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
        d['bayar'] = F(SEWA_BAYAR); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for i, t in enumerate(T):
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(F(O['prepaid'], pembagi), pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += F(v_, MASA_MANFAAT)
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
        dasar = (GP[k] + TJ[k]) * IUPAH[t] * (1 + SK['UPAH'][t])
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        jam = harian = premi = F(0)
        if k == 'LANGSUNG':   # K-52
            jam = sum(REV[t][vc]['sendiri'] * Lc('L2.E6.JAM_ORANG_LAYANAN', *vc, t) for vc in VC)
            harian = jam * TARIF_JAM * IUPAH[t] * (1 + SK['UPAH'][t])
            premi = sum(REV[t][vc]['sendiri'] * Lc('L2.E6.PREMI_LAYANAN', *vc, t) for vc in VC) * IUPAH[t] * (1 + SK['UPAH'][t])
        upah_hb = harian + premi
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        kes = HC[k] * min(dasar, BKES) * TKES
        jht = HC[k] * min(dasar, BATAS['JHT']) * TJHT; jkk = HC[k] * min(dasar, BATAS['JKK']) * TJKK; jkm = HC[k] * min(dasar, BATAS['JKM']) * TJKM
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
    pool = {'sdm tidak langsung': SD[t]['TIDAK_LANGSUNG']['tot'] * BERSAMA_E, 'staf armada': SD[t]['STAF_PABRIK']['tot'] * BERSAMA_E,
            'penyusutan armada': peny_tuj(t, 'PABRIK') * BERSAMA_E, 'asuransi armada': asuransi}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I * (1 + (SK['ENERGI'][t] if g_ == 'utilitas pool' else 0))
    gerak = {g_: POOL_TARIF[g_][i] * uhs_tot * I * (1 + (SK['ENERGI'][t] if g_ == 'utilitas pool' else 0)) for g_ in POOL_TARIF}  # K-29a
    gerak_tot = sum(gerak.values())
    ovh_gerak = {v: (gerak_tot * uhs[v] / uhs_tot if uhs_tot else F(0)) for v in V}
    terpakai = {v: bagi(SENDIRI_V[t][v], VPH[t][v]) for v in V}        # K-31
    util = sum(terpakai.values()) / uhs_tot
    fs = min(F(1), util / KAPN)
    bas = {'orang': ohs, 'unit': uhs}
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {v: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][v] / sum(bas[POOL_BASIS[g_]].values()) for g_ in G} for v in V}
    Lg = SD[t]['LANGSUNG']
    for v in V:
        upah = Lg['tot'] * BERSAMA_E * awak[v] / awak_tot                           # K-33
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
O['saldo_laba'] = OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
assert O['saldo_laba'] == S0('L1.13.SALDO_LABA'), 'neraca pembuka tidak seimbang'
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
    listing = LISTING[t]
    jual_khusus = JUAL_KHUSUS[t]
    piut = {c: neto_c[c] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BERSAMA[t]
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL[t] + PP[t]['amort'] + bersama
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
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA[t]
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI[t]
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(neto_c[c] * PKENA[c] for c in C) * TPPN
    beli_b = sum(INV[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']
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
    pph_akhir = st['pph'] + pph - PPH25[t] - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + ovh_tunai) * HAKR / D
    imb = st['imb'] + IMBAL[t] - PESANGON.get(t, 0) + ukur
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
             + hasil + hasil_unit + PDPT_BUNGA[t] + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + uj + (kasbon - st['kasbon']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + (capex + dock_bayar + beli_unit) * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25[t] + pph29 + div + max(F(0), -rv))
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

# ------------------------------------------------------------------ TCE (K-O.1)
TCE = {t: {v: bagi(sum(REV[t][(v, c)][n_] for c in C for n_ in ('kot', 'tamb', 'lewat')) - BO[t][v]['bbm'] - BO[t][v]['rute'],
                   CO[t][v]['terpakai']) for v in V} for t in T}

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        out.append((t, 'mutasi saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', x['pph_awal'] + x['pph'] - PPH25[t] - x['pph29'] - x['pph_akhir']))
        for v in V:
            f = FL[t][v]; e = EA[t][v]
            awal = F(UNIT0[v]) if i == 0 else FL[T[i - 1]][v]['akhir']
            out.append((t, f'mutasi armada {v}', awal + f['beli'] - f['keluar'] - f['akhir']))
            out.append((t, f'mutasi nilai buku kapal kelolaan {v}', e['nb0'] + e['beli_rp'] - e['peny'] - e['nb_lepas'] - e['nb']))
            out.append((t, f'mutasi unit kelolaan {v}', e['uk0'] + e['ubeli'] - e['lepas_u'] - e['uk']))
            out.append((t, f'mutasi docking {v}', e['d0'] + e['bayar'] - e['amort'] - e['dsaldo']))
            out.append((t, f'unit-hari terpakai = jumlah voyage sendiri x hari voyage {v}',
                        CO[t][v]['terpakai'] - sum(REV[t][(v, c)]['sendiri'] * REV[t][(v, c)]['hvoy'] for c in C)))
            out.append((t, f'mutasi harga perolehan pembelian {v}', e['bruto0'] + e['beli_rp'] - e['bruto_lepas'] - e['bruto']))
            assert e['nb'] >= 0 and e['dsaldo'] >= 0 and f['hs'] > 0
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'stok akhir = target, atau di atasnya bila pembelian nol {m}', n['akhir'] - n['target'] if n['beli'] else min(F(0), n['akhir'] - n['target'])))
            out.append((t, f'nilai dipakai = beban per kelas {m}', n['nilai_pakai'] - sum(BO[t][v]['b_in'][m] for v in V)))
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][v]['ovh_alok'] for v in V) - c_['idle']))
        out.append((t, 'kontrol K-37: overhead kelas + menganggur - (pool + bertarif)',
                    sum(CO[t][v]['ovh'] for v in V) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'SDM langsung - upah awak kelas', SD[t]['LANGSUNG']['tot'] - sum(CO[t][v]['upah'] for v in V)))
        out.append((t, 'voyage = sendiri + carteran masuk', sum(r['vol'] - r['sendiri'] - r['sub'] for r in REV[t].values())))
        out.append((t, 'mutasi aset register', x['fa_h'] - x['fa_ak'] + x['adp'] - sum(d['h_awal'] - d['ak_awal'] + d['adp_awal'] + d['capex'] - d['peny'] - d['lepas_h'] + d['lepas_ak'] for d in FA[t].values())))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']
        print('==', t, 'pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'idle', rnd(x['idle']), 'util', round(float(c_['util']), 4), 'fs', round(float(c_['fs']), 4))
        for v in V:
            print('  ', v, float(FL[t][v]['sedia']), 'uhs', float(FL[t][v]['uhs']), 'terpakai', round(float(CO[t][v]['terpakai']), 3), 'layar', round(float(OPS[t][v]['total']), 4),
                  'hpp', rnd(CO[t][v]['hpp']), 'nb', rnd(EA[t][v]['nb']), 'laba', rnd(EA[t][v]['laba']), 'tce', rnd(TCE[t][v]))
        for m in M: print('  ', m, {k_: round(float(INV[t][m][k_]), 2) for k_ in ('pakai', 'target', 'beli', 'akhir', 'avg', 'ev')})
        for k_ in ('bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'op', 'inv', 'fin0', 'rv', 'kas', 'ppn_akhir', 'pph_akhir', 'mka', 'mkl', 'aset', 'liab', 'ek'):
            print('  ', k_, fmt(x[k_], 0), end=';')
        print()
        print('   premi+harian', float(SD[t]['LANGSUNG']['upah_hb']), 'PV', rnd(PV))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
    # isian yang tidak pernah dibaca: hanya boleh yang memang tidak mengubah angka
    print('isian tak terbaca:', sorted({k_ for k_ in _IS if k_ not in DIBACA}))
