"""Periksa kalimat lapis umum yang disesuaikan untuk PRD-59 (K-40, K-41, K-44, K-52, K-61, K-66, K-80, K-81, K-90 sampai K-96,
K-100 sampai K-103) terhadap keluaran mesin lama /tmp/p59; angka engine diambil dari mesin. Mesin tidak dijalankan."""
import csv, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/p59'
s = {}
for r in csv.DictReader(open(OUT + '/hasil.csv', encoding='utf-8')):
    try: s[(r['id'], r['indeks'], r['periode'])] = float(r['nilai'])
    except ValueError: pass
g = lambda i, ix='', t='': s.get((i, ix, t), 0.0)
def jml(t, ids, akhir=''):
    return sum(v for (i, ix, p), v in s.items() if p == t and i in ids and ix.endswith(akhir))
C = ['kebun tanam sendiri', 'pabrik pulp dan pembeli chip', 'pabrik chip sendiri', 'pembeli log pihak ketiga']
INT = {'kebun tanam sendiri', 'pabrik chip sendiri'}
kena = {'pabrik pulp dan pembeli chip': 1, 'pembeli log pihak ketiga': 1}
dso = {'pabrik pulp dan pembeli chip': 30, 'pembeli log pihak ketiga': 14}
kirim = {'pabrik pulp dan pembeli chip': 65000, 'pembeli log pihak ketiga': 15000}
HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
bad = 0
def cek(n, x, y):
    global bad
    if abs(x - y) > 1e-6 * max(1, abs(y)): bad += 1; print('BEDA', n, x, y)
