# Menulis kunci.csv dan kunci_rinci.csv PRD-72 dari hitung.py (hitung tangan penyusun kunci). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_prd72/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import hashlib


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


def ix(**kw):
    return '|'.join(f'{k}={v}' for k, v in kw.items())


GA_AKUN = {gid: 'GA_' + gid for gid in ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN',
                                         'ASURANSI', 'TI', 'PEML_KANTOR', 'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']}

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}


def acc(k_, v):
    cum[k_] = cum.get(k_, F(0)) + F(v)
    return cum[k_]


for i, t in enumerate(T):
    x = R[t]; e = E11[t]; co = CO5[t]; rv = RV5[t]; u = e['u']
    for k_, v in [('ppn_k', x['ppn_k']), ('setor', x['setor']), ('ppn_m', x['ppn_m']), ('pph', x['pph']), ('pph25', x['pph25']),
                  ('pph29', x['pph29']),
                  ('sewa_kot', sum(r_['kot'] for r_ in rv['rev'].values())), ('sewa_pot', sum(r_['pot'] for r_ in rv['rev'].values())),
                  ('lay', sum(rv['lay_c'].values())), ('idle5', co['idle']),
                  ('pdpt_prop', sum(u[ry]['pdpt'] for ry in RY)), ('hangus', e['hangus']), ('iuran', e['iuran']),
                  ('hpp_prop', sum(u[ry]['hpp'] for ry in RY)), ('garansi', sum(u[ry]['b_garansi'] for ry in RY)),
                  ('idle11', e['idle']), ('kawasan', e['kawasan']), ('amort_kom', e['kom_amort']), ('akresi', e['akresi']),
                  ('nrv', sum(u[ry]['b_nrv'] for ry in RY)),
                  ('komisi', x['komisi']), ('promosi', x['promosi']), ('listing', x['listing']), ('jual_khusus', rv['beban_jual']),
                  ('bck', x['bck']), ('imbalan', x['imbal']), ('amort', PP[t]['amort']), ('bersama', x['bersama']),
                  ('bunga_sewa', x['bunga_sewa']), ('pdpt_bunga', x['pdpt_bunga']), ('laba_lepas', x['laba_lepas']),
                  ('prov_beban', x['prov_beban']), ('b_tangguh', x['b_tangguh']), ('final', x['final_beban']),
                  # revisi 11 (O.1): akun yang kini didefinisikan kebijakan
                  ('bahan', sum(co['bahan_z'].values())), ('kap_biaya', sum(e['ovh_kap'].values())), ('kap_bunga', e['bkap_tot']),
                  ('bunga_bank', e['bunga_tot'])] + \
                 [('ovh11_' + str(n_), e['pool'][G11[n_]]) for n_ in range(4, 8)] + \
                 [('lb', x['lb']),   # komponen di luar akun yang ditulis; hanya untuk kontrol laba rugi O.1
                  ('lain_kontrol', sum(SD[t][k]['tot'] for k in K) + x['peny_tot'] + co['tunai'] + x['kirim'] - x['lain_in']
                   - x['dep_potong'] + sum(rv['ins_amort'].values()) + sum(r_['kl'] for r_ in rv['rev'].values()))] + \
                 [(gid, x['ga'][gid]) for gid in GA_AKUN]:
        acc(k_, v)
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguh'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': x['final_beban'], 'L1.13.SALDO_PPH_FINAL': x['fin_akhir'], 'L1.13.PPN_KELUARAN': x['ppn_k'],
        'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'],
        'L1.13.SALDO_PPN': x['ppn_akhir'], 'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
        'L1.13.AKUM_OCI': x['akum_oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    ln = e['ln']; km = e['km']; kt = e['kt']; re = e['re']
    # akun TB: debit positif, kredit negatif (sama dengan tb_awal.csv dan kunci OPS-40)
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['ump'],
        'PREPAID': x['prepaid'], 'PPH25': cum['pph25'], 'PPN_MASUK': cum['ppn_m'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'],
        'ADP': x['adp'], 'ROU': x['rou'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
        'UM_JUAL': -(sum(x['umc'].values()) + sum(rv['muka'].values())), 'AKRUAL': -x['akr'], 'UTANG_THR': -x['thr'],
        'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'UTANG_PPH': -(s0('L1.13.UTANG_PPH') + cum['pph'] - cum['pph29']),
        'UTANG_PPN': -(s0('L1.13.SALDO_PPN') + cum['ppn_k'] - cum['setor']), 'UTANG_BANK': -sum(x['pinj'].values()),
        'LIAB_SEWA': -x['liab_sewa'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        'UTANG_PPH_FINAL': -x['fin_akhir'], 'PERS_BAHAN': x['pers_b'],
        'K15_PERS_BANK_TANAH': sum(ln[r]['bank'] for r in R_), 'K15_PERS_TANAH_KEMBANG': sum(km[r]['kem'] for r in R_),
        'K15_PERS_REAL_ESTAT': sum(re[r]['re_rp'] for r in R_), 'K15_CAD_NRV': -sum(e['u'][ry]['nrv'] for ry in RY),
        'K15_UM_LAHAN': sum(ln[r]['um_lahan'] for r in R_), 'K15_UM_KONTRAKTOR': sum(kt[r]['um_kontr'] for r in R_),
        'K15_ASET_KONTRAK': sum(e['u'][ry]['aset_kontrak'] for ry in RY), 'K15_ASET_KOMISI': sum(e['u'][ry]['komisi'] for ry in RY),
        'K15_ASET_KPR_TAHAN': sum(e['u'][ry]['tahan'] for ry in RY), 'K15_LIAB_KONTRAK': -sum(e['u'][ry]['liab_kontrak'] for ry in RY),
        'K15_UTANG_KONTRAKTOR': -sum(kt[r]['ukontr'] for r in R_), 'K15_UTANG_RETENSI': -sum(kt[r]['retensi'] for r in R_),
        'K15_UTANG_REFUND': -sum(e['u'][ry]['refund'] for ry in RY), 'K15_PROVISI_GARANSI': -sum(re[r]['garansi'] for r in R_),
        'K15_TAKSIRAN_BIAYA': -sum(re[r]['taksiran'] for r in R_),
        'K5_JAMINAN': -sum(rv['dep'].values()), 'K5_UTANG_PUNGUT': -sum(rv['pungut'].values()), 'K5_ASET_KONTRAK': sum(rv['ak'].values()),
        'K5_INSENTIF_TANGGUH': sum(rv['ins'].values()), 'K5_ASET_SEWA_GL': sum(rv['gl'].values()), 'K5_PROP_INV': rv['prop'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol)
        'PENJUALAN': -cum['sewa_kot'], 'POTONGAN': cum['sewa_pot'], 'K5_PDPT_LAYANAN': -cum['lay'], 'IDLE': cum['idle5'],
        'K15_PDPT_PROPERTI': -cum['pdpt_prop'], 'K15_PDPT_HANGUS': -cum['hangus'], 'K15_PDPT_IURAN': -cum['iuran'],
        'K15_HPP_PROPERTI': cum['hpp_prop'], 'K15_HPP_GARANSI': cum['garansi'], 'K15_HPP_OVH_IDLE': cum['idle11'],
        'K15_BEBAN_KAWASAN': cum['kawasan'], 'K15_AMORT_KOMISI': cum['amort_kom'], 'K15_BEBAN_PENDANAAN': cum['akresi'],
        'BEBAN_NRV': cum['nrv'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'], 'LISTING': cum['listing'],
        'JUAL_KHUSUS': cum['jual_khusus'], 'CKPN_BEBAN': cum['bck'], 'IMBALAN': cum['imbalan'], 'AMORT_PREPAID': cum['amort'],
        'JASA_MANAJEMEN': cum['bersama'], 'BUNGA_SEWA': cum['bunga_sewa'], 'PDPT_BUNGA': -cum['pdpt_bunga'],
        'LABA_JUAL_ASET': -cum['laba_lepas'], 'PROVISI_BEBAN': cum['prov_beban'], 'PAJAK_KINI': cum['pph'],
        'PAJAK_TANGGUHAN': cum['b_tangguh'], 'PPH_FINAL': cum['final'],
        # revisi 11 (O.1)
        'HPP': cum['bahan'], 'KAPITALISASI_BIAYA': -cum['kap_biaya'], 'KAPITALISASI_BUNGA': -cum['kap_bunga'], 'BUNGA_BANK': cum['bunga_bank'],
        'K15_OVH_PERIZINAN': cum['ovh11_4'], 'K15_OVH_KEAMANAN': cum['ovh11_5'], 'K15_OVH_ASURANSI': cum['ovh11_6'],
        'K15_OVH_PEML_LOKASI': cum['ovh11_7'], 'SALDO_LABA': -x['sl']}
    for gid, ak_ in GA_AKUN.items():
        if any(g('L1.10.' + gid + '_DASAR', tt, d=dd) for tt in T for dd in DEPT):
            akun[ak_] = cum[gid]
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items():
        KU.append([k_, t, rnd(v)])
    for k_, v in akun.items():
        KU.append(['AKUN:' + k_, t, rnd(v)])
    # saldo akun neraca + laba berjalan menutup (pemeriksaan TB menurut kunci)
    neraca = {'KAS', 'PIUTANG', 'CKPN', 'UM_BELI', 'PREPAID', 'PPH25', 'PPN_MASUK', 'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'UTANG_USAHA',
              'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI', 'UTANG_BPJS', 'ASET_PAJAK_TANGGUHAN', 'UTANG_BONUS',
              'LIAB_IMBALAN', 'UTANG_PPH', 'UTANG_PPN', 'UTANG_BANK', 'LIAB_SEWA', 'PROVISI', 'MODAL', 'AKUM_OCI', 'UTANG_PPH_FINAL',
              'PERS_BAHAN'} | {k_ for k_ in akun if k_.startswith(('K15_PERS', 'K15_CAD', 'K15_UM', 'K15_ASET', 'K15_LIAB', 'K15_UTANG',
                                                                     'K15_PROVISI', 'K15_TAKSIRAN', 'K5_JAMINAN', 'K5_UTANG',
                                                                     'K5_ASET', 'K5_INSENTIF', 'K5_PROP'))}
    # dalam tanda TB: jumlah semua akun neraca selain SALDO_LABA = saldo laba akhir (yang di TB tercatat kredit)
    assert sum(akun[k_] for k_ in neraca) - x['sl'] == 0, (t, float(sum(akun[k_] for k_ in neraca) - x['sl']))
    # O.1: akun neraca (dengan SALDO_LABA) nol; akun laba rugi = - laba bersih kumulatif + IDLE + K15_HPP_OVH_IDLE.
    # 'lain_kontrol' = SDM, penyusutan, pool 4-10 dan energi E5, pengiriman, lain-lain, jaminan dipotong, amortisasi insentif, klaim:
    # bagian laba rugi yang akunnya tidak ditulis di kunci.
    jenis = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
    ner = sum(v for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(v for k_, v in akun.items() if jenis[k_] in ('beban', 'pendapatan')) + cum['lain_kontrol']
    assert {jenis[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'beban', 'pendapatan'}
    sel_lr = lr - (-cum['lb'] + akun['IDLE'] + akun['K15_HPP_OVH_IDLE'])
    print(t, 'kontrol TB: neraca', ner, '| laba rugi', sel_lr, '| komponen tak ditulis', rnd(cum['lain_kontrol']), '| laba kum', rnd(cum['lb']))
    assert ner == 0 and sel_lr == 0, (t, float(ner), float(sel_lr))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []


def kr(id_, idx, t, v):
    KR.append([id_, idx, t, f"{float(F(v)):.6f}"])


for t in T:
    e = E11[t]; u = e['u']; v = V5[t]; co = CO5[t]; rv = RV5[t]
    for (r, y) in RY:
        x = u[(r, y)]
        i_ = ix(r=r, y=y)
        for id_, val in [('SERAH_UNIT', x['serah']), ('STOK_TERJUAL', x['stj']), ('KUM_JUAL', x['kjual']), ('PEN_UM', x['terima']),
                         ('UM_KUM', x['um']), ('AKRESI', x['akresi']), ('PDPT_PROPERTI', x['pdpt']), ('KPR_TAHAN_SALDO', x['tahan']),
                         ('TAGIHAN_SISA', x['sisa']), ('KAS_DITERIMA', x['kas']), ('ASET_KONTRAK', x['aset_kontrak']),
                         ('LIAB_KONTRAK', x['liab_kontrak']), ('UTANG_REFUND', x['refund']), ('PDPT_HANGUS', x['hangus']),
                         ('BIAYA_UNIT', x['biaya_unit']), ('HPP_PROPERTI', x['hpp']), ('ASET_KOMISI', x['komisi']),
                         ('CAD_NRV', x['nrv'])]:
            kr('L2.E11.' + id_, i_, t, val)
    for r in R_:
        i_ = ix(r=r)
        for id_, val in [('PCT_SELESAI', e['kt'][r]['pct']), ('BANK_RP', e['ln'][r]['bank']), ('KEMBANG_RP', e['km'][r]['kem']),
                         ('RE_RP', e['re'][r]['re_rp']), ('UTANG_KONTRAKTOR', e['kt'][r]['ukontr']),
                         ('UTANG_RETENSI', e['kt'][r]['retensi']), ('EST_BIAYA', e['bp'][r]['est']),
                         ('PROVISI_GARANSI', e['re'][r]['garansi']), ('OVH_KAPITAL', e['ovh_kap'][r])]:
            kr('L2.E11.' + id_, i_, t, val)
    kr('L2.E11.BUNGA_KAP_TOTAL', '', t, e['bkap_tot'])
    kr('L2.E11.FAKTOR_SERAP', '', t, e['fs'])
    kr('L2.E11.IDLE', '', t, e['idle'])
    kr('L2.E11.IF_KOREKSI_FISKAL', '', t, e['korfis'])
    kr('L2.E5.OKUPANSI_TOTAL', '', t, v['okup'])
    for c in C5:
        kr('L2.E5.PDPT_NETO_KANAL', ix(c=c), t, rv['neto_c'][c])
        kr('L2.E5.SELISIH_SEWA', ix(c=c), t, rv['selisih'][c])
        kr('L2.E5.SALDO_INSENTIF', ix(c=c), t, rv['ins'][c])
        kr('L2.E5.SALDO_MUKA', ix(c=c), t, rv['muka'][c])
    kr('L2.E5.IDLE', '', t, co['idle'])
    for z in TZ:
        kr('L2.E5.HPP_T', ix(t=z), t, co['hpp_z'][z])
    kr('L2.IF.PDPT_INTERNAL', '', t, e['internal'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos:
    assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a in TB_AWAL:
    assert a in akun_ok, a
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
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
            d, v = kv.split('=', 1)
            assert (d, v) in angset, (row[0], kv)
# masukan: id isian di DAFTAR-INPUT, id saldo_awal di POS-SALDO (hanya diperiksa, tidak diubah)
di = {r['id'] for r in rd(OUT + '/DAFTAR-INPUT.csv')}
assert all(k_[0] in di for k_ in ISI), [k_[0] for k_ in ISI if k_[0] not in di]
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
assert all(k_[0] in ps for k_ in SA), [k_[0] for k_ in SA if k_[0] not in ps]
# tb_awal selaras dengan saldo_awal (akun neraca pembuka)
t0 = {'KAS': s0('L1.15.KAS'), 'PIUTANG': sum(s0('L1.14.PIUTANG', c=c) for c in C), 'CKPN': -sum(s0('L1.14.CKPN_SALDO', c=c) for c in C),
      'PERS_BAHAN': sum(s0('L2.E5.SALDO_BAHAN', m=m) for m in M), 'K5_ASET_KONTRAK': sum(s0('L2.E5.ASET_KONTRAK', c=c) for c in C5),
      'UM_JUAL': -sum(s0('L2.E5.SALDO_MUKA', c=c) for c in C5), 'K5_JAMINAN': -sum(s0('L2.E5.SALDO_DEPOSIT', c=c) for c in C5),
      'K5_ASET_SEWA_GL': sum(s0('L2.E5.SALDO_SEWA_GL', c=c) for c in C5), 'K5_PROP_INV': s0('L2.E5.SALDO_PROPERTI'),
      'K15_ASET_KONTRAK': sum(s0('L2.E11.ASET_KONTRAK', r=r, y=y) for r, y in RY),
      'K15_LIAB_KONTRAK': -sum(s0('L2.E11.LIAB_KONTRAK', r=r, y=y) for r, y in RY),
      'K15_ASET_KPR_TAHAN': sum(s0('L2.E11.KPR_TAHAN_SALDO', r=r, y=y) for r, y in RY),
      'K15_UTANG_REFUND': -sum(s0('L2.E11.UTANG_REFUND', r=r, y=y) for r, y in RY),
      'K15_ASET_KOMISI': sum(s0('L2.E11.ASET_KOMISI', r=r, y=y) for r, y in RY),
      'K15_CAD_NRV': -sum(s0('L2.E11.CAD_NRV', r=r, y=y) for r, y in RY),
      'K15_PERS_BANK_TANAH': sum(s0('L2.E11.BANK_RP', r=r) for r in R_), 'K15_PERS_TANAH_KEMBANG': sum(s0('L2.E11.KEMBANG_RP', r=r) for r in R_),
      'K15_PERS_REAL_ESTAT': sum(s0('L2.E11.RE_RP', r=r) for r in R_), 'K15_UM_KONTRAKTOR': sum(s0('L2.E11.UM_KONTR', r=r) for r in R_),
      'K15_UTANG_RETENSI': -sum(s0('L2.E11.UTANG_RETENSI', r=r) for r in R_),
      'K15_UTANG_KONTRAKTOR': -sum(s0('L2.E11.UTANG_KONTRAKTOR', r=r) for r in R_),
      'K15_PROVISI_GARANSI': -sum(s0('L2.E11.PROVISI_GARANSI', r=r) for r in R_),
      'ASET_TETAP': sum(s0('L1.11.HARGA', a=a) for a in A), 'AKUM': -sum(s0('L1.11.AKUM', a=a) for a in A),
      'UTANG_BANK': -sum(s0('L1.12.PINJAMAN', f=f) for f in FAS), 'PREPAID': s0('L1.12.PREPAID_SALDO'), 'AKRUAL': -s0('L1.12.AKRUAL'),
      'PROVISI': -s0('L1.12.PROVISI'), 'UTANG_USAHA': -s0('L1.14.UTANG_BAHAN'), 'UTANG_LAIN': -s0('L1.14.UTANG_LAIN'),
      'UTANG_GAJI': -sum(s0('L1.9.UTANG_GAJI', k=k) for k in K), 'UTANG_BPJS': -sum(s0('L1.9.UTANG_BPJS', k=k) for k in K),
      'UTANG_THR': -sum(s0('L1.9.UTANG_THR', k=k) for k in K), 'LIAB_IMBALAN': -s0('L1.9.LIAB_IMBALAN'),
      'UTANG_PPN': -s0('L1.13.SALDO_PPN'), 'UTANG_PPH': -s0('L1.13.UTANG_PPH'), 'UTANG_PPH_FINAL': -s0('L1.13.SALDO_PPH_FINAL'),
      'ASET_PAJAK_TANGGUHAN': s0('L1.13.PAJAK_TANGGUHAN_SALDO'), 'MODAL': -s0('L1.13.MODAL'), 'SALDO_LABA': -s0('L1.13.SALDO_LABA')}
selaras = {a: (TB_AWAL.get(a, F(0)), v) for a, v in t0.items() if TB_AWAL.get(a, F(0)) != v}
assert not selaras, selaras
assert set(TB_AWAL) <= set(t0), set(TB_AWAL) - set(t0)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
print('kunci.csv', len(KU), f'baris ({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), 'baris |',
      len(krid), 'id rinci')
print('md5 kunci.csv', md5(OUT + '/kunci.csv'))
print('md5 kunci_rinci.csv', md5(OUT + '/kunci_rinci.csv'))
print('tb_awal jumlah', sum(TB_AWAL.values()), '| tb_awal selaras saldo_awal: ya | pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
