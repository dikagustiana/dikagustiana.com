# Membangkitkan KUNCI.md PRD-57 dari hitung.py (hitung tangan penyusun): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd57/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()

w('# KUNCI PRD-57: operator blok hulu minyak dan gas (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-57 dan `masukan/` yang sudah ditetapkan (tidak diubah), memakai `KONTRAK.md`, `DAFTAR-INPUT.csv`, '
  '`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan pola lapis umum PRD-01. Tidak ada rumus registry, skrip mesin, '
  'atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd57/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah perusahaan rekaan menjadi operator satu blok hulu dengan hak partisipasi 60%; mitra memegang 40% dan membayar 85% bagiannya lewat cash call, '
  'sisanya ditalangi operator. Blok menghasilkan **minyak mentah** (bbl) dan **gas bumi** (mmbtu). Produksi lapangan turun alami (minyak 1,5% dan gas 1% per bulan), '
  'ditambah sumur baru dan workover (minyak Februari dan Maret, gas Maret). Wilayah kerja memakai dua skema sekaligus: 70% bagi hasil biaya pulih dan 30% gross split. '
  'Hak kontraktor dijual lewat tiga jalur: pembeli minyak mentah, pembeli gas pipa (kontrak ambil-atau-bayar), dan kargo LNG. Lifting menyimpang dari hak '
  '(over dan underlifting), dan selisihnya dicatat sebagai aset atau liabilitas kontrak. Minyak disimpan di tangki (12 hari), gas tidak. '
  'Fasilitas dua tahap (angkat sumur dan pemisahan; pengolahan fasilitas dan titik serah) dengan perawatan besar di Februari. '
  'Belanja aset minyak dan gas tiap bulan (eksplorasi, sumur pengembangan, fasilitas, perawatan yang dikapitalisasi); satu sumur eksplorasi kering dihapus Februari, '
  'dan di Maret aset eksplorasi serta sumur sukses dipindah ke aset yang dideplesi. Provisi pembongkaran ditambah per boe dan berakresi 0,6% per bulan. '
  'Lapis umum: kantor pusat disewa mulai Februari (PSAK 116), perangkat lunak reservoir siap pakai Februari, kendaraan kantor dijual Maret, THR dibayar Maret, '
  'dividen Rp40 M di Maret sehingga rekening koran ditarik. Minyak dan gas bukan objek PPN dan PPN masukan tidak dikreditkan (porsi 0).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Indeks inflasi', 'Indeks upah', 'Kurs'],
   [[t, DAYS[t], 0, n(IINF[t], 9), n(IUPAH[t]), f(KURS[t], 0)] for t in T])
tb(['Produk', 'Laju awal/hari', 'Turun/bln', 'Tambah laju Jan/Feb/Mar', 'Satuan per boe', 'Harga acuan USD Jan/Feb/Mar', 'Eskalasi/bln', 'Harga domestik USD',
    'Porsi biaya pulih', 'Gross split dasar + komponen', 'Royalti + pungutan'],
   [[p, f(g('L3.PRD57.LAJU_AWAL', ix(p=p)), 0), pc(g('L3.PRD57.TURUN_BULANAN', ix(p=p))),
     ' / '.join(f(g('L3.PRD57.TAMBAH_LAJU', ix(p=p), t), 0) for t in T), n(g('L3.PRD57.KONV_BOE', ix(p=p))),
     ' / '.join(n(g('L3.PRD57.HARGA_REF_USD', ix(p=p), t)) for t in T), pc(g('L3.PRD57.ESK_HARGA', ix(p=p))),
     n(g('L3.PRD57.HARGA_DOMESTIK_USD', ix(p=p))), pc(g('L3.PRD57.ALOK_PULIH', ix(p=p))),
     pc(g('L3.PRD57.BAGIAN_DASAR_GS', ix(p=p))) + ' + ' + pc(g('L3.PRD57.KOMPONEN_GS', ix(p=p))),
     pc(g('L3.PRD57.TARIF_ROYALTI', ix(p=p))) + ' + ' + pc(g('L3.PRD57.TARIF_PUNGUTAN', ix(p=p)))] for p in P])
