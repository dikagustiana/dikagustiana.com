"""Hitung tangan OPS-42 (E1 + E6) menurut KEBIJAKAN.md, untuk memeriksa kalimat sendiri terhadap keluaran mesin /tmp/s7/f/OPS-42
(dibuat mandor). Mesin hitung TIDAK dijalankan. Kerangka E1 dan lapis umum dari OPS-35/tertutup, E6 dari OPS-38/tertutup; aliran
antar-engine dan lapis khusus OPS-42 ditulis baru. Semua angka dibaca dari masukan/. hitung(M): himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-42/'
MAS = D + 'masukan'
KEL = '/tmp/s7/f/OPS-42/'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['anggota'], k_)] = v_
P, C, R_, S, G1 = (ANG[(x, 'E1')] for x in 'pcrsg')
V, M_, G6 = (ANG[(x, 'E6')] for x in 'vmg')
K, A, L_, FAS, DEPT = (ANG[(x, 'L1')] for x in 'kalfd')
BBM, LPG, GAS = P
TT, TG, TB_ = V


def pidx(s): return frozenset(tuple(x.split('=', 1)) for x in s.split('|')) if s else frozenset()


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


def x3(id_, t='*', **ix): return v('L3.OPS42.' + id_, t, **ix)
def e1(id_, t='*', **ix): return v('L2.E1.' + id_, t, **ix)
def e6(id_, t='*', **ix): return v('L2.E6.' + id_, t, **ix)
def kosong(id_, t='*', **ix): return raw(id_, t, **ix) in (None, '')
def txt(id_, t='*', **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03
def dv(a, b): return a / b if b else F(0)


GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
BASIS1 = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
DASAR1 = {3: 'L3.OPS42.LISTRIK_DEPOT', 4: 'L2.E1.POOL_AIR_DASAR', 5: 'L3.OPS42.PEML_POMPA', 6: 'L3.OPS42.PEML_TANGKI',
          7: 'L3.OPS42.KEAMANAN_DEPOT', 8: 'L3.OPS42.TERA_DIPPING', 9: 'L3.OPS42.ASURANSI_DEPOT'}
TARIF1 = {3: 'POOL_LISTRIK_TARIF', 4: 'POOL_AIR_TARIF', 5: 'POOL_PEML_ALAT_TARIF'}
BASIS6 = ['orang', 'orang', 'unit', 'unit', 'unit', 'unit', 'unit', 'unit', 'orang']


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    def g(i, t, ix=''): return R[(i, ix)][t]
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
    SKV, SKH, SKB, SKE, SKU = ({t: v('L1.17.SKEN_' + n, t) for t in T} for n in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH'))
    PB1, PB6 = x3('PORSI_BERSAMA_DEPOT'), x3('PORSI_BERSAMA_ARMADA')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ================ B-E1. penjualan depot (K-10..K-14)
    REV = {}
    for t in T:
        for p in P:
            tot = sum(x3('VOLUME_DIBUTUHKAN', t, p=p, c=c) for c in C)
            rasio = dv(x3('ALOKASI_PEMASOK', t, p=p), tot)
            pem = min(F(1), rasio)
            if 'pemenuhan memakai yang lebih besar' in M: pem = max(F(1), rasio)
            for c in C:
                pesan = x3('VOLUME_DIBUTUHKAN', t, p=p, c=c)
                vol = pesan * pem * (1 + SKV[t]); h = x3('HARGA_JUAL', t, p=p, c=c) * (1 + SKH[t]); kot = vol * h
                pot = kot * e1('DISKON_PCT', t, p=p, c=c); neto = kot - pot
                REV[(t, p, c)] = dict(vol=vol, h=h, kot=kot, pot=pot, neto=neto, pesan=pesan, pem=pem)
                ix = f'p={p}|c={c}'
                for nm, y in (('VOL_JUAL', pesan * pem), ('VOL_JUAL_BP', vol), ('HARGA_BP', h), ('PDPT_KOTOR', kot), ('DISKON', pot), ('PDPT_NETO', neto)):
                    put('L2.E1.' + nm, ix, t, y)
                put('L3.OPS42.PEMENUHAN_ALOKASI', ix, t, pem)
    JUAL = {(t, p): sum(REV[(t, p, c)]['vol'] for c in C) for t in T for p in P}
    NETC = {(t, c): sum(REV[(t, p, c)]['neto'] for p in P) for t in T for c in C}
    NETP = {(t, p): sum(REV[(t, p, c)]['neto'] for c in C) for t in T for p in P}
    UKAN = {(t, c): sum(REV[(t, p, c)]['vol'] for p in P) for t in T for c in C}
    for t in T:
        for p in P:
            put('L2.E1.VOL_JUAL_P', f'p={p}', t, JUAL[(t, p)]); put('L2.E1.HARGA_NETO', f'p={p}', t, dv(NETP[(t, p)], JUAL[(t, p)]))
            put('L2.E1.PDPT_HILANG', f'p={p}', t, sum((REV[(t, p, c)]['pesan'] * (1 - REV[(t, p, c)]['pem'])) * REV[(t, p, c)]['h'] for c in C))
        for c in C:
            put('L2.E1.IF_PDPT_NETO', f'c={c}', t, NETC[(t, c)]); put('L2.E1.UNIT_KANAL', f'c={c}', t, UKAN[(t, c)])

    # ================ D-E1. pembelian dan persediaan depot (K-24..K-28d)
    INV = {}
    for p in P:
        su, sv = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p)
        for i, t in enumerate(T):
            jual = JUAL[(t, p)]; jn = JUAL[(nxt(i), p)]
            if 'target stok depot memakai penjualan bulan itu' in M: jn = jual
            spct = x3('SUSUT_TANGKI_PCT', t, p=p) + x3('SUSUT_ANGKUT_PCT', t, p=p)
            if 'susut gabungan lupa susut angkut' in M: spct = x3('SUSUT_TANGKI_PCT', t, p=p)
            spct_g = dv(spct * jual, su)          # persen atas stok pembuka
            susut = su * spct_g                   # = persen gabungan x volume terjual, selama stok pembuka tidak nol
            hari = x3('LEAD_TIME_TEBUS', t, p=p) + x3('SIKLUS_TEBUS', t, p=p) + x3('HARI_PENGAMAN', t, p=p)
            target = jn * hari / DAYS[t]
            butuh = max(F(0), jual + susut + target - su)
            sel = x3('SUSUT_TERIMA_PCT', t, p=p); ft = 1 - sel
            beli = butuh / ft; masuk = beli * ft; klaim_u = beli * sel
            akhir = su + masuk - jual - susut
            hb = x3('HARGA_BELI', t, p=p) * (1 + SKB[t]); beli_rp = beli * hb
            rabat = beli_rp * sum(x3('PORSI_PEMASOK', t, p=p, r=r) * e1('RABAT_BELI_PCT', t, r=r) for r in R_)
            klaim_rp = klaim_u * hb               # hb tanpa biaya proses sendiri (K-26, K-27)
            if 'klaim saat terima tidak mengurangi persediaan' in M: klaim_rp = F(0)
            pp = su * e1('PP_UNIT', t, p=p)
            if 'kompensasi dari stok akhir' in M: pp = akhir * e1('PP_UNIT', t, p=p)
            avg = dv(sv + beli_rp - klaim_rp - rabat - pp, su + masuk)
            if 'biaya rata-rata lupa rabat' in M: avg = dv(sv + beli_rp - klaim_rp - pp, su + masuk)
            hpp = jual * avg; bsusut = susut * avg
            ev = sv + beli_rp - klaim_rp - rabat - pp - hpp - bsusut
            ins = jual * e1('INSENTIF_UNIT', t, p=p)
            INV[(t, p)] = dict(beli=beli, hb=hb, beli_rp=beli_rp, rabat=rabat, klaim_rp=klaim_rp, pp=pp, avg=avg, hpp=hpp, bsusut=bsusut,
                               ev=ev, akhir=akhir, ins=ins, biaya=ev * e1('PORSI_DIBIAYAI', t, p=p), ruang=akhir * x3('RUANG_PER_UNIT', t, p=p), susut=susut)
            ix = f'p={p}'
            for nm, y in (('STOK_TARGET', target), ('UNIT_SUSUT', susut), ('FAKTOR_TERIMA', ft), ('KEBUTUHAN', butuh), ('BELI_UNIT', beli),
                          ('TERIMA_LAYAK', masuk), ('UNIT_KLAIM_TERIMA', klaim_u), ('HARGA_BELI', hb), ('BELI_RP', beli_rp), ('RABAT_BELI_RP', rabat),
                          ('KLAIM_TERIMA_RP', klaim_rp), ('PP_RP', pp), ('HPP_UNIT', avg), ('STOK_UNIT', akhir), ('HPP_BARANG', hpp), ('SUSUT_RP', bsusut),
                          ('SALDO_DAGANG', ev), ('INSENTIF_RP', ins), ('RUANG_PAKAI', INV[(t, p)]['ruang']), ('HARI_STOK', dv(akhir, jual) * DAYS[t]),
                          ('MARGIN_UNIT', dv(NETP[(t, p)], jual) - avg), ('KLAIM_PRINSIPAL_P', klaim_rp + rabat + ins + pp),
                          ('TITIK_PESAN', jual * (hari - x3('SIKLUS_TEBUS', t, p=p)) / DAYS[t])):
                put('L2.E1.' + nm, ix, t, y)
            put('L3.OPS42.SUSUT_PCT_GABUNG', ix, t, spct_g); put('L3.OPS42.SUSUT_PER_UNIT', ix, t, dv(susut, jual))
            put('L3.OPS42.PENYESUAIAN_HARGA_HARI', ix, t, dv(akhir, jual) * DAYS[t]); put('L3.OPS42.SPREAD', ix, t, dv(NETP[(t, p)], jual) - hb)
            su, sv = akhir, ev
    PRN, FIN = {}, {}
    pemb0 = sa('L2.E1.SALDO_PEMBIAYAAN')
    for t in T:
        for r in R_:
            por = {p: x3('PORSI_PEMASOK', t, p=p, r=r) for p in P}
            th = (sum((INV[(t, p)]['klaim_rp'] + INV[(t, p)]['ins'] + INV[(t, p)]['pp']) * por[p] for p in P)
                  + sum(INV[(t, p)]['beli_rp'] * por[p] for p in P) * e1('RABAT_BELI_PCT', t, r=r))
            tolak = th * x3('KLAIM_DITOLAK_PCT', t, r=r)
            piut = (th - tolak) * x3('HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]
            if 'piutang klaim pemasok tidak dikurangi klaim ditolak' in M: piut = th * x3('HARI_TAGIH_KLAIM', t, r=r) / DAYS[t]
            um = x3('UANG_MUKA_TEBUSAN', t, r=r)
            PRN[(t, r)] = dict(th=th, tolak=tolak, piut=piut, um=um)
            for nm, y in (('KLAIM_TERHITUNG', th), ('KLAIM_DITOLAK', tolak), ('PIUTANG_PRINSIPAL', piut), ('UM_PRINSIPAL', um)):
                put('L2.E1.' + nm, f'r={r}', t, y)
        saldo = sum(INV[(t, p)]['biaya'] for p in P); bunga = pemb0 * e1('BUNGA_STOK_PCT', t) / 12
        if 'bunga pembiayaan stok dari saldo akhir' in M: bunga = saldo * e1('BUNGA_STOK_PCT', t) / 12
        FIN[t] = dict(saldo=saldo, bunga=bunga); pemb0 = saldo
        put('L2.E1.SALDO_PEMBIAYAAN', '', t, saldo); put('L2.E1.BUNGA_PEMBIAYAAN', '', t, bunga)
        put('L2.E1.PO_TERBUKA', '', t, sum(INV[(t, p)]['beli_rp'] * x3('LEAD_TIME_TEBUS', t, p=p) for p in P) / DAYS[t])

    # ================ C-E1. kapasitas depot (K-20..K-23)
    CAP = {}
    for t in T:
        hk = HK[t]; ua = {}
        sp = {s: {n: e1(n, t, s=s) for n in ('SHIFT', 'JAM_SHIFT', 'LINI', 'HENTI_PCT', 'KAP_JAM', 'ORANG_PER_LINI', 'BOBOT_MASUK', 'BOBOT_KELUAR')} for s in S}
        av = {s: hk * sp[s]['SHIFT'] * sp[s]['JAM_SHIFT'] * sp[s]['LINI'] * (1 - sp[s]['HENTI_PCT']) for s in S}
        for p in P:
            for s in S:
                ua[(p, s)] = INV[(t, p)]['beli'] * sp[s]['BOBOT_MASUK'] + JUAL[(t, p)] * sp[s]['BOBOT_KELUAR']
                put('L2.E1.UNIT_AKTIVITAS', f'p={p}|s={s}', t, ua[(p, s)])
        jm = {(p, s): ua[(p, s)] * e1('JAM_MESIN_UNIT', t, p=p, s=s) for p in P for s in S}
        jo = {(p, s): ua[(p, s)] * e1('JAM_ORANG_UNIT', t, p=p, s=s) for p in P for s in S}
        jm_p = {p: sum(jm[(p, s)] for s in S) for p in P}; jo_p = {p: sum(jo[(p, s)] for s in S) for p in P}
        util = {}
        for s in S:
            kap = av[s] * sp[s]['KAP_JAM']; hc = sp[s]['ORANG_PER_LINI'] * sp[s]['LINI'] * sp[s]['SHIFT']; joav = hc * sp[s]['JAM_SHIFT'] * hk
            jms, jos, us = sum(jm[(p, s)] for p in P), sum(jo[(p, s)] for p in P), sum(ua[(p, s)] for p in P)
            util[s] = max(dv(jms, av[s]), dv(us, kap), dv(jos, joav))
            for nm, y in (('JAM_TERSEDIA', av[s]), ('KAP_BULAN', kap), ('JAM_MESIN', jms), ('JAM_ORANG', jos), ('HC_AKTIVITAS', hc),
                          ('JAM_ORANG_TERSEDIA', joav), ('UTILISASI', util[s])):
                put('L2.E1.' + nm, f's={s}', t, y)
        um = max(util.values()); ur = dv(sum(INV[(t, p)]['ruang'] for p in P), x3('KAP_TANGKI', t))
        pen = max(um, ur)
        if 'faktor serap depot memakai utilisasi ruang saja' in M: pen = ur
        fs = min(F(1), pen / x3('UTIL_NORMAL_DEPOT', t))
        CAP[t] = dict(jm_p=jm_p, jo_p=jo_p, ua=ua, fs=fs)
        for p in P: put('L2.E1.JAM_MESIN_P', f'p={p}', t, jm_p[p]); put('L2.E1.JAM_ORANG_P', f'p={p}', t, jo_p[p])
        put('L2.E1.UTIL_PENENTU', '', t, um); put('L2.E1.UTIL_RUANG', '', t, ur); put('L2.E1.FAKTOR_SERAP', '', t, fs)

    # ================ aliran antar-engine: volume depot menjadi trip armada (K-150)
    TRIP = {}
    for t in T:
        for c in C:
            def isi(p):
                dsr = dv(REV[(t, p, c)]['vol'], 1 + SKV[t]); q = dsr / (1 - x3('SUSUT_ANGKUT_PCT', t, p=p))   # sebelum skenario volume, K-150
                if 'trip truk tangki tanpa susut angkut' in M and p == BBM: q = dsr
                return q
            mef = {w: min(x3('ISI_PER_TRIP', t, v=w, c=c), x3('KAP_ISI', t, v=w)) for w in V}
            for w in V:
                put('L2.E6.MUATAN_EFEKTIF', f'v={w}|c={c}', t, mef[w])
                put('L3.OPS42.VOLUME_PER_TRIP', f'v={w}|c={c}', t, dv(mef[w], x3('KAP_ISI', t, v=w)))
            tb_, tg_ = dv(isi(BBM), mef[TT]), dv(isi(LPG) + isi(GAS), mef[TG])
            if 'trip truk gas lupa gas curah' in M: tg_ = dv(isi(LPG), mef[TG])
            put('L3.OPS42.TRIP_BBM', f'c={c}', t, tb_); put('L3.OPS42.TRIP_GAS', f'c={c}', t, tg_)
            TRIP[(t, TT, c)], TRIP[(t, TG, c)], TRIP[(t, TB_, c)] = tb_ * (1 + SKV[t]), tg_ * (1 + SKV[t]), F(0)
            for w in V: put('L2.E6.VOL_BP', f'v={w}|c={c}', t, TRIP[(t, w, c)]); put('L2.E6.VOL_SENDIRI', f'v={w}|c={c}', t, TRIP[(t, w, c)])
    SV = {(t, w): sum(TRIP[(t, w, c)] for c in C) for t in T for w in V}

    # ================ B-E6. armada (K-110, K-111, K-131)
    FL = {}
    for w in V:
        akhir = sa('L2.E6.UNIT_AKHIR', v=w)
        for t in T:
            sedia = akhir; beli = x3('UNIT_MASUK', t, v=w); lepas = x3('UNIT_KELUAR', t, v=w); akhir = sedia + beli - lepas
            dasar = DAYS[t] if 'hari siap armada memakai hari kalender' in M else HK[t]
            hs = dasar + x3('HARI_LIBUR_OPERASI', t, v=w) - x3('HARI_SERVIS', t, v=w)
            awak = sedia * x3('AWAK_PER_UNIT', t, v=w); lh = x3('TRIP_PER_HARI', t, v=w)
            FL[(t, w)] = dict(sedia=sedia, beli=beli, uhs=sedia * hs, awak=awak, ohs=awak * hs, hj=dv(SV[(t, w)], lh))
            for nm, y in (('UNIT_AKHIR', akhir), ('UNIT_TERSEDIA', sedia), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', sedia * hs), ('HC_V', awak),
                          ('HARI_ORANG', awak * hs), ('KAP_LAYANAN', sedia * hs * lh), ('VOL_SENDIRI_V', SV[(t, w)]), ('HARI_JALAN', FL[(t, w)]['hj']),
                          ('UTILISASI', dv(FL[(t, w)]['hj'], sedia * hs)), ('HARI_MENGANGGUR', sedia * hs - FL[(t, w)]['hj'])):
                put('L2.E6.' + nm, f'v={w}', t, y)

    # ================ C-E6. jarak dan input (K-120..K-127)
    OP = {}
    for t in T:
        for w in V:
            muat = sum(TRIP[(t, w, c)] * x3('KM_TRIP', t, v=w, c=c) for c in C); kp = x3('KOSONG_BALIK', t, v=w)
            tot = muat / (1 - kp)
            if 'jarak kosong sebagai persen jarak bermuatan' in M: tot = muat * (1 + kp)
            std = {'solar': x3('KONSUMSI_SOLAR', t, v=w), 'ban': x3('BAN_PER_KM', t, v=w), 'pelumas': e6('STANDAR', t, v=w, m='pelumas')}
            pakai = {m: tot * std[m] * (1 + e6('SELISIH_PAKAI', t, m=m)) for m in M_}
            OP[(t, w)] = dict(tot=tot, pakai=pakai)
            put('L2.E6.JARAK_MUAT', f'v={w}', t, muat); put('L2.E6.JARAK_TOTAL', f'v={w}', t, tot)
            for m in M_: put('L2.E6.PAKAI', f'v={w}|m={m}', t, pakai[m])
    PM = {(t, m): sum(OP[(t, w)]['pakai'][m] for w in V) for t in T for m in M_}
    BHN = {}
    for m in M_:
        su, sv = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            hl = {'solar': x3('HARGA_SOLAR', t), 'ban': x3('HARGA_BAN', t), 'pelumas': e6('HARGA_LOKAL', t, m='pelumas')}[m]
            pe = e6('PORSI_ENERGI', t, m=m); harga = hl * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            tn = PM[(t, m)] if 'target input armada memakai pemakaian bulan itu' in M else PM[(nxt(i), m)]
            target = tn * e6('DIO_INPUT', t, m=m) / DAYS[t]
            beli = max(F(0), PM[(t, m)] + target - su); brp = beli * harga; avg = dv(sv + brp, su + beli)
            npk = PM[(t, m)] * avg; su = su + beli - PM[(t, m)]; sv = sv + brp - npk
            BHN[(t, m)] = dict(avg=avg, brp=brp, ev=sv)
            for nm, y in (('PAKAI_M', PM[(t, m)]), ('HARGA_INPUT', harga), ('STOK_TARGET', target), ('BELI_UNIT', beli), ('STOK_UNIT', su), ('BELI_RP', brp),
                          ('HARGA_RATA', avg), ('PAKAI_RP', npk), ('SALDO_BAHAN', sv)):
                put('L2.E6.' + nm, f'm={m}', t, y)
    BO = {}
    for t in T:
        I = IINF[t]
        for w in V:
            bin_ = {m: OP[(t, w)]['pakai'][m] * BHN[(t, m)]['avg'] for m in M_}
            kel = lambda j: sum(bin_[m] for m in M_ if ATR[(m, 'L3.OPS42.KELOMPOK_INPUT')] == j)
            uj = sum(TRIP[(t, w, c)] * x3('UJ_TRIP', t, v=w, c=c) for c in C) * I
            if 'uang jalan lupa indeks inflasi' in M: uj /= I
            serv = (OP[(t, w)]['tot'] * x3('SERVIS_KM', t, v=w) + FL[(t, w)]['sedia'] * e6('SERVIS_BULAN_UNIT', t, v=w)) * I
            rus = e6('DARURAT', t, v=w); pulih = rus * e6('KLAIM_PULIH_PCT', t, v=w)
            BO[(t, w)] = dict(bbm=kel('BBM'), awat=kel('PERAWATAN'), lain=kel('LAIN'), uj=uj, serv=serv, rus=rus, pulih=pulih)
            for nm, y in (('BEBAN_BBM', kel('BBM')), ('BEBAN_BAHAN_AWAT', kel('PERAWATAN')), ('BEBAN_INPUT_LAIN', kel('LAIN')), ('BEBAN_UJ', uj), ('BEBAN_SERVIS', serv), ('KLAIM_PULIH', pulih)):
                put('L2.E6.' + nm, f'v={w}', t, y)
        put('L2.E6.KASBON_SALDO', '', t, sum(BO[(t, w)]['uj'] for w in V) * e6('HARI_KASBON', t) / DAYS[t])
        # K-127 (revisi 11): klaim bulan itu paling banyak sekali, ditambah sisa klaim bulan lalu; saldo pembuka cair di Januari
        hk = e6('HARI_KLAIM', t); j = T.index(t); kini = sum(BO[(t, w)]['pulih'] for w in V)
        pk = kini * (hk / DAYS[t] if 'piutang klaim asuransi melebihi klaim bulan itu' in M else min(F(1), hk / DAYS[t])); cek = F(0)
        if j > 0:
            pk += sum(BO[(T[j - 1], w)]['pulih'] for w in V) * min(F(1), max(F(0), hk - DAYS[t]) / DAYS[T[j - 1]])
            cek = min(F(0), DAYS[t] + DAYS[T[j - 1]] - hk)
        put('L2.E6.PIUTANG_KLAIM', '', t, pk); put('L2.E6.CEK_HARI_KLAIM', '', t, cek)

    # ================ D-E6. unit baru kelolaan engine (K-128)
    EA = {}
    for w in V:
        nb, uk = sa('L2.E6.ASET_UNIT_SALDO', v=w), sa('L2.E6.UNIT_KELOLA', v=w)
        for t in T:
            capex = FL[(t, w)]['beli'] * e6('HARGA_UNIT', t, v=w)
            cic = sum(FL[(b, w)]['beli'] * e6('HARGA_UNIT', b, v=w) / e6('UMUR_UNIT', b, v=w) for b in T
                      if FL[(b, w)]['beli'] and mi(b) <= mi(t) < mi(b) + e6('UMUR_UNIT', b, v=w))
            if 'cicilan unit baru dari seluruh harga perolehan tiap bulan' in M:
                cic = sum(sum(FL[(b2, w)]['beli'] * e6('HARGA_UNIT', b2, v=w) for b2 in T if b2 <= b) / e6('UMUR_UNIT', b, v=w) for b in T if mi(b) <= mi(t) < mi(b) + e6('UMUR_UNIT', b, v=w))
            peny = min(cic, nb + capex); nb = nb + capex - peny; uk += FL[(t, w)]['beli']
            EA[(t, w)] = dict(capex=capex, peny=peny, nb=nb)
            for nm, y in (('CAPEX_UNIT', capex), ('PENY_UNIT', peny), ('ASET_UNIT_SALDO', nb), ('UNIT_KELOLA', uk)): put('L2.E6.' + nm, f'v={w}', t, y)

    # ================ I, J. aset tetap, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = txt('L1.11.TUJUAN', a=a); umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a)
        tgl = txt('L1.11.TGL', a=a); siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
        harga, akum, adp = v('L1.11.HARGA_AWAL', a=a), v('L1.11.AKUM_AWAL', a=a), F(0)
        for t in T:
            d = dict(capex=v('L1.11.CAPEX', t, a=a), peny=F(0), hasil=F(0), laba=F(0), tuj=tuj); adp += d['capex']
            if siap == t: harga += adp; adp = F(0)
            if lepas == t:
                d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a); d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
            else:
                st0 = tgl or siap
                if harga and st0 and mi(st0) <= mi(t) < mi(st0) + umur: d['peny'] = (harga - sisa) / umur; akum += d['peny']
            d.update(h=harga, ak=akum, adp=adp); FA[t][a] = d
            for nm, y in (('PENY', d['peny']), ('HARGA', harga), ('AKUM', akum), ('ADP', adp), ('LABA_JUAL', d['laba']), ('NILAI_BUKU', harga - akum)):
                put('L1.11.' + nm, f'a={a}', t, y)
    LS = {}
    for l in L_:
        tuj = txt('L1.12.TUJUAN_SEWA', l=l); mulai = txt('L1.12.MULAI_SEWA', l=l); masa = v('L1.12.MASA_SEWA', l=l); rs = v('L1.12.DISKONTO', l=l) / 12
        liab, rou, pv = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l), F(0)
        for t in T:
            bayar = v('L1.12.BAYAR_SEWA', t, l=l); tambah = F(0)
            if t == mulai: pv = bayar * (1 - (1 + rs) ** (-int(masa))) / rs * (1 + rs); tambah = pv
            bunga = liab * rs; liab = liab + tambah + bunga - bayar
            peny = pv / masa if mi(mulai) <= mi(t) < mi(mulai) + masa else F(0); rou = rou + tambah - peny
            LS[(t, l)] = dict(tuj=tuj, bunga=bunga, peny=peny, liab=liab, rou=rou, pokok=bayar - bunga)
            for nm, y in (('PENY_ROU', peny), ('BUNGA_SEWA', bunga), ('LIAB_SEWA', liab), ('ROU', rou)): put('L1.12.' + nm, f'l={l}', t, y)
    PP = {}
    pre = sa('L1.12.PREPAID_SALDO'); masa = v('L1.12.MASA_MANFAAT'); sisa_aw = pre
    cic = pre / (masa if kosong('L1.12.SISA_MASA_AWAL') else v('L1.12.SISA_MASA_AWAL'))
    for t in T:
        am_aw = min(sisa_aw, cic); sisa_aw -= am_aw
        am = am_aw + sum(v('L1.12.PREPAID_BAYAR', b) / masa for b in T if mi(b) <= mi(t) < mi(b) + masa)
        pre = pre + v('L1.12.PREPAID_BAYAR', t) - am; PP[t] = dict(amort=am, akhir=pre)
        put('L1.12.PREPAID_AMORT', '', t, am); put('L1.12.PREPAID_SALDO', '', t, pre)
    def peny_tuj(t, u): return sum(d['peny'] for d in FA[t].values() if d['tuj'] == u) + sum(LS[(t, l)]['peny'] for l in L_ if LS[(t, l)]['tuj'] == u)

    # ================ H. SDM (K-50..K-58)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:]); iu = IUPAH[t] * (1 + SKU[t])
        jam = sum(sum(CAP[t]['ua'][(p, s)] * e1('JAM_ORANG_UNIT', t, p=p, s=s) for p in P) for s in S if ATR[(s, 'L2.E1.BASIS_UPAH')] == 'JAM')
        bor = sum(sum(CAP[t]['ua'][(p, s)] for p in P) * e1('TARIF_BORONG', t, s=s) for s in S if ATR[(s, 'L2.E1.BASIS_UPAH')] == 'BORONG')
        u1 = (jam * v('L1.9.TARIF_JAM_HARIAN', t) + bor) * iu
        if 'borongan depot lupa indeks upah' in M: u1 = jam * v('L1.9.TARIF_JAM_HARIAN', t) + bor
        u6 = sum(TRIP[(t, w, c)] * x3('PREMI_TRIP', t, v=w, c=c) for w in V for c in C) * iu
        put('L2.E1.UPAH_VARIABEL', '', t, u1); put('L2.E6.UPAH_VARIABEL', '', t, u6)
        uvar = u1 + u6 if 'antarmuka upah lupa premi armada' not in M else u1
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k); dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * iu
            gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k)); uh = uvar if k == 'LANGSUNG' else F(0)
            thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            bp = {n: hc * (dasar if kosong('L1.9.BATAS_' + n) else min(dasar, v('L1.9.BATAS_' + n, t))) * v('L1.9.TARIF_' + n, t) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}
            bpjs = sum(bp.values())
            thr_b[k] = F(0) if nm_ == int(v('L1.9.BULAN_THR', t)) else thr_b[k] + thr
            bon_b[k] = F(0) if nm_ == int(v('L1.9.BULAN_BONUS', t)) else bon_b[k] + bon
            tot = gaji + uh + thr + bon + bpjs
            ug = (gaji + uh) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]; ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
            SD[t][k] = dict(tot=tot, utang=ug + ub + thr_b[k] + bon_b[k])
            for nm, y in (('GAJI_BULANAN', gaji), ('UPAH_HARIAN', uh), ('THR', thr), ('BONUS', bon), *bp.items(), ('BIAYA_SDM', tot), ('UTANG_GAJI', ug),
                          ('UTANG_BPJS', ub), ('UTANG_THR', thr_b[k]), ('UTANG_BONUS', bon_b[k])):
                put('L1.9.' + nm, f'k={k}', t, y)

    # ================ E-E1. pool depot dan biaya layan (K-29..K-34)
    CO1, CO6 = {}, {}
    for t in T:
        I = IINF[t]; cap = CAP[t]; jm = sum(cap['jm_p'].values())
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB1, SD[t]['STAF_PABRIK']['tot'] * PB1, peny_tuj(t, 'PABRIK') * PB1]
        nil += [v(DASAR1[j], t) * I * ((1 + SKE[t]) if j == 3 else 1) for j in range(3, 10)]
        ger = {j: e1(TARIF1[j], t) * jm * I * ((1 + SKE[t]) if j == 3 else 1) for j in TARIF1}; gtot = sum(ger.values())
        var = [nil[j] * e1('POOL_VAR_PCT', t, g=G1[j]) for j in range(10)]; tet = [nil[j] - var[j] for j in range(10)]; ser = [x * cap['fs'] for x in tet]
        idle = sum(tet) - sum(ser)
        bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: e1('LUAS_PRODUK', t, p=p) for p in P}, 'unit terjual': {p: JUAL[(t, p)] for p in P}}
        L = SD[t]['LANGSUNG']['tot'] * PB1; layan = F(0)
        for p in P:
            al = sum((var[j] + ser[j]) * bas[BASIS1[j]][p] / sum(bas[BASIS1[j]].values()) for j in range(10)); og = gtot * cap['jm_p'][p] / jm
            ovh = al + (og if 'bagian bertarif depot tidak masuk biaya layan' not in M else 0)
            up = L * cap['jo_p'][p] / sum(cap['jo_p'].values()); layan += up + ovh
            for nm, y in (('UPAH_PRODUK', up), ('OVH_PRODUK', ovh), ('BIAYA_LAYAN', up + ovh), ('OVH_GERAK', og)): put('L2.E1.' + nm, f'p={p}', t, y)
            for j in range(10): put('L2.E1.ALOKASI', f'g={G1[j]}|p={p}', t, (var[j] + ser[j]) * bas[BASIS1[j]][p] / sum(bas[BASIS1[j]].values()))
        tunai = sum(nil[3:]) + gtot
        for j in range(10): put('L2.E1.POOL_NILAI', f'g={G1[j]}', t, nil[j])
        for nm, y in (('IDLE', idle), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', gtot), ('POOL_LISTRIK', nil[3] + ger[3]), ('POOL_AIR', nil[4] + ger[4]),
                      ('POOL_PEML_ALAT', nil[5] + ger[5]), ('POOL_PEML_BANG', nil[6]), ('POOL_KEAMANAN', nil[7]), ('POOL_MUTU', nil[8]), ('POOL_ASURANSI_STOK', nil[9])):
            put('L2.E1.' + nm, '', t, y)
        hpp1 = (sum(INV[(t, p)]['hpp'] + INV[(t, p)]['bsusut'] - INV[(t, p)]['ins'] for p in P) + layan + idle + sum(PRN[(t, r)]['tolak'] for r in R_))
        put('L2.E1.IF_HPP', '', t, hpp1); CO1[t] = dict(hpp=hpp1, tunai=tunai)

        # ============ E-E6. pool armada dan beban pokok (K-129..K-137)
        uhs = {w: FL[(t, w)]['uhs'] for w in V}; ohs = {w: FL[(t, w)]['ohs'] for w in V}; U = sum(uhs.values()); AW = sum(FL[(t, w)]['awak'] for w in V)
        pb = F(1) if 'penyusutan bersama di pool armada tanpa porsi' in M else PB6
        asur = sum(FL[(t, w)]['sedia'] * x3('PREMI_ASURANSI', t, v=w) for w in V) / 12 * I
        if 'asuransi armada lupa dibagi dua belas' in M: asur *= 12
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB6, SD[t]['STAF_PABRIK']['tot'] * PB6, peny_tuj(t, 'PABRIK') * pb, asur, x3('IZIN_KIR', t) * I,
               x3('BENGKEL_POOL', t) * I, x3('TELEMATIKA', t) * I, x3('UTILITAS_POOL', t) * I * (1 + SKE[t]), e6('POOL_RT_DASAR', t) * I]
        bg, ug_ = e6('POOL_BENGKEL_TARIF', t) * U * I, e6('POOL_UTILITAS_TARIF', t) * U * I * (1 + SKE[t])
        var = [nil[j] * e6('POOL_VAR_PCT', t, g=G6[j]) for j in range(9)]; tet = [nil[j] - var[j] for j in range(9)]
        ut = dv(sum(FL[(t, w)]['hj'] for w in V), U); fs = min(F(1), ut / x3('UTIL_NORMAL_ARMADA', t)); ser = [x * fs for x in tet]
        idle = sum(tet) - sum(ser); bas = {'orang': ohs, 'unit': uhs}; hv = {}
        tun = sum(nil[3:]) + bg + ug_
        for w in V:
            al = sum((var[j] + ser[j]) * bas[BASIS6[j]][w] / sum(bas[BASIS6[j]].values()) for j in range(9)); og = dv((bg + ug_) * uhs[w], U)
            up = SD[t]['LANGSUNG']['tot'] * PB6 * FL[(t, w)]['awak'] / AW; b = BO[(t, w)]; ovh = al + og
            hv[w] = up + b['bbm'] + b['awat'] + b['lain'] + b['serv'] + b['rus'] + b['uj'] + EA[(t, w)]['peny'] + ovh
            for nm, y in (('UPAH_ARMADA', up), ('OVH_ARMADA', ovh), ('OVH_GERAK', og), ('HPP', hv[w]), ('HPP_UNIT', dv(hv[w], SV[(t, w)]))): put('L2.E6.' + nm, f'v={w}', t, y)
        for j in range(9): put('L2.E6.POOL_NILAI', f'g={G6[j]}', t, nil[j])
        for nm, y in (('POOL_ASURANSI', asur), ('POOL_IZIN', nil[4]), ('POOL_BENGKEL', nil[5] + bg), ('POOL_TELEMATIKA', nil[6]), ('POOL_UTILITAS', nil[7] + ug_),
                      ('POOL_RT', nil[8]), ('POOL_TUNAI', tun), ('POOL_GERAK_TOTAL', bg + ug_), ('UTIL_ARMADA', ut), ('FAKTOR_SERAP', fs), ('IDLE', idle)):
            put('L2.E6.' + nm, '', t, y)
        hpp6 = sum(hv.values()) + idle; otun = tun + sum(BO[(t, w)]['serv'] + BO[(t, w)]['rus'] for w in V)   # uang jalan lewat kasbon, K-124 dan K-152
        if 'uang jalan masuk lagi ke overhead tunai' in M: otun += sum(BO[(t, w)]['uj'] for w in V)
        if 'overhead tunai lupa servis armada' in M: otun -= sum(BO[(t, w)]['serv'] for w in V)
        CO6[t] = dict(hpp=hpp6, tunai=otun, beli=sum(BHN[(t, m)]['brp'] for m in M_), pers=sum(BHN[(t, m)]['ev'] for m in M_),
                      aol=g('L2.E6.KASBON_SALDO', t) + g('L2.E6.PIUTANG_KLAIM', t), pl=sum(BO[(t, w)]['pulih'] for w in V),
                      capex=sum(EA[(t, w)]['capex'] for w in V), peny=sum(EA[(t, w)]['peny'] for w in V), nb=sum(EA[(t, w)]['nb'] for w in V))
        put('L2.E6.IF_HPP', '', t, hpp6); put('L2.E6.IF_OVH_TUNAI', '', t, otun); put('L3.OPS42.BIAYA_ANGKUTAN', '', t, sum(hv.values()))
        bs = sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + peny_tuj(t, 'PABRIK')
        put('L2.E1.IF_SDM_DISERAP', '', t, bs * PB1); put('L2.E6.IF_SDM_DISERAP', '', t, bs * PB6); put('L2.IF.SDM_DISERAP', '', t, bs * (PB1 + PB6))
        tj = sum(JUAL[(t, p)] for p in P)
        for p in P:
            put('L3.OPS42.ANGKUT_PER_UNIT', f'p={p}', t, dv(sum(hv.values()), tj)); put('L3.OPS42.MARGIN_UNIT_NET', f'p={p}', t, g('L2.E1.MARGIN_UNIT', t, f'p={p}') - dv(sum(hv.values()), tj))
    # memo tabung dan ringkasan lapis khusus
    td = sa('L3.OPS42.TABUNG_DI_PELANGGAN')
    for t in T:
        kb = sum(x3('TABUNG_KEMBALI', t, c=c) for c in C); td += sum(x3('TABUNG_KELUAR', t, c=c) for c in C) - kb
        put('L3.OPS42.TABUNG_DI_PELANGGAN', '', t, td); put('L3.OPS42.PUTARAN_TABUNG', '', t, dv(kb, g('L2.E6.UNIT_AKHIR', t, f'v={TB_}')))
        for nm, y in (('PENDAPATAN_BBM_GAS', sum(NETP[(t, p)] for p in P)), ('HPP_PEMBELIAN', sum(INV[(t, p)]['hpp'] for p in P)), ('NILAI_SUSUT', sum(INV[(t, p)]['bsusut'] for p in P)),
                      ('PERSEDIAAN_ENERGI', sum(INV[(t, p)]['ev'] for p in P)), ('PIUTANG_KLAIM', sum(PRN[(t, r)]['piut'] for r in R_)),
                      ('ASET_TABUNG_TRUK', sum(d['h'] - d['ak'] for d in FA[t].values()))):
            put('L3.OPS42.' + nm, '', t, y)
        put('L3.OPS42.MODAL_TERTANAM', '', t, g('L3.OPS42.PERSEDIAAN_ENERGI', t) + sum(PRN[(t, r)]['um'] for r in R_) + g('L3.OPS42.ASET_TABUNG_TRUK', t))

    # ================ F..N. laporan lapis umum
    st = dict(kas=sa('L1.15.KAS'), ckpn=sum(sa('L1.14.CKPN_SALDO', c=c) for c in C), ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'), prov=sa('L1.12.PROVISI'),
              imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0), modal=sa('L1.13.MODAL'))
    st['mka'] = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa('L2.E1.SALDO_DAGANG', p=p) - sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P)
                 + sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) + sa('L2.E1.UM_PRINSIPAL', r=r) for r in R_) + sum(sa('L2.E6.SALDO_BAHAN', m=m) for m in M_)
                 + sa('L2.E6.KASBON_SALDO') + sa('L2.E6.PIUTANG_KLAIM') + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    st['mkl'] = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
                 + sum(sa('L1.9.UTANG_' + n, k=k) for k in K for n in ('THR', 'GAJI', 'BPJS', 'BONUS')) + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH')
                 + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI') + sa('L2.E1.SALDO_PEMBIAYAAN'))
    TPPN, PMS, TPPH = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'), v('L1.13.TARIF_PPH'); rk = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER'][0]
    for t in T:
        Dd, I, e = DAYS[t], IINF[t], CO6[t]
        pend = sum(NETC[(t, c)] for c in C); hpp = CO1[t]['hpp'] + e['hpp']
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kom = {c: NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C}
        piut = {c: NETC[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - st['ckpn']
        bj = sum(kom.values()) + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck
        gat = sum(v(f'L1.10.{n}_DASAR', t, d=d) for n in GA for d in DEPT) * I; bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(d['laba'] for d in FA[t].values()); lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + e['pl']
        ebit = pend - hpp - bj - bu + lain
        peny = sum(d['peny'] for d in FA[t].values()) + sum(LS[(t, l)]['peny'] for l in L_) + e['peny']
        bp = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        bst = FIN[t]['bunga'] if 'antarmuka beban keuangan lupa bunga stok' not in M else F(0)
        keu = sum(bp.values()) + sum(LS[(t, l)]['bunga'] for l in L_) + bst - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb; uu = v('L1.9.UKUR_ULANG', t); oci = -uu
        ppnk = sum(NETC[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(INV[(t, p)]['beli_rp'] for p in P) + e['beli']; ovt = CO1[t]['tunai'] + e['tunai']
        dlain = gat + ovt + promosi + listing; capex = sum(d['capex'] for d in FA[t].values())
        ppnm = (beli + dlain + capex + (e['capex'] if 'unit armada baru tidak kena PPN masukan' not in M else 0)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd; ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + uu; prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        mka = (sum(piut.values()) - sum(ckpn.values()) + sum(INV[(t, p)]['ev'] for p in P) + e['pers'] + sum(PRN[(t, r)]['piut'] + PRN[(t, r)]['um'] for r in R_)
               + e['aol'] + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir'])
        mkl = ub + ul + akr + sum(SD[t][k]['utang'] for k in K) + imb + utpph + ppn + prov + FIN[t]['saldo'] + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - uu
        inv = sum(d['hasil'] for d in FA[t].values()) - capex - e['capex']
        fin0 = sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_) + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t)
        pre = st['kas'] + op + inv + fin0; rk0 = st['pinj'][rk]; rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0); kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci; modal = st['modal'] + v('L1.13.SETOR_MODAL', t)
        aset = kas + mka + sum(d['h'] - d['ak'] + d['adp'] for d in FA[t].values()) + sum(LS[(t, l)]['rou'] for l in L_) + e['nb'] + ptg
        liab = mkl + sum(pinj.values()) + sum(LS[(t, l)]['liab'] for l in L_); ek = modal + sl + aoci
        for nm, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain), ('EBIT', ebit), ('PENY_TOTAL', peny),
                      ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb), ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl),
                      ('TOTAL_ASET', aset), ('TOTAL_LIAB', liab), ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0),
                      ('AK_PENDANAAN', fin0 + rv), ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nm, '', t, y)
        for nm, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain), ('PPN_MASUKAN', ppnm),
                      ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)), ('PPH_FINAL', F(0)), ('SALDO_PPH_FINAL', F(0)),
                      ('MODAL', modal), ('AKUM_OCI', aoci), ('SALDO_LABA', sl)):
            put('L1.13.' + nm, '', t, y)
        for c in C:
            put('L1.14.PIUTANG', f'c={c}', t, piut[c]); put('L1.14.CKPN_SALDO', f'c={c}', t, ckpn[c]); put('L1.8.KOMISI', f'c={c}', t, kom[c])
            put('L3.OPS42.HARI_PIUTANG', f'c={c}', t, dv(piut[c], NETC[(t, c)]) * Dd)
        for i, y in (('L1.14.UTANG_BAHAN', ub), ('L1.14.UTANG_LAIN', ul), ('L1.14.CKPN_BEBAN', bck), ('L1.12.AKRUAL', akr), ('L1.12.PROVISI', prov), ('L1.9.LIAB_IMBALAN', imb),
                     ('L1.8.PROMOSI', promosi), ('L1.18.ALOKASI_DITERIMA', bers), ('L2.IF.HPP', hpp), ('L2.IF.BELI', beli), ('L2.IF.OVH_TUNAI', ovt), ('L2.IF.UPAH_VARIABEL', uvar_t(R, t))):
            put(i, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bp[f])
        for n in GA:
            for d in DEPT: put('L1.10.' + n, f'd={d}', t, v(f'L1.10.{n}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=sum(ckpn.values()), ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci, modal=modal)
    return R


def uvar_t(R, t): return R[('L1.9.UPAH_HARIAN', 'k=LANGSUNG')][t]


# ---------------- TB menurut bagian O.2
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas -)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if u <= t)
    def icum(i, t):
        return sum(v(i, u, **dict(ix)) for ix in ISI.get(i, {}) for u in T if u <= t)
    LR = {
        'PENJ_DAGANG': 'L2.E1.PDPT_KOTOR-', 'POTONGAN': 'L2.E1.DISKON', 'HPP': 'L2.E1.HPP_BARANG', 'SUSUT_SELISIH': 'L2.E1.SUSUT_RP', 'IDLE': 'L2.E1.IDLE L2.E6.IDLE',
        'BEBAN_KLAIM_TOLAK': 'L2.E1.KLAIM_DITOLAK', 'PENGURANG_PRINSIPAL': 'L2.E1.INSENTIF_RP-', 'BEBAN_BUNGA_STOK': 'L2.E1.BUNGA_PEMBIAYAAN',
        'GDG_LISTRIK': 'L2.E1.POOL_LISTRIK', 'GDG_AIR': 'L2.E1.POOL_AIR', 'GDG_PEML_ALAT': 'L2.E1.POOL_PEML_ALAT', 'GDG_PEML_BANG': 'L2.E1.POOL_PEML_BANG',
        'GDG_KEAMANAN': 'L2.E1.POOL_KEAMANAN', 'GDG_MUTU': 'L2.E1.POOL_MUTU', 'GDG_ASURANSI': 'L2.E1.POOL_ASURANSI_STOK',
        'ARM_BBM': 'L2.E6.BEBAN_BBM', 'ARM_BAHAN_AWAT': 'L2.E6.BEBAN_BAHAN_AWAT', 'ARM_SERVIS': 'L2.E6.BEBAN_SERVIS', 'ARM_UJ': 'L2.E6.BEBAN_UJ', 'ARM_PENY_UNIT': 'L2.E6.PENY_UNIT',
        'ARM_PDPT_KLAIM': 'L2.E6.KLAIM_PULIH-', 'OVH_ARM_ASURANSI': 'L2.E6.POOL_ASURANSI', 'OVH_ARM_IZIN': 'L2.E6.POOL_IZIN', 'OVH_ARM_BENGKEL': 'L2.E6.POOL_BENGKEL',
        'OVH_ARM_TELEMATIKA': 'L2.E6.POOL_TELEMATIKA', 'OVH_ARM_UTILITAS': 'L2.E6.POOL_UTILITAS', 'OVH_ARM_RT': 'L2.E6.POOL_RT',
        'PROMOSI': 'L1.8.PROMOSI', 'KOMISI': 'L1.8.KOMISI', 'GAJI_POKOK': 'L1.9.GAJI_BULANAN', 'UPAH_HARIAN': 'L1.9.UPAH_HARIAN', 'THR': 'L1.9.THR', 'BONUS': 'L1.9.BONUS',
        'BPJS_KES': 'L1.9.KES', 'BPJS_JHT': 'L1.9.JHT', 'BPJS_JKK': 'L1.9.JKK', 'BPJS_JKM': 'L1.9.JKM', 'BPJS_JP': 'L1.9.JP', 'PENY': 'L1.11.PENY', 'PENY_ROU': 'L1.12.PENY_ROU',
        'BUNGA_SEWA': 'L1.12.BUNGA_SEWA', 'BUNGA_BANK': 'L1.12.BUNGA', 'AMORT_PREPAID': 'L1.12.PREPAID_AMORT', 'PAJAK_KINI': 'L1.13.PPH', 'PAJAK_TANGGUHAN': 'L1.13.PAJAK_TANGGUHAN',
        'CKPN_BEBAN': 'L1.14.CKPN_BEBAN', 'LABA_JUAL_ASET': 'L1.11.LABA_JUAL-', 'PPN_MASUK': 'L1.13.PPN_MASUKAN', 'JASA_MANAJEMEN': 'L1.18.ALOKASI_DITERIMA'}
    for n in GA: LR['GA_' + n] = 'L1.10.' + n
    INP = {'ARM_DARURAT': 'L2.E6.DARURAT', 'LISTING': 'L1.8.LISTING', 'IMBALAN': 'L1.9.IMBALAN_KERJA', 'LAIN_LAIN': 'L1.15.LAIN_LAIN-', 'PDPT_BUNGA': 'L1.15.PDPT_BUNGA-',
           'PROVISI_BEBAN': 'L1.12.PROVISI_BEBAN', 'PPH25': 'L1.13.PPH25'}
    NER = {'KAS': 'L1.15.KAS', 'PIUTANG': 'L1.14.PIUTANG', 'CKPN': 'L1.14.CKPN_SALDO-', 'PERS_DAGANG': 'L2.E1.SALDO_DAGANG', 'UM_PRINSIPAL': 'L2.E1.UM_PRINSIPAL',
           'PIUTANG_PRINSIPAL': 'L2.E1.PIUTANG_PRINSIPAL', 'UTANG_PEMBIAYAAN': 'L2.E1.SALDO_PEMBIAYAAN-', 'ARM_PERS_OPS': 'L2.E6.SALDO_BAHAN', 'ARM_UM_OPS': 'L2.E6.KASBON_SALDO',
           'ARM_PIUTANG_KLAIM': 'L2.E6.PIUTANG_KLAIM', 'ARM_ASET_UNIT': 'L2.E6.ASET_UNIT_SALDO', 'UTANG_USAHA': 'L1.14.UTANG_BAHAN-', 'UTANG_LAIN': 'L1.14.UTANG_LAIN-',
           'ASET_TETAP': 'L1.11.HARGA', 'AKUM': 'L1.11.AKUM-', 'ADP': 'L1.11.ADP', 'ROU': 'L1.12.ROU', 'LIAB_SEWA': 'L1.12.LIAB_SEWA-', 'UTANG_BANK': 'L1.12.PINJAMAN-',
           'PREPAID': 'L1.12.PREPAID_SALDO', 'AKRUAL': 'L1.12.AKRUAL-', 'PROVISI': 'L1.12.PROVISI-', 'UTANG_GAJI': 'L1.9.UTANG_GAJI-', 'UTANG_BPJS': 'L1.9.UTANG_BPJS-',
           'UTANG_THR': 'L1.9.UTANG_THR-', 'UTANG_BONUS': 'L1.9.UTANG_BONUS-', 'LIAB_IMBALAN': 'L1.9.LIAB_IMBALAN-', 'AKUM_OCI': 'L1.13.AKUM_OCI-', 'SALDO_LABA': 'L1.13.SALDO_LABA-', 'MODAL': 'L1.13.MODAL-'}
    out = {}
    for t in T:
        for src, fn in ((LR, cum), (INP, icum), (NER, tot)):
            for ak, s in src.items(): out[(ak, t)] = sum((-1 if i.endswith('-') else 1) * fn(i.rstrip('-'), t) for i in s.split())
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C); out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)]); out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def kunci_ix(ix): return '|'.join(sorted(x for x in ix.split('|') if x))
def mesin():
    H = {(r['id'], kunci_ix(r['indeks']), r['periode']): r['nilai'] for r in csv.DictReader(open(KEL + 'hasil.csv', encoding='utf-8'))}
    return H, {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open(KEL + 'tb_akhir.csv', encoding='utf-8'))}


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(0.5 if abs(float(b)) > 1000 else 1e-7, 1e-9 * abs(float(b)))
    except (TypeError, ValueError): return False


if __name__ == '__main__':
    import os
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            m = H.get((i, kunci_ix(ix), t)); n += 1
            if m is None: print('TIDAK ADA DI MESIN', i, ix, t); bad += 1; continue
            if m == '' and x == 0: continue
            if not sama(m, x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'baris: {n} sel dibanding, {bad} beda')
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    okl = sum(sama(H.get((i, '', t)), R.get((i, ''), {}).get(t)) for i in pl for t in T)
    print(f'POS-LAPORAN: {okl} dari {len(pl) * len(T)} cocok; tanpa hitung tangan:', [i for i in pl if (i, '') not in R])
    pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))] if os.path.exists(D + 'POS-RINCI.csv') else []
    sel = [k for k in H if k[0] in pr]; RR = {(i, kunci_ix(ix), t): x for (i, ix), d in R.items() for t, x in d.items()}
    print(f'POS-RINCI: {len(pr)} pos, {sum(sama(H[k], RR.get(k)) for k in sel)} dari {len(sel)} sel mesin cocok; beda:', [k for k in sel if not sama(H[k], RR.get(k))][:10])
    TB = tb(R); bt = 0
    for (ak, t), m in TBm.items():
        x = TB.get((ak, t), F(0))
        if not sama(m, x): bt += 1; print('TB BEDA', ak, t, 'tangan', float(x), 'mesin', m)
    akun = {a for a, _ in TBm}
    print(f'TB: {len(TBm)} sel ({len(akun)} akun x {len(T)}), {bt} beda; akun tangan bukan di mesin:', sorted({a for a, _ in TB} - akun))
