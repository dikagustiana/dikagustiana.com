exec(open('/home/claude/skenario_prd26/kunci/hitung.py').read())
f = fmt
def f0(x): return fmt(x, 0)
def f6(x): return fmt(x, 6)
def pc(x): return f"{float(F(x))*100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-26: percetakan offset rekaan (kemasan karton lipat, label dan stiker, cetak komersial dan buku)')
w()
w('Disusun buta oleh penyusun kunci: hanya dari `KONTRAK.md`, `PRD-26/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, '
  '`POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (masukan sudah ditetapkan, tidak diubah). Pola lapis umum dari hitung tangan PRD-03. '
  'Tidak ada registry, paket, `tertutup/`, mesin, atau keluaran mesin yang dibaca.')
w()
w('Angka di dokumen ini ditampilkan dengan pemisah ribuan titik dan desimal koma; hitungan memakai pecahan presisi penuh (K-01) dan hanya angka akhir '
  'di `kunci.csv` yang dibulatkan ke rupiah (`kunci_rinci.csv`: 6 desimal). Skrip: `/home/claude/skenario_prd26/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah percetakan offset rekaan berskala menengah. Satu lini proses dengan lima stasiun berurutan: **pra-cetak dan plate** (CTP), **potong plano**, '
  '**cetak** (mesin offset; satu shift cadangan bisa dibuka), **finishing** (laminasi, pons, lem; pekerja borongan), dan **uji dan kemas** (pemeriksaan; '
  'job yang gagal dicetak ulang). Tiga produk: **kemasan karton lipat** (6 up per lembar plano), **label dan stiker** (40 up), dan **cetak komersial dan buku** '
  '(dua lembar plano per pcs, jilid lewat jasa subkon). Empat kanal: pelanggan merek dan korporasi, penerbit dan agen, instansi dan lembaga, daring.')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Februari volume turun sekitar 15%, Maret naik sekitar 25% dari Januari. Harga kertas naik dari Rp2.800 '
  'ke Rp2.950 per lembar di Februari lalu turun ke Rp2.900 di Maret. Upah naik 6% mulai Januari; inflasi 0,4% per bulan. Mesin pons otomatis baru dibeli '
  'Januari (Rp350 jt) dan Februari (Rp150 jt), siap pakai Februari. Gudang kertas disewa mulai Februari (PSAK 116). Kendaraan distribusi dijual Maret. '
  'THR dibayar Maret; dividen Rp150 jt di Maret. Di Maret jam mesin cetak melebihi jam shift dasar sehingga satu shift tambahan dibuka; '
  'kas Maret turun di bawah minimum sehingga rekening koran ditarik. PPN Februari lebih bayar.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {DAYS[t]-HK[t]} | {HK[t]} | {f(IINF[t], 9)} | {f(IUPAH[t], 4)} |')
w()
w('Inflasi 0,4% per bulan (tarif bulanan, indeks termasuk bulan itu). Kenaikan upah 6% diisi di Januari. Skenario (SKEN_*) kosong.')
w()
w('### Penjualan (K-10 s.d. K-16)')
w('| Produk | Harga job/pcs | Revisi ditagih per job × tarif | Pcs per job | Harga daftar (K-10a) | Afal dijual | Harga afal/pcs |')
w('|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f0(g("L3.PRD26.HARGA_PCS", p=p))} | {f(g("L3.PRD26.REVISI_DITAGIH", p=p),1)} × {f0(g("L3.PRD26.TARIF_REVISI", p=p))} | '
      f'{f0(g("L3.PRD26.PCS_PER_JOB", p=p))} | {f(HARGA_JOB[p])} | {pc(g("L3.PRD26.AFAL_JUAL_PCT", p=p))} | {f0(g("L3.PRD26.NRV_AFAL", p=p))} |')
w()
w('Revisi yang terjadi (3, 2, 4 per job) hanya memo; tidak masuk harga maupun biaya.')
w()
w('| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |')
w('|---|---|---|---|---|---|')
for p in P:
    for c in C:
        vs = [VOL[t][(p, c)] for t in T]
        if any(vs):
            w(f'| {p} | {c} | {" / ".join(f0(v) for v in vs)} | {pc(g("L3.PRD26.DISKON_KANAL", c=c))} | {pc(g("L2.E2.KLAIM_PCT", p=p, c=c))} | {pc(g("L3.PRD26.RETUR_KANAL", p=p, c=c))} |')
