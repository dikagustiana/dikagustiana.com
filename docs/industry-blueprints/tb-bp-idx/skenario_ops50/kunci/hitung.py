# Hitung tangan KUNCI OPS-50 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-50 + masukan/ apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops54/hitung.py setelah membaca ulang setiap K-nn; bagian B-E untuk OPS-50 ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-50'
MAS = OUT + '/masukan'
def baca(f): return list(csv.DictReader(open(f, encoding='utf-8')))

# ------------------------------------------------------------------ MASUKAN (dibaca dari masukan/, tidak diubah)
PER = baca(MAS + '/periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER)
ANG = {}
for r in baca(MAS + '/anggota.csv'): ANG.setdefault(r['dimensi'], []).append(r['anggota'])
P, C, RR, S, M, G, K, A, FAS, DEPT = (ANG[d] for d in 'pcrsmgkafd')
SEWA, = ANG['l']
AN, PS, PM = 'analis laboratorium', 'petugas sampling', 'penyelia mutu'
assert RR == [AN, PS, PM]
RK, SA_, GS, KF = 'reagen kimia', 'standar acuan', 'gas instrumen', 'kolom dan filter'
assert M == [RK, SA_, GS, KF]
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G
assert K == ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
ISI, DIPAKAI = {}, set()
for r in baca(MAS + '/isian.csv'):
    k_ = (r['id'], r['indeks'], r['periode']); assert k_ not in ISI, k_
    ISI[k_] = r['nilai']
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def teks(id_, idx='', t=None):
    for per in ([t] if t else []) + ['*']:
        if (id_, idx, per) in ISI:
            DIPAKAI.add((id_, idx, per)); return ISI[(id_, idx, per)]
    return None
def g(id_, t, **kw):                                      # nilai bulan t; kosong = nol (K-04)
    v = teks(id_, ix(**kw), t); return F(v) if v is not None else F(0)
def seri(id_, **kw): return [g(id_, t, **kw) for t in T]
def tetap(id_, **kw):                                     # nilai yang sama di semua bulan
    v = seri(id_, **kw); assert len(set(v)) == 1, (id_, kw, v); return v[0]
def bln(id_, **kw): return {t: v for t, v in zip(T, seri(id_, **kw)) if v}
def isi_p(id_, dim): return {a: v for a in ANG[dim] for v in [tetap(id_, **{dim: a})] if v}

LIBUR = dict(zip(T, seri('L1.1.HARI_LIBUR')))
assert teks('L1.1.STATUS') == 'BP'
# K-10, K-11
PORSI_PERAN = {r: tetap('L2.E8.PORSI_PERAN', r=r) for r in RR}
HARIAN_R = {r: tetap('L2.E8.HC_HARIAN_R', r=r) for r in RR}
JAM_SHIFT = {r: tetap('L2.E8.JAM_SHIFT', r=r) for r in RR}
ABSEN = {r: tetap('L2.E8.HARI_ABSEN', r=r) for r in RR}
LEMBUR_JAM = {r: tetap('L2.E8.JAM_LEMBUR', r=r) for r in RR}
UNIT_ALAT = {s: tetap('L2.E8.UNIT_ALAT', s=s) for s in S}
JAM_OP_ALAT = {s: tetap('L2.E8.JAM_OPERASI_ALAT', s=s) for s in S}
KALIB = {s: seri('L3.OPS50.JAM_KALIBRASI', s=s) for s in S}
HENTI = {s: seri('L3.OPS50.JAM_HENTI', s=s) for s in S}
# K-12..K-14
SAMPEL = {(p, c): seri('L3.OPS50.SAMPEL_MASUK', p=p, c=c) for p in P for c in C}
TOLAK_S = {p: tetap('L3.OPS50.TOLAK_SAMPEL_PCT', p=p) for p in P}
PPS = {p: tetap('L3.OPS50.PARAM_PER_SAMPEL', p=p) for p in P}
TOLAK = {(p, c): seri('L3.OPS50.ORDER_TOLAK', p=p, c=c) for p in P for c in C}
VTT = {(p, c): seri('L2.E8.VOL_TAK_TAGIH', p=p, c=c) for p in P for c in C}
HARGA = {(p, c): tetap('L3.OPS50.HARGA_PARAMETER', p=p, c=c) for p in P for c in C}
DISKON = {(p, c): tetap('L3.OPS50.DISKON_KONTRAK', p=p, c=c) for p in P for c in C}
SLA = {(p, c): tetap('L2.E8.POTONGAN_SLA_PCT', p=p, c=c) for p in P for c in C}
# K-15, K-18, K-19
DINAS_TAGIH = {p: tetap('L2.E8.TAGIH_DINAS_PCT', p=p) for p in P}
BEBAN_JUAL_LAIN = {c: seri('L2.E8.BEBAN_JUAL_LAIN', c=c) for c in C}
HARI_BELUM_TAGIH = {c: tetap('L2.E8.HARI_BELUM_TAGIH', c=c) for c in C}
UM_KONTRAK = {c: seri('L2.E8.UM_KONTRAK_TERIMA', c=c) for c in C}
# K-20, K-22
PREP, RUN_A, JSO, SPO, VERIF, UL_B, UL_H, S_QC, S_BATCH = (
    {p: tetap('L3.OPS50.' + n, p=p) for p in P} for n in (
        'JAM_PREP_SAMPEL', 'JAM_RUN_ANALIS', 'JAM_SAMPLING_ORDER', 'SAMPEL_PER_ORDER', 'JAM_VERIF_PARAM', 'ULANG_BATCH',
        'ULANG_HASIL', 'SAMPEL_QC_BATCH', 'SAMPEL_BATCH'))
TUNGGUP = {p: tetap('L2.E8.TUNGGU_PCT', p=p) for p in P}
JAM_RUN = {(p, s): tetap('L3.OPS50.JAM_RUN_PARAM', p=p, s=s) for p in P for s in S}
# K-23..K-25
REAGEN, STD, INJ, GAS_I, KOL_I = ({p: tetap('L3.OPS50.' + n, p=p) for p in P} for n in (
    'REAGEN_PER_SAMPEL', 'STANDAR_PER_PARAM', 'INJEKSI_PER_PARAM', 'GAS_PER_INJEKSI', 'KOLOM_PER_INJEKSI'))
SELISIH = {m: tetap('L3.OPS50.KEDALUWARSA_REAGEN', m=m) for m in M}
HARGA_LOKAL = {m: seri('L2.E8.HARGA_LOKAL', m=m) for m in M}
DIO = {m: tetap('L2.E8.DIO_BAHAN', m=m) for m in M}
# K-26, K-27
KM_ORDER = {p: tetap('L3.OPS50.KM_PER_ORDER', p=p) for p in P}
BIAYA_KM = {p: tetap('L3.OPS50.BIAYA_KM', p=p) for p in P}
HARI_UM_DINAS = tetap('L2.E8.HARI_UM_DINAS')
SUBKON_UNIT = isi_p('L2.E8.SUBKON_UNIT', 'p')
BIAYA_LAIN = {(p, t): v for p in P for t, v in bln('L2.E8.BIAYA_LAIN', p=p).items()}
# K-28..K-34
PORSI_KAPITAL = seri('L2.E8.PORSI_KAPITAL')
MASA_AMORT = tetap('L2.E8.MASA_AMORT_PENGEMBANGAN')
SISA_PENGEMBANGAN = tetap('L2.E8.SISA_MASA_PENGEMBANGAN')      # kosong = saldo pembuka tidak diamortisasi
PORSI_BERSAMA = tetap('L2.E8.PORSI_BERSAMA'); assert PORSI_BERSAMA == 1
POOL_ID = {G4: 'PEML_ALAT', G5: 'KENDARAAN', G6: 'LISENSI', G7: 'UTIL_OPS', G8: 'ASURANSI_OPS', G9: 'PELATIHAN', G10: 'PEML_FASILITAS'}
POOL_DASAR = {g_: tetap(f'L2.E8.POOL_{n}_DASAR') for g_, n in POOL_ID.items()}
POOL_TARIF = {g_: seri(f'L2.E8.POOL_{POOL_ID[g_]}_TARIF') for g_ in (G4, G5, G7)}
TARIF_BASIS = {G4: 'alat', G5: 'orang', G7: 'alat'}
POOL_VAR = isi_p('L2.E8.POOL_VAR_PCT', 'g')
POOL_BASIS = {G1: 'orang', G2: 'orang', G3: 'alat', G4: 'alat', G5: 'orang', G6: 'unit', G7: 'alat', G8: 'orang',
              G9: 'orang', G10: 'luas'}
KAPN = tetap('L2.E8.KAP_NORMAL')
LUAS = {p: tetap('L2.E8.LUAS_JASA', p=p) for p in P}

# ------------------------------------------------------------------ lapis umum
INFL, NAIK_UPAH = seri('L1.1.INFLASI'), seri('L1.1.NAIK_UPAH')
HC, GP, TJ, LEMBUR, FTHR, FBON = ({k: tetap('L1.9.' + n, k=k) for k in K} for n in (
    'HC_DASAR', 'GAJI_POKOK', 'TUNJANGAN', 'LEMBUR_PCT', 'FAKTOR_THR', 'FAKTOR_BONUS'))
TARIF_JAM, BULAN_THR, BULAN_BONUS = (tetap('L1.9.' + n) for n in ('TARIF_JAM_HARIAN', 'BULAN_THR', 'BULAN_BONUS'))
TKES, BKES, TJHT, TJKK, TJKM, TJP, BJP, HBG, HBB = (tetap('L1.9.' + n) for n in (
    'TARIF_KES', 'BATAS_KES', 'TARIF_JHT', 'TARIF_JKK', 'TARIF_JKM', 'TARIF_JP', 'BATAS_JP', 'HARI_BAYAR_GAJI', 'HARI_BAYAR_BPJS'))
HAKR = tetap('L1.12.HARI_AKRUAL')
IMBAL = tetap('L1.9.IMBALAN_KERJA'); PESANGON = bln('L1.9.BAYAR_PESANGON'); UKUR_ULANG = bln('L1.9.UKUR_ULANG')
GAN = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
       'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
GA = {(n, d): v for n in GAN for d in DEPT for v in [tetap(f'L1.10.{n}_DASAR', d=d)] if v}
BIAYA_BERSAMA, PORSI_ENTITAS = tetap('L1.18.BIAYA_BERSAMA'), tetap('L1.18.PORSI_ENTITAS')
PROMOSI = tetap('L1.8.PROMOSI_DASAR')
LISTING, KIRIM_UNIT, KOMISI_PCT = (isi_p('L1.8.' + n, 'c') for n in ('LISTING', 'KIRIM_UNIT', 'KOMISI_PCT'))
CKPN_PCT = isi_p('L1.14.CKPN_PCT', 'c'); DSO = {c: tetap('L1.14.DSO', c=c) for c in C}
DPO_B, DPO_L = tetap('L1.14.DPO_BAHAN'), tetap('L1.14.DPO_LAIN')
UM_PEMASOK = seri('L1.14.UM_PEMASOK')
AS = {a: (teks('L1.11.TUJUAN', ix(a=a)), tetap('L1.11.UMUR', a=a), tetap('L1.11.NILAI_SISA', a=a), teks('L1.11.TGL', ix(a=a)),
          tetap('L1.11.HARGA_AWAL', a=a), tetap('L1.11.AKUM_AWAL', a=a)) for a in A}
CAPEX = {(a, t): v for a in A for t, v in bln('L1.11.CAPEX', a=a).items()}
SIAP = {a: v for a in A for v in [teks('L1.11.BULAN_SIAP', ix(a=a))] if v}
LEPAS = {a: v for a in A for v in [teks('L1.11.BULAN_LEPAS', ix(a=a))] if v}
HASIL = {(a, t): v for a in A for t, v in bln('L1.11.HASIL_JUAL', a=a).items()}
SEWA_TUJUAN, SEWA_MULAI = teks('L1.12.TUJUAN_SEWA', ix(l=SEWA)), teks('L1.12.MULAI_SEWA', ix(l=SEWA))
SEWA_MASA, SEWA_DISK = int(tetap('L1.12.MASA_SEWA', l=SEWA)), tetap('L1.12.DISKONTO', l=SEWA)
_b = bln('L1.12.BAYAR_SEWA', l=SEWA); assert set(_b) == {t for t in T if t >= SEWA_MULAI} and len(set(_b.values())) == 1
SEWA_BAYAR = _b[SEWA_MULAI]
PREPAID_BAYAR = bln('L1.12.PREPAID_BAYAR'); MASA_MANFAAT = tetap('L1.12.MASA_MANFAAT'); SISA_MASA_AWAL = tetap('L1.12.SISA_MASA_AWAL')
PROVISI_BEBAN, PROVISI_PAKAI = bln('L1.12.PROVISI_BEBAN'), bln('L1.12.PROVISI_PAKAI')
KI, RKN = FAS
assert teks('L1.12.JENIS', ix(f=KI)) == 'BERJANGKA' and teks('L1.12.JENIS', ix(f=RKN)) == 'REVOLVER'
BUNGA = {f: tetap('L1.12.BUNGA_PCT', f=f) for f in FAS}
CAIR, ANGSURAN = bln('L1.12.CAIR', f=KI), bln('L1.12.ANGSURAN', f=KI)
PLAFON, KAS_MIN = tetap('L1.12.PLAFON', f=RKN), tetap('L1.12.KAS_MIN')
TPPN, PMASUK = tetap('L1.13.TARIF_PPN'), tetap('L1.13.PORSI_PPN_MASUKAN')
PKENA = {c: tetap('L1.13.PORSI_KENA_PPN', c=c) for c in C}
TPPH, KOREKSI, PPH25, RUGI_FISKAL_AWAL = (tetap('L1.13.' + n) for n in ('TARIF_PPH', 'KOREKSI', 'PPH25', 'RUGI_FISKAL_AWAL'))
BAYAR_PPH29 = bln('L1.13.BAYAR_PPH29')
PT_SALDO = seri('L1.13.PAJAK_TANGGUHAN_SALDO')
LAIN_LAIN = bln('L1.15.LAIN_LAIN'); PDPT_BUNGA = tetap('L1.15.PDPT_BUNGA')
DIVIDEN, SETOR_MODAL = bln('L1.13.DIVIDEN'), bln('L1.13.SETOR_MODAL')
_sisa = set(ISI) - DIPAKAI
assert not _sisa, ('isian belum dipakai', sorted(_sisa))

# saldo awal 31 Des 2026
SAW = {(r['id'], r['indeks']): F(r['nilai']) for r in baca(MAS + '/saldo_awal.csv')}
SAW_PAKAI = set()
def s0(id_, **kw): SAW_PAKAI.add((id_, ix(**kw))); return SAW.get((id_, ix(**kw)), F(0))
def s0d(id_, dim): return {a: s0(id_, **{dim: a}) for a in ANG[dim]}
O = dict(kas=s0('L1.15.KAS'), piutang=s0d('L1.14.PIUTANG', 'c'), ckpn=s0d('L1.14.CKPN_SALDO', 'c'), stok=s0d('L2.E8.STOK_UNIT', 'm'),
         pers=s0d('L2.E8.SALDO_BAHAN', 'm'), aset_kontrak=s0d('L2.E8.ASET_BELUM_TAGIH', 'c'), liab_kontrak=s0d('L2.E8.PDPT_MUKA', 'c'),
         um_dinas=s0('L2.E8.UM_DINAS'), pengembangan=s0('L2.E8.SALDO_PENGEMBANGAN'),
         um_pemasok=s0('L1.14.UM_PEMASOK'), pinjaman=s0d('L1.12.PINJAMAN', 'f'), prepaid=s0('L1.12.PREPAID_SALDO'),
         akrual=s0('L1.12.AKRUAL'), utang_bahan=s0('L1.14.UTANG_BAHAN'), utang_lain=s0('L1.14.UTANG_LAIN'),
         gaji=s0d('L1.9.UTANG_GAJI', 'k'), bpjs=s0d('L1.9.UTANG_BPJS', 'k'), thr=s0d('L1.9.UTANG_THR', 'k'),
         bonus=s0d('L1.9.UTANG_BONUS', 'k'), imbalan=s0('L1.9.LIAB_IMBALAN'), provisi=s0('L1.12.PROVISI'), ppn=s0('L1.13.SALDO_PPN'),
         pph=s0('L1.13.UTANG_PPH'), pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), akum_oci=s0('L1.13.AKUM_OCI'),
         saldo_laba=s0('L1.13.SALDO_LABA'))
