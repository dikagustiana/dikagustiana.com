# Membangkitkan KUNCI.md PRD-20 dari hitung.py.
NS = {'__name__': 'hitung'}
exec(open('/home/claude/skenario_prd20/kunci/hitung.py', encoding='utf-8').read(), NS)
globals().update({k: v for k, v in NS.items() if not k.startswith('__')})
f = fmt
def f0(x): return fmt(x, 0)
def pc(x): return f"{float(F(x)) * 100:.4g}%".replace('.', ',')
def n(x, d=4): return fmt(x, d)
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-20: kayu olahan (E3) dan mebel (E2) dalam satu entitas, skenario rekaan')
w()
w('Disusun dari `KONTRAK.md`, `PRD-20/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan `PRD-20/masukan/*.csv` apa adanya (tidak diubah). Pola lapis umum diambil dari hitung tangan PRD-03. '
  'Tidak ada registry, paket, mesin, keluaran mesin, atau folder `tertutup/` yang dibaca.')
w()
w('Angka ditampilkan dengan 2 desimal (pemisah ribuan titik, desimal koma). Hitungan memakai pecahan presisi penuh (K-01); '
  'hanya `kunci.csv` (rupiah bulat) dan `kunci_rinci.csv` (6 desimal) yang dibulatkan. Skrip: `/home/claude/skenario_prd20/kunci/hitung.py`, '
  '`tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah industri kayu rekaan menjalankan dua unit dalam satu entitas. **Unit kayu olahan (E3)** menggergaji kayu bulat menjadi papan basah '
  '(rendemen 50%; 44% menjadi sebetan dan serbuk yang dijual, 6% susut ukur), lalu mengeringkannya di tiga kiln (susut pecah 4%). Papan kering '
  'dijual ke pihak luar dan diserahkan ke **unit mebel (E2)** pada biaya per m³. Unit mebel membuat mebel ruang makan, ruang tidur, serta lemari '
  'dan rak melalui stasiun komponen (CNC), perakitan, ampelas dan finishing, serta kemas; mebel diekspor per kontainer (harga USD × kurs), dijual '
  'ke pembeli lokal dan toko, dan ke proyek. Unit reject sebagian dijual sebagai produk KW. Stasiun komponen kekurangan jam di Februari dan Maret '
  'sehingga satu shift cadangan dibuka; kiln menganggur di Januari sehingga timbul beban kapasitas menganggur E3. Mesin komponen CNC baru dibeli '
  'Januari dan Februari, siap pakai Februari; gudang kontainer disewa mulai Februari; truk angkut dijual Maret dengan rugi kecil; THR dibayar '
  'Maret; dividen Rp600 juta di Maret membuat rekening koran ditarik kembali.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |')
w('|---|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f0(g("L1.1.HARI_LIBUR", t))} | {f0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.2f} | {f0(g("L1.1.KURS", t))} |')
w()
w('### E3 kayu olahan')
w(f'- Penjualan papan ke pihak luar: {", ".join(f0(VOL3[t][LUAR]) for t in T)} m³ @ Rp7.800.000; potongan 3%, klaim 0,4% dari kotor, retur 0,5% dari (kotor − potongan). '
  'Kanal transfer: volume = m³ papan dibeli E2, harga = biaya rata-rata per m³ papan bulan itu.')
w('- Rendemen gergaji 0,5; susut kiln 4% (rendemen 0,96); sebetan 0,44 per m³ masuk gergaji; harga sebetan Rp160.000/m³, beban olah 15% (NRV Rp136.000/m³); hari stok sebetan 7.')
w('- Jam mesin per m³ masuk: gergaji 0,25, kiln 2,5; jam orang: 1,2 dan 0,4. Gergaji 2 lini × 1 shift × 8 jam, henti 10%; kiln 3 × 3 shift × 8 jam, henti 5%. Kapasitas normal 0,85.')
w('- Bahan: kayu bulat (resep 1 m³/m³ masuk, selisih pakai 1%, hari stok 20; harga pesanan 2.300.000/2.300.000/2.380.000 + ongkos 170.000 − potongan 90.000 × 0,4, susut terima 2%), '
  'bahan penolong (1 satuan/m³ masuk, Rp42.000, hari stok 30).')
