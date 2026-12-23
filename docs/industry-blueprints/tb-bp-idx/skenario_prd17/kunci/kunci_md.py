# Membangkitkan KUNCI.md PRD-17 dari hitung.py (penyusun kunci).
exec(open('/home/claude/skenario_prd17/kunci/hitung.py').read())
f = fmt
def pc(x): return f"{float(F(x))*100:.6g}%"
def g6(x): return f"{float(F(x)):.10g}"
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-17: skenario rekaan pabrik kemasan plastik')
w()
w('Disusun tanpa melihat rumus: bahan hanya `KONTRAK.md`, `PRD-17/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, '
  '`POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (apa adanya, tidak diubah), ditambah pola hitung lapis umum PRD-03. '
  'Hitungan pendamping: `/home/claude/skenario_prd17/kunci/hitung.py` (presisi pecahan penuh; pembulatan hanya di `kunci.csv` ke rupiah dan di `kunci_rinci.csv` ke 6 desimal).')
w()
w('Angka di dokumen ini ditampilkan 2 desimal (pemisah ribuan titik, desimal koma) kecuali disebut lain.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik kemasan plastik rekaan dengan tiga produk: **ember dan tutup** (cetak injeksi, 350 g/pcs), **botol dan jeriken** (cetak tiup, 120 g/pcs), '
  'dan **kantong film cetak** (ekstrusi film, cetak dan laminasi, potong; 11,5 g/pcs). Enam stasiun berurutan: pencampuran → molding → ekstrusi film → '
  'cetak dan laminasi → potong dan kantong → uji dan kemas. Ember dan botol lewat pencampuran, molding, uji dan kemas; kantong lewat semua kecuali molding. '
  'Tiga kanal: distributor dan grosir, pabrik pengguna kemasan, ritel modern. Harga jual tidak diisi langsung: premi konversi ditambah harga resin '
  'bulan itu × resep resin × porsi diteruskan, sehingga harga ikut naik di Februari (harga pesanan resin 19.300) dan turun sedikit di Maret (19.000).')
w()
w('Horizon Januari–Maret 2027, semua bulan BP, tanpa skenario dan tanpa valas. Molding adalah titik sempit: di Januari utilisasinya di bawah kapasitas '
  'normal (ada beban kapasitas menganggur), di Februari dan Maret di atas 100% sehingga satu shift cadangan dibuka (biaya shift melompat). '
  'Mesin ekstrusi baru dibangun Januari–Februari dan siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi '
  'dijual Maret dengan laba. THR dibayar Maret dan dividen Rp300 jt dibagi Maret, sehingga kas turun di bawah kas minimum dan rekening koran ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {V("L1.1.HARI_LIBUR", t)} | {HK[t]} | {float(IINF[t]):.9f} | {float(IUPAH[t])} |')
w()
w('Inflasi 0,4% per bulan; kenaikan upah 6% diisi Januari (berlaku penuh sejak Januari).')
w()
w('### Penjualan')
w('| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |')
w('|---|---|---|---|---|---|')
for p in P:
    for c in C:
        w(f'| {p} | {c} | {" / ".join(f(VOL[t][(p,c)],0) for t in T)} | {pc(V("L3.PRD17.DISKON_KANAL", c=c))} | '
          f'{pc(V("L2.E2.KLAIM_PCT", p=p, c=c))} | {pc(V("L3.PRD17.RETUR_KANAL", p=p, c=c))} |')
