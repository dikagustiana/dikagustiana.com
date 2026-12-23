# Membangkitkan KUNCI.md OPS-51 dari hitung.py.
exec(open('/home/claude/skenario_ops51/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
B = []
def w(s=''): B.append(s)
def f(x, d=2):
    n = rnd(F(x) * 10**d); s = '-' if n < 0 else ''; n = abs(n); a, b = divmod(n, 10**d)
    s += f'{a:,}'.replace(',', '.'); b = f'{b:0{d}d}'.rstrip('0') if d else ''
    return s + (',' + b if b else '')
def pc(x): return f(F(x) * 100, 4) + '%'
def tab(h, rows):
    w('| ' + ' | '.join(h) + ' |'); w('|' + '---|' * len(h))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def pl(xs, d=2): return ' + '.join(f(x, d) if x >= 0 else f'({f(x, d)})' for x in xs)
BLN = dict(zip(T, ['Januari', 'Februari', 'Maret']))
IS = lambda id_, idx='': ' / '.join(f(X(id_, idx, t), 4) for t in T)

w('# KUNCI OPS-51: sekolah berasrama (REKAAN)'); w()
w('Dihitung tangan dari `KEBIJAKAN.md` dan `masukan/` OPS-51 apa adanya, tanpa membaca rumus registry atau keluaran mesin. Hitungan memakai pecahan penuh; angka di sini ditampilkan sampai 2 desimal (ribuan titik, desimal koma) dan `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_ops51/kunci/`. Tafsiran ada di `CATATAN-PENYUSUN.md`.'); w()
w('## 1. Cerita bisnis'); w()
w('Sebuah sekolah berasrama rekaan menjual kursi kelas dan tempat tidur asrama per bulan kepada siswa reguler dan siswa beasiswa, ditambah ekstrakurikuler, katering, serta buku dan seragam. Januari peminat kursi melebihi 720 kursi, sehingga dipenuhi pro rata. Februari dibuka satu rombongan belajar lagi (750 kursi), upah naik 4%, dan bus antar jemput mulai disewa. Maret penghuni asrama turun sehingga okupansi di bawah normal dan timbul beban kapasitas menganggur; THR dibayar, kendaraan operasional dilepas, dan dividen Rp1 miliar dibagikan.'); w()
w('## 2. Angka masukan'); w()
tab(['Bulan', 'Hari', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
    [[t, DAYS[t], pc(X('L1.1.INFLASI', '', t)), f(IINF[t], 9), pc(X('L1.1.NAIK_UPAH', '', t)), f(IUP[t], 4)] for t in T])
w('Per golongan (Jan / Feb / Mar bila berbeda):'); w()
tab(['Butir'] + C, [[n] + [IS(i, f'c={c}') for c in C] for n, i in [
    ('Siswa awal', O5 + 'SISWA_AWAL'), ('Porsi keluar', O5 + 'KELUAR_PCT'), ('Pendaftar', O5 + 'PENDAFTAR'), ('Porsi layak', O5 + 'PORSI_LAYAK'),
    ('Konversi', O5 + 'KONVERSI'), ('SPP', O5 + 'TARIF_SPP'), ('Uang pangkal', O5 + 'UANG_PANGKAL'), ('Potongan', O5 + 'POTONGAN_PCT'),
    ('Tarif asrama', O5 + 'TARIF_ASRAMA'), ('Penghuni asrama', O5 + 'PENGHUNI_ASRAMA'), ('Tarif ekstrakurikuler', O5 + 'TARIF_EKSTRA'),
    ('Tarif katering', O5 + 'TARIF_KATERING'), ('Tarif buku dan seragam', O5 + 'TARIF_BUKU'), ('Biaya tes calon siswa', 'L2.E5.BEBAN_JUAL_LAIN'),
    ('Hari piutang', 'L1.14.DSO'), ('Cadangan kerugian', 'L1.14.CKPN_PCT')]])
tab(['Kelompok SDM', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'],
    [[k] + [f(X('L1.9.' + n, f'k={k}'), 4) for n in ('HC_DASAR', 'GAJI_POKOK', 'TUNJANGAN', 'LEMBUR_PCT', 'FAKTOR_THR', 'FAKTOR_BONUS')] for k in K])
tab(['Aset', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Harga awal', 'Akumulasi awal', 'Catatan'],
    [[a_, FA[T[0]][a_]['tuj'], f(FA[T[0]][a_]['umur']), f(FA[T[0]][a_]['sisa']), f(FA[T[0]][a_]['h0']), f(FA[T[0]][a_]['ak0']),
      '; '.join(([f'siap pakai {raw("L1.11.BULAN_SIAP", f"a={a_}")}, belanja 450.000.000 di Januari'] if raw('L1.11.BULAN_SIAP', f'a={a_}') else [])
                + ([f'dilepas {raw("L1.11.BULAN_LEPAS", f"a={a_}")}, hasil 200.000.000'] if raw('L1.11.BULAN_LEPAS', f'a={a_}') else []))] for a_ in A])
w('Kapasitas: ' + IS(O5 + 'ROMBEL_AKTIF') + ' rombongan berjalan, tambahan ' + IS(O5 + 'ROMBEL_TAMBAHAN') + ', 30 kursi per rombongan; 60 kamar × 4 tempat tidur; okupansi normal 90%; luas 2 m² per kursi dan 7 m² per tempat tidur; jam alat 6 dan 30 per unit; jam pelajaran 168 per rombongan; jam orang asrama 3 per tempat tidur. Tahun studi 3.'); w()
w('Kegiatan per siswa: ekstrakurikuler ' + IS(O5 + 'PARTISIPASI_EKSTRA') + '; katering ' + IS(O5 + 'PARTISIPASI_KATERING') + '; buku dan seragam ' + IS(O5 + 'PEMBELIAN_BUKU') + '. Jam lebih per rombongan ' + IS(O5 + 'JAM_LEBIH') + ' × Rp60.000; honor pelatih Rp110.000 per peserta.'); w()
w('Bahan: katering 22 satuan per peserta, harga ' + IS(O5 + 'HARGA_BAHAN_KATERING') + ', stok 6 hari, saldo awal 2.500 satuan = 32.500.000; buku dan seragam 1 per paket, harga 820.000, stok 60 hari, saldo awal 40 = 32.800.000. Gas 0,9 per peserta × 20.000.'); w()
tab(['Pool', 'Dasar per bulan', 'Tarif per satuan basis', 'Porsi variabel'], [[g, f(X('L2.E5.' + PID[g])) if g in PID else 'dari SDM / penyusutan', f(CO[T[0]]['trf'].get(g, 0)), pc(CO[T[0]]['vp'][g])] for g in G])
w('Beban umum dasar per bulan: ' + '; '.join(f'{n.lower().replace("_", " ")} {f(X(f"L1.10.{n}_DASAR", f"d={DEPT}"))}' for n in GAID if X(f'L1.10.{n}_DASAR', f'd={DEPT}')) + ' (jumlah 54.000.000). Biaya bersama 25.000.000 × 25%. Promosi dasar 20.000.000. Imbalan kerja 9.000.000 per bulan; pesangon 6.000.000 (Februari); pengukuran kembali 5.000.000 (Maret). Provisi 15.000.000 (Januari), dipakai 6.000.000 (Maret).'); w()
w('BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 4, BPJS 12, akrual 6, utang bahan 30, utang lain 25. THR dibayar bulan 3, bonus bulan 12.'); w()
w('Pendanaan dan pajak: kredit investasi 12 miliar, bunga 10,5%, angsuran 200.000.000 per bulan; rekening koran plafon 1,5 miliar, bunga 12,5%, saldo nol; kas minimum 800.000.000. Biaya dibayar di muka: awal 16.000.000, bayar 96.000.000 (Januari), masa 12 bulan. PPh 22%, koreksi 5.000.000 per bulan, PPh 25 60.000.000 per bulan, PPh 29 70.000.000 (Maret). Pajak tangguhan ' + IS('L1.13.PAJAK_TANGGUHAN_SALDO') + ' (awal 8.500.000). Pendapatan bunga 1.200.000 per bulan; lain-lain 2.000.000 (Februari); dividen 1.000.000.000 (Maret). Porsi kena PPN dan PPN masukan nol.'); w()
w(f'Neraca pembuka: aset {f(OPEN["aset"])} = liabilitas {f(OPEN["liab"])} + ekuitas {f(OPEN["ek"])}. Aset modal kerja {f(OPEN["mka"])}; liabilitas modal kerja {f(OPEN["mkl"])}; kas {f(OPEN["kas"])}.'); w()
w(f'Sewa bus (K-64): nilai kini 24 pembayaran {f(SW_B)} di muka pada 1% per bulan = **{f(PV)}**; penyusutan hak guna = {f(PV)} ÷ 24 = {f(PV / SW_N)} per bulan.'); w()

for no, t in enumerate(T, 3):
    v, p, co, x, sd, I, D = V[t], P[t], CO[t], R[t], SD[t], IINF[t], DAYS[t]; o = x['o']
    w(f'## {no}. {BLN[t]} 2027 ({D} hari, indeks inflasi {f(I, 9)}, indeks upah {f(IUP[t], 4)})'); w()
    w('### a. Siswa, kapasitas, terisi (K-20, K-21, K-21a)'); w()
    ic = lambda n, c: f(X(O5 + n, f'c={c}', t), 4)
    tab(['Golongan', 'Siswa lanjut', 'Siswa baru', 'Diminta', 'Kursi terisi', 'Kursi ditolak', 'Tempat tidur terisi'],
        [[c, f'{ic("SISWA_AWAL", c)} × (1 − {ic("KELUAR_PCT", c)}) = {f(v["lanjut"][c], 6)}', f'{ic("PENDAFTAR", c)} × {ic("PORSI_LAYAK", c)} × {ic("KONVERSI", c)} = {f(v["baru"][c], 6)}',
          f(v['diminta'][c], 6), (f'{f(v["diminta"][c], 6)} × {f(v["kap"][KS])} ÷ {f(v["mt"][KS], 6)} = ' if v['mt'][KS] > v['kap'][KS] else '') + f(v['jual'][KS, c], 6),
          f(v['tolak'][KS, c], 6), f(v['jual'][AS_, c], 6)] for c in C])
    w(f'Kapasitas: kursi {f(v["kap"][KS])}, tempat tidur {f(v["kap"][AS_])}. Okupansi total = ({f(v["jt"][KS], 6)} + {f(v["jt"][AS_], 6)}) ÷ {f(sum(v["kap"].values()))} = **{f(v["okup"], 9)}**. Faktor serap = min(1; {f(v["okup"], 9)} ÷ {f(v["okn"], 4)}) = **{f(v["fs"], 9)}**.'); w()
    w(f'Jam orang: kursi {f(v["jt"][KS], 6)} × {f(v["jou"][KS], 4)} = {f(v["jo"][KS], 6)}; asrama {f(v["jt"][AS_])} × {f(v["jou"][AS_])} = {f(v["jo"][AS_])}. Jam alat: {f(v["ja"][KS], 6)} dan {f(v["ja"][AS_])}.'); w()
    w('### b. Pendapatan (K-10..K-16)'); w()
    tab(['Jenis', 'Golongan', 'Terisi × tarif = kotor', 'Potongan', 'Neto'],
        [[tp, c, f'{f(v["jual"][tp, c], 6)} × {f(p["tarif"][tp, c])} = {f(p["kot"][tp, c])}', f'{pc(p["dp"][tp, c])} = {f(p["pot"][tp, c])}', f(p['net'][tp, c])] for tp in TP for c in C])
    tab(['Kegiatan', 'Golongan', 'Volume', 'Pendapatan'],
        [[q, c, f'{f(v["jual"][KS, c], 6)} × {f(v["per"][q], 4)} = {f(v["vol"][q, c], 6)}', f'× {f(p["tq"][q, c])} = {f(p["lay"][q, c])}'] for q in Q for c in C])
    w(f'Pendapatan bersih = {pl(p["netc"].values())} = **{f(x["pend"])}**.'); w()
    w('### c. Uang pangkal diterima di muka (K-18)'); w()
    tab(['Golongan', 'Diterima', 'Diperhitungkan', 'Saldo akhir'],
        [[c, f'{f(p["up"][c])} × {f(v["baru"][c], 6)} = {f(p["terima"][c])}', f'({pl([P[s]["terima"][c] for s in T if s <= t])}) ÷ 36 = {f(p["akui"][c])}',
          f'{f(p["muka0"][c])} + {f(p["terima"][c])} − {f(p["akui"][c])} = {f(p["muka"][c])}'] for c in C])
    w('### d. Bahan dan gas (K-24..K-28)'); w()
    tab(['Bahan', 'Pemakaian', 'Target stok', 'Pembelian', 'Pembelian Rp', 'Harga rata-rata', 'Pemakaian Rp', 'Saldo Rp'],
        [[m, f(h['use'], 6), f'{f(h["use_n"], 6)} × {f(h["dio"])} ÷ {D} = {f(h["target"], 6)}', f'{f(h["use"], 4)} + {f(h["target"], 4)} − {f(h["sq"], 4)} = {f(h["beli"], 6)}',
          f'× {f(h["h"])} = {f(h["br"])}', f'({f(h["sv"])} + {f(h["br"])}) ÷ {f(h["sq"] + h["beli"], 6)} = {f(h["avg"], 6)}', f(h['ur']), f(h['ev'])] for m, h in BH[t].items()])
    w(f'Gas katering = {f(v["vq"][KT], 6)} × 0,9 × 20.000 × {f(I, 9)} = {f(co["en"])}.'); w()
    w('### e. SDM (K-50..K-58)'); w()
    w(f'Honor jam lebih per kursi = {f(X(O5 + "JAM_LEBIH", "", t))} × {f(X(O5 + "HONOR_JAM", "", t))} ÷ {f(v["kpr"])} = {f(v["hpk"])}. Honor borongan = ({f(v["jt"][KS], 6)} × {f(v["hpk"])} + {f(v["vq"][EK], 6)} × {f(v["pel"])}) × {f(IUP[t], 4)} = {f(v["hj"])} + {f(v["hp"])} = **{f(sd["LANGSUNG"]["hon"])}**.'); w()
    tab(['Kelompok', 'Dasar upah', 'Gaji', 'Honor', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'THR dibayar', 'Utang THR', 'Utang bonus'],
        [[k] + [f(d[n]) for n in ('ds', 'gaji', 'hon', 'thr', 'bon', 'iur', 'tot', 'ug', 'ub', 'thr_b', 'uthr', 'ubon')] for k, d in sd.items()])
    w('### f. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)'); w()
    tab(['Aset', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'], [[a_] + [f(d[n]) for n in ('peny', 'h', 'ak', 'adp', 'laba')] for a_, d in FA[t].items()])
    s = LS[t]; q_ = PP[t]
    w(f'Sewa: liabilitas {f(s["l0"])} + {f(s["tambah"])} + bunga {f(s["bunga"])} − {f(s["bayar"])} = {f(s["liab"])}; aset hak guna {f(s["r0"])} + {f(s["tambah"])} − {f(s["peny"])} = {f(s["rou"])}. Biaya dibayar di muka: {f(q_["p0"])} + {f(q_["bayar"])} − ({f(q_["aw"])} + {f(q_["br"])}) = {f(q_["akhir"])}. Penyusutan total = {f(x["peny"])} + {f(s["peny"])} = **{f(x["peny_t"])}**.'); w()
    w('### g. Pool dan beban pokok (K-29..K-37)'); w()
    tab(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke kursi', 'Ke asrama', 'Mengikuti kegiatan'],
        [[g] + [f(n) for n in (co['pool'][g], co['var'][g], co['tet'][g], co['srp'][g], co['alo'][g, KS], co['alo'][g, AS_], co['grk'].get(g, 0))] for g in G])
    w(f'Beban kapasitas menganggur = {f(sum(co["tet"].values()))} × (1 − {f(v["fs"], 9)}) = **{f(co["idle"])}**.'); w()
    tab(['Jenis', 'Upah langsung', 'Alokasi pool', 'Mengikuti kegiatan', 'Beban pokok'],
        [[tp, f'{f(sd["LANGSUNG"]["tot"])} × {f(v["jo"][tp], 4)} ÷ {f(v["jot"], 4)} = {f(co["upah"][tp])}', f(co['oa'][tp]), f(co['og'][tp]), f(co['ht'][tp])] for tp in TP])
    w(f'Beban pokok kegiatan: ekstrakurikuler 0; katering {f(co["bq"][KT])} + {f(co["en"])} = {f(co["hq"][KT])}; buku dan seragam {f(co["hq"][BQ])}. Beban pokok penjualan = {pl(list(co["ht"].values()) + list(co["hq"].values()) + [co["idle"]])} = **{f(x["hpp"])}**.'); w()
    w('### h. Laba rugi (K-40..K-45, K-80..K-87, K-90, K-100)'); w()
    tab(['Golongan', 'Piutang', 'Cadangan'],
        [[c, f'({f(p["netc"][c])} − {f(p["akui"][c])}) × {f(x["dso"][c])} ÷ {D} = {f(x["piut"][c])}', f'× {pc(x["cp"][c])} = {f(x["ckpn"][c])}'] for c in C])
    w(f'Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(sum(o["ckpn"].values()))} = {f(x["bck"])}.'); w()
    tab(['Pos', 'Hitungan', 'Nilai'], [
        ['Pendapatan bersih', '', f(x['pend'])], ['Beban pokok penjualan', '', f(x['hpp'])], ['Laba kotor', '', f(x['lk_'])],
        ['Beban penjualan', f'promosi {f(x["promosi"])} + SDM {f(sd["JUAL"]["tot"])} + penyusutan {f(x["peny_j"])} + piutang ({f(x["bck"])}) + tes {f(x["khusus"])}', f(x['bj'])],
        ['Beban umum', f'tunai 54.000.000 × indeks = {f(x["gat"])} + SDM {f(sd["UMUM"]["tot"])} + penyusutan {f(x["peny_u"])} + imbalan {f(x["imbal"])} + amortisasi {f(q_["amort"])} + bersama {f(x["bersama"])}', f(x['bu'])],
        ['Lain-lain', f'pelepasan {f(x["laba_l"])} + lain {f(x["lainin"])} − provisi {f(x["pb"])}', f(x['lain'])], ['Laba usaha', '', f(x['ebit'])],
        ['EBITDA', f'{f(x["ebit"])} + {f(x["peny_t"])}', f(x['ebit'] + x['peny_t'])],
        ['Beban keuangan bersih', f'{f(o["ki"])} × 10,5% ÷ 12 = {f(x["bki"])} + rekening koran {f(x["brk"])} + sewa {f(s["bunga"])} − {f(x["pbunga"])}', f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])], ['PPh tahun berjalan', f'({f(x["ytd"])} + {f(x["kor"])}) × 22%', f(x['pytd'])],
        ['Beban pajak kini', f'{f(x["pytd"])} − {f(o["pytd"])}', f(x['pph'])], ['Pajak tangguhan', f'{f(o["dta"])} − {f(x["dta"])}', f(x['btg'])],
        ['**Laba bersih**', '', f'**{f(x["lb"])}**'], ['Penghasilan komprehensif lain', '', f(x['oci'])], ['Laba komprehensif', '', f(x['lb'] + x['oci'])]])
    w('### i. Modal kerja, arus kas, neraca (K-66, K-71, K-81..K-84, K-90..K-103)'); w()
    ov = x['gat'] + co['tunai'] + co['en']
    tab(['Pos', 'Hitungan', 'Nilai'], [
        ['Dasar pembelian non-bahan', f'umum {f(x["gat"])} + overhead tunai {f(co["tunai"])} + gas {f(co["en"])} + promosi {f(x["promosi"])} + tes {f(x["khusus"])}', f(x['dasar'])],
        ['Utang usaha bahan', f'{f(x["beli"])} × 30 ÷ {D}', f(x['ub'])], ['Utang lain-lain', f'{f(x["dasar"])} × 25 ÷ {D}', f(x['ul'])], ['Akrual', f'{f(ov)} × 6 ÷ {D}', f(x['akr'])],
        ['Utang THR / gaji / BPJS / bonus', '', ' / '.join(f(x[n]) for n in ('s_uthr', 's_ug', 's_ub', 's_ubon'))],
        ['Imbalan kerja', f'{f(o["imb"])} + {f(x["imbal"])} − {f(x["pes"])} + {f(x["ukur"])}', f(x['imb'])], ['Provisi', f'{f(o["prov"])} + {f(x["pb"])} − {f(x["pp"])}', f(x['prov'])],
        ['Utang PPh', f'{f(o["pph"])} + {f(x["pph"])} − {f(x["p25"])} − {f(x["p29"])}', f(x['uph'])], ['PPN (keluaran, masukan, setoran, saldo)', '', '0'],
        ['Uang pangkal diterima di muka', '', f(sum(p['muka'].values()))], ['**Liabilitas modal kerja**', '', f(x['mkl'])],
        ['**Aset modal kerja**', f'{f(sum(x["piut"].values()))} − {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers"])} + dibayar di muka {f(q_["akhir"])}', f(x['mka'])]])
    tab(['Arus kas', 'Hitungan', 'Nilai'], [
        ['Operasi', f'{f(x["lb"])} + {f(x["peny_t"])} + ({f(x["btg"])}) − {f(x["laba_l"])} − ({f(x["mka"] - o["mka"])}) + ({f(x["mkl"] - o["mkl"])}) − {f(x["ukur"])}', f(x['op'])],
        ['Investasi', f'{f(x["hasil"])} − {f(x["capex"])}', f(x['inv'])], ['Pendanaan', f'− {f(x["ang"])} − pokok sewa {f(s["pokok"])} − dividen {f(x["div"])}; revolver {f(x["rv"])}', f(x['fin'])],
        ['**Kas akhir**', f'{f(o["kas"])} + ({f(x["op"] + x["inv"] + x["fin"])})', f'**{f(x["kas"])}**'], ['Kas metode langsung (uji silang)', '', f(x['langsung'])]])
    tab(['Neraca', 'Hitungan', 'Nilai'], [
        ['Jumlah aset', f'kas {f(x["kas"])} + modal kerja {f(x["mka"])} + aset tetap ({f(x["fh"])} − {f(x["fak"])}) + AdP {f(x["adp"])} + hak guna {f(s["rou"])} + pajak tangguhan {f(x["dta"])}', f(x['aset'])],
        ['Jumlah liabilitas', f'{f(x["mkl"])} + pinjaman {f(x["ki"] + x["rk"])} + sewa {f(s["liab"])}', f(x['liab'])],
        ['Ekuitas', f'{f(x["modal"])} + saldo laba ({f(o["sl"])} + {f(x["lb"])} − {f(x["div"])}) + OCI ({f(x["aoci"])})', f(x['ek'])], ['Selisih', '', f(x['aset'] - x['liab'] - x['ek'])]])
    w('### j. Pos memo (O.1)'); w()
    w(f'Bagian SPP = {" + ".join(f"{f(p["net"][KS, c])} × {f(p["spp"][c])} ÷ {f(p["tef"][c])}" for c in C)} = **{f(p["fspp"])}**. Beban guru = upah langsung kursi kelas (tabel g) = **{f(co["guru"])}**. Biaya per kursi tersedia = {f(x["hpp"])} ÷ {f(sum(v["kap"].values()))} = **{f(co["per_kursi"])}**.'); w()
w('## 6. Pemeriksaan sendiri'); w()
cek = periksa(); assert all(c[2] == 0 for c in cek)
w(f'{len(cek)} identitas bernilai tepat nol dalam pecahan penuh: neraca pembuka dan tiap bulan, tb_awal lawan saldo_awal, kas tidak langsung lawan kas langsung, mutasi bahan dan uang pangkal, pool = alokasi + menganggur, upah langsung habis terbagi, dan laba sebelum pajak dihitung ulang menurut sifat biaya.'); w()
w('Baris `AKUN:` memakai debit positif dan kredit negatif; akun laba rugi kumulatif sejak Januari menurut tabel O.2.'); w()
w('## 7. Akun `HPP` (O.2)'); w()
w('Hanya pemakaian bahan dalam rupiah (K-24, K-27), debit dan kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.'); w()
tab(['Bulan', 'Pemakaian bulan itu', 'Pemeriksaan silang', '`HPP` kumulatif'], [[BLN[t], ' + '.join(f(BH[t][m]['ur']) for m in M),
    f'{f(TB0["PERS_BAHAN"])} + {f(sum(BH[z][m]["br"] for z in T if z <= t for m in M))} − {f(R[t]["pers"])}',
    f(sum(BH[z][m]['ur'] for z in T if z <= t for m in M))] for t in T])
w('Kontrol TB, tepat nol di ketiga bulan: jumlah akun neraca; dan jumlah akun laba rugi + laba bersih kumulatif − `IDLE`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.'); w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(B) + '\n'); print(len(B), 'baris')
