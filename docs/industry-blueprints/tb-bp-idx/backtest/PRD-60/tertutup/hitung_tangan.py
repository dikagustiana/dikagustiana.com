"""Hitung tangan PRD-60 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/s7/f/PRD-60 (dibuat mandor dari registry dan masukan terkini). Mesin hitung TIDAK dijalankan; rumus registry TIDAK dibaca
di sini. Kerangka lapis umum disalin dari PRD-47/tertutup/hitung_tangan.py (sudah cocok penuh), engine E7 ditulis dari kebijakan
OPS-46, lalu disesuaikan untuk satu engine, lapis khusus PRD-60 (denda, harga USD, kapitalisasi pengembangan).
hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py) untuk menghitung ulang dengan satu kebijakan diubah."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/PRD-60/'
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
R7, I7, C7, M7, S7, G7 = (ANG[(x, 'E7')] for x in 'ricmsg')
CL = C7
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
SEWA = L_[0]
SERIAL, PERTAHANAN, MRO = R7
SUKU = 'suku cadang dan komponen purna jual'
REK = 'rekayasa kontrak'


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
    PB7 = v('L3.PRD60.PORSI_BERSAMA_E7'); PK = v('L3.PRD60.PORSI_KAPITAL_PENG'); MASA = v('L3.PRD60.MASA_AMORT_PENG')
    PEM = {SERIAL: txt('L3.PRD60.PEMILIK_R1'), PERTAHANAN: txt('L3.PRD60.PEMILIK_R2'), MRO: txt('L3.PRD60.PEMILIK_R3')}

    # ================= B: kontrak, anggaran, volume (K-10..K-13)
    KOEF = {(i, m): v('L3.PRD60.KOEF_BAHAN', '*', i=i, m=m) for i in I7 for m in M7}
    VT = {t: {(r, i): v('L3.PRD60.VOL_ITEM', t, r=r, i=i) * v('L3.PRD60.KURVA_PENYELESAIAN', t, r=r, i=i) * (1 + SKV[t])
              for r in R7 for i in I7} for t in T}
    PAKAI7 = {t: {(r, i, m): VT[t][(r, i)] * KOEF[(i, m)] * (1 + v('L3.PRD60.SELISIH_PAKAI_M', t, m=m)) for r in R7 for i in I7 for m in M7} for t in T}
    PAKAI7M = {t: {m: sum(PAKAI7[t][(r, i, m)] for r in R7 for i in I7) for m in M7} for t in T}
    PS7 = {(r, i): v('L3.PRD60.PORSI_SUBKON_RI', '*', r=r, i=i) for r in R7 for i in I7}
    BAS7 = {i: ATR.get((i, 'L2.E7.BASIS_UPAH')) or txt('L2.E7.BASIS_UPAH', '*', i=i) for i in I7}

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

    # ================= upah harian kontrak (K-27, K-28, K-52)
    UV7 = {}
    for t in T:
        f_ = IUPAH[t] * (1 + SKU[t]); tj = v('L1.9.TARIF_JAM_HARIAN', t)
        sub = (lambda r, i: 1) if 'jam orang tanpa subkon' in M else (lambda r, i: 1 - PS7[(r, i)])
        jo = {(r, i): VT[t][(r, i)] * v('L3.PRD60.JAM_ORANG_ITEM', t, i=i) * sub(r, i) for r in R7 for i in I7}
        joi = {i: sum(jo[(r, i)] for r in R7) for i in I7}
        vs = {i: sum(VT[t][(r, i)] * (1 - PS7[(r, i)]) for r in R7) for i in I7}
        u7 = (sum(joi[i] for i in I7 if BAS7[i] == 'JAM') * tj + sum(vs[i] * v('L2.E7.TARIF_BORONG', t, i=i) for i in I7 if BAS7[i] == 'BORONG')) * f_
        if 'upah harian tanpa indeks' in M: u7 = u7 / IUPAH[t]
        UV7[t] = dict(jo=jo, jor={r: sum(jo[(r, i)] for i in I7) for r in R7}, tot=u7)
        put('L2.E7.UPAH_VARIABEL', '', t, u7)
        put('L3.PRD60.JAM_ORANG_MEMO', '', t, sum(jo.values()))

    # ================= SDM lapis umum (K-50..K-58)
    SD = {t: {} for t in T}; thrb = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bonb = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm = int(t[-2:])
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            das = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
            gaji = hc * das * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
            har = UV7[t]['tot'] if k == 'LANGSUNG' else F(0)
            thr = hc * das * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * das * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            bp = 0; bpd = {}
            for g_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
                bt = v('L1.9.BATAS_' + g_, t); bpd[g_] = hc * (min(das, bt) if bt else das) * v('L1.9.TARIF_' + g_, t); bp += bpd[g_]
            ta = thrb[k]; tby = ta + thr if nm == int(v('L1.9.BULAN_THR', t)) else F(0); thrb[k] = ta + thr - tby
            ba = bonb[k]; bby = ba + bon if nm == int(v('L1.9.BULAN_BONUS', t)) else F(0); bonb[k] = ba + bon - bby
            tot = gaji + har + thr + bon + bp
            SD[t][k] = dict(gaji=gaji, har=har, thr=thr, bon=bon, bp=bp, bpd=bpd, tot=tot, ug=(gaji + har) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t],
                            ub=bp * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t], thr_ak=thrb[k], bon_ak=bonb[k], tby=tby, bby=bby)
            put('L1.9.BIAYA_SDM', f'k={k}', t, tot)

    # ================= E7 kontrak, progres, pendapatan, biaya (K-110..K-139)
    E7X = {}; st7r = {}
    st7 = {r: dict(ev=sa('L2.E7.EV_KUM', r=r), bk=sa('L2.E7.BIAYA_KUM', r=r), pk=sa('L2.E7.PDPT_KUM', r=r),
                   um=sa('L2.E7.UM_SALDO', r=r), ret=sa('L2.E7.RETENSI_SALDO', r=r), neto=sa('L2.E7.NETO_KONTRAK', r=r),
                   prov=sa('L2.E7.PROVISI_PEML', r=r), rugi=sa('L2.E7.RUGI_KONTRAK_SALDO', r=r)) for r in R7}
    stm = {m: dict(q=sa('L2.E7.STOK_UNIT', m=m), v=sa('L2.E7.SALDO_MATERIAL', m=m), cad=sa('L2.E7.CAD_USANG_BAHAN', m=m)) for m in M7}
    kemb = F(0); kap_hist = []; nk1 = {}
    for ti, t in enumerate(T):
        I_ = IINF[t]
        hrap = {m: v('L3.PRD60.HARGA_ANGGARAN_BAHAN', t, m=m) for m in M7}
        rbu = {i: sum(KOEF[(i, m)] * hrap[m] for m in M7) for i in I7}
        bsr = {(r, i): rbu[i] + v('L3.PRD60.JAM_ANGGARAN_UNIT', t, r=r, i=i) + v('L3.PRD60.ALAT_ANGGARAN_UNIT', t, r=r, i=i) for r in R7 for i in I7}
        X = {}
        for r in R7:
            hn = v('L3.PRD60.HARGA_NOMINAL', t, r=r)
            pct = min(v('L3.PRD60.BATAS_DENDA', t, r=r), v('L3.PRD60.HARI_TERLAMBAT', t, r=r) * v('L3.PRD60.TARIF_DENDA_HARI', t, r=r))
            if 'denda maks' in M: pct = max(v('L3.PRD60.BATAS_DENDA', t, r=r), v('L3.PRD60.HARI_TERLAMBAT', t, r=r) * v('L3.PRD60.TARIF_DENDA_HARI', t, r=r))
            denda = pct * hn
            nka = hn - (0 if 'denda tidak mengurangi harga' in M else denda)
            if 'nilai langsung terkunci' in M: nka = nk1.setdefault(r, nka)
            rl = sum(v('L3.PRD60.VOL_ITEM', t, r=r, i=i) * bsr[(r, i)] for i in I7)
            rapovh = v('L3.PRD60.OVERHEAD_ANGGARAN', t, r=r); rap = rl + rapovh
            ne = nka   # tanpa VO
            evb = sum(VT[t][(r, i)] * bsr[(r, i)] for i in I7); evk = st7[r]['ev'] + evb
            bac = sum(v('L3.PRD60.VOL_ITEM', t, r=r, i=i) * bsr[(r, i)] for i in I7)
            prog = evk / bac
            X[r] = dict(hn=hn, rap=rap, rapovh=rapovh, nka=nka, ne=ne, evb=evb, evk=evk, bac=bac, prog=prog, denda=denda)
            put('L3.PRD60.DENDA_ESTIMASI', f'r={r}', t, denda); put('L3.PRD60.HARGA_KONTRAK_NETO', f'r={r}', t, hn - denda)
            put('L2.E7.NILAI_KONTRAK_AWAL', f'r={r}', t, nka); put('L2.E7.NILAI_EFEKTIF', f'r={r}', t, ne); put('L2.E7.EV_BULAN', f'r={r}', t, evb)
            put('L2.E7.PROGRES_KUM', f'r={r}', t, prog); put('L2.E7.RAP_TOTAL', f'r={r}', t, rap)
            for i in I7: put('L2.E7.VOL_TERPASANG', f'r={r}|i={i}', t, VT[t][(r, i)])
        # material (K-120..K-123)
        mat = {}
        kurs = v('L1.1.KURS', t)
        kbeda = F(0)
        for m in M7:
            use = PAKAI7M[t][m]; usen = PAKAI7M[nxt(ti)][m]
            tgt = usen * v('L3.PRD60.DIO_BAHAN_M', t, m=m) / (HK[t] if 'stok hari kerja' in M else DAYS[t]); beli = max(F(0), use + tgt - stm[m]['q'])
            usd = v('L3.PRD60.HARGA_USD_M', t, m=m)
            h = (v('L3.PRD60.HARGA_LOKAL_M', t, m=m) + usd * (v('L3.PRD60.KURS_CATAT') if 'usd pakai kurs catat' in M else kurs)) * (1 + SKB[t])
            brp = beli * h
            avg = (stm[m]['v'] + brp) / (stm[m]['q'] + beli) if stm[m]['q'] + beli else F(0)
            ev = stm[m]['v'] + brp - use * avg; cad = ev * v('L3.PRD60.USANG_BAHAN_M', t, m=m)
            mat[m] = dict(beli=beli, brp=brp, avg=avg, ev=ev, cad=cad, bu=cad - stm[m]['cad'], h=h, q=stm[m]['q'] + beli - use)
            kbeda += usd * beli * (kurs - v('L3.PRD60.KURS_CATAT'))
            stm[m] = dict(q=stm[m]['q'] + beli - use, v=ev, cad=cad)
            for nmx, y in (('BELI_RP', brp), ('HARGA_RATA', avg), ('PAKAI_M', use), ('SALDO_MATERIAL', ev), ('BELI_UNIT', beli),
                           ('HARGA_BAHAN', h), ('STOK_UNIT', mat[m]['q']), ('CAD_USANG_BAHAN', cad)):
                put('L2.E7.' + nmx, f'm={m}', t, y)
        put('L3.PRD60.KURS_BEDA_MEMO', '', t, kbeda)
        # sumber daya, subkon, sewa (K-124, K-125)
        jsr = {(r, s): sum(VT[t][(r, i)] * v('L3.PRD60.JAM_ALAT_ITEM', t, i=i, s=s) for i in I7) for r in R7 for s in S7}
        jtot = {s: sum(jsr[(r, s)] for r in R7) for s in S7}
        jmr = {r: sum(jsr[(r, s)] for s in S7) for r in R7}
        util = {}
        for s in S7:
            jt = HK[t] * v('L3.PRD60.SHIFT_ALAT', t, s=s) * v('L3.PRD60.JAM_SHIFT_ALAT', t, s=s) * v('L3.PRD60.UNIT_ALAT', t, s=s) * (1 - v('L3.PRD60.HENTI_ALAT', t, s=s))
            js = jtot[s] * (1 - (0 if 'utilisasi dari jam butuh' in M else v('L3.PRD60.PORSI_SEWA_ALAT', t, s=s))); util[s] = js / jt if jt else F(0)
            put('L2.E7.UTILISASI', f's={s}', t, util[s]); put('L2.E7.JAM_TERSEDIA', f's={s}', t, jt)
        um = max(util.values()); fs = min(F(1), um / v('L3.PRD60.KAP_NORMAL_PABRIK', t))
        if 'serap kontrak tanpa batas' in M: fs = um / v('L3.PRD60.KAP_NORMAL_PABRIK', t)
        put('L2.E7.UTIL_PENENTU', '', t, um); put('L2.E7.FAKTOR_SERAP', '', t, fs)
        subk = {(r, i): VT[t][(r, i)] * PS7[(r, i)] * v('L3.PRD60.HARGA_SUBKON_RI', t, r=r, i=i) for r in R7 for i in I7}
        sewa = {(r, i): sum(VT[t][(r, i)] * v('L3.PRD60.JAM_ALAT_ITEM', t, i=i, s=s) * v('L3.PRD60.PORSI_SEWA_ALAT', t, s=s)
                            * v('L3.PRD60.TARIF_SEWA_ALAT', t, s=s) for s in S7) for r in R7 for i in I7}
        subsewa = {r: sum(subk[(r, i)] + sewa[(r, i)] for i in I7) for r in R7}
        # kapitalisasi pengembangan (K-129b)
        # revisi 10: dua bagian; keduanya mengurangi pool 1 dan 2, membentuk aset, dan menjadi kredit akun KAPITALISASI_BIAYA
        kap_tl = SD[t]['TIDAK_LANGSUNG']['tot'] * PB7 * (1 if 'kapital tl tanpa porsi' in M else PK)
        kap_st = SD[t]['UMUM' if 'kapital staf dari umum' in M else 'STAF_PABRIK']['tot'] * PB7 * PK
        kap = kap_tl + (0 if 'kapitalisasi tanpa staf' in M else kap_st)
        put('L2.E7.KAPITAL_SDM_TL', '', t, kap_tl); put('L2.E7.KAPITAL_STAF', '', t, kap_st)
        kap_hist.append(kap)
        amort = sum(x / MASA for x in kap_hist) if MASA else F(0)
        if 'amortisasi hanya bulan itu' in M: amort = kap / MASA
        kemb = kemb + kap - amort
        put('L2.E7.KAPITAL_PENGEMBANGAN', '', t, kap); put('L2.E7.AMORT_PENGEMBANGAN', '', t, amort); put('L2.E7.SALDO_PENGEMBANGAN', '', t, kemb)
        # pool (K-129..K-132)
        pool = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB7 - (0 if 'pool tl tanpa kapitalisasi' in M else kap_tl),
                SD[t]['STAF_PABRIK']['tot'] * PB7 - (0 if 'pool staf tanpa kapitalisasi' in M else kap_st),
                (PENY_PAB[t] - (LS[t]['peny'] if 'pool penyusutan tanpa sewa' in M else 0)) * PB7,
                v('L3.PRD60.KANTOR_LAP', t) * I_, v('L3.PRD60.UTIL_LAP', t) * I_ * (1 + SKE[t]),
                v('L3.PRD60.PEML_ALAT', t) * I_, v('L3.PRD60.KESELAMATAN', t) * I_, v('L3.PRD60.ASURANSI_PROGRAM', t) * I_,
                v('L3.PRD60.PENGAMANAN', t) * I_, v('L3.PRD60.UJI_MUTU', t) * I_]
        jmt = sum(jmr.values()); evt = sum(X[r]['evb'] for r in R7)
        g5 = v('L2.E7.POOL_UTIL_LAP_TARIF', t) * jmt * I_ * (1 + SKE[t]); g6 = v('L2.E7.POOL_PEML_ALAT_TARIF', t) * jmt * I_
        g10 = v('L2.E7.POOL_UJI_MUTU_TARIF', t) * evt * I_
        if 'tarif uji mutu tanpa indeks' in M: g10 = g10 / I_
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
        Lt7 = SD[t]['LANGSUNG']['tot'] * PB7
        if not jot or 'tenaga langsung selalu menganggur' in M: idle += Lt7  # K-31 (revisi 11)
        bu7 = sum(mat[m]['bu'] for m in M7)
        put('L2.E7.BEBAN_USANG', '', t, bu7); put('L2.E7.IDLE', '', t, idle)
        put('L2.E7.POOL_UTIL_LAP_GERAK', '', t, g5); put('L2.E7.POOL_PEML_ALAT_GERAK', '', t, g6); put('L2.E7.POOL_UJI_MUTU_GERAK', '', t, g10)
        for g in range(10): put('L2.E7.POOL_NILAI', f'g={G7[g]}', t, pool[g])
        hpp7 = idle + bu7; neto_c = {c: F(0) for c in C7}; tagih_c = {c: F(0) for c in C7}; dppn_c = {c: F(0) for c in C7}
        aol, lol = F(0), F(0)
        sum_pdpt = sum_bk = sum_bpm = sum_brg = F(0); upah_ovh = F(0); f15 = f19 = F(0); akt = umt = F(0)
        for r in R7:
            bb = sum(PAKAI7[t][(r, i, m)] * mat[m]['avg'] for i in I7 for m in M7)
            up = Lt7 * jor[r] / jot if jot else F(0)
            ovh = alok[r] + ovg[r]
            bk_ = bb + up + subsewa[r] + ovh + v('L2.E7.OVH_TUNDA', t, r=r) + v('L2.E7.MOBIL_DEMOB', t, r=r)
            x = X[r]; bkum = st7[r]['bk'] + bk_
            sisl = (x['bac'] - x['evk']) * (1 + v('L3.PRD60.OVERRUN_KONTRAK', t, r=r))
            siso = x['rapovh'] * (1 if 'sisa ovh tanpa progres' in M else 1 - x['prog'])
            eac = bkum + sisl + siso; poc = F(0) if eac == 0 else min(F(1), bkum / eac)
            pkum = x['ne'] * poc; pdpt = pkum - st7[r]['pk']
            tb = (x['hn'] if 'termin dari harga nominal' in M else x['ne']) * v('L3.PRD60.TERMIN_KONTRAK', t, r=r); ump = v('L3.PRD60.UM_KONTRAK', t, r=r)
            umd = x['nka'] * ump if txt('L3.PRD60.BULAN_TTD', t, r=r) == t else F(0)
            pot = min(st7[r]['um'] + umd, tb * ump); umsal = st7[r]['um'] + umd - pot
            rd = tb * v('L3.PRD60.RETENSI_KONTRAK', t, r=r)
            rc = (st7[r]['ret'] + (0 if 'retensi cair tanpa bulan itu' in M else rd)) if txt('L3.PRD60.BULAN_SERAH', t, r=r) == t else F(0)
            rsal = st7[r]['ret'] + rd - rc
            tagih = tb - pot - rd + rc; dppn = (0 if 'dasar ppn tanpa uang muka' in M else umd) + tb - pot
            neto = st7[r]['neto'] + pdpt - tb; ak_ = max(F(0), neto); lk = max(F(0), -neto)
            bpm = (tb if 'garansi dari termin' in M else pdpt) * v('L3.PRD60.GARANSI_KONTRAK', t, r=r); prov = st7[r]['prov'] + bpm - (0 if 'perbaikan tidak memakai provisi' in M else v('L3.PRD60.BIAYA_PERBAIKAN_GARANSI', t, r=r))
            rt = max(F(0), eac - x['ne']) * (1 - poc); brg = rt - st7[r]['rugi']
            c = PEM[r]
            neto_c[c] += pdpt; tagih_c[c] += tagih; dppn_c[c] += dppn
            hpp7 += bk_ + bpm + brg; aol += ak_ + rsal; lol += lk + umsal + prov + rt
            sum_pdpt += pdpt; sum_bk += bk_; sum_bpm += bpm; sum_brg += brg; upah_ovh += up + ovh
            f15 += x['denda'] * poc; f19 += (pdpt / x['ne'] if x['ne'] else 0) * x['denda']; akt += ak_; umt += umsal
            for nmx, y in (('BIAYA_KONTRAK', bk_), ('UPAH_PROYEK', up), ('OVH_PROYEK', ovh), ('BIAYA_BAHAN_R', bb), ('BIAYA_SUBKON_SEWA', subsewa[r]),
                           ('EAC', eac), ('POC_KUM', poc), ('PDPT_POC', pdpt), ('TERMIN_BRUTO', tb), ('UM_DITERIMA', umd), ('POTONG_UM', pot),
                           ('UM_SALDO', umsal), ('RETENSI_DITAHAN', rd), ('RETENSI_CAIR', rc), ('RETENSI_SALDO', rsal), ('TAGIH_PIUTANG', tagih),
                           ('ASET_KONTRAK', ak_), ('LIAB_KONTRAK', lk), ('BEBAN_PEML', bpm), ('PROVISI_PEML', prov), ('BEBAN_RUGI', brg),
                           ('BIAYA_KUM', bkum), ('JAM_ORANG_R', jor[r]), ('JAM_MESIN_R', jmr[r]), ('OVH_GERAK', ovg[r]),
                           ('MARGIN_PROYEK', pdpt - bk_ - bpm - brg)):
                put('L2.E7.' + nmx, f'r={r}', t, y)
            st7[r].update(ev=x['evk'], bk=bkum, pk=pkum, um=umsal, ret=rsal, neto=neto, prov=prov, rugi=rt)
            st7r.setdefault(t, {})[r] = rt
        bj7 = {c: (v('L2.E7.NILAI_DITAWAR', t, c=c) + v('L2.E7.NILAI_DILEWATI', t, c=c)) * v('L2.E7.TARIF_TELAAH', t, c=c)
               + v('L2.E7.NILAI_DITAWAR', t, c=c) * v('L2.E7.WIN_RATE', t, c=c) * v('L2.E7.TARIF_AWAL', t, c=c) for c in C7}
        pool_tunai = sum(pool[3:]) + g5 + g6 + g10
        beli7 = sum(mat[m]['brp'] for m in M7) + sum(subsewa.values())
        E7X[t] = dict(netc=neto_c, dp=tagih_c, dppn=dppn_c, hpp=hpp7, beli=beli7, pers=sum(mat[m]['ev'] - mat[m]['cad'] for m in M7),
                      aol=aol, lol=lol, ovh=pool_tunai, bj=sum(bj7.values()), kap=kap, amort=amort, kemb=kemb, kap_akun=kap_tl + kap_st)
        E7X[t].update(subk=sum(subk.values()), sewa=sum(sewa.values()), pool=pool, g5=g5, g6=g6, g10=g10)
        put('L2.E7.IF_HPP', '', t, hpp7); put('L2.E7.IF_BELI', '', t, beli7); put('L2.E7.POOL_TUNAI', '', t, pool_tunai)
        for c in C7:
            put('L2.E7.BEBAN_JUAL_LAIN', f'c={c}', t, bj7[c]); put('L2.E7.IF_PDPT_NETO', f'c={c}', t, neto_c[c])
            put('L2.E7.IF_DASAR_PIUTANG', f'c={c}', t, tagih_c[c]); put('L2.E7.IF_DASAR_PPN', f'c={c}', t, dppn_c[c])
        # memo lapis khusus
        put('L3.PRD60.PDPT_KONTRAK_MEMO', '', t, sum_pdpt); put('L3.PRD60.COGS_MEMO', '', t, sum_bk)
        put('L3.PRD60.MARGIN_KONTRAK_MEMO', '', t, sum_pdpt - sum_bk - sum_bpm - sum_brg)
        put('L3.PRD60.FSLI_1', '', t, sum_pdpt - R[('L2.E7.PDPT_POC', f'r={MRO}')][t]); put('L3.PRD60.FSLI_2', '', t, R[('L2.E7.PDPT_POC', f'r={MRO}')][t])
        put('L3.PRD60.FSLI_6', '', t, sum(mat[m]['ev'] for m in M7) - mat[SUKU]['ev']); put('L3.PRD60.FSLI_8', '', t, mat[SUKU]['ev'])
        put('L3.PRD60.FSLI_15', '', t, f15); put('L3.PRD60.FSLI_19', '', t, f19)
        put('L3.PRD60.WC_KONTRAK_MEMO', '', t, akt + sum(mat[m]['ev'] for m in M7) - umt)
        put('L3.PRD60.TARIF_JAM_MEMO', '', t, upah_ovh / jot if jot else F(0))
        ri = (SERIAL, REK)
        bb_ri = sum(PAKAI7[t][(SERIAL, REK, m)] * mat[m]['avg'] for m in M7)
        put('L3.PRD60.REKAYASA_MEMO', '', t, bb_ri + (Lt7 * UV7[t]['jo'][ri] / jot if jot else 0) + subk[ri] + sewa[ri])

    # ================= lapis umum: laporan (K-40..K-103)
    TPPN = v('L1.13.TARIF_PPN'); PMS = v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
          'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
    KI, RK = FAS[0], FAS[1]
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in CL}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              ki=sa('L1.12.PINJAMAN', f=KI), rk=sa('L1.12.PINJAMAN', f=RK), sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), lsp=F(0), kor=F(0), pphy=F(0), oci=sa('L1.13.AKUM_OCI'))
    TB0 = {r['akun']: F(r['nilai']) for r in csv.DictReader(open(MAS + '/tb_awal.csv', encoding='utf-8'))}
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in CL) + TB0['PERS_MATERIAL'] + TB0['PENYISIHAN_PERS']
            + TB0['ASET_KONTRAK'] + TB0['PIUTANG_RETENSI'] + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    mkl0 = -(TB0['UTANG_USAHA'] + TB0['UTANG_LAIN'] + TB0['AKRUAL'] + TB0['UTANG_THR'] + TB0['UTANG_GAJI'] + TB0['UTANG_BPJS'] + TB0['UTANG_BONUS']
             + TB0['LIAB_IMBALAN'] + TB0['UTANG_PPH'] + TB0['UTANG_PPN'] + TB0['PROVISI'] + TB0['LIAB_KONTRAK'] + TB0['UM_KONTRAK']
             + TB0['PROVISI_PEMELIHARAAN'] + TB0['PROVISI_RUGI_KONTRAK'])
    st.update(mka=mka0, mkl=mkl0)
    for t in T:
        Dd = DAYS[t]; I_ = IINF[t]; e7 = E7X[t]
        netc = dict(e7['netc']); dp = dict(e7['dp']); dppn = dict(e7['dppn'])
        pend = sum(netc.values())
        hpp = e7['hpp']
        komisi = sum(netc[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in CL)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I_; listing = sum(v('L1.8.LISTING', t, c=c) for c in CL)
        piut = {c: dp[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in CL}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in CL}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        pj = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'JUAL')
        bje = e7['bj']
        bj = komisi + promosi + listing + SD[t]['JUAL']['tot'] + pj + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I_
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        pu = sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'UMUM')
        bu = gat + SD[t]['UMUM']['tot'] + pu + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) - (0 if 'amortisasi pengembangan di luar laba rugi lain' in M else e7['amort'])
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny'] + (0 if 'amortisasi bukan penyusutan' in M else e7['amort'])
        bki = st['ki'] * v('L1.12.BUNGA_PCT', t, f=KI) / 12; brk = st['rk'] * v('L1.12.BUNGA_PCT', t, f=RK) / 12
        keu = bki + brk + LS[t]['bunga'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(dppn[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in CL) * TPPN
        beli_bersih = e7['beli']
        dlain = gat + e7['ovh'] + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli_bersih + dlain + capex + (e7['kap'] if 'kapitalisasi kena ppn masukan' in M else 0)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli_bersih * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + e7['ovh']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        mka = sum(piut.values()) - sum(ckpn.values()) + e7['pers'] + e7['aol'] + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + e7['lol'] + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in CL))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - e7['kap']
        fin0 = v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI) - LS[t]['pokok'] + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t)
        pre = st['kas'] + op + inv + fin0; kmin = v('L1.12.KAS_MIN', t); plaf = v('L1.12.PLAFON', t, f=RK)
        rv = min(kmin - pre, plaf - st['rk']) if pre < kmin else -min(pre - kmin, st['rk'])
        kas = pre + rv; ki = st['ki'] + v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI); rk = st['rk'] + rv
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + LS[t]['rou'] + ptg + e7['kemb']; liabx = mkl + ki + rk + LS[t]['liab']; ek = sa('L1.13.MODAL') + sl + aoci
        for nmx, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain),
                       ('EBIT', ebit), ('PENY_TOTAL', peny), ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb),
                       ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl), ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx),
                       ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                       ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nmx, '', t, y)
        for nmx, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain),
                       ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('AKUM_OCI', aoci), ('SALDO_LABA', sl),
                       ('MODAL', sa('L1.13.MODAL')), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)), ('PPH_FINAL', F(0)), ('SALDO_PPH_FINAL', F(0))):
            put('L1.13.' + nmx, '', t, y)
        put('L1.9.UPAH_HARIAN', 'k=LANGSUNG', t, SD[t]['LANGSUNG']['har'])
        put('L3.PRD60.FSLI_20', '', t, sum(piut.values()))
        # akun TB laba rugi (arus bulan itu) untuk bagian O
        TBX = {'PDPT_KONSTRUKSI': -pend, 'KOMISI': komisi, 'PROMOSI': promosi, 'LISTING': listing, 'CKPN_BEBAN': bck,
               'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['har'],
               'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
               'IMBALAN': v('L1.9.IMBALAN_KERJA', t), 'JASA_MANAJEMEN': bers, 'AMORT_PREPAID': PP[t]['amort'],
               'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': bki + brk, 'BUNGA_SEWA': LS[t]['bunga'],
               'PDPT_BUNGA': -v('L1.15.PDPT_BUNGA', t), 'LAIN_LAIN': -v('L1.15.LAIN_LAIN', t), 'LABA_JUAL_ASET': -ll,
               'PROVISI_BEBAN': v('L1.12.PROVISI_BEBAN', t), 'PAJAK_KINI': pph, 'PAJAK_TANGGUHAN': ptb,
               'IDLE': R[('L2.E7.IDLE', '')][t], 'BEBAN_NRV': R[('L2.E7.BEBAN_USANG', '')][t], 'JUAL_KHUSUS': bje,
               'K20_BEBAN_AMORT_LUAR_HPP': e7['amort'], 'KAPITALISASI_BIAYA': -e7['kap_akun'],
               'HPP_BAHAN_KONTRAK': sum(R[('L2.E7.BIAYA_BAHAN_R', f'r={r}')][t] for r in R7),
               'HPP_PEMELIHARAAN': sum(R[('L2.E7.BEBAN_PEML', f'r={r}')][t] for r in R7),
               'HPP_RUGI_KONTRAK': sum(R[('L2.E7.BEBAN_RUGI', f'r={r}')][t] for r in R7),
               'K7_HPP_MOBIL_DEMOB': sum(v('L2.E7.MOBIL_DEMOB', t, r=r) for r in R7), 'HPP_OVH_TUNDA': sum(v('L2.E7.OVH_TUNDA', t, r=r) for r in R7)}
        pz = e7['pool']
        for nm_, y in (('OVH_LAP_KANTOR_LAP', pz[3]), ('OVH_LAP_UTIL_LAP', pz[4] + e7['g5']), ('OVH_LAP_PEML_ALAT', pz[5] + e7['g6']),
                       ('OVH_LAP_KESELAMATAN', pz[6]), ('OVH_LAP_ASURANSI_CAR', pz[7]), ('OVH_LAP_PENGAMANAN', pz[8]),
                       ('OVH_LAP_UJI_MUTU', pz[9] + e7['g10']), ('HPP_SUBKON_KONTRAK', e7['subk']), ('HPP_SEWA_ALAT_KONTRAK', e7['sewa']),
                       ('KIRIM', F(0)), ('VARIANS_KONTRAK', F(0)), ('PPH_FINAL', F(0)), ('SELISIH_KURS', F(0)), ('DERIVATIF_LR', F(0))):
            TBX[nm_] = y
        for g_, nm_ in (('KES', 'BPJS_KES'), ('JHT', 'BPJS_JHT'), ('JKK', 'BPJS_JKK'), ('JKM', 'BPJS_JKM'), ('JP', 'BPJS_JP')):
            TBX[nm_] = sum(SD[t][k]['bpd'][g_] for k in K)
        for g_ in GA: TBX['GA_' + g_] = sum(v(f'L1.10.{g_}_DASAR', t, d=d) for d in DEPT) * I_
        for k_, y in TBX.items(): put('AKUN:' + k_, '', t, y)
        # akun neraca TB (saldo akhir bulan, debit positif) menurut O.2
        kum = st.setdefault('kum', dict(ppnk=F(0), ppnm=F(0), setor=F(0), pph25=F(0)))
        for a_, b_ in (('ppnk', ppnk), ('ppnm', ppnm), ('setor', setor), ('pph25', v('L1.13.PPH25', t))): kum[a_] += b_
        jr = lambda nm_: sum(R[('L2.E7.' + nm_, f'r={r}')][t] for r in R7)
        NR = {'KAS': kas, 'PIUTANG': sum(piut.values()), 'CKPN': -sum(ckpn.values()), 'UM_BELI': v('L1.14.UM_PEMASOK', t), 'PREPAID': PP[t]['akhir'],
              'PERS_MATERIAL': sum(R[('L2.E7.SALDO_MATERIAL', f'm={m}')][t] for m in M7), 'PENYISIHAN_PERS': -sum(R[('L2.E7.CAD_USANG_BAHAN', f'm={m}')][t] for m in M7),
              'ASET_KONTRAK': jr('ASET_KONTRAK'), 'LIAB_KONTRAK': -jr('LIAB_KONTRAK'), 'PIUTANG_RETENSI': jr('RETENSI_SALDO'), 'UM_KONTRAK': -jr('UM_SALDO'),
              'PROVISI_PEMELIHARAAN': -jr('PROVISI_PEML'), 'PROVISI_RUGI_KONTRAK': -sum(st7r[t][r] for r in R7),
              'ASET_TETAP': sum(FA[t][a]['h'] for a in A), 'AKUM': -sum(FA[t][a]['ak'] for a in A), 'ADP': sum(FA[t][a]['adp'] for a in A),
              'ROU': LS[t]['rou'], 'LIAB_SEWA': -LS[t]['liab'], 'ASET_PAJAK_TANGGUHAN': ptg, 'K18_ASET_PENGEMBANGAN': e7['kemb'],
              'PPH25': kum['pph25'], 'UTANG_PPH': -(utpph + kum['pph25']), 'PPN_MASUK': kum['ppnm'], 'UTANG_PPN': -(ppn + kum['ppnm']),
              'UTANG_USAHA': -ub, 'UTANG_LAIN': -ul, 'AKRUAL': -akr, 'UTANG_THR': -sum(SD[t][k]['thr_ak'] for k in K), 'UTANG_GAJI': -sum(SD[t][k]['ug'] for k in K),
              'UTANG_BPJS': -sum(SD[t][k]['ub'] for k in K), 'UTANG_BONUS': -sum(SD[t][k]['bon_ak'] for k in K), 'LIAB_IMBALAN': -imb, 'PROVISI': -prov,
              'UTANG_BANK': -(ki + rk), 'MODAL': -sa('L1.13.MODAL'), 'SALDO_LABA': -sl, 'AKUM_OCI': -aoci, 'UM_JUAL': -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in CL),
              'PIUTANG_TALANGAN': F(0), 'DERIVATIF': F(0), 'KAS_DIBATASI_LAIN': F(0), 'UTANG_PPH_FINAL': F(0)}
        for k_, y in NR.items(): put('SALDO:' + k_, '', t, y)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, ki=ki, rk=rk, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    return R


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/PRD-60/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    # akun TB laba rugi: arus bulan = saldo bulan itu - saldo bulan lalu (akun laba rugi mulai nol)
    tb = {}
    for r in csv.DictReader(open('/tmp/s7/f/PRD-60/tb_akhir.csv', encoding='utf-8')): tb.setdefault(r['akun'], {})[r['periode']] = F(r['nilai'])
    for ak, d in tb.items():
        prev = F(0)
        for t in T: H[('SALDO:' + ak, '', t)] = str(float(d.get(t, F(0))))
        for t in T:
            H[('AKUN:' + ak, '', t)] = str(float(d.get(t, F(0)) - prev)); prev = d.get(t, F(0))
    return H


if __name__ == '__main__':
    R = hitung(); H = mesin(); n = bad = 0
    pl = {r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))}
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key)
            n += 1
            try: ok = abs(float(m) - float(x)) <= max(0.5, 1e-9 * abs(float(x)))
            except (TypeError, ValueError): ok = False
            if not ok:
                bad += 1
                if bad <= 60: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'{n} sel dibanding, {bad} beda')
    def cocok(ks):
        g = [(k, t) for k in ks for t in T if t in R[k] or (k[0], '|'.join(sorted(y for y in k[1].split('|') if y)), t) in H]
        b_ = sum(abs(float(H[(k[0], '|'.join(sorted(y for y in k[1].split('|') if y)), t)]) - float(R[k][t])) <= max(0.5, 1e-9 * abs(float(R[k][t]))) for k, t in g)
        return f'{b_} dari {len(g)}'
    prs = {r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
    print('pos laporan', cocok([k for k in R if k[0] in pl]), '| pos rinci', cocok([k for k in R if k[0] in prs]),
          '| akun laba rugi', cocok([k for k in R if k[0].startswith('AKUN:')]), '| akun neraca', cocok([k for k in R if k[0].startswith('SALDO:')]))
    akun = {k[0][6:] for k in H if k[0].startswith('SALDO:')}; punya = {k[0].split(':')[1] for k in R if ':' in k[0]}
    print('akun TB mesin tanpa hitung tangan:', sorted(akun - punya), '| hitung tangan tanpa akun mesin:', sorted(punya - akun))
    lb = F(0); lr = F(0)
    for t in T:
        lb += R[('L1.15.LABA_BERSIH', '')][t]; lr += sum(d[t] for k, d in R.items() if k[0].startswith('AKUN:'))
        nr = sum(d[t] for k, d in R.items() if k[0].startswith('SALDO:'))
        print(t, 'akun laba rugi + laba kumulatif', round(float(lr + lb)), '| IDLE bulan', round(float(R[('L2.E7.IDLE', '')][t])), '| jumlah akun neraca', round(float(nr), 3))
    print('pos laporan tanpa hitung tangan:', sorted(i for i in pl if not any(k[0] == i for k in R)))
    try:
        pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
        print('pos rinci tanpa hitung tangan:', [i for i in pr if not any(k[0] == i for k in R)])
    except FileNotFoundError: pass
