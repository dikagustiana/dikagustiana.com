# Membangkitkan KUNCI.md PRD-10 dari hitung.py (hitung tangan penyusun kunci): aritmetika ditulis di samping angkanya.
exec(open('/home/claude/skenario_prd10/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import sys
FOLDER_TULIS = sys.argv[1] if len(sys.argv) > 1 else OUT
def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s and s != '-0' else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-10: kebun dan pabrik pengolahan hasil perkebunan (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-10 dan `masukan/` yang sudah ditetapkan (tidak diubah), tanpa membaca rumus registry, mesin, '
  'atau berkas `tertutup/`. Pola lapis umum diambil dari hitung tangan PRD-01 yang sudah cocok penuh, lalu dibaca ulang per butir PRD-10. '
  'Semua angka rekaan. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan 2 desimal (ribuan titik, desimal koma), '
  'dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd10/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. '
  'Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah entitas perkebunan rekaan mengelola kebun dan pabrik pengolahan dalam satu badan usaha. **Kebun (E4)** punya lima kohort: '
  'blok karet belum menghasilkan (300 ha, disisip 20 ha di Februari), blok karet menghasilkan (1.200 ha, disadap; hasil turun Februari–Maret karena gugur daun), '
  'petak tebu tanaman pertama (120 ha ditanam Januari, belum ditebang), petak tebu keprasan (400 ha, ditebang 17%, 15%, dan 20% per bulan), '
  'dan blok kakao menghasilkan (250 ha). Hasil kebun (karet kering, tebu tebang, biji kakao basah) sebagian besar diserahkan ke pabrik sendiri '
  'pada harga pokok per kg, sisanya dijual ke pembeli luar. **Pabrik (E3)** mengolah karet remah (3 tahap), gula kristal (2 tahap, menghasilkan '
  'tetes serta ampas dan blotong), dan biji kakao kering (2 tahap), dari bahan kebun sendiri ditambah bahan petani (karet per kg kering dengan refaksi 3%, '
  'tebu rakyat dengan bagi hasil gula, kakao basah dengan refaksi 2%). Produk olahan dijual ke pembeli domestik dan pembeli ekspor.')
w()
w('Biaya SDM langsung, tidak langsung, staf, serta penyusutan aset bertujuan PABRIK dipikul bersama: 62% kebun, 38% pabrik (K-141). '
  'Upah naik 5% di Januari; inflasi 0,5% per bulan. Dryer karet baru dibangun Januari–Februari, siap Februari. Gudang penyangga disewa mulai Februari (PSAK 116). '
  'Truk angkut dijual Maret dengan rugi. THR dibayar Maret; dividen Rp3 miliar di Maret. Kas lebih di Januari melunasi rekening koran. Semua bulan BP, skenario L1.17 kosong.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], DAYS[t] - HK[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('### Kebun: kohort (K-118 .. K-122, K-128, K-134, K-135)')
tb(['Kohort', 'Hamparan', 'Kepadatan', 'Populasi awal', 'Biaya awal', 'Mati/bln', 'Porsi bulan', 'Produktif', 'Kapital', 'Umur awal', 'Umur ekonomis', 'HK/ha/th', 'Harga bibit'],
   [[h, HAMP[h], n(KEP[h]), f(S0('L2.E4.POP', ix(h=h)), 0), f(S0('L2.E4.BIO_BIAYA', ix(h=h)), 0), pc(V('L3.PRD10.MORT_POPULASI', ix(h=h))),
     n(V('L2.E4.PORSI_BULAN', ix(h=h))), n(V('L3.PRD10.PORSI_PRODUKTIF_BLOK', ix(h=h))), n(V('L3.PRD10.PORSI_KAPITAL_BLOK', ix(h=h))),
     n(S0('L2.E4.UMUR', ix(h=h))), n(V('L3.PRD10.UMUR_EKONOMIS', ix(h=h))), n(V('L3.PRD10.HK_HA_TAHUN', ix(h=h))), f(V('L3.PRD10.BIBIT_HARGA', ix(h=h)), 0)] for h in H4])
w('Tanam/sisip: 20 ha karet belum menghasilkan di Februari (× 500 pokok), 120 ha tebu tanaman pertama di Januari. Target hasil per pokok per hari: '
  'karet 0,0166 / 0,013 / 0,0136 × 0,55 kg kering; kakao 0,075 / 0,052 / 0,046 buah × 0,11 kg basah. Pertambahan biomassa tebu (kg/ha/hari): '
  'tanaman pertama 150 / 200 / 230, keprasan 110 / 100 / 90 (biomassa awal keprasan 82.000 kg/ha). Jam per HK 7.')
w()
tb(['Hamparan', 'Hanca', 'Populasi per hanca', 'Pekerja per hanca', 'Jam/orang/hari', 'Borongan rawat Rp/pop-hari', 'Premi Rp/kg'],
   [[s, n(V('L3.PRD10.JML_PLOT', ix(s=s))), n(V('L3.PRD10.POPULASI_PLOT', ix(s=s))), n(V('L3.PRD10.PEKERJA_PLOT', ix(s=s))),
     n(V('L2.E4.JAM_ORANG_HARI', ix(s=s))), n(V('L3.PRD10.BORONG_RAWAT', ix(s=s))), n(V('L3.PRD10.PREMI_KG', ix(s=s)))] for s in S4])
w('Utilisasi normal kebun 85%. Pupuk Rp9.500 (Maret Rp9.800), pestisida Rp90.000 per kg, hari stok 30; selisih pakai pupuk 2%. '
  'Harga jual luar: karet 20.500 / 20.800 / 21.000, tebu 600, kakao 23.000 per kg; potongan 1% untuk karet dan kakao di pembeli luar. '
  'Hari stok hasil: karet 3, tebu 0,5, kakao 0,5; susut 0,5%, 3%, 1%. Porsi kanal kebun diisi per bulan (dengan desimal panjang) dan dipakai apa adanya.')
w()
w('### Pabrik (K-10 .. K-38)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (kg)', 'Harga', 'Potongan mutu', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(f(VOL3[(p, c)][t], 0) for t in T), f(V('L3.PRD10.HARGA_OLAHAN', ix(p=p, c=c)), 0),
     pc(V('L3.PRD10.POTONGAN_MUTU', ix(p=p, c=c))), pc(V('L2.E3.KLAIM_PCT', ix(p=p, c=c))), pc(V('L2.E3.RETUR_PCT', ix(p=p, c=c)))]
    for p in P3 for c in C3 if any(VOL3[(p, c)][t] for t in T)])
tb(['Produk', 'Rute dan rendemen', 'Hari stok jadi', 'Susut gudang', 'Hari WIP', 'Luas'],
   [[p, ' → '.join(f'{s} ({pc(rend(p, s))})' for s in ROUTE[p]), n(V('L3.PRD10.DIO_JADI_L3', ix(p=p))), pc(V('L3.PRD10.SUSUT_GUDANG', ix(p=p))),
     n(V('L2.E3.HARI_WIP', ix(p=p))), n(V('L2.E3.LUAS_PRODUK', ix(p=p)))] for p in P3])
w('Porsi pabrik 0,38; utilisasi normal pabrik 80%; tarif jam harian Rp21.000 (tahap JAM: pengepresan dan kemas karet, fermentasi kakao). '
  'Pool dasar pabrik per bulan: listrik 120 jt, air 40 jt, pemeliharaan mesin 150 jt, bangunan 20 jt, rumah tangga 25 jt, mutu 30 jt, asuransi 25 jt; '
  'tarif per jam mesin: listrik 50.000, air 15.000, pemeliharaan mesin 40.000. Pool dasar kebun: listrik 25 jt, jalan 60 jt, hama 15 jt, '
  'rumah tangga 45 jt, laboratorium 12 jt, asuransi 20 jt; tarif per populasi-hari: listrik 0,02, hama 0,01.')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    nb = NB[t]; D = DAYS[t]; q = Q4[t]; hq = HQ[t]; cap = CAP[t]; x = R[t]; I = IINF[t]
    w(f'### 3.{ti(t) + 1} {nb} 2027 ({D} hari, {HK[t]} hari kerja)')
    w()
    w('**Kebun: populasi, populasi-hari, hasil (K-118a .. K-122)**')
    tb(['Kohort', 'Awal', 'Masuk', 'Mati', 'Tebang', 'Akhir', 'Populasi-hari', 'Umur', 'Bobot', 'Kg tebang', 'Hasil berulang (kg)'],
       [[h, f(q[h]['pop0']), f(q[h]['masuk']), f'{f(q[h]["avail"])} × {pc(q[h]["mort"])} = {f(q[h]["mati"])}', f(q[h]['tebang']), f(q[h]['akhir']),
         f'({f(q[h]["pop0"])} + {f(q[h]["masuk"] - q[h]["mati"] - q[h]["tebang"])} × {n(q[h]["pb"])}) × {D} = {f(q[h]["eh"])}',
         n(q[h]['umur'], 2), f(q[h]['bobot']), f(q[h]['panen_kg']), f(q[h]['hasil'])] for h in H4])
    tb(['Hamparan', 'Kapasitas pop-hari', 'Pop-hari terisi', 'Jam dibutuhkan', 'Jam tersedia', 'Jam kurang', 'Hasil rata per pop-hari', 'Tarif borongan + premi'],
       [[s, f(hq[s]['kap']), f(hq[s]['eh']), f(hq[s]['jo_need']), f'{f(hq[s]["pekerja"])} × {n(V("L2.E4.JAM_ORANG_HARI", ix(s=s)))} × {HK[t]} = {f(hq[s]["jo_avail"])}',
         f(hq[s]['kurang']), n(hq[s]['hasil_rata'], 8), n(hq[s]['tarif'], 6)] for s in S4])
    h_ = hq['_']
    w(f'Utilisasi rata-rata = {f(h_["eh_all"])} ÷ {f(h_["kap_all"])} = {pc(h_["util"])}; faktor serap kebun = min(1; {n(h_["util"])} ÷ {n(h_["kapn"])}) = {n(h_["fs"])}. '
      f'Upah harian dan borongan kebun = ({f(h_["kurang_tot"])} × {f(TARIF_JAM, 0)} + {f(h_["borong"])}) × {n(IUPAH[t])} = **{f(h_["upah"])}**.')
    w()
    w('**Pabrik: produksi, rute, jam (K-20 .. K-23)**')
    tb(['Produk', 'Stok awal', 'Jual', 'Target stok', 'Susut gudang', 'Produksi', 'Input produksi (kg masuk tahap 1)'],
       [[p, f(PR[t][p]['awal']), f(PR[t][p]['jual']), f'{f(PR[t][p]["nx"])} × {n(V("L3.PRD10.DIO_JADI_L3", ix(p=p)))} ÷ {D} = {f(PR[t][p]["target"])}',
         f(PR[t][p]['hapus']), f(PR[t][p]['prod']), f(PR[t][p]['input'])] for p in P3])
    tb(['Tahap', 'Kg masuk (semua produk)', 'Jam mesin', 'Jam tersedia', 'Utilisasi', 'Jam orang'],
       [[s, f(sum(PR[t][p]['uin'][s] for p in P3)), f(cap['jm_s'][s]), f(cap['avail'][s]), pc(cap['util'][s]), f(cap['jo_s'][s])] for s in S3])
    w(f'Tahap penentu: {cap["penentu"]} ({pc(cap["umax"])}); faktor serap pabrik = min(1; {n(cap["umax"])} ÷ {n(cap["kapn"])}) = {n(cap["fs"])}. '
      f'Upah harian pabrik = jam orang tahap JAM {f(sum(cap["jo_s"][s] for s in S3 if BASIS[s] == "JAM"))} × {f(TARIF_JAM, 0)} × {n(IUPAH[t])} = **{f(cap["harian"])}**.')
    w()
    w('**Biaya SDM (K-51 .. K-58)**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Upah harian/borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS'],
       [[k, f(SD[t][k]['dasar']), f(SD[t][k]['gaji']), f(SD[t][k]['upah_hb']), f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']),
         f(SD[t][k]['tot']), f(SD[t][k]['ug']), f(SD[t][k]['ub'])] for k in K])
    w(f'Penyusutan PABRIK (register + hak guna) = {f(PENY_PABRIK[t])}; bagian kebun × 0,62 = {f(PENY_PABRIK[t] * PB4)}, bagian pabrik × 0,38 = {f(PENY_PABRIK[t] * PB3)}.')
    w()
    w('**Kebun: bahan (K-124 .. K-127)**')
    tb(['Bahan', 'Stok awal', 'Pakai', 'Pakai bulan berikut', 'Target', 'Dibeli', 'Harga', 'Nilai beli', 'Rata-rata', 'Saldo akhir'],
       [[m, f(b['sq']), f(b['use']), f(b['use_n']), f(b['target']), f(b['beli']), f(b['h']), f(b['beli_rp']), f(b['avg']), f(b['ev'])]
        for m, b in BH4[t].items()])
    c4 = CO4[t]['_']
    w('**Kebun: pool overhead (K-129 .. K-132)**')
    tb(['Pool', 'Nilai pool (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Basis'],
       [[g, f(c4['pool'][g]), f(c4['var'][g]), f(c4['tet'][g]), f(c4['serap'][g]), BASIS4[g]] for g in G4])
    w(f'Bagian mengikuti kegiatan: listrik 0,02 × {f(h_["eh_all"])} × {n(I, 9)} = {f(c4["gerak"]["listrik dan air kebun"])}; '
      f'hama 0,01 × {f(h_["eh_all"])} × {n(I, 9)} = {f(c4["gerak"]["pengendalian hama dan limbah"])}. Beban kapasitas menganggur kebun = {f(c4["idle"])}. '
      f'Upah langsung kebun = SDM LANGSUNG {f(SD[t]["LANGSUNG"]["tot"])} × 0,62 = {f(c4["upahL"])}, dibagi menurut jam orang.')
    w()
    w('**Kebun: biaya kohort dan aset biologis (K-133 .. K-135)**')
    tb(['Kohort', 'Bahan', 'Upah langsung', 'Overhead', 'Biaya kohort', 'Dikapitalisasi', 'Bibit', 'Biaya tersedia', 'Biaya per populasi', 'Kematian', 'Ditebang', 'Porsi amortisasi', 'Amortisasi', 'Saldo akhir'],
       [[h, f(c['bahan']), f(c['upah']), f(c['ovh']), f(c['biaya']), f(c['kapital']), f(c['bibit']),
         f'{f(c["bio0"])} + {f(c["bibit"])} + {f(c["kapital"])} = {f(c["avail"])}', f'÷ {f(c["den"])} = {n(c["cpp"], 4)}',
         f(c['mati_rp']), f(c['tebang_rp']), f'{n(q[h]["prod_pct"])} × {D} ÷ {n(c["sisa_hari"], 2)}', f(c['amort']), f(c['bio1'])]
        for h, c in ((h, CO4[t][h]) for h in H4)])
    w('**Kebun: persediaan hasil dan pendapatan (K-136a, K-136b, K-110 .. K-113)**')
    tb(['Produk', 'Stok awal kg', 'Saldo awal', 'Hasil masuk kg', 'Biaya masuk', 'Harga pokok per kg', 'Target', 'Susut kg', 'Volume jual', 'Beban pokok', 'Saldo akhir'],
       [[p, f(hs['sq']), f(hs['sv']), f(hs['masuk_kg']), f(hs['masuk_rp']), f'({f(hs["sv"])} + {f(hs["masuk_rp"])}) ÷ ({f(hs["sq"])} + {f(hs["masuk_kg"])}) = {f(hs["hpp_kg"])}',
         f(hs['target']), f(hs['susut']), f(hs['jual']), f(hs['hpp']), f(hs['ev'])] for p, hs in HS[t].items()])
    tb(['Produk', 'Kanal', 'Kg', 'Harga', 'Kotor', 'Potongan', 'Neto'],
       [[p, c, f(r['v']), f(r['h']), f(r['kot']), f(r['pot']), f(r['neto'])] for (p, c), r in REV4[t].items()])
    w('**Pabrik: bahan (K-24 .. K-27)**')
    tb(['Bahan', 'Stok awal', 'Pakai', 'Target', 'Dibeli', 'Harga', 'Nilai beli', 'Rata-rata', 'Saldo akhir'],
       [[m, f(b['sq']), f(b['use']), f(b['target']), f(b['beli']), f(b['h']), f(b['beli_rp']), f(b['avg']), f(b['ev'])] for m, b in BH3[t].items()])
    w(f'Harga tebu rakyat = 0,66 × rendemen gula ({n(PR[t]["gula kristal"]["prod"] / PR[t]["gula kristal"]["input"], 6)}) × {f(V("L3.PRD10.HARGA_GULA_REF", "", t), 0)}; '
      f'karet petani = {f(V("L3.PRD10.HARGA_BASAH_KARET", "", t), 0)} ÷ 0,52 ÷ 0,97; kakao petani = {f(V("L3.PRD10.HARGA_BASAH_KAKAO", "", t), 0)} ÷ 0,98. '
      'Harga bahan kebun sendiri = harga pokok per kg hasil kebun bulan itu.')
    w()
    w('**Pabrik: produk ikutan (K-23a, K-23b, K-15)**')
    tb(['Jenis', 'Stok awal', 'Terbentuk', 'NRV', 'Nilai masuk', 'Target', 'Terjual', 'Rata-rata', 'Beban pokok', 'Pendapatan', 'Beban olah dan jual', 'Saldo akhir'],
       [[b, f(k['su']), f(k['bentuk']), f(k['nrv']), f(k['masuk']), f(k['target']), f(k['ju']), f(k['avg']), f(k['hpp']), f(k['pdpt']), f(k['olah']), f(k['ev'])]
        for b, k in IK[t].items()])
    c3 = CO3[t]['_']
    w('**Pabrik: pool overhead (K-29 .. K-32)**')
    tb(['Pool', 'Nilai pool (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
       [[g, f(c3['pool'][g]), f(c3['var'][g]), f(c3['tet'][g]), f(c3['serap'][g]), f(c3['gerak'].get(g, 0))] for g in G3])
    w(f'Beban kapasitas menganggur pabrik = jumlah tetap × (1 − {n(cap["fs"])}) = **{f(c3["idle"])}**. Upah langsung pabrik = {f(SD[t]["LANGSUNG"]["tot"])} × 0,38 = {f(c3["upahL"])}.')
    w()
    w('**Pabrik: biaya produksi dan barang jadi (K-33 .. K-35)**')
    tb(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead', 'Kredit ikutan', 'Biaya produksi', 'WIP awal → akhir', 'Biaya selesai', 'Biaya per kg', 'Beban pokok', 'Susut gudang', 'Saldo jadi'],
       [[p, f(c['bahan']), f(c['upah']), f(c['en']['tot']), f(c['ovh']), f(c['kredit']), f(c['biaya']), f'{f(c["wip0"])} → {f(c["wip1"])}', f(c['sel']),
         f'({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(PR[t][p]["awal"])} + {f(PR[t][p]["prod"])}) = {f(c["cpp"])}', f(c['hpp']), f(c['afk']), f(c['fg1'])]
        for p, c in ((p, CO3[t][p]) for p in P3)])
    tb(['Produk', 'Kanal', 'Kg', 'Kotor', 'Potongan mutu', 'Klaim', 'Retur', 'Neto'],
       [[p, c, f(r['v'], 0), f(r['kot']), f(r['pot']), f(r['kl']), f(r['ret']), f(r['neto'])] for (p, c), r in REV3[t].items() if r['v']])
    w('**Laba rugi (K-100, K-142)**')
    tb(['Pos', 'Aritmetika', 'Nilai'], [
        ['Pendapatan bersih', f'neto kanal {f(sum(x["neto_c"].values()))} + produk ikutan {f(x["pd_ik"])} − internal {f(x["internal"])}', f(x['pend'])],
        ['Beban pokok', f'pabrik ({f(x["hpp3_p"])} + susut gudang {f(x["afk"])} + menganggur {f(x["idle3"])} + ikutan {f(x["hpp_ik"])}) + kebun ({f(x["hpp4_p"])} + menganggur {f(x["idle4"])} + kematian {f(x["mati4"])} + susut {f(x["susut4"])}) − internal {f(x["internal"])}', f(x['hpp'])],
        ['Beban penjualan', f'kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} + olah ikutan {f(x["olah_ik"])}', f(x['bj'])],
        ['Beban umum', f'beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi dibayar di muka {f(PP[t]["amort"])}', f(x['bu'])],
        ['Lain-lain', f'laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(x["lain_in"])}', f(x['lain'])],
        ['Laba usaha', 'pendapatan − beban pokok − beban penjualan − beban umum + lain-lain', f(x['ebit'])],
        ['Penyusutan total', f'register {f(x["peny_reg"])} + hak guna {f(LS[t]["peny"])}', f(x['peny_tot'])],
        ['Beban keuangan', f'bunga pinjaman {f(sum(x["bunga_f"].values()))} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])}', f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])],
        ['PPh badan', f'max(0; {f(x["pkp"])}) × 22% = {f(x["pph_ytd"])} − PPh kumulatif bulan lalu', f(x['pph'])],
        ['Laba bersih', '', f(x['lb'])]])
    w('**Pajak, modal kerja, kas, neraca (K-80 .. K-103)**')
    tb(['Pos', 'Aritmetika', 'Nilai'], [
        ['PPN keluaran', f'(domestik {f(x["dasar_c"]["pembeli domestik"])} + pembeli luar {f(x["dasar_c"]["pembeli luar"])} + ikutan {f(x["pd_ik"])}) × 11%', f(x['ppn_k'])],
        ['Pembelian bersih', f'pabrik {f(x["beli3"])} + kebun {f(x["beli4"])} + bibit {f(x["bibit"])} − internal {f(x["internal"])}', f(x['beli_net'])],
        ['Dasar non-bahan', f'beban tunai {f(x["ga_tot"])} + overhead pabrik {f(x["ovh3"])} + energi {f(x["energi"])} + overhead kebun {f(x["ovh4"])} + kirim + promosi + listing + olah ikutan', f(x['dasar_lain'])],
        ['PPN masukan', f'({f(x["beli_net"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 35%', f(x['ppn_m'])],
        ['Saldo PPN', f'{f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setoran {f(x["setor"])}', f(x['ppn_akhir'])],
        ['Utang PPh', f'{f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])}', f(x['pph_akhir'])],
        ['Piutang', ' + '.join(f'{c} {f(x["piut"][c])}' for c in C_L1), f(sum(x['piut'].values()))],
        ['Utang usaha', f'{f(x["beli_net"])} × 1,0385 × 7 ÷ {D}', f(x['ub'])],
        ['Utang lain-lain', f'{f(x["dasar_lain"])} × 1,0385 × 20 ÷ {D}', f(x['ul'])],
        ['Akrual', f'({f(x["ga_tot"])} + {f(x["ovh_tunai"])}) × 5 ÷ {D}', f(x['akr'])],
        ['Persediaan', f'bahan pabrik {f(x["pers_b3"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])} + bahan kebun {f(x["pers_b4"])} + hasil kebun {f(x["pers_h"])}', f(x['pers'])],
        ['Aset biologis', '', f(x['bio'])],
        ['Aset modal kerja', 'piutang − cadangan + persediaan + aset biologis + dibayar di muka', f(x['mka'])],
        ['Liabilitas modal kerja', 'utang usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN', f(x['mkl'])],
        ['Arus kas operasi', f'{f(x["lb"])} + {f(x["peny_tot"])} − ({f(x["laba_lepas"])}) − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])})', f(x['op'])],
        ['Arus kas investasi', f'hasil jual {f(x["hasil"])} − capex {f(x["capex"])}', f(x['inv'])],
        ['Pendanaan sebelum rekening koran', f'− angsuran {f(sum(x["angs"].values()))} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])}', f(x['fin0'])],
        ['Rekening koran', f'kas sebelum revolver {f(x["kas_pre"])}, kas minimum 4.000.000.000', f(x['rv'])],
        ['Kas akhir', f'{f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin"])} (kas metode langsung {f(x["kas_langsung"])})', f(x['kas'])],
        ['Jumlah aset', f'kas + modal kerja + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])}', f(x['aset'])],
        ['Jumlah liabilitas', f'modal kerja + pinjaman {f(sum(x["pin"].values()))} + liabilitas sewa {f(x["liab_sewa"])}', f(x['liab'])],
        ['Ekuitas', f'modal + saldo laba {f(x["sl"])}', f(x['ek'])]])
