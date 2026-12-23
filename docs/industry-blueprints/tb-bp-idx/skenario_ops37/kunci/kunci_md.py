# Membangkitkan KUNCI.md OPS-37 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py). Jalankan sesudah tulis.py.
exec(open('/home/claude/skenario_ops37/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def q2(x): return q(x, 2)
def q4(x): return q(x, 4)
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def plus(terms, f=n0):
    terms = [t_ for t_ in terms]
    return ' + '.join(f(t_) for t_ in terms) if terms else '0'

w('# KUNCI OPS-37: skenario rekaan angkutan barang truk (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung dengan skrip aritmetika penyusun kunci (pecahan penuh) dari `KEBIJAKAN.md` OPS-37 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Trip, ban, dan unit boleh pecahan (K-01).')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah perusahaan angkutan barang rekaan menjalankan empat kelas truk: **truk engkel** (30 unit), **truk tronton** (40), **trailer kontainer** (20), dan **truk tangki** (10). Tiga jenis order dilayani: **kontrak dedicated** (tarif per trip), **order spot** (tarif per ton, sebagian dengan truk vendor), dan **muatan balik** (tarif per ton). Klaim susut dan surcharge BBM berlaku di sel tertentu saja.')
w()
w(f"Januari: 4 truk tronton dibeli (beroperasi mulai Februari), dibiayai pencairan kredit investasi, dan rekening koran hampir tidak berkurang karena kas sebelum rekening koran hanya sedikit di atas kas minimum. Februari: volume turun, utilisasi {q(CO[T[1]]['_']['util'] * 100, 2)}% di bawah kapasitas normal {pc(KAPN)} sehingga timbul beban kapasitas menganggur; 2 truk engkel kelolaan dilepas, rekening koran dilunasi penuh, sewa lahan pool dan peralatan bengkel baru mulai, bonus dibayar. Maret: volume pulih, 2 truk tangki dibeli, THR dan dividen dibayar, kendaraan pemasaran dilepas, dan rekening koran ditarik lagi untuk menjaga kas minimum.")
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], q(LIBUR[t]), q(DAYS[t] - LIBUR[t]), pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario kosong, tidak ada valuta asing.')
w()
w('### Kelas armada (K-10, K-11, K-20, K-21, K-26, K-27, K-29)')
t0 = T[0]
tb(['Kelas', 'Unit 31 Des 2026', 'Hari servis Jan / Feb / Mar', 'Libur tetap jalan', 'Sopir per truk', 'Trip per hari jalan', 'Kapasitas (ton)', 'Porsi jarak balik', 'Perjalanan balik bermuatan', 'Solar per km', 'Ban ÷ umur (km)', 'Pelumas per km', 'Biaya servis ÷ interval km', 'Servis per unit per bulan', 'Premi per unit per tahun', 'Porsi klaim asuransi'],
   [[v, q(FL[t0][v]['sedia']), tri([FL[t][v]['srv'] for t in T]), q(FL[t0][v]['lib']), q(FL[t0][v]['sopir']), q(FL[t0][v]['tph']), q(REV[t0][(v, KD)]['kap']),
     pc(OPS[t0][v]['pb']), pc(OPS[t0][v]['ob']), q(OPS[t0][v]['std'][SOLAR]), f"{q(OPS[t0][v]['jb'])} ÷ {n0(OPS[t0][v]['umur_ban'])}", q(OPS[t0][v]['std'][OLI]),
     f"{n0(OPS[t0][v]['bs'])} ÷ {n0(OPS[t0][v]['ks'])}", n0(OPS[t0][v]['servis_unit']), n0(PREMI_UNIT[v]), pc(BO[t0][v]['kp'])] for v in V])
w('### Kelas armada × jenis order (K-12..K-15, K-24, K-25, K-52)')
tb(['Kelas', 'Jenis order', 'Trip Jan / Feb / Mar', 'Porsi vendor', 'Tarif vendor', 'Tarif per trip kontrak', 'Tarif per ton', 'Ton per trip', 'Surcharge Jan / Feb / Mar', 'Jam lewat × tarif', 'Potongan', 'Susut × rasio klaim', 'Jarak (km)', 'Jam jalan + henti', 'Uang jalan', 'Biaya rute', 'Penanganan per ton', 'Premi sopir'],
   [[v, c, tri([REV[t][(v, c)]['vol'] for t in T]), pc(z['pv']), n0(z['vendt']), n0(z['kontrak']) if z['kontrak'] else 'kosong', n0(z['tton']) if z['tton'] else 'kosong', q(z['ton']),
     tri([REV[t][(v, c)]['sur'] for t in T]), f"{q(z['jl'])} × {n0(z['tl'])}", pc(z['dp']), f"{pc(z['susut'])} × {q(z['tg'])}", q(z['jarak']), f"{q(z['jj'])} + {q(z['jh'])}",
     n0(z['ujt']), n0(z['rutet']), n0(z['tangt']), n0(z['prm'])] for (v, c) in VC for z in [REV[t0][(v, c)]] if z['vol']])
w('Truk tangki × muatan balik kosong seluruhnya.')
w()
w('### Input operasi (K-21..K-23)')
tb(['Input', 'Kelompok', 'Selisih pemakaian', 'Harga beli Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Saldo awal Rp'],
   [[m, KELOMPOK[m], pc(SELISIH[m]), tri([INV[t][m]['harga'] for t in T]), q(DIO[m]), n0(O['stok'][m]), n0(O['pers'][m])] for m in M])
w(f'Hari kasbon {q(HARI_KASBON)}; hari klaim asuransi cair {q(HARI_KLAIM)}.')
w()
w('### Pool biaya armada (K-29..K-31)')
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif per unit-hari siap Jan / Feb / Mar', 'Porsi variabel', 'Basis alokasi'],
   [[j + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g]) if g in POOL_TARIF else '-', pc(POOL_VAR[g]) if POOL_VAR[g] else 'kosong',
     'orang-hari siap' if POOL_BASIS[g] == 'orang' else 'unit-hari siap'] for j, g in enumerate(G)])
