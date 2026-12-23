# Menulis kunci.csv dan kunci_rinci.csv OPS-36 dari hitung.py. Tidak menyentuh masukan/.
exec(open('/home/claude/skenario_ops36/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w_ = csv.writer(f, lineterminator='\n'); w_.writerow(header); w_.writerows(rows)
def des6(x):                                   # 6 desimal tepat dari pecahan, tanpa lewat float
    k_ = rnd(F(x) * 10**6); s = '-' if k_ < 0 else ''; k_ = abs(k_)
    return f"{s}{k_ // 10**6}.{k_ % 10**6:06d}"
ix = key

cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = dict(zip(G[3:], ['GDG_LISTRIK', 'GDG_AIR', 'GDG_PEML_ALAT', 'GDG_PEML_BANG', 'GDG_KEAMANAN', 'GDG_MUTU', 'GDG_ASURANSI']))
GAK = dict(zip(GA_IDS, ['GA_SEWA_KANTOR', 'GA_UTIL_KANTOR', 'GA_KOMUNIKASI', 'GA_ATK', 'GA_PERJALANAN', 'GA_PROFESIONAL',
                        'GA_IZIN', 'GA_ASURANSI', 'GA_TI', 'GA_PEML_KANTOR', 'GA_REPRESENTASI', 'GA_SUMBANGAN', 'GA_BANK',
                        'GA_LAIN_UMUM']))
KU, AKUN = [], {}
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']; rv_ = REV[t].values()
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
    sm = lambda nm: sum(SD[t][k][nm] for k in K)
    ppnm = acc('ppn_m', x['ppn_m']); p25 = acc('pph25', x['pph25'])
    akun = {
        # akun neraca: saldo akhir (debit positif, kredit negatif)
        'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()),
        'UM_BELI': x['umpk'], 'PREPAID': x['prepaid'], 'PPH25': p25, 'PPN_MASUK': ppnm, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'],
        'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0,
        'PERS_DAGANG': x['pers_bruto'], 'PENYISIHAN_PERS': -x['pen_akhir'], 'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
        'UTANG_PPH': -(x['pph_akhir'] + p25), 'UTANG_PPN': -(x['ppn_akhir'] + ppnm), 'UTANG_PPH_FINAL': 0,
        'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'UTANG_PEMBIAYAAN': -x['pemb'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl'],
        # akun laba rugi: kumulatif sejak Januari
        'PENJ_DAGANG': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(v['promo'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'PDPT_JASA': 0, 'HPP_JASA': 0, 'VARIANS_GUDANG': 0,
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']), 'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'BEBAN_GARANSI': acc('garansi', x['garansi']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sm('gaji')), 'UPAH_HARIAN': acc('uhb', sm('upah_hb')), 'THR': acc('thr', sm('thr')), 'BONUS': acc('bon', sm('bon')),
        'BPJS_KES': acc('kes', sm('kes')), 'BPJS_JHT': acc('jht', sm('jht')), 'BPJS_JKK': acc('jkk', sm('jkk')),
        'BPJS_JKM': acc('jkm', sm('jkm')), 'BPJS_JP': acc('jp', sm('jp')), 'IMBALAN': acc('imb', x['imbal']),
        'KIRIM': acc('kirim', x['kirim_l1']), 'KOMISI': acc('komisi', x['komisi_l1']), 'PROMOSI': acc('promosi', x['promosi']),
        'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']), 'JASA_MANAJEMEN': acc('alokasi', x['alokasi']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']), 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0,
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'PPH_FINAL': 0,
        'AMORT_PREPAID': acc('amort', PP[t]['amort'])}
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    AKUN[t] = akun
    KU += [[k_, t, rnd(v)] for k_, v in pos.items()] + [['AKUN:' + k_, t, rnd(v)] for k_, v in akun.items()]
    # uji: akun neraca (termasuk SALDO_LABA berjalan) berjumlah nol; akun laba rugi menurut sifat (tanpa IDLE) = -laba kumulatif
    jenis = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    ner = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('beban', 'pendapatan') and k_ != 'IDLE')
    assert ner == 0, (t, float(ner)); assert lr == -acc('lb', x['lb']), t
    # K-81: saldo PPN dari jumlah kumulatif
    assert -akun['UTANG_PPN'] == sa('L1.13.SALDO_PPN') + acc('k', x['ppn_k']) - acc('s', x['setor'])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, des6(v)])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']
    for p in P:
        for c in C:
            v = REV[t][(p, c)]
            for id_, nm in (('L2.E1.VOL_JUAL_BP', 'v'), ('L2.E1.PDPT_KOTOR', 'kot'), ('L2.E1.DISKON', 'pot'), ('L2.E1.RETUR', 'ret'),
                            ('L2.E1.PDPT_NETO', 'neto'), ('L3.OPS36.PEMENUHAN_GABUNG', 'pem')): kr(id_, ix(p=p, c=c), t, v[nm])
    for c in C:
        for id_, nm in (('L2.E1.BIAYA_SALURAN', 'saluran'), ('L2.E1.TRIP', 'trip'), ('L2.E1.BIAYA_KIRIM', 'kirim'),
                        ('L3.OPS36.KIRIM_PER_UNIT', 'kpu')): kr(id_, ix(c=c), t, SHIP[t][c][nm])
    kr('L3.OPS36.JAM_AWAK_UNIT', '', t, JAWAK[t])
    for s in S:
        for p in P: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
        kr('L2.E1.JAM_ORANG', ix(s=s), t, cap['jo_s'][s]); kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    for p in P:
        kr('L2.E1.BEBAN_GARANSI', ix(p=p), t, GAR[t][p])
        for id_, nm in (('STOK_TARGET', 'target'), ('BELI_UNIT', 'beli'), ('STOK_UNIT', 'akhir'), ('HARGA_BELI', 'hp'), ('BELI_RP', 'beli_rp'),
                        ('RABAT_BELI_RP', 'rabat'), ('KLAIM_TERIMA_RP', 'klaim_rp'), ('PP_RP', 'komp'), ('HPP_UNIT', 'avg'), ('HPP_BARANG', 'hpp'),
                        ('SALDO_DAGANG', 'ev'), ('PENYISIHAN_SALDO', 'pen'), ('INSENTIF_RP', 'insentif'), ('KLAIM_BARANG', 'klaim_rusak')):
            kr('L2.E1.' + id_, ix(p=p), t, INV[t][p][nm])
        for id_, nm in (('OVH_GERAK', 'ovh_gerak'), ('OVH_PRODUK', 'ovh'), ('UPAH_PRODUK', 'upah')): kr('L2.E1.' + id_, ix(p=p), t, CO[t][p][nm])
    for r in RR:
        for id_, nm in (('L2.E1.KLAIM_TERHITUNG', 'terhitung'), ('L2.E1.PIUTANG_PRINSIPAL', 'piut'),
                        ('L3.OPS36.PENCAPAIAN_TARGET', 'penc'), ('L3.OPS36.REBATE_RATE', 'rate')): kr(id_, ix(r=r), t, PRN[t][r][nm])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo']); kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan
