"""Uji keseimbangan berdimensi: tiap paket, anggota minimal 2 per dimensi (ditambah anggota yang disebut
selektor), semua ASUMSI diisi acak (berubah tiap bulan), saldo awal nol, 6 bulan. Laporkan
L1.15.CEK_NERACA per bulan. Paket tak seimbang dicari pemicunya: blok ASUMSI dinolkan (ddmin)
sampai tersisa himpunan minimal yang masih membuat selisih.

Pakai: python3 -I uji_neraca_dim.py [kode paket ...] [--benih N] [--tanpa-bisect] [--keluar folder]
Keluaran: uji_neraca_dim/<KODE>.txt dan uji_neraca_dim/RINGKAS.csv
"""
import sys, os, re, csv, random, threading, time, glob
from decimal import Decimal
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hitung as H
from rumus import jelajah

AKAR = '/home/claude/kerja/paket'
PERIODE = [f'2027-{m:02d}' for m in range(1, 7)]
TOL = Decimal('0.001')


def rujukan_bulan_pertama(P):
    """ASUMSI yang hanya dirujuk di cabang 'ya' JIKA(BULAN_PERTAMA(..), X, ..) = saldo pembuka model."""
    di_buka, di_lain = set(), set()

    def jl(n, buka):
        k = n[0]
        if k == 'ref':
            (di_buka if buka else di_lain).add(n[1])
            if n[2] and n[2].saring:
                di_lain.add(n[2].saring[0])
        elif k == 'neg':
            jl(n[1], buka)
        elif k == 'bin':
            jl(n[2], buka); jl(n[3], buka)
        elif k == 'fn':
            a = n[3]
            if n[1] == 'JIKA' and a and a[0][0] == 'fn' and a[0][1] == 'BULAN_PERTAMA':
                jl(a[0], buka)
                if len(a) > 1:
                    jl(a[1], True)
                for z in a[2:]:
                    jl(z, buka)
            else:
                for z in a:
                    jl(z, buka)
    for i, a in P.ast.items():
        jl(a, False)
    for tgt, lst in P.masuk.items():
        for f, _ in lst:
            di_lain.add(f)
    return {i for i in di_buka - di_lain if P.rows[i]['tipe'] == 'ASUMSI'}


