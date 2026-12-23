"""Hitung tangan PRD-77 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
yang SUDAH dibuat mandor di /tmp/s7/f/PRD-77 (hasil.csv, tb_akhir.csv). Mesin hitung TIDAK dijalankan; registry tidak dibaca.
Kerangka lapis umum disalin dari skenario_prd72/kunci/hitung.py (kunci yang sudah cocok), lalu disesuaikan dengan K-nn
PRD-77 (bertanda †); E3 (K-10..K-39), E5 (K-110..K-149) dan aliran antar-engine (K-150..K-156) ditulis dari KEBIJAKAN.
Presisi penuh (Fraction). Pemakaian: python3 -I hitung_tangan.py [folder_hasil]"""
import csv
import os
import sys
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-77'
MAS = OUT + '/masukan'
HAS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s7/f/PRD-77'
MUT = os.environ.get('MUT', '')   # nama mutasi (bukti_mutasi.py); kosong = kebijakan apa adanya


def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))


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
SA = {(r['id'], key(r['indeks'])): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
TB_AWAL = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
ANG = rd(MAS + '/anggota.csv')


def mem(d, lk):
    return [a['anggota'] for a in ANG if a['dimensi'] == d and a['lingkup'] == lk]


def g(id_, per='*', **ix):
    d = ISI.get((id_, tuple(sorted(ix.items()))))
    if not d:
        return F(0)
    if per in d:
        return d[per]
    return d.get('*', F(0))


def s0(id_, **ix):
    return SA.get((id_, tuple(sorted(ix.items()))), F(0))


def div(a, b):
    return F(a) / b if b else F(0)


def nxt(i):
    return i + 1 if i < len(T) - 1 else i                 # K-03


def mi(ym):
    y, m = str(ym).split('-')
    return int(y) * 12 + int(m) - 1


L3 = 'L3.PRD77.'
# anggota
P3 = mem('p', 'E3'); S3 = mem('s', 'E3'); M3 = mem('m', 'E3'); J3 = mem('j', 'E3'); B3 = mem('b', 'E3'); G3 = mem('g', 'E3')
C3 = mem('c', 'E3')
T5 = mem('t', 'E5'); M5 = mem('m', 'E5'); J5 = mem('j', 'E5'); G5 = mem('g', 'E5'); C5 = mem('c', 'E5'); O5 = mem('o', 'E5')
C = mem('c', 'L1'); K = mem('k', 'L1'); A = mem('a', 'L1'); DEPT = mem('d', 'L1'); SEWA = mem('l', 'L1'); FAS = mem('f', 'L1')
KAP, ENE = 'kapasitas kontrak tersedia', 'energi neto terkirim'
P0, S0, B0, C0, O0 = P3[0], S3[0], B3[0], C[0], O5[0]
BBM, KIMIA = 'bahan bakar utama', 'bahan kimia dan penolong'

TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
SKV, SKH, SKB, SKE, SKU = (g('L1.17.SKEN_VOL'), g('L1.17.SKEN_HARGA'), g('L1.17.SKEN_BAHAN'), g('L1.17.SKEN_ENERGI'),
                           g('L1.17.SKEN_UPAH'))

# ------------------------------------------------------------------ K-07 indeks; K-115 indeks tarif perjanjian
IINF, IUPAH, ITAR, IBBM = {}, {}, {}, {}
a_ = b_ = c_ = d_ = F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t)
    c_ *= 1 + g(L3 + 'ESKALASI_TARIF', t); d_ *= 1 + g(L3 + 'ESKALASI_BAHAN_BAKAR', t)
    IINF[t], IUPAH[t], ITAR[t], IBBM[t] = a_, b_, c_, d_

PB3 = g(L3 + 'PORSI_BERSAMA_E3'); PB5 = g(L3 + 'PORSI_BERSAMA_E5')

# ------------------------------------------------------------------ K-60..K-65 aset tetap, sewa, prepaid
FA = {t: {} for t in T}
for a in A:
    tuj = g('L1.11.TUJUAN', a=a); umur = g('L1.11.UMUR', a=a); sisa = g('L1.11.NILAI_SISA', a=a)
    tgl = g('L1.11.TGL', a=a) or None; siap = g('L1.11.BULAN_SIAP', a=a) or None; lepas = g('L1.11.BULAN_LEPAS', a=a) or None
    harga, akum, adp = s0('L1.11.HARGA', a=a), s0('L1.11.AKUM', a=a), s0('L1.11.ADP', a=a)
    for t in T:
        d = dict(capex=g('L1.11.CAPEX', t, a=a), peny=F(0), laba=F(0), hasil=F(0), lepas_h=F(0), lepas_ak=F(0), ril=F(0))
        adp += d['capex']
        if siap == t:
            d['ril'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga != 0 and start and mi(start) <= mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

LS = {t: {} for t in T}
for l in SEWA:
    mulai, masa, disk = g('L1.12.MULAI_SEWA', l=l), g('L1.12.MASA_SEWA', l=l), g('L1.12.DISKONTO', l=l)
    r = disk / 12
    liab, rou = s0('L1.12.LIAB_SEWA', l=l), s0('L1.12.ROU', l=l)
    for t in T:
        bayar = g('L1.12.BAYAR_SEWA', t, l=l)
        pv = bayar * (1 - (1 + r) ** (-int(masa))) / r * (1 + r) if masa else F(0)
        d = dict(tambah=F(0), bunga=liab * r, bayar=bayar, peny=F(0), tuj=g('L1.12.TUJUAN_SEWA', l=l))
        if t == mulai:
            d['tambah'] = pv
        if mi(mulai) <= mi(t) < mi(mulai) + masa:
            d['peny'] = pv / masa
        liab = liab + d['tambah'] + d['bunga'] - bayar
        rou = rou + d['tambah'] - d['peny']
        d.update(liab=liab, rou=rou, pokok=bayar - d['bunga'])
        LS[t][l] = d

PP = {}
pre = s0('L1.12.PREPAID_SALDO'); MM = g('L1.12.MASA_MANFAAT')
sisa_awal = pre; cicil_awal = div(pre, MM)
for i, t in enumerate(T):
    am_awal = min(sisa_awal, cicil_awal); sisa_awal -= am_awal
    amort = am_awal + sum(g('L1.12.PREPAID_BAYAR', tb) / MM for tb in T[:i + 1] if g('L1.12.PREPAID_BAYAR', tb) and mi(t) - mi(tb) < MM)
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']


def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == tuj) + sum(LS[t][l]['peny'] for l in SEWA if LS[t][l]['tuj'] == tuj)


# ------------------------------------------------------------------ K-50..K-58 SDM (upah harian nol: semua BULANAN, tanpa shift)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU)
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        prog = {}
        for p_, tid, bid in [('kes', 'TARIF_KES', 'BATAS_KES'), ('jht', 'TARIF_JHT', 'BATAS_JHT'), ('jkk', 'TARIF_JKK', 'BATAS_JKK'),
                             ('jkm', 'TARIF_JKM', 'BATAS_JKM'), ('jp', 'TARIF_JP', 'BATAS_JP')]:
            bt = g('L1.9.' + bid)
            prog[p_] = hc * (min(dasar, bt) if bt else dasar) * g('L1.9.' + tid)
        bpjs = sum(prog.values())
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == g('L1.9.BULAN_THR') else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == g('L1.9.BULAN_BONUS') else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, thr=thr, bon=bon, bpjs=bpjs, tot=gaji + thr + bon + bpjs,
                        ug=gaji * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t],
                        thr_ak=thr_b[k], bon_ak=bon_b[k], thr_bayar=thr_bayar, **prog)

