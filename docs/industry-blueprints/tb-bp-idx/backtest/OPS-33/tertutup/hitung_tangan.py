"""Hitung tangan OPS-33 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin yang
SUDAH dibuat mandor di /tmp/s7/f/OPS-33. Mesin hitung TIDAK dijalankan dan registry tidak dibaca. Fraction, tanpa pembulatan.
hitung(M) menerima himpunan bendera mutasi (bukti_mutasi.py). Kerangka lapis umum dari PRD-47/tertutup/hitung_tangan.py."""
import csv
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-33/'
MAS = D + 'masukan'
OUT = '/tmp/s7/f/OPS-33'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
PER = rd(MAS + '/periode.csv'); T = [r['periode'] for r in PER]; DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in rd(MAS + '/anggota.csv'):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        k_, v_ = r['atribut'].split('=', 1); ATR[(r['anggota'], k_)] = v_
P1, S1, G1, R1 = (ANG[(x, 'E1')] for x in 'psgr')
P2, C2, S2, M2, J2, G2 = (ANG[(x, 'E2')] for x in 'pcsmjg')
T5, M5, J5, G5 = (ANG[(x, 'E5')] for x in 'tmjg')
CL, K, A, L_, FAS, DEPT = (ANG[(x, 'L1')] for x in ('c', 'k', 'a', 'l', 'f', 'd'))
DIN, TA, DLV, DAP = 'dine-in', 'take-away', 'delivery online', 'dapur outlet'
PREP = 'persiapan dapur sentral'
SEWA = L_[0]
X = 'L3.OPS33.'


def pidx(s): return frozenset(tuple(x.split('=', 1)) for x in s.split('|')) if s else frozenset()
ISI = {}
for r in rd(MAS + '/isian.csv'): ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']
def raw(i, bln='*', /, **ix):
    d = ISI.get(i, {}).get(frozenset(ix.items()))
    return None if d is None else d.get(bln, d.get('*'))
def v(i, bln='*', /, **ix):
    x = raw(i, bln, **ix); return F(0) if x in (None, '') else F(x)
