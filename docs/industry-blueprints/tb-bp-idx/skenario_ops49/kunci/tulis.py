# Menulis kunci.csv dan kunci_rinci.csv OPS-49 dari hitung.py, lalu memeriksa berkasnya.
import csv, hashlib, sys
sys.path.insert(0, '/home/claude/skenario_ops49/kunci')
from hitung import *

def des(x, d=6):
    n = rnd(F(x) * 10 ** d); s = '-' if n < 0 else ''; n = abs(n)
    return f'{s}{n // 10 ** d}.{n % 10 ** d:0{d}d}'
def ix(**k): return '|'.join(f'{a}={b}' for a, b in k.items())
def tulis_csv(p, kepala, baris):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kepala); w.writerows(baris)

NOL_AKUN = ('K5_UTANG_PUNGUT K5_INSENTIF_TANGGUH K5_ASET_SEWA_GL K5_PROP_INV K8_PDPT_ULANG K8_DINAS K8_UM_DINAS K18_ASET_PENGEMBANGAN '
            'K18_BEBAN_AMORT_PENGEMBANGAN PPN_MASUK UTANG_PPN KIRIM VARIANS UM_BELI PIUTANG_TALANGAN KAS_DIBATASI_LAIN DERIVATIF DERIVATIF_LR '
            'SELISIH_KURS PPH_FINAL UTANG_PPH_FINAL KAPITALISASI_BIAYA '
            'ELIMINASI MAP').split()   # dua terakhir: tidak muncul di TB paket (O.2), ditulis nol sejak revisi 10
LEWAT_AKUN = {'KAPITALISASI_BUNGA'}   # revisi 11: akun baru bernilai nol (K-17), tidak ditulis
AKUN_TB = rd(OUT + '/AKUN-TB.csv'); JENIS = {r['kunci']: r['jenis'] for r in AKUN_TB}
NOL_AKUN += [a for a in JENIS if a.startswith('K17_')]

def arus(t):   # akun laba rugi: arus bulan itu, debit positif (O.2)
    x, v, w, co = R[t], V[t], W[t], CO[t]
    r5, r8 = v['rev'].values(), w['rev'].values()
    p5 = {n: co['e5']['pool'][n] + co['e5']['gerak'].get(n, 0) for n in G5}; p8 = {n: co['e8']['pool'][n] + co['e8']['gerak'].get(n, 0) for n in G8}
    ir = lambda n: sum(SD[t][k]['ir'][n] for k in K)
    d = {'PENJUALAN': -sum(z['kot'] for z in r5), 'K5_PDPT_LAYANAN': -SV(v['lay']), 'K8_PDPT_JASA': -sum(z['kot'] for z in r8),
         'POTONGAN': sum(z['pot'] for z in r5) + sum(z['pot'] for z in r8), 'KLAIM': sum(z['kl'] for z in r5), 'K8_POT_SLA': sum(z['kl'] for z in r8),
         'ENERGI': co['energi'], 'K5_OPS_LISTRIK': p5[G5[3]], 'K5_OPS_AIR': p5[G5[4]], 'K5_OPS_PEML_ALAT': p5[G5[5]], 'K5_OPS_PEML_BANG': p5[G5[6]],
         'K5_OPS_KEBERSIHAN': p5[G5[7]], 'K5_OPS_MUTU': p5[G5[8]], 'K5_OPS_ASURANSI': p5[G5[9]],
         'HPP': SV(co['bh_t']) + SV(co['bh_q']),   # revisi 11, O.2: hanya pemakaian bahan bangsal (K-24, K-27)
         'K8_HPP': SV(co['bh_p']), 'K8_SUBKON': SV(w['jm']), 'K8_LAIN': SV(w['lain']), 'K8_OVH_PEML_ALAT': p8[G8[3]], 'K8_OVH_KENDARAAN': p8[G8[4]], 'K8_OVH_LISENSI': p8[G8[5]],
         'K8_OVH_UTIL_OPS': p8[G8[6]], 'K8_OVH_ASURANSI_OPS': p8[G8[7]], 'K8_OVH_PELATIHAN': p8[G8[8]], 'K8_OVH_PEML_FASILITAS': p8[G8[9]],
         'IDLE': co['e5']['idle'] + co['e8']['idle'], 'K8_BENCH': co['bench'], 'JUAL_KHUSUS': x['khusus'], 'UPAH_HARIAN': v['uv5'] + w['uv8'],
         'GAJI_POKOK': sum(SD[t][k]['gaji'] for k in K), 'THR': sum(SD[t][k]['thr'] for k in K), 'BONUS': sum(SD[t][k]['bon'] for k in K),
         'BPJS_KES': ir('KES'), 'BPJS_JHT': ir('JHT'), 'BPJS_JKK': ir('JKK'), 'BPJS_JKM': ir('JKM'), 'BPJS_JP': ir('JP'), 'IMBALAN': x['imbal'],
         'KOMISI': x['komisi'], 'PROMOSI': x['promosi'], 'LISTING': x['listing'], 'CKPN_BEBAN': x['bck'], 'JASA_MANAJEMEN': x['alok_e'],
         'AMORT_PREPAID': PP[t]['amort'], 'PENY': x['peny_at'], 'PENY_ROU': LS[t]['peny'], 'BUNGA_BANK': x['bki'] + x['brk'], 'BUNGA_SEWA': LS[t]['bunga'],
         'PDPT_BUNGA': -x['pbunga'], 'LAIN_LAIN': -x['ll'], 'LABA_JUAL_ASET': -x['laba_lepas'], 'PROVISI_BEBAN': x['pvb'], 'PAJAK_KINI': x['pph'],
         'PAJAK_TANGGUHAN': x['tangguh']}
    d.update({'GA_' + n: x['ga'][n] for n in GA})
    return d
