# Bangkitkan KUNCI.md PRD-61 dari hitung.py.
_src = open('/home/claude/skenario_prd61/kunci/hitung.py', encoding='utf-8').read().replace("if __name__ == '__main__':", 'if False:')
exec(_src)

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def r0(x): return f(x, 0)
def pc(x): return f"{float(F(x)) * 100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-61: pabrik perakitan kendaraan bermotor rekaan (unit rakitan dan suku cadang purna jual)')
w()
w('Disusun dari `KONTRAK.md`, `PRD-61/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola lapis umum disalin dari hitung tangan PRD-03 lalu '
  'disesuaikan butir demi butir dengan kebijakan PRD-61 (terutama yang bertanda †). Tidak ada registry, rumus, paket, folder `tertutup/`, mesin, '
  'atau keluaran mesin yang dibaca.')
w()
w('Hitungan memakai pecahan penuh (K-01); angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal) dan hanya `kunci.csv` dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd61/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik perakitan kendaraan rekaan merakit satu model **unit rakitan** dari set komponen lokal, kit terurai impor (harga USD termasuk bea masuk 10%), '
  'dan cat, melalui tiga pusat kerja berurutan: press dan las (2 lini), cat, serta rakit dan uji akhir (titik sempit). Pabrik juga menjual kembali '
  '**suku cadang purna jual** yang dibeli jadi, tanpa melewati pusat kerja. Unit rakitan dijual ke dealer resmi dan penjualan armada; suku cadang hanya ke dealer resmi. '
  'Penjualan dipotong insentif dealer, ada retur kecil dari dealer, garansi dan kampanye recall, serta PPnBM 15% atas unit rakitan yang dipungut dari pembeli.')
w()
w('Horizon Januari sampai Maret 2027, semua BP. Volume naik dari Januari ke Maret sehingga rakit dan uji akhir melewati jam shift dasar mulai Februari '
  'dan satu shift cadangan dibuka (biaya melompat Rp191,7 jt per bulan). Harga daftar unit ke dealer naik di Maret, insentif dealer turun dari 5% ke 4% mulai Februari. '
  'Perkakas dan cetakan model baru dibangun Januari dan Februari, siap pakai Maret. Gudang suku cadang disewa mulai Februari (PSAK 116). THR dibayar Maret; dividen Rp8 miliar di Maret. '
  'Semua input skenario kosong; tidak ada utang atau kas valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |')
w('|---|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {r0(DAYS[t]-HK[t])} | {r0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} | {r0(KURS[t])} |')
w()
w('### Penjualan (K-10..K-16b)')
w('| Produk | Kanal | Volume Jan / Feb / Mar | Harga daftar Jan / Feb / Mar | Insentif Jan / Feb / Mar | Retur |')
w('|---|---|---|---|---|---|')
for p in P:
    for c in C:
        w(f'| {p} | {c} | {" / ".join(r0(VOL[t][(p,c)]) for t in T)} | {" / ".join(r0(HRG[t][(p,c)]) for t in T)} | '
          f'{" / ".join(pc(INS[t][(p,c)]) for t in T)} | {pc(RET[(p,c)])} |')
w()
w(f'Hari insentif terutang: unit rakitan {r0(HARI_INS[UR])}, suku cadang {r0(HARI_INS[SC])}; hari retur terutang 30 untuk keduanya. '
  f'Porsi barang retur dapat dipulihkan: {pc(HAK_PCT[UR])} / {pc(HAK_PCT[SC])}. PPnBM unit rakitan {pc(PPNBM[UR])}, hari setor 30. '
  f'Provisi garansi + recall per unit: unit rakitan {r0(GAR_UNIT[UR])}, suku cadang {r0(GAR_UNIT[SC])}; pemakaian {pc(GAR_PAKAI[UR])} / {pc(GAR_PAKAI[SC])} dari saldo awal bulan. '
  f'DSO dealer {r0(DSO[DR])} hari, armada {r0(DSO[PA])} hari; cadangan piutang 0,5% / 1%. Kirim armada Rp1,2 jt/unit, komisi armada 0,5%, promosi dasar Rp900 jt, '
  'listing dealer Rp400/300/500 jt.')
w()
w('### Produksi (K-20..K-23)')
w('| Stasiun | Lini | Shift | Jam/shift | Henti | Jam mesin/unit masuk | Jam orang/unit masuk | Reject | Energi/unit keluar | Basis upah |')
w('|---|---|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {r0(LINI[s])} | {r0(SHIFT[s])} | {f(JSH[s],1)} | {pc(HENTI[s])} | {f(JMU[(UR,s)],1)} | {f(JOU[(UR,s)],0)} | {pc(REJ[(UR,s)])} | {r0(EN_U[(UR,s)])} | {BASIS_UPAH[s] or "(kosong)"} |')
w()
w('Suku cadang tidak lewat stasiun mana pun (`YA` di ketiga stasiun). Shift cadangan rakit dan uji akhir 1, biaya Rp180 jt × indeks upah. Kapasitas normal 85%. '
  'Tarif jam harian Rp30.000 × indeks upah (hanya stasiun cat). Hari stok jadi 10 / 45; penghapusan suku cadang 0,2% per bulan dari stok awal; hari WIP unit rakitan 3.')
