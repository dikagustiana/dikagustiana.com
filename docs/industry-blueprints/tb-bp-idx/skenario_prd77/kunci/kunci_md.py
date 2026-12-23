# Membangkitkan KUNCI.md PRD-77 dari hitung.py (angka presisi penuh, ditampilkan dibulatkan).
exec(open('/home/claude/skenario_prd77/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

def f(x, d=0):
    x = float(F(x)); s = f"{x:,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pct(x, d=4): return f(F(x) * 100, d) + '%'
L = []
def w(s=''): L.append(s)
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}

w('# KUNCI PRD-77: produsen listrik swasta (E3 pembangkitan + E5 perjanjian jual beli tenaga listrik)')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-77 dan `masukan/` apa adanya, dengan skrip aritmetika sendiri '
  '(`/home/claude/skenario_prd77/kunci/hitung.py`, Fraction presisi penuh). Angka di bawah dibulatkan untuk dibaca; '
  '`kunci.csv` dibulatkan ke rupiah penuh hanya pada angka akhir.')
w()
w('## 1. Cerita bisnis (rekaan)')
w()
w('Perusahaan rekaan memiliki pembangkit termal dua unit yang menjual seluruh listriknya ke satu pembeli tunggal lewat '
  'perjanjian jual beli tenaga listrik jangka panjang. Engine pembangkitan (E3) membakar bahan bakar utama (MMBtu) dan bahan '
  'kimia, memakai air baku pendingin, menghasilkan abu yang dijual sebagai produk ikutan, dan memikul overhead pembangkit, '
  'penggantian komponen utama, provisi pembongkaran, serta kekurangan ambil-atau-bayar bahan bakar. E3 tidak punya pendapatan '
  'listrik. Engine perjanjian (E5) menagih kapasitas tersedia (MW-jam) dan energi neto (kWh), dicatat dengan model konsesi '
  'campuran: 60% nilai konstruksi sistem tambahan menjadi aset keuangan berbunga efektif yang dilunasi bagian dijamin '
  'pembayaran kapasitas; 40% menjadi hak takberwujud yang diamortisasi. Februari ada overhaul tiga hari (kapasitas kontrak) '
  'dan permintaan rendah (38 juta kWh, di bawah minimum ambil-atau-bayar pembeli 40 juta kWh); Maret ada derating 5 MW, '
  'denda ketersediaan 1%, dan kenaikan indeks bahan bakar 3%.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w(f'- kWh neto diminta pembeli: Jan {f(KWH[T[0]])}, Feb {f(KWH[T[1]])}, Mar {f(KWH[T[2]])}. Dipakai dua kali: volume dan produksi E3, permintaan energi E5 (K-151).')
w(f'- Inflasi per bulan 0,4% / 0,3% / 0,5%; kenaikan upah 4% di Februari. Indeks inflasi: ' + ', '.join(f'{NB[t]} {f(IINF[t], 6)}' for t in T) + '; indeks upah: ' + ', '.join(f'{NB[t]} {f(IUPAH[t], 2)}' for t in T) + '.')
w(f'- Eskalasi tarif 1,5% di Januari (indeks tarif {f(ITAR[T[0]], 3)} sepanjang kuartal); eskalasi bahan bakar 3% di Maret; porsi komponen bahan bakar tarif 75%. Indeks energi: ' + ', '.join(f'{NB[t]} {f(IEN[t], 6)}' for t in T) + '.')
w('- Tarif kapasitas dasar Rp400.000/MW-jam (porsi dijamin 60%, jadi bagian pendapatan 40%); tarif energi dasar Rp780/kWh; minimum ambil-atau-bayar pembeli 40.000.000 kWh; sengketa 0,4% atas energi; aset kontrak 10 hari belum bernota.')
w('- Kapasitas kontrak terbukti 90 MW, kapasitas neto terpasang 92.000 kW, 24 jam/hari; overhaul 3 hari Februari (tipe kapasitas); derating Maret 5 MW dan 5.000 kW; okupansi normal 75%.')
w('- Pembangkit: 2 unit × 3 shift × 8 jam, henti paksa 2%, pemakaian sendiri 8%, heat rate 0,01 MMBtu per kWh bruto (+ susut opname 0,5%), bahan kimia 0,0004 kg/kWh bruto, jam mesin 0,00002 dan jam orang 0,00012 per kWh bruto, kapasitas normal 80%.')
w('- Harga bahan bakar kontrak Rp55.000/MMBtu (Maret Rp56.650), potongan mutu 1%; bahan kimia Rp12.000/kg; stok 15 dan 30 hari. Minimum beli bahan bakar 540.000 MMBtu/bulan, kekurangan dibayar 30 hari.')
w('- Abu 0,00005 ton/kWh bruto, harga Rp60.000/ton, biaya olah dan jual 30%, stok 10 hari. Air pendingin 0,0015 m³/kWh bruto × Rp6.000.')
w('- Komponen utama Rp9 miliar diganti Februari, komponen lama tercatat Rp2,5 miliar dihapus, sisa umur 36 / 35 / 34 bulan (termasuk bulan berjalan). Estimasi pembongkaran NK Rp31,5 miliar, sisa umur pembangkit 300/299/298 bulan, diskonto 7%, dibayar Rp80 juta Maret.')
w('- Konstruksi EPC Rp9 / 6 / 12 miliar, margin 5%, utang kontraktor 45 hari; bunga implisit aset keuangan 10,5%; kapitalisasi bunga 2% atas hak; amortisasi hak 25% garis lurus (sisa 288/287/286 bulan) dan 75% menurut lalu lintas (sisa 15,8 / 15,745 / 15,707 miliar).')
w('- Porsi biaya bersama E3 85% dan E5 15% (jumlah 1). SDM: LANGSUNG 42 orang, TIDAK_LANGSUNG 30, STAF_PABRIK 16, JUAL 3, UMUM 22; THR dibayar Maret.')
w('- Kredit investasi Rp1,5 triliun 9,5% angsuran Rp8 miliar/bulan; rekening koran plafon Rp100 miliar 11%; kas minimum Rp30 miliar; kas dibatasi 46 / 46 / 47 miliar; dividen Rp10 miliar Maret; PPh 29 Rp2,5 miliar Maret.')
w()

def sec(judul): w(); w('## ' + judul); w()
for i, t in enumerate(T):
    D = DAYS[t]; e = E3[t]; c3 = CO3[t]; e5 = E5[t]; c5 = CO5[t]; j_ = PJ[t]; x = R[t]; I = IINF[t]
    sec(f'3.{i+1} {NB[t]} 2027 ({D} hari)')
    w('### E3 pembangkitan')
    w(f'- Henti total = {f(e["hari_henti"])} hari overhaul ÷ {D} + 2% = {pct(e["henti_tot"])} (K-20).')
    w(f'- Jam tersedia = {D} × 3 × 8 × 2 × (1 − {pct(e["henti_tot"])}) = {f(e["jam_tersedia"], 4)} jam.')
    w(f'- kWh bruto = {f(e["vol"])} ÷ 0,92 = {f(e["uin"], 2)}; abu terbentuk = × 0,00005 = {f(e["abu"], 4)} ton (K-21).')
    w(f'- Jam mesin = {f(e["jm"], 4)}; jam orang = {f(e["jo"], 4)}; utilisasi = {f(e["jm"], 4)} ÷ {f(e["jam_tersedia"], 4)} = {f(e["util"], 6)}; faktor serap = min(1; ÷ 0,8) = {f(e["fs"], 6)} (K-22, K-31).')
    for m in M3:
        h = BH3[t][m]
        w(f'- {m}: pemakaian rencana {f(h["use"], 4)}; target stok = {f(h["use_n"], 2)} × hari stok ÷ {D} = {f(h["target"], 4)}; '
          f'beli = max(0; {f(h["use"], 2)} + {f(h["target"], 2)} − {f(h["sq"], 2)}) = {f(h["beli"], 4)} × Rp{f(h["h"], 2)} = Rp{f(h["beli_rp"])}; '
          f'harga rata = (Rp{f(h["sv"])} + Rp{f(h["beli_rp"])}) ÷ ({f(h["sq"], 2)} + {f(h["beli"], 2)}) = Rp{f(h["avg"], 4)}; pemakaian Rp{f(h["use_rp"])}; saldo akhir Rp{f(h["ev"])} (K-24..K-27).')
    tp_ = TOP[t]
    w(f'- Kekurangan ambil-atau-bayar = max(0; 540.000 − {f(BH3[t]["bahan bakar utama"]["beli"], 4)}) × Rp{f(tp_["h"], 2)} = Rp{f(tp_["rp"])}; utang = × 30 ÷ {D} = Rp{f(tp_["utang"])} (K-17a).')
    k_ = IK[t]
    w(f'- Abu: NRV = 60.000 × 0,7 = Rp{f(k_["nrv"])}/ton; kredit = {f(k_["bentuk"], 4)} × NRV = Rp{f(k_["masuk"])}; target stok = {f(k_["bentuk_n"], 4)} × 10 ÷ {D} = {f(k_["target"], 4)}; '
      f'terjual = {f(k_["su"], 4)} + {f(k_["bentuk"], 4)} − {f(k_["target"], 4)} = {f(k_["ju"], 4)} ton; nilai rata = Rp{f(k_["avg"], 4)}; beban pokok abu Rp{f(k_["hpp"])}; '
      f'penjualan abu = {f(k_["ju"], 4)} × 60.000 = Rp{f(k_["pdpt"])}; olah dan jual 30% = Rp{f(k_["olah"])}; saldo abu Rp{f(k_["ev"])} (K-15, K-23a, K-23b).')
    w(f'- Energi proses = {f(e["uin"], 2)} × 0,0015 × 6.000 × {f(I, 6)} = Rp{f(c3["energi"])} (K-28).')
    w(f'- Pool E3 (bagian dasar; variabel / tetap / terserap):')
    for gg in G3:
        w(f'  - {gg}: Rp{f(c3["pool"][gg])}; var Rp{f(c3["var"][gg])}; tetap Rp{f(c3["tet"][gg])}; terserap Rp{f(c3["serap"][gg])}.')
    w(f'  - Bagian bertarif: listrik 150.000 × jam mesin × indeks = Rp{f(c3["gerak"][G3[3]])}; air 50.000 × … = Rp{f(c3["gerak"][G3[4]])}; pemeliharaan 1.500.000 × … = Rp{f(c3["gerak"][G3[5]])}.')
    w(f'- Beban kapasitas menganggur E3 = Rp{f(c3["idle"])}; overhead produk = alokasi Rp{f(c3["ovh_alok"])} + bertarif Rp{f(c3["gerak_tot"])} = Rp{f(c3["ovh"])} (K-29..K-32).')
    w(f'- Upah langsung = SDM LANGSUNG Rp{f(SD[t]["LANGSUNG"]["tot"])} × 0,85 = Rp{f(c3["upah"])} (K-33).')
    w(f'- Biaya produksi = bahan Rp{f(c3["bahan"])} + upah Rp{f(c3["upah"])} + energi Rp{f(c3["energi"])} + overhead Rp{f(c3["ovh"])} − kredit abu Rp{f(c3["kredit"])} = Rp{f(c3["biaya"])} = beban pokok listrik (K-34, K-35).')
    kp = KOMP[t]; pv = PROV[t]
    w(f'- Komponen utama: deplesi = Rp{f(kp["awal"])} ÷ {f(kp["sisa"])} + hapus Rp{f(kp["hapus"])} = Rp{f(kp["depl"])}; tambah Rp{f(kp["tambah"])}; saldo Rp{f(kp["akhir"])} (K-17b).')
    w(f'- Provisi pembongkaran: tambah = max(0; 31,5 M − Rp{f(pv["awal"])}) ÷ {f(pv["sb"])} = Rp{f(pv["tambah"])}; akresi = × 7% ÷ 12 = Rp{f(pv["akresi"])}; bayar Rp{f(pv["bayar"])}; saldo Rp{f(pv["akhir"])} (K-17c).')
    w(f'- Beban pokok E3 = {f(c3["hpp_listrik"])} + menganggur {f(c3["idle"])} + abu {f(k_["hpp"])} + deplesi {f(kp["depl"])} + provisi {f(pv["tambah"])} + ambil-atau-bayar {f(tp_["rp"])} = Rp{f(c3["hpp"])} (K-37).')
    w()
    w('### E5 perjanjian')
    for tp in TT:
        w(f'- {tp}: kapasitas = {f(e5["ut"][tp])} × {f(e5["hj"][tp])} hari × 24 = {f(e5["kap"][tp])}; permintaan {f(e5["perm"][tp])}; terjual {f(e5["jual"][tp])}; ditagih {f(e5["tagih"][tp])}; '
          f'tarif Rp{f(e5["tarif"][tp], 4)}; kotor Rp{f(e5["kot"][tp])}; denda Rp{f(e5["pot"][tp])}; sengketa Rp{f(e5["kl"][tp])}; neto Rp{f(e5["neto"][tp])} (K-111..K-116).')
    w(f'- Okupansi total = ({f(e5["jual"][TK])} + {f(e5["jual"][TE])}) ÷ ({f(e5["kap"][TK])} + {f(e5["kap"][TE])}) = {f(e5["okup"], 6)}; faktor serap = min(1; ÷ 0,75) = {f(c5["fs"], 6)}.')
    w(f'- Aset kontrak = Rp{f(e5["neto_c"])} × 10 ÷ {D} = Rp{f(e5["aset_kontrak"])} (K-117).')
    b5 = BH5[t]
    w(f'- Perlengkapan: pakai {f(b5["use"], 4)}; beli {f(b5["beli"], 4)} × Rp25.000; harga rata Rp{f(b5["avg"], 4)}; saldo Rp{f(b5["ev"])}. Energi langsung kapasitas = {f(e5["jual"][TK])} × 0,5 × 1.500 × indeks = Rp{f(e5["en"][TK])}.')
    w(f'- Pool E5 dasar: ' + '; '.join(f'{gg} Rp{f(c5["pool"][gg])}' for gg in G5) + f'. Bertarif: listrik Rp{f(c5["gerak"][G5[3]])}, air Rp{f(c5["gerak"][G5[4]])}, pemeliharaan Rp{f(c5["gerak"][G5[5]])}. Menganggur E5 Rp{f(c5["idle"])}.')
    for tp in TT:
        w(f'- Beban pokok {tp} = perlengkapan Rp{f(b5["bahan_t"][tp])} + upah Rp{f(c5["upah"][tp])} + energi Rp{f(e5["en"][tp])} + overhead Rp{f(c5["ovh"][tp])} = Rp{f(c5["hpp_t"][tp])} (K-134).')
    w(f'- Konstruksi: beban Rp{f(j_["bk"])}, pendapatan × 1,05 = Rp{f(j_["pk"])}; utang kontraktor = × 1,11 × 45 ÷ {D} = Rp{f(j_["ukon_hari"])}, paling besar saldo awal + tagihan Rp{f(j_["ukon_batas"])}, jadi Rp{f(j_["ukon"])} (K-141).')
    w(f'- Aset keuangan: Rp{f(j_["fin0"])} + tambah 60% Rp{f(j_["fin_tambah"])} + bunga efektif (× 10,5% ÷ 12) Rp{f(j_["fin_bunga"])} − penerimaan dijamin (0,6 × 400.000 × {f(ITAR[t], 3)} × {f(e5["tagih"][TK])}) Rp{f(j_["terima"])} = Rp{f(j_["fin"])} (K-142).')
    w(f'- Hak: bunga dikapitalisasi = min(Rp{f(j_["hak0"])} × 2% ÷ 12; bunga pinjaman Rp{f(x["bunga_pinj"])}) = Rp{f(j_["bkap"])}; tambah = 40% konstruksi + bunga = Rp{f(j_["hak_tambah"])}; '
      f'lalu lintas {f(j_["lalin"])}; amortisasi = (Rp{f(j_["hak0"])} + Rp{f(j_["hak_tambah"])}) × (0,25 × 1/{f(j_["sbl"])} + 0,75 × {f(j_["f_ll"], 8)}) = Rp{f(j_["amort"])}; saldo Rp{f(j_["hak"])} (K-143..K-145).')
    w(f'- Beban pokok E5 = per tipe Rp{f(sum(c5["hpp_t"].values()))} + menganggur Rp{f(c5["idle"])} + konstruksi Rp{f(j_["bk"])} + amortisasi Rp{f(j_["amort"])} = Rp{f(x["hpp5"])} (K-137).')
    w()
    w('### Lapis umum')
    w(f'- Pendapatan bersih = neto E5 Rp{f(x["neto_c"])} + konstruksi Rp{f(x["pk_c"])} + abu Rp{f(x["abu"])} = **Rp{f(x["pend"])}**.')
    w(f'- Beban pokok = E3 Rp{f(x["hpp3"])} + E5 Rp{f(x["hpp5"])} = **Rp{f(x["hpp"])}**; laba kotor Rp{f(x["pend"] - x["hpp"])}.')
    w(f'- Beban penjualan = SDM JUAL Rp{f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL Rp{f(x["peny_jual"])} + kerugian piutang (Rp{f(x["ckpn"])} − Rp{f(x["ckpn0"])}) Rp{f(x["bck"])} + olah abu Rp{f(x["olah"])} = **Rp{f(x["bj"])}**.')
    w(f'- Beban umum = 14 pos tunai Rp{f(x["ga_tot"])} + SDM UMUM Rp{f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM Rp{f(x["peny_umum"])} + imbalan Rp{f(x["imbal"])} + amortisasi di muka Rp{f(PP[t]["amort"])} + jasa manajemen Rp{f(x["jasa"])} = **Rp{f(x["bu"])}**.')
    w(f'- Lain-lain = laba lepas Rp{f(x["laba_lepas"])} + input Rp{f(x["lain_in"])} − provisi Rp{f(x["prov_beban"])} + bunga efektif Rp{f(j_["fin_bunga"])} = **Rp{f(x["lain"])}**; laba usaha **Rp{f(x["ebit"])}**.')
    w(f'- Penyusutan total = register Rp{f(x["peny_reg"])} + hak guna Rp{f(LS[t]["peny"])} + deplesi Rp{f(KOMP[t]["depl"])} + amortisasi hak Rp{f(j_["amort"])} = Rp{f(x["peny_tot"])}; EBITDA Rp{f(x["ebitda"])}.')
    w(f'- Beban keuangan = bunga KI Rp{f(x["bunga_ki"])} + RK Rp{f(x["bunga_rk"])} + sewa Rp{f(LS[t]["bunga"])} + akresi Rp{f(PROV[t]["akresi"])} − kapitalisasi Rp{f(j_["bkap"])} − pendapatan bunga Rp{f(x["pdpt_bunga"])} = **Rp{f(x["keu"])}**; laba sebelum pajak **Rp{f(x["lsp"])}**.')
    w(f'- PPh: PKP kumulatif Rp{f(x["pkp"])} × 22% = Rp{f(x["pph_ytd"])}; beban bulan ini Rp{f(x["pph"])}; pajak tangguhan = Rp{f(x["dtax0"])} − Rp{f(x["dtax"])} = Rp{f(x["beban_dtax"])}; laba bersih **Rp{f(x["lb"])}**; OCI Rp{f(x["oci"])}.')
    w(f'- PPN keluaran = (Rp{f(x["neto_c"])} + Rp{f(x["abu"])}) × 11% = Rp{f(x["ppn_k"])}; PPN masukan = (bahan Rp{f(x["beli_b"])} + non-bahan Rp{f(x["dasar_lain"])} + capex Rp{f(x["capex"])} + engine Rp{f(x["dasar_engine"])}) × 11% = Rp{f(x["ppn_m"])}; setoran Rp{f(x["setor"])}; saldo PPN Rp{f(x["ppn_awal"])} → **Rp{f(x["ppn_akhir"])}**.')
    w(f'- Utang PPh = Rp{f(x["pph_awal"])} + Rp{f(x["pph"])} − PPh 25 Rp{f(x["pph25"])} − PPh 29 Rp{f(x["pph29"])} = **Rp{f(x["pph_akhir"])}**.')
    w(f'- Piutang = Rp{f(x["neto_c"])} × 1,11 × 30 ÷ {D} = Rp{f(x["piut"])}; utang bahan = Rp{f(x["beli_b"])} × 1,11 × 30 ÷ {D} = Rp{f(x["ub"])}; utang lain = Rp{f(x["dasar_lain"])} × 1,11 × 30 ÷ {D} = Rp{f(x["ul"])}; akrual = (Rp{f(x["ga_tot"])} + Rp{f(x["ovh_tunai"])}) × 6 ÷ {D} = Rp{f(x["akr"])}.')
    w(f'- Aset modal kerja **Rp{f(x["mka"])}**; liabilitas modal kerja **Rp{f(x["mkl"])}** (termasuk provisi pembongkaran, utang ambil-atau-bayar, utang kontraktor, PPN dan PPh bertanda).')
    w(f'- Arus kas operasi = laba bersih + penyusutan + pajak tangguhan − laba lepas − Δaset MK (Rp{f(x["mka"] - x["mka0"])}) + Δliab MK (Rp{f(x["mkl"] - x["mkl0"])}) − pengukuran kembali Rp{f(x["ukur"])} = **Rp{f(x["op"])}**.')
    w(f'- Investasi = hasil lepas Rp{f(x["hasil"])} − capex Rp{f(x["capex"])} − komponen Rp{f(KOMP[t]["tambah"])} − tambah hak Rp{f(j_["hak_tambah"])} − Δkas dibatasi Rp{f(x["kasb"] - x["kasb0"])} = **Rp{f(x["inv"])}**.')
    w(f'- Pendanaan sebelum revolver = − angsuran Rp{f(x["angs"])} − pokok sewa Rp{f(LS[t]["pokok"])} − dividen Rp{f(x["div"])} = Rp{f(x["fin0"])}; kas sebelum revolver Rp{f(x["kas_pre"])}; revolver Rp{f(x["rv"])}; pendanaan **Rp{f(x["fin"])}**.')
    w(f'- Kas akhir = Rp{f(x["kas0"])} + Rp{f(x["op"] + x["inv"] + x["fin"])} = **Rp{f(x["kas"])}** (cek metode langsung: Rp{f(x["kas_langsung"])}).')
    w(f'- Neraca: aset **Rp{f(x["aset"])}** = liabilitas Rp{f(x["liab"])} + ekuitas Rp{f(x["ek"])} (selisih {f(x["aset"] - x["liab"] - x["ek"], 6)}).')

sec('4. Pemeriksaan sendiri')
for t_, n, v in periksa(): w(f'- {t_} {n}: {f(v, 6)}')
# revisi 11: akun TB baru atau berganti isi (dibaca dari kunci.csv tulisan tulis.py; jalankan tulis.py dulu)
w(); w('## 5. Akun TB yang ditambah atau berubah di revisi 11 (saldo kumulatif, debit positif)'); w()
_ku = {(r['pos'], r['periode']): r['nilai'] for r in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
w('| Akun | Isi | Januari | Februari | Maret |'); w('|---|---|---|---|---|')
for _a, _i in {'HPP': 'beban pokok listrik + pemakaian perlengkapan E5', 'BIAYA_DISERAP': 'minus (upah langsung, energi, dan overhead produk E3)', 'KAPITALISASI_BUNGA': 'minus bunga dikapitalisasi ke hak', 'K3_DEPLESI': 'deplesi komponen utama, sisa umur 36 / 35 / 34, termasuk penghapusan', 'K3_ASET_ENGINE': 'saldo komponen utama', 'PAJAK_KINI': 'beban PPh kumulatif', 'UTANG_PPH': 'minus (utang PPh + PPh 25 kumulatif)', 'SALDO_LABA': 'saldo laba akhir termasuk laba berjalan', 'IDLE': 'beban kapasitas menganggur, tidak berubah'}.items(): w(f'| {_a} | {_i} | ' + ' | '.join(f(F(_ku[('AKUN:' + _a, t)]), 0) for t in T) + ' |')
w()
w('Kontrol di tulis.py, presisi penuh: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. '
  'Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN bernilai nol dan tidak ditulis di kunci.csv.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
