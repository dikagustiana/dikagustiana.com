# Membangkitkan KUNCI.md PRD-45 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd45/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s not in ('', '-0') else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def per3(fn, d=0): return ' / '.join(f(fn(t), d) for t in T)

w('# KUNCI PRD-45: tambang terbuka rekaan, produk kualitas utama dan produk blending (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-45 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, '
  'isi paket, folder `tertutup/`, atau keluaran mesin yang dibaca. Pola lapis umum mengikuti hitung tangan PRD-01 yang sudah cocok penuh, '
  'dibaca ulang terhadap butir PRD-45 (terutama yang bertanda †). Semua angka rekaan.')
w()
w('Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd45/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah tambang terbuka rekaan. Kontraktor mengupas tanah penutup (dibayar per bcm, dengan eskalasi BBM) dan menggali serta memuat batuan cadangan (per ton). '
  'Perusahaan sendiri mengoperasikan crusher, ayakan, dan blending; tahap ini penentu kapasitas dan punya satu shift cadangan. '
  'Kontraktor lain mengangkut produk ke stockpile pelabuhan (per ton), lalu produk dimuat ke kapal pembeli (pekerja borongan per ton). '
  'Dua produk: **produk kualitas utama** (5.200 kal) dan **produk blending kualitas rendah** (4.300 kal), dijual ke **kontrak pembeli utama** '
  '(bayar 30 hari, potongan 0,5%) dan **pembeli spot** (bayar 15 hari, klaim 0,8%, komisi 1%). Harga mengikuti harga acuan bulanan '
  'yang dikoreksi kualitas (acuan 6.000 kal) dan penyesuaian kanal. Low grade dari penggalian dan fines dari crushing dijual sebagai satu produk ikutan.')
w()
w('Februari musim hujan: henti penggalian dan crushing naik, sementara stok pelabuhan dibangun untuk penjualan Maret yang besar; crushing Februari dan Maret '
  'melampaui jam shift dasar sehingga satu shift tambahan dibuka. Januari crushing di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. '
  'Royalti 7% dari harga acuan, deplesi properti tambang menurut unit produksi, dan provisi reklamasi dibebankan langsung ke beban pokok. '
  'Genset baru dibeli Januari dan Februari (siap pakai Februari), lahan stockpile pelabuhan disewa mulai Februari, kendaraan sarana tambang dijual Maret, '
  'THR dibayar Maret, dividen Rp8 miliar di Maret. Rekening koran pembuka dilunasi di Januari.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah', 'Harga acuan', 'Rasio kupas', 'Eskalasi BBM', 'Harga solar', 'Cadangan tersisa'],
   [[t, DAYS[t], HK[t], n(IINF[t], 9), n(IUPAH[t]), f(g('L3.PRD45.HARGA_ACUAN', '', t), 0), n(g('L3.PRD45.STRIP_RATIO', '', t)),
     pc(g('L3.PRD45.ESKALASI_BBM', '', t)), f(g('L3.PRD45.HARGA_SOLAR', '', t), 0), f(g('L3.PRD45.CADANGAN_TON', '', t), 0)] for t in T])
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (ton)', 'Penyesuaian kanal', 'Potongan', 'Klaim', 'Harga daftar Jan / Feb / Mar'],
   [[p, c, per3(lambda t: vol(p, c, t)), pc(g('L3.PRD45.PREMI_KANAL', ix(p=p, c=c))), pc(g('L2.E3.DISKON_PCT', ix(p=p, c=c))),
     pc(g('L2.E3.KLAIM_PCT', ix(p=p, c=c))), per3(lambda t: hdaftar(p, c, t), 2)] for p in P for c in C])
w('Harga daftar = harga acuan × kualitas jual ÷ 6.000 × (1 + penyesuaian kanal). Ongkos kirim per ton: kontrak 15.000, spot 25.000. Porsi kena PPN 100% di kedua kanal. '
  'Cadangan kerugian piutang 0,5% (kontrak) dan 1% (spot). Royalti 7% × harga acuan × volume jual total; hari bayar royalti 20.')
