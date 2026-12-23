exec(open('/home/claude/skenario_prd21/kunci/hitung.py').read().replace("if __name__ == '__main__':", "if False:"))
f = fmt
def pc(x): return f"{float(F(x))*100:.6g}%"
def n(x, d=2): return f(x, d)
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-21: pabrik garmen dan kain rekaan (hitung tangan)')
w()
w('Disusun dari `KEBIJAKAN.md` PRD-21, `KONTRAK.md`, daftar pos (`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  '`DAFTAR-INPUT.csv`) dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Tidak membaca registry, paket, '
  'folder `tertutup/`, mesin, atau keluaran mesin. Hitungan: `/home/claude/skenario_prd21/kunci/hitung.py` (pecahan eksak); '
  'angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal), `kunci.csv` dibulatkan ke rupiah.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik garmen dan kain rekaan dengan enam stasiun berurutan: potong, jahit, washing dan finishing, tenun atau rajut, celup kain, uji dan kemas. '
  'Empat produk: **garmen FOB atasan** dan **garmen FOB bawahan** (kain dan aksesori milik sendiri, dijual ke pembeli merek FOB dan ke ritel dan daring), '
  '**garmen CMT** (jasa jahit atas kain titipan pembeli CMT; yang diakui hanya ongkos jahit, dengan klaim kelebihan konsumsi kain 3,6%), dan '
  '**kain jadi** (dirajut dari benang, dicelup, dijual per meter ke distributor kain dan ke ritel dan daring). '
  'Horizon Januari–Maret 2027, semua bulan BP. Februari volume turun, Maret naik tajam sehingga lini jahit kekurangan jam dan **satu shift tambahan jahit dibuka di Maret** '
  '(biaya 180 jt × indeks upah). Upah naik 6,5% di Januari, inflasi 0,3% per bulan. Mesin stenter baru dibeli Januari dan Februari dan siap pakai Februari; '
  'gudang barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret; THR dibayar Maret; dividen 400 jt di Maret. '
  'Kas Maret jatuh di bawah kas minimum sehingga rekening koran ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {n(V("L1.1.HARI_LIBUR", t),0)} | {n(HK[t],0)} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.6f} |')
w()
w('### Penjualan (K-10..K-15)')
w('| Produk | Kanal | Volume Jan / Feb / Mar | Harga | Potongan | Klaim | Retur |')
w('|---|---|---|---|---|---|---|')
for p in P:
    for c in C:
        if any(REV[t][(p, c)]['vol'] for t in T):
            r0 = REV[T[0]][(p, c)]
            w(f'| {p} | {c} | {" / ".join(n(REV[t][(p,c)]["vol"],0) for t in T)} | {n(r0["h"],0)} | {pc(V("L3.PRD21.DISKON_KANAL", c=c))} | {pc(r0["kpct"])} | {pc(V("L3.PRD21.RETUR_KANAL", p=p, c=c))} |')
w()
w('Afal: porsi reject dijual garmen FOB atasan 50% @15.000, bawahan 50% @22.000, kain jadi 60% @6.000 per meter; garmen CMT tanpa afal. '
  'Ongkos kirim per unit: pembeli merek FOB 600, pembeli CMT 300, distributor kain 250, ritel dan daring 2.500. Komisi distributor kain 1%. '
  'Promosi dasar 25 jt × indeks inflasi; listing ritel dan daring 10 jt per bulan. DSO: FOB 45, CMT 30, distributor 45, ritel 30 hari; '
  'cadangan 1%, 1%, 1,5%, 2%. Semua kanal kena PPN penuh (11%), porsi PPN masukan dapat dikreditkan 90%.')
w()
w('### Stasiun (K-20, K-22, K-22a, K-33)')
w('| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Golongan | Basis upah |')
w('|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {n(V("L3.PRD21.LINI_L3", s=s),0)} | {n(V("L3.PRD21.SHIFT_L3", s=s),0)} | {float(V("L3.PRD21.JAM_SHIFT_L3", s=s))} | {pc(V("L3.PRD21.HENTI_LAIN_PCT", s=s))} | '
      f'{float(V("L3.PRD21.SETUP_JAM", s=s))} × {n(V("L3.PRD21.SETUP_KALI", s=s),0)} | {GRUP[s]} | {BASIS_UPAH[s]} |')
