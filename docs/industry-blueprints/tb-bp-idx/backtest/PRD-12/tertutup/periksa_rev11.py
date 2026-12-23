"""Pemeriksaan revisi 11 (jenis tb) milik penulis kebijakan. TERTUTUP bagi penyusun kunci: membaca keluaran mesin.
(a) sel lama sama sebelum dan sesudah revisi; (b) akun TB yang baru dihitung dari kalimat kebijakan; (c) hubungan kontrol TB;
(d) isi tiap akun laba rugi menurut tabel bagian O; (e) mutasi terpasang tepat satu kali; (f) KEBIJAKAN di luar bagian revisi tidak berubah.
Pakai: python3 -I periksa_rev11.py"""
import csv, difflib, os, re, sys
T = os.path.dirname(os.path.abspath(__file__)) + '/'; D = os.path.dirname(T[:-1]) + '/'; KODE = os.path.basename(D[:-1])
LAMA = f'/tmp/dasar11/{KODE}/'; BARU = f'/tmp/s7/f/{KODE}/'
PER = ['2027-01', '2027-02', '2027-03']; BATAS = 1e-6; gagal = 0
def baca(f): return list(csv.DictReader(open(f, encoding='utf-8')))
def lapor(ok, teks):
    global gagal
    gagal += (not ok); print('COCOK' if ok else 'GAGAL', teks)
def angka(x):
    try: return float(x)
    except ValueError: return None
# (a)
def banding(nama, kunci):
    a = {tuple(r[c] for c in kunci): r['nilai'] for r in baca(LAMA + nama)}; b = {tuple(r[c] for c in kunci): r['nilai'] for r in baca(BARU + nama)}
    beda = []
    for i, v in a.items():
        if i not in b: beda.append((i, 'hilang')); continue
        x, y = angka(v), angka(b[i])
        if (x is None or y is None) and v != b[i] or x is not None and y is not None and abs(x - y) > BATAS: beda.append((i, v, b[i]))
    baru = sorted({i[0] for i in b if i not in a})
    lapor(not beda, f'{nama}: {len(a) - len(beda)} dari {len(a)} sel lama sama; id baru: {baru}'); print(*beda[:20], sep='\n') if beda else None
    return a, b
banding('hasil.csv', ['id', 'indeks', 'periode'])
_, tbx = banding('tb_akhir.csv', ['akun', 'periode'])
tb = {i: float(v) for i, v in tbx.items()}
h = {}
for r in baca(BARU + 'hasil.csv'):
    x = angka(r['nilai'])
    if x is not None and r['periode'] in PER: h.setdefault((r['id'], r['periode']), {})[r['indeks']] = x
def jum(i, t, idx=None):
    q = h.get((i, t), {})
    return sum(v for k, v in q.items() if idx is None or k == idx)
def kum(f, t): return sum(f(u) for u in PER[:PER.index(t) + 1])
E = 'L2.E3.'
def cocok(nama, f, batas=0.01):
    b = [(t, f(t)) for t in PER if abs(f(t)) > batas]
    lapor(not b, f'{nama}: {3 - len(b)} dari 3 bulan {b or ""}')