for a in A:
    assert s0('L1.11.HARGA', a=a) == AS[a][4] and s0('L1.11.AKUM', a=a) == AS[a][5] and s0('L1.11.ADP', a=a) == 0, a
assert s0('L1.12.ROU', l=SEWA) == 0 and s0('L1.12.LIAB_SEWA', l=SEWA) == 0
assert set(SAW) <= SAW_PAKAI, set(SAW) - SAW_PAKAI

# ------------------------------------------------------------------ util
def fmt(x, d=2):
    x = F(x)
    s = f"{float(x):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def rnd(x):
    x = F(x)
    return int((x + F(1, 2)).__floor__()) if x >= 0 else -int((-x + F(1, 2)).__floor__())
def nxt_i(i): return i + 1 if i < len(T) - 1 else i      # K-03
def mi(ym):
    y, m = ym.split('-'); return int(y) * 12 + int(m) - 1

# ------------------------------------------------------------------ indeks (K-07)
IINF, IUPAH = {}, {}
a, b = F(1), F(1)
for i, t in enumerate(T):
    a *= (1 + INFL[i]); b *= (1 + NAIK_UPAH[i]); IINF[t] = a; IUPAH[t] = b
# ------------------------------------------------------------------ K-20 jam orang per parameter dan porsi tidak tertagih
JU = {}
for p in P:
    JU[(p, AN)] = PREP[p] / PPS[p] + RUN_A[p]
    JU[(p, PS)] = JSO[p] / (SPO[p] * PPS[p])
    JU[(p, PM)] = VERIF[p]
