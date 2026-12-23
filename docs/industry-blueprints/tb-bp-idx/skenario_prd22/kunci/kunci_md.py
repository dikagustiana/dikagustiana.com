# Membangkitkan KUNCI.md PRD-22 dari hitung.py (penyusun kunci).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hitung import *  # noqa

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def f0(x): return f(x, 0)
def pc(x): return f"{float(F(x))*100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-22: skenario rekaan pabrik komponen otomotif (komponen logam, ban baru, ban vulkanisir)')
w()
w('Disusun dari `KEBIJAKAN.md` PRD-22, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, paket, atau keluaran mesin yang dibaca. '
  'Hitungan pendamping: `/home/claude/skenario_prd22/kunci/hitung.py` (pecahan penuh); `tulis.py` menulis `kunci.csv` dan `kunci_rinci.csv`.')
w()
w('Angka ditampilkan 2 desimal (titik ribuan, koma desimal). Presisi penuh dipakai di semua langkah (K-01); hanya angka akhir di `kunci.csv` '
  'yang dibulatkan ke rupiah dan `kunci_rinci.csv` ke 6 desimal.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik komponen otomotif rekaan dengan enam stasiun berurutan: mixing compound, komponen dan building, curing, stamping dan machining, '
  'pelapisan, inspeksi dan kemas. Tiga produk: **komponen logam** (stamping → pelapisan → inspeksi; dijual ke OEM, aftermarket, ekspor), '
  '**ban baru** (mixing → building → curing → inspeksi; empat kanal), dan **ban vulkanisir** (rute ban, tanpa reject di mixing; aftermarket dan daring). '
  'Harga jual tidak diisi langsung: premi konversi ditambah porsi biaya bahan standar bulan itu (K-10a), sehingga harga ban naik di Februari saat harga '
  'karet naik dan komponen logam naik di Maret saat harga baja naik. Jasa subkon (perlakuan panas komponen logam) diperlakukan sebagai bahan. '
  'Curing adalah titik sempit: utilisasi naik dari Januari ke Maret, dan pada Maret satu shift cadangan curing dibuka (biaya shift melompat). '
  'Upah naik 6% di Januari, inflasi 0,4% per bulan. Press curing baru dibangun Januari–Februari dan siap pakai Februari; gudang barang jadi disewa '
  'mulai Februari (PSAK 116); kendaraan distribusi dijual Maret dengan laba; THR dibayar Maret; dividen Rp600 jt di Maret sehingga rekening koran ditarik. '
  'Skenario dasar: semua input SKEN_* kosong, tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f0(DAYS[t]-HK[t])} | {f0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('### Penjualan (K-10..K-16)')
w('| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |')
w('|---|---|---|---|---|---|')
for p in P:
    for c in C:
        vs = [VOLJ[t][(p, c)] for t in T]
        if any(vs):
            w(f'| {p} | {c} | {" / ".join(f0(x) for x in vs)} | {pc(v("L3.PRD22.DISKON_KANAL", c=c))} | {pc(v("L2.E2.KLAIM_PCT", p=p, c=c))} | {pc(v("L3.PRD22.RETUR_KANAL", p=p, c=c))} |')
w()
w('| Produk | Premi konversi | Porsi diteruskan | Afal terjual | Harga bersih afal | Hari stok jadi | Hari BDP | Rework | Luas m² |')
w('|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f0(v("L3.PRD22.HARGA_KONVERSI", p=p))} | {pc(v("L3.PRD22.PASS_THROUGH", p=p))} | {pc(v("L3.PRD22.AFAL_JUAL_PCT", p=p))} | '
      f'{f0(v("L3.PRD22.NRV_AFAL", p=p))} | {f0(v("L3.PRD22.HARI_FG", p=p))} | {f0(v("L3.PRD22.HARI_BDP", p=p))} | {pc(v("L3.PRD22.REWORK_L3", p=p))} | {f0(v("L2.E2.LUAS_PRODUK", p=p))} |')
w()
w('Kanal: ' + '; '.join(f'{c}: kena PPN {pc(v("L1.13.PORSI_KENA_PPN", c=c))}, DSO {f0(v("L1.14.DSO", c=c))} hari, cadangan {pc(v("L1.14.CKPN_PCT", c=c))}, '
                        f'kirim Rp{f0(v("L1.8.KIRIM_UNIT", c=c))}/pcs, komisi {pc(v("L1.8.KOMISI_PCT", c=c))}, listing Rp{f0(v("L1.8.LISTING", c=c))}' for c in C) + '.')
w(f'Promosi dasar Rp{f0(v("L1.8.PROMOSI_DASAR"))} × indeks inflasi. PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}.')
w()
w('### Stasiun (K-20..K-22a, K-33)')
w('| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah | Tarif borongan | Shift cadangan | Biaya/shift dasar |')
w('|---|---|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {f0(v("L3.PRD22.LINI_L3", s=s))} | {f0(v("L3.PRD22.SHIFT_L3", s=s))} | {f0(v("L3.PRD22.JAM_SHIFT_L3", s=s))} | {pc(v("L3.PRD22.HENTI_LAIN_PCT", s=s))} | '
      f'{float(v("L3.PRD22.SETUP_JAM", s=s))} × {f0(v("L3.PRD22.SETUP_KALI", s=s))} | {BASISU[s]} | {f0(v("L3.PRD22.TARIF_BORONG_L3", s=s))} | '
      f'{f0(v("L2.E2.SHIFT_CADANGAN", s=s))} | {f0(v("L2.E2.BIAYA_SHIFT_DASAR", s=s))} |')
w()
w(f'Tarif jam harian Rp{f0(v("L1.9.TARIF_JAM_HARIAN"))} (dasar Des 2026). Utilisasi normal {pc(v("L3.PRD22.UTIL_NORMAL"))}.')
w()
w('| Produk | Stasiun | Lewat? | Reject | Jam mesin/unit masuk | Jam orang/unit masuk |')
w('|---|---|---|---|---|---|')
for p in P:
    for s in S:
        w(f'| {p} | {s} | {"ya" if LEWAT[(p, s)] else "tidak"} | {pc(REJ[(p, s)])} | {float(JM[(p, s)])} | {float(JO[(p, s)])} |')
w()
w('### Bahan (K-24..K-27)')
w('| Bahan | Kelompok | Basis pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {KELB[m]} | {BASISM[m]} | {" / ".join(f0(LAND[t][m]["po"]) for t in T)} | {pc(LAND[T[0]][m]["lot"])} | {f0(LAND[T[0]][m]["ang"])} | '
      f'{pc(LAND[T[0]][m]["susut"])} | {f0(v("L3.PRD22.HARI_STOK", m=m))} | {pc(v("L3.PRD22.SELISIH_PAKAI_STD", m=m))} | {f0(sa("L2.E2.STOK_UNIT", m=m))} | {f0(sa("L2.E2.SALDO_BAHAN", m=m))} |')
w()
w('Resep per pcs: ' + '; '.join(f'{p}: ' + ', '.join(f'{m} {float(RES[(p, m)])}' for m in M if RES[(p, m)]) for p in P) + '.')
w()
w('Energi per unit keluar: ' + '; '.join(f'{p} @ {s} {j} {float(v("L3.PRD22.ENERGI_STD", p=p, s=s, j=j))}' for p in P for s in S for j in J
                                         if v('L3.PRD22.ENERGI_STD', p=p, s=s, j=j)) +
  '. Harga energi dasar: ' + ', '.join(f'{j} Rp{f0(v("L3.PRD22.HARGA_ENERGI_L3", j=j))}' for j in J) + ' (× indeks inflasi).')
w()
w('### Overhead pabrik (K-29..K-32)')
w('Pool dasar per bulan (× indeks inflasi): ' + ', '.join(f'{g} Rp{f0(v(i_))}' for g, i_ in POOL_DASAR_ID.items()) +
  '. Tarif mengikuti kegiatan per jam mesin: ' + ', '.join(f'{g} Rp{f0(v(i_))}' for g, i_ in POOL_TARIF_ID.items()) +
  '. Porsi variabel: ' + ', '.join(f'{g} {pc(v("L3.PRD22.POOL_VAR_L3", g=g))}' for g in G if v('L3.PRD22.POOL_VAR_L3', g=g)) + '.')
w()
w('### SDM (K-50..K-58)')
w('| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |')
w('|---|---|---|---|---|---|---|---|')
for k in K:
    w(f'| {k} | {f0(v("L1.9.HC_DASAR", k=k))} | {f0(v("L1.9.GAJI_POKOK", k=k))} | {f0(v("L1.9.TUNJANGAN", k=k))} | {pc(v("L1.9.LEMBUR_PCT", k=k))} | '
      f'{f0(O["gaji"][k])} | {f0(O["bpjs"][k])} | {f0(O["thr"][k])} |')
w()
w(f'THR dan bonus 1× dasar upah, dibayar bulan {f0(v("L1.9.BULAN_THR"))} dan {f0(v("L1.9.BULAN_BONUS"))}. BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, '
  f'JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). Gaji belum dibayar 5 hari, BPJS 10 hari. Imbalan kerja Rp12 jt/bulan; pesangon Rp15 jt di Februari.')
w()
w('### Aset, sewa, pendanaan, pajak')
for a in A:
    d0 = FA[T[0]][a]
    w(f'- {a} ({d0["tuj"]}): harga awal Rp{f0(d0["h_awal"])}, akumulasi Rp{f0(d0["ak_awal"])}, umur {f0(d0["umur"])} bulan, nilai sisa Rp{f0(d0["sisa"])}'
      + (f', perolehan {txt("L1.11.TGL", a=a)}' if txt('L1.11.TGL', a=a) else '') + '.')
w('- Capex press curing baru Rp700 jt (Jan) + Rp300 jt (Feb), siap pakai Feb. Kendaraan distribusi dijual Maret Rp300 jt.')
w(f'- Sewa gudang barang jadi: Rp20 jt/bulan di muka, 24 bulan, diskonto 12%/tahun, mulai Februari. PV = {f(LS[T[1]][L_[0]]["PV"])}.')
w('- Biaya dibayar di muka: saldo awal Rp20 jt (diamortisasi ÷ 12), pembayaran Rp36 jt Januari (12 bulan).')
w('- Kredit investasi Rp3.000 jt, cair Rp600 jt Januari, angsuran Rp50 jt/bulan, bunga 11%. Rekening koran plafon Rp3.000 jt, 14%, kas minimum Rp800 jt.')
w('- PPh badan 22%, koreksi fiskal Rp5 jt/bulan, PPh 25 Rp25 jt/bulan. Pendapatan bunga Rp0,8 jt/bulan; lain-lain Rp2,5 jt di Februari; dividen Rp600 jt Maret.')
w('- Beban umum dasar (keuangan dan umum): sewa kantor Rp15 jt, jasa profesional Rp25 jt, ATK Rp3 jt (× indeks inflasi). Hari akrual 5, DPO bahan 30, DPO lain 20.')
w()
w('### Neraca pembuka 31 Des 2026')
w(f'Kas {f0(O["kas"])}; aset modal kerja {f0(O["mka"])}; aset tetap neto {f0(O["fa_nb"])}; jumlah aset {f0(O["aset"])}. '
  f'Liabilitas modal kerja {f0(O["mkl"])} (termasuk saldo PPN {f0(O["ppn"])}); pinjaman {f0(sum(O["pinj"].values()))}; jumlah liabilitas {f0(O["liab"])}. '
  f'Ekuitas {f0(O["ek"])} (modal {f0(O["modal"])}, saldo laba {f0(O["sl"])}). Selisih neraca {f0(O["aset"]-O["liab"]-O["ek"])}; jumlah tb_awal {f0(sum(TB0.values()))}.')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; co = CO[t]; c_ = co['_']; D = DAYS[t]; I = IINF[t]
    w()
    w(f'### {NB[t]} 2027 ({t}; {D} hari, hari kerja {f0(HK[t])}; indeks inflasi {float(I):.9f}, indeks upah {float(IUPAH[t]):.4f})')
    w()
    w('**Harga bahan (K-26) dan harga jual (K-10a)**')
    for m in M:
        l_ = LAND[t][m]
        w(f'- {m}: ({f0(l_["po"])} × (1 − {float(l_["lot"])}) + {f0(l_["ang"])}) ÷ (1 − {float(l_["susut"])}) = {f(HB[t][m])}')
    for p in P:
        h = HARGA[t][p]
        w(f'- harga {p} = {f0(h["prem"])} + {float(h["pas"])} × biaya bahan standar ' +
          ' + '.join(f'{float(RES[(p, m)])}×{f(HB[t][m])}' for m in M if RES[(p, m)]) + f' (= {f(h["std"])}) = **{f(h["bp"])}**')
    w()
    w('**Rencana barang jadi (K-23) dan alur unit (K-21a)**')
    for p in P:
        r = PR[t][p]
        w(f'- {p}: jual {f0(r["jual"])}; target stok = jual bulan berikut {f0(JUALP[nxt(i)][p])} × {f0(r["hari"])} ÷ {D} = {f(r["target"])}; '
          f'produksi = {f0(r["jual"])} + {f(r["target"])} − stok awal {f(r["awal"])} = **{f(r["prod"])}**; stok akhir {f(r["akhir"])}.')
        w('  - unit masuk/keluar: ' + '; '.join(f'{s} {f(r["uin"][s])}/{f(r["uout"][s])}' for s in S if LEWAT[(p, s)]) +
          f'. Input produksi = {f(r["prod"])} ÷ Π(1 − reject) = **{f(r["inp"])}**; reject total {f(r["reject"])}.')
    w()
    w('**Kapasitas, utilisasi, shift (K-20, K-22, K-22a)**')
    w('| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Kurang | Shift dibuka | Biaya shift |')
    w('|---|---|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {f(cap["kotor"][s])} | {float(cap["henti"][s]):.6f} | {f(cap["avail"][s])} | {f(cap["jm_s"][s])} | {float(cap["util"][s]):.6f} | '
          f'{f(cap["kurang"][s])} | {f0(cap["shift"][s])} | {f(cap["bshift"][s])} |')
    w(f'Utilisasi penentu {float(cap["umax"]):.6f} ({cap["penentu"]}); faktor serap = min(1; {float(cap["umax"]):.6f} ÷ {float(cap["kapn"])}) = **{float(cap["fs"]):.6f}**. '
      'Jam mesin per produk: ' + ', '.join(f'{p} {f(cap["jm_p"][p])}' for p in P) + '; jam orang per produk: ' + ', '.join(f'{p} {f(cap["jo_p"][p])}' for p in P) + '.')
    w()
    w('**Bahan (K-25, K-27)**')
    w('| Bahan | Stok awal | Pemakaian | Target akhir | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["sq"])} | {f(b["use"])} | {f(b["target"])} | {f(b["beli"])} | {f(b["beli_rp"])} | {f(b["avg"])} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w('Pemakaian per produk: MASUK = input produksi × resep × (1 − rework) × (1 + selisih); PROSES = unit keluar pelapisan × resep × (1 + selisih); '
      'BAGUS = produksi × resep × (1 + selisih).')
    w()
    w('**SDM (K-51..K-58)**')
    w('| Kelompok | Dasar upah | Gaji | Upah harian/borongan + shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["upahvar"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | '
          f'{f(s_["ug"])} | {f(s_["ub"])} | {f(s_["thr_bayar"])} |')
    w()
    w('**Overhead (K-29..K-32)**')
    w(f'Pool 3 = penyusutan aset PABRIK {f(c_["peny_pabrik_fa"])} + penyusutan hak guna gudang {f(c_["peny_pabrik_rou"])}. '
      f'Bagian mengikuti kegiatan = tarif × jam mesin total {f(c_["jm_tot"])} × indeks: ' + ', '.join(f'{g} {f(c_["gerak"][g])}' for g in POOL_TARIF_ID) + '.')
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |')
    w('|---|---|---|---|---|---|')
    for g in G:
        w(f'| {g} | {f(c_["pool"][g])} | {f(c_["var"][g])} | {f(c_["tet"][g])} | {f(c_["serap"][g])} | {f(c_["tet"][g]-c_["serap"][g])} |')
    w(f'Beban kapasitas menganggur = **{f(c_["idle"])}**.')
    w()
    w('**Biaya produk (K-28, K-33..K-35)**')
    w(f'Upah langsung: total SDM LANGSUNG {f(c_["total_L"])}; sisa bulanan (gaji, THR, bonus, BPJS) {f(c_["sisa"])} dibagi menurut jam orang (total {f(c_["jo_tot"])}).')
    w('| Produk | Bahan | Upah var. | Shift | Upah sisa | Energi | OH alokasi | OH kegiatan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/unit | HPP | Saldo jadi |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        q = co[p]; u = q['upah']
        w(f'| {p} | {f(q["bahan"])} | {f(u["b1"])} | {f(u["b2"])} | {f(u["b3"])} | {f(q["en"]["tot"])} | {f(q["ovh_alok"])} | {f(q["ovh_gerak"])} | '
          f'{f(q["biaya"])} | {f(q["wip1"])} | {f(q["sel"])} | {f(q["cpp"])} | {f(q["hpp"])} | {f(q["fg1"])} |')
    w('WIP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya produksi + WIP awal − WIP akhir; '
      'biaya/unit = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.')
    w()
    w('**Laba rugi**')
    kot = sum(r['kot'] for r in x['rev'].values()); pot = sum(r['pot'] for r in x['rev'].values())
    kl = sum(r['kl'] for r in x['rev'].values()); ret = sum(r['ret'] for r in x['rev'].values())
    w(f'- Pendapatan: kotor {f(kot)} − potongan {f(pot)} − klaim {f(kl)} − retur {f(ret)} + afal {f(sum(x["afal"].values()))} '
      f'(' + ', '.join(f'{p} {f(PR[t][p]["reject"])}×{float(v("L3.PRD22.AFAL_JUAL_PCT", p=p))}×{f0(v("L3.PRD22.NRV_AFAL", p=p))}' for p in P) + f') = **{f(x["pend"])}**')
    w(f'- HPP = beban pokok produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} = **{f(x["hpp"])}**; laba kotor {f(x["pend"]-x["hpp"])}')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} '
      f'+ penyusutan JUAL {f(x["peny_jual"])} + beban kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban umum tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan kerja {f(x["imbal"])} '
      f'+ amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(x["lain_in"])} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; '
      f'penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}')
    w(f'- Beban keuangan = bunga ' + ' + '.join(f'{fa} {f(x["pinj0"][fa])}×{float(v("L1.12.BUNGA_PCT", f=fa))}/12 = {f(x["bunga"][fa])}' for fa in FAS) +
      f' + bunga sewa {f(x["bunga_sewa"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; kumulatif {f(x["lsp_ytd"])} + koreksi kumulatif {f(x["kor_ytd"])} = PKP {f(x["pkp"])}; '
      f'PPh tahun berjalan × 22% = {f(x["pph_ytd"])}; beban bulan ini {f(x["pph"])}; laba bersih **{f(x["lb"])}**')
    w()
    w('**Pajak tidak langsung dan modal kerja**')
    w(f'- PPN keluaran = (Σ neto kanal × porsi kena PPN + afal) × 11% = {f(x["ppn_k"])}. Dasar non-bahan = umum tunai {f(x["ga_tot"])} + overhead tunai '
      f'{f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim + promosi + listing = {f(x["dasar_lain"])}. PPN masukan = (bahan {f(x["beli_b"])} + non-bahan + capex '
      f'{f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}. Setoran {f(x["setor"])}. Saldo PPN {f(x["ppn_awal"])} → **{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**.')
    w('- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × (1 + {float(x["pk"][c])}×0,11) × {f0(v("L1.14.DSO", c=c))} ÷ {D} = {f(x["piut"][c])}, cadangan {f(x["ckpn"][c])}' for c in C))
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}')
    w(f'- Persediaan: bahan {f(x["pers_b"])} + BDP {f(x["pers_w"])} + jadi {f(x["pers_j"])}. Biaya dibayar di muka {f(x["prepaid"])} '
      f'(amortisasi {f(PP[t]["amort"])}). Utang THR {f(x["thr"])}, gaji {f(x["ug"])}, BPJS {f(x["ubp"])}, bonus {f(x["bon"])}, imbalan {f(x["imb"])}.')
    w(f'- Aset modal kerja **{f(x["mka"])}**; liabilitas modal kerja **{f(x["mkl"])}** (saldo PPN dan utang PPh bertanda).')
    w()
    w('**Arus kas dan neraca**')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK {f(x["mka"]-x["mka0"])} '
      f'+ kenaikan liabilitas MK {f(x["mkl"]-x["mkl0"])} = **{f(x["op"])}**')
    w(f'- Investasi = hasil pelepasan {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**')
    w(f'- Pendanaan sebelum rekening koran = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(x["pokok_sewa"])} − dividen {f(x["dividen"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum rekening koran {f(x["kas_pre"])} lawan kas minimum {f(x["kas_min"])} → penarikan (pelunasan) {f(x["rv"])}; pendanaan **{f(x["fin"])}**; '
      f'kas akhir {f(x["kas0"])} + {f(x["op"]+x["inv"]+x["fin"])} = **{f(x["kas"])}** (kas metode langsung {f(x["kas_langsung"])})')
    w(f'- Aset tetap: harga {f(x["fa_h"])} − akumulasi {f(x["fa_ak"])} + AdP {f(x["adp"])}; hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}; '
      'pinjaman ' + ', '.join(f'{fa} {f(x["pinj"][fa])}' for fa in FAS))
    w(f'- Jumlah aset **{f(x["aset"])}** = liabilitas {f(x["liab"])} + ekuitas {f(x["ek"])} (modal {f(x["modal"])}, saldo laba {f(x["sl"])}); '
      f'selisih {f(x["aset"]-x["liab"]-x["ek"])}')
