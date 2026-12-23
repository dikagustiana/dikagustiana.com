"""Uji unit mesin hitung dengan registry mini buatan sendiri.
Semua angka harapan dihitung tangan (rumus aritmetika di komentar), bukan disalin dari keluaran mesin.

Pakai: python3 -I uji/uji_mesin.py
"""
import sys, os, csv, tempfile, threading, traceback
from decimal import Decimal as D

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hitung as H

KOL = ["id", "lapis", "bagian", "label_id", "label_en", "satuan", "tipe", "arus_saldo", "rumus", "dimensi", "sifat",
       "basis_alokasi", "masuk_ke", "ue_node", "fsli_ref", "tie_ref", "langkah", "fsli", "akun_penampung", "sumber_aktual", "catatan"]


def R(i, tipe, rumus='', dim='-', arus='MEMO', satuan='-', masuk='', akun='', catatan='', basis='', sifat=''):
    return {'id': i, 'lapis': i[1], 'bagian': '0', 'label_id': i, 'label_en': i + ' en', 'satuan': satuan, 'tipe': tipe,
            'arus_saldo': arus, 'rumus': rumus, 'dimensi': dim, 'sifat': sifat, 'basis_alokasi': basis, 'masuk_ke': masuk,
            'ue_node': '', 'fsli_ref': '', 'tie_ref': '', 'langkah': '', 'fsli': '', 'akun_penampung': akun,
            'sumber_aktual': '', 'catatan': catatan}


KONSTANTA = [R('L1.0.NOL', 'KONSTANTA'), R('L1.0.SATU', 'KONSTANTA'), R('L1.0.BULAN_PER_TAHUN', 'KONSTANTA'),
             R('L1.1.PERIODE', 'DIMENSI', arus='TEKS', satuan='bulan'), R('L1.1.STATUS', 'ASUMSI', arus='TEKS', satuan='teks')]


