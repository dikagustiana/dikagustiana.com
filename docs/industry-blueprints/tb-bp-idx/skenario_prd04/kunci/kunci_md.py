# Membangkitkan KUNCI.md PRD-04 dari hitung.py (hitung tangan penyusun kunci).
exec(open('/home/claude/skenario_prd04/kunci/hitung.py').read())

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def f0(x): return f(x, 0)
def pc(x): return f"{float(F(x)) * 100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
Lns = []
def w(s=''): Lns.append(s)

w('# KUNCI PRD-04: pabrik minuman rekaan dua lini (susu dan minuman nonsusu)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-04 dan '
  '`masukan/*.csv` apa adanya, tanpa membaca rumus registry, paket, folder `tertutup/`, atau hasil mesin. '
  'Skrip: `/home/claude/skenario_prd04/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. '
  'Angka ditampilkan 2 desimal (titik ribuan, koma desimal); `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` 6 desimal.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik minuman rekaan dengan dua lini dalam satu entitas. **Lini susu (E3)** menerima susu segar yang dibayar per kg padatan, '
  'menstandardisasi (krim terpisah dijual sebagai produk ikutan), memanaskan, mengisi, dan mengemas dua produk: susu pasteurisasi dan yoghurt, '
  'serta susu UHT dan kental. **Lini minuman nonsusu (E2)** membuat teh siap minum, sari buah, dan air minum dalam kemasan lewat tiga stasiun '
  '(pencampuran sirup, pengisian, pengemasan); air minum tidak lewat pencampuran sirup. Kedua lini menjual ke empat kanal yang sama. '
  'Seperempat penjualan susu di kanal horeka dan institusi diserahkan ke lini minuman dan dieliminasi. Biaya SDM pabrik dan penyusutan pabrik '
  'dibagi 55% susu dan 45% minuman.')
