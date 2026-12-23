# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-40 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops40/hitung.py').read().split("if __name__ == '__main__':")[0])
import os, hashlib
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E5'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for tp in TP: ang.append(['t', EN, tp, f'L2.E5.BASIS_UPAH={BASIS[tp]}'])
for c in C: ang.append(['c', EN, c, ''])
for q in Q: ang.append(['q', EN, q, ''])
for m in M: ang.append(['m', EN, m, ''])
for j in J: ang.append(['j', EN, j, ''])
for g in G: ang.append(['g', EN, g, ''])
for k in K: ang.append(['k', 'L1', k, ''])
for u in ['PABRIK', 'JUAL', 'UMUM']: ang.append(['u', 'L1', u, ''])
ang.append(['d', 'L1', DEPT, ''])
for a_ in A: ang.append(['a', 'L1', a_, f'L1.11.TUJUAN={AS[a_][0]}'])
ang.append(['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'])
ang.append(['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'])
ang.append(['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian.csv
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def addt(id_, idx, vs, nol=False):
    """Tulis '*' bila sama di tiga bulan; selain itu per bulan (nol dilewati kecuali nol=True)."""
    if len(set(vs)) == 1:
        if vs[0] != 0 or nol: add(id_, idx, '*', vs[0])
    else:
        for i, t in enumerate(T):
            if vs[i] != 0 or nol: add(id_, idx, t, vs[i])
add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
addt('L1.1.NAIK_UPAH', '', NAIK_UPAH)
# C. kapasitas
for tp in TP:
    add('L3.OPS40.POSISI_FISIK', ix(t=tp), '*', POSISI[tp]); add('L3.OPS40.LUAS_POSISI', ix(t=tp), '*', LUAS[tp])
    add('L2.E5.PUTARAN', ix(t=tp), '*', PUTARAN)
    add('L2.E5.BASIS_UPAH', ix(t=tp), '*', BASIS[tp])
for tp, vs in POSISI_TUTUP.items(): addt('L3.OPS40.POSISI_TUTUP', ix(t=tp), vs)
for tp, vs in HARI_TUTUP.items(): addt('L2.E5.HARI_TUTUP', ix(t=tp), vs)
for (tp, c), vs in MINTA.items(): addt('L3.OPS40.PALET_DIMINTA', ix(t=tp, c=c), vs)
# B. tarif, minimum, potongan, klaim
for (tp, c), v in TARIF.items(): add('L3.OPS40.TARIF_PALET_HARI', ix(t=tp, c=c), '*', v)
for (tp, c), v in SEWA_AREA.items(): add('L3.OPS40.SEWA_AREA_BULAN', ix(t=tp, c=c), '*', v)
for (tp, c), v in MIN_CHARGE.items(): add('L3.OPS40.MINIMUM_CHARGE', ix(t=tp, c=c), '*', v)
for (tp, c), v in POSISI_TETAP.items(): add('L3.OPS40.POSISI_SEWA_TETAP', ix(t=tp, c=c), '*', v)
for (tp, c), v in DISKON.items(): add('L3.OPS40.DISKON_KONTRAK', ix(t=tp, c=c), '*', v)
for (tp, c), v in KLAIM_SUHU.items(): add('L3.OPS40.KLAIM_SUHU_PCT', ix(t=tp, c=c), '*', v)
for (tp, c), v in KLAIM_HILANG.items(): add('L3.OPS40.KLAIM_HILANG_PCT', ix(t=tp, c=c), '*', v)
# layanan
for tp in TP:
    add('L3.OPS40.LAMA_SIMPAN', ix(t=tp), '*', LAMA[tp]); add('L3.OPS40.KG_PER_PALET', ix(t=tp), '*', KG_PALET[tp])
    if tp in PORSI_BLAST: add('L3.OPS40.PORSI_BLAST', ix(t=tp), '*', PORSI_BLAST[tp])
    add('L3.OPS40.JASA_TAMBAHAN_POSISI', ix(t=tp), '*', JASA_POSISI[tp])
    add('L3.OPS40.JAM_KOMPRESOR', ix(t=tp), '*', JAM_KOMPRESOR[tp]); add('L3.OPS40.JAM_ORANG_PALET', ix(t=tp), '*', JAM_ORANG_PALET[tp])
add('L3.OPS40.KG_BATCH', '', '*', KG_BATCH); add('L3.OPS40.JAM_BATCH', '', '*', JAM_BATCH)
add('L2.E5.JAM_ORANG_HARI', '', '*', JAM_ORANG_HARI); add('L2.E5.HC_HARIAN', '', '*', HC_HARIAN)
for q in Q:
    for c in C: add(TARIF_Q_ID[q], ix(c=c), '*', TARIF_Q[q][c])
# pembayaran di muka, uang jaminan, aset kontrak, beban penjualan khusus
for (c, t), v in TERIMA_MUKA.items(): add('L2.E5.TERIMA_MUKA', ix(c=c), t, v)
for c, v in MASA_MUKA.items(): add('L2.E5.MASA_MUKA', ix(c=c), '*', v)
for (c, t), v in DEP_TERIMA.items(): add('L2.E5.DEPOSIT_TERIMA', ix(c=c), t, v)
for (c, t), v in DEP_KEMBALI.items(): add('L2.E5.DEPOSIT_KEMBALI', ix(c=c), t, v)
for (c, t), v in DEP_POTONG.items(): add('L2.E5.DEPOSIT_POTONG', ix(c=c), t, v)
for c, v in HARI_BELUM_TAGIH.items(): add('L2.E5.HARI_BELUM_TAGIH', ix(c=c), '*', v)
for c, vs in BEBAN_JUAL_LAIN.items():
    for i, t in enumerate(T): add('L2.E5.BEBAN_JUAL_LAIN', ix(c=c), t, vs[i])
# D. bahan dan energi
for tp in TP:
    add('L3.OPS40.REFRIGERAN_POSISI_HARI', ix(t=tp), '*', REFRIGERAN[tp]); add('L3.OPS40.KWH_POSISI_HARI', ix(t=tp), '*', KWH_POSISI[tp])
add('L3.OPS40.PEMBUNGKUS_PALET', '', '*', PEMBUNGKUS)
add('L3.OPS40.KWH_PER_KG_BLAST', '', '*', KWH_KG_BLAST); add('L3.OPS40.TARIF_LISTRIK', '', '*', TARIF_LISTRIK)
for m in M:
    addt('L2.E5.HARGA_LOKAL', ix(m=m), HARGA_LOKAL[m]); add('L2.E5.DIO_BAHAN', ix(m=m), '*', DIOB[m])
# E. upah dan pool
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
for tp, v in TARIF_BORONG.items(): add('L2.E5.TARIF_BORONG', ix(t=tp), '*', v)
for q, v in TARIF_BORONG_Q.items(): add('L2.E5.TARIF_BORONG_Q', ix(q=q), '*', v)
add('L2.E5.PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(POOL_ID[g], '', '*', v)
for g, v in POOL_TARIF.items(): add(POOL_TARIF_ID[g], '', '*', v)
for g, v in POOL_VAR.items(): add('L2.E5.POOL_VAR_PCT', ix(g=g), '*', v)
add('L2.E5.OKUPANSI_NORMAL', '', '*', OKUP_NORMAL)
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
for c, v in KIRIM.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
for c, v in KOMISI.items(): add('L1.8.KOMISI_PCT', ix(c=c), '*', v)
add('L1.8.PROMOSI_DASAR', '', '*', PROMOSI)
for (c, t), v in LISTING.items(): add('L1.8.LISTING', ix(c=c), t, v)
for c in C: add('L1.14.CKPN_PCT', ix(c=c), '*', CKPN_PCT[c]); add('L1.14.DSO', ix(c=c), '*', DSO[c])
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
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
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', SEWA_MULAI)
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
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, DTA[i])
for t, v in PPH29.items(): add('L1.13.BAYAR_PPH29', '', t, v)
for t, v in LAIN_LAIN.items(): add('L1.15.LAIN_LAIN', '', t, v)
for t, v in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for m in M: sa('L2.E5.STOK_UNIT', ix(m=m), O['stok'][m]); sa('L2.E5.SALDO_BAHAN', ix(m=m), O['bahan'][m])
for c in C:
    sa('L2.E5.ASET_KONTRAK', ix(c=c), O['aset_kontrak'][c]); sa('L2.E5.SALDO_MUKA', ix(c=c), O['muka'][c])
    sa('L2.E5.SALDO_DEPOSIT', ix(c=c), O['deposit'][c])
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['dta']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('PREPAID', O['prepaid']), ('PERS_BAHAN', sum(O['bahan'].values())), ('K5_ASET_KONTRAK', sum(O['aset_kontrak'].values())),
    ('ASET_PAJAK_TANGGUHAN', O['dta']),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('UM_JUAL', -sum(O['muka'].values())),
    ('K5_JAMINAN', -sum(O['deposit'].values())), ('AKRUAL', -O['akrual']),
    ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
    ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']), ('PROVISI', -O['provisi']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E5.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E5.ASET_KONTRAK': 'K5_ASET_KONTRAK', 'L2.E5.SALDO_MUKA': 'UM_JUAL', 'L2.E5.SALDO_DEPOSIT': 'K5_JAMINAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PROVISI': 'PROVISI',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
sa_sum = {}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)
for id_, idx, v in SA:
    assert id_ in mapsa or F(v) == 0 or id_ == 'L2.E5.STOK_UNIT', id_

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
for i, t in enumerate(T):
    x = R[t]; co = CO[t]
    for k_, v in [('ppn_k', x['ppn_k']), ('setor', x['setor']), ('ppn_m', x['ppn_m']), ('pph', x['pph']), ('pph25', PPH25),
                  ('pph29', x['pph29']), ('kot', sum(v_['kot'] for v_ in x['rev'].values())),
                  ('pot', sum(v_['pot'] for v_ in x['rev'].values())), ('kl', sum(v_['kl'] for v_ in x['rev'].values())),
                  ('lay', sum(x['lay_c'].values())), ('bahan', sum(co['bahan_t'].values()) + sum(co['bahan_q'].values())), ('idle', x['idle']),
                  ('kirim', x['kirim']), ('komisi', x['komisi']), ('promosi', x['promosi']), ('listing', x['listing']),
                  ('jual_khusus', x['jual_khusus']), ('bck', x['bck']), ('imbalan', IMBAL), ('amort', PP[t]['amort']),
                  ('bersama', x['bersama']), ('bunga_bank', x['bunga_ki'] + x['bunga_rk']), ('bunga_sewa', LS[t]['bunga']),
                  ('pdpt_bunga', PDPT_BUNGA), ('laba_lepas', x['laba_lepas']), ('prov_beban', x['prov_beban']),
                  ('b_tangguh', x['b_tangguh'])] + [(id_, x['ga'][id_]) for id_ in GA]:
        acc(k_, v)
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': x['b_tangguh'], 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': x['oci'], 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': x['oci'], 'L1.13.AKUM_OCI': x['akum_oci'],
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lk'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    # akun TB: debit positif, kredit negatif (pola tb_awal.csv dan kunci PRD-01/PRD-03 yang sudah teruji)
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'K5_ASET_KONTRAK': sum(x['ak'].values()), 'ASET_PAJAK_TANGGUHAN': x['dta'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'],
        'UM_JUAL': -sum(x['muka'].values()), 'K5_JAMINAN': -sum(x['dep'].values()), 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'PROVISI': -x['prov'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph'] - cum['pph29']), 'PPH25': cum['pph25'], 'MODAL': -O['modal'],
        'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol)
        'PENJUALAN': -cum['kot'], 'POTONGAN': cum['pot'], 'KLAIM': cum['kl'], 'K5_PDPT_LAYANAN': -cum['lay'],
        'HPP': cum['bahan'], 'IDLE': cum['idle'],
        'KIRIM': cum['kirim'], 'KOMISI': cum['komisi'], 'PROMOSI': cum['promosi'], 'LISTING': cum['listing'],
        'JUAL_KHUSUS': cum['jual_khusus'], 'CKPN_BEBAN': cum['bck'], 'IMBALAN': cum['imbalan'], 'AMORT_PREPAID': cum['amort'],
        'JASA_MANAJEMEN': cum['bersama'], 'BUNGA_BANK': cum['bunga_bank'], 'BUNGA_SEWA': cum['bunga_sewa'],
        'PDPT_BUNGA': -cum['pdpt_bunga'], 'LABA_JUAL_ASET': -cum['laba_lepas'], 'PROVISI_BEBAN': cum['prov_beban'],
        'PAJAK_KINI': cum['pph'], 'PAJAK_TANGGUHAN': cum['b_tangguh']}
    for id_ in GA: akun[GA_AKUN[id_]] = cum[id_]
    # revisi 11, bagian O.2: akun menurut sifat yang dulu tidak didefinisikan kebijakan
    sdm = lambda f_: sum(SD[t][k][f_] for k in K)
    sifat = {'GAJI_POKOK': sdm('gaji'), 'UPAH_HARIAN': sdm('upah_hb'), 'THR': sdm('thr'), 'BONUS': sdm('bon'), 'BPJS_KES': sdm('kes'),
             'BPJS_JHT': sdm('jht'), 'BPJS_JKK': sdm('jkk'), 'BPJS_JKM': sdm('jkm'), 'BPJS_JP': sdm('jp'),
             'PENY': sum(FA[t][a_]['peny'] for a_ in A), 'PENY_ROU': LS[t]['peny'], 'ENERGI': co['energi'],
             'LAIN_LAIN': -(F(LAIN_LAIN.get(t, 0)) + x['dep_potong'])}
    for g_, kd in [('listrik fasilitas', 'LISTRIK'), ('air dan utilitas', 'AIR'), ('pemeliharaan peralatan', 'PEML_ALAT'),
                   ('pemeliharaan bangunan', 'PEML_BANG'), ('kebersihan dan keamanan', 'KEBERSIHAN'),
                   ('keselamatan dan mutu', 'MUTU'), ('asuransi operasi', 'ASURANSI')]:
        sifat['K5_OPS_' + kd] = co['pool'][g_] + co['gerak'].get(g_, 0)
    for k_, v in sifat.items(): akun[k_] = acc('sifat ' + k_, v)
    akun['SALDO_LABA'] = -x['sl']
    # kontrol TB (O.2)
    jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(OUT + '/AKUN-TB.csv', encoding='utf-8'))}
    acc('lb', x['lb']); acc('beli_b', x['beli_b'])
    kt_n = sum(v for k_, v in akun.items() if jenis[k_] in ('aset', 'liabilitas', 'ekuitas'))
    kt_l = sum(v for k_, v in akun.items() if jenis[k_] in ('beban', 'pendapatan'))
    assert kt_n == 0, (t, float(kt_n))
    assert kt_l == -cum['lb'] + akun['IDLE'], (t, float(kt_l + cum['lb'] - akun['IDLE']))
    assert akun['HPP'] == sum(O['bahan'].values()) + cum['beli_b'] - akun['PERS_BAHAN']
    print('kontrol TB', t, '| neraca', kt_n, '| laba rugi', rnd(kt_l), '= -laba', rnd(-cum['lb']), '+ IDLE', rnd(akun['IDLE']),
          '| HPP', rnd(akun['HPP']), '= stok awal', rnd(sum(O['bahan'].values())), '+ beli', rnd(cum['beli_b']), '- PERS_BAHAN', rnd(akun['PERS_BAHAN']))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for t in T:
    v = V[t]; co = CO[t]; x = R[t]
    for tp in TP:
        kr('L2.E5.KAP_BULAN', ix(t=tp), t, v['kap'][tp])
        for c in C:
            kr('L2.E5.TERJUAL', ix(t=tp, c=c), t, v['jual'][(tp, c)]); kr('L2.E5.TAGIH', ix(t=tp, c=c), t, v['tagih'][(tp, c)])
            r_ = x['rev'][(tp, c)]
            kr('L2.E5.PDPT_KOTOR', ix(t=tp, c=c), t, r_['kot']); kr('L2.E5.DISKON', ix(t=tp, c=c), t, r_['pot'])
            kr('L2.E5.KLAIM', ix(t=tp, c=c), t, r_['kl']); kr('L2.E5.PDPT_NETO', ix(t=tp, c=c), t, r_['neto'])
        kr('L2.E5.JAM_ORANG_T', ix(t=tp), t, v['jo'][tp]); kr('L2.E5.JAM_MESIN_T', ix(t=tp), t, v['ja'][tp])
        kr('L2.E5.UPAH_T', ix(t=tp), t, co['upah'][tp]); kr('L2.E5.ENERGI_T', ix(t=tp), t, co['en_t'][tp])
        kr('L2.E5.OVH_GERAK', ix(t=tp), t, co['ovh_gerak'][tp]); kr('L2.E5.OVH_T', ix(t=tp), t, co['ovh'][tp])
        kr('L2.E5.HPP_T', ix(t=tp), t, co['hpp_t'][tp])
    kr('L2.E5.OKUPANSI_TOTAL', '', t, v['okup'])
    for q in Q:
        for c in C:
            kr('L2.E5.VOL_LAYANAN', ix(q=q, c=c), t, v['vol'][q][c]); kr('L2.E5.PDPT_LAYANAN', ix(q=q, c=c), t, x['lay'][q][c])
        kr('L2.E5.ENERGI_Q', ix(q=q), t, co['en_q'][q]); kr('L2.E5.HPP_Q', ix(q=q), t, co['hpp_q'][q])
    for c in C:
        kr('L2.E5.PDPT_NETO_KANAL', ix(c=c), t, x['neto_c'][c]); kr('L2.E5.DIAKUI_MUKA', ix(c=c), t, x['diakui'][c])
        kr('L2.E5.SALDO_MUKA', ix(c=c), t, x['muka'][c]); kr('L2.E5.SALDO_DEPOSIT', ix(c=c), t, x['dep'][c])
        kr('L2.E5.ASET_KONTRAK', ix(c=c), t, x['ak'][c])
    kr('L2.E5.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    for m in M:
        h = BH[t][m]
        kr('L2.E5.PAKAI_M', ix(m=m), t, h['use']); kr('L2.E5.BELI_RP', ix(m=m), t, h['beli_rp']); kr('L2.E5.SALDO_BAHAN', ix(m=m), t, h['ev'])
    kr('L2.E5.POOL_LISTRIK_GERAK', '', t, co['gerak']['listrik fasilitas'])
    kr('L2.E5.POOL_AIR_GERAK', '', t, co['gerak']['air dan utilitas'])
    kr('L2.E5.POOL_PEML_ALAT_GERAK', '', t, co['gerak']['pemeliharaan peralatan'])
    kr('L2.E5.FAKTOR_SERAP', '', t, v['fs']); kr('L2.E5.IDLE', '', t, co['idle']); kr('L2.E5.IF_HPP', '', t, co['hpp'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
terlarang = {'L2.E5.TARIF', 'L2.E5.DISKON_PCT', 'L2.E5.KLAIM_PCT', 'L2.E5.TARIF_LAYANAN', 'L2.E5.UNIT_FISIK', 'L2.E5.UNIT_TUTUP',
             'L2.E5.LUAS_UNIT', 'L2.E5.PERMINTAAN', 'L2.E5.MIN_TAGIH', 'L2.E5.INTENSITAS', 'L2.E5.JAM_ORANG_UNIT', 'L2.E5.JAM_ALAT_UNIT'}
for id_, idx, per, v in IS:
    assert id_ in di, id_
    assert id_ not in terlarang and not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), (id_, di[id_]['tipe'])
    assert per == '*' or per in T
assert len({(r[0], r[1], r[2]) for r in IS}) == len(IS)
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
# TB akhir menurut kunci: akun neraca + laba ditahan berjalan harus nol (saldo laba awal dikurangi dividen, laba belum ditutup)
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('md5 kunci.csv', md5(OUT + '/kunci.csv')); print('md5 kunci_rinci.csv', md5(OUT + '/kunci_rinci.csv'))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol')
