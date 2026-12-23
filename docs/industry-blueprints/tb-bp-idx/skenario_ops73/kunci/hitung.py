# Hitung tangan KUNCI OPS-73 (penyusun kunci), langsung dari KEBIJAKAN.md OPS-73 dan masukan/ yang sudah ditetapkan.
# Tidak membaca registry, mesin, paket, tertutup, atau tulis_masukan.py. Presisi penuh (Fraction); pembulatan hanya saat menulis.
# Lapis umum disesuaikan dari skenario_ops67/hitung.py dengan membaca ulang setiap K-nn OPS-73 (terutama yang bertanda dagger).
# Bagian B-E (E12 satu kanal AGEN/MERCHANT, E10 tiga paket) dan aliran antar-engine (K-240..K-243) ditulis baru.
import csv
from fractions import Fraction as F

OUT = '/home/claude/backtest/OPS-73'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']

def rd(path): return list(csv.DictReader(open(path, encoding='utf-8')))

# ------------------------------------------------------------------ baca masukan (apa adanya)
PER = {r['periode']: r for r in rd(MAS + '/periode.csv')}
DAYS = {t: int(PER[t]['hari_kalender']) for t in T}
for t in T: assert PER[t]['status'] == 'BP'
ANG = rd(MAS + '/anggota.csv')
def members(dim, lingkup): return [r['anggota'] for r in ANG if r['dimensi'] == dim and r['lingkup'] == lingkup]
ATTR = {(r['dimensi'], r['anggota']): dict(kv.split('=', 1) for kv in r['atribut'].split(';') if kv) for r in ANG}

IS = {}
for r in rd(MAS + '/isian.csv'):
    key = (r['id'], frozenset(kv.split('=', 1)[0] + '=' + kv.split('=', 1)[1] for kv in r['indeks'].split('|')) if r['indeks'] else frozenset())
    IS.setdefault(key, {})[r['periode']] = r['nilai']
def raw(id_, per_='*', **kw):
    key = (id_, frozenset(f'{k}={v}' for k, v in kw.items()))
    d = IS.get(key)
    if d is None: return None
    if per_ in d: return d[per_]
    return d.get('*')
def V(id_, per_='*', **kw):
    x = raw(id_, per_, **kw)
    return F(0) if x is None or x == '' else F(x)
def TX(id_, per_='*', **kw): return raw(id_, per_, **kw)
def used_ids(): return {k[0] for k in IS}

SA = {}
for r in rd(MAS + '/saldo_awal.csv'):
    SA[(r['id'], r['indeks'])] = F(r['nilai'])
def S0(id_, idx=''): return SA.get((id_, idx), F(0))
TB0 = {r['akun']: F(r['nilai']) for r in rd(MAS + '/tb_awal.csv')}

# ------------------------------------------------------------------ anggota
C_L1 = members('c', 'L1')
C12 = members('c', 'E12')
C10 = members('c', 'E10')
KTP, LK, IK = C_L1                         # komisi transaksi platform, langganan konsumen, iklan tayang
O10 = members('o', 'E10')
OB, OT, OG = O10                            # bulanan, tahunan prabayar, pengguna gratis
JJ = members('t', 'E10')
SEG = members('w', 'E10')
Y10 = members('y', 'E10')
H10 = members('h', 'E10')
G12 = members('g', 'E12')
G10 = members('g', 'E10')
K = members('k', 'L1')
A = members('a', 'L1')
SEWA = members('l', 'L1')[0]
FAS = members('f', 'L1')
FKI = [f for f in FAS if ATTR[('f', f)]['L1.12.JENIS'] == 'BERJANGKA'][0]
FRK = [f for f in FAS if ATTR[('f', f)]['L1.12.JENIS'] == 'REVOLVER'][0]
DEPT = members('d', 'L1')
PAIRS = [(o, c) for o in O10 for c in C10]          # semua pasangan paket x kanal E10 (yang tidak sesuai bernilai nol)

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

# ------------------------------------------------------------------ kalender dan indeks (K-05, K-07, K-08)
HK = {t: DAYS[t] - V('L1.1.HARI_LIBUR', t) for t in T}
IINF, IUPAH = {}, {}
a_, b_ = F(1), F(1)
for t in T:
    a_ *= 1 + V('L1.1.INFLASI', t); b_ *= 1 + V('L1.1.NAIK_UPAH', t); IINF[t] = a_; IUPAH[t] = b_
SK = {s: {t: V('L1.17.' + s, t) for t in T} for s in ('SKEN_VOL', 'SKEN_HARGA', 'SKEN_BAHAN', 'SKEN_ENERGI', 'SKEN_UPAH')}
for s in SK: assert all(v == 0 for v in SK[s].values())     # skenario dasar
TPPN, PMASUK = V('L1.13.TARIF_PPN'), V('L1.13.PORSI_PPN_MASUKAN')
PB12, PB10 = V('L3.OPS73.PORSI_BERSAMA_E12'), V('L3.OPS73.PORSI_BERSAMA_E10')

# ------------------------------------------------------------------ SDM (K-50..K-58, K-52)
HC_H = V('L2.E12.HC_HARIAN'); JK = V('L2.E12.JAM_KERJA_ORANG'); TJH = V('L1.9.TARIF_JAM_HARIAN')
BULAN_THR, BULAN_BON = int(V('L1.9.BULAN_THR')), int(V('L1.9.BULAN_BONUS'))
HBG, HBB, HAKR = V('L1.9.HARI_BAYAR_GAJI'), V('L1.9.HARI_BAYAR_BPJS'), V('L1.12.HARI_AKRUAL')
def batas(id_):
    x = raw(id_); return None if x is None or x == '' else F(x)
