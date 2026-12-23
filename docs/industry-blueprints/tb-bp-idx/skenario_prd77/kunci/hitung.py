# Hitung tangan KUNCI PRD-77 (penyusun kunci), langsung dari KEBIJAKAN.md PRD-77 + masukan/ apa adanya.
# Tidak membaca registry/mesin/paket. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_prd01/hitung.py (butir bertanda † dibaca ulang); E3 dan E5 ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/PRD-77'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

# ------------------------------------------------------------------ baca masukan apa adanya
def _norm(idx):
    if not idx: return ()
    return tuple(sorted(tuple(kv.split('=', 1)) for kv in idx.split('|')))
ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault((r['id'], _norm(r['indeks'])), {})[r['periode']] = r['nilai']
SAW = {}
for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8')):
    SAW[(r['id'], _norm(r['indeks']))] = F(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}
DAYS = {r['periode']: int(r['hari_kalender']) for r in csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8'))}
ANG = list(csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')))

def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, _p=None, **kw):
    d = ISI.get((id_, _norm(ix(**kw))))
    if d is None: return None
    if _p is not None and _p in d: return d[_p]
    if '*' in d: return d['*']
    return None
def g(id_, _p=None, **kw):
    v = raw(id_, _p, **kw)
    if v is None or v == '': return F(0)
    return F(v)
def s0(id_, **kw): return SAW.get((id_, _norm(ix(**kw))), F(0))

# ------------------------------------------------------------------ dimensi
C = 'pembeli tunggal tenaga listrik'
P = 'listrik neto terkirim'
S = 'unit pembangkit'
M3 = ['bahan bakar utama', 'bahan kimia dan penolong']
B = 'abu sisa pembakaran'
J3 = 'air baku pendingin'
G3 = [a['anggota'] for a in ANG if a['dimensi'] == 'g' and a['lingkup'] == 'E3']
TT = ['kapasitas kontrak tersedia', 'energi neto terkirim']
TK, TE = TT
M5 = 'perlengkapan baca meter dan dokumen tagihan'
J5 = 'listrik kantor penagihan'
O_ = 'perjanjian jual beli tenaga listrik'
G5 = [a['anggota'] for a in ANG if a['dimensi'] == 'g' and a['lingkup'] == 'E5']
K = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
A = [a['anggota'] for a in ANG if a['dimensi'] == 'a']
ATUJ = {a['anggota']: a['atribut'].split('=')[1] for a in ANG if a['dimensi'] == 'a'}
DEPT = 'keuangan dan umum'
SEWA = 'alat angkat sewa'
KI, RK = 'kredit investasi', 'rekening koran'
assert len(G3) == 10 and len(G5) == 10

def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i < len(T) - 1 else T[i]   # K-03
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())

# ------------------------------------------------------------------ indeks (K-07, K-111) dan skenario (K-08)
IINF, IUPAH, ITAR, IBB, IEN = {}, {}, {}, {}, {}
a1 = a2 = a3 = a4 = F(1)
PBB = g('L3.PRD77.PORSI_BAHAN_BAKAR_TARIF')
for t in T:
    a1 *= 1 + g('L1.1.INFLASI', t); a2 *= 1 + g('L1.1.NAIK_UPAH', t)
    a3 *= 1 + g('L3.PRD77.ESKALASI_TARIF', t); a4 *= 1 + g('L3.PRD77.ESKALASI_BAHAN_BAKAR', t)
    IINF[t], IUPAH[t], ITAR[t], IBB[t] = a1, a2, a3, a4
    IEN[t] = (1 - PBB) * a3 + PBB * a4
SK = {t: dict(vol=g('L1.17.SKEN_VOL', t), harga=g('L1.17.SKEN_HARGA', t), bahan=g('L1.17.SKEN_BAHAN', t),
              energi=g('L1.17.SKEN_ENERGI', t), upah=g('L1.17.SKEN_UPAH', t)) for t in T}

TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); PKENA = g('L1.13.PORSI_KENA_PPN', c=C)
PORSI3 = g('L3.PRD77.PORSI_BERSAMA_E3'); PORSI5 = g('L3.PRD77.PORSI_BERSAMA_E5')

# ------------------------------------------------------------------ SDM lapis umum (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}
bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK[t]['upah'])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        upah_hb = F(0)   # K-52: semua basis BULANAN, tarif borongan kosong, tanpa shift tambahan
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap(bid): b = g(bid, t); return dasar if b == 0 else min(dasar, b)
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
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk,
                        jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar,
                        thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ aset tetap register (K-60..K-63)
FA = {t: {} for t in T}
for a_ in A:
    tuj = ATUJ[a_]; umur = int(g('L1.11.UMUR', a=a_)); sisa = g('L1.11.NILAI_SISA', a=a_)
    tgl = raw('L1.11.TGL', a=a_); siap = raw('L1.11.BULAN_SIAP', a=a_); lepas = raw('L1.11.BULAN_LEPAS', a=a_)
    harga, akum, adp = s0('L1.11.HARGA', a=a_), s0('L1.11.AKUM', a=a_), s0('L1.11.ADP', a=a_)
    assert harga == g('L1.11.HARGA_AWAL', a=a_) and akum == g('L1.11.AKUM_AWAL', a=a_)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a_),
                 peny=F(0), lepas_h=F(0), lepas_ak=F(0), hasil=F(0), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['hasil'] = g('L1.11.HASIL_JUAL', t, a=a_)
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d

