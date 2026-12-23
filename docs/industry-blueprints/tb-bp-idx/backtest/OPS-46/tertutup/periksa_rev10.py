"""Revisi 10 (kalimat saja): membuktikan bahwa keluaran mesin sebelum revisi (/tmp/dasar10/<KODE>) dan sesudahnya (/tmp/s7/f/<KODE>)
sama persis di semua sel lama, dan bahwa sel baru yang tidak nol hanya baris memo yang disebut di MEMO. Mesin tidak dijalankan."""
import csv, glob, os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; KODE = os.path.basename(D[:-1])
# baris baru yang boleh tidak nol, dengan nilai yang diharapkan (dari kebijakan + masukan): (id, indeks, periode) -> nilai
MEMO = {}
isi = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8'))}
if KODE == 'OPS-44':  # K-111: ketiga kontrak berlaku sejak Januari; K-28: harga perolehan unit pembelian = unit masuk x harga per unit
    for r in ('kontrak pengupasan dan penambangan', 'kontrak hauling', 'kontrak sewa alat'):
        for t in ('2027-01', '2027-02', '2027-03'): MEMO[('L2.E7.KONTRAK_BERLAKU', 'r=' + r, t)] = 1
    def ambil(i, ix, t): return float(isi.get((i, ix, t), isi.get((i, ix, '*'), 0)) or 0)
    bruto = ambil('L3.OPS44.UNIT_MASUK', 'v=dump truck', '2027-02') * ambil('L2.E6.HARGA_UNIT', 'v=dump truck', '2027-02')
    MEMO.update({('L2.E6.CAPEX_SUSUT', 'v=dump truck', '2027-02'): bruto, ('L2.E6.BRUTO_BARU', 'v=dump truck', '2027-02'): bruto, ('L2.E6.BRUTO_BARU', 'v=dump truck', '2027-03'): bruto})
if KODE == 'OPS-46':  # K-11: gedung dan sipil jalan bersaldo pembuka, MEP ditandatangani Januari, design and build Februari
    for r, m in (('gedung dan perumahan', 1), ('sipil jalan dan jembatan', 1), ('MEP dan interior', 1), ('design and build', 2)):
        for b in range(m, 4): MEMO[('L2.E7.KONTRAK_BERLAKU', 'r=' + r, f'2027-0{b}')] = 1
def baca(p):
    o = {}
    for r in csv.DictReader(open(p + 'hasil.csv', encoding='utf-8')): o[(r['id'], r['indeks'], r['periode'])] = r['nilai']
    for r in csv.DictReader(open(p + 'tb_akhir.csv', encoding='utf-8')): o[('TB', r['akun'], r['periode'])] = r['nilai']
    return o
A, B = baca(f'/tmp/dasar10/{KODE}/'), baca(f'/tmp/s7/f/{KODE}/')
satuan = {r['id']: r['satuan'] for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
hilang = [k for k in A if k not in B]; beda = [k for k in A if k in B and A[k] != B[k]]
baru = {k: x for k, x in B.items() if k not in A}
def angka(x): return float(x) if x not in ('', None) else 0.0
tak_nol = {k: angka(x) for k, x in baru.items() if angka(x) != 0}
pos = {r['id'] for f in ('POS-LAPORAN.csv', 'POS-RINCI.csv') for r in csv.DictReader(open(D + f, encoding='utf-8'))}
print(f'{KODE}: sel lama {len(A)}, hilang {len(hilang)}, beda {len(beda)}')
print(f'sel baru {len(baru)}, dari baris:', sorted({k[0] if k[0] != "TB" else "TB:" + k[1] for k in baru}))
for k, x in sorted(tak_nol.items()): print('  tidak nol:', k, x, satuan.get(k[0]), 'sesuai harapan' if MEMO.get(k) == x else 'TIDAK DIHARAPKAN')
rp0 = sum(1 for k, x in baru.items() if (k[0] == 'TB' or satuan[k[0]] == 'Rp') and angka(x) == 0)
print(f'sel baru bersatuan rupiah: {sum(1 for k in baru if k[0] == "TB" or satuan[k[0]] == "Rp")}, nol {rp0}; yang tidak nol hanya memo di atas')
lulus = not hilang and not beda and tak_nol == MEMO and not {k[0] for k in tak_nol} & pos and all(angka(B[('TB', 'KAPITALISASI_BIAYA', t)]) == 0 for t in ('2027-01', '2027-02', '2027-03'))
print('LULUS' if lulus else 'GAGAL'); sys.exit(not lulus)
