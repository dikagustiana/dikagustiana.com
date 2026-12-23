"""Bukti bahwa tiap mutasi di MUTASI.csv mengubah angka pada masukan yang ada: selisih langsung di sel yang dimutasi, dihitung dari
hitung.py (yang cocok dengan keluaran mesin lama /tmp/o76/hasil.csv) dan isian. Selisih tidak nol di paling sedikit satu bulan = angka berubah.
Mesin tidak dijalankan. Dicatat juga pos kunci yang ikut berubah (laporan atau rinci). Pola: OPS-69/tertutup/bukti_mutasi.py."""
import csv, sys
sys.path.insert(0, '/home/claude/backtest/OPS-76/tertutup')
import hitung as h
M = h.M; R3 = h.R3; HK = h.HK
reg = {}
for f in ['registry-L2-E5.csv', 'registry-L2-E10.csv', 'registry-L3-OPS-76.csv']:
    for r in csv.DictReader(open('/home/claude/backtest/OPS-76/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
TJ_, TS_, CGR, CMN = h.TJ_, h.TS_, h.CGR, h.CMN
PA = (h.OPA, h.CPA); FB = (h.OFB, h.CFB); PR = (h.OPR, h.CPR)
PK = [h.pakai_t[h.TJ_][t] + h.pakai_t[h.TS_][t] for t in range(3)]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def mul(a, k): return [x * k for x in a]
L3 = 'L3.OPS76.'
B = {
 'minimum kontrak jalur sewa diabaikan': (lambda: sub(h.TJ[(TJ_, CGR)], h.TG[(TJ_, CGR)]), 'L2.E5.TAGIH, pendapatan, penjualan internal'),
 'klaim dihitung dari pendapatan kotor sebelum potongan': (lambda: mul(h.DIS[(TS_, CMN)], 0.003), 'L2.E5.PDPT_NETO, pendapatan'),
 'amortisasi insentif tidak mengurangi pendapatan kanal': (lambda: h.INSA[CMN], 'L2.E5.PDPT_NETO_KANAL, pendapatan'),
 'selisih sewa garis lurus tidak mengurangi dasar piutang': (lambda: h.SEL[CMN], 'piutang, jumlah aset'),
 'uang muka E5 diterima tidak masuk dasar PPN': (lambda: [-x for x in h.TMK[CGR]], 'saldo PPN'),
 'pungutan pihak ketiga disetor di bulan yang sama': (lambda: [-x for x in h.SPUNG[CMN]], 'liabilitas modal kerja, kas'),
 'pungutan pihak ketiga dari pendapatan neto sesudah klaim': (lambda: [-x * 0.01 for x in h.KLM[(TS_, CMN)]], 'L2.E5.PUNGUT, liabilitas modal kerja'),
 'properti investasi tanpa PPN masukan': (lambda: [-x * 0.11 * 0.9 for x in h.CAPP], 'saldo PPN'),
 'faktor serap E5 tanpa batas atas 1': (lambda: [h.OKU[t] / 0.61 - h.FS5[t] for t in R3], 'L2.E5.FAKTOR_SERAP, L2.E5.IDLE, L2.E5.OVH_T'),
 'harga suku cadang USD tanpa kurs': (lambda: [-h.v(L3 + 'HARGA_USD_E5', 'm=suku cadang situs', t) * (h.v('L1.1.KURS') - 1) for t in R3], 'L2.E5.BELI_RP, L2.E5.HARGA_RATA, persediaan'),
 'target stok suku cadang dari pemakaian bulan itu': (lambda: [(PK[t] - PK[min(t + 1, 2)]) * 60 / HK[t] for t in R3], 'L2.E5.BELI_RP, persediaan'),
 'upah borongan tanpa indeks upah': (lambda: [h.UPVAR[t] * (1 / h.IDU[t] - 1) for t in R3], 'L2.E5.UPAH_VARIABEL, beban pokok'),
 'energi langsung E5 tidak diindeks inflasi': (lambda: [sum(h.EN[tt][t] for tt in h.TT) * (1 / h.IDX[t] - 1) for t in R3], 'L2.E5.HPP_T, beban pokok'),
 'amortisasi hak tanpa penambahan bulan itu': (lambda: [-h.TAMBAH[t] / h.v(L3 + 'SISA_MASA_HAK', '', t) for t in R3], 'L2.E5.AMORT_HAK, beban pokok'),
 'akresi liabilitas konsesi tidak dibagi 12': (lambda: mul(h.AK, 11), 'beban keuangan, L2.E5.SALDO_LIAB_KONS'),
 'pungutan regulator grosir disetor di bulan yang sama': (lambda: [-x for x in h.BH], 'liabilitas modal kerja, kas'),
 'realisasi aset bundel tidak mengurangi pendapatan': (lambda: h.R[PA]['real'], 'L2.E10.PDPT_NETO, pendapatan'),
 'pemakaian berjenjang tanpa batas bawah': (lambda: [h.TAGO[h.OPR][t] * 10 * 4000 for t in R3], 'L2.E10.PDPT_PAKAI, pendapatan'),
 'alokasi harga perangkat tanpa imbalan masa komitmen': (lambda: [-h.R[PA]['baru'][t] * 0.3 * 3480000 * 4e6 / 7.48e6 for t in R3], 'L2.E10.PDPT_PERANGKAT, pendapatan'),
 'pungutan regulator E10 dari pendapatan neto': (lambda: [-0.0175 * sum(h.R[p]['kotor'][t] - h.R[p]['neto'][t] for p in h.PL) for t in R3], 'L2.E10.PUNGUTAN, beban pokok'),
 'penyusutan perangkat dipasang termasuk pengadaan bulan itu': (lambda: [h.CAPV[h.VM][t] / 48 for t in R3], 'L2.E10.ASET_PERANGKAT, beban pokok'),
 'sewa situs tanpa porsi paket': (lambda: [sum(400 * (1 - h.v(L3 + 'PORSI_SITUS', 'o=' + o)) * 8e6 for o in h.O) for t in R3], 'L2.E10.BIAYA_PAKAI_O, beban pokok'),
 'kas prabayar tanpa menutup kedaluwarsa': (lambda: [-x for x in h.R[PR]['kedal']], 'L2.E10.TERIMA_MUKA, L2.E10.SALDO_MUKA, saldo PPN'),
 'tarif pemeliharaan jaringan dikali jam server': (lambda: [1000 * (sum(h.JMo[o][t] for o in h.O) - sum(h.TAGO[o][t] for o in h.O)) * h.IDX[t] for t in R3], 'L2.E10.OVH_PLAN, beban pokok'),
 'biaya suku cadang per tipe dinilai harga beli bulan itu': (lambda: [PK[t] * (1200000 + h.v(L3 + 'HARGA_USD_E5', 'm=suku cadang situs', t) * h.v('L1.1.KURS')) - sum(h.BAHAN[tt][t] for tt in h.TT) for t in R3], 'L2.E5.HPP_T, beban pokok, akun TB HPP'),
}
gagal = 0
for r in csv.DictReader(open('/home/claude/backtest/OPS-76/tertutup/MUTASI.csv', encoding='utf-8')):
    n = reg[r['id']].count(r['lama']); f, pos = B[r['nama']]; d = f()
    ubah = any(abs(x) > 1e-6 for x in d); gagal += (n != 1) or not ubah
    print(f"{'OK ' if n == 1 and ubah else 'CEK'} n={n} selisih={[round(x, 2) for x in d]} -> {pos}  | {r['nama']}")
print('semua mutasi mengubah angka dan lama muncul tepat sekali' if not gagal else f'{gagal} perlu dicek')
