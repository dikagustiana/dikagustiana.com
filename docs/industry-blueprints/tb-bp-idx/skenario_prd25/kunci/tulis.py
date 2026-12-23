# Menulis kunci.csv dan kunci_rinci.csv PRD-25 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak diubah.
exec(open('/home/claude/skenario_prd25/kunci/hitung.py').read())
exec(open('/home/claude/skenario_prd25/kunci/tb11.py', encoding='utf-8').read())  # revisi 11: BIAYA_DISERAP dan kontrol TB

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI',
           'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
           'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI', 'L1.10.TI_DASAR': 'GA_TI',
           'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
           'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
OVH_AKUN = {'listrik pabrik': 'OVH_LISTRIK', 'air dan utilitas': 'OVH_AIR', 'pemeliharaan mesin': 'OVH_PEML_MESIN',
            'pemeliharaan bangunan': 'OVH_PEML_BANG', 'rumah tangga pabrik': 'OVH_RT_PABRIK', 'mutu dan sanitasi': 'OVH_MUTU',
            'asuransi pabrik': 'OVH_ASURANSI_PABRIK'}
NOL_AKUN = ['VARIANS', 'JUAL_KHUSUS', 'JASA_MANAJEMEN', 'PROVISI_BEBAN', 'PAJAK_TANGGUHAN', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR',
            'BEBAN_NRV', 'K18_BEBAN_CUKAI', 'K18_BEBAN_JAMINAN_CUKAI', 'K18_BEBAN_GARANSI', 'K18_BEBAN_AMORT_PENGEMBANGAN',
            'K20_BEBAN_HAK_KEMBALI', 'K3_ROYALTI',
            # neraca bersaldo nol (blok netral atau input kosong)
            'UM_BELI', 'UM_JUAL', 'PROVISI', 'ASET_PAJAK_TANGGUHAN', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN',
            'PIUTANG_TALANGAN', 'AKUM_OCI', 'PENYISIHAN_PERS', 'K18_PERS_PITA', 'K18_UTANG_CUKAI', 'K18_UTANG_PAJAK_ROKOK',
            'K18_PROVISI_GARANSI', 'K18_ASET_PENGEMBANGAN', 'K20_LIAB_DISKON', 'K20_LIAB_RETUR', 'K20_PIUTANG_BRUTO',
            'K20_ASET_HAK_KEMBALI', 'K20_UTANG_PPNBM', 'K20_PIUTANG_PPNBM', 'K3_UTANG_ROYALTI']

KU = []
CUM = {}
def acc(key, v):
    CUM[key] = CUM.get(key, F(0)) + F(v); return CUM[key]
