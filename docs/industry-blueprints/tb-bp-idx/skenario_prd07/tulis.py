# Menulis masukan, kunci.csv, kunci_rinci.csv PRD-07 dari hitung.py (hitung tangan penyusun). DATA REKAAN.
exec(open('/home/claude/skenario_prd07/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E4'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for h in H: ang.append(['h', EN, h, ''])
for s in S: ang.append(['s', EN, s, ''])
for p in P: ang.append(['p', EN, p, ''])
for c in C: ang.append(['c', EN, c, ''])
for m in M: ang.append(['m', EN, m, ''])
for g in G: ang.append(['g', EN, g, ''])
for k in K: ang.append(['k', 'L1', k, ''])
for u in ['PABRIK', 'JUAL', 'UMUM']: ang.append(['u', 'L1', u, ''])
ang.append(['d', 'L1', DEPT, ''])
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
def addd(id_, d, key):
    for k_, v in d.items(): add(id_, key(k_), '*', v)
kh = lambda h: ix(h=h); ks = lambda s: ix(s=s); km = lambda m: ix(m=m); kp = lambda p: ix(p=p); kc = lambda c: ix(c=c)
khm = lambda k_: ix(h=k_[0], m=k_[1]); khp = lambda k_: ix(h=k_[0], p=k_[1]); kpc = lambda k_: ix(p=k_[0], c=k_[1])
add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# C. populasi, pertumbuhan, hasil, pen (lapis 3 mengisi sel engine)
for h in H:
    for i, t in enumerate(T): add('L3.PRD07.PEN_KELOMPOK', ix(h=h), t, PEN[h][i])
for h, vs in MASUK.items(): addt('L3.PRD07.EKOR_MASUK', ix(h=h), vs)
addd('L2.E4.MATI_TIBA_PCT', MATI_TIBA, kh)
addd('L3.PRD07.MORT_BULANAN', MORT, kh); addd('L3.PRD07.CULL_SAKIT', CULL, kh)
for h in H: addt('L3.PRD07.PORSI_JUAL', ix(h=h), PORSI_JUAL[h]); addt('L2.E4.PORSI_BULAN', ix(h=h), PORSI_BULAN[h])
addd('L3.PRD07.PORSI_LAKTASI', PORSI_LAKTASI, kh)
addd('L3.PRD07.UMUR_MASUK_HARI', UMUR_MASUK, kh); addd('L3.PRD07.BOBOT_KIRIM', BOBOT_KIRIM, kh)
addd('L3.PRD07.SUSUT_PERJALANAN', SUSUT_JALAN, kh); addd('L3.PRD07.ADG_KG', ADG, kh)
addd('L3.PRD07.LITER_EKOR_LAKTASI', LITER, kh); addd('L3.PRD07.BERAT_LITER', BERAT_LITER, kh)
addd('L3.PRD07.JML_PEN', JML_PEN, ks); addd('L3.PRD07.KAP_PEN', KAP_PEN, ks); addd('L3.PRD07.HARI_KOSONG_PEN', HARI_KOSONG, ks)
addd('L2.E4.ORANG_PER_KANDANG', ORANG_PEN, ks); addd('L2.E4.JAM_ORANG_HARI', JAM_ORANG_HARI, ks)
add('L2.E4.HC_HARIAN', '', '*', HC_HARIAN)
addd('L3.PRD07.JAM_ORANG_EKOR_HARI_L3', JO, kh)
addt('L2.E4.KAP_NORMAL', '', KAPN)
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
addd('L3.PRD07.UPAH_EKOR_HARI_TARIF', TARIF_BORONG, ks)
addd('L3.PRD07.LUAS_PEN_KELOMPOK', LUAS, kh)
# D. bahan dan pembelian ternak
addd('L3.PRD07.BK_EKOR_HARI', BK, kh); addd('L3.PRD07.PORSI_RANSUM', RANSUM, khm); addd('L3.PRD07.FAKTOR_SEGAR', SEGAR, km)
addd('L3.PRD07.OBAT_EKOR_HARI', OBAT, khm); addd('L3.PRD07.DOSIS_KARANTINA', DOSIS, khm)
addd('L2.E4.SELISIH_PAKAI', SELISIH, km); addd('L2.E4.TANDA_PAKAN', TANDA_PAKAN, km)
for m in M: addt('L2.E4.HARGA_LOKAL', ix(m=m), HARGA_BAHAN[m])
addd('L2.E4.DIO_BAHAN', DIO_BAHAN, km)
addd('L3.PRD07.HARGA_BAKALAN_KG', HARGA_BAKALAN, kh)
# E. pool, aset biologis, persediaan hasil
add('L2.E4.PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(POOL_ID[g], '', '*', v)
addt('L2.E4.POOL_LISTRIK_TARIF', '', TARIF_LISTRIK); addt('L2.E4.POOL_SANITASI_TARIF', '', TARIF_SANITASI)
addd('L2.E4.POOL_VAR_PCT', POOL_VAR, lambda g: ix(g=g))
addd('L3.PRD07.PORSI_KAPITAL_FASE', PORSI_KAPITAL, kh); addd('L3.PRD07.UMUR_AFKIR_INDUK', UMUR_AFKIR, kh)
addd('L2.E4.HARGA_WAJAR', HARGA_WAJAR, kh); addd('L2.E4.BIAYA_JUAL_NW', BIAYA_JUAL_NW, kh); addd('L2.E4.PORSI_NW', PORSI_NW, kh)
addd('L2.E4.TARIF_PLASMA', TARIF_PLASMA, kh); add('L2.E4.HARI_BAYAR_PLASMA', '', '*', HARI_PLASMA)
addd('L3.PRD07.BAURAN_MUTU', BAURAN_MUTU, khp); addd('L3.PRD07.BAURAN_JUAL', BAURAN_JUAL, khp)
add('L3.PRD07.PERSEN_KARKAS', '', '*', PERSEN_KARKAS)
addd('L2.E4.DIO_STOK', DIO_STOK, kp); addd('L2.E4.SUSUT_PCT', SUSUT_STOK, kp)
addd('L2.E4.PORSI_AFKIR_JUAL', PORSI_AFKIR_JUAL, kh); addd('L2.E4.HARGA_AFKIR', HARGA_AFKIR, kh)
# B. penjualan
addd('L2.E4.PORSI_KANAL', PORSI_KANAL, kpc); addd('L3.PRD07.HARGA_KG_TERNAK', HARGA_KG, kpc)
addd('L3.PRD07.HARGA_LITER_MUTU', HARGA_LITER, kpc)
addd('L2.E4.DISKON_PCT', DISKON, kpc); addd('L2.E4.KLAIM_PCT', KLAIM, kpc); addd('L2.E4.RETUR_PCT', RETUR, kpc)
for c, vs in BEBAN_JUAL_LAIN.items():
    for i, t in enumerate(T):
        if vs[i]: add('L2.E4.BEBAN_JUAL_LAIN', ix(c=c), t, vs[i])
addd('L1.8.KIRIM_UNIT', KIRIM_UNIT, kc); addd('L1.8.KOMISI_PCT', KOMISI, kc)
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
for t, v in PESANGON.items(): add('L1.9.BAYAR_PESANGON', '', t, v)
for t, v in UKUR_ULANG.items(): add('L1.9.UKUR_ULANG', '', t, v)
for id_, v in GA.items(): add(id_, ix(d=DEPT), '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, BIAYA_BERSAMA)
add('L1.18.PORSI_ENTITAS', '', '*', PORSI_ENTITAS)
add('L1.8.PROMOSI_DASAR', '', '*', PROMOSI)
for c, v in LISTING.items():
    for t in T: add('L1.8.LISTING', ix(c=c), t, v)
for c in C:
    if c in CKPN_PCT: add('L1.14.CKPN_PCT', ix(c=c), '*', CKPN_PCT[c])
    add('L1.14.DSO', ix(c=c), '*', DSO[c])
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
for c, vs in UM_PELANGGAN.items():
    for i, t in enumerate(T): add('L1.14.UM_PELANGGAN', ix(c=c), t, vs[i])
for i, t in enumerate(T): add('L1.14.UM_PEMASOK', '', t, UM_PEMASOK[i])
for a_ in A:
    tuj, umur_, sisa, tgl, h0, ak0 = AS[a_]
    add('L1.11.TUJUAN', ix(a=a_), '*', tuj); add('L1.11.UMUR', ix(a=a_), '*', umur_)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a_), '*', sisa)
    if tgl:
        add('L1.11.TGL', ix(a=a_), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a_), '*', h0); add('L1.11.AKUM_AWAL', ix(a=a_), '*', ak0)
for (a_, t), v in CAPEX.items(): add('L1.11.CAPEX', ix(a=a_), t, v)
for a_, t in SIAP.items(): add('L1.11.BULAN_SIAP', ix(a=a_), '*', t)
for a_, t in LEPAS.items(): add('L1.11.BULAN_LEPAS', ix(a=a_), '*', t)
for (a_, t), v in HASIL.items(): add('L1.11.HASIL_JUAL', ix(a=a_), t, v)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', SEWA_TUJUAN); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', SEWA_MULAI)
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', SEWA_MASA); add('L1.12.DISKONTO', ix(l=SEWA), '*', SEWA_DISK)
for t in T:
    if mi(t) >= mi(SEWA_MULAI): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, SEWA_BAYAR)
