"""Sisa registry Fase 7 (paket kerja ketujuh perbaikan registry). BP-SKEMA §17. Rincian: kerja/SISA-REGISTRY-7.md.

Idempoten; tanpa angka bisnis. Tiap rumus/catatan yang diubah ditegaskan sama dengan yang lama (lalu diganti) atau sudah sama dengan
yang baru (dilewati); selain itu berhenti. Pakai: python3 -I tambal_sisa7.py <folder bp>. Dijalankan sesudah tambal_ops33.py.

Butir A (E2 dan E3): HC_STASIUN[s] (kebutuhan operator, diekspor lewat IF_HC_BUTUH ke cek operator lapis umum L1.9.CEK_HC) ikut
  menghitung shift tambahan yang dibuka: orang per lini x lini x (shift dasar + SHIFT_AKTIF). Sejalan dengan CEK_KAP_UNIT (§14) dan
  CEK_JAM_ORANG (§15). JAM_ORANG_TERSEDIA tetap shift dasar: rumusnya tidak lagi lewat HC_STASIUN melainkan langsung
  orang per lini x lini x shift dasar x jam per shift x hari kerja (urutan kali sama dengan dulu, jadi hasilnya sama persis).
  Hanya HC_STASIUN, IF_HC_BUTUH, L2.IF.HC_BUTUH, dan L1.9.CEK_HC di bulan yang membuka shift tambahan yang berubah.
Butir B (lapis khusus PRD-21, PRD-23 ke E2; PRD-14 ke E3): kemasan lain selain anggota kemasan campuran yang sudah ada.
  <P>.KELOMPOK_KEMASAN[m] (ASUMSI teks): KEMASAN_LAIN menandai anggota bahan kemasan lain (mis. pembungkus gulungan, peti, segel).
  <P>.KEMASAN_LAIN_UNIT[p,m] (ASUMSI): pemakaian kemasan lain per unit keluar bagus.
  <P>.KEMASAN_LAIN_RESEP[p,m] (RUMUS) = isian itu hanya untuk bahan bertanda; masuk_ke resep engine untuk bahan bertanda
    (E2 RESEP[p,m: KELOMPOK_KEMASAN=KEMASAN_LAIN]; E3 RESEP_KELUAR, yang memang per unit barang jadi). Baris perantara ini membuat
    atribut penanda dirujuk rumus (validator prinsip 1: saringan di masuk_ke saja tidak dihitung sebagai pemakaian).
  E2: <P>.BASIS_KEMASAN_LAIN[m] (RUMUS teks BAGUS) masuk_ke BASIS_PAKAI bahan bertanda, sehingga basisnya per unit keluar bagus
    (pola L3.PRD03.BASIS_PAKAI_KEMASAN).
  Netral: tanpa bahan bertanda, saringan tidak mencakup sel mana pun. Anggota kemasan campuran yang sudah punya pengisi anggota tetap
  (karton, drum, kantong) tetap memakai pengisinya walau ditandai (pengisi anggota tetap lebih khusus dari saringan).
Butir C (penjaga pembagi yang tersisa, BP-SKEMA §13): bentuk penjaga baku `JIKA(d, a / d, L1.0.NOL)`.
  - L2.E8.TERSERAP_PCT (kelas a ragu -> dijaga): tanpa jam kapasitas tidak ada jam yang bisa menyerap upah, jadi porsi terserap nol
    dan seluruh upah kelompok langsung engine ini menjadi bench (pos menganggur yang sudah ada); uang tidak hilang.
  - Tujuh pembagi di baris CEK lapis khusus (validator kini mengizinkan bentuk penjaga baku di CEK, BP-SKEMA §17).
  Netral bila pembagi tidak nol.
Butir D (OPS-33, BP-SKEMA §16):
  - L3.OPS33.VOL_DINE_IN dibagi faktor skenario volume (pola KIRIM_KE_DAPUR): cover engine kapasitas sudah memuat skenario volume,
    lalu L2.E2.VOL_JUAL_BP mengalikannya lagi. Netral bila skenario volume kosong.
  - Memo L3.OPS33.BIAYA_RESEP_PORSI memakai harga bahan engine BOM sesudah skenario (L2.E2.HARGA_BAHAN) untuk semua bahan, bukan harga
    transfer saja: bahan beli langsung tidak lagi bernilai nol di food cost teoretis. Untuk bahan dari gudang nilainya sama (harga
    transfer x faktor skenario bahan). Mengubah memo food cost teoretis OPS-33 (tidak sampai laporan).
  - Tidak diubah: bahan INTERNAL tanpa produk asal tetap berharga transfer nol (memilih sumber harga lain adalah keputusan pemilik;
    sudah terlihat di CEK_BAHAN_KELUAR_MASUK).
"""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'

