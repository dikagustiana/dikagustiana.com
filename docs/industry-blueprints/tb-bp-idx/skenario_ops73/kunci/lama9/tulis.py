# Menulis kunci.csv dan kunci_rinci.csv OPS-73 dari hitung.py (hitung tangan penyusun kunci). masukan/ TIDAK disentuh.
exec(open('/home/claude/skenario_ops73/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH12 = {G12[3]: 'K16_OVH_SISTEM', G12[4]: 'K16_OVH_PUSAT_LAYANAN', G12[5]: 'K16_OVH_GATEWAY', G12[6]: 'K16_OVH_PLATFORM',
         G12[7]: 'K16_OVH_JAMINAN', G12[8]: 'K16_OVH_RUANG'}
OVH10 = {G10[4]: 'K14_OVH_PUSAT_DATA', G10[5]: 'K14_OVH_KEAMANAN', G10[6]: 'K14_OVH_PEML_PLATFORM', G10[7]: 'K14_OVH_ASURANSI'}
RECLASS = ('IDLE', 'K14_BEBAN_RD')          # reklasifikasi biaya yang sudah ada di akun menurut sifat (lihat CATATAN-PENYUSUN)
LR_PREFIX = ('K16_PDPT', 'K16_POT', 'K16_HPP', 'K16_OVH', 'K14_PDPT', 'K14_POT', 'K14_HPP', 'K14_OVH', 'GA_')
LR_NAMA = {'K16_BEBAN_PROMO', 'JUAL_KHUSUS', 'KIRIM', 'KOMISI', 'GAJI_POKOK', 'UPAH_HARIAN', 'THR', 'BONUS', 'BPJS_KES', 'BPJS_JHT',
           'BPJS_JKK', 'BPJS_JKM', 'BPJS_JP', 'IMBALAN', 'PROMOSI', 'LISTING', 'CKPN_BEBAN', 'PENY', 'PENY_ROU', 'BUNGA_SEWA',
           'BUNGA_BANK', 'PDPT_BUNGA', 'LABA_JUAL_ASET', 'LAIN_LAIN', 'PROVISI_BEBAN', 'PAJAK_KINI', 'PAJAK_TANGGUHAN',
           'AMORT_PREPAID', 'JASA_MANAJEMEN', 'VARIANS', 'K14_AMORT_PL', 'K14_KOMISI_AMORT', 'K14_KOMISI_PERP', 'K14_BEBAN_GARANSI',
           'K14_PENY_PERANGKAT', 'K14_BEBAN_RD', 'IDLE', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR'}
for i, t in enumerate(T):
    x = R[t]; c12 = CO[t]['_']; x10 = CE[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    s12_ = lambda k_: S12(t, k_); s10_ = lambda k_: S10(t, k_)
    SDs = lambda k_: sum(SD[t][k][k_] for k in K)
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': 0, 'PREPAID': x['prepaid'],
        'PPH25': acc('pph25', x['pph25']), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': 0, 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])),
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        'K16_PERS_BLOK': s12_('blok'), 'K16_KAS_TITIPAN': x['kd'], 'K16_DEPOSIT_PEMASOK': s12_('dep'), 'K16_PIUT_REFUND': s12_('piut_ref'),
        'K16_UM_PEMANDU': s12_('kasbon'), 'K16_DANA_TITIPAN': -s12_('titip'), 'K16_UTANG_PEMASOK': -s12_('up'),
        'K16_UTANG_BIAYA': -s12_('ub'), 'K16_UM_PELANGGAN': -s12_('um'), 'K16_DANA_JAMAAH': -s12_('jamaah'),
        'K16_UTANG_PUNGUTAN': -s12_('pung'), 'K16_LIAB_POIN': -s12_('poin'), 'K16_LIAB_DOMPET': -s12_('dompet'),
        'K14_PERS_PERANGKAT': x10['saldo_perangkat'], 'K14_ASET_PERANGKAT': x10['aset_perangkat'], 'K14_ASET_PL_DEV': x10['pl_dev'],
        'K14_ASET_PL_SIAP': x10['pl_siap'], 'K14_ASET_KOMISI': s10_('akom'), 'K14_ASET_BELUM_TAGIH': s10_('btag'),
        'K14_ASET_BUNDEL': s10_('bundel'), 'K14_LIAB_MUKA': -s10_('muka'), 'K14_LIAB_AKTIVASI': -s10_('aktv'),
        'K14_UTANG_PUNGUTAN': 0, 'K14_PROVISI_GARANSI': 0, 'K14_PROVISI_RUGI': -x10['prov_rugi'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K16_PDPT_KOMISI': -acc('komisi_e', s12_('komisi')), 'K16_PDPT_INSENTIF': -acc('ins', s12_('ins')),
        'K16_PDPT_LAYANAN': -acc('lay', s12_('lay')), 'K16_PDPT_PAKET': -acc('paket', s12_('paket')),
        'K16_PDPT_POIN': -acc('hpoin', s12_('hangus_poin')), 'K16_POT_PROMO': acc('peng', s12_('pengurang')),
        'K16_POT_KOMISI_BATAL': acc('kbatal', s12_('kbatal')), 'K16_POT_REFUND_PRINS': acc('refp', s12_('ref_p')),
        'K16_HPP_BLOK': acc('hblok', s12_('hpp_blok')), 'K16_HPP_HANGUS': acc('hhang', s12_('rugi_hangus')),
        'K16_HPP_TUR': acc('tur', s12_('tur')), 'K16_HPP_PIHAK3': acc('p3', s12_('p3')), 'K16_HPP_PAYMENT': acc('kartu', s12_('kartu')),
        'K16_HPP_KOMP': acc('komp', s12_('komp')), 'K16_HPP_SELISIH': acc('sel', s12_('selisih')), 'K16_HPP_FRAUD': acc('fraud', s12_('fraud')),
        'K16_BEBAN_PROMO': acc('bpromo', x['beban_promo']), 'JUAL_KHUSUS': acc('khusus', x['jual_khusus']),
        'K14_PDPT_LANGGANAN': -acc('tetap', s10_('tetap')), 'K14_PDPT_PEMAKAIAN': -acc('pakai', s10_('pakai')),
        'K14_PDPT_KOMPENSASI': -acc('kompt', s10_('komp_tarif')), 'K14_PDPT_LISENSI': -acc('lis', s10_('pdpt_lis')),
        'K14_PDPT_PEMELIHARAAN': -acc('peml', s10_('pdpt_peml')), 'K14_PDPT_PERANGKAT': -acc('perg', s10_('pdpt_perangkat')),
        'K14_PDPT_AKTIVASI': -acc('aktv', s10_('pdpt_aktv')), 'K14_PDPT_KEDALUWARSA': -acc('kdl', s10_('kedaluwarsa')),
        'K14_POT_DISKON': acc('disk', s10_('diskon')), 'K14_POT_SLA': acc('sla', s10_('sla')), 'K14_POT_BUNDEL': acc('rb', s10_('realisasi')),
        'K14_HPP_PEMAKAIAN': acc('hpake', sum(x10['biaya_pakai'].values())), 'K14_HPP_DUKUNGAN': acc('hduk', sum(x10['dukungan'].values())),
        'K14_HPP_PASOKAN': acc('hpas', x10['pasokan']), 'K14_HPP_PERANGKAT': acc('hperg', 0), 'K14_PENY_PERANGKAT': acc('pperg', x10['peny_perangkat']),
        'K14_AMORT_PL': acc('apl', x10['amort_pl']), 'K14_BEBAN_GARANSI': acc('gar', 0), 'K14_HPP_PUNGUTAN': acc('hpung', 0),
        'K14_HPP_RUGI': acc('hrugi', x10['rugi_tambah']), 'K14_HPP_KARTU': acc('hkartu', x10['varians']),
        'K14_BEBAN_RD': acc('rd', x10['rd']), 'K14_KOMISI_AMORT': acc('akm', x10['amort_kom']), 'K14_KOMISI_PERP': acc('kperp', x10['kom_perp']),
        'IDLE': acc('idle', c12['idle'] + x10['idle']), 'VARIANS': acc('varians', 0),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', SDs('gaji')), 'UPAH_HARIAN': acc('uh', SDs('harian')), 'THR': acc('thr', SDs('thr')),
        'BONUS': acc('bon', SDs('bon')), 'BPJS_KES': acc('kes', SDs('kes')), 'BPJS_JHT': acc('jht', SDs('jht')),
        'BPJS_JKK': acc('jkk', SDs('jkk')), 'BPJS_JKM': acc('jkm', SDs('jkm')), 'BPJS_JP': acc('jp', SDs('jp')),
        'IMBALAN': acc('imb', x['imbal']), 'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']),
        'CKPN_BEBAN': acc('bck', x['bck']), 'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']), 'PAJAK_KINI': acc('pph_b', x['pph']),
        'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']), 'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g, ak in OVH12.items(): akun[ak] = acc(ak, c12['pool'][g] + c12['gerak'].get(g, 0))
    for g, ak in OVH10.items(): akun[ak] = acc(ak, x10['pool'][g] + x10['gerak'].get(g, 0))
    for g in GA_ID: akun['GA_' + g] = acc('GA_' + g, x['ga'][g])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang neraca saldo akhir: semua akun (tanpa reklasifikasi) + saldo laba (awal - dividen) = biaya pengembangan dikapitalisasi
    # kumulatif (akun SDM menurut sifat memuat biaya yang dikapitalisasi; tidak ada akun TB lawan untuk kapitalisasi)
    kap_cum = sum(CE[tt]['kapital'] for tt in T[:i + 1])
    tb = sum(F(v) for k_, v in akun.items() if k_ not in RECLASS) - O['sl'] + sum(R[tt]['div'] for tt in T[:i + 1])
    assert tb == kap_cum, (t, float(tb), float(kap_cum))
    lr = [k_ for k_ in akun if k_ not in RECLASS and (k_.startswith(LR_PREFIX) or k_ in LR_NAMA)]
    assert -sum(F(akun[k_]) for k_ in lr) == sum(R[tt]['lb'] for tt in T[:i + 1]) - kap_cum
    # akun neraca = saldo neraca
    assert akun['K16_KAS_TITIPAN'] + akun['KAS'] + akun['PIUTANG'] + akun['CKPN'] + akun['PREPAID'] + akun['K16_PIUT_REFUND'] \
        + akun['K14_ASET_KOMISI'] + akun['K14_ASET_BELUM_TAGIH'] + akun['ASET_TETAP'] + akun['AKUM'] + akun['ADP'] + akun['ROU'] \
        + akun['K14_ASET_PL_DEV'] + akun['K14_ASET_PL_SIAP'] + akun['ASET_PAJAK_TANGGUHAN'] == x['aset']
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
RC12 = [('GTV', 'ntb'), ('KOMISI', 'komisi'), ('KOMISI_BATAL', 'kbatal'), ('PENGURANG_PROMO', 'pengurang'), ('BEBAN_PROMO', 'beban_promo'),
        ('PDPT_NETO', 'neto'), ('TAGIH_KREDIT', 'tagih'), ('DANA_TITIPAN', 'titip'), ('UTANG_PEMASOK', 'up'), ('KAS_DIBATASI_E', 'kasdib')]