w()
w('Rute (K-21): garmen FOB potong → jahit → washing → uji dan kemas; garmen CMT jahit → washing → uji dan kemas; kain jadi tenun atau rajut → celup → uji dan kemas. '
  'Utilisasi normal 85%. Tarif jam harian 23.000 (potong), borongan uji dan kemas 220 per unit keluar (keduanya × indeks upah). '
  'Jahit punya satu shift cadangan, biaya 180 jt per shift per bulan (tingkat Des 2026).')
w()
w('### Bahan (K-24..K-27)')
w('| Bahan | Basis pakai | Selisih pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {BASIS_PAKAI[m]} | {pc(V("L3.PRD21.SELISIH_PAKAI_STD", m=m))} | {" / ".join(n(BH[t][m]["po"],0) for t in T)} | {pc(BH[T[0]][m]["lot"])} | '
      f'{n(BH[T[0]][m]["ang"],0)} | {pc(BH[T[0]][m]["sus"])} | {n(V("L3.PRD21.HARI_STOK", m=m),0)} | {n(S0("L2.E2.STOK_UNIT", m=m),0)} | {n(S0("L2.E2.SALDO_BAHAN", m=m),0)} |')
w()
w('| Produk | Resep kain utama | benang | aksesori | zat warna | karton | Rework | Hari FG | Hari BDP | Luas |')
w('|---|---|---|---|---|---|---|---|---|---|')
for p in P:
    t0 = T[0]
    w(f'| {p} | {float(resep(p,"kain utama",t0)):.6f} | {float(resep(p,"benang",t0))} | {float(resep(p,"aksesori",t0))} | {float(resep(p,"zat warna dan kimia",t0)):.6f} | '
      f'{float(resep(p,"karton dan kemasan",t0)):.6f} | {pc(V("L3.PRD21.REWORK_L3", p=p))} | {n(V("L3.PRD21.HARI_FG", p=p),0)} | {n(V("L3.PRD21.HARI_BDP", p=p),0)} | {n(V("L2.E2.LUAS_PRODUK", p=p),0)} |')
w()
w('Overhead: pool dasar listrik 60 jt (var 50%, tarif kegiatan 8.000/jam mesin), air 15 jt (40%, 1.500/jam), pemeliharaan mesin 35 jt (30%, 3.000/jam), '
  'pemeliharaan bangunan 10 jt, rumah tangga 12 jt, mutu 18 jt, asuransi 8 jt; semua × indeks inflasi. SDM: LANGSUNG 180 orang, TIDAK_LANGSUNG 25, STAF_PABRIK 12, JUAL 8, UMUM 10.')
w()