def neraca(t):
    x = R[t]; p25 = sum(R[z]['p25'] for z in T if z <= t)
    return {'KAS': x['kas'], 'PIUTANG': SV(x['piut']), 'CKPN': -SV(x['ckpn']), 'PREPAID': PP[t]['akhir'], 'PPH25': p25, 'ASET_TETAP': x['fh'],
            'AKUM': -x['fk'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['dta'], 'PERS_BAHAN': x['ps5'], 'K8_PERS_HABIS': x['ps8'],
            'K5_ASET_KONTRAK': SV(x['ak5']), 'K8_ASET_KONTRAK': SV(x['ak8']), 'UM_JUAL': -SV(x['muka']), 'K5_JAMINAN': -SV(x['dep']),
            'K8_LIAB_MUKA': -SV(x['lk8']), 'UTANG_GAJI': -SV(x['ug']), 'UTANG_BPJS': -SV(x['ubp']),
            'UTANG_THR': -x['thr'], 'UTANG_BONUS': -x['bon'], 'LIAB_IMBALAN': -x['imb'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
            'AKRUAL': -x['akr'], 'PROVISI': -x['prov'], 'UTANG_PPH': -(x['upph'] + p25), 'UTANG_BANK': -(x['ki'] + x['rk']),
            'LIAB_SEWA': -x['lsewa'], 'MODAL': -st['modal'], 'AKUM_OCI': -x['aoci'], 'SALDO_LABA': -x['sl']}
KUM = {}; AK = {}; jl = {}
for t in T:
    for a_, z in arus(t).items(): KUM[a_] = KUM.get(a_, F(0)) + z
    AK[t] = {**neraca(t), **KUM, **{a_: F(0) for a_ in NOL_AKUN}}
    # kontrol TB (O.2)
    ner = sum(z for a_, z in AK[t].items() if JENIS[a_] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(z for a_, z in AK[t].items() if JENIS[a_] in ('beban', 'pendapatan') and a_ not in ('IDLE', 'K8_BENCH'))
    # pemeriksaan silang HPP: saldo pembuka + pembelian sejak Januari - saldo akhir
    assert AK[t]['HPP'] == TB0['PERS_BAHAN'] + sum(B5[z][m]['beli_rp'] for z in T if z <= t for m in M5) - AK[t]['PERS_BAHAN'], t
    lbk = sum(R[z]['lb'] for z in T if z <= t)
    assert ner == 0 and lr == -lbk, (t, float(ner), float(lr + lbk))

def pos(t):
    x = R[t]
    return {'L1.13.PPH_YTD': x['pph_y'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['tangguh'], 'L1.13.UTANG_PPH': x['upph'], 'L1.13.PPH_FINAL': 0,
            'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar'], 'L1.13.PPN_MASUKAN': x['ppn_m'],
            'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn'], 'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
            'L1.13.AKUM_OCI': x['aoci'], 'L1.13.MODAL': st['modal'], 'L1.13.SALDO_LABA': x['sl'], 'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'],
            'L1.15.LABA_KOTOR': x['pend'] - x['hpp'], 'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'],
            'L1.15.EBIT': x['ebit'], 'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
            'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
            'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'], 'L1.15.AK_OPERASI': x['op'],
            'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'], 'L1.15.AK_PENDANAAN': x['fin'],
            'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
