# Hitung tangan KUNCI OPS-56, langsung dari KEBIJAKAN.md OPS-56 + masukan/ (dibaca apa adanya).
# Presisi penuh (Fraction); pembulatan hanya saat menulis. Pola lapis umum: skenario_ops40/hitung.py, dibaca ulang per butir (†).
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-56'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ MASUKAN
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG = rd(MAS + '/anggota.csv')
def anggota(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
ISI = {}
for r in rd(MAS + '/isian.csv'):
    kunci = (r['id'], r['indeks'], r['periode'])
    assert kunci not in ISI, kunci
    ISI[kunci] = r['nilai']
DIPAKAI = set()
def teks(id_, idx='', t='*'):
    for p in (t, '*'):                       # K-04: isian berperiode menimpa '*'
        if (id_, idx, p) in ISI:
            DIPAKAI.add((id_, idx, p))
            return ISI[(id_, idx, p)]
    return None
def g(id_, idx='', t='*'):
    v = teks(id_, idx, t)
    return F(v) if v not in (None, '') else F(0)
SAW = {}
for r in rd(MAS + '/saldo_awal.csv'): SAW[(r['id'], r['indeks'])] = F(r['nilai'])
SAW_PAKAI = set()
def sa(id_, idx=''):
    SAW_PAKAI.add((id_, idx)); return SAW.get((id_, idx), F(0))
TBA = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
assert not any(k[0].startswith('L1.17.') for k in ISI)     # K-08: skenario dasar

Z = anggota('t'); C = anggota('c'); Q = anggota('q'); M = anggota('m'); G = anggota('g')
K = anggota('k'); A = anggota('a'); FAS = anggota('f'); L = anggota('l'); DEPT = anggota('d')
RT, KN = 'zona ritel', 'zona kantor'
SC, PU, TO, PK, AP = Q
BHN = M[0]
assert Z == [RT, KN] and Q == ['service charge', 'pemulihan utilitas', 'sewa bagi hasil omzet', 'parkir', 'area promosi'] and len(G) == 10

def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt_t(i): return T[min(i + 1, len(T) - 1)]              # K-03
def zc(z, c): return f't={z}|c={c}'
S3 = 'L3.OPS56.'

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a = b = F(1)
for t in T:
    a *= 1 + g('L1.1.INFLASI', '', t); b *= 1 + g('L1.1.NAIK_UPAH', '', t); IINF[t] = a; IUPAH[t] = b

# ------------------------------------------------------------------ tarif (K-10a, K-10b) lalu luas dan volume (K-20..K-23a)
MASA = {c: g(S3 + 'MASA_SEWA', 'c=' + c) for c in C}
BEBAS = {c: g(S3 + 'BULAN_BEBAS', 'c=' + c) for c in C}
V = {}
for t in T:
    D = DAYS[t]
    berlaku, efektif, tagih = {}, {}, {}
    for z in Z:
        for c in C:
            i = zc(z, c); p = g(S3 + 'PORSI_BARU', i, t)
            berlaku[z, c] = g(S3 + 'TARIF_LAMA', i, t) * (1 - p) + g(S3 + 'TARIF_BARU', i, t) * p
            efektif[z, c] = berlaku[z, c] * (MASA[c] - BEBAS[c]) / MASA[c]
            tagih[z, c] = berlaku[z, c] * (1 - g(S3 + 'PORSI_BEBAS_BERJALAN', i, t))
    kap = {z: g(S3 + 'NLA', 't=' + z, t) - g(S3 + 'M2_TIDAK_DISEWA', 't=' + z, t) for z in Z}
    luas = {z: kap[z] * g('L2.E5.LUAS_UNIT', 't=' + z, t) for z in Z}
    diminta, baru, keluar_m2, tunda, kosong, minta = {}, {}, {}, {}, {}, {}
    for z in Z:
        for c in C:
            i = zc(z, c)
            diminta[z, c] = g(S3 + 'M2_DIMINTA', i, t); baru[z, c] = g(S3 + 'M2_BARU', i, t)
            keluar_m2[z, c] = g(S3 + 'M2_HABIS', i, t) - g(S3 + 'M2_DIPERPANJANG', i, t)
            tunda[z, c] = baru[z, c] * g(S3 + 'HARI_TERLAMBAT', 'c=' + c, t) / D
            kosong[z, c] = keluar_m2[z, c] * g(S3 + 'HARI_KOSONG', 'c=' + c, t) / D
            minta[z, c] = diminta[z, c] - tunda[z, c] - kosong[z, c]
    minta_z = {z: sum(minta[z, c] for c in C) for z in Z}
    sewa = {(z, c): minta[z, c] * min(F(1), kap[z] / minta_z[z]) for z in Z for c in C}
    tolak = {k: minta[k] - sewa[k] for k in minta}
    sewa_z = {z: sum(sewa[z, c] for c in C) for z in Z}
    sewa_c = {c: sum(sewa[z, c] for z in Z) for c in C}
    okup = sum(sewa_z.values()) / sum(kap.values())
    inten = {SC: {z: g(S3 + 'PORSI_SC', 't=' + z, t) for z in Z},
             PU: {z: g(S3 + 'PEMAKAIAN_LISTRIK', 't=' + z, t) for z in Z},
             TO: {RT: g(S3 + 'PORSI_TOR', '', t), KN: F(0)},
             PK: {z: g(S3 + 'KENDARAAN_M2', 't=' + z, t) for z in Z},
             AP: {RT: g(S3 + 'ATRIUM_TERJUAL', '', t) / sewa_z[RT], KN: F(0)}}
    vol = {(q, c): sum(sewa[z, c] * inten[q][z] for z in Z) for q in Q for c in C}
    tor = {c: max(F(0), g(S3 + 'OMZET_M2', 'c=' + c, t) * g(S3 + 'PERSEN_OMZET', 'c=' + c, t) - efektif[RT, c]) for c in C}
    tarif_q = {}
    for c in C:
        tarif_q[SC, c] = g(S3 + 'TARIF_SC', 'c=' + c, t); tarif_q[PU, c] = g(S3 + 'TARIF_PEMULIHAN', 'c=' + c, t)
        tarif_q[TO, c] = tor[c]; tarif_q[PK, c] = g(S3 + 'TARIF_PARKIR', 'c=' + c, t); tarif_q[AP, c] = g(S3 + 'TARIF_ATRIUM', 'c=' + c, t)
    jo = {z: sewa_z[z] * g('L2.E5.JAM_ORANG_UNIT', 't=' + z, t) for z in Z}
    ja = {z: sewa_z[z] * g('L2.E5.JAM_ALAT_UNIT', 't=' + z, t) for z in Z}
    fs = min(F(1), okup / g('L2.E5.OKUPANSI_NORMAL', '', t))
    V[t] = dict(berlaku=berlaku, efektif=efektif, tagih=tagih, kap=kap, luas=luas, diminta=diminta, baru=baru, keluar_m2=keluar_m2,
                tunda=tunda, kosong=kosong, minta=minta, minta_z=minta_z, sewa=sewa, tolak=tolak, sewa_z=sewa_z, sewa_c=sewa_c,
                okup=okup, inten=inten, vol=vol, tor=tor, tarif_q=tarif_q, jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()),
                m2=sum(sewa_z.values()), fs=fs)

