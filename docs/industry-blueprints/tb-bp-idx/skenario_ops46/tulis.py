# Menulis masukan, kunci.csv, kunci_rinci.csv OPS-46 dari hitung.py (hitung tangan penyusun).
exec(open('/home/claude/skenario_ops46/hitung.py').read().split("if __name__ == '__main__':")[0])
import os
os.makedirs(MAS, exist_ok=True)

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

EN = 'E7'
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for r in RR: ang.append(['r', EN, r, f'L3.OPS46.PEMILIK_PROYEK={PEMILIK[r]}'])
for i in II: ang.append(['i', EN, i, f'L3.OPS46.BASIS_UPAH_ITEM={BASIS[i]}'])
for c in C: ang.append(['c', EN, c, ''])
for m in M: ang.append(['m', EN, m, ''])
for s in S: ang.append(['s', EN, s, ''])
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
        for i_, t in enumerate(T):
            if vs[i_] != 0 or nol: add(id_, idx, t, vs[i_])

add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i_, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i_])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
# B. kontrak dan anggaran: lapis 3 mengisi sel engine
for r in RR:
    for i in II:
        if VOL_RAP[r][i]: add('L3.OPS46.VOL_TAKEOFF', ix(r=r, i=i), '*', VOL_RAP[r][i])
for (i, m), x in KOEF.items(): add('L3.OPS46.KOEF_AHS', ix(i=i, m=m), '*', x)
for m in M: add('L3.OPS46.HARGA_AHS_BAHAN', ix(m=m), '*', HARGA_ACUAN[m])
for (r, i) in RI:
    add('L3.OPS46.AHS_UPAH', ix(r=r, i=i), '*', upah_u(r, i)); add('L3.OPS46.AHS_ALAT', ix(r=r, i=i), '*', alat_u(r, i))
for r in RR:
    add('L3.OPS46.RAP_OVH_L3', ix(r=r), '*', RAP_OVH[r]); add('L3.OPS46.MARKUP_PENAWARAN', ix(r=r), '*', MARKUP[r])
    if r in NEGO: add('L3.OPS46.POTONGAN_NEGOSIASI', ix(r=r), '*', NEGO[r])
    if r in NK_LANGSUNG: add('L2.E7.NILAI_KONTRAK_LANGSUNG', ix(r=r), '*', NK_LANGSUNG[r])
for (r, i, t), x in VOL_VO.items(): add('L3.OPS46.VOL_VO_L3', ix(r=r, i=i), t, x)
for (r, i), x in HARGA_VO.items(): add('L3.OPS46.HARGA_VO_BARU', ix(r=r, i=i), '*', x)
for (r, t), x in VO_SAH.items(): add('L3.OPS46.VO_SAH_PCT_L3', ix(r=r), t, x)
for (r, i) in RI: addt('L3.OPS46.KURVA_S_RENCANA', ix(r=r, i=i), KURVA[r][i])
for r, x in OVERRUN.items(): add('L3.OPS46.OVERRUN_SISA_L3', ix(r=r), '*', x)
for r in RR:
    addt('L3.OPS46.SKEMA_TERMIN', ix(r=r), TERMIN[r])
    add('L3.OPS46.UANG_MUKA_PCT', ix(r=r), '*', UM_PCT[r]); add('L3.OPS46.RETENSI_PCT_KONTRAK', ix(r=r), '*', RET_PCT[r])
    add('L3.OPS46.BULAN_TANDA_KONTRAK', ix(r=r), '*', BULAN_KONTRAK[r])
    if r in BULAN_FHO: add('L3.OPS46.BULAN_SERAH_TERIMA_AKHIR', ix(r=r), '*', BULAN_FHO[r])
for r, x in GARANSI.items(): add('L3.OPS46.GARANSI_PCT_L3', ix(r=r), '*', x)
for (r, t), x in CACAT.items(): add('L3.OPS46.CACAT_PHO', ix(r=r), t, x)
for r, x in BIAYA_CACAT.items(): add('L3.OPS46.BIAYA_PER_CACAT', ix(r=r), '*', x)
for c in C:
    if c in DITAWAR: addt('L3.OPS46.NILAI_DITAWAR_L3', ix(c=c), DITAWAR[c])
    if c in DILEWATI: addt('L3.OPS46.NILAI_DILEWATI_L3', ix(c=c), DILEWATI[c])
    if c in WIN: add('L3.OPS46.WIN_RATE_L3', ix(c=c), '*', WIN[c])
    if c in TELAAH: add('L2.E7.TARIF_TELAAH', ix(c=c), '*', TELAAH[c])
    if c in TAWAL: add('L2.E7.TARIF_AWAL', ix(c=c), '*', TAWAL[c])
