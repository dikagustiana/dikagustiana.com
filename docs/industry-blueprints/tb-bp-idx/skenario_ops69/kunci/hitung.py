# Hitung tangan KUNCI OPS-69 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-69 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau keluaran mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_ops40/hitung.py setelah membaca ulang K-01..K-09 dan K-40..K-104 OPS-69
# (butir bertanda †); bagian B-E (E5 stasiun, E10 platform, aliran antar-engine) ditulis baru dari KEBIJAKAN OPS-69.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-69'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

# ------------------------------------------------------------------ baca masukan (apa adanya)
def _rd(f): return list(csv.DictReader(open(MAS + '/' + f, encoding='utf-8')))
DAYS = {r['periode']: int(r['hari_kalender']) for r in _rd('periode.csv')}
STATUS = {r['periode']: r['status'] for r in _rd('periode.csv')}
_IS = {}
for r in _rd('isian.csv'):
    _IS[(r['id'], r['indeks'], r['periode'])] = r['nilai']
def _key(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def raw(id_, per=None, **kw):
    """Nilai isian (teks) atau None bila kosong. Bulan khusus mengalahkan '*'."""
    k = _key(**kw)
    if per is not None and (id_, k, per) in _IS: return _IS[(id_, k, per)]
    return _IS.get((id_, k, '*'))
def g(id_, per=None, **kw):
    v = raw(id_, per, **kw)
    return F(0) if v is None or v == '' else F(v)
def isi(id_, per=None, **kw):
    v = raw(id_, per, **kw); return v is not None and v != ''
SA = {}
for r in _rd('saldo_awal.csv'): SA[(r['id'], r['indeks'])] = F(r['nilai'])
def s0(id_, **kw): return SA.get((id_, _key(**kw)), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in _rd('tb_awal.csv')}
ANG = _rd('anggota.csv')
def ang(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]

C = ang('c', 'L1')                         # empat kanal (K-240)
AG, ML, TVC, STC = C
TP = ang('t', 'E5'); DT, PK = TP           # tipe unit E5
JE = ang('j', 'E5')                        # jenis energi
OE = ang('o', 'E5'); HAK, ROY, BGH = OE    # perjanjian E5
WJ = ang('w', 'E5'); JPS, JLP = WJ         # judul konten
G5 = ang('g', 'E5')                        # sepuluh pool E5 berurutan
PL = ang('o', 'E10'); TVP, STP = PL        # paket E10
JJ = ang('t', 'E10')                       # jenjang
VV = ang('v', 'E10'); DEV = VV[0]          # perangkat
SG = ang('w', 'E10')                       # segmen
YB = ang('y', 'E10')                       # jenis biaya
G10 = ang('g', 'E10')                      # delapan pool E10 berurutan
K = ang('k', 'L1')
A = ang('a', 'L1')
SEWA = ang('l', 'L1')[0]
FAS = ang('f', 'L1'); KI, RK = FAS
DEPT = ang('d', 'L1')[0]
TUJUAN = {r['anggota']: r['atribut'].split('=')[1] for r in ANG if r['dimensi'] == 'a'}

# ------------------------------------------------------------------ util
def ti(t): return T.index(t)
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt_t(i): return T[i + 1] if i < len(T) - 1 else T[i]          # K-03
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def fmt(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def dv(a, b): return F(0) if b == 0 else a / b                         # pembagi dijaga (hanya dipakai bila kebijakan menjaga)

# ------------------------------------------------------------------ indeks (K-07), skenario (K-08)
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + g('L1.1.INFLASI', t); b_ *= 1 + g('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SKV = {t: g('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: g('L1.17.SKEN_HARGA', t) for t in T}
SKB = {t: g('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: g('L1.17.SKEN_ENERGI', t) for t in T}
SKU = {t: g('L1.17.SKEN_UPAH', t) for t in T}
TPPN = g('L1.13.TARIF_PPN'); PMASUK = g('L1.13.PORSI_PPN_MASUKAN'); TPPH = g('L1.13.TARIF_PPH')
PKENA = {c: g('L1.13.PORSI_KENA_PPN', c=c) for c in C}
INT5 = {c: g('L2.E5.PORSI_INTERNAL', c=c) for c in C}
INT10 = {c: g('L2.E10.PORSI_INTERNAL', c=c) for c in C}
PB5 = g('L3.OPS69.PORSI_BERSAMA_E5'); PB10 = g('L3.OPS69.PORSI_BERSAMA_E10')     # K-241

# ================================================================== E5: kapasitas, permintaan, pendapatan (K-10..K-23a)
V5 = {}
for i, t in enumerate(T):
    D = DAYS[t]
    fisik = {DT: g('L3.OPS69.DETIK_IKLAN_TERSEDIA', t), PK: g('L3.OPS69.PAKET_LISENSI_TERSEDIA', t)}
    tutup = {tp: g('L3.OPS69.UNIT_TUTUP_E5', t, t=tp) for tp in TP}
    sedia = {tp: fisik[tp] - tutup[tp] for tp in TP}
    hjual = {tp: D - g('L3.OPS69.HARI_TUTUP_E5', t, t=tp) for tp in TP}
    putar = {DT: g('L3.OPS69.PUTARAN_IKLAN', t), PK: dv(F(1), hjual[PK])}      # K-20: paket = 1 / hari jual
    kap = {tp: sedia[tp] * hjual[tp] * putar[tp] for tp in TP}
    luas = {tp: sedia[tp] * g('L3.OPS69.LUAS_UNIT_E5', t, t=tp) for tp in TP}
    minta0 = {(DT, AG): g('L3.OPS69.DETIK_DIPESAN', t), (PK, ML): g('L3.OPS69.PAKET_DIPESAN', t)}
    minta = {(tp, c): minta0.get((tp, c), F(0)) * (1 + SKV[t]) for tp in TP for c in C}
    minta_t = {tp: sum(minta[(tp, c)] for c in C) for tp in TP}
    jual = {k_: (minta[k_] if minta_t[k_[0]] <= kap[k_[0]] else minta[k_] * kap[k_[0]] / minta_t[k_[0]]) for k_ in minta}
    jual_t = {tp: sum(jual[(tp, c)] for c in C) for tp in TP}
    jual_c = {c: sum(jual[(tp, c)] for tp in TP) for c in C}
    okup = sum(jual_t.values()) / sum(kap.values())
    mint = {(tp, c): g('L3.OPS69.MIN_TAGIH_E5', t, t=tp, c=c) for tp in TP for c in C}
    tagih = {k_: max(jual[k_], mint[k_]) for k_ in jual}
    tarif0 = {(DT, AG): g('L3.OPS69.TARIF_DETIK', t), (PK, ML): g('L3.OPS69.TARIF_PAKET', t)}
    rev = {}
    for tp in TP:
        for c in C:
            tar = tarif0.get((tp, c), F(0)) * (1 + SKH[t])
            kot = tagih[(tp, c)] * tar
            pot = kot * g('L3.OPS69.DISKON_PCT_E5', t, t=tp, c=c)
            kl = (kot - pot) * g('L3.OPS69.KLAIM_PCT_E5', t, t=tp, c=c)
            rev[(tp, c)] = dict(tar=tar, kot=kot, pot=pot, kl=kl, neto=kot - pot - kl)
    neto_c = {c: sum(rev[(tp, c)]['neto'] for tp in TP) for c in C}          # K-16 (layanan dan insentif nol)
    jo = {tp: jual_t[tp] * g('L2.E5.JAM_ORANG_UNIT', t, t=tp) for tp in TP}  # K-23a
    ja = {tp: jual_t[tp] * g('L2.E5.JAM_ALAT_UNIT', t, t=tp) for tp in TP}
    fs = min(F(1), okup / g('L3.OPS69.OKUPANSI_NORMAL_E5', t))              # K-31
    V5[t] = dict(fisik=fisik, sedia=sedia, hjual=hjual, putar=putar, kap=kap, luas=luas, minta=minta, minta_t=minta_t,
                 jual=jual, jual_t=jual_t, jual_c=jual_c, okup=okup, mint=mint, tagih=tagih, rev=rev, neto_c=neto_c,
                 jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()), ph_tot=sum(jual_t.values()), fs=fs,
                 pend=sum(neto_c.values()))

# K-18 pembayaran di muka, K-19 uang jaminan, K-19a aset kontrak
MK5 = {}
muka = {c: s0('L2.E5.SALDO_MUKA', c=c) for c in C}
dep = {c: s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C}
ak5 = {c: s0('L2.E5.ASET_KONTRAK', c=c) for c in C}
for i, t in enumerate(T):
    D = DAYS[t]
    terima = {c: g('L3.OPS69.TERIMA_MUKA_E5', t, c=c) for c in C}
    diakui = {c: F(0) for c in C}
    for c in C:
        for tj in T[:i + 1]:
            v = g('L3.OPS69.TERIMA_MUKA_E5', tj, c=c)
            if v:
                n = g('L3.OPS69.MASA_MUKA_E5', tj, c=c)          # masa yang berlaku pada bulan penerimaan (wajib > 0)
                if mi(tj) <= mi(t) < mi(tj) + n: diakui[c] += v / n
    muka1 = {c: muka[c] + terima[c] - diakui[c] for c in C}
    dpt = {c: g('L3.OPS69.DEPOSIT_TERIMA_E5', t, c=c) for c in C}
    dpk = {c: g('L3.OPS69.DEPOSIT_KEMBALI_E5', t, c=c) for c in C}
    dpp = {c: g('L3.OPS69.DEPOSIT_POTONG_E5', t, c=c) for c in C}
    dep1 = {c: dep[c] + dpt[c] - dpk[c] - dpp[c] for c in C}
    ak1 = {c: V5[t]['neto_c'][c] * g('L3.OPS69.HARI_BELUM_TAGIH_E5', t, c=c) / D for c in C}
    MK5[t] = dict(terima=terima, diakui=diakui, muka0=muka, muka=muka1, dpt=dpt, dpk=dpk, dpp=dpp, dep0=dep, dep=dep1,
                  ak0=ak5, ak=ak1)
    muka, dep, ak5 = muka1, dep1, ak1

# K-25 hak, K-25a liabilitas konsesi, K-25b bagi hasil
KS = {}
hak = {o: s0('L2.E5.SALDO_HAK', o=o) for o in OE}
liab = {o: s0('L2.E5.SALDO_LIAB_KONS', o=o) for o in OE}
ubagi = {o: s0('L2.E5.SALDO_UTANG_BAGI', o=o) for o in OE}
for t in T:
    pend_all = V5[t]['pend']
    d = {}
    for o in OE:
        tambah = g('L3.OPS69.KEWAJIBAN_KONSESI_E5', t, o=o)
        if o == HAK:
            sisa = raw('L3.OPS69.SISA_MASA_HAK', t); pgl = F(1)
        else:
            sisa = raw('L3.OPS69.SISA_BULAN_E5', t, o=o); pgl = F(0)
        gl = pgl / F(sisa) if sisa not in (None, '') else F(0)     # bagian lalu lintas nol (sisa lalu lintas kosong)
        amort = (hak[o] + tambah) * gl
        hak1 = hak[o] + tambah - amort
        akresi = liab[o] * g('L3.OPS69.TARIF_AKRESI_LIAB_E5', t, o=o) / 12
        bayar = g('L3.OPS69.BAYAR_KONSESI_E5', t, o=o)
        liab1 = liab[o] + tambah + akresi - bayar
        bagi = pend_all * 1 * g('L3.OPS69.PCT_BAGI_E5', t, o=o)          # porsi dikaitkan = 1
        setor = ubagi[o]
        ub1 = ubagi[o] + bagi - setor
        d[o] = dict(hak0=hak[o], tambah=tambah, sisa=sisa, amort=amort, hak=hak1, liab0=liab[o], akresi=akresi, bayar=bayar,
                    liab=liab1, bagi=bagi, setor=setor, ub0=ubagi[o], ub=ub1)
        hak[o], liab[o], ubagi[o] = hak1, liab1, ub1
    KS[t] = d

# K-28a, K-28b pustaka konten
KN = {}
kon = {w: s0('L2.E5.SALDO_KONTEN', w=w) for w in WJ}
for t in T:
    d = {}
    for w in WJ:
        kap_ = g('L3.OPS69.KAP_KONTEN_E5', t, w=w)
        tay = g('L3.OPS69.TAYANG_E5', t, w=w)
        sisa = raw('L3.OPS69.SISA_TAYANG_E5', t, w=w)
        amort = (kon[w] + kap_) * min(F(1), tay / F(sisa)) if sisa not in (None, '') else F(0)
        pulih = raw('L3.OPS69.NILAI_PULIH_E5', t, w=w)
        turun = max(F(0), kon[w] + kap_ - amort - F(pulih)) if pulih not in (None, '') else F(0)
        akhir = kon[w] + kap_ - amort - turun
        d[w] = dict(awal=kon[w], kap=kap_, tay=tay, sisa=sisa, amort=amort, pulih=pulih, turun=turun, akhir=akhir)
        kon[w] = akhir
    KN[t] = d

# ================================================================== E10: pelanggan dan pendapatan (K-210..K-216, K-220..K-224)
PR = {o: g('L3.OPS69.PORSI_PRABAYAR_E10', o=o) for o in PL}
UMUR = {o: g('L3.OPS69.UMUR_PELANGGAN_E10', o=o) for o in PL}
OC = [(o, c) for o in PL for c in C]
P10 = {}
pel = {(o, c): s0('L2.E10.PEL_AKHIR', o=o, c=c) for (o, c) in OC}
bund = {(o, c): s0('L2.E10.ASET_BUNDEL', o=o, c=c) for (o, c) in OC}
aktv = {(o, c): s0('L2.E10.SALDO_AKTIVASI', o=o, c=c) for (o, c) in OC}
pmuka = {(o, c): s0('L2.E10.SALDO_MUKA', o=o, c=c) for (o, c) in OC}
bt = {(o, c): s0('L2.E10.ASET_BELUM_TAGIH', o=o, c=c) for (o, c) in OC}
akom = {(o, c): s0('L2.E10.ASET_KOMISI', o=o, c=c) for (o, c) in OC}
for i, t in enumerate(T):
    D = DAYS[t]
    r = {}
    for (o, c) in OC:
        x = {}
        x['pel0'] = pel[(o, c)]
        x['baru'] = g('L3.OPS69.PEL_BARU_E10', t, o=o, c=c) * (1 + SKV[t])
        x['henti'] = x['pel0'] * g('L3.OPS69.CHURN_PCT_E10', t, o=o)
        x['pel'] = x['pel0'] + x['baru'] - x['henti']
        x['tagih_pel'] = x['pel0'] - x['henti'] + x['baru'] * g('L3.OPS69.PORSI_AKTIF_BARU_E10', t, o=o)
        x['arpu'] = g('L3.OPS69.ARPU_E10', t, o=o, c=c) * (1 + SKH[t])
        x['tetap'] = x['tagih_pel'] * x['arpu']                                                  # K-212
        vol = g('L2.E10.VOL_PEL', t, o=o, c=c)
        tag = F(0)
        for j in JJ:                                                                             # K-213
            bb = g('L2.E10.BATAS_BAWAH', t, o=o, t=j)
            ba = raw('L2.E10.BATAS_ATAS', t, o=o, t=j)
            atas = vol if ba in (None, '') else min(vol, F(ba))
            tag += max(F(0), atas - bb) * g('L2.E10.TARIF_JENJANG', t, o=o, t=j)
        x['vol_pel'] = vol; x['tag_pel'] = tag * (1 + SKH[t])
        x['pakai'] = x['tagih_pel'] * x['tag_pel']
        x['diskon'] = (x['tetap'] + x['pakai']) * g('L3.OPS69.DISKON_PCT_E10', t, o=o, c=c)      # K-214
        mh = max(F(0), g('L2.E10.MENIT_HENTI', t, o=o) - g('L2.E10.MENIT_TARGET', t, o=o))
        x['sla'] = mh * g('L2.E10.TARIF_KREDIT', t, o=o) * x['tagih_pel']
        # K-215 perangkat bundel dan aktivasi
        x['pdpt_dev'] = F(0); x['dev_tagih'] = F(0); x['dev_serah'] = F(0); x['alok'] = {}
        for v in VV:
            ssp_d = g('L3.OPS69.SSP_PERANGKAT_E10', t, v=v); ssp_b = g('L3.OPS69.SSP_BERULANG_E10', t, o=o)
            bayar_d = g('L3.OPS69.BAYAR_PERANGKAT_E10', t, o=o, v=v)
            alok = (bayar_d + g('L3.OPS69.KOMITMEN_KONTRAK_E10', t, o=o)) * ssp_d / (ssp_d + ssp_b)
            serah = x['baru'] * g('L3.OPS69.PERANGKAT_BARU_E10', t, o=o, v=v) * g('L3.OPS69.PORSI_DIJUAL_E10', t, v=v)
            x['alok'][v] = alok; x['dev_serah'] += serah
            x['pdpt_dev'] += serah * alok; x['dev_tagih'] += serah * bayar_d
        x['bund0'] = bund[(o, c)]
        x['realisasi'] = x['bund0'] / UMUR[o]
        x['bund'] = x['bund0'] + x['pdpt_dev'] - x['dev_tagih'] - x['realisasi']
        x['akt_tagih'] = x['baru'] * g('L3.OPS69.BIAYA_AKTIVASI_E10', t, o=o, c=c)
        x['aktv0'] = aktv[(o, c)]
        x['pdpt_akt'] = x['aktv0'] / UMUR[o]
        x['aktv'] = x['aktv0'] + x['akt_tagih'] - x['pdpt_akt']
        # K-216
        x['berulang'] = x['tetap'] + x['pakai'] - x['diskon'] - x['sla'] - x['realisasi']
        # K-220 saldo prabayar
        x['pm0'] = pmuka[(o, c)]
        x['diakui'] = x['berulang'] * PR[o]
        x['kedal'] = x['pm0'] * g('L3.OPS69.PORSI_KEDALUWARSA_E10', t, o=o)
        x['target'] = x['diakui'] * g('L3.OPS69.HARI_MUKA_E10', t, o=o) / D
        x['kas_muka'] = max(F(0), x['target'] - x['pm0'] + x['diakui'] + x['kedal'])
        x['pm'] = x['pm0'] + x['kas_muka'] - x['diakui'] - x['kedal']
        x['kotor'] = x['tetap'] + x['pakai'] + x['pdpt_dev'] + x['pdpt_akt'] + x['kedal']
        x['neto'] = x['kotor'] - x['diskon'] - x['sla'] - x['realisasi']
        # K-221 pascabayar dan belum ditagih
        x['pasca'] = x['berulang'] * (1 - PR[o])
        x['bt0'] = bt[(o, c)]
        x['bt'] = x['pasca'] * g('L3.OPS69.HARI_BELUM_TAGIH_E10', t, o=o) / D
        # K-222 tagihan terbit (rumus berurutan; lihat CATATAN-PENYUSUN)
        x['tagih'] = (x['neto'] - x['diakui'] - x['kedal'] - (x['bt'] - x['bt0']) + (x['aktv'] - x['aktv0'])
                      - (x['bund'] - x['bund0']))
        # K-223 komisi
        x['kom_kap'] = x['baru'] * g('L3.OPS69.KOMISI_UNIT_E10', t, o=o, c=c)
        x['akom0'] = akom[(o, c)]
        x['kom_amort'] = x['akom0'] / UMUR[o]
        x['akom'] = x['akom0'] + x['kom_kap'] - x['kom_amort']
        x['kom_perp'] = x['pel0'] * g('L2.E10.PORSI_PERPANJANG', t, o=o) * g('L2.E10.KOMISI_PERP_UNIT', t, o=o)
        # K-224 pungutan per paket dan kanal
        x['pungut'] = x['kotor'] * g('L2.E10.PUNGUTAN_PCT', t, c=c)
        # K-229d garansi
        x['garansi'] = x['pdpt_dev'] * g('L2.E10.GARANSI_PCT', t, o=o)
        r[(o, c)] = x
        pel[(o, c)] = x['pel']; bund[(o, c)] = x['bund']; aktv[(o, c)] = x['aktv']; pmuka[(o, c)] = x['pm']
        bt[(o, c)] = x['bt']; akom[(o, c)] = x['akom']
    P10[t] = r

# kanal E10 dan pungutan
UP10 = {}
upg = s0('L2.E10.SALDO_PUNGUTAN')
for t in T:
    r = P10[t]
    tot = sum(r[k_]['pungut'] for k_ in OC)
    akhir = tot * g('L2.E10.HARI_BAYAR_PUNGUTAN', t) / DAYS[t]
    UP10[t] = dict(awal=upg, pungut=tot, akhir=akhir, setor=upg + tot - akhir)
    upg = akhir

# ================================================================== E10: perangkat, biaya, pool (K-228..K-237)
DV = {}
stok = {v: s0('L2.E10.STOK_UNIT', v=v) for v in VV}
srp = {v: s0('L2.E10.SALDO_PERANGKAT', v=v) for v in VV}
nb = {v: s0('L2.E10.ASET_PERANGKAT', v=v) for v in VV}
def butuh(t, v): return sum(P10[t][(o, c)]['baru'] * g('L3.OPS69.PERANGKAT_BARU_E10', t, o=o, v=v) for (o, c) in OC)
def dijual(t, v): return butuh(t, v) * g('L3.OPS69.PORSI_DIJUAL_E10', t, v=v)
for i, t in enumerate(T):
    d = {}
    for v in VV:
        x = dict(stok0=stok[v], srp0=srp[v], nb0=nb[v])
        x['butuh'] = butuh(t, v); x['jual'] = dijual(t, v); x['pasang'] = x['butuh'] - x['jual']
        x['harga'] = (g('L3.OPS69.HARGA_LOKAL_E10', t, v=v) + g('L3.OPS69.HARGA_USD_E10', t, v=v) * g('L1.1.KURS', t)) * (1 + SKB[t])
        x['jual_n'] = dijual(nxt_t(i), v)
        x['target'] = x['jual_n'] * g('L3.OPS69.DIO_PERANGKAT_E10', t, v=v) / DAYS[t]
        x['beli'] = max(F(0), x['jual'] + x['target'] - stok[v])
        x['beli_rp'] = x['beli'] * x['harga']
        x['avg'] = dv(srp[v] + x['beli_rp'], stok[v] + x['beli'])
        x['hpp'] = x['jual'] * x['avg']
        x['stok'] = stok[v] + x['beli'] - x['jual']; x['srp'] = srp[v] + x['beli_rp'] - x['hpp']
        x['pengadaan'] = x['pasang'] * g('L3.OPS69.HARGA_PASANG_E10', t, v=v) * (1 + SKB[t])
        x['peny'] = nb[v] / g('L3.OPS69.UMUR_PERANGKAT_E10', t, v=v)
        x['nb'] = nb[v] + x['pengadaan'] - x['peny']
        d[v] = x
        stok[v], srp[v], nb[v] = x['stok'], x['srp'], x['nb']
    DV[t] = d

# K-229c perangkat lunak, K-229d garansi dan provisi kontrak merugi
PLS = {}; GR = {}
pl_dev, pl_siap = s0('L2.E10.ASET_PL_DEV'), s0('L2.E10.ASET_PL_SIAP')
sg_, pr_ = s0('L2.E10.SALDO_GARANSI'), s0('L2.E10.PROVISI_RUGI')
for t in T:
    kap_pl = F(0)                                                     # K-229b: tidak ada jam fase
    rilis = (pl_dev + kap_pl) * g('L2.E10.PORSI_RILIS', t)
    dev1 = pl_dev + kap_pl - rilis
    amort = pl_siap / g('L2.E10.UMUR_MANFAAT', t)
    siap1 = pl_siap + rilis - amort
    PLS[t] = dict(dev0=pl_dev, siap0=pl_siap, kap=kap_pl, rilis=rilis, dev=dev1, amort=amort, siap=siap1)
    pl_dev, pl_siap = dev1, siap1
    beban_g = sum(P10[t][k_]['garansi'] for k_ in OC)
    klaim = sg_ * g('L2.E10.PORSI_SELESAI_GARANSI', t)
    sg1 = sg_ + beban_g - klaim
    tambah_r = g('L2.E10.BEBAN_RUGI_KONTRAK', t); pakai_r = g('L2.E10.PAKAI_RUGI_KONTRAK', t)
    pr1 = pr_ + tambah_r - pakai_r
    GR[t] = dict(g0=sg_, beban=beban_g, klaim=klaim, g=sg1, r0=pr_, tambah=tambah_r, pakai=pakai_r, r=pr1)
    sg_, pr_ = sg1, pr1

# ================================================================== lapis umum: aset tetap, sewa, biaya dibayar di muka, SDM
FA = {t: {} for t in T}
for a in A:
    tuj = TUJUAN[a]; umur = g('L1.11.UMUR', a=a); sisa = g('L1.11.NILAI_SISA', a=a); tgl = raw('L1.11.TGL', a=a)
    harga, akum, adp = s0('L1.11.HARGA', a=a), s0('L1.11.AKUM', a=a), s0('L1.11.ADP', a=a)
    siap = raw('L1.11.BULAN_SIAP', a=a); lepas = raw('L1.11.BULAN_LEPAS', a=a)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=g('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=g('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if siap == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if lepas == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else siap
            if harga > 0 and start and mi(start) <= mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a] = d

r_s = g('L1.12.DISKONTO', l=SEWA) / 12
MULAI = raw('L1.12.MULAI_SEWA', l=SEWA); MASA_S = int(g('L1.12.MASA_SEWA', l=SEWA))
BAYAR_S0 = g('L1.12.BAYAR_SEWA', MULAI, l=SEWA)
PV = BAYAR_S0 * (1 - (1 + r_s) ** (-MASA_S)) / r_s * (1 + r_s)                 # anuitas di muka
LS = {}
liab_s, rou = s0('L1.12.LIAB_SEWA', l=SEWA), s0('L1.12.ROU', l=SEWA)
for t in T:
    d = dict(liab_awal=liab_s, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(MULAI) <= mi(t) < mi(MULAI) + MASA_S:
        if t == MULAI:
            d['tambah'] = PV; liab_s += PV; rou += PV
        else:
            d['bunga'] = liab_s * r_s; liab_s += d['bunga']
        d['bayar'] = g('L1.12.BAYAR_SEWA', t, l=SEWA); liab_s -= d['bayar']
        d['peny'] = PV / MASA_S; rou -= d['peny']
    d.update(liab=liab_s, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d

PP = {}
pre0 = s0('L1.12.PREPAID_SALDO'); MM = g('L1.12.MASA_MANFAAT'); SISA_AW = raw('L1.12.SISA_MASA_AWAL')
cic0 = pre0 / (F(SISA_AW) if SISA_AW not in (None, '') else MM)
pre = pre0; sisa_awal = pre0
for t in T:
    am0 = min(cic0, sisa_awal); sisa_awal -= am0
    amb = sum(g('L1.12.PREPAID_BAYAR', tj) / g('L1.12.MASA_MANFAAT', tj) for tj in T
              if g('L1.12.PREPAID_BAYAR', tj) and mi(tj) <= mi(t) < mi(tj) + g('L1.12.MASA_MANFAAT', tj))
    bayar = g('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, amort0=am0, amortb=amb, amort=am0 + amb, akhir=pre + bayar - am0 - amb)
    pre = PP[t]['akhir']

SD = {t: {} for t in T}
thr_b = {k: s0('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: s0('L1.9.UTANG_BONUS', k=k) for k in K}
BTHR = int(g('L1.9.BULAN_THR')); BBON = int(g('L1.9.BULAN_BONUS'))
for t in T:
    nmon = int(t[-2:])
    for k in K:
        hc = g('L1.9.HC_DASAR', t, k=k) + g('L1.9.HC_KHUSUS', t, k=k)
        dasar = (g('L1.9.GAJI_POKOK', t, k=k) + g('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
        gaji = hc * dasar * (1 + g('L1.9.LEMBUR_PCT', t, k=k))
        upah_hb = F(0)                       # K-52: kedua tipe E5 BULANAN, tarif borongan kosong; E10 tanpa upah harian
        thr = hc * dasar * g('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * g('L1.9.FAKTOR_BONUS', t, k=k) / 12
        def cap(id_b): v = raw(id_b, t); return dasar if v in (None, '') else min(dasar, F(v))
        kes = hc * cap('L1.9.BATAS_KES') * g('L1.9.TARIF_KES', t)
        jht = hc * cap('L1.9.BATAS_JHT') * g('L1.9.TARIF_JHT', t)
        jkk = hc * cap('L1.9.BATAS_JKK') * g('L1.9.TARIF_JKK', t)
        jkm = hc * cap('L1.9.BATAS_JKM') * g('L1.9.TARIF_JKM', t)
        jp = hc * cap('L1.9.BATAS_JP') * g('L1.9.TARIF_JP', t)
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BTHR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BBON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + upah_hb + thr + bon + bpjs
        ug = (gaji + upah_hb) * g('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]
        ub = bpjs * g('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, upah_hb=upah_hb, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k],
                        bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ================================================================== biaya operasi E5 (K-28..K-37)
POOL5_ID = {G5[3]: 'L3.OPS69.POOL_LISTRIK_DASAR_E5', G5[4]: 'L3.OPS69.POOL_AIR_DASAR_E5', G5[5]: 'L3.OPS69.POOL_PEML_ALAT_DASAR_E5',
            G5[6]: 'L3.OPS69.POOL_PEML_BANG_DASAR_E5', G5[7]: 'L3.OPS69.POOL_KEBERSIHAN_DASAR_E5', G5[8]: 'L3.OPS69.POOL_MUTU_DASAR_E5',
            G5[9]: 'L3.OPS69.POOL_ASURANSI_DASAR_E5'}
BAS5 = dict(zip(G5, ['jo', 'jo', 'ja', 'ja', 'ph', 'ja', 'luas', 'luas', 'ph', 'ja']))
CO5 = {}
for t in T:
    I = IINF[t]; v = V5[t]
    en_t = {tp: sum(v['jual_t'][tp] * g('L2.E5.ENERGI_UNIT', t, t=tp, j=j) * g('L2.E5.HARGA_ENERGI', t, j=j) for j in JE) * I * (1 + SKE[t])
            for tp in TP}
    peny_pabrik = sum(FA[t][a]['peny'] for a in A if TUJUAN[a] == 'PABRIK') + LS[t]['peny']
    pool = {G5[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB5, G5[1]: SD[t]['STAF_PABRIK']['tot'] * PB5, G5[2]: peny_pabrik * PB5}
    for g_, id_ in POOL5_ID.items():
        pool[g_] = g(id_, t) * I * ((1 + SKE[t]) if g_ == G5[3] else 1)
    gerak = {G5[3]: g('L2.E5.POOL_LISTRIK_TARIF', t) * v['ja_tot'] * I * (1 + SKE[t]),
             G5[4]: g('L2.E5.POOL_AIR_TARIF', t) * v['ph_tot'] * I,
             G5[5]: g('L2.E5.POOL_PEML_ALAT_TARIF', t) * v['ja_tot'] * I}
    ovh_gerak = {tp: dv(gerak[G5[3]] * v['ja'][tp], v['ja_tot']) + dv(gerak[G5[4]] * v['jual_t'][tp], v['ph_tot'])
                 + dv(gerak[G5[5]] * v['ja'][tp], v['ja_tot']) for tp in TP}
    bs = {'jo': v['jo'], 'ja': v['ja'], 'ph': v['jual_t'], 'luas': v['luas']}
    var = {g_: pool[g_] * g('L3.OPS69.POOL_VAR_PCT_E5', t, g=g_) for g_ in G5}
    tet = {g_: pool[g_] - var[g_] for g_ in G5}
    serap = {g_: tet[g_] * v['fs'] for g_ in G5}
    idle = sum(tet[g_] - serap[g_] for g_ in G5)
    alok = {tp: {} for tp in TP}
    for g_ in G5:
        sb = sum(bs[BAS5[g_]].values())
        if sb == 0:
            idle += var[g_] + serap[g_]
            for tp in TP: alok[tp][g_] = F(0)
        else:
            for tp in TP: alok[tp][g_] = (var[g_] + serap[g_]) * bs[BAS5[g_]][tp] / sb
    upah = {tp: SD[t]['LANGSUNG']['tot'] * PB5 * v['jo'][tp] / v['jo_tot'] for tp in TP}     # K-33
    ovh_alok = {tp: sum(alok[tp].values()) for tp in TP}
    ovh = {tp: ovh_alok[tp] + ovh_gerak[tp] for tp in TP}
    hpp_t = {tp: upah[tp] + en_t[tp] + ovh[tp] for tp in TP}                                  # K-34 (bahan nol)
    amort_hak = sum(KS[t][o]['amort'] for o in OE); bagi = sum(KS[t][o]['bagi'] for o in OE)
    amort_kon = sum(KN[t][w]['amort'] for w in WJ); turun_kon = sum(KN[t][w]['turun'] for w in WJ)
    hpp = sum(hpp_t.values()) + idle + amort_hak + bagi + amort_kon + turun_kon                # K-37
    pool_tunai = sum(pool[g_] for g_ in G5[3:]) + sum(gerak.values())
    energi = sum(en_t.values())
    CO5[t] = dict(en_t=en_t, energi=energi, peny_pabrik=peny_pabrik, pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()),
                  ovh_gerak=ovh_gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok, upah=upah, ovh_alok=ovh_alok,
                  ovh=ovh, hpp_t=hpp_t, amort_hak=amort_hak, bagi=bagi, amort_kon=amort_kon, turun_kon=turun_kon, hpp=hpp,
                  pool_tunai=pool_tunai, ovh_tunai=pool_tunai + energi)

# ================================================================== biaya E10 (K-229..K-237)
POOL10_ID = {G10[4]: 'L3.OPS69.POOL_PUSAT_DATA_DASAR_E10', G10[5]: 'L3.OPS69.POOL_KEAMANAN_DASAR_E10',
             G10[6]: 'L3.OPS69.POOL_PEML_PLATFORM_DASAR_E10', G10[7]: 'L3.OPS69.POOL_ASURANSI_DASAR_E10'}
BAS10 = dict(zip(G10, ['jl', 'jl', 'jl', 'js', 'js', 'jl', 'pt', 'js']))
CO10 = {}
for t in T:
    I = IINF[t]; r = P10[t]
    tagih_o = {o: sum(r[(o, c)]['tagih_pel'] for c in C) for o in PL}                       # K-211 butir 5
    # K-229 sewa transponder dan dukungan
    pakai = {}
    for o in PL:
        tot = F(0)
        for y in YB:
            ppp = dv(g('L3.OPS69.TRANSPONDER_DISEWA', t) * g('L3.OPS69.PORSI_TRANSPONDER', t, o=o), tagih_o[o])
            tot += tagih_o[o] * ppp * g('L3.OPS69.HARGA_BIAYA_E10', t, y=y) * (1 + SKB[t])
        pakai[o] = tot
    dukung = {o: tagih_o[o] * g('L2.E10.TIKET_PER_PEL', t, o=o) * g('L2.E10.BIAYA_TIKET', t, o=o) * I for o in PL}
    pasok = g('L2.E10.VOL_DISTRIBUSI', t) * g('L2.E10.BIAYA_PASOKAN_UNIT', t)               # K-229a
    # K-229b tenaga teknologi
    sdm_tek = SD[t]['LANGSUNG']['tot'] * PB10
    jam_tot = g('L2.E10.JAM_OPERASI', t) + F(0)
    per_jam = sdm_tek / jam_tot
    sdm_ops = sdm_tek                                                                          # kapitalisasi dan riset nol
    # K-230 utilisasi
    beban_seg = {w: sum(tagih_o[o] * g('L2.E10.MUATAN_PEL', t, o=o) * g('L2.E10.PORSI_SEGMEN', t, o=o, w=w) for o in PL) for w in SG}
    util = {w: dv(beban_seg[w], g('L2.E10.KAP_JARINGAN', t, w=w)) for w in SG}
    util_max = max(util.values())
    fs = min(F(1), util_max / g('L3.OPS69.KAP_NORMAL_E10', t))
    # K-231..K-235 pool
    peny_pabrik = CO5[t]['peny_pabrik']
    pool = {G10[0]: sdm_ops, G10[1]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB10, G10[2]: SD[t]['STAF_PABRIK']['tot'] * PB10,
            G10[3]: peny_pabrik * PB10}
    for g_, id_ in POOL10_ID.items():
        pool[g_] = g(id_, t) * I * ((1 + SKE[t]) if g_ == G10[4] else 1)
    jl = {o: g('L3.OPS69.JAM_ORANG_PLAN_E10', t, o=o) for o in PL}
    js = {o: g('L3.OPS69.JAM_MESIN_PLAN_E10', t, o=o) for o in PL}
    bs = {'jl': jl, 'js': js, 'pt': tagih_o}
    gerak = {G10[4]: g('L2.E10.POOL_PUSAT_DATA_TARIF', t) * sum(js.values()) * I * (1 + SKE[t]),
             G10[6]: g('L2.E10.POOL_PEML_PLATFORM_TARIF', t) * sum(tagih_o.values()) * I}
    ovh_gerak = {o: dv(gerak[G10[4]] * js[o], sum(js.values())) + dv(gerak[G10[6]] * tagih_o[o], sum(tagih_o.values())) for o in PL}
    var = {g_: pool[g_] * g('L3.OPS69.POOL_VAR_PCT_E10', t, g=g_) for g_ in G10}
    tet = {g_: pool[g_] - var[g_] for g_ in G10}
    serap = {g_: tet[g_] * fs for g_ in G10}
    idle = sum(tet[g_] - serap[g_] for g_ in G10)
    alok = {o: {} for o in PL}
    for g_ in G10:
        sb = sum(bs[BAS10[g_]].values())
        if sb == 0:
            idle += var[g_] + serap[g_]
            for o in PL: alok[o][g_] = F(0)
        else:
            for o in PL: alok[o][g_] = (var[g_] + serap[g_]) * bs[BAS10[g_]][o] / sb
    ovh_alok = {o: sum(alok[o].values()) for o in PL}
    ovh = {o: ovh_alok[o] + ovh_gerak[o] for o in PL}
    pungut_o = {o: sum(r[(o, c)]['pungut'] for c in C) for o in PL}
    garansi_o = {o: sum(r[(o, c)]['garansi'] for c in C) for o in PL}
    hpp_o = {o: pakai[o] + dukung[o] + ovh[o] + pungut_o[o] + garansi_o[o] for o in PL}         # K-237
    hpp_dev = sum(DV[t][v]['hpp'] for v in VV); peny_dev = sum(DV[t][v]['peny'] for v in VV)
    hpp = (sum(hpp_o.values()) + hpp_dev + pasok + PLS[t]['amort'] + peny_dev + idle + GR[t]['tambah'])
    pool_tunai = sum(pool[g_] for g_ in G10[4:]) + sum(gerak.values())
    CO10[t] = dict(tagih_o=tagih_o, pakai=pakai, dukung=dukung, pasok=pasok, sdm_tek=sdm_tek, per_jam=per_jam, sdm_ops=sdm_ops,
                   beban_seg=beban_seg, util=util, util_max=util_max, fs=fs, pool=pool, jl=jl, js=js, gerak=gerak,
                   gerak_tot=sum(gerak.values()), ovh_gerak=ovh_gerak, var=var, tet=tet, serap=serap, idle=idle, alok=alok,
                   ovh_alok=ovh_alok, ovh=ovh, pungut_o=pungut_o, garansi_o=garansi_o, hpp_o=hpp_o, hpp_dev=hpp_dev,
                   peny_dev=peny_dev, hpp=hpp, pool_tunai=pool_tunai,
                   ovh_tunai=pool_tunai + sum(pakai.values()) + sum(dukung.values()))

# ================================================================== laporan lapis umum
GA_ID = ['L1.10.SEWA_KANTOR_DASAR', 'L1.10.UTIL_KANTOR_DASAR', 'L1.10.KOMUNIKASI_DASAR', 'L1.10.ATK_DASAR', 'L1.10.PERJALANAN_DASAR',
         'L1.10.PROFESIONAL_DASAR', 'L1.10.IZIN_DASAR', 'L1.10.ASURANSI_DASAR', 'L1.10.TI_DASAR', 'L1.10.PEML_KANTOR_DASAR',
         'L1.10.REPRESENTASI_DASAR', 'L1.10.SUMBANGAN_DASAR', 'L1.10.BANK_DASAR', 'L1.10.LAIN_UMUM_DASAR']
GA_AKUN = dict(zip(GA_ID, ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL', 'GA_IZIN',
                           'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK', 'GA_LAIN_UMUM']))

O = dict(kas=s0('L1.15.KAS'), piut={c: s0('L1.14.PIUTANG', c=c) for c in C}, ckpn={c: s0('L1.14.CKPN_SALDO', c=c) for c in C},
         akr=s0('L1.12.AKRUAL'), ub=s0('L1.14.UTANG_BAHAN'), ul=s0('L1.14.UTANG_LAIN'), imb=s0('L1.9.LIAB_IMBALAN'),
         ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'), ki=s0('L1.12.PINJAMAN', f=KI), rk=s0('L1.12.PINJAMAN', f=RK),
         modal=s0('L1.13.MODAL'), prov=s0('L1.12.PROVISI'), dta=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), oci=s0('L1.13.AKUM_OCI'),
         sl=s0('L1.13.SALDO_LABA'), prepaid=s0('L1.12.PREPAID_SALDO'),
         ug={k: s0('L1.9.UTANG_GAJI', k=k) for k in K}, ubp={k: s0('L1.9.UTANG_BPJS', k=k) for k in K},
         thr={k: s0('L1.9.UTANG_THR', k=k) for k in K}, bon={k: s0('L1.9.UTANG_BONUS', k=k) for k in K},
         umj={c: s0('L1.14.UM_PELANGGAN', c=c) for c in C}, ump=s0('L1.14.UM_PEMASOK'))

def eng_aset_op(t=None):
    """Aset operasi lain engine (K-95) dan liabilitas operasi lain engine (K-96); t=None untuk saldo pembuka."""
    if t is None:
        a5 = sum(s0('L2.E5.ASET_KONTRAK', c=c) for c in C) + sum(s0('L2.E5.SALDO_KONTEN', w=w) for w in WJ)
        a10 = sum(s0('L2.E10.ASET_BELUM_TAGIH', o=o, c=c) + s0('L2.E10.ASET_BUNDEL', o=o, c=c) + s0('L2.E10.ASET_KOMISI', o=o, c=c)
                  for (o, c) in OC)
        l5 = (sum(s0('L2.E5.SALDO_MUKA', c=c) + s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C)
              + sum(s0('L2.E5.SALDO_UTANG_BAGI', o=o) + s0('L2.E5.SALDO_LIAB_KONS', o=o) for o in OE))
        l10 = (sum(s0('L2.E10.SALDO_MUKA', o=o, c=c) + s0('L2.E10.SALDO_AKTIVASI', o=o, c=c) for (o, c) in OC)
               + s0('L2.E10.SALDO_PUNGUTAN') + s0('L2.E10.SALDO_GARANSI') + s0('L2.E10.PROVISI_RUGI'))
        pers = sum(s0('L2.E5.SALDO_BAHAN', m=m) for m in ang('m', 'E5')) + sum(s0('L2.E10.SALDO_PERANGKAT', v=v) for v in VV)
        fae = (sum(s0('L2.E5.SALDO_HAK', o=o) for o in OE) + s0('L2.E10.ASET_PL_DEV') + s0('L2.E10.ASET_PL_SIAP')
               + sum(s0('L2.E10.ASET_PERANGKAT', v=v) for v in VV))
    else:
        m5 = MK5[t]; r = P10[t]
        a5 = sum(m5['ak'].values()) + sum(KN[t][w]['akhir'] for w in WJ)
        a10 = sum(r[k_]['bt'] + r[k_]['bund'] + r[k_]['akom'] for k_ in OC)
        l5 = sum(m5['muka'].values()) + sum(m5['dep'].values()) + sum(KS[t][o]['ub'] + KS[t][o]['liab'] for o in OE)
        l10 = sum(r[k_]['pm'] + r[k_]['aktv'] for k_ in OC) + UP10[t]['akhir'] + GR[t]['g'] + GR[t]['r']
        pers = sum(DV[t][v]['srp'] for v in VV)
        fae = (sum(KS[t][o]['hak'] for o in OE) + PLS[t]['dev'] + PLS[t]['siap'] + sum(DV[t][v]['nb'] for v in VV))
    return dict(a5=a5, a10=a10, l5=l5, l10=l10, pers=pers, fae=fae)

def bs_open():
    e = eng_aset_op()
    mka = (sum(O['piut'].values()) - sum(O['ckpn'].values()) + e['pers'] + e['a5'] + e['a10'] + O['ump'] + O['prepaid'])
    mkl = (O['ub'] + O['ul'] + sum(O['umj'].values()) + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values())
           + sum(O['ubp'].values()) + sum(O['bon'].values()) + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + e['l5'] + e['l10'])
    fa = sum(s0('L1.11.HARGA', a=a) - s0('L1.11.AKUM', a=a) + s0('L1.11.ADP', a=a) for a in A)
    aset = O['kas'] + mka + fa + s0('L1.12.ROU', l=SEWA) + e['fae'] + O['dta']
    liab = mkl + O['ki'] + O['rk'] + s0('L1.12.LIAB_SEWA', l=SEWA)
    return dict(mka=mka, mkl=mkl, aset=aset, liab=liab, ek=O['modal'] + O['sl'] + O['oci'], fa=fa, **e)
OPEN = bs_open()

R = {}
st = dict(kas=O['kas'], piut=dict(O['piut']), ckpn=dict(O['ckpn']), akr=O['akr'], ub=O['ub'], ul=O['ul'], imb=O['imb'],
          ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], prov=O['prov'], dta=O['dta'], oci=O['oci'], sl=O['sl'],
          ug=dict(O['ug']), ubp=dict(O['ubp']), lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0))
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])
KAS_MIN = g('L1.12.KAS_MIN'); PLAFON = g('L1.12.PLAFON', f=RK)
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; v5 = V5[t]; m5 = MK5[t]; c5 = CO5[t]; c10 = CO10[t]; r10 = P10[t]
    # K-240, K-242 pendapatan dan eliminasi
    neto5 = v5['neto_c']
    neto10 = {c: sum(r10[(o, c)]['neto'] for o in PL) for c in C}
    neto_c = {c: neto5[c] + neto10[c] for c in C}
    internal = sum(neto5[c] * INT5[c] for c in C) + sum(neto10[c] * INT10[c] for c in C)
    pend = sum(neto_c.values()) - internal
    hpp = c5['hpp'] + c10['hpp'] - internal
    # dasar tagihan (K-90), dasar PPN (K-80)
    tagih10_c = {c: sum(r10[(o, c)]['tagih'] for o in PL) for c in C}
    kasmuka10_c = {c: sum(r10[(o, c)]['kas_muka'] for o in PL) for c in C}
    dtag = {c: (neto5[c] - m5['diakui'][c]) * (1 - INT5[c]) + tagih10_c[c] * (1 - INT10[c]) for c in C}
    dppn = {c: dtag[c] + m5['terima'][c] * (1 - INT5[c]) + kasmuka10_c[c] * (1 - INT10[c]) for c in C}
    # beban penjualan (K-40..K-44)
    kirim = sum((v5['jual_c'][c] + sum(r10[(o, c)]['tagih_pel'] for o in PL)) * g('L1.8.KIRIM_UNIT', t, c=c) for c in C)
    komisi = sum(neto_c[c] * g('L1.8.KOMISI_PCT', t, c=c) for c in C)
    promosi = g('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(g('L1.8.LISTING', t, c=c) for c in C)
    jual_khusus = sum(g('L2.E5.BEBAN_JUAL_LAIN', t, c=c) for c in C)
    kom_amort = sum(r10[k_]['kom_amort'] for k_ in OC); kom_perp = sum(r10[k_]['kom_perp'] for k_ in OC)
    piut = {c: dtag[c] * (1 + PKENA[c] * TPPN) * g('L1.14.DSO', t, c=c) / D for c in C}
    ckpn = {c: piut[c] * g('L1.14.CKPN_PCT', t, c=c) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = sum(FA[t][a]['peny'] for a in A if TUJUAN[a] == 'JUAL') + (LS[t]['peny'] if raw('L1.12.TUJUAN_SEWA', l=SEWA) == 'JUAL' else 0)
    bj = (kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus + kom_amort + kom_perp)
    # beban umum (K-45)
    ga = {id_: g(id_, t, d=DEPT) * I for id_ in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = sum(FA[t][a]['peny'] for a in A if TUJUAN[a] == 'UMUM') + (LS[t]['peny'] if raw('L1.12.TUJUAN_SEWA', l=SEWA) == 'UMUM' else 0)
    bersama = g('L1.18.BIAYA_BERSAMA', t) * g('L1.18.PORSI_ENTITAS', t)
    imbal = g('L1.9.IMBALAN_KERJA', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain dan keuangan (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_beban = g('L1.12.PROVISI_BEBAN', t); prov_pakai = g('L1.12.PROVISI_PAKAI', t)
    dep_potong = sum(m5['dpp'].values())
    lain_in = g('L1.15.LAIN_LAIN', t)
    rd = F(0)
    lain = laba_lepas + lain_in + dep_potong - prov_beban - rd
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny'] + c5['amort_hak'] + PLS[t]['amort'] + c10['peny_dev']
    bunga_ki = st['ki'] * g('L1.12.BUNGA_PCT', t, f=KI) / 12
    bunga_rk = st['rk'] * g('L1.12.BUNGA_PCT', t, f=RK) / 12
    akresi = sum(KS[t][o]['akresi'] for o in OE)
    pdpt_bunga = g('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] + akresi - pdpt_bunga
    lsp = ebit - keu
    # PPh (K-83..K-87)
    kor = g('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - g('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; st['pph_ytd'] = pph_ytd
    dta = g('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_tangguh = st['dta'] - dta
    lb = lsp - pph - b_tangguh
    ukur = g('L1.9.UKUR_ULANG', t); oci = -ukur
    lk = lb + oci
    # PPN (K-80..K-82)
    ppn_k = sum(dppn[c] * PKENA[c] for c in C) * TPPN
    beli_dev = sum(DV[t][v]['beli_rp'] for v in VV)
    beli_net = F(0) + beli_dev + c10['pasok'] - internal                             # K-81 pembelian engine bersih
    ovh_tunai = c5['ovh_tunai'] + c10['ovh_tunai']
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus + kom_perp
    capex = sum(FA[t][a]['capex'] for a in A)
    kap_kon = sum(KN[t][w]['kap'] for w in WJ)
    pengadaan = sum(DV[t][v]['pengadaan'] for v in VV)
    dasar_eng = kap_kon + pengadaan
    ppn_m = (beli_net + dasar_lain + capex + dasar_eng) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25 = g('L1.13.PPH25', t); pph29 = g('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_net * (1 + TPPN * PMASUK) * g('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * g('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + ovh_tunai) * g('L1.12.HARI_AKRUAL', t) / D
    imb = st['imb'] + imbal - g('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_beban - prov_pakai
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    umj = sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C); ump = g('L1.14.UM_PEMASOK', t)
    e = eng_aset_op(t)
    mka = sum(piut.values()) - sum(ckpn.values()) + e['pers'] + e['a5'] + e['a10'] + ump + PP[t]['akhir']
    mkl = (ub + ul + umj + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + e['l5'] + e['l10'])
    # arus kas (K-103)
    op = lb + peny_tot + b_tangguh - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a]['hasil'] for a in A)
    tambah_hak = sum(KS[t][o]['tambah'] for o in OE)
    inv = hasil - capex - tambah_hak - PLS[t]['kap'] - pengadaan
    angs = g('L1.12.ANGSURAN', t, f=KI); cair = g('L1.12.CAIR', t, f=KI)
    dividen = g('L1.13.DIVIDEN', t); setor_modal = g('L1.13.SETOR_MODAL', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - dividen
    kas_pre = st['kas'] + op + inv + fin0
    rv = min(KAS_MIN - kas_pre, PLAFON - st['rk']) if kas_pre < KAS_MIN else -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan silang, dibangun dari transaksi)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['upah_hb'] - (SD[t][k]['ug'] - st['ug'][k]) + SD[t][k]['bpjs']
                  - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    tagih_bruto = sum(dtag[c] * (1 + PKENA[c] * TPPN) for c in C)
    muka_bruto = sum(m5['terima'][c] + m5['terima'][c] * (1 - INT5[c]) * PKENA[c] * TPPN
                     + kasmuka10_c[c] * (1 + (1 - INT10[c]) * PKENA[c] * TPPN) for c in C)
    masuk = (tagih_bruto + muka_bruto - (sum(piut.values()) - sum(st['piut'].values()))
             - (sum(m5['ak'].values()) - sum(m5['ak0'].values()))
             - sum(r10[k_]['bt'] - r10[k_]['bt0'] for k_ in OC) * 0
             + sum(m5['dpt'].values()) - sum(m5['dpk'].values()) + hasil + pdpt_bunga + lain_in + max(F(0), rv) + cair + setor_modal)
    keluar = (beli_net * (1 + TPPN * PMASUK) - (ub - st['ub']) + dasar_lain * (1 + TPPN * PMASUK) - (ul - st['ul'])
              - (akr - st['akr']) + dasar_eng * (1 + TPPN * PMASUK) + capex * (1 + TPPN * PMASUK)
              + komisi + bersama + sdm_kas + g('L1.9.BAYAR_PESANGON', t) + prov_pakai + PP[t]['bayar'] + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + pph25 + pph29 + dividen + max(F(0), -rv)
              + sum(KS[t][o]['setor'] + KS[t][o]['bayar'] for o in OE)
              + sum(r10[k_]['kom_kap'] for k_ in OC) + UP10[t]['setor'] + GR[t]['klaim'] + GR[t]['pakai']
              - 0)
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    sl = st['sl'] + lb - dividen
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + e['fae'] + dta
    liab_ = mkl + ki + rk + LS[t]['liab']
    ek = O['modal'] + sl + akum_oci
    R[t] = dict(neto5=neto5, neto10=neto10, neto_c=neto_c, internal=internal, pend=pend, hpp=hpp, tagih10_c=tagih10_c,
                kasmuka10_c=kasmuka10_c, dtag=dtag, dppn=dppn, kirim=kirim, komisi=komisi, promosi=promosi, listing=listing,
                jual_khusus=jual_khusus, kom_amort=kom_amort, kom_perp=kom_perp, piut=piut, ckpn=ckpn, piut0=dict(st['piut']),
                ckpn0=sum(st['ckpn'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, peny_umum=peny_umum,
                bersama=bersama, imbal=imbal, bu=bu, laba_lepas=laba_lepas, prov_beban=prov_beban, prov_pakai=prov_pakai,
                dep_potong=dep_potong, lain_in=lain_in, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, akresi=akresi, pdpt_bunga=pdpt_bunga, keu=keu,
                lsp=lsp, kor=kor, lsp_ytd=st['lsp_ytd'], kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph=pph, dta=dta,
                dta0=st['dta'], b_tangguh=b_tangguh, lb=lb, ukur=ukur, oci=oci, lk=lk, akum_oci=akum_oci, ppn_k=ppn_k,
                beli_dev=beli_dev, beli_net=beli_net, ovh_tunai=ovh_tunai, dasar_lain=dasar_lain, capex=capex, kap_kon=kap_kon,
                pengadaan=pengadaan, dasar_eng=dasar_eng, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'], ppn_akhir=ppn_akhir,
                pph_awal=st['pph'], pph25=pph25, pph29=pph29, pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr, imb=imb,
                imb0=st['imb'], prov=prov, prov0=st['prov'], thr=thr, bon=bon, ug=ug, ubp=ubp, umj=umj, ump=ump, e=e,
                mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op, hasil=hasil, tambah_hak=tambah_hak, inv=inv,
                angs=angs, cair=cair, dividen=dividen, fin0=fin0, kas_pre=kas_pre, rv=rv, fin=fin, kas0=st['kas'], kas=kas,
                kas_langsung=kas_langsung, masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, ki=ki, rk=rk,
                ki0=st['ki'], rk0=st['rk'], sl=sl, sl0=st['sl'], aset=aset, liab=liab_, ek=ek, rou=LS[t]['rou'],
                liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], sdm_kas=sdm_kas)
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk,
              prov=prov, dta=dta, oci=akum_oci, sl=sl, ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K})
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    out.append(('awal', 'aset - liab - ekuitas pembuka', OPEN['aset'] - OPEN['liab'] - OPEN['ek']))
    out.append(('awal', 'jumlah tb_awal', sum(TB0.values())))
    for i, t in enumerate(T):
        x = R[t]; v5 = V5[t]; m5 = MK5[t]; c5 = CO5[t]; c10 = CO10[t]
        out.append((t, 'aset - liab - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for c in C:
            out.append((t, f'mutasi diterima di muka E5 {c}', m5['muka0'][c] + m5['terima'][c] - m5['diakui'][c] - m5['muka'][c]))
            out.append((t, f'mutasi uang jaminan {c}', m5['dep0'][c] + m5['dpt'][c] - m5['dpk'][c] - m5['dpp'][c] - m5['dep'][c]))
        for o in OE:
            k_ = KS[t][o]
            out.append((t, f'mutasi hak {o}', k_['hak0'] + k_['tambah'] - k_['amort'] - k_['hak']))
            out.append((t, f'mutasi liab konsesi {o}', k_['liab0'] + k_['tambah'] + k_['akresi'] - k_['bayar'] - k_['liab']))
            out.append((t, f'mutasi utang bagi {o}', k_['ub0'] + k_['bagi'] - k_['setor'] - k_['ub']))
        for w in WJ:
            k_ = KN[t][w]
            out.append((t, f'mutasi konten {w}', k_['awal'] + k_['kap'] - k_['amort'] - k_['turun'] - k_['akhir']))
        out.append((t, 'E5 pool dasar - (alokasi + menganggur)', sum(c5['pool'].values()) - sum(c5['ovh_alok'].values()) - c5['idle']))
        out.append((t, 'E5 gerak - beban langsung gerak', c5['gerak_tot'] - sum(c5['ovh_gerak'].values())))
        out.append((t, 'E5 SDM langsung bagian E5 - upah tipe', SD[t]['LANGSUNG']['tot'] * PB5 - sum(c5['upah'].values())))
        out.append((t, 'E10 pool dasar - (alokasi + menganggur)', sum(c10['pool'].values()) - sum(c10['ovh_alok'].values()) - c10['idle']))
        out.append((t, 'E10 gerak - beban langsung gerak', c10['gerak_tot'] - sum(c10['ovh_gerak'].values())))
        out.append((t, 'biaya bersama: SDM 3 kelompok + peny PABRIK - porsi E5 - porsi E10',
                    SD[t]['LANGSUNG']['tot'] + SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] + c5['peny_pabrik']
                    - (sum(c5['upah'].values()) + c5['pool'][G5[0]] + c5['pool'][G5[1]] + c5['pool'][G5[2]])
                    - (c10['pool'][G10[0]] + c10['pool'][G10[1]] + c10['pool'][G10[2]] + c10['pool'][G10[3]])))
        out.append((t, 'internal - biaya pasokan', x['internal'] - c10['pasok']))
        for v in VV:
            d = DV[t][v]
            out.append((t, f'mutasi perangkat Rp {v}', d['srp0'] + d['beli_rp'] - d['hpp'] - d['srp']))
            out.append((t, f'mutasi nilai buku perangkat {v}', d['nb0'] + d['pengadaan'] - d['peny'] - d['nb']))
            assert d['stok'] >= 0
        for k_ in OC:
            y = P10[t][k_]
            out.append((t, f'mutasi prabayar {k_}', y['pm0'] + y['kas_muka'] - y['diakui'] - y['kedal'] - y['pm']))
            out.append((t, f'identitas tagih {k_}', y['tagih'] - (y['pasca'] - (y['bt'] - y['bt0']) + y['akt_tagih'] + y['dev_tagih'] + y['realisasi'])))
            out.append((t, f'mutasi pelanggan {k_}', y['pel0'] + y['baru'] - y['henti'] - y['pel']))
        out.append((t, 'mutasi garansi', GR[t]['g0'] + GR[t]['beban'] - GR[t]['klaim'] - GR[t]['g']))
        out.append((t, 'mutasi pungutan', UP10[t]['awal'] + UP10[t]['pungut'] - UP10[t]['setor'] - UP10[t]['akhir']))
        for tp in TP:
            assert v5['kap'][tp] > 0 and v5['jual_t'][tp] <= v5['kap'][tp]
            assert sum(v5['tagih'][(tp, c)] for c in C) <= v5['kap'][tp], (t, tp)
        for c in C:
            assert m5['diakui'][c] <= v5['neto_c'][c]
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; v5 = V5[t]; c5 = CO5[t]; c10 = CO10[t]
        print('==', t)
        print(' E5 kap', {k: float(v) for k, v in v5['kap'].items()}, 'okup', round(float(v5['okup']), 4), 'fs5', round(float(v5['fs']), 4))
        print(' E5 neto', {c: rnd(v) for c, v in v5['neto_c'].items()}, 'hpp5', rnd(c5['hpp']), 'idle5', rnd(c5['idle']))
        print(' E10 neto', {c: rnd(v) for c, v in x['neto10'].items()}, 'hpp10', rnd(c10['hpp']), 'idle10', rnd(c10['idle']),
              'util', round(float(c10['util_max']), 4), 'fs10', round(float(c10['fs']), 4))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph', rnd(x['pph_akhir']))
        print(' aset', rnd(x['aset']), 'liab', rnd(x['liab']), 'ek', rnd(x['ek']))
    bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
