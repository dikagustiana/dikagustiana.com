# Hitung tangan KUNCI OPS-79 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-79 dan masukan/*.csv.
# Tidak membaca registry, paket, mesin, atau hasilnya. Presisi penuh (Fraction); pembulatan hanya saat menulis.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-79'
MAS = OUT + '/masukan'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ masukan
PER = rd(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER) and T == ['2027-01', '2027-02', '2027-03']
ANG = {}
for r in rd(MAS + '/anggota.csv'): ANG.setdefault((r['lingkup'], r['dimensi']), []).append(r['anggota'])
def kunci_ix(s): return frozenset(kv.split('=', 1)[0] + '=' + kv.split('=', 1)[1] for kv in s.split('|')) if s else frozenset()
ISI = {}
for r in rd(MAS + '/isian.csv'):
    k = (r['id'], kunci_ix(r['indeks']), r['periode']); assert k not in ISI, k
    ISI[k] = r['nilai']
SAW = {}
for r in rd(MAS + '/saldo_awal.csv'):
    k = (r['id'], kunci_ix(r['indeks'])); assert k not in SAW, k
    SAW[k] = F(r['nilai'])
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}
TERPAKAI, TERPAKAI_SA = set(), set()
def teks(id_, per='*', /, **ix):
    k = frozenset(f'{a}={b}' for a, b in ix.items())
    for p in (per, '*'):
        if (id_, k, p) in ISI:
            TERPAKAI.add(id_); return ISI[(id_, k, p)]
    return None
def isi(id_, per='*', /, **ix):                   # K-04: kosong berarti nol
    v = teks(id_, per, **ix); return F(v) if v not in (None, '') else F(0)
def saw(id_, **ix):
    TERPAKAI_SA.add(id_); return SAW.get((id_, frozenset(f'{a}={b}' for a, b in ix.items())), F(0))

C = ANG[('L1', 'c')]; TP = ANG[('E5', 't')]; Q = ANG[('E5', 'q')]; M5 = ANG[('E5', 'm')]; J = ANG[('E5', 'j')]
KO = ANG[('E5', 'o')]; G5 = ANG[('E5', 'g')]; VK = ANG[('E6', 'v')]; M6 = ANG[('E6', 'm')]; G6 = ANG[('E6', 'g')]
K = ANG[('L1', 'k')]; A = ANG[('L1', 'a')]; LS_ = ANG[('L1', 'l')]; FAS = ANG[('L1', 'f')]; DEP = ANG[('L1', 'd')]
assert ANG[('E5', 'c')] == C == ANG[('E6', 'c')] and len(G5) == 10 and len(G6) == 9
QT = 'pendapatan tambahan penumpang'; MK = M5[0]; BBM, KOMP = 'bahan bakar', 'komponen perawatan'
KI, RK = 'kredit investasi', 'rekening koran'
P3 = 'L3.OPS79.'