w('- Energi per m³ masuk: gergaji listrik 18 kWh; kiln listrik 30 kWh + panas boiler 1,2 satuan; harga listrik 1.450, panas 210.000; × indeks inflasi.')
w('- Upah borongan gergaji Rp35.000 per m³ keluar gergaji × indeks upah; kiln BULANAN. Hari stok papan jadi 8, hari WIP 6, luas 6.000.')
w('- Pool E3 dasar (Rp juta): listrik 30, air 6, pemeliharaan mesin 28, bangunan 6, rumah tangga 5, mutu 6, asuransi 7; tarif per jam mesin: listrik 12.000, air 2.000, pemeliharaan mesin 15.000. '
  'Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan mesin 40%, mutu 20%. Porsi biaya bersama E3 0,35.')
w()
w('### E2 mebel')
w('| Produk | Kanal | Volume Jan / Feb / Mar | Harga per buah |')
w('|---|---|---|---|')
for p in P2:
    for c in C2:
        hs = ' / '.join(f0(harga2(t, p, c)) for t in T)
        w(f'| {p} | {c} | {" / ".join(f0(VOL2[t][(p, c)]) for t in T)} | {hs} |')
w()
w('Potongan: ekspor 1%, lokal 12%, proyek 5%. Klaim ekspor 0,6%. Retur lokal: ruang makan 1%, ruang tidur 0,8%, lemari 1,2%. '
  'Reject (komponen/perakitan/finishing): ruang makan 3%/1,5%/2%, ruang tidur 3%/2%/2,5%, lemari 2,5%/1%/1,5%. KW: 50%/50%/40% @ 1.200.000/1.500.000/900.000. '
  'Daur ulang reject 3%/3%/2%. Hari stok jadi 15/15/12, hari WIP 6/6/5, luas 1.800/2.000/1.600. Kapasitas normal 0,80; shift cadangan komponen Rp40 juta.')
w()
w('| Bahan E2 | Kelompok | Harga landed Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|')
for m in M2:
    w(f'| {m} | {KEL2[m]} | {" / ".join(f(landed2(t, m)) for t in T)} | {f0(g("L3.PRD20.HARI_STOK_E2", m=m))} | {f0(sa("L2.E2.STOK_UNIT", m=m))} | {f0(sa("L2.E2.SALDO_BAHAN", m=m))} |')
w()
w('Pool E2 dasar (Rp juta): listrik 25, air 8, pemeliharaan mesin 20, bangunan 7, rumah tangga 6, mutu 9, asuransi 6; tarif per jam mesin 4.000/1.000/3.500. '
  'Porsi variabel: SDM tidak langsung 15%, listrik 50%, air 50%, pemeliharaan mesin 35%, mutu 20%. Porsi biaya bersama E2 0,65.')
w()
w('### Lapis umum')
w('SDM: LANGSUNG 135 orang (4.250.000 dasar, lembur 10%), TIDAK_LANGSUNG 20 (4.300.000, lembur 5%), STAF_PABRIK 12 (8.000.000), JUAL 14 (6.000.000), UMUM 14 (10.000.000); '
  'tarif jam harian 23.000; THR Maret, bonus Desember; BPJS Kes 4% (batas 12 juta), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 juta); '
  'hari gaji 5, BPJS 10, akrual 5. Beban umum dasar: sewa kantor 25 juta, jasa profesional 40 juta, ATK 4 juta. Promosi 120 juta, listing lokal 15 juta. '
  'Ongkos kirim: pihak luar 60.000/m³, ekspor 55.000, lokal 40.000, proyek 45.000/buah. Komisi ekspor 2%, lokal 1,5%. DSO 30/–/45/40/50; CKPN 1%/–/0,5%/1,5%/2%. '
  'DPO bahan 20, DPO lain 20. PPN 11%, porsi PPN masukan 0,9, ekspor tanpa PPN. PPh 22%, koreksi 8 juta/bulan, PPh 25 Rp110 juta/bulan. '
  'Kredit investasi Rp6 miliar 12% (angsuran 110 juta), rekening koran Rp600 juta 15% (plafon 3 miliar), kas minimum 1,2 miliar.')
