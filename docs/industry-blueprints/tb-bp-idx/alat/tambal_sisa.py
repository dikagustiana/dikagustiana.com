"""Sisa celah dari pencabutan pengganjal (paket kerja kelima perbaikan registry). BP-SKEMA §15. Rincian: kerja/SISA-CELAH.md.

Idempoten; tanpa angka bisnis; NETRAL bila tidak diisi atau tidak ada shift tambahan yang dibuka.
  E2 dan E3:
  - JAM_ORANG_EFEKTIF[s] = jam orang tersedia shift dasar + operator shift tambahan yang dibuka (SHIFT_AKTIF x orang per lini x lini x
    jam per shift x hari kerja). CEK_JAM_ORANG membandingkan jam orang dengan jam ini, sejalan dengan CEK_KAP_UNIT (BP-SKEMA §14).
    JAM_ORANG_TERSEDIA dan HC_STASIUN tetap shift dasar. Hanya CEK_JAM_ORANG di bulan yang membuka shift tambahan yang berubah.
  - TARIF_BORONG_PRODUK[p,s] (ASUMSI): tarif borongan produk di stasiun/tahap; kosong berarti tarif stasiun TARIF_BORONG[s].
    TARIF_BORONG_SELISIH[p,s] = tarif produk dikurangi tarif stasiun bila diisi, selain itu nol. UPAH_VARIABEL menambah
    JUMLAH(keluaran borongan x selisih); E2 UPAH_VAR_PRODUK memakai tarif stasiun + selisih. Bila kosong, tambahannya tepat nol.
  Lapis khusus: catatan rendemen kosong disamakan dengan aturan rute (BP-SKEMA §14): kosong = rendemen penuh; tahap/stasiun yang tidak
  dilalui ditandai di penanda rute. Hanya teks.
Tiap rumus/catatan yang diubah ditegaskan sama dengan yang lama (lalu diganti) atau sudah sama dengan yang baru (dilewati); selain itu berhenti.
Pakai: python3 -I tambal_sisa.py <folder bp>. Dijalankan sesudah tambal_rute.py."""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'

# (kode, sisip sesudah, bagian, label_id, label_en, satuan, tipe, arus_saldo, rumus, dimensi, langkah, catatan, engine)
BARU = [
 ('JAM_ORANG_EFEKTIF', 'JAM_ORANG_TERSEDIA', 2, 'Jam orang tersedia termasuk shift tambahan', 'Labour hours available including extra shifts', 'jam',
  'RUMUS', 'KUANTITAS',
  '{E}.JAM_ORANG_TERSEDIA[s] + {E}.SHIFT_AKTIF[s] * {E}.ORANG_PER_LINI[s] * {E}.LINI[s] * {E}.JAM_SHIFT[s] * L1.1.HARI_KERJA', 's', '',
  'Shift dasar ditambah operator shift tambahan yang dibuka; pembanding cek jam orang', 'E2 E3'),
 ('TARIF_BORONG_PRODUK', 'TARIF_BORONG', 6, 'Tarif borongan per produk di stasiun', 'Piece rate by product and station', 'Rp/unit', 'ASUMSI',
  'TARIF', '', 'p,s', 'PAY P-C',
  'Kosong berarti memakai tarif borongan stasiun. Hanya berlaku di stasiun berbasis upah borongan', 'E2'),
 ('TARIF_BORONG_PRODUK', 'TARIF_BORONG', 6, 'Tarif borongan per produk di tahap', 'Piece rate by product and stage', 'Rp/unit', 'ASUMSI',
  'TARIF', '', 'p,s', 'PAY P-C',
  'Kosong berarti memakai tarif borongan tahap. Hanya berlaku di tahap berbasis upah borongan', 'E3'),
 ('TARIF_BORONG_SELISIH', 'TARIF_BORONG_PRODUK', 6, 'Selisih tarif borongan produk terhadap tarif stasiun', 'Product piece rate less station rate',
  'Rp/unit', 'RUMUS', 'TARIF',
  'JIKA(KOSONG({E}.TARIF_BORONG_PRODUK[p,s]), L1.0.NOL, {E}.TARIF_BORONG_PRODUK[p,s] - {E}.TARIF_BORONG[s])', 'p,s', '',
  'Tanpa selisih bila tarif produk kosong; dijumlah ke upah borongan stasiun', 'E2 E3'),
]
UPAH_E = ('(JUMLAH_s({E}.JAM_ORANG[s: {E}.BASIS_UPAH=JAM]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s(JUMLAH_p({E}.OUTPUT_STASIUN[p,s: {E}.BASIS_UPAH=BORONG]) '
          '* {E}.TARIF_BORONG[s])'
          '{X}) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)')