def txt(i, bln='*', /, **ix): return raw(i, bln, **ix) or ''
SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in rd(MAS + '/saldo_awal.csv')}
def sa(i, **ix): return SA.get((i, frozenset(ix.items())), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[min(i + 1, len(T) - 1)]


def hitung(M=frozenset()):
    R, TB = {}, {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    II, IU = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); II[t], IU[t] = a_, b_
    def sk(n, t): return 1 + v('L1.17.SKEN_' + n, t)

    # ---------- E5: kursi, cover (K-210 dst)
    CV, CAP5, U5 = {}, {}, {}
    for t in T:
        CV[t], kap, u5 = {}, {}, {}
        for z in T5:
            u = v(X + 'KURSI', t, t=z) - (0 if 'kursi tutup diabaikan' in M else v(X + 'KURSI_TUTUP', t, t=z))
            hj = DAYS[t] - (0 if 'hari tutup diabaikan' in M else v(X + 'HARI_TUTUP_OUTLET', t, t=z))
            put_ = v(X + 'JAM_BUKA', t, t=z) / (1 if 'putaran tanpa jam duduk' in M else v(X + 'JAM_DUDUK', t, t=z))
            kap[z] = u * hj * put_; u5[z] = u
            per = v(X + 'TRANSAKSI_DINE_IN', t, t=z) * v(X + 'COVER_PER_TX', t, t=z) * sk('VOL', t)
            CV[t][z] = per * min(F(1), kap[z] / per if per else F(0))
            put('L3.OPS33.PERMINTAAN_COVER', f't={z}', t, per / sk('VOL', t)); put('L3.OPS33.PUTARAN_KURSI', f't={z}', t, put_)
            put('L2.E5.KAP_BULAN', f't={z}', t, kap[z]); put('L2.E5.TERJUAL', f't={z}|c={DIN}', t, CV[t][z])
            put('L2.E5.UNIT_TERSEDIA', f't={z}', t, u); put('L2.E5.OKUPANSI', f't={z}', t, CV[t][z] / kap[z])
        ok = sum(CV[t].values()) / sum(kap.values()); on = v(X + 'OKUPANSI_NORMAL_KURSI', t)
        fs = ok / on if 'serap ruang makan tanpa batas' in M else min(F(1), ok / on)
        CAP5[t] = dict(kap=kap, ok=ok, fs=fs); U5[t] = u5
        put('L2.E5.OKUPANSI_TOTAL', '', t, ok); put('L2.E5.FAKTOR_SERAP', '', t, fs)

    # ---------- E2: volume, produksi, stasiun (K-110 dst)
    VOL, PR, C_2 = {}, {}, {}
    REJ = {(p, s): v(X + 'LOSS_PREP_PCT', '*', p=p) if s == PREP else F(0) for p in P2 for s in S2}
    for t in T:
        VOL[t] = {}
        for p in P2:
            d = {DIN: sum(CV[t].values()) * v(X + 'PORSI_PER_COVER', t, p=p) / sk('VOL', t),
                 TA: v(X + 'TRANSAKSI_TAKE_AWAY', t) * v(X + 'PORSI_TX_TA', t, p=p),
                 DLV: v(X + 'TRANSAKSI_DELIVERY', t) * v(X + 'PORSI_TX_DLV', t, p=p)}
            put('L3.OPS33.VOL_DINE_IN', f'p={p}', t, d[DIN]); put('L3.OPS33.VOL_TAKE_AWAY', f'p={p}', t, d[TA]); put('L3.OPS33.VOL_DELIVERY', f'p={p}', t, d[DLV])
            for c in C2: VOL[t][(p, c)] = d[c] * sk('VOL', t); put('L2.E2.VOL_JUAL_BP', f'p={p}|c={c}', t, VOL[t][(p, c)])
        PR[t] = {}
        for p in P2:
            pr = sum(VOL[t][(p, c)] for c in C2)
            ui, uo = {}, {}
            for n, s in enumerate(S2):
                f = F(1)
                for s2 in S2[n:]: f *= 1 - REJ[(p, s2)]
                ui[s] = pr / f; uo[s] = ui[s] * (1 - REJ[(p, s)])
                put('L2.E2.INPUT_STASIUN', f'p={p}|s={s}', t, ui[s]); put('L2.E2.OUTPUT_STASIUN', f'p={p}|s={s}', t, uo[s])
            PR[t][p] = dict(prod=pr, ui=ui, uo=uo, inp=ui[S2[0]]); put('L2.E2.VOL_PROD', f'p={p}', t, pr); put('L2.E2.INPUT_UNIT', f'p={p}', t, ui[S2[0]])
        ut = {}
        for s in S2:
            av = HK[t] * v(X + 'SHIFT_DAPUR', t, s=s) * v(X + 'JAM_SHIFT_DAPUR', t, s=s) * v(X + 'LINI_STASIUN', t, s=s) * (1 - v(X + 'HENTI_STASIUN', t, s=s))
            jm = sum(PR[t][p]['ui'][s] * v('L2.E2.JAM_MESIN_UNIT', t, p=p, s=s) for p in P2); ut[s] = jm / av if av else F(0)
            put('L2.E2.JAM_TERSEDIA', f's={s}', t, av); put('L2.E2.UTILISASI', f's={s}', t, ut[s])
        um = max(ut.values()); fs = min(F(1), um / v(X + 'UTIL_NORMAL_DAPUR', t))
        jo = {p: sum(PR[t][p]['ui'][s] * v(X + 'JAM_KRU_PORSI', t, p=p, s=s) for s in S2) for p in P2}
        jm = {p: sum(PR[t][p]['ui'][s] * v('L2.E2.JAM_MESIN_UNIT', t, p=p, s=s) for s in S2) for p in P2}
        C_2[t] = dict(um=um, fs=fs, jo=jo, jm=jm)
        put('L2.E2.UTIL_PENENTU', '', t, um); put('L2.E2.FAKTOR_SERAP', '', t, fs)
        for p in P2: put('L2.E2.JAM_ORANG_P', f'p={p}', t, jo[p]); put('L2.E2.JAM_MESIN_P', f'p={p}', t, jm[p])
    # bahan dapur, satuan (rupiah sesudah gudang)
    USE = {t: {(p, m): PR[t][p]['inp'] * v(X + 'GRAMASI', t, p=p, m=m) * (1 + (0 if 'tanpa porsi berlebih' in M else v(X + 'OVERPORSI_PCT', t, m=m))) for p in P2 for m in M2} for t in T}
    UM = {t: {m: sum(USE[t][(p, m)] for p in P2) for m in M2} for t in T}
    B2 = {t: {} for t in T}
    for m in M2:
        q = sa('L2.E2.STOK_UNIT', m=m)
        for i, t in enumerate(T):
            tg = UM[nxt(i)][m] * v('L2.E2.DIO_BAHAN', t, m=m) / DAYS[t]; be = max(F(0), UM[t][m] + tg - q)
            B2[t][m] = dict(q0=q, beli=be); q = q + be - UM[t][m]
            put('L2.E2.PAKAI_M', f'm={m}', t, UM[t][m]); put('L2.E2.BELI_UNIT', f'm={m}', t, be); put('L2.E2.STOK_UNIT', f'm={m}', t, q)
            put('L2.E2.STOK_TARGET', f'm={m}', t, tg)

    # ---------- E1: kiriman, stok, harga transfer (K-10 dst)
    ASAL = {m: txt(X + 'PRODUK_ASAL', '*', m=m) for m in M2}; INT = {m for m in M2 if (ATR.get((m, X + 'ASAL_BAHAN')) or txt(X + 'ASAL_BAHAN', '*', m=m)) == 'INTERNAL'}
    KRM = {t: {p: sum((UM[t][m] if 'kiriman dari pemakaian' in M else B2[t][m]['beli']) for m in M2 if ASAL[m] == p) * v(X + 'PEMENUHAN_DAPUR', t, p=p) for p in P1} for t in T}
    E1 = {t: {} for t in T}
    for p in P1:
        q, s = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p)
        for i, t in enumerate(T):
            j = KRM[t][p]; hr = v(X + 'LEAD_TIME_BAHAN', t, p=p) + v(X + 'SIKLUS_PESAN_BAHAN', t, p=p) + (0 if 'target tanpa par level' in M else v(X + 'HARI_PAR_LEVEL', t, p=p))
            tg = KRM[nxt(i)][p] * hr / DAYS[t]; su = q * v(X + 'WASTE_PCT', t, p=p); ha = q * v(X + 'HAPUS_UMUR_PCT', t, p=p)
            tol = v(X + 'TOLAK_TERIMA_PCT', t, p=p); bu = max(F(0), j + (0 if 'kebutuhan tanpa dibuang' in M else ha) + su + tg - q)
            be = bu / (1 - tol); lay = be * (1 - tol); h = v(X + 'HARGA_BELI_KG', t, p=p) * sk('BAHAN', t)
            brp = be * h; kl = F(0) if 'klaim terima diabaikan' in M else be * tol * h
            cu = (s + brp - kl) / (q + lay) if q + lay else F(0)
            q1 = q + lay - j - su - ha; s1 = s + brp - kl - (j + su + ha) * cu
            E1[t][p] = dict(jual=j, be=be, brp=brp, cu=cu, q1=q1, s1=s1, hpp=j * cu, su=su * cu, ha=ha * cu, h=h, kl=kl)
            for n, x in (('STOK_TARGET', tg), ('BELI_UNIT', be), ('BELI_RP', brp), ('HPP_UNIT', cu), ('STOK_UNIT', q1), ('SALDO_DAGANG', s1), ('HPP_BARANG', j * cu),
                         ('SUSUT_RP', su * cu), ('AFKIR', ha * cu), ('VOL_JUAL_P', j), ('KLAIM_TERIMA_RP', kl), ('UNIT_SUSUT', su), ('UNIT_HAPUS', ha), ('HARGA_BELI', h)):
                put('L2.E1.' + n, f'p={p}', t, x)
            put('L3.OPS33.KIRIM_KE_DAPUR', f'p={p}', t, sum((UM[t][m] if 'kiriman dari pemakaian' in M else B2[t][m]['beli']) for m in M2 if ASAL[m] == p) / sk('VOL', t))
            put('L3.OPS33.HARGA_JUAL_TRANSFER', f'p={p}', t, (h if 'harga jual transfer = harga beli' in M else cu) / sk('HARGA', t))
            q, s = q1, s1
    CP1 = {}
    for t in T:
        ua = {(p, s): E1[t][p]['be'] * v('L2.E1.BOBOT_MASUK', t, s=s) + E1[t][p]['jual'] * v('L2.E1.BOBOT_KELUAR', t, s=s) for p in P1 for s in S1}
        ut = {}
        for s in S1:
            av = HK[t] * v('L2.E1.SHIFT', t, s=s) * v('L2.E1.JAM_SHIFT', t, s=s) * v('L2.E1.LINI', t, s=s) * (1 - v('L2.E1.HENTI_PCT', t, s=s))
            jm = sum(ua[(p, s)] * v('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P1); jo = sum(ua[(p, s)] * v('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for p in P1)
            joa = v('L2.E1.ORANG_PER_LINI', t, s=s) * v('L2.E1.LINI', t, s=s) * v('L2.E1.SHIFT', t, s=s) * v('L2.E1.JAM_SHIFT', t, s=s) * HK[t]
            ut[s] = max(jm / av, sum(ua[(p, s)] for p in P1) / (av * v('L2.E1.KAP_JAM', t, s=s)), jo / joa)
            put('L2.E1.UTILISASI', f's={s}', t, ut[s]); put('L2.E1.JAM_ORANG', f's={s}', t, jo)
            for p in P1: put('L2.E1.UNIT_AKTIVITAS', f'p={p}|s={s}', t, ua[(p, s)])
        ur = sum(E1[t][p]['q1'] * v('L2.E1.RUANG_UNIT', t, p=p) for p in P1) / v('L2.E1.KAP_RUANG', t)
        fs = min(F(1), max(max(ut.values()), ur) / v(X + 'UTIL_NORMAL_GUDANG', t))
        CP1[t] = dict(fs=fs, jo={p: sum(ua[(p, s)] * v('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s) for s in S1) for p in P1}, jm={p: sum(ua[(p, s)] * v('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for s in S1) for p in P1})
        put('L2.E1.FAKTOR_SERAP', '', t, fs); put('L2.E1.UTIL_PENENTU', '', t, max(ut.values())); put('L2.E1.UTIL_RUANG', '', t, ur)
    # rupiah bahan dapur: harga bahan INTERNAL = biaya rata-rata gudang bulan yang sama
    for m in M2:
        s = sa('L2.E2.SALDO_BAHAN', m=m)
        for t in T:
            h0 = E1[t][ASAL[m]]['cu'] if m in INT and ASAL[m] else (F(0) if m in INT else v('L2.E2.HARGA_LOKAL', t, m=m) * sk('BAHAN', t))
            if m in INT and 'harga transfer dapur = harga beli gudang' in M: h0 = E1[t][ASAL[m]]['h']
            put('L3.OPS33.HARGA_TRANSFER', f'm={m}', t, E1[t][ASAL[m]]['cu'] / sk('BAHAN', t) if ASAL[m] else F(0))
            b = B2[t][m]; brp = b['beli'] * h0; den = b['q0'] + b['beli']; av = (s + brp) / den if den else F(0); s = s + brp - UM[t][m] * av
            b.update(brp=brp, avg=av, ev=s, h=h0)
            for n, x in (('BELI_RP', brp), ('HARGA_RATA', av), ('SALDO_BAHAN', s), ('HARGA_BAHAN', h0), ('PAKAI_RP', UM[t][m] * av)): put('L2.E2.' + n, f'm={m}', t, x)

    # ---------- lapis umum: aset, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = ATR.get((a, 'L1.11.TUJUAN')) or txt('L1.11.TUJUAN', '*', a=a); umur = v('L1.11.UMUR', '*', a=a); sis = v('L1.11.NILAI_SISA', '*', a=a)
        tgl = txt('L1.11.TGL', '*', a=a); siap = txt('L1.11.BULAN_SIAP', '*', a=a); lep = txt('L1.11.BULAN_LEPAS', '*', a=a)
        h, ak, adp = v('L1.11.HARGA_AWAL', '*', a=a), v('L1.11.AKUM_AWAL', '*', a=a), sa('L1.11.ADP', a=a)
        for t in T:
            d = dict(capex=v('L1.11.CAPEX', t, a=a), peny=F(0), hasil=F(0), laba=F(0), tuj=tuj); adp += d['capex']
            if siap == t: h += adp; adp = F(0)
            if lep == t: d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a); d['laba'] = d['hasil'] - (h - ak); h = ak = F(0)
            elif h > 0 and mi(tgl or siap) <= mi(t) < mi(tgl or siap) + int(umur): d['peny'] = (h - sis) / umur; ak += d['peny']
            d.update(h=h, ak=ak, adp=adp); FA[t][a] = d
    LS = {}; mul = txt('L1.12.MULAI_SEWA', '*', l=SEWA); masa = int(v('L1.12.MASA_SEWA', '*', l=SEWA)); rs = v('L1.12.DISKONTO', '*', l=SEWA) / 12
    b0 = v('L1.12.BAYAR_SEWA', mul, l=SEWA); PV = b0 * (1 - (1 + rs) ** (-masa)) / rs * (1 + rs); li = ro = F(0)
    for t in T:
        d = dict(bunga=li * rs, bayar=F(0), peny=F(0))
        if t == mul: li += PV; ro += PV
        if mi(t) >= mi(mul): d['bayar'] = v('L1.12.BAYAR_SEWA', t, l=SEWA); d['peny'] = PV / masa
        li += d['bunga'] - d['bayar']; ro -= d['peny']; d.update(liab=li, rou=ro, pokok=d['bayar'] - d['bunga']); LS[t] = d
    PP = {}; pre0 = pre = sis0 = sa('L1.12.PREPAID_SALDO')
    for t in T:
        mm = v('L1.12.MASA_MANFAAT', t); c0 = min(pre0 / (v('L1.12.SISA_MASA_AWAL', t) or mm), sis0); sis0 -= c0; am = c0
        for t2 in T:
            b = v('L1.12.PREPAID_BAYAR', t2)
            if b and mi(t2) <= mi(t) < mi(t2) + int(v('L1.12.MASA_MANFAAT', t2)): am += b / v('L1.12.MASA_MANFAAT', t2)
        by = v('L1.12.PREPAID_BAYAR', t); pre += by - am; PP[t] = dict(amort=am, akhir=pre)
    PENY = {(t, u): sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) for t in T for u in ('PABRIK', 'JUAL', 'UMUM')}
    for t in T: PENY[(t, 'ROU')] = LS[t]['peny']

    # ---------- SDM (semua basis upah BULANAN: tanpa upah harian)
    SD = {t: {} for t in T}
    for k in K:
        th, bo = sa('L1.9.UTANG_THR', k=k), sa('L1.9.UTANG_BONUS', k=k)
        for t in T:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k); das = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IU[t] * sk('UPAH', t)
            gaji = hc * das * (1 + v('L1.9.LEMBUR_PCT', t, k=k)); thr = hc * das * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * das * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            bp = {}
            for g in ('KES', 'JHT', 'JKK', 'JKM', 'JP'):
                bt = v('L1.9.BATAS_' + g, t); bp[g] = hc * (min(das, bt) if bt else das) * v('L1.9.TARIF_' + g, t)
            th += thr; bo += bon
            if int(t[-2:]) == v('L1.9.BULAN_THR', t): th = F(0)
            if int(t[-2:]) == v('L1.9.BULAN_BONUS', t): bo = F(0)
            tot = gaji + thr + bon + sum(bp.values())
            SD[t][k] = dict(gaji=gaji, thr=thr, bon=bon, bp=bp, tot=tot, ug=gaji * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=sum(bp.values()) * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t], th=th, bo=bo)
            put('L1.9.BIAYA_SDM', f'k={k}', t, tot)

    # ---------- pool, upah langsung, beban pokok per engine
    def pools(t, eng, porsi, dasar, nm, G, bas, fs, obj, var_id):
        pl = [SD[t]['TIDAK_LANGSUNG']['tot'] * porsi, SD[t]['STAF_PABRIK']['tot'] * porsi,
              (PENY[(t, 'PABRIK')] + (0 if 'penyusutan hak guna tidak ke dapur' in M and eng == 'E2' else PENY[(t, 'ROU')])) * porsi]
        for n, d in zip(nm, dasar): pl.append(d * II[t] * (sk('ENERGI', t) if n == 'LISTRIK' else 1))
        var = [pl[g] * v(var_id, t, g=G[g]) for g in range(10)]; tet = [a - b for a, b in zip(pl, var)]; ser = [x * fs for x in tet]
        idle = sum(tet) - sum(ser); al = {o: F(0) for o in obj}
        for g in range(10):
            sb = sum(bas[g].values())
            for o in obj: al[o] += (var[g] + ser[g]) * bas[g][o] / sb
            put(f'L2.{eng}.POOL_NILAI', f'g={G[g]}', t, pl[g]); put(f'L2.{eng}.POOL_VAR', f'g={G[g]}', t, var[g])
        put(f'L2.{eng}.IDLE', '', t, idle); put(f'L2.{eng}.POOL_TUNAI', '', t, sum(pl[3:]))
        return pl, idle, al
    N1 = ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI_STOK']
    N2 = ['LISTRIK', 'AIR', 'PEML_MESIN', 'PEML_BANG', 'RT_PABRIK', 'MUTU', 'ASURANSI_PABRIK']
    N5 = ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI']
    E1X, E2X, E5X = {}, {}, {}
    sf = {p: sa('L2.E2.SALDO_JADI', p=p) for p in P2}
    q5, s5 = sa('L2.E5.STOK_UNIT', m=M5[0]), sa('L2.E5.SALDO_BAHAN', m=M5[0])
    P5 = {t: sum(CV[t][z] * v(X + 'PAKAI_PERLENGKAPAN', t, t=z) for z in T5) for t in T}
    for i, t in enumerate(T):
        Lg = SD[t]['LANGSUNG']['tot']
        # E1
        pb = v(X + 'PORSI_BERSAMA_GUDANG', t); cp = CP1[t]
        ds = [v(X + 'LISTRIK_RUANG_DINGIN', t), v('L2.E1.POOL_AIR_DASAR', t), v(X + 'PEML_PENDINGIN', t), v('L2.E1.POOL_PEML_BANG_DASAR', t), v(X + 'KEAMANAN_GUDANG', t), v(X + 'MUTU_OPNAME', t), v(X + 'ASURANSI_STOK', t)]
        lu = {p: v('L2.E1.LUAS_PRODUK', t, p=p) for p in P1}; vj = {p: E1[t][p]['jual'] for p in P1}
        pl, idle, al = pools(t, 'E1', pb, ds, N1, G1, [cp['jo'], cp['jo'], cp['jm'], cp['jm'], cp['jm'], cp['jm'], lu, lu, vj, lu], cp['fs'], P1, 'L2.E1.POOL_VAR_PCT')
        up = {p: Lg * (1 if 'upah gudang tanpa porsi' in M else pb) * cp['jo'][p] / sum(cp['jo'].values()) for p in P1}
        for p in P1:
            for n, x in (('OVH_PRODUK', al[p]), ('UPAH_PRODUK', up[p]), ('BIAYA_LAYAN', al[p] + up[p])): put('L2.E1.' + n, f'p={p}', t, x)
        S_ = lambda k: sum(E1[t][p][k] for p in P1)
        jt = S_('brp') if 0 else sum(E1[t][p]['jual'] * (E1[t][p]['h'] if 'harga jual transfer = harga beli' in M else E1[t][p]['cu']) for p in P1)
        hp = S_('hpp') + S_('su') + S_('ha') + sum(al.values()) + sum(up.values()) + idle
        E1X[t] = dict(net=jt, hpp=hp, beli=S_('brp'), pers=S_('s1'), ovh=sum(pl[3:]), idle=idle, pool=pl)
        put('L2.E1.IF_PDPT_INTERNAL', '', t, jt); put('L2.E1.IF_HPP', '', t, hp)
        for p in P1: put('L2.E1.PDPT_NETO', f'p={p}|c={DAP}', t, E1[t][p]['jual'] * E1[t][p]['cu'] if 'harga jual transfer = harga beli' not in M else E1[t][p]['jual'] * E1[t][p]['h'])
        # E2
        pb = v(X + 'PORSI_BERSAMA_DAPUR', t); cp = C_2[t]
        en = {p: sum(PR[t][p]['ui' if 'energi dari porsi masuk' in M else 'uo'][s] * v(X + 'ENERGI_PORSI', t, p=p, s=s, j=j) * v(X + 'HARGA_ENERGI_DAPUR', t, j=j) for s in S2 for j in J2) * II[t] * sk('ENERGI', t) for p in P2}
        ds = [v('L2.E2.POOL_LISTRIK_DASAR', t), v(X + 'AIR_DAPUR', t), v(X + 'PEML_ALAT_DAPUR', t), v('L2.E2.POOL_PEML_BANG_DASAR', t), v('L2.E2.POOL_RT_PABRIK_DASAR', t), v(X + 'MUTU_HIGIENE', t), v('L2.E2.POOL_ASURANSI_PABRIK_DASAR', t)]
        lu = {p: v('L2.E2.LUAS_PRODUK', t, p=p) for p in P2}; vp = {p: PR[t][p]['prod'] for p in P2}
        pl, idle, al = pools(t, 'E2', pb, ds, N2, G2, [cp['jo'], cp['jo'], cp['jm'], cp['jm'], cp['jm'], cp['jm'], lu, cp['jo'], vp, cp['jm']], cp['fs'], P2, 'L2.E2.POOL_VAR_PCT')
        hp = {}
        for p in P2:
            bh = sum(USE[t][(p, m)] * B2[t][m]['avg'] for m in M2); up = Lg * (1 if 'upah dapur tanpa porsi' in M else pb) * cp['jo'][p] / sum(cp['jo'].values())
            kv = up + (0 if 'konversi tanpa energi' in M else en[p]) + al[p]; bi = bh + kv; hp[p] = bi; put('L2.E2.BIAYA_KONVERSI', f'p={p}', t, kv)
            for n, x in (('UPAH_PRODUK', up), ('ENERGI', en[p]), ('OVH_PRODUK', al[p]), ('BIAYA_PROD', bi), ('HPP', bi), ('HPP_UNIT', bi / vp[p]), ('BIAYA_SELESAI', bi)): put('L2.E2.' + n, f'p={p}', t, x)
        net, kot, dis, ret = {}, F(0), F(0), F(0)
        for p in P2:
            for c in C2:
                kt = VOL[t][(p, c)] * v(X + 'HARGA_MENU', t, p=p, c=c) * sk('HARGA', t); dd = kt * v(X + 'DISKON_PROMO_PCT', t, p=p, c=c); rr = (kt - dd) * v(X + 'VOID_PCT', t, p=p, c=c)
                net[(p, c)] = kt - dd - rr; kot += kt; dis += dd; ret += rr
                for n, x in (('PDPT_KOTOR', kt), ('DISKON', dd), ('RETUR', rr), ('PDPT_NETO', kt - dd - rr)): put('L2.E2.' + n, f'p={p}|c={c}', t, x)
        netc = {c: sum(net[(p, c)] for p in P2) for c in C2}
        kom = (netc[DLV] if 'komisi dari harga bruto' not in M else sum(VOL[t][(p, DLV)] * v(X + 'HARGA_MENU', t, p=p, c=DLV) for p in P2)) * v(X + 'KOMISI_PLATFORM_PCT', t)
        put('L3.OPS33.KOMISI_PLATFORM', '', t, kom); put('L2.E2.IF_HPP', '', t, sum(hp.values()) + idle)
        E2X[t] = dict(netc=netc, kot=kot, dis=dis, ret=ret, hpp=sum(hp.values()) + idle, hpr=sum(hp.values()), beli=sum(B2[t][m]['brp'] for m in M2), pers=sum(B2[t][m]['ev'] for m in M2),
                      kv=sum(R[('L2.E2.BIAYA_KONVERSI', f'p={p}')][t] for p in P2), ovh=sum(pl[3:]) + sum(en.values()), en=sum(en.values()), bj=kom, idle=idle, pool=pl)
        # E5
        pb = v(X + 'PORSI_BERSAMA_RUANG_MAKAN', t); jo = {z: CV[t][z] * v('L2.E5.JAM_ORANG_UNIT', t, t=z) for z in T5}; jm = {z: CV[t][z] * v('L2.E5.JAM_ALAT_UNIT', t, t=z) for z in T5}
        lu = {z: U5[t][z] * v('L2.E5.LUAS_UNIT', t, t=z) for z in T5}
        tg = P5[nxt(i)] * v('L2.E5.DIO_BAHAN', t, m=M5[0]) / DAYS[t]; be = max(F(0), P5[t] + tg - q5); brp = be * v(X + 'HARGA_PERLENGKAPAN', t) * sk('BAHAN', t)
        av = (s5 + brp) / (q5 + be); s5 = s5 + brp - P5[t] * av; q5 = q5 + be - P5[t]
        for n, x in (('BELI_RP', brp), ('SALDO_BAHAN', s5), ('PAKAI_M', P5[t]), ('BELI_UNIT', be)): put('L2.E5.' + n, f'm={M5[0]}', t, x)
        en = {z: CV[t][z] * sum(v('L2.E5.ENERGI_UNIT', t, t=z, j=j) * v('L2.E5.HARGA_ENERGI', t, j=j) for j in J5) * (1 if 'energi ruang makan tanpa indeks' in M else II[t]) * sk('ENERGI', t) for z in T5}
        ds = [v(X + 'LISTRIK_RUANG_MAKAN', t), v(X + 'AIR_RUANG_MAKAN', t), v('L2.E5.POOL_PEML_ALAT_DASAR', t), v(X + 'PEML_RUANG_MAKAN', t), v(X + 'KEBERSIHAN_RUANG', t), v('L2.E5.POOL_MUTU_DASAR', t), v('L2.E5.POOL_ASURANSI_DASAR', t)]
        pl, idle, al = pools(t, 'E5', pb, ds, N5, G5, [jo, jo, jm, jm, CV[t], jm, lu, lu, CV[t], jm], CAP5[t]['fs'], T5, 'L2.E5.POOL_VAR_PCT')
        hz, nt = {}, F(0); a5 = F(0) if 'perlengkapan tidak dibebankan' in M else av
        for z in T5:
            ub = jm if 'upah ruang makan menurut jam alat' in M else jo
            up = Lg * (1 if 'upah ruang makan tanpa porsi' in M else pb) * ub[z] / sum(ub.values()); hz[z] = CV[t][z] * v(X + 'PAKAI_PERLENGKAPAN', t, t=z) * a5 + up + en[z] + al[z]
            nn = CV[t][z] * v(X + 'BIAYA_LAYANAN_COVER', t, t=z) * sk('HARGA', t); nt += nn
            for n, x in (('UPAH_T', up), ('ENERGI_T', en[z]), ('OVH_T', al[z]), ('HPP_T', hz[z]), ('JAM_ORANG_T', jo[z])): put('L2.E5.' + n, f't={z}', t, x)
            put('L2.E5.PDPT_NETO', f't={z}|c={DIN}', t, nn)
        put('L2.E5.IF_HPP', '', t, sum(hz.values()) + idle)
        E5X[t] = dict(net=nt, hpp=sum(hz.values()) + idle, beli=brp, pers=s5, ovh=sum(pl[3:]) + sum(en.values()), en=sum(en.values()), idle=idle, pool=pl, bhn=P5[t] * a5)

    # ---------- lapis umum: laporan
    TP = v('L1.13.TARIF_PPN'); PM = v('L1.13.PORSI_PPN_MASUKAN'); TH = v('L1.13.TARIF_PPH')
    GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
    KI, RK = FAS
    ck = {c: sa('L1.14.CKPN_SALDO', c=c) for c in CL}; kas, ppn, pph, ki, rk, sl, ptg = (sa('L1.15.KAS'), sa('L1.13.SALDO_PPN'), sa('L1.13.UTANG_PPH'), sa('L1.12.PINJAMAN', f=KI), sa('L1.12.PINJAMAN', f=RK), sa('L1.13.SALDO_LABA'), sa('L1.13.PAJAK_TANGGUHAN_SALDO'))
    imb = sa('L1.9.LIAB_IMBALAN'); cl = ckr = pyl = F(0)
    mka = TB0['PIUTANG'] + TB0['CKPN'] + TB0['PERS_DAGANG'] + TB0['PERS_BAHAN'] + TB0['PREPAID']
    mkl = -sum(TB0[a] for a in ('UTANG_USAHA', 'UTANG_LAIN', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'LIAB_IMBALAN', 'UTANG_PPH', 'UTANG_PPN'))
    cum = {}
    def ak(a, t, x): cum[a] = cum.get(a, F(0)) + x; TB[(a, t)] = cum[a]
    def sal(a, t, x): TB[(a, t)] = x
    for t in T:
        Dd = DAYS[t]; e1, e2, e5 = E1X[t], E2X[t], E5X[t]; pin = e1['net']
        net = {c: e2['netc'].get(c, F(0)) for c in CL}; net[DIN] += e5['net']; net[DAP] = e1['net']
        dt = dict(net); dt[DAP] = net[DAP] * (1 - v(X + 'PORSI_TRANSFER_DAPUR', t))
        pend = sum(net.values()) - pin - (e5['net'] if 'biaya layanan tidak masuk pendapatan' in M else 0)
        hpp = e1['hpp'] + e2['hpp'] + e5['hpp'] - (0 if 'internal tidak dieliminasi dari beban pokok' in M else pin)
        pro = v('L1.8.PROMOSI_DASAR', t) * II[t]; lis = sum(v('L1.8.LISTING', t, c=c) for c in CL)
        pi = {c: dt[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TP) * v('L1.14.DSO', t, c=c) / Dd for c in CL}; c1 = {c: pi[c] * v('L1.14.CKPN_PCT', t, c=c) for c in CL}
        bck = sum(c1.values()) - sum(ck.values()); ck = c1
        bj = pro + lis + SD[t]['JUAL']['tot'] + PENY[(t, 'JUAL')] + bck + e2['bj']
        gad = {g: sum(v(f'L1.10.{g}_DASAR', t, d=d) for d in DEPT) * II[t] for g in GA}; ga = sum(gad.values())
        bu = ga + SD[t]['UMUM']['tot'] + PENY[(t, 'UMUM')] + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort']
        ll = sum(FA[t][a]['laba'] for a in A); lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t); ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + LS[t]['peny']; bb = ki * v('L1.12.BUNGA_PCT', t, f=KI) / 12 + rk * v('L1.12.BUNGA_PCT', t, f=RK) / 12
        keu = bb + LS[t]['bunga'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu; cl += lsp; ckr += v('L1.13.KOREKSI', t)
        py = max(F(0), cl + ckr - v('L1.13.RUGI_FISKAL_AWAL', t)) * TH; ph = py - pyl; pyl = py
        pt1 = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = ptg - pt1; ptg = pt1; lb = lsp - ph - ptb
        pk = sum(dt[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in CL) * TP; ov = e1['ovh'] + e2['ovh'] + e5['ovh']
        bbr = e1['beli'] + e2['beli'] + e5['beli'] - pin; dl = ga + ov + pro + lis + e2['bj']; cx = sum(FA[t][a]['capex'] for a in A)
        pm = (bbr + (pin if 'PPN masukan tanpa eliminasi' in M else 0) + dl + cx) * TP * PM; st = max(F(0), ppn); ppn = ppn + pk - pm - st
        pph += ph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = (bbr + (pin if 'utang bahan tanpa eliminasi' in M else 0)) * (1 + TP * PM) * v('L1.14.DPO_BAHAN', t) / Dd; ul = dl * (1 + TP * PM) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (ga + ov) * v('L1.12.HARI_AKRUAL', t) / Dd; imb += v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t)
        a1 = sum(pi.values()) - sum(ck.values()) + e1['pers'] + e2['pers'] + e5['pers'] + PP[t]['akhir']
        l1 = ub + ul + akr + sum(SD[t][k][x] for k in K for x in ('th', 'ug', 'ub', 'bo')) + imb + pph + ppn
        op = lb + peny + ptb - ll - (a1 - mka) + (l1 - mkl); mka, mkl = a1, l1
        inv = sum(FA[t][a]['hasil'] for a in A) - cx; dv = v('L1.13.DIVIDEN', t); f0 = v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI) - LS[t]['pokok'] - dv
        kp = kas + op + inv + f0; km = v('L1.12.KAS_MIN', t); rv = min(km - kp, v('L1.12.PLAFON', t, f=RK) - rk) if kp < km else -min(kp - km, rk)
        kas = kp + rv; ki += v('L1.12.CAIR', t, f=KI) - v('L1.12.ANGSURAN', t, f=KI); rk += rv; sl += lb - dv
        fa = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A); md = sa('L1.13.MODAL')
        for n, y in dict(PENDAPATAN=pend, HPP=hpp, LABA_KOTOR=pend - hpp, BEBAN_JUAL=bj, BEBAN_UMUM=bu, LAIN=lain, EBIT=ebit, PENY_TOTAL=peny, EBITDA=ebit + peny, KEUANGAN=keu, LSP=lsp,
                         LABA_BERSIH=lb, LABA_KOMPREHENSIF=lb, KAS=kas, MK_ASET=mka, MK_LIAB=mkl, TOTAL_ASET=kas + mka + fa + LS[t]['rou'] + ptg, TOTAL_LIAB=mkl + ki + rk + LS[t]['liab'], EKUITAS=md + sl,
                         AK_OPERASI=op, AK_INVESTASI=inv, AK_PENDANAAN_DASAR=f0, AK_PENDANAAN=f0 + rv, ARUS_KAS_BERSIH=op + inv + f0 + rv).items(): put('L1.15.' + n, '', t, y)
        for n, y in dict(PPH_YTD=py, PPH=ph, PAJAK_TANGGUHAN=ptb, UTANG_PPH=pph, PPH_FINAL=F(0), SALDO_PPH_FINAL=F(0), PPN_KELUARAN=pk, DASAR_BELI_LAIN=dl, PPN_MASUKAN=pm, SETOR_PPN=st, SALDO_PPN=ppn,
                         OCI_UKUR_ULANG=F(0), OCI_LINDUNG=F(0), OCI=F(0), AKUM_OCI=F(0), MODAL=md, SALDO_LABA=sl).items(): put('L1.13.' + n, '', t, y)
        put('L2.IF.PDPT_INTERNAL', '', t, pin)
        # akun TB (O.2)
        for g in GA: ak('GA_' + g, t, gad[g])
        for n, y in dict(PENJ_DAGANG=-e1['net'], PENJUALAN=-(e2['kot'] + e5['net']), POTONGAN=e2['dis'], RETUR=e2['ret'], HPP=sum(E1[t][p]['hpp'] for p in P1) + e2['hpr'] + e5['bhn'], BIAYA_DISERAP=-e2['kv'],
                         SUSUT_SELISIH=sum(E1[t][p]['su'] for p in P1), AFKIR=sum(E1[t][p]['ha'] for p in P1), IDLE=e1['idle'] + e2['idle'] + e5['idle'], ENERGI=e2['en'] + e5['en'], JUAL_KHUSUS=e2['bj'],
                         PROMOSI=pro, LISTING=lis, CKPN_BEBAN=bck, IMBALAN=v('L1.9.IMBALAN_KERJA', t), AMORT_PREPAID=PP[t]['amort'], PENY=peny - LS[t]['peny'], PENY_ROU=LS[t]['peny'], BUNGA_BANK=bb,
                         BUNGA_SEWA=LS[t]['bunga'], PDPT_BUNGA=-v('L1.15.PDPT_BUNGA', t), LAIN_LAIN=-v('L1.15.LAIN_LAIN', t), LABA_JUAL_ASET=-ll, PAJAK_KINI=ph, PAJAK_TANGGUHAN=ptb, PPN_MASUK=pm,
                         PPH25=v('L1.13.PPH25', t), GAJI_POKOK=sum(SD[t][k]['gaji'] for k in K), THR=sum(SD[t][k]['thr'] for k in K), BONUS=sum(SD[t][k]['bon'] for k in K)).items(): ak(n, t, y)
        for g in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): ak('BPJS_' + g, t, sum(SD[t][k]['bp'][g] for k in K))
        for pre_, e, nm in (('GDG_', e1, ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI']), ('OVH_', e2, N2), ('K5_OPS_', e5, N5)):
            for n, y in zip(nm, e['pool'][3:]): ak(pre_ + n, t, y)
        S = lambda x: sum(SD[t][k][x] for k in K)
        for n, y in dict(KAS=kas, PIUTANG=sum(pi.values()), CKPN=-sum(ck.values()), PERS_DAGANG=e1['pers'], PERS_BAHAN=e2['pers'] + e5['pers'], ASET_TETAP=sum(FA[t][a]['h'] for a in A), AKUM=-sum(FA[t][a]['ak'] for a in A),
                         ADP=sum(FA[t][a]['adp'] for a in A), ROU=LS[t]['rou'], LIAB_SEWA=-LS[t]['liab'], PREPAID=PP[t]['akhir'], UTANG_BANK=-ki - rk, AKRUAL=-akr, UTANG_USAHA=-ub, UTANG_LAIN=-ul, UTANG_GAJI=-S('ug'),
                         UTANG_BPJS=-S('ub'), UTANG_THR=-S('th'), UTANG_BONUS=-S('bo'), LIAB_IMBALAN=-imb, UTANG_PPN=-(ppn + cum['PPN_MASUK']), UTANG_PPH=-(pph + cum['PPH25']), ASET_PAJAK_TANGGUHAN=ptg,
                         MODAL=-md, SALDO_LABA=-sl).items(): sal(n, t, y)
    return R, TB


def norm(ix): return '|'.join(sorted(y for y in ix.split('|') if y))
def sama(m, x): return abs(float(m) - float(x)) <= max(0.01 if abs(float(x)) > 1000 else 1e-7, 1e-12 * abs(float(x)))


if __name__ == '__main__':
    R, TB = hitung(); H = {(r['id'], norm(r['indeks']), r['periode']): r['nilai'] for r in rd(OUT + '/hasil.csv')}
    RN = {(i, norm(ix), t): x for (i, ix), d in R.items() for t, x in d.items()}
    bad = [k for k, x in RN.items() if k not in H or not sama(H[k] or 0, x)]
    print(f'semua sel antara: {len(RN) - len(bad)} dari {len(RN)}')
    for k in bad[:40]: print('  BEDA', k, float(RN[k]), H.get(k))
    pl = [r['id'] for r in rd(D + 'POS-LAPORAN.csv')]
    ok = sum(1 for i in pl for t in T if (i, '', t) in RN and sama(H[(i, '', t)] or 0, RN[(i, '', t)])); print(f'pos laporan: {ok} dari {len(pl) * 3}')
    tb = {(r['akun'], r['periode']): r['nilai'] for r in rd(OUT + '/tb_akhir.csv')}
    b = [(k, float(x), float(TB.get(k, 0))) for k, x in tb.items() if not sama(x, TB.get(k, F(0)))]; print(f'akun TB: {len(tb) - len(b)} dari {len(tb)}', b[:20], 'akun tak dikenal:', [k for k in TB if k not in tb][:5])
    try: pr = [r['id'] for r in rd(D + 'POS-RINCI.csv')]
    except FileNotFoundError: pr = []
    sel = [k for k in H if k[0] in pr]; print(f'pos rinci: {sum(1 for k in sel if k in RN and sama(H[k] or 0, RN[k]))} dari {len(sel)} sel, {len(pr)} pos; tanpa hitung tangan:', sorted({k[0] for k in sel if k not in RN}))
