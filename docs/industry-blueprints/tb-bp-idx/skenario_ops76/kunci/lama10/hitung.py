# Hitung tangan KUNCI OPS-76 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-76 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket/, tertutup/, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari pola skenario_ops40/hitung.py setelah membaca ulang K-01..K-09 dan K-40..K-104 OPS-76
# (butir bertanda †). Bagian B-E (E5 grosir dan menara, E10 pelanggan, aliran antar-engine) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-76'
MAS = OUT + '/masukan'

# ------------------------------------------------------------------ baca masukan apa adanya
def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = rd(MAS + '/anggota.csv')
def mem(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
ATTR = {(r['dimensi'], r['lingkup'], r['anggota']): r['atribut'] for r in ANG}

ISI = {}
for r in rd(MAS + '/isian.csv'):
    idx = frozenset(tuple(kv.split('=', 1)) for kv in r['indeks'].split('|')) if r['indeks'] else frozenset()
    ISI.setdefault((r['id'], idx), {})[r['periode']] = r['nilai']

def raw(id_, p, **kw):
    d = ISI.get((id_, frozenset(kw.items())))
    if d is None: return None
    if p in d: return d[p]
    return d.get('*')
def g(id_, p='*', **kw):
    """Nilai numerik; kosong = 0 (K-04)."""
    v = raw(id_, p, **kw)
    return F(0) if v is None or v == '' else F(v)
def gn(id_, p='*', **kw):
    """Nilai numerik atau None bila kosong (untuk input yang diuji 'kosong')."""
    v = raw(id_, p, **kw)
    return None if v is None or v == '' else F(v)

SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    idx = frozenset(tuple(kv.split('=', 1)) for kv in r['indeks'].split('|')) if r['indeks'] else frozenset()
    SAW[(r['id'], idx)] = F(r['nilai'])
def s0(id_, **kw): return SAW.get((id_, frozenset(kw.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ dimensi
C = mem('c', 'L1')
PRA_C, PASCA_C, FBB_C, IC_C, GROSIR, MENARA = C
TP = mem('t', 'E5'); JALUR, SLOT = TP
BASIS = {tp: ATTR[('t', 'E5', tp)].split('=')[1] for tp in TP}
MAT = mem('m', 'E5'); SC = MAT[0]
JE = mem('j', 'E5')
KON = mem('o', 'E5'); HAK, PUNGREG = KON
G5 = mem('g', 'E5')
PK = mem('o', 'E10'); PRA, PASCA, FBB, MITRA = PK
JJ = mem('t', 'E10')
DEV = mem('v', 'E10'); HS, MODEM = DEV
SEG = mem('w', 'E10')
YB = mem('y', 'E10')
G10 = mem('g', 'E10')
K = mem('k', 'L1')
A = mem('a', 'L1')
TUJ = {a_: ATTR[('a', 'L1', a_)].split('=')[1] for a_ in A}
SEWA = mem('l', 'L1')[0]
KI, RK = mem('f', 'L1')
DEPT = mem('d', 'L1')[0]
PAIR = {PRA: PRA_C, PASCA: PASCA_C, FBB: FBB_C, MITRA: IC_C}   # paket -> kanal (B.2)

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]     # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def dv(a, b): return F(0) if b == 0 else F(a) / F(b)     # pembagi dijaga

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08, kosong)
SK = {k_: g('L1.17.' + k_) for k_ in ['SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH']}
IINF, IUPAH = {}, {}
a_i, b_i = F(1), F(1)
for t in T:
    a_i *= 1 + g('L1.1.INFLASI', t); b_i *= 1 + g('L1.1.NAIK_UPAH', t)
    IINF[t], IUPAH[t] = a_i, b_i
KURS = {t: g('L1.1.KURS', t) for t in T}

# =================================================================== E5: kapasitas, terjual, ditagih (K-20..K-23a)
V5 = {}
for t in T:
    D = DAYS[t]
    fisik = {JALUR: g('L3.OPS76.KAPASITAS_TERPASANG', t), SLOT: g('L3.OPS76.SITUS_MENARA', t) * g('L3.OPS76.SLOT_PER_SITUS', t)}
    sedia = {tp: fisik[tp] - g('L3.OPS76.UNIT_TUTUP_E5', t, t=tp) for tp in TP}
    hjual = {tp: D - g('L3.OPS76.HARI_TUTUP_E5', t, t=tp) for tp in TP}
    putar = {tp: dv(1, hjual[tp]) for tp in TP}
    kap = {tp: sedia[tp] * hjual[tp] * putar[tp] for tp in TP}
    luas = {tp: sedia[tp] * g('L3.OPS76.LUAS_UNIT_E5', t, t=tp) for tp in TP}
    minta = {(tp, c): F(0) for tp in TP for c in C}
    minta[(JALUR, GROSIR)] = g('L3.OPS76.KAPASITAS_DIPESAN', t) * (1 + SK['SKEN_VOL'])
    minta[(SLOT, MENARA)] = g('L3.OPS76.SITUS_MENARA', t) * g('L3.OPS76.PENYEWA_PER_SITUS', t) * (1 + SK['SKEN_VOL'])
    minta_t = {tp: sum(minta[(tp, c)] for c in C) for tp in TP}
    jual = {}
    for tp in TP:
        for c in C:
            jual[(tp, c)] = minta[(tp, c)] if minta_t[tp] <= kap[tp] else minta[(tp, c)] * dv(kap[tp], minta_t[tp])
    jual_t = {tp: sum(jual[(tp, c)] for c in C) for tp in TP}
    jual_c = {c: sum(jual[(tp, c)] for tp in TP) for c in C}
    okup = dv(sum(jual_t.values()), sum(kap.values()))
    fs = min(F(1), okup / g('L3.OPS76.OKUPANSI_NORMAL_E5', t))          # pembagi tidak dijaga (P)
    tagih = {(tp, c): max(jual[(tp, c)], g('L3.OPS76.MIN_TAGIH_E5', t, t=tp, c=c)) for tp in TP for c in C}
    jo = {tp: jual_t[tp] * g('L3.OPS76.JAM_ORANG_UNIT_E5', t, t=tp) for tp in TP}
    ja = {tp: jual_t[tp] * g('L3.OPS76.JAM_ALAT_UNIT_E5', t, t=tp) for tp in TP}
    V5[t] = dict(fisik=fisik, sedia=sedia, hjual=hjual, kap=kap, luas=luas, minta=minta, minta_t=minta_t, jual=jual,
                 jual_t=jual_t, jual_c=jual_c, okup=okup, fs=fs, tagih=tagih, jo=jo, ja=ja,
                 jo_tot=sum(jo.values()), ja_tot=sum(ja.values()), ut_tot=sum(jual_t.values()))

# =================================================================== E10: pelanggan (K-211)
V10 = {t: {} for t in T}
pel_prev = {(o, c): s0('L2.E10.PEL_AKHIR', o=o, c=c) for o in PK for c in C}
for t in T:
    v = V10[t]
    v['pel_awal'] = dict(pel_prev)
    v['baru'] = {(o, c): g('L3.OPS76.PEL_BARU_E10', t, o=o, c=c) * (1 + SK['SKEN_VOL']) for o in PK for c in C}
    v['henti'] = {(o, c): pel_prev[(o, c)] * g('L3.OPS76.CHURN_PCT_E10', t, o=o) for o in PK for c in C}
    v['pel_akhir'] = {k_: pel_prev[k_] + v['baru'][k_] - v['henti'][k_] for k_ in pel_prev}
    v['tagih_pel'] = {(o, c): pel_prev[(o, c)] - v['henti'][(o, c)] + v['baru'][(o, c)] * g('L3.OPS76.PORSI_AKTIF_BARU_E10', t, o=o)
                      for o in PK for c in C}
    v['tagih_o'] = {o: sum(v['tagih_pel'][(o, c)] for c in C) for o in PK}
    v['baru_o'] = {o: sum(v['baru'][(o, c)] for c in C) for o in PK}
    pel_prev = v['pel_akhir']

# =================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:]); v = V5[t]
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['SKEN_UPAH'])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        borong = F(0)
        if k == 'LANGSUNG':   # K-52, K-33: hanya dari E5
            jam = sum(v['jo'][tp] for tp in TP if BASIS[tp] == 'JAM') * g('L1.9.TARIF_JAM_HARIAN', t)
            bor = sum(v['jual_t'][tp] * g('L3.OPS76.TARIF_BORONG_E5', t, t=tp) for tp in TP if BASIS[tp] == 'BORONG')
            borong = (jam + bor) * IUPAH[t] * (1 + SK['SKEN_UPAH'])
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap(b_id): b = gn(b_id, t); return dasar if b is None else min(dasar, b)
        kes = hc * cap('L1.9.BATAS_KES') * g('L1.9.TARIF_KES', t)
        jht = hc * cap('L1.9.BATAS_JHT') * g('L1.9.TARIF_JHT', t)
        jkk = hc * cap('L1.9.BATAS_JKK') * g('L1.9.TARIF_JKK', t)
        jkm = hc * cap('L1.9.BATAS_JKM') * g('L1.9.TARIF_JKM', t)
        jp = hc * cap('L1.9.BATAS_JP') * g('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == int(g('L1.9.BULAN_THR', t)) else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == int(g('L1.9.BULAN_BONUS', t)) else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + borong + thr + bon + bpjs
        ug = (gaji + borong) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, borong=borong, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# =================================================================== aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    harga, akum, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    umur = g('L1.11.UMUR', a=a_); sisa = g('L1.11.NILAI_SISA', a=a_)
    tgl = raw('L1.11.TGL', '*', a=a_); siap = raw('L1.11.BULAN_SIAP', '*', a=a_); lepas = raw('L1.11.BULAN_LEPAS', '*', a=a_)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a_), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a_), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + int(umur):
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=TUJ[a_])
        FA[t][a_] = d

