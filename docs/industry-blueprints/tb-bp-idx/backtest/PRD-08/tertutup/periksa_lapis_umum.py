"""Periksa kalimat lapis umum K-40, K-41, K-66, K-80, K-81, K-90, K-91 terhadap keluaran mesin lama /tmp/p08 (angka engine dari mesin)."""
import csv
s = {}
for r in csv.DictReader(open('/tmp/p08/hasil.csv', encoding='utf-8')):
    try: s[(r['id'], r['indeks'], r['periode'])] = float(r['nilai'])
    except ValueError: pass
g = lambda i, ix='', t='': s.get((i, ix, t), 0.0)
C = ['pembeli ekspor', 'distributor dalam negeri', 'pabrik pengolahan sendiri', 'pasar segar dan pengepul']
kena = {'pembeli ekspor': 0, 'distributor dalam negeri': 1, 'pabrik pengolahan sendiri': 0, 'pasar segar dan pengepul': 0}
dso = {'pembeli ekspor': 45, 'distributor dalam negeri': 21, 'pabrik pengolahan sendiri': 0, 'pasar segar dan pengepul': 3}
kirim = {'pembeli ekspor': 1800, 'distributor dalam negeri': 900, 'pabrik pengolahan sendiri': 0, 'pasar segar dan pengepul': 250}
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
bad = 0
def cek(n, x, y):
    global bad
    if abs(x - y) > 1e-6 * max(1, abs(y)): bad += 1; print('BEDA', n, x, y)
for t in HK:
    neto = {c: sum(v for (i, ix, p), v in s.items() if p == t and i in ('L2.E3.PDPT_NETO', 'L2.E4.PDPT_NETO') and ix.endswith('c=' + c)) for c in C}
    vol = {c: sum(v for (i, ix, p), v in s.items() if p == t and i in ('L2.E3.VOL_JUAL_BP', 'L2.E4.VOL_JUAL_BP') and ix.endswith('c=' + c)) for c in C}
    internal = g('L2.E4.IF_PDPT_INTERNAL', '', t)
    dasar = {c: neto[c] * (0 if c == 'pabrik pengolahan sendiri' else 1) for c in C}
    samp = g('L2.E3.IF_PDPT_SAMPINGAN', '', t) + g('L2.E4.IF_PDPT_SAMPINGAN', '', t)
    cek('PPN_KELUARAN ' + t, (sum(dasar[c] * kena[c] for c in C) + samp) * 0.11, g('L1.13.PPN_KELUARAN', '', t))
    k = {c: vol[c] * kirim[c] for c in C}
    cek('KIRIM ' + t, sum(k.values()), sum(g('L1.8.KIRIM', 'c=' + c, t) for c in C))
    cek('KOMISI ' + t, neto['pembeli ekspor'] * 0.01, g('L1.8.KOMISI', 'c=pembeli ekspor', t))
    for c in C: cek('PIUTANG ' + c + t, dasar[c] * (1 + kena[c] * 0.11) * dso[c] / HK[t], g('L1.14.PIUTANG', 'c=' + c, t))
    beli = g('L2.E3.IF_BELI', '', t) + g('L2.E4.IF_BELI', '', t) - internal
    cek('E3 beli sendiri = internal ' + t, g('L2.E3.BELI_RP', 'm=udang segar tambak sendiri', t) + g('L2.E3.BELI_RP', 'm=ikan segar tambak sendiri', t), internal)
    ovh = g('L2.E3.IF_OVH_TUNAI', '', t) + g('L2.E4.IF_OVH_TUNAI', '', t)
    ga = g('L1.10.TOTAL_TUNAI', '', t)
    bj = g('L2.E3.IF_BEBAN_JUAL_ENGINE', '', t)
    dbl = ga + ovh + sum(k.values()) + g('L1.8.PROMOSI', '', t) + 15000000 + bj
    cek('DASAR_BELI_LAIN ' + t, dbl, g('L1.13.DASAR_BELI_LAIN', '', t))
    capex = sum(v for (i, ix, p), v in s.items() if p == t and i == 'L1.11.CAPEX')
    cek('PPN_MASUKAN ' + t, (beli + dbl + capex) * 0.11 * 0.15, g('L1.13.PPN_MASUKAN', '', t))
    cek('UTANG_BAHAN ' + t, beli * (1 + 0.11 * 0.15) * 7 / HK[t], g('L1.14.UTANG_BAHAN', '', t))
    cek('AKRUAL ' + t, (ga + ovh) * 5 / HK[t], g('L1.12.AKRUAL', '', t))
    cek('MK_ASET bio ' + t, g('L2.E4.IF_ASET_OPS_LAIN', '', t), sum(v for (i, ix, p), v in s.items() if p == t and i == 'L2.E4.BIO_BIAYA'))
print('beda', bad)
