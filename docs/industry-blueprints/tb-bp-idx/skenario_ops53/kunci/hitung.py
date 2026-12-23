# Hitung tangan KUNCI OPS-53 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-53 + masukan/*.csv apa adanya.
# Tidak membaca registry/mesin. Presisi penuh (Fraction); pembulatan hanya saat menulis kunci.
# Lapis umum disesuaikan dari skenario_ops54/hitung.py dengan membaca ulang tiap K-nn; bagian B-E ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-53'
MAS = OUT + '/masukan'
def baca(f): return list(csv.DictReader(open(MAS + '/' + f, encoding='utf-8')))

# ------------------------------------------------------------------ MASUKAN (dibaca, tidak diketik ulang)
PER = baca('periode.csv')
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
assert all(r['status'] == 'BP' for r in PER) and T == ['2027-01', '2027-02', '2027-03']
ISI, TERPAKAI = {}, set()
for r in baca('isian.csv'):
    for t in (T if r['periode'] == '*' else [r['periode']]):
        k_ = (r['id'], r['indeks'], t); assert k_ not in ISI, k_; ISI[k_] = r['nilai']
SAW = {}
for r in baca('saldo_awal.csv'): SAW[(r['id'], r['indeks'])] = F(r['nilai'])
SAW_PAKAI = set()
ANG = baca('anggota.csv')
def ang(d): return [r['anggota'] for r in ANG if r['dimensi'] == d]
def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def teks(id_, t, **kw):
    k_ = (id_, ix(**kw), t)
    if k_ in ISI: TERPAKAI.add(id_); return ISI[k_]
    return None
def v(id_, t, **kw):                                      # K-04: kosong = nol
    s = teks(id_, t, **kw); return F(s) if s not in (None, '') else F(0)
def s0(id_, **kw):
    k_ = (id_, ix(**kw)); SAW_PAKAI.add(k_); return SAW.get(k_, F(0))
T0 = T[0]
def tetap(id_, **kw):                                     # masukan yang sama di ketiga bulan
    x = {v(id_, t, **kw) for t in T}; assert len(x) == 1, (id_, kw); return x.pop()

P, C, RR, S, M, G, K, A = (ang(d) for d in 'pcrsmgka')
PTB = 'pekerjaan tambahan'; assert PTB in P
G1, G2, G3, G4, G5, G6, G7, G8, G9, G10 = G
KI, RK = 'kredit investasi', 'rekening koran'
FAS = ang('f'); DEPT = ang('d'); SEWA, = ang('l')
assert FAS == [KI, RK] and teks('L1.12.JENIS', T0, f=KI) == 'BERJANGKA' and teks('L1.12.JENIS', T0, f=RK) == 'REVOLVER'
assert K == ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
PC = [(p, c) for p in P for c in C]
LIBUR = {t: v('L1.1.HARI_LIBUR', t) for t in T}
INFL = [v('L1.1.INFLASI', t) for t in T]; NAIK_UPAH = [v('L1.1.NAIK_UPAH', t) for t in T]
assert all(teks('L1.1.STATUS', t) == 'BP' for t in T)
assert not any(k_[0].startswith('L1.17.') for k_ in ISI)     # skenario kosong (K-08): semua faktor 1

POOL_ID = {G4: 'L2.E8.POOL_PEML_ALAT_DASAR', G5: 'L2.E8.POOL_KENDARAAN_DASAR', G6: 'L2.E8.POOL_LISENSI_DASAR',
           G7: 'L2.E8.POOL_UTIL_OPS_DASAR', G8: 'L2.E8.POOL_ASURANSI_OPS_DASAR', G9: 'L2.E8.POOL_PELATIHAN_DASAR',
           G10: 'L2.E8.POOL_PEML_FASILITAS_DASAR'}
