# Membangkitkan backtest/PRD-80/KUNCI.md dari hitung.py (langkah hitung tangan per pos per bulan).
exec(open('/home/claude/skenario_prd80/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def f0(x): return fmt(x, 0)
def f2(x): return fmt(x, 2)
def f4(x): return fmt(x, 4)
def f6(x): return fmt(x, 6)
def pc(x): return fmt(F(x) * 100, 2) + '%'
L_ = []
def w(s=''): L_.append(s)
def tbl(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
TT = ' / '.join(T)

w('# KUNCI PRD-80: kompleks kilang dan pabrik pupuk rekaan (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-80, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, '
  '`AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), serta pola hitung lapis umum PRD-01. '
  'Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Hitungan memakai pecahan penuh (K-01); angka di dokumen ini dibulatkan untuk dibaca (ribuan titik, desimal koma), '
  'dan hanya `kunci.csv` (rupiah) serta `kunci_rinci.csv` (6 desimal) yang dibulatkan saat ditulis. '
  'Skrip: `/home/claude/skenario_prd80/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah kompleks rekaan berisi kilang dan pabrik pupuk. **Unit proses utama** (180 ton/jam) mengolah umpan gabungan menjadi tiga '
  'produk gabungan (produk ringan 30%, tengah 40%, berat 22%), dua produk ikutan (belerang dan gas sisa terjual), dan susut/suar bakar. '
  'Hasilnya lewat **blending dan tangki penerima** (rendemen 0,997). **Unit amonia dan urea** mengolah gas umpan (22 mmbtu per ton masuk) '
  'menjadi pupuk urea (rendemen 0,98). Kilang juga menjual **jasa olah** umpan milik pelanggan (Rp950.000 per ton). '
  'Produk tengah dan urea sebagian dijual ke **pemerintah penugasan** pada HET ditambah klaim subsidi yang dihitung dari biaya per ton bulan itu. '
  'Harga komersial mengikuti harga acuan USD. Februari ada **turnaround** 10 hari di ketiga unit: faktor operasi turun, '
  'katalis baru dipasang (Rp45 M), inspeksi besar dikapitalisasi (Rp60 M) dan inspeksi lama dihapus (Rp3 M), '
  'pengambilan gas di bawah volume minimum sehingga timbul pembayaran ambil-atau-bayar, dan sebagian overhead tetap tidak terserap. '
  'Tangki timbun baru siap Februari, gudang pupuk disewa mulai Februari, truk tangki dijual Maret, THR dibayar Maret, dividen Maret. '
  'Provisi pembongkaran bertambah tiap bulan dan ada realisasi pembongkaran Maret.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tbl(['Bulan', 'Hari', 'Kurs', 'Indeks inflasi', 'Indeks upah', 'Faktor operasi', 'Hari henti turnaround', 'Umpan jasa olah (ton)', 'Urea (ton)'],
    [[t, DAYS[t], f0(KURS[t]), f6(IINF[t]), f4(IUPAH[t]), f2(g('L3.PRD80.FAKTOR_OPERASI', t)), f0(g('L3.PRD80.HARI_HENTI_TA', t)),
      f0(g('L3.PRD80.TARGET_LAIN', t, p=JASA)), f0(g('L3.PRD80.TARGET_LAIN', t, p=UREA))] for t in T])
tbl(['Produk', 'Hasil %', 'Acuan USD (' + TT + ')', 'Premi USD', 'Penyesuaian', 'Potongan', 'Klaim mutu', 'Biaya olah lanjut', 'HET', 'Margin subsidi',
     'Hari stok (' + TT + ')', 'Susut tangki', 'Hari WIP', 'Kimia/ton', 'Olah ulang', 'Luas'],
    [[p, pc(HASIL[p]), ' / '.join(f0(g('L3.PRD80.HARGA_ACUAN_USD', t, p=p)) for t in T), f0(g('L3.PRD80.PREMI_USD', p=p)),
      pc(g('L3.PRD80.PENYESUAIAN_HARGA', p=p)), pc(g('L3.PRD80.DISKON_VOLUME', p=p)), pc(g('L3.PRD80.KLAIM_MUTU', p=p)),
      f0(g('L3.PRD80.BIAYA_LANJUT', p=p)), f0(g('L3.PRD80.HET', p=p)) if isi('L3.PRD80.HET', p=p) else 'kosong',
      pc(g('L3.PRD80.MARGIN_SUBSIDI', p=p)), ' / '.join(f0(g('L3.PRD80.DIO_PRODUK', t, p=p)) for t in T),
      pc(g('L3.PRD80.SUSUT_TANGKI', p=p)), f2(g('L3.PRD80.HARI_WIP_P', p=p)), f2(g('L3.PRD80.RESEP_KIMIA', p=p)),
      pc(g('L3.PRD80.REWORK_OFFSPEC', p=p)), f0(g('L2.E3.LUAS_PRODUK', p=p))] for p in P])
w('Porsi kanal: ringan dan berat 100% komersial; tengah 60% komersial / 40% pemerintah; urea 30% / 70%; jasa olah 100% pelanggan jasa olah. '
  'Koreksi verifikasi subsidi 2%. Ongkos distribusi: komersial Rp150.000, pemerintah Rp400.000 per ton. Tarif olah Rp950.000 per ton.')
w()
w('Unit: henti di luar turnaround 3% / 2% / 4%, 3 giliran × 8 jam × 1 lini, kapasitas 180 / 300 / 40 ton per jam. '
  'Jam mesin per ton masuk: unit utama 0,005555555556 × bobot unit utama; blending 0,003333333333; unit pupuk 0,025 (urea). '
  'Jam orang: 0,06 × bobot / 0,015 / 0,2. Kapasitas normal 85%.')
w()
w('Bahan: umpan olah = Rp250.000 + (acuan umpan ' + ' / '.join(f0(g('L3.PRD80.ACUAN_UMPAN_USD', t)) for t in T) +
  ' USD − 8 USD) × kurs, stok 15 hari; gas umpan 6,5 USD × kurs, tanpa stok; katalis dan bahan kimia Rp25.000, stok 45 hari. '
  'Energi: gas bakar 0,9 mmbtu dan listrik 35 kWh per ton masuk unit utama × bobot unit utama, gas bakar 5 mmbtu per ton masuk unit pupuk; '
  'gas bakar 6,5 USD × kurs bulan itu tanpa indeks; listrik Rp1.500/kWh × indeks inflasi.')
w()
w('Produk ikutan: belerang (0,3% / 0,6% / 1,5% dari ton masuk unit utama ringan/tengah/berat; harga 2,40 / 2,45 / 2,50 juta; biaya jual 8%; stok 20 hari), '
  'gas sisa terjual (3% untuk ketiganya; 3,8 juta; biaya jual 4%; tanpa stok).')
w()
w('Pool overhead dasar per bulan (× indeks inflasi): listrik 3 M, air 1,5 M, pemeliharaan mesin 4 M (+ turnaround dibebankan 9 M Februari), '
  'bangunan 0,8 M, limbah/emisi 1,2 M, mutu 1 M, asuransi 2,2 M. Tarif per jam mesin: listrik 1.200.000, air 250.000, pemeliharaan 900.000. '
  'Porsi variabel: SDM tidak langsung 10%, listrik 60%, air 50%, pemeliharaan mesin 50%, mutu 20%.')
w()
w('Aset kelolaan engine awal: katalis 40 M, turnaround 6 M (jumlah 46 M). Hak ambil-atau-bayar gas awal 2 M (aset operasi, terpisah). Volume minimum gas 16.000 mmbtu/hari × 90%; '
  '80% kekurangan masih dapat diambil. Umur katalis tersisa (ton umpan) ' + ' / '.join(f0(g('L3.PRD80.KAP_KATALIS', t)) for t in T) +
  '; bulan ke turnaround berikutnya 2 / 48 / 47; gas susulan diambil 5.000 / 0 / 30.000 dari sisa 20.000 / 190.000 / 185.000. '
  'Provisi pembongkaran awal 140 M; estimasi 600 M × 0,25; 240 bulan; akresi 0,5% per bulan; realisasi Maret 0,6 M.')
w()
w('SDM: jumlah orang LANGSUNG 76, TIDAK_LANGSUNG 30, STAF_PABRIK 25, JUAL 10, UMUM 30; upah naik 5% Januari; lembur LANGSUNG 10%, '
  'TIDAK_LANGSUNG 5%; THR Maret, bonus Desember; BPJS 4% (batas 12 jt), 3,7%, 0,24%, 0,3%, 2% (batas 10 jt). '
  'Aset tetap: peralatan kilang 2.400 M (akum 900 M, 300 bulan), tangki baru (belanja 20 M Januari dan 15 M Februari, 240 bulan), '
  'truk tangki 30 M (akum 12 M, 96 bulan, sisa 3 M, dijual Maret 15 M), peralatan kantor 6 M (akum 3 M, 36 bulan). '
  'Sewa gudang 1,5 M per bulan di muka, 24 bulan, 12% setahun. Pinjaman 1.500 M bunga 10%, angsuran 25 M; rekening koran 12%, plafon 800 M, kas minimum 200 M. '
  'PPN 11% (porsi masukan 90%), PPh 22%, koreksi fiskal 2 M, PPh 25 25 M per bulan.')
w()
w('## 3. Langkah hitung per bulan')
w()
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; e = EA[t]; hk = HAK[t]; rs = RSV[t]; pv = PVS[t]; D = DAYS[t]
    w(f'### {t}')
    w()
    w('**K-20 / K-10 kapasitas dan umpan.**')
    for s in S:
        h = CAPH[t][s]
        w(f'- {s}: henti {f6(h["henti"])}; jam tersedia = {HK[t]} × 3 × 8 × 1 × (1 − {f6(h["henti"])}) = {f4(h["avail"])}; kapasitas = {f2(h["kap"])} ton.')
    w(f'- Umpan gabungan diolah = {f2(CAPH[t][UTAMA]["kap"])} × {f2(g("L3.PRD80.FAKTOR_OPERASI", t))} − {f0(g("L3.PRD80.TARGET_LAIN", t, p=JASA))} = **{f4(UMPAN_OLAH[t])}** ton.')
    w()
    w('**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**')
    for p in P:
        w(f'- {p}: harga komersial = ({f2(g("L3.PRD80.HARGA_ACUAN_USD", t, p=p))} + {f2(g("L3.PRD80.PREMI_USD", p=p))}) × {f0(KURS[t])} × (1 + {f4(g("L3.PRD80.PENYESUAIAN_HARGA", p=p))}) = {f2(HKOM[(t, p)])}'
          + (f'; NRV = {f2(NRVSP[(t, p)])}; bobot = {f2(NRVSP[(t, p)])} ÷ {f2(rs["rata"])} = **{f6(BOBOT[(t, p)])}**' if GAB[p] else f'; bobot {f0(BOBOT[(t, p)])}'))
    w(f'- Rata-rata NRV tertimbang ton masuk unit (input produksi K-21, tabel berikut; sebelum olah ulang) = {f2(rs["nilai"])} ÷ {f4(rs["ton"])} = {f2(rs["rata"])}.')
    w()
    w('**K-10 / K-23 / K-21 volume jual, produksi, alur massa.**')
    tbl(['Produk', 'Jual', 'Stok awal', 'Target akhir', 'Dihapus', 'Produksi', 'Stok akhir', 'Masuk unit utama', 'Masuk blending', 'Masuk unit pupuk'],
        [[p, f4(r['jual']), f4(r['awal']), f4(r['target']), f4(r['hapus']), f4(r['prod']), f4(r['akhir']),
          f4(r['uin'][UTAMA]), f4(r['uin'][BLEND]), f4(r['uin'][PUPUK])] for p in P for r in [PR[t][p]]])
    w(f'Target = jual bulan berikut × hari stok ÷ {D}; dihapus = stok awal × susut; produksi = jual + target + dihapus − stok awal; '
      'masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir (joint 0,92 × 0,997; urea 0,98).')
    w()
    w('**K-22 / K-31 jam dan utilisasi.**')
    tbl(['Unit', 'Jam mesin', 'Jam orang', 'Jam tersedia', 'Utilisasi'],
        [[s, f4(cap['jm_s'][s]), f4(cap['jo_s'][s]), f4(cap['avail'][s]), f6(cap['util'][s])] for s in S])
    w(f'Utilisasi penentu {f6(cap["umax"])}; faktor serap = min(1; {f6(cap["umax"])} ÷ 0,85) = **{f6(cap["fs"])}**.')
    w()
    w('**K-23a / K-23b produk ikutan.**')
    for b in B:
        k = IK[t][b]
        w(f'- {b}: terbentuk {f4(k["bentuk"])} ton; NRV = {f0(k["harga"])} × (1 − {pc(k["pct"])}) = {f0(k["nrv"])}; nilai masuk {f2(k["masuk"])}; '
          f'target {f4(k["target"])}; terjual = max(0; {f4(k["su"])} + {f4(k["bentuk"])} − {f4(k["target"])}) = {f4(k["ju"])}; '
          f'rata-rata = ({f2(k["sv"])} + {f2(k["masuk"])}) ÷ ({f4(k["su"])} + {f4(k["bentuk"])}) = {f2(k["avg"])}; '
          f'HPP {f2(k["hpp"])}; pendapatan {f2(k["pdpt"])}; biaya jual {f2(k["bjual"])}; saldo akhir {f2(k["ev"])}.')
    w('Kredit per produk: ' + '; '.join(f'{p} {f2(KREDIT[t][p])}' for p in P) + '.')
    w()
    w('**K-24..K-27 bahan.**')
    tbl(['Bahan', 'Pakai', 'Target akhir', 'Stok awal', 'Beli', 'Harga', 'Beli Rp', 'Rata-rata', 'Pakai Rp', 'Saldo akhir Rp'],
        [[m, f4(h['use']), f4(h['target']), f4(h['sq']), f4(h['beli']), f2(h['h']), f2(h['beli_rp']), f4(h['avg']), f2(h['use_rp']), f2(h['ev'])]
         for m in M for h in [BH[t][m]]])
    w('Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.')
    w()
    w('**K-29..K-32 pool overhead.**')
    tbl(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
        [[g_, f2(c_['pool'][g_]), f2(c_['var'][g_]), f2(c_['tet'][g_]), f2(c_['serap'][g_]), f2(c_['gerak'].get(g_, 0))] for g_ in G])
    w(f'Bagian mengikuti kegiatan = tarif × jam mesin total {f4(cap["jm_tot"])} × {f6(IINF[t])}. Beban kapasitas menganggur = jumlah tetap − terserap = **{f2(c_["idle"])}**.')
    w()
    w('**K-28, K-33, K-34, K-35 biaya produk.**')
    tbl(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead', 'Kredit ikutan', 'Biaya produksi', 'WIP akhir', 'Biaya selesai', 'Biaya/ton', 'HPP', 'Susut', 'Saldo jadi'],
        [[p, f2(c['bahan']), f2(c['upah']), f2(c['en']['tot']), f2(c['ovh']), f2(c['kredit']), f2(c['biaya']), f2(c['wip1']), f2(c['sel']),
          f2(c['cpp']), f2(c['hpp']), f2(c['afk']), f2(c['fg1'])] for p in P for c in [CO[t][p]]])
    w(f'Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar {f0(c_["hgas"])} (tanpa indeks). Biaya konversi diserap (upah + energi + overhead, kelima produk) = {f2(x["serap_konv"])}.')
    w()
    w('**K-39 / K-39a / K-39b aset kelolaan engine, provisi, dan hak ambil-atau-bayar.**')
    w(f'- Ambil-atau-bayar: minimum = 16.000 × {D} × 0,9 = {f0(16000 * D * F("0.9"))}; gas diambil {f4(hk["gas_ambil"])}; kekurangan {f4(hk["kurang"])}; '
      f'bayar {f2(hk["bayar"])}; hangus {f2(hk["hangus"])}; pemakaian hak = ({f2(hk["top0"])} + {f2(hk["bayar"])} − {f2(hk["hangus"])}) × {f0(g("L3.PRD80.PAKAI_SUSULAN", t))} ÷ {f0(g("L3.PRD80.SISA_SUSULAN", t))} = {f2(hk["pakai_hak"])}; beban hak {f2(hk["beban"])}; saldo hak **{f2(hk["top1"])}**.')
    w(f'- Katalis: ({f2(e["kat0"])} + {f2(e["pasang"])}) × {f4(UMPAN_OLAH[t])} ÷ {f0(g("L3.PRD80.KAP_KATALIS", t))} = {f2(e["am_kat"])}; saldo {f2(e["kat1"])}.')
    w(f'- Turnaround: ({f2(e["ta0"])} + {f2(e["kap"])}) ÷ {f0(g("L3.PRD80.SISA_BULAN_TA", t))} = {f2(e["am_ta"])}; dihapus {f2(e["hapus"])}; saldo {f2(e["ta1"])}.')
    w(f'- Belanja {f2(e["belanja"])}; beban (deplesi total) {f2(e["beban"])}; saldo aset engine {f2(e["ea0"])} + {f2(e["belanja"])} − {f2(e["beban"])} = **{f2(e["ea1"])}**.')
    w(f'- Provisi: penambahan = max(0; 150.000.000.000 − {f2(pv["awal"])}) ÷ 240 = {f2(pv["tambah"])}; akresi = {f2(pv["awal"])} × 0,5% = {f2(pv["akresi"])}; '
      f'realisasi {f2(pv["real"])}; saldo **{f2(pv["akhir"])}**.')
    w()
    w('**K-12..K-16 pendapatan.**')
    tbl(['Produk', 'Kanal', 'Volume', 'Harga', 'Kotor', 'Potongan', 'Klaim', 'Neto'],
        [[p, c, f4(v['v']), f2(v['h']), f2(v['kot']), f2(v['pot']), f2(v['kl']), f2(v['neto'])]
         for p in P for c in C for v in [x['rev'][(p, c)]] if v['v'] != 0])
    w('Klaim subsidi per ton: ' + '; '.join(f'{p} = max(0; {f2(CO[t][p]["cpp"])} × (1 + {pc(g("L3.PRD80.MARGIN_SUBSIDI", p=p))}) − {f0(g("L3.PRD80.HET", p=p))}) = {f2(SUB[t][p])}'
                                           for p in P if isi('L3.PRD80.HET', p=p)) + '.')
    w(f'Pendapatan bersih = neto {f2(sum(x["neto_c"].values()))} + produk ikutan {f2(x["pd_ik"])} = **{f2(x["pend"])}**.')
    w()
    w('**K-37 beban pokok.** HPP produk {0} + kapasitas menganggur {1} + susut {2} + HPP ikutan {3} + beban aset engine {4} + penambahan provisi {5} + beban hak ambil-atau-bayar {6} = **{7}**.'.format(
        f2(x['hpp_p']), f2(x['idle']), f2(x['afk']), f2(x['hpp_ik']), f2(x['depl']), f2(x['bprov']), f2(x['bhak']), f2(x['hpp'])))
    w()
    w('**K-44 beban penjualan.** Promosi {0} + SDM JUAL {1} + penyusutan JUAL {2} + kerugian piutang {3} (cadangan {4} − {5}) + distribusi {6} + biaya jual ikutan {7} = **{8}**.'.format(
        f2(x['promosi']), f2(SD[t]['JUAL']['tot']), f2(x['peny_jual']), f2(x['bck']), f2(sum(x['ckpn'].values())), f2(x['ckpn0']),
        f2(x['dist']), f2(x['bjual_ik']), f2(x['bj'])))
    w()
    w('**K-45 beban umum.** Beban tunai {0} + SDM UMUM {1} + penyusutan UMUM {2} + imbalan kerja {3} + amortisasi dibayar di muka {4} = **{5}**.'.format(
        f2(x['ga_tot']), f2(SD[t]['UMUM']['tot']), f2(x['peny_umum']), f2(x['imbal']), f2(PP[t]['amort']), f2(x['bu'])))
    w()
    w('**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan {0} + input {1} = {2}. Laba usaha {3}. '
      'Keuangan = bunga pinjaman {4} + rekening koran {5} + bunga sewa {6} + akresi {7} − pendapatan bunga {8} = {9}. Laba sebelum pajak {10}.'.format(
          f2(x['laba_lepas']), f2(x['lain_in']), f2(x['lain']), f2(x['ebit']), f2(x['bunga_ki']), f2(x['bunga_rk']), f2(LS[t]['bunga']),
          f2(x['akresi']), f2(x['pdpt_bunga']), f2(x['keu']), f2(x['lsp'])))
    w()
    w('**K-83 PPh.** Penghasilan kena pajak kumulatif {0}; PPh tahun berjalan {1}; beban bulan ini {2}; laba bersih **{3}**. Utang PPh = {4} + {2} − {5} = **{6}**.'.format(
        f2(x['pkp']), f2(x['pph_ytd']), f2(x['pph']), f2(x['lb']), f2(x['pph_awal']), f2(x['pph25']), f2(x['pph_akhir'])))
    w()
    w('**K-80..K-82 PPN.** Keluaran = ({0} + {1}) × 11% = {2}. Dasar masukan = bahan {3} + non-bahan {4} + capex {5} + belanja engine {6} + ambil-atau-bayar {11}; '
      'PPN masukan × 11% × 90% = {7}. Setoran {8}. Saldo = {9} + {2} − {7} − {8} = **{10}**.'.format(
          f2(sum(x['neto_c'].values())), f2(x['pd_ik']), f2(x['ppn_k']), f2(x['beli_b']), f2(x['dasar_lain']), f2(x['capex']),
          f2(x['belanja']), f2(x['ppn_m']), f2(x['setor']), f2(x['ppn_awal']), f2(x['ppn_akhir']), f2(x['bayar_hak'])))
    w(f'Dasar non-bahan = beban umum tunai {f2(x["ga_tot"])} + pool tunai 4–10 {f2(x["pool_tunai"])} + energi {f2(x["energi"])} + promosi {f2(x["promosi"])} + beban penjualan khusus engine {f2(x["jual_khusus"])}.')
    w()
    w('**K-90..K-96 modal kerja.**')
    w('- Piutang: ' + '; '.join(f'{c} {f2(x["neto_c"][c])} × 1,11 × {f0(g("L1.14.DSO", c=c))} ÷ {D} = {f2(x["piut"][c])}' for c in C) + '.')
    w(f'- Utang bahan {f2(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f2(x["ub"])}; utang lain {f2(x["dasar_lain"])} × 1,099 × 30 ÷ {D} = {f2(x["ul"])}; '
      f'akrual ({f2(x["ga_tot"])} + {f2(x["pool_tunai"])} + {f2(x["energi"])}) × 5 ÷ {D} = {f2(x["akr"])}.')
    w(f'- THR {f2(x["thr"])}, bonus {f2(x["bon"])}, utang gaji {f2(x["ug"])}, utang BPJS {f2(x["ubp"])}, imbalan kerja {f2(x["imb"])}, provisi engine {f2(x["prov_eng"])}.')
    w(f'- Persediaan: bahan {f2(x["pers_b"])} + WIP {f2(x["pers_w"])} + jadi {f2(x["pers_j"])} + ikutan {f2(x["pers_i"])}; dibayar di muka {f2(x["prepaid"])}; hak ambil-atau-bayar {f2(x["hak1"])}.')
    w(f'- Aset modal kerja **{f2(x["mka"])}**; liabilitas modal kerja (termasuk PPN {f2(x["ppn_akhir"])} dan PPh {f2(x["pph_akhir"])} bertanda) **{f2(x["mkl"])}**.')
    w()
    w('**K-103 arus kas.** Operasi = laba bersih {0} + penyusutan total {1} − laba pelepasan {2} − kenaikan aset MK {3} + kenaikan liabilitas MK {4} = **{5}**. '
      'Investasi = hasil jual {6} − capex {7} − belanja engine {8} = **{9}**. Pendanaan = −angsuran {10} − pokok sewa {11} − dividen {12} + rekening koran {13} = **{14}**. '
      'Kas akhir = {15} + {16} = **{17}** (metode langsung: {18}).'.format(
          f2(x['lb']), f2(x['peny_tot']), f2(x['laba_lepas']), f2(x['mka'] - x['mka0']), f2(x['mkl'] - x['mkl0']), f2(x['op']),
          f2(x['hasil']), f2(x['capex']), f2(x['belanja']), f2(x['inv']), f2(x['angs']), f2(LS[t]['pokok']), f2(x['dividen']),
          f2(x['rv']), f2(x['fin']), f2(x['kas0']), f2(x['op'] + x['inv'] + x['fin']), f2(x['kas']), f2(x['kas_langsung'])))
    w()
    w('**K-102 neraca.** Aset = kas {0} + MK {1} + aset tetap neto {2} + AdP {3} + hak guna {4} + aset engine {5} = **{6}**. '
      'Liabilitas = MK {7} + pinjaman {8} + rekening koran {9} + sewa {10} = {11}; ekuitas = modal {12} + saldo laba {13} = {14}; jumlah **{15}**.'.format(
          f2(x['kas']), f2(x['mka']), f2(x['fa_h'] - x['fa_ak']), f2(x['adp']), f2(x['rou']), f2(x['ea1']), f2(x['aset']),
          f2(x['mkl']), f2(x['ki']), f2(x['rk']), f2(x['liab_sewa']), f2(x['liab']), f2(x['modal']), f2(x['sl']), f2(x['ek']),
          f2(x['liab'] + x['ek'])))
    w()

w('## 4. Ringkasan pos laporan (rupiah, dibulatkan)')
w()
rows = list(csv.reader(open(OUT + '/kunci.csv', encoding='utf-8')))[1:]
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
val = {(r[0], r[1]): int(r[2]) for r in rows}
tbl(['Pos', 'Label'] + T, [[pid, lab[pid]] + [f0(val[(pid, t)]) for t in T] for pid in lab])
w('Akun TB yang baru atau berganti isi di revisi 11 (O.2):')
w()
tbl(['Akun'] + T, [[a_] + [f0(val[('AKUN:' + a_, t)]) for t in T]
                   for a_ in ('BIAYA_DISERAP', 'K3_BEBAN_HAK_BAHAN', 'K3_HAK_BAHAN', 'K3_DEPLESI', 'K3_ASET_ENGINE', 'IDLE')])
w('Kontrol TB: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE, di ketiga bulan.')
w()
w('Baris `AKUN:` (saldo akun TB; akun laba rugi kumulatif sejak Januari; debit positif) ada di `kunci.csv`.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L_) + '\n')
print('KUNCI.md', len(L_), 'baris')
