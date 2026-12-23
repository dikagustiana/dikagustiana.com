# Hitung tangan KUNCI OPS-43, langsung dari KEBIJAKAN.md OPS-43 dan masukan/*.csv apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Pola lapis umum dari skenario_ops40/hitung.py setelah membaca ulang K-01..K-09 dan K-40..K-104 OPS-43.
import csv
from fractions import Fraction as F
OUT = '/home/claude/backtest/OPS-43'
MAS = OUT + '/masukan'
def baca(p):
    with open(p, encoding='utf-8') as f_: return list(csv.DictReader(f_))

# ------------------------------------------------------------------ masukan
PER = baca(MAS + '/periode.csv')
T = [r_['periode'] for r_ in PER]
DAYS = {r_['periode']: int(r_['hari_kalender']) for r_ in PER}
assert all(r_['status'] == 'BP' for r_ in PER)
ANG = baca(MAS + '/anggota.csv')
def anggota(d): return [r_['anggota'] for r_ in ANG if r_['dimensi'] == d]
TP, C, Q, M, G, K, A = [anggota(d) for d in 'tcqmgka']
DM, AL, LP = 'dermaga tambat', 'alat bongkar muat', 'lapangan penumpukan'
KT, SP = 'pemilik barang kontrak', 'pemilik barang spot'
JK, BM, TG = 'jasa kapal', 'bongkar muat', 'timbang dan gerbang'
AB, SC = 'air bersih', 'suku cadang alat'
KI, RK = 'kredit investasi', 'rekening koran'
SW, DEPT = 'alat angkat sewa', 'keuangan dan umum'
assert TP == [DM, AL, LP] and C == [KT, SP] and Q == [JK, BM, TG] and M == [AB, SC] and len(G) == 10
assert anggota('f') == [KI, RK] and anggota('l') == [SW] and anggota('d') == [DEPT]
def ix(**kw): return '|'.join(f'{a_}={b_}' for a_, b_ in kw.items())
IS = {}
for r_ in baca(MAS + '/isian.csv'):
    k_ = (r_['id'], r_['indeks'], r_['periode'])
    assert k_ not in IS, k_
    IS[k_] = r_['nilai']
PAKAI_IS = set()                       # isian yang sudah dibaca; diperiksa habis di akhir
def teks(id_, idx, t):
    for p in (t, '*'):                 # K-04: isian berperiode menimpa '*'
        if (id_, idx, p) in IS:
            PAKAI_IS.add((id_, idx, p)); return IS[(id_, idx, p)]
    return None
def v0(id_, t, kosong=F(0), /, **kw):
    x_ = teks(id_, ix(**kw), t)
    return kosong if x_ in (None, '') else F(x_)
SA = {(r_['id'], r_['indeks']): F(r_['nilai']) for r_ in baca(MAS + '/saldo_awal.csv')}
PAKAI_SA = set()
def s0(id_, **kw):
    k_ = (id_, ix(**kw)); PAKAI_SA.add(k_); return SA.get(k_, F(0))
TB0 = {r_['akun']: F(r_['nilai']) for r_ in baca(MAS + '/tb_awal.csv')}

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]     # K-03
def mi(ym):
    y, m = ym.split('-')[:2]; return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07) dan skenario (K-08)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for t in T:
    assert teks('L1.1.STATUS', '', t) == 'BP'
    a *= 1 + v0('L1.1.INFLASI', t); b *= 1 + v0('L1.1.NAIK_UPAH', t); IINF[t] = a; IUPAH[t] = b
    for s_ in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH'): assert v0('L1.17.SKEN_' + s_, t) == 0   # skenario dasar

