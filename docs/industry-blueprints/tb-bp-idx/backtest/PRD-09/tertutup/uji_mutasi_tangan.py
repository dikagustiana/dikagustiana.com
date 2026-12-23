"""Bukti tanpa mesin bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: hitung_tangan.py (yang cocok 465/465
dengan keluaran mesin lama) dijalankan ulang dengan emulasi mutasi (env MUT), lalu dibanding dengan hitungan asli. Dilaporkan jumlah
pos laporan (POS-LAPORAN), akun TB, dan sel pos rinci (POS-RINCI) yang berubah > 1 rupiah (rinci: > 0,5 atau 1e-6 relatif).
Juga diperiksa bahwa teks 'lama' muncul tepat sekali di rumus registry."""
import csv, json, os, subprocess, sys
D = '/home/claude/backtest/PRD-09/'
EMU = {  # nama mutasi -> kode emulasi
 'upah harian dan borongan kebun tanpa indeks upah': 'e4_upah_tanpa_idx',
 'tarif borongan kebun tanpa premi janjang': 'tarif_tanpa_premi',
 'jam orang tersedia hamparan memakai hari kalender': 'jam_tersedia_hari_kal',
 'umur blok di bulan tanam tidak diulang dari umur tanam': 'umur_tanam_lama',
 'sisa hari produksi tanpa hari kalender bulan itu': 'sisa_tanpa_hari',
 'biaya per pokok dibagi pokok akhir': 'biaya_per_pokok_akhir',
 'bagian sanitasi mengikuti kegiatan tanpa indeks inflasi': 'sanitasi_gerak_tanpa_idx',
 'bagian sanitasi mengikuti kegiatan ikut nilai pool': 'gerak_sanitasi_ikut_nilai',
 'target stok TBS memakai produksi bulan berikut': 'target_tbs_berikut',
 'TBS jadi tanpa susut pengolahan': 'tanpa_susut_proses',
 'jam orang per pokok-hari dibagi hari kerja': 'jam_orang_hari_kerja',
 'upah langsung blok tanpa porsi biaya bersama': 'upah_blok_tanpa_porsi',
 'harga TBS kebun sendiri tanpa faktor refaksi': 'harga_sendiri_tanpa_refaksi',
 'harga TBS plasma tanpa potongan': 'plasma_tanpa_potongan',
 'rendemen tahap tanpa kehilangan minyak': 'rend_tanpa_loss',
 'borongan klarifikasi dari kg masuk tahap': 'borong_dari_input',
 'NRV produk ikutan tanpa biaya olah dan jual': 'nrv_tanpa_biaya',
 'target stok produk ikutan memakai bulan berjalan': 'target_ikutan_berjalan',
 'faktor serap PKS tanpa batas atas 1': 'serap_tanpa_batas',
 'target stok CPO memakai penjualan bulan berjalan': 'target_cpo_berjalan',
 'penjualan internal tidak dieliminasi dari beban pokok': 'hpp_tanpa_eliminasi',
 'pembelian internal tidak dieliminasi dari utang usaha': 'utang_bahan_tanpa_eliminasi',
}
KODE = r'''
import sys, json
sys.argv = ['x']
G = {'__name__': 'hitung'}
exec(open('/home/claude/backtest/PRD-09/tertutup/hitung_tangan.py').read(), G)
kumpul, tb_bulan, T = G['kumpul'], G['tb_bulan'], G['T']
V = {'|'.join(k): float(x) for k, x in kumpul().items()}
kum = {}
for t in T:
    for a, x in tb_bulan(t).items():
        kum[a] = kum.get(a, 0) + float(x); V['AKUN:' + a + '||' + t] = kum[a]
print(json.dumps(V))
'''
def jalan(mut):
    env = dict(os.environ, MUT=mut)
    return json.loads(subprocess.run([sys.executable, '-I', '-c', KODE], env=env, capture_output=True, text=True, check=True).stdout)
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E3.csv', 'registry-L2-E4.csv', 'registry-L3-PRD-09.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
PL = {r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))}
PR = {r['id']: r['satuan'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))}
base = jalan('')
gagal = 0
for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama'])
    V = jalan(EMU[r['nama']])
    lap = rin = akun = 0
    for k, x in base.items():
        i = k.split('|')[0]; y = V[k]
        if i.startswith('AKUN:'): akun += abs(x - y) > 1
        elif i in PL: lap += abs(x - y) > 1
        elif i in PR: rin += abs(x - y) > (0.5 if PR[i] == 'Rp' else max(1e-6, 1e-6 * abs(x)))
    ok = n == 1 and (lap or rin or akun)
    gagal += not ok
    print(f"{'OK ' if ok else 'CEK'} lama={n}  laporan {lap:>3}  akun {akun:>3}  rinci {rin:>3}  {r['nama']}")
print('semua mutasi terpasang tepat sekali dan mengubah angka' if not gagal else f'{gagal} perlu dicek')
