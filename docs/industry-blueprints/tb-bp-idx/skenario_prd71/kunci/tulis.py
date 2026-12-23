# Tulis kunci.csv dan kunci_rinci.csv PRD-71 dari hitung.py (tidak menyentuh masukan/).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hitung import *

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- pemeriksaan tambahan
for t in T:
    _ = CO[t]['_']
    alok_tot = sum(sum(CO[t][p]['alok'].values()) for p in P)
    assert alok_tot + _['idle'] == sum(_['pool'].values()), t                     # pool habis + menganggur
    assert sum(CO[t][p]['kegp'] for p in P) == sum(_['keg'].values()), t           # bagian kegiatan habis
    assert sum(CO[t][p]['upah'] for p in P) == SD[t]['LANGSUNG']['tot'], t          # upah langsung habis
    for m in M:
        b_ = BH[t][m]; assert b_['ev'] == b_['eq'] * b_['avg']
        assert b_['sv'] + b_['beli_rp'] - b_['use_rp'] == b_['ev']
    for p in P:
        c_ = CO[t][p]; r_ = PR[t][p]
        assert c_['fg0'] + c_['sel'] - c_['hpp'] - c_['afk'] == c_['fg1']
        assert r_['awal'] + r_['prod'] - r_['jual'] - r_['hapus'] == r_['akhir']
        assert c_['fg1'] == r_['akhir'] * c_['cpp']                                 # saldo Rp = unit x biaya rata-rata
    assert PG[t]['awal'] + PG[t]['kap'] - PG[t]['am'] == PG[t]['akhir']