# ------------------------------------------------------------------ kapasitas, terjual, layanan (K-20..K-23a)
V = {}
for t in T:
    D = DAYS[t]; o = 'L3.OPS43.'
    fisik = {tp: v0(o + 'KAPASITAS_FISIK', t, t=tp) for tp in TP}
    jam_op = {tp: v0(o + 'JAM_OPERASI_HARI', t, t=tp) for tp in TP}
    hjual = {tp: D - v0('L2.E5.HARI_TUTUP', t, t=tp) for tp in TP}
    turun = {tp: v0(o + 'JAM_TURUN_ALAT', t, t=tp) for tp in TP}
    henti = {tp: v0(o + 'JAM_HENTI_ALAT', t, t=tp) for tp in TP}
    phenti = {tp: v0(o + 'PORSI_HENTI_PELANGGAN', t, t=tp) for tp in TP}
    hilang = {tp: henti[tp] * (1 - phenti[tp]) for tp in TP}
    siap = {tp: 1 - (turun[tp] + hilang[tp]) / (hjual[tp] * jam_op[tp]) for tp in TP}
    tutup = {tp: fisik[tp] * (1 - siap[tp]) for tp in TP}
    sedia = {tp: fisik[tp] - tutup[tp] for tp in TP}
    kap = {tp: sedia[tp] * hjual[tp] * jam_op[tp] for tp in TP}
    luas = {tp: sedia[tp] * v0(o + 'LUAS_PER_UNIT', t, t=tp) for tp in TP}
    minta = {(tp, c): v0(o + 'JAM_DIMINTA', t, t=tp, c=c) for tp in TP for c in C}
    minta_t = {tp: sum(minta[tp, c] for c in C) for tp in TP}
    jual = {(tp, c): minta[tp, c] if minta_t[tp] <= kap[tp] else minta[tp, c] * kap[tp] / minta_t[tp] for tp in TP for c in C}
    tolak = {k_: minta[k_] - jual[k_] for k_ in jual}
    jual_t = {tp: sum(jual[tp, c] for c in C) for tp in TP}
    okup = sum(jual_t.values()) / sum(kap.values())
    # intensitas layanan (K-23)
    prod, tpt = v0(o + 'PRODUKTIVITAS_ALAT', t), v0(o + 'TON_PER_TRUK', t)
    padat, dwell = v0(o + 'KEPADATAN_TUMPUK', t), v0(o + 'DWELL_RATA', t)
    inten = {(q, tp): F(0) for q in Q for tp in TP}
    inten[JK, DM] = 1 / (v0(o + 'JAM_TAMBAT_KUNJUNGAN', t) * v0(o + 'METER_PER_KAPAL', t))
    inten[BM, AL] = prod
    inten[TG, AL] = prod / tpt
    inten[TG, LP] = padat / (dwell * tpt)
    vol = {(q, c): sum(jual[tp, c] * inten[q, tp] for tp in TP) for q in Q for c in C}
    vol_q = {q: sum(vol[q, c] for c in C) for q in Q}
    jo_unit = {DM: v0('L2.E5.JAM_ORANG_UNIT', t, t=DM), LP: v0('L2.E5.JAM_ORANG_UNIT', t, t=LP),
               AL: v0(o + 'ORANG_PER_REGU', t) + v0(o + 'JAM_MEKANIK_PER_JAM', t)}
    jo = {tp: jual_t[tp] * jo_unit[tp] for tp in TP}
    ja = {tp: jual_t[tp] * v0('L2.E5.JAM_ALAT_UNIT', t, t=tp) for tp in TP}
    hk = D - v0('L1.1.HARI_LIBUR', t)
    V[t] = dict(fisik=fisik, jam_op=jam_op, hjual=hjual, turun=turun, henti=henti, hilang=hilang, siap=siap, tutup=tutup, sedia=sedia,
                kap=kap, luas=luas, minta=minta, minta_t=minta_t, jual=jual, tolak=tolak, jual_t=jual_t, okup=okup, inten=inten,
                vol=vol, vol_q=vol_q, jo_unit=jo_unit, jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()),
                sw_tot=sum(jual_t.values()), fs=min(F(1), okup / v0('L2.E5.OKUPANSI_NORMAL', t)),
                ton_lap={c: jual[LP, c] * padat / dwell for c in C},
                hc_butuh=sum(jo.values()) / (v0('L2.E5.JAM_ORANG_HARI', t) * hk), hc_ada=v0('L2.E5.HC_HARIAN', t))

# ------------------------------------------------------------------ bahan (K-24, K-26, K-27)
def pakai(t, m):
    if m == SC: return V[t]['jual_t'][AL] * v0('L3.OPS43.SUKU_CADANG_PER_JAM', t)
    return V[t]['vol_q'][JK] * v0('L3.OPS43.AIR_PER_KUNJUNGAN', t)
BH = {t: {} for t in T}
for m in M:
    sq, sv = s0('L2.E5.STOK_UNIT', m=m), s0('L2.E5.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use, use_n, dio = pakai(t, m), pakai(nxt_t(i), m), v0('L2.E5.DIO_BAHAN', t, m=m)
        target = use_n * dio / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = v0('L3.OPS43.HARGA_SUKU_CADANG', t) if m == SC else v0('L2.E5.HARGA_LOKAL', t, m=m)
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli)
        d = dict(sq=sq, sv=sv, use=use, use_n=use_n, dio=dio, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg, use_rp=use * avg)
        sq, sv = sq + beli - use, sv + beli_rp - use * avg
        d.update(eq=sq, ev=sv); BH[t][m] = d

# ------------------------------------------------------------------ aset tetap (K-60..K-63)
TUJ = {a_: teks('L1.11.TUJUAN', ix(a=a_), T[0]) for a_ in A}
FA = {t: {} for t in T}
for a_ in A:
    harga, akum, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert harga == v0('L1.11.HARGA_AWAL', T[0], a=a_) and akum == v0('L1.11.AKUM_AWAL', T[0], a=a_)
    umur, sisa = v0('L1.11.UMUR', T[0], a=a_), v0('L1.11.NILAI_SISA', T[0], a=a_)
    siap_, lepas_ = teks('L1.11.BULAN_SIAP', ix(a=a_), T[0]), teks('L1.11.BULAN_LEPAS', ix(a=a_), T[0])
    mulai = teks('L1.11.TGL', ix(a=a_), T[0]) or siap_
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=v0('L1.11.CAPEX', t, a=a_), peny=F(0), lepas_h=F(0), lepas_ak=F(0),
                 hasil=v0('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), pindah=F(0), umur=umur, sisa=sisa)
        adp += d['capex']
        if siap_ == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas_ == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum); harga = akum = F(0)
        elif harga > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
            d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d