r_s = g('L1.12.DISKONTO', l=SEWA) / 12
MULAI = raw('L1.12.MULAI_SEWA', '*', l=SEWA); MASA = int(g('L1.12.MASA_SEWA', l=SEWA))
LS = {}
liab, rou = s0('L1.12.LIAB_SEWA', l=SEWA), s0('L1.12.ROU', l=SEWA)
PV = F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(MULAI) <= mi(t) < mi(MULAI) + MASA:
        bayar = g('L1.12.BAYAR_SEWA', t, l=SEWA)
        if t == MULAI:
            PV = bayar * (1 - (1 + r_s) ** (-MASA)) / r_s * (1 + r_s)      # anuitas di muka
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * r_s; liab += d['bunga']
        d['bayar'] = bayar; liab -= bayar
        d['peny'] = PV / MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = s0('L1.12.PREPAID_SALDO'); pre = pre0
masa_m = g('L1.12.MASA_MANFAAT'); sisa_aw = gn('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (sisa_aw if sisa_aw is not None else masa_m)
sisa0 = pre0
for i, t in enumerate(T):
    a0 = min(cic0, sisa0); sisa0 -= a0
    amort = a0
    for tj in T:
        b_ = g('L1.12.PREPAID_BAYAR', tj)
        if b_ and mi(tj) <= mi(t) < mi(tj) + int(g('L1.12.MASA_MANFAAT', tj)):
            amort += b_ / g('L1.12.MASA_MANFAAT', tj)
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort=amort, akhir=pre + bayar - amort)
    pre = PP[t]['akhir']

# penyusutan per tujuan (K-62, K-64)
def peny_tuj(t, tuj):
    x = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == tuj)
    if raw('L1.12.TUJUAN_SEWA', '*', l=SEWA) == tuj: x += LS[t]['peny']
    return x

PB5 = g('L3.OPS76.PORSI_BERSAMA_E5'); PB10 = g('L3.OPS76.PORSI_BERSAMA_E10')

# =================================================================== E5: pendapatan dan saldo (K-10..K-19a)
R5 = {}
st5 = dict(insentif={c: s0('L2.E5.SALDO_INSENTIF', c=c) for c in C}, sewagl={c: s0('L2.E5.SALDO_SEWA_GL', c=c) for c in C},
           pungut={c: s0('L2.E5.SALDO_PUNGUT', c=c) for c in C}, muka={c: s0('L2.E5.SALDO_MUKA', c=c) for c in C},
           dep={c: s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C}, prop=s0('L2.E5.SALDO_PROPERTI'),
           hak={o: s0('L2.E5.SALDO_HAK', o=o) for o in KON}, lk={o: s0('L2.E5.SALDO_LIAB_KONS', o=o) for o in KON},
           ubagi={o: s0('L2.E5.SALDO_UTANG_BAGI', o=o) for o in KON}, ak={c: s0('L2.E5.ASET_KONTRAK', c=c) for c in C})
def tarif5(t, tp, c):
    if (tp, c) == (JALUR, GROSIR): return g('L3.OPS76.TARIF_KAPASITAS', t)
    if (tp, c) == (SLOT, MENARA): return g('L3.OPS76.TARIF_SEWA_MENARA', t)
    return F(0)