w()
tb(['Produk', 'Tahap', 'Rendemen', 'Porsi produk ikutan', 'Jam mesin per ton masuk', 'Jam orang per ton masuk'],
   [[p, s, n(rend(p, s, T[0])), n(g(KOEF[s], ix(p=p))) if s in KOEF else '-', n(jm_unit(p, s, T[0]), 12), n(jo_unit(p, s, T[0]))] for p in P for s in S])
tb(['Tahap', 'Lini', 'Shift', 'Jam/shift', 'Henti Jan / Feb / Mar', 'Basis upah', 'Shift cadangan'],
   [[s, n(g('L2.E3.LINI', ix(s=s))), n(g('L2.E3.SHIFT', ix(s=s))), n(g('L2.E3.JAM_SHIFT', ix(s=s))), ' / '.join(pc(CAP[t]['henti'][s]) for t in T),
     BASIS[s], n(g('L2.E3.SHIFT_CADANGAN', ix(s=s)))] for s in S])
w('Kapasitas normal 85%. Biaya per shift tambahan crushing Rp60 jt (dasar) × indeks upah. Tarif jam harian Rp25.000; tarif borongan pemuatan Rp1.200 per ton keluar. '
  'Jasa penambangan = rasio kupas × 32.000 × (1 + eskalasi) + tarif gali 22.000 per ton masuk penggalian; jasa angkutan 95.000 per ton produksi. '
  'Energi crushing: solar 0,9 / 1,0 liter per ton dan listrik 2,5 / 2,8 kWh per ton (utama / blending); listrik Rp1.450/kWh. '
  'Hari stok pelabuhan 10 / 12; susut opname 0,3% / 0,5%; hari stok ROM 3; luas 20.000 / 8.000 m². '
  'Produk ikutan: harga 350.000/ton, biaya olah dan jual 10%, hari stok 15.')
w()
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel'],
   [[g_, f(g(POOL_DASAR_ID[g_]), 0) if g_ in POOL_DASAR_ID else 'dihitung', f(g(POOL_TARIF_ID[g_]), 0) if g_ in POOL_TARIF_ID else '-',
     pc(g('L2.E3.POOL_VAR_PCT', ix(g=g_)))] for g_ in G])
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(SD[T[0]][k]['hc']), f(g('L1.9.GAJI_POKOK', ix(k=k)) + g('L1.9.TUNJANGAN', ix(k=k)), 0), pc(g('L1.9.LEMBUR_PCT', ix(k=k))),
     f(sa('L1.9.UTANG_THR', ix(k=k)), 0), f(sa('L1.9.UTANG_GAJI', ix(k=k)), 0), f(sa('L1.9.UTANG_BPJS', ix(k=k)), 0)] for k in K])
w('Faktor THR dan bonus 1; THR bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Hari gaji 5, BPJS 10, akrual 5, utang bahan 30, utang lain 20. Imbalan kerja Rp15 jt per bulan; pesangon Rp20 jt Februari.')
w()
w('Lain-lain: beban umum dasar sewa kantor 25 jt, jasa profesional 60 jt, ATK 4 jt; promosi 5 jt. Prepaid: saldo awal 200 jt, bayar 240 jt Januari, masa manfaat 12. '
  'Kredit investasi 20 miliar (12%, angsuran 500 jt), rekening koran 3 miliar (15%, plafon 15 miliar), kas minimum 3 miliar. '
  'PPN 11%, porsi masukan dapat dikreditkan 95%. PPh 22%, koreksi fiskal 30 jt/bulan, PPh 25 400 jt/bulan. Pendapatan bunga 6 jt/bulan; lain-lain 10 jt Februari. '
  'Properti tambang awal 60 miliar; pengeluaran 800 jt / 500 jt / 1.200 jt. Provisi reklamasi awal 30 miliar; estimasi biaya penutupan 42 miliar; akresi 0,55% per bulan; '
  'pencairan 150 jt / 100 jt / 250 jt. Sewa lahan stockpile: 120 jt per bulan di muka, 24 bulan, 12% per tahun.')