# Butir A: (kode, engine, rumus lama, rumus baru, catatan baru atau None)
GANTI_A = [
 ('HC_STASIUN', 'E2 E3', '{E}.ORANG_PER_LINI[s] * {E}.LINI[s] * {E}.SHIFT[s]',
  '{E}.ORANG_PER_LINI[s] * {E}.LINI[s] * ({E}.SHIFT[s] + {E}.SHIFT_AKTIF[s])',
  'Shift dasar ditambah shift tambahan yang dibuka; dibaca cek operator lapis umum'),
 ('JAM_ORANG_TERSEDIA', 'E2 E3', '{E}.HC_STASIUN[s] * {E}.JAM_SHIFT[s] * L1.1.HARI_KERJA',
  '{E}.ORANG_PER_LINI[s] * {E}.LINI[s] * {E}.SHIFT[s] * {E}.JAM_SHIFT[s] * L1.1.HARI_KERJA',
  'Shift dasar saja; operator shift tambahan ada di jam orang efektif'),
]


def baca(f):
    rd = csv.DictReader(open(f, encoding='utf-8')); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


def ganti(f, daftar, sub):
    """daftar: (id, rumus lama, rumus baru, catatan baru atau None); sub: fungsi pengganti teks {E}."""
    kol, rows = baca(f); byid = {r['id']: r for r in rows}; n = m = 0
    for i, rl, rb, cat in daftar:
        r = byid.get(i)
        if r is None: raise SystemExit(f'{i} tidak ada di {f}')
        rl, rb = sub(rl), sub(rb); parse(rb)
        if r['rumus'] == rb: m += 1
        elif r['rumus'] == rl: r['rumus'] = rb; n += 1
        else: raise SystemExit(f'{i}: rumus tidak sama dengan rumus lama maupun baru; tinjau ulang\n  sekarang: {r["rumus"]}\n  lama:     {rl}')
        if cat is not None: r['catatan'] = cat
    tulis(f, kol, rows)
    return n, m


def butir_a():
    for e in ('E2', 'E3'):
        E = f'L2.{e}'
        d = [(f'{E}.{k}', rl, rb, c) for k, eng, rl, rb, c in GANTI_A if e in eng.split()]
        n, m = ganti(os.path.join(BP, f'registry-L2-{e}.csv'), d, lambda s: s.replace('{E}', E))
        print(f'A {e}: rumus diganti {n}, sudah baru {m}')


# Butir B: (berkas, awalan, engine, sesudah baris, resep engine, perlu baris basis)
PAKET_B = [('registry-L3-PRD-21.csv', 'L3.PRD21', 'E2', 'L3.PRD21.KARTON_PER_PCS', 'RESEP', True),
           ('registry-L3-PRD-23.csv', 'L3.PRD23', 'E2', 'L3.PRD23.DRUM_PER_UNIT', 'RESEP', True),
           ('registry-L3-PRD-14.csv', 'L3.PRD14', 'E3', 'L3.PRD14.KANTONG_RESEP', 'RESEP_KELUAR', False)]