POOL_DASAR = {g_: tetap(i_) for g_, i_ in POOL_ID.items()}
POOL_TARIF_ID = {G4: 'L2.E8.POOL_PEML_ALAT_TARIF', G5: 'L2.E8.POOL_KENDARAAN_TARIF', G7: 'L2.E8.POOL_UTIL_OPS_TARIF'}
POOL_TARIF = {g_: [v(i_, t) for t in T] for g_, i_ in POOL_TARIF_ID.items()}
TARIF_BASIS = {G4: 'alat', G5: 'orang', G7: 'alat'}
POOL_VAR = {g_: tetap('L2.E8.POOL_VAR_PCT', g=g_) for g_ in G}
POOL_BASIS = {G1: 'orang', G2: 'orang', G3: 'alat', G4: 'alat', G5: 'orang', G6: 'unit', G7: 'alat', G8: 'orang',
              G9: 'orang', G10: 'luas'}                       # tabel K-29
KAPN = tetap('L2.E8.KAP_NORMAL'); LUAS = {p: tetap('L2.E8.LUAS_JASA', p=p) for p in P}
BERSAMA_E = tetap('L2.E8.PORSI_BERSAMA'); SISA_MASA_PGB = tetap('L2.E8.SISA_MASA_PENGEMBANGAN')   # kosong = 0 (K-28)
PORSI_KAPITAL = [v('L2.E8.PORSI_KAPITAL', t) for t in T]; MASA_AMORT = int(tetap('L2.E8.MASA_AMORT_PENGEMBANGAN'))
HARI_UM_DINAS = tetap('L2.E8.HARI_UM_DINAS')
HARI_BELUM_TAGIH = {c: tetap('L2.E8.HARI_BELUM_TAGIH', c=c) for c in C}
SELISIH = {m: tetap('L2.E8.SELISIH_PAKAI', m=m) for m in M}; DIO = {m: tetap('L2.E8.DIO_BAHAN', m=m) for m in M}
ULANG, QCP, TUNGGUP = ({p: tetap(i_, p=p) for p in P} for i_ in ('L2.E8.ULANG_PCT', 'L2.E8.QC_PCT', 'L2.E8.TUNGGU_PCT'))
MAT = {(p, m): tetap('L3.OPS53.MATERIAL_UNIT', p=p, m=m) for p in P for m in M}
ALAT = {(p, s): tetap('L3.OPS53.JAM_ALAT_LINGKUP', p=p, s=s) for p in P for s in S}
ALAT_P = {p: sum(ALAT[(p, s)] for s in S) for p in P}

# ------------------------------------------------------------------ lapis umum
_k = lambda id_: {k: tetap(id_, k=k) for k in K}
HC, GP, TJ, LEMBUR, FTHR, FBON = map(_k, ('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.LEMBUR_PCT',
                                          'L1.9.FAKTOR_THR', 'L1.9.FAKTOR_BONUS'))
TARIF_JAM = tetap('L1.9.TARIF_JAM_HARIAN'); BULAN_THR = tetap('L1.9.BULAN_THR'); BULAN_BONUS = tetap('L1.9.BULAN_BONUS')
TKES, BKES, TJHT, TJKK, TJKM, TJP, BJP = map(tetap, ('L1.9.TARIF_KES', 'L1.9.BATAS_KES', 'L1.9.TARIF_JHT', 'L1.9.TARIF_JKK',
                                                    'L1.9.TARIF_JKM', 'L1.9.TARIF_JP', 'L1.9.BATAS_JP'))
HBG, HBB, HAKR = map(tetap, ('L1.9.HARI_BAYAR_GAJI', 'L1.9.HARI_BAYAR_BPJS', 'L1.12.HARI_AKRUAL'))
IMBAL = tetap('L1.9.IMBALAN_KERJA')
_t = lambda id_, **kw: {t: v(id_, t, **kw) for t in T}
PESANGON, UKUR_ULANG = _t('L1.9.BAYAR_PESANGON'), _t('L1.9.UKUR_ULANG')
GA = {}
for i_ in sorted({k_[0] for k_ in ISI if k_[0].startswith('L1.10.')}):
    for d in DEPT:
        if tetap(i_, d=d): GA[(i_, d)] = tetap(i_, d=d)
