"""Hitung tangan OPS-38 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/s7/f/OPS-38 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum disesuaikan dari OPS-34/tertutup/hitung_tangan.py
(registry L1 dan L2-IF identik); engine E6 mengikuti kebijakan OPS-41 (skenario_ops41/hitung.py) dengan pengisi lapis khusus OPS-38.
Semua angka dibaca dari masukan/. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-38/'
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
BUNKER = 'bunker'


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
    PB = v('L2.E6.PORSI_BERSAMA')
    JPH = v('L3.OPS38.JAM_PER_HARI')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ---------------- B. armada (K-10, K-11)
    FL = {}
    for w in V:
        akhir = sa('L2.E6.UNIT_AKHIR', v=w)
        for t in T:
            sedia = akhir; beli = v('L3.OPS38.PEMBELIAN_KAPAL', t, v=w); lepas = v('L3.OPS38.PELEPASAN_KAPAL', t, v=w)
            akhir = sedia + beli - lepas
            off = dv(v('L3.OPS38.JAM_OFF_HIRE', t, v=w), JPH) + v('L3.OPS38.HARI_DOCKING', t, v=w)
            if 'hari tidak siap lupa hari docking' in M: off = dv(v('L3.OPS38.JAM_OFF_HIRE', t, v=w), JPH)
            hs = HK[t] + v('L3.OPS38.HARI_LIBUR_OPERASI', t, v=w) - off
            if 'hari siap memakai hari kalender' in M: hs = DAYS[t] + v('L3.OPS38.HARI_LIBUR_OPERASI', t, v=w) - off
            awak = sedia * v('L3.OPS38.AWAK_PER_KAPAL', t, v=w)
            FL[(t, w)] = dict(sedia=sedia, beli=beli, lepas=lepas, akhir=akhir, off=off, hs=hs, uhs=sedia * hs, awak=awak, ohs=awak * hs)
            ix = f'v={w}'
            for nm, x in (('UNIT_AKHIR', akhir), ('UNIT_TERSEDIA', sedia), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', sedia * hs), ('HC_V', awak),
                          ('HARI_ORANG', awak * hs), ('HARI_OFF_TOTAL', sedia * off),
                          ('HARI_TUTUP', sedia * (DAYS[t] - HK[t] - v('L3.OPS38.HARI_LIBUR_OPERASI', t, v=w)))):
                put('L2.E6.' + nm, ix, t, x)
            put('L3.OPS38.HARI_TIDAK_SIAP', ix, t, off)

    # ---------------- B. voyage, waktu, pendapatan (K-12..K-16)
    RV = {}
    for t in T:
        for w in V:
            for c in C:
                g_ = lambda i: v('L3.OPS38.' + i, t, v=w, c=c)
                layar = dv(g_('MIL_VOYAGE'), v('L3.OPS38.MIL_PER_HARI', t, v=w))
                jpel = g_('JAM_NOR') + g_('JAM_MUAT') + g_('JAM_TUNGGU') + g_('JAM_BONGKAR')
                pel = dv(jpel, JPH); tunda = dv(g_('JAM_TUNDA'), JPH)
                hv = layar + pel + tunda
                if 'hari voyage lupa hari tunda' in M: hv = layar + pel
                vol = g_('VOL_VOYAGE') * (1 + SKV[t])
                sub_pct = v('L2.E6.SUBKON_PCT', t, v=w, c=c)
                sub = vol * sub_pct; sendiri = vol - sub
                kap = v('L3.OPS38.KAP_TON', t, v=w); muat = g_('TON_MUAT'); mef = min(muat, kap)
                if 'muatan efektif tidak dibatasi kapasitas' in M: mef = muat
                if kosong('L3.OPS38.TARIF_SEWA_HARI', t, v=w, c=c): harga = g_('TARIF_TON') * mef
                else:
                    harga = g_('TARIF_SEWA_HARI') * hv
                    if 'sewa per hari dikali hari layar saja' in M: harga = g_('TARIF_SEWA_HARI') * layar
                hbp = harga * (1 + SKH[t])
                kot = vol * hbp
                lewat_j = max(F(0), jpel - g_('JAM_IZIN'))
                tdj = dv(g_('TARIF_DEM_HARI'), JPH)
                tamb = vol * v('L2.E6.TAMBAHAN_UNIT', t, v=w, c=c)
                lewat = vol * lewat_j * tdj
                if 'demurrage hanya armada sendiri' in M: lewat = sendiri * lewat_j * tdj
                pot = kot * v('L2.E6.DISKON_PCT', t, v=w, c=c)
                kpct = g_('SUSUT_PCT') * g_('PORSI_TANGGUNG')
                klaim = kot * kpct
                if 'klaim susut setelah potongan' in M: klaim = (kot - pot) * kpct
                neto = kot + tamb + lewat - pot - klaim
                RV[(t, w, c)] = dict(layar=layar, pel=pel, tunda=tunda, hv=hv, vol=vol, sub=sub, sendiri=sendiri, mef=mef, harga=harga,
                                     kot=kot, lewat_j=lewat_j, tdj=tdj, lewat=lewat, pot=pot, klaim=klaim, neto=neto, tamb=tamb, jpel=jpel)
                ix = f'v={w}|c={c}'
                for nm, x in (('HARI_LAYAR', layar), ('HARI_PELABUHAN', pel), ('HARI_TUNDA', tunda), ('HARI_VOYAGE', hv), ('HARGA_VOYAGE', harga),
                              ('LAYTIME_PAKAI', jpel), ('JAM_LEWAT_LAYTIME', lewat_j), ('TARIF_DEM_JAM', tdj), ('DEMURRAGE_VOYAGE', lewat_j * tdj),
                              ('KLAIM_SUSUT_PCT', kpct), ('TON_BONGKAR', muat * (1 - g_('SUSUT_PCT')))):
                    put('L3.OPS38.' + nm, ix, t, x)
                for nm, x in (('VOL_BP', vol), ('VOL_SENDIRI', sendiri), ('VOL_SUBKON', sub), ('HARGA_BP', hbp), ('PDPT_KOTOR', kot),
                              ('PDPT_TAMBAHAN', tamb), ('PDPT_LEWAT', lewat), ('DISKON', pot), ('KLAIM', klaim), ('PDPT_NETO', neto),
                              ('MUATAN_EFEKTIF', mef)):
                    put('L2.E6.' + nm, ix, t, x)
    NETC = {(t, c): sum(RV[(t, w, c)]['neto'] for w in V) for t in T for c in C}
    VOLC = {(t, c): sum(RV[(t, w, c)]['vol'] for w in V) for t in T for c in C}
    SV = {(t, w): sum(RV[(t, w, c)]['sendiri'] for c in C) for t in T for w in V}
    for t in T:
        for c in C:
            put('L2.E6.IF_PDPT_NETO', f'c={c}', t, NETC[(t, c)]); put('L2.E6.IF_VOL_JUAL', f'c={c}', t, VOLC[(t, c)])
        for w in V:
            put('L2.E6.VOL_SENDIRI_V', f'v={w}', t, SV[(t, w)])
            put('L2.E6.VOL_JUAL_V', f'v={w}', t, sum(RV[(t, w, c)]['vol'] for c in C))
            hvr = dv(sum(RV[(t, w, c)]['sendiri'] * RV[(t, w, c)]['hv'] for c in C), SV[(t, w)])
            if 'hari voyage rata-rata tidak tertimbang' in M:
                cs = [c for c in C if RV[(t, w, c)]['sendiri']]; hvr = sum(RV[(t, w, c)]['hv'] for c in cs) / len(cs)
            lh = dv(F(1), hvr)
            FL[(t, w)]['lh'] = lh; FL[(t, w)]['hvr'] = hvr
            put('L3.OPS38.HARI_VOYAGE_RATA', f'v={w}', t, hvr); put('L3.OPS38.VOYAGE_PER_HARI', f'v={w}', t, lh)
            put('L2.E6.KAP_LAYANAN', f'v={w}', t, FL[(t, w)]['uhs'] * lh)

    # ---------------- C. aktivitas (hari layar) dan input (K-20..K-23)
    OP = {}
    for t in T:
        for w in V:
            muat = sum(RV[(t, w, c)]['sendiri'] * RV[(t, w, c)]['layar'] for c in C)
            kp = v('L3.OPS38.BALLAST_PCT', t, v=w)
            tot = dv(muat, 1 - kp)
            if 'ballast ditambahkan sebagai persen hari bermuatan' in M: tot = muat * (1 + kp)
            std = {m: (v('L3.OPS38.BBM_PER_HARI', t, v=w) if m == BUNKER else v('L2.E6.STANDAR', t, v=w, m=m)) for m in M_}
            pakai = {m: tot * std[m] * (1 + v('L2.E6.SELISIH_PAKAI', t, m=m)) for m in M_}
            OP[(t, w)] = dict(muat=muat, tot=tot, pakai=pakai)
            put('L2.E6.JARAK_MUAT', f'v={w}', t, muat); put('L2.E6.JARAK_TOTAL', f'v={w}', t, tot); put('L2.E6.JARAK_KOSONG', f'v={w}', t, tot - muat)
            for m in M_:
                put('L2.E6.PAKAI_STD', f'v={w}|m={m}', t, tot * std[m]); put('L2.E6.PAKAI', f'v={w}|m={m}', t, pakai[m])
    PM = {(t, m): sum(OP[(t, w)]['pakai'][m] for w in V) for t in T for m in M_}
    INV = {}
    for m in M_:
        su, sv = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            hl = v('L3.OPS38.HARGA_BUNKER', t) if m == BUNKER else v('L2.E6.HARGA_LOKAL', t, m=m)
            pe = v('L2.E6.PORSI_ENERGI', t, m=m)
            harga = (hl + v('L2.E6.HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            target = PM[(nxt(i), m)] * v('L3.OPS38.HARI_ROB', t, m=m) / DAYS[t]
            if 'target stok memakai pemakaian bulan itu' in M: target = PM[(t, m)] * v('L3.OPS38.HARI_ROB', t, m=m) / DAYS[t]
            beli = max(F(0), PM[(t, m)] + target - su)
            brp = beli * harga
            avg = dv(sv + brp, su + beli)
            if 'beban input dinilai harga beli' in M: avg_b = harga
            else: avg_b = avg
            npk = PM[(t, m)] * avg
            ak = su + beli - PM[(t, m)]; ev = sv + brp - npk
            INV[(t, m)] = dict(harga=harga, target=target, beli=beli, brp=brp, avg=avg, avg_b=avg_b, npk=npk, ak=ak, ev=ev)
            ix = f'm={m}'
            for nm, x in (('PAKAI_M', PM[(t, m)]), ('HARGA_INPUT', harga), ('STOK_TARGET', target), ('BELI_UNIT', beli), ('STOK_UNIT', ak),
                          ('BELI_RP', brp), ('HARGA_RATA', avg), ('PAKAI_RP', npk), ('SALDO_BAHAN', ev)):
                put('L2.E6.' + nm, ix, t, x)
            su, sv = ak, ev
    BO = {}
    for t in T:
        I = IINF[t]
        for w in V:
            bin_ = {m: OP[(t, w)]['pakai'][m] * INV[(t, m)]['avg_b'] for m in M_}
            kel = {m: ATR.get((m, 'L3.OPS38.KELOMPOK_INPUT'), '') for m in M_}
            bbm = sum(bin_[m] for m in M_ if kel[m] == 'BBM'); awat = sum(bin_[m] for m in M_ if kel[m] == 'PERAWATAN')
            lain = sum(bin_[m] for m in M_ if kel[m] == 'LAIN')
            uj = sum(RV[(t, w, c)]['sendiri'] * v('L2.E6.UJ_LAYANAN', t, v=w, c=c) for c in C) * I
            if 'uang jalan lupa indeks inflasi' in M: uj = uj / I
            rute = sum(RV[(t, w, c)]['sendiri'] * v('L3.OPS38.PELABUHAN_VOYAGE', t, v=w, c=c) for c in C) * I
            if 'biaya pelabuhan dari seluruh voyage' in M: rute = sum(RV[(t, w, c)]['vol'] * v('L3.OPS38.PELABUHAN_VOYAGE', t, v=w, c=c) for c in C) * I
            tang = sum(RV[(t, w, c)]['sendiri'] * RV[(t, w, c)]['mef'] * v('L2.E6.TARIF_TANGANI', t, v=w, c=c) for c in C) * I
            vend = sum(RV[(t, w, c)]['sub'] * v('L2.E6.TARIF_VENDOR', t, v=w, c=c) for c in C)
            serv = (OP[(t, w)]['tot'] * v('L2.E6.SERVIS_KM', t, v=w) + FL[(t, w)]['sedia'] * v('L3.OPS38.SERVIS_BULAN_KAPAL', t, v=w)) * I
            if 'servis per hari layar dari hari bermuatan' in M:
                serv = (OP[(t, w)]['muat'] * v('L2.E6.SERVIS_KM', t, v=w) + FL[(t, w)]['sedia'] * v('L3.OPS38.SERVIS_BULAN_KAPAL', t, v=w)) * I
            rus = v('L2.E6.DARURAT', t, v=w); pulih = rus * v('L2.E6.KLAIM_PULIH_PCT', t, v=w)
            BO[(t, w)] = dict(bin=bin_, bbm=bbm, awat=awat, lain=lain, uj=uj, rute=rute, tang=tang, vend=vend, serv=serv, rus=rus, pulih=pulih)
            ix = f'v={w}'
            for m in M_: put('L2.E6.BIAYA_INPUT', f'v={w}|m={m}', t, bin_[m])
            for nm, x in (('BEBAN_BBM', bbm), ('BEBAN_BAHAN_AWAT', awat), ('BEBAN_INPUT_LAIN', lain), ('BEBAN_UJ', uj), ('BEBAN_RUTE', rute),
                          ('BEBAN_TANGANI', tang), ('SEWA_VENDOR', vend), ('BEBAN_SERVIS', serv), ('KLAIM_PULIH', pulih), ('DARURAT', rus)):
                put('L2.E6.' + nm, ix, t, x)
            for c in C:
                bbmv = dv(RV[(t, w, c)]['layar'], 1 - v('L3.OPS38.BALLAST_PCT', t, v=w)) * v('L3.OPS38.BBM_PER_HARI', t, v=w) * INV[(t, BUNKER)]['avg']
                put('L3.OPS38.BBM_VOYAGE', f'v={w}|c={c}', t, bbmv)
                put('L3.OPS38.BIAYA_VOYAGE', f'v={w}|c={c}', t, bbmv + v('L3.OPS38.PELABUHAN_VOYAGE', t, v=w, c=c))
        put('L2.E6.KASBON_SALDO', '', t, sum(BO[(t, w)]['uj'] for w in V) * v('L2.E6.HARI_KASBON', t) / DAYS[t])
        # K-27: klaim bulan itu + sisa klaim bulan lalu (revisi 11)
        hkl = v('L2.E6.HARI_KLAIM', t); tl = T[T.index(t) - 1] if t != T[0] else None
        kl = lambda b: sum(BO[(b, w)]['pulih'] for w in V)
        bag_ini = F(hkl) / DAYS[t]
        if 'porsi klaim bulan itu tidak dibatasi satu' not in M: bag_ini = min(F(1), bag_ini)
        bag_lalu = F(0)
        if tl and 'piutang klaim tanpa sisa klaim bulan lalu' not in M:
            bag_lalu = max(F(0), F(hkl) - DAYS[t]) / (DAYS[tl] if 'kelebihan hari klaim dibagi hari kalender bulan itu' not in M else DAYS[t])
            if 'porsi klaim bulan lalu tidak dibatasi satu' not in M: bag_lalu = min(F(1), bag_lalu)
        pk = kl(t) * bag_ini + (kl(tl) * bag_lalu if tl else 0)
        put('L2.E6.CEK_HARI_KLAIM', '', t, min(F(0), DAYS[t] + DAYS[tl] - F(hkl)) if tl else F(0))
        put('L2.E6.PIUTANG_KLAIM', '', t, pk)

    # ---------------- D. aset kelolaan engine (K-28, K-28a, K-28b)
    EA = {}
    for w in V:
        ds = sa('L2.E6.DOCKING_SALDO', v=w); dasal = ds; dsisa = ds
        nb = sa('L2.E6.ASET_UNIT_SALDO', v=w); uk = sa('L2.E6.UNIT_KELOLA', v=w); uasal = nb; usisa = nb
        bruto = F(0); br_l = {}                                    # harga perolehan pembelian yang masih dimiliki; yang ikut dilepas per bulan
        for t in T:
            bayar = v('L3.OPS38.ANGGARAN_DOCKING', t, v=w)
            am_baru = sum(v('L3.OPS38.ANGGARAN_DOCKING', tb, v=w) / v('L3.OPS38.INTERVAL_DOCK', tb, v=w) for tb in T
                          if v('L3.OPS38.ANGGARAN_DOCKING', tb, v=w) and mi(tb) <= mi(t) < mi(tb) + v('L3.OPS38.INTERVAL_DOCK', tb, v=w))
            if kosong('L2.E6.DOCKING_SISA_UMUR', t, v=w): am_buka = F(0)
            else:
                am_buka = min(dsisa, dasal / v('L2.E6.DOCKING_SISA_UMUR', t, v=w))
                if 'amortisasi docking pembuka dari sisa saldo' in M: am_buka = min(dsisa, dsisa / v('L2.E6.DOCKING_SISA_UMUR', t, v=w))
            dsisa -= am_buka
            ds = ds + bayar - am_baru - am_buka
            # pelepasan K-28b
            lepas = min(v('L2.E6.UNIT_LEPAS_KELOLA', t, v=w), uk)
            if 'unit kelolaan dilepas tidak dibatasi' in M: lepas = v('L2.E6.UNIT_LEPAS_KELOLA', t, v=w)
            bpu = F(0) if uk == 0 else nb / uk
            if 'nilai buku per unit memakai unit armada' in M: bpu = F(0) if uk == 0 else nb / FL[(t, w)]['sedia']
            blepas = lepas * bpu
            hasil = lepas * v('L2.E6.HASIL_LEPAS_UNIT', t, v=w)
            laba = hasil - blepas
            # K-28a
            beli = FL[(t, w)]['beli']; capex = beli * v('L2.E6.HARGA_UNIT', t, v=w)
            # revisi 10: unit yang dilepas tidak disusutkan sejak bulan lepas; porsi rata-rata per kelas (K-28a, K-28b)
            porsi = dv(lepas, uk if 'porsi unit dilepas dibagi seluruh armada bukan unit kelolaan' not in M else FL[(t, w)]['sedia'])
            br_l[t] = porsi * bruto; bruto = bruto + capex - br_l[t]
            if 'cicilan saldo pembuka unit tidak turun sesudah unit dilepas' not in M: uasal *= 1 - porsi
            usisa0 = usisa * (1 - porsi); usisa = usisa0
            if kosong('L2.E6.UNIT_SISA_UMUR', t, v=w): pbuka = F(0)
            else: pbuka = min(usisa, uasal / v('L2.E6.UNIT_SISA_UMUR', t, v=w), nb - blepas)
            cic = sum(FL[(tb, w)]['beli'] * v('L2.E6.HARGA_UNIT', tb, v=w) / v('L2.E6.UMUR_UNIT', tb, v=w) for tb in T
                      if FL[(tb, w)]['beli'] and mi(tb) <= mi(t) < mi(tb) + v('L2.E6.UMUR_UNIT', tb, v=w))
            if 'cicilan pembelian tidak turun sesudah unit dilepas' not in M:
                cic -= sum(br_l[tb] / v('L2.E6.UMUR_UNIT', tb, v=w) for tb in br_l if br_l[tb] and mi(tb) <= mi(t) < mi(tb) + v('L2.E6.UMUR_UNIT', tb, v=w))
            pbaru = max(F(0), min(cic, nb + capex - blepas - pbuka))
            if 'penyusutan unit baru mulai bulan berikut' in M:
                cic = sum(FL[(tb, w)]['beli'] * v('L2.E6.HARGA_UNIT', tb, v=w) / v('L2.E6.UMUR_UNIT', tb, v=w) for tb in T
                          if FL[(tb, w)]['beli'] and mi(tb) < mi(t) <= mi(tb) + v('L2.E6.UMUR_UNIT', tb, v=w))
                pbaru = min(cic, nb + capex - blepas - pbuka)
            usisa -= pbuka
            nb0, uk0 = nb, uk
            nb = nb + capex - pbuka - pbaru - blepas
            uk = uk + beli - lepas
            EA[(t, w)] = dict(bayar=bayar, am=am_baru + am_buka, ds=ds, lepas=lepas, bpu=bpu, blepas=blepas, hasil=hasil, laba=laba,
                              capex=capex, peny=pbuka + pbaru, nb=nb, uk=uk)
            ix = f'v={w}'
            for nm, x in (('DOCKING_AMORT_BARU', am_baru), ('DOCKING_AMORT_BUKA', am_buka), ('DOCKING_AMORT', am_baru + am_buka),
                          ('DOCKING_SALDO', ds), ('DOCKING_BUKA_AKHIR', dsisa), ('LEPAS_KELOLA', lepas), ('BUKU_PER_UNIT', bpu),
                          ('BUKU_LEPAS', blepas), ('LABA_LEPAS', laba), ('CAPEX_UNIT', capex), ('PENY_UNIT_BUKA', pbuka),
                          ('PENY_UNIT_BARU', pbaru), ('PENY_UNIT', pbuka + pbaru), ('ASET_UNIT_SALDO', nb), ('UNIT_KELOLA', uk),
                          ('UNIT_BUKA_AKHIR', usisa), ('UNIT_BUKA_ASAL', uasal), ('UNIT_BUKA_AWAL', usisa0), ('PORSI_LEPAS', porsi),
                          ('BRUTO_LEPAS', br_l[t]), ('BRUTO_BARU', bruto), ('CAPEX_SUSUT', capex - br_l[t]), ('UNIT_LEPAS_LAMA', FL[(t, w)]['lepas'] - lepas)):
                put('L2.E6.' + nm, ix, t, x)
    for t in T:
        put('L3.OPS38.DOCKING_DIKAPITALISASI', '', t, sum(EA[(t, w)]['ds'] for w in V))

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
        uvar = (jam * v('L1.9.TARIF_JAM_HARIAN', t) + premi) * IUPAH[t] * (1 + SKU[t])
        if 'upah variabel lupa indeks upah' in M: uvar = (jam * v('L1.9.TARIF_JAM_HARIAN', t) + premi) * (1 + SKU[t])
        put('L2.E6.JAM_ORANG_HARIAN', '', t, jam); put('L2.E6.UPAH_VARIABEL', '', t, uvar)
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

    # ---------------- E. pool, utilisasi, alokasi, upah awak (K-29..K-37)
    CO = {}
    for i, t in enumerate(T):
        I = IINF[t]
        uhs = {w: FL[(t, w)]['uhs'] for w in V}; ohs = {w: FL[(t, w)]['ohs'] for w in V}; awak = {w: FL[(t, w)]['awak'] for w in V}
        U = sum(uhs.values())
        asur = sum(FL[(t, w)]['sedia'] * v('L3.OPS38.PREMI_KAPAL', t, v=w) for w in V) / 12 * I
        if 'asuransi lupa dibagi dua belas' in M: asur = asur * 12
        izin = v('L2.E6.POOL_IZIN_DASAR', t) * I; bpok = v('L2.E6.POOL_BENGKEL_DASAR', t) * I
        bger = v('L2.E6.POOL_BENGKEL_TARIF', t) * U * I
        if 'tarif bengkel dikali unit-hari terpakai' in M:
            bger = v('L2.E6.POOL_BENGKEL_TARIF', t) * sum(SV[(t, w)] / FL[(t, w)]['lh'] for w in V) * I
        tele = v('L2.E6.POOL_TELEMATIKA_DASAR', t) * I
        upok = v('L2.E6.POOL_UTILITAS_DASAR', t) * I * (1 + SKE[t]); uger = v('L2.E6.POOL_UTILITAS_TARIF', t) * U * I * (1 + SKE[t])
        rt = v('L2.E6.POOL_RT_DASAR', t) * I
        peny_p = (peny_tuj(t, 'PABRIK')) * PB
        nilai = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_p, asur, izin, bpok, tele, upok, rt]
        if 'bagian mengikuti kegiatan ikut nilai pool' in M: nilai[5] = bpok + bger
        tunai = asur + izin + bpok + bger + tele + upok + uger + rt
        var = [nilai[j] * v('L2.E6.POOL_VAR_PCT', t, g=G[j]) for j in range(9)]
        tet = [nilai[j] - var[j] for j in range(9)]
        hj = {w: dv(SV[(t, w)], FL[(t, w)]['lh']) for w in V}
        if 'utilisasi memakai seluruh volume' in M:
            hj = {w: dv(sum(RV[(t, w, c)]['vol'] for c in C), FL[(t, w)]['lh']) for w in V}
        util = dv(sum(hj.values()), U)
        fs = min(F(1), util / v('L2.E6.KAP_NORMAL', t))
        serap = [tet[j] * fs for j in range(9)]
        idle = sum(tet) - sum(serap)
        bas = {'orang': ohs, 'unit': uhs}
        alok = {w: [dv((var[j] + serap[j]) * bas[BASIS[j]][w], sum(bas[BASIS[j]].values())) for j in range(9)] for w in V}
        ger = {w: dv(bger * uhs[w], U) + dv(uger * uhs[w], U) for w in V}
        if 'bagian bertarif bengkel dibagi menurut orang-hari' in M:
            ger = {w: dv(bger * ohs[w], sum(ohs.values())) + dv(uger * uhs[w], U) for w in V}
        Lg = SD[t]['LANGSUNG']; AW = sum(awak.values())
        for nm, x in (('POOL_SDM_TL', nilai[0]), ('POOL_STAF', nilai[1]), ('POOL_PENY', peny_p), ('POOL_ASURANSI', asur), ('POOL_IZIN', izin),
                      ('POOL_BENGKEL_POKOK', bpok), ('POOL_BENGKEL_GERAK', bger), ('POOL_BENGKEL', bpok + bger), ('POOL_TELEMATIKA', tele),
                      ('POOL_UTILITAS_POKOK', upok), ('POOL_UTILITAS_GERAK', uger), ('POOL_UTILITAS', upok + uger), ('POOL_RT', rt),
                      ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', bger + uger), ('UTIL_ARMADA', util), ('FAKTOR_SERAP', fs), ('IDLE', idle)):
            put('L2.E6.' + nm, '', t, x)
        for j, g in enumerate(G):
            for nm, x in (('POOL_NILAI', nilai[j]), ('POOL_VAR', var[j]), ('POOL_TETAP', tet[j]), ('TETAP_DISERAP', serap[j])):
                put('L2.E6.' + nm, f'g={g}', t, x)
            for w in V: put('L2.E6.ALOKASI', f'g={g}|v={w}', t, alok[w][j])
        HPPV = {}
        for w in V:
            upah = Lg['tot'] * PB * awak[w] / AW
            uvar_w = R[('L2.E6.UPAH_VARIABEL', '')][t] * awak[w] / AW
            ovh = sum(alok[w]) + ger[w]
            if 'bagian mengikuti kegiatan tidak masuk overhead' in M: ovh = sum(alok[w])
            ovh_var = sum(dv(var[j] * bas[BASIS[j]][w], sum(bas[BASIS[j]].values())) for j in range(9)) + ger[w]
            b = BO[(t, w)]; e = EA[(t, w)]
            hpp = (upah + b['bbm'] + b['awat'] + b['lain'] + b['serv'] + b['rus'] + b['uj'] + b['rute'] + b['tang'] + b['vend']
                   + e['am'] + e['peny'] + ovh)
            hppvar = uvar_w + b['bbm'] + b['awat'] + b['lain'] + b['uj'] + b['rute'] + b['tang'] + b['vend'] + ovh_var
            HPPV[w] = hpp
            ix = f'v={w}'
            vj = sum(RV[(t, w, c)]['vol'] for c in C)
            pn = sum(RV[(t, w, c)]['neto'] for c in C)
            for nm, x in (('UPAH_ARMADA', upah), ('UPAH_VAR_ARMADA', uvar_w), ('OVH_GERAK', ger[w]), ('OVH_ARMADA', ovh), ('OVH_VAR_ARMADA', ovh_var),
                          ('HPP', hpp), ('HPP_VAR', hppvar), ('HARI_JALAN', hj[w]), ('UTILISASI', dv(hj[w], uhs[w])),
                          ('HARI_MENGANGGUR', uhs[w] - hj[w]), ('HPP_UNIT', dv(hpp, vj)), ('HARGA_NETO', dv(pn, vj)),
                          ('MARGIN_LAYANAN', dv(pn, vj) - dv(hpp, vj)), ('MARGIN_PCT', dv(dv(pn, vj) - dv(hpp, vj), dv(pn, vj))),
                          ('PDPT_HARI', dv(pn, uhs[w])), ('HPP_HARI', dv(hpp, uhs[w])), ('MARGIN_HARI', dv(pn, uhs[w]) - dv(hpp, uhs[w]))):
                put('L2.E6.' + nm, ix, t, x)
            # memo lapis khusus per kelas
            put('L3.OPS38.AWAK_HARI', ix, t, dv(upah, uhs[w]))
            put('L3.OPS38.PENY_HARI', ix, t, dv(alok[w][2] + e['am'], uhs[w]))
            put('L3.OPS38.BIAYA_KAPAL_HARI', ix, t, dv(upah + b['serv'] + ovh + e['am'], uhs[w]))
            tce = dv(sum(RV[(t, w, c)]['kot'] + RV[(t, w, c)]['tamb'] + RV[(t, w, c)]['lewat'] for c in C) - b['bbm'] - b['rute'], hj[w])
            put('L3.OPS38.TCE_HARI', ix, t, tce)
            put('L3.OPS38.UTIL_KALENDER', ix, t, dv(hj[w], FL[(t, w)]['sedia'] * DAYS[t]))
            put('L3.OPS38.MARGIN_HARI_KAPAL', ix, t, dv(pn, uhs[w]) - dv(hpp, uhs[w]))
        hpp_tot = sum(HPPV.values()) + idle
        bje = sum(v('L2.E6.BEBAN_JUAL_LAIN', t, c=c) for c in C)
        ovh_tunai = tunai + sum(BO[(t, w)]['serv'] + BO[(t, w)]['vend'] + BO[(t, w)]['rute'] + BO[(t, w)]['rus'] + BO[(t, w)]['tang'] for w in V)      # tanpa uang jalan
        if 'uang jalan ikut akrual utang lain dan PPN masukan' in M: ovh_tunai += sum(BO[(t, w)]['uj'] for w in V)
        CO[t] = dict(hpp=hpp_tot, idle=idle, tunai=ovh_tunai, bje=bje, pool_tunai=tunai)
        for nm, x in (('IF_HPP', hpp_tot), ('IF_OVH_TUNAI', ovh_tunai), ('IF_BEBAN_JUAL_ENGINE', bje),
                      ('IF_BELI', sum(INV[(t, m)]['brp'] for m in M_)), ('IF_SALDO_PERSEDIAAN', sum(INV[(t, m)]['ev'] for m in M_)),
                      ('IF_ASET_OPS_LAIN', R[('L2.E6.KASBON_SALDO', '')][t] + R[('L2.E6.PIUTANG_KLAIM', '')][t]),
                      ('IF_PL_LAIN', sum(BO[(t, w)]['pulih'] + EA[(t, w)]['laba'] for w in V)),
                      ('IF_ASET_TETAP_LAIN', sum(EA[(t, w)]['ds'] + EA[(t, w)]['nb'] for w in V)),
                      ('IF_CAPEX_LAIN', sum(EA[(t, w)]['bayar'] + EA[(t, w)]['capex'] for w in V)),
                      ('IF_PELEPASAN_LAIN', sum(EA[(t, w)]['hasil'] for w in V)), ('IF_LABA_LEPAS_LAIN', sum(EA[(t, w)]['laba'] for w in V)),
                      ('IF_PENY_LAIN', sum(EA[(t, w)]['am'] + EA[(t, w)]['peny'] for w in V)),
                      ('IF_HC_BUTUH', sum(FL[(t, w)]['awak'] for w in V))):
            put('L2.E6.' + nm, '', t, x)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa('L2.E6.SALDO_BAHAN', m=m) for m in M_)
            + sa('L2.E6.KASBON_SALDO') + sa('L2.E6.PIUTANG_KLAIM') + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI'))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVF = [f for f in FAS if (ATR.get((f, 'L1.12.JENIS')) or txt('L1.12.JENIS', f=f)) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pend = sum(NETC[(t, c)] for c in C)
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
        ll = sum(FA[t][a]['laba'] for a in A); pl_e = R[('L2.E6.IF_PL_LAIN', '')][t]; ll_e = R[('L2.E6.IF_LABA_LEPAS_LAIN', '')][t]
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + pl_e
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + R[('L2.E6.IF_PENY_LAIN', '')][t]
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(NETC[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = R[('L2.E6.IF_BELI', '')][t]
        dlain = gat + CO[t]['tunai'] + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A); cap_e = R[('L2.E6.IF_CAPEX_LAIN', '')][t]
        ppnm = (beli + dlain + capex + cap_e) * TPPN * PMS
        if 'pengeluaran aset engine tidak kena PPN masukan' in M: ppnm = (beli + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + CO[t]['tunai']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = R[('L2.E6.IF_SALDO_PERSEDIAAN', '')][t]; aol = R[('L2.E6.IF_ASET_OPS_LAIN', '')][t]
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - ll_e - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - cap_e + R[('L2.E6.IF_PELEPASAN_LAIN', '')][t]
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVF[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + R[('L2.E6.IF_ASET_TETAP_LAIN', '')][t] + ptg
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
        put('L3.OPS38.PIUTANG_VOYAGE', '', t, sum(piut.values()))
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
        'ARM_AMORT_DOCKING': [('L2.E6.DOCKING_AMORT', 1)], 'ARM_PENY_UNIT': [('L2.E6.PENY_UNIT', 1)],
        'OVH_ARM_ASURANSI': [('L2.E6.POOL_ASURANSI', 1)], 'OVH_ARM_IZIN': [('L2.E6.POOL_IZIN', 1)], 'OVH_ARM_BENGKEL': [('L2.E6.POOL_BENGKEL', 1)],
        'OVH_ARM_TELEMATIKA': [('L2.E6.POOL_TELEMATIKA', 1)], 'OVH_ARM_UTILITAS': [('L2.E6.POOL_UTILITAS', 1)], 'OVH_ARM_RT': [('L2.E6.POOL_RT', 1)],
        'IDLE': [('L2.E6.IDLE', 1)],
        'PROMOSI': [('L1.8.PROMOSI', 1)], 'KOMISI': [('L1.8.KOMISI', 1)], 'KIRIM': [('L1.8.KIRIM', 1)],
        'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1), ('L2.E6.LABA_LEPAS', -1)],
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
               'ARM_DOCKING': ('L2.E6.DOCKING_SALDO', 1), 'ARM_ASET_UNIT': ('L2.E6.ASET_UNIT_SALDO', 1),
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
    for r in csv.DictReader(open('/tmp/s7/f/OPS-38/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-38/tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(0.5, 1e-9 * abs(float(b)))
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