REVP = {p: UL_B[p] + UL_H[p] for p in P}
QCP = {p: S_QC[p] / S_BATCH[p] for p in P}
JU_P = {p: sum(JU[(p, r)] for r in RR) for p in P}
ALAT_P = {p: sum(JAM_RUN[(p, s)] for s in S) for p in P}
# K-23 kebutuhan bahan per parameter; K-26 km per parameter
RESEP = {}
for p in P:
    RESEP[(p, RK)] = REAGEN[p] / PPS[p]; RESEP[(p, SA_)] = STD[p]
    RESEP[(p, GS)] = INJ[p] * GAS_I[p]; RESEP[(p, KF)] = INJ[p] * KOL_I[p]
KMP = {p: KM_ORDER[p] / (SPO[p] * PPS[p]) for p in P}

# ------------------------------------------------------------------ K-10, K-11 tenaga dan instrumen
TN = {t: {} for t in T}
AL = {t: {} for t in T}
for i, t in enumerate(T):
    hk = DAYS[t] - LIBUR[t]
    for r in RR:
        orang = HC['LANGSUNG'] * PORSI_PERAN[r]; harian = HARIAN_R[r]
        hadir = hk - ABSEN[r]
        reg = (orang + harian) * JAM_SHIFT[r] * hadir
        TN[t][r] = dict(hk=hk, orang=orang, harian=harian, hadir=hadir, reg=reg, kap=reg + LEMBUR_JAM[r], jh=harian * JAM_SHIFT[r] * hadir)
    for s in S:
        kotor = UNIT_ALAT[s] * JAM_OP_ALAT[s] * hk
        henti = (KALIB[s][i] + HENTI[s][i]) / kotor
        AL[t][s] = dict(kotor=kotor, henti=henti, sedia=kotor * (1 - henti))