# C. material, subkon, sumber daya
for m in M:
    if m in WASTE: add('L3.OPS46.WASTE_PCT', ix(m=m), '*', WASTE[m])
    addt('L3.OPS46.HARGA_BELI_MATERIAL', ix(m=m), HARGA_BELI[m])
    add('L3.OPS46.HARI_STOK_LAPANGAN', ix(m=m), '*', HARI_STOK[m])
    if m in USANG: add('L2.E7.USANG_BAHAN_PCT', ix(m=m), '*', USANG[m])
for (r, i), x in SUBKON.items():
    add('L3.OPS46.PORSI_SUBKON_L3', ix(r=r, i=i), '*', x); add('L3.OPS46.HARGA_OPNAME_SUBKON', ix(r=r, i=i), '*', OPNAME[(r, i)])
for s in S:
    add('L2.E7.UNIT_SD', ix(s=s), '*', UNIT_SD[s]); add('L2.E7.SHIFT', ix(s=s), '*', SHIFT[s])
    add('L2.E7.JAM_SHIFT', ix(s=s), '*', JAM_SHIFT[s])
    if s in HENTI: add('L2.E7.HENTI_PCT', ix(s=s), '*', HENTI[s])
    if s in PORSI_SEWA: add('L3.OPS46.PORSI_ALAT_SEWA', ix(s=s), '*', PORSI_SEWA[s])
    if s in TARIF_SEWA: add('L3.OPS46.TARIF_SEWA_ALAT', ix(s=s), '*', TARIF_SEWA[s])
for (i, s), x in JAM_SD.items(): add('L2.E7.JAM_SD_UNIT', ix(i=i, s=s), '*', x)
for (r, t), x in MINGGU_TUNDA.items(): add('L3.OPS46.MINGGU_TUNDA', ix(r=r), t, x)
for r, x in BIAYA_MINGGU.items(): add('L3.OPS46.BIAYA_PER_MINGGU', ix(r=r), '*', x)
for (r, t), x in MOBIL.items(): add('L2.E7.MOBIL_DEMOB', ix(r=r), t, x)
# D. tenaga lapangan
for i in II: add('L3.OPS46.HARI_ORANG_UNIT', ix(i=i), '*', HARI_ORANG[i])
add('L2.E7.JAM_HARI_ORANG', '', '*', JAM_HARI_ORANG)
for i, x in TARIF_BORONG.items(): add('L3.OPS46.TARIF_BORONG_ITEM', ix(i=i), '*', x)
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
# E. pool
for g, x in POOL_DASAR.items(): add(POOL_ID[g], '', '*', x)
for g, vs in POOL_TARIF.items(): addt(POOL_TARIF_ID[g], '', vs)
for g, x in POOL_VAR.items(): add('L2.E7.POOL_VAR_PCT', ix(g=g), '*', x)
add('L2.E7.KAP_NORMAL', '', '*', KAPN)
for r in RR: addt('L2.E7.LUAS_LOKASI', ix(r=r), LUAS[r])
add('L2.E7.PORSI_BERSAMA', '', '*', PORSI_BERSAMA)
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
add('L1.14.DPO_BAHAN', '', '*', DPO_B); add('L1.14.DPO_LAIN', '', '*', DPO_L)
for i_, t in enumerate(T): add('L1.14.UM_PEMASOK', '', t, UM_PEMASOK[i_])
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
if RUGI_FISKAL_AWAL: add('L1.13.RUGI_FISKAL_AWAL', '', '*', RUGI_FISKAL_AWAL)
for i_, t in enumerate(T):
    add('L1.13.KOREKSI', '', t, KOREKSI); add('L1.13.PPH25', '', t, PPH25); add('L1.15.PDPT_BUNGA', '', t, PDPT_BUNGA)
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, PT_SALDO[i_])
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
    sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c]); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
