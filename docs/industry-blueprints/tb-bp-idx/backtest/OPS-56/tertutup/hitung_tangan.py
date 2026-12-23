"""Hitung tangan OPS-56 (E5, pusat belanja dan menara kantor: sewa m²-bulan) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran mesin
/tmp/s7/f/OPS-56 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum mengikuti OPS-55/tertutup/hitung_tangan.py (registry L1, L2-IF, L2-E5 identik);
lapis khusus dan volume engine ditulis dari bagian B-E dan O kebijakan. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-56/'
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
TT, C, QQ, MM, JJ, G = (ANG[(x, 'E5')] for x in 'tcqmjg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
RTL, KTR = TT; QSC, QUT, QTO, QPK, QAT = QQ; BPR, = MM; LST, AIR = JJ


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


# basis alokasi pool menurut urutan tabel K-29: JO jam orang, JA jam alat, VO satuan waktu terjual, LU luas tersedia
BASIS_POOL = ['JO', 'JO', 'JA', 'JA', 'VO', 'JA', 'LU', 'LU', 'VO', 'JA']
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS56.'
E = 'L2.E5.'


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

    # ---------------- K-20..K-22: luas, permintaan, disewa
    KP, JU, S = {}, {}, {}
    w = lambda n, t, x, c: v(X + n, t, t=x, c=c)
    for t in T:
        for x in TT:
            ut = v(X + 'NLA', t, t=x) - v(X + 'M2_TIDAK_DISEWA', t, t=x); hj = DAYS[t] - v(E + 'HARI_TUTUP', t, t=x)
            kap = ut * hj * dv(F(1), hj); luas = ut * v(E + 'LUAS_UNIT', t, t=x); minta = {}
            for c in C:
                tun = w('M2_BARU', t, x, c) * v(X + 'HARI_TERLAMBAT', t, c=c) / DAYS[t]
                kos = (w('M2_HABIS', t, x, c) - w('M2_DIPERPANJANG', t, x, c)) * v(X + 'HARI_KOSONG', t, c=c) / DAYS[t]
                pr = w('M2_DIMINTA', t, x, c) - (tun if 'luas tertunda tidak dikurangkan' not in M else 0) - (kos if 'luas kosong tidak dikurangkan' not in M else 0)
                minta[c] = pr * (1 + SKV[t]); ix = f't={x}|c={c}'
                put(X + 'M2_TUNDA', ix, t, tun); put(X + 'M2_KOSONG', ix, t, kos); put(X + 'M2_PERMINTAAN', ix, t, pr)
            sm = sum(minta.values()); fk = min(F(1), dv(kap, sm)) if 'disewa tidak dibatasi kapasitas' not in M else F(1)
            for c in C:
                JU[(t, x, c)] = minta[c] * fk; ix = f't={x}|c={c}'
                put(E + 'PERMINTAAN_BP', ix, t, minta[c]); put(E + 'TERJUAL', ix, t, minta[c] * fk); put(E + 'TAGIH', ix, t, minta[c] * fk)
                put(E + 'DITOLAK', ix, t, minta[c] * (1 - fk)); put(X + 'M2_DITOLAK', ix, t, minta[c] * (1 - fk))
            S[(t, x)] = sm * fk; KP[(t, x)] = (kap, luas)
            for nm, y in ((E + 'UNIT_TERSEDIA', ut), (E + 'HARI_JUAL', hj), (E + 'KAP_BULAN', kap), (E + 'LUAS_T', luas), (E + 'OKUPANSI', dv(sm * fk, kap)),
                          (X + 'OKUPANSI_MODEL', dv(sm * fk, kap)), (X + 'PUTARAN_BULAN', dv(F(1), hj)), (E + 'VOL_OUTPUT_T', sm * fk), (E + 'TOLAK_PCT', 1 - fk)):
                put(nm, f't={x}', t, y)
        for c in C:
            put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(JU[(t, x, c)] for x in TT))
            put(X + 'RETENSI', f'c={c}', t, dv(sum(w('M2_DIPERPANJANG', t, x, c) for x in TT), sum(w('M2_HABIS', t, x, c) for x in TT)))

    # ---------------- K-10..K-17: sewa garis lurus, layanan, selisih, insentif
    PK, PN, VL, VQ, PL, SE, SLS, IB, IA, SLG, SIN = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            for c in C:
                ix = f't={x}|c={c}'; pb = w('PORSI_BARU', t, x, c); lm = w('TARIF_LAMA', t, x, c)
                brl = lm * (1 - pb) + (w('TARIF_BARU', t, x, c) if 'luas baru memakai tarif lama' not in M else lm) * pb
                ms = v(X + 'MASA_SEWA', t, c=c); se = brl * (ms - (v(X + 'BULAN_BEBAS', t, c=c) if 'sewa diakui tanpa meratakan bulan bebas' not in M else 0)) / ms
                tg = brl * (1 - (w('PORSI_BEBAS_BERJALAN', t, x, c) if 'tarif tagih tanpa bebas sewa berjalan' not in M else 0)); SE[(t, x, c)] = se
                kot = JU[(t, x, c)] * se * (1 + SKH[t]); dis = kot * w('DISKON_SEWA', t, x, c); kl = (kot - dis) * v(E + 'KLAIM_PCT', t, t=x, c=c)
                PK[(t, x, c)] = (kot, dis, kl); PN[(t, x, c)] = kot - dis - kl; SLS[(t, x, c)] = JU[(t, x, c)] * (se - tg) * (1 + SKH[t])
                tor = max(F(0), v(X + 'OMZET_M2', t, c=c) * v(X + 'PERSEN_OMZET', t, c=c) - (se if 'bagi hasil omzet tanpa dikurangi sewa' not in M else 0))
                for nm, y in ((X + 'TARIF_BERLAKU', brl), (X + 'SEWA_EFEKTIF', se), (X + 'TARIF_TAGIH', tg), (X + 'TARIF_SELISIH_SEWA', se - tg), (X + 'TOR_PER_M2', tor),
                              (E + 'PDPT_KOTOR', kot), (E + 'DISKON', dis), (E + 'KLAIM', kl), (E + 'PDPT_NETO', kot - dis - kl)): put(nm, ix, t, y)
        ai = dv(v(X + 'ATRIUM_TERJUAL', t), S[(t, RTL)]); put(X + 'ATRIUM_INTENSITAS', '', t, ai); put(X + 'ATRIUM_OKUPANSI', '', t, v(X + 'ATRIUM_TERJUAL', t) / DAYS[t])
        INT = {(QSC, x): v(X + 'PORSI_SC', t, t=x) for x in TT}; INT.update({(QUT, x): v(X + 'PEMAKAIAN_LISTRIK', t, t=x) for x in TT})
        INT.update({(QTO, RTL): v(X + 'PORSI_TOR', t), (QTO, KTR): F(0), (QAT, RTL): ai, (QAT, KTR): F(0)}); INT.update({(QPK, x): v(X + 'KENDARAAN_M2', t, t=x) for x in TT})
        for c in C:
            put(X + 'TOR_TARIF', f'c={c}', t, R[(X + 'TOR_PER_M2', f't={RTL}|c={c}')][t])
            TLY = {QSC: v(X + 'TARIF_SC', t, c=c), QUT: v(X + 'TARIF_PEMULIHAN', t, c=c), QTO: R[(X + 'TOR_TARIF', f'c={c}')][t], QPK: v(X + 'TARIF_PARKIR', t, c=c), QAT: v(X + 'TARIF_ATRIUM', t, c=c)}
            for q in QQ:
                VL[(t, q, c)] = sum(JU[(t, x, c)] * INT[(q, x)] for x in TT); PL[(t, q, c)] = VL[(t, q, c)] * TLY[q] * (1 + SKH[t])
                put(E + 'VOL_LAYANAN', f'q={q}|c={c}', t, VL[(t, q, c)]); put(E + 'PDPT_LAYANAN', f'q={q}|c={c}', t, PL[(t, q, c)])
        for q in QQ: VQ[(t, q)] = sum(VL[(t, q, c)] for c in C); put(E + 'VOL_LAYANAN_Q', f'q={q}', t, VQ[(t, q)])
    def cicil(D_, ms_, t, c): return sum(dv(D_[(tb, c)], v(X + ms_, tb, c=c)) for tb in T if 0 <= mi(t) - mi(tb) < v(X + ms_, tb, c=c))
    for c in C:
        sg, si = sa(E + 'SALDO_SEWA_GL', c=c), sa(E + 'SALDO_INSENTIF', c=c)
        for t in T:
            IB[(t, c)] = v(X + 'FITOUT_PER_M2', t, c=c) * sum(w('M2_BARU', t, x, c) for x in TT); IA[(t, c)] = cicil(IB, 'MASA_SEWA', t, c)
            sl_ = sum(SLS[(t, x, c)] for x in TT); sg += sl_; si += IB[(t, c)] - IA[(t, c)]; SLS[(t, c)] = sl_; SLG[(t, c)] = sg; SIN[(t, c)] = si
            for nm, y in ((X + 'INSENTIF_BARU', IB[(t, c)]), (E + 'INSENTIF_AMORT', IA[(t, c)]), (E + 'SALDO_INSENTIF', si), (E + 'SELISIH_SEWA', sl_), (E + 'SALDO_SEWA_GL', sg)): put(nm, f'c={c}', t, y)
    NETC = {(t, c): sum(PN[(t, x, c)] for x in TT) + sum(PL[(t, q, c)] for q in QQ) - (IA[(t, c)] if 'amortisasi insentif tidak mengurangi pendapatan' not in M else 0) for t in T for c in C}

    # ---------------- K-13, K-18, K-19, K-19a: komisi agen, sewa di muka, uang jaminan, aset kontrak
    TMK, DTR, DKB, DPT, KAG, PROP = {}, {}, {}, {}, {}, {}
    sp_ = sa(E + 'SALDO_PROPERTI')
    for t in T:
        sp_ += v(X + 'PEROLEHAN_PROPERTI', t); PROP[t] = sp_; put(E + 'SALDO_PROPERTI', '', t, sp_); put(X + 'NILAI_PROPERTI', '', t, sp_)
        for c in C:
            TMK[(t, c)] = v(X + 'PORSI_MUKA', t, c=c) * sum((PK[(t, x, c)][0] if 'sewa di muka dihitung sesudah potongan' not in M else PN[(t, x, c)]) for x in TT)
            DTR[(t, c)] = v(X + 'DEPOSIT_BULAN', t, c=c) * sum(w('M2_BARU', t, x, c) * (SE[(t, x, c)] if 'jaminan baru dari tarif acuan' not in M else w('TARIF_ACUAN', t, x, c)) for x in TT)
            dk = v(X + 'DEPOSIT_BULAN', t, c=c) * sum((w('M2_HABIS', t, x, c) - (w('M2_DIPERPANJANG', t, x, c) if 'jaminan perpanjangan ikut dikembalikan' not in M else 0)) * SE[(t, x, c)] for x in TT)
            DPT[(t, c)] = dk * v(X + 'POTONG_PCT', t, c=c); DKB[(t, c)] = dk - DPT[(t, c)]
            KAG[(t, c)] = v(X + 'KOMISI_PCT', t, c=c) * (v(X + 'MASA_SEWA', t, c=c) if 'komisi agen atas satu bulan sewa' not in M else 1) * sum(w('M2_BARU', t, x, c) * SE[(t, x, c)] for x in TT)
            for nm, y in (('MUKA_SEWA', TMK[(t, c)]), ('DEPOSIT_MASUK', DTR[(t, c)]), ('DEPOSIT_KELUAR', dk), ('DEPOSIT_DIKEMBALIKAN', DKB[(t, c)]), ('DEPOSIT_DIPOTONG', DPT[(t, c)]), ('KOMISI_AGEN', KAG[(t, c)])):
                put(X + nm, f'c={c}', t, y)
    DM, SM, SDP, AKK = {}, {}, {}, {}
    for c in C:
        sm, sd = sa(E + 'SALDO_MUKA', c=c), sa(E + 'SALDO_DEPOSIT', c=c)
        for t in T:
            dm = cicil(TMK, 'BULAN_MUKA', t, c); sm += TMK[(t, c)] - dm; sd += DTR[(t, c)] - DKB[(t, c)] - DPT[(t, c)]
            ak = (sum(PN[(t, x, c)] for x in TT) if 'aset kontrak termasuk layanan' not in M else NETC[(t, c)]) * v(E + 'HARI_BELUM_TAGIH', t, c=c) / DAYS[t]
            DM[(t, c)], SM[(t, c)], SDP[(t, c)], AKK[(t, c)] = dm, sm, sd, ak
            dsr = NETC[(t, c)] - dm - SLS[(t, c)]
            tag = dsr + (SLS[(t, c)] if 'dasar tagihan memuat selisih sewa garis lurus' in M else 0)
            ppnb = dsr + (TMK[(t, c)] if 'PPN tidak terutang saat sewa di muka diterima' not in M else 0)
            for nm, y in (('PDPT_NETO_KANAL', NETC[(t, c)]), ('IF_PDPT_NETO', NETC[(t, c)]), ('DIAKUI_MUKA', dm), ('SALDO_MUKA', sm), ('SALDO_DEPOSIT', sd),
                          ('PDPT_DEPOSIT', DPT[(t, c)]), ('ASET_KONTRAK', ak), ('IF_DASAR_PIUTANG', tag), ('IF_DASAR_PPN', ppnb)):
                put(E + nm, f'c={c}', t, y)

    # ---------------- K-23..K-28: jam orang, jam alat, bahan, energi
    JO, JA, PKT, PKQ, INV, EN, EQ = {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            jok = v(E + 'JAM_ORANG_UNIT', t, t=x)
            JO[(t, x)] = S[(t, x)] * jok; JA[(t, x)] = S[(t, x)] * v(E + 'JAM_ALAT_UNIT', t, t=x)
            put(E + 'JAM_ORANG_T', f't={x}', t, JO[(t, x)]); put(E + 'JAM_MESIN_T', f't={x}', t, JA[(t, x)])
            for m in MM: PKT[(t, x, m)] = S[(t, x)] * v(X + 'PERAWATAN_PER_M2', t, t=x)
        for q in QQ:
            for m in MM: PKQ[(t, q, m)] = VQ[(t, q)] * v(E + 'RESEP_LAYANAN', t, q=q, m=m)
        put(E + 'HC_BUTUH', '', t, sum(JO[(t, x)] for x in TT) / (v(E + 'JAM_ORANG_HARI', t) * HK[t]))
    PM = {(t, m): sum(PKT[(t, x, m)] for x in TT) + sum(PKQ[(t, q, m)] for q in QQ) for t in T for m in MM}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            pn = PM[(nxt(i), m)] if 'target stok bahan memakai bulan berjalan' not in M else PM[(t, m)]
            tgt = pn * v(E + 'DIO_BAHAN', t, m=m) / DAYS[t]
            bu = max(F(0), PM[(t, m)] + tgt - su)
            hb = (v(X + 'HARGA_PERAWATAN', t) + v(E + 'HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t])
            brp = bu * hb; hr = dv(sv + brp, su + bu)
            prp = PM[(t, m)] * hr; su, sv = su + bu - PM[(t, m)], sv + brp - prp
            INV[(t, m)] = dict(brp=brp, hr=hr, prp=prp, saldo=sv)
            for nm, y in (('PAKAI_M', PM[(t, m)]), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_BAHAN', hb), ('BELI_RP', brp), ('HARGA_RATA', hr),
                          ('PAKAI_RP', prp), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)):
                put(E + nm, f'm={m}', t, y)
    for t in T:
        I = IINF[t]
        HE = {LST: v(X + 'HARGA_PEMASOK_LISTRIK', t), AIR: v(X + 'HARGA_AIR', t)}
        for x in TT:
            en = sum(S[(t, x)] * v(X + {LST: 'PEMAKAIAN_LISTRIK', AIR: 'PEMAKAIAN_AIR'}[j], t, t=x) * HE[j] for j in JJ)
            EN[(t, x)] = en * (I if 'energi langsung tanpa indeks inflasi' not in M else 1) * (1 + SKE[t]); put(E + 'ENERGI_T', f't={x}', t, EN[(t, x)])
        for q in QQ:
            eq = sum(VQ[(t, q)] * v(E + 'ENERGI_UNIT_Q', t, q=q, j=j) * HE[j] for j in JJ)
            EQ[(t, q)] = eq * I * (1 + SKE[t]); put(E + 'ENERGI_Q', f'q={q}', t, EQ[(t, q)])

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
        jam_h = sum(JO[(t, x)] for x in TT if (txt(E + 'BASIS_UPAH', t, t=x) or ATR.get((x, E + 'BASIS_UPAH'))) == 'JAM' or 'upah harian untuk semua tipe' in M)
        tkbm = (sum(VQ[(t, q)] * v(E + 'TARIF_BORONG_Q', t, q=q) for q in QQ) if 'upah juru parkir terlupa' not in M else F(0)) + sum(S[(t, x)] * v(E + 'TARIF_BORONG', t, t=x) for x in TT if ATR.get((x, E + 'BASIS_UPAH')) == 'BORONG')
        fu = (IUPAH[t] if 'upah harian tanpa indeks upah' not in M else 1) * (1 + SKU[t])
        uvar = (jam_h * v('L1.9.TARIF_JAM_HARIAN', t) + tkbm) * fu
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

    # ---------------- E. pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
    CO = {}
    for t in T:
        I = IINF[t]
        sja, svo, sjo, slu = (sum(z) for z in ([JA[(t, x)] for x in TT], [S[(t, x)] for x in TT], [JO[(t, x)] for x in TT], [KP[(t, x)][1] for x in TT]))
        bas = {'JO': {x: JO[(t, x)] for x in TT}, 'JA': {x: JA[(t, x)] for x in TT}, 'VO': {x: S[(t, x)] for x in TT}, 'LU': {x: KP[(t, x)][1] for x in TT}}
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_tuj(t, 'PABRIK') * PB, v(X + 'LISTRIK_GEDUNG', t) * I * (1 + SKE[t]),
               v(X + 'AIR_GEDUNG', t) * I, v(X + 'PERAWATAN_ME', t) * I, v(X + 'PERAWATAN_BANGUNAN', t) * I, v(X + 'KEBERSIHAN_KEAMANAN', t) * I,
               v(E + 'POOL_MUTU_DASAR', t) * I, v(X + 'ASURANSI_GEDUNG', t) * I]
        lg = v(E + 'POOL_LISTRIK_TARIF', t) * sja * I * (1 + SKE[t])
        ag = v(E + 'POOL_AIR_TARIF', t) * (svo if 'tarif air memakai jam alat' not in M else sja) * I
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * sja * I
        ovg = {x: dv((lg + pg) * JA[(t, x)], sja) + dv(ag * S[(t, x)], svo) for x in TT}
        if 'bagian mengikuti kegiatan tidak masuk overhead per tipe' in M: ovg = {x: F(0) for x in TT}
        nl = list(nil)
        if 'bagian listrik mengikuti kegiatan ikut nilai pool' in M: nl[3] += lg
        var = [nl[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [nl[i] - var[i] for i in range(10)]
        ok = dv(svo, sum(KP[(t, x)][0] for x in TT))
        fs = min(F(1), ok / (v(E + 'OKUPANSI_NORMAL', t) if 'faktor serap tanpa okupansi normal' not in M else 1))
        ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser)
        ovh = {x: ovg[x] for x in TT}; ovv = {x: ovg[x] for x in TT}
        for i in range(10):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            if not sb: idle += var[i] + ser[i]
            for x in TT: ovh[x] += dv((var[i] + ser[i]) * b[x], sb); ovv[x] += dv(var[i] * b[x], sb); put(E + 'ALOKASI', f'g={G[i]}|t={x}', t, dv((var[i] + ser[i]) * b[x], sb))
            for nm, y in (('POOL_NILAI', nl[i]), ('POOL_VAR', var[i]), ('POOL_TETAP', tet[i]), ('TETAP_DISERAP', ser[i])): put(E + nm, f'g={G[i]}', t, y)
        hpt = {}; ut_, uvt = {}, {}
        for x in TT:
            por = JO[(t, x)] / sjo if 'upah langsung dibagi menurut jam alat' not in M else JA[(t, x)] / sja
            ut_[x] = SD[t]['LANGSUNG']['tot'] * PB * por
            hbh = {m: INV[(t, m)]['hr'] if 'biaya bahan zona dinilai harga beli bulan itu' not in M else v(X + 'HARGA_PERAWATAN', t) * (1 + SKB[t]) for m in MM}
            bb = sum(PKT[(t, x, m)] * hbh[m] for m in MM)
            hpt[x] = bb + ut_[x] + EN[(t, x)] + ovh[x]
            for m in MM: put(E + 'BIAYA_BAHAN_T', f't={x}|m={m}', t, PKT[(t, x, m)] * hbh[m])
            net = sum(PN[(t, x, c)] for c in C); tn = dv(net, S[(t, x)])
            for nm, y in (('UPAH_T', ut_[x]), ('OVH_GERAK', ovg[x]), ('OVH_T', ovh[x]), ('OVH_VAR_T', ovv[x]), ('HPP_T', hpt[x]), ('TARIF_NETO', tn),
                          ('REVPAR', dv(net, KP[(t, x)][0])), ('BIAYA_TERJUAL', dv(hpt[x], S[(t, x)])), ('BIAYA_TERSEDIA', dv(hpt[x], KP[(t, x)][0])),
                          ('MARGIN_T', tn - dv(hpt[x], S[(t, x)]))):
                put(E + nm, f't={x}', t, y)
        hpq = {q: sum(PKQ[(t, q, m)] * INV[(t, m)]['hr'] for m in MM) + EQ[(t, q)] for q in QQ}
        for q in QQ:
            put(E + 'HPP_Q', f'q={q}', t, hpq[q])
            for m in MM: put(E + 'BIAYA_BAHAN_Q', f'q={q}|m={m}', t, PKQ[(t, q, m)] * INV[(t, m)]['hr'])
        tunai = sum(nil[3:]) + lg + ag + pg
        CO[t] = dict(tunai=tunai)
        hpp_tot = sum(hpt.values()) + sum(hpq.values()) + (idle if 'beban kapasitas menganggur tidak masuk beban pokok' not in M else 0)
        for nm, y in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_LISTRIK_POKOK', nil[3]), ('POOL_AIR_POKOK', nil[4]),
                      ('POOL_PEML_ALAT_POKOK', nil[5]), ('POOL_PEML_BANG', nil[6]), ('POOL_KEBERSIHAN', nil[7]), ('POOL_MUTU', nil[8]), ('POOL_ASURANSI', nil[9]),
                      ('POOL_LISTRIK_GERAK', lg), ('POOL_AIR_GERAK', ag), ('POOL_PEML_ALAT_GERAK', pg), ('POOL_LISTRIK', nil[3] + lg), ('POOL_AIR', nil[4] + ag),
                      ('POOL_PEML_ALAT', nil[5] + pg), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', lg + ag + pg), ('OKUPANSI_TOTAL', ok), ('FAKTOR_SERAP', fs),
                      ('IDLE', idle), ('VARIANS', F(0)), ('IF_HPP', hpp_tot)):
            put(E + nm, '', t, y)
        # pos memo lapis khusus (bagian O)
        nla = sum(R[(E + 'UNIT_TERSEDIA', f't={x}')][t] for x in TT); tn_ = sum(NETC[(t, c)] for c in C); pq = {q: sum(PL[(t, q, c)] for c in C) for q in QQ}
        bog = nil[3] + lg + nil[4] + ag + nil[5] + pg + nil[6] + nil[7] + sum(EN[(t, x)] for x in TT) + sum(PKT[(t, x, m)] * INV[(t, m)]['hr'] for x in TT for m in MM); noi = tn_ - bog
        put(E + 'IF_HPP_VAR', '', t, sum(INV[(t, m)]['prp'] for m in MM) + R[(E + 'UPAH_VARIABEL', '')][t] + sum(EN[(t, x)] for x in TT) + sum(EQ[(t, q)] for q in QQ) + sum(var) + lg + ag + pg)
        for x in TT: put(X + 'PEMAKAIAN_LISTRIK_BIAYA', f't={x}', t, v(X + 'PEMAKAIAN_LISTRIK', t, t=x))
        for c in C: put(X + 'MASA_INSENTIF_SEWA', f'c={c}', t, v(X + 'MASA_SEWA', t, c=c))
        for nm, y in (('BIAYA_OPS_GEDUNG', bog), ('OPX_M2', dv(bog, nla)), ('RASIO_PEMULIHAN', dv(pq[QSC] + pq[QUT], bog)), ('NOI_BULAN', noi), ('IMPLIED_CAP', dv(noi * 12, PROP[t])),
                      ('NOI_M2', dv(noi, nla)), ('PDPT_M2_TERISI', dv(tn_, svo)), ('PDPT_PENDUKUNG_M2', dv(pq[QPK] + pq[QAT], nla)), ('PENYUSUTAN_PROPERTI', nil[2]),
                      ('F_SEWA', sum(PN[(t, x, c)] for x in TT for c in C)), ('F_SC', pq[QSC]), ('F_UTILITAS', pq[QUT]), ('F_TOR', pq[QTO]), ('F_PARKIR', pq[QPK] + pq[QAT]), ('F_BEBAN_GEDUNG', bog),
                      ('F_PROPERTI', PROP[t] + sum(SIN[(t, c)] for c in C)), ('F_JAMINAN', sum(SDP[(t, c)] for c in C)), ('F_MUKA', sum(SM[(t, c)] for c in C))):
            put(X + nm, '', t, y)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sum(sa(E + 'ASET_KONTRAK', c=c) + sa(E + 'SALDO_SEWA_GL', c=c) + (sa(E + 'SALDO_INSENTIF', c=c) if 'insentif sewa tidak masuk aset modal kerja' not in M else 0) for c in C) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(E + 'SALDO_MUKA', c=c) + sa(E + 'SALDO_DEPOSIT', c=c) for c in C))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pend = sum(NETC[(t, c)] for c in C)
        hpp = R[(E + 'IF_HPP', '')][t]
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(R[(E + 'IF_VOL_JUAL', f'c={c}')][t] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = sum(KAG[(t, c)] for c in C); cp = v(X + 'PEROLEHAN_PROPERTI', t)
        piut = {c: R[(E + 'IF_DASAR_PIUTANG', f'c={c}')][t] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        potong = sum(DPT[(t, c)] for c in C) if 'jaminan dipotong tidak masuk pendapatan lain' not in M else F(0)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + potong
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(R[(E + 'IF_DASAR_PPN', f'c={c}')][t] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(INV[(t, m)]['brp'] for m in MM)
        ovt = CO[t]['tunai'] + sum(EN[(t, x)] for x in TT) + sum(EQ[(t, q)] for q in QQ)
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex + (cp if 'perolehan properti tanpa PPN masukan' not in M else 0)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(INV[(t, m)]['saldo'] for m in MM)
        aol = sum(AKK[(t, c)] + SLG[(t, c)] + (SIN[(t, c)] if 'insentif sewa tidak masuk aset modal kerja' not in M else 0) for c in C); lol = sum(SM[(t, c)] + SDP[(t, c)] for c in C)
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + lol + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - cp
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + PROP[t] + sum(LS[(t, l)]['rou'] for l in L_) + ptg
        liabx = mkl + sum(pinj.values()) + sum(LS[(t, l)]['liab'] for l in L_)
        ek = sa('L1.13.MODAL') + v('L1.13.SETOR_MODAL', t) + sl + aoci
        for nmx, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain),
                       ('EBIT', ebit), ('PENY_TOTAL', peny), ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb),
                       ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl), ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx),
                       ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                       ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nmx, '', t, y)
        for nmx, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain),
                       ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)),
                       ('PPH_FINAL', F(0)), ('SALDO_PPH_FINAL', F(0)), ('MODAL', sa('L1.13.MODAL') + v('L1.13.SETOR_MODAL', t)), ('AKUM_OCI', aoci), ('SALDO_LABA', sl)):
            put('L1.13.' + nmx, '', t, y)
        put(X + 'F_PIUTANG', '', t, sum(piut.values()))
        for c in C:
            put('L1.14.PIUTANG', f'c={c}', t, piut[c]); put('L1.14.CKPN_SALDO', f'c={c}', t, ckpn[c])
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv); put('L1.12.KAS_SEBELUM_REVOLVER', '', t, pre)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF_BELI', beli), ('IF_SALDO_PERSEDIAAN', pers), ('IF_ASET_OPS_LAIN', aol), ('IF_LIAB_OPS_LAIN', lol), ('IF_PL_LAIN', potong),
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
        'PENJUALAN': [(E + 'PDPT_KOTOR', -1)], 'K5_PDPT_LAYANAN': [(E + 'PDPT_LAYANAN', -1)], 'POTONGAN': [(E + 'DISKON', 1), (E + 'INSENTIF_AMORT', 1)], 'KLAIM': [(E + 'KLAIM', 1)],
        'ENERGI': [(E + 'ENERGI_T', 1), (E + 'ENERGI_Q', 1)], 'K5_OPS_LISTRIK': [(E + 'POOL_LISTRIK', 1)], 'K5_OPS_AIR': [(E + 'POOL_AIR', 1)],
        'K5_OPS_PEML_ALAT': [(E + 'POOL_PEML_ALAT', 1)], 'K5_OPS_PEML_BANG': [(E + 'POOL_PEML_BANG', 1)], 'K5_OPS_KEBERSIHAN': [(E + 'POOL_KEBERSIHAN', 1)],
        'K5_OPS_MUTU': [(E + 'POOL_MUTU', 1)], 'K5_OPS_ASURANSI': [(E + 'POOL_ASURANSI', 1)], 'IDLE': [(E + 'IDLE', 1)], 'HPP': [(E + 'BIAYA_BAHAN_T', 1), (E + 'BIAYA_BAHAN_Q', 1)], 'VARIANS': [(E + 'VARIANS', 1)],
        'KOMISI': [('L1.8.KOMISI', 1)], 'PROMOSI': [('L1.8.PROMOSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)], 'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)],
        'JUAL_KHUSUS': [(X + 'KOMISI_AGEN', 1)], 'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],
    }
    for g in GA: LR['GA_' + g] = [('L1.10.' + g, 1)]
    INPUT_LR = {'IMBALAN': ('L1.9.IMBALAN_KERJA', 1), 'LAIN_LAIN': ('L1.15.LAIN_LAIN', -1), 'PDPT_BUNGA': ('L1.15.PDPT_BUNGA', -1),
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'PERS_BAHAN': (E + 'SALDO_BAHAN', 1), 'K5_ASET_KONTRAK': (E + 'ASET_KONTRAK', 1), 'K5_JAMINAN': (E + 'SALDO_DEPOSIT', -1), 'K5_INSENTIF_TANGGUH': (E + 'SALDO_INSENTIF', 1), 'K5_ASET_SEWA_GL': (E + 'SALDO_SEWA_GL', 1), 'K5_PROP_INV': (E + 'SALDO_PROPERTI', 1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C) - tot(E + 'SALDO_MUKA', t)
        out[('LAIN_LAIN', t)] -= cum(E + 'PDPT_DEPOSIT', t)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-56/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-56/tb_akhir.csv', encoding='utf-8'))}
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
