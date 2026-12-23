# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-64 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops64/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN_ = 'E9'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for bb in B: ang.append(['b', EN_, bb, f'L3.OPS64.METODE_INVESTEE={MET[bb]}'])
for qq in Q: ang.append(['q', EN_, qq, ''])
for c in C: ang.append(['c', EN_, c, ''])
for k in K: ang.append(['k', 'L1', k, ''])
for u in ['PABRIK', 'JUAL', 'UMUM']: ang.append(['u', 'L1', u, ''])
for d in DEPT: ang.append(['d', 'L1', d, ''])
for a_ in A: ang.append(['a', 'L1', a_, f'L1.11.TUJUAN={AS[a_][0]}'])
ang.append(['l', 'L1', SEWA, f'L1.12.TUJUAN_SEWA={SEWA_TUJUAN}'])
ang.append(['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'])
ang.append(['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian.csv
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def addt(id_, idx, vs, nol=False):
    vs = list(vs)
    if len(set(vs)) == 1:
        if vs[0] != 0 or nol: add(id_, idx, '*', vs[0])
    else:
        for i, t in enumerate(T):
            if vs[i] != 0 or nol: add(id_, idx, t, vs[i])
def addb(id_, d):
    for bb, x in d.items(): add(id_, ix(b=bb), '*', x)
def addbt(id_, d):
    for (bb, t), x in d.items(): add(id_, ix(b=bb), t, x)
def addq(id_, d):
    for qq, x in d.items(): add(id_, ix(q=qq), '*', x)
def addqt(id_, d):
    for (qq, t), x in d.items(): add(id_, ix(q=qq), t, x)

add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. jasa manajemen dan pendukung (lapis 3 mengisi sel engine)
for c in C: addt('L3.OPS64.DASAR_FEE', ix(c=c), DASAR_FEE[c])
for c in C: add('L3.OPS64.PERSEN_FEE', ix(c=c), '*', PERSEN_FEE[c])
add('L2.E9.BIAYA_PENDUKUNG_DASAR', '', '*', PENDUKUNG_DASAR)
# C. investee
addb('L3.OPS64.LEMBAR_BEREDAR', BEREDAR)
addbt('L3.OPS64.ANGGARAN_INVESTASI', ANGGARAN); addbt('L2.E9.HARGA_BELI', HARGA_BELI)
addb('L3.OPS64.BIAYA_TRANS_PCT', TRANS_PCT)
addbt('L2.E9.LEMBAR_JUAL', LEMBAR_JUAL); addbt('L2.E9.HARGA_JUAL', HARGA_JUAL)
addb('L2.E9.PORSI_BURSA', PORSI_BURSA)
# D. hasil investasi
for bb, vs in LABA_INV.items(): addt('L2.E9.LABA_INVESTEE', ix(b=bb), vs)
addbt('L3.OPS64.PAYOUT_INVESTEE', PAYOUT)
addb('L2.E9.HARI_KAS_DIV', HARI_KAS)
for bb, vs in HARGA_AKHIR.items(): addt('L2.E9.HARGA_AKHIR', ix(b=bb), vs)
addb('L2.E9.KUPON_PCT', KUPON)
addbt('L3.OPS64.TERPULIHKAN', TERPULIHKAN)
# E. pinjaman anak, titipan, pajak investasi, penyajian
addqt('L2.E9.CAIR', CAIR_Q); addqt('L2.E9.LUNAS', LUNAS_Q)
addq('L3.OPS64.ACUAN_BUNGA', ACUAN); addq('L3.OPS64.MARGIN_BUNGA', MARGIN); addq('L2.E9.CKPN_PCT', CKPN_Q_PCT)
for t, x in TITIPAN_TERIMA.items(): add('L2.E9.TITIPAN_TERIMA', '', t, x)
for t, x in TITIPAN_KEMBALI.items(): add('L2.E9.TITIPAN_KEMBALI', '', t, x)
add('L2.E9.TARIF_FINAL_BUNGA', '', '*', TARIF_FINAL_BUNGA); add('L2.E9.TARIF_FINAL_SAHAM', '', '*', TARIF_FINAL_SAHAM)
addt('L2.E9.POSISI_USAHA', '', POSISI)
add('L2.E9.PORSI_BERSAMA', '', '*', PORSI_BERSAMA)
# lapis umum
for k in K:
    add('L1.9.HC_DASAR', ix(k=k), '*', HC[k]); add('L1.9.GAJI_POKOK', ix(k=k), '*', GP[k]); add('L1.9.TUNJANGAN', ix(k=k), '*', TJ[k])
    if k in LEMBUR: add('L1.9.LEMBUR_PCT', ix(k=k), '*', LEMBUR[k])
    add('L1.9.FAKTOR_THR', ix(k=k), '*', FTHR[k]); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', FBON[k])
add('L1.9.BULAN_THR', '', '*', BULAN_THR); add('L1.9.BULAN_BONUS', '', '*', BULAN_BONUS)
add('L1.9.TARIF_KES', '', '*', TKES); add('L1.9.BATAS_KES', '', '*', BKES)
add('L1.9.TARIF_JHT', '', '*', TJHT); add('L1.9.TARIF_JKK', '', '*', TJKK); add('L1.9.TARIF_JKM', '', '*', TJKM)
add('L1.9.TARIF_JP', '', '*', TJP); add('L1.9.BATAS_JP', '', '*', BJP)
add('L1.9.HARI_BAYAR_GAJI', '', '*', HBG); add('L1.9.HARI_BAYAR_BPJS', '', '*', HBB); add('L1.12.HARI_AKRUAL', '', '*', HAKR)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, IMBAL)
for t, x in PESANGON.items(): add('L1.9.BAYAR_PESANGON', '', t, x)
for t, x in UKUR_ULANG.items(): add('L1.9.UKUR_ULANG', '', t, x)
for (id_, d), x in GA.items(): add(id_, ix(d=d), '*', x)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, BIAYA_BERSAMA)
add('L1.18.PORSI_ENTITAS', '', '*', PORSI_ENTITAS)
add('L1.8.PROMOSI_DASAR', '', '*', PROMOSI)
for c, x in LISTING.items():
    for t in T: add('L1.8.LISTING', ix(c=c), t, x)