w()
w('| Kanal | Ongkos kirim/pcs | Komisi | Listing/bulan | Hari piutang | Cadangan | Porsi kena PPN |')
w('|---|---|---|---|---|---|---|')
for c in C:
    w(f'| {c} | {f0(g("L1.8.KIRIM_UNIT", c=c))} | {pc(g("L1.8.KOMISI_PCT", c=c))} | {f0(g("L1.8.LISTING", T[0], c=c))} | {f0(g("L1.14.DSO", c=c))} | '
      f'{pc(g("L1.14.CKPN_PCT", c=c))} | {pc(PKENA[c])} |')
w()
w(f'Promosi dasar Rp{f0(g("L1.8.PROMOSI_DASAR"))} × indeks inflasi. Tarif PPN {pc(TPPN)}, porsi PPN masukan {pc(PMASUK)}, tarif PPh {pc(TPPH)}.')
w()
w('### Stasiun dan kapasitas (K-20 s.d. K-22a, K-33)')
w('| Stasiun | Golongan | Basis upah | Lini | Shift | Jam/shift | Henti lain | Jam setup × kali |')
w('|---|---|---|---|---|---|---|---|')
for s in S:
    w(f'| {s} | {GRUP[s]} | {BASIS_UPAH[s]} | {f0(g("L3.PRD26.LINI_L3", s=s))} | {f0(g("L3.PRD26.SHIFT_L3", s=s))} | {f(g("L3.PRD26.JAM_SHIFT_L3", s=s),1)} | '
      f'{pc(g("L3.PRD26.HENTI_LAIN_PCT", s=s))} | {f(g("L3.PRD26.SETUP_JAM", s=s),1)} × {f0(g("L3.PRD26.SETUP_KALI", s=s))} |')
w()
w(f'Utilisasi kapasitas normal {pc(g("L3.PRD26.UTIL_NORMAL"))}. Shift cadangan cetak 1, biaya per shift Rp{f0(g("L2.E2.BIAYA_SHIFT_DASAR", s="cetak"))} (dasar Des 2026, × indeks upah). '
  f'Tarif jam harian Rp{f0(g("L1.9.TARIF_JAM_HARIAN"))}, tarif borongan finishing Rp{f0(g("L3.PRD26.TARIF_BORONG_L3", s="finishing"))}/pcs keluar (keduanya × indeks upah).')
w()
w('| Produk | Up | Lembar/jam cetak | Jam make-ready/job | Waste make-ready | Waste jalan | Reject potong | Reject finishing | Cetak ulang | Hari stok jadi | Hari BDP | Luas m² |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | {f(g("L3.PRD26.UP", p=p),1)} | {f0(g("L3.PRD26.LEMBAR_PER_JAM", p=p))} | {f(g("L3.PRD26.JAM_MR_JOB", p=p),1)} | '
      f'{pc(g("L3.PRD26.WASTE_MAKE_READY", p=p))} | {pc(g("L3.PRD26.WASTE_JALAN", p=p))} | {pc(g("L3.PRD26.REJECT_LAIN", p=p, s="potong plano"))} | '
      f'{pc(g("L3.PRD26.REJECT_LAIN", p=p, s="finishing"))} | {pc(g("L3.PRD26.CETAK_ULANG_PCT", p=p))} | {f0(g("L3.PRD26.HARI_FG", p=p))} | '
      f'{f0(g("L3.PRD26.HARI_BDP", p=p))} | {f0(g("L2.E2.LUAS_PRODUK", p=p))} |')
w()
w('Jam mesin per unit masuk stasiun LAIN dan jam orang per unit masuk (semua stasiun):')
w()
w('| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk |')
w('|---|---|---|---|')
for p in P:
    for s in S:
        w(f'| {p} | {s} | {float(JMU[(p, s)]):.7g} | {float(JOU[(p, s)]):.7g} |')
w()
w('### Resep, bahan, energi (K-24 s.d. K-28)')
w('| Produk | Kertas lembar/pcs | Plate/pcs | Tinta kg/pcs | Film m²/pcs | Lem/pcs | Subkon/pcs | Karton kemas/pcs | Pakai ulang kertas |')
w('|---|---|---|---|---|---|---|---|---|')
for p in P:
    w(f'| {p} | ' + ' | '.join(f'{float(RESEP[(p, m)]):.8g}' for m in M) + f' | {pc(g("L3.PRD26.REWORK_L3", p=p))} |')