w(f'Utilisasi kapasitas normal {pc(KAPN)}; porsi biaya bersama engine 100%.')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, q(HC[k]), n0(GP[k]), n0(TJ[k]), pc(LEMBUR[k]), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'Tarif jam harian Rp {n0(TARIF_JAM)}. THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {q(HBG)}, BPJS belum disetor {q(HBB)}. Imbalan kerja {tri(IMBAL_T.values())}; pesangon {tri(PESANGON.values())}; pengukuran kembali {tri(UKUR_ULANG.values())}.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup {tri(BERSAMA_T.values())} × porsi {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Listing kontrak dedicated {tri([LISTING_T[(KD, t)] for t in T])}. Beban penjualan khusus order spot {tri(BEBAN_JUAL_LAIN[OS])}. Komisi order spot {pc(KOMISI_PCT[OS])}. Hari piutang {tri([DSO[c] for c in C])} dan cadangan {" / ".join(pc(CKPN_PCT[c]) for c in C)} (urut jenis order). Hari akrual {q(HAKR)}; hari utang input {q(DPO_B)}; hari utang lain {q(DPO_L)}. Uang muka pelanggan order spot {tri(UM_PELANGGAN[OS])}; uang muka pemasok {tri(UM_PEMASOK)}.')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], q(AS[a_][1]), n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(CAPEX[(a_, t)])}' for t in T if CAPEX[(a_, t)]] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Aset kelolaan engine: {q(KELOLA0[V[0]])} truk engkel bernilai buku Rp {n0(NB0[V[0]])}, sisa umur {q(UNIT_SISA_UMUR[V[0]])} bulan; harga beli tronton Rp {n0(HARGA_BELI_UNIT[V[1]])} dan tangki Rp {n0(HARGA_BELI_UNIT[V[3]])}, umur ekonomis {q(UMUR_EKONOMIS[V[1]])} bulan; harga jual engkel dilepas Rp {n0(HARGA_JUAL_LEPAS[V[0]])}.')
w()
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR[T[0]])} bermasa {MASA_MANFAAT} bulan. Provisi: beban {tri(PROVISI_BEBAN.values())}; pemakaian {tri(PROVISI_PAKAI.values())}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"][KI])}, bunga {pc(BUNGA[KI])}, pencairan {tri(CAIR.values())}, angsuran {tri(ANGSURAN.values())}. Rekening koran: saldo awal Rp {n0(O["pinjaman"][RK])}, bunga {pc(BUNGA[RK])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Dividen {tri(DIVIDEN.values())}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal {tri(KOREKSI_T.values())}; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 {tri(PPH25_T.values())}; PPh 29 {tri(BAYAR_PPH29.values())}. Pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga {tri(PDPT_BUNGA_T.values())}; lain-lain {tri(LAIN_LAIN.values())}.')
w()
w('### Saldo pembuka 31 Des 2026')
w(f'Jumlah aset {n0(OPEN["aset"])}; jumlah liabilitas {n0(OPEN["liab"])}; modal {n0(O["modal"])}; saldo laba {n0(O["saldo_laba"])}. Seimbang. Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}.')
w()
def kali(t, v, f1, *fs, u=None):                                             # "a × b + c × d" untuk sel yang tidak nol
    out = []
    for c in C:
        z = REV[t][(v, c)]
        if z[f1] and all(z[f] for f in fs): out.append(' × '.join([q(z[f1])] + [q(z[f]) for f in fs]))
    return ' + '.join(out)

