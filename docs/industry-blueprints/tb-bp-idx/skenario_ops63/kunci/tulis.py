# Menulis kunci.csv dan kunci_rinci.csv OPS-63 dari hitung.py. Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops63/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
bad = [(t, n, float(z)) for t, n, z in periksa() if z]; assert not bad, bad
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
POS = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; RIN = [(r['id'], r['dimensi']) for r in rd(OUT + '/POS-RINCI.csv')]
AKTB = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
TIDAK_MUNCUL = {'HPP_JASA', 'PENJUALAN', 'PERS_BAHAN', 'ELIMINASI', 'MAP'}           # O.2

def pos(t):
    q = R[t]; z = F(0)
    return {'L1.13.PPH_YTD': q['ytd'], 'L1.13.PPH': q['pph'], 'L1.13.PAJAK_TANGGUHAN': q['b_pt'], 'L1.13.UTANG_PPH': q['upph'], 'L1.13.PPH_FINAL': z, 'L1.13.SALDO_PPH_FINAL': z,
            'L1.13.PPN_KELUARAN': q['ppn_k'], 'L1.13.DASAR_BELI_LAIN': q['dasar_lain'], 'L1.13.PPN_MASUKAN': q['ppn_m'], 'L1.13.SETOR_PPN': q['setor'], 'L1.13.SALDO_PPN': q['ppn'],
            'L1.13.OCI_UKUR_ULANG': q['oci'], 'L1.13.OCI_LINDUNG': z, 'L1.13.OCI': q['oci'], 'L1.13.AKUM_OCI': q['akum_oci'], 'L1.13.MODAL': q['modal'], 'L1.13.SALDO_LABA': q['sl'],
            'L1.15.PENDAPATAN': q['pend'], 'L1.15.HPP': q['hpp'], 'L1.15.LABA_KOTOR': q['lk'], 'L1.15.BEBAN_JUAL': q['bj'], 'L1.15.BEBAN_UMUM': q['bu'], 'L1.15.LAIN': q['lain'],
            'L1.15.EBIT': q['ebit'], 'L1.15.PENY_TOTAL': q['peny'], 'L1.15.EBITDA': q['ebitda'], 'L1.15.KEUANGAN': q['keu'], 'L1.15.LSP': q['lsp'], 'L1.15.LABA_BERSIH': q['lb'],
            'L1.15.LABA_KOMPREHENSIF': q['lb'] + q['oci'], 'L1.15.KAS': q['kas'], 'L1.15.MK_ASET': q['mka'], 'L1.15.MK_LIAB': q['mkl'], 'L1.15.TOTAL_ASET': q['aset'],
            'L1.15.TOTAL_LIAB': q['liab'], 'L1.15.EKUITAS': q['ek'], 'L1.15.AK_OPERASI': q['op'], 'L1.15.AK_INVESTASI': q['inv'], 'L1.15.AK_PENDANAAN_DASAR': q['fin0'],
            'L1.15.AK_PENDANAAN': q['fin'], 'L1.15.ARUS_KAS_BERSIH': q['bersih']}

