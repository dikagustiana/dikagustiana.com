# Menulis kunci.csv dan kunci_rinci.csv OPS-58 dari hitung.py. masukan/ hanya dibaca.
import hashlib
exec(open('/home/claude/skenario_ops58/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
assert all(c_ == 0 for _, _, c_ in periksa())
def W(p, head, rows):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
KU, cum = [], {}
def ac(n, v): cum[n] = cum.get(n, F(0)) + v
GA_AK = {n: 'GA_' + n for n in GAN}
NOL = ['ENERGI', 'VARIANS', 'UPAH_HARIAN', 'KIRIM', 'KOMISI', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'K5_UTANG_PUNGUT', 'K5_JAMINAN', 'UM_BELI', 'PIUTANG_TALANGAN',
       'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'K5_INSENTIF_TANGGUH', 'K5_ASET_SEWA_GL', 'K5_PROP_INV']
AKUN = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
NOL += [a_ for a_ in AKUN if a_.startswith('K17_')]
LEWAT = {'KAPITALISASI_BUNGA', 'ELIMINASI', 'MAP'}        # revisi 11: KAPITALISASI_BUNGA nol (O.2), tidak diberi baris; dua lainnya memo tanpa definisi
KUM = {'lb': F(0), 'beli': F(0)}
LAPOR = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
for t in T:
    z, x, o, v = R[t], P[t], CO[t], V[t]
    lr = {'PENJUALAN': -S(x['kot']), 'K5_PDPT_LAYANAN': -S(x['lay']), 'POTONGAN': S(x['pot']), 'KLAIM': S(x['kl']),
          'K5_OPS_LISTRIK': o['pool'][G4] + o['gerak'][G4], 'K5_OPS_AIR': o['pool'][G5] + o['gerak'][G5], 'K5_OPS_PEML_ALAT': o['pool'][G6] + o['gerak'][G6],
          'K5_OPS_PEML_BANG': o['pool'][G7], 'K5_OPS_KEBERSIHAN': o['pool'][G8], 'K5_OPS_MUTU': o['pool'][G9], 'K5_OPS_ASURANSI': o['pool'][G10],
          'IDLE': o['idle'], 'JUAL_KHUSUS': z['khusus'], 'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
          **{'BPJS_' + n: sum(SD[t][k]['bp'][n] for k in K) for n in PRG}, 'IMBALAN': z['imbal'], 'CKPN_BEBAN': z['bck'], 'PROMOSI': z['promosi'], 'LISTING': z['listing'],
          **{GA_AK[n]: z['ga'][n] for n in GAN}, 'JASA_MANAJEMEN': z['bersama'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': S(z['pn']), 'PENY_ROU': LS[t]['peny'],
          'BUNGA_BANK': z['bki'] + z['brk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -z['pbunga'], 'LAIN_LAIN': -z['lain_in'], 'LABA_JUAL_ASET': -z['laba_lepas'],
          'PROVISI_BEBAN': z['pvb'], 'PAJAK_KINI': z['kini'], 'PAJAK_TANGGUHAN': z['tgh'], 'PPN_MASUK': z['ppnm'], 'PPH25': z['p25'],
          'HPP': sum(BH[t][m]['urp'] for m in M)}            # revisi 11: pemakaian kelima bahan, termasuk sub-kontrak (K-24, K-27)
    for n, w_ in lr.items(): ac(n, w_)
    ak = {n: cum[n] for n in lr}
    ak.update({n: F(0) for n in NOL})
    ak.update({'KAS': z['kas'], 'PIUTANG': z['piut'], 'CKPN': -z['ck'], 'PREPAID': z['pre'], 'ASET_TETAP': z['fa_h'], 'AKUM': -z['fa_ak'], 'ADP': z['fa_adp'], 'ROU': LS[t]['ro'],
               'ASET_PAJAK_TANGGUHAN': z['dta'], 'UTANG_USAHA': -z['ub'], 'UTANG_LAIN': -z['ul'], 'AKRUAL': -z['akr'], 'UTANG_GAJI': -z['ug'], 'UTANG_BPJS': -z['ubp'], 'UTANG_THR': -z['thr'],
               'UTANG_BONUS': -z['bon'], 'LIAB_IMBALAN': -z['imb'], 'PROVISI': -z['prov'], 'UTANG_BANK': -(z['ki'] + z['rk']), 'LIAB_SEWA': -LS[t]['li'], 'MODAL': -z['modal'], 'AKUM_OCI': -z['oci'],
               'SALDO_LABA': -z['sl'], 'UM_JUAL': -z['muka'], 'K5_ASET_KONTRAK': z['ak'], 'PERS_BAHAN': z['pers'],
               'UTANG_PPN': -(z['ppn'] + cum['PPN_MASUK']), 'UTANG_PPH': -(z['pph'] + cum['PPH25'])})
    assert set(ak) == set(AKUN) - LEWAT, set(ak) ^ set(AKUN)
    # akun neraca TB (tanpa akun laba rugi, karena SALDO_LABA sudah memuat laba) harus berjumlah nol
    jns = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    assert sum(w_ for n, w_ in ak.items() if jns[n] in ('aset', 'liabilitas', 'ekuitas')) == 0
    # O.2 (revisi 11): semua akun laba rugi = - laba bersih kumulatif + saldo IDLE
    KUM['lb'] += z['lb']; KUM['beli'] += sum(BH[t][m]['brp'] for m in M)
    assert sum(w_ for n, w_ in ak.items() if jns[n] in ('beban', 'pendapatan')) == -KUM['lb'] + ak['IDLE'], t
    # pembanding: saldo awal persediaan + pembelian kumulatif - saldo akhir
    assert ak['HPP'] == sum(BH[T[0]][m]['sv'] for m in M) + KUM['beli'] - z['pers'], t
    pos = {'L1.13.PPH_YTD': z['ytd'], 'L1.13.PPH': z['kini'], 'L1.13.PAJAK_TANGGUHAN': z['tgh'], 'L1.13.UTANG_PPH': z['pph'], 'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0,
           'L1.13.PPN_KELUARAN': z['ppnk'], 'L1.13.DASAR_BELI_LAIN': z['dl'], 'L1.13.PPN_MASUKAN': z['ppnm'], 'L1.13.SETOR_PPN': z['setor'], 'L1.13.SALDO_PPN': z['ppn'],
           'L1.13.OCI_UKUR_ULANG': z['oci_a'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': z['oci_a'], 'L1.13.AKUM_OCI': z['oci'], 'L1.13.MODAL': z['modal'], 'L1.13.SALDO_LABA': z['sl'],
           'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': o['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - o['hpp'], 'L1.15.BEBAN_JUAL': z['bj'], 'L1.15.BEBAN_UMUM': z['bu'], 'L1.15.LAIN': z['lain'],
           'L1.15.EBIT': z['ebit'], 'L1.15.PENY_TOTAL': z['peny'], 'L1.15.EBITDA': z['ebit'] + z['peny'], 'L1.15.KEUANGAN': z['keu'], 'L1.15.LSP': z['lsp'], 'L1.15.LABA_BERSIH': z['lb'],
           'L1.15.LABA_KOMPREHENSIF': z['lk'], 'L1.15.KAS': z['kas'], 'L1.15.MK_ASET': z['mka'], 'L1.15.MK_LIAB': z['mkl'], 'L1.15.TOTAL_ASET': z['aset'], 'L1.15.TOTAL_LIAB': z['liab'],
           'L1.15.EKUITAS': z['ek'], 'L1.15.AK_OPERASI': z['op'], 'L1.15.AK_INVESTASI': z['inv'], 'L1.15.AK_PENDANAAN_DASAR': z['fin0'], 'L1.15.AK_PENDANAAN': z['fin'], 'L1.15.ARUS_KAS_BERSIH': z['neto']}
    assert set(pos) == set(LAPOR), set(pos) ^ set(LAPOR)
    KU += [[n, t, rnd(pos[n])] for n in LAPOR] + [['AKUN:' + n, t, rnd(ak[n])] for n in AKUN if n in ak]
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

def rinci(t):
    z, x, o, v = R[t], P[t], CO[t], V[t]; hr = v['hr']; pc = lambda d_: {(p, c): d_[(p, c)] for p in TP for c in C}
    return {
        X + 'POTONGAN_HENTI_PCT': {(p, c): x['npt'][p] for p in TP for c in C}, X + 'TARIF_LAYANAN_NETO': x['tn'], E + 'KAP_BULAN': v['kap'], E + 'TERJUAL': pc(v['jual']), E + 'DITOLAK': pc(v['tolak']),
        E + 'OKUPANSI_TOTAL': v['util'], E + 'PDPT_KOTOR': pc(x['kot']), E + 'DISKON': pc(x['pot']), E + 'KLAIM': pc(x['kl']), E + 'PDPT_NETO': pc(x['neto']), E + 'VOL_LAYANAN': v['vol'],
        E + 'PDPT_LAYANAN': x['lay'], E + 'PDPT_NETO_KANAL': x['neto_c'], X + 'MOBILISASI_DITERIMA': x['terima'], E + 'DIAKUI_MUKA': x['akui'], E + 'SALDO_MUKA': x['muka'], E + 'ASET_KONTRAK': x['ak'],
        E + 'JAM_ORANG_T': v['jo'], E + 'JAM_MESIN_T': v['ja'], E + 'UPAH_T': o['upah'], E + 'PAKAI_M': {m: BH[t][m]['use'] for m in M}, E + 'BELI_RP': {m: BH[t][m]['brp'] for m in M},
        E + 'HARGA_RATA': {m: BH[t][m]['avg'] for m in M}, E + 'SALDO_BAHAN': {m: BH[t][m]['ev'] for m in M}, E + 'POOL_LISTRIK_GERAK': o['gerak'][G4], E + 'POOL_AIR_GERAK': o['gerak'][G5],
        E + 'POOL_PEML_ALAT_GERAK': o['gerak'][G6], E + 'FAKTOR_SERAP': v['fs'], E + 'IDLE': o['idle'], E + 'OVH_T': o['ovh'], E + 'HPP_T': o['hpp_t'], E + 'HPP_Q': o['hpp_q'],
        X + 'F_KLAIM_DITOLAK': x['ditolak_rp'], X + 'KETERSEDIAAN_TEKNIS': {p: 1 - v['henti'][p] / D[t] for p in TP},
        X + 'BACKLOG': sum(g(X + 'HARI_KONTRAK_SISA', t, 't=' + p) * x['tarif'][(p, OP)] for p in TP),
        X + 'LABA_KOTOR_PER_HARI': (x['pend'] - o['hpp']) / hr, X + 'CREW_PER_HARI_RIG': S(o['upah']) / hr,
        X + 'PERAWATAN_PER_HARI_RIG': (o['pool'][G6] + o['gerak'][G6] + BH[t][SC]['urp']) / hr, X + 'BAHAN_PER_HARI_RIG': sum(BH[t][m]['urp'] for m in (BBM, LUM, MB)) / hr,
        X + 'POTONGAN_PCT_PDPT': (S(x['pot']) + S(x['kl'])) / S(x['kot'])}
def d6(x_): x_ = F(x_); n = rnd(x_ * 10 ** 6); s = '-' if n < 0 else ''; n = abs(n); return f'{s}{n // 10**6}.{n % 10**6:06d}'
KR = []; PR = rd(OUT + '/POS-RINCI.csv')
for t in T:
    q_ = rinci(t); assert set(q_) == {r['id'] for r in PR}, set(q_) ^ {r['id'] for r in PR}
    for r in PR:
        dm = [d_ for d_ in r['dimensi'].split(',') if d_ != '-']; w_ = q_[r['id']]
        if not dm: KR.append([r['id'], '', t, d6(w_)]); continue
        for kk, vv in w_.items():
            kk = kk if isinstance(kk, tuple) else (kk,); assert len(kk) == len(dm) and all(a_ in ANG[d_] for a_, d_ in zip(kk, dm))
            KR.append([r['id'], '|'.join(f'{d_}={a_}' for d_, a_ in zip(dm, kk)), t, d6(vv)])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# pemeriksaan berkas masukan (hanya membaca)
sm = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'ASET_KONTRAK': 'K5_ASET_KONTRAK', E + 'SALDO_MUKA': 'UM_JUAL', 'L1.11.HARGA': 'ASET_TETAP',
      'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
      'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
      'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
js = {}
for (i_, _), w_ in SA.items():
    if i_ in sm: js[sm[i_]] = js.get(sm[i_], 0) + w_
    else: assert w_ == 0 or i_ == E + 'STOK_UNIT', i_
assert js.keys() == TB0.keys() and all(abs(TB0[n]) == js[n] for n in js) and sum(TB0.values()) == 0
assert {k_[0] for k_ in IS} <= {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')} and {k_[0] for k_ in SA} <= {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for n in ('kunci.csv', 'kunci_rinci.csv'):
    b_ = open(OUT + '/' + n, 'rb').read(); print(n, b_.count(b'\n') - 1, 'baris data', hashlib.md5(b_).hexdigest())
print('TB: akun neraca nol; akun laba rugi = - laba bersih kumulatif + IDLE, tiap bulan')
print('semua pemeriksaan berkas lulus; akun ditulis', len(AKUN) - len(LEWAT))