BKES, BJHT, BJKK, BJKM, BJP = (batas('L1.9.BATAS_' + p) for p in ('KES', 'JHT', 'JKK', 'JKM', 'JP'))
def capd(d, b): return d if b is None else min(d, b)
SD = {t: {} for t in T}
thr_b = {k: S0('L1.9.UTANG_THR', f'k={k}') for k in K}; bon_b = {k: S0('L1.9.UTANG_BONUS', f'k={k}') for k in K}
for t in T:
    nmon = int(t[-2:]); hk = HK[t]
    for k in K:
        hc = V('L1.9.HC_DASAR', t, k=k) + V('L1.9.HC_KHUSUS', t, k=k)
        dasar = (V('L1.9.GAJI_POKOK', t, k=k) + V('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SK['SKEN_UPAH'][t])
        gaji = hc * dasar * (1 + V('L1.9.LEMBUR_PCT', t, k=k))
        harian = HC_H * JK * hk * TJH * IUPAH[t] * (1 + SK['SKEN_UPAH'][t]) if k == 'LANGSUNG' else F(0)
        thr = hc * dasar * V('L1.9.FAKTOR_THR', t, k=k) / 12
        bon = hc * dasar * V('L1.9.FAKTOR_BONUS', t, k=k) / 12
        kes = hc * capd(dasar, BKES) * V('L1.9.TARIF_KES'); jht = hc * capd(dasar, BJHT) * V('L1.9.TARIF_JHT')
        jkk = hc * capd(dasar, BJKK) * V('L1.9.TARIF_JKK'); jkm = hc * capd(dasar, BJKM) * V('L1.9.TARIF_JKM')
        jp = hc * capd(dasar, BJP) * V('L1.9.TARIF_JP')
        bpjs = kes + jht + jkk + jkm + jp
        thr_aw = thr_b[k]; thr_bayar = thr_aw + thr if nmon == BULAN_THR else F(0); thr_b[k] = thr_aw + thr - thr_bayar
        bon_aw = bon_b[k]; bon_bayar = bon_aw + bon if nmon == BULAN_BON else F(0); bon_b[k] = bon_aw + bon - bon_bayar
        tot = gaji + harian + thr + bon + bpjs
        SD[t][k] = dict(hc=hc, dasar=dasar, gaji=gaji, harian=harian, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm,
                        jp=jp, bpjs=bpjs, tot=tot, ug=(gaji + harian) * HBG / DAYS[t], ub=bpjs * HBB / DAYS[t],
                        thr_aw=thr_aw, thr_bayar=thr_bayar, thr_ak=thr_b[k], bon_aw=bon_aw, bon_bayar=bon_bayar, bon_ak=bon_b[k])

# ------------------------------------------------------------------ aset tetap register, sewa, prepaid (K-60..K-65)
AS = {}
for a in A:
    tgl = TX('L1.11.TGL', a=a)
    AS[a] = dict(tuj=TX('L1.11.TUJUAN', a=a) or ATTR[('a', a)]['L1.11.TUJUAN'], umur=V('L1.11.UMUR', a=a),
                 sisa=V('L1.11.NILAI_SISA', a=a), tgl=tgl, h0=S0('L1.11.HARGA', f'a={a}'), ak0=S0('L1.11.AKUM', f'a={a}'),
                 adp0=S0('L1.11.ADP', f'a={a}'), siap=TX('L1.11.BULAN_SIAP', a=a), lepas=TX('L1.11.BULAN_LEPAS', a=a))
    assert AS[a]['tuj'] == ATTR[('a', a)]['L1.11.TUJUAN']
    assert AS[a]['h0'] == V('L1.11.HARGA_AWAL', a=a) and AS[a]['ak0'] == V('L1.11.AKUM_AWAL', a=a)
FA = {t: {} for t in T}
for a in A:
    s = AS[a]; harga, akum, adp = s['h0'], s['ak0'], s['adp0']
    for t in T:
        d = dict(h_awal=harga, ak_awal=akum, adp_awal=adp, capex=V('L1.11.CAPEX', t, a=a), peny=F(0), lepas_h=F(0),
                 lepas_ak=F(0), hasil=V('L1.11.HASIL_JUAL', t, a=a), laba=F(0), pindah=F(0))
        adp += d['capex']
        if s['siap'] == t:
            d['pindah'] = adp; harga += adp; adp = F(0)
        if s['lepas'] == t:                                            # K-63: tidak disusutkan bulan lepas
            d['lepas_h'], d['lepas_ak'] = harga, akum
            d['laba'] = d['hasil'] - (harga - akum)
            harga, akum = F(0), F(0)
        else:
            start = s['tgl'] if s['tgl'] else s['siap']
            if harga > 0 and start and mi(t) >= mi(start) and mi(t) < mi(start) + int(s['umur']):
                d['peny'] = (harga - s['sisa']) / s['umur']; akum += d['peny']
        d.update(h=harga, ak=akum, adp=adp, tuj=s['tuj'])
        FA[t][a] = d
SEWA_TUJ = TX('L1.12.TUJUAN_SEWA', l=SEWA); assert SEWA_TUJ == ATTR[('l', SEWA)]['L1.12.TUJUAN_SEWA']
SEWA_MULAI, SEWA_MASA, SEWA_DISK = TX('L1.12.MULAI_SEWA', l=SEWA), int(V('L1.12.MASA_SEWA', l=SEWA)), V('L1.12.DISKONTO', l=SEWA)
SEWA_BAYAR = {t: V('L1.12.BAYAR_SEWA', t, l=SEWA) for t in T}
rs = SEWA_DISK / 12
PMT = SEWA_BAYAR[SEWA_MULAI]
PV = PMT * (1 - (1 + rs) ** (-SEWA_MASA)) / rs * (1 + rs)                # anuitas di muka
LS = {}
liab, rou = S0('L1.12.LIAB_SEWA', f'l={SEWA}'), S0('L1.12.ROU', f'l={SEWA}')
for t in T:
    d = dict(liab_awal=liab, rou_awal=rou, tambah=F(0), bunga=F(0), bayar=F(0), peny=F(0))
    if mi(t) >= mi(SEWA_MULAI) and mi(t) < mi(SEWA_MULAI) + SEWA_MASA:
        if t == SEWA_MULAI:
            d['tambah'] = PV; liab += PV; rou += PV
        else:
            d['bunga'] = liab * rs; liab += d['bunga']
        d['bayar'] = SEWA_BAYAR[t]; liab -= d['bayar']
        d['peny'] = PV / SEWA_MASA; rou -= d['peny']
    d.update(liab=liab, rou=rou, pokok=d['bayar'] - d['bunga'])
    LS[t] = d
MASA_MANFAAT = int(V('L1.12.MASA_MANFAAT')); SISA_MASA_AWAL = int(V('L1.12.SISA_MASA_AWAL'))
PRE0 = S0('L1.12.PREPAID_SALDO')
PP = {}
pre = PRE0; pre_sisa = PRE0
for t in T:
    pembagi = SISA_MASA_AWAL if SISA_MASA_AWAL else MASA_MANFAAT               # K-65
    am_awal = min(PRE0 / pembagi, pre_sisa)
    am_baru = F(0)
    for tb in T:
        vb = V('L1.12.PREPAID_BAYAR', tb)
        if vb and mi(t) >= mi(tb) and mi(t) < mi(tb) + MASA_MANFAAT: am_baru += vb / MASA_MANFAAT
    bayar = V('L1.12.PREPAID_BAYAR', t)
    PP[t] = dict(awal=pre, bayar=bayar, am_awal=am_awal, am_baru=am_baru, amort=am_awal + am_baru, akhir=pre + bayar - am_awal - am_baru)
    pre_sisa -= am_awal; pre = PP[t]['akhir']
def peny_tuj(t, tuj):
    return sum(FA[t][a]['peny'] for a in A if AS[a]['tuj'] == tuj) + (LS[t]['peny'] if SEWA_TUJ == tuj else 0)

# ------------------------------------------------------------------ E12 per kanal (B.1, C.1, D.1)
def peran(c): return TX('L3.OPS73.PERAN_E12', c=c)
def plg(c): return TX('L3.OPS73.PELANGGAN_KONTRAK_E12', c=c)
for c in C12: assert peran(c) in ('AGEN', 'PRINSIPAL') and plg(c) in ('PENGGUNA', 'MERCHANT')
EN = {t: {} for t in T}
s12 = {k_: {c: S0(id_, f'c={c}') for c in C12} for k_, id_ in
       (('poin', 'L2.E12.LIAB_POIN'), ('piut_ref', 'L2.E12.PIUT_REFUND'), ('titip', 'L2.E12.DANA_TITIPAN'),
        ('up', 'L2.E12.UTANG_PEMASOK'), ('jamaah', 'L2.E12.DANA_JAMAAH'), ('kasdib', 'L2.E12.KAS_DIBATASI_E'),
        ('pung', 'L2.E12.UTANG_PUNGUTAN'), ('stok', 'L2.E12.STOK_UNIT'), ('blok', 'L2.E12.SALDO_BLOK'), ('dep', 'L2.E12.DEPOSIT'),
        ('dompet', 'L2.E12.LIAB_DOMPET'), ('um', 'L2.E12.UM_PELANGGAN'), ('ub', 'L2.E12.UTANG_BIAYA'), ('kasbon', 'L2.E12.UM_PEMANDU'))}
def unit12(c, i): return V('L3.OPS73.VOL_JUAL_E12', T[i], c=c) * (1 + SK['SKEN_VOL'][T[i]])
def harga12(c, i): return V('L3.OPS73.HARGA_E12', T[i], c=c) * (1 + SK['SKEN_HARGA'][T[i]])
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    for c in C12:
        e = {}; ag = peran(c) == 'AGEN'
        e['unit'] = u = unit12(c, i); e['harga'] = harga12(c, i); e['ntb'] = n = u * e['harga']                 # K-11
        e['ntb_a'] = na = n if ag else F(0); e['ntb_p'] = npr = n if not ag else F(0)
        e['unit_a'] = u if ag else F(0); e['unit_p'] = u if not ag else F(0)
        take = V('L3.OPS73.TAKE_RATE_E12', t, c=c)
        e['komisi'] = na * take; e['ins'] = na * V('L2.E12.INSENTIF_PCT', t, c=c); e['lay'] = e['unit_a'] * V('L2.E12.LAYANAN_UNIT', t, c=c)
        bt = V('L3.OPS73.REFUND_PCT_E12', t, c=c)                                                            # K-14
        e['refund'] = n * bt; e['ref_a'] = e['refund'] if ag else F(0); e['ref_p'] = e['refund'] if not ag else F(0)
        e['kbatal'] = e['ref_a'] * take * V('L3.OPS73.PORSI_KOMISI_BALIK_E12', t, c=c)
        e['kneto'] = e['komisi'] + e['ins'] - e['kbatal']
        e['paket'] = npr                                                                                   # K-13
        e['poin0'] = s12['poin'][c]                                                                        # K-15
        e['terbit'] = n * V('L2.E12.POIN_PCT', t, c=c); e['tebus'] = e['poin0'] * V('L2.E12.TEBUS_POIN_PCT', t, c=c)
        e['hangus_poin'] = e['poin0'] * V('L2.E12.HANGUS_POIN_PCT', t, c=c)
        e['poin'] = e['poin0'] + e['terbit'] - e['tebus'] - e['hangus_poin']
        e['promo'] = n * V('L3.OPS73.PROMO_PCT_E12', t, c=c); e['mitra'] = n * V('L3.OPS73.INSENTIF_MITRA_PCT_E12', t, c=c)   # K-15a
        e['imb_user'] = e['promo'] + e['terbit']
        e['imb_k'] = e['imb_user'] if plg(c) == 'PENGGUNA' else e['mitra']
        e['pend_seb'] = e['komisi'] + e['ins'] + e['lay'] + e['paket'] + e['hangus_poin'] - e['kbatal'] - e['ref_p']
        e['pengurang'] = min(e['imb_k'], max(F(0), e['pend_seb']))
        e['beban_promo'] = e['imb_user'] + e['mitra'] - e['pengurang']
        e['neto'] = e['pend_seb'] - e['pengurang']                                                        # K-16
        pk = V('L2.E12.PORSI_KREDIT', t, c=c)                                                              # K-20
        e['ditagih'] = n - e['refund'] + e['lay']; e['tagih'] = e['ditagih'] * pk; e['terima'] = (n + e['lay']) * (1 - pk)
        e['pr0'] = s12['piut_ref'][c]                                                                      # K-21
        e['bayar_ref'] = e['ref_a'] * (1 - pk) if ag else F(0)
        e['piut_ref'] = e['bayar_ref'] * V('L2.E12.HARI_REFUND', t, c=c) / D if ag else F(0)
        e['konf'] = e['pr0'] + e['bayar_ref'] - e['piut_ref']
        e['ti0'] = s12['titip'][c]                                                                         # K-22
        e['diterima'] = na * (1 - pk); e['dipotong'] = e['kneto'] * (1 - pk) if ag else F(0)
        e['target_t'] = (e['diterima'] - e['dipotong']) * V('L3.OPS73.HARI_TITIP_E12', t, c=c) / D if ag else F(0)
        e['setor_t_raw'] = e['ti0'] + e['diterima'] - e['konf'] - e['dipotong'] - e['target_t']
        e['setor_t'] = max(F(0), e['setor_t_raw']) if ag else F(0)
        e['titip'] = e['ti0'] + e['diterima'] - e['setor_t'] - e['konf'] - e['dipotong']
        e['up0'] = s12['up'][c]                                                                            # K-23
        hup = V('L3.OPS73.HARI_UTANG_PEMASOK_E12', t, c=c)
        e['baru'] = (na - e['ref_a'] - e['kneto']) * pk if ag else F(0)
        e['setor_p_raw'] = e['up0'] + e['baru'] - e['baru'] * hup / D
        e['setor_p'] = max(F(0), e['setor_p_raw']) if ag else F(0)
        e['up'] = e['up0'] + e['baru'] - e['setor_p']
        e['j0'] = s12['jamaah'][c]                                                                         # K-25
        e['setor_j'] = V('L2.E12.SETORAN_JAMAAH', t, c=c)
        e['pakai_j'] = min(e['j0'] + e['setor_j'], npr * V('L2.E12.PORSI_JAMAAH', t, c=c))
        e['jamaah'] = e['j0'] + e['setor_j'] - e['pakai_j']
        e['kd0'] = s12['kasdib'][c]                                                                        # K-24
        e['kd_mut'] = e['diterima'] - e['setor_t'] - e['dipotong'] - e['bayar_ref'] + e['setor_j'] - e['pakai_j']
        e['kasdib'] = e['kd0'] + V('L3.OPS73.PORSI_PENAMPUNG_E12', t, c=c) * e['kd_mut']
        nn = nxt_i(i)                                                                                      # K-26
        ntb_p_next = (unit12(c, nn) * harga12(c, nn)) if not ag else F(0)
        e['um'] = ntb_p_next * V('L2.E12.HARI_MUKA', t, c=c) / D
        e['dompet'] = n * V('L3.OPS73.DOMPET_PCT_E12', t, c=c) * V('L3.OPS73.HARI_DOMPET_E12', t, c=c) / D     # K-27
        e['pg0'] = s12['pung'][c]                                                                          # K-27a
        e['pung_in'] = n * V('L3.OPS73.PUNGUTAN_PCT_E12', t, c=c)
        e['setor_pg_raw'] = e['pg0'] + e['pung_in'] - e['pung_in'] * V('L3.OPS73.HARI_SETOR_PUNGUTAN_E12', t, c=c) / D
        e['setor_pg'] = max(F(0), e['setor_pg_raw'])
        e['pung'] = e['pg0'] + e['pung_in'] - e['setor_pg']
        # K-28, K-28a, K-28b, K-29, K-29b, K-29c (tidak hidup: tidak ada kanal PRINSIPAL, stok dan isian nol)
        e['st0'] = s12['stok'][c]; e['bl0'] = s12['blok'][c]
        e['dipakai'] = e['unit_p'] * (1 - bt)
        e['hangus_u'] = e['st0'] * V('L2.E12.HANGUS_PCT', t, c=c)
        dip_next = (unit12(c, nn) * (1 - V('L3.OPS73.REFUND_PCT_E12', T[nn], c=c))) if not ag else F(0)
        e['target_b'] = dip_next * V('L2.E12.HARI_STOK_BLOK', t, c=c) / D
        e['beli'] = max(F(0), e['dipakai'] + e['hangus_u'] + e['target_b'] - e['st0'])
        e['stok'] = e['st0'] + e['beli'] - e['dipakai'] - e['hangus_u']
        e['nbeli'] = e['beli'] * V('L2.E12.HARGA_BELI', t, c=c) * (1 + SK['SKEN_BAHAN'][t])
        den = e['st0'] + e['beli']
        e['avg'] = (e['bl0'] + e['nbeli']) / den if den else F(0)                                          # dijaga (bagian P)
        e['hpp_blok'] = e['dipakai'] * e['avg']; e['rugi_hangus'] = e['hangus_u'] * e['avg']
        e['blok'] = e['bl0'] + e['nbeli'] - e['hpp_blok'] - e['rugi_hangus']
        e['dp0'] = s12['dep'][c]; e['dep_bayar'] = V('L2.E12.DEPOSIT_BAYAR', t, c=c)
        e['dep_pakai'] = min(e['dp0'] + e['dep_bayar'], e['nbeli'] * V('L2.E12.PORSI_DEPOSIT', t, c=c))
        e['dep'] = e['dp0'] + e['dep_bayar'] - e['dep_pakai']
        e['tur'] = sum(V('L2.E12.BIAYA_UNIT', t, c=c, m=m) for m in members('m', 'E12')) * e['dipakai'] * I * (1 + SK['SKEN_BAHAN'][t])
        e['p3'] = u * V('L2.E12.PIHAK3_UNIT', t, c=c) * I
        e['kasbon'] = e['tur'] * V('L2.E12.HARI_KASBON', t, c=c) / D
        e['dasar_ub'] = e['nbeli'] - e['dep_pakai'] + e['tur'] + e['p3']
        e['ub'] = e['dasar_ub'] * (1 + TPPN * PMASUK) * V('L2.E12.HARI_UTANG_BIAYA', t, c=c) / D
        e['dasar_ppn_e'] = e['nbeli'] + e['tur'] + e['p3']
        # K-29a
        e['kartu'] = e['terima'] * V('L3.OPS73.KARTU_PCT_E12', t, c=c); e['komp'] = n * V('L2.E12.KOMP_PCT', t, c=c)
        e['selisih'] = na * V('L2.E12.SELISIH_PCT', t, c=c); e['fraud'] = n * V('L3.OPS73.FRAUD_PCT_E12', t, c=c)
        # K-30
        e['jam'] = u * V('L3.OPS73.JAM_LAYANAN_UNIT_E12', t, c=c); e['jam_sis'] = u * V('L2.E12.JAM_SISTEM_UNIT', t, c=c)
        e['luas'] = V('L2.E12.LUAS_KANAL', t, c=c)
        # K-242, K-80, K-90
        e['pint'] = V('L2.E12.PORSI_INTERNAL', t, c=c)
        e['internal'] = e['neto'] * e['pint']
        e['dasar_ppn_k'] = ((e['kneto'] + e['lay']) if ag else e['ditagih']) * (1 - e['pint'])
        # K-20/K-90 (revisi 10): PPN di dalam tagihan kredit = dasar PPN keluaran (sudah sesudah eliminasi) x porsi kredit x porsi kena PPN x tarif
        e['ppn_kredit'] = e['dasar_ppn_k'] * pk * V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN
        e['tagih_elim'] = e['tagih'] * (1 - e['pint'])
        e['piut_bruto'] = e['tagih_elim'] + e['ppn_kredit']
        e['jual_khusus'] = V('L2.E12.BEBAN_JUAL_LAIN', t, c=c)                                             # K-18
        EN[t][c] = e
        for k_ in s12: s12[k_][c] = e[k_]

# ------------------------------------------------------------------ pool dan beban pokok E12 (K-30..K-37)
POOL12_DASAR_ID = {G12[3]: 'L2.E12.POOL_SISTEM_DASAR', G12[4]: 'L2.E12.POOL_PUSAT_LAYANAN_DASAR', G12[5]: 'L2.E12.POOL_GATEWAY_DASAR',
                   G12[6]: 'L2.E12.POOL_PLATFORM_DASAR', G12[7]: 'L2.E12.POOL_JAMINAN_DASAR', G12[8]: 'L2.E12.POOL_RUANG_DASAR'}
POOL12_BASIS = ['jam', 'jam', 'luas', 'unit', 'jam', 'unit', 'sistem', 'unit', 'luas']
CO = {t: {} for t in T}
for i, t in enumerate(T):
    I = IINF[t]; hk = HK[t]; en = EN[t]
    bas = {'jam': {c: en[c]['jam'] for c in C12}, 'unit': {c: en[c]['unit'] for c in C12},
           'sistem': {c: en[c]['jam_sis'] for c in C12}, 'luas': {c: en[c]['luas'] for c in C12}}
    btot = {k_: sum(v.values()) for k_, v in bas.items()}
    orang = SD[t]['LANGSUNG']['hc'] * PB12 + HC_H
    tersedia = orang * JK * hk
    util = btot['jam'] / tersedia if tersedia else F(0)
    staf = btot['jam'] / (JK * hk)
    pool = {G12[0]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB12, G12[1]: SD[t]['STAF_PABRIK']['tot'] * PB12,
            G12[2]: peny_tuj(t, 'PABRIK') * PB12}
    for g, id_ in POOL12_DASAR_ID.items(): pool[g] = V(id_, t) * I
    gerak = {G12[3]: V('L2.E12.POOL_SISTEM_TARIF', t) * btot['unit'] * I, G12[4]: V('L2.E12.POOL_PUSAT_LAYANAN_TARIF', t) * btot['jam'] * I}
    gerak_c = {c: (gerak[G12[3]] * bas['unit'][c] / btot['unit'] if btot['unit'] else 0)
                  + (gerak[G12[4]] * bas['jam'][c] / btot['jam'] if btot['jam'] else 0) for c in C12}
    kapn = V('L2.E12.KAP_NORMAL')
    fs = min(F(1), util / kapn)
    var = {g: pool[g] * V('L2.E12.POOL_VAR_PCT', t, g=g) for g in G12}
    tet = {g: pool[g] - var[g] for g in G12}
    serap = {g: tet[g] * fs for g in G12}
    idle = sum(tet[g] - serap[g] for g in G12)
    alok = {c: {} for c in C12}
    for j, g in enumerate(G12):
        bk = POOL12_BASIS[j]
        if btot[bk] == 0:
            idle += var[g] + serap[g]
            for c in C12: alok[c][g] = F(0)
        else:
            for c in C12: alok[c][g] = (var[g] + serap[g]) * bas[bk][c] / btot[bk]
    Lg = SD[t]['LANGSUNG']['tot'] * PB12
    for c in C12:
        e = en[c]
        upah = Lg * bas['jam'][c] / btot['jam']                                                            # K-31
        ovh_alok = sum(alok[c].values()); ovh = ovh_alok + gerak_c[c]
        bl = (e['hpp_blok'] + e['rugi_hangus'] + e['tur'] + e['p3'] + e['kartu'] + e['komp'] + e['selisih'] + e['fraud'] + upah + ovh)
        CO[t][c] = dict(upah=upah, alok=alok[c], ovh_alok=ovh_alok, ovh_gerak=gerak_c[c], ovh=ovh, bl=bl)
    hpp12 = sum(CO[t][c]['bl'] for c in C12) + idle
    CO[t]['_'] = dict(pool=pool, gerak=gerak, gerak_tot=sum(gerak.values()), var=var, tet=tet, serap=serap, idle=idle,
                      btot=btot, orang=orang, tersedia=tersedia, util=util, fs=fs, staf=staf, kapn=kapn, Lg=Lg, hpp=hpp12,
                      tunai=sum(pool[g] for g in G12[3:]) + sum(gerak.values()))

# ------------------------------------------------------------------ E10 per paket dan kanal (B.2, C.2)
def pv(id_, t, o, c): return V(id_, t, o=o, c=c)
E10 = {t: {} for t in T}
s10 = {k_: {(o, c): S0(id_, f'o={o}|c={c}') for (o, c) in PAIRS} for k_, id_ in
       (('pel', 'L2.E10.PEL_AKHIR'), ('muka', 'L2.E10.SALDO_MUKA'), ('btag', 'L2.E10.ASET_BELUM_TAGIH'), ('akom', 'L2.E10.ASET_KOMISI'),
        ('lis', 'L2.E10.LIS_TERPASANG'), ('bundel', 'L2.E10.ASET_BUNDEL'), ('aktv', 'L2.E10.SALDO_AKTIVASI'))}
for i, t in enumerate(T):
    D = DAYS[t]
    for (o, c) in PAIRS:
        e = {}
        e['pel0'] = s10['pel'][(o, c)]
        e['baru'] = pv('L3.OPS73.PEL_BARU_E10', t, o, c) * (1 + SK['SKEN_VOL'][t])                        # K-211
        e['churn'] = V('L3.OPS73.CHURN_PCT_E10', t, o=o)
        e['henti'] = e['pel0'] * e['churn']
        e['pel'] = e['pel0'] + e['baru'] - e['henti']
        e['porsi_baru'] = V('L3.OPS73.PORSI_AKTIF_BARU_E10', t, o=o)
        e['tagih_pel'] = e['pel0'] - e['henti'] + e['baru'] * e['porsi_baru']
        e['arpu'] = pv('L3.OPS73.ARPU_E10', t, o, c) * (1 + SK['SKEN_HARGA'][t])                          # K-212
        e['tetap'] = e['tagih_pel'] * e['arpu']
        e['vol'] = pv('L3.OPS73.VOL_PEL_E10', t, o, c)                                                    # K-213
        jj = {}
        for tt in JJ:
            bb = V('L3.OPS73.BATAS_BAWAH_E10', t, o=o, t=tt)
            ba_raw = raw('L3.OPS73.BATAS_ATAS_E10', t, o=o, t=tt)
            top = e['vol'] if (ba_raw is None or ba_raw == '') else min(e['vol'], F(ba_raw))
            sat = max(F(0), top - bb)
            jj[tt] = dict(sat=sat, tarif=V('L3.OPS73.TARIF_JENJANG_E10', t, o=o, t=tt))
        e['jj'] = jj
        e['tagih_unit'] = sum(x['sat'] * x['tarif'] for x in jj.values()) * (1 + SK['SKEN_HARGA'][t])
        e['pakai'] = e['tagih_pel'] * e['tagih_unit']
        e['vol_tagih'] = e['tagih_pel'] * e['vol']
        e['diskon_pct'] = pv('L3.OPS73.DISKON_PCT_E10', t, o, c)                                          # K-214
        e['diskon'] = (e['tetap'] + e['pakai']) * e['diskon_pct']
        e['menit_lebih'] = max(F(0), V('L3.OPS73.MENIT_HENTI_E10', t, o=o) - V('L3.OPS73.MENIT_TARGET_E10', t, o=o))
        e['sla'] = e['menit_lebih'] * V('L3.OPS73.TARIF_KREDIT_E10', t, o=o) * e['tagih_pel']
        # K-215 blok tidak hidup (lisensi, perangkat bundel, aktivasi, kompensasi): semua isian kosong
        umur = V('L3.OPS73.UMUR_PELANGGAN_E10', t, o=o)
        assert umur != 0, (t, o)                                                                          # pembagi tidak dijaga
        e['umur'] = umur
        e['komp_tarif'] = e['vol_tagih'] * pv('L2.E10.KOMPENSASI_UNIT', t, o, c)
        e['lis0'] = s10['lis'][(o, c)]; e['lis_baru'] = pv('L2.E10.LIS_BARU', t, o, c) * (1 + SK['SKEN_VOL'][t])
        hl = pv('L2.E10.HARGA_LISENSI', t, o, c) * (1 + SK['SKEN_HARGA'][t])
        e['pdpt_lis'] = e['lis_baru'] * hl
        e['pdpt_peml'] = e['lis0'] * hl * pv('L2.E10.PORSI_PEMELIHARAAN', t, o, c) / 12
        e['lis'] = e['lis0'] + e['lis_baru']
        e['pdpt_perangkat'] = F(0); e['perangkat_tagih'] = F(0)          # PERANGKAT_BARU kosong untuk semua paket
        e['bundel0'] = s10['bundel'][(o, c)]; e['realisasi'] = e['bundel0'] / umur
        e['bundel'] = e['bundel0'] + e['pdpt_perangkat'] - e['perangkat_tagih'] - e['realisasi']
        e['aktv0'] = s10['aktv'][(o, c)]; e['aktv_tagih'] = e['baru'] * pv('L2.E10.BIAYA_AKTIVASI', t, o, c)
        e['pdpt_aktv'] = e['aktv0'] / umur; e['aktv'] = e['aktv0'] + e['aktv_tagih'] - e['pdpt_aktv']
        # K-216
        e['berulang'] = e['tetap'] + e['pakai'] - e['diskon'] - e['sla'] - e['realisasi']
        e['porsi_pra'] = V('L3.OPS73.PORSI_PRABAYAR_E10', t, o=o)
        e['muka0'] = s10['muka'][(o, c)]                                                                  # K-220
        e['diakui'] = e['berulang'] * e['porsi_pra']
        e['kedaluwarsa'] = e['muka0'] * V('L3.OPS73.PORSI_KEDALUWARSA_E10', t, o=o)
        e['target_m'] = e['diakui'] * V('L3.OPS73.HARI_MUKA_E10', t, o=o) / D
        e['kas_muka_raw'] = e['target_m'] - e['muka0'] + e['diakui'] + e['kedaluwarsa']
        e['kas_muka'] = max(F(0), e['kas_muka_raw'])
        e['muka'] = e['muka0'] + e['kas_muka'] - e['diakui'] - e['kedaluwarsa']
        e['kotor'] = (e['tetap'] + e['pakai'] + e['komp_tarif'] + e['pdpt_lis'] + e['pdpt_peml'] + e['pdpt_perangkat']
                      + e['pdpt_aktv'] + e['kedaluwarsa'])
        e['neto'] = e['kotor'] - e['diskon'] - e['sla'] - e['realisasi']
        e['pasca'] = e['berulang'] * (1 - e['porsi_pra']) + e['komp_tarif']                               # K-221
        e['btag0'] = s10['btag'][(o, c)]
        e['btag'] = e['pasca'] * V('L3.OPS73.HARI_BELUM_TAGIH_E10', t, o=o) / D
        e['tagihan'] = (e['neto'] - e['diakui'] - e['kedaluwarsa'] - (e['btag'] - e['btag0'])          # K-222
                        + (e['aktv'] - e['aktv0']) - (e['bundel'] - e['bundel0']))
        e['akom0'] = s10['akom'][(o, c)]                                                                  # K-223
        e['kom_kap'] = e['baru'] * pv('L2.E10.KOMISI_UNIT', t, o, c)
        e['amort_kom'] = e['akom0'] / umur
        e['akom'] = e['akom0'] + e['kom_kap'] - e['amort_kom']
        e['kom_perp'] = e['pel0'] * V('L2.E10.PORSI_PERPANJANG', t, o=o) * V('L2.E10.KOMISI_PERP_UNIT', t, o=o)
        E10[t][(o, c)] = e
        for k_, kk in (('pel', 'pel'), ('muka', 'muka'), ('btag', 'btag'), ('akom', 'akom'), ('lis', 'lis'), ('bundel', 'bundel'), ('aktv', 'aktv')):
            s10[k_][(o, c)] = e[kk]
    # sanity: pasangan paket-kanal yang tidak sesuai bernilai nol (bagian P)
    for (o, c) in PAIRS:
        if (o in (OB, OT)) != (c == LK):
            e = E10[t][(o, c)]
            assert all(e[k_] == 0 for k_ in ('pel', 'tagih_pel', 'tetap', 'pakai', 'neto', 'muka', 'btag', 'akom', 'kom_perp')), (t, o, c)

# ------------------------------------------------------------------ E10 biaya (D.2, E.2)
POOL10_DASAR_ID = {G10[4]: 'L3.OPS73.POOL_PUSAT_DATA_DASAR_E10', G10[5]: 'L3.OPS73.POOL_KEAMANAN_DASAR_E10',
                   G10[6]: 'L3.OPS73.POOL_PEML_PLATFORM_DASAR_E10', G10[7]: 'L3.OPS73.POOL_ASURANSI_DASAR_E10'}
POOL10_BASIS = ['orang', 'orang', 'orang', 'server', 'server', 'orang', 'pel', 'server']
CE = {t: {} for t in T}
pl_dev, pl_siap = S0('L2.E10.ASET_PL_DEV'), S0('L2.E10.ASET_PL_SIAP')
prov_rugi = S0('L2.E10.PROVISI_RUGI')
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]
    x = {}
    x['tagih_o'] = {o: sum(E10[t][(o, c)]['tagih_pel'] for c in C10) for o in O10}                       # K-211 butir 5
    # K-229
    x['pakai_y'] = {o: {y: x['tagih_o'][o] * V('L3.OPS73.PAKAI_BIAYA_E10', t, o=o, y=y) * V('L3.OPS73.HARGA_BIAYA_E10', t, y=y)
                        * (1 + SK['SKEN_BAHAN'][t]) for y in Y10} for o in O10}
    x['biaya_pakai'] = {o: sum(x['pakai_y'][o].values()) for o in O10}
    x['dukungan'] = {o: x['tagih_o'][o] * V('L3.OPS73.TIKET_PER_PEL_E10', t, o=o) * V('L3.OPS73.BIAYA_TIKET_E10', t, o=o) * I for o in O10}
    # K-229a
    x['vol_dist'] = V('L2.E10.VOL_DISTRIBUSI', t); x['pasokan'] = x['vol_dist'] * V('L2.E10.BIAYA_PASOKAN_UNIT', t)
    # K-229b
    x['sdm_e10'] = SD[t]['LANGSUNG']['tot'] * PB10
    x['jam_ops'] = V('L3.OPS73.JAM_OPERASI_E10', t)
    x['jam_fase'] = {h: V('L3.OPS73.JAM_FASE_E10', t, h=h) for h in H10}
    x['jam_tot'] = x['jam_ops'] + sum(x['jam_fase'].values()); assert x['jam_tot'] != 0
    x['biaya_jam'] = x['sdm_e10'] / x['jam_tot']
    x['pk'] = {h: V('L3.OPS73.PORSI_KAPITAL_E10', t, h=h) for h in H10}
    x['kap_h'] = {h: x['jam_fase'][h] * x['biaya_jam'] * x['pk'][h] for h in H10}
    x['rd_h'] = {h: x['jam_fase'][h] * x['biaya_jam'] * (1 - x['pk'][h]) for h in H10}
    x['kapital'] = sum(x['kap_h'].values()); x['rd'] = sum(x['rd_h'].values())
    x['sdm_ops'] = x['sdm_e10'] - x['kapital'] - x['rd']
    assert x['sdm_ops'] == x['jam_ops'] * x['biaya_jam']
    x['kebutuhan_orang'] = x['jam_tot'] / V('L3.OPS73.JAM_PRODUKTIF_E10', t)
    # K-229c
    x['dev0'], x['siap0'] = pl_dev, pl_siap
    x['porsi_rilis'] = V('L3.OPS73.PORSI_RILIS_E10', t)
    x['rilis'] = (pl_dev + x['kapital']) * x['porsi_rilis']
    x['umur_pl'] = V('L3.OPS73.UMUR_MANFAAT_E10', t); assert x['umur_pl'] != 0
    x['amort_pl'] = pl_siap / x['umur_pl']
    pl_dev = pl_dev + x['kapital'] - x['rilis']; pl_siap = pl_siap + x['rilis'] - x['amort_pl']
    x['pl_dev'], x['pl_siap'] = pl_dev, pl_siap
    # K-229d provisi kontrak merugi
    x['prov_rugi0'] = prov_rugi
    x['rugi_tambah'] = V('L2.E10.BEBAN_RUGI_KONTRAK', t); x['rugi_pakai'] = V('L2.E10.PAKAI_RUGI_KONTRAK', t)
    prov_rugi = prov_rugi + x['rugi_tambah'] - x['rugi_pakai']; x['prov_rugi'] = prov_rugi
    # K-228 perangkat (tidak hidup)
    for v in members('v', 'E10'): assert V('L2.E10.UMUR_PERANGKAT', t, v=v) != 0
    x['perangkat_beli'] = F(0); x['perangkat_pasang'] = F(0); x['peny_perangkat'] = F(0); x['saldo_perangkat'] = F(0)
    x['aset_perangkat'] = F(0)
    # K-230
    x['beban_seg'] = {w: sum(x['tagih_o'][o] * V('L3.OPS73.MUATAN_PEL_E10', t, o=o) * V('L3.OPS73.PORSI_SEGMEN_E10', t, o=o, w=w)
                             for o in O10) for w in SEG}
    x['kap_seg'] = {w: V('L3.OPS73.KAP_JARINGAN_E10', t, w=w) for w in SEG}
    x['util_seg'] = {w: (x['beban_seg'][w] / x['kap_seg'][w] if x['kap_seg'][w] else F(0)) for w in SEG}
    x['util'] = max(x['util_seg'].values())
    x['kapn'] = V('L3.OPS73.KAP_NORMAL_E10'); assert x['kapn'] != 0
    x['fs'] = min(F(1), x['util'] / x['kapn'])
    # K-231, K-232
    bas = {'orang': {o: V('L3.OPS73.JAM_ORANG_PLAN_E10', t, o=o) for o in O10},
           'server': {o: V('L3.OPS73.JAM_MESIN_PLAN_E10', t, o=o) for o in O10},
           'pel': dict(x['tagih_o'])}
    btot = {k_: sum(v.values()) for k_, v in bas.items()}
    pool = {G10[0]: x['sdm_ops'], G10[1]: SD[t]['TIDAK_LANGSUNG']['tot'] * PB10, G10[2]: SD[t]['STAF_PABRIK']['tot'] * PB10,
            G10[3]: peny_tuj(t, 'PABRIK') * PB10}
    for g, id_ in POOL10_DASAR_ID.items(): pool[g] = V(id_, t) * I
    pool[G10[4]] *= (1 + SK['SKEN_ENERGI'][t])
    gerak = {G10[4]: V('L2.E10.POOL_PUSAT_DATA_TARIF', t) * btot['server'] * I * (1 + SK['SKEN_ENERGI'][t]),
             G10[6]: V('L2.E10.POOL_PEML_PLATFORM_TARIF', t) * btot['pel'] * I}
    gerak_o = {o: (gerak[G10[4]] * bas['server'][o] / btot['server'] if btot['server'] else 0)
                  + (gerak[G10[6]] * bas['pel'][o] / btot['pel'] if btot['pel'] else 0) for o in O10}
    # K-233..K-235
    var = {g: pool[g] * V('L3.OPS73.POOL_VAR_PCT_E10', t, g=g) for g in G10}
    tet = {g: pool[g] - var[g] for g in G10}
    serap = {g: tet[g] * x['fs'] for g in G10}
    idle = sum(tet[g] - serap[g] for g in G10)
    alok = {o: {} for o in O10}
    for j, g in enumerate(G10):
        bk = POOL10_BASIS[j]
        if btot[bk] == 0:
            idle += var[g] + serap[g]
            for o in O10: alok[o][g] = F(0)
        else:
            for o in O10: alok[o][g] = (var[g] + serap[g]) * bas[bk][o] / btot[bk]
    x['bas'], x['btot'], x['pool'], x['gerak'], x['gerak_o'] = bas, btot, pool, gerak, gerak_o
    x['var'], x['tet'], x['serap'], x['idle'], x['alok'] = var, tet, serap, idle, alok
    x['gerak_tot'] = sum(gerak.values())
    x['ovh_alok'] = {o: sum(alok[o].values()) for o in O10}
    x['ovh'] = {o: x['ovh_alok'][o] + gerak_o[o] for o in O10}
    x['pungutan_o'] = {o: F(0) for o in O10}; x['garansi_o'] = {o: F(0) for o in O10}
    x['hpp_o'] = {o: x['biaya_pakai'][o] + x['dukungan'][o] + x['ovh'][o] + x['pungutan_o'][o] + x['garansi_o'][o] for o in O10}
    x['varians'] = F(0)                                                                                   # K-236 bulan BP
    x['hpp'] = (sum(x['hpp_o'].values()) + F(0) + x['pasokan'] + x['amort_pl'] + x['peny_perangkat'] + idle + x['varians']
                + x['rugi_tambah'])                                                                        # K-237
    x['tunai'] = (sum(pool[g] for g in G10[4:]) + x['gerak_tot'] + sum(x['biaya_pakai'].values()) + sum(x['dukungan'].values()))
    # per kanal E10 (K-216, K-222, K-242)
    x['neto_c'] = {c: sum(E10[t][(o, c)]['neto'] for o in O10) for c in C10}
    x['pint_c'] = {c: V('L2.E10.PORSI_INTERNAL', t, c=c) for c in C10}
    x['internal'] = sum(x['neto_c'][c] * x['pint_c'][c] for c in C10)
    x['dasar_piut_c'] = {c: sum(E10[t][(o, c)]['tagihan'] for o in O10) * (1 - x['pint_c'][c]) for c in C10}
    x['dasar_ppn_c'] = {c: sum(E10[t][(o, c)]['tagihan'] + E10[t][(o, c)]['kas_muka'] for o in O10) * (1 - x['pint_c'][c]) for c in C10}
    x['bj'] = sum(E10[t][p]['amort_kom'] + E10[t][p]['kom_perp'] for p in PAIRS)
    x['amort_kom'] = sum(E10[t][p]['amort_kom'] for p in PAIRS); x['kom_perp'] = sum(E10[t][p]['kom_perp'] for p in PAIRS)
    x['kom_kap'] = sum(E10[t][p]['kom_kap'] for p in PAIRS)
    CE[t] = x

# ------------------------------------------------------------------ lapis umum dan laporan (F..N)
GA_ID = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
         'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']