w()
w('### Bahan (K-24..K-27a)')
w('| Bahan | Resep | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Porsi usang | Stok awal | Saldo awal |')
w('|---|---|---|---|---|---|---|---|')
for m in M:
    rs = sum(RESEP[(p, m)] for p in P)
    w(f'| {m} | {f(rs,0)} | {pc(SELISIH[m])} | {" / ".join(r0(BH[t][m]["h"]) for t in T)} | {r0(DIOB[m])} | {pc(USANG_B[m])} | {r0(BH[T[0]][m]["sq"])} | {r0(BH[T[0]][m]["sv"])} |')
w()
w('Rework unit rakitan 1% mengurangi pemakaian semua bahan unit rakitan. Kit = 7.500 USD × 1,10 = 8.250 USD × kurs bulan itu.')
w()
w('### Overhead, SDM, lapis umum')
w('Pool dasar (Rp/bulan, × indeks inflasi): listrik 350 jt, air 60 jt, pemeliharaan mesin 250 jt, pemeliharaan bangunan 80 jt, rumah tangga 60 jt, mutu 300 jt, asuransi 120 jt. '
  'Tarif per jam mesin: listrik 150.000, air 20.000, pemeliharaan mesin 80.000 (× indeks inflasi). Porsi variabel: listrik 40%, air 30%, pemeliharaan mesin 30%. '
  'Luas: unit rakitan 18.000, suku cadang 3.000.')
w()
w('| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur |')
w('|---|---|---|---|---|')
for k in K: w(f'| {k} | {r0(HC[k])} | {r0(GP[k])} | {r0(TJ[k])} | {pc(LEMBUR[k])} |')
w()
w('BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). THR bulan 3, bonus bulan 12, faktor 1. Hari gaji 5, BPJS 10, akrual 5. '
  'Imbalan kerja Rp40 jt/bulan. Beban umum dasar: sewa kantor 60 jt, jasa profesional 120 jt, ATK 15 jt. DPO bahan 40, DPO lain 25. PPN 11%, porsi masukan 95%. '
  'PPh 22%, koreksi Rp25 jt/bulan, PPh 25 Rp900 jt/bulan. Pendapatan bunga Rp15 jt/bulan. Kredit investasi 9,5% (cair Jan 5 miliar, angsuran 800 jt/bulan); '
  'rekening koran 11,5% plafon 40 miliar, kas minimum 10 miliar. Sewa gudang Rp120 jt/bulan di muka, 36 bulan, diskonto 11%. Dibayar di muka Rp1,44 miliar Januari, 12 bulan.')