for i, t in enumerate(T):
    s = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]
    IMBAL, PDPT_BUNGA, PPH25 = IMBAL_T[t], PDPT_BUNGA_T[t], PPH25_T[t]
    w(f'## {s}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {q(hk)}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s}.1 Armada, hari siap, awak (K-10, K-11)')
    tb(['Kelas', 'Unit tersedia (akhir bulan lalu)', 'Unit akhir = tersedia + baru − dilepas', 'Hari siap = hari kerja + libur jalan − servis', 'Unit-hari siap', 'Kebutuhan awak', 'Orang-hari siap'],
       [[v, q(f['sedia']), f"{q(f['sedia'])} + {q(f['beli'])} − {q(f['keluar'])} = {q(f['akhir'])}", f"{q(hk)} + {q(f['lib'])} − {q(f['srv'])} = {q(f['hs'])}",
         f"{q(f['sedia'])} × {q(f['hs'])} = {q(f['uhs'])}", f"{q(f['sedia'])} × {q(f['sopir'])} = {q(f['awak'])}", f"{q(f['awak'])} × {q(f['hs'])} = {q(f['ohs'])}"] for v in V for f in [FL[t][v]]])
    w(f"Jumlah unit-hari siap {q(c_['uhs_tot'])}; jumlah orang-hari siap {q(c_['ohs_tot'])}; jumlah kebutuhan awak {q(c_['awak_tot'])}.")
    w()
    w(f'### {s}.2 Trip dan pendapatan (K-12..K-16)')
    tb(['Kelas', 'Jenis order', 'Trip', 'Vendor', 'Armada sendiri', 'Tarif per trip', 'Tarif dasar = trip × tarif', 'Surcharge', 'Waktu tunggu', 'Potongan', 'Klaim susut', 'Pendapatan neto'],
       [[v, c, q(z['vol']), q(z['sub']), q(z['sendiri']),
         f"kontrak {n0(z['tarif'])}" if z['kontrak'] else f"{n0(z['tton'])} × min({q(z['ton'])}; {q(z['kap'])}) = {n0(z['tarif'])}",
         f"{q(z['vol'])} × {n0(z['tarif'])} = {n0(z['kot'])}", (f"{q(z['vol'])} × {n0(z['sur'])} = {n0(z['tamb'])}" if z['sur'] else '0'),
         (f"{q(z['vol'])} × {q(z['jl'])} × {n0(z['tl'])} = {n0(z['lewat'])}" if z['lewat'] else '0'), (f"{pc(z['dp'])} × tarif dasar = {n0(z['pot'])}" if z['dp'] else '0'),
         (f"{pc(z['susut'])} × {q(z['tg'])} × tarif dasar = {n0(z['klaim'])}" if z['susut'] else '0'), n0(z['neto'])] for (v, c) in VC for z in [REV[t][(v, c)]] if z['vol']])
    w('Pendapatan neto per jenis order: ' + '; '.join(f"{c} {n2(x['neto_c'][c])}" for c in C) + f". **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s}.3 Km dan pemakaian input (K-20, K-21)')
    tb(['Kelas', 'Km bermuatan = Σ trip sendiri × jarak', 'Porsi km kosong', 'Km total', 'Solar (liter)', 'Ban', 'Pelumas (liter)'],
       [[v, f"{kali(t, v, 'sendiri', 'jarak')} = {q(o['muat'])}", f"{q(o['pb'])} × (1 − {q(o['ob'])}) = {q(o['kosong'])}", f"{q(o['muat'])} ÷ {q(1 - o['kosong'])} = {q(o['total'])}",
         f"{q(o['total'])} × {q(o['std'][SOLAR])} × {q(1 + SELISIH[SOLAR])} = {q(o['pakai'][SOLAR])}",
         f"{q(o['total'])} × {q(o['jb'])} ÷ {n0(o['umur_ban'])} = {q(o['pakai'][BAN])}",
         f"{q(o['total'])} × {q(o['std'][OLI])} × {q(1 + SELISIH[OLI])} = {q(o['pakai'][OLI])}"] for v in V for o in [OPS[t][v]]])
    w(f'### {s}.4 Pembelian dan persediaan input (K-22, K-23)')
    tb(['Input', 'Pemakaian', 'Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender', 'Dibeli = maks(0; pemakaian + target − stok awal)', 'Stok akhir', 'Nilai pembelian = dibeli × harga', 'Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli)', 'Nilai dipakai', 'Saldo akhir'],
       [[m, q(n['pakai']), f"{q(n['pakai_n'])} × {q(DIO[m])} ÷ {D} = {q(n['target'])}", f"{q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['beli'])}",
         q(n['akhir']), f"{q(n['beli'])} × {n0(n['harga'])} = {n2(n['beli_rp'])}",
         f"({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}",
         f"{q(n['pakai'])} × {q(n['avg'])} = {n2(n['nilai_pakai'])}", n2(n['ev'])] for m in M for n in [INV[t][m]]])
    w(f"Pembelian input operasi (dasar utang usaha dan PPN masukan) = {plus([INV[t][m]['beli_rp'] for m in M], n2)} = {n2(x['beli_b'])}. Persediaan akhir = {n2(x['pers'])}.")
    w()
    w(f'### {s}.5 Biaya operasi per kelas (K-23..K-27)')
    ind = q(I, 9)
    tb(['Kelas', 'Beban BBM', 'Beban ban + pelumas', 'Uang jalan dan tol', 'Biaya rute', 'Penanganan (trip × ton × tarif)', 'Truk vendor', 'Servis = (km × per km + unit × per unit) × indeks', 'Darurat di jalan', 'Klaim asuransi pulih'],
       [[v, f"{q(OPS[t][v]['pakai'][SOLAR])} × {q(INV[t][SOLAR]['avg'])} = {n2(b['bbm'])}", f"{n2(b['b_in'][BAN])} + {n2(b['b_in'][OLI])} = {n2(b['awat'])}",
         f"({kali(t, v, 'sendiri', 'ujt')}) × {ind} = {n2(b['uj'])}", f"({kali(t, v, 'sendiri', 'rutet')}) × {ind} = {n2(b['rute'])}" if b['rute'] else '0',
         f"({kali(t, v, 'sendiri', 'muat', 'tangt')}) × {ind} = {n2(b['tangani'])}" if b['tangani'] else '0', f"{kali(t, v, 'sub', 'vendt')} = {n2(b['vendor'])}" if b['vendor'] else '0',
         f"({q(OPS[t][v]['total'])} × {q(OPS[t][v]['servis_km'])} + {q(FL[t][v]['sedia'])} × {n0(OPS[t][v]['servis_unit'])}) × {ind} = {n2(b['servis'])}",
         n0(b['rusak']), f"{n0(b['rusak'])} × {pc(b['kp'])} = {n0(b['pulih'])}" if b['rusak'] else '0'] for v in V for b in [BO[t][v]]])
    w(f"Kasbon sopir = {n2(x['uj'])} × {q(HARI_KASBON)} ÷ {D} = {n2(x['kasbon'])}.")
    w(f"Piutang klaim asuransi (K-27) = klaim bulan ini {n2(x['pulih'])} × min(1; {q(HARI_KLAIM)} ÷ {D}) = {n2(x['pklaim_ini'])}" + (f", ditambah klaim bulan lalu {n2(x['pulih_lalu'])} × min(1; {q(x['lebih'])} ÷ {x['D_lalu']}) = {n2(x['pklaim_lalu'])}" if x['D_lalu'] else ', tanpa bagian bulan lalu (saldo pembuka dianggap cair seluruhnya)') + f"; saldo **{n2(x['pklaim'])}**. Cek hari klaim (memo) {q(x['cek_klaim'])}.")
    w()
    w(f'### {s}.6 Aset kelolaan engine (K-28, K-28a, K-28b)')
    w('Perawatan besar (K-28): saldo awal nol dan tidak ada pengeluaran, jadi amortisasi dan saldo nol.')
    w()
    tb(['Kelas', 'Unit kelolaan awal', 'Dibeli × harga', 'Dilepas = min(isian; unit awal)', 'Nilai buku per unit', 'Nilai buku dilepas', 'Hasil kas', 'Laba (rugi) pelepasan'],
       [[v, q(e['uk0']), (f"{q(e['ubeli'])} × {n0(HARGA_BELI_UNIT[v])} = {n0(e['beli_rp'])}" if e['ubeli'] else '0'),
         f"min({q(e['isi'])}; {q(e['uk0'])}) = {q(e['lepas_u'])}",
         (f"{n2(e['nb0'])} ÷ {q(e['uk0'])} = {n2(e['nb_unit'])}" if e['uk0'] else '0 (unit awal nol)'), n2(e['nb_lepas']),
         (f"{q(e['lepas_u'])} × {n0(HARGA_JUAL_LEPAS[v])} = {n0(e['hasil'])}" if e['isi'] else '0'), n2(e['laba'])] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas)', 'Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas)', 'Penyusutan unit baru', 'Nilai buku akhir = awal + beli − penyusutan − dilepas', 'Unit kelolaan akhir'],
       [[v, (f"min({n2(e['dasar'])} ÷ {q(UNIT_SISA_UMUR[v])} = {n2(e['cicil_buka'])}; {n2(e['batas_a'])}; {n2(e['batas_b'])}) = {n2(e['p_buka'])}" if v in UNIT_SISA_UMUR else '0'),
         (f"min({' + '.join(f'{n0(FL[tb_][v]['beli'] * HARGA_BELI_UNIT[v])} ÷ {q(UMUR_EKONOMIS[v])}' for tb_, _ in e['cic_u'])} = {n2(e['cicil_baru'])}{' − ' + n2(e['kurang_baru']) if e['kurang_baru'] else ''}; {n2(e['batas_baru'])}) = {n2(e['p_baru'])}" if e['cic_u'] else '0'),
         n2(e['peny']), f"{n2(e['nb0'])} + {n0(e['beli_rp'])} − {n2(e['peny'])} − {n2(e['nb_lepas'])} = {n2(e['nb'])}", q(e['uk'])] for v in V for e in [EA[t][v]]])
    for v in V:
        e = EA[t][v]
        if e['lepas_u']:
            w(f"Pelepasan {v}: porsi unit dilepas = {q(e['lepas_u'])} ÷ {q(e['uk0'])} = {q(e['porsi'])}; dasar saldo pembuka {n2(e['dasar0'])} × (1 − porsi) = {n2(e['dasar'])}; sisa saldo pembuka {n2(e['usisa0'])} × (1 − porsi) = {n2(e['batas_a'])}; harga perolehan pembelian yang ikut dilepas = porsi × {n2(e['bruto0'])} = {n2(e['bruto_lepas'])}. Porsi yang dilepas tidak disusutkan sejak bulan ini (K-28a).")
            w()
    w(f"Aset tetap kelolaan engine = perawatan besar {n2(x['dock_saldo'])} + unit baru {n2(x['nb_unit'])} = {n2(x['kelola'])}.")
    w()
    w(f'### {s}.7 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    tb(['Kelas', 'Jam awak = Σ trip sendiri × (jam jalan + jam henti)', 'Premi dasar = Σ trip sendiri × premi'],
       [[v, ' + '.join(f"{q(z['sendiri'])} × {q(z['jj'] + z['jh'])}" for c in C for z in [REV[t][(v, c)]] if z['vol']) + f" = {q(sum(REV[t][(v, c)]['sendiri'] * (REV[t][(v, c)]['jj'] + REV[t][(v, c)]['jh']) for c in C))}",
         f"{kali(t, v, 'sendiri', 'prm')} = {n0(sum(REV[t][(v, c)]['sendiri'] * REV[t][(v, c)]['prm'] for c in C))}"] for v in V])
    w(f"Upah harian = {q(Lg['jam'])} jam × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}; premi × indeks upah = {n2(Lg['premi'])}; jumlah upah harian dan premi {n2(Lg['upah_hb'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian dan premi', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{q(HC[k])} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['upah_hb']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['upah_hb'])} × {q(HBG)} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {q(HBB)} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {s}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {q(AS[a_][1])} = {n2(d['peny'])}" if d['peny'] else '0'),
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
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{p_} {n0(POOL_TARIF[p_][i])} × {q(c_['uhs_tot'])} × {q(I, 9)} = {n2(c_['gerak'][p_])}" for p_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    w(f"Utilisasi armada (K-31) = hari jalan per kelas (trip armada sendiri ÷ trip per hari jalan: {' + '.join(q(CO[t][v]['terpakai']) for v in V)} = {q(c_['terpakai_tot'])}) ÷ unit-hari siap {q(c_['uhs_tot'])} = {q(c_['util'], 9)}. Faktor serap = min(1; {q(c_['util'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + V,
       [[p_, n2(c_['pool'][p_]), n2(c_['var'][p_]), n2(c_['tet'][p_]), n2(c_['serap'][p_]), n2(c_['tet'][p_] - c_['serap'][p_])] + [n2(CO[t][v]['alok'][p_]) for v in V] for p_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][v]['ovh_alok']) for v in V]])
    w(f"Alokasi memakai porsi orang-hari siap ({' / '.join(pc(FL[t][v]['ohs'] / c_['ohs_tot']) for v in V)}) untuk pool 1, 2, 9 dan porsi unit-hari siap ({' / '.join(pc(FL[t][v]['uhs'] / c_['uhs_tot']) for v in V)}) untuk pool 3–8. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    tb(['Kelas', 'Upah awak = SDM LANGSUNG × porsi kebutuhan awak', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Overhead per kelas', 'BBM', 'Ban dan pelumas', 'Servis', 'Darurat di jalan', 'Uang jalan + rute + penanganan', 'Truk vendor', 'Amortisasi perawatan besar', 'Penyusutan unit baru', 'Beban pokok per kelas'],
       [[v, f"{n2(Lg['tot'])} × {q(FL[t][v]['awak'])} ÷ {q(c_['awak_tot'])} = {n2(k_['upah'])}", n2(k_['ovh_alok']),
         f"{n2(c_['gerak_tot'])} × {q(FL[t][v]['uhs'])} ÷ {q(c_['uhs_tot'])} = {n2(k_['ovh_gerak'])}", n2(k_['ovh']), n2(b['bbm']), n2(b['awat']), n2(b['servis']),
         n0(b['rusak']), n2(b['uj'] + b['rute'] + b['tangani']), n2(b['vendor']), n2(e['amort']), n2(e['peny']), n2(k_['hpp'])]
        for v in V for k_, b, e in [(CO[t][v], BO[t][v], EA[t][v])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][v]['hpp'] for v in V], n2)} + menganggur {n2(c_['idle'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) nol; komisi (K-41) = {n2(x['neto_c'][OS])} × {pc(KOMISI_PCT[OS])} = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w(f"- Cadangan kerugian piutang akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} + klaim asuransi yang pulih {n2(x['pulih'])} + laba (rugi) pelepasan unit kelolaan {n2(x['laba_lepas_unit'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + perawatan besar {n2(x['amort_dock'])} + unit baru {n2(x['peny_unit'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA[KI])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA[RK])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif {n2(x['lsp_ytd'])} + koreksi kumulatif {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini bulan ini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = saldo bulan lalu {n0(x['pt0'])} − saldo bulan ini {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(PKENA[c])}" for c in C) + f") × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Biaya operasi tunai engine (K-66) = pool 4–9 termasuk bagian bertarif {n2(x['pool_tunai'])} + servis {n2(x['servis'])} + rute {n2(x['rute'])} + penanganan {n2(x['tangani'])} + truk vendor {n2(x['vendor'])} + darurat di jalan {n0(x['rusak'])} = {n2(x['ovh_tunai'])}. Uang jalan {n2(x['uj'])} tidak termasuk (dibayar tunai lewat kasbon, K-24).")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + biaya operasi tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (input {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])} + perawatan besar {n0(x['dock_bayar'])} + pembelian unit {n0(x['beli_unit'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).' if x['ppn_akhir'] < 0 else ' (kurang bayar).'))
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84 dan K-96).' if x['pph_akhir'] < 0 else '.'))
    w()
    w(f'### {s}.12 Modal kerja (K-90..K-96)')
    w('- Piutang: ' + '; '.join(f"{c} {n2(x['neto_c'][c])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {q(DSO[c])} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f"; jumlah {n2(sum(x['piut'].values()))}; cadangan {n2(sum(x['ckpn'].values()))}.")
    w(f"- Utang usaha = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {q(DPO_B)} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {q(DPO_L)} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {q(HAKR)} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + kasbon {n2(x['kasbon'])} + piutang klaim {n2(x['pklaim'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n2(x['ub'])} + utang lain {n2(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan register {n2(x['laba_lepas'])} − laba (rugi) pelepasan unit {n2(x['laba_lepas_unit'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan register {n0(x['hasil'])} + hasil pelepasan unit {n0(x['hasil_unit'])} − capex {n0(x['capex'])} − perawatan besar {n0(x['dock_bayar'])} − pembelian unit {n0(x['beli_unit'])} = **{n0(x['inv'])}**.")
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
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('## 8. Yang tidak dibuktikan berkas ini')
w()
w('Berkas ini dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan aritmetikanya, bukan hitungan kedua. Pemeriksaan yang berdiri sendiri adalah kas metode langsung dan neraca saldo dari baris `AKUN:`. Tafsiran kebijakan ada di `CATATAN-PENYUSUN.md`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