w()
w('## 4. Pemeriksaan sendiri')
w(f'- tb_awal berjumlah {f0(OPEN_CHECK["tb"])}; neraca pembuka selisih {f0(OPEN_CHECK["neraca"])}.')
for c in CHECK:
    w(f'- {c["t"]}: neraca {float(c["neraca"]):.6f}; kas mutasi {float(c["kas_mutasi"]):.6f}; kas langsung {float(c["kas_langsung"]):.6f}; '
      f'pool habis (alokasi + menganggur) {float(c["pool"]):.6f}; bagian kegiatan habis {float(c["gerak"]):.6f}; upah langsung habis {float(c["upah"]):.6f}; '
      f'saldo bahan = stok × rata-rata {float(c["bahan"]):.6f}')
w()
w('## 5. Ringkasan pos laporan (dibulatkan)')
w('| Pos | ' + ' | '.join(T) + ' |')
w('|---|' + '---|' * len(T))
for r in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')):
    pass
rows = {}
for r in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')):
    rows.setdefault(r['pos'], {})[r['periode']] = r['nilai']
for pos, d in rows.items():
    if not pos.startswith('AKUN:'):
        w(f'| {pos} | ' + ' | '.join(f0(F(d[t])) for t in T) + ' |')
# revisi 11: akun TB BIAYA_DISERAP (nilai dan kontrol ditulis tulis.py ke tb11.json)
import json
TB11 = json.load(open('/home/claude/skenario_prd22/kunci/tb11.json'))
w()
w('## Akun TB pengurang beban (revisi 11)')
w()
w('BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris. Akun biaya pabrik menurut sifat, HPP, IDLE, akun SDM, PENY, dan PENY_ROU tetap tidak ditulis di `kunci.csv`; nilainya dihitung di skrip hanya untuk kontrol.')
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
