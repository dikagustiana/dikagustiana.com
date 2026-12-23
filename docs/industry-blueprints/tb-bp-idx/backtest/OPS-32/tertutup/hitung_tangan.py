"""Hitung tangan OPS-32 menurut KEBIJAKAN.md (penulis kebijakan), untuk memeriksa kalimat sendiri terhadap keluaran mesin
/tmp/s7/f/OPS-32 (dibuat mandor). Mesin hitung TIDAK dijalankan. Kerangka E1 + lapis umum dari OPS-30/tertutup/hitung_tangan.py
(registry L1, L2-E1, L2-IF identik); blok B (toko, jasa, garansi, metode bayar), D (NRV model lama, price protection), K-18, dan memo
lapis khusus ditulis ulang untuk OPS-32. Semua angka dibaca dari masukan/. hitung(M) menerima himpunan nama mutasi (bukti_mutasi.py)."""
import csv, sys
from fractions import Fraction as F

D = '/home/claude/backtest/OPS-32/'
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
P, C, R_, S, G, V = (ANG[(x, 'E1')] for x in 'pcrsgv')
K, A, L_, FAS, DEPT = ANG[('k', 'L1')], ANG[('a', 'L1')], ANG[('l', 'L1')], ANG[('f', 'L1')], ANG[('d', 'L1')]


def pidx(s):
    if not s: return frozenset()
    return frozenset(tuple(x.split('=', 1)) for x in s.split('|'))


ISI = {}
for r in csv.DictReader(open(MAS + '/isian.csv', encoding='utf-8')):
    ISI.setdefault(r['id'], {}).setdefault(pidx(r['indeks']), {})[r['periode']] = r['nilai']


def raw(id_, t='*', **ix):
    d = ISI.get(id_, {}).get(frozenset(ix.items()))
    if d is None: return None
    return d[t] if t in d else d.get('*')


def v(id_, t='*', **ix):
    x = raw(id_, t, **ix)
    return F(0) if x in (None, '') else F(x)


def txt(id_, t='*', **ix): return raw(id_, t, **ix) or ''


SA = {(r['id'], pidx(r['indeks'])): F(r['nilai']) for r in csv.DictReader(open(MAS + '/saldo_awal.csv', encoding='utf-8'))}
def sa(id_, **ix): return SA.get((id_, frozenset(ix.items())), F(0))
def mi(ym): y, m = ym.split('-'); return int(y) * 12 + int(m) - 1
def nxt(i): return T[i + 1] if i + 1 < len(T) else T[i]          # K-03


# basis alokasi pool (K-29), urutan sesuai anggota g
BASIS_POOL = ['jam orang', 'jam orang', 'jam alat', 'jam alat', 'jam alat', 'jam alat', 'luas', 'luas', 'unit terjual', 'luas']
POOL_DASAR_ID = [None, None, None, 'L2.E1.POOL_LISTRIK_DASAR', 'L2.E1.POOL_AIR_DASAR', 'L2.E1.POOL_PEML_ALAT_DASAR',
                 'L2.E1.POOL_PEML_BANG_DASAR', 'L2.E1.POOL_KEAMANAN_DASAR', 'L2.E1.POOL_MUTU_DASAR', 'L2.E1.POOL_ASURANSI_STOK_DASAR']
