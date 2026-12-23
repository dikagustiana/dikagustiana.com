# Menulis kunci.csv dan kunci_rinci.csv OPS-69 dari hitung.py (hitung tangan penyusun kunci).
# masukan/ TIDAK ditulis (sudah ditetapkan); skrip ini hanya membacanya lewat hitung.py dan memeriksanya.
exec(open('/home/claude/skenario_ops69/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import hashlib

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v)
for i, t in enumerate(T):
    x = R[t]; v5 = V5[t]; c5 = CO5[t]; c10 = CO10[t]; r10 = P10[t]
    sdm = {k: sum(SD[t][kk][k] for kk in K) for k in ('gaji', 'thr', 'bon', 'kes', 'jht', 'jkk', 'jkm', 'jp', 'upah_hb')}
    rv5 = v5['rev'].values()
    S = lambda key: sum(r10[k_][key] for k_ in OC)
    for k_, v in [('ppn_k', x['ppn_k']), ('setor', x['setor']), ('ppn_m', x['ppn_m']), ('pph', x['pph']), ('pph25', x['pph25']),
                  ('pph29', x['pph29']),
                  ('PENJUALAN', -sum(r['kot'] for r in rv5)), ('POTONGAN', sum(r['pot'] for r in rv5)), ('KLAIM', sum(r['kl'] for r in rv5)),
                  ('K14_PDPT_LANGGANAN', -S('tetap')), ('K14_PDPT_PEMAKAIAN', -S('pakai')), ('K14_PDPT_PERANGKAT', -S('pdpt_dev')),
                  ('K14_PDPT_AKTIVASI', -S('pdpt_akt')), ('K14_PDPT_KEDALUWARSA', -S('kedal')), ('K14_POT_DISKON', S('diskon')),
                  ('K14_POT_SLA', S('sla')), ('K14_POT_BUNDEL', S('realisasi')),
                  ('ENERGI', c5['energi']),
                  ('K5_OPS_LISTRIK', c5['pool'][G5[3]] + c5['gerak'][G5[3]]), ('K5_OPS_AIR', c5['pool'][G5[4]] + c5['gerak'][G5[4]]),
                  ('K5_OPS_PEML_ALAT', c5['pool'][G5[5]] + c5['gerak'][G5[5]]), ('K5_OPS_PEML_BANG', c5['pool'][G5[6]]),
                  ('K5_OPS_KEBERSIHAN', c5['pool'][G5[7]]), ('K5_OPS_MUTU', c5['pool'][G5[8]]), ('K5_OPS_ASURANSI', c5['pool'][G5[9]]),
                  ('K17_BEBAN_AMORT_HAK', c5['amort_hak']), ('K17_BEBAN_BAGI_HASIL', c5['bagi']), ('K17_BEBAN_AKRESI_LIAB', x['akresi']),
                  ('K17_BEBAN_AMORT_KONTEN', c5['amort_kon']), ('K17_BEBAN_TURUN_KONTEN', c5['turun_kon']),
                  ('K14_HPP_PEMAKAIAN', sum(c10['pakai'].values())), ('K14_HPP_DUKUNGAN', sum(c10['dukung'].values())),
                  ('K14_HPP_PASOKAN', c10['pasok']), ('K14_HPP_PERANGKAT', c10['hpp_dev']), ('K14_PENY_PERANGKAT', c10['peny_dev']),
                  ('K14_AMORT_PL', PLS[t]['amort']), ('K14_HPP_PUNGUTAN', S('pungut')), ('K14_BEBAN_GARANSI', S('garansi')),
                  ('K14_HPP_RUGI', GR[t]['tambah']),
                  ('K14_OVH_PUSAT_DATA', c10['pool'][G10[4]] + c10['gerak'][G10[4]]), ('K14_OVH_KEAMANAN', c10['pool'][G10[5]]),
                  ('K14_OVH_PEML_PLATFORM', c10['pool'][G10[6]] + c10['gerak'][G10[6]]), ('K14_OVH_ASURANSI', c10['pool'][G10[7]]),
                  ('K14_KOMISI_AMORT', x['kom_amort']), ('K14_KOMISI_PERP', x['kom_perp']),
                  ('IDLE', c5['idle'] + c10['idle']), ('JUAL_KHUSUS', x['jual_khusus']),
                  ('GAJI_POKOK', sdm['gaji']), ('UPAH_HARIAN', sdm['upah_hb']), ('THR', sdm['thr']), ('BONUS', sdm['bon']),
                  ('BPJS_KES', sdm['kes']), ('BPJS_JHT', sdm['jht']), ('BPJS_JKK', sdm['jkk']), ('BPJS_JKM', sdm['jkm']),
                  ('BPJS_JP', sdm['jp']), ('IMBALAN', x['imbal']), ('KIRIM', x['kirim']), ('KOMISI', x['komisi']),
                  ('PROMOSI', x['promosi']), ('LISTING', x['listing']), ('CKPN_BEBAN', x['bck']),
                  ('JASA_MANAJEMEN', x['bersama']), ('AMORT_PREPAID', PP[t]['amort']), ('PENY', x['peny_reg']),
                  ('PENY_ROU', LS[t]['peny']), ('BUNGA_BANK', x['bunga_ki'] + x['bunga_rk']), ('BUNGA_SEWA', LS[t]['bunga']),
                  ('PDPT_BUNGA', -x['pdpt_bunga']), ('LABA_JUAL_ASET', -x['laba_lepas']),
                  ('LAIN_LAIN', -(x['lain_in'] + x['dep_potong'])), ('PROVISI_BEBAN', x['prov_beban']),
                  ('PAJAK_KINI', x['pph']), ('PAJAK_TANGGUHAN', x['b_tangguh']),
                  ('VARIANS', 0), ('HPP', 0), ('PPH_FINAL', 0), ('SELISIH_KURS', 0), ('K5_PDPT_LAYANAN', 0),
                  ('K14_PDPT_KOMPENSASI', 0), ('K14_PDPT_LISENSI', 0), ('K14_PDPT_PEMELIHARAAN', 0), ('K14_BEBAN_RD', 0),
                  ('K14_HPP_KARTU', 0)] + [(GA_AKUN[id_], x['ga'][id_]) for id_ in GA_ID]:
        acc(k_, v)
    e = x['e']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguh'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    m5 = MK5[t]
    akun = {
        # akun neraca: saldo akhir; debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['dta'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'PROVISI': -x['prov'],
        'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'], 'MODAL': -O['modal'],
        'AKUM_OCI': -x['akum_oci'],
        'UM_JUAL': -(sum(m5['muka'].values()) + x['umj']), 'K5_JAMINAN': -sum(m5['dep'].values()),
        'K5_ASET_KONTRAK': sum(m5['ak'].values()), 'PERS_BAHAN': 0,
        'K17_HAK_KONSESI': sum(KS[t][o]['hak'] for o in OE), 'K17_LIAB_KONSESI': -sum(KS[t][o]['liab'] for o in OE),
        'K17_UTANG_PEMBERI': -sum(KS[t][o]['ub'] for o in OE), 'K17_ASET_KONTEN': sum(KN[t][w]['akhir'] for w in WJ),
        'K14_ASET_BUNDEL': sum(r10[k_]['bund'] for k_ in OC), 'K14_LIAB_AKTIVASI': -sum(r10[k_]['aktv'] for k_ in OC),
        'K14_LIAB_MUKA': -sum(r10[k_]['pm'] for k_ in OC), 'K14_ASET_BELUM_TAGIH': sum(r10[k_]['bt'] for k_ in OC),
        'K14_ASET_KOMISI': sum(r10[k_]['akom'] for k_ in OC), 'K14_UTANG_PUNGUTAN': -UP10[t]['akhir'],
        'K14_PERS_PERANGKAT': sum(DV[t][v]['srp'] for v in VV), 'K14_ASET_PERANGKAT': sum(DV[t][v]['nb'] for v in VV),
        'K14_ASET_PL_SIAP': PLS[t]['siap'], 'K14_ASET_PL_DEV': PLS[t]['dev'],
        'K14_PROVISI_GARANSI': -GR[t]['g'], 'K14_PROVISI_RUGI': -GR[t]['r']}
    # akun laba rugi: kumulatif sejak Januari
    for k_ in cum:
        if k_ not in ('ppn_k', 'setor', 'ppn_m', 'pph', 'pph25', 'pph29'): akun[k_] = cum[k_]
    akun['PAJAK_KINI'] = cum['pph']
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
# TB akhir (akun neraca) + laba berjalan kumulatif harus nol: periksa dengan laba bersih kumulatif
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    v5 = V5[t]; m5 = MK5[t]; c5 = CO5[t]; c10 = CO10[t]; r10 = P10[t]; x = R[t]
    for tp in TP:
        kr('L2.E5.KAP_BULAN', ix(t=tp), t, v5['kap'][tp])
    for tp in TP:
        for c in C:
            kr('L2.E5.TAGIH', ix(t=tp, c=c), t, v5['tagih'][(tp, c)])
            kr('L2.E5.PDPT_NETO', ix(t=tp, c=c), t, v5['rev'][(tp, c)]['neto'])
    for c in C:
        kr('L2.E5.DIAKUI_MUKA', ix(c=c), t, m5['diakui'][c]); kr('L2.E5.SALDO_MUKA', ix(c=c), t, m5['muka'][c])
        kr('L2.E5.ASET_KONTRAK', ix(c=c), t, m5['ak'][c])
    kr('L2.E5.OKUPANSI_TOTAL', '', t, v5['okup']); kr('L2.E5.FAKTOR_SERAP', '', t, v5['fs']); kr('L2.E5.IDLE', '', t, c5['idle'])
    for tp in TP:
        kr('L2.E5.OVH_T', ix(t=tp), t, c5['ovh'][tp]); kr('L2.E5.HPP_T', ix(t=tp), t, c5['hpp_t'][tp])
    for o in OE:
        k_ = KS[t][o]
        kr('L2.E5.AMORT_HAK', ix(o=o), t, k_['amort']); kr('L2.E5.SALDO_HAK', ix(o=o), t, k_['hak'])
        kr('L2.E5.SALDO_LIAB_KONS', ix(o=o), t, k_['liab']); kr('L2.E5.BAGI_HASIL', ix(o=o), t, k_['bagi'])
    for w in WJ:
        k_ = KN[t][w]
        kr('L2.E5.AMORT_KONTEN', ix(w=w), t, k_['amort']); kr('L2.E5.PENURUNAN_KONTEN', ix(w=w), t, k_['turun'])
        kr('L2.E5.SALDO_KONTEN', ix(w=w), t, k_['akhir'])
    kr('L2.E5.IF_PDPT_INTERNAL', '', t, sum(v5['neto_c'][c] * INT5[c] for c in C))
    for (o, c) in OC:
        y = r10[(o, c)]; i_ = ix(o=o, c=c)
        kr('L2.E10.PEL_TAGIH', i_, t, y['tagih_pel']); kr('L2.E10.PDPT_PERANGKAT', i_, t, y['pdpt_dev'])
        kr('L2.E10.ASET_BUNDEL', i_, t, y['bund']); kr('L2.E10.SALDO_AKTIVASI', i_, t, y['aktv'])
        kr('L2.E10.TERIMA_MUKA', i_, t, y['kas_muka']); kr('L2.E10.SALDO_MUKA', i_, t, y['pm'])
        kr('L2.E10.ASET_BELUM_TAGIH', i_, t, y['bt']); kr('L2.E10.PDPT_NETO', i_, t, y['neto'])
        kr('L2.E10.TAGIH', i_, t, y['tagih']); kr('L2.E10.ASET_KOMISI', i_, t, y['akom'])
        kr('L2.E10.PUNGUTAN', i_, t, y['pungut'])
    for v in VV:
        d = DV[t][v]
        kr('L2.E10.HPP_PERANGKAT', ix(v=v), t, d['hpp']); kr('L2.E10.SALDO_PERANGKAT', ix(v=v), t, d['srp'])
        kr('L2.E10.ASET_PERANGKAT', ix(v=v), t, d['nb'])
    for o in PL:
        kr('L2.E10.BIAYA_PAKAI_O', ix(o=o), t, c10['pakai'][o])
    kr('L2.E10.SALDO_GARANSI', '', t, GR[t]['g']); kr('L2.E10.FAKTOR_SERAP', '', t, c10['fs']); kr('L2.E10.IDLE', '', t, c10['idle'])
    for o in PL:
        kr('L2.E10.OVH_PLAN', ix(o=o), t, c10['ovh'][o]); kr('L2.E10.HPP_O', ix(o=o), t, c10['hpp_o'][o])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdf = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdf('DAFTAR-INPUT.csv')}
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for r in rdf('masukan/isian.csv'):
    assert r['id'] in di, r['id']