w()
w('Aset tetap: ' + '; '.join(f'{a} ({AS[a]["tuj"]}, harga {r0(AS[a]["h0"])}, akum {r0(AS[a]["ak0"])}, umur {r0(AS[a]["umur"])}, sisa {r0(AS[a]["sisa"])})' for a in A) + '. '
  'Perkakas model baru: belanja 4 miliar (Jan) dan 3 miliar (Feb), siap pakai Maret.')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    D = DAYS[t]; cap = CAP[t]; c_ = CO[t]['_']; x = R[t]; I = IINF[t]
    w()
    w(f'### {NB[t]} 2027 ({t}; {D} hari kalender, {r0(HK[t])} hari kerja)')
    w()
    w('**Rencana barang jadi dan alur unit (K-23, K-21a)**')
    for p in P:
        r_ = PR[t][p]
        w(f'- {p}: target = jual bulan berikut {r0(JUAL[nxt(i)][p])} × {r0(DIOJ[p])} ÷ {D} = {f(r_["target"],4)}; dihapus = {f(r_["awal"],4)} × {pc(HAPUS_PCT[p])} = {f(r_["hapus"],4)}; '
          f'produksi = {r0(r_["jual"])} + {f(r_["target"],4)} + {f(r_["hapus"],4)} − {f(r_["awal"],4)} = **{f(r_["prod"],4)}**; stok akhir {f(r_["akhir"],4)}; '
          f'input produksi = {f(r_["prod"],4)} ÷ {f(r_["fh"][S[0]],6)} = {f(r_["inp"],4)}; unit masuk ' + ', '.join(f'{s} {f(r_["uin"][s],4)}' for s in S) + '.')
    w()
    w('**Kapasitas dan shift (K-20, K-22, K-22a, K-31)**')
    for s in S:
        w(f'- {s}: jam tersedia {r0(HK[t])} × {r0(SHIFT[s])} × {f(JSH[s],1)} × {r0(LINI[s])} × (1 − {pc(HENTI[s])}) = {f(cap["avail"][s])}; jam mesin {f(cap["jm_s"][s],4)}; '
          f'utilisasi {f(cap["util"][s],6)}; kekurangan {f(cap["kurang"][s],4)} ÷ jam satu shift {f(cap["satu"][s])} → shift dibuka {cap["shift"][s]}, biaya {r0(cap["bshift"][s])}.')
    w(f'- Utilisasi penentu {f(cap["umax"],6)}; faktor serap = min(1; {f(cap["umax"],6)} ÷ 0,85) = {f(cap["fs"],6)}.')
    w()
    w('**Bahan (K-25..K-27a)**')
    for m in M:
        b = BH[t][m]
        w(f'- {m}: pakai {f(b["use"],4)}; target {f(b["use_n"],4)} × {r0(DIOB[m])} ÷ {D} = {f(b["target"],4)}; beli = {f(b["use"],4)} + {f(b["target"],4)} − {f(b["sq"],4)} = {f(b["beli"],4)} '
          f'× {f(b["h"])} = {f(b["beli_rp"])}; rata-rata = ({f(b["sv"])} + {f(b["beli_rp"])}) ÷ ({f(b["sq"],4)} + {f(b["beli"],4)}) = {f(b["avg"],4)}; '
          f'saldo akhir {f(b["ev"])}; cadangan usang {f(b["ev"])} × {pc(USANG_B[m])} = {f(b["cad"])}.')
    w()
    w('**SDM (K-51..K-58)**')
    for k in K:
        sd = SD[t][k]
        w(f'- {k}: dasar {f(sd["dasar"])}; gaji {f(sd["gaji"])}; harian+shift {f(sd["harian"])}; THR {f(sd["thr"])}; bonus {f(sd["bon"])}; BPJS {f(sd["bpjs"])}; '
          f'jumlah {f(sd["tot"])}; utang gaji {f(sd["ug"])}; utang BPJS {f(sd["ub"])}; THR dibayar {f(sd["thr_bayar"])}, saldo THR {f(sd["thr_ak"])}.')
    w(f'- Upah variabel (cat: jam orang {f(cap["jo_s"]["cat"],4)} × 30.000 × {float(IUPAH[t]):.3f}) = {f(sum(UPAH_VAR[t].values()))}; biaya shift {f(sum(cap["bshift"].values()))}.')
    w()
    w('**Pool overhead (K-29..K-32)**')
    w('| Pool | Nilai (dasar) | Bagian kegiatan | Variabel | Tetap | Tetap terserap | Ke unit rakitan | Ke suku cadang |')
    w('|---|---|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {f(c_["pool"][g])} | {f(c_["keg"][g])} | {f(c_["var"][g])} | {f(c_["tet"][g])} | {f(c_["serap"][g])} | {f(CO[t][UR]["alok"][g])} | {f(CO[t][SC]["alok"][g])} |')
    w(f'- Jumlah jam mesin {f(c_["jm_tot"],4)}; bagian kegiatan seluruhnya ke unit rakitan {f(CO[t][UR]["kegp"])}. Beban kapasitas menganggur {f(c_["idle"])}.')
    w()
    w('**Biaya produk (K-33..K-35a)**')
    for p in P:
        co = CO[t][p]; r_ = PR[t][p]
        w(f'- {p}: bahan {f(co["bahan"])} + upah {f(co["upah"]["tot"])} (var {f(co["upah"]["var"])}, shift {f(co["upah"]["shift"])}, sisa {f(co["upah"]["sisa"])}) + energi {f(co["en"])} '
          f'+ overhead {f(co["ovh"])} = biaya produksi {f(co["biaya"])}; WIP {f(co["wip0"])} → {f(co["wip1"])}; selesai {f(co["sel"])}; '
          f'biaya/unit = ({f(co["fg0"])} + {f(co["sel"])}) ÷ ({f(r_["awal"],4)} + {f(r_["prod"],4)}) = {f(co["cpp"],4)}; beban pokok {r0(r_["jual"])} × = {f(co["hpp"])}; '
          f'afkir {f(co["afk"])}; saldo jadi {f(co["fg1"])}; cadangan usang {f(co["cadj"])}.')
    w(f'- Beban usang = (cad. bahan {f(c_["cadb"])} − {f(c_["cadb0"])}) + Δcad. jadi = {f(c_["usang"])}.')
    w()
    w('**Pos engine penjualan (K-13a, K-13b, K-16a, K-16b)**')
    for p in P:
        e = EN[t][p]
        w(f'- {p}: insentif {f(e["ins"])} × {r0(HARI_INS[p])} ÷ {D} = liab. insentif {f(e["liab_d"])}; retur {f(e["ret"])} × 30 ÷ {D} = liab. retur {f(e["liab_r"])}; tagihan bruto {f(e["bruto"])}; '
          f'unit retur {f(e["uret"],4)} → aset hak {f(e["hak"])} (beban {f(e["bhak"])}); garansi {f(e["gar0"])} + {f(e["bgar"])} − pakai {f(e["pakai"])} = {f(e["gar"])}; '
          f'PPnBM {f(e["png"])} → utang {f(e["utang_pb"])}, piutang {f(e["piut_pb"])}.')
    w()
    w('**Laba rugi (K-100)**')
    w(f'- Pendapatan neto: ' + ', '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + f' → **{f(x["pend"])}**.')
    w(f'- Beban pokok = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + afkir {f(x["afk"])} + garansi {f(x["bgar"])} + hak kembali {f(x["bhak"])} + usang {f(x["usang"])} = **{f(x["hpp"])}**.')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + '
      f'penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**.')
    w(f'- Beban umum = GA {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(IMBAL[t])} + amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])} (aset tetap {f(sum(FA[t][a]["peny"] for a in A))} + hak guna {f(LS[t]["peny"])}); EBITDA {f(x["ebitda"])}.')
    w(f'- Beban keuangan = bunga KI {f(x["ki0"])} × 9,5% ÷ 12 = {f(x["bunga_ki"])} + bunga rekening koran {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(PDPT_BUNGA[t])} = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])} × 22% = PPh YTD {f(x["pph_ytd"])}; beban bulan ini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**.')
    w()
    w('**Pajak dan modal kerja (K-80..K-96)**')
    w(f'- PPN keluaran {f(x["ppn_k"])}; dasar non-bahan = GA {f(x["ga_tot"])} + pool 4–10 {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} = {f(x["dasar_lain"])}; '
      f'PPN masukan = (bahan {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 95% = {f(x["ppn_m"])}; setoran {f(x["setor"])}; saldo PPN {f(x["ppn_awal"])} → **{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(PPH25[t])} = **{f(x["pph_akhir"])}**.')
    w(f'- Piutang: ' + ', '.join(f'{c} {f(x["piut"][c])} (cad. {f(x["ckpn"][c])})' for c in C) + f'; utang bahan {f(x["ub"])}; utang lain {f(x["ul"])}; akrual {f(x["akr"])}.')
    w(f'- Persediaan neto = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} − cadangan {f(x["cadb"] + x["cadj"])} = {f(x["pers"])}; aset operasi lain engine {f(x["aol"])}; liabilitas operasi lain engine {f(x["lol"])}.')
    w(f'- Aset modal kerja **{f(x["mka"])}** (bulan lalu {f(x["mka0"])}); liabilitas modal kerja **{f(x["mkl"])}** (bulan lalu {f(x["mkl0"])}).')
    w()
    w('**Arus kas dan neraca (K-102, K-103)**')
    w(f'- Operasi = {f(x["lb"])} + {f(x["peny_tot"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**; investasi = −capex {f(x["capex"])} = **{f(x["inv"])}**; '
      f'pendanaan sebelum rekening koran = cair {f(CAIR[t])} − angsuran {f(ANGS[t])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(DIVIDEN[t])} = **{f(x["fin0"])}**; '
      f'kas sebelum rekening koran {f(x["kas_pre"])} (minimum 10 miliar) → penarikan (pelunasan) {f(x["rv"])}; kas akhir **{f(x["kas"])}**.')
    w(f'- Aset = kas {f(x["kas"])} + MK {f(x["mka"])} + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**; '
      f'liabilitas = MK {f(x["mkl"])} + pinjaman {f(x["ki"] + x["rk"])} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**; ekuitas = {f(x["modal"])} + saldo laba {f(x["sl"])} = **{f(x["ek"])}**.')
w()
w('## 4. Pemeriksaan')
w()
w('| Pemeriksaan | Selisih |')
w('|---|---|')
for k_, x in CHECK.items(): w(f'| {k_} | {f(x, 6)} |')
w()
w('## 5. Akun TB revisi 11')
w()
w('BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.2). Tanpa bahan dan tanpa beban kapasitas menganggur.')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |')
w('|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    a_ = sum(CO[t][p]['upah']['tot'] for p in P); b_ = sum(CO[t][p]['en'] for p in P); d_ = sum(CO[t][p]['ovh'] for p in P)
    _kum -= a_ + b_ + d_
    w(f'| {t} | {f(a_)} | {f(b_)} | {f(d_)} | {f(a_ + b_ + d_)} | {f(_kum)} |')
w()
w('KAPITALISASI_BIAYA nol di paket ini dan tidak ditulis di `kunci.csv`.')
w()
w('Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
