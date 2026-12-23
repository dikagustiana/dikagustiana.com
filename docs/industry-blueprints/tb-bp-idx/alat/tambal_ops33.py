"""OPS-33 bisa dihitung (paket kerja keenam perbaikan registry). BP-SKEMA §16. Rincian: backtest/OPS-33/CATATAN-PAKET.md.

Masalah: L3.OPS33.KIRIM_KE_DAPUR (dimensi produk gudang p, engine persediaan) merujuk pembelian bahan dapur berdimensi m (engine BOM)
tanpa peta p ke m, dan L3.OPS33.HARGA_TRANSFER (dimensi m) merujuk biaya per unit gudang berdimensi p. Mesin memberi galat indeks
tak terikat apa pun datanya.

Penghubung: satu isian teks anggota L3.OPS33.PRODUK_ASAL[m] = nama anggota produk gudang yang memasok bahan dapur m (pola atribut
anggota yang sudah ada: L2.E4.KANDANG_H[h] = anggota s, L2.E7.PEMILIK[r] = anggota c). Kosong = bahan tidak dipasok gudang:
tanpa kiriman dan tanpa harga transfer (nol, bukan galat).
  KIRIM_KE_DAPUR[p]  = JUMLAH_m(BELI_UNIT bahan dapur yang PRODUK_ASAL-nya p) / faktor skenario volume  (dijaga seperti sebelumnya)
  HARGA_TRANSFER[m]  = JUMLAH_p(HPP_UNIT gudang produk p yang menjadi PRODUK_ASAL bahan m) / faktor skenario bahan
Tiap bahan punya paling banyak satu produk asal, jadi jumlah di HARGA_TRANSFER memilih tepat satu suku. Tidak ada perlakuan akuntansi
baru: kanal dapur outlet tetap transfer internal (PORSI_INTERNAL), dieliminasi lapis umum seperti paket multi-engine lain.
Mesin tidak diubah: saringan atribut dengan huruf (`[m: ATR=p]`) sudah didukung mesin, validator, dan pembangkit workbook.

Idempoten: tiap rumus/catatan ditegaskan sama dengan yang lama (lalu diganti) atau sudah sama dengan yang baru (dilewati); selain itu
berhenti. Pakai: python3 -I tambal_ops33.py <folder bp>. Dijalankan sesudah tambal_sisa.py (bentuk lama = bentuk sesudah tambal_penjaga)."""
import csv, os, sys
sys.path.insert(0, '/home/claude/mesin')
from rumus import parse

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
F = os.path.join(BP, 'registry-L3-OPS-33.csv')
P = 'L3.OPS33'
SKV, SKB = '(L1.0.SATU + L1.17.SKEN_VOL)', '(L1.0.SATU + L1.17.SKEN_BAHAN)'

GANTI = {
 f'{P}.KIRIM_KE_DAPUR': (
  f'JIKA(L1.0.SATU + L1.17.SKEN_VOL, L2.E2.BELI_UNIT[m: {P}.ASAL_BAHAN=INTERNAL] / {SKV}, L1.0.NOL)',
  f'JIKA(L1.0.SATU + L1.17.SKEN_VOL, JUMLAH_m(L2.E2.BELI_UNIT[m: {P}.PRODUK_ASAL=p]) / {SKV}, L1.0.NOL)',
  'Gudang engine persediaan melayani dapur engine BOM sebagai kanal transfer internal; kuantitas keluar gudang per produk sama '
  'dengan jumlah pembelian bahan dapur yang produk asalnya produk itu. Bahan tanpa produk asal tidak dikirim gudang. Pesanan dasar '
  'dibagi faktor skenario volume agar skenario volume tidak berlaku ganda'),
 f'{P}.HARGA_TRANSFER': (
  f'JIKA(L1.0.SATU + L1.17.SKEN_BAHAN, L2.E1.HPP_UNIT[p] / {SKB}, L1.0.NOL)',
  f'JIKA(L1.0.SATU + L1.17.SKEN_BAHAN, JUMLAH_p(L2.E1.HPP_UNIT[p: {P}.PRODUK_ASAL=p]) / {SKB}, L1.0.NOL)',
  'Harga dasar bahan dapur = biaya per unit gudang untuk produk asal bahan itu dibagi faktor skenario bahan; setelah dikali skenario '
  'bahan di engine BOM, harga beli sama dengan harga jual transfer gudang. Bahan tanpa produk asal tidak berharga transfer'),
}
BARU = dict(id=f'{P}.PRODUK_ASAL', lapis='3', bagian='3', label_id='Produk gudang asal bahan dapur',
            label_en='Stockroom product supplying a kitchen ingredient', satuan='teks', tipe='ASUMSI', arus_saldo='TEKS', rumus='',
            dimensi='m', langkah='OP-E1.1; OP-E2.2',
            catatan='Atribut anggota bahan engine BOM: nama anggota produk gudang engine persediaan yang memasok bahan itu. Isi hanya '
                    'untuk bahan yang asalnya transfer internal; tiap bahan paling banyak bersumber dari sebuah produk. Kosong berarti bahan tidak '
                    'dipasok gudang: tanpa kiriman gudang dan tanpa harga transfer')
SESUDAH = f'{P}.ASAL_BAHAN'


def main():
    rd = list(csv.DictReader(open(F, encoding='utf-8')))
    kol = list(rd[0].keys())
    ids = [r['id'] for r in rd]
    ubah = 0
    for r in rd:
        if r['id'] in GANTI:
            lama, baru, cat = GANTI[r['id']]
            if r['rumus'] == baru:
                assert r['catatan'] == cat, r['id']
                continue
            assert r['rumus'] == lama, f"{r['id']}: rumus tidak dikenal: {r['rumus']}"
            parse(baru)
            r['rumus'], r['catatan'] = baru, cat
            ubah += 1
    if BARU['id'] in ids:
        r = rd[ids.index(BARU['id'])]
        assert all(r[k] == v for k, v in BARU.items()), 'baris PRODUK_ASAL berbeda dari rancangan'
    else:
        assert SESUDAH in ids
        rd.insert(ids.index(SESUDAH) + 1, {k: BARU.get(k, '') for k in kol})
        ubah += 1
    with open(F, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=kol)
        w.writeheader()
        w.writerows(rd)
    print(f'tambal_ops33: {ubah} perubahan')


main()
