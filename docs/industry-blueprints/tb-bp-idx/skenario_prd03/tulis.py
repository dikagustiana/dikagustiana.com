exec(open('/home/claude/skenario_prd03/hitung.py').read())

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    s = f"{float(v):.12f}".rstrip('0').rstrip('.')
    return s

# ---------------------------------------------------------------- periode.csv
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, DAYS[t], 'BP'] for t in T])

# ---------------------------------------------------------------- anggota.csv
ang = []
for p in P: ang.append(['p', 'E2', p, ''])
for c in C: ang.append(['c', 'E2', c, ''])
for s in S: ang.append(['s', 'E2', s, f'L2.E2.BASIS_UPAH={BASIS[s]}'])
for m in M: ang.append(['m', 'E2', m, f'L3.PRD03.KELOMPOK_BAHAN={KEL[m]}'])
for j in J: ang.append(['j', 'E2', j, ''])
for g in G: ang.append(['g', 'E2', g, ''])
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
add('L1.1.STATUS', '', '*', 'BP')
for t in T: add('L1.1.HARI_LIBUR', '', t, LIBUR[t])
for i, t in enumerate(T): add('L1.1.INFLASI', '', t, INFL[i])
add('L1.1.NAIK_UPAH', '', '2027-01', NAIK_UPAH[0])
for (p, c), vs in VOL.items():
    for i, t in enumerate(T): add('L2.E2.VOL_JUAL', ix(p=p, c=c), t, vs[i])
