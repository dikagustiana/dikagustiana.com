# Menulis kunci.csv dan kunci_rinci.csv PRD-57 dari hitung.py (hitung tangan penyusun). masukan/ TIDAK disentuh.
exec(open('/home/claude/skenario_prd57/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- revisi 11: BIAYA_DISERAP dan kontrol TB (O.2)
JENIS_AKUN = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
KTRL = {'lb': F(0), 'teks': []}
def biaya_diserap(t):
    """Biaya konversi bulan t: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), semua produk E3."""
    v = sum(CO[t][p]['upah'] + CO[t][p]['en']['tot'] + CO[t][p]['ovh'] for p in P)
    c = CO[t]['_']
    silang = SD[t]['LANGSUNG']['tot'] * g('L2.E3.PORSI_BERSAMA', '', t) + sum(CO[t][p]['en']['tot'] for p in P) + sum(c['pool'].values()) + c['gerak_tot'] - c['idle']
    assert v == silang, (t, v, silang)
    return v
def kontrol_tb(t, akun):
    """Kontrol O.2 dalam pecahan penuh. Akun ekuitas yang tidak ditulis di kunci ditambahkan hanya di sini."""
    a = dict(akun)
    a.setdefault('SALDO_LABA', -R[t]['sl']); a.setdefault('AKUM_OCI', -R[t].get('akum_oci', F(0)))
    KTRL['lb'] += R[t]['lb']
    ner = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr_ = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('pendapatan', 'beban'))
    assert all(F(v) == 0 for k_, v in a.items() if JENIS_AKUN[k_] not in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'))
    sel = lr_ + KTRL['lb'] - F(a['IDLE'])
    KTRL['teks'].append(f"kontrol TB {t}: neraca {ner} | laba rugi {rnd(lr_)} = -laba kum {rnd(KTRL['lb'])} + IDLE {rnd(a['IDLE'])}, selisih {sel} | BIAYA_DISERAP kum {rnd(a['BIAYA_DISERAP'])}")
    assert ner == 0 and sel == 0, KTRL['teks'][-1]

# ---------------------------------------------------------------- kunci.csv
KU = []
CUMK = ['kot', 'kl', 'adj', 'hpp_p', 'idle', 'roy', 'depl', 'tambah', 'akresi', 'energi', 'gaji', 'thr', 'bon', 'kes', 'jht', 'jkk',
        'jkm', 'jp', 'imbal', 'peny', 'peny_rou', 'promosi', 'bck', 'amort', 'laba_lepas', 'lain_in', 'pdpt_bunga', 'bunga_bank',
        'bunga_sewa', 'serap11', 'pph', 'pph25', 'ppn_k', 'ppn_m', 'setor', 'kirim', 'komisi', 'listing'] + \
       ['ovh_' + gg for gg in G[3:]] + ['ga_' + k_ for k_ in GA_ID]
cum = {k_: F(0) for k_ in CUMK}
for i, t in enumerate(T):
    x = R[t]; eg = EG[t]; c_ = CO[t]['_']
    inc = dict(kot=x['kot'], kl=x['kl'], adj=sum(x['adj_c'].values()), hpp_p=x['hpp_p'], idle=x['idle'], roy=ROY[t]['beban'],
               depl=eg['beban'], tambah=eg['tambah'], akresi=eg['akresi'], energi=x['energi'],
               gaji=sum(SD[t][k]['gaji'] for k in K), thr=sum(SD[t][k]['thr'] for k in K), bon=sum(SD[t][k]['bon'] for k in K),
               kes=sum(SD[t][k]['kes'] for k in K), jht=sum(SD[t][k]['jht'] for k in K), jkk=sum(SD[t][k]['jkk'] for k in K),
               jkm=sum(SD[t][k]['jkm'] for k in K), jp=sum(SD[t][k]['jp'] for k in K), imbal=x['imbal'], peny=x['peny_fa'],
               peny_rou=LS[t]['peny'], promosi=x['promosi'], bck=x['bck'], amort=PP[t]['amort'], laba_lepas=x['laba_lepas'],
               lain_in=x['lain_in'], pdpt_bunga=x['pdpt_bunga'], bunga_bank=x['bunga_ki'] + x['bunga_rk'], bunga_sewa=LS[t]['bunga'],
               pph=x['pph'], pph25=x['pph25'], ppn_k=x['ppn_k'], ppn_m=x['ppn_m'], setor=x['setor'], kirim=x['kirim'],
               komisi=x['komisi'], listing=x['listing'])
    inc['serap11'] = biaya_diserap(t)
    for gg in G[3:]: inc['ovh_' + gg] = c_['pool'][gg] + c_['gerak'].get(gg, 0)
    for k_ in GA_ID: inc['ga_' + k_] = x['ga'][k_]
    for k_ in CUMK: cum[k_] += inc[k_]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': 0, 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': 0, 'L1.13.AKUM_OCI': O['oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # neraca: saldo akhir; debit positif, kredit negatif
        'KAS': x['kas'], 'KAS_DIBATASI_LAIN': x['kd'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()),
        'PIUTANG_TALANGAN': x['tal'], 'PREPAID': x['prepaid'], 'UM_BELI': 0,
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': 0,
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'K3_ASET_ENGINE': eg['aset'], 'K3_ASET_KONTRAK': x['ak'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['um'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'PROVISI': 0, 'K3_PROVISI_ENGINE': -eg['prov'], 'K3_UTANG_ROYALTI': -ROY[t]['akhir'],
        'K3_LIAB_KONTRAK': -x['lk'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'],
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'MODAL': -O['modal'], 'AKUM_OCI': -O['oci'],
        # laba rugi: kumulatif sejak Januari 2027, menurut sifat sebelum kapitalisasi (KEBIJAKAN O.2)
        'PENJUALAN': -cum['kot'], 'POTONGAN': 0, 'KLAIM': cum['kl'], 'RETUR': 0, 'K3_PDPT_PROGRES': -cum['adj'],
        'PDPT_SAMPINGAN': 0, 'HPP': cum['hpp_p'], 'IDLE': cum['idle'], 'AFKIR': 0, 'VARIANS': 0, 'HPP_IKUTAN': 0,
        'K3_ROYALTI': cum['roy'], 'K3_DEPLESI': cum['depl'], 'K3_BEBAN_PROVISI': cum['tambah'], 'K3_AKRESI': cum['akresi'],
        'ENERGI': cum['energi'],
        'OVH_LISTRIK': cum['ovh_listrik pabrik'], 'OVH_AIR': cum['ovh_air dan utilitas'],
        'OVH_PEML_MESIN': cum['ovh_pemeliharaan mesin'], 'OVH_PEML_BANG': cum['ovh_pemeliharaan bangunan'],
        'OVH_RT_PABRIK': cum['ovh_rumah tangga pabrik'], 'OVH_MUTU': cum['ovh_mutu dan sanitasi'],
        'OVH_ASURANSI_PABRIK': cum['ovh_asuransi pabrik'],
        'GAJI_POKOK': cum['gaji'], 'UPAH_HARIAN': 0, 'THR': cum['thr'], 'BONUS': cum['bon'],
        'BPJS_KES': cum['kes'], 'BPJS_JHT': cum['jht'], 'BPJS_JKK': cum['jkk'], 'BPJS_JKM': cum['jkm'], 'BPJS_JP': cum['jp'],
        'IMBALAN': cum['imbal'], 'PENY': cum['peny'], 'PENY_ROU': cum['peny_rou'], 'PROMOSI': cum['promosi'],
        'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'LISTING': cum['listing'], 'JUAL_KHUSUS': 0, 'CKPN_BEBAN': cum['bck'],
        'AMORT_PREPAID': cum['amort'], 'JASA_MANAJEMEN': 0, 'LABA_JUAL_ASET': -cum['laba_lepas'], 'LAIN_LAIN': -cum['lain_in'],
        'PROVISI_BEBAN': 0, 'PDPT_BUNGA': -cum['pdpt_bunga'], 'BUNGA_BANK': cum['bunga_bank'], 'BUNGA_SEWA': cum['bunga_sewa'],
        'SELISIH_KURS': 0, 'DERIVATIF_LR': 0, 'PPH_FINAL': 0, 'PAJAK_TANGGUHAN': 0, 'PAJAK_KINI': cum['pph']}
    for k_ in GA_ID: akun[GA_AKUN[k_]] = cum['ga_' + k_]
    akun['BIAYA_DISERAP'] = -cum['serap11']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    kontrol_tb(t, akun)
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; eg = EG[t]; rev = PB[t]['_rev']
    for p in P:
        b = PB[t][p]
        kr('L3.PRD57.PRODUKSI_ENT', ix(p=p), t, b['ent']); kr('L3.PRD57.PRODUKSI_BOE', ix(p=p), t, b['boe'])
        kr('L3.PRD57.PULIH_VOL', ix(p=p), t, b['pulih']); kr('L3.PRD57.HAK_VOL', ix(p=p), t, b['hak'])
        for c in C:
            v = rev[(p, c)]
            kr('L3.PRD57.HARGA_REAL', ix(p=p, c=c), t, v['hreal']); kr('L3.PRD57.KLAIM_DMO', ix(p=p, c=c), t, b['dmo'])
            kr('L2.E3.VOL_JUAL_BP', ix(p=p, c=c), t, v['lift']); kr('L2.E3.PDPT_NETO', ix(p=p, c=c), t, v['neto'])
    for c in C:
        k_ = KT[t][c]
        kr('L3.PRD57.NILAI_HAK', ix(c=c), t, k_['vhak']); kr('L2.E3.PDPT_PROGRES', ix(c=c), t, k_['adj'])
        kr('L2.E3.SALDO_ASET_KONTRAK', ix(c=c), t, k_['ak']); kr('L2.E3.SALDO_LIAB_KONTRAK', ix(c=c), t, k_['lk'])
    for p in P:
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for s in S:
        kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s]); kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax']); kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P: kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp']); kr('L2.E3.SALDO_BAHAN', ix(m=m), t, h['ev'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.ENERGI', ix(p=p), t, c['en']['tot']); kr('L2.E3.UPAH_PRODUK', ix(p=p), t, c['upah'])
        kr('L2.E3.OVH_GERAK', ix(p=p), t, c['ovh_gerak']); kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh'])
        kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya']); kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp'])
        kr('L2.E3.HPP', ix(p=p), t, c['hpp']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
    kr('L3.PRD57.ROYALTI_BULAN', '', t, ROY[t]['beban']); kr('L3.PRD57.TARIF_DEPLESI', '', t, eg['tarif'])
    kr('L3.PRD57.DEPLESI_BULAN', '', t, eg['beban']); kr('L3.PRD57.SALDO_EE', '', t, eg['ee'])
    kr('L3.PRD57.SALDO_DEPL', '', t, eg['dep']); kr('L3.PRD57.PROVISI_BULAN', '', t, eg['tambah'])
    kr('L2.E3.SALDO_PROVISI_LAIN', '', t, eg['prov']); kr('L3.PRD57.CAPEX_TOTAL', '', t, eg['capex'])
    kr('L3.PRD57.TALANGAN_MITRA', '', t, eg['tagih'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, idx), d in ISI.items():
    assert id_ in di, id_
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d, v_ = kv.split('=', 1); assert (d, v_) in angset, (id_, kv)
# tb_awal selaras dengan saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E3.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         'L1.12.KAS_DIBATASI_LAIN': 'KAS_DIBATASI_LAIN', 'L1.14.PIUTANG_TALANGAN': 'PIUTANG_TALANGAN',
         'L2.E3.SALDO_ASET_LAIN': 'K3_ASET_ENGINE', 'L2.E3.SALDO_PROVISI_LAIN': 'K3_PROVISI_ENGINE',
         'L2.E3.SALDO_UTANG_ROYALTI': 'K3_UTANG_ROYALTI', 'L1.14.UM_PELANGGAN': 'UM_JUAL'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
for a, v in TB0.items(): assert abs(sa_sum.get(a, 0)) == abs(v), (a, sa_sum.get(a), v)
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
for b_ in KTRL['teks']: print(b_)