w()

# ------------------------------------------------------------------ langkah hitung
w('## 3. Langkah hitung per bulan')
for t in T:
    x = R[t]; p3 = PR3[t]; c3 = CO3[t]; cp3 = CAP3[t]; cp2 = CAP2[t]; c2 = CO2[t]['_']; D = DAYS[t]
    w()
    w(f'### {NB[t]} {t[:4]} ({D} hari kalender, {f0(HK[t])} hari kerja)')
    w()
    w('#### E2: rencana produksi dan stasiun (K-121a, K-123)')
    w('| Produk | Stok awal | Jual | Target = jual bulan berikut × hari ÷ hari kalender | Produksi | Stok akhir | Input komponen | Reject | Penjualan KW |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P2:
        r = PR2[t][p]
        w(f'| {p} | {f(r["aw"])} | {f(r["jual"])} | {f0(JUAL2[nxt(t)][p])} × {f0(g("L2.E2.DIO_JADI", p=p))} ÷ {D} = {f(r["tgt"])} | {f(r["prod"])} | {f(r["ak"])} | {f(r["inp"])} | {f(r["reject"])} | {f(c2["kw"][p])} |')
    w()
    w('| Stasiun | Jam mesin | Jam tersedia | Utilisasi | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|')
    for s in S2:
        w(f'| {s} | {f(cp2["jm_s"][s])} | {f(cp2["avail"][s])} | {n(cp2["util"][s])} | {f0(cp2["shift"][s]["n"])} | {f(cp2["shift"][s]["biaya"])} |')
    w(f'Utilisasi penentu E2 = {n(cp2["umax"])}; faktor serap E2 = min(1; {n(cp2["umax"])} ÷ 0,80) = {n(cp2["fs"])}.')
    w()
    w('#### E2: pemakaian dan pembelian bahan satuan (K-124, K-126)')
    w('| Bahan | Stok awal | Pemakaian | Target | Pembelian satuan | Harga | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for m in M2:
        b = BH2[t][m]
        w(f'| {m} | {f(b["sq"])} | {f(b["use"])} | {f(b["tgt"])} | {f(b["beli"])} | {f(b["h"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w(f'Pembelian papan E2 = **volume transfer** {f(TRVOL[t])} m³ (K-142); harga papan = biaya per m³ papan E3 bulan ini (dihitung di bawah).')
    w()
    w('#### E3: rencana papan, rendemen, kapasitas (K-21..K-23)')
    w(f'- Jual = {f0(VOL3[t][LUAR])} + {f(VOL3[t][TRF])} = {f(p3["jual"])} m³; target = {f(JUAL3[nxt(t)])} × 8 ÷ {D} = {f(p3["tgt"])}; '
      f'produksi = {f(p3["jual"])} + {f(p3["tgt"])} − {f(p3["aw"])} = **{f(p3["prod"])}** m³; stok akhir {f(p3["ak"])}.')
    w(f'- Masuk kiln = {f(p3["prod"])} ÷ 0,96 = {f(p3["uin"][KILN])}; input produksi (kayu bulat masuk gergaji) = {f(p3["prod"])} ÷ 0,48 = **{f(p3["inp"])}** m³; '
      f'sebetan terbentuk = × 0,44 = {f(p3["seb"])} m³.')
    for s in S3:
        w(f'- {s}: jam mesin {f(cp3["jm_s"][s])}, tersedia {f(cp3["avail"][s])}, utilisasi {n(cp3["util"][s])}, kekurangan jam {f(cp3["shift"][s]["kur"])}, shift dibuka {f0(cp3["shift"][s]["n"])}.')
    w(f'- Utilisasi penentu E3 = {n(cp3["umax"])}; faktor serap = min(1; {n(cp3["umax"])} ÷ 0,85) = **{n(cp3["fs"], 6)}**.')
    w(f'- Upah borongan E3 = m³ keluar gergaji {f(p3["uout"][GERG])} × 35.000 × {float(IUPAH[t]):.2f} = **{f(cp3["uv"])}**.')
    w()
    w('#### E3: bahan, sebetan, energi (K-23a, K-23b, K-24..K-28)')
    w('| Bahan | Stok awal | Pemakaian | Target | Beli | Landed | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M3:
        b = BH3[t][m]
        w(f'| {m} | {f(b["sq"])} | {f(b["use"])} | {f(b["tgt"])} | {f(b["beli"])} | {f(b["landed"])} | {f(b["h"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    s_ = SB[t]
    w(f'- Sebetan: stok awal {f(s_["sq"])} m³ / Rp{f(s_["sv"])}; terbentuk {f(s_["terb"])} × 136.000 = kredit **{f(s_["masuk"])}**; target {f(s_["tgt"])}; '
      f'terjual {f(s_["jual"])} m³; rata-rata {f(s_["avg"])}; beban pokok sebetan **{f(s_["hpp"])}**; pendapatan = {f(s_["jual"])} × 160.000 = **{f(s_["pdpt"])}**; '
      f'beban olah 15% = {f(s_["beban"])}; saldo akhir {f(s_["eq"])} m³ / Rp{f(s_["ev"])}.')
    w(f'- Energi E3 = ' + ' + '.join(f'{k_[0]}/{k_[1]} {f(v)}' for k_, v in c3['en'].items()) + f' = **{f(c3["energi"])}**.')
    w()
    w('#### SDM lapis umum (K-51..K-58)')
    w('| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        d = SD[t][k]
        w(f'| {k} | {f(d["gaji"])} | {f(d["harian"])} | {f(d["thr"])} | {f(d["bon"])} | {f(d["bpjs"])} | {f(d["tot"])} | {f(d["ug"])} | {f(d["ub"])} | {f(d["thr_ak"])} | {f(d["bon_ak"])} |')
    hp = SD[t]['LANGSUNG']['hp']
    w(f'Upah harian LANGSUNG = borongan E3 {f(hp["e3"])} + shift E3 {f(hp["sh3"])} + upah harian dan borongan E2 {f(hp["e2"])} + shift E2 {f(hp["sh2"])}.')
    w()
    w('#### E3: overhead, biaya produksi, barang jadi (K-29..K-35)')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |')
    w('|---|---|---|---|---|---|')
    for gg in G:
        w(f'| {gg} | {f(c3["pool"][gg])} | {f(c3["var"][gg])} | {f(c3["tet"][gg])} | {f(c3["serap"][gg])} | {f(c3["keg"].get(gg, 0))} |')
    w(f'- Overhead papan = {f(sum(c3["alok"].values()))} + {f(sum(c3["keg"].values()))} = **{f(c3["ovh"])}**; beban kapasitas menganggur E3 **{f(c3["idle"])}**.')
    w(f'- Upah langsung papan = biaya SDM LANGSUNG {f(SD[t]["LANGSUNG"]["tot"])} × 0,35 = **{f(c3["upah"])}**.')
    w(f'- Biaya produksi = bahan {f(c3["bahan"])} + upah {f(c3["upah"])} + energi {f(c3["energi"])} + overhead {f(c3["ovh"])} − kredit sebetan {f(c3["kredit"])} = **{f(c3["biaya"])}**.')
    w(f'- WIP akhir = {f(c3["biaya"])} × 6 ÷ {D} = {f(c3["wip1"])}; biaya selesai = {f(c3["biaya"])} + {f(c3["wip0"])} − {f(c3["wip1"])} = {f(c3["sel"])}.')
    w(f'- Biaya per m³ = ({f(c3["fg0"])} + {f(c3["sel"])}) ÷ ({f(p3["aw"])} + {f(p3["prod"])}) = **{f(c3["cpp"])}** = harga transfer.')
    w(f'- Beban pokok papan = {f(p3["jual"])} × {f(c3["cpp"])} = {f(c3["hpp"])} (transfer {f(c3["hpp_trf"])}); saldo jadi akhir {f(c3["fg1"])}.')
    w(f'- Beban pokok E3 ke lapis umum = {f(c3["hpp"])} + {f(c3["idle"])} + {f(SB[t]["hpp"])} = **{f(c3["if_hpp"])}**.')
    w()
    w('#### E3: pendapatan (K-10..K-14)')
    for c in C3:
        r = REV3[t][c]
        w(f'- {c}: {f(r["v"])} × {f(r["h"])} = {f(r["kot"])}; potongan {f(r["pot"])}; klaim {f(r["kl"])}; retur {f(r["ret"])}; neto **{f(r["neto"])}**; dasar piutang/PPN {f(r["dasar"])}.')
    w()
    w('#### E2: overhead, upah, biaya produksi (K-128..K-135)')
    w('| Pool | Nilai (dasar) | Variabel | Tetap terserap | Mengikuti kegiatan |')
    w('|---|---|---|---|---|')
    for gg in G:
        w(f'| {gg} | {f(c2["pool"][gg])} | {f(c2["var"][gg])} | {f(c2["serap"][gg])} | {f(c2["keg"].get(gg, 0))} |')
    w(f'Biaya SDM LANGSUNG × 0,65 = {f(c2["L2tot"])}; upah harian dan borongan E2 {f(cp2["uv_tot"])}; shift E2 {f(cp2["shift_tot"])}; sisa {f(c2["sisa"])} dibagi menurut jam orang (jumlah {f(c2["jo_tot"])}). '
      f'Beban kapasitas menganggur E2 {f(c2["idle"])}.')
    w()
    w('| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 (sisa) | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per buah | Beban pokok | Saldo jadi akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P2:
        o = CO2[t][p]; u = o['upah']
        w(f'| {p} | {f(o["bahan"])} | {f(u["b1"])} | {f(u["b2"])} | {f(u["b3"])} | {f(o["en"])} | {f(o["ovh"])} | {f(o["biaya"])} | {f(o["wip1"])} | {f(o["sel"])} | {f(o["cpp"])} | {f(o["hpp"])} | {f(o["fg1"])} |')
    w()
    w('#### E2: pendapatan (K-110..K-114)')
    w('| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P2:
        for c in C2:
            r = REV2[t][(p, c)]
            w(f'| {p} | {c} | {f0(r["v"])} | {f(r["h"])} | {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w()
    w('#### Laba rugi (K-100, K-142)')
    w(f'- Pendapatan bersih = neto kanal {f(sum(x["neto_c"].values()))} + sebetan {f(x["seb"])} + KW {f(x["kw"])} − penjualan internal {f(x["internal"])} = **{f(x["pend"])}**.')
    w(f'- Beban pokok = E3 {f(x["hpp3"])} + E2 {f(x["hpp2"])} − internal {f(x["internal"])} = **{f(x["hpp"])}**; laba kotor {f(x["pend"] - x["hpp"])}.')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + '
      f'penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} + beban olah sebetan {f(x["jual_eng"])} = **{f(x["bj"])}**.')
    w(f'- Beban umum = GA {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(x["lainl"])} = {f(x["lain"])}; laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}.')
    w(f'- Beban keuangan = bunga KI {f(x["bunga"][FBERJ])} + bunga RK {f(x["bunga"][FREV])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pbunga"])} = {f(x["keu"])}; laba sebelum pajak **{f(x["lsp"])}**.')
    w(f'- PPh tahun berjalan = max(0; {f(x["pkp"])}) × 22% = {f(x["pph_ytd"])}; beban bulan ini {f(x["pph"])}; laba bersih **{f(x["lb"])}**.')
    w()
    w('#### Pajak dan modal kerja (K-80..K-96)')
    w(f'- PPN keluaran = (dasar kanal kena PPN {f(sum(x["dasar_c"][c] * gt("L1.13.PORSI_KENA_PPN", t, c=c) for c in C))} + sebetan + KW) × 11% = {f(x["ppn_k"])}.')
    w(f'- Pembelian bersih = E3 {f(x["beli3"])} + E2 {f(x["beli2"])} − internal {f(x["internal"])} = {f(x["beli_b"])}; dasar non-bahan {f(x["dasar_lain"])} (overhead tunai kedua engine {f(x["tunai"])}); capex {f(x["capex"])}.')
    w(f'- PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + {f(x["capex"])}) × 11% × 0,9 = {f(x["ppn_m"])}; setoran {f(x["setor"])}; saldo PPN {f(x["ppn_awal"])} → **{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = **{f(x["pph_akhir"])}**.')
    w(f'- Piutang: ' + '; '.join(f'{c} {f(x["piut"][c])} (CKPN {f(x["ckpn"][c])})' for c in C) + '.')
    w(f'- Persediaan = bahan E3 {f(x["pers_b3"])} + bahan E2 {f(x["pers_b2"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + sebetan {f(x["pers_i"])} = {f(x["pers"])}.')
    w(f'- Aset modal kerja **{f(x["mka"])}**; liabilitas modal kerja = utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + '
      f'BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} = **{f(x["mkl"])}**.')
    w()
    w('#### Arus kas dan neraca (K-71, K-102, K-103)')
    w(f'- Operasi = {f(x["lb"])} + {f(x["peny_tot"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**; pendanaan sebelum revolver = −{f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; revolver {f(x["rv"])}; kas akhir **{f(x["kas"])}** (cek metode langsung: {f(x["kas_langsung"])}).')
    w(f'- Aset = kas + modal kerja + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**; '
      f'liabilitas = {f(x["mkl"])} + pinjaman {f(sum(x["pinj"].values()))} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; ekuitas = {f(x["modal"])} + saldo laba {f(x["sl"])} = **{f(x["ek"])}**.')
w()
w('## 4. Ringkasan pos laporan')
w('Lihat `kunci.csv` (pos laporan dan `AKUN:` TB) dan `kunci_rinci.csv` (pos rinci per anggota, 6 desimal).')
# ---------------------------------------------------------------- revisi 11: akun BIAYA_DISERAP dan kontrol TB (dari kontrol11.json buatan tulis.py)
import json
K11 = json.load(open('/home/claude/skenario_prd20/kunci/kontrol11.json'))
def r11(v): return f"{rnd(F(v)):,}".replace(',', '.')
w()
w('## 5. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)')
w()
w('Biaya konversi yang bulan itu dibebankan ke produk (K-33 butir 2 dan K-133, K-28 dan K-128, K-32 dan K-132; bagian O.2): pengurang beban, saldo kredit, kumulatif sejak Januari. '
  'Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.')
w()
w('| Butir | ' + ' | '.join(c['t'] for c in K11) + ' |'); w('|---|' + '---:|' * len(K11))
for nm, kk in [('Upah langsung E3 (papan)', 'upah3'), ('Energi proses E3', 'energi3'), ('Overhead per produk E3', 'ovh3'), ('Upah langsung E2 (mebel)', 'upah2'), ('Energi proses E2', 'energi2'), ('Overhead per produk E2', 'ovh2'), ('Diserap bulan itu', 'bulan')]:
    w(f'| {nm} | ' + ' | '.join(r11(c[kk]) for c in K11) + ' |')
w('| **AKUN:BIAYA_DISERAP (kumulatif)** | ' + ' | '.join(f'**{r11(-F(c["diserap"]))}**' for c in K11) + ' |')
w('| Jumlah akun neraca | ' + ' | '.join(r11(c['neraca']) for c in K11) + ' |')
w('| Jumlah akun laba rugi | ' + ' | '.join(r11(c['lr']) for c in K11) + ' |')
w('| Laba bersih kumulatif | ' + ' | '.join(r11(c['lb_kum']) for c in K11) + ' |')
w('| Saldo akun IDLE | ' + ' | '.join(r11(c['idle_kum']) for c in K11) + ' |')
w('| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | ' + ' | '.join(r11(c['selisih_lr']) for c in K11) + ' |')
w('| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | ' + ' | '.join(r11(c['silang']) for c in K11) + ' |')
w('| Selisih: HPP kedua engine lawan bahan dipakai (termasuk papan) − kredit sebetan + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | ' + ' | '.join(r11(c['hpp']) for c in K11) + ' |')
w()
w('Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai SALDO_LABA dari hitungan yang sama; akun itu tidak ditulis di `kunci.csv`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
