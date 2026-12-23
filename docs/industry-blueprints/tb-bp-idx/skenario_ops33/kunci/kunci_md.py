# Membangkitkan KUNCI.md OPS-33 dari hitungan pecahan yang sama dengan kunci.csv.
exec(open('/home/claude/skenario_ops33/kunci/tulis.py', encoding='utf-8').read().split("if __name__ == '__main__':\n    prr")[0])
L = []
def w(s=''): L.append(s)
def n(x, d=2): return fmt(x, d)
def n0(x): return fmt(rnd(x), 0)
def n4(x): return fmt(x, 4)
def q(x):
    s = f"{float(F(x)):,.6f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tiga(f_): return ' / '.join(f_(t) for t in T)
def jml(xs, f_=n0): return ' + '.join(f_(v) for v in xs)

w('# KUNCI OPS-33: restoran satu outlet rekaan dengan gudang bahan, dapur, dan ruang makan (REKAAN)'); w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-33 dan `masukan/` apa adanya, tanpa melihat registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Urutan langkah mengikuti K-248.'); w()
w('## 1. Cerita bisnis'); w()
w('Satu restoran punya tiga kegiatan dalam satu entitas. **Gudang** membeli daging, sayur, dan bahan kering, lalu mengirimnya ke dapur pada biaya rata-rata tanpa laba. **Dapur** memasak tiga kelompok menu untuk tamu dine-in, take-away, dan delivery online (platform memotong komisi 20%). **Ruang makan** menerima tamu di dua zona dan menagih biaya layanan per cover; jumlah tamu yang duduk menentukan porsi dine-in dapur. Penjualan gudang ke dapur dieliminasi sekali di lapis umum.'); w()
w('Januari normal, Februari sepi, Maret ramai. Ketiga engine bekerja di bawah kapasitas normal di Januari dan Februari sehingga timbul beban menganggur; di Maret ruang makan mencapai okupansi normal. Februari: oven baru dibeli dan dipakai, pinjaman 150 juta cair, pesangon dibayar. Maret: sewa ruko outlet kedua dimulai, kendaraan lama dijual rugi, THR, PPh 29, dan dividen dibayar.'); w()

w('## 2. Angka masukan dalam bahasa biasa'); w()
w('### 2.1 Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Indeks upah'], [[NB[t], DAYS[t], q(HK[t]), pc(N('L1.1.INFLASI', t)), f'{float(IINF[t]):.8f}'.replace('.', ','), q(IUPAH[t])] for t in T])
w('### 2.2 Ruang makan')
tb(['Zona', 'Transaksi Jan / Feb / Mar', 'Cover per transaksi', 'Kursi tersedia Jan / Feb / Mar', 'Hari jual Jan / Feb / Mar', 'Putaran per hari', 'Biaya layanan', 'Jam orang; jam alat per cover', 'Listrik per cover', 'Luas per kursi'],
   [[z, tiga(lambda t: q(RM[t][z]['tx'])), q(RM[T[0]][z]['cpt']), tiga(lambda t: q(RM[t][z]['kursi'])), tiga(lambda t: q(RM[t][z]['hari'])), q(RM[T[0]][z]['putar']), n0(RM[T[0]][z]['tarif']),
     q(N('L2.E5.JAM_ORANG_UNIT', t=z)) + '; ' + q(N('L2.E5.JAM_ALAT_UNIT', t=z)), q(N('L2.E5.ENERGI_UNIT', t=z, j=J5[0])), q(N('L2.E5.LUAS_UNIT', t=z))] for z in Z5])
w('Perlengkapan meja 0,5 satuan per cover, harga 1.200, stok 10 hari.'); w()
w('### 2.3 Menu dan resep')
w('Transaksi take-away ' + tiga(lambda t: q(N(L3 + 'TRANSAKSI_TAKE_AWAY', t))) + '; delivery ' + tiga(lambda t: q(N(L3 + 'TRANSAKSI_DELIVERY', t))) + '. Diskon 10% hanya delivery; void 0,5% hanya dine-in; komisi 20%.'); w()
tb(['Menu', 'Porsi per cover / transaksi take-away / transaksi delivery', 'Harga dine-in / take-away / delivery', 'Susut persiapan'] + B2,
   [[p, ' / '.join(q(N(L3 + i_, p=p)) for i_ in ('PORSI_PER_COVER', 'PORSI_TX_TA', 'PORSI_TX_DLV')), ' / '.join(n0(N(L3 + 'HARGA_MENU', p=p, c=c)) for c in C2), pc(N(L3 + 'LOSS_PREP_PCT', p=p))] + [q(N(L3 + 'GRAMASI', p=p, m=m)) for m in B2] for p in M2])
