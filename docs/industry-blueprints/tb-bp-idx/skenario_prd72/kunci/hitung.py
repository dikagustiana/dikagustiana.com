# Hitung tangan KUNCI PRD-72 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-72 dan masukan/ yang sudah ada.
# Tidak membaca registry, mesin, paket, tertutup, atau skrip penyusun masukan. Presisi penuh (Fraction);
# pembulatan hanya saat menulis kunci. Lapis umum disesuaikan dari skenario_ops40/hitung.py setelah membaca ulang
# K-01..K-09 dan K-40..K-104 PRD-72 (butir bertanda †); E11 (K-110..K-140), E5 (K-10..K-38) dan aliran antar-engine
# (K-141..K-145) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-72'
MAS = OUT + '/masukan'


def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))


# ------------------------------------------------------------------ baca masukan (data skenario, tidak diubah)
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}


def key(ix):
    return tuple(sorted(tuple(kv.split('=', 1)) for kv in ix.split('|'))) if ix else ()


def num(s):
    try:
        return F(s)
    except (ValueError, ZeroDivisionError):
        return s


ISI = {}
for r in rd(MAS + '/isian.csv'):
    ISI.setdefault((r['id'], key(r['indeks'])), {})[r['periode']] = num(r['nilai'])
SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], key(r['indeks']))] = F(r['nilai'])
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
ANG = rd(MAS + '/anggota.csv')


def mem(d, lk):
    return [a['anggota'] for a in ANG if a['dimensi'] == d and a['lingkup'] == lk]


def g(id_, p='*', **ix):
    """Nilai isian pada periode p (baris bulan p, kalau tidak ada baris '*'); kosong = 0 (K-04)."""
    d = ISI.get((id_, tuple(sorted(ix.items()))))
    if not d:
        return F(0)
    if p in d:
        return d[p]
    return d.get('*', F(0))


def g_ada(id_, **ix):
    return (id_, tuple(sorted(ix.items()))) in ISI


def s0(id_, **ix):
    return SA.get((id_, tuple(sorted(ix.items()))), F(0))


# anggota
R_ = mem('r', 'E11')           # proyek
Y_ = mem('y', 'E11')           # tipe unit
C11 = mem('c', 'E11')          # kelas E11
G11 = mem('g', 'E11')          # pool E11 berurutan
TZ = mem('t', 'E5')            # zona
C5 = mem('c', 'E5')            # kelas E5
Q = mem('q', 'E5')
M = mem('m', 'E5')
J = mem('j', 'E5')
G5 = mem('g', 'E5')            # pool E5 berurutan
C = mem('c', 'L1')
K = mem('k', 'L1')
A = mem('a', 'L1')
DEPT = mem('d', 'L1')
SEWA = mem('l', 'L1')
FAS = mem('f', 'L1')
RY = [(r, y) for r in R_ for y in Y_]
ATR = {(a['dimensi'], a['anggota']): dict(kv.split('=', 1) for kv in a['atribut'].split(';')) if a['atribut'] else {}
       for a in ANG}

# ------------------------------------------------------------------ util
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())


def nxt_t(i):
    return T[i + 1] if i < len(T) - 1 else T[i]       # K-03


def mi(ym):
    y, m = str(ym).split('-')
    return int(y) * 12 + int(m) - 1


def div(a, b):
    return F(a) / b if b else F(0)


TPPN = g('L1.13.TARIF_PPN')
PMASUK = g('L1.13.PORSI_PPN_MASUKAN')
TPPH = g('L1.13.TARIF_PPH')
SKV, SKH, SKB, SKE, SKU = (g('L1.17.SKEN_VOL'), g('L1.17.SKEN_HARGA'), g('L1.17.SKEN_BAHAN'), g('L1.17.SKEN_ENERGI'),
                           g('L1.17.SKEN_UPAH'))       # K-08: semuanya kosong = 0

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t)
    b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_, b_

PORSI_E11 = g('L3.PRD72.PORSI_E11')
PORSI_E5 = 1 - PORSI_E11                               # K-142

# ------------------------------------------------------------------ aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}
for a in A:
    tuj = g('L1.11.TUJUAN', a=a)
    umur = g('L1.11.UMUR', a=a)
    sisa = g('L1.11.NILAI_SISA', a=a)
    tgl = g('L1.11.TGL', a=a) or None
    siap = g('L1.11.BULAN_SIAP', a=a) or None
    lepas = g('L1.11.BULAN_LEPAS', a=a) or None
    harga, akum, adp = s0('L1.11.HARGA', a=a), s0('L1.11.AKUM', a=a), s0('L1.11.ADP', a=a)
    assert harga == g('L1.11.HARGA_AWAL', a=a) and akum == g('L1.11.AKUM_AWAL', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a) if lepas == t else F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp
            harga += adp
            adp = F(0)
        if lepas == t:                                   # K-63: dihapus per akhir bulan lalu, tidak disusutkan
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

LS = {t: {} for t in T}
for l in SEWA:
    mulai, masa, disk = g('L1.12.MULAI_SEWA', l=l), g('L1.12.MASA_SEWA', l=l), g('L1.12.DISKONTO', l=l)
    bayar0 = g('L1.12.BAYAR_SEWA', mulai, l=l)
    r = disk / 12
    PV = bayar0 * (1 - (1 + r) ** (-int(masa))) / r * (1 + r)       # anuitas di muka
    liab, rou = s0('L1.12.LIAB_SEWA', l=l), s0('L1.12.ROU', l=l)
    for t in T:
        d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=PV,
                 tuj=g('L1.12.TUJUAN_SEWA', l=l))
        if mi(t) >= mi(mulai) and mi(t) < mi(mulai) + masa:
            if t == mulai:
                d['tambah'] = PV
                liab += PV
                rou += PV
            else:
                d['bunga'] = liab * r
                liab += d['bunga']
            d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=l)
            liab -= d['bayar']
            d['peny'] = PV / masa
            rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
        LS[t][l] = d

PP = {}
pre = s0('L1.12.PREPAID_SALDO')
MASA_MANFAAT = g('L1.12.MASA_MANFAAT')
for i, t in enumerate(T):
    amort = s0('L1.12.PREPAID_SALDO') / MASA_MANFAAT if i < MASA_MANFAAT else F(0)   # saldo pembuka mulai Januari
    for tb_ in T:
        v = g('L1.12.PREPAID_BAYAR', tb_)
        if v and mi(t) >= mi(tb_) and mi(t) < mi(tb_) + MASA_MANFAAT:
            amort += v / MASA_MANFAAT
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']


def peny_tuj(t, tuj):
    return (sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == tuj) +
            sum(LS[t][l]['peny'] for l in SEWA if LS[t][l]['tuj'] == tuj))


# ------------------------------------------------------------------ E5: kapasitas, permintaan, volume (K-20..K-23a)
V5 = {}
for i, t in enumerate(T):
    D = DAYS[t]
    sedia = {z: g('L3.PRD72.LUAS_SEWA', t, t=z) - g('L3.PRD72.LUAS_TUTUP_SEWA', t, t=z) for z in TZ}
    hjual = {z: D - g('L3.PRD72.HARI_TUTUP_SEWA', t, t=z) for z in TZ}
    kap = {z: sedia[z] * hjual[z] * 1 for z in TZ}                       # putaran 1
    minta = {(z, c): g('L3.PRD72.LUAS_TERISI', t, t=z, c=c) * D * (1 + SKV) for z in TZ for c in C5}
    minta_t = {z: sum(minta[(z, c)] for c in C5) for z in TZ}
    jual = {}
    for z in TZ:
        for c in C5:
            if minta_t[z] <= kap[z]:
                jual[(z, c)] = minta[(z, c)]
            else:
                jual[(z, c)] = div(minta[(z, c)] * kap[z], minta_t[z])
    tolak = {k_: minta[k_] - jual[k_] for k_ in jual}
    jual_t = {z: sum(jual[(z, c)] for c in C5) for z in TZ}
    jual_c = {c: sum(jual[(z, c)] for z in TZ) for c in C5}
    tagih = dict(jual)                                                   # K-22: minimum kosong
    okup = sum(jual_t.values()) / sum(kap.values())
    vol = {q: {c: sum(jual[(z, c)] * g('L3.PRD72.INTENSITAS_SC', t, q=q, t=z) for z in TZ) for c in C5} for q in Q}
    jo = {z: jual_t[z] * g('L2.E5.JAM_ORANG_UNIT', t, t=z) for z in TZ}
    ja = {z: jual_t[z] * g('L2.E5.JAM_ALAT_UNIT', t, t=z) for z in TZ}
    fs = min(F(1), okup / g('L3.PRD72.OKUPANSI_NORMAL_SEWA', t))
    V5[t] = dict(sedia=sedia, hjual=hjual, kap=kap, luas=dict(sedia), minta=minta, minta_t=minta_t, jual=jual, tolak=tolak,
                 jual_t=jual_t, jual_c=jual_c, tagih=tagih, okup=okup, vol=vol, jo=jo, ja=ja, jo_tot=sum(jo.values()),
                 ja_tot=sum(ja.values()), ph_tot=sum(jual_t.values()), fs=fs)