def baris_b(P, e, resep, basis, acuan):
    sar = f'{P}.KELOMPOK_KEMASAN=KEMASAN_LAIN'
    umum = dict(lapis='3', bagian=acuan['bagian'], langkah=acuan['langkah'])
    out = [dict(umum, id=f'{P}.KELOMPOK_KEMASAN', label_id='Kelompok bahan kemasan lain', label_en='Other packaging material group',
                satuan='teks', tipe='ASUMSI', arus_saldo='TEKS', dimensi='m', sumber_aktual='Spesifikasi kemasan',
                catatan='KEMASAN_LAIN untuk anggota bahan kemasan lain yang pemakaiannya diisi per unit keluar; kosong untuk bahan lain. '
                        'Anggota kemasan yang sudah punya baris pemakaian sendiri di lapis khusus ini tetap memakai baris itu walau ditandai'),
           dict(umum, id=f'{P}.KEMASAN_LAIN_UNIT', label_id='Pemakaian kemasan lain per unit keluar', label_en='Other packaging usage per unit out',
                satuan='satuan/unit', tipe='ASUMSI', arus_saldo='TARIF', dimensi='p,m', sumber_aktual='Spesifikasi kemasan',
                catatan='Per unit keluar bagus, termasuk kemasan pecah atau rusak; hanya dipakai untuk bahan bertanda kemasan lain. '
                        'Kosong berarti produk itu tidak memakai kemasan tersebut'),
           dict(umum, id=f'{P}.KEMASAN_LAIN_RESEP', label_id='Resep kemasan lain per unit keluar', label_en='Other packaging recipe per unit out',
                satuan='satuan/unit', tipe='RUMUS', arus_saldo='TARIF', rumus=f'{P}.KEMASAN_LAIN_UNIT[p,m: {sar}]', dimensi='p,m',
                masuk_ke=f'L2.{e}.{resep}[p,m: {sar}]', catatan='Mengisi resep engine hanya untuk bahan bertanda kemasan lain')]
    if basis:
        out.append(dict(umum, id=f'{P}.BASIS_KEMASAN_LAIN', label_id='Basis pemakaian kemasan lain', label_en='Usage basis of other packaging',
                        satuan='teks', tipe='RUMUS', arus_saldo='TEKS', rumus='BAGUS', dimensi='m', masuk_ke=f'L2.{e}.BASIS_PAKAI[m: {sar}]',
                        catatan='Kemasan lain dipakai per unit keluar bagus'))
    return out


def butir_b():
    for berkas, P, e, sesudah, resep, basis in PAKET_B:
        f = os.path.join(BP, berkas); kol, rows = baca(f); ids = [r['id'] for r in rows]
        acuan = rows[ids.index(sesudah)]
        baru = baris_b(P, e, resep, basis, acuan); n = m = 0
        for r in baru:
            if r.get('rumus'): parse(r['rumus'])
            lengkap = {k: r.get(k, '') for k in kol}
            if r['id'] in ids:
                x = rows[ids.index(r['id'])]
                beda = [k for k in kol if k not in ('pemilik', 'jenis_link') and x[k] != lengkap[k]]
                if beda: raise SystemExit(f'{r["id"]}: sudah ada tetapi berbeda dari rancangan di kolom {beda}')
                m += 1; continue
            k = ids.index(sesudah) + 1 + n
            rows.insert(k, lengkap); ids.insert(k, r['id']); n += 1
        assert len(set(ids)) == len(ids)
        tulis(f, kol, rows)
        print(f'B {P}: baris baru {n}, sudah ada {m}')


# Butir C: (berkas, id, rumus lama, rumus baru)
def jaga(a, d): return f'JIKA({d}, {a} / {d}, L1.0.NOL)'