def S12(t, k_): return sum(EN[t][c][k_] for c in C12)
def S10(t, k_): return sum(E10[t][p][k_] for p in PAIRS)
def unit_jual(t, c):      # K-240: transaksi E12 atau pelanggan ditagih E10
    return (EN[t][c]['unit'] if c in C12 else F(0)) + (sum(E10[t][(o, c)]['tagih_pel'] for o in O10) if c in C10 else F(0))
def neto_kanal(t, c): return (EN[t][c]['neto'] if c in C12 else F(0)) + (CE[t]['neto_c'][c] if c in C10 else F(0))
def piut_dasar(t, c):     # K-90: tagihan termasuk PPN; PPN mengikuti engine pemilik kanal (K-240)
    return ((EN[t][c]['piut_bruto'] if c in C12 else F(0))
            + (CE[t]['dasar_piut_c'][c] * (1 + V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) if c in C10 else F(0)))
def ppn_dasar(t, c): return (EN[t][c]['dasar_ppn_k'] if c in C12 else F(0)) + (CE[t]['dasar_ppn_c'][c] if c in C10 else F(0))

O = {}
O['kas'] = S0('L1.15.KAS')
O['piut'] = {c: S0('L1.14.PIUTANG', f'c={c}') for c in C_L1}; O['ckpn'] = {c: S0('L1.14.CKPN_SALDO', f'c={c}') for c in C_L1}
O['ug'] = {k: S0('L1.9.UTANG_GAJI', f'k={k}') for k in K}; O['ubp'] = {k: S0('L1.9.UTANG_BPJS', f'k={k}') for k in K}
O['thr'] = {k: S0('L1.9.UTANG_THR', f'k={k}') for k in K}; O['bon'] = {k: S0('L1.9.UTANG_BONUS', f'k={k}') for k in K}
for k_, id_ in (('imb', 'L1.9.LIAB_IMBALAN'), ('ppn', 'L1.13.SALDO_PPN'), ('pph', 'L1.13.UTANG_PPH'), ('pt', 'L1.13.PAJAK_TANGGUHAN_SALDO'),
                ('modal', 'L1.13.MODAL'), ('oci', 'L1.13.AKUM_OCI'), ('sl', 'L1.13.SALDO_LABA'), ('akr', 'L1.12.AKRUAL'),
                ('prov', 'L1.12.PROVISI'), ('ub', 'L1.14.UTANG_BAHAN'), ('ul', 'L1.14.UTANG_LAIN')):
    O[k_] = S0(id_)