# ------------------------------------------------------------------ E3 kuantitas (K-20..K-23b)
Q3 = {}
for i, t in enumerate(T):
    D = DAYS[t]; hk = D - g('L1.1.HARI_LIBUR', t)
    vol = g(L3 + 'KWH_DIMINTA', t, p=P0, c=C0) * (1 + SKV)              # volume jual = produksi (tanpa stok barang jadi)
    henti = div(sum(g(L3 + 'HARI_HENTI_OVERHAUL', t, t=x) for x in T5), D) + (0 if MUT == 'henti tanpa henti paksa' else g(L3 + 'HENTI_PAKSA_PCT', t, s=S0))
    lini, shift, jshift = g(L3 + 'LINI_UNIT', t, s=S0), g(L3 + 'SHIFT_OPS', t, s=S0), g(L3 + 'JAM_SHIFT_OPS', t, s=S0)
    jt = hk * shift * jshift * lini * (1 - henti)
    rend = 1 - (0 if MUT == 'rendemen tanpa pemakaian sendiri' else g(L3 + 'PEMAKAIAN_SENDIRI_PCT', t, p=P0, s=S0))
    inp = vol / rend
    jm = inp * g(L3 + 'JAM_MESIN_PER_KWH', t, p=P0, s=S0)
    jo = inp * g('L2.E3.JAM_ORANG_UNIT', t, p=P0, s=S0)
    util = div(jm, jt)
    fs = min(F(1), util / g(L3 + 'KAP_NORMAL_PEMBANGKIT', t))
    ik = inp * g('L2.E3.KOEF_IKUTAN', t, p=P0, b=B0, s=S0)
    pakai = {m: inp * (g(L3 + 'HEAT_RATE_BRUTO', t, p=P0) if m == BBM else g(L3 + 'PAKAI_PENOLONG', t, p=P0))
             * (1 + g(L3 + 'SUSUT_OPNAME_PCT', t, m=m)) for m in M3}
    Q3[t] = dict(vol=vol, henti=henti, jt=jt, kap=jt * g(L3 + 'KAP_JAM_UNIT', t, s=S0), rend=rend, inp=inp, jm=jm, jo=jo,
                 util=util, fs=fs, ik=ik, pakai=pakai, hk=hk, hc=g(L3 + 'ORANG_PER_UNIT_SHIFT', t, s=S0) * lini * shift)

# ------------------------------------------------------------------ E5 kuantitas (K-120..K-123)
V5 = {}
for i, t in enumerate(T):
    D = DAYS[t]
    fis = {KAP: g(L3 + 'KAP_KONTRAK_TERBUKTI', t), ENE: g(L3 + 'KAP_NETO_TERPASANG', t)}
    sedia = {x: fis[x] - g(L3 + 'MW_TUTUP_OVERHAUL', t, t=x) for x in T5}
    hj = {x: D - g(L3 + 'HARI_HENTI_OVERHAUL', t, t=x) for x in T5}
    put = {x: g(L3 + 'JAM_PER_HARI', t, t=x) for x in T5}
    kap = {x: sedia[x] * hj[x] * put[x] for x in T5}
    minta = {KAP: g(L3 + 'KAP_KONTRAK_TERBUKTI', t) * D * put[KAP] * (1 + SKV),
             ENE: sum(g(L3 + 'KWH_DIMINTA', t, p=p, c=C0) for p in P3) * (1 + SKV)}
    jual = {x: minta[x] * min(F(1), div(kap[x], minta[x])) for x in T5}
    tagih = {KAP: jual[KAP], ENE: jual[ENE] if MUT == 'ditagih tanpa minimum' else max(jual[ENE], g(L3 + 'TOP_KWH_MINIMUM', t, c=C0))}
    okup_t = {x: div(jual[x], kap[x]) for x in T5}
    okup = div(sum(jual.values()), sum(kap.values()))
    jo = {x: jual[x] * g('L2.E5.JAM_ORANG_UNIT', t, t=x) for x in T5}
    ja = {x: jual[x] * g('L2.E5.JAM_ALAT_UNIT', t, t=x) for x in T5}
    luas = {x: sedia[x] * g('L2.E5.LUAS_UNIT', t, t=x) for x in T5}
    fs = min(F(1), okup / g(L3 + 'UTIL_NORMAL', t))
    V5[t] = dict(sedia=sedia, hj=hj, kap=kap, minta=minta, jual=jual, tagih=tagih, okup_t=okup_t, okup=okup, jo=jo, ja=ja,
                 luas=luas, fs=fs, tolak={x: minta[x] - jual[x] for x in T5})