BIAYA_BERSAMA, PORSI_ENTITAS, PROMOSI = map(tetap, ('L1.18.BIAYA_BERSAMA', 'L1.18.PORSI_ENTITAS', 'L1.8.PROMOSI_DASAR'))
_c = lambda id_: {c: tetap(id_, c=c) for c in C}
LISTING, KIRIM_UNIT, KOMISI_PCT, CKPN_PCT, DSO, PKENA = map(_c, ('L1.8.LISTING', 'L1.8.KIRIM_UNIT', 'L1.8.KOMISI_PCT',
                                                               'L1.14.CKPN_PCT', 'L1.14.DSO', 'L1.13.PORSI_KENA_PPN'))
DPO_B, DPO_L = tetap('L1.14.DPO_BAHAN'), tetap('L1.14.DPO_LAIN')
UM_PEMASOK = [v('L1.14.UM_PEMASOK', t) for t in T]
AS = {}
for a_ in A:
    AS[a_] = (teks('L1.11.TUJUAN', T0, a=a_), int(tetap('L1.11.UMUR', a=a_)), tetap('L1.11.NILAI_SISA', a=a_), teks('L1.11.TGL', T0, a=a_),
              tetap('L1.11.HARGA_AWAL', a=a_), tetap('L1.11.AKUM_AWAL', a=a_))
    assert AS[a_][4] == s0('L1.11.HARGA', a=a_) and AS[a_][5] == s0('L1.11.AKUM', a=a_) and s0('L1.11.ADP', a=a_) == 0
CAPEX = {(a_, t): v('L1.11.CAPEX', t, a=a_) for a_ in A for t in T if v('L1.11.CAPEX', t, a=a_)}
SIAP = {a_: teks('L1.11.BULAN_SIAP', T0, a=a_) for a_ in A if teks('L1.11.BULAN_SIAP', T0, a=a_)}
LEPAS = {a_: teks('L1.11.BULAN_LEPAS', T0, a=a_) for a_ in A if teks('L1.11.BULAN_LEPAS', T0, a=a_)}
HASIL = {(a_, t): v('L1.11.HASIL_JUAL', t, a=a_) for a_ in A for t in T if v('L1.11.HASIL_JUAL', t, a=a_)}
SEWA_TUJUAN, SEWA_MULAI = teks('L1.12.TUJUAN_SEWA', T0, l=SEWA), teks('L1.12.MULAI_SEWA', T0, l=SEWA)
SEWA_MASA, SEWA_DISK = int(tetap('L1.12.MASA_SEWA', l=SEWA)), tetap('L1.12.DISKONTO', l=SEWA)
SEWA_BAYAR = v('L1.12.BAYAR_SEWA', SEWA_MULAI, l=SEWA)
assert v('L1.12.BAYAR_SEWA', '2027-01', l=SEWA) == 0 and v('L1.12.BAYAR_SEWA', '2027-03', l=SEWA) == SEWA_BAYAR
PREPAID_BAYAR = {t: x for t, x in _t('L1.12.PREPAID_BAYAR').items() if x}
MASA_MANFAAT, SISA_MASA_AWAL = int(tetap('L1.12.MASA_MANFAAT')), int(tetap('L1.12.SISA_MASA_AWAL'))
PROVISI_BEBAN, PROVISI_PAKAI = _t('L1.12.PROVISI_BEBAN'), _t('L1.12.PROVISI_PAKAI')
BUNGA = {f_: tetap('L1.12.BUNGA_PCT', f=f_) for f_ in FAS}
CAIR, ANGSURAN = _t('L1.12.CAIR', f=KI), _t('L1.12.ANGSURAN', f=KI)
PLAFON, KAS_MIN = tetap('L1.12.PLAFON', f=RK), tetap('L1.12.KAS_MIN')
TPPN, PMASUK, TPPH = map(tetap, ('L1.13.TARIF_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.TARIF_PPH'))
KOREKSI, PPH25, RUGI_FISKAL_AWAL = map(tetap, ('L1.13.KOREKSI', 'L1.13.PPH25', 'L1.13.RUGI_FISKAL_AWAL'))
BAYAR_PPH29, LAIN_LAIN = _t('L1.13.BAYAR_PPH29'), _t('L1.15.LAIN_LAIN')
PT_SALDO = [v('L1.13.PAJAK_TANGGUHAN_SALDO', t) for t in T]; PDPT_BUNGA = tetap('L1.15.PDPT_BUNGA')
DIVIDEN, SETOR_MODAL = _t('L1.13.DIVIDEN'), _t('L1.13.SETOR_MODAL')
BEBAN_JUAL_LAIN = {c: [v('L2.E8.BEBAN_JUAL_LAIN', t, c=c) for t in T] for c in C}
UM_KONTRAK = {c: [v('L2.E8.UM_KONTRAK_TERIMA', t, c=c) for t in T] for c in C}