for c, x in KOMISI_PCT.items(): add('L1.8.KOMISI_PCT', ix(c=c), '*', x)
for c in C:
    if c in CKPN_PCT: add('L1.14.CKPN_PCT', ix(c=c), '*', CKPN_PCT[c])
    add('L1.14.DSO', ix(c=c), '*', DSO[c])
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', PKENA[c])
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
for c, vs in UM_PELANGGAN.items():
    for i, t in enumerate(T): add('L1.14.UM_PELANGGAN', ix(c=c), t, vs[i])
for i, t in enumerate(T): add('L1.14.UM_PEMASOK', '', t, UM_PEMASOK[i])
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    add('L1.11.TUJUAN', ix(a=a_), '*', tuj); add('L1.11.UMUR', ix(a=a_), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a_), '*', sisa)
    if tgl:
        add('L1.11.TGL', ix(a=a_), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a_), '*', h0); add('L1.11.AKUM_AWAL', ix(a=a_), '*', ak0)
for (a_, t), x in CAPEX.items(): add('L1.11.CAPEX', ix(a=a_), t, x)
for a_, t in SIAP.items(): add('L1.11.BULAN_SIAP', ix(a=a_), '*', t)
for a_, t in LEPAS.items(): add('L1.11.BULAN_LEPAS', ix(a=a_), '*', t)
for (a_, t), x in HASIL.items(): add('L1.11.HASIL_JUAL', ix(a=a_), t, x)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', SEWA_TUJUAN); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', SEWA_MULAI)
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', SEWA_MASA); add('L1.12.DISKONTO', ix(l=SEWA), '*', SEWA_DISK)
for t in T:
    if mi(t) >= mi(SEWA_MULAI): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, SEWA_BAYAR)