O['ki'] = S0('L1.12.PINJAMAN', f'f={FKI}'); O['rk'] = S0('L1.12.PINJAMAN', f'f={FRK}')
ENG12_A = ['dep', 'piut_ref', 'kasbon']                                              # K-95
ENG12_L = ['titip', 'up', 'ub', 'um', 'jamaah', 'pung', 'poin', 'dompet']             # K-96
def eng_open():
    a12 = sum(S0(id_, f'c={c}') for c in C12 for id_ in ('L2.E12.DEPOSIT', 'L2.E12.PIUT_REFUND', 'L2.E12.UM_PEMANDU'))
    l12 = sum(S0(id_, f'c={c}') for c in C12 for id_ in ('L2.E12.DANA_TITIPAN', 'L2.E12.UTANG_PEMASOK', 'L2.E12.UTANG_BIAYA',
              'L2.E12.UM_PELANGGAN', 'L2.E12.DANA_JAMAAH', 'L2.E12.UTANG_PUNGUTAN', 'L2.E12.LIAB_POIN', 'L2.E12.LIAB_DOMPET'))
    a10 = sum(S0(id_, f'o={o}|c={c}') for (o, c) in PAIRS for id_ in ('L2.E10.ASET_BELUM_TAGIH', 'L2.E10.ASET_BUNDEL', 'L2.E10.ASET_KOMISI'))
    l10 = (sum(S0(id_, f'o={o}|c={c}') for (o, c) in PAIRS for id_ in ('L2.E10.SALDO_MUKA', 'L2.E10.SALDO_AKTIVASI'))
           + S0('L2.E10.SALDO_PUNGUTAN') + S0('L2.E10.SALDO_GARANSI') + S0('L2.E10.PROVISI_RUGI'))
    pers = sum(S0('L2.E12.SALDO_BLOK', f'c={c}') for c in C12) + sum(S0('L2.E10.SALDO_PERANGKAT', f'v={v}') for v in members('v', 'E10'))
    return a12 + a10, l12 + l10, pers
