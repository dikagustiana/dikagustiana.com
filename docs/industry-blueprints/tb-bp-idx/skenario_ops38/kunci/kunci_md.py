# Membangkitkan KUNCI.md OPS-38 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops38/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = fmt(x, d).rstrip('0').rstrip(',')
    return s
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def plus(terms, f=n0): return ' + '.join(f(t_) for t_ in terms) or '0'
def jml(pasang, f=n0):      # 'a × b + c × d' dari pasangan tak nol
    return ' + '.join(' × '.join(q(z) for z in p) for p in pasang if all(p)) or '0'
AKTIF = [vc for vc in VC if any(REV[t][vc]['vol'] for t in T)]

w('# KUNCI OPS-38: skenario rekaan pelayaran barang (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-38 dan `masukan/`, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pelayaran barang rekaan mengoperasikan tiga kelas kapal: **tug dan tongkang** (10 set), **kapal kontainer** (2), dan **kapal kargo umum** (4). Voyage dijual lewat kontrak angkut per ton, sewa berjangka per hari, dan voyage spot. Seperempat voyage spot kapal kargo umum dilayani kapal carteran masuk.')
w()
w('Januari ramai; rekening koran 5 miliar dilunasi. Februari sepi (utilisasi di bawah kapasitas normal, sebagian overhead tetap menganggur), satu set tug dan tongkang dibeli 34 miliar, ada docking dan perbaikan darurat, dan kredit investasi cair 25 miliar. Maret ramai lagi; satu set kelolaan dilepas dengan rugi, kapal kargo umum docking, THR dan dividen dibayar.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('### Kelas kapal')
tb(['Kelas', 'Armada awal', 'Awak per kapal', 'Kapasitas (t)', 'Mil per hari layar', 'Ballast', 'Bunker (t per hari layar)', 'Pelumas per hari layar', 'Servis per hari layar', 'Perawatan per kapal per bulan', 'Premi per kapal per tahun', 'Porsi klaim pulih'],
   [[v, UNIT0[v], q(AWAK[v]), q(KAP[v]), q(Lv('L3.OPS38.MIL_PER_HARI', v)), pc(BALLAST[v]), q(STD[(v, BBM)]), q(STD[(v, OLI)]), n0(SERVIS_KM[v]), n0(SERVIS_UNIT[v]), n0(PREMI_UNIT[v]), pc(KLAIM_PULIH[v])] for v in V])
w('### Pasangan kelas × jenis kontrak yang berisi')
tb(['Kelas', 'Kontrak', 'Voyage Jan / Feb / Mar', 'Carteran masuk', 'Tonase muat', 'Tarif per ton', 'Tarif sewa per hari Jan / Feb / Mar', 'Laytime diizinkan (jam)', 'Demurrage per hari', 'Potongan', 'Susut × rasio klaim', 'Uang jalan', 'Pelabuhan dan agen', 'Penanganan per ton', 'Tarif carteran', 'Jam awak harian', 'Premi awak'],
   [[v, c, tri([REV[t][(v, c)]['vol'] for t in T], q), pc(REV[T[0]][(v, c)]['subp']), q(REV[T[0]][(v, c)]['ton']), n0(Lc('L3.OPS38.TARIF_TON', v, c)),
     tri([REV[t][(v, c)]['tarif'] for t in T]) if REV[T[0]][(v, c)]['sewa_isi'] else 'kosong', q(REV[T[0]][(v, c)]['izin']), n0(REV[T[0]][(v, c)]['tdem']), pc(REV[T[0]][(v, c)]['dis']),
     f"{pc(Lc('L3.OPS38.SUSUT_PCT', v, c))} × {q(Lc('L3.OPS38.PORSI_TANGGUNG', v, c))}", n0(Lc('L2.E6.UJ_LAYANAN', v, c)), n0(Lc('L3.OPS38.PELABUHAN_VOYAGE', v, c)), n0(Lc('L2.E6.TARIF_TANGANI', v, c)),
     n0(Lc('L2.E6.TARIF_VENDOR', v, c)), q(Lc('L2.E6.JAM_ORANG_LAYANAN', v, c)), n0(Lc('L2.E6.PREMI_LAYANAN', v, c))] for v, c in AKTIF])
w('### Input operasi, pool, SDM')
tb(['Input', 'Kelompok', 'Selisih pemakaian', 'Harga Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Saldo awal Rp'],
   [[m, KELOMPOK[m], pc(SELISIH[m]), tri([INV[t][m]['harga'] for t in T]), DIO[m], q(O['stok'][m]), n0(O['pers'][m])] for m in M])
tb(['Pool', 'Dasar per bulan', 'Tarif per unit-hari siap Jan / Feb / Mar', 'Porsi variabel', 'Basis'],
   [[g_, n0(POOL_DASAR[g_]) if g_ in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g_]) if g_ in POOL_TARIF else '-', pc(POOL_VAR.get(g_, 0)), 'orang-hari siap' if POOL_BASIS[g_] == 'orang' else 'unit-hari siap'] for g_ in G])
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'], [[k, q(HC[k]), n0(GP[k]), n0(TJ[k]), pc(LEMBUR[k]), q(FTHR[k]), q(FBON[k])] for k in K])
w(f"Kapasitas normal {pc(KAPN)}; THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. Masukan lain (aset register, sewa, pinjaman, pajak, hari modal kerja) muncul di samping hitungannya di bawah.")
w()
w(f"Neraca pembuka: aset {n0(OPEN['aset'])} = liabilitas {n0(OPEN['liab'])} + modal {n0(O['modal'])} + saldo laba {n0(O['saldo_laba'])}. Aset modal kerja {n0(OPEN['mka'])}; liabilitas modal kerja {n0(OPEN['mkl'])}.")
w()

