# Membangkitkan KUNCI.md PRD-16 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd16/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def tt(id_, idx=''):
    d = ISI.get((id_, idx), {})
    if '*' in d: return d['*']
    return ' / '.join(d.get(t, '–') for t in T)

w('# KUNCI PRD-16: pabrik baja kecil rekaan (REKAAN)')
w()
w('Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-16 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan `KONTRAK.md`, '
  '`DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan pola PRD-01. Tidak ada rumus registry, '
  'paket, folder tertutup, skrip mesin, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd16/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik baja kecil rekaan dengan tiga lini produk. **Baja batang dan profil** dibuat dari billet yang dipanaskan ulang di furnace gas (scale loss 2%) lalu digiling di **rolling mill** '
  '(rendemen 93%, miss roll dan crop 4,5% menjadi scrap). **Lembaran slitting** dipotong dari hot rolled coil (rendemen 96%, sisa lebar 3,5%). **Baja struktur fabrikasi** dirakit dari plat dan profil '
  'dengan kawat las dan cat (rendemen 92%, sisa potong 6%, 3% bahan digantikan sisa daur ulang). Scrap dari ketiga tahap dikumpulkan sebagai satu produk ikutan, dinilai pada NRV, dan dijual tunai.')
w()
w('Dua kanal: **distributor dan toko besi** (bayar 30 hari, retur 0,3%, komisi 1%) dan **proyek dan kontraktor** (bayar 60 hari, klaim 0,5%, dan satu kontrak proyek Rp30 miliar yang diakui menurut progres: '
  '6,5% Januari, 7% Februari, 11% Maret). Harga jual = (harga acuan + premi kanal) dikurangi bauran potongan pendek dan grade kedua. Rolling mill adalah tahap penentu; '
  'di Januari ia di bawah kapasitas normal (beban menganggur), di Februari dan Maret melampaui jam shift dasar sehingga satu shift tambahan dibuka. '
  'Mesin las otomatis dibeli Januari dan Februari, siap pakai Februari; gudang coil disewa mulai Februari; truk angkut dijual Maret dengan rugi. THR dibayar Maret. '
  'Kas lebih Januari melunasi rekening koran; Maret piutang naik tajam, THR dan dividen dibayar, sehingga rekening koran ditarik lagi.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07, K-08)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], DAYS[t] - HK[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Inflasi 0,5% per bulan; kenaikan upah 5% diisi Januari. Semua input skenario (L1.17) kosong.')
w()
w('### Harga daftar (K-10a)')
rows = []
for p in P:
    fak = 1 - v('L3.PRD16.PORSI_PENDEK', ix(p=p)) * v('L3.PRD16.DISKON_PENDEK', ix(p=p)) - (1 - v('L3.PRD16.PORSI_GRADE_A', ix(p=p))) * v('L3.PRD16.DISKON_GRADE_B', ix(p=p))
    for c in C:
        rows.append([p, c, tt('L3.PRD16.HARGA_ACUAN', ix(p=p)), f(v('L3.PRD16.PREMI_HARGA', ix(p=p, c=c)), 0),
                     f'1 − {n(v("L3.PRD16.PORSI_PENDEK", ix(p=p)))} × {n(v("L3.PRD16.DISKON_PENDEK", ix(p=p)))} − (1 − {n(v("L3.PRD16.PORSI_GRADE_A", ix(p=p)))}) × {n(v("L3.PRD16.DISKON_GRADE_B", ix(p=p)))} = {n(fak)}',
                     ' / '.join(f(HD[t][(p, c)]) for t in T)])
tb(['Produk', 'Kanal', 'Harga acuan (Jan / Feb / Mar)', 'Premi kanal', 'Faktor bauran', 'Harga daftar Jan / Feb / Mar'], rows)
w('### Volume jual dan potongan (K-10..K-14)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (ton)', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(n(x) for x in VOL[(p, c)]), pc(v('L2.E3.DISKON_PCT', ix(p=p, c=c))), pc(v('L2.E3.KLAIM_PCT', ix(p=p, c=c))),
     pc(v('L2.E3.RETUR_PCT', ix(p=p, c=c)))] for p in P for c in C])
