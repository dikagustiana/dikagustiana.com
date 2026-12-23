# Menulis kunci.csv dan kunci_rinci.csv OPS-70 dari hitung.py.
exec(open('/home/claude/skenario_ops70/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
import hashlib
def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)
KU, cum = [], {}
def acc(k, v): cum[k] = cum.get(k, F(0)) + F(v); return cum[k]
NOLAK = 'KIRIM JASA_MANAJEMEN VARIANS_GUDANG SELISIH_KURS DERIVATIF DERIVATIF_LR PPH_FINAL UTANG_PPH_FINAL KAS_DIBATASI_LAIN PIUTANG_TALANGAN UM_JUAL K16_PDPT_INSENTIF K16_HPP_SELISIH K16_HPP_BLOK K16_HPP_HANGUS K16_PERS_BLOK K16_DEPOSIT_PEMASOK K16_DANA_JAMAAH K16_UM_PEMANDU GA_IZIN GA_PEML_KANTOR GA_REPRESENTASI GA_SUMBANGAN GA_LAIN_UMUM'.split()
JENIS = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
UJI = []
for t in T:
    x = R[t]; X = E2[t]; o1, o2 = O1[t], O2[t]
    pos = {'PPH_YTD': 'ytd', 'PPH': 'pph', 'PAJAK_TANGGUHAN': 'b_pt', 'UTANG_PPH': 'pph_s', 'PPN_KELUARAN': 'ppn_k', 'DASAR_BELI_LAIN': 'dlain', 'PPN_MASUKAN': 'ppn_m', 'SETOR_PPN': 'setor', 'SALDO_PPN': 'ppn',
           'OCI_UKUR_ULANG': 'ocib', 'OCI': 'ocib', 'AKUM_OCI': 'oci', 'MODAL': 'modal', 'SALDO_LABA': 'sl'}
    pos = {'L1.13.' + k: x[v] for k, v in pos.items()}; pos.update({'L1.13.' + k: F(0) for k in ('PPH_FINAL', 'SALDO_PPH_FINAL', 'OCI_LINDUNG')})
    p15 = {'PENDAPATAN': 'pend', 'HPP': 'hpp', 'BEBAN_JUAL': 'bj', 'BEBAN_UMUM': 'bu', 'LAIN': 'lain', 'EBIT': 'ebit', 'PENY_TOTAL': 'peny_tot', 'EBITDA': 'ebitda', 'KEUANGAN': 'keu', 'LSP': 'lsp', 'LABA_BERSIH': 'lb',
           'KAS': 'kas', 'MK_ASET': 'mka', 'MK_LIAB': 'mkl', 'TOTAL_ASET': 'aset', 'TOTAL_LIAB': 'liab', 'EKUITAS': 'ek', 'AK_OPERASI': 'op', 'AK_INVESTASI': 'inv', 'AK_PENDANAAN_DASAR': 'fin0', 'AK_PENDANAAN': 'fin', 'ARUS_KAS_BERSIH': 'bersih'}
    pos.update({'L1.15.' + k: x[v] for k, v in p15.items()}); pos['L1.15.LABA_KOTOR'] = x['pend'] - x['hpp']; pos['L1.15.LABA_KOMPREHENSIF'] = x['lb'] + x['ocib']
    ak = {'KAS': x['kas'], 'PIUTANG': jml(x['piut']), 'CKPN': -jml(x['ckpn']), 'UM_BELI': x['umpk'], 'PREPAID': x['prepaid'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_k'], 'ADP': x['adp'], 'ROU': x['rou'],
          'ASET_PAJAK_TANGGUHAN': x['pt'], 'PERS_DAGANG': x['pers'], 'PENYISIHAN_PERS': -x['pen'], 'PIUTANG_PRINSIPAL': x['piut_pr'], 'UM_PRINSIPAL': x['um_pr'], 'UTANG_PEMBIAYAAN': -x['pemb'],
          'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'], 'UTANG_THR': -x['u_thr'], 'UTANG_GAJI': -x['u_gaji'], 'UTANG_BPJS': -x['u_bpjs'], 'UTANG_BONUS': -x['u_bonus'], 'LIAB_IMBALAN': -x['imb'],
          'UTANG_BANK': -(x['ki'] + x['rk']), 'LIAB_SEWA': -x['ls'], 'PROVISI': -x['prov'], 'MODAL': -x['modal'], 'AKUM_OCI': -x['oci'], 'SALDO_LABA': -x['sl'], 'K16_PIUT_REFUND': x['prr'], 'K16_KAS_TITIPAN': x['kd']}
    ak.update({'K16_' + n: -v for n, v in x['L12'].items()})
    ak['PPN_MASUK'] = acc('PPN_MASUK', x['ppn_m']); ak['UTANG_PPN'] = -(x['ppn'] + ak['PPN_MASUK']); ak['PPH25'] = acc('PPH25', x['pph25']); ak['UTANG_PPH'] = -(x['pph_s'] + ak['PPH25'])
    s = lambda n: sum(v[n] for v in REV[t].values()); sh = lambda n: sum(SHIP[t][c][n] for c in C1); sd = lambda n: sum(SD[t][k][n] for k in K); e = lambda n: e12s(X, n)
    lr = {'PENJ_DAGANG': -s('kot'), 'POTONGAN': s('pot'), 'PROMO_RAFAKSI': s('promo'), 'RETUR': s('ret'), 'PDPT_JASA': -JS[t]['pend'], 'HPP_JASA': JS[t]['hpp'], 'HPP': x['hpp_b'], 'RUSAK_RETUR': x['rusak'], 'SUSUT_SELISIH': x['susut'], 'AFKIR': x['hapus'],
          'BEBAN_NRV': x['b_nrv'], 'PENGURANG_PRINSIPAL': -x['insentif'] - x['klaim_rusak'], 'BEBAN_KLAIM_TOLAK': x['tolak'], 'BIAYA_SALURAN': x['saluran'], 'BEBAN_GARANSI': x['garansi'],
          'KIRIM_BBM': sh('bbm'), 'KIRIM_PERAWATAN': sh('rawat'), 'KIRIM_TOL': sh('tol'), 'KIRIM_JASA': sh('jasa'), 'BEBAN_BUNGA_STOK': FIN[t]['bunga'],
          'K16_PDPT_KOMISI': -e('komisi'), 'K16_PDPT_LAYANAN': -e('layanan'), 'K16_PDPT_PAKET': -e('paket'), 'K16_PDPT_POIN': -e('poin_h'), 'K16_POT_KOMISI_BATAL': e('kbatal'), 'K16_POT_REFUND_PRINS': e('ref_p'), 'K16_POT_PROMO': e('kurang'),
          'K16_BEBAN_PROMO': e('bpromo'), 'K16_HPP_TUR': e('tur'), 'K16_HPP_PIHAK3': e('pihak3'), 'K16_HPP_PAYMENT': e('bayar'), 'K16_HPP_KOMP': e('komp'), 'K16_HPP_FRAUD': e('fraud'),
          'IDLE': o1['idle'] + o2['idle'], 'JUAL_KHUSUS': x['kh1'] + x['kh2'], 'UPAH_HARIAN': sd('harian'), 'GAJI_POKOK': sd('gaji'), 'THR': sd('thr'), 'BONUS': sd('bonus'), 'IMBALAN': x['imbal'],
          'CKPN_BEBAN': x['bck'], 'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['b_ki'] + x['b_rk'], 'BUNGA_SEWA': LS[t]['bunga'],
          'PDPT_BUNGA': -x['pbunga'], 'LAIN_LAIN': -x['ll'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['prov_b'], 'PAJAK_KINI': x['pph'], 'PAJAK_TANGGUHAN': x['b_pt']}
    lr.update({'BPJS_' + n: sd(n) for n in ('KES', 'JHT', 'JKK', 'JKM', 'JP')})
    lr.update({'GA_' + n: x['ga'][n] for n in GA_ID if 'GA_' + n not in NOLAK})
    for n, g in zip(('LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEAMANAN', 'MUTU', 'ASURANSI'), G1[3:]): lr['GDG_' + n] = o1['pool'][g] + o1['gerak'].get(g, 0)
    for n, g in zip(('SISTEM', 'PUSAT_LAYANAN', 'GATEWAY', 'PLATFORM', 'JAMINAN', 'RUANG'), G2[3:]): lr['K16_OVH_' + n] = o2['pool'][g] + o2['gerak'].get(g, 0)
    for k in lr: assert JENIS[k] in ('beban', 'pendapatan'), k
    for k in ak: assert JENIS[k] in ('aset', 'liabilitas', 'ekuitas'), k
    UJI.append((t, 'jumlah akun neraca TB', jml(ak)))
    lrc = {k: acc(k, v) for k, v in lr.items()}
    UJI.append((t, 'akun laba rugi TB (tanpa IDLE) + laba bersih kumulatif', jml(lrc) - lrc['IDLE'] + acc('lb', x['lb'])))
    semua = {**ak, **lrc}; assert not set(semua) & set(NOLAK)
    for n in NOLAK: semua[n] = F(0)
    KU += [[k, t, rnd(v)] for k, v in pos.items()] + [['AKUN:' + k, t, rnd(v)] for k, v in semua.items()]
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
KR = []
def kr(id_, idx, t, v):
    v = F(v); s = '-' if v < 0 else ''; n = rnd(abs(v) * 10 ** 6); KR.append([id_, idx, t, f"{s}{n // 10**6}.{n % 10**6:06d}"])
for t in T:
    for p in P:
        for c in C1:
            for id_, n in (('VOL_JUAL_BP', 'v'), ('PDPT_KOTOR', 'kot'), ('RETUR', 'ret'), ('PDPT_NETO', 'neto')): kr('L2.E1.' + id_, ix(p=p, c=c), t, REV[t][(p, c)][n])
    for c in C1: kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, SHIP[t][c]['kirim'])
    for p in P:
        for id_, n in (('BELI_UNIT', 'beli'), ('BELI_RP', 'beli_rp'), ('HPP_UNIT', 'avg'), ('HPP_BARANG', 'hpp'), ('SALDO_DAGANG', 'ev'), ('PENYISIHAN_SALDO', 'pen')): kr('L2.E1.' + id_, ix(p=p), t, INV[t][p][n])
        kr('L2.E1.OVH_PRODUK', ix(p=p), t, O1[t]['ovh'][p]); kr('L2.E1.BIAYA_LAYAN', ix(p=p), t, O1[t]['layan'][p])
    for r in RR: kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
    for s_ in S: kr('L2.E1.JAM_ORANG', ix(s=s_), t, CAP[t]['jo_s'][s_]); kr('L2.E1.UTILISASI', ix(s=s_), t, CAP[t]['util'][s_])
    kr('L2.E1.UPAH_VARIABEL', '', t, UH[t]['e1']); kr('L2.E1.FAKTOR_SERAP', '', t, CAP[t]['fs']); kr('L2.E1.IDLE', '', t, O1[t]['idle'])
    for c in C2:
        for id_, n in (('GTV', 'ntb'), ('KOMISI_BATAL', 'kbatal'), ('PENGURANG_PROMO', 'kurang'), ('BEBAN_PROMO', 'bpromo'), ('PDPT_NETO', 'neto'), ('TAGIH_KREDIT', 'tk'), ('IF_DASAR_PPN', 'dppn'), ('BIAYA_TUR', 'tur')): kr('L2.E12.' + id_, ix(c=c), t, E2[t][c][n])
        for n in ('LIAB_POIN', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'KAS_DIBATASI_E', 'UM_PELANGGAN', 'UTANG_BIAYA'): kr('L2.E12.' + n, ix(c=c), t, E2[t][c][n])
        kr('L2.E12.OVH_KANAL', ix(c=c), t, O2[t]['ovh'][c]); kr('L2.E12.BIAYA_LANGSUNG', ix(c=c), t, O2[t]['bl'][c])
    kr('L2.E12.UPAH_VARIABEL', '', t, UH[t]['e12']); kr('L2.E12.FAKTOR_SERAP', '', t, O2[t]['fs']); kr('L2.E12.IDLE', '', t, O2[t]['idle']); kr('L2.IF.PDPT_INTERNAL', '', t, R[t]['int'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
# pemeriksaan
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; kp = {r[0] for r in KU}
assert {k for k in kp if not k.startswith('AKUN:')} == set(pl), set(pl) ^ {k for k in kp if not k.startswith('AKUN:')}
assert all(k[5:] in JENIS for k in kp if k.startswith('AKUN:')); lewat = sorted(set(JENIS) - {k[5:] for k in kp if k.startswith('AKUN:')})
assert len({(a, b) for a, b, _ in KU}) == len(KU) and len({(a, b, c) for a, b, c, _ in KR}) == len(KR)
pr = {r['id']: r for r in rd(OUT + '/POS-RINCI.csv')}; assert {r[0] for r in KR} == set(pr), set(pr) ^ {r[0] for r in KR}
for id_, idx, t, v in KR:
    d = [q for q in pr[id_]['dimensi'].split(',') if q != '-']; assert [q.split('=')[0] for q in idx.split('|') if q] == d, (id_, idx)
bad = [(t, n, float(v)) for t, n, v in periksa() + UJI if v]; assert not bad, bad
# TB pembuka selaras saldo awal
MAPS = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': '-CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG', 'L2.E1.PENYISIHAN_SALDO': '-PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL',
        'L2.E1.SALDO_PEMBIAYAAN': '-UTANG_PEMBIAYAAN', 'L2.E12.PIUT_REFUND': 'K16_PIUT_REFUND', 'L2.E12.KAS_DIBATASI_E': 'K16_KAS_TITIPAN', **{'L2.E12.' + n: '-K16_' + n for n in LIAB12}, 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': '-AKUM',
        'L1.12.PINJAMAN': '-UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': '-AKRUAL', 'L1.12.PROVISI': '-PROVISI', 'L1.14.UTANG_BAHAN': '-UTANG_USAHA', 'L1.14.UTANG_LAIN': '-UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI',
        **{'L1.9.UTANG_' + n: '-UTANG_' + n for n in ('GAJI', 'BPJS', 'THR', 'BONUS')}, 'L1.9.LIAB_IMBALAN': '-LIAB_IMBALAN', 'L1.13.SALDO_PPN': '-UTANG_PPN', 'L1.13.UTANG_PPH': '-UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': '-MODAL', 'L1.13.SALDO_LABA': '-SALDO_LABA'}
tb_ = {}
for (i_, _), v in SA.items():
    if v and i_ != 'L2.E1.STOK_UNIT': m_ = MAPS[i_]; tb_[m_.lstrip('-')] = tb_.get(m_.lstrip('-'), F(0)) + (-v if m_[0] == '-' else v)
assert tb_ == {k: v for k, v in TB0.items() if v}, {k: (tb_.get(k), TB0.get(k)) for k in set(tb_) | set(TB0) if tb_.get(k) != TB0.get(k)}
if __name__ == '__main__':
    print(len(periksa()), 'identitas +', len(UJI), 'uji TB: semua tepat nol; akun dilewati:', lewat)
    for f in ('kunci.csv', 'kunci_rinci.csv'):
        b = open(OUT + '/' + f, 'rb').read(); print(f, b.count(b'\n') - 1, 'baris data', hashlib.md5(b).hexdigest())
