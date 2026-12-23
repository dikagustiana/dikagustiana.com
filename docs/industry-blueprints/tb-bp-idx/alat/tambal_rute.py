"""Rute produk per stasiun (E2) dan tahap (E3), rendemen kosong E3, dan kapasitas unit dengan shift tambahan. BP-SKEMA §14.

Idempoten; tanpa angka bisnis; NETRAL bila penanda rute tidak diisi (kosong = produk melewati stasiun/tahap, seperti sebelum blok ini).
  - TIDAK_LEWAT[p,s] (ASUMSI teks): YA bila produk p tidak melewati stasiun/tahap s. Pola sama dengan STASIUN_PROSES (YA; kosong = bukan).
  - LEWAT[p,s]: penanda angka, SATU bila lewat, NOL bila tidak.
  - INPUT_RANTAI[p,s]: unit yang harus masuk rantai pada titik s supaya keluaran bagus tercapai; reject (E2) dan rendemen (E3) hanya
    dihitung di stasiun/tahap yang dilewati. Bila semua lewat, sama persis dengan INPUT_STASIUN lama.
  - INPUT_STASIUN = INPUT_RANTAI bila lewat, NOL bila tidak. Semua yang diturunkan darinya (keluaran, jam mesin, jam orang, borongan,
    energi, shift tambahan per produk, kapasitas terpakai, bahan berbasis proses, alokasi pool) ikut tanpa diubah.
  - INPUT_UNIT = unit masuk rantai di titik pertama (bukan unit masuk stasiun pertama, yang nol bila stasiun pertama dilompati).
  - E3 REND_EF[p,s]: rendemen efektif. Kosong berarti penuh (catatan registry); tahap yang tidak dilalui juga penuh. Dipakai keluaran,
    susut, dan cek rendemen; isian rendemen yang terisi dipakai apa adanya.
  - KAP_BULAN_EFEKTIF[s] = JAM_EFEKTIF x KAP_JAM; CEK_KAP_UNIT membandingkan input dengan kapasitas ini (shift tambahan yang dibuka
    ikut dihitung). KAP_BULAN tetap kapasitas shift dasar. Hanya CEK_KAP_UNIT di bulan yang membuka shift tambahan yang berubah.
Tiap rumus yang diubah ditegaskan sama dengan rumus lama (lalu diganti) atau sudah sama dengan rumus baru (dilewati); selain itu berhenti.
Pakai: python3 -I tambal_rute.py <folder bp>. Dijalankan sesudah tambal_penjaga.py (rumus yang diubah di sini tidak diubah penjaga;
INPUT_STASIUN tetap tanpa penjaga pembagi seperti keputusan paket penjaga, lihat kerja/PENJAGA-PEMBAGI.csv)."""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'

