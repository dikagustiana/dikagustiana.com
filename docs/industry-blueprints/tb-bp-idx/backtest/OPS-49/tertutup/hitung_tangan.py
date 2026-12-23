"""Hitung tangan OPS-49 (E5 rawat inap + E8 layanan) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran mesin
/tmp/s7/f/OPS-49 (dibuat mandor). Mesin hitung TIDAK dijalankan dan registry tidak dibaca. Lapis umum disalin dari skrip OPS-62, engine E8
disesuaikan dari skrip OPS-50. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py), diperbarui menurut kebijakan revisi 10."""
import csv
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-49/'
MAS = D + 'masukan'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG = {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
TT, C, QQ, MM, JJ, G = (ANG[(x, 'E5')] for x in 'tcqmjg')
P, RR, SS, M8, G8 = (ANG[(x, 'E8')] for x in 'prsmg')
K, A, L_, FAS, DEPT = (ANG[(x, 'L1')] for x in 'kalfd')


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
BP8 = ['JO', 'JO', 'JA', 'JA', 'JO', 'VO', 'JA', 'JO', 'JO', 'LU']                       # K-129, urutan pool
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS49.'; E = 'L2.E5.'; W = 'L2.E8.'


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
    P5, P8 = v(X + 'PORSI_BERSAMA_E5'), v(X + 'PORSI_BERSAMA_E8')

    # ================ E5: tempat tidur, hari rawat, pendapatan (K-10..K-23)
    KP, LU, JU, S, PK, PN, VQ, PL, BRG = {}, {}, {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            ut = v(X + 'TEMPAT_TIDUR', t, t=x) - (0 if 'tempat tidur tutup diabaikan' in M else v(X + 'TT_TUTUP', t, t=x)); hj = DAYS[t] - v(E + 'HARI_TUTUP', t, t=x)
            kap = ut * hj * 1; KP[(t, x)] = kap; LU[(t, x)] = ut * v(E + 'LUAS_UNIT', t, t=x)
            los = v(X + 'ALOS', t, t=x); minta = {c: v(X + 'ADMISI', t, t=x, c=c) * los for c in C}
            mb_ = {c: minta[c] * (1 + SKV[t]) for c in C}; sm = sum(mb_.values()); fk = min(F(1), dv(kap, sm))
            if 'hari rawat tidak dibatasi kapasitas' in M: fk = F(1)
            for c in C:
                ju = mb_[c] * fk; JU[(t, x, c)] = ju; tr = v(X + 'TARIF_KAMAR', t, t=x, c=c); pk = raw(X + 'TARIF_PAKET_KASUS', t, t=x, c=c)
                gap = F(0) if pk in (None, '') else max(F(0), dv(tr - (F(pk) if 'paket per kasus tidak dibagi lama rawat' in M else dv(F(pk), los)), tr))
                kp = gap + (0 if 'selisih klaim kamar tanpa klaim ditolak' in M else v(X + 'KLAIM_DITOLAK', t, t=x, c=c))
                kot = ju * tr * (1 + SKH[t]); dis = kot * v(X + 'DISKON_KAMAR', t, t=x, c=c); kl = (kot if 'klaim kamar sebelum potongan' in M else kot - dis) * kp
                PK[(t, x, c)] = (kot, dis, kl); PN[(t, x, c)] = kot - dis - kl
                for nm, y in ((X + 'HARI_RAWAT_MINTA', minta[c]), (X + 'GAP_TARIF', gap), (X + 'SELISIH_KLAIM', kp), (E + 'TERJUAL', ju), (E + 'TAGIH', ju), (E + 'DITOLAK', mb_[c] - ju),
                              (E + 'PDPT_KOTOR', kot), (E + 'DISKON', dis), (E + 'KLAIM', kl), (E + 'PDPT_NETO', kot - dis - kl)): put(nm, f't={x}|c={c}', t, y)
            S[(t, x)] = sum(JU[(t, x, c)] for c in C)
            for nm, y in ((E + 'UNIT_TERSEDIA', ut), (E + 'HARI_JUAL', hj), (E + 'KAP_BULAN', kap), (E + 'LUAS_T', LU[(t, x)]), (E + 'OKUPANSI', dv(S[(t, x)], kap)), (X + 'BOR', dv(S[(t, x)], kap)),
                          (E + 'VOL_OUTPUT_T', S[(t, x)])): put(nm, f't={x}', t, y)
        for q in QQ:
            for c in C:
                vl = sum(JU[(t, x, c)] * v(X + 'VISITE_PER_HARI', t, q=q, t=x) for x in TT)
                VQ[(t, q)] = VQ.get((t, q), 0) + vl; PL[(t, q, c)] = vl * v(X + 'TARIF_VISITE', t, q=q, c=c) * (1 + SKH[t])
                put(E + 'VOL_LAYANAN', f'q={q}|c={c}', t, vl); put(E + 'PDPT_LAYANAN', f'q={q}|c={c}', t, PL[(t, q, c)])
            BRG[(t, q)] = dv(sum(PL[(t, q, c)] for c in C), VQ[(t, q)]) * v(X + 'RASIO_JASA_VISITE', t, q=q)
            put(E + 'VOL_LAYANAN_Q', f'q={q}', t, VQ[(t, q)]); put(X + 'JASA_VISITE', f'q={q}', t, BRG[(t, q)])
    N5 = {(t, c): sum(PN[(t, x, c)] for x in TT) + sum(PL[(t, q, c)] for q in QQ) for t in T for c in C}
    SM, SDP, AK5, DP5, DN5 = {}, {}, {}, {}, {}
    for c in C:
        sm, sd = (sa(E + n, c=c) for n in ('SALDO_MUKA', 'SALDO_DEPOSIT')); mm = v(E + 'MASA_MUKA', c=c)
        for t in T:
            tm = v(E + 'TERIMA_MUKA', t, c=c); dm = sum(dv(v(E + 'TERIMA_MUKA', tb, c=c), mm) for tb in T if 0 <= mi(t) - mi(tb) < mm)
            sm += tm - dm; sd += v(E + 'DEPOSIT_TERIMA', t, c=c) - v(E + 'DEPOSIT_KEMBALI', t, c=c) - v(E + 'DEPOSIT_POTONG', t, c=c)
            ak = sum(PN[(t, x, c)] for x in TT) * v(E + 'HARI_BELUM_TAGIH', t, c=c) / (HK[t] if 'aset kontrak kamar hari kerja' in M else DAYS[t])
            SM[(t, c)], SDP[(t, c)], AK5[(t, c)] = sm, sd, ak
            DP5[(t, c)] = N5[(t, c)] - (0 if 'piutang kamar tanpa uang muka' in M else dm); DN5[(t, c)] = N5[(t, c)] - dm + tm
            for nm, y in (('DIAKUI_MUKA', dm), ('SALDO_MUKA', sm), ('SALDO_DEPOSIT', sd), ('ASET_KONTRAK', ak), ('PDPT_NETO_KANAL', N5[(t, c)]), ('IF_DASAR_PIUTANG', DP5[(t, c)]),
                          ('IF_DASAR_PPN', DN5[(t, c)])): put(E + nm, f'c={c}', t, y)

    # ================ E8: tenaga, alat, volume, pendapatan (K-110..K-119)
    JT, JK, JH, AT = {}, {}, {}, {}
    for t in T:
        for r in RR:
            org = (v('L1.9.HC_DASAR', t, k='LANGSUNG') + v('L1.9.HC_KHUSUS', t, k='LANGSUNG')) * v(X + 'PORSI_PERAN', t, r=r); hr_ = v(W + 'HC_HARIAN_R', t, r=r)
            jo = v(X + 'JAM_KERJA_ORANG', t, r=r) * (HK[t] - v(X + 'HARI_ABSEN_RS', t, r=r))
            JT[(t, r)] = (org + hr_) * jo; JK[(t, r)] = JT[(t, r)] + v(W + 'JAM_LEMBUR', t, r=r); JH[(t, r)] = hr_ * jo
            for nm, y in (('HC_PERAN', org), ('JAM_TERSEDIA', JT[(t, r)]), ('JAM_KAPASITAS', JK[(t, r)]), ('JAM_HARIAN', JH[(t, r)])): put(W + nm, f'r={r}', t, y)
        for s in SS:
            AT[(t, s)] = v(X + 'UNIT_ALAT_RS', t, s=s) * v(X + 'JAM_ALAT_HARI', t, s=s) * HK[t] * (1 - v(X + 'HENTI_ALAT_RS', t, s=s)); put(W + 'JAM_ALAT_TERSEDIA', f's={s}', t, AT[(t, s)])
    VJ, VP, VB, VK, KT, PNL, JMU = {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for p in P:
            for c in C:
                vj = (v(X + 'PERMINTAAN_LAYANAN', t, p=p, c=c) - (0 if 'layanan ditolak tidak dikurangkan' in M else v(X + 'DITOLAK_LAYANAN', t, p=p, c=c))) * (1 + SKV[t]); VJ[(t, p, c)] = vj
                tr = v(X + 'TARIF_LAYANAN_RS', t, p=p, c=c); pk = raw(X + 'TARIF_PAKET_LAYANAN', t, p=p, c=c)
                sk = (F(0) if pk in (None, '') else max(F(0), dv(tr - F(pk), tr))) + (0 if 'selisih klaim layanan tanpa klaim ditolak' in M else v(X + 'KLAIM_DITOLAK_LAYANAN', t, p=p, c=c))
                kot = vj * tr * (1 + SKH[t]); dis = kot * v(X + 'DISKON_LAYANAN', t, p=p, c=c); kl = (kot if 'klaim layanan sebelum potongan' in M else kot - dis) * sk
                KT[(t, p, c)] = kot; PNL[(t, p, c)] = kot - dis - kl
                for nm, y in ((X + 'SELISIH_KLAIM_LAYANAN', sk), (W + 'VOL_JUAL_BP', vj), (W + 'PDPT_KOTOR', kot), (W + 'DISKON', dis), (W + 'POTONGAN_SLA', kl), (W + 'PDPT_NETO', kot - dis - kl)):
                    put(nm, f'p={p}|c={c}', t, y)
            VP[(t, p)] = sum(VJ[(t, p, c)] for c in C); VB[(t, p)] = sum(v(W + 'VOL_TAK_TAGIH', t, p=p, c=c) for c in C)
            VK[(t, p)] = VP[(t, p)] + (0 if 'layanan tanpa tagihan tidak ikut dikerjakan' in M else VB[(t, p)])
            JMU[(t, p)] = dv(sum((PNL if 'jasa medis dari pendapatan neto' in M else KT)[(t, p, c)] for c in C), VP[(t, p)]) * v(X + 'RASIO_JASA_MEDIS', t, p=p)
            for nm, y in ((W + 'VOL_JUAL_P', VP[(t, p)]), (W + 'VOL_BOCOR_P', VB[(t, p)]), (W + 'VOL_KERJA_P', VK[(t, p)]), (X + 'JASA_MEDIS_UNIT', JMU[(t, p)])): put(nm, f'p={p}', t, y)
    N8 = {(t, c): sum(PNL[(t, p, c)] for p in P) for t in T for c in C}
    AK8, LM8, TG8 = {}, {}, {}
    for c in C:
        ak0, um0 = sa(W + 'ASET_BELUM_TAGIH', c=c), sa(W + 'PDPT_MUKA', c=c)
        for t in T:
            n_ = N8[(t, c)]; ak = n_ * v(X + 'HARI_BELUM_KLAIM', t, c=c) / DAYS[t]; tr = v(W + 'UM_KONTRAK_TERIMA', t, c=c); dk = min(um0 + tr, n_); um0 = um0 + tr - dk
            TG8[(t, c)] = n_ - (ak - (0 if 'dasar tagihan mengurangkan saldo aset kontrak' in M else ak0)) - (0 if 'dasar tagihan lupa uang muka' in M else dk)
            ak0 = ak; AK8[(t, c)], LM8[(t, c)] = ak, um0
            for nm, y in (('ASET_BELUM_TAGIH', ak), ('DIAKUI_DARI_MUKA', dk), ('PDPT_MUKA', um0), ('TAGIHAN', TG8[(t, c)]), ('IF_PDPT_NETO', n_)): put(W + nm, f'c={c}', t, y)
    NETC = {q_: N5[q_] + N8[q_] for q_ in N5}; DP = {q_: DP5[q_] + TG8[q_] for q_ in N5}
    DN = {(t, c): DN5[(t, c)] + TG8[(t, c)] + (0 if 'uang muka kontrak tidak masuk dasar PPN' in M else v(W + 'UM_KONTRAK_TERIMA', t, c=c)) for t, c in N5}
    for (t, c), y in DN.items(): put(W + 'IF_DASAR_PPN', f'c={c}', t, y - DN5[(t, c)])
    for (t, c), y in NETC.items(): put('L2.IF.PDPT_NETO', f'c={c}', t, y); put('L2.IF.DASAR_PIUTANG', f'c={c}', t, DP[(t, c)]); put('L2.IF.DASAR_PPN', f'c={c}', t, DN[(t, c)])

    # ================ E8: jam dibutuhkan, utilisasi, dasar alokasi (K-120..K-122)
    JO8, JA8, UTP, TSR = {}, {}, {}, {}
    for t in T:
        u = lambda n, p: v(W + n, t, p=p); jm = lambda p, r: v(X + 'JAM_PER_LAYANAN', t, p=p, r=r); JB, UT_, UTG = {}, {}, {}
        for p in P:
            JO8[(t, p)] = VK[(t, p)] * sum(jm(p, r) for r in RR) * (1 + u('ULANG_PCT', p) + u('QC_PCT', p) + u('TUNGGU_PCT', p))
            JA8[(t, p)] = VK[(t, p)] * sum(v(X + 'JAM_ALAT_LAYANAN', t, p=p, s=s) for s in SS) * (1 + (0 if 'jam alat lini lupa porsi ulang' in M else u('ULANG_PCT', p)))
            put(W + 'JAM_ORANG_P', f'p={p}', t, JO8[(t, p)]); put(W + 'JAM_ALAT_P', f'p={p}', t, JA8[(t, p)])
        for r in RR:
            jt = sum(VP[(t, p)] * jm(p, r) for p in P)
            JB[r] = jt + sum(VB[(t, p)] * jm(p, r) + VK[(t, p)] * jm(p, r) * (u('ULANG_PCT', p) + u('QC_PCT', p) + u('TUNGGU_PCT', p)) for p in P)
            UT_[r] = dv(JB[r], JT[(t, r)]); UTG[r] = dv(jt, JT[(t, r)])
            for nm, y in (('JAM_TERTAGIH', jt), ('JAM_DIBUTUHKAN', JB[r]), ('UTIL_TOTAL', UT_[r]), ('UTIL_TAGIH', UTG[r])): put(W + nm, f'r={r}', t, y)
        UTP[t] = max((UTG if 'faktor serap memakai utilisasi tertagih' in M else UT_).values())
        TSR[t] = min(F(1), dv(sum(JB.values()), sum((JT if 'porsi terserap tanpa jam lembur' in M else JK)[(t, r)] for r in RR)))
        put(W + 'UTIL_PENENTU', '', t, UTP[t]); put(W + 'TERSERAP_PCT', '', t, TSR[t])
        for s in SS:
            y = dv(sum(VK[(t, p)] * v(X + 'JAM_ALAT_LAYANAN', t, p=p, s=s) * (1 + u('ULANG_PCT', p)) for p in P), AT[(t, s)]); put(W + 'UTIL_ALAT', f's={s}', t, y)
            if s == 'kamar operasi': put(X + 'UTIL_OK', '', t, y)

    # ================ persediaan kedua engine (K-24..K-27, K-123..K-125)
    JO = {(t, x): S[(t, x)] * v(X + 'JAM_PERAWAT_HARI', t, t=x) for t in T for x in TT}; JA = {(t, x): S[(t, x)] * v(E + 'JAM_ALAT_UNIT', t, t=x) for t in T for x in TT}
    PT = {(t, x, m): S[(t, x)] * v(X + 'BMHP_HARI', t, t=x, m=m) for t in T for x in TT for m in MM}
    PQ = {(t, q, m): VQ[(t, q)] * (0 if 'BMHP tindakan keperawatan tidak dihitung' in M else v(E + 'RESEP_LAYANAN', t, q=q, m=m)) for t in T for q in QQ for m in MM}
    PV = {(t, p, m): VK[(t, p)] * v(X + 'PAKAI_LAYANAN_STD', t, p=p, m=m) * (1 + v(W + 'ULANG_PCT', t, p=p)) * (1 + (0 if 'bahan layanan lupa susut kedaluwarsa' in M else v(X + 'SUSUT_ED', t, m=m)))
          for t in T for p in P for m in M8}
    HR, BR, SB = {}, {}, {}
    for e, lst, hg, hs, pk in ((E, MM, 'HARGA_BMHP_BANGSAL', 'HARI_STOK_BANGSAL', lambda t, m: sum(PT[(t, x, m)] for x in TT) + sum(PQ[(t, q, m)] for q in QQ)),
                               (W, M8, 'HARGA_OBAT_BMHP', 'HARI_STOK_OBAT', lambda t, m: sum(PV[(t, p, m)] for p in P))):
        for m in lst:
            su, sv = sa(e + 'STOK_UNIT', m=m), sa(e + 'SALDO_BAHAN', m=m)
            for i, t in enumerate(T):
                hb = v(X + hg, t, m=m) * (1 + SKB[t]); dio = v(X + hs, t, m=m)
                p = pk(t, m); tgt = pk(t if e == W and 'target stok obat bulan itu' in M else nxt(i), m) * dio / DAYS[t]
                bu = max(F(0), p + tgt - su); br = bu * hb; hr = dv(sv + br, su + bu); su, sv = su + bu - p, sv + br - p * hr
                HR[(e, t, m)], BR[(e, t, m)], SB[(e, t, m)] = hr, br, sv
                for nm, y in (('PAKAI_M', p), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('BELI_RP', br), ('HARGA_RATA', hr), ('PAKAI_RP', p * hr), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)):
                    put(e + nm, f'm={m}', t, y)
    HT = {(t, m): v(X + 'HARGA_BMHP_BANGSAL', t, m=m) * (1 + SKB[t]) if 'biaya bahan bangsal memakai harga beli' in M else HR[(E, t, m)] for t in T for m in MM}   # harga beban bahan per kamar
    EN, EQ, SBK, BLN, HB = {}, {}, {}, {}, {}
    for t in T:
        for x in TT:
            put(E + 'JAM_ORANG_T', f't={x}', t, JO[(t, x)]); put(E + 'JAM_MESIN_T', f't={x}', t, JA[(t, x)])
            for m in MM: put(E + 'BIAYA_BAHAN_T', f't={x}|m={m}', t, PT[(t, x, m)] * HT[(t, m)])
            EN[(t, x)] = S[(t, x)] * sum(v(X + 'ENERGI_HARI', t, t=x, j=j) * v(X + 'HARGA_ENERGI_RS', t, j=j) for j in JJ) * II[t] * (1 + SKE[t]); put(E + 'ENERGI_T', f't={x}', t, EN[(t, x)])
        for q in QQ:
            for m in MM: put(E + 'BIAYA_BAHAN_Q', f'q={q}|m={m}', t, PQ[(t, q, m)] * HR[(E, t, m)])
            EQ[(t, q)] = VQ[(t, q)] * sum(v(E + 'ENERGI_UNIT_Q', t, q=q, j=j) * v(X + 'HARGA_ENERGI_RS', t, j=j) for j in JJ) * II[t] * (1 + SKE[t]); put(E + 'ENERGI_Q', f'q={q}', t, EQ[(t, q)])
        for p in P:
            for m in M8: put(W + 'PAKAI', f'p={p}|m={m}', t, PV[(t, p, m)]); HB[(t, p, m)] = PV[(t, p, m)] * (v(X + 'HARGA_OBAT_BMHP', t, m=m) * (1 + SKB[t]) if 'biaya bahan layanan memakai harga beli' in M else HR[(W, t, m)]); put(W + 'BIAYA_BAHAN', f'p={p}|m={m}', t, HB[(t, p, m)])
            SBK[(t, p)] = VK[(t, p)] * JMU[(t, p)] * (1 if 'jasa medis tanpa indeks inflasi' in M else II[t]); BLN[(t, p)] = v(W + 'BIAYA_LAIN', t, p=p); put(W + 'BIAYA_SUBKON', f'p={p}', t, SBK[(t, p)])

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
        u5 = (sum(JO[(t, x)] for x in TT if txt(E + 'BASIS_UPAH', t, t=x) == 'JAM') * tj + (0 if 'jasa visite tidak masuk upah borongan' in M else sum(VQ[(t, q)] * BRG[(t, q)] for q in QQ))) * (1 if 'upah harian bangsal tanpa indeks upah' in M else IU[t]) * (1 + SKU[t])
        u8 = sum(JH[(t, r)] for r in RR) * tj * IU[t] * (1 + SKU[t])
        put(E + 'UPAH_VARIABEL', '', t, u5); put(W + 'UPAH_VARIABEL', '', t, u8); uvar = u5 + (0 if 'upah harian layanan tidak masuk lapis umum' in M else u8); put('L2.IF.UPAH_VARIABEL', '', t, uvar)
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
            SD[t][k] = dict(gaji=gaji, tot=tot, ug=ug, ub=ub, thr_ak=thr_b[k], bon_ak=bon_b[k])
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
        put(E + 'IF_SDM_DISERAP', '', t, P5 * (Lg + sum(umum))); put(W + 'IF_SDM_DISERAP', '', t, P8 * (Lg + sum(umum)))
        # --- E5
        bas = {'JO': {x: JO[(t, x)] for x in TT}, 'JA': {x: JA[(t, x)] for x in TT}, 'VO': {x: S[(t, x)] for x in TT}, 'LU': {x: LU[(t, x)] for x in TT}}
        n_ = {k: sum(b.values()) for k, b in bas.items()}
        d = [v(E + 'POOL_LISTRIK_DASAR', t) * I * se] + [v(n, t) * I for n in (X + 'POOL_AIR_RS', E + 'POOL_PEML_ALAT_DASAR', X + 'POOL_BANGUNAN_RS', X + 'POOL_BERSIH_RS', E + 'POOL_MUTU_DASAR', X + 'POOL_ASURANSI_RS')]
        lg = v(E + 'POOL_LISTRIK_TARIF', t) * n_['JA'] * I * se; ag = v(E + 'POOL_AIR_TARIF', t) * n_['JA' if 'tarif air jam alat' in M else 'VO'] * I
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * n_['JA'] * I
        ok = dv(n_['VO'], sum(KP[(t, x)] for x in TT)); fs = min(F(1), ok / v(X + 'BOR_NORMAL', t))
        ov, idle = alok([y * P5 for y in umum] + d, [v(E + 'POOL_VAR_PCT', t, g=z) for z in G], fs, BP5, bas, TT); idle5 = idle
        hp5, hq5, tetp = F(0), F(0), F(0)
        for x in TT:
            ger = dv((lg + pg) * JA[(t, x)], n_['JA']) + dv(ag * S[(t, x)], n_['VO']); up = Lg * (1 if 'upah bangsal lupa porsi' in M else P5) * JO[(t, x)] / n_['JO']
            h = sum(PT[(t, x, m)] * HT[(t, m)] for m in MM) + up + EN[(t, x)] + ov[x] + ger; hp5 += h; tetp += up + EN[(t, x)] + ov[x] + ger
            for nm, y in (('OVH_GERAK', ger), ('OVH_T', ov[x] + ger), ('UPAH_T', up), ('HPP_T', h)): put(E + nm, f't={x}', t, y)
        for q in QQ: h = sum(PQ[(t, q, m)] * HR[(E, t, m)] for m in MM) + EQ[(t, q)]; hq5 += h; put(E + 'HPP_Q', f'q={q}', t, h)
        tun5 = sum(d) + lg + ag + pg; ot5 = tun5 + sum(EN[(t, x)] for x in TT) + sum(EQ[(t, q)] for q in QQ)
        for nm, y in (('POOL_LISTRIK', d[0] + lg), ('POOL_AIR', d[1] + ag), ('POOL_PEML_ALAT', d[2] + pg), ('POOL_PEML_BANG', d[3]), ('POOL_KEBERSIHAN', d[4]), ('POOL_MUTU', d[5]),
                      ('POOL_ASURANSI', d[6]), ('POOL_PENY', umum[2] * P5), ('POOL_TUNAI', tun5), ('OKUPANSI_TOTAL', ok), ('FAKTOR_SERAP', fs), ('IDLE', idle5), ('IF_HPP', hp5 + hq5 + idle5),
                      ('IF_OVH_TUNAI', ot5), ('POOL_LISTRIK_GERAK', lg), ('POOL_AIR_GERAK', ag), ('POOL_PEML_ALAT_GERAK', pg)): put(E + nm, '', t, y)
        # --- E8
        bas8 = {'JO': {p: JO8[(t, p)] for p in P}, 'JA': {p: JA8[(t, p)] for p in P}, 'VO': {p: VK[(t, p)] for p in P}, 'LU': {p: v(W + 'LUAS_JASA', t, p=p) for p in P}}
        sjo, sja = sum(bas8['JO'].values()), sum(bas8['JA'].values())
        d8 = [v(n, t) * I for n in (X + 'POOL_ALAT_MEDIS', W + 'POOL_KENDARAAN_DASAR', X + 'POOL_LISENSI_RS', W + 'POOL_UTIL_OPS_DASAR', W + 'POOL_ASURANSI_OPS_DASAR', W + 'POOL_PELATIHAN_DASAR', W + 'POOL_PEML_FASILITAS_DASAR')]
        d8[3] *= se
        ag8 = v(W + 'POOL_PEML_ALAT_TARIF', t) * sja * I; ug8 = v(W + 'POOL_UTIL_OPS_TARIF', t) * sja * I * se; kg8 = v(W + 'POOL_KENDARAAN_TARIF', t) * (sja if 'tarif kendaraan jam alat' in M else sjo) * I
        fs8 = min(F(1), UTP[t] / v(X + 'UTIL_NORMAL_RS', t))
        ov8, idle8 = alok([y * P8 for y in umum] + d8, [v(W + 'POOL_VAR_PCT', t, g=z) for z in G8], fs8, BP8, bas8, P)
        lg8 = Lg * P8; bench = lg8 * (1 - TSR[t]); hp8 = F(0)
        for p in P:
            ger = dv((ag8 + ug8) * JA8[(t, p)], sja) + dv(kg8 * JO8[(t, p)], sjo); up = lg8 * TSR[t] * JO8[(t, p)] / sjo
            h = sum(HB[(t, p, m)] for m in M8) + up + SBK[(t, p)] + BLN[(t, p)] + ov8[p] + ger; hp8 += h
            for nm, y in (('OVH_GERAK', ger), ('OVH_PRODUK', ov8[p] + ger), ('UPAH_PRODUK', up), ('HPP', h)): put(W + nm, f'p={p}', t, y)
        tun8 = sum(d8) + ag8 + ug8 + kg8; ot8 = tun8 + sum(SBK[(t, p)] + BLN[(t, p)] for p in P)
        for nm, y in (('POOL_PEML_ALAT', d8[0] + ag8), ('POOL_KENDARAAN', d8[1] + kg8), ('POOL_LISENSI', d8[2]), ('POOL_UTIL_OPS', d8[3] + ug8), ('POOL_ASURANSI_OPS', d8[4]), ('POOL_PELATIHAN', d8[5]),
                      ('POOL_PEML_FASILITAS', d8[6]), ('POOL_PENY', umum[2] * P8), ('POOL_TUNAI', tun8), ('FAKTOR_SERAP', fs8), ('IDLE', idle8), ('BENCH', bench), ('IF_HPP', hp8 + idle8 + bench),
                      ('IF_OVH_TUNAI', ot8), ('POOL_PEML_ALAT_GERAK', ag8), ('POOL_KENDARAAN_GERAK', kg8), ('POOL_UTIL_OPS_GERAK', ug8), ('AMORT_PENGEMBANGAN', F(0)), ('SALDO_PENGEMBANGAN', F(0))): put(W + nm, '', t, y)
        # --- pos lapis khusus (O.1, memo)
        pin = sum(N5[(t, c)] for c in C); hr_ = sum(S[(t, x)] for x in TT); pj = sum(PNL[(t, P[0], c)] for c in C); pp = sum(PNL[(t, p, c)] for p in P[1:] for c in C)
        for nm, y in (('PDPT_INAP', pin), ('ARPOB', dv(pin, hr_)), ('PDPT_JALAN', pj), ('PDPT_PENUNJANG', pp), ('PENGURANG_KLAIM', sum(PK[(t, x, c)][2] for x in TT for c in C) + sum(R[(W + 'POTONGAN_SLA', f'p={p}|c={c}')][t] for p in P for c in C)),
                      ('JASA_MEDIS_TOTAL', sum(SBK[(t, p)] for p in P) + sum(VQ[(t, q)] * BRG[(t, q)] for q in QQ)), ('BEBAN_OBAT_BMHP', sum(PV[(t, p, m)] * HR[(W, t, m)] for p in P for m in M8)),
                      ('PERSEDIAAN_OBAT', sum(SB[(W, t, m)] for m in M8)), ('BIAYA_LAYANAN_TOTAL', hp5 + hq5 + hp8), ('BIAYA_TETAP_LAYANAN', tetp), ('MARGIN_LAYANAN', pin + pj + pp - hp5 - hq5 - hp8)): put(X + nm, '', t, y)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM) + sum(sa(W + 'SALDO_BAHAN', m=m) for m in M8)
            + sum(sa(W + 'ASET_BELUM_TAGIH', c=c) for c in C) + sa(W + 'UM_DINAS')
            + sum(sa(E + 'ASET_KONTRAK', c=c) for c in C) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sum(sa(E + 'SALDO_MUKA', c=c) + sa(E + 'SALDO_DEPOSIT', c=c) + sa(E + 'SALDO_PUNGUT', c=c) + sa(W + 'PDPT_MUKA', c=c) for c in C)
            + (sa('L1.9.UTANG_GAJI', k='LANGSUNG') if 'utang gaji langsung dicatat lagi' in M else 0))
    st.update(mka=mka0, mkl=mkl0, kdb=sa('L1.12.KAS_DIBATASI_LAIN'))
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = II[t]
        pend = sum(NETC[(t, c)] for c in C)
        hpp = gg(E + 'IF_HPP', t) + gg(W + 'IF_HPP', t)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum((sum(JU[(t, x, c)] for x in TT) + sum(VJ[(t, p, c)] for p in P)) * v('L1.8.KIRIM_UNIT', t, c=c) for c in C)
        komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = sum(v(E + 'BEBAN_JUAL_LAIN', t, c=c) + v(W + 'BEBAN_JUAL_LAIN', t, c=c) for c in C)
        piut = {c: DP[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A)
        potong = sum(v(E + 'DEPOSIT_POTONG', t, c=c) for c in C)
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + potong
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(DN[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(BR[(E, t, m)] for m in MM) + sum(BR[(W, t, m)] for m in M8)
        ovt = gg(E + 'IF_OVH_TUNAI', t) + gg(W + 'IF_OVH_TUNAI', t)
        dlain = gat + ovt + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + ovt) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(SB[(E, t, m)] for m in MM) + sum(SB[(W, t, m)] for m in M8)
        aol = sum(AK5[(t, c)] + AK8[(t, c)] for c in C)
        lol = sum(SM[(t, c)] + SDP[(t, c)] + LM8[(t, c)] for c in C) + (SD[t]['LANGSUNG']['ug'] if 'utang gaji langsung dicatat lagi' in M else 0)
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + lol + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - (v('L1.12.KAS_DIBATASI_LAIN', t) - st['kdb'])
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
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + ptg + st['kdb']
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
        'PENJUALAN': [(E + 'PDPT_KOTOR', -1)], 'K5_PDPT_LAYANAN': [(E + 'PDPT_LAYANAN', -1)], 'POTONGAN': [(E + 'DISKON', 1), (W + 'DISKON', 1)], 'KLAIM': [(E + 'KLAIM', 1)],
        'ENERGI': [(E + 'ENERGI_T', 1), (E + 'ENERGI_Q', 1)], 'IDLE': [(E + 'IDLE', 1), (W + 'IDLE', 1)], 'HPP': [(E + 'BIAYA_BAHAN_T', 1), (E + 'BIAYA_BAHAN_Q', 1)],
        **{'K5_OPS_' + z: [(E + 'POOL_' + z, 1)] for z in ('LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI')},
        'K8_PDPT_JASA': [(W + 'PDPT_KOTOR', -1)], 'K8_POT_SLA': [(W + 'POTONGAN_SLA', 1)], 'K8_HPP': [(W + 'BIAYA_BAHAN', 1)], 'K8_SUBKON': [(W + 'BIAYA_SUBKON', 1)], 'K8_BENCH': [(W + 'BENCH', 1)],
        **{'K8_OVH_' + z: [(W + 'POOL_' + z, 1)] for z in ('PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS')},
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
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1), 'JUAL_KHUSUS': (E + 'BEBAN_JUAL_LAIN', 1), 'K8_LAIN': (W + 'BIAYA_LAIN', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'PERS_BAHAN': (E + 'SALDO_BAHAN', 1), 'K5_ASET_KONTRAK': (E + 'ASET_KONTRAK', 1), 'K5_JAMINAN': (E + 'SALDO_DEPOSIT', -1),
               'K8_PERS_HABIS': (W + 'SALDO_BAHAN', 1), 'K8_ASET_KONTRAK': (W + 'ASET_BELUM_TAGIH', 1), 'K8_LIAB_MUKA': (W + 'PDPT_MUKA', -1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C) - tot(E + 'SALDO_MUKA', t)
        out[('KAS_DIBATASI_LAIN', t)] = v('L1.12.KAS_DIBATASI_LAIN', t)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-49/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-49/tb_akhir.csv', encoding='utf-8'))}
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
