# Membangkitkan KUNCI.md PRD-47 dari hitung.py (angka dibulatkan hanya untuk tampilan).
exec(open('/home/claude/skenario_prd47/kunci/tulis.py').read())   # memuat hitung.py; menulis ulang kunci yang sama

def fmt(v, d=0):
    v = float(F(v))
    s = f"{v:,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pct(v, d=2): return fmt(F(v) * 100, d) + '%'
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-47: plant beton siap pakai dan precast dengan kontrak pasang sendiri (data rekaan)')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` dan `masukan/` apa adanya, dengan skrip sendiri '
  '(`/home/claude/skenario_prd47/kunci/hitung.py`, `tulis.py`, `kunci_md.py`), pecahan presisi penuh. '
  'Pembulatan ke rupiah penuh hanya di `kunci.csv`; `kunci_rinci.csv` enam desimal. Angka di dokumen ini dibulatkan untuk dibaca.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah perusahaan rekaan mengoperasikan satu plant yang membuat beton siap pakai (mutu rendah dan mutu tinggi, dijual per m3 '
  'lewat truk mixer) dan elemen precast (struktur serta pelat dan dinding, per unit). Precast dijual putus ke pelanggan, '
  'dan juga dipasang sendiri oleh perusahaan lewat dua kontrak pasang: kontrak gedung untuk pemilik swasta (nilai langsung '
  'Rp19,5 M, ditandatangani Juni 2026, serah terima Maret 2027) dan kontrak infrastruktur untuk pemilik pemerintah (nilai dari RAB, '
  'ditandatangani Februari 2027; nilai kontraknya terkunci pada nilai Februari, jadi Maret tidak dihitung ulang dari RAP Maret). Semua elemen yang dipasang kontrak dipasok plant pada biaya per unit plant dan dieliminasi. '
  'Biaya SDM pabrik dan penyusutan bertujuan PABRIK dibagi 70% plant dan 30% kontrak. Horizon: Januari sampai Maret 2027, semua bulan BP.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w(f'- Hari kalender {DAYS[T[0]]}/{DAYS[T[1]]}/{DAYS[T[2]]}; hari kerja ' + '/'.join(fmt(HK[t]) for t in T) + '.')
w('- Inflasi per bulan 0,4% / 0,3% / 0,5%; indeks inflasi ' + ' / '.join(fmt(IINF[t], 6) for t in T)
  + '. Kenaikan upah 6% di Januari, indeks upah ' + ' / '.join(fmt(IUPAH[t], 2) for t in T) + '. Skenario kosong.')
w('- Permintaan beton siap pakai (m3): mutu rendah 3.200/2.750/3.450 dengan 1% tertolak; mutu tinggi 2.400/2.050/2.650 dengan 1,5% tertolak. '
  'Precast dijual putus: struktur 140/120/175, pelat dan dinding 320/280/410. Harga 1.150.000; 1.450.000; 6.800.000; 2.950.000.')
w('- Kontrak gedung: rencana 1.200 ereksi struktur, 2.400 ereksi pelat dan dinding, 3.600 sambungan; porsi pasang bulanan 8/8/9%, 10%, 11/12/12%; '
  'VO 40 unit pelat dan dinding di Februari (80% sah). Kontrak infrastruktur: rencana 900/1.600/2.500, porsi pasang Februari 5/3/2% dan Maret 8/6/5%.')