_S42 = 'L3.OPS42.SUSUT_ANGKUT_PCT'
_BBM = f'(L1.0.SATU - {_S42}[p=BBM industri])'; _LPG = f'(L1.0.SATU - {_S42}[p=LPG tabung])'; _GAS = f'(L1.0.SATU - {_S42}[p=gas curah])'
_V42 = ' - JUMLAH_c(L2.E6.VOL_BP[v={v},c] * L2.E6.MUATAN_EFEKTIF[v={v},c])'
GANTI_C = [
 ('registry-L2-E8.csv', 'L2.E8.TERSERAP_PCT',
  'MIN(L1.0.SATU, JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r]) / JUMLAH_r(L2.E8.JAM_KAPASITAS[r]))',
  'MIN(L1.0.SATU, ' + jaga('JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r])', 'JUMLAH_r(L2.E8.JAM_KAPASITAS[r])') + ')'),
 ('registry-L3-OPS-37.csv', 'L3.OPS37.CEK_BBM_KM',
  'L3.OPS37.LITER_VOUCHER[v] / L3.OPS37.KM_GPS[v] - L2.E6.STANDAR[v,m=solar]',
  jaga('L3.OPS37.LITER_VOUCHER[v]', 'L3.OPS37.KM_GPS[v]') + ' - L2.E6.STANDAR[v,m=solar]'),
 ('registry-L3-OPS-42.csv', 'L3.OPS42.CEK_VOLUME_E1_E6_BBM',
  f'JUMLAH_c(L2.E1.VOL_JUAL_BP[p=BBM industri,c]) / {_BBM}' + _V42.format(v='truk tangki BBM'),
  jaga('JUMLAH_c(L2.E1.VOL_JUAL_BP[p=BBM industri,c])', _BBM) + _V42.format(v='truk tangki BBM')),
 ('registry-L3-OPS-42.csv', 'L3.OPS42.CEK_VOLUME_E1_E6_GAS',
  f'JUMLAH_c(L2.E1.VOL_JUAL_BP[p=LPG tabung,c] / {_LPG} + L2.E1.VOL_JUAL_BP[p=gas curah,c] / {_GAS})' + _V42.format(v='truk dan skid gas'),
  'JUMLAH_c(' + jaga('L2.E1.VOL_JUAL_BP[p=LPG tabung,c]', _LPG) + ' + ' + jaga('L2.E1.VOL_JUAL_BP[p=gas curah,c]', _GAS) + ')'
  + _V42.format(v='truk dan skid gas')),
 ('registry-L3-OPS-44.csv', 'L3.OPS44.CEK_LABA_KONTRAK',
  '(L2.E7.PDPT_KUM[r] - L2.E7.BIAYA_KUM[r]) / L2.E7.PDPT_KUM[r] - L3.OPS44.MARGIN_TUTUP[r]',
  jaga('(L2.E7.PDPT_KUM[r] - L2.E7.BIAYA_KUM[r])', 'L2.E7.PDPT_KUM[r]') + ' - L3.OPS44.MARGIN_TUTUP[r]'),
 ('registry-L3-PRD-05.csv', 'L3.PRD05.CEK_KARUNG',
  'L2.E3.VOL_PROD[p] - L3.PRD05.KARUNG_AKTUAL[p] / L3.PRD05.KARUNG_TON[p]',
  'L2.E3.VOL_PROD[p] - ' + jaga('L3.PRD05.KARUNG_AKTUAL[p]', 'L3.PRD05.KARUNG_TON[p]')),
 ('registry-L3-PRD-19.csv', 'L3.PRD19.CEK_PCS',
  'L2.E3.VOL_PROD[p] - L3.PRD19.PCS_BAIK_AKT[p] / L3.PRD19.PCS_PER_UNIT[p]',
  'L2.E3.VOL_PROD[p] - ' + jaga('L3.PRD19.PCS_BAIK_AKT[p]', 'L3.PRD19.PCS_PER_UNIT[p]')),
]


def butir_c():
    per = {}
    for b, i, rl, rb in GANTI_C: per.setdefault(b, []).append((i, rl, rb, None))
    for b, d in per.items():
        n, m = ganti(os.path.join(BP, b), d, lambda s: s)
        print(f'C {b}: rumus diganti {n}, sudah baru {m}')


# Butir D: (id, rumus lama, rumus baru, catatan baru)
_SKV = '(L1.0.SATU + L1.17.SKEN_VOL)'
GANTI_D = [
 ('L3.OPS33.VOL_DINE_IN', 'JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c])) * L3.OPS33.PORSI_PER_COVER[p]',
  f'JIKA(L1.0.SATU + L1.17.SKEN_VOL, JUMLAH_t(JUMLAH_c(L2.E5.TERJUAL[t,c])) * L3.OPS33.PORSI_PER_COVER[p] / {_SKV}, L1.0.NOL)',
  'engine kapasitas membatasi cover lewat kapasitas; engine BOM menjual porsinya. Cover sudah memuat skenario volume, jadi porsi dasar '
  'dibagi faktor skenario volume agar skenario volume tidak berlaku ganda'),
 ('L3.OPS33.BIAYA_RESEP_PORSI', 'JUMLAH_m(L2.E2.RESEP[p,m] * L3.OPS33.HARGA_TRANSFER[m] * (L1.0.SATU + L1.17.SKEN_BAHAN))',
  'JUMLAH_m(L2.E2.RESEP[p,m] * L2.E2.HARGA_BAHAN[m])',
  'Semua bahan resep pada harga bahan engine BOM sesudah skenario: bahan dari gudang pada harga transfer, bahan beli langsung pada harga beli'),
]


def butir_d():
    n, m = ganti(os.path.join(BP, 'registry-L3-OPS-33.csv'), GANTI_D, lambda s: s)
    print(f'D OPS-33: rumus diganti {n}, sudah baru {m}')


butir_a()
butir_b()
butir_c()
butir_d()