# saldo awal 31 Des 2026
_sc = lambda id_: {c: s0(id_, c=c) for c in C}
_sk = lambda id_: {k: s0(id_, k=k) for k in K}
O = dict(kas=s0('L1.15.KAS'), piutang=_sc('L1.14.PIUTANG'), ckpn=_sc('L1.14.CKPN_SALDO'),
         stok={m: s0('L2.E8.STOK_UNIT', m=m) for m in M}, pers={m: s0('L2.E8.SALDO_BAHAN', m=m) for m in M},
         aset_kontrak=_sc('L2.E8.ASET_BELUM_TAGIH'), liab_kontrak=_sc('L2.E8.PDPT_MUKA'),
         um_dinas=s0('L2.E8.UM_DINAS'), pengembangan=s0('L2.E8.SALDO_PENGEMBANGAN'),
         um_pemasok=s0('L1.14.UM_PEMASOK'), pinjaman={f_: s0('L1.12.PINJAMAN', f=f_) for f_ in FAS},
         prepaid=s0('L1.12.PREPAID_SALDO'), akrual=s0('L1.12.AKRUAL'), utang_bahan=s0('L1.14.UTANG_BAHAN'),
         utang_lain=s0('L1.14.UTANG_LAIN'), gaji=_sk('L1.9.UTANG_GAJI'), bpjs=_sk('L1.9.UTANG_BPJS'),
         thr=_sk('L1.9.UTANG_THR'), bonus=_sk('L1.9.UTANG_BONUS'), imbalan=s0('L1.9.LIAB_IMBALAN'),
         provisi=s0('L1.12.PROVISI'), ppn=s0('L1.13.SALDO_PPN'), pph=s0('L1.13.UTANG_PPH'),
         pt=s0('L1.13.PAJAK_TANGGUHAN_SALDO'), modal=s0('L1.13.MODAL'), akum_oci=s0('L1.13.AKUM_OCI'),
         saldo_laba=s0('L1.13.SALDO_LABA'))
assert s0('L1.12.ROU', l=SEWA) == 0 and s0('L1.12.LIAB_SEWA', l=SEWA) == 0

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

# ------------------------------------------------------------------ K-20 jam orang per satuan lingkup (berubah per bulan: hari kerja)
HK = {t: DAYS[t] - LIBUR[t] for t in T}
JOP = {p: tetap('L3.OPS53.JAM_OPERASI_LOKASI', p=p) for p in P}
PROD = {(p, r): tetap('L3.OPS53.PRODUKTIVITAS_M2', p=p, r=r) for p in P for r in RR}
JORD = {(p, r): tetap('L3.OPS53.JAM_TEKNISI_ORDER', p=p, r=r) for p in P for r in RR}
JU = {t: {(p, r): (JOP[p] * HK[t] / PROD[(p, r)] if PROD[(p, r)] else F(0)) + JORD[(p, r)] for p in P for r in RR} for t in T}
JU_P = {t: {p: sum(JU[t][(p, r)] for r in RR) for p in P} for t in T}

