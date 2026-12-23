"""Hitung tangan OPS-39 (E6 operasi freight + E1 gudang konsolidasi) menurut KEBIJAKAN.md, untuk memeriksa kalimat sendiri terhadap
keluaran mesin /tmp/s7/f/OPS-39 (dibuat mandor). Mesin hitung TIDAK dijalankan dan registry tidak dibaca. Lapis umum disesuaikan dari
OPS-38/tertutup/hitung_tangan.py (registry L1 identik). Semua angka dari masukan/. hitung(M) menerima nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-39/'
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
V, C, M_, G = (ANG[(x, 'E6')] for x in 'vcmg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
P1, S1, V1, G1 = (ANG[(x, 'E1')] for x in 'psvg')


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


def kosong(id_, t='*', **ix): return raw(id_, t, **ix) in (None, '')
def txt(id_, t='*', **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03


def dv(a, b): return a / b if b else F(0)


GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
BASIS = ['orang', 'orang', 'unit', 'unit', 'unit', 'unit', 'unit', 'unit', 'orang']     # K-29, urutan pool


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
    PB6, PB1 = v('L3.OPS39.PORSI_BERSAMA_FREIGHT'), v('L3.OPS39.PORSI_BERSAMA_GUDANG_KONSOL')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ================ E6 operasi freight
    # ---------------- B.1 volume, chargeable weight, tarif, pendapatan (K-10..K-16)
    RV = {}
    for t in T:
        for w in V:
            for c in C:
                g_ = lambda i: v('L3.OPS39.' + i, t, v=w, c=c)
                e_ = lambda i: v('L2.E6.' + i, t, v=w, c=c)
                cw = max(g_('BERAT_AKTUAL'), g_('VOLUME_M3') * v('L3.OPS39.FAKTOR_VOLUMETRIK', t, v=w))
                if 'chargeable weight yang lebih kecil' in M: cw = min(g_('BERAT_AKTUAL'), g_('VOLUME_M3') * v('L3.OPS39.FAKTOR_VOLUMETRIK', t, v=w))
                kap = v('L3.OPS39.KAP_RUANG', t, v=w)
                mef = min(cw, kap)
                vol = g_('VOL_SHIPMENT') * (1 + SKV[t]); sub = vol * g_('PORSI_CARRIER'); sendiri = vol - sub
                jual = g_('TARIF_JUAL_KG') * mef; buy = g_('TARIF_BELI_KG') * mef
                kot = vol * jual * (1 + SKH[t])
                tamb = vol * g_('BIAYA_TAMBAHAN')
                if 'surcharge hanya volume sendiri' in M: tamb = sendiri * g_('BIAYA_TAMBAHAN')
                lewat = vol * e_('JAM_LEWAT') * e_('TARIF_JAM_LEWAT')
                pot = kot * e_('DISKON_PCT')
                if 'potongan termasuk surcharge' in M: pot = (kot + tamb) * e_('DISKON_PCT')
                klaim = kot * e_('KLAIM_PCT')
                neto = kot + tamb + lewat - pot - klaim
                RV[(t, w, c)] = dict(cw=cw, mef=mef, vol=vol, sub=sub, sendiri=sendiri, jual=jual, buy=buy, kot=kot, tamb=tamb, lewat=lewat,
                                     pot=pot, klaim=klaim, neto=neto)
                ix = f'v={w}|c={c}'
                for nm, x in (('CW_SHIPMENT', cw), ('HARGA_SHIPMENT', jual), ('BUY_SHIPMENT', buy), ('LOAD_FACTOR', dv(mef, kap))):
                    put('L3.OPS39.' + nm, ix, t, x)
                for nm, x in (('VOL_BP', vol), ('VOL_SENDIRI', sendiri), ('VOL_SUBKON', sub), ('HARGA_BP', jual * (1 + SKH[t])), ('PDPT_KOTOR', kot),
                              ('PDPT_TAMBAHAN', tamb), ('PDPT_LEWAT', lewat), ('DISKON', pot), ('KLAIM', klaim), ('PDPT_NETO', neto),
                              ('MUATAN_EFEKTIF', mef)):
                    put('L2.E6.' + nm, ix, t, x)
    NETC = {(t, c): sum(RV[(t, w, c)]['neto'] for w in V) for t in T for c in C}
    VOLC6 = {(t, c): sum(RV[(t, w, c)]['vol'] for w in V) for t in T for c in C}
    SV = {(t, w): sum(RV[(t, w, c)]['sendiri'] for c in C) for t in T for w in V}
    VJ = {(t, w): sum(RV[(t, w, c)]['vol'] for c in C) for t in T for w in V}
    for t in T:
        for c in C: put('L2.E6.IF_PDPT_NETO', f'c={c}', t, NETC[(t, c)])
        for w in V: put('L2.E6.VOL_SENDIRI_V', f'v={w}', t, SV[(t, w)]); put('L2.E6.VOL_JUAL_V', f'v={w}', t, VJ[(t, w)])

    # ---------------- C.1 armada, jarak, input (K-18..K-23)
    FL, OP = {}, {}
    for t in T:
        for w in V:
            sedia = sa('L2.E6.UNIT_AKHIR', v=w)
            hs = HK[t] + v('L2.E6.HARI_LIBUR_JALAN', t, v=w) - v('L2.E6.HARI_OFF', t, v=w)
            awak = sedia * v('L2.E6.AWAK_UNIT', t, v=w)
            FL[(t, w)] = dict(sedia=sedia, hs=hs, uhs=sedia * hs, awak=awak, ohs=awak * hs)
            muat = sum(RV[(t, w, c)]['sendiri'] * v('L2.E6.JARAK_LAYANAN', t, v=w, c=c) for c in C)
            kp = v('L2.E6.KOSONG_PCT', t, v=w); tot = dv(muat, 1 - kp)
            if 'jarak kosong sebagai tambahan persen' in M: tot = muat * (1 + kp)
            pakai = {m: tot * v('L2.E6.STANDAR', t, v=w, m=m) * (1 + v('L2.E6.SELISIH_PAKAI', t, m=m)) for m in M_}
            OP[(t, w)] = dict(muat=muat, tot=tot, pakai=pakai)
            ix = f'v={w}'
            for nm, x in (('UNIT_AKHIR', sedia), ('UNIT_TERSEDIA', sedia), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', sedia * hs), ('HC_V', awak),
                          ('HARI_ORANG', awak * hs), ('JARAK_MUAT', muat), ('JARAK_TOTAL', tot), ('JARAK_KOSONG', tot - muat)):
                put('L2.E6.' + nm, ix, t, x)
            for m in M_: put('L2.E6.PAKAI', f'v={w}|m={m}', t, pakai[m])
    PM = {(t, m): sum(OP[(t, w)]['pakai'][m] for w in V) for t in T for m in M_}
    INV = {}
    for m in M_:
        su, sv = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            pe = v('L2.E6.PORSI_ENERGI', t, m=m)
            harga = v('L2.E6.HARGA_LOKAL', t, m=m) * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            target = PM[(nxt(i), m)] * v('L2.E6.DIO_INPUT', t, m=m) / DAYS[t]
            if 'target stok armada memakai pemakaian bulan itu' in M: target = PM[(t, m)] * v('L2.E6.DIO_INPUT', t, m=m) / DAYS[t]
            beli = max(F(0), PM[(t, m)] + target - su); brp = beli * harga
            avg = dv(sv + brp, su + beli); npk = PM[(t, m)] * avg
            ak = su + beli - PM[(t, m)]; ev = sv + brp - npk
            INV[(t, m)] = dict(beli=beli, brp=brp, avg=avg, avg_b=harga if 'beban input dinilai harga beli' in M else avg, ev=ev)
            for nm, x in (('PAKAI_M', PM[(t, m)]), ('HARGA_INPUT', harga), ('STOK_TARGET', target), ('BELI_UNIT', beli), ('STOK_UNIT', ak),
                          ('BELI_RP', brp), ('HARGA_RATA', avg), ('PAKAI_RP', npk), ('SALDO_BAHAN', ev)):
                put('L2.E6.' + nm, f'm={m}', t, x)
            su, sv = ak, ev
    BO = {}
    for t in T:
        I = IINF[t]
        for w in V:
            bin_ = {m: OP[(t, w)]['pakai'][m] * INV[(t, m)]['avg_b'] for m in M_}
            jen = {m: ATR.get((m, 'L2.E6.JENIS_INPUT'), '') for m in M_}
            bbm = sum(bin_[m] for m in M_ if jen[m] == 'BBM'); awat = sum(bin_[m] for m in M_ if jen[m] == 'PERAWATAN')
            jum = lambda i, k: sum(RV[(t, w, c)][k] * v('L2.E6.' + i, t, v=w, c=c) for c in C)
            uj = jum('UJ_LAYANAN', 'sendiri') * I
            if 'uang jalan dari seluruh volume' in M: uj = jum('UJ_LAYANAN', 'vol') * I
            rute = jum('RUTE_LAYANAN', 'sendiri') * I
            vend = sum(RV[(t, w, c)]['sub'] * RV[(t, w, c)]['buy'] for c in C)
            if 'beban carrier dari seluruh volume' in M: vend = sum(RV[(t, w, c)]['vol'] * RV[(t, w, c)]['buy'] for c in C)
            serv = (OP[(t, w)]['tot'] * v('L2.E6.SERVIS_KM', t, v=w) + FL[(t, w)]['sedia'] * v('L2.E6.SERVIS_BULAN_UNIT', t, v=w)) * I
            rus = v('L2.E6.DARURAT', t, v=w); pulih = rus * v('L2.E6.KLAIM_PULIH_PCT', t, v=w)
            BO[(t, w)] = dict(bbm=bbm, awat=awat, uj=uj, rute=rute, vend=vend, serv=serv, rus=rus, pulih=pulih)
            for nm, x in (('BEBAN_BBM', bbm), ('BEBAN_BAHAN_AWAT', awat), ('BEBAN_INPUT_LAIN', F(0)), ('BEBAN_UJ', uj), ('BEBAN_RUTE', rute),
                          ('BEBAN_TANGANI', F(0)), ('SEWA_VENDOR', vend), ('BEBAN_SERVIS', serv), ('KLAIM_PULIH', pulih), ('DARURAT', rus)):
                put('L2.E6.' + nm, f'v={w}', t, x)
        put('L2.E6.KASBON_SALDO', '', t, sum(BO[(t, w)]['uj'] for w in V) * v('L2.E6.HARI_KASBON', t) / DAYS[t])
        # K-27 (revisi 11): klaim bulan itu paling banyak sekali, ditambah sisa klaim bulan lalu; saldo pembuka cair di Januari
        hk = v('L2.E6.HARI_KLAIM', t); i = T.index(t); kini = sum(BO[(t, w)]['pulih'] for w in V)
        pk = kini * (hk / DAYS[t] if 'klaim bulan itu tanpa batas' in M else min(F(1), hk / DAYS[t])); cek = F(0)
        if i > 0:
            lalu = sum(BO[(T[i - 1], w)]['pulih'] for w in V)
            bagi = DAYS[t] if 'sisa klaim dibagi hari bulan itu' in M else DAYS[T[i - 1]]
            if 'sisa klaim bulan lalu hilang' not in M: pk += lalu * min(F(1), max(F(0), hk - DAYS[t]) / bagi)
            cek = min(F(0), DAYS[t] + DAYS[T[i - 1]] - hk)
        put('L2.E6.PIUTANG_KLAIM', '', t, pk); put('L2.E6.CEK_HARI_KLAIM', '', t, cek)
        put('L3.OPS39.BEBAN_CARRIER', '', t, sum(BO[(t, w)]['vend'] for w in V))

    # ================ aliran antar-engine (K-150..K-152) dan E1 gudang konsolidasi
    LCL, UD, FCL, DAR = 'laut LCL konsolidasi', 'udara', 'laut FCL', 'darat dan domestik'
    p = P1[0]; IXP = f'p={p}'
    M3, JP, BL, STK = {}, {}, {}, {}
    for t in T:
        for c in C:
            m3 = v('L3.OPS39.VOL_SHIPMENT', t, v=LCL, c=c) * v('L3.OPS39.VOLUME_M3', t, v=LCL, c=c)   # sebelum skenario volume, K-150
            if 'm3 konsolidasi lupa m3 per shipment' in M: m3 = v('L3.OPS39.VOL_SHIPMENT', t, v=LCL, c=c)
            jl = m3 * v('L3.OPS39.PEMENUHAN_KONSOL', t, c=c) * (1 + SKV[t])
            M3[(t, c)] = m3; JP[(t, c)] = jl
            put('L3.OPS39.M3_KONSOL', f'c={c}', t, m3); put('L2.E1.VOL_JUAL_BP', f'{IXP}|c={c}', t, jl)
        put('L2.E1.VOL_JUAL_P', IXP, t, sum(JP[(t, c)] for c in C))
    JT = {t: sum(JP[(t, c)] for c in C) for t in T}
    su = sa('L2.E1.STOK_UNIT', p=p)
    for i, t in enumerate(T):
        target = JT[nxt(i)] * v('L2.E1.SIKLUS_PESAN', t, p=p) / DAYS[t]
        butuh = max(F(0), JT[t] + target - su); beli = butuh / (1 - v('L2.E1.SELISIH_TERIMA_PCT', t, p=p))
        if 'm3 diterima tanpa selisih terima' in M: beli = butuh
        su = su + beli * (1 - v('L2.E1.SELISIH_TERIMA_PCT', t, p=p)) - JT[t]
        BL[t], STK[t] = beli, su
        for nm, x in (('STOK_TARGET', target), ('KEBUTUHAN', butuh), ('BELI_UNIT', beli), ('STOK_UNIT', su), ('SALDO_DAGANG', F(0)), ('HPP_BARANG', F(0))):
            put('L2.E1.' + nm, IXP, t, x)
    CAP, JS = {}, {}
    for t in T:
        e1 = lambda i, s: v('L2.E1.' + i, t, s=s); g1 = lambda i, s: v('L3.OPS39.' + i, t, s=s)
        ua, util, jo_s, jm_s = {}, {}, {}, {}
        for s in S1:
            ua[s] = BL[t] * g1('BOBOT_MASUK_GUDANG', s) + JT[t] * g1('BOBOT_KELUAR_GUDANG', s)
            av = HK[t] * g1('SHIFT_GUDANG', s) * g1('JAM_SHIFT_GUDANG', s) * g1('LINI_GUDANG', s) * (1 - e1('HENTI_PCT', s))
            kapu = av * g1('KAP_JAM_GUDANG', s)
            jm_s[s] = ua[s] * v('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s); jo_s[s] = ua[s] * v('L3.OPS39.JAM_HANDLING', t, p=p, s=s)
            hcs = g1('ORANG_PER_TITIK', s) * g1('LINI_GUDANG', s) * g1('SHIFT_GUDANG', s); joav = hcs * g1('JAM_SHIFT_GUDANG', s) * HK[t]
            util[s] = max(dv(jm_s[s], av), dv(ua[s], kapu), dv(jo_s[s], joav))
            put('L2.E1.UNIT_AKTIVITAS', f'{IXP}|s={s}', t, ua[s])
            for nm, x in (('JAM_TERSEDIA', av), ('KAP_BULAN', kapu), ('JAM_MESIN', jm_s[s]), ('JAM_ORANG', jo_s[s]), ('HC_AKTIVITAS', hcs),
                          ('JAM_ORANG_TERSEDIA', joav), ('UTILISASI', util[s])): put('L2.E1.' + nm, f's={s}', t, x)
        umax = max(util.values()); ur = dv(STK[t] * v('L2.E1.RUANG_UNIT', t, p=p), v('L2.E1.KAP_RUANG', t))
        fs1 = min(F(1), max(umax, ur) / v('L3.OPS39.UTIL_NORMAL_GUDANG', t))
        CAP[t] = dict(jm=sum(jm_s.values()), jo=sum(jo_s.values()), jo_s=jo_s, ua=ua, fs=fs1)
        for nm, x in (('UTIL_PENENTU', umax), ('UTIL_RUANG', ur), ('FAKTOR_SERAP', fs1)): put('L2.E1.' + nm, '', t, x)
        put('L2.E1.JAM_MESIN_P', IXP, t, CAP[t]['jm']); put('L2.E1.JAM_ORANG_P', IXP, t, CAP[t]['jo'])
        vt = lambda w: VJ[(t, w)]
        kep = v('L3.OPS39.PORSI_KEPABEANAN', t) * (vt(FCL) + vt(LCL) + (0 if 'kepabeanan lupa udara' in M else vt(UD)))
        agen = v('L3.OPS39.PORSI_AGEN', t) * (vt(FCL) + vt(LCL) + vt(UD) + (0 if 'agen lupa darat' in M else vt(DAR)))
        hand = BL[t] if 'handling dari m3 diterima' in M else JT[t]
        put('L3.OPS39.VOL_KEPABEANAN', '', t, kep); put('L3.OPS39.VOL_AGEN', '', t, agen); put('L3.OPS39.VOL_HANDLING', '', t, hand)
        pj, hj_ = {}, {}
        for w, q in zip(V1, (kep, agen, hand)):
            pj[w] = q * v('L3.OPS39.TARIF_JASA', t, v=w) * (1 + SKH[t]); hj_[w] = q * v('L3.OPS39.BIAYA_JASA', t, v=w) * IINF[t]
            if 'biaya jasa lupa indeks inflasi' in M: hj_[w] = hj_[w] / IINF[t]
            put('L2.E1.PDPT_JASA', f'v={w}', t, pj[w]); put('L2.E1.HPP_JASA', f'v={w}', t, hj_[w])
        JS[t] = dict(pj=sum(pj.values()), hj=sum(hj_.values()))
    VOLC = {(t, c): VOLC6[(t, c)] + JP[(t, c)] for t in T for c in C}
    for t in T:
        for c in C:
            put('L2.IF.VOL_JUAL', f'c={c}', t, VOLC[(t, c)]); put('L2.IF.PDPT_NETO', f'c={c}', t, NETC[(t, c)])

    # ---------------- I, J. aset tetap, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = ATR.get((a, 'L1.11.TUJUAN')) or txt('L1.11.TUJUAN', a=a); umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a)
        tgl = txt('L1.11.TGL', a=a); siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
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
        tuj = ATR.get((l, 'L1.12.TUJUAN_SEWA')) or txt('L1.12.TUJUAN_SEWA', l=l); mulai = txt('L1.12.MULAI_SEWA', l=l); masa = v('L1.12.MASA_SEWA', l=l)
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
    pemb = v('L1.12.SISA_MASA_AWAL') if not kosong('L1.12.SISA_MASA_AWAL') else masa
    sisa_aw = pre; cic = pre / pemb if pemb else F(0)
    for t in T:
        am_aw = min(sisa_aw, cic); sisa_aw -= am_aw
        am = am_aw + sum(v('L1.12.PREPAID_BAYAR', tb) / masa for tb in T if v('L1.12.PREPAID_BAYAR', tb) and mi(tb) <= mi(t) < mi(tb) + masa)
        bayar = v('L1.12.PREPAID_BAYAR', t); pre = pre + bayar - am
        PP[t] = dict(amort=am, bayar=bayar, akhir=pre); put('L1.12.PREPAID_AMORT', '', t, am); put('L1.12.PREPAID_SALDO', '', t, pre)
    def peny_tuj(t, u):
        return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + sum(LS[(t, l)]['peny'] for l in L_ if LS[(t, l)]['tuj'] == u)

    # ---------------- H. SDM (K-50..K-58)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:])
        jam = sum(RV[(t, w, c)]['sendiri'] * v('L2.E6.JAM_ORANG_LAYANAN', t, v=w, c=c) for w in V for c in C)
        premi = sum(RV[(t, w, c)]['sendiri'] * v('L2.E6.PREMI_LAYANAN', t, v=w, c=c) for w in V for c in C)
        u6 = (jam * v('L1.9.TARIF_JAM_HARIAN', t) + premi) * IUPAH[t] * (1 + SKU[t])
        bas_ = {s: ATR.get((s, 'L2.E1.BASIS_UPAH')) for s in S1}
        u1 = (sum(CAP[t]['jo_s'][s] for s in S1 if bas_[s] == 'JAM') * v('L1.9.TARIF_JAM_HARIAN', t)
              + sum(CAP[t]['ua'][s] * v('L2.E1.TARIF_BORONG', t, s=s) for s in S1 if bas_[s] == 'BORONG')) * IUPAH[t] * (1 + SKU[t])
        if 'borongan gudang lupa indeks upah' in M: u1 = u1 / IUPAH[t]
        uvar = u6 + u1
        put('L2.E6.UPAH_VARIABEL', '', t, u6); put('L2.E1.UPAH_VARIABEL', '', t, u1); put('L2.IF.UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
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
                          ('UTANG_BONUS', bon_b[k]), ('BAYAR_THR', thr_bayar), ('BAYAR_BONUS', bon_bayar), ('DASAR_UPAH', dasar), ('HC', hc)):
                put('L1.9.' + nm, f'k={k}', t, x)

    # ---------------- E. pool, utilisasi, alokasi, beban pokok kedua engine (K-29..K-37, K-129..K-137)
    CO = {}
    for t in T:
        I = IINF[t]
        umum = [SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], peny_tuj(t, 'PABRIK')]
        Lg = SD[t]['LANGSUNG']['tot']
        for e, pb in (('E6', PB6), ('E1', PB1)): put(f'L2.{e}.IF_SDM_DISERAP', '', t, pb * (Lg + sum(umum)))
        put('L2.IF.SDM_DISERAP', '', t, (PB6 + PB1) * (Lg + sum(umum)))
        # --- E6
        uhs = {w: FL[(t, w)]['uhs'] for w in V}; ohs = {w: FL[(t, w)]['ohs'] for w in V}; awak = {w: FL[(t, w)]['awak'] for w in V}
        U = sum(uhs.values())
        hj = {w: dv((VJ if 'utilisasi memakai seluruh volume' in M else SV)[(t, w)], v('L2.E6.LAYANAN_HARI', t, v=w)) for w in V}
        asur = sum(FL[(t, w)]['sedia'] * v('L2.E6.PREMI_UNIT_TAHUN', t, v=w) for w in V) / 12 * I
        if 'asuransi lupa dibagi dua belas' in M: asur *= 12
        ds = lambda n: v('L2.E6.POOL_' + n, t) * I
        izin, bpok, tele, rt = ds('IZIN_DASAR'), ds('BENGKEL_DASAR'), ds('TELEMATIKA_DASAR'), ds('RT_DASAR')
        upok = ds('UTILITAS_DASAR') * (1 + SKE[t]); uger = ds('UTILITAS_TARIF') * U * (1 + SKE[t])
        bger = ds('BENGKEL_TARIF') * (sum(hj.values()) if 'tarif bengkel dikali unit-hari terpakai' in M else U)
        nilai = [x * PB6 for x in umum] + [asur, izin, bpok, tele, upok, rt]
        tunai = asur + izin + bpok + bger + tele + upok + uger + rt
        var = [nilai[j] * v('L2.E6.POOL_VAR_PCT', t, g=G[j]) for j in range(9)]; tet = [nilai[j] - var[j] for j in range(9)]
        util = dv(sum(hj.values()), U); fs = min(F(1), util / v('L2.E6.KAP_NORMAL', t)); serap = [x * fs for x in tet]
        idle = sum(tet) - sum(serap); bas = {'orang': ohs, 'unit': uhs}
        for nm, x in (('POOL_SDM_TL', nilai[0]), ('POOL_STAF', nilai[1]), ('POOL_PENY', nilai[2]), ('POOL_ASURANSI', asur), ('POOL_IZIN', izin),
                      ('POOL_BENGKEL_POKOK', bpok), ('POOL_BENGKEL_GERAK', bger), ('POOL_BENGKEL', bpok + bger), ('POOL_TELEMATIKA', tele),
                      ('POOL_UTILITAS_POKOK', upok), ('POOL_UTILITAS_GERAK', uger), ('POOL_UTILITAS', upok + uger), ('POOL_RT', rt),
                      ('POOL_TUNAI', tunai), ('UTIL_ARMADA', util), ('FAKTOR_SERAP', fs), ('IDLE', idle)): put('L2.E6.' + nm, '', t, x)
        HPPV = {}
        for w in V:
            upah = Lg * (1 if 'upah pengemudi lupa porsi bersama' in M else PB6) * awak[w] / sum(awak.values())
            ger = dv((bger + uger) * uhs[w], U)
            ovh = sum(dv((var[j] + serap[j]) * bas[BASIS[j]][w], sum(bas[BASIS[j]].values())) for j in range(9)) + ger
            b = BO[(t, w)]
            hpp = upah + b['bbm'] + b['awat'] + b['serv'] + b['rus'] + b['uj'] + b['rute'] + b['vend'] + ovh
            HPPV[w] = hpp; pn = sum(RV[(t, w, c)]['neto'] for c in C); mg = dv(pn, VJ[(t, w)]) - dv(hpp, VJ[(t, w)])
            for nm, x in (('UPAH_ARMADA', upah), ('OVH_GERAK', ger), ('OVH_ARMADA', ovh), ('HPP', hpp), ('HARI_JALAN', hj[w]),
                          ('HPP_UNIT', dv(hpp, VJ[(t, w)])), ('HARGA_NETO', dv(pn, VJ[(t, w)])), ('MARGIN_LAYANAN', mg)): put('L2.E6.' + nm, f'v={w}', t, x)
            put('L3.OPS39.GP_SHIPMENT', f'v={w}', t, mg); put('L3.OPS39.GP_PER_KG', f'v={w}', t, dv(mg, sum(RV[(t, w, c)]['mef'] for c in C)))
            put('L3.OPS39.GP_PENAWARAN', f'v={w}', t, sum(v('L3.OPS39.VOL_SHIPMENT', t, v=w, c=c) * (RV[(t, w, c)]['jual'] - RV[(t, w, c)]['buy']) for c in C))
        hpp6 = sum(HPPV.values()) + idle
        ot6 = tunai + sum(BO[(t, w)][k] for w in V for k in ('serv', 'vend', 'rute', 'rus'))   # uang jalan lewat kasbon, K-24 dan K-66
        if 'uang jalan masuk overhead tunai' in M: ot6 += sum(BO[(t, w)]['uj'] for w in V)
        if 'overhead tunai lupa biaya rute' in M: ot6 -= sum(BO[(t, w)]['rute'] for w in V)
        if 'overhead tunai lupa beban carrier' in M: ot6 -= sum(BO[(t, w)]['vend'] for w in V)
        # --- E1
        d1 = lambda i: v(i, t) * I
        lis = d1('L3.OPS39.LISTRIK_GUDANG') * (1 + SKE[t])
        dasar = [lis, d1('L2.E1.POOL_AIR_DASAR'), d1('L2.E1.POOL_PEML_ALAT_DASAR'), d1('L3.OPS39.PEML_GUDANG'), d1('L3.OPS39.KEAMANAN_GUDANG'),
                 d1('L2.E1.POOL_MUTU_DASAR'), d1('L3.OPS39.ASURANSI_GUDANG')]
        jm = CAP[t]['jm']
        glis = d1('L2.E1.POOL_LISTRIK_TARIF') * jm * (1 + SKE[t])
        if 'listrik bertarif lupa indeks inflasi' in M: glis = glis / I
        gair, gal = d1('L2.E1.POOL_AIR_TARIF') * jm, d1('L2.E1.POOL_PEML_ALAT_TARIF') * jm
        ger1 = glis + gair + gal
        umum1 = [x * PB1 for x in umum]
        if 'penyusutan hak guna gudang lupa porsi bersama' in M:
            rou = sum(LS[(t, l)]['peny'] for l in L_); umum1[2] = (umum[2] - rou) * PB1 + rou
        nil1 = umum1 + dasar
        var1 = [nil1[j] * v('L2.E1.POOL_VAR_PCT', t, g=G1[j]) for j in range(10)]; tet1 = [nil1[j] - var1[j] for j in range(10)]
        ser1 = [x * CAP[t]['fs'] for x in tet1]; idle1 = sum(tet1) - sum(ser1)
        up1 = Lg * PB1; ov1 = sum(var1) + sum(ser1) + ger1; ot1 = sum(dasar) + ger1
        for nm, x in (('POOL_SDM_TL', nil1[0]), ('POOL_STAF', nil1[1]), ('POOL_PENY', nil1[2]), ('POOL_LISTRIK', dasar[0] + glis), ('POOL_LISTRIK_GERAK', glis),
                      ('POOL_AIR', dasar[1] + gair), ('POOL_AIR_GERAK', gair), ('POOL_PEML_ALAT', dasar[2] + gal), ('POOL_PEML_ALAT_GERAK', gal),
                      ('POOL_PEML_BANG', dasar[3]), ('POOL_KEAMANAN', dasar[4]), ('POOL_MUTU', dasar[5]), ('POOL_ASURANSI_STOK', dasar[6]),
                      ('POOL_TUNAI', ot1), ('IDLE', idle1)): put('L2.E1.' + nm, '', t, x)
        for nm, x in (('UPAH_PRODUK', up1), ('OVH_GERAK', ger1), ('OVH_PRODUK', ov1), ('BIAYA_LAYAN', up1 + ov1)): put('L2.E1.' + nm, IXP, t, x)
        hpp1 = up1 + ov1 + idle1 + JS[t]['hj']
        put('L3.OPS39.BEBAN_TRUCKING_HANDLING', '', t, BO[(t, V[4])]['vend'] + JS[t]['hj'] + up1 + ov1)
        put('L3.OPS39.TALANGAN_MODEL', '', t, v('L3.OPS39.TALANGAN_BULAN', t) * v('L3.OPS39.HARI_TAGIH_TALANGAN', t) / DAYS[t])
        put('L3.OPS39.AKRUAL_CARRIER', '', t, v('L3.OPS39.PORSI_BELUM_TAGIH', t) * sum(BO[(t, w)]['vend'] for w in V))
        put('L3.OPS39.BIAYA_TAK_TERTAGIH', '', t, -sum(BO[(t, w)]['vend'] for w in V))
        put('L3.OPS39.PENDAPATAN_FORWARDING', '', t, sum(NETC[(t, c)] for c in C)); put('L3.OPS39.BIAYA_PIHAK_KETIGA', '', t, sum(BO[(t, w)]['vend'] for w in V))
        bje = sum(v('L2.E6.BEBAN_JUAL_LAIN', t, c=c) for c in C)
        CO[t] = dict(hpp=hpp6 + hpp1, tunai=ot6 + ot1, bje=bje)
        for nm, x in (('E6.IF_HPP', hpp6), ('E1.IF_HPP', hpp1), ('IF.HPP', hpp6 + hpp1), ('E6.IF_OVH_TUNAI', ot6), ('E1.IF_OVH_TUNAI', ot1),
                      ('E1.IF_PDPT_SAMPINGAN', JS[t]['pj']), ('E6.IF_BELI', sum(INV[(t, m)]['brp'] for m in M_)), ('E1.IF_BELI', F(0)),
                      ('E6.IF_SALDO_PERSEDIAAN', sum(INV[(t, m)]['ev'] for m in M_)),
                      ('E6.IF_ASET_OPS_LAIN', R[('L2.E6.KASBON_SALDO', '')][t] + R[('L2.E6.PIUTANG_KLAIM', '')][t]),
                      ('E6.IF_PL_LAIN', sum(BO[(t, w)]['pulih'] for w in V)), ('IF.BEBAN_JUAL_ENGINE', bje)): put('L2.' + nm, '', t, x)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa('L2.E6.SALDO_BAHAN', m=m) for m in M_)
            + sa('L2.E6.KASBON_SALDO') + sa('L2.E6.PIUTANG_KLAIM') + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI'))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVF = [f for f in FAS if (ATR.get((f, 'L1.12.JENIS')) or txt('L1.12.JENIS', f=f)) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pend = sum(NETC[(t, c)] for c in C) + JS[t]['pj']
        hpp = CO[t]['hpp']
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(VOLC[(t, c)] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C); komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = CO[t]['bje']
        piut = {c: NETC[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A); pl_e = R[('L2.E6.IF_PL_LAIN', '')][t]
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + pl_e
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = (sum(NETC[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + JS[t]['pj']) * TPPN
        if 'PPN keluaran tanpa jasa pendukung' in M: ppnk -= JS[t]['pj'] * TPPN
        beli = R[('L2.E6.IF_BELI', '')][t]
        dlain = gat + CO[t]['tunai'] + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + CO[t]['tunai']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = R[('L2.E6.IF_SALDO_PERSEDIAAN', '')][t]; aol = R[('L2.E6.IF_ASET_OPS_LAIN', '')][t]
        tal = v('L3.OPS39.TALANGAN_BULAN', t) * v('L3.OPS39.HARI_TAGIH_TALANGAN', t) / DAYS[t]
        if 'talangan dibagi hari kerja' in M: tal = tal * DAYS[t] / HK[t]
        put('L1.14.PIUTANG_TALANGAN', '', t, tal)
        mka = tal + sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVF[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + ptg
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
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c)); put('L1.8.KIRIM', f'c={c}', t, VOLC[(t, c)] * v('L1.8.KIRIM_UNIT', t, c=c))
        put('L3.OPS39.PIUTANG_USAHA', '', t, sum(piut.values()))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov), ('KAS_SEBELUM_REVOLVER', pre)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    return R


# ---------------- TB menurut bagian O.2
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    def icum(i, sg, t, **kw): return sg * sum(v(i, u, **kw) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {
        'ARM_PDPT_DASAR': [('L2.E6.PDPT_KOTOR', -1)], 'ARM_PDPT_TAMBAHAN': [('L2.E6.PDPT_TAMBAHAN', -1)], 'ARM_PDPT_LEWAT': [('L2.E6.PDPT_LEWAT', -1)],
        'POTONGAN': [('L2.E6.DISKON', 1)], 'KLAIM': [('L2.E6.KLAIM', 1)], 'ARM_PDPT_KLAIM': [('L2.E6.KLAIM_PULIH', -1)],
        'ARM_BBM': [('L2.E6.BEBAN_BBM', 1)], 'ARM_BAHAN_AWAT': [('L2.E6.BEBAN_BAHAN_AWAT', 1)], 'ARM_INPUT_LAIN': [('L2.E6.BEBAN_INPUT_LAIN', 1)],
        'ARM_SERVIS': [('L2.E6.BEBAN_SERVIS', 1)], 'ARM_DARURAT': [('L2.E6.DARURAT', 1)], 'ARM_UJ': [('L2.E6.BEBAN_UJ', 1)],
        'ARM_RUTE': [('L2.E6.BEBAN_RUTE', 1)], 'ARM_TANGANI': [('L2.E6.BEBAN_TANGANI', 1)], 'ARM_SEWA_VENDOR': [('L2.E6.SEWA_VENDOR', 1)],
        'OVH_ARM_ASURANSI': [('L2.E6.POOL_ASURANSI', 1)], 'OVH_ARM_IZIN': [('L2.E6.POOL_IZIN', 1)], 'OVH_ARM_BENGKEL': [('L2.E6.POOL_BENGKEL', 1)],
        'OVH_ARM_TELEMATIKA': [('L2.E6.POOL_TELEMATIKA', 1)], 'OVH_ARM_UTILITAS': [('L2.E6.POOL_UTILITAS', 1)], 'OVH_ARM_RT': [('L2.E6.POOL_RT', 1)],
        'IDLE': [('L2.E6.IDLE', 1), ('L2.E1.IDLE', 1)], 'PDPT_JASA': [('L2.E1.PDPT_JASA', -1)], 'HPP_JASA': [('L2.E1.HPP_JASA', 1)],
        'GDG_LISTRIK': [('L2.E1.POOL_LISTRIK', 1)], 'GDG_AIR': [('L2.E1.POOL_AIR', 1)], 'GDG_PEML_ALAT': [('L2.E1.POOL_PEML_ALAT', 1)],
        'GDG_PEML_BANG': [('L2.E1.POOL_PEML_BANG', 1)], 'GDG_KEAMANAN': [('L2.E1.POOL_KEAMANAN', 1)], 'GDG_MUTU': [('L2.E1.POOL_MUTU', 1)],
        'GDG_ASURANSI': [('L2.E1.POOL_ASURANSI_STOK', 1)],
        'PROMOSI': [('L1.8.PROMOSI', 1)], 'KOMISI': [('L1.8.KOMISI', 1)], 'KIRIM': [('L1.8.KIRIM', 1)],
        'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)],
        'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)], 'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],
    }
    for g in GA: LR['GA_' + g] = [('L1.10.' + g, 1)]
    INPUT_LR = {'IMBALAN': ('L1.9.IMBALAN_KERJA', 1), 'LAIN_LAIN': ('L1.15.LAIN_LAIN', -1), 'PDPT_BUNGA': ('L1.15.PDPT_BUNGA', -1),
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items(): out[(ak, t)] = icum(i, sg, t)
        out[('JUAL_KHUSUS', t)] = sum(icum('L2.E6.BEBAN_JUAL_LAIN', 1, t, c=c) for c in C)
        out[('LISTING', t)] = sum(icum('L1.8.LISTING', 1, t, c=c) for c in C)
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'ARM_PERS_OPS': ('L2.E6.SALDO_BAHAN', 1), 'ARM_UM_OPS': ('L2.E6.KASBON_SALDO', 1), 'ARM_PIUTANG_KLAIM': ('L2.E6.PIUTANG_KLAIM', 1),
               'PIUTANG_TALANGAN': ('L1.14.PIUTANG_TALANGAN', 1),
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
    for r in csv.DictReader(open('/tmp/s7/f/OPS-39/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-39/tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(1e-6, 1e-11 * abs(float(b)))
    except (TypeError, ValueError): return False


if __name__ == '__main__':
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key); n += 1
            if m is None: print('TIDAK ADA DI MESIN', i, ix, t); bad += 1; continue
            if m == '' and x == 0: continue
            if not sama(m, x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'baris: {n} sel dibanding, {bad} beda')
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
    print(f'TB: {nt} sel ({len(akun_m)} akun x {len(T)}), {bt} beda; akun tangan bukan di mesin:', sorted({a for a, _ in TB} - akun_m))
