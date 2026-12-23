# Menulis kunci.csv dan kunci_rinci.csv OPS-43 dari hitung.py.
import hashlib
exec(open('/home/claude/skenario_ops43/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
P_ = periksa(); assert all(y == 0 for _, _, y in P_)
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f_:
        w = csv.writer(f_, lineterminator='\n'); w.writerow(header); w.writerows(rows)
AK_DAFTAR = [r_['kunci'] for r_ in baca(OUT + '/AKUN-TB.csv')]
TIDAK_DITULIS = {'KAPITALISASI_BUNGA', 'ELIMINASI', 'MAP'}       # KAPITALISASI_BUNGA nol di paket ini (O.2, K-17); ELIMINASI dan MAP akun memo tanpa definisi isi
NOL = ({'VARIANS', 'KIRIM', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'UM_BELI', 'PIUTANG_TALANGAN', 'K5_UTANG_PUNGUT', 'K5_INSENTIF_TANGGUH',
        'K5_ASET_SEWA_GL', 'K5_PROP_INV', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN'} | {k_ for k_ in AK_DAFTAR if k_.startswith('K17_')})
KU, KR, cum = [], [], {}
for t in T:
    x, v, co, sd = R[t], V[t], CO[t], SD[t]
    pos = {'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguh'], 'L1.13.UTANG_PPH': x['pph_u'],
           'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
           'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci_b'],
           'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci_b'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
           'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'],
           'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'],
           'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'],
           'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
           'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
           'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    # akun laba rugi dan akun aset tanpa saldo sendiri: arus bulan ini, dijumlah kumulatif (O.2)
    jr = lambda k_: sum(y[k_] for y in x['rev'].values()); js = lambda k_: sum(sd[k][k_] for k in K)
    arus = {'PENJUALAN': -jr('kot'), 'K5_PDPT_LAYANAN': -sum(x['lay'].values()), 'POTONGAN': jr('pot'), 'KLAIM': jr('kl'), 'ENERGI': co['solar_tot'],
            'K5_OPS_LISTRIK': co['pool'][G[3]] + co['gerak'][G[3]], 'K5_OPS_AIR': co['pool'][G[4]] + co['gerak'][G[4]],
            'K5_OPS_PEML_ALAT': co['pool'][G[5]] + co['gerak'][G[5]], 'K5_OPS_PEML_BANG': co['pool'][G[6]], 'K5_OPS_KEBERSIHAN': co['pool'][G[7]],
            'K5_OPS_MUTU': co['pool'][G[8]], 'K5_OPS_ASURANSI': co['pool'][G[9]], 'IDLE': co['idle'], 'JUAL_KHUSUS': x['jual_khusus'],
            'GAJI_POKOK': js('gaji'), 'UPAH_HARIAN': js('uv'), 'THR': js('thr'), 'BONUS': js('bon'), 'BPJS_KES': js('KES'), 'BPJS_JHT': js('JHT'),
            'BPJS_JKK': js('JKK'), 'BPJS_JKM': js('JKM'), 'BPJS_JP': js('JP'), 'IMBALAN': x['imbal'], 'CKPN_BEBAN': x['bck'], 'KOMISI': x['komisi'],
            'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_at'],
            'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pbunga'],
            'LAIN_LAIN': -(x['lain_in'] + x['dep_potong']), 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['prov_b'], 'PAJAK_KINI': x['pph'],
            'PAJAK_TANGGUHAN': x['b_tangguh'], 'HPP': sum(co['bahan_t'].values()) + sum(co['hpp_q'].values()), 'PPN_MASUK': x['ppn_m'], 'PPH25': x['pph25']}
    for g_, kd in GA_AKUN.items(): arus[kd] = x['ga'][g_]
    for k_, y in arus.items(): cum[k_] = cum.get(k_, F(0)) + y
    # laba rugi TB menurut sifat, termasuk HPP = bahan dipakai (O.2) = laba bersih laporan (menganggur sudah ada di akun sifat)
    lr = -sum(y for k_, y in arus.items() if k_ not in ('PPN_MASUK', 'PPH25', 'IDLE'))
    assert lr == x['lb'], (t, float(lr - x['lb']))
    akun = {'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['pre'], 'PERS_BAHAN': x['pers'],
            'K5_ASET_KONTRAK': sum(x['ak'].values()), 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': LS[t]['rou'],
            'ASET_PAJAK_TANGGUHAN': x['dta'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['muka'].values()),
            'K5_JAMINAN': -sum(x['dep'].values()), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'],
            'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -LS[t]['liab'], 'PROVISI': -x['prov'],
            'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl'], 'UTANG_PPN': -(x['ppn'] + cum['PPN_MASUK']),
            'UTANG_PPH': -(x['pph_u'] + cum['PPH25'])}
    neraca = sum(akun.values()) + cum['PPN_MASUK'] + cum['PPH25']; assert neraca == 0, (t, float(neraca))
    akun.update(cum); akun.update({k_: F(0) for k_ in NOL})
    kum_lb = kum_lb + x['lb'] if t != T[0] else x['lb']; kum_beli = kum_beli + x['beli_b'] if t != T[0] else x['beli_b']
    jenis = {r_['kunci']: r_['jenis'] for r_ in baca(OUT + '/AKUN-TB.csv')}
    kt_l = sum(y for k_, y in akun.items() if jenis[k_] in ('beban', 'pendapatan')); assert kt_l == -kum_lb + akun['IDLE'], t
    kt_n = sum(y for k_, y in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas')); assert kt_n == 0, t
    assert akun['HPP'] == OPEN['pers'] + kum_beli - akun['PERS_BAHAN'], t
    print('kontrol TB', t, '| neraca', kt_n, '| laba rugi', rnd(kt_l), '= -laba', rnd(-kum_lb), '+ IDLE', rnd(akun['IDLE']),
          '| HPP', rnd(akun['HPP']), '= stok awal', rnd(OPEN['pers']), '+ beli', rnd(kum_beli), '- PERS_BAHAN', rnd(akun['PERS_BAHAN']))
    assert set(akun) == set(AK_DAFTAR) - TIDAK_DITULIS, set(akun) ^ (set(AK_DAFTAR) - TIDAK_DITULIS)
    for k_, y in pos.items(): KU.append([k_, t, rnd(y)])
    for k_ in AK_DAFTAR:
        if k_ in akun: KU.append(['AKUN:' + k_, t, rnd(akun[k_])])

    # rincian
    def kr(id_, idx, y): KR.append([id_, idx, t, f'{float(F(y)):.6f}'])
    def pt(id_, d): [kr(id_, ix(t=tp), d[tp]) for tp in TP]
    def pc(id_, d): [kr(id_, ix(c=c), d[c]) for c in C]
    def pm(id_, k_): [kr(id_, ix(m=m), BH[t][m][k_]) for m in M]
    def ptc(id_, d): [kr(id_, ix(t=tp, c=c), d[tp, c]) for tp in TP for c in C]
    def pqc(id_, d): [kr(id_, ix(q=q, c=c), d[q, c]) for q in Q for c in C]
    rv_ = lambda k_: {a_: y[k_] for a_, y in x['rev'].items()}
    pt('L3.OPS43.KAPASITAS_TUTUP', v['tutup']); pt('L2.E5.KAP_BULAN', v['kap']); ptc('L2.E5.TERJUAL', v['jual']); ptc('L2.E5.DITOLAK', v['tolak'])
    kr('L2.E5.OKUPANSI_TOTAL', '', v['okup']); ptc('L3.OPS43.TARIF_EFEKTIF', rv_('tef')); ptc('L2.E5.PDPT_KOTOR', rv_('kot'))
    ptc('L2.E5.DISKON', rv_('pot')); ptc('L2.E5.KLAIM', rv_('kl')); ptc('L2.E5.PDPT_NETO', rv_('neto'))
    pqc('L2.E5.VOL_LAYANAN', v['vol']); pqc('L2.E5.PDPT_LAYANAN', x['lay']); pc('L2.E5.PDPT_NETO_KANAL', x['neto_c'])
    pc('L2.E5.DIAKUI_MUKA', x['diakui']); pc('L2.E5.SALDO_MUKA', x['muka']); pc('L2.E5.SALDO_DEPOSIT', x['dep']); pc('L2.E5.ASET_KONTRAK', x['ak'])
    pc('L3.OPS43.TON_MASUK_LAPANGAN', v['ton_lap']); pt('L2.E5.JAM_ORANG_T', v['jo']); pt('L2.E5.JAM_MESIN_T', v['ja'])
    kr('L2.E5.UPAH_VARIABEL', '', sd['LANGSUNG']['uv']); kr('L3.OPS43.F_TKBM', '', sd['LANGSUNG']['tkbm']); pt('L2.E5.UPAH_T', co['upah'])
    pm('L2.E5.PAKAI_M', 'use'); pm('L2.E5.BELI_RP', 'beli_rp'); pm('L2.E5.HARGA_RATA', 'avg'); pm('L2.E5.SALDO_BAHAN', 'ev')
    pt('L2.E5.ENERGI_T', co['solar']); kr('L2.E5.POOL_LISTRIK_GERAK', '', co['gerak'][G[3]]); kr('L2.E5.POOL_AIR_GERAK', '', co['gerak'][G[4]])
    kr('L2.E5.POOL_PEML_ALAT_GERAK', '', co['gerak'][G[5]]); pt('L2.E5.OVH_GERAK', co['ovh_gerak']); kr('L2.E5.FAKTOR_SERAP', '', v['fs'])
    kr('L2.E5.IDLE', '', co['idle']); pt('L2.E5.OVH_T', co['ovh']); pt('L2.E5.HPP_T', co['hpp_t'])
    [kr('L2.E5.HPP_Q', ix(q=q), co['hpp_q'][q]) for q in Q]
    kr('L3.OPS43.F_PERAWATAN', '', co['f_perawatan']); kr('L3.OPS43.YIELD_PER_TON', '', x['pend'] / v['vol_q'][BM])
    kr('L3.OPS43.BIAYA_PER_TON', '', co['hpp_tq'] / v['vol_q'][BM])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ------------------------------------------------------------------ pemeriksaan berkas
pl = [r_['id'] for r_ in baca(OUT + '/POS-LAPORAN.csv')]
assert {r_[0] for r_ in KU if not r_[0].startswith('AKUN:')} == set(pl) and len({(a_, b_) for a_, b_, _ in KU}) == len(KU)
prr = {r_['id']: [d for d in r_['dimensi'].split(',') if d != '-'] for r_ in baca(OUT + '/POS-RINCI.csv')}
assert {r_[0] for r_ in KR} == set(prr) and len({tuple(r_[:3]) for r_ in KR}) == len(KR)
for id_, dims in prr.items():
    n_ = 1
    for d in dims: n_ *= len(anggota(d))
    rows = [r_ for r_ in KR if r_[0] == id_]; assert len(rows) == 3 * n_, id_
    for r_ in rows: assert [p.split('=')[0] for p in r_[1].split('|') if p] == dims, r_
di = {r_['id'] for r_ in baca(OUT + '/DAFTAR-INPUT.csv')}; assert all(k_[0] in di for k_ in IS)
ps = {r_['id'] for r_ in baca(OUT + '/POS-SALDO.csv')}; assert all(k_[0] in ps for k_ in SA)
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
print('kunci.csv', len(KU), f'baris = ({len(pl)} pos + {len(KU) // 3 - len(pl)} akun) x 3', md5(OUT + '/kunci.csv'))
print('kunci_rinci.csv', len(KR), 'baris', len(prr), 'id', md5(OUT + '/kunci_rinci.csv'))
print('identitas', len(P_), 'butir nol; TB neraca = 0 dan laba rugi TB = -laba bersih kumulatif + IDLE tiap bulan')