w('- Saldo pembuka 31 Des 2026: kas 6 M, piutang 11,9 M, persediaan plant 4,32 M, aset kontrak gedung 1,13 M, retensi 663 juta, '
  'uang muka kontrak 624 juta, utang bank 10 M (kredit investasi 8 M, rekening koran 2 M), modal 8 M, saldo laba 1,9881 M.')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    pv = PV_[t]; c2 = CO[t]['_']; k7 = KC[t]; cv = CV[t]; x = R[t]
    w()
    w(f'### {t}')
    w()
    w('**Kontrak, volume (K-113, K-120).** Volume terpasang = rencana × porsi bulan + VO:')
    for r in R7:
        w(f'- {r}: ' + '; '.join(f'{i} {fmt(g("L3.PRD47.VOL_PASANG", t, r=r, i=i))} × {pct(g("L3.PRD47.PORSI_PASANG_BULAN", t, r=r, i=i), 0)} + VO {fmt(cv["vo"][(r, i)])} = {fmt(cv["vol"][(r, i)], 2)}' for i in I7))
    w(f'- Pemakaian elemen struktur {fmt(cv["pakai_m"][EL_S], 2)}, elemen pelat dan dinding {fmt(cv["pakai_m"][EL_P], 2)}, '
      f'grout (× 35 × 1,03) {fmt(cv["pakai_m"][GROUT], 2)} satuan.')
    w()
    w('**Plant, volume jual dan produksi (K-10, K-23).**')
    for p in P:
        fg = pv['fg'][p]
        w(f'- {p}: jual ' + ' + '.join(fmt(pv['vol'][(p, c)], 2) for c in C2) + f' = {fmt(pv["jual"][p], 2)}; '
          f'target stok {fmt(fg["target"], 4)}; dihapus {fmt(fg["awal"], 2)} × {pct(g("L3.PRD47.HAPUS_YARD", t, p=p), 1)} = {fmt(fg["hapus"], 4)}; '
          f'produksi = {fmt(pv["jual"][p], 2)} + {fmt(fg["target"], 4)} + {fmt(fg["hapus"], 4)} − {fmt(fg["awal"], 4)} = {fmt(fg["prod"], 4)}; '
          f'input produksi (÷ faktor hilir {fmt(pv["hilir"][(p, BAT)], 6)}) = {fmt(pv["input_prod"][p], 4)}.')
    w()
    w('**Kapasitas (K-20, K-22, K-22a, K-31).** ' + '; '.join(
        f'{s}: jam mesin {fmt(pv["jm_s"][s], 2)} ÷ tersedia {fmt(pv["avail"][s], 2)} = {pct(pv["util"][s])}' for s in S2)
      + f'. Utilisasi penentu {pct(pv["umax"])} ({pv["penentu"]}); faktor serap = min(1; {fmt(pv["umax"], 6)} ÷ 0,75) = {fmt(pv["fs"], 6)}. '
      f'Shift tambahan pencetakan: {fmt(pv["shift"][CET])} shift, biaya {fmt(pv["bshift"][CET])}.')
    w()
    w('**Bahan plant (K-25..K-27).**')
    for m in M2:
        b = pv['bh'][m]
        w(f'- {m}: pakai {fmt(b["use"], 4)}; target {fmt(b["target"], 4)}; beli = {fmt(b["use"], 4)} + {fmt(b["target"], 4)} − {fmt(b["sq"], 4)} = {fmt(b["beli"], 4)} '
          f'× {fmt(b["h"])} = {fmt(b["beli_rp"])}; harga rata = ({fmt(b["sv"])} + {fmt(b["beli_rp"])}) ÷ ({fmt(b["sq"], 4)} + {fmt(b["beli"], 4)}) = {fmt(b["avg"], 4)}; '
          f'saldo akhir {fmt(b["ev"])}.')
    w()
    sl_ = SD[t]['LANGSUNG']
    w(f'**SDM (K-51..K-58).** LANGSUNG: gaji {fmt(sl_["gaji"])} + upah harian (plant {fmt(pv["uvar"])} + shift {fmt(pv["shift_tot"])} + kontrak {fmt(cv["upah_var"])}) '
      f'+ THR {fmt(sl_["thr"])} + bonus {fmt(sl_["bon"])} + BPJS {fmt(sl_["bpjs"])} = {fmt(sl_["tot"])}. '
      + '; '.join(f'{k} {fmt(SD[t][k]["tot"])}' for k in K[1:]) + '.')
    w(f'Penyusutan PABRIK (aset + hak guna) = {fmt(peny_tuj(t, "PABRIK"))}.')
    w()
    w('**Pool plant (K-29..K-32).** ' + '; '.join(f'{g_} {fmt(c2["pool"][g_])}' + (f' + gerak {fmt(c2["gerak"][g_])}' if g_ in c2['gerak'] else '') for g_ in G2)
      + f'. Beban kapasitas menganggur plant = Σ tetap × (1 − {fmt(pv["fs"], 6)}) = {fmt(c2["idle"])}.')
    w(f'Upah langsung plant: LANGSUNG × 0,7 = {fmt(c2["L70"])}; sisa sesudah upah harian dan shift plant = {fmt(c2["sisa"])}, dibagi menurut jam orang ({fmt(c2["jo_tot"], 2)} jam).')
    w()
    w('**Biaya produk plant (K-33..K-35).**')
    for p in P:
        c = CO[t][p]
        w(f'- {p}: bahan {fmt(c["bahan"])} + upah {fmt(c["upah"])} + energi {fmt(c["en"])} + overhead {fmt(c["ovh"])} = {fmt(c["biaya"])}; '
          f'WIP {fmt(c["wip0"])} → {fmt(c["wip1"])}; selesai {fmt(c["sel"])}; biaya per unit = ({fmt(c["fg0"])} + {fmt(c["sel"])}) ÷ '
          f'({fmt(pv["fg"][p]["awal"], 4)} + {fmt(pv["fg"][p]["prod"], 4)}) = {fmt(c["cpp"], 4)}; beban pokok {fmt(c["hpp"])}; afkir {fmt(c["afk"])}; saldo akhir {fmt(c["fg1"])}.')
    w(f'Beban pokok plant = {fmt(c2["hpp_p"])} + idle {fmt(c2["idle"])} + afkir {fmt(c2["afk"])} = {fmt(c2["bp_plant"])}.')
    w()
    w('**Pendapatan plant (K-10a..K-16).** Neto per kanal: ' + '; '.join(f'{c} {fmt(pv["neto_c"][c])}' for c in C2)
      + f'. Penjualan internal (kanal pasokan pada harga transfer = biaya per unit) = {fmt(pv["internal"])}. Biaya kirim = '
      + ' + '.join(f'{fmt(pv["vol_c"][c], 2)} × {fmt(g("L3.PRD47.KIRIM_PER_M3", t, c=c))}' for c in C2[:2]) + f' = {fmt(pv["kirim"])}.')
    w()
    w('**Kontrak (K-110..K-137).**')
    for r in R7:
        w(f'- {r}: RAP = Σ rencana × biaya langsung anggaran/satuan ({", ".join(fmt(k7["blu"][(r, i)], 2) for i in I7)}) + overhead = {fmt(k7["rap"][r])}; '
          f'nilai awal {fmt(k7["nka"][r])}{" (terkunci pada nilai Februari, K-111)" if (r == INF and t == T[2]) else ""}; VO sah {fmt(k7["vo_sah"][r])}; nilai efektif {fmt(k7["nke"][r])}; '
          f'nilai terpasang bulan ini {fmt(k7["ev"][r])}, kumulatif {fmt(k7["ev_kum"][r])} ÷ anggaran termasuk VO {fmt(k7["abl_vo"][r])} = progres {pct(k7["prog"][r])}.')
        w(f'  Biaya = material {fmt(k7["bmat_r"][r])} + upah {fmt(k7["upah_r"][r])} + subkon dan sewa {fmt(k7["subsewa_r"][r])} + overhead lapangan {fmt(k7["ovh_r"][r])} '
          f'+ mobilisasi {fmt(cv["mobil"][r])} = {fmt(k7["biaya"][r])}; biaya kumulatif {fmt(k7["biaya_kum"][r])}; EAC = {fmt(k7["biaya_kum"][r])} + sisa langsung {fmt(k7["sisa_bl"][r])} '
          f'+ sisa overhead {fmt(k7["sisa_ovh"][r])} = {fmt(k7["eac"][r])}; POC = {pct(k7["poc"][r], 4)}; pendapatan kumulatif {fmt(k7["pdpt_kum"][r])}; pendapatan bulan ini {fmt(k7["pdpt"][r])}.')
        w(f'  Termin bruto {fmt(k7["tb"][r])}; uang muka diterima {fmt(k7["umd"][r])}; pelunasan uang muka {fmt(k7["pel"][r])}; retensi ditahan {fmt(k7["retd"][r])}, ditagih {fmt(k7["rett"][r])}; '
          f'dasar piutang {fmt(k7["dpiut"][r])}; dasar PPN {fmt(k7["dppn"][r])}; aset kontrak {fmt(k7["aset_k"][r])}, liabilitas kontrak {fmt(k7["liab_k"][r])}; '
          f'beban pemeliharaan {fmt(k7["peml_b"][r])}.')
    w(f'- Utilisasi sumber daya penentu {pct(cv["umax"])}; faktor serap kontrak {fmt(cv["fs"], 6)}; beban kapasitas menganggur kontrak {fmt(k7["idle"])}; '
      f'beban material usang {fmt(k7["nrv"])}. Beban pokok kontrak = {fmt(k7["bp_kontrak"])}. Tender dan jaminan: ' + '; '.join(f'{c} {fmt(v)}' for c, v in k7['tender'].items()) + '.')
    w()
    w('**Lapis umum (F..N).**')
    w(f'- Pendapatan bersih = plant {fmt(sum(pv["neto_c"].values()))} + kontrak {fmt(sum(k7["pdpt"].values()))} − internal {fmt(x["internal"])} = {fmt(x["pend"])}.')
    w(f'- Beban pokok = plant {fmt(x["bp_plant"])} + kontrak {fmt(x["bp_k"])} − internal {fmt(x["internal"])} = {fmt(x["hpp"])}.')
    w(f'- Beban penjualan = komisi {fmt(x["komisi"])} + promosi {fmt(x["promosi"])} + listing {fmt(x["listing"])} + SDM JUAL {fmt(SD[t]["JUAL"]["tot"])} '
      f'+ penyusutan JUAL {fmt(x["peny_jual"])} + kerugian piutang {fmt(x["bck"])} + beban engine {fmt(x["jual_khusus"])} = {fmt(x["bj"])}.')
    w(f'- Beban umum = beban tunai {fmt(x["ga_tot"])} + SDM UMUM {fmt(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {fmt(x["peny_umum"])} + imbalan {fmt(x["imbal"])} '
      f'+ amortisasi dibayar di muka {fmt(PPD[t]["amort"])} + jasa manajemen {fmt(x["jasa"])} = {fmt(x["bu"])}.')
    w(f'- Lain-lain {fmt(x["lain"])}; laba usaha {fmt(x["ebit"])}; beban keuangan = {fmt(x["bunga_ki"])} + {fmt(x["bunga_rk"])} + sewa {fmt(LS[t]["bunga"])} − {fmt(x["pdpt_bunga"])} = {fmt(x["keu"])}; '
      f'laba sebelum pajak {fmt(x["lsp"])}; PPh tahun berjalan = max(0; {fmt(x["pkp"])}) × 22% = {fmt(x["pph_ytd"])}, beban bulan ini {fmt(x["pph"])}; '
      f'pajak tangguhan {fmt(x["b_pt"])}; laba bersih {fmt(x["lb"])}.')
    w(f'- PPN: keluaran {fmt(x["ppn_k"])}; masukan = (pembelian bersih {fmt(x["beli_bersih"])} + non-bahan {fmt(x["dasar_lain"])} + capex {fmt(x["capex"])}) × 11% × 0,9 = {fmt(x["ppn_m"])}; '
      f'setor {fmt(x["setor"])}; saldo {fmt(x["ppn0"])} → {fmt(x["ppn_akhir"])}. Utang PPh {fmt(x["pph0"])} → {fmt(x["pph_akhir"])}.')
    w(f'- Arus kas operasi {fmt(x["op"])}; investasi {fmt(x["inv"])}; pendanaan sebelum revolver {fmt(x["fin0"])}; kas sebelum revolver {fmt(x["kas_pre"])}; '
      f'revolver {fmt(x["rv"])}; kas akhir {fmt(x["kas0"])} + {fmt(x["op"] + x["inv"] + x["fin"])} = {fmt(x["kas"])} (metode langsung: {fmt(x["kas_langsung"])}).')
    w(f'- Neraca: aset {fmt(x["aset"])} = liabilitas {fmt(x["liab"])} + ekuitas {fmt(x["ek"])}.')