OA, OL, OPERS = eng_open()
O_MKA = sum(O['piut'].values()) - sum(O['ckpn'].values()) + OPERS + OA + PRE0
O_MKL = (O['ub'] + O['ul'] + O['akr'] + sum(O['thr'].values()) + sum(O['ug'].values()) + sum(O['ubp'].values()) + sum(O['bon'].values())
         + O['imb'] + O['pph'] + O['ppn'] + O['prov'] + OL)
O_KD = sum(S0('L2.E12.KAS_DIBATASI_E', f'c={c}') for c in C12)
O_FA = sum(AS[a]['h0'] - AS[a]['ak0'] + AS[a]['adp0'] for a in A)
O_ENGFA = S0('L2.E10.ASET_PL_DEV') + S0('L2.E10.ASET_PL_SIAP') + sum(S0('L2.E10.ASET_PERANGKAT', f'v={v}') for v in members('v', 'E10'))
O_ASET = O['kas'] + O_MKA + O_FA + S0('L1.12.ROU', f'l={SEWA}') + O_ENGFA + O_KD + O['pt']
O_LIAB = O_MKL + O['ki'] + O['rk'] + S0('L1.12.LIAB_SEWA', f'l={SEWA}')
O_EK = O['modal'] + O['sl'] + O['oci']

