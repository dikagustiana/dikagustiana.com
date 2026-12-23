"""Pembangkit angka harapan uji rute (backtest/uji_rute.py). Dijalankan SEKALI sebelum mesin dijalankan dengan isian rute;
keluarannya ditempel sebagai angka tetap di uji_rute.py.

Sumber harapan: hitungan tangan penyusun KUNCI (skenario_prd03/hitung.py dan skenario_prd01/hitung.py). Hitungan itu ditulis
langsung dari KEBIJAKAN.md, tanpa membaca registry, rumus mesin, atau keluaran mesin. Berkas aslinya TIDAK diubah: teksnya dibaca,
ditambal di memori (setiap tambalan harus kena tepat sekali), lalu dieksekusi di namespace tersendiri. Tambalan hanya menyatakan
rute dengan bahasa hitungan tangan itu sendiri:
  - produk p yang tidak melewati stasiun/tahap s: unit masuk dan keluar s = 0; rantai mundur dari keluaran bagus melewati s tanpa
    reject (E2) atau dengan rendemen penuh (E3); bahan berbasis unit masuk memakai unit masuk rantai di titik pertama;
  - rendemen kosong: rendemen tahap itu penuh (KEBIJAKAN: catatan registry REND_PCT).
Sebelum kasus dihitung, hitungan tangan tanpa tambalan dicocokkan dengan kunci.csv paketnya (semua pos laporan, dibulatkan rupiah).
Pakai: python3 -I harapan_rute.py   (mencetak blok HARAPAN untuk ditempel)"""
import csv, math, sys
from fractions import Fraction as F

SK3, SK1 = '/home/claude/skenario_prd03/hitung.py', '/home/claude/skenario_prd01/hitung.py'
KU3, KU1 = '/home/claude/backtest/PRD-03/kunci.csv', '/home/claude/backtest/PRD-01/kunci.csv'


def jalan(path, tambal=(), lompat=()):
    t = open(path, encoding='utf-8').read()
    for lama, baru in tambal:
        assert t.count(lama) == 1, (path, lama[:60])
        t = t.replace(lama, baru)
    ns = {'__name__': 'harapan', 'LOMPAT': set(lompat)}
    exec(compile(t, path, 'exec'), ns)
    return ns


def cocok_kunci(ns, kunci):
    rnd, R, T = ns['rnd'], ns['R'], ns['T']
    peta = {'L1.15.PENDAPATAN': 'pend', 'L1.15.HPP': 'hpp', 'L1.15.LSP': 'lsp', 'L1.15.LABA_BERSIH': 'lb', 'L1.15.KAS': 'kas',
            'L1.15.TOTAL_ASET': 'aset', 'L1.15.EKUITAS': 'ek'}
    n = ok = 0
    for r in csv.DictReader(open(kunci, encoding='utf-8')):
        if r['pos'] in peta:
            n += 1; ok += rnd(R[r['periode']][peta[r['pos']]]) == int(r['nilai'])
    assert n and ok == n, (kunci, ok, n)
    return ok


# ---------- PRD-03 (E2): rute di alur unit dan bahan adonan
T3 = [("""        in_kemas = prod / (1 - REJ_KEMAS[p])
        in_oven = in_kemas / (1 - REJ_OVEN[p])
        units_in = {'campur': in_oven, 'oven': in_oven, 'kemas': in_kemas}
        units_out = {'campur': in_oven, 'oven': in_kemas, 'kemas': prod}
""", """        lk, lo, lc = ((p, s) in LOMPAT for s in ('kemas', 'oven', 'campur'))
        in_kemas = prod if lk else prod / (1 - REJ_KEMAS[p])
        in_oven = in_kemas if lo else in_kemas / (1 - REJ_OVEN[p])
        units_in = {'campur': F(0) if lc else in_oven, 'oven': F(0) if lo else in_oven, 'kemas': F(0) if lk else in_kemas}
        units_out = {'campur': F(0) if lc else in_oven, 'oven': F(0) if lo else in_kemas, 'kemas': F(0) if lk else prod}
"""), ("nxt=nxt, uin=units_in, uout=units_out, reject=in_oven - prod)", "nxt=nxt, uin=units_in, uout=units_out, reject=in_oven - prod, rantai=in_oven)"),
      ("        return r['uin']['campur'] * pu * (1 - (TRIM[p] + RWK[p])) * sel", "        return r['rantai'] * pu * (1 - (TRIM[p] + RWK[p])) * sel")]

# ---------- PRD-01 (E3): rute di alur massa dan bahan masuk
T1 = [("""        for s in reversed(S):      # dari hilir ke hulu: masuk = keluar / rendemen
            uout[s] = x
""", """        for s in reversed(S):      # dari hilir ke hulu: masuk = keluar / rendemen
            if (p, s) in LOMPAT: uout[s] = uin[s] = F(0); continue
            uout[s] = x
"""), ("nxt=nxt, uin=uin, uout=uout, ik=ik, susut=susut)", "nxt=nxt, uin=uin, uout=uout, ik=ik, susut=susut, rantai=x)"),
      ("    masuk = r['uin'][S[0]]\n", "    masuk = r['rantai']\n")]
