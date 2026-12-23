# Menulis kunci.csv dan kunci_rinci.csv PRD-45 dari hitung.py (hitung tangan penyusun kunci). masukan/ hanya dibaca.
exec(open('/home/claude/skenario_prd45/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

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
    silang = SD[t]['LANGSUNG']['tot'] * PORSI_B[t] + sum(CO[t][p]['en']['tot'] for p in P) + sum(c['pool'].values()) + c['gerak_tot'] - c['idle']
    assert v == silang, (t, v, silang)
    return v
def kontrol_tb(t, akun):
    """Kontrol O.2 dalam pecahan penuh. Akun ekuitas yang tidak ditulis di kunci ditambahkan hanya di sini."""
    a = dict(akun)
    a.setdefault('SALDO_LABA', -R[t]['sl']); a.setdefault('AKUM_OCI', -R[t].get('oci_ak', F(0)))
    KTRL['lb'] += R[t]['lb']
    ner = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr_ = sum(F(v) for k_, v in a.items() if JENIS_AKUN[k_] in ('pendapatan', 'beban'))
    assert all(F(v) == 0 for k_, v in a.items() if JENIS_AKUN[k_] not in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'))
    sel = lr_ + KTRL['lb'] - F(a['IDLE'])
    KTRL['teks'].append(f"kontrol TB {t}: neraca {ner} | laba rugi {rnd(lr_)} = -laba kum {rnd(KTRL['lb'])} + IDLE {rnd(a['IDLE'])}, selisih {sel} | BIAYA_DISERAP kum {rnd(a['BIAYA_DISERAP'])}")
    assert ner == 0 and sel == 0, KTRL['teks'][-1]

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def ac(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v)
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    ac('ppn_k', x['ppn_k']); ac('setor', x['setor']); ac('ppn_m', x['ppn_m']); ac('pph', x['pph']); ac('pph25', x['pph25'] + x['pph29'])
    # arus akun laba rugi bulan ini (O.2), debit positif
    arus = {
        'PENJUALAN': -sum(v['kot'] for v in x['rev'].values()), 'POTONGAN': sum(v['pot'] for v in x['rev'].values()),
        'KLAIM': sum(v['kl'] for v in x['rev'].values()), 'RETUR': sum(v['ret'] for v in x['rev'].values()),
        'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'], 'IDLE': x['idle'], 'VARIANS': 0,
        'HPP_IKUTAN': x['hpp_ik'], 'K3_ROYALTI': x['roy'], 'K3_DEPLESI': x['depl'], 'K3_BEBAN_PROVISI': x['prov_t'],
        'K3_AKRESI': x['akresi'], 'ENERGI': x['energi'],
        'OVH_LISTRIK': c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik'],
        'OVH_AIR': c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': c_['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': c_['pool']['rumah tangga pabrik'],
        'OVH_MUTU': c_['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': c_['pool']['asuransi pabrik'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': SD[t]['LANGSUNG']['upah_hb'],
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['jp'] for k in K), 'IMBALAN': x['imbal'], 'PENY': x['peny_fa'], 'PENY_ROU': LS[t]['peny'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'JUAL_KHUSUS': x['olah_ik'],
        'GA_SEWA_KANTOR': x['ga']['L1.10.SEWA_KANTOR_DASAR'], 'GA_ATK': x['ga']['L1.10.ATK_DASAR'],
        'GA_PROFESIONAL': x['ga']['L1.10.PROFESIONAL_DASAR'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': 0,
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': 0, 'PDPT_BUNGA': -x['pdpt_bunga'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'],
        'SELISIH_KURS': 0, 'DERIVATIF_LR': 0, 'PPH_FINAL': 0, 'PAJAK_TANGGUHAN': x['btg'], 'PAJAK_KINI': x['pph'],
        'BIAYA_DISERAP': -biaya_diserap(t)}
    for k_, v in arus.items(): ac('LR:' + k_, v)
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['btg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['oci_ak'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'K3_ASET_ENGINE': x['aset_tb'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'],
        'K3_PROVISI_ENGINE': -x['prov_r'], 'K3_UTANG_ROYALTI': -x['roy_ut'], 'MODAL': -O['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_ in arus: akun[k_] = cum['LR:' + k_]
    kontrol_tb(t, akun)
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; k = IK[t]
    for p in P:
        for s in S: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
    for s in S:
        kr('L2.E3.JAM_MESIN', ix(s=s), t, cap['jm_s'][s]); kr('L2.E3.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s])
    kr('L2.E3.UTIL_PENENTU', '', t, cap['umax'])
    for s in S:
        kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    for p in P:
        kr('L2.E3.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p]); kr('L2.E3.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    kr('L2.E3.VOL_IKUTAN', ix(b=BIK), t, k['bentuk'])
    for p in P: kr('L2.E3.KREDIT_IKUTAN', ix(p=p), t, KREDIT[t][p])
    kr('L2.E3.VOL_JUAL_IKUTAN', ix(b=BIK), t, k['ju']); kr('L2.E3.PDPT_IKUTAN', ix(b=BIK), t, k['pdpt'])
    kr('L2.E3.HPP_IKUTAN', ix(b=BIK), t, k['hpp']); kr('L2.E3.SALDO_IKUTAN', ix(b=BIK), t, k['ev'])
    for m in M:
        h = BH[t][m]
        kr('L2.E3.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E3.HARGA_BAHAN', ix(m=m), t, h['h']); kr('L2.E3.BELI_RP', ix(m=m), t, h['beli_rp'])
    for p in P: kr('L2.E3.ENERGI', ix(p=p), t, CO[t][p]['en']['tot'])
    kr('L2.E3.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_var'])
    for p in P: kr('L2.E3.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    kr('L2.E3.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik pabrik'])
    kr('L2.E3.POOL_PEML_MESIN_GERAK', '', t, c_['gerak']['pemeliharaan mesin'])
    for p in P: kr('L2.E3.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak'])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.SALDO_WIP', ix(p=p), t, c['wip1']); kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp'])
        kr('L2.E3.HPP', ix(p=p), t, c['hpp']); kr('L2.E3.AFKIR', ix(p=p), t, c['afk']); kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
    for p in P:
        for cc in C: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, x['rev'][(p, cc)]['neto'])
    kr('L2.E3.SALDO_ASET_LAIN', '', t, TB_[t]['aset1']); kr('L2.E3.SALDO_PROVISI_LAIN', '', t, TB_[t]['prov1'])
    kr('L2.E3.SALDO_UTANG_ROYALTI', '', t, ROY[t]['utang'])
    for p in P:
        for cc in C: kr('L3.PRD45.HARGA_DAFTAR', ix(p=p, c=cc), t, hdaftar(p, cc, t))
    kr('L3.PRD45.TARIF_DEPLESI', '', t, TB_[t]['tarif']); kr('L3.PRD45.TUTUP_TON', '', t, TB_[t]['tutup'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for id_ in ISI: assert id_ in di, id_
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
         'L2.E3.SALDO_WIP': 'PERS_WIP', 'L2.E3.SALDO_JADI': 'PERS_JADI', 'L2.E3.SALDO_IKUTAN': 'PERS_IKUTAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L2.E3.SALDO_ASET_LAIN': 'K3_ASET_ENGINE',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L2.E3.SALDO_PROVISI_LAIN': 'K3_PROVISI_ENGINE', 'L2.E3.SALDO_UTANG_ROYALTI': 'K3_UTANG_ROYALTI',
         'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
    else: assert v == 0 or id_ in ('L2.E3.STOK_UNIT', 'L2.E3.STOK_JADI_UNIT', 'L2.E3.STOK_IKUTAN_UNIT'), id_
for a, v in TB0.items(): assert abs(sa_sum.get(a, 0)) == abs(v), (a, sa_sum.get(a), v)
for a, v in sa_sum.items(): assert v == 0 or a in TB0, a
# akun neraca kunci Januari bergerak dari tb_awal: cek tanda konsisten (saldo bertanda sama dengan tb_awal untuk akun yang ada)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; tb_awal jumlah', sum(TB0.values()))
for b_ in KTRL['teks']: print(b_)