AKUN_DIPAKAI = []
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']; rv_ = REV[t].values()
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'] + x['setor_modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'MODAL': -(O['modal'] + x['setor_modal']),
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', x['pph25']),
        # laba rugi: kumulatif sejak Januari
        'PENJUALAN': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'KLAIM': acc('kl', sum(v['kl'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'PDPT_SAMPINGAN': -acc('kw', sum(x['kw'].values())),
        'HPP': acc('hpp_p', x['hpp_p']), 'AFKIR': acc('afk', x['afk']), 'IDLE': acc('idle', x['idle']),
        'ENERGI': acc('energi', x['energi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imbal', x['imbal']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']), 'PROMOSI': acc('promosi', x['promosi']),
        'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'PENY': acc('peny', x['peny_fa']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']), 'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']),
        'PDPT_BUNGA': -acc('pbunga', x['pbunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PAJAK_KINI': acc('pph_b', x['pph'])}
    for g_, ak in OVH_AKUN.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GA_AKUN.items(): akun[ak] = acc(ak, x['ga'][id_])
    for ak in NOL_AKUN: akun.setdefault(ak, F(0))
    akun['BIAYA_DISERAP'] = tb11_serap(t)
    tb11_kontrol(t, akun)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    assert akun['PAJAK_KINI'] == x['pph_ytd']
    # uji silang: akun neraca + akun laba rugi menurut laporan (tanpa biaya produksi menurut sifat yang sudah masuk persediaan/HPP)
    bs = ['KAS', 'PIUTANG', 'CKPN', 'PREPAID', 'PERS_BAHAN', 'PERS_WIP', 'PERS_JADI', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'UTANG_USAHA',
          'UTANG_LAIN', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'LIAB_SEWA', 'UTANG_BANK',
          'MODAL', 'UTANG_PPN', 'PPN_MASUK', 'UTANG_PPH', 'PPH25']
    laba_ytd = sum(R[tt]['lb'] for tt in T[:i + 1]); div_ytd = sum(R[tt]['div'] for tt in T[:i + 1])
    assert sum(akun[k_] for k_ in bs) - O['sl'] + div_ytd - laba_ytd == 0, t
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    AKUN_DIPAKAI = list(akun)
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
tb11_simpan()

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for s in S:
            kr('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
            kr('L2.E2.OUTPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uout'][s])
    for p in P:
        r = PR[t][p]
        kr('L2.E2.INPUT_UNIT', ix(p=p), t, r['inp']); kr('L2.E2.VOL_PROD', ix(p=p), t, r['prod'])
        kr('L2.E2.UNIT_HAPUS', ix(p=p), t, r['hapus']); kr('L2.E2.STOK_JADI_UNIT', ix(p=p), t, r['akhir'])
    for s in S:
        kr('L2.E2.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s]); kr('L2.E2.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
    for p in P:
        kr('L2.E2.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p]); kr('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E2.UTIL_PENENTU', '', t, cap['umax']); kr('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for s in S:
        kr('L2.E2.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E2.BIAYA_SHIFT', ix(s=s), t, cap['bshift'][s])
    for p in P: kr('L2.E2.SHIFT_PRODUK', ix(p=p), t, cap['shift_p'][p])
    for p in P:
        for c in C:
            kr('L2.E2.PDPT_KOTOR', ix(p=p, c=c), t, REV[t][(p, c)]['kot']); kr('L2.E2.PDPT_NETO', ix(p=p, c=c), t, REV[t][(p, c)]['neto'])
    for p in P: kr('L2.E2.PDPT_GRADE2', ix(p=p), t, x['kw'][p])
    for p in P:
        kr('L3.PRD25.BULK_PER_PCS', ix(p=p), t, resep(p, 'bahan baku bulk', t)); kr('L3.PRD25.KARTON_PCS', ix(p=p), t, resep(p, 'karton', t))
    for m in M: kr('L3.PRD25.HARGA_LANDED', ix(m=m), t, BH[t][m]['landed'])
    for p in P:
        for m in M: kr('L2.E2.PAKAI', ix(p=p, m=m), t, USE[t][(p, m)])
    for m in M:
        b = BH[t][m]
        kr('L2.E2.PAKAI_M', ix(m=m), t, b['use']); kr('L2.E2.BELI_RP', ix(m=m), t, b['beli_rp'])
        kr('L2.E2.HARGA_RATA', ix(m=m), t, b['avg']); kr('L2.E2.SALDO_BAHAN', ix(m=m), t, b['ev'])
    kr('L2.E2.UPAH_VARIABEL', '', t, c_['uv_tot'])
    for p in P:
        kr('L2.E2.UPAH_VAR_PRODUK', ix(p=p), t, UV[t][p]['tot']); kr('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah']['tot'])
        kr('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E2.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    for g_ in G: kr('L2.E2.POOL_NILAI', ix(g=g_), t, c_['pool'][g_])
    kr('L2.E2.IDLE', '', t, c_['idle'])
    for p in P:
        co = CO[t][p]
        kr('L2.E2.OVH_PRODUK', ix(p=p), t, co['ovh']); kr('L2.E2.BIAYA_PROD', ix(p=p), t, co['biaya'])
        kr('L2.E2.SALDO_WIP', ix(p=p), t, co['wip1']); kr('L2.E2.HPP_UNIT', ix(p=p), t, co['cpp'])
        kr('L2.E2.HPP', ix(p=p), t, co['hpp']); kr('L2.E2.AFKIR', ix(p=p), t, co['afk']); kr('L2.E2.SALDO_JADI', ix(p=p), t, co['fg1'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx), d in ISI.items():
    assert id_ in di, id_
    dims = [q for q in di[id_]['dimensi'].split(',') if q and q != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [q for q in prr[id_]['dimensi'].split(',') if q and q != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
# tb_awal selaras saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E2.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E2.SALDO_WIP': 'PERS_WIP', 'L2.E2.SALDO_JADI': 'PERS_JADI', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], F(0)) + v
for a, v in TB0.items(): assert abs(sa_sum.get(a, F(0))) == abs(v), (a, sa_sum.get(a), v)
bad = [(n, t, float(v)) for n, t, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(AKUN_DIPAKAI)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid),
      '| tb_awal jumlah', sum(TB0.values()))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