w()
w('| Bahan | Basis pakai | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {BASIS_PAKAI[m]} | {pc(g("L3.PRD26.SELISIH_PAKAI_STD", m=m))} | {" / ".join(f0(BH[t][m]["h"]) for t in T)} | '
      f'{f0(g("L3.PRD26.HARI_STOK", m=m))} | {f0(sa("L2.E2.STOK_UNIT", m=m))} | {f0(sa("L2.E2.SALDO_BAHAN", m=m))} |')
w()
w('Titik pakai basis PROSES: stasiun cetak (unit keluar cetak). Harga energi: listrik Rp1.450, gas Rp6.500 per satuan (× indeks inflasi). '
  'Pemakaian energi per unit keluar diisi per produk × stasiun × jenis (lihat `isian.csv`, L3.PRD26.ENERGI_STD).')
w()
w('### Overhead pabrik (K-29 s.d. K-32)')
w('| Pool | Dasar/bulan | Tarif per jam mesin | Porsi variabel | Basis alokasi |')
w('|---|---|---|---|---|')
for g_ in G:
    dz = g(f'L2.E2.POOL_{POOL_ID[g_]}_DASAR') if g_ in POOL_ID else None
    tr = g(f'L2.E2.POOL_{POOL_ID[g_]}_TARIF') if g_ in GERAK else F(0)
    w(f'| {g_} | {f0(dz) if dz is not None else "dihitung"} | {f0(tr)} | {pc(g("L3.PRD26.POOL_VAR_L3", g=g_))} | {BASIS_POOL[g_]} |')
w()
w('(jo = jam orang per produk, jm = jam mesin per produk, luas = luas per produk, vol = volume produksi.)')
w()
w('### SDM (K-50 s.d. K-58)')
w('| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | THR | Bonus |')
w('|---|---|---|---|---|---|---|')
for k in K:
    w(f'| {k} | {f0(g("L1.9.HC_DASAR", k=k))} | {f0(g("L1.9.GAJI_POKOK", k=k))} | {f0(g("L1.9.TUNJANGAN", k=k))} | {pc(g("L1.9.LEMBUR_PCT", k=k))} | '
      f'{f0(g("L1.9.FAKTOR_THR", k=k))} | {f0(g("L1.9.FAKTOR_BONUS", k=k))} |')
w()
w(f'THR dibayar bulan {B_THR}, bonus bulan {B_BON}. BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). '
  f'Hari gaji belum dibayar {f0(HBG)}, BPJS belum disetor {f0(HBB)}, hari akrual {f0(g("L1.12.HARI_AKRUAL"))}. Imbalan kerja Rp5 jt/bulan; pesangon Rp8 jt di Februari.')
w()
w('### Lapis umum lain')
w('- Beban umum dasar (keuangan dan umum): sewa kantor Rp8 jt, jasa profesional Rp12 jt, ATK Rp2 jt, × indeks inflasi.')
w('- Aset tetap: mesin cetak offset dan CTP (Rp3.000 jt, akum Rp1.800 jt, 120 bln, mulai 2021-01); mesin potong dan finishing (Rp1.200 jt, akum Rp600 jt, 96 bln, 2023-01); '
  'mesin pons otomatis baru (capex Jan Rp350 jt + Feb Rp150 jt, siap Feb, 96 bln, sisa Rp30 jt); kendaraan distribusi (JUAL, Rp360 jt, akum Rp144 jt, 96 bln, sisa Rp72 jt, '
  'dijual Maret Rp220 jt); peralatan kantor (UMUM, Rp48 jt, akum Rp24 jt, 36 bln, 2025-07).')
w(f'- Sewa gudang kertas: mulai Februari, 24 bulan, Rp12 jt/bulan di muka, diskonto 12%/tahun → nilai kini anuitas di muka = 12.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = **{f(PV)}**.')
w('- Biaya dibayar di muka: saldo awal Rp10 jt, bayar Rp24 jt di Januari, masa manfaat 12 bulan.')
w('- Kredit investasi Rp1.500 jt (11%), cair Rp250 jt Januari, angsuran Rp25 jt/bulan. Rekening koran plafon Rp1.000 jt (14%), saldo awal nol. Kas minimum Rp350 jt.')
w('- PPh: koreksi fiskal Rp2,5 jt/bulan, PPh 25 Rp10 jt/bulan. Pendapatan bunga Rp0,3 jt/bulan. Lain-lain Rp1,2 jt (pendapatan) di Februari. Dividen Rp150 jt Maret.')
w()
w('### Saldo pembuka 31 Des 2026')
w('| Akun | Saldo (debit +, kredit −) |')
w('|---|---|')
for a, v in TB0.items(): w(f'| {a} | {f0(v)} |')
w()
w('Saldo laba pembuka sesuai `saldo_awal.csv`; neraca pembuka seimbang (aset ' + f0(OPEN['aset']) + ' = liabilitas ' + f0(OPEN['liab']) + ' + ekuitas ' + f0(OPEN['ek']) + ').')
w()