w()
w(f'Neraca pembuka: aset {f(OPEN["aset"],0)}, liabilitas {f(OPEN["liab"],0)}, ekuitas {f(OPEN["ek"],0)}; aset modal kerja {f(OPEN["mka"],0)}, liabilitas modal kerja {f(OPEN["mkl"],0)}.')
w()

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = i + 3; k = IK[t]; tb_ = TB_[t]
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, {HK[t]} hari kerja)')
    w()
    w(f'### {sec}.1 Rencana barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual {f(r_["jual"],0)}; target stok = jual bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(r_["nxt"],0)} × '
          f'{n(g("L3.PRD45.HARI_STOK_JADI", ix(p=p)))} ÷ {D} = {f(r_["target"],4)}; dihapus = {f(r_["awal"],4)} × {n(g("L3.PRD45.SUSUT_OPNAME", ix(p=p)))} = {f(r_["hapus"],4)}; '
          f'produksi = {f(r_["jual"],0)} + {f(r_["target"],4)} + {f(r_["hapus"],4)} − {f(r_["awal"],4)} = **{f(r_["prod"],4)}**; stok akhir {f(r_["akhir"],4)}.')
    w()
    tb(['Produk', 'Tahap', 'Ton masuk = keluar ÷ rendemen', 'Keluar bagus', 'Produk ikutan', 'Susut (memo)'],
       [[p, s, f'{f(PR[t][p]["uout"][s],4)} ÷ {n(rend(p,s,t))} = **{f(PR[t][p]["uin"][s],4)}**', f(PR[t][p]['uout'][s], 4), f(PR[t][p]['ik'][s], 4),
         f(PR[t][p]['susut'][s], 4)] for p in P for s in S])
    w(f'Ton ROM (keluar penggalian, semua produk) = **{f(ROM[t],4)}**.')
    w()
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    tb(['Tahap', 'Jam per shift = hari kerja × jam × lini × (1 − henti)', 'Jam tersedia shift dasar', 'Jam mesin', 'Utilisasi', 'Kekurangan', 'Shift dibuka', 'Biaya shift'],
       [[s, f'{cap["hk"]} × {n(g("L2.E3.JAM_SHIFT", ix(s=s)))} × {n(g("L2.E3.LINI", ix(s=s)))} × {n(1-cap["henti"][s])} = {f(cap["jps"][s],2)}',
         f(cap['avail'][s], 2), f(cap['jm_s'][s], 4), n(cap['util'][s]), f(cap['kurang'][s], 4),
         (f'min({n(cap["cad"][s])}; ⌈{n(cap["kurang"][s]/cap["jps"][s])}⌉) = **{cap["shift"][s]}**' if cap['cad'][s] else '0'),
         (f'{cap["shift"][s]} × 60.000.000 × {n(U)} = {f(cap["biaya_shift"][s])}' if cap['cad'][s] else '0')] for s in S])
    w(f'Utilisasi penentu = **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ 0,85) = **{n(cap["fs"])}**.')
    w()
    tb(['Produk', 'Jam mesin', 'Jam orang'], [[p, f(cap['jm_p'][p], 4), f(cap['jo_p'][p], 4)] for p in P] + [['Jumlah', f(cap['jm_tot'], 4), f(cap['jo_tot'], 4)]])
    w(f'### {sec}.3 Produk ikutan (K-23a, K-23b, K-15)')
    w(f'- Terbentuk = ' + ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(g(KOEF[s], ix(p=p)))}' for p in P for s in KOEF) + f' = **{f(k["bentuk"],4)}** ton; '
      f'NRV = {f(k["harga"],0)} × (1 − {n(k["pct"])}) = {f(k["nrv"],2)}; nilai masuk = {f(k["masuk"])}.')
    w(f'- Target stok = terbentuk bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(k["bentuk_n"],4)} × 15 ÷ {D} = {f(k["target"],4)}; '
      f'terjual = {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)} = **{f(k["ju"],4)}**; rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],6)}; '
      f'beban pokok = **{f(k["hpp"])}**; saldo akhir {f(k["eu"],4)} ton, **{f(k["ev"])}**. Penjualan = {f(k["ju"],4)} × {f(k["harga"],0)} = **{f(k["pdpt"])}**; '
      f'beban olah dan jual = {f(k["olah"])}.')
    w('- Kredit per produk: ' + '; '.join(f'{p} = {f(PR[t][p]["ik_tot"],4)} × {f(k["nrv"],2)} = **{f(KREDIT[t][p])}**' for p in P) + '.')
    w()
    w(f'### {sec}.4 Jasa kontraktor (K-24..K-27) dan energi (K-28)')
    h0 = BH[t][M_TAMBANG]; h1 = BH[t][M_ANGKUT]
    w(f'- Harga jasa penambangan = {n(g("L3.PRD45.STRIP_RATIO","",t))} × 32.000 × (1 + {n(g("L3.PRD45.ESKALASI_BBM","",t))}) + 22.000 = {f(h0["kupas"],2)} + 22.000 = **{f(h0["h"],2)}** per ton; '
      f'pemakaian = {f(h0["use"],4)} ton masuk penggalian; pembelian = **{f(h0["beli_rp"])}**.')
    w(f'- Jasa angkutan = {f(h1["use"],4)} ton produksi × 95.000 = **{f(h1["beli_rp"])}**. Jumlah pembelian jasa {f(x["beli_b"])}.')
    for p in P:
        e = CO[t][p]['en']
        w(f'- Energi **{p}** = {f(PR[t][p]["uin"][S_CRUSH],4)} × ({n(g(EN_ID["solar dan genset"], ix(p=p)))} × {f(g("L3.PRD45.HARGA_SOLAR","",t),0)} + {n(g(EN_ID["listrik"], ix(p=p)))} × 1.450) × {n(I,9)} = **{f(e["tot"])}**.')
    w()
    w(f'### {sec}.5 SDM (K-51..K-58), indeks upah {n(U)}')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian = jam orang hauling {f(cap["jo_s"][S_HAUL],4)} × 25.000 × {n(U)} = {f(Lg["harian"])}; borongan = {f(sum(PR[t][p]["prod"] for p in P),4)} × 1.200 × {n(U)} = {f(Lg["borong"])}; '
      f'upah harian dan borongan engine = **{f(Lg["upah_var"])}**; + biaya shift {f(Lg["shiftb"])} = {f(Lg["upah_hb"])} (lapis umum).')
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji bulanan', 'Upah harian, borongan, shift', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'THR dibayar', 'Utang THR akhir'],
       [[k_, f(SD[t][k_]['dasar'], 0), f(SD[t][k_]['gaji']), f(SD[t][k_]['upah_hb']), f(SD[t][k_]['thr']), f(SD[t][k_]['bon']), f(SD[t][k_]['bpjs']),
         f'**{f(SD[t][k_]["tot"])}**', f(SD[t][k_]['ug']), f(SD[t][k_]['ub']), f(SD[t][k_]['thr_bayar']), f(SD[t][k_]['thr_ak'])] for k_ in K])
    w(f'### {sec}.6 Aset tetap, sewa, prepaid, properti tambang, reklamasi (K-39, K-39a, K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a, f(FA[t][a]['h_awal'], 0), f(FA[t][a]['capex'], 0), f(FA[t][a]['pindah'], 0), f(FA[t][a]['peny']), f(FA[t][a]['h'], 0), f(FA[t][a]['ak']),
         f(FA[t][a]['adp'], 0), f(FA[t][a]['laba'])] for a in A])
    ls = LS[t]
    w(f'- Sewa: liabilitas awal {f(ls["liab_awal"])}; penambahan {f(ls["tambah"])}; bunga {f(ls["bunga"])}; bayar {f(ls["bayar"],0)}; liabilitas akhir **{f(ls["liab"])}**; '
      f'penyusutan hak guna {f(ls["peny"])} (nilai kini {f(ls["pv"])} ÷ 24); hak guna akhir **{f(ls["rou"])}**.')
    pp = PP[t]
    w(f'- Prepaid: {f(pp["awal"])} + {f(pp["bayar"],0)} − ({f(pp["am0"])} + {f(pp["amb"])}) = **{f(pp["akhir"])}**.')
    w(f'- Properti tambang: tarif deplesi = ({f(tb_["aset0"])} + {f(tb_["capex"],0)}) ÷ {f(tb_["cad"],0)} = **{f(tb_["tarif"],6)}**; deplesi = × {f(ROM[t],4)} = **{f(tb_["depl"])}**; saldo akhir **{f(tb_["aset1"])}**.')
    w(f'- Reklamasi: per ton = max(0; {f(tb_["est"],0)} − {f(tb_["prov0"])}) ÷ {f(tb_["cad"],0)} = **{f(tb_["tutup"],6)}**; penambahan = × {f(ROM[t],4)} = **{f(tb_["tambah"])}**; '
      f'akresi = {f(tb_["prov0"])} × 0,55% = **{f(tb_["akresi"])}**; pencairan {f(tb_["cair"],0)}; saldo akhir **{f(tb_["prov1"])}**.')
    w(f'- Royalti = 7% × {f(g("L3.PRD45.HARGA_ACUAN","",t),0)} × {f(ROY[t]["vt"],0)} = **{f(ROY[t]["beban"])}**; utang akhir = × 20 ÷ {D} = **{f(ROY[t]["utang"])}**; disetor {f(x["roy_setor"])}.')
    w()
    w(f'### {sec}.7 Pool overhead dan alokasi (K-29..K-32)')
    tb(['Pool (bagian dasar)', 'Nilai', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P],
       [[g_, f(c_['pool'][g_]), f(c_['var'][g_]), f(c_['tet'][g_]), f(c_['serap'][g_]), f(c_['tet'][g_] - c_['serap'][g_])] + [f(CO[t][p]['alok'][g_]) for p in P] for g_ in G]
       + [['**Jumlah**', f(sum(c_['pool'].values())), f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
          + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P]])
    w(f'Penyusutan pabrik = aset PABRIK {f(c_["peny_pabrik"] - LS[t]["peny"])} + hak guna {f(LS[t]["peny"])}. Bagian mengikuti kegiatan = tarif × {f(cap["jm_tot"],4)} jam × {n(I,9)}: '
      + '; '.join(f'{g_} {f(c_["gerak"][g_])}' for g_ in POOL_TARIF_ID) + f'; jumlah {f(c_["gerak_tot"])}, dibagi menurut jam mesin: '
      + '; '.join(f'{p} {f(CO[t][p]["ovh_gerak"])}' for p in P) + '.')
    w()
    w(f'### {sec}.8 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r_ = PR[t][p]
        w(f'- **{p}**: jasa {f(c["jasa"])} + upah langsung ({f(Lg["tot"])} × {f(cap["jo_p"][p],4)} ÷ {f(cap["jo_tot"],4)} = {f(c["upah"])}) + energi {f(c["en"]["tot"])} '
          f'+ overhead {f(c["ovh"])} − kredit ikutan {f(c["kredit"])} = **{f(c["biaya"])}**; WIP akhir = × 3 ÷ {D} = {f(c["wip1"])}; biaya selesai {f(c["sel"])}; '
          f'biaya per ton = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(r_["awal"],4)} + {f(r_["prod"],4)}) = **{f(c["cpp"],6)}**; beban pokok = {f(r_["jual"],0)} × = **{f(c["hpp"])}**; '
          f'susut opname {f(c["afk"])}; saldo barang jadi **{f(c["fg1"])}**.')
    w(f'- Beban pokok penjualan = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + susut {f(x["afk"])} + ikutan {f(x["hpp_ik"])} + royalti {f(x["roy"])} + deplesi {f(x["depl"])} + reklamasi {f(x["prov_t"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.9 Pendapatan dan laba rugi (K-10..K-16, K-40..K-45, K-83, K-100)')
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Klaim', 'Neto'],
       [[p, c, f'{f(v["v"],0)} × {f(v["h"],2)} = {f(v["kot"])}', f(v['pot']), f(v['kl']), f'**{f(v["neto"])}**'] for (p, c), v in x['rev'].items()])
    w(f'- Pendapatan bersih = neto {f(sum(x["neto_c"].values()))} + produk ikutan {f(x["pd_ik"])} = **{f(x["pend"])}**.')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} '
      f'+ beban kerugian piutang ({f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}) + olah ikutan {f(x["olah_ik"])} = **{f(x["bj"])}**.')
    w(f'- Beban umum = tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"],0)} + amortisasi {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"],0)} = **{f(x["lain"])}**. Laba usaha = **{f(x["ebit"])}**; penyusutan total (aset {f(x["peny_fa"])} + hak guna {f(LS[t]["peny"])} + deplesi {f(x["depl"])}) = {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**.')
    w(f'- Beban keuangan = bunga KI ({f(x["ki0"],0)} × 1%) {f(x["bunga_ki"])} + bunga RK ({f(x["rk0"])} × 1,25%) {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} + akresi {f(x["akresi"])} − pendapatan bunga {f(x["pdpt_bunga"],0)} = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])}; PPh tahun berjalan × 22% = {f(x["pph_ytd"])}; beban pajak kini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**.')
    w()
    w(f'### {sec}.10 Pajak dan modal kerja (K-80..K-96)')
    w(f'- PPN keluaran = ({f(sum(x["neto_c"].values()))} + {f(x["pd_ik"])}) × 11% = **{f(x["ppn_k"])}**. Dasar non-bahan = tunai umum {f(x["ga_tot"])} + overhead tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} '
      f'+ kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + olah ikutan {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**.')
    w(f'- PPN masukan = (jasa {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex aset {f(x["capex_fa"],0)} + properti tambang {f(x["capex_tb"],0)}) × 11% × 95% = **{f(x["ppn_m"])}**. '
      f'Setoran {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"],0)} = **{f(x["pph_akhir"])}**.')
    w('- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × 1,11 × {n(g("L1.14.DSO", ix(c=c)))} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + f'. Utang bahan = {f(x["beli_b"])} × 1,1045 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,1045 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}; imbalan kerja {f(x["imb"],0)}.')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan (WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])}) '
      f'+ prepaid {f(x["prepaid"])} = **{f(x["mka"])}**.')
    w(f'- Liabilitas modal kerja = {f(x["ub"])} + {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"],0)} '
      f'+ PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} + reklamasi {f(x["prov_r"])} + royalti {f(x["roy_ut"])} = **{f(x["mkl"])}**.')
    w()
    w(f'### {sec}.11 Arus kas dan neraca (K-71, K-102, K-103)')
    w(f'- Operasi = {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = hasil {f(x["hasil"],0)} − capex {f(x["capex_fa"],0)} − properti tambang {f(x["capex_tb"],0)} = **{f(x["inv"])}**. '
      f'Pendanaan sebelum RK = − angsuran {f(x["angs"],0)} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"],0)} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum RK = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; RK {"ditarik" if x["rv"] > 0 else "dilunasi"} {f(abs(x["rv"]))}; '
      f'pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (metode langsung {f(x["kas_langsung"])}).')
    w(f'- Aset = kas + MK aset + aset tetap neto ({f(x["fa_h"],0)} − {f(x["fa_ak"])}) + AdP {f(x["adp"],0)} + hak guna {f(x["rou"])} + properti tambang {f(x["aset_tb"])} = **{f(x["aset"])}**; '
      f'liabilitas = MK liab + KI {f(x["ki"],0)} + RK {f(x["rk"])} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; ekuitas = modal + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["div"],0)}) = **{f(x["ek"])}**.')
    w()