for (p, c), v in HARGA.items(): add('L2.E2.HARGA', ix(p=p, c=c), '*', v)
for c in C: add('L3.PRD03.TRADE_SPEND', ix(c=c), '*', TS[c])
for (p, c), v in KLAIM.items(): add('L2.E2.KLAIM_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in RETUR.items(): add('L3.PRD03.RETUR_PASAR', ix(p=p, c=c), '*', v)
for c in C: add('L3.PRD03.BIAYA_RETUR_PAK', ix(c=c), '*', BRETUR[c])
for p in P: add('L2.E2.GRADE2_PCT', ix(p=p), '*', GRADE2[p]); add('L2.E2.NRV_GRADE2', ix(p=p), '*', NRV2[p])
for s in S:
    add('L2.E2.LINI', ix(s=s), '*', LINI[s]); add('L2.E2.SHIFT', ix(s=s), '*', SHIFT[s]); add('L2.E2.JAM_SHIFT', ix(s=s), '*', JAMSHIFT[s])
    add('L2.E2.BASIS_UPAH', ix(s=s), '*', BASIS[s])
add('L2.E2.HENTI_PCT', ix(s='oven'), '*', HENTI['oven'])
for (p, s), v in JM.items(): add('L2.E2.JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for (p, s), v in JO.items(): add('L2.E2.JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add('L2.E2.KAP_NORMAL', '', '*', KAPN)
add('L2.E2.TARIF_BORONG', ix(s='kemas'), '*', TARIF_BORONG)
add('L1.9.TARIF_JAM_HARIAN', '', '*', TARIF_JAM)
for p in P:
    add('L3.PRD03.BERAT_PAK', ix(p=p), '*', BERAT[p]); add('L3.PRD03.OVERWEIGHT', ix(p=p), '*', OW[p])
    add('L3.PRD03.SUSUT_MASAK', ix(p=p), '*', SUSUT[p]); add('L3.PRD03.BERAT_ADONAN_BATCH', ix(p=p), '*', BAB[p])
    add('L3.PRD03.TRIM_PCT', ix(p=p), '*', TRIM[p]); add('L3.PRD03.REWORK_KEMAS', ix(p=p), '*', RWK[p])
    add('L3.PRD03.KEMASAN_PAK', ix(p=p), '*', KEMPAK[p])
    add('L2.E2.RESEP', ix(p=p, m='karton'), '*', KARTON[p])
for (p, m), v in TAKAR.items(): add('L3.PRD03.TAKARAN_BATCH', ix(p=p, m=m), '*', v)
for m in M: add('L3.PRD03.KELOMPOK_BAHAN', ix(m=m), '*', KEL[m])
add('L3.PRD03.OIL_UPTAKE', ix(p='makanan ringan goreng'), '*', OIL['makanan ringan goreng'])
for m, v in SELISIH.items(): add('L2.E2.SELISIH_PAKAI', ix(m=m), '*', v)
for m in M:
    hs = HBAHAN[m]
    if len(set(hs)) == 1: add('L2.E2.HARGA_LOKAL', ix(m=m), '*', hs[0])
    else:
        for i, t in enumerate(T): add('L2.E2.HARGA_LOKAL', ix(m=m), t, hs[i])
    add('L2.E2.DIO_BAHAN', ix(m=m), '*', DIOB[m])
for p in P:
    add('L3.PRD03.REJECT_OVEN', ix(p=p), '*', REJ_OVEN[p]); add('L3.PRD03.REJECT_KEMAS', ix(p=p), '*', REJ_KEMAS[p])
    add('L3.PRD03.GAS_UNIT', ix(p=p), '*', GAS[p]); add('L3.PRD03.LISTRIK_UNIT', ix(p=p), '*', LIS[p])
    add('L2.E2.HARI_WIP', ix(p=p), '*', HARI_WIP[p]); add('L2.E2.DIO_JADI', ix(p=p), '*', DIOJ[p])
    add('L3.PRD03.KEDALUWARSA', ix(p=p), '*', KEDAL[p]); add('L2.E2.LUAS_PRODUK', ix(p=p), '*', LUAS[p])
for j in J: add('L2.E2.HARGA_ENERGI', ix(j=j), '*', HENERGI[j])
add('L2.E2.PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(POOL_ID[g], '', '*', v)
for g, v in POOL_VAR.items(): add('L2.E2.POOL_VAR_PCT', ix(g=g), '*', v)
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
for id_, v in GA.items(): add(id_, ix(d=DEPT), '*', v)
for c in C: add('L1.8.KIRIM_UNIT', ix(c=c), '*', KIRIM[c])
for c, v in KOMISI.items(): add('L1.8.KOMISI_PCT', ix(c=c), '*', v)
add('L1.8.PROMOSI_DASAR', '', '*', PROMOSI)
for c, v in LISTING.items():
    for t in T: add('L1.8.LISTING', ix(c=c), t, v)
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
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
for f_ in FAS: add('L1.12.BUNGA_PCT', ix(f=f_), '*', BUNGA[f_])
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, ANGSURAN)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', PLAFON); add('L1.12.KAS_MIN', '', '*', KAS_MIN)
add('L1.13.TARIF_PPN', '', '*', TPPN)
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', PKENA[c])
add('L1.13.PORSI_PPN_MASUKAN', '', '*', PMASUK); add('L1.13.TARIF_PPH', '', '*', TPPH)
for t in T: add('L1.13.KOREKSI', '', t, KOREKSI); add('L1.13.PPH25', '', t, PPH25); add('L1.15.PDPT_BUNGA', '', t, PDPT_BUNGA)
for t, v in LAIN_LAIN.items(): add('L1.15.LAIN_LAIN', '', t, v)
for t, v in DIVIDEN.items(): add('L1.13.DIVIDEN', '', t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo_awal.csv + tb_awal.csv
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for m in M: sa('L2.E2.STOK_UNIT', ix(m=m), O['stok'][m]); sa('L2.E2.SALDO_BAHAN', ix(m=m), O['bahan'][m])
for p in P:
    sa('L2.E2.SALDO_WIP', ix(p=p), O['wip'][p]); sa('L2.E2.STOK_JADI_UNIT', ix(p=p), O['fgu'][p]); sa('L2.E2.SALDO_JADI', ix(p=p), O['fg'][p])
for a_ in A:
    sa('L1.11.HARGA', ix(a=a_), AS[a_][4]); sa('L1.11.AKUM', ix(a=a_), AS[a_][5]); sa('L1.11.ADP', ix(a=a_), 0)
for f_ in FAS: sa('L1.12.PINJAMAN', ix(f=f_), O['pinjaman'][f_])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for k in K:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), O['bonus'][k])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.SALDO_LABA', '', O['saldo_laba'])
sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)

TB0 = [
    ('KAS', O['kas']), ('PIUTANG', sum(O['piutang'].values())), ('CKPN', -sum(O['ckpn'].values())),
    ('PREPAID', O['prepaid']), ('PERS_BAHAN', sum(O['bahan'].values())), ('PERS_WIP', sum(O['wip'].values())),
    ('PERS_JADI', sum(O['fg'].values())), ('ASET_TETAP', sum(AS[a_][4] for a_ in A)), ('AKUM', -sum(AS[a_][5] for a_ in A)),
    ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
    ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
    ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('UTANG_BANK', -sum(O['pinjaman'].values())),
    ('MODAL', -O['modal']), ('SALDO_LABA', -O['saldo_laba'])]
assert sum(F(v) for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])
# konsistensi saldo_awal -> tb_awal
sa_sum = {}
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E2.SALDO_BAHAN': 'PERS_BAHAN',
         'L2.E2.SALDO_WIP': 'PERS_WIP', 'L2.E2.SALDO_JADI': 'PERS_JADI', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
for id_, idx, v in SA:
    if id_ in mapsa: sa_sum[mapsa[id_]] = sa_sum.get(mapsa[id_], 0) + F(v)
for a, v in TB0: assert abs(sa_sum[a]) == abs(F(v)), (a, sa_sum[a], v)

