# Menulis kunci.csv dan kunci_rinci.csv OPS-35 dari hitung.py (penyusun kunci). masukan/ hanya dibaca.
exec(open('/home/claude/skenario_ops35/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def d6(x):                                   # pembulatan tepat ke 6 desimal dari pecahan
    m = rnd(F(x) * 10**6); s = '-' if m < 0 else ''; m = abs(m)
    return f'{s}{m // 10**6}.{m % 10**6:06d}'

# ------------------------------------------------ angka contoh di KEBIJAKAN harus tercapai (uji tafsiran)
B_ = 'bearing dan perkakas'; J_, F_, M_ = T
def dekat(a, b, tol): assert abs(float(a) - b) <= tol, (float(a), b)
dekat(REV[J_][(B_, 'pabrik')]['v'], 3771.36, .001); dekat(REV[J_][(B_, 'pabrik')]['h'], 273130, 0)
for p_, l_ in zip(P, (210100, 802000, 56560, 146300)): dekat(LANDED[J_][p_], l_, 0)
dekat(INV[J_][B_]['target'], 17823.33, .01); dekat(INV[F_][B_]['hp'], 214510, 0); dekat(INV[J_][B_]['rabat_pct'], .014, 1e-12)
dekat(FIN[J_]['bunga'], 27586517, 1); dekat(JAWAK[J_], .00956, 1e-5)
for t_, u_, r_ in zip(T, (.873, .946, .705), (.103, .094, .082)):
    dekat(CAP[t_]['umax'], u_, .0006); dekat(CAP[t_]['util_ruang'], r_, .0006)
    assert CAP[t_]['umax'] == CAP[t_]['util']['ambil dan kemas']
dekat(CAP[M_]['fs'], .829, .0006); dekat(CO[M_]['_']['idle'], 25.6e6, 6e4); dekat(R[M_]['pph_akhir'], -12.8e6, 6e4)
for t_, k_ in zip(T, (1.59e9, 1.86e9, 3.77e9)): dekat(R[t_]['kas'], k_, 5.1e6)
for t_, k_ in zip(T, (0, 91.9e6, 36.0e6)):
    dekat(sum(INV[t_][p]['usd'] * (KURS[t_] - KURS_PEN) * (1 + INV[t_][p]['bea']) * INV[t_][p]['beli'] for p in P), k_, 6e4)

# ------------------------------------------------ kunci.csv
KU, cum = [], {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = dict(zip(list(POOL_ID), ['GDG_LISTRIK', 'GDG_AIR', 'GDG_PEML_ALAT', 'GDG_PEML_BANG', 'GDG_KEAMANAN', 'GDG_MUTU', 'GDG_ASURANSI']))
NERACA = ['KAS', 'PIUTANG_TALANGAN', 'PIUTANG', 'CKPN', 'UM_BELI', 'PREPAID', 'PPH25', 'PPN_MASUK', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'UTANG_USAHA',
          'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'ASET_PAJAK_TANGGUHAN', 'UTANG_BONUS', 'LIAB_IMBALAN',
          'UTANG_PPH', 'UTANG_PPN', 'UTANG_BANK', 'LIAB_SEWA', 'PROVISI', 'MODAL', 'AKUM_OCI', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN',
          'SALDO_LABA', 'PERS_DAGANG', 'PENYISIHAN_PERS', 'PIUTANG_PRINSIPAL', 'UM_PRINSIPAL', 'UTANG_PEMBIAYAAN']
def neraca_akun(x):
    ppnm = acc('ppn_m', x['ppn_m']); p25 = acc('pph25', x['pph25'])
    return {'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
            'PREPAID': x['prepaid'], 'PPH25': p25, 'PPN_MASUK': ppnm, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
            'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'],
            'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'ASET_PAJAK_TANGGUHAN': x['pt'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'],
            'UTANG_PPH': -(x['pph_akhir'] + p25), 'UTANG_PPN': -(x['ppn_akhir'] + ppnm), 'UTANG_BANK': -(x['ki'] + x['rk']),
            'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'MODAL': -(x['ek'] - x['sl'] - x['akum_oci']), 'AKUM_OCI': -x['akum_oci'],
            'UTANG_PPH_FINAL': 0, 'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0, 'SALDO_LABA': -x['sl'], 'PERS_DAGANG': x['pers_bruto'],
            'PENYISIHAN_PERS': -x['pen_akhir'], 'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'], 'UTANG_PEMBIAYAAN': -x['pemb']}