w(f'Hak partisipasi {pc(HP[T[0]])}; tahap pertama {pc(g("L3.PRD57.FTP_PCT"))}; batas pemulihan {pc(g("L3.PRD57.BATAS_PULIH_PCT"))}; bagian kontraktor tahap pertama dan ekuitas '
  f'{pc(g("L3.PRD57.BAGIAN_KONTR_FTP"))}; bobot gross split {pc(g("L3.PRD57.BOBOT_GS"))}; porsi DMO 25%; rezim non-bagi-hasil 30%; biaya dapat dipulihkan '
  + ' / '.join(f(g('L3.PRD57.BIAYA_PULIH_RP', '', t), 0) for t in T) + '.')
w()
tb(['Produk', 'Jalur', 'Porsi hak', 'Premi', 'Penyimpangan lifting Jan/Feb/Mar'],
   [[p, c, pc(PB[T[0]]['_rev'][(p, c)]['share']), pc(PB[T[0]]['_rev'][(p, c)]['premi']),
     ' / '.join(pc(g('L3.PRD57.DEV_LIFT', ix(c=c), t)) for t in T)] for p in P for c in C if PB[T[0]]['_rev'][(p, c)]['share']])
w('Hari piutang: pembeli minyak mentah dan gas pipa 30, kargo LNG 15; cadangan kerugian 0,5% / 0,5% / 0,2%. Hari bayar royalti 30; hari tagih mitra 30.')
w()
tb(['Produk', 'Tahap', 'Rendemen', 'Jam fasilitas/satuan masuk', 'Jam orang/satuan masuk'],
   [[p, s, n(REND[(p, s)]), n(JM[(p, s)]), n(JO[(p, s)])] for p in P for s in S])
w('Fasilitas: 1 jalur, 3 giliran × 8 jam, henti tahap angkat 4%, tahap fasilitas 5% / 12% / 5%; utilisasi normal 85%. '
  'Bahan kimia 45.000 per satuan (0,8 dan 0,02 per satuan produksi; stok 30 hari, awal 25.000 satuan senilai Rp1,1 M); jasa angkat 90.000 (1 dan 0,17; tanpa stok). '
  'Energi: listrik 12 dan 0,6 kWh per satuan masuk tahap angkat × Rp1.500; gas bakar 0,08 dan 0,015 per satuan masuk tahap fasilitas × Rp100.000 (× indeks inflasi). '
  'Stok tangki minyak awal 28.000 bbl senilai Rp9,24 M; WIP minyak awal Rp300 jt (1 hari).')
w()
w('Pool dasar per bulan (× indeks inflasi): listrik fasilitas Rp600 jt, air Rp80 jt, perawatan besar dibebankan 60% × (1,5 / 4 / 2 M), pemeliharaan bangunan Rp60 jt, '
  'keamanan dan kamp Rp900 jt, uji sumur dan meter Rp300 jt, asuransi aset Rp500 jt. Tarif per jam fasilitas: listrik 400.000, air 30.000, pemeliharaan mesin 500.000. '
  'Porsi variabel: SDM tidak langsung 10%, listrik 60%, air 50%, pemeliharaan mesin 50%, mutu 20%. Luas: minyak 6, gas 4.')
w()
w('Aset minyak dan gas awal Rp1.455 M (eksplorasi 25 M, dalam penyelesaian 30 M, dideplesi 1.400 M); provisi pembongkaran awal Rp128 M; '
  'estimasi pembongkaran 420 M × faktor nilai kini 0,333333333333; akresi 0,6%/bln; realisasi Februari 1,5 M. Tarif rig Rp450 jt/hari.')
