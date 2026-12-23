# Membangkitkan KUNCI.md OPS-43 dari hitung.py: aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops43/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
def f(x, d=2): return f"{float(F(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
def r0(x): return f(x, 0)
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"
    return (s.rstrip('0').rstrip('.') if '.' in s else s).replace('.', ',')
def pc(x): return n(F(x) * 100, 4) + '%'
L = []
def w(s=''): L.extend([s, ''])
def tb(head, rows):
    L.append('| ' + ' | '.join(head) + ' |'); L.append('|' + '---|' * len(head))
    for r_ in rows: L.append('| ' + ' | '.join(str(c) for c in r_) + ' |')
    L.append('')
NB = dict(zip(T, ['Januari', 'Februari', 'Maret'])); t0 = T[0]; o = 'L3.OPS43.'
w('# KUNCI OPS-43: terminal bongkar muat curah dan umum (REKAAN)')
w('Dihitung dari `KEBIJAKAN.md` OPS-43 dan `masukan/*.csv` apa adanya, tanpa rumus registry atau keluaran mesin. Semua angka rekaan. '
  'Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh dan hanya `kunci.csv` dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_ops43/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w('## 1. Cerita bisnis')
w('Sebuah terminal rekaan menjual tiga kapasitas: dermaga tambat (meter-jam), alat bongkar muat (jam alat), dan lapangan penumpukan (m²-hari). '
  'Dermaga ditagih menurut GT per etmal dan lapangan menurut hari tumpuk sesudah hari bebas. Pemakaian alat tidak ditagih sendiri; imbalannya ada di tarif bongkar muat per ton. '
  'Selain itu ada jasa kapal per kunjungan serta timbang dan gerbang per truk. Pelanggannya pemilik barang kontrak (diskon nota, bayar 30 hari, membayar di muka Rp300 juta di Januari) dan pemilik barang spot (komisi 1,5%, bayar 14 hari).')
w('Februari ramai: permintaan lapangan melebihi kapasitas dan dipenuhi pro rata. Maret sepi: lapangan tutup 2 hari, okupansi di bawah normal, dan timbul beban kapasitas menganggur. '
  'Upah naik 4% di Februari. Perlengkapan lapangan baru siap pakai Februari, alat angkat disewa mulai Februari, kendaraan operasional dilepas Maret. THR dan dividen dibayar Maret. Rekening koran lunas di Januari.')
w('## 2. Angka masukan')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Indeks inflasi (K-07)', 'Indeks upah'], [[NB[t], DAYS[t], v0('L1.1.HARI_LIBUR', t), n(IINF[t], 12), n(IUPAH[t])] for t in T])
tb(['Tipe', 'Kapasitas fisik', 'Jam operasi/hari', 'Luas per satuan', 'Jam turun Jan/Feb/Mar', 'Jam henti Jan/Feb/Mar', 'Porsi henti pelanggan', 'Hari tutup Jan/Feb/Mar'],
   [[tp, r0(V[t0]['fisik'][tp]), V[t0]['jam_op'][tp], v0(o + 'LUAS_PER_UNIT', t0, t=tp), ' / '.join(str(V[t]['turun'][tp]) for t in T), ' / '.join(str(V[t]['henti'][tp]) for t in T),
     pc(v0(o + 'PORSI_HENTI_PELANGGAN', t0, t=tp)), ' / '.join(str(v0('L2.E5.HARI_TUTUP', t, t=tp)) for t in T)] for tp in TP])
tb(['Pelanggan', 'Tambat per GT-etmal', 'Hari bebas', 'Porsi hari lanjut', 'Tumpuk dasar / lanjut', 'Jasa kapal', 'Bongkar muat per ton', 'Gerbang per truk', 'Hari belum bernota', 'DSO', 'Cadangan', 'Komisi'],
   [[c, v0(o + 'TARIF_TAMBAT', t0, c=c), v0(o + 'HARI_BEBAS', t0, c=c), pc(v0(o + 'PORSI_HARI_LANJUT', t0, c=c)),
     f"{r0(v0(o + 'TARIF_TUMPUK_DASAR', t0, t=LP, c=c))} / {r0(v0(o + 'TARIF_TUMPUK_LANJUT', t0, t=LP, c=c))}"] + [r0(R[t0]['tq'][q, c]) for q in Q] +
    [R[t0]['hbn'][c], R[t0]['dso'][c], pc(R[t0]['cpct'][c]), pc(v0('L1.8.KOMISI_PCT', t0, c=c))] for c in C])
w('Pola kunjungan: 30 jam tambat × 120 meter per kapal; 65 GT per meter; 24 jam per etmal. Alat: 120 ton per jam; regu 4 orang + 0,3 jam mekanik; solar 20 liter × Rp13.000; suku cadang 0,5 × Rp250.000 per jam. '
  'Lapangan: 2 ton per m², dwell 7 hari. Truk 30 ton. Air 20 ton per kunjungan. TKBM Rp6.000 per ton; tarif jam harian Rp25.000.')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'], [[k, SD[t0][k]['hc'], r0(v0('L1.9.GAJI_POKOK', t0, k=k)), r0(v0('L1.9.TUNJANGAN', t0, k=k)), pc(SD[t0][k]['lembur']),
     v0('L1.9.FAKTOR_THR', t0, k=k), v0('L1.9.FAKTOR_BONUS', t0, k=k)] for k in K])
