# Membangkitkan KUNCI.md OPS-50 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops50/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def plus(terms, f=n0):
    terms = list(terms)
    return ' + '.join(f(t_) for t_ in terms) if terms else '0'
SH = dict(zip(P, ['AL', 'PP', 'MB', 'KA', 'KR']))

w('# KUNCI OPS-50: skenario rekaan laboratorium pengujian dan kalibrasi (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-50 (revisi 10) dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan lini jasa: AL = uji air dan lingkungan, PP = uji pangan dan pakan, MB = uji mikrobiologi, KA = kalibrasi alat, KR = pemeriksaan klinik rujukan.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah laboratorium pengujian rekaan menjual **parameter uji** (satu jenis pengukuran atas satu sampel) di lima lini jasa kepada empat jenis pelanggan. Sampel masuk, sebagian ditolak karena tidak layak, sisanya dikali jumlah parameter per sampel. Tenaga langsung 47 orang bulanan dibagi ke analis laboratorium, petugas sampling, dan penyelia mutu, ditambah 4 pekerja harian. Kontrol mutu, pekerjaan ulang, dan jam tunggu menambah jam tanpa menambah tagihan.')
w()
w('Januari: upah naik 6%, uang muka instansi pemerintah melebihi pendapatannya sehingga seluruh pendapatan bulan itu diakui dari uang muka, rekening koran lunas, dan pembangunan peralatan baru dimulai. Februari: bulan pendek, utilisasi analis di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; peralatan baru siap pakai, sewa gedung dimulai, bonus dibayar, modal disetor. Maret: volume puncak, utilisasi analis di atas 100% jam reguler, THR dan dividen dibayar, kendaraan pemasaran dilepas dengan laba, rekening koran ditarik sampai kas minimum, dan saldo pajak tangguhan menjadi negatif.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 (porsi internal, harga USD) kosong.')
w()
w('### Peran (K-10)')
tb(['Peran', 'Porsi orang LANGSUNG', 'Pekerja harian', 'Jam kerja per hari', 'Hari tidak hadir per orang', 'Jam lembur terencana'],
   [[r, pc(PORSI_PERAN[r]), q(HARIAN_R[r]), q(JAM_SHIFT[r]), q(ABSEN[r]), q(LEMBUR_JAM[r])] for r in RR])
w('### Instrumen (K-11) dan jam run per parameter (K-22)')
tb(['Instrumen', 'Unit', 'Jam operasi per unit per hari', 'Jam kalibrasi per bulan', 'Jam henti Jan / Feb / Mar'] + [SH[p] for p in P],
   [[s, q(UNIT_ALAT[s]), q(JAM_OP_ALAT[s]), q(KALIB[s][0]), tri(HENTI[s])] + [q(JAM_RUN[(p, s)]) for p in P] for s in S])
w('### Lini jasa: jam, mutu, perjalanan (K-12, K-15, K-20, K-26, K-27, K-29)')
tb(['Lini', 'Parameter per sampel', 'Tolak sampel', 'Preparasi per sampel (jam)', 'Run analis per parameter (jam)', 'Verifikasi per parameter (jam)', 'Sampel per order', 'Sampling per order (jam)', 'Km per order', 'Biaya per km', 'QC / sampel per batch', 'Ulang batch + ulang hasil', 'Porsi tunggu', 'Perjalanan ditagih ulang', 'Subkontraktor per parameter', 'Biaya langsung lain', 'Luas m²'],
   [[SH[p], q(PPS[p]), pc(TOLAK_S[p]), q(PREP[p]), q(RUN_A[p]), q(VERIF[p]), q(SPO[p]), q(JSO[p]), q(KM_ORDER[p]), n0(BIAYA_KM[p]),
     f"{q(S_QC[p])} / {q(S_BATCH[p])}", f"{pc(UL_B[p])} + {pc(UL_H[p])}", pc(TUNGGUP[p]), pc(DINAS_TAGIH[p]), n0(SUBKON_UNIT.get(p, 0)),
     ', '.join(f'{NB[t]} {n0(v)}' for (pp, t), v in BIAYA_LAIN.items() if pp == p) or '0', q(LUAS[p])] for p in P])
