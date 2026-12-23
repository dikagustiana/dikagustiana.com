"""Revisi registry 10, tahap 2 (BP-SKEMA §19). Rincian dan dampak: kerja/REVISI-10b.md. Rencana: kerja/RENCANA-REVISI-10a.md dan -10b.md.

Idempoten; tanpa angka bisnis. Tiap sel yang diubah ditegaskan sama dengan isi lama (lalu diganti) atau sudah sama dengan isi baru
(dilewati); selain itu berhenti. Baris yang bukan sasaran tidak disentuh. Tidak ada baris yang dihapus dan tidak ada akun baru.
Pakai: python3 -I tambal_revisi10b.py <folder bp> <folder peta>. Dijalankan sesudah tambal_revisi10.py (butuh akun KAPITALISASI_BIAYA),
sebelum gabung_spec.py.

R-a01  PRD-13: harga beli mengisi engine per kg basah; harga setara kering tinggal memo; cek baru memakai kadar air terima dan standar.
R-a03  OPS-27, 28, 29, 30, 35, 36: jam awak per unit dibagi unit yang ditangani aktivitas muat dan kirim (berbobot).
R-a04  OPS-36: backend special bid hanya atas unit kanal proyek special bid.
R-a06  OPS-39, OPS-42: skenario volume tidak berlaku dua kali di kuantitas antar-engine. Laten.
R-a09  E7 saja: kapitalisasi pengembangan mendapat akun pengurang beban (pola R-b09 E8).
R-a16  E6: unit kelolaan yang dilepas berhenti disusutkan.
R-a17  E6: uang jalan (sudah dibayar lewat kasbon) keluar dari overhead tunai, jadi dari akrual, utang lain, dan dasar PPN masukan.
R-a20  E7: nilai kontrak awal terkunci sejak kontrak berlaku.
R-b14  OPS-62: kurung hari piutang.
"""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
PETA = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/kerja/peta'
E6, E7, P13 = 'registry-L2-E6.csv', 'registry-L2-E7.csv', 'registry-L3-PRD-13.csv'
AKUN_KAPITAL = 'Pengurang beban – biaya dikapitalisasi ke aset'


