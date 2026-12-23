# Bangkitkan KUNCI.md PRD-15 dari hitung.py.
from fractions import Fraction as F
_ns = {'__name__': 'hitung'}
exec(open('/home/claude/skenario_prd15/kunci/hitung.py', encoding='utf-8').read(), _ns)
globals().update({k: v_ for k, v_ in _ns.items() if not k.startswith('__')})

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return f"{float(F(x)) * 100:.4g}%"
def r6(x): return f"{float(F(x)):.6f}".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-15: pabrik keramik rekaan dua lini (ubin E3 dan sanitasi E2)')
w()
w('Disusun dari `KEBIJAKAN.md` PRD-15, `KONTRAK.md`, daftar pos (`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  '`DAFTAR-INPUT.csv`) dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, isi `paket/` '
  'atau `tertutup/`, maupun keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd15/kunci/hitung.py` (pecahan presisi penuh); '
  'angka di dokumen ini dibulatkan untuk tampilan (titik ribuan, koma desimal), dan hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik keramik rekaan dengan dua lini dalam satu entitas. **Lini ubin (E3)** membuat ubin keramik dan ubin granit porselen (m² setara) '
  'melalui lima tahap: giling dan spray dryer, press, glasir dan dekorasi, kiln, sortir. Sortir menghasilkan ubin grade kedua dan afal sebagai produk ikutan. '
  'Stok barang jadi awal ubin besar, sehingga produksi Januari rendah dan press menganggur (beban kapasitas menganggur); Februari press kurang jam dan '
  'satu shift tambahan dibuka. **Lini sanitasi (E2)** membuat kloset, wastafel dan perlengkapan, serta paket kloset dan ubin proyek (buah) melalui '
  'slip casting, pengeringan, glasir, pembakaran, dan sortir; unit reject sebagian dijual sebagai produk KW. Paket proyek memakai 3 m² ubin lantai yang '
  'dibeli dari lini ubin pada harga transfer neto Rp49.600/m² (penjualan internal yang dieliminasi). Sortir sanitasi membuka shift tambahan Februari dan Maret.')
w()
w('Lapis umum: biaya SDM pabrik dan penyusutan pabrik dibagi 60% ke E3 dan 40% ke E2. Kiln sanitasi baru dibangun Januari–Februari dan siap Februari; '
  'gudang barang jadi disewa mulai Februari (PSAK 116); truk pengiriman dijual Maret dengan rugi kecil; THR dibayar Maret; dividen Rp600 juta di Maret. '
  'Kas lebih di Januari melunasi rekening koran; Maret kas turun ke bawah minimum dan rekening koran ditarik lagi. Skenario dasar, tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |')
w('|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {f(v("L1.1.HARI_LIBUR", t), 0)} | {f(HK[t], 0)} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} |')
w()
w('### Penjualan E3 (m²) dan E2 (buah)')
w('| Engine | Produk | Kanal | Volume Jan / Feb / Mar | Harga | Potongan | Klaim | Retur |')
w('|---|---|---|---|---|---|---|---|')
for p in P3:
    for c in C3:
        vs = [REV3[t][(p, c)]['vol'] for t in T]
        if any(vs):
            w(f'| E3 | {p} | {c} | {" / ".join(f(x) for x in vs)} | {f(HSERI[p], 0)} | {pc(v("L3.PRD15.TRADE_E3", c=c))} | '
              f'{pc(v("L2.E3.KLAIM_PCT", p=p, c=c))} | {pc(v("L3.PRD15.RETUR_E3", p=p, c=c))} |')
for p in P2:
    for c in C2:
        vs = [REV2[t][(p, c)]['vol'] for t in T]
        if any(vs):
            w(f'| E2 | {p} | {c} | {" / ".join(f(x, 0) for x in vs)} | {f(v("L2.E2.HARGA", p=p, c=c), 0)} | {pc(v("L3.PRD15.TRADE_E2", c=c))} | '
              f'{pc(v("L2.E2.KLAIM_PCT", p=p, c=c))} | {pc(v("L3.PRD15.RETUR_E2", p=p, c=c))} |')
w()
w('Harga ubin = harga dasar seri × (1 + premi): keramik 62.000 × 1 = 62.000; granit 100.000 × 1,15 = 115.000, sama untuk semua kanal (K-10). '
  'Kanal transfer: potongan 20%, harga neto 49.600/m², porsi internal 1 (tanpa piutang, tanpa PPN keluaran). Ongkos kirim per unit: toko 1.800, proyek 2.500; '
  'komisi toko 1,5%; promosi dasar Rp220 juta × indeks inflasi; listing toko Rp20 juta/bulan. Hari piutang toko 40, proyek 45; cadangan 1,5% dan 2%.')
