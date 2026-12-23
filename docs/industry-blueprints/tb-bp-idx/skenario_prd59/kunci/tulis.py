# Menulis kunci.csv dan kunci_rinci.csv PRD-59 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd59/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- arus akun laba rugi per bulan (O.2), debit positif
GA_AKUN = ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL', 'GA_IZIN',
           'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK', 'GA_LAIN_UMUM']
def arus_lr(t):
    x = R[t]; kb = KB[t]; pb = PB[t]
    p3, p4 = pb['pool'], kb['pool']; g3, g4 = pb['gerak'], kb['gerak']
    d = {
        'PENJUALAN': -(sum(r['kot'] for r in pb['rev'].values()) + sum(r['kot'] for r in kb['rev'].values())),
        'POTONGAN': sum(r['pot'] for r in pb['rev'].values()) + sum(r['pot'] for r in kb['rev'].values()),
        'KLAIM': F(0),
        'RETUR': sum(r['ret'] for r in pb['rev'].values()) + sum(r['ret'] for r in kb['rev'].values()),
        'PDPT_SAMPINGAN': -(pb['IK']['pdpt'] + kb['jarang']),
        'JUAL_KHUSUS': x['jual_engine'],
        'HPP_IKUTAN': pb['IK']['hpp'],
        'HPP': sum(pb['CO'][p]['hpp'] for p in P3) + kb['KY']['hpp'],
        # revisi 11 (O.2, K-34, K-134): pengurang beban = -(konversi pabrik per produk + konversi kebun per kohort)
        'BIAYA_DISERAP': -(sum(pb['CO'][p]['upah'] + pb['CO'][p]['en'] + pb['CO'][p]['ovh'] for p in P3)
                           + sum(kb['KO'][h]['upah'] + kb['KO'][h]['ovh'] for h in H)),
        'AFKIR': sum(pb['CO'][p]['afk'] for p in P3),
        'IDLE': pb['idle'] + kb['idle'],
        'K3_ROYALTI': pb['pungut'], 'K3_DEPLESI': pb['depl'],
        'BEBAN_DEPLESI': kb['kemat'], 'SUSUT_PERS': kb['KY']['susut_rp'], 'UNTUNG_NW': -kb['untung'],
        'ENERGI': sum(pb['en'].values()),
        'OVH_LISTRIK': p3['listrik pabrik'] + g3['listrik pabrik'], 'OVH_AIR': p3['air dan utilitas'] + g3['air dan utilitas'],
        'OVH_PEML_MESIN': p3['pemeliharaan alat'] + g3['pemeliharaan alat'], 'OVH_PEML_BANG': p3['pemeliharaan bangunan'],
        'OVH_RT_PABRIK': p3['rumah tangga, izin, dan keamanan'], 'OVH_MUTU': p3['mutu dan uji kadar air'],
        'OVH_ASURANSI_PABRIK': p3['asuransi pabrik'],
        'OVH_T_LISTRIK': p4['listrik dan air kebun'] + g4['listrik dan air kebun'],
        'OVH_T_SANITASI': p4['perlindungan hutan'] + g4['perlindungan hutan'],
        'OVH_T_PEML_KDG': p4['pemeliharaan jalan dan alat kebun'], 'OVH_T_RT_FARM': p4['kamp dan logistik'],
        'OVH_T_LAB_KESEHATAN': p4['inventarisasi dan plot ukur'], 'OVH_T_ASURANSI_TERNAK': p4['asuransi tanaman'],
        'VARIANS': F(0),
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['jp'] for k in K),
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'IMBALAN': x['imbal'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': F(0),
        'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': sum(x['bunga'].values()), 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': F(0),
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pajak_tg'],
        'PPH_FINAL': F(0), 'SELISIH_KURS': F(0), 'DERIVATIF_LR': F(0), 'BEBAN_NRV': F(0)}
    for a, id_ in zip(GA_AKUN, GA_IDS): d[a] = x['ga'][id_]
    return d