lb_ytd = F(0)
for t in T:
    x = R[t]; c_ = CO[t]['_']; rv_ = x['rev'].values(); sd = SD[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'], 'L1.13.OCI_UKUR_ULANG': x['oci'],
        'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'], 'L1.13.MODAL': x['ek'] - x['sl'] - x['akum_oci'],
        'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny_tot'],
        'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'],
        'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'],
        'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
        'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
        'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    arus = {   # arus bulan ini, debit positif
        'PENJ_DAGANG': -sum(v['kot'] for v in rv_), 'POTONGAN': sum(v['pot'] for v in rv_), 'PROMO_RAFAKSI': sum(v['promo'] for v in rv_),
        'RETUR': sum(v['ret'] for v in rv_), 'BIAYA_SALURAN': x['saluran'], 'KIRIM_BBM': sum(SHIP[t][c]['bbm'] for c in C),
        'KIRIM_PERAWATAN': sum(SHIP[t][c]['rawat'] for c in C), 'KIRIM_TOL': sum(SHIP[t][c]['tol'] for c in C),
        'KIRIM_JASA': sum(SHIP[t][c]['jasa'] for c in C), 'JUAL_KHUSUS': x['khusus'], 'BEBAN_GARANSI': 0, 'IDLE': x['idle'], 'HPP': x['hpp_b'],
        'RUSAK_RETUR': x['rusak'], 'SUSUT_SELISIH': x['susut'], 'AFKIR': x['hapus'], 'BEBAN_NRV': x['b_nrv'], 'BEBAN_KLAIM_TOLAK': x['tolak'],
        'PENGURANG_PRINSIPAL': -(x['insentif'] + x['klaim_rusak']), 'BEBAN_BUNGA_STOK': x['bunga_stok'], 'VARIANS_GUDANG': 0, 'PDPT_JASA': 0,
        'HPP_JASA': 0, 'GAJI_POKOK': sum(sd[k]['gaji'] for k in K), 'UPAH_HARIAN': sum(sd[k]['upah_hb'] for k in K),
        'THR': sum(sd[k]['thr'] for k in K), 'BONUS': sum(sd[k]['bon'] for k in K), 'BPJS_KES': sum(sd[k]['kes'] for k in K),
        'BPJS_JHT': sum(sd[k]['jht'] for k in K), 'BPJS_JKK': sum(sd[k]['jkk'] for k in K), 'BPJS_JKM': sum(sd[k]['jkm'] for k in K),
        'BPJS_JP': sum(sd[k]['jp'] for k in K), 'IMBALAN': x['imbal'], 'KIRIM': x['kirim_l1'], 'KOMISI': x['komisi_l1'], 'PROMOSI': x['promosi'],
        'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'], 'JASA_MANAJEMEN': 0, 'AMORT_PREPAID': PP[t]['amort'],
        'PENY': sum(FA[t][a]['peny'] for a in A), 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'BUNGA_SEWA': LS[t]['bunga'],
        'PDPT_BUNGA': -x['pdpt_bunga'], 'LAIN_LAIN': -x['lainlain'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['prov_b'],
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_pt'], 'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_, ak in GDG.items(): arus[ak] = c_['pool'][g_] + c_['gerak'].get(g_, 0)
    for id_ in GA_IDS: arus['GA_' + id_.split('.')[-1].replace('_DASAR', '')] = x['ga'][id_]
    ner = neraca_akun(x); assert list(ner) == NERACA
    lr = {k_: acc('LR:' + k_, v) for k_, v in arus.items()}
    lb_ytd += x['lb']
    assert sum(F(v) for v in ner.values()) == 0, t                                   # neraca saldo akun neraca menutup
    assert sum(v for k_, v in lr.items() if k_ != 'IDLE') == -lb_ytd, t              # akun laba rugi menurut sifat = laba bersih kumulatif
    akun = {**ner, **lr}
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ------------------------------------------------ kunci_rinci.csv
KR = []
for t in T:
    cap, x, inv, sh, c_ = CAP[t], R[t], INV[t], SHIP[t], CO[t]
    def kr(id_, v, **kw): KR.append([id_, ix(**kw), t, d6(v)])
    for p in P:
        for c in C:
            v = REV[t][(p, c)]
            for id_, k_ in (('L2.E1.VOL_JUAL_BP', 'v'), ('L2.E1.PDPT_KOTOR', 'kot'), ('L2.E1.DISKON', 'pot'), ('L2.E1.RETUR', 'ret'), ('L2.E1.PDPT_NETO', 'neto'),
                            ('L3.OPS35.VOLUME_RFQ', 'pesan'), ('L3.OPS35.PEMENUHAN_GABUNG', 'pem'), ('L3.OPS35.HARGA_JUAL_PENAWARAN', 'hdasar')):
                kr(id_, v[k_], p=p, c=c)
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', cap['ua'][(p, s)], p=p, s=s)
        for id_, k_ in (('STOK_TARGET', 'target'), ('BELI_UNIT', 'beli'), ('STOK_UNIT', 'akhir'), ('HARGA_BELI', 'hp'), ('BELI_RP', 'beli_rp'),
                        ('RABAT_BELI_RP', 'rabat'), ('KLAIM_TERIMA_RP', 'klaim_rp'), ('PP_RP', 'komp'), ('HPP_UNIT', 'avg'), ('HPP_BARANG', 'hpp'),
                        ('SALDO_DAGANG', 'ev'), ('PENYISIHAN_SALDO', 'pen'), ('INSENTIF_RP', 'insentif'), ('KLAIM_BARANG', 'klaim_rusak')):
            kr('L2.E1.' + id_, inv[p][k_], p=p)
        for id_, k_ in (('OVH_GERAK', 'ovh_gerak'), ('OVH_PRODUK', 'ovh'), ('UPAH_PRODUK', 'upah')): kr('L2.E1.' + id_, c_[p][k_], p=p)
        kr('L3.OPS35.LANDED_ASUMSI', LANDED[t][p], p=p)
    for c in C:
        kr('L2.E1.BIAYA_SALURAN', sh[c]['saluran'], c=c); kr('L2.E1.TRIP', sh[c]['trip'], c=c); kr('L2.E1.BIAYA_KIRIM', sh[c]['kirim'], c=c)
    for s in S: kr('L2.E1.JAM_ORANG', cap['jo_s'][s], s=s); kr('L2.E1.UTILISASI', cap['util'][s], s=s)
    for r in RR: kr('L2.E1.KLAIM_TERHITUNG', PRN[t][r]['terhitung'], r=r); kr('L2.E1.PIUTANG_PRINSIPAL', PRN[t][r]['piut'], r=r)
    kr('L2.E1.UTIL_RUANG', cap['util_ruang']); kr('L2.E1.SALDO_PEMBIAYAAN', FIN[t]['saldo']); kr('L2.E1.UPAH_VARIABEL', SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', cap['fs']); kr('L2.E1.IDLE', c_['_']['idle']); kr('L3.OPS35.JAM_AWAK_UNIT', JAWAK[t])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ------------------------------------------------ pemeriksaan berkas
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; ak_ok = [r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')]
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}; prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
kp = {r[0] for r in KU}
assert {k for k in kp if not k.startswith('AKUN:')} == set(pl)
tulis_ak = {k[5:] for k in kp if k.startswith('AKUN:')}
assert tulis_ak <= set(ak_ok), tulis_ak - set(ak_ok)
assert {r[0] for r in KR} == set(prr), set(prr) ^ {r[0] for r in KR}
SZ = dict(p=len(P), c=len(C), s=len(S), r=len(RR))
import math
for id_, r in prr.items():
    dims = [d for d in r['dimensi'].split(',') if d not in ('', '-')]
    rows = [k for k in KR if k[0] == id_]
    assert len(rows) == 3 * math.prod(SZ[d] for d in dims), id_
    for k in rows: assert [z.split('=')[0] for z in k[1].split('|') if z] == dims, k
assert len({tuple(r[:3]) for r in KR}) == len(KR) and len({tuple(r[:2]) for r in KU}) == len(KU)
for (id_, idx) in ISI:
    assert id_ in di, id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d not in ('', '-')]
    assert [z.split('=')[0] for z in idx.split('|') if z] == dims, (id_, idx)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), 'baris =', len(pl), 'pos +', len(tulis_ak), 'akun, x 3; kunci_rinci.csv', len(KR), 'baris,', len(prr), 'id')
print('akun tidak ditulis:', [a for a in ak_ok if a not in tulis_ak])
print('identitas', len(periksa()), 'butir, semua nol')