TARIF_ID = {3: 'L2.E1.POOL_LISTRIK_TARIF', 4: 'L2.E1.POOL_AIR_TARIF', 5: 'L2.E1.POOL_PEML_ALAT_TARIF'}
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
    PB = v('L2.E1.PORSI_BERSAMA')
    for t in T:
        put('L1.1.HARI_KERJA', '', t, HK[t]); put('L1.1.IDX_INFL', '', t, IINF[t]); put('L1.1.IDX_UPAH', '', t, IUPAH[t])

    # ---------------- B. penjualan (K-10..K-14), lapis khusus toko
    REV = {}
    L3x = 'L3.OPS32.'
    TOKO = {t: v(L3x + 'JUMLAH_TOKO', t) for t in T}
    for t in T:
        for c in C:
            for p in P:
                pesan = v(L3x + 'UNIT_PER_TOKO_MODEL', t, p=p, c=c) * (TOKO[t] if 'permintaan tanpa jumlah toko' not in M else 1)
                pem = v('L2.E1.PEMENUHAN', t, p=p, c=c)
                vol0 = pesan * pem
                vol = vol0 * (1 + SKV[t])
                h = v(L3x + 'HARGA_DAFTAR', t, p=p, c=c) * (1 + SKH[t])
                kot = vol * h
                pot = kot * v(L3x + 'DISKON_PELANGGAN', t, p=p, c=c)
                promo = (kot - pot) * v('L2.E1.PROMO_PCT', t, p=p, c=c)
                if 'promo dari pendapatan kotor' in M: promo = kot * v('L2.E1.PROMO_PCT', t, p=p, c=c)
                rp = v('L2.E1.RETUR_PCT', t, p=p, c=c)
                ret = (kot - pot - promo) * rp
                if 'retur dari pendapatan kotor' in M: ret = kot * rp
                neto = kot - pot - promo - ret
                hil = (pesan - vol0) * h
                REV[(t, p, c)] = dict(vol=vol, h=h, kot=kot, pot=pot, promo=promo, ret=ret, neto=neto, uret=vol * rp, pesan=pesan, pem=pem, hil=hil)
                ix = f'p={p}|c={c}'
                for nm, x in (('VOL_PESAN', pesan), ('VOL_JUAL', vol0), ('VOL_JUAL_BP', vol), ('HARGA_BP', h), ('PDPT_KOTOR', kot), ('DISKON', pot),
                              ('PROMO', promo), ('RETUR', ret), ('PDPT_NETO', neto)):
                    put('L2.E1.' + nm, ix, t, x)
                put(L3x + 'UNIT_PESAN_MODEL', ix, t, pesan)
    JUAL = {(t, p): sum(REV[(t, p, c)]['vol'] for c in C) for t in T for p in P}
    URET = {(t, p): sum(REV[(t, p, c)]['uret'] for c in C) for t in T for p in P}
    UKAN = {(t, c): sum(REV[(t, p, c)]['vol'] for p in P) for t in T for c in C}
    NETC = {(t, c): sum(REV[(t, p, c)]['neto'] for p in P) for t in T for c in C}
    NETP = {(t, p): sum(REV[(t, p, c)]['neto'] for c in C) for t in T for p in P}
    for t in T:
        tot_neto = sum(NETC[(t, c)] for c in C)
        for p in P:
            put('L2.E1.VOL_JUAL_P', f'p={p}', t, JUAL[(t, p)]); put('L2.E1.UNIT_RETUR', f'p={p}', t, URET[(t, p)])
            hn = NETP[(t, p)] / JUAL[(t, p)] if JUAL[(t, p)] else F(0)
            put('L2.E1.HARGA_NETO', f'p={p}', t, hn); put(L3x + 'HARGA_NETO_UNIT', f'p={p}', t, hn)
            put('L2.E1.PDPT_HILANG', f'p={p}', t, sum(REV[(t, p, c)]['hil'] for c in C))
            put(L3x + 'LAJU_JUAL_HARI', f'p={p}', t, JUAL[(t, p)] / DAYS[t])
            put(L3x + 'VOLUME_PER_TOKO', f'p={p}', t, JUAL[(t, p)] / TOKO[t] if TOKO[t] else F(0))
        for c in C:
            put('L2.E1.UNIT_KANAL', f'c={c}', t, UKAN[(t, c)]); put('L2.E1.IF_PDPT_NETO', f'c={c}', t, NETC[(t, c)])
            put(L3x + 'PORSI_KANAL', f'c={c}', t, NETC[(t, c)] / tot_neto if tot_neto else F(0))
            put(L3x + 'VOL_TEREALISASI', f'c={c}', t, UKAN[(t, c)])
        put(L3x + 'PENDAPATAN_NETO', '', t, tot_neto)

    # ---------------- jasa pendukung dan garansi (K-14a, K-14b)
    JS, GAR = {}, {}
    for t in T:
        ju = sum(JUAL[(t, p)] for p in P)
        if 'volume jasa dari unit dipesan' in M: ju = sum(REV[(t, p, c)]['pesan'] for p in P for c in C)
        for w in V:
            vj = v(L3x + 'ATTACH_RATE', t, v=w) * ju
            pj = vj * v(L3x + 'TARIF_PAKET', t, v=w) * (1 + SKH[t])
            hj = vj * v(L3x + 'SUKU_CADANG_UNIT', t, v=w) * IINF[t]
            if 'suku cadang lupa indeks inflasi' in M: hj = vj * v(L3x + 'SUKU_CADANG_UNIT', t, v=w)
            JS[(t, w)] = dict(vol=vj, pdpt=pj, hpp=hj)
            ix = f'v={w}'
            for nm, x in (('VOL_JASA', vj), ('PDPT_JASA', pj), ('HPP_JASA', hj), ('TARIF_JASA', v(L3x + 'TARIF_PAKET', t, v=w)),
                          ('BIAYA_JASA_UNIT', v(L3x + 'SUKU_CADANG_UNIT', t, v=w))):
                put('L2.E1.' + nm, ix, t, x)
            put(L3x + 'VOL_PAKET', ix, t, vj); put(L3x + 'BIAYA_PAKET', ix, t, v(L3x + 'SUKU_CADANG_UNIT', t, v=w))
        jt = sum(JS[(t, w)]['vol'] * v(L3x + 'JAM_TEKNISI', t, v=w) for w in V)
        jb = v(L3x + 'JAM_TEKNISI_BULAN', t)
        hct = jt / jb if jb else F(0)
        if 'hc teknisi tanpa volume jasa' in M: hct = sum(v(L3x + 'JAM_TEKNISI', t, v=w) for w in V) / jb
        JS[t] = dict(jt=jt, hc=hct)
        put(L3x + 'HC_TEKNISI', '', t, hct)
        put(L3x + 'PENDAPATAN_JASA', '', t, sum(JS[(t, w)]['pdpt'] for w in V)); put('L2.E1.IF_PDPT_SAMPINGAN', '', t, sum(JS[(t, w)]['pdpt'] for w in V))
        for p in P:
            g = v(L3x + 'UNIT_SERVIS_GARANSI', t, p=p) * v(L3x + 'KIRIM_SERVIS_UNIT', t, p=p)
            gp = g / NETP[(t, p)]
            bg = NETP[(t, p)] * gp
            if 'garansi dari pendapatan kotor' in M: bg = sum(REV[(t, p, c)]['kot'] for c in C) * gp
            GAR[(t, p)] = bg
            put('L2.E1.GARANSI_PCT', f'p={p}', t, gp); put(L3x + 'GARANSI_DARI_SERVIS', f'p={p}', t, gp)
            put('L2.E1.BEBAN_GARANSI', f'p={p}', t, bg)
            put(L3x + 'BIAYA_GARANSI_UNIT', f'p={p}', t, bg / JUAL[(t, p)] if JUAL[(t, p)] else F(0))

    # ---------------- biaya saluran dan pengiriman (K-15, K-15a, K-15b)
    SH = {}
    for t in T:
        for c in C:
            u = UKAN[(t, c)]; ps = v('L2.E1.PORSI_SENDIRI', t, c=c)
            km_ = v('L2.E1.KAP_MUAT', t, c=c)
            ud = v('L2.E1.UKURAN_DROP', t, c=c); dt = v('L2.E1.DROP_TRIP', t, c=c)
            drop = u / ud if ud else F(0)
            ta = drop * ps / dt if dt else F(0)
            if 'trip titik antar tanpa porsi armada sendiri' in M: ta = drop / dt if dt else F(0)
            tb = u * ps / km_ if km_ else F(0)
            trip = max(ta, tb) if 'trip memakai yang lebih kecil' not in M else min(ta, tb)
            km = trip * v('L2.E1.KM_TRIP', t, c=c)
            bbm = km * v('L2.E1.LITER_KM', t, c=c) * v('L2.E1.HARGA_BBM', t) * IINF[t] * (1 + SKE[t])
            if 'BBM lupa indeks inflasi' in M: bbm = km * v('L2.E1.LITER_KM', t, c=c) * v('L2.E1.HARGA_BBM', t)
            raw_ = km * v('L2.E1.PERAWATAN_KM', t, c=c) * IINF[t]
            tol = trip * v('L2.E1.TOL_TRIP', t, c=c)
            jasa = u * (1 - ps) * v('L2.E1.TARIF_ANGKUT', t, c=c)
            if 'jasa angkut untuk seluruh unit' in M: jasa = u * v('L2.E1.TARIF_ANGKUT', t, c=c)
            mdr = v(L3x + 'MDR_PCT', t, c=c)
            sal = NETC[(t, c)] * mdr
            if 'biaya saluran dari pendapatan kotor' in M: sal = sum(REV[(t, p, c)]['kot'] for p in P) * mdr
            khusus = u * v(L3x + 'SUBSIDI_CICILAN_UNIT', t, c=c)
            if 'subsidi dari unit dipesan' in M: khusus = sum(REV[(t, p, c)]['pesan'] for p in P) * v(L3x + 'SUBSIDI_CICILAN_UNIT', t, c=c)
            kirim = bbm + raw_ + tol + jasa
            SH[(t, c)] = dict(trip=trip, kirim=kirim, sal=sal, khusus=khusus, bbm=bbm, raw=raw_, tol=tol, jasa=jasa, drop=drop)
            for nm, x in (('DROP', drop), ('TRIP', trip), ('KM', km), ('BIAYA_BBM', bbm), ('BIAYA_PERAWATAN', raw_), ('BIAYA_TOL', tol),
                          ('BIAYA_ANGKUT', jasa), ('BIAYA_KIRIM', kirim), ('BIAYA_SALURAN', sal),
                          ('MUATAN_TRIP', dt * ud), ('BEBAN_JUAL_LAIN', khusus), ('KIRIM_UNIT', kirim / u if u else F(0))):
                put('L2.E1.' + nm, f'c={c}', t, x)
            put(L3x + 'SUBSIDI_CICILAN', f'c={c}', t, khusus)
            if raw(L3x + 'MDR_PCT', t, c=c) is not None: put('L2.E1.KOMISI_SALURAN_PCT', f'c={c}', t, mdr)
            put(L3x + 'BIAYA_BAYAR_UNIT', f'c={c}', t, (sal + khusus) / u if u else F(0))
            put(L3x + 'TAGIHAN_LEASING', f'c={c}', t, NETC[(t, c)] * (1 - v(L3x + 'UANG_MUKA_PCT', t, c=c)))
        put(L3x + 'BEBAN_BAYAR', '', t, sum(SH[(t, c)]['sal'] + SH[(t, c)]['khusus'] for c in C) + sum(GAR[(t, p)] for p in P))

    def jou(t, p, s):
        return v('L2.E1.JAM_ORANG_UNIT', t, p=p, s=s)

    # ---------------- D. pembelian, persediaan (K-24..K-28d)
    INV = {}
    for p in P:
        su, sv, pen0 = sa('L2.E1.STOK_UNIT', p=p), sa('L2.E1.SALDO_DAGANG', p=p), sa('L2.E1.PENYISIHAN_SALDO', p=p)
        ppk = sa('L3.OPS32.PP_KUM_UNIT', p=p)
        for i, t in enumerate(T):
            jual = JUAL[(t, p)]; jn = JUAL[(nxt(i), p)]
            if 'target memakai penjualan bulan itu' in M: jn = jual
            uret = URET[(t, p)]
            layak = uret * v('L2.E1.LAYAK_PCT', t, p=p); rusak = uret - layak
            susut = su * v(L3x + 'SELISIH_OPNAME_PCT', t, p=p); hapus = su * v('L2.E1.HAPUS_PCT', t, p=p)
            peng = v(L3x + 'HARI_PENGAMAN_DASAR', t, p=p) + v(L3x + 'HARI_STOK_TAMBAH', t, p=p)
            if 'pengaman lupa stok tambahan' in M: peng = v(L3x + 'HARI_PENGAMAN_DASAR', t, p=p)
            hari = v(L3x + 'LEAD_TIME_PRINSIPAL', t, p=p) + v(L3x + 'SIKLUS_PESAN_SKU', t, p=p) + peng
            target = jn * hari / DAYS[t]
            butuh = max(F(0), jual - layak + hapus + susut + target - su)
            if 'kebutuhan lupa retur layak' in M: butuh = max(F(0), jual + hapus + susut + target - su)
            sel = v(L3x + 'RUSAK_TERIMA_PCT', t, p=p) + v(L3x + 'KURANG_TERIMA_PCT', t, p=p)
            if 'selisih terima lupa kurang terima' in M: sel = v(L3x + 'RUSAK_TERIMA_PCT', t, p=p)
            sproses = v('L2.E1.SUSUT_PROSES_PCT', t, p=p)
            ft = (1 - sel) * (1 - sproses)
            beli = butuh / ft; masuk = beli * ft; klaim_u = beli * sel
            akhir = su + masuk - jual + layak - susut - hapus
            hlok = v('L2.E1.HARGA_LOKAL', t, p=p)
            bmasuk = v('L2.E1.BIAYA_MASUK_UNIT', t, p=p); bproses = v('L2.E1.BIAYA_PROSES_UNIT', t, p=p)
            om = v('L2.E1.ONGKOS_MASUK', t, p=p)
            if 'harga beli lupa ongkos masuk' in M: om = F(0)
            hb = hlok * (1 + SKB[t]) + om + bmasuk + bproses
            beli_rp = beli * (hb - bproses); proses = beli * bproses
            rpct = {r: v(L3x + 'CAPAI_TARGET', t, r=r) * v(L3x + 'TARIF_RABAT_TARGET', t, r=r) for r in R_}
            if 'rabat tanpa pencapaian target' in M: rpct = {r: v(L3x + 'TARIF_RABAT_TARGET', t, r=r) for r in R_}
            rabat_pct = sum(v('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) * rpct[r] for r in R_)
            rabat = beli_rp * rabat_pct
            klaim_rp = klaim_u * (hb - bproses)          # revisi 11 (K-27); biaya proses nol di masukan ini
            ppu = v(L3x + 'PP_DITERIMA_UNIT', t, p=p)
            pp = su * ppu
            ppk = ppk + ppu                              # revisi 11: price protection kumulatif (K-28a butir 2)
            if 'price protection hanya bulan itu' in M: ppk = ppu
            pemb = su + masuk
            avg = (sv + beli_rp + proses - klaim_rp - rabat - pp) / pemb if pemb else F(0)
            hpp = (jual - uret) * avg
            if 'beban pokok tidak dikurangi retur' in M: hpp = jual * avg
            brusak, bsusut, bhapus = rusak * avg, susut * avg, hapus * avg
            ev = sv + beli_rp + proses - klaim_rp - rabat - pp - hpp - brusak - bsusut - bhapus
            usang = v(L3x + 'PORSI_UMUR_LAMA', t, p=p)
            if 'penyisihan untuk seluruh stok' in M: usang = F(1)
            ph = v(L3x + 'PENURUNAN_HARGA_UNIT', t, p=p)
            nrvp = max(F(0), ph - ppk) / avg if avg else F(0)          # revisi 11: dibagi biaya rata-rata (K-28)
            if 'NRV tanpa dikurangi price protection' in M: nrvp = ph / avg if avg else F(0)
            if 'NRV dibagi harga perolehan' in M: nrvp = max(F(0), ph - ppk) / hb if hb else F(0)
            pen = ev * usang * nrvp
            insentif = jual * v(L3x + 'INSENTIF_TARGET_UNIT', t, p=p)
            if 'insentif dari unit dibeli' in M: insentif = beli * v(L3x + 'INSENTIF_TARGET_UNIT', t, p=p)
            kbar = brusak * v('L2.E1.KLAIM_RUSAK_PCT', t, p=p)
            if 'klaim barang dari susut bukan rusak' in M: kbar = bsusut * v('L2.E1.KLAIM_RUSAK_PCT', t, p=p)
            INV[(t, p)] = dict(su=su, sv=sv, jual=jual, uret=uret, layak=layak, rusak=rusak, susut=susut, hapus=hapus, target=target,
                               butuh=butuh, beli=beli, masuk=masuk, klaim_u=klaim_u, akhir=akhir, hb=hb, beli_rp=beli_rp, proses=proses,
                               rabat=rabat, klaim_rp=klaim_rp, pp=pp, avg=avg, hpp=hpp, brusak=brusak, bsusut=bsusut, bhapus=bhapus,
                               ev=ev, pen0=pen0, pen=pen, insentif=insentif, kbar=kbar, biaya=ev * v('L2.E1.PORSI_DIBIAYAI', t, p=p),
                               ruang=akhir * v('L2.E1.RUANG_UNIT', t, p=p), rpct=rpct, nrvp=nrvp, usang=usang, ppu=ppu, ppk=ppk, ph=ph)
            ix = f'p={p}'
            for nm, x in (('STOK_TARGET', target), ('UNIT_SUSUT', susut), ('UNIT_HAPUS', hapus), ('UNIT_RETUR_LAYAK', layak),
                          ('UNIT_RETUR_RUSAK', rusak), ('FAKTOR_TERIMA', ft), ('KEBUTUHAN', butuh), ('BELI_UNIT', beli),
                          ('TERIMA_LAYAK', masuk), ('UNIT_KLAIM_TERIMA', klaim_u), ('HARGA_BELI', hb), ('BELI_RP', beli_rp),
                          ('PROSES_KAP', proses), ('RABAT_BELI_RP', rabat), ('KLAIM_TERIMA_RP', klaim_rp), ('PP_RP', pp),
                          ('HPP_UNIT', avg), ('STOK_UNIT', akhir), ('HPP_BARANG', hpp), ('RUSAK_RETUR', brusak), ('SUSUT_RP', bsusut),
                          ('AFKIR', bhapus), ('SALDO_DAGANG', ev), ('PENYISIHAN_SALDO', pen), ('INSENTIF_RP', insentif),
                          ('KLAIM_BARANG', kbar), ('HARGA_LOKAL', hlok), ('PENGAMAN', peng),
                          ('SELISIH_TERIMA_PCT', sel), ('USANG_PCT', usang), ('NRV_POTONG_PCT', nrvp),
                          ('RUANG_PAKAI', akhir * v('L2.E1.RUANG_UNIT', t, p=p)), ('LEAD_TIME', v(L3x + 'LEAD_TIME_PRINSIPAL', t, p=p)),
                          ('SIKLUS_PESAN', v(L3x + 'SIKLUS_PESAN_SKU', t, p=p)), ('INSENTIF_UNIT', v(L3x + 'INSENTIF_TARGET_UNIT', t, p=p)),
                          ('SUSUT_PCT', v(L3x + 'SELISIH_OPNAME_PCT', t, p=p))):
                put('L2.E1.' + nm, ix, t, x)
            if raw(L3x + 'PP_DITERIMA_UNIT', t, p=p) is not None: put('L2.E1.PP_UNIT', ix, t, ppu)
            put(L3x + 'PENGAMAN_TOTAL', ix, t, peng); put(L3x + 'SELISIH_TERIMA', ix, t, sel); put(L3x + 'NRV_MODEL_LAMA', ix, t, nrvp); put(L3x + 'PP_KUM_UNIT', ix, t, ppk)
            put(L3x + 'RABAT_PER_UNIT', ix, t, rabat / beli if beli else F(0))
            put(L3x + 'SUPPLIER_INCOME_UNIT', ix, t, (rabat + insentif) / jual if jual else F(0))
            su, sv, pen0 = akhir, ev, pen
    for t in T:
        put('L2.E1.PENYISIHAN_BEBAN', '', t, sum(INV[(t, p)]['pen'] - INV[(t, p)]['pen0'] for p in P))
        put(L3x + 'NILAI_SUSUT', '', t, sum(INV[(t, p)]['brusak'] + INV[(t, p)]['bsusut'] + INV[(t, p)]['bhapus'] for p in P))
    # prinsipal (K-28c) dan pembiayaan (K-28d)
    PRN, FIN = {}, {}
    pemb0 = sa('L2.E1.SALDO_PEMBIAYAAN')
    for t in T:
        for r in R_:
            rpr = INV[(t, P[0])]['rpct'][r]
            bagi = sum((INV[(t, p)]['klaim_rp'] + INV[(t, p)]['kbar'] + INV[(t, p)]['insentif'] + INV[(t, p)]['pp']) * v('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P)
            rab = sum(INV[(t, p)]['beli_rp'] * v('L2.E1.PORSI_PRINSIPAL', t, p=p, r=r) for p in P) * rpr
            th = bagi + rab; tolak = th * v('L2.E1.TOLAK_PCT', t, r=r)
            piut = (th - tolak) * v(L3x + 'HARI_TAGIH', t, r=r) / DAYS[t]
            if 'piutang prinsipal tanpa kurang ditolak' in M: piut = th * v(L3x + 'HARI_TAGIH', t, r=r) / DAYS[t]
            um = v('L2.E1.UM_PRINSIPAL', t, r=r); um_isi = raw('L2.E1.UM_PRINSIPAL', t, r=r) is not None
            PRN[(t, r)] = dict(th=th, tolak=tolak, piut=piut, um=um)
            for nm, x in (('KLAIM_TERHITUNG', th), ('KLAIM_DITOLAK', tolak), ('PIUTANG_PRINSIPAL', piut), ('RABAT_BELI_PCT', rpr)):
                put('L2.E1.' + nm, f'r={r}', t, x)
            if um_isi: put('L2.E1.UM_PRINSIPAL', f'r={r}', t, um)
            put(L3x + 'RABAT_PCT', f'r={r}', t, rpr); put(L3x + 'NILAI_KLAIM', f'r={r}', t, th)
        put(L3x + 'PIUTANG_RABAT', '', t, sum(PRN[(t, r)]['piut'] for r in R_))
        saldo = sum(INV[(t, p)]['biaya'] for p in P)
        FIN[t] = dict(saldo=saldo, bunga=pemb0 * v('L2.E1.BUNGA_STOK_PCT', t) / 12); pemb0 = saldo
        put('L2.E1.SALDO_PEMBIAYAAN', '', t, saldo); put('L2.E1.BUNGA_PEMBIAYAAN', '', t, FIN[t]['bunga'])

    # ---------------- C. kapasitas (K-20..K-23, K-31)
    CAP = {}
    for t in T:
        hk = HK[t]
        av = {s: hk * v('L2.E1.SHIFT', t, s=s) * v('L2.E1.JAM_SHIFT', t, s=s) * v('L2.E1.LINI', t, s=s) * (1 - v('L2.E1.HENTI_PCT', t, s=s)) for s in S}
        if 'jam tersedia memakai hari kalender' in M:
            av = {s: DAYS[t] * v('L2.E1.SHIFT', t, s=s) * v('L2.E1.JAM_SHIFT', t, s=s) * v('L2.E1.LINI', t, s=s) * (1 - v('L2.E1.HENTI_PCT', t, s=s)) for s in S}
        kapu = {s: av[s] * v('L2.E1.KAP_JAM', t, s=s) for s in S}
        ua = {}
        for p in P:
            for s in S:
                bm = INV[(t, p)]['beli'] if 'unit masuk memakai unit layak' not in M else INV[(t, p)]['masuk']
                ua[(p, s)] = bm * v('L2.E1.BOBOT_MASUK', t, s=s) + JUAL[(t, p)] * v('L2.E1.BOBOT_KELUAR', t, s=s) + URET[(t, p)] * v('L2.E1.BOBOT_RETUR', t, s=s)
                put('L2.E1.UNIT_AKTIVITAS', f'p={p}|s={s}', t, ua[(p, s)])
        jm_s = {s: sum(ua[(p, s)] * v('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for p in P) for s in S}
        jo_s = {s: sum(ua[(p, s)] * jou(t, p, s) for p in P) for s in S}
        jm_p = {p: sum(ua[(p, s)] * v('L2.E1.JAM_MESIN_UNIT', t, p=p, s=s) for s in S) for p in P}
        jo_p = {p: sum(ua[(p, s)] * jou(t, p, s) for s in S) for p in P}
        hcs = {s: v('L2.E1.ORANG_PER_LINI', t, s=s) * v('L2.E1.LINI', t, s=s) * v('L2.E1.SHIFT', t, s=s) for s in S}
        joav = {s: hcs[s] * v('L2.E1.JAM_SHIFT', t, s=s) * hk for s in S}
        util = {}
        for s in S:
            r1 = jm_s[s] / av[s] if av[s] else F(0)
            r2 = sum(ua[(p, s)] for p in P) / kapu[s] if kapu[s] else F(0)
            r3 = jo_s[s] / joav[s] if joav[s] else F(0)
            util[s] = max(r1, r2, r3)
            for nm, x in (('JAM_TERSEDIA', av[s]), ('KAP_BULAN', kapu[s]), ('JAM_MESIN', jm_s[s]), ('JAM_ORANG', jo_s[s]),
                          ('HC_AKTIVITAS', hcs[s]), ('JAM_ORANG_TERSEDIA', joav[s]), ('UTILISASI', util[s])):
                put('L2.E1.' + nm, f's={s}', t, x)
        umax = max(util.values())
        kr = v('L2.E1.KAP_RUANG', t)
        uruang = sum(INV[(t, p)]['ruang'] for p in P) / kr if kr else F(0)
        fs = min(F(1), max(umax, uruang) / v('L2.E1.KAP_NORMAL', t))
        if 'faktor serap tanpa batas satu' in M: fs = max(umax, uruang) / v('L2.E1.KAP_NORMAL', t)
        CAP[t] = dict(jm_p=jm_p, jo_p=jo_p, jm=sum(jm_p.values()), jo=sum(jo_p.values()), jo_s=jo_s, ua=ua, fs=fs)
        for p in P:
            put('L2.E1.JAM_MESIN_P', f'p={p}', t, jm_p[p]); put('L2.E1.JAM_ORANG_P', f'p={p}', t, jo_p[p])
        put('L2.E1.UTIL_PENENTU', '', t, umax); put('L2.E1.UTIL_RUANG', '', t, uruang); put('L2.E1.FAKTOR_SERAP', '', t, fs)

    # ---------------- I, J. aset tetap, sewa, prepaid
    FA = {t: {} for t in T}
    for a in A:
        tuj = txt('L1.11.TUJUAN', a=a); umur = v('L1.11.UMUR', a=a); sisa = v('L1.11.NILAI_SISA', a=a); tgl = txt('L1.11.TGL', a=a)
        siap = txt('L1.11.BULAN_SIAP', a=a); lepas = txt('L1.11.BULAN_LEPAS', a=a)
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
        tuj = txt('L1.12.TUJUAN_SEWA', l=l); mulai = txt('L1.12.MULAI_SEWA', l=l); masa = v('L1.12.MASA_SEWA', l=l)
        rs = v('L1.12.DISKONTO', l=l) / 12
        liab, rou, pv = sa('L1.12.LIAB_SEWA', l=l), sa('L1.12.ROU', l=l), F(0)
        for t in T:
            bayar = v('L1.12.BAYAR_SEWA', t, l=l); bunga = F(0); peny = F(0); tambah = F(0)
            if t == mulai:
                pv = bayar * (1 - (1 + rs) ** (-int(masa))) / rs * (1 + rs); tambah = pv
            bunga = liab * rs
            liab = liab + tambah + bunga - bayar
            if mulai and mi(mulai) <= mi(t) < mi(mulai) + masa: peny = pv / masa
            rou = rou + tambah - peny
            LS[(t, l)] = dict(tuj=tuj, bunga=bunga, bayar=bayar, peny=peny, liab=liab, rou=rou, pokok=bayar - bunga)
            for nm, x in (('PENY_ROU', peny), ('BUNGA_SEWA', bunga), ('LIAB_SEWA', liab), ('ROU', rou)):
                put('L1.12.' + nm, f'l={l}', t, x)
    PP = {}
    pre = sa('L1.12.PREPAID_SALDO'); masa = v('L1.12.MASA_MANFAAT'); sisa_aw = pre; cic = pre / masa if masa else F(0)
    for t in T:
        am_aw = min(sisa_aw, cic); sisa_aw -= am_aw
        am = am_aw + sum(v('L1.12.PREPAID_BAYAR', tb) / masa for tb in T if mi(tb) <= mi(t) < mi(tb) + masa)
        bayar = v('L1.12.PREPAID_BAYAR', t); pre = pre + bayar - am
        PP[t] = dict(amort=am, bayar=bayar, akhir=pre); put('L1.12.PREPAID_AMORT', '', t, am); put('L1.12.PREPAID_SALDO', '', t, pre)
    def peny_tuj(t, u):
        return sum(FA[t][a]['peny'] for a in A if FA[t][a]['tuj'] == u) + sum(LS[(t, l)]['peny'] for l in L_ if LS[(t, l)]['tuj'] == u)

    # ---------------- H. SDM (K-50..K-58)
    SD = {t: {} for t in T}
    thr_b = {k: sa('L1.9.UTANG_THR', k=k) for k in K}; bon_b = {k: sa('L1.9.UTANG_BONUS', k=k) for k in K}
    for t in T:
        nm_ = int(t[-2:])
        jam_harian = sum(CAP[t]['jo_s'][s] for s in S if ATR.get((s, 'L2.E1.BASIS_UPAH')) == 'JAM')
        borong = sum(sum(CAP[t]['ua'][(p, s)] for p in P) * v('L2.E1.TARIF_BORONG', t, s=s) for s in S if ATR.get((s, 'L2.E1.BASIS_UPAH')) == 'BORONG')
        uvar = (jam_harian * v('L1.9.TARIF_JAM_HARIAN', t) + borong) * IUPAH[t] * (1 + SKU[t])
        if 'upah variabel lupa indeks upah' in M: uvar = (jam_harian * v('L1.9.TARIF_JAM_HARIAN', t) + borong)
        put('L2.E1.UPAH_VARIABEL', '', t, uvar)
        for k in K:
            hck = JS[t]['hc'] if k == 'JUAL' else v('L1.9.HC_KHUSUS', t, k=k)
            put('L1.9.HC', f'k={k}', t, v('L1.9.HC_DASAR', t, k=k) + hck)
            hc = v('L1.9.HC_DASAR', t, k=k) + hck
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
                          ('UTANG_BONUS', bon_b[k])):
                put('L1.9.' + nm, f'k={k}', t, x)

    # ---------------- E. pool, alokasi, upah layan (K-29..K-34)
    CO = {}
    for t in T:
        I = IINF[t]; cap = CAP[t]
        nil = [SD[t]['TIDAK_LANGSUNG']['tot'] * PB, SD[t]['STAF_PABRIK']['tot'] * PB, peny_tuj(t, 'PABRIK') * PB]
        for gi in range(3, 10):
            x = v(POOL_DASAR_ID[gi], t) * I
            if gi == 3: x *= (1 + SKE[t])
            nil.append(x)
        jm = cap['jm']
        gerak = {gi: v(TARIF_ID[gi], t) * jm * I * ((1 + SKE[t]) if gi == 3 else 1) for gi in TARIF_ID}
        if 'tarif listrik lupa indeks inflasi' in M: gerak[3] = v(TARIF_ID[3], t) * jm
        gerak_tot = sum(gerak.values())
        ovg = {}
        for p in P:
            sh = cap['jm_p'][p] / jm if jm else F(0)
            ovg[p] = gerak_tot * sh
            if 'listrik bertarif dibagi menurut jam orang' in M: ovg[p] += gerak[3] * (cap['jo_p'][p] / cap['jo'] - sh)
        bas = {'jam orang': cap['jo_p'], 'jam alat': cap['jm_p'], 'luas': {p: v('L2.E1.LUAS_PRODUK', t, p=p) for p in P},
               'unit terjual': {p: JUAL[(t, p)] for p in P}}
        var = {gi: nil[gi] * v('L2.E1.POOL_VAR_PCT', t, g=G[gi]) for gi in range(10)}
        tet = {gi: nil[gi] - var[gi] for gi in range(10)}
        fs = cap['fs']
        ser = {gi: tet[gi] * fs for gi in range(10)}
        idle = sum(tet[gi] - ser[gi] for gi in range(10))
        alok = {}
        for gi in range(10):
            b = bas[BASIS_POOL[gi]]; sb = sum(b.values())
            if sb == 0: idle += var[gi] + ser[gi]
            for p in P:
                alok[(gi, p)] = (var[gi] + ser[gi]) * b[p] / sb if sb else F(0)
        if 'menganggur tidak dibebankan' in M: idle = F(0)
        L = SD[t]['LANGSUNG']['tot'] * PB
        for p in P:
            up = L * cap['jo_p'][p] / cap['jo']
            if 'upah layan dibagi menurut jam alat' in M: up = L * cap['jm_p'][p] / cap['jm']
            ovh = sum(alok[(gi, p)] for gi in range(10)) + (ovg[p] if 'bagian bertarif tidak masuk biaya gudang produk' not in M else 0)
            CO[(t, p)] = dict(up=up, ovh=ovh, layan=up + ovh)
            put('L2.E1.UPAH_PRODUK', f'p={p}', t, up); put('L2.E1.OVH_PRODUK', f'p={p}', t, ovh); put('L2.E1.BIAYA_LAYAN', f'p={p}', t, up + ovh)
            put('L2.E1.OVH_GERAK', f'p={p}', t, ovg[p])
            for gi in range(10): put('L2.E1.ALOKASI', f'g={G[gi]}|p={p}', t, alok[(gi, p)])
        tunai = sum(nil[3:]) + gerak_tot
        CO[t] = dict(nil=nil, gerak=gerak, gerak_tot=gerak_tot, idle=idle, tunai=tunai)
        for gi in range(10):
            put('L2.E1.POOL_NILAI', f'g={G[gi]}', t, nil[gi]); put('L2.E1.POOL_VAR', f'g={G[gi]}', t, var[gi]); put('L2.E1.POOL_TETAP', f'g={G[gi]}', t, tet[gi])
        for nm, x in (('IDLE', idle), ('POOL_TUNAI', tunai), ('POOL_GERAK_TOTAL', gerak_tot), ('POOL_LISTRIK_GERAK', gerak[3]),
                      ('POOL_AIR_GERAK', gerak[4]), ('POOL_PEML_ALAT_GERAK', gerak[5]), ('POOL_LISTRIK_POKOK', nil[3]), ('POOL_AIR_POKOK', nil[4]),
                      ('POOL_PEML_ALAT_POKOK', nil[5]), ('POOL_PEML_BANG', nil[6]), ('POOL_KEAMANAN', nil[7]), ('POOL_MUTU', nil[8]),
                      ('POOL_ASURANSI_STOK', nil[9]), ('POOL_LISTRIK', nil[3] + gerak[3]), ('POOL_AIR', nil[4] + gerak[4]),
                      ('POOL_PEML_ALAT', nil[5] + gerak[5])):
            put('L2.E1.' + nm, '', t, x)

    # ---------------- laporan lapis umum (F..N)
    st = dict(kas=sa('L1.15.KAS'), ckpn={c: sa('L1.14.CKPN_SALDO', c=c) for c in C}, ppn=sa('L1.13.SALDO_PPN'), pph=sa('L1.13.UTANG_PPH'),
              pinj={f: sa('L1.12.PINJAMAN', f=f) for f in FAS}, sl=sa('L1.13.SALDO_LABA'), ptg=sa('L1.13.PAJAK_TANGGUHAN_SALDO'),
              prov=sa('L1.12.PROVISI'), imb=sa('L1.9.LIAB_IMBALAN'), oci=sa('L1.13.AKUM_OCI'), lsp=F(0), kor=F(0), pphy=F(0))
    mka0 = (sum(sa('L1.14.PIUTANG', c=c) - sa('L1.14.CKPN_SALDO', c=c) for c in C) + sum(sa('L2.E1.SALDO_DAGANG', p=p) - sa('L2.E1.PENYISIHAN_SALDO', p=p) for p in P)
            + sum(sa('L2.E1.PIUTANG_PRINSIPAL', r=r) + sa('L2.E1.UM_PRINSIPAL', r=r) for r in R_) + sa('L1.14.PIUTANG_TALANGAN') + sa('L1.14.UM_PEMASOK')
            + sa('L1.12.PREPAID_SALDO') + max(F(0), -sa('L1.13.SALDO_PPH_FINAL')))
    mkl0 = (sa('L1.14.UTANG_BAHAN') + sa('L1.14.UTANG_LAIN') + sum(sa('L1.14.UM_PELANGGAN', c=c) for c in C) + sa('L1.12.AKRUAL')
            + sum(sa('L1.9.UTANG_THR', k=k) + sa('L1.9.UTANG_GAJI', k=k) + sa('L1.9.UTANG_BPJS', k=k) + sa('L1.9.UTANG_BONUS', k=k) for k in K)
            + sa('L1.9.LIAB_IMBALAN') + sa('L1.13.UTANG_PPH') + sa('L1.13.SALDO_PPN') + max(F(0), sa('L1.13.SALDO_PPH_FINAL')) + sa('L1.12.PROVISI')
            + sa('L2.E1.SALDO_PEMBIAYAAN'))
    st.update(mka=mka0, mkl=mkl0)
    TPPN, PMS = v('L1.13.TARIF_PPN'), v('L1.13.PORSI_PPN_MASUKAN'); TPPH = v('L1.13.TARIF_PPH')
    RV = [f for f in FAS if txt('L1.12.JENIS', f=f) == 'REVOLVER']
    for t in T:
        Dd = DAYS[t]; I = IINF[t]
        pj = sum(JS[(t, w)]['pdpt'] for w in V); hj = sum(JS[(t, w)]['hpp'] for w in V); gar = sum(GAR[(t, p)] for p in P)
        pend = sum(NETC[(t, c)] for c in C) + pj
        hpp_b = sum(INV[(t, p)]['hpp'] for p in P); layan = sum(CO[(t, p)]['layan'] for p in P)
        rus = sum(INV[(t, p)]['brusak'] for p in P); sus = sum(INV[(t, p)]['bsusut'] for p in P); haf = sum(INV[(t, p)]['bhapus'] for p in P)
        bnrv = sum(INV[(t, p)]['pen'] - INV[(t, p)]['pen0'] for p in P)
        tolak = sum(PRN[(t, r)]['tolak'] for r in R_); ins = sum(INV[(t, p)]['insentif'] + INV[(t, p)]['kbar'] for p in P)
        hpp = hpp_b + layan + CO[t]['idle'] + rus + sus + haf + bnrv + tolak - ins + hj
        put('L2.E1.IF_HPP', '', t, hpp)
        promosi = v('L1.8.PROMOSI_DASAR', t) * I; listing = sum(v('L1.8.LISTING', t, c=c) for c in C)
        kirim = sum(UKAN[(t, c)] * v('L1.8.KIRIM_UNIT', t, c=c) for c in C); komisi = sum(NETC[(t, c)] * v('L1.8.KOMISI_PCT', t, c=c) for c in C)
        bje = sum(SH[(t, c)]['kirim'] + SH[(t, c)]['sal'] + SH[(t, c)]['khusus'] for c in C) + gar
        put('L2.E1.IF_BEBAN_JUAL_ENGINE', '', t, bje)
        piut = {c: NETC[(t, c)] * (1 + v('L1.13.PORSI_KENA_PPN', t, c=c) * TPPN) * v('L1.14.DSO', t, c=c) / Dd for c in C}
        if 'piutang tanpa PPN' in M: piut = {c: NETC[(t, c)] * v('L1.14.DSO', t, c=c) / Dd for c in C}
        ckpn = {c: piut[c] * v('L1.14.CKPN_PCT', t, c=c) for c in C}; bck = sum(ckpn.values()) - sum(st['ckpn'].values())
        bj = kirim + komisi + promosi + listing + SD[t]['JUAL']['tot'] + peny_tuj(t, 'JUAL') + bck + bje
        gat = sum(v(f'L1.10.{g}_DASAR', t, d=d) for g in GA for d in DEPT) * I
        bers = v('L1.18.BIAYA_BERSAMA', t) * v('L1.18.PORSI_ENTITAS', t)
        bu = gat + SD[t]['UMUM']['tot'] + peny_tuj(t, 'UMUM') + v('L1.9.IMBALAN_KERJA', t) + PP[t]['amort'] + bers
        ll = sum(FA[t][a]['laba'] for a in A); lain = ll + v('L1.15.LAIN_LAIN', t) - v('L1.12.PROVISI_BEBAN', t)
        ebit = pend - hpp - bj - bu + lain
        peny = sum(FA[t][a]['peny'] for a in A) + sum(LS[(t, l)]['peny'] for l in L_)
        bpinj = {f: st['pinj'][f] * v('L1.12.BUNGA_PCT', t, f=f) / 12 for f in FAS}
        keu = sum(bpinj.values()) + sum(LS[(t, l)]['bunga'] for l in L_) + FIN[t]['bunga'] - v('L1.15.PDPT_BUNGA', t); lsp = ebit - keu
        st['lsp'] += lsp; st['kor'] += v('L1.13.KOREKSI', t)
        py = max(F(0), st['lsp'] + st['kor'] - v('L1.13.RUGI_FISKAL_AWAL', t)) * TPPH; pph = py - st['pphy']; st['pphy'] = py
        ptg = v('L1.13.PAJAK_TANGGUHAN_SALDO', t); ptb = st['ptg'] - ptg; lb = lsp - pph - ptb
        oci = -v('L1.9.UKUR_ULANG', t)
        ppnk = (sum(NETC[(t, c)] * v('L1.13.PORSI_KENA_PPN', t, c=c) for c in C) + (pj if 'PPN keluaran tanpa pendapatan jasa' not in M else 0)) * TPPN
        beli = sum(INV[(t, p)]['beli_rp'] + INV[(t, p)]['proses'] for p in P)
        if 'pembelian kena PPN tanpa biaya proses' in M: beli = sum(INV[(t, p)]['beli_rp'] for p in P)
        put('L2.E1.IF_BELI', '', t, beli)
        dlain = gat + CO[t]['tunai'] + kirim + promosi + listing + bje
        capex = sum(FA[t][a]['capex'] for a in A)
        ppnm = (beli + dlain + capex) * TPPN * PMS
        setor = max(F(0), st['ppn']); ppn = st['ppn'] + ppnk - ppnm - setor
        utpph = st['pph'] + pph - v('L1.13.PPH25', t) - v('L1.13.BAYAR_PPH29', t)
        ub = beli * (1 + TPPN * PMS) * v('L1.14.DPO_BAHAN', t) / Dd
        ul = dlain * (1 + TPPN * PMS) * v('L1.14.DPO_LAIN', t) / Dd
        akr = (gat + CO[t]['tunai']) * v('L1.12.HARI_AKRUAL', t) / Dd
        imb = st['imb'] + v('L1.9.IMBALAN_KERJA', t) - v('L1.9.BAYAR_PESANGON', t) + v('L1.9.UKUR_ULANG', t)
        prov = st['prov'] + v('L1.12.PROVISI_BEBAN', t) - v('L1.12.PROVISI_PAKAI', t)
        pers = sum(INV[(t, p)]['ev'] - INV[(t, p)]['pen'] for p in P)
        aol = sum(PRN[(t, r)]['piut'] + PRN[(t, r)]['um'] for r in R_)
        mka = sum(piut.values()) - sum(ckpn.values()) + pers + aol + v('L1.14.UM_PEMASOK', t) + PP[t]['akhir']
        mkl = (ub + ul + akr + sum(SD[t][k]['thr_ak'] + SD[t][k]['ug'] + SD[t][k]['ub'] + SD[t][k]['bon_ak'] for k in K)
               + imb + utpph + ppn + prov + FIN[t]['saldo'] + sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C))
        op = lb + peny + ptb - ll - (mka - st['mka']) + (mkl - st['mkl']) - v('L1.9.UKUR_ULANG', t)
        inv = sum(FA[t][a]['hasil'] for a in A) - capex
        fin0 = (sum(v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) for f in FAS) - sum(LS[(t, l)]['pokok'] for l in L_)
                + v('L1.13.SETOR_MODAL', t) - v('L1.13.DIVIDEN', t))
        pre = st['kas'] + op + inv + fin0
        rk = RV[0]; rk0 = st['pinj'][rk]
        rv = min(max(v('L1.12.KAS_MIN', t) - pre, -rk0), v('L1.12.PLAFON', t, f=rk) - rk0)
        kas = pre + rv
        pinj = {f: st['pinj'][f] + v('L1.12.CAIR', t, f=f) - v('L1.12.ANGSURAN', t, f=f) + (rv if f == rk else 0) for f in FAS}
        sl = st['sl'] + lb - v('L1.13.DIVIDEN', t); aoci = st['oci'] + oci
        fah = sum(FA[t][a]['h'] - FA[t][a]['ak'] + FA[t][a]['adp'] for a in A)
        aset = kas + mka + fah + sum(LS[(t, l)]['rou'] for l in L_) + ptg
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
        for nmx, y in (('UTANG_BAHAN', ub), ('UTANG_LAIN', ul), ('CKPN_BEBAN', bck)): put('L1.14.' + nmx, '', t, y)
        for nmx, y in (('AKRUAL', akr), ('PROVISI', prov)): put('L1.12.' + nmx, '', t, y)
        put('L1.12.REVOLVER', f'f={rk}', t, rv)
        for f in FAS: put('L1.12.PINJAMAN', f'f={f}', t, pinj[f]); put('L1.12.BUNGA', f'f={f}', t, bpinj[f])
        put('L1.9.LIAB_IMBALAN', '', t, imb); put('L1.8.PROMOSI', '', t, promosi); put('L1.10.TOTAL_TUNAI', '', t, gat)
        put('L1.8.TOTAL', '', t, bj); put('L1.10.TOTAL', '', t, bu)
        for g in GA:
            for d in DEPT: put('L1.10.' + g, f'd={d}', t, v(f'L1.10.{g}_DASAR', t, d=d) * I)
        st.update(kas=kas, ckpn=ckpn, ppn=ppn, pph=utpph, pinj=pinj, sl=sl, ptg=ptg, prov=prov, imb=imb, mka=mka, mkl=mkl, oci=aoci)
    # ---------------- pos memo lapis khusus (tidak mengalir ke laporan)
    X = 'L3.OPS32.'
    for t in T:
        Dd = DAYS[t]
        put(X + 'HPP_BARANG_TOTAL', '', t, sum(INV[(t, p)]['hpp'] for p in P))
        put(X + 'PERSEDIAAN_RP', '', t, sum(INV[(t, p)]['ev'] for p in P))
        put(X + 'PENYISIHAN_NILAI', '', t, sum(INV[(t, p)]['pen'] for p in P))
        put(X + 'PIUTANG_USAHA', '', t, sum(R[('L1.14.PIUTANG', f'c={c}')][t] for c in C))
        put(X + 'PENDAPATAN_PRINSIPAL_RP', '', t, sum(INV[(t, p)]['rabat'] + INV[(t, p)]['insentif'] + INV[(t, p)]['kbar'] for p in P))
        po = sum(INV[(t, p)]['beli_rp'] * v(X + 'LEAD_TIME_PRINSIPAL', t, p=p) for p in P) / Dd
        put(X + 'KOMITMEN_PO', '', t, po); put('L2.E1.PO_TERBUKA', '', t, po)
        put(X + 'EKSPOSUR_MODEL_LAMA', '', t, sum(INV[(t, p)]['akhir'] * max(F(0), INV[(t, p)]['ph'] - INV[(t, p)]['ppk']) for p in P))
        jt = JS[t]['jt']; sdmj = SD[t]['JUAL']['tot']
        mp = {}
        for w in V:
            bt = sdmj * JS[(t, w)]['vol'] * v(X + 'JAM_TEKNISI', t, v=w) / jt if jt else F(0)
            put(X + 'BIAYA_TEKNISI_JASA', f'v={w}', t, bt)
            mp[w] = JS[(t, w)]['pdpt'] - JS[(t, w)]['hpp'] - bt
            put(X + 'MARGIN_PAKET', f'v={w}', t, mp[w])
        ju = sum(JUAL[(t, p)] for p in P)
        bayar = sum(SH[(t, c)]['sal'] + SH[(t, c)]['khusus'] for c in C)
        for p in P:
            d = INV[(t, p)]; ix = f'p={p}'
            hn = R[('L2.E1.HARGA_NETO', ix)][t]
            mu = hn - d['avg']
            put('L2.E1.MARGIN_UNIT', ix, t, mu); put(X + 'MARGIN_KOTOR_UNIT', ix, t, mu)
            put('L2.E1.HARI_STOK', ix, t, d['akhir'] / d['jual'] * Dd if d['jual'] else F(0))
            rpu = d['rabat'] / d['beli'] if d['beli'] else F(0)
            put(X + 'HARGA_BELI_NETO', ix, t, d['hb'] - rpu)
            put(X + 'NILAI_MASUK', ix, t, d['masuk'] * d['hb'])
            put(X + 'NILAI_STOK_LAMA', ix, t, d['ev'] * d['usang'])
            put(X + 'SUSUT_RUSAK_UNIT', ix, t, (d['bsusut'] + d['brusak']) / d['jual'] if d['jual'] else F(0))
            lj = d['jual'] / Dd
            put(X + 'HARI_STOK', ix, t, d['akhir'] / lj if lj else F(0))
            put(X + 'USULAN_BELI', ix, t, d['beli'])
            tp = d['jual'] * (v(X + 'LEAD_TIME_PRINSIPAL', t, p=p) + R[(X + 'PENGAMAN_TOTAL', ix)][t]) / Dd
            put('L2.E1.TITIK_PESAN', ix, t, tp); put(X + 'TITIK_PESAN_SKU', ix, t, tp)
            mt = mu + ((d['rabat'] + d['insentif'] - GAR[(t, p)]) / d['jual'] if d['jual'] else F(0))
            mt += (sum(mp.values()) / ju if ju else F(0)) - (bayar / ju if ju else F(0))
            put(X + 'MARGIN_TRANSAKSI', ix, t, mt)
    return R


# ---------------- TB menurut bagian O.2
AK = {r['nama']: r['kunci'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}


def tb(R):
    """Akun laba rugi: jumlah arus Januari s.d. bulan itu, debit positif. Akun neraca: saldo (aset +, liabilitas dan ekuitas −)."""
    def tot(i, t): return sum(d.get(t, F(0)) for (i2, ix), d in R.items() if i2 == i)
    def cum(i, t): return sum(tot(i, u) for u in T if mi(u) <= mi(t))
    out = {}
    LR = {  # akun: [(baris, tanda)] ; tanda +1 debit
        'PENJ_DAGANG': [('L2.E1.PDPT_KOTOR', -1)], 'POTONGAN': [('L2.E1.DISKON', 1)], 'PROMO_RAFAKSI': [('L2.E1.PROMO', 1)],
        'RETUR': [('L2.E1.RETUR', 1)], 'BIAYA_SALURAN': [('L2.E1.BIAYA_SALURAN', 1)], 'KIRIM_BBM': [('L2.E1.BIAYA_BBM', 1)],
        'KIRIM_PERAWATAN': [('L2.E1.BIAYA_PERAWATAN', 1)], 'KIRIM_TOL': [('L2.E1.BIAYA_TOL', 1)], 'KIRIM_JASA': [('L2.E1.BIAYA_ANGKUT', 1)],
        'GDG_LISTRIK': [('L2.E1.POOL_LISTRIK', 1)], 'GDG_AIR': [('L2.E1.POOL_AIR', 1)], 'GDG_PEML_ALAT': [('L2.E1.POOL_PEML_ALAT', 1)],
        'GDG_PEML_BANG': [('L2.E1.POOL_PEML_BANG', 1)], 'GDG_KEAMANAN': [('L2.E1.POOL_KEAMANAN', 1)], 'GDG_MUTU': [('L2.E1.POOL_MUTU', 1)],
        'GDG_ASURANSI': [('L2.E1.POOL_ASURANSI_STOK', 1)], 'IDLE': [('L2.E1.IDLE', 1)], 'HPP': [('L2.E1.HPP_BARANG', 1)],
        'RUSAK_RETUR': [('L2.E1.RUSAK_RETUR', 1)], 'SUSUT_SELISIH': [('L2.E1.SUSUT_RP', 1)], 'AFKIR': [('L2.E1.AFKIR', 1)],
        'BEBAN_NRV': [('L2.E1.PENYISIHAN_BEBAN', 1)], 'BEBAN_KLAIM_TOLAK': [('L2.E1.KLAIM_DITOLAK', 1)],
        'PENGURANG_PRINSIPAL': [('L2.E1.INSENTIF_RP', -1), ('L2.E1.KLAIM_BARANG', -1)], 'BEBAN_BUNGA_STOK': [('L2.E1.BUNGA_PEMBIAYAAN', 1)], 'JUAL_KHUSUS': [('L2.E1.BEBAN_JUAL_LAIN', 1)],
        'PDPT_JASA': [('L2.E1.PDPT_JASA', -1)], 'HPP_JASA': [('L2.E1.HPP_JASA', 1)], 'BEBAN_GARANSI': [('L2.E1.BEBAN_GARANSI', 1)],
        'PROMOSI': [('L1.8.PROMOSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'UPAH_HARIAN': [('L1.9.UPAH_HARIAN', 1)],
        'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)], 'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)],
        'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)], 'PENY': [('L1.11.PENY', 1)],
        'PENY_ROU': [('L1.12.PENY_ROU', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'BUNGA_BANK': [('L1.12.BUNGA', 1)],
        'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)], 'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)],
        'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)], 'PPN_MASUK': [('L1.13.PPN_MASUKAN', 1)],
    }
    for g in GA: LR['GA_' + g] = [('L1.10.' + g, 1)]
    INPUT_LR = {'IMBALAN': ('L1.9.IMBALAN_KERJA', 1), 'LAIN_LAIN': ('L1.15.LAIN_LAIN', -1), 'PDPT_BUNGA': ('L1.15.PDPT_BUNGA', -1),
                'PROVISI_BEBAN': ('L1.12.PROVISI_BEBAN', 1), 'PPH25': ('L1.13.PPH25', 1)}
    for t in T:
        for ak, rows in LR.items(): out[(ak, t)] = sum(sg * cum(i, t) for i, sg in rows)
        for ak, (i, sg) in INPUT_LR.items(): out[(ak, t)] = sg * sum(v(i, u) for u in T if mi(u) <= mi(t))
        NER = {'KAS': ('L1.15.KAS', 1), 'PIUTANG': ('L1.14.PIUTANG', 1), 'CKPN': ('L1.14.CKPN_SALDO', -1), 'PERS_DAGANG': ('L2.E1.SALDO_DAGANG', 1),
               'PENYISIHAN_PERS': ('L2.E1.PENYISIHAN_SALDO', -1), 'UM_PRINSIPAL': ('L2.E1.UM_PRINSIPAL', 1), 'PIUTANG_PRINSIPAL': ('L2.E1.PIUTANG_PRINSIPAL', 1),
               'UTANG_PEMBIAYAAN': ('L2.E1.SALDO_PEMBIAYAAN', -1), 'UTANG_USAHA': ('L1.14.UTANG_BAHAN', -1), 'UTANG_LAIN': ('L1.14.UTANG_LAIN', -1),
               'ASET_TETAP': ('L1.11.HARGA', 1), 'AKUM': ('L1.11.AKUM', -1), 'ADP': ('L1.11.ADP', 1), 'ROU': ('L1.12.ROU', 1),
               'LIAB_SEWA': ('L1.12.LIAB_SEWA', -1), 'UTANG_BANK': ('L1.12.PINJAMAN', -1), 'PREPAID': ('L1.12.PREPAID_SALDO', 1),
               'AKRUAL': ('L1.12.AKRUAL', -1), 'PROVISI': ('L1.12.PROVISI', -1), 'UTANG_GAJI': ('L1.9.UTANG_GAJI', -1),
               'UTANG_BPJS': ('L1.9.UTANG_BPJS', -1), 'UTANG_THR': ('L1.9.UTANG_THR', -1), 'UTANG_BONUS': ('L1.9.UTANG_BONUS', -1),
               'LIAB_IMBALAN': ('L1.9.LIAB_IMBALAN', -1), 'AKUM_OCI': ('L1.13.AKUM_OCI', -1), 'SALDO_LABA': ('L1.13.SALDO_LABA', -1)}
        for ak, (i, sg) in NER.items(): out[(ak, t)] = sg * tot(i, t)
        out[('LISTING', t)] = sum(v('L1.8.LISTING', u, c=c) for c in C for u in T if mi(u) <= mi(t))
        out[('UM_JUAL', t)] = -sum(v('L1.14.UM_PELANGGAN', t, c=c) for c in C)
        out[('UM_BELI', t)] = v('L1.14.UM_PEMASOK', t)
        out[('MODAL', t)] = -(sa('L1.13.MODAL') + sum(v('L1.13.SETOR_MODAL', u) for u in T if mi(u) <= mi(t)))
        out[('ASET_PAJAK_TANGGUHAN', t)] = v('L1.13.PAJAK_TANGGUHAN_SALDO', t)
        out[('UTANG_PPN', t)] = -(tot('L1.13.SALDO_PPN', t) + out[('PPN_MASUK', t)])          # saldo bruto: PPN masukan dikembalikan
        out[('UTANG_PPH', t)] = -(tot('L1.13.UTANG_PPH', t) + out[('PPH25', t)])               # saldo bruto: PPh 25 dikembalikan
    return out


def mesin():
    H = {}
    for r in csv.DictReader(open('/tmp/s7/f/OPS-32/hasil.csv', encoding='utf-8')):
        H[(r['id'], '|'.join(sorted(x for x in r['indeks'].split('|') if x)), r['periode'])] = r['nilai']
    TBm = {(r['akun'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/s7/f/OPS-32/tb_akhir.csv', encoding='utf-8'))}
    return H, TBm


def sama(a, b):
    try: return abs(float(a) - float(b)) <= max(0.5, 1e-9 * abs(float(b)))
    except (TypeError, ValueError): return False


if __name__ == '__main__':
    R = hitung(); H, TBm = mesin(); n = bad = 0
    for (i, ix), d in sorted(R.items()):
        for t, x in d.items():
            key = (i, '|'.join(sorted(y for y in ix.split('|') if y)), t)
            m = H.get(key); n += 1
            if not sama(m, x):
                bad += 1
                if bad <= 40: print('BEDA', i, ix, t, 'tangan', float(x), 'mesin', m)
    print(f'baris: {n} sel dibanding, {bad} beda')
    pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
    okl = sum(1 for i in pl for t in T if sama(H.get((i, '', t)), R.get((i, ''), {}).get(t)))
    print(f'POS-LAPORAN: {okl} dari {len(pl) * len(T)} cocok; tanpa hitung tangan:', [i for i in pl if (i, '') not in R])
    pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))] if len(sys.argv) < 2 else []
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
        x = TB.get((ak, t))
        if x is None:
            x = F(0)
        if not sama(m, x):
            bt += 1; print('TB BEDA', ak, t, 'tangan', float(x), 'mesin', m)
    print(f'TB: {nt} sel ({len(akun_m)} akun x {len(T)}), {bt} beda; akun tangan bukan di mesin:', sorted({a for a, _ in TB} - akun_m))
    # revisi 11: hubungan kontrol TB (bagian O.2), dari hitung tangan dan dari mesin
    kum = F(0)
    for t in T:
        kum += R[('L1.15.LABA_BERSIH', '')][t]
        for nm, S in (('tangan', {a: TB.get((a, t), F(0)) for a in akun_m}), ('mesin', {a: F(TBm[(a, t)]) for a in akun_m})):
            ner = sum(x for a, x in S.items() if JENIS[a] in ('aset', 'liabilitas', 'ekuitas')); lr = sum(x for a, x in S.items() if JENIS[a] in ('beban', 'pendapatan'))
            print(f"kontrol TB {t} {nm}: neraca {float(ner):.6f}; laba rugi + laba kumulatif - IDLE {float(lr + kum - S['IDLE']):.6f} (IDLE {float(S['IDLE']):.2f})")