tb(['Bahan dapur', 'Asal', 'Porsi berlebih', 'Hari stok', 'Stok awal', 'Saldo awal Rp'],
   [[m, BD[T[0]][m]['asal'] + (' (' + BD[T[0]][m]['prod'] + ')' if BD[T[0]][m]['prod'] else ''), pc(N(L3 + 'OVERPORSI_PCT', m=m)), q(N('L2.E2.DIO_BAHAN', m=m)), q(BD[T[0]][m]['st0']), n0(BD[T[0]][m]['sv'])] for m in B2])
w('### 2.4 Gudang')
tb(['Bahan', 'Harga beli Jan / Feb / Mar', 'Hari stok (tunggu + siklus + par)', 'Ditolak saat terima', 'Waste', 'Dibuang', 'Stok awal kg', 'Saldo awal Rp'],
   [[p, tiga(lambda t: n0(GD[t][p]['h'])), q(GD[T[0]][p]['hari']), pc(GD[T[0]][p]['tol']), pc(N(L3 + 'WASTE_PCT', p=p)), pc(N(L3 + 'HAPUS_UMUR_PCT', p=p)), q(GD[T[0]][p]['su']), n0(GD[T[0]][p]['sv'])] for p in B1])
w('### 2.5 SDM')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur'], [[k, q(N('L1.9.HC_DASAR', k=k)), n0(N('L1.9.GAJI_POKOK', k=k)), n0(N('L1.9.TUNJANGAN', k=k)), pc(N('L1.9.LEMBUR_PCT', k=k))] for k in K])
w('### 2.6 Saldo pembuka')
o = OPEN
tb(['Pos', 'Rp'], [['Kas', n0(o['kas'])], ['Piutang − cadangan', f"{n0(o['piut'])} − {n0(o['ckpn'])}"], ['Persediaan (gudang + dapur + ruang makan)', n0(o['pers'])], ['Biaya dibayar di muka', n0(o['pre'])],
   ['Nilai buku aset tetap', n0(o['fa'])], ['Pajak tangguhan', n0(o['pt'])], ['**Jumlah aset**', f"**{n0(o['aset'])}**"],
   ['Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN)', jml([o[k_] for k_ in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn')]) + ' = ' + n0(o['mkl'])],
   ['Pinjaman', n0(o['ki'] + o['rk'])], ['Modal + saldo laba', f"{n0(o['modal'])} + {n0(o['sl'])}"], ['**Liabilitas + ekuitas**', f"**{n0(o['liab'] + o['modal'] + o['sl'])}**"]])
w('Input lain (tarif pajak, hari, aset, sewa, pinjaman, dan sebagainya) tampak di langkah hitung.'); w()

for no, t in enumerate(T, 3):
    x = R[t]; s = x['s']; o = x['o']; D = DAYS[t]; I = IINF[t]; g = CG[t]; d2 = DP[t]; c1, c2, c5 = (CO[t][e] for e in ('E1', 'E2', 'E5')); tn = nx(t)
    w(f'## {no}. Hitungan {NB[t]} 2027 ({D} hari kalender, {q(HK[t])} hari kerja)'); w()
    w(f'### {no}.1 Cover (K-210, K-211, K-220, K-221)')
    tb(['Zona', 'Permintaan', 'Kapasitas = kursi × hari × putaran', 'Terlayani = min', 'Biaya layanan', 'Energi langsung (K-228)'],
       [[z, f"{q(v['tx'])} × {q(v['cpt'])} = {q(v['minta'])}", f"{q(v['kursi'])} × {q(v['hari'])} × {q(v['putar'])} = {q(v['kap'])}", f"**{q(v['cov'])}**", f"× {n0(v['tarif'])} = **{n0(v['neto'])}**",
         f"{q(v['cov'])} × {q(N('L2.E5.ENERGI_UNIT', t, t=z, j=J5[0]))} × 1.500 × indeks = {n0(v['energi'])}"] for z, v in RM[t].items()])
    w(f"Okupansi total = {q(COVER[t])} ÷ {q(sum(v['kap'] for v in RM[t].values()))} = **{q(OKUP[t])}**."); w()
    w(f'### {no}.2 Porsi dan pendapatan menu (K-110 sampai K-118)')
    tb(['Menu', 'Saluran', 'Porsi', 'Kotor = porsi × harga', 'Diskon', 'Void', 'Neto'],
       [[p, c, q(v['v']), f"× {n0(v['h'])} = {n0(v['kot'])}", n0(v['pot']), n0(v['ret']), f"**{n0(v['neto'])}**"] for (p, c), v in REV[t].items()])
    w('Volume jual = produksi: ' + '; '.join(f'{p} **{q(JUAL2[t][p])}**' for p in M2) + f". Komisi platform = {n0(NETO[t]['delivery online'])} × 20% = **{n0(KOMISI[t])}**."); w()
    w(f'### {no}.3 Jam dan utilisasi dapur (K-120 sampai K-122)')
    tb(['Menu', 'Masuk persiapan = produksi ÷ (1 − susut)', 'Jam alat', 'Jam kru', 'Energi proses (K-128)'], [[p, n4(d2['masuk'][(p, PREP)]), n4(d2['ja_p'][p]), n4(d2['jo_p'][p]), n0(d2['energi'][p])] for p in M2])
    tb(['Stasiun', 'Jam tersedia', 'Jam alat', 'Utilisasi'], [[k, q(d2['avail'][k]), n4(sum(d2['ja'][(p, k)] for p in M2)), q(d2['util'][k])] for k in S2])
    w(f'### {no}.4 Bahan dapur (K-124 sampai K-127, K-242)')
    tb(['Bahan', 'Pemakaian', 'Target = pakai bulan berikut × hari ÷ kalender', 'Beli = pakai + target − stok awal', 'Harga', 'Beli Rp', 'Harga rata-rata = (saldo awal + beli) ÷ (stok awal + beli)', 'Pakai Rp', 'Saldo akhir'],
       [[m, n4(v['pakai']), f"{n4(DP[tn]['pakai'][m])} × {q(N('L2.E2.DIO_BAHAN', t, m=m))} ÷ {D} = {n4(v['target'])}", f"{n4(v['pakai'])} + {n4(v['target'])} − {n4(v['st0'])} = **{n4(v['beli'])}**", n4(v['h']), n0(v['beli_rp']),
         f"({n0(v['sv'])} + {n0(v['beli_rp'])}) ÷ ({n4(v['st0'])} + {n4(v['beli'])}) = {n4(v['rata'])}", n0(v['pakai_rp']), f"**{n0(v['ev'])}**"] for m, v in BD[t].items()])
    w(f'### {no}.5 Gudang (K-10, K-24 sampai K-28)')
    tb(['Bahan', 'Kiriman', 'Waste; dibuang (kg)', 'Target = kiriman bulan berikut × hari ÷ kalender', 'Layak', 'Dibeli', 'Beli Rp', 'Klaim ditolak'],
       [[p, n4(v['jual']), f"{n4(v['susut'])}; {n4(v['buang'])}", f"{n4(JUAL1[tn][p])} × {q(v['hari'])} ÷ {D} = {n4(v['target'])}", f"{n4(v['jual'])} + {n4(v['susut'] + v['buang'])} + {n4(v['target'])} − {n4(v['su'])} = {n4(v['layak'])}",
         f"÷ (1 − {pc(v['tol'])}) = **{n4(v['beli'])}**", f"× {n0(v['h'])} = {n0(v['beli_rp'])}", n0(v['klaim'])] for p, v in GD[t].items()])
    tb(['Bahan', 'Biaya rata-rata per kg', 'Beban pokok terkirim = penjualan internal', 'Beban waste', 'Beban dibuang', 'Saldo akhir Rp'],
       [[p, f"({n0(v['sv'])} + {n0(v['beli_rp'])} − {n0(v['klaim'])}) ÷ ({n4(v['su'])} + {n4(v['layak'])}) = **{n4(v['avg'])}**", n0(v['hpp']), n0(v['b_susut']), n0(v['b_buang']), f"**{n0(v['ev'])}**"] for p, v in GD[t].items()])
    w(f'Penjualan internal = {jml([v["hpp"] for v in GD[t].values()])} = **{n0(INTERNAL[t])}** (dieliminasi sekali).'); w()
    tb(['Aktivitas', 'Unit ditangani', 'Rasio jam alat', 'Rasio unit', 'Rasio jam orang', 'Utilisasi = terbesar'],
       [[k, n4(sum(g['ua'][(p, k)] for p in B1)), q(g['r1'][k]), q(g['r2'][k]), q(g['r3'][k]), f"**{q(g['util'][k])}**"] for k in S1])
    w(f"Utilisasi ruang = {n4(sum(v['ruang'] for v in GD[t].values()))} ÷ 60 = {q(g['uruang'])}."); w()
    w(f'### {no}.6 Perlengkapan meja (K-224, K-226)')
    for m, v in BP5[t].items(): w(f"Pakai {q(v['pakai'])}; target {n4(v['target'])}; beli {q(v['pakai'])} + {n4(v['target'])} − {n4(v['st0'])} = {n4(v['beli'])} × 1.200 = **{n0(v['beli_rp'])}**; pakai Rp {n0(v['pakai_rp'])}; saldo akhir **{n0(v['ev'])}**.")
    w()
    w(f'### {no}.7 Biaya SDM (K-51 sampai K-58)')
    tb(['Kelompok', 'Dasar upah', 'Gaji = orang × dasar × (1 + lembur)', 'THR', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, n0(v['dasar']), f"{q(v['hc'])} × {n0(v['dasar'])} × {q(1 + N('L1.9.LEMBUR_PCT', t, k=k))} = {n0(v['gaji'])}", n0(v['thr']), n0(v['bon']), jml(v['iur'].values()) + ' = ' + n0(v['bpjs']), f"**{n0(v['tot'])}**", n0(v['ug']), n0(v['ub']), n0(v['thr_ak'])] for k, v in SD[t].items()])
    w(f'### {no}.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)')
    tb(['Aset', 'Tujuan', 'Penyusutan = (harga − sisa) ÷ umur', 'Harga akhir', 'Akumulasi akhir', 'Laba (rugi) lepas'],
       [[a_, TUJ[a_], (f"({n0(v['h'])} − {n0(v['sisa'])}) ÷ {q(v['umur'])} = {n0(v['peny'])}" if v['peny'] else '0'), n0(v['h']), n0(v['ak']), n0(v['laba'])] for a_, v in FA[t].items()])
    for l, v in LS[t].items():
        if v['bayar']: w(f"{l.capitalize()}: nilai kini 36 × 25.000.000 di muka pada 11% ÷ 12 = {n0(v['pv'])}; penyusutan ÷ 36 = {n0(v['peny'])}; aset hak guna akhir **{n0(v['rou'])}**; liabilitas {n0(v['pv'])} − 25.000.000 = **{n0(v['liab'])}**; bunga 0.")
        else: w(f'{l.capitalize()}: belum mulai, nol.')
    v = PP[t]; w(f"Penyusutan bertujuan PABRIK = **{n0(peny_tuj(t, 'PABRIK'))}**. Biaya dibayar di muka = {n0(v['awal'])} + {n0(v['bayar'])} − {n0(v['amort'])} = {n0(v['akhir'])}."); w()
    w(f'### {no}.9 Pool, faktor serap, dan alokasi')
    for e, nm in (('E1', 'Gudang'), ('E2', 'Dapur'), ('E5', 'Ruang makan')):
        c = CO[t][e]
        w(f"**{nm}** (porsi biaya bersama {pc(c['ps'])}; faktor serap = min(1; {q(c['acuan'])} ÷ {q(N(NORM_ID[e], t))}) = **{q(c['fs'])}**)"); w()
        tb(['Pool', 'Nilai', 'Variabel', 'Tetap terserap', 'Menganggur'] + OBJ[e], [[gg, n0(c['pool'][gg]), n0(c['var'][gg]), n0(c['serap'][gg]), n0(c['pool'][gg] - c['var'][gg] - c['serap'][gg])] + [n0(c['alok'][ob][gg]) for ob in OBJ[e]] for gg in GE[e]]
           + [['**Jumlah**', n0(sum(c['pool'].values())), n0(sum(c['var'].values())), n0(sum(c['serap'].values())), f"**{n0(c['idle'])}**"] + [f"**{n0(c['ovh'][ob])}**" for ob in OBJ[e]]])
        w('Jam orang: ' + '; '.join(f"{ob} {n4(c['bs']['jo'][ob])}" for ob in OBJ[e]) + f". Upah langsung = {n0(SD[t]['LANGSUNG']['tot'])} × {q(c['ps'])} × porsi jam orang: " + '; '.join(f"{ob} **{n0(c['upah'][ob])}**" for ob in OBJ[e]) + '.'); w()
    w(f'### {no}.10 Beban pokok (K-37, K-137, K-237, K-243)')
    tb(['Menu', 'Bahan', 'Upah', 'Energi', 'Overhead', 'Biaya produksi', 'Per porsi'], [[p, n0(c2['bahan'][p]), n0(c2['upah'][p]), n0(d2['energi'][p]), n0(c2['ovh'][p]), n0(c2['prod'][p]), f"**{n4(c2['unit'][p])}**"] for p in M2])
    tb(['Zona', 'Perlengkapan', 'Upah', 'Energi', 'Overhead', 'Beban pokok'], [[z, n0(c5['bahan'][z]), n0(c5['upah'][z]), n0(RM[t][z]['energi']), n0(c5['ovh'][z]), f"**{n0(c5['hpp'][z])}**"] for z in Z5])
    w(f"- Gudang = terkirim {n0(INTERNAL[t])} + waste {n0(c1['susut'])} + dibuang {n0(c1['buang'])} + layan {n0(sum(c1['layan'].values()))} + menganggur {n0(c1['idle'])} = **{n0(c1['total'])}**")
    w(f"- Dapur = menu {n0(sum(c2['prod'].values()))} + menganggur {n0(c2['idle'])} = **{n0(c2['total'])}**")
    w(f"- Ruang makan = zona {n0(sum(c5['hpp'].values()))} + menganggur {n0(c5['idle'])} = **{n0(c5['total'])}**")
    w(f"- Beban pokok laporan = {n0(c1['total'])} + {n0(c2['total'])} + {n0(c5['total'])} − {n0(INTERNAL[t])} = **{n0(x['hpp'])}**"); w()
    w(f'### {no}.11 Beban penjualan, beban umum, laba rugi (K-42 sampai K-45, K-100)')
    w(f"- Beban penjualan = promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan {n0(x['peny_jual'])} + kerugian piutang {n0(x['bck'])} + komisi platform {n0(KOMISI[t])} = **{n0(x['bj'])}**")
    w(f"- Beban umum = tunai 63.900.000 × indeks = {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan {n0(x['peny_umum'])} + imbalan kerja {n0(x['imbal'])} + amortisasi {n0(PP[t]['amort'])} = **{n0(x['bu'])}**")
    w(f"- Pendapatan bersih = {' + '.join(f'{c} {n(NETO[t][c])}' for c in C2)} = **{n(x['pend'])}**; laba kotor = **{n0(x['pend'] - x['hpp'])}**")
    w(f"- Lain-lain = pelepasan {n0(x['lepas'])} + lain {n0(x['ll'])} = {n0(x['lain'])}; laba usaha = {n0(x['pend'] - x['hpp'])} − {n0(x['bj'])} − {n0(x['bu'])} + ({n0(x['lain'])}) = **{n0(x['ebit'])}**; penyusutan total {n0(x['peny'])}; EBITDA **{n0(x['ebit'] + x['peny'])}**")
    w(f"- Beban keuangan = {n0(o['ki'])} × 11% ÷ 12 = {n0(x['b_ki'])} − {n0(x['pb'])} = **{n0(x['keu'])}**; laba sebelum pajak **{n0(x['lsp'])}**")
    w(f"- PPh berjalan = ({n0(x['lsp_y'])} + koreksi {n0(x['kor_y'])}) × 22% = {n0(x['pph_y'])}; bulan ini **{n0(x['pph'])}**; pajak tangguhan {n0(x['b_pt'])}; **laba bersih {n0(x['lb'])}**"); w()
    w(f'### {no}.12 PPN dan utang PPh (K-80 sampai K-84)')
    w(f"- PPN keluaran = {n(x['pend'])} × 11% = **{n0(x['ppn_k'])}**")
    w(f"- Pembelian bersih = gudang {n0(x['beli_bruto']['E1'])} + dapur {n0(x['beli_bruto']['E2'])} + ruang makan {n0(x['beli_bruto']['E5'])} − internal {n0(INTERNAL[t])} = **{n0(x['beli'])}**")
    w(f"- Biaya tunai engine = {n0(c1['biaya_tunai'])} + {n0(c2['biaya_tunai'])} + {n0(c5['biaya_tunai'])} = {n0(x['tunai'])}; dasar non-bahan = {n0(x['ga_tot'])} + {n0(x['tunai'])} + {n0(x['promosi'])} + {n0(x['listing'])} + {n0(KOMISI[t])} = **{n0(x['dasar'])}**")
    w(f"- PPN masukan = ({n0(x['beli'])} + {n0(x['dasar'])} + belanja modal {n0(x['capex'])}) × 11% × 0,9 = **{n0(x['ppn_m'])}**")
    w(f"- Saldo PPN = {n0(o['ppn'])} + {n0(x['ppn_k'])} − {n0(x['ppn_m'])} − setoran {n0(x['setor'])} = **{n0(s['ppn'])}**")
    w(f"- Utang PPh = {n0(o['pph'])} + {n0(x['pph'])} − {n0(x['pph25'])} − {n0(x['pph29'])} = **{n0(s['pph'])}**"); w()
    w(f'### {no}.13 Modal kerja (K-90 sampai K-96)')
    w('- Piutang: ' + '; '.join(f"{c} {n0(NETO[t][c])} × 1,11 × {q(N('L1.14.DSO', t, c=c))} ÷ {D} = {n0(x['piut_c'][c])}" for c in C2) + f"; jumlah **{n0(s['piut'])}**; cadangan {n0(s['ckpn'])}")
    w(f"- Persediaan = gudang {n0(sum(v['ev'] for v in GD[t].values()))} + dapur {n0(sum(v['ev'] for v in BD[t].values()))} + perlengkapan {n0(sum(v['ev'] for v in BP5[t].values()))} = **{n0(s['pers'])}**")
    w(f"- Aset modal kerja = {n0(s['piut'])} − {n0(s['ckpn'])} + {n0(s['pers'])} + {n0(PP[t]['akhir'])} = **{n0(s['mka'])}**")
    w(f"- Utang usaha = {n0(x['beli'])} × 1,099 × 14 ÷ {D} = **{n0(s['ub'])}**; utang lain-lain = {n0(x['dasar'])} × 1,099 × 30 ÷ {D} = **{n0(s['ul'])}**; akrual = ({n0(x['ga_tot'])} + {n0(x['tunai'])}) × 5 ÷ {D} = **{n0(s['akr'])}**")
    w(f"- Imbalan kerja = {n0(o['imb'])} + {n0(x['imbal'])} − {n0(x['pesangon'])} = {n0(s['imb'])}")
    w('- Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN) = ' + jml([s[k_] for k_ in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn')]) + f" = **{n0(s['mkl'])}**"); w()
    w(f'### {no}.14 Arus kas dan neraca (K-71, K-102, K-103)')
    w(f"- Operasi = {n0(x['lb'])} + penyusutan {n0(x['peny'])} + pajak tangguhan {n0(x['b_pt'])} − laba lepas ({n0(x['lepas'])}) − kenaikan aset modal kerja ({n0(s['mka'] - o['mka'])}) + kenaikan liabilitas modal kerja ({n0(s['mkl'] - o['mkl'])}) = **{n0(x['op'])}**")
    w(f"- Investasi = {n0(x['hasil'])} − {n0(x['capex'])} = **{n0(x['inv'])}**; pendanaan = {n0(x['cair'])} − {n0(x['angs'])} − pokok sewa {n0(x['pokok'])} − dividen {n0(x['div'])} = **{n0(x['fin0'])}**; revolver {n0(x['rv'])} (kas sebelum revolver {n0(x['kas_pre'])}, di atas 250.000.000)")
    w(f"- Kas akhir = {n0(o['kas'])} + ({n0(x['net'])}) = **{n0(s['kas'])}**; hitungan kas metode langsung = {n0(x['kas_langsung'])}")
    w(f"- Aset = kas {n0(s['kas'])} + modal kerja {n0(s['mka'])} + aset tetap ({n0(x['fa_h'])} − {n0(x['fa_ak'])}) + hak guna {n0(x['rou'])} + pajak tangguhan {n0(s['pt'])} = **{n0(x['aset'])}**")
    w(f"- Liabilitas = {n0(s['mkl'])} + pinjaman {n0(s['ki'] + s['rk'])} + sewa {n0(x['ls'])} = **{n0(x['liab'])}**; ekuitas = {n0(s['modal'])} + {n0(s['sl'])} = **{n0(x['ek'])}**; jumlah **{n0(x['liab'] + x['ek'])}**"); w()

no = 3 + len(T)
w(f'## {no}. Ringkasan pos laporan'); w()
LB = {r['id']: r['label_id'] for r in rd('POS-LAPORAN.csv')}
tb(['Pos', 'Nama'] + [NB[t] for t in T], [[k_, LB[k_]] + [n0(POS[t][k_]) for t in T] for k_ in PL])
w(f'## {no + 1}. Saldo akun TB (debit positif, kredit negatif; laba rugi kumulatif)'); w()
w('Hanya akun berisi. Akun lain ditulis nol di `kunci.csv` (KEBIJAKAN O.2). Akun baru KAPITALISASI_BIAYA dan KAPITALISASI_BUNGA bernilai nol dan tidak diberi baris. Jumlah akun neraca = 0 setiap bulan.'); w()
tb(['Akun'] + [NB[t] for t in T], [[k_] + [n0(AKUN[t][k_]) for t in T] for k_ in AKK if any(AKUN[t][k_] for t in T)])
w('Isi dua akun yang berubah di revisi 11, arus bulan itu:'); w()
tb(['Bagian'] + [NB[t] for t in T], [
    ['HPP: beban pokok bahan terkirim gudang (K-28)'] + [n0(INTERNAL[t]) for t in T],
    ['HPP: beban pokok ketiga menu (K-135)'] + [n0(sum(CO[t]['E2']['prod'].values())) for t in T],
    ['HPP: pemakaian perlengkapan meja (K-226)'] + [n0(sum(v['pakai_rp'] for v in BP5[t].values())) for t in T],
    ['BIAYA_DISERAP: upah langsung dapur (K-133)'] + [n0(-sum(CO[t]['E2']['upah'].values())) for t in T],
    ['BIAYA_DISERAP: energi proses dapur (K-128)'] + [n0(-sum(DP[t]['energi'].values())) for t in T],
    ['BIAYA_DISERAP: overhead per menu (K-132)'] + [n0(-sum(CO[t]['E2']['ovh'].values())) for t in T]])
w('Kontrol TB (KEBIJAKAN O.2), kumulatif: jumlah akun laba rugi = − laba bersih + akun IDLE.'); w()
tb(['Butir'] + [NB[t] for t in T], [['Jumlah akun neraca'] + [n0(KONTROL[t][0]) for t in T], ['Jumlah akun laba rugi'] + [n0(KONTROL[t][1]) for t in T],
    ['− laba bersih kumulatif'] + [n0(-KONTROL[t][2]) for t in T], ['Akun IDLE'] + [n0(KONTROL[t][3]) for t in T], ['Selisih'] + [n0(KONTROL[t][1] + KONTROL[t][2] - KONTROL[t][3]) for t in T]])
pr = periksa(); assert not [1 for _, _, v in pr if v != 0]
w(f'## {no + 2}. Pemeriksaan sendiri'); w()
w(f'{len(pr)} pemeriksaan identitas, semua bernilai tepat nol: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih = kas metode langsung; mutasi unit dan rupiah persediaan gudang, dapur, dan ruang makan; pool = alokasi + menganggur; upah langsung habis terbagi; pembelian dapur dari gudang = penjualan internal; biaya bahan menu = pemakaian bahan.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('KUNCI.md', len(L), 'baris')