w()
w('### Produksi E3')
w('| Produk | Rendemen giling / press / glasir / kiln / sortir | Hilir giling (hasil kali) | Hari stok jadi | Hari WIP |')
w('|---|---|---|---|---|')
for p in P3:
    w(f'| {p} | {" / ".join(str(float(REND3[(p, s)])) for s in S3)} | {float(HIL3[(p, S3[0])]):.9f} | {f(v("L2.E3.DIO_JADI", p=p), 0)} | {float(v("L2.E3.HARI_WIP", p=p))} |')
w()
w('| Tahap | Shift | Henti | Basis upah | Jam mesin/m² (keramik; granit) | Jam orang/m² (keramik; granit) |')
w('|---|---|---|---|---|---|')
for s in S3:
    w(f'| {s} | {f(v("L2.E3.SHIFT", s=s), 0)} | {pc(HENTI3[s])} | {BASIS3[s]} | {float(JM3[(P3[0], s)])}; {float(JM3[(P3[1], s)])} | {float(JO3[(P3[0], s)])}; {float(JO3[(P3[1], s)])} |')
w()
w('### Produksi E2')
w('| Produk | Reject slip / kering / glasir / bakar / sortir | Faktor hilir slip | Daur slip | KW porsi × harga | Hari stok jadi | Hari WIP |')
w('|---|---|---|---|---|---|---|')
for p in P2:
    w(f'| {p} | {" / ".join(pc(REJ2[(p, s)]) for s in S2)} | {float(HIL2[(p, S2[0])]):.9f} | {pc(DAUR2[p])} | '
      f'{pc(v("L3.PRD15.GRADE_B_E2", p=p))} × {f(v("L3.PRD15.NRV_B_E2", p=p), 0)} | {f(v("L2.E2.DIO_JADI", p=p), 0)} | {f(v("L2.E2.HARI_WIP", p=p), 0)} |')
w()
w('### Bahan')
w('| Engine | Bahan | Harga landed Jan / Feb / Mar | Harga bahan Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |')
w('|---|---|---|---|---|---|---|')
for m in M3:
    w(f'| E3 | {m} | {" / ".join(f(LANDED3[t][m]) for t in T)} | {" / ".join(f(HB3[t][m]) for t in T)} | {f(v("L3.PRD15.HARI_STOK_E3", m=m), 0)} | '
      f'{f(sa("L2.E3.STOK_UNIT", m=m), 0)} | {f(sa("L2.E3.SALDO_BAHAN", m=m), 0)} |')
for m in M2:
    w(f'| E2 | {m} | {" / ".join(f(LANDED2[t][m]) for t in T)} | {" / ".join(f(HB2[t][m]) for t in T)} | {f(v("L3.PRD15.HARI_STOK_E2", m=m), 0)} | '
      f'{f(sa("L2.E2.STOK_UNIT", m=m), 0)} | {f(sa("L2.E2.SALDO_BAHAN", m=m), 0)} |')
w()
w('Harga bahan E3 = harga landed ÷ (1 − susut terima) (K-25); harga landed E2 sudah dibagi susut (K-125). Resep body E3 per m² masuk: '
  + '; '.join(f'{p} ' + ', '.join(f'{m} {float(RESEP_MASUK3[(p, m)])}' for m in M3 if RESEP_MASUK3[(p, m)]) for p in P3)
  + f'; porsi daur ulang body keramik {float(REWORK3[P3[0]])}, granit {float(REWORK3[P3[1]])}. Resep E2 per unit dituang (dikali 1 − daur slip): '
  + '; '.join(f'{p} ' + ', '.join(f'{m} {float(RESEP2[(p, m)]):.6g}' for m in M2 if RESEP2[(p, m)] and BASISPAKAI2[m] != "BAGUS") for p in P2)
  + '; ubin lantai 3 m² per paket bagus (basis BAGUS).')
w()
w('### SDM, aset, pendanaan, pajak')
w('| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Dasar upah (× 1,05) |')
w('|---|---|---|---|---|')
for k in K:
    w(f'| {k} | {f(SD[T[0]][k]["hc"], 0)} | {f(v("L1.9.GAJI_POKOK", k=k) + v("L1.9.TUNJANGAN", k=k), 0)} | {pc(v("L1.9.LEMBUR_PCT", k=k))} | {f(SD[T[0]][k]["dasar"], 0)} |')
