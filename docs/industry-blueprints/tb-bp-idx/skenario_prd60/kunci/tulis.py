# Menulis kunci.csv dan kunci_rinci.csv PRD-60 dari hitung.py (hitung tangan penyusun kunci). masukan/ TIDAK disentuh.
exec(open('/home/claude/skenario_prd60/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {'kantor program': 'OVH_LAP_KANTOR_LAP', 'utilitas lini rakit': 'OVH_LAP_UTIL_LAP', 'pemeliharaan mesin': 'OVH_LAP_PEML_ALAT',
       'keselamatan kerja': 'OVH_LAP_KESELAMATAN', 'asuransi program': 'OVH_LAP_ASURANSI_CAR',
       'pengamanan fasilitas': 'OVH_LAP_PENGAMANAN', 'inspeksi mutu': 'OVH_LAP_UJI_MUTU'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
AKUN_ALL = {}
POS_ALL = {}
for i_, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']; kt = KT[t]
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
    kap_kum = acc('kap', KAPDEV[t]['kap_tl'] + KAPDEV[t]['kap_sp'])
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()),
        'UM_BELI': x['umpk'], 'PREPAID': x['prepaid'], 'PERS_MATERIAL': x['pers_m'], 'PENYISIHAN_PERS': -x['cad'],
        'ASET_KONTRAK': x['aset_k'], 'PIUTANG_RETENSI': x['ret'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'K18_ASET_PENGEMBANGAN': x['peng'], 'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0,
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -x['umpl'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'LIAB_KONTRAK': -x['liab_k'], 'UM_KONTRAK': -x['umk'], 'PROVISI_PEMELIHARAAN': -x['peml'],
        'PROVISI_RUGI_KONTRAK': -x['rugi'], 'UTANG_PPH_FINAL': 0,
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', x['pph25']),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'], 'SALDO_LABA': -x['sl'],       # O.2: saldo laba laporan
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PDPT_KONSTRUKSI': -acc('pend', x['pend']), 'PENJUALAN': 0,
        'HPP_BAHAN_KONTRAK': acc('bahan', sum(DC[t][r]['bahan'] for r in RR)),
        'HPP_SUBKON_KONTRAK': acc('subkon', sum(DC[t][r]['subkon'] for r in RR)),
        'HPP_SEWA_ALAT_KONTRAK': acc('sewa_alat', sum(DC[t][r]['sewa'] for r in RR)),
        'HPP_OVH_TUNDA': acc('tunda', x['tunda']), 'K7_HPP_MOBIL_DEMOB': acc('mobil', x['mobil']),
        'HPP_PEMELIHARAAN': acc('b_peml', x['b_peml']), 'HPP_RUGI_KONTRAK': acc('b_rugi', x['b_rugi']),
        'BEBAN_NRV': acc('b_usang', x['b_usang']), 'VARIANS_KONTRAK': 0, 'IDLE': acc('idle', x['idle']),
        'JUAL_KHUSUS': acc('tender', x['tender']), 'K20_BEBAN_AMORT_LUAR_HPP': acc('amort_peng', x['amort_peng']),
        'KAPITALISASI_BIAYA': -kap_kum,                                           # O.2, K-29b: sebelum amortisasi, kredit
        'KIRIM': 0, 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PPD[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama']), 'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    assert set(akun) <= {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    AKUN_ALL[t] = akun; POS_ALL[t] = pos
    # uji silang O.2 (revisi 10): jumlah akun neraca nol; jumlah akun laba rugi = -(laba bersih kumulatif) + saldo IDLE
    jenis = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    ner = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(F(v) for k_, v in akun.items() if jenis[k_] in ('pendapatan', 'beban'))
    assert ner == 0, (t, float(ner))
    assert lr == -acc('lb', x['lb']) + akun['IDLE'], (t, float(lr))
    assert {jenis[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for ti, t in enumerate(T):
    c_ = CO[t]['_']; x = R[t]; kt = KT[t]
    for r in RR:
        p = PR[t][r]; k_ = kt[r]; d = DC[t][r]; co = CO[t][r]
        kr('L3.PRD60.DENDA_ESTIMASI', ix(r=r), t, DEN[t][r]['denda'])
        kr('L2.E7.NILAI_KONTRAK_AWAL', ix(r=r), t, NK[t][r]); kr('L2.E7.RAP_TOTAL', ix(r=r), t, RAP[t][r])
        for i in II: kr('L2.E7.VOL_TERPASANG', ix(r=r, i=i), t, VOL[t][(r, i)])
        kr('L2.E7.EV_BULAN', ix(r=r), t, p['ev']); kr('L2.E7.PROGRES_KUM', ix(r=r), t, p['progres'])
        kr('L2.E7.BIAYA_KUM', ix(r=r), t, k_['biaya_kum']); kr('L2.E7.EAC', ix(r=r), t, k_['eac'])
        kr('L2.E7.POC_KUM', ix(r=r), t, k_['poc']); kr('L2.E7.PDPT_POC', ix(r=r), t, k_['pdpt'])
        kr('L2.E7.TERMIN_BRUTO', ix(r=r), t, k_['bruto']); kr('L2.E7.UM_DITERIMA', ix(r=r), t, k_['um_terima'])
        kr('L2.E7.POTONG_UM', ix(r=r), t, k_['pot_um']); kr('L2.E7.RETENSI_CAIR', ix(r=r), t, k_['ret_tagih'])
        kr('L2.E7.TAGIH_PIUTANG', ix(r=r), t, k_['tagih'])
        kr('L2.E7.ASET_KONTRAK', ix(r=r), t, k_['aset_k']); kr('L2.E7.LIAB_KONTRAK', ix(r=r), t, k_['liab_k'])
        kr('L2.E7.PROVISI_PEML', ix(r=r), t, k_['peml'])
        kr('L2.E7.BIAYA_BAHAN_R', ix(r=r), t, d['bahan']); kr('L2.E7.BIAYA_SUBKON_SEWA', ix(r=r), t, d['ss'])
        kr('L2.E7.UPAH_PROYEK', ix(r=r), t, co['upah'])
        kr('L2.E7.OVH_PROYEK', ix(r=r), t, co['ovh']); kr('L2.E7.BIAYA_KONTRAK', ix(r=r), t, co['biaya'])
    for m in M:
        n = INV[t][m]
        kr('L2.E7.HARGA_BAHAN', ix(m=m), t, n['harga']); kr('L2.E7.BELI_UNIT', ix(m=m), t, n['beli'])
        kr('L2.E7.HARGA_RATA', ix(m=m), t, n['avg']); kr('L2.E7.SALDO_MATERIAL', ix(m=m), t, n['ev'])
    kr('L2.E7.BEBAN_USANG', '', t, x['b_usang'])
    for s in S: kr('L2.E7.UTILISASI', ix(s=s), t, SDR[t][s]['util'])
    kr('L2.E7.FAKTOR_SERAP', '', t, c_['fs']); kr('L2.E7.IDLE', '', t, c_['idle'])
    kr('L2.E7.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E7.POOL_UTIL_LAP_GERAK', '', t, c_['gerak']['utilitas lini rakit'])
    kr('L2.E7.POOL_UJI_MUTU_GERAK', '', t, c_['gerak']['inspeksi mutu'])
    kr('L2.E7.KAPITAL_PENGEMBANGAN', '', t, KAPDEV[t]['kap']); kr('L2.E7.AMORT_PENGEMBANGAN', '', t, KAPDEV[t]['amort'])
    for c in C: kr('L2.E7.BEBAN_JUAL_LAIN', ix(c=c), t, x['tender_c'][c])
    kr('L3.PRD60.KURS_BEDA_MEMO', '', t, sum(INV[t][m]['kurs_memo'] for m in M))
    kr('L3.PRD60.FSLI_19', '', t, sum(kt[r]['fsli19'] for r in RR))
    jo_tot = c_['jo_tot']
    kr('L3.PRD60.TARIF_JAM_MEMO', '', t, (sum(CO[t][r]['upah'] + CO[t][r]['ovh'] for r in RR) / jo_tot) if jo_tot else 0)
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a, v in TB0: assert a in akun_ok, a
assert sum(v for _, v in TB0) == 0
# tb_awal selaras dengan saldo pembuka akun TB yang dihitung dari saldo_awal
tb0 = dict(TB0)
cek0 = {'KAS': O['kas'], 'PIUTANG': sum(O['piutang'].values()), 'CKPN': -sum(O['ckpn'].values()), 'UM_BELI': O['um_pemasok'],
        'PREPAID': O['prepaid'], 'PERS_MATERIAL': sum(O['pers'].values()), 'PENYISIHAN_PERS': -sum(O['cad'].values()),
        'ASET_KONTRAK': sum(E0[r]['aset_k'] for r in RR), 'PIUTANG_RETENSI': sum(E0[r]['ret'] for r in RR),
        'ASET_TETAP': sum(AS[a]['h0'] for a in A), 'AKUM': -sum(AS[a]['ak0'] for a in A), 'ASET_PAJAK_TANGGUHAN': O['pt'],
        'UTANG_USAHA': -O['utang_bahan'], 'UTANG_LAIN': -O['utang_lain'], 'AKRUAL': -O['akrual'],
        'UTANG_THR': -sum(O['thr'].values()), 'UTANG_GAJI': -sum(O['gaji'].values()), 'UTANG_BPJS': -sum(O['bpjs'].values()),
        'UTANG_BONUS': -sum(O['bonus'].values()), 'LIAB_IMBALAN': -O['imbalan'], 'UTANG_PPH': -O['pph'], 'UTANG_PPN': -O['ppn'],
        'UTANG_BANK': -sum(O['pinjaman'].values()), 'PROVISI': -O['provisi'], 'LIAB_KONTRAK': -sum(E0[r]['liab_k'] for r in RR),
        'UM_KONTRAK': -sum(E0[r]['um'] for r in RR), 'PROVISI_PEMELIHARAAN': -sum(E0[r]['peml'] for r in RR),
        'PROVISI_RUGI_KONTRAK': -sum(E0[r]['rugi'] for r in RR), 'MODAL': -O['modal'], 'SALDO_LABA': -O['sl']}
for a, v in cek0.items(): assert tb0.get(a, F(0)) == v, (a, float(tb0.get(a, 0)), float(v))
for a, v in tb0.items(): assert a in cek0 or v == 0, a
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
nang = {}
for a in ANG: nang[a['dimensi']] = nang.get(a['dimensi'], 0) + 1
angset = {(a['dimensi'], a['anggota']) for a in ANG}
from collections import Counter
cnt = Counter(r[0] for r in KR)
for id_, n_ in cnt.items():
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= nang[d]
    assert n_ == want, (id_, n_, want)
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in (idx.split('|') if idx else []):
        d, v_ = kv.split('=', 1); assert (d, v_) in angset, (id_, kv)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; tb_awal selaras; akun neraca berjumlah nol; akun laba rugi = laba bersih kum +/- IDLE')
for t in T:
    x = R[t]
    print(t, 'aset', rnd(x['aset']), 'liab+ek', rnd(x['liab'] + x['ek']), 'kas awal', rnd(x['kas0']), 'arus bersih',
          rnd(x['op'] + x['inv'] + x['fin']), 'kas akhir', rnd(x['kas']))
