# Menulis kunci.csv dan kunci_rinci.csv OPS-29 dari hitung.py (hitung tangan penyusun kunci). Masukan TIDAK ditulis ulang.
exec(open('/home/claude/skenario_ops29/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, val): cum[k_] = cum.get(k_, F(0)) + F(val); return cum[k_]
GDG = {'listrik': 'GDG_LISTRIK', 'air dan utilitas': 'GDG_AIR', 'pemeliharaan alat': 'GDG_PEML_ALAT',
       'pemeliharaan bangunan': 'GDG_PEML_BANG', 'keamanan dan kebersihan': 'GDG_KEAMANAN', 'mutu dan opname': 'GDG_MUTU',
       'asuransi persediaan': 'GDG_ASURANSI'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
NOL_LR = ['KIRIM', 'KOMISI', 'JUAL_KHUSUS', 'BEBAN_GARANSI', 'VARIANS_GUDANG', 'PDPT_JASA', 'HPP_JASA', 'JASA_MANAJEMEN',
          'PPH_FINAL', 'SELISIH_KURS', 'DERIVATIF_LR']
NOL_NERACA = ['PIUTANG_TALANGAN', 'UTANG_PPH_FINAL', 'DERIVATIF', 'KAS_DIBATASI_LAIN']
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
        'PPN_MASUK': acc('ppn_m', x['ppn_m']), 'PPH25': acc('pph25', x['pph25']), 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(q['kot'] for q in rv_)), 'POTONGAN': acc('pot', sum(q['pot'] for q in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(q['promo'] for q in rv_)), 'RETUR': acc('ret', sum(q['ret'] for q in rv_)),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pdpt_bunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort'])}
    # K-82/K-84 lewat O.2: UTANG_PPN = -(saldo PPN bertanda + saldo PPN_MASUK); UTANG_PPH = -(utang PPh bertanda + saldo PPH25)
    akun['UTANG_PPN'] = -(x['ppn_akhir'] + akun['PPN_MASUK'])
    akun['UTANG_PPH'] = -(x['pph_akhir'] + akun['PPH25'])
    for g, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g] + c_['gerak'].get(g, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    for ak in NOL_LR + NOL_NERACA: akun[ak] = F(0)
    # saldo laba di TB = saldo pembuka - dividen (laba berjalan masih di akun laba rugi)
    # (tidak ditulis sebagai baris AKUN, seperti kunci OPS-31: isi akun SALDO_LABA di tb mesin tidak dirumuskan O.2)
    sl_tb = -(O['sl'] - sum(R[tt]['divd'] for tt in T[:i + 1]))
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
    # uji silang: neraca saldo akhir berjumlah nol (IDLE dikeluarkan: reklasifikasi dari biaya yang sudah ada di akun menurut sifat)
    tb = sum(F(val) for k_, val in akun.items() if k_ != 'IDLE') + sl_tb
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, val): KR.append([id_, idx, t, f"{float(F(val)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C:
            q = x['rev'][(p, c)]; pc = ix(p=p, c=c)
            kr('L2.E1.VOL_JUAL_BP', pc, t, q['v']); kr('L2.E1.PDPT_KOTOR', pc, t, q['kot'])
            kr('L2.E1.DISKON', pc, t, q['pot']); kr('L2.E1.RETUR', pc, t, q['ret'])
            kr('L2.E1.PDPT_NETO', pc, t, q['neto'])
            kr('L3.OPS29.PEMENUHAN_GABUNG', pc, t, q['pem']); kr('L3.OPS29.RETUR_TOTAL', pc, t, q['rpct'])
    for c in C:
        s2 = SHIP[t][c]
        kr('L2.E1.BIAYA_SALURAN', ix(c=c), t, s2['saluran']); kr('L2.E1.TRIP', ix(c=c), t, s2['trip'])
        kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, s2['kirim']); kr('L3.OPS29.KIRIM_PER_UNIT', ix(c=c), t, s2['per_unit'])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S:
        kr('L2.E1.JAM_ORANG', ix(s=s), t, cap['jo_s'][s]); kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    kr('L2.E1.UTIL_RUANG', '', t, cap['util_ruang'])
    for p in P:
        q = INV[t][p]; ip = ix(p=p)
        kr('L2.E1.STOK_TARGET', ip, t, q['target']); kr('L2.E1.BELI_UNIT', ip, t, q['beli'])
        kr('L2.E1.STOK_UNIT', ip, t, q['akhir']); kr('L2.E1.BELI_RP', ip, t, q['beli_rp'])
        kr('L2.E1.RABAT_BELI_RP', ip, t, q['rabat']); kr('L2.E1.KLAIM_TERIMA_RP', ip, t, q['klaim_rp'])
        kr('L2.E1.PP_RP', ip, t, q['komp'])
        kr('L2.E1.HPP_UNIT', ip, t, q['avg']); kr('L2.E1.HPP_BARANG', ip, t, q['hpp'])
        kr('L2.E1.SALDO_DAGANG', ip, t, q['ev']); kr('L2.E1.PENYISIHAN_SALDO', ip, t, q['pen'])
        kr('L2.E1.INSENTIF_RP', ip, t, q['insentif']); kr('L2.E1.KLAIM_BARANG', ip, t, q['klaim_rusak'])
        kr('L3.OPS29.HARGA_FAKTUR_NETO', ip, t, q['hf_neto'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    for p in P:
        c2 = CO[t][p]
        kr('L2.E1.OVH_GERAK', ix(p=p), t, c2['ovh_gerak']); kr('L2.E1.OVH_PRODUK', ix(p=p), t, c2['ovh'])
        kr('L2.E1.UPAH_PRODUK', ix(p=p), t, c2['upah'])
    kr('L3.OPS29.JAM_AWAK_UNIT', '', t, AWAK[t])
    kr('L3.OPS29.HPP_PER_UNIT', '', t, dv(sum(INV[t][p]['hpp'] for p in P), sum(JUAL[t].values())))
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rdo = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
pl = [r['id'] for r in rdo('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rdo('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
assert len({(r[0], r[1]) for r in KU}) == len(KU)
prr = {r['id']: r for r in rdo('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, val in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(a['dimensi'], a['anggota']) for a in ANG}
for row in KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, val = kv.split('=', 1); assert (d, val) in angset, (row[0], kv)
# isian dan saldo_awal milik masukan: hanya diperiksa
di = {r['id'] for r in rdo('DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rdo('POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
# tb_awal selaras dengan akun pembuka hasil hitung
for ak, val in TB0.items(): assert ak in akun_ok, ak
bad = [(t, n, float(z)) for t, n, z in periksa() if z != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