# ------------------------------------------------------------------ K-12..K-16 volume dan pendapatan
REV = {t: {} for t in T}
VP = {t: {} for t in T}
for i, t in enumerate(T):
    for p in P:
        for c in C:
            uji = SAMPEL[(p, c)][i] * (1 - TOLAK_S[p])
            minta = uji * PPS[p]
            vols = minta - TOLAK[(p, c)][i]                              # skenario volume kosong
            kot = vols * HARGA[(p, c)]                                   # skenario harga kosong
            disk = kot * DISKON[(p, c)]
            sla = (kot - disk) * SLA[(p, c)]
            REV[t][(p, c)] = dict(sampel=SAMPEL[(p, c)][i], uji=uji, minta=minta, tolak=TOLAK[(p, c)][i], vols=vols, vtt=VTT[(p, c)][i],
                                  kot=kot, disk=disk, sla=sla, neto=kot - disk - sla)
        tag = sum(REV[t][(p, c)]['vols'] for c in C); tt = sum(REV[t][(p, c)]['vtt'] for c in C)
        VP[t][p] = dict(tag=tag, tt=tt, kerja=tag + tt)
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(p, c)]['vols'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-21, K-22 jam
JM = {t: {} for t in T}
for t in T:
    per_r = {}
    for r in RR:
        tag = sum(VP[t][p]['tag'] * JU[(p, r)] for p in P)
        tt = sum(VP[t][p]['tt'] * JU[(p, r)] for p in P)
        rv = sum(VP[t][p]['kerja'] * JU[(p, r)] * REVP[p] for p in P)
        mt = sum(VP[t][p]['kerja'] * JU[(p, r)] * QCP[p] for p in P)
        tg = sum(VP[t][p]['kerja'] * JU[(p, r)] * TUNGGUP[p] for p in P)
        butuh = tag + tt + rv + mt + tg
        per_r[r] = dict(tag=tag, tt=tt, rv=rv, mt=mt, tg=tg, butuh=butuh, util=butuh / TN[t][r]['reg'])
    penentu = max(RR, key=lambda r: per_r[r]['util'])
    butuh_tot = sum(per_r[r]['butuh'] for r in RR); kap_tot = sum(TN[t][r]['kap'] for r in RR)
    jo = {p: VP[t][p]['kerja'] * JU_P[p] * (1 + REVP[p] + QCP[p] + TUNGGUP[p]) for p in P}
    ja = {p: VP[t][p]['kerja'] * ALAT_P[p] * (1 + REVP[p]) for p in P}
    JM[t] = dict(r=per_r, penentu=penentu, upen=per_r[penentu]['util'], butuh_tot=butuh_tot, kap_tot=kap_tot,
                 serap=min(F(1), butuh_tot / kap_tot), jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()),
                 uk_tot=sum(VP[t][p]['kerja'] for p in P), luas_tot=sum(LUAS.values()))

