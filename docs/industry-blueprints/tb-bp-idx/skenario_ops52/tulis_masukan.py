"""Menulis masukan REKAAN OPS-52 (penyedia tenaga alih daya: satpam, petugas kebersihan, pengemudi, tenaga administrasi,
tenaga produksi dan gudang, promotor penjualan untuk empat kelompok klien), tiga bulan BP Jan-Mar 2027.

Lapis umum berangkat dari masukan OPS-54 (engine sama, E8): baris L1 tanpa kanal disalin; SDM langsung (tenaga ditempatkan),
register aset dan sewa (nama diganti agar sesuai usaha alih daya, besaran disesuaikan), plafon rekening koran, dan beberapa
besaran beban ditulis ulang; baris berkanal (beban jual, piutang, PPN) ditulis baru untuk empat kelompok klien.
Isian engine dan lapis khusus ditulis baru. Isian ditulis pada lapis paling khusus: sel engine yang diisi lapis 3 lewat
masuk_ke tidak diisi langsung (diperiksa di bawah).
Cerita: kenaikan upah minimum 6% berlaku Januari; klausul eskalasi klien manufaktur dan jasa keuangan berlaku Januari,
klien perkantoran Februari, klien ritel Maret (jeda eskalasi menggerus margin). Februari klien ritel menunda program promosi
(posisi promotor turun 40 -> 22); promotor ditahan di daftar gaji sehingga tenaga tetap sempat menganggur. Maret kontrak satpam
baru di klien perkantoran (+10 posisi) dan THR Lebaran dibayar.
Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-54/masukan'
OUT = B + '/OPS-52'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.OPS52.', 'L2.E8.'

SP, KB, PG, AD, PR, PM = 'satpam', 'petugas kebersihan', 'pengemudi', 'tenaga administrasi', 'tenaga produksi dan gudang', 'promotor penjualan'
P = [SP, KB, PG, AD, PR, PM]
MF, KT, RT, KU = 'klien manufaktur', 'klien perkantoran', 'klien ritel', 'klien jasa keuangan'
C = [MF, KT, RT, KU]
TT, GT = 'tenaga penempatan tetap', 'tenaga pengganti dan harian'
R = [TT, GT]
POSK, KEND = 'peralatan pos dan komunikasi', 'kendaraan antar-jemput dan patroli'
S = [POSK, KEND]
SRG = 'seragam dan perlengkapan'
M = [SRG]

# nama register aset dan sewa OPS-54 (laboratorium) diganti agar sesuai usaha alih daya
GANTI = {'a=peralatan uji lama': 'a=peralatan pos dan komunikasi', 'a=kendaraan operasi': 'a=kendaraan antar-jemput',
         'a=peralatan laboratorium baru': 'a=kendaraan patroli baru', 'l=gedung laboratorium': 'l=kantor cabang dan mes'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang54 = rd(SUMBER + '/anggota.csv'); is54 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['p', 'E8', x, ''] for x in P] + [['c', 'E8', x, ''] for x in C] + [['r', 'E8', x, ''] for x in R]
ang += [['s', 'E8', x, ''] for x in S] + [['m', 'E8', x, ''] for x in M]
for a in ang54:                                    # pool dan dimensi lapis umum dari OPS-54
    if a['dimensi'] in 'pcrsm' and a['lingkup'] == 'E8': continue
    nm = GANTI.get(a['dimensi'] + '=' + a['anggota'], a['dimensi'] + '=' + a['anggota']).split('=', 1)[1]
    ang.append([a['dimensi'], a['lingkup'], nm, a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# lapis umum: salin OPS-54 kecuali baris berkanal dan baris yang ditulis ulang di bawah
TULIS_ULANG = ('L1.8.LISTING', 'L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT', 'L1.14.CKPN_PCT', 'L1.14.DSO', 'L1.13.PORSI_KENA_PPN', 'L1.9.TARIF_JAM_HARIAN',
               'L1.8.PROMOSI_DASAR', 'L1.9.IMBALAN_KERJA', 'L1.9.BAYAR_PESANGON')
LANGSUNG = {'L1.9.GAJI_POKOK': 4300000, 'L1.9.TUNJANGAN': 400000, 'L1.9.LEMBUR_PCT': 0.05, 'L1.9.FAKTOR_BONUS': 0}
UBAH_ASET = {('L1.11.HARGA_AWAL', 'a=peralatan pos dan komunikasi'): 900000000, ('L1.11.AKUM_AWAL', 'a=peralatan pos dan komunikasi'): 450000000,
             ('L1.11.UMUR', 'a=peralatan pos dan komunikasi'): 60, ('L1.11.TGL', 'a=peralatan pos dan komunikasi'): '2024-07',
             }
for r in is54:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    idx = GANTI.get(r['indeks'], r['indeks'])
    if r['indeks'] == 'k=LANGSUNG' and r['id'] == 'L1.9.HC_DASAR': continue          # ditulis per bulan di bawah
    if r['indeks'] == 'k=LANGSUNG' and r['id'] in LANGSUNG: r['nilai'] = num(LANGSUNG[r['id']])
    if (r['id'], idx) in UBAH_ASET: r['nilai'] = str(UBAH_ASET[(r['id'], idx)]) if isinstance(UBAH_ASET[(r['id'], idx)], str) else num(UBAH_ASET[(r['id'], idx)])
    if r['id'] == 'L1.12.PLAFON': r['nilai'] = num(3500000000)                       # rekening koran modal kerja penggajian
    if r['id'] == 'L1.11.CAPEX': r['nilai'] = num({'2027-01': 280000000, '2027-02': 140000000}[r['periode']])   # dua kendaraan patroli
    add(r['id'], idx, r['periode'], r['nilai'])
addb('L1.9.HC_DASAR', 'k=LANGSUNG', (484, 484, 492))                  # tenaga penempatan tetap (PKWT) di daftar gaji
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)                          # tenaga pengganti dan harian, per jam
add('L1.8.PROMOSI_DASAR', '', '*', 8000000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 22000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 35000000)                    # kompensasi PKWT promotor yang tidak diperpanjang
add('L1.8.KOMISI_PCT', ix(c=RT), '*', 0.01)                           # komisi agen untuk kontrak promotor ritel
for c, ck, dso, ppn in ((MF, 0.01, 45, 1), (KT, 0.01, 30, 1), (RT, 0.02, 60, 1), (KU, 0.005, 30, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---- engine: hanya sel yang TIDAK diisi lapis khusus
add(E + 'PORSI_PERAN', ix(r=TT), '*', 1); add(E + 'PORSI_PERAN', ix(r=GT), '*', 0)   # seluruh tenaga bulanan adalah tenaga tetap
for r_, ab in ((TT, 1.5), (GT, 0)):
    add(E + 'JAM_SHIFT', ix(r=r_), '*', 8); add(E + 'HARI_ABSEN', ix(r=r_), '*', ab)
for s, u, j, h in ((POSK, 55, 24, 0.03), (KEND, 6, 12, 0.05)):
    add(E + 'UNIT_ALAT', ix(s=s), '*', u); add(E + 'JAM_OPERASI_ALAT', ix(s=s), '*', j); add(E + 'HENTI_ALAT_PCT', ix(s=s), '*', h)
add(E + 'VOL_TAK_TAGIH', ix(p=SP, c=MF), '*', 2)                     # satpam cadangan pos yang tidak tertagih
for c, h in ((MF, 5), (KT, 3), (RT, 5), (KU, 3)): add(E + 'HARI_BELUM_TAGIH', ix(c=c), '*', h)
add(E + 'UM_KONTRAK_TERIMA', ix(c=RT), '2027-03', 120000000)          # uang muka program promosi Maret
add(E + 'BEBAN_JUAL_LAIN', ix(c=KU), '2027-02', 6000000)              # biaya dokumen tender
add(E + 'SELISIH_PAKAI', ix(m=SRG), '*', 0.02)
addb(E + 'HARGA_LOKAL', ix(m=SRG), (350000, 350000, 365000))
add(E + 'DIO_BAHAN', ix(m=SRG), '*', 60)
addb(E + 'PORSI_KAPITAL', '', (0.1, 0.1, 0))                          # pengembangan sistem absensi dan penggajian
add(E + 'MASA_AMORT_PENGEMBANGAN', '', '*', 36)
add(E + 'PORSI_BERSAMA', '', '*', 1)
POOL = {'PEML_ALAT': 6000000, 'KENDARAAN': 12000000, 'LISENSI': 4000000, 'UTIL_OPS': 5000000, 'ASURANSI_OPS': 15000000, 'PELATIHAN': 25000000,
        'PEML_FASILITAS': 4000000}
for g, v in POOL.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
add(E + 'POOL_PEML_ALAT_TARIF', '', '*', 500); add(E + 'POOL_KENDARAAN_TARIF', '', '*', 150)
addb(E + 'POOL_UTIL_OPS_TARIF', '', (300, 300, 320))
for g, v in {'upah tidak langsung': 0.2, 'pemeliharaan dan kalibrasi peralatan': 0.4, 'kendaraan operasional': 0.5, 'utilitas operasi': 0.5}.items():
    add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E + 'KAP_NORMAL', '', '*', 0.9)
for p, l in ((SP, 40), (KB, 60), (PG, 10), (AD, 10), (PR, 30), (PM, 20)): add(E + 'LUAS_JASA', ix(p=p), '*', l)   # gudang perlengkapan per lini

# ---- lapis khusus OPS-52
POS = {(SP, MF): 60, (SP, KT): (40, 40, 50), (SP, RT): 24, (SP, KU): 30,
       (KB, MF): 30, (KB, KT): 50, (KB, RT): 16, (KB, KU): 20,
       (PG, MF): 8, (PG, KT): 12, (PG, KU): 16,
       (AD, MF): 6, (AD, KT): 14, (AD, KU): 24,
       (PR, MF): 70, (PR, RT): 18,
       (PM, RT): (40, 22, 40),
       # FILL_RATE membagi dengan POS_KONTRAK tanpa penjaga: setiap lini x klien harus punya posisi (lihat CATATAN-PAKET, celah 1)
       (PG, RT): 4, (AD, RT): 4, (PR, KT): 2, (PR, KU): 3, (PM, MF): 6, (PM, KT): 2, (PM, KU): 8}
for (p, c), v in POS.items(): addb(K3 + 'POS_KONTRAK', ix(p=p, c=c), v if isinstance(v, tuple) else (v,) * 3)
KOSONG = {(SP, MF): (20, 25, 15), (SP, KT): (10, 8, 60), (SP, RT): (8, 6, 8), (SP, KU): (6, 4, 6), (KB, MF): (15, 12, 15), (KB, KT): (25, 20, 25),
          (KB, RT): (6, 6, 8), (KB, KU): (5, 4, 5), (PG, KT): (4, 3, 4), (PG, KU): (3, 0, 3), (AD, KU): (5, 4, 6), (PR, MF): (40, 30, 45),
          (PR, RT): (10, 8, 12), (PM, RT): (30, 10, 45)}
for (p, c), vs in KOSONG.items(): addb(K3 + 'POSISI_KOSONG_HARI', ix(p=p, c=c), vs)
for p, js, sh, pg in ((SP, 8, (26, 24, 26), 0.08), (KB, 8, (26, 24, 26), 0.1), (PG, 9, (25, 23, 25), 0.06), (AD, 8, (22, 20, 22), 0.05),
                      (PR, 8, (25, 23, 25), 0.1), (PM, 8, (26, 24, 26), 0.07)):
    add(K3 + 'JAM_PER_SHIFT', ix(p=p), '*', js); addb(K3 + 'SHIFT_PER_BULAN', ix(p=p), sh); add(K3 + 'PORSI_PENGGANTI', ix(p=p), '*', pg)
BIAYA = {SP: 7100000, KB: 6650000, PG: 7200000, AD: 6100000, PR: 6700000, PM: 6800000}   # tingkat Desember 2026, sebelum eskalasi
GESER = {MF: 0, KT: 150000, RT: -100000, KU: 250000}                                      # lokasi klien
MARKUP = {(SP, MF): 0.12, (SP, KT): 0.14, (SP, RT): 0.12, (SP, KU): 0.15, (KB, MF): 0.12, (KB, KT): 0.13, (KB, RT): 0.12, (KB, KU): 0.14,
          (PG, MF): 0.12, (PG, KT): 0.13, (PG, KU): 0.15, (AD, MF): 0.12, (AD, KT): 0.13, (AD, KU): 0.15, (PR, MF): 0.10, (PR, RT): 0.11,
          (PM, RT): 0.16, (PG, RT): 0.12, (AD, RT): 0.12, (PR, KT): 0.13, (PR, KU): 0.14, (PM, MF): 0.15, (PM, KT): 0.15, (PM, KU): 0.17}
for (p, c), mk in MARKUP.items():
    add(K3 + 'BIAYA_ORANG', ix(p=p, c=c), '*', BIAYA[p] + GESER[c]); add(K3 + 'MARKUP_FEE', ix(p=p, c=c), '*', F(str(mk)) + F(2, 100))
for c, t in ((MF, '2027-01'), (KT, '2027-02'), (RT, '2027-03'), (KU, '2027-01')): add(K3 + 'ESKALASI_TARIF', ix(c=c), t, 0.06)
SLA = {(SP, KU): (0.02, 0.02, 0.01), (KB, KT): (0.015, 0.025, 0.015), (AD, KU): (0.01, 0.01, 0.01), (PM, RT): (0, 0.03, 0)}
for (p, c), vs in SLA.items(): addb(K3 + 'POTONGAN_SLA_PCT', ix(p=p, c=c), vs)
# rekrutmen dan pergantian tenaga
for p, kel, tam, kand, bk, srg in ((SP, (4, 5, 5), (0, 0, 10), (30, 25, 70), 150000, 3), (KB, (5, 4, 6), (0, 0, 0), (25, 20, 30), 100000, 2),
                                   (PG, (1, 1, 1), (0, 0, 0), (8, 6, 8), 250000, 2), (AD, (1, 1, 2), (0, 0, 0), (10, 8, 15), 200000, 2),
                                   (PR, (6, 5, 7), (0, 0, 0), (30, 25, 35), 100000, 2), (PM, (3, 3, 4), (0, 0, 0), (15, 12, 18), 120000, 3)):
    addb(K3 + 'KELUAR_ORANG', ix(p=p), kel); addb(K3 + 'PENAMBAHAN_ORANG', ix(p=p), tam); addb(K3 + 'KANDIDAT_DIPROSES', ix(p=p), kand)
    add(K3 + 'BIAYA_PER_KANDIDAT', ix(p=p), '*', bk); add(K3 + 'SET_SERAGAM_ORANG', ix(p=p), '*', srg)
# peralatan per orang-bulan ditempatkan
for (p, s), v in {(SP, POSK): 180, (PG, POSK): 20, (SP, KEND): 4, (PR, KEND): 8, (KB, KEND): 2}.items():
    add(K3 + 'JAM_ALAT_PENEMPATAN', ix(p=p, s=s), '*', v)
# lembur tenaga tetap: dibayar dan tertagih (pengganti dibayar per jam aktual; lembur pengganti tidak diisi)
addb(K3 + 'JAM_LEMBUR_DIBAYAR', ix(r=TT), (1500, 1300, 1700)); addb(K3 + 'JAM_LEMBUR_TERTAGIH', ix(r=TT), (1200, 1000, 1450))
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
sa54 = {(r['id'], GANTI.get(r['indeks'], r['indeks'])): r['nilai'] for r in rd(SUMBER + '/saldo_awal.csv')}
sa54.update({('L1.11.HARGA', 'a=peralatan pos dan komunikasi'): '900000000', ('L1.11.AKUM', 'a=peralatan pos dan komunikasi'): '450000000',
             ('L1.12.PINJAMAN', 'f=kredit investasi'): '1200000000', ('L1.12.PINJAMAN', 'f=rekening koran'): '400000000',
             ('L1.9.UTANG_GAJI', 'k=LANGSUNG'): '370000000', ('L1.9.UTANG_BPJS', 'k=LANGSUNG'): '75000000',
             ('L1.9.UTANG_THR', 'k=LANGSUNG'): '1720000000', ('L1.9.UTANG_BONUS', 'k=LANGSUNG'): '0', ('L1.9.LIAB_IMBALAN', ''): '650000000',
             ('L1.13.SALDO_PPN', ''): '330000000'})
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 1600000000)
for c, p_, ck in ((MF, 2200000000, 22000000), (KT, 1000000000, 10000000), (RT, 1600000000, 32000000), (KU, 850000000, 4250000)):
    sa('L1.14.PIUTANG', ix(c=c), p_); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for c, ab in ((MF, 230000000), (KT, 80000000), (RT, 120000000), (KU, 70000000)):
    sa(E + 'ASET_BELUM_TAGIH', ix(c=c), ab); sa(E + 'PDPT_MUKA', ix(c=c), 0)
sa(E + 'STOK_UNIT', ix(m=SRG), 120); sa(E + 'SALDO_BAHAN', ix(m=SRG), 120 * 345000)
sa(E + 'UM_DINAS', '', 0); sa(E + 'SALDO_PENGEMBANGAN', '', 60000000)
for (id_, idx), v in sa54.items():                 # register aset, sewa, pinjaman, akrual, SDM, pajak, modal: dari OPS-54 (disesuaikan)
    if id_.startswith(('L1.11.', 'L1.12.', 'L1.9.', 'L1.13.', 'L1.14.UTANG_', 'L1.14.UM_PEMASOK')) and id_ != 'L1.13.SALDO_LABA':
        sa(id_, idx, F(v))
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'K8_PERS_HABIS', E + 'ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK',
         E + 'PDPT_MUKA': 'K8_LIAB_MUKA', E + 'UM_DINAS': 'K8_UM_DINAS', E + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS',
         'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN',
         'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'K8_LIAB_MUKA', 'UTANG_GAJI',
          'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ == E + 'STOK_UNIT': continue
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
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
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
for id_, idx, _ in SA:
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); assert (d, a) in angset, (id_, kv)
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