w()
w('| Produk | Premi konversi | Porsi diteruskan | Gram/pcs | Porsi resin | Porsi masterbatch | Afal dijual | Harga afal | Hari stok FG | Hari BDP | Regrind | Luas m² |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f(V("L3.PRD17.HARGA_KONVERSI", p=p),0)} | {g6(V("L3.PRD17.PASS_THROUGH", p=p))} | {g6(V("L3.PRD17.GRAM_PCS", p=p))} | '
      f'{pc(V("L3.PRD17.PORSI_CAMPURAN", p=p, m="resin"))} | {pc(V("L3.PRD17.PORSI_CAMPURAN", p=p, m="masterbatch"))} | '
      f'{pc(V("L3.PRD17.AFAL_JUAL_PCT", p=p))} | {f(V("L3.PRD17.NRV_AFAL", p=p),0)} | {V("L3.PRD17.HARI_FG", p=p)} | {V("L3.PRD17.HARI_BDP", p=p)} | '
      f'{pc(V("L3.PRD17.REGRIND_PCT", p=p))} | {V("L2.E2.LUAS_PRODUK", p=p)} |')
w()
w('Kantong juga memakai tinta 0,0004 kg, perekat 0,00015 kg, dan film laminasi 0,12 m² per pcs (basis PROSES: unit keluar cetak dan laminasi).')
w()
w('### Stasiun')
w('| Stasiun | Golongan | Basis upah | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Tarif borongan |')
w('|---|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {GRUP[s]} | {BASIS_UPAH[s]} | {V("L3.PRD17.LINI_L3", s=s)} | {V("L3.PRD17.SHIFT_L3", s=s)} | {g6(V("L3.PRD17.JAM_SHIFT_L3", s=s))} | '
      f'{pc(V("L3.PRD17.HENTI_LAIN_PCT", s=s))} | {V("L3.PRD17.SETUP_JAM", s=s)} × {V("L3.PRD17.SETUP_KALI", s=s)} | {V("L3.PRD17.TARIF_BORONG_L3", s=s)} |')
w()
w('| Produk | Stasiun | Lewat | Reject | Jam mesin/unit masuk | Jam orang/unit masuk |')
w('|---|---|---|---|---|---|')
for p in P:
    for s in S:
        w(f'| {p} | {s} | {"ya" if lewat(p,s) else "tidak"} | {pc(REJ[(p,s)])} | {g6(CAP[T[0]]["JMU"][(p,s)])} | {g6(CAP[T[0]]["JOU"][(p,s)])} |')
w()
w('Jam mesin molding = waktu siklus ÷ cavity aktif: ember 0,0125 ÷ 2 = 0,00625; botol 0,0055 ÷ 4 = 0,001375; kantong cavity kosong → 0. '
  'Shift cadangan molding 1, biaya Rp42 jt per shift per bulan (harga Des 2026, × indeks upah). Utilisasi normal 85%.')
w()
w('### Bahan')
w('| Bahan | Kelompok | Basis | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {KELB[m]} | {BASISP[m]} | {" / ".join(f(V("L3.PRD17.HARGA_PO", t, m=m),0) for t in T)} | {pc(V("L3.PRD17.POTONGAN_LOT", m=m))} | '
      f'{f(V("L3.PRD17.ONGKOS_ANGKUT", m=m),0)} | {pc(V("L3.PRD17.SUSUT_TERIMA", m=m))} | {V("L3.PRD17.HARI_STOK", m=m)} | '
      f'{pc(V("L3.PRD17.SELISIH_PAKAI_STD", m=m))} | {f(SA("L2.E2.STOK_UNIT", m=m),0)} | {f(SA("L2.E2.SALDO_BAHAN", m=m),0)} |')
w()
w('Energi: listrik Rp1.450/kWh, gas Rp6.500/satuan (harga Des 2026, × indeks inflasi); pemakaian per unit keluar per stasiun menurut `isian.csv`.')
w()
w('### Overhead, SDM, lapis umum')
w('- Pool dasar per bulan (× indeks inflasi): listrik 35 jt, air 12 jt, pemeliharaan mesin 30 jt, pemeliharaan bangunan 8 jt, rumah tangga 6 jt, mutu 10 jt, asuransi 5 jt. '
  'Tarif per jam mesin: listrik 25.000, air 3.000, pemeliharaan mesin 15.000. Porsi variabel: listrik 50%, air 40%, pemeliharaan mesin 30%.')
