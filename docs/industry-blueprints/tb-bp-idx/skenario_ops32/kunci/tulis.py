# Menulis kunci.csv dan kunci_rinci.csv OPS-32 dari hitung.py (hitung tangan penyusun). masukan/ tidak disentuh.
exec(open('/home/claude/skenario_ops32/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

# ---------------------------------------------------------------- kunci.csv
KU = []
JENIS = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
cum = {}
def acc(k_, x): cum[k_] = cum.get(k_, F(0)) + F(x); return cum[k_]
GDG = {'listrik': 'GDG_LISTRIK', 'air dan utilitas': 'GDG_AIR', 'pemeliharaan alat': 'GDG_PEML_ALAT',
       'pemeliharaan bangunan': 'GDG_PEML_BANG', 'keamanan dan kebersihan': 'GDG_KEAMANAN', 'mutu dan opname': 'GDG_MUTU',
       'asuransi persediaan': 'GDG_ASURANSI'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.ASURANSI_DASAR': 'GA_ASURANSI',
       'L1.10.TI_DASAR': 'GA_TI', 'L1.10.PEML_KANTOR_DASAR': 'GA_PEML_KANTOR', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.SUMBANGAN_DASAR': 'GA_SUMBANGAN', 'L1.10.BANK_DASAR': 'GA_BANK', 'L1.10.LAIN_UMUM_DASAR': 'GA_LAIN_UMUM'}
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
        'KAS': x['kas'], 'PIUTANG_TALANGAN': 0, 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()),
        'UM_BELI': x['umpk'], 'PREPAID': x['prepaid'], 'PERS_DAGANG': x['pers_bruto'], 'PENYISIHAN_PERS': -x['pen_akhir'],
        'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'DERIVATIF': 0, 'KAS_DIBATASI_LAIN': 0,
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PEMBIAYAAN': -x['pemb'], 'UTANG_PPH_FINAL': 0,
        'PPN_MASUK': acc('ppn_m', x['ppn_m']), 'UTANG_PPN': -(x['ppn_akhir'] + cum['ppn_m']),
        'PPH25': acc('pph25', x['pph25']), 'UTANG_PPH': -(x['pph_akhir'] + cum['pph25']),
        'MODAL': -x['modal'], 'SALDO_LABA': -x['sl'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(r_['kot'] for r_ in rv_)), 'POTONGAN': acc('pot', sum(r_['pot'] for r_ in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(r_['promo'] for r_ in rv_)), 'RETUR': acc('ret', sum(r_['ret'] for r_ in rv_)),
        'PDPT_JASA': -acc('pjasa', JASA_P[t]), 'HPP_JASA': acc('hjasa', x['hpp_jasa']),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'VARIANS_GUDANG': 0,
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'BEBAN_GARANSI': acc('garansi', x['garansi']),
        'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', x['imbal']),
        'KIRIM': acc('kirim_l1', x['kirim_l1']), 'KOMISI': acc('komisi_l1', x['komisi_l1']),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'JASA_MANAJEMEN': 0,
        'PENY': acc('peny', sum(FA[t][a]['peny'] for a in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', x['pbunga']), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', x['lain_in']), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'PPH_FINAL': 0, 'SELISIH_KURS': 0, 'DERIVATIF_LR': 0}
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    assert akun['UTANG_PPN'] == -(O['ppn'] + sum(R[tt]['ppn_k'] - R[tt]['setor'] for tt in T[:i + 1]))
    assert akun['UTANG_PPH'] == -(O['pph'] + sum(R[tt]['pph'] - R[tt]['pph29'] for tt in T[:i + 1]))
    for k_, val in pos.items(): KU.append([k_, t, rnd(val)])
    for k_, val in akun.items(): KU.append(['AKUN:' + k_, t, rnd(val)])
    # uji silang: neraca saldo akhir (semua akun kecuali IDLE dan SALDO_LABA + saldo laba awal - dividen) berjumlah nol
    tb = (sum(F(val) for k_, val in akun.items() if k_ not in ('IDLE', 'SALDO_LABA')) - O['sl']
          + sum(R[tt]['div'] for tt in T[:i + 1]))
    assert tb == 0, (t, float(tb))
    # kontrol O.2: (1) akun neraca termasuk SALDO_LABA berjumlah nol; (2) akun laba rugi = -laba bersih kumulatif + IDLE
    ner = sum(F(v_) for k_, v_ in akun.items() if JENIS[k_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(F(v_) for k_, v_ in akun.items() if JENIS[k_] in ('beban', 'pendapatan'))
    assert all(JENIS[k_] != 'memo' for k_ in akun)
    assert ner == 0, (t, float(ner))
    assert lr == -sum(R[tt]['lb'] for tt in T[:i + 1]) + akun['IDLE'], (t, float(lr))
    print(t, 'kontrol TB: neraca', float(ner), '| laba rugi', rnd(lr), '= -laba kumulatif', rnd(-sum(R[tt]['lb'] for tt in T[:i + 1])), '+ IDLE', rnd(akun['IDLE']))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, val): KR.append([id_, idx, t, f"{float(F(val)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C:
            r_ = x['rev'][(p, c)]; i_ = ix(p=p, c=c)
            kr('L2.E1.VOL_JUAL_BP', i_, t, r_['v']); kr('L2.E1.PDPT_KOTOR', i_, t, r_['kot'])
            kr('L2.E1.DISKON', i_, t, r_['pot']); kr('L2.E1.PROMO', i_, t, r_['promo']); kr('L2.E1.RETUR', i_, t, r_['ret'])
            kr('L2.E1.PDPT_NETO', i_, t, r_['neto']); kr('L3.OPS32.UNIT_PESAN_MODEL', i_, t, r_['minta'])
    for z in V:
        kr('L2.E1.PDPT_JASA', ix(v=z), t, JS[t][z]['pdpt']); kr('L2.E1.HPP_JASA', ix(v=z), t, JS[t][z]['hpp'])
        kr('L3.OPS32.VOL_PAKET', ix(v=z), t, JS[t][z]['vol'])
    kr('L3.OPS32.HC_TEKNISI', '', t, HC_TEK[t])
    for p in P:
        kr('L2.E1.BEBAN_GARANSI', ix(p=p), t, GAR[t][p]['rp']); kr('L3.OPS32.GARANSI_DARI_SERVIS', ix(p=p), t, GAR[t][p]['pct'])
    for c in C:
        kr('L2.E1.BIAYA_SALURAN', ix(c=c), t, SHIP[t][c]['saluran']); kr('L2.E1.TRIP', ix(c=c), t, SHIP[t][c]['trip'])
        kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, SHIP[t][c]['kirim']); kr('L3.OPS32.SUBSIDI_CICILAN', ix(c=c), t, SHIP[t][c]['khusus'])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S: kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    kr('L2.E1.UTIL_RUANG', '', t, cap['util_ruang'])
    for p in P:
        w_ = INV[t][p]
        kr('L2.E1.STOK_TARGET', ix(p=p), t, w_['target']); kr('L2.E1.BELI_UNIT', ix(p=p), t, w_['beli'])
        kr('L2.E1.STOK_UNIT', ix(p=p), t, w_['akhir']); kr('L2.E1.HARGA_BELI', ix(p=p), t, w_['hp'])
        kr('L2.E1.RABAT_BELI_RP', ix(p=p), t, w_['rabat']); kr('L2.E1.PP_RP', ix(p=p), t, w_['komp'])
        kr('L2.E1.HPP_UNIT', ix(p=p), t, w_['avg']); kr('L2.E1.HPP_BARANG', ix(p=p), t, w_['hpp'])
        kr('L2.E1.SALDO_DAGANG', ix(p=p), t, w_['ev']); kr('L2.E1.PENYISIHAN_SALDO', ix(p=p), t, w_['pen'])
        kr('L2.E1.INSENTIF_RP', ix(p=p), t, w_['insentif']); kr('L3.OPS32.NRV_MODEL_LAMA', ix(p=p), t, w_['nrv'])
        kr('L2.E1.BIAYA_LAYAN', ix(p=p), t, CO[t][p]['layan'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
        kr('L3.OPS32.RABAT_PCT', ix(r=r), t, RAB_PCT[r])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
for (id_, idx, per) in ISI: assert id_ in di, id_
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for (id_, idx) in SA: assert id_ in ps, id_
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
assert len(KU) == len({(r[0], r[1]) for r in KU})
prr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(r['dimensi'], r['anggota']) for r in ANG}
for id_, idx, t, val in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    for kv in filter(None, idx.split('|')):
        d, m = kv.split('=', 1); assert (d, m) in angset, (id_, kv)
assert len(KR) == len({(r[0], r[1], r[2]) for r in KR})
bad = [(t, n, float(val)) for t, n, val in periksa() if val != 0]
assert not bad, bad
print('kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