for i, t in enumerate(T):
    s = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]
    w(f'## {s}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s}.1 Armada, hari siap, awak (K-10, K-11)')
    tb(['Kelas', 'Tersedia', 'Dibeli', 'Dilepas', 'Armada akhir', 'Hari tidak siap = off-hire ÷ 24 + docking', 'Hari siap = kerja + libur berlayar − tidak siap', 'Unit-hari siap', 'Kebutuhan awak', 'Orang-hari siap'],
       [[v, q(f['sedia']), q(f['beli']), q(f['keluar']), q(f['akhir']), f"{q(f['joff'])} ÷ {q(JPH)} + {q(f['hdock'])} = {q(f['tdk'])}", f"{hk} + {q(f['hlib'])} − {q(f['tdk'])} = {q(f['hs'])}",
         f"{q(f['sedia'])} × {q(f['hs'])} = {q(f['uhs'])}", f"{q(f['sedia'])} × {q(AWAK[v])} = {q(f['awak'])}", q(f['ohs'])] for v in V for f in [FL[t][v]]])
    w(f'### {s}.2 Hari voyage dan pendapatan (K-11b..K-16)')
    tb(['Kelas', 'Kontrak', 'Hari layar = mil ÷ mil per hari', 'Laytime terpakai (jam)', 'Hari voyage = layar + laytime ÷ 24 + tunda ÷ 24', 'Voyage: sendiri + carteran', 'Muatan efektif', 'Freight atau sewa per voyage'],
       [[v, c, f"{q(r['mil'])} ÷ {q(r['mph'])} = {q(r['hlayar'])}", f"{' + '.join(q(j) for j in r['jam'])} = {q(r['lay'])}", f"{q(r['hlayar'])} + {q(r['lay'])} ÷ 24 + {q(r['tunda'])} ÷ 24 = {q(r['hvoy'])}",
         f"{q(r['sendiri'])} + {q(r['sub'])} = {q(r['vol'])}", f"min({q(r['ton'])}; {q(KAP[v])}) = {q(r['mef'])}",
         f"{n0(r['tarif'])} × {q(r['hvoy'] if r['sewa_isi'] else r['mef'])} = {n2(r['frt'])}"] for v, c in AKTIF for r in [REV[t][(v, c)]]])
    tb(['Kelas', 'Kontrak', 'Tarif dasar', 'Jam lewat', 'Demurrage = voyage × jam lewat × tarif ÷ 24', 'Potongan', 'Klaim susut', 'Pendapatan neto'],
       [[v, c, f"{q(r['vol'])} × {n2(r['frt'])} = {n2(r['kot'])}", f"maks(0; {q(r['lay'])} − {q(r['izin'])}) = {q(r['jl'])}", f"{q(r['vol'])} × {q(r['jl'])} × {n0(r['tdem'])} ÷ 24 = {n2(r['lewat'])}",
         f"{pc(r['dis'])} → {n2(r['pot'])}", f"{pc(r['kp'])} → {n2(r['klaim'])}", n2(r['neto'])] for v, c in AKTIF for r in [REV[t][(v, c)]]])
    w('Pendapatan neto per jenis kontrak: ' + '; '.join(f"{c} {n2(x['neto_c'][c])}" for c in C) + f". **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s}.3 Hari layar total dan pemakaian input (K-20, K-21)')
    tb(['Kelas', 'Hari layar bermuatan = Σ voyage sendiri × hari layar', 'Hari layar total = bermuatan ÷ (1 − ballast)', 'Bunker (t)', 'Pelumas'],
       [[v, jml([(REV[t][(v, c)]['sendiri'], REV[t][(v, c)]['hlayar']) for c in C]) + f" = {q(o['muat'])}", f"{q(o['muat'])} ÷ {q(1 - BALLAST[v])} = {q(o['total'])}",
         *[f"{q(o['total'])} × {q(STD[(v, m)])} × {q(1 + SELISIH[m])} = {q(o['pakai'][m])}" for m in M]] for v in V for o in [OPS[t][v]]])
    w(f'### {s}.4 Pembelian dan persediaan input (K-22, K-23)')
    tb(['Input', 'Pemakaian', 'Target = pemakaian bulan berikut × hari stok ÷ hari kalender', 'Dibeli = maks(0; pemakaian + target − stok awal)', 'Stok akhir', 'Nilai pembelian', 'Harga rata-rata', 'Nilai dipakai', 'Saldo akhir'],
       [[m, q(n['pakai']), f"{q(n['pakai_n'])} × {DIO[m]} ÷ {D} = {q(n['target'])}", f"maks(0; {q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['mau'])}) = {q(n['beli'])}",
         q(n['akhir']), f"{q(n['beli'])} × {n0(n['harga'])} = {n2(n['beli_rp'])}", f"({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}",
         n2(n['nilai_pakai']), n2(n['ev'])] for m in M for n in [INV[t][m]]])
    w(f"Pembelian input operasi = {n2(x['beli_b'])}. Persediaan akhir = {n2(x['pers'])}.")
    w()
    w(f'### {s}.5 Biaya kapal per kelas (K-23..K-27)')
    tb(['Kelas', 'Bunker', 'Pelumas', 'Uang jalan (× indeks)', 'Pelabuhan dan agen (× indeks)', 'Penanganan (× indeks)', 'Carteran masuk', 'Servis = (hari layar total × per hari + kapal × per bulan) × indeks', 'Perbaikan darurat', 'Klaim pulih'],
       [[v, f"{q(OPS[t][v]['pakai'][BBM])} × {q(INV[t][BBM]['avg'])} = {n2(b['bbm'])}", f"{q(OPS[t][v]['pakai'][OLI])} × {q(INV[t][OLI]['avg'])} = {n2(b['awat'])}",
         f"({jml([(z(c)['sendiri'], Lc('L2.E6.UJ_LAYANAN', v, c)) for c in C])}) → {n2(b['uj'])}", f"({jml([(z(c)['sendiri'], Lc('L3.OPS38.PELABUHAN_VOYAGE', v, c)) for c in C])}) → {n2(b['rute'])}",
         f"({jml([(z(c)['sendiri'], z(c)['mef'], Lc('L2.E6.TARIF_TANGANI', v, c)) for c in C])}) → {n2(b['tangani'])}", f"{jml([(z(c)['sub'], Lc('L2.E6.TARIF_VENDOR', v, c)) for c in C])} = {n2(b['vendor'])}",
         f"({q(OPS[t][v]['total'])} × {n0(SERVIS_KM[v])} + {q(FL[t][v]['sedia'])} × {n0(SERVIS_UNIT[v])}) → {n2(b['servis'])}", n0(b['rusak']), f"× {pc(KLAIM_PULIH[v])} = {n0(b['pulih'])}"]
        for v in V for b, z in [(BO[t][v], lambda c, v=v: REV[t][(v, c)])]])
    w(f"Kasbon = {n2(x['uj'])} × {HARI_KASBON} ÷ {D} = {n2(x['kasbon'])}.")
    w(f"Piutang klaim asuransi (K-27) = klaim bulan ini {n2(x['pulih'])} × min(1; {q(HARI_KLAIM)} ÷ {D}) = {n2(x['pklaim_ini'])}" + (f", ditambah klaim bulan lalu {n2(x['pulih_lalu'])} × min(1; {q(x['lebih'])} ÷ {x['D_lalu']}) = {n2(x['pklaim_lalu'])}" if x['D_lalu'] else ', tanpa bagian bulan lalu (saldo pembuka dianggap cair seluruhnya)') + f"; saldo **{n2(x['pklaim'])}**. Cek hari klaim (memo) {q(x['cek_klaim'])}.")
    w()
    w(f'### {s}.6 Aset kelolaan engine (K-28, K-28a, K-28b)')
    tb(['Kelas', 'Docking: saldo awal', 'Pengeluaran', 'Amortisasi pengeluaran baru', 'Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi)', 'Saldo akhir'],
       [[v, n2(e['d0']), n0(e['bayar']), (' + '.join(f"{n0(DOCK_BAYAR[(v, tb_)])} ÷ {DOCK_INTERVAL[v]}" for tb_, _ in e['cic_d']) + f" = {n2(e['am_baru'])}") if e['cic_d'] else '0',
         (f"min({n0(DOCK0[v])} ÷ {q(DOCK_SISA[v])}; {n2(e['dsisa0'])}) = {n2(e['am_buka'])}" if v in DOCK_SISA else '0'),
         f"{n2(e['d0'])} + {n0(e['bayar'])} − {n2(e['amort'])} = {n2(e['dsaldo'])}"] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Unit kelolaan awal', 'Dibeli × harga', 'Dilepas = min(isian; unit awal)', 'Nilai buku per unit', 'Nilai buku dilepas', 'Hasil kas', 'Laba (rugi) pelepasan'],
       [[v, q(e['uk0']), (f"{q(e['ubeli'])} × {n0(HARGA_BELI_UNIT[v])} = {n0(e['beli_rp'])}" if e['ubeli'] else '0'),
         f"min({q(e['isi'])}; {q(e['uk0'])}) = {q(e['lepas_u'])}",
         (f"{n2(e['nb0'])} ÷ {q(e['uk0'])} = {n2(e['nb_unit'])}" if e['uk0'] else '0 (unit awal nol)'), n2(e['nb_lepas']),
         (f"{q(e['lepas_u'])} × {n0(HARGA_JUAL_LEPAS[v])} = {n0(e['hasil'])}" if e['isi'] else '0'), n2(e['laba'])] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas)', 'Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas)', 'Penyusutan kapal kelolaan', 'Nilai buku akhir = awal + beli − penyusutan − dilepas', 'Unit kelolaan akhir'],
       [[v, (f"min({n2(e['dasar'])} ÷ {q(UNIT_SISA_UMUR[v])} = {n2(e['cicil_buka'])}; {n2(e['batas_a'])}; {n2(e['batas_b'])}) = {n2(e['p_buka'])}" if v in UNIT_SISA_UMUR else '0'),
         (f"min({' + '.join(f'{n0(FL[tb_][v]['beli'] * HARGA_BELI_UNIT[v])} ÷ {UMUR_EKONOMIS[v]}' for tb_, _ in e['cic_u'])} = {n2(e['cicil_baru'])}{' − ' + n2(e['kurang_baru']) if e['kurang_baru'] else ''}; {n2(e['batas_baru'])}) = {n2(e['p_baru'])}" if e['cic_u'] else '0'),
         n2(e['peny']), f"{n2(e['nb0'])} + {n0(e['beli_rp'])} − {n2(e['peny'])} − {n2(e['nb_lepas'])} = {n2(e['nb'])}", q(e['uk'])] for v in V for e in [EA[t][v]]])
    for v in V:
        e = EA[t][v]
        if e['lepas_u']:
            w(f"Pelepasan {v}: porsi unit dilepas = {q(e['lepas_u'])} ÷ {q(e['uk0'])} = {q(e['porsi'])}; dasar saldo pembuka {n2(e['dasar0'])} × (1 − porsi) = {n2(e['dasar'])}; sisa saldo pembuka {n2(e['usisa0'])} × (1 − porsi) = {n2(e['batas_a'])}; harga perolehan pembelian yang ikut dilepas = porsi × {n2(e['bruto0'])} = {n2(e['bruto_lepas'])}. Porsi yang dilepas tidak disusutkan sejak bulan ini (K-28a).")
            w()
    w(f"Aset tetap kelolaan engine = docking {n2(x['dock_saldo'])} + kapal kelolaan {n2(x['nb_unit'])} = {n2(x['kelola'])}.")
    w()
    w(f'### {s}.7 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian dan premi awak (K-52): jam awak harian = " + jml([(REV[t][vc]['sendiri'], Lc('L2.E6.JAM_ORANG_LAYANAN', *vc)) for vc in VC]) + f" = {q(Lg['jam'])} jam; upah harian = {q(Lg['jam'])} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}; premi = (" + jml([(REV[t][vc]['sendiri'], Lc('L2.E6.PREMI_LAYANAN', *vc)) for vc in VC]) + f") × {q(IUPAH[t])} = {n2(Lg['premi'])}; jumlah {n2(Lg['upah_hb'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian dan premi', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{q(HC[k])} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['upah_hb']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['upah_hb'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {s}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['lepas_h'])} / {n2(d['lepas_ak'])}" if d['lepas_h'] else '-'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs)})^−{SEWA_MASA}) ÷ {q(rs)} × (1 + {q(rs)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}. Porsi pokok {n2(ls['pokok'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok = {n0(SEWA_BAYAR)} − {n2(ls['bunga'])} = {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PP[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
    w()
    w(f"Penyusutan per tujuan: PABRIK {n2(peny_tuj(t, 'PABRIK'))} (ke pool 3), JUAL {n2(peny_tuj(t, 'JUAL'))}, UMUM {n2(peny_tuj(t, 'UMUM'))}.")
    w()
    w(f'### {s}.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)')
    w(f"Asuransi armada = (" + ' + '.join(f"{q(FL[t][v]['sedia'])} × {n0(PREMI_UNIT[v])}" for v in V) + f") ÷ 12 × {q(I, 9)} = {n2(c_['asuransi'])}.")
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{g_} {n0(POOL_TARIF[g_][i])} × {q(c_['uhs_tot'])} × {q(I, 9)} = {n2(c_['gerak'][g_])}" for g_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    w(f"Utilisasi armada (K-31) = unit-hari terpakai ({' + '.join(q(CO[t][v]['terpakai']) for v in V)} = {q(c_['terpakai_tot'])}) ÷ unit-hari siap {q(c_['uhs_tot'])} = {q(c_['util'], 9)}. Faktor serap = min(1; {q(c_['util'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + V,
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][v]['alok'][g_]) for v in V] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][v]['ovh_alok']) for v in V]])
    w(f"Alokasi memakai porsi orang-hari siap ({' / '.join(pc(FL[t][v]['ohs'] / c_['ohs_tot']) for v in V)}) untuk pool 1, 2, 9 dan porsi unit-hari siap ({' / '.join(pc(FL[t][v]['uhs'] / c_['uhs_tot']) for v in V)}) untuk pool 3–8. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    tb(['Kelas', 'Upah awak = SDM LANGSUNG × porsi kebutuhan awak', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Overhead per kelas', 'Bunker', 'Pelumas', 'Servis', 'Perbaikan darurat', 'Uang jalan + rute + penanganan', 'Carteran masuk', 'Amortisasi docking', 'Penyusutan kapal kelolaan', 'Beban pokok per kelas'],
       [[v, f"{n2(Lg['tot'])} × {q(FL[t][v]['awak'])} ÷ {q(c_['awak_tot'])} = {n2(k_['upah'])}", n2(k_['ovh_alok']),
         f"{n2(c_['gerak_tot'])} × {q(FL[t][v]['uhs'])} ÷ {q(c_['uhs_tot'])} = {n2(k_['ovh_gerak'])}", n2(k_['ovh']), n2(b['bbm']), n2(b['awat']), n2(b['servis']),
         n0(b['rusak']), n2(b['uj'] + b['rute'] + b['tangani']), n2(b['vendor']), n2(e['amort']), n2(e['peny']), n2(k_['hpp'])]
        for v in V for k_, b, e in [(CO[t][v], BO[t][v], EA[t][v])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][v]['hpp'] for v in V], n2)} + menganggur {n2(c_['idle'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) = " + jml([(VOL_C[t][c], KIRIM_UNIT[c]) for c in C]) + f" = {n2(x['kirim'])}; komisi (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in C if KOMISI_PCT[c]) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w(f"- Cadangan kerugian piutang akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL[t])} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} + klaim pulih {n2(x['pulih'])} + laba (rugi) pelepasan kapal kelolaan {n2(x['laba_lepas_unit'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + docking {n2(x['amort_dock'])} + kapal kelolaan {n2(x['peny_unit'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA[KI])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA[RK])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA[t])} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif {n2(x['lsp_ytd'])} + koreksi kumulatif {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini bulan ini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = saldo bulan lalu {n0(x['pt0'])} − saldo bulan ini {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(PKENA[c])}" for c in C) + f") × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif {n2(x['pool_tunai'])} + servis {n2(x['servis'])} + rute {n2(x['rute'])} + penanganan {n2(x['tangani'])} + carteran masuk {n2(x['vendor'])} + perbaikan darurat {n0(x['rusak'])} = {n2(x['ovh_tunai'])}. Uang jalan {n2(x['uj'])} tidak termasuk (dibayar tunai lewat kasbon, K-24).")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + overhead tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (input {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])} + docking {n0(x['dock_bayar'])} + pembelian unit {n0(x['beli_unit'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).' if x['ppn_akhir'] < 0 else ' (kurang bayar).'))
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25[t])} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84 dan K-96).' if x['pph_akhir'] < 0 else '.'))
    w()
    w(f'### {s}.12 Modal kerja (K-90..K-96)')
    w('- Piutang: ' + '; '.join(f"{c} {n2(x['neto_c'][c])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f"; jumlah {n2(sum(x['piut'].values()))}; cadangan {n2(sum(x['ckpn'].values()))}.")
    w(f"- Utang usaha = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {DPO_B} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL[t])} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + kasbon {n2(x['kasbon'])} + piutang klaim {n2(x['pklaim'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n2(x['ub'])} + utang lain {n2(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan register {n2(x['laba_lepas'])} − laba (rugi) pelepasan unit {n2(x['laba_lepas_unit'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan register {n0(x['hasil'])} + hasil pelepasan unit {n0(x['hasil_unit'])} − capex {n0(x['capex'])} − docking {n0(x['dock_bayar'])} − pembelian unit {n0(x['beli_unit'])} = **{n0(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: kekurangan {n2(KAS_MIN - x['kas_pre'])}, sisa plafon {n0(PLAFON)} − {n2(x['rk0'])} = {n2(x['sisa_plafon'])}; ditarik {n2(x['rv'])}" + (' (**mentok plafon**, kas akhir di bawah kas minimum)' if x['rv'] == x['sisa_plafon'] and x['rv'] < KAS_MIN - x['kas_pre'] else '')
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = 'tidak ada penarikan atau pelunasan'
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n0(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**. Uji kas metode langsung: penerimaan {n2(x['masuk'])} − pengeluaran {n2(x['keluar'])} memberi kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + aset kelolaan engine {n2(x['kelola'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + akumulasi OCI {n0(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
    w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
kc = list(csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')))
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in kc}
tb(['Pos', 'Label', 'Januari', 'Februari', 'Maret'], [[p, lab[p]] + [n0(kv[(p, t)]) for t in T] for p in lab])
w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
pr = periksa()
names = []
for t, nm, v in pr:
    if nm not in names: names.append(nm)
d_ = {(t, nm): v for t, nm, v in pr}
tb(['Identitas', 'Januari', 'Februari', 'Maret'], [[nm] + [q(d_[(t, nm)]) for t in T] for nm in names])
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah akun neraca = nol dan jumlah akun laba rugi (tanpa `IDLE`) = −laba bersih kumulatif tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