# ---------------------------------------------------------------- langkah hitung per bulan
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; _ = CO[t]['_']; D = DAYS[t]
    w()
    w(f'### {NB[t]} 2027 ({t}; {D} hari kalender, {HK[t]} hari kerja)')
    w()
    w('#### a. Rencana barang jadi dan alur unit (K-23, K-21a)')
    for p in P:
        r = PR[t][p]
        w(f'- **{p}**: jual {f0(r["jual"])}; target stok akhir = jual bulan berikut {f0(JUAL[nxt(i)][p])} × {f0(g("L3.PRD26.HARI_FG", p=p))} ÷ {D} = {f(r["target"])}; '
          f'produksi = {f0(r["jual"])} + {f(r["target"])} − stok awal {f(r["awal"])} = **{f(r["prod"])}**; stok akhir {f(r["akhir"])}.')
        rr = ' × '.join(f'(1 − {float(REJ[(p, s)]):.4g})' for s in S)
        w(f'  Input produksi = {f(r["prod"])} ÷ [{rr}] = **{f(r["input"])}**; unit rusak = {f(r["rusak"])}. '
          'Unit masuk / keluar per stasiun: ' + '; '.join(f'{s} {f(r["uin"][s])} / {f(r["uout"][s])}' for s in S) + '.')
    w()
    w('#### b. Jam, utilisasi, shift tambahan (K-20, K-22, K-22a)')
    w('| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam orang |')
    w('|---|---|---|---|---|---|---|')
    for s in S:
        w(f'| {s} | {f(cap["kotor"][s])} | {f(cap["henti"][s]*100,4)}% | {f(cap["avail"][s])} | {f(cap["jm_s"][s],4)} | {f(cap["util"][s]*100,4)}% | {f(cap["jo_s"][s],4)} |')
    w()
    w(f'Jam mesin cetak per unit masuk: ' + '; '.join(f'{p} = (1 ÷ {float(g("L3.PRD26.UP", p=p)):g}) ÷ {f0(g("L3.PRD26.LEMBAR_PER_JAM", p=p))} + '
      f'{float(g("L3.PRD26.JAM_MR_JOB", p=p)):g} ÷ {f0(g("L3.PRD26.PCS_PER_JOB", p=p))} = {float(JM_CETAK[p]["tot"]):.8g}' for p in P) + '.')
    w(f'Utilisasi penentu = {f(cap["umax"]*100,4)}%; faktor serap = min(1; {f(cap["umax"],6)} ÷ {f(cap["kapn"],2)}) = **{f(cap["fs"],6)}**.')
    sc = 'cetak'
    w(f'Shift tambahan cetak: kekurangan = max(0; {f(cap["jm_s"][sc],4)} − {f(cap["avail"][sc],4)}) = {f(cap["kurang"][sc],4)} jam; jam satu shift = {HK[t]} × 7,5 × 1 × '
      f'(1 − {f(cap["henti"][sc],6)}) = {f(cap["satu"][sc],4)}; shift dibuka = **{cap["shift"][sc]}**; biaya = {cap["shift"][sc]} × 35.000.000 × {f(IUPAH[t],2)} = **{f(cap["bshift"][sc])}**.')
    if cap['bshift_tot']:
        w('Dibagi ke produk menurut jam mesin di cetak: ' + '; '.join(f'{p} {f(cap["shift_p"][p])}' for p in P) + '.')
    w('Jam mesin / jam orang per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p],4)} / {f(cap["jo_p"][p],4)}' for p in P) + '.')
    w()
    w('#### c. Bahan (K-25 s.d. K-27)')
    w('| Bahan | Pakai | Target stok akhir | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir Rp |')
    w('|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["use"],4)} | {f(b["target"],4)} | {f(b["beli"],4)} | {f0(b["h"])} | {f(b["beli_rp"])} | {f(b["avg"],4)} | {f(b["use_rp"])} | {f(b["ev"])} |')
    w()
    w('Pakai = basis × resep × (1 + selisih); basis MASUK = input produksi × (1 − pakai ulang); PROSES = unit keluar cetak; BAGUS = volume produksi. '
      'Target stok = pakai bulan berikut × hari stok ÷ hari kalender; beli = pakai + target − stok awal; rata-rata = (nilai awal + beli Rp) ÷ (stok awal + beli).')
    w()
    w('#### d. SDM (K-51 s.d. K-58)')
    w('| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | {f(s_["ug"])} | {f(s_["ub"])} |')
    w()
    w(f'Upah harian dan borongan LANGSUNG = upah variabel {f(cap["uv_tot"])} (jam orang potong plano dan uji dan kemas × 22.000 + unit keluar finishing × 4, × {f(IUPAH[t],2)}) '
      f'+ biaya shift {f(cap["bshift_tot"])}. ' + (f'THR dibayar bulan ini: {f(sum(SD[t][k]["thr_bayar"] for k in K))}.' if int(t[-2:]) == B_THR else ''))
    w()
    w('#### e. Energi, pool, upah langsung, biaya produk (K-28 s.d. K-35)')
    w(f'Pool penyusutan pabrik = penyusutan aset PABRIK {f(_["peny_pabrik"] - (LS[t]["peny"] if S_TUJ == "PABRIK" else 0))} + penyusutan hak guna gudang {f(LS[t]["peny"])} = {f(_["peny_pabrik"])}.')
    w()
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |')
    w('|---|---|---|---|---|---|')
    for g_ in G:
        w(f'| {g_} | {f(_["pool"][g_])} | {f(_["var"][g_])} | {f(_["tet"][g_])} | {f(_["serap"][g_])} | {f(_["gerak"].get(g_, 0))} |')
    w()
    w(f'Bagian mengikuti kegiatan = tarif × jam mesin semua produk {f(cap["jm_tot"],4)} × indeks {f(IINF[t],6)}; jumlah {f(_["gerak_tot"])}. '
      f'Beban kapasitas menganggur = Σ(tetap − terserap) = **{f(_["idle"])}**.')
    w(f'Upah langsung: biaya SDM LANGSUNG {f(_["Ltot"])} − upah variabel {f(cap["uv_tot"])} − shift {f(cap["bshift_tot"])} = sisa {f(_["sisa"])}, dibagi menurut jam orang.')
    w()
    w('| Produk | Bahan | Upah: variabel + shift + sisa | Energi | Overhead pool + kegiatan | Biaya produksi | BDP akhir | Biaya selesai | Biaya/pcs | Beban pokok | Barang jadi akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c = CO[t][p]; u = c['upah']
        w(f'| {p} | {f(c["bahan"])} | {f(u["u1"])} + {f(u["u2"])} + {f(u["u3"])} = {f(u["tot"])} | {f(c["en"]["tot"])} | {f(c["ovh_pool"])} + {f(c["ovh_gerak"])} | '
          f'{f(c["biaya"])} | {f(c["wip1"])} | {f(c["sel"])} | {f(c["cpp"],4)} | {f(c["hpp"])} | {f(c["fg1"])} |')
    w()
    w('BDP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya + BDP awal − BDP akhir; biaya/pcs = (barang jadi awal Rp + selesai) ÷ (stok awal + produksi).')
    w()
    w('#### f. Pendapatan dan laba rugi (K-10 s.d. K-16, K-37, K-40 s.d. K-45, K-100)')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |')
    w('|---|---|---|---|---|---|---|')
    for (p, c), r in x['rev'].items():
        if r['v']:
            w(f'| {p} | {c} | {f(r["kot"])} | {f(r["pot"])} | {f(r["kl"])} | {f(r["ret"])} | {f(r["neto"])} |')
    w()
    w('Penjualan afal = unit rusak × porsi dijual × harga afal: ' + '; '.join(f'{p} {f(PR[t][p]["rusak"])} × {float(g("L3.PRD26.AFAL_JUAL_PCT", p=p)):g} × {f0(g("L3.PRD26.NRV_AFAL", p=p))} = {f(x["afal"][p])}' for p in P) + '.')
    w()
    w(f'- Pendapatan bersih = neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["afal"].values()))} = **{f(x["pend"])}**')
    w(f'- Beban pokok = Σ beban pokok produk {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} = **{f(x["hpp"])}**; laba kotor **{f(x["pend"]-x["hpp"])}**')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} '
      f'+ penyusutan JUAL {f(x["peny_jual"])} + beban kerugian piutang {f(x["bck"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban umum tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan kerja {f(x["imbal"])} '
      f'+ amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {f(x["lain_in"])} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; '
      f'penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**')
    w(f'- Beban keuangan = bunga kredit investasi {f(x["bunga"][BJ[0]])} + bunga rekening koran {f(x["bunga"][REV])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])} (termasuk koreksi kumulatif); PPh tahun berjalan {f(x["pph_ytd"])}; beban pajak kini **{f(x["pph"])}**; '
      f'laba bersih **{f(x["lb"])}**')
    w()
    w('#### g. Pajak dan modal kerja (K-80 s.d. K-96)')
    w(f'- PPN keluaran = (neto {f(sum(x["neto_c"].values()))} + afal {f(sum(x["afal"].values()))}) × 11% = {f(x["ppn_k"])}')
    w(f'- Dasar non-bahan = beban umum tunai {f(x["ga_tot"])} + pool 4–10 dibayar {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} '
      f'+ listing {f(x["listing"])} = {f(x["dasar_lain"])}')
    w(f'- PPN masukan = (beli bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}')
    w(f'- Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setor {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w('- Piutang per kanal = neto × 1,11 × DSO ÷ hari: ' + '; '.join(f'{c} {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C))
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["ovh_tunai"])}) × 5 ÷ {D} = {f(x["akr"])}')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + BDP {f(x["pers_w"])} + barang jadi {f(x["pers_j"])}; dibayar di muka {f(x["prepaid"])}')
    w(f'- Aset modal kerja **{f(x["mka"])}**; liabilitas modal kerja **{f(x["mkl"])}** (utang THR {f(x["thr"])}, gaji {f(x["ug"])}, BPJS {f(x["ubp"])}, bonus {f(x["bon"])}, '
      f'imbalan {f(x["imb"])}, PPh {f(x["pph_akhir"])}, PPN {f(x["ppn_akhir"])})')
    w()
    w('#### h. Arus kas dan neraca (K-102, K-103)')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) '
      f'+ kenaikan liabilitas MK ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**')
    w(f'- Investasi = hasil jual {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**')
    w(f'- Pendanaan sebelum revolver = cair {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f0(KAS_MIN)} → revolver {f(x["rv"])}; '
      f'pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (kas metode langsung {f(x["kas_langsung"])})')
    w(f'- Aset tetap: harga {f(x["fa_h"])} − akumulasi {f(x["fa_ak"])} + AdP {f(x["adp"])}; hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}; '
      f'pinjaman ' + ', '.join(f'{k} {f(v)}' for k, v in x['pin'].items()))
    w(f'- Jumlah aset **{f(x["aset"])}** = liabilitas **{f(x["liab"])}** + ekuitas **{f(x["ek"])}** (modal {f(x["modal"])}, saldo laba {f(x["sl0"])} + {f(x["lb"])} − {f(x["div"])} = {f(x["sl"])})')