class Rancang:
    """Bangun anggota dan domain teks untuk satu paket."""

    def __init__(self, P):
        self.P = P
        self.nama = defaultdict(list)     # (lingkup, huruf) -> nama anggota wajib
        self.domain = defaultdict(set)    # id baris teks -> nilai literal
        self.domain_huruf = {}            # id baris atribut -> (lingkup, huruf) bila nilainya anggota dimensi
        self.bulan_ke = set()             # baris yang dibandingkan dengan BULAN_KE
        self.periode_like = set()
        self._kumpul()

    def tambah(self, lk, x, m):
        if H.norm(m) not in {H.norm(a) for a in self.nama[(lk, x)]}:
            self.nama[(lk, x)].append(m)

    def _kumpul(self):
        P = self.P
        for i, a in P.ast.items():
            for n in jelajah(a):
                if n[0] == 'ref' and n[1] in P.rows and n[2]:
                    for x, m in n[2].item:
                        if m is not None and x in P.dims[n[1]]:
                            self.tambah(P.lingkup_huruf(n[1], x), x, m)
                    if n[2].saring:
                        at, v = n[2].saring
                        if H.huruf_tunggal(v):
                            # huruf yang terikat dimensi baris menentukan lingkup; huruf yang hanya terikat JUMLAH_x (mis. OPS-33
                            # HARGA_TRANSFER `[p: PRODUK_ASAL=p]`) tidak menimpa lingkup yang sudah diketahui dari baris lain
                            if v in P.dims.get(i, []):
                                self.domain_huruf[at] = (P.lingkup_huruf(i, v), v)
                            else:
                                self.domain_huruf.setdefault(at, ('L1', v))
                        else:
                            self.domain[at].add(v)
                if n[0] == 'fn' and n[1] == 'SAMA':
                    a0, a1 = n[3][0], n[3][1]
                    for p, q in ((a0, a1), (a1, a0)):
                        if p[0] == 'ref' and q[0] == 'enum':
                            self.domain[p[1]].add(q[1])
                        if p[0] == 'ref' and q[0] == 'fn' and q[1] == 'BULAN_KE':
                            self.bulan_ke.add(p[1])
                        if p[0] == 'ref' and q[0] == 'ref' and q[1] == 'L1.1.PERIODE':
                            self.periode_like.add(p[1])
                        if p[0] == 'ref' and q[0] == 'huruf':
                            self.domain_huruf.setdefault(p[1], (P.lingkup_huruf(i, q[1]) if q[1] in P.dims.get(i, []) else 'L1', q[1]))
        for tgt, lst in P.masuk.items():
            for f, sel in lst:
                if sel:
                    for x, m in sel.item:
                        if m is not None and tgt in P.rows and x in P.dims[tgt]:
                            self.tambah(P.lingkup_huruf(tgt, x), x, m)
                    if sel.saring and not H.huruf_tunggal(sel.saring[1]):
                        self.domain[sel.saring[0]].add(sel.saring[1])
        for i, r in P.rows.items():
            if r['tipe'] in ('ASUMSI', 'AKTUAL') and r['arus_saldo'] == 'TEKS':
                for w in re.findall(r'\b[A-Z][A-Z_]{2,}\b', r['catatan']):
                    if w not in ('PPN', 'PPH', 'BP'):
                        self.domain[i].add(w)

    def anggota(self):
        """(huruf, lingkup) -> [(nama, {})] minimal 2 per dimensi."""
        P = self.P
        pakai = set()
        for i in P.urut:
            for x in P.dims[i]:
                pakai.add((P.lingkup_huruf(i, x), x))
        for i, a in P.ast.items():
            for n in jelajah(a):
                if n[0] == 'fn' and n[2]:
                    pakai.add((P.lingkup_huruf(i, n[2]) if P.lingkup(i) == 'L3' else (P.lingkup(i) if P.lingkup(i).startswith('E') and (P.dimensi_rows(P.lingkup(i), n[2]) or (P.lingkup(i), n[2]) in P.susun) else 'L1'), n[2]))
        out = {}
        for lk, x in sorted(pakai):
            if (lk, x) in P.susun:
                continue
            if lk == 'L1' and x == 'c':
                continue  # gabungan kanal engine
            lst = list(self.nama.get((lk, x), []))
            k = 1
            while len(lst) < 2:
                nm = f'{x}{lk.lower()}{k}'
                if nm not in lst:
                    lst.append(nm)
                k += 1
            out[(x, lk)] = [(a, {}) for a in lst]
        if not any(x == 'c' and lk.startswith('E') for (x, lk) in out):
            out[('c', 'L1')] = [('c1', {}), ('c2', {})]
        return out


def nilai_acak(r, rnd, ran, mesin_tmp, periode=None):
    periode = periode or PERIODE
    """Satu nilai acak untuk baris ASUMSI r."""
    i = r['id']
    s = r['satuan'].strip()
    a = r['arus_saldo']
    if a == 'TEKS':
        if i in ran.bulan_ke:
            return str(rnd.randint(1, 6))
        if s in ('bulan', 'tanggal') or i in ran.periode_like:
            return rnd.choice(list(periode) + ['2026-06', '2025-09'])
        if i in ran.domain_huruf:
            lk, x = ran.domain_huruf[i]
            ang = mesin_tmp.anggota(lk, x)
            return rnd.choice(ang) if ang else ''
        if i.endswith('.TIDAK_LEWAT'):        # penanda rute (BP-SKEMA §14): kosong = lewat; YA di semua sel mematikan engine
            return rnd.choice(['', '', 'YA'])
        dom = sorted(ran.domain.get(i, []))
        return rnd.choice(dom) if dom else 'teks'
    if s == '%':
        return str(Decimal(rnd.randint(1, 300)) / 1000)
    if s == 'hari':
        return str(rnd.randint(1, 8) if 'LIBUR' in i else rnd.randint(5, 60))
    if s == 'bulan':
        return str(rnd.randint(6, 60))
    if s == 'Rp':
        return str(rnd.randint(1_000_000, 900_000_000))
    if s.startswith('Rp/'):
        return str(rnd.randint(1_000, 900_000))
    if s in ('orang', 'unit', 'lini', 'shift'):
        return str(rnd.randint(2, 50))
    return str(Decimal(rnd.randint(100, 10000)) / 100)


PERIODE_B = [f'2028-{m:02d}' for m in range(1, 7)]