# ---------------------------------------------------------------- kunci.csv
KU = []
KONTROL = {}
cum = {}
cum_bs = dict(ppn_k=F(0), setor=F(0), ppn_m=F(0), pph=F(0), pph25=F(0))
LR_LAST = {}
for i, t in enumerate(T):
    x = R[t]; kb = KB[t]; pb = PB[t]
    cum_bs['ppn_k'] += x['ppn_k']; cum_bs['setor'] += x['setor']; cum_bs['ppn_m'] += x['ppn_m']
    cum_bs['pph'] += x['pph']; cum_bs['pph25'] += x['pph25']
    for k_, v_ in arus_lr(t).items(): cum[k_] = cum.get(k_, F(0)) + v_
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pajak_tg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'] - (R[T[i - 1]]['oci'] if i else sa('L1.13.AKUM_OCI')), 'L1.13.OCI_LINDUNG': 0,
        'L1.13.OCI': x['oci'] - (R[T[i - 1]]['oci'] if i else sa('L1.13.AKUM_OCI')), 'L1.13.AKUM_OCI': x['oci'],
        'L1.13.MODAL': x['ek'] - x['sl'] - x['oci'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'] - (R[T[i - 1]]['oci'] if i else sa('L1.13.AKUM_OCI')),
        'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'],
        'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': PP[t]['akhir'],
        'PERS_BAHAN': pb['pers_bahan'] + kb['pers_bahan'], 'PERS_WIP': pb['pers_wip'], 'PERS_JADI': pb['pers_jadi'],
        'PERS_IKUTAN': pb['IK']['ev'], 'PERS_PANEN': kb['KY']['v1'], 'ASET_BIO_BIAYA': kb['bio_biaya'], 'ASET_BIO_NW': kb['bio_nw'],
        'K3_ASET_ENGINE': pb['jalan1'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': LS[t]['rou'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'K3_UTANG_ROYALTI': -pb['royal1'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -LS[t]['liab'], 'UTANG_BANK': -sum(x['loan'].values()),
        'UTANG_PPN': -(sa('L1.13.SALDO_PPN') + cum_bs['ppn_k'] - cum_bs['setor']), 'PPN_MASUK': cum_bs['ppn_m'],
        'UTANG_PPH': -(sa('L1.13.UTANG_PPH') + cum_bs['pph']), 'PPH25': cum_bs['pph25'], 'MODAL': -(x['ek'] - x['sl'] - x['oci']),
        'SALDO_LABA': -x['sl']}   # revisi 11: saldo akhir, termasuk laba berjalan (O.2: jumlah akun neraca nol)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v_ in pos.items(): KU.append([k_, t, rnd(v_)])
    for k_, v_ in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v_)])
    for k_ in cum: KU.append(['AKUN:' + k_, t, rnd(cum[k_])])
    # revisi 11, hubungan kontrol O.2 (presisi penuh)
    lb_kum = sum(R[u]['lb'] for u in T[:i + 1])
    KONTROL[t] = (sum(akun.values()), sum(cum.values()), lb_kum, cum['IDLE'])
    assert sum(akun.values()) == 0, (t, float(sum(akun.values())))
    assert sum(cum.values()) == -lb_kum + cum['IDLE'], (t, float(sum(cum.values()) + lb_kum - cum['IDLE']))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v_): KR.append([id_, idx, t, f"{float(F(v_)):.6f}"])
