# Membangkitkan KUNCI.md PRD-14 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd14/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
def f(x, d=0):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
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

w('# KUNCI PRD-14: pabrik semen terpadu dengan unit bata ringan dan mortar (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-14 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan pola lapis umum dari PRD-01. '
  'Tidak ada registry, rumus, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Rupiah ditampilkan dibulatkan (ribuan titik, desimal koma); hitungan memakai pecahan penuh dan hanya `kunci.csv` dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd14/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). '
  'Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik semen terpadu rekaan menambang batu kapur sendiri, menggilingnya menjadi umpan kiln, membakar klinker (sebagian klinker dibeli), '
  'lalu menggiling semen dengan gypsum dan aditif. Semen keluar sebagai **semen kantong** (sak 50 kg) atau **semen curah**. '
  'Di unit terpisah pabrik membuat **bata ringan AAC** (pencetakan lalu autoklaf berbahan bakar boiler; reject potong sebagian dijual sebagai produk ikutan) '
  'dan **mortar instan** (pencampuran, sak 40 kg), keduanya memakai semen yang dibeli sebagai bahan. Tiga kanal: toko bangunan dan distributor, proyek dan kontraktor, pabrik beton.')
w()
w('Horizon Januari sampai Maret 2027, semua BP. Volume turun di Februari dan naik tajam di Maret. Januari kiln menjadi tahap penentu (sedikit di atas kapasitas normal 85%); '
  'Februari pencetakan bata ringan menjadi penentu di bawah 85% sehingga timbul beban kapasitas menganggur; Maret pengantongan melewati 100% jam shift dasar dan membuka satu shift tambahan. '
  'Maret: porsi klinker beli naik dari 8% ke 15%, harga klinker beli dan batubara naik, nilai kalor batubara turun, jam kiln per ton umpan naik, harga produk ikutan naik. '
  'Upah naik 5% di Januari; inflasi 0,5% per bulan. Mesin cetak bata ringan baru (capex Januari dan Februari, siap Februari); gudang semen disewa mulai Februari; '
  'truk curah dijual Maret dengan rugi; THR dibayar Maret; dividen Maret. Rekening koran lunas di Januari dari kas lebih.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], DAYS[t] - HK[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('### Penjualan (K-10..K-14)')
rows = []
for p in P:
    for c in C:
        q = ix(('p', p), ('c', c))
        if any(vol(p, c, t) for t in T):
            rows.append([p, c, per3(lambda t: vol(p, c, t)), f(g('L2.E3.HARGA', None, q)), pc(g('L2.E3.DISKON_PCT', None, q)),
                         pc(g('L2.E3.KLAIM_PCT', None, q)), pc(g('L2.E3.RETUR_PCT', None, q))])
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar', 'Harga daftar', 'Potongan', 'Klaim', 'Retur'], rows)
tb(['Kanal', 'Ongkos kirim per unit', 'Komisi', 'DSO (hari)', 'Cadangan', 'Porsi kena PPN'],
   [[c, f(g('L1.8.KIRIM_UNIT', None, ix(('c', c)))), pc(g('L1.8.KOMISI_PCT', None, ix(('c', c)))), n(g('L1.14.DSO', None, ix(('c', c)))),
     pc(g('L1.14.CKPN_PCT', None, ix(('c', c)))), n(g('L1.13.PORSI_KENA_PPN', None, ix(('c', c))))] for c in C])
w('### Rute dan rendemen (K-21)')
tb(['Produk', 'Tahap dilalui', 'Rendemen per tahap dilalui (Jan; Maret bila beda)'],
   [[p, ', '.join(s for s in S if lewat(p, s)),
     '; '.join(f'{s} {n(REND[T[0]][p][s])}' + (f' (Mar {n(REND[T[2]][p][s])})' if REND[T[2]][p][s] != REND[T[0]][p][s] else '')
               for s in S if lewat(p, s))] for p in P])
for p in SEMEN:
    w(f'- Rendemen kiln {p}: ton klinker per ton umpan {n(g("L3.PRD14.REND_KLINKER_FISIK", None, ix(("p", p))))} ÷ [faktor klinker {n(fk(p, T[0]))} '
      f'(= 1 − gypsum {n(g("L3.PRD14.PORSI_GYPSUM", None, ix(("p", p))))} − aditif {n(g("L3.PRD14.PORSI_ADITIF", None, ix(("p", p))))}) × (1 − klinker beli)]: '
      + '; '.join(f'{NB[t]} klinker beli {n(pkb(p, t))} → {n(rend_kiln(p, t), 9)}' for t in T))
w('- Pencetakan bata ringan: 1 − reject 0,02 − porsi reject dijual 0,03 = 0,95; autoklaf 0,99 (diisi); penggilingan semen 0,99 dan pencampuran 0,985 dipakai langsung sebagai rendemen.')
w()
w('### Kapasitas (K-20, K-22, K-22a)')
tb(['Tahap', 'Shift', 'Jam/shift', 'Lini', 'Henti', 'Basis upah', 'Shift cadangan', 'Biaya per shift (dasar)'],
   [[s, n(g('L2.E3.SHIFT', None, ix(('s', s)))), n(g('L2.E3.JAM_SHIFT', None, ix(('s', s)))), n(g('L2.E3.LINI', None, ix(('s', s)))),
     pc(henti(s, T[0])), BASIS[s], n(g('L2.E3.SHIFT_CADANGAN', None, ix(('s', s)))), f(g('L2.E3.BIAYA_SHIFT_DASAR', None, ix(('s', s))))] for s in S])
tb(['Produk', 'Tahap', 'Jam mesin per unit masuk (Jan / Feb / Mar)', 'Jam orang per unit masuk'],
   [[p, s, ' / '.join(n(CAP[t]['JMU'][(p, s)]) for t in T), n(CAP[T[0]]['JOU'][(p, s)])] for p in P for s in S if lewat(p, s)])
w('Jam mesin autoklaf per m³ masuk = siklus 0,0035 × 12 jam per siklus = 0,042. Kapasitas normal 85%. Tarif jam harian Rp22.000; tarif borongan pengantongan Rp2.650 per ton keluar, semen curah Rp660 (dasar Des 2026, × indeks upah).')
w()
w('### Bahan (K-24..K-27)')
tb(['Bahan', 'Harga isian Jan / Feb / Mar', 'Refraksi', 'Harga bersih Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Saldo awal'],
   [[m, per3(lambda t: g(HARGA_ID[m], t)), pc(g('L3.PRD14.REFAKSI_BAHAN', None, ix(('m', m)))), per3(lambda t: harga_bahan(m, t), 4),
     n(g('L3.PRD14.HARI_STOK_BAHAN', None, ix(('m', m)))), f(sa('L2.E3.STOK_UNIT', ix(('m', m)))), f(sa('L2.E3.SALDO_BAHAN', ix(('m', m))))] for m in M])
w('Resep: batu kapur 1 ton per ton input produksi semen; semen untuk bata ringan 0,075 per m³ masuk pencetakan dan 0,24 per ton masuk pencampuran; pasir dan kapur 0,52 dan 0,77; '
  'gypsum, aditif, dan klinker beli per ton semen jadi; kantong = produksi ÷ isi per sak × (1 + pecah).')
tb(['Produk', 'Kantong per unit (KANTONG_RESEP)', 'Klinker beli per ton (Jan / Feb / Mar)'],
   [[p, n(kantong_resep(p, T[0]), 9), ' / '.join(n(klinker_beli_ton(p, t)) for t in T)] for p in P])
w('### Energi (K-28)')
w('Batubara per ton umpan kiln = panas spesifik 760.000 ÷ nilai kalor × 0,62: ' + '; '.join(f'{NB[t]} {n(batubara_umpan(SEMEN[0], t), 9)}' for t in T) +
  '. Harga batubara 1.250.000 / 1.250.000 / 1.320.000 per ton, listrik 1.450 per kWh, bahan bakar boiler 9.500 per satuan (dasar Des 2026, × indeks inflasi). '
  'Listrik per ton masuk: penggilingan bahan baku 24, kiln 22, penggilingan semen 36 (kantong) dan 40 (curah), pengantongan 1,5 dan 1; bata ringan 9 (cetak) dan 3 (autoklaf); mortar 6. Boiler 6 per m³ masuk autoklaf.')
w()
w('### Overhead (K-29..K-31)')
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[g_, f(g(POOL_DASAR_ID[g_])) if g_ in POOL_DASAR_ID else 'dari SDM/penyusutan', f(g(POOL_TARIF_ID[g_])) if g_ in POOL_TARIF_ID else '',
     pc(g('L2.E3.POOL_VAR_PCT', None, ix(('g', g_)))),
     {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'rumah tangga pabrik': 'jam orang',
      'pemeliharaan bangunan': 'luas', 'mutu dan sanitasi': 'volume produksi'}.get(g_, 'jam mesin')] for g_ in G])
