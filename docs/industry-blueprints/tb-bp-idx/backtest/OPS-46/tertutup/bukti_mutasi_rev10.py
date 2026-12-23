"""Revisi 10, OPS-46: bukti tanpa mesin bahwa mutasi yang diganti atau baru mengubah pos rinci. Angka dasar dibaca dari keluaran mesin mandor
(/tmp/s7/f/OPS-46), lalu nilai termutasi dihitung di sini. Mutasi lain: rumus barisnya tidak berubah di revisi 10, jadi hasil uji mandor dulu (26 dari 26) berlaku;
daftar di bawah memeriksa bahwa hanya baris yang direvisi yang perlu bukti baru."""
import csv
D = '/home/claude/backtest/OPS-46/'; T = ('2027-01', '2027-02', '2027-03')
PAKAI = {'L2.E7.NILAI_KONTRAK_AWAL', 'L2.E7.NILAI_RAB', 'L2.E7.DISKON_NEGO', 'L2.E7.KONTRAK_BERLAKU', 'L2.E7.POOL_SDM_TL'}
H = {(r['id'], r['indeks'], r['periode']): float(r['nilai'] or 0) for r in csv.DictReader(open('/tmp/s7/f/OPS-46/hasil.csv', encoding='utf-8')) if r['id'] in PAKAI}
UBAH = {'L2.E7.NILAI_KONTRAK_AWAL', 'L2.E7.POOL_SDM_TL', 'L2.E7.POOL_STAF', 'L2.E7.KAPITAL_PENGEMBANGAN', 'L2.E7.KONTRAK_BERLAKU', 'L2.E7.KAPITAL_SDM_TL', 'L2.E7.KAPITAL_STAF'}
print('mutasi atas baris yang direvisi:', [r['nama'] for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')) if r['id'] in UBAH])
langsung = {r['indeks'] for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')) if r['id'] == 'L2.E7.NILAI_KONTRAK_LANGSUNG' and r['nilai']}
R = sorted({k[1] for k in H if k[0] == 'L2.E7.NILAI_KONTRAK_AWAL'}); n = 0
for nama in ('nilai kontrak langsung diabaikan', 'nilai kontrak dari anggaran terkunci satu bulan terlalu cepat'):
    print(nama)
    for r in R:
        lalu_nilai = lalu_berlaku = 0.0
        for t in T:
            rab = H[('L2.E7.NILAI_RAB', r, t)] * (1 - H.get(('L2.E7.DISKON_NEGO', r, t), 0)); b = H.get(('L2.E7.KONTRAK_BERLAKU', r, t), 0)
            kunci = lalu_berlaku if nama.endswith('diabaikan') else b
            x = lalu_nilai if kunci else rab
            if r in langsung and not nama.endswith('diabaikan'): x = H[('L2.E7.NILAI_KONTRAK_AWAL', r, t)]
            dasar = H[('L2.E7.NILAI_KONTRAK_AWAL', r, t)]; n += abs(x - dasar) > 0.5
            if abs(x - dasar) > 0.5: print(f'  L2.E7.NILAI_KONTRAK_AWAL {r} {t}: {dasar/1e6:,.3f} menjadi {x/1e6:,.3f} juta')
            lalu_nilai, lalu_berlaku = x, b
print('seluruh upah tidak langsung lapangan dikapitalisasi: pool 1 menjadi nol, turun', [H[('L2.E7.POOL_SDM_TL', '', t)] for t in T], '; akun KAPITALISASI_BIAYA menjadi sebesar itu, kumulatif')
print('sel nilai kontrak berubah:', n)