# ------------------------------------------------------------------ K-10, K-11 tenaga dan alat
TN = {t: {} for t in T}; AL = {t: {} for t in T}
for t in T:
    for r in RR:
        orang = HC['LANGSUNG'] * tetap('L2.E8.PORSI_PERAN', r=r); harian = tetap('L2.E8.HC_HARIAN_R', r=r)
        shift = tetap('L2.E8.JAM_SHIFT', r=r); absen = tetap('L2.E8.HARI_ABSEN', r=r)
        hadir = HK[t] - absen; reg = (orang + harian) * shift * hadir; lembur = v('L3.OPS53.JAM_LEMBUR_LOKASI', t, r=r)
        TN[t][r] = dict(hk=HK[t], orang=orang, harian=harian, shift=shift, absen=absen, hadir=hadir, reg=reg, lembur=lembur,
                        kap=reg + lembur, jh=harian * shift * hadir)
    for s in S:
        AL[t][s] = tetap('L2.E8.UNIT_ALAT', s=s) * tetap('L2.E8.JAM_OPERASI_ALAT', s=s) * HK[t] * (1 - tetap('L2.E8.HENTI_ALAT_PCT', s=s))

# ------------------------------------------------------------------ K-12..K-16 volume, tarif, pendapatan
REV = {t: {} for t in T}; VP = {t: {} for t in T}
for t in T:
    for p, c in PC:
        minta = v('L3.OPS53.LUAS_DILAYANI', t, p=p, c=c) + v('L3.OPS53.ORDER_TAMBAHAN', t, p=p, c=c)
        tolak = v('L2.E8.TOLAK_UNIT', t, p=p, c=c); vols = minta - tolak
        vtt = v('L3.OPS53.ORDER_TAK_TAGIH', t, p=p, c=c)
        dasar = v('L3.OPS53.BIAYA_DASAR_UNIT', t, p=p, c=c); mk = v('L3.OPS53.MARKUP_KONTRAK', t, p=p, c=c)
        harga = dasar * (1 + mk); kot = vols * harga
        disk = kot * v('L2.E8.DISKON_PCT', t, p=p, c=c)
        jk = v('L3.OPS53.JAM_POS_KOSONG', t, p=p, c=c); pj = v('L3.OPS53.POTONGAN_PER_JAM', t, p=p, c=c)
        pct = jk * pj / (kot - disk) if kot - disk else F(0)
        sla = (kot - disk) * pct
        REV[t][(p, c)] = dict(minta=minta, tolak=tolak, vols=vols, vtt=vtt, dasar=dasar, mk=mk, harga=harga, kot=kot, disk=disk,
                              jk=jk, pj=pj, pct=pct, sla=sla, neto=kot - disk - sla,
                              tugas=v('L3.OPS53.ASET_DILAYANI', t, p=p, c=c) * v('L3.OPS53.TUGAS_PER_ASET', t, p=p))
    for p in P:
        tag = sum(REV[t][(p, c)]['vols'] for c in C); tt = sum(REV[t][(p, c)]['vtt'] for c in C)
        VP[t][p] = dict(tag=tag, tt=tt, kerja=tag + tt)
NETO_C = {t: {c: sum(REV[t][(p, c)]['neto'] for p in P) for c in C} for t in T}
VOL_C = {t: {c: sum(REV[t][(p, c)]['vols'] for p in P) for c in C} for t in T}