w()
w('THR dan bonus faktor 1 (diakru 1/12 per bulan; THR dibayar Maret, bonus Desember). BPJS: Kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 juta). '
  'Utang gaji 5 hari, utang BPJS 10 hari, akrual 5 hari, hari utang bahan dan utang lain 20. Tarif jam harian 24.000; borongan sortir ubin 450/m², slip casting 9.000/unit keluar. '
  'Aset: lini press dan kiln (16 miliar, umur 180 bulan, mulai 2021-01), kiln sanitasi baru (capex 700 juta Januari + 450 juta Februari, siap Februari, sisa 100 juta, umur 120), '
  'truk pengiriman (900 juta, sisa 150 juta, umur 96, dijual Maret Rp520 juta), peralatan kantor (90 juta, umur 36). Sewa gudang 45 juta/bulan 24 bulan, diskonto 12%/tahun, mulai Februari. '
  'Kredit investasi 6 miliar 12% (angsuran 110 juta/bulan); rekening koran 600 juta 15%, plafon 3 miliar, kas minimum 1,2 miliar. PPN 11%, porsi PPN masukan 90%; PPh 22%, '
  'koreksi fiskal 8 juta/bulan, PPh 25 110 juta/bulan. Biaya dibayar di muka: saldo awal 24 juta (÷ 12 bulan) dan bayar 48 juta Januari (÷ 12 bulan).')
w()