for t, v in PREPAID_BAYAR.items(): add('L1.12.PREPAID_BAYAR', '', t, v)
add('L1.12.MASA_MANFAAT', '', '*', MASA_MANFAAT)
for t, v in PROVISI_BEBAN.items(): add('L1.12.PROVISI_BEBAN', '', t, v)
for t, v in PROVISI_PAKAI.items(): add('L1.12.PROVISI_PAKAI', '', t, v)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
for f_ in FAS: add('L1.12.BUNGA_PCT', ix(f=f_), '*', BUNGA[f_])
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, ANGSURAN)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', PLAFON); add('L1.12.KAS_MIN', '', '*', KAS_MIN)
add('L1.13.TARIF_PPN', '', '*', TPPN)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', PKENA[c])
add('L1.13.PORSI_PPN_MASUKAN', '', '*', PMASUK); add('L1.13.TARIF_PPH', '', '*', TPPH)
for i, t in enumerate(T):
    add('L1.13.KOREKSI', '', t, KOREKSI); add('L1.13.PPH25', '', t, PPH25); add('L1.15.PDPT_BUNGA', '', t, PDPT_BUNGA)
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, PT_SALDO[i])
for t, v in LAIN_LAIN.items(): add('L1.15.LAIN_LAIN', '', t, v)
for t, v in SETOR_MODAL.items(): add('L1.13.SETOR_MODAL', '', t, v)
for t, v in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for h in H:
    sa('L2.E4.POP', ix(h=h), O['pop'][h]); sa('L2.E4.MASUK_KUM', ix(h=h), O['masuk_kum'][h])
    sa('L2.E4.UMUR', ix(h=h), O['umur'][h]); sa('L2.E4.BOBOT', ix(h=h), O['bobot'][h])
    sa('L2.E4.KG_HIDUP', ix(h=h), O['pop'][h] * O['bobot'][h])
    sa('L2.E4.BIO_BIAYA', ix(h=h), O['bio'][h]); sa('L2.E4.ADJ_NW', ix(h=h), O['adj'][h])