w()
tb(['Bulan', 'Eksplorasi', 'Hari bor + NPT', 'Jasa & material sumur', 'Fasilitas', 'Perawatan total', 'Hapus sumur', 'Pindah E&E', 'Pindah AdP',
    'Cadangan dikembangkan awal (boe)'],
   [[t, f(EG[t]['eksp'], 0), f'{n(g("L3.PRD57.HARI_BOR", "", t))} + {n(g("L3.PRD57.HARI_NPT", "", t))}', f(g('L3.PRD57.JASA_MATERIAL_SUMUR', '', t), 0),
     f(EG[t]['fasil'], 0), f(CO[t]['_']['perawatan'], 0), f(EG[t]['hapus'], 0), f(EG[t]['p_ee'], 0), f(EG[t]['p_aid'], 0),
     ' + '.join(f(g('L3.PRD57.CAD_DEV_AWAL', ix(p=p), t), 0) for p in P) + f' = {f(EG[t]["cad"], 0)}'] for t in T])
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur'],
   [[k, n(SD[T[0]][k]['hc']), f(g('L1.9.GAJI_POKOK', ix(k=k)), 0) + ' + ' + f(g('L1.9.TUNJANGAN', ix(k=k)), 0), pc(g('L1.9.LEMBUR_PCT', ix(k=k)))] for k in K])
w('THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Hari gaji belum dibayar 5, BPJS 10, akrual 5, utang bahan dan utang lain 30. Imbalan kerja Rp60 jt/bln; pesangon Februari Rp80 jt. '
  'Beban umum dasar: sewa kantor 60 jt, jasa profesional 400 jt, ATK 15 jt; promosi 20 jt. Kredit investasi Rp40 M (12%, angsuran 2 M/bln); '
  'rekening koran plafon 50 M (15%), kas minimum 20 M. PPh 40%, koreksi fiskal 500 jt/bln, PPh 25 Rp6 M/bln. Pendapatan bunga 150 jt/bln; lain-lain Februari 50 jt. '
  'Uang muka pelanggan gas pipa dan kas dibatasi diisi apa adanya (cocok dengan saldo ambil-atau-bayar model dan 50% provisi; diperiksa ulang oleh penyusun, selisih 0).')
w()