# ------------------------------------------------------------------ K-23..K-25 bahan
PK = {t: {(p, m): VP[t][p]['kerja'] * RESEP[(p, m)] * (1 + REVP[p]) * (1 + SELISIH[m]) for p in P for m in M} for t in T}
PAKAI_M = {t: {m: sum(PK[t][(p, m)] for p in P) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv = O['stok'][m], O['pers'][m]
    for i, t in enumerate(T):
        harga = HARGA_LOKAL[m][i]                                      # skenario bahan kosong, tidak diindeks
        pakai = PAKAI_M[t][m]; pakai_n = PAKAI_M[T[nxt_i(i)]][m]
        target = pakai_n * DIO[m] / DAYS[t]
        beli = max(F(0), pakai + target - su)
        akhir = su + beli - pakai
        beli_rp = beli * harga
        avg = (sv + beli_rp) / (su + beli)
        nilai_pakai = pakai * avg
        ev = sv + beli_rp - nilai_pakai
        INV[t][m] = dict(su=su, sv=sv, harga=harga, pakai=pakai, pakai_n=pakai_n, target=target, beli=beli, akhir=akhir,
                         beli_rp=beli_rp, avg=avg, nilai_pakai=nilai_pakai, ev=ev)
        su, sv = akhir, ev
BB = {t: {(p, m): PK[t][(p, m)] * INV[t][m]['avg'] for p in P for m in M} for t in T}

# ------------------------------------------------------------------ K-26, K-27, K-15
DL = {t: {} for t in T}
for t in T:
    I = IINF[t]
    for p in P:
        dinas = VP[t][p]['kerja'] * KMP[p] * BIAYA_KM[p] * I
        DL[t][p] = dict(dinas=dinas, tagih=dinas * DINAS_TAGIH[p] * (VP[t][p]['tag'] / VP[t][p]['kerja'] if VP[t][p]['kerja'] else 0), sub=VP[t][p]['kerja'] * SUBKON_UNIT.get(p, 0) * I,
                        lain=F(BIAYA_LAIN.get((p, t), 0)), bahan=sum(BB[t][(p, m)] for m in M))

# ------------------------------------------------------------------ K-19 aset kontrak, uang muka kontrak, dasar tagihan
KT = {t: {} for t in T}
ak_prev = {c: F(O['aset_kontrak'][c]) for c in C}; lk_prev = {c: F(O['liab_kontrak'][c]) for c in C}
for i, t in enumerate(T):
    for c in C:
        neto = NETO_C[t][c]
        ak = neto * HARI_BELUM_TAGIH[c] / DAYS[t]
        um = F(UM_KONTRAK.get(c, [0, 0, 0])[i])
        tersedia = lk_prev[c] + um
        diakui = min(tersedia, neto)
        lk = lk_prev[c] + um - diakui
        tagihan = neto - (ak - ak_prev[c]) - diakui
        KT[t][c] = dict(neto=neto, ak0=ak_prev[c], ak=ak, um=um, lk0=lk_prev[c], tersedia=tersedia, diakui=diakui, lk=lk,
                        tagihan=tagihan, dppn=tagihan + um)              # butir 6: dasar PPN keluaran
        ak_prev[c] = ak; lk_prev[c] = lk

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
FA = {t: {} for t in T}
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    harga, akum, adp = F(h0), F(ak0), F(0)
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=F(CAPEX.get((a_, t), 0)), peny=F(0),
                 lepas_h=F(0), lepas_ak=F(0), hasil=F(HASIL.get((a_, t), 0)), laba=F(0), pindah=F(0))
        adp += d['capex']
        if SIAP.get(a_) == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if LEPAS.get(a_) == t:
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = tgl if tgl else SIAP.get(a_)
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + umur:
                d['peny'] = (harga - sisa) / umur
                akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=tuj)
        FA[t][a_] = d
rs = SEWA_DISK / 12
PV = SEWA_BAYAR * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)
LS = {}
liab, rou = F(0), F(0)
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = F(SEWA_BAYAR); liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
PP = {}
pre = F(O['prepaid']); pre_sisa = F(O['prepaid'])
for i, t in enumerate(T):
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT          # K-65
    am_awal = min(O['prepaid'] / pembagi, pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += v_ / MASA_MANFAAT
    bayar = F(PREPAID_BAYAR.get(t, 0))
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, sisa0=pre_sisa, am_baru=am_baru, amort=am_awal + am_baru,
                 akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal
    pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a_]['peny'] for a_ in A if AS[a_][0] == tuj) + (LS[t]['peny'] if SEWA_TUJUAN == tuj else 0)

# ------------------------------------------------------------------ SDM (K-50..K-58)
SD = {t: {} for t in T}
thr_b = {k: F(O['thr'][k]) for k in K}; bon_b = {k: F(O['bonus'][k]) for k in K}
for i, t in enumerate(T):
    nmon = int(t[-2:])
    for k in K:
        dasar = (GP[k] + TJ[k]) * IUPAH[t]                          # skenario upah kosong
        gaji = HC[k] * dasar * (1 + LEMBUR.get(k, 0))
        jam = harian = F(0)
        if k == 'LANGSUNG':   # K-52
            jam = sum(TN[t][r]['jh'] for r in RR)
            harian = jam * TARIF_JAM * IUPAH[t]
        thr = HC[k] * dasar * FTHR[k] / 12
        bon = HC[k] * dasar * FBON[k] / 12
        kes = HC[k] * min(dasar, BKES) * TKES
        jht = HC[k] * dasar * TJHT; jkk = HC[k] * dasar * TJKK; jkm = HC[k] * dasar * TJKM
        jp = HC[k] * min(dasar, BJP) * TJP
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]
        thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0)
        thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]
        bon_bayar = bon_aw + bon if nmon == BULAN_BONUS else F(0)
        bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        ug = (gaji + harian) * HBG / DAYS[t]
        ub = bpjs * HBB / DAYS[t]
        SD[t][k] = dict(hc=F(HC[k]), dasar=dasar, gaji=gaji, jam=jam, harian=harian, thr=thr, bon=bon,
                        kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, bpjs=bpjs, tot=tot, ug=ug, ub=ub, thr_aw=thr_aw,
                        thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_ak=bon_b[k], bon_bayar=bon_bayar)

# ------------------------------------------------------------------ K-28 aset pengembangan
DV = {}
saldo = F(O['pengembangan']); awal_sisa = F(O['pengembangan'])
for i, t in enumerate(T):
    pk = PORSI_KAPITAL[i]
    dasar_k = SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']
    kap = dasar_k * 1 * pk
    DV[t] = dict(pk=pk, dasar=dasar_k, kap=kap)
for i, t in enumerate(T):
    cic = [(tb, DV[tb]['kap'] / MASA_AMORT) for tb in T if mi(tb) <= mi(t) < mi(tb) + MASA_AMORT]
    amort_awal = min(O['pengembangan'] / SISA_PENGEMBANGAN, awal_sisa) if SISA_PENGEMBANGAN else F(0)
    awal_sisa -= amort_awal
    amort = sum(x for _, x in cic) + amort_awal
    s0 = saldo
    saldo = saldo + DV[t]['kap'] - amort
    DV[t].update(cic=cic, amort_awal=amort_awal, amort=amort, s0=s0, saldo=saldo)