w('## 4. Pemeriksaan identitas')
w()
bad = [(t, nm, v) for t, nm, v in periksa() if abs(v) > F(1, 10**12)]
w(f'{len(periksa())} butir diperiksa (neraca pembuka dan tb_awal, aset = liabilitas + ekuitas, kas tidak langsung = kas langsung, mutasi kas, '
  'kg keluar tahap terakhir = produksi, kredit ikutan = nilai masuk persediaan ikutan, pool habis teralokasi + menganggur di kedua engine, '
  'upah langsung habis terbagi, mutasi populasi, aset biologis, dan kg hasil kebun, transfer kuantitas dan harga kebun ke pabrik, '
  f'penjualan internal = pembelian bahan kebun sendiri). Selisih di atas 1e-12: {len(bad)}. Selisih transfer kuantitas berorde 1e-22 kg karena porsi kanal diisi 34 digit.')
if L[-1] != '': w()
w('## 5. Akun TB BIAYA_DISERAP (O.2, revisi 11)')
w()
w('Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. '
  'Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.')
w()
DSR = {t: {'E3 upah langsung (K-33)': sum(CO3[t][p]['upah'] for p in P3), 'E3 energi proses (K-28)': sum(CO3[t][p]['en']['tot'] for p in P3),
            'E3 overhead per produk (K-32)': sum(CO3[t][p]['ovh'] for p in P3),
            'E4 upah langsung (K-133)': sum(CO4[t][h]['upah'] for h in H4), 'E4 overhead per kohort (K-132)': sum(CO4[t][h]['ovh'] for h in H4)} for t in T}
