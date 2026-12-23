"""MESIN HITUNG BERDIMENSI untuk registry templat TB/BP berlapis.

Pakai:  python3 -I hitung.py <folder paket> <folder masukan> <folder keluaran> [--bagi-nol=nol]

Masukan (backtest/KONTRAK.md): anggota.csv, isian.csv, saldo_awal.csv, tb_awal.csv, periode.csv.
Keluaran: hasil.csv, tb_akhir.csv, cek.csv, ditambah galat.csv (galat dan peringatan),
tb_rekon.csv (ARUS lawan SALDO per akun) dan ringkas.txt.

Aritmetika Decimal presisi 34. Semantik fungsi: lihat MESIN.md.
"""
import csv, glob, os, re, sys, calendar, threading
from collections import defaultdict, Counter
from decimal import Decimal, getcontext, InvalidOperation, ROUND_CEILING

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rumus import parse, jelajah, GalatParse, Sel, ID_RE

getcontext().prec = 34
NOL, SATU = Decimal(0), Decimal(1)
KONST = {'L1.0.NOL': NOL, 'L1.0.SATU': SATU, 'L1.0.BULAN_PER_TAHUN': Decimal(12), 'L1.0.GRAM_PER_KG': Decimal(1000)}
BASIS_POS = {'JAM_ORANG': 0, 'JAM_MESIN': 1, 'VOL_OUTPUT': 2, 'LUAS': 3}
FN_LINTAS_BULAN = ('AWAL', 'SEBELUM_YTD', 'BERIKUT')  # rujukan di dalamnya tidak membentuk sirkular dalam satu bulan


def norm(s):
    return ' '.join(str(s).lower().split())


def huruf_tunggal(s):
    return bool(re.fullmatch(r'[a-z]', s or ''))


def ordinal(label):
    y, m = label.split('-')
    return int(y) * 12 + int(m) - 1


def label_periode(o):
    o = int(o)
    return f'{o // 12:04d}-{o % 12 + 1:02d}'


def baca_nilai(s):
    """Teks isian -> Decimal | periode (Decimal ordinal) | str | None."""
    if s is None:
        return None
    s = s.strip()
    if s == '':
        return None
    if re.fullmatch(r'\d{4}-\d{2}', s):
        return Decimal(ordinal(s))
    try:
        return Decimal(s)
    except InvalidOperation:
        return s


def angka(v):
    """Koersi ke Decimal untuk aritmetika. Kosong = nol."""
    if v is None:
        return NOL
    if isinstance(v, bool):
        return SATU if v else NOL
    if isinstance(v, Decimal):
        return v
    if isinstance(v, str):
        if v.strip() == '':
            return NOL
        raise GalatHitung(f'teks "{v}" dipakai dalam aritmetika')
    raise GalatHitung(f'nilai tak dikenal {v!r}')


def benar(v):
    if isinstance(v, bool):
        return v
    if v is None:
        return False
    if isinstance(v, Decimal):
        return v != 0
    return bool(str(v).strip())


def sama(a, b):
    if a is None and b is None:
        return True
    if isinstance(a, bool) or isinstance(b, bool):
        return angka(a) == angka(b)
    if isinstance(a, str) or isinstance(b, str):
        if a is None or b is None:
            return (a or '') == (b or '')
        if isinstance(a, str) and isinstance(b, str):
            return norm(a) == norm(b)
        return False
    return angka(a) == angka(b)