# ------------------------------------------------------------------ pendapatan, insentif, di muka, jaminan (K-10..K-19a)
P = {}
s_gl = {c: sa('L2.E5.SALDO_SEWA_GL', 'c=' + c) for c in C}
s_in = {c: sa('L2.E5.SALDO_INSENTIF', 'c=' + c) for c in C}
s_mk = {c: sa('L2.E5.SALDO_MUKA', 'c=' + c) for c in C}
s_dp = {c: sa('L2.E5.SALDO_DEPOSIT', 'c=' + c) for c in C}
s_ak = {c: sa('L2.E5.ASET_KONTRAK', 'c=' + c) for c in C}
s_pr = sa('L2.E5.SALDO_PROPERTI')
BMUKA = {c: g(S3 + 'BULAN_MUKA', 'c=' + c) for c in C}
def cicil(riwayat, c, masa, t):              # cicilan garis lurus mulai bulan terjadinya
    return sum((v[c] / masa for tj, v in riwayat.items() if mi(tj) <= mi(t) < mi(tj) + masa), F(0))
BAYAR_IN, TERIMA_MK = {}, {}
for t in T:
    v = V[t]; D = DAYS[t]
    kotor = {k: v['sewa'][k] * v['efektif'][k] for k in v['sewa']}
    pot = {(z, c): kotor[z, c] * g(S3 + 'DISKON_SEWA', zc(z, c), t) for z in Z for c in C}
    neto = {k: kotor[k] - pot[k] for k in kotor}
    lay = {k: v['vol'][k] * v['tarif_q'][k] for k in v['vol']}
    selisih = {c: sum(v['sewa'][z, c] * (v['efektif'][z, c] - v['tagih'][z, c]) for z in Z) for c in C}
    komisi = {c: g(S3 + 'KOMISI_PCT', 'c=' + c, t) * MASA[c] * sum(v['baru'][z, c] * v['efektif'][z, c] for z in Z) for c in C}
    BAYAR_IN[t] = {c: g(S3 + 'FITOUT_PER_M2', 'c=' + c, t) * sum(v['baru'][z, c] for z in Z) for c in C}
    amort = {c: cicil(BAYAR_IN, c, MASA[c], t) for c in C}
    TERIMA_MK[t] = {c: g(S3 + 'PORSI_MUKA', 'c=' + c, t) * sum(kotor[z, c] for z in Z) for c in C}
    diakui = {c: cicil(TERIMA_MK, c, BMUKA[c], t) for c in C}
    db = {c: g(S3 + 'DEPOSIT_BULAN', 'c=' + c, t) for c in C}
    d_in = {c: db[c] * sum(v['baru'][z, c] * v['efektif'][z, c] for z in Z) for c in C}
    d_out = {c: db[c] * sum(v['keluar_m2'][z, c] * v['efektif'][z, c] for z in Z) for c in C}
    d_pot = {c: d_out[c] * g(S3 + 'POTONG_PCT', 'c=' + c, t) for c in C}
    neto_sewa = {c: sum(neto[z, c] for z in Z) for c in C}
    lay_c = {c: sum(lay[q, c] for q in Q) for c in C}
    neto_c = {c: neto_sewa[c] + lay_c[c] - amort[c] for c in C}
    x = dict(kotor=kotor, pot=pot, neto=neto, lay=lay, selisih=selisih, komisi=komisi, in_bayar=BAYAR_IN[t], amort=amort,
             terima=TERIMA_MK[t], diakui=diakui, d_in=d_in, d_out=d_out, d_pot=d_pot, d_kembali={c: d_out[c] - d_pot[c] for c in C},
             neto_sewa=neto_sewa, lay_c=lay_c, neto_c=neto_c, pend=sum(neto_c.values()),
             gl0=dict(s_gl), in0=dict(s_in), mk0=dict(s_mk), dp0=dict(s_dp), ak0=dict(s_ak), pr0=s_pr)
    s_gl = {c: s_gl[c] + selisih[c] for c in C}
    s_in = {c: s_in[c] + BAYAR_IN[t][c] - amort[c] for c in C}
    s_mk = {c: s_mk[c] + TERIMA_MK[t][c] - diakui[c] for c in C}
    s_dp = {c: s_dp[c] + d_in[c] - d_out[c] for c in C}
    s_ak = {c: neto_sewa[c] * g('L2.E5.HARI_BELUM_TAGIH', 'c=' + c, t) / D for c in C}
    x['capex_prop'] = g(S3 + 'PEROLEHAN_PROPERTI', '', t); s_pr += x['capex_prop']
    x.update(gl=s_gl, ins=s_in, mk=s_mk, dp=s_dp, ak=s_ak, pr=s_pr)
    P[t] = x