w('- SDM: LANGSUNG 30 orang (4,3 jt + 0,4 jt, lembur 10%), TIDAK_LANGSUNG 10 (4,0 + 0,3, lembur 5%), STAF_PABRIK 6 (7,5 + 1,0), JUAL 8 (5,5 + 1,2), UMUM 7 (8,5 + 2,0). '
  'THR dan bonus faktor 1; THR dibayar bulan 3, bonus bulan 12. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Gaji belum dibayar 5 hari, BPJS 10 hari. Imbalan kerja 6 jt/bulan; pesangon 9 jt di Februari.')
w('- Beban umum dasar: sewa kantor 9 jt, jasa profesional 15 jt, ATK 2 jt (× indeks inflasi). Kirim per pcs: distributor 30, pabrik 45, ritel 40. '
  'Komisi distributor 1%. Promosi 20 jt × indeks inflasi. Listing ritel 8 jt/bulan. DSO: 30/45/60; cadangan 1%/1%/2%. DPO bahan 30, lain 20, akrual 5 hari.')
w('- Aset: mesin injeksi dan tiup (2,4 M, 120 bln, sejak 2021-01), cetakan dan silinder cetak (900 jt, 60 bln, sejak 2024-01), mesin ekstrusi baru '
  '(capex 400 jt Jan + 200 jt Feb, siap Feb, umur 96, sisa 40 jt), kendaraan distribusi (360 jt, 96 bln, sisa 72 jt, sejak 2023-01; dijual Maret 230 jt), '
  'peralatan kantor (48 jt, 36 bln, sejak 2025-07).')
w('- Sewa gudang barang jadi (PABRIK): mulai Feb, 24 bulan, 15 jt di muka tiap bulan, diskonto 12%/tahun. Prepaid: saldo awal 12 jt, bayar 24 jt Januari, masa 12 bulan.')
w('- Kredit investasi: saldo 1,5 M, cair 300 jt Jan, angsuran 25 jt/bulan, bunga 11%. Rekening koran: plafon 1 M, bunga 14%, saldo 0. Kas minimum 400 jt.')
w('- PPN 11%, porsi kena PPN semua kanal 1, porsi PPN masukan 90%. PPh 22%, koreksi +3 jt/bulan, PPh 25 12 jt/bulan. Pendapatan bunga 0,4 jt/bulan. '
  'Lain-lain Februari +1,5 jt. Dividen Maret 300 jt.')
w()
w('### Saldo pembuka 31 Des 2026 (`tb_awal.csv`)')
w('| Akun | Nilai |')
w('|---|---|')
for a, v in TBA.items(): w(f'| {a} | {f(v,0)} |')
w(f'| Jumlah | {f(sum(TBA.values()),0)} |')
w()
w(f'Neraca pembuka: aset {f(O["aset"])} = liabilitas {f(O["liab"])} + ekuitas {f(O["ek"])}. Aset modal kerja pembuka {f(O["mka"])}; liabilitas modal kerja pembuka {f(O["mkl"])}.')
w()