def bangun_masukan(P, benih, pilih=None, periode=None, saldo=None, pilih_saldo=None, buka_isi=None):
    """pilih: himpunan id ASUMSI numerik yang diisi (None = semua). Baris teks selalu diisi.
    saldo: {(id, frozenset idx): nilai} saldo awal; pilih_saldo: himpunan id yang saldo awalnya dipakai (None = semua).
    buka_isi: {(id, frozenset idx): nilai} untuk ASUMSI saldo pembuka (cabang BULAN_PERTAMA)."""
    periode = periode or PERIODE
    rnd = random.Random(benih)
    ran = Rancang(P)
    M = H.Masukan()
    M.anggota = ran.anggota()
    M.periode = [(p, None, 'BP') for p in periode]
    tmp = H.Mesin(P, M)
    buka = rujukan_bulan_pertama(P)
    for i in P.urut:
        r = P.rows[i]
        if r['tipe'] != 'ASUMSI' or i == 'L1.1.STATUS' or i in buka:
            continue
        teks = r['arus_saldo'] == 'TEKS'
        for idx in tmp.sel_semua(i):
            k = frozenset((x, H.norm(m)) for x, m in zip(P.dims[i], idx))
            if teks:
                M.isian[(i, k, '*')] = H.baca_nilai(nilai_acak(r, rnd, ran, tmp, periode))
            else:
                for p in periode:
                    v = nilai_acak(r, rnd, ran, tmp, periode)
                    if pilih is None or i in pilih:
                        M.isian[(i, k, p)] = H.baca_nilai(v)
    for (i, k), v in (buka_isi or {}).items():
        if pilih_saldo is None or i in pilih_saldo:
            M.isian[(i, k, '*')] = v
    for (i, k), v in (saldo or {}).items():
        if pilih_saldo is None or i in pilih_saldo:
            M.saldo_awal[(i, k)] = v
    return M, buka


def peta_buka(P):
    """ASUMSI pembuka X dari pola JIKA(BULAN_PERTAMA(..), X[..], AWAL(S[..])) -> {X: S}."""
    out = {}
    for i, a in P.ast.items():
        for n in jelajah(a):
            if n[0] == 'fn' and n[1] == 'JIKA' and len(n[3]) == 3 and n[3][0][0] == 'fn' and n[3][0][1] == 'BULAN_PERTAMA':
                x, y = n[3][1], n[3][2]
                if x[0] == 'ref' and P.rows.get(x[1], {}).get('tipe') in ('ASUMSI', 'AKTUAL') and y[0] == 'fn' and y[1] == 'AWAL' and y[3][0][0] == 'ref':
                    out[x[1]] = y[3][0][1]
    return out


def keadaan_akhir(P, m):
    """Saldo awal fase B dari bulan terakhir fase A: semua baris yang dirujuk di dalam AWAL/SEBELUM_YTD
    ditambah semua baris SALDO; ASUMSI pembuka diisi dari baris saldo pasangannya."""
    ids = {i for i in P.urut if P.rows[i]['arus_saldo'] == 'SALDO' and P.rows[i]['tipe'] in ('RUMUS', 'ASUMSI')}
    for a in P.ast.values():
        for n in jelajah(a):
            if n[0] == 'fn' and n[1] in ('AWAL', 'SEBELUM_YTD'):
                for z in jelajah(n[3][0]):
                    if z[0] == 'ref' and z[1] in P.rows and P.rows[z[1]]['tipe'] in ('RUMUS', 'ASUMSI', 'AKTUAL'):
                        ids.add(z[1])
    t = m.T - 1
    saldo = {}
    for i in P.urut:
        if i not in ids:
            continue
        for idx in m.sel_semua(i):
            try:
                v = m.nilai(i, idx, t)
            except H.Bergantung:
                continue
            if v is not None and not isinstance(v, bool):
                saldo[(i, m.idx_kunci(i, idx))] = v
    buka_isi = {}
    for x, s_ in peta_buka(P).items():
        for idx in m.sel_semua(x):
            try:
                v = m.nilai(s_, idx, t)
            except H.Bergantung:
                continue
            buka_isi[(x, m.idx_kunci(x, idx))] = v
    return saldo, buka_isi