def peny_tuj(t, u): return sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == u)

# ------------------------------------------------------------------ sewa (K-64) dan biaya dibayar di muka (K-65)
MULAI_SEWA = teks('L1.12.MULAI_SEWA', ix(l=SW), T[0]); assert teks('L1.12.TUJUAN_SEWA', ix(l=SW), T[0]) == 'PABRIK'
MASA_SEWA = int(v0('L1.12.MASA_SEWA', T[0], l=SW)); r = v0('L1.12.DISKONTO', T[0], l=SW) / 12
BAYAR0 = v0('L1.12.BAYAR_SEWA', MULAI_SEWA, l=SW)
PV = sum(BAYAR0 / (1 + r) ** n_ for n_ in range(MASA_SEWA))         # anuitas di muka, pembayaran pertama tidak didiskonto
LS = {}
liab, rou = s0('L1.12.LIAB_SEWA', l=SW), s0('L1.12.ROU', l=SW)
for t in T:
    aktif = mi(MULAI_SEWA) <= mi(t) < mi(MULAI_SEWA) + MASA_SEWA
    d = dict(liab_awal=liab, rou_awal=rou, tambah=PV if t == MULAI_SEWA else F(0), bunga=liab * r, bayar=v0('L1.12.BAYAR_SEWA', t, l=SW),
             peny=PV / MASA_SEWA if aktif else F(0))
    liab += d['tambah'] + d['bunga'] - d['bayar']; rou += d['tambah'] - d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}
pre = pre0 = s0('L1.12.PREPAID_SALDO')
MASA = v0('L1.12.MASA_MANFAAT', T[0]); assert teks('L1.12.SISA_MASA_AWAL', '', T[0]) is None
for i, t in enumerate(T):
    amort_a = pre0 / MASA if i < MASA else F(0)
    amort_b = sum(v0('L1.12.PREPAID_BAYAR', tj) / MASA for tj in T if mi(tj) <= mi(t) < mi(tj) + MASA)
    d = dict(awal=pre, bayar=v0('L1.12.PREPAID_BAYAR', t), amort=amort_a + amort_b)
    pre += d['bayar'] - d['amort']; d['akhir'] = pre; PP[t] = d

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
def batas(id_, x_, t):
    y = teks(id_, '', t); return x_ if y in (None, '') else min(x_, F(y))