def rinci(t):
    v, w, co, x = V[t], W[t], CO[t], R[t]; tc = [(k, c) for k in TP for c in C]; pc = [(p, c) for p in LN for c in C]
    E5, E8, L3 = 'L2.E5.', 'L2.E8.', 'L3.OPS49.'
    o = {}
    def s(id_, z): o[id_] = [('', z)]
    def d1(id_, h, daftar, f): o[id_] = [(f'{h}={z}', f(z)) for z in daftar]
    def d2(id_, h, i, psg, f): o[id_] = [(f'{h}={a}|{i}={b}', f(a, b)) for a, b in psg]
    d2(E5 + 'TERJUAL', 't', 'c', tc, lambda a, b: v['jual'][a, b]); d2(E5 + 'PDPT_KOTOR', 't', 'c', tc, lambda a, b: v['rev'][a, b]['kot'])
    d2(E5 + 'KLAIM', 't', 'c', tc, lambda a, b: v['rev'][a, b]['kl']); d2(E5 + 'PDPT_LAYANAN', 'q', 'c', [(q, c) for q in Q for c in C], lambda a, b: v['lay'][a, b])
    d1(E5 + 'PDPT_NETO_KANAL', 'c', C, lambda c: v['neto5'][c]); d1(E5 + 'SALDO_MUKA', 'c', C, lambda c: x['muka'][c]); d1(E5 + 'ASET_KONTRAK', 'c', C, lambda c: x['ak5'][c])
    d1(E5 + 'BELI_UNIT', 'm', M5, lambda m: B5[t][m]['beli']); d1(E5 + 'HARGA_RATA', 'm', M5, lambda m: B5[t][m]['avg'])
    d1(E5 + 'ENERGI_T', 't', TP, lambda k: co['en_t'][k]); s(E5 + 'UPAH_VARIABEL', v['uv5']); d1(E5 + 'UPAH_T', 't', TP, lambda k: co['upah_t'][k])
    s(E5 + 'OKUPANSI_TOTAL', v['okup']); s(E5 + 'IDLE', co['e5']['idle']); d1(E5 + 'OVH_T', 't', TP, lambda k: co['e5']['ovh'][k])
    d1(E5 + 'HPP_T', 't', TP, lambda k: co['hpp_t'][k]); d1(E5 + 'HPP_Q', 'q', Q, lambda q: co['hpp_q'][q])
    d2(L3 + 'GAP_TARIF', 't', 'c', tc, lambda a, b: v['rev'][a, b]['gap']); d1(L3 + 'JASA_VISITE', 'q', Q, lambda q: v['jasa_v'][q])
    d2(L3 + 'SELISIH_KLAIM_LAYANAN', 'p', 'c', pc, lambda a, b: w['rev'][a, b]['pct']); d1(L3 + 'JASA_MEDIS_UNIT', 'p', LN, lambda p: w['jm_unit'][p])
    s(L3 + 'PENGURANG_KLAIM', sum(z['kl'] for z in v['rev'].values()) + sum(z['kl'] for z in w['rev'].values()))
    d1(E8 + 'VOL_KERJA_P', 'p', LN, lambda p: w['kerja'][p]); d2(E8 + 'PDPT_NETO', 'p', 'c', pc, lambda a, b: w['rev'][a, b]['neto'])
    d1(E8 + 'ASET_BELUM_TAGIH', 'c', C, lambda c: x['ak8'][c]); d1(E8 + 'DIAKUI_DARI_MUKA', 'c', C, lambda c: x['akui8'][c]); d1(E8 + 'TAGIHAN', 'c', C, lambda c: x['tag8'][c])
    d1(E8 + 'JAM_DIBUTUHKAN', 'r', RL, lambda r: w['jd'][r]); s(E8 + 'UTIL_PENENTU', w['penentu']); s(E8 + 'TERSERAP_PCT', w['terserap'])
    d1(E8 + 'JAM_ALAT_P', 'p', LN, lambda p: w['ja'][p]); d2(E8 + 'PAKAI', 'p', 'm', [(p, m) for p in LN for m in M8], lambda a, b: US8[t][a, b])
    d1(E8 + 'SALDO_BAHAN', 'm', M8, lambda m: B8[t][m]['ev']); d1(E8 + 'BIAYA_SUBKON', 'p', LN, lambda p: w['jm'][p]); s(E8 + 'UPAH_VARIABEL', w['uv8'])
    s(E8 + 'IDLE', co['e8']['idle']); s(E8 + 'BENCH', co['bench']); d1(E8 + 'OVH_PRODUK', 'p', LN, lambda p: co['e8']['ovh'][p])
    d1(E8 + 'IF_DASAR_PPN', 'c', C, lambda c: x['dppn8'][c]); d1(E8 + 'HPP', 'p', LN, lambda p: co['hpp_p'][p])
    return o

