"""Hitung tangan OPS-62 (E5 fasilitas olah + E6 armada angkut) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran
mesin /tmp/s7/f/OPS-62 (dibuat mandor). Mesin hitung TIDAK dijalankan dan registry tidak dibaca. Lapis umum disesuaikan dari skrip
OPS-43 dan OPS-39 (registry L1 identik). hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-62/'
MAS = D + 'masukan'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
TT, C, QQ, MM, JJ, OO, G = (ANG[(x, 'E5')] for x in 'tcqmjog')
V, M6, G6 = (ANG[(x, 'E6')] for x in 'vmg')
K, A, L_, FAS, DEPT = (ANG[(x, 'L1')] for x in 'kalfd')
TIMBUN, SORTIR = TT; UMUM_, BAHAYA, MATERI = C; TUTUPAN, SANKSI = OO; BBM, BAN = M6


def pidx(s): return frozenset(tuple(x.split('=', 1)) for x in s.split('|')) if s else frozenset()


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


BP5 = ['JO', 'JO', 'JA', 'JA', 'VO', 'JA', 'LU', 'LU', 'VO', 'JA']                       # K-29, urutan pool
BP6 = ['OH', 'OH', 'UH', 'UH', 'UH', 'UH', 'UH', 'UH', 'OH']                             # K-129, urutan pool
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS62.'; E = 'L2.E5.'; W = 'L2.E6.'


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    def gg(i, t): return R[(i, '')][t]
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    II, IU = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); II[t], IU[t] = a_, b_
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, a_); put('L1.1.IDX_UPAH', '', t, b_)
    SKV, SKH, SKB, SKE, SKU = ({t: v('L1.17.SKEN_' + n, t) for t in T} for n in ('VOL', 'HARGA', 'BAHAN', 'ENERGI', 'UPAH'))
    P5, P6 = v(X + 'PORSI_BERSAMA_E5'), v(X + 'PORSI_BERSAMA_E6')

    # ================ E5: kapasitas, ton, pendapatan (K-10..K-23)
    KP, LU, JU, TG, S, PK, PN, VQ, PL = {}, {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            ut = v(X + 'UNIT_JALUR', t, t=x) - v(E + 'UNIT_TUTUP', t, t=x); hj = DAYS[t] - v(X + 'HARI_JALUR_HENTI', t, t=x)
            kap = ut * hj * v(X + 'TON_PER_JALUR_HARI', t, t=x); KP[(t, x)] = kap; LU[(t, x)] = ut * v(E + 'LUAS_UNIT', t, t=x)
            minta = {c: v(X + 'TON_DITERIMA', t, t=x, c=c) * (1 - v(X + 'TOLAK_PCT', t, t=x, c=c)) for c in C}
            mb_ = {c: minta[c] * (1 + SKV[t]) for c in C}; sm = sum(mb_.values()); fk = min(F(1), dv(kap, sm))
            for c in C:
                ju = mb_[c] * fk; tg = max(ju, v(E + 'MIN_TAGIH', t, t=x, c=c))
                if 'minimum tagih' in M: tg = ju
                JU[(t, x, c)], TG[(t, x, c)] = ju, tg
                kot = tg * v(X + 'TARIF_TON', t, t=x, c=c) * (1 + SKH[t]); dis = kot * v(X + 'POTONGAN_KHUSUS_PCT', t, t=x, c=c)
                kl = (kot if 'klaim sebelum potongan' in M else kot - dis) * v(X + 'SENGKETA_PCT', t, t=x, c=c)
                PK[(t, x, c)] = (kot, dis, kl); PN[(t, x, c)] = kot - dis - kl
                for nm, y in ((X + 'PERMINTAAN_NETO', minta[c]), (E + 'TERJUAL', ju), (E + 'TAGIH', tg), (E + 'DITOLAK', mb_[c] - ju), (E + 'PDPT_KOTOR', kot),
                              (E + 'DISKON', dis), (E + 'KLAIM', kl), (E + 'PDPT_NETO', kot - dis - kl)): put(nm, f't={x}|c={c}', t, y)
            S[(t, x)] = sum(JU[(t, x, c)] for c in C)
            for nm, y in (('UNIT_TERSEDIA', ut), ('HARI_JUAL', hj), ('KAP_BULAN', kap), ('LUAS_T', LU[(t, x)]), ('OKUPANSI', dv(S[(t, x)], kap)), ('VOL_OUTPUT_T', S[(t, x)])):
                put(E + nm, f't={x}', t, y)
        for q in QQ:
            for c in C:
                vl = sum((TG if 'layanan dari ton ditagih' in M else JU)[(t, x, c)] * v(X + 'INTENSITAS_TAGIHAN', t, q=q, t=x) for x in TT)
                VQ[(t, q)] = VQ.get((t, q), 0) + vl; PL[(t, q, c)] = vl * v(X + 'TARIF_KOMPONEN', t, q=q, c=c) * (1 + SKH[t])
                put(E + 'VOL_LAYANAN', f'q={q}|c={c}', t, vl); put(E + 'PDPT_LAYANAN', f'q={q}|c={c}', t, PL[(t, q, c)])
    NETC = {(t, c): sum(PN[(t, x, c)] for x in TT) + sum(PL[(t, q, c)] for q in QQ) for t in T for c in C}
    SM, SDP, SPG, AKK, DP, DN = {}, {}, {}, {}, {}, {}
    for c in C:
        tm = {t: v(X + 'PORSI_UANG_MUKA', t, c=c) * sum(PN[(t, x, c)] if 'uang muka dari neto' in M else PK[(t, x, c)][0] for x in TT) for t in T}
        sm, sd, sp = (sa(E + n, c=c) for n in ('SALDO_MUKA', 'SALDO_DEPOSIT', 'SALDO_PUNGUT'))
        for t in T:
            dm = sum(dv(tm[tb], v(X + 'MASA_UANG_MUKA', tb, c=c)) for tb in T if 0 <= mi(t) - mi(tb) < v(X + 'MASA_UANG_MUKA', tb, c=c))
            sm += tm[t] - dm
            sd += v(E + 'DEPOSIT_TERIMA', t, c=c) - v(E + 'DEPOSIT_KEMBALI', t, c=c) - v(E + 'DEPOSIT_POTONG', t, c=c)
            pg = sum(PN[(t, x, c)] if 'pungutan dari neto' in M else PK[(t, x, c)][0] - PK[(t, x, c)][1] for x in TT) * v(X + 'PUNGUT_TITIPAN', t, c=c)
            setor = sp; sp = sp + pg - setor
            ak = sum(PN[(t, x, c)] for x in TT) * v(X + 'HARI_BELUM_BERNOTA', t, c=c) / (HK[t] if 'aset kontrak hari kerja' in M else DAYS[t])
            SM[(t, c)], SDP[(t, c)], SPG[(t, c)], AKK[(t, c)] = sm, sd, sp, ak
            DP[(t, c)] = NETC[(t, c)] - (0 if 'piutang tanpa uang muka' in M else dm)
            DN[(t, c)] = NETC[(t, c)] - dm + (0 if 'PPN tanpa uang muka' in M else tm[t])
            for nm, y in ((X + 'UANG_MUKA_TERIMA', tm[t]), (E + 'TERIMA_MUKA', tm[t]), (E + 'DIAKUI_MUKA', dm), (E + 'SALDO_MUKA', sm), (E + 'SALDO_DEPOSIT', sd),
                          (E + 'PDPT_DEPOSIT', v(E + 'DEPOSIT_POTONG', t, c=c)), (E + 'PUNGUT', pg), (E + 'SETOR_PUNGUT', setor), (E + 'SALDO_PUNGUT', sp),
                          (E + 'ASET_KONTRAK', ak), (E + 'PDPT_NETO_KANAL', NETC[(t, c)]), (E + 'IF_DASAR_PIUTANG', DP[(t, c)]), (E + 'IF_DASAR_PPN', DN[(t, c)]),
                          ('L2.IF.PDPT_NETO', NETC[(t, c)])): put(nm, f'c={c}', t, y)

    # ================ aliran ton ke trip (K-150) dan E6: armada, trip, km (K-110..K-116)
    JL, FL, KM = {}, {}, {}
    ua = {w: sa(W + 'UNIT_AKHIR', v=w) for w in V}
    for t in T:
        for w in V:
            for c in C:
                h = lambda i: v(X + i, t, v=w, c=c)
                trip = dv(h('PORSI_ANGKUT') * sum((JU if 'trip dari ton terolah' in M else TG)[(t, x, c)] for x in TT), h('MUATAN_TON_TRIP'))
                vol = trip * (1 + SKV[t]); sub = vol * h('PORSI_SUBKON_ANGKUT'); JL[(t, w, c)] = (vol, sub, vol - sub)
                for nm, y in ((X + 'TRIP_ANGKUT', trip), (W + 'VOL_BP', vol), (W + 'VOL_SUBKON', sub), (W + 'VOL_SENDIRI', vol - sub)): put(nm, f'v={w}|c={c}', t, y)
            sed = ua[w]; ua[w] = ua[w] + v(X + 'UNIT_BARU', t, v=w) - v(W + 'UNIT_LEPAS', t, v=w)
            if 'unit tersedia akhir bulan' in M: sed = ua[w]
            hs = HK[t] + v(X + 'HARI_LIBUR_ANGKUT', t, v=w) - v(X + 'HARI_SERVIS', t, v=w); aw = sed * v(X + 'AWAK_PER_UNIT', t, v=w)
            ss = sum(JL[(t, w, c)][2] for c in C); hj = dv(sum(JL[(t, w, c)][0] for c in C) if 'utilisasi seluruh trip' in M else ss, v(X + 'TRIP_PER_UNIT_HARI', t, v=w))
            FL[(t, w)] = dict(sed=sed, uhs=sed * hs, aw=aw, ohs=aw * hs, hj=hj)
            muat = sum(JL[(t, w, c)][2] * v(X + 'KM_PER_TRIP', t, v=w, c=c) for c in C); kp = v(X + 'KOSONG_KM_PCT', t, v=w); tot = dv(muat, 1 - kp)
            if 'km kosong tambahan persen' in M: tot = muat * (1 + kp)
            KM[(t, w)] = tot
            for nm, y in (('UNIT_AKHIR', ua[w]), ('UNIT_TERSEDIA', sed), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', sed * hs), ('HC_V', aw), ('HARI_ORANG', aw * hs),
                          ('HARI_JALAN', hj), ('JARAK_MUAT', muat), ('JARAK_TOTAL', tot), ('UTILISASI', dv(hj, sed * hs))): put(W + nm, f'v={w}', t, y)

    # ================ persediaan kedua engine (K-24..K-27, K-117..K-119)
    JO = {(t, x): S[(t, x)] * v(X + 'JAM_ORANG_JALUR', t, t=x) for t in T for x in TT}; JA = {(t, x): S[(t, x)] * v(X + 'JAM_ALAT_JALUR', t, t=x) for t in T for x in TT}
    PT = {(t, x, m): S[(t, x)] * v(X + 'PAKAI_BAHAN_TON', t, t=x, m=m) for t in T for x in TT for m in MM}
    ST = {BBM: 'LITER_PER_KM', BAN: 'BAN_PER_KM'}; HG = {BBM: 'HARGA_BBM', BAN: 'HARGA_BAN'}
    PV = {(t, w, m): KM[(t, w)] * v(X + ST[m], t, v=w) * (1 + v(W + 'SELISIH_PAKAI', t, m=m)) for t in T for w in V for m in M6}
    HR, BR, SB, HX = {}, {}, {}, {}
    for e, lst, pk in ((E, MM, lambda t, m: sum(PT[(t, x, m)] for x in TT)), (W, M6, lambda t, m: sum(PV[(t, w, m)] for w in V))):
        for m in lst:
            su, sv = sa(e + 'STOK_UNIT', m=m), sa(e + 'SALDO_BAHAN', m=m)
            for i, t in enumerate(T):
                if e == E: hb = v(X + 'HARGA_BAHAN_OLAH', t, m=m) * (1 + SKB[t]); dio = v(X + 'STOK_BAHAN_OLAH', t, m=m)
                else:
                    pe = v(W + 'PORSI_ENERGI', t, m=m); hb = v(X + HG[m], t) * (1 + SKB[t] * (1 - pe) + SKE[t] * pe); dio = v(X + 'STOK_INPUT_ARMADA', t, m=m)
                p = pk(t, m); tgt = pk(t if e == E and 'target stok bulan itu' in M else nxt(i), m) * dio / DAYS[t]
                bu = max(F(0), p + tgt - su); br = bu * hb; hr = dv(sv + br, su + bu); su, sv = su + bu - p, sv + br - p * hr
                HR[(e, t, m)], BR[(e, t, m)], SB[(e, t, m)] = hr, br, sv
                HX[(e, t, m)] = hb if e == E and 'bahan dinilai harga beli' in M else hr     # harga untuk beban bahan
                for nm, y in (('PAKAI_M', p), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('BELI_RP', br), ('HARGA_RATA', hr), ('PAKAI_RP', p * hr), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)):
                    put(e + nm, f'm={m}', t, y)
    for t in T:
        for x in TT:
            put(E + 'JAM_ORANG_T', f't={x}', t, JO[(t, x)]); put(E + 'JAM_MESIN_T', f't={x}', t, JA[(t, x)])
            for m in MM: put(E + 'BIAYA_BAHAN_T', f't={x}|m={m}', t, PT[(t, x, m)] * HX[(E, t, m)])
        for w in V:
            for m in M6: put(W + 'PAKAI', f'v={w}|m={m}', t, PV[(t, w, m)])
    EN = {(t, x): S[(t, x)] * sum(v(E + 'ENERGI_UNIT', t, t=x, j=j) * v(E + 'HARGA_ENERGI', t, j=j) for j in JJ) * II[t] * (1 + SKE[t]) for t in T for x in TT}
    for (t, x), y in EN.items(): put(E + 'ENERGI_T', f't={x}', t, y)

    # ================ provisi penutupan dan sanksi (K-19c, K-19d)
    PV5 = {}; sp = sa(E + 'SALDO_PROVISI', o=TUTUPAN)
    for t in T:
        ton = v(X + 'PORSI_TIMBUN', t) * S[(t, TIMBUN)] + (0 if 'lupa residu sortir' in M else v(X + 'RESIDU_SORTIR_PCT', t) * S[(t, SORTIR)])
        m3 = ton * v(X + 'KEPADATAN_URUG', t) if 'volume sel dikali kepadatan' in M else dv(ton, v(X + 'KEPADATAN_URUG', t))
        sis = dv(v(X + 'ESTIMASI_PENUTUPAN', t) * m3, v(X + 'KAPASITAS_URUG_TOTAL', t)); akr = sp * v(X + 'DISKONTO_PENUTUPAN', t) / (1 if 'akresi setahun' in M else 12)
        pak = v(X + 'PEKERJAAN_PENUTUPAN', t); sp += sis + akr - pak; den = v(X + 'HARI_SANKSI', t) * v(X + 'NILAI_SANKSI', t)
        PV5[t] = dict(sis=sis, akr=akr, pak=pak, saldo=sp, den=den)
        for nm, y in ((X + 'TON_TIMBUN', ton), (X + 'M3_TERPAKAI_MODEL', m3), (X + 'PENYISIHAN_BULAN', sis), (X + 'F_PENYISIHAN', sis), (X + 'F_AKRESI', akr),
                      (X + 'F_PROVISI', sp), (X + 'F_DENDA', den)): put(nm, '', t, y)
        for nm, a, b in (('TAMBAH_PROVISI', sis, F(0)), ('AKRESI_PROVISI', akr, F(0)), ('SALDO_PROVISI', sp, F(0)), ('BEBAN_DENDA', F(0), den)):
            put(E + nm, f'o={TUTUPAN}', t, a); put(E + nm, f'o={SANKSI}', t, b)

    # ================ E6: beban langsung, docking, unit kelolaan (K-120..K-128)
    BO, DK, UN = {}, {}, {}
    for w in V:
        db = sis_d = sa(W + 'DOCKING_SALDO', v=w); ds = db; dsu = raw(W + 'DOCKING_SISA_UMUR', v=w)
        ub = sis_u = sa(W + 'ASET_UNIT_SALDO', v=w); us = ub; usu = raw(W + 'UNIT_SISA_UMUR', v=w); uk = sa(W + 'UNIT_KELOLA', v=w)
        dsr = ub; milik = F(0); ikut = {}                                    # K-124: dasar saldo pembuka, harga perolehan pembelian, bagian yang ikut dilepas
        for t in T:
            by = v(W + 'DOCKING_BAYAR', t, v=w); ab = min(sis_d, dv(db, F(dsu))) if dsu else F(0); sis_d -= ab
            an = sum(dv(v(W + 'DOCKING_BAYAR', tb, v=w), v(W + 'INTERVAL_DOCKING', tb, v=w)) for tb in T if 0 <= mi(t) - mi(tb) < v(W + 'INTERVAL_DOCKING', tb, v=w))
            am = an + (0 if 'docking lupa saldo pembuka' in M else ab); ds += by - am; DK[(t, w)] = dict(by=by, am=am, s=ds)
            beli = v(X + 'UNIT_BARU', t, v=w); cap = beli * v(X + 'HARGA_UNIT_BARU', t, v=w); lp = min(v(W + 'UNIT_LEPAS_KELOLA', t, v=w), uk)
            bl = lp * dv(us, uk); hs = lp * v(W + 'HASIL_LEPAS_UNIT', t, v=w); lb = hs - (0 if 'laba lepas lupa nilai buku' in M else bl)
            por = dv(lp, uk + beli - lp if 'porsi lepas dari unit akhir' in M else uk)
            if 'unit lepas tetap disusutkan' not in M: dsr *= 1 - por
            sis_u *= 1 - por; ikut[t] = por * milik; milik += cap - ikut[t]
            pb = min(sis_u, dv(dsr, F(usu)), us - bl) if usu else F(0); sis_u -= pb
            umr = lambda tb: v(W + 'UNIT_SISA_UMUR', tb, v=w) if 'unit baru memakai sisa umur' in M else v(X + 'UMUR_UNIT_BARU', tb, v=w)
            hpr = lambda tb: v(X + 'UNIT_BARU', tb, v=w) * v(X + 'HARGA_UNIT_BARU', tb, v=w)
            dsb = lambda tb: sum(hpr(u) - ikut[u] for u in T if mi(u) <= mi(tb)) if 'dasar unit baru kumulatif' in M else hpr(tb) - ikut[tb]
            pn = sum(dv(dsb(tb), umr(tb)) for tb in T if 0 <= mi(t) - mi(tb) < umr(tb))
            pn = max(F(0), min(pn, us + cap - bl - pb)); us += cap - pb - pn - bl; uk += beli - lp
            UN[(t, w)] = dict(cap=cap, bl=bl, hs=hs, lb=lb, pn=pb + pn, s=us)
            for nm, y in (('DOCKING_AMORT', am), ('DOCKING_AMORT_BARU', an), ('DOCKING_AMORT_BUKA', ab), ('DOCKING_SALDO', ds), ('CAPEX_UNIT', cap), ('UNIT_KELOLA', uk),
                          ('BUKU_LEPAS', bl), ('LABA_LEPAS', lb), ('PENY_UNIT_BUKA', pb), ('PENY_UNIT_BARU', pn), ('PENY_UNIT', pb + pn), ('ASET_UNIT_SALDO', us),
                          ('PORSI_LEPAS', por), ('BRUTO_LEPAS', ikut[t]), ('BRUTO_BARU', milik), ('UNIT_BUKA_ASAL', dsr), ('UNIT_BUKA_AKHIR', sis_u)):
                put(W + nm, f'v={w}', t, y)
    for t in T:
        for w in V:
            j = lambda i, k: sum(JL[(t, w, c)][k] * v(X + i, t, v=w, c=c) for c in C)
            rus = v(W + 'DARURAT', t, v=w)
            BO[(t, w)] = dict(bbm=PV[(t, w, BBM)] * HR[(W, t, BBM)], awat=PV[(t, w, BAN)] * HR[(W, t, BAN)], uj=j('UANG_JALAN_TRIP', 2) * II[t], rute=j('RETRIBUSI_TRIP', 2) * II[t],
                              vend=j('TARIF_VENDOR_TRIP', 0 if 'vendor seluruh trip' in M else 1),
                              serv=(KM[(t, w)] * v(X + 'SERVIS_PER_KM', t, v=w) + FL[(t, w)]['sed'] * v(X + 'SERVIS_BULANAN', t, v=w)) * II[t],
                              rus=rus, pulih=rus * v(W + 'KLAIM_PULIH_PCT', t, v=w))
            for nm, k in (('BEBAN_BBM', 'bbm'), ('BEBAN_BAHAN_AWAT', 'awat'), ('BEBAN_UJ', 'uj'), ('BEBAN_RUTE', 'rute'), ('SEWA_VENDOR', 'vend'), ('BEBAN_SERVIS', 'serv'),
                          ('DARURAT', 'rus'), ('KLAIM_PULIH', 'pulih')): put(W + nm, f'v={w}', t, BO[(t, w)][k])
        put(W + 'KASBON_SALDO', '', t, sum(BO[(t, w)]['uj'] for w in V) * v(W + 'HARI_KASBON', t) / DAYS[t])
        kl = sum(BO[(t, w)]['pulih'] for w in V); hk = v(W + 'HARI_KLAIM', t); i = T.index(t)         # piutang klaim: bulan itu + sisa bulan lalu
        sisa = F(0) if i == 0 or 'klaim bulan lalu hilang' in M else (sum(BO[(T[i - 1], w)]['pulih'] for w in V)
                                                                      * min(F(1), max(F(0), hk - DAYS[t]) / DAYS[t if 'klaim lalu dibagi hari bulan itu' in M else T[i - 1]]))
        put(W + 'PIUTANG_KLAIM', '', t, kl * (hk / DAYS[t] if 'klaim tanpa batas' in M else min(F(1), hk / DAYS[t])) + sisa)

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

    # ---------------- H. SDM (K-50..K-58)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:]); tj = v('L1.9.TARIF_JAM_HARIAN', t)
        u5 = sum(JO[(t, x)] for x in TT if txt(X + 'BASIS_UPAH_FASILITAS', t, t=x) == 'JAM') * tj * IU[t] * (1 + SKU[t])
        u6 = sum(JL[(t, w, c)][2] * (v(W + 'JAM_ORANG_LAYANAN', t, v=w, c=c) * tj + v(X + 'PREMI_LEMBUR_TRIP', t, v=w, c=c)) for w in V for c in C) * IU[t] * (1 + SKU[t])
        put(E + 'UPAH_VARIABEL', '', t, u5); put(W + 'UPAH_VARIABEL', '', t, u6); uvar = u5 + u6; put('L2.IF.UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IU[t] * (1 + SKU[t])
            gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k)); uh = uvar if k == 'LANGSUNG' else F(0)
            thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            def mb(x, bid):
                b = v(bid, t); return min(x, b) if b else x
            iur = {n: hc * mb(dasar, 'L1.9.BATAS_' + n) * v('L1.9.TARIF_' + n, t) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')}; bpjs = sum(iur.values())
            thr_bayar = thr_b[k] + thr if nm_ == int(v('L1.9.BULAN_THR', t)) else F(0); thr_b[k] += thr - thr_bayar
            bon_bayar = bon_b[k] + bon if nm_ == int(v('L1.9.BULAN_BONUS', t)) else F(0); bon_b[k] += bon - bon_bayar
            tot = gaji + uh + thr + bon + bpjs
            ug = (gaji + uh) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]; ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
            SD[t][k] = dict(tot=tot, ug=ug, ub=ub, thr_ak=thr_b[k], bon_ak=bon_b[k])
            for nm, x in [('GAJI_BULANAN', gaji), ('UPAH_HARIAN', uh), ('THR', thr), ('BONUS', bon), ('BIAYA_SDM', tot), ('UTANG_GAJI', ug), ('UTANG_BPJS', ub),
                          ('UTANG_THR', thr_b[k]), ('UTANG_BONUS', bon_b[k])] + list(iur.items()): put('L1.9.' + nm, f'k={k}', t, x)

    # ================ E. pool, faktor serap, alokasi, beban pokok kedua engine (K-29..K-37, K-129..K-137)
    def alok(nil, vpct, fs, basis, bas, sat):
        var = [a * b for a, b in zip(nil, vpct)]; tet = [a - b for a, b in zip(nil, var)]; ser = [y * fs for y in tet]
        idle = sum(tet) - sum(ser); ov = {x: F(0) for x in sat}
        for i, b in enumerate(basis):
            sb = sum(bas[b].values())
            if not sb: idle += var[i] + ser[i]
            for x in sat: ov[x] += dv((var[i] + ser[i]) * bas[b][x], sb)
        return ov, idle
    for t in T:
        I = II[t]; se = 1 + SKE[t]
        umum = [SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], peny_tuj(t, 'PABRIK')]; Lg = SD[t]['LANGSUNG']['tot']
        put(E + 'IF_SDM_DISERAP', '', t, P5 * (Lg + sum(umum))); put(W + 'IF_SDM_DISERAP', '', t, P6 * (Lg + sum(umum)))
        # --- E5
        bas = {'JO': {x: JO[(t, x)] for x in TT}, 'JA': {x: JA[(t, x)] for x in TT}, 'VO': {x: S[(t, x)] for x in TT}, 'LU': {x: LU[(t, x)] for x in TT}}
        n_ = {k: sum(b.values()) for k, b in bas.items()}
        d = [v(X + 'LISTRIK_FASILITAS', t) * I * se, v(E + 'POOL_AIR_DASAR', t) * I] + [v(X + n, t) * I for n in
             ('PEML_ALAT_FASILITAS', 'PEML_AREA', 'KOREKTIF_LINDI', 'PEMANTAUAN_LINGKUNGAN', 'ASURANSI_FASILITAS')]
        lg = v(E + 'POOL_LISTRIK_TARIF', t) * n_['JA'] * I * se; ag = v(E + 'POOL_AIR_TARIF', t) * n_['JA' if 'tarif air jam alat' in M else 'VO'] * I
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * n_['JA'] * I
        ok = dv(n_['VO'], sum(KP[(t, x)] for x in TT)); fs = min(F(1), ok / v(X + 'UTIL_NORMAL', t))
        ov, idle = alok([y * P5 for y in umum] + d, [v(E + 'POOL_VAR_PCT', t, g=z) for z in G], fs, BP5, bas, TT)
        hp5 = F(0)
        for x in TT:
            ger = dv((lg + pg) * JA[(t, x)], n_['JA']) + dv(ag * S[(t, x)], n_['VO']); up = Lg * (1 if 'upah fasilitas lupa porsi' in M else P5) * JO[(t, x)] / n_['JO']
            h = sum(PT[(t, x, m)] * HX[(E, t, m)] for m in MM) + up + EN[(t, x)] + ov[x] + ger; hp5 += h
            for nm, y in (('OVH_GERAK', ger), ('OVH_T', ov[x] + ger), ('UPAH_T', up), ('HPP_T', h)): put(E + nm, f't={x}', t, y)
        hp5 += idle + PV5[t]['sis']; tun5 = sum(d) + lg + ag + pg; ot5 = tun5 + sum(EN[(t, x)] for x in TT)
        for nm, y in (('POOL_LISTRIK', d[0] + lg), ('POOL_AIR', d[1] + ag), ('POOL_PEML_ALAT', d[2] + pg), ('POOL_PEML_BANG', d[3]), ('POOL_KEBERSIHAN', d[4]), ('POOL_MUTU', d[5]),
                      ('POOL_ASURANSI', d[6]), ('POOL_PENY', umum[2] * P5), ('POOL_TUNAI', tun5), ('OKUPANSI_TOTAL', ok), ('FAKTOR_SERAP', fs), ('IDLE', idle), ('IF_HPP', hp5), ('IF_OVH_TUNAI', ot5),
                      ('POOL_LISTRIK_GERAK', lg), ('POOL_AIR_GERAK', ag), ('POOL_PEML_ALAT_GERAK', pg)): put(E + nm, '', t, y)
        # --- E6
        bas6 = {'OH': {w: FL[(t, w)]['ohs'] for w in V}, 'UH': {w: FL[(t, w)]['uhs'] for w in V}}; U = sum(bas6['UH'].values()); H_ = sum(FL[(t, w)]['hj'] for w in V)
        asu = sum(FL[(t, w)]['sed'] * v(X + 'ASURANSI_ARMADA', t, v=w) for w in V) / 12 * I
        d6 = [asu, v(X + 'IZIN_UJI_ARMADA', t) * I, v(X + 'BENGKEL_ARMADA', t) * I, v(W + 'POOL_TELEMATIKA_DASAR', t) * I, v(W + 'POOL_UTILITAS_DASAR', t) * I * se, v(W + 'POOL_RT_DASAR', t) * I]
        bg = v(W + 'POOL_BENGKEL_TARIF', t) * (H_ if 'tarif bengkel hari terpakai' in M else U) * I; ug = v(W + 'POOL_UTILITAS_TARIF', t) * U * I * se
        ut = dv(H_, U); fs6 = min(F(1), ut / v(X + 'KAP_NORMAL_ARMADA', t))
        ov6, idle6 = alok([y * P6 for y in umum] + d6, [v(W + 'POOL_VAR_PCT', t, g=z) for z in G6], fs6, BP6, bas6, V)
        hp6 = idle6; aw = sum(FL[(t, w)]['aw'] for w in V)
        for w in V:
            b = BO[(t, w)]; up = Lg * P6 * FL[(t, w)]['aw'] / aw; ger = dv((bg + ug) * FL[(t, w)]['uhs'], U)
            h = up + sum(b[k] for k in ('bbm', 'awat', 'serv', 'rus', 'uj', 'rute', 'vend')) + DK[(t, w)]['am'] + UN[(t, w)]['pn'] + ov6[w] + ger; hp6 += h
            for nm, y in (('UPAH_ARMADA', up), ('OVH_GERAK', ger), ('OVH_ARMADA', ov6[w] + ger), ('HPP', h)): put(W + nm, f'v={w}', t, y)
        tun6 = sum(d6) + bg + ug; ot6 = tun6 + sum(BO[(t, w)][k] for w in V for k in (('serv', 'vend', 'rute', 'rus') + (('uj',) if 'uang jalan di overhead tunai' in M else ())))
        for nm, y in (('POOL_ASURANSI', asu), ('POOL_IZIN', d6[1]), ('POOL_BENGKEL', d6[2] + bg), ('POOL_TELEMATIKA', d6[3]), ('POOL_UTILITAS', d6[4] + ug), ('POOL_RT', d6[5]),
                      ('POOL_PENY', umum[2] * P6), ('POOL_TUNAI', tun6), ('UTIL_ARMADA', ut), ('FAKTOR_SERAP', fs6), ('IDLE', idle6), ('IF_HPP', hp6), ('IF_OVH_TUNAI', ot6)): put(W + nm, '', t, y)
        # --- pos lapis khusus (O.1, memo)
        tj = sum(TG[(t, x, c)] for x in TT for c in (UMUM_, BAHAYA)); fm = sum(PK[(t, x, MATERI)][0] for x in TT)
        fj = sum(PK[(t, x, c)][0] for x in TT for c in (UMUM_, BAHAYA)) + sum(PL[(t, q, c)] for q in QQ for c in C)
        for nm, y in (('TON_JASA', tj), ('F_JASA', fj), ('F_MATERIAL', fm), ('PDPT_PER_TON', (fj + fm) / tj), ('HPP_PER_TON', (hp5 + hp6) / tj), ('ANGKUT_PER_TON', hp6 / tj),
                      ('LABA_KOTOR_TON', (fj + fm - hp5 - hp6) / tj), ('F_KRU', sum(R[(W + 'UPAH_ARMADA', f'v={w}')][t] + BO[(t, w)]['uj'] for w in V)),
                      ('F_BBM', sum(BO[(t, w)]['bbm'] for w in V)), ('F_OLAH', sum(PT[(t, x, m)] * HR[(E, t, m)] for x in TT for m in MM) + d[0] + lg),
                      ('F_PERBAIKAN', sum(BO[(t, w)]['serv'] + BO[(t, w)]['awat'] for w in V) + d[2] + pg),
                      ('F_PENYUSUTAN', umum[2] * (P5 + P6) + sum(UN[(t, w)]['pn'] for w in V))): put(X + nm, '', t, y)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM) + sum(sa(W + 'SALDO_BAHAN', m=m) for m in M6)
            + sa(W + 'KASBON_SALDO') + sa(W + 'PIUTANG_KLAIM')
            + sum(sa(E + 'ASET_KONTRAK', c=c) for c in C) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(E + 'SALDO_MUKA', c=c) + sa(E + 'SALDO_DEPOSIT', c=c) + sa(E + 'SALDO_PUNGUT', c=c) for c in C)
            + sum(sa(E + 'SALDO_PROVISI', o=o) for o in OO))
    st.update(mka=mka0, mkl=mkl0, kdb=sa('L1.12.KAS_DIBATASI_LAIN'))
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = II[t]
        pend = sum(NETC[(t, c)] for c in C)
        hpp = gg(E + 'IF_HPP', t) + gg(W + 'IF_HPP', t)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum((sum(JU[(t, x, c)] for x in TT) + sum(JL[(t, w, c)][0] for w in V)) * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) + v(W + 'BEBAN_JUAL_LAIN', t, c=c) for c in C)
        piut = {c: DP[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        put(X + 'HARI_PIUTANG', '', t, dv(sum(piut.values()) * Dd, gg(X + 'F_JASA', t) + (0 if 'hari piutang tanpa material' in M else gg(X + 'F_MATERIAL', t))))
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        llu = sum(UN[(t, w)]['lb'] for w in V)
        pl5 = sum(v(E + 'DEPOSIT_POTONG', t, c=c) for c in C) - (0 if 'denda tidak masuk laba rugi' in M else PV5[t]['den'])
        pl6 = sum(BO[(t, w)]['pulih'] for w in V) + llu; potong = pl5 + pl6
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + potong
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + sum(DK[(t, w)]['am'] + UN[(t, w)]['pn'] for w in V)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) + PV5[t]['akr'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(DN[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(BR[(E, t, m)] for m in MM) + sum(BR[(W, t, m)] for m in M6)
        ovt = gg(E + 'IF_OVH_TUNAI', t) + gg(W + 'IF_OVH_TUNAI', t)
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        cplain = sum(DK[(t, w)]['by'] + UN[(t, w)]['cap'] for w in V)
        ppnm = (beli + dlain + capex + (0 if 'PPN masukan tanpa pekerjaan penutupan' in M else PV5[t]['pak']) + (0 if 'PPN masukan tanpa unit baru' in M else cplain)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(SB[(E, t, m)] for m in MM) + sum(SB[(W, t, m)] for m in M6)
        aol = sum(AKK[(t, c)] for c in C) + gg(W + 'KASBON_SALDO', t) + gg(W + 'PIUTANG_KLAIM', t)
        lol = sum(SM[(t, c)] + SDP[(t, c)] + SPG[(t, c)] for c in C) + PV5[t]['saldo']
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + lol + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - llu - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - cplain + sum(UN[(t, w)]['hs'] for w in V) - (v('L1.12.KAS_DIBATASI_LAIN', t) - st['kdb'])
        st['kdb'] = v('L1.12.KAS_DIBATASI_LAIN', t)
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + ptg + st['kdb'] + sum(DK[(t, w)]['s'] + UN[(t, w)]['s'] for w in V)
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
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov), ('KAS_SEBELUM_REVOLVER', pre)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF_BELI', beli), ('IF_SALDO_PERSEDIAAN', pers), ('IF_ASET_OPS_LAIN', aol), ('IF_LIAB_OPS_LAIN', lol), ('IF_PL_LAIN', potong),
                       ('IF_OVH_TUNAI', ovt), ('IF_BEBAN_JUAL_ENGINE', bje)):
            put('L2.' + nmx.replace('IF_', 'IF.'), '', t, y)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)

    return R


# ---------------- TB menurut bagian O.2
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {
        'PENJUALAN': [(E + 'PDPT_KOTOR', -1)], 'K5_PDPT_LAYANAN': [(E + 'PDPT_LAYANAN', -1)], 'POTONGAN': [(E + 'DISKON', 1)], 'KLAIM': [(E + 'KLAIM', 1)],
        'HPP': [(E + 'BIAYA_BAHAN_T', 1)], 'ENERGI': [(E + 'ENERGI_T', 1)], 'K5_OPS_LISTRIK': [(E + 'POOL_LISTRIK', 1)], 'K5_OPS_AIR': [(E + 'POOL_AIR', 1)],
        'K5_OPS_PEML_ALAT': [(E + 'POOL_PEML_ALAT', 1)], 'K5_OPS_PEML_BANG': [(E + 'POOL_PEML_BANG', 1)], 'K5_OPS_KEBERSIHAN': [(E + 'POOL_KEBERSIHAN', 1)],
        'K5_OPS_MUTU': [(E + 'POOL_MUTU', 1)], 'K5_OPS_ASURANSI': [(E + 'POOL_ASURANSI', 1)], 'IDLE': [(E + 'IDLE', 1), (W + 'IDLE', 1)],
        'K17_BEBAN_PEML_PERIODIK': [(E + 'TAMBAH_PROVISI', 1)], 'K17_BEBAN_AKRESI_PROVISI': [(E + 'AKRESI_PROVISI', 1)], 'K17_BEBAN_DENDA': [(E + 'BEBAN_DENDA', 1)],
        'ARM_PDPT_KLAIM': [(W + 'KLAIM_PULIH', -1)], 'ARM_BBM': [(W + 'BEBAN_BBM', 1)], 'ARM_BAHAN_AWAT': [(W + 'BEBAN_BAHAN_AWAT', 1)], 'ARM_SERVIS': [(W + 'BEBAN_SERVIS', 1)],
        'ARM_DARURAT': [(W + 'DARURAT', 1)], 'ARM_UJ': [(W + 'BEBAN_UJ', 1)], 'ARM_RUTE': [(W + 'BEBAN_RUTE', 1)], 'ARM_SEWA_VENDOR': [(W + 'SEWA_VENDOR', 1)],
        'ARM_AMORT_DOCKING': [(W + 'DOCKING_AMORT', 1)], 'ARM_PENY_UNIT': [(W + 'PENY_UNIT', 1)], 'OVH_ARM_ASURANSI': [(W + 'POOL_ASURANSI', 1)], 'OVH_ARM_IZIN': [(W + 'POOL_IZIN', 1)],
        'OVH_ARM_BENGKEL': [(W + 'POOL_BENGKEL', 1)], 'OVH_ARM_TELEMATIKA': [(W + 'POOL_TELEMATIKA', 1)], 'OVH_ARM_UTILITAS': [(W + 'POOL_UTILITAS', 1)], 'OVH_ARM_RT': [(W + 'POOL_RT', 1)],
        'KOMISI': [('L1.8.KOMISI', 1)], 'PROMOSI': [('L1.8.PROMOSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1), (W + 'LABA_LEPAS', -1)], 'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)],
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
               'PERS_BAHAN': (E + 'SALDO_BAHAN', 1), 'K5_ASET_KONTRAK': (E + 'ASET_KONTRAK', 1), 'K5_JAMINAN': (E + 'SALDO_DEPOSIT', -1),
               'K5_UTANG_PUNGUT': (E + 'SALDO_PUNGUT', -1), 'K17_PROVISI_PEML': (E + 'SALDO_PROVISI', -1), 'ARM_PERS_OPS': (W + 'SALDO_BAHAN', 1),
               'ARM_UM_OPS': (W + 'KASBON_SALDO', 1), 'ARM_PIUTANG_KLAIM': (W + 'PIUTANG_KLAIM', 1), 'ARM_DOCKING': (W + 'DOCKING_SALDO', 1), 'ARM_ASET_UNIT': (W + 'ASET_UNIT_SALDO', 1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C) - tot(E + 'SALDO_MUKA', t)
        out[('LAIN_LAIN', t)] -= cum(E + 'PDPT_DEPOSIT', t)
        out[('KAS_DIBATASI_LAIN', t)] = v('L1.12.KAS_DIBATASI_LAIN', t)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-62/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-62/tb_akhir.csv', encoding='utf-8'))}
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
