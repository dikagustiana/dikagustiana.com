# Hitung tangan KUNCI OPS-51 langsung dari KEBIJAKAN.md + masukan/ (dibaca apa adanya, tidak diubah).
# Presisi penuh (Fraction); pembulatan hanya di tulis.py. Lapis umum mengikuti pola hitung tangan OPS-40 yang
# dibaca ulang butir per butir terhadap K-01..K-104 OPS-51; bagian B-E dan lapis khusus ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-51'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ masukan
PER = rd(MAS + '/periode.csv'); T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
ISI = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd(MAS + '/isian.csv')}
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
PAKAI = set()
def raw(id_, idx='', t=None):
    """K-04: isian berperiode menimpa '*'; kosong -> None."""
    PAKAI.add(id_)
    for p in ([t] if t else []) + ['*']:
        if (id_, idx, p) in ISI: return ISI[(id_, idx, p)]
    return None
def X(id_, idx='', t=None):
    v = raw(id_, idx, t); return F(0) if v is None else F(v)
def S0(id_, idx=''): return SAW.get((id_, idx), F(0))

TP = ANG['t']; KS, AS_ = TP                       # kursi kelas, tempat tidur asrama
C = ANG['c']; Q = ANG['q']; EK, KT, BQ = Q; M = ANG['m']; MK_, MB = M; G = ANG['g']
K = ANG['k']; A = ANG['a']; L = ANG['l'][0]; DEPT = ANG['d'][0]; FK, FR = ANG['f']
assert (KS, AS_) == ('kursi kelas', 'tempat tidur asrama') and (EK, KT, BQ) == ('ekstrakurikuler', 'katering', 'buku dan seragam')
assert (MK_, MB) == ('bahan katering', 'buku dan seragam') and len(G) == 10
assert not any(k[0].startswith('L1.17.') for k in ISI)          # K-08: skenario kosong

def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(t): i = T.index(t); return T[min(i + 1, len(T) - 1)]     # K-03
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ K-07 indeks
IINF, IUP = {}, {}
a, b = F(1), F(1)
for t in T:
    a *= 1 + X('L1.1.INFLASI', '', t); b *= 1 + X('L1.1.NAIK_UPAH', '', t); IINF[t], IUP[t] = a, b

O5 = 'L3.OPS51.'
# ------------------------------------------------------------------ C: kapasitas, siswa, kegiatan, jam
V = {}
for t in T:
    kpr = X(O5 + 'KURSI_PER_ROMBEL', '', t)
    kap = {KS: (X(O5 + 'ROMBEL_AKTIF', '', t) + X(O5 + 'ROMBEL_TAMBAHAN', '', t)) * kpr,
           AS_: X(O5 + 'KAMAR_ASRAMA', '', t) * X(O5 + 'BED_PER_KAMAR', '', t)}                    # K-20
    kap = {tp: kap[tp] - X('L2.E5.UNIT_TUTUP', f't={tp}', t) for tp in TP}
    luas = {tp: kap[tp] * X('L2.E5.LUAS_UNIT', f't={tp}', t) for tp in TP}
    X('L2.E5.HARI_TUTUP', f't={AS_}', t)                                                           # saling meniadakan
    lanjut, baru, diminta = {}, {}, {}
    for c in C:                                                                                   # K-21a
        ic = f'c={c}'
        lanjut[c] = X(O5 + 'SISWA_AWAL', ic, t) * (1 - X(O5 + 'LULUS_PCT', ic, t)) * (1 - X(O5 + 'KELUAR_PCT', ic, t))
        baru[c] = X(O5 + 'PENDAFTAR', ic, t) * X(O5 + 'PORSI_LAYAK', ic, t) * X(O5 + 'KONVERSI', ic, t)
        diminta[c] = lanjut[c] + baru[c]
    minta = {(KS, c): diminta[c] for c in C} | {(AS_, c): X(O5 + 'PENGHUNI_ASRAMA', f'c={c}', t) for c in C}
    mt = {tp: sum(minta[tp, c] for c in C) for tp in TP}
    jual = {(tp, c): minta[tp, c] if mt[tp] <= kap[tp] else minta[tp, c] * kap[tp] / mt[tp] for tp in TP for c in C}  # K-21
    tolak = {k: minta[k] - jual[k] for k in jual}
    jt = {tp: sum(jual[tp, c] for c in C) for tp in TP}
    okup = sum(jt.values()) / sum(kap.values())
    per = {EK: X(O5 + 'PARTISIPASI_EKSTRA', '', t), KT: X(O5 + 'PARTISIPASI_KATERING', '', t), BQ: X(O5 + 'PEMBELIAN_BUKU', '', t)}
    vol = {(q, c): jual[KS, c] * per[q] for q in Q for c in C}                                     # K-23
    vq = {q: sum(vol[q, c] for c in C) for q in Q}
    jou = {KS: X(O5 + 'JAM_PELAJARAN_ROMBEL', '', t) / kpr, AS_: X('L2.E5.JAM_ORANG_UNIT', f't={AS_}', t)}  # K-23a
    jo = {tp: jt[tp] * jou[tp] for tp in TP}
    jau = {tp: X('L2.E5.JAM_ALAT_UNIT', f't={tp}', t) for tp in TP}
    ja = {tp: jt[tp] * jau[tp] for tp in TP}
    okn = X('L2.E5.OKUPANSI_NORMAL', '', t)
    V[t] = dict(kpr=kpr, kap=kap, luas=luas, lanjut=lanjut, baru=baru, diminta=diminta, minta=minta, mt=mt, jual=jual,
                tolak=tolak, jt=jt, okup=okup, okn=okn, fs=min(F(1), okup / okn), per=per, vol=vol, vq=vq, jou=jou, jo=jo,
                jau=jau, ja=ja, jot=sum(jo.values()), jat=sum(ja.values()), ut=sum(jt.values()))

