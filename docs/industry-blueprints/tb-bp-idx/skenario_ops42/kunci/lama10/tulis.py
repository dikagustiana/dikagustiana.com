# Menulis kunci.csv dan kunci_rinci.csv OPS-42 dari hitung.py. masukan/ hanya dibaca.
exec(open('/home/claude/skenario_ops42/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def d6(x):
    n = rnd(F(x) * 10 ** 6); g = '-' if n < 0 else ''; n = abs(n)
    return f'{g}{n // 10 ** 6}.{n % 10 ** 6:06d}'
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
bad = [q for q in periksa() if q[2] != 0]; assert not bad, bad

POSL = [r['id'] for r in baca(OUT + '/POS-LAPORAN.csv')]; AKUN = [r['kunci'] for r in baca(OUT + '/AKUN-TB.csv')]
NOL = set('''KLAIM RETUR PROMO_RAFAKSI PDPT_JASA HPP_JASA RUSAK_RETUR AFKIR BEBAN_NRV VARIANS VARIANS_GUDANG JUAL_KHUSUS KIRIM KIRIM_BBM
KIRIM_PERAWATAN KIRIM_TOL KIRIM_JASA BIAYA_SALURAN BEBAN_GARANSI ARM_PDPT_DASAR ARM_PDPT_TAMBAHAN ARM_PDPT_LEWAT ARM_RUTE ARM_TANGANI
ARM_SEWA_VENDOR ARM_AMORT_DOCKING ARM_INPUT_LAIN PPH_FINAL SELISIH_KURS DERIVATIF_LR PENYISIHAN_PERS ARM_DOCKING K5_JAMINAN
PIUTANG_TALANGAN UTANG_PPH_FINAL DERIVATIF KAS_DIBATASI_LAIN ELIMINASI MAP'''.split())      # O.2: nol di masukan ini
NERACA = lambda x: {'KAS': x['kas'], 'PIUTANG': x['piut'], 'CKPN': -x['ck'], 'UM_BELI': x['umpk'], 'PREPAID': x['pre'],
    'PERS_DAGANG': x['pers1'], 'ARM_PERS_OPS': x['pers6'], 'PIUTANG_PRINSIPAL': x['ppr'], 'UM_PRINSIPAL': x['umt'], 'ARM_UM_OPS': x['kasbon'],
    'ARM_PIUTANG_KLAIM': x['pkl'], 'ARM_ASET_UNIT': x['ubaru'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
    'ASET_PAJAK_TANGGUHAN': x['pt'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['ump'], 'AKRUAL': -x['akr'],
    'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
    'UTANG_PPH': -x['pph'], 'UTANG_PPN': -x['ppn'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['ls'], 'PROVISI': -x['prov'],
    'UTANG_PEMBIAYAAN': -x['pemb'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl']}
nb0 = NERACA(OPEN)
for a_, v in nb0.items(): assert v == TB0.get(a_, 0), (a_, float(v))
assert set(TB0) <= set(nb0)

KU, cum = [], {}
for t in T:
    x = R[t]; q1, q6, z = P1[t], P6[t], ARM[t]; sk = lambda f: sum(f(SD[t][k]) for k in K)
    pos = {'L1.13.PPH_YTD': x['pph_y'], 'L1.13.PPH': x['pph_b'], 'L1.13.PAJAK_TANGGUHAN': x['bpt'], 'L1.13.UTANG_PPH': x['pph'],
           'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppnk'], 'L1.13.DASAR_BELI_LAIN': x['dl'],
           'L1.13.PPN_MASUKAN': x['ppnm'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': -x['uk'],
           'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': -x['uk'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
           'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'],
           'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny'],
           'L1.15.EBITDA': x['ebit'] + x['peny'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
           'L1.15.LABA_KOMPREHENSIF': x['lb'] - x['uk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'],
           'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
           'L1.15.AK_INVESTASI': x['inves'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
           'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inves'] + x['fin']}
    assert list(pos) and set(pos) == set(POSL), set(pos) ^ set(POSL)
    arus = {'PENJ_DAGANG': -sum(v['kot'] for v in REV[t].values()), 'POTONGAN': sum(v['pot'] for v in REV[t].values()), 'HPP': x['hpp_b'],
            'SUSUT_SELISIH': x['bs'], 'IDLE': q1['idle'] + q6['idle'], 'BEBAN_KLAIM_TOLAK': x['tolak'], 'PENGURANG_PRINSIPAL': -x['ins'],
            'BEBAN_BUNGA_STOK': FIN[t]['bunga'], 'ARM_BBM': sum(z[v]['bbm'] for v in V), 'ARM_BAHAN_AWAT': sum(z[v]['awat'] for v in V),
            'ARM_UJ': x['uj'], 'ARM_SERVIS': sum(z[v]['servis'] for v in V), 'ARM_DARURAT': sum(z[v]['dar'] for v in V), 'ARM_PENY_UNIT': x['pub'],
            'ARM_PDPT_KLAIM': -x['pulih'], 'UPAH_HARIAN': UV1[t] + UV6[t], 'GAJI_POKOK': sk(lambda d: d['gaji']), 'THR': sk(lambda d: d['thr']),
            'BONUS': sk(lambda d: d['bon']), 'PENY': x['pfa'], 'PENY_ROU': LS[t]['peny'], 'KOMISI': x['kom'], 'PROMOSI': x['promo'],
            'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'], 'IMBALAN': x['imbal'], 'AMORT_PREPAID': PP[t]['amort'], 'JASA_MANAJEMEN': x['jasa'],
            'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pdb'], 'LABA_JUAL_ASET': -x['laba_lepas'],
            'LAIN_LAIN': -x['ll'], 'PROVISI_BEBAN': x['prov_b'], 'PAJAK_KINI': x['pph_b'], 'PAJAK_TANGGUHAN': x['bpt'],
            'PPN_MASUK': x['ppnm'], 'PPH25': x['pph25']}
    for b_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP'): arus['BPJS_' + b_] = sk(lambda d: d['bp'][b_])
    for g, v in x['ga'].items(): arus['GA_' + g] = v
    for g, a_ in zip(G1[3:], ('LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI')):
        arus['GDG_' + a_] = q1['pool'][g] + q1['ger'].get(g, 0)
    for g, a_ in zip(G6[3:], ('ASURANSI', 'IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT')):
        arus['OVH_ARM_' + a_] = q6['pool'][g] + q6['ger'].get(g, 0)
    for k_, v in arus.items(): cum[k_] = cum.get(k_, F(0)) + v
    ak = {**{k_: F(0) for k_ in NOL}, **NERACA(x), **cum}
    ak['UTANG_PPN'] = -(x['ppn'] + cum['PPN_MASUK']); ak['UTANG_PPH'] = -(x['pph'] + cum['PPH25'])
    assert set(ak) == set(AKUN) and not NOL & set(arus), set(ak) ^ set(AKUN)
    # uji silang TB: neraca berjumlah nol; laba rugi menurut sifat (tanpa IDLE) = -(laba bersih kumulatif)
    nr = set(nb0) | {'PPN_MASUK', 'PPH25'}
    assert sum(ak[k_] for k_ in nr) == 0
    assert sum(v for k_, v in ak.items() if k_ not in nr and k_ != 'IDLE') == -sum(R[q]['lb'] for q in T[:T.index(t) + 1]), t
    KU += [[k_, t, rnd(pos[k_])] for k_ in POSL] + [['AKUN:' + k_, t, rnd(ak[k_])] for k_ in AKUN]
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

E1, E6 = 'L2.E1.', 'L2.E6.'
RIN = {'L3.OPS42.PEMENUHAN_ALOKASI': lambda t, p, c: PENUH[t][p], E1 + 'VOL_JUAL_BP': lambda t, p, c: REV[t][(p, c)]['v'],
       E1 + 'PDPT_NETO': lambda t, p, c: REV[t][(p, c)]['neto'], E1 + 'UNIT_SUSUT': lambda t, p: INV[t][p]['susut'],
       E1 + 'STOK_TARGET': lambda t, p: INV[t][p]['target'], E1 + 'BELI_UNIT': lambda t, p: INV[t][p]['beli'],
       E1 + 'BELI_RP': lambda t, p: INV[t][p]['beli_rp'], E1 + 'RABAT_BELI_RP': lambda t, p: INV[t][p]['rabat'],
       E1 + 'HPP_UNIT': lambda t, p: INV[t][p]['avg'], E1 + 'HPP_BARANG': lambda t, p: INV[t][p]['hpp'],
       E1 + 'SALDO_DAGANG': lambda t, p: INV[t][p]['ev'], E1 + 'KLAIM_TERHITUNG': lambda t, r: PR[t][r]['hit'],
       E1 + 'PIUTANG_PRINSIPAL': lambda t, r: PR[t][r]['piut'], E1 + 'BUNGA_PEMBIAYAAN': lambda t: FIN[t]['bunga'],
       E1 + 'UNIT_AKTIVITAS': lambda t, p, s: CAP[t]['ua'][(p, s)], E1 + 'UTILISASI': lambda t, s: CAP[t]['ut'][s],
       E1 + 'UTIL_RUANG': lambda t: CAP[t]['ur'], E1 + 'FAKTOR_SERAP': lambda t: CAP[t]['fs'], E1 + 'UPAH_VARIABEL': lambda t: UV1[t],
       E1 + 'OVH_PRODUK': lambda t, p: P1[t]['ovh'][p], E1 + 'BIAYA_LAYAN': lambda t, p: P1[t]['layan'][p], E1 + 'IDLE': lambda t: P1[t]['idle'],
       'L3.OPS42.TRIP_BBM': lambda t, c: ARM[t][TT]['trip_d'][c], 'L3.OPS42.TRIP_GAS': lambda t, c: ARM[t][TG]['trip_d'][c],
       E6 + 'UNIT_HARI_SIAP': lambda t, v: ARM[t][v]['uh'], E6 + 'JARAK_TOTAL': lambda t, v: ARM[t][v]['jt'],
       E6 + 'PAKAI': lambda t, v, m: PAK[t][(v, m)], E6 + 'BELI_UNIT': lambda t, m: INP[t][m]['beli'], E6 + 'SALDO_BAHAN': lambda t, m: INP[t][m]['ev'],
       E6 + 'BEBAN_BBM': lambda t, v: ARM[t][v]['bbm'], E6 + 'BEBAN_SERVIS': lambda t, v: ARM[t][v]['servis'], E6 + 'BEBAN_UJ': lambda t, v: ARM[t][v]['uj'],
       E6 + 'UPAH_VARIABEL': lambda t: UV6[t], E6 + 'UTIL_ARMADA': lambda t: P6[t]['util'], E6 + 'UPAH_ARMADA': lambda t, v: P6[t]['upah'][v],
       E6 + 'OVH_ARMADA': lambda t, v: P6[t]['ovh'][v], E6 + 'HPP': lambda t, v: P6[t]['hpp'][v], E6 + 'IDLE': lambda t: P6[t]['idle'],
       E6 + 'ASET_UNIT_SALDO': lambda t, v: UB[t][v]['nb'], 'L2.IF.OVH_TUNAI': lambda t: OVT[t]}
import itertools
SETD = {'p': P, 'c': C, 'r': RR, 's': S, 'v': V, 'm': M}
POSR = baca(OUT + '/POS-RINCI.csv'); assert {r['id'] for r in POSR} == set(RIN)
KR = []
for t in T:
    for r in POSR:
        d = [q for q in r['dimensi'].split(',') if q != '-']
        for kom in itertools.product(*(SETD[q] for q in d)): KR.append([r['id'], ix(**dict(zip(d, kom))), t, d6(RIN[r['id']](t, *kom))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
print('kunci.csv', len(KU), f'= ({len(POSL)} pos + {len(AKUN)} akun) x {len(T)}; kunci_rinci.csv', len(KR), f'({len(RIN)} id); pemeriksaan', len(periksa()), 'butir nol')
