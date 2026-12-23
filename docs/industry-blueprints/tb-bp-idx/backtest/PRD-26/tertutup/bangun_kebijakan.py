"""Menyusun PRD-26/KEBIJAKAN.md dari:
- tertutup/KEBIJAKAN-dasar-PRD22.md (salinan KEBIJAKAN PRD-22 yang kuncinya cocok; lapis umum dan registry L1/E2/IF identik),
- tertutup/bagian_BE.md (B-E baru untuk E2 + lapis khusus PRD-26),
- tertutup/bagian_OP.md (O dan P baru),
ditambah penggantian kalimat lapis umum yang khusus PRD-22. Tiap penggantian harus kena tepat sekali."""
D = '/home/claude/backtest/PRD-26/'
t = open(D + 'tertutup/KEBIJAKAN-dasar-PRD22.md', encoding='utf-8').read()
be = open(D + 'tertutup/bagian_BE.md', encoding='utf-8').read().rstrip('\n') + '\n'
op = open(D + 'tertutup/bagian_OP.md', encoding='utf-8').read().rstrip('\n') + '\n'

# potong bagian B-E dan O-P
i_b = t.index('## B. Penjualan dan pendapatan')
i_f = t.index('## F. Beban penjualan')
t = t[:i_b] + be + '\n---\n\n' + t[i_f:]
i_o = t.index('## O. ')
t = t[:i_o] + op

GANTI = [
    ('# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-22 (pabrik komponen otomotif: komponen logam, ban baru, ban vulkanisir)',
     '# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-26 (percetakan offset: kemasan karton lipat, label dan stiker, cetak komersial dan buku)'),
    ('Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, shift tambahan, pool overhead dengan tarif kegiatan), lapis khusus PRD-22 (harga landed, BOM, harga jual terikat harga bahan, setup).',
     'Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, shift tambahan, pool overhead dengan tarif kegiatan), lapis khusus PRD-26 (up per lembar plano, plate per job, tinta per lembar, waste make-ready dan jalan, cetak ulang, jam make-ready, harga job dengan revisi ditagih, setup).'),
    ('Bagian B sampai E khusus engine E2 dan PRD-22. "Unit" berarti pcs; "jam" berarti jam mesin atau jam orang menurut konteks.',
     'Bagian B sampai E khusus engine E2 dan PRD-26. "Unit" berarti pcs hasil cetak (pcs setara untuk unit yang masih di proses); "jam" berarti jam mesin atau jam orang menurut konteks.'),
    ('satuan produk adalah pcs (komponen dan ban dihitung per buah); bahan memakai satuannya sendiri (kg, set, lembar, jasa per pcs). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga pesanan bahan, ongkos angkut, harga afal, dan tarif jasa adalah harga **tanpa PPN**.',
     'satuan produk adalah pcs hasil cetak; bahan memakai satuannya sendiri (lembar plano, lembar plate, kg tinta, m² film, satuan lem dan karton kemas, jasa per pcs). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga job, tarif revisi, harga bahan, harga afal, dan tarif jasa adalah harga **tanpa PPN**.'),
    ('- Tidak diindeks (nilai nominal bulan itu): premi konversi dan harga jual (K-10a), harga pesanan bahan dan ongkos angkut (K-26), harga bersih afal (K-15),',
     '- Tidak diindeks (nilai nominal bulan itu): harga job dan tarif revisi (K-10a), harga bahan (K-26), harga bersih afal (K-15),'),
    ('harga bahan (SKEN_BAHAN), yang lewat K-10a juga menaikkan harga daftar sebesar porsi diteruskan;',
     'harga bahan (SKEN_BAHAN), yang **tidak** mengubah harga job;'),
    ('(yang khusus kosong di PRD-22)', '(yang khusus kosong di PRD-26)'),
    ('Sewa gudang barang jadi bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).',
     'Sewa gudang kertas bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).'),
    ('PPN keluaran = dasar × tarif PPN. Kanal ekspor berporsi nol.',
     'PPN keluaran = dasar × tarif PPN. Di paket ini keempat kanal berporsi 1.'),
    ('Tidak ada penghasilan final di PRD-22 (nol).', 'Tidak ada penghasilan final di PRD-26 (nol).'),
    ('Piutang termasuk PPN (kanal ekspor tanpa PPN); penjualan afal tidak menimbulkan piutang.',
     'Piutang termasuk PPN sebesar porsi kena PPN kanal; penjualan afal tidak menimbulkan piutang.'),
    ('(Piutang dana talangan tidak dipakai di PRD-22;', '(Piutang dana talangan tidak dipakai di PRD-26;'),
]
for lama, baru in GANTI:
    n = t.count(lama)
    assert n == 1, (n, lama[:80])
    t = t.replace(lama, baru)
assert 'PRD-22' not in t and 'PRD22' not in t, [l for l in t.splitlines() if 'PRD-22' in l or 'PRD22' in l]
open(D + 'KEBIJAKAN.md', 'w', encoding='utf-8').write(t)
print('KEBIJAKAN.md ditulis,', t.count('\n'), 'baris;', len(GANTI), 'penggantian')