REND_KOSONG = [("REND_KEMAS = {'pati': F('0.99'), 'tepung': F('0.98')}", "REND_KEMAS = {'pati': F(1), 'tepung': F('0.98')}"),
               ("REND_PERSIAPAN = {'pati': F('0.90'), 'tepung': F('0.85')}", "REND_PERSIAPAN = {'pati': F('0.90'), 'tepung': F(1)}")]

f = lambda v: float(v)
H = {}
b3 = jalan(SK3, T3); b1 = jalan(SK1, T1)
H['_cocok_kunci'] = [cocok_kunci(jalan(SK3), KU3), cocok_kunci(b3, KU3), cocok_kunci(jalan(SK1), KU1), cocok_kunci(b1, KU1)]


def ambil_e2(ns, prod_uji):
    T, P, S, PR, CAP, CO, R, SD, IUPAH = (ns[k] for k in 'T P S PR CAP CO R SD IUPAH'.split())
    o = {}
    for p in P:
        for s in S:
            o[f'INPUT_STASIUN|p={p}|s={s}'] = [f(PR[t][p]['uin'][s]) for t in T]
            o[f'OUTPUT_STASIUN|p={p}|s={s}'] = [f(PR[t][p]['uout'][s]) for t in T]
        o[f'INPUT_UNIT|p={p}'] = [f(PR[t][p]['rantai']) for t in T]
        o[f'JAM_MESIN_P|p={p}'] = [f(CAP[t]['jm_p'][p]) for t in T]
        o[f'JAM_ORANG_P|p={p}'] = [f(CAP[t]['jo_p'][p]) for t in T]
        o[f'UPAH_VAR_PRODUK|p={p}'] = [f(CO[t][p]['upah']['bor'] + CO[t][p]['upah']['har']) for t in T]
        o[f'ENERGI|p={p}'] = [f(CO[t][p]['en']['tot']) for t in T]
        o[f'PDPT_GRADE2|p={p}'] = [f(R[t]['kw'][p]) for t in T]
        for k in ('hpp', 'cpp', 'fg1', 'biaya'):
            o[{'hpp': 'HPP', 'cpp': 'HPP_UNIT', 'fg1': 'SALDO_JADI', 'biaya': 'BIAYA_PROD'}[k] + f'|p={p}'] = [f(CO[t][p][k]) for t in T]
    for s in S:
        o[f'JAM_MESIN|s={s}'] = [f(CAP[t]['jm_s'][s]) for t in T]
        o[f'CEK_KAP_UNIT|s={s}'] = [f(min(F(0), -sum(PR[t][p]['uin'][s] for p in P))) for t in T]   # kapasitas per jam kosong
    o['UPAH_VARIABEL'] = [f(SD[t]['LANGSUNG']['harian'] + SD[t]['LANGSUNG']['borong']) for t in T]
    o['IDLE'] = [f(CO[t]['_']['idle']) for t in T]
    o['FAKTOR_SERAP'] = [f(CAP[t]['fs']) for t in T]
    for k, i in (('pend', 'L1.15.PENDAPATAN'), ('hpp', 'L1.15.HPP'), ('lsp', 'L1.15.LSP'), ('lb', 'L1.15.LABA_BERSIH'), ('kas', 'L1.15.KAS')):
        o[i] = [f(R[t][k]) for t in T]
    return o


