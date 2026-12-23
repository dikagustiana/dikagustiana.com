# Bangkitkan KUNCI.md PRD-24 dari hitung.py (penyusun kunci).
exec(open('/home/claude/skenario_prd24/kunci/hitung.py').read().split("if __name__")[0])
f = fmt
def u(x, d=4): return fmt(x, d)
def pc(x): return f"{float(F(x))*100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-24: pabrik rekaan alat kesehatan sekali pakai')
w()
w('Disusun dari `KEBIJAKAN.md` PRD-24, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan yang sudah ditetapkan (`masukan/*.csv`, tidak diubah). Pola hitung lapis umum mengikuti hitung tangan PRD-03 (sudah teruji), '
  'disesuaikan butir bertanda †. Tidak ada rumus registry, paket, folder tertutup, skrip mesin, atau keluaran mesin yang dibaca.')
w()
w('Angka ditampilkan 2 desimal (titik = ribuan, koma = desimal); hitungan dilakukan dengan pecahan penuh (K-01) dan hanya dibulatkan saat ditulis ke '
  '`kunci.csv` (rupiah) dan `kunci_rinci.csv` (6 desimal). Skrip: `/home/claude/skenario_prd24/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik rekaan alat kesehatan sekali pakai dengan empat produk (satuan box): **sarung tangan** (compounding → lini celup → inspeksi dan kemas), '
  '**masker medis** (perakitan masker → inspeksi dan kemas), **kasa dan perban** (potong dan lipat kasa → inspeksi dan kemas), dan **produk steril** '
  '(potong dan lipat kasa → sterilisasi EO dengan jasa luar per siklus → inspeksi dan kemas, lalu karantina 7 hari). Empat kanal: distributor alat '
  'kesehatan, rumah sakit dan klinik, ritel dan apotek, dan ekspor (tanpa PPN). Sebagian SKU produk steril tertahan izin edar (20% Januari, 10% Februari, '
  'pulih Maret), dan 2% SKU masker tertahan setiap bulan; penjualan itu hilang. Permintaan sarung tangan naik tajam di Maret sehingga stok target '
  'Februari menaikkan produksi Februari; lini celup kekurangan jam di Februari dan membuka satu shift cadangan. Januari utilisasi penentu di bawah normal '
  'sehingga sebagian overhead tetap menjadi beban kapasitas menganggur. Ruang aerasi steril baru dibangun Januari–Februari, siap pakai Februari; '
  'gudang karantina dan barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret. THR dibayar Maret dan dividen Rp500 juta '
  'dibagikan Maret, sehingga rekening koran ditarik untuk menjaga kas minimum Rp700 juta.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {DAYS[t]-HK[t]} | {HK[t]} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('Inflasi 0,3% per bulan; kenaikan upah 6,5% diisi Januari (berlaku penuh mulai Januari, K-07). Semua input skenario kosong.')
w()
w('### Permintaan, SKU tertahan, harga (K-10..K-15)')
w('| Produk | Kanal | Permintaan Jan / Feb / Mar | Tertahan Jan / Feb / Mar | Harga per box Jan / Feb / Mar | Potongan | Klaim | Retur |')
w('|---|---|---|---|---|---|---|---|')
for p in P:
    for c in C:
        dm = [v('L3.PRD24.PERMINTAAN', t, p=p, c=c) for t in T]
        if not any(dm): continue
        w(f'| {p} | {c} | {" / ".join(f(x,0) for x in dm)} | {" / ".join(pc(v("L3.PRD24.TAHAN_IZIN_PCT", t, p=p)) for t in T)} | '
          f'{" / ".join(f(REV[t][(p,c)]["h"],0) for t in T)} | {pc(v("L3.PRD24.DISKON_KANAL", "*", c=c))} | '
          f'{pc(v("L2.E2.KLAIM_PCT", "*", p=p, c=c))} | {pc(v("L3.PRD24.RETUR_KANAL", "*", p=p, c=c))} |')
w()
w('Afal: porsi reject terjual sarung tangan 60% @ Rp15.000, masker 30% @ Rp4.000, kasa 40% @ Rp6.000; produk steril tidak dijual (dimusnahkan).')
w()
w('### Stasiun (K-20..K-22a)')
w('| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah |')
w('|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {v("L3.PRD24.LINI_L3","*",s=s)} | {v("L3.PRD24.SHIFT_L3","*",s=s)} | {v("L3.PRD24.JAM_SHIFT_L3","*",s=s)} | '
      f'{pc(v("L3.PRD24.HENTI_LAIN_PCT","*",s=s))} | {v("L3.PRD24.SETUP_JAM","*",s=s)} × {v("L3.PRD24.SETUP_KALI","*",s=s)} | {BASIS[s]} |')
w()
w('Lini celup punya 1 shift cadangan, biaya Rp75 juta per shift per bulan (dasar Des 2026, × indeks upah). Utilisasi normal 85%. '
  'Tarif jam harian Rp24.000, tarif borongan inspeksi dan kemas Rp350 per box keluar (keduanya × indeks upah).')
w()
w('| Produk | Stasiun | Jam mesin / unit masuk | Jam orang / unit masuk | Reject |')
w('|---|---|---|---|---|')
for p in P:
    for s in S:
        if LEWAT[(p, s)]:
            w(f'| {p} | {s} | {float(JMU[(p,s)])} | {float(JOU[(p,s)])} | {pc(REJ[(p,s)])} |')
w()
w('| Produk | Hari stok jadi | Penghapusan | Hari proses + karantina | Luas | Stok jadi awal (box) | Saldo jadi awal |')
w('|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {v("L3.PRD24.HARI_FG","*",p=p)} | {pc(v("L3.PRD24.HAPUS_PCT","*",p=p))} | {v("L3.PRD24.HARI_PROSES","*",p=p)} + '
      f'{v("L3.PRD24.HARI_KARANTINA","*",p=p)} | {v("L2.E2.LUAS_PRODUK","*",p=p)} | {f(sa("L2.E2.STOK_JADI_UNIT",p=p),0)} | {f(sa("L2.E2.SALDO_JADI",p=p),0)} |')
w()
w('### Bahan (K-24..K-27)')
w('| Bahan | Kelompok | Basis pakai | Harga landed Jan / Feb / Mar | Hari stok | Selisih pakai | Stok awal | Saldo awal |')
w('|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {KEL[m]} | {basis_pakai(m)} | {" / ".join(u(BH[t][m]["h"]) for t in T)} | {v("L3.PRD24.HARI_STOK","*",m=m)} | '
      f'{pc(v("L3.PRD24.SELISIH_PAKAI_STD","*",m=m))} | {f(sa("L2.E2.STOK_UNIT",m=m),0)} | {f(sa("L2.E2.SALDO_BAHAN",m=m),0)} |')
w()
w('Harga landed = (harga pesanan × (1 − potongan lot) + angkut) ÷ (1 − susut terima). Contoh lateks Januari: (34.000 × 0,99 + 400) ÷ 0,997 = '
  f'{u(BH[T[0]]["lateks atau nitril"]["h"])}. Jasa sterilisasi EO: 15.000.000 + 500.000 = 15.500.000 per siklus.')
w()
w('Resep per box: ' + '; '.join(f'{p}: ' + ', '.join(f'{m} {u(RES[T[0]][(p,m)],6)}' for m in M if RES[T[0]][(p, m)]) for p in P) + '.')
w()
w('### Lapis umum')
w('SDM: jumlah orang LANGSUNG 72, TIDAK_LANGSUNG 20, STAF_PABRIK 10, JUAL 10, UMUM 10; lembur LANGSUNG 8%, TIDAK_LANGSUNG 5%; THR dibayar bulan 3, bonus bulan 12; '
  'BPJS Kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 juta). Hari gaji belum dibayar 5, BPJS 10. '
  'Imbalan kerja 9 juta per bulan, pesangon Februari 10 juta. Beban umum dasar: sewa kantor 12 juta, jasa profesional 30 juta, ATK 3 juta. '
  'Ongkos kirim per box: distributor 400, rumah sakit 900, ritel 1.500, ekspor 1.200. Komisi rumah sakit 1%. Promosi dasar 60 juta. Listing ritel 8 juta per bulan. '
  'Piutang (DSO): 45/60/30/45 hari; cadangan 1%/2%/1%/0,5%. Utang bahan 30 hari, utang lain 20 hari, akrual 5 hari. PPN 11%, porsi masukan 90%; '
  'PPh 22%, koreksi fiskal 4 juta per bulan, PPh 25 30 juta per bulan. Pendapatan bunga 0,6 juta per bulan; lain-lain Februari 2 juta.')
w()
w('Aset tetap: lini celup dan compounding 5.000 juta, umur 120 bulan sejak 2022-01; mesin masker dan kasa 1.800 juta, 60 bulan sejak 2024-01; '
  'ruang aerasi steril baru belanja 400 juta (Jan) + 200 juta (Feb), siap Februari, umur 96, sisa 60 juta; kendaraan distribusi 400 juta, 96 bulan sejak 2023-01, '
  'sisa 80 juta, dijual Maret 250 juta; peralatan kantor 60 juta, 36 bulan sejak 2025-07. Sewa gudang mulai Februari, 24 bulan, 15 juta di muka per bulan, '
  'diskonto 12% per tahun. Biaya dibayar di muka: saldo awal 15 juta (÷ 12 bulan) dan bayar Januari 36 juta (12 bulan). '
  'Kredit investasi saldo awal 2.500 juta, cair Januari 400 juta, angsuran 45 juta per bulan, bunga 11%; rekening koran plafon 2.500 juta, bunga 14%, kas minimum 700 juta. Dividen Maret 500 juta.')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; co = CO[t]; c_ = co['_']; D = DAYS[t]
    w()
    w(f'### 3.{i+1} {NB[t]} 2027 ({t})')
    w()
    w('**Volume jual dan pendapatan (K-10..K-16).**')
    w('| Produk | Kanal | Volume | × Harga = Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|---|')
    for (p, c), r in x['rev'].items():
        if r['vol']: w(f'| {p} | {c} | {u(r["vol"],2)} | {f(r["h"],0)} → {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w()
    w('Afal: ' + '; '.join(f'{p}: reject {u(PR[t][p]["reject"])} × {pc(v("L3.PRD24.AFAL_JUAL_PCT", t, p=p))} × {f(v("L3.PRD24.NRV_AFAL", t, p=p),0)} = {f(x["afal"][p])}' for p in P) + '.')
    w(f'Pendapatan bersih = Σ neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["afal"].values()))} = **{f(x["pend"])}**.')
    w()
    w('**Rencana barang jadi dan alur unit (K-21a, K-23).**')
    w('| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Input produksi | Stok akhir |')
    w('|---|---|---|---|---|---|---|---|')
    for p in P:
        r = PR[t][p]
        w(f'| {p} | {u(r["awal"])} | {u(r["jual"],2)} | {u(r["nextjual"],2)} × {v("L3.PRD24.HARI_FG",t,p=p)} ÷ {D} = {u(r["target"])} | {u(r["hapus"])} | {u(r["prod"])} | {u(r["inp"])} | {u(r["akhir"])} |')
    w()
    w('Unit masuk stasiun = produksi ÷ faktor hilir (hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir):')
    w('| Produk | ' + ' | '.join(S) + ' |')
    w('|---|' + '---|' * len(S))
    for p in P: w(f'| {p} | ' + ' | '.join(u(PR[t][p]['uin'][s]) for s in S) + ' |')
    w()
    w('**Kapasitas, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31).**')
    w('| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {u(cap["kotor"][s],2)} | {pc(cap["henti"][s])} | {u(cap["avail"][s])} | {u(cap["jm_s"][s])} | {u(cap["util"][s],6)} | {cap["shift"][s]} | {f(cap["bshift"][s])} |')
    w()
    w(f'Utilisasi penentu = {u(cap["umax"],6)}; faktor serap = min(1; {u(cap["umax"],6)} ÷ 0,85) = {u(cap["fs"],6)}.')
    if cap['shift']['lini celup']:
        sc = 'lini celup'
        w(f'Lini celup: kekurangan jam = {u(cap["jm_s"][sc])} − {u(cap["avail"][sc])} = {u(cap["jm_s"][sc]-cap["avail"][sc])}; '
          f'jam satu shift = {HK[t]} × 8 × 2 × (1 − {pc(cap["henti"][sc])}) = {u(cap["satu"][sc])}; shift = min(1; ⌈{u((cap["jm_s"][sc]-cap["avail"][sc])/cap["satu"][sc],6)}⌉) = 1; '
          f'biaya = 1 × 75.000.000 × {float(IUPAH[t])} = {f(cap["bshift"][sc])}.')
    w()
    w('**Bahan (K-25..K-27).**')
    w('| Bahan | Pakai | Pakai bln berikut × hari stok ÷ hari kal. = target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {u(b["use"])} | {u(b["use_n"])} × {v("L3.PRD24.HARI_STOK",t,m=m)} ÷ {D} = {u(b["target"])} | {u(b["sq"])} | {u(b["beli"])} | {u(b["h"])} | {f(b["beli_rp"])} | {u(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    w('**SDM (K-51..K-58).**')
    w('| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian/borongan (+shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | {f(s_["ug"])} | {f(s_["ub"])} |')
    w()
    w(f'Upah variabel engine (K-33 bagian 1, tanpa shift) = jam harian {f(UV[t]["harian"])} + borongan {f(UV[t]["borong"])} = {f(UV[t]["tot"])}; '
      f'ditambah biaya shift {f(UV[t]["shift_tot"])} = {f(UV[t]["ke_l1"])} dikirim ke lapis umum (K-38, K-52).')
    w()
    w('**Pool overhead (K-29..K-32).** Penyusutan pabrik = aset PABRIK ' + f(c_['peny_pabrik_fa']) + ' + aset hak guna ' + f(c_['peny_pabrik_rou']) + '.')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |')
    w('|---|---|---|---|---|---|')
    for g_ in G:
        w(f'| {g_} | {f(c_["pool"][g_])} | {f(c_["var"][g_])} | {f(c_["tet"][g_])} | {f(c_["serap"][g_])} | {f(c_["gerak"].get(g_, 0))} |')
    w()
    w(f'Jumlah jam mesin semua produk = {u(c_["jm_tot"])}; bagian mengikuti kegiatan = tarif × jam mesin × indeks inflasi. Beban kapasitas menganggur = Σ (tetap − terserap) = **{f(c_["idle"])}**.')
    w()
    w('**Biaya produk (K-28, K-33..K-35).**')
    w('| Produk | Bahan | Upah b1 | Shift b2 | Sisa b3 | Energi | Alokasi pool | Ovh gerak | Biaya produksi | WIP akhir | Biaya per box | HPP | Afkir | Saldo jadi |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        q = co[p]
        w(f'| {p} | {f(q["bahan"])} | {f(q["upah"]["b1"])} | {f(q["upah"]["b2"])} | {f(q["upah"]["b3"])} | {f(q["en"]["tot"])} | {f(q["ovh_alok"])} | {f(q["ovg"])} | '
          f'{f(q["biaya"])} | {f(q["biaya"])} × {q["hwip"]} ÷ {D} = {f(q["wip1"])} | ({f(q["fg0"])} + {f(q["sel"])}) ÷ ({u(PR[t][p]["awal"])} + {u(PR[t][p]["prod"])}) = {u(q["cpp"])} | '
          f'{f(q["hpp"])} | {f(q["afk"])} | {f(q["fg1"])} |')
    w()
    w(f'Sisa upah LANGSUNG (bagian 3) = biaya SDM LANGSUNG {f(c_["Ltot"])} − {f(UV[t]["ke_l1"])} = {f(c_["sisa"])}, dibagi menurut jam orang (jumlah {u(c_["jo_tot"])}).')
    w()
    w(f'**Beban pokok penjualan (K-37)** = HPP produk {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} + afkir {f(x["afk"])} = **{f(x["hpp"])}**.')
    w()
    w(f'**Beban penjualan (K-44)** = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi 60.000.000 × {float(IINF[t]):.9f} = {f(x["promosi"])} + listing {f(x["listing"])} '
      f'+ SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + beban kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**.')
    w()
    w(f'**Beban umum (K-45)** = beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan kerja {f(x["imbal"])} '
      f'+ amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w()
    w(f'**Lain-lain** = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {f(x["lain_in"])} = {f(x["lain"])}. '
      f'**Laba usaha** = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**. '
      f'Penyusutan total = aset tetap {f(x["peny_fa"])} + hak guna {f(LS[t]["peny"])} = {f(x["peny_tot"])}; EBITDA = {f(x["ebitda"])}.')
    w()
    w(f'**Beban keuangan** = bunga KI {f(x["ki0"])} × 11% ÷ 12 = {f(x["bunga_ki"])} + bunga RK {f(x["rk0"])} × 14% ÷ 12 = {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} '
      f'− pendapatan bunga {f(x["pdpt_bunga"])} = {f(x["keu"])}. **Laba sebelum pajak** = {f(x["lsp"])}.')
    w()
    w(f'**PPh (K-83, K-84)**: PKP kumulatif = {f(x["pkp"])}; PPh tahun berjalan = 22% × {f(x["pkp"])} = {f(x["pph_ytd"])}; beban bulan ini = {f(x["pph"])}. '
      f'Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = {f(x["pph_akhir"])}. **Laba bersih** = {f(x["lb"])}.')
    w()
    w(f'**PPN (K-80..K-82)**: keluaran = 11% × (Σ neto kanal × porsi kena + afal) = {f(x["ppn_k"])}. Dasar non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead pool 4–10 '
      f'{f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} = {f(x["dasar_lain"])}. '
      f'Masukan = (beli bahan {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 0,9 = {f(x["ppn_m"])}. '
      f'Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setoran {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w('**Modal kerja (K-90..K-96).**')
    w('| Kanal | Neto | Piutang = neto × (1 + porsi × 11%) × DSO ÷ hari | Cadangan |')
    w('|---|---|---|---|')
    for c in C: w(f'| {c} | {f(x["neto_c"][c])} | {f(x["piut"][c])} | {f(x["ckpn"][c])} |')
    w()
    w(f'Persediaan: bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])}; dibayar di muka {f(x["prepaid"])}. '
      f'Aset modal kerja = **{f(x["mka"])}**.')
    w(f'Utang bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}; THR {f(x["thr"])}; gaji {f(x["ug"])}; BPJS {f(x["ubp"])}; '
      f'bonus {f(x["bon"])}; imbalan {f(x["imb"])}; PPh {f(x["pph_akhir"])}; PPN {f(x["ppn_akhir"])}. Liabilitas modal kerja = **{f(x["mkl"])}**.')
    w()
    w(f'**Arus kas (K-103)**: operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba lepas {f(x["laba_lepas"])} − (aset MK {f(x["mka"])} − {f(x["mka0"])}) '
      f'+ (liab MK {f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**. Investasi = hasil {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**. '
      f'Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**. '
      f'Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; revolver {f(x["rv"])} → '
      f'pendanaan **{f(x["fin"])}**, kas akhir **{f(x["kas"])}** (diperiksa dengan metode langsung: {f(x["kas_langsung"])}).')
    w()
    w(f'**Neraca (K-102)**: aset = kas {f(x["kas"])} + MK {f(x["mka"])} + nilai buku aset tetap {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**. '
      f'Liabilitas = MK {f(x["mkl"])} + KI {f(x["ki"])} + RK {f(x["rk"])} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**. '
      f'Ekuitas = modal {f(O["modal"])} + saldo laba {f(x["sl0"])} + {f(x["lb"])} − {f(x["div"])} = **{f(x["ek"])}**. Selisih = {f(x["aset"] - x["liab"] - x["ek"])}.')
w()
w('## 4. Pemeriksaan sendiri')
w()
w(f'- Neraca pembuka: aset − liabilitas − ekuitas = {f(OPEN_CHECK)}; jumlah `tb_awal.csv` = {f(sum(TB0.values()))}.')
for c in CHECK:
    w(f'- {c["t"]}: neraca {f(c["neraca"])}; kas tidak langsung − langsung {f(c["kas_langsung"])}; kas awal + arus bersih − kas akhir {f(c["kas_mutasi"])}; '
      f'pool + gerak − (alokasi + menganggur) {f(c["alokasi"])}; upah langsung terbagi − biaya SDM LANGSUNG {f(c["upah"])}.')
# revisi 11: akun TB BIAYA_DISERAP (nilai dan kontrol ditulis tulis.py ke tb11.json)
import json
TB11 = json.load(open('/home/claude/skenario_prd24/kunci/tb11.json'))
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
