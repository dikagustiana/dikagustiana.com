# Tulis kunci.csv dan kunci_rinci.csv OPS-62 dari hitung.py. Tidak menyentuh masukan/.
import sys, csv, hashlib
sys.path.insert(0, '/home/claude/skenario_ops62/kunci')
from hitung import *
SDK = [('GAJI_POKOK', 'gaji'), ('THR', 'thr'), ('BONUS', 'bon'), ('BPJS_KES', 'KES'), ('BPJS_JHT', 'JHT'), ('BPJS_JKK', 'JKK'), ('BPJS_JKM', 'JKM'), ('BPJS_JP', 'JP')]
NOL_AKUN = ('HPP VARIANS K5_INSENTIF_TANGGUH K5_ASET_SEWA_GL K5_PROP_INV K17_HAK_KONSESI K17_PIUT_KONSESI K17_PIUT_KOMPENSASI K17_ASET_KONTEN '
            'K17_UTANG_KONTRAKTOR K17_LIAB_KONSESI K17_UTANG_PEMBERI K17_PDPT_KONSTRUKSI K17_PDPT_KOMPENSASI K17_PDPT_BUNGA_EFEKTIF K17_BEBAN_KONSTRUKSI '
            'K17_BEBAN_AMORT_HAK K17_BEBAN_BAGI_HASIL K17_BEBAN_LAYANAN_BAYAR K17_BEBAN_AMORT_KONTEN K17_BEBAN_TURUN_KONTEN K17_BEBAN_AKRESI_LIAB '
            'ARM_PDPT_DASAR ARM_PDPT_TAMBAHAN ARM_PDPT_LEWAT ARM_TANGANI ARM_INPUT_LAIN KIRIM LISTING UM_BELI PIUTANG_TALANGAN PPH_FINAL UTANG_PPH_FINAL '
            'SELISIH_KURS DERIVATIF DERIVATIF_LR').split()

def laba_rugi(t):                               # arus bulan itu, menurut sifat, debit positif (O.2)
    r, co, d = R[t], CO[t], AR[t]
    a = {'PENJUALAN': -jml(r['kot']), 'K5_PDPT_LAYANAN': -jml(r['lay']), 'POTONGAN': jml(r['pot']), 'KLAIM': jml(r['kl']), 'ENERGI': jml(co['en5']),
         'K17_BEBAN_PEML_PERIODIK': V[t]['sisih'], 'K17_BEBAN_AKRESI_PROVISI': r['akresi'], 'K17_BEBAN_DENDA': r['sanksi'],
         'ARM_BBM': sum(co['bh6'][(v, BBM)] for v in VV), 'ARM_BAHAN_AWAT': sum(co['bh6'][(v, BAN)] for v in VV),
         'ARM_SERVIS': jml(d['servis']), 'ARM_DARURAT': jml(d['darurat']), 'ARM_UJ': jml(d['uj']), 'ARM_RUTE': jml(d['rute']), 'ARM_SEWA_VENDOR': jml(d['vendor']),
         'ARM_AMORT_DOCKING': jml(d['dock_am']), 'ARM_PENY_UNIT': jml(d['peny']), 'ARM_PDPT_KLAIM': -d['klaim'],
         'JUAL_KHUSUS': r['khusus'], 'LABA_JUAL_ASET': -(r['laba_reg'] + r['laba_truk']), 'LAIN_LAIN': -(r['lainin'] + jml(r['dp'])),
         'UPAH_HARIAN': UH[t]['e5'] + UH[t]['e6'], 'IMBALAN': r['imbal'], 'KOMISI': r['komisi'], 'PROMOSI': r['promosi'], 'CKPN_BEBAN': r['bck'],
         'JASA_MANAJEMEN': r['bersama'], 'AMORT_PREPAID': PP[t]['amort'], 'PENY': sum(FA[t][a_]['peny'] for a_ in A), 'PENY_ROU': LS[t]['peny'],
         'BUNGA_BANK': jml(r['bunga']), 'BUNGA_SEWA': LS[t]['bunga'], 'PDPT_BUNGA': -r['pbunga'], 'PROVISI_BEBAN': r['pvb'],
         'PAJAK_KINI': r['pph'], 'PAJAK_TANGGUHAN': r['tangguh']}
    for n, k_ in zip(G5[3:], ['LISTRIK', 'AIR', 'PEML_ALAT', 'PEML_BANG', 'KEBERSIHAN', 'MUTU', 'ASURANSI']):
        a['K5_OPS_' + k_] = co['pool5'][n] + co['grk5'].get(n, 0)
    for n, k_ in zip(G6[3:], ['ASURANSI', 'IZIN', 'BENGKEL', 'TELEMATIKA', 'UTILITAS', 'RT']):
        a['OVH_ARM_' + k_] = co['pool6'][n] + co['grk6'].get(n, 0)
    for ak, f_ in SDK: a[ak] = sum(SD[t][k][f_] for k in K)
    for k_, ak in GA.items(): a[ak] = r['ga'][k_]
    return a