BUKU0 = {r: (rnd(NK_AWAL[r] + E0[r]['vo_sah'] - E0[r]['pdpt']) if E0[r]['biaya'] else 0) for r in RR}
for r in RR:
    e = E0[r]
    sa('L2.E7.VO_SAH_KUM', ix(r=r), e['vo_sah']); sa('L2.E7.BUKU_PESANAN', ix(r=r), BUKU0[r])
    sa('L2.E7.EV_KUM', ix(r=r), e['ev']); sa('L2.E7.BIAYA_KUM', ix(r=r), e['biaya']); sa('L2.E7.PDPT_KUM', ix(r=r), e['pdpt'])
    sa('L2.E7.TERMIN_KUM', ix(r=r), e['termin']); sa('L2.E7.UM_SALDO', ix(r=r), e['um']); sa('L2.E7.RETENSI_SALDO', ix(r=r), e['ret'])
    sa('L2.E7.NETO_KONTRAK', ix(r=r), e['neto']); sa('L2.E7.ASET_KONTRAK', ix(r=r), max(0, e['neto']))
    sa('L2.E7.LIAB_KONTRAK', ix(r=r), max(0, -e['neto'])); sa('L2.E7.PROVISI_PEML', ix(r=r), e['peml'])
    sa('L2.E7.RUGI_KONTRAK_SALDO', ix(r=r), e['rugi'])
for r, d in KURVA_KUM0.items():
    for i, x in d.items():
        if x: sa('L2.E7.KURVA_S_KUM', ix(r=r, i=i), x)
for (r, i), x in VO_KUM0.items(): sa('L2.E7.VOL_VO_KUM', ix(r=r, i=i), x)
for m in M:
    sa('L2.E7.STOK_UNIT', ix(m=m), STOK0[m]); sa('L2.E7.SALDO_MATERIAL', ix(m=m), O['pers'][m])
    sa('L2.E7.CAD_USANG_BAHAN', ix(m=m), CAD0.get(m, 0))
sa('L2.E7.SALDO_PENGEMBANGAN', '', 0)
sa('L3.OPS46.BUKU_PESANAN_TOTAL', '', sum(BUKU0.values()))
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
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['pt']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', O['akum_oci'])
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
    ('PERS_MATERIAL', OPEN_K['pers']), ('PENYISIHAN_PERS', -OPEN_K['cad']),
    ('ASET_KONTRAK', OPEN_K['aset_k']), ('PIUTANG_RETENSI', OPEN_K['ret']),
    ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)), ('ASET_PAJAK_TANGGUHAN', O['pt']),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']),
    ('AKRUAL', -O['akrual']), ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())),
    ('UTANG_BPJS', -sum(O['bpjs'].values())), ('UTANG_BONUS', -sum(O['bonus'].values())), ('LIAB_IMBALAN', -O['imbalan']),
    ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
    ('UTANG_BANK', -sum(O['pinjaman'].values())), ('PROVISI', -O['provisi']),
    ('LIAB_KONTRAK', -OPEN_K['liab_k']), ('UM_KONTRAK', -OPEN_K['um']), ('PROVISI_PEMELIHARAAN', -OPEN_K['peml']),
    ('PROVISI_RUGI_KONTRAK', -OPEN_K['rugi']),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
for _, v in TB0: assert F(v).denominator == 1
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.14.UM_PELANGGAN': 'UM_JUAL',
         'L2.E7.SALDO_MATERIAL': 'PERS_MATERIAL', 'L2.E7.CAD_USANG_BAHAN': 'PENYISIHAN_PERS',
         'L2.E7.ASET_KONTRAK': 'ASET_KONTRAK', 'L2.E7.RETENSI_SALDO': 'PIUTANG_RETENSI', 'L2.E7.LIAB_KONTRAK': 'LIAB_KONTRAK',
         'L2.E7.UM_SALDO': 'UM_KONTRAK', 'L2.E7.PROVISI_PEML': 'PROVISI_PEMELIHARAAN', 'L2.E7.RUGI_KONTRAK_SALDO': 'PROVISI_RUGI_KONTRAK',
         'L2.E7.SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.SALDO_LABA': 'SALDO_LABA', 'L1.13.AKUM_OCI': 'AKUM_OCI'}
MEMO_SA = {'L2.E7.VO_SAH_KUM', 'L2.E7.BUKU_PESANAN', 'L2.E7.KURVA_S_KUM', 'L2.E7.VOL_VO_KUM', 'L2.E7.EV_KUM', 'L2.E7.BIAYA_KUM',
           'L2.E7.PDPT_KUM', 'L2.E7.TERMIN_KUM', 'L2.E7.NETO_KONTRAK', 'L2.E7.STOK_UNIT', 'L3.OPS46.BUKU_PESANAN_TOTAL'}
