"""Hitung tangan OPS-63 (E8 jam tertagih + E7 proyek) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran
mesin /tmp/s7/f/OPS-63 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum disalin dari OPS-52/tertutup/hitung_tangan.py
(registry L1 identik), diperluas untuk dua engine dan eliminasi; engine E8 dan E7 ditulis menurut bagian B-E.
Diperbarui untuk revisi registry 10 (tahap 1 dan 2). hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-63/'
MAS = D + 'masukan'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['anggota'], k_)] = v_
P, C, RR, SS, MM, G = (ANG[(x, 'E8')] for x in 'pcrsmg')
R7, I7, M7, S7, G7 = (ANG[(x, 'E7')] for x in 'rimsg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]


def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))


ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']


def raw(id_, bln_='*', **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    return d[bln_] if bln_ in d else d.get('*')


def v(id_, bln_='*', **ix):
    x = raw(id_, bln_, **ix)
    return F(0) if x in (None, '') else F(x)


def txt(id_, bln_='*', **ix): return raw(id_, bln_, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03
def dv(a, b): return a / b if b else F(0)


BASIS_POOL = ['JO', 'JO', 'JA', 'JA', 'JO', 'VO', 'JA', 'JO', 'JO', 'LU']      # tabel K-29
BASIS_7 = ['JO', 'JO', 'JM', 'LU', 'JM', 'JM', 'JO', 'EV', 'LU', 'EV']           # tabel K-129
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS63.'
E = 'L2.E8.'
S = 'L2.E7.'
JAM_, HW, LIS = P
TM, PER_, _, _ = C
RPR, RLY = R7
MHW, MLIS = MM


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
    PB8, PB7 = v(X + 'PORSI_BERSAMA_E8'), v(X + 'PORSI_BERSAMA_E7')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ================= B.1: volume, harga prinsipal atau agen, pendapatan (K-12 .. K-19)
    VP, VB, VK, PN, NET8, HRG, RSP = {}, {}, {}, {}, {}, {}, {}
    KANAL = {JAM_: TM, HW: PER_, LIS: PER_}
    for t in T:
        phw, plis = v(X + 'PRINSIPAL_HW', t), v(X + 'PRINSIPAL_LIS', t)
        HRG[(t, JAM_)] = v(X + 'TARIF_JAM_E8', t)
        HRG[(t, HW)] = v(X + 'HARGA_JUAL_HW', t) - (1 - phw) * (v(X + 'HARGA_BELI_HW', t) if 'perangkat keras diakui bruto juga untuk porsi agen' not in M else 0)
        HRG[(t, LIS)] = v(X + 'HARGA_JUAL_LIS', t) - (1 - plis) * v(X + 'HARGA_BELI_LIS', t)
        RSP[(t, HW, MHW)] = phw; RSP[(t, LIS, MLIS)] = plis if 'lisensi porsi agen ikut dibeli lewat persediaan' not in M else F(1)
        put(X + 'HARGA_EFEKTIF_HW', '', t, HRG[(t, HW)]); put(X + 'HARGA_EFEKTIF_LIS', '', t, HRG[(t, LIS)]); put(X + 'RESEP_HW', '', t, phw); put(X + 'RESEP_LIS', '', t, RSP[(t, LIS, MLIS)])
        for p in P:
            sv = sb = F(0)
            for c in C:
                ix = f'p={p}|c={c}'
                vj = v(X + 'PERMINTAAN_E8', t, p=p, c=c) - (v(X + 'TOLAK_UNIT_E8', t, p=p, c=c) if 'jam yang ditolak tetap ditagih' not in M else 0)
                vb_ = vj * (1 + SKV[t]); h = HRG[(t, p)] * (1 + SKH[t]) if KANAL[p] == c else F(0)
                kot = vb_ * h; dis = kot * v(X + 'DISKON_E8', t, p=p, c=c)
                sla = (kot - (dis if 'potongan SLA dihitung sebelum diskon' not in M else 0)) * v(X + 'SLA_E8', t, p=p, c=c)
                PN[(t, p, c)] = kot - dis - sla; sv += vb_; sb += v(X + 'VOL_TAK_TAGIH_E8', t, p=p, c=c)
                for nm, y in (('VOL_JUAL', vj), ('VOL_JUAL_BP', vb_), ('HARGA_BP', h), ('PDPT_KOTOR', kot), ('DISKON', dis), ('POTONGAN_SLA', sla), ('PDPT_NETO', PN[(t, p, c)])): put(E + nm, ix, t, y)
            VP[(t, p)], VB[(t, p)] = sv, sb; VK[(t, p)] = sv + (sb if 'jam tanpa tagihan tidak ikut dikerjakan' not in M else 0)
            for nm, y in (('VOL_JUAL_P', sv), ('VOL_BOCOR_P', sb), ('VOL_KERJA_P', VK[(t, p)])): put(E + nm, f'p={p}', t, y)
        for c in C:
            NET8[(t, c)] = sum(PN[(t, p, c)] for p in P); put(E + 'IF_PDPT_NETO', f'c={c}', t, NET8[(t, c)])
            put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(R[(E + 'VOL_JUAL_BP', f'p={p}|c={c}')][t] for p in P))
        put(E + 'IF_PDPT_INTERNAL', '', t, sum(NET8[(t, c)] * v(X + 'PORSI_INTERNAL_E8', t, c=c) for c in C))
    AKK, LMK, TAG, DP8, DPPN8 = {}, {}, {}, {}, {}
    for c in C:
        ak0, um0 = sa(E + 'ASET_BELUM_TAGIH', c=c), sa(E + 'PDPT_MUKA', c=c)
        for t in T:
            n_ = NET8[(t, c)]; ak = n_ * v(X + 'HARI_WIP_E8', t, c=c) / DAYS[t]; tr = v(X + 'UM_KLIEN_E8', t, c=c)
            dk = min(um0 + tr, n_); um0 = um0 + tr - dk; pi_ = v(X + 'PORSI_INTERNAL_E8', t, c=c)
            TAG[(t, c)] = n_ - (ak - ak0) - (dk if 'dasar tagihan lupa mengurangkan pendapatan dari uang muka' not in M else 0)
            ak0 = ak; AKK[(t, c)], LMK[(t, c)] = ak, um0
            DP8[(t, c)] = TAG[(t, c)] * (1 - (pi_ if 'penjualan internal tetap menjadi dasar piutang' not in M else 0))
            DPPN8[(t, c)] = (TAG[(t, c)] + (tr if 'uang muka konsultasi tidak masuk dasar PPN' not in M else 0)) * (1 - pi_)
            for nm, y in (('ASET_BELUM_TAGIH', ak), ('DIAKUI_DARI_MUKA', dk), ('PDPT_MUKA', um0), ('TAGIHAN', TAG[(t, c)]), ('IF_DASAR_PIUTANG', DP8[(t, c)]), ('IF_DASAR_PPN', DPPN8[(t, c)])): put(E + nm, f'c={c}', t, y)

    # ================= C.1: jam orang, utilisasi, bahan, dinas, subkon (K-10, K-11, K-20 .. K-27)
    JO, JA, UTP, TSR, JH, PK, INV, DN, SBK, BLN = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        ju = {(p, r): v(X + 'JAM_UNIT_E8', t, p=p, r=r) for p in P for r in RR}
        ul = {p: v(X + 'ULANG_PCT_E8', t, p=p) for p in P}; qc = {p: v(X + 'QC_PCT_E8', t, p=p) for p in P}; tg = {p: v(X + 'TUNGGU_PCT_E8', t, p=p) for p in P}
        for p in P:
            JO[(t, p)] = VK[(t, p)] * sum(ju[(p, r)] for r in RR) * (1 + ul[p] + qc[p] + tg[p])
            JA[(t, p)] = VK[(t, p)] * sum(v(X + 'JAM_ALAT_UNIT_E8', t, p=p, s=s) for s in SS) * (1 + ul[p])
            put(E + 'JAM_ORANG_P', f'p={p}', t, JO[(t, p)]); put(E + 'JAM_ALAT_P', f'p={p}', t, JA[(t, p)])
        jb, jk, uu = {}, {}, {}; tgh = F(0)
        for r in RR:
            js = v(X + 'JAM_HARI_E8', t, r=r); hh = HK[t] - v(X + 'HARI_ABSEN_E8', t, r=r); org = v('L1.9.HC_DASAR', t, k='LANGSUNG') * v(X + 'PORSI_PERAN_E8', t, r=r)
            hr = v(X + 'HC_HARIAN_E8', t, r=r); jt = (org + hr) * js * hh; jk[r] = jt + v(X + 'JAM_LEMBUR_E8', t, r=r); JH[(t, r)] = hr * js * hh
            a1 = sum(VP[(t, p)] * ju[(p, r)] for p in P); a2 = sum(VB[(t, p)] * ju[(p, r)] for p in P)
            a3, a4, a5 = (sum(VK[(t, p)] * ju[(p, r)] * z[p] for p in P) for z in (ul, qc, tg)); jb[r] = a1 + a2 + a3 + a4 + (a5 if 'jam menunggu klien tidak memakan kapasitas' not in M else 0); uu[r] = dv(jb[r], jt); tgh += a1
            for nm, y in (('HC_PERAN', org), ('JAM_TERSEDIA', jt), ('JAM_KAPASITAS', jk[r]), ('JAM_HARIAN', JH[(t, r)]), ('JAM_TERTAGIH', a1), ('JAM_BOCOR', a2), ('JAM_ULANG', a3), ('JAM_QC', a4), ('JAM_TUNGGU', a5), ('JAM_DIBUTUHKAN', jb[r]), ('UTIL_TOTAL', uu[r])): put(E + nm, f'r={r}', t, y)
        put(X + 'JAM_TERTAGIH_MEMO', '', t, tgh)
        UTP[t] = max(uu.values()); TSR[t] = min(F(1), dv(sum(jb.values()), sum(jk.values()))); put(E + 'UTIL_PENENTU', '', t, UTP[t]); put(E + 'TERSERAP_PCT', '', t, TSR[t])
        for p in P:
            for m in MM:
                PK[(t, p, m)] = VK[(t, p)] * RSP.get((t, p, m), F(0)) * (1 + (ul[p] if 'pengerjaan ulang tidak menambah pemakaian perangkat' not in M else 0)) * (1 + v(X + 'SELISIH_PAKAI_E8', t, m=m)); put(E + 'PAKAI', f'p={p}|m={m}', t, PK[(t, p, m)])
            DN[(t, p)] = VK[(t, p)] * v(X + 'DINAS_UNIT_E8', t, p=p) * v(X + 'TARIF_DINAS_E8', t, p=p) * (IINF[t] if 'biaya perjalanan tanpa indeks inflasi' not in M else 1)
            SBK[(t, p)] = VK[(t, p)] * v(X + 'SUBKON_UNIT_E8', t, p=p) * IINF[t]; BLN[(t, p)] = v(E + 'BIAYA_LAIN', t, p=p)
            for nm, y in (('BIAYA_DINAS', DN[(t, p)]), ('BIAYA_SUBKON', SBK[(t, p)]), ('BIAYA_LAIN', BLN[(t, p)]), ('PDPT_TAGIH_DINAS', DN[(t, p)] * v(X + 'TAGIH_DINAS_E8', t, p=p) * (dv(VP[(t, p)], VK[(t, p)]) if 'perjalanan untuk pekerjaan tanpa tagihan ikut ditagih ulang' not in M else 1))): put(E + nm, f'p={p}', t, y)
        put(E + 'UM_DINAS', '', t, sum(DN[(t, p)] for p in P) * v(X + 'HARI_UM_DINAS_E8', t) / DAYS[t]); put(E + 'IF_PDPT_SAMPINGAN', '', t, sum(R[(E + 'PDPT_TAGIH_DINAS', f'p={p}')][t] for p in P))
    HBELI = {MHW: 'HARGA_BELI_HW', MLIS: 'HARGA_BELI_LIS'}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m); pm = {t: sum(PK[(t, p, m)] for p in P) for t in T}
        for i, t in enumerate(T):
            tgt = pm[nxt(i)] * v(X + 'DIO_BAHAN_E8', t, m=m) / DAYS[t]; bu = max(F(0), pm[t] + tgt - su); hb = v(X + HBELI[m], t) * (1 + SKB[t])
            brp = bu * hb; hr = dv(sv + brp, su + bu); su, sv = su + bu - pm[t], sv + brp - pm[t] * hr
            INV[(t, m)] = dict(brp=brp, hr=hr, hb=hb, saldo=sv)
            for nm, y in (('PAKAI_M', pm[t]), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('BELI_RP', brp), ('HARGA_RATA', hr), ('PAKAI_RP', pm[t] * hr), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)): put(E + nm, f'm={m}', t, y)

    # ---------------- I, J. aset tetap, sewa, prepaid (lapis umum)
    FA = {t: {} for t in T}
    for a in A:
        tuj = txt('L1.11.TUJUAN', a=a); umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a); tgl = txt('L1.11.TGL', a=a)
        siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
        harga, akum, adp = v('L1.11.HARGA_AWAL', a=a), v('L1.11.AKUM_AWAL', a=a), F(0)
        for t in T:
            d = dict(capex=v('L1.11.CAPEX', t, a=a), peny=F(0), hasil=F(0), laba=F(0), tuj=tuj)
            adp += d['capex']
            if siap == t: harga += adp; adp = F(0)
            if lepas == t:
                d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a); d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
            else:
                st0 = tgl or siap
                if harga and st0 and mi(st0) <= mi(t) < mi(st0) + umur:
                    d['peny'] = (harga - sisa) / umur; akum += d['peny']
            d.update(h=harga, ak=akum, adp=adp); FA[t][a] = d
            for nm, x in (('PENY', d['peny']), ('HARGA', harga), ('AKUM', akum), ('ADP', adp), ('LABA_JUAL', d['laba']), ('NILAI_BUKU', harga - akum)):
                put('L1.11.' + nm, f'a={a}', t, x)
    LS = {}
    for l in L_:
        tuj = txt('L1.12.TUJUAN_SEWA', l=l); mulai = txt('L1.12.MULAI_SEWA', l=l); masa = v('L1.12.MASA_SEWA', l=l)
        rs = v('L1.12.DISKONTO', l=l) / 12
        liab, rou, pv = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l), F(0)
        for t in T:
            bayar = v('L1.12.BAYAR_SEWA', t, l=l); peny = F(0); tambah = F(0)
            if t == mulai:
                pv = bayar * (1 - (1 + rs) ** (-int(masa))) / rs * (1 + rs); tambah = pv
            bunga = liab * rs
            liab = liab + tambah + bunga - bayar
            if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa: peny = pv / masa
            rou = rou + tambah - peny
            LS[(t, l)] = dict(tuj=tuj, bunga=bunga, bayar=bayar, peny=peny, liab=liab, rou=rou, pokok=bayar - bunga)
            for nm, x in (('PENY_ROU', peny), ('BUNGA_SEWA', bunga), ('LIAB_SEWA', liab), ('ROU', rou)):
                put('L1.12.' + nm, f'l={l}', t, x)
    PP = {}
    pre = sa('L1.12.PREPAID_SALDO'); masa = v('L1.12.MASA_MANFAAT')
    sm = raw('L1.12.SISA_MASA_AWAL'); mef = masa if sm in (None, '') else F(sm)
    sisa_aw = pre; cic = dv(pre, mef)
    for t in T:
        am_aw = min(sisa_aw, cic); sisa_aw -= am_aw
        am = am_aw + sum(dv(v('L1.12.PREPAID_BAYAR', tb), masa) for tb in T if mi(tb) <= mi(t) < mi(tb) + masa)
        bayar = v('L1.12.PREPAID_BAYAR', t); pre = pre + bayar - am
        PP[t] = dict(amort=am, bayar=bayar, akhir=pre); put('L1.12.PREPAID_AMORT', '', t, am); put('L1.12.PREPAID_SALDO', '', t, pre)
    def peny_tuj(t, u):
        return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + sum(LS[(t, l)]['peny'] for l in L_ if LS[(t, l)]['tuj'] == u)

    # ---------------- H. SDM (K-50..K-58), upah harian dan premi (K-52)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:])
        uvar = sum(JH[(t, r)] for r in RR) * v('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKU[t])
        put(E + 'UPAH_VARIABEL', '', t, uvar); put(E + 'IF_UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            put('L1.9.HC', f'k={k}', t, hc)
            dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
            gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
            uh = uvar if k == 'LANGSUNG' else F(0)
            thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            def mb(x, bid):
                b = v(bid, t); return min(x, b) if b else x
            kes = hc * mb(dasar, 'L1.9.BATAS_KES') * v('L1.9.TARIF_KES', t); jht = hc * mb(dasar, 'L1.9.BATAS_JHT') * v('L1.9.TARIF_JHT', t)
            jkk = hc * mb(dasar, 'L1.9.BATAS_JKK') * v('L1.9.TARIF_JKK', t); jkm = hc * mb(dasar, 'L1.9.BATAS_JKM') * v('L1.9.TARIF_JKM', t)
            jp = hc * mb(dasar, 'L1.9.BATAS_JP') * v('L1.9.TARIF_JP', t)
            bpjs = kes + jht + jkk + jkm + jp
            thr_bayar = thr_b[k] + thr if nm_ == int(v('L1.9.BULAN_THR', t)) else F(0); thr_b[k] += thr - thr_bayar
            bon_bayar = bon_b[k] + bon if nm_ == int(v('L1.9.BULAN_BONUS', t)) else F(0); bon_b[k] += bon - bon_bayar
            tot = gaji + uh + thr + bon + bpjs
            ug = (gaji + uh) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]; ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
            SD[t][k] = dict(gaji=gaji, uh=uh, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, tot=tot, ug=ug, ub=ub,
                            thr_ak=thr_b[k], bon_ak=bon_b[k])
            for nm, x in (('GAJI_BULANAN', gaji), ('UPAH_HARIAN', uh), ('THR', thr), ('BONUS', bon), ('KES', kes), ('JHT', jht), ('JKK', jkk),
                          ('JKM', jkm), ('JP', jp), ('BIAYA_SDM', tot), ('UTANG_GAJI', ug), ('UTANG_BPJS', ub), ('UTANG_THR', thr_b[k]),
                          ('UTANG_BONUS', bon_b[k])):
                put('L1.9.' + nm, f'k={k}', t, x)

    # ================= D, E.1: pengembangan, pool, faktor serap, upah, beban pokok E8 (K-28 .. K-37)
    CO, KAP = {}, {}; spg = sa(E + 'SALDO_PENGEMBANGAN')
    for t in T:
        I = IINF[t]; tl, sf = SD[t]['TIDAK_LANGSUNG']['tot'] * PB8, SD[t]['STAF_PABRIK']['tot'] * PB8
        lg_ = SD[t]['LANGSUNG']['tot'] * (PB8 if 'upah langsung konsultan tanpa porsi biaya bersama' not in M else 1); lgp = SD[t]['LANGSUNG']['tot'] * PB8
        pk = v(X + 'PORSI_KAPITAL_E8', t); ms = v(X + 'MASA_AMORT_E8')
        ktl = tl * pk if 'kapitalisasi SDM tidak langsung tanpa porsi biaya bersama' not in M else SD[t]['TIDAK_LANGSUNG']['tot'] * pk; kst = sf * pk
        KAP[t] = ktl + (kst if 'kapitalisasi pengembangan tanpa gaji staf' not in M else 0)
        am = sum(dv(KAP[u], ms) for u in T if 0 <= mi(t) - mi(u) < ms) + (sa(E + 'SALDO_PENGEMBANGAN') / ms if 'saldo pembuka pengembangan diamortisasi walau sisa masa kosong' in M else 0); spg += KAP[t] - am
        nil = [tl - ktl, sf - kst, peny_tuj(t, 'PABRIK') * PB8, v(X + 'PEML_ALAT_E8', t) * I, v(X + 'KENDARAAN_E8', t) * I, v(X + 'LISENSI_E8', t) * I,
               v(X + 'UTIL_E8', t) * I * (1 + SKE[t]), v(X + 'ASURANSI_E8', t) * I, v(X + 'PELATIHAN_E8', t) * I, v(X + 'FASILITAS_E8', t) * I]
        bas = {'JO': {p: JO[(t, p)] for p in P}, 'JA': {p: JA[(t, p)] for p in P}, 'VO': {p: VK[(t, p)] for p in P}, 'LU': {p: v(E + 'LUAS_JASA', t, p=p) for p in P}}
        sjo, sja = sum(bas['JO'].values()), sum(bas['JA'].values())
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * sja * I; kg = v(E + 'POOL_KENDARAAN_TARIF', t) * sjo * I; ug_ = v(E + 'POOL_UTIL_OPS_TARIF', t) * sja * I * (1 + SKE[t])
        ovg = {p: dv((pg + ug_) * JA[(t, p)], sja) + dv(kg * JO[(t, p)], sjo) for p in P}
        var = [nil[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [nil[i] - var[i] for i in range(10)]
        rs_ = UTP[t] / v(X + 'KAP_NORMAL_E8', t); fs = min(F(1), rs_) if 'faktor serap konsultan tanpa batas atas 1' not in M else rs_
        ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser); ovh = dict(ovg)
        for i in range(10):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            if not sb: idle += var[i] + ser[i]
            for p in P: ovh[p] += dv((var[i] + ser[i]) * b[p], sb)
            put(E + 'POOL_NILAI', f'g={G[i]}', t, nil[i])
        hb_ = 'hr' if 'barang terjual dinilai harga beli bulan itu' not in M else 'hb'; tsu = lg_ * TSR[t]; bch = lgp * (1 - TSR[t]); hp = {}
        for p in P:
            bb = sum(PK[(t, p, m)] * INV[(t, m)][hb_] for m in MM); up = tsu * JO[(t, p)] / sjo; hp[p] = bb + up + DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] + ovh[p]
            for m in MM: put(E + 'BIAYA_BAHAN', f'p={p}|m={m}', t, PK[(t, p, m)] * INV[(t, m)][hb_])
            for nm, y in (('UPAH_PRODUK', up), ('OVH_GERAK', ovg[p]), ('OVH_PRODUK', ovh[p]), ('HPP', hp[p])): put(E + nm, f'p={p}', t, y)
        tunai = sum(nil[3:]) + pg + kg + ug_
        hpp8 = sum(hp.values()) + idle + bch + (am if 'amortisasi pengembangan tidak masuk beban pokok' not in M else 0)
        CO[t] = dict(ovt=tunai + sum(DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] for p in P), spg=spg, am=am, hpp=hpp8, beli=sum(INV[(t, m)]['brp'] for m in MM), pers=sum(INV[(t, m)]['saldo'] for m in MM),
                     bje=sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) for c in C), idle=idle, bch=bch)
        for nm, y in (('POOL_PEML_ALAT', nil[3] + pg), ('POOL_KENDARAAN', nil[4] + kg), ('POOL_LISENSI', nil[5]), ('POOL_UTIL_OPS', nil[6] + ug_), ('POOL_ASURANSI_OPS', nil[7]), ('POOL_PELATIHAN', nil[8]), ('POOL_PEML_FASILITAS', nil[9]),
                      ('POOL_TUNAI', tunai), ('FAKTOR_SERAP', fs), ('IDLE', idle), ('TERSERAP_UPAH', tsu), ('BENCH', bch), ('VARIANS', F(0)), ('KAPITAL_PENGEMBANGAN', KAP[t]), ('AMORT_PENGEMBANGAN', am), ('SALDO_PENGEMBANGAN', spg), ('KAPITAL_SDM_TL', ktl), ('KAPITAL_STAF', kst), ('IF_HPP', hpp8),
                      ('IF_OVH_TUNAI', CO[t]['ovt']), ('IF_BELI', CO[t]['beli'])): put(E + nm, '', t, y)

    # ================= E7: anggaran, volume, biaya, progres, pendapatan, termin (K-110 .. K-137)
    PEM = {RPR: txt(X + 'PEMILIK_PROYEK'), RLY: txt(X + 'PEMILIK_LAYANAN')}; E7X = {}
    s7 = {r: dict(vo=sa(S + 'VO_SAH_KUM', r=r), vv={i: sa(S + 'VOL_VO_KUM', r=r, i=i) for i in I7}, ev=sa(S + 'EV_KUM', r=r), bk=sa(S + 'BIAYA_KUM', r=r), pk=sa(S + 'PDPT_KUM', r=r), um=sa(S + 'UM_SALDO', r=r),
                  ret=sa(S + 'RETENSI_SALDO', r=r), neto=sa(S + 'NETO_KONTRAK', r=r), prov=sa(S + 'PROVISI_PEML', r=r), rugi=sa(S + 'RUGI_KONTRAK_SALDO', r=r)) for r in R7}
    KO = {(i, m): v(X + 'KOEF_E7', i=i, m=m) for i in I7 for m in M7}
    VT = {(t, r, i): v(X + 'VOL_ITEM_E7', t, r=r, i=i) * v(X + 'KURVA_E7', t, r=r, i=i) * (1 + SKV[t]) + v(S + 'VOL_VO', t, r=r, i=i) for t in T for r in R7 for i in I7}
    PK7 = {(t, r, m): sum(VT[(t, r, i)] * KO[(i, m)] for i in I7) * (1 + v(X + 'SELISIH_PAKAI_E7', t, m=m)) for t in T for r in R7 for m in M7}
    MT = {}
    for m in M7:
        q, s_, cd = sa(S + 'STOK_UNIT', m=m), sa(S + 'SALDO_MATERIAL', m=m), sa(S + 'CAD_USANG_BAHAN', m=m); pm = {t: sum(PK7[(t, r, m)] for r in R7) for t in T}
        for n_, t in enumerate(T):
            tgt = pm[nxt(n_)] * v(X + 'DIO_E7', t, m=m) / DAYS[t]; bu = max(F(0), pm[t] + tgt - q); brp = bu * v(X + 'HARGA_LOKAL_E7', t, m=m) * (1 + SKB[t])
            hr = dv(s_ + brp, q + bu); q, s_ = q + bu - pm[t], s_ + brp - pm[t] * hr; cb = s_ * v(X + 'USANG_E7', t, m=m); MT[(t, m)] = dict(brp=brp, hr=hr, s=s_, cad=cb, bu=cb - cd); cd = cb
            for nm, y in (('PAKAI_M', pm[t]), ('BELI_UNIT', bu), ('BELI_RP', brp), ('HARGA_RATA', hr), ('SALDO_MATERIAL', s_), ('CAD_USANG_BAHAN', cb), ('STOK_UNIT', q)): put(S + nm, f'm={m}', t, y)
    for t in T:
        I = IINF[t]; Z = {}
        for r in R7:
            bsr = {i: sum(KO[(i, m)] * v(X + 'HARGA_ANGGARAN_E7', t, m=m) for m in M7) + v(X + 'UPAH_ANGGARAN_E7', t, r=r, i=i) + v(X + 'ALAT_ANGGARAN_E7', t, r=r, i=i) for i in I7}
            vr = {i: v(X + 'VOL_ITEM_E7', t, r=r, i=i) for i in I7}; rl = sum(vr[i] * bsr[i] for i in I7); ovr = v(X + 'OVH_ANGGARAN_E7', t, r=r); nka = v(X + 'HARGA_KONTRAK_E7', t, r=r) if 'nilai kontrak langsung diabaikan dan memakai anggaran' not in M else rl + ovr
            nvo = F(0)
            for i in I7:
                vv = v(S + 'VOL_VO', t, r=r, i=i); s7[r]['vv'][i] += vv
                hv = raw(S + 'HARGA_VO', t, r=r, i=i); nvo += vv * (F(hv) if hv not in (None, '') and 'VO dinilai harga kontrak bukan harga VO yang diisi' not in M else nka * bsr[i] / rl)
            sah = nvo * (v(S + 'VO_SAH_PCT', t, r=r) if 'VO belum tertulis dianggap sah seluruhnya' not in M else 1); s7[r]['vo'] += sah; ne = nka + s7[r]['vo']
            evb = sum(VT[(t, r, i)] * bsr[i] for i in I7); s7[r]['ev'] += evb; bac = sum((vr[i] + s7[r]['vv'][i]) * bsr[i] for i in I7); pro = s7[r]['ev'] / bac
            Z[r] = dict(ovr=ovr, nka=nka, ne=ne, evb=evb, bac=bac, pro=pro)
            for nm, y in (('RAP_TOTAL', rl + ovr), ('NILAI_KONTRAK_AWAL', nka), ('NILAI_VO_SAH', sah), ('NILAI_EFEKTIF', ne), ('EV_BULAN', evb), ('EV_KUM', s7[r]['ev']), ('BAC_KUM', bac), ('PROGRES_KUM', pro)): put(S + nm, f'r={r}', t, y)
            for i in I7: put(S + 'VOL_TERPASANG', f'r={r}|i={i}', t, VT[(t, r, i)]); put(S + 'BIAYA_SATUAN_RAP', f'r={r}|i={i}', t, bsr[i])
        jsr = {(r, s): sum(VT[(t, r, i)] * v(X + 'JAM_SD_E7', t, i=i, s=s) for i in I7) for r in R7 for s in S7}; jm = {r: sum(jsr[(r, s)] for s in S7) for r in R7}; ut = {}
        for s in S7:
            jt = HK[t] * v(X + 'SHIFT_E7', t, s=s) * v(X + 'JAM_SHIFT_E7', t, s=s) * v(X + 'UNIT_SD_E7', t, s=s) * (1 - v(X + 'HENTI_E7', t, s=s))
            ut[s] = dv(sum(jsr[(r, s)] for r in R7) * (1 - (v(S + 'PORSI_SEWA', t, s=s) if 'utilisasi lingkungan proyek memuat jam yang disewa' not in M else 0)), jt); put(S + 'JAM_TERSEDIA', f's={s}', t, jt); put(S + 'UTILISASI', f's={s}', t, ut[s])
        fs = min(F(1), max(ut.values()) / v(X + 'KAP_NORMAL_E7', t)); put(S + 'FAKTOR_SERAP', '', t, fs); put(S + 'UTIL_PENENTU', '', t, max(ut.values()))
        ps = {(r, i): v(X + 'PORSI_SUBKON_E7', t, r=r, i=i) for r in R7 for i in I7}
        sbk = {r: sum(VT[(t, r, i)] * ps[(r, i)] * v(X + 'HARGA_SUBKON_E7', t, r=r, i=i) for i in I7) for r in R7}
        sew = {r: sum(jsr[(r, s)] * v(S + 'PORSI_SEWA', t, s=s) * v(S + 'TARIF_SEWA', t, s=s) for s in S7) for r in R7}
        jo = {r: sum(VT[(t, r, i)] * v(X + 'JAM_ORANG_E7', t, i=i) * (1 - (ps[(r, i)] if 'jam orang proyek tidak dikurangi porsi subkon' not in M else 0)) for i in I7) for r in R7}; jot = sum(jo.values())
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB7, SD[t]['STAF_PABRIK']['tot'] * PB7, peny_tuj(t, 'PABRIK') * PB7, v(X + 'KANTOR_E7', t) * I, v(X + 'UTIL_E7', t) * I * (1 + SKE[t]), v(X + 'PEML_E7', t) * I,
               v(X + 'KESELAMATAN_E7', t) * I, v(X + 'ASURANSI_E7', t) * I, v(X + 'PENGAMANAN_E7', t) * I, v(X + 'UJI_MUTU_E7', t) * I]
        ev = {r: Z[r]['evb'] for r in R7}; bas = {'JO': jo, 'JM': jm, 'EV': ev, 'LU': {r: v(S + 'LUAS_LOKASI', t, r=r) for r in R7}}; sjm, sev = sum(jm.values()), sum(ev.values())
        g5 = v(S + 'POOL_UTIL_LAP_TARIF', t) * sjm * I * (1 + SKE[t]); g6 = v(S + 'POOL_PEML_ALAT_TARIF', t) * sjm * I; g10 = v(S + 'POOL_UJI_MUTU_TARIF', t) * sev * I
        ovg = {r: dv((g5 + g6) * jm[r], sjm) + dv(g10 * ev[r], sev) for r in R7}; ovh = dict(ovg) if 'bagian mengikuti kegiatan tidak masuk overhead proyek' not in M else {r: F(0) for r in R7}
        var = [nil[g] * v(S + 'POOL_VAR_PCT', t, g=G7[g]) for g in range(10)]; tet = [nil[g] - var[g] for g in range(10)]; ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser)
        for g in range(10):
            b = bas[BASIS_7[g]]; sb = sum(b.values())
            if not sb: idle += var[g] + ser[g]
            for r in R7: ovh[r] += dv((var[g] + ser[g]) * b[r], sb)
            put(S + 'POOL_NILAI', f'g={G7[g]}', t, nil[g])
        lg7 = SD[t]['LANGSUNG']['tot'] * (PB7 if 'upah langsung proyek tanpa porsi biaya bersama' not in M else 1)
        if not jot or 'tenaga langsung masuk beban menganggur walau ada jam orang' in M: idle += SD[t]['LANGSUNG']['tot'] * PB7  # K-131 (revisi 11)
        put(S + 'IDLE', '', t, idle)
        n7, d7, p7 = {c: F(0) for c in C}, {c: F(0) for c in C}, {c: F(0) for c in C}; hpp7 = idle + sum(MT[(t, m)]['bu'] for m in M7); aol = lol = F(0); TBS = dict(bhn=F(0), pml=F(0), rgi=F(0))
        for r in R7:
            z, q = Z[r], s7[r]; bb = sum(PK7[(t, r, m)] * MT[(t, m)]['hr'] for m in M7); up = dv(lg7 * jo[r], jot)
            bk = bb + up + sbk[r] + sew[r] + ovh[r] + v(S + 'MOBIL_DEMOB', t, r=r) + (v(S + 'OVH_TUNDA', t, r=r) if 'overhead keterlambatan tidak masuk biaya kontrak' not in M else 0); q['bk'] += bk
            eac = q['bk'] + (z['bac'] - q['ev']) * (1 + v(X + 'OVERRUN_E7', t, r=r)) + z['ovr'] * (1 - (z['pro'] if 'sisa overhead proyek tidak dikurangi progres' not in M else 0))
            poc = F(0) if eac == 0 else min(F(1), q['bk'] / eac); pd = z['ne'] * poc - q['pk']; q['pk'] += pd
            tb = z['ne'] * v(X + 'TERMIN_E7', t, r=r); ump = v(X + 'UM_E7', t, r=r); umd = z['nka'] * ump if txt(X + 'BULAN_TTD_E7', r=r) == t else F(0); pot = min(q['um'] + umd, tb * ump); q['um'] += umd - pot
            rd = tb * v(X + 'RETENSI_E7', t, r=r); rc = q['ret'] + rd if txt(X + 'BULAN_SERAH_E7', r=r) == t else F(0); q['ret'] += rd - rc; q['neto'] += pd - tb; ak, lk = max(F(0), q['neto']), max(F(0), -q['neto'])
            bpm = pd * v(X + 'GARANSI_E7', t, r=r); q['prov'] += bpm - v(X + 'BIAYA_PERBAIKAN_E7', t, r=r); rt = max(F(0), eac - z['ne']) * (1 - poc); brg = rt - q['rugi']; q['rugi'] = rt
            c = PEM[r]; tgp = tb - pot - rd + rc; n7[c] += pd; d7[c] += tgp; p7[c] += (umd if 'dasar PPN proyek tanpa uang muka diterima' not in M else 0) + tb - pot
            hpp7 += bk + bpm + brg; aol += ak + q['ret']; lol += lk + q['um'] + q['prov'] + rt; TBS['bhn'] += bb; TBS['pml'] += bpm; TBS['rgi'] += brg
            for nm, y in (('BIAYA_BAHAN_R', bb), ('UPAH_PROYEK', up), ('BIAYA_SUBKON_SEWA', sbk[r] + sew[r]), ('OVH_PROYEK', ovh[r]), ('OVH_GERAK', ovg[r]), ('BIAYA_KONTRAK', bk), ('BIAYA_KUM', q['bk']), ('EAC', eac), ('POC_KUM', poc), ('PDPT_KUM', q['pk']), ('PDPT_POC', pd),
                          ('TERMIN_BRUTO', tb), ('UM_DITERIMA', umd), ('POTONG_UM', pot), ('UM_SALDO', q['um']), ('RETENSI_DITAHAN', rd), ('RETENSI_CAIR', rc), ('RETENSI_SALDO', q['ret']), ('TAGIH_PIUTANG', tgp), ('NETO_KONTRAK', q['neto']), ('ASET_KONTRAK', ak), ('LIAB_KONTRAK', lk),
                          ('BEBAN_PEML', bpm), ('PROVISI_PEML', q['prov']), ('BEBAN_RUGI', brg), ('RUGI_KONTRAK_SALDO', rt), ('JAM_ORANG_R', jo[r]), ('JAM_MESIN_R', jm[r])): put(S + nm, f'r={r}', t, y)
        bjc = {c: (v(S + 'NILAI_DITAWAR', t, c=c) + v(S + 'NILAI_DILEWATI', t, c=c)) * v(S + 'TARIF_TELAAH', t, c=c) + v(S + 'NILAI_DITAWAR', t, c=c) * v(S + 'WIN_RATE', t, c=c) * v(S + 'TARIF_AWAL', t, c=c) for c in C}
        beli7 = sum(MT[(t, m)]['brp'] for m in M7) + sum(sbk.values()) + sum(sew.values()); ot7 = sum(nil[3:]) + g5 + g6 + g10
        E7X[t] = dict(net=n7, dp=d7, dppn=p7, hpp=hpp7, beli=beli7, pers=sum(MT[(t, m)]['s'] - MT[(t, m)]['cad'] for m in M7), aol=aol, lol=lol, ovt=ot7, bje=sum(bjc.values()), nil=nil, g5=g5, g6=g6, g10=g10, sbk=sum(sbk.values()), sew=sum(sew.values()), idle=idle, usang=sum(MT[(t, m)]['bu'] for m in M7), **TBS)
        for c in C: put(S + 'BEBAN_JUAL_LAIN', f'c={c}', t, bjc[c]); put(S + 'IF_PDPT_NETO', f'c={c}', t, n7[c]); put(S + 'IF_DASAR_PIUTANG', f'c={c}', t, d7[c]); put(S + 'IF_DASAR_PPN', f'c={c}', t, p7[c])
        put(S + 'IF_HPP', '', t, hpp7); put(S + 'IF_BELI', '', t, beli7); put(S + 'IF_OVH_TUNAI', '', t, ot7); put(S + 'BEBAN_USANG', '', t, E7X[t]['usang'])
        g_ = lambda i, **k: R[(i, '|'.join(f'{a}={b}' for a, b in k.items()))][t]
        put(X + 'FSLI_5', '', t, sum(SBK[(t, p)] for p in P) + E7X[t]['sbk'] + E7X[t]['sew']); put(X + 'FSLI_10', '', t, sum(g_(S + 'ASET_KONTRAK', r=r) for r in R7) + sum(AKK[(t, c)] for c in C))
        put(X + 'FSLI_11', '', t, sum(g_(S + 'LIAB_KONTRAK', r=r) for r in R7) + s7[RPR]['um'] + sum(LMK[(t, c)] for c in C)); put(X + 'FSLI_12', '', t, s7[RLY]['um']); put(X + 'FSLI_16', '', t, g_(E + 'HPP', p=HW) + g_(E + 'HPP', p=LIS))
        put(X + 'FSLI_1', '', t, sum(PN[(t, JAM_, c)] for c in C)); put(X + 'FSLI_4', '', t, sum(g_(E + 'UPAH_PRODUK', p=p) for p in P) + CO[t]['bch'] + sum(g_(S + 'UPAH_PROYEK', r=r) for r in R7))

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA') , ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sum(sa(E + 'ASET_BELUM_TAGIH', c=c) for c in C) + sa(E + 'UM_DINAS') + sum(sa(S + 'SALDO_MATERIAL', m=m) - sa(S + 'CAD_USANG_BAHAN', m=m) for m in M7)
            + sum(sa(S + 'ASET_KONTRAK', r=r) + sa(S + 'RETENSI_SALDO', r=r) for r in R7) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(S + z, r=r) for z in ('LIAB_KONTRAK', 'UM_SALDO', 'PROVISI_PEML', 'RUGI_KONTRAK_SALDO') for r in R7)
            + sum(sa(E + 'PDPT_MUKA', c=c) for c in C))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]; e8, e7 = CO[t], E7X[t]; netc = {c: NET8[(t, c)] + e7['net'][c] for c in C}; pin = R[(E + 'IF_PDPT_INTERNAL', '')][t]
        dgs = R[(E + 'IF_PDPT_SAMPINGAN', '')][t]; pend = sum(netc.values()) + dgs - pin
        hpp = e8['hpp'] + e7['hpp'] - (pin if 'penjualan internal tidak dieliminasi dari beban pokok' not in M else 0)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(R[(E + 'IF_VOL_JUAL', f'c={c}')][t] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(netc[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = e8['bje'] + e7['bje']
        piut = {c: (DP8[(t, c)] + e7['dp'][c]) * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t)
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + CO[t]['am']
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = (sum((DPPN8[(t, c)] + e7['dppn'][c]) * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + dgs) * TPPN
        beli = e8['beli'] + e7['beli'] - pin
        ovt = e8['ovt'] + e7['ovt']
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + (pin if 'PPN masukan atas pembelian internal ikut dikreditkan' in M else 0) + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = (beli + (pin if 'utang usaha tanpa pengurangan pembelian internal' in M else 0)) * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = e8['pers'] + e7['pers']
        aol = e7['aol'] + sum(AKK[(t, c)] for c in C) + R[(E + 'UM_DINAS', '')][t]; lol = e7['lol'] + sum(LMK[(t, c)] for c in C) + (SD[t]['LANGSUNG']['ug'] if 'utang gaji langsung dicatat lagi di liabilitas engine' in M else 0)
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + lol + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - KAP[t]
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + CO[t]['spg'] + ptg
        liabx = mkl + sum(pinj.values()) + sum(LS[(t, l)]['liab'] for l in L_)
        ek = sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)) + sl + aoci
        for nmx, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain),
                       ('EBIT', ebit), ('PENY_TOTAL', peny), ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb),
                       ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl), ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx),
                       ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                       ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nmx, '', t, y)
        for nmx, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain),
                       ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)),
                       ('PPH_FINAL', F(0)), ('SALDO_PPH_FINAL', F(0)), ('MODAL', sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t))), ('AKUM_OCI', aoci), ('SALDO_LABA', sl)):
            put('L1.13.' + nmx, '', t, y)
        for c in C:
            put('L1.14.PIUTANG', f'c={c}', t, piut[c]); put('L1.14.CKPN_SALDO', f'c={c}', t, ckpn[c])
            put('L1.8.KOMISI', f'c={c}', t, netc[c] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv); put('L1.12.KAS_SEBELUM_REVOLVER', '', t, pre)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        put('L1.8.KIRIM', '', t, kirim); sel = {'HPP_BAHAN_KONTRAK': e7['bhn'], 'HPP_SUBKON_KONTRAK': e7['sbk'], 'HPP_SEWA_ALAT_KONTRAK': e7['sew'], 'HPP_PEMELIHARAAN': e7['pml'], 'HPP_RUGI_KONTRAK': e7['rgi'], 'BEBAN_NRV': e7['usang'],
               'PDPT_KONSTRUKSI': -sum(e7['net'].values()), 'IDLE': e8['idle'] + e7['idle'], 'JUAL_KHUSUS': bje, 'KIRIM': kirim, 'OVH_LAP_KANTOR_LAP': e7['nil'][3], 'OVH_LAP_UTIL_LAP': e7['nil'][4] + e7['g5'], 'OVH_LAP_PEML_ALAT': e7['nil'][5] + e7['g6'],
               'OVH_LAP_KESELAMATAN': e7['nil'][6], 'OVH_LAP_ASURANSI_CAR': e7['nil'][7], 'OVH_LAP_PENGAMANAN': e7['nil'][8], 'OVH_LAP_UJI_MUTU': e7['nil'][9] + e7['g10']}
        for k_, y in sel.items(): put('AK:' + k_, '', t, y)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)

    return R


# ---------------- TB menurut bagian O (isi akun)
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {
        'K8_PDPT_JASA': [(E + 'PDPT_KOTOR', -1)], 'POTONGAN': [(E + 'DISKON', 1)], 'K8_POT_SLA': [(E + 'POTONGAN_SLA', 1)], 'K8_PDPT_ULANG': [(E + 'PDPT_TAGIH_DINAS', -1)],
        'K8_DINAS': [(E + 'BIAYA_DINAS', 1)], 'K8_SUBKON': [(E + 'BIAYA_SUBKON', 1)], 'K8_LAIN': [(E + 'BIAYA_LAIN', 1)], **{z: [('AK:' + z, 1)] for z in ('HPP_BAHAN_KONTRAK', 'HPP_SUBKON_KONTRAK', 'HPP_SEWA_ALAT_KONTRAK', 'HPP_PEMELIHARAAN', 'HPP_RUGI_KONTRAK', 'BEBAN_NRV', 'PDPT_KONSTRUKSI', 'IDLE', 'JUAL_KHUSUS', 'KIRIM', 'OVH_LAP_KANTOR_LAP',
         'OVH_LAP_UTIL_LAP', 'OVH_LAP_PEML_ALAT', 'OVH_LAP_KESELAMATAN', 'OVH_LAP_ASURANSI_CAR', 'OVH_LAP_PENGAMANAN', 'OVH_LAP_UJI_MUTU')}, 'K8_BENCH': [(E + 'BENCH', 1)], 'VARIANS': [(E + 'VARIANS', 1)],
        'K8_HPP': [(E + 'BIAYA_BAHAN', 1)], 'KAPITALISASI_BIAYA': [(E + 'KAPITAL_SDM_TL', -1), (E + 'KAPITAL_STAF', -1)],
        'K18_BEBAN_AMORT_PENGEMBANGAN': [(E + 'AMORT_PENGEMBANGAN', 1)],
        **{'K8_OVH_' + z: [(E + 'POOL_' + z, 1)] for z in ('PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS')},
        'KOMISI': [('L1.8.KOMISI', 1)], 'PROMOSI': [('L1.8.PROMOSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)], 'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)],
        'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],
    }
    for g in GA: LR['GA_' + g] = [('L1.10.' + g, 1)]
    INPUT_LR = {'IMBALAN': ('L1.9.IMBALAN_KERJA', 1), 'LAIN_LAIN': ('L1.15.LAIN_LAIN', -1), 'PDPT_BUNGA': ('L1.15.PDPT_BUNGA', -1),
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1), 'K7_HPP_MOBIL_DEMOB': (S + 'MOBIL_DEMOB', 1), 'HPP_OVH_TUNDA': (S + 'OVH_TUNDA', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'K8_PERS_HABIS': (E + 'SALDO_BAHAN', 1), 'K8_ASET_KONTRAK': (E + 'ASET_BELUM_TAGIH', 1), 'K8_LIAB_MUKA': (E + 'PDPT_MUKA', -1), 'K8_UM_DINAS': (E + 'UM_DINAS', 1),
               'K18_ASET_PENGEMBANGAN': (E + 'SALDO_PENGEMBANGAN', 1),
               'ASET_KONTRAK': (S + 'ASET_KONTRAK', 1), 'LIAB_KONTRAK': (S + 'LIAB_KONTRAK', -1), 'UM_KONTRAK': (S + 'UM_SALDO', -1), 'PIUTANG_RETENSI': (S + 'RETENSI_SALDO', 1), 'PROVISI_PEMELIHARAAN': (S + 'PROVISI_PEML', -1),
               'PROVISI_RUGI_KONTRAK': (S + 'RUGI_KONTRAK_SALDO', -1), 'PERS_MATERIAL': (S + 'SALDO_MATERIAL', 1), 'PENYISIHAN_PERS': (S + 'CAD_USANG_BAHAN', -1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-63/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-63/tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(0.5, 1e-9 * abs(float(b)))
    except (TypeError, ValueError): return False


def sama_rinci(a, b):
    try: return abs(float(a) - float(b)) <= max(1e-6, 1e-9 * abs(float(b)))
    except (TypeError, ValueError): return False


if __name__ == '__main__':
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key)
            if m is None or m == '': continue
            n += 1
            if not sama_rinci(m, x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'baris: {n} sel dibanding, {bad} beda')
    tak = sorted({k for k, _, _ in H} - {i for i, _ in R})
    print('baris RUMUS mesin tanpa hitung tangan (info):', len(tak))
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    okl = sum(1 for i in pl for t in T if sama(H.get((i, '', t)), R.get((i, ''), {}).get(t)))
    print(f'POS-LAPORAN: {okl} dari {len(pl) * len(T)} cocok; tanpa hitung tangan:', [i for i in pl if (i, '') not in R])
    try: pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
    except FileNotFoundError: pr = []
    nr = okr = 0
    for i in pr:
        ks = [k for k in R if k[0] == i]
        if not ks: print('pos rinci tanpa hitung tangan:', i); continue
        for k in ks:
            for t in T:
                nr += 1; okr += sama(H.get((i, '|'.join(sorted(y for y in k[1].split('|') if y)), t)), R[k].get(t))
    print(f'POS-RINCI: {len(pr)} pos, {okr} dari {nr} sel cocok')
    TB = tb(R); nt = bt = 0
    akun_m = {a for a, _ in TBm}
    for (ak, t), m in TBm.items():
        nt += 1
        x = TB.get((ak, t), F(0))
        if not sama(m, x):
            bt += 1; print('TB BEDA', ak, t, 'tangan', float(x), 'mesin', m)
    print(f'TB: {nt} sel ({len(akun_m)} akun x {len(T)}), {bt} beda; akun tangan bukan di mesin:', sorted({a for a, _ in TB} - akun_m),
          '| akun mesin tanpa hitung tangan:', sorted(akun_m - {a for a, _ in TB}))
