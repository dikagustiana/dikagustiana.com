# Menambahkan bagian "Revisi 11" ke CATATAN-PENYUSUN.md keempat paket (dari salinan lama10); angka dibaca dari kunci.csv.
import csv
T = ['2027-01', '2027-02', '2027-03']
def f(x): return f'{int(x):,}'.replace(',', '.')
U = {
 'PRD-45': ('K-17, K-34, K-95', 'biaya jasa kontraktor', '`SALDO_LABA` dan `AKUM_OCI` tetap tidak ditulis di kunci (butir B.11); untuk kontrol keduanya diisi dari saldo neraca akhir bulan (saldo laba termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.', ''),
 'PRD-57': ('K-19a, K-34, K-95', 'biaya bahan kimia dan jasa angkat', '`SALDO_LABA` tetap tidak ditulis di kunci (bagian 4); untuk kontrol diisi dari saldo neraca akhir bulan (termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.', ''),
 'PRD-65': ('K-17, K-34, K-95', 'biaya bahan, cukai dan pita, kemasan beredar', 'Semua akun yang dipakai kontrol sudah tertulis di kunci, termasuk `SALDO_LABA`.', 'Butir 15 di atas (akun laba rugi "sebelum kapitalisasi") kini dibaca bersama O.2 baru: akun menurut sifat tetap penuh, dan bagian yang diserap produk dikeluarkan lewat `BIAYA_DISERAP`. Jumlah baris di bagian 3 menjadi 95 akun dan 408 baris.'),
 'OPS-78': ('K-17, K-34, K-37, K-95', 'biaya bahan dan biaya E10', '`SALDO_LABA` tetap tidak ditulis di kunci (butir B.2); untuk kontrol diisi dari saldo neraca akhir bulan (termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.', 'Upah langsung di akun ini hanya porsi biaya bersama E3. Revisi 10 menambah akun `KAPITALISASI_BIAYA` yang nol di masukan ini; kunci tidak ditulis ulang waktu itu, dan sekarang pun baris nol itu tidak ditambahkan. `IDLE` di kontrol = E3 + E10.'),
}
for k, (knn, luar, sl, tamb) in U.items():
    d = f"/home/claude/skenario_{k.replace('-', '').lower()}/kunci"
    rd = lambda p: {tuple(r[:-1]): r[-1] for r in list(csv.reader(open(p, encoding='utf-8')))[1:]}
    b, l = rd(f'/home/claude/backtest/{k}/kunci.csv'), rd(d + '/lama10/kunci.csv')
    assert all(b[x] == l[x] for x in l) and set(b) - set(l) == {('AKUN:BIAYA_DISERAP', t) for t in T}
    rb, rl = (open(p, 'rb').read() for p in (f'/home/claude/backtest/{k}/kunci_rinci.csv', d + '/lama10/kunci_rinci.csv')); assert rb == rl
    v = [int(b[('AKUN:BIAYA_DISERAP', t)]) for t in T]; idl = [int(b[('AKUN:IDLE', t)]) for t in T]
    lb = [int(b[('L1.15.LABA_BERSIH', t)]) for t in T]
    s = open(d + '/lama10/CATATAN-PENYUSUN.md', encoding='utf-8').read().rstrip('\n')
    s += f'''

## Revisi 11 (jenis `tb`)

- **Bahan:** `REVISI-11-KEBIJAKAN.md`, bagian O.2, dan K-28, K-31 sampai K-34 di `KEBIJAKAN.md`. K-nn yang kalimatnya berubah ({knn}) tidak mengubah hitungan. Skrip lama dijalankan dulu tanpa perubahan dan menghasilkan kunci lama byte demi byte. Salinan kunci dan skrip lama: `{d}/lama10/`.
- **Akun yang ditambah:** `BIAYA_DISERAP` = −(upah langsung + energi proses + overhead per produk), dari komponen yang sudah ada di `hitung.py`. Tidak memuat {luar}, beban kapasitas menganggur, atau kredit produk ikutan. Saldo kumulatif: Januari {f(v[0])}; Februari {f(v[1])}; Maret {f(v[2])}. Jumlah bulanannya sama persis dengan pemeriksaan silang di `REVISI-11-KEBIJAKAN.md`.
- **Akun nol:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol menurut O.2 dan tidak ditulis.
- **Kontrol TB (pecahan penuh, `kontrol_tb` di `tulis.py`):** jumlah akun neraca tepat nol di ketiga bulan; jumlah akun laba rugi tepat = −laba bersih kumulatif + saldo `IDLE` di ketiga bulan (laba bersih bulanan {f(lb[0])}; {f(lb[1])}; {f(lb[2])}; saldo `IDLE` {f(idl[0])}; {f(idl[1])}; {f(idl[2])}). {sl}
- **Bukti tidak ada yang ikut berubah:** semua {len(l)} baris `kunci.csv` lama sama, ditambah 3 baris baru; `kunci_rinci.csv` sama byte demi byte; masukan tidak disentuh.
- **Tafsiran berisiko baru:** tidak ada; definisi akun cukup jelas dan kedua kontrol menutup tepat.{(' ' + tamb) if tamb else ''}
'''
    open(f'/home/claude/backtest/{k}/CATATAN-PENYUSUN.md', 'w', encoding='utf-8').write(s)
    print(k, len(l), len(b), 'ok')