# (b) dari komponen menurut kalimat kebijakan
kon = lambda t: jum(E + 'UPAH_PRODUK', t) + jum(E + 'ENERGI', t) + jum(E + 'OVH_PRODUK', t)
cocok('BIAYA_DISERAP = minus (upah langsung + energi + overhead per produk)', lambda t: tb['BIAYA_DISERAP', t] + kum(kon, t))
arah2 = lambda t: jum('L1.9.BIAYA_SDM', t, 'k=LANGSUNG') * jum(E + 'PORSI_BERSAMA', t) + jum(E + 'ENERGI', t) + jum(E + 'POOL_NILAI', t) + jum(E + 'POOL_GERAK_TOTAL', t) - jum(E + 'IDLE', t)
cocok('BIAYA_DISERAP arah kedua (SDM LANGSUNG + energi + pool - menganggur)', lambda t: tb['BIAYA_DISERAP', t] + kum(arah2, t))
for a in ('K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'): cocok(a + ' nol', lambda t: tb[a, t])
# (c)
jenis = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
LR = ('beban', 'pendapatan')
lapor(not [a for a, _ in tb if a not in jenis], 'semua akun TB ada di AKUN-TB.csv')
cocok('jumlah akun neraca nol', lambda t: sum(v for (a, u), v in tb.items() if u == t and jenis[a] not in LR))
laba = lambda t: jum('L1.15.LABA_BERSIH', t)
sisa = lambda t: sum(v for (a, u), v in tb.items() if u == t and jenis[a] in LR) + kum(laba, t)
cocok('jumlah akun laba rugi + laba bersih kumulatif = saldo IDLE', lambda t: sisa(t) - tb['IDLE', t])
print('      sisa (juta):', [round(sisa(t) / 1e6, 3) for t in PER], '| BIAYA_DISERAP (juta):', [round(tb['BIAYA_DISERAP', t] / 1e6, 3) for t in PER])
awal = {}
for r in baca(D + 'masukan/saldo_awal.csv'): awal[r['id']] = awal.get(r['id'], 0) + float(r['nilai'] or 0)
S = [E + 'SALDO_WIP', E + 'SALDO_JADI', E + 'SALDO_IKUTAN']
cocok('HPP + AFKIR + HPP_IKUTAN = bahan + konversi - kenaikan persediaan', lambda t: tb['HPP', t] + tb['AFKIR', t] + tb['HPP_IKUTAN', t] - kum(lambda u: jum(E + 'BIAYA_BAHAN', u), t) + tb['BIAYA_DISERAP', t] + sum(jum(s, t) - awal.get(s, 0) for s in S), 0.5)
# (d) isi akun menurut tabel bagian O
P = lambda *i: (lambda t: sum(jum(x, t) for x in i))
M = lambda *i: (lambda t: -sum(jum(x, t) for x in i))
ISI = {'PENJUALAN': M(E + 'PDPT_KOTOR'), 'POTONGAN': P(E + 'DISKON'), 'KLAIM': P(E + 'KLAIM'), 'RETUR': P(E + 'RETUR'), 'PDPT_SAMPINGAN': M(E + 'PDPT_IKUTAN'),
 'HPP': P(E + 'HPP'), 'AFKIR': P(E + 'AFKIR'), 'HPP_IKUTAN': P(E + 'HPP_IKUTAN'), 'IDLE': P(E + 'IDLE'), 'ENERGI': P(E + 'ENERGI'),
 'OVH_LISTRIK': P(E + 'POOL_LISTRIK_POKOK', E + 'POOL_LISTRIK_GERAK'), 'OVH_AIR': P(E + 'POOL_AIR_POKOK', E + 'POOL_AIR_GERAK'), 'OVH_PEML_MESIN': P(E + 'POOL_PEML_MESIN_POKOK', E + 'POOL_PEML_MESIN_GERAK'),
 'OVH_PEML_BANG': P(E + 'POOL_PEML_BANG'), 'OVH_RT_PABRIK': P(E + 'POOL_RT_PABRIK'), 'OVH_MUTU': P(E + 'POOL_MUTU'), 'OVH_ASURANSI_PABRIK': P(E + 'POOL_ASURANSI_PABRIK'),
 'GAJI_POKOK': P('L1.9.GAJI_BULANAN'), 'UPAH_HARIAN': P(E + 'UPAH_VARIABEL', E + 'BIAYA_SHIFT'), 'THR': P('L1.9.THR'), 'BONUS': P('L1.9.BONUS'),
 'BPJS_KES': P('L1.9.KES'), 'BPJS_JHT': P('L1.9.JHT'), 'BPJS_JKK': P('L1.9.JKK'), 'BPJS_JKM': P('L1.9.JKM'), 'BPJS_JP': P('L1.9.JP'), 'IMBALAN': P('L1.9.IMBALAN_KERJA'),
 'PENY': P('L1.11.PENY'), 'PENY_ROU': P('L1.12.PENY_ROU'), 'KIRIM': P('L1.8.KIRIM'), 'KOMISI': P('L1.8.KOMISI'), 'PROMOSI': P('L1.8.PROMOSI'), 'LISTING': P('L1.8.LISTING'),
 'CKPN_BEBAN': P('L1.14.CKPN_BEBAN'), 'JUAL_KHUSUS': P(E + 'BEBAN_JUAL_IKUTAN'), 'AMORT_PREPAID': P('L1.12.PREPAID_AMORT'), 'LABA_JUAL_ASET': M('L1.11.LABA_JUAL'), 'LAIN_LAIN': M('L1.15.LAIN_LAIN'),
 'BUNGA_BANK': P('L1.12.BUNGA'), 'BUNGA_SEWA': P('L1.12.BUNGA_SEWA'), 'PDPT_BUNGA': M('L1.15.PDPT_BUNGA'), 'PAJAK_KINI': P('L1.13.PPH'), 'BIAYA_DISERAP': lambda t: -kon(t),
 **{'GA_' + x: P('L1.10.' + x) for x in 'SEWA_KANTOR UTIL_KANTOR KOMUNIKASI ATK PERJALANAN PROFESIONAL IZIN ASURANSI TI PEML_KANTOR REPRESENTASI SUMBANGAN BANK LAIN_UMUM'.split()}}
