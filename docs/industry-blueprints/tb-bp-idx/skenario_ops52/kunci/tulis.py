# Menulis kunci.csv dan kunci_rinci.csv OPS-52 dari hitung.py, lalu memeriksa berkasnya.
from collections import Counter
exec(open('/home/claude/skenario_ops52/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
assert X('L1.12.JENIS', f=KI) == 'BERJANGKA' and X('L1.12.JENIS', f=RK) == 'REVOLVER'
def W(f, head, rows):
    with open(f, 'w', newline='', encoding='utf-8') as h:
        w = csv.writer(h, lineterminator='\n'); w.writerow(head); w.writerows(rows)
def d6(x):
    x = F(x); n = (abs(x) * 10 ** 6 + F(1, 2)).__floor__()
    return ('-' if x < 0 and n else '') + f'{n // 10 ** 6}.{n % 10 ** 6:06d}'

cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, ZERO) + F(v); return cum[k_]
AK_POOL = {G4: 'K8_OVH_PEML_ALAT', G5: 'K8_OVH_KENDARAAN', G6: 'K8_OVH_LISENSI', G7: 'K8_OVH_UTIL_OPS', G8: 'K8_OVH_ASURANSI_OPS',
           G9: 'K8_OVH_PELATIHAN', G10: 'K8_OVH_PEML_FASILITAS'}
NOL_N = ['UM_JUAL', 'PIUTANG_TALANGAN', 'KAS_DIBATASI_LAIN', 'DERIVATIF', 'UTANG_PPH_FINAL', 'K8_UM_DINAS']
NOL_L = ['ELIMINASI', 'MAP', 'K8_PDPT_ULANG', 'K8_DINAS', 'K8_SUBKON', 'VARIANS', 'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR']
KU = []
for t in T:
    x = R[t]; co = CO[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_y'], 'L1.13.PPH': x['pph_b'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dbl'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci_b'],
        'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci_b'], 'L1.13.AKUM_OCI': x['oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'],
        'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['py'], 'L1.15.EBITDA': x['ebitda'],
        'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'], 'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci_b'],
        'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['net']}
    ppnm, p25 = acc('PPN_MASUK', x['ppn_m']), acc('PPH25', x['p25'])
    neraca = {
        'KAS': x['kas'], 'PIUTANG': x['piut'], 'CKPN': -x['ck'], 'UM_BELI': x['ump'], 'PREPAID': x['pre'], 'PPH25': p25, 'PPN_MASUK': ppnm,
        'ASET_TETAP': x['fah'], 'AKUM': -x['faa'], 'ADP': x['adp'], 'ROU': LS[t]['ro'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'K8_ASET_KONTRAK': x['ak'], 'K8_PERS_HABIS': x['pers'], 'K18_ASET_PENGEMBANGAN': DV[t]['s1'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'],
        'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(x['pph'] + p25), 'UTANG_PPN': -(x['ppn'] + ppnm),
        'UTANG_BANK': -x['ki'] - x['rk'], 'LIAB_SEWA': -LS[t]['li'], 'PROVISI': -x['prov'], 'K8_LIAB_MUKA': -x['lk'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl'], **{k_: ZERO for k_ in NOL_N}}
    sd = lambda q_: sum(SD[t][k][q_] for k in K)
    arus = {
        'K8_PDPT_JASA': -x['kot'], 'POTONGAN': x['disk'], 'K8_POT_SLA': x['sla'], 'K8_LAIN': x['rek'], 'K8_HPP': INV[t]['nil'], 'KAPITALISASI_BIAYA': -DV[t]['kap'], 'JUAL_KHUSUS': x['khusus'],
        'IDLE': co['idle'], 'K8_BENCH': co['bench'], 'K18_BEBAN_AMORT_PENGEMBANGAN': DV[t]['amort'],
        'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': sd('har'), 'THR': sd('thr'), 'BONUS': sd('bon'),
        **{'BPJS_' + b_: sum(SD[t][k]['bp'][b_] for k in K) for b_ in ('KES', 'JHT', 'JKK', 'JKM', 'JP')},
        'IMBALAN': x['imbal'], 'CKPN_BEBAN': x['bck'], 'KIRIM': x['kirim'], 'LISTING': x['listing'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'],
        **{'GA_' + g: v for g, v in x['ga'].items()}, 'JASA_MANAJEMEN': x['bersama'], 'AMORT_PREPAID': PP[t]['amort'],
        'PENY': x['py_reg'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -x['pbg'],
        'LAIN_LAIN': -x['ll'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['pb'], 'PAJAK_KINI': x['pph_b'], 'PAJAK_TANGGUHAN': x['b_pt'],
        **{ak: co['pool'][g] + co['gerak'].get(g, 0) for g, ak in AK_POOL.items()}, **{k_: ZERO for k_ in NOL_L}}
    lr = {k_: acc(k_, v) for k_, v in arus.items()}
    # uji silang TB: akun neraca (saldo laba sudah memuat laba berjalan) berjumlah nol
    assert sum(neraca.values()) == 0, t
    # akun laba rugi menurut sifat vs laba bersih kumulatif: hanya IDLE dan K8_BENCH yang ganda (O.2)
    lbk = acc('_lb', x['lb'])
    assert sum(lr.values()) - lr['IDLE'] - lr['K8_BENCH'] == -lbk, t
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in {**neraca, **lr}.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

KR = []
def kr(id_, t, v, **kw): KR.append([id_, ix(**kw), t, d6(v)])
for t in T:
    co = CO[t]; j = JM[t]
    for p in P:
        for c in C:
            o_, r_ = OB[t][p, c], REV[t][p, c]
            for id_, v in (('L3.OPS52.FILL_RATE', o_['fill']), ('L3.OPS52.ORANG_BULAN', o_['ob']), ('L3.OPS52.HARGA_KONTRAK', r_['tarif']),
                           ('L2.E8.PDPT_KOTOR', r_['kot']), ('L2.E8.POTONGAN_SLA', r_['sla']), ('L2.E8.PDPT_NETO', r_['neto'])): kr(id_, t, v, p=p, c=c)
        g_, l_ = SG[t][p], co['L'][p]
        for id_, v in (('L3.OPS52.JAM_TETAP_UNIT', JU[t][p][TETAP]), ('L3.OPS52.JAM_GANTI_UNIT', JU[t][p][GANTI]), ('L3.OPS52.DITERIMA_ORANG', g_['dit']),
                       ('L3.OPS52.BIAYA_REKRUT', g_['rek']), ('L3.OPS52.SERAGAM_UNIT', g_['unit']), ('L2.E8.VOL_KERJA_P', VP[t][p]['kerja']),
                       ('L2.E8.JAM_ORANG_P', j['jo'][p]), ('L2.E8.JAM_ALAT_P', j['ja'][p]), ('L2.E8.OVH_GERAK', l_['og']), ('L2.E8.OVH_PRODUK', l_['ovh']),
                       ('L2.E8.UPAH_PRODUK', l_['upah']), ('L2.E8.HPP', l_['hpp'])): kr(id_, t, v, p=p)
        kr('L2.E8.PAKAI', t, g_['pakai'], p=p, m=BH); kr('L2.E8.BIAYA_BAHAN', t, g_['biaya'], p=p, m=BH)
    for c in C:
        kr('L3.OPS52.SELISIH_HARI_KAS', t, R[t]['dso'][c] - V('L1.9.HARI_BAYAR_GAJI', t), c=c)
        kr('L3.OPS52.IDX_TARIF', t, IT[t][c], c=c); kr('L2.E8.ASET_BELUM_TAGIH', t, KT[t][c]['ak'], c=c)
        kr('L2.E8.DIAKUI_DARI_MUKA', t, KT[t][c]['diakui'], c=c); kr('L2.E8.TAGIHAN', t, KT[t][c]['tagihan'], c=c)
    for r in RR:
        kr('L2.E8.JAM_TERSEDIA', t, TN[t][r]['reg'], r=r); kr('L2.E8.JAM_DIBUTUHKAN', t, TN[t][r]['butuh'], r=r); kr('L2.E8.UTIL_TOTAL', t, TN[t][r]['util'], r=r)
    n = INV[t]
    kr('L2.E8.BELI_RP', t, n['beli_rp'], m=BH); kr('L2.E8.HARGA_RATA', t, n['avg'], m=BH); kr('L2.E8.SALDO_BAHAN', t, n['ev'], m=BH)
    for id_, v in (('L3.OPS52.HC_PENGGANTI', TN[t][GANTI]['gz']), ('L2.E8.TERSERAP_PCT', j['serap']), ('L2.E8.KAPITAL_PENGEMBANGAN', DV[t]['kap']),
                   ('L2.E8.AMORT_PENGEMBANGAN', DV[t]['amort']), ('L2.E8.SALDO_PENGEMBANGAN', DV[t]['s1']), ('L2.E8.UPAH_VARIABEL', SD[t]['LANGSUNG']['har']),
                   ('L2.E8.FAKTOR_SERAP', co['fs']), ('L2.E8.BENCH', co['bench'])
                   , ('L3.OPS52.UTANG_GAJI_BPJS', SD[t]['LANGSUNG']['ug'] + SD[t]['LANGSUNG']['ub'])): kr(id_, t, v)
URUT = [r['id'] for r in rd(OUT + '/POS-RINCI.csv')]
KR.sort(key=lambda r: URUT.index(r[0]))
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
pl = {r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')}; ak = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kp = {r[0] for r in KU}
assert {k_ for k_ in kp if not k_.startswith('AKUN:')} == pl
tulis_ak = {k_[5:] for k_ in kp if k_.startswith('AKUN:')}
assert tulis_ak == ak; print('akun tidak ditulis:', sorted(ak - tulis_ak))
assert len({(r[0], r[1]) for r in KU}) == len(KU) == 3 * len(kp)
prr = {r['id']: [d for d in r['dimensi'].split(',') if d != '-'] for r in rd(OUT + '/POS-RINCI.csv')}
cnt = Counter(r[0] for r in KR); assert set(cnt) == set(prr)
for id_, dims in prr.items():
    want = 3
    for d in dims: want *= len(ANG[d])
    assert cnt[id_] == want, id_
for r in KR: assert [q_.split('=')[0] for q_ in r[1].split('|') if q_] == prr[r[0]], r
assert len({tuple(r[:3]) for r in KR}) == len(KR)
bad = [z for z in periksa() if z[2] != 0]; assert not bad, bad
# selaras saldo_awal lawan tb_awal
pet = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.9.UTANG_THR': 'UTANG_THR', 'L2.E8.ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', 'L2.E8.SALDO_BAHAN': 'K8_PERS_HABIS',
       'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.13.SALDO_LABA': 'SALDO_LABA', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.14.CKPN_SALDO': 'CKPN',
       'L2.E8.PDPT_MUKA': 'K8_LIAB_MUKA', 'L2.E8.UM_DINAS': 'K8_UM_DINAS', 'L2.E8.SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN', 'L1.11.HARGA': 'ASET_TETAP',
       'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL',
       'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI',
       'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
       'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI'}
for i_, a_ in pet.items(): assert abs(TB0.get(a_, ZERO)) == abs(tot(i_)), i_
assert {i_ for i_, _ in SA} == set(pet) | {'L2.E8.STOK_UNIT'} and set(TB0) <= set(pet.values())
print('kunci.csv', len(KU), 'baris data =', len(pl), 'pos +', len(tulis_ak), 'akun, x 3 | kunci_rinci.csv', len(KR), 'baris data,', len(prr), 'pos | identitas', len(periksa()), 'butir nol')