w()
w('Horizon Januari sampai Maret 2027, semua BP. Februari volume turun (perlakuan panas E3 di bawah kapasitas normal, timbul beban kapasitas menganggur), '
  'Maret naik (shift tambahan perlakuan panas E3 dibuka). Pengisian minuman E2 kelebihan beban di Februari dan Maret sehingga satu shift tambahan dibuka. '
  'Mesin pengisi aseptik baru dibeli Januari dan Februari, siap pakai Februari. Gudang dingin disewa mulai Februari (PSAK 116). '
  'Kendaraan berpendingin dijual Maret dengan rugi. THR dibayar Maret, dividen Maret. Skenario dasar: semua input SKEN_* kosong, tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {g("L1.1.HARI_LIBUR", t)} | {HK[t]} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('### Penjualan')
w('| Engine | Produk | Kanal | Volume Jan / Feb / Mar (liter) | Harga/liter | Potongan | Klaim | Retur |')
w('|---|---|---|---|---|---|---|---|')
for E, P_, REV, tr, rt in (('E3', P3, REV3, 'L3.PRD04.TRADE_E3', 'L3.PRD04.RETUR_E3'), ('E2', P2, REV2, 'L3.PRD04.TRADE_E2', 'L3.PRD04.RETUR_E2')):
    for p in P_:
        for c in C:
            vs = [REV[t][(p, c)]['v'] for t in T]
            if not any(vs): continue
            w(f'| {E} | {p} | {c} | {" / ".join(f0(v) for v in vs)} | {f0(REV[T[0]][(p, c)]["h"])} | {pc(g(tr, c=c))} | '
              f'{pc(g("L2." + E + ".KLAIM_PCT", p=p, c=c))} | {pc(g(rt, p=p, c=c))} |')
w()
w('Kanal lapis umum: ongkos kirim/liter ritel 260, distributor 180, horeka 220, daring 650; komisi distributor 2%, daring 6% (dari pendapatan neto sebelum eliminasi); '
  'promosi dasar Rp60 jt × indeks inflasi; listing ritel Rp25 jt/bulan; DSO ritel 45, distributor 30, horeka 30, daring 7 hari; cadangan kerugian 1%, 2%, 1,5%, 0,5%; '
  'semua kanal kena PPN penuh (11%). Porsi PPN masukan dapat dikreditkan 90%. Hari utang bahan dan utang lain 20.')
w()
w('Krim: harga jual 26.000 (Jan, Feb), 27.000 (Mar) per liter, beban olah dan jual 8%, hari stok 5. '
  'Susu segar: (0,038 + 0,082) × 1,03 = 0,1236 kg padatan/liter; harga per kg padatan 58.000 (Jan, Feb), 60.000 (Mar); potongan mutu 120/liter; susut timbang 0,4%.')
w()
w('SDM, aset, pendanaan, pajak: lihat `masukan/isian.csv`; ringkasnya LANGSUNG 34 orang (gaji pokok 4,4 jt + tunjangan 0,5 jt, lembur 10%), '
  'TIDAK_LANGSUNG 10, STAF_PABRIK 7, JUAL 9, UMUM 7; kenaikan upah 5% di Januari; tarif jam harian 23.000; THR Maret; '
  'kredit investasi Rp2 M (12%, angsuran Rp35 jt), rekening koran Rp300 jt (15%, plafon Rp1,5 M, kas minimum Rp600 jt); PPh 22%, koreksi Rp5 jt/bulan, PPh 25 Rp45 jt/bulan.')
w()

# ------------------------------------------------------------- 3. langkah hitung per bulan
for t in T:
    x = R[t]; c3 = CAP3[t]; c2 = CAP2[t]
    w(f'## 3.{ti(t) + 1} {NB[t]} {t[:4]}')
    w()
    w('### E3 lini susu')
    w()
    w('**Pendapatan (K-10..K-14).** Per produk × kanal: neto = kotor − potongan − klaim − retur.')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for p in P3:
        for c in C:
            r = REV3[t][(p, c)]
            w(f'| {p} | {c} | {f0(r["v"])} × {f0(r["h"])} = {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w(f'Penjualan internal (K-142) = 0,25 × neto E3 horeka {f(x["neto3_c"]["horeka dan institusi"])} = **{f(x["internal"])}**.')
    w()
    w('**Barang jadi dan alur liter (K-21, K-23).**')
    w('| Produk | Stok awal | Jual | Target = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Stok akhir | Input produksi | Krim terbentuk |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P3:
        r = PR3[t][p]
        w(f'| {p} | {f(r["awal"])} | {f(r["jual"])} | {f(r["target"])} | {f(r["awal"])} × {pc(g("L3.PRD04.KEDALUWARSA_E3", p=p))} = {f(r["hapus"])} | '
          f'{f(r["prod"])} | {f(r["akhir"])} | {f(r["inp"])} | {f(r["inp"])} × {pc(g("L3.PRD04.KRIM_PCT", p=p))} = {f(r["krim"])} |')
    w()
    w('Liter masuk tahap = produksi ÷ hasil kali rendemen dari tahap itu sampai pengemasan.')
    w('| Produk | ' + ' | '.join(f'masuk {s} (rend. {", ".join(f"{float(REND3[(p, s)]):.4f}" for p in P3)})' for s in S3) + ' |')
    w('|---|' + '---|' * len(S3))
    for p in P3: w(f'| {p} | ' + ' | '.join(f(PR3[t][p]['uin'][s]) for s in S3) + ' |')
    w()
    w('**Kapasitas (K-20, K-22, K-22a, K-31).**')
    w('| Tahap | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|')
    for s in S3:
        w(f'| {s} | {f(c3["avail"][s])} | {f(c3["jm_s"][s])} | {float(c3["util"][s]):.6f} | {f(c3["kurang"][s])} | {f(c3["jps"][s])} | {c3["shift"][s]} | {f(c3["biaya_shift"][s])} |')
    w(f'Utilisasi penentu {float(c3["umax"]):.6f}; faktor serap = min(1; {float(c3["umax"]):.6f} ÷ 0,90) = {float(c3["fs"]):.6f}. '
      f'Jam orang: ' + ', '.join(f'{p} {f(c3["jo_p"][p])}' for p in P3) + '; jam mesin: ' + ', '.join(f'{p} {f(c3["jm_p"][p])}' for p in P3) + '.')
    w(f'Upah harian dan borongan E3 (K-33 butir 1) = (jam orang pengisian × 23.000 + liter keluar pengemasan × 140) × {float(IUPAH[t]):.2f} = **{f(UV3[t]["tot"])}**.')
    w()
    w('**Bahan (K-24..K-27).** Harga susu dibayar per liter = ' + f'{f0(g("L3.PRD04.HARGA_PADATAN", t))} × 0,1236 − 120 = {f(HSL[t])}; harga bahan = {f(HSL[t])} ÷ 0,996 = {f(harga3(SUSU, t))}.')
    w('| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for m in M3:
        b = BH3[t][m]
        w(f'| {m} | {f(b["sq"])} | {f(b["use"])} | {f(b["target"])} | {f(b["beli"])} | {f(b["h"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    k_ = KR3[t]
    w(f'**Krim (K-15, K-23a, K-23b).** NRV/liter = {f0(k_["harga"])} × 0,92 = {f(k_["nrv"])}. Stok awal {f(k_["sq"])} liter ({f(k_["sv"])}); '
      f'terbentuk {f(k_["terbentuk"])} (nilai {f(k_["masuk"])}); target {f(k_["target"])}; terjual {f(k_["jual"])}; rata-rata {f(k_["avg"])}; '
      f'beban pokok krim {f(k_["hpp"])}; saldo akhir {f(k_["ev"])}. Pendapatan krim = {f(k_["jual"])} × {f0(k_["harga"])} = **{f(k_["pdpt"])}**; '
      f'beban olah dan jual 8% = {f(k_["beban"])}.')
    w()
    oh = CO3[t]['_']
    w('**Overhead E3 (K-29..K-32).**')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |')
    w('|---|---|---|---|---|')
    for g_ in G: w(f'| {g_} | {f(oh["pool"][g_])} | {f(oh["var"][g_])} | {f(oh["tet"][g_])} | {f(oh["serap"][g_])} |')
    w(f'Bagian mengikuti kegiatan = (30.000 + 9.000 + 12.000) × jam mesin {f(c3["jm_tot"])} × indeks = {f(oh["gerak_tot"])}. '
      f'Beban kapasitas menganggur E3 = {f(oh["idle"])}.')
    w()
    w('**Biaya produksi dan barang jadi E3 (K-33..K-35).** Upah langsung = biaya SDM LANGSUNG ' + f(SD[t]['LANGSUNG']['tot']) + ' × 0,55 menurut jam orang.')
    w('| Produk | Bahan | Upah | Energi | Overhead | − Kredit krim | Biaya produksi | WIP akhir | Biaya selesai | Rata-rata/liter | Beban pokok | Afkir | Saldo jadi akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P3:
        d = CO3[t][p]
        w(f'| {p} | {f(d["bahan"])} | {f(d["upah"])} | {f(d["en"])} | {f(d["ovh"])} | {f(d["kredit"])} | {f(d["biaya"])} | {f(d["wip1"])} | {f(d["sel"])} | {f(d["cpp"])} | {f(d["hpp"])} | {f(d["afk"])} | {f(d["fg1"])} |')
    w(f'Beban pokok E3 (K-37) = {f(CO3[t]["hpp"])} + idle {f(oh["idle"])} + afkir {f(CO3[t]["afk"])} + krim {f(k_["hpp"])} = **{f(CO3[t]["if_hpp"])}**.')
    w()
    w('### E2 lini minuman')
    w()
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for p in P2:
        for c in C:
            r = REV2[t][(p, c)]
            if r['v']: w(f'| {p} | {c} | {f0(r["v"])} × {f0(r["h"])} = {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w()
    w('| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Input produksi | ' + ' | '.join(f'masuk {s}' for s in S2) + ' |')
    w('|---|---|---|---|---|---|---|---|' + '---|' * len(S2))
    for p in P2:
        r = PR2[t][p]
        w(f'| {p} | {f(r["awal"])} | {f(r["jual"])} | {f(r["target"])} | {f(r["hapus"])} | {f(r["prod"])} | {f(r["akhir"])} | {f(r["inp"])} | ' + ' | '.join(f(r['uin'][s]) for s in S2) + ' |')
    w()
    w('| Stasiun | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|')
    for s in S2:
        w(f'| {s} | {f(c2["avail"][s])} | {f(c2["jm_s"][s])} | {float(c2["util"][s]):.6f} | {f(c2["kurang"][s])} | {f(c2["jps"][s])} | {c2["shift"][s]} | {f(c2["biaya_shift"][s])} |')
    w(f'Faktor serap E2 = min(1; {float(c2["umax"]):.6f} ÷ 0,80) = {float(c2["fs"]):.6f}.')
    w()
    w('| Bahan | Harga landed | Stok awal | Pemakaian | Target | Beli | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for m in M2:
        b = BH2[t][m]
        w(f'| {m} | {f(LANDED[t][m])} | {f(b["sq"])} | {f(b["use"])} | {f(b["target"])} | {f(b["beli"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    oh = CO2[t]['_']
    w(f'Overhead E2: sepuluh pool (dasar) ' + ', '.join(f'{g_} {f(oh["pool"][g_])}' for g_ in G) +
      f'; bagian mengikuti kegiatan (25.000 + 10.000 + 8.000) × jam mesin {f(c2["jm_tot"])} × indeks = {f(oh["gerak_tot"])}; idle E2 {f(oh["idle"])}.')
    w()
    w(f'Upah langsung E2 (K-133): SDM LANGSUNG × 0,45 = {f(SD[t]["LANGSUNG"]["tot"] * PB2)}; butir 1 upah harian dan borongan E2 = {f(UV2[t]["tot"])}; '
      f'butir 2 biaya shift E2 = {f(UV2[t]["shift"])}; butir 3 sisa = {f(CO2[t]["sisa"])} menurut jam orang.')
    w('| Produk | Butir 1 | Butir 2 | Butir 3 | Upah | Bahan | Energi | Overhead | Biaya produksi | WIP akhir | Rata-rata/liter | Beban pokok | Afkir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P2:
        d = CO2[t][p]
        w(f'| {p} | {f(d["u1"])} | {f(d["u2"])} | {f(d["u3"])} | {f(d["upah"])} | {f(d["bahan"])} | {f(d["en"])} | {f(d["ovh"])} | {f(d["biaya"])} | {f(d["wip1"])} | {f(d["cpp"])} | {f(d["hpp"])} | {f(d["afk"])} |')
    w(f'Beban pokok E2 (K-137) = {f(CO2[t]["hpp"])} + idle {f(oh["idle"])} + afkir {f(CO2[t]["afk"])} = **{f(CO2[t]["if_hpp"])}**.')
    w()
    w('### Lapis umum')
    w()
    L_ = SD[t]['LANGSUNG']
    w('**SDM (K-51..K-58).**')
    w('| Kelompok | Orang | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s = SD[t][k]
        w(f'| {k} | {f0(s["hc"])} | {f(s["dasar"])} | {f(s["gaji"])} | {f(s["harian"])} | {f(s["thr"])} | {f(s["bon"])} | {f(s["bpjs"])} | {f(s["tot"])} | {f(s["ug"])} | {f(s["ub"])} | {f(s["thr_ak"])} |')
    w(f'Upah harian LANGSUNG = E3 {f(UV3[t]["tot"])} + shift E3 {f(UV3[t]["shift"])} + E2 {f(UV2[t]["tot"])} + shift E2 {f(UV2[t]["shift"])} = {f(L_["harian"])}.')
    w()
    w('**Laba rugi (K-100, K-142).**')
    w(f'- Pendapatan bersih = neto E3 {f(sum(x["neto3_c"].values()))} + neto E2 {f(sum(x["neto2_c"].values()))} + krim {f(x["krim"])} − internal {f(x["internal"])} = **{f(x["pend"])}**')
    w(f'- Beban pokok = E3 {f(CO3[t]["if_hpp"])} + E2 {f(CO2[t]["if_hpp"])} − internal {f(x["internal"])} = **{f(x["hpp"])}**; laba kotor {f(x["pend"] - x["hpp"])}')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} '
      f'+ penyusutan JUAL {f(PENY[t]["JUAL"])} + beban kerugian piutang {f(x["bck"])} + beban krim {f(x["bjeng"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = GA {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(PENY[t]["UMUM"])} + imbalan {f(x["imbal"])} + amortisasi prepaid {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba (rugi) pelepasan {f(x["laba_lepas"])} + lain-lain {f(g("L1.15.LAIN_LAIN", t))} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; '
      f'penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}')
    w(f'- Beban keuangan = bunga KI {f(x["ki0"])} × 1% = {f(x["bunga_ki"])} + bunga RK {f(x["rk0"])} × 1,25% = {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])}; PPh tahun berjalan × 22% = {f(x["pph_ytd"])}; beban PPh bulan ini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**')
    w()
    w('**Pajak tidak langsung (K-80..K-82).**')
    w(f'- PPN keluaran = (dasar kanal {f(sum(x["dasar_c"].values()))} + krim {f(x["krim"])}) × 11% = {f(x["ppn_k"])}')
    w(f'- Pembelian bersih = E3 {f(x["beli3"])} + E2 {f(x["beli2"])} − internal {f(x["internal"])} = {f(x["beli_net"])}; dasar non-bahan = GA {f(x["ga_tot"])} + overhead tunai engine {f(x["tunai_eng"])} '
      f'+ kirim + promosi + listing + beban krim = {f(x["dasar_lain"])}; capex {f(x["capex"])}')
    w(f'- PPN masukan = ({f(x["beli_net"])} + {f(x["dasar_lain"])} + {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}; setoran {f(x["setor"])}')
    w(f'- Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**; utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w()
    w('**Modal kerja dan neraca (K-90..K-96, K-102).**')
    w('- Piutang per kanal: ' + '; '.join(f'{c} {f(x["dasar_c"][c])} × 1,11 × {f0(g("L1.14.DSO", c=c))} ÷ {DAYS[t]} = {f(x["piut"][c])}' for c in C))
    w(f'- Persediaan = bahan E3 {f(x["pb3"])} + bahan E2 {f(x["pb2"])} + WIP {f(x["pw"])} + barang jadi {f(x["pj"])} + krim {f(x["pk"])} = {f(x["pers"])}')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan + prepaid {f(x["prepaid"])} = **{f(x["mka"])}**')
    w(f'- Liabilitas modal kerja = utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} '
      f'+ bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh {f(x["pph_akhir"])} + PPN {f(x["ppn_akhir"])} = **{f(x["mkl"])}**')
    w(f'- Aset tetap: harga {f(x["fa_h"])} − akumulasi {f(x["fa_ak"])} + AdP {f(x["adp"])}; aset hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}')
    w(f'- **Jumlah aset {f(x["aset"])} = liabilitas {f(x["liab"])} + ekuitas {f(x["ek"])}** (saldo laba {f(x["sl0"])} + {f(x["lb"])} − dividen {f(x["div"])} = {f(x["sl"])})')
    w()
    w('**Arus kas (K-71, K-103).**')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) '
      f'+ kenaikan liabilitas MK ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**')
    w(f'- Investasi = hasil jual {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**; pendanaan sebelum revolver = − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kmin"])}; '
      f'penarikan (pelunasan) revolver {f(x["rv"])}; pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (cek metode langsung {f(x["kas_langsung"])})')
    w()

w('## 4. Pemeriksaan')
w()
w('| Bulan | Butir | Nilai |')
w('|---|---|---|')
for t, n, v in periksa(): w(f'| {t} | {n} | {f(v, 6)} |')
w()
w('## 5. Akun TB `BIAYA_DISERAP` (revisi 11, O.2)')
w()
w('Isi per bulan = jumlah atas semua produk kedua engine dari upah langsung + energi proses + overhead per produk. Tanpa bahan, kredit krim, perubahan barang dalam proses, dan beban menganggur. Kredit, ditulis negatif, kumulatif.')
w()
w('| Bulan | E3 upah | E3 energi | E3 overhead | E2 upah | E2 energi | E2 overhead | Isi bulan itu | Uji jalan kedua (O.2, Pemeriksaan) | Saldo `AKUN:BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    _k = biaya_diserap(t)['E3'] + biaya_diserap(t)['E2']; _kum += sum(_k)
    w(f'| {t} | ' + ' | '.join(f(x_) for x_ in _k) + f' | {f(sum(_k))} | {f(biaya_diserap_uji(t))} | **{f(-_kum)}** |')
w()
w('Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(Lns) + '\n')
print('KUNCI.md', len(Lns), 'baris')