for t in HK:
    neto = {c: jml(t, ('L2.E3.PDPT_NETO', 'L2.E4.PDPT_NETO'), 'c=' + c) for c in C}
    vol = {c: jml(t, ('L2.E3.VOL_JUAL_BP', 'L2.E4.VOL_JUAL_BP'), 'c=' + c) for c in C}
    internal = g('L2.E3.IF_PDPT_INTERNAL', '', t) + g('L2.E4.IF_PDPT_INTERNAL', '', t)
    cek('internal = neto kanal internal ' + t, internal, neto['kebun tanam sendiri'] + neto['pabrik chip sendiri'])
    dasar = {c: 0 if c in INT else neto[c] for c in C}
    samp = g('L2.E3.IF_PDPT_SAMPINGAN', '', t) + g('L2.E4.IF_PDPT_SAMPINGAN', '', t)
    cek('PENDAPATAN ' + t, sum(neto.values()) + samp - internal, g('L1.15.PENDAPATAN', '', t))
    hpp = g('L2.E3.IF_HPP', '', t) + g('L2.E4.IF_HPP', '', t)
    cek('HPP ' + t, hpp - internal, g('L1.15.HPP', '', t))
    cek('PPN_KELUARAN ' + t, (sum(dasar[c] * kena.get(c, 0) for c in C) + samp) * 0.11, g('L1.13.PPN_KELUARAN', '', t))
    k = {c: vol[c] * kirim.get(c, 0) for c in C}
    cek('KIRIM ' + t, sum(k.values()), sum(g('L1.8.KIRIM', 'c=' + c, t) for c in C))
    cek('KOMISI ' + t, neto['pembeli log pihak ketiga'] * 0.01, sum(g('L1.8.KOMISI', 'c=' + c, t) for c in C))
    for c in C: cek('PIUTANG ' + c + t, dasar[c] * (1 + kena.get(c, 0) * 0.11) * dso.get(c, 0) / HK[t], g('L1.14.PIUTANG', 'c=' + c, t))
    beli = g('L2.E3.IF_BELI', '', t) + g('L2.E4.IF_BELI', '', t) - internal
    cek('beli bersih = beli luar ' + t, beli, jml(t, ('L2.E3.BELI_RP',)) - g('L2.E3.BELI_RP', 'm=kayu bulat kebun sendiri', t)
        + jml(t, ('L2.E4.BELI_RP',)) + jml(t, ('L2.E4.BELI_MASUK',)) - g('L2.E3.IF_PDPT_INTERNAL', '', t))
    ovh = g('L2.E3.IF_OVH_TUNAI', '', t) + g('L2.E4.IF_OVH_TUNAI', '', t)
    ga = g('L1.10.TOTAL_TUNAI', '', t)
    bj = g('L2.E3.IF_BEBAN_JUAL_ENGINE', '', t) + g('L2.E4.IF_BEBAN_JUAL_ENGINE', '', t)
    dbl = ga + ovh + sum(k.values()) + g('L1.8.PROMOSI', '', t) + bj
    cek('DASAR_BELI_LAIN ' + t, dbl, g('L1.13.DASAR_BELI_LAIN', '', t))
    capex = jml(t, ('L1.11.CAPEX',)); capex_lain = g('L2.E3.CAPEX_ASET_LAIN', '', t)
    cek('PPN_MASUKAN ' + t, (beli + dbl + capex + capex_lain) * 0.11 * 0.6, g('L1.13.PPN_MASUKAN', '', t))
    cek('UTANG_BAHAN ' + t, beli * (1 + 0.11 * 0.6) * 30 / HK[t], g('L1.14.UTANG_BAHAN', '', t))
    cek('UTANG_LAIN ' + t, dbl * (1 + 0.11 * 0.6) * 20 / HK[t], g('L1.14.UTANG_LAIN', '', t))
    cek('AKRUAL ' + t, (ga + ovh) * 5 / HK[t], g('L1.12.AKRUAL', '', t))
    cek('UPAH_HARIAN ' + t, g('L2.E3.UPAH_VARIABEL', '', t) + jml(t, ('L2.E3.BIAYA_SHIFT',)) + g('L2.E4.UPAH_VARIABEL', '', t), g('L1.9.UPAH_HARIAN', 'k=LANGSUNG', t))
    cek('LAIN ' + t, jml(t, ('L1.11.LABA_JUAL',)) + g('L1.15.LAIN_LAIN', '', t) + jml(t, ('L2.E4.UBAH_NW',)), g('L1.15.LAIN', '', t))
    cek('PENY_TOTAL ' + t, jml(t, ('L1.11.PENY',)) + jml(t, ('L1.12.PENY_ROU',)) + g('L2.E3.DEPLESI_ASET_LAIN', '', t), g('L1.15.PENY_TOTAL', '', t))
    cek('aset ops lain = bio ' + t, jml(t, ('L2.E4.BIO_BIAYA', 'L2.E4.ADJ_NW')), g('L2.IF.ASET_OPS_LAIN', '', t))
    cek('liab ops lain = royalti ' + t, g('L2.E3.SALDO_UTANG_ROYALTI', '', t), g('L2.IF.LIAB_OPS_LAIN', '', t))
    cek('aset tetap lain = jalan ' + t, g('L2.E3.SALDO_ASET_LAIN', '', t), g('L2.IF.ASET_TETAP_LAIN', '', t))
    cek('AK_INVESTASI ' + t, jml(t, ('L1.11.KAS_LEPAS',)) - capex - capex_lain, g('L1.15.AK_INVESTASI', '', t))
    cek('BEBAN_JUAL ' + t, sum(k.values()) + neto['pembeli log pihak ketiga'] * 0.01 + g('L1.8.PROMOSI', '', t) + g('L1.8.SDM_JUAL', '', t)
        + g('L1.8.PENY_JUAL', '', t) + g('L1.14.CKPN_BEBAN', '', t) + bj, g('L1.15.BEBAN_JUAL', '', t))
    print(t, 'PENDAPATAN', round(g('L1.15.PENDAPATAN', '', t)), 'LABA_BERSIH', round(g('L1.15.LABA_BERSIH', '', t)), 'SALDO_PPN', round(g('L1.13.SALDO_PPN', '', t)),
          'UTANG_PPH', round(g('L1.13.UTANG_PPH', '', t)), 'KAS', round(g('L1.15.KAS', '', t)), 'REVOLVER', round(g('L1.12.PINJAMAN', 'f=rekening koran', t)))
print('beda', bad)