for m in M: sa('L2.E4.STOK_UNIT', ix(m=m), O['stok_b'][m]); sa('L2.E4.SALDO_BAHAN', ix(m=m), O['saldo_b'][m])
for p in P: sa('L2.E4.STOK_KG', ix(p=p), O['stok_p'][p]); sa('L2.E4.SALDO_HASIL', ix(p=p), O['saldo_p'][p])
sa('L2.E4.UTANG_PLASMA', '', O['plasma'])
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
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
    ('PERS_BAHAN', sum(O['saldo_b'].values())), ('PERS_PANEN', sum(O['saldo_p'].values())),
    ('ASET_BIO_BIAYA', sum(O['bio'].values())), ('ASET_BIO_NW', sum(O['adj'].values())),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('UM_JUAL', -sum(O['um_pelanggan'].values())),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']), ('UTANG_PLASMA', -O['plasma']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E4.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E4.SALDO_HASIL': 'PERS_PANEN', 'L2.E4.BIO_BIAYA': 'ASET_BIO_BIAYA', 'L2.E4.ADJ_NW': 'ASET_BIO_NW',
         'L2.E4.UTANG_PLASMA': 'UTANG_PLASMA',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANTITAS = {'L2.E4.POP', 'L2.E4.MASUK_KUM', 'L2.E4.UMUR', 'L2.E4.BOBOT', 'L2.E4.KG_HIDUP', 'L2.E4.STOK_UNIT', 'L2.E4.STOK_KG'}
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
OVH_AK = {'listrik dan air kandang': 'OVH_T_LISTRIK', 'pemeliharaan kandang': 'OVH_T_PEML_KDG',
          'sanitasi dan biosekuriti': 'OVH_T_SANITASI', 'rumah tangga farm': 'OVH_T_RT_FARM',
          'laboratorium kesehatan': 'OVH_T_LAB_KESEHATAN', 'asuransi ternak': 'OVH_T_ASURANSI_TERNAK'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL',
       'L1.10.TI_DASAR': 'GA_TI'}