w('### Lapis umum')
w('SDM (orang / gaji pokok / tunjangan / lembur): ' + '; '.join(
    f'{k} {n(SD[T[0]][k]["hc"])} / {f(g("L1.9.GAJI_POKOK", None, ix(("k", k))))} / {f(g("L1.9.TUNJANGAN", None, ix(("k", k))))} / {pc(g("L1.9.LEMBUR_PCT", None, ix(("k", k))))}' for k in K)
  + '. THR Maret, bonus Desember (faktor 1). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Gaji terutang 5 hari, BPJS 10 hari, akrual 5 hari, DPO bahan dan lain 20 hari.')
w()
w('Aset: kiln dan penggilingan (PABRIK, 95 M, akum 30 M, 240 bulan sejak 2019-07); mesin cetak bata ringan baru (capex 2,5 M Januari + 1,5 M Februari, siap Februari, 120 bulan, sisa 200 jt); '
  'truk curah (JUAL, 3 M, akum 1,2 M, 96 bulan, sisa 300 jt, dijual Maret Rp1 M); peralatan kantor (UMUM, 400 jt, akum 200 jt, 36 bulan). '
  'Sewa gudang semen (PABRIK) mulai Februari, 24 bulan, Rp60 jt di muka, diskonto 12%. Prepaid 120 jt dibayar Januari, 12 bulan; saldo pembuka 60 jt ÷ 12. '
  'Kredit investasi 30 M, 12%, angsuran 800 jt; rekening koran 2 M, 15%, plafon 10 M, kas minimum 3 M. PPN 11%, porsi PPN masukan 85%, PPh 22%, koreksi 15 jt, PPh 25 Rp350 jt per bulan. '
  'Beban umum dasar: sewa kantor 25 jt, jasa profesional 40 jt, ATK 5 jt; promosi 60 jt. Imbalan kerja 18 jt per bulan, pesangon 25 jt Februari. Pendapatan bunga 3 jt; lain-lain 10 jt Februari; dividen 2,5 M Maret.')