w(f'Kontrak proyek (K-15a): nilai {f(NILAI_KONTRAK[C_PRO],0)}; kemajuan bulan itu ' + ' / '.join(pc(PCT_SELESAI[t][C_PRO]) for t in T) +
  f'; liabilitas kontrak pembuka {f(O["lb_kontrak"][C_PRO],0)}. Ongkos kirim per ton: ' + '; '.join(f'{c} {f(KIRIM[c],0)}' for c in C) +
  '. Komisi: ' + '; '.join(f'{c} {pc(KOMISI[c])}' for c in C) + '. Hari piutang: ' + '; '.join(f'{c} {n(DSO[c])}' for c in C) +
  '. Cadangan kerugian: ' + '; '.join(f'{c} {pc(CKPN_PCT[c])}' for c in C) + '. Porsi kena PPN 100% kedua kanal.')
w()
w('### Rute, rendemen, jam, scrap (K-20..K-23a)')
tb(['Produk', 'Tahap', 'Dilalui', 'Rendemen', 'Jam mesin per ton masuk', 'Jam orang per ton masuk', 'Porsi scrap'],
   [[p, s, 'ya' if LEWAT[(p, s)] else 'tidak', n(rend(p, s)), n(jmu(p, s)), n(jou(p, s)), pc(koef(p, s))] for p in P for s in S if LEWAT[(p, s)]])
tb(['Tahap', 'Lini', 'Shift dasar', 'Jam per shift', 'Henti', 'Shift cadangan', 'Biaya per shift (dasar)', 'Basis upah'],
   [[s, n(LINI[s]), n(SHIFT[s]), n(JAMSHIFT[s]), pc(HENTI[s]), n(SHIFT_CAD[s]) if SHIFT_CAD[s] else 'kosong',
     f(BIAYA_SHIFT_DASAR[s], 0) if BIAYA_SHIFT_DASAR[s] else 'kosong', BASIS[s]] for s in S])
w(f'Kapasitas normal {pc(KAPN)}. Tarif jam harian {f(TARIF_JAM,0)}; tarif borongan fabrikasi {f(TARIF_BORONG[S_FAB],0)} per ton keluar (dasar Des 2026, × indeks upah).')
w()
tb(['Produk', 'Hari stok jadi', 'Susut opname', 'Hari WIP', 'Luas', 'Stok jadi awal (ton)', 'Saldo jadi awal', 'WIP awal'],
   [[p, n(PR[T[0]][p]['dioj']), pc(PR[T[0]][p]['hps']), n(HARI_WIP[p]), n(LUAS[p]), n(sa('L2.E3.STOK_JADI_UNIT', ix(p=p))),
     f(sa('L2.E3.SALDO_JADI', ix(p=p)), 0), f(sa('L2.E3.SALDO_WIP', ix(p=p)), 0)] for p in P])
k0 = IK[T[0]][B0]
w(f'Scrap mill dan afal: harga jual {tt("L3.PRD16.HARGA_IKUTAN_L3", ix(b=B0))}; biaya olah dan jual {pc(k0["olah_pct"])}; hari stok {n(k0["dio"])}; stok awal {n(k0["su"])} ton senilai {f(k0["sv"],0)}.')
w()
w('### Bahan dan energi (K-24..K-28)')
tb(['Bahan', 'Harga lapis khusus', 'Potongan lot', 'Harga per ton Jan / Feb / Mar', 'Hari stok', 'Stok awal (ton)', 'Saldo awal'],
   [[m, tt(HARGA_ID[m]), pc(v('L3.PRD16.POTONGAN_LOT', ix(m=m))), ' / '.join(f(harga_bahan(m, t), 4) for t in T),
     tt('L3.PRD16.HARI_STOK_BAHAN', ix(m=m)), n(sa('L2.E3.STOK_UNIT', ix(m=m))), f(sa('L2.E3.SALDO_BAHAN', ix(m=m)), 0)] for m in M])
