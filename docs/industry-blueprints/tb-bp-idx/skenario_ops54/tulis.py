# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-54 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops54/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E8'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for p in P: ang.append(['p', EN, p, ''])
for c in C: ang.append(['c', EN, c, ''])
for r in RR: ang.append(['r', EN, r, ''])
for s in S: ang.append(['s', EN, s, ''])
for m in M: ang.append(['m', EN, m, ''])
for g in G: ang.append(['g', EN, g, ''])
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
def addd(id_, dim, d):
    for key, x in d.items(): add(id_, ix(**{dim: key}), '*', x)
def add2(id_, d1, d2, d):
    for (k1, k2), x in d.items(): add(id_, ix(**{d1: k1, d2: k2}), '*', x)
def add2t(id_, d1, d2, d):
    for (k1, k2), vs in d.items(): addt(id_, ix(**{d1: k1, d2: k2}), vs)

add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. tenaga dan alat (K-10, K-11)
addd('L2.E8.PORSI_PERAN', 'r', PORSI_PERAN); addd('L2.E8.HC_HARIAN_R', 'r', HARIAN_R); addd('L2.E8.JAM_SHIFT', 'r', JAM_SHIFT)
addd('L2.E8.HARI_ABSEN', 'r', ABSEN); addd('L2.E8.JAM_LEMBUR', 'r', LEMBUR_JAM)
addd('L2.E8.UNIT_ALAT', 's', UNIT_ALAT); addd('L2.E8.JAM_OPERASI_ALAT', 's', JAM_OP_ALAT); addd('L2.E8.HENTI_ALAT_PCT', 's', HENTI)
# volume, tarif, pendapatan (lapis 3 mengisi sel engine)
add2t('L3.OPS54.PENUGASAN', 'p', 'c', PENUGASAN); addd('L3.OPS54.HARI_PER_PENUGASAN', 'p', HPP_)
add2t('L3.OPS54.PENUGASAN_TOLAK', 'p', 'c', TOLAK); add2t('L2.E8.VOL_TAK_TAGIH', 'p', 'c', VTT)
add2('L3.OPS54.TARIF_HARI', 'p', 'c', TARIF_HARI); addd('L3.OPS54.JAM_TUNGGU_TAGIH', 'p', JAM_TUNGGU_TAGIH)
add2('L3.OPS54.TARIF_TUNGGU_JAM', 'p', 'c', TARIF_TUNGGU)
add2('L2.E8.DISKON_PCT', 'p', 'c', DISKON); add2('L3.OPS54.POTONGAN_SLA_L3', 'p', 'c', SLA)
addd('L3.OPS54.DINAS_TAGIH_PCT', 'p', DINAS_TAGIH)
for c, vs in BEBAN_JUAL_LAIN.items(): addt('L2.E8.BEBAN_JUAL_LAIN', ix(c=c), vs)
addd('L2.E8.HARI_BELUM_TAGIH', 'c', HARI_BELUM_TAGIH)
for c, vs in UM_KONTRAK.items(): addt('L2.E8.UM_KONTRAK_TERIMA', ix(c=c), vs)
# C. jam dan biaya langsung
add2('L3.OPS54.JAM_LAPANGAN_HARI', 'p', 'r', JAM_LAP); add2('L3.OPS54.JAM_PENYUSUNAN', 'p', 'r', JAM_SUS)
add2('L3.OPS54.JAM_REVIEW', 'p', 'r', JAM_REV); addd('L3.OPS54.JAM_REVISI', 'p', JAM_REVISI)
addd('L3.OPS54.PORSI_PERJALANAN', 'p', PORSI_JALAN); addd('L3.OPS54.TUNGGU_TAK_TAGIH_PCT', 'p', TUNGGU_TT)
addd('L2.E8.QC_PCT', 'p', QC)
add2('L3.OPS54.HARI_ALAT', 'p', 's', HARI_ALAT)
add2('L3.OPS54.BAHAN_HARI', 'p', 'm', BAHAN_HARI); addd('L2.E8.SELISIH_PAKAI', 'm', SELISIH)
for m, vs in HARGA_LOKAL.items(): addt('L2.E8.HARGA_LOKAL', ix(m=m), vs)
addd('L2.E8.DIO_BAHAN', 'm', DIO)
addd('L3.OPS54.DINAS_PER_HARI', 'p', DINAS_PER_HARI); addd('L3.OPS54.BIAYA_DINAS_HARI', 'p', BIAYA_DINAS_HARI)
add('L2.E8.HARI_UM_DINAS', '', '*', HARI_UM_DINAS)
addd('L2.E8.SUBKON_UNIT', 'p', SUBKON_UNIT)
for (p, t), x in BIAYA_LAIN.items(): add('L2.E8.BIAYA_LAIN', ix(p=p), t, x)
# D. aset pengembangan
addt('L2.E8.PORSI_KAPITAL', '', PORSI_KAPITAL); add('L2.E8.MASA_AMORT_PENGEMBANGAN', '', '*', MASA_AMORT)
# E. pool, upah
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
add('L2.E8.PORSI_BERSAMA', '', '*', 1)
for g, x in POOL_DASAR.items(): add(POOL_ID[g], '', '*', x)
for g, vs in POOL_TARIF.items(): addt(POOL_TARIF_ID[g], '', vs)
for g, x in POOL_VAR.items(): add('L2.E8.POOL_VAR_PCT', ix(g=g), '*', x)
add('L2.E8.KAP_NORMAL', '', '*', KAPN)
addd('L2.E8.LUAS_JASA', 'p', LUAS)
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
addd('L1.8.KIRIM_UNIT', 'c', KIRIM_UNIT); addd('L1.8.KOMISI_PCT', 'c', KOMISI_PCT)
for c in C:
    if c in CKPN_PCT: add('L1.14.CKPN_PCT', ix(c=c), '*', CKPN_PCT[c])
    add('L1.14.DSO', ix(c=c), '*', DSO[c])
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
addt('L1.14.UM_PEMASOK', '', UM_PEMASOK)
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
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', PKENA[c])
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
# revisi registry 10 (R-b01): utang gaji engine dihapus; saldo pembukanya pindah ke saldo laba. Bagian kunci di bawah dan hitung.py belum diubah
SALDO_LABA0 = O['saldo_laba'] + O['ug_engine']
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for c in C: sa('L2.E8.ASET_BELUM_TAGIH', ix(c=c), O['aset_kontrak'][c]); sa('L2.E8.PDPT_MUKA', ix(c=c), O['liab_kontrak'][c])
for m in M: sa('L2.E8.STOK_UNIT', ix(m=m), O['stok'][m]); sa('L2.E8.SALDO_BAHAN', ix(m=m), O['pers'][m])
sa('L2.E8.UM_DINAS', '', O['um_dinas'])
sa('L2.E8.SALDO_PENGEMBANGAN', '', O['pengembangan'])
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
sa('L1.14.UM_PEMASOK', '', O['um_pemasok'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', SALDO_LABA0)
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
    ('K8_PERS_HABIS', sum(O['pers'].values())), ('K8_ASET_KONTRAK', sum(O['aset_kontrak'].values())),
    ('K8_UM_DINAS', O['um_dinas']), ('K18_ASET_PENGEMBANGAN', O['pengembangan']),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('UTANG_BONUS', -sum(O['bonus'].values())), ('LIAB_IMBALAN', -O['imbalan']),
    ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
    ('K8_LIAB_MUKA', -sum(O['liab_kontrak'].values())),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -SALDO_LABA0)]