sa_sum = {}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)
for id_, idx, v in SA:
    assert id_ in mapsa or id_ in MEMO_SA, id_
for a, v in sa_sum.items():
    assert v == 0 or a in dict(TB0), (a, v)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = {}
def acc(k_, v): cum[k_] = cum.get(k_, F(0)) + F(v); return cum[k_]
OVH = {'kantor lapangan': 'OVH_LAP_KANTOR_LAP', 'utilitas lapangan': 'OVH_LAP_UTIL_LAP', 'pemeliharaan alat': 'OVH_LAP_PEML_ALAT',
       'keselamatan kerja': 'OVH_LAP_KESELAMATAN', 'asuransi konstruksi': 'OVH_LAP_ASURANSI_CAR',
       'pengamanan lokasi': 'OVH_LAP_PENGAMANAN', 'uji mutu': 'OVH_LAP_UJI_MUTU'}
GAK = {'L1.10.SEWA_KANTOR_DASAR': 'GA_SEWA_KANTOR', 'L1.10.UTIL_KANTOR_DASAR': 'GA_UTIL_KANTOR',
       'L1.10.KOMUNIKASI_DASAR': 'GA_KOMUNIKASI', 'L1.10.ATK_DASAR': 'GA_ATK', 'L1.10.PERJALANAN_DASAR': 'GA_PERJALANAN',
       'L1.10.PROFESIONAL_DASAR': 'GA_PROFESIONAL', 'L1.10.IZIN_DASAR': 'GA_IZIN', 'L1.10.TI_DASAR': 'GA_TI',
       'L1.10.BANK_DASAR': 'GA_BANK'}
AKUN_ALL = {}
for i_, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']; kt = KT[t]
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
    akun = {
        # akun neraca: saldo akhir, debit positif, kredit negatif
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'UM_BELI': x['umpk'],
        'PREPAID': x['prepaid'], 'PERS_MATERIAL': x['pers_m'], 'PENYISIHAN_PERS': -x['cad'],
        'ASET_KONTRAK': x['aset_k'], 'PIUTANG_RETENSI': x['ret'],
        'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'], 'ROU': x['rou'], 'ASET_PAJAK_TANGGUHAN': x['pt'],
        'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'UM_JUAL': 0, 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']), 'PROVISI': -x['prov'],
        'LIAB_KONTRAK': -x['liab_k'], 'UM_KONTRAK': -x['umk'], 'PROVISI_PEMELIHARAAN': -x['peml'],
        'PROVISI_RUGI_KONTRAK': -x['rugi'],
        'UTANG_PPN': -(O['ppn'] + acc('ppn_k', x['ppn_k']) - acc('setor', x['setor'])), 'PPN_MASUK': acc('ppn_m', x['ppn_m']),
        'UTANG_PPH': -(O['pph'] + acc('pph', x['pph']) - acc('pph29', x['pph29'])), 'PPH25': acc('pph25', PPH25),
        'MODAL': -x['modal'], 'AKUM_OCI': -x['akum_oci'],
        # akun laba rugi: mutasi kumulatif sejak Januari (tb_awal nol), debit positif, kredit negatif
        'PDPT_KONSTRUKSI': -acc('pend', x['pend']),
        'HPP_BAHAN_KONTRAK': acc('bahan', sum(DC[t][r]['bahan'] for r in RR)),
        'HPP_SUBKON_KONTRAK': acc('subkon', sum(DC[t][r]['subkon'] for r in RR)),
        'HPP_SEWA_ALAT_KONTRAK': acc('sewa_alat', sum(DC[t][r]['sewa'] for r in RR)),
        'HPP_OVH_TUNDA': acc('tunda', x['tunda']), 'K7_HPP_MOBIL_DEMOB': acc('mobil', x['mobil']),
        'HPP_PEMELIHARAAN': acc('b_peml', x['b_peml']), 'HPP_RUGI_KONTRAK': acc('b_rugi', x['b_rugi']),
        'BEBAN_NRV': acc('b_usang', x['b_usang']), 'VARIANS_KONTRAK': 0, 'IDLE': acc('idle', x['idle']),
        'JUAL_KHUSUS': acc('tender', x['tender']), 'KIRIM': 0, 'KOMISI': acc('komisi', x['komisi']),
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
        'PAJAK_KINI': acc('pph_b', x['pph']), 'PAJAK_TANGGUHAN': acc('bpt', x['b_pt']), 'AMORT_PREPAID': acc('amort', PPD[t]['amort']),
        'JASA_MANAJEMEN': acc('bersama', x['bersama'])}
    for g_, ak in OVH.items(): akun[ak] = acc(ak, c_['pool'][g_] + c_['gerak'].get(g_, 0))
    for id_, ak in GAK.items(): akun[ak] = acc(ak, sum(v for (i2, d), v in x['ga'].items() if i2 == id_))
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    assert akun['UTANG_PPH'] + akun['PPH25'] == -x['pph_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
    AKUN_ALL[t] = akun
    # uji silang: neraca saldo akhir (semua akun + saldo laba awal - dividen) berjumlah nol
    # AKUN:IDLE dikeluarkan: ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat (SDM, penyusutan, OVH_LAP_*)
    tb = sum(F(v) for k_, v in akun.items() if k_ != 'IDLE') - O['saldo_laba'] + sum(F(DIVIDEN.get(tt, 0)) for tt in T[:i_ + 1])
    assert tb == 0, (t, float(tb))
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)