RC10 = [('PEL_TAGIH', 'tagih_pel'), ('PEL_AKHIR', 'pel'), ('PDPT_TETAP', 'tetap'), ('PDPT_PAKAI', 'pakai'), ('KREDIT_SLA', 'sla'),
        ('DISKON', 'diskon'), ('KEDALUWARSA', 'kedaluwarsa'), ('TERIMA_MUKA', 'kas_muka'), ('SALDO_MUKA', 'muka'),
        ('ASET_BELUM_TAGIH', 'btag'), ('PDPT_NETO', 'neto'), ('TAGIH', 'tagihan'), ('AMORT_KOMISI', 'amort_kom'),
        ('KOMISI_PERP', 'kom_perp'), ('ASET_KOMISI', 'akom')]
prr = [r['id'] for r in rd(OUT + '/POS-RINCI.csv')]
for t in T:
    c12 = CO[t]['_']; x10 = CE[t]
    rows = {}
    for c in C12:
        e = EN[t][c]
        for id_, k_ in RC12: rows.setdefault('L2.E12.' + id_, []).append((ix(c=c), e[k_]))
        rows.setdefault('L2.E12.BIAYA_LANGSUNG', []).append((ix(c=c), CO[t][c]['bl']))
    rows['L2.E12.UPAH_VARIABEL'] = [('', SD[t]['LANGSUNG']['harian'])]
    rows['L2.E12.IDLE'] = [('', c12['idle'])]
    for (o, c) in PAIRS:
        e = E10[t][(o, c)]
        for id_, k_ in RC10: rows.setdefault('L2.E10.' + id_, []).append((ix(o=o, c=c), e[k_]))
    rows['L2.E10.BIAYA_JAM'] = [('', x10['biaya_jam'])]; rows['L2.E10.KAPITAL_TOTAL'] = [('', x10['kapital'])]
    rows['L2.E10.RD_TOTAL'] = [('', x10['rd'])]; rows['L2.E10.AMORT_PL'] = [('', x10['amort_pl'])]
    rows['L2.E10.ASET_PL_SIAP'] = [('', x10['pl_siap'])]
    rows['L2.E10.BIAYA_PAKAI_O'] = [(ix(o=o), x10['biaya_pakai'][o]) for o in O10]
    rows['L2.E10.BIAYA_DUKUNGAN'] = [(ix(o=o), x10['dukungan'][o]) for o in O10]
    rows['L2.E10.POOL_SDM_OPS'] = [('', x10['sdm_ops'])]; rows['L2.E10.FAKTOR_SERAP'] = [('', x10['fs'])]
    rows['L2.E10.IDLE'] = [('', x10['idle'])]
    rows['L2.E10.OVH_PLAN'] = [(ix(o=o), x10['ovh'][o]) for o in O10]
    rows['L2.E10.HPP_O'] = [(ix(o=o), x10['hpp_o'][o]) for o in O10]
    for id_ in prr:
        for idx, v in rows[id_]: kr(id_, idx, t, v)
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, _), _v in IS.items(): assert id_ in di, id_
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, _idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
assert len(KU) == len({(r[0], r[1]) for r in KU})
prd = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
assert {r[0] for r in KR} == set(prd)
LINGKUP = {'E12': {'c': C12}, 'E10': {'o': O10, 'c': C10}}
from collections import Counter
cnt = Counter(r[0] for r in KR)
for id_, n_ in cnt.items():
    eng = id_.split('.')[1]
    dims = [d for d in prd[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= len(LINGKUP[eng][d])
    assert n_ == want, (id_, n_, want)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L2.E12.KAS_DIBATASI_E': 'K16_KAS_TITIPAN', 'L2.E12.PIUT_REFUND': 'K16_PIUT_REFUND', 'L1.11.HARGA': 'ASET_TETAP',
         'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         'L2.E12.DANA_TITIPAN': 'K16_DANA_TITIPAN', 'L2.E12.UTANG_PEMASOK': 'K16_UTANG_PEMASOK', 'L2.E12.UTANG_PUNGUTAN': 'K16_UTANG_PUNGUTAN',
         'L2.E12.LIAB_POIN': 'K16_LIAB_POIN', 'L2.E12.LIAB_DOMPET': 'K16_LIAB_DOMPET', 'L2.E10.SALDO_MUKA': 'K14_LIAB_MUKA',
         'L2.E10.ASET_BELUM_TAGIH': 'K14_ASET_BELUM_TAGIH', 'L2.E10.ASET_KOMISI': 'K14_ASET_KOMISI', 'L2.E10.ASET_PL_SIAP': 'K14_ASET_PL_SIAP',
         'L2.E10.ASET_PL_DEV': 'K14_ASET_PL_DEV'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
    elif not id_.endswith(('PEL_AKHIR', 'ARPU_BP', 'STOK_UNIT')): assert v == 0, (id_, idx, v)
for a, v in TB0.items(): assert abs(sa_sum[a]) == abs(v), (a, sa_sum[a], v)
assert set(sa_sum) == set(TB0)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(KU) // 3 - len(pl)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(cnt))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; tb_awal = saldo_awal; neraca saldo AKUN tertutup (dengan kapitalisasi)')