for i, t in enumerate(T):
    v = V5[t]; D = DAYS[t]; x = {}
    rev = {}
    for tp in TP:
        for c in C:
            tar = tarif5(t, tp, c) * (1 + SK['SKEN_HARGA'])
            kot = v['tagih'][(tp, c)] * tar
            pot = kot * g('L3.OPS76.DISKON_PCT_E5', t, t=tp, c=c)
            kl = (kot - pot) * g('L3.OPS76.KLAIM_PCT_E5', t, t=tp, c=c)
            rev[(tp, c)] = dict(tar=tar, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    x['rev'] = rev
    neto_tc = {c: sum(rev[(tp, c)]['neto'] for tp in TP) for c in C}
    # insentif (K-17b)
    bayar_ins = {c: g('L3.OPS76.INSENTIF_BAYAR_E5', t, c=c) for c in C}
    amort_ins = {}
    for c in C:
        s_ = F(0)
        for tj in T[:i + 1]:
            b_ = g('L3.OPS76.INSENTIF_BAYAR_E5', tj, c=c)
            if b_:
                n_ = g('L3.OPS76.MASA_INSENTIF_E5', tj, c=c)
                if mi(tj) <= mi(t) < mi(tj) + int(n_): s_ += b_ / n_
        amort_ins[c] = s_
    ins = {c: st5['insentif'][c] + bayar_ins[c] - amort_ins[c] for c in C}
    neto_c = {c: neto_tc[c] - amort_ins[c] for c in C}                                         # K-16
    # sewa garis lurus (K-17a)
    selisih = {c: sum(v['tagih'][(tp, c)] * g('L3.OPS76.TARIF_SELISIH_E5', t, t=tp, c=c) for tp in TP) * (1 + SK['SKEN_HARGA']) for c in C}
    sewagl = {c: st5['sewagl'][c] + selisih[c] for c in C}
    # pungutan pihak ketiga (K-17d)
    pungut = {c: sum(rev[(tp, c)]['kot'] - rev[(tp, c)]['pot'] for tp in TP) * g('L3.OPS76.PUNGUT_PCT_E5', t, c=c) for c in C}
    setor_pung = dict(st5['pungut'])
    pung_s = {c: st5['pungut'][c] + pungut[c] - setor_pung[c] for c in C}
    # properti investasi (K-17c)
    capex_prop = g('L3.OPS76.CAPEX_PROPERTI_E5', t)
    prop = st5['prop'] + capex_prop
    # pembayaran di muka (K-18)
    terima = {c: g('L3.OPS76.TERIMA_MUKA_E5', t, c=c) for c in C}
    diakui = {}
    for c in C:
        s_ = F(0)
        for tj in T[:i + 1]:
            b_ = g('L3.OPS76.TERIMA_MUKA_E5', tj, c=c)
            if b_:
                n_ = g('L3.OPS76.MASA_MUKA_E5', tj, c=c)
                if mi(tj) <= mi(t) < mi(tj) + int(n_): s_ += b_ / n_
        diakui[c] = s_
    muka = {c: st5['muka'][c] + terima[c] - diakui[c] for c in C}
    # uang jaminan (K-19)
    dpt = {c: g('L3.OPS76.DEPOSIT_TERIMA_E5', t, c=c) for c in C}
    dpk = {c: g('L3.OPS76.DEPOSIT_KEMBALI_E5', t, c=c) for c in C}
    dpp = {c: g('L3.OPS76.DEPOSIT_POTONG_E5', t, c=c) for c in C}
    dep = {c: st5['dep'][c] + dpt[c] - dpk[c] - dpp[c] for c in C}
    # aset kontrak (K-19a)
    ak = {c: neto_tc[c] * g('L3.OPS76.HARI_BELUM_TAGIH_E5', t, c=c) / D for c in C}
    jual_khusus = {c: g('L3.OPS76.BEBAN_JUAL_LAIN_E5', t, c=c) for c in C}
    # hak frekuensi dan konsesi (K-25, K-25a, K-25b)
    kew = {o: g('L3.OPS76.KEWAJIBAN_KONSESI_E5', t, o=o) for o in KON}
    tambah = {o: kew[o] for o in KON}                       # + konstruksi tak dijamin (0) + bunga dikapitalisasi (0)
    amort_hak = {}
    for o in KON:
        sisa_b = gn('L3.OPS76.SISA_MASA_HAK', t) if o == HAK else gn('L3.OPS76.SISA_BULAN_E5', t, o=o)
        if o == HAK and sisa_b is None: sisa_b = gn('L3.OPS76.SISA_BULAN_E5', t, o=o)
        pgl = F(1)                                          # porsi garis lurus ditetapkan lapis khusus = 1
        faktor = (pgl * (1 / sisa_b) if sisa_b is not None else F(0))   # bagian lalu lintas nol (sisa lalu lintas kosong)
        amort_hak[o] = (st5['hak'][o] + tambah[o]) * faktor
    hak = {o: st5['hak'][o] + tambah[o] - amort_hak[o] for o in KON}
    akresi = {o: st5['lk'][o] * g('L3.OPS76.TARIF_AKRESI_LIAB_E5', t, o=o) / 12 for o in KON}
    bayar_kons = {o: g('L3.OPS76.BAYAR_KONSESI_E5', t, o=o) for o in KON}
    lk = {o: st5['lk'][o] + kew[o] + akresi[o] - bayar_kons[o] for o in KON}
    neto5 = sum(neto_c.values())
    bagi = {o: neto5 * 1 * g('L3.OPS76.PCT_BAGI_E5', t, o=o) for o in KON}
    setor_bagi = dict(st5['ubagi'])
    ubagi = {o: st5['ubagi'][o] + bagi[o] - setor_bagi[o] for o in KON}
    # penjualan internal (K-242)
    internal = sum(neto_c[c] * g('L2.E5.PORSI_INTERNAL', t, c=c) for c in C)
    pint = {c: g('L2.E5.PORSI_INTERNAL', t, c=c) for c in C}
    dasar_tagih = {c: (neto_c[c] - diakui[c] - selisih[c]) * (1 - pint[c]) for c in C}
    dasar_ppn = {c: (neto_c[c] - diakui[c] - selisih[c] + terima[c]) * (1 - pint[c]) for c in C}
    x.update(neto_tc=neto_tc, bayar_ins=bayar_ins, amort_ins=amort_ins, ins=ins, ins0=dict(st5['insentif']), neto_c=neto_c,
             selisih=selisih, sewagl=sewagl, sewagl0=dict(st5['sewagl']), pungut=pungut, setor_pung=setor_pung, pung_s=pung_s,
             capex_prop=capex_prop, prop=prop, prop0=st5['prop'], terima=terima, diakui=diakui, muka=muka, muka0=dict(st5['muka']),
             dpt=dpt, dpk=dpk, dpp=dpp, dep=dep, dep0=dict(st5['dep']), ak=ak, jual_khusus=jual_khusus, kew=kew, tambah=tambah,
             amort_hak=amort_hak, hak=hak, hak0=dict(st5['hak']), akresi=akresi, bayar_kons=bayar_kons, lk=lk, lk0=dict(st5['lk']),
             neto5=neto5, bagi=bagi, setor_bagi=setor_bagi, ubagi=ubagi, internal=internal, pint=pint,
             dasar_tagih=dasar_tagih, dasar_ppn=dasar_ppn)
    R5[t] = x
    st5.update(insentif=ins, sewagl=sewagl, pungut=pung_s, muka=muka, dep=dep, prop=prop, hak=hak, lk=lk, ubagi=ubagi, ak=ak)

# =================================================================== E5: bahan (K-24, K-26, K-27)
def pakai5(t): return {tp: V5[t]['jual_t'][tp] * g('L3.OPS76.RESEP_UNIT_E5', t, t=tp, m=SC) for tp in TP}
BH = {}
sq, sv = s0('L2.E5.STOK_UNIT', m=SC), s0('L2.E5.SALDO_BAHAN', m=SC)
for i, t in enumerate(T):
    use_t = pakai5(t); use = sum(use_t.values()); use_n = sum(pakai5(nxt_t(i)).values())
    target = use_n * g('L3.OPS76.DIO_BAHAN_E5', t, m=SC) / DAYS[t]
    beli = max(F(0), use + target - sq)
    h = (g('L3.OPS76.HARGA_LOKAL_E5', t, m=SC) + g('L3.OPS76.HARGA_USD_E5', t, m=SC) * KURS[t]) * (1 + SK['SKEN_BAHAN'])
    beli_rp = beli * h
    avg = dv(sv + beli_rp, sq + beli)
    use_rp = use * avg
    BH[t] = dict(sq=sq, sv=sv, use_t=use_t, use=use, use_n=use_n, target=target, beli=beli, h=h, beli_rp=beli_rp, avg=avg,
                 use_rp=use_rp, bahan_t={tp: use_t[tp] * avg for tp in TP}, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
    sq, sv = BH[t]['eq'], BH[t]['ev']

# =================================================================== E5: energi, pool, upah, beban pokok (K-28..K-37)
POOL5_DASAR = {G5[3]: 'L3.OPS76.POOL_LISTRIK_DASAR_E5', G5[4]: 'L3.OPS76.POOL_AIR_DASAR_E5', G5[5]: 'L3.OPS76.POOL_PEML_ALAT_DASAR_E5',
               G5[6]: 'L3.OPS76.POOL_PEML_BANG_DASAR_E5', G5[7]: 'L3.OPS76.POOL_KEBERSIHAN_DASAR_E5',
               G5[8]: 'L3.OPS76.POOL_MUTU_DASAR_E5', G5[9]: 'L3.OPS76.POOL_ASURANSI_DASAR_E5'}
BASIS5 = {G5[0]: 'jo', G5[1]: 'jo', G5[2]: 'ja', G5[3]: 'ja', G5[4]: 'ut', G5[5]: 'ja', G5[6]: 'luas', G5[7]: 'luas',
          G5[8]: 'ut', G5[9]: 'ja'}
CO5 = {}
for t in T:
    I = IINF[t]; v = V5[t]
    en_t = {tp: v['jual_t'][tp] * sum(g('L3.OPS76.ENERGI_UNIT_E5', t, t=tp, j=j) * g('L3.OPS76.HARGA_ENERGI_E5', t, j=j) for j in JE)
            * I * (1 + SK['SKEN_ENERGI']) for tp in TP}
    peny_pabrik = peny_tuj(t, 'PABRIK')
    pool = {G5[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB5, G5[1]: SD[t]['STAF_PABRIK']['tot'] * PB5, G5[2]: peny_pabrik * PB5}
    for g_, id_ in POOL5_DASAR.items():
        pool[g_] = g(id_, t) * I * ((1 + SK['SKEN_ENERGI']) if g_ == G5[3] else 1)
    gerak = {G5[3]: g('L2.E5.POOL_LISTRIK_TARIF', t) * v['ja_tot'] * I * (1 + SK['SKEN_ENERGI']),
             G5[4]: g('L2.E5.POOL_AIR_TARIF', t) * v['ut_tot'] * I,
             G5[5]: g('L2.E5.POOL_PEML_ALAT_TARIF', t) * v['ja_tot'] * I}
    ovh_gerak = {tp: gerak[G5[3]] * dv(v['ja'][tp], v['ja_tot']) + gerak[G5[4]] * dv(v['jual_t'][tp], v['ut_tot'])
                 + gerak[G5[5]] * dv(v['ja'][tp], v['ja_tot']) for tp in TP}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'ut': v['jual_t'], 'luas': v['luas']}
    var = {g_: pool[g_] * g('L3.OPS76.POOL_VAR_PCT_E5', t, g=g_) for g_ in G5}
    tet = {g_: pool[g_] - var[g_] for g_ in G5}
    serap = {g_: tet[g_] * v['fs'] for g_ in G5}
    idle = sum(tet[g_] - serap[g_] for g_ in G5)
    alok = {tp: {} for tp in TP}
    for g_ in G5:
        tot_b = sum(bs[BASIS5[g_]].values())
        if tot_b == 0:
            idle += var[g_] + serap[g_]
            for tp in TP: alok[tp][g_] = F(0)
        else:
            for tp in TP: alok[tp][g_] = (var[g_] + serap[g_]) * bs[BASIS5[g_]][tp] / tot_b
    langsung5 = SD[t]['LANGSUNG']['tot'] * PB5
    upah = {tp: langsung5 * v['jo'][tp] / v['jo_tot'] for tp in TP}             # jam orang tidak nol (P)
    ovh = {tp: sum(alok[tp].values()) + ovh_gerak[tp] for tp in TP}
    hpp_t = {tp: BH[t]['bahan_t'][tp] + upah[tp] + en_t[tp] + ovh[tp] for tp in TP}
    x5 = R5[t]
    hpp5 = sum(hpp_t.values()) + idle + sum(x5['amort_hak'].values()) + sum(x5['bagi'].values())
    pool_tunai = sum(pool[g_] for g_ in POOL5_DASAR) + sum(gerak.values())
    CO5[t] = dict(en_t=en_t, energi=sum(en_t.values()), peny_pabrik=peny_pabrik, pool=pool, gerak=gerak, ovh_gerak=ovh_gerak,
                  var=var, tet=tet, serap=serap, idle=idle, alok=alok, langsung5=langsung5, upah=upah, ovh=ovh, hpp_t=hpp_t,
                  hpp=hpp5, pool_tunai=pool_tunai, ovh_tunai=pool_tunai + sum(en_t.values()))

# =================================================================== E10: pendapatan, saldo kontrak (K-212..K-224)
R10 = {}
st10 = dict(bundel={(o, c): s0('L2.E10.ASET_BUNDEL', o=o, c=c) for o in PK for c in C},
            aktv={(o, c): s0('L2.E10.SALDO_AKTIVASI', o=o, c=c) for o in PK for c in C},
            muka={(o, c): s0('L2.E10.SALDO_MUKA', o=o, c=c) for o in PK for c in C},
            blm={(o, c): s0('L2.E10.ASET_BELUM_TAGIH', o=o, c=c) for o in PK for c in C},
            kom={(o, c): s0('L2.E10.ASET_KOMISI', o=o, c=c) for o in PK for c in C},
            upung=s0('L2.E10.SALDO_PUNGUTAN'))
OC = [(o, c) for o in PK for c in C]
def alokasi_hrg(t, o, vv):
    ssp = g('L3.OPS76.SSP_PERANGKAT_E10', t, v=vv)
    return ((g('L3.OPS76.BAYAR_PERANGKAT_E10', t, o=o, v=vv) + g('L3.OPS76.KOMITMEN_KONTRAK_E10', t, o=o)) * ssp
            / (ssp + g('L3.OPS76.SSP_BERULANG_E10', t, o=o)))
for i, t in enumerate(T):
    v = V10[t]; D = DAYS[t]; x = {}
    tetap, pakai, vol_tag, diskon, sla = {}, {}, {}, {}, {}
    for (o, c) in OC:
        pel = v['tagih_pel'][(o, c)]
        harga = g('L3.OPS76.ARPU_E10', t, o=o, c=c) * (1 + SK['SKEN_HARGA'])
        tetap[(o, c)] = pel * harga
        upp = g('L3.OPS76.VOL_PEL_E10', t, o=o, c=c)
        tag_pp = F(0)
        for jj in JJ:
            ba = gn('L3.OPS76.BATAS_ATAS_E10', t, o=o, t=jj); bb = g('L3.OPS76.BATAS_BAWAH_E10', t, o=o, t=jj)
            sat = max(F(0), (upp if ba is None else min(upp, ba)) - bb)
            tag_pp += sat * g('L3.OPS76.TARIF_JENJANG_E10', t, o=o, t=jj)
        tag_pp *= (1 + SK['SKEN_HARGA'])
        pakai[(o, c)] = pel * tag_pp
        vol_tag[(o, c)] = pel * upp
        diskon[(o, c)] = (tetap[(o, c)] + pakai[(o, c)]) * g('L3.OPS76.DISKON_PCT_E10', t, o=o, c=c)
        henti = max(F(0), g('L2.E10.MENIT_HENTI', t, o=o) - g('L2.E10.MENIT_TARGET', t, o=o))
        sla[(o, c)] = henti * g('L2.E10.TARIF_KREDIT', t, o=o) * pel
    # perangkat bundel dan aktivasi (K-215)
    serah = {(o, c, vv): v['baru'][(o, c)] * g('L3.OPS76.PERANGKAT_BARU_E10', t, o=o, v=vv) * g('L3.OPS76.PORSI_DIJUAL_E10', t, v=vv)
             for (o, c) in OC for vv in DEV}
    pdpt_dev = {(o, c): sum(serah[(o, c, vv)] * alokasi_hrg(t, o, vv) for vv in DEV) for (o, c) in OC}
    dev_tagih = {(o, c): sum(serah[(o, c, vv)] * g('L3.OPS76.BAYAR_PERANGKAT_E10', t, o=o, v=vv) for vv in DEV) for (o, c) in OC}
    umur = {o: g('L3.OPS76.UMUR_PELANGGAN_E10', t, o=o) for o in PK}           # tidak nol (P)
    real = {(o, c): st10['bundel'][(o, c)] / umur[o] for (o, c) in OC}
    bundel = {k_: st10['bundel'][k_] + pdpt_dev[k_] - dev_tagih[k_] - real[k_] for k_ in OC}
    akt_tagih = {(o, c): v['baru'][(o, c)] * g('L3.OPS76.BIAYA_AKTIVASI_E10', t, o=o, c=c) for (o, c) in OC}
    akt_pdpt = {(o, c): st10['aktv'][(o, c)] / umur[o] for (o, c) in OC}
    aktv = {k_: st10['aktv'][k_] + akt_tagih[k_] - akt_pdpt[k_] for k_ in OC}
    # K-216
    berulang = {k_: tetap[k_] + pakai[k_] - diskon[k_] - sla[k_] - real[k_] for k_ in OC}
    porsi = {o: g('L3.OPS76.PORSI_PRABAYAR_E10', t, o=o) for o in PK}
    # K-220 prabayar
    diakui = {(o, c): berulang[(o, c)] * porsi[o] for (o, c) in OC}
    kdl = {(o, c): st10['muka'][(o, c)] * g('L3.OPS76.PORSI_KEDALUWARSA_E10', t, o=o) for (o, c) in OC}
    target = {(o, c): diakui[(o, c)] * g('L3.OPS76.HARI_MUKA_E10', t, o=o) / D for (o, c) in OC}
    kas_muka = {k_: max(F(0), target[k_] - st10['muka'][k_] + diakui[k_] + kdl[k_]) for k_ in OC}
    muka = {k_: st10['muka'][k_] + kas_muka[k_] - diakui[k_] - kdl[k_] for k_ in OC}
    kotor = {k_: tetap[k_] + pakai[k_] + pdpt_dev[k_] + akt_pdpt[k_] + kdl[k_] for k_ in OC}   # kompensasi, lisensi, pemeliharaan 0
    neto = {k_: kotor[k_] - diskon[k_] - sla[k_] - real[k_] for k_ in OC}
    # K-221
    pasca = {(o, c): berulang[(o, c)] * (1 - porsi[o]) for (o, c) in OC}
    blm = {(o, c): pasca[(o, c)] * g('L3.OPS76.HARI_BELUM_TAGIH_E10', t, o=o) / D for (o, c) in OC}
    # K-222 (daftar butir; lihat CATATAN-PENYUSUN)
    tagih = {k_: neto[k_] - diakui[k_] - kdl[k_] - (blm[k_] - st10['blm'][k_]) + (aktv[k_] - st10['aktv'][k_])
             - (bundel[k_] - st10['bundel'][k_]) for k_ in OC}
    pint10 = {c: g('L2.E10.PORSI_INTERNAL', t, c=c) for c in C}
    dasar_tagih = {c: sum(tagih[(o, c)] for o in PK) * (1 - pint10[c]) for c in C}
    dasar_ppn = {c: sum(tagih[(o, c)] + kas_muka[(o, c)] for o in PK) * (1 - pint10[c]) for c in C}
    neto_c = {c: sum(neto[(o, c)] for o in PK) for c in C}
    # K-223
    kom_kap = {(o, c): v['baru'][(o, c)] * g('L3.OPS76.KOMISI_UNIT_E10', t, o=o, c=c) for (o, c) in OC}
    kom_am = {(o, c): st10['kom'][(o, c)] / umur[o] for (o, c) in OC}
    kom = {k_: st10['kom'][k_] + kom_kap[k_] - kom_am[k_] for k_ in OC}
    kom_perp = {(o, c): v['pel_awal'][(o, c)] * g('L2.E10.PORSI_PERPANJANG', t, o=o) * g('L2.E10.KOMISI_PERP_UNIT', t, o=o) for (o, c) in OC}
    # K-224
    pung = {(o, c): kotor[(o, c)] * g('L3.OPS76.PUNGUTAN_PCT_E10', t, c=c) for (o, c) in OC}
    upung = sum(pung.values()) * g('L3.OPS76.HARI_BAYAR_PUNGUTAN_E10', t) / D
    x.update(tetap=tetap, pakai=pakai, vol_tag=vol_tag, diskon=diskon, sla=sla, serah=serah, pdpt_dev=pdpt_dev, dev_tagih=dev_tagih,
             real=real, bundel=bundel, bundel0=dict(st10['bundel']), akt_tagih=akt_tagih, akt_pdpt=akt_pdpt, aktv=aktv,
             aktv0=dict(st10['aktv']), berulang=berulang, porsi=porsi, diakui=diakui, kdl=kdl, target=target, kas_muka=kas_muka,
             muka=muka, muka0=dict(st10['muka']), kotor=kotor, neto=neto, pasca=pasca, blm=blm, blm0=dict(st10['blm']), tagih=tagih,
             dasar_tagih=dasar_tagih, dasar_ppn=dasar_ppn, neto_c=neto_c, kom_kap=kom_kap, kom_am=kom_am, kom=kom,
             kom0=dict(st10['kom']), kom_perp=kom_perp, pung=pung, upung=upung, upung0=st10['upung'],
             internal=sum(neto_c[c] * pint10[c] for c in C))
    R10[t] = x
    st10.update(bundel=bundel, aktv=aktv, muka=muka, blm=blm, kom=kom, upung=upung)

# =================================================================== E10: perangkat (K-228)
DV = {}
stk = {vv: s0('L2.E10.STOK_UNIT', v=vv) for vv in DEV}; srp = {vv: s0('L2.E10.SALDO_PERANGKAT', v=vv) for vv in DEV}
nb = {vv: s0('L2.E10.ASET_PERANGKAT', v=vv) for vv in DEV}
def butuh(t, vv): return sum(V10[t]['baru_o'][o] * g('L3.OPS76.PERANGKAT_BARU_E10', t, o=o, v=vv) for o in PK)
def dijual(t, vv): return butuh(t, vv) * g('L3.OPS76.PORSI_DIJUAL_E10', t, v=vv)
for i, t in enumerate(T):
    DV[t] = {}
    for vv in DEV:
        kb = butuh(t, vv); jl = dijual(t, vv); ps = kb - jl
        h = (g('L3.OPS76.HARGA_LOKAL_E10', t, v=vv) + g('L3.OPS76.HARGA_USD_E10', t, v=vv) * KURS[t]) * (1 + SK['SKEN_BAHAN'])
        target = dijual(nxt_t(i), vv) * g('L3.OPS76.DIO_PERANGKAT_E10', t, v=vv) / DAYS[t]
        beli = max(F(0), jl + target - stk[vv]); beli_rp = beli * h
        avg = dv(srp[vv] + beli_rp, stk[vv] + beli)
        hpp = jl * avg
        pengadaan = ps * g('L3.OPS76.HARGA_PASANG_E10', t, v=vv) * (1 + SK['SKEN_BAHAN'])
        peny = nb[vv] / g('L3.OPS76.UMUR_PERANGKAT_E10', t, v=vv)                    # sisa umur tidak nol (P)
        d = dict(butuh=kb, jual=jl, pasang=ps, h=h, target=target, sq=stk[vv], sv=srp[vv], beli=beli, beli_rp=beli_rp, avg=avg,
                 hpp=hpp, eq=stk[vv] + beli - jl, ev=srp[vv] + beli_rp - hpp, pengadaan=pengadaan, nb0=nb[vv], peny=peny,
                 nb=nb[vv] + pengadaan - peny)
        stk[vv], srp[vv], nb[vv] = d['eq'], d['ev'], d['nb']
        DV[t][vv] = d

# =================================================================== E10: biaya pemakaian, tenaga, PL, garansi, pool (K-229..K-237)
CO10 = {}
pl_dev, pl_siap = s0('L2.E10.ASET_PL_DEV'), s0('L2.E10.ASET_PL_SIAP')
gar, prug = s0('L2.E10.SALDO_GARANSI'), s0('L2.E10.PROVISI_RUGI')
POOL10_DASAR = {G10[4]: 'L3.OPS76.POOL_PUSAT_DATA_DASAR_E10', G10[5]: 'L3.OPS76.POOL_KEAMANAN_DASAR_E10',
                G10[6]: 'L3.OPS76.POOL_PEML_PLATFORM_DASAR_E10', G10[7]: 'L3.OPS76.POOL_ASURANSI_DASAR_E10'}
BASIS10 = {G10[0]: 'jl', G10[1]: 'jl', G10[2]: 'jl', G10[3]: 'js', G10[4]: 'js', G10[5]: 'jl', G10[6]: 'pel', G10[7]: 'js'}
YI, YF, YS, YL = YB
for t in T:
    I = IINF[t]; v = V10[t]; x10 = R10[t]
    pel_o = v['tagih_o']
    # K-229
    biaya = {}
    for o in PK:
        pk_ = {}
        for y in YB:
            harga = g('L3.OPS76.HARGA_BIAYA_E10', t, y=y) * (1 + SK['SKEN_BAHAN'])
            if y == YI:
                upp = g('L3.OPS76.MENIT_KELUAR_MITRA', t) if o == MITRA else g('L2.E10.PAKAI_BIAYA', t, o=o, y=y)
            elif y == YF:
                upp = dv(g('L3.OPS76.LEBAR_PITA', t) * g('L3.OPS76.PORSI_PITA', t, o=o), pel_o[o])
            elif y == YS:
                upp = dv(g('L3.OPS76.SITUS_DISEWA', t) * g('L3.OPS76.PORSI_SITUS', t, o=o), pel_o[o])
            else:
                upp = dv(g('L3.OPS76.KWH_SITUS', t) * g('L3.OPS76.PORSI_SITUS', t, o=o), pel_o[o])
            pk_[y] = pel_o[o] * upp * harga
        biaya[o] = pk_
    biaya_o = {o: sum(biaya[o].values()) for o in PK}
    dukung = {o: pel_o[o] * g('L2.E10.TIKET_PER_PEL', t, o=o) * g('L2.E10.BIAYA_TIKET', t, o=o) * I for o in PK}
    pasokan = g('L2.E10.VOL_DISTRIBUSI', t) * g('L2.E10.BIAYA_PASOKAN_UNIT', t)
    # K-229b
    sdm_tek = SD[t]['LANGSUNG']['tot'] * PB10
    jam_fase = sum(g('L2.E10.JAM_FASE', t, h=h) for h in mem('h', 'E10'))
    biaya_jam = sdm_tek / (g('L2.E10.JAM_OPERASI', t) + jam_fase)
    kapital = sum(g('L2.E10.JAM_FASE', t, h=h) * biaya_jam * g('L2.E10.PORSI_KAPITAL', t, h=h) for h in mem('h', 'E10'))
    rd_ = sum(g('L2.E10.JAM_FASE', t, h=h) * biaya_jam * (1 - g('L2.E10.PORSI_KAPITAL', t, h=h)) for h in mem('h', 'E10'))
    sdm_ops = sdm_tek - kapital - rd_
    # K-229c
    rilis = (pl_dev + kapital) * g('L2.E10.PORSI_RILIS', t)
    am_pl = pl_siap / g('L2.E10.UMUR_MANFAAT', t)
    pl_dev0, pl_siap0 = pl_dev, pl_siap
    pl_dev = pl_dev + kapital - rilis; pl_siap = pl_siap + rilis - am_pl
    # K-229d
    gar_beban = {o: sum(x10['pdpt_dev'][(o, c)] for c in C) * g('L2.E10.GARANSI_PCT', t, o=o) for o in PK}
    gar_klaim = gar * g('L2.E10.PORSI_SELESAI_GARANSI', t)
    gar0 = gar; gar = gar + sum(gar_beban.values()) - gar_klaim
    rug_tambah = g('L2.E10.BEBAN_RUGI_KONTRAK', t); rug_pakai = g('L2.E10.PAKAI_RUGI_KONTRAK', t)
    prug0 = prug; prug = prug + rug_tambah - rug_pakai
    # K-230 utilisasi
    beban_seg = {w: sum(pel_o[o] * g('L3.OPS76.MUATAN_PEL_E10', t, o=o) * g('L3.OPS76.PORSI_SEGMEN_E10', t, o=o, w=w) for o in PK) for w in SEG}
    util = {}
    for w in SEG:
        kp = gn('L3.OPS76.KAP_JARINGAN_E10', t, w=w)
        util[w] = F(0) if not kp else beban_seg[w] / kp
    upen = max(util.values())
    fs = min(F(1), upen / g('L3.OPS76.KAP_NORMAL_E10', t))
    # K-231..K-235
    pool = {G10[0]: sdm_ops, G10[1]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB10, G10[2]: SD[t]['STAF_PABRIK']['tot'] * PB10,
            G10[3]: peny_tuj(t, 'PABRIK') * PB10}
    for g_, id_ in POOL10_DASAR.items():
        pool[g_] = g(id_, t) * I * ((1 + SK['SKEN_ENERGI']) if g_ == G10[4] else 1)
    jl = {o: g('L3.OPS76.JAM_ORANG_PLAN_E10', t, o=o) for o in PK}
    js = {o: g('L3.OPS76.JAM_MESIN_PLAN_E10', t, o=o) for o in PK}
    bs = {'jl': jl, 'js': js, 'pel': pel_o}
    gerak = {G10[4]: g('L2.E10.POOL_PUSAT_DATA_TARIF', t) * sum(js.values()) * I * (1 + SK['SKEN_ENERGI']),
             G10[6]: g('L2.E10.POOL_PEML_PLATFORM_TARIF', t) * sum(pel_o.values()) * I}
    ovh_gerak = {o: gerak[G10[4]] * dv(js[o], sum(js.values())) + gerak[G10[6]] * dv(pel_o[o], sum(pel_o.values())) for o in PK}
    var = {g_: pool[g_] * g('L3.OPS76.POOL_VAR_PCT_E10', t, g=g_) for g_ in G10}
    tet = {g_: pool[g_] - var[g_] for g_ in G10}
    serap = {g_: tet[g_] * fs for g_ in G10}
    idle = sum(tet[g_] - serap[g_] for g_ in G10)
    alok = {o: {} for o in PK}
    for g_ in G10:
        tb_ = sum(bs[BASIS10[g_]].values())
        if tb_ == 0:
            idle += var[g_] + serap[g_]
            for o in PK: alok[o][g_] = F(0)
        else:
            for o in PK: alok[o][g_] = (var[g_] + serap[g_]) * bs[BASIS10[g_]][o] / tb_
    ovh = {o: sum(alok[o].values()) + ovh_gerak[o] for o in PK}
    pung_o = {o: sum(x10['pung'][(o, c)] for c in C) for o in PK}
    hpp_o = {o: biaya_o[o] + dukung[o] + ovh[o] + pung_o[o] + gar_beban[o] for o in PK}
    hpp_dev = sum(DV[t][vv]['hpp'] for vv in DEV); peny_dev = sum(DV[t][vv]['peny'] for vv in DEV)
    hpp10 = sum(hpp_o.values()) + hpp_dev + pasokan + am_pl + peny_dev + idle + rug_tambah    # varians 0 (BP)
    pool_tunai = sum(pool[g_] for g_ in POOL10_DASAR) + sum(gerak.values())
    CO10[t] = dict(biaya=biaya, biaya_o=biaya_o, dukung=dukung, pasokan=pasokan, sdm_tek=sdm_tek, biaya_jam=biaya_jam, kapital=kapital,
                   rd=rd_, sdm_ops=sdm_ops, rilis=rilis, am_pl=am_pl, pl_dev0=pl_dev0, pl_siap0=pl_siap0, pl_dev=pl_dev, pl_siap=pl_siap,
                   gar_beban=gar_beban, gar_klaim=gar_klaim, gar0=gar0, gar=gar, rug_tambah=rug_tambah, rug_pakai=rug_pakai,
                   prug0=prug0, prug=prug, beban_seg=beban_seg, util=util, upen=upen, fs=fs, pool=pool, gerak=gerak,
                   ovh_gerak=ovh_gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok, ovh=ovh, pung_o=pung_o, hpp_o=hpp_o,
                   hpp_dev=hpp_dev, peny_dev=peny_dev, hpp=hpp10, pool_tunai=pool_tunai,
                   ovh_tunai=pool_tunai + sum(biaya_o.values()) + sum(dukung.values()),
                   jual_engine=sum(x10['kom_am'].values()) + sum(x10['kom_perp'].values()),
                   kom_am=sum(x10['kom_am'].values()), kom_perp=sum(x10['kom_perp'].values()))

# =================================================================== lapis umum: laporan (K-40..K-104)
GA_IDS = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
          'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
          'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
def ga_akun(id_): return 'GA_' + id_.split('.')[-1].replace('_DASAR', '')
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}

def neraca_awal():
    piut = sum(s0('L1.14.PIUTANG', c=c) for c in C); ck = sum(s0('L1.14.CKPN_SALDO', c=c) for c in C)
    pers = s0('L2.E5.SALDO_BAHAN', m=SC) + sum(s0('L2.E10.SALDO_PERANGKAT', v=vv) for vv in DEV)
    op5 = sum(s0('L2.E5.ASET_KONTRAK', c=c) + s0('L2.E5.SALDO_INSENTIF', c=c) + s0('L2.E5.SALDO_SEWA_GL', c=c) for c in C)
    op10 = sum(s0('L2.E10.ASET_BELUM_TAGIH', o=o, c=c) + s0('L2.E10.ASET_BUNDEL', o=o, c=c) + s0('L2.E10.ASET_KOMISI', o=o, c=c) for (o, c) in OC)
    mka = piut - ck + pers + op5 + op10 + s0('L1.14.UM_PEMASOK') + s0('L1.12.PREPAID_SALDO')
    lop5 = sum(s0('L2.E5.SALDO_MUKA', c=c) + s0('L2.E5.SALDO_DEPOSIT', c=c) + s0('L2.E5.SALDO_PUNGUT', c=c) for c in C) + \
        sum(s0('L2.E5.SALDO_UTANG_BAGI', o=o) + s0('L2.E5.SALDO_LIAB_KONS', o=o) for o in KON)
    lop10 = sum(s0('L2.E10.SALDO_MUKA', o=o, c=c) + s0('L2.E10.SALDO_AKTIVASI', o=o, c=c) for (o, c) in OC) + \
        s0('L2.E10.SALDO_PUNGUTAN') + s0('L2.E10.SALDO_GARANSI') + s0('L2.E10.PROVISI_RUGI')
    mkl = (s0('L1.14.UTANG_BAHAN') + s0('L1.14.UTANG_LAIN') + sum(s0('L1.14.UM_PELANGGAN', c=c) for c in C) + s0('L1.12.AKRUAL')
           + sum(s0('L1.9.UTANG_THR', k=k) + s0('L1.9.UTANG_GAJI', k=k) + s0('L1.9.UTANG_BPJS', k=k) + s0('L1.9.UTANG_BONUS', k=k) for k in K)
           + s0('L1.9.LIAB_IMBALAN') + s0('L1.13.UTANG_PPH') + s0('L1.13.SALDO_PPN') + s0('L1.12.PROVISI') + lop5 + lop10)
    fa = sum(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) + s0('L1.11.ADP', a=a_) for a_ in A) + s0('L1.12.ROU', l=SEWA)
    eng = (s0('L2.E5.SALDO_PROPERTI') + sum(s0('L2.E5.SALDO_HAK', o=o) for o in KON) + s0('L2.E10.ASET_PL_DEV') + s0('L2.E10.ASET_PL_SIAP')
           + sum(s0('L2.E10.ASET_PERANGKAT', v=vv) for vv in DEV))
    aset = s0('L1.15.KAS') + mka + fa + eng + s0('L1.13.PAJAK_TANGGUHAN_SALDO')
    liab = mkl + s0('L1.12.PINJAMAN', f=KI) + s0('L1.12.PINJAMAN', f=RK) + s0('L1.12.LIAB_SEWA', l=SEWA)
    ek = s0('L1.13.MODAL') + s0('L1.13.SALDO_LABA') + s0('L1.13.AKUM_OCI')
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, pers=pers)
OPEN = neraca_awal()