R = {}
st = dict(kas=O['kas'], ckpn=dict(O['ckpn']), imb=O['imb'], ppn=O['ppn'], pph=O['pph'], ki=O['ki'], rk=O['rk'], modal=O['modal'],
          lsp_ytd=F(0), kor_ytd=F(0), pph_ytd=F(0), prov=O['prov'], pt=O['pt'], oci=O['oci'], sl=O['sl'])
prev = dict(mka=O_MKA, mkl=O_MKL, kd=O_KD)
KREDIT_PLAFON = V('L1.12.PLAFON', f=FRK); KAS_MIN = V('L1.12.KAS_MIN')
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; c12 = CO[t]['_']; x10 = CE[t]
    # K-242 penjualan internal dan eliminasi
    internal = S12(t, 'internal') + x10['internal']
    neto_c = {c: neto_kanal(t, c) for c in C_L1}
    pend = sum(neto_c.values()) - internal
    hpp12, hpp10 = c12['hpp'], x10['hpp']
    hpp = hpp12 + hpp10 - internal
    # beban penjualan (K-40..K-44)
    kirim = sum(unit_jual(t, c) * V('L1.8.KIRIM_UNIT', t, c=c) for c in C_L1)
    komisi_c = {c: neto_c[c] * V('L1.8.KOMISI_PCT', t, c=c) for c in C_L1}
    komisi = sum(komisi_c.values())
    promosi = V('L1.8.PROMOSI_DASAR', t) * I
    listing = sum(V('L1.8.LISTING', t, c=c) for c in C_L1)
    jual_khusus = S12(t, 'jual_khusus'); beban_promo = S12(t, 'beban_promo')
    bj_eng = beban_promo + jual_khusus + x10['amort_kom'] + x10['kom_perp']
    piut = {c: piut_dasar(t, c) * V('L1.14.DSO', t, c=c) / D for c in C_L1}   # K-90
    ckpn = {c: piut[c] * V('L1.14.CKPN_PCT', t, c=c) for c in C_L1}
    bck = sum(ckpn.values()) - sum(st['ckpn'].values())
    peny_jual = peny_tuj(t, 'JUAL')
    bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_jual + bck + bj_eng
    # beban umum (K-45)
    ga = {g: sum(V(f'L1.10.{g}_DASAR', t, d=d) for d in DEPT) * I for g in GA_ID}
    ga_tot = sum(ga.values())
    peny_umum = peny_tuj(t, 'UMUM')
    imbal = V('L1.9.IMBALAN_KERJA', t)
    bersama = V('L1.18.BIAYA_BERSAMA', t) * V('L1.18.PORSI_ENTITAS', t)
    bu = ga_tot + SD[t]['UMUM']['tot'] + peny_umum + imbal + PP[t]['amort'] + bersama
    # lain-lain (K-100)
    laba_lepas = sum(FA[t][a]['laba'] for a in A)
    prov_b, prov_p = V('L1.12.PROVISI_BEBAN', t), V('L1.12.PROVISI_PAKAI', t)
    lain_in = V('L1.15.LAIN_LAIN', t)
    lain = laba_lepas + lain_in - prov_b - x10['rd']
    ebit = pend - hpp - bj - bu + lain
    peny_reg = sum(FA[t][a]['peny'] for a in A)
    peny_tot = peny_reg + LS[t]['peny'] + x10['amort_pl'] + x10['peny_perangkat']                    # K-101
    bunga_ki = st['ki'] * V('L1.12.BUNGA_PCT', f=FKI) / 12; bunga_rk = st['rk'] * V('L1.12.BUNGA_PCT', f=FRK) / 12
    pdpt_bunga = V('L1.15.PDPT_BUNGA', t)
    keu = bunga_ki + bunga_rk + LS[t]['bunga'] - pdpt_bunga
    lsp = ebit - keu
    # pajak (K-83..K-87)
    kor = V('L1.13.KOREKSI', t)
    st['lsp_ytd'] += lsp; st['kor_ytd'] += kor
    pkp = st['lsp_ytd'] + st['kor_ytd'] - V('L1.13.RUGI_FISKAL_AWAL', t)
    pph_ytd = max(F(0), pkp) * V('L1.13.TARIF_PPH', t)
    pph_ytd0 = st['pph_ytd']; pph = pph_ytd - pph_ytd0; st['pph_ytd'] = pph_ytd
    pt = V('L1.13.PAJAK_TANGGUHAN_SALDO', t); b_pt = st['pt'] - pt
    lb = lsp - pph - b_pt
    ukur = V('L1.9.UKUR_ULANG', t); oci = -ukur
    # PPN (K-80..K-82)
    ppn_k = sum(ppn_dasar(t, c) * V('L1.13.PORSI_KENA_PPN', t, c=c) for c in C_L1) * TPPN
    beli_eng = x10['pasokan'] + x10['perangkat_beli'] + F(0)
    beli_bersih = beli_eng - internal
    dasar_eng = S12(t, 'dasar_ppn_e') + x10['perangkat_pasang']
    tunai_eng = c12['tunai'] + x10['tunai']                                                            # K-66
    dasar_lain = ga_tot + tunai_eng + kirim + promosi + listing + jual_khusus + x10['kom_perp']        # K-81
    capex = sum(FA[t][a]['capex'] for a in A)
    ppn_m = (beli_bersih + dasar_lain + capex + dasar_eng) * TPPN * PMASUK
    setor = max(F(0), st['ppn'])
    ppn_akhir = st['ppn'] + ppn_k - ppn_m - setor
    pph25, pph29 = V('L1.13.PPH25', t), V('L1.13.BAYAR_PPH29', t)
    pph_akhir = st['pph'] + pph - pph25 - pph29
    # modal kerja (K-90..K-96)
    ub = beli_bersih * (1 + TPPN * PMASUK) * V('L1.14.DPO_BAHAN', t) / D
    ul = dasar_lain * (1 + TPPN * PMASUK) * V('L1.14.DPO_LAIN', t) / D
    akr = (ga_tot + tunai_eng) * HAKR / D
    imb = st['imb'] + imbal - V('L1.9.BAYAR_PESANGON', t) + ukur
    prov = st['prov'] + prov_b - prov_p
    pers = S12(t, 'blok') + x10['saldo_perangkat']
    eng_a = {'piut_ref': S12(t, 'piut_ref'), 'dep': S12(t, 'dep'), 'kasbon': S12(t, 'kasbon'),
             'btag': S10(t, 'btag'), 'bundel': S10(t, 'bundel'), 'akom': S10(t, 'akom')}
    eng_l = {'titip': S12(t, 'titip'), 'up': S12(t, 'up'), 'ub12': S12(t, 'ub'), 'um12': S12(t, 'um'), 'jamaah': S12(t, 'jamaah'),
             'pung': S12(t, 'pung'), 'poin': S12(t, 'poin'), 'dompet': S12(t, 'dompet'),
             'muka': S10(t, 'muka'), 'aktv': S10(t, 'aktv'), 'pung10': F(0), 'garansi': F(0), 'prov_rugi': x10['prov_rugi']}
    lain_a = sum(eng_a.values()); lain_l = sum(eng_l.values())
    thr = sum(SD[t][k]['thr_ak'] for k in K); bon = sum(SD[t][k]['bon_ak'] for k in K)
    ug = sum(SD[t][k]['ug'] for k in K); ubp = sum(SD[t][k]['ub'] for k in K)
    um_pel = sum(V('L1.14.UM_PELANGGAN', t, c=c) for c in C_L1); um_pem = V('L1.14.UM_PEMASOK', t)
    mka = sum(piut.values()) - sum(ckpn.values()) + pers + lain_a + F(0) + um_pem + PP[t]['akhir'] + F(0)
    mkl = ub + ul + um_pel + akr + thr + ug + ubp + bon + imb + pph_akhir + ppn_akhir + F(0) + prov + lain_l
    kd = S12(t, 'kasdib')
    eng_fa = x10['pl_dev'] + x10['pl_siap'] + x10['aset_perangkat']
    # arus kas (K-103)
    op = (lb + peny_tot + b_pt - laba_lepas - (mka - prev['mka']) - (kd - prev['kd']) + (mkl - prev['mkl']) - ukur)
    hasil = sum(FA[t][a]['hasil'] for a in A)
    inv = hasil - capex - x10['kapital'] - x10['perangkat_pasang']
    cair = V('L1.12.CAIR', t, f=FKI); angs = V('L1.12.ANGSURAN', t, f=FKI)
    setor_modal = V('L1.13.SETOR_MODAL', t); div = V('L1.13.DIVIDEN', t)
    fin0 = cair - angs - LS[t]['pokok'] + setor_modal - div
    kas_pre = st['kas'] + op + inv + fin0
    sisa_plafon = KREDIT_PLAFON - st['rk']
    rv = min(KAS_MIN - kas_pre, sisa_plafon) if kas_pre < KAS_MIN else -min(kas_pre - KAS_MIN, st['rk'])
    fin = fin0 + rv; kas = kas_pre + rv
    # neraca (K-102)
    fa_h = sum(FA[t][a]['h'] for a in A); fa_ak = sum(FA[t][a]['ak'] for a in A); adp = sum(FA[t][a]['adp'] for a in A)
    ki = st['ki'] + cair - angs; rk = st['rk'] + rv
    modal = st['modal'] + setor_modal; sl = st['sl'] + lb - div; akum_oci = st['oci'] + oci
    aset = kas + mka + (fa_h - fa_ak) + adp + LS[t]['rou'] + eng_fa + kd + pt + F(0)
    liab = mkl + ki + rk + LS[t]['liab']
    ek = modal + sl + akum_oci
    R[t] = dict(internal=internal, neto_c=neto_c, pend=pend, hpp12=hpp12, hpp10=hpp10, hpp=hpp, kirim=kirim, komisi_c=komisi_c,
                komisi=komisi, promosi=promosi, listing=listing, jual_khusus=jual_khusus, beban_promo=beban_promo, bj_eng=bj_eng,
                piut=piut, ckpn=ckpn, ckpn0=sum(st['ckpn'].values()), bck=bck, peny_jual=peny_jual, bj=bj, ga=ga, ga_tot=ga_tot,
                peny_umum=peny_umum, imbal=imbal, bersama=bersama, bu=bu, laba_lepas=laba_lepas, prov_b=prov_b, prov_p=prov_p,
                lain_in=lain_in, lain=lain, ebit=ebit, peny_reg=peny_reg, peny_tot=peny_tot, ebitda=ebit + peny_tot,
                bunga_ki=bunga_ki, bunga_rk=bunga_rk, pdpt_bunga=pdpt_bunga, keu=keu, lsp=lsp, kor=kor, lsp_ytd=st['lsp_ytd'],
                kor_ytd=st['kor_ytd'], pkp=pkp, pph_ytd=pph_ytd, pph_ytd0=pph_ytd0, pph=pph, pt=pt, pt0=st['pt'], b_pt=b_pt, lb=lb,
                ukur=ukur, oci=oci, akum_oci=akum_oci, ppn_k=ppn_k, beli_eng=beli_eng, beli_bersih=beli_bersih, dasar_eng=dasar_eng,
                tunai_eng=tunai_eng, dasar_lain=dasar_lain, capex=capex, ppn_m=ppn_m, setor=setor, ppn_awal=st['ppn'],
                ppn_akhir=ppn_akhir, pph25=pph25, pph29=pph29, pph_awal=st['pph'], pph_akhir=pph_akhir, ub=ub, ul=ul, akr=akr,
                imb=imb, imb0=st['imb'], prov=prov, prov0=st['prov'], pers=pers, eng_a=eng_a, eng_l=eng_l, lain_a=lain_a,
                lain_l=lain_l, thr=thr, bon=bon, ug=ug, ubp=ubp, mka=mka, mkl=mkl, mka0=prev['mka'], mkl0=prev['mkl'], kd=kd,
                kd0=prev['kd'], eng_fa=eng_fa, op=op, hasil=hasil, inv=inv, cair=cair, angs=angs, setor_modal=setor_modal, div=div,
                fin0=fin0, kas_pre=kas_pre, sisa_plafon=sisa_plafon, rv=rv, fin=fin, kas0=st['kas'], kas=kas, fa_h=fa_h,
                fa_ak=fa_ak, adp=adp, ki=ki, ki0=st['ki'], rk=rk, rk0=st['rk'], modal=modal, sl=sl, sl0=st['sl'], aset=aset,
                liab=liab, ek=ek, rou=LS[t]['rou'], liab_sewa=LS[t]['liab'], prepaid=PP[t]['akhir'])
    st.update(kas=kas, ckpn=ckpn, imb=imb, ppn=ppn_akhir, pph=pph_akhir, ki=ki, rk=rk, sl=sl, prov=prov, pt=pt, oci=akum_oci, modal=modal)
    prev = dict(mka=mka, mkl=mkl, kd=kd)

