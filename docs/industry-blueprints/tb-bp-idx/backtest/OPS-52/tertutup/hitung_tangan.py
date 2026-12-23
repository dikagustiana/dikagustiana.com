"""Hitung tangan OPS-52 (E8, penyedia tenaga alih daya) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran
mesin /tmp/s7/f/OPS-52 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum disalin dari OPS-50/tertutup/hitung_tangan.py
(registry L1 identik); engine E8 dan lapis khusus ditulis menurut bagian B-E dan O. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py).
Disesuaikan dengan revisi registry 10 menurut K-15, K-19, K-28, K-56, K-80, K-96, dan bagian O."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-52/'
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


# basis alokasi pool menurut urutan tabel K-29: JO jam orang, JA jam alat, VO unit dikerjakan, LU luas area
BASIS_POOL = ['JO', 'JO', 'JA', 'JA', 'JO', 'VO', 'JA', 'JO', 'JO', 'LU']
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS52.'
E = 'L2.E8.'
TTP, GNT = RR
SRG, = MM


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
    PB = v(E + 'PORSI_BERSAMA')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ---------------- K-12: orang-bulan, tarif kontrak, pendapatan
    IDX = {}; ik = {c: F(1) for c in C}
    for t in T:
        for c in C:
            e_ = v(X + 'ESKALASI_TARIF', t, c=c)
            ik[c] = ik[c] * (1 + e_) if 'eskalasi tarif tidak kumulatif' not in M else 1 + e_
            IDX[(t, c)] = ik[c]; put(X + 'IDX_TARIF', f'c={c}', t, ik[c])
    VJ, VP, VB, VK, PN = {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for c in C:
                ix = f'p={p}|c={c}'; pos = v(X + 'POS_KONTRAK', t, p=p, c=c)
                fr = 1 - dv(v(X + 'POSISI_KOSONG_HARI', t, p=p, c=c), pos * (DAYS[t] if 'posisi kosong dibagi hari kerja bukan hari kalender' not in M else HK[t]))
                ob = pos * fr; VJ[(t, p, c)] = ob * (1 + SKV[t])
                hk_ = v(X + 'BIAYA_ORANG', t, p=p, c=c) * (1 + (v(X + 'MARKUP_FEE', t, p=p, c=c) if 'tarif kontrak tanpa markup' not in M else 0)) * (IDX[(t, c)] if 'tarif kontrak tanpa eskalasi' not in M else 1)
                kot = VJ[(t, p, c)] * hk_ * (1 + SKH[t]); dis = kot * v(E + 'DISKON_PCT', t, p=p, c=c); sla = (kot - dis) * v(X + 'POTONGAN_SLA_PCT', t, p=p, c=c)
                PN[(t, p, c)] = kot - dis - (sla if 'potongan SLA tidak mengurangi pendapatan' not in M else 0)
                for nm, y in ((X + 'FILL_RATE', fr), (X + 'ORANG_BULAN', ob), (X + 'HARGA_KONTRAK', hk_), (E + 'VOL_JUAL', ob), (E + 'HARGA_BP', hk_ * (1 + SKH[t])), (E + 'VOL_JUAL_BP', VJ[(t, p, c)]),
                              (E + 'PDPT_KOTOR', kot), (E + 'DISKON', dis), (E + 'POTONGAN_SLA', sla), (E + 'PDPT_NETO', PN[(t, p, c)])): put(nm, ix, t, y)
            VP[(t, p)] = sum(VJ[(t, p, c)] for c in C); VB[(t, p)] = sum(v(E + 'VOL_TAK_TAGIH', t, p=p, c=c) for c in C)
            VK[(t, p)] = VP[(t, p)] + (VB[(t, p)] if 'orang-bulan tanpa tagihan tidak ikut dikerjakan' not in M else 0)
            for nm, y in (('VOL_JUAL_P', VP[(t, p)]), ('VOL_BOCOR_P', VB[(t, p)]), ('VOL_KERJA_P', VK[(t, p)])): put(E + nm, f'p={p}', t, y)
            put(X + 'POTONGAN_ORANG_BULAN', f'p={p}', t, dv(sum(R[(E + 'POTONGAN_SLA', f'p={p}|c={c}')][t] for c in C), VP[(t, p)]))
            put(X + 'TURNOVER', f'p={p}', t, dv(v(X + 'KELUAR_ORANG', t, p=p), sum(v(X + 'POS_KONTRAK', t, p=p, c=c) for c in C)))
        for c in C: put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(VJ[(t, p, c)] for p in P))
    NETC = {(t, c): sum(PN[(t, p, c)] for p in P) for t in T for c in C}

    # ---------------- K-19: aset kontrak, uang muka kontrak, dasar tagihan
    AKK, LMK, TAG = {}, {}, {}
    for c in C:
        ak0, um0 = sa(E + 'ASET_BELUM_TAGIH', c=c), sa(E + 'PDPT_MUKA', c=c)
        for t in T:
            n_ = NETC[(t, c)]; ak = n_ * v(E + 'HARI_BELUM_TAGIH', t, c=c) / DAYS[t]; tr = v(E + 'UM_KONTRAK_TERIMA', t, c=c)
            dk = min(um0 + tr, n_) if 'pengakuan dari uang muka tidak dibatasi pendapatan bulan itu' not in M else um0 + tr
            um0 = um0 + tr - dk
            TAG[(t, c)] = n_ - (ak - (ak0 if 'dasar tagihan mengurangkan saldo aset kontrak bukan kenaikannya' not in M else 0)) - (dk if 'dasar tagihan lupa mengurangkan pendapatan dari uang muka' not in M else 0)
            ak0 = ak; AKK[(t, c)], LMK[(t, c)] = ak, um0
            for nm, y in (('ASET_BELUM_TAGIH', ak), ('DIAKUI_DARI_MUKA', dk), ('PDPT_MUKA', um0), ('TAGIHAN', TAG[(t, c)]), ('IF_PDPT_NETO', n_),
                          ('IF_DASAR_PIUTANG', TAG[(t, c)]), ('IF_DASAR_PPN', TAG[(t, c)] + (tr if 'uang muka kontrak diterima tidak masuk dasar PPN' not in M else 0))): put(E + nm, f'c={c}', t, y)

    # ---------------- K-20: jam per orang-bulan; K-21: jam dibutuhkan; K-10: tenaga pengganti dan jam tersedia; K-22: dasar alokasi; K-11: alat
    JU, JO, JA, UTP, TSR, JT, JK, JH = {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            job = v(X + 'JAM_PER_SHIFT', t, p=p) * v(X + 'SHIFT_PER_BULAN', t, p=p); pg_ = v(X + 'PORSI_PENGGANTI', t, p=p)
            JU[(t, p, TTP)] = job * (1 - (pg_ if 'jam tenaga tetap tidak dikurangi porsi pengganti' not in M else 0)); JU[(t, p, GNT)] = job * pg_
            tb_ = 1 + v(E + 'ULANG_PCT', t, p=p) + v(E + 'QC_PCT', t, p=p) + v(E + 'TUNGGU_PCT', t, p=p)
            JO[(t, p)] = VK[(t, p)] * (JU[(t, p, TTP)] + JU[(t, p, GNT)]) * tb_
            JA[(t, p)] = VK[(t, p)] * sum(v(X + 'JAM_ALAT_PENEMPATAN', t, p=p, s=s) for s in SS) * (1 + v(E + 'ULANG_PCT', t, p=p))
            for nm, y in ((X + 'JAM_ORANG_BULAN', job), (X + 'JAM_TETAP_UNIT', JU[(t, p, TTP)]), (X + 'JAM_GANTI_UNIT', JU[(t, p, GNT)]), (E + 'JAM_ORANG_P', JO[(t, p)]), (E + 'JAM_ALAT_P', JA[(t, p)])): put(nm, f'p={p}', t, y)
        JB, UT_, UTG = {}, {}, {}
        for r in RR:
            jt = sum(VP[(t, p)] * JU[(t, p, r)] for p in P); jb = sum(VB[(t, p)] * JU[(t, p, r)] for p in P) if 'orang-bulan tanpa tagihan tidak ikut dikerjakan' not in M else F(0)
            if 'orang-bulan tanpa tagihan tidak ikut dikerjakan' in M: jb = sum(VB[(t, p)] * JU[(t, p, r)] for p in P)
            JB[r] = jt + jb; js = v(E + 'JAM_SHIFT', t, r=r); hh = HK[t] - v(E + 'HARI_ABSEN', t, r=r)
            org = v('L1.9.HC_DASAR', t, k='LANGSUNG') * v(E + 'PORSI_PERAN', t, r=r)
            hr_ = dv(JB[r], js * (hh if 'pengganti dihitung atas hari kalender bukan hari kerja' not in M else DAYS[t] - v(E + 'HARI_ABSEN', t, r=r))) if r == GNT else F(0)
            if r == GNT: put(X + 'HC_PENGGANTI', '', t, hr_)
            JT[(t, r)] = (org + hr_) * js * (hh if 'jam tersedia memakai hari kalender bukan hari kerja' not in M else DAYS[t] - v(E + 'HARI_ABSEN', t, r=r))
            JK[(t, r)] = JT[(t, r)] + v(X + 'JAM_LEMBUR_DIBAYAR', t, r=r); JH[(t, r)] = hr_ * js * hh
            UT_[r] = dv(JB[r], JT[(t, r)]); UTG[r] = dv(jt, JT[(t, r)])
            for nm, y in (('HC_PERAN', org), ('JAM_TERSEDIA', JT[(t, r)]), ('JAM_KAPASITAS', JK[(t, r)]), ('JAM_HARIAN', JH[(t, r)]), ('JAM_TERTAGIH', jt), ('JAM_BOCOR', jb), ('JAM_NONTAGIH', jb), ('JAM_DIBUTUHKAN', JB[r]),
                          ('UTIL_TOTAL', UT_[r]), ('UTIL_TAGIH', UTG[r]), ('JAM_BENCH', max(F(0), JK[(t, r)] - JB[r])), ('HC_BUTUH_R', dv(JB[r], js * hh))): put(E + nm, f'r={r}', t, y)
            put(X + 'JAM_LEMBUR_TAK_TAGIH', f'r={r}', t, v(X + 'JAM_LEMBUR_DIBAYAR', t, r=r) - v(X + 'JAM_LEMBUR_TERTAGIH', t, r=r)); put(X + 'RASIO_JAM_TAGIH', f'r={r}', t, dv(jt, JK[(t, r)]))
        UTP[t] = max((UT_ if 'faktor serap memakai utilisasi tertagih bukan utilisasi total' not in M else UTG).values())
        TSR[t] = min(F(1), dv(sum(JB.values()), sum((JK if 'porsi kapasitas terserap memakai jam tersedia tanpa lembur' not in M else JT)[(t, r)] for r in RR)))
        put(E + 'UTIL_PENENTU', '', t, UTP[t]); put(E + 'TERSERAP_PCT', '', t, TSR[t])
        for s in SS:
            ja = sum(VK[(t, p)] * v(X + 'JAM_ALAT_PENEMPATAN', t, p=p, s=s) for p in P)
            jat = v(E + 'UNIT_ALAT', t, s=s) * v(E + 'JAM_OPERASI_ALAT', t, s=s) * HK[t] * (1 - v(E + 'HENTI_ALAT_PCT', t, s=s))
            put(E + 'JAM_ALAT_TERSEDIA', f's={s}', t, jat); put(E + 'JAM_ALAT', f's={s}', t, ja); put(E + 'UTIL_ALAT', f's={s}', t, dv(ja, jat))

    # ---------------- K-27: rekrutmen; K-23: seragam; K-26: perjalanan (kosong)
    PK, INV, DN, SBK, BLN = {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            klr = v(X + 'KELUAR_ORANG', t, p=p); trm = klr + (v(X + 'PENAMBAHAN_ORANG', t, p=p) if 'tenaga baru diterima tanpa penambahan kontrak baru' not in M else 0)
            bro = dv(v(X + 'KANDIDAT_DIPROSES', t, p=p) * v(X + 'BIAYA_PER_KANDIDAT', t, p=p), trm)
            BLN[(t, p)] = (trm if 'biaya rekrutmen hanya atas pengganti tenaga keluar' not in M else klr) * bro
            su_ = dv(trm * v(X + 'SET_SERAGAM_ORANG', t, p=p), (VK if 'seragam per orang-bulan dibagi orang-bulan ditagih' not in M else VP)[(t, p)])
            for m in MM: PK[(t, p, m)] = VK[(t, p)] * su_ * (1 + (v(E + 'SELISIH_PAKAI', t, m=m) if 'pemakaian seragam tanpa selisih pakai' not in M else 0)); put(E + 'PAKAI', f'p={p}|m={m}', t, PK[(t, p, m)])
            DN[(t, p)] = VK[(t, p)] * v(E + 'DINAS_UNIT', t, p=p) * v(E + 'TARIF_DINAS', t, p=p) * IINF[t]; SBK[(t, p)] = VK[(t, p)] * v(E + 'SUBKON_UNIT', t, p=p) * IINF[t]
            for nm, y in ((X + 'DITERIMA_ORANG', trm), (X + 'BIAYA_REKRUT_ORANG', bro), (X + 'BIAYA_REKRUT', BLN[(t, p)]), (E + 'BIAYA_LAIN', BLN[(t, p)]), (X + 'SERAGAM_UNIT', su_), (E + 'BIAYA_DINAS', DN[(t, p)]),
                          (E + 'BIAYA_SUBKON', SBK[(t, p)]), (E + 'PDPT_TAGIH_DINAS', DN[(t, p)] * v(E + 'TAGIH_DINAS_PCT', t, p=p) * dv(VP[(t, p)], VK[(t, p)]))): put(nm, f'p={p}', t, y)
        put(E + 'UM_DINAS', '', t, sum(DN[(t, p)] for p in P) * v(E + 'HARI_UM_DINAS', t) / DAYS[t]); put(E + 'IF_PDPT_SAMPINGAN', '', t, sum(R[(E + 'PDPT_TAGIH_DINAS', f'p={p}')][t] for p in P))
    PM = {(t, m): sum(PK[(t, p, m)] for p in P) for t in T for m in MM}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            tgt = PM[(nxt(i) if 'target stok bahan memakai bulan berjalan' not in M else t, m)] * v(E + 'DIO_BAHAN', t, m=m) / DAYS[t]
            bu = max(F(0), PM[(t, m)] + tgt - su); hb = (v(E + 'HARGA_LOKAL', t, m=m) + v(E + 'HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t])
            brp = bu * hb; hr = dv(sv + brp, su + bu); prp = PM[(t, m)] * hr; su, sv = su + bu - PM[(t, m)], sv + brp - prp
            INV[(t, m)] = dict(brp=brp, hr=hr, prp=prp, saldo=sv, hb=hb)
            for nm, y in (('PAKAI_M', PM[(t, m)]), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_BAHAN', hb), ('BELI_RP', brp), ('HARGA_RATA', hr), ('PAKAI_RP', prp),
                          ('STOK_UNIT', su), ('SALDO_BAHAN', sv)): put(E + nm, f'm={m}', t, y)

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

    for t in T:   # memo lapis khusus, O.1
        put(X + 'UTANG_GAJI_BPJS', '', t, SD[t]['LANGSUNG']['ug'] + (SD[t]['LANGSUNG']['ub'] if 'utang gaji dan BPJS tenaga langsung tanpa utang BPJS' not in M else 0))
        for c in C: put(X + 'SELISIH_HARI_KAS', f'c={c}', t, v('L1.14.DSO', t, c=c) - v('L1.9.HARI_BAYAR_GAJI' if 'selisih hari kas memakai hari setor BPJS bukan hari bayar gaji' not in M else 'L1.9.HARI_BAYAR_BPJS', t))

    # ---------------- D, E. pengembangan, pool, faktor serap, upah langsung, beban pokok (K-28..K-37)
    CO, KAP = {}, {}; spg = sa(E + 'SALDO_PENGEMBANGAN')
    for t in T:
        I = IINF[t]; tl, sf, lg_ = (SD[t][k]['tot'] * PB for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK', 'LANGSUNG')); pk = v(E + 'PORSI_KAPITAL', t)
        kst = sf * pk if 'gaji staf penyelia tidak ikut dikapitalisasi' not in M else F(0); KAP[t] = tl * pk + kst; ms = v(E + 'MASA_AMORT_PENGEMBANGAN')
        smp = v(E + 'SISA_MASA_PENGEMBANGAN', T[0]) or (ms if 'saldo pembuka pengembangan diamortisasi walau sisa masa kosong' in M else F(0)); sp0 = sa(E + 'SALDO_PENGEMBANGAN')
        lep = min(sp0 - sum(R[(E + 'PENGEMBANGAN_AWAL_LEPAS', '')][u] for u in T if mi(u) < mi(t)), dv(sp0, smp))
        put(E + 'PENGEMBANGAN_AWAL_LEPAS', '', t, lep); put(E + 'PENGEMBANGAN_AWAL_SISA', '', t, sp0 - sum(R[(E + 'PENGEMBANGAN_AWAL_LEPAS', '')][u] for u in T if mi(u) <= mi(t)))
        put(E + 'KAPITAL_SDM_TL', '', t, tl * pk); put(E + 'KAPITAL_STAF', '', t, kst)
        am = sum(dv(KAP[u], ms) for u in T if 0 <= mi(t) - mi(u) < ms) + lep; spg += KAP[t] - am
        nil = [tl * (1 - (pk if 'kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung' not in M else 0)), sf - kst, peny_tuj(t, 'PABRIK') * PB,
               v(E + 'POOL_PEML_ALAT_DASAR', t) * I, v(E + 'POOL_KENDARAAN_DASAR', t) * I, v(E + 'POOL_LISENSI_DASAR', t) * I, v(E + 'POOL_UTIL_OPS_DASAR', t) * I * (1 + SKE[t]),
               v(E + 'POOL_ASURANSI_OPS_DASAR', t) * I, v(E + 'POOL_PELATIHAN_DASAR', t) * I, v(E + 'POOL_PEML_FASILITAS_DASAR', t) * I]
        bas = {'JO': {p: JO[(t, p)] for p in P}, 'JA': {p: JA[(t, p)] for p in P}, 'VO': {p: VK[(t, p)] for p in P}, 'LU': {p: v(E + 'LUAS_JASA', t, p=p) for p in P}}
        sjo, sja = sum(bas['JO'].values()), sum(bas['JA'].values())
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * sja * I; ug_ = v(E + 'POOL_UTIL_OPS_TARIF', t) * sja * I * (1 + SKE[t])
        kg = v(E + 'POOL_KENDARAAN_TARIF', t) * (sjo if 'tarif kendaraan dikali jam alat bukan jam orang' not in M else sja) * I
        ovg = {p: dv((pg + ug_) * JA[(t, p)], sja) + dv(kg * JO[(t, p)], sjo) for p in P}
        if 'bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang' in M: ovg = {p: dv(ug_ * JA[(t, p)], sja) + dv((kg + pg) * JO[(t, p)], sjo) for p in P}
        if 'bagian mengikuti kegiatan tidak masuk overhead per lini' in M: ovg = {p: F(0) for p in P}
        nl = list(nil)
        if 'bagian mengikuti kegiatan ikut nilai pool' in M: nl[3] += pg
        var = [nl[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [nl[i] - var[i] for i in range(10)]
        fs = min(F(1), UTP[t] / v(E + 'KAP_NORMAL', t)); ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser)
        ovh = dict(ovg)
        for i in range(10):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            if not sb: idle += var[i] + ser[i]
            for p in P: y = dv((var[i] + ser[i]) * b[p], sb); ovh[p] += y; put(E + 'ALOKASI', f'g={G[i]}|p={p}', t, y)
            for nm, y in (('POOL_NILAI', nl[i]), ('POOL_VAR', var[i]), ('POOL_TETAP', tet[i]), ('TETAP_DISERAP', ser[i])): put(E + nm, f'g={G[i]}', t, y)
        tsu = lg_ * (TSR[t] if 'upah langsung dibebankan seluruhnya ke lini tanpa porsi terserap' not in M else 1); bch = lg_ * (1 - TSR[t]); hp = {}
        for p in P:
            bb = {m: PK[(t, p, m)] * INV[(t, m)]['hr' if 'biaya bahan dinilai harga beli bulan itu bukan harga rata-rata' not in M else 'hb'] for m in MM}
            up = tsu * JO[(t, p)] / sjo; hp[p] = sum(bb.values()) + up + DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] + ovh[p]
            for m in MM: put(E + 'BIAYA_BAHAN', f'p={p}|m={m}', t, bb[m])
            net = sum(PN[(t, p, c)] for c in C); hn = dv(net, VP[(t, p)]); uu = dv(up, VP[(t, p)]); bu_ = dv(hp[p], VP[(t, p)])
            for nm, y in ((E + 'UPAH_PRODUK', up), (E + 'OVH_GERAK', ovg[p]), (E + 'OVH_PRODUK', ovh[p]), (E + 'HPP', hp[p]), (E + 'BIAYA_LAYANAN', hp[p]), (E + 'HARGA_NETO', hn), (E + 'BIAYA_UNIT', bu_), (E + 'UPAH_UNIT', uu),
                          (E + 'MARGIN_UNIT', hn - bu_), (E + 'MARKUP_TENAGA', dv(hn - uu, uu)), (X + 'BILLING_RATE', hn), (X + 'BIAYA_ORANG_BULAN', bu_), (X + 'UPAH_ORANG_BULAN', uu), (X + 'MARGIN_ORANG_BULAN', hn - bu_),
                          (X + 'MARKUP_AKTUAL', dv(hn - uu, uu))): put(nm, f'p={p}', t, y)
        tunai = sum(nil[3:]) + pg + kg + ug_
        CO[t] = dict(tunai=tunai + sum(DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] for p in P), spg=spg, am=am)
        hpp_tot = sum(hp.values()) + idle + bch + (am if 'amortisasi pengembangan tidak masuk beban pokok' not in M else 0)
        for nm, y in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_PEML_ALAT', nil[3] + pg), ('POOL_KENDARAAN', nil[4] + kg), ('POOL_LISENSI', nil[5]),
                      ('POOL_UTIL_OPS', nil[6] + ug_), ('POOL_ASURANSI_OPS', nil[7]), ('POOL_PELATIHAN', nil[8]), ('POOL_PEML_FASILITAS', nil[9]), ('POOL_PEML_ALAT_GERAK', pg),
                      ('POOL_KENDARAAN_GERAK', kg), ('POOL_UTIL_OPS_GERAK', ug_), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', pg + kg + ug_), ('FAKTOR_SERAP', fs), ('IDLE', idle),
                      ('TERSERAP_UPAH', tsu), ('BENCH', bch), ('VARIANS', F(0)), ('KAPITAL_PENGEMBANGAN', KAP[t]), ('AMORT_PENGEMBANGAN', am), ('SALDO_PENGEMBANGAN', spg),
                      ('IF_HPP', hpp_tot)): put(E + nm, '', t, y)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sum(sa(E + 'ASET_BELUM_TAGIH', c=c) for c in C) + sa(E + 'UM_DINAS') + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(E + 'PDPT_MUKA', c=c) for c in C))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        dgs = R[(E + 'IF_PDPT_SAMPINGAN', '')][t]; pend = sum(NETC[(t, c)] for c in C) + dgs
        hpp = R[(E + 'IF_HPP', '')][t]
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(R[(E + 'IF_VOL_JUAL', f'c={c}')][t] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) for c in C)
        piut = {c: R[(E + 'IF_DASAR_PIUTANG', f'c={c}')][t] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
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
        ppnk = (sum(R[(E + 'IF_DASAR_PPN', f'c={c}')][t] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + dgs) * TPPN
        beli = sum(INV[(t, m)]['brp'] for m in MM)
        ovt = CO[t]['tunai']
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex + (KAP[t] if 'kapitalisasi pengembangan masuk dasar PPN masukan' in M else 0)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(INV[(t, m)]['saldo'] for m in MM)
        aol = sum(AKK[(t, c)] for c in C) + R[(E + 'UM_DINAS', '')][t]; lol = sum(LMK[(t, c)] for c in C) + (SD[t]['LANGSUNG']['ug'] if 'utang gaji tenaga langsung dicatat dua kali lewat engine' in M else 0)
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
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv); put('L1.12.KAS_SEBELUM_REVOLVER', '', t, pre)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF_BELI', beli), ('IF_SALDO_PERSEDIAAN', pers), ('IF_ASET_OPS_LAIN', aol), ('IF_LIAB_OPS_LAIN', lol), ('IF_PL_LAIN', F(0)),
                       ('IF_OVH_TUNAI', ovt), ('IF_BEBAN_JUAL_ENGINE', bje)):
            put(E + nmx, '', t, y)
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
        'K8_DINAS': [(E + 'BIAYA_DINAS', 1)], 'K8_SUBKON': [(E + 'BIAYA_SUBKON', 1)], 'K8_LAIN': [(E + 'BIAYA_LAIN', 1)], 'K8_HPP': [(E + 'BIAYA_BAHAN', 1)], 'KAPITALISASI_BIAYA': [(E + 'KAPITAL_PENGEMBANGAN', -1)], 'IDLE': [(E + 'IDLE', 1)], 'K8_BENCH': [(E + 'BENCH', 1)], 'VARIANS': [(E + 'VARIANS', 1)],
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
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1), 'JUAL_KHUSUS': (E + 'BEBAN_JUAL_LAIN', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'K8_PERS_HABIS': (E + 'SALDO_BAHAN', 1), 'K8_ASET_KONTRAK': (E + 'ASET_BELUM_TAGIH', 1), 'K8_LIAB_MUKA': (E + 'PDPT_MUKA', -1), 'K8_UM_DINAS': (E + 'UM_DINAS', 1),
               'K18_ASET_PENGEMBANGAN': (E + 'SALDO_PENGEMBANGAN', 1),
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
    for r in csv.DictReader(open('/tmp/s7/f/OPS-52/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-52/tb_akhir.csv', encoding='utf-8'))}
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