# ------------------------------------------------------------------ K-21, K-22 jam
JM = {t: {} for t in T}
for t in T:
    per_r = {}
    for r in RR:
        kj = {p: VP[t][p]['kerja'] * JU[t][(p, r)] for p in P}
        tag = sum(VP[t][p]['tag'] * JU[t][(p, r)] for p in P); tt = sum(VP[t][p]['tt'] * JU[t][(p, r)] for p in P)
        rv = sum(kj[p] * ULANG[p] for p in P); mt = sum(kj[p] * QCP[p] for p in P); tg = sum(kj[p] * TUNGGUP[p] for p in P)
        butuh = tag + tt + rv + mt + tg
        per_r[r] = dict(tag=tag, tt=tt, rv=rv, mt=mt, tg=tg, butuh=butuh, util=butuh / TN[t][r]['reg'])
    penentu = max(RR, key=lambda r: per_r[r]['util'])
    butuh_tot = sum(per_r[r]['butuh'] for r in RR); kap_tot = sum(TN[t][r]['kap'] for r in RR)
    jo = {p: VP[t][p]['kerja'] * JU_P[t][p] * (1 + ULANG[p] + QCP[p] + TUNGGUP[p]) for p in P}
    ja = {p: VP[t][p]['kerja'] * ALAT_P[p] * (1 + ULANG[p]) for p in P}
    JM[t] = dict(r=per_r, penentu=penentu, upen=per_r[penentu]['util'], butuh_tot=butuh_tot, kap_tot=kap_tot,
                 serap=min(F(1), butuh_tot / kap_tot), jo=jo, ja=ja, jo_tot=sum(jo.values()), ja_tot=sum(ja.values()),
                 uk_tot=sum(VP[t][p]['kerja'] for p in P), luas_tot=sum(LUAS.values()))

# ------------------------------------------------------------------ K-23..K-25 material
PK = {t: {(p, m): VP[t][p]['kerja'] * MAT[(p, m)] * (1 + ULANG[p]) * (1 + SELISIH[m]) for p in P for m in M} for t in T}
PAKAI_M = {t: {m: sum(PK[t][(p, m)] for p in P) for m in M} for t in T}
INV = {t: {} for t in T}
for m in M:
    su, sv = F(O['stok'][m]), F(O['pers'][m])
    for i, t in enumerate(T):
        harga = v('L2.E8.HARGA_LOKAL', t, m=m)                                   # skenario bahan kosong, tidak diindeks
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
        kj = VP[t][p]['kerja']
        du, dt_ = v('L2.E8.DINAS_UNIT', t, p=p), v('L2.E8.TARIF_DINAS', t, p=p); su_ = v('L3.OPS53.BIAYA_SUBKON_UNIT', t, p=p)
        tp = v('L2.E8.TAGIH_DINAS_PCT', t, p=p); dinas = kj * du * dt_ * I
        DL[t][p] = dict(du=du, dt=dt_, su=su_, tp=tp, dinas=dinas, tagih=(dinas * tp * VP[t][p]['tag'] / kj if kj else F(0)), sub=kj * su_ * I,
                        lain=v('L2.E8.BIAYA_LAIN', t, p=p), bahan=sum(BB[t][(p, m)] for m in M))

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
                        tagihan=tagihan, dppn=tagihan + um)                  # butir 6: dasar PPN keluaran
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
    am_awal = min(F(O['prepaid'], pembagi), pre_sisa)
    am_baru = F(0)
    for tb, v_ in PREPAID_BAYAR.items():
        if mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT:
            am_baru += F(v_, MASA_MANFAAT)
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
saldo = F(O['pengembangan'])
for i, t in enumerate(T):
    pk = PORSI_KAPITAL[i]
    dasar_k = SD[t]['TIDAK_LANGSUNG']['tot'] + SD[t]['STAF_PABRIK']['tot']
    kap = dasar_k * BERSAMA_E * pk
    DV[t] = dict(pk=pk, dasar=dasar_k, kap=kap)
