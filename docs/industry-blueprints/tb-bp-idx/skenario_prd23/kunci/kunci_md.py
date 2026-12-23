exec(open('/home/claude/skenario_prd23/kunci/hitung.py').read())

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return f"{float(F(x))*100:.4g}%"
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-23: skenario rekaan pabrik kabel, panel listrik, dan lampu')
w()
w('Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-23 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). '
  'Tidak ada rumus registry, skrip mesin, paket, folder `tertutup/`, atau keluaran mesin yang dibaca. '
  'Hitungan pendamping: `/home/claude/skenario_prd23/kunci/hitung.py` (presisi pecahan penuh, pembulatan hanya saat menulis). '
  'Angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal).')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik rekaan yang membuat empat produk: **kabel instalasi** dan **kabel daya** (dijual per meter, harga mengikuti harga acuan tembaga), '
  '**panel listrik** (pesanan, per unit, dirakit teknisi) dan **lampu dan perlengkapan** (per unit, upah borongan). Enam stasiun berurutan: '
  'drawing dan annealing → stranding dan ekstrusi → uji dan rilis kabel (rute kabel); fabrikasi box panel → perakitan dan FAT panel (rute panel); '
  'perakitan lampu (rute lampu). Empat kanal: distributor listrik, kontraktor dan proyek, pabrik pengguna, daring. '
  'Horizon Januari–Maret 2027, semua bulan BP. Harga acuan tembaga naik 150.000 → 152.000 → 156.000 per kg; harga pesanan rod naik 146.000 → 148.500 → 152.500. '
  'Februari volume turun sehingga stranding dan ekstrusi di bawah kapasitas normal (ada beban kapasitas menganggur); Maret volume naik sehingga satu shift tambahan dibuka di stranding dan ekstrusi. '
  'Lini ekstrusi baru dibangun Januari–Februari dan siap pakai Maret; gudang drum disewa mulai Februari; kendaraan distribusi dilepas Maret; THR dibayar Maret; dividen Maret.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f(DAYS[t]-HK[t],0)} | {f(HK[t],0)} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('Volume jual (meter/unit) per produk × kanal:')
w()
w('| Produk | Kanal | ' + ' | '.join(T) + ' |'); w('|---|---|---|---|---|')
for p in P:
    for c in C:
        if any(VOL[t][(p, c)] for t in T): w(f'| {p} | {c} | ' + ' | '.join(f(VOL[t][(p, c)], 0) for t in T) + ' |')
w()
w('Harga daftar per unit (K-10a) = harga konversi + kg tembaga × harga acuan:')
w()
w('| Produk | ' + ' | '.join(T) + ' |'); w('|---|---|---|---|')
for p in P:
    w(f'| {p} | ' + ' | '.join(f'{f(v("L3.PRD23.HARGA_KONVERSI", t, p=p),0)} + {float(v("L3.PRD23.KG_TEMBAGA_M", t, p=p))} × {f(v("L3.PRD23.HARGA_ACUAN_TEMBAGA", t),0)} = {f(HARGA[t][p])}' for t in T) + ' |')