for c_ in CHECK: assert c_[1] == 0 and c_[2] == 0 and c_[3] == 0, c_
assert OPEN_CHECK == (0, 0)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, val): cum[k_] = cum.get(k_, F(0)) + F(val); return cum[k_]
for i, t in enumerate(T):
    x = R[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_ptg'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    sdm = lambda key: sum(SD[t][k][key] for k in K)
    pool = CO[t]['_']['pool']; keg = CO[t]['_']['keg']
    lr = {  # akun laba rugi: arus bulan itu (dikumulatifkan di bawah), debit positif
        'PENJUALAN': -x['kot'], 'POTONGAN': x['rab'], 'RETUR': x['ret'], 'KLAIM': 0, 'PDPT_SAMPINGAN': 0,
        'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'K3_ROYALTI': x['roy'], 'K18_BEBAN_AMORT_PENGEMBANGAN': x['am_peng'],
        'K20_BEBAN_HAK_KEMBALI': x['bhak'], 'BEBAN_NRV': x['busang'], 'VARIANS': 0, 'JUAL_KHUSUS': 0, 'K18_BEBAN_CUKAI': 0,
        'K18_BEBAN_JAMINAN_CUKAI': 0, 'K18_BEBAN_GARANSI': 0,
        'BIAYA_DISERAP': -sum(CO[t][p]['upah'] + CO[t][p]['en'] + CO[t][p]['ovh'] for p in P), 'KAPITALISASI_BIAYA': -x['kap'],
        'ENERGI': x['energi'],
        'OVH_LISTRIK': pool[G[3]] + keg[G[3]], 'OVH_AIR': pool[G[4]] + keg[G[4]], 'OVH_PEML_MESIN': pool[G[5]] + keg[G[5]],
        'OVH_PEML_BANG': pool[G[6]], 'OVH_RT_PABRIK': pool[G[7]], 'OVH_MUTU': pool[G[8]], 'OVH_ASURANSI_PABRIK': pool[G[9]],
        'GAJI_POKOK': sdm('gaji'), 'UPAH_HARIAN': sdm('harian'), 'THR': sdm('thr'), 'BONUS': sdm('bon'),
        'BPJS_KES': sum(SD[t][k]['bp']['KES'] for k in K), 'BPJS_JHT': sum(SD[t][k]['bp']['JHT'] for k in K),
        'BPJS_JKK': sum(SD[t][k]['bp']['JKK'] for k in K), 'BPJS_JKM': sum(SD[t][k]['bp']['JKM'] for k in K),
        'BPJS_JP': sum(SD[t][k]['bp']['JP'] for k in K), 'IMBALAN': x['imbal'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_fa'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_SEWA': LS[t]['bunga'],
        'BUNGA_BANK': sum(x['bunga_f'].values()), 'PDPT_BUNGA': -x['pdpt_bunga'], 'LAIN_LAIN': 0, 'LABA_JUAL_ASET': 0,
        'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': 0, 'PPH_FINAL': 0, 'PROVISI_BEBAN': 0, 'JASA_MANAJEMEN': 0,
        'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_, ak in GA_AKUN.items(): lr[ak] = x['ga'][g_]
    lrc = {k_: acc(k_, val) for k_, val in lr.items()}
    c_ppnk = acc('_ppnk', x['ppn_k']); c_setor = acc('_setor', x['setor']); c_ppnm = acc('_ppnm', x['ppn_m'])
    c_pph = acc('_pph', x['pph']); c_pph25 = acc('_pph25', x['pph25'])
    bs = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PREPAID': x['prepaid'],
        'UM_BELI': 0, 'PIUTANG_TALANGAN': 0, 'PERS_BAHAN': x['pers_b'], 'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'],
        'PENYISIHAN_PERS': -(x['cad_b'] + x['cad_j']), 'K20_PIUTANG_BRUTO': x['pbruto'], 'K20_ASET_HAK_KEMBALI': x['hak'],
        'K18_ASET_PENGEMBANGAN': x['peng'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'ASET_PAJAK_TANGGUHAN': x['ptg'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': 0, 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'PROVISI': -x['prov'], 'K20_LIAB_DISKON': -x['ld'], 'K20_LIAB_RETUR': -x['lr'],
        'K3_UTANG_ROYALTI': -x['uroy'], 'UTANG_BANK': -sum(x['pinj'].values()), 'LIAB_SEWA': -x['liab_sewa'],
        'UTANG_PPN': -(O['ppn'] + c_ppnk - c_setor), 'PPN_MASUK': c_ppnm, 'UTANG_PPH': -(O['pph'] + c_pph), 'PPH25': c_pph25,
        'MODAL': -O['modal'], 'AKUM_OCI': -x['akum_oci'], 'UTANG_PPH_FINAL': 0}
    assert bs['UTANG_PPN'] + bs['PPN_MASUK'] == -x['ppn_akhir']
    assert bs['UTANG_PPH'] + bs['PPH25'] == -x['pph_akhir']
    # ---- revisi 11: kontrol TB (presisi penuh, sebelum pembulatan)
    _k = CO[t]['_']
    serap_t = sum(CO[t][p]['upah'] + CO[t][p]['en'] + CO[t][p]['ovh'] for p in P)                                # biaya konversi (K-34)
    LBK = LBK + x['lb'] if t != T[0] else F(0) + x['lb']
    sifat = (sum(SD[t][k]['tot'] for k in ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK']) - x['kap']
             + sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == 'PABRIK') + (LS[t]['peny'] if SEWA_TUJ == 'PABRIK' else 0)
             + sum(_k['pool'][g_] + _k['keg'][g_] for g_ in G[3:]) + x['energi'])
    assert sum(bs.values()) - x['sl'] == 0, t                                             # neraca (SALDO_LABA tidak ditulis di kunci)
    assert sum(lrc.values()) == -LBK + lrc['IDLE'], t                                     # laba rugi = -laba kumulatif + IDLE
    assert serap_t == sifat - x['idle'], t                                                  # diserap = biaya menurut sifat - menganggur
    assert (sum(CO[t][p]['bahan'] for p in P) + serap_t == sum(CO[t][p]['hpp'] + CO[t][p]['afk'] + CO[t][p]['wip1'] - CO[t][p]['wip0']
            + CO[t][p]['fg1'] - CO[t][p]['fg0'] for p in P)), t                             # arus persediaan
    print('kontrol TB', t, 'lulus; BIAYA_DISERAP bulan ini', rnd(-serap_t), 'kumulatif', rnd(lrc['BIAYA_DISERAP']), '; laba kumulatif', rnd(LBK), '; IDLE kumulatif', rnd(lrc['IDLE']))
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in {**bs, **lrc}.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))]
akun_ok = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv'))}
ids = {r[0] for r in KU}
assert set(pl) <= ids, set(pl) - ids
assert all(r[0] in pl or (r[0].startswith('AKUN:') and r[0][5:] in akun_ok) for r in KU)

# ---------------------------------------------------------------- kunci_rinci.csv
RI = []
def q6(val):
    val = F(val); s = '-' if val < 0 else ''; val = abs(val)
    n = int((val * 10**6 + F(1, 2)).__floor__())
    return f"{s}{n // 10**6}.{n % 10**6:06d}" if n else "0.000000"