# ------------------------------------------------------------------ bahan (K-24, K-26, K-27)
PAKAI_Z = {t: {z: V[t]['sewa_z'][z] * g(S3 + 'PERAWATAN_PER_M2', 't=' + z, t) for z in Z} for t in T}
BH = {}
sq, sv = sa('L2.E5.STOK_UNIT', 'm=' + BHN), sa('L2.E5.SALDO_BAHAN', 'm=' + BHN)
for i, t in enumerate(T):
    use = sum(PAKAI_Z[t].values()); use_n = sum(PAKAI_Z[nxt_t(i)].values())
    target = use_n * g('L2.E5.DIO_BAHAN', 'm=' + BHN, t) / DAYS[t]
    beli = max(F(0), use + target - sq); h = g(S3 + 'HARGA_PERAWATAN', '', t)
    avg = (sv + beli * h) / (sq + beli)
    d = dict(sq=sq, sv=sv, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli * h, avg=avg, use_rp=use * avg)
    sq = sq + beli - use; sv = sv + beli * h - use * avg
    d.update(eq=sq, ev=sv); BH[t] = d

# ------------------------------------------------------------------ aset tetap (K-60..K-63)
FA = {t: {} for t in T}
for a_ in A:
    i = 'a=' + a_
    tuj = teks('L1.11.TUJUAN', i); umur = g('L1.11.UMUR', i); sisa = g('L1.11.NILAI_SISA', i)
    tgl = teks('L1.11.TGL', i); siap = teks('L1.11.BULAN_SIAP', i); lepas = teks('L1.11.BULAN_LEPAS', i)
    harga, akum, adp = sa('L1.11.HARGA', i), sa('L1.11.AKUM', i), sa('L1.11.ADP', i)
    assert harga == g('L1.11.HARGA_AWAL', i) and akum == g('L1.11.AKUM_AWAL', i)
    for t in T:
        d = dict(tuj=tuj, umur=umur, sisa=sisa, h0=harga, ak0=akum, adp0=adp, capex=g('L1.11.CAPEX', i, t), hasil=g('L1.11.HASIL_JUAL', i, t),
                 peny=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t: d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['laba'] = d['hasil'] - (harga - akum); harga = akum = F(0)
        else:
            mulai = tgl or siap
            if harga > 0 and mi(mulai) <= mi(t) < mi(mulai) + umur:
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp); FA[t][a_] = d