if KODE == 'PRD-16': ISI['K3_PDPT_PROGRES'] = M(E + 'PDPT_PROGRES')
n = 0; salah = []
for (a, t), v in tb.items():
    if jenis[a] in LR:
        n += 1; w = kum(ISI[a], t) if a in ISI else 0.0
        if abs(v - w) > 0.01: salah.append((a, t, v, w))
lapor(not salah, f'isi akun laba rugi menurut bagian O (akun lain nol): {n - len(salah)} dari {n} sel'); print(*salah, sep='\n') if salah else None
# (e)
reg = {}
for f in sorted(os.listdir(D + 'paket')):
    if f.startswith('registry') and f.endswith('.csv'):
        for r in baca(D + 'paket/' + f): reg[r['id']] = r['rumus']
mut = baca(T + 'MUTASI.csv'); buruk = [m['nama'] for m in mut if reg.get(m['id'], '').count(m['lama']) != 1]
lapor(not buruk, f'mutasi: {len(mut) - len(buruk)} dari {len(mut)} potongan ada tepat satu kali {buruk or ""}')
rinci = baca(D + 'POS-RINCI.csv'); mati = [r['id'] for r in rinci if (r['id'], PER[0]) not in h]
lapor(not mati, f'pos rinci hidup: {len(rinci) - len(mati)} dari {len(rinci)} {mati or ""}')
# (f)
x = open(T + 'KEBIJAKAN-sebelum-revisi11.md', encoding='utf-8').read().splitlines(); y = open(D + 'KEBIJAKAN.md', encoding='utf-8').read().splitlines()
hapus = [b for b in difflib.ndiff(x, y) if b.startswith('- ')]
izin = r'- (\*\*K-17|\*\*K-34|Input|Saldo awal \(nol\)|Saldo akun laba rugi|\| IDLE|- IDLE)'
lain = [b[:90] for b in hapus if not re.match(izin, b)]
lapor(not lain, f'baris lama KEBIJAKAN yang diubah: {len(hapus)}, semuanya di K-17, K-34, dan isi akun TB {lain or ""}')
print('SELESAI:', 'semua cocok' if not gagal else f'{gagal} butir GAGAL'); sys.exit(bool(gagal))