# ------------------------------------------------------------------ E5 bahan (K-24, K-26, K-27)
def pakai_t(t, m):
    return {z: V5[t]['jual_t'][z] * g('L2.E5.RESEP_UNIT', t, t=z, m=m) for z in TZ}


BH = {t: {} for t in T}
for m in M:
    sq, sv = s0('L2.E5.STOK_UNIT', m=m), s0('L2.E5.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use_z = pakai_t(t, m)
        use = sum(use_z.values())
        use_n = sum(pakai_t(nxt_t(i), m).values())
        target = use_n * g('L2.E5.DIO_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (g('L2.E5.HARGA_LOKAL', t, m=m) + g('L2.E5.HARGA_USD', t, m=m) * g('L1.1.KURS', t)) * (1 + SKB)
        beli_rp = beli * h
        avg = div(sv + beli_rp, sq + beli)
        use_rp = use * avg
        BH[t][m] = dict(sq=sq, sv=sv, use_z=use_z, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp,
                        avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}
bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
BULAN_THR, BULAN_BONUS = g('L1.9.BULAN_THR'), g('L1.9.BULAN_BONUS')


def batas(id_):
    b = g(id_)
    return b if b else None


for i, t in enumerate(T):
    nmon = int(t[-2:])
    v = V5[t]
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU)
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        harian = borong = borong_q = F(0)
        if k == 'LANGSUNG':                               # K-52: hanya E5; kedua zona BULANAN
            basis = {z: g('L2.E5.BASIS_UPAH', t, t=z) for z in TZ}
            harian = sum(v['jo'][z] for z in TZ if basis[z] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t)
            borong = sum(v['jual_t'][z] * g('L2.E5.TARIF_BORONG', t, t=z) for z in TZ if basis[z] == 'BORONG')
            borong_q = sum(sum(v['vol'][q].values()) * g('L2.E5.TARIF_BORONG_Q', t, q=q) for q in Q)
            harian, borong, borong_q = [x * IUPAH[t] * (1 + SKU) for x in (harian, borong, borong_q)]
        upah_hb = harian + borong + borong_q
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {}
        for p_, tid, bid in [('kes', 'TARIF_KES', 'BATAS_KES'), ('jht', 'TARIF_JHT', 'BATAS_JHT'), ('jkk', 'TARIF_JKK', 'BATAS_JKK'),
                             ('jkm', 'TARIF_JKM', 'BATAS_JKM'), ('jp', 'TARIF_JP', 'BATAS_JP')]:
            bt = batas('L1.9.' + bid)
            prog[p_] = hc * (min(dasar, bt) if bt is not None else dasar) * g('L1.9.' + tid)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon, bpjs=bpjs, tot=tot, ug=ug, ub=ub,
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar,
                        **prog)

# ------------------------------------------------------------------ E5 biaya operasi (K-27..K-37)
POOL5_ID = {'listrik fasilitas': 'L3.PRD72.LISTRIK_SEWA_DASAR', 'air dan utilitas': 'L3.PRD72.AIR_SEWA_DASAR',
            'pemeliharaan peralatan': 'L3.PRD72.PEML_ALAT_SEWA_DASAR', 'pemeliharaan bangunan': 'L3.PRD72.PEML_BANGUNAN_SEWA_DASAR',
            'kebersihan dan keamanan': 'L3.PRD72.KEBERSIHAN_SEWA_DASAR', 'keselamatan dan mutu': 'L3.PRD72.MUTU_SEWA_DASAR',
            'asuransi operasi': 'L3.PRD72.ASURANSI_SEWA_DASAR'}
assert G5[3:] == list(POOL5_ID)
POOL5_BASIS = dict(zip(G5, ['jo', 'jo', 'ja', 'ja', 'ph', 'ja', 'luas', 'luas', 'ph', 'ja']))
CO5 = {}
for t in T:
    I = IINF[t]
    v = V5[t]
    en_z = {z: sum(v['jual_t'][z] * g('L2.E5.ENERGI_UNIT', t, t=z, j=j) * g('L2.E5.HARGA_ENERGI', t, j=j) for j in J) * I * (1 + SKE)
            for z in TZ}                                                       # K-28
    bahan_z = {z: sum(BH[t][m]['use_z'][z] * BH[t][m]['avg'] for m in M) for z in TZ}   # K-27
    pool = {G5[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_E5, G5[1]: SD[t]['STAF_PABRIK']['tot'] * PORSI_E5,
            G5[2]: peny_tuj(t, 'PABRIK') * PORSI_E5}
    for gg, id_ in POOL5_ID.items():
        pool[gg] = g(id_, t) * I * ((1 + SKE) if gg == 'listrik fasilitas' else 1)
    gerak = {'listrik fasilitas': g('L2.E5.POOL_LISTRIK_TARIF', t) * v['ja_tot'] * I * (1 + SKE),   # K-29a
             'air dan utilitas': g('L2.E5.POOL_AIR_TARIF', t) * v['ph_tot'] * I,
             'pemeliharaan peralatan': g('L2.E5.POOL_PEML_ALAT_TARIF', t) * v['ja_tot'] * I}
    ovh_gerak = {z: gerak['listrik fasilitas'] * div(v['ja'][z], v['ja_tot']) + gerak['air dan utilitas'] * div(v['jual_t'][z], v['ph_tot'])
                 + gerak['pemeliharaan peralatan'] * div(v['ja'][z], v['ja_tot']) for z in TZ}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'ph': v['jual_t'], 'luas': v['luas']}
    var = {gg: pool[gg] * g('L2.E5.POOL_VAR_PCT', t, g=gg) for gg in G5}           # K-30
    tet = {gg: pool[gg] - var[gg] for gg in G5}
    serap = {gg: tet[gg] * v['fs'] for gg in G5}                                  # K-31
    idle = sum(tet[gg] - serap[gg] for gg in G5)
    alok = {z: {} for z in TZ}
    for gg in G5:
        tot_b = sum(bs[POOL5_BASIS[gg]].values())
        if tot_b == 0:
            idle += var[gg] + serap[gg]
            for z in TZ:
                alok[z][gg] = F(0)
        else:
            for z in TZ:
                alok[z][gg] = (var[gg] + serap[gg]) * bs[POOL5_BASIS[gg]][z] / tot_b
    upah = {z: SD[t]['LANGSUNG']['tot'] * PORSI_E5 * v['jo'][z] / v['jo_tot'] for z in TZ}   # K-33
    ovh_alok = {z: sum(alok[z].values()) for z in TZ}
    ovh = {z: ovh_alok[z] + ovh_gerak[z] for z in TZ}
    hpp_z = {z: bahan_z[z] + upah[z] + en_z[z] + ovh[z] for z in TZ}             # K-34
    hpp = sum(hpp_z.values()) + idle                                              # K-37 (layanan nol)
    tunai = sum(pool[gg] for gg in POOL5_ID) + sum(gerak.values()) + sum(en_z.values())   # K-38
    CO5[t] = dict(en_z=en_z, bahan_z=bahan_z, pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()), ovh_gerak=ovh_gerak,
                  var=var, tet=tet, serap=serap, idle=idle, alok=alok, upah=upah, ovh_alok=ovh_alok, ovh=ovh, hpp_z=hpp_z,
                  hpp=hpp, tunai=tunai, energi=sum(en_z.values()))

# ------------------------------------------------------------------ E5 pendapatan dan saldo per kelas (K-10..K-19a)
RV5 = {}
st5 = dict(muka={c: s0('L2.E5.SALDO_MUKA', c=c) for c in C5}, dep={c: s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C5},
           gl={c: s0('L2.E5.SALDO_SEWA_GL', c=c) for c in C5}, ins={c: s0('L2.E5.SALDO_INSENTIF', c=c) for c in C5},
           ak={c: s0('L2.E5.ASET_KONTRAK', c=c) for c in C5}, prop=s0('L2.E5.SALDO_PROPERTI'),
           pungut={c: s0('L2.E5.SALDO_PUNGUT', c=c) for c in C5})
