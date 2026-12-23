# Membangkitkan KUNCI.md PRD-25 dari hitung.py (hitung tangan penyusun kunci).
exec(open('/home/claude/skenario_prd25/kunci/hitung.py').read())
f = fmt
def f0(x): return fmt(x, 0)
def pc(x): return f"{float(F(x))*100:.4g}%".replace('.', ',')
def d6(x): return f"{float(F(x)):.6f}".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
SP = {'produk cair (sampo dan sabun cair)': 'cair', 'deterjen bubuk': 'deterjen', 'sabun batangan': 'sabun', 'maklon private label': 'maklon'}
SS = {'penimbangan dan mixing bulk': 'mixing', 'filling dan capping': 'filling', 'plodding dan stamping': 'plodding',
      'labeling dan packing': 'labeling', 'uji dan rilis': 'uji'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-25: pabrik produk perawatan diri dan rumah tangga (rekaan)')
w()
w('Disusun dengan tangan oleh penyusun kunci, hanya dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-25, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, '
  '`POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (sudah ditetapkan, tidak diubah). Pola lapis umum diambil dari '
  'hitung tangan PRD-03 yang sudah cocok, lalu disesuaikan dengan butir bertanda † di PRD-25. Tidak ada rumus registry, paket, folder tertutup, '
  'skrip mesin, atau keluaran mesin yang dibaca.')
w()
w('Hitungan pendamping: `/home/claude/skenario_prd25/kunci/hitung.py` (pecahan penuh), `tulis.py` (kunci.csv, kunci_rinci.csv, pemeriksaan), '
  '`kunci_md.py` (berkas ini). Angka di sini ditampilkan dua desimal (titik ribuan, koma desimal); `kunci.csv` dibulatkan ke rupiah, '
  '`kunci_rinci.csv` enam desimal.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik rekaan membuat empat produk: **produk cair** (sampo dan sabun cair, botol 0,4 kg), **deterjen bubuk** (pouch 0,5 kg), '
  '**sabun batangan**, dan **maklon private label** (refill 0,8 kg untuk pemilik merek). Lima stasiun berurutan: penimbangan dan mixing bulk, '
  'filling dan capping, plodding dan stamping, labeling dan packing, uji dan rilis. Sabun batangan tidak lewat mixing dan filling; tiga produk lain '
  'tidak lewat plodding. Filling adalah titik sempit: di Februari jam mesin yang dibutuhkan melampaui jam tersedia shift dasar sehingga satu shift '
  'cadangan dibuka (Rp60 jt × indeks upah); di Maret utilisasi filling 99,7% sehingga tidak ada shift tambahan.')
w()
w('Kanal: ritel modern (potongan 10%, bayar 45 hari, listing Rp15 jt/bulan, klaim produk cair 0,3%), distributor dan grosir (potongan 5%, 30 hari), '
  'daring (potongan 8%, 7 hari, komisi 5%, ongkos kirim Rp900/pcs), pemilik merek maklon (tanpa potongan, 45 hari). Harga maklon naik dari Rp20.000 ke '
  'Rp20.500 di Maret; harga pesanan bahan bulk naik ke Rp11.600/kg di Maret dan noodle sabun ke Rp21.500/kg mulai Februari. Upah naik 6,5% di Januari; '
  'inflasi 0,3% per bulan. Mesin filling tambahan dibeli Februari (Rp350 jt) dan siap pakai Maret; kendaraan distribusi dijual Maret Rp250 jt; '
  'gudang bahan kemasan disewa mulai Februari (PSAK 116, tujuan PABRIK). Kredit investasi cair Rp250 jt di Februari; THR dibayar Maret; dividen '
  'Rp400 jt di Maret. Kas tidak pernah turun di bawah minimum Rp600 jt sehingga rekening koran tidak ditarik. Skenario dasar: semua input skenario kosong.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f0(DAYS[t]-HK[t])} | {f0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.3f} |')
w()
w('### Penjualan (K-10..K-14)')
w('| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Harga daftar Jan / Feb / Mar | Potongan | Klaim | Retur |')
w('|---|---|---|---|---|---|---|')
for p in P:
    for c in C:
        if not any(VOL[t][(p, c)] for t in T): continue
        w(f'| {p} | {c} | {" / ".join(f0(VOL[t][(p,c)]) for t in T)} | {" / ".join(f0(REV[t][(p,c)]["h"]) for t in T)} | '
          f'{pc(g("L3.PRD25.DISKON_KANAL", ix(c=c)))} | {pc(g("L2.E2.KLAIM_PCT", ix(p=p,c=c)))} | {pc(g("L3.PRD25.RETUR_KANAL", ix(p=p,c=c)))} |')
w()
w('Afal: deterjen 30% reject terjual @ Rp3.000, sabun 50% @ Rp800 (tunai, kena PPN). Ongkos kirim/pcs: ritel 250, distributor 150, maklon 200, '
  'daring 900. Semua kanal kena PPN penuh (11%). Cadangan kerugian: ritel 1%, distributor 1%, maklon 0,5%, daring 0%.')
w()
w('### Stasiun (K-20, K-22, K-22a)')
w('| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah |')
w('|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {f0(g("L3.PRD25.LINI_L3", ix(s=s)))} | {f0(g("L3.PRD25.SHIFT_L3", ix(s=s)))} | {f0(g("L3.PRD25.JAM_SHIFT_L3", ix(s=s)))} | '
      f'{pc(g("L3.PRD25.HENTI_LAIN_PCT", ix(s=s)))} | {float(g("L3.PRD25.SETUP_JAM", ix(s=s)))} × {f0(g("L3.PRD25.SETUP_KALI", ix(s=s)))} | {BASIS_UPAH[s]} |')
w()
w('Utilisasi normal 85%. Shift cadangan hanya filling (1 shift, Rp60.000.000 per shift per bulan, harga Des 2026). Tarif jam harian Rp24.000, '
  'tarif borongan labeling Rp45/pcs keluar (keduanya × indeks upah 1,065).')
w()
w('| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk | Reject |')
w('|---|---|---|---|---|')
for p in P:
    for s in S:
        if LEWAT[(p, s)]:
            w(f'| {SP[p]} | {SS[s]} | {float(g("L3.PRD25.JAM_MESIN_STD", ix(p=p,s=s)))} | {float(g("L3.PRD25.JAM_ORANG_STD", ix(p=p,s=s)))} | {pc(REJ[(p,s)])} |')
w()
w('### Barang jadi, resep, bahan (K-23..K-27)')
w('| Produk | Stok awal (pcs) | Saldo awal Rp | Hari stok | Hapus | Hari BDP | WIP awal | Rework | Luas m² |')
w('|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {SP[p]} | {f0(sa("L2.E2.STOK_JADI_UNIT", ix(p=p)))} | {f0(sa("L2.E2.SALDO_JADI", ix(p=p)))} | {f0(g("L3.PRD25.HARI_FG", ix(p=p)))} | '
      f'{pc(g("L3.PRD25.HAPUS_PCT", ix(p=p)))} | {f0(g("L3.PRD25.HARI_BDP", ix(p=p)))} | {f0(sa("L2.E2.SALDO_WIP", ix(p=p)))} | '
      f'{pc(g("L3.PRD25.REWORK_L3", ix(p=p)))} | {f0(g("L2.E2.LUAS_PRODUK", ix(p=p)))} |')
w()
w('Resep per pcs (K-24):')
w('| Produk | ' + ' | '.join(M) + ' |')
w('|---|' + '---|' * len(M))
for p in P: w(f'| {SP[p]} | ' + ' | '.join(d6(resep(p, m, T[0])) for m in M) + ' |')
for p in P:
    if g('L3.PRD25.RENDEMEN_BULK', ix(p=p)):
        w(f'- bulk {SP[p]} = {float(g("L3.PRD25.TAKARAN_ISI", ix(p=p)))} × (1 + {float(g("L3.PRD25.OVERFILL", ix(p=p)))}) ÷ '
          f'{float(g("L3.PRD25.RENDEMEN_BULK", ix(p=p)))} = {d6(resep(p, "bahan baku bulk", T[0]))} kg/pcs')
w()
w('| Bahan | Basis | Selisih pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Landed Jan/Feb/Mar | Hari stok | Stok awal | Saldo awal |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {BASIS_PAKAI[m]} | {pc(g("L3.PRD25.SELISIH_PAKAI_STD", ix(m=m)))} | {" / ".join(f0(g("L3.PRD25.HARGA_PO", ix(m=m), t)) for t in T)} | '
      f'{pc(g("L3.PRD25.POTONGAN_LOT", ix(m=m)))} | {f0(g("L3.PRD25.ONGKOS_ANGKUT", ix(m=m)))} | {pc(g("L3.PRD25.SUSUT_TERIMA", ix(m=m)))} | '
      f'{" / ".join(f(BH[t][m]["landed"]) for t in T)} | {f0(g("L3.PRD25.HARI_STOK", ix(m=m)))} | {f0(sa("L2.E2.STOK_UNIT", ix(m=m)))} | '
      f'{f0(sa("L2.E2.SALDO_BAHAN", ix(m=m)))} |')
w()
w('Landed = (harga PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima). Energi: listrik Rp1.450, uap Rp450 per satuan (× indeks inflasi), '
  'pemakaian per unit keluar stasiun sesuai `isian.csv` (L3.PRD25.ENERGI_STD).')
w()
w('### Overhead pabrik (K-29..K-31)')
w('Dasar bulanan (harga Des 2026): listrik Rp40 jt, air Rp15 jt, pemeliharaan mesin Rp25 jt, pemeliharaan bangunan Rp8 jt, rumah tangga Rp8 jt, '
  'mutu Rp20 jt, asuransi Rp6 jt. Tarif per jam mesin: listrik Rp20.000, air Rp6.000, pemeliharaan mesin Rp10.000. Porsi variabel: listrik 50%, '
  'air 40%, pemeliharaan mesin 30%. Porsi biaya bersama 100%.')
w()
w('### Lapis umum')
w('| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |')
w('|---|---|---|---|---|---|---|')
for k in K:
    kk = ix(k=k)
    w(f'| {k} | {f0(g("L1.9.HC_DASAR", kk))} | {f0(g("L1.9.GAJI_POKOK", kk) + g("L1.9.TUNJANGAN", kk))} | {pc(g("L1.9.LEMBUR_PCT", kk))} | '
      f'{f0(sa("L1.9.UTANG_GAJI", kk))} | {f0(sa("L1.9.UTANG_BPJS", kk))} | {f0(sa("L1.9.UTANG_THR", kk))} |')
w()
w('THR dan bonus 1× upah, THR dibayar Maret, bonus Desember. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3% (tanpa batas), '
  'JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, DPO bahan 30, DPO lain 20. Beban umum dasar: sewa kantor Rp12 jt, '
  'jasa profesional Rp20 jt, ATK Rp3 jt (× indeks inflasi). Promosi Rp90 jt × indeks. Imbalan kerja Rp8 jt/bulan, pesangon Rp10 jt di Februari. '
  'Prepaid: saldo awal Rp12 jt dan bayar Rp36 jt di Januari, masa 12 bulan. PPN 11%, porsi PPN masukan 90%, PPh 22%, koreksi fiskal Rp4 jt/bulan, '
  'PPh 25 Rp40 jt/bulan. Pendapatan bunga Rp0,5 jt/bulan, lain-lain Rp2 jt di Februari. Kredit investasi saldo Rp2 M, bunga 11%, angsuran Rp40 jt/bulan; '
  'rekening koran plafon Rp2 M, 14%, kas minimum Rp600 jt.')
w()
w('| Aset | Tujuan | Umur | Nilai sisa | Harga awal | Akumulasi awal | Penyusutan/bulan |')
w('|---|---|---|---|---|---|---|')
for a in A:
    d0 = AS[a]; pn = [FA[t][a]['peny'] for t in T]
    w(f'| {a} | {d0["tuj"]} | {f0(d0["umur"])} | {f0(d0["sisa"])} | {f0(d0["h0"])} | {f0(d0["ak0"])} | {" / ".join(f(v) for v in pn)} |')
w()

# ---------------------------------------------------------------- langkah hitung
w('## 3. Langkah hitung per bulan')
for t in T:
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]
    w()
    w(f'### {NB[t]} 2027 ({t}; hari kalender {D}, hari kerja {f0(HK[t])})')
    w()
    w('**Rencana barang jadi dan alur unit (K-23, K-21a).**')
    w('| Produk | Jual | Target akhir = jual bln berikut × hari ÷ hari kal | Dihapus = awal × % | Produksi | Stok akhir | Input produksi | Reject total |')
    w('|---|---|---|---|---|---|---|---|')
    for p in P:
        r = PR[t][p]
        w(f'| {SP[p]} | {f0(r["jual"])} | {f0(JUAL[nxt(t)][p])} × {f0(g("L3.PRD25.HARI_FG", ix(p=p)))} ÷ {D} = {f(r["target"])} | '
          f'{f0(r["awal"]) if r["awal"].denominator == 1 else f(r["awal"])} × {pc(g("L3.PRD25.HAPUS_PCT", ix(p=p)))} = {f(r["hapus"])} | '
          f'{f(r["prod"])} | {f(r["akhir"])} | {f(r["inp"])} | {f(r["reject"])} |')
    w()
    w('Unit masuk stasiun = produksi ÷ hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir:')
    w('| Produk | ' + ' | '.join(SS[s] for s in S) + ' |')
    w('|---|' + '---|' * len(S))
    for p in P: w(f'| {SP[p]} | ' + ' | '.join(f(PR[t][p]['uin'][s]) for s in S) + ' |')
    w()
    w('**Kapasitas (K-20, K-22, K-22a).**')
    w('| Stasiun | Jam kotor = HK × shift × jam × lini | Henti = lain + setup ÷ kotor | Tersedia | Jam mesin | Utilisasi | Jam 1 shift | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {SS[s]} | {f(cap["kotor"][s])} | {d6(cap["henti"][s])} | {f(cap["avail"][s])} | {f(cap["jm_s"][s])} | {d6(cap["util"][s])} | '
          f'{f(cap["jam1"][s])} | {f0(cap["shift"][s])} | {f(cap["bshift"][s])} |')
    w()
    sf = 'filling dan capping'
    if cap['kurang'][sf]:
        w(f'Filling kurang {f(cap["kurang"][sf])} jam; {f(cap["kurang"][sf])} ÷ {f(cap["jam1"][sf])} = {d6(cap["kurang"][sf]/cap["jam1"][sf])}, '
          f'dibulatkan ke atas = 1, dibatasi cadangan 1 → 1 shift × 60.000.000 × {float(IUPAH[t])} = {f(cap["bshift"][sf])}.')
    w(f'Utilisasi penentu = {d6(cap["umax"])}; faktor serap = min(1; {d6(cap["umax"])} ÷ 0,85) = {d6(cap["fs"])}. '
      f'Jam mesin semua produk = {f(cap["jm_tot"])}; jam orang semua produk = {f(cap["jo_tot"])}.')
    w()
    w('**Bahan (K-25..K-27).**')
    w('| Bahan | Pakai | Pakai bln berikut | Target = berikut × hari ÷ hari kal | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["use"])} | {f(b["use_n"])} | {f(b["target"])} | {f(b["sq"])} | {f(b["beli"])} | {f(b["h"])} | {f(b["beli_rp"])} | '
          f'{f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    w('Pakai MASUK = input produksi × resep × (1 − rework) × (1 + selisih); pakai BAGUS = produksi × resep × (1 + selisih).')
    w()
    w('**SDM (K-51..K-58).**')
    w('| Kelompok | Dasar upah | Gaji | Upah harian+borongan (termasuk shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | '
          f'{f(s_["ug"])} | {f(s_["ub"])} | {f(s_["thr_ak"])} |')
    w()
    w(f'Upah harian dan borongan engine (tanpa shift) = {f(c_["uv_tot"])}: jam orang filling × 24.000 × {float(IUPAH[t])} + unit keluar labeling × 45 × {float(IUPAH[t])}. '
      f'Biaya shift = {f(c_["sh_tot"])}. Sisa upah langsung (gaji bulanan, THR, bonus, BPJS LANGSUNG) = {f(c_["langsung"])} − {f(c_["uv_tot"])} − {f(c_["sh_tot"])} = {f(c_["sisa"])}, dibagi menurut jam orang.')
    w()
    w('**Pool overhead (K-29..K-32).**')
    w('| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |')
    w('|---|---|---|---|---|---|---|')
    for g_ in G:
        w(f'| {g_} | {f(c_["pool"][g_])} | {f(c_["gerak"].get(g_, 0))} | {f(c_["var"][g_])} | {f(c_["tet"][g_])} | {f(c_["serap"][g_])} | '
          f'{f(c_["tet"][g_] - c_["serap"][g_])} |')
    w(f'| **jumlah** | {f(sum(c_["pool"].values()))} | {f(sum(c_["gerak"].values()))} | | | | **{f(c_["idle"])}** |')
    w()
    w(f'Bagian gerak = tarif × {f(cap["jm_tot"])} jam mesin × {float(I):.9f}; dibagi ke produk menurut jam mesin. Penyusutan pabrik = aset PABRIK + aset hak guna PABRIK.')
    w()
    w('**Biaya produk (K-28, K-33..K-35).**')
    w('| Produk | Bahan | Upah var | Shift | Sisa upah | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Selesai | Biaya/unit | HPP | Afkir | Saldo jadi |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        co = CO[t][p]; u = co['upah']
        w(f'| {SP[p]} | {f(co["bahan"])} | {f(u["b1"])} | {f(u["b2"])} | {f(u["b3"])} | {f(u["tot"])} | {f(co["en"]["tot"])} | {f(co["ovh"])} | '
          f'{f(co["biaya"])} | {f(co["wip1"])} | {f(co["sel"])} | {f(co["cpp"])} | {f(co["hpp"])} | {f(co["afk"])} | {f(co["fg1"])} |')
    w()
    w('WIP akhir = biaya produksi × hari BDP ÷ hari kalender; selesai = biaya + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + selesai) ÷ (stok awal + produksi); '
      'HPP = jual × biaya/unit; afkir = dihapus × biaya/unit.')
    w()
    w('**Pendapatan (K-10..K-16).**')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for p in P:
        for c in C:
            v = REV[t][(p, c)]
            if v['v']: w(f'| {SP[p]} | {c} | {f(v["kot"])} | {f(v["pot"])} | {f(v["kl"])} | {f(v["ret"])} | {f(v["neto"])} |')
    w()
    w('Afal: ' + '; '.join(f'{SP[p]} {f(PR[t][p]["reject"])} × {pc(g("L3.PRD25.AFAL_JUAL_PCT", ix(p=p)))} × {f0(g("L3.PRD25.NRV_AFAL", ix(p=p)))} = {f(x["kw"][p])}'
                         for p in P if x['kw'][p]) + '.')
    w()
    w('**Laba rugi (K-37, K-44, K-45, K-100).**')
    w(f'- Pendapatan bersih = Σ neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))} = **{f(x["pend"])}**')
    w(f'- Beban pokok = HPP {f(x["hpp_p"])} + afkir {f(x["afk"])} + menganggur {f(x["idle"])} = **{f(x["hpp"])}**')
    w(f'- Laba kotor = **{f(x["pend"] - x["hpp"])}**')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi 90.000.000 × {float(I):.9f} = {f(x["promosi"])} + listing {f(x["listing"])} '
      f'+ SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + beban kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} '
      f'+ amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} = **{f(x["lain"])}**')
    w(f'- Laba usaha = **{f(x["ebit"])}**; penyusutan total = aset tetap {f(x["peny_fa"])} + hak guna {f(LS[t]["peny"])} = **{f(x["peny_tot"])}**; EBITDA = **{f(x["ebitda"])}**')
    w(f'- Beban keuangan = bunga KI {f(x["ki0"])} × 11% ÷ 12 = {f(x["bunga_ki"])} + bunga RK {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pbunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak = **{f(x["lsp"])}**; PKP kumulatif = {f(x["lsp_ytd"])} + koreksi {f(x["kor_ytd"])} = {f(x["pkp"])}; PPh tahun berjalan = 22% × PKP = '
      f'**{f(x["pph_ytd"])}**; beban pajak kini bulan ini = **{f(x["pph"])}**')
    w(f'- Laba bersih = laba komprehensif = **{f(x["lb"])}**')
    w()
    w('**Pajak dan modal kerja (K-80..K-96).**')
    w(f'- PPN keluaran = (Σ neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))}) × 11% = {f(x["ppn_k"])}')
    w(f'- Dasar non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead tunai pool 4–10 {f(x["ovh_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} '
      f'+ promosi {f(x["promosi"])} + listing {f(x["listing"])} = **{f(x["dasar_lain"])}**')
    w(f'- PPN masukan = (beli bahan {f(x["beli_b"])} + dasar non-bahan + capex {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}')
    w(f'- Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setor {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w('- Piutang = neto kanal × 1,11 × DSO ÷ hari kalender: ' + '; '.join(f'{c} {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C))
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["ovh_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + BDP {f(x["pers_w"])} + jadi {f(x["pers_j"])}; prepaid {f(x["prepaid"])}; liabilitas imbalan {f(x["imb"])}')
    w(f'- Aset modal kerja = **{f(x["mka"])}**; liabilitas modal kerja (termasuk saldo PPN dan utang PPh bertanda) = **{f(x["mkl"])}**')
    w()
    w('**Arus kas dan neraca (K-102, K-103).**')
    w(f'- Operasi = laba {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) '
      f'+ kenaikan liabilitas MK ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**')
    w(f'- Investasi = hasil pelepasan {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**')
    w(f'- Pendanaan sebelum rekening koran = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])} (minimum 600.000.000) → tarik (lunasi) {f(x["rv"])}')
    w(f'- Pendanaan = **{f(x["fin"])}**; arus kas bersih = **{f(x["op"] + x["inv"] + x["fin"])}**; kas akhir = **{f(x["kas"])}** (cek metode langsung: {f(x["kas_langsung"])})')
    w(f'- Aset tetap: harga {f(x["fa_h"])} − akumulasi {f(x["fa_ak"])} + AdP {f(x["adp"])}; aset hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}; '
      f'pinjaman KI {f(x["ki"])}, RK {f(x["rk"])}')
    w(f'- Jumlah aset **{f(x["aset"])}** = liabilitas **{f(x["liab"])}** + ekuitas (modal {f0(O["modal"])} + saldo laba {f(x["sl"])}) **{f(x["ek"])}**')
w()
w('## 4. Catatan sewa dan aset')
w()
w(f'- Sewa gudang: nilai kini = 12.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(PV)}; penyusutan hak guna {f(PV/SW_MASA)}/bulan mulai Februari (pool penyusutan pabrik). '
  f'Februari: liabilitas {f(PV)} − 12.000.000 = {f(LS["2027-02"]["liab"])}; Maret: bunga {f(LS["2027-03"]["bunga"])}, liabilitas {f(LS["2027-03"]["liab"])}.')
a_l = [a for a in A if AS[a]['lepas']][0]; dl = FA[AS[a_l]['lepas']][a_l]
w(f'- Pelepasan {a_l} ({AS[a_l]["lepas"]}): harga {f(dl["lepas_h"])} − akumulasi akhir Februari {f(dl["lepas_ak"])} = nilai buku {f(dl["lepas_h"] - dl["lepas_ak"])}; '
  f'laba = {f(dl["hasil"])} − nilai buku = {f(dl["laba"])}; tidak disusutkan di bulan pelepasan.')
a_n = [a for a in A if AS[a]['siap']][0]
w(f'- {a_n}: capex Februari ke AdP, pindah ke harga perolehan Maret; penyusutan Maret = (350.000.000 − 40.000.000) ÷ 96 = {f(FA["2027-03"][a_n]["peny"])}.')
w(f'- Prepaid: amortisasi = saldo awal 12.000.000 ÷ 12 + 36.000.000 ÷ 12 = {f(PP[T[0]]["amort"])} per bulan.')
w()
w('## 5. Pemeriksaan')
w()
ck = periksa()
w(f'{len(ck)} identitas diperiksa dengan pecahan penuh dan semuanya nol: neraca pembuka dan tiap bulan seimbang, tb_awal berjumlah nol, kas tidak langsung = kas metode langsung, '
  'kas akhir = kas awal + arus bersih, pool dasar habis = alokasi + beban menganggur, bagian gerak habis ke produk, upah langsung habis terbagi, '
  'mutasi bahan dan barang jadi menutup (saldo = unit × harga rata-rata), unit keluar uji dan rilis = produksi, mutasi PPN, PPh, saldo laba, sewa, prepaid menutup.')
# revisi 11: akun TB BIAYA_DISERAP (nilai dan kontrol ditulis tulis.py ke tb11.json)
import json
TB11 = json.load(open('/home/claude/skenario_prd25/kunci/tb11.json'))
w()
w('## Akun TB pengurang beban (revisi 11)')
w()
w('BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris.')
w()
w('| Komponen | ' + ' | '.join(T) + ' |')
w('|---|' + '---|' * len(T))
for nm_, k_ in (('Upah langsung per produk (K-33)', 'upah'), ('Energi proses (K-28)', 'energi'), ('Overhead per produk (K-32, K-29a)', 'ovh'), ('Biaya diserap bulan ini', 'serap'), ('**Saldo AKUN:BIAYA_DISERAP**', 'saldo')):
    w(f'| {nm_} | ' + ' | '.join(f(F(TB11[t][k_])) for t in T) + ' |')
w()
w('Kontrol TB (kumulatif; semua selisih tepat nol pada pecahan penuh):')
w()
for t in T:
    q = TB11[t]
    w(f'- {t}: jumlah akun neraca {f(F(q["neraca"]))}; jumlah akun laba rugi {f(F(q["lr"]))} = − laba bersih {f(F(q["lb"]))} + IDLE {f(F(q["idle"]))}; '
      f'biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = {f(F(q["sifat"]))}; '
      f'HPP + AFKIR {f(F(q["hpp"]))} = bahan dipakai {f(F(q["bahan"]))} + diserap {f(F(-q["saldo"]))} − kenaikan BDP dan barang jadi {f(F(q["dpers"]))}.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