def add(id_, idx, t, val): RI.append([id_, idx, t, q6(val)])
for t in T:
    cap = CAP[t]; _ = CO[t]['_']
    for p in P:
        for s in S: add('L2.E2.INPUT_STASIUN', ix(p=p, s=s), t, PR[t][p]['uin'][s])
    for p in P:
        r_ = PR[t][p]; c_ = CO[t][p]; rr = RR[t][p]
        add('L2.E2.INPUT_UNIT', ix(p=p), t, r_['inp']); add('L2.E2.VOL_PROD', ix(p=p), t, r_['prod'])
        add('L2.E2.UNIT_HAPUS', ix(p=p), t, r_['hapus']); add('L2.E2.JAM_MESIN_P', ix(p=p), t, cap['jm_p'][p])
        add('L2.E2.JAM_ORANG_P', ix(p=p), t, cap['jo_p'][p])
    add('L2.E2.UTIL_PENENTU', '', t, cap['umax']); add('L2.E2.FAKTOR_SERAP', '', t, cap['fs'])
    for key, id_ in (('kot', 'L2.E2.PDPT_KOTOR'), ('rab', 'L2.E2.DISKON'), ('ret', 'L2.E2.RETUR'), ('neto', 'L2.E2.PDPT_NETO')):
        for p in P:
            for c in C: add(id_, ix(p=p, c=c), t, REV[t][(p, c)][key])
    for p in P:
        rr = RR[t][p]; c_ = CO[t][p]
        add('L2.E2.LIAB_DISKON', ix(p=p), t, rr['ld']); add('L2.E2.LIAB_RETUR', ix(p=p), t, rr['lr'])
        add('L2.E2.ASET_HAK', ix(p=p), t, c_['hak']); add('L2.E2.BEBAN_HAK_KEMBALI', ix(p=p), t, c_['bhak'])
        add('L2.E2.BEBAN_ROYALTI', ix(p=p), t, rr['roy']); add('L2.E2.SALDO_UTANG_ROYALTI', ix(p=p), t, rr['uroy'])
    for m in M:
        b_ = BH[t][m]
        add('L2.E2.HARGA_BAHAN', ix(m=m), t, b_['h']); add('L2.E2.PAKAI_M', ix(m=m), t, b_['use'])
        add('L2.E2.BELI_RP', ix(m=m), t, b_['beli_rp']); add('L2.E2.HARGA_RATA', ix(m=m), t, b_['avg'])
        add('L2.E2.SALDO_BAHAN', ix(m=m), t, b_['ev']); add('L2.E2.CAD_USANG_BAHAN', ix(m=m), t, b_['cad'])
    for p in P: add('L2.E2.CAD_USANG_JADI', ix(p=p), t, CO[t][p]['cadj'])
    add('L2.E2.BEBAN_USANG', '', t, _['busang'])
    for p in P: add('L2.E2.ENERGI', ix(p=p), t, CO[t][p]['en'])
    for g_ in G: add('L2.E2.POOL_NILAI', ix(g=g_), t, _['pool'][g_])
    add('L2.E2.IDLE', '', t, _['idle'])
    for p in P: add('L2.E2.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
    for p in P: add('L2.E2.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah'])
    add('L2.E2.KAPITAL_PENGEMBANGAN', '', t, PG[t]['kap']); add('L2.E2.AMORT_PENGEMBANGAN', '', t, PG[t]['am'])
    add('L2.E2.SALDO_PENGEMBANGAN', '', t, PG[t]['akhir'])
    for p in P:
        c_ = CO[t][p]
        add('L2.E2.BIAYA_PROD', ix(p=p), t, c_['biaya']); add('L2.E2.SALDO_WIP', ix(p=p), t, c_['wip1'])
        add('L2.E2.HPP_UNIT', ix(p=p), t, c_['cpp']); add('L2.E2.HPP', ix(p=p), t, c_['hpp'])
        add('L2.E2.AFKIR', ix(p=p), t, c_['afk']); add('L2.E2.SALDO_JADI', ix(p=p), t, c_['fg1'])
RI.sort(key=lambda r: (r[0], r[1], r[2]))
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], RI)
pr = [r['id'] for r in csv.DictReader(open(OUT + '/POS-RINCI.csv'))]
assert set(pr) == {r[0] for r in RI}, set(pr) ^ {r[0] for r in RI}
# id isian ada di DAFTAR-INPUT, id saldo_awal ada di POS-SALDO (pemeriksaan masukan apa adanya)
di = {r['id'] for r in csv.DictReader(open(OUT + '/DAFTAR-INPUT.csv'))}
ps = {r['id'] for r in csv.DictReader(open(OUT + '/POS-SALDO.csv'))}
miss_is = sorted({k_[0] for k_ in IS} - di); miss_sa = sorted({k_[0] for k_ in SA} - ps)
tb_sa_ok = all(abs(sum(TB0.values())) == 0 for _ in [0])
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(RI), 'baris; isian di luar DAFTAR-INPUT:', miss_is, '; saldo_awal di luar POS-SALDO:', miss_sa)