w()
w('Potongan kanal: ' + ', '.join(f'{c} {pc(v("L3.PRD23.DISKON_KANAL", None, c=c))}' for c in C) + '. Retur, afal, rute, reject, jam, resep, harga bahan, energi, pool, SDM, aset, sewa, pajak: persis seperti `masukan/isian.csv`; dirangkum per langkah di bawah.')
w()
w('Saldo pembuka 31 Des 2026: kas ' + f(O['kas']) + '; piutang ' + f(sum(O['piut'].values())) + '; persediaan bahan ' + f(O['bahan']) +
  ', WIP ' + f(O['wip']) + ', barang jadi ' + f(O['fg']) + '; aset tetap neto ' + f(O['fa']) + '; pinjaman ' + f(sum(O['pinj'].values())) +
  '; saldo PPN kurang bayar ' + f(O['ppn']) + '; modal ' + f(O['modal']) + '; saldo laba ' + f(O['sl']) + '. Neraca pembuka seimbang (selisih ' + f(O['aset'] - O['liab'] - O['ek']) + ').')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    cp = CAP[t]; co = CO[t]['_']; x = R[t]
    w(); w(f'### {NB[t]} {t[:4]}')
    w(); w('**Rencana barang jadi dan alur unit (K-23, K-21a).**')
    w()
    w('| Produk | Jual | Target stok = jual bulan berikut × hari FG ÷ hari | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |')
    w('|---|---|---|---|---|---|---|---|')
    for p in P:
        r = PR[t][p]
        w(f'| {p} | {f(r["jual"])} | {f(JUAL[nxt(i)][p])} × {f(v("L3.PRD23.HARI_FG", t, p=p),0)} ÷ {DAYS[t]} = {f(r["target"])} | {f(r["awal"])} | {f(r["prod"])} | {f(r["akhir"])} | {f(r["prod"])} ÷ {float(r["fh"][S[0]]):.6f} = {f(r["inp"])} | {f(r["reject"])} |')
    w()
    w('Unit masuk / keluar stasiun (hanya stasiun yang dilewati):')
    for p in P:
        w('- ' + p + ': ' + '; '.join(f'{s} masuk {f(PR[t][p]["uin"][s])}, keluar {f(PR[t][p]["uout"][s])}' for s in S if LEWAT[(p, s)]))
    w()
    w('**Kapasitas, jam, utilitas, shift (K-20, K-22, K-22a).**')
    w()
    w('| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Jam orang | Utilisasi | Shift dibuka | Biaya shift | Operator |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {f(cp["gross"][s])} | {pc(cp["henti"][s])} | {f(cp["avail"][s])} | {f(cp["jm_s"][s])} | {f(cp["jo_s"][s])} | {pc(cp["util"][s])} | {cp["buka"][s]} | {f(cp["bshift"][s])} | {f(cp["hc"][s],0)} |')
    w()
    w(f'Utilisasi penentu = {pc(cp["umax"])}; faktor serap = min(1; {float(cp["umax"]):.6f} ÷ 0,85) = {float(cp["fs"]):.6f}. '
      'Jam mesin per produk: ' + ', '.join(f'{p} {f(cp["jm_p"][p])}' for p in P) + '. Jam orang per produk: ' + ', '.join(f'{p} {f(cp["jo_p"][p])}' for p in P) + '.')
    w()
    w('**Bahan (K-24..K-27).** Pemakaian = basis × resep × (1 + selisih); pembelian = pemakaian + target − stok awal; harga rata-rata tertimbang.')
    w()
    w('| Bahan | Basis | Harga landed | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli (Rp) | Harga rata | Pemakaian (Rp) | Saldo akhir (Rp) |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {BASIS_PAKAI[m]} | {f(b["h"])} | {f(b["use"])} | {f(b["use_n"])} × {f(v("L3.PRD23.HARI_STOK", t, m=m),0)} ÷ {DAYS[t]} = {f(b["target"])} | {f(b["sq"])} | {f(b["beli"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    w('Pemakaian per produk × bahan (sesudah selisih): ' + '; '.join(f'{p}/{m} {f(USE[t][(p, m)])}' for p in P for m in M if USE[t][(p, m)]) + '.')
    w()
    w('**Pool overhead (K-29..K-32).**')
    w()
    w('| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |')
    w('|---|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {f(co["pool"][g])} | {f(co["gerak"].get(g, 0))} | {f(co["var"][g])} | {f(co["tet"][g])} | {f(co["serap"][g])} | {f(co["tet"][g]-co["serap"][g])} |')
    w()
    w(f'Jam mesin semua produk = {f(co["jm_tot"])}; bagian gerak = tarif × jam × indeks inflasi. Beban kapasitas menganggur = {f(co["idle"])}. '
      f'Pool 3 = penyusutan PABRIK aset tetap + aset hak guna = {f(co["peny_pabrik"])}.')
    w()
    w('**Upah langsung (K-33), energi (K-28), biaya produk (K-34, K-35).**')
    w()
    w(f'Biaya SDM LANGSUNG = {f(co["Ltot"])}; upah harian/borongan (bagian 1) = {f(UV[t]["tot"])}; biaya shift = {f(UV[t]["shift"])}; sisa dibagi jam orang = {f(co["sisa_L"])}.')
    w()
    w('| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 | Energi | Overhead pool | Overhead gerak | Biaya produksi | WIP awal | WIP akhir | Biaya selesai | Biaya/unit | HPP | FG akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c_ = CO[t][p]; u = c_['upah']
        w(f'| {p} | {f(c_["bahan"])} | {f(u["b1"])} | {f(u["b2"])} | {f(u["b3"])} | {f(c_["en"]["tot"])} | {f(c_["ovh"]-c_["ogerak"])} | {f(c_["ogerak"])} | {f(c_["biaya"])} | {f(c_["wip0"])} | {f(c_["wip1"])} | {f(c_["sel"])} | ({f(c_["fg0"])} + {f(c_["sel"])}) ÷ ({f(PR[t][p]["awal"])} + {f(PR[t][p]["prod"])}) = {f(c_["cpp"])} | {f(c_["hpp"])} | {f(c_["fg1"])} |')
    w()
    w('**Pendapatan (K-10..K-16).**')
    w()
    w('| Produk | Kanal | Kotor | Potongan | Retur | Neto |'); w('|---|---|---|---|---|---|')
    for p in P:
        for c in C:
            r = REV[t][(p, c)]
            if r['kot']: w(f'| {p} | {c} | {f(r["kot"])} | {f(r["pot"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w()
    w('Afal: ' + '; '.join(f'{p} {f(PR[t][p]["reject"])} × {float(v("L3.PRD23.AFAL_JUAL_PCT", t, p=p))} × {f(v("L3.PRD23.NRV_AFAL", t, p=p),0)} = {f(x["kw"][p])}' for p in P) + '.')
    w()
    w('**Laba rugi (K-100).**')
    w()
    w(f'- Pendapatan bersih = neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))} = **{f(x["pend"])}**')
    w(f'- Beban pokok = HPP produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} = **{f(x["hpp"])}**')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}')
    w(f'- Beban keuangan = bunga ' + ' + '.join(f'{fa} {f(x["pinj0"][fa])} × {pc(v("L1.12.BUNGA_PCT", t, f=fa))} ÷ 12 = {f(x["bunga"][fa])}' for fa in FAS) + f' + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])}; PPh tahun berjalan {f(x["pph_ytd"])}; beban pajak kini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**')
    w()
    w('**SDM (K-51..K-58).**')
    w()
    w('| Kelompok | Dasar upah | Gaji | Upah harian+shift | THR | Bonus | BPJS | Total | Utang gaji | Utang BPJS | Utang THR akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        d = SD[t][k]
        w(f'| {k} | {f(d["dasar"])} | {f(d["gaji"])} | {f(d["harian"])} | {f(d["thr"])} | {f(d["bon"])} | {f(d["bpjs"])} | {f(d["tot"])} | {f(d["ug"])} | {f(d["ub"])} | {f(d["thr_ak"])} |')
    w()
    w('**Pajak dan modal kerja (K-80..K-96).**')
    w()
    w(f'- PPN keluaran = (neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["kw"].values()))}) × 11% = {f(x["ppn_k"])}')
    w(f'- Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + pool 4–10 {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} = {f(x["dasar_lain"])}')
    w(f'- PPN masukan = (bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 95% = {f(x["ppn_m"])}')
    w(f'- Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setoran {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w('- Piutang per kanal = neto × 1,11 × DSO ÷ hari: ' + '; '.join(f'{c} {f(x["neto_c"][c])} → {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C))
    w(f'- Utang bahan {f(x["ub"])}; utang lain {f(x["ul"])}; akrual {f(x["akr"])}; utang gaji {f(x["ug"])}; utang BPJS {f(x["ubp"])}; utang THR {f(x["thr"])}; utang bonus {f(x["bon"])}; imbalan kerja {f(x["imb"])}')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + FG {f(x["pers_j"])} + dibayar di muka {f(x["prepaid"])} = **{f(x["mka"])}**')
    w(f'- Liabilitas modal kerja (PPN dan PPh bertanda) = **{f(x["mkl"])}**')
    w()
    w('**Arus kas dan neraca (K-102, K-103).**')
    w()
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK {f(x["mka"]-x["mka0"])} + kenaikan liabilitas MK {f(x["mkl"]-x["mkl0"])} = **{f(x["op"])}**')
    w(f'- Investasi = hasil pelepasan {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**')
    w(f'- Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["divd"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kmin"])}; revolver {f(x["rv"])}; pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (cek metode langsung: {f(x["kas_langsung"])})')
    w(f'- Aset tetap: harga {f(x["fa_h"])}, akumulasi {f(x["fa_ak"])}, AdP {f(x["adp"])}; aset hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}; pinjaman ' + ', '.join(f'{fa} {f(x["pinj"][fa])}' for fa in FAS))
    w(f'- Jumlah aset **{f(x["aset"])}** = liabilitas {f(x["liab"])} + ekuitas {f(x["ek"])} (modal {f(x["modal"])} + saldo laba {f(x["sl0"])} + {f(x["lb"])} − dividen {f(x["divd"])} = {f(x["sl"])})')
w()
w('## 4. Pemeriksaan')
w()
for c in CHECK:
    w(f'- {c["t"]}: aset − liabilitas − ekuitas = {f(c["neraca"])}; kas tak langsung − langsung = {f(c["kas_langsung"])}; kas awal + arus − kas akhir = {f(c["kas_arus"])}; pool − alokasi − menganggur = {f(c["pool"])}; upah langsung terbagi − biaya SDM LANGSUNG = {f(c["upah"])}')
# revisi 11: akun TB BIAYA_DISERAP (nilai dan kontrol ditulis tulis.py ke tb11.json)
import json
TB11 = json.load(open('/home/claude/skenario_prd23/kunci/tb11.json'))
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
      f'HPP {f(F(q["hpp"]))} = bahan dipakai {f(F(q["bahan"]))} + diserap {f(F(-q["saldo"]))} − kenaikan BDP dan barang jadi {f(F(q["dpers"]))}.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
