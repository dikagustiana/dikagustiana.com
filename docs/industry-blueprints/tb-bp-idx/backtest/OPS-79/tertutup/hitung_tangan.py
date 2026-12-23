"""Hitung tangan OPS-79 (E5 kapasitas angkut + E6 armada) menurut KEBIJAKAN.md, untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/s7/f/OPS-79 (dibuat mandor). Mesin hitung TIDAK dijalankan dan registry tidak dibaca. Lapis umum disesuaikan dari
OPS-39/tertutup/hitung_tangan.py (registry L1 identik). Semua angka dari masukan/. hitung(M) menerima nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-79/'
MAS = D + 'masukan'
PER = list(csv.DictReader(open(MAS + '/periode.csv', encoding='utf-8')))
T = [r['periode'] for r in PER]
DAYS = {r['periode']: int(r['hari_kalender']) for r in PER}
ANG, ATR = {}, {}
for r in csv.DictReader(open(MAS + '/anggota.csv', encoding='utf-8')):
    ANG.setdefault((r['dimensi'], r['lingkup']), []).append(r['anggota'])
    if r['atribut']:
        for kv in r['atribut'].split(';'):
            k_, v_ = kv.split('=', 1); ATR[(r['anggota'], k_)] = v_
V, C, M_, G = (ANG[(x, 'E6')] for x in 'vcmg')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]
T5, Q5, M5, J5, O5, G5 = (ANG[(x, 'E5')] for x in 'tqmjog')


def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))


ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']


def raw(id_, t='*', /, **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    return d[t] if t in d else d.get('*')


def v(id_, t='*', /, **ix):
    x = raw(id_, t, **ix)
    return F(0) if x in (None, '') else F(x)


def kosong(id_, t='*', /, **ix): return raw(id_, t, **ix) in (None, '')
def txt(id_, t='*', /, **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03


def dv(a, b): return a / b if b else F(0)


GA = ['SEWA_KANTOR', 'UTIL_KANTOR', 'KOMUNIKASI', 'ATK', 'PERJALANAN', 'PROFESIONAL', 'IZIN', 'ASURANSI', 'TI', 'PEML_KANTOR',
      'REPRESENTASI', 'SUMBANGAN', 'BANK', 'LAIN_UMUM']


def hitung(M=frozenset()):
    R = {}
    def put(i, ix, t, x): R.setdefault((i, ix), {})[t] = x
    HK = {t: DAYS[t] - v('L1.1.HARI_LIBUR', t) for t in T}
    IINF, IUPAH = {}, {}; a_, b_ = F(1), F(1)
    for t in T:
        a_ *= 1 + v('L1.1.INFLASI', t); b_ *= 1 + v('L1.1.NAIK_UPAH', t); IINF[t], IUPAH[t] = a_, b_
    SKV = {t: v('L1.17.SKEN_VOL', t) for t in T}; SKH = {t: v('L1.17.SKEN_HARGA', t) for t in T}
    SKB = {t: v('L1.17.SKEN_BAHAN', t) for t in T}; SKE = {t: v('L1.17.SKEN_ENERGI', t) for t in T}
    SKU = {t: v('L1.17.SKEN_UPAH', t) for t in T}
    PB6, PB5 = v('L3.OPS79.PORSI_BERSAMA_E6'), v('L3.OPS79.PORSI_BERSAMA_E5')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])


    X = lambda i, t='*', /, **k: v('L3.OPS79.' + i, t, **k)
    # ================ E5 kapasitas angkut (K-10..K-28)
    KP, RV, NK, TJ, NETC, MUKA, KL = {}, {}, {}, {}, {}, {}, {}
    for t in T:
        for y in T5:
            sedia = X('KAP_TEMPAT_TERPASANG', t, t=y) - X('TEMPAT_TUTUP_PERAWATAN', t, t=y)
            hj = DAYS[t] - X('HARI_TUTUP_PERAWATAN', t, t=y)
            KP[(t, y)] = dict(sedia=sedia, kap=sedia * hj * X('KM_PER_TEMPAT_HARI', t, t=y), luas=sedia * v('L2.E5.LUAS_UNIT', t, t=y))
            put('L2.E5.UNIT_TERSEDIA', f't={y}', t, sedia); put('L2.E5.HARI_JUAL', f't={y}', t, hj); put('L2.E5.KAP_BULAN', f't={y}', t, KP[(t, y)]['kap'])
            minta = {c: X('PERMINTAAN_KAPASITAS_KM', t, t=y, c=c) * (1 + SKV[t]) for c in C}; jm = sum(minta.values())
            f = min(F(1), KP[(t, y)]['kap'] / jm) if jm else F(0)
            for c in C:
                jual = minta[c] * f; kot = jual * X('YIELD_KELAS', t, t=y, c=c) * (1 + SKH[t]); pot = kot * X('POTONGAN_KELAS_PCT', t, t=y, c=c)
                RV[(t, y, c)] = dict(jual=jual, kot=kot, pot=pot, neto=kot - pot)
                for nm, x in (('TERJUAL', jual), ('TAGIH', jual), ('DITOLAK', minta[c] - jual), ('PDPT_KOTOR', kot), ('DISKON', pot), ('KLAIM', F(0)), ('PDPT_NETO', kot - pot)):
                    put('L2.E5.' + nm, f't={y}|c={c}', t, x)
            TJ[(t, y)] = sum(RV[(t, y, c)]['jual'] for c in C)
            put('L2.E5.OKUPANSI', f't={y}', t, dv(TJ[(t, y)], KP[(t, y)]['kap']))
        put('L2.E5.OKUPANSI_TOTAL', '', t, dv(sum(TJ[(t, y)] for y in T5), sum(KP[(t, y)]['kap'] for y in T5)))
    VQ = {}
    for t in T:
        for c in C:
            lay = F(0)
            for q in Q5:
                vol = sum(RV[(t, y, c)]['jual'] * X('INTENSITAS_NONTARIF', t, q=q, t=y) for y in T5); VQ[(t, q, c)] = vol
                p_ = vol * X('TARIF_NONTARIF', t, q=q, c=c) * (1 + SKH[t]); lay += p_
                put('L2.E5.VOL_LAYANAN', f'q={q}|c={c}', t, vol); put('L2.E5.PDPT_LAYANAN', f'q={q}|c={c}', t, p_)
            NK[(t, c)] = sum(RV[(t, y, c)]['neto'] for y in T5) + lay; put('L2.E5.PDPT_NETO_KANAL', f'c={c}', t, NK[(t, c)])
        for q in Q5: put('L2.E5.VOL_LAYANAN_Q', f'q={q}', t, sum(VQ[(t, q, c)] for c in C))
    sm = {c: sa('L2.E5.SALDO_MUKA', c=c) for c in C}; sd = {c: sa('L2.E5.SALDO_DEPOSIT', c=c) for c in C}; sp = {c: sa('L2.E5.SALDO_PUNGUT', c=c) for c in C}
    for t in T:
        for c in C:
            kot = sum(RV[(t, y, c)]['kot'] for y in T5); net = sum(RV[(t, y, c)]['neto'] for y in T5); ix = f'c={c}'
            tm = X('PORSI_TIKET_DIMUKA', t, c=c) * (1 - X('REFUND_PCT', t, c=c)) * kot
            if 'tiket di muka lupa refund' in M: tm = X('PORSI_TIKET_DIMUKA', t, c=c) * kot
            MUKA[(t, c)] = dict(terima=tm)
            aku = sum(MUKA[(u, c)]['terima'] / X('MASA_JUAL_KE_BERANGKAT', u, c=c) for u in T
                      if MUKA.get((u, c)) and mi(u) <= mi(t) < mi(u) + X('MASA_JUAL_KE_BERANGKAT', u, c=c))
            sm[c] += tm - aku; dep = v('L2.E5.DEPOSIT_POTONG', t, c=c)
            sd[c] += v('L2.E5.DEPOSIT_TERIMA', t, c=c) - v('L2.E5.DEPOSIT_KEMBALI', t, c=c) - dep
            pung = (kot if 'pungutan atas pendapatan kotor' in M else net) * X('PUNGUTAN_PENUMPANG_PCT', t, c=c); setor = sp[c]; sp[c] = pung
            ak = net * v('L2.E5.HARI_BELUM_TAGIH', t, c=c) / (HK[t] if 'aset kontrak dibagi hari kerja' in M else DAYS[t])
            kom, byr = X('KOMISI_PCT', t, c=c) * kot, X('BIAYA_BAYAR_PCT', t, c=c) * kot
            MUKA[(t, c)].update(aku=aku, saldo=sm[c], dep=sd[c], hangus=dep, pung=sp[c], ak=ak,
                                bj=kom + (0 if 'beban penjualan lupa biaya pembayaran' in M else byr))
            for nm, x in (('L3.OPS79.TIKET_DIMUKA_NETO', tm), ('L2.E5.DIAKUI_MUKA', aku), ('L2.E5.SALDO_MUKA', sm[c]), ('L2.E5.SALDO_DEPOSIT', sd[c]),
                          ('L2.E5.PDPT_DEPOSIT', dep), ('L2.E5.PUNGUT', pung), ('L2.E5.SETOR_PUNGUT', setor), ('L2.E5.SALDO_PUNGUT', sp[c]), ('L2.E5.ASET_KONTRAK', ak),
                          ('L3.OPS79.KOMISI_AGEN', kom), ('L3.OPS79.BIAYA_PEMBAYARAN', byr), ('L3.OPS79.BEBAN_PENJUALAN_KANAL', MUKA[(t, c)]['bj'])): put(nm, ix, t, x)
    # blok konsesi: PSO, provisi pengembalian, kompensasi penumpang (K-17..K-17c)
    KO, KE, KU = O5; pk, pv5 = sa('L2.E5.SALDO_PIUT_KOMP', o=KO), sa('L2.E5.SALDO_PROVISI', o=KE)
    for t in T:
        klaim = X('UNIT_LAYANAN_PUBLIK', t) * X('TARIF_KOMPENSASI', t); pk += klaim - X('KOMPENSASI_DITERIMA', t)
        est = X('ESTIMASI_KONDISI_KEMBALI', t) - (0 if 'provisi lupa deposit' in M else X('DEPOSIT_DIKLAIM_DIHARAPKAN', t))
        tamb = dv(est * X('JAM_OPERASI_BULAN', t), X('JAM_SAMPAI_KEMBALI', t))
        akr = pv5 * X('DISKONTO_KEMBALI', t) / (1 if 'akresi provisi setahun' in M else 12); pakai = X('PEKERJAAN_KEMBALI_BAYAR', t); pv5 += tamb + akr - pakai
        denda = X('KEJADIAN_KOMPENSASI_PENUMPANG', t) * X('NILAI_KOMPENSASI_PENUMPANG', t)
        KL[t] = dict(klaim=klaim, piut=pk, tamb=tamb, akr=akr, pakai=pakai, prov=pv5, denda=denda)
        put('L3.OPS79.KLAIM_KOMPENSASI_PSO', '', t, klaim); put('L3.OPS79.PENYISIHAN_KEMBALI', '', t, tamb)
        for o in O5:
            for nm, x, w in (('SALDO_PIUT_KOMP', pk, KO), ('SALDO_PROVISI', pv5, KE), ('TAMBAH_PROVISI', tamb, KE), ('AKRESI_PROVISI', akr, KE), ('BEBAN_DENDA', denda, KU), ('KLAIM_KOMPENSASI', klaim, KO)):
                put('L2.E5.' + nm, f'o={o}', t, x if o == w else F(0))
        for c in C:
            pc = klaim * X('PORSI_KANAL_KOMPENSASI', t, c=c); put('L2.E5.PDPT_KOMP_C', f'c={c}', t, pc)
            NETC[(t, c)] = NK[(t, c)] + pc; put('L2.IF.PDPT_NETO', f'c={c}', t, NETC[(t, c)])
            m = MUKA[(t, c)]
            m['tagih'] = NK[(t, c)] - (0 if 'dasar piutang lupa tiket di muka' in M else m['aku'])
            m['ppn'] = NK[(t, c)] - m['aku'] + (0 if 'PPN keluaran lupa tiket di muka diterima' in M else m['terima'])
            put('L2.IF.DASAR_PIUTANG', f'c={c}', t, m['tagih']); put('L2.IF.DASAR_PPN', f'c={c}', t, m['ppn'])
    # makanan, energi, jam (K-23..K-28)
    B5, EN = {}, {}
    for m in M5:
        pm = {t: sum(sum(VQ[(t, q, c)] for c in C) * X('PAKAI_MAKANAN_TAMBAHAN', t, q=q, m=m) for q in Q5) for t in T}
        su, sv = sa('L2.E5.STOK_UNIT', m=m), sa('L2.E5.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            hrg = X('HARGA_MAKANAN', t, m=m) * (1 + SKB[t]); tg = pm[nxt(i)] * X('STOK_MAKANAN', t, m=m) / DAYS[t]
            beli = max(F(0), pm[t] + tg - su); avg = dv(sv + beli * hrg, su + beli); su = su + beli - pm[t]; sv = sv + beli * hrg - pm[t] * avg
            B5[(t, m)] = dict(brp=beli * hrg, avg=avg, sv=sv, hx=hrg if 'bahan dinilai harga beli' in M else avg)
            for nm, x in (('PAKAI_M', pm[t]), ('STOK_TARGET', tg), ('BELI_UNIT', beli), ('STOK_UNIT', su), ('BELI_RP', beli * hrg), ('HARGA_RATA', avg), ('PAKAI_RP', pm[t] * avg), ('SALDO_BAHAN', sv)): put('L2.E5.' + nm, f'm={m}', t, x)
    for t in T:
        for q in Q5:
            bm = {m: sum(VQ[(t, q, c)] for c in C) * X('PAKAI_MAKANAN_TAMBAHAN', t, q=q, m=m) * B5[(t, m)]['hx'] for m in M5}; h_ = sum(bm.values())
            for m in M5: put('L2.E5.BIAYA_BAHAN_Q', f'q={q}|m={m}', t, bm[m])
            EN[(t, 'q', q)] = h_; put('L2.E5.HPP_Q', f'q={q}', t, h_)
        for y in T5:
            en = TJ[(t, y)] * sum(v('L2.E5.ENERGI_UNIT', t, t=y, j=j) * v('L2.E5.HARGA_ENERGI', t, j=j) for j in J5) * (1 if 'listrik langsung lupa indeks inflasi' in M else IINF[t]) * (1 + SKE[t])
            EN[(t, y)] = dict(en=en, jo=TJ[(t, y)] * v('L2.E5.JAM_ORANG_UNIT', t, t=y), ja=TJ[(t, y)] * v('L2.E5.JAM_ALAT_UNIT', t, t=y))
            for nm, x in (('ENERGI_T', en), ('JAM_ORANG_T', EN[(t, y)]['jo']), ('JAM_MESIN_T', EN[(t, y)]['ja']), ('VOL_OUTPUT_T', TJ[(t, y)]), ('LUAS_T', KP[(t, y)]['luas'])): put('L2.E5.' + nm, f't={y}', t, x)

    # ================ E6 armada (K-110..K-128)
    FL, OP, BO, INV = {}, {}, {}, {}
    ua = {w: sa('L2.E6.UNIT_AKHIR', v=w) for w in V}
    for t in T:
        for w in V:
            beli = X('UNIT_BARU', t, v=w); sedia = ua[w] + (beli if 'unit baru langsung tersedia' in M else 0); ua[w] += beli
            hs = HK[t] + X('HARI_LIBUR_ARMADA', t, v=w) - X('WAKTU_SIAP_ARMADA', t, v=w)
            awak = sedia * X('AWAK_PER_UNIT', t, v=w)
            vol = {c: X('JADWAL_PERJALANAN', t, v=w, c=c) * (1 + SKV[t]) for c in C}; muat = sum(vol[c] * X('JARAK_PERJALANAN', t, v=w, c=c) for c in C)
            kp = X('POSISI_KOSONG_PCT', t, v=w); tot = muat * (1 + kp) if 'km kosong sebagai tambahan persen' in M else dv(muat, 1 - kp)
            std = {m: X('KONSUMSI_BAHAN_BAKAR' if m == 'bahan bakar' else 'KONSUMSI_KOMPONEN', t, v=w) for m in M_}
            pakai = {m: tot * std[m] * (1 + v('L2.E6.SELISIH_PAKAI', t, m=m)) for m in M_}
            FL[(t, w)] = dict(sedia=sedia, hs=hs, uhs=sedia * hs, awak=awak, ohs=awak * hs, vol=vol, n=sum(vol.values())); OP[(t, w)] = dict(tot=tot, pakai=pakai)
            for nm, x in (('UNIT_AKHIR', ua[w]), ('UNIT_TERSEDIA', sedia), ('HARI_SIAP', hs), ('UNIT_HARI_SIAP', sedia * hs), ('HC_V', awak), ('HARI_ORANG', awak * hs),
                          ('JARAK_MUAT', muat), ('JARAK_TOTAL', tot), ('VOL_SENDIRI_V', sum(vol.values()))): put('L2.E6.' + nm, f'v={w}', t, x)
            for c in C: put('L2.E6.VOL_SENDIRI', f'v={w}|c={c}', t, vol[c])
            for m in M_: put('L2.E6.PAKAI', f'v={w}|m={m}', t, pakai[m])
        put('L3.OPS79.PERJALANAN', '', t, sum(FL[(t, w)]['n'] for w in V))
    PM = {(t, m): sum(OP[(t, w)]['pakai'][m] for w in V) for t in T for m in M_}
    for m in M_:
        su, sv = sa('L2.E6.STOK_UNIT', m=m), sa('L2.E6.SALDO_BAHAN', m=m)
        for i, t in enumerate(T):
            pe = v('L2.E6.PORSI_ENERGI', t, m=m)
            dasar = X('HARGA_BAHAN_BAKAR_USD', t) * v('L1.1.KURS', t) if m == 'bahan bakar' else X('HARGA_KOMPONEN', t)
            harga = dasar * (1 + SKB[t] * (1 - pe) + SKE[t] * pe)
            target = PM[(t if 'target stok armada memakai pemakaian bulan itu' in M else nxt(i), m)] * X('STOK_INPUT_ARMADA', t, m=m) / DAYS[t]
            beli = max(F(0), PM[(t, m)] + target - su); brp = beli * harga; avg = dv(sv + brp, su + beli); npk = PM[(t, m)] * avg
            su, sv = su + beli - PM[(t, m)], sv + brp - npk
            INV[(t, m)] = dict(brp=brp, avg=harga if 'beban input dinilai harga beli' in M else avg, ev=sv)
            for nm, x in (('PAKAI_M', PM[(t, m)]), ('HARGA_INPUT', harga), ('STOK_TARGET', target), ('BELI_UNIT', beli), ('STOK_UNIT', su), ('BELI_RP', brp), ('HARGA_RATA', avg), ('PAKAI_RP', npk), ('SALDO_BAHAN', sv)): put('L2.E6.' + nm, f'm={m}', t, x)
    for t in T:
        I = IINF[t]
        for w in V:
            f_ = FL[(t, w)]; km = OP[(t, w)]
            bbm = km['pakai']['bahan bakar'] * INV[(t, 'bahan bakar')]['avg']; awat = km['pakai']['komponen perawatan'] * INV[(t, 'komponen perawatan')]['avg']
            jum = lambda i: sum(f_['vol'][c] * X(i, t, v=w, c=c) for c in C)
            uj, rute = jum('TUNJANGAN_AWAK_PERJALANAN') * I, jum('JASA_PRASARANA_PERJALANAN') * I
            serv = (km['tot'] * X('SERVIS_PER_KM', t, v=w) + f_['sedia'] * X('SERVIS_BULANAN', t, v=w)) * I
            rus = v('L2.E6.DARURAT', t, v=w); pulih = rus * v('L2.E6.KLAIM_PULIH_PCT', t, v=w)
            BO[(t, w)] = dict(bbm=bbm, awat=awat, uj=uj, rute=rute, serv=serv, rus=rus, pulih=pulih, premi=jum('PREMI_AWAK_PERJALANAN'))
            for nm, x in (('BEBAN_BBM', bbm), ('BEBAN_BAHAN_AWAT', awat), ('BEBAN_UJ', uj), ('BEBAN_RUTE', rute), ('BEBAN_SERVIS', serv), ('KLAIM_PULIH', pulih), ('DARURAT', rus)): put('L2.E6.' + nm, f'v={w}', t, x)
        put('L2.E6.KASBON_SALDO', '', t, sum(BO[(t, w)]['uj'] for w in V) * v('L2.E6.HARI_KASBON', t) / DAYS[t])
        kl = sum(BO[(t, w)]['pulih'] for w in V); hk = v('L2.E6.HARI_KLAIM', t); i = T.index(t)         # piutang klaim: bulan itu + sisa bulan lalu
        sisa = F(0) if i == 0 or 'klaim bulan lalu hilang' in M else (sum(BO[(T[i - 1], w)]['pulih'] for w in V)
                                                                      * min(F(1), max(F(0), hk - DAYS[t]) / DAYS[t if 'klaim lalu dibagi hari bulan itu' in M else T[i - 1]]))
        put('L2.E6.PIUTANG_KLAIM', '', t, kl * (hk / DAYS[t] if 'klaim tanpa batas' in M else min(F(1), hk / DAYS[t])) + sisa)
    # docking dan kapal kelolaan (K-128..K-128b)
    DK = {}
    for w in V:
        s0 = s = sis = sa('L2.E6.DOCKING_SALDO', v=w); a0 = a = asis = sa('L2.E6.ASET_UNIT_SALDO', v=w); uk = sa('L2.E6.UNIT_KELOLA', v=w); milik = F(0); ikut = {}
        for t in T:
            byr = X('PERAWATAN_BERAT_BAYAR', t, v=w)
            buka = min(sis, (sis if 'amortisasi docking dari sisa saldo' in M else s0) / X('SISA_UMUR_DOCKING', t, v=w)); sis -= buka
            baru = sum(X('PERAWATAN_BERAT_BAYAR', u, v=w) / X('INTERVAL_PERAWATAN_BERAT', u, v=w) for u in T if mi(u) <= mi(t) < mi(u) + X('INTERVAL_PERAWATAN_BERAT', u, v=w))
            s += byr - buka - baru
            cap = X('UNIT_BARU', t, v=w) * X('HARGA_UNIT_BARU', t, v=w); lp = min(v('L2.E6.UNIT_LEPAS_KELOLA', t, v=w), uk); por = dv(lp, uk); bl = lp * dv(a, uk)
            uk += X('UNIT_BARU', t, v=w) - lp; a0 *= 1 - por; asis *= 1 - por; ikut[t] = por * milik; milik += cap - ikut[t]
            pb = min(asis, a0 / v('L2.E6.UNIT_SISA_UMUR', t, v=w), a - bl); asis -= pb
            umr = lambda u: v('L2.E6.UNIT_SISA_UMUR', u, v=w) if 'kapal baru memakai sisa umur' in M else X('UMUR_UNIT_BARU', u, v=w)
            hpr = lambda u: X('UNIT_BARU', u, v=w) * X('HARGA_UNIT_BARU', u, v=w) - ikut[u]
            dsb = lambda u: sum(hpr(z) for z in T if mi(z) <= mi(u)) if 'dasar kapal baru kumulatif' in M else hpr(u)
            pn = sum(dv(dsb(u), umr(u)) for u in T if mi(u) <= mi(t) < mi(u) + umr(u))
            pn = max(F(0), min(pn, a + cap - bl - pb)); a += cap - pb - pn - bl
            DK[(t, w)] = dict(bayar=byr, am=buka + baru, saldo=s, cap=cap, peny=pb + pn, buku=a)
            for nm, x in (('DOCKING_AMORT', buka + baru), ('DOCKING_SALDO', s), ('CAPEX_UNIT', cap), ('PENY_UNIT', pb + pn), ('ASET_UNIT_SALDO', a),
                          ('PORSI_LEPAS', por), ('BRUTO_LEPAS', ikut[t]), ('BRUTO_BARU', milik), ('UNIT_BUKA_ASAL', a0), ('UNIT_BUKA_AKHIR', asis), ('UNIT_KELOLA', uk)): put('L2.E6.' + nm, f'v={w}', t, x)

    # ---------------- I, J. aset tetap, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = ATR.get((a, 'L1.11.TUJUAN')) or txt('L1.11.TUJUAN', a=a); umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a)
        tgl = txt('L1.11.TGL', a=a); siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
        harga, akum, adp = v('L1.11.HARGA_AWAL', a=a), v('L1.11.AKUM_AWAL', a=a), F(0)
        for t in T:
            d = dict(capex=v('L1.11.CAPEX', t, a=a), peny=F(0), hasil=F(0), laba=F(0), tuj=tuj)
            adp += d['capex']
            if siap == t: harga += adp; adp = F(0)
            if lepas == t:
                d['hasil'] = v('L1.11.HASIL_JUAL', t, a=a); d['laba'] = d['hasil'] - (harga - akum); harga, akum = F(0), F(0)
            else:
                st0 = tgl or siap
                if harga and st0 and mi(st0) <= mi(t) < mi(st0) + umur:
                    d['peny'] = (harga - sisa) / umur; akum += d['peny']
            d.update(h=harga, ak=akum, adp=adp); FA[t][a] = d
            for nm, x in (('PENY', d['peny']), ('HARGA', harga), ('AKUM', akum), ('ADP', adp), ('LABA_JUAL', d['laba']), ('NILAI_BUKU', harga - akum)):
                put('L1.11.' + nm, f'a={a}', t, x)
    LS = {}
    for l in L_:
        tuj = ATR.get((l, 'L1.12.TUJUAN_SEWA')) or txt('L1.12.TUJUAN_SEWA', l=l); mulai = txt('L1.12.MULAI_SEWA', l=l); masa = v('L1.12.MASA_SEWA', l=l)
        rs = v('L1.12.DISKONTO', l=l) / 12
        liab, rou, pv = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l), F(0)
        for t in T:
            bayar = v('L1.12.BAYAR_SEWA', t, l=l); peny = F(0); tambah = F(0)
            if t == mulai:
                pv = bayar * (1 - (1 + rs) ** (-int(masa))) / rs * (1 + rs); tambah = pv
            if mulai and mi(mulai) < mi(T[0]): pv = bayar * (1 - (1 + rs) ** (-int(masa))) / rs * (1 + rs)
            bunga = liab * rs
            liab = liab + tambah + bunga - bayar
            if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa: peny = pv / masa
            rou = rou + tambah - peny
            LS[(t, l)] = dict(tuj=tuj, bunga=bunga, bayar=bayar, peny=peny, liab=liab, rou=rou, pokok=bayar - bunga)
            for nm, x in (('PENY_ROU', peny), ('BUNGA_SEWA', bunga), ('LIAB_SEWA', liab), ('ROU', rou)):
                put('L1.12.' + nm, f'l={l}', t, x)
    PP = {}
    pre = sa('L1.12.PREPAID_SALDO'); masa = v('L1.12.MASA_MANFAAT')
    pemb = v('L1.12.SISA_MASA_AWAL') if not kosong('L1.12.SISA_MASA_AWAL') else masa
    sisa_aw = pre; cic = pre / pemb if pemb else F(0)
    for t in T:
        am_aw = min(sisa_aw, cic); sisa_aw -= am_aw
        am = am_aw + sum(v('L1.12.PREPAID_BAYAR', tb) / masa for tb in T if v('L1.12.PREPAID_BAYAR', tb) and mi(tb) <= mi(t) < mi(tb) + masa)
        bayar = v('L1.12.PREPAID_BAYAR', t); pre = pre + bayar - am
        PP[t] = dict(amort=am, bayar=bayar, akhir=pre); put('L1.12.PREPAID_AMORT', '', t, am); put('L1.12.PREPAID_SALDO', '', t, pre)
    def peny_tuj(t, u):
        return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + sum(LS[(t, l)]['peny'] for l in L_ if LS[(t, l)]['tuj'] == u)

    # ---------------- H. SDM (K-50..K-58)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:])
        uvar = sum(BO[(t, w)]['premi'] for w in V) * IUPAH[t] * (1 + SKU[t])      # E5 berbasis BULANAN: nol
        put('L2.E6.UPAH_VARIABEL', '', t, uvar); put('L2.E5.UPAH_VARIABEL', '', t, F(0)); put('L2.IF.UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hc = v('L1.9.HC_DASAR', t, k=k) + v('L1.9.HC_KHUSUS', t, k=k)
            dasar = (v('L1.9.GAJI_POKOK', t, k=k) + v('L1.9.TUNJANGAN', t, k=k)) * IUPAH[t] * (1 + SKU[t])
            gaji = hc * dasar * (1 + v('L1.9.LEMBUR_PCT', t, k=k))
            uh = uvar if k == 'LANGSUNG' else F(0)
            thr = hc * dasar * v('L1.9.FAKTOR_THR', t, k=k) / 12; bon = hc * dasar * v('L1.9.FAKTOR_BONUS', t, k=k) / 12
            def mb(x, bid):
                b = v(bid, t); return min(x, b) if b else x
            kes = hc * mb(dasar, 'L1.9.BATAS_KES') * v('L1.9.TARIF_KES', t); jht = hc * mb(dasar, 'L1.9.BATAS_JHT') * v('L1.9.TARIF_JHT', t)
            jkk = hc * mb(dasar, 'L1.9.BATAS_JKK') * v('L1.9.TARIF_JKK', t); jkm = hc * mb(dasar, 'L1.9.BATAS_JKM') * v('L1.9.TARIF_JKM', t)
            jp = hc * mb(dasar, 'L1.9.BATAS_JP') * v('L1.9.TARIF_JP', t)
            bpjs = kes + jht + jkk + jkm + jp
            thr_bayar = thr_b[k] + thr if nm_ == int(v('L1.9.BULAN_THR', t)) else F(0); thr_b[k] += thr - thr_bayar
            bon_bayar = bon_b[k] + bon if nm_ == int(v('L1.9.BULAN_BONUS', t)) else F(0); bon_b[k] += bon - bon_bayar
            tot = gaji + uh + thr + bon + bpjs
            ug = (gaji + uh) * v('L1.9.HARI_BAYAR_GAJI', t) / DAYS[t]; ub = bpjs * v('L1.9.HARI_BAYAR_BPJS', t) / DAYS[t]
            SD[t][k] = dict(gaji=gaji, uh=uh, thr=thr, bon=bon, kes=kes, jht=jht, jkk=jkk, jkm=jkm, jp=jp, tot=tot, ug=ug, ub=ub,
                            thr_ak=thr_b[k], bon_ak=bon_b[k])
            for nm, x in (('GAJI_BULANAN', gaji), ('UPAH_HARIAN', uh), ('THR', thr), ('BONUS', bon), ('KES', kes), ('JHT', jht), ('JKK', jkk),
                          ('JKM', jkm), ('JP', jp), ('BIAYA_SDM', tot), ('UTANG_GAJI', ug), ('UTANG_BPJS', ub), ('UTANG_THR', thr_b[k]),
                          ('UTANG_BONUS', bon_b[k]), ('BAYAR_THR', thr_bayar), ('BAYAR_BONUS', bon_bayar), ('DASAR_UPAH', dasar), ('HC', hc)):
                put('L1.9.' + nm, f'k={k}', t, x)

    # ---------------- E. pool, alokasi, beban pokok kedua engine
    CO = {}
    B5S = ['jo', 'jo', 'ja', 'ja', 'vol', 'ja', 'luas', 'luas', 'vol', 'ja']; B6S = ['o', 'o', 'u', 'u', 'u', 'u', 'u', 'u', 'o']
    for t in T:
        I = IINF[t]
        umum = [SD[t]['TIDAK_LANGSUNG']['tot'], SD[t]['STAF_PABRIK']['tot'], peny_tuj(t, 'PABRIK')]; Lg = SD[t]['LANGSUNG']['tot']
        put('L2.IF.SDM_DISERAP', '', t, (PB5 + PB6) * (Lg + sum(umum)))
        # --- E5
        d5 = lambda n: v('L2.E5.POOL_' + n, t) * I
        ja = sum(EN[(t, y)]['ja'] for y in T5); jo = sum(EN[(t, y)]['jo'] for y in T5); vo = sum(TJ[(t, y)] for y in T5)
        das = [d5('LISTRIK_DASAR') * (1 + SKE[t]), d5('AIR_DASAR'), d5('PEML_ALAT_DASAR'), d5('PEML_BANG_DASAR'), d5('KEBERSIHAN_DASAR'), d5('MUTU_DASAR'), d5('ASURANSI_DASAR')]
        gl, ga, gp = d5('LISTRIK_TARIF') * ja * (1 + SKE[t]), d5('AIR_TARIF') * (ja if 'tarif air dikali jam alat' in M else vo), d5('PEML_ALAT_TARIF') * ja
        nil = [x * PB5 for x in umum] + das
        var = [nil[j] * v('L2.E5.POOL_VAR_PCT', t, g=G5[j]) for j in range(10)]; tet = [a - b for a, b in zip(nil, var)]
        ok = R[('L2.E5.OKUPANSI_TOTAL', '')][t]; fs = min(F(1), ok / X('UTIL_NORMAL', t)); idle5 = sum(tet) * (1 - fs)
        bas = {'jo': {y: EN[(t, y)]['jo'] for y in T5}, 'ja': {y: EN[(t, y)]['ja'] for y in T5}, 'vol': {y: TJ[(t, y)] for y in T5}, 'luas': {y: KP[(t, y)]['luas'] for y in T5}}
        hpp5 = idle5 + sum(EN[(t, 'q', q)] for q in Q5) + KL[t]['tamb']
        for y in T5:
            up = Lg * PB5 * EN[(t, y)]['jo'] / jo; ger = dv((gl + gp) * EN[(t, y)]['ja'], ja) + dv(ga * TJ[(t, y)], vo)
            ov = sum(dv((var[j] + tet[j] * fs) * bas[B5S[j]][y], sum(bas[B5S[j]].values())) for j in range(10)) + ger
            hp = up + EN[(t, y)]['en'] + ov; hpp5 += hp
            for nm, x in (('UPAH_T', up), ('OVH_GERAK', ger), ('OVH_T', ov), ('HPP_T', hp)): put('L2.E5.' + nm, f't={y}', t, x)
        tun5 = sum(das) + gl + ga + gp; ot5 = tun5 + sum(EN[(t, y)]['en'] for y in T5)
        for nm, x in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_LISTRIK', das[0] + gl), ('POOL_AIR', das[1] + ga), ('POOL_PEML_ALAT', das[2] + gp), ('POOL_PEML_BANG', das[3]),
                      ('POOL_KEBERSIHAN', das[4]), ('POOL_MUTU', das[5]), ('POOL_ASURANSI', das[6]), ('POOL_TUNAI', tun5), ('FAKTOR_SERAP', fs), ('IDLE', idle5), ('IF_HPP', hpp5), ('IF_OVH_TUNAI', ot5)): put('L2.E5.' + nm, '', t, x)
        # --- E6
        U = sum(FL[(t, w)]['uhs'] for w in V); hj = {w: dv(FL[(t, w)]['n'], X('PERJALANAN_PER_HARI_SIAP', t, v=w)) for w in V}
        asur = sum(FL[(t, w)]['sedia'] * X('ASURANSI_ARMADA', t, v=w) for w in V) / (1 if 'asuransi armada setahun' in M else 12) * I
        izin, bpok, tele = X('IZIN_KELAIKAN', t) * I, X('HANGAR_BENGKEL', t) * I, X('SISTEM_OPERASI', t) * I
        d6 = lambda n: v('L2.E6.POOL_' + n, t) * I
        upok, uger, rt = d6('UTILITAS_DASAR') * (1 + SKE[t]), d6('UTILITAS_TARIF') * U * (1 + SKE[t]), d6('RT_DASAR')
        bger = d6('BENGKEL_TARIF') * (sum(hj.values()) if 'tarif bengkel dikali unit-hari terpakai' in M else U)
        um6 = [x * PB6 for x in umum]
        if 'penyusutan hak guna di armada lupa porsi' in M:
            rou = sum(LS[(t, l)]['peny'] for l in L_); um6[2] = (umum[2] - rou) * PB6 + rou
        nil = um6 + [asur, izin, bpok, tele, upok, rt]; tun6 = asur + izin + bpok + bger + tele + upok + uger + rt
        var = [nil[j] * v('L2.E6.POOL_VAR_PCT', t, g=G[j]) for j in range(9)]; tet = [a - b for a, b in zip(nil, var)]
        util = dv(sum(hj.values()), U); fs = min(F(1), util / X('KAP_NORMAL_ARMADA', t)); idle6 = sum(tet) * (1 - fs); hpp6 = idle6
        bas = {'o': {w: FL[(t, w)]['ohs'] for w in V}, 'u': {w: FL[(t, w)]['uhs'] for w in V}}; aw = sum(FL[(t, w)]['awak'] for w in V)
        for w in V:
            up = Lg * (1 if 'upah awak lupa porsi bersama' in M else PB6) * FL[(t, w)]['awak'] / aw; ger = dv((bger + uger) * FL[(t, w)]['uhs'], U)
            ov = sum(dv((var[j] + tet[j] * fs) * bas[B6S[j]][w], sum(bas[B6S[j]].values())) for j in range(9)) + ger; b = BO[(t, w)]
            hp = up + b['bbm'] + b['awat'] + b['serv'] + b['rus'] + b['uj'] + b['rute'] + DK[(t, w)]['am'] + DK[(t, w)]['peny'] + ov; hpp6 += hp
            for nm, x in (('UPAH_ARMADA', up), ('OVH_GERAK', ger), ('OVH_ARMADA', ov), ('HPP', hp), ('HARI_JALAN', hj[w])): put('L2.E6.' + nm, f'v={w}', t, x)
        ot6 = tun6 + sum(BO[(t, w)][k] for w in V for k in (('serv', 'rus') + (() if 'overhead tunai lupa jasa prasarana' in M else ('rute',)) + (('uj',) if 'uang jalan di overhead tunai' in M else ())))
        for nm, x in (('POOL_SDM_TL', nil[0]), ('POOL_STAF', nil[1]), ('POOL_PENY', nil[2]), ('POOL_ASURANSI', asur), ('POOL_IZIN', izin), ('POOL_BENGKEL', bpok + bger), ('POOL_TELEMATIKA', tele), ('POOL_UTILITAS', upok + uger),
                      ('POOL_RT', rt), ('POOL_TUNAI', tun6), ('UTIL_ARMADA', util), ('FAKTOR_SERAP', fs), ('IDLE', idle6), ('IF_HPP', hpp6), ('IF_OVH_TUNAI', ot6)): put('L2.E6.' + nm, '', t, x)
        # --- gabungan antarmuka
        cap6 = sum(DK[(t, w)]['bayar'] + DK[(t, w)]['cap'] for w in V)
        G_ = dict(hpp=hpp5 + hpp6, tunai=ot5 + ot6, bje=sum(MUKA[(t, c)]['bj'] for c in C), beli=sum(B5[(t, m)]['brp'] for m in M5) + sum(INV[(t, m)]['brp'] for m in M_),
                  pers=sum(B5[(t, m)]['sv'] for m in M5) + sum(INV[(t, m)]['ev'] for m in M_),
                  aol=sum(MUKA[(t, c)]['ak'] for c in C) + KL[t]['piut'] + R[('L2.E6.KASBON_SALDO', '')][t] + R[('L2.E6.PIUTANG_KLAIM', '')][t],
                  lol=sum(MUKA[(t, c)][k] for c in C for k in ('saldo', 'dep', 'pung')) + KL[t]['prov'],
                  pl=sum(MUKA[(t, c)]['hangus'] for c in C) - (0 if 'kompensasi penumpang tidak dibebankan' in M else KL[t]['denda']) + sum(BO[(t, w)]['pulih'] for w in V),
                  keu=KL[t]['akr'], aset=sum(DK[(t, w)]['saldo'] + DK[(t, w)]['buku'] for w in V), capex=cap6, peny=sum(DK[(t, w)]['am'] + DK[(t, w)]['peny'] for w in V),
                  ppnm=(0 if 'PPN masukan lupa kapal dan docking' in M else cap6) + (0 if 'PPN masukan lupa pekerjaan pengembalian' in M else KL[t]['pakai']))
        CO[t] = G_
        for nm, k in (('HPP', 'hpp'), ('OVH_TUNAI', 'tunai'), ('BEBAN_JUAL_ENGINE', 'bje'), ('BELI', 'beli'), ('SALDO_PERSEDIAAN', 'pers'), ('ASET_OPS_LAIN', 'aol'), ('LIAB_OPS_LAIN', 'lol'), ('PL_LAIN', 'pl'),
                      ('BEBAN_KEUANGAN', 'keu'), ('ASET_TETAP_LAIN', 'aset'), ('CAPEX_LAIN', 'capex'), ('PENY_LAIN', 'peny'), ('DASAR_PPN_MASUKAN', 'ppnm')): put('L2.IF.' + nm, '', t, G_[k])
        # --- memo lapis khusus per perjalanan
        S6 = lambda k: sum(BO[(t, w)][k] for w in V); n = sum(FL[(t, w)]['n'] for w in V); pend = sum(NETC[(t, c)] for c in C); am = sum(DK[(t, w)]['am'] for w in V)
        x3 = dict(PENUMPANG_MODEL=dv(TJ[(t, T5[0])], X('JARAK_RATA_PENUMPANG', t)), PDPT_TOTAL=pend, HPP_TOTAL=hpp5 + hpp6, LABA_KOTOR_PER_PERJALANAN=dv(pend - hpp5 - hpp6, n), PDPT_PER_PERJALANAN=dv(pend, n), HPP_PER_PERJALANAN=dv(hpp5 + hpp6, n),
                  BAHAN_BAKAR_PER_PERJALANAN=dv(S6('bbm'), n), PRASARANA_PER_PERJALANAN=dv(S6('rute'), n), AWAK_PER_PERJALANAN=dv(Lg * PB6 + S6('uj'), n), PERAWATAN_PER_PERJALANAN=dv(S6('serv') + S6('awat') + am, n),
                  F_PENYUSUTAN=nil[2] + CO[t]['peny'])
        for k_, x in x3.items(): put('L3.OPS79.' + k_, '', t, x)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    s_ = lambda i, h, L: sum(sa(i, **{h: x}) for x in L)
    mka0 = (s_('L1.14.PIUTANG', 'c', C) - s_('L1.14.CKPN_SALDO', 'c', C) + s_('L2.E5.SALDO_BAHAN', 'm', M5) + s_('L2.E6.SALDO_BAHAN', 'm', M_) + s_('L2.E5.ASET_KONTRAK', 'c', C)
            + s_('L2.E5.SALDO_PIUT_KOMP', 'o', O5) + sa('L2.E6.KASBON_SALDO') + sa('L2.E6.PIUTANG_KLAIM') + sa('L1.14.UM_PEMASOK') + sa('L1.12.PREPAID_SALDO'))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sa('L1.12.AKRUAL') + s_('L2.E5.SALDO_MUKA', 'c', C) + s_('L2.E5.SALDO_DEPOSIT', 'c', C) + s_('L2.E5.SALDO_PUNGUT', 'c', C) + s_('L2.E5.SALDO_PROVISI', 'o', O5)
            + sum(s_('L1.9.UTANG_' + z, 'k', K) for z in ('THR', 'GAJI', 'BPJS', 'BONUS')) + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + sa('L1.12.PROVISI'))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RVF = [f for f in FAS if (ATR.get((f, 'L1.12.JENIS')) or txt('L1.12.JENIS', f=f)) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pend = sum(NETC[(t, c)] for c in C)
        hpp = CO[t]['hpp']
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = F(0); komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = CO[t]['bje']
        piut = {c: MUKA[(t, c)]['tagih'] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A); pl_e = CO[t]['pl']
        lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t) + pl_e
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_) + CO[t]['peny']
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) - v('L1.15.PDPT_BUNGA', t) + CO[t]['keu']; lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = sum(MUKA[(t, c)]['ppn'] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) * TPPN
        beli = CO[t]['beli']
        dlain = gat + CO[t]['tunai'] + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex + CO[t]['ppnm']) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + CO[t]['tunai']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers, aol = CO[t]['pers'], CO[t]['aol']
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + CO[t]['lol'])
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex - CO[t]['capex']
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RVF[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + CO[t]['aset'] + sum(LS[(t, l)]['rou'] for l in L_) + ptg
        liabx = mkl + sum(pinj.values()) + sum(LS[(t, l)]['liab'] for l in L_)
        ek = sa('L1.13.MODAL') + v('L1.13.SETOR_MODAL', t) + sl + aoci
        for nmx, y in (('PENDAPATAN', pend), ('HPP', hpp), ('LABA_KOTOR', pend - hpp), ('BEBAN_JUAL', bj), ('BEBAN_UMUM', bu), ('LAIN', lain),
                       ('EBIT', ebit), ('PENY_TOTAL', peny), ('EBITDA', ebit + peny), ('KEUANGAN', keu), ('LSP', lsp), ('LABA_BERSIH', lb),
                       ('LABA_KOMPREHENSIF', lb + oci), ('KAS', kas), ('MK_ASET', mka), ('MK_LIAB', mkl), ('TOTAL_ASET', aset), ('TOTAL_LIAB', liabx),
                       ('EKUITAS', ek), ('AK_OPERASI', op), ('AK_INVESTASI', inv), ('AK_PENDANAAN_DASAR', fin0), ('AK_PENDANAAN', fin0 + rv),
                       ('ARUS_KAS_BERSIH', op + inv + fin0 + rv)):
            put('L1.15.' + nmx, '', t, y)
        for nmx, y in (('PPH_YTD', py), ('PPH', pph), ('PAJAK_TANGGUHAN', ptb), ('UTANG_PPH', utpph), ('PPN_KELUARAN', ppnk), ('DASAR_BELI_LAIN', dlain),
                       ('PPN_MASUKAN', ppnm), ('SETOR_PPN', setor), ('SALDO_PPN', ppn), ('OCI', oci), ('OCI_UKUR_ULANG', oci), ('OCI_LINDUNG', F(0)),
                       ('PPH_FINAL', F(0)), ('SALDO_PPH_FINAL', F(0)), ('MODAL', sa('L1.13.MODAL') + v('L1.13.SETOR_MODAL', t)), ('AKUM_OCI', aoci), ('SALDO_LABA', sl)):
            put('L1.13.' + nmx, '', t, y)
        for c in C:
            put('L1.14.PIUTANG', f'c={c}', t, piut[c]); put('L1.14.CKPN_SALDO', f'c={c}', t, ckpn[c])
            put('L1.8.KOMISI', f'c={c}', t, NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c)); put('L1.8.KIRIM', f'c={c}', t, F(0))
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov), ('KAS_SEBELUM_REVOLVER', pre)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu); put('L1.18.ALOKASI_DITERIMA', '', t, bers)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    return R


# ---------------- TB menurut bagian O.2
def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    def icum(i, sg, t, **kw): return sg * sum(v(i, u, **kw) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {
        'PENJUALAN': [('L2.E5.PDPT_KOTOR', -1)], 'POTONGAN': [('L2.E5.DISKON', 1)], 'K5_PDPT_LAYANAN': [('L2.E5.PDPT_LAYANAN', -1)], 'K17_PDPT_KOMPENSASI': [('L3.OPS79.KLAIM_KOMPENSASI_PSO', -1)],
        'K17_BEBAN_PEML_PERIODIK': [('L2.E5.TAMBAH_PROVISI', 1)], 'K17_BEBAN_AKRESI_PROVISI': [('L2.E5.AKRESI_PROVISI', 1)], 'K17_BEBAN_DENDA': [('L2.E5.BEBAN_DENDA', 1)], 'ENERGI': [('L2.E5.ENERGI_T', 1)], 'HPP': [('L2.E5.BIAYA_BAHAN_Q', 1)],
        'JUAL_KHUSUS': [('L3.OPS79.BEBAN_PENJUALAN_KANAL', 1)], 'IDLE': [('L2.E5.IDLE', 1), ('L2.E6.IDLE', 1)], 'ARM_PDPT_KLAIM': [('L2.E6.KLAIM_PULIH', -1)],
        'ARM_AMORT_DOCKING': [('L2.E6.DOCKING_AMORT', 1)], 'ARM_PENY_UNIT': [('L2.E6.PENY_UNIT', 1)],
        'ARM_BBM': [('L2.E6.BEBAN_BBM', 1)], 'ARM_BAHAN_AWAT': [('L2.E6.BEBAN_BAHAN_AWAT', 1)], 'ARM_SERVIS': [('L2.E6.BEBAN_SERVIS', 1)], 'ARM_DARURAT': [('L2.E6.DARURAT', 1)], 'ARM_UJ': [('L2.E6.BEBAN_UJ', 1)], 'ARM_RUTE': [('L2.E6.BEBAN_RUTE', 1)],
        'K5_OPS_LISTRIK': [('L2.E5.POOL_LISTRIK', 1)],
        'K5_OPS_AIR': [('L2.E5.POOL_AIR', 1)],
        'K5_OPS_PEML_ALAT': [('L2.E5.POOL_PEML_ALAT', 1)],
        'K5_OPS_PEML_BANG': [('L2.E5.POOL_PEML_BANG', 1)],
        'K5_OPS_KEBERSIHAN': [('L2.E5.POOL_KEBERSIHAN', 1)],
        'K5_OPS_MUTU': [('L2.E5.POOL_MUTU', 1)],
        'K5_OPS_ASURANSI': [('L2.E5.POOL_ASURANSI', 1)],
        'OVH_ARM_ASURANSI': [('L2.E6.POOL_ASURANSI', 1)],
        'OVH_ARM_IZIN': [('L2.E6.POOL_IZIN', 1)],
        'OVH_ARM_BENGKEL': [('L2.E6.POOL_BENGKEL', 1)],
        'OVH_ARM_TELEMATIKA': [('L2.E6.POOL_TELEMATIKA', 1)],
        'OVH_ARM_UTILITAS': [('L2.E6.POOL_UTILITAS', 1)],
        'OVH_ARM_RT': [('L2.E6.POOL_RT', 1)],
        'PROMOSI': [('L1.8.PROMOSI', 1)], 'KOMISI': [('L1.8.KOMISI', 1)], 'KIRIM': [('L1.8.KIRIM', 1)],
        'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)],
        'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)], 'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)],
    }
    for g in GA: LR['GA_' + g] = [('L1.10.' + g, 1)]
    INPUT_LR = {'IMBALAN': ('L1.9.IMBALAN_KERJA', 1), 'LAIN_LAIN': ('L1.15.LAIN_LAIN', -1), 'PDPT_BUNGA': ('L1.15.PDPT_BUNGA', -1),
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items(): out[(ak, t)] = icum(i, sg, t)
        out[('LAIN_LAIN', t)] -= cum('L2.E5.PDPT_DEPOSIT', t)      # uang jaminan hangus ikut akun ini
        out[('LISTING', t)] = sum(icum('L1.8.LISTING', 1, t, c=c) for c in C)
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1),
               'ARM_PERS_OPS': ('L2.E6.SALDO_BAHAN', 1), 'ARM_UM_OPS': ('L2.E6.KASBON_SALDO', 1), 'ARM_PIUTANG_KLAIM': ('L2.E6.PIUTANG_KLAIM', 1),
               'PERS_BAHAN': ('L2.E5.SALDO_BAHAN', 1), 'K5_ASET_KONTRAK': ('L2.E5.ASET_KONTRAK', 1), 'K5_JAMINAN': ('L2.E5.SALDO_DEPOSIT', -1), 'K5_UTANG_PUNGUT': ('L2.E5.SALDO_PUNGUT', -1),
               'K17_PROVISI_PEML': ('L2.E5.SALDO_PROVISI', -1), 'K17_PIUT_KOMPENSASI': ('L2.E5.SALDO_PIUT_KOMP', 1), 'ARM_ASET_UNIT': ('L2.E6.ASET_UNIT_SALDO', 1), 'ARM_DOCKING': ('L2.E6.DOCKING_SALDO', 1),
               'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('UM_JUAL', t)] = -tot('L2.E5.SALDO_MUKA', t)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-79/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-79/tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(1e-6, 1e-11 * abs(float(b)))
    except (TypeError, ValueError): return False


if __name__ == '__main__':
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key); n += 1
            if m is None: print('TIDAK ADA DI MESIN', i, ix, t); bad += 1; continue
            if m == '' and x == 0: continue
            if not sama(m, x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'baris: {n} sel dibanding, {bad} beda')
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    okl = sum(1 for i in pl for t in T if sama(H.get((i, '', t)), R.get((i, ''), {}).get(t)))
    print(f'POS-LAPORAN: {okl} dari {len(pl) * len(T)} cocok; tanpa hitung tangan:', [i for i in pl if (i, '') not in R])
    try: pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
    except FileNotFoundError: pr = []
    nr = okr = 0
    for i in pr:
        ks = [k for k in R if k[0] == i]
        if not ks: print('pos rinci tanpa hitung tangan:', i); continue
        for k in ks:
            for t in T:
                nr += 1; okr += sama(H.get((i, '|'.join(sorted(y for y in k[1].split('|') if y)), t)), R[k].get(t))
    print(f'POS-RINCI: {len(pr)} pos, {okr} dari {nr} sel cocok')
    TB = tb(R); nt = bt = 0
    akun_m = {a for a, _ in TBm}
    for (ak, t), m in TBm.items():
        nt += 1
        x = TB.get((ak, t), F(0))
        if not sama(m, x):
            bt += 1; print('TB BEDA', ak, t, 'tangan', float(x), 'mesin', m)
    print(f'TB: {nt} sel ({len(akun_m)} akun x {len(T)}), {bt} beda; akun tangan bukan di mesin:', sorted({a for a, _ in TB} - akun_m))