# ---------------------------------------------------------------- kunci.csv
KU = []
cum = dict(ppn_k=F(0), setor=F(0), ppn_m=F(0), pph=F(0), pph25=F(0))
for i, t in enumerate(T):
    x = R[t]
    cum['ppn_k'] += x['ppn_k']; cum['setor'] += x['setor']; cum['ppn_m'] += x['ppn_m']; cum['pph'] += x['pph']; cum['pph25'] += PPH25
    pos = {
        'L1.13.PPH_YTD': x['pph_ytd'], 'L1.13.PPH': x['pph'], 'L1.13.PAJAK_TANGGUHAN': 0, 'L1.13.UTANG_PPH': x['pph_akhir'],
        'L1.13.PPH_FINAL': 0, 'L1.13.SALDO_PPH_FINAL': 0, 'L1.13.PPN_KELUARAN': x['ppn_k'], 'L1.13.DASAR_BELI_LAIN': x['dasar_lain'],
        'L1.13.PPN_MASUKAN': x['ppn_m'], 'L1.13.SETOR_PPN': x['setor'], 'L1.13.SALDO_PPN': x['ppn_akhir'],
        'L1.13.OCI_UKUR_ULANG': 0, 'L1.13.OCI_LINDUNG': 0, 'L1.13.OCI': 0, 'L1.13.AKUM_OCI': 0,
        'L1.13.MODAL': O['modal'], 'L1.13.SALDO_LABA': x['sl'],
        'L1.15.PENDAPATAN': x['pend'], 'L1.15.HPP': x['hpp'], 'L1.15.LABA_KOTOR': x['pend'] - x['hpp'],
        'L1.15.BEBAN_JUAL': x['bj'], 'L1.15.BEBAN_UMUM': x['bu'], 'L1.15.LAIN': x['lain'], 'L1.15.EBIT': x['ebit'],
        'L1.15.PENY_TOTAL': x['peny_tot'], 'L1.15.EBITDA': x['ebitda'], 'L1.15.KEUANGAN': x['keu'], 'L1.15.LSP': x['lsp'],
        'L1.15.LABA_BERSIH': x['lb'], 'L1.15.LABA_KOMPREHENSIF': x['lb'], 'L1.15.KAS': x['kas'], 'L1.15.MK_ASET': x['mka'],
        'L1.15.MK_LIAB': x['mkl'], 'L1.15.TOTAL_ASET': x['aset'], 'L1.15.TOTAL_LIAB': x['liab'], 'L1.15.EKUITAS': x['ek'],
        'L1.15.AK_OPERASI': x['op'], 'L1.15.AK_INVESTASI': x['inv'], 'L1.15.AK_PENDANAAN_DASAR': x['fin0'],
        'L1.15.AK_PENDANAAN': x['fin'], 'L1.15.ARUS_KAS_BERSIH': x['op'] + x['inv'] + x['fin']}
    akun = {
        'KAS': x['kas'], 'PIUTANG': sum(x['piut'].values()), 'CKPN': -sum(x['ckpn'].values()), 'PERS_BAHAN': x['pers_b'],
        'PERS_WIP': x['pers_w'], 'PERS_JADI': x['pers_j'], 'ASET_TETAP': x['fa_h'], 'AKUM': -x['fa_ak'], 'ADP': x['adp'],
        'ROU': x['rou'], 'PREPAID': x['prepaid'], 'UTANG_USAHA': -x['ub'], 'UTANG_LAIN': -x['ul'], 'AKRUAL': -x['akr'],
        'UTANG_THR': -x['thr'], 'UTANG_GAJI': -x['ug'], 'UTANG_BPJS': -x['ubp'], 'UTANG_BONUS': -x['bon'],
        'LIAB_IMBALAN': -x['imb'], 'LIAB_SEWA': -x['liab_sewa'], 'UTANG_BANK': -(x['ki'] + x['rk']),
        'UTANG_PPN': -(O['ppn'] + cum['ppn_k'] - cum['setor']), 'PPN_MASUK': cum['ppn_m'],
        'UTANG_PPH': -(O['pph'] + cum['pph']), 'PPH25': cum['pph25'], 'MODAL': -O['modal']}
    assert akun['UTANG_PPN'] + akun['PPN_MASUK'] == -x['ppn_akhir']
    for k_, v in pos.items(): KU.append([k_, t, rnd(v)])
    for k_, v in akun.items(): KU.append(['AKUN:' + k_, t, rnd(v)])
W(OUT + '/kunci.csv', ['pos', 'periode', 'nilai'], KU)
pl = [r[0] for r in csv.reader(open(OUT + '/POS-LAPORAN.csv'))][1:]
assert set(pl) <= {r[0] for r in KU}, set(pl) - {r[0] for r in KU}
print('pos kunci:', len(KU), 'baris; pos laporan', len(pl), '; isian', len(IS), '; saldo_awal', len(SA))
