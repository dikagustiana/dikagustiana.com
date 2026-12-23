# Tulis kunci.csv dan kunci_rinci.csv PRD-24 dari hitung.py (penyusun kunci). Tidak menyentuh masukan/.
import sys
sys.argv = ['hitung']
exec(open('/home/claude/skenario_prd24/kunci/hitung.py').read().split("if __name__")[0])
exec(open('/home/claude/skenario_prd24/kunci/tb11.py', encoding='utf-8').read())  # revisi 11: BIAYA_DISERAP dan kontrol TB

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def d6(x):
    x = F(x)
    q = x * 10 ** 6
    n = math.floor(q + F(1, 2)) if q >= 0 else -math.floor(-q + F(1, 2))
    s = f"{abs(n) // 10**6}.{abs(n) % 10**6:06d}"
    return ('-' if n < 0 else '') + s

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def ac(k, val): cum[k] = cum.get(k, F(0)) + F(val)
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['pt_beban'],
        'L1.13.UTANG_PPH': x['pph_akhir'], 'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0,
        'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'],
        'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
        'L1.13.AKUM_OCI': O['oci'] + sum(R[t2]['oci'] for t2 in T[:i + 1]),
        'L1.13.MODAL': O['modal'] + sum(R[t2]['setmod'] for t2 in T[:i + 1]), 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'],
        'L1.15.MK_ASET': x['mka'], 'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'],
        'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'],
        'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
        'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    # arus kumulatif untuk akun TB
    ac('ppn_k', x['ppn_k']); ac('setor', x['setor']); ac('ppn_m', x['ppn_m']); ac('pph', x['pph'])
    ac('pph25', x['pph25']); ac('pph29', x['pph29'])
    sd = SD[t]
    plm = {
        'PENJUALAN': -sum(r['kot'] for r in x['rev'].values()),
        'POTONGAN': sum(r['pot'] for r in x['rev'].values()), 'KLAIM': sum(r['kl'] for r in x['rev'].values()),
        'RETUR': sum(r['ret'] for r in x['rev'].values()), 'PDPT_SAMPINGAN': -sum(x['afal'].values()),
        'HPP': x['hpp_p'], 'IDLE': x['idle'], 'AFKIR': x['afk'], 'VARIANS': 0, 'BEBAN_NRV': 0, 'JUAL_KHUSUS': 0,
        'K18_BEBAN_CUKAI': 0, 'K18_BEBAN_JAMINAN_CUKAI': 0, 'K18_BEBAN_GARANSI': 0, 'K18_BEBAN_AMORT_PENGEMBANGAN': 0,
        'K3_ROYALTI': 0, 'K20_BEBAN_HAK_KEMBALI': 0,
        'ENERGI': x['energi'],
        'OVH_LISTRIK': c_['pool']['listrik pabrik'] + c_['gerak']['listrik pabrik'],
        'OVH_AIR': c_['pool']['air dan utilitas'] + c_['gerak']['air dan utilitas'],
        'OVH_PEML_MESIN': c_['pool']['pemeliharaan mesin'] + c_['gerak']['pemeliharaan mesin'],
        'OVH_PEML_BANG': c_['pool']['pemeliharaan bangunan'], 'OVH_RT_PABRIK': c_['pool']['rumah tangga pabrik'],
        'OVH_MUTU': c_['pool']['mutu dan sanitasi'], 'OVH_ASURANSI_PABRIK': c_['pool']['asuransi pabrik'],
        'GAJI_POKOK': sum(sd[k]['gaji'] for k in K), 'UPAH_HARIAN': sd['LANGSUNG']['harian'],
        'THR': sum(sd[k]['thr'] for k in K), 'BONUS': sum(sd[k]['bon'] for k in K),
        'BPJS_KES': sum(sd[k]['bp']['KES'] for k in K), 'BPJS_JHT': sum(sd[k]['bp']['JHT'] for k in K),
        'BPJS_JKK': sum(sd[k]['bp']['JKK'] for k in K), 'BPJS_JKM': sum(sd[k]['bp']['JKM'] for k in K),
        'BPJS_JP': sum(sd[k]['bp']['JP'] for k in K), 'IMBALAN': x['imbal'],
        'KIRIM': x['kirim'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'],
        'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_fa'], 'PENY_ROU': LS[t]['peny'],
        'BUNGA_SEWA': LS[t]['bunga'], 'BUNGA_BANK': x['bunga_ki'] + x['bunga_rk'], 'PDPT_BUNGA': -x['pdpt_bunga'],
        'LAIN_LAIN': -x['lain_in'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PAJAK_KINI': x['pph'],
        'PAJAK_TANGGUHAN': x['pt_beban'], 'PPH_FINAL': 0, 'PROVISI_BEBAN': x['prov_beban'], 'JASA_MANAJEMEN': 0,
        'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_ in GA_ID: plm[GA_AKUN[g_]] = x['ga'][g_]
    plm['BIAYA_DISERAP'] = -tb11_bulan(t)['serap']
    for k_, val in plm.items(): ac('PL:' + k_, val)
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'] + cum['pph29'], 'MODAL': -pos['L1.13.MODAL']}
    tb11_kontrol(t, {**akun, **{k_: cum['PL:' + k_] for k_ in plm}})
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
    for k_ in plm: KU.append(['AKUN:' + k_, t, rnd(cum['PL:' + k_])])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
tb11_simpan()

pl = [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))]
akun_tb = {r['kunci'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
assert set(pl) <= {r[0] for r in KU}, set(pl) - {r[0] for r in KU}
for r in KU:
    assert r[0] in pl or (r[0].startswith('AKUN:') and r[0][5:] in akun_tb), r[0]

# ---------------------------------------------------------------- kunci_rinci.csv
DIM = {'p': P, 'c': C, 's': S, 'm': M, 'g': G}
def combos(dims):
    if dims in ('-', ''): return [()]
    ds = dims.split(',')
    out = [()]
    for d in ds: out = [o + ((d, x),) for o in out for x in DIM[d]]
    return out
def val(id_, t, ix):
    q = dict(ix); p = q.get('p'); s = q.get('s'); c = q.get('c'); m = q.get('m'); g = q.get('g')
    cap = CAP[t]; co = CO[t]; pr = PR[t]; c_ = co['_']
    tab = {
        'L2.E2.INPUT_STASIUN': lambda: pr[p]['uin'][s], 'L2.E2.OUTPUT_STASIUN': lambda: pr[p]['uout'][s],
        'L2.E2.INPUT_UNIT': lambda: pr[p]['inp'], 'L2.E2.VOL_PROD': lambda: pr[p]['prod'],
        'L2.E2.UNIT_HAPUS': lambda: pr[p]['hapus'], 'L2.E2.STOK_JADI_UNIT': lambda: pr[p]['akhir'],
        'L2.E2.JAM_TERSEDIA': lambda: cap['avail'][s], 'L2.E2.JAM_MESIN': lambda: cap['jm_s'][s],
        'L2.E2.JAM_MESIN_P': lambda: cap['jm_p'][p], 'L2.E2.JAM_ORANG_P': lambda: cap['jo_p'][p],
        'L2.E2.UTIL_PENENTU': lambda: cap['umax'], 'L2.E2.FAKTOR_SERAP': lambda: cap['fs'],
        'L2.E2.SHIFT_AKTIF': lambda: cap['shift'][s], 'L2.E2.BIAYA_SHIFT': lambda: cap['bshift'][s],
        'L2.E2.SHIFT_PRODUK': lambda: UV[t]['shp'][p],
        'L2.E2.PDPT_KOTOR': lambda: REV[t][(p, c)]['kot'], 'L2.E2.PDPT_NETO': lambda: REV[t][(p, c)]['neto'],
        'L2.E2.PDPT_GRADE2': lambda: R[t]['afal'][p],
        'L2.E2.HARGA_BAHAN': lambda: BH[t][m]['h'], 'L2.E2.PAKAI': lambda: USE[t][(p, m)],
        'L2.E2.PAKAI_M': lambda: BH[t][m]['use'], 'L2.E2.BELI_RP': lambda: BH[t][m]['beli_rp'],
        'L2.E2.HARGA_RATA': lambda: BH[t][m]['avg'], 'L2.E2.SALDO_BAHAN': lambda: BH[t][m]['ev'],
        'L2.E2.UPAH_VARIABEL': lambda: UV[t]['tot'], 'L2.E2.UPAH_VAR_PRODUK': lambda: UV[t]['per'][p]['tot'],
        'L2.E2.UPAH_PRODUK': lambda: co[p]['upah']['tot'], 'L2.E2.ENERGI': lambda: co[p]['en']['tot'],
        'L2.E2.POOL_LISTRIK_GERAK': lambda: c_['gerak']['listrik pabrik'],
        'L2.E2.POOL_PEML_MESIN_GERAK': lambda: c_['gerak']['pemeliharaan mesin'],
        'L2.E2.POOL_NILAI': lambda: c_['pool'][g], 'L2.E2.IDLE': lambda: c_['idle'],
        'L2.E2.OVH_GERAK': lambda: co[p]['ovg'], 'L2.E2.OVH_PRODUK': lambda: co[p]['ovh'],
        'L2.E2.BIAYA_PROD': lambda: co[p]['biaya'], 'L2.E2.SALDO_WIP': lambda: co[p]['wip1'],
        'L2.E2.HPP_UNIT': lambda: co[p]['cpp'], 'L2.E2.HPP': lambda: co[p]['hpp'], 'L2.E2.AFKIR': lambda: co[p]['afk'],
        'L2.E2.SALDO_JADI': lambda: co[p]['fg1']}
    return tab[id_]()
KR = []
for r in csv.DictReader(open(OUT + '/POS-RINCI.csv', encoding='utf-8')):
    for ix in combos(r['dimensi']):
        idx = '|'.join(f'{d}={x}' for d, x in ix)
        for t in T:
            KR.append([r['id'], idx, t, d6(val(r['id'], t, ix))])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
print('kunci.csv', len(KU), 'baris; kunci_rinci.csv', len(KR), 'baris')