assert sum(F(v) for _, v in TB0) == 0
for _, v in TB0: assert F(v).denominator == 1
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E8.SALDO_BAHAN': 'K8_PERS_HABIS',
         'L2.E8.ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', 'L2.E8.PDPT_MUKA': 'K8_LIAB_MUKA', 'L2.E8.UM_DINAS': 'K8_UM_DINAS',
         'L2.E8.SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANTITAS = {'L2.E8.STOK_UNIT'}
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
OVH = {G4: 'K8_OVH_PEML_ALAT', G5: 'K8_OVH_KENDARAAN', G6: 'K8_OVH_LISENSI', G7: 'K8_OVH_UTIL_OPS',
       G8: 'K8_OVH_ASURANSI_OPS', G9: 'K8_OVH_PELATIHAN', G10: 'K8_OVH_PEML_FASILITAS'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI', 'L1.10.BANK_DASAR': 'GA_BANK'}
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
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
        'PREPAID': x['prepaid'], 'K8_PERS_HABIS': x['pers'], 'K8_ASET_KONTRAK': x['ak_tot'], 'K8_UM_DINAS': x['umd'],
        'K18_ASET_PENGEMBANGAN': x['pengembangan'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'K8_LIAB_MUKA': -x['lk_tot'], 'SALDO_LABA': -x['sl'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'K8_PDPT_JASA': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('disk', sum(v['disk'] for v in rv_)),
        'K8_POT_SLA': acc('sla', sum(v['sla'] for v in rv_)), 'K8_PDPT_ULANG': -acc('ulang', x['tagih_dinas']),
        # revisi 10 (bagian O): K8_HPP = nilai bahan dipakai saja; KAPITALISASI_BIAYA = pengurang biaya SDM (kredit)
        'K8_HPP': acc('bahan', sum(BB[t][(p, m)] for p in P for m in M)), 'KAPITALISASI_BIAYA': -acc('kap', x['kapital']),
        'K8_DINAS': acc('dinas', x['dinas']), 'K8_SUBKON': acc('sub', x['sub']), 'K8_LAIN': acc('blain', x['blain']),
        'K18_BEBAN_AMORT_PENGEMBANGAN': acc('amortdev', x['amort']),
        'IDLE': acc('idle', x['idle']), 'K8_BENCH': acc('bench', x['bench']),
        'JUAL_KHUSUS': acc('khusus', x['jual_khusus']), 'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uh', sum(SD[t][k]['harian'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', x['peny_reg']), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: akun neraca (SALDO_LABA akhir) berjumlah nol; akun laba rugi = -(laba bersih kumulatif) + IDLE + K8_BENCH (bagian O)
    tb_n = sum(F(v) for k_, v in akun.items() if JENIS[k_] in ('aset', 'liabilitas', 'ekuitas'))
    tb_lr = sum(F(v) for k_, v in akun.items() if JENIS[k_] in ('pendapatan', 'beban'))
    assert all(JENIS[k_] in ('aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban') for k_ in akun)
    assert tb_n == 0, (t, float(tb_n))
    assert tb_lr == -acc('_lb', x['lb']) + akun['IDLE'] + akun['K8_BENCH'], (t, float(tb_lr))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KRW = []
def kr(id_, idx, t, v): KRW.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    c_ = CO[t]['_']; x = R[t]; j = JM[t]
    for p in P:
        for r in RR: kr('L3.OPS54.JAM_UNIT_INSPEKSI', ix(p=p, r=r), t, JU[(p, r)])
        kr('L3.OPS54.REVISI_PCT', ix(p=p), t, REVP[p])
    for r in RR:
        kr('L2.E8.JAM_TERSEDIA', ix(r=r), t, TN[t][r]['reg']); kr('L2.E8.JAM_DIBUTUHKAN', ix(r=r), t, j['r'][r]['butuh'])
    for p in P:
        kr('L2.E8.VOL_KERJA_P', ix(p=p), t, VP[t][p]['kerja'])
        for cc in C:
            rr = x['rev'][(p, cc)]
            kr('L2.E8.PDPT_KOTOR', ix(p=p, c=cc), t, rr['kot']); kr('L2.E8.POTONGAN_SLA', ix(p=p, c=cc), t, rr['sla'])
            kr('L2.E8.PDPT_NETO', ix(p=p, c=cc), t, rr['neto'])
        kr('L2.E8.PDPT_TAGIH_DINAS', ix(p=p), t, DL[t][p]['tagih'])
        kr('L2.E8.JAM_ORANG_P', ix(p=p), t, j['jo'][p]); kr('L2.E8.JAM_ALAT_P', ix(p=p), t, j['ja'][p])
        for m in M:
            kr('L2.E8.PAKAI', ix(p=p, m=m), t, PK[t][(p, m)]); kr('L2.E8.BIAYA_BAHAN', ix(p=p, m=m), t, BB[t][(p, m)])
        kr('L2.E8.BIAYA_DINAS', ix(p=p), t, DL[t][p]['dinas']); kr('L2.E8.BIAYA_SUBKON', ix(p=p), t, DL[t][p]['sub'])
        kr('L2.E8.OVH_GERAK', ix(p=p), t, CO[t][p]['ovh_gerak']); kr('L2.E8.OVH_PRODUK', ix(p=p), t, CO[t][p]['ovh'])
        kr('L2.E8.UPAH_PRODUK', ix(p=p), t, CO[t][p]['upah']); kr('L2.E8.HPP', ix(p=p), t, CO[t][p]['hpp'])
    for cc in C:
        k_ = KT[t][cc]
        kr('L2.E8.ASET_BELUM_TAGIH', ix(c=cc), t, k_['ak']); kr('L2.E8.DIAKUI_DARI_MUKA', ix(c=cc), t, k_['diakui'])
        kr('L2.E8.PDPT_MUKA', ix(c=cc), t, k_['lk']); kr('L2.E8.TAGIHAN', ix(c=cc), t, k_['tagihan'])
        kr('L2.E8.IF_DASAR_PPN', ix(c=cc), t, k_['dasar_ppn'])
    for m in M:
        n = INV[t][m]
        kr('L2.E8.BELI_RP', ix(m=m), t, n['beli_rp']); kr('L2.E8.HARGA_RATA', ix(m=m), t, n['avg'])
        kr('L2.E8.SALDO_BAHAN', ix(m=m), t, n['ev'])
    kr('L2.E8.UTIL_PENENTU', '', t, j['upen']); kr('L2.E8.TERSERAP_PCT', '', t, j['serap'])
    kr('L2.E8.UM_DINAS', '', t, x['umd'])
    kr('L2.E8.KAPITAL_PENGEMBANGAN', '', t, DV[t]['kap']); kr('L2.E8.AMORT_PENGEMBANGAN', '', t, DV[t]['amort'])
    kr('L2.E8.SALDO_PENGEMBANGAN', '', t, DV[t]['saldo'])
    kr('L2.E8.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['harian'])
    kr('L2.E8.POOL_SDM_TL', '', t, c_['pool'][G1])
    kr('L2.E8.POOL_PEML_ALAT_GERAK', '', t, c_['gerak'][G4]); kr('L2.E8.POOL_KENDARAAN_GERAK', '', t, c_['gerak'][G5])
    kr('L2.E8.FAKTOR_SERAP', '', t, c_['fs']); kr('L2.E8.IDLE', '', t, c_['idle']); kr('L2.E8.BENCH', '', t, c_['bench'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KRW)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E8.PERMINTAAN', 'L2.E8.TOLAK_UNIT', 'L2.E8.HARGA', 'L2.E8.POTONGAN_SLA_PCT', 'L2.E8.TAGIH_DINAS_PCT',
             'L2.E8.JAM_UNIT', 'L2.E8.ULANG_PCT', 'L2.E8.TUNGGU_PCT', 'L2.E8.JAM_ALAT_UNIT', 'L2.E8.RESEP', 'L2.E8.DINAS_UNIT',
             'L2.E8.TARIF_DINAS', 'L2.E8.PORSI_INTERNAL', 'L2.E8.HARGA_USD', 'L1.9.HC_KHUSUS', 'L1.14.TALANGAN',
             'L1.14.HARI_TAGIH_TALANGAN', 'L1.14.UM_PELANGGAN', 'L1.1.KURS'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in TERLARANG and not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
assert len({(a, b_, c) for a, b_, c, _ in IS}) == len(IS)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for id_, idx, v in SA:
    assert id_ in ps, id_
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
krid = {r[0] for r in KRW}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
angset = {(a[0], a[2]) for a in ang}
nang = {}
for a in ang: nang[a[0]] = nang.get(a[0], 0) + 1
for id_, idx, t, v in KRW:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
from collections import Counter
cnt = Counter(r[0] for r in KRW)
for id_, n_ in cnt.items():
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    want = 3
    for d in dims: want *= nang[d]
    assert n_ == want, (id_, n_, want)
for row in IS + [[r[0], r[1]] for r in SA] + KRW:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KRW), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; akun neraca berjumlah nol dan akun laba rugi cocok dengan laba bersih tiap bulan')