w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    nb = NB[t]; D = DAYS[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; eg = EG[t]; I = IINF[t]
    w(); w(f'### 3.{i+1} {nb} 2027 ({D} hari)'); w()
    w('**B. Produksi, hak, lifting (K-10..K-12)**'); w()
    for p in P:
        b = PB[t][p]
        w(f'- {p}: indeks turun {n(b["itn"], 9)}; produksi lapangan = ({f(b["laju"],0)} × {n(b["itn"], 9)} + {f(b["tamb"],0)}) × {D} = {f(b["lap"], 4)}; '
          f'bagian entitas × {n(HP[t])} = **{f(b["ent"], 4)}** (PRODUKSI_ENT); boe = ÷ {n(b["konv"])} = **{f(b["boe"], 4)}**.')
        w(f'  - harga acuan Rp = {n(b["usd"])} × {n(b["ies"], 9)} × {f(KURS[t],0)} = {f(b["href_rp"], 4)}; tahap pertama = 10% × ent = {f(b["ftp"], 4)}; '
          f'pemulihan = min({f(g("L3.PRD57.BIAYA_PULIH_RP","",t),0)} × {n(g("L3.PRD57.ALOK_PULIH", ix(p=p)))} ÷ {f(b["href_rp"],4)} = {f(b["a_pulih"],4)}; '
          f'90% × (ent − FTP) = {f(b["b_pulih"],4)}) = **{f(b["pulih"],4)}**; ekuitas = {f(b["ekui"],4)}.')
        w(f'  - hak bagi hasil = {f(b["pulih"],4)} + 30% × {f(b["ftp"],4)} + 30% × {f(b["ekui"],4)} = {f(b["hak_bh"],4)}; hak gross split = '
          f'{pc(g("L3.PRD57.BAGIAN_DASAR_GS", ix(p=p)) + g("L3.PRD57.KOMPONEN_GS", ix(p=p)))} × ent = {f(b["hak_gs"],4)}; '
          f'**hak = 0,7 × {f(b["hak_bh"],4)} + 0,3 × {f(b["hak_gs"],4)} = {f(b["hak"],4)}** ({pc(b["hak"]/b["ent"])} dari ent).')
        w(f'  - DMO = 25% × max(0; 1 − {n(b["dom"])} ÷ ({n(b["usd"])} × {n(b["ies"],9)})) = **{pc(b["dmo"])}**.')
    w()
    tb(['Produk', 'Jalur', 'Harga realisasi', 'Lifting = hak × porsi × (1+dev)', 'Kotor', 'Klaim DMO', 'Neto', 'Nilai hak'],
       [[p, c, f(v['hreal'], 4), f'{f(PB[t][p]["hak"],2)} × {n(v["share"])} × {n(1+v["dev"])} = {f(v["lift"], 4)}', f(v['kot']), f(v['kl']), f(v['neto']), f(v['vhak'])]
        for (p, c), v in PB[t]['_rev'].items() if v['share']])
    tb(['Jalur', 'Neto', 'Nilai hak', 'Penyesuaian = hak − neto', 'Posisi = aset0 − liab0 + penyesuaian', 'Aset kontrak', 'Liab kontrak'],
       [[c, f(k['neto']), f(k['vhak']), f(k['adj']), f'{f(k["ak0"])} − {f(k["lk0"])} + {f(k["adj"])} = {f(k["pos"])}', f(k['ak']), f(k['lk'])]
        for c, k in KT[t].items()])
    w(f'Pendapatan bersih = jumlah nilai hak = **{f(x["pend"])}**.')
    w(f'Royalti = Σ (tarif royalti + pungutan) × 30% × hak × harga acuan Rp = ' +
      ' + '.join(f'{f(v)} ({p})' for p, v in ROY[t]['per_p'].items()) + f' = **{f(ROY[t]["beban"])}**; utang royalti = × 30 ÷ {D} = {f(ROY[t]["akhir"])}; '
      f'setor = {f(ROY[t]["awal"])} + {f(ROY[t]["beban"])} − {f(ROY[t]["akhir"])} = {f(ROY[t]["bayar"])}.')
    w()
    w('**C. Rencana produksi engine, jam, utilisasi (K-20..K-23)**'); w()
    for p in P:
        r = PR[t][p]
        w(f'- {p}: lifting {f(r["jual"],4)}; target stok = lifting bulan berikut {f(r["nxt"],4)} × {n(r["dio"])} ÷ {D} = {f(r["target"],4)}; '
          f'produksi engine = max(0; {f(r["jual"],4)} + {f(r["target"],4)} − {f(r["awal"],4)}) = **{f(r["prod"],4)}**; stok akhir {f(r["akhir"],4)}; '
          f'satuan masuk tahap: ' + ', '.join(f'{s} {f(r["uin"][s],4)}' for s in S) + '.')
    w()
    tb(['Tahap', 'Jam tersedia', 'Jam fasilitas', 'Utilisasi', 'Jam orang'],
       [[s, f'{HK[t]} × 24 × (1 − {pc(g("L3.PRD57.HENTI_FAS", ix(s=s), t))}) = {f(cap["avail"][s], 4)}', f(cap['jm_s'][s], 4), pc(cap['util'][s]), f(cap['jo_s'][s], 4)] for s in S])
    w(f'Utilisasi penentu {pc(cap["umax"])}; faktor serap = min(1; {pc(cap["umax"])} ÷ 85%) = **{n(cap["fs"], 9)}**. '
      f'Jam fasilitas per produk: ' + ', '.join(f'{p} {f(cap["jm_p"][p],4)}' for p in P) + '; jam orang per produk: ' + ', '.join(f'{p} {f(cap["jo_p"][p],4)}' for p in P) + '.')
    w()
    w('**D. Bahan dan energi (K-24..K-28)**'); w()
    tb(['Bahan', 'Pemakaian', 'Target stok', 'Stok awal', 'Beli (satuan)', 'Beli Rp', 'Harga rata-rata', 'Saldo akhir Rp'],
       [[m, f(h['use'], 4), f(h['target'], 4), f(h['sq'], 4), f(h['beli'], 4), f(h['beli_rp']), f(h['avg'], 4), f(h['ev'])] for m, h in BH[t].items()])
    for p in P:
        w(f'- energi {p}: ' + ' + '.join(f'{s}/{j}: {f(PR[t][p]["uin"][s],4)} × {n(EN_CELL[(p,s,j)])} × {f(harga_energi(j,t),0)} × {n(I,9)} = {f(v)}'
                                         for (s, j), v in CO[t][p]['en']['rinci'].items()) + f' = **{f(CO[t][p]["en"]["tot"])}**.')
    w()
    w('**E. SDM, pool, biaya produksi (K-29..K-35, K-51..K-58)**'); w()
    tb(['Kelompok', 'Dasar upah', 'Gaji (+lembur)', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, f(s['dasar']), f(s['gaji']), f(s['thr']), f(s['bon']), f(s['bpjs']), f(s['tot']), f(s['ug']), f(s['ub']), f(s['thr_ak'])] for k, s in SD[t].items()])
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
       [[gg, f(c_['pool'][gg]), f(c_['var'][gg]), f(c_['tet'][gg]), f(c_['serap'][gg]),
         (f'{f(TARIF_GERAK[gg],0)} × {f(cap["jm_tot"],4)} × {n(I,9)} = {f(c_["gerak"][gg])}' if gg in c_['gerak'] else '')] for gg in G])
    w(f'Penyusutan pabrik = aset PABRIK + hak guna = {f(c_["peny_pabrik"])}. Beban kapasitas menganggur = Σ (tetap − terserap) = **{f(c_["idle"])}**.')
    w()
    tb(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead (alokasi + gerak)', 'Biaya produksi', 'WIP akhir', 'Biaya selesai', 'Biaya/satuan', 'HPP', 'Saldo jadi'],
       [[p, f(c['bahan']), f(c['upah']), f(c['en']['tot']), f'{f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}', f(c['biaya']), f(c['wip1']),
         f(c['sel']), f'({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(PR[t][p]["awal"],4)} + {f(PR[t][p]["prod"],4)}) = {f(c["cpp"], 4)}',
         f'{f(PR[t][p]["jual"],4)} × {f(c["cpp"],4)} = {f(c["hpp"])}', f(c['fg1'])] for p in P for c in [CO[t][p]]])
    w('**Aset minyak dan gas, provisi, mitra (K-39..K-39b)**'); w()
    w(f'- Biaya sumur pengembangan = ({n(g("L3.PRD57.HARI_BOR","",t))} + {n(g("L3.PRD57.HARI_NPT","",t))}) × 450.000.000 + {f(g("L3.PRD57.JASA_MATERIAL_SUMUR","",t),0)} = {f(eg["sumur"])}; '
      f'belanja = {f(eg["eksp"])} + {f(eg["sumur"])} + {f(eg["fasil"])} + 40% × {f(c_["perawatan"])} = **{f(eg["capex"])}** (CAPEX_TOTAL).')
    w(f'- E&E = {f(eg["ee0"])} + {f(eg["eksp"])} − {f(eg["hapus"])} − {f(eg["p_ee"])} = **{f(eg["ee"])}**; AdP = {f(eg["aid0"])} + {f(eg["sumur"])} − {f(eg["p_aid"])} = {f(eg["aid"])}.')
    w(f'- Tarif deplesi = ({f(eg["dep0"])} + {f(eg["tambah_depl"])}) ÷ {f(eg["cad"],0)} = **{f(eg["tarif"],6)}**/boe; deplesi = × {f(eg["boe"],4)} boe = {f(eg["depl"])}; '
      f'beban = {f(eg["depl"])} + {f(eg["hapus"])} + {f(eg["imp"])} = **{f(eg["beban"])}**; dideplesi akhir = {f(eg["dep0"])} + {f(eg["tambah_depl"])} − {f(eg["depl"])} = **{f(eg["dep"])}**; '
      f'saldo aset = {f(eg["aset0"])} + {f(eg["capex"])} − {f(eg["beban"])} = {f(eg["aset"])}.')
    w(f'- Provisi: estimasi NK {f(eg["est_nk"])}; tambah/boe = max(0; {f(eg["est_nk"])} − {f(eg["prov0"])}) ÷ {f(eg["cad"],0)} = {f(eg["tambah_boe"],6)}; '
      f'tambah = × {f(eg["boe"],4)} = **{f(eg["tambah"])}**; akresi = {f(eg["prov0"])} × 0,6% = {f(eg["akresi"])}; saldo = {f(eg["prov0"])} + {f(eg["tambah"])} + {f(eg["akresi"])} − {f(eg["real"])} = **{f(eg["prov"])}**.')
    w(f'- Mitra: biaya sendiri = Σ biaya produksi + belanja = {f(eg["biaya_sendiri"])}; bagian mitra × 0,4 ÷ 0,6 = {f(eg["mitra"])}; tagihan = × 15% = **{f(eg["tagih"])}**; '
      f'piutang talangan = × 30 ÷ {D} = {f(eg["piut_tal"])}.')
    w()
    w('**Laba rugi (K-100)**'); w()
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Pendapatan bersih', 'Σ nilai hak', f(x['pend'])],
        ['Beban pokok', f'HPP {f(x["hpp_p"])} + menganggur {f(x["idle"])} + deplesi {f(eg["beban"])} + provisi {f(eg["tambah"])} + royalti {f(ROY[t]["beban"])}', f(x['hpp'])],
        ['Laba kotor', '', f(x['pend'] - x['hpp'])],
        ['Beban penjualan', f'promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} '
                            f'(= {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])})', f(x['bj'])],
        ['Beban umum', f'beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi {f(PP[t]["amort"])}', f(x['bu'])],
        ['Lain-lain', f'laba lepas {f(x["laba_lepas"])} + input {f(x["lain_in"])}', f(x['lain'])],
        ['Laba usaha', '', f(x['ebit'])],
        ['Penyusutan total', f'aset tetap {f(x["peny_fa"])} + hak guna {f(LS[t]["peny"])} + beban aset migas {f(eg["beban"])}', f(x['peny_tot'])],
        ['EBITDA', '', f(x['ebitda'])],
        ['Beban keuangan', f'bunga KI {f(x["bunga_ki"])} + bunga RK {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} + akresi {f(eg["akresi"])} − pdpt bunga {f(x["pdpt_bunga"])}', f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])],
        ['PPh', f'PKP kumulatif {f(x["pkp"])} × 40% = {f(x["pph_ytd"])} − bulan lalu', f(x['pph'])],
        ['Laba bersih', '', f(x['lb'])]])
    w('**Neraca dan arus kas (K-95..K-103)**'); w()
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Piutang usaha', ' + '.join(f'{f(x["neto_c"][c])} × {n(C_DSO[c])} ÷ {D}' for c in C), f(sum(x['piut'].values()))],
        ['Aset modal kerja', f'piutang − cadangan {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers_b"] + x["pers_w"] + x["pers_j"])} + aset kontrak {f(x["ak"])} + talangan {f(x["tal"])} + prepaid {f(x["prepaid"])}', f(x['mka'])],
        ['Liabilitas modal kerja', f'utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + uang muka {f(x["um"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} '
                                   f'+ imbalan {f(x["imb"])} + PPh {f(x["pph_akhir"])} + provisi {f(eg["prov"])} + liab kontrak {f(x["lk"])} + royalti {f(ROY[t]["akhir"])}', f(x['mkl'])],
        ['Arus kas operasi', f'laba bersih + penyusutan {f(x["peny_tot"])} − laba lepas − Δ aset MK {f(x["mka"] - x["mka0"])} + Δ liab MK {f(x["mkl"] - x["mkl0"])}', f(x['op'])],
        ['Arus kas investasi', f'hasil {f(x["hasil"])} − capex aset tetap {f(x["capex_fa"])} − belanja migas {f(eg["capex"])} − Δ kas dibatasi {f(x["kd"] - x["kd0"])}', f(x['inv'])],
        ['Pendanaan sebelum RK', f'− angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])}', f(x['fin0'])],
        ['Rekening koran', f'kas sebelum RK {f(x["kas_pre"])} vs minimum {f(x["kas_min"])}; saldo RK awal {f(x["rk0"])}', f(x['rv'])],
        ['Kas akhir', f'{f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin"])} (cek metode langsung: {f(x["kas_langsung"])})', f(x['kas'])],
        ['Jumlah aset', f'kas + MK + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} + aset migas {f(eg["aset"])} + kas dibatasi {f(x["kd"])}', f(x['aset'])],
        ['Jumlah liabilitas', f'MK + KI {f(x["ki"])} + RK {f(x["rk"])} + sewa {f(x["liab_sewa"])}', f(x['liab'])],
        ['Ekuitas', f'modal {f(O["modal"])} + saldo laba {f(x["sl"])}', f(x['ek'])]])