w('Seluruh masukan lain dipakai persis seperti di `masukan/isian.csv`; tiap baris isian terbukti terbaca oleh skrip.')
w('Neraca pembuka 31 Des 2026: ' + f"kas {r0(OPEN['kas'])} + aset modal kerja {r0(OPEN['mka'])} + aset tetap neto {r0(OPEN['fa'])} + pajak tangguhan {r0(OPEN['dta'])} = **{r0(OPEN['aset'])}**; "
  f"liabilitas modal kerja {r0(OPEN['mkl'])} + pinjaman {r0(OPEN['ki'] + OPEN['rk'])} = **{r0(OPEN['liab'])}**; ekuitas {r0(OPEN['modal'])} + {r0(OPEN['sl'])} = **{r0(OPEN['ek'])}**.")
w('## 3. Besaran tetap')
rv0 = R[t0]['rev']
for c in C:
    a1, b1 = rv0[DM, c], rv0[LP, c]
    w(f"- {c}: tarif dermaga = {v0(o + 'TARIF_TAMBAT', t0, c=c)} × 65 ÷ 24 = {n(a1['dermaga'])} per meter-jam. Porsi hari bebas = {v0(o + 'HARI_BEBAS', t0, c=c)} ÷ 7 = {n(b1['bebas'])}; "
      f"tarif rata-rata hari berbayar = {r0(b1['rata'])}; tarif tumpuk efektif = (1 − {n(b1['bebas'])}) × {r0(b1['rata'])} = {n(b1['tumpuk'])} per m²-hari.")