# ------------------------------------------------------------------ B: tarif, pendapatan, uang pangkal
P = {}
muka = {c: S0('L2.E5.SALDO_MUKA', f'c={c}') for c in C}
MUKA0 = dict(muka)
for t in T:
    v = V[t]
    masa = X(O5 + 'TAHUN_STUDI', '', t) * 12
    upb = {c: X(O5 + 'UANG_PANGKAL', f'c={c}', t) / masa for c in C}
    spp = {c: X(O5 + 'TARIF_SPP', f'c={c}', t) for c in C}
    tef = {c: spp[c] + upb[c] for c in C}                                                          # K-10
    tarif = {(KS, c): tef[c] for c in C} | {(AS_, c): X(O5 + 'TARIF_ASRAMA', f'c={c}', t) for c in C}
    dp = {(KS, c): X(O5 + 'POTONGAN_PCT', f'c={c}', t) for c in C} | {(AS_, c): F(0) for c in C}
    kot = {k: v['jual'][k] * tarif[k] for k in tarif}
    pot = {k: kot[k] * dp[k] for k in kot}                                                         # K-11
    net = {k: kot[k] - pot[k] for k in kot}                                                        # K-14
    tq = {(q, c): X(O5 + n, f'c={c}', t) for q, n in ((EK, 'TARIF_EKSTRA'), (KT, 'TARIF_KATERING'), (BQ, 'TARIF_BUKU')) for c in C}
    lay = {k: v['vol'][k] * tq[k] for k in tq}                                                     # K-15
    netc = {c: sum(net[tp, c] for tp in TP) + sum(lay[q, c] for q in Q) for c in C}                # K-16
    up = {c: X(O5 + 'UANG_PANGKAL', f'c={c}', t) for c in C}
    terima = {c: up[c] * v['baru'][c] for c in C}                                                  # K-18
    P[t] = dict(masa=masa, upb=upb, spp=spp, tef=tef, tarif=tarif, dp=dp, kot=kot, pot=pot, net=net, tq=tq, lay=lay,
                netc=netc, up=up, terima=terima, pend=sum(netc.values()), muka0=dict(muka))
    akui = {c: sum((P[s]['terima'][c] / P[s]['masa'] for s in P if mi(t) < mi(s) + P[s]['masa']), F(0)) for c in C}
    muka = {c: muka[c] + terima[c] - akui[c] for c in C}
    P[t].update(akui=akui, muka=dict(muka), fspp=sum(net[KS, c] * spp[c] / tef[c] for c in C))

# ------------------------------------------------------------------ D: bahan (K-24, K-26, K-27) dan energi (K-28)
isi = {MK_: (KT, 'BAHAN_PER_PORSI', 'HARGA_BAHAN_KATERING'), MB: (BQ, 'BUKU_PER_PAKET', 'HARGA_BUKU')}
USE = {(t, m): V[t]['vq'][isi[m][0]] * X(O5 + isi[m][1], '', t) for t in T for m in M}
BH = {t: {} for t in T}
for m in M:
    sq, sv = S0('L2.E5.STOK_UNIT', f'm={m}'), S0('L2.E5.SALDO_BAHAN', f'm={m}')
    for t in T:
        use, dio = USE[t, m], X('L2.E5.DIO_BAHAN', f'm={m}', t)
        target = USE[nxt(t), m] * dio / DAYS[t]
        beli = max(F(0), use + target - sq); h = X(O5 + isi[m][2], '', t); br = beli * h
        avg = (sv + br) / (sq + beli); ur = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use=use, use_n=USE[nxt(t), m], dio=dio, target=target, beli=beli, h=h, br=br, avg=avg, ur=ur,
                        eq=sq + beli - use, ev=sv + br - ur)
        sq, sv = BH[t][m]['eq'], BH[t][m]['ev']
