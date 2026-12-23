"""Hitung tangan OPS-37 (E6, angkutan barang truk) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran mesin
/tmp/s7/f/OPS-37 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum mengikuti OPS-32/tertutup/hitung_tangan.py (L1 dan IF
identik), engine E6 dan lapis khusus ditulis dari bagian B-E dan O kebijakan. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-37/'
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
V, C, MM, G = (ANG[(x, 'E6')] for x in 'vcmg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]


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
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03
def dv(a, b): return a / b if b else F(0)


# pool (K-29): basis orang-hari (HO) atau unit-hari siap (UHS), urutan anggota g
BASIS_POOL = ['HO', 'HO', 'UHS', 'UHS', 'UHS', 'UHS', 'UHS', 'UHS', 'HO']
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS37.'
E = 'L2.E6.'
JENIS = {m: ATR.get((m, X + 'KELOMPOK_INPUT'), '') for m in MM}


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    def vc(w, c): return f'v={w}|c={c}'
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

    # ---------------- K-10, K-11: armada, hari siap, awak
    AR = {}
    ua = {w: sa(E + 'UNIT_AKHIR', v=w) for w in V}
    for t in T:
        for w in V:
            ut = ua[w]; beli = v(X + 'PEMBELIAN_TRUK', t, v=w); lepas = v(X + 'PELEPASAN_TRUK', t, v=w)
            akhir = ut + beli - lepas
            hk = HK[t] if 'hari siap memakai hari kalender' not in M else F(DAYS[t])
            hs = hk + v(X + 'HARI_LIBUR_OPERASI', t, v=w) - v(X + 'HARI_SERVIS', t, v=w)
            uhs = ut * hs
            hc = ut * v(X + 'SOPIR_PER_TRUK', t, v=w)
            ho = hc * hs
            tph = v(X + 'TRIP_PER_HARI', t, v=w)
            AR[(t, w)] = dict(ut=ut, beli=beli, lepas=lepas, akhir=akhir, hs=hs, uhs=uhs, hc=hc, ho=ho, tph=tph)
            ix = f'v={w}'
            for nm, x in (('UNIT_TERSEDIA', ut), ('UNIT_BELI', beli), ('UNIT_LEPAS', lepas), ('UNIT_AKHIR', akhir), ('HARI_SIAP', hs),
                          ('UNIT_HARI_SIAP', uhs), ('HC_V', hc), ('HARI_ORANG', ho), ('LAYANAN_HARI', tph), ('KAP_LAYANAN', uhs * tph),
                          ('AWAK_UNIT', v(X + 'SOPIR_PER_TRUK', t, v=w)), ('HARI_OFF', v(X + 'HARI_SERVIS', t, v=w)),
                          ('HARI_LIBUR_JALAN', v(X + 'HARI_LIBUR_OPERASI', t, v=w)), ('KAP_MUATAN', v(X + 'KAP_TONASE', t, v=w)),
                          ('HARI_OFF_TOTAL', ut * v(X + 'HARI_SERVIS', t, v=w)),
                          ('HARI_TUTUP', ut * (DAYS[t] - HK[t] - v(X + 'HARI_LIBUR_OPERASI', t, v=w)))):
                put(E + nm, ix, t, x)
            ua[w] = akhir

    # ---------------- K-12..K-16: volume, tarif, pendapatan
    RV = {}
    for t in T:
        for w in V:
            kap = v(X + 'KAP_TONASE', t, v=w)
            for c in C:
                vol0 = v(X + 'VOL_TRIP', t, v=w, c=c)
                vol = vol0 * (1 + SKV[t])
                sub = v(X + 'PORSI_VENDOR', t, v=w, c=c)
                vs, vsub = vol * (1 - sub), vol * sub
                if 'utilisasi memakai seluruh volume termasuk vendor' in M: pass
                ton = v(X + 'TONASE_TRIP', t, v=w, c=c)
                me = min(ton, kap)
                susut = v(X + 'SUSUT_PCT', t, v=w, c=c)
                tbong = ton * (1 - susut)
                kontrak = raw(X + 'TARIF_TRIP_KONTRAK', t, v=w, c=c)
                if kontrak in (None, ''):
                    dasar_ton = me if 'harga per ton memakai tonase bongkar' not in M else tbong
                    h = v(X + 'TARIF_TON', t, v=w, c=c) * dasar_ton
                else:
                    h = F(kontrak)
                hbp = h * (1 + SKH[t])
                kot = vol * hbp
                sur = v(X + 'SURCHARGE_TRIP', t, v=w, c=c)
                tamb = (vol if 'surcharge hanya dari trip armada sendiri' not in M else vs) * sur
                lew = vol * v(E + 'JAM_LEWAT', t, v=w, c=c) * v(E + 'TARIF_JAM_LEWAT', t, v=w, c=c)
                dis = kot * v(E + 'DISKON_PCT', t, v=w, c=c)
                kpct = susut * v(X + 'PORSI_TANGGUNG', t, v=w, c=c)
                if 'klaim susut lupa rasio tanggung' in M: kpct = susut
                kl = kot * kpct
                neto = kot + tamb + lew - dis - kl
                RV[(t, w, c)] = dict(vol0=vol0, vol=vol, vs=vs, vsub=vsub, ton=ton, me=me, tbong=tbong, h=h, hbp=hbp, kot=kot, tamb=tamb,
                                     lew=lew, dis=dis, kl=kl, neto=neto, sur=sur, kpct=kpct, susut=susut)
                ix = vc(w, c)
                for nm, x in (('VOL_LAYANAN', vol0), ('VOL_BP', vol), ('VOL_SENDIRI', vs), ('VOL_SUBKON', vsub), ('SUBKON_PCT', sub),
                              ('MUATAN_LAYANAN', ton), ('MUATAN_EFEKTIF', me), ('HARGA', h), ('HARGA_BP', hbp), ('PDPT_KOTOR', kot),
                              ('TAMBAHAN_UNIT', sur), ('PDPT_TAMBAHAN', tamb), ('PDPT_LEWAT', lew), ('DISKON', dis), ('KLAIM_PCT', kpct),
                              ('KLAIM', kl), ('PDPT_NETO', neto)):
                    put(E + nm, ix, t, x)
                put(X + 'HARGA_TRIP', ix, t, h); put(X + 'KLAIM_SUSUT_PCT', ix, t, kpct); put(X + 'TON_BONGKAR', ix, t, tbong)
                put(X + 'LF', ix, t, dv(tbong, kap))
        for c in C:
            put(E + 'IF_PDPT_NETO', f'c={c}', t, sum(RV[(t, w, c)]['neto'] for w in V))
            put(E + 'IF_DASAR_PIUTANG', f'c={c}', t, sum(RV[(t, w, c)]['neto'] for w in V))
            put(E + 'IF_DASAR_PPN', f'c={c}', t, sum(RV[(t, w, c)]['neto'] for w in V))
            put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(RV[(t, w, c)]['vol'] for w in V))
        for w in V:
            vj = sum(RV[(t, w, c)]['vol'] for c in C); vsv = sum(RV[(t, w, c)]['vs'] for c in C)
            put(E + 'VOL_JUAL_V', f'v={w}', t, vj); put(E + 'VOL_SENDIRI_V', f'v={w}', t, vsv)
            put(E + 'HARGA_NETO', f'v={w}', t, dv(sum(RV[(t, w, c)]['neto'] for c in C), vj))
    NETC = {(t, c): sum(RV[(t, w, c)]['neto'] for w in V) for t in T for c in C}

    # ---------------- K-20..K-23: jarak, input operasi, persediaan
    JR = {}
    for t in T:
        for w in V:
            ob = v(X + 'ORDER_BALIK_PCT', t, v=w); pjb = v(X + 'PORSI_JARAK_BALIK', t, v=w)
            kos = pjb * (1 - ob) if 'porsi kosong lupa porsi order balik' not in M else pjb
            jm = sum(RV[(t, w, c)]['vs'] * v(X + 'JARAK_TRIP', t, v=w, c=c) for c in C)
            if 'km kosong ditambahkan sebagai persen km bermuatan' in M: jt = jm * (1 + kos)
            else: jt = dv(jm, 1 - kos)
            JR[(t, w)] = dict(kos=kos, jm=jm, jt=jt)
            ix = f'v={w}'
            put(E + 'KOSONG_PCT', ix, t, kos); put(X + 'KOSONG_BALIK', ix, t, kos)
            put(E + 'JARAK_MUAT', ix, t, jm); put(E + 'JARAK_TOTAL', ix, t, jt); put(E + 'JARAK_KOSONG', ix, t, jt - jm)
            put(X + 'KAKI_KOSONG', ix, t, dv(jt - jm, jt))
            for c in C: put(E + 'JARAK_LAYANAN', vc(w, c), t, v(X + 'JARAK_TRIP', t, v=w, c=c))
    def std(t, w, m):
        if m == 'solar': return v(X + 'KONSUMSI_BBM', t, v=w)
        if m == 'ban':
            nb = v(X + 'JUMLAH_BAN', t, v=w) if 'ban per km lupa jumlah ban' not in M else F(1)
            return dv(nb, v(X + 'UMUR_BAN_KM', t, v=w))
        return v(E + 'STANDAR', t, v=w, m=m)
    def hlok(t, m):
        if m == 'solar': return v(X + 'HARGA_SOLAR', t)
        if m == 'ban': return v(X + 'HARGA_BAN', t)
        return v(E + 'HARGA_LOKAL', t, m=m)
    PK = {}
    for t in T:
        for w in V:
            for m in MM:
                s = std(t, w, m); ps = JR[(t, w)]['jt'] * s
                sp = v(E + 'SELISIH_PAKAI', t, m=m) if 'pemakaian mengabaikan selisih pakai' not in M else F(0)
                PK[(t, w, m)] = ps * (1 + sp)
                put(E + 'STANDAR', f'v={w}|m={m}', t, s); put(E + 'PAKAI_STD', f'v={w}|m={m}', t, ps); put(E + 'PAKAI', f'v={w}|m={m}', t, PK[(t, w, m)])
    PM = {(t, m): sum(PK[(t, w, m)] for w in V) for t in T for m in MM}
    INV = {}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            pm = PM[(t, m)]
            pn = PM[(nxt(i), m)] if 'target stok memakai pemakaian bulan itu' not in M else pm
            tgt = pn * v(E + 'DIO_INPUT', t, m=m) / DAYS[t]
            bu = max(F(0), pm + tgt - su)
            pe = v(E + 'PORSI_ENERGI', t, m=m)
            hi = (hlok(t, m) + v(E + 'HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            brp = bu * hi
            hr = dv(sv + brp, su + bu)
            prp = pm * hr
            akhir, sakhir = su + bu - pm, sv + brp - prp
            INV[(t, m)] = dict(tgt=tgt, bu=bu, hi=hi, brp=brp, hr=hr, prp=prp, stok=akhir, saldo=sakhir)
            ix = f'm={m}'
            for nm, x in (('PAKAI_M', pm), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_INPUT', hi), ('BELI_RP', brp), ('HARGA_RATA', hr),
                          ('PAKAI_RP', prp), ('STOK_UNIT', akhir), ('SALDO_BAHAN', sakhir), ('HARGA_LOKAL', hlok(t, m)),
                          ('PORSI_ENERGI', pe)):
                put(E + nm, ix, t, x)
            su, sv = akhir, sakhir
    CB = {}
    for t in T:
        for w in V:
            bi = {}
            for m in MM:
                hr = INV[(t, m)]['hr'] if 'beban input dinilai harga beli' not in M else INV[(t, m)]['hi']
                bi[m] = PK[(t, w, m)] * hr; put(E + 'BIAYA_INPUT', f'v={w}|m={m}', t, bi[m])
            bbm = sum(bi[m] for m in MM if JENIS[m] == 'BBM'); awat = sum(bi[m] for m in MM if JENIS[m] == 'PERAWATAN')
            lain = sum(bi[m] for m in MM if JENIS[m] == 'LAIN')
            CB[(t, w)] = dict(bbm=bbm, awat=awat, lain=lain)
            put(E + 'BEBAN_BBM', f'v={w}', t, bbm); put(E + 'BEBAN_BAHAN_AWAT', f'v={w}', t, awat); put(E + 'BEBAN_INPUT_LAIN', f'v={w}', t, lain)

    # ---------------- K-24..K-27: uang jalan, rute, penanganan, vendor, servis, darurat
    for t in T:
        I = IINF[t]
        for w in V:
            d = CB[(t, w)]
            uj_vol = lambda c: RV[(t, w, c)]['vs'] if 'uang jalan dari seluruh trip termasuk vendor' not in M else RV[(t, w, c)]['vol']
            d['uj'] = sum(uj_vol(c) * v(X + 'UJ_TRIP', t, v=w, c=c) for c in C) * I
            d['rute'] = sum(RV[(t, w, c)]['vs'] * v(E + 'RUTE_LAYANAN', t, v=w, c=c) for c in C) * I
            d['tangani'] = sum(RV[(t, w, c)]['vs'] * RV[(t, w, c)]['me'] * v(E + 'TARIF_TANGANI', t, v=w, c=c) for c in C) * I
            sv_ = lambda c: RV[(t, w, c)]['vsub'] if 'tarif vendor dikali seluruh trip' not in M else RV[(t, w, c)]['vol']
            d['vendor'] = sum(sv_(c) * v(X + 'TARIF_VENDOR_TRIP', t, v=w, c=c) for c in C)
            skm = dv(v(X + 'BIAYA_SERVIS_EVENT', t, v=w), v(X + 'KM_INTERVAL_SERVIS', t, v=w))
            d['skm'] = skm
            d['servis'] = (JR[(t, w)]['jt'] * skm + AR[(t, w)]['ut'] * v(E + 'SERVIS_BULAN_UNIT', t, v=w)) * (I if 'servis lupa indeks inflasi' not in M else 1)
            d['darurat'] = v(X + 'DARURAT_JALAN', t, v=w)
            d['pulih'] = d['darurat'] * v(X + 'KLAIM_ASURANSI_PCT', t, v=w)
            ix = f'v={w}'
            for nm, x in (('BEBAN_UJ', d['uj']), ('BEBAN_RUTE', d['rute']), ('BEBAN_TANGANI', d['tangani']), ('SEWA_VENDOR', d['vendor']),
                          ('SERVIS_KM', skm), ('BEBAN_SERVIS', d['servis']), ('DARURAT', d['darurat']), ('KLAIM_PULIH', d['pulih']),
                          ('KLAIM_PULIH_PCT', v(X + 'KLAIM_ASURANSI_PCT', t, v=w))):
                put(E + nm, ix, t, x)
            put(X + 'SERVIS_KM', ix, t, skm)
            for c in C:
                put(E + 'UJ_LAYANAN', vc(w, c), t, v(X + 'UJ_TRIP', t, v=w, c=c))
                put(E + 'TARIF_VENDOR', vc(w, c), t, v(X + 'TARIF_VENDOR_TRIP', t, v=w, c=c))
        hk_ = DAYS[t] if 'kasbon dibagi hari kerja' not in M else HK[t]
        kas = sum(CB[(t, w)]['uj'] for w in V) * v(X + 'HARI_KASBON_SOPIR', t) / hk_
        # K-27: klaim bulan itu + sisa klaim bulan lalu (revisi 11)
        hkl = v(X + 'HARI_KLAIM_ASURANSI', t); tl = T[T.index(t) - 1] if t != T[0] else None
        kol = 'pulih' if 'piutang klaim dari biaya darurat bruto' not in M else 'darurat'
        kl = lambda b: sum(CB[(b, w)][kol] for w in V)
        bag_ini = F(hkl) / DAYS[t]
        if 'porsi klaim bulan itu tidak dibatasi satu' not in M: bag_ini = min(F(1), bag_ini)
        bag_lalu = F(0)
        if tl and 'piutang klaim tanpa sisa klaim bulan lalu' not in M:
            bag_lalu = max(F(0), F(hkl) - DAYS[t]) / (DAYS[tl] if 'kelebihan hari klaim dibagi hari kalender bulan itu' not in M else DAYS[t])
            if 'porsi klaim bulan lalu tidak dibatasi satu' not in M: bag_lalu = min(F(1), bag_lalu)
        pk = kl(t) * bag_ini + (kl(tl) * bag_lalu if tl else 0)
        put('L2.E6.CEK_HARI_KLAIM', '', t, min(F(0), DAYS[t] + DAYS[tl] - F(hkl)) if tl else F(0))
        CB[t] = dict(kasbon=kas, pk=pk)
        put(E + 'KASBON_SALDO', '', t, kas); put(E + 'PIUTANG_KLAIM', '', t, pk)

    # ---------------- K-28: perawatan besar (kosong), K-28a/b: unit kelolaan
    UK = {}
    for w in V:
        dsal = sa(E + 'DOCKING_SALDO', v=w)
        uk0, as0 = sa(E + 'UNIT_KELOLA', v=w), sa(E + 'ASET_UNIT_SALDO', v=w)
        asal = as0; buka = as0; bruto = F(0)          # dasar dan sisa saldo pembuka; harga perolehan pembelian yang masih dimiliki
        capex_hist = []
        for t in T:
            bel = AR[(t, w)]['beli']; capex = bel * v(E + 'HARGA_UNIT', t, v=w)
            lk = min(v(E + 'UNIT_LEPAS_KELOLA', t, v=w), uk0)
            # revisi 10: unit yang dilepas tidak disusutkan sejak bulan lepas; porsi rata-rata per kelas (K-28a, K-28b)
            porsi = dv(lk, uk0 if 'porsi lepas dibagi seluruh armada' not in M else AR[(t, w)]['ut'])
            br_lepas = porsi * bruto
            bruto = bruto + capex - br_lepas
            capex_hist.append((t, capex - br_lepas, v(E + 'UMUR_UNIT', t, v=w)))
            if 'cicilan saldo pembuka tidak turun' not in M: asal *= 1 - porsi
            buka *= 1 - porsi
            bpu = dv(as0, uk0)
            bl = lk * bpu
            hasil = v(E + 'HASIL_LEPAS_UNIT', t, v=w)
            laba = lk * hasil - (bl if 'laba lepas tanpa nilai buku' not in M else 0)
            su_ = raw(E + 'UNIT_SISA_UMUR', t, v=w)
            if su_ in (None, ''): pub = F(0)
            else:
                dasar = asal if 'penyusutan saldo pembuka unit dari nilai buku bulan lalu' not in M else as0
                pub = min(buka, dasar / F(su_), as0 - bl)
            gl = sum(cx / n for (tb_, cx, n) in capex_hist if n and 0 <= mi(t) - mi(tb_) < n)
            pubaru = max(F(0), min(gl, as0 + capex - bl - pub))
            peny = pubaru + pub
            asr = as0 + capex - peny - bl
            ukr = uk0 + bel - lk
            UK[(t, w)] = dict(capex=capex, lk=lk, bl=bl, laba=laba, hasil=hasil, peny=peny, asr=asr, uk=ukr, kas=lk * hasil,
                              damort=F(0), dbayar=F(0), dsal=dsal)
            ix = f'v={w}'
            for nm, x in (('CAPEX_UNIT', capex), ('LEPAS_KELOLA', lk), ('BUKU_PER_UNIT', bpu), ('BUKU_LEPAS', bl), ('LABA_LEPAS', laba),
                          ('PENY_UNIT_BUKA', pub), ('PENY_UNIT_BARU', pubaru), ('PENY_UNIT', peny), ('ASET_UNIT_SALDO', asr),
                          ('UNIT_KELOLA', ukr), ('UNIT_LEPAS_LAMA', AR[(t, w)]['lepas'] - lk), ('DOCKING_AMORT', F(0)),
                          ('DOCKING_SALDO', dsal), ('UNIT_BUKA_ASAL', asal), ('UNIT_BUKA_AWAL', buka), ('UNIT_BUKA_AKHIR', buka - pub),
                          ('PORSI_LEPAS', porsi), ('BRUTO_LEPAS', br_lepas), ('BRUTO_BARU', bruto), ('CAPEX_SUSUT', capex - br_lepas)):
                put(E + nm, ix, t, x)
            buka -= pub; uk0, as0 = ukr, asr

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
        joh = F(0); premi = F(0)
        for w in V:
            for c in C:
                jam = v(X + 'JAM_JALAN_TRIP', t, v=w, c=c) + (v(X + 'JAM_HENTI_TRIP', t, v=w, c=c) if 'jam awak lupa jam henti' not in M else 0)
                put(X + 'JAM_AWAK_TRIP', vc(w, c), t, jam); put(E + 'JAM_ORANG_LAYANAN', vc(w, c), t, jam)
                put(E + 'PREMI_LAYANAN', vc(w, c), t, v(X + 'PREMI_SOPIR_TRIP', t, v=w, c=c))
                joh += RV[(t, w, c)]['vs'] * jam; premi += RV[(t, w, c)]['vs'] * v(X + 'PREMI_SOPIR_TRIP', t, v=w, c=c)
        uvar = (joh * v('L1.9.TARIF_JAM_HARIAN', t) + premi) * (IUPAH[t] if 'upah harian lupa indeks upah' not in M else 1) * (1 + SKU[t])
        put(E + 'JAM_ORANG_HARIAN', '', t, joh); put(E + 'UPAH_VARIABEL', '', t, uvar); put(E + 'IF_UPAH_VARIABEL', '', t, uvar)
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

    # ---------------- E. pool, utilisasi, alokasi, upah awak, beban pokok (K-29..K-37)
    CO = {}
    for t in T:
        I = IINF[t]
        uhs = {w: AR[(t, w)]['uhs'] for w in V}; ho = {w: AR[(t, w)]['ho'] for w in V}; hcv = {w: AR[(t, w)]['hc'] for w in V}
        suhs = sum(uhs.values())
        asur = sum(AR[(t, w)]['ut'] * v(E + 'PREMI_UNIT_TAHUN', t, v=w) for w in V) * (F(1, 12) if 'asuransi lupa dibagi dua belas' not in M else 1) * I
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_tuj(t, 'PABRIK') * PB, asur,
               v(E + 'POOL_IZIN_DASAR', t) * I, v(E + 'POOL_BENGKEL_DASAR', t) * I, v(E + 'POOL_TELEMATIKA_DASAR', t) * I,
               v(E + 'POOL_UTILITAS_DASAR', t) * I * (1 + SKE[t]), v(E + 'POOL_RT_DASAR', t) * I]
        # hari jalan dan utilisasi (K-31)
        hj = {}
        for w in V:
            vv = sum(RV[(t, w, c)]['vs'] for c in C) if 'utilisasi memakai seluruh volume termasuk vendor' not in M else sum(RV[(t, w, c)]['vol'] for c in C)
            hj[w] = dv(vv, AR[(t, w)]['tph'])
        dasar_b = suhs if 'tarif bengkel dikali unit-hari terpakai' not in M else sum(hj.values())
        bg = v(E + 'POOL_BENGKEL_TARIF', t) * dasar_b * I
        ug = v(E + 'POOL_UTILITAS_TARIF', t) * suhs * I * (1 + SKE[t])
        ovg = {w: (bg + ug) * dv(uhs[w], suhs) for w in V}
        if 'bagian bertarif tidak masuk overhead per kelas' in M: ovg_hpp = {w: F(0) for w in V}
        else: ovg_hpp = ovg
        var = [nil[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(9)]
        tet = [nil[i] - var[i] for i in range(9)]
        uarm = dv(sum(hj.values()), suhs)
        fs = min(F(1), uarm / v(E + 'KAP_NORMAL', t))
        if 'faktor serap tanpa batas satu' in M: fs = uarm / v(E + 'KAP_NORMAL', t)
        ser = [tet[i] * fs for i in range(9)]
        idle = sum(tet) - sum(ser)
        bas = {'HO': ho, 'UHS': uhs}
        alok = {}
        for i in range(9):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            if sb == 0: idle += var[i] + ser[i]
            for w in V: alok[(i, w)] = (var[i] + ser[i]) * b[w] / sb if sb else F(0)
        Ltot = SD[t]['LANGSUNG']['tot'] * PB
        shc = sum(hcv.values())
        uvar = R[(E + 'UPAH_VARIABEL', '')][t]
        hpp_v = {}
        for w in V:
            if 'upah awak dibagi menurut unit tersedia' in M:
                sut = sum(AR[(t, x)]['ut'] for x in V); up = Ltot * AR[(t, w)]['ut'] / sut
            else: up = Ltot * hcv[w] / shc
            ovh = sum(alok[(i, w)] for i in range(9)) + ovg_hpp[w]
            ovv = sum(dv(var[i] * bas[BASIS_POOL[i]][w], sum(bas[BASIS_POOL[i]].values())) for i in range(9)) + ovg_hpp[w]
            d = CB[(t, w)]; u = UK[(t, w)]
            hpp = up + d['bbm'] + d['awat'] + d['lain'] + d['servis'] + d['darurat'] + d['uj'] + d['rute'] + d['tangani'] + d['vendor'] + u['damort'] + u['peny'] + ovh
            uva = uvar * hcv[w] / shc
            hpv = uva + d['bbm'] + d['awat'] + d['lain'] + d['uj'] + d['rute'] + d['tangani'] + d['vendor'] + ovv
            hpp_v[w] = hpp
            vj = R[(E + 'VOL_JUAL_V', f'v={w}')][t]; hn = R[(E + 'HARGA_NETO', f'v={w}')][t]
            hu = dv(hpp, vj); neto_v = sum(RV[(t, w, c)]['neto'] for c in C)
            ix = f'v={w}'
            for nm, x in (('UPAH_ARMADA', up), ('UPAH_VAR_ARMADA', uva), ('OVH_ARMADA', ovh), ('OVH_VAR_ARMADA', ovv), ('OVH_GERAK', ovg_hpp[w]),
                          ('HPP', hpp), ('HPP_VAR', hpv), ('HPP_UNIT', hu), ('MARGIN_LAYANAN', hn - hu), ('MARGIN_PCT', dv(hn - hu, hn)),
                          ('HARI_JALAN', hj[w]), ('UTILISASI', dv(hj[w], uhs[w])), ('HARI_MENGANGGUR', uhs[w] - hj[w]),
                          ('PDPT_HARI', dv(neto_v, uhs[w])), ('HPP_HARI', dv(hpp, uhs[w])), ('MARGIN_HARI', dv(neto_v, uhs[w]) - dv(hpp, uhs[w]))):
                put(E + nm, ix, t, x)
            for i in range(9): put(E + 'ALOKASI', f'g={G[i]}|v={w}', t, alok[(i, w)])
        CO[t] = dict(nil=nil, bg=bg, ug=ug, idle=idle, hpp_v=hpp_v, fs=fs, alok=alok, uarm=uarm,
                     tunai=sum(nil[3:]) + bg + ug)
        for i in range(9):
            put(E + 'POOL_NILAI', f'g={G[i]}', t, nil[i]); put(E + 'POOL_VAR', f'g={G[i]}', t, var[i]); put(E + 'POOL_TETAP', f'g={G[i]}', t, tet[i])
            put(E + 'TETAP_DISERAP', f'g={G[i]}', t, ser[i])
        hpp_tot = sum(hpp_v.values()) + idle
        for nm, x in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_ASURANSI', nil[3]), ('POOL_IZIN', nil[4]),
                      ('POOL_BENGKEL_POKOK', nil[5]), ('POOL_BENGKEL_GERAK', bg), ('POOL_BENGKEL', nil[5] + bg), ('POOL_TELEMATIKA', nil[6]),
                      ('POOL_UTILITAS_POKOK', nil[7]), ('POOL_UTILITAS_GERAK', ug), ('POOL_UTILITAS', nil[7] + ug), ('POOL_RT', nil[8]),
                      ('POOL_TUNAI', CO[t]['tunai']), ('POOL_GERAK_TOTAL', bg + ug), ('UTIL_ARMADA', uarm), ('FAKTOR_SERAP', fs),
                      ('IDLE', idle), ('VARIANS', F(0)), ('IF_HPP', hpp_tot)):
            put(E + nm, '', t, x)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sa(E + 'KASBON_SALDO') + sa(E + 'PIUTANG_KLAIM') + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI'))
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
        bje = sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) for c in C)
        piut = {c: NETC[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        pulih = sum(CB[(t, w)]['pulih'] for w in V); llain = sum(UK[(t, w)]['laba'] for w in V)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + pulih + llain
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + sum(UK[(t, w)]['peny'] + UK[(t, w)]['damort'] for w in V)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(NETC[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(INV[(t, m)]['brp'] for m in MM)
        ovt = CO[t]['tunai'] + sum(CB[(t, w)]['servis'] + CB[(t, w)]['vendor'] + CB[(t, w)]['rute'] + CB[(t, w)]['darurat']
                                   + CB[(t, w)]['tangani'] for w in V)      # tanpa uang jalan (K-24, K-66)
        if 'uang jalan ikut biaya operasi tunai' in M: ovt += sum(CB[(t, w)]['uj'] for w in V)
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        capex_e = sum(UK[(t, w)]['capex'] + UK[(t, w)]['dbayar'] for w in V)
        ppnm = (beli + dlain + capex + (capex_e if 'pengeluaran aset engine tidak masuk dasar PPN masukan' not in M else 0)) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(INV[(t, m)]['saldo'] for m in MM)
        aol = CB[t]['kasbon'] + CB[t]['pk']
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - llain - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        hasil_e = sum(UK[(t, w)]['kas'] for w in V)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - capex_e + hasil_e
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        atl = sum(UK[(t, w)]['asr'] + UK[(t, w)]['dsal'] for w in V)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + atl + ptg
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
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF_BELI', beli), ('IF_SALDO_PERSEDIAAN', pers), ('IF_ASET_OPS_LAIN', aol), ('IF_PL_LAIN', pulih + llain),
                       ('IF_OVH_TUNAI', ovt), ('IF_BEBAN_JUAL_ENGINE', bje), ('IF_ASET_TETAP_LAIN', atl), ('IF_CAPEX_LAIN', capex_e),
                       ('IF_PELEPASAN_LAIN', hasil_e), ('IF_LABA_LEPAS_LAIN', llain),
                       ('IF_PENY_LAIN', sum(UK[(t, w)]['peny'] + UK[(t, w)]['damort'] for w in V)),
                       ('IF_DASAR_PPN_MASUKAN', capex_e if 'pengeluaran aset engine tidak masuk dasar PPN masukan' not in M else F(0)),
                       ('IF_HC_BUTUH', sum(AR[(t, w)]['hc'] for w in V))):
            put(E + nmx, '', t, y)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)

    # ---------------- pos memo lapis khusus (bagian O; tidak mengalir ke laporan)
    for t in T:
        put(X + 'PIUTANG_POD', '', t, sum(R[('L1.14.PIUTANG', f'c={c}')][t] for c in C))
        hr_s = INV[(t, 'solar')]['hr']; hr_b = INV[(t, 'ban')]['hr']
        for w in V:
            ix = f'v={w}'; jt = JR[(t, w)]['jt']; kos = JR[(t, w)]['kos']
            vj = R[(E + 'VOL_JUAL_V', ix)][t]; vsv = R[(E + 'VOL_SENDIRI_V', ix)][t]
            bbm = CB[(t, w)]['bbm']
            put(X + 'SHARE_SURCHARGE', ix, t, dv(sum(RV[(t, w, c)]['tamb'] for c in C), bbm))
            put(X + 'UPAH_TRIP', ix, t, dv(R[(E + 'UPAH_ARMADA', ix)][t], vj))
            put(X + 'PDPT_PER_KM', ix, t, dv(sum(RV[(t, w, c)]['neto'] for c in C), jt))
            bpk = R[(E + 'STANDAR', f'v={w}|m=ban')][t]; put(X + 'BAN_PER_KM', ix, t, bpk)
            bkm = bpk * hr_b; put(X + 'BAN_KM', ix, t, bkm)
            pkm = dv(R[(E + 'ALOKASI', f'g=penyusutan armada|v={w}')][t], jt); put(X + 'PENY_KM', ix, t, pkm)
            put(X + 'MT_KM', ix, t, bkm + CB[(t, w)]['skm'] + pkm)
            put(X + 'BIAYA_TRIP', ix, t, R[(E + 'HPP_UNIT', ix)][t]); put(X + 'MARGIN_TRIP', ix, t, R[(E + 'MARGIN_LAYANAN', ix)][t])
            put(X + 'TRIP_PER_TRUK', ix, t, dv(vsv, AR[(t, w)]['ut']))
            for c in C:
                q = RV[(t, w, c)]; jtr = v(X + 'JARAK_TRIP', t, v=w, c=c)
                put(X + 'MARGIN_VENDOR_TRIP', vc(w, c), t, q['hbp'] - v(X + 'TARIF_VENDOR_TRIP', t, v=w, c=c))
                put(X + 'BBM_TRIP', vc(w, c), t, dv(jtr, 1 - kos) * v(X + 'KONSUMSI_BBM', t, v=w) * hr_s)
                put(X + 'KECEPATAN', vc(w, c), t, dv(jtr, v(X + 'JAM_JALAN_TRIP', t, v=w, c=c)))
    return R


# ---------------- TB menurut bagian O (isi akun)
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {
        'ARM_PDPT_DASAR': [(E + 'PDPT_KOTOR', -1)], 'ARM_PDPT_TAMBAHAN': [(E + 'PDPT_TAMBAHAN', -1)], 'ARM_PDPT_LEWAT': [(E + 'PDPT_LEWAT', -1)],
        'POTONGAN': [(E + 'DISKON', 1)], 'KLAIM': [(E + 'KLAIM', 1)], 'JUAL_KHUSUS': [],
        'ARM_TANGANI': [(E + 'BEBAN_TANGANI', 1)], 'ARM_RUTE': [(E + 'BEBAN_RUTE', 1)], 'ARM_UJ': [(E + 'BEBAN_UJ', 1)],
        'ARM_SEWA_VENDOR': [(E + 'SEWA_VENDOR', 1)], 'ARM_BBM': [(E + 'BEBAN_BBM', 1)], 'ARM_INPUT_LAIN': [(E + 'BEBAN_INPUT_LAIN', 1)],
        'ARM_BAHAN_AWAT': [(E + 'BEBAN_BAHAN_AWAT', 1)], 'ARM_SERVIS': [(E + 'BEBAN_SERVIS', 1)], 'ARM_DARURAT': [(E + 'DARURAT', 1)],
        'ARM_PDPT_KLAIM': [(E + 'KLAIM_PULIH', -1)], 'ARM_AMORT_DOCKING': [(E + 'DOCKING_AMORT', 1)], 'ARM_PENY_UNIT': [(E + 'PENY_UNIT', 1)],
        'OVH_ARM_ASURANSI': [(E + 'POOL_ASURANSI', 1)], 'OVH_ARM_IZIN': [(E + 'POOL_IZIN', 1)], 'OVH_ARM_BENGKEL': [(E + 'POOL_BENGKEL', 1)],
        'OVH_ARM_TELEMATIKA': [(E + 'POOL_TELEMATIKA', 1)], 'OVH_ARM_UTILITAS': [(E + 'POOL_UTILITAS', 1)], 'OVH_ARM_RT': [(E + 'POOL_RT', 1)],
        'IDLE': [(E + 'IDLE', 1)], 'VARIANS': [(E + 'VARIANS', 1)],
        'KOMISI': [('L1.8.KOMISI', 1)], 'PROMOSI': [('L1.8.PROMOSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1), (E + 'LABA_LEPAS', -1)], 'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)],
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
               'ARM_PERS_OPS': (E + 'SALDO_BAHAN', 1), 'ARM_UM_OPS': (E + 'KASBON_SALDO', 1), 'ARM_PIUTANG_KLAIM': (E + 'PIUTANG_KLAIM', 1),
               'ARM_ASET_UNIT': (E + 'ASET_UNIT_SALDO', 1), 'ARM_DOCKING': (E + 'DOCKING_SALDO', 1),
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
    for r in csv.DictReader(open('/tmp/s7/f/OPS-37/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-37/tb_akhir.csv', encoding='utf-8'))}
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