for i, t in enumerate(T):
    D = DAYS[t]
    v = V5[t]
    rev = {}
    for z in TZ:
        for c in C5:
            tarif_hari = g('L3.PRD72.TARIF_SEWA_M2', t, t=z, c=c) / D                    # K-10
            kot = v['tagih'][(z, c)] * tarif_hari * (1 + SKH)
            pot = kot * g('L3.PRD72.DISKON_SEWA', t, t=z, c=c)                         # K-11
            kl = (kot - pot) * g('L2.E5.KLAIM_PCT', t, t=z, c=c)                       # K-12
            rev[(z, c)] = dict(tarif_hari=tarif_hari, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    lay = {q: {c: v['vol'][q][c] * g('L3.PRD72.TARIF_SC', t, q=q, c=c) * (1 + SKH) for c in C5} for q in Q}   # K-15
    sewa_c = {c: sum(rev[(z, c)]['neto'] for z in TZ) for c in C5}
    lay_c = {c: sum(lay[q][c] for q in Q) for c in C5}
    # K-17b insentif
    ins_bayar = {c: g('L2.E5.INSENTIF_BAYAR', t, c=c) for c in C5}
    ins_amort = {c: sum(g('L2.E5.INSENTIF_BAYAR', tj, c=c) / g('L2.E5.MASA_INSENTIF', tj, c=c) for tj in T
                        if g('L2.E5.INSENTIF_BAYAR', tj, c=c) and mi(tj) <= mi(t) < mi(tj) + g('L2.E5.MASA_INSENTIF', tj, c=c))
                 for c in C5}
    ins = {c: st5['ins'][c] + ins_bayar[c] - ins_amort[c] for c in C5}
    neto_c = {c: sewa_c[c] + lay_c[c] - ins_amort[c] for c in C5}                     # K-16
    # K-17a garis lurus
    selisih = {c: sum(v['tagih'][(z, c)] * g('L2.E5.TARIF_SELISIH', t, t=z, c=c) for z in TZ) * (1 + SKH) for c in C5}
    gl = {c: st5['gl'][c] + selisih[c] for c in C5}
    # K-17c properti investasi
    perolehan = g('L3.PRD72.PEROLEHAN_PROPERTI_SEWA', t)
    prop = st5['prop'] + perolehan
    # K-18 sewa di muka
    terima = {c: g('L3.PRD72.SEWA_DITERIMA_MUKA', t, c=c) for c in C5}
    diakui = {c: sum(g('L3.PRD72.SEWA_DITERIMA_MUKA', tj, c=c) / g('L3.PRD72.MASA_SEWA_MUKA', tj, c=c) for tj in T
                     if g('L3.PRD72.SEWA_DITERIMA_MUKA', tj, c=c) and mi(tj) <= mi(t) < mi(tj) + g('L3.PRD72.MASA_SEWA_MUKA', tj, c=c))
              for c in C5}
    muka = {c: st5['muka'][c] + terima[c] - diakui[c] for c in C5}
    # K-19 uang jaminan
    dpt = {c: g('L3.PRD72.DEPOSIT_SEWA_TERIMA', t, c=c) for c in C5}
    dpk = {c: g('L3.PRD72.DEPOSIT_SEWA_KEMBALI', t, c=c) for c in C5}
    dpp = {c: g('L3.PRD72.DEPOSIT_SEWA_POTONG', t, c=c) for c in C5}
    dep = {c: st5['dep'][c] + dpt[c] - dpk[c] - dpp[c] for c in C5}
    # K-19a aset kontrak sewa
    ak = {c: sewa_c[c] * g('L2.E5.HARI_BELUM_TAGIH', t, c=c) / D for c in C5}
    # dasar tagihan dan dasar PPN keluaran per kelas (K-90, K-80)
    tagihan = {c: neto_c[c] - diakui[c] - selisih[c] for c in C5}
    dasar_ppn = {c: (neto_c[c] - diakui[c] - selisih[c] + terima[c]) * (1 - g('L2.E5.PORSI_INTERNAL', t, c=c)) for c in C5}
    RV5[t] = dict(rev=rev, lay=lay, sewa_c=sewa_c, lay_c=lay_c, ins_bayar=ins_bayar, ins_amort=ins_amort, ins=ins, ins0=dict(st5['ins']),
                  neto_c=neto_c, selisih=selisih, gl=gl, gl0=dict(st5['gl']), perolehan=perolehan, prop=prop, prop0=st5['prop'],
                  terima=terima, diakui=diakui, muka=muka, muka0=dict(st5['muka']), dpt=dpt, dpk=dpk, dpp=dpp, dep=dep,
                  dep0=dict(st5['dep']), ak=ak, tagihan=tagihan, dasar_ppn=dasar_ppn, pungut=dict(st5['pungut']),
                  beban_jual=sum(g('L2.E5.BEBAN_JUAL_LAIN', t, c=c) for c in C5))
    st5.update(muka=muka, dep=dep, gl=gl, ins=ins, ak=ak, prop=prop)

# ------------------------------------------------------------------ E11 konstanta per tipe dan proyek
KELAS = {y: g('L3.PRD72.KELAS_TIPE', y=y) for y in Y_}
assert set(KELAS.values()) <= set(C11)
LJUAL = {y: g('L3.PRD72.LUAS_BANGUNAN_TIPE', y=y) for y in Y_}
LTANAH = {y: g('L3.PRD72.LUAS_TANAH_TIPE', y=y) for y in Y_}
POOL11_ID = {G11[4]: 'L3.PRD72.BIAYA_PERIZINAN_DASAR', G11[5]: 'L3.PRD72.BIAYA_KEAMANAN_DASAR',
             G11[6]: 'L3.PRD72.BIAYA_ASURANSI_CAR_DASAR', G11[7]: 'L3.PRD72.BIAYA_PEML_LOKASI_DASAR'}
POOL11_BASIS = dict(zip(G11, ['jt', 'jt', 'jt', 'ja', 'unit', 'luas', 'luas', 'luas']))

# ------------------------------------------------------------------ loop utama: E11 + lapis umum per bulan
E11 = {}
R = {}
# saldo E11 bergulir
s11 = dict(
    stj={ry: s0('L2.E11.STOK_TERJUAL', r=ry[0], y=ry[1]) for ry in RY},
    spp={ry: s0('L2.E11.STOK_PPJB', r=ry[0], y=ry[1]) for ry in RY},
    sbg={ry: s0('L2.E11.STOK_BANGUN', r=ry[0], y=ry[1]) for ry in RY},
    sse={ry: s0('L2.E11.STOK_SELESAI', r=ry[0], y=ry[1]) for ry in RY},
    kjual={ry: s0('L2.E11.KUM_JUAL', r=ry[0], y=ry[1]) for ry in RY},
    kserah={ry: s0('L2.E11.KUM_SERAH', r=ry[0], y=ry[1]) for ry in RY},
    um={ry: s0('L2.E11.UM_KUM', r=ry[0], y=ry[1]) for ry in RY},
    akr={ry: s0('L2.E11.AKRESI_KUM', r=ry[0], y=ry[1]) for ry in RY},
    kpw={ry: s0('L2.E11.KUM_PDPT_WAKTU', r=ry[0], y=ry[1]) for ry in RY},
    khw={ry: s0('L2.E11.KUM_HPP_WAKTU', r=ry[0], y=ry[1]) for ry in RY},
    neto={ry: s0('L2.E11.NETO_KONTRAK', r=ry[0], y=ry[1]) for ry in RY},
    sisa={ry: s0('L2.E11.TAGIHAN_SISA', r=ry[0], y=ry[1]) for ry in RY},
    tahan={ry: s0('L2.E11.KPR_TAHAN_SALDO', r=ry[0], y=ry[1]) for ry in RY},
    refund={ry: s0('L2.E11.UTANG_REFUND', r=ry[0], y=ry[1]) for ry in RY},
    komisi={ry: s0('L2.E11.ASET_KOMISI', r=ry[0], y=ry[1]) for ry in RY},
    nrv={ry: s0('L2.E11.CAD_NRV', r=ry[0], y=ry[1]) for ry in RY},
    bank_m2={r: s0('L2.E11.BANK_M2', r=r) for r in R_}, bank={r: s0('L2.E11.BANK_RP', r=r) for r in R_},
    kem_m2={r: s0('L2.E11.KEMBANG_M2', r=r) for r in R_}, kem={r: s0('L2.E11.KEMBANG_RP', r=r) for r in R_},
    re_neto={r: s0('L2.E11.RE_NETO', r=r) for r in R_},
    um_lahan={r: s0('L2.E11.UM_LAHAN', r=r) for r in R_}, um_kontr={r: s0('L2.E11.UM_KONTR', r=r) for r in R_},
    retensi={r: s0('L2.E11.UTANG_RETENSI', r=r) for r in R_}, ktagih={r: s0('L2.E11.KUM_TAGIH_K', r=r) for r in R_},
    kbiaya={r: s0('L2.E11.KUM_BIAYA', r=r) for r in R_}, garansi={r: s0('L2.E11.PROVISI_GARANSI', r=r) for r in R_},
    ukontr={r: s0('L2.E11.UTANG_KONTRAKTOR', r=r) for r in R_})
for r in R_:   # pembuka: posisi neto RE selaras dengan persediaan dan taksiran
    assert s0('L2.E11.RE_RP', r=r) == max(F(0), s11['re_neto'][r]) and s0('L2.E11.TAKSIRAN_BIAYA', r=r) == max(F(0), -s11['re_neto'][r])
for ry in RY:
    assert s0('L2.E11.ASET_KONTRAK', r=ry[0], y=ry[1]) == max(F(0), s11['neto'][ry])
    assert s0('L2.E11.LIAB_KONTRAK', r=ry[0], y=ry[1]) == max(F(0), -s11['neto'][ry])

# saldo lapis umum
st = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'),
          ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), fin=s0('L1.13.SALDO_PPH_FINAL'),
          pinj={f: s0('L1.12.PINJAMAN', f=f) for f in FAS}, modal=s0('L1.13.MODAL'),
          ug={k: s0('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: s0('L1.9.UTANG_BPJS', k=k) for k in K},
          prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=s0('L1.13.AKUM_OCI'), sl=s0('L1.13.SALDO_LABA'),
          umc={c: s0('L1.14.UM_PELANGGAN', c=c) for c in C}, ump=s0('L1.14.UM_PEMASOK'),
          lsp_ytd=F(0), kor_ytd=F(0), korfis_ytd=F(0), pph_ytd=F(0))
JENIS = {f: g('L1.12.JENIS', f=f) for f in FAS}
FKI = [f for f in FAS if JENIS[f] == 'BERJANGKA']
FRK = [f for f in FAS if JENIS[f] == 'REVOLVER']


def mk_open():
    """Neraca pembuka menurut K-94..K-96 dan K-102 dari saldo_awal.csv."""
    piut = sum(st['piut'].values()) - sum(st['ckpn'].values())
    pers = (sum(s0('L2.E5.SALDO_BAHAN', m=m) for m in M) + sum(s11['bank'].values()) + sum(s11['kem'].values())
            + sum(max(F(0), s11['re_neto'][r]) for r in R_) - sum(s11['nrv'].values()))
    e11a = (sum(s11['um_lahan'].values()) + sum(s11['um_kontr'].values()) + sum(max(F(0), s11['neto'][ry]) for ry in RY)
            + sum(s11['komisi'].values()) + sum(s11['tahan'].values()))
    e5a = sum(s0('L2.E5.ASET_KONTRAK', c=c) + s0('L2.E5.SALDO_INSENTIF', c=c) + s0('L2.E5.SALDO_SEWA_GL', c=c) for c in C5)
    mka = piut + pers + e11a + e5a + s0('L1.14.PIUTANG_TALANGAN') + st['ump'] + s0('L1.12.PREPAID_SALDO') + max(F(0), -st['fin'])
    e11l = (sum(max(F(0), -s11['neto'][ry]) for ry in RY) + sum(s11['refund'].values()) + sum(s11['ukontr'].values())
            + sum(s11['retensi'].values()) + sum(s11['garansi'].values()) + sum(max(F(0), -s11['re_neto'][r]) for r in R_))
    e5l = sum(s0('L2.E5.SALDO_MUKA', c=c) + s0('L2.E5.SALDO_DEPOSIT', c=c) + s0('L2.E5.SALDO_PUNGUT', c=c) for c in C5)
    mkl = (st['ub'] + st['ul'] + sum(st['umc'].values()) + st['akr'] + sum(s0('L1.9.UTANG_THR', k=k) for k in K)
           + sum(st['ug'].values()) + sum(st['ubp'].values()) + sum(s0('L1.9.UTANG_BONUS', k=k) for k in K) + st['imb']
           + st['pph'] + st['ppn'] + max(F(0), st['fin']) + st['prov'] + e11l + e5l)
    fa = sum(s0('L1.11.HARGA', a=a) - s0('L1.11.AKUM', a=a) + s0('L1.11.ADP', a=a) for a in A)
    rou = sum(s0('L1.12.ROU', l=l) for l in SEWA)
    aset = st['kas'] + mka + fa + rou + s0('L2.E5.SALDO_PROPERTI') + st['dta'] + s0('L1.12.DERIVATIF_NW') + s0('L1.12.KAS_DIBATASI_LAIN')
    liab = mkl + sum(st['pinj'].values()) + sum(s0('L1.12.LIAB_SEWA', l=l) for l in SEWA)
    ek = st['modal'] + st['sl'] + st['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers)


OPEN = mk_open()
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]
    I = IINF[t]
    v5 = V5[t]
    co5 = CO5[t]
    rv5 = RV5[t]
    e = {}
    # ---------------- K-111 harga unit
    harga = {(r, y): g('L3.PRD72.HARGA_M2', t, r=r, y=y) * LJUAL[y] * (1 + SKH) for (r, y) in RY}
    sep = {r: g('L3.PRD72.SEPANJANG_L3', t, r=r) for r in R_}
    # ---------------- K-112 arus unit
    u = {}
    for ry in RY:
        r, y = ry
        pesan = g('L3.PRD72.PESAN_TIPE', t, r=r, y=y) * (1 + SKV)
        ppjb = g('L3.PRD72.PPJB_TIPE', t, r=r, y=y)
        batal = g('L3.PRD72.BATAL_TIPE', t, r=r, y=y)
        rencana = g('L3.PRD72.SERAH_JADWAL', t, r=r, y=y)
        mulai = g('L3.PRD72.MULAI_BANGUN', t, r=r, y=y)
        selesai = g('L3.PRD72.SELESAI_BANGUN', t, r=r, y=y)
        tj_pre = s11['stj'][ry] + pesan
        pp_pre = s11['spp'][ry] + ppjb
        siap = s11['sse'][ry] + selesai
        serah = min(rencana, tj_pre - batal, max(F(0), pp_pre - batal), siap)
        stj = tj_pre - serah - batal
        spp = max(F(0), pp_pre - serah - batal)
        sbg = s11['sbg'][ry] + mulai - selesai
        sse = siap - serah
        unsold = max(F(0), sse - stj)
        kjual = s11['kjual'][ry] + pesan - batal
        kserah = s11['kserah'][ry] + serah
        p_serah = div(serah, tj_pre)
        p_batal = div(batal, tj_pre)
        u[ry] = dict(pesan=pesan, ppjb=ppjb, batal=batal, rencana=rencana, mulai=mulai, selesai=selesai, tj_pre=tj_pre, pp_pre=pp_pre,
                     siap=siap, serah=serah, stj=stj, spp=spp, sbg=sbg, sse=sse, unsold=unsold, kjual=kjual, kserah=kserah,
                     p_serah=p_serah, p_batal=p_batal, kjual0=s11['kjual'][ry], kserah0=s11['kserah'][ry], spp0=s11['spp'][ry])
        # K-113 uang muka
        terima = (pesan * g('L3.PRD72.TANDA_JADI_L3', t, r=r, y=y) + ppjb * g('L3.PRD72.DP_PPJB', t, r=r, y=y)
                  + s11['spp'][ry] * g('L3.PRD72.CICILAN_DP', t, r=r, y=y))
        um0 = s11['um'][ry]
        um_serah = (um0 + terima) * p_serah
        um_batal = (um0 + terima) * p_batal
        um = um0 + terima - um_serah - um_batal
        # K-114 akresi
        akr0 = s11['akr'][ry]
        akresi = um0 * g('L3.PRD72.PORSI_UM_JAUH', t, r=r) * g('L3.PRD72.TARIF_DISKONTO_L3', t) / 12
        akr_serah = (akr0 + akresi) * p_serah
        akr_batal = (akr0 + akresi) * p_batal
        akr = akr0 + akresi - akr_serah - akr_batal
        u[ry].update(terima=terima, um0=um0, um_serah=um_serah, um_batal=um_batal, um=um, akr0=akr0, akresi=akresi,
                     akr_serah=akr_serah, akr_batal=akr_batal, akr=akr)
    # ---------------- K-125 tanah cadangan
    ln = {}
    for r in R_:
        beli_m2 = g('L3.PRD72.LUAS_LAHAN_BELI', t, r=r)
        nilai = beli_m2 * g('L3.PRD72.HARGA_LAHAN_M2', t, r=r)
        bphtb = nilai * g('L3.PRD72.TARIF_BPHTB', t)
        izin = g('L3.PRD72.BIAYA_IZIN', t, r=r)
        perolehan = nilai + bphtb + izin
        um_bayar = g('L3.PRD72.BAYAR_UM_LAHAN_L3', t, r=r)
        um_pakai = min(s11['um_lahan'][r] + um_bayar, nilai)
        um_lahan = s11['um_lahan'][r] + um_bayar - um_pakai
        ke_kem = g('L3.PRD72.LAHAN_KE_KEMBANG', t, r=r)
        bank_m2 = s11['bank_m2'][r] + beli_m2 - ke_kem
        avg = div(s11['bank'][r] + perolehan, s11['bank_m2'][r] + beli_m2)
        nilai_kem = ke_kem * avg
        bank = s11['bank'][r] + perolehan - nilai_kem
        ln[r] = dict(beli_m2=beli_m2, nilai=nilai, bphtb=bphtb, izin=izin, perolehan=perolehan, um_bayar=um_bayar, um_pakai=um_pakai,
                     um_lahan=um_lahan, um_lahan0=s11['um_lahan'][r], ke_kem=ke_kem, bank_m2=bank_m2, bank_m20=s11['bank_m2'][r],
                     avg=avg, nilai_kem=nilai_kem, bank=bank, bank0=s11['bank'][r])
    # ---------------- K-127 kontraktor
    kt = {}
    for r in R_:
        nkb, nkp = g('L3.PRD72.NILAI_KONTRAK_BANGUN', t, r=r), g('L3.PRD72.NILAI_KONTRAK_INFRA', t, r=r)
        tb_b = nkb * g('L3.PRD72.PROGRES_BANGUN', t, r=r)
        tb_p = nkp * g('L3.PRD72.PROGRES_INFRA', t, r=r)
        tag = tb_b + tb_p
        ret_tahan = tag * g('L3.PRD72.RETENSI_KONTRAKTOR', t, r=r)
        ret_bayar = s11['retensi'][r] * g('L3.PRD72.LEPAS_RETENSI_L3', t)
        retensi = s11['retensi'][r] + ret_tahan - ret_bayar
        umk_bayar = g('L3.PRD72.UM_KONTRAKTOR_BAYAR', t, r=r)
        umk_potong = min(s11['um_kontr'][r] + umk_bayar, tag * g('L3.PRD72.POTONG_UM_KONTRAKTOR', t, r=r))
        um_kontr = s11['um_kontr'][r] + umk_bayar - umk_potong
        ukontr = (tag * (1 + TPPN * PMASUK) - ret_tahan - umk_potong) * g('L3.PRD72.HARI_BAYAR_KONTRAKTOR', t, r=r) / D
        ktagih = s11['ktagih'][r] + tag
        pct = min(F(1), div(ktagih, nkb + nkp))                       # K-116
        kt[r] = dict(nkb=nkb, nkp=nkp, tb_b=tb_b, tb_p=tb_p, tag=tag, ret_tahan=ret_tahan, ret_bayar=ret_bayar, retensi=retensi,
                     retensi0=s11['retensi'][r], umk_bayar=umk_bayar, umk_potong=umk_potong, um_kontr=um_kontr,
                     um_kontr0=s11['um_kontr'][r], ukontr=ukontr, ktagih=ktagih, ktagih0=s11['ktagih'][r], pct=pct)
    # ---------------- K-126 tanah dalam pengembangan
    km = {}
    for r in R_:
        ke_re_m2 = sum(u[(r, y)]['mulai'] * LTANAH[y] for y in Y_)
        kem_m2 = s11['kem_m2'][r] + ln[r]['ke_kem'] - ke_re_m2
        pemb = s11['kem_m2'][r] + ln[r]['ke_kem']
        dasar_rp = s11['kem'][r] + ln[r]['nilai_kem'] + kt[r]['tb_p']
        nilai_re = ke_re_m2 * div(dasar_rp, pemb)
        kem = s11['kem'][r] + ln[r]['nilai_kem'] + kt[r]['tb_p'] - nilai_re
        km[r] = dict(ke_re_m2=ke_re_m2, kem_m2=kem_m2, kem_m20=s11['kem_m2'][r], pemb=pemb, dasar_rp=dasar_rp, nilai_re=nilai_re,
                     kem=kem, kem0=s11['kem'][r])
    # ---------------- K-138/K-139 pool overhead E11
    pool11 = {G11[0]: SD[t]['LANGSUNG']['tot'] * PORSI_E11, G11[1]: SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI_E11,
              G11[2]: SD[t]['STAF_PABRIK']['tot'] * PORSI_E11, G11[3]: peny_tuj(t, 'PABRIK') * PORSI_E11}
    for gg, id_ in POOL11_ID.items():
        pool11[gg] = g(id_, t) * I
    basis11 = {'jt': {r: g('L3.PRD72.JAM_TIM_PROYEK', t, r=r) for r in R_},
               'ja': {r: g('L3.PRD72.JAM_ALAT_PROYEK', t, r=r) for r in R_},
               'unit': {r: sum(u[(r, y)]['mulai'] + u[(r, y)]['selesai'] for y in Y_) for r in R_},
               'luas': {r: g('L3.PRD72.LUAS_LOKASI_AKTIF', t, r=r) for r in R_}}
    fs11 = min(F(1), sum(basis11['luas'].values()) / g('L3.PRD72.LUAS_LOKASI_NORMAL', t))
    var11 = {gg: pool11[gg] * g('L2.E11.POOL_VAR_PCT', t, g=gg) for gg in G11}
    tet11 = {gg: pool11[gg] - var11[gg] for gg in G11}
    serap11 = {gg: tet11[gg] * fs11 for gg in G11}
    idle11 = sum(tet11[gg] - serap11[gg] for gg in G11)
    alok11 = {r: {} for r in R_}
    for gg in G11:
        bb = basis11[POOL11_BASIS[gg]]
        tb_ = sum(bb.values())
        for r in R_:
            alok11[r][gg] = (var11[gg] + serap11[gg]) * bb[r] / tb_ if tb_ else F(0)
        if not tb_:
            idle11 += var11[gg] + serap11[gg]
    ovh_kap = {r: sum(alok11[r].values()) for r in R_}
    ovh_tunai11 = sum(pool11[gg] for gg in POOL11_ID)
    # ---------------- K-132 kapitalisasi bunga
    bunga = {f: st['pinj'][f] * g('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_tot = sum(bunga.values())
    suku = div(bunga_tot, sum(st['pinj'].values()))
    bk = {}
    for r in R_:
        unit_ren = sum(g('L3.PRD72.UNIT_PER_TIPE', t, r=r, y=y) for y in Y_)
        p_terjual = div(sum(u[(r, y)]['kjual'] for y in Y_), unit_ren)
        re0 = max(F(0), s11['re_neto'][r])
        dasar = (s11['kem'][r] + re0) * g('L3.PRD72.AKTIF_BANGUN', t, r=r) * (1 - sep[r] * p_terjual)
        bk[r] = dict(unit_ren=unit_ren, p_terjual=p_terjual, re0=re0, kem0=s11['kem'][r], aktif=g('L3.PRD72.AKTIF_BANGUN', t, r=r),
                     dasar=dasar, potensial=dasar * suku)
    pot_tot = sum(bk[r]['potensial'] for r in R_)
    bkap_tot = min(pot_tot, bunga_tot)
    for r in R_:
        bk[r]['kap'] = bkap_tot * div(bk[r]['potensial'], pot_tot)
    # ---------------- K-130 biaya proyek dan biaya per unit
    bp = {}
    for r in R_:
        kap_bln = ln[r]['nilai_kem'] + kt[r]['tb_b'] + kt[r]['tb_p'] + bk[r]['kap'] + ovh_kap[r]
        kbiaya = s11['kbiaya'][r] + kap_bln
        est = kbiaya + g('L3.PRD72.SISA_BIAYA_L3', t, r=r)
        njr = {y: g('L3.PRD72.UNIT_PER_TIPE', t, r=r, y=y) * harga[(r, y)] for y in Y_}
        njr_tot = sum(njr.values())
        assert njr_tot != 0
        bu_ = {}
        for y in Y_:
            alok = est * njr[y] / njr_tot
            unit_ren = g('L3.PRD72.UNIT_PER_TIPE', t, r=r, y=y)
            per_m2 = div(alok, unit_ren * LJUAL[y])
            bu_[y] = dict(njr=njr[y], alok=alok, per_m2=per_m2, biaya_unit=per_m2 * LJUAL[y])
        bp[r] = dict(kap_bln=kap_bln, kbiaya=kbiaya, kbiaya0=s11['kbiaya'][r], sisa=g('L3.PRD72.SISA_BIAYA_L3', t, r=r), est=est,
                     njr_tot=njr_tot, y=bu_)
    # ---------------- K-115..K-121, K-131, K-133..K-135, K-137 per proyek × tipe
    for ry in RY:
        r, y = ry
        x = u[ry]
        h = harga[ry]
        bu = bp[r]['y'][y]['biaya_unit']
        p_sep = sep[r]
        pdpt_serah = (1 - p_sep) * x['serah'] * h                           # K-115
        kpw = p_sep * kt[r]['pct'] * x['kjual'] * h                          # K-116
        pdpt_waktu = kpw - s11['kpw'][ry]
        nominal = pdpt_serah + pdpt_waktu
        pdpt = nominal + x['akr_serah']                                      # K-117
        # K-118
        plafon = x['serah'] * h * g('L3.PRD72.KPR_PORSI', t, y=y)
        tahan_baru = plafon * g('L3.PRD72.TAHAN_BANK_PORSI', t, y=y)
        kpr_cair = plafon - tahan_baru
        lepas_tahan = s11['tahan'][ry] * g('L3.PRD72.LEPAS_TAHAN_L3', t)
        tahan = s11['tahan'][ry] + tahan_baru - lepas_tahan
        sisa = x['serah'] * h - x['um_serah'] - plafon
        kas = x['terima'] + kpr_cair + lepas_tahan + s11['sisa'][ry]
        # K-119
        neto = (s11['neto'][ry] + pdpt - x['terima'] - x['akresi'] - plafon - sisa + x['um_batal'] + x['akr_batal'])
        # K-120
        hangus_pct = g('L3.PRD72.PORSI_HANGUS', t, y=y)
        refund_baru = x['um_batal'] * (1 - hangus_pct)
        refund_bayar = s11['refund'][ry] * g('L3.PRD72.BAYAR_REFUND_L3', t)
        refund = s11['refund'][ry] + refund_baru - refund_bayar
        hangus = x['um_batal'] * hangus_pct + x['akr_batal']
        # K-121
        iuran = (s11['kserah'][ry] + x['serah']) * g('L3.PRD72.IURAN_PER_UNIT', t, y=y)
        # K-131
        hpp_serah = (1 - p_sep) * x['serah'] * bu
        khw = p_sep * kt[r]['pct'] * x['kjual'] * bu
        hpp_waktu = khw - s11['khw'][ry]
        hpp = hpp_serah + hpp_waktu
        # K-133
        nrv_unit = g('L3.PRD72.NRV_PER_UNIT', t, y=y)
        nrv = x['unsold'] * max(F(0), bu - nrv_unit)
        b_nrv = nrv - s11['nrv'][ry]
        # K-134
        b_garansi = x['serah'] * g('L3.PRD72.GARANSI_PER_UNIT', t, y=y)
        # K-135
        kom_timbul = x['pesan'] * h * g('L3.PRD72.KOMISI_PCT_L3', t, y=y)
        kom_amort = (s11['komisi'][ry] + kom_timbul) * (x['p_serah'] + x['p_batal'])
        komisi = s11['komisi'][ry] + kom_timbul - kom_amort
        # K-137
        tf = g('L3.PRD72.TARIF_FINAL_L3', t, y=y)
        final_beban = nominal * tf + x['um_batal'] * tf
        final_setor = kas * tf
        x.update(harga=h, biaya_unit=bu, pdpt_serah=pdpt_serah, kpw=kpw, kpw0=s11['kpw'][ry], pdpt_waktu=pdpt_waktu, nominal=nominal,
                 pdpt=pdpt, plafon=plafon, tahan_baru=tahan_baru, kpr_cair=kpr_cair, lepas_tahan=lepas_tahan, tahan=tahan,
                 tahan0=s11['tahan'][ry], sisa=sisa, sisa0=s11['sisa'][ry], kas=kas, neto0=s11['neto'][ry], neto=neto,
                 aset_kontrak=max(F(0), neto), liab_kontrak=max(F(0), -neto), refund_baru=refund_baru, refund_bayar=refund_bayar,
                 refund=refund, refund0=s11['refund'][ry], hangus=hangus, iuran=iuran, hpp_serah=hpp_serah, khw=khw,
                 khw0=s11['khw'][ry], hpp_waktu=hpp_waktu, hpp=hpp, nrv=nrv, nrv0=s11['nrv'][ry], b_nrv=b_nrv, b_garansi=b_garansi,
                 kom_timbul=kom_timbul, kom_amort=kom_amort, komisi=komisi, komisi0=s11['komisi'][ry], tf=tf, final_beban=final_beban,
                 final_setor=final_setor, kelas=KELAS[y])
    # ---------------- K-128 posisi neto real estat; K-134 provisi garansi
    re = {}
    for r in R_:
        hpp_r = sum(u[(r, y)]['hpp'] for y in Y_)
        neto_re = s11['re_neto'][r] + km[r]['nilai_re'] + kt[r]['tb_b'] + bk[r]['kap'] + ovh_kap[r] - hpp_r
        gar_beban = sum(u[(r, y)]['b_garansi'] for y in Y_)
        gar_pakai = s11['garansi'][r] * g('L3.PRD72.PAKAI_GARANSI_L3', t)
        re[r] = dict(neto0=s11['re_neto'][r], hpp_r=hpp_r, neto=neto_re, re_rp=max(F(0), neto_re), taksiran=max(F(0), -neto_re),
                     gar_beban=gar_beban, gar_pakai=gar_pakai, garansi=s11['garansi'][r] + gar_beban - gar_pakai,
                     garansi0=s11['garansi'][r], kawasan=g('L3.PRD72.BEBAN_KAWASAN_L3', t, r=r))
    # ---------------- K-137 koreksi fiskal, K-122 per kelas, K-140 beban pokok
    korfis = -sum(u[ry]['nominal'] + u[ry]['akr_serah'] - u[ry]['akresi'] - u[ry]['hpp'] - u[ry]['b_garansi'] - u[ry]['kom_amort'] for ry in RY)
    pint = {c: g('L3.PRD72.PORSI_INTERNAL_E11', t, c=c) for c in C11}
    kel = {}
    for c in C11:
        rys = [ry for ry in RY if KELAS[ry[1]] == c]
        pdpt_c = sum(u[ry]['pdpt'] for ry in rys)
        kel[c] = dict(pdpt=pdpt_c, tagih=sum(u[ry]['sisa'] for ry in rys) * (1 - pint[c]),
                      dasar_ppn=sum(u[ry]['kas'] for ry in rys) * (1 - pint[c]), unit=sum(u[ry]['serah'] for ry in rys),
                      internal=pdpt_c * pint[c])
    internal = sum(kel[c]['internal'] for c in C11)
    kawasan = sum(re[r]['kawasan'] for r in R_)
    hpp11 = (sum(u[ry]['hpp'] for ry in RY) + sum(u[ry]['b_garansi'] for ry in RY) + sum(u[ry]['b_nrv'] for ry in RY)
             + idle11 + kawasan)
    e = dict(harga=harga, sep=sep, u=u, ln=ln, kt=kt, km=km, pool=pool11, basis=basis11, fs=fs11, var=var11, tet=tet11,
             serap=serap11, idle=idle11, alok=alok11, ovh_kap=ovh_kap, ovh_tunai=ovh_tunai11 + kawasan, pool_tunai=ovh_tunai11,
             bunga=bunga, bunga_tot=bunga_tot, suku=suku, bk=bk, pot_tot=pot_tot, bkap_tot=bkap_tot, bp=bp, re=re, korfis=korfis,
             kel=kel, internal=internal, kawasan=kawasan, hpp=hpp11,
             iuran=sum(u[ry]['iuran'] for ry in RY), hangus=sum(u[ry]['hangus'] for ry in RY),
             akresi=sum(u[ry]['akresi'] for ry in RY), kom_amort=sum(u[ry]['kom_amort'] for ry in RY),
             final_beban=sum(u[ry]['final_beban'] for ry in RY), final_setor=sum(u[ry]['final_setor'] for ry in RY),
             tagih_kontr=sum(kt[r]['tag'] for r in R_))
    E11[t] = e

    # ================= lapis umum
    neto5 = rv5['neto_c']
    pend_c = {c: (kel[c]['pdpt'] if c in C11 else F(0)) + (neto5[c] if c in C5 else F(0)) for c in C}   # K-144
    pend = sum(pend_c.values()) + e['iuran'] - internal                    # K-100
    hpp = hpp11 + co5['hpp'] - internal
    # beban penjualan (K-40..K-44, K-90)
    vol_c = {c: (kel[c]['unit'] if c in C11 else F(0)) + (v5['jual_c'][c] if c in C5 else F(0)) for c in C}
    kirim = sum(vol_c[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(pend_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    tagihan = {c: (kel[c]['tagih'] if c in C11 else F(0)) + (rv5['tagihan'][c] if c in C5 else F(0)) for c in C}
    pk = {c: g('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    piut = {c: tagihan[c] * (1 + pk[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    jual_khusus = e['kom_amort'] + rv5['beban_jual']
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
             'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
    ga = {gid: sum(g('L1.10.' + gid + '_DASAR', t, d=dd) for dd in DEPT) * I for gid in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban, prov_pakai = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    dep_potong = sum(rv5['dpp'].values())
    lain_in = g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_beban + e['hangus'] + dep_potong
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + sum(LS[t][l]['peny'] for l in SEWA)
    bunga_sewa = sum(LS[t][l]['bunga'] for l in SEWA)
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_tot + bunga_sewa + e['akresi'] - bkap_tot - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp
    st['kor_ytd'] += g('L1.13.KOREKSI', t)
    st['korfis_ytd'] += korfis
    pkp = st['lsp_ytd'] + st['kor_ytd'] + st['korfis_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']
    st['pph_ytd'] = pph_ytd
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    b_tangguh = st['dta'] - dta
    final_beban = e['final_beban']
    lb = lsp - pph - b_tangguh - final_beban
    ukur = g('L1.9.UKUR_ULANG', t)
    oci = -ukur
    lk = lb + oci
    # PPN (K-80..K-82)
    dasar_k = {c: ((kel[c]['dasar_ppn'] if c in C11 else F(0)) + (rv5['dasar_ppn'][c] if c in C5 else F(0))) * pk[c] for c in C}
    ppn_k = (sum(dasar_k.values()) + e['iuran']) * TPPN
    beli_b = sum(BH[t][m]['beli_rp'] for m in M)
    ovh_tunai = co5['tunai'] + e['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + rv5['beban_jual']      # K-81 (amortisasi komisi nonkas keluar)
    capex = sum(FA[t][a]['capex'] for a in A)
    dasar_engine = e['tagih_kontr'] + rv5['perolehan']
    dasar_masuk = (beli_b - internal) + dasar_lain + capex + dasar_engine
    ppn_m = dasar_masuk * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    fin_akhir = st['fin'] + final_beban - e['final_setor']                                 # K-86
    # modal kerja (K-90..K-96)
    ub = (beli_b - internal) * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - g('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    umc = {c: g('L1.14.UM_PELANGGAN', t, c=c) for c in C}
    ump = g('L1.14.UM_PEMASOK', t)
    pers_b = sum(BH[t][m]['ev'] for m in M)
    pers11 = (sum(ln[r]['bank'] for r in R_) + sum(km[r]['kem'] for r in R_) + sum(re[r]['re_rp'] for r in R_)
              - sum(u[ry]['nrv'] for ry in RY))
    pers = pers_b + pers11                                                                # K-94
    oa11 = (sum(ln[r]['um_lahan'] for r in R_) + sum(kt[r]['um_kontr'] for r in R_) + sum(u[ry]['aset_kontrak'] for ry in RY)
            + sum(u[ry]['komisi'] for ry in RY) + sum(u[ry]['tahan'] for ry in RY))
    oa5 = sum(rv5['ak'].values()) + sum(rv5['ins'].values()) + sum(rv5['gl'].values())
    ol11 = (sum(u[ry]['liab_kontrak'] for ry in RY) + sum(u[ry]['refund'] for ry in RY) + sum(kt[r]['ukontr'] for r in R_)
            + sum(kt[r]['retensi'] for r in R_) + sum(re[r]['garansi'] for r in R_) + sum(re[r]['taksiran'] for r in R_))
    ol5 = sum(rv5['muka'].values()) + sum(rv5['dep'].values()) + sum(rv5['pungut'].values())
    thr = sum(SD[t][k]['thr_ak'] for k in K)
    bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K)
    ubp = sum(SD[t][k]['ub'] for k in K)
    mka = (sum(piut.values()) - sum(ckpn.values()) + pers + oa11 + oa5 + ump + PP[t]['akhir'] + max(F(0), -fin_akhir))   # K-95
    mkl = (ub + ul + sum(umc.values()) + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + max(F(0), fin_akhir) + prov
           + ol11 + ol5)                                                                    # K-96
    # arus kas (K-103)
    op = lb + peny_tot + b_tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - rv5['perolehan']
    angs = sum(g('L1.12.ANGSURAN', t, f=f) for f in FKI)
    cair = sum(g('L1.12.CAIR', t, f=f) for f in FKI)
    pokok_sewa = sum(LS[t][l]['pokok'] for l in SEWA)
    setor_modal, dividen = g('L1.13.SETOR_MODAL', t), g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    kas_min = g('L1.12.KAS_MIN', t)
    rk0 = sum(st['pinj'][f] for f in FRK)
    plafon = sum(g('L1.12.PLAFON', t, f=f) for f in FRK)
    if kas_pre < kas_min:
        rv = min(kas_min - kas_pre, plafon - rk0)
    else:
        rv = -min(kas_pre - kas_min, rk0)
    fin = fin0 + rv
    kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A)
    fa_ak = sum(FA[t][a]['ak'] for a in A)
    adp = sum(FA[t][a]['adp'] for a in A)
    pinj = dict(st['pinj'])
    for f in FKI:
        pinj[f] = st['pinj'][f] + g('L1.12.CAIR', t, f=f) - g('L1.12.ANGSURAN', t, f=f)
    for f in FRK:
        pinj[f] = st['pinj'][f] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    modal = st['modal'] + setor_modal
    rou = sum(LS[t][l]['rou'] for l in SEWA)
    liab_sewa = sum(LS[t][l]['liab'] for l in SEWA)
    aset = kas + mka + (fa_h - fa_ak) + adp + rou + rv5['prop'] + dta
    liab = mkl + sum(pinj.values()) + liab_sewa
    ek = modal + sl + akum_oci
    R[t] = dict(pend_c=pend_c, pend=pend, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                tagihan=tagihan, pk=pk, piut=piut, ckpn=ckpn, piut0=dict(st['piut']), ckpn0=dict(st['ckpn']), bck=bck,
                peny_jual=peny_jual, jual_khusus=jual_khusus, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal,
                bersama=bersama, bu=bu, laba_lepas=laba_lepas, prov_beban=prov_beban, prov_pakai=prov_pakai, dep_potong=dep_potong,
                lain_in=lain_in, lain=lain, ebit=ebit, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_sewa=bunga_sewa,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dta=dta, dta0=st['dta'],
                b_tangguh=b_tangguh, final_beban=final_beban, lb=lb, ukur=ukur, oci=oci, lk=lk, akum_oci=akum_oci,
                dasar_k=dasar_k, ppn_k=ppn_k, beli_b=beli_b, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex,
                dasar_engine=dasar_engine, dasar_masuk=dasar_masuk, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, fin_awal=st['fin'], fin_akhir=fin_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'], pers_b=pers_b, pers11=pers11, pers=pers,
                oa11=oa11, oa5=oa5, ol11=ol11, ol5=ol5, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, inv=inv, angs=angs, cair=cair, pokok_sewa=pokok_sewa, fin0=fin0,
                kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pinj=pinj,
                pinj0=dict(st['pinj']), sl=sl, sl0=st['sl'], modal=modal, aset=aset, liab=liab, ek=ek, rou=rou, liab_sewa=liab_sewa,
                prepaid=PP[t]['akhir'], dividen=dividen, setor_modal=setor_modal, umc=umc, ump=ump, kas_min=kas_min)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, fin=fin_akhir, pinj=pinj,
              sl=sl, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, dta=dta, oci=akum_oci,
              modal=modal, umc=umc, ump=ump)
    prev = dict(mka=mka, mkl=mkl)
    # gulir saldo E11
    for ry in RY:
        x = u[ry]
        s11['stj'][ry], s11['spp'][ry], s11['sbg'][ry], s11['sse'][ry] = x['stj'], x['spp'], x['sbg'], x['sse']
        s11['kjual'][ry], s11['kserah'][ry], s11['um'][ry], s11['akr'][ry] = x['kjual'], x['kserah'], x['um'], x['akr']
        s11['kpw'][ry], s11['khw'][ry], s11['neto'][ry], s11['sisa'][ry] = x['kpw'], x['khw'], x['neto'], x['sisa']
        s11['tahan'][ry], s11['refund'][ry], s11['komisi'][ry], s11['nrv'][ry] = x['tahan'], x['refund'], x['komisi'], x['nrv']
    for r in R_:
        s11['bank_m2'][r], s11['bank'][r], s11['um_lahan'][r] = ln[r]['bank_m2'], ln[r]['bank'], ln[r]['um_lahan']
        s11['kem_m2'][r], s11['kem'][r], s11['re_neto'][r] = km[r]['kem_m2'], km[r]['kem'], re[r]['neto']
        s11['um_kontr'][r], s11['retensi'][r], s11['ktagih'][r] = kt[r]['um_kontr'], kt[r]['retensi'], kt[r]['ktagih']
        s11['kbiaya'][r], s11['garansi'][r], s11['ukontr'][r] = bp[r]['kbiaya'], re[r]['garansi'], kt[r]['ukontr']


# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('pembuka', 'jumlah tb_awal', sum(TB_AWAL.values()))]
    for i, t in enumerate(T):
        x = R[t]; e = E11[t]; co = CO5[t]; v = V5[t]; rv = RV5[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for m in M:
            h = BH[t][m]
            out.append((t, f'mutasi bahan {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
            assert h['eq'] >= 0 and h['sq'] + h['beli'] > 0
        out.append((t, 'biaya bahan zona - pemakaian Rp', sum(co['bahan_z'].values()) - sum(BH[t][m]['use_rp'] for m in M)))
        out.append((t, 'pool E5 dasar - (alokasi + menganggur)', sum(co['pool'].values()) - sum(co['ovh_alok'].values()) - co['idle']))
        out.append((t, 'tarif pool E5 - beban langsung zona', co['gerak_tot'] - sum(co['ovh_gerak'].values())))
        out.append((t, 'pool E11 - (kapitalisasi + tidak terserap)', sum(e['pool'].values()) - sum(e['ovh_kap'].values()) - e['idle']))
        bersama = SD[t]['LANGSUNG']['tot'] + SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] + peny_tuj(t, 'PABRIK')
        out.append((t, 'biaya bersama - (E11 pool 1-4 + E5 upah + pool 1-3)',
                    bersama - sum(e['pool'][gg] for gg in G11[:4]) - sum(co['upah'].values()) - sum(co['pool'][gg] for gg in G5[:3])))
        for c in C5:
            out.append((t, f'mutasi sewa di muka {c}', rv['muka0'][c] + rv['terima'][c] - rv['diakui'][c] - rv['muka'][c]))
            out.append((t, f'mutasi uang jaminan {c}', rv['dep0'][c] + rv['dpt'][c] - rv['dpk'][c] - rv['dpp'][c] - rv['dep'][c]))
            out.append((t, f'mutasi insentif {c}', rv['ins0'][c] + rv['ins_bayar'][c] - rv['ins_amort'][c] - rv['ins'][c]))
            out.append((t, f'mutasi sewa garis lurus {c}', rv['gl0'][c] + rv['selisih'][c] - rv['gl'][c]))
        for z in TZ:
            assert v['kap'][z] > 0 and v['minta_t'][z] > 0 and v['jual_t'][z] <= v['kap'][z], (t, z)
        for ry in RY:
            u_ = e['u'][ry]
            out.append((t, f'mutasi uang muka {ry}', u_['um0'] + u_['terima'] - u_['um_serah'] - u_['um_batal'] - u_['um']))
            out.append((t, f'mutasi akresi {ry}', u_['akr0'] + u_['akresi'] - u_['akr_serah'] - u_['akr_batal'] - u_['akr']))
            out.append((t, f'mutasi komisi {ry}', u_['komisi0'] + u_['kom_timbul'] - u_['kom_amort'] - u_['komisi']))
            out.append((t, f'mutasi KPR ditahan {ry}', u_['tahan0'] + u_['tahan_baru'] - u_['lepas_tahan'] - u_['tahan']))
            out.append((t, f'mutasi refund {ry}', u_['refund0'] + u_['refund_baru'] - u_['refund_bayar'] - u_['refund']))
            out.append((t, f'aset - liab kontrak = neto {ry}', u_['aset_kontrak'] - u_['liab_kontrak'] - u_['neto']))
            if e['sep'][ry[0]] == 0:   # titik waktu: posisi = -(uang muka + akresi)
                out.append((t, f'posisi titik waktu {ry}', u_['neto'] + u_['um'] + u_['akr']))
            out.append((t, f'mutasi stok terjual {ry}', u_['tj_pre'] - u_['serah'] - u_['batal'] - u_['stj']))
            assert u_['serah'] >= 0 and u_['sse'] >= 0
        for r in R_:
            ln = e['ln'][r]; km = e['km'][r]; kt = e['kt'][r]; re = e['re'][r]
            out.append((t, f'mutasi tanah cadangan {r}', ln['bank0'] + ln['perolehan'] - ln['nilai_kem'] - ln['bank']))
            out.append((t, f'mutasi tanah kembang {r}', km['kem0'] + ln['nilai_kem'] + kt['tb_p'] - km['nilai_re'] - km['kem']))
            out.append((t, f'mutasi uang muka lahan {r}', ln['um_lahan0'] + ln['um_bayar'] - ln['um_pakai'] - ln['um_lahan']))
            out.append((t, f'mutasi uang muka kontraktor {r}', kt['um_kontr0'] + kt['umk_bayar'] - kt['umk_potong'] - kt['um_kontr']))
            out.append((t, f'mutasi retensi {r}', kt['retensi0'] + kt['ret_tahan'] - kt['ret_bayar'] - kt['retensi']))
            out.append((t, f'mutasi garansi {r}', re['garansi0'] + re['gar_beban'] - re['gar_pakai'] - re['garansi']))
            out.append((t, f'RE: persediaan - taksiran = neto {r}', re['re_rp'] - re['taksiran'] - re['neto']))
            out.append((t, f'biaya dialokasikan habis {r}', sum(e['bp'][r]['y'][y]['alok'] for y in Y_) - e['bp'][r]['est']))
            assert ln['bank_m2'] >= 0 and km['kem_m2'] >= 0
        out.append((t, 'bunga kapital dibagi habis', sum(e['bk'][r]['kap'] for r in R_) - e['bkap_tot']))
        assert e['bkap_tot'] <= e['bunga_tot']
    for c in C5:
        out.append(('Q1', f'sewa di muka kumulatif {c}',
                    s0('L2.E5.SALDO_MUKA', c=c) + sum(RV5[t]['terima'][c] - RV5[t]['diakui'][c] for t in T) - RV5[T[-1]]['muka'][c]))
    return out


if __name__ == '__main__':
    for t in T:
        x = R[t]; e = E11[t]; v = V5[t]; co = CO5[t]
        print('==', t)
        print(' E5 okup', round(float(v['okup']), 5), 'fs', round(float(v['fs']), 5), 'hpp', rnd(co['hpp']), 'idle', rnd(co['idle']))
        print(' E5 neto', {c: rnd(RV5[t]['neto_c'][c]) for c in C5})
        print(' E11 kelas', {c: rnd(e['kel'][c]['pdpt']) for c in C11}, 'internal', rnd(e['internal']), 'hpp', rnd(e['hpp']),
              'idle', rnd(e['idle']), 'fs', round(float(e['fs']), 5))
        print(' E11 bunga', rnd(e['bunga_tot']), 'kap', rnd(e['bkap_tot']), 'akresi', rnd(e['akresi']), 'korfis', rnd(e['korfis']))
        for r in R_:
            print('   ', r, 'RE', rnd(e['re'][r]['neto']), 'kem', rnd(e['km'][r]['kem']), 'bank', rnd(e['ln'][r]['bank']),
                  'est', rnd(e['bp'][r]['est']), 'pct', round(float(e['kt'][r]['pct']), 5),
                  'bu', {y: rnd(e['bp'][r]['y'][y]['biaya_unit']) for y in Y_ if e['bp'][r]['y'][y]['biaya_unit']})
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'final', rnd(x['final_beban']),
              'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']), 'saldo final', rnd(x['fin_akhir']), 'ub', rnd(x['ub']))
        print(' aset', rnd(x['aset']), 'liab', rnd(x['liab']), 'ek', rnd(x['ek']))
    print('pembuka aset', rnd(OPEN['aset']), 'liab', rnd(OPEN['liab']), 'ek', rnd(OPEN['ek']))
    bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