w()

w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    cap = CAP[t]; x = R[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]
    w(f'### {NB[t]} {t}')
    w()
    w('**Rencana produksi (K-23) dan alur massa (K-21).**')
    rows = []
    for p in P:
        r = PR[t][p]; q = ix(('p', p))
        rows.append([p, f(r['awal'], 3), f(r['jual'], 3),
                     f'{f(r["nxt"], 3)} × {n(g("L3.PRD14.HARI_STOK_JADI", t, q))} ÷ {D} = {f(r["target"], 3)}',
                     f'{f(r["awal"], 3)} × {n(g("L3.PRD14.SUSUT_OPNAME", t, q))} = {f(r["hapus"], 3)}', f(r['prod'], 3), f(r['akhir'], 3),
                     '; '.join(f'{s} {f(r["uin"][s], 3)}' for s in S if lewat(p, s))])
    tb(['Produk', 'Stok awal', 'Jual', 'Target stok', 'Dihapus', 'Produksi = jual + target + hapus − awal', 'Stok akhir', 'Unit masuk tahap (= produksi ÷ hasil kali rendemen hilir)'], rows)
    w('**Jam dan utilisasi (K-20, K-22, K-22a, K-31).**')
    tb(['Tahap', 'Jam tersedia = hk × shift × jam × lini × (1 − henti)', 'Jam mesin', 'Utilisasi', 'Jam orang', 'Shift dibuka', 'Biaya shift'],
       [[s, f'{cap["hk"]} × {n(g("L2.E3.SHIFT", t, ix(("s", s))))} × {n(g("L2.E3.JAM_SHIFT", t, ix(("s", s))))} × {n(g("L2.E3.LINI", t, ix(("s", s))))} × {n(1 - henti(s, t))} = {f(cap["avail"][s], 2)}',
         f(cap['jm_s'][s], 4), n(cap['util'][s]), f(cap['jo_s'][s], 4), cap['shift'][s], f(cap['biaya_shift'][s])] for s in S])
    w(f'Utilisasi penentu {n(cap["umax"])} ({cap["penentu"]}); faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = {n(cap["fs"], 9)}.')
    if any(cap['shift'].values()):
        for s in S:
            if cap['shift'][s]:
                w(f'Shift tambahan {s}: kekurangan {f(cap["kurang"][s], 4)} jam ÷ jam per shift {f(cap["jps"][s], 2)} → dibulatkan ke atas {cap["shift"][s]}; '
                  f'biaya {cap["shift"][s]} × {f(g("L2.E3.BIAYA_SHIFT_DASAR", t, ix(("s", s))))} × {n(IUPAH[t])} = {f(cap["biaya_shift"][s])}.')
    w('Jam mesin per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p], 4)}' for p in P) + f' (jumlah {f(cap["jm_tot"], 4)}). '
      'Jam orang per produk: ' + '; '.join(f'{p} {f(cap["jo_p"][p], 4)}' for p in P) + f' (jumlah {f(cap["jo_tot"], 4)}).')
    w()
    k = IK[t]
    w(f'**Produk ikutan (K-23a, K-23b, K-15).** Terbentuk = m³ masuk pencetakan {f(PR[t][BATA]["uin"][S_CETAK], 4)} × 0,03 = {f(k["bentuk"], 4)} m³. '
      f'NRV = {f(k["harga"])} × (1 − {n(k["olah_pct"])}) = {f(k["nrv"], 2)}; nilai masuk (= kredit ke bata ringan) = {f(k["masuk"], 2)}. '
      f'Target stok = {f(k["bentuk_n"], 4)} × 10 ÷ {D} = {f(k["target"], 4)}; terjual = {f(k["su"], 4)} + {f(k["bentuk"], 4)} − {f(k["target"], 4)} = {f(k["ju"], 4)}. '
      f'Rata-rata = ({f(k["sv"], 2)} + {f(k["masuk"], 2)}) ÷ ({f(k["su"], 4)} + {f(k["bentuk"], 4)}) = {f(k["avg"], 4)}; beban pokok = {f(k["hpp"], 2)}; '
      f'pendapatan = {f(k["ju"], 4)} × {f(k["harga"])} = {f(k["pdpt"], 2)}; biaya olah dan jual = {f(k["olah"], 2)}; saldo akhir {f(k["ev"], 2)} ({f(k["eu"], 4)} m³).')
    w()
    w('**Bahan (K-24..K-27).**')
    tb(['Bahan', 'Pemakaian', 'Target stok = pakai bulan berikut × hari ÷ hari kalender', 'Beli = pakai + target − stok awal', 'Harga', 'Beli Rp', 'Rata-rata = (saldo + beli Rp) ÷ (stok + beli)', 'Pakai Rp', 'Saldo akhir'],
       [[m, f(h['use'], 4), f'{f(h["use_n"], 4)} × {n(g("L3.PRD14.HARI_STOK_BAHAN", t, ix(("m", m))))} ÷ {D} = {f(h["target"], 4)}',
         f'{f(h["use"], 4)} + {f(h["target"], 4)} − {f(h["sq"], 4)} = {f(h["beli"], 4)}', f(h['h'], 4), f(h['beli_rp']),
         f(h['avg'], 4), f(h['use_rp']), f(h['ev'])] for m in M for h in [BH[t][m]]])
    w('**Energi (K-28)** (unit masuk × pemakaian per unit × harga × indeks inflasi ' + n(I, 9) + '):')
    for p in P:
        w(f'- {p}: ' + '; '.join(f'{s}/{j} {f(PR[t][p]["uin"][s], 3)} × {n(v["unit"], 9)} × {f(g(HARGA_EN[j], t))} × {n(I, 6)} = {f(v["rp"])}'
                                 for (s, j), v in EN[t][p]['rinci'].items()) + f'; jumlah **{f(EN[t][p]["tot"])}**')
    w()
    uv = UPAHVAR[t]
    w(f'**SDM (K-51..K-58).** Upah harian = jam orang tahap JAM {f(sum(cap["jo_s"][s] for s in S if BASIS[s] == "JAM"), 4)} × 22.000 × {n(IUPAH[t])} = {f(uv["harian"])}; borongan = '
      + ' + '.join(f'{p} {f(v["u"], 3)} × {f(v["tarif"])} × {n(IUPAH[t])}' for (p, s), v in uv['bor_rinci'].items() if v['u'])
      + f' = {f(uv["borong"])}; upah variabel engine {f(uv["tot"])}; ditambah biaya shift {f(sum(cap["biaya_shift"].values()))}.')
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji (× (1+lembur))', 'Upah harian/borongan/shift', 'THR akrual', 'Bonus akrual', 'BPJS', 'Jumlah biaya', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k_, n(v['hc']), f(v['dasar']), f(v['gaji']), f(v['upah_hb']), f(v['thr']), f(v['bon']), f(v['bpjs']), f(v['tot']), f(v['ug']), f(v['ub']), f(v['thr_ak'])]
        for k_ in K for v in [SD[t][k_]]])
    w('**Overhead (K-29..K-32).**')
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian gerak = tarif × jam mesin × indeks'],
       [[g_, f(c_['pool'][g_]), f(c_['var'][g_]), f(c_['tet'][g_]), f(c_['serap'][g_]),
         f'{f(g(POOL_TARIF_ID[g_], t))} × {f(cap["jm_tot"], 4)} × {n(I, 6)} = {f(c_["gerak"][g_])}' if g_ in c_['gerak'] else ''] for g_ in G])
    w(f'Penyusutan pabrik = kiln {f(FA[t][A[0]]["peny"])} + mesin cetak {f(FA[t][A[1]]["peny"])} + hak guna gudang {f(LS[t]["peny"])} = {f(c_["peny_pabrik"])}. '
      f'Beban kapasitas menganggur = jumlah tetap × (1 − faktor serap) = {f(c_["idle"])}.')
    w()
    w('**Biaya produk (K-33..K-35).**')
    tb(['Produk', 'Bahan', 'Upah langsung (jam orang)', 'Energi', 'Overhead (alokasi + gerak)', 'Kredit ikutan', 'Biaya produksi', 'WIP akhir', 'Biaya selesai',
        'Biaya per unit = (saldo jadi + selesai) ÷ (stok + produksi)', 'Beban pokok', 'Susut opname', 'Saldo jadi'],
       [[p, f(c['bahan']), f(c['upah']), f(c['en']), f'{f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}', f(c['kredit']), f(c['biaya']),
         f'{f(c["biaya"])} × {n(g("L2.E3.HARI_WIP", t, ix(("p", p))))} ÷ {D} = {f(c["wip1"])}', f(c['sel']),
         f'({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(PR[t][p]["awal"], 3)} + {f(PR[t][p]["prod"], 3)}) = {f(c["cpp"], 4)}',
         f'{f(PR[t][p]["jual"], 3)} × {f(c["cpp"], 4)} = {f(c["hpp"])}', f(c['afk']), f(c['fg1'])] for p in P for c in [CO[t][p]]])
    w('**Laba rugi.**')
    w(f'- Pendapatan: kotor {f(sum(v["kot"] for v in x["rev"].values()))} − potongan {f(sum(v["pot"] for v in x["rev"].values()))} − klaim {f(sum(v["kl"] for v in x["rev"].values()))} '
      f'− retur {f(sum(v["ret"] for v in x["rev"].values()))} = neto {f(sum(x["neto_c"].values()))}; + produk ikutan {f(x["pd_ik"])} = **{f(x["pend"])}**.')
    w(f'- Beban pokok = produk {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} + susut opname {f(x["afk"])} + produk ikutan {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} (' + ' + '.join(f'{f(x["vol_c"][c], 3)} × {f(g("L1.8.KIRIM_UNIT", t, ix(("c", c))))}' for c in C) +
      f') + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan truk {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} '
      f'+ olah ikutan {f(x["olah_ik"])} = **{f(x["bj"])}**.')
    w(f'- Beban umum = GA tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} = {f(x["lain"])}. Laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}.')
    w(f'- Keuangan = bunga kredit investasi {f(x["ki0"])} × 12% ÷ 12 = {f(x["bunga_ki"])} + rekening koran {f(x["rk0"])} × 15% ÷ 12 = {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"], 2)} − pendapatan bunga {f(x["pdpt_bunga"])} = {f(x["keu"])}.')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PPh tahun berjalan = max(0; LSP kumulatif + koreksi kumulatif {f(x["pkp"])}) × 22% = {f(x["pph_ytd"])}; beban bulan ini {f(x["pph"])}; laba bersih **{f(x["lb"])}**.')
    w('**Pajak dan modal kerja.**')
    w(f'- PPN keluaran = (neto {f(sum(x["neto_c"].values()))} + ikutan {f(x["pd_ik"])}) × 11% = {f(x["ppn_k"])}. Dasar non-bahan = GA {f(x["ga_tot"])} + pool tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} '
      f'+ kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + olah ikutan {f(x["olah_ik"])} = {f(x["dasar_lain"])}. PPN masukan = (bahan {f(x["beli_b"])} + non-bahan + capex {f(x["capex"])}) × 11% × 85% = {f(x["ppn_m"])}. '
      f'Setoran {f(x["setor"])}; saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**.')
    w(f'- Piutang = ' + '; '.join(f'{c} {f(x["neto_c"][c])} × 1,11 × {n(g("L1.14.DSO", t, ix(("c", c))))} ÷ {D} = {f(x["piut"][c])}' for c in C) + f'; cadangan {f(sum(x["ckpn"].values()))}.')
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,0935 × 20 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,0935 × 20 ÷ {D} = {f(x["ul"])}; akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])}. Aset modal kerja **{f(x["mka"])}**; liabilitas modal kerja **{f(x["mkl"])}** '
      f'(termasuk THR {f(x["thr"])}, gaji {f(x["ug"])}, BPJS {f(x["ubp"])}, bonus {f(x["bon"])}, imbalan {f(x["imb"])}).')
    w('**Arus kas dan neraca.**')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK {f(x["mka"] - x["mka0"])} + kenaikan liabilitas MK {f(x["mkl"] - x["mkl0"])} = **{f(x["op"])}**.')
    w(f'- Investasi = hasil jual {f(x["hasil"])} − capex {f(x["capex"])} = {f(x["inv"])}. Pendanaan sebelum revolver = − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"], 2)} − dividen {f(x["dividen"])} = {f(x["fin0"])}.')
    w(f'- Kas sebelum revolver {f(x["kas_pre"])} vs kas minimum {f(x["KAS_MIN"])} → revolver {f(x["rv"])}; kas akhir **{f(x["kas"])}** (cek kas metode langsung: {f(x["kas_langsung"])}).')
    w(f'- Aset tetap {f(x["fa_h"])} − akumulasi {f(x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"], 2)}; liabilitas sewa {f(x["liab_sewa"], 2)}; pinjaman {f(x["ki"] + x["rk"])}. '
      f'Jumlah aset **{f(x["aset"])}** = liabilitas {f(x["liab"])} + ekuitas {f(x["ek"])} (saldo laba {f(x["sl0"])} + {f(x["lb"])} − {f(x["dividen"])} = {f(x["sl"])}).')
    w()
w('## 4. Ringkasan kunci')
POSL = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
KC = {(r['pos'], r['periode']): r['nilai'] for r in rd(OUT + '/kunci.csv')}
tb(['Pos', *T], [[p_, *[f(int(KC[(p_, t)])) for t in T]] for p_ in POSL])
w()
w(f'## 5. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)')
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