w('### Sampel, harga, potongan (K-12..K-14)')
tb(['Lini', 'Pelanggan', 'Sampel dikirim Jan / Feb / Mar', 'Ditolak kapasitas (parameter)', 'Tanpa tagihan (parameter)', 'Harga per parameter', 'Diskon kontrak', 'Potongan SLA'],
   [[SH[p], c, tri(SAMPEL[(p, c)]), tri(TOLAK[(p, c)]), tri(VTT[(p, c)]), n0(HARGA[(p, c)]), pc(DISKON[(p, c)]), pc(SLA[(p, c)])] for p in P for c in C if HARGA[(p, c)]])
w('Kombinasi lini × pelanggan yang tidak tampil tidak punya isian dan bernilai nol.')
w()
w('### Jenis pelanggan (K-18, K-19, lapis umum)')
tb(['Jenis', 'Hari belum ditagih', 'Uang muka kontrak diterima Jan / Feb / Mar', 'Aset kontrak awal', 'Liabilitas kontrak awal', 'Hari piutang', 'Cadangan', 'Porsi kena PPN', 'Komisi', 'Listing per bulan', 'Beban penjualan khusus'],
   [[c, q(HARI_BELUM_TAGIH[c]), tri(UM_KONTRAK[c]), n0(O['aset_kontrak'][c]), n0(O['liab_kontrak'][c]), q(DSO[c]), pc(CKPN_PCT.get(c, 0)),
     pc(PKENA[c]), pc(KOMISI_PCT.get(c, 0)), n0(LISTING.get(c, 0)), tri(BEBAN_JUAL_LAIN[c])] for c in C])
w('### Bahan (K-23..K-25)')
tb(['Bahan', 'Kedaluwarsa', 'Hari stok', 'Harga beli Jan / Feb / Mar', 'Stok awal', 'Saldo awal Rp'], [[m, pc(SELISIH[m]), q(DIO[m]), tri(HARGA_LOKAL[m]), q(O['stok'][m]), n0(O['pers'][m])] for m in M])
tb(['Lini', 'Reagen per sampel', 'Standar per parameter', 'Injeksi per parameter', 'Gas per injeksi', 'Kolom per injeksi'], [[SH[p], q(REAGEN[p]), q(STD[p]), q(INJ[p]), q(GAS_I[p]), q(KOL_I[p])] for p in P])
w(f'Hari uang muka dinas {q(HARI_UM_DINAS)} (saldo awal {n0(O["um_dinas"])}). Porsi dikapitalisasi {tri(PORSI_KAPITAL, pc)}, masa amortisasi {q(MASA_AMORT)} bulan, saldo awal aset pengembangan {n0(O["pengembangan"])} (sisa masa kosong, jadi tidak diamortisasi).')
w()
w('### Pool biaya layanan (K-29..K-31)')
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif Jan / Feb / Mar', 'Basis tarif', 'Porsi variabel', 'Basis alokasi'],
   [[jj + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g]) if g in POOL_TARIF else '-',
     {'orang': 'jam orang', 'alat': 'jam instrumen'}[TARIF_BASIS[g]] if g in TARIF_BASIS else '-', pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong',
     {'orang': 'jam orang', 'alat': 'jam instrumen', 'unit': 'unit dikerjakan', 'luas': 'luas area'}[POOL_BASIS[g]]] for jj, g in enumerate(G)])
