"""Revisi registry 10, tahap 1 (BP-SKEMA §18). Rincian dan dampak: kerja/REVISI-10.md. Rencana: kerja/RENCANA-REVISI-10a.md dan -10b.md.

Idempoten; tanpa angka bisnis. Tiap sel yang diubah ditegaskan sama dengan isi lama (lalu diganti) atau sudah sama dengan isi baru
(dilewati); selain itu berhenti. Baris yang bukan sasaran tidak disentuh.
Pakai: python3 -I tambal_revisi10.py <folder bp> <folder peta>. Dijalankan sesudah tambal_sisa7.py, sebelum gabung_spec.py.

R-b01  E8: utang gaji engine dihapus (utang gaji kelompok langsung sudah penuh di L1.9.UTANG_GAJI). Baris UTANG_GAJI dan HARI_UTANG_GAJI,
       akun K8_UTANG_GAJI, dan tiga pengisi lapis khusus (OPS-63, 68, 74) dihapus; dua baris OPS-52 membaca lapis umum; peta dialihkan.
R-b02  E8: dasar PPN keluaran memuat uang muka kontrak saat diterima.
R-b03  E12: PPN di dalam piutang kanal kredit mengikuti dasar PPN, bukan nilai transaksi penuh.
R-b05  E8: penagihan ulang biaya perjalanan hanya atas pekerjaan yang ditagih.
R-b08  E8: pemakaian bahan mendapat akun beban (K8_HPP).
R-b09  E8: kapitalisasi pengembangan mendapat akun pengurang beban (akun baru KAPITALISASI_BIAYA).
R-b10  E10: sama dengan R-b09.
R-b13, R-a21  OPS-63 dan PRD-60: akun pengisi biaya perbaikan garansi disamakan dengan sel tujuannya.
R-b17  E8: amortisasi saldo pembuka aset pengembangan. Netral bila sisa masa tidak diisi.
"""
import csv, os, re, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
PETA = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/kerja/peta'
E8, E10, E12 = 'registry-L2-E8.csv', 'registry-L2-E10.csv', 'registry-L2-E12.csv'
AKUN_KAPITAL = 'Pengurang beban – biaya dikapitalisasi ke aset'