for r in rdf('masukan/saldo_awal.csv'):
    assert r['id'] in {p['id'] for p in rdf('POS-SALDO.csv')}, r['id']
pl = [r['id'] for r in rdf('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdf('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rdf('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d_, a_ = kv.split('=', 1); assert (d_, a_) in angset, (id_, kv)
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
# tb_awal selaras dengan saldo_awal (akun neraca yang dipetakan)
assert sum(TB0.values()) == 0
# TB akhir: jumlah akun neraca + laba rugi kumulatif (dengan saldo laba awal dan dividen) harus nol
# (IDLE dicatat di samping akun sifat biayanya, O.3, jadi dikurangkan sekali; dividen mendebit saldo laba)
div_cum = F(0); tb_sisa = {}
for t in T:
    div_cum += R[t]['dividen']
    rows = {r[0][5:]: F(r[2]) for r in KU if r[1] == t and r[0].startswith('AKUN:')}
    tb_sisa[t] = sum(rows.values()) - O['sl'] + div_cum - rows['IDLE']
    assert abs(tb_sisa[t]) <= 60, (t, tb_sisa[t])            # hanya sisa pembulatan per baris
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
print('kunci.csv', len(KU), f'baris ({len(pl)} pos x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), 'baris | id rinci', len(krid))
print('md5 kunci.csv', md5(OUT + '/kunci.csv')); print('md5 kunci_rinci.csv', md5(OUT + '/kunci_rinci.csv'))
print('sisa TB akhir (pembulatan):', {t: int(v) for t, v in tb_sisa.items()})
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