def baca(f):
    with open(f, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


_TL, _ST = ('(L1.9.BIAYA_SDM[k=%s] * L2.E7.PORSI_BERSAMA)' % k for k in ('TIDAK_LANGSUNG', 'STAF_PABRIK'))
_BUKA, _SAL = 'BULAN_PERTAMA(L1.1.PERIODE)', 'AWAL(L2.E6.ASET_UNIT_SALDO[v])'
_ASAL = f'JIKA({_BUKA}, {_SAL}, AWAL(L2.E6.UNIT_BUKA_ASAL[v]))'
_AWAL = f'JIKA({_BUKA}, {_SAL}, AWAL(L2.E6.UNIT_BUKA_AKHIR[v]))'
_SISA = ' * (L1.0.SATU - L2.E6.PORSI_LEPAS[v])'
_BATAS = f'{_SAL} + L2.E6.CAPEX_UNIT[v] - L2.E6.BUKU_LEPAS[v] - L2.E6.PENY_UNIT_BUKA[v]'
_OVH = 'L2.E6.POOL_TUNAI + JUMLAH_v(L2.E6.BEBAN_SERVIS[v] + {uj}L2.E6.SEWA_VENDOR[v] + L2.E6.BEBAN_RUTE[v] + L2.E6.DARURAT[v] + L2.E6.BEBAN_TANGANI[v])'
_RAB = 'L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r])'
_LGS = 'L2.E7.NILAI_KONTRAK_LANGSUNG[r]'
_SKV = 'L1.0.SATU + L1.17.SKEN_VOL'


def _isi_bersih(p):  # volume terkirim dibagi sisa sesudah susut angkut (bagian rumus trip OPS-42, tidak berubah)
    s = f'L1.0.SATU - L3.OPS42.SUSUT_ANGKUT_PCT[p={p}]'
    return f'JIKA({s}, L2.E1.VOL_JUAL_BP[p={p},c] / ({s}), L1.0.NOL)'


def _trip(v, isi): return f'JIKA(L2.E6.MUATAN_EFEKTIF[v={v},c], {isi} / L2.E6.MUATAN_EFEKTIF[v={v},c], L1.0.NOL)'


_TB = _trip('truk tangki BBM', _isi_bersih('BBM industri'))
_TG = _trip('truk dan skid gas', f"({_isi_bersih('LPG tabung')} + {_isi_bersih('gas curah')})")


def _tanpa_sken(rm): return f'JIKA({_SKV}, ({rm}) / ({_SKV}), L1.0.NOL)'


_CTRIP = 'Volume terkirim engine persediaan sudah memuat skenario volume, jadi dibagi faktornya; engine armada mengalikannya lagi'
_JF, _JM, _JP = 'L3.OPS62.F_JASA', 'L3.OPS62.F_MATERIAL', 'L3.OPS62.F_PIUTANG'
_UA = 'JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])'
_UK = 'JUMLAH_c(L2.E1.UNIT_KANAL[c])'
_CAWAK = 'Upah awak dibayar lewat jam orang aktivitas muat dan kirim dengan tarif L1.9, bukan lewat beban tol'


def _jam(k, d): return f'JIKA({d}, JUMLAH_c(L2.E1.TRIP[c] * L3.{k}.JAM_TRIP[c]) / {d}, L1.0.NOL)'


# (berkas, id, {kolom: (lama, baru)})
GANTI = [
 # R-a01
 (P13, 'L3.PRD13.HARGA_BELI_KERING', {
   'masuk_ke': ('L2.E1.HARGA_LOKAL[p]', ''),
   'catatan': ('', 'Hanya tampilan; engine memakai harga per kg basah karena susut kadar air sudah mengurangi kg lewat rendemen proses')}),
 # R-a04
 ('registry-L3-OPS-36.csv', 'L3.OPS36.BACKEND_BID_UNIT', {
   'label_id': ('Backend special bid per unit terjual', 'Backend special bid per unit terjual di kanal special bid'),
   'label_en': ('Special-bid backend per unit sold', 'Special-bid backend per unit sold in the special-bid channel')}),
 ('registry-L3-OPS-36.csv', 'L3.OPS36.INSENTIF_TOTAL', {
   'rumus': ('L3.OPS36.MDF_UNIT[p] + L3.OPS36.BACKEND_BID_UNIT[p]',
             'L3.OPS36.MDF_UNIT[p] + JIKA(L2.E1.VOL_JUAL_P[p], L3.OPS36.BACKEND_BID_UNIT[p] * L2.E1.VOL_JUAL_BP[p,c=proyek special bid] / L2.E1.VOL_JUAL_P[p], L1.0.NOL)'),
   'catatan': ('', 'Rata-rata per unit terjual di semua kanal; backend bid hanya dihitung atas unit kanal proyek special bid')}),
 # R-a06
 ('registry-L3-OPS-39.csv', 'L3.OPS39.M3_KONSOL', {
   'rumus': ('L2.E6.VOL_BP[v=laut LCL konsolidasi,c] * L3.OPS39.VOLUME_M3[v=laut LCL konsolidasi,c]',
             'L2.E6.VOL_LAYANAN[v=laut LCL konsolidasi,c] * L3.OPS39.VOLUME_M3[v=laut LCL konsolidasi,c]')}),
 ('registry-L3-OPS-42.csv', 'L3.OPS42.TRIP_BBM', {
   'rumus': (_TB, _tanpa_sken(_TB)),
   'catatan': ('Liter isi = liter diterima dibagi sisa setelah susut angkut', f'Liter isi = liter diterima dibagi sisa setelah susut angkut. {_CTRIP}')}),
 ('registry-L3-OPS-42.csv', 'L3.OPS42.TRIP_GAS', {'rumus': (_TG, _tanpa_sken(_TG)), 'catatan': ('', _CTRIP)}),
 # R-a09 (E7)
 (E7, 'L2.E7.POOL_SDM_TL', {'rumus': (f'({_TL}) * (L1.0.SATU - L2.E7.PORSI_KAPITAL)', f'{_TL} - L2.E7.KAPITAL_SDM_TL')}),
 (E7, 'L2.E7.POOL_STAF', {'rumus': (f'({_ST}) * (L1.0.SATU - L2.E7.PORSI_KAPITAL)', f'{_ST} - L2.E7.KAPITAL_STAF')}),
 (E7, 'L2.E7.KAPITAL_PENGEMBANGAN', {'rumus': (f'({_TL} + {_ST}) * L2.E7.PORSI_KAPITAL', 'L2.E7.KAPITAL_SDM_TL + L2.E7.KAPITAL_STAF')}),
 # R-a16
 (E6, 'L2.E6.UNIT_BUKA_ASAL', {'rumus': (_ASAL, _ASAL + _SISA), 'catatan': ('', 'Berkurang menurut porsi unit yang dilepas')}),
 (E6, 'L2.E6.UNIT_BUKA_AWAL', {'rumus': (_AWAL, _AWAL + _SISA), 'catatan': ('', 'Sesudah bagian unit yang dilepas bulan ini')}),
 (E6, 'L2.E6.PENY_UNIT_BARU', {
   'rumus': (f'MIN(GARIS_LURUS(L2.E6.CAPEX_UNIT[v], L2.E6.UMUR_UNIT[v], L1.1.PERIODE), {_BATAS})',
             f'MAKS(L1.0.NOL, MIN(GARIS_LURUS(L2.E6.CAPEX_SUSUT[v], L2.E6.UMUR_UNIT[v], L1.1.PERIODE), {_BATAS}))'),
   'catatan': ('Dibatasi supaya saldo tidak negatif setelah pelepasan',
               'Unit yang dilepas tidak disusutkan sejak bulan lepas. Dibatasi nilai buku supaya saldo tidak negatif, dan tidak boleh negatif')}),
 # R-a17
 (E6, 'L2.E6.IF_OVH_TUNAI', {
   'rumus': (_OVH.format(uj='L2.E6.BEBAN_UJ[v] + '), _OVH.format(uj='')),
   'catatan': ('', 'Dasar akrual, utang lain, dan PPN masukan; uang jalan tidak termasuk karena dibayar tunai lewat kasbon')}),
 # R-a20
 (E7, 'L2.E7.NILAI_KONTRAK_AWAL', {
   'rumus': (f'JIKA(KOSONG({_LGS}), {_RAB}, {_LGS})',
             f'JIKA(KOSONG({_LGS}), JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), {_RAB}), {_LGS})'),
   'catatan': ('', 'Dari anggaran: terkunci sejak bulan kontrak berlaku; perubahan anggaran sesudahnya tidak mengubah harga kontrak. Nilai langsung selalu dibaca apa adanya')}),
 # R-b14
 ('registry-L3-OPS-62.csv', 'L3.OPS62.HARI_PIUTANG', {
   'rumus': (f'JIKA(SAMA({_JF} + {_JM}, L1.0.NOL), L1.0.NOL, JIKA({_JF}, ({_JP} * L1.1.HARI_KAL) / {_JF}, L1.0.NOL) + {_JM})',
             f'JIKA({_JF} + {_JM}, ({_JP} * L1.1.HARI_KAL) / ({_JF} + {_JM}), L1.0.NOL)')}),
]
# R-a03
for _k in ('27', '28', '29', '30', '35', '36'):
    GANTI.append((f'registry-L3-OPS-{_k}.csv', f'L3.OPS{_k}.JAM_AWAK_UNIT', {
        'rumus': (_jam(f'OPS{_k}', _UK), _jam(f'OPS{_k}', _UA)),
        'label_id': ('Jam awak per unit dikirim', 'Jam awak per unit ditangani muat dan kirim'),
        'label_en': ('Crew hours per unit delivered', 'Crew hours per unit handled in loading and delivery'),
        'catatan': (_CAWAK, f'Per unit yang ditangani aktivitas muat dan kirim (berbobot), sehingga jam orang aktivitas itu sama dengan trip dikali jam per trip. {_CAWAK}')}))


def brs(i, bagian, lid, len_, satuan, arus, rumus, dim, fsli='', akun='', catatan='', **lain):
    return dict(dict(id=i, lapis=i[1], bagian=bagian, label_id=lid, label_en=len_, satuan=satuan, tipe='RUMUS', arus_saldo=arus, rumus=rumus,
                     dimensi=dim, fsli=fsli, akun_penampung=akun, catatan=catatan), **lain)


_AK, _FS = 'TB:' + AKUN_KAPITAL, 'Beban SDM – pengurang, dikapitalisasi ke aset pengembangan'
_CT = 'Pengurang beban gaji yang akunnya tercatat penuh di lapis umum; keluar dari pool dan masuk aset pengembangan'
_P = 'L3.PRD13.'
# (berkas, sesudah id, baris baru)
BARU = [
 (P13, _P + 'HARGA_BELI_KERING', [
   brs(_P + 'HARGA_BELI_BASAH', '5', 'Harga beli per kg basah = harga kontrak dan harga harian menurut porsinya', 'Purchase price per wet kg', 'Rp/kg', 'TARIF',
       f'{_P}PORSI_KONTRAK[p] * {_P}HARGA_KONTRAK_KG[p] + (L1.0.SATU - {_P}PORSI_KONTRAK[p]) * {_P}HARGA_HARIAN_KG[p]', 'p',
       catatan='Pasangan unit dibeli engine, yang dihitung dalam kg basah; susut kadar air sudah ada di rendemen proses', masuk_ke='L2.E1.HARGA_LOKAL[p]', langkah='PR-E2.3')]),
 (P13, _P + 'RENDEMEN_PROSES', [
   dict(brs(_P + 'CEK_KADAR_AIR_JUAL', '16', 'Cek susut pengeringan cukup untuk mencapai kadar air standar jual', 'Drying loss sufficient to reach sale moisture check', '%', 'MEMO',
            f'MIN(L1.0.NOL, {_P}SUSUT_KERING[p] - (L1.0.SATU - {_P}FAKTOR_KERING[p]))', 'p', langkah='PR-E3.1',
            catatan='Negatif berarti barang dijual lebih basah daripada standar: susut pengeringan kurang dari yang diperlukan menurut kadar air terima'), tipe='CEK')]),
 (E7, 'L2.E7.MASA_AMORT_PENGEMBANGAN', [
   brs('L2.E7.KAPITAL_SDM_TL', '11', 'Upah tidak langsung lapangan yang dikapitalisasi sebagai pengembangan', 'Indirect site labour capitalised as development', 'Rp', 'ARUS',
       f'{_TL[1:-1]} * L2.E7.PORSI_KAPITAL', '-', _FS, _AK, _CT),
   brs('L2.E7.KAPITAL_STAF', '11', 'Gaji staf proyek yang dikapitalisasi sebagai pengembangan', 'Project staff cost capitalised as development', 'Rp', 'ARUS',
       f'{_ST[1:-1]} * L2.E7.PORSI_KAPITAL', '-', _FS, _AK, _CT)]),
 (E7, 'L2.E7.NILAI_KONTRAK_LANGSUNG', [
   brs('L2.E7.KONTRAK_BERLAKU', '3', 'Penanda kontrak sudah berlaku', 'Contract in force flag', 'x', 'MEMO',
       'JIKA(SAMA(L1.1.PERIODE, L2.E7.BULAN_KONTRAK[r]), L1.0.SATU, '
       f'JIKA({_BUKA}, JIKA(AWAL(L2.E7.BUKU_PESANAN[r]), L1.0.SATU, L1.0.NOL), AWAL(L2.E7.KONTRAK_BERLAKU[r])))', 'r',
       catatan='Berlaku sejak bulan kontrak ditandatangani, atau sejak awal horizon bila saldo pembuka buku pesanan ada')]),
 (E6, 'L2.E6.UNIT_SISA_UMUR', [
   brs('L2.E6.PORSI_LEPAS', '11', 'Porsi unit kelolaan yang dilepas bulan ini', 'Share of managed units disposed this month', '%', 'TARIF',
       'JIKA(AWAL(L2.E6.UNIT_KELOLA[v]), L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_KELOLA[v]), L1.0.NOL)', 'v',
       catatan='Terhadap unit kelolaan awal bulan, sama dengan dasar nilai buku unit dilepas'),
   brs('L2.E6.BRUTO_LEPAS', '11', 'Harga perolehan unit pembelian model yang dilepas', 'Gross cost of modelled units disposed', 'Rp', 'MEMO',
       'L2.E6.PORSI_LEPAS[v] * AWAL(L2.E6.BRUTO_BARU[v])', 'v', 'Analisis', catatan='Menghentikan penyusutan bagian unit yang dilepas'),
   brs('L2.E6.BRUTO_BARU', '11', 'Harga perolehan unit pembelian model yang masih dimiliki', 'Gross cost of modelled units still held', 'Rp', 'MEMO',
       'AWAL(L2.E6.BRUTO_BARU[v]) + L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]', 'v', 'Analisis',
       catatan='Tanpa saldo pembuka; unit pembuka disusutkan lewat saldo pembuka unit kelolaan'),
   brs('L2.E6.CAPEX_SUSUT', '11', 'Dasar penyusutan unit pembelian model bulan ini', 'Depreciable additions net of disposals', 'Rp', 'MEMO',
       'L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]', 'v', 'Analisis', catatan='Pembelian dikurangi harga perolehan unit yang dilepas')]),
]
# rujukan peta: baris harga yang kini mengisi engine ditambahkan di langkah yang sama
PETA_TAMBAH = [('PETA-PRD-13.csv', 'PR-E2.3', 'L3.PRD13.HARGA_BELI_KERING', 'L3.PRD13.HARGA_BELI_BASAH')]


def registry():
    for b in sorted({x[0] for x in GANTI} | {x[0] for x in BARU}):
        f = os.path.join(BP, b); kol, rows = baca(f); byid = {r['id']: r for r in rows}; n = [0, 0, 0]
        assert len(byid) == len(rows), f'{b}: id ganda'
        baru_b = [r['id'] for b2, _, baru in BARU if b2 == b for r in baru]; sudah = [i for i in baru_b if i in byid]
        assert len(sudah) in (0, len(baru_b)), f'{b}: baris baru hanya ada sebagian: {sudah}'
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
        assert n[0] == 0 or n[1] == 0, f'{b}: sebagian sel lama, sebagian baru'
        for b2, sesudah, baru in BARU:
            if b2 != b: continue
            assert sesudah in byid, f'{sesudah} tidak ada di {b}'
            k = [r['id'] for r in rows].index(sesudah) + 1
            for x in baru:
                parse(x['rumus']); lengkap = {c: x.get(c, '') for c in kol}
                if x['id'] in byid:
                    beda = [c for c in kol if c not in ('pemilik', 'jenis_link') and byid[x['id']][c] != lengkap[c]]
                    assert not beda, f'{x["id"]}: sudah ada tetapi berbeda dari rancangan di kolom {beda}'
                    continue
                rows.insert(k, lengkap); k += 1; n[2] += 1
        ids = [r['id'] for r in rows]; assert len(set(ids)) == len(ids)
        tulis(f, kol, rows)
        print(f'{b}: sel diganti {n[0]}, sudah baru {n[1]}, baris baru {n[2]}')


def akun():
    ada = [r for f in sorted(os.listdir(BP)) if f.startswith('akun-') and f.endswith('.csv') for r in baca(os.path.join(BP, f))[1] if r['kunci'] == 'KAPITALISASI_BIAYA']
    assert len(ada) == 1 and ada[0]['nama'] == AKUN_KAPITAL and ada[0]['jenis'] == 'beban', f'akun KAPITALISASI_BIAYA tahap pertama tidak ditemukan: {ada}'


def peta():
    for b, langkah, lama, tambah in PETA_TAMBAH:
        f = os.path.join(PETA, b); kol, rows = baca(f); n = m = 0
        for r in rows:
            tok = [x.strip() for x in r['baris_bp'].split(';')]
            if lama in tok and langkah in r.values():
                if tambah in tok: m += 1
                else: r['baris_bp'] = r['baris_bp'].replace(lama, f'{lama}; {tambah}'); n += 1
        assert n + m == 1, f'{b}: rujukan {lama} di {langkah} ditemukan {n + m}, seharusnya satu'
        tulis(f, kol, rows); print(f'{b}: rujukan ditambah {n}, sudah ada {m}')


akun()
registry()
peta()