R = {}
st = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
          akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'),
          ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RK),
          modal=s0('L1.13.MODAL'), prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=s0('L1.13.AKUM_OCI'),
          sl=s0('L1.13.SALDO_LABA'), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x5 = R5[t]; x10 = R10[t]; c5 = CO5[t]; c10 = CO10[t]; v5 = V5[t]; v10 = V10[t]
    internal = x5['internal'] + x10['internal']
    neto_c = {c: x5['neto_c'][c] + x10['neto_c'][c] for c in C}
    pend = sum(neto_c.values()) - internal
    hpp = c5['hpp'] + c10['hpp'] - internal
    # beban penjualan (K-40..K-44)
    unit_c = {c: v5['jual_c'][c] + sum(v10['tagih_pel'][(o, c)] for o in PK) for c in C}
    kirim = sum(unit_c[c] * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = sum(x5['jual_khusus'].values())
    dasar_tagih = {c: x5['dasar_tagih'][c] + x10['dasar_tagih'][c] for c in C}
    piut = {c: dasar_tagih[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = (kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus + c10['jual_engine'])
    # beban umum (K-45)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GA_IDS}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_beban = g('L1.12.PROVISI_BEBAN', t); prov_pakai = g('L1.12.PROVISI_PAKAI', t)
    dep_potong = sum(x5['dpp'].values())
    lain_in = g('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in + dep_potong - prov_beban - c10['rd']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny'] + sum(x5['amort_hak'].values()) + c10['am_pl'] + c10['peny_dev']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    akresi = sum(x5['akresi'].values())
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + akresi - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += g('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_tangguh = st['dta'] - dta
    lb = lsp - pph - b_tangguh
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    lk = lb + oci
    # PPN (K-80..K-82)
    dasar_ppn = {c: x5['dasar_ppn'][c] + x10['dasar_ppn'][c] for c in C}
    ppn_k = sum(dasar_ppn[c] * PKENA[c] for c in C) * TPPN
    beli_bersih = BH[t]['beli_rp'] + sum(DV[t][vv]['beli_rp'] for vv in DEV) + c10['pasokan'] - internal
    ovh_tunai = c5['ovh_tunai'] + c10['ovh_tunai']
    kom_perp = c10['kom_perp']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus + kom_perp
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_eng = x5['capex_prop'] + sum(DV[t][vv]['pengadaan'] for vv in DEV)
    ppn_m = (beli_bersih + dasar_lain + capex + ppn_eng) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - g('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    pers = BH[t]['ev'] + sum(DV[t][vv]['ev'] for vv in DEV)
    op5 = sum(x5['ak'].values()) + sum(x5['ins'].values()) + sum(x5['sewagl'].values())
    op10 = sum(x10['blm'].values()) + sum(x10['bundel'].values()) + sum(x10['kom'].values())
    lop5 = (sum(x5['muka'].values()) + sum(x5['dep'].values()) + sum(x5['pung_s'].values()) + sum(x5['ubagi'].values())
            + sum(x5['lk'].values()))
    lop10 = sum(x10['muka'].values()) + sum(x10['aktv'].values()) + x10['upung'] + c10['gar'] + c10['prug']
    um_pel = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C); um_pem = g('L1.14.UM_PEMASOK', t)
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + op5 + op10 + um_pem + PP[t]['akhir']
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lop5 + lop10
    # arus kas (K-103)
    op = lb + peny_tot + b_tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    tambah_hak = sum(x5['tambah'].values())
    pengadaan = sum(DV[t][vv]['pengadaan'] for vv in DEV)
    inv = hasil - capex - x5['capex_prop'] - tambah_hak - c10['kapital'] - pengadaan
    angs = g('L1.12.ANGSURAN', t, f=KI); cair = g('L1.12.CAIR', t, f=KI)
    fin0 = cair - angs - LS[t]['pokok'] + g('L1.13.SETOR_MODAL', t) - g('L1.13.DIVIDEN', t)
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plaf = g('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plaf - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    eng = x5['prop'] + sum(x5['hak'].values()) + c10['pl_dev'] + c10['pl_siap'] + sum(DV[t][vv]['nb'] for vv in DEV)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    div = g('L1.13.DIVIDEN', t)
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    modal = st['modal'] + g('L1.13.SETOR_MODAL', t)
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + eng + dta
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(internal=internal, neto_c=neto_c, pend=pend, hpp=hpp, unit_c=unit_c, kirim=kirim, komisi=komisi, promosi=promosi,
                listing=listing, jual_khusus=jual_khusus, dasar_tagih=dasar_tagih, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, bersama=bersama, bu=bu,
                laba_lepas=laba_lepas, prov_beban=prov_beban, prov_pakai=prov_pakai, dep_potong=dep_potong, lain_in=lain_in,
                lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki,
                bunga_rk=bunga_rk, akresi=akresi, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph,
                dta=dta, dta0=st['dta'], b_tangguh=b_tangguh, lb=lb, ukur=ukur, oci=oci, lk=lk, dasar_ppn=dasar_ppn, ppn_k=ppn_k,
                beli_bersih=beli_bersih, ovh_tunai=ovh_tunai, kom_perp=kom_perp, dasar_lain=dasar_lain, capex=capex,
                ppn_eng=ppn_eng, ppn_m=ppn_m, setor=setor, ppn0=st['ppn'], ppn_akhir=ppn_akhir, pph0=st['pph'], pph25=pph25,
                pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'],
                pers=pers, op5=op5, op10=op10, lop5=lop5, lop10=lop10, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl,
                mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, tambah_hak=tambah_hak, pengadaan=pengadaan, inv=inv,
                angs=angs, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, fa_h=fa_h, fa_ak=fa_ak, adp=adp,
                eng=eng, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], div=div, akum_oci=akum_oci, modal=modal,
                aset=aset, liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              prov=prov, dta=dta, oci=akum_oci, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('awal', 'jumlah tb_awal', sum(TB0.values())))
    for i, t in enumerate(T):
        x = R[t]; x5 = R5[t]; x10 = R10[t]; c5 = CO5[t]; c10 = CO10[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        b = BH[t]
        out.append((t, 'mutasi suku cadang Rp', b['sv'] + b['beli_rp'] - b['use_rp'] - b['ev']))
        out.append((t, 'biaya bahan tipe - pemakaian Rp', sum(b['bahan_t'].values()) - b['use_rp']))
        assert b['eq'] >= 0
        for vv in DEV:
            d = DV[t][vv]
            out.append((t, f'mutasi perangkat {vv}', d['sv'] + d['beli_rp'] - d['hpp'] - d['ev']))
            out.append((t, f'mutasi nilai buku {vv}', d['nb0'] + d['pengadaan'] - d['peny'] - d['nb']))
            assert d['eq'] >= 0
        for c in C:
            out.append((t, f'mutasi muka E5 {c}', x5['muka0'][c] + x5['terima'][c] - x5['diakui'][c] - x5['muka'][c]))
            out.append((t, f'mutasi jaminan {c}', x5['dep0'][c] + x5['dpt'][c] - x5['dpk'][c] - x5['dpp'][c] - x5['dep'][c]))
            out.append((t, f'mutasi insentif {c}', x5['ins0'][c] + x5['bayar_ins'][c] - x5['amort_ins'][c] - x5['ins'][c]))
            out.append((t, f'mutasi sewa GL {c}', x5['sewagl0'][c] + x5['selisih'][c] - x5['sewagl'][c]))
        for o in KON:
            out.append((t, f'mutasi hak {o}', x5['hak0'][o] + x5['tambah'][o] - x5['amort_hak'][o] - x5['hak'][o]))
            out.append((t, f'mutasi liab konsesi {o}', x5['lk0'][o] + x5['kew'][o] + x5['akresi'][o] - x5['bayar_kons'][o] - x5['lk'][o]))
        for k_ in OC:
            out.append((t, f'mutasi prabayar {k_}', x10['muka0'][k_] + x10['kas_muka'][k_] - x10['diakui'][k_] - x10['kdl'][k_] - x10['muka'][k_]))
            out.append((t, f'mutasi bundel {k_}', x10['bundel0'][k_] + x10['pdpt_dev'][k_] - x10['dev_tagih'][k_] - x10['real'][k_] - x10['bundel'][k_]))
            out.append((t, f'mutasi aktivasi {k_}', x10['aktv0'][k_] + x10['akt_tagih'][k_] - x10['akt_pdpt'][k_] - x10['aktv'][k_]))
            out.append((t, f'mutasi komisi {k_}', x10['kom0'][k_] + x10['kom_kap'][k_] - x10['kom_am'][k_] - x10['kom'][k_]))
        out.append((t, 'pool E5 dasar + gerak - (overhead tipe + menganggur)',
                    sum(c5['pool'].values()) + sum(c5['gerak'].values()) - sum(c5['ovh'].values()) - c5['idle']))
        out.append((t, 'SDM langsung x porsi E5 - upah tipe', c5['langsung5'] - sum(c5['upah'].values())))
        out.append((t, 'pool E10 dasar + gerak - (overhead paket + menganggur)',
                    sum(c10['pool'].values()) + sum(c10['gerak'].values()) - sum(c10['ovh'].values()) - c10['idle']))
        out.append((t, 'biaya bersama terbagi habis (SDM LANGSUNG+TL+SP+peny PABRIK)',
                    (SD[t]['LANGSUNG']['tot'] + SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] + peny_tuj(t, 'PABRIK'))
                    - (c5['langsung5'] + c5['pool'][G5[0]] + c5['pool'][G5[1]] + c5['pool'][G5[2]]
                       + c10['sdm_tek'] + c10['pool'][G10[1]] + c10['pool'][G10[2]] + c10['pool'][G10[3]])))
        out.append((t, 'biaya pasokan - penjualan internal', c10['pasokan'] - x['internal']))
        out.append((t, 'tagihan E10 = berulang(1-porsi) + realisasi - dBelum + aktivasi ditagih + perangkat ditagih',
                    sum(x10['tagih'][k_] - (x10['pasca'][k_] + x10['real'][k_] - (x10['blm'][k_] - x10['blm0'][k_])
                                             + x10['akt_tagih'][k_] + x10['dev_tagih'][k_]) for k_ in OC)))
        for tp in TP:
            v = V5[t]
            assert v['jual_t'][tp] <= v['kap'][tp] and sum(v['tagih'][(tp, c)] for c in C) <= v['kap'][tp], (t, tp)
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; v = V5[t]; c5 = CO5[t]; c10 = CO10[t]
        print('==', t)
        print(' E5 kap', {tp: float(v['kap'][tp]) for tp in TP}, 'jual', {tp: float(v['jual_t'][tp]) for tp in TP},
              'okup', round(float(v['okup']), 4), 'fs', round(float(v['fs']), 6), 'idle5', rnd(c5['idle']))
        print(' E10 tagih_o', {o: float(V10[t]['tagih_o'][o]) for o in PK}, 'util', {w: round(float(c10['util'][w]), 4) for w in SEG},
              'fs10', round(float(c10['fs']), 6), 'idle10', rnd(c10['idle']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph_s', rnd(x['pph_akhir']))
        print(' aset', rnd(x['aset']), 'liab', rnd(x['liab']), 'ek', rnd(x['ek']))
    print('neraca awal', {k_: rnd(v_) for k_, v_ in OPEN.items()})
    bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