for t in T:
    kb, pb, cap = KB[t], PB[t], CAP[t]
    for h in H:
        q = KQ[t][h]; ko = kb['KO'][h]
        kr('L3.PRD59.TANAM_POHON', ix(h=h), t, q['masuk']); kr('L2.E4.MATI', ix(h=h), t, q['mati'])
        kr('L2.E4.CULL', ix(h=h), t, q['jarang']); kr('L2.E4.PANEN', ix(h=h), t, q['tebang'])
        kr('L2.E4.POP', ix(h=h), t, q['pop1']); kr('L2.E4.EKOR_HARI', ix(h=h), t, q['eh'])
        kr('L2.E4.BOBOT', ix(h=h), t, q['bobot']); kr('L2.E4.KG_HIDUP', ix(h=h), t, q['kg_hidup'])
        kr('L2.E4.PANEN_KG', ix(h=h), t, q['m3_tebang'])
        kr('L2.E4.BELI_MASUK', ix(h=h), t, ko['bibit']); kr('L2.E4.UPAH_H', ix(h=h), t, ko['upah'])
        kr('L2.E4.OVH_H', ix(h=h), t, ko['ovh']); kr('L2.E4.KEMATIAN_RP', ix(h=h), t, ko['kemat'])
        kr('L2.E4.BIO_BIAYA', ix(h=h), t, ko['bio1']); kr('L2.E4.ADJ_LEPAS', ix(h=h), t, ko['lepas'])
        kr('L2.E4.UBAH_NW', ix(h=h), t, ko['untung']); kr('L2.E4.PDPT_AFKIR', ix(h=h), t, ko['jarang_jual'])
    kr('L2.E4.UTIL_RATA', '', t, UTIL4[t]); kr('L2.E4.UPAH_VARIABEL', '', t, UPAH4[t])
    kr('L2.E4.JUAL_P', ix(p=KAYU), t, kb['KY']['jual']); kr('L2.E4.HPP_KG', ix(p=KAYU), t, kb['KY']['hpp_m3'])
    kr('L2.E4.SALDO_HASIL', ix(p=KAYU), t, kb['KY']['v1'])
    for p in P3:
        kr('L2.E3.VOL_PROD', ix(p=p), t, PR[t][p]['prod'])
        for s in S3: kr('L2.E3.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for s in S3:
        kr('L2.E3.SHIFT_AKTIF', ix(s=s), t, cap['shift'][s]); kr('L2.E3.BIAYA_SHIFT', ix(s=s), t, cap['biaya_shift'][s])
    kr('L2.E3.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E3.IDLE', '', t, pb['idle'])
    for m in M3: kr('L2.E3.BELI_RP', ix(m=m), t, pb['BH'][m]['beli_rp'])
    kr('L2.E3.UPAH_VARIABEL', '', t, cap['upah_harian'])
    for p in P3:
        c = pb['CO'][p]
        kr('L2.E3.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E3.BIAYA_PROD', ix(p=p), t, c['biaya'])
        kr('L2.E3.HPP_UNIT', ix(p=p), t, c['cpp']); kr('L2.E3.AFKIR', ix(p=p), t, c['afk'])
        kr('L2.E3.SALDO_JADI', ix(p=p), t, c['fg1'])
        for cc in C3: kr('L2.E3.PDPT_NETO', ix(p=p, c=cc), t, pb['rev'][(p, cc)]['neto'])
    kr('L3.PRD59.PUNGUTAN_BULAN', '', t, pb['pungut']); kr('L3.PRD59.PENY_JALAN', '', t, pb['depl'])
    kr('L2.E3.SALDO_ASET_LAIN', '', t, pb['jalan1']); kr('L2.IF.PDPT_INTERNAL', '', t, R[t]['internal'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SAW: assert id_ in ps, id_
assert sum(TB_AWAL.values()) == 0
# tb_awal selaras dengan saldo_awal
mapsa = {'KAS': sa('L1.15.KAS'), 'PIUTANG': sum(sa('L1.14.PIUTANG', c=c) for c in C_L1), 'CKPN': -sum(sa('L1.14.CKPN_SALDO', c=c) for c in C_L1),
         'PREPAID': sa('L1.12.PREPAID_SALDO'),
         'PERS_BAHAN': sum(sa('L2.E3.SALDO_BAHAN', m=m) for m in M3) + sum(sa('L2.E4.SALDO_BAHAN', m=m) for m in M4),
         'PERS_WIP': sum(sa('L2.E3.SALDO_WIP', p=p) for p in P3), 'PERS_JADI': sum(sa('L2.E3.SALDO_JADI', p=p) for p in P3),
         'PERS_IKUTAN': sa('L2.E3.SALDO_IKUTAN', b=IKUT), 'PERS_PANEN': sa('L2.E4.SALDO_HASIL', p=KAYU),
         'ASET_BIO_BIAYA': sum(sa('L2.E4.BIO_BIAYA', h=h) for h in H), 'ASET_BIO_NW': sum(sa('L2.E4.ADJ_NW', h=h) for h in H),
         'K3_ASET_ENGINE': sa('L2.E3.SALDO_ASET_LAIN'), 'ASET_TETAP': sum(sa('L1.11.HARGA', a=a) for a in A),
         'AKUM': -sum(sa('L1.11.AKUM', a=a) for a in A), 'UTANG_USAHA': -sa('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -sa('L1.14.UTANG_LAIN'),
         'AKRUAL': -sa('L1.12.AKRUAL'), 'K3_UTANG_ROYALTI': -sa('L2.E3.SALDO_UTANG_ROYALTI'),
         'UTANG_THR': -sum(sa('L1.9.UTANG_THR', k=k) for k in K), 'UTANG_GAJI': -sum(sa('L1.9.UTANG_GAJI', k=k) for k in K),
         'UTANG_BPJS': -sum(sa('L1.9.UTANG_BPJS', k=k) for k in K), 'LIAB_IMBALAN': -sa('L1.9.LIAB_IMBALAN'),
         'UTANG_PPN': -sa('L1.13.SALDO_PPN'), 'UTANG_BANK': -sum(sa('L1.12.PINJAMAN', f=f) for f in FAS),
         'MODAL': -sa('L1.13.MODAL'), 'SALDO_LABA': -sa('L1.13.SALDO_LABA')}
for a, val in TB_AWAL.items(): assert mapsa[a] == val, (a, mapsa[a], val)
# register aset: harga & akum awal sama dengan saldo awal
for a in A:
    if s_('L1.11.HARGA_AWAL', '*', a=a) is not None:
        assert F(s_('L1.11.HARGA_AWAL', '*', a=a)) == sa('L1.11.HARGA', a=a) and F(s_('L1.11.AKUM_AWAL', '*', a=a)) == sa('L1.11.AKUM', a=a), a
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
assert len(KU) == len(set((r[0], r[1]) for r in KU))
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v_ in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v_ = kv.split('=', 1); assert (d, v_) in angset, (row[0], kv)
bad = [(t, n, float(v_)) for t, n, v_ in periksa() if v_ != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + akun)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
for t in T: print('kontrol TB', t, 'neraca', rnd(KONTROL[t][0]), '| laba rugi', rnd(KONTROL[t][1]), '| laba bersih kum.', rnd(KONTROL[t][2]), '| IDLE', rnd(KONTROL[t][3]), '| DISERAP', [r[2] for r in KU if r[0] == 'AKUN:BIAYA_DISERAP' and r[1] == t][0])