# ------------------------------------------------------------------ sewa sebagai penyewa (K-64)
LSEW = 'l=' + L[0]
assert len(L) == 1 and teks('L1.12.TUJUAN_SEWA', LSEW) == 'PABRIK'
SMULAI = teks('L1.12.MULAI_SEWA', LSEW); SMASA = int(g('L1.12.MASA_SEWA', LSEW)); r_ = g('L1.12.DISKONTO', LSEW) / 12
SBAYAR = g('L1.12.BAYAR_SEWA', LSEW, SMULAI)
PV = sum(SBAYAR / (1 + r_) ** n for n in range(SMASA))
LS = {}
liab, rou = sa('L1.12.LIAB_SEWA', LSEW), sa('L1.12.ROU', LSEW)
for t in T:
    d = dict(liab0=liab, rou0=rou, tambah=PV if t == SMULAI else F(0), bunga=liab * r_, bayar=g('L1.12.BAYAR_SEWA', LSEW, t),
             peny=PV / SMASA if mi(SMULAI) <= mi(t) < mi(SMULAI) + SMASA else F(0))
    liab += d['tambah'] + d['bunga'] - d['bayar']; rou += d['tambah'] - d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d

# ------------------------------------------------------------------ biaya dibayar di muka (K-65)
PP = {}
pre0 = pre = sa('L1.12.PREPAID_SALDO')
MM = int(g('L1.12.MASA_MANFAAT'))
for i, t in enumerate(T):
    am_awal = pre0 / MM if i < MM else F(0)
    am_baru = sum((g('L1.12.PREPAID_BAYAR', '', tj) / MM for tj in T if mi(tj) <= mi(t) < mi(tj) + MM), F(0))
    by = g('L1.12.PREPAID_BAYAR', '', t)
    PP[t] = dict(awal=pre, bayar=by, am_awal=am_awal, am_baru=am_baru, amort=am_awal + am_baru); pre += by - am_awal - am_baru
    PP[t]['akhir'] = pre

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_s = {k: sa('L1.9.UTANG_THR', 'k=' + k) for k in K}; bon_s = {k: sa('L1.9.UTANG_BONUS', 'k=' + k) for k in K}
BASIS = {z: teks('L2.E5.BASIS_UPAH', 't=' + z) for z in Z}
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
for t in T:
    v = V[t]
    kend = sum(v['vol'][PK, c] for c in C)
    harian = sum(v['jo'][z] for z in Z if BASIS[z] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', '', t)
    parkir = kend * g('L2.E5.TARIF_BORONG_Q', 'q=' + PK, t)
    for k in K:
        i = 'k=' + k; hc = g('L1.9.HC_DASAR', i, t)
        dasar = (g('L1.9.GAJI_POKOK', i, t) + g('L1.9.TUNJANGAN', i, t)) * IUPAH[t]
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', i, t))
        uv = (harian + parkir) * IUPAH[t] if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * g('L1.9.FAKTOR_THR', i, t) / 12; bon = hc * dasar * g('L1.9.FAKTOR_BONUS', i, t) / 12
        bp = {}
        for p in PROG:
            batas = teks('L1.9.BATAS_' + p, '', t)
            bp[p] = hc * (min(dasar, F(batas)) if batas else dasar) * g('L1.9.TARIF_' + p, '', t)
        bpjs = sum(bp.values()); nm = int(t[-2:])
        d = dict(hc=hc, dasar=dasar, gaji=gaji, uv=uv, thr=thr, bon=bon, bp=bp, bpjs=bpjs, tot=gaji + uv + thr + bon + bpjs,
                 thr0=thr_s[k], bon0=bon_s[k],
                 thr_bayar=thr_s[k] + thr if nm == int(g('L1.9.BULAN_THR')) else F(0),
                 bon_bayar=bon_s[k] + bon if nm == int(g('L1.9.BULAN_BONUS')) else F(0),
                 ug=(gaji + uv) * g('L1.9.HARI_BAYAR_GAJI', '', t) / DAYS[t], ub=bpjs * g('L1.9.HARI_BAYAR_BPJS', '', t) / DAYS[t])
        thr_s[k] += thr - d['thr_bayar']; bon_s[k] += bon - d['bon_bayar']
        d.update(thr1=thr_s[k], bon1=bon_s[k]); SD[t][k] = d
    SD[t]['_'] = dict(kend=kend, harian=harian, parkir=parkir)

# ------------------------------------------------------------------ biaya operasi (K-28..K-38)
P1, P2, P3, P4, P5, P6, P7, P8, P9, P10 = G
BASIS_P = dict(zip(G, ['jo', 'jo', 'ja', 'ja', 'm2', 'ja', 'luas', 'luas', 'm2', 'ja']))
DASAR_ID = {P4: S3 + 'LISTRIK_GEDUNG', P5: S3 + 'AIR_GEDUNG', P6: S3 + 'PERAWATAN_ME', P7: S3 + 'PERAWATAN_BANGUNAN',
            P8: S3 + 'KEBERSIHAN_KEAMANAN', P9: 'L2.E5.POOL_MUTU_DASAR', P10: S3 + 'ASURANSI_GEDUNG'}
CO = {}
for t in T:
    I = IINF[t]; v = V[t]; pb = g('L2.E5.PORSI_BERSAMA', '', t)
    en = {z: v['sewa_z'][z] * (g(S3 + 'PEMAKAIAN_LISTRIK', 't=' + z, t) * g(S3 + 'HARGA_PEMASOK_LISTRIK', '', t)
                               + g(S3 + 'PEMAKAIAN_AIR', 't=' + z, t) * g(S3 + 'HARGA_AIR', '', t)) * I for z in Z}
    bahan = {z: PAKAI_Z[t][z] * BH[t]['avg'] for z in Z}
    peny_p = sum(d['peny'] for d in FA[t].values() if d['tuj'] == 'PABRIK') + LS[t]['peny']
    pool = {P1: SD[t]['TIDAK_LANGSUNG']['tot'] * pb, P2: SD[t]['STAF_PABRIK']['tot'] * pb, P3: peny_p * pb}
    for p, id_ in DASAR_ID.items(): pool[p] = g(id_, '', t) * I
    gerak = {P4: g('L2.E5.POOL_LISTRIK_TARIF', '', t) * v['ja_tot'] * I, P5: g('L2.E5.POOL_AIR_TARIF', '', t) * v['m2'] * I,
             P6: g('L2.E5.POOL_PEML_ALAT_TARIF', '', t) * v['ja_tot'] * I}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'm2': v['sewa_z'], 'luas': v['luas']}
    porsi = {b_: {z: bs[b_][z] / sum(bs[b_].values()) for z in Z} for b_ in bs}
    var = {p: pool[p] * g('L2.E5.POOL_VAR_PCT', 'g=' + p, t) for p in G}
    tet = {p: pool[p] - var[p] for p in G}
    idle = sum(tet.values()) * (1 - v['fs'])
    alok = {(p, z): (var[p] + tet[p] * v['fs']) * porsi[BASIS_P[p]][z] for p in G for z in Z}
    ovh_g = {z: sum(gerak[p] * porsi[BASIS_P[p]][z] for p in gerak) for z in Z}
    ovh_a = {z: sum(alok[p, z] for p in G) for z in Z}
    ovh = {z: ovh_a[z] + ovh_g[z] for z in Z}
    upah = {z: SD[t]['LANGSUNG']['tot'] * pb * porsi['jo'][z] for z in Z}
    hpp_z = {z: bahan[z] + upah[z] + en[z] + ovh[z] for z in Z}
    penuh = {p: pool[p] + gerak.get(p, 0) for p in DASAR_ID}
    CO[t] = dict(en=en, bahan=bahan, pool=pool, gerak=gerak, porsi=porsi, var=var, tet=tet, idle=idle, alok=alok, ovh_a=ovh_a, ovh_g=ovh_g,
                 ovh=ovh, upah=upah, hpp_z=hpp_z, hpp=sum(hpp_z.values()) + idle, penuh=penuh, energi=sum(en.values()),
                 tunai=sum(penuh.values()) + sum(en.values()),
                 gedung=sum(penuh[p] for p in (P4, P5, P6, P7, P8)) + sum(en.values()) + BH[t]['use_rp'])
    CO[t]['noi'] = P[t]['pend'] - CO[t]['gedung']