# (kode, sisip sesudah, bagian, label_id, label_en, satuan, tipe, arus_saldo, rumus, dimensi, langkah, catatan, engine)
BARU = [
 ('KAP_BULAN_EFEKTIF', 'KAP_BULAN', 2, 'Kapasitas per bulan termasuk shift tambahan', 'Monthly capacity including extra shifts', 'unit', 'RUMUS',
  'KUANTITAS', '{E}.JAM_EFEKTIF[s] * {E}.KAP_JAM[s]', 's', '', 'Shift dasar ditambah shift tambahan yang dibuka; pembanding cek kapasitas unit', 'E2 E3'),
 ('TIDAK_LEWAT', 'CEK_KAP_UNIT', 2, 'Produk tidak melewati stasiun', 'Product skips station', 'teks', 'ASUMSI', 'TEKS', '', 'p,s', 'PRD PR-E',
  'YA bila produk tidak melewati stasiun ini; kosong berarti produk melewatinya. Produk yang tidak lewat tidak masuk stasiun itu: '
  'tanpa reject, jam, upah borongan, energi, dan kapasitas di sana', 'E2'),
 ('TIDAK_LEWAT', 'CEK_KAP_UNIT', 2, 'Produk tidak melalui tahap', 'Product skips stage', 'teks', 'ASUMSI', 'TEKS', '', 'p,s', 'PRD PR-E',
  'YA bila produk tidak melalui tahap ini; kosong berarti produk melaluinya. Produk yang tidak lewat tidak masuk tahap itu: '
  'rendemennya penuh, tanpa jam, upah borongan, energi, produk ikutan, dan kapasitas di sana', 'E3'),
 ('LEWAT', 'TIDAK_LEWAT', 2, 'Penanda produk melewati stasiun', 'Product passes station flag', 'x', 'RUMUS', 'KUANTITAS',
  'JIKA(SAMA({E}.TIDAK_LEWAT[p,s], YA), L1.0.NOL, L1.0.SATU)', 'p,s', '', 'Pengali dari isian rute: menghapus arus produk di stasiun yang tidak dilewati', 'E2 E3'),
 ('REND_EF', 'REND_PCT', 6, 'Rendemen efektif per tahap', 'Effective stage yield', '%', 'RUMUS', 'TARIF',
  'JIKA({E}.LEWAT[p,s], JIKA(KOSONG({E}.REND_PCT[p,s]), L1.0.SATU, {E}.REND_PCT[p,s]), L1.0.SATU)', 'p,s', '',
  'Rendemen kosong berarti penuh; tahap yang tidak dilalui juga penuh. Isian rendemen yang terisi dipakai apa adanya', 'E3'),
 ('INPUT_RANTAI', '-INPUT_STASIUN', 2, 'Unit masuk rantai pada stasiun', 'Units entering the route at station', 'unit', 'RUMUS', 'KUANTITAS',
  '{E}.VOL_PROD[p] / PRODUK_HILIR_s(L1.0.SATU - JIKA({E}.LEWAT[p,s], {E}.REJECT_PCT[p,s], L1.0.NOL))', 'p,s', '',
  'Output bagus dibagi hasil bagus stasiun yang dilewati dari s ke hilir', 'E2'),
 ('INPUT_RANTAI', '-INPUT_STASIUN', 2, 'Unit masuk rantai pada tahap', 'Units entering the route at stage', 'unit', 'RUMUS', 'KUANTITAS',
  '{E}.VOL_PROD[p] / PRODUK_HILIR_s({E}.REND_EF[p,s])', 'p,s', '',
  'Output bagus dibagi perkalian rendemen efektif dari tahap ini ke hilir', 'E3'),
]
# (kode, engine, rumus lama, rumus baru, catatan baru atau None)
GANTI = [
 ('INPUT_STASIUN', 'E2', '{E}.VOL_PROD[p] / PRODUK_HILIR_s(L1.0.SATU - {E}.REJECT_PCT[p,s])',
  'JIKA({E}.LEWAT[p,s], {E}.INPUT_RANTAI[p,s], L1.0.NOL)', 'Tanpa unit masuk bila produk tidak melewati stasiun; selain itu unit masuk rantai pada stasiun ini'),
 ('INPUT_STASIUN', 'E3', '{E}.VOL_PROD[p] / PRODUK_HILIR_s({E}.REND_PCT[p,s])',
  'JIKA({E}.LEWAT[p,s], {E}.INPUT_RANTAI[p,s], L1.0.NOL)', 'Tanpa unit masuk bila produk tidak melalui tahap; selain itu unit masuk rantai pada tahap ini'),
 ('INPUT_UNIT', 'E2 E3', 'PERTAMA_s({E}.INPUT_STASIUN[p,s])', 'PERTAMA_s({E}.INPUT_RANTAI[p,s])',
  'Unit masuk rantai di titik pertama; sama dengan unit masuk stasiun pertama yang dilewati'),
 ('OUTPUT_STASIUN', 'E3', '{E}.INPUT_STASIUN[p,s] * {E}.REND_PCT[p,s]', '{E}.INPUT_STASIUN[p,s] * {E}.REND_EF[p,s]', None),
 ('SUSUT_PCT', 'E3', 'L1.0.SATU - {E}.REND_PCT[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s])',
  'L1.0.SATU - {E}.REND_EF[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s])', None),
 ('CEK_REND', 'E3', 'MIN(L1.0.NOL, L1.0.SATU - {E}.REND_PCT[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s]))',
  'MIN(L1.0.NOL, {E}.LEWAT[p,s] * (L1.0.SATU - {E}.REND_EF[p,s] - JUMLAH_b({E}.KOEF_IKUTAN[p,b,s])))',
  'Negatif berarti jumlah porsi melebihi input; tahap yang tidak dilalui tidak diperiksa'),
 ('CEK_KAP_UNIT', 'E2 E3', 'MIN(L1.0.NOL, {E}.KAP_BULAN[s] - JUMLAH_p({E}.INPUT_STASIUN[p,s]))',
  'MIN(L1.0.NOL, {E}.KAP_BULAN_EFEKTIF[s] - JUMLAH_p({E}.INPUT_STASIUN[p,s]))', None),
]
CATATAN = {
 ('CEK_KAP_UNIT', 'E2'): 'Pembanding kapasitas unit termasuk shift tambahan yang dibuka; produk yang tidak melewati stasiun tidak dihitung',
 ('CEK_KAP_UNIT', 'E3'): 'Negatif berarti beban input melebihi kapasitas tahap termasuk shift tambahan yang dibuka',
 ('REND_PCT', 'E3'): 'Unit keluar bagus ÷ unit masuk tahap; kosong berarti rendemen penuh. Tahap yang tidak dilalui ditandai di penanda rute',
 ('KAP_BULAN', 'E2'): 'Kapasitas shift dasar',
 ('KAP_BULAN', 'E3'): 'Kapasitas shift dasar',
}


def tambal(e):
    E = f'L2.{e}'; f = os.path.join(BP, f'registry-L2-{e}.csv')
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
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
    for (kode, eng), cat in CATATAN.items():
        if eng == e: byid[f'{E}.{kode}']['catatan'] = cat
    out = list(rows)
    for sesudah, r in baru:                                        # '-X' berarti sisip sebelum X
        sebelum = sesudah.startswith('-'); t = f'{E}.{sesudah.lstrip("-")}'
        k = next(j for j, x in enumerate(out) if x['id'] == t)
        out.insert(k if sebelum else k + 1, r)
    assert len(out) == len(rows) + len(baru) and len({r['id'] for r in out}) == len(out), e
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(out)
    print(e, 'baris baru', len(baru), '| rumus diganti', ganti, 'sudah baru', lewat)


for e in ('E2', 'E3'): tambal(e)