for t in T:
    nm, v, U = int(t[-2:]), V[t], IUPAH[t]
    for k in K:
        hc = v0('L1.9.HC_DASAR', t, k=k) + v0('L1.9.HC_KHUSUS', t, k=k)
        dasar = (v0('L1.9.GAJI_POKOK', t, k=k) + v0('L1.9.TUNJANGAN', t, k=k)) * U
        lembur = v0('L1.9.LEMBUR_PCT', t, k=k)
        d = dict(hc=hc, dasar=dasar, lembur=lembur, gaji=hc * dasar * (1 + lembur), harian=F(0), tkbm=F(0))
        if k == 'LANGSUNG':                                               # K-52
            jam = sum(v['jo'][tp] for tp in TP if teks('L2.E5.BASIS_UPAH', ix(t=tp), t) == 'JAM')
            d['harian'] = jam * v0('L1.9.TARIF_JAM_HARIAN', t) * U
            d['tkbm'] = v['vol_q'][BM] * v0('L3.OPS43.TARIF_TKBM', t) * U
        d['uv'] = d['harian'] + d['tkbm']
        d['thr'] = hc * dasar * v0('L1.9.FAKTOR_THR', t, k=k) / 12
        d['bon'] = hc * dasar * v0('L1.9.FAKTOR_BONUS', t, k=k) / 12
        for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            d[p] = hc * batas('L1.9.BATAS_' + p, dasar, t) * v0('L1.9.TARIF_' + p, t)
        d['bpjs'] = d['KES'] + d['JHT'] + d['JKK'] + d['JKM'] + d['JP']
        d['thr_aw'], d['bon_aw'] = thr_b[k], bon_b[k]
        d['thr_bayar'] = thr_b[k] + d['thr'] if nm == v0('L1.9.BULAN_THR', t) else F(0)
        d['bon_bayar'] = bon_b[k] + d['bon'] if nm == v0('L1.9.BULAN_BONUS', t) else F(0)
        thr_b[k] += d['thr'] - d['thr_bayar']; bon_b[k] += d['bon'] - d['bon_bayar']
        d['thr_ak'], d['bon_ak'] = thr_b[k], bon_b[k]
        d['tot'] = d['gaji'] + d['uv'] + d['thr'] + d['bon'] + d['bpjs']
        d['ug'] = (d['gaji'] + d['uv']) * v0('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        d['ub'] = d['bpjs'] * v0('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = d

# ------------------------------------------------------------------ biaya operasi dan beban pokok (K-27..K-38)
POOL_ID = {G[3]: 'LISTRIK', G[4]: 'AIR', G[5]: 'PEML_ALAT', G[6]: 'PEML_BANG', G[7]: 'KEBERSIHAN', G[8]: 'MUTU', G[9]: 'ASURANSI'}
BASIS = dict(zip(G, ['jo', 'jo', 'ja', 'ja', 'sw', 'ja', 'luas', 'luas', 'sw', 'ja']))
CO = {}
for t in T:
    I, v = IINF[t], V[t]
    pb = v0('L2.E5.PORSI_BERSAMA', t)
    solar = {tp: (v['ja'][tp] if tp == AL else F(0)) * v0('L3.OPS43.SOLAR_PER_JAM', t) * v0('L3.OPS43.HARGA_SOLAR', t) * I for tp in TP}
    peny_pabrik = peny_tuj(t, 'PABRIK') + LS[t]['peny']
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: peny_pabrik * pb}
    for g_, kd in POOL_ID.items(): pool[g_] = v0(f'L2.E5.POOL_{kd}_DASAR', t) * I
    tarif_g = {g_: v0(f'L2.E5.POOL_{POOL_ID[g_]}_TARIF', t) for g_ in (G[3], G[4], G[5])}
    gerak = {G[3]: tarif_g[G[3]] * v['ja_tot'] * I, G[4]: tarif_g[G[4]] * v['sw_tot'] * I, G[5]: tarif_g[G[5]] * v['ja_tot'] * I}
    ovh_gerak = {tp: (gerak[G[3]] + gerak[G[5]]) * v['ja'][tp] / v['ja_tot'] + gerak[G[4]] * v['jual_t'][tp] / v['sw_tot'] for tp in TP}
    pv = {g_: v0('L2.E5.POOL_VAR_PCT', t, g=g_) for g_ in G}
    var = {g_: pool[g_] * pv[g_] for g_ in G}; tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * v['fs'] for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    bs = {'jo': v['jo'], 'ja': v['ja'], 'sw': v['jual_t'], 'luas': v['luas']}
    alok = {tp: {g_: (var[g_] + serap[g_]) * bs[BASIS[g_]][tp] / sum(bs[BASIS[g_]].values()) for g_ in G} for tp in TP}
    ovh_alok = {tp: sum(alok[tp].values()) for tp in TP}
    ovh = {tp: ovh_alok[tp] + ovh_gerak[tp] for tp in TP}
    upah = {tp: SD[t]['LANGSUNG']['tot'] * pb * v['jo'][tp] / v['jo_tot'] for tp in TP}
    bahan_t = {tp: BH[t][SC]['use_rp'] if tp == AL else F(0) for tp in TP}
    hpp_t = {tp: bahan_t[tp] + upah[tp] + solar[tp] + ovh[tp] for tp in TP}
    hpp_q = {q: BH[t][AB]['use_rp'] if q == JK else F(0) for q in Q}
    hpp_tq = sum(hpp_t.values()) + sum(hpp_q.values())
    CO[t] = dict(solar=solar, solar_tot=sum(solar.values()), peny_pabrik=peny_pabrik, pool=pool, tarif_g=tarif_g, gerak=gerak, ovh_gerak=ovh_gerak,
                 pv=pv, var=var, tet=tet, serap=serap, idle=idle, alok=alok, ovh_alok=ovh_alok, ovh=ovh, upah=upah, bahan_t=bahan_t,
                 hpp_t=hpp_t, hpp_q=hpp_q, hpp_tq=hpp_tq, hpp=hpp_tq + idle,
                 tunai=sum(pool[g_] for g_ in POOL_ID) + sum(gerak.values()) + sum(solar.values()),       # K-38
                 f_perawatan=pool[G[5]] + gerak[G[5]] + BH[t][SC]['use_rp'])

# ------------------------------------------------------------------ pendapatan, beban, pajak, kas
GA_AKUN = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK',
           'PERJALANAN': 'GA_PERJALANAN', 'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI', 'TI': 'GA_TI',
           'PEML_KANTOR': 'GA_PEML_KANTOR', 'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN', 'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
st = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
          ak={c: s0('L2.E5.ASET_KONTRAK', c=c) for c in C}, muka={c: s0('L2.E5.SALDO_MUKA', c=c) for c in C},
          dep={c: s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C}, akr=s0('L1.12.AKRUAL'), prov=s0('L1.12.PROVISI'), ub=s0('L1.14.UTANG_BAHAN'),
          ul=s0('L1.14.UTANG_LAIN'), ug=sum(s0('L1.9.UTANG_GAJI', k=k) for k in K), ubp=sum(s0('L1.9.UTANG_BPJS', k=k) for k in K),
          thr=sum(s0('L1.9.UTANG_THR', k=k) for k in K), bon=sum(s0('L1.9.UTANG_BONUS', k=k) for k in K), imb=s0('L1.9.LIAB_IMBALAN'),
          ppn=s0('L1.13.SALDO_PPN'), pph_u=s0('L1.13.UTANG_PPH'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'),
          oci=s0('L1.13.AKUM_OCI'), sl=s0('L1.13.SALDO_LABA'), ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RK),
          pers=sum(s0('L2.E5.SALDO_BAHAN', m=m) for m in M), pre=pre0, lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
def mk_aset(s): return sum(s['piut'].values()) - sum(s['ckpn'].values()) + s['pers'] + sum(s['ak'].values()) + s['pre']          # K-95
def mk_liab(s): return (s['ub'] + s['ul'] + s['akr'] + s['thr'] + s['ug'] + s['ubp'] + s['bon'] + s['imb'] + s['pph_u'] + s['ppn']
                        + s['prov'] + sum(s['muka'].values()) + sum(s['dep'].values()))                                         # K-96
st['mka'], st['mkl'] = mk_aset(st), mk_liab(st)
FA0 = sum(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) + s0('L1.11.ADP', a=a_) for a_ in A)
OPEN = dict(st, fa=FA0, aset=st['kas'] + st['mka'] + FA0 + s0('L1.12.ROU', l=SW) + st['dta'],
            liab=st['mkl'] + st['ki'] + st['rk'] + s0('L1.12.LIAB_SEWA', l=SW), ek=st['modal'] + st['sl'] + st['oci'])
