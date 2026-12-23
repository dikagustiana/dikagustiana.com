# Menulis kunci.csv dan kunci_rinci.csv OPS-48 dari hitung.py. Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops48/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import hashlib
assert all(v == 0 for _, _, v in periksa())
def W(f, hd, rows):
    with open(OUT + '/' + f, 'w', newline='', encoding='utf-8') as h:
        w = csv.writer(h, lineterminator='\n'); w.writerow(hd); w.writerows(rows)
def d6(v):
    n = rnd(F(v) * 10**6); s = '-' if n < 0 else ''; n = abs(n)
    return f'{s}{n // 10**6}.{n % 10**6:06d}'
KU, KR, cum = [], [], {}
def ac(n, v): cum[n] = cum.get(n, F(0)) + F(v)
NOL = ['KLAIM', 'KIRIM', 'VARIANS', 'PPN_MASUK', 'UTANG_PPN', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'UM_BELI', 'PIUTANG_TALANGAN',
       'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'K5_INSENTIF_TANGGUH', 'K5_ASET_SEWA_GL', 'K5_PROP_INV']
AK = [r_['kunci'] for r_ in rd('AKUN-TB.csv')]
LEWAT = ['KAPITALISASI_BUNGA', 'ELIMINASI', 'MAP']      # KAPITALISASI_BUNGA nol di paket ini (O.2, K-17)
for t in T:
    x, z, v, co, sd = R[t], R[t]['z'], V[t], CO[t], SD[t]
    sm = lambda n: S(z[n].values())
    pos = {'L1.13.PPH_YTD': z['pph_k'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['tgh'], 'L1.13.UTANG_PPH': z['pph'],
           'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppk'], 'L1.13.DASAR_BELI_LAIN': x['dl'],
           'L1.13.PPN_MASUKAN': x['ppm'], 'L1.13.SETOR_PPN': x['stn'], 'L1.13.SALDO_PPN': z['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'],
           'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': z['oci'], 'L1.13.MODAL': z['modal'], 'L1.13.SALDO_LABA': z['sl'],
           'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'],
           'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['pnt'],
           'L1.15.EBITDA': x['ebit'] + x['pnt'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
           'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': z['kas'], 'L1.15.MK_ASET': z['mka'], 'L1.15.MK_LIAB': z['mkl'],
           'L1.15.TOTAL_ASET': z['aset'], 'L1.15.TOTAL_LIAB': z['liab'], 'L1.15.EKUITAS': z['ek'], 'L1.15.AK_OPERASI': x['op'],
           'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['net_kas']}
    lr = {'PENJUALAN': -S(x['kot'].values()), 'K5_PDPT_LAYANAN': -S(x['lay'].values()), 'POTONGAN': S(x['pot'].values()), 'ENERGI': co['en'],
          'IDLE': co['idle'], 'JUAL_KHUSUS': x['khusus'], 'GAJI_POKOK': S(sd[k]['gj'] for k in K), 'UPAH_HARIAN': S(sd[k]['har'] for k in K),
          'THR': S(sd[k]['thr'] for k in K), 'BONUS': S(sd[k]['bon'] for k in K), 'IMBALAN': x['imbl'], 'CKPN_BEBAN': x['bck'],
          'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort'],
          'PENY': x['pat'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': S(x['bg'].values()), 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdb'],
          'LAIN_LAIN': -(x['ll'] + x['nst']), 'LABA_JUAL_ASET': -x['lepas'], 'PROVISI_BEBAN': x['pvb'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['tgh'],
          'HPP': S(co['bt'].values()) + S(co['bq'].values())}      # O.2 revisi 11: nilai bahan yang dipakai
    for g in PRG: lr['BPJS_' + g] = S(sd[k]['bp'][g] for k in K)
    for g in G[3:]: lr['K5_OPS_' + PID[g]] = co['pool'][g] + co['grk'].get(g, 0)
    for g in GAID: lr['GA_' + g] = x['ga'][g]
    for n, w in lr.items(): ac(n, w)
    ac('PPH25', x['p25'])
    akun = {n: cum[n] for n in cum}
    akun.update({'KAS': z['kas'], 'PIUTANG': sm('piut'), 'CKPN': -sm('ckpn'), 'PREPAID': z['pre'], 'ASET_TETAP': x['h'], 'AKUM': -x['akum'], 'ADP': x['adp'],
                 'ROU': z['rou'], 'ASET_PAJAK_TANGGUHAN': z['dta'], 'UTANG_USAHA': -z['ub'], 'UTANG_LAIN': -z['ul'], 'AKRUAL': -z['akr'], 'UTANG_GAJI': -z['ug'],
                 'UTANG_BPJS': -z['ubp'], 'UTANG_THR': -z['thr'], 'UTANG_BONUS': -z['bon'], 'LIAB_IMBALAN': -z['imb'], 'PROVISI': -z['prov'],
                 'UTANG_BANK': -sm('pin'), 'LIAB_SEWA': -z['ls'], 'MODAL': -z['modal'], 'AKUM_OCI': -z['oci'], 'SALDO_LABA': -z['sl'],
                 'UTANG_PPH': -(z['pph'] + cum['PPH25']), 'K5_UTANG_PUNGUT': -sm('pgt'), 'K5_JAMINAN': -sm('dep'), 'UM_JUAL': -sm('muka'),
                 'K5_ASET_KONTRAK': sm('ak'), 'PERS_BAHAN': z['pers']})
    for n in NOL + [a_ for a_ in AK if a_.startswith('K17_')]: akun[n] = F(0)
    # akun neraca TB (saldo laba sudah memuat laba berjalan) harus berjumlah nol
    NR = [r_['kunci'] for r_ in rd('AKUN-TB.csv') if r_['jenis'] in ('aset', 'liabilitas', 'ekuitas')]
    assert S(akun[n] for n in NR) == 0
    kum_lb = x['lb'] + (kum_lb if t != T[0] else 0); kum_beli = S(BH[t][m]['rp'] for m in M) + (kum_beli if t != T[0] else 0)
    kt_l = S(akun[r_['kunci']] for r_ in rd('AKUN-TB.csv') if r_['jenis'] in ('beban', 'pendapatan') and r_['kunci'] not in LEWAT)
    assert kt_l == -kum_lb + akun['IDLE'], t
    assert akun['HPP'] == OPEN['pers'] + kum_beli - akun['PERS_BAHAN'], t
    print('kontrol TB', t, '| neraca 0 | laba rugi', rnd(kt_l), '= -laba', rnd(-kum_lb), '+ IDLE', rnd(akun['IDLE']),
          '| HPP', rnd(akun['HPP']), '= stok awal', rnd(OPEN['pers']), '+ beli', rnd(kum_beli), '- PERS_BAHAN', rnd(akun['PERS_BAHAN']))
    assert set(akun) == set(AK) - set(LEWAT), set(akun) ^ (set(AK) - set(LEWAT))
    KU += [[r_['id'], t, rnd(pos[r_['id']])] for r_ in rd('POS-LAPORAN.csv')] + [['AKUN:' + n, t, rnd(akun[n])] for n in AK if n in akun]
    assert set(pos) == {r_['id'] for r_ in rd('POS-LAPORAN.csv')}
    ri = {'L3.OPS48.KAMAR_TUTUP': v['tutup'], 'L2.E5.KAP_BULAN': v['kap'], 'L2.E5.TERJUAL': v['jual'], 'L2.E5.DITOLAK': v['tolak'], 'L2.E5.OKUPANSI_TOTAL': v['okup'],
          'L2.E5.PDPT_KOTOR': x['kot'], 'L2.E5.DISKON': x['pot'], 'L2.E5.PDPT_NETO': x['net'], 'L2.E5.VOL_LAYANAN': v['vol'], 'L2.E5.PDPT_LAYANAN': x['lay'],
          'L2.E5.PDPT_NETO_KANAL': x['neto'], 'L3.OPS48.MUKA_TERIMA': x['trm'], 'L2.E5.DIAKUI_MUKA': x['hit'], 'L2.E5.SALDO_MUKA': z['muka'],
          'L3.OPS48.JAMINAN_TERIMA': x['jam'], 'L3.OPS48.NOSHOW_TAGIH': x['ns'], 'L2.E5.SALDO_DEPOSIT': z['dep'], 'L2.E5.PUNGUT': x['pgt'],
          'L2.E5.SALDO_PUNGUT': z['pgt'], 'L2.E5.ASET_KONTRAK': z['ak'], 'L2.E5.JAM_ORANG_T': v['jo'], 'L2.E5.JAM_MESIN_T': v['ja'],
          'L2.E5.UPAH_VARIABEL': sd['LANGSUNG']['har'], 'L2.E5.UPAH_T': co['upah'], 'L2.E5.PAKAI_M': {m: BH[t][m]['use'] for m in M},
          'L2.E5.BELI_RP': {m: BH[t][m]['rp'] for m in M}, 'L2.E5.HARGA_RATA': {m: BH[t][m]['avg'] for m in M}, 'L2.E5.SALDO_BAHAN': {m: BH[t][m]['ev'] for m in M},
          'L2.E5.ENERGI_T': co['en_t'], 'L2.E5.ENERGI_Q': co['en_q'], 'L2.E5.POOL_LISTRIK_GERAK': co['grk'][G[3]], 'L2.E5.POOL_AIR_GERAK': co['grk'][G[4]],
          'L2.E5.POOL_PEML_ALAT_GERAK': co['grk'][G[5]], 'L2.E5.FAKTOR_SERAP': v['fs'], 'L2.E5.IDLE': co['idle'], 'L2.E5.OVH_T': co['ovh'],
          'L2.E5.HPP_T': co['hpt'], 'L2.E5.HPP_Q': co['hpq'], 'L3.OPS48.ADR_BERSIH': x['adr'], 'L3.OPS48.BIAYA_OPS_KAMAR': x['bok']}
    PR = rd('POS-RINCI.csv'); assert set(ri) == {r_['id'] for r_ in PR}
    for r_ in PR:
        w = ri[r_['id']]; dm = [] if r_['dimensi'] == '-' else r_['dimensi'].split(',')
        if not dm: KR.append([r_['id'], '', t, d6(w)]); continue
        n_ = 1
        for d in dm: n_ *= len(ANG[d])
        assert len(w) == n_, r_['id']
        for k, val in w.items():
            k = k if isinstance(k, tuple) else (k,); assert all(q_ in ANG[d] for d, q_ in zip(dm, k))
            KR.append([r_['id'], '|'.join(f'{d}={q_}' for d, q_ in zip(dm, k)), t, d6(val)])
W('kunci.csv', ['pos', 'periode', 'nilai'], KU); W('kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
# tb_awal lawan saldo_awal, dan id masukan terhadap daftar
TB = {r_['akun']: F(r_['nilai']) for r_ in rd('masukan/tb_awal.csv')}; assert S(TB.values()) == 0
o = OPEN
cek = {'KAS': o['kas'], 'PIUTANG': S(o['piut'].values()), 'CKPN': -S(o['ckpn'].values()), 'PERS_BAHAN': o['pers'], 'K5_ASET_KONTRAK': S(o['ak'].values()),
       'UM_JUAL': -S(o['muka'].values()), 'K5_JAMINAN': -S(o['dep'].values()), 'K5_UTANG_PUNGUT': -S(o['pgt'].values()),
       'ASET_TETAP': S(s0('L1.11.HARGA', a=a_) for a_ in A), 'AKUM': -S(s0('L1.11.AKUM', a=a_) for a_ in A), 'UTANG_BANK': -S(o['pin'].values()),
       'PREPAID': o['pre'], 'AKRUAL': -o['akr'], 'PROVISI': -o['prov'], 'UTANG_USAHA': -o['ub'], 'UTANG_LAIN': -o['ul'], 'UTANG_GAJI': -o['ug'],
       'UTANG_BPJS': -o['ubp'], 'UTANG_THR': -o['thr'], 'LIAB_IMBALAN': -o['imb'], 'UTANG_PPH': -o['pph'], 'ASET_PAJAK_TANGGUHAN': o['dta'],
       'MODAL': -o['modal'], 'SALDO_LABA': -o['sl']}
assert cek == TB
assert {k[0] for k in ISI} <= {r_['id'] for r_ in rd('DAFTAR-INPUT.csv')} and {k[0] for k in SAW} <= {r_['id'] for r_ in rd('POS-SALDO.csv')}
for f, n in [('kunci.csv', len(KU)), ('kunci_rinci.csv', len(KR))]: print(f, n, 'baris data', hashlib.md5(open(OUT + '/' + f, 'rb').read()).hexdigest())