w('Resep: billet 1 ton per ton masuk furnace (baja batang); coil 1 ton per ton masuk slitting (lembaran); plat dan profil 1 ton per ton masuk fabrikasi × (1 − 3% pekerjaan ulang) (baja struktur); '
  'kawat las dan cat 0,025 ton per ton baja struktur jadi; kemasan dan pengikat 0,004 / 0,006 / 0,002 ton per ton jadi.')
w(f'Energi: gas furnace 1,2 satuan per ton billet masuk × (1 + tambahan tertahan {tt("L3.PRD16.TUNDA_PCT", ix(p=P_BAT))}), harga {f(HGAS,0)}; listrik 110 / 25 / 180 kWh per ton masuk mill / slitting / fabrikasi, harga {f(HLIS,0)}; × indeks inflasi.')
w()
w('### Overhead pabrik (K-29..K-32)')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'ton jadi', 'asuransi pabrik': 'jam mesin'}
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[g, f(POOL_DASAR[g], 0) if g in POOL_DASAR else 'dihitung', f(POOL_TARIF[g], 0) if g in POOL_TARIF else '-',
     pc(POOL_VAR[g]) if POOL_VAR[g] else 'kosong', bas[g]] for g in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(SD[T[0]][k]['hc']), f(v('L1.9.GAJI_POKOK', ix(k=k)), 0), f(v('L1.9.TUNJANGAN', ix(k=k)), 0), pc(v('L1.9.LEMBUR_PCT', ix(k=k))),
     f(O['thr'][k], 0), f(O['gaji'][k], 0), f(O['bpjs'][k], 0)] for k in K])
w(f'Faktor THR dan bonus 1; THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3% (tanpa batas), JP 2% (batas 10 jt). '
  'Hari gaji belum dibayar 5, BPJS 10, akrual 5. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt Februari.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar: ' + '; '.join(f'{GA_AKUN[g]} {f(x,0)}' for g, x in GA.items()) + ' (× indeks inflasi). Promosi dasar Rp10 jt.')
for a in A:
    d0 = AS[a]
    w(f'- Aset **{a}**: {d0["tuj"]}, umur {d0["umur"]} bulan, nilai sisa {f(d0["sisa"],0)}, harga awal {f(d0["h0"],0)}, akumulasi awal {f(d0["ak0"],0)}'
      + (f', mulai {d0["tgl"]}' if d0['tgl'] else f', capex {tt("L1.11.CAPEX", ix(a=a))}, siap pakai {d0["siap"]}')
      + (f', dilepas {d0["lepas"]} dengan hasil {f(v("L1.11.HASIL_JUAL", ix(a=a), d0["lepas"]),0)}' if d0['lepas'] else '') + '.')