# ------------------------------------------------------------------ langkah per bulan
for t in T:
    cap = CAP[t]; cu = CO[t]['_']; x = R[t]; D = DAYS[t]
    w(f'## 3.{ti(t)+1} {NB[t]} {t[:4]}')
    w()
    w('### Rencana produksi dan alur unit (K-23, K-21a)')
    w('| Produk | Jual | Jual bulan berikut | Target stok | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P:
        r = PR[t][p]
        w(f'| {p} | {n(r["jual"])} | {n(jual_p(nxt(t),p))} | {n(r["jual"]*0+r["target"])} (= {n(jual_p(nxt(t),p),0)} × {n(V("L3.PRD21.HARI_FG",p=p),0)} ÷ {D}) | '
          f'{n(r["awal"])} | {n(r["prod"])} | {n(r["akhir"])} | {n(r["inp"])} | {n(r["reject"])} |')
    w()
    w('| Produk | ' + ' | '.join(f'{s} masuk/keluar' for s in S) + ' |')
    w('|---|' + '---|' * len(S))
    for p in P:
        w(f'| {p} | ' + ' | '.join((f'{n(PR[t][p]["uin"][s])} / {n(PR[t][p]["uout"][s])}' if LEWAT[(p, s)] else '–') for s in S) + ' |')
    w()
    w('### Kapasitas dan shift (K-20, K-22, K-22a, K-31)')
    w('| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Jam satu shift | Kurang | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {n(cap["kotor"][s])} | {pc(cap["henti"][s])} | {n(cap["avail"][s])} | {n(cap["jm_s"][s])} | {pc(cap["util"][s])} | {n(cap["satu"][s])} | '
          f'{n(cap["kurang"][s])} | {n(cap["shift"][s],0)} | {n(cap["bshift"][s])} |')
    w()
    w(f'Utilisasi penentu = {pc(cap["umax"])}; faktor serap = min(1; {float(cap["umax"]):.6f} ÷ 0,85) = **{float(cap["fs"]):.6f}**.')
    w()
    w('| Produk | Jam mesin | Jam orang |')
    w('|---|---|---|')
    for p in P: w(f'| {p} | {n(cap["jm_p"][p])} | {n(cap["jo_p"][p])} |')
    w()
    w('### Pendapatan (K-10..K-16)')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for p in P:
        for c in C:
            r = REV[t][(p, c)]
            if r['vol']: w(f'| {p} | {c} | {n(r["kot"])} | {n(r["pot"])} | {n(r["kl"])} | {n(r["ret"])} | {n(r["neto"])} |')
    w()
    w('Afal: ' + '; '.join(f'{p} {n(PR[t][p]["reject"])} × {pc(V("L3.PRD21.AFAL_JUAL_PCT",p=p))} × {n(V("L3.PRD21.NRV_AFAL",p=p),0)} = {n(x["afal"][p])}' for p in P) + '.')
    w(f'**Pendapatan bersih** = Σ neto {n(sum(x["neto_c"].values()))} + afal {n(sum(x["afal"].values()))} = **{n(x["pend"])}**.')
    w()
    w('### Bahan (K-25..K-27)')
    w('| Bahan | Harga landed | Pemakaian | Pakai bln berikut | Target stok | Stok awal | Beli | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {n(b["h"])} | {n(b["use"])} | {n(b["use_n"])} | {n(b["target"])} | {n(b["sq"])} | {n(b["beli"])} | {n(b["beli_rp"])} | {n(b["avg"])} | {n(b["use_rp"])} | {n(b["ev"])} |')
    w()
    w('### SDM (K-51..K-58)')
    w('| Kelompok | Dasar upah | Gaji+lembur | Harian/borongan+shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {n(s_["dasar"])} | {n(s_["gaji"])} | {n(s_["harian"])} | {n(s_["thr"])} | {n(s_["bon"])} | {n(s_["bpjs"])} | {n(s_["tot"])} | {n(s_["ug"])} | {n(s_["ub"])} |')
    w()
    w(f'Upah variabel engine (tanpa shift) = {n(SD[t]["_"]["uv"])}; biaya shift = {n(SD[t]["_"]["shift_tot"])}; sisa upah LANGSUNG dibagi jam orang = {n(cu["sisa_L"])}.')
    w()
    w('### Overhead (K-29..K-32)')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |')
    w('|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {n(cu["pool"][g])} | {n(cu["var"][g])} | {n(cu["tet"][g])} | {n(cu["serap"][g])} | {n(cu["gerak"].get(g,0))} |')
    w()
    w(f'Jam mesin total = {n(cap["jm_tot"])}; beban kapasitas menganggur = Σ (tetap − terserap) = **{n(cu["idle"])}**.')
    w()
    w('### Biaya produk (K-33..K-35)')
    w('| Produk | Bahan | Upah var | Shift | Sisa upah | Energi | Alokasi pool | Kegiatan | Biaya prod | WIP awal | WIP akhir | Selesai | Biaya/unit | HPP | FG akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c_ = CO[t][p]; u = c_['upah']
        w(f'| {p} | {n(c_["bahan"])} | {n(u["var"])} | {n(u["shift"])} | {n(u["sisa"])} | {n(c_["en"])} | {n(sum(c_["alok"].values()))} | {n(c_["ovh_gerak"])} | '
          f'{n(c_["biaya"])} | {n(c_["wip0"])} | {n(c_["wip1"])} | {n(c_["sel"])} | {n(c_["cpp"])} | {n(c_["hpp"])} | {n(c_["fg1"])} |')
    w()
    w(f'**Beban pokok penjualan** = HPP produk {n(x["hpp_p"])} + kapasitas menganggur {n(x["idle"])} = **{n(x["hpp"])}**.')
    w()
    w('### Laba rugi (K-40..K-87, K-100)')
    w(f'- Beban penjualan = kirim {n(x["kirim"])} + komisi {n(x["komisi"])} + promosi {n(x["promosi"])} + listing {n(x["listing"])} + SDM JUAL {n(SD[t]["JUAL"]["tot"])} '
      f'+ penyusutan JUAL {n(x["peny_jual"])} + beban kerugian piutang {n(x["bck"])} = **{n(x["bj"])}**.')
    w(f'- Beban umum = beban umum tunai {n(x["ga_tot"])} + SDM UMUM {n(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {n(x["peny_umum"])} + imbalan kerja {n(x["imbal"])} '
      f'+ amortisasi dibayar di muka {n(PP[t]["amort"])} = **{n(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {n(x["laba_lepas"])} + input lain-lain {n(x["lain_in"])} = **{n(x["lain"])}**.')
    w(f'- Laba usaha = {n(x["pend"])} − {n(x["hpp"])} − {n(x["bj"])} − {n(x["bu"])} + {n(x["lain"])} = **{n(x["ebit"])}**; '
      f'penyusutan total {n(x["peny_tot"])} (aset tetap {n(x["peny_fa"])} + hak guna {n(x["peny_rou"])}); EBITDA **{n(x["ebitda"])}**.')
    w(f'- Beban keuangan = bunga bank ' + ' + '.join(f'{f_} {n(x["pin0"][f_])} × {pc(V("L1.12.BUNGA_PCT",f=f_))} ÷ 12 = {n(x["bunga_f"][f_])}' for f_ in FAS)
      + f' + bunga sewa {n(x["bunga_sewa"])} − pendapatan bunga {n(x["pdpt_bunga"])} = **{n(x["keu"])}**.')
    w(f'- Laba sebelum pajak **{n(x["lsp"])}**; PKP kumulatif {n(x["pkp"])}; PPh tahun berjalan {n(x["pph_ytd"])}; beban pajak kini **{n(x["pph"])}**; laba bersih **{n(x["lb"])}**.')
    w()
    w('### Pajak tidak langsung dan modal kerja (K-80..K-96)')
    w(f'- PPN keluaran = (Σ neto {n(sum(x["neto_c"].values()))} + afal {n(sum(x["afal"].values()))}) × 11% = {n(x["ppn_k"])}.')
    w(f'- Dasar pembelian non-bahan = beban umum tunai {n(x["ga_tot"])} + overhead pool 4–10 {n(x["pool_tunai"])} + energi {n(x["energi"])} + kirim {n(x["kirim"])} '
      f'+ promosi {n(x["promosi"])} + listing {n(x["listing"])} = {n(x["dasar_lain"])}.')
    w(f'- PPN masukan = (beli bahan {n(x["beli_b"])} + non-bahan {n(x["dasar_lain"])} + capex {n(x["capex"])}) × 11% × 90% = {n(x["ppn_m"])}.')
    w(f'- Saldo PPN = {n(x["ppn_awal"])} + {n(x["ppn_k"])} − {n(x["ppn_m"])} − setor {n(x["setor"])} = **{n(x["ppn_akhir"])}**.')
    w(f'- Utang PPh = {n(x["pph_awal"])} + {n(x["pph"])} − PPh 25 {n(x["pph25"])} = **{n(x["pph_akhir"])}**.')
    w('- Piutang: ' + '; '.join(f'{c} {n(x["neto_c"][c])} × 1,11 × {n(V("L1.14.DSO",c=c),0)} ÷ {D} = {n(x["piut"][c])}' for c in C) + '.')
    w(f'- Utang bahan = {n(x["beli_b"])} × 1,099 × 30 ÷ {D} = {n(x["ub"])}; utang lain = {n(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {n(x["ul"])}; '
      f'akrual = ({n(x["ga_tot"])} + {n(x["pool_tunai"])} + {n(x["energi"])}) × 5 ÷ {D} = {n(x["akr"])}.')
    w(f'- Persediaan = bahan {n(x["pers_b"])} + BDP {n(x["pers_w"])} + jadi {n(x["pers_j"])}; dibayar di muka {n(x["prepaid"])}.')
    w(f'- Aset modal kerja **{n(x["mka"])}**; liabilitas modal kerja (utang bahan, lain, akrual, THR {n(x["thr"])}, gaji {n(x["ug"])}, BPJS {n(x["ubp"])}, '
      f'bonus {n(x["bon"])}, imbalan {n(x["imb"])}, PPh, PPN bertanda) **{n(x["mkl"])}**.')
    w()
    w('### Arus kas dan neraca (K-102, K-103)')
    w(f'- Operasi = laba bersih {n(x["lb"])} + penyusutan {n(x["peny_tot"])} − laba pelepasan {n(x["laba_lepas"])} − kenaikan aset MK ({n(x["mka"])} − {n(x["mka0"])}) '
      f'+ kenaikan liabilitas MK ({n(x["mkl"])} − {n(x["mkl0"])}) = **{n(x["op"])}**.')
    w(f'- Investasi = hasil pelepasan {n(x["hasil"])} − capex {n(x["capex"])} = **{n(x["inv"])}**.')
    w(f'- Pendanaan sebelum revolver = cair {n(x["cair"])} − angsuran {n(x["angs"])} − pokok sewa {n(x["pokok_sewa"])} − dividen {n(x["dividen"])} = **{n(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {n(x["kas0"])} + {n(x["op"])} + {n(x["inv"])} + {n(x["fin0"])} = {n(x["kas_pre"])}; kas minimum {n(x["kmin"])} → '
      f'revolver {n(x["rv"])}; pendanaan **{n(x["fin"])}**; kas akhir **{n(x["kas"])}** (cek metode langsung: {n(x["kas_langsung"])}).')
    w(f'- Aset = kas + MK aset + nilai buku aset tetap {n(x["fa_h"]-x["fa_ak"])} + AdP {n(x["adp"])} + hak guna {n(x["rou"])} = **{n(x["aset"])}**; '
      f'liabilitas = MK {n(x["mkl"])} + pinjaman {n(sum(x["pin"].values()))} + sewa {n(x["liab_sewa"])} = **{n(x["liab"])}**; '
      f'ekuitas = modal {n(x["modal"])} + saldo laba {n(x["sl"])} = **{n(x["ek"])}**. Selisih neraca: {float(x["aset"]-x["liab"]-x["ek"])}.')
    w()

w('## 4. Aset tetap, sewa, dibayar di muka')
w('| Aset | Tujuan | ' + ' | '.join(f'Peny {t}' for t in T) + ' | Catatan |')
w('|---|---|' + '---|' * len(T) + '---|')
for a in A:
    note = []
    for t in T:
        d = FA[t][a]
        if d['capex']: note.append(f'capex {t} {n(d["capex"],0)}')
        if d['pindah']: note.append(f'siap pakai {t} ({n(d["pindah"],0)})')
        if d['lepas_h']: note.append(f'dilepas {t}: harga {n(d["lepas_h"],0)}, akum {n(d["lepas_ak"],0)}, hasil {n(d["hasil"],0)}, laba {n(d["laba"],0)}')
    w(f'| {a} | {FA[T[0]][a]["tuj"]} | ' + ' | '.join(n(FA[t][a]['peny']) for t in T) + f' | {"; ".join(note)} |')
w()
for l in L_:
    d = LS[T[-1]][l]
    w(f'Sewa {l}: pembayaran {n(V("L1.12.BAYAR_SEWA", str(V("L1.12.MULAI_SEWA", l=l)), l=l),0)} di muka × {d["masa"]} bulan, tarif {pc(d["r"])} per bulan → '
      f'PV = {n(d["PV"])}; penyusutan {n(d["PV"]/d["masa"])} per bulan. ' +
      '; '.join(f'{t}: bunga {n(LS[t][l]["bunga"])}, liabilitas akhir {n(LS[t][l]["liab"])}, hak guna {n(LS[t][l]["rou"])}' for t in T) + '.')
w()
w('Biaya dibayar di muka: ' + '; '.join(f'{t} awal {n(PP[t]["awal"])} + bayar {n(PP[t]["bayar"])} − amortisasi {n(PP[t]["amort"])} = {n(PP[t]["akhir"])}' for t in T) + '.')
w()
w('## 5. Pemeriksaan sendiri')
w(f'- Neraca pembuka: aset − liabilitas − ekuitas = {float(OPEN_CHECK["neraca"])}; jumlah tb_awal = {float(OPEN_CHECK["tb"])}.')
for c_ in CHECK:
    w(f'- {c_["t"]}: neraca {float(c_["neraca"])}; kas tutup {float(c_["kas_tutup"])}; kas langsung − tidak langsung {float(c_["kas_langsung"])}; '
      f'upah langsung habis terbagi {float(c_["upah_habis"])}; pool habis (alokasi + kegiatan + menganggur − nilai) {float(c_["pool_habis"])}.')
w('- Mutasi bahan dan barang jadi menutup karena saldo akhir = saldo awal + beli/selesai − pakai/HPP, dan dengan rata-rata tertimbang saldo Rp = unit × harga rata-rata.')
# ---------------------------------------------------------------- revisi 11: akun BIAYA_DISERAP dan kontrol TB (dari kontrol11.json buatan tulis.py)
import json
K11 = json.load(open('/home/claude/skenario_prd21/kunci/kontrol11.json'))
def r11(v): return f"{rnd(F(v)):,}".replace(',', '.')
w()
w('## 6. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)')
w()
w('Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O.2): pengurang beban, saldo kredit, kumulatif sejak Januari. '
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
w('Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai SALDO_LABA dari hitungan yang sama; akun itu tidak ditulis di `kunci.csv`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