def paket(rows, akun=()):
    d = tempfile.mkdtemp(prefix='ujimesin_')
    per = {}
    for r in KONSTANTA + rows:
        i = r['id']
        f = 'registry-L1.csv' if i.startswith('L1.') else ('registry-L2-IF.csv' if i.startswith('L2.IF.') else
            (f"registry-L2-{i.split('.')[1]}.csv" if i.startswith('L2.E') else 'registry-L3-X.csv'))
        per.setdefault(f, []).append(r)
    for f, rs in per.items():
        with open(os.path.join(d, f), 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, KOL)
            w.writeheader()
            for r in rs:
                w.writerow(r)
    with open(os.path.join(d, 'akun-tb-usulan.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['kunci', 'nama', 'lapis', 'jenis'])
        for a in akun:
            w.writerow(a)
    return H.Paket(d)


def masukan(periode=('2027-01',), status=None, hari=None):
    M = H.Masukan()
    for k, p in enumerate(periode):
        M.periode.append((p, (hari or {}).get(p), (status or {}).get(p, 'BP')))
    return M


def isi(M, i, nilai, indeks='', periode='*'):
    M.isian[(i, H.Masukan._idx(indeks), periode)] = H.baca_nilai(str(nilai))


def ang(M, x, lk, nama, atribut=None):
    M.anggota.setdefault((x, lk), []).append((nama, atribut or {}))


def v(m, i, idx=(), t=0):
    try:
        return m.nilai(i, tuple(idx), t)
    except H.Bergantung:
        return 'GALAT'


HASIL = []


def periksa(nama, dapat, harap, tol=D('1e-20')):
    if isinstance(harap, D) and isinstance(dapat, D):
        ok = abs(dapat - harap) <= tol
    else:
        ok = dapat == harap
    HASIL.append((nama, ok, dapat, harap))


# ------------------------------------------------------------------ kasus
def k01_jumlah():
    # PDPT[p] = VOL[p] * HARGA[p]; TOTAL = JUMLAH_p(PDPT[p])
    P = paket([R('L2.E1.PRODUK', 'DIMENSI', dim='p', arus='TEKS', catatan='A; B'),
               R('L2.E1.VOL', 'ASUMSI', dim='p'), R('L2.E1.HARGA', 'ASUMSI', dim='p'),
               R('L2.E1.PDPT', 'RUMUS', 'L2.E1.VOL[p] * L2.E1.HARGA[p]', dim='p'),
               R('L2.E1.TOTAL', 'RUMUS', 'JUMLAH_p(L2.E1.PDPT[p])')])
    M = masukan()
    isi(M, 'L2.E1.VOL', 10, 'p=A'); isi(M, 'L2.E1.VOL', 20, 'p=B')
    isi(M, 'L2.E1.HARGA', 3, 'p=A'); isi(M, 'L2.E1.HARGA', '4.5', 'p=B')
    m = H.Mesin(P, M)
    periksa('k01 PDPT[A] = 10*3', v(m, 'L2.E1.PDPT', ['A']), D(30))
    periksa('k01 PDPT[B] = 20*4.5', v(m, 'L2.E1.PDPT', ['B']), D(90))
    periksa('k01 TOTAL = 30+90 (anggota dari catatan DIMENSI)', v(m, 'L2.E1.TOTAL'), D(120))


def k02_fungsi_dimensi():
    # s urut hulu->hilir s1,s2,s3; U = 0.5, 0.9, 0.7; REJ = 0.1, 0.2, 0.5; VOL = 72
    # MAKS_s(U) = 0.9 ; ARGMAKS_s(U) = s2 ; PERTAMA_s(U) = 0.5
    # HILIR[s1] = 0.9*0.8*0.5 = 0.36 -> INPUT[s1] = 72/0.36 = 200
    # HILIR[s2] = 0.8*0.5 = 0.4      -> INPUT[s2] = 180 ;  HILIR[s3] = 0.5 -> INPUT[s3] = 144
    P = paket([R('L2.E2.STASIUN', 'DIMENSI', dim='s', arus='TEKS'),
               R('L2.E2.U', 'ASUMSI', dim='s'), R('L2.E2.REJ', 'ASUMSI', dim='s'), R('L2.E2.VOL', 'ASUMSI'),
               R('L2.E2.MX', 'RUMUS', 'MAKS_s(L2.E2.U[s])'), R('L2.E2.AM', 'RUMUS', 'ARGMAKS_s(L2.E2.U[s])', arus='TEKS'),
               R('L2.E2.PT', 'RUMUS', 'PERTAMA_s(L2.E2.U[s])'),
               R('L2.E2.INPUT', 'RUMUS', 'L2.E2.VOL / PRODUK_HILIR_s(L1.0.SATU - L2.E2.REJ[s])', dim='s'),
               R('L2.E2.INPUT_AWAL', 'RUMUS', 'PERTAMA_s(L2.E2.INPUT[s])')])
    M = masukan()
    for s in ('s1', 's2', 's3'):
        ang(M, 's', 'E2', s)
    for s, u, rj in (('s1', '0.5', '0.1'), ('s2', '0.9', '0.2'), ('s3', '0.7', '0.5')):
        isi(M, 'L2.E2.U', u, 's=' + s); isi(M, 'L2.E2.REJ', rj, 's=' + s)
    isi(M, 'L2.E2.VOL', 72)
    m = H.Mesin(P, M)
    periksa('k02 MAKS_s = 0.9', v(m, 'L2.E2.MX'), D('0.9'))
    periksa('k02 ARGMAKS_s = s2', v(m, 'L2.E2.AM'), 's2')
    periksa('k02 PERTAMA_s = 0.5', v(m, 'L2.E2.PT'), D('0.5'))
    periksa('k02 INPUT[s1] = 72/(0.9*0.8*0.5)', v(m, 'L2.E2.INPUT', ['s1']), D(200))
    periksa('k02 INPUT[s2] = 72/(0.8*0.5)', v(m, 'L2.E2.INPUT', ['s2']), D(180))
    periksa('k02 INPUT[s3] = 72/0.5', v(m, 'L2.E2.INPUT', ['s3']), D(144))
    periksa('k02 PERTAMA_s(INPUT) = 200', v(m, 'L2.E2.INPUT_AWAL'), D(200))


def k03_logika():
    # A kosong, B = 5
    # JIKA(KOSONG(A), B, A) = 5 ; MIN_BATAS(10, A) = 10 (batas kosong = tanpa batas) ; MIN_BATAS(10, B) = 5
    # MIN(SATU, B) = 1 ; MAKS(SATU, B) = 5 ; JIKA(SAMA(STATUS, BP), B, NOL) = 5 (bulan BP)
    # KOSONG(B) = salah -> JIKA(KOSONG(B), SATU, NOL) = 0
    P = paket([R('L1.3.A', 'ASUMSI'), R('L1.3.B', 'ASUMSI'), R('L1.3.C', 'ASUMSI'),
               R('L1.3.J', 'RUMUS', 'JIKA(KOSONG(L1.3.A), L1.3.B, L1.3.A)'),
               R('L1.3.MB1', 'RUMUS', 'MIN_BATAS(L1.3.C, L1.3.A)'), R('L1.3.MB2', 'RUMUS', 'MIN_BATAS(L1.3.C, L1.3.B)'),
               R('L1.3.MI', 'RUMUS', 'MIN(L1.0.SATU, L1.3.B)'), R('L1.3.MA', 'RUMUS', 'MAKS(L1.0.SATU, L1.3.B)'),
               R('L1.3.ST', 'RUMUS', 'JIKA(SAMA(L1.1.STATUS, BP), L1.3.B, L1.0.NOL)'),
               R('L1.3.KB', 'RUMUS', 'JIKA(KOSONG(L1.3.B), L1.0.SATU, L1.0.NOL)'),
               R('L1.3.AN', 'RUMUS', 'L1.3.A + L1.3.B')])
    M = masukan()
    isi(M, 'L1.3.B', 5); isi(M, 'L1.3.C', 10)
    m = H.Mesin(P, M)
    periksa('k03 JIKA(KOSONG(A),B,A) = 5', v(m, 'L1.3.J'), D(5))
    periksa('k03 MIN_BATAS(10, kosong) = 10', v(m, 'L1.3.MB1'), D(10))
    periksa('k03 MIN_BATAS(10, 5) = 5', v(m, 'L1.3.MB2'), D(5))
    periksa('k03 MIN(1,5) = 1', v(m, 'L1.3.MI'), D(1))
    periksa('k03 MAKS(1,5) = 5', v(m, 'L1.3.MA'), D(5))
    periksa('k03 SAMA(STATUS, BP) benar -> 5', v(m, 'L1.3.ST'), D(5))
    periksa('k03 KOSONG(B) salah -> 0', v(m, 'L1.3.KB'), D(0))
    periksa('k03 kosong dihitung nol: A + B = 0 + 5', v(m, 'L1.3.AN'), D(5))


def k04_awal():
    # SALDO = AWAL(SALDO) + MASUK - KELUAR ; saldo awal 100
    # Jan 100+10-5 = 105 ; Feb 105+20-5 = 120 ; Mar 120+30-5 = 145
    # DELTA = SALDO - AWAL(SALDO): Jan 5, Feb 15, Mar 25
    P = paket([R('L1.12.MASUK', 'ASUMSI', arus='ARUS'), R('L1.12.KELUAR', 'ASUMSI', arus='ARUS'),
               R('L1.12.SALDO', 'RUMUS', 'AWAL(L1.12.SALDO) + L1.12.MASUK - L1.12.KELUAR', arus='SALDO'),
               R('L1.12.DELTA', 'RUMUS', 'L1.12.SALDO - AWAL(L1.12.SALDO)')])
    M = masukan(('2027-01', '2027-02', '2027-03'))
    M.saldo_awal[('L1.12.SALDO', frozenset())] = D(100)
    for p, a in (('2027-01', 10), ('2027-02', 20), ('2027-03', 30)):
        isi(M, 'L1.12.MASUK', a, '', p)
    isi(M, 'L1.12.KELUAR', 5)
    m = H.Mesin(P, M)
    for t, h in enumerate((105, 120, 145)):
        periksa(f'k04 SALDO bulan {t + 1} = {h}', v(m, 'L1.12.SALDO', (), t), D(h))
    periksa('k04 DELTA Mar = 145-120', v(m, 'L1.12.DELTA', (), 2), D(25))


def k05_ytd():
    # Horizon 2026-12 .. 2027-03, X = 1,2,3,4
    # YTD: Des = 1 (bulan sebelum horizon tidak ada), Jan = 2 (tahun baru), Feb = 2+3 = 5, Mar = 5+4 = 9
    # PPH_YTD (ASUMSI) = 10, 4, 9, 15 ; PPH = PPH_YTD - SEBELUM_YTD(PPH_YTD)
    #   Des: 10 - saldo pembuka (kosong = 0) = 10 ; Jan: 4 - 0 (Januari) = 4 ; Feb: 9 - 4 = 5 ; Mar: 15 - 9 = 6
    P = paket([R('L1.13.X', 'ASUMSI'), R('L1.13.Y', 'RUMUS', 'YTD(L1.13.X)'),
               R('L1.13.PPH_YTD', 'ASUMSI'), R('L1.13.PPH', 'RUMUS', 'L1.13.PPH_YTD - SEBELUM_YTD(L1.13.PPH_YTD)')])
    per = ('2026-12', '2027-01', '2027-02', '2027-03')
    M = masukan(per)
    for p, x, y in zip(per, (1, 2, 3, 4), (10, 4, 9, 15)):
        isi(M, 'L1.13.X', x, '', p); isi(M, 'L1.13.PPH_YTD', y, '', p)
    m = H.Mesin(P, M)
    for t, h in enumerate((1, 2, 5, 9)):
        periksa(f'k05 YTD {per[t]} = {h}', v(m, 'L1.13.Y', (), t), D(h))
    for t, h in enumerate((10, 4, 5, 6)):
        periksa(f'k05 PPH bulanan {per[t]} = {h}', v(m, 'L1.13.PPH', (), t), D(h))


def k06_kalender():
    # Horizon 2027-01..03, hari_kalender Feb diisi 29 (sengaja beda dari kalender) untuk membuktikan dibaca dari periode.csv
    # BULAN_KE = 1,2,3 ; BULAN_PERTAMA benar hanya Jan ; HARI: 31, 29, 31
    # THR: BULAN_THR = 2 ; UTANG = AWAL(UTANG) + THR - BAYAR ; THR = 10 tiap bulan
    #   BAYAR = JIKA(SAMA(BULAN_KE(PERIODE), BULAN_THR), AWAL(UTANG) + THR, 0)
    #   Jan: BAYAR 0, UTANG 10 ; Feb: BAYAR 10+10 = 20, UTANG 10+10-20 = 0 ; Mar: BAYAR 0, UTANG 10
    P = paket([R('L1.1.BK', 'RUMUS', 'BULAN_KE(L1.1.PERIODE)'),
               R('L1.1.BP1', 'RUMUS', 'JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.0.SATU, L1.0.NOL)'),
               R('L1.1.HARI_KAL', 'RUMUS', 'HARI_DALAM_BULAN(L1.1.PERIODE)'),
               R('L1.9.BULAN_THR', 'ASUMSI', arus='TEKS', satuan='bulan'), R('L1.9.THR', 'ASUMSI'),
               R('L1.9.BAYAR', 'RUMUS', 'JIKA(SAMA(BULAN_KE(L1.1.PERIODE), L1.9.BULAN_THR), AWAL(L1.9.UTANG) + L1.9.THR, L1.0.NOL)'),
               R('L1.9.UTANG', 'RUMUS', 'AWAL(L1.9.UTANG) + L1.9.THR - L1.9.BAYAR', arus='SALDO')])
    M = masukan(('2027-01', '2027-02', '2027-03'), hari={'2027-02': 29})
    isi(M, 'L1.9.BULAN_THR', 2); isi(M, 'L1.9.THR', 10)
    m = H.Mesin(P, M)
    for t in range(3):
        periksa(f'k06 BULAN_KE bulan {t + 1}', v(m, 'L1.1.BK', (), t), D(t + 1))
        periksa(f'k06 BULAN_PERTAMA bulan {t + 1}', v(m, 'L1.1.BP1', (), t), D(1 if t == 0 else 0))
    for t, h in enumerate((31, 29, 31)):
        periksa(f'k06 HARI_DALAM_BULAN bulan {t + 1} = {h}', v(m, 'L1.1.HARI_KAL', (), t), D(h))
    for t, (b, u) in enumerate(((0, 10), (20, 0), (0, 10))):
        periksa(f'k06 BAYAR_THR bulan {t + 1} = {b}', v(m, 'L1.9.BAYAR', (), t), D(b))
        periksa(f'k06 UTANG_THR bulan {t + 1} = {u}', v(m, 'L1.9.UTANG', (), t), D(u))


def k07_nilai_kini():
    # NILAI_KINI(100, 0.12/12, 12): anuitas DI MUKA (KEBIJAKAN K-64 / T-06) = jumlah 100/1.01^k, k=0..11
    #   = 100 + 99.0099... + ... = 1136.763..., dijumlah satu per satu di sini
    # NILAI_KINI(100, 0, 12) = 100*12 = 1200
    P = paket([R('L1.12.SEWA', 'ASUMSI'), R('L1.12.R', 'ASUMSI'), R('L1.12.N', 'ASUMSI'), R('L1.12.R0', 'ASUMSI'),
               R('L1.12.PV', 'RUMUS', 'NILAI_KINI(L1.12.SEWA, L1.12.R / L1.0.BULAN_PER_TAHUN, L1.12.N)'),
               R('L1.12.PV0', 'RUMUS', 'NILAI_KINI(L1.12.SEWA, L1.12.R0, L1.12.N)')])
    M = masukan()
    isi(M, 'L1.12.SEWA', 100); isi(M, 'L1.12.R', '0.12'); isi(M, 'L1.12.N', 12); isi(M, 'L1.12.R0', 0)
    m = H.Mesin(P, M)
    harap = sum((D(100) / (D('1.01') ** k) for k in range(0, 12)), D(0))  # 1136.7628...
    periksa('k07 NILAI_KINI di muka 100, 1%/bln, 12 bln = jumlah faktor diskonto k=0..11', v(m, 'L1.12.PV'), harap, D('1e-25'))
    periksa('k07 NILAI_KINI tingkat nol = 1200', v(m, 'L1.12.PV0'), D(1200))


def k08_garis_lurus():
    # Jendela: 1200 / 12, mulai 2027-02 ; Jan 0, Feb 100, Mar 100, Apr 100 ; mulai kosong -> 0
    # Kohort (mulai = L1.1.PERIODE): BAYAR Jan 120, Feb 0, Mar 60 ; masa 3
    #   Jan 120/3 = 40 ; Feb 40 ; Mar 40 + 60/3 = 60 ; Apr (kohort Jan habis) 20
    P = paket([R('L1.11.HARGA', 'ASUMSI'), R('L1.11.UMUR', 'ASUMSI'), R('L1.11.MULAI', 'ASUMSI', arus='TEKS', satuan='bulan'),
               R('L1.11.MULAI2', 'ASUMSI', arus='TEKS', satuan='bulan'),
               R('L1.11.PENY', 'RUMUS', 'GARIS_LURUS(L1.11.HARGA, L1.11.UMUR, L1.11.MULAI)'),
               R('L1.11.PENY2', 'RUMUS', 'GARIS_LURUS(L1.11.HARGA, L1.11.UMUR, L1.11.MULAI2)'),
               R('L1.12.BAYAR', 'ASUMSI'), R('L1.12.MASA', 'ASUMSI'),
               R('L1.12.AMORT', 'RUMUS', 'GARIS_LURUS(L1.12.BAYAR, L1.12.MASA, L1.1.PERIODE)')])
    per = ('2027-01', '2027-02', '2027-03', '2027-04')
    M = masukan(per)
    isi(M, 'L1.11.HARGA', 1200); isi(M, 'L1.11.UMUR', 12); isi(M, 'L1.11.MULAI', '2027-02')
    isi(M, 'L1.12.MASA', 3)
    for p, b in zip(per, (120, 0, 60, 0)):
        isi(M, 'L1.12.BAYAR', b, '', p)
    m = H.Mesin(P, M)
    for t, h in enumerate((0, 100, 100, 100)):
        periksa(f'k08 GARIS_LURUS jendela {per[t]} = {h}', v(m, 'L1.11.PENY', (), t), D(h))
    periksa('k08 GARIS_LURUS mulai kosong = 0', v(m, 'L1.11.PENY2', (), 1), D(0))
    for t, h in enumerate((40, 40, 60, 20)):
        periksa(f'k08 GARIS_LURUS kohort {per[t]} = {h}', v(m, 'L1.12.AMORT', (), t), D(h))


def k09_indeks():
    # INDEKS_KUMULATIF(x), x = 0.1, 0, 0.2 -> 1.1 ; 1.1 ; 1.1*1.2 = 1.32
    P = paket([R('L1.1.INFLASI', 'ASUMSI'), R('L1.1.IDX', 'RUMUS', 'INDEKS_KUMULATIF(L1.1.INFLASI)')])
    per = ('2027-01', '2027-02', '2027-03')
    M = masukan(per)
    for p, x in zip(per, ('0.1', '0', '0.2')):
        isi(M, 'L1.1.INFLASI', x, '', p)
    m = H.Mesin(P, M)
    for t, h in enumerate(('1.1', '1.1', '1.32')):
        periksa(f'k09 INDEKS_KUMULATIF bulan {t + 1} = {h}', v(m, 'L1.1.IDX', (), t), D(h))


def k10_selektor_anggota():
    # HC[k]: LANGSUNG 10, UMUM 5
    # X (skalar) = HC[k=LANGSUNG] = 10
    # Y[k] = HC[k] - HC[k=LANGSUNG]: di LANGSUNG 10-10 = 0 ; di UMUM rujukan beranggota tetap tidak ikut -> 5 - 0 = 5
    # Z = JUMLAH_k(HC[k=UMUM]) = 5 (hanya ikut di UMUM)
    P = paket([R('L1.9.KELOMPOK', 'DIMENSI', dim='k', arus='TEKS', catatan='LANGSUNG, UMUM'),
               R('L1.9.HC', 'ASUMSI', dim='k'), R('L1.9.X', 'RUMUS', 'L1.9.HC[k=LANGSUNG]'),
               R('L1.9.Y', 'RUMUS', 'L1.9.HC[k] - L1.9.HC[k=LANGSUNG]', dim='k'),
               R('L1.9.Z', 'RUMUS', 'JUMLAH_k(L1.9.HC[k=UMUM])')])
    M = masukan()
    isi(M, 'L1.9.HC', 10, 'k=LANGSUNG'); isi(M, 'L1.9.HC', 5, 'k=UMUM')
    m = H.Mesin(P, M)
    periksa('k10 HC[k=LANGSUNG] = 10', v(m, 'L1.9.X'), D(10))
    periksa('k10 Y[LANGSUNG] = 10-10', v(m, 'L1.9.Y', ['LANGSUNG']), D(0))
    periksa('k10 Y[UMUM] = 5 - 0 (selektor hanya ikut di anggotanya)', v(m, 'L1.9.Y', ['UMUM']), D(5))
    periksa('k10 JUMLAH_k(HC[k=UMUM]) = 5', v(m, 'L1.9.Z'), D(5))


def k11_selektor_atribut():
    # a1 PABRIK 10 (isian), a2 UMUM 20 (isian), a3 PABRIK 30 (atribut di anggota.csv, bukan isian)
    # PENY_TUJUAN[u] = JUMLAH_a(PENY[a: TUJUAN=u]) -> PABRIK 10+30 = 40, JUAL 0, UMUM 20
    # f1 REVOLVER 100, f2 BERJANGKA 50: REV = JUMLAH_f(SALDO[f: JENIS=REVOLVER]) = 100
    P = paket([R('L1.10.TUJUAN_D', 'DIMENSI', dim='u', arus='TEKS', catatan='PABRIK; JUAL; UMUM'),
               R('L1.11.ASET', 'DIMENSI', dim='a', arus='TEKS'),
               R('L1.11.TUJUAN', 'ASUMSI', dim='a', arus='TEKS'), R('L1.11.PENY', 'ASUMSI', dim='a'),
               R('L1.11.PENY_TUJUAN', 'RUMUS', 'JUMLAH_a(L1.11.PENY[a: L1.11.TUJUAN=u])', dim='u'),
               R('L1.12.FASILITAS', 'DIMENSI', dim='f', arus='TEKS'),
               R('L1.12.JENIS', 'ASUMSI', dim='f', arus='TEKS'), R('L1.12.SALDO', 'ASUMSI', dim='f'),
               R('L1.12.REV', 'RUMUS', 'JUMLAH_f(L1.12.SALDO[f: L1.12.JENIS=REVOLVER])')])
    M = masukan()
    ang(M, 'a', 'L1', 'a1'); ang(M, 'a', 'L1', 'a2'); ang(M, 'a', 'L1', 'a3', {'TUJUAN': 'PABRIK'})
    ang(M, 'f', 'L1', 'f1'); ang(M, 'f', 'L1', 'f2')
    isi(M, 'L1.11.TUJUAN', 'PABRIK', 'a=a1'); isi(M, 'L1.11.TUJUAN', 'UMUM', 'a=a2')
    for a, x in (('a1', 10), ('a2', 20), ('a3', 30)):
        isi(M, 'L1.11.PENY', x, 'a=' + a)
    isi(M, 'L1.12.JENIS', 'REVOLVER', 'f=f1'); isi(M, 'L1.12.JENIS', 'BERJANGKA', 'f=f2')
    isi(M, 'L1.12.SALDO', 100, 'f=f1'); isi(M, 'L1.12.SALDO', 50, 'f=f2')
    m = H.Mesin(P, M)
    periksa('k11 PENY_TUJUAN[PABRIK] = 10+30', v(m, 'L1.11.PENY_TUJUAN', ['PABRIK']), D(40))
    periksa('k11 PENY_TUJUAN[JUAL] = 0', v(m, 'L1.11.PENY_TUJUAN', ['JUAL']), D(0))
    periksa('k11 PENY_TUJUAN[UMUM] = 20', v(m, 'L1.11.PENY_TUJUAN', ['UMUM']), D(20))
    periksa('k11 JUMLAH_f(SALDO[f: JENIS=REVOLVER]) = 100', v(m, 'L1.12.REV'), D(100))


def k12_masuk_ke():
    # Anggota dari catatan DIMENSI lapis 3 yang masuk_ke DIMENSI engine (tanpa anggota.csv):
    #   p = roti; kue      m = tepung; minyak goreng; gula
    # KELOMPOK[m]: tepung ADONAN, gula ADONAN, minyak goreng MINYAK
    # RESEP_ADONAN[p,m] (L3 ASUMSI) masuk_ke RESEP[p,m: KELOMPOK=ADONAN]; MINYAK_PAK[p] masuk_ke RESEP[p,m=minyak goreng]
    #   RESEP_ADONAN: roti/tepung 2, roti/gula 1, kue/tepung 3, kue/gula 4 ; MINYAK_PAK: roti 0.5, kue 0.7
    # Sel RESEP lain diisi isian engine (tidak ada di sini).
    # BIAYA[p] = JUMLAH_m(RESEP[p,m] * HARGA[m]); HARGA: tepung 10, gula 20, minyak goreng 100
    #   roti = 2*10 + 1*20 + 0.5*100 = 90 ; kue = 3*10 + 4*20 + 0.7*100 = 180
    # TRADE[c] (L3) masuk_ke DISKON[p,c] tanpa selektor: siaran ke semua p. c = ritel; daring ; TRADE ritel 0.1
    #   DISKON[kue, ritel] = 0.1
    P = paket([R('L2.E2.PRODUK', 'DIMENSI', dim='p', arus='TEKS'), R('L2.E2.BAHAN', 'DIMENSI', dim='m', arus='TEKS'),
               R('L2.E2.KANAL', 'DIMENSI', dim='c', arus='TEKS'),
               R('L2.E2.RESEP', 'ASUMSI', dim='p,m'), R('L2.E2.HARGA', 'ASUMSI', dim='m'),
               R('L2.E2.BIAYA', 'RUMUS', 'JUMLAH_m(L2.E2.RESEP[p,m] * L2.E2.HARGA[m])', dim='p'),
               R('L2.E2.DISKON', 'ASUMSI', dim='p,c'),
               R('L3.X.PRODUK', 'DIMENSI', dim='p', arus='TEKS', masuk='L2.E2.PRODUK', catatan='roti; kue. Satuan unit = pak'),
               R('L3.X.BAHAN', 'DIMENSI', dim='m', arus='TEKS', masuk='L2.E2.BAHAN', catatan='Tepung; minyak goreng; gula'),
               R('L3.X.KANAL', 'DIMENSI', dim='c', arus='TEKS', masuk='L2.E2.KANAL', catatan='ritel; daring'),
               R('L3.X.KELOMPOK', 'ASUMSI', dim='m', arus='TEKS'),
               R('L3.X.RESEP_ADONAN', 'ASUMSI', dim='p,m', masuk='L2.E2.RESEP[p,m: L3.X.KELOMPOK=ADONAN]'),
               R('L3.X.MINYAK_PAK', 'ASUMSI', dim='p', masuk='L2.E2.RESEP[p,m=minyak goreng]'),
               R('L3.X.TRADE', 'ASUMSI', dim='c', masuk='L2.E2.DISKON')])
    M = masukan()
    for mm, k in (('tepung', 'ADONAN'), ('gula', 'ADONAN'), ('minyak goreng', 'MINYAK')):
        isi(M, 'L3.X.KELOMPOK', k, 'm=' + mm)
    for p, mm, x in (('roti', 'tepung', 2), ('roti', 'gula', 1), ('kue', 'tepung', 3), ('kue', 'gula', 4)):
        isi(M, 'L3.X.RESEP_ADONAN', x, f'p={p}|m={mm}')
    isi(M, 'L3.X.MINYAK_PAK', '0.5', 'p=roti'); isi(M, 'L3.X.MINYAK_PAK', '0.7', 'p=kue')
    for mm, x in (('tepung', 10), ('gula', 20), ('minyak goreng', 100)):
        isi(M, 'L2.E2.HARGA', x, 'm=' + mm)
    isi(M, 'L3.X.TRADE', '0.1', 'c=ritel')
    m = H.Mesin(P, M)
    periksa('k12 anggota m dari catatan lapis 3', m.anggota('E2', 'm'), ['Tepung', 'minyak goreng', 'gula'])
    periksa('k12 anggota p (kalimat ekor dibuang)', m.anggota('E2', 'p'), ['roti', 'kue'])
    periksa('k12 RESEP[roti, minyak goreng] dari MINYAK_PAK = 0.5', v(m, 'L2.E2.RESEP', ['roti', 'minyak goreng']), D('0.5'))
    periksa('k12 RESEP[kue, Tepung] dari RESEP_ADONAN (saringan atribut) = 3', v(m, 'L2.E2.RESEP', ['kue', 'Tepung']), D(3))
    periksa('k12 BIAYA[roti] = 2*10+1*20+0.5*100', v(m, 'L2.E2.BIAYA', ['roti']), D(90))
    periksa('k12 BIAYA[kue] = 3*10+4*20+0.7*100', v(m, 'L2.E2.BIAYA', ['kue']), D(180))
    periksa('k12 DISKON[kue, ritel] siaran dari TRADE[ritel] = 0.1', v(m, 'L2.E2.DISKON', ['kue', 'ritel']), D('0.1'))
    periksa('k12 DISKON[roti, daring] = kosong', v(m, 'L2.E2.DISKON', ['roti', 'daring']), None)


def k13_sirkular():
    # A = B + SATU ; B = A * SATU  -> sirkular dalam satu bulan: galat, bukan nol
    # C = AWAL(D) + X ; D = C (AWAL memutus) ; X = 1 tiap bulan: Jan C = 0+1 = 1, Feb C = 1+1 = 2
    P = paket([R('L1.3.A', 'RUMUS', 'L1.3.B + L1.0.SATU'), R('L1.3.B', 'RUMUS', 'L1.3.A * L1.0.SATU'),
               R('L1.3.X', 'ASUMSI'), R('L1.3.C', 'RUMUS', 'AWAL(L1.3.D) + L1.3.X'), R('L1.3.D', 'RUMUS', 'L1.3.C')])
    M = masukan(('2027-01', '2027-02'))
    isi(M, 'L1.3.X', 1)
    m = H.Mesin(P, M)
    periksa('k13 A sirkular -> GALAT', v(m, 'L1.3.A'), 'GALAT')
    periksa('k13 B sirkular -> GALAT', v(m, 'L1.3.B'), 'GALAT')
    periksa('k13 galat sirkular tercatat', any(g[0] == 'sirkular' for g in m.galat), True)
    stat = m.sirkular_statis()
    periksa('k13 deteksi statis {A,B}', stat, [['L1.3.A', 'L1.3.B']])
    periksa('k13 AWAL memutus: C Feb = (0+1)+1', v(m, 'L1.3.C', (), 1), D(2))


def k14_bagi_nol():
    # R = X / Y, Y = 0 -> galat berisi id dan sel ; T = R + X ikut GALAT
    # G = JIKA(SAMA(Y, NOL), NOL, X / Y) dijaga rumus -> 0, tanpa galat
    # mode bagi_nol='nol': R = 0, dicatat 'bagi-nol'
    rows = [R('L1.3.X', 'ASUMSI'), R('L1.3.Y', 'ASUMSI'), R('L1.3.R', 'RUMUS', 'L1.3.X / L1.3.Y'),
            R('L1.3.T', 'RUMUS', 'L1.3.R + L1.3.X'), R('L1.3.G', 'RUMUS', 'JIKA(SAMA(L1.3.Y, L1.0.NOL), L1.0.NOL, L1.3.X / L1.3.Y)')]
    P = paket(rows)
    M = masukan()
    isi(M, 'L1.3.X', 7); isi(M, 'L1.3.Y', 0)
    m = H.Mesin(P, M)
    periksa('k14 X/0 -> GALAT', v(m, 'L1.3.R'), 'GALAT')
    periksa('k14 galat menyebut id dan periode', [g for g in m.galat if g[0] == 'galat'][0][:4], ('galat', 'L1.3.R', '', '2027-01'))
    periksa('k14 turunan ikut GALAT', v(m, 'L1.3.T'), 'GALAT')
    periksa('k14 dijaga JIKA -> 0', v(m, 'L1.3.G'), D(0))
    m2 = H.Mesin(P, M, bagi_nol='nol')
    periksa('k14 mode nol: R = 0 dan tercatat', (v(m2, 'L1.3.R'), any(g[0] == 'bagi-nol' for g in m2.galat)), (D(0), True))


def k15_pool():
    # SUSUN_g(POOL_A, POOL_B): g = [POOL_A, POOL_B] (catatan kosong -> nama dari argumen)
    # POOL_A basis JAM_ORANG = 100 ; POOL_B basis LUAS = 60
    # JAM: p1 3, p2 1 ; LUAS: p1 1, p2 2
    # DRIVER[g,p] = PILIH_BASIS(...) ; ALOKASI = POOL[g] * DRIVER / JUMLAH_p(DRIVER)
    #   A: p1 100*3/4 = 75, p2 25 ; B: p1 60*1/3 = 20, p2 40 ; TOTAL[p1] = 95, [p2] = 65
    P = paket([R('L2.E1.PRODUK', 'DIMENSI', dim='p', arus='TEKS', catatan='p1; p2'),
               R('L2.E1.POOL', 'DIMENSI', dim='g', arus='TEKS'),
               R('L2.E1.POOL_A', 'ASUMSI', basis='JAM_ORANG', sifat='TETAP'), R('L2.E1.POOL_B', 'ASUMSI', basis='LUAS', sifat='TETAP'),
               R('L2.E1.POOL_NILAI', 'RUMUS', 'SUSUN_g(L2.E1.POOL_A, L2.E1.POOL_B)', dim='g'),
               R('L2.E1.JAM', 'ASUMSI', dim='p'), R('L2.E1.MESIN', 'ASUMSI', dim='p'), R('L2.E1.VOL', 'ASUMSI', dim='p'),
               R('L2.E1.LUAS', 'ASUMSI', dim='p'),
               R('L2.E1.DRIVER', 'RUMUS', 'PILIH_BASIS(L2.E1.POOL_NILAI[g], L2.E1.JAM[p], L2.E1.MESIN[p], L2.E1.VOL[p], L2.E1.LUAS[p])', dim='g,p'),
               R('L2.E1.ALOKASI', 'RUMUS', 'L2.E1.POOL_NILAI[g] * L2.E1.DRIVER[g,p] / JUMLAH_p(L2.E1.DRIVER[g,p])', dim='g,p'),
               R('L2.E1.TOTAL', 'RUMUS', 'JUMLAH_g(L2.E1.ALOKASI[g,p])', dim='p')])
    M = masukan()
    isi(M, 'L2.E1.POOL_A', 100); isi(M, 'L2.E1.POOL_B', 60)
    for p, j, l in (('p1', 3, 1), ('p2', 1, 2)):
        isi(M, 'L2.E1.JAM', j, 'p=' + p); isi(M, 'L2.E1.LUAS', l, 'p=' + p)
        isi(M, 'L2.E1.MESIN', 999, 'p=' + p); isi(M, 'L2.E1.VOL', 999, 'p=' + p)
    m = H.Mesin(P, M)
    periksa('k15 anggota g dari argumen SUSUN', m.anggota('E1', 'g'), ['POOL_A', 'POOL_B'])
    periksa('k15 ALOKASI[A,p1] = 100*3/4', v(m, 'L2.E1.ALOKASI', ['POOL_A', 'p1']), D(75))
    periksa('k15 ALOKASI[B,p1] = 60*1/3', v(m, 'L2.E1.ALOKASI', ['POOL_B', 'p1']), D(20))
    periksa('k15 TOTAL[p1] = 75+20', v(m, 'L2.E1.TOTAL', ['p1']), D(95))
    periksa('k15 TOTAL[p2] = 25+40', v(m, 'L2.E1.TOTAL', ['p2']), D(65))


def k16_berikut():
    # X = 10, 20, 30 ; STOK = BERIKUT(X) * HARI / HARI_KAL ; HARI = 31, HARI_KAL dari kalender (31, 28, 31)
    #   Jan 20*31/31 = 20 ; Feb 30*31/28 ; Mar (bulan terakhir: nilai bulan itu) 30*31/31 = 30
    P = paket([R('L1.1.HARI_KAL', 'RUMUS', 'HARI_DALAM_BULAN(L1.1.PERIODE)'), R('L2.E1.X', 'ASUMSI'), R('L2.E1.HARI', 'ASUMSI'),
               R('L2.E1.STOK', 'RUMUS', 'BERIKUT(L2.E1.X) * L2.E1.HARI / L1.1.HARI_KAL')])
    per = ('2027-01', '2027-02', '2027-03')
    M = masukan(per)
    for p, x in zip(per, (10, 20, 30)):
        isi(M, 'L2.E1.X', x, '', p)
    isi(M, 'L2.E1.HARI', 31)
    m = H.Mesin(P, M)
    periksa('k16 BERIKUT Jan = 20', v(m, 'L2.E1.STOK', (), 0), D(20))
    periksa('k16 BERIKUT Feb = 30*31/28', v(m, 'L2.E1.STOK', (), 1), D(30) * D(31) / D(28))
    periksa('k16 BERIKUT bulan terakhir = 30', v(m, 'L2.E1.STOK', (), 2), D(30))


def k17_aktual():
    # Jan AKTUAL, Feb BP. AKT (AKTUAL Rp) diisi 5 untuk semua bulan -> berlaku hanya Jan
    # NILAI = JIKA(SAMA(STATUS, AKTUAL), AKT, BPV) ; BPV = 9 -> Jan 5, Feb 9 ; AKT di Feb kosong
    # TGL (AKTUAL TEKS, data register) berlaku di semua bulan
    # HARGA_AWAL (AKTUAL register, hanya dirujuk di cabang BULAN_PERTAMA) tetap berlaku walau bulan BP (§8, K-60):
    #   HARGA = JIKA(BULAN_PERTAMA, HARGA_AWAL, AWAL(HARGA)) + RIL ; HARGA_AWAL 100, RIL 1 -> Jan 101, Feb 102
    P = paket([R('L1.16.AKT', 'AKTUAL', arus='SALDO', satuan='Rp'), R('L1.16.BPV', 'ASUMSI'),
               R('L1.11.HARGA_AWAL', 'AKTUAL', arus='SALDO', satuan='Rp'), R('L1.11.RIL', 'ASUMSI'),
               R('L1.11.HARGA', 'RUMUS', 'JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.11.HARGA_AWAL, AWAL(L1.11.HARGA)) + L1.11.RIL', arus='SALDO'),
               R('L1.16.TGL', 'AKTUAL', arus='TEKS', satuan='tanggal'),
               R('L1.16.NILAI', 'RUMUS', 'JIKA(SAMA(L1.1.STATUS, AKTUAL), L1.16.AKT, L1.16.BPV)')])
    M = masukan(('2027-01', '2027-02'), status={'2027-01': 'AKTUAL'})
    isi(M, 'L1.16.AKT', 5); isi(M, 'L1.16.BPV', 9); isi(M, 'L1.16.TGL', '2020-05')
    isi(M, 'L1.11.HARGA_AWAL', 100); isi(M, 'L1.11.RIL', 1)
    M2 = masukan(('2027-01', '2027-02'))
    M2.isian = dict(M.isian)
    m2 = H.Mesin(P, M2)
    periksa('k17 register pembuka AKTUAL dipakai di bulan BP: HARGA Jan = 100+1', v(m2, 'L1.11.HARGA', (), 0), D(101))
    periksa('k17 HARGA Feb = 101+1', v(m2, 'L1.11.HARGA', (), 1), D(102))
    m = H.Mesin(P, M)
    periksa('k17 bulan AKTUAL memakai aktual = 5', v(m, 'L1.16.NILAI', (), 0), D(5))
    periksa('k17 bulan BP memakai BP = 9', v(m, 'L1.16.NILAI', (), 1), D(9))
    periksa('k17 AKTUAL Rp kosong di bulan BP', v(m, 'L1.16.AKT', (), 1), None)
    periksa('k17 AKTUAL teks register berlaku di bulan BP', v(m, 'L1.16.TGL', (), 1), D(2020 * 12 + 4))


def k18_tb():
    # Akun: KAS (aset), MODAL (ekuitas), PDPT (pendapatan), BEBAN (beban)
    # tb_awal KAS 100, MODAL -100 ; saldo_awal KAS_SALDO 100
    # TERIMA (ARUS, akun KAS) Jan 50 Feb 10 ; BAYAR (ARUS, akun KAS) Jan 20 Feb 40
    # KAS_SALDO = AWAL(KAS_SALDO) + TERIMA - BAYAR (SALDO, akun KAS) -> tanda BAYAR = -1 dibaca dari rumus SALDO
    #   TB KAS: Jan 100+50-20 = 130 ; Feb 130+10-40 = 100 ; SALDO: 130, 100 -> beda 0
    # PDPT (ARUS, akun PDPT) = TERIMA -> TB debit-positif: Jan -50, Feb -60 ; BEBAN (ARUS) = BAYAR -> Jan 20, Feb 60
    akun = [('KAS', 'Kas dan bank', '1', 'aset'), ('MODAL', 'Modal saham', '1', 'ekuitas'),
            ('PDPT', 'Pendapatan usaha', '1', 'pendapatan'), ('BEBAN', 'Beban usaha', '1', 'beban')]
    P = paket([R('L1.14.TERIMA', 'ASUMSI', arus='ARUS', satuan='Rp', akun='TB:Kas dan bank'),
               R('L1.14.BAYAR', 'ASUMSI', arus='ARUS', satuan='Rp', akun='TB:Kas dan bank'),
               R('L1.14.KAS_SALDO', 'RUMUS', 'AWAL(L1.14.KAS_SALDO) + L1.14.TERIMA - L1.14.BAYAR', arus='SALDO', satuan='Rp', akun='TB:Kas dan bank'),
               R('L1.15.PDPT', 'RUMUS', 'L1.14.TERIMA', arus='ARUS', satuan='Rp', akun='TB:Pendapatan usaha'),
               R('L1.15.BEBAN', 'RUMUS', 'L1.14.BAYAR', arus='ARUS', satuan='Rp', akun='TB:Beban usaha')], akun)
    M = masukan(('2027-01', '2027-02'))
    M.tb_awal = {'KAS': D(100), 'MODAL': D(-100)}
    M.saldo_awal[('L1.14.KAS_SALDO', frozenset())] = D(100)
    for p, a, b in (('2027-01', 50, 20), ('2027-02', 10, 40)):
        isi(M, 'L1.14.TERIMA', a, '', p); isi(M, 'L1.14.BAYAR', b, '', p)
    m = H.Mesin(P, M)
    m.jalankan()
    d = tempfile.mkdtemp(prefix='ujitb_')
    m.tulis(d)
    tb = {(r['akun'], r['periode']): D(r['nilai']) for r in csv.DictReader(open(os.path.join(d, 'tb_akhir.csv')))}
    rk = {(r['akun'], r['periode']): D(r['beda']) for r in csv.DictReader(open(os.path.join(d, 'tb_rekon.csv')))}
    periksa('k18 TB KAS Jan = 100+50-20', tb[('KAS', '2027-01')], D(130))
    periksa('k18 TB KAS Feb = 130+10-40', tb[('KAS', '2027-02')], D(100))
    periksa('k18 rekon KAS ARUS vs SALDO beda 0', rk[('KAS', '2027-02')], D(0))
    periksa('k18 TB PDPT Feb = -(50+10)', tb[('PDPT', '2027-02')], D(-60))
    periksa('k18 TB BEBAN Feb = 20+40', tb[('BEBAN', '2027-02')], D(60))
    periksa('k18 TB MODAL tetap -100', tb[('MODAL', '2027-02')], D(-100))
    periksa('k18 jumlah TB Feb = 100-100-60+60 = 0', sum(x for (a, p), x in tb.items() if p == '2027-02'), D(0))


def k19_lingkup_kanal():
    # Kanal c dipakai bersama: E1 c = toko ; E2 c = daring. L2.IF.PDPT[c] = E1.IF_PDPT[c] + E2.IF_PDPT[c]
    # L1 c = gabungan [toko, daring]; E1.IF_PDPT[toko] = 7, E2.IF_PDPT[daring] = 11
    # IF.PDPT[toko] = 7 + 0 (toko bukan anggota E2) ; IF.PDPT[daring] = 0 + 11 ; L1 TOTAL = JUMLAH_c = 18
    P = paket([R('L2.E1.KANAL', 'DIMENSI', dim='c', arus='TEKS', catatan='toko'),
               R('L2.E2.KANAL', 'DIMENSI', dim='c', arus='TEKS', catatan='daring'),
               R('L2.E1.IF_PDPT', 'ASUMSI', dim='c'), R('L2.E2.IF_PDPT', 'ASUMSI', dim='c'),
               R('L2.IF.PDPT', 'RUMUS', 'L2.E1.IF_PDPT[c] + L2.E2.IF_PDPT[c]', dim='c'),
               R('L1.15.TOTAL', 'RUMUS', 'JUMLAH_c(L2.IF.PDPT[c])')])
    M = masukan()
    isi(M, 'L2.E1.IF_PDPT', 7, 'c=toko'); isi(M, 'L2.E2.IF_PDPT', 11, 'c=daring')
    m = H.Mesin(P, M)
    periksa('k19 anggota c lapis umum = gabungan engine', m.anggota('L1', 'c'), ['toko', 'daring'])
    periksa('k19 IF.PDPT[toko] = 7', v(m, 'L2.IF.PDPT', ['toko']), D(7))
    periksa('k19 TOTAL = 7 + 11', v(m, 'L1.15.TOTAL'), D(18))


def k20_awal_subtotal():
    # T-08: AWAL dari baris SUBTOTAL di bulan pertama disusun dari saldo awal komponennya.
    # PIUTANG (SALDO) saldo awal 40 ; STOK_UNIT (KUANTITAS) saldo awal 7 (T-15)
    # MK = PIUTANG + PERSEDIAAN (SUBTOTAL) ; PERSEDIAAN saldo awal 60 -> AWAL(MK) Jan = 40 + 60 = 100
    # PIUTANG = AWAL(PIUTANG) + JUAL - TAGIH ; JUAL 10, TAGIH 0 -> Jan 50 ; PERSEDIAAN = AWAL(PERSEDIAAN) -> 60
    # DMK = MK - AWAL(MK) -> Jan 110 - 100 = 10 ; STOK = AWAL(STOK_UNIT) + MASUK(3) -> 10
    P = paket([R('L1.14.JUAL', 'ASUMSI'), R('L1.14.TAGIH', 'ASUMSI'),
               R('L1.14.PIUTANG', 'RUMUS', 'AWAL(L1.14.PIUTANG) + L1.14.JUAL - L1.14.TAGIH', arus='SALDO'),
               R('L1.14.PERSEDIAAN', 'RUMUS', 'AWAL(L1.14.PERSEDIAAN)', arus='SALDO'),
               R('L1.15.MK', 'RUMUS', 'L1.14.PIUTANG + L1.14.PERSEDIAAN', arus='SUBTOTAL'),
               R('L1.15.DMK', 'RUMUS', 'L1.15.MK - AWAL(L1.15.MK)', arus='ARUS'),
               R('L2.E1.MASUK', 'ASUMSI'), R('L2.E1.STOK_UNIT', 'RUMUS', 'AWAL(L2.E1.STOK_UNIT) + L2.E1.MASUK', arus='KUANTITAS')])
    M = masukan()
    M.saldo_awal[('L1.14.PIUTANG', frozenset())] = D(40)
    M.saldo_awal[('L1.14.PERSEDIAAN', frozenset())] = D(60)
    M.saldo_awal[('L2.E1.STOK_UNIT', frozenset())] = D(7)
    isi(M, 'L1.14.JUAL', 10); isi(M, 'L2.E1.MASUK', 3)
    m = H.Mesin(P, M)
    periksa('k20 MK Jan = 50 + 60', v(m, 'L1.15.MK'), D(110))
    periksa('k20 AWAL(MK) Jan disusun dari saldo awal komponen: DMK = 110 - 100', v(m, 'L1.15.DMK'), D(10))
    periksa('k20 saldo awal baris KUANTITAS: STOK = 7 + 3', v(m, 'L2.E1.STOK_UNIT'), D(10))


def k21_bulat_atas():
    # C = BULAT_ATAS(X): 0 -> 0 ; 0.2 -> 1 ; 1 -> 1 ; 1.0001 -> 2 ; 2.5 -> 3 ; -0.5 -> 0 ; kosong -> 0
    # Ambang: S = JIKA(CAD, MIN(CAD, BULAT_ATAS(K / J)), NOL)
    #   K = 30, J = 20 -> 30/20 = 1.5 -> 2 ; CAD = 3 -> min(3, 2) = 2 ; CAD = 1 -> min(1, 2) = 1
    #   CAD kosong -> 0, dan K / J tidak dihitung (J = 0 tidak menjadi galat karena JIKA malas)
    rows = [R('L1.3.X', 'ASUMSI'), R('L1.3.C', 'RUMUS', 'BULAT_ATAS(L1.3.X)'),
            R('L1.3.K', 'ASUMSI'), R('L1.3.J', 'ASUMSI'), R('L1.3.CAD', 'ASUMSI'),
            R('L1.3.S', 'RUMUS', 'JIKA(L1.3.CAD, MIN(L1.3.CAD, BULAT_ATAS(L1.3.K / L1.3.J)), L1.0.NOL)')]
    P = paket(rows)
    for x, harap in [('0', 0), ('0.2', 1), ('1', 1), ('1.0001', 2), ('2.5', 3), ('-0.5', 0)]:
        M = masukan(); isi(M, 'L1.3.X', x)
        periksa(f'k21 BULAT_ATAS({x})', v(H.Mesin(P, M), 'L1.3.C'), D(harap))
    periksa('k21 BULAT_ATAS(kosong) = 0', v(H.Mesin(P, masukan()), 'L1.3.C'), D(0))
    for cad, harap in [('3', 2), ('1', 1)]:
        M = masukan(); isi(M, 'L1.3.K', 30); isi(M, 'L1.3.J', 20); isi(M, 'L1.3.CAD', cad)
        periksa(f'k21 ambang cadangan {cad}', v(H.Mesin(P, M), 'L1.3.S'), D(harap))
    M = masukan(); isi(M, 'L1.3.K', 30); isi(M, 'L1.3.J', 0)
    m = H.Mesin(P, M)
    periksa('k21 cadangan kosong -> 0 tanpa galat', (v(m, 'L1.3.S'), [g for g in m.galat if g[0] == 'galat']), (D(0), []))


def k22_dimensi_tanpa_anggota():
    # Dimensi b tanpa anggota di anggota.csv (masukan punya anggota.csv untuk p): b kosong, bukan kalimat catatan (PRD-57).
    # p = A, B (anggota.csv); VOL = 10, 20; KOEF[p,b] tidak ada sel; IKUT[p,b] = VOL[p] * KOEF[p,b] tidak ada sel
    # TOT_IKUT = JUMLAH_p(JUMLAH_b(IKUT[p,b])) = 0 (jumlah kosong); TOT_VOL = 10 + 20 = 30; N_B = HITUNG_b = 0
    def reg():
        return paket([R('L2.E1.PRODUK', 'DIMENSI', dim='p', arus='TEKS', catatan='X; Y; Z'),
                       R('L2.E1.IKUTAN', 'DIMENSI', dim='b', arus='TEKS', catatan='Diisi lapis khusus; dinilai pada nilai realisasi neto'),
                       R('L2.E1.VOL', 'ASUMSI', dim='p'), R('L2.E1.KOEF', 'ASUMSI', dim='p,b'),
                       R('L2.E1.IKUT', 'RUMUS', 'L2.E1.VOL[p] * L2.E1.KOEF[p,b]', dim='p,b'),
                       R('L2.E1.TOT_IKUT', 'RUMUS', 'JUMLAH_p(JUMLAH_b(L2.E1.IKUT[p,b]))'),
                       R('L2.E1.TOT_VOL', 'RUMUS', 'JUMLAH_p(L2.E1.VOL[p])')])
    M = masukan(); ang(M, 'p', 'E1', 'A'); ang(M, 'p', 'E1', 'B')
    isi(M, 'L2.E1.VOL', 10, 'p=A'); isi(M, 'L2.E1.VOL', 20, 'p=B')
    m = H.Mesin(reg(), M)
    periksa('k22 anggota p dari anggota.csv, bukan catatan', m.anggota('E1', 'p'), ['A', 'B'])
    periksa('k22 dimensi b tanpa anggota = kosong', m.anggota('E1', 'b'), [])
    periksa('k22 TOT_IKUT = 0 (jumlah atas dimensi kosong)', v(m, 'L2.E1.TOT_IKUT'), D(0))
    periksa('k22 TOT_VOL = 10 + 20', v(m, 'L2.E1.TOT_VOL'), D(30))
    d = tempfile.mkdtemp(prefix='ujimesin_k22_')
    for n, isi_ in (('anggota.csv', 'dimensi,lingkup,anggota,atribut\np,E1,A,\np,E1,B,\n'),
                    ('isian.csv', 'id,indeks,periode,nilai\nL2.E1.VOL,p=A,*,10\nL2.E1.VOL,p=B,*,20\n'),
                    ('periode.csv', 'periode,hari_kalender,status\n2027-01,,BP\n')):
        open(os.path.join(d, n), 'w', encoding='utf-8').write(isi_)
    P = reg(); kel = tempfile.mkdtemp(prefix='ujimesin_k22k_')
    H.jalan_utama(P.folder, d, kel)
    sel_b = [r for r in csv.DictReader(open(os.path.join(kel, 'hasil.csv'), encoding='utf-8')) if 'b=' in r['indeks']]
    periksa('k22 hasil.csv tanpa sel berindeks b', len(sel_b), 0)
    # pembanding: registry mini tanpa anggota.csv sama sekali tetap memakai catatan (k01)
    m2 = H.Mesin(reg(), masukan())
    periksa('k22 tanpa anggota.csv: catatan tetap dipakai', m2.anggota('E1', 'b'), ['Diisi lapis khusus', 'dinilai pada nilai realisasi neto'])


KASUS = [k20_awal_subtotal, k01_jumlah, k02_fungsi_dimensi, k03_logika, k04_awal, k05_ytd, k06_kalender, k07_nilai_kini, k08_garis_lurus,
         k09_indeks, k10_selektor_anggota, k11_selektor_atribut, k12_masuk_ke, k13_sirkular, k14_bagi_nol, k15_pool,
         k16_berikut, k17_aktual, k18_tb, k19_lingkup_kanal, k21_bulat_atas, k22_dimensi_tanpa_anggota]


def utama():
    for k in KASUS:
        try:
            k()
        except Exception:
            HASIL.append((k.__name__ + ' (crash)', False, traceback.format_exc(), ''))
    gagal = [h for h in HASIL if not h[1]]
    for n, ok, d, h in HASIL:
        print(('LULUS ' if ok else 'GAGAL ') + n + ('' if ok else f'\n      dapat {d!r}\n      harap {h!r}'))
    print(f'\n{len(KASUS)} kasus, {len(HASIL)} pemeriksaan, {len(HASIL) - len(gagal)} lulus, {len(gagal)} gagal')
    return 1 if gagal else 0


if __name__ == '__main__':
    sys.setrecursionlimit(100000)
    threading.stack_size(1 << 27)
    rc = [0]
    th = threading.Thread(target=lambda: rc.__setitem__(0, utama()))
    th.start(); th.join()
    sys.exit(rc[0])