# ---------------------------------------------------------------- kunci_rinci.csv
KR = []
def kr(id_, idx, t, v): KR.append([id_, idx, t, f"{float(F(v)):.6f}"])
for ti, t in enumerate(T):
    c_ = CO[t]['_']; x = R[t]; kt = KT[t]
    for c in C: kr('L2.E7.BEBAN_JUAL_LAIN', ix(c=c), t, x['tender_c'][c])
    for r in RR:
        p = PR[t][r]; k_ = kt[r]; d = DC[t][r]; co = CO[t][r]
        kr('L2.E7.RAP_TOTAL', ix(r=r), t, RAP[r]); kr('L2.E7.NILAI_KONTRAK_AWAL', ix(r=r), t, NK_AWAL[r])
        for i in II:
            kr('L2.E7.HARGA_KONTRAK', ix(r=r, i=i), t, HK[(r, i)]); kr('L2.E7.VOL_TERPASANG', ix(r=r, i=i), t, VOL[t][(r, i)]['vol'])
        kr('L2.E7.NILAI_VO_SAH', ix(r=r), t, p['vo_sah']); kr('L2.E7.NILAI_EFEKTIF', ix(r=r), t, p['efektif'])
        kr('L2.E7.EV_BULAN', ix(r=r), t, p['ev']); kr('L2.E7.PROGRES_KUM', ix(r=r), t, p['progres'])
        kr('L2.E7.BIAYA_KUM', ix(r=r), t, k_['biaya_kum']); kr('L2.E7.EAC', ix(r=r), t, k_['eac'])
        kr('L2.E7.POC_KUM', ix(r=r), t, k_['poc']); kr('L2.E7.PDPT_POC', ix(r=r), t, k_['pdpt'])
        kr('L2.E7.TERMIN_BRUTO', ix(r=r), t, k_['bruto']); kr('L2.E7.POTONG_UM', ix(r=r), t, k_['pot_um'])
        kr('L2.E7.UM_SALDO', ix(r=r), t, k_['um']); kr('L2.E7.RETENSI_CAIR', ix(r=r), t, k_['ret_tagih'])
        kr('L2.E7.RETENSI_SALDO', ix(r=r), t, k_['ret']); kr('L2.E7.TAGIH_PIUTANG', ix(r=r), t, k_['tagih'])
        kr('L2.E7.ASET_KONTRAK', ix(r=r), t, k_['aset_k']); kr('L2.E7.LIAB_KONTRAK', ix(r=r), t, k_['liab_k'])
        kr('L2.E7.PROVISI_PEML', ix(r=r), t, k_['peml']); kr('L2.E7.BEBAN_RUGI', ix(r=r), t, k_['b_rugi'])
        kr('L2.E7.BIAYA_BAHAN_R', ix(r=r), t, d['bahan']); kr('L2.E7.BIAYA_SUBKON_SEWA', ix(r=r), t, d['ss'])
        kr('L2.E7.UPAH_PROYEK', ix(r=r), t, co['upah']); kr('L2.E7.OVH_GERAK', ix(r=r), t, co['ovh_gerak'])
        kr('L2.E7.OVH_PROYEK', ix(r=r), t, co['ovh']); kr('L2.E7.BIAYA_KONTRAK', ix(r=r), t, co['biaya'])
    for m in M:
        n = INV[t][m]
        kr('L2.E7.PAKAI_M', ix(m=m), t, n['pakai']); kr('L2.E7.BELI_RP', ix(m=m), t, n['beli_rp'])
        kr('L2.E7.HARGA_RATA', ix(m=m), t, n['avg']); kr('L2.E7.SALDO_MATERIAL', ix(m=m), t, n['ev'])
    for s in S: kr('L2.E7.UTILISASI', ix(s=s), t, SDR[t][s]['util'])
    kr('L2.E7.BEBAN_USANG', '', t, x['b_usang'])
    kr('L2.E7.UPAH_VARIABEL', '', t, SD[t]['LANGSUNG']['upah_hb'])
    kr('L2.E7.POOL_UTIL_LAP_GERAK', '', t, c_['gerak']['utilitas lapangan'])
    kr('L2.E7.POOL_UJI_MUTU_GERAK', '', t, c_['gerak']['uji mutu'])
    kr('L2.E7.FAKTOR_SERAP', '', t, c_['fs']); kr('L2.E7.IDLE', '', t, c_['idle'])