if __name__ == '__main__':
    PL = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]; PR = rd(OUT + '/POS-RINCI.csv')
    KU, KR = [], []
    for t in T:
        z = pos(t); assert set(z) == set(PL), set(z) ^ set(PL)
        KU += [[i, t, rnd(z[i])] for i in PL]
    lewat = [a for a in JENIS if a not in AK[T[0]]]
    assert set(lewat) == LEWAT_AKUN and set(AK[T[0]]) <= set(JENIS), lewat
    for t in T: KU += [['AKUN:' + a, t, rnd(AK[t][a])] for a in JENIS if a in AK[t]]
    angd = {}
    for r in ANG: angd.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    for t in T:
        z = rinci(t); assert set(z) == {r['id'] for r in PR}, set(z) ^ {r['id'] for r in PR}
        for r in PR:
            dims = [] if r['dimensi'] == '-' else r['dimensi'].split(','); n = 1
            for d in dims:
                n *= len(angd.get((d, 'E8' if '.E8.' in r['id'] or d == 'p' else 'E5')))
            assert len(z[r['id']]) == n, r['id']
            for idx, val in z[r['id']]:
                assert [q.split('=')[0] for q in idx.split('|') if q] == dims, r['id']
                KR.append([r['id'], idx, t, des(val)])
    assert all(z[2] != '' for z in KU) and len({(z[0], z[1]) for z in KU}) == len(KU) and len({tuple(z[:3]) for z in KR}) == len(KR)
    assert not [z for z in periksa() if z[2] != 0] and not beda_penanda()
    tulis_csv(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU); tulis_csv(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)
    md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
    print('kunci.csv', len(KU), 'baris', md5(OUT + '/kunci.csv'), f'({len(PL)} pos + {len(AK[T[0]])} akun) x 3'); print('akun dilewati', lewat)
    print('kunci_rinci.csv', len(KR), 'baris', md5(OUT + '/kunci_rinci.csv'), 'id', len(PR))
    print('identitas', len(periksa()), 'nol semua; penanda', len(penanda()), 'cocok; kontrol TB 6 nol')
