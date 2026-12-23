"""Penjaga pembagi nol (idempoten; tanpa angka bisnis; netral bila pembagi tidak nol). BP-SKEMA §13.

Daftar baris dan rumusnya ada di alat/data/penjaga.csv (berkas, id, kelas, rumus_lama, rumus_baru), dibangkitkan sekali oleh
alat/analisis_pembagi.py --rencana dari registry sebelum tambal ini. Untuk tiap baris skrip ini menegaskan:
  - rumus sekarang sama persis dengan rumus_lama (lalu diganti), atau sudah sama dengan rumus_baru (dilewati);
  - selain itu berhenti: registry sumber berubah dan rencana harus ditinjau ulang.
Kelas a: a / d menjadi JIKA(d, a / d, L1.0.NOL) (rasio, tarif, rata-rata, kuantitas, memo).
Kelas b: alokasi pool engine dijaga dengan cara yang sama, dan pool yang jumlah driver-nya nol dibebankan penuh ke kapasitas
menganggur engine itu (L2.E<n>.IDLE), sehingga uangnya tetap sampai laporan dan CEK_ALOKASI tetap nol.
Pakai: python3 -I tambal_penjaga.py <folder bp>. Dijalankan sesudah tambal_gerak.py."""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'penjaga.csv')


def baca(f):
    rd = csv.DictReader(open(f, encoding='utf-8')); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


rencana = baca(DATA)[1]
per = {}
for u in rencana:
    per.setdefault(u['berkas'], {})
    assert u['id'] not in per[u['berkas']], ('ganda', u['id'])
    assert u['rumus_lama'] != u['rumus_baru'], u['id']
    parse(u['rumus_baru'])
    per[u['berkas']][u['id']] = u
ganti = lewat = 0
for b in sorted(per):
    f = os.path.join(BP, b)
    if not os.path.exists(f): raise SystemExit(f'{b} tidak ada di {BP}')
    kol, rows = baca(f)
    sisa = dict(per[b]); ubah = False
    for r in rows:
        u = sisa.pop(r['id'], None)
        if not u: continue
        if r['rumus'] == u['rumus_baru']: lewat += 1; continue
        if r['rumus'] != u['rumus_lama']:
            raise SystemExit(f'{r["id"]}: rumus tidak sama dengan rumus_lama di penjaga.csv; tinjau ulang rencana\n  sekarang: {r["rumus"]}\n  lama:     {u["rumus_lama"]}')
        assert r['tipe'] == 'RUMUS', r['id']
        r['rumus'] = u['rumus_baru']; ganti += 1; ubah = True
    if sisa: raise SystemExit(f'{b}: baris tidak ditemukan: {sorted(sisa)}')
    if ubah: tulis(f, kol, rows)
print('penjaga pembagi:', ganti, 'diganti,', lewat, 'sudah berpenjaga, dari', len(rencana), 'baris di', len(per), 'berkas')
