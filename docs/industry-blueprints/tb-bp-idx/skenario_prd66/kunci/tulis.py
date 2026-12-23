# Menulis kunci.csv dan kunci_rinci.csv PRD-66 dari hitung.py (tidak menyentuh masukan/).
import sys
sys.path.insert(0, '/home/claude/skenario_prd66/kunci')
from hitung import *
import csv

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k, x): cum[k] = cum.get(k, F(0)) + F(x); return cum[k]
for t in T:
    x = R[t]; Xg = CO[('_', t)]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['bptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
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
    sd = lambda key: sum(SD[(k, t)][key] for k in K)
    pg = Xg['pool']; kg = Xg['keg']
    lr = {  # akun laba rugi: mutasi bulan itu (dikumulatifkan di bawah), debit positif
        'PENJUALAN': -x['kot'], 'POTONGAN': x['pot'], 'RETUR': x['ret'], 'KLAIM': x['kl'], 'PDPT_SAMPINGAN': 0,
        'HPP': x['hpp_p'],
        # revisi 11 (O.2): biaya konversi (K-34) semua produk yang dibebankan ke produksi, kredit
        'BIAYA_DISERAP': -sum(CO[(p, t)]['upah']['tot'] + CO[(p, t)]['en'] + CO[(p, t)]['ovh'] for p in P), 'IDLE': x['idle'], 'AFKIR': x['afk'], 'K18_BEBAN_CUKAI': x['bcuk'], 'BEBAN_NRV': x['bnrv'],
        'K18_BEBAN_JAMINAN_CUKAI': x['jaminan'], 'VARIANS': 0, 'JUAL_KHUSUS': 0, 'K18_BEBAN_GARANSI': 0,
        'K18_BEBAN_AMORT_PENGEMBANGAN': 0, 'K3_ROYALTI': 0, 'K20_BEBAN_HAK_KEMBALI': 0,
        'ENERGI': x['energi'],
        'OVH_LISTRIK': pg['listrik pabrik'] + kg['listrik pabrik'], 'OVH_AIR': pg['air dan utilitas'] + kg['air dan utilitas'],
        'OVH_PEML_MESIN': pg['pemeliharaan mesin'] + kg['pemeliharaan mesin'], 'OVH_PEML_BANG': pg['pemeliharaan bangunan'],
        'OVH_RT_PABRIK': pg['rumah tangga pabrik'], 'OVH_MUTU': pg['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': pg['asuransi pabrik'],
        'GAJI_POKOK': sd('gaji'), 'UPAH_HARIAN': sd('upah_lu'), 'THR': sd('thr'), 'BONUS': sd('bon'),
        'BPJS_KES': sum(SD[(k, t)]['prog']['KES'] for k in K), 'BPJS_JHT': sum(SD[(k, t)]['prog']['JHT'] for k in K),
        'BPJS_JKK': sum(SD[(k, t)]['prog']['JKK'] for k in K), 'BPJS_JKM': sum(SD[(k, t)]['prog']['JKM'] for k in K),
        'BPJS_JP': sum(SD[(k, t)]['prog']['JP'] for k in K), 'IMBALAN': x['imbal'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_fa'], 'PENY_ROU': x['peny_rou'], 'BUNGA_SEWA': x['bunga_sewa'],
        'BUNGA_BANK': sum(x['bunga_f'].values()), 'PDPT_BUNGA': -x['pdpt_bunga'], 'LAIN_LAIN': -x['lain_in'],
        'PAJAK_KINI': x['pph'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PAJAK_TANGGUHAN': x['bptg'], 'PPH_FINAL': 0,
        'PROVISI_BEBAN': 0, 'JASA_MANAJEMEN': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g in GA_IDS: lr['GA_' + g] = x['ga'][g]
    cppn_k = acc('ppn_k', x['ppn_k']); csetor = acc('setor', x['setor']); cppn_m = acc('ppn_m', x['ppn_m'])
    cpph = acc('pph', x['pph']); cpph25 = acc('pph25', x['pph25']); cpph29 = acc('pph29', x['pph29'])
    bs = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['ump'],
        'PREPAID': x['prepaid'], 'PPH25': cpph25, 'PPN_MASUK': cppn_m, 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'] + x['pers_cj'],
        'K18_PERS_PITA': x['pers_pita'], 'PENYISIHAN_PERS': -x['cad_nrv'], 'ASET_PAJAK_TANGGUHAN': x['ptg'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['umj'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(O['pph'] + cpph - cpph29), 'UTANG_PPN': -(O['ppn'] + cppn_k - csetor),
        'UTANG_BANK': -sum(x['pin'].values()), 'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'], 'K18_UTANG_CUKAI': -x['ucuk'], 'K18_UTANG_PAJAK_ROKOK': -x['upr']}
    assert bs['UTANG_PPN'] + bs['PPN_MASUK'] == -x['ppn_akhir']
    assert bs['UTANG_PPH'] + bs['PPH25'] == -x['pph_akhir']
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in bs.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
    for k_, val in lr.items(): KU.append(['AKUN:' + k_, t, rnd(acc('lr:' + k_, val))])
    # kontrol TB (O.2), presisi penuh: KAPITALISASI_BIAYA nol dan SALDO_LABA tidak ditulis sebagai baris
    clb = acc('lb', x['lb'])
    n_bs = sum(bs.values()) - x['sl']
    n_lr = sum(cum['lr:' + k_] for k_ in lr)
    assert n_bs == 0, (t, float(n_bs))
    assert n_lr == -clb + cum['lr:IDLE'], (t, float(n_lr), float(clb))
    # tie-out independen: diserap = seluruh biaya pabrik menurut sifat - menganggur
    pabrik = sum(SD[(k, t)]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')) + Xg['peny_pabrik'] + x['ovh_tunai']
    assert -lr['BIAYA_DISERAP'] == pabrik - x['idle'], t
    print(t, 'TB neraca', float(n_bs), 'TB laba rugi', rnd(n_lr), '= -', rnd(clb), '+ IDLE', rnd(cum['lr:IDLE']))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
RI = []
def add(id_, idx, t, val): RI.append([id_, idx, t, f"{float(F(val)):.6f}"])
def ixo(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())   # urutan seperti kolom dimensi
for t in T:
    cap = CAP[t]; Xg = CO[('_', t)]
    for p in P:
        for s in S: add('L2.E2.INPUT_STASIUN', ixo(p=p, s=s), t, PR[(p, t)]['uin'][s])
    for p in P:
        for s in S: add('L2.E2.OUTPUT_STASIUN', ixo(p=p, s=s), t, PR[(p, t)]['uout'][s])
    for p in P: add('L2.E2.VOL_PROD', ixo(p=p), t, PR[(p, t)]['prod'])
    for p in P: add('L2.E2.UNIT_HAPUS', ixo(p=p), t, PR[(p, t)]['hapus'])
    for p in P: add('L2.E2.STOK_JADI_UNIT', ixo(p=p), t, PR[(p, t)]['akhir'])
    for s in S: add('L2.E2.JAM_MESIN', ixo(s=s), t, cap['jms'][s])
    for p in P: add('L2.E2.JAM_MESIN_P', ixo(p=p), t, cap['jm_p'][p])
    for p in P: add('L2.E2.JAM_ORANG_P', ixo(p=p), t, cap['jo_p'][p])
    add('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for s in S: add('L2.E2.SHIFT_AKTIF', ixo(s=s), t, cap['shift'][s])
    for s in S: add('L2.E2.BIAYA_SHIFT', ixo(s=s), t, cap['bshift'][s])
    for p in P: add('L2.E2.SHIFT_PRODUK', ixo(p=p), t, CO[(p, t)]['upah']['b2'])
    for p in P:
        for c in C: add('L2.E2.PDPT_NETO', ixo(p=p, c=c), t, REV[(p, c, t)]['neto'])
    for p in P:
        for c in C: add('L2.E2.PPN_HT_SELISIH', ixo(p=p, c=c), t, REV[(p, c, t)]['sel'])
    for m in M: add('L2.E2.PAKAI_M', ixo(m=m), t, BH[(m, t)]['use'])
    for m in M: add('L2.E2.BELI_RP', ixo(m=m), t, BH[(m, t)]['beli_rp'])
    for m in M: add('L2.E2.SALDO_BAHAN', ixo(m=m), t, BH[(m, t)]['ev'])
    add('L2.E2.UPAH_VARIABEL', '', t, UV[t]['tot'])
    for p in P: add('L2.E2.UPAH_VAR_PRODUK', ixo(p=p), t, CO[(p, t)]['upah']['b1'])
    for p in P: add('L2.E2.UPAH_PRODUK', ixo(p=p), t, CO[(p, t)]['upah']['tot'])
    for p in P: add('L2.E2.ENERGI', ixo(p=p), t, CO[(p, t)]['en'])
    for g in G: add('L2.E2.POOL_NILAI', ixo(g=g), t, Xg['pool'][g])
    add('L2.E2.IDLE', '', t, Xg['idle'])
    for p in P: add('L2.E2.OVH_PRODUK', ixo(p=p), t, CO[(p, t)]['ovh'])
    for p in P: add('L2.E2.SALDO_WIP', ixo(p=p), t, CO[(p, t)]['wip1'])
    for p in P: add('L2.E2.HPP_UNIT', ixo(p=p), t, CO[(p, t)]['cpp'])
    for p in P: add('L2.E2.HPP', ixo(p=p), t, CO[(p, t)]['hpp'])
    for p in P: add('L2.E2.SALDO_JADI', ixo(p=p), t, CO[(p, t)]['fg1'])
    for p in P: add('L2.E2.PITA_TEBUS_UNIT', ixo(p=p), t, CO[(p, t)]['tebus'])
    for p in P: add('L2.E2.PITA_SALDO', ixo(p=p), t, CO[(p, t)]['pv1'])
    for p in P: add('L2.E2.RATA_JADI_PUNGUT', ixo(p=p), t, CO[(p, t)]['rata'])
    for p in P: add('L2.E2.BEBAN_CUKAI_JUAL', ixo(p=p), t, CO[(p, t)]['bc_jual'])
    for p in P: add('L2.E2.BEBAN_CUKAI_KELUAR', ixo(p=p), t, CO[(p, t)]['bc_kel'])
    for p in P: add('L2.E2.BEBAN_CUKAI_HAPUS', ixo(p=p), t, CO[(p, t)]['bc_hapus'])
    for p in P: add('L2.E2.CUKAI_JADI_SALDO', ixo(p=p), t, CO[(p, t)]['cj1'])
    for p in P: add('L2.E2.UTANG_CUKAI', ixo(p=p), t, CO[(p, t)]['ucuk'])
    for p in P: add('L2.E2.UTANG_PAJAK_ROKOK', ixo(p=p), t, CO[(p, t)]['upr'])
    add('L2.E2.BEBAN_JAMINAN_CUKAI', '', t, Xg['jaminan'])
    for p in P: add('L2.E2.BEBAN_NRV', ixo(p=p), t, CO[(p, t)]['bnrv'])
    add('L3.PRD66.TARIF_BORONG_LINTING', '', t, UV[t]['tst'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)

# ---------------------------------------------------------------- pemeriksaan sendiri
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for k_, _, _ in KU: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
assert set(pl) <= {r[0] for r in KU}
prs = {r['id'] for r in rd(OUT + '/POS-RINCI.csv')}
assert prs == {r[0] for r in RI}, prs ^ {r[0] for r in RI}
di = {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')}
assert all(r['id'] in di for r in rd(MAS + '/isian.csv'))
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
assert all(r['id'] in ps for r in rd(MAS + '/saldo_awal.csv'))
assert sum(TB0.values()) == 0
# tb_awal selaras saldo_awal (akun yang punya padanan saldo)
OB = {'KAS': O['kas'], 'PIUTANG': sum(O['piut'].values()), 'CKPN': -sum(O['ckpn'].values()), 'UM_BELI': O['ump'],
      'PREPAID': sa('L1.12.PREPAID_SALDO'), 'PERS_BAHAN': sum(sa('L2.E2.SALDO_BAHAN', m=m) for m in M),
      'PERS_WIP': sum(sa('L2.E2.SALDO_WIP', p=p) for p in P),
      'PERS_JADI': sum(sa('L2.E2.SALDO_JADI', p=p) + sa('L2.E2.CUKAI_JADI_SALDO', p=p) for p in P),
      'K18_PERS_PITA': sum(sa('L2.E2.PITA_SALDO', p=p) for p in P), 'PENYISIHAN_PERS': -sum(sa('L2.E2.CAD_NRV', p=p) for p in P),
      'ASET_TETAP': sum(sa('L1.11.HARGA', a=a) for a in A), 'AKUM': -sum(sa('L1.11.AKUM', a=a) for a in A),
      'UTANG_USAHA': -O['ub'], 'UTANG_LAIN': -O['ul'], 'AKRUAL': -O['akr'], 'UTANG_THR': -sum(sa('L1.9.UTANG_THR', k=k) for k in K),
      'UTANG_GAJI': -sum(O['ug'].values()), 'UTANG_BPJS': -sum(O['ubp'].values()),
      'K18_UTANG_CUKAI': -sum(sa('L2.E2.UTANG_CUKAI', p=p) for p in P),
      'K18_UTANG_PAJAK_ROKOK': -sum(sa('L2.E2.UTANG_PAJAK_ROKOK', p=p) for p in P), 'LIAB_IMBALAN': -O['imb'],
      'UTANG_PPN': -O['ppn'], 'UTANG_BANK': -sum(O['pin'].values()), 'MODAL': -O['modal'], 'SALDO_LABA': -O['sl']}
for a, val in TB0.items(): assert OB[a] == val, (a, OB[a], val)
for a in OB: assert OB[a] == TB0.get(a, 0), a
# mutasi saldo engine menutup; pool habis + menganggur
for t in T:
    Xg = CO[('_', t)]
    alok_tot = sum(sum(CO[(p, t)]['alok'].values()) for p in P)
    assert alok_tot + Xg['idle'] == sum(Xg['pool'].values())
    assert sum(CO[(p, t)]['kegp'] for p in P) == sum(Xg['keg'].values())
    assert sum(CO[(p, t)]['upah']['tot'] for p in P) == SD[('LANGSUNG', t)]['tot'] * PB
    for m in M:
        b = BH[(m, t)]; assert b['ev'] == b['eq'] * b['avg']
    for p in P:
        c = CO[(p, t)]; r_ = PR[(p, t)]
        assert c['fg1'] == (r_['akhir']) * c['cpp'] or r_['akhir'] == 0
        assert c['pv1'] == c['pq1'] * c['avgp']
        assert c['cj1'] == r_['akhir'] * c['rata']
for c in CHECK: assert c[1] == 0 and c[2] == 0 and c[3] == 0, c
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris; semua pemeriksaan lulus')