for t, x in PREPAID_BAYAR.items(): add('L1.12.PREPAID_BAYAR', '', t, x)
add('L1.12.MASA_MANFAAT', '', '*', MASA_MANFAAT); add('L1.12.SISA_MASA_AWAL', '', '*', SISA_MASA_AWAL)
for t, x in PROVISI_BEBAN.items(): add('L1.12.PROVISI_BEBAN', '', t, x)
for t, x in PROVISI_PAKAI.items(): add('L1.12.PROVISI_PAKAI', '', t, x)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
for f_ in FAS: add('L1.12.BUNGA_PCT', ix(f=f_), '*', BUNGA[f_])
for t, x in CAIR.items(): add('L1.12.CAIR', ix(f='kredit investasi'), t, x)
for t, x in ANGSURAN.items(): add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, x)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', PLAFON); add('L1.12.KAS_MIN', '', '*', KAS_MIN)
add('L1.13.TARIF_PPN', '', '*', TPPN)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', PMASUK); add('L1.13.TARIF_PPH', '', '*', TPPH)
add('L1.13.RUGI_FISKAL_AWAL', '', '*', RUGI_FISKAL_AWAL)
for i, t in enumerate(T):
    add('L1.13.KOREKSI', '', t, KOREKSI); add('L1.13.PPH25', '', t, PPH25); add('L1.15.PDPT_BUNGA', '', t, PDPT_BUNGA)
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, PT_SALDO[i])
for t, x in BAYAR_PPH29.items(): add('L1.13.BAYAR_PPH29', '', t, x)
for t, x in LAIN_LAIN.items(): add('L1.15.LAIN_LAIN', '', t, x)
for t, x in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, x)
for t, x in SETOR_MODAL.items(): add('L1.13.SETOR_MODAL', '', t, x)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C:
    sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for bb in B:
    sa('L2.E9.LEMBAR_AKHIR', ix(b=bb), LEMBAR0[bb]); sa('L2.E9.NILAI_PNY', ix(b=bb), PNY0[bb])
    sa('L2.E9.NILAI_NW', ix(b=bb), NW0[bb]); sa('L2.E9.PIUT_DIV', ix(b=bb), PIUT0[bb])
for qq in Q:
    sa('L2.E9.POKOK', ix(q=qq), POKOK0[qq]); sa('L2.E9.CKPN_SALDO', ix(q=qq), CKPN0_Q[qq])
sa('L2.E9.TITIPAN_SALDO', '', TITIPAN0)
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.14.UM_PEMASOK', '', O['um_pemasok'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.SALDO_PPH_FINAL', '', O['pphf'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
    ('K13_PENYERTAAN', sum(PNY0.values())), ('K13_INV_NW', sum(NW0.values())), ('K13_PIUT_DIV', sum(PIUT0.values())),
    ('K13_PINJ_ANAK', sum(POKOK0.values())), ('K13_CKPN_PINJ', -sum(CKPN0_Q.values())),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('UM_JUAL', -sum(O['um_pelanggan'].values())),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('UTANG_BONUS', -sum(O['bonus'].values())), ('LIAB_IMBALAN', -O['imbalan']),
    ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']), ('UTANG_PPH_FINAL', -O['pphf']),
    ('K13_UTANG_BERELASI', -TITIPAN0),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
for _, v in TB0: assert F(v).denominator == 1
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN',
         'L2.E9.NILAI_PNY': 'K13_PENYERTAAN', 'L2.E9.NILAI_NW': 'K13_INV_NW', 'L2.E9.PIUT_DIV': 'K13_PIUT_DIV',
         'L2.E9.POKOK': 'K13_PINJ_ANAK', 'L2.E9.CKPN_SALDO': 'K13_CKPN_PINJ', 'L2.E9.TITIPAN_SALDO': 'K13_UTANG_BERELASI',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.SALDO_PPH_FINAL': 'UTANG_PPH_FINAL',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANTITAS = {'L2.E9.LEMBAR_AKHIR'}
sa_sum = {}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)
for id_, idx, v in SA:
    assert id_ in mapsa or F(v) == 0 or id_ in KUANTITAS, id_

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI', 'L1.10.REPRESENTASI_DASAR': 'GA_REPRESENTASI',
       'L1.10.BANK_DASAR': 'GA_BANK'}