def baca(f):
    with open(f, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


# (berkas, id, {kolom: (lama, baru)})
_PB = '(L1.9.BIAYA_SDM[k={k}] * L2.E8.PORSI_BERSAMA)'
_TL, _ST = _PB.format(k='TIDAK_LANGSUNG'), _PB.format(k='STAF_PABRIK')
_GL = 'JIKA(KOSONG(L2.E8.MASA_AMORT_PENGEMBANGAN), L1.0.NOL, GARIS_LURUS(L2.E8.KAPITAL_PENGEMBANGAN, L2.E8.MASA_AMORT_PENGEMBANGAN, L1.1.PERIODE))'
GANTI = [
 # R-b01
 (E8, 'L2.E8.IF_LIAB_OPS_LAIN', {'rumus': ('JUMLAH_c(L2.E8.PDPT_MUKA[c]) + L2.E8.UTANG_GAJI', 'JUMLAH_c(L2.E8.PDPT_MUKA[c])')}),
 ('registry-L3-OPS-52.csv', 'L3.OPS52.SELISIH_HARI_KAS', {'rumus': ('L1.14.DSO[c] - L2.E8.HARI_UTANG_GAJI', 'L1.14.DSO[c] - L1.9.HARI_BAYAR_GAJI')}),
 ('registry-L3-OPS-52.csv', 'L3.OPS52.UTANG_GAJI_BPJS', {
   'rumus': ('L2.E8.UTANG_GAJI', 'L1.9.UTANG_GAJI[k=LANGSUNG] + L1.9.UTANG_BPJS[k=LANGSUNG]'),
   'label_id': ('Utang gaji (utang BPJS belum tercakup)', 'Utang gaji dan utang BPJS tenaga langsung'),
   'label_en': ('Payroll payable (BPJS payable not yet covered)', 'Direct labour payroll and BPJS payable')}),
 # R-b02
 (E8, 'L2.E8.IF_DASAR_PPN', {
   'rumus': ('L2.E8.IF_DASAR_PIUTANG[c]', '(L2.E8.TAGIHAN[c] + L2.E8.UM_KONTRAK_TERIMA[c]) * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])'),
   'label_id': ('Ekspor: dasar PPN keluaran per kanal', 'Ekspor: dasar PPN keluaran per kanal, termasuk uang muka diterima'),
   'label_en': ('Export: output VAT base by channel', 'Export: output VAT base by channel, incl. advances received'),
   'catatan': ('', 'PPN keluaran terutang saat uang muka diterima; dasar tagihan sudah dikurangi bagian yang diakui dari uang muka, jadi tidak kena ganda. '
                   'Dasar piutang tidak memuat uang muka karena diterima tunai')}),
 # R-b05
 (E8, 'L2.E8.PDPT_TAGIH_DINAS', {
   'rumus': ('L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p]',
             'L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p] * JIKA(L2.E8.VOL_KERJA_P[p], L2.E8.VOL_JUAL_P[p] / L2.E8.VOL_KERJA_P[p], L1.0.NOL)'),
   'catatan': ('Dianggap ditagih dan diakui di bulan yang sama',
               'Hanya bagian perjalanan atas unit yang ditagih; perjalanan untuk pekerjaan tanpa tagihan tidak ditagih ulang. '
               'Dianggap ditagih dan diakui di bulan yang sama')}),
 # R-b08
 (E8, 'L2.E8.BIAYA_BAHAN', {'arus_saldo': ('SUBTOTAL', 'ARUS'), 'akun_penampung': ('', 'TB:Beban pokok jasa – per lini jasa')}),
 # R-b09
 (E8, 'L2.E8.POOL_SDM_TL', {'rumus': (f'({_TL}) * (L1.0.SATU - L2.E8.PORSI_KAPITAL)', f'{_TL} - L2.E8.KAPITAL_SDM_TL')}),
 (E8, 'L2.E8.POOL_STAF', {'rumus': (f'({_ST}) * (L1.0.SATU - L2.E8.PORSI_KAPITAL)', f'{_ST} - L2.E8.KAPITAL_STAF')}),
 (E8, 'L2.E8.KAPITAL_PENGEMBANGAN', {'rumus': (f'({_TL} + {_ST}) * L2.E8.PORSI_KAPITAL', 'L2.E8.KAPITAL_SDM_TL + L2.E8.KAPITAL_STAF')}),
 # R-b10
 (E10, 'L2.E10.POOL_SDM_OPS', {'rumus': ('L2.E10.DASAR_SDM - L2.E10.KAPITAL_TOTAL - L2.E10.RD_TOTAL',
                                         'L2.E10.DASAR_SDM - L2.E10.KAPITAL_PENGURANG - L2.E10.RD_TOTAL')}),
 # R-b17
 (E8, 'L2.E8.AMORT_PENGEMBANGAN', {'rumus': (_GL, _GL + ' + L2.E8.PENGEMBANGAN_AWAL_LEPAS')}),
 # R-b03
 (E12, 'L2.E12.IF_DASAR_PIUTANG', {
   'rumus': ('L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c])',
             '(L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c]) + L2.E12.PPN_PIUTANG[c]) / (L1.0.SATU + L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN)'),
   'label_id': ('Ekspor: dasar tagihan per kanal', 'Ekspor: dasar tagihan per kanal, setara sebelum PPN'),
   'label_en': ('Export: billing base by channel', 'Export: billing base by channel, pre-VAT equivalent'),
   'catatan': ('', 'Dibagi faktor PPN karena lapis umum mengalikannya lagi; hasilnya piutang = nilai tagihan kredit + PPN di dalam tagihan')}),
 # R-b13 dan R-a21
 ('registry-L3-OPS-63.csv', 'L3.OPS63.BIAYA_PERBAIKAN_E7', {'akun_penampung': ('TB:Provisi garansi produk', 'TB:Provisi biaya pemeliharaan')}),
 ('registry-L3-PRD-60.csv', 'L3.PRD60.BIAYA_PERBAIKAN_GARANSI', {'akun_penampung': ('TB:Provisi garansi produk', 'TB:Provisi biaya pemeliharaan')}),
]


def rp(i, bagian, lid, len_, arus, rumus, dim, fsli, akun='', catatan=''):
    return dict(id=i, lapis='2', bagian=bagian, label_id=lid, label_en=len_, satuan='Rp', tipe='RUMUS', arus_saldo=arus, rumus=rumus,
                dimensi=dim, fsli=fsli, akun_penampung=akun, catatan=catatan)


_AK = 'TB:' + AKUN_KAPITAL
_FS = 'Beban SDM – pengurang, dikapitalisasi ke aset pengembangan'
_CT = 'Pengurang beban gaji yang akunnya tercatat penuh di lapis umum; keluar dari pool dan masuk aset pengembangan'
_BP, _SA = 'BULAN_PERTAMA(L1.1.PERIODE)', 'AWAL(L2.E8.SALDO_PENGEMBANGAN)'
# (berkas, sesudah id, baris baru)
BARU = [
 (E8, 'L2.E8.MASA_AMORT_PENGEMBANGAN', [
   rp('L2.E8.KAPITAL_SDM_TL', '11', 'Upah tidak langsung yang dikapitalisasi sebagai pengembangan', 'Indirect labour capitalised as development', 'ARUS',
      f'{_TL[1:-1]} * L2.E8.PORSI_KAPITAL', '-', _FS, _AK, _CT),
   rp('L2.E8.KAPITAL_STAF', '11', 'Gaji staf penyelia yang dikapitalisasi sebagai pengembangan', 'Supervisory staff cost capitalised as development', 'ARUS',
      f'{_ST[1:-1]} * L2.E8.PORSI_KAPITAL', '-', _FS, _AK, _CT)]),
 (E8, 'L2.E8.KAPITAL_PENGEMBANGAN', [
   dict(id='L2.E8.SISA_MASA_PENGEMBANGAN', lapis='2', bagian='11', label_id='Sisa masa amortisasi saldo pembuka aset pengembangan, dalam bulan',
        label_en='Remaining amortisation period of opening development asset in months', satuan='bulan', tipe='ASUMSI', arus_saldo='KUANTITAS',
        dimensi='-', langkah='FA FA-D', catatan='Kosong berarti saldo pembuka aset pengembangan tidak diamortisasi'),
   rp('L2.E8.PENGEMBANGAN_AWAL_LEPAS', '11', 'Amortisasi saldo pembuka aset pengembangan', 'Opening development asset amortisation', 'MEMO',
      f'MIN(JIKA({_BP}, {_SA}, AWAL(L2.E8.PENGEMBANGAN_AWAL_SISA)), JIKA({_BP}, JIKA(L2.E8.SISA_MASA_PENGEMBANGAN, '
      f'{_SA} / L2.E8.SISA_MASA_PENGEMBANGAN, L1.0.NOL), AWAL(L2.E8.PENGEMBANGAN_AWAL_LEPAS)))', '-', 'Analisis',
      catatan='Cicilan tetap saldo pembuka dibagi sisa masa, berhenti saat sisa habis; masuk AMORT_PENGEMBANGAN'),
   rp('L2.E8.PENGEMBANGAN_AWAL_SISA', '11', 'Sisa saldo pembuka aset pengembangan belum diamortisasi', 'Opening development asset remaining', 'MEMO',
      f'JIKA({_BP}, {_SA}, AWAL(L2.E8.PENGEMBANGAN_AWAL_SISA)) - L2.E8.PENGEMBANGAN_AWAL_LEPAS', '-', 'Analisis')]),
 (E10, 'L2.E10.KAPITAL_TOTAL', [
   rp('L2.E10.KAPITAL_PENGURANG', '9', 'Pengurang biaya SDM karena dikapitalisasi', 'Staff cost offset for capitalised development', 'ARUS',
      'L2.E10.KAPITAL_TOTAL', '-', 'Beban SDM – pengurang, dikapitalisasi ke aset takberwujud', _AK,
      'Pengurang beban gaji yang akunnya tercatat penuh di lapis umum; keluar dari pool layanan dan masuk aset takberwujud')]),
 (E12, 'L2.E12.TAGIH_KREDIT', [
   rp('L2.E12.PPN_PIUTANG', '14', 'PPN di dalam tagihan kredit', 'VAT within credit billings', 'SUBTOTAL',
      'L2.E12.IF_DASAR_PPN[c] * L2.E12.PORSI_KREDIT[c] * L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN', 'c', 'Piutang usaha – dasar tagihan',
      catatan='Kanal agen hanya memungut PPN atas komisi dan layanan, bukan atas nilai transaksi penuh; porsi internal sudah keluar di dasar PPN')]),
]
HAPUS = [(E8, 'L2.E8.HARI_UTANG_GAJI', 'hari'), (E8, 'L2.E8.UTANG_GAJI', 'Rp'),
         ('registry-L3-OPS-63.csv', 'L3.OPS63.HARI_GAJI_E8', 'hari'), ('registry-L3-OPS-68.csv', 'L3.OPS68.HARI_UTANG_GAJI_E8', 'hari'),
         ('registry-L3-OPS-74.csv', 'L3.OPS74.HARI_UTANG_GAJI_E8', 'hari')]
PETA_GANTI = [('PETA-OPS-63.csv', 'L3.OPS63.HARI_GAJI_E8'), ('PETA-OPS-68.csv', 'L3.OPS68.HARI_UTANG_GAJI_E8'),
              ('PETA-OPS-74.csv', 'L3.OPS74.HARI_UTANG_GAJI_E8')]
PETA_BARU = 'L1.9.HARI_BAYAR_GAJI'
AKUN_F, AKUN_HAPUS = 'akun-tambahan-K8.csv', dict(kunci='K8_UTANG_GAJI', nama='Utang gaji dan upah tenaga jasa', lapis='2', jenis='liabilitas')
AKUN_BARU = dict(kunci='KAPITALISASI_BIAYA', nama=AKUN_KAPITAL, lapis='2', jenis='beban')


def registry():
    for b in sorted({x[0] for x in GANTI} | {x[0] for x in BARU} | {x[0] for x in HAPUS}):
        f = os.path.join(BP, b); kol, rows = baca(f); byid = {r['id']: r for r in rows}; n = [0, 0, 0, 0]
        assert len(byid) == len(rows), f'{b}: id ganda'
        sudah = [r['id'] for b2, _, baru in BARU if b2 == b for r in baru if r['id'] in byid]
        for b2, i, sel in GANTI:
            if b2 != b: continue
            assert i in byid, f'{i} tidak ada di {b}'
            r = byid[i]
            for k, (lama, baru) in sel.items():
                if k == 'rumus': parse(baru)
                if r[k] == baru: n[1] += 1
                else:
                    assert r[k] == lama, f'{i}.{k}: bukan isi lama maupun baru; tinjau ulang\n  sekarang: {r[k]}\n  lama:     {lama}'
                    r[k] = baru; n[0] += 1
        for b2, sesudah, baru in BARU:
            if b2 != b: continue
            assert sesudah in byid, f'{sesudah} tidak ada di {b}'
            k = [r['id'] for r in rows].index(sesudah) + 1
            for x in baru:
                if x.get('rumus'): parse(x['rumus'])
                lengkap = {c: x.get(c, '') for c in kol}
                if x['id'] in byid:
                    beda = [c for c in kol if c not in ('pemilik', 'jenis_link') and byid[x['id']][c] != lengkap[c]]
                    assert not beda, f'{x["id"]}: sudah ada tetapi berbeda dari rancangan di kolom {beda}'
                    continue
                rows.insert(k, lengkap); k += 1; n[2] += 1
        assert not sudah or n[2] == 0, f'{b}: baris baru hanya ada sebagian: {sudah}'
        buang = [(i, s) for b2, i, s in HAPUS if b2 == b]
        ada = [i for i, s in buang if i in byid]
        assert not ada or len(ada) == len(buang), f'{b}: baris yang dihapus tinggal sebagian: {ada}'
        assert ada or not buang or n[0] == 0, f'{b}: baris yang hendak dihapus tidak ditemukan: {buang}'
        for i, s in buang:
            if i in byid: assert byid[i]['satuan'] == s, i
        rows = [r for r in rows if r['id'] not in ada]; n[3] = len(ada)
        ids = [r['id'] for r in rows]; assert len(set(ids)) == len(ids)
        tulis(f, kol, rows)
        print(f'{b}: sel diganti {n[0]}, sudah baru {n[1]}, baris baru {n[2]}, baris dihapus {n[3]}')


def akun():
    f = os.path.join(BP, AKUN_F); kol, rows = baca(f); kunci = [r['kunci'] for r in rows]
    if 'K8_UTANG_GAJI' in kunci:
        i = kunci.index('K8_UTANG_GAJI'); assert rows[i] == AKUN_HAPUS, rows[i]; del rows[i]
    else: assert AKUN_BARU in rows, 'akun lama tidak ditemukan dan akun baru belum ada'
    if AKUN_BARU not in rows:
        assert 'KAPITALISASI_BIAYA' not in kunci; rows.append(dict(AKUN_BARU))
    tulis(f, kol, rows)


def peta():
    for b, lama in PETA_GANTI:
        f = os.path.join(PETA, b); kol, rows = baca(f); n = m = 0
        for r in rows:
            tok = [x.strip() for x in r['baris_bp'].split(';')]
            if lama in tok:
                assert PETA_BARU not in tok, (b, tok)
                r['baris_bp'] = r['baris_bp'].replace(lama, PETA_BARU); n += 1
            elif PETA_BARU in tok: m += 1
        assert n + m == 1, f'{b}: rujukan {lama} ditemukan {n}, rujukan baru {m}; seharusnya satu'
        tulis(f, kol, rows); print(f'{b}: rujukan dialihkan {n}, sudah baru {m}')


def periksa_sisa():
    """Tidak boleh ada rujukan tersisa ke baris atau akun yang dihapus, di registry mana pun atau di peta."""
    buang = {i for _, i, _ in HAPUS}
    pola = re.compile(r'(?<![A-Z0-9_.])(' + '|'.join(re.escape(i) for i in sorted(buang)) + r')(?![A-Z0-9_])')
    for d in (BP, PETA):
        for b in sorted(os.listdir(d)):
            if b.endswith('.csv'):
                t = open(os.path.join(d, b), encoding='utf-8').read()
                assert not pola.search(t) and 'TB:' + AKUN_HAPUS['nama'] not in t, f'{b}: masih merujuk {pola.search(t)}'


registry()
akun()
peta()
periksa_sisa()
