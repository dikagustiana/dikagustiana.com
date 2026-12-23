# Menulis kunci.csv dan kunci_rinci.csv OPS-30 dari hitung.py (hitung tangan penyusun kunci). masukan/ hanya dibaca.
exec(open('/home/claude/skenario_ops30/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- tb_awal selaras saldo_awal (hanya diperiksa)
assert sum(TB0.values()) == 0
cek_tb = {
    'KAS': O['kas'], 'PIUTANG': sum(sa('L1.14.PIUTANG', c=c) for c in C), 'PERS_DAGANG': sum(sa('L2.E1.SALDO_DAGANG', p=p) for p in P),
    'PENYISIHAN_PERS': -sum(sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P),
    'PIUTANG_PRINSIPAL': sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) for r in RR), 'UM_PRINSIPAL': sum(sa('L2.E1.UM_PRINSIPAL', r=r) for r in RR),
    'UTANG_PEMBIAYAAN': -sa('L2.E1.SALDO_PEMBIAYAAN'), 'UTANG_USAHA': -sa('L1.14.UTANG_BAHAN'),
    'UM_JUAL': -sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C), 'MODAL': -O['modal'],
    'UTANG_GAJI': -sum(sa('L1.9.UTANG_GAJI', k=k) for k in K), 'UTANG_BPJS': -sum(sa('L1.9.UTANG_BPJS', k=k) for k in K),
    'UTANG_THR': -sum(sa('L1.9.UTANG_THR', k=k) for k in K), 'ASET_TETAP': sum(AS[a_][4] for a_ in A),
    'AKUM': -sum(AS[a_][5] for a_ in A), 'UTANG_BANK': -sum(sa('L1.12.PINJAMAN', f=f_) for f_ in FAS),
    'PREPAID': sa('L1.12.PREPAID_SALDO'), 'AKRUAL': -sa('L1.12.AKRUAL'), 'PROVISI': -sa('L1.12.PROVISI'),
    'UTANG_LAIN': -sa('L1.14.UTANG_LAIN'), 'UM_BELI': sa('L1.14.UM_PEMASOK'), 'LIAB_IMBALAN': -sa('L1.9.LIAB_IMBALAN'),
    'UTANG_PPN': -O['ppn'], 'ASET_PAJAK_TANGGUHAN': O['pt'], 'SALDO_LABA': -O['sl']}
for a_, v in TB0.items(): assert cek_tb[a_] == v, (a_, cek_tb[a_], v)
for a_, v in cek_tb.items(): assert TB0.get(a_, 0) == v, a_

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = {'listrik': 'GDG_LISTRIK', 'air dan utilitas': 'GDG_AIR', 'pemeliharaan alat': 'GDG_PEML_ALAT',
       'pemeliharaan bangunan': 'GDG_PEML_BANG', 'keamanan dan kebersihan': 'GDG_KEAMANAN', 'mutu dan opname': 'GDG_MUTU',
       'asuransi persediaan': 'GDG_ASURANSI'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
NOL = ['BEBAN_GARANSI', 'VARIANS_GUDANG', 'PDPT_JASA', 'HPP_JASA', 'JASA_MANAJEMEN', 'PPH_FINAL', 'SELISIH_KURS',
       'DERIVATIF_LR', 'PIUTANG_TALANGAN', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN']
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
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', x['pph25'] + x['pph29']), 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(v['promo'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'KIRIM': acc('kirim_l1', x['kirim_l1']), 'KOMISI': acc('komisi_l1', x['komisi_l1']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', sum(FA[t][a_]['peny'] for a_ in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pbunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort'])}
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    for ak in NOL: akun[ak] = F(0)
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol.
    # AKUN:IDLE dikeluarkan: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat (gaji, penyusutan, GDG_*).
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['sl'] + sum(R[tt]['dividen'] for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C:
            v = x['rev'][(p, c)]
            kr('L2.E1.VOL_JUAL_BP', ix(p=p, c=c), t, v['v']); kr('L2.E1.PDPT_KOTOR', ix(p=p, c=c), t, v['kot'])
            kr('L2.E1.PROMO', ix(p=p, c=c), t, v['promo']); kr('L2.E1.RETUR', ix(p=p, c=c), t, v['ret'])
            kr('L2.E1.PDPT_NETO', ix(p=p, c=c), t, v['neto'])
            kr('L3.OPS30.PESANAN_DARI_STRUK', ix(p=p, c=c), t, v['minta']); kr('L3.OPS30.PEMENUHAN_TOKO', ix(p=p, c=c), t, v['penuhi'])
    for c in C:
        kr('L2.E1.BIAYA_SALURAN', ix(c=c), t, SHIP[t][c]['saluran']); kr('L2.E1.TRIP', ix(c=c), t, SHIP[t][c]['trip'])
        kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, SHIP[t][c]['kirim'])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S:
        kr('L2.E1.JAM_ORANG', ix(s=s), t, cap['jo_s'][s]); kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    kr('L2.E1.UTIL_RUANG', '', t, cap['util_ruang'])
    for p in P:
        v = INV[t][p]
        kr('L2.E1.STOK_TARGET', ix(p=p), t, v['target']); kr('L2.E1.FAKTOR_TERIMA', ix(p=p), t, v['ft'])
        kr('L2.E1.BELI_UNIT', ix(p=p), t, v['beli']); kr('L2.E1.STOK_UNIT', ix(p=p), t, v['akhir'])
        kr('L2.E1.HARGA_BELI', ix(p=p), t, v['hp']); kr('L2.E1.RABAT_BELI_RP', ix(p=p), t, v['rabat'])
        kr('L2.E1.KLAIM_TERIMA_RP', ix(p=p), t, v['klaim_rp'])
        kr('L2.E1.HPP_UNIT', ix(p=p), t, v['avg']); kr('L2.E1.HPP_BARANG', ix(p=p), t, v['hpp'])
        kr('L2.E1.SALDO_DAGANG', ix(p=p), t, v['ev']); kr('L2.E1.PENYISIHAN_SALDO', ix(p=p), t, v['pen'])
        kr('L2.E1.INSENTIF_RP', ix(p=p), t, v['insentif']); kr('L3.OPS30.HARGA_BELI_KG', ix(p=p), t, v['hkg'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
        kr('L3.OPS30.RABAT_PCT', ix(r=r), t, RABAT[r])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E1.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E1.BIAYA_LAYAN', ix(p=p), t, c['layan'])
    kr('L3.OPS30.HC_TOKO_TOTAL', '', t, L18[t]['hc']); kr('L3.OPS30.LISTRIK_TOKO_TOTAL', '', t, L18[t]['listrik'])
    kr('L3.OPS30.RUANG_JUAL_TOTAL', '', t, L18[t]['ruang']); kr('L3.OPS30.JAM_AWAK_UNIT', '', t, AWAK[t])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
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
assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), '| kunci_rinci.csv', len(KR), '| id rinci', len(krid), '| butir periksa', len(periksa()), 'semua nol')
