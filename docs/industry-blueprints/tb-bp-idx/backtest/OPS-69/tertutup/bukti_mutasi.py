"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: selisih langsung di sel yang dimutasi, dihitung dari
keluaran mesin lama /tmp/o69/hasil.csv (paket sama) dan isian. Selisih tidak nol di paling sedikit satu bulan = angka berubah.
Mesin tidak dijalankan. Juga dicatat pos kunci pertama yang ikut berubah (laporan atau rinci)."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-69/tertutup')
import hitung as h
M = h.M
reg = {}
for f in ['registry-L2-E5.csv', 'registry-L2-E10.csv', 'registry-L3-OPS-69.csv']:
    for r in csv.DictReader(open('/home/claude/backtest/OPS-69/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
TI, TL, CA, CM = h.TI, h.TL, h.CA, h.CM
TV = 'o=paket TV berbayar|c=langganan TV berbayar'; ST = 'o=paket layanan streaming|c=langganan layanan streaming'
V = 'v=perangkat penerima dan dekoder'; OF = 'o=hak penggunaan frekuensi siaran'; OR = 'o=royalti hak cipta musik'
WL = 'w=judul lisensi pihak ketiga'; WP = 'w=judul produksi sendiri'
def sub(a, b): return [x - y for x, y in zip(a, b)]
def mul(a, k): return [x * k for x in a]
HKJ = h.HKJ; HK = h.HK
B = {
 'minimum kontrak lisensi diabaikan': (lambda: sub(M('L2.E5.TERJUAL', f't={TL}|c={CM}'), M('L2.E5.TAGIH', f't={TL}|c={CM}')), 'L2.E5.TAGIH, pendapatan'),
 'klaim dihitung dari pendapatan kotor sebelum potongan': (lambda: mul(M('L2.E5.DISKON', f't={TI}|c={CA}'), 0.005), 'L2.E5.PDPT_NETO, pendapatan'),
 'dasar piutang E5 tidak dikurangi uang muka diperhitungkan': (lambda: M('L2.E5.DIAKUI_MUKA', 'c=' + CA), 'piutang, jumlah aset'),
 'dasar PPN E5 tanpa uang muka diterima': (lambda: M('L2.E5.TERIMA_MUKA', 'c=' + CA), 'saldo PPN'),
 'penjualan internal lisensi tetap dikenai PPN keluaran': (lambda: h.INTERNAL, 'saldo PPN'),
 'aset kontrak E5 memakai hari kerja': (lambda: [M('L2.E5.ASET_KONTRAK', 'c=' + CA)[t] * (HK[t] / HKJ[t] - 1) for t in range(3)], 'L2.E5.ASET_KONTRAK, aset modal kerja'),
 'faktor serap E5 tanpa batas atas 1': (lambda: [h.OKU[t] / 0.7 - h.FS5[t] for t in range(3)], 'L2.E5.FAKTOR_SERAP, beban pokok'),
 'tarif air dikali jam alat bukan unit terjual': (lambda: [50 * (h.sJM[t] - h.sVO[t]) * h.IDX[t] for t in range(3)], 'beban pokok, L2.E5.OVH_T'),
 'energi langsung E5 tidak diindeks inflasi': (lambda: [h.EN[TI][t] * (1 / h.IDX[t] - 1) for t in range(3)], 'L2.E5.HPP_T, beban pokok'),
 'upah langsung E5 tanpa porsi biaya bersama': (lambda: mul(M('L1.9.BIAYA_SDM', 'k=LANGSUNG'), 0.4), 'L2.E5.HPP_T, beban pokok'),
 'amortisasi hak tanpa penambahan bulan itu': (lambda: [-1.2e9 / 96, 0, 0], 'L2.E5.AMORT_HAK, beban pokok'),
 'akresi liabilitas konsesi tidak dibagi 12': (lambda: mul(h.AK, 11), 'beban keuangan, L2.E5.SALDO_LIAB_KONS'),
 'bagi hasil disetor di bulan yang sama': (lambda: [-x for x in M('L2.E5.SALDO_UTANG_BAGI', OR)], 'liabilitas modal kerja, kas'),
 'amortisasi konten tanpa kapitalisasi bulan itu': (lambda: [-4e9 * 120 / 600, -1.2e9 * 110 / 560, -3e9 * 125 / 640], 'L2.E5.AMORT_KONTEN, beban pokok'),
 'penurunan nilai konten tanpa dikurangi amortisasi bulan itu': (lambda: [0, 0, M('L2.E5.AMORT_KONTEN', WL)[2]], 'L2.E5.PENURUNAN_KONTEN, beban pokok'),
 'kapitalisasi konten tanpa PPN masukan': (lambda: [sum(h.v('L3.OPS69.KAP_KONTEN_E5', w, t) for w in (WP, WL)) * 0.11 * 0.9 for t in range(3)], 'saldo PPN'),
 'realisasi aset bundel tidak mengurangi pendapatan': (lambda: M('L2.E10.REALISASI_BUNDEL', TV), 'L2.E10.PDPT_NETO, pendapatan'),
 'alokasi harga perangkat tanpa imbalan masa komitmen': (lambda: [-x * 1690000 / 1990000 for x in M('L2.E10.PDPT_PERANGKAT', TV)], 'L2.E10.PDPT_PERANGKAT, pendapatan'),
 'pendapatan aktivasi dari aktivasi ditagih bulan itu': (lambda: sub([h.v('L3.OPS69.PEL_BARU_E10', TV, t) * 150000 / 48 for t in range(3)], M('L2.E10.PDPT_AKTIVASI', TV)), 'pendapatan, L2.E10.SALDO_AKTIVASI'),
 'pungutan regulator dari pendapatan neto': (lambda: [-0.005 * (h.R[('paket TV berbayar', 'langganan TV berbayar')]['diskon'][t] + h.R[('paket TV berbayar', 'langganan TV berbayar')]['real'][t]) for t in range(3)], 'L2.E10.PUNGUTAN, beban pokok'),
 'garansi dari perangkat ditagih': (lambda: mul(sub(M('L2.E10.TAGIH_PERANGKAT', TV), M('L2.E10.PDPT_PERANGKAT', TV)), 0.02), 'L2.E10.SALDO_GARANSI, beban pokok'),
 'penyusutan perangkat dipasang termasuk pengadaan bulan itu': (lambda: mul(h.CAPV, 1 / 60), 'beban pokok, penyusutan total'),
 'harga perangkat USD tanpa kurs': (lambda: [-h.v('L3.OPS69.HARGA_USD_E10', V, t) * 16199 for t in range(3)], 'L2.E10.HPP_PERANGKAT, persediaan'),
 'tagihan terbit tanpa perubahan aset bundel': (lambda: sub(M('L2.E10.ASET_BUNDEL', TV), [2.4e9] + M('L2.E10.ASET_BUNDEL', TV)[:2]), 'L2.E10.TAGIH, piutang'),
 'sewa transponder tanpa porsi paket': (lambda: [M('L2.E10.BIAYA_PAKAI_O', 'o=paket TV berbayar')[t] / 0.85 * 0.15 + M('L2.E10.BIAYA_PAKAI_O', 'o=paket layanan streaming')[t] / 0.15 * 0.85 for t in range(3)], 'L2.E10.BIAYA_PAKAI_O, beban pokok'),
}
gagal = 0
for r in csv.DictReader(open('/home/claude/backtest/OPS-69/tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama']); f, pos = B[r['nama']]; d = f()
    ubah = any(abs(x) > 1e-6 for x in d); gagal += (n != 1) or not ubah
    print(f"{'OK ' if n == 1 and ubah else 'CEK'} n={n} selisih={[round(x, 2) for x in d]} -> {pos}  | {r['nama']}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
