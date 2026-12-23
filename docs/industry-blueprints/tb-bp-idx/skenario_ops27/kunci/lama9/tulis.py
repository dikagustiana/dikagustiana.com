# Menulis kunci.csv dan kunci_rinci.csv OPS-27 dari hitung.py (hitung tangan penyusun). Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops27/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- tb_awal selaras saldo_awal
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG',
         'L2.E1.PENYISIHAN_SALDO': 'PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL',
         'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         'L1.13.AKUM_OCI': 'AKUM_OCI'}
sa_sum = {}
for (id_, idx), v in SA.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], F(0)) + v
    else: assert id_ == 'L2.E1.STOK_UNIT', id_
for a, v in TB0.items(): assert abs(sa_sum.get(a, 0)) == abs(v), (a, sa_sum.get(a), v)
for a, v in sa_sum.items(): assert v == 0 or abs(TB0.get(a, 0)) == abs(v), (a, v)
assert sum(TB0.values()) == 0

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = {'listrik': 'GDG_LISTRIK', 'air dan utilitas': 'GDG_AIR', 'pemeliharaan alat': 'GDG_PEML_ALAT',
       'pemeliharaan bangunan': 'GDG_PEML_BANG', 'keamanan dan kebersihan': 'GDG_KEAMANAN', 'mutu dan opname': 'GDG_MUTU',
       'asuransi persediaan': 'GDG_ASURANSI'}
GAK = dict(zip(GA_ID, ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL', 'GA_IZIN',
                       'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK', 'GA_LAIN_UMUM']))
NOL = ['JUAL_KHUSUS', 'BEBAN_GARANSI', 'VARIANS_GUDANG', 'PDPT_JASA', 'HPP_JASA', 'KIRIM', 'KOMISI', 'JASA_MANAJEMEN',
       'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR', 'UTANG_PPH_FINAL', 'PIUTANG_TALANGAN', 'DERIVATIF', 'KAS_DIBATASI_LAIN']
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    rv_ = x['rev'].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'PERS_DAGANG': x['pers_bruto'], 'PENYISIHAN_PERS': -x['pen_akhir'],
        'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PEMBIAYAAN': -x['pemb'],
        'PPN_MASUK': acc('ppn_m', x['ppn_m']), 'PPH25': acc('pph25', x['pph25']), 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari, debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(v['promo'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']),
        'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort'])}
    # O.2: UTANG_PPN = -(saldo PPN bertanda + saldo akun PPN_MASUK); UTANG_PPH = -(utang PPh bertanda + saldo akun PPH25)
    akun['UTANG_PPN'] = -(x['ppn_akhir'] + akun['PPN_MASUK'])
    akun['UTANG_PPH'] = -(x['pph_akhir'] + akun['PPH25'])
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    for ak in NOL: akun[ak] = F(0)
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun kecuali IDLE + saldo laba awal - dividen) berjumlah nol
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - sa('L1.13.SALDO_LABA') + sum(R[tt]['divi'] for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C:
            v = x['rev'][(p, c)]; pc_ = ix(p=p, c=c)
            kr('L2.E1.VOL_JUAL_BP', pc_, t, v['v']); kr('L2.E1.PDPT_KOTOR', pc_, t, v['kot'])
            kr('L2.E1.DISKON', pc_, t, v['pot']); kr('L2.E1.RETUR', pc_, t, v['ret']); kr('L2.E1.PDPT_NETO', pc_, t, v['neto'])
            kr('L3.OPS27.PEMENUHAN_GABUNG', pc_, t, v['pem']); kr('L3.OPS27.RETUR_TOTAL', pc_, t, v['rpct'])
    for c in C:
        s_ = SHIP[t][c]; cc = ix(c=c)
        kr('L2.E1.BIAYA_SALURAN', cc, t, s_['saluran']); kr('L2.E1.TRIP', cc, t, s_['trip']); kr('L2.E1.BIAYA_KIRIM', cc, t, s_['kirim'])
        kr('L3.OPS27.UNIT_PER_PESANAN', cc, t, s_['upp']); kr('L3.OPS27.BERAT_RATA', cc, t, s_['berat'])
        kr('L3.OPS27.MUAT_UNIT', cc, t, s_['muat'])
    kr('L3.OPS27.JAM_AWAK_UNIT', '', t, AWAK[t])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S:
        kr('L2.E1.JAM_ORANG', ix(s=s), t, cap['jo_s'][s]); kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    kr('L2.E1.UTIL_RUANG', '', t, cap['util_ruang'])
    for p in P:
        v = INV[t][p]; pp_ = ix(p=p)
        kr('L2.E1.STOK_TARGET', pp_, t, v['target']); kr('L2.E1.BELI_UNIT', pp_, t, v['beli'])
        kr('L2.E1.STOK_UNIT', pp_, t, v['akhir']); kr('L2.E1.BELI_RP', pp_, t, v['beli_rp'])
        kr('L2.E1.RABAT_BELI_RP', pp_, t, v['rabat']); kr('L2.E1.KLAIM_TERIMA_RP', pp_, t, v['klaim_rp'])
        kr('L2.E1.PP_RP', pp_, t, v['komp']); kr('L2.E1.HPP_UNIT', pp_, t, v['avg']); kr('L2.E1.HPP_BARANG', pp_, t, v['hpp'])
        kr('L2.E1.SALDO_DAGANG', pp_, t, v['ev']); kr('L2.E1.PENYISIHAN_SALDO', pp_, t, v['pen'])
        kr('L2.E1.INSENTIF_RP', pp_, t, v['insentif']); kr('L2.E1.KLAIM_BARANG', pp_, t, v['klaim_rusak'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E1.OVH_GERAK', ix(p=p), t, c['ovh_gerak']); kr('L2.E1.OVH_PRODUK', ix(p=p), t, c['ovh'])
        kr('L2.E1.UPAH_PRODUK', ix(p=p), t, c['upah'])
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
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(a, b, c) for a, b, c, _ in KR}) == len(KR)
assert len({(a, b) for a, b, _ in KU}) == len(KU)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
nak = len({r[0] for r in KU if r[0].startswith('AKUN:')})
print('kunci.csv', len(KU), f'baris ({len(pl)} pos x 3 + {nak} akun x 3) | kunci_rinci.csv', len(KR), 'baris,', len(krid), 'id')
print('akun tanpa baris kunci:', sorted(akun_ok - {k_[5:] for k_ in kpos if k_.startswith('AKUN:')}))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo dari baris AKUN berjumlah nol tiap bulan')