def arus(t):                                                                                   # akun laba rugi: arus bulan itu (debit +)
    q, x, y, e = R[t], X8[t], X7[t], E7[t]; sg = lambda f: sum(SD[t][k][f] for k in K); k7 = q['k7']
    d = {'K8_PDPT_JASA': -sum(x['kotor'].values()), 'POTONGAN': sum(x['diskon'].values()), 'K8_POT_SLA': sum(x['sla'].values()), 'K8_PDPT_ULANG': -q['samping'],
         'K8_HPP': sum(x['barang'].values()), 'KAPITALISASI_BIAYA': -x['kapital'], 'K8_DINAS': sum(x['dinas'].values()), 'K8_SUBKON': sum(x['subkon'].values()), 'K8_LAIN': sum(x['lain'].values()), 'K8_BENCH': x['bench'], 'K18_BEBAN_AMORT_PENGEMBANGAN': x['amort'],
         'PDPT_KONSTRUKSI': -k7['pdpt'], 'HPP_BAHAN_KONTRAK': sum(y['bahan'].values()), 'HPP_SUBKON_KONTRAK': sum(e['subkon'].values()), 'HPP_SEWA_ALAT_KONTRAK': sum(e['sewa'].values()),
         'K7_HPP_MOBIL_DEMOB': sum(y['mobil'].values()), 'HPP_OVH_TUNDA': sum(y['tunda'].values()), 'HPP_PEMELIHARAAN': k7['garansi'], 'HPP_RUGI_KONTRAK': k7['b_rugi'], 'BEBAN_NRV': y['b_usang'],
         'IDLE': x['idle'] + y['idle'], 'JUAL_KHUSUS': q['khusus'],
         'GAJI_POKOK': sg('gaji'), 'UPAH_HARIAN': sg('harian'), 'THR': sg('thr'), 'BONUS': sg('bon'), 'BPJS_KES': sg('kes'), 'BPJS_JHT': sg('jht'), 'BPJS_JKK': sg('jkk'), 'BPJS_JKM': sg('jkm'), 'BPJS_JP': sg('jp'),
         'IMBALAN': q['imbal'], 'KIRIM': q['kirim'], 'KOMISI': q['komisi'], 'PROMOSI': q['promosi'], 'LISTING': q['listing'], 'CKPN_BEBAN': q['bck'],
         'JASA_MANAJEMEN': q['bersama'], 'AMORT_PREPAID': PPD[t]['amort'], 'PENY': q['peny_reg'], 'PENY_ROU': SEWA[t]['peny'], 'BUNGA_BANK': q['b_ki'] + q['b_rk'], 'BUNGA_SEWA': SEWA[t]['bunga'],
         'PDPT_BUNGA': -q['pb'], 'LAIN_LAIN': -q['lain_in'], 'LABA_JUAL_ASET': -q['laba_lepas'], 'PROVISI_BEBAN': q['prov_b'], 'PAJAK_KINI': q['pph'], 'PAJAK_TANGGUHAN': q['b_pt'],
         'VARIANS': F(0), 'VARIANS_KONTRAK': F(0), 'K20_BEBAN_AMORT_LUAR_HPP': F(0), 'PPH_FINAL': F(0), 'SELISIH_KURS': F(0), 'DERIVATIF_LR': F(0)}
    for n, z in zip(('PEML_ALAT', 'KENDARAAN', 'LISENSI', 'UTIL_OPS', 'ASURANSI_OPS', 'PELATIHAN', 'PEML_FASILITAS'), G8[3:]): d['K8_OVH_' + n] = x['tunai_pool'][z]
    for n, z in zip(('KANTOR_LAP', 'UTIL_LAP', 'PEML_ALAT', 'KESELAMATAN', 'ASURANSI_CAR', 'PENGAMANAN', 'UJI_MUTU'), G7[3:]): d['OVH_LAP_' + n] = y['tunai_pool'][z]
    for n in GAID: d['GA_' + n] = q['ga'][n]
    return d
