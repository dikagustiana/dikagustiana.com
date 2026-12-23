"""Inventaris operasi bagi di registry (L1, L2 semua engine, L3 semua paket).

Pakai: python3 -I analisis_pembagi.py [folder bp] [keluaran.csv] [--rencana]
--rencana (hanya pada registry SEBELUM tambal_penjaga) menulis alat/data/penjaga.csv: rumus lama dan baru tiap baris yang dijaga.
Baku: /home/claude/kerja/bp, keluaran /home/claude/kerja/PENJAGA-PEMBAGI.csv, ringkasan ke stdout.

Untuk tiap simpul bagi (a / d) dicatat:
  status  KONSTAN   pembagi hanya konstanta L1.0, L1.1.HARI_KAL, atau HARI_DALAM_BULAN (tidak bisa nol);
          DIJAGA    ada leluhur JIKA(c, ..a/d.., ..) dengan c sama dengan d (atau d berupa MAKS/MIN_BATAS yang tidak bisa nol tidak
                    dihitung di sini), atau JIKA(SAMA(d, L1.0.NOL), .., ..a/d..);
          SEBAGIAN  hanya dijaga KOSONG(..) atau syarat lain (bukan d sendiri): nol yang diisi tetap bisa membagi nol;
          TANPA     tanpa penjaga.
  sampai  LAPORAN   baris itu menjangkau baris L1.15 bukan CEK lewat rumus atau masuk_ke;
          MEMO_CEK  hanya menjangkau memo atau CEK.
  kelas   a  rasio, tarif, rata-rata, kuantitas, memo, atau per unit (satuan bukan Rp, atau arus_saldo TARIF/MEMO/KUANTITAS);
          b  hasil berupa uang yang dibagi (satuan Rp dan arus_saldo ARUS/SALDO/SUBTOTAL), termasuk alokasi.
Rumus bagi di tingkat paket (registry-L2-IF.csv dirakit) diperiksa terpisah: hasilnya nol bagi.
"""
import csv, glob, os, re, sys
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ARG = [a for a in sys.argv[1:] if not a.startswith('--')]
BP = ARG[0] if len(ARG) > 0 else '/home/claude/kerja/bp'
OUT = ARG[1] if len(ARG) > 1 else '/home/claude/kerja/PENJAGA-PEMBAGI.csv'

ID_RE = re.compile(r'L[123](?:\.[A-Z0-9_]+)+')
FN_RE = re.compile(r'([A-Z][A-Z_]*?)(?:_([a-z]))?\(')
ENUM_RE = re.compile(r'[A-Z][A-Z0-9_]*')
HURUF_RE = re.compile(r'[a-z](?![A-Za-z0-9_])')
ANGKA_RE = re.compile(r'\d+(?:\.\d+)?')
TETAP_PEMBAGI = re.compile(r'^(L1\.0\.[A-Z_]+|L1\.1\.HARI_KAL|HARI_DALAM_BULAN\(L1\.1\.PERIODE\))$')


# ---------- parser bertanda letak (tata bahasa sama dengan mesin/rumus.py) ----------
def token(t):
    i, n, out = 0, len(t), []
    while i < n:
        ch = t[i]
        if ch.isspace():
            i += 1; continue
        m = ID_RE.match(t, i)
        if m and (i == 0 or not (t[i - 1].isalnum() or t[i - 1] in '_.')):
            j = m.end()
            if j < n and t[j] == '[':
                j = t.index(']', j) + 1
            out.append(('REF', t[i:j], i, j)); i = j; continue
        m = FN_RE.match(t, i)
        if m:
            out.append(('FN', m.group(1), i, m.end(), m.group(2))); i = m.end(); continue
        for jenis, rx in (('ENUM', ENUM_RE), ('HURUF', HURUF_RE), ('ANGKA', ANGKA_RE)):
            m = rx.match(t, i)
            if m:
                out.append((jenis, m.group(0), i, m.end())); i = m.end(); break
        else:
            if ch in '+-*/(),':
                out.append((ch, ch, i, i + 1)); i += 1; continue
            raise ValueError(f'karakter tak dikenal {ch!r}: {t}')
    out.append(('END', '', n, n))
    return out


