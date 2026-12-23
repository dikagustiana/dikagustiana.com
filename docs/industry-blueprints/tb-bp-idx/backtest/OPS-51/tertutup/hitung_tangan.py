"""Hitung tangan OPS-51 (E5, sekolah berasrama) menurut KEBIJAKAN.md, untuk memeriksa kalimat penulis terhadap keluaran mesin
/tmp/s7/f/OPS-51 (dibuat mandor). Mesin hitung TIDAK dijalankan. Lapis umum mengikuti OPS-37/tertutup/hitung_tangan.py (L1 dan IF
sama), engine E5 dan lapis khusus ditulis dari bagian B-E dan O kebijakan. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-51/'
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
TT, C, Q, MM, G = (ANG[(x, 'E5')] for x in 'tcqmg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]


def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))


ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']


def raw(id_, t='*', /, **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    return d[t] if t in d else d.get('*')


def v(id_, t='*', /, **ix):
    x = raw(id_, t, **ix)
    return F(0) if x in (None, '') else F(x)


def txt(id_, t='*', /, **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, /, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03
def dv(a, b): return a / b if b else F(0)


T3 = lambda t, c: f't={t}|c={c}'
KK, AS = 'kursi kelas', 'tempat tidur asrama'
KT, BK, EK = 'katering', 'buku dan seragam', 'ekstrakurikuler'
# pool (K-29): basis jam orang, jam alat, unit terjual, luas; urutan anggota g
BASIS_POOL = ['JO', 'JO', 'JA', 'JA', 'VO', 'JA', 'LU', 'LU', 'VO', 'JA']
GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
X = 'L3.OPS51.'
E = 'L2.E5.'


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
        put('L1.1.IDX_INFL', '', t, a_); put('L1.1.IDX_UPAH', '', t, b_)
    SKV = {t: v('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: v('L1.17.SKEN_HARGA', t) for t in T}
    SKB = {t: v('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: v('L1.17.SKEN_ENERGI', t) for t in T}
    SKU = {t: v('L1.17.SKEN_UPAH', t) for t in T}
    PB = v(E + 'PORSI_BERSAMA')

    # ---------------- B, C: siswa, kapasitas, terjual, pendapatan (K-10..K-23a)
    TJ, NT, LY, VQ, NETC, TAG, DM = {}, {}, {}, {}, {}, {}, {}
    JO, JA, VO, LU, HON = {}, {}, {}, {}, {}
    muka = {c: sa(E + 'SALDO_MUKA', c=c) for c in C}; hist = {c: [] for c in C}
    for t in T:
        rb = v(X + 'ROMBEL_AKTIF', t) + (v(X + 'ROMBEL_TAMBAHAN', t) if 'rombel tambahan terlupa' not in M else 0)
        kpr = v(X + 'KURSI_PER_ROMBEL', t)
        fis = {KK: rb * kpr, AS: v(X + 'KAMAR_ASRAMA', t) * v(X + 'BED_PER_KAMAR', t)}
        ts = v(X + 'TAHUN_STUDI', t) * 12
        minta, baru, up, tar, pot = {}, {}, {}, {}, {}
        for c in C:
            bisa = v(X + 'SISWA_AWAL', t, c=c) * (1 - v(X + 'LULUS_PCT', t, c=c))
            lanj = bisa * (1 - (v(X + 'KELUAR_PCT', t, c=c) if 'siswa keluar terlupa' not in M else 0))
            baru[c] = v(X + 'PENDAFTAR', t, c=c) * (v(X + 'PORSI_LAYAK', t, c=c) if 'porsi layak terlupa' not in M else 1) * v(X + 'KONVERSI', t, c=c)
            minta[(KK, c)] = lanj + baru[c]; minta[(AS, c)] = v(X + 'PENGHUNI_ASRAMA', t, c=c)
            up[c] = v(X + 'UANG_PANGKAL', t, c=c) / ts
            te = v(X + 'TARIF_SPP', t, c=c) + (up[c] if 'tarif tanpa uang pangkal' not in M else 0)
            tar[(KK, c)] = te; tar[(AS, c)] = v(X + 'TARIF_ASRAMA', t, c=c)
            pot[(KK, c)] = v(X + 'POTONGAN_PCT', t, c=c); pot[(AS, c)] = v(E + 'DISKON_PCT', t, t=AS, c=c)
            ix = f'c={c}'
            for nm, x in (('SISWA_BISA_LANJUT', bisa), ('SISWA_LANJUT', lanj), ('SISWA_BARU', baru[c]), ('SISWA_DIMINTA', lanj + baru[c]),
                          ('UP_BULAN', up[c]), ('TARIF_EFEKTIF', te), ('RETENSI', dv(lanj, bisa))): put(X + nm, ix, t, x)
        kap = {}
        for u in TT:
            hj = DAYS[t] - v(E + 'HARI_TUTUP', t, t=u)
            put(E + 'HARI_JUAL', f't={u}', t, hj)
            kap[u] = (fis[u] - v(E + 'UNIT_TUTUP', t, t=u)) * hj * dv(F(1), hj)
            put(E + 'KAP_BULAN', f't={u}', t, kap[u]); put(E + 'UNIT_TERSEDIA', f't={u}', t, fis[u])
            for c in C: minta[(u, c)] *= 1 + SKV[t]
            sm = sum(minta[(u, c)] for c in C)
            f = min(F(1), dv(kap[u], sm)) if 'terjual tidak dibatasi kapasitas' not in M else F(1)
            for c in C:
                q = minta[(u, c)] * f; DM[(t, u, c)] = minta[(u, c)]
                TJ[(t, u, c)] = q; tg = max(q, v(E + 'MIN_TAGIH', t, t=u, c=c)); TAG[(t, u, c)] = tg
                kot = tg * tar[(u, c)] * (1 + SKH[t]); dis = kot * pot[(u, c)]; kl = (kot - dis) * v(E + 'KLAIM_PCT', t, t=u, c=c)
                NT[(t, u, c)] = kot - dis - kl
                for nm, x in (('PERMINTAAN_BP', minta[(u, c)]), ('TERJUAL', q), ('TAGIH', tg), ('DITOLAK', minta[(u, c)] - q), ('TARIF_BP', tar[(u, c)]),
                              ('PDPT_KOTOR', kot), ('DISKON', dis), ('KLAIM', kl), ('PDPT_NETO', NT[(t, u, c)])):
                    put(E + nm, T3(u, c), t, x)
            VO[(t, u)] = sum(TJ[(t, u, c)] for c in C); LU[(t, u)] = fis[u] * v(E + 'LUAS_UNIT', t, t=u)
            put(E + 'OKUPANSI', f't={u}', t, dv(VO[(t, u)], kap[u])); put(E + 'LUAS_T', f't={u}', t, LU[(t, u)])
        okt = sum(VO[(t, u)] for u in TT) / sum(kap.values()); put(E + 'OKUPANSI_TOTAL', '', t, okt)
        # layanan (K-15, K-23)
        ints = {EK: v(X + 'PARTISIPASI_EKSTRA', t), KT: v(X + 'PARTISIPASI_KATERING', t), BK: v(X + 'PEMBELIAN_BUKU', t)}
        tl = {EK: 'TARIF_EKSTRA', KT: 'TARIF_KATERING', BK: 'TARIF_BUKU'}
        for q in Q:
            for c in C:
                dsr = TJ[(t, KK, c)] if 'volume layanan dari permintaan' not in M else DM[(t, KK, c)]
                vl = dsr * ints[q]; pl = vl * v(X + tl[q], t, c=c) * (1 + SKH[t])
                LY[(t, q, c)] = pl; VQ[(t, q)] = VQ.get((t, q), F(0)) + vl
                put(E + 'VOL_LAYANAN', f'q={q}|c={c}', t, vl); put(E + 'PDPT_LAYANAN', f'q={q}|c={c}', t, pl)
            put(E + 'VOL_LAYANAN_Q', f'q={q}', t, VQ[(t, q)])
        for c in C:
            NETC[(t, c)] = sum(NT[(t, u, c)] for u in TT) + sum(LY[(t, q, c)] for q in Q)
            ter = v(X + 'UANG_PANGKAL', t, c=c) * baru[c] * (1 - (v(X + 'POTONGAN_PCT', t, c=c) if 'uang pangkal diterima dikurangi potongan' in M else 0))
            hist[c].append((t, ter, ts if 'masa uang pangkal lupa dikali dua belas' not in M else ts / 12))
            dia = sum(j / n for tb_, j, n in hist[c] if mi(t) - mi(tb_) < n)
            muka[c] += ter - dia; ix = f'c={c}'
            put(X + 'UANG_PANGKAL_TERIMA', ix, t, ter); put(E + 'TERIMA_MUKA', ix, t, ter); put(E + 'DIAKUI_MUKA', ix, t, dia); put(E + 'SALDO_MUKA', ix, t, muka[c])
            put(E + 'PDPT_NETO_KANAL', ix, t, NETC[(t, c)])
            put(E + 'IF_DASAR_PIUTANG', ix, t, NETC[(t, c)] - (dia if 'dasar tagihan tidak dikurangi muka' not in M else 0))
            put(E + 'IF_DASAR_PPN', ix, t, NETC[(t, c)] - dia + ter)
            put(E + 'IF_VOL_JUAL', ix, t, sum(TJ[(t, u, c)] for u in TT))
        # jam (K-23a)
        jou = {KK: v(X + 'JAM_PELAJARAN_ROMBEL', t) / kpr, AS: v(E + 'JAM_ORANG_UNIT', t, t=AS)}
        for u in TT:
            JO[(t, u)] = VO[(t, u)] * jou[u]; JA[(t, u)] = VO[(t, u)] * v(E + 'JAM_ALAT_UNIT', t, t=u)
            put(E + 'JAM_ORANG_T', f't={u}', t, JO[(t, u)]); put(E + 'JAM_MESIN_T', f't={u}', t, JA[(t, u)])
        HON[t] = v(X + 'JAM_LEBIH', t) * v(X + 'HONOR_JAM', t) / (kpr if 'honor lupa dibagi kursi' not in M else 1); put(X + 'HONOR_PER_KURSI', '', t, HON[t])

    # ---------------- D: bahan dan energi (K-24..K-28)
    def pakai(t, m): return VQ[(t, KT)] * v(X + 'BAHAN_PER_PORSI', t) if m == 'bahan katering' else VQ[(t, BK)] * v(X + 'BUKU_PER_PAKET', t)
    def harga(t, m): return v(X + ('HARGA_BAHAN_KATERING' if m == 'bahan katering' else 'HARGA_BUKU'), t) * (1 + SKB[t])
    INV, BB, EN = {}, {}, {}
    for m in MM:
        su, sv = sa(E + 'STOK_UNIT', m=m), sa(E + 'SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            pm = pakai(t, m); pn = pakai(nxt(i), m) if 'target stok memakai bulan berjalan' not in M else pm
            tgt = pn * v(E + 'DIO_BAHAN', t, m=m) / DAYS[t]
            bu = max(F(0), pm + tgt - su); hi = harga(t, m); brp = bu * hi; hr = dv(sv + brp, su + bu); prp = pm * hr
            su, sv = su + bu - pm, sv + brp - prp
            INV[(t, m)] = dict(brp=brp, saldo=sv)
            BB[(t, m)] = pm * (hr if 'biaya bahan layanan dinilai harga beli' not in M else hi)
            for nm, x in (('PAKAI_M', pm), ('STOK_TARGET', tgt), ('BELI_UNIT', bu), ('HARGA_BAHAN', hi), ('BELI_RP', brp), ('HARGA_RATA', hr),
                          ('PAKAI_RP', prp), ('STOK_UNIT', su), ('SALDO_BAHAN', sv)): put(E + nm, f'm={m}', t, x)
    for t in T:
        for q in Q:
            EN[(t, q)] = VQ[(t, q)] * v(E + 'ENERGI_UNIT_Q', t, q=q, j='gas') * v(E + 'HARGA_ENERGI', t, j='gas') * (IINF[t] if 'energi tanpa indeks' not in M else 1) * (1 + SKE[t])
            put(E + 'ENERGI_Q', f'q={q}', t, EN[(t, q)])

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
        nm_ = int(t[-2:])
        bor = VO[(t, KK)] * HON[t]; pel = VQ[(t, EK)] * v(X + 'PELATIH_PER_PESERTA', t)
        uvar = (bor + (pel if 'honor pelatih terlupa' not in M else 0)) * (IUPAH[t] if 'upah borongan tanpa indeks' not in M else 1) * (1 + SKU[t])
        put(E + 'UPAH_VARIABEL', '', t, uvar)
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

    # ---------------- E. pool, faktor serap, alokasi, beban pokok (K-29..K-37)
    CO = {}
    for t in T:
        I = IINF[t]; sk = 1 + SKE[t]
        jo = {u: JO[(t, u)] for u in TT}; ja = {u: JA[(t, u)] for u in TT}; vo = {u: VO[(t, u)] for u in TT}; lu = {u: LU[(t, u)] for u in TT}
        bas = dict(JO=jo, JA=ja, VO=vo, LU=lu)
        d_ = lambda n: v(E + f'POOL_{n}_DASAR', t) * I
        lg = v(E + 'POOL_LISTRIK_TARIF', t) * sum(ja.values()) * (I if 'tarif listrik tanpa indeks' not in M else 1) * sk
        ag = v(E + 'POOL_AIR_TARIF', t) * sum((vo if 'tarif air memakai jam alat' not in M else ja).values()) * I
        pg = v(E + 'POOL_PEML_ALAT_TARIF', t) * sum(ja.values()) * I
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_tuj(t, 'PABRIK') * PB, d_('LISTRIK') * sk, d_('AIR'),
               d_('PEML_ALAT'), d_('PEML_BANG'), d_('KEBERSIHAN'), d_('MUTU'), d_('ASURANSI')]
        tunai = sum(nil[3:]) + lg + ag + pg
        for nm, x in zip(('SDM_TL', 'STAF', 'PENY', 'LISTRIK_POKOK', 'AIR_POKOK', 'PEML_ALAT_POKOK', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI'), nil): put(E + 'POOL_' + nm, '', t, x)
        for nm, x in (('LISTRIK_GERAK', lg), ('AIR_GERAK', ag), ('PEML_ALAT_GERAK', pg), ('LISTRIK', nil[3] + lg), ('AIR', nil[4] + ag), ('PEML_ALAT', nil[5] + pg), ('TUNAI', tunai)): put(E + 'POOL_' + nm, '', t, x)
        if 'bagian bertarif listrik ikut nilai pool' in M: nil[3] += lg
        var = [nil[i] * v(E + 'POOL_VAR_PCT', t, g=G[i]) for i in range(10)]; tet = [a - b for a, b in zip(nil, var)]
        okt = R[(E + 'OKUPANSI_TOTAL', '')][t]
        fs = min(F(1), okt / (v(E + 'OKUPANSI_NORMAL', t) if 'faktor serap tanpa okupansi normal' not in M else 1))
        idle = sum(tet) * (1 - fs)
        put(E + 'FAKTOR_SERAP', '', t, fs); put(E + 'IDLE', '', t, idle)
        ltot = SD[t]['LANGSUNG']['tot'] * PB; hpp = F(0); htt = F(0)
        for u in TT:
            por = lambda b: bas[b][u] / sum(bas[b].values())
            og = lg * por('JA' if 'bagian listrik bertarif dibagi menurut terjual' not in M else 'VO') + ag * por('VO') + pg * por('JA')
            al = [(var[i] + tet[i] * fs) * por(BASIS_POOL[i]) for i in range(10)]
            ov = sum(al) + (og if 'bagian bertarif tidak masuk overhead per tipe' not in M else 0)
            up = ltot * por('JO' if 'upah langsung dibagi menurut jam alat' not in M else 'JA'); ht = up + ov; htt += ht
            for i in range(10): put(E + 'ALOKASI', f'g={G[i]}|t={u}', t, al[i])
            for nm, x in (('OVH_GERAK', og), ('OVH_T', ov), ('UPAH_T', up), ('HPP_T', ht)): put(E + nm, f't={u}', t, x)
        hq = F(0); mq = {KT: 'bahan katering', BK: 'buku dan seragam'}
        for q in Q:
            if q in mq:
                if 'beban bahan kegiatan tidak diakui' in M: BB[(t, mq[q])] = F(0)
                put(E + 'BIAYA_BAHAN_Q', f'q={q}|m={mq[q]}', t, BB[(t, mq[q])])
            x = (BB[(t, mq[q])] if q in mq else 0) + EN[(t, q)]; hq += x; put(E + 'HPP_Q', f'q={q}', t, x)
        put(E + 'IF_HPP', '', t, htt + hq + (idle if 'beban menganggur tidak masuk beban pokok' not in M else 0))
        CO[t] = dict(tunai=tunai, en=sum(EN[(t, q)] for q in Q))
        # memo yang masuk POS-RINCI (bagian O)
        put(X + 'F_SPP', '', t, sum(NT[(t, KK, c)] * v(X + 'TARIF_SPP', t, c=c) / R[(X + 'TARIF_EFEKTIF', f'c={c}')][t] for c in C))
        put(X + 'F_GURU', '', t, R[(E + 'UPAH_T', f't={KK}')][t] + (VO[(t, KK)] * HON[t] if 'honor jam lebih dijumlah lagi di memo guru' in M else 0))
        put(X + 'BIAYA_PER_KURSI', '', t, (htt + hq + idle) / sum(R[(E + 'UNIT_TERSEDIA', f't={u}')][t] for u in TT))

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa(E + 'SALDO_BAHAN', m=m) for m in MM)
            + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI') + sum(sa(E + 'SALDO_MUKA', c=c) for c in C))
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
        piut = {c: R[(E + 'IF_DASAR_PIUTANG', f'c={c}')][t] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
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
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(R[(E + 'IF_DASAR_PPN', f'c={c}')][t] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = sum(INV[(t, m)]['brp'] for m in MM)
        ovt = CO[t]['tunai'] + CO[t]['en']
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
        pers = sum(INV[(t, m)]['saldo'] for m in MM)
        muk = sum(R[(E + 'SALDO_MUKA', f'c={c}')][t] for c in C)
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + muk + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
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
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for nmx, y in (('IF_BELI', beli), ('IF_SALDO_PERSEDIAAN', pers), ('IF_OVH_TUNAI', ovt), ('IF_BEBAN_JUAL_ENGINE', bje), ('IF_LIAB_OPS_LAIN', muk)):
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
        'PENJUALAN': [(E + 'PDPT_KOTOR', -1)], 'K5_PDPT_LAYANAN': [(E + 'PDPT_LAYANAN', -1)], 'POTONGAN': [(E + 'DISKON', 1)], 'KLAIM': [(E + 'KLAIM', 1)],
        'ENERGI': [(E + 'ENERGI_Q', 1)], 'K5_OPS_LISTRIK': [(E + 'POOL_LISTRIK', 1)], 'K5_OPS_AIR': [(E + 'POOL_AIR', 1)],
        'K5_OPS_PEML_ALAT': [(E + 'POOL_PEML_ALAT', 1)], 'K5_OPS_PEML_BANG': [(E + 'POOL_PEML_BANG', 1)], 'K5_OPS_KEBERSIHAN': [(E + 'POOL_KEBERSIHAN', 1)],
        'K5_OPS_MUTU': [(E + 'POOL_MUTU', 1)], 'K5_OPS_ASURANSI': [(E + 'POOL_ASURANSI', 1)],
        'IDLE': [(E + 'IDLE', 1)], 'HPP': [(E + 'BIAYA_BAHAN_Q', 1)],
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
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1), 'LISTING': ('L1.8.LISTING', 1), 'JUAL_KHUSUS': (E + 'BEBAN_JUAL_LAIN', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items():
            out[(ak, t)] = sg * sum(F(x) for ix, d in ISI.get(i, {}).items() for u in T if mi(u) <= mi(t) for x in [d.get(u, d.get('*', '0')) or '0'])
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'PERS_BAHAN': (E + 'SALDO_BAHAN', 1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C) - tot(E + 'SALDO_MUKA', t)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-51/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-51/tb_akhir.csv', encoding='utf-8'))}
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