TAMBAH_BORONG = ' + JUMLAH_s(JUMLAH_p({E}.OUTPUT_STASIUN[p,s: {E}.BASIS_UPAH=BORONG] * {E}.TARIF_BORONG_SELISIH[p,s]))'
# (kode, engine, rumus lama, rumus baru, catatan baru atau None)
GANTI = [
 ('CEK_JAM_ORANG', 'E2 E3', 'MIN(L1.0.NOL, {E}.JAM_ORANG_TERSEDIA[s] - {E}.JAM_ORANG[s])',
  'MIN(L1.0.NOL, {E}.JAM_ORANG_EFEKTIF[s] - {E}.JAM_ORANG[s])',
  'Negatif berarti jam orang melebihi jam orang tersedia termasuk operator shift tambahan yang dibuka'),
 ('UPAH_VARIABEL', 'E2 E3', UPAH_E.replace('{X}', ''), UPAH_E.replace('{X}', TAMBAH_BORONG), None),
 ('UPAH_VAR_PRODUK', 'E2',
  '(JUMLAH_s({E}.INPUT_STASIUN[p,s: {E}.BASIS_UPAH=JAM] * {E}.JAM_ORANG_UNIT[p,s]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s({E}.OUTPUT_STASIUN[p,s: '
  '{E}.BASIS_UPAH=BORONG] * {E}.TARIF_BORONG[s])) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)',
  '(JUMLAH_s({E}.INPUT_STASIUN[p,s: {E}.BASIS_UPAH=JAM] * {E}.JAM_ORANG_UNIT[p,s]) * L1.9.TARIF_JAM_HARIAN + JUMLAH_s({E}.OUTPUT_STASIUN[p,s: '
  '{E}.BASIS_UPAH=BORONG] * ({E}.TARIF_BORONG[s] + {E}.TARIF_BORONG_SELISIH[p,s]))) * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH)', None),
]
# catatan lapis khusus: (berkas, id, catatan lama, catatan baru); hanya teks
CATATAN_L3 = [
 ('registry-L3-OPS-78.csv', 'L3.OPS78.REND_PCT_E3',
  'Unit keluar bagus ÷ unit masuk tahap; kosong berarti tahap tidak dilalui produk itu dan dianggap rendemen penuh',
  'Unit keluar bagus ÷ unit masuk tahap; kosong berarti rendemen penuh. Tahap yang tidak dilalui produk ditandai di penanda rute engine'),
 ('registry-L3-PRD-10.csv', 'L3.PRD10.REND_TAHAP',
  'Kosong pada tahap yang tidak dilalui produk; karet menurut kadar karet kering dan susut olah, kakao menurut kadar air',
  'Kosong berarti rendemen penuh; tahap yang tidak dilalui produk ditandai di penanda rute engine. Karet menurut kadar karet kering dan susut olah, kakao menurut kadar air'),
 ('registry-L3-PRD-61.csv', 'L3.PRD61.JAM_MESIN_UNIT_PS',
  'Kosong untuk suku cadang beli jadi, yang tidak melewati pusat kerja',
  'Kosong untuk suku cadang beli jadi; pusat kerja yang tidak dilewati produk ditandai di penanda rute engine'),
]


def baca(f):
    rd = csv.DictReader(open(f, encoding='utf-8')); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


def tambal(e):
    E = f'L2.{e}'; f = os.path.join(BP, f'registry-L2-{e}.csv')
    kol, rows = baca(f)
    baru = []
    for kode, sesudah, bag, lid, len_, sat, tipe, ars, rumus, dim, langkah, cat, eng in BARU:
        if e not in eng.split(): continue
        r = {k: '' for k in kol}
        r.update(id=f'{E}.{kode}', lapis='2', bagian=str(bag), label_id=lid, label_en=len_, satuan=sat, tipe=tipe, arus_saldo=ars,
                 rumus=rumus.replace('{E}', E), dimensi=dim, langkah=langkah, catatan=cat)
        if r['rumus']: parse(r['rumus'])
        baru.append((sesudah, r))
    ids = {r['id'] for _, r in baru}
    lama = {r['id']: r for r in rows if r['id'] in ids}          # idempoten: versi lama dibuang, lalu disisipkan lagi
    rows = [r for r in rows if r['id'] not in ids]
    for _, r in baru:                                              # kolom yang diisi skrip lain (pemilik, jenis_link) dipertahankan
        for k in ('pemilik', 'jenis_link'):
            if k in kol and r['id'] in lama: r[k] = lama[r['id']][k]
    byid = {r['id']: r for r in rows}
    ganti = lewat = 0
    for kode, eng, rl, rb, cat in GANTI:
        if e not in eng.split(): continue
        r = byid[f'{E}.{kode}']; rl, rb = rl.replace('{E}', E), rb.replace('{E}', E)
        parse(rb)
        if r['rumus'] == rb: lewat += 1
        elif r['rumus'] == rl: r['rumus'] = rb; ganti += 1
        else: raise SystemExit(f'{r["id"]}: rumus tidak sama dengan rumus lama maupun baru; tinjau ulang\n  sekarang: {r["rumus"]}\n  lama:     {rl}')
        if cat: r['catatan'] = cat
    out = list(rows)
    for sesudah, r in baru:
        t = f'{E}.{sesudah}'
        k = next(j for j, x in enumerate(out) if x['id'] == t)
        out.insert(k + 1, r)
    assert len(out) == len(rows) + len(baru) and len({r['id'] for r in out}) == len(out), e
    tulis(f, kol, out)
    print(e, 'baris baru', len(baru), '| rumus diganti', ganti, 'sudah baru', lewat)


for e in ('E2', 'E3'): tambal(e)
n = m = 0
for b, i, cl, cb in CATATAN_L3:
    f = os.path.join(BP, b)
    kol, rows = baca(f)
    r = next((x for x in rows if x['id'] == i), None)
    if r is None: raise SystemExit(f'{i} tidak ada di {b}')
    if r['catatan'] == cb: m += 1; continue
    if r['catatan'] != cl: raise SystemExit(f'{i}: catatan tidak sama dengan yang lama maupun baru\n  sekarang: {r["catatan"]}')
    r['catatan'] = cb; n += 1; tulis(f, kol, rows)
print('catatan lapis khusus: diganti', n, 'sudah baru', m)