def tulis_masukan(P, M, folder):
    """Tulis Masukan rekaan ke folder berformat KONTRAK (untuk hitung.py baris perintah)."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'anggota.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['dimensi', 'lingkup', 'anggota', 'atribut'])
        for (x, lk), lst in sorted(M.anggota.items()):
            for a, at in lst:
                w.writerow([x, lk, a, ';'.join(f'{k}={v}' for k, v in at.items())])
    with open(os.path.join(folder, 'isian.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id', 'indeks', 'periode', 'nilai'])
        for (i, k, p), v in M.isian.items():
            idx = '|'.join(f'{x}={m}' for x, m in sorted(k, key=lambda z: P.dims[i].index(z[0])))
            if isinstance(v, Decimal) and P.rows[i]['satuan'] in ('bulan', 'tanggal') and v >= 12000:
                v = H.label_periode(v)
            w.writerow([i, idx, p, H.fmt(v)])
    for n, kol in (('saldo_awal.csv', ['id', 'indeks', 'nilai']), ('tb_awal.csv', ['akun', 'nilai'])):
        with open(os.path.join(folder, n), 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(kol)
    with open(os.path.join(folder, 'periode.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['periode', 'hari_kalender', 'status'])
        for p, h, s in M.periode:
            y, m = map(int, p.split('-'))
            import calendar
            w.writerow([p, calendar.monthrange(y, m)[1], s])


class Nilai(list):
    skala = None


def neraca(P, M, bagi_nol='nol'):
    m = H.Mesin(P, M, bagi_nol=bagi_nol)
    out = Nilai()
    sk = []
    for t in range(m.T):
        try:
            out.append(m.nilai('L1.15.CEK_NERACA', (), t))
            sk.append(max(abs(H.angka(m.nilai(x, (), t))) for x in ('L1.15.TOTAL_ASET', 'L1.15.TOTAL_LIAB', 'L1.15.EKUITAS')))
        except H.Bergantung as e:
            out.append('GALAT'); sk.append(Decimal(0))
    out.skala = sk
    return out, m


def jalan_benang(f, *a):
    res = {}

    def g():
        try:
            res['v'] = f(*a)
        except BaseException as e:  # noqa
            import traceback
            res['e'] = traceback.format_exc()
    th = threading.Thread(target=g)
    th.start(); th.join()
    if 'e' in res:
        raise RuntimeError(res['e'])
    return res['v']


SKALA = {}


def tak_seimbang(v, skala=None):
    """Toleransi: 0.001 Rp atau 1e-24 x skala neraca (presisi Decimal 34 digit pada angka acak yang sangat besar)."""
    out = False
    for k, x in enumerate(v):
        if x == 'GALAT':
            return True
        s = (skala or [])[k] if skala and k < len(skala) else Decimal(0)
        if abs(x) > max(TOL, s * Decimal('1e-24')):
            out = True
    return out


def ddmin(uji, calon):
    """Cari himpunan minimal blok (id baris) yang masih membuat uji(himpunan) benar."""
    n = 2
    cur = list(calon)
    langkah = 0
    while len(cur) >= 2 and langkah < 400:
        bagi = [cur[k * len(cur) // n:(k + 1) * len(cur) // n] for k in range(n)]
        maju = False
        for b in bagi:  # coba hanya satu potongan
            langkah += 1
            if b and uji(set(b)):
                cur, n, maju = b, 2, True
                break
        if not maju:
            for k, b in enumerate(bagi):  # coba buang satu potongan
                kom = [x for j, bb in enumerate(bagi) if j != k for x in bb]
                langkah += 1
                if kom and uji(set(kom)):
                    cur, n, maju = kom, max(n - 1, 2), True
                    break
        if not maju:
            if n >= len(cur):
                break
            n = min(len(cur), n * 2)
    return cur, langkah


def jejak(P, M, pilih):
    """Untuk himpunan minimal: baris berakun/berpos neraca yang tidak nol (pemicu yang terlihat)."""
    v, m = neraca(P, M)
    t = next((k for k, x in enumerate(v) if x == 'GALAT' or abs(x) > TOL), 0)
    nz = []
    for i in P.urut:
        r = P.rows[i]
        if r['tipe'] not in ('RUMUS', 'ASUMSI') or i.startswith('L1.15.'):
            continue
        if not (r['akun_penampung'] or (r['arus_saldo'] in ('SALDO', 'ARUS') and r['satuan'] == 'Rp')):
            continue
        try:
            s = sum((abs(H.angka(m.nilai(i, idx, t))) for idx in m.sel_semua(i)), Decimal(0))
        except H.Bergantung:
            s = 'GALAT'
        if s == 'GALAT' or s > TOL:
            nz.append((i, r['arus_saldo'], r['akun_penampung'], s))
    return v, nz, [g for g in m.galat if g[0] not in ('peringatan', 'bagi-nol')]


def fmtv(v):
    return ' ; '.join(H.fmt(x) if x != 'GALAT' else x for x in v)


def selidik(P, lap, bangun, calon_isian, calon_saldo):
    """Bisect: nolkan blok sampai selisih hilang. bangun(pilih_isian, pilih_saldo) -> Masukan."""
    def uji(pi, ps):
        z = neraca(P, bangun(pi, ps))[0]
        if 'GALAT' in z:
            return False  # galat lain (bukan bagi nol) bukan reproduksi selisih
        return tak_seimbang(z, z.skala)
    minimal_s, minimal_i = [], []
    if uji(set(), set(calon_saldo)) and calon_saldo:
        minimal_s, lg = ddmin(lambda s_: uji(set(), s_), calon_saldo)
        lap.append(f'Pemicu dari saldo awal saja ({len(minimal_s)} baris, {lg} percobaan): ' + ', '.join(minimal_s))
    elif uji(set(), set()):
        lap.append('Tanpa isian numerik pun tidak seimbang (pemicu struktural/teks, atau saldo awal di fase B).')
    else:
        minimal_i, lg = ddmin(lambda s_: uji(s_, set(calon_saldo)), calon_isian)
        lap.append(f'Himpunan ASUMSI minimal pemicu ({len(minimal_i)}, {lg} percobaan): ' + ', '.join(minimal_i))
    M2 = bangun(set(minimal_i), set(minimal_s) if minimal_s else set(calon_saldo))
    v2, nz, g2 = jejak(P, M2, minimal_i)
    lap.append('  CEK_NERACA dengan himpunan minimal: ' + fmtv(v2))
    lap.append('  baris Rp berakun/arus/saldo tidak nol pada bulan pertama yang tak seimbang:')
    for i, a, ak, s_ in nz[:60]:
        lap.append(f'    {i} [{a}] {ak} = {H.fmt(s_) if s_ != "GALAT" else s_}')
    return minimal_i + minimal_s


def uji_paket(kode, benih=1, bisect=True):
    P = H.Paket(kode if os.path.isdir(kode) and '/' in kode else os.path.join(AKAR, kode))
    t0 = time.time()
    M, buka = bangun_masukan(P, benih)
    vk, mk = neraca(P, M, 'galat')
    gal_ketat = [g for g in mk.galat if g[0] not in ('peringatan',)]
    v, m = neraca(P, M)
    lap = [f'# {kode} benih {benih}',
           f'ASUMSI saldo pembuka (dikosongkan di fase A): {len(buka)}: ' + ', '.join(sorted(buka)),
           f'Isian pembuka (ASUMSI/AKTUAL register cabang BULAN_PERTAMA) diisi dari akhir fase A di fase B: ' + ', '.join(sorted(peta_buka(P))),
           'FASE A (saldo awal nol, ' + PERIODE[0] + '..' + PERIODE[-1] + ') CEK_NERACA: ' + ' ; '.join(f'{p}={H.fmt(x) if x != "GALAT" else x}' for p, x in zip(PERIODE, v))]
    if gal_ketat:
        lap.append(f'galat mode ketat (bagi nol = galat) di jalur CEK_NERACA: {len(gal_ketat)}')
        for g in gal_ketat[:40]:
            lap.append('  ' + ' | '.join(g))
    gal = [g for g in m.galat if g[0] not in ('peringatan', 'bagi-nol')]
    if gal:
        lap.append(f'galat saat hitung CEK_NERACA (mode bagi-nol=nol): {len(gal)}')
        for g in gal[:40]:
            lap.append('  ' + ' | '.join(g))
    per = [g for g in m.galat if g[0] == 'peringatan']
    if per:
        lap.append(f'peringatan: {len(per)}')
        for g in per[:15]:
            lap.append('  ' + g[1] + ': ' + g[4])
    calon = [i for i in P.urut if P.rows[i]['tipe'] == 'ASUMSI' and P.rows[i]['arus_saldo'] != 'TEKS' and i not in buka and i != 'L1.1.STATUS']
    stA = 'SEIMBANG' if not tak_seimbang(v, (v).skala) else ('GALAT' if 'GALAT' in v else 'TIDAK SEIMBANG')
    minimal = []
    if stA == 'TIDAK SEIMBANG' and bisect:
        lap.append('Selidik fase A:')
        minimal += selidik(P, lap, lambda pi, ps: bangun_masukan(P, benih, pi)[0], calon, [])
    # FASE B: saldo awal tidak nol yang seimbang = keadaan akhir fase A; isian acak baru
    saldo, buka_isi = keadaan_akhir(P, m)
    bB = lambda pi=None, ps=None: bangun_masukan(P, benih + 1000, pi, PERIODE_B, saldo, ps, buka_isi)[0]
    vB, mB = neraca(P, bB())
    lap.append(f'FASE B (saldo awal = akhir fase A: {len(saldo)} sel saldo, {len(buka_isi)} sel ASUMSI pembuka; ' + PERIODE_B[0] + '..' + PERIODE_B[-1] + ') CEK_NERACA: '
               + ' ; '.join(f'{p}={H.fmt(x) if x != "GALAT" else x}' for p, x in zip(PERIODE_B, vB)))
    galB = [g for g in mB.galat if g[0] not in ('peringatan', 'bagi-nol')]
    for g in galB[:20]:
        lap.append('  ' + ' | '.join(g))
    stB = 'SEIMBANG' if not tak_seimbang(vB, (vB).skala) else ('GALAT' if 'GALAT' in vB else 'TIDAK SEIMBANG')
    if stB == 'TIDAK SEIMBANG' and bisect:
        lap.append('Selidik fase B:')
        # saldo awal harus tetap lengkap (subset saldo awal tidak seimbang), jadi hanya isian fase B yang dinolkan
        minimal += ['B:' + x for x in selidik(P, lap, lambda pi, ps: bB(pi, None), calon, [])]
    lap.append(f'waktu {time.time() - t0:.1f} dtk')
    status = stA if stA == stB else f'A {stA} / B {stB}'
    return status, list(v) + ['|'] + list(vB), minimal, lap, gal_ketat


def main():
    arg = sys.argv[1:]
    benih = 1
    bisect = '--tanpa-bisect' not in arg
    keluar = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uji_neraca_dim')
    if '--benih' in arg:
        benih = int(arg[arg.index('--benih') + 1])
    if '--keluar' in arg:
        keluar = arg[arg.index('--keluar') + 1]
    kode = [a for a in arg if not a.startswith('--') and not a.isdigit() and a != keluar]
    if not kode:
        kode = sorted(os.path.basename(p) for p in glob.glob(AKAR + '/*') if os.path.isdir(p))
    os.makedirs(keluar, exist_ok=True)
    rk = os.path.join(keluar, 'RINGKAS.csv')
    ada = {}
    if os.path.exists(rk):
        for r in csv.DictReader(open(rk, encoding='utf-8')):
            ada[r['paket']] = r
    for k in kode:
        try:
            st, v, mn, lap, gk = jalan_benang(uji_paket, k, benih, bisect)
        except RuntimeError as e:
            st, v, mn, lap, gk = 'CRASH', [], [], [str(e)], []
        k = os.path.basename(k.rstrip('/')) if '/' in k else k
        open(os.path.join(keluar, k + '.txt'), 'w', encoding='utf-8').write('\n'.join(lap) + '\n')
        ada[k] = {'paket': k, 'status': st, 'cek_neraca': ' ; '.join(H.fmt(x) if x not in ('GALAT', '|') else x for x in v),
                  'pemicu_minimal': ' ; '.join(mn),
                  'galat_ketat': ' ; '.join(sorted({f'{g[0]}:{g[1]}:{g[4][:40]}' for g in gk}))}
        print(k, st, ada[k]['cek_neraca'][:120], '|', ada[k]['pemicu_minimal'][:200], flush=True)
        with open(rk, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, ['paket', 'status', 'cek_neraca', 'pemicu_minimal', 'galat_ketat'])
            w.writeheader()
            for kk in sorted(ada):
                w.writerow(ada[kk])


if __name__ == '__main__':
    sys.setrecursionlimit(1000000)
    threading.stack_size(1 << 29)
    main()
