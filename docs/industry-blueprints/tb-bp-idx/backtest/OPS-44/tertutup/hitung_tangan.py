"""Hitung tangan OPS-44 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin mandor
/tmp/s7/f/OPS-44. Mesin hitung TIDAK dijalankan. Kerangka lapis umum dan E7 mengikuti PRD-47/tertutup/hitung_tangan.py, E6 ditulis
dari kebijakan paket ini. hitung(M) menerima himpunan nama bendera (bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-44/'
MAS = D + 'masukan'
KEL = '/tmp/s7/f/OPS-44/'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['anggota'], k_)] = v_
V6, C6, M6, G6 = (ANG[(x, 'E6')] for x in 'vcmg')
R7, I7, C7, M7, S7, G7 = (ANG[(x, 'E7')] for x in 'ricmsg')
CL = ANG[('c', 'L1')]
K, A, L_, FAS, DEPT = (ANG[(x, 'L1')] for x in 'kalfd')
SEWA = L_[0]
MOB = 'mobilisasi'
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
BPJS = ('KES', 'JHT', 'JKK', 'JKM', 'JP')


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
TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]
def bagi(a, b): return a / b if b else F(0)


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    X3 = lambda nm, t, **ix: v('L3.OPS44.' + nm, t, **ix)
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
    SKV = {t: v('L1.17.SKEN_VOL', t) for t in T}; SKB = {t: v('L1.17.SKEN_BAHAN', t) for t in T}
    SKE = {t: v('L1.17.SKEN_ENERGI', t) for t in T}; SKU = {t: v('L1.17.SKEN_UPAH', t) for t in T}
    PB6, PB7 = X3('PORSI_BERSAMA_E6', '*'), X3('PORSI_BERSAMA_E7', '*')

    # ================= armada: unit, hari siap, jam operasi (K-10..K-13)
    FL = {t: {} for t in T}; ub = {w: sa('L2.E6.UNIT_AKHIR', v=w) for w in V6}
    for t in T:
        for w in V6:
            aw = ub[w]; ub[w] = aw + X3('UNIT_MASUK', t, v=w) - X3('UNIT_KELUAR', t, v=w)
            sedia = ub[w] if 'unit baru langsung beroperasi' in M else aw
            hs = HK[t] + (0 if 'libur kerja diabaikan' in M else X3('HARI_LIBUR_KERJA', t, v=w)) - X3('HARI_BREAKDOWN', t, v=w)
            jh = X3('JAM_HARI', t, v=w) * X3('UT_FLEET', t, v=w)
            jo = {c: bagi(X3('VOL_BCM', t, v=w, c=c), X3('PRODUKTIVITAS', t, v=w, c=c)) * (1 + SKV[t]) for c in C6}
            hc = sedia * X3('OPERATOR_UNIT', t, v=w)
            d = dict(sedia=sedia, hs=hs, uh=sedia * hs, jh=jh, jo=jo, jam=sum(jo.values()), hc=hc, oh=hc * hs)
            d['pakai'] = bagi(d['jam'], jh); FL[t][w] = d
            for nm, x in (('UNIT_AKHIR', ub[w]), ('UNIT_TERSEDIA', sedia), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', d['uh']), ('KAP_LAYANAN', d['uh'] * jh),
                          ('HC_V', hc), ('HARI_ORANG', d['oh']), ('VOL_SENDIRI_V', d['jam']), ('HARI_JALAN', d['pakai']),
                          ('UTILISASI', bagi(d['pakai'], d['uh'])), ('JARAK_TOTAL', d['jam'])):
                put('L2.E6.' + nm, f'v={w}', t, x)
            put('L3.OPS44.PA', f'v={w}', t, hs / DAYS[t]); put('L3.OPS44.JAM_OP_HARI', f'v={w}', t, jh)
            for c in C6: put('L3.OPS44.JAM_OP_PLAN', f'v={w}|c={c}', t, bagi(X3('VOL_BCM', t, v=w, c=c), X3('PRODUKTIVITAS', t, v=w, c=c)))

    # ================= armada: input operasi (K-20..K-23)
    STD = {'solar': 'LITER_JAM', 'ban': 'BAN_JAM', 'pelumas': 'OLI_JAM'}; HRG = {'solar': 'HARGA_SOLAR', 'ban': 'HARGA_BAN', 'pelumas': 'HARGA_OLI'}
    US = {t: {(w, m): FL[t][w]['jam'] * X3(STD[m], t, v=w) * (1 + (0 if 'tanpa selisih pakai' in M else v('L2.E6.SELISIH_PAKAI', t, m=m))) for w in V6 for m in M6} for t in T}
    BH = {t: {} for t in T}
    for m in M6:
        q, s = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            use = sum(US[t][(w, m)] for w in V6); usen = sum(US[nxt(i)][(w, m)] for w in V6)
            pe = v('L2.E6.PORSI_ENERGI', t, m=m)
            h = X3(HRG[m], t) * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            beli = max(F(0), use + usen * v('L2.E6.DIO_INPUT', t, m=m) / DAYS[t] - q); brp = beli * h
            avg = bagi(s + brp, q + beli); q = q + beli - use; s = s + brp - use * avg
            BH[t][m] = dict(brp=brp, avg=h if 'biaya input pada harga beli' in M else avg, s=s)
            for nm, x in (('PAKAI_M', use), ('BELI_UNIT', beli), ('BELI_RP', brp), ('HARGA_RATA', avg), ('STOK_UNIT', q), ('SALDO_BAHAN', s)):
                put('L2.E6.' + nm, f'm={m}', t, x)
            for w in V6: put('L2.E6.PAKAI', f'v={w}|m={m}', t, US[t][(w, m)])

    # ================= kontrak: volume, jam orang (K-113, K-127)
    PS7 = {(r, i): X3('PORSI_SUBKON_ALAT', '*', r=r, i=i) for r in R7 for i in I7}
    VO = {t: {(r, i): X3('VOL_KLAIM', t, r=r, i=i) for r in R7 for i in I7} for t in T}
    VT = {t: {(r, i): X3('VOL_KONTRAK', t, r=r, i=i) * X3('PORSI_VOL_BULAN', t, r=r, i=i) * (1 + SKV[t]) + VO[t][(r, i)] for r in R7 for i in I7} for t in T}
    JO7 = {t: {r: sum(VT[t][(r, i)] * v('L2.E7.JAM_ORANG_UNIT', t, i=i) * (1 if 'jam orang tanpa subkon' in M else 1 - PS7[(r, i)]) for i in I7) for r in R7} for t in T}

    # ================= upah harian dan premi (K-52, K-33a)
    UV6 = {}
    for t in T:
        jam = sum(FL[t][w]['jo'][c] * v('L2.E6.JAM_ORANG_LAYANAN', t, v=w, c=c) for w in V6 for c in C6)
        pre = sum(FL[t][w]['jo'][c] * v('L2.E6.PREMI_LAYANAN', t, v=w, c=c) for w in V6 for c in C6)
        UV6[t] = (jam * v('L1.9.TARIF_JAM_HARIAN', t) + pre) * (1 if 'premi tanpa indeks upah' in M else IUPAH[t]) * (1 + SKU[t])
        put('L2.E6.UPAH_VARIABEL', '', t, UV6[t]); put('L2.E7.UPAH_VARIABEL', '', t, F(0))

    # ================= SDM lapis umum (K-50..K-58)
    SD = {t: {} for t in T}; thrb = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bonb = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm = int(t[-2:])
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            das = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
            gaji = hc * das * (1 + v('L1.9.LEMBUR_PCT', t, k=k)); har = UV6[t] if k == 'LANGSUNG' else F(0)
            thr = hc * das * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * das * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            bpd = {}
            for g_ in BPJS:
                bt = raw('L1.9.BATAS_' + g_, t); bpd[g_] = hc * (min(das, F(bt)) if bt else das) * v('L1.9.TARIF_' + g_, t)
            bp = sum(bpd.values())
            ta = thrb[k]; tby = ta + thr if nm == int(v('L1.9.BULAN_THR', t)) else F(0); thrb[k] = ta + thr - tby
            ba = bonb[k]; bby = ba + bon if nm == int(v('L1.9.BULAN_BONUS', t)) else F(0); bonb[k] = ba + bon - bby
            SD[t][k] = dict(gaji=gaji, har=har, thr=thr, bon=bon, bpd=bpd, tot=gaji + har + thr + bon + bp, ug=(gaji + har) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t],
                            ub=bp * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t], thr_ak=thrb[k], bon_ak=bonb[k])
            for nm_, x in (('BIAYA_SDM', SD[t][k]['tot']), ('GAJI_BULANAN', gaji), ('UPAH_HARIAN', har), ('UTANG_GAJI', SD[t][k]['ug']), ('UTANG_BPJS', SD[t][k]['ub']),
                           ('UTANG_THR', thrb[k]), ('UTANG_BONUS', bonb[k])):
                put('L1.9.' + nm_, f'k={k}', t, x)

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
    for t in T:
        for a in A: put('L1.11.PENY', f'a={a}', t, FA[t][a]['peny'])
        put('L1.12.LIAB_SEWA', f'l={SEWA}', t, LS[t]['liab']); put('L1.12.ROU', f'l={SEWA}', t, LS[t]['rou'])

    # ================= armada: beban per kelas dan beban pokok (K-24..K-37)
    E6X = {}; asu = {w: sa('L2.E6.ASET_UNIT_SALDO', v=w) for w in V6}
    for t in T:
        I_ = IINF[t]; fl = FL[t]
        srv = {w: fl[w]['jam'] * bagi(X3('BIAYA_WO', t, v=w), X3('JAM_ANTAR_SERVIS', t, v=w)) * (1 if 'servis tanpa indeks' in M else I_) for w in V6}
        dar = {w: X3('BIAYA_BREAKDOWN', t, v=w) for w in V6}; klm = {w: dar[w] * X3('PORSI_KLAIM_RUSAK', t, v=w) for w in V6}
        # K-27 (revisi 11): klaim bulan itu + sisa klaim bulan lalu, masing-masing paling banyak penuh; Januari tanpa bagian kedua
        hkl = v('L2.E6.HARI_KLAIM', t); tl = T[T.index(t) - 1] if t != T[0] else None
        pkl = sum(klm.values()) * (hkl / DAYS[t] if 'piutang klaim tanpa batas satu bulan' in M else min(F(1), hkl / DAYS[t]))
        if tl and 'klaim bulan lalu tidak ikut' not in M: pkl += E6X[tl]['klm'] * min(F(1), max(F(0), hkl - DAYS[t]) / DAYS[tl])
        put('L2.E6.CEK_HARI_KLAIM', '', t, min(F(0), DAYS[t] + (DAYS[tl] if tl else hkl) - hkl))
        bbm = {w: US[t][(w, 'solar')] * BH[t]['solar']['avg'] for w in V6}
        awt = {w: sum(US[t][(w, m)] * BH[t][m]['avg'] for m in ('ban', 'pelumas')) for w in V6}
        cap = {w: X3('UNIT_MASUK', t, v=w) * v('L2.E6.HARGA_UNIT', t, v=w) for w in V6}
        pun = {w: sum(X3('UNIT_MASUK', t2, v=w) * v('L2.E6.HARGA_UNIT', t2, v=w) / v('L2.E6.UMUR_UNIT', t2, v=w)
                      * (mi(t) - mi(t2) + 1 if 'susut dari harga perolehan kumulatif' in M else 1) for t2 in T
                      if X3('UNIT_MASUK', t2, v=w) and mi(t2) <= mi(t) < mi(t2) + v('L2.E6.UMUR_UNIT', t2, v=w)) for w in V6}
        for w in V6: asu[w] += cap[w] - pun[w]
        uht = sum(fl[w]['uh'] for w in V6)
        gb = v('L2.E6.POOL_BENGKEL_TARIF', t) * uht * I_; gu = v('L2.E6.POOL_UTILITAS_TARIF', t) * uht * I_ * (1 + SKE[t])
        pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB6, SD[t]['STAF_PABRIK']['tot'] * PB6, PENY_PAB[t] * PB6,
                sum(fl[w]['sedia'] * v('L2.E6.PREMI_UNIT_TAHUN', t, v=w) for w in V6) / 12 * I_, v('L2.E6.POOL_IZIN_DASAR', t) * I_,
                v('L2.E6.POOL_BENGKEL_DASAR', t) * I_, v('L2.E6.POOL_TELEMATIKA_DASAR', t) * I_, v('L2.E6.POOL_UTILITAS_DASAR', t) * I_ * (1 + SKE[t]),
                v('L2.E6.POOL_RT_DASAR', t) * I_]
        ua = bagi(sum(fl[w]['pakai'] for w in V6), uht); fs = ua / v('L2.E6.KAP_NORMAL', t)
        if 'serap armada tanpa batas' not in M: fs = min(F(1), fs)
        var = [pool[g] * v('L2.E6.POOL_VAR_PCT', t, g=G6[g]) for g in range(9)]; tet = [pool[g] - var[g] for g in range(9)]
        idle = sum(tet) * (1 - fs); ovh = {}
        oh = {w: fl[w]['oh'] for w in V6}; uh = {w: fl[w]['uh'] for w in V6}
        for w in V6:
            ovh[w] = sum((var[g] + tet[g] * fs) * bagi((oh if g in (0, 1, 8) else uh)[w], sum((oh if g in (0, 1, 8) else uh).values())) for g in range(9))
            if 'gerak armada tidak ke kelas' not in M: ovh[w] += (gb + gu) * bagi(uh[w], uht)
        hct = sum(fl[w]['hc'] for w in V6); lt = SD[t]['LANGSUNG']['tot'] * (1 if 'upah armada tanpa porsi' in M else PB6)
        upah = {w: lt * bagi(fl[w]['hc'], hct) for w in V6}
        hpp = {w: upah[w] + bbm[w] + awt[w] + srv[w] + dar[w] + pun[w] + ovh[w] for w in V6}
        pt = sum(pool[3:]) + gb + gu
        E6X[t] = dict(hppk=sum(hpp.values()), hpp=sum(hpp.values()) + idle, idle=idle, beli=sum(BH[t][m]['brp'] for m in M6), pers=sum(BH[t][m]['s'] for m in M6),
                      ovh=pt + (0 if 'servis bukan overhead tunai' in M else sum(srv.values())) + sum(dar.values()), pkl=pkl, klm=sum(klm.values()), aset=sum(asu.values()), cap=sum(cap.values()), pun=sum(pun.values()),
                      bbm=sum(bbm.values()), awt=sum(awt.values()), srv=sum(srv.values()), dar=sum(dar.values()), pool=pool, gb=gb, gu=gu)
        for nm, dd in (('BEBAN_BBM', bbm), ('BEBAN_BAHAN_AWAT', awt), ('BEBAN_SERVIS', srv), ('KLAIM_PULIH', klm), ('CAPEX_UNIT', cap), ('PENY_UNIT', pun),
                       ('ASET_UNIT_SALDO', dict(asu)), ('UPAH_ARMADA', upah), ('OVH_ARMADA', ovh), ('HPP', hpp)):
            for w in V6: put('L2.E6.' + nm, f'v={w}', t, dd[w])
        for g in range(9): put('L2.E6.POOL_NILAI', f'g={G6[g]}', t, pool[g])
        for nm, x in (('PIUTANG_KLAIM', pkl), ('POOL_BENGKEL_GERAK', gb), ('POOL_UTILITAS_GERAK', gu), ('POOL_GERAK_TOTAL', gb + gu), ('POOL_TUNAI', pt), ('UTIL_ARMADA', ua),
                      ('FAKTOR_SERAP', fs), ('IDLE', idle), ('IF_HPP', E6X[t]['hpp']), ('IF_OVH_TUNAI', E6X[t]['ovh']), ('IF_BELI', E6X[t]['beli']),
                      ('IF_SDM_DISERAP', PB6 * (sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + PENY_PAB[t]))):
            put('L2.E6.' + nm, '', t, x)
        tb_ = sum(X3('VOL_BCM', t, v=w, c=c) for w in V6 for c in C6)
        put('L3.OPS44.TOT_BCM', '', t, tb_); put('L3.OPS44.BBM_BCM', '', t, bagi(E6X[t]['bbm'], tb_))
        put('L3.OPS44.BEBAN_BBM_TOTAL', '', t, E6X[t]['bbm']); put('L3.OPS44.BEBAN_RAWAT_TOTAL', '', t, E6X[t]['awt'] + E6X[t]['srv'])

    # ================= kontrak (K-110..K-137) dan aliran armada ke kontrak (K-142)
    E7X = {}
    st7 = {r: dict(vo=sa('L2.E7.VO_SAH_KUM', r=r), ev=sa('L2.E7.EV_KUM', r=r), bk=sa('L2.E7.BIAYA_KUM', r=r), pk=sa('L2.E7.PDPT_KUM', r=r), um=sa('L2.E7.UM_SALDO', r=r),
                   ret=sa('L2.E7.RETENSI_SALDO', r=r), neto=sa('L2.E7.NETO_KONTRAK', r=r), prov=sa('L2.E7.PROVISI_PEML', r=r), rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r),
                   buku=sa('L2.E7.BUKU_PESANAN', r=r), vvk={i: sa('L2.E7.VOL_VO_KUM', r=r, i=i) for i in I7},
                   pv={i: sa('L2.E7.KURVA_S_KUM', r=r, i=i) for i in I7}, te=None, vk=None, nt=None) for r in R7}
    for t in T:
        I_ = IINF[t]; X = {}
        bsr = {(r, i): X3('RAP_BIAYA_E7', t, r=r, i=i) + X3('RAP_SEWA_ALAT', t, r=r, i=i) for r in R7 for i in I7}
        for r in R7:
            esk = {i: X3('TARIF_DASAR', t, r=r, i=i) * X3('PORSI_BBM_TARIF', t, i=i) * (0 if 'tanpa eskalasi solar' in M else X3('INDEKS_SOLAR', t) - 1) for i in I7}
            te = {i: X3('TARIF_DASAR', t, r=r, i=i) + esk[i] for i in I7}
            # K-111 (revisi 11): Januari volume penuh x tarif; sesudahnya hanya volume yang belum dikerjakan akhir bulan lalu yang ikut perubahan tarif
            vk = {i: X3('VOL_KONTRAK', t, r=r, i=i) for i in I7}; s7 = st7[r]; pvl = dict(s7['pv'])
            for i in I7: s7['pv'][i] += X3('PORSI_VOL_BULAN', t, r=r, i=i); put('L2.E7.KURVA_S_KUM', f'r={r}|i={i}', t, s7['pv'][i])
            if s7['nt'] is None or 'indeks solar berlaku surut' in M: nka = sum(vk[i] * te[i] for i in I7)
            else:
                dk = s7['pv'] if 'volume bulan itu dianggap selesai' in M else pvl
                nka = s7['nt'] + sum(s7['vk'][i] * (1 - dk[i]) * (te[i] - s7['te'][i]) + (vk[i] - s7['vk'][i]) * te[i] for i in I7)
            s7.update(nt=nka, te=te, vk=vk); put('L3.OPS44.NILAI_TARIF', f'r={r}', t, nka)
            if 'nilai langsung terkunci' in M and t != T[0]: nka = R[('L2.E7.NILAI_KONTRAK_AWAL', f'r={r}')][T[T.index(t) - 1]]  # semua kontrak berlaku sejak Januari
            rl = sum(X3('VOL_KONTRAK', t, r=r, i=i) * bsr[(r, i)] for i in I7); ro = X3('RAP_OVH_LAP', t, r=r)
            hk = {i: nka * bsr[(r, i)] / rl for i in I7}
            nvo = sum(VO[t][(r, i)] * (hk[i] if 'vo pada harga sebaran' in M else te[i]) for i in I7); put('L2.E7.NILAI_VO', f'r={r}', t, nvo); vos = nvo * (1 if 'vo sah penuh' in M else X3('VO_SAH', t, r=r)); vok = st7[r]['vo'] + vos
            for i in I7: st7[r]['vvk'][i] += VO[t][(r, i)]; put('L3.OPS44.TARIF_EFEKTIF', f'r={r}|i={i}', t, te[i]); put('L2.E7.HARGA_VO_EFEKTIF', f'r={r}|i={i}', t, te[i]); put('L2.E7.HARGA_KONTRAK', f'r={r}|i={i}', t, hk[i]); put('L2.E7.VOL_TERPASANG', f'r={r}|i={i}', t, VT[t][(r, i)])
            evb = sum(VT[t][(r, i)] * bsr[(r, i)] for i in I7); evk = st7[r]['ev'] + evb
            bac = sum((X3('VOL_KONTRAK', t, r=r, i=i) + st7[r]['vvk'][i]) * bsr[(r, i)] for i in I7)
            X[r] = dict(nka=nka, ne=nka + vok, vok=vok, vos=vos, evb=evb, evk=evk, bac=bac, prog=evk / bac, ro=ro)
            for nm, y in (('RAP_TOTAL', rl + ro), ('NILAI_KONTRAK_AWAL', nka), ('NILAI_VO_SAH', vos), ('NILAI_EFEKTIF', nka + vok), ('EV_BULAN', evb), ('BAC_KUM', bac), ('PROGRES_KUM', evk / bac)):
                put('L2.E7.' + nm, f'r={r}', t, y)
        evt = sum(X[r]['evb'] for r in R7)
        ba = {r: bagi((E6X[t]['hpp'] if 'biaya armada dengan menganggur' in M else E6X[t]['hppk']) * X[r]['evb'], evt) for r in R7}
        md = {}
        for r in R7:
            md[r] = X3('BIAYA_MOBILISASI', t, r=r) * bagi(X[r]['evb'], X[r]['bac'])
            if txt('L3.OPS44.BULAN_SERAH_AKHIR', t, r=r) == t and 'demobilisasi tidak diakui' not in M: md[r] += X3('BIAYA_DEMOB', t, r=r)
            put('L3.OPS44.BIAYA_ARMADA_E7', f'r={r}', t, ba[r]); put('L3.OPS44.BEBAN_MOBIL', f'r={r}', t, md[r])
        jsr = {(r, s): sum(VT[t][(r, i)] * v('L2.E7.JAM_SD_UNIT', t, i=i, s=s) for i in I7) for r in R7 for s in S7}
        jmr = {r: sum(jsr[(r, s)] for s in S7) for r in R7}
        util = {s: bagi(sum(jsr[(r, s)] for r in R7), HK[t] * v('L2.E7.SHIFT', t, s=s) * v('L2.E7.JAM_SHIFT', t, s=s) * v('L2.E7.UNIT_SD', t, s=s)) for s in S7}
        um = max(util.values()); fs = um / v('L2.E7.KAP_NORMAL', t)
        if 'serap kontrak tanpa batas' not in M: fs = min(F(1), fs)
        put('L2.E7.UTIL_PENENTU', '', t, um); put('L2.E7.FAKTOR_SERAP', '', t, fs)
        for s in S7: put('L2.E7.UTILISASI', f's={s}', t, util[s])
        sub = {r: sum(VT[t][(r, i)] * PS7[(r, i)] * X3('TARIF_SEWA_PER_SATUAN', t, r=r, i=i) for i in I7) for r in R7}
        pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB7, SD[t]['STAF_PABRIK']['tot'] * PB7, PENY_PAB[t] * PB7, v('L2.E7.POOL_KANTOR_LAP_DASAR', t) * I_, F(0), F(0),
                v('L2.E7.POOL_KESELAMATAN_DASAR', t) * I_, F(0), v('L2.E7.POOL_PENGAMANAN_DASAR', t) * I_, v('L2.E7.POOL_UJI_MUTU_DASAR', t) * I_]
        kap7 = pool[0] if 'upah tl dikapitalisasi penuh' in M else F(0); pool[0] -= kap7; kapk = (E7X[T[T.index(t) - 1]]['kapk'] if t != T[0] else F(0)) + kap7
        g10 = v('L2.E7.POOL_UJI_MUTU_TARIF', t) * evt * I_
        jor = JO7[t]; luas = {r: v('L2.E7.LUAS_LOKASI', t, r=r) for r in R7}; evr = {r: X[r]['evb'] for r in R7}
        B7 = [jor, jor, jmr, luas, jmr, jmr, jor, evr, luas, evr]
        var = [pool[g] * v('L2.E7.POOL_VAR_PCT', t, g=G7[g]) for g in range(10)]; tet = [pool[g] - var[g] for g in range(10)]
        idle = sum(tet) * (1 - fs)
        ovh = {r: sum((var[g] + tet[g] * fs) * bagi(B7[g][r], sum(B7[g].values())) for g in range(10)) + g10 * bagi(evr[r], evt) for r in R7}
        lt = SD[t]['LANGSUNG']['tot'] * (1 if 'upah kontrak tanpa porsi' in M else PB7); jot = sum(jor.values())
        stj = lt if not jot or 'tenaga langsung juga menganggur' in M else F(0); idle += stj; put('L2.E7.SDM_TANPA_JAM', '', t, stj)  # K-131 (revisi 11)
        hpp7 = idle; neto_c = {c: F(0) for c in C7}; tagih_c = dict(neto_c); dppn_c = dict(neto_c); aol = lol = bpt = F(0)
        for r in R7:
            x = X[r]; up = lt * bagi(jor[r], jot); bk_ = up + sub[r] + ovh[r] + md[r]
            bkum = st7[r]['bk'] + bk_ + (0 if 'biaya armada tidak masuk progres' in M else ba[r])
            sisl = (x['bac'] - x['evk']) * (1 + v('L2.E7.OVERRUN_SISA', t, r=r)); siso = x['ro'] * (1 if 'sisa ovh tanpa progres' in M else 1 - x['prog'])
            eac = bkum + sisl + siso; poc = min(F(1), bagi(bkum, eac)); pkum = x['ne'] * poc; pdpt = pkum - st7[r]['pk']
            tb = x['ne'] * X3('PORSI_TERMIN', t, r=r); ump = v('L2.E7.UM_PCT', t, r=r); ttd = txt('L3.OPS44.BULAN_TTD', t, r=r) == t
            umd = x['nka'] * ump if ttd else F(0); pot = min(st7[r]['um'] + umd, tb * ump); ums = st7[r]['um'] + umd - pot
            rd = tb * X3('PORSI_RETENSI', t, r=r); fho = txt('L3.OPS44.BULAN_SERAH_AKHIR', t, r=r) == t
            rc = st7[r]['ret'] + (0 if 'retensi cair tanpa bulan itu' in M else rd) if fho else F(0); rs_ = st7[r]['ret'] + rd - rc
            tg = tb - pot - rd + rc; dp = (0 if 'dasar ppn tanpa uang muka' in M else umd) + tb - pot
            neto = st7[r]['neto'] + pdpt - tb; ak_, lk = max(F(0), neto), max(F(0), -neto)
            bpm = (tb if 'pemeliharaan dari termin' in M else pdpt) * v('L2.E7.GARANSI_PCT', t, r=r); prov = st7[r]['prov'] + bpm - v('L2.E7.BIAYA_PERBAIKAN', t, r=r)
            rt = max(F(0), eac - x['ne']) * (1 - poc); brg = rt - st7[r]['rugi']; c = txt('L2.E7.PEMILIK', t, r=r)
            buku = st7[r]['buku'] + (x['nka'] if ttd else 0) + x['vos'] - pdpt
            neto_c[c] += pdpt; tagih_c[c] += tg; dppn_c[c] += dp; hpp7 += bk_ + bpm + brg; aol += ak_ + rs_; lol += lk + ums + prov + rt; bpt += bpm
            for nm, y in (('BIAYA_KONTRAK', bk_), ('UPAH_PROYEK', up), ('OVH_PROYEK', ovh[r]), ('BIAYA_SUBKON_SEWA', sub[r]), ('EAC', eac), ('POC_KUM', poc), ('PDPT_KUM', pkum),
                          ('PDPT_POC', pdpt), ('TERMIN_BRUTO', tb), ('UM_DITERIMA', umd), ('POTONG_UM', pot), ('UM_SALDO', ums), ('RETENSI_DITAHAN', rd), ('RETENSI_CAIR', rc),
                          ('RETENSI_SALDO', rs_), ('TAGIH_PIUTANG', tg), ('ASET_KONTRAK', ak_), ('LIAB_KONTRAK', lk), ('BEBAN_PEML', bpm), ('PROVISI_PEML', prov), ('BEBAN_RUGI', brg),
                          ('BIAYA_KUM', bkum), ('JAM_ORANG_R', jor[r]), ('JAM_MESIN_R', jmr[r]), ('BUKU_PESANAN', buku), ('MARGIN_PROYEK', pdpt - bk_ - bpm - brg)):
                put('L2.E7.' + nm, f'r={r}', t, y)
            st7[r].update(vo=x['vok'], ev=x['evk'], bk=bkum, pk=pkum, um=ums, ret=rs_, neto=neto, prov=prov, rugi=rt, buku=buku)
        bj7 = {c: (v('L2.E7.NILAI_DITAWAR', t, c=c) + v('L2.E7.NILAI_DILEWATI', t, c=c)) * v('L2.E7.TARIF_TELAAH', t, c=c)
               + v('L2.E7.NILAI_DITAWAR', t, c=c) * v('L2.E7.WIN_RATE', t, c=c) * v('L2.E7.TARIF_AWAL', t, c=c) for c in C7}
        E7X[t] = dict(kap=kap7, kapk=kapk, netc=neto_c, dp=tagih_c, dppn=dppn_c, hpp=hpp7, beli=sum(sub.values()), aol=aol, lol=lol, ovh=sum(pool[3:]) + g10, bj=sum(bj7.values()), idle=idle,
                      pool=pool, g10=g10, md=sum(md.values()), bpm=bpt, bk=sum(R[('L2.E7.BIAYA_KONTRAK', f'r={r}')][t] for r in R7),
                      lk=sum(max(F(0), -st7[r]['neto']) for r in R7), ak=sum(max(F(0), st7[r]['neto']) for r in R7), ret=sum(st7[r]['ret'] for r in R7), um=sum(st7[r]['um'] for r in R7),
                      prov=sum(st7[r]['prov'] for r in R7))
        for nm, x in (('IDLE', idle), ('IF_HPP', hpp7), ('IF_BELI', E7X[t]['beli']), ('POOL_UJI_MUTU_GERAK', g10), ('POOL_TUNAI', E7X[t]['ovh']), ('JAM_ORANG_TOTAL', jot),
                      ('IF_SDM_DISERAP', PB7 * (sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + PENY_PAB[t]))): put('L2.E7.' + nm, '', t, x)
        for c in C7:
            put('L2.E7.BEBAN_JUAL_LAIN', f'c={c}', t, bj7[c]); put('L2.E7.IF_PDPT_NETO', f'c={c}', t, neto_c[c])
            put('L2.E7.IF_DASAR_PIUTANG', f'c={c}', t, tagih_c[c]); put('L2.E7.IF_DASAR_PPN', f'c={c}', t, dppn_c[c])
        for g in range(10): put('L2.E7.POOL_NILAI', f'g={G7[g]}', t, pool[g])
        put('L3.OPS44.PDPT_MOBIL', '', t, sum(VT[t][(r, MOB)] * R[('L3.OPS44.TARIF_EFEKTIF', f'r={r}|i={MOB}')][t] for r in R7))
        put('L3.OPS44.ASET_RETENSI', '', t, aol); put('L3.OPS44.SEWA_ALAT_TOTAL', '', t, E7X[t]['beli'])
        tb_ = R[('L3.OPS44.TOT_BCM', '')][t]; put('L3.OPS44.BIAYA_BCM', '', t, (E6X[t]['hppk'] + E7X[t]['bk']) / tb_)
        put('L3.OPS44.MARGIN_BCM', '', t, (sum(neto_c.values()) - E6X[t]['hppk'] - E7X[t]['bk']) / tb_)

    # ================= lapis umum: laporan (K-40..K-103)
    TPPN = v('L1.13.TARIF_PPN'); PMS = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH'); KI, RK = FAS
    st = dict(kas=sa('L1.15.KAS'), ckpn=sum(sa('L1.14.CKPN_SALDO', c=c) for c in CL), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'), ki=sa('L1.12.PINJAMAN', f=KI),
              rk=sa('L1.12.PINJAMAN', f=RK), sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'),
              lsp=F(0), kor=F(0), pphy=F(0), oci=sa('L1.13.AKUM_OCI'))
    st['mka'] = sum(TB0[x] for x in ('PIUTANG', 'CKPN', 'PREPAID', 'ARM_PERS_OPS', 'ASET_KONTRAK', 'PIUTANG_RETENSI'))
    st['mkl'] = -sum(TB0[x] for x in ('UTANG_USAHA', 'UTANG_LAIN', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPH', 'UTANG_PPN',
                                      'PROVISI', 'UM_KONTRAK', 'PROVISI_PEMELIHARAAN'))
    kum = {}
    for t in T:
        Dd = DAYS[t]; I_ = IINF[t]; e6, e7 = E6X[t], E7X[t]
        pend = sum(e7['netc'].values()); hpp = e6['hpp'] + e7['hpp']; promosi = v('L1.8.PROMOSI_DASAR', t) * I_
        piut = {c: e7['dp'][c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in CL}
        ck = sum(piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in CL); bck = ck - st['ckpn']
        ptj = {u: sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) for u in ('PABRIK', 'JUAL', 'UMUM')}
        bj = promosi + SD[t]['JUAL']['tot'] + ptj['JUAL'] + bck + e7['bj']
        gad = {g: sum(v(f'L1.10.{g}_DASAR', t, d=d) for d in DEPT) * I_ for g in GA}; gat = sum(gad.values())
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + ptj['UMUM'] + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A); lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + e6['klm']
        ebit = pend - hpp - bj - bu + lain; pr = sum(ptj.values()); peny = pr + LS[t]['peny'] + (0 if 'penyusutan unit baru bukan penyusutan' in M else e6['pun'])
        bb = st['ki'] * v('L1.12.BUNGA_PCT', t, f=KI) / 12 + st['rk'] * v('L1.12.BUNGA_PCT', t, f=RK) / 12
        keu = bb + LS[t]['bunga'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu; st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb; oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(e7['dppn'][c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in CL) * TPPN
        beli = e6['beli'] + e7['beli']; dl = gat + e6['ovh'] + e7['ovh'] + promosi + e7['bj']; capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dl + capex + (0 if 'unit armada tanpa ppn masukan' in M else e6['cap'])) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub_ = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd; ul = dl * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + e6['ovh'] + e7['ovh']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        mka = sum(piut.values()) - ck + e6['pers'] + e6['pkl'] + e7['aol'] + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        sdm = {x: sum(SD[t][k][x] for k in K) for x in ('thr_ak', 'ug', 'ub', 'bon_ak', 'gaji', 'thr', 'bon')}
        mkl = ub_ + ul + akr + sdm['thr_ak'] + sdm['ug'] + sdm['ub'] + sdm['bon_ak'] + imb + utpph + ppn + prov + e7['lol']
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) + oci
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - e6['cap'] - e7['kap']
        fin0 = v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI) - LS[t]['pokok'] + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t)
        pre = st['kas'] + op + inv + fin0; kmin = v('L1.12.KAS_MIN', t); plaf = v('L1.12.PLAFON', t, f=RK)
        rv = min(max(kmin - pre, -st['rk']), plaf - st['rk'])
        kas = pre + rv; ki = st['ki'] + v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI); rk = st['rk'] + rv
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci; modal = sa('L1.13.MODAL')
        fh = sum(FA[t][a]['h'] for a in A); fk = sum(FA[t][a]['ak'] for a in A); fd = sum(FA[t][a]['adp'] for a in A)
        aset = kas + mka + fh - fk + fd + LS[t]['rou'] + e6['aset'] + e7['kapk'] + ptg; liabx = mkl + ki + rk + LS[t]['liab']; ek = modal + sl + aoci
        for nm, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain), ('EBIT', ebit), ('PENY_TOTAL', peny),
                      ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb), ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl),
                      ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx), ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                      ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)): put('L1.15.' + nm, '', t, y)
        for nm, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dl), ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor),
                      ('SALDO_PPN', ppn), ('OCI', oci), ('AKUM_OCI', aoci), ('SALDO_LABA', sl), ('MODAL', modal), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)), ('PPH_FINAL', F(0)),
                      ('SALDO_PPH_FINAL', F(0))): put('L1.13.' + nm, '', t, y)
        # ---- TB menurut O.2: akun laba rugi = jumlah arus sejak Januari; akun neraca = saldo; debit positif
        p6, p7 = e6['pool'], e7['pool']
        LR = {'PDPT_KONSTRUKSI': -pend, 'ARM_PDPT_KLAIM': -e6['klm'], 'ARM_BBM': e6['bbm'], 'ARM_BAHAN_AWAT': e6['awt'], 'ARM_SERVIS': e6['srv'], 'ARM_DARURAT': e6['dar'],
              'ARM_PENY_UNIT': e6['pun'], 'OVH_ARM_ASURANSI': p6[3], 'OVH_ARM_IZIN': p6[4], 'OVH_ARM_BENGKEL': p6[5] + e6['gb'], 'OVH_ARM_TELEMATIKA': p6[6],
              'OVH_ARM_UTILITAS': p6[7] + e6['gu'], 'OVH_ARM_RT': p6[8], 'IDLE': e6['idle'] + e7['idle'], 'HPP_SUBKON_KONTRAK': e7['beli'], 'K7_HPP_MOBIL_DEMOB': e7['md'],
              'HPP_PEMELIHARAAN': e7['bpm'], 'OVH_LAP_KANTOR_LAP': p7[3], 'OVH_LAP_KESELAMATAN': p7[6], 'OVH_LAP_PENGAMANAN': p7[8], 'OVH_LAP_UJI_MUTU': p7[9] + e7['g10'],
              'JUAL_KHUSUS': e7['bj'], 'KAPITALISASI_BIAYA': -e7['kap'], 'PROMOSI': promosi, 'CKPN_BEBAN': bck, 'GAJI_POKOK': sdm['gaji'], 'UPAH_HARIAN': UV6[t], 'THR': sdm['thr'], 'BONUS': sdm['bon'],
              'IMBALAN': v('L1.9.IMBALAN_KERJA', t), 'JASA_MANAJEMEN': bers, 'AMORT_PREPAID': PP[t]['amort'], 'PENY': pr, 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': bb,
              'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -v('L1.15.PDPT_BUNGA', t), 'LAIN_LAIN': -v('L1.15.LAIN_LAIN', t), 'LABA_JUAL_ASET': -ll,
              'PROVISI_BEBAN': v('L1.12.PROVISI_BEBAN', t), 'PAJAK_KINI': pph, 'PAJAK_TANGGUHAN': ptb, 'PPN_MASUK': ppnm, 'PPH25': v('L1.13.PPH25', t)}
        for g_ in BPJS: LR['BPJS_' + g_] = sum(SD[t][k]['bpd'][g_] for k in K)
        for g_ in GA: LR['GA_' + g_] = gad[g_]
        for k_, y in LR.items(): kum[k_] = kum.get(k_, F(0)) + y; put('AKUN:' + k_, '', t, kum[k_])
        NR = {'KAS': kas, 'PIUTANG': sum(piut.values()), 'CKPN': -ck, 'PREPAID': PP[t]['akhir'], 'ARM_PERS_OPS': e6['pers'], 'ARM_PIUTANG_KLAIM': e6['pkl'], 'ARM_ASET_UNIT': e6['aset'],
              'ASET_KONTRAK': e7['ak'], 'PIUTANG_RETENSI': e7['ret'], 'UM_BELI': v('L1.14.UM_PEMASOK', t), 'ASET_TETAP': fh, 'AKUM': -fk, 'ADP': fd, 'ROU': LS[t]['rou'],
              'ASET_PAJAK_TANGGUHAN': ptg, 'UTANG_USAHA': -ub_, 'UTANG_LAIN': -ul, 'AKRUAL': -akr, 'UTANG_THR': -sdm['thr_ak'], 'UTANG_GAJI': -sdm['ug'], 'UTANG_BPJS': -sdm['ub'],
              'UTANG_BONUS': -sdm['bon_ak'], 'LIAB_IMBALAN': -imb, 'UTANG_PPH': -(utpph + kum['PPH25']), 'UTANG_PPN': -(ppn + kum['PPN_MASUK']), 'UTANG_BANK': -(ki + rk),
              'LIAB_SEWA': -LS[t]['liab'], 'PROVISI': -prov, 'UM_KONTRAK': -e7['um'], 'LIAB_KONTRAK': -e7['lk'], 'PROVISI_PEMELIHARAAN': -e7['prov'], 'MODAL': -modal,
              'AKUM_OCI': -aoci, 'SALDO_LABA': -sl}
        for k_, y in NR.items(): put('AKUN:' + k_, '', t, y)
        st.update(kas=kas, ckpn=ck, ppn=ppn, pph=utpph, ki=ki, rk=rk, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    return R


def norm(ix): return '|'.join(sorted(x for x in ix.split('|') if x))


def mesin():
    H = {(r['id'], norm(r['indeks']), r['periode']): r['nilai'] for r in csv.DictReader(open(KEL + 'hasil.csv', encoding='utf-8'))}
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open(KEL + 'tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b, rel=1e-9, ab=None):
    a = 0.0 if a in ('', None) else float(a); b = float(b)
    return abs(a - b) <= max((0.5 if abs(b) > 1e4 else 1e-7) if ab is None else ab, rel * abs(b))


if __name__ == '__main__':
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        if i.startswith('AKUN:'): continue
        for t, x in d.items():
            n += 1; k = (i, norm(ix), t)
            if k not in H or not sama(H[k], x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', H.get(k, 'TIDAK ADA'))
    print(f'baris: {n} sel dibanding, {bad} beda')
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    ok = sum((i, '') in R and sama(H[(i, '', t)], R[(i, '')][t]) for i in pl for t in T)
    print(f'POS-LAPORAN: {ok} dari {len(pl) * len(T)} cocok; tanpa hitung tangan:', [i for i in pl if (i, '') not in R])
    try: pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
    except FileNotFoundError: pr = []
    nr = ok = 0; hil = []
    for i in pr:
        for (i2, ix, t), m in H.items():
            if i2 != i: continue
            nr += 1; x = next((d[t] for (j, jx), d in R.items() if j == i and norm(jx) == ix), None)
            if x is None: hil.append((i, ix))
            elif sama(m, x): ok += 1
    print(f'POS-RINCI: {len(pr)} pos, {ok} dari {nr} sel cocok; tanpa hitung tangan:', hil)
    bt = 0
    for (ak, t), m in TBm.items():
        x = R.get(('AKUN:' + ak, ''), {}).get(t, F(0))
        if not sama(m, x): bt += 1; print('TB BEDA', ak, t, 'tangan', float(x), 'mesin', m)
    print(f'TB: {len(TBm)} sel ({len({a for a, _ in TBm})} akun), {bt} beda')