it = V[t0]['inten']
w(f"Intensitas (K-23): kunjungan per meter-jam = 1 ÷ (30 × 120) = {n(it[JK, DM], 9)}; ton per jam alat = {it[BM, AL]}; truk per jam alat = 120 ÷ 30 = {it[TG, AL]}; truk per m²-hari = 2 ÷ (7 × 30) = {n(it[TG, LP], 9)}.")
w(f"Sewa (K-64): nilai kini 24 × Rp12.000.000 di muka, 1% per bulan = **{f(PV)}**; penyusutan hak guna = {f(PV / MASA_SEWA)} per bulan.")
for i, t in enumerate(T):
    x, v, co, z, D, I, U, sd = R[t], V[t], CO[t], R[t]['awal'], DAYS[t], IINF[t], IUPAH[t], SD[t]
    w(f'## {4 + i}. {NB[t]} 2027 ({D} hari; indeks inflasi {n(I, 12)}; indeks upah {n(U)})')
    w('### a. Kapasitas dan volume (K-20..K-23a)')
    tb(['Tipe', 'Hari jual', 'Jam turun + hilang terminal', 'Ketersediaan', 'Tidak siap', 'Kapasitas', 'Permintaan', 'Terjual', 'Ditolak', 'Luas tersedia', 'Jam orang', 'Jam alat'],
       [[tp, v['hjual'][tp], f"{n(v['turun'][tp])} + {n(v['hilang'][tp])}", n(v['siap'][tp], 9), n(v['tutup'][tp]), f(v['kap'][tp]), r0(v['minta_t'][tp]), f(v['jual_t'][tp]), f(v['minta_t'][tp] - v['jual_t'][tp]),
         f(v['luas'][tp]), f"× {n(v['jo_unit'][tp])} = {f(v['jo'][tp])}", f(v['ja'][tp])] for tp in TP])
    if v['minta_t'][LP] > v['kap'][LP]:
        w('Lapangan penuh, pro rata: ' + '; '.join(f"{c} {r0(v['minta'][LP, c])} × {r0(v['kap'][LP])} ÷ {r0(v['minta_t'][LP])} = {f(v['jual'][LP, c])}" for c in C) + '.')
    w(f"Okupansi total = {f(v['sw_tot'])} ÷ {f(sum(v['kap'].values()))} = **{n(v['okup'], 9)}**; faktor serap = min(1; okupansi ÷ 0,75) = **{n(v['fs'], 9)}**.")
    w('### b. Pendapatan (K-10..K-16)')
    tb(['Tipe', 'Pelanggan', 'Kotor (terjual × tarif)', 'Potongan', 'Klaim', 'Neto'], [[tp, c, f"{f(v['jual'][tp, c])} × {n(y['tef'])} = {f(y['kot'])}", f"× {pc(y['pd'])} = {f(y['pot'])}", f"× {pc(y['pk'])} = {f(y['kl'])}", f(y['neto'])]
        for (tp, c), y in x['rev'].items() if tp != AL])
    tb(['Lini', 'Pelanggan', 'Volume', 'Tarif', 'Pendapatan'], [[q, c, f(v['vol'][q, c], 4), r0(x['tq'][q, c]), f(x['lay'][q, c])] for q in Q for c in C])
    w('; '.join(f"{c}: {f(x['kapas_c'][c])} + {f(x['lay_c'][c])} = {f(x['neto_c'][c])}" for c in C) + f". **Pendapatan bersih** = **{f(x['pend'])}**.")
    tb(['Pelanggan', 'Diterima di muka: awal + terima − diperhitungkan', 'Uang jaminan: awal + terima − kembali − potong', 'Aset kontrak (kapasitas × hari ÷ hari kalender)'],
       [[c, f"{r0(z['muka'][c])} + {r0(x['terima'][c])} − {r0(x['diakui'][c])} = {r0(x['muka'][c])}", f"{r0(z['dep'][c])} + {r0(x['dpt'][c])} − {r0(x['dpk'][c])} − {r0(x['dpp'][c])} = {r0(x['dep'][c])}",
         f"{f(x['kapas_c'][c])} × {x['hbn'][c]} ÷ {D} = {f(x['ak'][c])}"] for c in C])
    w('### c. Bahan dan solar (K-24..K-28)')
    tb(['Bahan', 'Pakai', 'Target stok', 'Beli', 'Beli (Rp)', 'Harga rata-rata', 'Pakai (Rp)', 'Saldo akhir'], [[m, n(h['use']), f"{n(h['use_n'])} × {h['dio']} ÷ {D} = {n(h['target'])}", f"{n(h['use'])} + {n(h['target'])} − {n(h['sq'])} = {n(h['beli'])}",
         f"× {r0(h['h'])} = {f(h['beli_rp'])}", f"({f(h['sv'])} + {f(h['beli_rp'])}) ÷ {n(h['sq'] + h['beli'])} = {n(h['avg'])}", f(h['use_rp']), f(h['ev'])] for m, h in BH[t].items()])
    w(f"Solar = {r0(v['ja'][AL])} × 20 × 13.000 × {n(I, 12)} = **{f(co['solar_tot'])}**.")
    w('### d. SDM (K-50..K-58)')
    lg = sd['LANGSUNG']
    w(f"Upah harian = {f(v['jo'][AL])} × 25.000 × {n(U)} = {f(lg['harian'])}; TKBM = {r0(v['vol_q'][BM])} × 6.000 × {n(U)} = {f(lg['tkbm'])}; jumlah **{f(lg['uv'])}**.")
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Harian + TKBM', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
       [[k] + [f(sd[k][y]) for y in ('dasar', 'gaji', 'uv', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k in K])
    w('### e. Pool dan beban pokok (K-29..K-37)')
    tb(['Pool', 'Dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'] + ['Ke ' + tp for tp in TP], [[g_, f(co['pool'][g_]), f"{pc(co['pv'][g_])} = {f(co['var'][g_])}", f(co['tet'][g_]), f(co['serap'][g_]), f(co['tet'][g_] - co['serap'][g_])]
        + [f(co['alok'][tp][g_]) for tp in TP] for g_ in G])
    w(f"Bagian mengikuti kegiatan (K-29a): listrik 15.000 × {r0(v['ja_tot'])} × indeks = {f(co['gerak'][G[3]])}; air 2 × {f(v['sw_tot'])} × indeks = {f(co['gerak'][G[4]])}; pemeliharaan 40.000 × {r0(v['ja_tot'])} × indeks = {f(co['gerak'][G[5]])}.")
    tb(['Tipe', 'Suku cadang', 'Upah langsung', 'Solar', 'Overhead alokasi', 'Overhead kegiatan', 'Beban pokok'], [[tp, f(co['bahan_t'][tp]), f"{f(lg['tot'])} × {f(v['jo'][tp])} ÷ {f(v['jo_tot'])} = {f(co['upah'][tp])}",
         f(co['solar'][tp]), f(co['ovh_alok'][tp]), f(co['ovh_gerak'][tp]), f(co['hpp_t'][tp])] for tp in TP])
    w(f"**Beban pokok penjualan** = tipe {f(sum(co['hpp_t'].values()))} + jasa kapal (air) {f(co['hpp_q'][JK])} + menganggur {f(co['idle'])} = **{f(x['hpp'])}**. Laba kotor = **{f(x['pend'] - x['hpp'])}**.")
    w('### f. Beban penjualan, beban umum, lain-lain, keuangan')
    tb(['Pelanggan', 'Piutang (K-90)', 'Cadangan'], [[c, f"({f(x['neto_c'][c])} − {r0(x['diakui'][c])}) × 1,11 × {x['dso'][c]} ÷ {D} = {f(x['piut'][c])}", f(x['ckpn'][c])] for c in C])
    w(f"**Beban penjualan** = komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + listing {f(x['listing'])} + SDM {f(sd['JUAL']['tot'])} + penyusutan {f(x['peny_jual'])} + kerugian piutang ({f(sum(x['ckpn'].values()))} − {f(sum(z['ckpn'].values()))} = {f(x['bck'])}) + khusus {f(x['jual_khusus'])} = **{f(x['bj'])}**.")
    w(f"**Beban umum** = tunai {f(x['ga_tot'])} + SDM {f(sd['UMUM']['tot'])} + penyusutan {f(x['peny_umum'])} + imbalan kerja {f(x['imbal'])} + amortisasi {f(PP[t]['amort'])} + biaya bersama {f(x['bersama'])} = **{f(x['bu'])}**.")
    w(f"Lain-lain = pelepasan {f(x['laba_lepas'])} + jaminan dipotong {f(x['dep_potong'])} + input {f(x['lain_in'])} − provisi {f(x['prov_b'])} = **{f(x['lain'])}**. **Laba usaha** = **{f(x['ebit'])}**; penyusutan total {f(x['peny_tot'])}; EBITDA **{f(x['ebitda'])}**.")
    tb(['Aset', 'Harga awal', 'Capex', 'Penyusutan', 'Dilepas (harga / akumulasi)', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'], [[a_, r0(d['h_awal']), r0(d['capex']), f(d['peny']), f"{r0(d['lepas_h'])} / {r0(d['lepas_ak'])}", r0(d['h']), f(d['ak']), r0(d['adp'])] for a_, d in FA[t].items()])
    ls = LS[t]
    w(f"Sewa: {f(ls['liab_awal'])} + {f(ls['tambah'])} + bunga {f(ls['bunga'])} − {f(ls['bayar'])} = {f(ls['liab'])}; hak guna {f(ls['rou'])}. **Beban keuangan bersih** = {f(x['bunga_ki'])} + {f(x['bunga_rk'])} + {f(ls['bunga'])} − {f(x['pbunga'])} = **{f(x['keu'])}**. **Laba sebelum pajak** = **{f(x['lsp'])}**.")
    w('### g. Pajak (K-80..K-87)')
    w(f"PPh tahun berjalan = {f(x['pkp'])} × 22% = {f(x['pph_ytd'])}; beban kini {f(x['pph'])}; tangguhan {r0(z['dta'])} − {r0(x['dta'])} = {f(x['b_tangguh'])}. **Laba bersih** = **{f(x['lb'])}**; OCI {f(x['oci_b'])}. "
      f"Utang PPh = {f(z['pph_u'])} + {f(x['pph'])} − {r0(x['pph25'])} − {r0(x['pph29'])} = **{f(x['pph_u'])}**.")
    w(f"PPN keluaran = {f(sum(x['dasar_k'].values()))} × 11% = {f(x['ppn_k'])}. Dasar non-bahan = {f(x['ga_tot'])} + operasi tunai {f(co['tunai'])} + {f(x['promosi'])} + {f(x['listing'])} + {f(x['jual_khusus'])} = {f(x['dasar_lain'])}. "
      f"PPN masukan = ({f(x['beli_b'])} + {f(x['dasar_lain'])} + {f(x['capex'])}) × 9,9% = {f(x['ppn_m'])}. Saldo PPN = {f(z['ppn'])} + {f(x['ppn_k'])} − {f(x['ppn_m'])} − setoran {f(x['setor'])} = **{f(x['ppn'])}**.")
    w('### h. Modal kerja, arus kas, neraca (K-90..K-103)')
    w(f"Utang usaha = {f(x['beli_b'])} × 1,099 × 30 ÷ {D} = {f(x['ub'])}. Utang lain-lain = {f(x['dasar_lain'])} × 1,099 × 25 ÷ {D} = {f(x['ul'])}. Akrual = ({f(x['ga_tot'])} + {f(co['tunai'])}) × 6 ÷ {D} = {f(x['akr'])}.")
    w(f"**Aset modal kerja** = {f(sum(x['piut'].values()))} − {f(sum(x['ckpn'].values()))} + persediaan {f(x['pers'])} + aset kontrak {f(sum(x['ak'].values()))} + dibayar di muka {f(x['pre'])} = **{f(x['mka'])}**.")
    w(f"**Liabilitas modal kerja** = {f(x['ub'])} + {f(x['ul'])} + akrual {f(x['akr'])} + THR {f(x['thr'])} + gaji {f(x['ug'])} + BPJS {f(x['ubp'])} + bonus {f(x['bon'])} + imbalan kerja {f(x['imb'])} + PPh {f(x['pph_u'])} + PPN {f(x['ppn'])} "
      f"+ provisi {f(x['prov'])} + diterima di muka {f(sum(x['muka'].values()))} + jaminan {f(sum(x['dep'].values()))} = **{f(x['mkl'])}**.")
    w(f"**Operasi** = {f(x['lb'])} + {f(x['peny_tot'])} + ({f(x['b_tangguh'])}) − {f(x['laba_lepas'])} − ({f(x['mka'])} − {f(z['mka'])}) + ({f(x['mkl'])} − {f(z['mkl'])}) − {f(x['ukur'])} = **{f(x['op'])}**. "
      f"**Investasi** = {f(x['hasil'])} − {f(x['capex'])} = **{f(x['inv'])}**. **Pendanaan dasar** = −{f(x['angs'])} − {f(ls['pokok'])} − {f(x['divd'])} = **{f(x['fin0'])}**; rekening koran {f(x['rv'])}; **pendanaan** **{f(x['fin'])}**.")
    w(f"**Kas akhir** = {f(z['kas'])} + {f(x['op'] + x['inv'] + x['fin'])} = **{f(x['kas'])}** (metode langsung: {f(z['kas'])} + {f(x['masuk'])} − {f(x['keluar'])} = {f(x['kas_langsung'])}).")
    w(f"**Jumlah aset** = {f(x['kas'])} + {f(x['mka'])} + ({f(x['fa_h'])} − {f(x['fa_ak'])}) + AdP {f(x['adp'])} + hak guna {f(ls['rou'])} + pajak tangguhan {f(x['dta'])} = **{f(x['aset'])}**. "
      f"**Liabilitas** = {f(x['mkl'])} + {f(x['ki'])} + {f(x['rk'])} + {f(ls['liab'])} = **{f(x['liab'])}**. **Ekuitas** = {f(x['modal'])} + {f(x['sl'])} + ({f(x['oci'])}) = **{f(x['ek'])}**. Selisih {f(x['aset'] - x['liab'] - x['ek'])}.")
w('## 7. Pemeriksaan silang'); hit = {}
for _, nm, y in periksa(): hit.setdefault(nm, []).append(abs(y))
for nm, ys in hit.items(): L.append(f'- {nm}: {len(ys)} butir, selisih terbesar {f(max(ys))}')
w(); w('Selain itu `tulis.py` memastikan jumlah akun neraca TB nol tiap bulan, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`.')
w('## 8. Ringkasan')
tb(['Pos'] + list(NB.values()), [[nm] + [r0(R[t][k_]) for t in T] for nm, k_ in [('Pendapatan bersih', 'pend'), ('Beban pokok penjualan', 'hpp'), ('Beban penjualan', 'bj'), ('Beban umum', 'bu'), ('Lain-lain', 'lain'),
    ('Laba usaha', 'ebit'), ('Beban keuangan bersih', 'keu'), ('Laba bersih', 'lb'), ('Kas', 'kas'), ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'liab'), ('Ekuitas', 'ek'), ('Saldo PPN', 'ppn'), ('Utang PPh', 'pph_u')]])
w('## 9. Akun `HPP` di TB (O.2, revisi 11)')
w('Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).')
kum, bl, br = F(0), F(0), []
for t in T:
    bt, bq = sum(CO[t]['bahan_t'].values()), sum(CO[t]['hpp_q'].values()); kum += bt + bq; bl += R[t]['beli_b']
    br.append([NB[t], f(bt), f(bq), f(bt + bq), f(kum), f"{f(OPEN['pers'])} + {f(bl)} − {f(R[t]['pers'])} = {f(OPEN['pers'] + bl - R[t]['pers'])}"])
tb(['Bulan', 'Suku cadang alat', 'Air bersih, jasa kapal', 'Dipakai bulan ini', 'Saldo `HPP`', 'Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN`'], br)
w('Tanda: beban positif = beban; baris `AKUN:` debit positif, kredit negatif, akun laba rugi kumulatif sejak Januari.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L)); print('KUNCI.md', len(L), 'baris')
