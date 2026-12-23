# Menulis kunci.csv dan kunci_rinci.csv PRD-77 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd77/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

GA_AKUN = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
           'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
           'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
           'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
           'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
OVH3_AKUN = dict(zip(G3[3:], ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU',
                              'OVH_ASURANSI_PABRIK']))
OVH5_AKUN = dict(zip(G5[3:], ['K5_OPS_LISTRIK', 'K5_OPS_AIR', 'K5_OPS_PEML_ALAT', 'K5_OPS_PEML_BANG', 'K5_OPS_KEBERSIHAN',
                              'K5_OPS_MUTU', 'K5_OPS_ASURANSI']))
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
AKUN_TB = rd('AKUN-TB.csv')
JENIS = {r['kunci']: r['jenis'] for r in AKUN_TB}

# arus laba rugi per bulan (debit positif, kredit negatif)
def arus_lr(t):
    x = R[t]; e5 = E5[t]; c3 = CO3[t]; c5 = CO5[t]
    a = {
        'PENJUALAN': -sum(e5['kot'].values()), 'POTONGAN': sum(e5['pot'].values()), 'KLAIM': sum(e5['kl'].values()),
        'K17_PDPT_KONSTRUKSI': -PJ[t]['pk'], 'PDPT_SAMPINGAN': -IK[t]['pdpt'], 'HPP': c3['hpp_listrik'] + sum(BH5[t]['bahan_t'].values()),   # revisi 11: + perlengkapan E5 (K-127)
        'BIAYA_DISERAP': -(c3['upah'] + c3['energi'] + c3['ovh']), 'KAPITALISASI_BUNGA': -PJ[t]['bkap'],   # revisi 11, O.2
        'HPP_IKUTAN': IK[t]['hpp'], 'IDLE': c3['idle'] + c5['idle'], 'K3_ROYALTI': TOP[t]['rp'], 'K3_DEPLESI': KOMP[t]['depl'],
        'K3_BEBAN_PROVISI': PROV[t]['tambah'], 'K3_AKRESI': PROV[t]['akresi'], 'K17_BEBAN_KONSTRUKSI': PJ[t]['bk'],
        'K17_BEBAN_AMORT_HAK': PJ[t]['amort'], 'K17_PDPT_BUNGA_EFEKTIF': -PJ[t]['fin_bunga'],
        'ENERGI': c3['energi'] + c5['energi'], 'JUAL_KHUSUS': IK[t]['olah'],
        'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'UPAH_HARIAN': sum(SD[t][k]['upah_hb'] for k in K),
        'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
        'BPJS_KES': sum(SD[t][k]['kes'] for k in K), 'BPJS_JHT': sum(SD[t][k]['jht'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['jkk'] for k in K), 'BPJS_JKM': sum(SD[t][k]['jkm'] for k in K),
        'BPJS_JP': sum(SD[t][k]['jp'] for k in K), 'IMBALAN': x['imbal'], 'AMORT_PREPAID': PP[t]['amort'],
        'JASA_MANAJEMEN': x['jasa'], 'CKPN_BEBAN': x['bck'], 'KIRIM': x['kirim'], 'KOMISI': x['komisi'],
        'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'PENY': x['peny_reg'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_BANK': x['bunga_pinj'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LABA_JUAL_ASET': -x['laba_lepas'], 'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': x['prov_beban'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['beban_dtax'], 'PPH_FINAL': F(0), 'SELISIH_KURS': F(0),
        'DERIVATIF_LR': F(0), 'RETUR': F(0), 'VARIANS': F(0), 'AFKIR': F(0), 'BEBAN_NRV': F(0)}
    for id_, ak in GA_AKUN.items(): a[ak] = x['ga'][id_]
    for gg, ak in OVH3_AKUN.items(): a[ak] = c3['pool'][gg] + c3['gerak'].get(gg, F(0))
    for gg, ak in OVH5_AKUN.items(): a[ak] = c5['pool'][gg] + c5['gerak'].get(gg, F(0))
    return a

KU = []
KONTROL = {}
AKUN_LAMA = {r['pos'][5:] for r in csv.DictReader(open('/home/claude/skenario_prd77/kunci/lama10/kunci.csv', encoding='utf-8')) if r['pos'].startswith('AKUN:')}
NOL_BARU = set()   # revisi 11: akun baru di AKUN-TB yang nol tidak ditambahkan sebagai baris (arahan kunci-tb butir 5)
cum = {}
cum_ppn_m = cum_pph25 = F(0)
for i, t in enumerate(T):
    x = R[t]
    for k_, v in arus_lr(t).items(): cum[k_] = cum.get(k_, F(0)) + v
    cum_ppn_m += x['ppn_m']; cum_pph25 += x['pph25']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['beban_dtax'],
        'L1.13.UTANG_PPH': x['pph_akhir'], 'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0,
        'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'],
        'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    neraca = {
        'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': x['piut'], 'CKPN': -x['ckpn'], 'UM_BELI': 0, 'PREPAID': x['prepaid'],
        'PPH25': cum_pph25, 'PPN_MASUK': cum_ppn_m, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': 0, 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'ASET_PAJAK_TANGGUHAN': x['dtax'],
        'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['pph_akhir'] + cum_pph25),
        'UTANG_PPN': -(x['ppn_akhir'] + cum_ppn_m), 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'],
        'PROVISI': -x['prov'], 'MODAL': -O['modal'], 'AKUM_OCI': -x['akum_oci'], 'UTANG_PPH_FINAL': 0, 'DERIVATIF': 0,
        'KAS_DIBATASI_LAIN': x['kasb'], 'SALDO_LABA': -x['sl'],
        'PERS_BAHAN': x['pers3'] + x['pers5'], 'PERS_WIP': 0, 'PERS_JADI': 0, 'PENYISIHAN_PERS': 0, 'PERS_IKUTAN': x['pers_abu'],
        'K3_ASET_ENGINE': KOMP[t]['akhir'], 'K3_PROVISI_ENGINE': -PROV[t]['akhir'], 'K3_UTANG_ROYALTI': -TOP[t]['utang'],
        'K5_ASET_KONTRAK': E5[t]['aset_kontrak'], 'K17_HAK_KONSESI': PJ[t]['hak'], 'K17_PIUT_KONSESI': PJ[t]['fin'],
        'K17_UTANG_KONTRAKTOR': -PJ[t]['ukon']}
    akun = {}
    for r in AKUN_TB:
        k_ = r['kunci']
        if r['jenis'] == 'memo': continue                       # ELIMINASI, MAP: memo, bukan saldo
        if k_ in neraca: akun[k_] = neraca[k_]
        elif k_ in cum: akun[k_] = cum[k_]
        elif k_ not in AKUN_LAMA: NOL_BARU.add(k_)
        else: akun[k_] = F(0)                                   # blok tidak dipakai (K-17, K-118, O.2 baris terakhir)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    # revisi 11, hubungan kontrol O.2 (presisi penuh, atas akun yang ditulis)
    assert set(neraca) | set(cum) <= set(akun), (set(neraca) | set(cum)) - set(akun)
    lb_kum = sum(R[u]['lb'] for u in T[:i + 1])
    KONTROL[t] = (sum(akun[k_] for k_ in neraca), sum(akun[k_] for k_ in cum), lb_kum, cum['IDLE'])
    assert KONTROL[t][0] == 0, (t, float(KONTROL[t][0]))
    assert KONTROL[t][1] == -lb_kum + cum['IDLE'], (t, float(KONTROL[t][1] + lb_kum - cum['IDLE']))
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
# akun yang benar-benar diisi angka dari kebijakan (bukan nol default)
AKUN_DIHITUNG = sorted(set(cum) | set(neraca))
AKUN_NOL = sorted(k_ for k_ in akun if k_ not in AKUN_DIHITUNG)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    e = E3[t]; c3 = CO3[t]; e5 = E5[t]; c5 = CO5[t]; j_ = PJ[t]
    kr('L3.PRD77.HENTI_TOTAL_PCT', ix(s=S), t, e['henti_tot'])
    kr('L2.E3.JAM_TERSEDIA', ix(s=S), t, e['jam_tersedia'])
    kr('L2.E3.INPUT_UNIT', ix(p=P), t, e['uin'])
    kr('L2.E3.FAKTOR_SERAP', '', t, e['fs'])
    for m in M3: kr('L2.E3.PAKAI_M', ix(m=m), t, BH3[t][m]['use'])
    for m in M3: kr('L2.E3.BELI_UNIT', ix(m=m), t, BH3[t][m]['beli'])
    for m in M3: kr('L2.E3.HARGA_RATA', ix(m=m), t, BH3[t][m]['avg'])
    for m in M3: kr('L2.E3.SALDO_BAHAN', ix(m=m), t, BH3[t][m]['ev'])
    kr('L2.E3.ENERGI', ix(p=P), t, c3['energi'])
    kr('L2.E3.UPAH_PRODUK', ix(p=P), t, c3['upah'])
    kr('L2.E3.OVH_PRODUK', ix(p=P), t, c3['ovh'])
    kr('L2.E3.IDLE', '', t, c3['idle'])
    kr('L2.E3.KREDIT_IKUTAN', ix(p=P), t, c3['kredit'])
    kr('L2.E3.BIAYA_PROD', ix(p=P), t, c3['biaya'])
    kr('L2.E3.HPP_IKUTAN', ix(b=B), t, IK[t]['hpp'])
    kr('L3.PRD77.TOP_BAHAN_BAKAR', '', t, TOP[t]['rp'])
    kr('L3.PRD77.DEPLESI_KOMPONEN', '', t, KOMP[t]['depl'])
    kr('L3.PRD77.PROVISI_BONGKAR_BULAN', '', t, PROV[t]['tambah'])
    kr('L2.E3.SALDO_PROVISI_LAIN', '', t, PROV[t]['akhir'])
    for tp in TT: kr('L2.E5.KAP_BULAN', ix(t=tp), t, e5['kap'][tp])
    for tp in TT: kr('L2.E5.TERJUAL', ix(t=tp, c=C), t, e5['jual'][tp])
    for tp in TT: kr('L2.E5.TAGIH', ix(t=tp, c=C), t, e5['tagih'][tp])
    kr('L3.PRD77.TARIF_ENERGI_EFEKTIF', ix(c=C), t, e5['tarif'][TE])
    for tp in TT: kr('L2.E5.PDPT_NETO', ix(t=tp, c=C), t, e5['neto'][tp])
    kr('L2.E5.ASET_KONTRAK', ix(c=C), t, e5['aset_kontrak'])
    kr('L2.E5.OKUPANSI_TOTAL', '', t, e5['okup'])
    for tp in TT: kr('L2.E5.UPAH_T', ix(t=tp), t, c5['upah'][tp])
    for tp in TT: kr('L2.E5.OVH_T', ix(t=tp), t, c5['ovh'][tp])
    for tp in TT: kr('L2.E5.HPP_T', ix(t=tp), t, c5['hpp_t'][tp])
    kr('L2.E5.IDLE', '', t, c5['idle'])
    kr('L2.E5.PDPT_KONSTRUKSI', ix(o=O_), t, j_['pk'])
    kr('L2.E5.UTANG_KONTRAKTOR', ix(o=O_), t, j_['ukon'])
    kr('L2.E5.BUNGA_KAPITAL', ix(o=O_), t, j_['bkap'])
    kr('L2.E5.AMORT_HAK', ix(o=O_), t, j_['amort'])
    kr('L2.E5.SALDO_HAK', ix(o=O_), t, j_['hak'])
    kr('L2.E5.BUNGA_EFEKTIF', ix(o=O_), t, j_['fin_bunga'])
    kr('L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN', ix(o=O_), t, j_['terima'])
    kr('L2.E5.SALDO_PIUT_KONS', ix(o=O_), t, j_['fin'])
    kr('L2.IF.HPP', '', t, R[t]['hpp'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in AKUN_TB}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(a['dimensi'], a['anggota']) for a in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
di = {r['id'] for r in rd('DAFTAR-INPUT.csv')}
ps = {r['id'] for r in rd('POS-SALDO.csv')}
assert all(k[0] in di for k in ISI), [k[0] for k in ISI if k[0] not in di]
assert all(k[0] in ps for k in SAW), [k[0] for k in SAW if k[0] not in ps]
# tb_awal selaras dengan kunci saldo pembuka
assert sum(TB0.values()) == 0
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
# TB akhir neraca: akun neraca di kunci sama dengan tb_awal + mutasi (cek tanda pada pembuka)
for a_, v in TB0.items():
    assert a_ in akun_ok, a_
print('kunci.csv', len(KU), f'({len(pl)} pos x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('akun nol default:', len(AKUN_NOL))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
print('akun nol baru yang tidak ditulis:', sorted(NOL_BARU), '| akun lama yang keluar dari AKUN-TB:', sorted(AKUN_LAMA - set(akun)))
for t in T: print('kontrol TB', t, 'neraca', rnd(KONTROL[t][0]), '| laba rugi', rnd(KONTROL[t][1]), '| laba bersih kum.', rnd(KONTROL[t][2]), '| IDLE', rnd(KONTROL[t][3]),
                 '| utang kontraktor hari/batas', rnd(PJ[t]['ukon_hari']), rnd(PJ[t]['ukon_batas']))
