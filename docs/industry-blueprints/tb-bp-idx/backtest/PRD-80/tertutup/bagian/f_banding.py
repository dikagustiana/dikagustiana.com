# ================================================================== banding lawan keluaran mesin
def kunci_laporan(t):
    x = R[t]
    return {'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': O['oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}

def arus_lr(t):
    x = R[t]; c_ = CO[t]['_']; eg = EG[t]
    sd = lambda key: sum(SD[t][k][key] for k in K)
    d = {'PENJUALAN': -sum(v['kot'] for v in x['rev'].values()), 'POTONGAN': sum(v['pot'] for v in x['rev'].values()),
        'KLAIM': sum(v['kl'] for v in x['rev'].values()), 'RETUR': sum(v['ret'] for v in x['rev'].values()),
        'PDPT_SAMPINGAN': -x['pd_ik'], 'HPP': x['hpp_p'], 'AFKIR': x['afk'], 'IDLE': x['idle'], 'VARIANS': 0, 'HPP_IKUTAN': x['hpp_ik'],
        'ENERGI': x['energi'],
        'OVH_LISTRIK': c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik'],
        'OVH_AIR': c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': c_['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': c_['pool']['rumah tangga pabrik'],
        'OVH_MUTU': c_['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': c_['pool']['asuransi pabrik'],
        'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': SD[t]['LANGSUNG']['upah_hb'], 'THR': sd('thr'), 'BONUS': sd('bon'),
        'BPJS_KES': sd('kes'), 'BPJS_JHT': sd('jht'), 'BPJS_JKK': sd('jkk'), 'BPJS_JKM': sd('jkm'), 'BPJS_JP': sd('jp'),
        'IMBALAN': x['imbal'], 'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'JUAL_KHUSUS': x['olah_ik'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'], 'LABA_JUAL_ASET': -x['laba_lepas'],
        'LAIN_LAIN': -x['lain_in'], 'PROVISI_BEBAN': x['prov_beban'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['pt'],
        'K3_DEPLESI': eg['depl'], 'K3_BEBAN_PROVISI': eg['tambah'], 'K3_AKRESI': eg['akresi'], 'SELISIH_KURS': 0, 'K3_ROYALTI': 0,
        'BEBAN_NRV': 0, 'PPH_FINAL': 0, 'DERIVATIF_LR': 0}
    for id_ in GA_ID: d[GA_AKUN[id_]] = x['ga'][id_]
    return d

def rinci_semua(t):
    """semua pos engine/lapis khusus yang dihitung tangan: {(id, indeks): nilai}"""
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; eg = EG[t]
    H = {}
    def put(id_, idx, v): H[(id_, idx)] = v
    for s in S:
        qs = ix(('s', s))
        put('L2.E3.HENTI_PCT', qs, henti(s, t)); put('L2.E3.JAM_TERSEDIA', qs, cap['avail'][s]); put('L2.E3.KAP_BULAN', qs, cap['kap'][s])
        put('L2.E3.JAM_MESIN', qs, cap['jm_s'][s]); put('L2.E3.JAM_ORANG', qs, cap['jo_s'][s]); put('L2.E3.UTILISASI', qs, cap['util'][s])
        put('L2.E3.SHIFT_AKTIF', qs, 0); put('L2.E3.BIAYA_SHIFT', qs, 0); put('L2.E3.HC_STASIUN', qs, cap['hc'][s])
        for p in P:
            q = ix(('p', p), ('s', s))
            put('L2.E3.INPUT_STASIUN', q, PR[t][p]['uin'][s]); put('L2.E3.OUTPUT_STASIUN', q, PR[t][p]['uout'][s])
            put('L2.E3.REND_EF', q, REND[t][p][s]); put('L2.E3.JAM_MESIN_UNIT', q, cap['JMU'][(p, s)])
            put('L2.E3.JAM_ORANG_UNIT', q, cap['JOU'][(p, s)])
            for j in J: put('L2.E3.ENERGI_UNIT', ix(('p', p), ('s', s), ('j', j)), en_unit(p, s, j, t))
    put('L2.E3.UTIL_PENENTU', '', cap['umax']); put('L2.E3.FAKTOR_SERAP', '', cap['fs']); put('L2.E3.IDLE', '', c_['idle'])
    put('L2.E3.UPAH_VARIABEL', '', UPAHVAR[t]['tot']); put('L2.E3.IF_UPAH_VARIABEL', '', UPAHVAR[t]['tot'])
    for g_, nm in [('listrik pabrik', 'LISTRIK'), ('air dan utilitas', 'AIR'), ('pemeliharaan mesin', 'PEML_MESIN')]:
        put(f'L2.E3.POOL_{nm}_GERAK', '', c_['gerak'][g_]); put(f'L2.E3.POOL_{nm}', '', c_['pool'][g_] + c_['gerak'][g_])
        put(f'L2.E3.POOL_{nm}_POKOK', '', c_['pool'][g_])
    put('L2.E3.POOL_RT_PABRIK', '', c_['pool']['rumah tangga pabrik'])
    put('L2.E3.POOL_TUNAI', '', x['pool_tunai'])
    for g_ in G: put('L2.E3.POOL_NILAI', ix(('g', g_)), c_['pool'][g_])
    for p in P:
        qp = ix(('p', p))
        for k_, v in [('VOL_PROD', PR[t][p]['prod']), ('UNIT_HAPUS', PR[t][p]['hapus']), ('STOK_JADI_UNIT', PR[t][p]['akhir']),
                      ('INPUT_UNIT', PR[t][p]['input']), ('VOL_JUAL_P', JUAL[t][p]),
                      ('JAM_MESIN_P', cap['jm_p'][p]), ('JAM_ORANG_P', cap['jo_p'][p]), ('KREDIT_IKUTAN', KREDIT[t][p]),
                      ('ENERGI', EN[t][p]['tot']), ('UPAH_PRODUK', CO[t][p]['upah']), ('OVH_GERAK', CO[t][p]['ovh_gerak']),
                      ('OVH_PRODUK', CO[t][p]['ovh']), ('BIAYA_PROD', CO[t][p]['biaya']), ('SALDO_WIP', CO[t][p]['wip1']),
                      ('BIAYA_SELESAI', CO[t][p]['sel']), ('HPP_UNIT', CO[t][p]['cpp']), ('HPP', CO[t][p]['hpp']),
                      ('AFKIR', CO[t][p]['afk']), ('SALDO_JADI', CO[t][p]['fg1']), ('REWORK_PCT', g3('REWORK_OFFSPEC', t, qp))]:
            put('L2.E3.' + k_, qp, v)
        for m in M:
            q = ix(('p', p), ('m', m))
            put('L2.E3.BIAYA_BAHAN', q, CO[t][p]['bahan_m'][m]); put('L2.E3.PAKAI', q, USE[t][(p, m)])
            put('L2.E3.RESEP_MASUK', q, resep_masuk(p, m, t)); put('L2.E3.RESEP_KELUAR', q, resep_keluar(p, m, t))
        for c in C:
            q = ix(('p', p), ('c', c)); r = x['rev'][(p, c)]
            put('L2.E3.PDPT_NETO', q, r['neto']); put('L2.E3.HARGA', q, harga(p, c, t)); put('L2.E3.KLAIM', q, r['kl'])
            put('L2.E3.PDPT_KOTOR', q, r['kot']); put('L2.E3.DISKON', q, r['pot']); put('L2.E3.VOL_JUAL', q, r['v'])
        for b in B:
            put('L2.E3.IKUTAN_UNIT', ix(('p', p), ('b', b)), IK[t][b]['per_p'][p])
        put(L3 + 'NRV_P', qp, nrv_p(p, t)); put(L3 + 'BOBOT_RSV', qp, bobot_rsv(p, t)); put(L3 + 'BOBOT_UTAMA', qp, bobot_utama(p, t))
        put(L3 + 'HARGA_KOM', qp, harga_kom(p, t)); put(L3 + 'SUBSIDI_TON', qp, subsidi_ton(p, t)); put(L3 + 'HARGA_PEM', qp, harga_pem(p, t))
        put(L3 + 'KLAIM_PEM', qp, g3('KOREKSI_VERIF', t, qp) * porsi_sub(p, t)); put(L3 + 'PORSI_SUBSIDI_HARGA', qp, porsi_sub(p, t))
        put(L3 + 'VOL_DASAR', qp, vol_dasar(p, t)); put(L3 + 'REND_UTAMA', qp, rend_isi(p, S_UTAMA, t))
        put(L3 + 'REND_PUPUK_P', qp, rend_isi(p, S_PUPUK, t)); put(L3 + 'RESEP_UMPAN', qp, resep_masuk(p, M_UMPAN, t))
    for b in B:
        qb = ix(('b', b)); k = IK[t][b]
        for k_, v in [('VOL_IKUTAN', k['bentuk']), ('VOL_JUAL_IKUTAN', k['ju']), ('PDPT_IKUTAN', k['pdpt']), ('HPP_IKUTAN', k['hpp']),
                      ('SALDO_IKUTAN', k['ev']), ('BEBAN_JUAL_IKUTAN', k['bjual']), ('NRV_IKUTAN', k['nrv']), ('STOK_IKUTAN_UNIT', k['eu'])]:
            put('L2.E3.' + k_, qb, v)
    for m in M:
        qm = ix(('m', m)); h = BH[t][m]
        for k_, v in [('PAKAI_M', h['use']), ('HARGA_BAHAN', h['h']), ('BELI_UNIT', h['beli']), ('BELI_RP', h['beli_rp']),
                      ('HARGA_RATA', h['avg']), ('SALDO_BAHAN', h['ev']), ('STOK_UNIT', h['eq']), ('PAKAI_RP', h['use_rp'])]:
            put('L2.E3.' + k_, qm, v)
    for c in C: put('L2.E3.BEBAN_JUAL_LAIN', ix(('c', c)), DIST[t][c]); put(L3 + 'BEBAN_DIST', ix(('c', c)), DIST[t][c])
    for j in J: put('L2.E3.HARGA_ENERGI', ix(('j', j)), harga_en(j, t))
    put('L2.E3.CAPEX_ASET_LAIN', '', eg['capex']); put('L2.E3.DEPLESI_ASET_LAIN', '', eg['depl']); put('L2.E3.SALDO_ASET_LAIN', '', eg['aset'])
    put('L2.E3.BEBAN_PROVISI', '', eg['tambah']); put('L2.E3.AKRESI_LAIN', '', eg['akresi']); put('L2.E3.SALDO_PROVISI_LAIN', '', eg['prov'])
    for k_, v in [('UMPAN_OLAH', umpan_olah(t)), ('Y_GABUNG', y_gab(t)), ('S_RSV', s_rsv(t)), ('GAS_DIAMBIL', eg['gas_ambil']),
                  ('KURANG_GAS', eg['kurang']), ('BAYAR_TOP', eg['bayar']), ('HANGUS_TOP', eg['hangus']), ('AMORT_TOP', eg['am_top']),
                  ('SALDO_TOP', eg['top']), ('AMORT_KAT', eg['am_kat']), ('SALDO_KAT', eg['kat']), ('AMORT_TA', eg['am_ta']),
                  ('SALDO_TA', eg['ta']), ('CAPEX_TOTAL', eg['capex']), ('DEPLESI_TOTAL', eg['depl']), ('PROVISI_BULAN', eg['tambah']),
                  ('AKRESI_BULAN', eg['akresi']), ('ESTIMASI_NK', eg['est_nk']), ('PEML_MESIN_TOTAL', POOL_DASAR['pemeliharaan mesin'](t)),
                  ('HARGA_GAS_BAKAR', harga_en(J_GAS, t)), ('HARGA_UMPAN_USD', g3('ACUAN_UMPAN_USD', t) + g3('PREMI_UMPAN_USD', t)),
                  ('FSLI_19', sum(subsidi_ton(p, t) * x['rev'][(p, C_PEM)]['v'] for p in P) - sum(x['rev'][(p, C_PEM)]['kl'] for p in P))]:
        put(L3 + k_, '', v)
    for k_, v in [('IF_HPP', x['hpp']), ('IF_PDPT_SAMPINGAN', x['pd_ik']), ('IF_BEBAN_JUAL_ENGINE', x['olah_ik']),
                  ('IF_OVH_TUNAI', x['pool_tunai'] + x['energi']), ('IF_CAPEX_LAIN', eg['capex']), ('IF_PENY_LAIN', eg['depl']),
                  ('IF_BELI', x['beli_b']), ('IF_LIAB_OPS_LAIN', eg['prov']), ('IF_ASET_TETAP_LAIN', eg['aset']),
                  ('IF_BEBAN_KEUANGAN', eg['akresi']), ('IF_SALDO_PERSEDIAAN', x['pers_b'] + x['pers_w'] + x['pers_j'] + x['pers_i'])]:
        put('L2.E3.' + k_, '', v)
    return H

def akun_neraca(t, acc):
    x = R[t]
    return {'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'PERS_IKUTAN': x['pers_i'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'K3_ASET_ENGINE': EG[t]['aset'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_BANK': -(x['ki'] + x['rk']), 'K3_PROVISI_ENGINE': -EG[t]['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -O['modal'],
        'SALDO_LABA': -x['sl'], 'PROVISI': -x['prov'], 'AKUM_OCI': 0}

def kunci_idx(s): return '|'.join(sorted(s.split('|'))) if s else ''
mesin = {}
for r in rd(MES + '/hasil.csv'):
    mesin[(r['id'], kunci_idx(r['indeks']), r['periode'])] = r['nilai']
tbm = {(r['akun'], r['periode']): F(r['nilai']) for r in rd(MES + '/tb_akhir.csv')}
def beda(a, b): return abs(F(a) - F(b)) > max(F(1, 1000), abs(F(b)) * F(1, 10**9))

def banding(cetak=True):
    hasil = {'laporan': [0, 0], 'akun': [0, 0], 'rinci': [0, 0], 'engine': [0, 0]}
    salah = []
    pr_ids = [r['id'] for r in rd(OUT + '/POS-RINCI.csv')] if __import__('os').path.exists(OUT + '/POS-RINCI.csv') else []
    kum = {}; cum = {}
    def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
    for t in T:
        for k_, v in kunci_laporan(t).items():
            m_ = mesin[(k_, '', t)]; hasil['laporan'][0] += 1
            if beda(v, m_): hasil['laporan'][1] += 1; salah.append(('laporan', t, k_, '', float(v), float(m_)))
        for a, v in arus_lr(t).items():
            kum[a] = kum.get(a, F(0)) + F(v)
            if (a, t) not in tbm: salah.append(('akun-hilang', t, a, '', float(kum[a]), None)); continue
            hasil['akun'][0] += 1
            if beda(kum[a], tbm[(a, t)]): hasil['akun'][1] += 1; salah.append(('akun', t, a, '', float(kum[a]), float(tbm[(a, t)])))
        for a, v in akun_neraca(t, acc).items():
            hasil['akun'][0] += 1
            if beda(v, tbm[(a, t)]): hasil['akun'][1] += 1; salah.append(('akun-neraca', t, a, '', float(v), float(tbm[(a, t)])))
        for (id_, idx), v in rinci_semua(t).items():
            key = (id_, kunci_idx(idx), t)
            if key not in mesin: salah.append(('tidak-ada', t, id_, idx, float(v), None)); continue
            m_ = mesin[key] or '0'
            jenis = 'rinci' if id_ in pr_ids else 'engine'
            hasil[jenis][0] += 1
            if beda(v, m_): hasil[jenis][1] += 1; salah.append((jenis, t, id_, idx, float(v), float(m_)))
    if cetak:
        for s_ in salah: print('BEDA', *s_)
        print({k: f'{n - b} cocok dari {n}' for k, (n, b) in hasil.items()})
    return hasil, salah

if __name__ == '__main__':
    banding()