def ambil_e3(ns, kap=None):
    T, P, S, B, PR, CAP, CO, R, SD, IK, KREDIT = (ns[k] for k in 'T P S B PR CAP CO R SD IK KREDIT'.split())
    o = {}
    for p in P:
        for s in S:
            o[f'INPUT_STASIUN|p={p}|s={s}'] = [f(PR[t][p]['uin'][s]) for t in T]
            o[f'OUTPUT_STASIUN|p={p}|s={s}'] = [f(PR[t][p]['uout'][s]) for t in T]
            o[f'SUSUT_UNIT|p={p}|s={s}'] = [f(PR[t][p]['susut'][s]) for t in T]
            lewat = (p, s) not in ns['LOMPAT']
            rend = ns['REND'][p][s] if lewat else F(1)
            koef = {'persiapan bahan': ns['KOEF_LIMBAH'][p], 'proses utama': ns['KOEF_AMPAS'][p]}.get(s, F(0))
            o[f'REND_EF|p={p}|s={s}'] = [f(rend)] * len(T)
            o[f'CEK_REND|p={p}|s={s}'] = [f(min(F(0), 1 - rend - koef) if lewat else F(0))] * len(T)
        o[f'INPUT_UNIT|p={p}'] = [f(PR[t][p]['rantai']) for t in T]
        o[f'JAM_MESIN_P|p={p}'] = [f(CAP[t]['jm_p'][p]) for t in T]
        o[f'JAM_ORANG_P|p={p}'] = [f(CAP[t]['jo_p'][p]) for t in T]
        o[f'ENERGI|p={p}'] = [f(CO[t][p]['en']['tot']) for t in T]
        o[f'KREDIT_IKUTAN|p={p}'] = [f(KREDIT[t][p]) for t in T]
        o[f'UPAH_PRODUK|p={p}'] = [f(CO[t][p]['upah']) for t in T]
        for k in ('hpp', 'cpp', 'fg1'):
            o[{'hpp': 'HPP', 'cpp': 'HPP_UNIT', 'fg1': 'SALDO_JADI'}[k] + f'|p={p}'] = [f(CO[t][p][k]) for t in T]
    for s in S:
        o[f'JAM_MESIN|s={s}'] = [f(CAP[t]['jm_s'][s]) for t in T]
        o[f'SHIFT_AKTIF|s={s}'] = [f(CAP[t]['shift'][s]) for t in T]
        o[f'BIAYA_SHIFT|s={s}'] = [f(CAP[t]['biaya_shift'][s]) for t in T]
        o[f'CEK_KAP_UNIT|s={s}'] = [f(min(F(0), (CAP[t]['efektif'][s] * kap.get(s, 0) if kap else 0) - sum(PR[t][p]['uin'][s] for p in P))) for t in T]
    for b in B:
        o[f'VOL_IKUTAN|b={b}'] = [f(IK[t][b]['bentuk']) for t in T]
    o['UPAH_VARIABEL'] = [f(SD[t]['LANGSUNG']['harian'] + SD[t]['LANGSUNG']['borong']) for t in T]
    o['IDLE'] = [f(CO[t]['_']['idle']) for t in T]
    for k, i in (('pend', 'L1.15.PENDAPATAN'), ('hpp', 'L1.15.HPP'), ('lsp', 'L1.15.LSP'), ('lb', 'L1.15.LABA_BERSIH'), ('kas', 'L1.15.KAS')):
        o[i] = [f(R[t][k]) for t in T]
    return o


# kasus E2: makanan ringan goreng tidak melewati kemas (stasiun borongan, reject 3%)
H['E2_KEMAS'] = ambil_e2(jalan(SK3, T3, {('makanan ringan goreng', 'kemas')}), 'makanan ringan goreng')
H['E2_DASAR'] = ambil_e2(b3, None)
# kasus E2: roti tawar tidak melewati campur (stasiun pertama, tanpa reject): unit masuk rantai tetap, bahan adonan tetap
H['E2_CAMPUR'] = ambil_e2(jalan(SK3, T3, {('roti tawar', 'campur')}), 'roti tawar')
# kasus E3: tepung tidak melalui kemas (tahap borongan, rendemen 0,98)
H['E3_KEMAS'] = ambil_e3(jalan(SK1, T1, {('tepung', 'kemas')}))
H['E3_DASAR'] = ambil_e3(b1)
# kasus E3: pati tidak melalui persiapan bahan (tahap pertama; bahan masuk memakai unit masuk rantai)
H['E3_PERSIAPAN'] = ambil_e3(jalan(SK1, T1, {('pati', 'persiapan bahan')}))
# kasus E3: rendemen kemas pati dan rendemen persiapan tepung kosong = penuh (produk tetap melalui tahap itu)
# rendemen kemas pati kosong = penuh (produk tetap melalui kemas)
H['E3_REND_KOSONG'] = ambil_e3(jalan(SK1, T1 + REND_KOSONG))
# kasus E3: kapasitas per jam proses utama diisi; Februari membuka shift tambahan (KUNCI)
ns = b1; T = ns['T']
kap = {}
for t in T:
    i_ = sum(ns['PR'][t][p]['uin']['proses utama'] for p in ns['P'])
    kap[t] = (f(i_ / ns['CAP'][t]['avail']['proses utama']), f(i_ / ns['CAP'][t]['efektif']['proses utama']))
H['_kap_jam_perlu'] = kap
KAPJ = 800                                # kg per jam: Jan dan Mar cukup di shift dasar; Feb kurang di shift dasar, cukup dengan shift tambahan (lihat _kap_jam_perlu)
H['KAP_JAM_PROSES'] = KAPJ
H['E3_KAP'] = {k: v for k, v in ambil_e3(b1, {'proses utama': F(KAPJ)}).items() if k.startswith('CEK_KAP_UNIT') or k.startswith('SHIFT_AKTIF')}
H['E3_KAP_DASAR_SAJA'] = [f(min(F(0), ns['CAP'][t]['avail']['proses utama'] * KAPJ - sum(ns['PR'][t][p]['uin']['proses utama'] for p in ns['P']))) for t in T]

print('HARAPAN = ' + repr(H).replace('], ', '],\n  '))