# ---------------------------------------------------------------- ringkasan kunci
w()
w('## 4. Ringkasan kunci (dibulatkan ke rupiah, sama dengan `kunci.csv`)')
w()
ku = rd(OUT + '/kunci.csv')
w('| Pos | ' + ' | '.join(T) + ' |')
w('|---|' + '---|' * len(T))
byp = {}
for r in ku: byp.setdefault(r['pos'], {})[r['periode']] = int(r['nilai'])
for pos_, d in byp.items():
    if not pos_.startswith('AKUN:'):
        w(f'| {pos_} | ' + ' | '.join(f0(d[t]) for t in T) + ' |')
w()
w('Baris `AKUN:` di `kunci.csv`: akun neraca = saldo akhir (PPN dan PPh disajikan bruto: `UTANG_PPN` = saldo awal + keluaran − setoran, `PPN_MASUK` = masukan kumulatif; '
  '`UTANG_PPH` = saldo awal + beban pajak kini kumulatif, `PPH25` = angsuran kumulatif); akun laba rugi = kumulatif sejak Januari menurut KEBIJAKAN O.3. '
  'Debit positif, kredit negatif.')
w()
w('## 5. Akun TB revisi 11')
w()
w('BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.3). Tanpa bahan dan tanpa beban kapasitas menganggur.')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |')
w('|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    a_ = sum(CO[t][p]['upah']['tot'] for p in P); b_ = sum(CO[t][p]['en']['tot'] for p in P); d_ = sum(CO[t][p]['ovh'] for p in P)
    _kum -= a_ + b_ + d_
    w(f'| {t} | {f(a_)} | {f(b_)} | {f(d_)} | {f(a_ + b_ + d_)} | {f(_kum)} |')
w()
w('KAPITALISASI_BIAYA nol di paket ini dan tidak ditulis di `kunci.csv`.')
w()
w('Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