for t in T:
    nb = NB[t]; x = R[t]; c3 = CAP3[t]; c2 = CAP2[t]
    w(f'## 3.{ti(t) + 1} Langkah hitung {nb} 2027')
    w()
    w('### E3: rencana produksi, rendemen, kapasitas (K-20..K-23)')
    for p in P3:
        r = PR3[t][p]
        w(f'- **{p}**: jual {f(r["jual"])} m²; target stok = jual bulan berikut {f(JUAL3[nxt(t)][p])} × {f(v("L2.E3.DIO_JADI", p=p), 0)} ÷ {DAYS[t]} = {f(r["target"])}; '
          f'produksi = {f(r["jual"])} + {f(r["target"])} − {f(r["awal"])} = **{f(r["prod"])}**; input produksi = produksi ÷ {float(HIL3[(p, S3[0])]):.9f} = **{f(r["inp"])}**; '
          f'masuk sortir {f(r["masuk"]["sortir"])}; stok akhir {f(r["akhir"])}.')
    w()
    w('| Tahap | Jam tersedia | Jam mesin | Utilisasi |')
    w('|---|---|---|---|')
    for s in S3: w(f'| {s} | {f(c3["avail"][s])} | {f(c3["jm_s"][s])} | {r6(c3["util"][s])} |')
    sp = c3['shift']['press']
    w()
    w(f'Utilisasi penentu E3 = {r6(c3["umax"])}; faktor serap = min(1; {r6(c3["umax"])} ÷ 0,85) = **{r6(c3["fs"])}**. Shift tambahan press: kekurangan jam '
      f'{f(sp["kurang"])} ÷ jam per shift {f(sp["jps"])} → dibuka {f(sp["buka"], 0)} → biaya {f(sp["biaya"])}.')
    w()
    w('### E3: ikutan (K-23a, K-23b, K-15)')
    for b in B3:
        k_ = IK[t][b]
        w(f'- **{b}**: terbentuk {f(k_["terbentuk"])} m² × NRV {f(VB[t][b]["nrv"])} = {f(k_["masuk_rp"])}; target stok {f(k_["target"])}; terjual = {f(k_["sq"])} + {f(k_["terbentuk"])} − {f(k_["target"])} = {f(k_["jual"])}; '
          f'nilai rata-rata = ({f(k_["sv"])} + {f(k_["masuk_rp"])}) ÷ ({f(k_["sq"])} + {f(k_["terbentuk"])}) = {f(k_["avg"])}; beban pokok {f(k_["hpp"])}; '
          f'pendapatan {f(k_["jual"])} × {f(VB[t][b]["hj"], 0)} = {f(k_["pdpt"])}; beban olah jual {pc(VB[t][b]["pct"])} = {f(k_["olah"])}; saldo akhir {f(k_["ev"])}.')
    w(f'- Kredit ikutan: ' + '; '.join(f'{p} {f(KREDIT3[t][p])}' for p in P3) + '.')
    w()
    w('### E3: bahan (K-24..K-27)')
    w('| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|')
    for m in M3:
        bh = BH3[t][m]
        w(f'| {m} | {f(bh["use"])} | {f(bh["target"])} | {f(bh["beli"])} | {f(bh["h"])} | {f(bh["beli_rp"])} | {f(bh["avg"])} | {f(bh["use_rp"])} | {f(bh["ev"])} |')
    w()
    w('### E3: overhead, upah, biaya produk (K-28..K-37)')
    _ = CO3[t]['_']
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |')
    w('|---|---|---|---|---|---|')
    for g in G3: w(f'| {g} | {f(_["pool"][g])} | {f(_["var"][g])} | {f(_["tet"][g])} | {f(_["serap"][g])} | {f(_["keg"].get(g, 0))} |')
    w()
    w(f'Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **{f(_["idle"])}**. Upah harian dan borongan E3 = {f(UV3[t]["tot"])} '
      f'(jam orang glasir × 24.000 + m² keluar sortir × 450, × 1,05). SDM LANGSUNG total {f(SD[t]["LANGSUNG"]["tot"])} × 0,6 = {f(SD[t]["LANGSUNG"]["tot"] * PB3)}, '
      f'dibagi jam orang (keramik {f(c3["jo_p"][P3[0]])}, granit {f(c3["jo_p"][P3[1]])}).')
    w()
    w('| Produk | Bahan | Upah | Energi | Overhead | − Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/m² | Beban pokok | Barang jadi akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P3:
        o = CO3[t][p]
        w(f'| {p} | {f(o["bahan"])} | {f(o["upah"])} | {f(o["en"])} | {f(o["ovh"])} | {f(o["kredit"])} | {f(o["biaya"])} | {f(o["wip1"])} | {f(o["sel"])} | {f(o["cpp"])} | {f(o["hpp"])} | {f(o["fg1"])} |')
    w()
    w(f'Beban pokok E3 = produk {f(sum(CO3[t][p]["hpp"] for p in P3))} + menganggur {f(_["idle"])} + ikutan {f(sum(IK[t][b]["hpp"] for b in B3))} = **{f(BP3[t])}**. '
      f'Penjualan internal (neto kanal transfer) = **{f(INTERNAL3[t])}**.')
    w()
    w('### E2: rencana produksi, stasiun, kapasitas, KW (K-120..K-123, K-115)')
    for p in P2:
        r = PR2[t][p]
        w(f'- **{p}**: jual {f(r["jual"], 0)}; target {f(r["target"])}; produksi = {f(r["jual"], 0)} + {f(r["target"])} − {f(r["awal"])} = **{f(r["prod"])}**; '
          f'unit dituang = produksi ÷ {float(HIL2[(p, S2[0])]):.9f} = **{f(r["inp"])}**; reject {f(r["reject"])}; KW = {f(r["reject"])} × {pc(v("L3.PRD15.GRADE_B_E2", p=p))} × '
          f'{f(v("L3.PRD15.NRV_B_E2", p=p), 0)} = {f(KW2[t][p])}; stok akhir {f(r["akhir"])}.')
    w()
    w('| Stasiun | Jam tersedia | Jam mesin | Utilisasi |')
    w('|---|---|---|---|')
    for s in S2: w(f'| {s} | {f(c2["avail"][s])} | {f(c2["jm_s"][s])} | {r6(c2["util"][s])} |')
    ss = c2['shift']['sortir sanitasi']
    w()
    w(f'Utilisasi penentu E2 = {r6(c2["umax"])}; faktor serap = **{r6(c2["fs"])}**. Shift sortir sanitasi: kekurangan {f(ss["kurang"])} ÷ {f(ss["jps"])} → dibuka {f(ss["buka"], 0)} → biaya {f(ss["biaya"])}, '
      'dibagi menurut jam mesin sortir: ' + '; '.join(f'{p} {f(c2["shift_p"][p])}' for p in P2) + '.')
    w()
    w('### E2: bahan (K-124..K-127)')
    w('| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |')
    w('|---|---|---|---|---|---|---|---|---|')
    for m in M2:
        bh = BH2[t][m]
        w(f'| {m} | {f(bh["use"])} | {f(bh["target"])} | {f(bh["beli"])} | {f(bh["h"])} | {f(bh["beli_rp"])} | {f(bh["avg"])} | {f(bh["use_rp"])} | {f(bh["ev"])} |')
    w()
    w('### E2: overhead, upah, biaya produk (K-128..K-137)')
    _ = CO2[t]['_']
    w('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |')
    w('|---|---|---|---|---|---|')
    for g in G2: w(f'| {g} | {f(_["pool"][g])} | {f(_["var"][g])} | {f(_["tet"][g])} | {f(_["serap"][g])} | {f(_["keg"].get(g, 0))} |')
    w()
    u = UP2[t]
    w(f'Upah E2: SDM LANGSUNG × 0,4 = {f(u["L"])}; butir 1 (jam orang pengeringan × 24.000 + unit keluar slip casting × 9.000, × 1,05) = {f(UV2[t]["tot"])} '
      f'(' + '; '.join(f'{p} {f(UV2[t]["p"][p])}' for p in P2) + f'); butir 2 shift {f(c2["shift_tot"])}; sisa = {f(u["L"])} − {f(UV2[t]["tot"])} − {f(c2["shift_tot"])} = {f(u["sisa"])}, '
      'dibagi jam orang: ' + '; '.join(f'{p} {f(u["b3"][p])}' for p in P2) + '.')
    w()
    w('| Produk | Bahan | Upah | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya/buah | Beban pokok | Barang jadi akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P2:
        o = CO2[t][p]
        w(f'| {p} | {f(o["bahan"])} | {f(o["upah"])} | {f(o["en"])} | {f(o["ovh"])} | {f(o["biaya"])} | {f(o["wip1"])} | {f(o["sel"])} | {f(o["cpp"])} | {f(o["hpp"])} | {f(o["fg1"])} |')
    w()
    w(f'Beban pokok E2 = {f(BP2[t])} (beban menganggur E2 {f(_["idle"])}).')
    w()
    w('### SDM (K-51..K-58)')
    w('| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["thr"])} | {f(s_["bon"])} | {f(s_["bpjs"])} | {f(s_["tot"])} | {f(s_["ug"])} | {f(s_["ub"])} | {f(s_["thr_ak"])} |')
    w()
    w(f'Upah harian LANGSUNG = upah E3 {f(UV3[t]["tot"])} + shift E3 {f(c3["shift_tot"])} + upah E2 {f(UV2[t]["tot"])} + shift E2 {f(c2["shift_tot"])} = {f(SD[t]["LANGSUNG"]["harian"])}.')
    w()
    w('### Laba rugi (K-100, K-142)')
    w(f'- Pendapatan neto per kanal (sebelum eliminasi): ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + '.')
    w(f'- Pendapatan bersih = {f(sum(x["neto_c"].values()))} + ikutan {f(x["pdpt_ik"])} + KW {f(x["pdpt_kw"])} − internal {f(x["internal"])} = **{f(x["pend"])}**.')
    w(f'- Beban pokok = E3 {f(BP3[t])} + E2 {f(BP2[t])} − internal {f(x["internal"])} = **{f(x["hpp"])}**; laba kotor **{f(x["pend"] - x["hpp"])}**.')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} (unit ' + ', '.join(f'{c} {f(x["unit_c"][c])}' for c in C) + f') + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} '
      f'+ SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(PENY_TUJ[t]["JUAL"])} + kerugian piutang {f(x["bck"])} + olah jual ikutan {f(x["olah"])} = **{f(x["bj"])}**.')
    w(f'- Beban umum = GA {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(PENY_TUJ[t]["UMUM"])} + imbalan {f(x["imbal"])} + amortisasi dibayar di muka {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(v("L1.15.LAIN_LAIN", t))} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}.')
    w(f'- Beban keuangan = bunga ' + ' + '.join(f'{fn} {f(x["bunga"][fn])} (saldo {f(x["pinj0"][fn])})' for fn in FAS) + f' + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])} × 22% = PPh tahun berjalan {f(x["pph_ytd"])}; beban pajak kini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**.')
    w()
    w('### Pajak, modal kerja, kas, neraca')
    w(f'- PPN keluaran = (dasar ' + ' + '.join(f(x["dasar_c"][c]) for c in C) + f' + sampingan {f(x["pdpt_ik"] + x["pdpt_kw"])}) × 11% = {f(x["ppn_k"])}.')
    w(f'- Pembelian bersih = E3 {f(x["beli3"])} + E2 {f(x["beli2"])} − internal {f(x["internal"])} = {f(x["beli_bersih"])}; dasar non-bahan = GA {f(x["ga_tot"])} + overhead tunai E3 {f(x["tunai3"])} + E2 {f(x["tunai2"])} '
      f'+ kirim + promosi + listing + olah ikutan = {f(x["dasar_lain"])}; capex {f(x["capex"])}; PPN masukan = jumlah × 11% × 90% = {f(x["ppn_m"])}.')
    w(f'- Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setor {f(x["setor"])} = **{f(x["ppn_akhir"])}**; utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = **{f(x["pph_akhir"])}**.')
    w(f'- Piutang: ' + '; '.join(f'{c} {f(x["piut"][c])} (cadangan {f(x["ckpn"][c])})' for c in C) + f'. Utang bahan {f(x["ub"])}; utang lain {f(x["ul"])}; akrual {f(x["akr"])}.')
    w(f'- Persediaan: bahan {f(x["pers_b"])}, WIP {f(x["pers_w"])}, barang jadi {f(x["pers_j"])}, ikutan {f(x["pers_i"])}. Biaya dibayar di muka {f(x["prepaid"])}.')
    w(f'- Aset modal kerja **{f(x["mka"])}** (bulan lalu {f(x["mka0"])}); liabilitas modal kerja **{f(x["mkl"])}** (bulan lalu {f(x["mkl0"])}).')
    w(f'- Arus kas operasi = {f(x["lb"])} + {f(x["peny_tot"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**; '
      f'investasi = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**; pendanaan sebelum rekening koran = − angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; terhadap kas minimum {f(x["kmin"])} → rekening koran {f(x["rv"])}; '
      f'pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (cek metode langsung: {f(x["kas_langsung"])}).')
    w(f'- Aset tetap: harga {f(x["fa_h"])}, akumulasi {f(x["fa_ak"])}, AdP {f(x["adp"])}; aset hak guna {f(x["rou"])}; liabilitas sewa {f(x["liab_sewa"])}; pinjaman ' + ', '.join(f'{fn} {f(x["pinj"][fn])}' for fn in FAS) + '.')
    w(f'- Jumlah aset **{f(x["aset"])}** = liabilitas **{f(x["liab"])}** + ekuitas **{f(x["ek"])}** (modal {f(x["modal"])} + saldo laba {f(x["sl"])}).')
    w()

