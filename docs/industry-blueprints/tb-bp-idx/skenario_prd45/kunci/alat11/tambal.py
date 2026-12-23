# Menyisipkan akun BIAYA_DISERAP dan kontrol TB (revisi 11) ke skrip kunci empat paket. Dijalankan sekali atas salinan lama10.
H = '/home/claude/skenario_%s/kunci/'
FUNGSI = '''
# ---------------------------------------------------------------- revisi 11: BIAYA_DISERAP dan kontrol TB (O.2)
JENIS_AKUN = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
KTRL = {'lb': F(0), 'teks': []}
def biaya_diserap(t):
    """Biaya konversi bulan t: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), semua produk E3."""
    v = sum(CO[t][p]['upah'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P)
    c = CO[t]['_']
    silang = @LGS@ + sum(CO[t][p]['en']['tot'] for p in P) + sum(c['pool'].values()) + c['gerak_tot'] - c['idle']
    assert v == silang, (t, v, silang)
    return v
def kontrol_tb(t, akun):
    """Kontrol O.2 dalam pecahan penuh. Akun ekuitas yang tidak ditulis di kunci ditambahkan hanya di sini."""
    a = dict(akun)
    a.setdefault('SALDO_LABA', -R[t]['sl']); a.setdefault('AKUM_OCI', -R[t].get('@OCI@', F(0)))
    KTRL['lb'] += R[t]['lb']
    ner = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr_ = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('pendapatan', 'beban'))
    assert all(F(v) == 0 for k_, v in a.items() if JENIS_AKUN[k_] not in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'))
    sel = lr_ + KTRL['lb'] - F(a['IDLE'])
    KTRL['teks'].append(f"kontrol TB {t}: neraca {ner} | laba rugi {rnd(lr_)} = -laba kum {rnd(KTRL['lb'])} + IDLE {rnd(a['IDLE'])}, selisih {sel} | BIAYA_DISERAP kum {rnd(a['BIAYA_DISERAP'])}")
    assert ner == 0 and sel == 0, KTRL['teks'][-1]
'''
MD = '''
# revisi 11: akun BIAYA_DISERAP
KU11 = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
@W@('## @NO@. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)')
@W@()
@W@('Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk @LINGKUP@. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.')
@W@()
@W@('| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |')
@W@('|---|---|---|---|---|---|---|')
for t in T:
    k11 = [sum(CO[t][p]['upah'] for p in P), sum(CO[t][p]['en']['tot'] for p in P), sum(CO[t][p]['ovh_alok'] for p in P), sum(CO[t][p]['ovh_gerak'] for p in P)]
    @W@('| ' + ' | '.join([t] + [fmt(v_) for v_ in k11] + [fmt(sum(k11)), fmt(KU11[('AKUN:BIAYA_DISERAP', t)], 0)]) + ' |')
@W@()
@W@('Pemeriksaan silang: biaya SDM kelompok LANGSUNG@PORSI@ + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur@E3@.')
@W@()
@W@('| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |')
@W@('|---|---|---|---|---|---|---|')
for t in T:
    c11 = CO[t]['_']
    s11 = [@LGS@, sum(CO[t][p]['en']['tot'] for p in P), sum(c11['pool'].values()), c11['gerak_tot'], c11['idle']]
    @W@('| ' + ' | '.join([t] + [fmt(v_) for v_ in s11] + [fmt(sum(s11[:4]) - s11[4])]) + ' |')
@W@()
@W@('Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan.@SL@ Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.')
@W@()
'''
SLT = ' Akun %s tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan).'
CFG = {
 'prd45': dict(lgs="SD[t]['LANGSUNG']['tot'] * PORSI_B[t]", oci='oci_ak', cum="    for k_ in arus: akun[k_] = cum['LR:' + k_]\n",
    ins=[("'PAJAK_KINI': x['pph']}\n", "'PAJAK_KINI': x['pph'],\n        'BIAYA_DISERAP': -biaya_diserap(t)}\n")], no='8', w='w', sl=SLT % '`SALDO_LABA` dan `AKUM_OCI`'),
 'prd57': dict(lgs="SD[t]['LANGSUNG']['tot'] * g('L2.E3.PORSI_BERSAMA', '', t)", oci='akum_oci', cum="    for k_ in GA_ID: akun[GA_AKUN[k_]] = cum['ga_' + k_]\n",
    ins=[("'bunga_sewa', 'pph',", "'bunga_sewa', 'serap11', 'pph',"), ("    for gg in G[3:]: inc[", "    inc['serap11'] = biaya_diserap(t)\n    for gg in G[3:]: inc["),
         ("    for k_ in GA_ID: akun[GA_AKUN[k_]] = cum['ga_' + k_]\n", "    for k_ in GA_ID: akun[GA_AKUN[k_]] = cum['ga_' + k_]\n    akun['BIAYA_DISERAP'] = -cum['serap11']\n")], no='6', w='w', sl=SLT % '`SALDO_LABA`'),
 'prd65': dict(lgs="SD[t]['LANGSUNG']['tot'] * v('L3.PRD65.PORSI_BERSAMA_PABRIK', t)", oci='akum_oci', cum="    for k_, val in lr.items(): akun[k_] = ac('lr_' + k_, val)\n",
    ins=[("    for id_, ak in GA_AKUN.items(): lr[ak] = x['ga'][id_]\n", "    for id_, ak in GA_AKUN.items(): lr[ak] = x['ga'][id_]\n    lr['BIAYA_DISERAP'] = -biaya_diserap(t)\n")], no='5', w='w', sl=''),
 'ops78': dict(lgs="CO[t]['_']['Lg3']", oci='akum_oci', cum=None,
    ins=[("lr[ak] = x['ga'][gid]\n", "lr[ak] = x['ga'][gid]\n    lr['BIAYA_DISERAP'] = -biaya_diserap(t)\n")], no='{n + 1}', w='L', sl=SLT % '`SALDO_LABA`'),
}
def ganti(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
for k, c in CFG.items():
    d = H % k
    s = open(d + 'lama10/tulis.py', encoding='utf-8').read()
    for a, b in c['ins']: s = ganti(s, a, b)
    fn = FUNGSI.replace('@LGS@', c['lgs']).replace('@OCI@', c['oci'])
    if k == 'prd65': fn = fn.replace("rd(OUT + '/AKUN-TB.csv')", "csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))").replace("    v = sum(CO", "    v_ = sum(CO").replace('assert v == silang, (t, v, silang)\n    return v', 'assert v_ == silang, (t, v_, silang)\n    return v_')
    s = ganti(s, "\n# ---------------------------------------------------------------- kunci.csv\n", fn + "\n# ---------------------------------------------------------------- kunci.csv\n")
    if k == 'ops78': s = ganti(s, "    for k_, v in pos.items(): KU.append", "    kontrol_tb(t, {**nr, **lrc})\n    for k_, v in pos.items(): KU.append")
    else:
        nama = 'val' if k == 'prd65' else 'v'
        s = ganti(s, f"    for k_, {nama} in pos.items(): KU.append", f"    kontrol_tb(t, akun)\n    for k_, {nama} in pos.items(): KU.append")
    s = s.rstrip('\n') + "\nfor b_ in KTRL['teks']: print(b_)\n"
    open(d + 'tulis.py', 'w', encoding='utf-8').write(s)
    m = open(d + 'lama10/kunci_md.py', encoding='utf-8').read()
    op = k == 'ops78'
    b = (MD.replace('@W@', c['w']).replace('@LGS@', c['lgs']).replace('@SL@', c['sl']).replace('@LINGKUP@', 'E3, termasuk produk jasa' if op else 'paket ini')
          .replace('@PORSI@', ' × porsi biaya bersama E3' if op else '').replace('@E3@', ' (engine E3 saja)' if op else ''))
    if k == 'prd65': b = b.replace('fmt(', 'f(')
    b = b.replace("('## @NO@.", "(f'## {n + 1}." if op else f"('## {c['no']}.")
    m = ganti(m, "open(OUT + '/KUNCI.md', 'w'", b.lstrip('\n') + "open(OUT + '/KUNCI.md', 'w'")
    open(d + 'kunci_md.py', 'w', encoding='utf-8').write(m)