w('## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
ku = {}
for r_ in csv.DictReader(open(OUT + '/kunci.csv')): ku.setdefault(r_['pos'], {})[r_['periode']] = r_['nilai']
lab = {r_['id']: r_['label_id'] for r_ in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))}
tb(['Pos', 'Label'] + T, [[k_, lab.get(k_, 'saldo akun TB')] + [f(int(v[t]), 0) for t in T] for k_, v in ku.items()])
w('## 7. Pemeriksaan sendiri')
w()
pr = periksa()
w(f'- {len(pr)} identitas diperiksa dengan pecahan penuh; yang tidak nol: {sum(1 for _,_,v in pr if v != 0)}.')
w('- tb_awal berjumlah nol dan neraca pembuka seimbang; tiap bulan aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih = kas metode langsung.')
w('- Neraca massa tiap produk dan tahap; mutasi barang jadi (ton dan Rp), produk ikutan, jasa, properti tambang, provisi reklamasi, utang royalti menutup.')
w('- Kredit produk ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan biaya SDM langsung habis teralokasi.')
# revisi 11: akun BIAYA_DISERAP
KU11 = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
w('## 8. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)')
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
    s11 = [SD[t]['LANGSUNG']['tot'] * PORSI_B[t], sum(CO[t][p]['en']['tot'] for p in P), sum(c11['pool'].values()), c11['gerak_tot'], c11['idle']]
    w('| ' + ' | '.join([t] + [fmt(v_) for v_ in s11] + [fmt(sum(s11[:4]) - s11[4])]) + ' |')
w()
w('Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` dan `AKUM_OCI` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
