"""Hitung tangan OPS-68 (E8 fee kreatif + E12 media pihak ketiga) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap
keluaran mesin /tmp/s7/f/OPS-68 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum dan E8 disalin dari OPS-53/tertutup/
hitung_tangan.py (registry L1 dan L2-E8 identik) lalu disesuaikan; E12 dan aliran antar-engine ditulis baru. hitung(M) menerima
himpunan nama mutasi (bukti_mutasi.py) atau CURIGA5, CURIGA6 (dampak_curiga.py: andaian yang belum diputuskan). Disesuaikan ke registry revisi 10."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-68/'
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
P, C8, RR, SS, MM, G = (ANG[(x, 'E8')] for x in 'pcrsmg')
C12, KOM, G12 = (ANG[(x, 'E12')] for x in 'cmg'); C = ANG[('c', 'L1')]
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
X = 'L3.OPS68.'
E = 'L2.E8.'
Q = 'L2.E12.'
# basis pool E12 menurut urutan tabel K-32: JL jam layanan, LU luas ruang, VO unit terjual, JS jam sistem
BASIS12 = ['JL', 'JL', 'LU', 'VO', 'JL', 'VO', 'JS', 'VO', 'LU']


def e8(nm, *a, **ix): return v((X + nm + '_E8') if (X + nm + '_E8') in ISI else E + nm, *a, **ix)
def q(nm, *a, **ix): return v((X + nm + '_E12') if (X + nm + '_E12') in ISI else Q + nm, *a, **ix)
def qt(nm, **ix): return txt(X + nm + '_E12', **ix)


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
    PB8, PB12 = e8('PORSI_BERSAMA'), q('PORSI_BERSAMA')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ---------------- K-10, K-11: tenaga dan peralatan
    JT, JK, JH = {}, {}, {}
    for t in T:
        for r in RR:
            org = v('L1.9.HC_DASAR', t, k='LANGSUNG') * e8('PORSI_PERAN', t, r=r); hr_ = e8('HC_HARIAN_R', t, r=r)
            jo = e8('JAM_SHIFT', t, r=r) * ((HK[t] if 'jam tersedia memakai hari kalender bukan hari kerja' not in M else DAYS[t]) - e8('HARI_ABSEN', t, r=r))
            JT[(t, r)] = (org + hr_) * jo; JK[(t, r)] = JT[(t, r)] + e8('JAM_LEMBUR', t, r=r)
            JH[(t, r)] = hr_ * e8('JAM_SHIFT', t, r=r) * (HK[t] - e8('HARI_ABSEN', t, r=r))
            for nm, y in (('HC_PERAN', org), ('JAM_TERSEDIA', JT[(t, r)]), ('JAM_KAPASITAS', JK[(t, r)]), ('JAM_HARIAN', JH[(t, r)])): put(E + nm, f'r={r}', t, y)
        for s in SS:
            put(E + 'JAM_ALAT_TERSEDIA', f's={s}', t, e8('UNIT_ALAT', t, s=s) * e8('JAM_OPERASI_ALAT', t, s=s) * HK[t] * (1 - e8('HENTI_ALAT_PCT', t, s=s)))

    # ---------------- K-12..K-16: volume, tarif, potongan KPI, pendapatan
    VJ, VP, VB, VK, PN = {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for c in C8:
                ix = f'p={p}|c={c}'
                vl = e8('PERMINTAAN', t, p=p, c=c)
                VJ[(t, p, c)] = (vl - (e8('TOLAK_UNIT', t, p=p, c=c) if 'order ditolak karena kapasitas tidak dikurangkan' not in M else 0)) * (1 + SKV[t])
                hu = e8('HARGA', t, p=p, c=c)
                kot = VJ[(t, p, c)] * hu * (1 + SKH[t]); dis = kot * (e8('DISKON_PCT', t, p=p, c=c) if 'diskon kontrak retainer tidak dihitung' not in M else 0)
                sla = (kot - dis) * e8('POTONGAN_SLA_PCT', t, p=p, c=c)
                PN[(t, p, c)] = kot - dis - (sla if 'potongan KPI tidak mengurangi pendapatan' not in M else 0)
                for nm, y in ((E + 'VOL_JUAL', VJ[(t, p, c)] / (1 + SKV[t])), (E + 'VOL_JUAL_BP', VJ[(t, p, c)]),
                              (E + 'HARGA_BP', hu * (1 + SKH[t])), (E + 'PDPT_KOTOR', kot), (E + 'DISKON', dis), (E + 'POTONGAN_SLA', sla), (E + 'PDPT_NETO', PN[(t, p, c)])): put(nm, ix, t, y)
            VP[(t, p)] = sum(VJ[(t, p, c)] for c in C8); VB[(t, p)] = sum(e8('VOL_TAK_TAGIH', t, p=p, c=c) for c in C8)
            VK[(t, p)] = VP[(t, p)] + (VB[(t, p)] if 'order tanpa tagihan tidak ikut dikerjakan' not in M else 0)
            for nm, y in (('VOL_JUAL_P', VP[(t, p)]), ('VOL_BOCOR_P', VB[(t, p)]), ('VOL_KERJA_P', VK[(t, p)])): put(E + nm, f'p={p}', t, y)
        for c in C8: put(E + 'IF_VOL_JUAL', f'c={c}', t, sum(VJ[(t, p, c)] for p in P))
        put(X + 'FEE_RETAINER_TOTAL', '', t, sum(PN[(t, p, c)] for p in P for c in C8))
    NETC = {(t, c): sum(PN[(t, p, c)] for p in P) for t in T for c in C8}

    # ---------------- K-19: aset kontrak, uang muka kontrak, dasar tagihan
    AKK, LMK, TAG, DPN = {}, {}, {}, {}
    for c in C8:
        ak0, um0 = sa(E + 'ASET_BELUM_TAGIH', c=c), sa(E + 'PDPT_MUKA', c=c)
        for t in T:
            n_ = NETC[(t, c)]; ak = n_ * e8('HARI_BELUM_TAGIH', t, c=c) / DAYS[t]; tr = e8('UM_KONTRAK_TERIMA', t, c=c)
            dk = min(um0 + tr, n_) if 'pengakuan dari uang muka tidak dibatasi pendapatan bulan itu' not in M else um0 + tr
            um0 = um0 + tr - dk
            TAG[(t, c)] = n_ - (ak - (ak0 if 'dasar tagihan mengurangkan saldo aset kontrak bukan kenaikannya' not in M else 0)) - (dk if 'dasar tagihan lupa mengurangkan pendapatan dari uang muka' not in M else 0)
            ak0 = ak; AKK[(t, c)], LMK[(t, c)] = ak, um0
            pi_ = e8('PORSI_INTERNAL', t, c=c) if 'penjualan internal tidak mengurangi dasar piutang' not in M else F(0)
            DPN[(t, c)] = (TAG[(t, c)] + (tr if 'uang muka kontrak tidak masuk dasar PPN' not in M else 0)) * (1 - (e8('PORSI_INTERNAL', t, c=c) if 'penjualan internal tidak mengurangi dasar PPN' not in M else 0)); put(E + 'IF_DASAR_PPN', f'c={c}', t, DPN[(t, c)])
            for nm, y in (('ASET_BELUM_TAGIH', ak), ('DIAKUI_DARI_MUKA', dk), ('PDPT_MUKA', um0), ('TAGIHAN', TAG[(t, c)]), ('IF_PDPT_NETO', n_),
                          ('IF_DASAR_PIUTANG', TAG[(t, c)] * (1 - pi_))): put(E + nm, f'c={c}', t, y)

    # ---------------- K-20..K-22: jam per satuan lingkup, jam dibutuhkan, dasar alokasi
    JU, UL, QC, TG, JO, JA, UTP, TSR = {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for r in RR:
                JU[(t, p, r)] = e8('JAM_UNIT', t, p=p, r=r)
            UL[(t, p)], QC[(t, p)], TG[(t, p)] = (e8(z, t, p=p) for z in ('ULANG_PCT', 'QC_PCT', 'TUNGGU_PCT'))
            JO[(t, p)] = VK[(t, p)] * sum(JU[(t, p, r)] for r in RR) * (1 + UL[(t, p)] + QC[(t, p)] + (TG[(t, p)] if 'jam orang lini tanpa porsi tunggu' not in M else 0))
            JA[(t, p)] = VK[(t, p)] * sum(e8('JAM_ALAT_UNIT', t, p=p, s=s) for s in SS) * (1 + (UL[(t, p)] if 'jam alat lini lupa porsi ulang' not in M else 0))
            for nm, y in (('JAM_ORANG_P', JO[(t, p)]), ('JAM_ALAT_P', JA[(t, p)])): put(E + nm, f'p={p}', t, y)
        JB = {}; UT_, UTG = {}, {}
        for r in RR:
            jt = sum(VP[(t, p)] * JU[(t, p, r)] for p in P); jb = sum(VB[(t, p)] * JU[(t, p, r)] for p in P)
            ju, jq, jg = (sum(VK[(t, p)] * JU[(t, p, r)] * z[(t, p)] for p in P) for z in (UL, QC, TG))
            JB[r] = jt + jb + ju + jq + jg
            UT_[r] = dv(JB[r], JT[(t, r)] if 'utilisasi peran memakai jam kapasitas termasuk lembur' not in M else JK[(t, r)]); UTG[r] = dv(jt, JT[(t, r)])
            for nm, y in (('JAM_TERTAGIH', jt), ('JAM_BOCOR', jb), ('JAM_ULANG', ju), ('JAM_QC', jq), ('JAM_TUNGGU', jg), ('JAM_NONTAGIH', jb + ju + jq + jg), ('HC_BUTUH_R', dv(JB[r], e8('JAM_SHIFT', t, r=r) * (HK[t] - e8('HARI_ABSEN', t, r=r)))), ('JAM_DIBUTUHKAN', JB[r]), ('UTIL_TOTAL', UT_[r]),
                          ('UTIL_TAGIH', UTG[r]), ('JAM_BENCH', max(F(0), JK[(t, r)] - JB[r]))): put(E + nm, f'r={r}', t, y)
        UTP[t] = max((UT_ if 'faktor serap memakai utilisasi tertagih bukan utilisasi total' not in M else UTG).values())
        TSR[t] = min(F(1), dv(sum(JB.values()), sum((JK if 'porsi kapasitas terserap memakai jam tersedia tanpa lembur' not in M else JT)[(t, r)] for r in RR)))
        put(E + 'UTIL_PENENTU', '', t, UTP[t]); put(E + 'TERSERAP_PCT', '', t, TSR[t])
        for s in SS:
            ja = sum(VK[(t, p)] * e8('JAM_ALAT_UNIT', t, p=p, s=s) * (1 + UL[(t, p)]) for p in P)
            put(E + 'JAM_ALAT', f's={s}', t, ja); put(E + 'UTIL_ALAT', f's={s}', t, dv(ja, R[(E + 'JAM_ALAT_TERSEDIA', f's={s}')][t]))

    # ---------------- K-23..K-27: material, dinas, subkontraktor, biaya langsung lain
    PK, INV, DN, SBK, BLN = {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for m in MM:
                PK[(t, p, m)] = VK[(t, p)] * e8('RESEP', t, p=p, m=m) * (1 + UL[(t, p)]) * (1 + (e8('SELISIH_PAKAI', t, m=m) if 'pemakaian material tanpa selisih pakai' not in M else 0)); put(E + 'PAKAI', f'p={p}|m={m}', t, PK[(t, p, m)])
            DN[(t, p)] = (VK if 'biaya dinas dari order ditagih bukan dikerjakan' not in M else VP)[(t, p)] * e8('DINAS_UNIT', t, p=p) * e8('TARIF_DINAS', t, p=p) * IINF[t]
            SBK[(t, p)] = VK[(t, p)] * e8('SUBKON_UNIT', t, p=p) * (IINF[t] if 'biaya subkontraktor tidak diindeks inflasi' not in M else 1); BLN[(t, p)] = e8('BIAYA_LAIN', t, p=p)
            tgd = DN[(t, p)] * e8('TAGIH_DINAS_PCT', t, p=p) * (dv(VP[(t, p)], VK[(t, p)]) if 'tagih ulang perjalanan memuat pekerjaan tanpa tagihan' not in M else 1)
            for nm, y in (('BIAYA_DINAS', DN[(t, p)]), ('BIAYA_SUBKON', SBK[(t, p)]), ('PDPT_TAGIH_DINAS', tgd)): put(E + nm, f'p={p}', t, y)
        put(E + 'UM_DINAS', '', t, sum(DN[(t, p)] for p in P) * e8('HARI_UM_DINAS', t) / DAYS[t])
        put(E + 'IF_PDPT_SAMPINGAN', '', t, sum(R[(E + 'PDPT_TAGIH_DINAS', f'p={p}')][t] for p in P))
    PM = {(t, m): sum(PK[(t, p, m)] for p in P) for t in T for m in MM}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            tgt = PM[(nxt(i) if 'target stok bahan memakai bulan berjalan' not in M else t, m)] * e8('DIO_BAHAN', t, m=m) / DAYS[t]
            bu = max(F(0), PM[(t, m)] + tgt - su); hb = (e8('HARGA_LOKAL', t, m=m) + e8('HARGA_USD', t, m=m) * v('L1.1.KURS', t)) * (1 + SKB[t])
            brp = bu * hb; hr = dv(sv + brp, su + bu); prp = PM[(t, m)] * hr; su, sv = su + bu - PM[(t, m)], sv + brp - prp
            INV[(t, m)] = dict(brp=brp, hr=hr, prp=prp, saldo=sv, hb=hb)
            for nm, y in (('PAKAI_M', PM[(t, m)]), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_BAHAN', hb), ('BELI_RP', brp), ('HARGA_RATA', hr), ('PAKAI_RP', prp),
                          ('STOK_UNIT', su), ('SALDO_BAHAN', sv)): put(E + nm, f'm={m}', t, y)

    # ---------------- E12 (K-10..K-30): kanal media, dana pelanggan, blok, biaya langsung
    LIAB12 = ('DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA', 'UM_PELANGGAN', 'DANA_JAMAAH', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET')
    N12, V12, G12v, JL = {}, {}, {}, {}
    PPNM = 1 + v('L1.13.TARIF_PPN') * v('L1.13.PORSI_PPN_MASUKAN')
    for c in C12:
        ag = qt('PERAN', c=c) == 'AGEN'; st12 = {z: sa(Q + z, c=c) for z in ('PIUT_REFUND', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'STOK_UNIT', 'SALDO_BLOK', 'DEPOSIT')}
        def gtv(t): return q('VOL_JUAL', t, c=c) * (1 + SKV[t]) * q('HARGA', t, c=c) * (1 + SKH[t])
        def upk(t): return F(0) if ag else q('VOL_JUAL', t, c=c) * (1 + SKV[t]) * (1 - (q('REFUND_PCT', t, c=c) if 'unit batal tidak kembali ke blok' not in M else 0))
        for i, t in enumerate(T):
            Dd = DAYS[t]; vol = q('VOL_JUAL', t, c=c) * (1 + SKV[t]); n = gtv(t); na = n if ag else F(0); np_ = n - na; pk = q('PORSI_KREDIT', t, c=c)
            V12[(t, c)] = vol; G12v[(t, c)] = n; JL[(t, c)] = vol * q('JAM_LAYANAN_UNIT', t, c=c)
            kom = na * q('TAKE_RATE', t, c=c); ins = na * q('INSENTIF_PCT', t, c=c); lay = (vol if ag else F(0)) * q('LAYANAN_UNIT', t, c=c)
            rf = n * q('REFUND_PCT', t, c=c); ra = rf if ag else F(0); kb = ra * q('TAKE_RATE', t, c=c) * q('PORSI_KOMISI_BALIK', t, c=c)
            promo = n * q('PROMO_PCT', t, c=c); seb = kom + ins + lay + np_ - (kb if 'komisi batal tidak mengurangi pendapatan' not in M else 0) - (rf - ra)
            peng = min(promo if qt('PELANGGAN_KONTRAK', c=c) == 'PENGGUNA' else F(0), max(F(0), seb)); N12[(t, c)] = seb - peng
            tag = n - (rf if 'nilai ditagih tidak dikurangi refund' not in M else 0) + lay; tkr = tag * pk; kn = kom + ins - kb
            dppn = kn + lay if ag else (tag if 'dasar PPN prinsipal memakai penjualan sebelum refund' not in M else np_)
            if 'CURIGA6' in M: dppn -= peng
            ppt = (dppn if 'PPN piutang kanal media dihitung dari nilai tagihan penuh' not in M else tag) * pk * v('L1.13.PORSI_KENA_PPN', t, c=c) * v('L1.13.TARIF_PPN')
            dpt = (tkr + (ppt if 'piutang kanal media tanpa PPN' not in M else 0)) / (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * v('L1.13.TARIF_PPN'))
            tt = na * (1 - pk); kt = kn * (1 - pk); rb = ra * (1 - pk); pr = rb * q('HARI_REFUND', t, c=c) / Dd; rk_ = st12['PIUT_REFUND'] + rb - pr
            tgt = (tt - (kt if 'target dana titipan tidak dikurangi komisi dipotong' not in M else 0)) * q('HARI_TITIP', t, c=c) / Dd
            stt = max(F(0), st12['DANA_TITIPAN'] + tt - rk_ - kt - tgt); dt = st12['DANA_TITIPAN'] + tt - stt - rk_ - kt
            bk = (na - ra - (kn if 'kewajiban baru ke pemilik media tidak dikurangi komisi neto' not in M else 0)) * pk
            sk = max(F(0), st12['UTANG_PEMASOK'] + bk - bk * q('HARI_UTANG_PEMASOK', t, c=c) / Dd); up_ = st12['UTANG_PEMASOK'] + bk - sk
            t2 = nxt(i)
            def tunai(z): return F(0) if ag else gtv(z) * (1 - (q('PORSI_KREDIT', z, c=c) if 'uang muka pengiklan memuat bagian yang dijual kredit' not in M else 0))   # K-26 langkah 1
            um = tunai(t2 if 'uang muka pengiklan dari penjualan bulan itu bukan bulan berikut' not in M else t) * q('HARI_MUKA', t, c=c) / Dd
            u = upk(t); hg = st12['STOK_UNIT'] * q('HANGUS_PCT', t, c=c); tg = upk(t2) * q('HARI_STOK_BLOK', t, c=c) / Dd
            bu = max(F(0), u + hg + tg - st12['STOK_UNIT']); brp = bu * q('HARGA_BELI', t, c=c) * (1 + SKB[t])
            hr = dv(st12['SALDO_BLOK'] + brp, st12['STOK_UNIT'] + bu); hb = u * hr; hn = hg * hr
            stk = st12['STOK_UNIT'] + bu - u - hg; sb = st12['SALDO_BLOK'] + brp - hb - hn
            db = v(Q + 'DEPOSIT_BAYAR', t, c=c); dpk = min(st12['DEPOSIT'] + db, brp * q('PORSI_DEPOSIT', t, c=c)); dep = st12['DEPOSIT'] + db - dpk
            tur = sum(v(Q + 'BIAYA_UNIT', t, c=c, m=m) for m in KOM) * u * IINF[t] * (1 + SKB[t]); sel = na * q('SELISIH_PCT', t, c=c)
            ubi = (brp - (dpk if 'utang biaya langsung tidak dikurangi deposit dipakai' not in M else 0) + tur) * PPNM * q('HARI_UTANG_BIAYA', t, c=c) / Dd
            st12.update(PIUT_REFUND=pr, DANA_TITIPAN=dt, UTANG_PEMASOK=up_, STOK_UNIT=stk, SALDO_BLOK=sb, DEPOSIT=dep)
            for nm, y in (('VOL_JUAL_BP', vol), ('IF_VOL_JUAL', vol), ('GTV', n), ('GTV_A', na), ('GTV_P', np_), ('KOMISI', kom), ('INSENTIF', ins), ('LAYANAN', lay), ('PAKET', np_), ('REFUND_GTV', rf),
                          ('KOMISI_BATAL', kb), ('REFUND_PRINS', rf - ra), ('PENGURANG_PROMO', peng), ('BEBAN_PROMO', promo - peng), ('PDPT_SEBELUM_PROMO', seb), ('PDPT_NETO', seb - peng), ('NILAI_TAGIH', tag),
                          ('TAGIH_KREDIT', tkr), ('IF_DASAR_PIUTANG', dpt), ('PPN_PIUTANG', ppt), ('IF_DASAR_PPN', dppn * (1 - v(Q + 'PORSI_INTERNAL', t, c=c))), ('KOMISI_NETO', kn), ('TERIMA_T', tt),
                          ('KOMISI_T', kt), ('REFUND_BAYAR', rb), ('PIUT_REFUND', pr), ('REFUND_KONFIRM', rk_), ('SETOR_T', stt), ('DANA_TITIPAN', dt), ('BARU_K', bk), ('SETOR_K', sk), ('UTANG_PEMASOK', up_),
                          ('UM_PELANGGAN', um), ('GTV_P_TUNAI', tunai(t)), ('UNIT_PAKAI', u), ('UNIT_HANGUS', hg), ('STOK_TARGET', tg), ('BELI_UNIT', bu), ('STOK_UNIT', stk), ('BELI_BLOK_RP', brp), ('HARGA_RATA', hr), ('HPP_BLOK_RP', hb), ('HANGUS_RP', hn),
                          ('SALDO_BLOK', sb), ('DEPOSIT_PAKAI', dpk), ('DEPOSIT', dep), ('BIAYA_TUR', tur), ('BIAYA_SELISIH', sel), ('UTANG_BIAYA', ubi), ('JAM_PROSES', JL[(t, c)]), ('DANA_JAMAAH', F(0)), ('UTANG_PUNGUTAN', F(0)),
                          ('LIAB_POIN', F(0)), ('LIAB_DOMPET', F(0)), ('UM_PEMANDU', F(0)), ('PENERIMAAN', (n + lay) * (1 - pk))): put(Q + nm, f'c={c}', t, y)
    for t in T:
        put(Q + 'DASAR_BELI_E', '', t, sum(R[(Q + z, f'c={c}')][t] for z in ('BELI_BLOK_RP', 'BIAYA_TUR') for c in C12))
        jt = (v('L1.9.HC_DASAR', t, k='LANGSUNG') * (PB12 if 'jam tersedia engine media tanpa porsi biaya bersama' not in M else 1) + v(Q + 'HC_HARIAN', t)) * v(Q + 'JAM_KERJA_ORANG', t) * HK[t]
        put(Q + 'JAM_TERSEDIA', '', t, jt); put(Q + 'UTIL_LAYANAN', '', t, dv(sum(JL[(t, c)] for c in C12), jt))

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
        uv8 = sum(JH[(t, r)] for r in RR) * v('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKU[t])
        uv12 = v(Q + 'HC_HARIAN', t) * v(Q + 'JAM_KERJA_ORANG', t) * HK[t] * v('L1.9.TARIF_JAM_HARIAN', t) * IUPAH[t] * (1 + SKU[t])
        uvar = uv8 + (uv12 if 'upah harian engine media tidak masuk biaya SDM' not in M else 0)
        put(E + 'UPAH_VARIABEL', '', t, uv8); put(E + 'IF_UPAH_VARIABEL', '', t, uv8); put(Q + 'UPAH_VARIABEL', '', t, uv12); put('L2.IF.UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hp_ = dv(v(X + 'JAM_PITCH', t), v(X + 'JAM_PER_ORANG_PITCH', t)); put(X + 'HC_PITCH', '', t, hp_)
            hc = v('L1.9.HC_DASAR', t, k=k) + (hp_ if k == 'JUAL' and 'tenaga pitch tidak menambah orang kelompok penjualan' not in M else 0)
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

    # ---------------- D, E. pengembangan, pool, faktor serap, upah langsung, beban pokok (K-28..K-37)
    CO, KAP = {}, {}; spg = sa(E + 'SALDO_PENGEMBANGAN')
    for t in T:
        I = IINF[t]; tl, sf, lg_ = (SD[t][k]['tot'] * PB8 for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK', 'LANGSUNG')); pk = e8('PORSI_KAPITAL', t)
        KAP[t] = (tl + sf) * pk; ms = e8('MASA_AMORT_PENGEMBANGAN')
        am = sum(dv(KAP[u], ms) for u in T if 0 <= mi(t) - mi(u) < ms) + (dv(sa(E + 'SALDO_PENGEMBANGAN'), ms) if 'CURIGA5' in M else 0); spg += KAP[t] - am
        nil = [tl * (1 - (pk if 'kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung' not in M else 0)), sf * (1 - pk), peny_tuj(t, 'PABRIK') * PB8,
               e8('POOL_PEML_ALAT_DASAR', t) * I, e8('POOL_KENDARAAN_DASAR', t) * I, e8('POOL_LISENSI_DASAR', t) * I, e8('POOL_UTIL_OPS_DASAR', t) * I * (1 + SKE[t]),
               e8('POOL_ASURANSI_OPS_DASAR', t) * I, e8('POOL_PELATIHAN_DASAR', t) * I, e8('POOL_PEML_FASILITAS_DASAR', t) * I]
        bas = {'JO': {p: JO[(t, p)] for p in P}, 'JA': {p: JA[(t, p)] for p in P}, 'VO': {p: VK[(t, p)] for p in P}, 'LU': {p: e8('LUAS_JASA', t, p=p) for p in P}}
        sjo, sja = sum(bas['JO'].values()), sum(bas['JA'].values())
        pg = e8('POOL_PEML_ALAT_TARIF', t) * sja * I; ug_ = e8('POOL_UTIL_OPS_TARIF', t) * sja * I * (1 + SKE[t])
        kg = e8('POOL_KENDARAAN_TARIF', t) * (sjo if 'tarif kendaraan dikali jam alat bukan jam orang' not in M else sja) * I
        ovg = {p: dv((pg + ug_) * JA[(t, p)], sja) + dv(kg * JO[(t, p)], sjo) for p in P}
        if 'bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang' in M: ovg = {p: dv(ug_ * JA[(t, p)], sja) + dv((kg + pg) * JO[(t, p)], sjo) for p in P}
        if 'bagian mengikuti kegiatan tidak masuk overhead per lini' in M: ovg = {p: F(0) for p in P}
        nl = list(nil)
        if 'bagian mengikuti kegiatan ikut nilai pool' in M: nl[3] += pg
        var = [nl[i] * e8('POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [nl[i] - var[i] for i in range(10)]
        fs = min(F(1), UTP[t] / e8('KAP_NORMAL', t)); ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser)
        ovh = dict(ovg)
        for i in range(10):
            b = bas[BASIS_POOL[i]]; sb = sum(b.values())
            if not sb: idle += var[i] + ser[i]
            for p in P: y = dv((var[i] + ser[i]) * b[p], sb); ovh[p] += y; put(E + 'ALOKASI', f'g={G[i]}|p={p}', t, y)
            for nm, y in (('POOL_NILAI', nl[i]), ('POOL_VAR', var[i]), ('POOL_TETAP', tet[i]), ('TETAP_DISERAP', ser[i])): put(E + nm, f'g={G[i]}', t, y)
        tsu = lg_ * (TSR[t] if 'upah langsung dibebankan seluruhnya ke lini tanpa porsi terserap' not in M else 1); bch = (lg_ if 'beban tenaga menganggur tanpa porsi biaya bersama' not in M else SD[t]['LANGSUNG']['tot']) * (1 - TSR[t]); hp = {}
        for p in P:
            bb = {m: PK[(t, p, m)] * INV[(t, m)]['hr' if 'biaya bahan dinilai harga beli bulan itu bukan harga rata-rata' not in M else 'hb'] for m in MM}
            up = tsu * JO[(t, p)] / sjo; hp[p] = sum(bb.values()) + up + DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] + ovh[p]
            for m in MM: put(E + 'BIAYA_BAHAN', f'p={p}|m={m}', t, bb[m])
            net = sum(PN[(t, p, c)] for c in C8); hn = dv(net, VP[(t, p)]); uu = dv(up, VP[(t, p)]); bu_ = dv(hp[p], VP[(t, p)])
            for nm, y in (('UPAH_PRODUK', up), ('OVH_GERAK', ovg[p]), ('OVH_PRODUK', ovh[p]), ('HPP', hp[p]), ('BIAYA_LAYANAN', hp[p]), ('HARGA_NETO', hn), ('BIAYA_UNIT', bu_), ('UPAH_UNIT', uu),
                          ('MARGIN_UNIT', hn - bu_), ('MARKUP_TENAGA', dv(hn - uu, uu))): put(E + nm, f'p={p}', t, y)
        put(X + 'BIAYA_ORANG_KREATIF', '', t, tsu); put(X + 'BIAYA_PRODUKSI_PIHAK3', '', t, sum(SBK[(t, p)] for p in P)); put(X + 'ASET_KONTRAK_TOTAL', '', t, sum(AKK[(t, c)] for c in C8))
        tunai = sum(nil[3:]) + pg + kg + ug_
        CO[t] = dict(tunai=tunai + sum(DN[(t, p)] + SBK[(t, p)] + BLN[(t, p)] for p in P), spg=spg, am=am)
        hpp_tot = sum(hp.values()) + idle + bch + (am if 'amortisasi pengembangan tidak masuk beban pokok' not in M else 0)
        for nm, y in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_PEML_ALAT', nil[3] + pg), ('POOL_KENDARAAN', nil[4] + kg), ('POOL_LISENSI', nil[5]),
                      ('POOL_UTIL_OPS', nil[6] + ug_), ('POOL_ASURANSI_OPS', nil[7]), ('POOL_PELATIHAN', nil[8]), ('POOL_PEML_FASILITAS', nil[9]), ('POOL_PEML_ALAT_GERAK', pg),
                      ('POOL_KENDARAAN_GERAK', kg), ('POOL_UTIL_OPS_GERAK', ug_), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', pg + kg + ug_), ('FAKTOR_SERAP', fs), ('IDLE', idle),
                      ('TERSERAP_UPAH', tsu), ('BENCH', bch), ('VARIANS', F(0)), ('KAPITAL_PENGEMBANGAN', KAP[t]), ('AMORT_PENGEMBANGAN', am), ('SALDO_PENGEMBANGAN', spg),
                      ('IF_HPP', hpp_tot)): put(E + nm, '', t, y)

    # ---------------- E12: upah layanan, pool, beban pokok (K-31..K-37)
    for t in T:
        I = IINF[t]; tl, sf, lg_ = (SD[t][k]['tot'] * PB12 for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK', 'LANGSUNG'))
        bas = {'JL': {c: JL[(t, c)] for c in C12}, 'VO': {c: V12[(t, c)] for c in C12}, 'JS': {c: V12[(t, c)] * v(Q + 'JAM_SISTEM_UNIT', t, c=c) for c in C12}, 'LU': {c: v(Q + 'LUAS_KANAL', t, c=c) for c in C12}}
        sv, sj = sum(bas['VO'].values()), sum(bas['JL'].values())
        nil = [tl, sf, peny_tuj(t, 'PABRIK') * (PB12 if 'penyusutan ruang engine media tanpa porsi biaya bersama' not in M else 1)] + [v(Q + 'POOL_' + z + '_DASAR', t) * I for z in ('SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG')]
        gs = v(Q + 'POOL_SISTEM_TARIF', t) * sv * I; gp = v(Q + 'POOL_PUSAT_LAYANAN_TARIF', t) * (sj if 'tarif pusat layanan dikali unit terjual bukan jam layanan' not in M else sv) * I
        var = [nil[i] * v(Q + 'POOL_VAR_PCT', t, g=G12[i]) for i in range(9)]; tet = [nil[i] - var[i] for i in range(9)]
        fs = min(F(1), R[(Q + 'UTIL_LAYANAN', '')][t] / v(Q + 'KAP_NORMAL', t)); ser = [y * fs for y in tet]; idle = sum(tet) - sum(ser); tot = F(0)
        for c in C12:
            og = dv(gs * V12[(t, c)], sv) + dv(gp * JL[(t, c)], sj); ov = og
            for i in range(9):
                b = bas[BASIS12[i]]; y = dv((var[i] + ser[i]) * b[c], sum(b.values())); ov += y; put(Q + 'ALOKASI', f'c={c}|g={G12[i]}', t, y)
            bd = 'VO' if 'upah layanan dibagi menurut unit terjual bukan jam layanan' in M else 'JL'
            up = lg_ * bas[bd][c] / sum(bas[bd].values()); bl = sum(R[(Q + z, f'c={c}')][t] for z in ('HPP_BLOK_RP', 'HANGUS_RP', 'BIAYA_TUR', 'BIAYA_SELISIH')) + up + ov; tot += bl
            for nm, y in (('UPAH_KANAL', up), ('OVH_GERAK', og), ('OVH_KANAL', ov), ('BIAYA_LANGSUNG', bl), ('LABA_KOTOR_KANAL', N12[(t, c)] - bl), ('MARGIN_UNIT', dv(N12[(t, c)] - bl, V12[(t, c)]))): put(Q + nm, f'c={c}', t, y)
        for i in range(9):
            for nm, y in (('POOL_NILAI', nil[i]), ('POOL_VAR', var[i]), ('POOL_TETAP', tet[i]), ('TETAP_DISERAP', ser[i])): put(Q + nm, f'g={G12[i]}', t, y)
        for nm, y in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_SISTEM_GERAK', gs), ('POOL_PUSAT_LAYANAN_GERAK', gp), ('POOL_GERAK_TOTAL', gs + gp), ('POOL_SISTEM', nil[3] + gs), ('POOL_PUSAT_LAYANAN', nil[4] + gp),
                      ('POOL_GATEWAY', nil[5]), ('POOL_PLATFORM', nil[6]), ('POOL_JAMINAN', nil[7]), ('POOL_RUANG', nil[8]), ('POOL_TUNAI', sum(nil[3:]) + gs + gp), ('FAKTOR_SERAP', fs), ('IDLE', idle), ('IF_HPP', tot + idle)): put(Q + nm, '', t, y)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sum(sa(E + 'ASET_BELUM_TAGIH', c=c) for c in C8) + sa(E + 'UM_DINAS') + sum(sa(Q + z, c=c) for z in ('SALDO_BLOK', 'DEPOSIT', 'PIUT_REFUND', 'UM_PEMANDU') for c in C12) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(E + 'PDPT_MUKA', c=c) for c in C8) + sum(sa(Q + z, c=c) for z in LIAB12 for c in C12))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        NT = {c: NETC.get((t, c), F(0)) + N12.get((t, c), F(0)) for c in C}
        intr = sum(NETC[(t, c)] * v(E + 'PORSI_INTERNAL', t, c=c) for c in C8) + sum(N12[(t, c)] * v(Q + 'PORSI_INTERNAL', t, c=c) for c in C12)
        dgs = R[(E + 'IF_PDPT_SAMPINGAN', '')][t]; pend = sum(NT.values()) + dgs - (intr if 'pendapatan tidak dieliminasi penjualan internal' not in M else 0)
        hpp = R[(E + 'IF_HPP', '')][t] + R[(Q + 'IF_HPP', '')][t] - (intr if 'beban pokok tidak dieliminasi penjualan internal' not in M else 0)
        put('L2.IF.PDPT_INTERNAL', '', t, intr); put(X + 'HPP_TOTAL', '', t, R[(E + 'IF_HPP', '')][t] + R[(Q + 'IF_HPP', '')][t])
        dpi = {c: (R[(E + 'IF_DASAR_PIUTANG', f'c={c}')][t] if c in C8 else R[(Q + 'IF_DASAR_PIUTANG', f'c={c}')][t]) for c in C}
        dpp = {c: (DPN[(t, c)] if c in C8 else R[(Q + 'IF_DASAR_PPN', f'c={c}')][t]) for c in C}
        for c in C: put('L2.IF.DASAR_PIUTANG', f'c={c}', t, dpi[c]); put('L2.IF.DASAR_PPN', f'c={c}', t, dpp[c]); put('L2.IF.PDPT_NETO', f'c={c}', t, NT[c])
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(R.get((E + 'IF_VOL_JUAL', f'c={c}'), R.get((Q + 'IF_VOL_JUAL', f'c={c}')))[t] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NT[c] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bpr = sum(R[(Q + 'BEBAN_PROMO', f'c={c}')][t] for c in C12); bje = sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) for c in C8) + sum(v(Q + 'BEBAN_JUAL_LAIN', t, c=c) for c in C12) + bpr
        piut = {c: dpi[c] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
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
        ppnk = (sum(dpp[c] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + dgs) * TPPN
        beli = sum(INV[(t, m)]['brp'] for m in MM)
        ovt = CO[t]['tunai'] + R[(Q + 'POOL_TUNAI', '')][t]
        dlain = gat + ovt + kirim + promosi + listing + bje - bpr
        bnet = beli - (intr if 'PPN masukan tidak dikurangi penjualan internal' not in M else 0); bnet2 = beli - (intr if 'utang bahan tidak dikurangi penjualan internal' not in M else 0)
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (bnet + dlain + capex + R[(Q + 'DASAR_BELI_E', '')][t]) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = bnet2 * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(INV[(t, m)]['saldo'] for m in MM) + sum(R[(Q + 'SALDO_BLOK', f'c={c}')][t] for c in C12)
        aol = sum(AKK[(t, c)] for c in C8) + R[(E + 'UM_DINAS', '')][t] + sum(R[(Q + z, f'c={c}')][t] for z in ('DEPOSIT', 'PIUT_REFUND', 'UM_PEMANDU') for c in C12)
        lol = sum(LMK[(t, c)] for c in C8) + sum(R[(Q + z, f'c={c}')][t] for z in LIAB12 for c in C12) + (SD[t]['LANGSUNG']['ug'] if 'utang gaji kelompok langsung tercatat dua kali' in M else 0)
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
            put('L1.8.KOMISI', f'c={c}', t, NT[c] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv); put('L1.12.KAS_SEBELUM_REVOLVER', '', t, pre)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF.BELI', beli), ('IF.SALDO_PERSEDIAAN', pers), ('IF.ASET_OPS_LAIN', aol), ('IF.LIAB_OPS_LAIN', lol), ('IF.OVH_TUNAI', ovt), ('IF.BEBAN_JUAL_ENGINE', bje), ('IF.DASAR_PPN_MASUKAN', R[(Q + 'DASAR_BELI_E', '')][t]), ('IF.HPP', hpp + intr)): put('L2.' + nmx, '', t, y)
        um_ = sum(R[(Q + z, f'c={c}')][t] for z in ('DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA') for c in C12)
        put(X + 'UTANG_MEDIA_TOTAL', '', t, um_); put(X + 'PIUTANG_PENGIKLAN', '', t, sum(piut.values())); put(X + 'SELISIH_MODAL_KERJA_MEDIA', '', t, sum(piut.values()) - um_)
        put(X + 'KLAIM_MEDIA_TOTAL', '', t, sum(R[(Q + 'PIUT_REFUND', f'c={c}')][t] for c in C12))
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
        'K8_HPP': [(E + 'BIAYA_BAHAN', 1)], 'KAPITALISASI_BIAYA': [(E + 'KAPITAL_PENGEMBANGAN', -1)], 'K8_DINAS': [(E + 'BIAYA_DINAS', 1)], 'K8_SUBKON': [(E + 'BIAYA_SUBKON', 1)], 'IDLE': [(E + 'IDLE', 1), (Q + 'IDLE', 1)], 'K8_BENCH': [(E + 'BENCH', 1)], 'VARIANS': [(E + 'VARIANS', 1)],
        'K18_BEBAN_AMORT_PENGEMBANGAN': [(E + 'AMORT_PENGEMBANGAN', 1)],
        **{'K8_OVH_' + z: [(E + 'POOL_' + z, 1)] for z in ('PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS')},
        **{'K16_' + a: [(Q + b, sg)] for a, b, sg in (('PDPT_KOMISI', 'KOMISI', -1), ('PDPT_INSENTIF', 'INSENTIF', -1), ('PDPT_LAYANAN', 'LAYANAN', -1), ('PDPT_PAKET', 'PAKET', -1),
            ('POT_PROMO', 'PENGURANG_PROMO', 1), ('POT_KOMISI_BATAL', 'KOMISI_BATAL', 1), ('POT_REFUND_PRINS', 'REFUND_PRINS', 1), ('HPP_BLOK', 'HPP_BLOK_RP', 1), ('HPP_HANGUS', 'HANGUS_RP', 1), ('HPP_TUR', 'BIAYA_TUR', 1),
            ('HPP_SELISIH', 'BIAYA_SELISIH', 1), ('BEBAN_PROMO', 'BEBAN_PROMO', 1), *(('OVH_' + z, 'POOL_' + z, 1) for z in ('SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG')))},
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
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1), 'K8_LAIN': (E + 'BIAYA_LAIN', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        out[('JUAL_KHUSUS', t)] = sum(F(x) for i in (E + 'BEBAN_JUAL_LAIN', Q + 'BEBAN_JUAL_LAIN') for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'K16_PERS_BLOK': (Q + 'SALDO_BLOK', 1), 'K16_DEPOSIT_PEMASOK': (Q + 'DEPOSIT', 1), 'K16_PIUT_REFUND': (Q + 'PIUT_REFUND', 1), 'K16_DANA_TITIPAN': (Q + 'DANA_TITIPAN', -1), 'K16_UTANG_PEMASOK': (Q + 'UTANG_PEMASOK', -1), 'K16_UTANG_BIAYA': (Q + 'UTANG_BIAYA', -1), 'K16_UM_PELANGGAN': (Q + 'UM_PELANGGAN', -1), 'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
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
    for r in csv.DictReader(open('/tmp/s7/f/OPS-68/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-68/tb_akhir.csv', encoding='utf-8'))}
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