class Simpul:
    __slots__ = ('k', 'op', 'anak', 'a', 'b', 'nama', 'teks')

    def __init__(self, k, a, b, anak=(), op=None, nama=None, teks=None):
        self.k, self.a, self.b, self.anak, self.op, self.nama, self.teks = k, a, b, list(anak), op, nama, teks


class P:
    def __init__(self, t):
        self.t, self.tk, self.i = t, token(t), 0

    def lihat(self): return self.tk[self.i]

    def makan(self):
        x = self.tk[self.i]; self.i += 1; return x

    def ekspr(self):
        a = self.suku()
        while self.lihat()[0] in '+-':
            op = self.makan()[0]; b = self.suku(); a = Simpul('bin', a.a, b.b, (a, b), op)
        return a

    def suku(self):
        a = self.faktor()
        while self.lihat()[0] in '*/':
            op = self.makan()[0]; b = self.faktor(); a = Simpul('bin', a.a, b.b, (a, b), op)
        return a

    def faktor(self):
        t = self.lihat()
        if t[0] in '-+':
            self.makan(); f = self.faktor(); return Simpul('neg', t[2], f.b, (f,))
        if t[0] == '(':
            self.makan(); e = self.ekspr(); tt = self.makan(); assert tt[0] == ')'
            return Simpul('kurung', t[2], tt[3], (e,))
        if t[0] in ('REF', 'ENUM', 'HURUF', 'ANGKA'):
            self.makan(); return Simpul(t[0].lower(), t[2], t[3], teks=t[1])
        if t[0] == 'FN':
            self.makan(); args = []
            if self.lihat()[0] != ')':
                args.append(self.ekspr())
                while self.lihat()[0] == ',':
                    self.makan(); args.append(self.ekspr())
            tt = self.makan(); assert tt[0] == ')', self.t
            return Simpul('fn', t[2], tt[3], args, nama=t[1] + ('_' + t[4] if t[4] else ''))
        raise ValueError(f'token tak terduga {t} di {self.t}')


def parse(t):
    p = P(t); e = p.ekspr(); assert p.lihat()[0] == 'END', t; return e


def norm(s):
    s = re.sub(r'\s+', '', s)
    while s.startswith('(') and s.endswith(')'):
        d, ok = 0, True
        for k, ch in enumerate(s):
            d += ch == '('; d -= ch == ')'
            if d == 0 and k < len(s) - 1: ok = False; break
        if not ok: break
        s = s[1:-1]
    return s


def bagi_semua(rumus, akar=None):
    """Daftar (simpul bagi, leluhur [(simpul, indeks anak)]) dalam urutan muncul."""
    out = []

    def jl(n, anc):
        if n.k == 'bin' and n.op == '/':
            out.append((n, list(anc)))
        for k, c in enumerate(n.anak):
            jl(c, anc + [(n, k)])
    jl(akar or parse(rumus), [])
    return out


def status_jaga(rumus, n, anc):
    d = norm(rumus[n.anak[1].a:n.anak[1].b])
    if TETAP_PEMBAGI.match(d): return 'KONSTAN', ''
    sebagian = ''
    for (m, k) in anc:
        if m.k == 'fn' and m.nama == 'JIKA' and len(m.anak) >= 2:
            c = norm(rumus[m.anak[0].a:m.anak[0].b])
            if k == 1 and c == d: return 'DIJAGA', c
            sm = m.anak[0]
            if k == 2 and sm.k == 'fn' and sm.nama == 'SAMA' and len(sm.anak) == 2:
                u, v = (norm(rumus[x.a:x.b]) for x in sm.anak)
                if (u, v) in ((d, 'L1.0.NOL'), ('L1.0.NOL', d)): return 'DIJAGA', c
            if k in (1, 2): sebagian = sebagian or c
    return ('SEBAGIAN', sebagian) if sebagian else ('TANPA', '')