W(OUT + '/kunci_rinci.csv', ['id', 'indeks', 'periode', 'nilai'], KR)

# ---------------------------------------------------------------- pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
TERLARANG = {'L2.E7.VOL_RAP', 'L2.E7.KOEF', 'L2.E7.HARGA_RAP_BAHAN', 'L2.E7.RAP_UPAH_UNIT', 'L2.E7.RAP_ALAT_UNIT', 'L2.E7.RAP_OVH',
             'L2.E7.MARKUP', 'L2.E7.DISKON_NEGO', 'L2.E7.VOL_VO', 'L2.E7.HARGA_VO', 'L2.E7.VO_SAH_PCT', 'L2.E7.KURVA_S_BULAN',
             'L2.E7.OVERRUN_SISA', 'L2.E7.PEMILIK', 'L2.E7.NILAI_DITAWAR', 'L2.E7.NILAI_DILEWATI', 'L2.E7.WIN_RATE',
             'L2.E7.TERMIN_PCT', 'L2.E7.UM_PCT', 'L2.E7.RETENSI_PCT', 'L2.E7.BULAN_KONTRAK', 'L2.E7.BULAN_FHO',
             'L2.E7.GARANSI_PCT', 'L2.E7.BIAYA_PERBAIKAN', 'L2.E7.SELISIH_PAKAI', 'L2.E7.HARGA_LOKAL', 'L2.E7.DIO_BAHAN',
             'L2.E7.PORSI_SUBKON', 'L2.E7.HARGA_SUBKON', 'L2.E7.PORSI_SEWA', 'L2.E7.TARIF_SEWA', 'L2.E7.OVH_TUNDA',
             'L2.E7.JAM_ORANG_UNIT', 'L2.E7.BASIS_UPAH', 'L2.E7.TARIF_BORONG', 'L2.E7.BIAYA_KARTU',
             'L2.E7.PORSI_INTERNAL', 'L2.E7.HARGA_USD', 'L2.E7.BIAYA_ENGINE_LAIN', 'L2.E7.PORSI_KAPITAL',
             'L2.E7.MASA_AMORT_PENGEMBANGAN', 'L2.E7.HC_HARIAN', 'L3.OPS46.PEMILIK_PROYEK', 'L3.OPS46.BASIS_UPAH_ITEM',
             'L1.8.KIRIM_UNIT', 'L1.14.UM_PELANGGAN', 'L1.9.HC_KHUSUS', 'L1.14.TALANGAN', 'L1.14.HARI_TAGIH_TALANGAN', 'L1.1.KURS'}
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
assert [a[2] for a in ang if a[0] == 'g'] == G and len(G) == 10
bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
assert not bad, bad
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0),
      '| kunci.csv', len(KU), f'({len(pl)} pos laporan x 3 + {len(akun)} akun x 3)', '| kunci_rinci.csv', len(KR), '| id rinci', len(krid))
print('pemeriksaan identitas:', len(periksa()), 'butir, semua nol; neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan')