# ------------------------------------------------------------------ bahan E3 dan E5 (K-24..K-27, K-126)
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = s0('L2.E3.STOK_UNIT', m=m), s0('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = Q3[t]['pakai'][m]
        target = Q3[T[nxt(i)]]['pakai'][m] * g(L3 + 'HARI_STOK_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = g(L3 + 'HARGA_KONTRAK_BAHAN', t, m=m) * (1 + (1 if MUT == 'potongan mutu menaikkan harga' else -1) * g(L3 + 'POTONGAN_MUTU_PCT', t, m=m)) * (1 + SKB)
        brp = beli * h; avg = div(sv + brp, sq + beli); urp = use * avg
        BH3[t][m] = dict(sq=sq, use=use, target=target, beli=beli, h=h, brp=brp, avg=avg, urp=urp, eq=sq + beli - use, ev=sv + brp - urp)
        sq, sv = sq + beli - use, sv + brp - urp
BH5 = {t: {} for t in T}
for m in M5:
    sq, sv = s0('L2.E5.STOK_UNIT', m=m), s0('L2.E5.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use_t = {x: V5[t]['jual'][x] * g('L2.E5.RESEP_UNIT', t, t=x, m=m) for x in T5}
        use = sum(use_t.values())
        use_n = sum(V5[T[nxt(i)]]['jual'][x] * g('L2.E5.RESEP_UNIT', T[nxt(i)], t=x, m=m) for x in T5)
        target = use_n * g('L2.E5.DIO_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = (g('L2.E5.HARGA_LOKAL', t, m=m) + g('L2.E5.HARGA_USD', t, m=m) * g('L1.1.KURS', t)) * (1 + SKB)
        brp = beli * h; avg = div(sv + brp, sq + beli); urp = use * avg
        BH5[t][m] = dict(use_t=use_t, use=use, target=target, beli=beli, brp=brp, avg=avg, urp=urp, eq=sq + beli - use, ev=sv + brp - urp)
        sq, sv = sq + beli - use, sv + brp - urp

# ------------------------------------------------------------------ produk ikutan E3 (K-15, K-23a, K-23b)
IK = {}
st_ik, sv_ik = s0('L2.E3.STOK_IKUTAN_UNIT', b=B0), s0('L2.E3.SALDO_IKUTAN', b=B0)
for i, t in enumerate(T):
    harga = g('L2.E3.HARGA_IKUTAN', t, b=B0) * (1 + SKH); bpct = g('L2.E3.BIAYA_IKUTAN_PCT', t, b=B0)
    nrv = harga * (1 - bpct)
    vol = Q3[t]['ik']; nilai = vol * nrv
    target = Q3[T[nxt(i)]]['ik'] * g('L2.E3.DIO_IKUTAN', t, b=B0) / DAYS[t]
    jual = max(F(0), st_ik + vol - target)
    rata = div(sv_ik + nilai, st_ik + vol)
    hpp = jual * rata
    pd = jual * harga
    IK[t] = dict(nrv=nrv, vol=vol, nilai=nilai, target=target, jual=jual, rata=rata, hpp=hpp, pdpt=pd, beban=pd * bpct,
                 stok=st_ik + vol - jual, saldo=sv_ik + nilai - hpp)
    st_ik, sv_ik = IK[t]['stok'], IK[t]['saldo']

# ------------------------------------------------------------------ E3 biaya (K-28..K-39)
POOL3_DASAR = [None, None, None, F(0), L3 + 'AIR_UTILITAS', L3 + 'PEML_MESIN_KONTRAK', L3 + 'PEML_BANGUNAN',
               L3 + 'KEAMANAN_PEMBANGKIT', L3 + 'PEMANTAUAN_EMISI', L3 + 'ASURANSI_PEMBANGKIT']
BAS3 = ['jo', 'jo', 'jm', 'jm', 'jm', 'jm', 'luas', 'jo', 'vol', 'jm']
CO3 = {}
aset_lain = s0('L2.E3.SALDO_ASET_LAIN'); prov_lain = s0('L2.E3.SALDO_PROVISI_LAIN')
for i, t in enumerate(T):
    q = Q3[t]; I = IINF[t]; D = DAYS[t]
    peny_p = peny_tuj(t, 'PABRIK')
    pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB3, SD[t]['STAF_PABRIK']['tot'] * PB3, peny_p * PB3]
    pool.append(g('L2.E3.POOL_LISTRIK_DASAR', t) * I * (1 + SKE))
    for gi in range(4, 10):
        pool.append(g(POOL3_DASAR[gi], t) * I)
    gerak = {'listrik': g('L2.E3.POOL_LISTRIK_TARIF', t) * q['jm'] * I * (1 + SKE),
             'air': g('L2.E3.POOL_AIR_TARIF', t) * q['jm'] * I, 'mesin': g('L2.E3.POOL_PEML_MESIN_TARIF', t) * q['jm'] * I}
    if MUT == 'pool pemeliharaan mesin memuat bagian bertarif':
        pool[5] += g('L2.E3.POOL_PEML_MESIN_TARIF', t) * q['jm'] * I
    var = [pool[k_] * g('L2.E3.POOL_VAR_PCT', t, g=G3[k_]) for k_ in range(10)]
    tet = [pool[k_] - var[k_] for k_ in range(10)]
    drv = dict(jo=q['jo'], jm=q['jm'], luas=g('L2.E3.LUAS_PRODUK', t, p=P0), vol=q['vol'])
    idle = sum(tt * (1 - q['fs']) for tt in tet)
    alok = []
    for k_ in range(10):
        if drv[BAS3[k_]]:
            alok.append(var[k_] + tet[k_] * q['fs'])
        else:
            alok.append(F(0)); idle += var[k_] + tet[k_] * q['fs']
    gerak_tot = sum(gerak.values())
    ovh = sum(alok) + gerak_tot
    ovh_var = sum(var[k_] for k_ in range(10) if drv[BAS3[k_]]) + gerak_tot
    energi = q['inp'] * g('L2.E3.ENERGI_UNIT', t, p=P0, s=S0, j=J3[0]) * g('L2.E3.HARGA_ENERGI', t, j=J3[0]) * I * (1 + SKE)
    upah = SD[t]['LANGSUNG']['tot'] * (1 if MUT == 'upah langsung pembangkit tanpa porsi bersama' else PB3)
    bahan = {m: BH3[t][m]['use'] * BH3[t][m]['avg'] for m in M3}
    kredit = IK[t]['vol'] * IK[t]['nrv']
    konv = upah + (0 if MUT == 'biaya konversi pembangkit tanpa energi proses' else energi) + ovh     # K-34 biaya konversi
    bprod = sum(bahan.values()) + konv - kredit
    hpp = bprod                                               # tanpa WIP dan stok barang jadi
    hpp_unit = div(bprod, q['vol'])
    hpp_var = sum(bahan.values()) + energi + ovh_var - kredit
    # take-or-pay bahan bakar (K-38), komponen utama (K-36a), provisi pembongkaran (K-36b)
    top = max(F(0), g(L3 + 'MIN_BELI_BAHAN_BAKAR', t) - (BH3[t][BBM]['use'] if MUT == 'ambil-atau-bayar atas pemakaian' else BH3[t][BBM]['beli'])) * BH3[t][BBM]['h']
    utang_top = top * g(L3 + 'HARI_BAYAR_TOP', t) / D
    capex_k = g(L3 + 'KOMPONEN_UTAMA_DIGANTI', t)
    depl = div(aset_lain, g(L3 + 'SISA_UMUR_KOMPONEN', t) - (1 if MUT == 'sisa umur komponen tidak termasuk bulan berjalan' else 0)) + (0 if MUT == 'deplesi tanpa penghapusan komponen' else g(L3 + 'PENGHAPUSAN_KOMPONEN', t))
    aset_lain = aset_lain + capex_k - depl
    sbu = g(L3 + 'SISA_BULAN_UMUR_PEMBANGKIT', t)
    prov_beban = div(max(F(0), g(L3 + 'ESTIMASI_BONGKAR_NK', t) - (0 if MUT == 'provisi bongkar atas estimasi penuh' else prov_lain)), sbu)
    akresi = prov_lain * g(L3 + 'DISKONTO_BONGKAR', t) / (1 if MUT == 'akresi bongkar tahunan' else 12)
    bayar_b = g(L3 + 'BONGKAR_DIBAYAR', t)
    prov_lain = prov_lain + prov_beban + akresi - bayar_b
    pool_tunai = sum(pool[3:]) + gerak_tot - (g('L2.E3.POOL_PEML_MESIN_TARIF', t) * q['jm'] * I if MUT == 'pool pemeliharaan mesin memuat bagian bertarif' else 0)
    CO3[t] = dict(pool=pool, var=var, tet=tet, alok=alok, idle=idle, gerak=gerak, gerak_tot=gerak_tot, ovh=ovh, ovh_var=ovh_var,
                  energi=energi, upah=upah, bahan=bahan, kredit=kredit, konv=konv, bprod=bprod, hpp=hpp, hpp_unit=hpp_unit, hpp_var=hpp_var,
                  top=top, utang_top=utang_top, capex_k=capex_k, depl=depl, aset_lain=aset_lain, prov_beban=prov_beban,
                  akresi=akresi, bayar_b=bayar_b, prov_lain=prov_lain, pool_tunai=pool_tunai, ovh_tunai=pool_tunai + energi,
                  if_hpp=hpp + idle + IK[t]['hpp'] + depl + prov_beban + top,
                  beli=sum(BH3[t][m]['brp'] for m in M3), pers=sum(BH3[t][m]['ev'] for m in M3) + IK[t]['saldo'],
                  liab=prov_lain + utang_top, bersama=PB3 * (SD[t]['LANGSUNG']['tot'] + SD[t]['TIDAK_LANGSUNG']['tot']
                                                             + SD[t]['STAF_PABRIK']['tot'] + peny_p))

# ------------------------------------------------------------------ E5 biaya (K-126..K-137)
POOL5_DASAR = ['L2.E5.POOL_LISTRIK_DASAR', 'L2.E5.POOL_AIR_DASAR', 'L2.E5.POOL_PEML_ALAT_DASAR', 'L2.E5.POOL_PEML_BANG_DASAR',
               'L2.E5.POOL_KEBERSIHAN_DASAR', 'L2.E5.POOL_MUTU_DASAR', 'L2.E5.POOL_ASURANSI_DASAR']
BAS5 = ['jo', 'jo', 'ja', 'ja', 'vol', 'ja', 'luas', 'luas', 'vol', 'ja']
CO5 = {}
for t in T:
    v = V5[t]; I = IINF[t]
    pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB5, SD[t]['STAF_PABRIK']['tot'] * PB5, peny_tuj(t, 'PABRIK') * PB5]
    pool.append(g(POOL5_DASAR[0], t) * I * (1 + SKE))
    for pid in POOL5_DASAR[1:]:
        pool.append(g(pid, t) * I)
    ja_tot, vol_tot, jo_tot = sum(v['ja'].values()), sum(v['jual'].values()), sum(v['jo'].values())
    gerak = {'listrik': g('L2.E5.POOL_LISTRIK_TARIF', t) * ja_tot * I * (1 + SKE), 'air': g('L2.E5.POOL_AIR_TARIF', t) * vol_tot * I,
             'alat': g('L2.E5.POOL_PEML_ALAT_TARIF', t) * ja_tot * I}
    gerak_t = {x: div((gerak['listrik'] + gerak['alat']) * v['ja'][x], ja_tot) + div(gerak['air'] * v['jual'][x], vol_tot) for x in T5}
    var = [pool[k_] * g('L2.E5.POOL_VAR_PCT', t, g=G5[k_]) for k_ in range(10)]
    tet = [pool[k_] - var[k_] for k_ in range(10)]
    drv = {x: dict(jo=v['jo'][x], ja=v['ja'][x], vol=v['jual'][x], luas=v['luas'][x]) for x in T5}
    idle = sum(tt * (1 - v['fs']) for tt in tet)
    alok = {x: [] for x in T5}
    for k_ in range(10):
        sd = sum(drv[x][BAS5[k_]] for x in T5)
        for x in T5:
            alok[x].append(div((var[k_] + tet[k_] * v['fs']) * drv[x][BAS5[k_]], sd))
        if not sd:
            idle += var[k_] + tet[k_] * v['fs']
    ovh_t = {x: sum(alok[x]) + gerak_t[x] for x in T5}
    upah_t = {x: SD[t]['LANGSUNG']['tot'] * PB5 * v['jo'][x] / jo_tot for x in T5}
    en_t = {x: v['jual'][x] * sum(g('L2.E5.ENERGI_UNIT', t, t=x, j=j) * g('L2.E5.HARGA_ENERGI', t, j=j) for j in J5) * I * (1 + SKE) for x in T5}
    bahan_t = {x: sum((v['tagih'][x] * g('L2.E5.RESEP_UNIT', t, t=x, m=m) if MUT == 'bahan baca meter menurut satuan ditagih' else BH5[t][m]['use_t'][x])
                      * BH5[t][m]['avg'] for m in M5) for x in T5}
    hpp_t = {x: bahan_t[x] + upah_t[x] + en_t[x] + ovh_t[x] for x in T5}
    pool_tunai = sum(pool[3:]) + sum(gerak.values())
    CO5[t] = dict(pool=pool, var=var, tet=tet, alok=alok, idle=idle, gerak=gerak, gerak_t=gerak_t, ovh_t=ovh_t, upah_t=upah_t,
                  en_t=en_t, bahan_t=bahan_t, hpp_t=hpp_t, pool_tunai=pool_tunai, ovh_tunai=pool_tunai + sum(en_t.values()),
                  beli=sum(BH5[t][m]['brp'] for m in M5), pers=sum(BH5[t][m]['ev'] for m in M5))

# ------------------------------------------------------------------ E5 pendapatan (K-110..K-119)
RV5 = {}
for t in T:
    v = V5[t]; D = DAYS[t]
    tarif = {KAP: g(L3 + 'TARIF_KAPASITAS_DASAR', t, c=C0) * ITAR[t] * (1 - (0 if MUT == 'tarif kapasitas tanpa porsi dijamin' else g(L3 + 'PORSI_JAMINAN', t, o=O0))),
             ENE: g(L3 + 'TARIF_ENERGI_DASAR', t, c=C0) * ((1 - g(L3 + 'PORSI_BAHAN_BAKAR_TARIF', t)) * ITAR[t]
                                                         + g(L3 + 'PORSI_BAHAN_BAKAR_TARIF', t) * (ITAR[t] if MUT == 'indeks energi tanpa indeks bahan bakar' else IBBM[t]))}
    tarif = {x: tarif[x] * (1 + SKH) for x in T5}
    kotor = {x: v['tagih'][x] * tarif[x] for x in T5}
    dis = {KAP: kotor[KAP] * g(L3 + 'DENDA_KETERSEDIAAN_PCT', t, c=C0), ENE: F(0)}
    kla = {x: (kotor[x] - dis[x]) * g(L3 + 'SENGKETA_PCT', t, t=x, c=C0) for x in T5}
    neto = {x: kotor[x] - dis[x] - kla[x] for x in T5}
    neto_c = sum(neto.values())
    RV5[t] = dict(tarif=tarif, kotor=kotor, dis=dis, kla=kla, neto=neto, neto_c=neto_c,
                  ak=neto_c * g(L3 + 'HARI_BELUM_BERNOTA', t, c=C0) / D,
                  top_kom=div(kotor[ENE] * (v['tagih'][ENE] - v['jual'][ENE]), v['tagih'][ENE]))

# ------------------------------------------------------------------ konsesi, loop bulanan dengan lapis umum
R = {}
hak, piutk = s0('L2.E5.SALDO_HAK', o=O0), s0('L2.E5.SALDO_PIUT_KONS', o=O0)
ukontr_lalu = s0('L2.E5.UTANG_KONTRAKTOR', o=O0)
JENIS = {f: g('L1.12.JENIS', f=f) for f in FAS}
FKI = [f for f in FAS if JENIS[f] == 'BERJANGKA']; FRK = [f for f in FAS if JENIS[f] == 'REVOLVER']
st = dict(kas=s0('L1.15.KAS'), ckpn=s0('L1.14.CKPN_SALDO', c=C0), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
          pinj={f: s0('L1.12.PINJAMAN', f=f) for f in FAS}, sl=s0('L1.13.SALDO_LABA'), modal=s0('L1.13.MODAL'),
          imb=s0('L1.9.LIAB_IMBALAN'), prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=s0('L1.13.AKUM_OCI'),
          kdb=s0('L1.12.KAS_DIBATASI_LAIN'), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
mka0 = (s0('L1.14.PIUTANG', c=C0) - s0('L1.14.CKPN_SALDO', c=C0) + sum(s0('L2.E3.SALDO_BAHAN', m=m) for m in M3)
        + s0('L2.E3.SALDO_IKUTAN', b=B0) + sum(s0('L2.E5.SALDO_BAHAN', m=m) for m in M5) + s0('L2.E5.ASET_KONTRAK', c=C0)
        + s0('L2.E5.SALDO_PIUT_KONS', o=O0) + s0('L1.12.PREPAID_SALDO'))
mkl0 = (s0('L1.14.UTANG_BAHAN') + s0('L1.14.UTANG_LAIN') + s0('L1.12.AKRUAL') + sum(s0('L1.9.UTANG_THR', k=k) + s0('L1.9.UTANG_GAJI', k=k)
        + s0('L1.9.UTANG_BPJS', k=k) + s0('L1.9.UTANG_BONUS', k=k) for k in K) + s0('L1.9.LIAB_IMBALAN') + s0('L1.13.UTANG_PPH')
        + s0('L1.13.SALDO_PPN') + s0('L1.12.PROVISI') + s0('L2.E3.SALDO_PROVISI_LAIN') + s0('L2.E3.SALDO_UTANG_ROYALTI')
        + s0('L2.E5.UTANG_KONTRAKTOR', o=O0))
prev = dict(mka=mka0, mkl=mkl0)
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; v = V5[t]; rv = RV5[t]; c3 = CO3[t]; c5 = CO5[t]
    bunga = {f: st['pinj'][f] * g('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
    bunga_tot = sum(bunga.values())
    # K-140..K-146 perjanjian (konsesi CAMPURAN)
    bk = g(L3 + 'BIAYA_KONSTRUKSI_EPC', t, o=O0); pkons = bk * (1 + g(L3 + 'MARGIN_KONSTRUKSI', t, o=O0))
    pj = g(L3 + 'PORSI_JAMINAN', t, o=O0)
    tagihan = bk * (1 + TPPN * PMASUK)                        # K-141: paling besar saldo awal + tagihan bulan itu termasuk PPN
    ukontr = min((0 if MUT == 'batas utang kontraktor tanpa saldo awal' else ukontr_lalu) + tagihan,
                 (bk if MUT == 'utang kontraktor tanpa PPN' else tagihan) * g(L3 + 'HARI_UTANG_KONTRAKTOR', t) / D)
    ukontr_lalu = ukontr
    bkap = min(hak * g(L3 + 'TARIF_BUNGA_KAPITAL', t, o=O0) / (1 if MUT == 'bunga kapital tarif tahunan' else 12), bunga_tot)
    tambah_hak = pkons * (1 - pj) + (0 if MUT == 'hak tanpa bunga kapital' else bkap)
    lalin = (v['jual'][ENE] if MUT == 'lalu lintas hanya kWh' else sum(v['jual'].values())) * g(L3 + 'PORSI_ENERGI_PERJANJIAN', t, o=O0)
    sb, sl_ = g(L3 + 'SISA_BULAN_PERJANJIAN', t, o=O0), g(L3 + 'SISA_ENERGI_PROYEKSI', t, o=O0)
    amort = (hak + (0 if MUT == 'amortisasi tanpa penambahan bulan itu' else tambah_hak)) * (g(L3 + 'PORSI_GARIS_LURUS_HAK', t, o=O0) * div(1, sb)
                                  + (1 - g(L3 + 'PORSI_GARIS_LURUS_HAK', t, o=O0)) * min(F(1), div(lalin, sl_)))
    hak = hak + tambah_hak - amort
    bef = piutk * g(L3 + 'SUKU_BUNGA_IMPLISIT', t, o=O0) / 12
    terima = pj * g(L3 + 'TARIF_KAPASITAS_DASAR', t, c=C0) * ITAR[t] * (v['minta'][KAP] if MUT == 'penerimaan dijamin atas permintaan' else v['tagih'][KAP])
    tambah_piut = (bk if MUT == 'aset keuangan tanpa margin' else pkons) * pj
    piutk = piutk + tambah_piut + bef - terima
    KS = dict(bk=bk, pkons=pkons, ukontr=ukontr, bkap=bkap, tambah_hak=tambah_hak, lalin=lalin, amort=amort, hak=hak, bef=bef,
              terima=terima, tambah_piut=tambah_piut, piutk=piutk, ecl=g(L3 + 'ECL_PCT', t) * piutk)
    e5_hpp = sum(c5['hpp_t'].values()) + c5['idle'] + bk + amort
    # ---------------- lapis umum
    pend_c = rv['neto_c'] + (0 if MUT == 'pendapatan tanpa konstruksi' else pkons)
    samp = IK[t]['pdpt']
    pend = pend_c + samp
    hpp = c3['if_hpp'] + e5_hpp
    dasar_tag = rv['neto_c']
    pk = g('L1.13.PORSI_KENA_PPN', t, c=C0)
    piut = dasar_tag * (1 + pk * TPPN) * g('L1.14.DSO', t, c=C0) / D
    ckpn = piut * g('L1.14.CKPN_PCT', t, c=C0)
    bck = ckpn - st['ckpn']
    bj_engine = IK[t]['beban']
    bj = SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bj_engine
    ga = {gid: sum(g('L1.10.' + gid + '_DASAR', t, d=dd) for dd in DEPT) * I for gid in GA_ID}
    ga_tot = sum(ga.values())
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + imbal + PP[t]['amort'] + bersama
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban, prov_pakai = g('L1.12.PROVISI_BEBAN', t), g('L1.12.PROVISI_PAKAI', t)
    lain = laba_lepas + g('L1.15.LAIN_LAIN', t) - prov_beban + bef
    ebit = pend - hpp - bj - bu + lain
    peny_tot = sum(FA[t][a]['peny'] for a in A) + sum(LS[t][l]['peny'] for l in SEWA) + c3['depl'] + amort
    bunga_sewa = sum(LS[t][l]['bunga'] for l in SEWA)
    keu = bunga_tot + bunga_sewa + c3['akresi'] - bkap - g('L1.15.PDPT_BUNGA', t)
    lsp = ebit - keu
    st['lsp_ytd'] += lsp; st['kor_ytd'] += g('L1.13.KOREKSI', t)
    pph_ytd = max(F(0), st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_tangguh = st['dta'] - dta
    lb = lsp - pph - b_tangguh
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN
    ppn_k = (dasar_tag * pk + samp) * TPPN
    beli = c3['beli'] + c5['beli']
    ovh_tunai = c3['ovh_tunai'] + c5['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + bj_engine
    capex = sum(FA[t][a]['capex'] for a in A)
    dasar_engine = c3['capex_k'] + bk
    ppn_m = (beli + dasar_lain + capex + dasar_engine) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = g('L1.13.PPH25', t), g('L1.13.BAYAR_PPH29', t)
    upph = st['pph'] + pph - pph25 - pph29
    # modal kerja
    ub = beli * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - g('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    pers = c3['pers'] + c5['pers']
    aset_ops = rv['ak'] + piutk
    liab_ops = c3['liab'] + ukontr
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = piut - ckpn + pers + aset_ops + PP[t]['akhir']
    mkl = ub + ul + akr + thr + ug + ubp + bon + imb + upph + ppn + prov + liab_ops
    # arus kas
    kdb = g('L1.12.KAS_DIBATASI_LAIN', t)
    op = lb + peny_tot + b_tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) + oci
    hasil = sum(FA[t][a]['hasil'] for a in A)
    capex_lain = c3['capex_k'] + tambah_hak
    inv = hasil - capex - capex_lain - (kdb - st['kdb'])
    angs = sum(g('L1.12.ANGSURAN', t, f=f) for f in FKI); cair = sum(g('L1.12.CAIR', t, f=f) for f in FKI)
    pokok_sewa = sum(LS[t][l]['pokok'] for l in SEWA)
    setor_modal, dividen = g('L1.13.SETOR_MODAL', t), g('L1.13.DIVIDEN', t)
    fin0 = cair - angs - pokok_sewa + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    rk0 = sum(st['pinj'][f] for f in FRK)
    plafon = sum(g('L1.12.PLAFON', t, f=f) for f in FRK)
    rv_ = min(max(g('L1.12.KAS_MIN', t) - kas_pre, -rk0), plafon - rk0)
    fin = fin0 + rv_; kas = kas_pre + rv_
    pinj = {f: st['pinj'][f] + g('L1.12.CAIR', t, f=f) - g('L1.12.ANGSURAN', t, f=f) + (rv_ if f in FRK else 0) for f in FAS}
    sl = st['sl'] + lb - dividen
    modal = st['modal'] + setor_modal
    nbv = sum(FA[t][a]['h'] - FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    rou = sum(LS[t][l]['rou'] for l in SEWA); liab_sewa = sum(LS[t][l]['liab'] for l in SEWA)
    aset_tetap_lain = c3['aset_lain'] + hak
    aset = kas + mka + nbv + adp + rou + aset_tetap_lain + dta + kdb
    liab = mkl + sum(pinj.values()) + liab_sewa
    ek = modal + sl + st['oci'] + oci
    R[t] = dict(KS=KS, e5_hpp=e5_hpp, pend=pend, hpp=hpp, bj=bj, bu=bu, lain=lain, ebit=ebit, peny_tot=peny_tot, keu=keu, lsp=lsp,
                pph_ytd=pph_ytd, pph=pph, b_tangguh=b_tangguh, lb=lb, oci=oci, ppn_k=ppn_k, ppn_m=ppn_m, setor=setor, ppn=ppn,
                dasar_lain=dasar_lain, upph=upph, piut=piut, ckpn=ckpn, bck=bck, ub=ub, ul=ul, akr=akr, imb=imb, prov=prov,
                mka=mka, mkl=mkl, op=op, inv=inv, fin0=fin0, fin=fin, rv=rv_, kas=kas, kas_pre=kas_pre, pinj=pinj, sl=sl,
                modal=modal, aset=aset, liab=liab, ek=ek, bunga=bunga, bunga_tot=bunga_tot, bunga_sewa=bunga_sewa, ga=ga,
                ga_tot=ga_tot, bersama=bersama, laba_lepas=laba_lepas, kdb=kdb, nbv=nbv, adp=adp, rou=rou, liab_sewa=liab_sewa,
                aset_ops=aset_ops, liab_ops=liab_ops, capex_lain=capex_lain, pers=pers, dta=dta, akum_oci=st['oci'] + oci,
                prepaid=PP[t]['akhir'], pend_c=pend_c, beli=beli, ovh_tunai=ovh_tunai, samp=samp, bj_engine=bj_engine,
                thr=thr, bon=bon, ug=ug, ubp=ubp, capex=capex, hasil=hasil, dividen=dividen, angs=angs, pokok_sewa=pokok_sewa)
    st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=upph, pinj=pinj, sl=sl, modal=modal, imb=imb, prov=prov, dta=dta,
              oci=st['oci'] + oci, kdb=kdb)
    prev = dict(mka=mka, mkl=mkl)


# ------------------------------------------------------------------ pos laporan dan pos rinci yang dibandingkan
def pos():
    H = {}
    def put(i, ix, t, x): H[(i, ix, t)] = F(x)
    for t in T:
        x = R[t]; c3 = CO3[t]; c5 = CO5[t]; q = Q3[t]; v = V5[t]; rv = RV5[t]; ks = x['KS']
        for nm, val in [('PENDAPATAN', x['pend']), ('HPP', x['hpp']), ('LABA_KOTOR', x['pend'] - x['hpp']), ('BEBAN_JUAL', x['bj']),
                        ('BEBAN_UMUM', x['bu']), ('LAIN', x['lain']), ('EBIT', x['ebit']), ('PENY_TOTAL', x['peny_tot']),
                        ('EBITDA', x['ebit'] + x['peny_tot']), ('KEUANGAN', x['keu']), ('LSP', x['lsp']), ('LABA_BERSIH', x['lb']),
                        ('LABA_KOMPREHENSIF', x['lb'] + x['oci']), ('KAS', x['kas']), ('MK_ASET', x['mka']), ('MK_LIAB', x['mkl']),
                        ('TOTAL_ASET', x['aset']), ('TOTAL_LIAB', x['liab']), ('EKUITAS', x['ek']), ('AK_OPERASI', x['op']),
                        ('AK_INVESTASI', x['inv']), ('AK_PENDANAAN_DASAR', x['fin0']), ('AK_PENDANAAN', x['fin']),
                        ('ARUS_KAS_BERSIH', x['op'] + x['inv'] + x['fin'])]:
            put('L1.15.' + nm, '', t, val)
        for nm, val in [('PPH_YTD', x['pph_ytd']), ('PPH', x['pph']), ('PAJAK_TANGGUHAN', x['b_tangguh']), ('UTANG_PPH', x['upph']),
                        ('PPH_FINAL', 0), ('SALDO_PPH_FINAL', 0), ('PPN_KELUARAN', x['ppn_k']), ('DASAR_BELI_LAIN', x['dasar_lain']),
                        ('PPN_MASUKAN', x['ppn_m']), ('SETOR_PPN', x['setor']), ('SALDO_PPN', x['ppn']), ('OCI_UKUR_ULANG', x['oci']),
                        ('OCI_LINDUNG', 0), ('OCI', x['oci']), ('AKUM_OCI', x['akum_oci']), ('MODAL', x['modal']), ('SALDO_LABA', x['sl'])]:
            put('L1.13.' + nm, '', t, val)
        # ---- pos rinci E3
        put('L2.E3.HENTI_PCT', 's=' + S0, t, q['henti']); put('L2.E3.JAM_TERSEDIA', 's=' + S0, t, q['jt'])
        put('L2.E3.INPUT_UNIT', 'p=' + P0, t, q['inp']); put('L2.E3.JAM_MESIN', 's=' + S0, t, q['jm'])
        put('L2.E3.JAM_ORANG', 's=' + S0, t, q['jo']); put('L2.E3.UTIL_PENENTU', '', t, q['util']); put('L2.E3.FAKTOR_SERAP', '', t, q['fs'])
        put('L2.E3.VOL_PROD', 'p=' + P0, t, q['vol']); put('L2.E3.KAP_BULAN', 's=' + S0, t, q['kap'])
        for m in M3:
            b = BH3[t][m]
            put('L2.E3.PAKAI_M', 'm=' + m, t, b['use']); put('L2.E3.BELI_UNIT', 'm=' + m, t, b['beli']); put('L2.E3.HARGA_BAHAN', 'm=' + m, t, b['h'])
            put('L2.E3.BELI_RP', 'm=' + m, t, b['brp']); put('L2.E3.HARGA_RATA', 'm=' + m, t, b['avg']); put('L2.E3.SALDO_BAHAN', 'm=' + m, t, b['ev'])
            put('L2.E3.STOK_UNIT', 'm=' + m, t, b['eq']); put('L2.E3.BIAYA_BAHAN', f'p={P0}|m={m}', t, c3['bahan'][m])
            put('L2.E3.PAKAI_RP', 'm=' + m, t, b['urp'])
        put('L2.E3.ENERGI', 'p=' + P0, t, c3['energi']); put('L2.E3.UPAH_PRODUK', 'p=' + P0, t, c3['upah'])
        for k_, gg in enumerate(G3):
            put('L2.E3.POOL_NILAI', 'g=' + gg, t, c3['pool'][k_]); put('L2.E3.ALOKASI', f'g={gg}|p={P0}', t, c3['alok'][k_])
            put('L2.E3.POOL_VAR', 'g=' + gg, t, c3['var'][k_]); put('L2.E3.POOL_TETAP', 'g=' + gg, t, c3['tet'][k_])
        put('L2.E3.POOL_GERAK_TOTAL', '', t, c3['gerak_tot']); put('L2.E3.OVH_GERAK', 'p=' + P0, t, c3['gerak_tot'])
        put('L2.E3.POOL_TUNAI', '', t, c3['pool_tunai']); put('L2.E3.IDLE', '', t, c3['idle']); put('L2.E3.OVH_PRODUK', 'p=' + P0, t, c3['ovh'])
        put('L2.E3.KREDIT_IKUTAN', 'p=' + P0, t, c3['kredit']); put('L2.E3.BIAYA_PROD', 'p=' + P0, t, c3['bprod'])
        put('L2.E3.BIAYA_KONVERSI', 'p=' + P0, t, c3['konv'])
        put('L2.E3.HPP_UNIT', 'p=' + P0, t, c3['hpp_unit']); put('L2.E3.HPP', 'p=' + P0, t, c3['hpp'])
        put('L2.E3.VOL_IKUTAN', 'b=' + B0, t, IK[t]['vol']); put('L2.E3.VOL_JUAL_IKUTAN', 'b=' + B0, t, IK[t]['jual'])
        put('L2.E3.PDPT_IKUTAN', 'b=' + B0, t, IK[t]['pdpt']); put('L2.E3.HPP_IKUTAN', 'b=' + B0, t, IK[t]['hpp'])
        put('L2.E3.SALDO_IKUTAN', 'b=' + B0, t, IK[t]['saldo']); put('L2.E3.BEBAN_JUAL_IKUTAN', 'b=' + B0, t, IK[t]['beban'])
        put('L2.E3.BEBAN_ROYALTI', '', t, c3['top']); put('L2.E3.SALDO_UTANG_ROYALTI', '', t, c3['utang_top'])
        put('L2.E3.DEPLESI_ASET_LAIN', '', t, c3['depl']); put('L2.E3.SALDO_ASET_LAIN', '', t, c3['aset_lain'])
        put('L2.E3.BEBAN_PROVISI', '', t, c3['prov_beban']); put('L2.E3.AKRESI_LAIN', '', t, c3['akresi'])
        put('L2.E3.SALDO_PROVISI_LAIN', '', t, c3['prov_lain'])
        put('L2.E3.IF_HPP', '', t, c3['if_hpp']); put('L2.E3.IF_OVH_TUNAI', '', t, c3['ovh_tunai']); put('L2.E3.IF_SDM_DISERAP', '', t, c3['bersama'])
        put('L2.E3.IF_SALDO_PERSEDIAAN', '', t, c3['pers']); put('L2.E3.IF_LIAB_OPS_LAIN', '', t, c3['liab'])
        put('L2.E3.HPP_VAR', 'p=' + P0, t, c3['hpp_var'])
        # ---- pos rinci E5
        for x_ in T5:
            put('L2.E5.KAP_BULAN', 't=' + x_, t, v['kap'][x_]); put('L2.E5.TERJUAL', f't={x_}|c={C0}', t, v['jual'][x_])
            put('L2.E5.TAGIH', f't={x_}|c={C0}', t, v['tagih'][x_]); put('L2.E5.DITOLAK', f't={x_}|c={C0}', t, v['tolak'][x_])
            put('L2.E5.OKUPANSI', 't=' + x_, t, v['okup_t'][x_]); put('L2.E5.PDPT_KOTOR', f't={x_}|c={C0}', t, rv['kotor'][x_])
            put('L2.E5.DISKON', f't={x_}|c={C0}', t, rv['dis'][x_]); put('L2.E5.KLAIM', f't={x_}|c={C0}', t, rv['kla'][x_])
            put('L2.E5.PDPT_NETO', f't={x_}|c={C0}', t, rv['neto'][x_]); put('L2.E5.TARIF', f't={x_}|c={C0}', t, rv['tarif'][x_])
            put('L2.E5.UPAH_T', 't=' + x_, t, c5['upah_t'][x_]); put('L2.E5.ENERGI_T', 't=' + x_, t, c5['en_t'][x_])
            put('L2.E5.OVH_T', 't=' + x_, t, c5['ovh_t'][x_]); put('L2.E5.HPP_T', 't=' + x_, t, c5['hpp_t'][x_])
            put('L2.E5.OVH_GERAK', 't=' + x_, t, c5['gerak_t'][x_]); put('L2.E5.JAM_ORANG_T', 't=' + x_, t, v['jo'][x_])
            put('L2.E5.JAM_MESIN_T', 't=' + x_, t, v['ja'][x_]); put('L2.E5.LUAS_T', 't=' + x_, t, v['luas'][x_])
            for k_, gg in enumerate(G5):
                put('L2.E5.ALOKASI', f'g={gg}|t={x_}', t, c5['alok'][x_][k_])
        for k_, gg in enumerate(G5):
            put('L2.E5.POOL_NILAI', 'g=' + gg, t, c5['pool'][k_]); put('L2.E5.POOL_VAR', 'g=' + gg, t, c5['var'][k_])
        put('L2.E5.OKUPANSI_TOTAL', '', t, v['okup']); put('L2.E5.FAKTOR_SERAP', '', t, v['fs']); put('L2.E5.IDLE', '', t, c5['idle'])
        put('L2.E5.POOL_TUNAI', '', t, c5['pool_tunai']); put('L2.E5.PDPT_NETO_KANAL', 'c=' + C0, t, rv['neto_c'])
        put('L2.E5.ASET_KONTRAK', 'c=' + C0, t, rv['ak'])
        for m in M5:
            b = BH5[t][m]
            put('L2.E5.BELI_RP', 'm=' + m, t, b['brp']); put('L2.E5.SALDO_BAHAN', 'm=' + m, t, b['ev']); put('L2.E5.PAKAI_RP', 'm=' + m, t, b['urp'])
        put('L2.E5.PDPT_KONSTRUKSI', 'o=' + O0, t, ks['pkons']); put('L2.E5.UTANG_KONTRAKTOR', 'o=' + O0, t, ks['ukontr'])
        put('L2.E5.BUNGA_KAPITAL', 'o=' + O0, t, ks['bkap']); put('L2.E5.TAMBAH_HAK', 'o=' + O0, t, ks['tambah_hak'])
        put('L2.E5.LALIN_PERIODE', 'o=' + O0, t, ks['lalin']); put('L2.E5.AMORT_HAK', 'o=' + O0, t, ks['amort'])
        put('L2.E5.SALDO_HAK', 'o=' + O0, t, ks['hak']); put('L2.E5.TAMBAH_PIUT', 'o=' + O0, t, ks['tambah_piut'])
        put('L2.E5.BUNGA_EFEKTIF', 'o=' + O0, t, ks['bef']); put('L2.E5.TERIMA_KETERSEDIAAN', 'o=' + O0, t, ks['terima'])
        put('L2.E5.SALDO_PIUT_KONS', 'o=' + O0, t, ks['piutk']); put('L2.E5.IF_HPP', '', t, x['e5_hpp'])
        put('L2.E5.IF_OVH_TUNAI', '', t, c5['ovh_tunai']); put('L2.E5.IF_PDPT_NETO', 'c=' + C0, t, x['pend_c'])
        put('L2.E5.IF_ASET_OPS_LAIN', '', t, x['aset_ops']); put('L2.E5.IF_CAPEX_LAIN', '', t, ks['tambah_hak'])
        put('L3.PRD77.TOP_BAHAN_BAKAR', '', t, c3['top']); put('L3.PRD77.F_TOP_PEMBELI', '', t, rv['top_kom'])
        put('L3.PRD77.F_KERUGIAN_KREDIT', '', t, ks['ecl']); put('L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN', 'o=' + O0, t, ks['terima'])
        put('L3.PRD77.TARIF_ENERGI_EFEKTIF', 'c=' + C0, t, rv['tarif'][ENE]); put('L3.PRD77.TARIF_KAPASITAS_EFEKTIF', 'c=' + C0, t, rv['tarif'][KAP])
        put('L3.PRD77.DEPLESI_KOMPONEN', '', t, c3['depl']); put('L3.PRD77.PROVISI_BONGKAR_BULAN', '', t, c3['prov_beban'])
        put('L3.PRD77.AKRESI_BONGKAR_BULAN', '', t, c3['akresi']); put('L3.PRD77.HENTI_TOTAL_PCT', 's=' + S0, t, q['henti'])
        put('L3.PRD77.IDX_ENERGI', '', t, (1 - g(L3 + 'PORSI_BAHAN_BAKAR_TARIF', t)) * ITAR[t] + g(L3 + 'PORSI_BAHAN_BAKAR_TARIF', t) * IBBM[t])
        # ---- antarmuka
        put('L2.IF.PDPT_NETO', 'c=' + C0, t, x['pend_c']); put('L2.IF.HPP', '', t, x['hpp']); put('L2.IF.OVH_TUNAI', '', t, x['ovh_tunai'])
        put('L2.IF.BELI', '', t, x['beli']); put('L2.IF.SALDO_PERSEDIAAN', '', t, x['pers']); put('L2.IF.ASET_OPS_LAIN', '', t, x['aset_ops'])
        put('L2.IF.LIAB_OPS_LAIN', '', t, x['liab_ops']); put('L2.IF.PL_LAIN', '', t, ks['bef']); put('L2.IF.CAPEX_LAIN', '', t, x['capex_lain'])
        put('L2.IF.PENY_LAIN', '', t, c3['depl'] + ks['amort']); put('L2.IF.BEBAN_KEUANGAN', '', t, c3['akresi'])
        put('L2.IF.BUNGA_DIKAPITALISASI', '', t, ks['bkap']); put('L2.IF.ASET_TETAP_LAIN', '', t, c3['aset_lain'] + ks['hak'])
        put('L2.IF.DASAR_PPN_MASUKAN', '', t, c3['capex_k'] + ks['bk']); put('L2.IF.SDM_DISERAP', '', t, c3['bersama'] + PB5 / PB3 * c3['bersama'])
        put('L2.IF.PDPT_SAMPINGAN', '', t, x['samp']); put('L2.IF.BEBAN_JUAL_ENGINE', '', t, x['bj_engine'])
        put('L2.IF.DASAR_PIUTANG', 'c=' + C0, t, rv['neto_c']); put('L2.IF.DASAR_PPN', 'c=' + C0, t, rv['neto_c'])
        put('L1.14.PIUTANG', 'c=' + C0, t, x['piut']); put('L1.14.CKPN_BEBAN', '', t, x['bck']); put('L1.14.UTANG_BAHAN', '', t, x['ub'])
        put('L1.14.UTANG_LAIN', '', t, x['ul']); put('L1.12.AKRUAL', '', t, x['akr']); put('L1.12.REVOLVER', 'f=rekening koran', t, x['rv'])
        put('L1.12.KAS_SEBELUM_REVOLVER', '', t, x['kas_pre'])
        for f in FAS:
            put('L1.12.BUNGA', 'f=' + f, t, x['bunga'][f]); put('L1.12.PINJAMAN', 'f=' + f, t, x['pinj'][f])
        for k in K:
            put('L1.9.BIAYA_SDM', 'k=' + k, t, SD[t][k]['tot'])
        put('L1.12.PREPAID_AMORT', '', t, PP[t]['amort']); put('L1.12.PREPAID_SALDO', '', t, PP[t]['akhir'])
        for l in SEWA:
            put('L1.12.LIAB_SEWA', 'l=' + l, t, LS[t][l]['liab']); put('L1.12.ROU', 'l=' + l, t, LS[t][l]['rou'])
            put('L1.12.BUNGA_SEWA', 'l=' + l, t, LS[t][l]['bunga']); put('L1.12.PENY_ROU', 'l=' + l, t, LS[t][l]['peny'])
        for a in A:
            put('L1.11.PENY', 'a=' + a, t, FA[t][a]['peny']); put('L1.11.LABA_JUAL', 'a=' + a, t, FA[t][a]['laba'])
    return H


# ------------------------------------------------------------------ akun TB (tanda TB: debit positif); arus laba rugi kumulatif sejak Januari
def akun():
    TB = {}
    cum = {}
    def ar(a, t, x):
        cum[a] = cum.get(a, F(0)) + F(x)
    for t in T:
        x = R[t]; c3 = CO3[t]; c5 = CO5[t]; rv = RV5[t]; ks = x['KS']
        # arus laba rugi dan akun neraca tanpa baris saldo
        ar('GAJI_POKOK', t, sum(SD[t][k]['gaji'] for k in K)); ar('THR', t, sum(SD[t][k]['thr'] for k in K))
        ar('BONUS', t, sum(SD[t][k]['bon'] for k in K))
        for a_k, p_ in [('BPJS_KES', 'kes'), ('BPJS_JHT', 'jht'), ('BPJS_JKK', 'jkk'), ('BPJS_JKM', 'jkm'), ('BPJS_JP', 'jp')]:
            ar(a_k, t, sum(SD[t][k][p_] for k in K))
        ar('IMBALAN', t, g('L1.9.IMBALAN_KERJA', t))
        for gid, v_ in x['ga'].items():
            ar('GA_' + gid, t, v_)
        ar('JASA_MANAJEMEN', t, x['bersama']); ar('PENY', t, sum(FA[t][a]['peny'] for a in A))
        ar('PENY_ROU', t, sum(LS[t][l]['peny'] for l in SEWA)); ar('BUNGA_SEWA', t, x['bunga_sewa']); ar('BUNGA_BANK', t, x['bunga_tot'])
        ar('AMORT_PREPAID', t, PP[t]['amort']); ar('PROVISI_BEBAN', t, g('L1.12.PROVISI_BEBAN', t)); ar('PAJAK_KINI', t, x['pph'])
        ar('PAJAK_TANGGUHAN', t, x['b_tangguh']); ar('CKPN_BEBAN', t, x['bck']); ar('LAIN_LAIN', t, -g('L1.15.LAIN_LAIN', t))
        ar('PDPT_BUNGA', t, -g('L1.15.PDPT_BUNGA', t)); ar('LABA_JUAL_ASET', t, -x['laba_lepas'])
        ar('PENJUALAN', t, -sum(rv['kotor'].values())); ar('POTONGAN', t, sum(rv['dis'].values())); ar('KLAIM', t, sum(rv['kla'].values()))
        ar('JUAL_KHUSUS', t, IK[t]['beban']); ar('PDPT_SAMPINGAN', t, -IK[t]['pdpt']); ar('HPP_IKUTAN', t, IK[t]['hpp'])
        ar('OVH_LISTRIK', t, c3['pool'][3] + c3['gerak']['listrik']); ar('OVH_AIR', t, c3['pool'][4] + c3['gerak']['air'])
        ar('OVH_PEML_MESIN', t, c3['pool'][5] + c3['gerak']['mesin']); ar('OVH_PEML_BANG', t, c3['pool'][6])
        ar('OVH_RT_PABRIK', t, c3['pool'][7]); ar('OVH_MUTU', t, c3['pool'][8]); ar('OVH_ASURANSI_PABRIK', t, c3['pool'][9])
        ar('IDLE', t, c3['idle'] + c5['idle']); ar('ENERGI', t, c3['energi'] + sum(c5['en_t'].values())); ar('HPP', t, c3['hpp'] + sum(c5['bahan_t'].values()))
        ar('BIAYA_DISERAP', t, -c3['konv']); ar('KAPITALISASI_BUNGA', t, -ks['bkap'])
        ar('K3_DEPLESI', t, c3['depl']); ar('K3_BEBAN_PROVISI', t, c3['prov_beban']); ar('K3_AKRESI', t, c3['akresi'])
        ar('K3_ROYALTI', t, c3['top'])
        ar('K5_OPS_LISTRIK', t, c5['pool'][3] + c5['gerak']['listrik']); ar('K5_OPS_AIR', t, c5['pool'][4] + c5['gerak']['air'])
        ar('K5_OPS_PEML_ALAT', t, c5['pool'][5] + c5['gerak']['alat']); ar('K5_OPS_PEML_BANG', t, c5['pool'][6])
        ar('K5_OPS_KEBERSIHAN', t, c5['pool'][7]); ar('K5_OPS_MUTU', t, c5['pool'][8]); ar('K5_OPS_ASURANSI', t, c5['pool'][9])
        ar('K17_BEBAN_KONSTRUKSI', t, ks['bk']); ar('K17_PDPT_KONSTRUKSI', t, -ks['pkons']); ar('K17_BEBAN_AMORT_HAK', t, ks['amort'])
        ar('K17_PDPT_BUNGA_EFEKTIF', t, -ks['bef'])
        ar('PPN_MASUK', t, x['ppn_m']); ar('PPH25', t, g('L1.13.PPH25', t))
        d = {a_: TB_AWAL.get(a_, F(0)) + v_ for a_, v_ in cum.items()}
        # akun neraca dari saldo (aset +, liabilitas dan ekuitas −)
        d.update(KAS=x['kas'], PIUTANG=x['piut'], CKPN=-x['ckpn'], PERS_BAHAN=sum(BH3[t][m]['ev'] for m in M3) + c5['pers'],
                 PERS_IKUTAN=IK[t]['saldo'], K3_ASET_ENGINE=c3['aset_lain'], K3_PROVISI_ENGINE=-c3['prov_lain'],
                 K3_UTANG_ROYALTI=-c3['utang_top'], K5_ASET_KONTRAK=rv['ak'], K17_HAK_KONSESI=ks['hak'],
                 K17_PIUT_KONSESI=ks['piutk'], K17_UTANG_KONTRAKTOR=-ks['ukontr'],
                 ASET_TETAP=sum(FA[t][a]['h'] for a in A), AKUM=-sum(FA[t][a]['ak'] for a in A), ADP=x['adp'],
                 UTANG_BANK=-sum(x['pinj'].values()), KAS_DIBATASI_LAIN=x['kdb'], PREPAID=x['prepaid'], AKRUAL=-x['akr'],
                 PROVISI=-x['prov'], UTANG_USAHA=-x['ub'], UTANG_LAIN=-x['ul'], UTANG_GAJI=-x['ug'], UTANG_BPJS=-x['ubp'],
                 UTANG_THR=-x['thr'], UTANG_BONUS=-x['bon'], LIAB_IMBALAN=-x['imb'],
                 UTANG_PPN=-(x['ppn'] + cum['PPN_MASUK']), UTANG_PPH=-(x['upph'] + cum['PPH25']),
                 ASET_PAJAK_TANGGUHAN=x['dta'], MODAL=-x['modal'], SALDO_LABA=-x['sl'], AKUM_OCI=-x['akum_oci'],
                 ROU=x['rou'], LIAB_SEWA=-x['liab_sewa'])
        for a_, v_ in d.items():
            TB[(a_, t)] = v_
    return TB


def mesin():
    H = {}
    for r in rd(HAS + '/hasil.csv'):
        ix = '|'.join(sorted(r['indeks'].split('|'))) if r['indeks'] else ''
        H[(r['id'], ix, r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in rd(HAS + '/tb_akhir.csv')}
    return H, TBm


def banding(verbose=True):
    H, TBm = mesin()
    pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
    P = pos(); TBh = akun()
    hasil = {'laporan': [0, 0], 'rinci': [0, 0], 'akun': [0, 0]}
    import os
    rinci = {r['id'] for r in rd(OUT + '/POS-RINCI.csv')} if os.path.exists(OUT + '/POS-RINCI.csv') else set()
    beda = []
    for (i, ix, t), xv in sorted(P.items()):
        m = H.get((i, '|'.join(sorted(ix.split('|'))) if ix else '', t))
        if m is None:
            beda.append(('TIDAK ADA', i, ix, t)); continue
        kel = 'laporan' if (i in pl and not ix) else 'rinci'
        try:
            mv = F(m)
        except ValueError:
            beda.append(('BUKAN ANGKA', i, ix, t, m)); continue
        ok = abs(mv - xv) <= max(F(1, 100), abs(mv) * F(1, 10 ** 12))
        hasil[kel][0] += ok; hasil[kel][1] += 1
        if not ok:
            beda.append(('BEDA', i, ix, t, float(xv), float(mv)))
    for i in pl:   # pos laporan yang belum dihitung
        for t in T:
            if (i, '', t) not in P:
                beda.append(('POS LAPORAN TIDAK DIHITUNG', i, t))
    for i in rinci:
        if not any(k[0] == i for k in P):
            beda.append(('POS RINCI TIDAK DIHITUNG', i))
    for (a_, t), m in sorted(TBm.items()):
        xv = TBh.get((a_, t), F(0))
        ok = abs(F(m) - xv) <= max(F(1, 100), abs(F(m)) * F(1, 10 ** 12))
        hasil['akun'][0] += ok; hasil['akun'][1] += 1
        if not ok:
            beda.append(('BEDA AKUN', a_, t, float(xv), float(m)))
    if verbose:
        for b in beda:
            print(*b)
        print('pos laporan cocok', hasil['laporan'], '| pos rinci/antara cocok', hasil['rinci'], '| akun TB cocok', hasil['akun'])
    return hasil, beda


def kontrol():
    """O.2: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE. Dihitung dari hitung tangan dan dari TB mesin."""
    jen = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    for nm, TBx in (('tangan', akun()), ('mesin', {k: F(x) for k, x in mesin()[1].items()})):
        lk = F(0)
        for t in T:
            lk += R[t]['lb']
            lr = sum(x for (a, u), x in TBx.items() if u == t and jen[a] in ('pendapatan', 'beban'))
            nr = sum(x for (a, u), x in TBx.items() if u == t and jen[a] not in ('pendapatan', 'beban'))
            ok = abs(nr) < 1 and abs(lr + lk - TBx[('IDLE', t)]) < 1
            print('kontrol TB', nm, t, 'neraca', round(float(nr), 2), '| laba rugi + laba kumulatif', round(float(lr + lk)), '| IDLE', round(float(TBx[('IDLE', t)])), '| COCOK' if ok else '| BEDA')


if __name__ == '__main__':
    banding()
    kontrol()
