# Menulis kunci.csv dan kunci_rinci.csv OPS-76 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops76/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import hashlib

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v)
AKUN_ALL = {}
for i, t in enumerate(T):
    x = R[t]; x5 = R5[t]; x10 = R10[t]; c5 = CO5[t]; c10 = CO10[t]
    rev5 = x5['rev'].values()
    flows = {
        'ppn_k': x['ppn_k'], 'setor': x['setor'], 'ppn_m': x['ppn_m'], 'pph': x['pph'], 'pph25': x['pph25'], 'pph29': x['pph29'],
        'PENJUALAN': -sum(r_['kot'] for r_ in rev5), 'POTONGAN': sum(r_['pot'] for r_ in rev5) + sum(x5['amort_ins'].values()),
        'KLAIM': sum(r_['kl'] for r_ in rev5),
        'K14_PDPT_LANGGANAN': -sum(x10['tetap'].values()), 'K14_PDPT_PEMAKAIAN': -sum(x10['pakai'].values()),
        'K14_PDPT_PERANGKAT': -sum(x10['pdpt_dev'].values()), 'K14_PDPT_AKTIVASI': -sum(x10['akt_pdpt'].values()),
        'K14_PDPT_KEDALUWARSA': -sum(x10['kdl'].values()), 'K14_POT_DISKON': sum(x10['diskon'].values()),
        'K14_POT_SLA': sum(x10['sla'].values()), 'K14_POT_BUNDEL': sum(x10['real'].values()),
        'ENERGI': c5['energi'],
        'K5_OPS_LISTRIK': c5['pool'][G5[3]] + c5['gerak'][G5[3]], 'K5_OPS_AIR': c5['pool'][G5[4]] + c5['gerak'][G5[4]],
        'K5_OPS_PEML_ALAT': c5['pool'][G5[5]] + c5['gerak'][G5[5]], 'K5_OPS_PEML_BANG': c5['pool'][G5[6]],
        'K5_OPS_KEBERSIHAN': c5['pool'][G5[7]], 'K5_OPS_MUTU': c5['pool'][G5[8]], 'K5_OPS_ASURANSI': c5['pool'][G5[9]],
        'K17_BEBAN_AMORT_HAK': sum(x5['amort_hak'].values()), 'K17_BEBAN_BAGI_HASIL': sum(x5['bagi'].values()),
        'K17_BEBAN_AKRESI_LIAB': sum(x5['akresi'].values()), 'JUAL_KHUSUS': x['jual_khusus'],
        'K14_HPP_PEMAKAIAN': sum(c10['biaya_o'].values()), 'K14_HPP_DUKUNGAN': sum(c10['dukung'].values()),
        'K14_HPP_PASOKAN': c10['pasokan'], 'K14_HPP_PERANGKAT': c10['hpp_dev'], 'K14_PENY_PERANGKAT': c10['peny_dev'],
        'K14_AMORT_PL': c10['am_pl'], 'K14_HPP_PUNGUTAN': sum(c10['pung_o'].values()), 'K14_BEBAN_GARANSI': sum(c10['gar_beban'].values()),
        'K14_HPP_RUGI': c10['rug_tambah'], 'K14_OVH_PUSAT_DATA': c10['pool'][G10[4]] + c10['gerak'][G10[4]],
        'K14_OVH_PEML_PLATFORM': c10['pool'][G10[6]] + c10['gerak'][G10[6]], 'K14_OVH_KEAMANAN': c10['pool'][G10[5]],
        'K14_OVH_ASURANSI': c10['pool'][G10[7]], 'K14_KOMISI_AMORT': c10['kom_am'], 'K14_KOMISI_PERP': c10['kom_perp'],
        'IDLE': c5['idle'] + c10['idle'], 'UPAH_HARIAN': SD[t]['LANGSUNG']['borong'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K), 'BPJS_JP': sum(SD[t][k]['jp'] for k in K),
        'IMBALAN': x['imbal'], 'PROMOSI': x['promosi'], 'CKPN_BEBAN': x['bck'], 'JASA_MANAJEMEN': x['bersama'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -(x['lain_in'] + x['dep_potong']), 'PROVISI_BEBAN': x['prov_beban'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_tangguh'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'LISTING': x['listing'], 'VARIANS': 0, 'HPP': BH[t]['use_rp'], 'PPH_FINAL': 0,   # HPP, revisi 11: pemakaian suku cadang kedua tipe (K-24, K-27)
        'SELISIH_KURS': 0, 'DERIVATIF_LR': 0, 'K5_PDPT_LAYANAN': 0, 'K14_PDPT_KOMPENSASI': 0, 'K14_PDPT_LISENSI': 0,
        'K14_PDPT_PEMELIHARAAN': 0, 'K14_BEBAN_RD': -0 + c10['rd'], 'K14_HPP_KARTU': 0, 'K22_HPP_SEWA_SITUS': 0, 'K22_HPP_FREKUENSI': 0,
        'K17_PDPT_KONSTRUKSI': 0, 'K17_PDPT_KOMPENSASI': 0, 'K17_PDPT_BUNGA_EFEKTIF': 0, 'K17_BEBAN_KONSTRUKSI': 0,
        'K17_BEBAN_PEML_PERIODIK': 0, 'K17_BEBAN_LAYANAN_BAYAR': 0, 'K17_BEBAN_AMORT_KONTEN': 0, 'K17_BEBAN_TURUN_KONTEN': 0,
        'K17_BEBAN_AKRESI_PROVISI': 0, 'K17_BEBAN_DENDA': 0,
        'beli_rp': BH[t]['beli_rp'], 'lb': x['lb']}         # dua terakhir hanya untuk kontrol, bukan akun
    for id_ in GA_IDS: flows[ga_akun(id_)] = x['ga'][id_]
    for k_, v in flows.items(): acc(k_, v)
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguh'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    # akun neraca: saldo akhir; debit positif, kredit negatif (pola tb_awal.csv dan kunci OPS-40)
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'UM_BELI': g('L1.14.UM_PEMASOK', t), 'PPH25': cum['pph25'], 'PPN_MASUK': cum['ppn_m'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
        'UM_JUAL': -(sum(x5['muka'].values()) + sum(g('L1.14.UM_PELANGGAN', t, c=c) for c in C)),
        'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'ASET_PAJAK_TANGGUHAN': x['dta'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPH': -(s0('L1.13.UTANG_PPH') + cum['pph'] - cum['pph29']),
        'UTANG_PPN': -(s0('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']),
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'], 'UTANG_PPH_FINAL': 0, 'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0, 'PIUTANG_TALANGAN': 0,
        'PERS_BAHAN': BH[t]['ev'],
        'K5_JAMINAN': -sum(x5['dep'].values()), 'K5_UTANG_PUNGUT': -sum(x5['pung_s'].values()),
        'K5_ASET_KONTRAK': sum(x5['ak'].values()), 'K5_INSENTIF_TANGGUH': sum(x5['ins'].values()),
        'K5_ASET_SEWA_GL': sum(x5['sewagl'].values()), 'K5_PROP_INV': x5['prop'],
        'K17_HAK_KONSESI': sum(x5['hak'].values()), 'K17_LIAB_KONSESI': -sum(x5['lk'].values()),
        'K17_UTANG_PEMBERI': -sum(x5['ubagi'].values()), 'K17_PIUT_KONSESI': 0, 'K17_PIUT_KOMPENSASI': 0, 'K17_ASET_KONTEN': 0,
        'K17_UTANG_KONTRAKTOR': 0, 'K17_PROVISI_PEML': 0,
        'K14_PERS_PERANGKAT': sum(DV[t][vv]['ev'] for vv in DEV), 'K14_ASET_PERANGKAT': sum(DV[t][vv]['nb'] for vv in DEV),
        'K14_ASET_PL_DEV': c10['pl_dev'], 'K14_ASET_PL_SIAP': c10['pl_siap'], 'K14_ASET_KOMISI': sum(x10['kom'].values()),
        'K14_ASET_BELUM_TAGIH': sum(x10['blm'].values()), 'K14_ASET_BUNDEL': sum(x10['bundel'].values()),
        'K14_LIAB_MUKA': -sum(x10['muka'].values()), 'K14_LIAB_AKTIVASI': -sum(x10['aktv'].values()),
        'K14_UTANG_PUNGUTAN': -x10['upung'], 'K14_PROVISI_GARANSI': -c10['gar'], 'K14_PROVISI_RUGI': -c10['prug']}
    # akun laba rugi: kumulatif sejak Januari
    for k_ in flows:
        if k_ not in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29', 'beli_rp', 'lb'): akun[k_] = cum[k_]
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    # TB lengkap harus nol, kecuali beban menganggur yang dicatat di samping akun sifat (O.3)
    sl_tb = -(s0('L1.13.SALDO_LABA') - sum(g('L1.13.DIVIDEN', tj) for tj in T[:i + 1]))
    tb_sum = sum(F(v) for v in akun.values()) + sl_tb
    assert tb_sum - cum['IDLE'] == 0, (t, float(tb_sum - cum['IDLE']))
    # O.3 (revisi 11): akun neraca nol (saldo laba sudah memuat laba berjalan); akun laba rugi = - laba bersih kumulatif + IDLE
    jns = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    assert set(jns) - set(akun) == {'SALDO_LABA', 'KAPITALISASI_BIAYA', 'KAPITALISASI_BUNGA', 'ELIMINASI', 'MAP'}, set(jns) ^ set(akun)
    assert sum(F(v) for k_, v in akun.items() if jns[k_] in ('aset', 'liabilitas', 'ekuitas')) - x['sl'] == 0, t
    assert sum(F(v) for k_, v in akun.items() if jns[k_] in ('beban', 'pendapatan')) == -cum['lb'] + cum['IDLE'], t
    assert akun['HPP'] == BH[T[0]]['sv'] + cum['beli_rp'] - BH[t]['ev'], t      # pembanding: saldo awal + pembelian - saldo akhir
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    AKUN_ALL[t] = akun
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    v5 = V5[t]; x5 = R5[t]; c5 = CO5[t]; v10 = V10[t]; x10 = R10[t]; c10 = CO10[t]
    for tp in TP: kr('L2.E5.KAP_BULAN', ix(t=tp), t, v5['kap'][tp])
    for tp in TP:
        for c in C: kr('L2.E5.TAGIH', ix(t=tp, c=c), t, v5['tagih'][(tp, c)])
    for tp in TP:
        for c in C: kr('L2.E5.PDPT_NETO', ix(t=tp, c=c), t, x5['rev'][(tp, c)]['neto'])
    for id_, d in [('L2.E5.INSENTIF_AMORT', x5['amort_ins']), ('L2.E5.PDPT_NETO_KANAL', x5['neto_c']), ('L2.E5.SELISIH_SEWA', x5['selisih']),
                   ('L2.E5.PUNGUT', x5['pungut']), ('L2.E5.DIAKUI_MUKA', x5['diakui']), ('L2.E5.SALDO_MUKA', x5['muka']),
                   ('L2.E5.ASET_KONTRAK', x5['ak'])]:
        for c in C: kr(id_, ix(c=c), t, d[c])
    kr('L2.E5.HARGA_RATA', ix(m=SC), t, BH[t]['avg']); kr('L2.E5.BELI_RP', ix(m=SC), t, BH[t]['beli_rp'])
    kr('L2.E5.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['borong'])
    for tp in TP: kr('L2.E5.UPAH_T', ix(t=tp), t, c5['upah'][tp])
    kr('L2.E5.FAKTOR_SERAP', '', t, v5['fs']); kr('L2.E5.IDLE', '', t, c5['idle'])
    for tp in TP: kr('L2.E5.OVH_T', ix(t=tp), t, c5['ovh'][tp])
    for tp in TP: kr('L2.E5.HPP_T', ix(t=tp), t, c5['hpp_t'][tp])
    for o in KON: kr('L2.E5.AMORT_HAK', ix(o=o), t, x5['amort_hak'][o])
    for o in KON: kr('L2.E5.SALDO_LIAB_KONS', ix(o=o), t, x5['lk'][o])
    for o in KON: kr('L2.E5.BAGI_HASIL', ix(o=o), t, x5['bagi'][o])
    kr('L2.E5.IF_PDPT_INTERNAL', '', t, x5['internal'])
    for id_, d in [('L2.E10.PEL_TAGIH', v10['tagih_pel']), ('L2.E10.PDPT_PAKAI', x10['pakai']), ('L2.E10.PDPT_PERANGKAT', x10['pdpt_dev']),
                   ('L2.E10.ASET_BUNDEL', x10['bundel']), ('L2.E10.TERIMA_MUKA', x10['kas_muka']), ('L2.E10.SALDO_MUKA', x10['muka']),
                   ('L2.E10.ASET_BELUM_TAGIH', x10['blm']), ('L2.E10.PDPT_NETO', x10['neto']), ('L2.E10.TAGIH', x10['tagih']),
                   ('L2.E10.ASET_KOMISI', x10['kom']), ('L2.E10.PUNGUTAN', x10['pung'])]:
        for o in PK:
            for c in C: kr(id_, ix(o=o, c=c), t, d[(o, c)])
    for vv in DEV: kr('L2.E10.HPP_PERANGKAT', ix(v=vv), t, DV[t][vv]['hpp'])
    for vv in DEV: kr('L2.E10.ASET_PERANGKAT', ix(v=vv), t, DV[t][vv]['nb'])
    for o in PK: kr('L2.E10.BIAYA_PAKAI_O', ix(o=o), t, c10['biaya_o'][o])
    kr('L2.E10.FAKTOR_SERAP', '', t, c10['fs']); kr('L2.E10.IDLE', '', t, c10['idle'])
    for o in PK: kr('L2.E10.OVH_PLAN', ix(o=o), t, c10['ovh'][o])
    for o in PK: kr('L2.E10.HPP_O', ix(o=o), t, c10['hpp_o'][o])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for r in rd(MAS + '/isian.csv'):
    assert r['id'] in di, r['id']
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for r in rd(MAS + '/saldo_awal.csv'):
    assert r['id'] in ps or r['id'] in di, r['id']
nps = [r['id'] for r in rd(MAS + '/saldo_awal.csv') if r['id'] not in ps]
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(a['dimensi'], a['anggota']) for a in ANG}
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d, nm = kv.split('=', 1); assert (d, nm) in angset, (id_, kv)
assert len({(r[0], r[1], r[2]) for r in KR}) == len(KR) and len({(r[0], r[1]) for r in KU}) == len(KU)
# tb awal selaras dengan akun kunci pada saldo pembuka (diperiksa dengan rumus akun yang sama)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
nak = len(AKUN_ALL[T[0]])
print('kunci.csv', len(KU), f'baris ({len(pl)} pos laporan x 3 + {nak} akun x 3)', '| kunci_rinci.csv', len(KR), 'baris, id', len(krid))
print('id saldo_awal di luar POS-SALDO (ada di DAFTAR-INPUT):', sorted(set(nps)))
print('md5 kunci.csv', md5(OUT + '/kunci.csv')); print('md5 kunci_rinci.csv', md5(OUT + '/kunci_rinci.csv'))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; TB: akun neraca nol, akun laba rugi = - laba bersih kumulatif + IDLE')
