"""Menulis masukan REKAAN OPS-69 (penyiaran dan TV berbayar terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E5 (kapasitas per satuan waktu): stasiun siaran - detik slot iklan (kapasitas detik per hari) dan paket lisensi dan hak siar
           (paket per bulan). Kanal milik engine ini: agensi iklan dan sponsor, mitra lisensi dan distributor hak. Blok konsesi E5 dipakai untuk
           hak penggunaan frekuensi (aset takberwujud, garis lurus atas sisa masa izin), royalti musik, dan bagi hasil pemilik hak; blok konten
           untuk pustaka program dan film (amortisasi menurut pola tayang, penurunan nilai).
  engine E10 (pelanggan berlangganan): TV berbayar dan layanan streaming - pelanggan, ARPU, churn, pay-per-view (jenjang), dekoder bundel dan
           dekoder dipasang, aktivasi, prabayar, komisi, sewa transponder, pool platform. Kanal milik engine ini: langganan TV berbayar dan
           langganan layanan streaming.
Aliran antar-engine: (1) PENJUALAN INTERNAL: 25% paket lisensi ditagih stasiun (E5, kanal mitra lisensi) dipasok ke platform streaming E10
(PORSI_INTERNAL E5) dan dicatat E10 sebagai biaya pasokan (VOL_DISTRIBUSI x BIAYA_PASOKAN_UNIT = paket internal x tarif paket), dieliminasi sekali
di laporan; (2) biaya bersama lapis umum (SDM langsung, tidak langsung, staf, penyusutan aset siaran) dibagi PORSI_BERSAMA 60% stasiun, 40% platform;
(3) kanal dipakai bersama: keempat kanal terdaftar di kedua engine dan lapis umum (piutang, CKPN, PPN per kanal membaca L2.IF jumlah kedua engine),
kanal milik engine lain dikosongkan (cek lapis khusus CEK_KEPEMILIKAN_KANAL); (4) sewa transponder dipikul paket E10 menurut porsi (lapis khusus).
Lapis umum berangkat dari masukan OPS-40 (engine E5 sama): baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-69'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E10 = 'L3.OPS69.', 'L2.E5.', 'L2.E10.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
DS, PL = 'detik slot iklan', 'paket lisensi dan hak siar'
AG, ML, TV, ST = 'agensi iklan dan sponsor', 'mitra lisensi dan distributor hak', 'langganan TV berbayar', 'langganan layanan streaming'
C = [AG, ML, TV, ST]                                                     # kanal bersama: daftar sama di lapis umum dan kedua engine
LT, PB, LP = 'layanan tambahan tidak dipakai', 'perlengkapan siaran tidak dipakai', 'listrik pemancar'
HF, RM, BH = 'hak penggunaan frekuensi siaran', 'royalti hak cipta musik', 'bagi hasil pemilik hak lisensi'
JS, JL = 'judul produksi sendiri', 'judul lisensi pihak ketiga'
G5 = ['upah tidak langsung siaran', 'gaji staf siaran', 'penyusutan peralatan siaran', 'listrik pemancar', 'air fasilitas siaran', 'pemeliharaan peralatan siaran',
      'pemeliharaan bangunan studio', 'kebersihan dan keamanan studio', 'kepatuhan dan mutu siaran', 'asuransi siaran']          # urutan SUSUN_g E5
PTV, PST = 'paket TV berbayar', 'paket layanan streaming'
JD, DK, PS, TR, FT = 'jenjang dasar', 'perangkat penerima dan dekoder', 'platform siaran dan streaming', 'sewa transponder dan menara', 'fase teknologi tidak dipakai'
G10 = ['biaya SDM operasi platform', 'upah tidak langsung platform', 'gaji staf platform', 'penyusutan fasilitas platform', 'pusat data dan distribusi digital',
       'keamanan siber', 'pemeliharaan platform', 'asuransi platform']                                                         # urutan SUSUN_g E10
GANTI = {'bangunan gudang berpendingin': 'menara dan pemancar', 'mesin pendingin': 'peralatan studio dan master control', 'rak dan pendingin baru': 'peralatan siaran baru',
         'forklift sewa': 'gedung studio sewa'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['t', 'E5', t, 'L2.E5.BASIS_UPAH=BULANAN'] for t in (DS, PL)] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', LT, ''], ['m', 'E5', PB, ''], ['j', 'E5', LP, '']]
ang += [['o', 'E5', o, ''] for o in (HF, RM, BH)] + [['w', 'E5', w, ''] for w in (JS, JL)] + [['g', 'E5', g, ''] for g in G5]
ang += [['o', 'E10', o, ''] for o in (PTV, PST)] + [['c', 'E10', c, ''] for c in C] + [['t', 'E10', JD, ''], ['v', 'E10', DK, ''], ['w', 'E10', PS, ''], ['y', 'E10', TR, ''],
                                                                                    ['h', 'E10', FT, '']] + [['g', 'E10', g, ''] for g in G10]
for a in ang40:                                                           # dimensi lapis umum dari OPS-40, aset dan sewa dinamai ulang
    if a['lingkup'] == 'E5': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ------------------------------------------------------------------ isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'; None dilewati
    if not isinstance(vs, (list, tuple)): vs = [vs] * 3
    if len(set(vs)) == 1:
        if vs[0] is not None: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ---- lapis umum: salin OPS-40 kecuali baris yang ditulis ulang
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29',
               'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
for r in is40:                                                            # sewa dan aset: hanya baris tanpa angka skala yang disalin, nama diganti
    if r['id'] in ('L1.12.HARI_AKRUAL', 'L1.12.MASA_MANFAAT', 'L1.12.TUJUAN_SEWA', 'L1.12.DISKONTO'):
        idx = r['indeks']
        for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
        add(r['id'], idx, r['periode'], r['nilai'])
add('L1.1.KURS', '', '*', 16200)
SDM = {'LANGSUNG': (110, 9000000, 1500000), 'TIDAK_LANGSUNG': (35, 7500000, 1000000), 'STAF_PABRIK': (24, 15000000, 3000000), 'JUAL': (30, 12000000, 3000000),
       'UMUM': (40, 15000000, 4000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 40 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 60 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 20 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 45 * J), ('UTIL_KANTOR', 18 * J), ('PROFESIONAL', 120 * J), ('ATK', 8 * J), ('TI', 60 * J), ('KOMUNIKASI', 25 * J),
             ('PERJALANAN', 30 * J), ('IZIN', 35 * J), ('ASURANSI', 12 * J), ('BANK', 6 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 300 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 150 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 50 * J)   # sengketa penyiaran (F_PROVISI_DENDA)
add('L1.15.LAIN_LAIN', '', '2027-03', 25 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 15 * J)
# beban penjualan: promosi langganan dan program; tanpa komisi lapis umum (komisi agensi = potongan di E5, komisi pelanggan = aset komisi E10)
addb('L1.8.PROMOSI_DASAR', '', (1100 * J, 900 * J, 1300 * J))
for c, ck, dso in ((AG, 0.02, 60), (ML, 0.01, 45), (TV, 0.03, 20), (ST, 0.005, 7)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'menara dan pemancar': ('PABRIK', 180, 1500 * J, '2021-01', 36 * M9, 13 * M9),
    'peralatan studio dan master control': ('PABRIK', 84, 600 * J, '2023-07', 18 * M9, 7 * M9),
    'peralatan siaran baru': ('PABRIK', 84, 200 * J, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 150 * J, '2023-01', 1200 * J, 600 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 900 * J, 450 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='peralatan siaran baru'), '2027-01', 1800 * J); add('L1.11.CAPEX', ix(a='peralatan siaran baru'), '2027-02', 900 * J)
add('L1.11.BULAN_SIAP', ix(a='peralatan siaran baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 700 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 600 * J)                    # premi asuransi siaran dan aset setahun
add('L1.12.MULAI_SEWA', ix(l='gedung studio sewa'), '*', '2027-02'); add('L1.12.MASA_SEWA', ix(l='gedung studio sewa'), '*', 36)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='gedung studio sewa'), t, 90 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 500 * J)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 15 * M9); add('L1.12.KAS_MIN', '', '*', 4 * M9)
for t in T: add('L1.13.PPH25', '', t, 900 * J); add('L1.13.KOREKSI', '', t, 40 * J)
for t, v in zip(T, (420 * J, 440 * J, 455 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 900 * J); add('L1.13.DIVIDEN', '', '2027-03', 4 * M9)

# ================================================================== ENGINE E5 (stasiun siaran) - lapis khusus lebih dahulu
# Februari sepi pemasang iklan (awal tahun, bulan pendek, satu hari pemancar dirawat) -> okupansi di bawah normal, kapasitas menganggur
add(K3 + 'DETIK_IKLAN_TERSEDIA', '', '*', 9000); add(K3 + 'PUTARAN_IKLAN', '', '*', 1)
add(K3 + 'PAKET_LISENSI_TERSEDIA', '', '*', 24)
addb(K3 + 'DETIK_DIPESAN', '', (205000, 150000, 228000)); addb(K3 + 'PAKET_DIPESAN', '', (18, 16, 20))
addb(K3 + 'TARIF_DETIK', '', (46000, 46000, 48000)); add(K3 + 'TARIF_PAKET', '', '*', 90 * J)
addb(K3 + 'HARI_TUTUP_E5', ix(t=DS), (0, 1, 0))
add(K3 + 'UNIT_TUTUP_E5', ix(t=PL), '2027-03', 2)                    # dua paket ditarik dari katalog untuk negosiasi ulang hak
add(K3 + 'LUAS_UNIT_E5', ix(t=DS), '*', 0.2); add(K3 + 'LUAS_UNIT_E5', ix(t=PL), '*', 25)
add(K3 + 'MIN_TAGIH_E5', ix(t=PL, c=ML), '*', 17)                    # kontrak mitra minimum 17 paket per bulan (berlaku di Februari)
add(K3 + 'DISKON_PCT_E5', ix(t=DS, c=AG), '*', 0.15)                 # komisi agensi dan diskon volume
add(K3 + 'KLAIM_PCT_E5', ix(t=DS, c=AG), '*', 0.005)                 # tayang ulang atas iklan gagal tayang
addb(K3 + 'TERIMA_MUKA_E5', ix(c=AG), (600 * J, 0, 450 * J)); add(K3 + 'MASA_MUKA_E5', ix(c=AG), '*', 3)
add(K3 + 'DEPOSIT_TERIMA_E5', ix(c=AG), '2027-01', 150 * J); add(K3 + 'DEPOSIT_KEMBALI_E5', ix(c=AG), '2027-03', 50 * J)
add(K3 + 'DEPOSIT_POTONG_E5', ix(c=AG), '2027-02', 10 * J)
add(K3 + 'HARI_BELUM_TAGIH_E5', ix(c=AG), '*', 6)
for k, v in (('LISTRIK', 380 * J), ('AIR', 25 * J), ('PEML_ALAT', 300 * J), ('PEML_BANG', 110 * J), ('KEBERSIHAN', 85 * J), ('MUTU', 70 * J), ('ASURANSI', 90 * J)):
    add(K3 + f'POOL_{k}_DASAR_E5', '', '*', v)
for g, v in {'upah tidak langsung siaran': 0.1, 'listrik pemancar': 0.3, 'air fasilitas siaran': 0.4, 'pemeliharaan peralatan siaran': 0.3}.items():
    add(K3 + 'POOL_VAR_PCT_E5', ix(g=g), '*', v)
add(K3 + 'OKUPANSI_NORMAL_E5', '', '*', 0.7)
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.6)
# konsesi: hak frekuensi (aset takberwujud), royalti musik, bagi hasil pemilik hak
add(K3 + 'MODE_KONSESI_E5', ix(o=HF), '*', 'ASET_TAKBERWUJUD')
add(K3 + 'KEWAJIBAN_KONSESI_E5', ix(o=HF), '2027-01', 1200 * J)          # biaya hak penggunaan frekuensi tahunan terutang di Januari
add(K3 + 'BAYAR_KONSESI_E5', ix(o=HF), '2027-03', 1200 * J)
add(K3 + 'TARIF_AKRESI_LIAB_E5', ix(o=HF), '*', 0.08)
addb(K3 + 'SISA_MASA_HAK', '', (96, 95, 94))
add(K3 + 'PCT_BAGI_E5', ix(o=RM), '*', 0.0175); add(K3 + 'PCT_BAGI_E5', ix(o=BH), '*', 0.04)
# pustaka konten
addb(K3 + 'KAP_KONTEN_E5', ix(w=JS), (1500 * J, 1300 * J, 1600 * J)); addb(K3 + 'KAP_KONTEN_E5', ix(w=JL), (4000 * J, 1200 * J, 3000 * J))
addb(K3 + 'TAYANG_E5', ix(w=JS), (40, 38, 42)); addb(K3 + 'TAYANG_E5', ix(w=JL), (120, 110, 125))
addb(K3 + 'SISA_TAYANG_E5', ix(w=JS), (160, 150, 170)); addb(K3 + 'SISA_TAYANG_E5', ix(w=JL), (600, 560, 640))
add(K3 + 'NILAI_PULIH_E5', ix(w=JL), '2027-03', 14250 * J)               # satu judul lisensi berkinerja buruk: uji penurunan nilai Maret
# engine E5: hanya sel tanpa pengisi lapis khusus
add(E5 + 'PORSI_INTERNAL', ix(c=ML), '*', 0.25)                       # 25% paket lisensi dipasok ke platform streaming sendiri (E10)
add(E5 + 'JAM_ORANG_UNIT', ix(t=DS), '*', 0.02); add(E5 + 'JAM_ORANG_UNIT', ix(t=PL), '*', 6)
add(E5 + 'JAM_ALAT_UNIT', ix(t=DS), '*', 0.004); add(E5 + 'JAM_ALAT_UNIT', ix(t=PL), '*', 2)
add(E5 + 'JAM_ORANG_HARI', '', '*', 8)
add(E5 + 'ENERGI_UNIT', ix(t=DS, j=LP), '*', 0.3); add(E5 + 'HARGA_ENERGI', ix(j=LP), '*', 1450)
for g, v in {'LISTRIK': 120000, 'AIR': 50, 'PEML_ALAT': 60000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik, alat per jam alat; air per unit terjual
addb(E5 + 'BEBAN_JUAL_LAIN', ix(c=AG), (60 * J, 45 * J, 65 * J))      # riset rating dan materi pemasaran untuk agensi

# ================================================================== ENGINE E10 (TV berbayar dan streaming) - lapis khusus lebih dahulu
addb(K3 + 'PEL_BARU_E10', ix(o=PTV, c=TV), (2400, 1900, 2600)); addb(K3 + 'PEL_BARU_E10', ix(o=PST, c=ST), (9000, 7500, 11000))
add(K3 + 'CHURN_PCT_E10', ix(o=PTV), '*', 0.018); addb(K3 + 'CHURN_PCT_E10', ix(o=PST), (0.045, 0.05, 0.042))
add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=PTV), '*', 0.5); add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=PST), '*', 0.5)
addb(K3 + 'ARPU_E10', ix(o=PTV, c=TV), (145000, 145000, 149000)); add(K3 + 'ARPU_E10', ix(o=PST, c=ST), '*', 49000)    # kenaikan harga paket TV Maret
add(K3 + 'DISKON_PCT_E10', ix(o=PTV, c=TV), '*', 0.03); addb(K3 + 'DISKON_PCT_E10', ix(o=PST, c=ST), (0.08, 0.06, 0.1))
add(K3 + 'PERANGKAT_BARU_E10', ix(o=PTV, v=DK), '*', 1); add(K3 + 'PORSI_DIJUAL_E10', ix(v=DK), '*', 0.4)
add(K3 + 'BAYAR_PERANGKAT_E10', ix(o=PTV, v=DK), '*', 300000); add(K3 + 'SSP_PERANGKAT_E10', ix(v=DK), '*', 850000)
add(K3 + 'SSP_BERULANG_E10', ix(o=PTV), '*', 1740000); add(K3 + 'SSP_BERULANG_E10', ix(o=PST), '*', 588000)
add(K3 + 'KOMITMEN_KONTRAK_E10', ix(o=PTV), '*', 1690000)
add(K3 + 'UMUR_PELANGGAN_E10', ix(o=PTV), '*', 48); add(K3 + 'UMUR_PELANGGAN_E10', ix(o=PST), '*', 20)
add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=PTV, c=TV), '*', 150000)
add(K3 + 'PORSI_PRABAYAR_E10', ix(o=PTV), '*', 0.35); add(K3 + 'PORSI_PRABAYAR_E10', ix(o=PST), '*', 0.9)
add(K3 + 'HARI_MUKA_E10', ix(o=PTV), '*', 30); add(K3 + 'HARI_MUKA_E10', ix(o=PST), '*', 20)
add(K3 + 'PORSI_KEDALUWARSA_E10', ix(o=PTV), '*', 0.01)
add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=PTV), '*', 10)
add(K3 + 'HARGA_LOKAL_E10', ix(v=DK), '*', 40000); addb(K3 + 'HARGA_USD_E10', ix(v=DK), (36, 36, 35))
add(K3 + 'DIO_PERANGKAT_E10', ix(v=DK), '*', 45)
add(K3 + 'HARGA_PASANG_E10', ix(v=DK), '*', 620000); add(K3 + 'UMUR_PERANGKAT_E10', ix(v=DK), '*', 60)
add(K3 + 'KOMISI_UNIT_E10', ix(o=PTV, c=TV), '*', 120000); add(K3 + 'KOMISI_UNIT_E10', ix(o=PST, c=ST), '*', 15000)
add(K3 + 'HARGA_BIAYA_E10', ix(y=TR), '*', 420 * J)                    # sewa per transponder per bulan
add(K3 + 'TRANSPONDER_DISEWA', '', '*', 10)
add(K3 + 'PORSI_TRANSPONDER', ix(o=PTV), '*', 0.85); add(K3 + 'PORSI_TRANSPONDER', ix(o=PST), '*', 0.15)
addb(K3 + 'JAM_SIAR', '', (744, 648, 744))
for k, v in (('PUSAT_DATA', 420 * J), ('KEAMANAN', 150 * J), ('PEML_PLATFORM', 200 * J), ('ASURANSI', 60 * J)): add(K3 + f'POOL_{k}_DASAR_E10', '', '*', v)
for g, v in {'pusat data dan distribusi digital': 0.4, 'pemeliharaan platform': 0.3, 'upah tidak langsung platform': 0.1}.items():
    add(K3 + 'POOL_VAR_PCT_E10', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E10', '', '*', 0.8)
add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=PTV), '*', 2200); add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=PST), '*', 1800)
addb(K3 + 'JAM_MESIN_PLAN_E10', ix(o=PTV), (3000, 2800, 3100)); addb(K3 + 'JAM_MESIN_PLAN_E10', ix(o=PST), (21000, 19500, 23000))
add(K3 + 'LUAS_PLAN_E10', ix(o=PTV), '*', 900); add(K3 + 'LUAS_PLAN_E10', ix(o=PST), '*', 300)
add(K3 + 'PORSI_BERSAMA_E10', '', '*', 0.4)
# engine E10: hanya sel tanpa pengisi lapis khusus
add(E10 + 'VOL_PEL', ix(o=PTV, c=TV), '*', 0.25); add(E10 + 'TARIF_JENJANG', ix(o=PTV, t=JD), '*', 30000)   # pay-per-view: film per pelanggan
add(E10 + 'MENIT_HENTI', ix(o=PST), '2027-02', 180); add(E10 + 'MENIT_TARGET', ix(o=PST), '*', 45); add(E10 + 'TARIF_KREDIT', ix(o=PST), '*', 5)
add(E10 + 'PUNGUTAN_PCT', ix(c=TV), '*', 0.005); add(E10 + 'HARI_BAYAR_PUNGUTAN', '', '*', 30)
add(E10 + 'GARANSI_PCT', ix(o=PTV), '*', 0.02); add(E10 + 'PORSI_SELESAI_GARANSI', '', '*', 0.15)
add(E10 + 'BEBAN_RUGI_KONTRAK', '', '2027-02', 120 * J); add(E10 + 'PAKAI_RUGI_KONTRAK', '', '2027-03', 40 * J)   # kontrak sublisensi olahraga merugi
add(E10 + 'PORSI_PERPANJANG', ix(o=PTV), '*', 0.02); add(E10 + 'KOMISI_PERP_UNIT', ix(o=PTV), '*', 40000)
add(E10 + 'TIKET_PER_PEL', ix(o=PTV), '*', 0.06); add(E10 + 'TIKET_PER_PEL', ix(o=PST), '*', 0.02)
add(E10 + 'BIAYA_TIKET', ix(o=PTV), '*', 35000); add(E10 + 'BIAYA_TIKET', ix(o=PST), '*', 20000)
add(E10 + 'MUATAN_PEL', ix(o=PTV), '*', 1); add(E10 + 'MUATAN_PEL', ix(o=PST), '*', 2.5)
add(E10 + 'PORSI_SEGMEN', ix(o=PTV, w=PS), '*', 1); add(E10 + 'PORSI_SEGMEN', ix(o=PST, w=PS), '*', 1)
addb(E10 + 'KAP_JARINGAN', ix(w=PS), (420000, 420000, 520000))        # tambahan kapasitas platform Maret -> utilisasi di bawah normal
add(E10 + 'JAM_OPERASI', '', '*', 4000); add(E10 + 'JAM_PRODUKTIF', '', '*', 160)
add(E10 + 'UMUR_MANFAAT', '', '*', 36)                                 # aplikasi dan sistem tagih yang sudah dipakai
add(E10 + 'POOL_PUSAT_DATA_TARIF', '', '*', 9000); add(E10 + 'POOL_PEML_PLATFORM_TARIF', '', '*', 800)   # per jam server; per pelanggan ditagih
# pasokan lisensi internal dari stasiun (E5): paket internal = 25% paket ditagih kanal mitra lisensi (Februari: minimum tagih 17) x tarif paket
addb(E10 + 'VOL_DISTRIBUSI', '', (F(18, 4), F(17, 4), F(20, 4))); add(E10 + 'BIAYA_PASOKAN_UNIT', '', '*', 90 * J)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 9 * M9)
PIUT = {AG: (17 * M9, 0.02), ML: (1600 * J, 0.01), TV: (4200 * J, 0.03), ST: (350 * J, 0.005)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
for c, ak, mk, dp in ((AG, 1600 * J, 900 * J, 400 * J), (ML, 0, 0, 0), (TV, 0, 0, 0), (ST, 0, 0, 0)):
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E5 + 'SALDO_PUNGUT', ix(c=c), 0)
# anggota bahan dari registry 'tidak dipakai': tanpa stok pembuka. Dulu stok diam 50 unit (10 jt) supaya HARGA_RATA E5 tidak 0/0;
# dicabut Des 2026 karena registry kini menjaga pembagi itu (kerja/PENJAGA-PEMBAGI.md bagian 4 no. 19, BP-SKEMA §13)
sa(E5 + 'STOK_UNIT', ix(m=PB), 0); sa(E5 + 'SALDO_BAHAN', ix(m=PB), 0)
sa(E5 + 'SALDO_HAK', ix(o=HF), 9600 * J); sa(E5 + 'SALDO_UTANG_BAGI', ix(o=RM), 190 * J); sa(E5 + 'SALDO_UTANG_BAGI', ix(o=BH), 215 * J)
sa(E5 + 'SALDO_LIAB_KONS', ix(o=HF), 0)
sa(E5 + 'SALDO_KONTEN', ix(w=JS), 6 * M9); sa(E5 + 'SALDO_KONTEN', ix(w=JL), 18 * M9)
sa(E10 + 'PEL_AKHIR', ix(o=PTV, c=TV), 62000); sa(E10 + 'PEL_AKHIR', ix(o=PST, c=ST), 118000)
sa(E10 + 'ARPU_BP', ix(o=PTV, c=TV), 145000); sa(E10 + 'ARPU_BP', ix(o=PST, c=ST), 49000)
sa(E10 + 'ASET_BUNDEL', ix(o=PTV, c=TV), 2400 * J); sa(E10 + 'SALDO_AKTIVASI', ix(o=PTV, c=TV), 260 * J)
sa(E10 + 'SALDO_MUKA', ix(o=PTV, c=TV), 1050 * J); sa(E10 + 'SALDO_MUKA', ix(o=PST, c=ST), 3150 * J)
sa(E10 + 'ASET_BELUM_TAGIH', ix(o=PTV, c=TV), 1900 * J)
sa(E10 + 'ASET_KOMISI', ix(o=PTV, c=TV), 4200 * J); sa(E10 + 'ASET_KOMISI', ix(o=PST, c=ST), 900 * J)
sa(E10 + 'SALDO_PUNGUTAN', '', 45 * J)
sa(E10 + 'STOK_UNIT', ix(v=DK), 1600); sa(E10 + 'SALDO_PERANGKAT', ix(v=DK), 1600 * 620000)
sa(E10 + 'ASET_PERANGKAT', ix(v=DK), 18 * M9)
sa(E10 + 'ASET_PL_SIAP', '', 3600 * J); sa(E10 + 'ASET_PL_DEV', '', 0)
sa(E10 + 'SALDO_GARANSI', '', 80 * J); sa(E10 + 'PROVISI_RUGI', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 30 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='gedung studio sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='gedung studio sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 150 * J); sa('L1.12.AKRUAL', '', 1500 * J); sa('L1.12.PROVISI', '', 200 * J)
sa('L1.14.UTANG_BAHAN', '', 2200 * J); sa('L1.14.UTANG_LAIN', '', 1800 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 4 * M9)
sa('L1.13.SALDO_PPN', '', 1400 * J); sa('L1.13.UTANG_PPH', '', 900 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 400 * J)
sa('L1.13.MODAL', '', 50 * M9); sa('L1.13.AKUM_OCI', '', 0)

# akun TB dari kolom akun_penampung registry (nama akun -> kunci AKUN-TB); kuantitas dan tarif tanpa akun
akun = {r['nama']: (r['kunci'], r['jenis']) for r in rd(OUT + '/AKUN-TB.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
LAMA = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
        'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
        'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
        'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
        'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jenis = {k: j for k, j in akun.values()}
def akun_dari(i):
    if i in LAMA: return LAMA[i]
    ap = reg[i]['akun_penampung']
    return akun[ap[3:]][0] if ap.startswith('TB:') else None
KREDIT = lambda a: jenis[a] in ('liabilitas', 'ekuitas') or a in ('CKPN', 'AKUM')
TB0d = {}
for id_, idx, v in SA:
    a = akun_dari(id_)
    if a is None: continue
    TB0d[a] = TB0d.get(a, F(0)) + (-F(v) if KREDIT(a) else F(v))
laba = sum(TB0d.values())                         # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB0d['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB0d.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke atau pemakai untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E10' if i in (K3 + 'PORSI_TRANSPONDER', K3 + 'TRANSPONDER_DISEWA') else 'E5'
    return 'L1'
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); lks = lk_ang[d]; lk = lingkup(id_) if lingkup(id_) in lks else 'L1'
        assert a in lks[lk], (id_, kv, lk)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA:
    assert id_ in ps, id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in idx.split('|')] if idx else []) == dims, (id_, idx, dims)
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