EN = {t: {q: sum(V[t]['vq'][q] * X('L2.E5.ENERGI_UNIT_Q', f'q={q}|j={j}', t) * X('L2.E5.HARGA_ENERGI', f'j={j}', t) for j in ANG['j'])
          * IINF[t] for q in Q} for t in T}

# ------------------------------------------------------------------ H: SDM (K-50..K-58)
def lim(id_, t): v = raw(id_, '', t); return None if v is None else F(v)
SD = {}
thr = {k: S0('L1.9.UTANG_THR', f'k={k}') for k in K}; bon = {k: S0('L1.9.UTANG_BONUS', f'k={k}') for k in K}
for t in T:
    v = V[t]; SD[t] = {}; bln = int(t[-2:])
    hpk = X(O5 + 'JAM_LEBIH', '', t) * X(O5 + 'HONOR_JAM', '', t) / v['kpr']                       # K-52
    pel = X(O5 + 'PELATIH_PER_PESERTA', '', t)
    hj, hp = v['jt'][KS] * hpk * IUP[t], v['vq'][EK] * pel * IUP[t]
    v.update(hpk=hpk, pel=pel, hj=hj, hp=hp)
    for k in K:
        ik = f'k={k}'
        hc = X('L1.9.HC_DASAR', ik, t) + X('L1.9.HC_KHUSUS', ik, t)
        ds = (X('L1.9.GAJI_POKOK', ik, t) + X('L1.9.TUNJANGAN', ik, t)) * IUP[t]
        gaji = hc * ds * (1 + X('L1.9.LEMBUR_PCT', ik, t))
        hon = hj + hp if k == 'LANGSUNG' else F(0)
        th, bo = hc * ds * X('L1.9.FAKTOR_THR', ik, t) / 12, hc * ds * X('L1.9.FAKTOR_BONUS', ik, t) / 12
        bp = {}
        for pr in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            bt = lim('L1.9.BATAS_' + pr, t); bp[pr] = hc * (ds if bt is None else min(ds, bt)) * X('L1.9.TARIF_' + pr, '', t)
        iur = sum(bp.values())
        d = dict(hc=hc, ds=ds, gaji=gaji, hon=hon, thr=th, bon=bo, bp=bp, iur=iur, tot=gaji + hon + th + bo + iur, thr0=thr[k], bon0=bon[k])
        d['thr_b'] = thr[k] + th if bln == X('L1.9.BULAN_THR', '', t) else F(0)
        d['bon_b'] = bon[k] + bo if bln == X('L1.9.BULAN_BONUS', '', t) else F(0)
        thr[k] += th - d['thr_b']; bon[k] += bo - d['bon_b']
        d.update(uthr=thr[k], ubon=bon[k], ug=(gaji + hon) * X('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t],
                 ub=iur * X('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t])
        SD[t][k] = d

# ------------------------------------------------------------------ I, J: aset tetap, sewa, dibayar di muka
FA = {t: {} for t in T}
for a_ in A:
    ia = f'a={a_}'
    tuj = raw('L1.11.TUJUAN', ia); umur = X('L1.11.UMUR', ia); sisa = X('L1.11.NILAI_SISA', ia)
    tgl, siap, lepas = raw('L1.11.TGL', ia), raw('L1.11.BULAN_SIAP', ia), raw('L1.11.BULAN_LEPAS', ia)
    h, ak, adp = S0('L1.11.HARGA', ia), S0('L1.11.AKUM', ia), S0('L1.11.ADP', ia)
    assert h == X('L1.11.HARGA_AWAL', ia) and ak == X('L1.11.AKUM_AWAL', ia)                       # K-60
    for t in T:
        d = dict(tuj=tuj, umur=umur, sisa=sisa, h0=h, ak0=ak, adp0=adp, capex=X('L1.11.CAPEX', ia, t), hasil=X('L1.11.HASIL_JUAL', ia, t),
                 peny=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t: d['pindah'] = adp; h += adp; adp = F(0)                                      # K-61
        if lepas == t: d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)                            # K-63
        elif h > 0 and mi(tgl or siap) <= mi(t) < mi(tgl or siap) + umur:
            d['peny'] = (h - sisa) / umur; ak += d['peny']                                         # K-62
        d.update(h=h, ak=ak, adp=adp); FA[t][a_] = d
il = f'l={L}'
SW_M, SW_N, SW_R = raw('L1.12.MULAI_SEWA', il), X('L1.12.MASA_SEWA', il), X('L1.12.DISKONTO', il) / 12
SW_B = X('L1.12.BAYAR_SEWA', il, SW_M)
PV = sum(SW_B / (1 + SW_R) ** n for n in range(int(SW_N)))                                         # K-64, anuitas di muka
assert raw('L1.12.TUJUAN_SEWA', il) == 'PABRIK'
LS = {}; ls, rou = S0('L1.12.LIAB_SEWA', il), S0('L1.12.ROU', il)
for t in T:
    aktif = mi(SW_M) <= mi(t) < mi(SW_M) + SW_N
    d = dict(l0=ls, r0=rou, tambah=PV if t == SW_M else F(0), bunga=ls * SW_R, bayar=X('L1.12.BAYAR_SEWA', il, t), peny=PV / SW_N if aktif else F(0))
    ls += d['tambah'] + d['bunga'] - d['bayar']; rou += d['tambah'] - d['peny']
    d.update(liab=ls, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
PP = {}; pre = S0('L1.12.PREPAID_SALDO'); PRE0 = pre
assert raw('L1.12.SISA_MASA_AWAL') is None
for i, t in enumerate(T):                                                                          # K-65
    n = X('L1.12.MASA_MANFAAT', '', t)
    aw = PRE0 / n if i < n else F(0)
    br = sum((X('L1.12.PREPAID_BAYAR', '', s) / X('L1.12.MASA_MANFAAT', '', s) for s in T if mi(s) <= mi(t) < mi(s) + X('L1.12.MASA_MANFAAT', '', s)), F(0))
    by = X('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(p0=pre, bayar=by, aw=aw, br=br, amort=aw + br, akhir=pre + by - aw - br); pre = PP[t]['akhir']

# ------------------------------------------------------------------ E: pool, upah, beban pokok
PID = dict(zip(G[3:], ['POOL_LISTRIK_DASAR', 'POOL_AIR_DASAR', 'POOL_PEML_ALAT_DASAR', 'POOL_PEML_BANG_DASAR', 'POOL_KEBERSIHAN_DASAR',
                       'POOL_MUTU_DASAR', 'POOL_ASURANSI_DASAR']))
BAS = dict(zip(G, ['jo', 'jo', 'ja', 'ja', 'jt', 'ja', 'luas', 'luas', 'jt', 'ja']))
CO = {}
for t in T:
    v = V[t]; I = IINF[t]; pb = X('L2.E5.PORSI_BERSAMA', '', t)
    peny_p = sum(FA[t][a_]['peny'] for a_ in A if FA[t][a_]['tuj'] == 'PABRIK') + LS[t]['peny']
    pool = {G[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, G[1]: SD[t]['STAF_PABRIK']['tot'] * pb, G[2]: peny_p * pb}
    for g, n in PID.items(): pool[g] = X('L2.E5.' + n, '', t) * I
    trf = {G[3]: X('L2.E5.POOL_LISTRIK_TARIF', '', t), G[4]: X('L2.E5.POOL_AIR_TARIF', '', t), G[5]: X('L2.E5.POOL_PEML_ALAT_TARIF', '', t)}
    grk = {g: trf[g] * sum(v[BAS[g]].values()) * I for g in trf}                                   # K-29a
    og = {tp: sum(grk[g] * v[BAS[g]][tp] / sum(v[BAS[g]].values()) for g in grk) for tp in TP}
    vp = {g: X('L2.E5.POOL_VAR_PCT', f'g={g}', t) for g in G}
    var = {g: pool[g] * vp[g] for g in G}; tet = {g: pool[g] - var[g] for g in G}                  # K-30
    srp = {g: tet[g] * v['fs'] for g in G}; idle = sum(tet.values()) * (1 - v['fs'])               # K-31
    alo = {(g, tp): (var[g] + srp[g]) * v[BAS[g]][tp] / sum(v[BAS[g]].values()) for g in G for tp in TP}  # K-32
    upah = {tp: SD[t]['LANGSUNG']['tot'] * pb * v['jo'][tp] / v['jot'] for tp in TP}               # K-33
    oa = {tp: sum(alo[g, tp] for g in G) for tp in TP}; ovh = {tp: oa[tp] + og[tp] for tp in TP}
    ht = {tp: upah[tp] + ovh[tp] for tp in TP}                                                     # K-34
    bq = {EK: F(0), KT: BH[t][MK_]['ur'], BQ: BH[t][MB]['ur']}
    hq = {q: bq[q] + EN[t][q] for q in Q}
    hpp = sum(ht.values()) + sum(hq.values()) + idle                                               # K-37
    CO[t] = dict(peny_p=peny_p, pool=pool, trf=trf, grk=grk, og=og, vp=vp, var=var, tet=tet, srp=srp, idle=idle, alo=alo, upah=upah, oa=oa,
                 ovh=ovh, ht=ht, bq=bq, hq=hq, hpp=hpp, tunai=sum(pool[g] for g in PID) + sum(grk.values()), en=sum(EN[t].values()),
                 guru=upah[KS] + v['jt'][KS] * v['hpk'], per_kursi=hpp / sum(v['kap'].values()))

# ------------------------------------------------------------------ F, G, K..N
GAID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
        'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
sK = lambda id_: {k: S0(id_, f'k={k}') for k in K}
st = dict(kas=S0('L1.15.KAS'), piut={c: S0('L1.14.PIUTANG', f'c={c}') for c in C}, ckpn={c: S0('L1.14.CKPN_SALDO', f'c={c}') for c in C},
          pers=sum(S0('L2.E5.SALDO_BAHAN', f'm={m}') for m in M), ub=S0('L1.14.UTANG_BAHAN'), ul=S0('L1.14.UTANG_LAIN'), akr=S0('L1.12.AKRUAL'),
          imb=S0('L1.9.LIAB_IMBALAN'), prov=S0('L1.12.PROVISI'), ppn=S0('L1.13.SALDO_PPN'), pph=S0('L1.13.UTANG_PPH'),
          dta=S0('L1.13.PAJAK_TANGGUHAN_SALDO'), ki=S0('L1.12.PINJAMAN', f'f={FK}'), rk=S0('L1.12.PINJAMAN', f'f={FR}'),
          modal=S0('L1.13.MODAL'), oci=S0('L1.13.AKUM_OCI'), sl=S0('L1.13.SALDO_LABA'))
u0 = {n: sum(sK('L1.9.' + n).values()) for n in ('UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS')}
st['mka'] = sum(st['piut'].values()) - sum(st['ckpn'].values()) + st['pers'] + PRE0
st['mkl'] = st['ub'] + st['ul'] + st['akr'] + sum(u0.values()) + st['imb'] + st['pph'] + st['ppn'] + st['prov'] + sum(MUKA0.values())
fa0 = sum(S0('L1.11.HARGA', f'a={a_}') - S0('L1.11.AKUM', f'a={a_}') + S0('L1.11.ADP', f'a={a_}') for a_ in A)
st['aset'] = st['kas'] + st['mka'] + fa0 + st['dta']; st['liab'] = st['mkl'] + st['ki'] + st['rk']
st['ek'] = st['modal'] + st['sl'] + st['oci']; st['fa'] = fa0
st['ugb'] = u0['UTANG_GAJI'] + u0['UTANG_BPJS']; st.update(ytd=F(0), kor=F(0), pytd=F(0))
OPEN = dict(st)
R = {}
for t in T:
    D, I, v, p, co, sd = DAYS[t], IINF[t], V[t], P[t], CO[t], SD[t]
    x = dict(o=dict(st))
    x['promosi'] = X('L1.8.PROMOSI_DASAR', '', t) * I
    x['khusus'] = sum(X('L2.E5.BEBAN_JUAL_LAIN', f'c={c}', t) for c in C)                          # K-13
    x['tagih'] = {c: p['netc'][c] - p['akui'][c] for c in C}
    x['dso'] = {c: X('L1.14.DSO', f'c={c}', t) for c in C}; x['cp'] = {c: X('L1.14.CKPN_PCT', f'c={c}', t) for c in C}
    ppn, pm = X('L1.13.TARIF_PPN', '', t), X('L1.13.PORSI_PPN_MASUKAN', '', t)
    kena = {c: X('L1.13.PORSI_KENA_PPN', f'c={c}', t) for c in C}
    x['piut'] = {c: x['tagih'][c] * (1 + kena[c] * ppn) * x['dso'][c] / D for c in C}              # K-90
    x['ckpn'] = {c: x['piut'][c] * x['cp'][c] for c in C}
    x['bck'] = sum(x['ckpn'].values()) - sum(st['ckpn'].values())
    x['peny_j'] = sum(d['peny'] for d in FA[t].values() if d['tuj'] == 'JUAL')
    x['peny_u'] = sum(d['peny'] for d in FA[t].values() if d['tuj'] == 'UMUM')
    x['bj'] = x['promosi'] + sd['JUAL']['tot'] + x['peny_j'] + x['bck'] + x['khusus']              # K-44
    x['ga'] = {n: X(f'L1.10.{n}_DASAR', f'd={DEPT}', t) * I for n in GAID}; x['gat'] = sum(x['ga'].values())
    x['imbal'] = X('L1.9.IMBALAN_KERJA', '', t)
    x['bersama'] = X('L1.18.BIAYA_BERSAMA', '', t) * X('L1.18.PORSI_ENTITAS', '', t)
    x['bu'] = x['gat'] + sd['UMUM']['tot'] + x['peny_u'] + x['imbal'] + PP[t]['amort'] + x['bersama']   # K-45
    x['laba_l'] = sum(d['laba'] for d in FA[t].values())
    x['lainin'], x['pb'], x['pp'] = X('L1.15.LAIN_LAIN', '', t), X('L1.12.PROVISI_BEBAN', '', t), X('L1.12.PROVISI_PAKAI', '', t)
    x['lain'] = x['laba_l'] + x['lainin'] - x['pb']
    x['pend'], x['hpp'] = p['pend'], co['hpp']; x['lk_'] = x['pend'] - x['hpp']
    x['ebit'] = x['lk_'] - x['bj'] - x['bu'] + x['lain']
    x['peny'] = sum(d['peny'] for d in FA[t].values()); x['peny_t'] = x['peny'] + LS[t]['peny']
    x['bki'] = st['ki'] * X('L1.12.BUNGA_PCT', f'f={FK}', t) / 12; x['brk'] = st['rk'] * X('L1.12.BUNGA_PCT', f'f={FR}', t) / 12
    x['pbunga'] = X('L1.15.PDPT_BUNGA', '', t)
    x['keu'] = x['bki'] + x['brk'] + LS[t]['bunga'] - x['pbunga']
    x['lsp'] = x['ebit'] - x['keu']
    ytd, kor = st['ytd'] + x['lsp'], st['kor'] + X('L1.13.KOREKSI', '', t)                         # K-83
    x['pkp'] = ytd + kor - X('L1.13.RUGI_FISKAL_AWAL'); x['ytd'], x['kor'] = ytd, kor
    x['pytd'] = max(F(0), x['pkp']) * X('L1.13.TARIF_PPH', '', t); x['pph'] = x['pytd'] - st['pytd']
    x['dta'] = X('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); x['btg'] = st['dta'] - x['dta']            # K-85
    x['lb'] = x['lsp'] - x['pph'] - x['btg']
    x['ukur'] = X('L1.9.UKUR_ULANG', '', t); x['pes'] = X('L1.9.BAYAR_PESANGON', '', t); x['oci'] = -x['ukur']
    x['ppnk'] = sum((x['tagih'][c] + p['terima'][c]) * kena[c] for c in C) * ppn                   # K-80
    x['beli'] = sum(BH[t][m]['br'] for m in M)
    x['dasar'] = x['gat'] + co['tunai'] + co['en'] + x['promosi'] + x['khusus']                    # K-81
    x['capex'] = sum(d['capex'] for d in FA[t].values()); x['ppnm'] = (x['beli'] + x['dasar'] + x['capex']) * ppn * pm
    x['setor'] = max(F(0), st['ppn']); x['ppn'] = st['ppn'] + x['ppnk'] - x['ppnm'] - x['setor']
    x['p25'], x['p29'] = X('L1.13.PPH25', '', t), X('L1.13.BAYAR_PPH29', '', t)
    x['uph'] = st['pph'] + x['pph'] - x['p25'] - x['p29']                                          # K-84
    x['ub'] = x['beli'] * (1 + ppn * pm) * X('L1.14.DPO_BAHAN', '', t) / D
    x['ul'] = x['dasar'] * (1 + ppn * pm) * X('L1.14.DPO_LAIN', '', t) / D
    x['akr'] = (x['gat'] + co['tunai'] + co['en']) * X('L1.12.HARI_AKRUAL', '', t) / D             # K-66
    x['imb'] = st['imb'] + x['imbal'] - x['pes'] + x['ukur']; x['prov'] = st['prov'] + x['pb'] - x['pp']
    x['pers'] = sum(BH[t][m]['ev'] for m in M)
    for n in ('ug', 'ub', 'uthr', 'ubon'): x['s_' + n] = sum(sd[k][n] for k in K)
    x['mka'] = sum(x['piut'].values()) - sum(x['ckpn'].values()) + x['pers'] + PP[t]['akhir']      # K-95
    x['mkl'] = (x['ub'] + x['ul'] + x['akr'] + x['s_uthr'] + x['s_ug'] + x['s_ub'] + x['s_ubon'] + x['imb'] + x['uph'] + x['ppn']
                + x['prov'] + sum(p['muka'].values()))                                             # K-96
    x['op'] = (x['lb'] + x['peny_t'] + x['btg'] - x['laba_l'] - (x['mka'] - st['mka']) + (x['mkl'] - st['mkl']) - x['ukur'])
    x['hasil'] = sum(d['hasil'] for d in FA[t].values()); x['inv'] = x['hasil'] - x['capex']
    x['ang'], x['cair'] = X('L1.12.ANGSURAN', f'f={FK}', t), X('L1.12.CAIR', f'f={FK}', t)
    x['setmod'], x['div'] = X('L1.13.SETOR_MODAL', '', t), X('L1.13.DIVIDEN', '', t)
    x['fin0'] = x['cair'] - x['ang'] - LS[t]['pokok'] + x['setmod'] - x['div']
    x['pre'] = st['kas'] + x['op'] + x['inv'] + x['fin0']; km, plaf = X('L1.12.KAS_MIN', '', t), X('L1.12.PLAFON', f'f={FR}', t)   # K-71
    x['rv'] = (min(km - x['pre'], plaf - st['rk']) if x['pre'] < km else -min(x['pre'] - km, st['rk']))
    x['fin'] = x['fin0'] + x['rv']; x['kas'] = x['pre'] + x['rv']
    x['ki'], x['rk'] = st['ki'] + x['cair'] - x['ang'], st['rk'] + x['rv']
    x['modal'], x['sl'], x['aoci'] = st['modal'] + x['setmod'], st['sl'] + x['lb'] - x['div'], st['oci'] + x['oci']
    x['fh'], x['fak'], x['adp'] = (sum(d[n] for d in FA[t].values()) for n in ('h', 'ak', 'adp'))
    x['aset'] = x['kas'] + x['mka'] + x['fh'] - x['fak'] + x['adp'] + LS[t]['rou'] + x['dta']
    x['liab'] = x['mkl'] + x['ki'] + x['rk'] + LS[t]['liab']; x['ek'] = x['modal'] + x['sl'] + x['aoci']
    # kas metode langsung: pemeriksaan silang yang tidak memakai laba maupun jumlah modal kerja
    sdm = sum(d['gaji'] + d['hon'] + d['iur'] + d['thr_b'] + d['bon_b'] for d in sd.values()) - (x['s_ug'] + x['s_ub'] - st['ugb'])
    x['langsung'] = (st['kas'] + sum(x['tagih'].values()) + sum(p['terima'].values()) - sum(x['piut'].values()) + sum(st['piut'].values())
                     + x['ppnk'] - x['setor'] - x['ppnm'] + x['lainin'] + x['pbunga'] + x['hasil'] + x['cair'] + x['setmod'] + x['rv']
                     - (x['beli'] - x['ub'] + st['ub']) - (x['dasar'] - x['ul'] + st['ul'] - x['akr'] + st['akr']) - sdm
                     - x['bersama'] - x['pes'] - x['pp'] - PP[t]['bayar'] - x['capex'] - LS[t]['bayar'] - x['bki'] - x['brk']
                     - x['ang'] - x['p25'] - x['p29'] - x['div'])
    R[t] = x
    st = dict(kas=x['kas'], piut=x['piut'], ckpn=x['ckpn'], pers=x['pers'], ub=x['ub'], ul=x['ul'], akr=x['akr'], imb=x['imb'], prov=x['prov'],
              ppn=x['ppn'], pph=x['uph'], dta=x['dta'], ki=x['ki'], rk=x['rk'], modal=x['modal'], oci=x['aoci'], sl=x['sl'], mka=x['mka'],
              mkl=x['mkl'], aset=x['aset'], liab=x['liab'], ek=x['ek'], ugb=x['s_ug'] + x['s_ub'], ytd=x['ytd'], kor=x['kor'], pytd=x['pytd'])

def periksa():
    o = [('awal', 'neraca pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']), ('awal', 'tb_awal', sum(TB0.values()))]
    for a_, n in (('KAS', OPEN['kas']), ('PIUTANG', sum(OPEN['piut'].values())), ('CKPN', -sum(OPEN['ckpn'].values())), ('PERS_BAHAN', OPEN['pers']),
                  ('UM_JUAL', -sum(MUKA0.values())), ('PREPAID', PRE0), ('AKRUAL', -OPEN['akr']), ('PROVISI', -OPEN['prov']), ('UTANG_USAHA', -OPEN['ub']),
                  ('UTANG_LAIN', -OPEN['ul']), ('UTANG_GAJI', -u0['UTANG_GAJI']), ('UTANG_BPJS', -u0['UTANG_BPJS']), ('UTANG_THR', -u0['UTANG_THR']),
                  ('LIAB_IMBALAN', -OPEN['imb']), ('UTANG_PPH', -OPEN['pph']), ('ASET_PAJAK_TANGGUHAN', OPEN['dta']), ('MODAL', -OPEN['modal']),
                  ('SALDO_LABA', -OPEN['sl']), ('UTANG_BANK', -OPEN['ki'] - OPEN['rk'])): o.append(('awal', 'tb_awal vs saldo ' + a_, TB0[a_] - n))
    for t in T:
        x, v, co, p = R[t], V[t], CO[t], P[t]
        o += [(t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']), (t, 'kas langsung', x['kas'] - x['langsung']),
              (t, 'kas awal + arus bersih', x['o']['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas']),
              (t, 'pool habis', sum(co['pool'].values()) - sum(co['oa'].values()) - co['idle']),
              (t, 'gerak habis', sum(co['grk'].values()) - sum(co['og'].values())),
              (t, 'upah habis', SD[t]['LANGSUNG']['tot'] - sum(co['upah'].values())),
              (t, 'terisi + ditolak', sum(v['jual'].values()) + sum(v['tolak'].values()) - sum(v['minta'].values())),
              (t, 'laba vs sifat', x['lsp'] - (x['pend'] - sum(d['tot'] for d in SD[t].values()) - x['peny_t'] - sum(BH[t][m]['ur'] for m in M) - co['en']
               - co['tunai'] - x['promosi'] - x['khusus'] - x['bck'] - x['gat'] - x['imbal'] - PP[t]['amort'] - x['bersama'] + x['lain'] - x['keu']))]
        for m in M:
            h = BH[t][m]; o.append((t, 'mutasi ' + m, h['sv'] + h['br'] - h['ur'] - h['ev'])); assert h['eq'] >= 0 and h['ev'] == h['eq'] * h['avg']
        for c in C: o.append((t, 'uang pangkal ' + c, p['muka0'][c] + p['terima'][c] - p['akui'][c] - p['muka'][c]))
        for tp in TP: assert v['jt'][tp] <= v['kap'][tp]
    return o
BUKAN = {'L1.1.STATUS', 'L1.1.HARI_LIBUR', 'L1.9.TARIF_JAM_HARIAN', 'L2.E5.JAM_ORANG_HARI', 'L2.E5.HC_HARIAN', 'L2.E5.BASIS_UPAH', 'L1.12.JENIS'}
assert {k[0] for k in ISI} - PAKAI == BUKAN, ({k[0] for k in ISI} - PAKAI) ^ BUKAN   # semua isian terpakai kecuali memo/teks

if __name__ == '__main__':
    for t in T:
        x, v, co, p = R[t], V[t], CO[t], P[t]
        print('==', t, 'minta', {k: float(n) for k, n in v['mt'].items()}, 'terisi', {k: float(n) for k, n in v['jt'].items()}, 'okup', float(v['okup']), 'fs', float(v['fs']))
        print({n: rnd(x[n]) for n in ('pend', 'hpp', 'bj', 'bu', 'lain', 'ebit', 'keu', 'lsp', 'pph', 'lb', 'op', 'inv', 'fin', 'rv', 'kas', 'aset', 'liab', 'ek', 'uph', 'mka', 'mkl')})
        print('sdm', {k: rnd(d['tot']) for k, d in SD[t].items()}, 'idle', rnd(co['idle']), 'hpp_t', [rnd(n) for n in co['ht'].values()], 'hpp_q', [rnd(n) for n in co['hq'].values()])
        print('beli', {m: (float(BH[t][m]['beli']), float(BH[t][m]['avg'])) for m in M}, 'bck', rnd(x['bck']))
    print('periksa', len(periksa()), 'tidak nol:', [(a, b, float(c)) for a, b, c in periksa() if c != 0])