w()
w('## 4. Pemeriksaan sendiri')
w()
w('Semua butir di bawah bernilai nol (presisi penuh): ' + str(len(periksa())) + ' butir, termasuk aset = liabilitas + ekuitas, '
  'kas akhir = kas awal + arus kas bersih, kas metode tidak langsung = kas metode langsung, pool plant dan pool kontrak habis teralokasi ditambah beban menganggur, '
  'upah langsung utuh di kedua engine, mutasi bahan, barang dalam proses, barang jadi (rupiah dan unit), material kontrak, uang muka, retensi, provisi pemeliharaan, '
  'posisi neto kontrak, dan aset tetap. Biaya per unit precast hasil hitung tangan sama dengan harga beli elemen di `isian.csv` sampai selisih < 1e-20 rupiah di ketiga bulan.')
w()
w('| Bulan | Jumlah aset | Liabilitas + ekuitas | Kas akhir |')
w('|---|---|---|---|')
for t in T:
    x = R[t]; w(f'| {t} | {fmt(x["aset"])} | {fmt(x["liab"] + x["ek"])} | {fmt(x["kas"])} |')
w()
w('## 5. Akun BIAYA_DISERAP dan kontrol TB (KEBIJAKAN O.2)')
w()
w('BIAYA_DISERAP = minus biaya konversi plant menurut produksi bulan itu, kumulatif, kredit. KAPITALISASI_BIAYA bernilai nol dan tidak diberi baris di `kunci.csv`.')
w()
w('| Butir | ' + ' | '.join(T) + ' |')
w('|---' * (len(T) + 1) + '|')
for nm, f_ in (('Arus: upah langsung keempat produk (K-33)', lambda t: -DISERAP[t]['upah']), ('Arus: energi proses (K-28)', lambda t: -DISERAP[t]['energi']),
               ('Arus: overhead per produk (K-32)', lambda t: -DISERAP[t]['ovh']), ('Arus bulan itu', lambda t: -sum(DISERAP[t].values())),
               ('Saldo BIAYA_DISERAP', lambda t: -sum(sum(DISERAP[u].values()) for u in T[:T.index(t) + 1])),
               ('Jumlah akun neraca', lambda t: KONTROL[t][0]), ('Jumlah akun laba rugi', lambda t: KONTROL[t][1]),
               ('Minus laba bersih kumulatif', lambda t: -KONTROL[t][2]), ('Saldo akun IDLE', lambda t: KONTROL[t][3]),
               ('Selisih kontrol laba rugi', lambda t: KONTROL[t][1] + KONTROL[t][2] - KONTROL[t][3])):
    w('| ' + nm + ' | ' + ' | '.join(fmt(f_(t)) for t in T) + ' |')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