w('## 4. Lapis umum pendukung')
w()
tb(['Bulan', 'Penyusutan per aset', 'Sewa: PV / bunga / bayar / liab akhir / penyusutan', 'Prepaid: amortisasi / saldo'],
   [[t, '; '.join(f'{a}: {f(FA[t][a]["peny"])}' for a in A), f'{f(LS[t]["pv"])} / {f(LS[t]["bunga"])} / {f(LS[t]["bayar"])} / {f(LS[t]["liab"])} / {f(LS[t]["peny"])}',
     f'{f(PP[t]["amort"])} / {f(PP[t]["akhir"])}'] for t in T])
w(f'Pelepasan kendaraan kantor Maret: hasil {f(FA["2027-03"]["kendaraan kantor"]["hasil"])} − (harga {f(FA["2027-03"]["kendaraan kantor"]["lepas_h"])} − akum {f(FA["2027-03"]["kendaraan kantor"]["lepas_ak"])}) = '
  f'{f(FA["2027-03"]["kendaraan kantor"]["laba"])}. PPN keluaran, PPN masukan, dan saldo PPN nol (porsi kena PPN kosong; porsi PPN masukan 0).')
w()
w('## 5. Ringkasan kunci (dibulatkan)')
w()
keys = ['L1.15.PENDAPATAN', 'L1.15.HPP', 'L1.15.EBIT', 'L1.15.LSP', 'L1.15.LABA_BERSIH', 'L1.15.KAS', 'L1.15.TOTAL_ASET', 'L1.15.TOTAL_LIAB', 'L1.15.EKUITAS',
        'L1.15.AK_OPERASI', 'L1.15.AK_INVESTASI', 'L1.15.AK_PENDANAAN', 'L1.13.UTANG_PPH']