def neraca(t):
    q, x, y = R[t], X8[t], X7[t]; k7 = q['k7']; z = F(0); s = lambda d: sum(d.values())
    return {'KAS': q['kas'], 'PIUTANG': s(q['piut']), 'CKPN': -s(q['ckpn']), 'UM_BELI': q['ump'], 'PREPAID': PPD[t]['akhir'], 'PPH25': q['p25_kum'], 'PPN_MASUK': q['pm_kum'],
            'ASET_TETAP': q['fa_h'], 'AKUM': -q['fa_ak'], 'ADP': q['adp'], 'ROU': SEWA[t]['rou'], 'ASET_PAJAK_TANGGUHAN': q['pt'],
            'K8_ASET_KONTRAK': s(x['wip']), 'K8_LIAB_MUKA': -s(x['muka']), 'K8_PERS_HABIS': x['pers'], 'K8_UM_DINAS': x['umd'], 'K18_ASET_PENGEMBANGAN': x['dev'],
            'ASET_KONTRAK': k7['aset'], 'LIAB_KONTRAK': -k7['liab'], 'UM_KONTRAK': -k7['um'], 'PIUTANG_RETENSI': k7['ret'], 'PROVISI_PEMELIHARAAN': -k7['peml'], 'PROVISI_RUGI_KONTRAK': -k7['rugi'],
            'PERS_MATERIAL': IV7[t]['v'], 'PENYISIHAN_PERS': -y['cad'],
            'UTANG_USAHA': -q['ub'], 'UTANG_LAIN': -q['ul'], 'AKRUAL': -q['akr'], 'UTANG_THR': -q['thr'], 'UTANG_GAJI': -q['ug'], 'UTANG_BPJS': -q['ubp'], 'UTANG_BONUS': -q['bon'], 'LIAB_IMBALAN': -q['imb'],
            'UTANG_PPH': -(q['upph'] + q['p25_kum']), 'UTANG_PPN': -(q['ppn'] + q['pm_kum']), 'UTANG_BANK': -(q['ki'] + q['rk']), 'LIAB_SEWA': -SEWA[t]['liab'], 'PROVISI': -q['prov'],
            'MODAL': -q['modal'], 'AKUM_OCI': -q['akum_oci'], 'SALDO_LABA': -q['sl'], 'UM_JUAL': z, 'PIUTANG_TALANGAN': z, 'KAS_DIBATASI_LAIN': z, 'DERIVATIF': z, 'UTANG_PPH_FINAL': z}