for i, t in enumerate(T):
    x = R[t]; e = EN[t]
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': x['pphf'], 'L1.13.SALDO_PPH_FINAL': x['pphf_akhir'], 'L1.13.PPN_KELUARAN': x['ppn_k'],
        'L1.13.DASAR_BELI_LAIN': x['dasar_lain'], 'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'],
        'L1.13.SALDO_PPN': x['ppn_akhir'], 'L1.13.OCI_UKUR_ULANG': x['oci_uk'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'],
        'L1.13.AKUM_OCI': x['akum_oci'], 'L1.13.MODAL': x['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'] + x['oci'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'],
        'ASET_PAJAK_TANGGUHAN': x['pt'],
        'K13_PENYERTAAN': e['pny'], 'K13_INV_NW': e['nw'], 'K13_PIUT_DIV': e['piut'], 'K13_PINJ_ANAK': e['pokok'],
        'K13_CKPN_PINJ': -e['ckpn'], 'K13_UTANG_BERELASI': -x['tit'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'UTANG_PPH_FINAL': -x['pphf_akhir'],
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K13_PDPT_JASA': -acc('pend', x['pend']), 'K13_PDPT_DIVIDEN': -acc('divp', e['div_pdpt']),
        'K13_BAGIAN_LABA': -acc('bagian', e['bagian']), 'K13_NW_LR': -acc('nwlr', e['ubah_lr']),
        'K13_LABA_LEPAS': -acc('llepas', e['laba_lepas']), 'K13_PDPT_BUNGA_ANAK': -acc('banak', e['bunga_anak']),
        'K13_PDPT_BUNGA_SURAT': -acc('bsurat', e['bunga_surat']), 'K13_BEBAN_TRANS': acc('btrans', e['btrans']),
        'K13_BEBAN_PENURUNAN': acc('pen', e['penurunan'] + e['beban_ckpn']), 'K13_BEBAN_PENDUKUNG': acc('pend_d', e['pendukung']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'PPH_FINAL': acc('pphf', x['pphf']),
        'AMORT_PREPAID': acc('amort', PP[t]['amort']), 'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    tb = sum(F(v) for k_, v in akun.items()) - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    x = R[t]; e = EN[t]
    for c in C: kr('L2.E9.PDPT_JASA', ix(c=c), t, x['js'][c])
    kr('L2.E9.BEBAN_BERSAMA', '', t, x['hpp'])
    kr('L2.E9.BEBAN_PENDUKUNG', '', t, e['pendukung'])
    for bb in B:
        d = IV[t][bb]; I_ = ix(b=bb)
        kr('L3.OPS64.LEMBAR_BELI_MODEL', I_, t, d['lbeli']); kr('L2.E9.LEMBAR_AKHIR', I_, t, d['lem'])
        kr('L3.OPS64.PERSEN_DIMILIKI', I_, t, d['persen']); kr('L2.E9.HARGA_AKUIS', I_, t, d['akuis'])
        kr('L3.OPS64.TRANS_MODEL', I_, t, d['trans']); kr('L2.E9.KAS_AKUIS', I_, t, d['kap'])
        kr('L2.E9.BEBAN_TRANS', I_, t, d['btrans']); kr('L3.OPS64.DPS_MODEL', I_, t, d['dps'])
        kr('L2.E9.DIVIDEN', I_, t, d['div']); kr('L2.E9.DIV_PDPT', I_, t, d['div_pdpt']); kr('L2.E9.DIV_POTONG', I_, t, d['div_pot'])
        kr('L2.E9.PIUT_DIV', I_, t, d['piut']); kr('L2.E9.KAS_DIV', I_, t, d['kas_div'])
        kr('L2.E9.BAGIAN_LABA', I_, t, d['bagian']); kr('L2.E9.HASIL_LEPAS', I_, t, d['hasil'])
        kr('L2.E9.PORSI_LEPAS', I_, t, d['porsi']); kr('L2.E9.LABA_LEPAS', I_, t, d['laba_lepas'])
        kr('L2.E9.UBAH_LR', I_, t, d['ubah_lr']); kr('L2.E9.OCI_NW', I_, t, d['oci_nw'])
        kr('L2.E9.BUNGA_SURAT', I_, t, d['bunga']); kr('L3.OPS64.PENURUNAN_MODEL', I_, t, d['penurunan'])
        kr('L2.E9.BEBAN_PENURUNAN', I_, t, d['penurunan'])
        kr('L2.E9.NILAI_PNY', I_, t, d['pny']); kr('L2.E9.NILAI_NW', I_, t, d['nw'])
        kr('L2.E9.HASIL_BURSA', I_, t, d['bursa'])
    for qq in Q:
        p = PJ[t][qq]; I_ = ix(q=qq)
        kr('L2.E9.POKOK', I_, t, p['pk']); kr('L3.OPS64.SUKU_MODEL', I_, t, p['suku']); kr('L2.E9.BUNGA_ANAK', I_, t, p['bunga'])
        kr('L2.E9.CKPN_SALDO', I_, t, p['ck']); kr('L2.E9.BEBAN_CKPN', I_, t, p['beban'])
    kr('L2.E9.TITIPAN_SALDO', '', t, TT[t]['s'])
    kr('L2.E9.PPH_FINAL_HITUNG', '', t, e['pphf']); kr('L2.E9.KOREKSI_TOTAL', '', t, e['koreksi'])
    kr('L2.E9.PDPT_INV_TOTAL', '', t, e['pdpt_inv']); kr('L2.E9.KAS_TERIMA_OPS', '', t, e['kas_terima'])
    kr('L2.E9.ARUS_INVESTASI', '', t, e['arus_inv']); kr('L2.E9.INVESTASI_TOTAL', '', t, e['inv_total'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E9.METODE', 'L2.E9.DASAR_JASA', 'L2.E9.PERSEN_JASA', 'L2.E9.PERSEN', 'L2.E9.LEMBAR_BELI', 'L2.E9.TRANS',
             'L2.E9.DPS', 'L2.E9.PENURUNAN_NILAI', 'L2.E9.SUKU_EFEKTIF', 'L2.E9.PORSI_INTERNAL', 'L3.OPS64.METODE_INVESTEE',
             'L2.E9.INVESTEE', 'L2.E9.PINJAMAN', 'L2.E9.KANAL', 'L1.9.HC_KHUSUS', 'L1.14.TALANGAN', 'L1.14.HARI_TAGIH_TALANGAN',
             'L1.1.KURS', 'L1.8.KIRIM_UNIT', 'L1.9.TARIF_JAM_HARIAN', 'L2.E9.REGISTER_PNY', 'L2.E9.REGISTER_NW'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in TERLARANG and not id_.startswith('L1.17.') and not id_.startswith('L1.16.'), id_
    assert not (id_.startswith('L3.OPS64.') and di[id_]['tipe'] == 'AKTUAL'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
    if id_ in ('L2.E9.HARGA_BELI',): assert F(v) > 0
assert len({(a, b_, c) for a, b_, c, _ in IS}) == len(IS)
# lembar beredar terisi di setiap investee (pembagi wajib tidak nol)
assert {r[1] for r in IS if r[0] == 'L3.OPS64.LEMBAR_BEREDAR'} == {ix(b=bb) for bb in B}
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for id_, idx, v in SA:
    assert id_ in ps, id_
    assert id_ not in ('L2.E9.NILAI_TOTAL', 'L2.E9.INVESTASI_TOTAL', 'L2.E9.IF_INVESTASI'), id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
pl = [r['id'] for r in rd('POS-LAPORAN.csv')]
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
kpos = {r[0] for r in KU}
assert set(pl) <= kpos, set(pl) - kpos
for k_ in kpos: assert k_ in pl or (k_.startswith('AKUN:') and k_[5:] in akun_ok), k_
for a, v in TB0: assert a in akun_ok, a
prr = {r['id']: r for r in rd('POS-RINCI.csv')}
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(a[0], a[2]) for a in ang}
nang = {}
for a in ang: nang[a[0]] = nang.get(a[0], 0) + 1
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
from collections import Counter
cnt = Counter(r[0] for r in KR)
for id_, n_ in cnt.items():
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= nang[d]
    assert n_ == want, (id_, n_, want)
for row in IS + [[r[0], r[1]] for r in SA] + KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