def fmt(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return '1' if v else '0'
    if isinstance(v, Decimal):
        if v == 0:
            return '0'
        s = format(v.normalize(), 'f')
        return s
    return str(v)


class GalatHitung(Exception):
    """Galat di sel ini (bagi nol, indeks tak terikat, teks dalam aritmetika, ...)."""


class Sirkular(Exception):
    def __init__(self, jalur):
        super().__init__('sirkular')
        self.jalur = jalur


class GalatV:
    __slots__ = ('asal', 'pesan')

    def __init__(self, asal, pesan):
        self.asal, self.pesan = asal, pesan


class Bergantung(Exception):
    def __init__(self, gv):
        super().__init__(gv.pesan)
        self.gv = gv


def anggota_dari_catatan(teks):
    """Tafsiran catatan baris DIMENSI: pisah ';' (atau ',' bila tanpa ';'), buang kalimat ekor."""
    t = (teks or '').strip()
    if not t:
        return []
    bag = t.split(';') if ';' in t else t.split(',')
    out = []
    for b in bag:
        b = re.split(r'\.\s', b.strip() + ' ')[0].strip().rstrip('.')
        if not b or ':' in b or b.lower().startswith(('milik ', 'tiap ', 'urutan ', 'kunci')) or len(b) > 60:
            continue
        out.append(b)
    return out


# ---------------------------------------------------------------- muat paket
class Paket:
    def __init__(self, folder):
        self.folder = folder
        self.rows, self.urut = {}, []
        for f in sorted(glob.glob(os.path.join(folder, 'registry-*.csv'))):
            for r in csv.DictReader(open(f, encoding='utf-8')):
                r = {k: (v or '') for k, v in r.items()}
                r['_f'] = os.path.basename(f)
                if r['id'] in self.rows:
                    continue
                self.rows[r['id']] = r
                self.urut.append(r['id'])
        self.akun = {}  # 'TB:nama' -> (kunci, jenis, nama)
        af = os.path.join(folder, 'akun-tb-usulan.csv')
        if os.path.exists(af):
            for a in csv.DictReader(open(af, encoding='utf-8')):
                self.akun['TB:' + a['nama']] = (a['kunci'], a['jenis'], a['nama'])
        self.kunci_akun = {v[0]: k for k, v in self.akun.items()}
        self.ast, self.galat_parse = {}, {}
        for i in self.urut:
            rm = self.rows[i]['rumus'].strip()
            if rm:
                try:
                    self.ast[i] = parse(rm)
                except GalatParse as e:
                    self.galat_parse[i] = str(e)
        self.dims = {i: [x.strip() for x in r['dimensi'].split(',') if x.strip() and x.strip() != '-'] for i, r in self.rows.items()}
        self.engines = sorted({self.lingkup(i) for i in self.urut if self.lingkup(i).startswith('E')}, key=lambda e: int(e[1:]))
        # masuk_ke
        self.masuk = defaultdict(list)  # target -> [(pengisi, Sel|None)]
        for i in self.urut:
            mk = self.rows[i]['masuk_ke'].strip()
            if mk:
                m = re.match(r'([^\[]+)(?:\[(.*)\])?$', mk)
                self.masuk[m.group(1).strip()].append((i, Sel(m.group(2)) if m.group(2) else None))
        # SUSUN_g per engine
        self.susun = {}
        for i, a in self.ast.items():
            for n in jelajah(a):
                if n[0] == 'fn' and n[1] == 'SUSUN':
                    self.susun[(self.lingkup(i), n[2])] = (i, n[3])
        self._lk3 = {}
        self.aktual_pembuka = self._aktual_pembuka()

    def _aktual_pembuka(self):
        """AKTUAL yang hanya dirujuk di cabang 'ya' JIKA(BULAN_PERTAMA(..), X, ..): register saldo pembuka (§8, K-60)."""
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
        for a in self.ast.values():
            jl(a, False)
        return {i for i in di_buka - di_lain if self.rows[i]['tipe'] == 'AKTUAL'}

    @staticmethod
    def lingkup(i):
        if i.startswith('L1.'):
            return 'L1'
        if i.startswith('L2.IF.'):
            return 'IF'
        if i.startswith('L2.E'):
            return i.split('.')[1]
        return 'L3'

    def dimensi_rows(self, lk, x):
        return [i for i in self.urut if self.rows[i]['tipe'] == 'DIMENSI' and self.lingkup(i) == lk and self.dims[i] == [x]]

    def lingkup_huruf(self, i, x):
        """Lingkup tempat huruf x pada baris i dibaca anggotanya: 'L1' atau 'E<n>'."""
        lk = self.lingkup(i)
        if lk in ('L1', 'IF'):
            return 'L1'
        if lk.startswith('E'):
            if self.dimensi_rows(lk, x) or (lk, x) in self.susun:
                return lk
            return 'L1'
        key = (i, x)
        if key not in self._lk3:
            self._lk3[key] = self._lk3_hitung(i, x)
        return self._lk3[key]

    def _pemakai3(self):
        """Peta baris -> baris lapis 3 lain yang merujuknya (untuk lingkup huruf, langkah 3b)."""
        if not hasattr(self, '_pk3'):
            self._pk3 = {}
            for j in self.rows:
                if self.lingkup(j) != 'L3' or j not in self.ast:
                    continue
                for n in jelajah(self.ast[j]):
                    if n[0] == 'ref' and n[1] in self.rows and n[1] != j:
                        self._pk3.setdefault(n[1], []).append(j)
                    # atribut saringan `[x: ATR=..]` juga dipakai baris j (KELOMPOK_BAHAN_E2 dan sejenisnya)
                    if n[0] == 'ref' and len(n) > 2 and n[2] is not None and getattr(n[2], 'saring', None):
                        at = n[2].saring[0].strip()
                        if at in self.rows and at != j:
                            self._pk3.setdefault(at, []).append(j)
        return self._pk3

    def _lk3_hitung(self, i, x):
        r = self.rows[i]
        if r['masuk_ke']:
            t = re.sub(r'\[.*', '', r['masuk_ke']).strip()
            if t in self.rows and x in self.dims[t] and self.lingkup(t) != 'L3':
                return self.lingkup_huruf(t, x)
        cnt = Counter()
        l3ref = []
        for n in (jelajah(self.ast[i]) if i in self.ast else ()):
            if n[0] != 'ref' or n[1] not in self.rows or x not in self.dims[n[1]]:
                continue
            tetap = dict(n[2].item) if n[2] else {}
            if tetap.get(x) is not None:
                continue
            if self.lingkup(n[1]) != 'L3':
                cnt[self.lingkup_huruf(n[1], x)] += 1
            elif n[1] != i:
                l3ref.append(n[1])
        if cnt:
            return cnt.most_common(1)[0][0]
        self._lk3[(i, x)] = 'L1'  # penjaga rekursi antarbaris lapis 3
        for j in l3ref:
            lk = self.lingkup_huruf(j, x)
            if lk != 'L1':
                return lk
        # langkah 3b: engine baris lapis 3 yang MEMAKAI baris ini (rujukan balik). Tanpa ini isian lapis khusus engine kedua
        # di paket multi-engine dibaca di engine DIMENSI L3 pertama (ditemukan perintis PRD-04: harga bahan E2 dibaca di E3)
        cb = Counter()
        for j in self._pemakai3().get(i, ()):
            if x in self.dims[j]:
                lk = self.lingkup_huruf(j, x)
                if lk != 'L1':
                    cb[lk] += 1
        if cb:
            return cb.most_common(1)[0][0]
        d3 = [d for d in self.dimensi_rows('L3', x) if self.rows[d]['masuk_ke']]
        for d in d3:
            return self.lingkup(re.sub(r'\[.*', '', self.rows[d]['masuk_ke']).strip())
        return 'L1'

    def sifat_rp(self, i):
        s = self.rows[i]['satuan'].strip()
        return s == 'Rp'


# ---------------------------------------------------------------- masukan
class Masukan:
    def __init__(self):
        self.anggota = {}       # (huruf, lingkup) -> [(nama, {atribut})]
        self.isian = {}         # (id, frozenset idx norm, periode|'*') -> nilai
        self.saldo_awal = {}    # (id, frozenset idx norm) -> nilai
        self.tb_awal = {}       # kunci -> Decimal
        self.periode = []       # [(label, hari, status)]

    @staticmethod
    def _idx(teks):
        out = []
        for b in (teks or '').split('|'):
            b = b.strip()
            if b:
                k, v = b.split('=', 1)
                out.append((k.strip(), norm(v)))
        return frozenset(out)

    @classmethod
    def dari_folder(cls, d):
        m = cls()
        p = lambda n: os.path.join(d, n)
        if os.path.exists(p('anggota.csv')):
            for r in csv.DictReader(open(p('anggota.csv'), encoding='utf-8')):
                at = {}
                for b in (r.get('atribut') or '').split(';'):
                    if '=' in b:
                        k, v = b.split('=', 1)
                        at[k.strip()] = v.strip()
                m.anggota.setdefault((r['dimensi'].strip(), r['lingkup'].strip()), []).append((r['anggota'].strip(), at))
        if os.path.exists(p('isian.csv')):
            for r in csv.DictReader(open(p('isian.csv'), encoding='utf-8')):
                m.isian[(r['id'].strip(), cls._idx(r.get('indeks')), (r.get('periode') or '*').strip() or '*')] = baca_nilai(r['nilai'])
        if os.path.exists(p('saldo_awal.csv')):
            for r in csv.DictReader(open(p('saldo_awal.csv'), encoding='utf-8')):
                m.saldo_awal[(r['id'].strip(), cls._idx(r.get('indeks')))] = baca_nilai(r['nilai'])
        if os.path.exists(p('tb_awal.csv')):
            for r in csv.DictReader(open(p('tb_awal.csv'), encoding='utf-8')):
                m.tb_awal[r['akun'].strip()] = Decimal(r['nilai'].strip() or '0')
        for r in csv.DictReader(open(p('periode.csv'), encoding='utf-8')):
            m.periode.append((r['periode'].strip(), int(r.get('hari_kalender') or 0) or None, (r.get('status') or 'BP').strip().upper()))
        return m


# ---------------------------------------------------------------- mesin
class Mesin:
    def __init__(self, paket, masukan, bagi_nol='galat'):
        """bagi_nol='galat' (baku): pembagian dengan nol menjadi galat sel dan merambat.
        bagi_nol='nol': dicatat sebagai 'bagi-nol' di galat.csv lalu hasil bagi dihitung nol (untuk uji identitas)."""
        self.bagi_nol = bagi_nol
        self.P = paket if isinstance(paket, Paket) else Paket(paket)
        self.M = masukan
        self.T = len(self.M.periode)
        self.ord = [ordinal(p[0]) for p in self.M.periode]
        self.memo = {}
        self.sedang = set()
        self.tumpuk = []
        self.galat = []        # (jenis, id, indeks, periode, pesan)
        self._galat_kunci = set()
        self._ang = {}
        self._ang_norm = {}
        self._ytd = {}
        self._tb = {}
        self.peringatan_sekali = set()
        for i, e in self.P.galat_parse.items():
            self.catat('galat', i, '', '', 'rumus tak terbaca: ' + e)

    # ---------- catatan galat
    def catat(self, jenis, i, idx, per, pesan):
        k = (jenis, i, idx, per, pesan)
        if k in self._galat_kunci:
            return
        self._galat_kunci.add(k)
        self.galat.append(k)

    def peringatan(self, i, pesan):
        if (i, pesan) not in self.peringatan_sekali:
            self.peringatan_sekali.add((i, pesan))
            self.catat('peringatan', i, '', '', pesan)

    # ---------- anggota dimensi
    def anggota(self, lk, x):
        key = (lk, x)
        if key in self._ang:
            return self._ang[key]
        P, M = self.P, self.M
        out = None
        if (lk, x) in P.susun:  # pool: anggota mengikuti urutan argumen SUSUN
            sid, args = P.susun[(lk, x)]
            n = len(args)
            csvl = M.anggota.get((x, lk))
            dr = P.dimensi_rows(lk, x)
            cat = anggota_dari_catatan(P.rows[dr[0]]['catatan']) if dr else []
            if csvl and len(csvl) == n:
                out = [a for a, _ in csvl]
            elif cat and len(cat) == n:
                out = cat
            else:
                if csvl:
                    self.peringatan(sid, f'anggota.csv dimensi {x} lingkup {lk} berisi {len(csvl)} anggota, SUSUN berisi {n}; nama diambil dari argumen SUSUN')
                out = [a[1].split('.')[-1] if a[0] == 'ref' else f'g{k + 1}' for k, a in enumerate(args)]
        elif (x, lk) in M.anggota:
            out = [a for a, _ in M.anggota[(x, lk)]]
        elif lk.startswith('E'):
            dr = P.dimensi_rows(lk, x)
            l3 = [d for d in P.urut if P.rows[d]['tipe'] == 'DIMENSI' and P.lingkup(d) == 'L3'
                  and re.sub(r'\[.*', '', P.rows[d]['masuk_ke']).strip() in dr]
            if l3:
                l3_x = [d for d in P.urut if P.rows[d]['tipe'] == 'DIMENSI' and P.lingkup(d) == 'L3' and P.dims[d] == [x]]
                if (x, 'L3') in M.anggota and len(l3_x) == 1:
                    out = [a for a, _ in M.anggota[(x, 'L3')]]
                else:
                    out = self.dari_catatan(P.rows[l3[0]]['catatan'])
            elif dr:
                out = self.dari_catatan(P.rows[dr[0]]['catatan'])
            else:
                out = self.anggota('L1', x)
        else:  # L1
            dr = P.dimensi_rows('L1', x)
            if dr:
                out = self.dari_catatan(P.rows[dr[0]]['catatan'])
            if not out and x == 'c':
                out = []
                for e in P.engines:
                    for a in self.anggota(e, 'c'):
                        if norm(a) not in {norm(b) for b in out}:
                            out.append(a)
            out = out or []
        self._ang[key] = out
        self._ang_norm[key] = {norm(a): a for a in out}
        return out

    def dari_catatan(self, teks):
        """Catatan DIMENSI sebagai daftar anggota hanya bila masukan tidak punya anggota.csv sama sekali (registry mini, uji).
        Bila anggota.csv ada, itulah daftar resmi: dimensi yang tidak tercantum di sana tidak punya anggota (kosong), bukan
        kalimat catatan seperti "Diisi lapis khusus" (anggota semu, PRD-57). Nama anggota pool menurut SUSUN tidak lewat sini."""
        return [] if self.M.anggota else anggota_dari_catatan(teks)

    def kanon(self, lk, x, nama):
        self.anggota(lk, x)
        return self._ang_norm[(lk, x)].get(norm(nama))

    def atribut_anggota(self, lk, x, nama, kunci):
        for (hx, hl), lst in self.M.anggota.items():
            if hx != x or hl not in (lk, 'L3', 'L1'):
                continue
            for a, at in lst:
                if norm(a) == norm(nama):
                    for k in (kunci, kunci.split('.')[-1]):
                        if k in at:
                            return baca_nilai(at[k])
        return None

    # ---------- sel
    def sel_semua(self, i):
        if not hasattr(self, '_sel'):
            self._sel = {}
        if i in self._sel:
            return self._sel[i]
        P = self.P
        ds = P.dims[i]
        lst = [[]]
        for x in ds:
            ang = self.anggota(P.lingkup_huruf(i, x), x)
            lst = [a + [m] for a in lst for m in ang]
        self._sel[i] = [tuple(a) for a in lst]
        return self._sel[i]

    def nilai(self, i, idx, t):
        """Nilai sel (i, idx) pada periode t (t = -1: saldo pembuka)."""
        key = (i, idx, t)
        v = self.memo.get(key, self)
        if v is not self:
            if isinstance(v, GalatV):
                raise Bergantung(v)
            return v
        if key in self.sedang:
            k = self.tumpuk.index(key)
            raise Sirkular(self.tumpuk[k:] + [key])
        self.sedang.add(key)
        self.tumpuk.append(key)
        try:
            v = self._hitung(i, idx, t) if t >= 0 else self._pembuka(i, idx)
        except Sirkular as e:
            jal = ' -> '.join(f'{a}{list(b) if b else ""}' for a, b, _ in e.jalur)
            self.catat('sirkular', i, '|'.join(idx), self.lab(t), jal)
            v = GalatV(key, 'sirkular')
        except GalatHitung as e:
            self.catat('galat', i, '|'.join(idx), self.lab(t), str(e))
            v = GalatV(key, str(e))
        except Bergantung as e:
            v = GalatV(e.gv.asal, e.gv.pesan)
        except RecursionError:
            self.catat('galat', i, '|'.join(idx), self.lab(t), 'rekursi terlalu dalam')
            v = GalatV(key, 'rekursi')
        finally:
            self.sedang.discard(key)
            self.tumpuk.pop()
        self.memo[key] = v
        if isinstance(v, GalatV):
            raise Bergantung(v)
        return v

    def ordt(self, t):
        if 0 <= t < self.T:
            return self.ord[t]
        return self.ord[0] + t if t < 0 else self.ord[-1] + (t - self.T + 1)

    def lab(self, t):
        return self.M.periode[t][0] if 0 <= t < self.T else ('awal' if t < 0 else 'sesudah')

    def idx_kunci(self, i, idx):
        return frozenset((x, norm(m)) for x, m in zip(self.P.dims[i], idx))

    def _pembuka(self, i, idx):
        """Nilai pada akhir bulan sebelum horizon (dipakai AWAL di bulan pertama).
        1. saldo_awal.csv bila diisi (baris apa pun, termasuk KUANTITAS);
        2. baris RUMUS SUBTOTAL/SALDO yang tidak merujuk dirinya lewat AWAL (definisi penjumlah, mis. L1.15.MK_ASET):
           rumusnya dihitung dalam konteks pembuka, komponennya dibaca dari saldo awal masing-masing;
        3. selain itu kosong (arus bulan sebelum horizon tidak diketahui)."""
        if i in KONST:
            return KONST[i]
        if i == 'L1.1.PERIODE':
            return Decimal(self.ord[0] - 1)
        k = (i, self.idx_kunci(i, idx))
        if k in self.M.saldo_awal:
            return self.M.saldo_awal[k]
        r = self.P.rows.get(i)
        if self.tersusun(i):
            return self.ev(self.P.ast[i], dict(zip(self.P.dims[i], idx)), -1, i)
        return None

    def tersusun(self, i, jejak=()):
        """Baris penjumlah saldo: RUMUS SUBTOTAL/SALDO tanpa fungsi lintas bulan yang hanya merujuk baris SALDO,
        konstanta, atau baris penjumlah saldo lain. Nilai pembukanya disusun dari saldo awal komponen (T-08)."""
        if not hasattr(self, '_ts'):
            self._ts = {}
        if i in self._ts:
            return self._ts[i]
        P = self.P
        r = P.rows.get(i)
        ok = bool(r) and r['tipe'] == 'RUMUS' and r['arus_saldo'] in ('SUBTOTAL', 'SALDO') and i in P.ast and i not in jejak
        if ok:
            for n in jelajah(P.ast[i]):
                if n[0] == 'fn' and n[1] in ('AWAL', 'BERIKUT', 'YTD', 'SEBELUM_YTD', 'GARIS_LURUS', 'INDEKS_KUMULATIF'):
                    ok = False
                    break
                if n[0] == 'ref' and n[1] not in KONST:
                    q = P.rows.get(n[1])
                    if not q or not (q['arus_saldo'] == 'SALDO' and q['tipe'] in ('RUMUS', 'ASUMSI')) and not self.tersusun(n[1], jejak + (i,)):
                        ok = False
                        break
        self._ts[i] = ok
        return ok

    def rujuk_awal_diri(self, i):
        if not hasattr(self, '_rad'):
            self._rad = {}
        if i not in self._rad:
            hit = False
            for n in jelajah(self.P.ast[i]):
                if n[0] == 'fn' and n[1] in ('AWAL', 'SEBELUM_YTD'):
                    if any(z[0] == 'ref' and z[1] == i for z in jelajah(n[3][0])):
                        hit = True
                        break
            self._rad[i] = hit
        return self._rad[i]

    def _hitung(self, i, idx, t):
        P = self.P
        r = P.rows.get(i)
        if r is None:
            raise GalatHitung(f'rujukan {i} tidak ada di registry')
        if i in KONST:
            return KONST[i]
        tp = r['tipe']
        if i == 'L1.1.PERIODE':
            return Decimal(self.ord[t])
        if i == 'L1.1.STATUS':
            return self.M.periode[t][2]
        if tp == 'DIMENSI':
            raise GalatHitung(f'baris DIMENSI {i} dipakai sebagai nilai')
        if tp in ('ASUMSI', 'AKTUAL'):
            isi = self.pengisi(i, idx, t)
            if isi is not None:
                return self.nilai(isi[0], isi[1], t)
            if tp == 'AKTUAL' and r['arus_saldo'] != 'TEKS' and i not in P.aktual_pembuka and self.M.periode[t][2] != 'AKTUAL':
                return None
            k = self.idx_kunci(i, idx)
            lab = self.M.periode[t][0]
            v = self.M.isian.get((i, k, lab), self.M.isian.get((i, k, '*'), self))
            if len(idx) == 1:
                x = P.dims[i][0]
                at = self.atribut_anggota(P.lingkup_huruf(i, x), x, idx[0], i)
                if v is not self:
                    if at is not None and not sama(at, v):
                        self.peringatan(i, f'atribut anggota {idx[0]} beda antara isian ({fmt(v)}) dan anggota.csv ({fmt(at)}); isian dipakai')
                    return v
                return at
            return None if v is self else v
        if i not in P.ast:
            if i in P.galat_parse:
                raise GalatHitung('rumus tak terbaca')
            return None
        env = dict(zip(P.dims[i], idx))
        return self.ev(P.ast[i], env, t, i)

    def pengisi(self, i, idx, t):
        """Pengisi lapis 3 (masuk_ke) untuk sel (i, idx): (id_pengisi, idx_pengisi) atau None."""
        lst = self.P.masuk.get(i)
        if not lst:
            return None
        P = self.P
        ds = P.dims[i]
        env = dict(zip(ds, idx))
        cocok = []
        for f, sel in lst:
            skor = 0
            ok = True
            if sel:
                for x, m in sel.item:
                    if m is None:
                        continue
                    if x not in env:
                        ok = False
                        break
                    if norm(env[x]) != norm(m):
                        ok = False
                        break
                    skor += 2
                if ok and sel.saring:
                    a, v = sel.saring
                    try:
                        av = self.nilai(a, tuple(env[x] for x in P.dims[a]), t) if all(x in env for x in P.dims[a]) else None
                    except Bergantung:
                        raise
                    want = env.get(v) if huruf_tunggal(v) else v
                    if not sama(av, want):
                        ok = False
                    skor += 1
            if ok:
                cocok.append((skor, f))
        if not cocok:
            return None
        cocok.sort(key=lambda z: -z[0])
        if len(cocok) > 1 and cocok[0][0] == cocok[1][0]:
            self.peringatan(i, f'sel diisi lebih dari satu pengisi: {cocok[0][1]}, {cocok[1][1]}')
        f = cocok[0][1]
        fd = P.dims[f]
        if any(x not in env for x in fd):
            raise GalatHitung(f'pengisi {f} berdimensi {fd} lebih dari sel {i} {ds}')
        return f, tuple(env[x] for x in fd)

    # ---------- evaluasi
    def ev(self, n, env, t, rid):
        k = n[0]
        if k == 'ref':
            return self.ev_ref(n, env, t, rid)
        if k == 'bin':
            a = angka(self.ev(n[2], env, t, rid))
            b = angka(self.ev(n[3], env, t, rid))
            op = n[1]
            if op == '+':
                return a + b
            if op == '-':
                return a - b
            if op == '*':
                return a * b
            if b == 0:
                if self.bagi_nol == 'nol':
                    i_, x_, t_ = self.tumpuk[-1] if self.tumpuk else ('?', (), t)
                    self.catat('bagi-nol', i_, '|'.join(x_), self.lab(t_), 'pembagian dengan nol, dihitung nol (mode --bagi-nol=nol)')
                    return NOL
                raise GalatHitung('pembagian dengan nol')
            return a / b
        if k == 'neg':
            return -angka(self.ev(n[1], env, t, rid))
        if k == 'enum':
            return n[1]
        if k == 'angka':
            return Decimal(n[1])
        if k == 'huruf':
            if n[1] not in env:
                raise GalatHitung(f'huruf {n[1]} tidak terikat')
            return env[n[1]]
        if k == 'fn':
            return self.ev_fn(n, env, t, rid)
        raise GalatHitung(f'simpul tak dikenal {k}')

    def ev_ref(self, n, env, t, rid):
        P = self.P
        tid, sel = n[1], n[2]
        if tid in KONST:
            return KONST[tid]
        if tid not in P.rows:
            raise GalatHitung(f'rujukan {tid} tidak ada')
        td = P.dims[tid]
        tetap = {}
        sebut = set()
        if sel:
            for x, m in sel.item:
                sebut.add(x)
                if m is not None:
                    tetap[x] = m
        idx = []
        for x in td:
            if x in tetap:
                lk = P.lingkup_huruf(tid, x)
                m = self.kanon(lk, x, tetap[x])
                if m is None:
                    self.peringatan(rid, f'anggota "{tetap[x]}" tidak ada di dimensi {x} ({lk}) untuk {tid}; dihitung nol')
                    return NOL
                if x in env and norm(env[x]) != norm(m):
                    return NOL  # rujukan beranggota tetap hanya ikut di anggota itu
                idx.append(m)
            elif x in env:
                idx.append(env[x])
            else:
                raise GalatHitung(f'indeks {x} untuk {tid} tidak terikat')
        if sel and sel.saring:
            a, v = sel.saring
            ae = dict(env)
            ae.update(zip(td, idx))
            if a not in P.rows:
                raise GalatHitung(f'atribut {a} tidak ada')
            if any(x not in ae for x in P.dims[a]):
                raise GalatHitung(f'atribut {a} berdimensi {P.dims[a]} tidak terikat')
            av = self.nilai(a, tuple(ae[x] for x in P.dims[a]), t if t >= 0 else 0)
            if huruf_tunggal(v):
                if v not in env:
                    raise GalatHitung(f'huruf {v} di saringan {sel.teks} tidak terikat')
                want = env[v]
            else:
                want = v
            if not sama(av, want):
                return NOL
        # anggota dari lingkup lain yang tidak terdaftar di lingkup baris tujuan: sel tidak ada -> nol
        for x, m in zip(td, idx):
            lk = P.lingkup_huruf(tid, x)
            if self.kanon(lk, x, m) is None:
                return NOL
        idx = tuple(self.kanon(P.lingkup_huruf(tid, x), x, m) for x, m in zip(td, idx))
        return self.nilai(tid, idx, t)

    def anggota_ev(self, rid, x):
        return self.anggota(self.P.lingkup_huruf(rid, x), x)

    def ev_fn(self, n, env, t, rid):
        nama, x, args = n[1], n[2], n[3]
        E = lambda a, e=env, tt=t: self.ev(a, e, tt, rid)
        if x:  # fungsi berdimensi
            ang = self.anggota_ev(rid, x)
            if nama == 'JUMLAH':
                s = NOL
                for m in ang:
                    e2 = dict(env); e2[x] = m
                    s += angka(E(args[0], e2))
                return s
            if nama in ('MAKS', 'MIN', 'ARGMAKS', 'RATA'):
                if not ang:
                    return None if nama == 'ARGMAKS' else NOL
                vals = []
                for m in ang:
                    e2 = dict(env); e2[x] = m
                    vals.append((angka(E(args[0], e2)), m))
                if nama == 'MAKS':
                    return max(v for v, _ in vals)
                if nama == 'MIN':
                    return min(v for v, _ in vals)
                if nama == 'RATA':
                    return sum(v for v, _ in vals) / len(vals)
                best = vals[0]
                for v in vals[1:]:
                    if v[0] > best[0]:
                        best = v
                return best[1]
            if nama == 'PERTAMA':
                if not ang:
                    return None
                e2 = dict(env); e2[x] = ang[0]
                return E(args[0], e2)
            if nama == 'PRODUK_HILIR':
                if x not in env:
                    raise GalatHitung(f'PRODUK_HILIR_{x} butuh {x} terikat')
                pos = [norm(a) for a in ang].index(norm(env[x]))
                s = SATU
                for m in ang[pos:]:
                    e2 = dict(env); e2[x] = m
                    s *= angka(E(args[0], e2))
                return s
            if nama == 'SUSUN':
                if x not in env:
                    raise GalatHitung(f'SUSUN_{x} butuh {x} terikat')
                pos = [norm(a) for a in ang].index(norm(env[x]))
                if pos >= len(args):
                    raise GalatHitung(f'SUSUN_{x}: anggota ke-{pos + 1} tanpa argumen')
                return E(args[pos])
            raise GalatHitung(f'fungsi {nama}_{x} tidak dikenal')
        if nama == 'JIKA':
            c = E(args[0])
            if benar(c):
                return E(args[1])
            return E(args[2]) if len(args) > 2 else NOL
        if nama == 'SAMA':
            return sama(E(args[0]), E(args[1]))
        if nama in ('MIN', 'MAKS'):
            vals = [angka(E(a)) for a in args]
            return min(vals) if nama == 'MIN' else max(vals)
        if nama == 'BULAT_ATAS':
            # bilangan bulat terkecil yang tidak kurang dari x; kosong = 0. Dipakai biaya berjenjang (shift, unit, lisensi).
            return angka(E(args[0])).to_integral_value(rounding=ROUND_CEILING) + NOL
        if nama == 'KOSONG':
            v = E(args[0])
            return v is None or (isinstance(v, str) and not v.strip())
        if nama == 'MIN_BATAS':
            a = angka(E(args[0]))
            b = E(args[1])
            if b is None or (isinstance(b, str) and not b.strip()):
                return a
            return min(a, angka(b))
        if nama == 'AWAL':
            return E(args[0], env, t - 1)
        if nama == 'BERIKUT':
            if t + 1 >= self.T:
                self.peringatan(rid, 'BERIKUT di bulan terakhir horizon memakai nilai bulan itu sendiri')
                return E(args[0], env, t)
            return E(args[0], env, t + 1)
        if nama == 'YTD':
            s = NOL
            for j in self.bulan_ytd(t):
                s += angka(E(args[0], env, j))
            return s
        if nama == 'SEBELUM_YTD':
            if t <= 0:
                if t == 0 and self.ord[0] % 12 != 0:
                    self.peringatan(rid, 'SEBELUM_YTD di bulan pertama yang bukan Januari memakai saldo pembuka')
                    return E(args[0], env, -1)
                return NOL
            if self.ordt(t) % 12 == 0:  # Januari: tahun buku baru
                return NOL
            return E(args[0], env, t - 1)
        if nama == 'BULAN_KE':
            p = angka(E(args[0]))
            return Decimal(int(p) % 12 + 1)
        if nama == 'BULAN_PERTAMA':
            p = E(args[0])
            return p is not None and angka(p) == Decimal(self.ord[0])
        if nama == 'HARI_DALAM_BULAN':
            p = int(angka(E(args[0])))
            if p in self.ord:
                h = self.M.periode[self.ord.index(p)][1]
                if h:
                    return Decimal(h)
            return Decimal(calendar.monthrange(p // 12, p % 12 + 1)[1])
        if nama == 'INDEKS_KUMULATIF':
            s = SATU
            for j in range(0, t + 1):
                s *= SATU + angka(E(args[0], env, j))
            return s
        if nama == 'NILAI_KINI':
            a, rr, nn = (angka(E(z)) for z in args[:3])
            if rr == 0:
                return a * nn
            if SATU + rr <= 0:
                raise GalatHitung('NILAI_KINI: 1 + tingkat diskonto tidak positif')
            # anuitas di muka (pembayaran pertama di bulan mulai): PV = a * (1 - (1+r)^-n) / r * (1+r)
            return a * (SATU - (SATU + rr) ** (-nn)) / rr * (SATU + rr)
        if nama == 'GARIS_LURUS':
            return self.garis_lurus(args, env, t, rid)
        if nama == 'PILIH_BASIS':
            return self.pilih_basis(args, env, t, rid)
        if nama == 'HITUNG_KOSONG':
            return self.hitung_kosong(args[0], env, t, rid)
        if nama == 'BARIS_BP':
            return self.baris_bp(args[0], env, t, rid)
        raise GalatHitung(f'fungsi {nama} tidak dikenal')

    def bulan_ytd(self, t):
        if t < 0:
            return []
        awal = self.ord[t] - self.ord[t] % 12
        j = [k for k in range(0, t + 1) if self.ord[k] >= awal]
        if self.ord[0] > awal and 0 in j:
            pass
        return j

    def garis_lurus(self, args, env, t, rid):
        """GARIS_LURUS(jumlah, masa, mulai).
        - mulai = L1.1.PERIODE: mode kohort; tiap bulan j <= t menyumbang jumlah_j / masa_j selama t - j < masa_j.
        - selain itu: jumlah / masa bila mulai <= t < mulai + masa, nol di luar jendela; mulai kosong = belum mulai."""
        E = lambda a, tt: self.ev(a, env, tt, rid)
        if len(args) < 3:
            a, n_ = angka(E(args[0], t)), angka(E(args[1], t))
            if n_ == 0:
                return self._masa_nol(t)
            return a / n_
        m = args[2]
        if m[0] == 'ref' and m[1] == 'L1.1.PERIODE':
            s = NOL
            for j in range(0, t + 1):
                a = angka(E(args[0], j))
                if a == 0:
                    continue
                n_ = angka(E(args[1], j))
                if n_ <= 0:
                    return self._masa_nol(t)
                if t - j < n_:
                    s += a / n_
            return s
        mulai = E(m, t)
        if mulai is None or (isinstance(mulai, str) and not mulai.strip()):
            return NOL
        mulai = angka(mulai)
        a = angka(E(args[0], t))
        if a == 0:
            return NOL
        n_ = angka(E(args[1], t))
        if n_ <= 0:
            return self._masa_nol(t)
        cur = Decimal(self.ordt(t))
        if mulai <= cur < mulai + n_:
            return a / n_
        return NOL

    def _masa_nol(self, t):
        """GARIS_LURUS dengan masa nol/negatif untuk jumlah tidak nol = pembagian dengan nol."""
        if self.bagi_nol == 'nol':
            i_, x_, t_ = self.tumpuk[-1] if self.tumpuk else ('?', (), t)
            self.catat('bagi-nol', i_, '|'.join(x_), self.lab(t_), 'GARIS_LURUS masa nol, dihitung nol (mode --bagi-nol=nol)')
            return NOL
        raise GalatHitung('GARIS_LURUS: masa nol atau negatif untuk jumlah tidak nol (pembagian dengan nol)')

    def pilih_basis(self, args, env, t, rid):
        P = self.P
        pool = args[0]
        if pool[0] != 'ref':
            raise GalatHitung('PILIH_BASIS: argumen pertama harus rujukan pool')
        lk = P.lingkup(pool[1])
        g = None
        for (l, x), (sid, sargs) in P.susun.items():
            if l == lk and x in P.dims[pool[1]]:
                g = x
                break
        if g is None or g not in env:
            raise GalatHitung('PILIH_BASIS: dimensi pool tidak terikat atau SUSUN tidak ditemukan')
        sid, sargs = P.susun[(lk, g)]
        ang = self.anggota(lk, g)
        pos = [norm(a) for a in ang].index(norm(env[g]))
        src = sargs[pos]
        basis = P.rows.get(src[1], {}).get('basis_alokasi', '') if src[0] == 'ref' else ''
        if basis not in BASIS_POS:
            raise GalatHitung(f'PILIH_BASIS: basis "{basis}" anggota pool {env[g]} tidak didukung')
        k = BASIS_POS[basis] + 1
        if k >= len(args):
            raise GalatHitung('PILIH_BASIS: argumen basis kurang')
        return self.ev(args[k], env, t, rid)

    def _map_gl(self, nama):
        """Akun TB untuk anggota n: atribut MAP_GL/AKUN di anggota.csv, atau nama anggota = kunci/nama akun."""
        for (x, lk), lst in self.M.anggota.items():
            if x != 'n':
                continue
            for a, at in lst:
                if norm(a) == norm(nama):
                    for k in ('L1.16.MAP_GL', 'MAP_GL', 'AKUN', 'akun'):
                        if k in at:
                            return at[k].strip() or None
        if nama in self.P.kunci_akun:
            return nama
        for k, v in self.P.akun.items():
            if norm(v[2]) == norm(nama):
                return v[0]
        return None

    def hitung_kosong(self, a, env, t, rid):
        if a[0] != 'ref':
            raise GalatHitung('HITUNG_KOSONG butuh rujukan')
        x = (self.P.dims.get(a[1]) or ['n'])[0]
        return Decimal(sum(1 for m in self.anggota('L1', x) if not self._map_gl(m)))

    def baris_bp(self, a, env, t, rid):
        if a[0] != 'ref' or not self.P.dims.get(a[1]):
            raise GalatHitung('BARIS_BP butuh rujukan peta GL berindeks')
        x = self.P.dims[a[1]][0]
        if x not in env:
            raise GalatHitung('BARIS_BP: indeks peta tidak terikat')
        akun = self._map_gl(env[x])
        if not akun:
            return None
        return self.tb_alami(akun, t)

    # ---------------------------------------------------------------- TB
    def tanda_alami(self, kunci):
        tb = self.P.kunci_akun.get(kunci)
        if not tb:
            return 1
        _, jenis, nama = self.P.akun[tb]
        n = nama.lower()
        if jenis == 'aset':
            # akun kontra aset bersaldo normal kredit (penyisihan ditemukan lewat kunci OPS-31)
            return -1 if n.startswith(('akumulasi', 'cadangan', 'penyisihan')) else 1
        if jenis == 'beban':
            # akun pengurang beban bersaldo normal kredit (ditemukan lewat kunci OPS-31)
            return -1 if n.startswith('pengurang beban') else 1
        if jenis == 'pendapatan':
            # akun pengurang pendapatan bersaldo normal debit (klaim ditemukan lewat kunci PRD-01; pengurang dan promo berpola sama)
            return 1 if n.startswith(('potongan', 'retur', 'klaim', 'pengurang pendapatan', 'promo dan rafaksi')) else -1
        if jenis in ('liabilitas', 'ekuitas'):
            return -1
        return 1

    def siapkan_tb(self):
        if hasattr(self, '_tbsiap'):
            return
        P = self.P
        self.arus_akun = defaultdict(list)   # kunci -> [(id, tanda)]
        self.saldo_akun = defaultdict(list)  # kunci -> [id]
        for i in P.urut:
            r = P.rows[i]
            if r['tipe'] not in ('RUMUS', 'ASUMSI') or r['arus_saldo'] not in ('ARUS', 'SALDO'):
                continue
            ak = P.akun.get(r['akun_penampung'])
            if not ak:
                continue
            # pengisi lapis 3 yang masuk_ke sel berakun sama: uangnya ditampung sel tujuan, jangan dihitung dua kali
            # (ditemukan lewat kunci OPS-41: beban perbaikan darurat berganda di tb_akhir)
            tj = P.rows.get(re.sub(r'\[.*', '', r['masuk_ke']).strip()) if r['masuk_ke'] else None
            if tj and tj['akun_penampung'] == r['akun_penampung'] and tj['arus_saldo'] == r['arus_saldo']:
                continue
            (self.arus_akun if r['arus_saldo'] == 'ARUS' else self.saldo_akun)[ak[0]].append(i)
        # tanda ARUS dari koefisien di rumus SALDO akun yang sama (AWAL(saldo) + masuk - keluar)
        tanda = {}
        for kunci, sids in self.saldo_akun.items():
            for s in sids:
                if s not in P.ast:
                    continue
                for rid, k in self._koef(P.ast[s], 1, 0).items():
                    if rid in self.arus_akun.get(kunci, []) or any(rid == a for a in self.arus_akun.get(kunci, [])):
                        tanda.setdefault((kunci, rid), k)
        for kunci, lst in self.arus_akun.items():
            self.arus_akun[kunci] = [(i, tanda.get((kunci, i), 1)) for i in lst]
        self._tbsiap = True

    def _koef(self, n, s, d):
        out = {}
        if d > 4:
            return out
        k = n[0]
        if k == 'bin' and n[1] in '+-':
            for rid, v in self._koef(n[2], s, d).items():
                out.setdefault(rid, v)
            for rid, v in self._koef(n[3], s if n[1] == '+' else -s, d).items():
                out.setdefault(rid, v)
        elif k == 'neg':
            out = self._koef(n[1], -s, d)
        elif k == 'ref':
            out[n[1]] = s
            r = self.P.rows.get(n[1])
            if r and r['tipe'] == 'RUMUS' and not r['akun_penampung'] and n[1] in self.P.ast:
                for rid, v in self._koef(self.P.ast[n[1]], s, d + 1).items():
                    out.setdefault(rid, v)
        elif k == 'fn' and n[1] == 'JUMLAH' and n[2]:
            out = self._koef(n[3][0], s, d)
        return out

    def _koef_dangkal(self, n, s):
        """Koefisien rujukan di tingkat teratas rumus (+/-), tanpa masuk ke baris lain."""
        out = {}
        k = n[0]
        if k == 'bin' and n[1] in '+-':
            for rid, v in self._koef_dangkal(n[2], s).items():
                out.setdefault(rid, v)
            for rid, v in self._koef_dangkal(n[3], s if n[1] == '+' else -s).items():
                out.setdefault(rid, v)
        elif k == 'neg':
            out = self._koef_dangkal(n[1], -s)
        elif k == 'ref':
            out[n[1]] = s
        elif k == 'fn' and n[1] == 'JUMLAH' and n[2]:
            out = self._koef_dangkal(n[3][0], s)
        return out

    def jumlah_sel(self, i, t):
        s = NOL
        for idx in self.sel_semua(i):
            s += angka(self.nilai(i, idx, t))
        return s

    def tb_alami(self, kunci, t):
        """Saldo akun bertanda alami (saldo normal positif) pada akhir periode t."""
        self.siapkan_tb()
        key = (kunci, t)
        if key in self._tb:
            return self._tb[key]
        sg = self.tanda_alami(kunci)
        jenis = self.P.akun.get(self.P.kunci_akun.get(kunci, ''), ('', '', ''))[1]
        if self.saldo_akun.get(kunci) and jenis in ('aset', 'liabilitas', 'ekuitas'):
            # C-01: akun neraca yang punya baris SALDO berakun dibaca dari SALDO (bukan tb_awal + akumulasi ARUS).
            # Baris SALDO yang menetto ARUS milik akun neraca lain tanpa baris SALDO (PPN masukan, PPh 25)
            # dikoreksi sebesar saldo akun lawan itu, sehingga TB menyajikan bruto per akun (debit/kredit terpisah).
            v = sum((self.jumlah_sel(i, t) for i in self.saldo_akun[kunci]), NOL)
            for s_ in self.saldo_akun[kunci]:
                if s_ not in self.P.ast:
                    continue
                for rid, k in self._koef_dangkal(self.P.ast[s_], 1).items():
                    r2 = self.P.rows.get(rid)
                    ak2 = self.P.akun.get(r2['akun_penampung']) if r2 else None
                    if not ak2 or ak2[0] == kunci or r2['arus_saldo'] != 'ARUS':
                        continue
                    k2 = ak2[0]
                    j2 = self.P.akun.get(self.P.kunci_akun.get(k2, ''), ('', '', ''))[1]
                    if j2 in ('aset', 'liabilitas', 'ekuitas') and not self.saldo_akun.get(k2):
                        v -= k * self.tb_alami(k2, t)
        elif self.arus_akun.get(kunci):
            v = self.M.tb_awal.get(kunci, NOL) * sg
            for j in range(0, t + 1):
                if jenis in ('beban', 'pendapatan') and j > 0 and self.ord[j] % 12 == 0:
                    v = NOL  # tutup buku awal tahun
                for i, tn in self.arus_akun[kunci]:
                    v += tn * self.jumlah_sel(i, j)
        elif self.saldo_akun.get(kunci):
            v = sum((self.jumlah_sel(i, t) for i in self.saldo_akun[kunci]), NOL)
        else:
            v = self.M.tb_awal.get(kunci, NOL) * sg
        self._tb[key] = v
        return v

    # ---------------------------------------------------------------- jalankan
    def semua_baris(self):
        return [i for i in self.P.urut if self.P.rows[i]['tipe'] in ('RUMUS', 'CEK', 'ASUMSI', 'AKTUAL')]

    def jalankan(self):
        hasil = []
        baris = self.semua_baris()
        for t in range(self.T):
            for i in baris:
                for idx in self.sel_semua(i):
                    try:
                        v = self.nilai(i, idx, t)
                    except Bergantung:
                        v = 'GALAT'
                    hasil.append((i, idx, t, v))
        self.hasil = hasil
        return hasil

    def sirkular_statis(self):
        """SCC rujukan dalam satu bulan (di luar AWAL/SEBELUM_YTD/BERIKUT), termasuk jalur masuk_ke."""
        P = self.P
        dep = defaultdict(set)
        for i, a in P.ast.items():
            def jl(n, bebas):
                if n[0] == 'ref' and not bebas and n[1] in P.rows:
                    dep[i].add(n[1])
                    if n[2] and n[2].saring and n[2].saring[0] in P.rows:
                        dep[i].add(n[2].saring[0])
                elif n[0] == 'neg':
                    jl(n[1], bebas)
                elif n[0] == 'bin':
                    jl(n[2], bebas); jl(n[3], bebas)
                elif n[0] == 'fn':
                    for z in n[3]:
                        jl(z, bebas or n[1] in FN_LINTAS_BULAN)
            jl(a, False)
        for tgt, lst in P.masuk.items():
            for f, sel in lst:
                dep[tgt].add(f)
        # Tarjan iteratif
        idx, low, on, st, out, c = {}, {}, set(), [], [], [0]
        for v0 in list(P.rows):
            if v0 in idx:
                continue
            work = [(v0, iter(sorted(dep[v0])))]
            idx[v0] = low[v0] = c[0]; c[0] += 1; st.append(v0); on.add(v0)
            while work:
                v, it = work[-1]
                nxt = next(it, None)
                if nxt is not None:
                    if nxt not in idx:
                        idx[nxt] = low[nxt] = c[0]; c[0] += 1; st.append(nxt); on.add(nxt)
                        work.append((nxt, iter(sorted(dep[nxt]))))
                    elif nxt in on:
                        low[v] = min(low[v], idx[nxt])
                    continue
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == idx[v]:
                    comp = []
                    while True:
                        w = st.pop(); on.discard(w); comp.append(w)
                        if w == v:
                            break
                    if len(comp) > 1 or v in dep[v]:
                        out.append(sorted(comp))
        return out

    def tulis(self, folder):
        os.makedirs(folder, exist_ok=True)
        P = self.P
        with open(os.path.join(folder, 'hasil.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['id', 'indeks', 'periode', 'nilai'])
            for i, idx, t, v in self.hasil:
                ind = '|'.join(f'{x}={m}' for x, m in zip(P.dims[i], idx))
                if isinstance(v, Decimal) and P.rows[i]['satuan'] in ('bulan', 'tanggal') and v >= 12000:
                    v = label_periode(v)
                w.writerow([i, ind, self.lab(t), fmt(v)])
        with open(os.path.join(folder, 'cek.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['id', 'indeks', 'periode', 'nilai', 'dinilai'])
            for i, idx, t, v in self.hasil:
                if P.rows[i]['tipe'] != 'CEK':
                    continue
                ind = '|'.join(f'{x}={m}' for x, m in zip(P.dims[i], idx))
                akt = self.cek_rujuk_aktual(i)
                dinilai = 'YA' if (not akt or self.M.periode[t][2] == 'AKTUAL') else 'TIDAK (merujuk AKTUAL, bulan BP)'
                w.writerow([i, ind, self.lab(t), fmt(v), dinilai])
        # TB
        self.siapkan_tb()
        semua = list(dict.fromkeys(list(self.M.tb_awal) + list(self.arus_akun) + list(self.saldo_akun)))
        with open(os.path.join(folder, 'tb_akhir.csv'), 'w', newline='', encoding='utf-8') as f, \
                open(os.path.join(folder, 'tb_rekon.csv'), 'w', newline='', encoding='utf-8') as g:
            w = csv.writer(f); w.writerow(['akun', 'periode', 'nilai'])
            w2 = csv.writer(g); w2.writerow(['akun', 'periode', 'dari_arus', 'dari_saldo', 'beda'])
            for t in range(self.T):
                for k in semua:
                    try:
                        v = self.tb_alami(k, t) * self.tanda_alami(k)
                        w.writerow([k, self.lab(t), fmt(v)])
                    except Bergantung:
                        w.writerow([k, self.lab(t), 'GALAT'])
                        continue
                    if self.arus_akun.get(k) and self.saldo_akun.get(k):
                        try:
                            a = self.tb_alami(k, t)
                            b = sum((self.jumlah_sel(i, t) for i in self.saldo_akun[k]), NOL)
                            w2.writerow([k, self.lab(t), fmt(a), fmt(b), fmt(a - b)])
                        except Bergantung:
                            w2.writerow([k, self.lab(t), 'GALAT', 'GALAT', 'GALAT'])
        stat = self.sirkular_statis()
        for comp in stat:
            self.catat('sirkular-statis', comp[0], '', '', ' ; '.join(comp[:30]) + (' ...' if len(comp) > 30 else ''))
        with open(os.path.join(folder, 'galat.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['jenis', 'id', 'indeks', 'periode', 'pesan'])
            for g_ in self.galat:
                w.writerow(g_)
        return stat

    def cek_rujuk_aktual(self, i):
        if not hasattr(self, '_cra'):
            self._cra = {}
        if i not in self._cra:
            seen, st, hit = set(), [i], False
            while st and not hit:
                u = st.pop()
                if u in seen:
                    continue
                seen.add(u)
                for n in jelajah(self.P.ast.get(u, ('enum', ''))):
                    if n[0] == 'ref' and n[1] in self.P.rows:
                        if self.P.rows[n[1]]['tipe'] == 'AKTUAL':
                            hit = True
                        elif self.P.rows[n[1]]['tipe'] == 'RUMUS':
                            st.append(n[1])
            self._cra[i] = hit
        return self._cra[i]


def jalan_utama(paket, masuk, keluar, bagi_nol='galat'):
    m = Mesin(paket, Masukan.dari_folder(masuk), bagi_nol=bagi_nol)
    m.jalankan()
    m.tulis(keluar)
    n_gal = Counter(g[0] for g in m.galat)
    ring = [f'paket {paket}', f'periode {m.T}', f'baris terhitung {len(m.semua_baris())}', f'sel x periode {len(m.hasil)}',
            f'galat/peringatan: {dict(n_gal)}']
    neraca = [(t, v) for i, idx, t, v in m.hasil if i == 'L1.15.CEK_NERACA']
    for t, v in neraca:
        ring.append(f'L1.15.CEK_NERACA {m.lab(t)} = {fmt(v)}')
    open(os.path.join(keluar, 'ringkas.txt'), 'w', encoding='utf-8').write('\n'.join(ring) + '\n')
    print('\n'.join(ring))


if __name__ == '__main__':
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    bn = 'nol' if '--bagi-nol=nol' in sys.argv else 'galat'
    if len(arg) != 3:
        print(__doc__)
        sys.exit(2)
    sys.setrecursionlimit(1000000)
    threading.stack_size(1 << 29)
    th = threading.Thread(target=jalan_utama, args=tuple(arg) + (bn,))
    th.start()
    th.join()
