"""Menulis masukan REKAAN OPS-35 (distributor barang teknik industri: bearing, valve dan kabel, bahan kimia, alat safety; barang impor
dijual lewat penawaran (RFQ) ke pabrik, proyek, dan stockist), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-31 (disalin; kanal, aset, sewa, SDM, dan modal kerja disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung.
Cerita: semua barang dibeli dalam USD (pemasok impor langsung dan pemasok lokal yang menagih dalam USD). Harga jual = landed cost penawaran
(kurs penawaran tetap) x (1 + markup kanal). Kurs aktual naik Februari dan sedikit turun Maret, sehingga margin tertekan.
Februari stok valve dan kabel ditambah untuk proyek; Maret RFQ proyek dan pabrik turun (sesudah kuartal pertama), sehingga gudang sempat menganggur.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-31/masukan'
OUT = B + '/OPS-35'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS35.', 'L2.E1.'

P = ['bearing dan perkakas', 'valve dan kabel', 'bahan kimia', 'alat safety dan suku cadang']
C = ['pabrik', 'proyek', 'stockist dan reseller']
RR = ['pemasok impor', 'pemasok lokal']
S = ['terima', 'simpan', 'ambil dan kemas', 'muat dan kirim', 'retur']
# muat dan kirim dibayar per jam: jam awak per trip (lapis khusus) masuk lewat jam orang aktivitas ini
BASIS = {'terima': 'BORONG', 'simpan': 'BULANAN', 'ambil dan kemas': 'JAM', 'muat dan kirim': 'JAM', 'retur': 'JAM'}
GANTI = {'ruang pamer': 'kantor penjualan cabang', 'perlengkapan toko baru': 'forklift dan rak baru'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang31 = rd(SUMBER + '/anggota.csv'); is31 = rd(SUMBER + '/isian.csv'); sa31 = rd(SUMBER + '/saldo_awal.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E1', p, ''] for p in P] + [['c', 'E1', c, ''] for c in C] + [['r', 'E1', r, ''] for r in RR]
ang += [['s', 'E1', s, f'L2.E1.BASIS_UPAH={BASIS[s]}'] for s in S]
for a in ang31:                                    # pool dan seluruh dimensi lapis umum dari OPS-31 (tanpa layanan v: paket ini tidak menjual jasa)
    if a['dimensi'] in 'pcrsv' and a['lingkup'] == 'E1': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v: add(id_, idx, t, v)

# lapis umum: salin OPS-31 kecuali baris berkanal (ditulis ulang di bawah) dan baris yang disesuaikan
UBAH_L1 = {'L1.8.LISTING', 'L1.14.DSO', 'L1.14.CKPN_PCT', 'L1.14.UM_PELANGGAN', 'L1.13.PORSI_KENA_PPN', 'L1.12.BAYAR_SEWA', 'L1.13.PPH25', 'L1.13.DIVIDEN',
           'L1.9.HC_DASAR', 'L1.14.DPO_BAHAN', 'L1.12.KAS_MIN', 'L1.8.PROMOSI_DASAR', 'L1.13.PORSI_PPN_MASUKAN', 'L1.10.SEWA_KANTOR_DASAR', 'L1.9.GAJI_POKOK',
           'L1.14.UM_PEMASOK', 'L1.12.PLAFON', 'L1.10.PROFESIONAL_DASAR'}
for r in is31:
    if not r['id'].startswith('L1.') or r['id'] in UBAH_L1: continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
HC = {'LANGSUNG': 10, 'TIDAK_LANGSUNG': 4, 'STAF_PABRIK': 4, 'JUAL': 18, 'UMUM': 9}   # JUAL: sales engineer, admin penjualan, dan penagihan
for k, v in HC.items(): add('L1.9.HC_DASAR', ix(k=k), '*', v)
GP = {'LANGSUNG': 4200000, 'TIDAK_LANGSUNG': 4500000, 'STAF_PABRIK': 7500000, 'JUAL': 8000000, 'UMUM': 9000000}
for k, v in GP.items(): add('L1.9.GAJI_POKOK', ix(k=k), '*', v)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l='kantor penjualan cabang'), t, 15000000)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan dan umum'), '*', 25000000)
add('L1.10.PROFESIONAL_DASAR', ix(d='keuangan dan umum'), '*', 20000000)        # konsultan pajak, audit, dan kepabeanan
for t in T: add('L1.13.PPH25', '', t, 70000000)
add('L1.13.DIVIDEN', '', '2027-03', 500000000)
add('L1.8.PROMOSI_DASAR', '', '*', 30000000)                                     # katalog, pameran, dan sampel
for t, v in zip(T, (12000000, 12000000, 8000000)): add('L1.8.LISTING', ix(c='stockist dan reseller'), t, v)   # program pajang di toko stockist
add('L1.14.DPO_BAHAN', '', '*', 30)
add('L1.12.KAS_MIN', '', '*', 1500000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.95)
for c, v in zip(C, (45, 60, 30)): add('L1.14.DSO', ix(c=c), '*', v)
for c, v in zip(C, (0.003, 0.01, 0.005)): add('L1.14.CKPN_PCT', ix(c=c), '*', v)
for t, v in zip(T, (250000000, 400000000, 200000000)): add('L1.14.UM_PELANGGAN', ix(c='proyek'), t, v)   # uang muka kontrak proyek
for t, v in zip(T, (20000000, 20000000, 15000000)): add('L1.14.UM_PEMASOK', '', t, v)                     # uang muka jasa forwarder
for c in C: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
for t, v in zip(T, (16000, 16350, 16200)): add('L1.1.KURS', '', t, v)                                     # kurs aktual Rp per USD

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
for p, vs in zip(P, ((0.004, 0.006, 0.008), (0.006, 0.01, 0.006), (0.003, 0.004, 0.005), (0.008, 0.01, 0.012))):
    for c, v in zip(C, vs): add(E + 'RETUR_PCT', ix(p=p, c=c), '*', v)
for p, v in zip(P, (0.8, 0.6, 0.5, 0.7)): add(E + 'LAYAK_PCT', ix(p=p), '*', v)
add(E + 'PROMO_PCT', ix(p='alat safety dan suku cadang', c='stockist dan reseller'), '*', 0.02)        # program bundling ke reseller
add(E + 'KOMISI_SALURAN_PCT', ix(c='proyek'), '*', 0.015)                                                # fee agen proyek
addb(E + 'BEBAN_JUAL_LAIN', ix(c='proyek'), (25000000, 30000000, 20000000))                             # biaya tender dan jaminan penawaran
for c, ud, kp, pk, ta in zip(C, (120, 80, 300), (1200, 600, 2000), (1200, 1200, 1200), (2500, 3500, 1800)):
    add(E + 'UKURAN_DROP', ix(c=c), '*', ud); add(E + 'KAP_MUAT', ix(c=c), '*', kp)
    add(E + 'PERAWATAN_KM', ix(c=c), '*', pk); add(E + 'TARIF_ANGKUT', ix(c=c), '*', ta)
add(E + 'HARGA_BBM', '', '*', 6800)
KAPS = {  # shift, jam per shift, lini, kapasitas unit per jam, orang per lini, henti
    'terima': (1, 8, 1, 260, 2, 0.05), 'simpan': (1, 8, 1, 300, 1, 0), 'ambil dan kemas': (1, 8, 1, 260, 2, 0.1),
    'muat dan kirim': (1, 8, 1, 300, 3, 0.05), 'retur': (1, 8, 1, 20, 1, 0)}
for s, (sh, js, li, kj, ol, h) in KAPS.items():
    add(E + 'SHIFT', ix(s=s), '*', sh); add(E + 'JAM_SHIFT', ix(s=s), '*', js); add(E + 'LINI', ix(s=s), '*', li)
    add(E + 'KAP_JAM', ix(s=s), '*', kj); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ol); add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s])
    if h: add(E + 'HENTI_PCT', ix(s=s), '*', h)
for s, v in (('terima', 1), ('simpan', 1)): add(E + 'BOBOT_MASUK', ix(s=s), '*', v)
for s, v in (('ambil dan kemas', 1), ('muat dan kirim', 1)): add(E + 'BOBOT_KELUAR', ix(s=s), '*', v)
for s, v in (('retur', 1), ('simpan', 0.5)): add(E + 'BOBOT_RETUR', ix(s=s), '*', v)
add(E + 'TARIF_BORONG', ix(s='terima'), '*', 400)
JM = {'terima': (0.002, 0.006, 0.0008, 0.002), 'simpan': (0.001, 0.003, 0.0005, 0.001), 'ambil dan kemas': (0.004, 0.01, 0.0015, 0.004)}
JO = {'terima': (0.004, 0.012, 0.0015, 0.004), 'simpan': (0.002, 0.006, 0.001, 0.002), 'ambil dan kemas': (0.008, 0.02, 0.003, 0.008),
      'retur': (0.05, 0.12, 0.03, 0.05)}                                # muat dan kirim: dari jam awak per trip (lapis khusus)
for s, vs in JM.items():
    for p, v in zip(P, vs): add(E + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for s, vs in JO.items():
    for p, v in zip(P, vs): add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
add(E + 'HC_HARIAN', '', '*', 3)
for p, v in zip(P, (0.002, 0.012, 0.0012, 0.004)): add(E + 'RUANG_UNIT', ix(p=p), '*', v)     # m3 per unit
add(E + 'KAP_RUANG', '', '*', 1600)
add(E + 'KAP_NORMAL', '', '*', 0.85)
for p, v in (('bahan kimia', 0.002), ('alat safety dan suku cadang', 0.001)): add(E + 'HAPUS_PCT', ix(p=p), '*', v)   # kedaluwarsa dan model lama
PORSI_PR = {('bearing dan perkakas', 'pemasok impor'): 0.8, ('bearing dan perkakas', 'pemasok lokal'): 0.2, ('valve dan kabel', 'pemasok impor'): 1,
            ('bahan kimia', 'pemasok impor'): 0.5, ('bahan kimia', 'pemasok lokal'): 0.5, ('alat safety dan suku cadang', 'pemasok lokal'): 1}
for (p, r), v in PORSI_PR.items(): add(E + 'PORSI_PRINSIPAL', ix(p=p, r=r), '*', v)
for p, v in zip(P, (0.7, 0.8, 0.3, 0.5)): add(E + 'KLAIM_RUSAK_PCT', ix(p=p), '*', v)
for r, tol, ht in zip(RR, (0.03, 0.05), (60, 30)):
    add(E + 'TOLAK_PCT', ix(r=r), '*', tol); add(E + 'HARI_TAGIH_KLAIM', ix(r=r), '*', ht)
for p, v in (('bearing dan perkakas', 3000), ('valve dan kabel', 12000)): add(E + 'INSENTIF_UNIT', ix(p=p), '*', v)   # insentif volume prinsipal
addb(E + 'PP_UNIT', ix(p='alat safety dan suku cadang'), (0, 0, 8000))                                                 # kompensasi model lama Maret
for p, v in zip(P, (300, 900, 1200, 600)): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'LISTRIK': 22000000, 'AIR': 4000000, 'PEML_ALAT': 8000000, 'PEML_BANG': 7000000, 'KEAMANAN': 18000000, 'MUTU': 6000000, 'ASURANSI_STOK': 20000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 12000, 'AIR': 1500, 'PEML_ALAT': 6000}.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)   # tarif pool mengikuti jam alat
for g, v in {'SDM tidak langsung': 0.2, 'listrik': 0.4, 'air dan utilitas': 0.5, 'pemeliharaan alat': 0.4}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---- lapis khusus OPS-35
# RFQ dan hit rate: Maret RFQ pabrik dan proyek turun sesudah kuartal pertama
RFQ = {'bearing dan perkakas': (9000, 4000, 6000), 'valve dan kabel': (1500, 2400, 800), 'bahan kimia': (40000, 8000, 15000),
       'alat safety dan suku cadang': (6000, 5000, 4000)}
MUSIM = {'pabrik': (1, 1.02, 0.78), 'proyek': (1, 1.05, 0.65), 'stockist dan reseller': (1, 0.95, 0.9)}
for p, vs in RFQ.items():
    for c, v in zip(C, vs): addb(K3 + 'UNIT_RFQ', ix(p=p, c=c), tuple(round(F(v) * F(str(m))) for m in MUSIM[c]))
for c, h, mk, th, dr, ps, km, bb, jt, tol in zip(C, (0.45, 0.25, 0.6), (0.30, 0.24, 0.16), (0.03, 0.08, 0.05), (6, 3, 5), (0.8, 0.5, 0.9),
                                             (60, 110, 45), (0.12, 0.14, 0.12), (9, 11, 8), (90000, 160000, 40000)):
    add(K3 + 'HIT_RATE', ix(c=c), '*', h); add(K3 + 'MARKUP_TARGET', ix(c=c), '*', mk); add(K3 + 'PORSI_TAHAN_KREDIT', ix(c=c), '*', th)
    add(K3 + 'DROP_RUTE', ix(c=c), '*', dr); add(K3 + 'PORSI_ARMADA_SENDIRI', ix(c=c), '*', ps); add(K3 + 'KM_RUTE', ix(c=c), '*', km)
    add(K3 + 'BBM_KM', ix(c=c), '*', bb); add(K3 + 'JAM_TRIP', ix(c=c), '*', jt); add(K3 + 'TOL_PER_TRIP', ix(c=c), '*', tol)
for p in P:                                                   # diskon PO: proyek besar dan stockist mendapat potongan
    for c, v in zip(C, (0.02, 0.04, 0.03)): add(K3 + 'DISKON_PO', ix(p=p, c=c), '*', v)
# harga dan landed cost: semua barang ditagih dalam USD
add(K3 + 'KURS_PENAWARAN', '', '*', 16000)
for p, usd, bea, fr, pj, pf in zip(P, (12, 45, 3.2, 8), (0.05, 0.075, 0.05, 0.1), (6000, 20000, 2000, 4000), (2500, 8000, 800, 1500),
                                  (0.96, 0.92, 0.98, 0.95)):
    add(K3 + 'HARGA_USD_PEMASOK', ix(p=p), '*', usd); add(K3 + 'BEA_PUNGUTAN_PCT', ix(p=p), '*', bea)
    add(K3 + 'FREIGHT_UNIT', ix(p=p), '*', fr); add(K3 + 'PPJK_UNIT', ix(p=p), '*', pj); add(K3 + 'PEMENUHAN_STOK', ix(p=p), '*', pf)
# pembelian dan stok
for p, lt, sk, pd, tb, rs, kr, so, ul, nrv, pb in zip(P, (30, 45, 21, 14), (30, 30, 14, 21), (10, 14, 7, 7), ((0, 0, 0), (0, 10, 0), (0, 0, 0), (0, 0, 0)),
                                                     (0.002, 0.003, 0.004, 0.002), (0.002, 0.001, 0.003, 0.002), (0.001, 0.001, 0.002, 0.002),
                                                     (0.06, 0.1, 0.05, 0.12), (0.25, 0.3, 0.4, 0.35), (0.4, 0.5, 0, 0)):
    add(K3 + 'LEAD_TIME_PRINSIPAL', ix(p=p), '*', lt); add(K3 + 'SIKLUS_PESAN_SKU', ix(p=p), '*', sk); add(K3 + 'HARI_PENGAMAN_DASAR', ix(p=p), '*', pd)
    if any(tb): addb(K3 + 'HARI_STOK_TAMBAH', ix(p=p), tb)
    add(K3 + 'RUSAK_TERIMA_PCT', ix(p=p), '*', rs); add(K3 + 'KURANG_TERIMA_PCT', ix(p=p), '*', kr)
    add(K3 + 'SELISIH_OPNAME_PCT', ix(p=p), '*', so); add(K3 + 'PORSI_UMUR_LAMA', ix(p=p), '*', ul); add(K3 + 'NRV_POTONGAN', ix(p=p), '*', nrv)
    if pb: add(K3 + 'PORSI_STOK_DIBIAYAI', ix(p=p), '*', pb)
add(K3 + 'BUNGA_MODAL_KERJA', '', '*', 0.105)
for r, rb in zip(RR, (0.015, 0.01)): add(K3 + 'RABAT_PRINSIPAL_PCT', ix(r=r), '*', rb)
for t, v in zip(T, (900000000, 1300000000, 700000000)): add(K3 + 'UANG_MUKA_PEMASOK', ix(r='pemasok impor'), t, v)   # LC dan uang muka impor
for t, v in zip(T, (100000000, 100000000, 100000000)): add(K3 + 'UANG_MUKA_PEMASOK', ix(r='pemasok lokal'), t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
KURS0 = 16000
LANDED = {p: F(str(u)) * KURS0 * (1 + F(str(b))) + fr + pj for p, u, b, fr, pj in
          zip(P, (12, 45, 3.2, 8), (0.05, 0.075, 0.05, 0.1), (6000, 20000, 2000, 4000), (2500, 8000, 800, 1500))}
STOK = dict(zip(P, (19000, 4000, 54000, 11000)))                   # sekitar 60-80 hari penjualan
HPP0 = {p: round(LANDED[p] * F('0.985')) for p in P}               # rata-rata tertimbang pembuka sedikit di bawah landed cost (rabat)
DAGANG = {p: STOK[p] * HPP0[p] for p in P}
UL = dict(zip(P, (F('0.06'), F('0.1'), F('0.05'), F('0.12')))); NRV = dict(zip(P, (F('0.25'), F('0.3'), F('0.4'), F('0.35'))))
PENY0 = {p: round(DAGANG[p] * UL[p] * NRV[p]) for p in P}
O = dict(kas=2500000000, piutang=dict(zip(C, (5200000000, 2600000000, 1900000000))), ckpn=dict(zip(C, (15600000, 26000000, 9500000))),
         piut_pr=dict(zip(RR, (180000000, 40000000))), um_pr=dict(zip(RR, (800000000, 100000000))),
         pembiayaan=round(DAGANG['bearing dan perkakas'] * F('0.4') + DAGANG['valve dan kabel'] * F('0.5')),
         utang_bahan=5200000000, um_pelanggan=dict(zip(C, (0, 300000000, 0))), modal=5000000000)
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
GANTI_SA = {'L1.15.KAS', 'L1.14.PIUTANG', 'L1.14.CKPN_SALDO', 'L1.14.UM_PELANGGAN', 'L2.E1.STOK_UNIT', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
            'L2.E1.PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN', 'L1.14.UTANG_BAHAN', 'L1.13.MODAL', 'L1.13.SALDO_LABA',
            'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR'}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), O['piutang'][c]); sa('L1.14.CKPN_SALDO', ix(c=c), O['ckpn'][c])
for p in P: sa('L2.E1.STOK_UNIT', ix(p=p), STOK[p]); sa('L2.E1.SALDO_DAGANG', ix(p=p), DAGANG[p]); sa('L2.E1.PENYISIHAN_SALDO', ix(p=p), PENY0[p])
for r in RR: sa('L2.E1.PIUTANG_PRINSIPAL', ix(r=r), O['piut_pr'][r]); sa('L2.E1.UM_PRINSIPAL', ix(r=r), O['um_pr'][r])
sa('L2.E1.SALDO_PEMBIAYAAN', '', O['pembiayaan']); sa('L1.14.UTANG_BAHAN', '', O['utang_bahan'])
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), O['um_pelanggan'][c])
sa('L1.13.MODAL', '', O['modal'])
# utang gaji, BPJS, dan THR per kelompok dari jumlah karyawan dan gaji paket ini (upah Desember = gaji pokok); THR terakru 9 bulan
for k in HC:
    upah = HC[k] * GP[k]
    for id_, v in (('L1.9.UTANG_GAJI', upah * 5 // 31), ('L1.9.UTANG_BPJS', round(upah * F('0.1024') * 10 / 31)), ('L1.9.UTANG_THR', upah * 9 // 12)):
        sa(id_, ix(k=k), v)
GESER = {'L1.14.UTANG_LAIN': 600000000, 'L1.12.AKRUAL': 80000000, 'L1.13.SALDO_PPN': 250000000, 'L1.12.PINJAMAN': None}
PINJ = {'f=kredit investasi': 1200000000, 'f=rekening koran': 1000000000}
for r in sa31:                                      # sisa lapis umum dari OPS-31 (aset, pinjaman, pajak, akrual)
    if r['id'] in GANTI_SA: continue
    v = PINJ[r['indeks']] if r['id'] == 'L1.12.PINJAMAN' else GESER.get(r['id'], r['nilai'])
    sa(r['id'], ganti(r['indeks']), v)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L2.E1.SALDO_DAGANG': 'PERS_DAGANG',
         'L2.E1.PENYISIHAN_SALDO': 'PENYISIHAN_PERS', 'L2.E1.PIUTANG_PRINSIPAL': 'PIUTANG_PRINSIPAL', 'L2.E1.UM_PRINSIPAL': 'UM_PRINSIPAL',
         'L2.E1.SALDO_PEMBIAYAAN': 'UTANG_PEMBIAYAAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'PENYISIHAN_PERS', 'AKUM', 'UTANG_PEMBIAYAAN', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL',
          'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ == 'L2.E1.STOK_UNIT': continue
    a = mapsa[id_]; TB[a] = TB.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB.values())                             # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
angset = {(a[0], a[2]) for a in ang}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.'), id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); assert (d, a) in angset, (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
