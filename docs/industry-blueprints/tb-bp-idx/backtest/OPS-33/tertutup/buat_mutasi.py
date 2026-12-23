"""Menulis tertutup/MUTASI.csv OPS-33 (nama,id,lama,baru). Kolom kelima M: bendera hitung_tangan.py yang meniru mutasi itu."""
import csv, sys
sys.path.insert(0, '/home/claude/mesin')
D = '/home/claude/backtest/OPS-33/'
M = [
 ('target stok gudang tanpa par level', 'L2.E1.STOK_TARGET', ' + L2.E1.PENGAMAN[p]', '', 'target tanpa par level'),
 ('pembelian gudang tidak menutup bahan dibuang', 'L2.E1.KEBUTUHAN', ' + L2.E1.UNIT_HAPUS[p]', '', 'kebutuhan tanpa dibuang'),
 ('klaim bahan ditolak bernilai nol', 'L2.E1.KLAIM_TERIMA_RP', ' * (L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])', ' * L1.0.NOL', 'klaim terima diabaikan'),
 ('harga jual transfer memakai harga beli gudang', 'L3.OPS33.HARGA_JUAL_TRANSFER', 'L2.E1.HPP_UNIT[p]', 'L2.E1.HARGA_BELI[p]', 'harga jual transfer = harga beli'),
 ('harga bahan dapur memakai harga beli gudang', 'L3.OPS33.HARGA_TRANSFER', 'L2.E1.HPP_UNIT[p:', 'L2.E1.HARGA_BELI[p:', 'harga transfer dapur = harga beli gudang'),
 ('kiriman gudang mengikuti pemakaian dapur', 'L3.OPS33.KIRIM_KE_DAPUR', 'L2.E2.BELI_UNIT[m:', 'L2.E2.PAKAI_M[m:', 'kiriman dari pemakaian'),
 ('upah langsung gudang tanpa porsi bersama', 'L2.E1.UPAH_PRODUK', ' * L2.E1.PORSI_BERSAMA', '', 'upah gudang tanpa porsi'),
 ('pemakaian dapur tanpa porsi berlebih', 'L2.E2.PAKAI', ' * (L1.0.SATU + L2.E2.SELISIH_PAKAI[m])', '', 'tanpa porsi berlebih'),
 ('energi dapur dari porsi masuk stasiun', 'L2.E2.ENERGI', 'L2.E2.OUTPUT_STASIUN[p,s]', 'L2.E2.INPUT_STASIUN[p,s]', 'energi dari porsi masuk'),
 ('penyusutan hak guna tidak masuk pool dapur', 'L2.E2.POOL_PENY', ' + (L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E2.PORSI_BERSAMA)', '', 'penyusutan hak guna tidak ke dapur'),
 ('upah langsung dapur tanpa porsi bersama', 'L2.E2.UPAH_PRODUK', ' * L2.E2.PORSI_BERSAMA', '', 'upah dapur tanpa porsi'),
 ('komisi platform dari pendapatan bruto', 'L3.OPS33.KOMISI_PLATFORM', 'L2.E2.PDPT_NETO[p,c=delivery online]', 'L2.E2.PDPT_KOTOR[p,c=delivery online]', 'komisi dari harga bruto'),
 ('putaran kursi tanpa jam duduk', 'L3.OPS33.PUTARAN_KURSI', 'L3.OPS33.JAM_BUKA[t] / L3.OPS33.JAM_DUDUK[t]', 'L3.OPS33.JAM_BUKA[t]', 'putaran tanpa jam duduk'),
 ('kursi tutup tidak mengurangi kapasitas', 'L2.E5.UNIT_TERSEDIA', ' - L2.E5.UNIT_TUTUP[t]', '', 'kursi tutup diabaikan'),
 ('hari tutup tidak mengurangi kapasitas', 'L2.E5.HARI_JUAL', ' - L2.E5.HARI_TUTUP[t]', '', 'hari tutup diabaikan'),
 ('faktor serap ruang makan tanpa batas 1', 'L2.E5.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL)', 'L2.E5.OKUPANSI_TOTAL / L2.E5.OKUPANSI_NORMAL', 'serap ruang makan tanpa batas'),
 ('upah ruang makan menurut jam alat', 'L2.E5.UPAH_T', 'L2.E5.JAM_ORANG_T[t] / JUMLAH_t(L2.E5.JAM_ORANG_T[t])', 'L2.E5.JAM_MESIN_T[t] / JUMLAH_t(L2.E5.JAM_MESIN_T[t])', 'upah ruang makan menurut jam alat'),
 ('upah ruang makan tanpa porsi bersama', 'L2.E5.UPAH_T', ' * L2.E5.PORSI_BERSAMA', '', 'upah ruang makan tanpa porsi'),
 ('energi ruang makan tanpa indeks inflasi', 'L2.E5.ENERGI_T', ' * L1.1.IDX_INFL', '', 'energi ruang makan tanpa indeks'),
 ('penjualan internal tidak dieliminasi dari beban pokok', 'L1.15.HPP', ' - L2.IF.PDPT_INTERNAL', '', 'internal tidak dieliminasi dari beban pokok'),
 ('utang usaha tanpa eliminasi', 'L1.14.UTANG_BAHAN', ' - L2.IF.PDPT_INTERNAL', '', 'utang bahan tanpa eliminasi'),
 ('PPN masukan tanpa eliminasi', 'L1.13.PPN_MASUKAN', ' - L2.IF.PDPT_INTERNAL', '', 'PPN masukan tanpa eliminasi'),
 ('biaya layanan ruang makan tidak masuk pendapatan', 'L2.IF.PDPT_NETO', ' + L2.E5.IF_PDPT_NETO[c]', '', 'biaya layanan tidak masuk pendapatan'),
 ('energi dapur tidak masuk biaya konversi', 'L2.E2.BIAYA_KONVERSI', ' + L2.E2.ENERGI[p]', '', 'konversi tanpa energi'),
 ('perlengkapan meja tidak dibebankan ke zona', 'L2.E5.BIAYA_BAHAN_T', ' * L2.E5.HARGA_RATA[m]', ' * L1.0.NOL', 'perlengkapan tidak dibebankan'),
]
if __name__ == '__main__':
    import rumus
    reg = {r['id']: r['rumus'] for f in ('L1', 'L2-IF', 'L2-E1', 'L2-E2', 'L2-E5', 'L3-OPS-33') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
    w = csv.writer(open(D + 'tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['nama', 'id', 'lama', 'baru'])
    for n, i, a, b, _ in M:
        assert reg[i].count(a) == 1, (i, reg[i].count(a)); rumus.parse(reg[i].replace(a, b)); w.writerow([n, i, a, b])
    print(len(M), 'mutasi; tiap potongan lama ada tepat sekali dan rumus hasil terbaca parser')
