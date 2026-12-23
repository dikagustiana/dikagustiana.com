# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-31 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops31/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E1'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for p in P: ang.append(['p', EN, p, ''])
for c in C: ang.append(['c', EN, c, ''])
for r in RR: ang.append(['r', EN, r, ''])
for s in S: ang.append(['s', EN, s, f'L2.E1.BASIS_UPAH={BASIS[s]}'])
for v in V: ang.append(['v', EN, v, ''])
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
add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. penjualan (lapis 3 mengisi sel engine)
for (p, c), vs in MINTA.items():
    for i, t in enumerate(T): add('L3.OPS31.PERMINTAAN_PCS', ix(p=p, c=c), t, vs[i])
for (p, c), v in TEPAT.items(): add('L3.OPS31.ALOKASI_TEPAT_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in HDAFTAR.items(): add('L3.OPS31.HARGA_DAFTAR', ix(p=p, c=c), '*', v)
for (p, c), v in MARKDOWN.items(): add('L3.OPS31.MARKDOWN_RATE', ix(p=p, c=c), '*', v)
for c, v in MARGIN_DS.items(): add('L3.OPS31.MARGIN_DS_PCT', ix(c=c), '*', v)
for (p, c), v in PROMO.items(): add('L2.E1.PROMO_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in RETUR.items(): add('L3.OPS31.RETUR_ONLINE_PCT', ix(p=p, c=c), '*', v)
for p in P: add('L3.OPS31.LAYAK_RETUR_ONLINE', ix(p=p), '*', LAYAK[p])
for c, v in KOMISI_MP.items(): add('L3.OPS31.KOMISI_MARKETPLACE', ix(c=c), '*', v)
for c, v in SUBSIDI.items(): add('L3.OPS31.ONGKIR_SUBSIDI_UNIT', ix(c=c), '*', v)
for c, v in COUNTER.items(): add('L3.OPS31.JUMLAH_COUNTER', ix(c=c), '*', v)
for c, v in SPG.items(): add('L3.OPS31.SPG_PER_COUNTER', ix(c=c), '*', v)
# pengiriman
for c in C:
    add('L2.E1.UKURAN_DROP', ix(c=c), '*', UKURAN_DROP[c]); add('L2.E1.DROP_TRIP', ix(c=c), '*', DROP_TRIP[c])
    add('L2.E1.KAP_MUAT', ix(c=c), '*', KAP_MUAT[c])
for nm, d in (('PORSI_SENDIRI', PORSI_SENDIRI), ('KM_TRIP', KM_TRIP), ('LITER_KM', LITER_KM), ('PERAWATAN_KM', PERAWATAN_KM),
              ('TOL_TRIP', TOL_TRIP), ('TARIF_ANGKUT', TARIF_ANGKUT)):
    for c, v in d.items(): add('L2.E1.' + nm, ix(c=c), '*', v)
add('L2.E1.HARGA_BBM', '', '*', HARGA_BBM)
# C. kapasitas
for s in S:
    add('L2.E1.SHIFT', ix(s=s), '*', SHIFT[s]); add('L2.E1.JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s]); add('L2.E1.LINI', ix(s=s), '*', LINI[s])
    add('L2.E1.KAP_JAM', ix(s=s), '*', KAP_JAM[s]); add('L2.E1.ORANG_PER_LINI', ix(s=s), '*', ORANG_LINI[s])
    add('L2.E1.BASIS_UPAH', ix(s=s), '*', BASIS[s])
for nm, d in (('HENTI_PCT', HENTI), ('BOBOT_MASUK', BOBOT_MASUK), ('BOBOT_KELUAR', BOBOT_KELUAR), ('BOBOT_RETUR', BOBOT_RETUR),
              ('TARIF_BORONG', TARIF_BORONG)):
    for s, v in d.items(): add('L2.E1.' + nm, ix(s=s), '*', v)
for (p, s), v in JM.items(): add('L2.E1.JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for (p, s), v in JO.items(): add('L2.E1.JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add('L2.E1.HC_HARIAN', '', '*', HC_HARIAN)
for p in P: add('L2.E1.RUANG_UNIT', ix(p=p), '*', RUANG_UNIT[p])
add('L2.E1.KAP_RUANG', '', '*', KAP_RUANG); add('L2.E1.KAP_NORMAL', '', '*', KAPN)
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
# D. pembelian, prinsipal, persediaan
for p in P:
    addt('L3.OPS31.LEAD_TIME_PRINSIPAL', ix(p=p), LEAD[p]); addt('L3.OPS31.SIKLUS_PESAN_SKU', ix(p=p), SIKLUS[p])
    addt('L3.OPS31.HARI_PENGAMAN_DASAR', ix(p=p), PENGAMAN_DASAR[p]); addt('L3.OPS31.HARI_STOK_TAMBAH', ix(p=p), STOK_TAMBAH[p])
    add('L3.OPS31.RUSAK_TERIMA_PCT', ix(p=p), '*', RUSAK_TERIMA[p]); add('L3.OPS31.KURANG_TERIMA_PCT', ix(p=p), '*', KURANG_TERIMA[p])
    add('L3.OPS31.SELISIH_OPNAME_PCT', ix(p=p), '*', OPNAME[p]); add('L2.E1.HAPUS_PCT', ix(p=p), '*', HAPUS[p])
    addt('L3.OPS31.HARGA_BELI_VENDOR', ix(p=p), HBELI[p]); add('L3.OPS31.ONGKOS_KIRIM_MASUK', ix(p=p), '*', ONGKOS_MASUK[p])
    add('L3.OPS31.PORSI_TRANSFER', ix(p=p), '*', PORSI_TRANSFER[p]); add('L3.OPS31.ONGKOS_TRANSFER', ix(p=p), '*', ONGKOS_TRANSFER[p])
    for r in RR: add('L2.E1.PORSI_PRINSIPAL', ix(p=p, r=r), '*', PORSI_PR[(p, r)])
    addt('L2.E1.PP_UNIT', ix(p=p), PP_UNIT[p])
    add('L2.E1.INSENTIF_UNIT', ix(p=p), '*', INSENTIF[p]); add('L2.E1.KLAIM_RUSAK_PCT', ix(p=p), '*', KLAIM_RUSAK[p])
    add('L2.E1.USANG_PCT', ix(p=p), '*', USANG[p]); add('L3.OPS31.NRV_POTONGAN', ix(p=p), '*', NRV[p])
    add('L2.E1.PORSI_DIBIAYAI', ix(p=p), '*', DIBIAYAI[p]); add('L2.E1.LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for r in RR:
    add('L2.E1.RABAT_BELI_PCT', ix(r=r), '*', RABAT[r]); add('L2.E1.TOLAK_PCT', ix(r=r), '*', TOLAK[r])
    add('L2.E1.HARI_TAGIH_KLAIM', ix(r=r), '*', HARI_KLAIM[r])
    for i, t in enumerate(T): add('L3.OPS31.UANG_MUKA_VENDOR', ix(r=r), t, UM_VENDOR[r][i])
add('L2.E1.BUNGA_STOK_PCT', '', '*', BUNGA_STOK)
# E. pool
add('L2.E1.PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(POOL_ID[g], '', '*', v)
for g, v in POOL_TARIF.items(): add(POOL_TARIF_ID[g], '', '*', v)
for g, v in POOL_VAR.items(): add('L2.E1.POOL_VAR_PCT', ix(g=g), '*', v)
# lapis umum
for k in K:
    add('L1.9.HC_DASAR', ix(k=k), '*', HC_DASAR[k]); add('L1.9.GAJI_POKOK', ix(k=k), '*', GP[k]); add('L1.9.TUNJANGAN', ix(k=k), '*', TJ[k])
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
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    add('L1.11.TUJUAN', ix(a=a_), '*', tuj); add('L1.11.UMUR', ix(a=a_), '*', umur)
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
for t, v in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P:
    sa('L2.E1.STOK_UNIT', ix(p=p), O['stok'][p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), O['dagang'][p])
    sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), O['penyisihan'][p])
for r in RR: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), O['piut_pr'][r]); sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L2.E1.SALDO_PEMBIAYAAN', '', O['pembiayaan'])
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
    ('PERS_DAGANG', sum(O['dagang'].values())), ('PENYISIHAN_PERS', -sum(O['penyisihan'].values())),
    ('PIUTANG_PRINSIPAL', sum(O['piut_pr'].values())), ('UM_PRINSIPAL', sum(O['um_pr'].values())),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('UM_JUAL', -sum(O['um_pelanggan'].values())),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']), ('UTANG_PEMBIAYAAN', -O['pembiayaan']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG',
         'L2.E1.PENYISIHAN_SALDO': 'PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL',
         'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)
for id_, idx, v in SA:
    assert id_ in mapsa or F(v) == 0 or id_ == 'L2.E1.STOK_UNIT', id_

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
GDG = {'listrik': 'GDG_LISTRIK', 'air dan utilitas': 'GDG_AIR', 'pemeliharaan alat': 'GDG_PEML_ALAT',
       'pemeliharaan bangunan': 'GDG_PEML_BANG', 'keamanan dan kebersihan': 'GDG_KEAMANAN', 'mutu dan opname': 'GDG_MUTU',
       'asuransi persediaan': 'GDG_ASURANSI'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.TI_DASAR': 'GA_TI'}
for i, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_pt'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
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
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph'])), 'PPH25': acc('pph25', PPH25), 'MODAL': -O['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PENJ_DAGANG': -acc('kot', sum(v['kot'] for v in rv_)), 'POTONGAN': acc('pot', sum(v['pot'] for v in rv_)),
        'PROMO_RAFAKSI': acc('promo', sum(v['promo'] for v in rv_)), 'RETUR': acc('ret', sum(v['ret'] for v in rv_)),
        'HPP': acc('hpp_b', x['hpp_b']), 'IDLE': acc('idle', x['idle']), 'AFKIR': acc('hapus', x['hapus']),
        'RUSAK_RETUR': acc('rusak', x['rusak']), 'SUSUT_SELISIH': acc('susut', x['susut']), 'BEBAN_NRV': acc('nrv', x['b_nrv']),
        'BEBAN_KLAIM_TOLAK': acc('tolak', x['tolak']),
        'PENGURANG_PRINSIPAL': -acc('pengurang', x['insentif'] + x['klaim_rusak']),
        'KIRIM_BBM': acc('bbm', sum(SHIP[t][c]['bbm'] for c in C)), 'KIRIM_PERAWATAN': acc('rawat', sum(SHIP[t][c]['rawat'] for c in C)),
        'KIRIM_TOL': acc('tol', sum(SHIP[t][c]['tol'] for c in C)), 'KIRIM_JASA': acc('jasa', sum(SHIP[t][c]['jasa'] for c in C)),
        'BIAYA_SALURAN': acc('saluran', x['saluran']), 'JUAL_KHUSUS': acc('khusus', x['khusus']),
        'BEBAN_BUNGA_STOK': acc('bstok', x['bunga_stok']),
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
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PP[t]['amort'])}
    for g_, ak in GDG.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, x['ga'][id_])
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    # AKUN:IDLE dikeluarkan dari uji ini: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat (gaji, penyusutan, GDG_*)
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']; x = R[t]
    for p in P:
        for c in C:
            v = x['rev'][(p, c)]
            kr('L2.E1.VOL_JUAL_BP', ix(p=p, c=c), t, v['v']); kr('L2.E1.PDPT_KOTOR', ix(p=p, c=c), t, v['kot'])
            kr('L2.E1.DISKON', ix(p=p, c=c), t, v['pot']); kr('L2.E1.RETUR', ix(p=p, c=c), t, v['ret'])
            kr('L2.E1.PDPT_NETO', ix(p=p, c=c), t, v['neto'])
    for c in C:
        kr('L2.E1.BIAYA_SALURAN', ix(c=c), t, SHIP[t][c]['saluran']); kr('L2.E1.TRIP', ix(c=c), t, SHIP[t][c]['trip'])
        kr('L2.E1.BIAYA_KIRIM', ix(c=c), t, SHIP[t][c]['kirim'])
    for p in P:
        for s in S: kr('L2.E1.UNIT_AKTIVITAS', ix(p=p, s=s), t, cap['ua'][(p, s)])
    for s in S:
        kr('L2.E1.JAM_TERSEDIA', ix(s=s), t, cap['avail'][s]); kr('L2.E1.JAM_MESIN', ix(s=s), t, cap['jm_s'][s])
        kr('L2.E1.UTILISASI', ix(s=s), t, cap['util'][s])
    kr('L2.E1.UTIL_RUANG', '', t, cap['util_ruang'])
    for p in P:
        v = INV[t][p]
        kr('L2.E1.STOK_TARGET', ix(p=p), t, v['target']); kr('L2.E1.BELI_UNIT', ix(p=p), t, v['beli'])
        kr('L2.E1.STOK_UNIT', ix(p=p), t, v['akhir']); kr('L2.E1.HARGA_BELI', ix(p=p), t, v['hp'])
        kr('L2.E1.BELI_RP', ix(p=p), t, v['beli_rp']); kr('L2.E1.RABAT_BELI_RP', ix(p=p), t, v['rabat'])
        kr('L2.E1.HPP_UNIT', ix(p=p), t, v['avg']); kr('L2.E1.HPP_BARANG', ix(p=p), t, v['hpp'])
        kr('L2.E1.SALDO_DAGANG', ix(p=p), t, v['ev']); kr('L2.E1.PENYISIHAN_SALDO', ix(p=p), t, v['pen'])
    for r in RR:
        kr('L2.E1.KLAIM_TERHITUNG', ix(r=r), t, PRN[t][r]['terhitung']); kr('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), t, PRN[t][r]['piut'])
    kr('L2.E1.SALDO_PEMBIAYAAN', '', t, FIN[t]['saldo'])
    kr('L2.E1.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E1.POOL_LISTRIK_GERAK', '', t, c_['gerak']['listrik']); kr('L2.E1.POOL_PEML_ALAT_GERAK', '', t, c_['gerak']['pemeliharaan alat'])
    kr('L2.E1.FAKTOR_SERAP', '', t, cap['fs']); kr('L2.E1.IDLE', '', t, c_['idle'])
    for p in P:
        c = CO[t][p]
        kr('L2.E1.OVH_GERAK', ix(p=p), t, c['ovh_gerak']); kr('L2.E1.OVH_PRODUK', ix(p=p), t, c['ovh'])
        kr('L2.E1.UPAH_PRODUK', ix(p=p), t, c['upah']); kr('L2.E1.BIAYA_LAYAN', ix(p=p), t, c['layan'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E1.VOL_PESAN', 'L2.E1.PEMENUHAN', 'L2.E1.HARGA', 'L2.E1.DISKON_PCT', 'L2.E1.RETUR_PCT', 'L2.E1.LAYAK_PCT',
             'L2.E1.KOMISI_SALURAN_PCT', 'L2.E1.BEBAN_JUAL_LAIN', 'L1.9.HC_KHUSUS', 'L2.E1.SUSUT_PCT', 'L2.E1.LEAD_TIME',
             'L2.E1.SIKLUS_PESAN', 'L2.E1.PENGAMAN', 'L2.E1.SELISIH_TERIMA_PCT', 'L2.E1.HARGA_LOKAL', 'L2.E1.ONGKOS_MASUK',
             'L2.E1.BIAYA_MASUK_UNIT', 'L2.E1.NRV_POTONG_PCT', 'L2.E1.UM_PRINSIPAL', 'L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT'}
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
krid = {r[0] for r in KR}
assert krid == set(prr), (set(prr) - krid, krid - set(prr))
for id_, idx, t, v in KR:
    dims = [d for d in prr[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA] + KR:
    if row[1]:
        for kv in row[1].split('|'):
            d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
