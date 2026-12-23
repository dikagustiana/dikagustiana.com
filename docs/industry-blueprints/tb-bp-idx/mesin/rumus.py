"""Parser rumus registry TB/BP (BP-SKEMA §4) menjadi pohon sintaks.

Simpul (tuple):
  ('ref', id, sel)        sel = None atau Sel
  ('enum', NAMA)          nilai enum / teks konstan
  ('huruf', 'p')          huruf dimensi sebagai nilai (anggota yang sedang terikat)
  ('neg', a)
  ('bin', op, a, b)       op dalam + - * /
  ('fn', NAMA, huruf|None, [arg...])   JUMLAH_c -> ('fn','JUMLAH','c',...)
"""
import re

ID_RE = re.compile(r'L[123](?:\.[A-Z0-9_]+)+')
FN_RE = re.compile(r'([A-Z][A-Z_]*?)(?:_([a-z]))?\(')
FUNGSI_DIM = {'JUMLAH', 'MAKS', 'ARGMAKS', 'PRODUK_HILIR', 'PERTAMA', 'SUSUN', 'RATA', 'MIN'}


class Sel:
    """Isi kurung siku: daftar (huruf, anggota|None) dan saringan atribut (id_atribut, nilai) opsional."""
    __slots__ = ('item', 'saring', 'teks')

    def __init__(self, teks):
        self.teks = teks
        kiri, saring = teks, None
        m = re.search(r':\s*(L[123](?:\.[A-Z0-9_]+)+)\s*=\s*(.+)$', teks)
        if m:
            kiri = teks[:m.start()]
            saring = (m.group(1), m.group(2).strip())
        self.item = []
        for bag in kiri.split(','):
            bag = bag.strip()
            if not bag:
                continue
            if '=' in bag:
                a, b = bag.split('=', 1)
                self.item.append((a.strip(), b.strip()))
            else:
                self.item.append((bag, None))
        self.saring = saring

    def __repr__(self):
        return f'Sel({self.teks!r})'


class GalatParse(Exception):
    pass


def _token(t):
    i, n, out = 0, len(t), []
    while i < n:
        ch = t[i]
        if ch.isspace():
            i += 1
            continue
        m = ID_RE.match(t, i)
        if m and (i == 0 or not (t[i - 1].isalnum() or t[i - 1] in '_.')):
            j = m.end()
            sel = None
            if j < n and t[j] == '[':
                k = t.index(']', j)
                sel = Sel(t[j + 1:k])
                j = k + 1
            out.append(('REF', m.group(0), sel))
            i = j
            continue
        m = FN_RE.match(t, i)
        if m:
            out.append(('FN', m.group(1), m.group(2)))
            i = m.end()  # '(' sudah dimakan
            continue
        m = re.compile(r'[A-Z][A-Z0-9_]*').match(t, i)
        if m:
            out.append(('ENUM', m.group(0)))
            i = m.end()
            continue
        m = re.compile(r'[a-z](?![A-Za-z0-9_])').match(t, i)
        if m:
            out.append(('HURUF', m.group(0)))
            i = m.end()
            continue
        m = re.compile(r'\d+(?:\.\d+)?').match(t, i)
        if m:
            out.append(('ANGKA', m.group(0)))
            i = m.end()
            continue
        if ch in '+-*/(),':
            out.append((ch,))
            i += 1
            continue
        raise GalatParse(f'karakter tak dikenal {ch!r} di posisi {i}: {t}')
    out.append(('END',))
    return out


class _P:
    def __init__(self, teks):
        self.tk = _token(teks)
        self.i = 0
        self.teks = teks

    def lihat(self):
        return self.tk[self.i]

    def makan(self, jenis=None):
        t = self.tk[self.i]
        if jenis and t[0] != jenis:
            raise GalatParse(f'harap {jenis}, dapat {t} di {self.teks}')
        self.i += 1
        return t

    def ekspr(self):
        a = self.suku()
        while self.lihat()[0] in '+-':
            op = self.makan()[0]
            a = ('bin', op, a, self.suku())
        return a

    def suku(self):
        a = self.faktor()
        while self.lihat()[0] in '*/':
            op = self.makan()[0]
            a = ('bin', op, a, self.faktor())
        return a

    def faktor(self):
        t = self.lihat()
        if t[0] == '-':
            self.makan()
            return ('neg', self.faktor())
        if t[0] == '+':
            self.makan()
            return self.faktor()
        if t[0] == '(':
            self.makan()
            a = self.ekspr()
            self.makan(')')
            return a
        if t[0] == 'REF':
            self.makan()
            return ('ref', t[1], t[2])
        if t[0] == 'ENUM':
            self.makan()
            return ('enum', t[1])
        if t[0] == 'HURUF':
            self.makan()
            return ('huruf', t[1])
        if t[0] == 'ANGKA':
            self.makan()
            return ('angka', t[1])
        if t[0] == 'FN':
            self.makan()
            args = []
            if self.lihat()[0] != ')':
                args.append(self.ekspr())
                while self.lihat()[0] == ',':
                    self.makan()
                    args.append(self.ekspr())
            self.makan(')')
            return ('fn', t[1], t[2], args)
        raise GalatParse(f'token tak terduga {t} di {self.teks}')


def parse(teks):
    p = _P(teks)
    a = p.ekspr()
    if p.lihat()[0] != 'END':
        raise GalatParse(f'sisa token {p.lihat()} di {teks}')
    return a


def jelajah(node):
    """Semua simpul (prefix order)."""
    yield node
    k = node[0]
    if k == 'neg':
        yield from jelajah(node[1])
    elif k == 'bin':
        yield from jelajah(node[2])
        yield from jelajah(node[3])
    elif k == 'fn':
        for a in node[3]:
            yield from jelajah(a)