R = {}
assert teks('L1.12.JENIS', ix(f=KI), T[0]) == 'BERJANGKA' and teks('L1.12.JENIS', ix(f=RK), T[0]) == 'REVOLVER'
for t in T:
    D, I, v, co = DAYS[t], IINF[t], V[t], CO[t]; o = 'L3.OPS43.'
    x = dict(awal=dict(st))
    # tarif dan pendapatan kapasitas (K-10..K-14)
    rev = {}
    for tp in TP:
        for c in C:
            dermaga = v0(o + 'TARIF_TAMBAT', t, c=c) * v0(o + 'GT_PER_METER', t, t=tp) / v0(o + 'JAM_ETMAL', t)
            bebas = min(F(1), v0(o + 'HARI_BEBAS', t, c=c) / v0(o + 'DWELL_RATA', t)); lanjut = v0(o + 'PORSI_HARI_LANJUT', t, c=c)
            rata = (1 - lanjut) * v0(o + 'TARIF_TUMPUK_DASAR', t, t=tp, c=c) + lanjut * v0(o + 'TARIF_TUMPUK_LANJUT', t, t=tp, c=c)
            tumpuk = (1 - bebas) * rata; tef = dermaga + tumpuk
            pd, pk = v0(o + 'DISKON_NOTA', t, t=tp, c=c), v0(o + 'KLAIM_SUSUT_PCT', t, t=tp, c=c)
            kot = max(v['jual'][tp, c], v0('L2.E5.MIN_TAGIH', t, t=tp, c=c)) * tef
            pot = kot * pd; kl = (kot - pot) * pk
            rev[tp, c] = dict(dermaga=dermaga, tumpuk=tumpuk, bebas=bebas, rata=rata, tef=tef, pd=pd, pk=pk, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    # layanan (K-15)
    tq = {(q, c): v0(o + {JK: 'TARIF_JASA_KAPAL', BM: 'TARIF_BONGKAR_MUAT', TG: 'TARIF_GERBANG'}[q], t, c=c) for q in Q for c in C}
    lay = {k_: v['vol'][k_] * tq[k_] for k_ in tq}
    kapas_c = {c: sum(rev[tp, c]['neto'] for tp in TP) for c in C}; lay_c = {c: sum(lay[q, c] for q in Q) for c in C}
    neto_c = {c: kapas_c[c] + lay_c[c] for c in C}; pend = sum(neto_c.values())
    # pembayaran di muka, uang jaminan, aset kontrak (K-18..K-19a)
    terima = {c: v0('L2.E5.TERIMA_MUKA', t, c=c) for c in C}
    diakui = {c: sum((v0('L2.E5.TERIMA_MUKA', tj, c=c) / v0('L2.E5.MASA_MUKA', tj, c=c) for tj in T
                      if v0('L2.E5.TERIMA_MUKA', tj, c=c) and mi(tj) <= mi(t) < mi(tj) + v0('L2.E5.MASA_MUKA', tj, c=c)), F(0)) for c in C}
    muka = {c: st['muka'][c] + terima[c] - diakui[c] for c in C}
    dpt, dpk, dpp = [{c: v0('L2.E5.DEPOSIT_' + n_, t, c=c) for c in C} for n_ in ('TERIMA', 'KEMBALI', 'POTONG')]
    dep = {c: st['dep'][c] + dpt[c] - dpk[c] - dpp[c] for c in C}
    hbn = {c: v0(o + 'HARI_BELUM_NOTA', t, c=c) for c in C}
    ak = {c: kapas_c[c] * hbn[c] / D for c in C}
    # beban penjualan (K-13, K-40..K-44, K-90)
    kirim = sum(sum(v['jual'][tp, c] for tp in TP) * v0('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * v0('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = v0('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(v0('L1.8.LISTING', t, c=c) for c in C); jual_khusus = sum(v0('L2.E5.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    tppn, pkena = v0('L1.13.TARIF_PPN', t), {c: v0('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    dso, cpct = {c: v0('L1.14.DSO', t, c=c) for c in C}, {c: v0('L1.14.CKPN_PCT', t, c=c) for c in C}
    tagihan = {c: neto_c[c] - diakui[c] for c in C}
    piut = {c: tagihan[c] * (1 + pkena[c] * tppn) * dso[c] / D for c in C}; ckpn = {c: piut[c] * cpct[c] for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual, peny_umum = peny_tuj(t, 'JUAL'), peny_tuj(t, 'UMUM')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {g_: v0(f'L1.10.{g_}_DASAR', t, d=DEPT) * I for g_ in GA_AKUN}; ga_tot = sum(ga.values())
    imbal, pesangon, ukur = v0('L1.9.IMBALAN_KERJA', t), v0('L1.9.BAYAR_PESANGON', t), v0('L1.9.UKUR_ULANG', t)
    bersama = v0('L1.18.BIAYA_BERSAMA', t) * v0('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A); dep_potong = sum(dpp.values())
    prov_b, prov_p, lain_in = v0('L1.12.PROVISI_BEBAN', t), v0('L1.12.PROVISI_PAKAI', t), v0('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + dep_potong + lain_in - prov_b
    ebit = pend - co['hpp'] - bj - bu + lain
    peny_at = sum(FA[t][a_]['peny'] for a_ in A); peny_tot = peny_at + LS[t]['peny']
    bunga_ki = st['ki'] * v0('L1.12.BUNGA_PCT', t, f=KI) / 12; bunga_rk = st['rk'] * v0('L1.12.BUNGA_PCT', t, f=RK) / 12
    pbunga = v0('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pbunga; lsp = ebit - keu
    # PPh (K-83..K-87)
    lsp_ytd, kor_ytd = st['lsp_ytd'] + lsp, st['kor_ytd'] + v0('L1.13.KOREKSI', t)
    pkp = lsp_ytd + kor_ytd - v0('L1.13.RUGI_FISKAL_AWAL', t); pph_ytd = max(F(0), pkp) * v0('L1.13.TARIF_PPH', t); pph = pph_ytd - st['pph_ytd']
    dta = v0('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_tangguh = st['dta'] - dta
    lb = lsp - pph - b_tangguh; oci = -ukur
    pph25, pph29 = v0('L1.13.PPH25', t), v0('L1.13.BAYAR_PPH29', t); pph_u = st['pph_u'] + pph - pph25 - pph29
    # PPN (K-80..K-82)
    dasar_k = {c: (neto_c[c] - diakui[c] + terima[c]) * pkena[c] for c in C}; ppn_k = sum(dasar_k.values()) * tppn
    beli_b = sum(BH[t][m]['beli_rp'] for m in M); capex = sum(FA[t][a_]['capex'] for a_ in A)
    dasar_lain = ga_tot + co['tunai'] + kirim + promosi + listing + jual_khusus
    pm = tppn * v0('L1.13.PORSI_PPN_MASUKAN', t)
    ppn_m = (beli_b + dasar_lain + capex) * pm; setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppn_k - ppn_m - setor
    # modal kerja (K-90..K-96)
    dpo_b, dpo_l, hakr = v0('L1.14.DPO_BAHAN', t), v0('L1.14.DPO_LAIN', t), v0('L1.12.HARI_AKRUAL', t)
    n = dict(piut=piut, ckpn=ckpn, ak=ak, muka=muka, dep=dep, ub=beli_b * (1 + pm) * dpo_b / D, ul=dasar_lain * (1 + pm) * dpo_l / D,
             akr=(ga_tot + co['tunai']) * hakr / D, imb=st['imb'] + imbal - pesangon + ukur, prov=st['prov'] + prov_b - prov_p,
             pers=sum(BH[t][m]['ev'] for m in M), thr=sum(SD[t][k]['thr_ak'] for k in K), bon=sum(SD[t][k]['bon_ak'] for k in K),
             ug=sum(SD[t][k]['ug'] for k in K), ubp=sum(SD[t][k]['ub'] for k in K), pre=PP[t]['akhir'], ppn=ppn, pph_u=pph_u, dta=dta,
             modal=st['modal'] + v0('L1.13.SETOR_MODAL', t), oci=st['oci'] + oci, lsp_ytd=lsp_ytd, kor_ytd=kor_ytd, pph_ytd=pph_ytd)
    n['mka'], n['mkl'] = mk_aset(n), mk_liab(n)
    # arus kas (K-103, K-71)
    op = lb + peny_tot + b_tangguh - laba_lepas - (n['mka'] - st['mka']) + (n['mkl'] - st['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A); inv = hasil - capex
    cair, angs, divd = v0('L1.12.CAIR', t, f=KI), v0('L1.12.ANGSURAN', t, f=KI), v0('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + v0('L1.13.SETOR_MODAL', t) - divd
    kas_pre = st['kas'] + op + inv + fin0; kmin, plafon = v0('L1.12.KAS_MIN', t), v0('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plafon - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    n.update(kas=kas_pre + rv, ki=st['ki'] + cair - angs, rk=st['rk'] + rv, sl=st['sl'] + lb - divd)
    # kas metode langsung (pemeriksaan silang)
    sdm_kas = (sum(SD[t][k]['gaji'] + SD[t][k]['uv'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
               - (n['ug'] - st['ug']) - (n['ubp'] - st['ubp']))
    masuk = (sum((tagihan[c] + terima[c]) * (1 + pkena[c] * tppn) - (piut[c] - st['piut'][c]) - (ak[c] - st['ak'][c]) + dpt[c] - dpk[c] for c in C)
             + hasil + pbunga + lain_in + cair + max(F(0), rv))
    keluar = ((beli_b + dasar_lain + capex) * (1 + pm) - (n['ub'] - st['ub']) - (n['ul'] - st['ul']) - (n['akr'] - st['akr']) + komisi + bersama
              + sdm_kas + pesangon + prov_p + PP[t]['bayar'] + LS[t]['bayar'] + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + divd + max(F(0), -rv))
    fa_h, fa_ak, adp = [sum(FA[t][a_][k_] for a_ in A) for k_ in ('h', 'ak', 'adp')]
    aset = n['kas'] + n['mka'] + fa_h - fa_ak + adp + LS[t]['rou'] + dta
    liab = n['mkl'] + n['ki'] + n['rk'] + LS[t]['liab']; ek = n['modal'] + n['sl'] + n['oci']
    x.update(n)
    x.update(rev=rev, tq=tq, lay=lay, kapas_c=kapas_c, lay_c=lay_c, neto_c=neto_c, pend=pend, terima=terima, diakui=diakui, dpt=dpt, dpk=dpk,
             dpp=dpp, hbn=hbn, hpp=co['hpp'], idle=co['idle'], kirim=kirim, komisi=komisi, promosi=promosi, listing=listing, jual_khusus=jual_khusus,
             pkena=pkena, tppn=tppn, dso=dso, cpct=cpct, tagihan=tagihan, bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum,
             imbal=imbal, pesangon=pesangon, ukur=ukur, bersama=bersama, bu=bu, laba_lepas=laba_lepas, dep_potong=dep_potong, prov_b=prov_b,
             prov_p=prov_p, lain_in=lain_in, lain=lain, ebit=ebit, peny_at=peny_at, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki,
             bunga_rk=bunga_rk, pbunga=pbunga, keu=keu, lsp=lsp, pkp=pkp, pph=pph, b_tangguh=b_tangguh, lb=lb, oci_b=oci, lk=lb + oci, pph25=pph25,
             pph29=pph29, dasar_k=dasar_k, ppn_k=ppn_k, beli_b=beli_b, capex=capex, dasar_lain=dasar_lain, pm=pm, ppn_m=ppn_m, setor=setor, dpo_b=dpo_b,
             dpo_l=dpo_l, hakr=hakr, op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, divd=divd, fin0=fin0, kas_pre=kas_pre, kmin=kmin, rv=rv, fin=fin,
             masuk=masuk, keluar=keluar, kas_langsung=st['kas'] + masuk - keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, aset=aset, liab=liab, ek=ek)
    R[t] = x
    st = n

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('awal', 'jumlah tb_awal', sum(TB0.values())), ('awal', 'aset - liabilitas - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek'])]
    kred = {'CKPN': -sum(OPEN['ckpn'].values()), 'PIUTANG': sum(OPEN['piut'].values()), 'KAS': OPEN['kas'], 'PERS_BAHAN': OPEN['pers'],
            'K5_ASET_KONTRAK': sum(OPEN['ak'].values()), 'K5_JAMINAN': -sum(OPEN['dep'].values()), 'UTANG_BANK': -OPEN['ki'] - OPEN['rk'],
            'PREPAID': OPEN['pre'], 'AKRUAL': -OPEN['akr'], 'PROVISI': -OPEN['prov'], 'UTANG_USAHA': -OPEN['ub'], 'UTANG_LAIN': -OPEN['ul'],
            'UTANG_GAJI': -OPEN['ug'], 'UTANG_BPJS': -OPEN['ubp'], 'UTANG_THR': -OPEN['thr'], 'LIAB_IMBALAN': -OPEN['imb'], 'UTANG_PPN': -OPEN['ppn'],
            'UTANG_PPH': -OPEN['pph_u'], 'ASET_PAJAK_TANGGUHAN': OPEN['dta'], 'MODAL': -OPEN['modal'], 'SALDO_LABA': -OPEN['sl'],
            'ASET_TETAP': sum(s0('L1.11.HARGA', a=a_) for a_ in A), 'AKUM': -sum(s0('L1.11.AKUM', a=a_) for a_ in A)}
    assert set(kred) == set(TB0)
    for k_, y in kred.items(): out.append(('awal', 'tb_awal lawan saldo_awal', TB0[k_] - y))
    for t in T:
        x, v, co, z = R[t], V[t], CO[t], R[t]['awal']
        out += [(t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']),
                (t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']),
                (t, 'kas awal + arus kas bersih - kas akhir', z['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas']),
                (t, 'pool dasar - (alokasi + menganggur)', sum(co['pool'].values()) - sum(co['ovh_alok'].values()) - co['idle']),
                (t, 'bagian mengikuti kegiatan - pembebanan ke tipe', sum(co['gerak'].values()) - sum(co['ovh_gerak'].values())),
                (t, 'SDM LANGSUNG - upah langsung tipe', SD[t]['LANGSUNG']['tot'] - sum(co['upah'].values())),
                (t, 'pemakaian bahan Rp - bahan di beban pokok', sum(BH[t][m]['use_rp'] for m in M) - sum(co['bahan_t'].values()) - sum(co['hpp_q'].values())),
                # beban pokok menurut sifat = menurut fungsi
                (t, 'beban pokok menurut sifat - menurut fungsi', sum(BH[t][m]['use_rp'] for m in M) + sum(SD[t][k]['tot'] for k in K[:3])
                 + co['peny_pabrik'] + co['tunai'] - x['hpp']),
                (t, 'mutasi aset tetap', x['fa_h'] + x['adp'] - x['fa_ak'] - sum(d['h_awal'] + d['adp_awal'] - d['ak_awal'] + d['capex'] - d['peny']
                 - d['lepas_h'] + d['lepas_ak'] for d in FA[t].values()))]
        for m in M:
            h = BH[t][m]; assert h['eq'] >= 0 and h['ev'] >= 0
            out.append((t, 'mutasi bahan Rp', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev'])); out.append((t, 'mutasi bahan satuan', h['sq'] + h['beli'] - h['use'] - h['eq']))
            out.append((t, 'saldo bahan - stok x harga rata-rata', h['ev'] - h['eq'] * h['avg']))
        for c in C:
            out.append((t, 'mutasi diterima di muka', z['muka'][c] + x['terima'][c] - x['diakui'][c] - x['muka'][c]))
            out.append((t, 'mutasi uang jaminan', z['dep'][c] + x['dpt'][c] - x['dpk'][c] - x['dpp'][c] - x['dep'][c]))
            assert x['muka'][c] >= 0 and x['dep'][c] >= 0 and x['diakui'][c] <= x['neto_c'][c]
        for tp in TP:
            out.append((t, 'terjual + ditolak - permintaan', v['jual_t'][tp] + sum(v['tolak'][tp, c] for c in C) - v['minta_t'][tp]))
            assert v['jual_t'][tp] <= v['kap'][tp] and v['kap'][tp] > 0
    sisa = set(IS) - PAKAI_IS; assert not sisa, ('isian belum dipakai', sisa)
    sisa = set(SA) - PAKAI_SA; assert not sisa, ('saldo awal belum dipakai', sisa)
    return out

if __name__ == '__main__':
    for t in T:
        x, v, co = R[t], V[t], CO[t]
        print('==', t, {k_: float(v['kap'][k_]) for k_ in TP}, 'minta', {k_: float(v['minta_t'][k_]) for k_ in TP}, 'okup', round(float(v['okup']), 5), 'fs', round(float(v['fs']), 5))
        print(' vol', {q: round(float(v['vol_q'][q]), 3) for q in Q}, 'hc butuh', round(float(v['hc_butuh']), 1), 'ada', v['hc_ada'])
        print(' hpp_t', [rnd(y) for y in co['hpp_t'].values()], 'hpp_q', rnd(co['hpp_q'][JK]), 'idle', rnd(co['idle']))
        for k_ in ('pend', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'lb', 'op', 'inv', 'fin', 'rv', 'kas', 'rk', 'ppn', 'pph_u', 'aset', 'liab', 'ek'):
            print(' ', k_, f"{rnd(x[k_]):,}", end='')
        print()
    p = periksa()
    print('periksa', len(p), 'butir; tidak nol:', [(a1, b1, float(c1)) for a1, b1, c1 in p if c1 != 0])