NERACA = ['KAS', 'PIUTANG', 'CKPN', 'UM_BELI', 'PREPAID', 'PERS_BAHAN', 'PERS_PANEN', 'ASET_BIO_BIAYA', 'ASET_BIO_NW', 'ASET_TETAP',
          'AKUM', 'ADP', 'ROU', 'ASET_PAJAK_TANGGUHAN', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'AKRUAL', 'UTANG_THR', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_BONUS', 'LIAB_IMBALAN', 'LIAB_SEWA', 'UTANG_BANK', 'PROVISI', 'UTANG_PLASMA', 'UTANG_PPN',
          'PPN_MASUK', 'UTANG_PPH', 'PPH25', 'MODAL', 'AKUM_OCI']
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
        'PREPAID': x['prepaid'], 'PERS_BAHAN': x['pers_bahan'], 'PERS_PANEN': x['pers_hasil'],
        'ASET_BIO_BIAYA': x['bio_biaya'], 'ASET_BIO_NW': x['bio_adj'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': -sum(x['ump'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'UTANG_PLASMA': -x['plasma'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', PPH25), 'MODAL': -x['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJUALAN': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'KLAIM': acc('kl', sum(v['kl'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'PDPT_SAMPINGAN': -acc('afkir', x['afkir']),
        'HPP': acc('hpp_p', x['hpp_p']), 'IDLE': acc('idle', x['idle']), 'BEBAN_DEPLESI': acc('mati', x['kematian']),
        'SUSUT_PERS': acc('susut', x['susut']), 'UNTUNG_NW': -acc('nw', x['ubah_nw']),
        'KIRIM': acc('kirim', x['kirim']), 'KOMISI': acc('komisi', x['komisi']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'GAJI_POKOK': acc('gaji', sum(SD[t][k]['gaji'] for k in K)), 'UPAH_HARIAN': acc('uhb', sum(SD[t][k]['upah_hb'] for k in K)),
        'THR': acc('thr', sum(SD[t][k]['thr'] for k in K)), 'BONUS': acc('bon', sum(SD[t][k]['bon'] for k in K)),
        'BPJS_KES': acc('kes', sum(SD[t][k]['kes'] for k in K)), 'BPJS_JHT': acc('jht', sum(SD[t][k]['jht'] for k in K)),
        'BPJS_JKK': acc('jkk', sum(SD[t][k]['jkk'] for k in K)), 'BPJS_JKM': acc('jkm', sum(SD[t][k]['jkm'] for k in K)),
        'BPJS_JP': acc('jp', sum(SD[t][k]['jp'] for k in K)), 'IMBALAN': acc('imb', IMBAL),
        'PROMOSI': acc('promosi', x['promosi']), 'LISTING': acc('listing', x['listing']), 'CKPN_BEBAN': acc('bck', x['bck']),
        'PENY': acc('peny', sum(FA[t][a_]['peny'] for a_ in A)), 'PENY_ROU': acc('peny_rou', LS[t]['peny']),
        'BUNGA_SEWA': acc('bsewa', LS[t]['bunga']), 'BUNGA_BANK': acc('bbank', x['bunga_ki'] + x['bunga_rk']),
        'PDPT_BUNGA': -acc('pbunga', PDPT_BUNGA), 'LABA_JUAL_ASET': -acc('lepas', x['laba_lepas']),
        'LAIN_LAIN': -acc('lain', LAIN_LAIN.get(t, 0)), 'PROVISI_BEBAN': acc('provb', x['prov_b']),
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH_AK.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    # revisi 11 (bagian O): pengurang beban, kredit = negatif, kumulatif sejak Januari
    assert sum(biaya_diserap(t)) == biaya_diserap_uji(t), t
    akun['BIAYA_DISERAP'] = -acc('diserap', sum(biaya_diserap(t)))
    # kontrol TB revisi 11 (bagian O), pecahan penuh; jenis akun dari AKUN-TB.csv, SALDO_LABA (tidak ditulis) diambil dari pos laporan
    jns = {r_['kunci']: r_['jenis'] for r_ in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    assert {jns[k_] for k_ in akun} <= {'aset', 'liabilitas', 'ekuitas', 'pendapatan', 'beban'}
    s_ner = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('aset', 'liabilitas', 'ekuitas')) - x['sl']
    s_lr = sum(F(x_) for k_, x_ in akun.items() if jns[k_] in ('pendapatan', 'beban'))
    LB_KUM = globals().get('LB_KUM', F(0)) + F(x['lb'])
    assert s_ner == 0, (t, 'neraca', float(s_ner))
    assert s_lr == -LB_KUM + akun['IDLE'], (t, 'laba rugi', float(s_lr + LB_KUM - akun['IDLE']))
    print('kontrol TB', t, '| neraca', float(s_ner), '| laba rugi', rnd(s_lr), '= -laba kumulatif', rnd(-LB_KUM), '+ IDLE', rnd(akun['IDLE']), '| BIAYA_DISERAP', rnd(akun['BIAYA_DISERAP']))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang neraca saldo menurut FUNGSI: akun neraca + laba rugi kumulatif menurut pos laporan + saldo laba awal - dividen = 0.
    # (Baris AKUN laba rugi menurut SIFAT diuji terpisah di kontrol TB revisi 11, sesudah ada BIAYA_DISERAP.)
    lr = acc('f_lr', -x['pend'] + x['hpp'] + x['bj'] + x['bu'] - x['lain'] + x['keu'] + x['pph'] + x['b_pt'])
    tb = sum(F(akun[k_]) for k_ in NERACA) + lr - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
    # uji silang kedua, menurut SIFAT: biaya farm menurut sifat = yang masuk biaya kelompok + beban menganggur
    sifat_farm = (sum(BHN[t][m]['dipakai'] for m in M) + sum(SD[t][k]['tot'] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
                  + peny_tuj(t, 'PABRIK') + x['pool_tunai'])
    assert sifat_farm == sum(CO[t][h]['biaya'] for h in H) + x['idle'], t
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for h in H:
        q = POPL[t][h]; b_ = BIO[t][h]; c = CO[t][h]
        for id_, v in (('POP', q['pop']), ('PANEN', q['panen']), ('EKOR_HARI', q['eh']), ('UMUR', q['umur']), ('BOBOT', q['bobot']),
                       ('PANEN_KG', q['panen_kg']), ('HASIL_KG', q['hasil_kg']), ('OVH_GERAK', c['ovh_gerak']), ('OVH_H', c['ovh']),
                       ('UPAH_H', c['upah']), ('BELI_MASUK', b_['beli']), ('KAPITAL', c['kapital']), ('BIAYA_EKOR', b_['per_ekor']),
                       ('KEMATIAN_RP', b_['kematian']), ('PANEN_RP', b_['panen_rp']), ('AMORT', b_['amort']), ('BIO_BIAYA', b_['bio']),
                       ('ADJ_NW', b_['adj']), ('UBAH_NW', b_['ubah']), ('BIAYA_PLASMA', b_['plasma']), ('PDPT_AFKIR', AFK[t][h])):
            kr('L2.E4.' + id_, ix(h=h), t, v)
        for m in M: kr('L2.E4.PAKAI', ix(h=h, m=m), t, USE[t][(h, m)]['ren'])
    kr('L2.E4.UTIL_RATA', '', t, cap['util'])
    for s in S: kr('L2.E4.JAM_KURANG', ix(s=s), t, cap['kurang'][s])
    for m in M:
        v = BHN[t][m]
        kr('L2.E4.STOK_TARGET', ix(m=m), t, v['target']); kr('L2.E4.BELI_RP', ix(m=m), t, v['beli_rp'])
        kr('L2.E4.HARGA_RATA', ix(m=m), t, v['avg']); kr('L2.E4.SALDO_BAHAN', ix(m=m), t, v['ev'])
    kr('L2.E4.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E4.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik dan air kandang'])
    kr('L2.E4.POOL_SANITASI_GERAK', '', t, c_['gerak']['sanitasi dan biosekuriti'])
    kr('L2.E4.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E4.IDLE', '', t, c_['idle'])
    for p in P:
        v = HSL[t][p]
        kr('L2.E4.PROD_KG_P', ix(p=p), t, v['prod']); kr('L2.E4.BIAYA_MASUK_P', ix(p=p), t, v['masuk_rp'])
        kr('L2.E4.JUAL_P', ix(p=p), t, v['jual']); kr('L2.E4.HPP_KG', ix(p=p), t, v['avg']); kr('L2.E4.HPP', ix(p=p), t, v['hpp'])
        kr('L2.E4.SALDO_HASIL', ix(p=p), t, v['ev'])
        for c in C: kr('L2.E4.PDPT_NETO', ix(p=p, c=c), t, x['rev'][(p, c)]['neto'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E4.HARGA', 'L2.E4.KANDANG_H', 'L2.E4.MASUK', 'L2.E4.MORT_PCT', 'L2.E4.CULL_PCT', 'L2.E4.PORSI_PANEN',
             'L2.E4.PORSI_PRODUKTIF', 'L2.E4.UMUR_MASUK', 'L2.E4.BOBOT_MASUK', 'L2.E4.ADG', 'L2.E4.HASIL_EKOR_HARI',
             'L2.E4.BERAT_HASIL', 'L2.E4.JML_KANDANG', 'L2.E4.KAP_EKOR', 'L2.E4.HARI_KOSONG', 'L2.E4.JAM_ORANG_EKOR_HARI',
             'L2.E4.KONS_EKOR_HARI', 'L2.E4.DOSIS_MASUK', 'L2.E4.HARGA_MASUK', 'L2.E4.LUAS_H', 'L2.E4.PORSI_KAPITAL',
             'L2.E4.UMUR_AFKIR', 'L2.E4.BAURAN_HASIL', 'L2.E4.BAURAN_PANEN', 'L2.E4.TARIF_UPAH_EKOR', 'L2.E4.SUSUT_PROSES',
             'L2.E4.PORSI_INTERNAL', 'L2.E4.HARGA_USD', 'L1.9.HC_KHUSUS'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in TERLARANG and not id_.startswith('L1.17.'), id_
    assert not di[id_]['masuk_ke'] or id_.startswith('L3.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
assert len({(a, b_, c) for a, b_, c, _ in IS}) == len(IS)
# setiap sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung
diisi_l3 = {r['masuk_ke'] for r in di.values() if r['masuk_ke']}
assert not ({r[0] for r in IS} & diisi_l3), {r[0] for r in IS} & diisi_l3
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
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
assert len({(a, b_, c) for a, b_, c, _ in KR}) == len(KR)
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA] + KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
for r in IS:
    if r[0] == 'L3.PRD07.PEN_KELOMPOK': assert r[3] in S
chk = periksa()
bad = [(t, n, float(v)) for t, n, v in chk if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(chk), 'butir, semua nol; neraca saldo menurut fungsi nol tiap bulan; biaya farm menurut sifat = biaya kelompok + menganggur')