def neraca(t):
    z, r = R[t]['z'], R[t]; n = T.index(t) + 1
    ppnm = sum(R[u]['ppn_m'] for u in T[:n]); p25 = sum(R[u]['p25'] for u in T[:n])
    return {'KAS': z['kas'], 'PIUTANG': jml(z['piut']), 'CKPN': -jml(z['ckpn']), 'PREPAID': z['pre'], 'PPH25': p25, 'PPN_MASUK': ppnm,
            'ASET_TETAP': sum(FA[t][a_]['h'] for a_ in A), 'AKUM': -sum(FA[t][a_]['ak'] for a_ in A), 'ADP': z['adp'], 'ROU': z['rou'],
            'PERS_BAHAN': sum(BH5[m][t]['ev'] for m in M5), 'K5_ASET_KONTRAK': jml(z['akt']), 'ARM_PERS_OPS': sum(BH6[m][t]['ev'] for m in M6),
            'ARM_UM_OPS': z['kasbon'], 'ARM_PIUTANG_KLAIM': z['pklaim'], 'ARM_DOCKING': jml(AR[t]['dock']), 'ARM_ASET_UNIT': jml(AR[t]['nb']),
            'KAS_DIBATASI_LAIN': z['kd'], 'ASET_PAJAK_TANGGUHAN': z['dta'], 'UTANG_USAHA': -z['ub'], 'UTANG_LAIN': -z['ul'], 'UM_JUAL': -jml(z['um']),
            'K5_JAMINAN': -jml(z['dep']), 'K5_UTANG_PUNGUT': -jml(z['pung']), 'K17_PROVISI_PEML': -jml(z['prv']), 'AKRUAL': -z['akr'],
            'UTANG_GAJI': -z['ug'], 'UTANG_BPJS': -z['ubp'], 'UTANG_THR': -z['thr'], 'UTANG_BONUS': -z['bon'], 'LIAB_IMBALAN': -z['imb'],
            'PROVISI': -z['prov'], 'UTANG_BANK': -jml(z['pj']), 'LIAB_SEWA': -z['lsewa'], 'UTANG_PPN': -(z['ppn'] + ppnm), 'UTANG_PPH': -(z['pph'] + p25),
            'MODAL': -z['modal'], 'SALDO_LABA': -z['sl'], 'AKUM_OCI': -z['oci']}