# ---------- muat registry ----------
def baca(f):
    return list(csv.DictReader(open(f, encoding='utf-8')))


def muat(bp):
    rows = {}
    for f in sorted(glob.glob(os.path.join(bp, 'registry-*.csv'))):
        for r in baca(f):
            r['_berkas'] = os.path.basename(f); rows[r['id']] = r
    return rows


def graf(rows, paket_glob='/home/claude/kerja/paket/*/registry-L2-IF.csv'):
    maju = defaultdict(set)
    for i, r in rows.items():
        for x in ID_RE.findall(r['rumus']): maju[x].add(i)
        if r['masuk_ke']:
            for x in ID_RE.findall(r['masuk_ke']): maju[i].add(x)
    for f in glob.glob(paket_glob):
        for r in baca(f):
            for x in ID_RE.findall(r['rumus']): maju[x].add(r['id'])
            rows.setdefault(r['id'], dict(r, _berkas='registry-L2-IF.csv'))
    return maju


def jangkau(rows, maju):
    """Baris yang menjangkau baris laporan L1.15 bukan CEK."""
    sasar = {i for i, r in rows.items() if i.startswith('L1.15.') and r['tipe'] != 'CEK'}
    mundur = defaultdict(set)
    for a, bs in maju.items():
        for b in bs: mundur[b].add(a)
    seen, st = set(sasar), list(sasar)
    while st:
        x = st.pop()
        for y in mundur[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen


def kelas(r):
    s = r['satuan'].strip()
    if s == 'Rp' and r['arus_saldo'] in ('ARUS', 'SALDO', 'SUBTOTAL'): return 'b'
    return 'a'


def inventaris(bp=BP):
    rows = muat(bp)
    maju = graf(rows)
    lap = jangkau(rows, maju)
    hasil = []
    for i, r in rows.items():
        if r['_berkas'] == 'registry-L2-IF.csv' or '/' not in r['rumus']: continue
        for k, (n, anc) in enumerate(bagi_semua(r['rumus'])):
            st, syarat = status_jaga(r['rumus'], n, anc)
            hasil.append(dict(berkas=r['_berkas'], id=i, ke=k, tipe=r['tipe'], satuan=r['satuan'], arus_saldo=r['arus_saldo'],
                              jenis_link=r.get('jenis_link', ''), akun=r['akun_penampung'],
                              pembilang=r['rumus'][n.anak[0].a:n.anak[0].b], pembagi=r['rumus'][n.anak[1].a:n.anak[1].b],
                              status=st, syarat=syarat, sampai='LAPORAN' if i in lap else 'MEMO_CEK', kelas=kelas(r)))
    return rows, hasil


def lapis(b):
    if b == 'registry-L1.csv': return 'L1'
    if b.startswith('registry-L2-'): return 'L2'
    return 'L3'


# ---------- rancangan penjaga ----------
MASA = re.compile(r'(UMUR|SISA_|MASA|CADANGAN|CAD_DEV|KAP_KATALIS)')
ENGINE_POOL = re.compile(r'^L2\.(E\d+)\.ALOKASI$')
# kelas a yang ragu: pembilangnya tidak pasti nol saat pembagi nol, atau kosong punya arti lain; nol diam-diam bisa menyembunyikan
# isian yang kurang atau memindah uang ke pos lain. Dibiarkan galat dan dicatat.
RAGU = {
    'L2.E2.INPUT_STASIUN': 'rendemen atau lolos uji nol bukan proses yang tidak dilalui; input nol menghilangkan bahan',
    'L2.E3.INPUT_STASIUN': 'catatan rendemen kosong berarti tahap tidak dilalui (rendemen penuh), bukan input nol',
    'L2.E1.BELI_UNIT': 'faktor terima kosong berarti isian kurang; pembelian nol menghilangkan biaya',
    'L3.OPS41.UMUR_EFEKTIF': 'jarak tempuh nol berarti umur tak hingga, bukan nol',
    'L3.OPS41.PELEPASAN_UNIT': 'unit per masa (pelepasan); sama dengan pola amortisasi',
    'L2.E8.TERSERAP_PCT': 'kapasitas jam kosong: upah terserap penuh atau bench penuh adalah keputusan akuntansi',
    'L2.E7.PROGRES_KUM': 'progres pengakuan pendapatan; anggaran kosong bukan proyek yang tidak berjalan',
    'L3.OPS32.GARANSI_DARI_SERVIS': 'beban garansi per bulan dibagi pendapatan lalu dikalikan kembali; produk tanpa pendapatan menghilangkan beban',
}
# kelas b yang satuannya tarif tetapi membagi uang bersama (alokasi harga transaksi, biaya per jam dari biaya total)
UANG = {
    'L2.E10.ALOK_PERANGKAT': 'kelas b: harga transaksi dibagi menurut harga jual berdiri sendiri',
    'L2.E10.BIAYA_JAM': 'kelas b: biaya SDM total dibagi jam operasi dan jam fase',
}
RAGU_POLA = re.compile(r'^L2\.E\d+\.FAKTOR_SERAP$')  # kapasitas normal kosong: diserap penuh atau menganggur penuh adalah keputusan akuntansi


def putuskan(x, rows):
    """aksi: SUDAH, JAGA_A, JAGA_B, TETAP (dengan alasan)."""
    r = rows[x['id']]
    if x['status'] in ('KONSTAN', 'DIJAGA'): return 'SUDAH', x['status'].lower()
    if x['tipe'] == 'CEK': return 'TETAP', 'CEK: validator melarang konstanta nol di CEK; tidak sampai laporan'
    if x['id'] in RAGU: return 'TETAP', 'kelas a ragu: ' + RAGU[x['id']]
    if x['id'] in UANG: return 'TETAP', UANG[x['id']]
    if RAGU_POLA.match(x['id']): return 'TETAP', 'kelas a ragu: kapasitas normal kosong; serap penuh atau menganggur penuh belum diputuskan'
    if ENGINE_POOL.match(x['id']): return 'JAGA_B', 'alokasi pool; sisa pool tanpa basis ke kapasitas menganggur'
    e = x['id'].split('.')[1]
    if r.get('jenis_link') == 'ALOKASI' and re.search(rf'L2\.{e}\.POOL_VAR\[g\] \* ', x['pembilang']) and x['sampai'] == 'MEMO_CEK':
        return 'JAGA_B', 'bagian variabel alokasi pool (memo); sisanya ikut ke kapasitas menganggur'
    sat = r['satuan'].strip()
    if sat == 'Rp' and r['arus_saldo'] in ('ARUS', 'SALDO', 'SUBTOTAL'):
        return 'TETAP', 'kelas b: uang dibagi tanpa pos penampung sisa yang sudah ada'
    if sat == 'Rp' and x['sampai'] == 'LAPORAN':
        return 'TETAP', 'kelas b: jumlah uang memo yang masuk ke engine'
    if sat.startswith('Rp') and r.get('jenis_link') == 'ALOKASI' and x['sampai'] == 'LAPORAN':
        return 'TETAP', 'kelas b: tarif hasil membagi uang bersama'
    # uang per masa/cadangan hanya bila sampai laporan; tarif memo per unit (mis. penyusutan cetakan per pcs, biaya per boe) = kelas a
    if sat.startswith('Rp') and MASA.search(x['pembagi']) and x['sampai'] == 'LAPORAN':
        return 'TETAP', 'kelas b: uang per masa atau per cadangan (amortisasi, deplesi)'
    return 'JAGA_A', 'kelas a: rasio, tarif, rata-rata, kuantitas, atau memo'


def tulis_ulang(rumus, pilih):
    """Bungkus simpul bagi ke-k (k di pilih) menjadi JIKA(pembagi, a / d, L1.0.NOL); bagian lain teksnya tetap."""
    akar = parse(rumus)
    urut = [n for n, _ in bagi_semua(rumus, akar)]
    target = {id(urut[k]) for k in pilih}

    def teks(n):
        out, pos = [], n.a
        for c in n.anak:
            out.append(rumus[pos:c.a]); out.append(teks(c)); pos = c.b
        out.append(rumus[pos:n.b])
        t = ''.join(out)
        if id(n) in target:
            d = n.anak[1]
            dt = teks(d)
            if d.k == 'kurung': dt = teks(d.anak[0])
            t = f'JIKA({dt}, {t}, L1.0.NOL)'
        return t
    return rumus[:akar.a] + teks(akar) + rumus[akar.b:]


def rencana(rows, h):
    for x in h: x['aksi'], x['alasan'] = putuskan(x, rows)
    per = defaultdict(list)
    for x in h:
        if x['aksi'] in ('JAGA_A', 'JAGA_B'): per[x['id']].append(int(x['ke']))
    ubah = []
    for i, ks in per.items():
        r = rows[i]
        kel = {x['aksi'] for x in h if x['id'] == i and x['aksi'] in ('JAGA_A', 'JAGA_B')}
        ubah.append(dict(berkas=r['_berkas'], id=i, kelas='b' if 'JAGA_B' in kel else 'a', rumus_lama=r['rumus'],
                         rumus_baru=tulis_ulang(r['rumus'], ks)))
    # kelas b: sisa pool yang tidak punya basis (jumlah driver nol) masuk ke kapasitas menganggur engine itu
    for i in sorted(per):
        m = ENGINE_POOL.match(i)
        if not m: continue
        e = m.group(1); r = rows[i]
        mm = re.fullmatch(rf'\(L2\.{e}\.POOL_VAR\[g\] \+ L2\.{e}\.TETAP_DISERAP\[g\]\) \* (L2\.{e}\.[A-Z_]+\[g,([a-z])\]) / JUMLAH_\2\(\1\)', r['rumus'])
        assert mm, (i, r['rumus'])
        idle = rows[f'L2.{e}.IDLE']
        assert idle['rumus'] == f'JUMLAH_g(L2.{e}.POOL_TETAP[g]) - JUMLAH_g(L2.{e}.TETAP_DISERAP[g])', idle['rumus']
        ubah.append(dict(berkas=idle['_berkas'], id=idle['id'], kelas='b', rumus_lama=idle['rumus'],
                         rumus_baru=idle['rumus'] + f' + JUMLAH_g(JIKA(JUMLAH_{mm.group(2)}({mm.group(1)}), L1.0.NOL, L2.{e}.POOL_VAR[g] + L2.{e}.TETAP_DISERAP[g]))'))
    return sorted(ubah, key=lambda u: (u['berkas'], u['id']))


if __name__ == '__main__':
    rows, h = inventaris()
    if '--rencana' in sys.argv and 'JIKA(' in rows.get('L2.E2.IDLE', {}).get('rumus', ''):
        sys.exit('registry sudah bertambal penjaga; --rencana hanya untuk registry sebelum tambal_penjaga.py')
    ubah = rencana(rows, h) if '--rencana' in sys.argv else None
    kol = ['berkas', 'id', 'ke', 'tipe', 'satuan', 'arus_saldo', 'jenis_link', 'akun', 'pembilang', 'pembagi', 'status', 'syarat', 'sampai', 'kelas']
    if ubah is not None:
        kol += ['aksi', 'alasan']
        f = os.path.join(HERE, 'data', 'penjaga.csv')
        with open(f, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=['berkas', 'id', 'kelas', 'rumus_lama', 'rumus_baru']); w.writeheader(); w.writerows(ubah)
        print('rencana:', len(ubah), 'baris diubah ->', f)
        c3 = Counter((x['aksi'], x['alasan']) for x in h)
        for k in sorted(c3): print(' ', k, c3[k])
    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(h)
    print('operasi bagi:', len(h), '| baris:', len({x['id'] for x in h}))
    c = Counter((lapis(x['berkas']), x['status']) for x in h)
    for k in sorted(c): print(' ', k, c[k])
    c2 = Counter((x['status'], x['sampai'], x['kelas'], x['tipe']) for x in h if x['status'] in ('TANPA', 'SEBAGIAN'))
    for k in sorted(c2): print(' ', k, c2[k])