# ------------------------------------------------------------------ sewa (K-64)
SW_MULAI = raw('L1.12.MULAI_SEWA', l=SEWA); SW_MASA = int(g('L1.12.MASA_SEWA', l=SEWA)); SW_R = g('L1.12.DISKONTO', l=SEWA) / 12
def pv_due(bayar): return bayar * (1 - (1 + SW_R) ** (-SW_MASA)) / SW_R * (1 + SW_R)
LS = {}
liab, rou = s0('L1.12.LIAB_SEWA', l=SEWA), s0('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0), pv=F(0))
    if mi(SW_MULAI) <= mi(t) < mi(SW_MULAI) + SW_MASA:
        bay = g('L1.12.BAYAR_SEWA', t, l=SEWA)
        d['pv'] = pv_due(bay)
        if t == SW_MULAI:
            d['tambah'] = d['pv']; liab += d['pv']; rou += d['pv']
        else:
            d['bunga'] = liab * SW_R; liab += d['bunga']
        d['bayar'] = bay; liab -= bay
        d['peny'] = d['pv'] / SW_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
SW_TUJ = raw('L1.12.TUJUAN_SEWA', l=SEWA)

# ------------------------------------------------------------------ biaya dibayar di muka (K-65)
PP = {}
pre0 = s0('L1.12.PREPAID_SALDO'); pre = pre0; MASA = int(g('L1.12.MASA_MANFAAT'))
sisa_open = pre0
byr = {t: g('L1.12.PREPAID_BAYAR', t) for t in T}
for t in T:
    a_open = min(pre0 / MASA, sisa_open); sisa_open -= a_open
    amort = a_open + sum(byr[tb] / MASA for tb in T if byr[tb] and mi(tb) <= mi(t) < mi(tb) + MASA)
    PP[t] = dict(awal=pre, bayar=byr[t], amort=amort, akhir=pre + byr[t] - amort, a_open=a_open)
    pre = PP[t]['akhir']

def peny_tuj(t, tuj):
    v = sum(FA[t][a_]['peny'] for a_ in A if ATUJ[a_] == tuj)
    if SW_TUJ == tuj: v += LS[t]['peny']
    return v

# ================================================================== E3 PEMBANGKITAN
E3 = {t: {} for t in T}
KWH = {t: g('L3.PRD77.KWH_DIMINTA', t, p=P, c=C) for t in T}
REND = 1 - g('L3.PRD77.PEMAKAIAN_SENDIRI_PCT', p=P, s=S)
KOEF_ABU = g('L2.E3.KOEF_IKUTAN', p=P, b=B, s=S)
JMU = g('L3.PRD77.JAM_MESIN_PER_KWH', p=P, s=S); JOU = g('L2.E3.JAM_ORANG_UNIT', p=P, s=S)
RESEP = {'bahan bakar utama': g('L3.PRD77.HEAT_RATE_BRUTO', p=P), 'bahan kimia dan penolong': g('L3.PRD77.PAKAI_PENOLONG', p=P)}
for i, t in enumerate(T):
    D = DAYS[t]
    vol = KWH[t] * (1 + SK[t]['vol'])                        # K-10, K-23
    hari_henti = sum(g('L3.PRD77.HARI_HENTI_OVERHAUL', t, t=tp) for tp in TT)
    henti_tot = hari_henti / D + g('L3.PRD77.HENTI_PAKSA_PCT', t, s=S)     # K-20
    hk = D - g('L1.1.HARI_LIBUR', t)
    jam_tersedia = hk * g('L3.PRD77.SHIFT_OPS', t, s=S) * g('L3.PRD77.JAM_SHIFT_OPS', t, s=S) * g('L3.PRD77.LINI_UNIT', t, s=S) * (1 - henti_tot)
    uin = vol / REND                                         # K-21
    abu = uin * KOEF_ABU
    jm = uin * JMU; jo = uin * JOU                           # K-22
    util = jm / jam_tersedia if jam_tersedia else F(0)
    fs = min(F(1), util / g('L3.PRD77.KAP_NORMAL_PEMBANGKIT', t))    # K-31
    E3[t] = dict(vol=vol, hari_henti=hari_henti, henti_tot=henti_tot, jam_tersedia=jam_tersedia, uin=uin, abu=abu,
                 jm=jm, jo=jo, util=util, fs=fs, kap_masuk=jam_tersedia * g('L3.PRD77.KAP_JAM_UNIT', t, s=S))

# bahan (K-24..K-27)
def pakai3(t, m): return E3[t]['uin'] * RESEP[m] * (1 + g('L3.PRD77.SUSUT_OPNAME_PCT', t, m=m))
BH3 = {t: {} for t in T}
for m in M3:
    sq, sv = s0('L2.E3.STOK_UNIT', m=m), s0('L2.E3.SALDO_BAHAN', m=m)
    for i, t in enumerate(T):
        use = pakai3(t, m); use_n = pakai3(nxt(i), m)
        target = use_n * g('L3.PRD77.HARI_STOK_BAHAN', t, m=m) / DAYS[t]
        beli = max(F(0), use + target - sq)
        h = g('L3.PRD77.HARGA_KONTRAK_BAHAN', t, m=m) * (1 - g('L3.PRD77.POTONGAN_MUTU_PCT', t, m=m)) * (1 + SK[t]['bahan'])
        beli_rp = beli * h
        avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
        use_rp = use * avg
        BH3[t][m] = dict(sq=sq, sv=sv, use=use, use_std=E3[t]['uin'] * RESEP[m], use_n=use_n, target=target, beli=beli, h=h,
                         beli_rp=beli_rp, avg=avg, use_rp=use_rp, eq=sq + beli - use, ev=sv + beli_rp - use_rp)
        sq, sv = sq + beli - use, sv + beli_rp - use_rp

# abu (K-15, K-23a, K-23b)
IK = {}
su, sv = s0('L2.E3.STOK_IKUTAN_UNIT', b=B), s0('L2.E3.SALDO_IKUTAN', b=B)
for i, t in enumerate(T):
    harga = g('L2.E3.HARGA_IKUTAN', t, b=B) * (1 + SK[t]['harga'])
    olah_pct = g('L2.E3.BIAYA_IKUTAN_PCT', t, b=B)
    nrv = harga * (1 - olah_pct)
    bentuk = E3[t]['abu']; bentuk_n = E3[nxt(i)]['abu']
    masuk = bentuk * nrv
    target = bentuk_n * g('L2.E3.DIO_IKUTAN', t, b=B) / DAYS[t]
    ju = max(F(0), su + bentuk - target)
    avg = (sv + masuk) / (su + bentuk) if (su + bentuk) else F(0)
    hpp = ju * avg; pdpt = ju * harga; olah = pdpt * olah_pct
    IK[t] = dict(su=su, sv=sv, harga=harga, nrv=nrv, bentuk=bentuk, bentuk_n=bentuk_n, masuk=masuk, target=target, ju=ju,
                 avg=avg, hpp=hpp, pdpt=pdpt, olah=olah, eu=su + bentuk - ju, ev=sv + masuk - hpp)
    su, sv = su + bentuk - ju, sv + masuk - hpp

# kekurangan ambil-atau-bayar (K-17a), komponen utama (K-17b), provisi pembongkaran (K-17c)
TOP = {}
for t in T:
    hf = BH3[t]['bahan bakar utama']['h']
    kurang_q = max(F(0), g('L3.PRD77.MIN_BELI_BAHAN_BAKAR', t) - BH3[t]['bahan bakar utama']['beli'])
    rp = kurang_q * hf
    TOP[t] = dict(q=kurang_q, h=hf, rp=rp, utang=rp * g('L3.PRD77.HARI_BAYAR_TOP', t) / DAYS[t])
KOMP = {}
saldo = s0('L2.E3.SALDO_ASET_LAIN')
for t in T:
    tambah = g('L3.PRD77.KOMPONEN_UTAMA_DIGANTI', t)
    hapus = g('L3.PRD77.PENGHAPUSAN_KOMPONEN', t)
    su_ = g('L3.PRD77.SISA_UMUR_KOMPONEN', t)
    rutin = saldo / su_ if su_ else F(0)
    depl = rutin + hapus
    KOMP[t] = dict(awal=saldo, tambah=tambah, hapus=hapus, rutin=rutin, depl=depl, akhir=saldo + tambah - depl, sisa=su_)
    saldo = KOMP[t]['akhir']
PROV = {}
saldo = s0('L2.E3.SALDO_PROVISI_LAIN')
for t in T:
    est = g('L3.PRD77.ESTIMASI_BONGKAR_NK', t); sb = g('L3.PRD77.SISA_BULAN_UMUR_PEMBANGKIT', t)
    tambah = max(F(0), est - saldo) / sb if sb else F(0)
    akresi = saldo * g('L3.PRD77.DISKONTO_BONGKAR', t) / 12
    bayar = g('L3.PRD77.BONGKAR_DIBAYAR', t)
    PROV[t] = dict(awal=saldo, est=est, sb=sb, tambah=tambah, akresi=akresi, bayar=bayar, akhir=saldo + tambah + akresi - bayar)
    saldo = PROV[t]['akhir']

# pool, upah, biaya produksi, beban pokok E3 (K-28..K-37)
POOL3_DASAR_ID = {'listrik pabrik': 'L2.E3.POOL_LISTRIK_DASAR', 'air dan utilitas': 'L3.PRD77.AIR_UTILITAS',
                  'pemeliharaan mesin': 'L3.PRD77.PEML_MESIN_KONTRAK', 'pemeliharaan bangunan': 'L3.PRD77.PEML_BANGUNAN',
                  'keamanan dan rumah tangga': 'L3.PRD77.KEAMANAN_PEMBANGKIT',
                  'pemantauan emisi dan laboratorium': 'L3.PRD77.PEMANTAUAN_EMISI', 'asuransi pembangkit': 'L3.PRD77.ASURANSI_PEMBANGKIT'}
POOL3_DASAR_ID['listrik pembangkit'] = POOL3_DASAR_ID.pop('listrik pabrik')
CO3 = {}
for t in T:
    I = IINF[t]; e = E3[t]; se = SK[t]['energi']
    energi = e['uin'] * g('L2.E3.ENERGI_UNIT', t, p=P, s=S, j=J3) * g('L2.E3.HARGA_ENERGI', t, j=J3) * I * (1 + se)   # K-28
    peny_pabrik = peny_tuj(t, 'PABRIK')
    pool = {G3[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI3, G3[1]: SD[t]['STAF_PABRIK']['tot'] * PORSI3,
            G3[2]: peny_pabrik * PORSI3}
    for gg in G3[3:]:
        pool[gg] = g(POOL3_DASAR_ID[gg], t) * I * (1 + (se if gg == 'listrik pembangkit' else 0))
    gerak = {G3[3]: g('L2.E3.POOL_LISTRIK_TARIF', t) * e['jm'] * I * (1 + se),
             G3[4]: g('L2.E3.POOL_AIR_TARIF', t) * e['jm'] * I,
             G3[5]: g('L2.E3.POOL_PEML_MESIN_TARIF', t) * e['jm'] * I}
    gerak_tot = sum(gerak.values())
    basis = {}
    for gg in G3:
        if gg in (G3[0], G3[1], G3[7]): basis[gg] = e['jo']
        elif gg == G3[6]: basis[gg] = g('L2.E3.LUAS_PRODUK', t, p=P)
        elif gg == G3[8]: basis[gg] = e['vol']
        else: basis[gg] = e['jm']
    var = {gg: pool[gg] * g('L2.E3.POOL_VAR_PCT', t, g=gg) for gg in G3}
    tet = {gg: pool[gg] - var[gg] for gg in G3}
    serap = {gg: tet[gg] * e['fs'] for gg in G3}
    idle = sum(tet[gg] - serap[gg] for gg in G3) + sum(var[gg] + serap[gg] for gg in G3 if basis[gg] == 0)
    alok = {gg: (var[gg] + serap[gg]) if basis[gg] != 0 else F(0) for gg in G3}   # satu produk: porsi basis = 1
    ovh_alok = sum(alok.values()); ovh = ovh_alok + gerak_tot
    upah = SD[t]['LANGSUNG']['tot'] * PORSI3                                        # K-33
    bahan_m = {m: BH3[t][m]['use'] * BH3[t][m]['avg'] for m in M3}
    bahan = sum(bahan_m.values())
    kredit = IK[t]['masuk']                                                         # K-23a
    biaya = bahan + upah + energi + ovh - kredit                                    # K-34
    hpp_listrik = biaya                                                             # K-35 (stok jadi nol)
    hpp3 = hpp_listrik + idle + IK[t]['hpp'] + KOMP[t]['depl'] + PROV[t]['tambah'] + TOP[t]['rp']   # K-37
    tunai = sum(pool[gg] for gg in G3[3:]) + gerak_tot                              # pool 4-10 + bertarif
    CO3[t] = dict(energi=energi, pool=pool, gerak=gerak, gerak_tot=gerak_tot, basis=basis, var=var, tet=tet, serap=serap,
                  idle=idle, alok=alok, ovh_alok=ovh_alok, ovh=ovh, upah=upah, bahan_m=bahan_m, bahan=bahan, kredit=kredit,
                  biaya=biaya, hpp_listrik=hpp_listrik, hpp=hpp3, ovh_tunai=tunai + energi, pool_tunai=tunai,
                  beli=sum(BH3[t][m]['beli_rp'] for m in M3), peny_pabrik=peny_pabrik)

# ================================================================== E5 PERJANJIAN
E5 = {}
for t in T:
    D = DAYS[t]; v = SK[t]['vol']; h = SK[t]['harga']
    def hh(tp): return g('L3.PRD77.HARI_HENTI_OVERHAUL', t, t=tp)
    def tutup(tp): return g('L3.PRD77.MW_TUTUP_OVERHAUL', t, t=tp)
    fis = {TK: g('L3.PRD77.KAP_KONTRAK_TERBUKTI', t), TE: g('L3.PRD77.KAP_NETO_TERPASANG', t)}
    jam = {tp: g('L3.PRD77.JAM_PER_HARI', t, t=tp) for tp in TT}
    ut = {tp: fis[tp] - tutup(tp) for tp in TT}                                    # K-120
    hj = {tp: D - hh(tp) for tp in TT}
    kap = {tp: ut[tp] * hj[tp] * jam[tp] for tp in TT}
    luas = {tp: ut[tp] * g('L2.E5.LUAS_UNIT', t, t=tp) for tp in TT}
    perm = {TK: fis[TK] * D * jam[TK] * (1 + v), TE: KWH[t] * (1 + v)}               # K-121
    jual = {tp: (perm[tp] * min(F(1), kap[tp] / perm[tp]) if perm[tp] else F(0)) for tp in TT}
    tolak = {tp: perm[tp] - jual[tp] for tp in TT}
    okup = (jual[TK] + jual[TE]) / (kap[TK] + kap[TE])
    tagih = {TK: jual[TK], TE: max(jual[TE], g('L3.PRD77.TOP_KWH_MINIMUM', t, c=C))}  # K-122
    tarif_k = g('L3.PRD77.TARIF_KAPASITAS_DASAR', t, c=C) * ITAR[t] * (1 - g('L3.PRD77.PORSI_JAMINAN', t, o=O_))   # K-111
    tarif_e = g('L3.PRD77.TARIF_ENERGI_DASAR', t, c=C) * IEN[t]
    tarif = {TK: tarif_k, TE: tarif_e}
    kot = {tp: tagih[tp] * tarif[tp] * (1 + h) for tp in TT}                        # K-113
    pot = {TK: kot[TK] * g('L3.PRD77.DENDA_KETERSEDIAAN_PCT', t, c=C), TE: F(0)}    # K-114
    kl = {tp: (kot[tp] - pot[tp]) * g('L3.PRD77.SENGKETA_PCT', t, t=tp, c=C) for tp in TT}   # K-115
    neto = {tp: kot[tp] - pot[tp] - kl[tp] for tp in TT}                            # K-116
    neto_c = sum(neto.values())
    aset_kontrak = neto_c * g('L3.PRD77.HARI_BELUM_BERNOTA', t, c=C) / D            # K-117
    jo = {tp: jual[tp] * g('L2.E5.JAM_ORANG_UNIT', t, t=tp) for tp in TT}           # K-123
    ja = {tp: jual[tp] * g('L2.E5.JAM_ALAT_UNIT', t, t=tp) for tp in TT}
    en = {tp: jual[tp] * g('L2.E5.ENERGI_UNIT', t, t=tp, j=J5) * g('L2.E5.HARGA_ENERGI', t, j=J5) * IINF[t] * (1 + SK[t]['energi']) for tp in TT}   # K-128
    E5[t] = dict(fis=fis, ut=ut, hj=hj, kap=kap, luas=luas, perm=perm, jual=jual, tolak=tolak, okup=okup, tagih=tagih,
                 tarif=tarif, kot=kot, pot=pot, kl=kl, neto=neto, neto_c=neto_c, aset_kontrak=aset_kontrak, jo=jo, ja=ja, en=en)

# perlengkapan (K-124, K-126, K-127)
def pakai5(t): return {tp: E5[t]['jual'][tp] * g('L2.E5.RESEP_UNIT', t, t=tp, m=M5) for tp in TT}
BH5 = {}
sq, sv = s0('L2.E5.STOK_UNIT', m=M5), s0('L2.E5.SALDO_BAHAN', m=M5)
for i, t in enumerate(T):
    up = pakai5(t); use = sum(up.values()); use_n = sum(pakai5(nxt(i)).values())
    target = use_n * g('L2.E5.DIO_BAHAN', t, m=M5) / DAYS[t]
    beli = max(F(0), use + target - sq)
    hrg = (g('L2.E5.HARGA_LOKAL', t, m=M5) + g('L2.E5.HARGA_USD', t, m=M5) * g('L1.1.KURS', t)) * (1 + SK[t]['bahan'])
    beli_rp = beli * hrg
    avg = (sv + beli_rp) / (sq + beli) if (sq + beli) else F(0)
    BH5[t] = dict(sq=sq, sv=sv, use_t=up, use=use, use_n=use_n, target=target, beli=beli, h=hrg, beli_rp=beli_rp, avg=avg,
                  use_rp=use * avg, bahan_t={tp: up[tp] * avg for tp in TT}, eq=sq + beli - use, ev=sv + beli_rp - use * avg)
    sq, sv = BH5[t]['eq'], BH5[t]['ev']

# pool E5, upah, beban pokok per tipe (K-129..K-134)
POOL5_ID = {G5[3]: 'L2.E5.POOL_LISTRIK_DASAR', G5[4]: 'L2.E5.POOL_AIR_DASAR', G5[5]: 'L2.E5.POOL_PEML_ALAT_DASAR',
            G5[6]: 'L2.E5.POOL_PEML_BANG_DASAR', G5[7]: 'L2.E5.POOL_KEBERSIHAN_DASAR', G5[8]: 'L2.E5.POOL_MUTU_DASAR',
            G5[9]: 'L2.E5.POOL_ASURANSI_DASAR'}
CO5 = {}
for t in T:
    I = IINF[t]; e = E5[t]; se = SK[t]['energi']
    pool = {G5[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PORSI5, G5[1]: SD[t]['STAF_PABRIK']['tot'] * PORSI5,
            G5[2]: peny_tuj(t, 'PABRIK') * PORSI5}
    for gg in G5[3:]:
        pool[gg] = g(POOL5_ID[gg], t) * I * (1 + (se if gg == G5[3] else 0))
    ja_tot = sum(e['ja'].values()); jual_tot = sum(e['jual'].values())
    gerak = {G5[3]: g('L2.E5.POOL_LISTRIK_TARIF', t) * ja_tot * I * (1 + se),
             G5[4]: g('L2.E5.POOL_AIR_TARIF', t) * jual_tot * I,
             G5[5]: g('L2.E5.POOL_PEML_ALAT_TARIF', t) * ja_tot * I}
    gerak_t = {tp: gerak[G5[3]] * e['ja'][tp] / ja_tot + gerak[G5[5]] * e['ja'][tp] / ja_tot + gerak[G5[4]] * e['jual'][tp] / jual_tot for tp in TT}
    basis = {}
    for gg in G5:
        if gg in (G5[0], G5[1]): basis[gg] = e['jo']
        elif gg in (G5[4], G5[8]): basis[gg] = e['jual']
        elif gg in (G5[6], G5[7]): basis[gg] = e['luas']
        else: basis[gg] = e['ja']
    var = {gg: pool[gg] * g('L2.E5.POOL_VAR_PCT', t, g=gg) for gg in G5}
    tet = {gg: pool[gg] - var[gg] for gg in G5}
    fs = min(F(1), e['okup'] / g('L3.PRD77.UTIL_NORMAL', t))                      # K-131
    serap = {gg: tet[gg] * fs for gg in G5}
    idle = sum(tet[gg] - serap[gg] for gg in G5)
    alok = {tp: {} for tp in TT}
    for gg in G5:
        bt = sum(basis[gg].values())
        if bt == 0:
            idle += var[gg] + serap[gg]
            for tp in TT: alok[tp][gg] = F(0)
        else:
            for tp in TT: alok[tp][gg] = (var[gg] + serap[gg]) * basis[gg][tp] / bt
    jo_tot = sum(e['jo'].values())
    upah = {tp: SD[t]['LANGSUNG']['tot'] * PORSI5 * e['jo'][tp] / jo_tot for tp in TT}   # K-133
    ovh = {tp: sum(alok[tp].values()) + gerak_t[tp] for tp in TT}                        # K-132
    hpp_t = {tp: BH5[t]['bahan_t'][tp] + upah[tp] + e['en'][tp] + ovh[tp] for tp in TT}  # K-134
    tunai = sum(pool[gg] for gg in G5[3:]) + sum(gerak.values())
    CO5[t] = dict(pool=pool, gerak=gerak, gerak_t=gerak_t, basis=basis, var=var, tet=tet, fs=fs, serap=serap, idle=idle,
                  alok=alok, upah=upah, ovh=ovh, hpp_t=hpp_t, pool_tunai=tunai, energi=sum(e['en'].values()),
                  ovh_tunai=tunai + sum(e['en'].values()), beli=BH5[t]['beli_rp'])

# konstruksi dan perjanjian (K-141..K-145) — bunga dikapitalisasi butuh bunga pinjaman, dihitung di loop lapis umum
PJ0 = dict(hak=s0('L2.E5.SALDO_HAK', o=O_), piut=s0('L2.E5.SALDO_PIUT_KONS', o=O_), ukon=s0('L2.E5.UTANG_KONTRAKTOR', o=O_))
PJ = {}

# ================================================================== LAPIS UMUM: laba rugi, kas, neraca
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR',
         'L1.10.PERJALANAN_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR',
         'L1.10.PEML_KANTOR_DASAR', 'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']

def per(id_, t, **kw): return g(id_, t, **kw)   # nilai bulan itu; nol bila bulan itu tidak diisi

O = dict(kas=s0('L1.15.KAS'), piut=s0('L1.14.PIUTANG', c=C), ckpn=s0('L1.14.CKPN_SALDO', c=C),
         akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'),
         ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RK),
         modal=s0('L1.13.MODAL'), sl=s0('L1.13.SALDO_LABA'), oci=s0('L1.13.AKUM_OCI'), prov=s0('L1.12.PROVISI'),
         dtax=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), kasb=s0('L1.12.KAS_DIBATASI_LAIN'), prepaid=s0('L1.12.PREPAID_SALDO'),
         ug={k: s0('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: s0('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: s0('L1.9.UTANG_THR', k=k) for k in K}, bon={k: s0('L1.9.UTANG_BONUS', k=k) for k in K},
         pers3=sum(s0('L2.E3.SALDO_BAHAN', m=m) for m in M3), abu=s0('L2.E3.SALDO_IKUTAN', b=B), pers5=s0('L2.E5.SALDO_BAHAN', m=M5),
         akon=s0('L2.E5.ASET_KONTRAK', c=C), komp=s0('L2.E3.SALDO_ASET_LAIN'), provb=s0('L2.E3.SALDO_PROVISI_LAIN'),
         utop=s0('L2.E3.SALDO_UTANG_ROYALTI'))

def mk_open():
    mka = (O['piut'] - O['ckpn'] + O['pers3'] + O['abu'] + O['pers5'] + O['akon'] + PJ0['piut'] + O['prepaid'])
    mkl = (O['ub'] + O['ul'] + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) + sum(O['ubp'].values())
           + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + O['provb'] + O['utop'] + PJ0['ukon'])
    fa = sum(s0('L1.11.HARGA', a=a_) - s0('L1.11.AKUM', a=a_) + s0('L1.11.ADP', a=a_) for a_ in A)
    aset = O['kas'] + mka + fa + s0('L1.12.ROU', l=SEWA) + O['komp'] + PJ0['hak'] + O['dtax'] + O['kasb']
    liab = mkl + O['ki'] + O['rk'] + s0('L1.12.LIAB_SEWA', l=SEWA)
    ek = O['modal'] + O['sl'] + O['oci']
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=ek, fa=fa)
OPEN = mk_open()