# ------------------------------------------------------------------ pool, faktor serap, alokasi, upah, beban pokok (K-29..K-37)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; j = JM[t]; pk = DV[t]['pk']
    pool = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * 1 * (1 - pk), G2: SD[t]['STAF_PABRIK']['tot'] * 1 * (1 - pk),
            G3: peny_tuj(t, 'PABRIK') * 1}
    for g_, v_ in POOL_DASAR.items(): pool[g_] = v_ * I                 # skenario energi kosong
    btot = {'orang': j['jo_tot'], 'alat': j['ja_tot']}
    gerak = {g_: POOL_TARIF[g_][i] * btot[TARIF_BASIS[g_]] * I for g_ in POOL_TARIF}   # K-29a
    gerak_tot = sum(gerak.values())
    bas = {'orang': j['jo'], 'alat': j['ja'], 'unit': {p: VP[t][p]['kerja'] for p in P}, 'luas': {p: F(LUAS[p]) for p in P}}
    sb = {k_: sum(v_.values()) for k_, v_ in bas.items()}
    ovh_gerak = {p: sum(gerak[g_] * bas[TARIF_BASIS[g_]][p] / sb[TARIF_BASIS[g_]] for g_ in POOL_TARIF) for p in P}
    gerak_p = {(g_, p): gerak[g_] * bas[TARIF_BASIS[g_]][p] / sb[TARIF_BASIS[g_]] for g_ in POOL_TARIF for p in P}
    fs = min(F(1), j['upen'] / KAPN)
    var = {g_: pool[g_] * POOL_VAR.get(g_, 0) for g_ in G}
    tet = {g_: pool[g_] - var[g_] for g_ in G}
    serap = {g_: tet[g_] * fs for g_ in G}
    idle = sum(tet[g_] - serap[g_] for g_ in G)
    alok = {p: {g_: (var[g_] + serap[g_]) * bas[POOL_BASIS[g_]][p] / sb[POOL_BASIS[g_]] for g_ in G} for p in P}
    sdm_l = SD[t]['LANGSUNG']['tot'] * 1
    upah_serap = sdm_l * j['serap']
    bench = sdm_l * (1 - j['serap'])
    for p in P:
        upah = upah_serap * j['jo'][p] / j['jo_tot']
        ovh_alok = sum(alok[p].values())
        ovh = ovh_alok + ovh_gerak[p]
        d = DL[t][p]
        hpp = d['bahan'] + upah + d['dinas'] + d['sub'] + d['lain'] + ovh      # K-37
        CO[t][p] = dict(upah=upah, alok=alok[p], ovh_alok=ovh_alok, ovh_gerak=ovh_gerak[p], ovh=ovh, hpp=hpp)
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_p=gerak_p, gerak_tot=gerak_tot, var=var, tet=tet, serap=serap, idle=idle,
                      fs=fs, sdm_l=sdm_l, upah_serap=upah_serap, bench=bench, sb=sb)

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman'][KI]), rk=F(O['pinjaman'][RKN]),
          modal=F(O['modal']), ug={k: F(O['gaji'][k]) for k in K}, ubp={k: F(O['bpjs'][k]) for k in K},
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=F(O['provisi']), pt=F(O['pt']), oci=F(O['akum_oci']),
          umpk=F(O['um_pemasok']), umd=F(O['um_dinas']),
          ak={c: F(O['aset_kontrak'][c]) for c in C}, lk={c: F(O['liab_kontrak'][c]) for c in C})

def bs_open():
    piut = sum(O['piutang'].values()); ck = sum(O['ckpn'].values())
    pers = sum(O['pers'].values())
    lain_e = sum(O['aset_kontrak'].values()) + O['um_dinas']
    mka = piut - ck + pers + lain_e + O['um_pemasok'] + O['prepaid']                     # K-95
    mkl = (O['utang_bahan'] + O['utang_lain'] + O['akrual'] + sum(O['thr'].values())
           + sum(O['gaji'].values()) + sum(O['bpjs'].values()) + sum(O['bonus'].values()) + O['imbalan']
           + O['pph'] + O['ppn'] + O['provisi'] + sum(O['liab_kontrak'].values()))   # K-96
    fa = sum(AS[a_][4] - AS[a_][5] for a_ in A)
    aset = O['kas'] + mka + fa + O['pengembangan'] + O['pt']                               # K-102
    liab = mkl + sum(O['pinjaman'].values())
    return dict(mka=F(mka), mkl=F(mkl), aset=F(aset), liab=F(liab), pers=F(pers), fa=F(fa))