w(f'- Sewa {SEWA}: {SEWA_TUJ}, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, pembayaran di muka {tt("L1.12.BAYAR_SEWA", ix(l=SEWA))}, diskonto {pc(SEWA_DISK)} per tahun.')
w(f'- Dibayar di muka: saldo awal {f(pre0,0)}, pembayaran Januari {tt("L1.12.PREPAID_BAYAR")}, masa manfaat {n(MASA_MANFAAT)} bulan.')
w(f'- {F_KI}: saldo awal {f(O["pinj"][F_KI],0)}, bunga {pc(BUNGA[F_KI])}, angsuran {tt("L1.12.ANGSURAN", ix(f=F_KI))}. {F_RK}: saldo awal {f(O["pinj"][F_RK],0)}, bunga {pc(BUNGA[F_RK])}, plafon {f(PLAFON,0)}. Kas minimum {f(KAS_MIN,0)}.')
w(f'- PPN {pc(TPPN)}, porsi masukan dapat dikreditkan {pc(PMASUK)}; PPh {pc(TPPH)}, koreksi fiskal 5 jt per bulan, PPh 25 80 jt per bulan. Pendapatan bunga 0,8 jt per bulan; lain-lain 3 jt Februari; dividen 500 jt Maret.')
w()
w('### Neraca pembuka 31 Des 2026')
tb(['Pos', 'Nilai'], [['Kas', f(O['kas'], 0)], ['Piutang usaha', f(sum(O['piut'].values()), 0)], ['Cadangan kerugian', '(' + f(sum(O['ckpn'].values()), 0) + ')'],
    ['Persediaan (bahan + WIP + jadi + scrap)', f(O['pers'], 0)], ['Dibayar di muka', f(O['prepaid'], 0)], ['Aset tetap neto', f(O['fa_h'] - O['fa_ak'], 0)],
    ['**Jumlah aset**', '**' + f(O['aset'], 0) + '**'], ['Liabilitas modal kerja (termasuk liabilitas kontrak 150 jt dan PPN 150 jt)', f(O['mkl'], 0)],
    ['Pinjaman bank', f(sum(O['pinj'].values()), 0)], ['**Jumlah liabilitas**', '**' + f(O['liab'], 0) + '**'],
    ['Modal disetor', f(O['modal'], 0)], ['Saldo laba', f(O['saldo_laba'], 0)]])

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = i + 3
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, {HK[t]} hari kerja)')
    w()
    w(f'### {sec}.1 Rencana barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual {n(r_["jual"])}; target = jual bulan {"itu sendiri (K-03)" if i == len(T) - 1 else "berikut"} {n(r_["nxt"])} × {n(r_["dioj"])} ÷ {D} = {n(r_["target"])}; '
          f'dihapus = {n(r_["awal"])} × {n(r_["hps"])} = {n(r_["hapus"])}; produksi = {n(r_["jual"])} + {n(r_["target"])} + {n(r_["hapus"])} − {n(r_["awal"])} = **{n(r_["prod"])}**; stok akhir {n(r_["akhir"])}.')
    w()
    rows = []
    for p in P:
        r_ = PR[t][p]
        for s in S:
            if LEWAT[(p, s)]:
                rows.append([p, s, f'{n(r_["uout"][s])} ÷ {n(rend(p, s))} = **{n(r_["uin"][s])}**', n(r_['ik'][s]), n(r_['susut'][s])])
    tb(['Produk', 'Tahap', 'Ton masuk = keluar ÷ rendemen', 'Scrap', 'Susut'], rows)
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    rows = []
    for s in S:
        rows.append([s, f'{n(cap["hk"])} × {n(JAMSHIFT[s])} × {n(LINI[s])} × {n(1 - HENTI[s])} = {n(cap["jps"][s])}', f'{n(SHIFT[s])} × = **{n(cap["avail"][s])}**',
                     f'**{n(cap["jm_s"][s])}**', n(cap['util'][s]), n(cap['kurang'][s]),
                     (f'min({n(SHIFT_CAD[s])}; ⌈{n(cap["kurang"][s] / cap["jps"][s])}⌉) = **{cap["shift"][s]}**' if SHIFT_CAD[s] else '0'),
                     (f'{cap["shift"][s]} × {f(BIAYA_SHIFT_DASAR[s],0)} × {n(U)} = {f(cap["biaya_shift"][s])}' if SHIFT_CAD[s] else '0'), n(cap['jo_s'][s])])
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin', 'Utilisasi', 'Kekurangan', 'Shift dibuka', 'Biaya shift', 'Jam orang'], rows)
    w(f'Utilisasi penentu **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**. '
      'Jam mesin / jam orang per produk: ' + '; '.join(f'{p} {n(cap["jm_p"][p])} / {n(cap["jo_p"][p])}' for p in P) + '.')
    w()
    k_ = IK[t][B0]
    w(f'### {sec}.3 Scrap (K-23a, K-23b, K-15)')
    w(f'- Terbentuk = ' + ' + '.join(f'{n(PR[t][p]["uin"][s])} × {n(koef(p, s))}' for p in P for s in S if koef(p, s)) + f' = **{n(k_["bentuk"])}** ton; '
      f'NRV = {f(k_["harga"],0)} × (1 − {n(k_["olah_pct"])}) = {f(k_["nrv"])}; nilai masuk = {f(k_["masuk"])}.')
    w(f'- Target stok = {n(k_["bentuk_n"])} × {n(k_["dio"])} ÷ {D} = {n(k_["target"])}; terjual = {n(k_["su"])} + {n(k_["bentuk"])} − {n(k_["target"])} = **{n(k_["ju"])}**; '
      f'rata-rata = ({f(k_["sv"])} + {f(k_["masuk"])}) ÷ ({n(k_["su"])} + {n(k_["bentuk"])}) = {f(k_["avg"],4)}; beban pokok scrap **{f(k_["hpp"])}**; saldo akhir {n(k_["eu"])} ton, **{f(k_["ev"])}**.')
    w(f'- Penjualan scrap = {n(k_["ju"])} × {f(k_["harga"],0)} = **{f(k_["pdpt"])}**; beban olah dan jual = × {n(k_["olah_pct"])} = {f(k_["olah"])}. Kredit per produk: '
      + '; '.join(f'{p} {n(PR[t][p]["ik_tot"])} × {f(k_["nrv"])} = {f(KREDIT[t][p])}' for p in P) + '.')
    w()
    w(f'### {sec}.4 Bahan (K-24..K-27)')
    w('- Pemakaian per produk: ' + '; '.join(f'{p}/{m} {n(USE[t][(p, m)])}' for p in P for m in M if USE[t][(p, m)]) + ' ton.')
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, n(h['use']), f'{n(h["use_n"])} × {n(h["dio"])} ÷ {D} = {n(h["target"])}', n(h['sq']), n(h['beli']), f(h['h'], 4), f'**{f(h["beli_rp"])}**',
                     f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({n(h["sq"])} + {n(h["beli"])}) = {f(h["avg"],4)}', f(h['use_rp']), f'**{f(h["ev"])}**'])
    tb(['Bahan', 'Pemakaian', 'Target stok', 'Stok awal', 'Beli (ton)', 'Harga', 'Beli (Rp)', 'Rata-rata', 'Pakai (Rp)', 'Saldo akhir'], rows)
    w(f'### {sec}.5 Energi proses (K-28), indeks inflasi {n(I, 9)}')
    for p in P:
        e = CO[t][p]['en']
        w(f'- **{p}**: ' + ' + '.join(f'[{j}, {s}] {n(PR[t][p]["uin"][s])} × {n(GAS_EF[t][p] if j == J_GAS else v(LIS_ID[s], ix(p=p)))} × {f(HGAS if j == J_GAS else HLIS,0)} × {n(I,9)} = {f(val)}'
                                      for (s, j), val in e['rinci'].items()) + f' = **{f(e["tot"])}**.')
    w()
    Lg = SD[t]['LANGSUNG']
    w(f'### {sec}.6 SDM (K-51..K-58), indeks upah {n(U)}')
    w(f'Upah harian = jam orang slitting {n(cap["jo_s"][S_SLIT])} × {f(TARIF_JAM,0)} × {n(U)} = {f(Lg["harian"])}; borongan = ton keluar fabrikasi {n(PR[t][P_STR]["uout"][S_FAB])} × {f(TARIF_BORONG[S_FAB],0)} × {n(U)} = {f(Lg["borong"])}; '
      f'upah variabel engine = **{f(Lg["upah_var"])}**; + biaya shift {f(Lg["shiftb"])} = upah harian dan borongan lapis umum **{f(Lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji bulanan', 'Harian/borongan/shift', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'THR dibayar'],
       [[k, f(SD[t][k]['dasar'], 0), f(SD[t][k]['gaji']), f(SD[t][k]['upah_hb']), f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']),
         f'**{f(SD[t][k]["tot"])}**', f(SD[t][k]['ug']), f(SD[t][k]['ub']), f(SD[t][k]['thr_ak']), f(SD[t][k]['thr_bayar'])] for k in K])
    w(f'### {sec}.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a, f(FA[t][a]['h_awal'], 0), f(FA[t][a]['capex'], 0), f(FA[t][a]['pindah'], 0), f(FA[t][a]['peny']), f(FA[t][a]['h'], 0), f(FA[t][a]['ak']),
         f(FA[t][a]['adp'], 0), f(FA[t][a]['laba'])] for a in A])
    ls = LS[t]; pp = PP[t]
    w(f'Sewa: nilai kini {f(ls["pv"])}; penambahan {f(ls["tambah"])}; bunga {f(ls["bunga"])}; bayar {f(ls["bayar"],0)}; liabilitas akhir **{f(ls["liab"])}**; penyusutan hak guna {f(ls["peny"])}; hak guna akhir **{f(ls["rou"])}**; pokok {f(ls["pokok"])}. '
      f'Dibayar di muka: {f(pp["awal"])} + {f(pp["bayar"],0)} − amortisasi {f(pp["amort"])} (saldo pembuka {f(pp["am0"])}) = **{f(pp["akhir"])}**.')
    w()
    w(f'### {sec}.8 Pool, tarif pool, faktor serap, alokasi (K-29..K-32)')
    rows = [[g, f(c_['pool'][g]), pc(POOL_VAR[g]), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['tet'][g] - c_['serap'][g])] + [f(CO[t][p]['alok'][g]) for p in P] for g in G]
    rows.append(['**Jumlah**', f(sum(c_['pool'].values())), '', f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
                + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P])
    tb(['Pool (bagian dasar)', 'Nilai', 'Porsi var', 'Variabel', 'Tetap', 'Terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f'Penyusutan pabrik = aset PABRIK {f(sum(FA[t][a]["peny"] for a in A if AS[a]["tuj"] == "PABRIK"))} + hak guna {f(ls["peny"])}. '
      'Bagian mengikuti kegiatan = tarif × jam mesin total ' + f'{n(cap["jm_tot"])} × {n(I,9)}: ' + '; '.join(f'{g} {f(c_["gerak"][g])}' for g in POOL_TARIF)
      + f'; jumlah **{f(c_["gerak_tot"])}**, dibagi menurut jam mesin: ' + '; '.join(f'{p} {f(CO[t][p]["ovh_gerak"])}' for p in P) + f'. Overhead tunai pool 4–10 = {f(x["pool_tunai"])}.')
    w()
    w(f'### {sec}.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r_ = PR[t][p]
        w(f'- **{p}**: bahan {f(c["bahan"])}; upah langsung = {f(Lg["tot"])} × {n(cap["jo_p"][p])} ÷ {n(cap["jo_tot"])} = {f(c["upah"])}; energi {f(c["en"]["tot"])}; '
          f'overhead {f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}; kredit scrap ({f(c["kredit"])}); biaya produksi **{f(c["biaya"])}**; '
          f'WIP = × {n(HARI_WIP[p])} ÷ {D} = **{f(c["wip1"])}**; selesai = {f(c["biaya"])} + {f(c["wip0"])} − {f(c["wip1"])} = {f(c["sel"])}; '
          f'biaya per ton = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({n(r_["awal"])} + {n(r_["prod"])}) = {f(c["cpp"],4)}; beban pokok = {n(r_["jual"])} × = **{f(c["hpp"])}**; '
          f'susut opname {f(c["afk"])}; saldo jadi **{f(c["fg1"])}**.')
    w(f'- Beban pokok penjualan = {f(x["hpp_p"])} + menganggur {f(x["idle"])} + susut opname {f(x["afk"])} + scrap {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.10 Pendapatan dan kontrak (K-10..K-16, K-15a)')
    tb(['Produk', 'Kanal', 'Kotor = ton × harga daftar', 'Potongan', 'Klaim', 'Retur', 'Neto'],
       [[p, c, f'{n(r_["v"])} × {f(r_["h"])} = {f(r_["kot"])}', f(r_['pot']), f(r_['kl']), f(r_['ret']), f'**{f(r_["neto"])}**'] for (p, c), r_ in x['rev'].items() if r_['v']])
    kp = x['kon'][C_PRO]
    w(f'Kontrak: penagihan = neto kanal proyek {f(kp["termin"])}; progres = {n(kp["pct"])} × {f(kp["nk"],0)} − {f(kp["termin"])} = **{f(kp["prog"])}**; '
      f'posisi = {f(kp["ak0"])} − {f(kp["lb0"])} + {f(kp["prog"])} = {f(kp["pos"])} → aset kontrak **{f(kp["ak"])}**, liabilitas kontrak **{f(kp["lb"])}**.')
    w(f'**Pendapatan bersih** = neto {f(sum(x["neto_c"].values()))} + progres {f(x["prog_tot"])} + scrap {f(x["pd_ik"])} = **{f(x["pend"])}**.')
    w()
    w(f'### {sec}.11 Beban penjualan dan umum (K-40..K-45, K-90)')
    w(f'- Pengiriman = ' + ' + '.join(f'{n(x["vol_c"][c])} × {f(KIRIM[c],0)}' for c in C) + f' = {f(x["kirim"])}; komisi = {f(x["neto_c"][C_DIS])} × {n(KOMISI[C_DIS])} = {f(x["komisi"])}; promosi {f(x["promosi"])}.')
    w('- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × {n(1 + PKENA[c] * TPPN)} × {n(DSO[c])} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + f'; cadangan {f(sum(x["ckpn"].values()))}; beban kerugian = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}.')
    w(f'- SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; olah scrap {f(x["olah_ik"])}. **Beban penjualan = {f(x["bj"])}**.')
    w(f'- Beban umum = tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"],0)} + amortisasi {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w()
    w(f'### {sec}.12 Laba, pajak, PPN (K-63, K-70, K-80..K-87)')
    w(f'- Lain-lain = pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"],0)} = {f(x["lain"])}. Laba usaha = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}.')
    w(f'- Bunga {F_KI} = {f(x["ki0"],0)} × {n(BUNGA[F_KI])} ÷ 12 = {f(x["bunga_ki"])}; bunga {F_RK} = {f(x["rk0"])} × {n(BUNGA[F_RK])} ÷ 12 = {f(x["bunga_rk"])}; bunga sewa {f(LS[t]["bunga"])}; pendapatan bunga {f(x["pdpt_bunga"],0)}; beban keuangan {f(x["keu"])}. Laba sebelum pajak **{f(x["lsp"])}**.')
    w(f'- PKP kumulatif {f(x["pkp"])} × {n(TPPH)} = PPh tahun berjalan {f(x["pph_ytd"])}; beban bulan ini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**; utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"],0)} = **{f(x["pph_akhir"])}** (bertanda).')
    w(f'- PPN keluaran = (neto {f(sum(x["neto_c"].values()))} + scrap {f(x["pd_ik"])}) × {n(TPPN)} = {f(x["ppn_k"])}; dasar non-bahan = umum {f(x["ga_tot"])} + overhead {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + olah scrap {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**; '
      f'PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"],0)}) × {n(TPPN)} × {n(PMASUK)} = {f(x["ppn_m"])}; setoran {f(x["setor"])}; saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}** (bertanda).')
    w()
    w(f'### {sec}.13 Modal kerja, arus kas, neraca (K-90..K-103)')
    w(f'- Utang bahan = {f(x["beli_b"])} × {n(1 + TPPN * PMASUK)} × {n(DPO_B)} ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × {n(1 + TPPN * PMASUK)} × {n(DPO_L)} ÷ {D} = {f(x["ul"])}; akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {n(HAKR)} ÷ {D} = {f(x["akr"])}; imbalan {f(x["imb"],0)}.')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan ({f(x["pers_b"])} + {f(x["pers_w"])} + {f(x["pers_j"])} + {f(x["pers_i"])}) + aset kontrak {f(x["ak_kon"])} + dibayar di muka {f(x["prepaid"])} = **{f(x["mka"])}**.')
    w(f'- Liabilitas modal kerja = {f(x["ub"])} + {f(x["ul"])} + {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"],0)} + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} + liabilitas kontrak {f(x["lb_kon"])} = **{f(x["mkl"])}**.')
    w(f'- Operasi = {f(x["lb"])} + {f(x["peny_tot"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**; investasi = {f(x["hasil"],0)} − {f(x["capex"],0)} = **{f(x["inv"])}**; '
      f'pendanaan dasar = − {f(x["angs"],0)} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"],0)} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; '
      + (f'ditarik {f(x["rv"])}' if x['rv'] > 0 else f'dilunasi {f(-x["rv"])} (saldo bulan lalu {f(x["rk0"])})') + f'; pendanaan **{f(x["fin"])}**; arus kas bersih **{f(x["op"] + x["inv"] + x["fin"])}**; kas akhir **{f(x["kas"])}** (metode langsung {f(x["kas_langsung"])}).')
    w(f'- Aset = kas {f(x["kas"])} + modal kerja {f(x["mka"])} + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"],0)} + hak guna {f(x["rou"])} = **{f(x["aset"])}**; '
      f'liabilitas = {f(x["mkl"])} + {F_KI} {f(x["ki"],0)} + {F_RK} {f(x["rk"])} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; ekuitas = {f(O["modal"],0)} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["div"],0)}) = **{f(x["ek"])}**.')
    w()

w('## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
ku = {}
for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')): ku.setdefault(r_['pos'], {})[r_['periode']] = r_['nilai']
lab = {r_['id']: r_['label_id'] for r_ in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
tb(['Pos', 'Label'] + T, [[k_, lab.get(k_, 'saldo akun TB')] + [f(int(val[t]), 0) for t in T] for k_, val in ku.items()])
w('## 7. Pemeriksaan sendiri')
w()
pr = periksa()
w(f'- {len(pr)} identitas diperiksa dengan pecahan penuh; yang tidak nol: {sum(1 for _, _, q in pr if q != 0)}.')
w('- tb_awal berjumlah nol dan selaras dengan saldo_awal; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih = kas metode langsung.')
w('- Neraca massa tiap produk dan tahap; mutasi ton dan rupiah barang jadi, bahan, scrap; kredit scrap = nilai masuk persediaan scrap; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan SDM langsung habis teralokasi.')
w('- Kontrak: neto kanal proyek + progres = kemajuan × nilai kontrak; aset dan liabilitas kontrak tidak bersamaan; mutasi posisi = progres.')
w('- Shift tambahan rolling mill: ' + '; '.join(f'{t} {CAP[t]["shift"][S_MILL]}' for t in T) + '. Faktor serap / menganggur: ' + '; '.join(f'{t} {n(CAP[t]["fs"])} / {f(CO[t]["_"]["idle"])}' for t in T) + '.')
w()
w(f'## 8. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)')
w()
w('Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). '
  'Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.')
w()
r0 = lambda x_: f(F(rnd(x_)), 0)
kum_ = lambda fn: [sum(fn(t_) for t_ in T[:i_ + 1]) for i_ in range(len(T))]
bar = lambda nm, v_: [nm] + [r0(x_) for x_ in v_]
tb(['Rp'] + T, [
    bar('Upah langsung ke produk', [DISERAP[t]['upah'] for t in T]), bar('Energi proses', [DISERAP[t]['energi'] for t in T]),
    bar('Overhead: alokasi sepuluh pool', [DISERAP[t]['ovh_alok'] for t in T]), bar('Overhead: bagian mengikuti kegiatan', [DISERAP[t]['ovh_gerak'] for t in T]),
    bar('Biaya konversi bulan itu', [DISERAP[t]['tot'] for t in T]),
    bar('**AKUN:BIAYA_DISERAP (kumulatif)**', [-x_ for x_ in kum_(lambda t: DISERAP[t]['tot'])]),
    bar('Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur', [SD[t]['LANGSUNG']['tot'] + R[t]['energi'] + sum(CO[t]['_']['pool'].values()) + CO[t]['_']['gerak_tot'] - CO[t]['_']['idle'] for t in T]),
    bar('HPP + AFKIR + HPP_IKUTAN kumulatif', kum_(lambda t: R[t]['hpp_p'] + R[t]['afk'] + R[t]['hpp_ik'])),
    bar('Pemakaian bahan kumulatif', kum_(lambda t: sum(CO[t][p]['bahan'] for p in P))),
    bar('Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka', [R[t]['pers_w'] + R[t]['pers_j'] + R[t]['pers_i'] - sum(TB0.get(a_, F(0)) for a_ in ('PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN')) for t in T]),
    bar('Akun laba rugi selain IDLE = − laba bersih kumulatif', [-x_ for x_ in kum_(lambda t: R[t]['lb'])])])
w('Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; '
  'HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