KU, AK, kum = [], {}, {}
for t in T:
    p = pos(t); assert set(p) == set(POS), set(p) ^ set(POS)
    for i in POS: KU.append([i, t, rnd(p[i])])
    for k_, z in arus(t).items(): kum[k_] = kum.get(k_, F(0)) + z
    n = neraca(t)
    assert sum(n.values()) == 0, (t, float(sum(n.values())))                                   # jumlah akun neraca nol (O.2)
    ak = {**n, **kum}; assert set(ak) == set(AKTB) - TIDAK_MUNCUL, set(ak) ^ (set(AKTB) - TIDAK_MUNCUL)
    for a_ in n: assert AKTB[a_] in ('aset', 'liabilitas', 'ekuitas'), a_
    for a_ in kum: assert AKTB[a_] in ('beban', 'pendapatan'), a_
    AK[t] = ak
    for k_ in AKTB:
        if k_ in ak: KU.append(['AKUN:' + k_, t, rnd(ak[k_])])
    # jembatan laba: akun laba rugi TB lawan laba bersih, memakai perbedaan yang disebut O.2
    pl = -sum(kum.values()); lb = sum(R[u]['lb'] for u in T[:T.index(t) + 1])
    j = sum(-X8[u]['bench'] - X8[u]['idle'] - X7[u]['idle'] for u in T[:T.index(t) + 1])
    assert pl - j == lb, (t, float(pl - j - lb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

def rinci(t):
    q, x, y, v, e = R[t], X8[t], X7[t], V8[t], E7[t]; kk = y['k']; k = lambda f: {r: kk[r][f] for r in R7}
    return {'L3.OPS63.HARGA_EFEKTIF_HW': x['h_hw'], 'L3.OPS63.HARGA_EFEKTIF_LIS': x['h_ls'],
            'L3.OPS63.FSLI_5': sum(x['subkon'].values()) + sum(e['ss'].values()), 'L3.OPS63.FSLI_10': q['k7']['aset'] + sum(x['wip'].values()),
            'L3.OPS63.FSLI_11': q['k7']['liab'] + kk[PR]['um'] + sum(x['muka'].values()),
            'L2.E8.VOL_KERJA_P': v['kerja'], 'L2.E8.PDPT_NETO': x['neto'], 'L2.E8.IF_PDPT_INTERNAL': x['internal'], 'L2.E8.ASET_BELUM_TAGIH': x['wip'], 'L2.E8.DIAKUI_DARI_MUKA': x['diakui'],
            'L2.E8.TAGIHAN': x['tagihan'], 'L2.E8.IF_DASAR_PPN': x['dasar_ppn'], 'L2.E8.JAM_TERSEDIA': v['sedia'], 'L2.E8.JAM_DIBUTUHKAN': v['butuh'], 'L2.E8.TERSERAP_PCT': v['terserap'], 'L2.E8.JAM_ORANG_P': v['jo'],
            'L2.E8.PAKAI': PK[t], 'L2.E8.BELI_RP': {m: IV8[m][t]['rp'] for m in M8}, 'L2.E8.SALDO_BAHAN': {m: IV8[m][t]['v'] for m in M8}, 'L2.E8.BIAYA_DINAS': x['dinas'],
            'L2.E8.AMORT_PENGEMBANGAN': x['amort'], 'L2.E8.UPAH_VARIABEL': SD[t]['LANGSUNG']['harian'], 'L2.E8.FAKTOR_SERAP': x['fs'], 'L2.E8.OVH_PRODUK': x['ovh'], 'L2.E8.UPAH_PRODUK': x['upah'],
            'L2.E8.BENCH': x['bench'], 'L2.E8.HPP': x['hpp_p'],
            'L2.E7.NILAI_EFEKTIF': e['eff'], 'L2.E7.EV_BULAN': e['ev'], 'L2.E7.PROGRES_KUM': e['prog'], 'L2.E7.EAC': k('eac'), 'L2.E7.POC_KUM': k('poc'), 'L2.E7.PDPT_POC': k('pdpt'),
            'L2.E7.TAGIH_PIUTANG': k('tagih'), 'L2.E7.BELI_RP': {M7: IV7[t]['rp']}, 'L2.E7.BIAYA_SUBKON_SEWA': e['ss'], 'L2.E7.UPAH_PROYEK': y['upah'], 'L2.E7.IDLE': y['idle'],
            'L2.E7.OVH_PROYEK': y['ovh'], 'L2.E7.BIAYA_KONTRAK': k('biaya')}
RR_ = []
for t in T:
    d = rinci(t); assert set(d) == {i for i, _ in RIN}
    for i, dim in RIN:
        z = d[i]
        if dim == '-': RR_.append([i, '', t, dec(z)]); continue
        hs = dim.split(','); en = 'E8' if '.E8.' in i else 'E7'
        assert isinstance(z, dict)
        for kunci, n in z.items():
            tup = kunci if isinstance(kunci, tuple) else (kunci,)
            assert len(tup) == len(hs) and all(a_ in ANG[(en, h)] for a_, h in zip(tup, hs)), (i, kunci)
            RR_.append([i, '|'.join(f'{h}={a_}' for h, a_ in zip(hs, tup)), t, dec(n)])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RR_)
# tb_awal selaras dengan saldo pembuka
assert sum(TB0.values()) == 0 and -TB0['UTANG_PPH'] == s0('L1.13.UTANG_PPH') and -TB0['UTANG_PPN'] == s0('L1.13.SALDO_PPN') and 'K8_UTANG_GAJI' not in TB0
assert TB0['KAS'] == s0('L1.15.KAS') and TB0['SALDO_LABA'] == -s0('L1.13.SALDO_LABA') and TB0['UTANG_GAJI'] == -sumK('L1.9.UTANG_GAJI')
if __name__ == '__main__': print('kunci.csv', len(KU), '| pos', len(POS) * 3, 'akun', len(AK[T[0]]), 'x 3 | kunci_rinci.csv', len(RR_), '| pemeriksaan', len(periksa()), 'lulus')
