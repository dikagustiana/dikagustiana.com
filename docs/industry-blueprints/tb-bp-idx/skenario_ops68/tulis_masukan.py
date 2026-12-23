"""Menulis masukan REKAAN OPS-68 (agensi periklanan terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E8 (jam orang): fee kreatif. Dua lini jasa (retainer kreatif bulanan; proyek kampanye dan produksi konten) lewat dua kanal
     milik engine ini (retainer kreatif; fee proyek kampanye). Tiga peran tertagih (perencana strategi dan media; kreator dan desainer;
     manajer akun), stasiun kerja desain dan peralatan studio, produksi pihak ketiga (subkontraktor), perjalanan syuting ditagih ulang.
  engine E12 (perantara): media pihak ketiga. Televisi, digital dan performa, cetak dan radio berperan AGEN (komisi agensi, rebate
     pemilik media, fee kinerja digital, utang kepada pemilik media atas penempatan kredit); media luar ruang berperan PRINSIPAL
     (agensi membeli blok titik reklame dari pemilik media, menjual bruto, menanggung titik yang tidak terjual).
Aliran antar-engine: (1) biaya bersama lapis umum (SDM langsung, tidak langsung, staf, penyusutan operasi) dibagi 75% fee kreatif,
25% media (`L3.OPS68.PORSI_BERSAMA_E8/_E12`); (2) kanal: lapis umum memakai gabungan enam kanal kedua engine (piutang pengiklan,
DSO, CKPN, komisi, PPN per kanal); kepemilikan kanal per lingkup di anggota.csv (kanal media hanya c,E12, kanal fee kreatif hanya
c,E8); (3) penjualan internal: 3% fee proyek kampanye adalah materi kreatif yang dipakai lini media luar ruang sendiri
(`L2.E8.PORSI_INTERNAL[c=fee proyek kampanye]`), dieliminasi sekali di lapis umum.
Tenaga pitch (lapis khusus JAM_PITCH / JAM_PER_ORANG_PITCH) masuk headcount kelompok JUAL (L1.9.HC_KHUSUS).
Lapis umum berangkat dari masukan OPS-54 (E8): parameter tanpa kanal disalin; besaran SDM, aset, piutang, pinjaman, pajak ditulis ulang.
Isian ditulis pada lapis paling khusus (sel engine yang diisi lapis 3 lewat masuk_ke tidak diisi langsung; diperiksa di bawah).
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-54/masukan'
OUT = B + '/OPS-68'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HK = (31, 28, 31)
K3, E8, E12 = 'L3.OPS68.', 'L2.E8.', 'L2.E12.'

# ---------------------------------------------------------------- anggota
TV, DIG, OOH, CET = 'media televisi', 'media digital dan performa', 'media luar ruang', 'media cetak dan radio'
RET, PRY = 'retainer kreatif', 'fee proyek kampanye'
C12, C8 = [TV, DIG, OOH, CET], [RET, PRY]
PR, PK = 'retainer kreatif bulanan', 'proyek kampanye dan produksi konten'
P8 = [PR, PK]
STR, KRE, MAN = 'perencana strategi dan media', 'kreator dan desainer', 'manajer akun'
R8 = [STR, KRE, MAN]
WS, STU = 'stasiun kerja desain dan sunting', 'peralatan studio foto dan video'
S8 = [WS, STU]
BHN = 'bahan cetak contoh dan properti produksi'
M8 = [BHN]
CPS, IZN = 'cetak dan pasang materi luar ruang', 'izin dan pajak reklame'
M12 = [CPS, IZN]
G8 = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan dan kalibrasi peralatan', 'kendaraan operasional',
      'akreditasi dan lisensi layanan', 'utilitas operasi', 'asuransi operasi dan tanggung gugat', 'pelatihan dan sertifikasi personel',
      'pemeliharaan fasilitas operasi']                                    # urutan SUSUN_g E8 (catatan L3.OPS68.POOL_E8)
G12 = ['upah tidak langsung', 'gaji staf layanan', 'penyusutan ruang dan peralatan layanan', 'sistem reservasi dan distribusi', 'pusat layanan pelanggan',
       'biaya tetap gerbang pembayaran dan bank', 'pemeliharaan platform dan konten', 'asuransi dan jaminan usaha perjalanan',
       'utilitas dan perawatan ruang layanan']                             # urutan SUSUN_g E12 (catatan L3.OPS68.POOL_E12)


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

# ---------------------------------------------------------------- periode, anggota (PER LINGKUP)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, HK)])
ang = [['c', 'L1', c, ''] for c in C12 + C8]                               # kanal bersama lapis umum: gabungan kedua engine
ang += [['c', 'E12', c, ''] for c in C12] + [['w', 'E12', w, ''] for w in ('AGEN', 'PRINSIPAL')] + [['m', 'E12', m, ''] for m in M12]
ang += [['g', 'E12', g, ''] for g in G12]
ang += [['p', 'E8', p, ''] for p in P8] + [['c', 'E8', c, ''] for c in C8] + [['r', 'E8', r, ''] for r in R8]
ang += [['s', 'E8', s, ''] for s in S8] + [['m', 'E8', m, ''] for m in M8] + [['g', 'E8', g, ''] for g in G8]
ASET = {  # tujuan, umur (bulan), nilai sisa, tgl perolehan, harga awal, akum awal
    'komputer dan peralatan studio kreatif': ('PABRIK', 48, None, '2024-01', 3600000000, 2250000000),
    'kendaraan produksi': ('PABRIK', 96, 80000000, '2023-07', 720000000, 290000000),
    'sistem manajemen aset digital': ('PABRIK', 48, None, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 360000000, 156000000),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 480000000, 240000000)}
for a in ang54:                                    # k, u, d, f dari OPS-54; a dan l ditulis ulang
    if a['lingkup'] != 'L1' or a['dimensi'] in 'al': continue
    ang.append([a['dimensi'], a['lingkup'], a['anggota'], a['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
SEWA = 'studio produksi'
ang.append(['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ================================================================ lapis umum: salin OPS-54 kecuali baris berkanal, berskala, register
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.10.', 'L1.12.TUJUAN_SEWA', 'L1.12.MULAI_SEWA', 'L1.12.MASA_SEWA', 'L1.12.DISKONTO', 'L1.12.BAYAR_SEWA',
               'L1.12.PREPAID_BAYAR', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.CAIR',
               'L1.13.PORSI_KENA_PPN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.13.KOREKSI', 'L1.13.BAYAR_PPH29',
               'L1.13.SETOR_MODAL', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.15.PDPT_BUNGA', 'L1.15.LAIN_LAIN', 'L1.1.HARI_LIBUR')
for r in is54:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
addb('L1.1.HARI_LIBUR', '', (10, 9, 10))           # lima hari kerja seminggu ditambah libur nasional
# SDM: LANGSUNG = tim kreatif dan tim media; STAF_PABRIK = direktur kreatif dan direktur media; JUAL = pengembangan bisnis
SDM = {'LANGSUNG': (80, 13000000, 2000000), 'TIDAK_LANGSUNG': (8, 7500000, 1000000), 'STAF_PABRIK': (8, 24000000, 4000000),
       'JUAL': (8, 11000000, 2000000), 'UMUM': (20, 12000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 60000)                          # kreator lepas per jam
addb('L1.9.IMBALAN_KERJA', '', (18000000, 18000000, 18000000)); add('L1.9.BAYAR_PESANGON', '', '2027-02', 40000000)
add('L1.9.UKUR_ULANG', '', '2027-03', 15000000)
for d, g, v in (('keuangan', 'SEWA_KANTOR', 55000000), ('SDM dan umum', 'UTIL_KANTOR', 14000000), ('SDM dan umum', 'KOMUNIKASI', 9000000),
                ('SDM dan umum', 'ATK', 4000000), ('keuangan', 'PROFESIONAL', 25000000), ('keuangan', 'TI', 15000000), ('SDM dan umum', 'TI', 6000000),
                ('keuangan', 'BANK', 4000000)):
    add(f'L1.10.{g}_DASAR', ix(d=d), '*', v)
# beban penjualan: materi pitch dan penghargaan kreatif (promosi), komisi perantara pitch proyek
add('L1.8.PROMOSI_DASAR', '', '*', 40000000)
add('L1.8.KOMISI_PCT', ix(c=PRY), '*', 0.02)
# piutang pengiklan per kanal, CKPN, PPN
DSO = {TV: 45, DIG: 40, OOH: 30, CET: 45, RET: 30, PRY: 45}
CKP = {TV: 0.005, DIG: 0.008, OOH: 0.01, CET: 0.01, RET: 0.005, PRY: 0.01}
for c in C12 + C8:
    add('L1.14.DSO', ix(c=c), '*', DSO[c]); add('L1.14.CKPN_PCT', ix(c=c), '*', CKP[c]); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
addb('L1.14.UM_PEMASOK', '', (20000000, 20000000, 25000000))          # uang muka sewa peralatan syuting
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='sistem manajemen aset digital'), '2027-01', 360000000); add('L1.11.CAPEX', ix(a='sistem manajemen aset digital'), '2027-02', 240000000)
add('L1.11.BULAN_SIAP', ix(a='sistem manajemen aset digital'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 200000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', 0.11)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 45000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 72000000)                   # asuransi tanggung gugat profesi setahun
addb('L1.12.PROVISI_BEBAN', '', (8000000, 8000000, 12000000)); add('L1.12.PROVISI_PAKAI', '', '2027-03', 15000000)   # klaim pengiklan atas kesalahan tayang
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 60000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 10000000000); add('L1.12.KAS_MIN', '', '*', 2000000000)
for t, ptg, kor in zip(T, (12000000, 14000000, 15000000), (6000000, 5000000, 7000000)):
    add('L1.13.PPH25', '', t, 80000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg); add('L1.13.KOREKSI', '', t, kor)
add('L1.13.BAYAR_PPH29', '', '2027-03', 60000000)
add('L1.13.DIVIDEN', '', '2027-03', 1500000000)
addb('L1.15.PDPT_BUNGA', '', (4000000, 3000000, 4000000)); add('L1.15.LAIN_LAIN', '', '2027-02', 3000000)

# ================================================================ ENGINE E12: media pihak ketiga (lapis khusus lebih dahulu)
PERAN = {TV: 'AGEN', DIG: 'AGEN', OOH: 'PRINSIPAL', CET: 'AGEN'}
for c in C12: add(K3 + 'PERAN_E12', ix(c=c), '*', PERAN[c]); add(K3 + 'PELANGGAN_KONTRAK_E12', ix(c=c), '*', 'PENGGUNA')   # pengiklan
VOL12 = {TV: (300, 230, 340), DIG: (50000, 40000, 60000), OOH: (90, 78, 100), CET: (160, 125, 180)}   # spot, seribu tayang, titik-bulan, pemuatan
HARGA12 = {TV: (22000000, 20000000, 23000000), DIG: (40000, 40000, 42000), OOH: (50000000, 50000000, 50000000), CET: (15000000, 15000000, 15000000)}
for c in C12: addb(K3 + 'VOL_JUAL_E12', ix(c=c), VOL12[c]); addb(K3 + 'HARGA_E12', ix(c=c), HARGA12[c])
for c, v in ((TV, 0.08), (DIG, 0.07), (CET, 0.10)): add(K3 + 'TAKE_RATE_E12', ix(c=c), '*', v)
for c, v in ((TV, 0.02), (DIG, 0.01), (CET, 0.015)): add(K3 + 'INSENTIF_PCT_E12', ix(c=c), '*', v)
add(K3 + 'LAYANAN_UNIT_E12', ix(c=DIG), '*', 1200)                      # fee kinerja per seribu tayang di atas target
addb(K3 + 'PROMO_PCT_E12', ix(c=DIG), (0.005, 0.01, 0.005))            # potongan kepada pengiklan baru digital, Februari dua kali
for c, v in ((TV, 0.02), (DIG, 0.015), (OOH, 0.01), (CET, 0.01)): add(K3 + 'REFUND_PCT_E12', ix(c=c), '*', v)
for c in (TV, DIG, CET): add(K3 + 'PORSI_KOMISI_BALIK_E12', ix(c=c), '*', 1)
for c, v in ((TV, 21), (DIG, 14), (CET, 14)): add(K3 + 'HARI_REFUND_E12', ix(c=c), '*', v)
add(K3 + 'SELISIH_PCT_E12', ix(c=TV), '*', 0.001); add(K3 + 'SELISIH_PCT_E12', ix(c=CET), '*', 0.002)
for c, v in ((TV, 0.85), (DIG, 0.6), (OOH, 0.5), (CET, 0.7)): add(K3 + 'PORSI_KREDIT_E12', ix(c=c), '*', v)
for c, v in ((TV, 5), (DIG, 3), (CET, 7)): add(K3 + 'HARI_TITIP_E12', ix(c=c), '*', v)
for c, v in ((TV, 30), (DIG, 20), (CET, 25)): add(K3 + 'HARI_UTANG_PEMASOK_E12', ix(c=c), '*', v)
add(K3 + 'HARI_MUKA_E12', ix(c=OOH), '*', 15)                           # pengiklan luar ruang membayar sebelum masa tayang
add(K3 + 'KUOTA_MAKS_E12', ix(c=OOH), '*', 110); add(K3 + 'HARGA_BELI_E12', ix(c=OOH), '*', 38000000)
add(K3 + 'HARI_STOK_BLOK_E12', ix(c=OOH), '*', 10); add(K3 + 'HANGUS_PCT_E12', ix(c=OOH), '*', 0.03)
add(K3 + 'PORSI_DEPOSIT_E12', ix(c=OOH), '*', 0.25); add(K3 + 'HARI_UTANG_BIAYA_E12', ix(c=OOH), '*', 30)
for c, v in ((TV, 4), (DIG, 0.02), (OOH, 6), (CET, 2)): add(K3 + 'JAM_LAYANAN_UNIT_E12', ix(c=c), '*', v)
add(K3 + 'PORSI_BERSAMA_E12', '', '*', 0.25)
# engine E12: sel yang tidak punya pengisi lapis khusus
for m, v in ((CPS, 2500000), (IZN, 1500000)): add(E12 + 'BIAYA_UNIT', ix(c=OOH, m=m), '*', v)   # per titik terpakai
add(E12 + 'DEPOSIT_BAYAR', ix(c=OOH), '2027-02', 300000000)
add(E12 + 'BEBAN_JUAL_LAIN', ix(c=TV), '2027-03', 25000000)             # presentasi rencana media tahunan kepada pengiklan
add(E12 + 'JAM_KERJA_ORANG', '', '*', 8); add(E12 + 'HC_HARIAN', '', '*', 2)
for g, v in {'SISTEM': 40000000, 'PUSAT_LAYANAN': 15000000, 'GATEWAY': 5000000, 'PLATFORM': 30000000, 'JAMINAN': 12000000, 'RUANG': 18000000}.items():
    add(E12 + f'POOL_{g}_DASAR', '', '*', v)                            # alat perencanaan media, verifikasi tayang, jaminan bank ke pemilik media
add(E12 + 'POOL_SISTEM_TARIF', '', '*', 60); addb(E12 + 'POOL_PUSAT_LAYANAN_TARIF', '', (8000, 8000, 8500))   # per unit terjual; per jam layanan
for g, v in {G12[0]: 0.3, G12[3]: 0.5, G12[4]: 0.4}.items(): add(E12 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E12 + 'KAP_NORMAL', '', '*', 0.85)
for c, js, lu in ((TV, 0.5, 40), (DIG, 0.002, 60), (OOH, 1, 30), (CET, 0.3, 50)):
    add(E12 + 'JAM_SISTEM_UNIT', ix(c=c), '*', js); add(E12 + 'LUAS_KANAL', ix(c=c), '*', lu)

# ================================================================ ENGINE E8: fee kreatif (lapis khusus lebih dahulu)
for r, po, hh, js, ab, lb in ((STR, 0.13, 0, 8, 1, 0), (KRE, 0.5, 4, 8, 1.5, 200), (MAN, 0.12, 0, 8, 1, 40)):   # 75% orang langsung = porsi bersama E8
    add(K3 + 'PORSI_PERAN_E8', ix(r=r), '*', po); add(K3 + 'JAM_SHIFT_E8', ix(r=r), '*', js); add(K3 + 'HARI_ABSEN_E8', ix(r=r), '*', ab)
    if hh: add(K3 + 'HC_HARIAN_R_E8', ix(r=r), '*', hh)
    if lb: add(K3 + 'JAM_LEMBUR_E8', ix(r=r), '*', lb)
JU = {(PR, STR): 40, (PR, KRE): 150, (PR, MAN): 45, (PK, STR): 50, (PK, KRE): 230, (PK, MAN): 50}
for (p, r), v in JU.items(): add(K3 + 'JAM_UNIT_E8', ix(p=p, r=r), '*', v)
for p, ul, qc, tg in ((PR, 0.03, 0.03, 0), (PK, 0.06, 0.04, 0.02)):
    add(K3 + 'ULANG_PCT_E8', ix(p=p), '*', ul); add(K3 + 'QC_PCT_E8', ix(p=p), '*', qc)
    if tg: add(K3 + 'TUNGGU_PCT_E8', ix(p=p), '*', tg)
addb(K3 + 'PERMINTAAN_E8', ix(p=PR, c=RET), (14, 14, 15))               # akun retainer aktif
addb(K3 + 'PERMINTAAN_E8', ix(p=PK, c=PRY), (12, 6, 15))                 # kampanye; Februari sepi, Maret ramai menjelang bulan puasa
addb(K3 + 'TOLAK_UNIT_E8', ix(p=PK, c=PRY), (0, 0, 2))                   # Maret: dua brief ditolak karena kreator penuh
addb(K3 + 'VOL_TAK_TAGIH_E8', ix(p=PK, c=PRY), (0, 0, 1))               # revisi di luar lingkup tanpa tagihan
add(K3 + 'HARGA_E8', ix(p=PR, c=RET), '*', 80000000); addb(K3 + 'HARGA_E8', ix(p=PK, c=PRY), (200000000, 200000000, 210000000))
add(K3 + 'DISKON_PCT_E8', ix(p=PR, c=RET), '*', 0.05)
add(K3 + 'POTONGAN_SLA_PCT_E8', ix(p=PK, c=PRY), '*', 0.02)
add(K3 + 'HARI_BELUM_TAGIH_E8', ix(c=RET), '*', 5); add(K3 + 'HARI_BELUM_TAGIH_E8', ix(c=PRY), '*', 20)
addb(K3 + 'UM_KONTRAK_TERIMA_E8', ix(c=PRY), (600000000, None, 900000000))   # uang muka kampanye 30%
add(K3 + 'SUBKON_UNIT_E8', ix(p=PR), '*', 4000000); add(K3 + 'SUBKON_UNIT_E8', ix(p=PK), '*', 65000000)   # rumah produksi, talenta, musik
for g, v in {'PEML_ALAT': 15000000, 'KENDARAAN': 12000000, 'LISENSI': 45000000, 'UTIL_OPS': 20000000, 'ASURANSI_OPS': 8000000, 'PELATIHAN': 10000000,
             'PEML_FASILITAS': 9000000}.items():
    add(K3 + f'POOL_{g}_DASAR_E8', '', '*', v)                          # lisensi = perangkat lunak kreatif dan pustaka foto
for g, v in {G8[0]: 0.2, G8[3]: 0.4, G8[4]: 0.5, G8[6]: 0.5}.items(): add(K3 + 'POOL_VAR_PCT_E8', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E8', '', '*', 0.85)
add(K3 + 'PORSI_BERSAMA_E8', '', '*', 0.75)
# tenaga pitch: dihitung sebagai headcount kelompok penjualan (beban usaha)
addb(K3 + 'JAM_PITCH', '', (480, 320, 640)); add(K3 + 'JAM_PER_ORANG_PITCH', '', '*', 160)
# engine E8: sel yang tidak punya pengisi lapis khusus
add(E8 + 'UNIT_ALAT', ix(s=WS), '*', 45); add(E8 + 'UNIT_ALAT', ix(s=STU), '*', 3)
add(E8 + 'JAM_OPERASI_ALAT', ix(s=WS), '*', 9); add(E8 + 'JAM_OPERASI_ALAT', ix(s=STU), '*', 10)
add(E8 + 'HENTI_ALAT_PCT', ix(s=WS), '*', 0.05); add(E8 + 'HENTI_ALAT_PCT', ix(s=STU), '*', 0.1)
for (p, s), v in {(PR, WS): 140, (PR, STU): 6, (PK, WS): 220, (PK, STU): 24}.items(): add(E8 + 'JAM_ALAT_UNIT', ix(p=p, s=s), '*', v)
add(E8 + 'TAGIH_DINAS_PCT', ix(p=PK), '*', 0.6)                          # perjalanan syuting ditagih ulang
add(E8 + 'DINAS_UNIT', ix(p=PR), '*', 0.5); add(E8 + 'DINAS_UNIT', ix(p=PK), '*', 2)
add(E8 + 'TARIF_DINAS', ix(p=PR), '*', 1500000); add(E8 + 'TARIF_DINAS', ix(p=PK), '*', 3500000)
add(E8 + 'HARI_UM_DINAS', '', '*', 5)
add(E8 + 'RESEP', ix(p=PR, m=BHN), '*', 4); add(E8 + 'RESEP', ix(p=PK, m=BHN), '*', 40)
add(E8 + 'SELISIH_PAKAI', ix(m=BHN), '*', 0.03); addb(E8 + 'HARGA_LOKAL', ix(m=BHN), (350000, 350000, 360000)); add(E8 + 'DIO_BAHAN', ix(m=BHN), '*', 20)
add(E8 + 'BIAYA_LAIN', ix(p=PK), '2027-02', 12000000)                  # sewa lokasi syuting
addb(E8 + 'BEBAN_JUAL_LAIN', ix(c=PRY), (15000000, 10000000, 20000000))   # materi pitch kampanye
add(E8 + 'PORSI_INTERNAL', ix(c=PRY), '*', 0.03)                        # materi kreatif untuk lini media luar ruang sendiri
add(E8 + 'POOL_PEML_ALAT_TARIF', '', '*', 3000); add(E8 + 'POOL_KENDARAAN_TARIF', '', '*', 1000)
addb(E8 + 'POOL_UTIL_OPS_TARIF', '', (2500, 2500, 2700))
add(E8 + 'LUAS_JASA', ix(p=PR), '*', 300); add(E8 + 'LUAS_JASA', ix(p=PK), '*', 500)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 5000000000)
PIUT0 = {TV: 8800000000, DIG: 1700000000, OOH: 2400000000, CET: 2700000000, RET: 1150000000, PRY: 2500000000}
for c in C12 + C8:
    sa('L1.14.PIUTANG', ix(c=c), PIUT0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), round(PIUT0[c] * CKP[c])); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
E12SA = {  # per kanal: stok blok, saldo blok, deposit, piutang refund, titipan, utang pemasok, utang biaya, uang muka pengiklan
    TV: dict(STOK_UNIT=1, PIUT_REFUND=13000000, DANA_TITIPAN=140000000, UTANG_PEMASOK=4750000000),
    DIG: dict(STOK_UNIT=1, PIUT_REFUND=5000000, DANA_TITIPAN=70000000, UTANG_PEMASOK=700000000),
    OOH: dict(STOK_UNIT=28, SALDO_BLOK=28 * 38000000, DEPOSIT=200000000, UTANG_BIAYA=3650000000, UM_PELANGGAN=1900000000),
    CET: dict(STOK_UNIT=1, PIUT_REFUND=3000000, DANA_TITIPAN=150000000, UTANG_PEMASOK=1150000000)}
# STOK_UNIT 1 (nilai 0) di kanal AGEN: L2.E12.HARGA_RATA tanpa penjaga bagi nol bila kanal tanpa stok awal dan tanpa beli blok
# (celah OPS-70 no. 1). Bukan blok sungguhan; saldo blok tetap 0.
for c in C12:
    for k in ('STOK_UNIT', 'SALDO_BLOK', 'DEPOSIT', 'UM_PEMANDU', 'PIUT_REFUND', 'KAS_DIBATASI_E', 'DANA_TITIPAN', 'UTANG_PEMASOK', 'UTANG_BIAYA',
              'UM_PELANGGAN', 'DANA_JAMAAH', 'UTANG_PUNGUTAN', 'LIAB_POIN', 'LIAB_DOMPET'):
        sa(E12 + k, ix(c=c), E12SA[c].get(k, 0))
for c, ab, mk in ((RET, 170000000, 0), (PRY, 1500000000, 400000000)): sa(E8 + 'ASET_BELUM_TAGIH', ix(c=c), ab); sa(E8 + 'PDPT_MUKA', ix(c=c), mk)
sa(E8 + 'STOK_UNIT', ix(m=BHN), 250); sa(E8 + 'SALDO_BAHAN', ix(m=BHN), 250 * 350000)
sa(E8 + 'UM_DINAS', '', 15000000); sa(E8 + 'SALDO_PENGEMBANGAN', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 2400000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 3000000000)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 18000000); sa('L1.12.AKRUAL', '', 200000000); sa('L1.12.PROVISI', '', 30000000)
sa('L1.14.UTANG_BAHAN', '', 120000000); sa('L1.14.UTANG_LAIN', '', 1450000000); sa('L1.14.UM_PEMASOK', '', 20000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(5, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(10, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 650000000)
sa('L1.13.SALDO_PPN', '', 300000000); sa('L1.13.UTANG_PPH', '', 60000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 10000000)
sa('L1.13.MODAL', '', 5000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN',
         E12 + 'SALDO_BLOK': 'K16_PERS_BLOK', E12 + 'DEPOSIT': 'K16_DEPOSIT_PEMASOK', E12 + 'UM_PEMANDU': 'K16_UM_PEMANDU', E12 + 'PIUT_REFUND': 'K16_PIUT_REFUND',
         E12 + 'KAS_DIBATASI_E': 'K16_KAS_TITIPAN', E12 + 'DANA_TITIPAN': 'K16_DANA_TITIPAN', E12 + 'UTANG_PEMASOK': 'K16_UTANG_PEMASOK',
         E12 + 'UTANG_BIAYA': 'K16_UTANG_BIAYA', E12 + 'UM_PELANGGAN': 'K16_UM_PELANGGAN', E12 + 'DANA_JAMAAH': 'K16_DANA_JAMAAH',
         E12 + 'UTANG_PUNGUTAN': 'K16_UTANG_PUNGUTAN', E12 + 'LIAB_POIN': 'K16_LIAB_POIN', E12 + 'LIAB_DOMPET': 'K16_LIAB_DOMPET',
         E8 + 'SALDO_BAHAN': 'K8_PERS_HABIS', E8 + 'ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', E8 + 'PDPT_MUKA': 'K8_LIAB_MUKA', E8 + 'UM_DINAS': 'K8_UM_DINAS',
         E8 + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KUANT = {E8 + 'STOK_UNIT', E12 + 'STOK_UNIT'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS',
          'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'K8_LIAB_MUKA',
          'K16_DANA_TITIPAN', 'K16_UTANG_PEMASOK', 'K16_UTANG_BIAYA', 'K16_UM_PELANGGAN', 'K16_DANA_JAMAAH', 'K16_UTANG_PUNGUTAN', 'K16_LIAB_POIN',
          'K16_LIAB_DOMPET'}
TB = {}
for id_, idx, v in SA:
    if id_ in KUANT: continue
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
def lingkup(id_):
    if id_.startswith(E8) or (id_.startswith(K3) and reg[id_]['masuk_ke'].startswith(E8)): return 'E8'
    if id_.startswith(E12) or (id_.startswith(K3) and reg[id_]['masuk_ke'].startswith(E12)): return 'E12'
    return 'L1'
angset = {(a[0], a[1], a[2]) for a in ang}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    lk = lingkup(id_)
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        assert (d, lk, a) in angset, (id_, lk, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
