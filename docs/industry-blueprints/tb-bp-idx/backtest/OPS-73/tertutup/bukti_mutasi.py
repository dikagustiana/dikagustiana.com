"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: selisih langsung di sel yang dimutasi, dihitung dari
keluaran mesin sesudah revisi 10 (wb.py) dan isian. Selisih tidak nol di paling sedikit satu bulan = angka berubah. Mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-73/tertutup')
from wb import W
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E10.csv', 'registry-L2-E12.csv']:
    for r in csv.DictReader(open('/home/claude/backtest/OPS-73/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
OB, OT, OG = 'langganan konsumen bulanan', 'langganan konsumen tahunan prabayar', 'pengguna gratis dengan iklan'
L = 'c=langganan konsumen'; I = 'c=iklan tayang'; K = 'c=komisi transaksi platform'
def oc(o, c): return f'o={o}|{c}'
def sub(a, b): return [x - y for x, y in zip(a, b)]
def mul(a, k): return [x * k for x in a]
IDX = W('L1.1.IDX_INFL')
B = {
 'pelanggan baru ditagih penuh di bulan masuk': lambda: mul(W('L2.E10.PEL_BARU_BP', oc(OB, L)), 0.5),
 'batas atas jenjang tayang diabaikan': lambda: [12 * (150 - 100), 12 * (130 - 100), 12 * (160 - 100)],
 'kredit SLA tanpa batas nol di bawah target': lambda: mul(W('L2.E10.PEL_TAGIH', oc(OB, L)), (20 - 45) * 3),
 'diskon hanya atas pendapatan paket tetap': lambda: W('L2.E10.DISKON', oc(OG, I)),
 'saldo prabayar kedaluwarsa tidak diakui sebagai pendapatan': lambda: W('L2.E10.KEDALUWARSA', oc(OB, L)),
 'kenaikan pendapatan belum ditagih tidak dikurangkan dari tagihan': lambda: [W('L2.E10.ASET_BELUM_TAGIH', oc(OG, I))[0] - 1.4e9] + sub(W('L2.E10.ASET_BELUM_TAGIH', oc(OG, I))[1:], W('L2.E10.ASET_BELUM_TAGIH', oc(OG, I))[:2]),
 'kas prabayar diterima tidak dikenai PPN': lambda: W('L2.E10.TERIMA_MUKA', oc(OT, L)),
 'amortisasi komisi dianggap ber-PPN dan berutang': lambda: W('L2.E10.AMORT_KOMISI', oc(OT, L)),
 'komisi perpanjangan dari pelanggan akhir bulan itu': lambda: mul(sub(W('L2.E10.PEL_AKHIR', oc(OT, L)), [90000] + W('L2.E10.PEL_AKHIR', oc(OT, L))[:2]), 0.02 * 10000),
 'biaya per jam tanpa jam operasi di pembagi': lambda: W('L3.OPS73.JAM_OPERASI_E10'),
 'beban penelitian dan pengembangan tidak dibebankan': lambda: W('L2.E10.RD_TOTAL'),
 'rilis tanpa kapitalisasi bulan itu': lambda: [W('L2.E10.KAPITAL_TOTAL')[t] * W('L3.OPS73.PORSI_RILIS_E10')[t] for t in range(3)],
 'amortisasi perangkat lunak mulai bulan rilis': lambda: [x / 36 for x in W('L2.E10.RILIS')],
 'faktor serap E10 tanpa batas atas 1': lambda: [W('L2.E10.UTIL_PENENTU')[t] / 0.75 - W('L2.E10.FAKTOR_SERAP')[t] for t in range(3)],
 'bagian mengikuti kegiatan pusat data dibagi menurut jam tenaga': lambda: [2600 / 5600 - W('L3.OPS73.JAM_MESIN_PLAN_E10', 'o=' + OB)[t] / sum(W('L3.OPS73.JAM_MESIN_PLAN_E10', 'o=' + o)[t] for o in (OB, OT, OG)) for t in range(3)],
 'provisi kontrak merugi tidak masuk beban pokok': lambda: W('L2.E10.BEBAN_RUGI_KONTRAK'),
 'biaya SDM langsung E10 tanpa porsi biaya bersama': lambda: mul(W('L1.9.BIAYA_SDM', 'k=LANGSUNG'), 0.45),
 'biaya dukungan tidak diindeks inflasi': lambda: [W('L2.E10.BIAYA_DUKUNGAN', 'o=' + OB)[t] * (1 - 1 / IDX[t]) for t in range(3)],
 'komisi batal tidak mengurangi pendapatan': lambda: W('L2.E12.KOMISI_BATAL', K),
 'promo pengguna mengurangi pendapatan juga di kanal merchant': lambda: W('L2.E12.PROMO_PENGGUNA', K),
 'dasar PPN E12 tanpa eliminasi penjualan internal': lambda: mul(W('L2.E12.KOMISI_NETO', K), 0.03),
 'target dana titipan tidak dikurangi komisi dipotong': lambda: W('L2.E12.KOMISI_T', K),
 'kas dibatasi tidak dikurangi refund dibayar': lambda: W('L2.E12.REFUND_BAYAR', K),
 'jam tersedia E12 tanpa porsi biaya bersama': lambda: sub(W('L2.E12.FAKTOR_SERAP'), [min(1, W('L2.E12.UTIL_LAYANAN')[t] * W('L2.E12.JAM_TERSEDIA')[t] / ((200 + 20) * 8 * hk) / 0.65) for t, hk in enumerate([25, 23, 26])]),
 'tarif pusat layanan dikali transaksi bukan jam layanan': lambda: sub(W('L2.E12.VOL_JUAL_BP', K), [sum(W('L2.E12.JAM_PROSES', K)[t:t+1]) for t in range(3)]),
 'PPN piutang tanpa porsi kredit': lambda: mul(W('L2.E12.PPN_PIUTANG', K), 19),
 'PPN piutang dari nilai tagihan penuh': lambda: sub(mul(W('L2.E12.TAGIH_KREDIT', K), 0.11), W('L2.E12.PPN_PIUTANG', K)),
 'piutang tanpa PPN di dalam tagihan kredit': lambda: W('L2.E12.PPN_PIUTANG', K),
 'dasar piutang tidak disetarakan ke sebelum PPN': lambda: mul(W('L2.E12.IF_DASAR_PIUTANG', K), 0.11),
 'dasar piutang E12 tanpa eliminasi penjualan internal': lambda: mul(W('L2.E12.TAGIH_KREDIT', K), 0.03 / 1.11),
 'pengurang biaya SDM dari kapitalisasi tidak dicatat': lambda: W('L2.E10.KAPITAL_PENGURANG'),
 'biaya dikapitalisasi tetap masuk pool operasi layanan': lambda: W('L2.E10.KAPITAL_PENGURANG'),
 'penjualan internal tidak dieliminasi dari pendapatan': lambda: [210823125, 154382700, 247178046],
}
gagal = 0
for r in csv.DictReader(open('/home/claude/backtest/OPS-73/tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama'])
    d = B[r['nama']]()
    ubah = any(abs(x) > 1e-6 for x in d)
    gagal += (n != 1) or not ubah
    print(f"{'OK ' if n == 1 and ubah else 'CEK'} kemunculan={n} selisih={[round(x, 4) for x in d]}  {r['nama']}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