# ------------------------------------------------------------------ per bulan
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; n = 3 + i
    w(f'## {n}. {NB[t]} 2027 ({t})')
    w()
    w(f'### {n}.1 Harga jual terikat resin (K-10a, K-26)')
    w(f'Harga landed resin = ({f(V("L3.PRD17.HARGA_PO", t, m="resin"),0)} × (1 − 0,005) + 250) ÷ (1 − 0,003) = **{f(LANDED[t]["resin"],6)}**. Harga landed bahan lain: ' +
      '; '.join(f'{m} {f(LANDED[t][m],6)}' for m in M if m != 'resin') + '.')
    for p in P:
        w(f'- {p}: resep resin = {g6(V("L3.PRD17.GRAM_PCS", p=p))} × {g6(V("L3.PRD17.PORSI_CAMPURAN", p=p, m="resin"))} ÷ 1.000 = {g6(RESEP[t][(p,"resin")])} kg; '
          f'harga = {f(V("L3.PRD17.HARGA_KONVERSI", p=p),0)} + {g6(V("L3.PRD17.PASS_THROUGH", p=p))} × {f(HBAHAN[t]["resin"],6)} × {g6(RESEP[t][(p,"resin")])} = **{f(HJ[t][p],6)}**/pcs.')
    w()
    w(f'### {n}.2 Pendapatan (K-10..K-16)')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for p in P:
        for c in C:
            r = REV[t][(p, c)]
            w(f'| {p} | {c} | {f(r["v"],0)} × {f(r["h"],4)} = {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w('Retur = persen retur × (kotor − potongan). Afal: ' + '; '.join(
        f'{p} = reject {f(PR[t][p]["reject"],4)} × {pc(V("L3.PRD17.AFAL_JUAL_PCT", p=p))} × {f(V("L3.PRD17.NRV_AFAL", p=p),0)} = {f(x["kw"][p])}' for p in P) + '.')
    w(f'Pendapatan bersih = neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))} = **{f(x["pend"])}**.')
    w()
    w(f'### {n}.3 Rencana produksi dan alur unit (K-23, K-21a)')
    for p in P:
        r = PR[t][p]
        w(f'- **{p}**: jual {f(r["jual"],0)}; target stok = {f(r["nxt"],0)} × {V("L3.PRD17.HARI_FG", p=p)} ÷ {D} = {f(r["target"],4)}; '
          f'produksi = {f(r["jual"],0)} + {f(r["target"],4)} − stok awal {f(r["awal"],4)} = **{f(r["prod"],4)}**; stok akhir {f(r["akhir"],4)}. '
          'Unit masuk/keluar: ' + '; '.join(f'{s} {f(r["uin"][s],4)}/{f(r["uout"][s],4)}' for s in S if lewat(p, s)) +
          f'. Input produksi {f(r["inp"],4)}; reject total {f(r["reject"],4)}.')
    w()
    w(f'### {n}.4 Kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a, K-31)')
    w('| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam 1 shift | Kurang | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {f(cap["kotor"][s])} | {pc(cap["henti"][s])} | {f(cap["avail"][s],4)} | {f(cap["jm_s"][s],4)} | {pc(cap["util"][s])} | '
          f'{f(cap["satu"][s],4)} | {f(cap["kurang"][s],4)} | {cap["shift"][s]} | {f(cap["bshift"][s])} |')
    w(f'Jam kotor = {HK[t]} hari × shift × jam/shift × lini; henti = henti lain + setup jam × kali ÷ jam kotor; tersedia = kotor × (1 − henti). '
      f'Utilisasi penentu = {pc(cap["umax"])}; faktor serap = min(1; {pc(cap["umax"])} ÷ 85%) = **{float(cap["fs"]):.10f}**. '
      f'Shift dibuka = min(1; ⌈kurang ÷ jam 1 shift⌉); biaya = shift × 42.000.000 × {float(IUPAH[t])}.')
    w('Jam mesin per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p],4)}' for p in P) + f' (jumlah {f(cap["jm_tot"],4)}). Jam orang per produk: ' +
      '; '.join(f'{p} {f(cap["jo_p"][p],4)}' for p in P) + f' (jumlah {f(cap["jo_tot"],4)}).')
    w()
    w(f'### {n}.5 Bahan (K-24..K-27)')
    for p in P:
        r = PR[t][p]
        parts = []
        for m in M:
            q = USE[t][(p, m)]
            if not q: continue
            if BASISP[m] == 'PROSES':
                parts.append(f'{m} = keluar cetak {f(r["uout"]["cetak dan laminasi"],4)} × {g6(RESEP[t][(p,m)])} × {g6(1+V("L3.PRD17.SELISIH_PAKAI_STD", m=m))} = {f(q,4)}')
            else:
                parts.append(f'{m} = input {f(r["inp"],4)} × {g6(RESEP[t][(p,m)])} × (1 − {g6(V("L3.PRD17.REGRIND_PCT", p=p))}) × {g6(1+V("L3.PRD17.SELISIH_PAKAI_STD", m=m))} = {f(q,4)}')
        w(f'- {p}: ' + '; '.join(parts) + '.')
    w('| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["sq"],4)} | {f(b["sv"])} | {f(b["use"],4)} | {f(b["use_n"],4)} | {f(b["target"],4)} | {f(b["beli"],4)} | {f(b["h"],4)} | '
          f'{f(b["beli_rp"])} | {f(b["avg"],4)} | {f(b["use_rp"])} | {f(b["eq"],4)} | {f(b["ev"])} |')
    w(f'Target = pakai bulan berikut × hari stok ÷ {D}; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). '
      f'Pembelian bahan total **{f(x["beli_b"])}**; persediaan bahan akhir **{f(x["pers_b"])}**.')
    w()
    w(f'### {n}.6 Energi proses (K-28)')
    for p in P:
        e = CO[t][p]['en']
        w(f'- {p}: ' + ' + '.join(f'{s}/{j} {f(PR[t][p]["uout"][s],4)} × {g6(V("L3.PRD17.ENERGI_STD", p=p, s=s, j=j))} × {f(V("L3.PRD17.HARGA_ENERGI_L3", j=j),0)} × {float(I):.9f} = {f(v)}'
                               for (s, j), v in e['rinci'].items()) + f' → **{f(e["tot"])}**.')
    w()
    w(f'### {n}.7 SDM (K-50..K-58)')
    w('| Kelompok | Dasar upah | Gaji+lembur | Upah harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        d = SD[t][k]
        w(f'| {k} | {f(d["dasar"])} | {f(d["gaji"])} | {f(d["harian"])} | {f(d["thr"])} | {f(d["bon"])} | {f(d["bpjs"])} | {f(d["tot"])} | {f(d["ug"])} | {f(d["ub"])} | {f(d["thr_bayar"])} | {f(d["thr_ak"])} | {f(d["bon_ak"])} |')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian dan borongan LANGSUNG = borongan engine {f(Lg["upah_eng"])} (unit keluar potong × 20 + unit keluar uji dan kemas × 14, × {float(IUPAH[t])}) '
      f'+ biaya shift {f(Lg["shift"])} = {f(Lg["harian"])}. Utang gaji = (gaji + upah harian) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.')
    w()
    w(f'### {n}.8 Overhead dan kapasitas menganggur (K-29..K-32)')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |')
    w('|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {f(c_["pool"][g])} | {f(c_["var"][g])} | {f(c_["tet"][g])} | {f(c_["serap"][g])} | {f(c_["tet"][g]-c_["serap"][g])} |')
    w(f'Pool 1 = biaya SDM TIDAK_LANGSUNG; pool 2 = STAF_PABRIK; pool 3 = penyusutan aset PABRIK {f(c_["peny_pabrik_fa"])} + aset hak guna {f(LSX[t]["peny_pabrik"])}. '
      f'Beban kapasitas menganggur = **{f(c_["idle"])}**.')
    w('Bagian mengikuti kegiatan = tarif × jam mesin total ' + f(cap['jm_tot'], 4) + f' × {float(I):.9f}: ' +
      '; '.join(f'{g} {f(v)}' for g, v in c_['gerak'].items()) + f'; dibagi menurut porsi jam mesin: ' + '; '.join(f'{p} {f(CO[t][p]["gerak"])}' for p in P) + '.')
    w()
    w(f'### {n}.9 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-35)')
    w(f'Biaya SDM LANGSUNG {f(c_["biaya_L"])}; sisa (butir 3) = {f(c_["biaya_L"])} − borongan {f(Lg["upah_eng"])} − shift {f(Lg["shift"])} = {f(c_["sisa"])}, dibagi menurut jam orang.')
    w('| Produk | Borongan | Shift | Sisa | Upah langsung | Bahan | Energi | Overhead | Biaya produksi | WIP awal | WIP akhir | Selesai | FG awal | Biaya/unit | HPP | FG akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        co = CO[t][p]; u = co['upah']
        w(f'| {p} | {f(u["var"])} | {f(u["shift"])} | {f(u["sisa"])} | {f(u["tot"])} | {f(co["bahan"])} | {f(co["en"]["tot"])} | {f(co["ovh"])} | '
          f'{f(co["biaya"])} | {f(co["wip0"])} | {f(co["wip1"])} | {f(co["sel"])} | {f(co["fg0"])} | {f(co["cpp"],4)} | {f(co["hpp"])} | {f(co["fg1"])} |')
    w(f'WIP akhir = biaya produksi × hari BDP ÷ {D}; biaya/unit = (FG awal + selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.')
    w(f'Beban pokok penjualan = Σ HPP {f(x["hpp_p"])} + menganggur {f(x["idle"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {n}.10 Beban penjualan, umum, lain-lain, keuangan, pajak')
    w(f'- Pengiriman = ' + ' + '.join(f'{f(x["vol_c"][c],0)} × {V("L1.8.KIRIM_UNIT", c=c)}' for c in C) + f' = {f(x["kirim"])}; komisi = neto distributor {f(x["neto_c"][C[0]])} × 1% = {f(x["komisi"])}; '
      f'promosi = 20.000.000 × {float(I):.9f} = {f(x["promosi"])}; listing {f(x["listing"])}; SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; '
      f'beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}. **Beban penjualan = {f(x["bj"])}**.')
    w(f'- Beban umum tunai {f(x["ga_tot"])} (14 pos × indeks) + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} '
      f'+ amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} = {f(x["lain"])}. Laba usaha = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**.')
    w(f'- Penyusutan total = aset tetap {f(x["peny_fa"])} + hak guna {f(LSX[t]["peny"])} = {f(x["peny_tot"])}; EBITDA = {f(x["ebitda"])}.')
    w(f'- Beban keuangan = bunga ' + ' + '.join(f'{fa} {f(x["pinj0"][fa])} × {g6(V("L1.12.BUNGA_PCT", f=fa))} ÷ 12 = {f(x["bunga"][fa])}' for fa in FAS) +
      f' + bunga sewa {f(LSX[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = {f(x["keu"])}. Laba sebelum pajak = **{f(x["lsp"])}**.')
    w(f'- PPh: PKP kumulatif = {f(x["pkp"])}; PPh tahun berjalan = 22% × {f(x["pkp"])} = {f(x["pph_ytd"])}; beban bulan ini = {f(x["pph"])}. Laba bersih = **{f(x["lb"])}**. '
      f'Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = {f(x["pph_akhir"])}.')
    w(f'- PPN keluaran = (neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))}) × 11% = {f(x["ppn_k"])}. Dasar non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead pabrik tunai {f(x["ovh_tunai"])} '
      f'+ energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} = {f(x["dasar_lain"])}. '
      f'PPN masukan = (bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}. '
      f'Setoran = {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {n}.11 Modal kerja, aset tetap, sewa, neraca, arus kas')
    w('- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × 1,11 × {V("L1.14.DSO", c=c)} ÷ {D} = {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C) + '.')
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["ovh_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}; imbalan = {f(x["imb0"])} + {f(x["imbal"])} − {f(x["pesangon"])} = {f(x["imb"])}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])}; prepaid = {f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − {f(PP[t]["amort"])} = {f(x["prepaid"])}.')
    w(f'- Aset modal kerja = **{f(x["mka"])}** (awal {f(x["mka0"])}); liabilitas modal kerja = utang bahan + utang lain + akrual + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} '
      f'+ bonus {f(x["bon"])} + imbalan + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} = **{f(x["mkl"])}** (awal {f(x["mkl0"])}).')
    fa_txt = []
    for a in A:
        d = FA[t][a]
        fa_txt.append(f'{a}: capex {f(d["capex"])}, pindah {f(d["pindah"])}, penyusutan {f(d["peny"])}, harga {f(d["h"])}, akum {f(d["ak"])}, AdP {f(d["adp"])}'
                      + (f', dilepas: hasil {f(d["hasil"])} − (harga {f(d["lepas_h"])} − akum {f(d["lepas_ak"])}) = laba {f(d["laba"])}' if d['lepas_h'] else ''))
    w('- Aset tetap: ' + '; '.join(fa_txt) + '.')
    for l in LS_:
        d = SEWA[l][t]
        w(f'- Sewa {l}: nilai kini awal = 15.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(d["PV"])}; tambah {f(d["tambah"])}, bunga {f(d["bunga"])}, bayar {f(d["bayar"])}, '
          f'liabilitas akhir {f(d["liab"])}; penyusutan hak guna {f(d["peny"])}, aset hak guna akhir {f(d["rou"])}.')
    w(f'- Arus kas operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK {f(x["mka"]-x["mka0"])} '
      f'+ kenaikan liabilitas MK {f(x["mkl"]-x["mkl0"])} = **{f(x["op"])}**. Investasi = hasil {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**. '
      f'Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LSX[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kas_min"])} → revolver {f(x["rv"])}. '
      f'Pendanaan = **{f(x["fin"])}**; arus kas bersih {f(x["op"]+x["inv"]+x["fin"])}; kas akhir **{f(x["kas"])}** (cek metode langsung: {f(x["kas_langsung"])}).')
    w(f'- Neraca: aset = kas {f(x["kas"])} + MK {f(x["mka"])} + nilai buku {f(x["fa_h"]-x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**; '
      f'liabilitas = MK {f(x["mkl"])} + pinjaman {f(sum(x["pinj"].values()))} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; '
      f'ekuitas = modal {f(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["div"])} = {f(x["sl"])}) = **{f(x["ek"])}**; selisih {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

w('## 6. Pemeriksaan sendiri')
w()
w('| Butir | Selisih |')
w('|---|---|')
for nm, v in CHECK: w(f'| {nm} | {float(v):.6g} |')
w()
w('Tafsiran dan catatan ada di `CATATAN-PENYUSUN.md`.')
# ---------------------------------------------------------------- revisi 11: akun BIAYA_DISERAP dan kontrol TB (dari kontrol11.json buatan tulis.py)
import json
K11 = json.load(open('/home/claude/skenario_prd17/kunci/kontrol11.json'))
def r11(v): return f"{rnd(F(v)):,}".replace(',', '.')
w()
w('## 7. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)')
w()
w('Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O.3): pengurang beban, saldo kredit, kumulatif sejak Januari. '
  'Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.')
w()
w('| Butir | ' + ' | '.join(c['t'] for c in K11) + ' |'); w('|---|' + '---:|' * len(K11))
for nm, kk in [('Upah langsung per produk', 'upah'), ('Energi proses', 'energi'), ('Overhead per produk', 'ovh'), ('Diserap bulan itu', 'bulan')]:
    w(f'| {nm} | ' + ' | '.join(r11(c[kk]) for c in K11) + ' |')
w('| **AKUN:BIAYA_DISERAP (kumulatif)** | ' + ' | '.join(f'**{r11(-F(c["diserap"]))}**' for c in K11) + ' |')
w('| Jumlah akun neraca | ' + ' | '.join(r11(c['neraca']) for c in K11) + ' |')
w('| Jumlah akun laba rugi | ' + ' | '.join(r11(c['lr']) for c in K11) + ' |')
w('| Laba bersih kumulatif | ' + ' | '.join(r11(c['lb_kum']) for c in K11) + ' |')
w('| Saldo akun IDLE | ' + ' | '.join(r11(c['idle_kum']) for c in K11) + ' |')
w('| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | ' + ' | '.join(r11(c['selisih_lr']) for c in K11) + ' |')
w('| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | ' + ' | '.join(r11(c['silang']) for c in K11) + ' |')
w('| Selisih: HPP lawan bahan dipakai + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | ' + ' | '.join(r11(c['hpp']) for c in K11) + ' |')
w()
w('Semua selisih diuji nol dalam pecahan tepat. Semua akun yang masuk kontrol ada di `kunci.csv`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
