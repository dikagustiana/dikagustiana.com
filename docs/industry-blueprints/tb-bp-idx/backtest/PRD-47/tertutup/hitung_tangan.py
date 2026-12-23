"""Hitung tangan PRD-47 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/s7/f/PRD-47 (sesudah revisi registry 10: nilai kontrak dari anggaran terkunci sejak kontrak berlaku, K-111).
Akun TB (bagian O.2 dan saldo neraca) juga dihitung: kunci ('TB', akun), debit positif, kumulatif.
Mesin hitung TIDAK dijalankan. Kerangka E2 + lapis umum disalin dari skenario_prd24/kunci/hitung.py (kunci yang sudah
cocok penuh), E7 ditulis dari kebijakan OPS-46, lalu disesuaikan untuk dua engine dan aliran antar-engine paket ini.
hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv, math, sys
from fractions import Fraction as F

D = '/home/claude/backtest/PRD-47/'
MAS = D + 'masukan'
PER = [r for r in csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8'))]
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['anggota'], k_)] = v_
P2, C2, S2, M2, J2, G2 = (ANG[(x, 'E2')] for x in 'pcsmjg')
R7, I7, C7, M7, S7, G7 = (ANG[(x, 'E7')] for x in 'ricmsg')
CL = ANG[('c', 'L1')]
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
SEWA = L_[0]
RMX, PUT, PAS = 'penjualan ready mix', 'penjualan precast putus', 'pasokan ke kontrak precast'
PST, PPL = 'precast struktur', 'precast pelat dan dinding'
EST, EPL, GRT = 'elemen struktur', 'elemen pelat dan dinding', 'grout dan bahan sambung'


def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))


ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']


def raw(id_, t='*', **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    return d[t] if t in d else d.get('*')


def v(id_, t='*', **ix):
    x = raw(id_, t, **ix)
    return F(0) if x in (None, '') else F(x)


def txt(id_, t='*', **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
    SKV = {t: v('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: v('L1.17.SKEN_HARGA', t) for t in T}
    SKB = {t: v('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: v('L1.17.SKEN_ENERGI', t) for t in T}
    SKU = {t: v('L1.17.SKEN_UPAH', t) for t in T}
    PB2, PB7 = v('L3.PRD47.PORSI_BERSAMA_E2'), v('L3.PRD47.PORSI_BERSAMA_E7')

    # ================= E7 volume (K-113) dulu: pasokan elemen plant mengikutinya (K-141)
    VOLVO = {t: {(r, i): v('L2.E7.VOL_VO', t, r=r, i=i) for r in R7 for i in I7} for t in T}
    VT = {t: {(r, i): v('L3.PRD47.VOL_PASANG', t, r=r, i=i) * v('L3.PRD47.PORSI_PASANG_BULAN', t, r=r, i=i) * (1 + SKV[t])
              + VOLVO[t][(r, i)] for r in R7 for i in I7} for t in T}
    KOEF = {(i, m): v('L3.PRD47.KOEF_ELEMEN', '*', i=i, m=m) for i in I7 for m in M7}
    PAKAI7 = {t: {(r, i, m): VT[t][(r, i)] * KOEF[(i, m)] * (1 + v('L2.E7.SELISIH_PAKAI', t, m=m)) for r in R7 for i in I7 for m in M7} for t in T}
    PAKAI7M = {t: {m: sum(PAKAI7[t][(r, i, m)] for r in R7 for i in I7) for m in M7} for t in T}

    # ================= E2 penjualan (K-10..K-16)
    VOLJ = {}
    for t in T:
        d = {}
        for p in P2:
            d[(p, RMX)] = v('L3.PRD47.M3_DIMINTA', t, p=p, c=RMX) * (1 - v('L3.PRD47.TOLAK_PCT', t, p=p, c=RMX))
            d[(p, PUT)] = v('L3.PRD47.UNIT_PUTUS', t, p=p)
            d[(p, PAS)] = F(0)
        sk = 1 + SKV[t]
        d[(PST, PAS)] = PAKAI7M[t][EST] / sk if sk else F(0)
        d[(PPL, PAS)] = PAKAI7M[t][EPL] / sk if sk else F(0)
        VOLJ[t] = {k: x * sk for k, x in d.items()}
        for p in P2[:2]: put('L3.PRD47.VOL_DITERIMA', f'p={p}|c={RMX}', t, d[(p, RMX)])
        put('L3.PRD47.PASOK_STRUKTUR', '', t, d[(PST, PAS)])
    JUAL = {t: {p: sum(VOLJ[t][(p, c)] for c in C2) for p in P2} for t in T}

    # ================= E2 rute dan produksi (K-21..K-23)
    LEWAT = {(p, s): txt('L2.E2.TIDAK_LEWAT', '*', p=p, s=s) != 'YA' for p in P2 for s in S2}
    if 'rute diabaikan' in M: LEWAT = {k: True for k in LEWAT}
    def rej(p, s):
        if s == S2[0]: return v('L3.PRD47.KEMBALI_PCT', '*', p=p)
        if s == S2[1]: return v('L3.PRD47.REJECT_CETAK', '*', p=p)
        return v('L3.PRD47.REJECT_UJI', '*', p=p)
    def fh(p, s):
        f_ = F(1)
        for s2 in S2[S2.index(s):]:
            if LEWAT[(p, s2)]: f_ *= 1 - rej(p, s2)
        return f_
    PR = {t: {} for t in T}
    for p in P2:
        aw = sa('L2.E2.STOK_JADI_UNIT', p=p)
        for i, t in enumerate(T):
            tgt = JUAL[nxt(i)][p] * v('L3.PRD47.DIO_YARD', t, p=p) / DAYS[t]
            hap = aw * v('L3.PRD47.HAPUS_YARD', t, p=p)
            prod = max(F(0), JUAL[t][p] + tgt + hap - aw)
            ak = aw + prod - JUAL[t][p] - hap
            uin = {s: prod / fh(p, s) if LEWAT[(p, s)] else F(0) for s in S2}
            uout = {s: uin[s] * (1 - rej(p, s)) for s in S2}
            PR[t][p] = dict(aw=aw, tgt=tgt, hap=hap, prod=prod, ak=ak, uin=uin, uout=uout, inp=prod / fh(p, S2[0]))
            aw = ak

    # ================= E2 kapasitas (K-20, K-22, K-22a, K-31)
    JMU = {(p, s): v('L3.PRD47.JAM_MESIN_UNIT', '*', p=p, s=s) for p in P2 for s in S2}
    JOU = {(p, s): v('L3.PRD47.JAM_ORANG_UNIT', '*', p=p, s=s) for p in P2 for s in S2}
    CAP = {}
    for t in T:
        av, satu, jm, util, sh, bsh = {}, {}, {}, {}, {}, {}
        for s in S2:
            li, sf, js, he = (v(f'L3.PRD47.{x}', t, s=s) for x in ('LINI', 'SHIFT_HARI', 'JAM_PER_SHIFT', 'HENTI_STASIUN'))
            av[s] = HK[t] * sf * js * li * (1 - he); satu[s] = HK[t] * js * li * (1 - he)
            jm[s] = sum(PR[t][p]['uin'][s] * JMU[(p, s)] for p in P2)
            util[s] = jm[s] / av[s] if av[s] else F(0)
            cad = v('L2.E2.SHIFT_CADANGAN', t, s=s); kur = max(F(0), jm[s] - av[s])
            if cad and satu[s]:
                q = kur / satu[s]
                sh[s] = min(cad, F(math.ceil(q)) if 'shift tanpa bulat' not in M else q)
            else: sh[s] = F(0)
            bsh[s] = sh[s] * v('L2.E2.BIAYA_SHIFT_DASAR', t, s=s) * (1 if 'shift tanpa indeks' in M else IUPAH[t]) * (1 + SKU[t])
            put('L2.E2.JAM_TERSEDIA', f's={s}', t, av[s]); put('L2.E2.SHIFT_AKTIF', f's={s}', t, sh[s]); put('L2.E2.BIAYA_SHIFT', f's={s}', t, bsh[s])
        um = max(util.values()); fs = min(F(1), um / v('L2.E2.KAP_NORMAL', t))
        if 'serap tanpa batas' in M: fs = um / v('L2.E2.KAP_NORMAL', t)
        jmp = {p: sum(PR[t][p]['uin'][s] * JMU[(p, s)] for s in S2) for p in P2}
        jop = {p: sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S2) for p in P2}
        CAP[t] = dict(av=av, jm=jm, util=util, um=um, fs=fs, sh=sh, bsh=bsh, jmp=jmp, jop=jop)
        put('L2.E2.UTIL_PENENTU', '', t, um); put('L2.E2.FAKTOR_SERAP', '', t, fs)

    # ================= E2 bahan (K-24..K-27)
    USE = {t: {(p, m): PR[t][p]['inp'] * v('L3.PRD47.MIX_DESIGN', t, p=p, m=m) * (1 + v('L3.PRD47.VARIAN_BAHAN', t, m=m))
               for p in P2 for m in M2} for t in T}
    BH = {t: {} for t in T}
    for m in M2:
        sq, sv = sa('L2.E2.STOK_UNIT', m=m), sa('L2.E2.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            use = sum(USE[t][(p, m)] for p in P2); usen = sum(USE[nxt(i)][(p, m)] for p in P2)
            tgt = usen * v('L3.PRD47.HARI_STOK_BAHAN', t, m=m) / DAYS[t]
            beli = max(F(0), use + tgt - sq); h = v('L3.PRD47.HARGA_BELI', t, m=m) * (1 + SKB[t])
            brp = beli * h; avg = (sv + brp) / (sq + beli) if sq + beli else F(0)
            BH[t][m] = dict(use=use, beli=beli, h=h, brp=brp, avg=avg, ev=sv + brp - use * avg)
            put('L2.E2.BELI_RP', f'm={m}', t, brp); put('L2.E2.HARGA_RATA', f'm={m}', t, avg); put('L2.E2.SALDO_BAHAN', f'm={m}', t, BH[t][m]['ev'])
            put('L2.E2.PAKAI_M', f'm={m}', t, use)
            sq, sv = sq + beli - use, sv + brp - use * avg

    # ================= lapis umum: aset tetap, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = ATR.get((a, 'L1.11.TUJUAN')) or txt('L1.11.TUJUAN', '*', a=a)
        umur = v('L1.11.UMUR', '*', a=a); sis = v('L1.11.NILAI_SISA', '*', a=a); tgl = txt('L1.11.TGL', '*', a=a)
        siap = txt('L1.11.BULAN_SIAP', '*', a=a); lep = txt('L1.11.BULAN_LEPAS', '*', a=a)
        h, ak, adp = sa('L1.11.HARGA', a=a), sa('L1.11.AKUM', a=a), sa('L1.11.ADP', a=a)
        for t in T:
            d = dict(capex=v('L1.11.CAPEX', t, a=a), peny=F(0), hasil=F(0), laba=F(0), tuj=tuj)
            adp += d['capex']
            if siap == t: h += adp; adp = F(0)
            if lep == t:
                d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a); d['laba'] = d['hasil'] - (h - ak); h, ak = F(0), F(0)
            elif lep and mi(t) > mi(lep): pass
            else:
                st0 = tgl or siap
                if h > 0 and st0 and mi(st0) <= mi(t) < mi(st0) + int(umur):
                    d['peny'] = (h - sis) / umur; ak += d['peny']
            d.update(h=h, ak=ak, adp=adp); FA[t][a] = d
    LS = {}
    mulai = txt('L1.12.MULAI_SEWA', '*', l=SEWA); masa = int(v('L1.12.MASA_SEWA', '*', l=SEWA)); rs = v('L1.12.DISKONTO', '*', l=SEWA) / 12
    b0 = v('L1.12.BAYAR_SEWA', mulai, l=SEWA); PV = b0 * (1 - (1 + rs) ** (-masa)) / rs * (1 + rs)
    liab, rou = F(0), F(0)
    for t in T:
        d = dict(bunga=F(0), bayar=F(0), peny=F(0))
        if mi(mulai) <= mi(t) < mi(mulai) + masa:
            if t == mulai: liab += PV; rou += PV
            else: d['bunga'] = liab * rs; liab += d['bunga']
            d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=SEWA); liab -= d['bayar']; d['peny'] = PV / masa; rou -= d['peny']
        d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga']); LS[t] = d
    PP = {}; pre0 = sa('L1.12.PREPAID_SALDO'); pre = pre0; sisa0 = pre0
    for t in T:
        mm = v('L1.12.MASA_MANFAAT', t); sm = v('L1.12.SISA_MASA_AWAL', t)
        c0 = min(pre0 / (sm if sm else mm), sisa0) if (sm or mm) else F(0); sisa0 -= c0; am = c0
        for t2 in T:
            b = v('L1.12.PREPAID_BAYAR', t2); m2 = v('L1.12.MASA_MANFAAT', t2)
            if b and m2 and mi(t2) <= mi(t) < mi(t2) + int(m2): am += b / m2
        by = v('L1.12.PREPAID_BAYAR', t); PP[t] = dict(bayar=by, amort=am, akhir=pre + by - am); pre = PP[t]['akhir']
    PENY_PAB = {t: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + LS[t]['peny'] for t in T}

    # ================= upah variabel kedua engine (K-33 butir 1, K-128, K-52)
    BAS2 = {s: ATR.get((s, 'L2.E2.BASIS_UPAH')) or txt('L3.PRD47.BASIS_UPAH', '*', s=s) for s in S2}
    BAS7 = {i: ATR.get((i, 'L2.E7.BASIS_UPAH')) or txt('L2.E7.BASIS_UPAH', '*', i=i) for i in I7}
    PS7 = {(r, i): v('L3.PRD47.PORSI_SUBKON_PASANG', '*', r=r, i=i) for r in R7 for i in I7}
    UV2, UV7 = {}, {}
    for t in T:
        f_ = IUPAH[t] * (1 + SKU[t]); tj = v('L1.9.TARIF_JAM_HARIAN', t)
        per = {}
        for p in P2:
            jam = sum(PR[t][p]['uin'][s] * JOU[(p, s)] for s in S2 if BAS2[s] == 'JAM')
            bor = sum(PR[t][p]['uout'][s] * v('L2.E2.TARIF_BORONG', t, s=s) for s in S2 if BAS2[s] == 'BORONG')
            per[p] = (jam * tj + bor) * f_
        shp = {p: F(0) for p in P2}
        for s in S2:
            if CAP[t]['jm'][s]:
                for p in P2:
                    bas = JOU[(p, s)] if 'shift menurut jam orang' in M else JMU[(p, s)]
                    den = sum(PR[t][q]['uin'][s] * JOU[(q, s)] for q in P2) if 'shift menurut jam orang' in M else CAP[t]['jm'][s]
                    shp[p] += CAP[t]['bsh'][s] * PR[t][p]['uin'][s] * bas / den
        tot = sum(per.values()); sht = sum(CAP[t]['bsh'].values())
        UV2[t] = dict(per=per, tot=tot, shp=shp, ke_l1=tot + (0 if 'shift tidak ke lapis umum' in M else sht))
        put('L2.E2.UPAH_VARIABEL', '', t, tot); put('L2.E2.IF_UPAH_VARIABEL', '', t, UV2[t]['ke_l1'])
        jo = {(r, i): VT[t][(r, i)] * v('L2.E7.JAM_ORANG_UNIT', t, i=i) * (1 if 'jam orang tanpa subkon' in M else 1 - PS7[(r, i)]) for r in R7 for i in I7}
        joi = {i: sum(jo[(r, i)] for r in R7) for i in I7}
        vs = {i: sum(VT[t][(r, i)] * (1 - PS7[(r, i)]) for r in R7) for i in I7}
        if 'borongan pasang dari volume penuh' in M: vs = {i: sum(VT[t][(r, i)] for r in R7) for i in I7}
        u7 = (sum(joi[i] for i in I7 if BAS7[i] == 'JAM') * tj + sum(vs[i] * v('L2.E7.TARIF_BORONG', t, i=i) for i in I7 if BAS7[i] == 'BORONG')) * f_
        UV7[t] = dict(jo=jo, jor={r: sum(jo[(r, i)] for i in I7) for r in R7}, tot=u7)
        put('L2.E7.UPAH_VARIABEL', '', t, u7)

    # ================= SDM lapis umum (K-50..K-58)
    SD = {t: {} for t in T}; thrb = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bonb = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm = int(t[-2:])
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            das = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
            gaji = hc * das * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
            har = UV2[t]['ke_l1'] + UV7[t]['tot'] if k == 'LANGSUNG' else F(0)
            thr = hc * das * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * das * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            bp = 0
            for g_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
                bt = v('L1.9.BATAS_' + g_, t); bp += hc * (min(das, bt) if bt else das) * v('L1.9.TARIF_' + g_, t)
            ta = thrb[k]; tby = ta + thr if nm == int(v('L1.9.BULAN_THR', t)) else F(0); thrb[k] = ta + thr - tby
            ba = bonb[k]; bby = ba + bon if nm == int(v('L1.9.BULAN_BONUS', t)) else F(0); bonb[k] = ba + bon - bby
            tot = gaji + har + thr + bon + bp
            SD[t][k] = dict(gaji=gaji, har=har, thr=thr, bon=bon, bp=bp, tot=tot, ug=(gaji + har) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t],
                            ub=bp * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t], thr_ak=thrb[k], bon_ak=bonb[k], tby=tby, bby=bby)
            put('L1.9.BIAYA_SDM', f'k={k}', t, tot)

    # ================= E2 biaya produk (K-28..K-35)
    POOLX = ['LISTRIK', 'AIR', 'PEML_MESIN', 'PEML_BANG', 'RT_PABRIK', 'MUTU', 'ASURANSI_PABRIK']
    BASIS2 = ['JO', 'JO', 'JM', 'JM', 'JM', 'JM', 'LUAS', 'JO', 'VOL', 'JM']
    CO = {t: {} for t in T}; wipb = {p: sa('L2.E2.SALDO_WIP', p=p) for p in P2}; fgb = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P2}
    for t in T:
        I_ = IINF[t]; cap = CAP[t]
        en = {}
        for p in P2:
            en[p] = sum((PR[t][p]['uin'][s] if 'energi dari unit masuk' in M else PR[t][p]['uout'][s]) * v('L3.PRD47.ENERGI_UNIT', t, p=p, s=s, j=j)
                        * v('L3.PRD47.HARGA_ENERGI', t, j=j) for s in S2 for j in J2) * I_ * (1 + SKE[t])
            put('L2.E2.ENERGI', f'p={p}', t, en[p])
        pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB2, SD[t]['STAF_PABRIK']['tot'] * PB2, PENY_PAB[t] * PB2]
        for x in POOLX: pool.append(v(f'L2.E2.POOL_{x}_DASAR', t) * I_ * ((1 + SKE[t]) if x == 'LISTRIK' else 1))
        jmt = sum(cap['jmp'].values())
        gerak = [v(f'L2.E2.POOL_{x}_TARIF', t) * jmt * I_ * ((1 + SKE[t]) if x == 'LISTRIK' else 1) for x in POOLX[:3]]
        bas = []
        for b in BASIS2:
            bas.append(cap['jop'] if b == 'JO' else cap['jmp'] if b == 'JM' else {p: v('L2.E2.LUAS_PRODUK', t, p=p) for p in P2} if b == 'LUAS'
                       else {p: PR[t][p]['prod'] for p in P2})
        var = [pool[g] * v('L2.E2.POOL_VAR_PCT', t, g=G2[g]) for g in range(10)]
        tet = [pool[g] - var[g] for g in range(10)]; ser = [x * cap['fs'] for x in tet]
        idle = sum(tet) - sum(ser)
        alok = {p: F(0) for p in P2}
        for g in range(10):
            sb = sum(bas[g].values())
            if sb:
                for p in P2: alok[p] += (var[g] + ser[g]) * bas[g][p] / sb
            else: idle += var[g] + ser[g]
        ovg = {p: (sum(gerak) * cap['jmp'][p] / jmt if jmt else F(0)) for p in P2}
        if 'gerak tidak ke produk' in M: ovg = {p: F(0) for p in P2}
        Lt = SD[t]['LANGSUNG']['tot'] * (1 if 'upah plant tanpa porsi' in M else PB2)
        sisa = Lt - (UV2[t]['tot'] if 'sisa upah plant tanpa shift' in M else UV2[t]['ke_l1'])
        jot = sum(cap['jop'].values())
        for p in P2:
            upah = UV2[t]['per'][p] + UV2[t]['shp'][p] + sisa * cap['jop'][p] / jot
            bahan = sum(USE[t][(p, m)] * BH[t][m]['avg'] for m in M2)
            ovh = alok[p] + ovg[p]
            kv = upah + (0 if 'konversi tanpa energi' in M else en[p]) + ovh; bp_ = bahan + kv  # biaya konversi (K-34)
            wip1 = bp_ * v('L2.E2.HARI_WIP', t, p=p) / (HK[t] if 'wip hari kerja' in M else DAYS[t])
            sel = bp_ + wipb[p] - wip1
            r_ = PR[t][p]; den = r_['aw'] + r_['prod']; cpp = (fgb[p] + sel) / den if den else F(0)
            hpp = JUAL[t][p] * cpp; afk = r_['hap'] * cpp; fg1 = fgb[p] + sel - hpp - afk
            CO[t][p] = dict(kv=kv, bahan=bahan, upah=upah, ovh=ovh, biaya=bp_, wip1=wip1, cpp=cpp, hpp=hpp, afk=afk, fg1=fg1)
            for nmx, x in (('UPAH_PRODUK', upah), ('OVH_PRODUK', ovh), ('BIAYA_KONVERSI', kv), ('BIAYA_PROD', bp_), ('SALDO_WIP', wip1), ('HPP_UNIT', cpp),
                           ('HPP', hpp), ('AFKIR', afk), ('SALDO_JADI', fg1), ('VOL_PROD', r_['prod']), ('INPUT_UNIT', r_['inp']),
                           ('UPAH_VAR_PRODUK', UV2[t]['per'][p]), ('SHIFT_PRODUK', UV2[t]['shp'][p]), ('OVH_GERAK', ovg[p]),
                           ('JAM_MESIN_P', cap['jmp'][p]), ('JAM_ORANG_P', cap['jop'][p]), ('UNIT_HAPUS', r_['hap']), ('STOK_JADI_UNIT', r_['ak'])):
                put('L2.E2.' + nmx, f'p={p}', t, x)
            for s in S2:
                put('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', t, r_['uin'][s]); put('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', t, r_['uout'][s])
            wipb[p] = wip1; fgb[p] = fg1
        pt = sum(pool[3:]) + sum(gerak)
        put('L2.E2.IDLE', '', t, idle); put('L2.E2.POOL_LISTRIK_GERAK', '', t, gerak[0]); put('L2.E2.POOL_PEML_MESIN_GERAK', '', t, gerak[2])
        for g in range(10): put('L2.E2.POOL_NILAI', f'g={G2[g]}', t, pool[g])
        CO[t]['_'] = dict(idle=idle, pt=pt, en=sum(en.values()), pool=pool, gerak=gerak)

    # ================= E2 pendapatan dan ekspor (K-10..K-16, K-38)
    E2X = {}
    for t in T:
        net = {}
        for p in P2:
            for c in C2:
                if c == PAS: h = CO[t][PST]['cpp'] if p == PST else CO[t][PPL]['cpp'] if p == PPL else F(0)
                else: h = v('L3.PRD47.HARGA_MUTU', t, p=p, c=c)
                h *= 1 + SKH[t]; kot = VOLJ[t][(p, c)] * h
                dis = kot * v('L3.PRD47.DISKON_MUTU', t, p=p, c=c); kl = kot * v('L3.PRD47.KLAIM_MUTU', t, p=p, c=c)
                net[(p, c)] = kot - dis - kl
                put('L2.E2.PDPT_KOTOR', f'p={p}|c={c}', t, kot); put('L2.E2.PDPT_NETO', f'p={p}|c={c}', t, net[(p, c)])
                put('L2.E2.VOL_JUAL_BP', f'p={p}|c={c}', t, VOLJ[t][(p, c)])
        netc = {c: sum(net[(p, c)] for p in P2) for c in C2}
        pin = netc[PAS] * v('L3.PRD47.PORSI_INTERNAL_PASOK', t)
        kirim = {c: sum(VOLJ[t][(p, c)] for p in P2) * v('L3.PRD47.KIRIM_PER_M3', t, c=c) for c in C2}
        hppx = sum(CO[t][p]['hpp'] + CO[t][p]['afk'] for p in P2) + CO[t]['_']['idle']
        E2X[t] = dict(netc=netc, pin=pin, dp={c: netc[c] * (1 - (v('L3.PRD47.PORSI_INTERNAL_PASOK', t) if c == PAS else 0)) for c in C2},
                      hpp=hppx, beli=sum(BH[t][m]['brp'] for m in M2), pers=sum(BH[t][m]['ev'] for m in M2) + sum(CO[t][p]['wip1'] + CO[t][p]['fg1'] for p in P2),
                      ovh=CO[t]['_']['pt'] + CO[t]['_']['en'], bj=sum(kirim.values()), vol={c: sum(VOLJ[t][(p, c)] for p in P2) for c in C2})
        if 'internal tetap dasar piutang' in M: E2X[t]['dp'] = dict(netc)
        put('L2.E2.IF_PDPT_INTERNAL', '', t, pin); put('L2.E2.IF_HPP', '', t, hppx)
        for c in C2: put('L2.E2.BEBAN_JUAL_LAIN', f'c={c}', t, kirim[c]); put('L3.PRD47.KIRIM_TOTAL', f'c={c}', t, kirim[c])

    # ================= E7 kontrak, progres, pendapatan, biaya (K-110..K-137)
    E7X = {}
    st7 = {r: dict(vo=sa('L2.E7.VO_SAH_KUM', r=r), ev=sa('L2.E7.EV_KUM', r=r), bk=sa('L2.E7.BIAYA_KUM', r=r), pk=sa('L2.E7.PDPT_KUM', r=r),
                   um=sa('L2.E7.UM_SALDO', r=r), ret=sa('L2.E7.RETENSI_SALDO', r=r), neto=sa('L2.E7.NETO_KONTRAK', r=r),
                   prov=sa('L2.E7.PROVISI_PEML', r=r), rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r),
                   vvk={i: sa('L2.E7.VOL_VO_KUM', r=r, i=i) for i in I7}, berlaku=False, nka=None) for r in R7}
    stm = {m: dict(q=sa('L2.E7.STOK_UNIT', m=m), v=sa('L2.E7.SALDO_MATERIAL', m=m), cad=sa('L2.E7.CAD_USANG_BAHAN', m=m)) for m in M7}
    for ti, t in enumerate(T):
        I_ = IINF[t]
        hrap = {EST: CO[t][PPL if 'rap struktur harga pelat' in M else PST]['cpp'], EPL: CO[t][PPL]['cpp'], GRT: v('L3.PRD47.HARGA_GROUT', t)}
        rbu = {i: sum(KOEF[(i, m)] * hrap[m] for m in M7) for i in I7}
        bsr = {(r, i): rbu[i] + v('L3.PRD47.RAP_PASANG', t, r=r, i=i) + v('L3.PRD47.RAP_ALAT_PASANG', t, r=r, i=i) for r in R7 for i in I7}
        X = {}
        for r in R7:
            rl = sum(v('L3.PRD47.VOL_PASANG', t, r=r, i=i) * bsr[(r, i)] for i in I7)
            rapovh = v('L3.PRD47.RAP_OVH_PASANG', t, r=r); rap = rl + rapovh
            rab = rap / (1 - v('L3.PRD47.MARKUP_KONTRAK', t, r=r)) * (1 + SKH[t])
            nl = raw('L2.E7.NILAI_KONTRAK_LANGSUNG', t, r=r)
            # K-111: nilai langsung mengikuti isian; dari anggaran terkunci bila kontrak sudah berlaku pada akhir bulan lalu
            if nl not in (None, ''): nka = F(nl)
            elif st7[r]['berlaku'] and 'nilai kontrak tidak terkunci' not in M: nka = st7[r]['nka']
            else: nka = rab * (1 - v('L2.E7.DISKON_NEGO', t, r=r))
            st7[r]['nka'] = nka
            if txt('L3.PRD47.BULAN_TTD', t, r=r) == t or (ti == 0 and (sa('L2.E7.BUKU_PESANAN', r=r) or 'terkunci sejak awal horizon' in M)):
                st7[r]['berlaku'] = True
            hk = {i: nka * bsr[(r, i)] / rl for i in I7}
            nvo = sum(VOLVO[t][(r, i)] * (v('L2.E7.HARGA_VO', t, r=r, i=i) if raw('L2.E7.HARGA_VO', t, r=r, i=i) not in (None, '') else hk[i]) for i in I7)
            vos = nvo * v('L2.E7.VO_SAH_PCT', t, r=r); vok = st7[r]['vo'] + vos; ne = nka + vok
            for i in I7: st7[r]['vvk'][i] += VOLVO[t][(r, i)]
            evb = sum(VT[t][(r, i)] * bsr[(r, i)] for i in I7); evk = st7[r]['ev'] + evb
            bac = sum((v('L3.PRD47.VOL_PASANG', t, r=r, i=i) + st7[r]['vvk'][i]) * bsr[(r, i)] for i in I7)
            prog = evk / bac
            X[r] = dict(rap=rap, rapovh=rapovh, nka=nka, ne=ne, vok=vok, evb=evb, evk=evk, bac=bac, prog=prog, hk=hk)
            put('L2.E7.NILAI_KONTRAK_AWAL', f'r={r}', t, nka); put('L2.E7.NILAI_EFEKTIF', f'r={r}', t, ne); put('L2.E7.EV_BULAN', f'r={r}', t, evb)
            put('L2.E7.PROGRES_KUM', f'r={r}', t, prog); put('L2.E7.NILAI_VO_SAH', f'r={r}', t, vos); put('L2.E7.RAP_TOTAL', f'r={r}', t, rap)
        # material
        mat = {}
        for m in M7:
            use = PAKAI7M[t][m]; usen = PAKAI7M[nxt(ti)][m]
            tgt = usen * v('L2.E7.DIO_BAHAN', t, m=m) / DAYS[t]; beli = max(F(0), use + tgt - stm[m]['q'])
            h = v('L2.E7.HARGA_LOKAL', t, m=m) * (1 + SKB[t]); brp = beli * h
            avg = (stm[m]['v'] + brp) / (stm[m]['q'] + beli) if stm[m]['q'] + beli else F(0)
            ev = stm[m]['v'] + brp - use * avg; cad = ev * v('L2.E7.USANG_BAHAN_PCT', t, m=m)
            mat[m] = dict(beli=beli, brp=brp, avg=avg, ev=ev, cad=cad, bu=cad - stm[m]['cad'])
            stm[m] = dict(q=stm[m]['q'] + beli - use, v=ev, cad=cad)
            put('L2.E7.BELI_RP', f'm={m}', t, brp); put('L2.E7.HARGA_RATA', f'm={m}', t, avg); put('L2.E7.PAKAI_M', f'm={m}', t, use)
        # sumber daya, subkon, sewa
        jsr = {(r, s): sum(VT[t][(r, i)] * v('L2.E7.JAM_SD_UNIT', t, i=i, s=s) for i in I7) for r in R7 for s in S7}
        jtot = {s: sum(jsr[(r, s)] for r in R7) for s in S7}
        jmr = {r: sum(jsr[(r, s)] for s in S7) for r in R7}
        util = {}
        for s in S7:
            jt = HK[t] * v('L2.E7.SHIFT', t, s=s) * v('L2.E7.JAM_SHIFT', t, s=s) * v('L2.E7.UNIT_SD', t, s=s) * (1 - v('L2.E7.HENTI_PCT', t, s=s))
            js = jtot[s] * (1 - v('L2.E7.PORSI_SEWA', t, s=s)); util[s] = js / jt if jt else F(0)
        um = max(util.values()); fs = min(F(1), um / v('L2.E7.KAP_NORMAL', t))
        if 'serap kontrak tanpa batas' in M: fs = um / v('L2.E7.KAP_NORMAL', t)
        put('L2.E7.UTIL_PENENTU', '', t, um); put('L2.E7.FAKTOR_SERAP', '', t, fs)
        subsewa = {r: sum(VT[t][(r, i)] * PS7[(r, i)] * v('L3.PRD47.HARGA_SUBKON_PASANG', t, r=r, i=i)
                          + sum(VT[t][(r, i)] * v('L2.E7.JAM_SD_UNIT', t, i=i, s=s) * v('L2.E7.PORSI_SEWA', t, s=s) * v('L2.E7.TARIF_SEWA', t, s=s) for s in S7)
                          for i in I7) for r in R7}
        # pool
        pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB7, SD[t]['STAF_PABRIK']['tot'] * PB7, PENY_PAB[t] * PB7,
                v('L2.E7.POOL_KANTOR_LAP_DASAR', t) * I_, v('L2.E7.POOL_UTIL_LAP_DASAR', t) * I_ * (1 + SKE[t]),
                v('L2.E7.POOL_PEML_ALAT_DASAR', t) * I_, v('L2.E7.POOL_KESELAMATAN_DASAR', t) * I_, v('L2.E7.POOL_ASURANSI_CAR_DASAR', t) * I_,
                v('L2.E7.POOL_PENGAMANAN_DASAR', t) * I_, v('L2.E7.POOL_UJI_MUTU_DASAR', t) * I_]
        jmt = sum(jmr.values()); evt = sum(X[r]['evb'] for r in R7)
        g5 = v('L2.E7.POOL_UTIL_LAP_TARIF', t) * jmt * I_ * (1 + SKE[t]); g6 = v('L2.E7.POOL_PEML_ALAT_TARIF', t) * jmt * I_
        g10 = v('L2.E7.POOL_UJI_MUTU_TARIF', t) * evt * I_
        jor = UV7[t]['jor']; luas = {r: v('L2.E7.LUAS_LOKASI', t, r=r) for r in R7}; evr = {r: X[r]['evb'] for r in R7}
        B7 = [jor, jor, jmr, luas, jmr, jmr, jor, evr, luas, evr]
        var = [pool[g] * v('L2.E7.POOL_VAR_PCT', t, g=G7[g]) for g in range(10)]
        tet = [pool[g] - var[g] for g in range(10)]; ser = [x * fs for x in tet]; idle = sum(tet) - sum(ser)
        alok = {r: F(0) for r in R7}
        for g in range(10):
            sb = sum(B7[g].values())
            if sb:
                for r in R7: alok[r] += (var[g] + ser[g]) * B7[g][r] / sb
            else: idle += var[g] + ser[g]
        ovg = {r: (g5 + g6) * jmr[r] / jmt if jmt else F(0) for r in R7}
        for r in R7: ovg[r] += g10 * evr[r] / evt if evt else F(0)
        if 'gerak kontrak tidak ke kontrak' in M: ovg = {r: F(0) for r in R7}
        jot = sum(jor.values())
        Lt7 = SD[t]['LANGSUNG']['tot'] * (1 if 'upah kontrak tanpa porsi' in M else PB7)
        if 'upah pasang menurut jam sumber daya' in M: jor_b, jot_b = jmr, jmt
        else: jor_b, jot_b = jor, jot
        bu7 = sum(mat[m]['bu'] for m in M7)
        stj = Lt7 if jot == 0 or 'tenaga langsung selalu menganggur' in M else F(0); idle += stj; put('L2.E7.SDM_TANPA_JAM', '', t, stj)  # K-131, K-133
        hpp7 = idle + bu7; neto_c = {c: F(0) for c in C7}; tagih_c = {c: F(0) for c in C7}; dppn_c = {c: F(0) for c in C7}
        aol, lol = F(0), F(0)
        for r in R7:
            bb = sum(PAKAI7[t][(r, i, m)] * mat[m]['avg'] for i in I7 for m in M7)
            up = Lt7 * jor_b[r] / jot_b if jot_b else F(0)
            ovh = alok[r] + ovg[r]
            bk_ = bb + up + subsewa[r] + ovh + v('L2.E7.OVH_TUNDA', t, r=r) + v('L2.E7.MOBIL_DEMOB', t, r=r)
            x = X[r]; bkum = st7[r]['bk'] + bk_
            sisl = (x['bac'] - x['evk']) * (1 + v('L2.E7.OVERRUN_SISA', t, r=r)); siso = x['rapovh'] * (1 if 'sisa ovh tanpa progres' in M else 1 - x['prog'])
            eac = bkum + sisl + siso; poc = F(0) if eac == 0 else min(F(1), bkum / eac)
            pkum = x['ne'] * poc; pdpt = pkum - st7[r]['pk']
            tb = x['ne'] * v('L3.PRD47.PORSI_TERMIN', t, r=r); ump = v('L2.E7.UM_PCT', t, r=r)
            umd = x['nka'] * ump if txt('L3.PRD47.BULAN_TTD', t, r=r) == t else F(0)
            pot = min(st7[r]['um'] + umd, tb * ump); umsal = st7[r]['um'] + umd - pot
            rd = tb * v('L3.PRD47.PORSI_RETENSI', t, r=r)
            rc = st7[r]['ret'] + (0 if 'retensi cair tanpa bulan itu' in M else rd) if txt('L3.PRD47.BULAN_SERAH', t, r=r) == t else F(0); rsal = st7[r]['ret'] + rd - rc
            tagih = tb - pot - rd + rc; dppn = (0 if 'dasar ppn tanpa uang muka' in M else umd) + tb - pot
            neto = st7[r]['neto'] + pdpt - tb; ak_ = max(F(0), neto); lk = max(F(0), -neto)
            bpm = pdpt * v('L2.E7.GARANSI_PCT', t, r=r); prov = st7[r]['prov'] + bpm - v('L2.E7.BIAYA_PERBAIKAN', t, r=r)
            rt = max(F(0), eac - x['ne']) * (1 - poc); brg = rt - st7[r]['rugi']
            c = txt('L2.E7.PEMILIK', t, r=r)
            neto_c[c] += pdpt; tagih_c[c] += tagih; dppn_c[c] += dppn
            hpp7 += bk_ + bpm + brg; aol += ak_ + rsal; lol += lk + umsal + prov + rt
            for nmx, y in (('BIAYA_KONTRAK', bk_), ('UPAH_PROYEK', up), ('OVH_PROYEK', ovh), ('BIAYA_BAHAN_R', bb), ('BIAYA_SUBKON_SEWA', subsewa[r]),
                           ('EAC', eac), ('POC_KUM', poc), ('PDPT_POC', pdpt), ('TERMIN_BRUTO', tb), ('UM_DITERIMA', umd), ('POTONG_UM', pot),
                           ('RETENSI_DITAHAN', rd), ('RETENSI_CAIR', rc), ('TAGIH_PIUTANG', tagih), ('ASET_KONTRAK', ak_), ('LIAB_KONTRAK', lk),
                           ('BEBAN_PEML', bpm), ('BEBAN_RUGI', brg), ('BIAYA_KUM', bkum), ('JAM_ORANG_R', jor[r]), ('JAM_MESIN_R', jmr[r])):
                put('L2.E7.' + nmx, f'r={r}', t, y)
            st7[r].update(vo=x['vok'], ev=x['evk'], bk=bkum, pk=pkum, um=umsal, ret=rsal, neto=neto, prov=prov, rugi=rt)
        bj7 = {c: (v('L2.E7.NILAI_DITAWAR', t, c=c) + v('L2.E7.NILAI_DILEWATI', t, c=c)) * v('L2.E7.TARIF_TELAAH', t, c=c)
               + v('L2.E7.NILAI_DITAWAR', t, c=c) * v('L2.E7.WIN_RATE', t, c=c) * v('L2.E7.TARIF_AWAL', t, c=c) for c in C7}
        pool_tunai = sum(pool[3:]) + g5 + g6 + g10
        E7X[t] = dict(netc=neto_c, dp=tagih_c, dppn=dppn_c, hpp=hpp7, beli=sum(mat[m]['brp'] for m in M7) + sum(subsewa.values()),
                      pers=sum(mat[m]['ev'] - mat[m]['cad'] for m in M7), aol=aol, lol=lol, ovh=pool_tunai, bj=sum(bj7.values()),
                      idle=idle, bu=bu7, mat=sum(mat[m]['ev'] for m in M7), cad=sum(mat[m]['cad'] for m in M7), pool=pool, g5=g5, g6=g6, g10=g10,
                      bahan=sum(R[('L2.E7.BIAYA_BAHAN_R', f'r={r}')][t] for r in R7), pdpt=sum(neto_c.values()),
                      subkon=sum(VT[t][(r, i)] * PS7[(r, i)] * v('L3.PRD47.HARGA_SUBKON_PASANG', t, r=r, i=i) for r in R7 for i in I7),
                      mob=sum(v('L2.E7.MOBIL_DEMOB', t, r=r) for r in R7),
                      peml=sum(R[('L2.E7.BEBAN_PEML', f'r={r}')][t] for r in R7), **{x: sum(st7[r][x] for r in R7) for x in ('um', 'ret', 'prov', 'rugi')},
                      ak=sum(max(F(0), st7[r]['neto']) for r in R7), lk=sum(max(F(0), -st7[r]['neto']) for r in R7))
        E7X[t]['sewa'] = sum(subsewa.values()) - E7X[t]['subkon']
        put('L2.E7.IDLE', '', t, idle); put('L2.E7.IF_HPP', '', t, hpp7); put('L2.E7.IF_BELI', '', t, E7X[t]['beli'])
        for c in C7: put('L2.E7.BEBAN_JUAL_LAIN', f'c={c}', t, bj7[c])

    # ================= lapis umum: laporan (K-40..K-103)
    TPPN = v('L1.13.TARIF_PPN'); PMS = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
          'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
    KI, RK = FAS[0], FAS[1]
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in CL}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK), sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), lsp=F(0), kor=F(0), pphy=F(0), oci=sa('L1.13.AKUM_OCI'))
    TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in CL) + TB0['PERS_BAHAN'] + TB0['PERS_WIP'] + TB0['PERS_JADI']
            + TB0['PERS_MATERIAL'] + TB0['ASET_KONTRAK'] + TB0['PIUTANG_RETENSI'] + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    mkl0 = -(TB0['UTANG_USAHA'] + TB0['UTANG_LAIN'] + TB0['AKRUAL'] + TB0['UTANG_THR'] + TB0['UTANG_GAJI'] + TB0['UTANG_BPJS'] + TB0['UTANG_BONUS']
             + TB0['LIAB_IMBALAN'] + TB0['UTANG_PPH'] + TB0['UTANG_PPN'] + TB0['PROVISI'] + TB0['LIAB_KONTRAK'] + TB0['UM_KONTRAK']
             + TB0['PROVISI_PEMELIHARAAN'] + TB0['PROVISI_RUGI_KONTRAK'])
    st.update(mka=mka0, mkl=mkl0); kum = {}; ppnm_k = TB0.get('PPN_MASUK', F(0)); pph25_k = TB0.get('PPH25', F(0))
    for t in T:
        Dd = DAYS[t]; I_ = IINF[t]; e2, e7 = E2X[t], E7X[t]
        netc = {c: e2['netc'].get(c, 0) + e7['netc'].get(c, 0) for c in CL}
        dp = {c: e2['dp'].get(c, 0) + e7['dp'].get(c, 0) for c in CL}
        dppn = {c: e2['dp'].get(c, 0) + e7['dppn'].get(c, 0) for c in CL}
        pin = e2['pin']
        pend = sum(netc.values()) - pin
        hpp = e2['hpp'] + e7['hpp'] - (0 if 'internal tidak dieliminasi dari beban pokok' in M else pin)
        komisi = sum(netc[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in CL)
        kirim = sum((e2['vol'].get(c, 0)) * v('L1.8.KIRIM_UNIT', t, c=c) for c in CL)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I_; listing = sum(v('L1.8.LISTING', t, c=c) for c in CL)
        piut = {c: dp[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in CL}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in CL}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        pj = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL')
        bje = e2['bj'] + e7['bj']
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + pj + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I_
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        pu = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM')
        bu = gat + SD[t]['UMUM']['tot'] + pu + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A); lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t)
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']
        bki = st['ki'] * v('L1.12.BUNGA_PCT', t, f=KI) / 12; brk = st['rk'] * v('L1.12.BUNGA_PCT', t, f=RK) / 12
        keu = bki + brk + LS[t]['bunga'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(dppn[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in CL) * TPPN
        beli_bersih = e2['beli'] + e7['beli'] - pin
        dlain = gat + e2['ovh'] + e7['ovh'] + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli_bersih + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = (e2['beli'] + e7['beli'] if 'utang bahan tanpa eliminasi' in M else beli_bersih) * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + e2['ovh'] + e7['ovh']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        mka = sum(piut.values()) - sum(ckpn.values()) + e2['pers'] + e7['pers'] + e7['aol'] + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + e7['lol'] + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in CL))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex
        fin0 = v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI) - LS[t]['pokok'] + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t)
        pre = st['kas'] + op + inv + fin0; kmin = v('L1.12.KAS_MIN', t); plaf = v('L1.12.PLAFON', t, f=RK)
        rv = min(kmin - pre, plaf - st['rk']) if pre < kmin else -min(pre - kmin, st['rk'])
        kas = pre + rv; ki = st['ki'] + v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI); rk = st['rk'] + rv
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + LS[t]['rou'] + ptg; liabx = mkl + ki + rk + LS[t]['liab']; ek = sa('L1.13.MODAL') + sl + aoci
        for nmx, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain),
                       ('EBIT', ebit), ('PENY_TOTAL', peny), ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb),
                       ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl), ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx),
                       ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                       ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nmx, '', t, y)
        for nmx, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain),
                       ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('AKUM_OCI', aoci), ('SALDO_LABA', sl)):
            put('L1.13.' + nmx, '', t, y)
        put('L1.9.UPAH_HARIAN', 'k=LANGSUNG', t, SD[t]['LANGSUNG']['har'])
        for c in CL: put('L1.14.PIUTANG', f'c={c}', t, piut[c])
        put('L1.13.MODAL', '', t, sa('L1.13.MODAL') + v('L1.13.SETOR_MODAL', t)); put('L1.13.OCI_UKUR_ULANG', '', t, -v('L1.9.UKUR_ULANG', t))
        for x in ('PPH_FINAL', 'SALDO_PPH_FINAL', 'OCI_LINDUNG'): put('L1.13.' + x, '', t, F(0))  # blok kosong (K-68, K-100)
        # ---- akun TB: arus laba rugi bulan itu (debit positif), lalu dikumulatifkan
        p2, g2, p7 = CO[t]['_']['pool'], CO[t]['_']['gerak'], e7['pool']
        def sdm(x): return sum(SD[t][k][x] for k in K)
        lr = dict(KIRIM=kirim, KOMISI=komisi, PROMOSI=promosi, LISTING=listing, CKPN_BEBAN=bck, JUAL_KHUSUS=bje, GAJI_POKOK=sdm('gaji'), UPAH_HARIAN=sdm('har'),
                  THR=sdm('thr'), BONUS=sdm('bon'), IMBALAN=v('L1.9.IMBALAN_KERJA', t), PENY=peny - LS[t]['peny'], PENY_ROU=LS[t]['peny'], LABA_JUAL_ASET=-ll,
                  BUNGA_SEWA=LS[t]['bunga'], BUNGA_BANK=bki + brk, PDPT_BUNGA=-v('L1.15.PDPT_BUNGA', t), AMORT_PREPAID=PP[t]['amort'],
                  PROVISI_BEBAN=v('L1.12.PROVISI_BEBAN', t), LAIN_LAIN=-v('L1.15.LAIN_LAIN', t), JASA_MANAJEMEN=bers, PAJAK_KINI=pph, PAJAK_TANGGUHAN=ptb,
                  PENJUALAN=-sum(R[('L2.E2.PDPT_KOTOR', f'p={p}|c={c}')][t] for p in P2 for c in C2),
                  POTONGAN=sum(R[('L2.E2.PDPT_KOTOR', f'p={p}|c={c}')][t] * v('L3.PRD47.DISKON_MUTU', t, p=p, c=c) for p in P2 for c in C2),
                  KLAIM=sum(R[('L2.E2.PDPT_KOTOR', f'p={p}|c={c}')][t] * v('L3.PRD47.KLAIM_MUTU', t, p=p, c=c) for p in P2 for c in C2),
                  HPP=sum(CO[t][p]['hpp'] for p in P2), AFKIR=sum(CO[t][p]['afk'] for p in P2), BIAYA_DISERAP=-sum(CO[t][p]['kv'] for p in P2), IDLE=CO[t]['_']['idle'] + e7['idle'], ENERGI=CO[t]['_']['en'],
                  OVH_LISTRIK=p2[3] + g2[0], OVH_AIR=p2[4] + g2[1], OVH_PEML_MESIN=p2[5] + g2[2], OVH_PEML_BANG=p2[6], OVH_RT_PABRIK=p2[7], OVH_MUTU=p2[8],
                  OVH_ASURANSI_PABRIK=p2[9], BEBAN_NRV=e7['bu'], PDPT_KONSTRUKSI=-e7['pdpt'], HPP_BAHAN_KONTRAK=e7['bahan'], HPP_SUBKON_KONTRAK=e7['subkon'],
                  HPP_SEWA_ALAT_KONTRAK=e7['sewa'], K7_HPP_MOBIL_DEMOB=e7['mob'], HPP_PEMELIHARAAN=e7['peml'], OVH_LAP_KANTOR_LAP=p7[3],
                  OVH_LAP_UTIL_LAP=p7[4] + e7['g5'], OVH_LAP_PEML_ALAT=p7[5] + e7['g6'], OVH_LAP_KESELAMATAN=p7[6], OVH_LAP_ASURANSI_CAR=p7[7],
                  OVH_LAP_PENGAMANAN=p7[8], OVH_LAP_UJI_MUTU=p7[9] + e7['g10'], KAPITALISASI_BIAYA=F(0))
        for g in GA: lr['GA_' + g] = sum(v(f'L1.10.{g}_DASAR', t, d=d) for d in DEPT) * I_
        for g_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
            y = F(0)
            for k in K:
                hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k); das = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
                bt = v('L1.9.BATAS_' + g_, t); y += hc * (min(das, bt) if bt else das) * v('L1.9.TARIF_' + g_, t)
            lr['BPJS_' + g_] = y
        for a, y in lr.items(): kum[a] = kum.get(a, F(0)) + y; put('TB', a, t, kum[a])
        ppnm_k += ppnm; pph25_k += v('L1.13.PPH25', t)
        nr = dict(KAS=kas, PIUTANG=sum(piut.values()), CKPN=-sum(ckpn.values()), UM_BELI=v('L1.14.UM_PEMASOK', t), PREPAID=PP[t]['akhir'],
                  PERS_BAHAN=sum(BH[t][m]['ev'] for m in M2), PERS_WIP=sum(CO[t][p]['wip1'] for p in P2), PERS_JADI=sum(CO[t][p]['fg1'] for p in P2),
                  PERS_MATERIAL=e7['mat'], PENYISIHAN_PERS=-e7['cad'], ASET_KONTRAK=e7['ak'], LIAB_KONTRAK=-e7['lk'], PIUTANG_RETENSI=e7['ret'],
                  UM_KONTRAK=-e7['um'], PROVISI_PEMELIHARAAN=-e7['prov'], PROVISI_RUGI_KONTRAK=-e7['rugi'], ASET_TETAP=sum(FA[t][a]['h'] for a in A),
                  AKUM=-sum(FA[t][a]['ak'] for a in A), ADP=sum(FA[t][a]['adp'] for a in A), ROU=LS[t]['rou'], LIAB_SEWA=-LS[t]['liab'],
                  ASET_PAJAK_TANGGUHAN=ptg, UTANG_USAHA=-ub, UTANG_LAIN=-ul, AKRUAL=-akr, UTANG_THR=-sdm('thr_ak'), UTANG_GAJI=-sdm('ug'), UTANG_BPJS=-sdm('ub'),
                  UTANG_BONUS=-sdm('bon_ak'), LIAB_IMBALAN=-imb, UTANG_PPH=-(utpph + pph25_k), PPH25=pph25_k, UTANG_PPN=-(ppn + ppnm_k), PPN_MASUK=ppnm_k,
                  UTANG_BANK=-(ki + rk), PROVISI=-prov, MODAL=-sa('L1.13.MODAL'), SALDO_LABA=-sl, AKUM_OCI=-aoci)
        for a, y in nr.items(): put('TB', a, t, y)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, ki=ki, rk=rk, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    return R


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/PRD-47/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    for r in csv.DictReader(open('/tmp/s7/f/PRD-47/tb_akhir.csv', encoding='utf-8')): H[('TB', r['akun'], r['periode'])] = r['nilai']
    return H


if __name__ == '__main__':
    R = hitung(); H = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key)
            n += 1
            try: ok = abs(float(m) - float(x)) <= max(0.5, 1e-9 * abs(float(x)))
            except (TypeError, ValueError): ok = False
            if not ok:
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'{n} sel dibanding, {bad} beda')
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    print('pos laporan tanpa hitung tangan:', [i for i in pl if not any(k[0] == i for k in R)])
    ak = [r['kunci'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))]
    sisa = [a for a in ak if ('TB', a) not in R]
    print('akun TB dihitung:', sum(('TB', a) in R for a in ak), 'dari', len(ak), '| tidak dihitung dan tidak nol di mesin:',
          [a for a in sisa if any(abs(float(H.get(('TB', a, t)) or 0)) > 0.5 for t in T)])
    pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
    print('pos rinci tanpa hitung tangan:', [i for i in pr if not any(k[0] == i for k in R)])
