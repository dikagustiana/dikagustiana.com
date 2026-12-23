"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: selisih langsung di sel yang dimutasi, dihitung dari
keluaran mesin sesudah revisi 10 (h.py) dan isian. Selisih tidak nol di paling sedikit satu bulan = angka berubah. Mesin tidak dijalankan."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-74/tertutup')
from h import H
reg = {}
for f in ['registry-L1.csv', 'registry-L2-E10.csv', 'registry-L2-E8.csv', 'registry-L2-IF.csv', 'registry-L3-OPS-74.csv']:
    for r in csv.DictReader(open('/home/claude/backtest/OPS-74/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
HK = [31, 28, 31]
PRS = 'o=paket langganan perusahaan|c=langganan perusahaan'; UKM = 'o=paket langganan usaha kecil dan menengah|c=langganan usaha kecil dan menengah'
LIS = 'o=paket lisensi perpetual dengan pemeliharaan|c=lisensi perpetual'
IMP = 'p=implementasi dan kustomisasi|c=implementasi dan kustomisasi'
def z(f): return [f(t) for t in range(3)]
B = {
 'pemeliharaan dari lisensi terpasang akhir bulan ini': lambda: z(lambda t: H('L2.E10.LIS_BARU_BP', LIS)[t] * 450e6 * 0.2 / 12),
 'batas atas jenjang transaksi diabaikan': lambda: z(lambda t: H('L2.E10.PEL_TAGIH', UKM)[t] * 25 * 400),
 'kompensasi tarif tidak masuk pendapatan pascabayar': lambda: z(lambda t: -H('L2.E10.PDPT_KOMPENSASI', UKM)[t] * 5 / HK[t]),
 'harga alokasi perangkat tanpa imbalan komitmen': lambda: z(lambda t: -H('L2.E10.PEL_BARU_BP', PRS)[t] * 0.3 * 360e6 * 15e6 / 399e6),
 'aktivasi ditagih bulan itu ikut diakui': lambda: z(lambda t: H('L2.E10.TAGIH_AKTIVASI', PRS)[t] / 60),
 'kredit SLA tanpa batas nol di bawah target': lambda: z(lambda t: min(0, [20, 130, 30][t] - 45) * 6000 * H('L2.E10.PEL_TAGIH', PRS)[t]),
 'pungutan regulator dari pendapatan neto': lambda: z(lambda t: (H('L2.E10.PDPT_NETO', PRS)[t] - H('L2.E10.PDPT_KOTOR', PRS)[t]) * 0.005),
 'kas prabayar diterima tidak dikenai PPN': lambda: z(lambda t: -H('L2.E10.TERIMA_MUKA', PRS)[t]),
 'amortisasi komisi dianggap ber-PPN dan berutang': lambda: z(lambda t: sum(H('L2.E10.AMORT_KOMISI', k)[t] for k in (PRS, UKM))),
 'biaya tenaga teknologi E10 tanpa porsi biaya bersama': lambda: z(lambda t: H('L1.9.BIAYA_SDM', 'k=LANGSUNG')[t] * 0.45),
 'amortisasi perangkat lunak mulai bulan rilis': lambda: z(lambda t: H('L2.E10.RILIS')[t] / 36),
 'penyusutan perangkat dipasang mulai bulan pengadaan': lambda: z(lambda t: H('L2.E10.CAPEX_PERANGKAT', 'v=perangkat akses pelanggan')[t] / 36),
 'beban garansi hanya atas lisensi': lambda: z(lambda t: -H('L2.E10.PDPT_PERANGKAT', PRS)[t] * 0.02),
 'provisi kontrak merugi tidak masuk beban pokok': lambda: [0, 150e6, 0],
 'faktor serap E10 tanpa batas atas 1': lambda: z(lambda t: H('L2.E10.UTIL_PENENTU')[t] / 0.75 - H('L2.E10.FAKTOR_SERAP')[t]),
 'tarif pemeliharaan platform dikali jam server': lambda: z(lambda t: 5000 * (H('L2.E10.JAM_MESIN_PLAN', 'o=paket langganan perusahaan')[t] - H('L2.E10.PEL_TAGIH_O', 'o=paket langganan perusahaan')[t])),
 'potongan SLA E8 dihitung sebelum diskon kontrak': lambda: z(lambda t: H('L2.E8.DISKON', IMP)[t] * 0.01),
 'dasar tagihan E8 lupa mengurangkan pendapatan dari uang muka': lambda: H('L2.E8.DIAKUI_DARI_MUKA', 'c=implementasi dan kustomisasi'),
 'porsi kapasitas terserap memakai jam tersedia tanpa lembur': lambda: z(lambda t: min(1, sum(H('L2.E8.JAM_DIBUTUHKAN', 'r=' + r)[t] for r in ('konsultan implementasi', 'analis bisnis', 'manajer proyek')) / sum(H('L2.E8.JAM_TERSEDIA', 'r=' + r)[t] for r in ('konsultan implementasi', 'analis bisnis', 'manajer proyek'))) - H('L2.E8.TERSERAP_PCT')[t]),
 'kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung': lambda: H('L2.E8.KAPITAL_SDM_TL'),
 'amortisasi pengembangan tidak masuk beban pokok': lambda: H('L2.E8.AMORT_PENGEMBANGAN'),
 'harga bahan USD tanpa kurs': lambda: z(lambda t: H('L2.E8.HARGA_BAHAN', 'm=lisensi alat bantu proyek')[t] * (1 / 16200 - 1)),
 'dasar piutang E8 tanpa eliminasi penjualan internal': lambda: z(lambda t: H('L2.E8.TAGIHAN', 'c=implementasi dan kustomisasi')[t] * 0.2),
 'uang muka kontrak tidak masuk dasar PPN saat diterima': lambda: z(lambda t: -H('L2.E8.UM_KONTRAK_TERIMA', 'c=implementasi dan kustomisasi')[t] * 0.8 if t != 1 else 0),
 'dasar PPN E8 tanpa eliminasi penjualan internal': lambda: z(lambda t: H('L2.E8.IF_DASAR_PPN', 'c=implementasi dan kustomisasi')[t] * 0.25),
 'penagihan ulang memuat perjalanan pekerjaan tanpa tagihan': lambda: z(lambda t: H('L2.E8.BIAYA_DINAS', 'p=implementasi dan kustomisasi')[t] * 0.6 - H('L2.E8.PDPT_TAGIH_DINAS', 'p=implementasi dan kustomisasi')[t]),
 'liabilitas engine E8 memuat lagi utang gaji langsung lapis umum': lambda: H('L1.9.UTANG_GAJI', 'k=LANGSUNG'),
 'biaya bahan E8 dinilai harga beli bulan itu': lambda: z(lambda t: H('L2.E8.HARGA_BAHAN', 'm=lisensi alat bantu proyek')[t] - H('L2.E8.HARGA_RATA', 'm=lisensi alat bantu proyek')[t]),
 'gaji staf penyelia E8 dikapitalisasi seluruhnya': lambda: z(lambda t: H('L1.9.BIAYA_SDM', 'k=STAF_PABRIK')[t] * 0.45 - H('L2.E8.KAPITAL_STAF')[t]),
 'kapitalisasi E10 tidak mengurangi biaya SDM operasi': lambda: z(lambda t: -H('L2.E10.KAPITAL_TOTAL')[t]),
 'amortisasi pengembangan hanya atas kapitalisasi bulan itu': lambda: z(lambda t: H('L2.E8.KAPITAL_PENGEMBANGAN')[t] / 36 - H('L2.E8.AMORT_PENGEMBANGAN')[t]),
 'penjualan internal tidak dieliminasi dari beban pokok': lambda: H('L2.IF.PDPT_INTERNAL'),
}
gagal = 0
for r in csv.DictReader(open('/home/claude/backtest/OPS-74/tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama']); d = B[r['nama']]()
    ubah = any(abs(x) > 1e-6 for x in d); gagal += (n != 1) or not ubah
    print(f"{'OK ' if n == 1 and ubah else 'CEK'} n={n} selisih={[round(x, 4) for x in d]}  {r['nama']}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