w('## 4. Pemeriksaan')
w()
w(f'Neraca pembuka: jumlah `tb_awal.csv` = {f(OPEN_CHECK["tb"])}; aset − liabilitas − ekuitas pembuka = {f(OPEN_CHECK["bs"])}.')
w()
w('| Bulan | Aset − (liab + ekuitas) | Kas tidak langsung − kas langsung | Cek alokasi overhead E3 | Cek alokasi overhead E2 | Upah E2 utuh | Upah E3 utuh |')
w('|---|---|---|---|---|---|---|')
for c in CHECK:
    w(f'| {c["t"]} | {f(c["bs"])} | {f(c["kas_langsung"])} | {f(c["alok3"])} | {f(c["alok2"])} | {f(c["upah2"])} | {f(c["upah3"])} |')
w()
w('Pembelian ubin lantai E2 (Rp) sama dengan penjualan internal E3 di ketiga bulan: '
  + '; '.join(f'{t} {f(BH2[t]["ubin lantai paket proyek"]["beli_rp"])} lawan {f(INTERNAL3[t])}' for t in T) + '.')
w()
w('## 5. Akun TB `BIAYA_DISERAP` (revisi 11, O.2)')
w()
w('Isi per bulan = jumlah atas semua produk kedua engine dari upah langsung + energi proses + overhead per produk. Tanpa bahan, kredit ikutan, perubahan barang dalam proses, dan beban menganggur. Kredit, ditulis negatif, kumulatif.')
w()
w('| Bulan | E3 upah | E3 energi | E3 overhead | E2 upah | E2 energi | E2 overhead | Isi bulan itu | Uji jalan kedua (O.2, Pemeriksaan) | Saldo `AKUN:BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    _k = biaya_diserap(t)['E3'] + biaya_diserap(t)['E2']; _kum += sum(_k)
    w(f'| {t} | ' + ' | '.join(f(x_) for x_ in _k) + f' | {f(sum(_k))} | {f(biaya_diserap_uji(t))} | **{f(-_kum)}** |')
w()
w('Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open('/home/claude/backtest/PRD-15/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