bad = [(t, n_, float(v)) for t, n_, v in periksa() if v != 0]; assert not bad, bad
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; kpos = {r[0] for r in KU}
assert {k_ for k_ in kpos if not k_.startswith('AKUN:')} == set(pl)
lewat = sorted(set(jenis) - {k_[5:] for k_ in kpos if k_.startswith('AKUN:')})
assert all(k_[5:] in jenis for k_ in kpos if k_.startswith('AKUN:'))
prr = {r['id']: [d for d in r['dimensi'].split(',') if d and d != '-'] for r in rd(OUT + '/POS-RINCI.csv')}
assert {r[0] for r in KR} == set(prr)
n_ang = {d: len(mem(d)) for d in 'pcrs'}
for id_, dims in prr.items():
    n_ = len(T)
    for d in dims: n_ *= n_ang[d]
    assert sum(1 for r in KR if r[0] == id_) == n_, id_
for r in KR: assert [q.split('=')[0] for q in r[1].split('|') if q] == prr[r[0]], r
assert len({tuple(r[:3]) for r in KR}) == len(KR) and len({tuple(r[:2]) for r in KU}) == len(KU)
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(KR), 'baris; akun dilewati', lewat)
for f_ in ('kunci.csv', 'kunci_rinci.csv'): print(f_, hashlib.md5(open(OUT + '/' + f_, 'rb').read()).hexdigest())
print('isian tak terpakai:', sorted({k_[0] + ' ' + k_[1] for k_ in ISI if (k_[0], k_[1]) not in TERPAKAI}))
print('saldo_awal tak terpakai:', sorted(k_ for k_ in SA if k_ not in SA_PAKAI))
# saldo_awal selaras tb_awal; neraca pembuka per akun
print('neraca pembuka: aset', rnd(BO['aset']), 'liab+ekuitas', rnd(BO['liab'] + BO['ek']), '| jumlah tb_awal', sum(TB0.values()))
for t in T:
    x = R[t]; print(t, 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']), 'kas', rnd(x['kas']), 'laba', rnd(x['lb']))