w(f'Utilisasi kapasitas normal {pc(KAPN)}. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp {n0(TARIF_JAM)} (harga Des 2026).')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, q(HC[k]), n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Hari akrual {HAKR}; hari utang bahan {DPO_B}; hari utang lain {DPO_L}. Uang muka pemasok akhir bulan {tri(UM_PEMASOK)}. Uang muka pelanggan lapis umum kosong (K-93).')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], q(AS[a_][1]), n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])}, masa manfaat {MASA_MANFAAT} bulan. Provisi: beban {tri([PROVISI_BEBAN.get(t, 0) for t in T])}; pemakaian Februari Rp {n0(PROVISI_PAKAI["2027-02"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"][KI])}, bunga {pc(BUNGA[KI])}, angsuran {tri([ANGSURAN.get(t, 0) for t in T])}, tanpa pencairan. Rekening koran: saldo awal Rp {n0(O["pinjaman"][RKN])}, bunga {pc(BUNGA[RKN])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Setoran modal Februari Rp {n0(SETOR_MODAL["2027-02"])}; dividen Maret Rp {n0(DIVIDEN["2027-03"])}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal Rp {n0(KOREKSI)} per bulan; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 Rp {n0(PPH25)} per bulan; PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
rows = [['Kas', n0(O['kas'])]] + [[f'Piutang usaha {c}', n0(O['piutang'][c])] for c in C] + [[f'Cadangan kerugian {c}', n0(-O['ckpn'][c])] for c in C]
rows += [[f'Persediaan {m}', n0(O['pers'][m])] for m in M] + [[f'Aset kontrak {c}', n0(O['aset_kontrak'][c])] for c in C]
rows += [['Uang muka dinas', n0(O['um_dinas'])], ['Uang muka pemasok', n0(O['um_pemasok'])], ['Biaya dibayar di muka', n0(O['prepaid'])],
         ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Aset pengembangan', n0(O['pengembangan'])],
         ['Pajak tangguhan neto', n0(O['pt'])], ['**Jumlah aset**', n0(OPEN['aset'])],
         ['Utang usaha bahan', n0(O['utang_bahan'])], ['Utang lain-lain', n0(O['utang_lain'])], ['Akrual', n0(O['akrual'])],
         ['Utang THR', n0(sum(O['thr'].values()))], ['Utang gaji', n0(sum(O['gaji'].values()))], ['Utang BPJS', n0(sum(O['bpjs'].values()))],
         ['Utang bonus', n0(sum(O['bonus'].values()))], ['Liabilitas imbalan kerja', n0(O['imbalan'])], ['Utang PPh badan', n0(O['pph'])],
         ['Saldo PPN (kurang bayar)', n0(O['ppn'])], ['Provisi', n0(O['provisi'])], *[[f'Liabilitas kontrak {c}', n0(O['liab_kontrak'][c])] for c in C],
         ['Kredit investasi', n0(O['pinjaman'][KI])], ['Rekening koran', n0(O['pinjaman'][RKN])],
         ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()
w('### Parameter jam, bahan, dan jarak per parameter (K-20, K-22, K-23, K-26; sama di tiga bulan)')
tb(['Lini', 'Analis = preparasi ÷ parameter per sampel + run', 'Sampling = jam per order ÷ (sampel per order × parameter)', 'Verifikasi', 'Jumlah jam orang', 'Porsi ulang', 'Porsi QC', 'Porsi tunggu', 'Jam instrumen', 'Km per parameter'],
   [[SH[p], f"{q(PREP[p])} ÷ {q(PPS[p])} + {q(RUN_A[p])} = {q(JU[(p, AN)])}", f"{q(JSO[p])} ÷ ({q(SPO[p])} × {q(PPS[p])}) = {q(JU[(p, PS)])}", q(JU[(p, PM)]), q(JU_P[p]),
     f"{pc(UL_B[p])} + {pc(UL_H[p])} = {pc(REVP[p])}", f"{q(S_QC[p])} ÷ {q(S_BATCH[p])} = {pc(QCP[p])}", pc(TUNGGUP[p]), q(ALAT_P[p]),
     f"{q(KM_ORDER[p])} ÷ ({q(SPO[p])} × {q(PPS[p])}) = {q(KMP[p])}"] for p in P])
tb(['Lini'] + [m + ' per parameter' for m in M], [[SH[p]] + [q(RESEP[(p, m)], 8) for m in M] for p in P])

for i, t in enumerate(T):
    s_ = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]; j = JM[t]
    w(f'## {s_}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s_}.1 Tenaga dan instrumen (K-10, K-11)')
    tb(['Peran', 'Orang bulanan = 47 × porsi', 'Harian', 'Hari hadir', 'Jam tersedia reguler = (orang + harian) × jam × hadir', 'Jam kapasitas = reguler + lembur', 'Jam pekerja harian'],
       [[r, q(n['orang']), q(n['harian']), f"{q(hk)} − {q(ABSEN[r])} = {q(n['hadir'])}", f"({q(n['orang'])} + {q(n['harian'])}) × {q(JAM_SHIFT[r])} × {q(n['hadir'])} = {q(n['reg'])}",
         f"{q(n['reg'])} + {q(LEMBUR_JAM[r])} = {q(n['kap'])}", q(n['jh'])] for r in RR for n in [TN[t][r]]])
    tb(['Instrumen', 'Jam operasi kotor', 'Porsi henti = (kalibrasi + henti) ÷ kotor', 'Jam tersedia (memo)'],
       [[s, f"{q(UNIT_ALAT[s])} × {q(JAM_OP_ALAT[s])} × {q(hk)} = {q(e['kotor'])}", f"({q(KALIB[s][i])} + {q(HENTI[s][i])}) ÷ {q(e['kotor'])} = {q(e['henti'])}", q(e['sedia'])] for s in S for e in [AL[t][s]]])
    w(f'### {s_}.2 Volume, harga, pendapatan (K-12..K-16)')
    tb(['Lini', 'Pelanggan', 'Sampel masuk antrean = dikirim × (1 − tolak)', 'Volume uji = sampel × parameter', 'Ditolak kapasitas', 'Volume ditagih', 'Pendapatan kotor', 'Diskon', 'Potongan SLA = (kotor − diskon) × %', 'Neto'],
       [[SH[p], c, f"{q(r_['sampel'])} × {q(1 - TOLAK_S[p])} = {q(r_['uji'])}", f"{q(r_['uji'])} × {q(PPS[p])} = {q(r_['minta'])}", q(r_['tolak']), q(r_['vols']),
         f"{q(r_['vols'])} × {n0(HARGA[(p, c)])} = {n2(r_['kot'])}", n2(r_['disk']),
         (f"({n2(r_['kot'])} − {n2(r_['disk'])}) × {pc(SLA[(p, c)])} = {n2(r_['sla'])}" if SLA[(p, c)] else '0'), n2(r_['neto'])]
        for p in P for c in C for r_ in [REV[t][(p, c)]] if HARGA[(p, c)]])
    tb(['Lini', 'Unit ditagih', 'Tanpa tagihan', 'Unit dikerjakan', 'Biaya perjalanan = unit × km × biaya per km × indeks', 'Penagihan ulang = biaya × porsi × ditagih ÷ dikerjakan', 'Subkontraktor = unit × tarif × indeks', 'Biaya langsung lain'],
       [[SH[p], q(VP[t][p]['tag']), q(VP[t][p]['tt']), q(VP[t][p]['kerja']),
         f"{q(VP[t][p]['kerja'])} × {q(KMP[p])} × {n0(BIAYA_KM[p])} × {q(I, 9)} = {n2(d['dinas'])}",
         f"{n2(d['dinas'])} × {pc(DINAS_TAGIH[p])} × {q(VP[t][p]['tag'])} ÷ {q(VP[t][p]['kerja'])} = {n2(d['tagih'])}",
         f"{q(VP[t][p]['kerja'])} × {n0(SUBKON_UNIT.get(p, 0))} × {q(I, 9)} = {n2(d['sub'])}", n0(d['lain'])] for p in P for d in [DL[t][p]]])
    w('Pendapatan neto per jenis pelanggan: ' + '; '.join(f"{c} {n2(x['neto_c'][c])}" for c in C) + f". Penagihan ulang perjalanan {n2(x['tagih_dinas'])}. **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s_}.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)')
    tb(['Jenis', 'Aset kontrak = neto × hari belum ditagih ÷ hari kalender', 'Liabilitas awal + uang muka diterima', 'Diakui dari uang muka = min(itu; neto)', 'Liabilitas akhir', 'Dasar tagihan = neto − kenaikan aset kontrak − diakui', 'Dasar PPN = dasar tagihan + uang muka diterima'],
       [[c, f"{n2(k_['neto'])} × {q(HARI_BELUM_TAGIH[c])} ÷ {D} = {n2(k_['ak'])}", f"{n2(k_['lk0'])} + {n0(k_['um'])} = {n2(k_['tersedia'])}",
         f"min({n2(k_['tersedia'])}; {n2(k_['neto'])}) = {n2(k_['diakui'])}", n2(k_['lk']),
         f"{n2(k_['neto'])} − ({n2(k_['ak'])} − {n2(k_['ak0'])}) − {n2(k_['diakui'])} = {n2(k_['tagihan'])}", f"{n2(k_['tagihan'])} + {n0(k_['um'])} = {n2(k_['dppn'])}"] for c in C for k_ in [KT[t][c]]])
    w(f'### {s_}.4 Jam dibutuhkan, utilisasi, jam orang dan jam instrumen per lini (K-21, K-22)')
    tb(['Peran', 'Jam tertagih', 'Tanpa tagihan', 'Pekerjaan ulang', 'QC', 'Tunggu', 'Jam dibutuhkan', 'Utilisasi total = dibutuhkan ÷ reguler'],
       [[r, n2(e['tag']), n2(e['tt']), n2(e['rv']), n2(e['mt']), n2(e['tg']), n2(e['butuh']), f"{n2(e['butuh'])} ÷ {q(TN[t][r]['reg'])} = {q(e['util'])}"]
        for r in RR for e in [j['r'][r]]])
    w(f"Peran penentu: **{j['penentu']}**, utilisasi {q(j['upen'], 9)}. Porsi kapasitas orang terserap = min(1; {n2(j['butuh_tot'])} ÷ {q(j['kap_tot'])}) = {q(j['serap'], 9)}.")
    w()
    tb(['Lini', 'Jam orang = unit dikerjakan × Σ jam per parameter × (1 + ulang + QC + tunggu)', 'Jam instrumen = unit dikerjakan × Σ jam instrumen × (1 + ulang)'],
       [[SH[p], f"{q(VP[t][p]['kerja'])} × {q(JU_P[p])} × {q(1 + REVP[p] + QCP[p] + TUNGGUP[p])} = {n2(j['jo'][p])}",
         f"{q(VP[t][p]['kerja'])} × {q(ALAT_P[p])} × {q(1 + REVP[p])} = {n2(j['ja'][p])}"] for p in P])
    w(f"Jumlah jam orang {n2(j['jo_tot'])} (sama dengan jumlah jam dibutuhkan); jumlah jam instrumen {n2(j['ja_tot'])}; jumlah unit dikerjakan {q(j['uk_tot'])}; jumlah luas {q(j['luas_tot'])}.")
    w()
    w(f'### {s_}.5 Bahan (K-23..K-25)')
    w('Pemakaian rencana = unit dikerjakan × kebutuhan per parameter × (1 + ulang) × (1 + kedaluwarsa):')
    w()
    tb(['Lini'] + M, [[SH[p]] + [q(PK[t][(p, m)]) for m in M] for p in P] + [['**Jumlah**'] + [q(PAKAI_M[t][m]) for m in M]])
    tb(['Bahan', 'Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender', 'Dibeli = pemakaian + target − stok awal', 'Stok akhir', 'Nilai pembelian', 'Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli)', 'Nilai dipakai', 'Saldo akhir Rp'],
       [[m, f"{q(n['pakai_n'])} × {q(DIO[m])} ÷ {D} = {q(n['target'])}", f"{q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['beli'])}", q(n['akhir']),
         f"{q(n['beli'])} × {n0(n['harga'])} = {n2(n['beli_rp'])}", f"({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}", n2(n['nilai_pakai']), n2(n['ev'])]
        for m in M for n in [INV[t][m]]])
    tb(['Biaya bahan per lini'] + M + ['Jumlah'], [[SH[p]] + [n2(BB[t][(p, m)]) for m in M] + [n2(DL[t][p]['bahan'])] for p in P])
    w(f'### {s_}.6 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian (K-52) = jam pekerja harian {q(Lg['jam'])} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{q(HC[k])} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['harian']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['harian'])} × {q(HBG)} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {q(HBB)} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    dv = DV[t]
    w(f'### {s_}.7 Aset pengembangan (K-28)')
    w(f"Dikapitalisasi = (SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])} + STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])}) × 1 × {pc(dv['pk'])} = {n2(dv['kap'])}. Amortisasi = " +
      ' + '.join(f"{n2(DV[tb_]['kap'])} ÷ {q(MASA_AMORT)}" for tb_, _ in dv['cic']) + f" = {n2(dv['amort'])} (saldo pembuka tidak diamortisasi). Saldo akhir = {n2(dv['s0'])} + {n2(dv['kap'])} − {n2(dv['amort'])} = {n2(dv['saldo'])}.")
    w()
    w(f'### {s_}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {q(AS[a_][1])} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['lepas_h'])} / {n2(d['lepas_ak'])}" if d['lepas_h'] else '-'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs)})^−{SEWA_MASA}) ÷ {q(rs)} × (1 + {q(rs)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}. Porsi pokok {n2(ls['pokok'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok = {n0(SEWA_BAYAR)} − {n2(ls['bunga'])} = {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PP[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {q(SISA_MASA_AWAL)}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
    w()
    w(f"Penyusutan per tujuan: PABRIK {n2(peny_tuj(t, 'PABRIK'))} (ke pool 3), JUAL {n2(peny_tuj(t, 'JUAL'))}, UMUM {n2(peny_tuj(t, 'UMUM'))}.")
    w()
    w(f'### {s_}.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)')
    w(f"Pool 1 = SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])} × (1 − {pc(dv['pk'])}) = {n2(c_['pool'][G1])}; pool 2 = SDM STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])} × (1 − {pc(dv['pk'])}) = {n2(c_['pool'][G2])}; pool 3 = penyusutan PABRIK {n2(c_['pool'][G3])}; pool 4–10 = dasar × {q(I, 9)}.")
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{g_} {n0(POOL_TARIF[g_][i])} × {n2(j['jo_tot'] if TARIF_BASIS[g_] == 'orang' else j['ja_tot'])} × {q(I, 9)} = {n2(c_['gerak'][g_])}" for g_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    w(f"Faktor serap (K-31) = min(1; {q(j['upen'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + [SH[p] for p in P],
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][p]['alok'][g_]) for p in P] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][p]['ovh_alok']) for p in P]])
    sb = c_['sb']
    w(f"Porsi basis per lini (AL / PP / MB / KA / KR): jam orang {' / '.join(pc(j['jo'][p] / sb['orang']) for p in P)}; jam instrumen {' / '.join(pc(j['ja'][p] / sb['alat']) for p in P)}; unit dikerjakan {' / '.join(pc(VP[t][p]['kerja'] / sb['unit']) for p in P)}; luas {' / '.join(pc(LUAS[p] / sb['luas']) for p in P)}. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    w(f"Upah langsung (K-33): SDM LANGSUNG {n2(c_['sdm_l'])} × terserap {q(j['serap'], 9)} = {n2(c_['upah_serap'])} dibagi menurut jam orang; **beban tenaga menganggur** = {n2(c_['sdm_l'])} × (1 − {q(j['serap'], 9)}) = **{n2(c_['bench'])}**.")
    w()
    tb(['Lini', 'Bahan', 'Upah langsung', 'Dinas', 'Subkon + lain', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Beban pokok per lini'],
       [[SH[p], n2(d['bahan']), n2(k_['upah']), n2(d['dinas']), n2(d['sub'] + d['lain']), n2(k_['ovh_alok']), n2(k_['ovh_gerak']), n2(k_['hpp'])]
        for p in P for k_, d in [(CO[t][p], DL[t][p])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][p]['hpp'] for p in P], n2)} + kapasitas menganggur {n2(c_['idle'])} + tenaga menganggur {n2(c_['bench'])} + amortisasi pengembangan {n2(dv['amort'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s_}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40): ongkos kosong = 0; komisi (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w('- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: ' + '; '.join(f"{c} {n2(KT[t][c]['tagihan'])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {q(DSO[c])} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f". Cadangan akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban kerugian piutang {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + amortisasi pengembangan {n2(x['amort'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA[KI])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA[RKN])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = {n2(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s_}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran (dasar K-19 butir 6) = (" + ' + '.join(f"{n2(KT[t][c]['dppn'])} × {pc(PKENA[c])}" for c in C) + f" + penagihan ulang dinas {n2(x['tagih_dinas'])}) × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif {n2(x['pool_tunai'])} + dinas {n2(x['dinas'])} + subkontraktor {n2(x['sub'])} + biaya lain {n0(x['blain'])} = {n2(x['ovh_tunai'])}.")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + overhead tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (bahan {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}. Kapitalisasi pengembangan tidak masuk dasar.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**.")
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**.")
    w()
    w(f'### {s_}.12 Modal kerja (K-90..K-96)')
    w(f"- Utang usaha bahan = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {q(DPO_B)} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {q(DPO_L)} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {q(HAKR)} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Uang muka dinas = {n2(x['dinas'])} × {q(HARI_UM_DINAS)} ÷ {D} = {n2(x['umd'])}. Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + aset kontrak {n2(x['ak_tot'])} + uang muka dinas {n2(x['umd'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang bahan {n2(x['ub'])} + utang lain {n2(x['ul'])} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} + liabilitas kontrak {n2(x['lk_tot'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s_}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n2(x['laba_lepas'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} − kapitalisasi pengembangan {n2(x['kapital'])} = **{n2(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: ditarik {n2(x['rv'])} (sisa plafon {n2(x['sisa_plafon'])})"
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = f"di atas kas minimum, saldo rekening koran {n2(x['rk0'])}: tidak ada penarikan atau pelunasan"
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n2(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**. Uji kas metode langsung: penerimaan {n2(x['masuk'])} − pengeluaran {n2(x['keluar'])} memberi kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s_}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + aset pengembangan {n2(x['pengembangan'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + akumulasi OCI {n0(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
    w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
kc = list(csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')))
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in kc}
tb(['Pos', 'Label', 'Januari', 'Februari', 'Maret'], [[p, lab[p]] + [n0(kv[(p, t)]) for t in T] for p in lab])
w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
pr = periksa()
names = []
for t, nm, v in pr:
    if nm not in names: names.append(nm)
d_ = {(t, nm): v for t, nm, v in pr}
tb(['Identitas', 'Januari', 'Februari', 'Maret'], [[nm] + [q(d_[(t, nm)]) for t in T] for nm in names])
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; akun neraca berjumlah nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH` (O.2); `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('Angka contoh yang tertulis di KEBIJAKAN (volume dan pendapatan Januari K-12 dan K-19, upah harian K-52, nilai kini sewa K-64, utilisasi Maret K-21, faktor serap Februari K-31, laba pelepasan K-63) semuanya cocok dengan hitungan ini; diuji dengan `assert` di `tulis.py`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