for i, t in enumerate(T):
    cic = [(tb, DV[tb]['kap'] / MASA_AMORT) for tb in T if mi(tb) <= mi(t) < mi(tb) + MASA_AMORT]
    am_awal = min(O['pengembangan'] / SISA_MASA_PGB, max(F(0), O['pengembangan'] - i * O['pengembangan'] / SISA_MASA_PGB)) if SISA_MASA_PGB else F(0)
    amort = sum(x for _, x in cic) + am_awal
    s0 = saldo
    saldo = saldo + DV[t]['kap'] - amort
    DV[t].update(cic=cic, amort=amort, s0=s0, saldo=saldo)

# ------------------------------------------------------------------ pool, faktor serap, alokasi, upah, beban pokok (K-29..K-37)
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; j = JM[t]; pk = DV[t]['pk']
    pool = {G1: SD[t]['TIDAK_LANGSUNG']['tot'] * BERSAMA_E * (1 - pk), G2: SD[t]['STAF_PABRIK']['tot'] * BERSAMA_E * (1 - pk),
            G3: peny_tuj(t, 'PABRIK') * BERSAMA_E}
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
    sdm_l = SD[t]['LANGSUNG']['tot'] * BERSAMA_E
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

# ------------------------------------------------------------------ K-38 pembagian ke lokasi (rincian)
LK = {t: {} for t in T}
for t in T:
    for c in C:
        por = {p: (REV[t][(p, c)]['vols'] / VP[t][p]['tag'] if VP[t][p]['tag'] else F(0)) for p in P}
        jam_l = sum(JM[t]['jo'][p] * por[p] for p in P); bia_l = sum(CO[t][p]['hpp'] * por[p] for p in P)
        LK[t][c] = dict(por=por, jam=jam_l, biaya=bia_l, margin=NETO_C[t][c] - bia_l)

# ------------------------------------------------------------------ laporan
R = {}
st = dict(kas=F(O['kas']), piut={c: F(O['piutang'][c]) for c in C}, ckpn={c: F(O['ckpn'][c]) for c in C},
          akr=F(O['akrual']), ub=F(O['utang_bahan']), ul=F(O['utang_lain']), imb=F(O['imbalan']), ppn=F(O['ppn']),
          pph=F(O['pph']), ki=F(O['pinjaman']['kredit investasi']), rk=F(O['pinjaman']['rekening koran']),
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
assert O['saldo_laba'] == OPEN['aset'] - OPEN['liab'] - O['modal'] - O['akum_oci']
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
    bunga_ki = st['ki'] * BUNGA['kredit investasi'] / 12
    bunga_rk = st['rk'] * BUNGA['rekening koran'] / 12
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
        out.append((t, 'mutasi saldo PPN', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'mutasi utang PPh', x['pph_awal'] + x['pph'] - PPH25 - x['pph29'] - x['pph_akhir']))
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
        out.append((t, 'K-38: biaya semua lokasi - beban pokok semua lingkup', sum(LK[t][c]['biaya'] for c in C) - x['hpp_lini']))
        out.append((t, 'K-38: jam semua lokasi - jam orang semua lingkup', sum(LK[t][c]['jam'] for c in C) - j['jo_tot']))
        # pembagi wajib tidak nol
        for r in RR: assert TN[t][r]['reg'] > 0 and TN[t][r]['hadir'] > 0
        assert j['kap_tot'] > 0 and j['jo_tot'] > 0 and j['ja_tot'] > 0 and j['uk_tot'] > 0 and j['luas_tot'] > 0
        for p in P: assert VP[t][p]['tag'] > 0, (t, p)
        for s in S: assert AL[t][s] > 0
    return out

# semua isian dan saldo awal harus terpakai
_belum = {k_[0] for k_ in ISI} - TERPAKAI; assert not _belum, _belum
assert not set(SAW) - SAW_PAKAI, set(SAW) - SAW_PAKAI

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
            print('  ', p[:20], VP[t][p], 'jo', round(float(j['jo'][p]), 1), 'ja', round(float(j['ja'][p]), 1), 'hpp', rnd(CO[t][p]['hpp']))
        for s in S: print('   alat', s, round(float(AL[t][s]), 1))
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