# ------------------------------------------------------------------ neraca pembuka (K-02)
KI, RK = [f for f in FAS if teks('L1.12.JENIS', 'f=' + f) == 'BERJANGKA'][0], [f for f in FAS if teks('L1.12.JENIS', 'f=' + f) == 'REVOLVER'][0]
def jm(id_, d, anggota_): return sum(sa(id_, f'{d}={x_}') for x_ in anggota_)
st = dict(kas=sa('L1.15.KAS'), piut={c: sa('L1.14.PIUTANG', 'c=' + c) for c in C}, ckpn={c: sa('L1.14.CKPN_SALDO', 'c=' + c) for c in C},
          akr=sa('L1.12.AKRUAL'), ub=sa('L1.14.UTANG_BAHAN'), ul=sa('L1.14.UTANG_LAIN'), imb=sa('L1.9.LIAB_IMBALAN'),
          ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', 'f=' + KI), rk=sa('L1.12.PINJAMAN', 'f=' + RK),
          modal=sa('L1.13.MODAL'), sl=sa('L1.13.SALDO_LABA'), oci=sa('L1.13.AKUM_OCI'), prov=sa('L1.12.PROVISI'),
          dta=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), ug=jm('L1.9.UTANG_GAJI', 'k', K), ubp=jm('L1.9.UTANG_BPJS', 'k', K),
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
p0 = P[T[0]]
st['mka'] = (sum(st['piut'].values()) - sum(st['ckpn'].values()) + BH[T[0]]['sv'] + sum(p0['ak0'].values()) + sum(p0['in0'].values())
             + sum(p0['gl0'].values()) + PP[T[0]]['awal'])