R = {}
st = dict(kas=O['kas'], piut=O['piut'], ckpn=O['ckpn'], akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'], ppn=O['ppn'],
          pph=O['pph'], ki=O['ki'], rk=O['rk'], sl=O['sl'], oci=O['oci'], prov=O['prov'], dtax=O['dtax'], kasb=O['kasb'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0),
          hak=PJ0['hak'], fin=PJ0['piut'], ukon=PJ0['ukon'], utop=O['utop'], akon=O['akon'])
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
RUGI_FISKAL = g('L1.13.RUGI_FISKAL_AWAL')

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e5 = E5[t]
    # ---- pinjaman: bunga dari saldo akhir bulan lalu (K-70, K-71)
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    bunga_pinj = bunga_ki + bunga_rk
    # ---- perjanjian (K-141..K-145)
    bk = per('L3.PRD77.BIAYA_KONSTRUKSI_EPC', t, o=O_)
    margin = g('L3.PRD77.MARGIN_KONSTRUKSI', t, o=O_)
    pk = bk * (1 + margin)
    pk_c = pk * g('L3.PRD77.PORSI_KANAL_KONSTRUKSI', t, c=C)
    tagihan_kon = bk * (1 + TPPN * PMASUK)
    ukon_hari = tagihan_kon * g('L3.PRD77.HARI_UTANG_KONTRAKTOR', t) / D
    ukon = min(ukon_hari, st['ukon'] + tagihan_kon)   # revisi 11, K-141: paling besar saldo awal + tagihan bulan itu
    pj = g('L3.PRD77.PORSI_JAMINAN', t, o=O_)
    fin_tambah = pk * pj
    fin_bunga = st['fin'] * g('L3.PRD77.SUKU_BUNGA_IMPLISIT', t, o=O_) / 12
    terima = pj * g('L3.PRD77.TARIF_KAPASITAS_DASAR', t, c=C) * ITAR[t] * e5['tagih'][TK]
    fin_akhir = st['fin'] + fin_tambah + fin_bunga - terima
    bkap = min(st['hak'] * g('L3.PRD77.TARIF_BUNGA_KAPITAL', t, o=O_) / 12, bunga_pinj)
    hak_tambah = pk * (1 - pj) + bkap
    lalin = (e5['jual'][TK] + e5['jual'][TE]) * g('L3.PRD77.PORSI_ENERGI_PERJANJIAN', t, o=O_)
    pgl = g('L3.PRD77.PORSI_GARIS_LURUS_HAK', t, o=O_)
    sbl = per('L3.PRD77.SISA_BULAN_PERJANJIAN', t, o=O_); sll = per('L3.PRD77.SISA_ENERGI_PROYEKSI', t, o=O_)
    f_gl = 1 / sbl if sbl else F(0)
    f_ll = min(F(1), lalin / sll) if sll else F(0)
    amort = (st['hak'] + hak_tambah) * (pgl * f_gl + (1 - pgl) * f_ll)
    hak_akhir = st['hak'] + hak_tambah - amort
    PJ[t] = dict(ukon_hari=ukon_hari, ukon_batas=st['ukon'] + tagihan_kon, bk=bk, pk=pk, pk_c=pk_c, ukon=ukon, ukon0=st['ukon'], fin0=st['fin'], fin_tambah=fin_tambah, fin_bunga=fin_bunga,
                 terima=terima, fin=fin_akhir, hak0=st['hak'], bkap=bkap, hak_tambah=hak_tambah, lalin=lalin, f_gl=f_gl, f_ll=f_ll,
                 amort=amort, hak=hak_akhir, ecl=fin_akhir * g('L3.PRD77.ECL_PCT', t), sbl=sbl, sll=sll, pgl=pgl)
    hpp5 = sum(CO5[t]['hpp_t'].values()) + CO5[t]['idle'] + bk + amort                 # K-137
    # ---- pendapatan (K-100)
    neto_c = e5['neto_c']
    abu = IK[t]['pdpt']
    pend = neto_c + pk_c + abu
    hpp3 = CO3[t]['hpp']
    hpp = hpp3 + hpp5
    # ---- beban penjualan (K-40..K-44, K-90)
    vol_c = E3[t]['vol'] + sum(e5['jual'].values())
    kirim = vol_c * g('L1.8.KIRIM_UNIT', t, c=C)
    komisi = (neto_c + pk_c) * g('L1.8.KOMISI_PCT', t, c=C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = per('L1.8.LISTING', t, c=C)
    olah = IK[t]['olah']
    piut = neto_c * (1 + PKENA * TPPN) * g('L1.14.DSO', t, c=C) / D
    ckpn = piut * g('L1.14.CKPN_PCT', t, c=C)
    bck = ckpn - st['ckpn']
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + olah
    # ---- beban umum (K-45)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = per('L1.9.IMBALAN_KERJA', t)
    jasa = per('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + jasa
    # ---- lain-lain, laba usaha, keuangan
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    lain_in = per('L1.15.LAIN_LAIN', t)
    prov_beban = per('L1.12.PROVISI_BEBAN', t)
    lain = laba_lepas + lain_in - prov_beban + PJ[t]['fin_bunga']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny'] + KOMP[t]['depl'] + amort
    pdpt_bunga = per('L1.15.PDPT_BUNGA', t)
    keu = bunga_pinj + LS[t]['bunga'] + PROV[t]['akresi'] - bkap - pdpt_bunga
    lsp = ebit - keu
    # ---- pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += per('L1.13.KOREKSI', t)
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL
    pph_ytd = max(F(0), pkp) * g('L1.13.TARIF_PPH', t)
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dtax = per('L1.13.PAJAK_TANGGUHAN_SALDO', t)
    beban_dtax = st['dtax'] - dtax
    lb = lsp - pph - beban_dtax
    ukur = per('L1.9.UKUR_ULANG', t)
    oci = -ukur
    # ---- PPN (K-80..K-82)
    ppn_k = (neto_c * PKENA + abu) * TPPN
    beli_b = CO3[t]['beli'] + CO5[t]['beli']
    ovh_tunai = CO3[t]['ovh_tunai'] + CO5[t]['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + olah
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    dasar_engine = KOMP[t]['tambah'] + bk
    ppn_m = (beli_b + dasar_lain + capex + dasar_engine) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = per('L1.13.PPH25', t); pph29 = per('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # ---- modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    pesangon = per('L1.9.BAYAR_PESANGON', t)
    imb = st['imb'] + imbal - pesangon + ukur
    prov = st['prov'] + prov_beban - per('L1.12.PROVISI_PAKAI', t)
    pers3 = sum(BH3[t][m]['ev'] for m in M3); pers_abu = IK[t]['ev']; pers5 = BH5[t]['ev']
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = piut - ckpn + pers3 + pers_abu + pers5 + e5['aset_kontrak'] + fin_akhir + PP[t]['akhir']
    mkl = (ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov
           + PROV[t]['akhir'] + TOP[t]['utang'] + ukon)
    # ---- arus kas (K-103)
    op = lb + peny_tot + beban_dtax - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    kasb = per('L1.12.KAS_DIBATASI_LAIN', t)
    inv = hasil - capex - KOMP[t]['tambah'] - hak_tambah - (kasb - st['kasb'])
    angs = per('L1.12.ANGSURAN', t, f=KI); cair = per('L1.12.CAIR', t, f=KI)
    setor_modal = per('L1.13.SETOR_MODAL', t); div = per('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    kmin = g('L1.12.KAS_MIN', t); plafon = g('L1.12.PLAFON', t, f=RK)
    rv = min(kmin - kas_pre, plafon - st['rk']) if kas_pre < kmin else -min(kas_pre - kmin, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # ---- kas metode langsung (pemeriksaan independen)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    masuk = (neto_c * (1 + PKENA * TPPN) - (piut - st['piut']) - (e5['aset_kontrak'] - st['akon']) + abu * (1 + TPPN) + terima + hasil + pdpt_bunga + lain_in
             + max(F(0), rv) + cair + setor_modal - min(F(0), kasb - st['kasb']))
    keluar = (beli_b * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul']) - (akr - st['akr'])
              + komisi + sdm_kas + pesangon + PP[t]['bayar'] + capex * (1 + TPPN * PMASUK) + LS[t]['bayar'] + bunga_pinj + angs
              + setor + pph25 + pph29 + div + jasa + max(F(0), -rv) + per('L1.12.PROVISI_PAKAI', t)
              + TOP[t]['rp'] - (TOP[t]['utang'] - st['utop']) + PROV[t]['bayar']
              + bk * (1 + TPPN * PMASUK) - (ukon - st['ukon']) + KOMP[t]['tambah'] * (1 + TPPN * PMASUK)
              + max(F(0), kasb - st['kasb']))
    kas_langsung = st['kas'] + masuk - keluar
    # ---- neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + KOMP[t]['akhir'] + hak_akhir + dtax + kasb
    liab = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + setor_modal + sl + akum_oci
    R[t] = dict(neto_c=neto_c, pk_c=pk_c, abu=abu, pend=pend, hpp3=hpp3, hpp5=hpp5, hpp=hpp, vol_c=vol_c, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, olah=olah, piut=piut, ckpn=ckpn, ckpn0=st['ckpn'], piut0=st['piut'], bck=bck,
                peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum, imbal=imbal, jasa=jasa, bu=bu,
                laba_lepas=laba_lepas, lain_in=lain_in, prov_beban=prov_beban, lain=lain, ebit=ebit, peny_reg=peny_reg,
                peny_tot=peny_tot, ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, bunga_pinj=bunga_pinj,
                pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, pkp=pkp, pph_ytd=pph_ytd, pph=pph, dtax=dtax, dtax0=st['dtax'],
                beban_dtax=beban_dtax, lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b,
                ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex, dasar_engine=dasar_engine, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, pesangon=pesangon, imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'], pers3=pers3,
                pers_abu=pers_abu, pers5=pers5, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'],
                mkl0=prev['mkl'], op=op, hasil=hasil, kasb=kasb, kasb0=st['kasb'], inv=inv, angs=angs, cair=cair, div=div,
                fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, ki=ki, rk=rk, ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], aset=aset, liab=liab,
                ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas, masuk=masuk,
                keluar=keluar, kmin=kmin)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk,
              sl=sl, oci=akum_oci, prov=prov, dtax=dtax, kasb=kasb, ug={k: SD[t][k]['ug'] for k in K},
              ubp={k: SD[t][k]['ub'] for k in K}, hak=hak_akhir, fin=fin_akhir, ukon=ukon, utop=TOP[t]['utang'], akon=e5['aset_kontrak'])
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('2026-12', 'neraca pembuka aset - liab - ekuitas', OPEN['aset'] - OPEN['liab'] - OPEN['ek']),
           ('2026-12', 'tb_awal jumlah', sum(TB0.values()))]
    for t in T:
        x = R[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        c3 = CO3[t]
        out.append((t, 'E3 pool dasar - (alokasi + menganggur)', sum(c3['pool'].values()) - c3['ovh_alok'] - c3['idle']))
        out.append((t, 'E3 kredit abu - nilai masuk persediaan abu', c3['kredit'] - IK[t]['masuk']))
        c5 = CO5[t]
        out.append((t, 'E5 pool dasar - (alokasi + menganggur)',
                    sum(c5['pool'].values()) - sum(sum(c5['alok'][tp].values()) for tp in TT) - c5['idle']))
        out.append((t, 'E5 bertarif - alokasi bertarif', sum(c5['gerak'].values()) - sum(c5['gerak_t'].values())))
        out.append((t, 'SDM LANGSUNG x porsi - upah E3 - upah E5',
                    SD[t]['LANGSUNG']['tot'] * (PORSI3 + PORSI5) - c3['upah'] - sum(c5['upah'].values())))
        for m in M3:
            h = BH3[t][m]; out.append((t, f'mutasi {m}', h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']))
        k_ = KOMP[t]; out.append((t, 'mutasi komponen', k_['awal'] + k_['tambah'] - k_['depl'] - k_['akhir']))
        p_ = PROV[t]; out.append((t, 'mutasi provisi', p_['awal'] + p_['tambah'] + p_['akresi'] - p_['bayar'] - p_['akhir']))
        j_ = PJ[t]; out.append((t, 'mutasi aset keuangan', j_['fin0'] + j_['fin_tambah'] + j_['fin_bunga'] - j_['terima'] - j_['fin']))
        out.append((t, 'mutasi hak', j_['hak0'] + j_['hak_tambah'] - j_['amort'] - j_['hak']))
        out.append((t, 'mutasi abu', IK[t]['sv'] + IK[t]['masuk'] - IK[t]['hpp'] - IK[t]['ev']))
    return out

if __name__ == '__main__':
    for t in T:
        e = E3[t]; x = R[t]; e5 = E5[t]
        print('==', t)
        print(' E3 vol', float(e['vol']), 'uin', round(float(e['uin'])), 'jt', float(e['jam_tersedia']), 'util', round(float(e['util']), 5), 'fs', round(float(e['fs']), 5))
        for m in M3:
            h = BH3[t][m]; print('  ', m, 'pakai', round(float(h['use'])), 'beli', round(float(h['beli'])), 'avg', round(float(h['avg']), 2), 'akhir', round(float(h['eq'])))
        print('  abu bentuk', round(float(IK[t]['bentuk']), 2), 'jual', round(float(IK[t]['ju']), 2), 'top', rnd(TOP[t]['rp']))
        print('  biaya', rnd(CO3[t]['biaya']), 'idle3', rnd(CO3[t]['idle']), 'hpp3', rnd(CO3[t]['hpp']))
        print(' E5 kap', {k: float(v) for k, v in e5['kap'].items()}, 'jual', {k: float(v) for k, v in e5['jual'].items()}, 'okup', round(float(e5['okup']), 5))
        print('  neto', rnd(e5['neto_c']), 'idle5', rnd(CO5[t]['idle']), 'hpp5', rnd(x['hpp5']), 'amort', rnd(PJ[t]['amort']), 'bkap', rnd(PJ[t]['bkap']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'ebit', rnd(x['ebit']), 'lsp', rnd(x['lsp']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']), 'aset', rnd(x['aset']), 'L+E', rnd(x['liab'] + x['ek']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa: selisih tidak nol =', bad)