KUf = {(r['pos'], r['periode']): r['nilai'] for r in rd(OUT + '/kunci.csv')}
tb(['Pos'] + T, [[k] + [f(int(KUf[(k, t)]), 0) for t in T] for k in keys])
# revisi 11: akun BIAYA_DISERAP
KU11 = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
w('## 6. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)')
w()
w('Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk paket ini. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|---|')
for t in T:
    k11 = [sum(CO[t][p]['upah'] for p in P), sum(CO[t][p]['en']['tot'] for p in P), sum(CO[t][p]['ovh_alok'] for p in P), sum(CO[t][p]['ovh_gerak'] for p in P)]
    w('| ' + ' | '.join([t] + [fmt(v_) for v_ in k11] + [fmt(sum(k11)), fmt(KU11[('AKUN:BIAYA_DISERAP', t)], 0)]) + ' |')
w()
w('Pemeriksaan silang: biaya SDM kelompok LANGSUNG + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur.')
w()
w('| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |')
w('|---|---|---|---|---|---|---|')
for t in T:
    c11 = CO[t]['_']
    s11 = [SD[t]['LANGSUNG']['tot'] * g('L2.E3.PORSI_BERSAMA', '', t), sum(CO[t][p]['en']['tot'] for p in P), sum(c11['pool'].values()), c11['gerak_tot'], c11['idle']]
    w('| ' + ' | '.join([t] + [fmt(v_) for v_ in s11] + [fmt(sum(s11[:4]) - s11[4])]) + ' |')
w()
w('Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