IDL = {t: CO3[t]['_']['idle'] + CO4[t]['_']['idle'] for t in T}
def kum(fn, t): return sum(fn(u) for u in T if u <= t)
tb(['Komponen'] + [NB[t] for t in T],
   [[nm] + [f(DSR[t][nm], 2) for t in T] for nm in DSR[T[0]]]
   + [['Jumlah bulan itu'] + [f(sum(DSR[t].values()), 2) for t in T],
      ['**AKUN:BIAYA_DISERAP** (− kumulatif)'] + [f(-kum(lambda u: sum(DSR[u].values()), t), 2) for t in T],
      ['AKUN:IDLE (kumulatif)'] + [f(kum(lambda u: IDL[u], t), 2) for t in T],
      ['Laba bersih kumulatif'] + [f(kum(lambda u: R[u]['lb'], t), 2) for t in T],
      ['Jumlah akun laba rugi = − laba bersih kumulatif + IDLE'] + [f(kum(lambda u: IDL[u] - R[u]['lb'], t), 2) for t in T]])
w('Kontrol di `tulis.py` atas semua akun yang ditulis (presisi penuh, ditambah saldo laba dan OCI yang tidak ditulis sebagai baris `AKUN:`): jumlah akun neraca nol dan '
  'jumlah akun laba rugi sama dengan baris terakhir tabel, tiap bulan.')
w()
open(FOLDER_TULIS + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