def baris():
    KU, cum, kontrol = [], {}, []
    for n, t in enumerate(T):
        r, z = R[t], R[t]['z']
        pos = {'L1.13.PPH_YTD': r['pph_ytd'], 'L1.13.PPH': r['pph'], 'L1.13.PAJAK_TANGGUHAN': r['tangguh'], 'L1.13.UTANG_PPH': z['pph'], 'L1.13.PPH_FINAL': 0,
               'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': r['ppn_k'], 'L1.13.DASAR_BELI_LAIN': r['nonbahan'], 'L1.13.PPN_MASUKAN': r['ppn_m'],
               'L1.13.SETOR_PPN': r['setor'], 'L1.13.SALDO_PPN': z['ppn'], 'L1.13.OCI_UKUR_ULANG': r['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': r['oci'],
               'L1.13.AKUM_OCI': z['oci'], 'L1.13.MODAL': z['modal'], 'L1.13.SALDO_LABA': z['sl'], 'L1.15.PENDAPATAN': r['pend'], 'L1.15.HPP': r['hpp'],
               'L1.15.LABA_KOTOR': r['pend'] - r['hpp'], 'L1.15.BEBAN_JUAL': r['bj'], 'L1.15.BEBAN_UMUM': r['bu'], 'L1.15.LAIN': r['lain'], 'L1.15.EBIT': r['ebit'],
               'L1.15.PENY_TOTAL': r['peny'], 'L1.15.EBITDA': r['ebit'] + r['peny'], 'L1.15.KEUANGAN': r['keu'], 'L1.15.LSP': r['lsp'], 'L1.15.LABA_BERSIH': r['lb'],
               'L1.15.LABA_KOMPREHENSIF': r['lb'] + r['oci'], 'L1.15.KAS': z['kas'], 'L1.15.MK_ASET': r['mka'], 'L1.15.MK_LIAB': r['mkl'], 'L1.15.TOTAL_ASET': r['aset'],
               'L1.15.TOTAL_LIAB': r['liab'], 'L1.15.EKUITAS': r['ek'], 'L1.15.AK_OPERASI': r['op'], 'L1.15.AK_INVESTASI': r['inv'],
               'L1.15.AK_PENDANAAN_DASAR': r['fin0'], 'L1.15.AK_PENDANAAN': r['fin'], 'L1.15.ARUS_KAS_BERSIH': r['bersih']}
        for k_, v in laba_rugi(t).items(): cum[k_] = cum.get(k_, NOL) + v
        nr = neraca(t); lb_kum = sum(R[u]['lb'] for u in T[:n + 1]); bhn = sum(jml(CO[u]['bh5']) for u in T[:n + 1])
        kontrol += [(t, 'jumlah akun neraca', sum(nr.values())), (t, 'laba rugi + bahan olah + laba kumulatif', jml(cum) + bhn + lb_kum)]
        idle = sum(CO[u]['a5']['idle'] + CO[u]['a6']['idle'] for u in T[:n + 1])
        akun = {**nr, **cum, 'IDLE': idle, **{k_: NOL for k_ in NOL_AKUN}}
        assert len(akun) == len(nr) + len(cum) + 1 + len(NOL_AKUN)
        KU += [[k_, t, rnd(v)] for k_, v in pos.items()] + [['AKUN:' + k_, t, rnd(v)] for k_, v in akun.items()]
    return KU, kontrol

def rinci():
    KR = []
    def add(id_, t, val, dims=''):               # val: angka atau dict anggota -> angka
        ds = dims.split(',') if dims else []
        if not ds: KR.append([id_, '', t, f'{float(val):.6f}']); return
        for k_, v in val.items():
            ks = k_ if isinstance(k_, tuple) else (k_,)
            KR.append([id_, '|'.join(f'{a}={b}' for a, b in zip(ds, ks)), t, f'{float(v):.6f}'])
    for t in T:
        x, r, co, d, z = V[t], R[t], CO[t], AR[t], R[t]['z']
        for n, v in [('TERJUAL', x['olah']), ('TAGIH', x['tagih']), ('PDPT_KOTOR', r['kot']), ('KLAIM', r['kl'])]: add(E5(n), t, v, 't,c')
        add(E5('PDPT_LAYANAN'), t, r['lay'], 'q,c')
        for n, v in [('PDPT_NETO_KANAL', r['neto']), ('DIAKUI_MUKA', r['diakui']), ('SALDO_MUKA', z['um']), ('PUNGUT', r['pungut']), ('ASET_KONTRAK', z['akt'])]: add(E5(n), t, v, 'c')
        add(E5('BELI_UNIT'), t, {m: BH5[m][t]['beli'] for m in M5}, 'm'); add(E5('HARGA_RATA'), t, {m: BH5[m][t]['avg'] for m in M5}, 'm')
        for n, v in [('ENERGI_T', co['en5']), ('UPAH_T', co['up5']), ('OVH_T', co['ov5']), ('HPP_T', co['hpp5'])]: add(E5(n), t, v, 't')
        add(E5('UPAH_VARIABEL'), t, UH[t]['e5']); add(E5('OKUPANSI_TOTAL'), t, x['okup']); add(E5('IDLE'), t, co['a5']['idle'])
        add(E5('SALDO_PROVISI'), t, z['prv'], 'o')
        add(L3('TON_TIMBUN'), t, x['timbun']); add(L3('PENYISIHAN_BULAN'), t, x['sisih']); add(L3('TRIP_ANGKUT'), t, x['trip'], 'v,c'); add(L3('HPP_PER_TON'), t, r['hpp_ton']); add(L3('HARI_PIUTANG'), t, r['hari_piut'])
        add(E6('VOL_SENDIRI'), t, x['sendiri'], 'v,c')
        for n, v in [('SEWA_VENDOR', d['vendor']), ('UNIT_HARI_SIAP', x['uhs']), ('JARAK_TOTAL', x['km']), ('BEBAN_SERVIS', d['servis']), ('OVH_ARMADA', co['ov6']),
                     ('DOCKING_AMORT', d['dock_am']), ('PENY_UNIT', d['peny']), ('ASET_UNIT_SALDO', d['nb']), ('LABA_LEPAS', d['lepas_laba']), ('HPP', co['hpp6'])]: add(E6(n), t, v, 'v')
        add(E6('SALDO_BAHAN'), t, {m: BH6[m][t]['ev'] for m in M6}, 'm')
        add(E6('UPAH_VARIABEL'), t, UH[t]['e6']); add(E6('UTIL_ARMADA'), t, x['util']); add(E6('IDLE'), t, co['a6']['idle'])
    return KR

if __name__ == '__main__':
    KU, kontrol = baris(); KR = rinci()
    bad = [(p, n, float(v)) for p, n, v in periksa() + kontrol if v != 0]; assert not bad, bad
    rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
    pl = {r['id'] for r in rd('POS-LAPORAN.csv')}; ak = {r['kunci'] for r in rd('AKUN-TB.csv')}; pr = {r['id']: r['dimensi'] for r in rd('POS-RINCI.csv')}
    ka = {r[0][5:] for r in KU if r[0].startswith('AKUN:')}
    assert {r[0] for r in KU if not r[0].startswith('AKUN:')} == pl and ka <= ak, ka - ak
    assert len({(r[0], r[1]) for r in KU}) == len(KU) and len({tuple(r[:3]) for r in KR}) == len(KR) and {r[0] for r in KR} == set(pr)
    ling = {'L2.E6': 'E6', 'L2.E5': 'E5'}
    for id_ in pr:
        ds = [] if pr[id_] == '-' else pr[id_].split(','); n = 3
        for dd in ds: n *= len(ANG.get((ling.get(id_[:5], 'E6'), dd)))
        got = [r for r in KR if r[0] == id_]; assert len(got) == n, (id_, len(got), n)
        assert all([y.split('=')[0] for y in r[1].split('|') if y] == ds for r in got), id_
    for nama, kol, isi in (('kunci.csv', ['pos', 'periode', 'nilai'], KU), ('kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)):
        with open(f'{OUT}/{nama}', 'w', newline='', encoding='utf-8') as h: w = csv.writer(h, lineterminator='\n'); w.writerow(kol); w.writerows(isi)
        print(nama, len(isi), 'baris', hashlib.md5(open(f'{OUT}/{nama}', 'rb').read()).hexdigest())
    print('akun ditulis', len(ka), '| tidak ditulis', sorted(ak - ka), '| pemeriksaan', len(periksa()) + len(kontrol), 'semua nol')