def fmt(x, d=2): return f"{float(F(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x); return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt(i): return T[min(i + 1, len(T) - 1)]                       # K-03
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07), kalender (K-05)
IINF, IUPAH, HK = {}, {}, {}
a = b = F(1)
for t in T:
    a *= 1 + isi('L1.1.INFLASI', t); b *= 1 + isi('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a, b
    HK[t] = DAYS[t] - isi('L1.1.HARI_LIBUR', t)
    assert teks('L1.1.STATUS', t) == 'BP'

# ================================================================== E5: kapasitas, terjual, pendapatan
E5 = {t: {} for t in T}
provisi = saw('L2.E5.SALDO_PROVISI', o='kondisi pengembalian armada')
pkomp = saw('L2.E5.SALDO_PIUT_KOMP', o='kompensasi layanan publik')
muka = {c: saw('L2.E5.SALDO_MUKA', c=c) for c in C}
dep = {c: saw('L2.E5.SALDO_DEPOSIT', c=c) for c in C}
pungut = {c: saw('L2.E5.SALDO_PUNGUT', c=c) for c in C}
for i, t in enumerate(T):
    e = E5[t]; D = DAYS[t]
    # K-20
    e['pasang'] = {x: isi(P3 + 'KAP_TEMPAT_TERPASANG', t, t=x) for x in TP}
    e['tutup'] = {x: isi(P3 + 'TEMPAT_TUTUP_PERAWATAN', t, t=x) for x in TP}
    e['sedia'] = {x: e['pasang'][x] - e['tutup'][x] for x in TP}
    e['hjual'] = {x: D - isi(P3 + 'HARI_TUTUP_PERAWATAN', t, t=x) for x in TP}
    e['kmh'] = {x: isi(P3 + 'KM_PER_TEMPAT_HARI', t, t=x) for x in TP}
    e['kap'] = {x: e['sedia'][x] * e['hjual'][x] * e['kmh'][x] for x in TP}
    e['luas'] = {x: e['sedia'][x] * isi('L2.E5.LUAS_UNIT', t, t=x) for x in TP}
    # K-21, K-22
    minta = {(x, c): isi(P3 + 'PERMINTAAN_KAPASITAS_KM', t, t=x, c=c) for x in TP for c in C}
    mt = {x: sum(minta[(x, c)] for c in C) for x in TP}
    e['minta'] = minta
    e['jual'] = {(x, c): minta[(x, c)] * min(F(1), e['kap'][x] / mt[x]) for x in TP for c in C}
    e['jual_t'] = {x: sum(e['jual'][(x, c)] for c in C) for x in TP}
    e['ph'] = sum(e['jual_t'].values())
    e['okup'] = e['ph'] / sum(e['kap'].values())
    # K-23
    e['jo'] = {x: e['jual_t'][x] * isi('L2.E5.JAM_ORANG_UNIT', t, t=x) for x in TP}
    e['ja'] = {x: e['jual_t'][x] * isi('L2.E5.JAM_ALAT_UNIT', t, t=x) for x in TP}
    # K-10, K-11, K-14
    e['yield'] = {(x, c): isi(P3 + 'YIELD_KELAS', t, t=x, c=c) for x in TP for c in C}
    e['kotor'] = {k_: e['jual'][k_] * e['yield'][k_] for k_ in e['jual']}
    e['potpct'] = {(x, c): isi(P3 + 'POTONGAN_KELAS_PCT', t, t=x, c=c) for x in TP for c in C}
    e['pot'] = {k_: e['kotor'][k_] * e['potpct'][k_] for k_ in e['kotor']}
    e['neto'] = {k_: e['kotor'][k_] - e['pot'][k_] for k_ in e['kotor']}
    e['kotor_c'] = {c: sum(e['kotor'][(x, c)] for x in TP) for c in C}
    e['pot_c'] = {c: sum(e['pot'][(x, c)] for x in TP) for c in C}
    e['angkut_c'] = {c: sum(e['neto'][(x, c)] for x in TP) for c in C}
    # K-13
    e['jualpct'] = {c: isi(P3 + 'KOMISI_PCT', t, c=c) + isi(P3 + 'BIAYA_BAYAR_PCT', t, c=c) for c in C}
    e['bjk'] = {c: e['kotor_c'][c] * e['jualpct'][c] for c in C}
    # K-15
    e['vol'] = {(q, c): sum(e['jual'][(x, c)] * isi(P3 + 'INTENSITAS_NONTARIF', t, q=q, t=x) for x in TP) for q in Q for c in C}
    e['tarifq'] = {(q, c): isi(P3 + 'TARIF_NONTARIF', t, q=q, c=c) for q in Q for c in C}
    e['nont'] = {k_: e['vol'][k_] * e['tarifq'][k_] for k_ in e['vol']}
    e['nont_c'] = {c: sum(e['nont'][(q, c)] for q in Q) for c in C}
    # K-16, K-17
    e['neto_c'] = {c: e['angkut_c'][c] + e['nont_c'][c] for c in C}
    e['klaimk'] = isi(P3 + 'UNIT_LAYANAN_PUBLIK', t) * isi(P3 + 'TARIF_KOMPENSASI', t)
    e['komp_c'] = {c: e['klaimk'] * isi(P3 + 'PORSI_KANAL_KOMPENSASI', t, c=c) for c in C}
    e['pend_c'] = {c: e['neto_c'][c] + e['komp_c'][c] for c in C}
    e['pend'] = sum(e['pend_c'].values())
    e['pkomp0'] = pkomp; e['komp_terima'] = isi(P3 + 'KOMPENSASI_DITERIMA', t)
    pkomp = pkomp + e['klaimk'] - e['komp_terima']; e['pkomp'] = pkomp
    # K-17a
    est = isi(P3 + 'ESTIMASI_KONDISI_KEMBALI', t) - isi(P3 + 'DEPOSIT_DIKLAIM_DIHARAPKAN', t)
    e['est'], e['jam'], e['jamsisa'] = est, isi(P3 + 'JAM_OPERASI_BULAN', t), isi(P3 + 'JAM_SAMPAI_KEMBALI', t)
    e['sisih'] = est * e['jam'] / e['jamsisa']
    e['prov0'] = provisi; e['akresi'] = provisi * isi(P3 + 'DISKONTO_KEMBALI', t) / 12
    e['kerja'] = isi(P3 + 'PEKERJAAN_KEMBALI_BAYAR', t)
    provisi = provisi + e['sisih'] + e['akresi'] - e['kerja']; e['prov'] = provisi
    # K-17b
    e['kpen'] = isi(P3 + 'KEJADIAN_KOMPENSASI_PENUMPANG', t) * isi(P3 + 'NILAI_KOMPENSASI_PENUMPANG', t)
    # K-18
    e['terima'] = {c: isi(P3 + 'PORSI_TIKET_DIMUKA', t, c=c) * (1 - isi(P3 + 'REFUND_PCT', t, c=c)) * e['kotor_c'][c] for c in C}
    e['diakui'] = {}
    for c in C:
        s = F(0)
        for j in range(i + 1):
            masa = isi(P3 + 'MASA_JUAL_KE_BERANGKAT', T[j], c=c)
            if i - j < masa: s += E5[T[j]]['terima'][c] / masa
        e['diakui'][c] = s
    e['muka0'] = dict(muka); muka = {c: muka[c] + e['terima'][c] - e['diakui'][c] for c in C}; e['muka'] = dict(muka)
    # K-19
    e['dpt'] = {c: isi('L2.E5.DEPOSIT_TERIMA', t, c=c) for c in C}; e['dpk'] = {c: isi('L2.E5.DEPOSIT_KEMBALI', t, c=c) for c in C}
    e['dpp'] = {c: isi('L2.E5.DEPOSIT_POTONG', t, c=c) for c in C}
    e['dep0'] = dict(dep); dep = {c: dep[c] + e['dpt'][c] - e['dpk'][c] - e['dpp'][c] for c in C}; e['dep'] = dict(dep)
    # K-19a
    e['ak'] = {c: e['angkut_c'][c] * isi('L2.E5.HARI_BELUM_TAGIH', t, c=c) / D for c in C}
    # K-19b
    e['pungut0'] = dict(pungut)
    pungut = {c: (e['kotor_c'][c] - e['pot_c'][c]) * isi(P3 + 'PUNGUTAN_PENUMPANG_PCT', t, c=c) for c in C}; e['pungut'] = dict(pungut)

# ================================================================== E6: perjalanan, unit, km
E6 = {t: {} for t in T}
unit = {v: saw('L2.E6.UNIT_AKHIR', v=v) for v in VK}
for i, t in enumerate(T):
    e = E6[t]
    e['trip'] = {(v, c): isi(P3 + 'JADWAL_PERJALANAN', t, v=v, c=c) for v in VK for c in C}
    e['trip_v'] = {v: sum(e['trip'][(v, c)] for c in C) for v in VK}; e['trip_tot'] = sum(e['trip_v'].values())
    # K-118
    e['unit'] = dict(unit)                                       # unit tersedia = akhir bulan lalu
    unit = {v: unit[v] + isi(P3 + 'UNIT_BARU', t, v=v) - isi('L2.E6.UNIT_LEPAS', t, v=v) for v in VK}; e['unit_akhir'] = dict(unit)
    e['hsiap'] = {v: HK[t] + isi(P3 + 'HARI_LIBUR_ARMADA', t, v=v) - isi(P3 + 'WAKTU_SIAP_ARMADA', t, v=v) for v in VK}
    e['uhs'] = {v: e['unit'][v] * e['hsiap'][v] for v in VK}
    e['awak'] = {v: e['unit'][v] * isi(P3 + 'AWAK_PER_UNIT', t, v=v) for v in VK}
    e['ohs'] = {v: e['awak'][v] * e['hsiap'][v] for v in VK}
    # K-119
    e['uhp'] = {v: e['trip_v'][v] / isi(P3 + 'PERJALANAN_PER_HARI_SIAP', t, v=v) for v in VK}
    e['util'] = sum(e['uhp'].values()) / sum(e['uhs'].values())
    # K-120
    e['kmm'] = {v: sum(e['trip'][(v, c)] * isi(P3 + 'JARAK_PERJALANAN', t, v=v, c=c) for c in C) for v in VK}
    e['km'] = {v: e['kmm'][v] / (1 - isi(P3 + 'POSISI_KOSONG_PCT', t, v=v)) for v in VK}
    # K-121
    std = {BBM: 'KONSUMSI_BAHAN_BAKAR', KOMP: 'KONSUMSI_KOMPONEN'}
    e['pakai'] = {(v, m): e['km'][v] * isi(P3 + std[m], t, v=v) * (1 + isi('L2.E6.SELISIH_PAKAI', t, m=m)) for v in VK for m in M6}
    e['pakai_m'] = {m: sum(e['pakai'][(v, m)] for v in VK) for m in M6}
    # K-124
    I = IINF[t]
    e['rute'] = {v: sum(e['trip'][(v, c)] * isi(P3 + 'JASA_PRASARANA_PERJALANAN', t, v=v, c=c) for c in C) * I for v in VK}
    e['uj'] = {v: sum(e['trip'][(v, c)] * isi(P3 + 'TUNJANGAN_AWAK_PERJALANAN', t, v=v, c=c) for c in C) * I for v in VK}
    e['kasbon'] = sum(e['uj'].values()) * isi('L2.E6.HARI_KASBON', t) / DAYS[t]
    # K-52
    e['premi'] = sum(e['trip'][(v, c)] * isi(P3 + 'PREMI_AWAK_PERJALANAN', t, v=v, c=c) for v in VK for c in C) * IUPAH[t]
    # K-126, K-127
    e['servis'] = {v: (e['km'][v] * isi(P3 + 'SERVIS_PER_KM', t, v=v) + e['unit'][v] * isi(P3 + 'SERVIS_BULANAN', t, v=v)) * I for v in VK}
    e['darurat'] = {v: isi('L2.E6.DARURAT', t, v=v) for v in VK}
    e['klaim'] = sum(e['darurat'][v] * isi('L2.E6.KLAIM_PULIH_PCT', t, v=v) for v in VK)
    # K-127 rev 11: klaim bulan itu (paling banyak sebesar klaimnya) + sisa klaim bulan lalu yang belum cair
    n_ = T.index(t); hk = isi('L2.E6.HARI_KLAIM', t); e['pk_ini'] = e['klaim'] * min(F(1), hk / DAYS[t])
    e['klaim0'] = E6[T[n_ - 1]]['klaim'] if n_ else F(0)
    e['pk_lalu'] = e['klaim0'] * min(F(1), max(F(0), hk - DAYS[t]) / DAYS[T[n_ - 1]]) if n_ else F(0)
    e['pklaim'] = e['pk_ini'] + e['pk_lalu']

# ================================================================== persediaan (K-24, K-26, K-27, K-121..K-123)
for t in T:
    E5[t]['pakai_mk'] = sum(E5[t]['vol'][(q, c)] * isi(P3 + 'PAKAI_MAKANAN_TAMBAHAN', t, q=q, m=MK) for q in Q for c in C)
BH = {t: {} for t in T}
def jalankan(nama, m, pakai, dio, harga, sq, sv):
    for i, t in enumerate(T):
        u, un = pakai(t), pakai(nxt(i))
        tgt = un * dio(t) / DAYS[t]
        beli = max(F(0), u + tgt - sq); h = harga(t); rp = beli * h
        avg = (sv + rp) / (sq + beli) if sq + beli else F(0)
        BH[t][nama] = dict(sq=sq, sv=sv, use=u, use_n=un, dio=dio(t), target=tgt, beli=beli, h=h, beli_rp=rp, avg=avg,
                           use_rp=u * avg, eq=sq + beli - u, ev=sv + rp - u * avg)
        sq, sv = sq + beli - u, sv + rp - u * avg
jalankan(MK, MK, lambda t: E5[t]['pakai_mk'], lambda t: isi(P3 + 'STOK_MAKANAN', t, m=MK), lambda t: isi(P3 + 'HARGA_MAKANAN', t, m=MK),
         saw('L2.E5.STOK_UNIT', m=MK), saw('L2.E5.SALDO_BAHAN', m=MK))
hrg6 = {BBM: lambda t: isi(P3 + 'HARGA_BAHAN_BAKAR_USD', t) * isi('L1.1.KURS', t), KOMP: lambda t: isi(P3 + 'HARGA_KOMPONEN', t)}
for m in M6:
    jalankan(m, m, lambda t, m=m: E6[t]['pakai_m'][m], lambda t, m=m: isi(P3 + 'STOK_INPUT_ARMADA', t, m=m), hrg6[m],
             saw('L2.E6.STOK_UNIT', m=m), saw('L2.E6.SALDO_BAHAN', m=m))
SEMUA_M = [MK] + M6

# ================================================================== docking dan kapal kelolaan (K-128, K-128a)
DK = {t: {} for t in T}; KP = {t: {} for t in T}
for v in VK:
    d0 = saw('L2.E6.DOCKING_SALDO', v=v); u0 = saw('L2.E6.ASET_UNIT_SALDO', v=v)
    sisa_d, sisa_u, sd, su = d0, u0, d0, u0
    uk = saw('L2.E6.UNIT_KELOLA', v=v); dasar = u0; bruto = potong = F(0)          # K-128a rev 10 (pelepasan; laten di masukan ini)
    su_d, su_u = isi(P3 + 'SISA_UMUR_DOCKING', v=v), isi('L2.E6.UNIT_SISA_UMUR', v=v)
    for i, t in enumerate(T):
        bayar = isi(P3 + 'PERAWATAN_BERAT_BAYAR', t, v=v)
        ab = sum(isi(P3 + 'PERAWATAN_BERAT_BAYAR', s, v=v) / isi(P3 + 'INTERVAL_PERAWATAN_BERAT', s, v=v) for j, s in enumerate(T[:i + 1])
                 if i - j < isi(P3 + 'INTERVAL_PERAWATAN_BERAT', s, v=v))
        al = min(sisa_d, d0 / su_d); sisa_d -= al
        DK[t][v] = dict(awal=sd, bayar=bayar, lama=al, baru=ab, amort=al + ab, akhir=sd + bayar - al - ab); sd = DK[t][v]['akhir']
        beli = isi(P3 + 'UNIT_BARU', t, v=v) * isi(P3 + 'HARGA_UNIT_BARU', t, v=v)
        pb = sum(isi(P3 + 'UNIT_BARU', s, v=v) * isi(P3 + 'HARGA_UNIT_BARU', s, v=v) / isi(P3 + 'UMUR_UNIT_BARU', s, v=v) for s in T[:i + 1] if isi(P3 + 'UNIT_BARU', s, v=v))
        lu = min(isi('L2.E6.UNIT_LEPAS_KELOLA', t, v=v), uk); porsi = lu / uk if uk else F(0); lnb = lu * su / uk if uk else F(0)
        lkas = lu * isi('L2.E6.HASIL_LEPAS_UNIT', t, v=v); uk += isi(P3 + 'UNIT_BARU', t, v=v) - lu
        dasar *= 1 - porsi; sisa_u *= 1 - porsi; ikut = porsi * bruto; bruto += beli - ikut
        if ikut: potong += ikut / isi(P3 + 'UMUR_UNIT_BARU', t, v=v)
        pl = min(sisa_u, dasar / su_u, su - lnb) if su_u else F(0); sisa_u -= pl
        pb = min(max(F(0), pb - potong), su - lnb + beli - pl)
        KP[t][v] = dict(awal=su, beli=beli, lama=pl, baru=pb, peny=pl + pb, lnb=lnb, lkas=lkas, laba=lkas - lnb, akhir=su + beli - pl - pb - lnb); su = KP[t][v]['akhir']

# ================================================================== aset register, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}; TUJ = {}
for a_ in A:
    TUJ[a_] = teks('L1.11.TUJUAN', a=a_)
    umur, sisa, tgl, siap = isi('L1.11.UMUR', a=a_), isi('L1.11.NILAI_SISA', a=a_), teks('L1.11.TGL', a=a_), teks('L1.11.BULAN_SIAP', a=a_)
    h, ak, adp = isi('L1.11.HARGA_AWAL', a=a_), isi('L1.11.AKUM_AWAL', a=a_), saw('L1.11.ADP', a=a_)
    assert h == saw('L1.11.HARGA', a=a_) and ak == saw('L1.11.AKUM', a=a_)
    for t in T:
        cx = isi('L1.11.CAPEX', t, a=a_); adp += cx; pindah = F(0)
        if siap == t: pindah = adp; h += adp; adp = F(0)
        mulai = tgl or siap; pn = F(0)
        if h > 0 and mulai and mi(mulai) <= mi(t) < mi(mulai) + umur: pn = (h - sisa) / umur
        ak += pn
        FA[t][a_] = dict(capex=cx, pindah=pindah, peny=pn, h=h, ak=ak, adp=adp, umur=umur, sisa=sisa)
l = LS_[0]; r_ = isi('L1.12.DISKONTO', l=l) / 12; masa = int(isi('L1.12.MASA_SEWA', l=l))
assert teks('L1.12.TUJUAN_SEWA', l=l) == 'PABRIK' and teks('L1.12.MULAI_SEWA', l=l) == '2026-07'
SW = {}; liab, rou = saw('L1.12.LIAB_SEWA', l=l), saw('L1.12.ROU', l=l)
for t in T:
    by = isi('L1.12.BAYAR_SEWA', t, l=l); pv = sum(by / (1 + r_) ** n for n in range(masa))       # anuitas di muka
    bg = liab * r_
    SW[t] = dict(liab0=liab, rou0=rou, bayar=by, pv=pv, bunga=bg, pokok=by - bg, peny=pv / masa, liab=liab + bg - by, rou=rou - pv / masa)
    liab, rou = SW[t]['liab'], SW[t]['rou']
PP = {}; pre0 = pre = saw('L1.12.PREPAID_SALDO'); MM = isi('L1.12.MASA_MANFAAT'); sisa_p = pre0
assert teks('L1.12.SISA_MASA_AWAL') is None
for i, t in enumerate(T):
    lama = min(sisa_p, pre0 / MM); sisa_p -= lama
    baru = sum(isi('L1.12.PREPAID_BAYAR', s) / MM for j, s in enumerate(T[:i + 1]) if i - j < MM)
    PP[t] = dict(awal=pre, bayar=isi('L1.12.PREPAID_BAYAR', t), lama=lama, baru=baru, amort=lama + baru)
    pre = pre + PP[t]['bayar'] - lama - baru; PP[t]['akhir'] = pre

# ================================================================== SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: saw('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: saw('L1.9.UTANG_BONUS', k=k) for k in K}
PROG = ['KES', 'JHT', 'JKK', 'JKM', 'JP']
for t in T:
    for k in K:
        hc = isi('L1.9.HC_DASAR', t, k=k)
        ds = (isi('L1.9.GAJI_POKOK', t, k=k) + isi('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t]
        gaji = hc * ds * (1 + isi('L1.9.LEMBUR_PCT', t, k=k)); premi = E6[t]['premi'] if k == 'LANGSUNG' else F(0)
        thr = hc * ds * isi('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * ds * isi('L1.9.FAKTOR_BONUS', t, k=k) / 12
        bp = {}
        for p in PROG:
            bt = teks('L1.9.BATAS_' + p, t); bp[p] = hc * (min(ds, F(bt)) if bt else ds) * isi('L1.9.TARIF_' + p, t)
        iur = sum(bp.values()); nm = int(t[-2:])
        ta, ba = thr_b[k], bon_b[k]
        tb = ta + thr if nm == isi('L1.9.BULAN_THR', t) else F(0); bb = ba + bon if nm == isi('L1.9.BULAN_BONUS', t) else F(0)
        thr_b[k] = ta + thr - tb; bon_b[k] = ba + bon - bb
        SD[t][k] = dict(hc=hc, dasar=ds, gaji=gaji, premi=premi, thr=thr, bon=bon, bp=bp, bpjs=iur, tot=gaji + premi + thr + bon + iur,
                        thr0=ta, thr_bayar=tb, thr_ak=thr_b[k], bon0=ba, bon_bayar=bb, bon_ak=bon_b[k],
                        ug=(gaji + premi) * isi('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t], ub=iur * isi('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t])
isi('L1.9.TARIF_JAM_HARIAN')

# ================================================================== pool dan beban pokok kedua engine
B5 = ['jo', 'jo', 'ja', 'ja', 'ph', 'ja', 'luas', 'luas', 'ph', 'ja']                       # basis K-29
B6 = ['ohs', 'ohs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'uhs', 'ohs']                         # basis K-129
def bagi_pool(G, dasar, varpct, fs, basis, gerak, obj):
    var = [dasar[n] * varpct[n] for n in range(len(G))]; tet = [dasar[n] - var[n] for n in range(len(G))]
    idle = sum(x * (1 - fs) for x in tet)
    share = lambda n, o: basis[n][o] / sum(basis[n].values())
    alok = {o: [(var[n] + tet[n] * fs) * share(n, o) for n in range(len(G))] for o in obj}
    grk = {o: sum(gv * share(n, o) for n, gv in gerak.items()) for o in obj}
    return dict(dasar=dasar, var=var, tet=tet, fs=fs, idle=idle, alok=alok, gerak=gerak, gerak_o=grk, ovh={o: sum(alok[o]) + grk[o] for o in obj})
CO5, CO6 = {}, {}
for t in T:
    I = IINF[t]; e = E5[t]; s6 = E6[t]; p5, p6 = isi(P3 + 'PORSI_BERSAMA_E5', t), isi(P3 + 'PORSI_BERSAMA_E6', t)
    peny_pab = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == 'PABRIK') + SW[t]['peny']
    # ---- E5
    en = {x: e['jual_t'][x] * sum(isi('L2.E5.ENERGI_UNIT', t, t=x, j=j) * isi('L2.E5.HARGA_ENERGI', t, j=j) for j in J) * I for x in TP}
    das = [SD[t]['TIDAK_LANGSUNG']['tot'] * p5, SD[t]['STAF_PABRIK']['tot'] * p5, peny_pab * p5] + \
          [isi('L2.E5.POOL_' + n + '_DASAR', t) * I for n in ('LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI')]
    jat = sum(e['ja'].values())
    grk = {3: isi('L2.E5.POOL_LISTRIK_TARIF', t) * jat * I, 4: isi('L2.E5.POOL_AIR_TARIF', t) * e['ph'] * I, 5: isi('L2.E5.POOL_PEML_ALAT_TARIF', t) * jat * I}
    bs = {'jo': e['jo'], 'ja': e['ja'], 'ph': e['jual_t'], 'luas': e['luas']}
    fs = min(F(1), e['okup'] / isi(P3 + 'UTIL_NORMAL', t))
    c5 = bagi_pool(G5, das, [isi('L2.E5.POOL_VAR_PCT', t, g=g) for g in G5], fs, [bs[n] for n in B5], grk, TP)
    c5['energi'] = en
    c5['upah'] = {x: SD[t]['LANGSUNG']['tot'] * p5 * e['jo'][x] / sum(e['jo'].values()) for x in TP}
    c5['hpp_t'] = {x: c5['upah'][x] + en[x] + c5['ovh'][x] for x in TP}
    c5['hpp_q'] = {q: (BH[t][MK]['use_rp'] if q == QT else F(0)) for q in Q}
    c5['hpp'] = sum(c5['hpp_t'].values()) + sum(c5['hpp_q'].values()) + c5['idle'] + e['sisih']
    c5['pool_akun'] = [das[n] + grk.get(n, 0) for n in range(10)]
    c5['tunai'] = sum(c5['pool_akun'][3:]) + sum(en.values())
    CO5[t] = c5
    # ---- E6
    das = [SD[t]['TIDAK_LANGSUNG']['tot'] * p6, SD[t]['STAF_PABRIK']['tot'] * p6, peny_pab * p6,
           sum(s6['unit'][v] * isi(P3 + 'ASURANSI_ARMADA', t, v=v) for v in VK) / 12 * I,
           isi(P3 + 'IZIN_KELAIKAN', t) * I, isi(P3 + 'HANGAR_BENGKEL', t) * I, isi(P3 + 'SISTEM_OPERASI', t) * I,
           isi('L2.E6.POOL_UTILITAS_DASAR', t) * I, isi('L2.E6.POOL_RT_DASAR', t) * I]
    uh = sum(s6['uhs'].values())
    grk = {5: isi('L2.E6.POOL_BENGKEL_TARIF', t) * uh * I, 7: isi('L2.E6.POOL_UTILITAS_TARIF', t) * uh * I}
    fs = min(F(1), s6['util'] / isi(P3 + 'KAP_NORMAL_ARMADA', t))
    c6 = bagi_pool(G6, das, [isi('L2.E6.POOL_VAR_PCT', t, g=g) for g in G6], fs, [s6[n] for n in B6], grk, VK)
    c6['upah'] = {v: SD[t]['LANGSUNG']['tot'] * p6 * s6['awak'][v] / sum(s6['awak'].values()) for v in VK}
    c6['bbm'] = {v: s6['pakai'][(v, BBM)] * BH[t][BBM]['avg'] for v in VK}
    c6['komp'] = {v: s6['pakai'][(v, KOMP)] * BH[t][KOMP]['avg'] for v in VK}
    c6['hpp_v'] = {v: c6['upah'][v] + c6['bbm'][v] + c6['komp'][v] + s6['servis'][v] + s6['darurat'][v] + s6['uj'][v] + s6['rute'][v]
                   + DK[t][v]['amort'] + KP[t][v]['peny'] + c6['ovh'][v] for v in VK}
    c6['hpp'] = sum(c6['hpp_v'].values()) + c6['idle']
    c6['pool_akun'] = [das[n] + grk.get(n, 0) for n in range(9)]
    c6['tunai'] = sum(c6['pool_akun'][3:]) + sum(sum(s6[n].values()) for n in ('servis', 'rute', 'darurat'))   # K-138 rev 10: tanpa tunjangan awak
    CO6[t] = c6
    c5['peny_pab'] = peny_pab; c5['bersama'] = sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + peny_pab

# ================================================================== lapis umum: beban, pajak, modal kerja, kas (F..N)
GA = {'SEWA_KANTOR': 'GA_SEWA_KANTOR', 'UTIL_KANTOR': 'GA_UTIL_KANTOR', 'KOMUNIKASI': 'GA_KOMUNIKASI', 'ATK': 'GA_ATK', 'PERJALANAN': 'GA_PERJALANAN',
      'PROFESIONAL': 'GA_PROFESIONAL', 'IZIN': 'GA_IZIN', 'ASURANSI': 'GA_ASURANSI', 'TI': 'GA_TI', 'PEML_KANTOR': 'GA_PEML_KANTOR',
      'REPRESENTASI': 'GA_REPRESENTASI', 'SUMBANGAN': 'GA_SUMBANGAN', 'BANK': 'GA_BANK', 'LAIN_UMUM': 'GA_LAIN_UMUM'}
TPPN, PMASUK, TPPH = isi('L1.13.TARIF_PPN'), isi('L1.13.PORSI_PPN_MASUKAN'), isi('L1.13.TARIF_PPH')
R = {}
O = dict(kas=saw('L1.15.KAS'), piut={c: saw('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: saw('L1.14.CKPN_SALDO', c=c) for c in C},
         pers=sum(BH[T[0]][m]['sv'] for m in SEMUA_M), ak=sum(saw('L2.E5.ASET_KONTRAK', c=c) for c in C), pkomp=E5[T[0]]['pkomp0'],
         kasbon=saw('L2.E6.KASBON_SALDO'), pklaim=saw('L2.E6.PIUTANG_KLAIM'), um=saw('L1.14.UM_PEMASOK'), prepaid=pre0,
         ub=saw('L1.14.UTANG_BAHAN'), ul=saw('L1.14.UTANG_LAIN'), akr=saw('L1.12.AKRUAL'), thr=sum(SD[T[0]][k]['thr0'] for k in K),
         bon=sum(SD[T[0]][k]['bon0'] for k in K), ug=sum(saw('L1.9.UTANG_GAJI', k=k) for k in K), ubp=sum(saw('L1.9.UTANG_BPJS', k=k) for k in K),
         imb=saw('L1.9.LIAB_IMBALAN'), pph=saw('L1.13.UTANG_PPH'), ppn=saw('L1.13.SALDO_PPN'), prov=saw('L1.12.PROVISI'),
         muka=sum(E5[T[0]]['muka0'].values()), dep=sum(E5[T[0]]['dep0'].values()), pungut=sum(E5[T[0]]['pungut0'].values()), provk=E5[T[0]]['prov0'],
         ki=saw('L1.12.PINJAMAN', f=KI), rk=saw('L1.12.PINJAMAN', f=RK), dta=saw('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=saw('L1.13.MODAL'),
         sl=saw('L1.13.SALDO_LABA'), oci=saw('L1.13.AKUM_OCI'))
assert teks('L1.12.JENIS', f=KI) == 'BERJANGKA' and teks('L1.12.JENIS', f=RK) == 'REVOLVER'
def mk_aset(x): return sum(x['piut'].values()) - sum(x['ckpn'].values()) + x['pers'] + x['ak'] + x['pkomp'] + x['kasbon'] + x['pklaim'] + x['um'] + x['prepaid']
LIAB_K = ['ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn', 'prov', 'muka', 'dep', 'pungut', 'provk']
def mk_liab(x): return sum(x[n] for n in LIAB_K)
O['mka'], O['mkl'] = mk_aset(O), mk_liab(O)
O['nilai_reg'] = sum(isi('L1.11.HARGA_AWAL', a=a_) - isi('L1.11.AKUM_AWAL', a=a_) for a_ in A)
O['kelola'] = sum(DK[T[0]][v]['awal'] + KP[T[0]][v]['awal'] for v in VK)
O['aset'] = O['kas'] + O['mka'] + O['nilai_reg'] + SW[T[0]]['rou0'] + O['kelola'] + O['dta']
O['liab'] = O['mkl'] + O['ki'] + O['rk'] + SW[T[0]]['liab0']; O['ek'] = O['modal'] + O['sl'] + O['oci']
O.update(lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
p = O
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; e = E5[t]; s6 = E6[t]; x = {}; R[t] = x; x['p'] = p
    x['pend'] = e['pend']; x['hpp'] = CO5[t]['hpp'] + CO6[t]['hpp']; x['lk_'] = x['pend'] - x['hpp']
    # piutang (K-90)
    x['pkena'] = {c: isi('L1.13.PORSI_KENA_PPN', t, c=c) for c in C}
    x['dasar_p'] = {c: e['neto_c'][c] - e['diakui'][c] for c in C}
    x['piut'] = {c: x['dasar_p'][c] * (1 + x['pkena'][c] * TPPN) * isi('L1.14.DSO', t, c=c) / D for c in C}
    x['ckpn'] = {c: x['piut'][c] * isi('L1.14.CKPN_PCT', t, c=c) for c in C}
    x['bck'] = sum(x['ckpn'].values()) - sum(p['ckpn'].values())
    # beban penjualan (K-44)
    x['promosi'] = isi('L1.8.PROMOSI_DASAR', t) * I; x['bjk'] = sum(e['bjk'].values())
    x['peny_j'] = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == 'JUAL'); x['peny_u'] = sum(FA[t][a_]['peny'] for a_ in A if TUJ[a_] == 'UMUM')
    x['bj'] = x['promosi'] + SD[t]['JUAL']['tot'] + x['peny_j'] + x['bck'] + x['bjk']
    # beban umum (K-45)
    x['ga'] = {g: sum(isi('L1.10.' + g + '_DASAR', t, d=d) for d in DEP) * I for g in GA}; x['ga_tot'] = sum(x['ga'].values())
    x['imbal'] = isi('L1.9.IMBALAN_KERJA', t); x['alok'] = isi('L1.18.BIAYA_BERSAMA', t) * isi('L1.18.PORSI_ENTITAS', t)
    x['bu'] = x['ga_tot'] + SD[t]['UMUM']['tot'] + x['peny_u'] + x['imbal'] + PP[t]['amort'] + x['alok']
    # lain-lain, laba usaha, keuangan (K-100)
    x['ll'] = isi('L1.15.LAIN_LAIN', t); x['pbeban'] = isi('L1.12.PROVISI_BEBAN', t); x['ppakai'] = isi('L1.12.PROVISI_PAKAI', t)
    x['dpotong'] = sum(e['dpp'].values())
    x['laba_k'], x['lepas_kas'] = sum(KP[t][v]['laba'] for v in VK), sum(KP[t][v]['lkas'] for v in VK)
    x['lain'] = x['ll'] - x['pbeban'] + x['dpotong'] - e['kpen'] + s6['klaim'] + x['laba_k']
    x['ebit'] = x['lk_'] - x['bj'] - x['bu'] + x['lain']
    x['peny_reg'] = sum(FA[t][a_]['peny'] for a_ in A); x['amdok'] = sum(DK[t][v]['amort'] for v in VK); x['penyk'] = sum(KP[t][v]['peny'] for v in VK)
    x['peny'] = x['peny_reg'] + SW[t]['peny'] + x['amdok'] + x['penyk']; x['ebitda'] = x['ebit'] + x['peny']
    x['b_ki'] = p['ki'] * isi('L1.12.BUNGA_PCT', t, f=KI) / 12; x['b_rk'] = p['rk'] * isi('L1.12.BUNGA_PCT', t, f=RK) / 12
    x['pb'] = isi('L1.15.PDPT_BUNGA', t); x['keu'] = x['b_ki'] + x['b_rk'] + SW[t]['bunga'] + e['akresi'] - x['pb']
    x['lsp'] = x['ebit'] - x['keu']
    # PPh (K-83..K-87)
    x['lsp_ytd'] = p['lsp_ytd'] + x['lsp']; x['kor_ytd'] = p['kor_ytd'] + isi('L1.13.KOREKSI', t)
    x['pph_ytd'] = max(F(0), x['lsp_ytd'] + x['kor_ytd']) * TPPH; x['pphk'] = x['pph_ytd'] - p['pph_ytd']
    x['dta'] = isi('L1.13.PAJAK_TANGGUHAN_SALDO', t); x['btang'] = p['dta'] - x['dta']
    x['lb'] = x['lsp'] - x['pphk'] - x['btang']; x['ukur'] = isi('L1.9.UKUR_ULANG', t); x['ocib'] = -x['ukur']
    x['pph25'], x['pph29'] = isi('L1.13.PPH25', t), isi('L1.13.BAYAR_PPH29', t); x['pph'] = p['pph'] + x['pphk'] - x['pph25'] - x['pph29']
    # PPN (K-80..K-82)
    x['dasar_k'] = {c: (x['dasar_p'][c] + e['terima'][c]) * x['pkena'][c] for c in C}; x['ppn_k'] = sum(x['dasar_k'].values()) * TPPN
    x['beli'] = sum(BH[t][m]['beli_rp'] for m in SEMUA_M); x['otun'] = CO5[t]['tunai'] + CO6[t]['tunai']
    x['dnb'] = x['ga_tot'] + x['otun'] + x['promosi'] + x['bjk']
    x['capex'] = sum(FA[t][a_]['capex'] for a_ in A); x['dokb'] = sum(DK[t][v]['bayar'] for v in VK); x['kapalb'] = sum(KP[t][v]['beli'] for v in VK)
    x['dasar_m'] = x['beli'] + x['dnb'] + x['capex'] + x['dokb'] + x['kapalb'] + e['kerja']; x['ppn_m'] = x['dasar_m'] * TPPN * PMASUK
    x['setor'] = max(F(0), p['ppn']); x['ppn'] = p['ppn'] + x['ppn_k'] - x['ppn_m'] - x['setor']
    # modal kerja (K-90..K-96)
    br = 1 + TPPN * PMASUK
    x['ub'] = x['beli'] * br * isi('L1.14.DPO_BAHAN', t) / D; x['ul'] = x['dnb'] * br * isi('L1.14.DPO_LAIN', t) / D
    x['akr'] = (x['ga_tot'] + x['otun']) * isi('L1.12.HARI_AKRUAL', t) / D
    x['pesangon'] = isi('L1.9.BAYAR_PESANGON', t); x['imb'] = p['imb'] + x['imbal'] - x['pesangon'] + x['ukur']
    x['prov'] = p['prov'] + x['pbeban'] - x['ppakai']
    for n, m_ in (('thr', 'thr_ak'), ('bon', 'bon_ak'), ('ug', 'ug'), ('ubp', 'ub')): x[n] = sum(SD[t][k][m_] for k in K)
    x['muka'], x['dep'], x['pungut'], x['provk'] = sum(e['muka'].values()), sum(e['dep'].values()), sum(e['pungut'].values()), e['prov']
    x['pers5'] = BH[t][MK]['ev']; x['pers6'] = sum(BH[t][m]['ev'] for m in M6); x['pers'] = x['pers5'] + x['pers6']
    x['ak'], x['pkomp'], x['kasbon'], x['pklaim'], x['um'], x['prepaid'] = sum(e['ak'].values()), e['pkomp'], s6['kasbon'], s6['pklaim'], isi('L1.14.UM_PEMASOK', t), PP[t]['akhir']
    x['mka'], x['mkl'] = mk_aset(x), mk_liab(x)
    # arus kas (K-103), revolver (K-71)
    x['op'] = x['lb'] + x['peny'] + x['btang'] - x['laba_k'] - (x['mka'] - p['mka']) + (x['mkl'] - p['mkl']) - x['ukur']
    x['inv'] = x['lepas_kas'] - x['capex'] - x['dokb'] - x['kapalb']
    x['cair'], x['angs'], x['div'] = isi('L1.12.CAIR', t, f=KI), isi('L1.12.ANGSURAN', t, f=KI), isi('L1.13.DIVIDEN', t)
    x['fin0'] = x['cair'] - x['angs'] - SW[t]['pokok'] - x['div']
    x['kas_pre'] = p['kas'] + x['op'] + x['inv'] + x['fin0']; km = isi('L1.12.KAS_MIN', t); plf = isi('L1.12.PLAFON', t, f=RK)
    x['rv'] = min(km - x['kas_pre'], plf - p['rk']) if x['kas_pre'] < km else -min(x['kas_pre'] - km, p['rk'])
    x['fin'] = x['fin0'] + x['rv']; x['net'] = x['op'] + x['inv'] + x['fin']; x['kas'] = p['kas'] + x['net']
    x['ki'] = p['ki'] + x['cair'] - x['angs']; x['rk'] = p['rk'] + x['rv']
    # neraca (K-102)
    x['sl'] = p['sl'] + x['lb'] - x['div']; x['oci'] = p['oci'] + x['ocib']; x['modal'] = p['modal']
    x['fa_h'], x['fa_ak'], x['adp'] = (sum(FA[t][a_][n] for a_ in A) for n in ('h', 'ak', 'adp'))
    x['dok'], x['kapal'] = sum(DK[t][v]['akhir'] for v in VK), sum(KP[t][v]['akhir'] for v in VK)
    x['rou'], x['ls'] = SW[t]['rou'], SW[t]['liab']
    x['aset'] = x['kas'] + x['mka'] + x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'] + x['dok'] + x['kapal'] + x['dta']
    x['liab'] = x['mkl'] + x['ki'] + x['rk'] + x['ls']; x['ek'] = x['modal'] + x['sl'] + x['oci']
    # memo rincian (O.1)
    x['lk_trip'] = x['lk_'] / s6['trip_tot']
    x['rawat_trip'] = (sum(s6['servis'].values()) + sum(CO6[t]['komp'].values()) + x['amdok']) / s6['trip_tot']
    # kas metode langsung (pemeriksaan silang)
    dl = lambda n: x[n] - p[n]
    sdm = sum(SD[t][k]['gaji'] + SD[t][k]['premi'] + SD[t][k]['bpjs'] + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K) - dl('ug') - dl('ubp')
    masuk = (sum((x['dasar_p'][c] + e['terima'][c]) * (1 + x['pkena'][c] * TPPN) for c in C) - (sum(x['piut'].values()) - sum(p['piut'].values())) - dl('ak')
             + e['komp_terima'] + sum(e['dpt'].values()) - sum(e['dpk'].values()) + dl('pungut') + s6['klaim'] - dl('pklaim') + x['ll'] + x['pb'] + x['lepas_kas'] + x['cair'] + x['rv'])
    keluar = ((x['beli'] + x['dnb']) * br - dl('ub') - dl('ul') - dl('akr') + sum(s6['uj'].values()) + dl('kasbon') + (x['capex'] + x['dokb'] + x['kapalb'] + e['kerja']) * br + dl('um') + sdm
              + x['alok'] + x['pesangon'] + x['ppakai'] + PP[t]['bayar'] + SW[t]['bayar'] + x['b_ki'] + x['b_rk'] + x['angs'] + e['kpen'] + x['setor'] + x['pph25'] + x['pph29'] + x['div'])
    x['kas_l'] = p['kas'] + masuk - keluar
    p = x

# ------------------------------------------------------------------ akun TB (O.2): debit positif, kredit negatif
# K-17c rev 11: utang kontraktor konsesi; laten, isiannya kosong. Konstruksi yang diisi butuh hitungan konsesi penuh, jadi skrip berhenti.
UK, uk = {}, {o_: saw('L2.E5.UTANG_KONTRAKTOR', o=o_) for o_ in KO}
def utang_kontraktor(lalu, biaya, hari, kal):
    tagihan = biaya * (1 + TPPN * PMASUK); return min(tagihan * hari / kal, lalu + tagihan)
for t in T:
    for o_ in KO:
        by = isi('L2.E5.BIAYA_KONSTRUKSI', t, o=o_); assert by == 0 and uk[o_] == 0
        uk[o_] = utang_kontraktor(uk[o_], by, isi('L2.E5.HARI_BAYAR_KONTRAKTOR', t), DAYS[t])
    UK[t] = sum(uk.values())
AK = {}; cum = {}
def ac(n, v): cum[n] = cum.get(n, F(0)) + v
NOL = ('KLAIM KAPITALISASI_BUNGA K5_ASET_SEWA_GL K5_INSENTIF_TANGGUH K5_PROP_INV K17_BEBAN_KONSTRUKSI K17_PDPT_KONSTRUKSI K17_HAK_KONSESI K17_BEBAN_AMORT_HAK K17_PIUT_KONSESI '
       'K17_PDPT_BUNGA_EFEKTIF K17_BEBAN_BAGI_HASIL K17_UTANG_PEMBERI K17_LIAB_KONSESI K17_BEBAN_AKRESI_LIAB K17_BEBAN_LAYANAN_BAYAR '
       'K17_ASET_KONTEN K17_BEBAN_AMORT_KONTEN K17_BEBAN_TURUN_KONTEN ARM_PDPT_DASAR ARM_PDPT_TAMBAHAN ARM_PDPT_LEWAT ARM_TANGANI ARM_SEWA_VENDOR ARM_INPUT_LAIN '
       'VARIANS KIRIM KOMISI LISTING SELISIH_KURS DERIVATIF DERIVATIF_LR PPH_FINAL UTANG_PPH_FINAL PIUTANG_TALANGAN KAS_DIBATASI_LAIN').split()
AK_LR, AK_NR = {}, {}
for t in T:
    e, s6, c5, c6, x = E5[t], E6[t], CO5[t], CO6[t], R[t]
    ac('PENJUALAN', -sum(e['kotor'].values())); ac('POTONGAN', sum(e['pot'].values())); ac('K5_PDPT_LAYANAN', -sum(e['nont'].values()))
    ac('K17_PDPT_KOMPENSASI', -e['klaimk']); ac('K17_BEBAN_PEML_PERIODIK', e['sisih']); ac('K17_BEBAN_AKRESI_PROVISI', e['akresi']); ac('K17_BEBAN_DENDA', e['kpen'])
    ac('HPP', sum(c5['hpp_q'].values())); ac('ENERGI', sum(c5['energi'].values()))
    for n, nm in enumerate(['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI']): ac('K5_OPS_' + nm, c5['pool_akun'][3 + n])
    ac('JUAL_KHUSUS', x['bjk']); ac('ARM_BBM', sum(c6['bbm'].values())); ac('ARM_BAHAN_AWAT', sum(c6['komp'].values()))
    ac('ARM_SERVIS', sum(s6['servis'].values())); ac('ARM_DARURAT', sum(s6['darurat'].values())); ac('ARM_UJ', sum(s6['uj'].values())); ac('ARM_RUTE', sum(s6['rute'].values()))
    ac('ARM_AMORT_DOCKING', x['amdok']); ac('ARM_PENY_UNIT', x['penyk']); ac('ARM_PDPT_KLAIM', -s6['klaim']); ac('LABA_JUAL_ASET', -x['laba_k'])
    for n, nm in enumerate(['ASURANSI', 'IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT']): ac('OVH_ARM_' + nm, c6['pool_akun'][3 + n])
    ac('IDLE', c5['idle'] + c6['idle'])
    ac('GAJI_POKOK', sum(SD[t][k]['gaji'] for k in K)); ac('UPAH_HARIAN', s6['premi']); ac('THR', sum(SD[t][k]['thr'] for k in K)); ac('BONUS', sum(SD[t][k]['bon'] for k in K))
    for pg in PROG: ac('BPJS_' + pg, sum(SD[t][k]['bp'][pg] for k in K))
    ac('IMBALAN', x['imbal']); ac('PROMOSI', x['promosi']); ac('CKPN_BEBAN', x['bck'])
    for g, nm in GA.items(): ac(nm, x['ga'][g])
    ac('JASA_MANAJEMEN', x['alok']); ac('AMORT_PREPAID', PP[t]['amort']); ac('PENY', x['peny_reg']); ac('PENY_ROU', SW[t]['peny'])
    ac('BUNGA_BANK', x['b_ki'] + x['b_rk']); ac('BUNGA_SEWA', SW[t]['bunga']); ac('PDPT_BUNGA', -x['pb']); ac('LAIN_LAIN', -(x['ll'] + x['dpotong']))
    ac('PROVISI_BEBAN', x['pbeban']); ac('PAJAK_KINI', x['pphk']); ac('PAJAK_TANGGUHAN', x['btang'])
    AK_LR[t] = dict(cum)
    pm = sum(R[s]['ppn_m'] for s in T[:T.index(t) + 1]); p25 = sum(R[s]['pph25'] for s in T[:T.index(t) + 1])
    AK_NR[t] = {'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['um'], 'PREPAID': x['prepaid'], 'PPH25': p25,
                'PPN_MASUK': pm, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'PERS_BAHAN': x['pers5'], 'K5_ASET_KONTRAK': x['ak'],
                'K17_PIUT_KOMPENSASI': x['pkomp'], 'ARM_PERS_OPS': x['pers6'], 'ARM_UM_OPS': x['kasbon'], 'ARM_PIUTANG_KLAIM': x['pklaim'], 'ARM_ASET_UNIT': x['kapal'],
                'ARM_DOCKING': x['dok'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['muka'], 'K5_JAMINAN': -x['dep'],
                'K5_UTANG_PUNGUT': -x['pungut'], 'K17_PROVISI_PEML': -x['provk'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'],
                'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['pph'] + p25), 'UTANG_PPN': -(x['ppn'] + pm), 'PROVISI': -x['prov'],
                'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['ls'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl'], 'K17_UTANG_KONTRAKTOR': -UK[t]}
    AK[t] = {**AK_NR[t], **AK_LR[t], **{n: F(0) for n in NOL}}

# ------------------------------------------------------------------ pemeriksaan sendiri
MEMO = {P3 + n for n in ('JARAK_RATA_PENUMPANG PORSI_UM_PEMBELIAN PORSI_DEPOSIT_SEWA PORSI_DEPOSIT_PERAWATAN POIN_DIBERIKAN POIN_DITUKAR POIN_KEDALUWARSA NILAI_WAJAR_POIN '
        'PORSI_DITERIMA_DARI_PENGANGKUT PORSI_DIANGKUT_UNTUK_PENGANGKUT MUATAN_PER_PERJALANAN KAP_TEMPAT_ARMADA KELOMPOK_INPUT_ARMADA').split()} | {'L2.E5.JAM_ORANG_HARI', 'L2.E6.PORSI_ENERGI'}
def periksa():
    out = [('awal', 'aset - liab - ekuitas', O['aset'] - O['liab'] - O['ek']), ('awal', 'jumlah tb_awal', sum(TB0.values()))]
    lbk = F(0)
    for i, t in enumerate(T):
        x, e, s6, c5, c6 = R[t], E5[t], E6[t], CO5[t], CO6[t]; p = x['p']; o = lambda n, v: out.append((t, n, v))
        o('aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']); o('kas - kas metode langsung', x['kas'] - x['kas_l'])
        o('kas awal + arus bersih - kas akhir', p['kas'] + x['op'] + x['inv'] + x['fin'] - x['kas'])
        for m in SEMUA_M:
            h = BH[t][m]; o('mutasi Rp ' + m, h['sv'] + h['beli_rp'] - h['use_rp'] - h['ev']); o('stok akhir = target ' + m, h['eq'] - h['target'])
        for v in VK:
            o('mutasi docking ' + v, DK[t][v]['awal'] + DK[t][v]['bayar'] - DK[t][v]['amort'] - DK[t][v]['akhir'])
            o('mutasi kapal ' + v, KP[t][v]['awal'] + KP[t][v]['beli'] - KP[t][v]['peny'] - KP[t][v]['lnb'] - KP[t][v]['akhir'])
        for c in C:
            o('mutasi tiket di muka ' + c, e['muka0'][c] + e['terima'][c] - e['diakui'][c] - e['muka'][c])
            o('mutasi jaminan ' + c, e['dep0'][c] + e['dpt'][c] - e['dpk'][c] - e['dpp'][c] - e['dep'][c])
        o('mutasi provisi kapal', e['prov0'] + e['sisih'] + e['akresi'] - e['kerja'] - e['prov']); o('mutasi piutang kompensasi', e['pkomp0'] + e['klaimk'] - e['komp_terima'] - e['pkomp'])
        o('E5 pool = alokasi + menganggur', sum(c5['pool_akun']) - sum(c5['ovh'].values()) - c5['idle'])
        o('E6 pool = alokasi + menganggur', sum(c6['pool_akun']) - sum(c6['ovh'].values()) - c6['idle'])
        o('biaya bersama habis terbagi', c5['bersama'] - sum(c5['upah'].values()) - sum(c6['upah'].values()) - sum(c5['dasar'][:3]) - sum(c6['dasar'][:3]))
        o('bahan E6 habis ke kelas', sum(c6['bbm'].values()) + sum(c6['komp'].values()) - sum(BH[t][m]['use_rp'] for m in M6))
        o('K-151 kapasitas-km E5 = perjalanan x muatan x jarak (terjual)', e['ph'] - sum(s6['trip'][(v, c)] * F(ISI.get((P3 + 'MUATAN_PER_PERJALANAN', frozenset((f'v={v}', f'c={c}')), t), 0)) * isi(P3 + 'JARAK_PERJALANAN', t, v=v, c=c) for v in VK for c in C))
        o('TB neraca = 0', sum(AK_NR[t].values()))
        lbk += x['lb']; o('akun HPP bulan itu = pemakaian makanan', sum(c5['hpp_q'].values()) - BH[t][MK]['use_rp'])
        o('TB laba rugi (tanpa IDLE) = -laba kumulatif', sum(v for n, v in AK_LR[t].items() if n != 'IDLE') + lbk)
        assert all(e['jual'][k_] == e['minta'][k_] for k_ in e['jual'])
    return out
tak = {k_[0] for k_ in ISI} - TERPAKAI - MEMO; assert not tak, ('isian belum dipakai', tak)
tak = {k_[0] for k_, v in SAW.items() if v} - TERPAKAI_SA; assert not tak, ('saldo awal belum dipakai', tak)
assert O['ek'] == O['aset'] - O['liab']

if __name__ == '__main__':
    for t in T:
        x, e, s6, c5, c6 = R[t], E5[t], E6[t], CO5[t], CO6[t]
        print('==', t, 'okup', round(float(e['okup']), 4), 'fs5', round(float(c5['fs']), 4), 'util', round(float(s6['util']), 4), 'fs6', round(float(c6['fs']), 4))
        for n, v in [('pend', x['pend']), ('hpp5', c5['hpp']), ('hpp6', c6['hpp']), ('idle5', c5['idle']), ('idle6', c6['idle']), ('tunai5', c5['tunai']), ('tunai6', c6['tunai']), ('bersama', c5['bersama']),
                     ('bjk', x['bjk']), ('bj', x['bj']), ('bu', x['bu']), ('lain', x['lain']), ('peny', x['peny']), ('keu', x['keu']), ('lsp', x['lsp']), ('pph_ytd', x['pph_ytd']), ('lb', x['lb']), ('ppn_k', x['ppn_k']), ('setor', x['setor']),
                     ('ppn', x['ppn']), ('pph', x['pph']), ('op', x['op']), ('inv', x['inv']), ('fin', x['fin']), ('kas_pre', x['kas_pre']), ('rv', x['rv']), ('kas', x['kas']), ('aset', x['aset']), ('liab', x['liab']), ('ek', x['ek']),
                     ('pv sewa', SW[t]['pv']), ('peny sewa', SW[t]['peny']), ('makan kum', sum(BH[s][MK]['use_rp'] for s in T[:T.index(t) + 1])), ('idle akun', AK[t]['IDLE'])]:
            print(f'  {n:10s} {rnd(v):>20,}')
    P_ = periksa(); print('periksa', len(P_), 'butir; tidak nol:', [(a, b, float(v)) for a, b, v in P_ if v != 0])