st['mkl'] = (st['ub'] + st['ul'] + st['akr'] + jm('L1.9.UTANG_THR', 'k', K) + st['ug'] + st['ubp'] + jm('L1.9.UTANG_BONUS', 'k', K)
             + st['imb'] + st['pph'] + st['ppn'] + st['prov'] + sum(p0['mk0'].values()) + sum(p0['dp0'].values()))
fa0 = sum(d['h0'] - d['ak0'] + d['adp0'] for d in FA[T[0]].values())
OPEN = dict(aset=st['kas'] + st['mka'] + fa0 + LS[T[0]]['rou0'] + p0['pr0'] + st['dta'],
            liab=st['mkl'] + st['ki'] + st['rk'] + LS[T[0]]['liab0'], ek=st['modal'] + st['sl'] + st['oci'], mka=st['mka'], mkl=st['mkl'])
OPEN0 = dict(st)
assert OPEN['aset'] == OPEN['liab'] + OPEN['ek'], OPEN
assert sum(TBA.values()) == 0

# ------------------------------------------------------------------ laba rugi, pajak, modal kerja, kas (K-40..K-103)
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
KMIN, PLAF = g('L1.12.KAS_MIN'), g('L1.12.PLAFON', 'f=' + RK)
R = {}
for t in T:
    D = DAYS[t]; I = IINF[t]; x = P[t]; co = CO[t]; bh = BH[t]
    tppn = g('L1.13.TARIF_PPN', '', t); pmas = g('L1.13.PORSI_PPN_MASUKAN', '', t); fm = 1 + tppn * pmas
    kena = {c: g('L1.13.PORSI_KENA_PPN', 'c=' + c, t) for c in C}
    # piutang dan cadangan (K-90)
    tagihan = {c: x['neto_c'][c] - x['diakui'][c] - x['selisih'][c] for c in C}
    piut = {c: tagihan[c] * (1 + kena[c] * tppn) * g('L1.14.DSO', 'c=' + c, t) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', 'c=' + c, t) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    # beban penjualan (K-44)
    promosi = g('L1.8.PROMOSI_DASAR', '', t) * I; listing = sum(g('L1.8.LISTING', 'c=' + c, t) for c in C); komisi = sum(x['komisi'].values())
    pj = {u: sum(d['peny'] for d in FA[t].values() if d['tuj'] == u) for u in ('PABRIK', 'JUAL', 'UMUM')}
    bj = promosi + listing + SD[t]['JUAL']['tot'] + pj['JUAL'] + bck + komisi
    # beban umum (K-45)
    ga = {n: sum(g(f'L1.10.{n}_DASAR', 'd=' + d_, t) for d_ in DEPT) * I for n in GA_ID}; ga_tot = sum(ga.values())
    imbal = g('L1.9.IMBALAN_KERJA', '', t); bersama = g('L1.18.BIAYA_BERSAMA', '', t) * g('L1.18.PORSI_ENTITAS', '', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + pj['UMUM'] + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    lepas = sum(d['laba'] for d in FA[t].values()); prb = g('L1.12.PROVISI_BEBAN', '', t); prp = g('L1.12.PROVISI_PAKAI', '', t)
    dpot = sum(x['d_pot'].values()); ll = g('L1.15.LAIN_LAIN', '', t)
    lain = lepas + dpot + ll - prb
    ebit = x['pend'] - co['hpp'] - bj - bu + lain
    peny_at = sum(pj.values()); peny = peny_at + LS[t]['peny']
    b_ki = st['ki'] * g('L1.12.BUNGA_PCT', 'f=' + KI, t) / 12; b_rk = st['rk'] * g('L1.12.BUNGA_PCT', 'f=' + RK, t) / 12
    pbunga = g('L1.15.PDPT_BUNGA', '', t); keu = b_ki + b_rk + LS[t]['bunga'] - pbunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    lsp_ytd = st['lsp_ytd'] + lsp; kor_ytd = st['kor_ytd'] + g('L1.13.KOREKSI', '', t); pkp = lsp_ytd + kor_ytd - g('L1.13.RUGI_FISKAL_AWAL', '', t)
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', '', t); pph = pph_ytd - st['pph_ytd']
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', '', t); btg = st['dta'] - dta
    lb = lsp - pph - btg; ukur = g('L1.9.UKUR_ULANG', '', t); oci = -ukur
    # PPN (K-80..K-82)
    dasar_k = {c: (tagihan[c] + x['terima'][c]) * kena[c] for c in C}
    ppn_k = sum(dasar_k.values()) * tppn
    dasar_lain = ga_tot + co['tunai'] + promosi + listing + komisi
    capex = sum(d['capex'] for d in FA[t].values())
    ppn_m = (bh['beli_rp'] + dasar_lain + capex + x['capex_prop']) * tppn * pmas
    setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', '', t); pph29 = g('L1.13.BAYAR_PPH29', '', t); upph = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-91..K-96)
    ub = bh['beli_rp'] * fm * g('L1.14.DPO_BAHAN', '', t) / D; ul = dasar_lain * fm * g('L1.14.DPO_LAIN', '', t) / D
    akr = (ga_tot + co['tunai']) * g('L1.12.HARI_AKRUAL', '', t) / D
    pes = g('L1.9.BAYAR_PESANGON', '', t); imb = st['imb'] + imbal - pes + ukur; prov = st['prov'] + prb - prp
    thr = sum(SD[t][k]['thr1'] for k in K); bon = sum(SD[t][k]['bon1'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    aol = sum(x['ak'].values()) + sum(x['ins'].values()) + sum(x['gl'].values())
    mka = sum(piut.values()) - sum(ckpn.values()) + bh['ev'] + aol + PP[t]['akhir']
    lol = sum(x['mk'].values()) + sum(x['dp'].values())
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + upph + ppn + prov + lol
    # arus kas (K-103, K-71)
    op = lb + peny + btg - lepas - (mka - st['mka']) + (mkl - st['mkl']) - ukur
    hasil = sum(d['hasil'] for d in FA[t].values()); inv = hasil - capex - x['capex_prop']
    cair = g('L1.12.CAIR', 'f=' + KI, t); angs = g('L1.12.ANGSURAN', 'f=' + KI, t); div = g('L1.13.DIVIDEN', '', t); setm = g('L1.13.SETOR_MODAL', '', t)
    fin0 = cair - angs - LS[t]['pokok'] + setm - div
    pra = st['kas'] + op + inv + fin0
    rv = min(KMIN - pra, PLAF - st['rk']) if pra < KMIN else -min(pra - KMIN, st['rk'])
    kas = pra + rv
    # kas langsung: pemeriksaan silang, tidak memakai laba bersih maupun jumlah modal kerja
    masuk = (sum(tagihan[c] + x['amort'][c] + x['terima'][c] for c in C) + ppn_k - (sum(piut.values()) - sum(st['piut'].values()))
             - (sum(x['ak'].values()) - sum(x['ak0'].values())) + sum(x['d_in'].values()) - sum(x['d_kembali'].values()) + hasil + pbunga + ll + cair + setm)
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['uv'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K) - (ug - st['ug']) - (ubp - st['ubp'])
    keluar = (bh['beli_rp'] * fm - (ub - st['ub']) + dasar_lain * fm - (ul - st['ul']) - (akr - st['akr']) + bersama + sdm + pes + prp
              + PP[t]['bayar'] + (capex + x['capex_prop']) * fm + sum(x['in_bayar'].values()) + LS[t]['bayar'] + b_ki + b_rk + angs + setor + pph25 + pph29 + div)
    kas_l = st['kas'] + masuk - keluar + rv
    # neraca (K-102)
    fh = sum(d['h'] for d in FA[t].values()); fk = sum(d['ak'] for d in FA[t].values()); adp = sum(d['adp'] for d in FA[t].values())
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv; modal = st['modal'] + setm; sl = st['sl'] + lb - div; aoci = st['oci'] + oci
    aset = kas + mka + fh - fk + adp + LS[t]['rou'] + x['pr'] + dta; liab_ = mkl + ki + rk + LS[t]['liab']; ek = modal + sl + aoci
    baru_st = dict(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn, pph=upph, ki=ki, rk=rk, modal=modal, sl=sl, oci=aoci,
                   prov=prov, dta=dta, ug=ug, ubp=ubp, lsp_ytd=lsp_ytd, kor_ytd=kor_ytd, pph_ytd=pph_ytd, mka=mka, mkl=mkl)
    R[t] = dict(st0=st, tagihan=tagihan, piut=piut, ckpn=ckpn, bck=bck, promosi=promosi, listing=listing, komisi=komisi, pj=pj, bj=bj, ga=ga, ga_tot=ga_tot,
                imbal=imbal, bersama=bersama, bu=bu, lepas=lepas, prb=prb, prp=prp, dpot=dpot, ll=ll, lain=lain, ebit=ebit, peny_at=peny_at, peny=peny,
                b_ki=b_ki, b_rk=b_rk, pbunga=pbunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pphb=pph, dta=dta, btg=btg, lb=lb, ukur=ukur, ocib=oci,
                dasar_k=dasar_k, ppn_k=ppn_k, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn=ppn, pph25=pph25, pph29=pph29, upph=upph,
                ub=ub, ul=ul, akr=akr, pes=pes, imb=imb, prov=prov, thr=thr, bon=bon, ug=ug, ubp=ubp, aol=aol, lol=lol, mka=mka, mkl=mkl, op=op, hasil=hasil,
                inv=inv, angs=angs, div=div, fin0=fin0, pra=pra, rv=rv, fin=fin0 + rv, kas=kas, kas_l=kas_l, fh=fh, fk=fk, adp=adp, ki=ki, rk=rk, modal=modal,
                sl=sl, aoci=aoci, aset=aset, liab=liab_, ek=ek)
    st = baru_st

# ------------------------------------------------------------------ pemeriksaan sendiri: tiap nilai harus nol tepat
def periksa():
    o = []
    for t in T:
        x = P[t]; r = R[t]; v = V[t]; co = CO[t]; bh = BH[t]; s0 = r['st0']
        o += [(t, 'aset - liabilitas - ekuitas', r['aset'] - r['liab'] - r['ek']),
              (t, 'kas awal + arus bersih - kas akhir', s0['kas'] + r['op'] + r['inv'] + r['fin'] - r['kas']),
              (t, 'kas tidak langsung - kas langsung', r['kas'] - r['kas_l']),
              (t, 'mutasi bahan Rp', bh['sv'] + bh['beli_rp'] - sum(co['bahan'].values()) - bh['ev']),
              (t, 'mutasi bahan satuan', bh['sq'] + bh['beli'] - bh['use'] - bh['eq']),
              (t, 'pool dasar - alokasi - menganggur', sum(co['pool'].values()) - sum(co['ovh_a'].values()) - co['idle']),
              (t, 'bagian gerak - beban zona', sum(co['gerak'].values()) - sum(co['ovh_g'].values())),
              (t, 'SDM langsung - upah zona', SD[t]['LANGSUNG']['tot'] - sum(co['upah'].values())),
              (t, 'disewa + ditolak - permintaan', sum(v['sewa'].values()) + sum(v['tolak'].values()) - sum(v['minta'].values())),
              (t, 'HPP = seluruh biaya operasi', co['hpp'] - bh['use_rp'] - co['tunai'] - r['pj']['PABRIK'] - LS[t]['peny']
               - sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')))]
        for c in C:
            o += [(t, 'mutasi aset sewa GL ' + c, x['gl0'][c] + x['selisih'][c] - x['gl'][c]),
                  (t, 'mutasi insentif ' + c, x['in0'][c] + x['in_bayar'][c] - x['amort'][c] - x['ins'][c]),
                  (t, 'mutasi di muka ' + c, x['mk0'][c] + x['terima'][c] - x['diakui'][c] - x['mk'][c]),
                  (t, 'mutasi jaminan ' + c, x['dp0'][c] + x['d_in'][c] - x['d_kembali'][c] - x['d_pot'][c] - x['dp'][c])]
        for z in Z: assert 0 < v['sewa_z'][z] <= v['kap'][z]
        assert min(v['sewa'].values()) >= 0
    return o

if __name__ == '__main__':
    f = lambda y: f'{float(y):,.2f}'
    print('PV sewa', f(PV), '| aset pembuka', f(OPEN['aset']))
    for t in T:
        x = P[t]; r = R[t]; v = V[t]; co = CO[t]
        print('==', t, 'okup', float(v['okup']), 'fs', float(v['fs']), 'minta', {z: f(v['minta_z'][z]) for z in Z}, 'idle', f(co['idle']))
        print(' efektif', [f(y) for y in v['efektif'].values()], 'selisih', [f(y) for y in x['selisih'].values()], 'tor', [f(y) for y in v['tor'].values()])
        print(' upah var', f(SD[t]['LANGSUNG']['uv']), 'komisi', [f(y) for y in x['komisi'].values()], 'amort', [f(y) for y in x['amort'].values()], 'bck', f(r['bck']))
        for n in ('ebit', 'keu', 'lsp', 'lb', 'op', 'inv', 'fin', 'kas', 'ppn', 'upph', 'mka', 'mkl', 'aset', 'liab', 'ek', 'rv'): print('  ', n, f(r[n]))
        print('   pend', f(x['pend']), 'hpp', f(co['hpp']), 'bj', f(r['bj']), 'bu', f(r['bu']), 'lain', f(r['lain']), 'noi', f(co['noi']))
    pr = periksa(); print('periksa', len(pr), 'butir; tidak nol:', [(q_, float(y)) for *q_, y in pr if y != 0])
    print('isian tidak terpakai:', sorted({k[0] for k in set(ISI) - DIPAKAI}))
    print('saldo awal tidak terpakai:', sorted(set(SAW) - SAW_PAKAI))