OPEN = bs_open()
assert OPEN['aset'] == OPEN['liab'] + O['modal'] + O['akum_oci'] + O['saldo_laba']
st['sl'] = O['saldo_laba']
prev = dict(mka=OPEN['mka'], mkl=OPEN['mkl'])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    rev = REV[t]; neto_c = NETO_C[t]; c_ = CO[t]['_']; kt = KT[t]
    tagih_dinas = sum(DL[t][p]['tagih'] for p in P)
    pend = sum(neto_c.values()) + tagih_dinas                                     # K-16
    # beban pokok (K-37)
    hpp_lini = sum(CO[t][p]['hpp'] for p in P)
    hpp = hpp_lini + c_['idle'] + c_['bench'] + DV[t]['amort']
    # beban penjualan (K-40..K-44)
    kirim = sum(VOL_C[t][c] * KIRIM_UNIT.get(c, 0) for c in C)
    komisi = sum(neto_c[c] * KOMISI_PCT.get(c, 0) for c in C)
    promosi = PROMOSI * I
    listing = sum(LISTING.get(c, 0) for c in C)
    jual_khusus = sum(F(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])[i]) for c in C)
    piut = {c: kt[c]['tagihan'] * (1 + PKENA[c] * TPPN) * DSO[c] / D for c in C}
    ckpn = {c: piut[c] * CKPN_PCT.get(c, 0) for c in C}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + jual_khusus
    # beban umum (K-45)
    ga = {k_: v_ * I for k_, v_ in GA.items()}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    bersama = BIAYA_BERSAMA * PORSI_ENTITAS
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + IMBAL + PP[t]['amort'] + bersama
    # lain-lain, keuangan (K-100)
    laba_lepas = sum(FA[t][a_]['laba'] for a_ in A)
    prov_b = F(PROVISI_BEBAN.get(t, 0)); prov_p = F(PROVISI_PAKAI.get(t, 0))
    lain = laba_lepas + LAIN_LAIN.get(t, 0) - prov_b
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a_]['peny'] for a_ in A)
    peny_tot = peny_reg + LS[t]['peny'] + DV[t]['amort']                    # K-101
    bunga_ki = st['ki'] * BUNGA[KI] / 12
    bunga_rk = st['rk'] * BUNGA[RKN] / 12
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - PDPT_BUNGA
    lsp = ebit - keu
    # pajak (K-83..K-87)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += KOREKSI
    pkp = st['lsp_ytd'] + st['kor_ytd'] - RUGI_FISKAL_AWAL
    pph_ytd = max(F(0), pkp) * TPPH
    pph = pph_ytd - st['pph_ytd']; pph_ytd0 = st['pph_ytd']; st['pph_ytd'] = pph_ytd
    pt = F(PT_SALDO[i]); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = F(UKUR_ULANG.get(t, 0)); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = (sum(kt[c]['dppn'] * PKENA[c] for c in C) + tagih_dinas) * TPPN
    beli_b = sum(INV[t][m]['beli_rp'] for m in M)
    pool_tunai = sum(c_['pool'][g_] for g_ in G[3:]) + c_['gerak_tot']
    dinas = sum(DL[t][p]['dinas'] for p in P); sub = sum(DL[t][p]['sub'] for p in P); blain = sum(DL[t][p]['lain'] for p in P)
    ovh_tunai = pool_tunai + dinas + sub + blain                             # K-66
    dasar_lain = ga_tot + ovh_tunai + kirim + promosi + listing + jual_khusus
    capex = sum(FA[t][a_]['capex'] for a_ in A)
    ppn_m = (beli_b + dasar_lain + capex) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph29 = F(BAYAR_PPH29.get(t, 0))
    pph_akhir = st['pph'] + pph - PPH25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_b * (1 + TPPN * PMASUK) * DPO_B / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * DPO_L / D
    akr = (ga_tot + ovh_tunai) * HAKR / D
    imb = st['imb'] + IMBAL - PESANGON.get(t, 0) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = sum(INV[t][m]['ev'] for m in M)
    umd = dinas * HARI_UM_DINAS / D
    ak_tot = sum(kt[c]['ak'] for c in C); lk_tot = sum(kt[c]['lk'] for c in C)
    umpk = F(UM_PEMASOK[i])
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + ak_tot + umd + umpk + PP[t]['akhir']
    mkl = (ub + ul + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + prov + lk_tot)
    # arus kas (K-103)
    op = lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) + (mkl - prev['mkl']) - ukur
    hasil = sum(FA[t][a_]['hasil'] for a_ in A)
    kapital = DV[t]['kap']
    inv = hasil - capex - kapital
    cair = F(CAIR.get(t, 0)); angs = F(ANGSURAN.get(t, 0)); setor_modal = F(SETOR_MODAL.get(t, 0)); div = F(DIVIDEN.get(t, 0))
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    sisa_plafon = PLAFON - st['rk']
    if kas_pre < KAS_MIN:
        rv = min(KAS_MIN - kas_pre, sisa_plafon)
    else:
        rv = -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv
    kas = kas_pre + rv
    # kas metode langsung (pemeriksaan terpisah)
    sdm_kas = sum(SD[t][k]['gaji'] + SD[t][k]['harian'] - (SD[t][k]['ug'] - st['ug'][k]) +
                  SD[t][k]['bpjs'] - (SD[t][k]['ub'] - st['ubp'][k]) + SD[t][k]['thr_bayar'] + SD[t][k]['bon_bayar'] for k in K)
    f_ = 1 + TPPN * PMASUK
    masuk = (sum(kt[c]['tagihan'] * (1 + PKENA[c] * TPPN) for c in C) - (sum(piut.values()) - sum(st['piut'].values()))
             + tagih_dinas * (1 + TPPN) + sum(kt[c]['um'] * (1 + PKENA[c] * TPPN) for c in C)
             + hasil + PDPT_BUNGA + LAIN_LAIN.get(t, 0) + cair + setor_modal + max(F(0), rv))
    keluar = (beli_b * f_ - (ub - st['ub']) + dasar_lain * f_ - (ul - st['ul']) - (akr - st['akr'])
              + (umd - st['umd']) + (umpk - st['umpk'])
              + sdm_kas + komisi + bersama + PESANGON.get(t, 0) + prov_p + PP[t]['bayar']
              + capex * f_ + LS[t]['bayar']
              + bunga_ki + bunga_rk + angs + setor + PPH25 + pph29 + div + max(F(0), -rv))
    kas_langsung = st['kas'] + masuk - keluar
    # neraca (K-102)
    fa_h = sum(FA[t][a_]['h'] for a_ in A); fa_ak = sum(FA[t][a_]['ak'] for a_ in A); adp = sum(FA[t][a_]['adp'] for a_ in A)
    pengembangan = DV[t]['saldo']
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal
    sl = st['sl'] + lb - div
    akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + pengembangan + pt
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(rev=rev, neto_c=neto_c, tagih_dinas=tagih_dinas, pend=pend, hpp_lini=hpp_lini, idle=c_['idle'],
                bench=c_['bench'], amort=DV[t]['amort'], hpp=hpp, kirim=kirim, komisi=komisi,
                promosi=promosi, listing=listing, jual_khusus=jual_khusus, piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()),
                piut0=sum(st['piut'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot, bersama=bersama,
                peny_umum=peny_umum, bu=bu, laba_lepas=laba_lepas,
                prov_b=prov_b, prov_p=prov_p, prov=prov, prov0=st['prov'],
                lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot,
                ebitda=ebit + peny_tot, bunga_ki=bunga_ki, bunga_rk=bunga_rk, keu=keu, lsp=lsp, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt,
                lb=lb, ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_b=beli_b, pool_tunai=pool_tunai,
                dinas=dinas, sub=sub, blain=blain, ovh_tunai=ovh_tunai,
                dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor,
                ppn_awal=st['ppn'], ppn_akhir=ppn_akhir, pph_awal=st['pph'], pph29=pph29, pph_akhir=pph_akhir,
                ub=ub, ul=ul, akr=akr, imb=imb, imb0=st['imb'], pers=pers, umd=umd, ak_tot=ak_tot, lk_tot=lk_tot,
                umpk=umpk, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], op=op,
                hasil=hasil, kapital=kapital, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div, fin0=fin0,
                kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, kas_langsung=kas_langsung,
                masuk=masuk, keluar=keluar, fa_h=fa_h, fa_ak=fa_ak, adp=adp, pengembangan=pengembangan,
                ki=ki, rk=rk, modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'], ki0=st['ki'],
                rk0=st['rk'], sdm_kas=sdm_kas, umd0=st['umd'])
    st.update(kas=kas, piut=piut, ckpn=ckpn, akr=akr, ub=ub, ul=ul, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl,
              ug={k: SD[t][k]['ug'] for k in K}, ubp={k: SD[t][k]['ub'] for k in K}, prov=prov, pt=pt, oci=akum_oci,
              umpk=umpk, umd=umd, modal=modal)
    prev = dict(mka=mka, mkl=mkl)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = []
    for i, t in enumerate(T):
        x = R[t]; c_ = CO[t]['_']; j = JM[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas tidak langsung - kas langsung', x['kas'] - x['kas_langsung']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for m in M:
            n = INV[t][m]
            out.append((t, f'mutasi stok {m}', n['su'] + n['beli'] - n['pakai'] - n['akhir']))
            out.append((t, f'mutasi saldo Rp {m}', n['sv'] + n['beli_rp'] - n['nilai_pakai'] - n['ev']))
            out.append((t, f'saldo Rp = stok akhir x harga rata-rata {m}', n['ev'] - n['akhir'] * n['avg']))
            out.append((t, f'nilai dipakai = biaya bahan semua lini {m}', n['nilai_pakai'] - sum(BB[t][(p, m)] for p in P)))
            assert n['beli'] > 0 and n['su'] + n['beli'] > 0, (t, m)
        for c in C:
            k_ = KT[t][c]
            out.append((t, f'mutasi liabilitas kontrak {c}', k_['lk0'] + k_['um'] - k_['diakui'] - k_['lk']))
            out.append((t, f'neto = tagihan + kenaikan aset kontrak + diakui dari uang muka {c}',
                        k_['neto'] - k_['tagihan'] - (k_['ak'] - k_['ak0']) - k_['diakui']))
        d = DV[t]
        out.append((t, 'mutasi aset pengembangan', d['s0'] + d['kap'] - d['amort'] - d['saldo']))
        out.append((t, 'pool dasar - (alokasi + menganggur)',
                    sum(c_['pool'].values()) - sum(CO[t][p]['ovh_alok'] for p in P) - c_['idle']))
        out.append((t, 'bagian bertarif - overhead mengikuti kegiatan', c_['gerak_tot'] - sum(CO[t][p]['ovh_gerak'] for p in P)))
        out.append((t, 'kontrol K-37: overhead lini + menganggur - (pool + bertarif)',
                    sum(CO[t][p]['ovh'] for p in P) + c_['idle'] - sum(c_['pool'].values()) - c_['gerak_tot']))
        out.append((t, 'kontrol K-37: upah lini + tenaga menganggur - SDM LANGSUNG',
                    sum(CO[t][p]['upah'] for p in P) + c_['bench'] - SD[t]['LANGSUNG']['tot']))
        out.append((t, 'kontrol K-22: jam orang semua lini - jam dibutuhkan semua peran', j['jo_tot'] - j['butuh_tot']))
        out.append((t, 'kontrol K-28: SDM TL + SP - (pool 1 + pool 2 + kapitalisasi)',
                    SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot'] - c_['pool'][G1] - c_['pool'][G2] - d['kap']))
        # pembagi wajib tidak nol
        for r in RR: assert TN[t][r]['reg'] > 0 and TN[t][r]['hadir'] > 0
        assert j['kap_tot'] > 0 and j['jo_tot'] > 0 and j['ja_tot'] > 0 and j['uk_tot'] > 0 and j['luas_tot'] > 0
        for p in P: assert VP[t][p]['tag'] > 0 and PPS[p] > 0 and SPO[p] > 0 and S_BATCH[p] > 0, (t, p)
        for s in S: assert AL[t][s]['sedia'] > 0
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c_ = CO[t]['_']; j = JM[t]
        print('==', t, 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]))
        for r in RR:
            print('  ', r, 'reg', float(TN[t][r]['reg']), 'kap', float(TN[t][r]['kap']), 'butuh', round(float(j['r'][r]['butuh']), 1),
                  'util', round(float(j['r'][r]['util']), 4))
        print('  penentu', j['penentu'], 'serap', round(float(j['serap']), 4), 'fs', round(float(c_['fs']), 4),
              'idle', rnd(c_['idle']), 'bench', rnd(c_['bench']))
        for p in P:
            print('  ', p[:20], {k_: float(v_) for k_, v_ in VP[t][p].items()}, 'jo', round(float(j['jo'][p]), 1), 'ja', round(float(j['ja'][p]), 1), 'hpp', rnd(CO[t][p]['hpp']))
        for s in S: print('   alat', s, round(float(AL[t][s]['sedia']), 1))
        for m in M:
            n = INV[t][m]
            print('  ', m, 'pakai', round(float(n['pakai']), 2), 'target', round(float(n['target']), 2), 'beli', round(float(n['beli']), 2),
                  'avg', round(float(n['avg']), 2), 'ev', rnd(n['ev']))
        print(' kontrak', {c: {k_: rnd(v_) for k_, v_ in KT[t][c].items()} for c in C})
        print(' SDM', {k: rnd(SD[t][k]['tot']) for k in K}, 'harian', rnd(SD[t]['LANGSUNG']['harian']), 'kapital', rnd(DV[t]['kap']), 'amort', rnd(DV[t]['amort']))
        print(' pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print(' kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin0', rnd(x['fin0']), 'kas_pre', rnd(x['kas_pre']),
              'rv', rnd(x['rv']), 'rk', rnd(x['rk']), 'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']))
        print(' piut', {c: rnd(v_) for c, v_ in x['piut'].items()}, 'umd', rnd(x['umd']),
              'aset', rnd(x['aset']), 'mka', rnd(x['mka']), 'mkl', rnd(x['mkl']))
    print('saldo laba awal', O['saldo_laba'], 'aset awal', OPEN['aset'])
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