# ------------------------------------------------------------------ pemeriksaan sendiri
def periksa():
    out = [('pembuka', 'aset - liabilitas - ekuitas (saldo_awal)', O_ASET - O_LIAB - O_EK),
           ('pembuka', 'jumlah tb_awal', sum(TB0.values())),
           ('pembuka', 'porsi bersama E12 + E10 - 1', PB12 + PB10 - 1)]
    for i, t in enumerate(T):
        x = R[t]; c12 = CO[t]['_']; x10 = CE[t]; D = DAYS[t]
        out.append((t, 'aset - liabilitas - ekuitas', x['aset'] - x['liab'] - x['ek']))
        out.append((t, 'kas awal + arus kas bersih - kas akhir', x['kas0'] + x['op'] + x['inv'] + x['fin'] - x['kas']))
        for c in C12:
            e = EN[t][c]
            out.append((t, f'mutasi liabilitas poin {c}', e['poin0'] + e['terbit'] - e['tebus'] - e['hangus_poin'] - e['poin']))
            out.append((t, f'mutasi piutang refund {c}', e['pr0'] + e['bayar_ref'] - e['konf'] - e['piut_ref']))
            out.append((t, f'mutasi dana titipan {c}', e['ti0'] + e['diterima'] - e['setor_t'] - e['konf'] - e['dipotong'] - e['titip']))
            out.append((t, f'dana titipan = target {c}', e['titip'] - e['target_t']))
            out.append((t, f'utang pemasok = kewajiban baru x hari / hari kalender {c}',
                        e['up'] - e['baru'] * V('L3.OPS73.HARI_UTANG_PEMASOK_E12', t, c=c) / D))
            out.append((t, f'cek struktur kas dibatasi = dana titipan - piutang refund {c}', e['kasdib'] - (e['titip'] - e['piut_ref'] + e['jamaah'])))
            out.append((t, f'utang pungutan = pungutan x hari / hari kalender {c}',
                        e['pung'] - e['pung_in'] * V('L3.OPS73.HARI_SETOR_PUNGUTAN_E12', t, c=c) / D))
            out.append((t, f'pendapatan neto = sebelum imbalan - pengurang {c}', e['pend_seb'] - e['pengurang'] - e['neto']))
            assert e['setor_t_raw'] >= 0 and e['setor_p_raw'] >= 0 and e['setor_pg_raw'] >= 0
        out.append((t, 'E12: pool dasar + kegiatan - (overhead kanal + menganggur)',
                    sum(c12['pool'].values()) + c12['gerak_tot'] - sum(CO[t][c]['ovh'] for c in C12) - c12['idle']))
        out.append((t, 'E12: SDM LANGSUNG x porsi E12 - upah kanal', c12['Lg'] - sum(CO[t][c]['upah'] for c in C12)))
        out.append((t, 'E10: pool dasar + kegiatan - (overhead paket + menganggur)',
                    sum(x10['pool'].values()) + x10['gerak_tot'] - sum(x10['ovh'].values()) - x10['idle']))
        out.append((t, 'E10: SDM LANGSUNG x porsi E10 - (kapitalisasi + R&D + pool 1)',
                    x10['sdm_e10'] - x10['kapital'] - x10['rd'] - x10['pool'][G10[0]]))
        out.append((t, 'SDM LANGSUNG - (bagian E12 + bagian E10)', SD[t]['LANGSUNG']['tot'] - c12['Lg'] - x10['sdm_e10']))
        out.append((t, 'mutasi PL dalam pengembangan', x10['dev0'] + x10['kapital'] - x10['rilis'] - x10['pl_dev']))
        out.append((t, 'mutasi PL siap pakai', x10['siap0'] + x10['rilis'] - x10['amort_pl'] - x10['pl_siap']))
        out.append((t, 'mutasi provisi kontrak merugi', x10['prov_rugi0'] + x10['rugi_tambah'] - x10['rugi_pakai'] - x10['prov_rugi']))
        for p in PAIRS:
            e = E10[t][p]
            out.append((t, f'mutasi pelanggan {p}', e['pel0'] + e['baru'] - e['henti'] - e['pel']))
            out.append((t, f'mutasi saldo prabayar {p}', e['muka0'] + e['kas_muka'] - e['diakui'] - e['kedaluwarsa'] - e['muka']))
            if e['kas_muka_raw'] >= 0:
                out.append((t, f'saldo prabayar = target {p}', e['muka'] - e['target_m']))
            out.append((t, f'mutasi aset komisi {p}', e['akom0'] + e['kom_kap'] - e['amort_kom'] - e['akom']))
            out.append((t, f'neto = berulang + kedaluwarsa (blok tidak hidup nol) {p}', e['neto'] - e['berulang'] - e['kedaluwarsa']))
            if e['porsi_pra'] == 1:
                out.append((t, f'tagihan terbit paket prabayar penuh = 0 {p}', e['tagihan']))
        out.append((t, 'biaya pasokan - penjualan internal (dibuat sama di masukan)', x10['pasokan'] - x['internal']))
        out.append((t, 'pendapatan bersih - komponen', x['pend'] - (S12(t, 'komisi') + S12(t, 'ins') + S12(t, 'lay') + S12(t, 'paket')
                    + S12(t, 'hangus_poin') - S12(t, 'kbatal') - S12(t, 'ref_p') - S12(t, 'pengurang') + S10(t, 'tetap') + S10(t, 'pakai')
                    + S10(t, 'kedaluwarsa') - S10(t, 'diskon') - S10(t, 'sla') - x['internal'])))
        out.append((t, 'saldo PPN = awal + keluaran - masukan - setoran', x['ppn_awal'] + x['ppn_k'] - x['ppn_m'] - x['setor'] - x['ppn_akhir']))
        out.append((t, 'cadangan = awal + beban', x['ckpn0'] + x['bck'] - sum(x['ckpn'].values())))
        out.append((t, 'PPN di piutang E12 = PPN keluaran kanal E12 x porsi kredit', sum(EN[t][c]['ppn_kredit'] - ppn_dasar(t, c)
                    * V('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN * V('L2.E12.PORSI_KREDIT', t, c=c) for c in C12)))
        out.append((t, 'utang PPh = awal + beban - PPh25 - PPh29', x['pph_awal'] + x['pph'] - x['pph25'] - x['pph29'] - x['pph_akhir']))
    return out

if __name__ == '__main__':
    for t in T:
        x = R[t]; c12 = CO[t]['_']; x10 = CE[t]
        print('==', t, 'IINF', float(IINF[t]), 'IUPAH', float(IUPAH[t]))
        for c in C12:
            e = EN[t][c]
            print('  E12', c, 'ntb', rnd(e['ntb']), 'seb', rnd(e['pend_seb']), 'peng', rnd(e['pengurang']), 'neto', rnd(e['neto']),
                  'intern', rnd(e['internal']), 'bl', rnd(CO[t][c]['bl']), 'titip', rnd(e['titip']), 'kd', rnd(e['kasdib']))
        print('  E12 util', round(float(c12['util']), 5), 'fs', round(float(c12['fs']), 5), 'idle', rnd(c12['idle']), 'hpp', rnd(c12['hpp']))
        for p in PAIRS:
            e = E10[t][p]
            if e['pel0'] or e['baru']:
                print('  E10', p, 'tagih', float(e['tagih_pel']), 'tetap', rnd(e['tetap']), 'pakai', rnd(e['pakai']), 'neto', rnd(e['neto']),
                      'muka', rnd(e['muka']), 'kasmuka', rnd(e['kas_muka']), 'btag', rnd(e['btag']), 'tagihan', rnd(e['tagihan']))
        print('  E10 biaya_jam', float(x10['biaya_jam']), 'kap', rnd(x10['kapital']), 'rd', rnd(x10['rd']), 'util', float(x10['util']),
              'fs', float(x10['fs']), 'idle', rnd(x10['idle']), 'hpp', rnd(x10['hpp']), 'pasokan', float(x10['pasokan']))
        print('  pend', rnd(x['pend']), 'hpp', rnd(x['hpp']), 'bj', rnd(x['bj']), 'bu', rnd(x['bu']), 'lain', rnd(x['lain']),
              'ebit', rnd(x['ebit']), 'keu', rnd(x['keu']), 'lsp', rnd(x['lsp']), 'pph', rnd(x['pph']), 'lb', rnd(x['lb']))
        print('  kas', rnd(x['kas']), 'op', rnd(x['op']), 'inv', rnd(x['inv']), 'fin', rnd(x['fin']), 'rv', rnd(x['rv']),
              'ppn', rnd(x['ppn_akhir']), 'pph_akhir', rnd(x['pph_akhir']), 'aset', rnd(x['aset']), 'internal', float(x['internal']))
    bad = [(t, n, float(v)) for t, n, v in periksa() if v != 0]
    print('periksa:', len(periksa()), 'butir; selisih tidak nol =', bad)
