"""Hitung tangan OPS-70 (E1 ritel sendiri + E12 marketplace) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap
keluaran mesin /tmp/s7/f/OPS-70 (dibuat mandor). Mesin hitung TIDAK dijalankan. Bagian lapis umum disalin (isi berkas, bukan dibaca ulang)
dari OPS-55/tertutup/hitung_tangan.py karena registry L1 identik; bagian engine ditulis dari bagian B-E kebijakan.
hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-70/'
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
C = ANG[('c', 'L1')]
P, C1, R1, S1, V1, G1 = (ANG[(x, 'E1')] for x in 'pcrsvg')
C2, M2, G2 = (ANG[(x, 'E12')] for x in 'cmg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
DAFTAR = {r['id'] for r in csv.DictReader(open(D + 'DAFTAR-INPUT.csv', encoding='utf-8'))}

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


# basis alokasi pool: JO jam orang/layanan, JA jam alat/sistem, VO unit terjual, LU luas
BASIS1 = ['JO', 'JO', 'JA', 'JA', 'JA', 'JA', 'LU', 'LU', 'VO', 'LU']      # tabel K-231
BASIS12 = ['JO', 'JO', 'LU', 'VO', 'JO', 'VO', 'JA', 'VO', 'LU']           # tabel K-32
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS70.'
E1 = 'L2.E1.'
E2 = 'L2.E12.'


def i1(nm, t='*', **ix):   # isian ritel: baris lapis khusus bila ada, selain itu baris engine
    return v(X + nm + '_E1' if X + nm + '_E1' in DAFTAR else E1 + nm, t, **ix)
def i2(nm, t='*', **ix):
    return v(X + nm + '_E12' if X + nm + '_E12' in DAFTAR else E2 + nm, t, **ix)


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
    P1, P2 = i1('PORSI_BERSAMA'), i2('PORSI_BERSAMA')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ================ RITEL (E1): K-201..K-206
    VJ, PN1, VP, VC, UR, URL = {}, {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for c in C1:
                vj = i1('VOL_PESAN', t, p=p, c=c) * i1('PEMENUHAN', t, p=p, c=c) * (1 + SKV[t])
                kot = vj * i1('HARGA', t, p=p, c=c) * (1 + SKH[t]); dis = kot * i1('DISKON_PCT', t, p=p, c=c)
                pro = (kot - (dis if 'promo ritel dari pendapatan kotor' not in M else 0)) * i1('PROMO_PCT', t, p=p, c=c)
                ret = (kot - dis - pro) * i1('RETUR_PCT', t, p=p, c=c); VJ[(t, p, c)] = vj; PN1[(t, p, c)] = kot - dis - pro - ret
                for nm, y in (('VOL_JUAL_BP', vj), ('PDPT_KOTOR', kot), ('DISKON', dis), ('PROMO', pro), ('RETUR', ret), ('PDPT_NETO', PN1[(t, p, c)])):
                    put(E1 + nm, f'p={p}|c={c}', t, y)
            VP[(t, p)] = sum(VJ[(t, p, c)] for c in C1)
            UR[(t, p)] = sum(VJ[(t, p, c)] * i1('RETUR_PCT', t, p=p, c=c) for c in C1); URL[(t, p)] = UR[(t, p)] * i1('LAYAK_PCT', t, p=p)
            gar = sum(PN1[(t, p, c)] for c in C1) * i1('GARANSI_PCT', t, p=p)
            for nm, y in (('VOL_JUAL_P', VP[(t, p)]), ('UNIT_RETUR', UR[(t, p)]), ('UNIT_RETUR_LAYAK', URL[(t, p)]), ('BEBAN_GARANSI', gar)): put(E1 + nm, f'p={p}', t, y)
        for q in V1:
            put(E1 + 'PDPT_JASA', f'v={q}', t, i1('VOL_JASA', t, v=q) * i1('TARIF_JASA', t, v=q) * (1 + SKH[t]))
            put(E1 + 'HPP_JASA', f'v={q}', t, i1('VOL_JASA', t, v=q) * i1('BIAYA_JASA_UNIT', t, v=q) * (IINF[t] if 'beban jasa pendukung tanpa indeks inflasi' not in M else 1))
        # K-206, K-207: saluran dan pengiriman
        for c in C1:
            u = sum(VJ[(t, p, c)] for p in P); VC[(t, c)] = u; n = sum(PN1[(t, p, c)] for p in P); ps = i1('PORSI_SENDIRI', t, c=c)
            titik = dv(u, i1('UKURAN_DROP', t, c=c))
            a1, a2 = dv(titik * ps, i1('DROP_TRIP', t, c=c)), dv(u * ps, i1('KAP_MUAT', t, c=c))
            trip = max(a1, a2) if 'trip memakai hitungan yang lebih kecil' not in M else min(a1, a2)
            km = trip * i1('KM_TRIP', t, c=c)
            bbm = km * i1('LITER_KM', t, c=c) * i1('HARGA_BBM', t) * IINF[t] * (1 + SKE[t]); prw = km * i1('PERAWATAN_KM', t, c=c) * IINF[t]
            tol = trip * i1('TOL_TRIP', t, c=c); ang = u * (1 - ps) * i1('TARIF_ANGKUT', t, c=c)
            if 'jasa angkut atas seluruh unit' in M: ang = u * i1('TARIF_ANGKUT', t, c=c)
            for nm, y in (('UNIT_KANAL', u), ('DROP', titik), ('TRIP', trip), ('KM', km), ('BIAYA_BBM', bbm), ('BIAYA_PERAWATAN', prw), ('BIAYA_TOL', tol),
                          ('BIAYA_ANGKUT', ang), ('BIAYA_KIRIM', bbm + prw + tol + ang), ('BIAYA_SALURAN', n * i1('KOMISI_SALURAN_PCT', t, c=c)),
                          ('IF_PDPT_NETO', n), ('IF_DASAR_PIUTANG', n * (1 - i1('PORSI_INTERNAL', t, c=c))), ('IF_VOL_JUAL', u)):
                put(E1 + nm, f'c={c}', t, y)

    # K-214..K-222: pembelian dan persediaan
    BU, SD1, KP = {}, {}, {}
    for p in P:
        su, sr = sa(E1 + 'STOK_UNIT', p=p), sa(E1 + 'SALDO_DAGANG', p=p)
        for i, t in enumerate(T):
            us, uh = su * i1('SUSUT_PCT', t, p=p), su * i1('HAPUS_PCT', t, p=p)
            nx = nxt(i) if 'target stok ritel memakai penjualan bulan itu' not in M else t
            tgt = VP[(nx, p)] * (i1('LEAD_TIME', t, p=p) + i1('SIKLUS_PESAN', t, p=p) + i1('PENGAMAN', t, p=p)) / DAYS[t]
            keb = max(F(0), VP[(t, p)] - (URL[(t, p)] if 'kebutuhan beli lupa retur layak' not in M else 0) + uh + us + tgt - su)
            st_ = i1('SELISIH_TERIMA_PCT', t, p=p); ft = (1 - st_) * (1 - i1('SUSUT_PROSES_PCT', t, p=p)); bu = keb / ft; BU[(t, p)] = bu
            bea = 1 + (i1('BEA_PCT', t, p=p) if 'harga impor lupa bea masuk' not in M else 0)
            hb = (i1('HARGA_LOKAL', t, p=p) + i1('HARGA_USD', t, p=p) * v('L1.1.KURS', t) * bea) * (1 + SKB[t]) + i1('ONGKOS_MASUK', t, p=p) + i1('BIAYA_MASUK_UNIT', t, p=p)
            bp = i1('BIAYA_PROSES_UNIT', t, p=p); prs = bu * bp; brp = bu * hb
            rab = brp * sum(i1('PORSI_PRINSIPAL', t, p=p, r=r) * i1('RABAT_BELI_PCT', t, r=r) for r in R1)
            kt = bu * st_ * hb; pp = su * i1('PP_UNIT', t, p=p)
            hu = dv(sr + brp + prs - kt - rab - pp, su + bu * ft)
            hpb = (VP[(t, p)] - (UR[(t, p)] if 'beban pokok ritel tidak dikurangi unit retur' not in M else 0)) * hu
            rus = (UR[(t, p)] - URL[(t, p)]) * hu; srp, afk = us * hu, uh * hu
            sr = sr + brp + prs - kt - rab - pp - hpb - rus - srp - afk; su = su + bu * ft - VP[(t, p)] + URL[(t, p)] - us - uh
            ins = VP[(t, p)] * i1('INSENTIF_UNIT', t, p=p); kb = rus * i1('KLAIM_RUSAK_PCT', t, p=p)
            pny = sr * i1('USANG_PCT', t, p=p) * i1('NRV_POTONG_PCT', t, p=p)
            SD1[(t, p)] = dict(brp=brp, prs=prs, hpb=hpb, rus=rus, srp=srp, afk=afk, ins=ins, kb=kb, saldo=sr, su=su, pny=pny)
            KP[(t, p)] = (kt + kb + ins + pp, brp)
            for nm, y in (('UNIT_SUSUT', us), ('UNIT_HAPUS', uh), ('STOK_TARGET', tgt), ('KEBUTUHAN', keb), ('BELI_UNIT', bu), ('TERIMA_LAYAK', bu * ft), ('HARGA_BELI', hb + bp),
                          ('BELI_RP', brp), ('RABAT_BELI_RP', rab), ('KLAIM_TERIMA_RP', kt), ('PP_RP', pp), ('HPP_UNIT', hu), ('HPP_BARANG', hpb), ('RUSAK_RETUR', rus),
                          ('SUSUT_RP', srp), ('AFKIR', afk), ('SALDO_DAGANG', sr), ('STOK_UNIT', su), ('INSENTIF_RP', ins), ('KLAIM_BARANG', kb), ('PENYISIHAN_SALDO', pny)):
                put(E1 + nm, f'p={p}', t, y)
    KT, UM1, PPR, SPB, BNG, PNB = {}, {}, {}, {}, {}, {}
    pnl = sum(sa(E1 + 'PENYISIHAN_SALDO', p=p) for p in P); spb = sa(E1 + 'SALDO_PEMBIAYAAN')
    for t in T:
        for r in R1:
            po = {p: i1('PORSI_PRINSIPAL', t, p=p, r=r) for p in P}
            kl = sum(KP[(t, p)][0] * po[p] for p in P) + sum(KP[(t, p)][1] * po[p] for p in P) * i1('RABAT_BELI_PCT', t, r=r); tl = kl * i1('TOLAK_PCT', t, r=r)
            KT[(t, r)] = tl; PPR[(t, r)] = (kl - tl) * i1('HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]; UM1[(t, r)] = i1('UM_PRINSIPAL', t, r=r)
            for nm, y in (('KLAIM_TERHITUNG', kl), ('KLAIM_DITOLAK', tl), ('PIUTANG_PRINSIPAL', PPR[(t, r)]), ('UM_PRINSIPAL', UM1[(t, r)])): put(E1 + nm, f'r={r}', t, y)
        pn = sum(SD1[(t, p)]['pny'] for p in P); PNB[t] = pn - pnl; pnl = pn
        sb = sum(SD1[(t, p)]['saldo'] * i1('PORSI_DIBIAYAI', t, p=p) for p in P)
        BNG[t] = (spb if 'bunga pembiayaan dari saldo bulan itu' not in M else sb) * i1('BUNGA_STOK_PCT', t) / 12
        spb = SPB[t] = sb
        for nm, y in (('PENYISIHAN_BEBAN', PNB[t]), ('SALDO_PEMBIAYAAN', spb), ('BUNGA_PEMBIAYAAN', BNG[t])): put(E1 + nm, '', t, y)

    # K-210..K-213: kapasitas dan jam
    JM1, JO1, UT1, UV1 = {}, {}, {}, {}
    for t in T:
        jms, jos, us_ = {}, {}, {}
        ua = {(p, s): (BU[(t, p)] * i1('BOBOT_MASUK', t, s=s) + VP[(t, p)] * i1('BOBOT_KELUAR', t, s=s) + UR[(t, p)] * i1('BOBOT_RETUR', t, s=s)) for p in P for s in S1}
        for p in P:
            JM1[(t, p)] = sum(ua[(p, s)] * i1('JAM_MESIN_UNIT', t, p=p, s=s) for s in S1); JO1[(t, p)] = sum(ua[(p, s)] * i1('JAM_ORANG_UNIT', t, p=p, s=s) for s in S1)
            put(E1 + 'JAM_MESIN_P', f'p={p}', t, JM1[(t, p)]); put(E1 + 'JAM_ORANG_P', f'p={p}', t, JO1[(t, p)])
            for s in S1: put(E1 + 'UNIT_AKTIVITAS', f'p={p}|s={s}', t, ua[(p, s)])
        for s in S1:
            jt = (HK[t] if 'jam lini memakai hari kalender' not in M else DAYS[t]) * i1('SHIFT', t, s=s) * i1('JAM_SHIFT', t, s=s) * i1('LINI', t, s=s) * (1 - i1('HENTI_PCT', t, s=s))
            kap = jt * i1('KAP_JAM', t, s=s); hc = i1('ORANG_PER_LINI', t, s=s) * i1('LINI', t, s=s) * i1('SHIFT', t, s=s); jot = hc * i1('JAM_SHIFT', t, s=s) * HK[t]
            jms[s] = sum(ua[(p, s)] * i1('JAM_MESIN_UNIT', t, p=p, s=s) for p in P); jos[s] = sum(ua[(p, s)] * i1('JAM_ORANG_UNIT', t, p=p, s=s) for p in P); us_[s] = sum(ua[(p, s)] for p in P)
            ut = max(dv(jms[s], jt), dv(us_[s], kap), dv(jos[s], jot)); UT1[(t, s)] = ut
            for nm, y in (('JAM_TERSEDIA', jt), ('KAP_BULAN', kap), ('JAM_MESIN', jms[s]), ('JAM_ORANG', jos[s]), ('JAM_ORANG_TERSEDIA', jot), ('UTILISASI', ut), ('HC_AKTIVITAS', hc)):
                put(E1 + nm, f's={s}', t, y)
        bas = {s: ATR.get((s, E1 + 'BASIS_UPAH')) for s in S1}
        fu = (IUPAH[t] if 'upah ritel tanpa indeks upah' not in M else 1) * (1 + SKU[t])
        UV1[t] = (sum(jos[s] for s in S1 if bas[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', t) + sum(us_[s] * i1('TARIF_BORONG', t, s=s) for s in S1 if bas[s] == 'BORONG')) * fu
        put(E1 + 'UPAH_VARIABEL', '', t, UV1[t])
        ur = dv(sum(SD1[(t, p)]['su'] * i1('RUANG_UNIT', t, p=p) for p in P), i1('KAP_RUANG', t)); put(E1 + 'UTIL_RUANG', '', t, ur)
        up = max(UT1[(t, s)] for s in S1); put(E1 + 'UTIL_PENENTU', '', t, up); UT1[(t, 'acuan')] = max(up, ur)

    # ================ MARKETPLACE (E12): K-10..K-16
    G, NET2, LAY, KN, PRM = {}, {}, {}, {}, {}
    U2, RF, SAL = {}, {}, {}
    ag = {c: txt(X + 'PERAN_E12', c=c) == 'AGEN' for c in C2}; mer = {c: txt(X + 'PELANGGAN_KONTRAK_E12', c=c) == 'MERCHANT' for c in C2}
    for c in C2:
        s_ = {q: sa(E2 + q, c=c) for q in ('LIAB_POIN', 'UTANG_PUNGUTAN', 'PIUT_REFUND', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'KAS_DIBATASI_E')}
        for i, t in enumerate(T):
            z = {}; H_ = DAYS[t]; f = lambda nm: i2(nm, t, c=c)
            u = f('VOL_JUAL') * (1 + SKV[t]); g = u * f('HARGA') * (1 + SKH[t]); U2[(t, c)] = u; G[(t, c)] = g
            a_g, p_g = (g, F(0)) if ag[c] else (F(0), g)
            kom = a_g * f('TAKE_RATE'); ins = a_g * f('INSENTIF_PCT'); lay = u * f('LAYANAN_UNIT') if ag[c] else F(0); LAY[(t, c)] = lay
            rf = g * f('REFUND_PCT'); rfa, rfp = (rf, F(0)) if ag[c] else (F(0), rf); RF[(t, c)] = rf
            kbt = rfa * f('TAKE_RATE') * f('PORSI_KOMISI_BALIK'); kn = kom + ins - kbt; KN[(t, c)] = kn
            pd_ = g * f('PROMO_PCT'); pt = g * f('POIN_PCT'); im = g * f('INSENTIF_MITRA_PCT'); pgn = pd_ + pt
            ptb_, ph = s_['LIAB_POIN'] * f('TEBUS_POIN_PCT'), s_['LIAB_POIN'] * f('HANGUS_POIN_PCT'); s_['LIAB_POIN'] += pt - ptb_ - ph
            elig = im if mer[c] else pgn
            if 'voucher pembeli mengurangi pendapatan di kanal merchant' in M and mer[c]: elig = im + pgn
            seb = kom + ins + lay + p_g + ph - (kbt if 'komisi batal tidak mengurangi pendapatan' not in M else 0) - rfp
            pgr = min(elig, max(F(0), seb)); bpr = pgn + im - pgr; NET2[(t, c)] = seb - pgr; PRM[(t, c)] = (pgr, bpr)
            # K-20..K-27a
            pk = f('PORSI_KREDIT'); nt_ = g - rf + lay; tk = nt_ * pk; tun = (g + lay) * (1 - pk)
            tt, kot_, rb = a_g * (1 - pk), kn * (1 - pk), rfa * (1 - pk)
            prf = rb * f('HARI_REFUND') / H_; rk = s_['PIUT_REFUND'] + rb - prf; s_['PIUT_REFUND'] = prf
            tgt = (tt - (kot_ if 'target dana titipan tidak dikurangi komisi' not in M else 0)) * f('HARI_TITIP') / H_
            set_ = max(F(0), s_['DANA_TITIPAN'] + tt - rk - kot_ - tgt); s_['DANA_TITIPAN'] += tt - set_ - rk - kot_
            bk = (a_g - rfa - kn) * pk; sk = max(F(0), s_['UTANG_PEMASOK'] + bk - bk * f('HARI_UTANG_PEMASOK') / H_); s_['UTANG_PEMASOK'] += bk - sk
            s_['KAS_DIBATASI_E'] += f('PORSI_PENAMPUNG') * (tt - set_ - (rb if 'kas dibatasi tidak dikurangi refund dibayar' not in M else 0) - kot_)
            pu = g * f('PUNGUTAN_PCT'); sp_ = max(F(0), s_['UTANG_PUNGUTAN'] + pu - pu * f('HARI_SETOR_PUNGUTAN') / H_); s_['UTANG_PUNGUTAN'] += pu - sp_
            nb = nxt(i) if 'saldo iklan dari penjualan bulan itu' not in M else t
            def tunai(z): return F(0) if ag[c] else i2('VOL_JUAL', z, c=c) * (1 + SKV[z]) * i2('HARGA', z, c=c) * (1 + SKH[z]) * (1 - (i2('PORSI_KREDIT', z, c=c) if 'saldo iklan memuat bagian yang dijual kredit' not in M else 0))   # K-26 langkah 1
            um = tunai(nb) * f('HARI_MUKA') / H_
            dmp = g * f('DOMPET_PCT') * f('HARI_DOMPET') / H_
            # K-28..K-29c
            upk = F(0) if ag[c] else u * (1 - f('REFUND_PCT'))
            if 'biaya penayangan atas seluruh tayang terjual' in M and not ag[c]: upk = u
            tur = sum(i2('BIAYA_UNIT', t, c=c, m=m) for m in M2) * upk * IINF[t] * (1 + SKB[t]); p3 = u * f('PIHAK3_UNIT') * IINF[t]
            byr = tun * f('KARTU_PCT'); kmp = g * f('KOMP_PCT'); sls = a_g * f('SELISIH_PCT'); frd = g * f('FRAUD_PCT')
            fp = 1 + v('L1.13.TARIF_PPN') * v('L1.13.PORSI_PPN_MASUKAN')
            if 'utang biaya langsung tanpa PPN' in M: fp = 1
            utb = (tur + p3) * fp * f('HARI_UTANG_BIAYA') / H_
            pi = f('PORSI_INTERNAL')
            dpp = ((kn + lay) if ag[c] else nt_) * ((1 - pi) if 'dasar PPN iklan tanpa eliminasi internal' not in M else 1)
            if 'SIM6' in M: dpp -= pgr * (1 - pi)      # simulasi butir 6 (BUKAN kebijakan)
            # K-20, K-90 (revisi 10): PPN di dalam tagihan kredit; dasar piutang setara sebelum PPN
            pkp = v('L1.13.PORSI_KENA_PPN', t, c=c) * v('L1.13.TARIF_PPN', t); q_ = dpp * pk * pkp
            if 'PPN piutang tanpa porsi kredit' in M: q_ = dpp * pkp
            if 'PPN piutang dari nilai tagihan penuh' in M: q_ = tk * pkp
            put(E2 + 'PPN_PIUTANG', f'c={c}', t, q_)
            put(E2 + 'IF_DASAR_PIUTANG', f'c={c}', t, (tk * (1 - pi) + (q_ if 'piutang tanpa PPN di dalam tagihan kredit' not in M else 0)) / (1 + pkp))
            SAL[(t, c)] = dict(pr=prf, dt=s_['DANA_TITIPAN'], up=s_['UTANG_PEMASOK'], ub=utb, um=um, pg=s_['UTANG_PUNGUTAN'], po=s_['LIAB_POIN'], dm=dmp, kd=s_['KAS_DIBATASI_E'],
                               lang=tur + p3 + byr + kmp + sls + frd, dbm=tur + p3, pi=pi, nt=nt_, tk=tk)
            for nm, y in (('VOL_JUAL_BP', u), ('GTV', g), ('GTV_A', a_g), ('GTV_P', p_g), ('KOMISI', kom), ('INSENTIF', ins), ('LAYANAN', lay), ('PAKET', p_g), ('REFUND_GTV', rf),
                          ('KOMISI_BATAL', kbt), ('REFUND_PRINS', rfp), ('PROMO_DASAR', pd_), ('POIN_TERBIT', pt), ('INSENTIF_MITRA', im), ('POIN_TEBUS', ptb_), ('PDPT_POIN', ph),
                          ('LIAB_POIN', s_['LIAB_POIN']), ('PDPT_SEBELUM_PROMO', seb), ('PENGURANG_PROMO', pgr), ('BEBAN_PROMO', bpr), ('PDPT_NETO', seb - pgr), ('KOMISI_NETO', kn),
                          ('NILAI_TAGIH', nt_), ('TAGIH_KREDIT', tk), ('PENERIMAAN', tun), ('TERIMA_T', tt), ('KOMISI_T', kot_), ('REFUND_BAYAR', rb), ('PIUT_REFUND', prf),
                          ('REFUND_KONFIRM', rk), ('SETOR_T', set_), ('DANA_TITIPAN', s_['DANA_TITIPAN']), ('BARU_K', bk), ('SETOR_K', sk), ('UTANG_PEMASOK', s_['UTANG_PEMASOK']),
                          ('KAS_DIBATASI_E', s_['KAS_DIBATASI_E']), ('UTANG_PUNGUTAN', s_['UTANG_PUNGUTAN']), ('UM_PELANGGAN', um), ('GTV_P_TUNAI', tunai(t)), ('LIAB_DOMPET', dmp), ('UNIT_PAKAI', upk),
                          ('BIAYA_TUR', tur), ('BIAYA_PIHAK3', p3), ('BIAYA_PEMBAYARAN', byr), ('BIAYA_KOMPENSASI', kmp), ('BIAYA_SELISIH', sls), ('KERUGIAN_FRAUD', frd),
                          ('UTANG_BIAYA', utb), ('IF_DASAR_PPN', dpp), ('IF_PDPT_NETO', seb - pgr), ('IF_VOL_JUAL', u)):
                put(E2 + nm, f'c={c}', t, y)
    JP2 = {(t, c): U2[(t, c)] * i2('JAM_LAYANAN_UNIT', t, c=c) for t in T for c in C2}
    UV2 = {}
    for t in T:
        jko = i2('JAM_KERJA_ORANG', t) * HK[t]; UV2[t] = i2('HC_HARIAN', t) * jko * v('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKU[t])
        put(E2 + 'UPAH_VARIABEL', '', t, UV2[t])
        for c in C2: put(E2 + 'JAM_PROSES', f'c={c}', t, JP2[(t, c)])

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
        uvar = UV1[t] + UV2[t]          # K-52: upah harian kedua engine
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

    # ================ pool, faktor serap, alokasi, beban pokok per engine
    def alok(t, OB, nil, varp, basis, B, fs, gerak):
        """nil: nilai pool bagian dasar; gerak: bagian mengikuti kegiatan per objek. Mengembalikan overhead per objek dan beban menganggur."""
        var = [nil[i] * varp[i] for i in range(len(nil))]; tet = [nil[i] - var[i] for i in range(len(nil))]; ser = [y * fs for y in tet]
        idle = sum(tet) - sum(ser); ovh = dict(gerak)
        for i in range(len(nil)):
            b = B[basis[i]]; s = sum(b.values())
            if not s: idle += var[i] + ser[i]
            for o in OB: ovh[o] += dv((var[i] + ser[i]) * b[o], s)
        return ovh, idle, var, tet
    CO = {}
    for t in T:
        I = IINF[t]; sdl = SD[t]['LANGSUNG']['tot']; stl, sst, spy = SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], peny_tuj(t, 'PABRIK')
        # ritel
        B = {'JO': {p: JO1[(t, p)] for p in P}, 'JA': {p: JM1[(t, p)] for p in P}, 'VO': {p: VP[(t, p)] for p in P}, 'LU': {p: i1('LUAS_PRODUK', t, p=p) for p in P}}
        sj = sum(B['JA'].values()); d = lambda nm: i1('POOL_' + nm + '_DASAR', t) * I
        nil = [stl * P1, sst * P1, spy * P1, d('LISTRIK') * (1 + SKE[t]), d('AIR'), d('PEML_ALAT'), d('PEML_BANG'), d('KEAMANAN'), d('MUTU'), d('ASURANSI_STOK')]
        gr = [i1('POOL_LISTRIK_TARIF', t) * sj * I * (1 + SKE[t]), i1('POOL_AIR_TARIF', t) * sj * I, i1('POOL_PEML_ALAT_TARIF', t) * sj * I]
        ger = {p: dv(sum(gr) * JM1[(t, p)], sj) for p in P}
        nl = list(nil)
        if 'listrik mengikuti kegiatan ikut nilai pool ritel' in M: nl[3] += gr[0]
        fs = min(F(1), UT1[(t, 'acuan')] / (i1('KAP_NORMAL', t) if 'faktor serap ritel tanpa utilisasi normal' not in M else 1))
        ov, idl, var, tet = alok(t, P, nl, [i1('POOL_VAR_PCT', t, g=g) for g in G1], BASIS1, B, fs, ger)
        tun1 = sum(nil[3:]) + sum(gr); sjo = sum(B['JO'].values()); bl = {}
        for p in P:
            up = sdl * P1 * JO1[(t, p)] / sjo; bl[p] = up + ov[p]
            for nm, y in (('UPAH_PRODUK', up), ('OVH_GERAK', ger[p]), ('OVH_PRODUK', ov[p]), ('BIAYA_LAYAN', bl[p])): put(E1 + nm, f'p={p}', t, y)
        q = {k_: sum(SD1[(t, p)][k_] for p in P) for k_ in ('brp', 'prs', 'hpb', 'rus', 'srp', 'afk', 'ins', 'kb', 'saldo', 'pny')}
        hj_ = sum(R[(E1 + 'HPP_JASA', f'v={x}')][t] for x in V1); pj_ = sum(R[(E1 + 'PDPT_JASA', f'v={x}')][t] for x in V1)
        hpp1 = q['hpb'] + sum(bl.values()) + idl + q['rus'] + q['srp'] + q['afk'] + PNB[t] + sum(KT[(t, r)] for r in R1) - q['ins'] - q['kb'] + hj_
        bjl = sum(i1('BEBAN_JUAL_LAIN', t, c=c) for c in C1)
        bj1 = sum(R[(E1 + 'BIAYA_KIRIM', f'c={c}')][t] + R[(E1 + 'BIAYA_SALURAN', f'c={c}')][t] for c in C1) + bjl + sum(R[(E1 + 'BEBAN_GARANSI', f'p={p}')][t] for p in P)
        for nm, y in (('POOL_LISTRIK_POKOK', nil[3]), ('POOL_LISTRIK_GERAK', gr[0]), ('POOL_AIR_GERAK', gr[1]), ('POOL_PEML_ALAT_GERAK', gr[2]), ('POOL_LISTRIK', nil[3] + gr[0]),
                      ('POOL_AIR', nil[4] + gr[1]), ('POOL_PEML_ALAT', nil[5] + gr[2]), ('POOL_PEML_BANG', nil[6]), ('POOL_KEAMANAN', nil[7]), ('POOL_MUTU', nil[8]),
                      ('POOL_ASURANSI_STOK', nil[9]), ('POOL_TUNAI', tun1), ('FAKTOR_SERAP', fs), ('IDLE', idl), ('IF_HPP', hpp1), ('IF_BEBAN_JUAL_ENGINE', bj1)):
            put(E1 + nm, '', t, y)
        # marketplace
        B = {'JO': {c: JP2[(t, c)] for c in C2}, 'JA': {c: U2[(t, c)] * i2('JAM_SISTEM_UNIT', t, c=c) for c in C2}, 'VO': {c: U2[(t, c)] for c in C2}, 'LU': {c: i2('LUAS_KANAL', t, c=c) for c in C2}}
        sjp, svo = sum(B['JO'].values()), sum(B['VO'].values()); d = lambda nm: i2('POOL_' + nm + '_DASAR', t) * I
        nil = [stl * P2, sst * P2, spy * P2, d('SISTEM'), d('PUSAT_LAYANAN'), d('GATEWAY'), d('PLATFORM'), d('JAMINAN'), d('RUANG')]
        gs, gp = i2('POOL_SISTEM_TARIF', t) * svo * I, i2('POOL_PUSAT_LAYANAN_TARIF', t) * (sjp if 'tarif pusat layanan dikali pesanan' not in M else svo) * I
        ger = {c: dv(gs * U2[(t, c)], svo) + dv(gp * JP2[(t, c)], sjp) for c in C2}
        jts = (v('L1.9.HC_DASAR', t, k='LANGSUNG') + v('L1.9.HC_KHUSUS', t, k='LANGSUNG')) * (P2 if 'jam layanan tersedia tanpa porsi bersama' not in M else 1) + i2('HC_HARIAN', t)
        jts *= i2('JAM_KERJA_ORANG', t) * HK[t]; ut = dv(sjp, jts); fs = min(F(1), ut / i2('KAP_NORMAL', t))
        ov, idl2, var, tet = alok(t, C2, nil, [i2('POOL_VAR_PCT', t, g=g) for g in G2], BASIS12, B, fs, ger)
        tun2 = sum(nil[3:]) + gs + gp; blg = {}
        for c in C2:
            up = sdl * P2 * JP2[(t, c)] / sjp; blg[c] = SAL[(t, c)]['lang'] + up + ov[c]
            for nm, y in (('UPAH_KANAL', up), ('OVH_GERAK', ger[c]), ('OVH_KANAL', ov[c]), ('BIAYA_LANGSUNG', blg[c]), ('LABA_KOTOR_KANAL', NET2[(t, c)] - blg[c])): put(E2 + nm, f'c={c}', t, y)
        hpp2 = sum(blg.values()) + idl2; int_ = sum(NET2[(t, c)] * SAL[(t, c)]['pi'] for c in C2)
        bjl2 = sum(i2('BEBAN_JUAL_LAIN', t, c=c) for c in C2); bpr = sum(PRM[(t, c)][1] for c in C2)
        for nm, y in (('JAM_TERSEDIA', jts), ('UTIL_LAYANAN', ut), ('POOL_SISTEM', nil[3] + gs), ('POOL_SISTEM_GERAK', gs), ('POOL_PUSAT_LAYANAN', nil[4] + gp), ('POOL_PUSAT_LAYANAN_GERAK', gp),
                      ('POOL_GATEWAY', nil[5]), ('POOL_PLATFORM', nil[6]), ('POOL_JAMINAN', nil[7]), ('POOL_RUANG', nil[8]), ('POOL_TUNAI', tun2), ('FAKTOR_SERAP', fs), ('IDLE', idl2),
                      ('IF_HPP', hpp2), ('IF_PDPT_INTERNAL', int_), ('KAS_DIBATASI_TOTAL', sum(SAL[(t, c)]['kd'] for c in C2))):
            put(E2 + nm, '', t, y)
        # K-243: jumlah kedua engine
        CO[t] = dict(tunai=tun1 + tun2, hpp=hpp1 + hpp2 - (int_ if 'penjualan internal tidak dieliminasi dari beban pokok' not in M else 0),
                     pend=sum(PN1[(t, p, c)] for p in P for c in C1) + pj_ + sum(NET2[(t, c)] for c in C2) - (int_ if 'penjualan internal tidak dieliminasi dari pendapatan' not in M else 0),
                     sam=pj_, intr=int_, bje=bj1 + bjl2 + bpr, bjk=bj1 + bjl2 + (bpr if 'beban promo dianggap ber-PPN dan berutang' in M else 0), beli=q['brp'] + q['prs'],
                     dbm=sum(SAL[(t, c)]['dbm'] for c in C2), pers=q['saldo'] - q['pny'], aol=sum(PPR[(t, r)] + UM1[(t, r)] for r in R1) + sum(SAL[(t, c)]['pr'] for c in C2),
                     lol=SPB[t] + sum(SAL[(t, c)][x] for c in C2 for x in ('dt', 'up', 'ub', 'um', 'pg', 'po', 'dm')), kd=sum(SAL[(t, c)]['kd'] for c in C2))
    NETC = {(t, c): (sum(PN1[(t, p, c)] for p in P) if c in C1 else F(0)) + (NET2[(t, c)] if c in C2 else F(0)) for t in T for c in C}
    def eks(nm, c, t): return R.get((E1 + nm, f'c={c}'), {}).get(t, F(0)) + R.get((E2 + nm, f'c={c}'), {}).get(t, F(0))
    for t in T:      # dasar PPN ritel = dasar piutang ritel
        for c in C1: put(E1 + 'IF_DASAR_PPN', f'c={c}', t, R[(E1 + 'IF_DASAR_PIUTANG', f'c={c}')][t])

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E1 + 'SALDO_DAGANG', p=p) - sa(E1 + 'PENYISIHAN_SALDO', p=p) for p in P)
            + sum(sa(E1 + 'PIUTANG_PRINSIPAL', r=r) + sa(E1 + 'UM_PRINSIPAL', r=r) for r in R1) + sum(sa(E2 + 'PIUT_REFUND', c=c) for c in C2)
            + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    LO = ('DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA', 'UM_PELANGGAN', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET')
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI')
            + sa(E1 + 'SALDO_PEMBIAYAAN') + sum(sa(E2 + q, c=c) for q in LO for c in C2))
    st['kd'] = sum(sa(E2 + 'KAS_DIBATASI_E', c=c) for c in C2)
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pend = CO[t]['pend']
        hpp = CO[t]['hpp']
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(eks('IF_VOL_JUAL', c, t) * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje, bjk = CO[t]['bje'], CO[t]['bjk']
        piut = {c: eks('IF_DASAR_PIUTANG', c, t) * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t)
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) + BNG[t] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = (sum(eks('IF_DASAR_PPN', c, t) * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + (CO[t]['sam'] if 'pendapatan jasa pendukung tidak kena PPN' not in M else 0)) * TPPN
        beli = CO[t]['beli'] - CO[t]['intr']
        ovt = CO[t]['tunai']
        dlain = gat + ovt + kirim + promosi + listing + bjk
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex + CO[t]['dbm']) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = (beli + (CO[t]['intr'] if 'utang usaha tidak dikurangi penjualan internal' in M else 0)) * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = CO[t]['pers']
        aol, lol = CO[t]['aol'], CO[t]['lol']
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + lol + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t) - (CO[t]['kd'] - st['kd'])
        inv = sum(FA[t][a]['hasil'] for a in A) - capex
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + ptg + CO[t]['kd']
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
        for c in C:
            put('L1.14.PIUTANG', f'c={c}', t, piut[c]); put('L1.14.CKPN_SALDO', f'c={c}', t, ckpn[c])
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv); put('L1.12.KAS_SEBELUM_REVOLVER', '', t, pre)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('PDPT_INTERNAL', CO[t]['intr']), ('BELI', CO[t]['beli']), ('HPP', hpp + CO[t]['intr']), ('SALDO_PERSEDIAAN', pers), ('ASET_OPS_LAIN', aol), ('LIAB_OPS_LAIN', lol),
                       ('OVH_TUNAI', ovt), ('BEBAN_JUAL_ENGINE', bje), ('KAS_DIBATASI', CO[t]['kd']), ('DASAR_PPN_MASUKAN', CO[t]['dbm']), ('PDPT_SAMPINGAN', CO[t]['sam'])):
            put('L2.IF.' + nmx, '', t, y)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci, kd=CO[t]['kd'])

    return R


# ---------------- TB menurut bagian O (isi akun)
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    out = {}
    e1 = lambda *n: [(E1 + x, 1) for x in n]
    e2 = lambda *n: [(E2 + x, 1) for x in n]
    LR = {
        'PENJ_DAGANG': [(E1 + 'PDPT_KOTOR', -1)], 'POTONGAN': e1('DISKON'), 'PROMO_RAFAKSI': e1('PROMO'), 'RETUR': e1('RETUR'), 'PDPT_JASA': [(E1 + 'PDPT_JASA', -1)],
        'HPP_JASA': e1('HPP_JASA'), 'BIAYA_SALURAN': e1('BIAYA_SALURAN'), 'BEBAN_GARANSI': e1('BEBAN_GARANSI'), 'KIRIM_BBM': e1('BIAYA_BBM'), 'KIRIM_PERAWATAN': e1('BIAYA_PERAWATAN'),
        'KIRIM_TOL': e1('BIAYA_TOL'), 'KIRIM_JASA': e1('BIAYA_ANGKUT'), 'GDG_LISTRIK': e1('POOL_LISTRIK'), 'GDG_AIR': e1('POOL_AIR'), 'GDG_PEML_ALAT': e1('POOL_PEML_ALAT'),
        'GDG_PEML_BANG': e1('POOL_PEML_BANG'), 'GDG_KEAMANAN': e1('POOL_KEAMANAN'), 'GDG_MUTU': e1('POOL_MUTU'), 'GDG_ASURANSI': e1('POOL_ASURANSI_STOK'),
        'IDLE': e1('IDLE') + e2('IDLE'), 'PENGURANG_PRINSIPAL': [(E1 + 'INSENTIF_RP', -1), (E1 + 'KLAIM_BARANG', -1)], 'BEBAN_KLAIM_TOLAK': e1('KLAIM_DITOLAK'), 'HPP': e1('HPP_BARANG'),
        'RUSAK_RETUR': e1('RUSAK_RETUR'), 'SUSUT_SELISIH': e1('SUSUT_RP'), 'AFKIR': e1('AFKIR'), 'BEBAN_NRV': e1('PENYISIHAN_BEBAN'), 'BEBAN_BUNGA_STOK': e1('BUNGA_PEMBIAYAAN'),
        'K16_PDPT_KOMISI': [(E2 + 'KOMISI', -1)], 'K16_PDPT_LAYANAN': [(E2 + 'LAYANAN', -1)], 'K16_PDPT_PAKET': [(E2 + 'PAKET', -1)], 'K16_PDPT_POIN': [(E2 + 'PDPT_POIN', -1)],
        'K16_POT_KOMISI_BATAL': e2('KOMISI_BATAL'), 'K16_POT_REFUND_PRINS': e2('REFUND_PRINS'), 'K16_POT_PROMO': e2('PENGURANG_PROMO'), 'K16_BEBAN_PROMO': e2('BEBAN_PROMO'),
        'K16_HPP_TUR': e2('BIAYA_TUR'), 'K16_HPP_PIHAK3': e2('BIAYA_PIHAK3'), 'K16_HPP_PAYMENT': e2('BIAYA_PEMBAYARAN'), 'K16_HPP_KOMP': e2('BIAYA_KOMPENSASI'), 'K16_HPP_FRAUD': e2('KERUGIAN_FRAUD'),
        'K16_OVH_SISTEM': e2('POOL_SISTEM'), 'K16_OVH_PUSAT_LAYANAN': e2('POOL_PUSAT_LAYANAN'), 'K16_OVH_GATEWAY': e2('POOL_GATEWAY'), 'K16_OVH_PLATFORM': e2('POOL_PLATFORM'),
        'K16_OVH_JAMINAN': e2('POOL_JAMINAN'), 'K16_OVH_RUANG': e2('POOL_RUANG'),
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
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'PERS_DAGANG': (E1 + 'SALDO_DAGANG', 1), 'PENYISIHAN_PERS': (E1 + 'PENYISIHAN_SALDO', -1), 'PIUTANG_PRINSIPAL': (E1 + 'PIUTANG_PRINSIPAL', 1),
               'UM_PRINSIPAL': (E1 + 'UM_PRINSIPAL', 1), 'UTANG_PEMBIAYAAN': (E1 + 'SALDO_PEMBIAYAAN', -1), 'K16_PIUT_REFUND': (E2 + 'PIUT_REFUND', 1),
               'K16_KAS_TITIPAN': (E2 + 'KAS_DIBATASI_E', 1), 'K16_DANA_TITIPAN': (E2 + 'DANA_TITIPAN', -1), 'K16_UTANG_PEMASOK': (E2 + 'UTANG_PEMASOK', -1),
               'K16_UTANG_BIAYA': (E2 + 'UTANG_BIAYA', -1), 'K16_UM_PELANGGAN': (E2 + 'UM_PELANGGAN', -1), 'K16_UTANG_PUNGUTAN': (E2 + 'UTANG_PUNGUTAN', -1),
               'K16_LIAB_POIN': (E2 + 'LIAB_POIN', -1), 'K16_LIAB_DOMPET': (E2 + 'LIAB_DOMPET', -1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
        out[('JUAL_KHUSUS', t)] = sum(i1('BEBAN_JUAL_LAIN', u, c=c) for u in T if mi(u) <= mi(t) for c in C1) + sum(i2('BEBAN_JUAL_LAIN', u, c=c) for u in T if mi(u) <= mi(t) for c in C2)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-70/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-70/tb_akhir.csv', encoding='utf-8'))}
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
