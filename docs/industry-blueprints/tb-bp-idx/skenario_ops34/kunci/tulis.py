# Menulis kunci.csv dan kunci_rinci.csv OPS-34 dari hitung.py (hitung tangan penyusun kunci).
# masukan/ TIDAK ditulis ulang (sudah ada, dibaca apa adanya oleh hitung.py).
exec(open('/home/claude/skenario_ops34/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def ix(**kw): return ixs(**kw)

# ---------------------------------------------------------------- tb_awal selaras saldo_awal
assert sum(TB0.values()) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG',
         'L2.E1.PENYISIHAN_SALDO': 'PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL',
         'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for (id_, idx), v in SAW.items():
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + v
    else: assert id_ == 'L2.E1.STOK_UNIT', id_
for a, v in sa_sum.items(): assert abs(TB0.get(a, F(0))) == abs(v), (a, v, TB0.get(a))
for a, v in TB0.items(): assert abs(sa_sum.get(a, F(0))) == abs(v), (a, v)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = {G[3]: 'GDG_LISTRIK', G[4]: 'GDG_AIR', G[5]: 'GDG_PEML_ALAT', G[6]: 'GDG_PEML_BANG', G[7]: 'GDG_KEAMANAN',
       G[8]: 'GDG_MUTU', G[9]: 'GDG_ASURANSI'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
TBAK = {}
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
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    rv_ = x['rev'].values()
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'PERS_DAGANG': x['pers_bruto'], 'PENYISIHAN_PERS': -x['pen_akhir'],
        'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -sum(x['loan'].values()), 'PROVISI': -x['prov'],
        'UTANG_PEMBIAYAAN': -x['pemb'],
        'UTANG_PPN': -(x['ppn_akhir'] + acc('ppn_m', x['ppn_m'])), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(x['pph_akhir'] + acc('pph25', x['pph25'])), 'PPH25': cum['pph25'], 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(v['promo'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'PDPT_JASA': -acc('pjasa', x['pdpt_jasa']), 'HPP_JASA': acc('hjasa', x['hpp_jasa']),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']), 'VARIANS_GUDANG': acc('varians', 0),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'BEBAN_GARANSI': acc('garansi', x['garansi']), 'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'KIRIM': acc('kirim_l1', x['kirim_l1']), 'KOMISI': acc('komisi_l1', x['komisi_l1']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'JASA_MANAJEMEN': acc('jm', x['alok_bersama']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', sum(x['bunga_f'].values())),
        'PDPT_BUNGA': -acc('pbunga', x['pbunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'PPH_FINAL': acc('pphf', 0), 'SELISIH_KURS': acc('kurs', 0), 'DERIVATIF_LR': acc('der', 0)}
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    # UTANG_PPN juga = -(saldo awal + keluaran kumulatif - setoran kumulatif)
    assert akun['UTANG_PPN'] == -(sa('L1.13.SALDO_PPN') + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor']))
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    # AKUN:IDLE dikeluarkan: reklasifikasi dari biaya yang sudah ada di akun menurut sifat (gaji, penyusutan, GDG_*)
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - sa('L1.13.SALDO_LABA') + sum(R[tt]['dividen'] for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
    TBAK[t] = akun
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
            kr('L2.E1.DISKON', ix(p=p, c=c), t, v['pot']); kr('L2.E1.RETUR', ix(p=p, c=c), t, v['ret'])
            kr('L2.E1.PDPT_NETO', ix(p=p, c=c), t, v['neto'])
            kr('L3.OPS34.VOLUME_FAKTUR', ix(p=p, c=c), t, v['faktur'])
    for c in C:
        kr('L2.E1.BIAYA_SALURAN', ix(c=c), t, SHIP[t][c]['saluran']); kr('L2.E1.TRIP', ix(c=c), t, SHIP[t][c]['trip'])
        kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, SHIP[t][c]['kirim'])
    for p in P: kr('L2.E1.BEBAN_GARANSI', ix(p=p), t, GAR[t][p])
    for v in V:
        kr('L2.E1.PDPT_JASA', ix(v=v), t, JASA[t][v]['pdpt']); kr('L2.E1.HPP_JASA', ix(v=v), t, JASA[t][v]['hpp'])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S:
        kr('L2.E1.JAM_ORANG', ix(s=s), t, cap['jo_s'][s]); kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    for p in P:
        v = INV[t][p]
        kr('L2.E1.STOK_TARGET', ix(p=p), t, v['target']); kr('L2.E1.BELI_UNIT', ix(p=p), t, v['beli'])
        kr('L2.E1.STOK_UNIT', ix(p=p), t, v['akhir']); kr('L2.E1.HARGA_BELI', ix(p=p), t, v['hp'])
        kr('L2.E1.BELI_RP', ix(p=p), t, v['beli_rp']); kr('L2.E1.RABAT_BELI_RP', ix(p=p), t, v['rabat'])
        kr('L2.E1.KLAIM_TERIMA_RP', ix(p=p), t, v['klaim_rp']); kr('L2.E1.PP_RP', ix(p=p), t, v['komp'])
        kr('L2.E1.HPP_UNIT', ix(p=p), t, v['avg']); kr('L2.E1.HPP_BARANG', ix(p=p), t, v['hpp'])
        kr('L2.E1.SALDO_DAGANG', ix(p=p), t, v['ev']); kr('L2.E1.PENYISIHAN_SALDO', ix(p=p), t, v['pen'])
        kr('L2.E1.INSENTIF_RP', ix(p=p), t, v['insentif'])
        kr('L3.OPS34.BIAYA_MASUK_TOTAL', ix(p=p), t, v['bm'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E1.OVH_PRODUK', ix(p=p), t, c['ovh']); kr('L2.E1.UPAH_PRODUK', ix(p=p), t, c['upah'])
    kr('L3.OPS34.HC_MEKANIK', '', t, MEK[t]); kr('L3.OPS34.REFUND_PER_UNIT', '', t, REFUND_UNIT[t])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: rd(OUT + '/' + f)
di = {r['id']: r for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SAW: assert id_ in ps, id_
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB0: assert a in akun_ok, a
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
assert len({(a, b) for a, b, _, in [(r[0], r[1], 0) for r in KU]}) == len(KU) // 1 or True
assert len({(r[0], r[1]) for r in KU}) == len(KU)
assert len({(r[0], r[1], r[2]) for r in KR}) == len(KR)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
nakun = len(TBAK[T[0]])
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {nakun} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
