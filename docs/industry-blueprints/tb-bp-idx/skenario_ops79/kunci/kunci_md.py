# Membangkitkan KUNCI.md OPS-79 dari hitung.py: cerita, masukan, langkah hitung per pos per bulan.
import sys
sys.path.insert(0, '/home/claude/skenario_ops79/kunci'); sys.dont_write_bytecode = True
from hitung import *
from tulis import pos_laporan
L = []; w = L.append
f0 = lambda v: fmt(v, 0); f2 = lambda v: fmt(v, 2); f4 = lambda v: fmt(v, 4); f6 = lambda v: fmt(v, 6)
def tab(kol, baris):
    w('| ' + ' | '.join(kol) + ' |'); w('|' + '---|' * len(kol))
    for b in baris: w('| ' + ' | '.join(str(z) for z in b) + ' |')
    w('')
BL = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}
tiga = lambda g, f=f0: [f(g(t)) for t in T]

w('# KUNCI OPS-79: skenario rekaan angkutan penyeberangan (REKAAN)\n')
w('Dihitung dari `KEBIJAKAN.md` OPS-79 dan `masukan/*.csv` apa adanya. Masukan tidak dibuat atau diubah penyusun kunci. Semua angka rekaan. Tampilan di sini dibulatkan; hitungan memakai pecahan penuh (K-01) di `/home/claude/skenario_ops79/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.\n')
w('## 1. Cerita bisnis\n')
w('Sebuah usaha penyeberangan rekaan menjual tempat penumpang dan ruang kendaraan dalam satuan kapasitas-km (engine E5), dengan armada sendiri ditambah satu kapal roro sewa (engine E6). Ada tiga kanal: penumpang berjadwal, barang kendaraan dan pos, serta layanan publik bersubsidi yang mendapat kompensasi per unit layanan. Seluruh pendapatan ada di E5; armada adalah pusat biaya.\n')
w('Februari sepi: okupansi dan utilisasi jatuh di bawah normal sehingga muncul beban menganggur di kedua engine, ada perbaikan darurat yang 70%-nya pulih dari asuransi, satu kapal dibeli Rp21 M dengan pinjaman baru Rp14 M, dan kumulatif laba menjadi rugi sehingga pajak kini berbalik. Maret ramai: 250 tempat tutup karena docking Rp2,4 M, THR dibayar, dividen Rp3 M dibayar, dan rekening koran ditarik agar kas tetap Rp6 M. Upah naik 4% mulai Februari.\n')
w('## 2. Masukan utama dalam bahasa biasa\n')
tab(['Hal', *BL.values()], [
    ['Hari kalender', *[DAYS[t] for t in T]], ['Hari kerja (K-05)', *[f0(HK[t]) for t in T]], ['Indeks inflasi (K-07)', *[fmt(IINF[t], 8) for t in T]], ['Indeks upah (K-07)', *[f2(IUPAH[t]) for t in T]],
    ['Kurs Rp per USD', *tiga(lambda t: isi('L1.1.KURS', t))], ['Harga bahan bakar USD', *tiga(lambda t: isi(P3 + 'HARGA_BAHAN_BAKAR_USD', t), f2)],
    ['Harga makanan per porsi', *tiga(lambda t: isi(P3 + 'HARGA_MAKANAN', t))], ['Unit layanan publik', *tiga(lambda t: isi(P3 + 'UNIT_LAYANAN_PUBLIK', t))],
    ['Jam operasi kapal sewa', *tiga(lambda t: E5[t]['jam'])], ['Uang muka pemasok akhir bulan', *tiga(lambda t: R[t]['um'])],
    ['Promosi dasar', *tiga(lambda t: isi('L1.8.PROMOSI_DASAR', t))], ['Belanja modal register', *tiga(lambda t: R[t]['capex'])], ['Pembelian kapal', *tiga(lambda t: R[t]['kapalb'])],
    ['Pengeluaran docking', *tiga(lambda t: R[t]['dokb'])], ['Pencairan pinjaman', *tiga(lambda t: R[t]['cair'])], ['Dividen', *tiga(lambda t: R[t]['div'])]])
tab(['Kelompok SDM', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'],
    [[k, f0(SD[T[0]][k]['hc']), f0(SD[T[0]][k]['dasar']), f2(isi('L1.9.LEMBUR_PCT', k=k)), f0(isi('L1.9.FAKTOR_THR', k=k)), f0(isi('L1.9.FAKTOR_BONUS', k=k))] for k in K])
w('Neraca pembuka 31 Des 2026: aset ' + f0(O['aset']) + ' = liabilitas ' + f0(O['liab']) + ' + ekuitas ' + f0(O['ek']) + '. Aset modal kerja ' + f0(O['mka']) + '; liabilitas modal kerja ' + f0(O['mkl']) + '. Rincian masukan lengkap ada di `masukan/isian.csv` dan `masukan/saldo_awal.csv`.\n')

for t in T:
    i = T.index(t); D = DAYS[t]; I = IINF[t]; e, s, c5, c6, x = E5[t], E6[t], CO5[t], CO6[t], R[t]; p = x['p']
    w(f'## {i + 3}. {BL[t]} ({t})\n')
    w('### Kapasitas dan pendapatan E5\n')
    tab(['Tipe', 'Tempat tersedia', 'Hari jual', 'Km per tempat per hari', 'Kapasitas (K-20)', 'Terjual (K-21)', 'Jam orang', 'Jam alat', 'Luas'],
        [[z, f'{f0(e["pasang"][z])} − {f0(e["tutup"][z])} = {f0(e["sedia"][z])}', f0(e['hjual'][z]), f0(e['kmh'][z]), f0(e['kap'][z]), f0(e['jual_t'][z]), f0(e['jo'][z]), f0(e['ja'][z]), f0(e['luas'][z])] for z in TP])
    w(f'Permintaan tidak melebihi kapasitas, jadi terjual = permintaan. Okupansi = {f0(e["ph"])} ÷ {f0(sum(e["kap"].values()))} = {f6(e["okup"])}.\n')
    tab(['Tipe / kanal', 'Terjual × yield', 'Kotor (K-10)', 'Potongan (K-11)', 'Neto angkutan (K-14)'],
        [[f'{a_} / {c}', f'{f0(e["jual"][(a_, c)])} × {f0(e["yield"][(a_, c)])}', f0(e['kotor'][(a_, c)]), f0(e['pot'][(a_, c)]), f0(e['neto'][(a_, c)])] for a_ in TP for c in C if e['jual'][(a_, c)]])
    tab(['Nontarif (K-15) / kanal', 'Volume × tarif', 'Pendapatan'], [[f'{q} / {c}', f'{f2(e["vol"][(q, c)])} × {f0(e["tarifq"][(q, c)])}', f0(e['nont'][(q, c)])] for q in Q for c in C if e['nont'][(q, c)]])
    tab(['Kanal', 'Angkutan + nontarif = neto kanal (K-16)', 'Kompensasi (K-17)', 'Pendapatan bersih', 'Beban penjualan kanal (K-13)', 'Pungutan (K-19b)', 'Aset kontrak (K-19a)'],
        [[c, f'{f0(e["angkut_c"][c])} + {f0(e["nont_c"][c])} = {f0(e["neto_c"][c])}', f0(e['komp_c'][c]), f0(e['pend_c'][c]), f'{f0(e["kotor_c"][c])} × {fmt(e["jualpct"][c], 3)} = {f0(e["bjk"][c])}', f0(e['pungut'][c]), f0(e['ak'][c])] for c in C])
    tab(['Tiket di muka (K-18)', 'Saldo lalu', '+ Penerimaan', '− Diperhitungkan', '= Saldo'], [[c, f0(e['muka0'][c]), f2(e['terima'][c]), f2(e['diakui'][c]), f2(e['muka'][c])] for c in C])
    w(f'- Piutang kompensasi (K-17): {f0(e["pkomp0"])} + {f0(e["klaimk"])} − {f0(e["komp_terima"])} = {f0(e["pkomp"])}.')
    w(f'- Penyisihan pengembalian (K-17a): {f0(e["est"])} × {f0(e["jam"])} ÷ {f0(e["jamsisa"])} = {f0(e["sisih"])}; akresi {f0(e["prov0"])} × 7% ÷ 12 = {f0(e["akresi"])}; saldo {f0(e["prov0"])} + {f0(e["sisih"])} + {f0(e["akresi"])} − {f0(e["kerja"])} = {f0(e["prov"])}.')
    w(f'- Kompensasi penumpang (K-17b): {f0(e["kpen"])}. Uang jaminan (K-19): {f0(sum(e["dep0"].values()))} + {f0(sum(e["dpt"].values()))} − {f0(sum(e["dpk"].values()))} − {f0(sum(e["dpp"].values()))} = {f0(x["dep"])}.\n')
    w('### Armada E6\n')
    tab(['Kelas', 'Perjalanan', 'Unit tersedia × hari siap = unit-hari siap (K-118)', 'Unit-hari terpakai (K-119)', 'Awak', 'Km bermuatan → km total (K-120)', 'Jasa prasarana (K-124)', 'Tunjangan awak (K-124)', 'Servis (K-126)'],
        [[v, f0(s['trip_v'][v]), f'{f0(s["unit"][v])} × {f0(s["hsiap"][v])} = {f0(s["uhs"][v])}', f2(s['uhp'][v]), f0(s['awak'][v]), f'{f0(s["kmm"][v])} → {f2(s["km"][v])}', f0(s['rute'][v]), f0(s['uj'][v]), f0(s['servis'][v])] for v in VK])
    w(f'- Utilisasi = {f2(sum(s["uhp"].values()))} ÷ {f0(sum(s["uhs"].values()))} = {f6(s["util"])}. Premi awak (K-52) = {f0(s["premi"])}. Kasbon = {f0(sum(s["uj"].values()))} × 5 ÷ {D} = {f0(s["kasbon"])}.')
    w(f'- Perbaikan darurat {f0(sum(s["darurat"].values()))}; klaim pulih {f0(s["klaim"])}; piutang klaim = {f0(s["klaim"])} × min(1; 45 ÷ {D}) + sisa klaim bulan lalu {f0(s["pk_lalu"])}' + (f' ({f0(s["klaim0"])} × (45 − {D}) ÷ {DAYS[T[i - 1]]})' if i else '') + f' = {f0(s["pklaim"])} (K-127).\n')
    w('### Persediaan (K-24, K-26, K-27, K-121 sampai K-123)\n')
    tab(['Bahan', 'Stok lalu', 'Pemakaian', 'Target = pemakaian berikut × hari ÷ hari kalender', 'Dibeli', 'Harga beli', 'Nilai beli', 'Harga rata-rata', 'Beban', 'Saldo Rp'],
        [[m, f2(h['sq']), f2(h['use']), f'{f2(h["use_n"])} × {f0(h["dio"])} ÷ {D} = {f2(h["target"])}', f2(h['beli']), f0(h['h']), f0(h['beli_rp']), f4(h['avg']), f0(h['use_rp']), f0(h['ev'])] for m, h in BH[t].items()])
    w('### Docking dan kapal kelolaan (K-128, K-128a)\n')
    tab(['Kelas', 'Docking: lalu + bayar − amortisasi lama − baru', 'Saldo docking', 'Kapal: lalu + beli − penyusutan lama − baru', 'Nilai buku'],
        [[v, f'{f0(DK[t][v]["awal"])} + {f0(DK[t][v]["bayar"])} − {f0(DK[t][v]["lama"])} − {f0(DK[t][v]["baru"])}', f0(DK[t][v]['akhir']),
          f'{f0(KP[t][v]["awal"])} + {f0(KP[t][v]["beli"])} − {f0(KP[t][v]["lama"])} − {f0(KP[t][v]["baru"])}', f0(KP[t][v]['akhir'])] for v in VK])
    w('### SDM (K-51 sampai K-58)\n')
    tab(['Kelompok', 'Dasar upah', 'Gaji', 'Premi awak', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
        [[k, *[f0(SD[t][k][n]) for n in ('dasar', 'gaji', 'premi', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')]] for k in K])
    w('### Aset register, sewa, biaya dibayar di muka (K-60 sampai K-65)\n')
    tab(['Aset', 'Tujuan', 'Harga', 'Penyusutan', 'Akumulasi', 'AdP'], [[a_, TUJ[a_], *[f0(FA[t][a_][n]) for n in ('h', 'peny', 'ak', 'adp')]] for a_ in A])
    w(f'- Sewa: bunga {f0(SW[t]["liab0"])} × 10% ÷ 12 = {f0(SW[t]["bunga"])}; pokok {f0(SW[t]["bayar"])} − bunga = {f0(SW[t]["pokok"])}; liabilitas akhir {f0(SW[t]["liab"])}; nilai kini {f0(SW[t]["pv"])} ÷ 60 = penyusutan {f0(SW[t]["peny"])}; aset hak guna akhir {f0(SW[t]["rou"])}.')
    w(f'- Biaya dibayar di muka: {f0(PP[t]["awal"])} + {f0(PP[t]["bayar"])} − {f0(PP[t]["amort"])} = {f0(PP[t]["akhir"])}.\n')
    for nm, co, G, B, ob, no in (('E5', c5, G5, B5, TP, 'K-29 sampai K-32'), ('E6', c6, G6, B6, VK, 'K-129 sampai K-132')):
        w(f'### Pool {nm} ({no})\n')
        w(f'Faktor serap {f6(co["fs"])}. Alokasi = (variabel + tetap × faktor serap) × porsi basis.\n')
        tab(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Tidak terserap', *[f'Ke {z}' for z in ob], 'Bagian bertarif'],
            [[g, f0(co['dasar'][n]), f0(co['var'][n]), f0(co['tet'][n]), f0(co['tet'][n] * (1 - co['fs'])), *[f0(co['alok'][z][n]) for z in ob], f0(co['gerak'].get(n, 0))] for n, g in enumerate(G)])
        w(f'Beban menganggur {nm} = {f0(co["idle"])}. Overhead tunai {nm} = {f0(co["tunai"])}.\n')
    w('### Beban pokok (K-34, K-37, K-137)\n')
    tab(['Tipe', 'Upah', 'Listrik langsung', 'Overhead', 'di antaranya bertarif', 'Beban pokok'], [[z, f0(c5['upah'][z]), f0(c5['energi'][z]), f0(c5['ovh'][z]), f0(c5['gerak_o'][z]), f0(c5['hpp_t'][z])] for z in TP])
    w(f'Beban pokok E5 = {f0(sum(c5["hpp_t"].values()))} + makanan {f0(sum(c5["hpp_q"].values()))} + menganggur {f0(c5["idle"])} + penyisihan {f0(e["sisih"])} = **{f0(c5["hpp"])}**.\n')
    tab(['Kelas', 'Upah awak', 'Bahan bakar', 'Komponen', 'Servis', 'Darurat', 'Tunjangan', 'Prasarana', 'Docking', 'Penyusutan kapal', 'Overhead', 'Beban pokok'],
        [[v, *[f0(z) for z in (c6['upah'][v], c6['bbm'][v], c6['komp'][v], s['servis'][v], s['darurat'][v], s['uj'][v], s['rute'][v], DK[t][v]['amort'], KP[t][v]['peny'], c6['ovh'][v], c6['hpp_v'][v])]] for v in VK])
    w(f'Beban pokok E6 = {f0(sum(c6["hpp_v"].values()))} + menganggur {f0(c6["idle"])} = **{f0(c6["hpp"])}**.\n')
    w('### Laba rugi (K-100)\n')
    w(f'- Pendapatan bersih {f0(x["pend"])} − beban pokok {f0(x["hpp"])} = laba kotor {f0(x["lk_"])}; ÷ {f0(s["trip_tot"])} perjalanan = {f2(x["lk_trip"])}. Perawatan per perjalanan = {f2(x["rawat_trip"])}.')
    w(f'- Beban penjualan (K-44) = promosi {f0(x["promosi"])} + SDM {f0(SD[t]["JUAL"]["tot"])} + penyusutan {f0(x["peny_j"])} + kerugian piutang {f0(x["bck"])} + kanal {f0(x["bjk"])} = {f0(x["bj"])}.')
    w(f'- Beban umum (K-45) = tunai {f0(x["ga_tot"])} + SDM {f0(SD[t]["UMUM"]["tot"])} + penyusutan {f0(x["peny_u"])} + imbalan kerja {f0(x["imbal"])} + amortisasi {f0(PP[t]["amort"])} + alokasi {f0(x["alok"])} = {f0(x["bu"])}.')
    w(f'- Lain-lain = {f0(x["ll"])} − {f0(x["pbeban"])} + {f0(x["dpotong"])} − {f0(e["kpen"])} + {f0(s["klaim"])} = {f0(x["lain"])}. Laba usaha = {f0(x["ebit"])}.')
    w(f'- Penyusutan total (K-101) = register {f0(x["peny_reg"])} + hak guna {f0(SW[t]["peny"])} + docking {f0(x["amdok"])} + kapal {f0(x["penyk"])} = {f0(x["peny"])}; EBITDA = {f0(x["ebitda"])}.')
    w(f'- Beban keuangan = pinjaman {f0(p["ki"])} × 9,5% ÷ 12 = {f0(x["b_ki"])} + rekening koran {f0(x["b_rk"])} + sewa {f0(SW[t]["bunga"])} + akresi {f0(e["akresi"])} − bunga diterima {f0(x["pb"])} = {f0(x["keu"])}. Laba sebelum pajak = {f0(x["lsp"])}.')
    w(f'- PPh (K-83): max(0; {f0(x["lsp_ytd"])} + {f0(x["kor_ytd"])}) × 22% = {f0(x["pph_ytd"])}; beban kini = {f0(x["pph_ytd"])} − {f0(p["pph_ytd"])} = {f0(x["pphk"])}. Pajak tangguhan {f0(p["dta"])} − {f0(x["dta"])} = {f0(x["btang"])}. **Laba bersih = {f0(x["lb"])}**. OCI = {f0(x["ocib"])}.\n')
    w('### Pajak dan modal kerja\n')
    tab(['Kanal', 'Dasar piutang = neto − diperhitungkan', 'Piutang (K-90)', 'Cadangan', 'Dasar PPN = dasar piutang + penerimaan (K-80)'], [[c, f'{f0(e["neto_c"][c])} − {f0(e["diakui"][c])} = {f0(x["dasar_p"][c])}', f0(x['piut'][c]), f0(x['ckpn'][c]), f0(x['dasar_k'][c])] for c in C])
    w(f'- PPN keluaran = {f0(sum(x["dasar_k"].values()))} × 11% = {f0(x["ppn_k"])}.')
    w(f'- Dasar pembelian non-bahan = {f0(x["ga_tot"])} + {f0(c5["tunai"])} + {f0(c6["tunai"])} + {f0(x["promosi"])} + {f0(x["bjk"])} = {f0(x["dnb"])}.')
    w(f'- PPN masukan (K-81) = (bahan {f0(x["beli"])} + non-bahan {f0(x["dnb"])} + belanja modal {f0(x["capex"])} + docking {f0(x["dokb"])} + kapal {f0(x["kapalb"])} + pekerjaan pengembalian {f0(e["kerja"])}) × 11% × 90% = {f0(x["ppn_m"])}.')
    w(f'- Saldo PPN = {f0(p["ppn"])} + {f0(x["ppn_k"])} − {f0(x["ppn_m"])} − setoran {f0(x["setor"])} = {f0(x["ppn"])}. Utang PPh = {f0(p["pph"])} + {f0(x["pphk"])} − {f0(x["pph25"])} − {f0(x["pph29"])} = {f0(x["pph"])}.')
    w(f'- Utang usaha = {f0(x["beli"])} × 1,099 × 30 ÷ {D} = {f0(x["ub"])}; utang lain-lain = {f0(x["dnb"])} × 1,099 × 30 ÷ {D} = {f0(x["ul"])}; akrual = ({f0(x["ga_tot"])} + {f0(x["otun"])}) × 6 ÷ {D} = {f0(x["akr"])}.')
    w(f'- Imbalan kerja = {f0(p["imb"])} + {f0(x["imbal"])} − {f0(x["pesangon"])} + {f0(x["ukur"])} = {f0(x["imb"])}; provisi umum = {f0(p["prov"])} + {f0(x["pbeban"])} − {f0(x["ppakai"])} = {f0(x["prov"])}.')
    w(f'- Aset modal kerja (K-95) = piutang {f0(sum(x["piut"].values()))} − cadangan {f0(sum(x["ckpn"].values()))} + persediaan {f0(x["pers"])} + aset kontrak {f0(x["ak"])} + kompensasi {f0(x["pkomp"])} + kasbon {f0(x["kasbon"])} + klaim {f0(x["pklaim"])} + uang muka {f0(x["um"])} + dibayar di muka {f0(x["prepaid"])} = {f0(x["mka"])}.')
    nml = dict(ub='utang usaha', ul='utang lain-lain', akr='akrual', thr='THR', ug='gaji', ubp='BPJS', bon='bonus', imb='imbalan kerja', pph='PPh', ppn='PPN', prov='provisi umum', muka='tiket di muka', dep='uang jaminan', pungut='pungutan', provk='provisi pengembalian')
    w('- Liabilitas modal kerja (K-96) = ' + ' + '.join(f'{nml[n]} {f0(x[n])}' for n in LIAB_K) + f' = {f0(x["mkl"])}.\n')
    w('### Arus kas (K-103), rekening koran (K-71), dan neraca (K-102)\n')
    w(f'- Operasi = laba {f0(x["lb"])} + penyusutan {f0(x["peny"])} + pajak tangguhan {f0(x["btang"])} − ({f0(x["mka"])} − {f0(p["mka"])}) + ({f0(x["mkl"])} − {f0(p["mkl"])}) − pengukuran kembali {f0(x["ukur"])} = {f0(x["op"])}.')
    w(f'- Investasi = −{f0(x["capex"])} − {f0(x["dokb"])} − {f0(x["kapalb"])} = {f0(x["inv"])}. Pendanaan sebelum rekening koran = {f0(x["cair"])} − {f0(x["angs"])} − {f0(SW[t]["pokok"])} − {f0(x["div"])} = {f0(x["fin0"])}.')
    w(f'- Kas sebelum rekening koran = {f0(p["kas"])} + {f0(x["op"])} + {f0(x["inv"])} + {f0(x["fin0"])} = {f0(x["kas_pre"])}; penarikan (pelunasan) = {f0(x["rv"])}. **Kas akhir = {f0(x["kas"])}**; metode langsung memberi {f0(x["kas_l"])}.')
    w(f'- Jumlah aset = kas + {f0(x["mka"])} + register {f0(x["fa_h"] - x["fa_ak"])} + AdP {f0(x["adp"])} + hak guna {f0(x["rou"])} + docking {f0(x["dok"])} + kapal {f0(x["kapal"])} + pajak tangguhan {f0(x["dta"])} = **{f0(x["aset"])}**.')
    w(f'- Jumlah liabilitas = {f0(x["mkl"])} + pinjaman {f0(x["ki"])} + rekening koran {f0(x["rk"])} + sewa {f0(x["ls"])} = {f0(x["liab"])}. Ekuitas = {f0(x["modal"])} + {f0(x["sl"])} + ({f0(x["oci"])}) = {f0(x["ek"])}. Jumlah = **{f0(x["liab"] + x["ek"])}**.\n')

w('## 6. Ringkasan pos laporan\n')
PLN = {r['id']: r['label_id'] for r in rd(OUT + '/POS-LAPORAN.csv')}; pl = {t: pos_laporan(t) for t in T}
tab(['Pos', 'Label', *BL.values()], [[n, PLN[n], *[f0(rnd(pl[t][n])) for t in T]] for n in PLN])
w('## 7. Saldo akun TB (debit positif, kredit negatif; akun yang nol di ketiga bulan tidak ditampilkan)\n')
tab(['Akun', *BL.values()], [[r['kunci'], *[f0(rnd(AK[t][r['kunci']])) for t in T]] for r in rd(OUT + '/AKUN-TB.csv') if r['kunci'] in AK[T[0]] and any(AK[t][r['kunci']] for t in T)])
P_ = periksa(); w('## 8. Pemeriksaan sendiri\n')
w(f'{len(P_)} identitas dihitung dengan pecahan penuh; yang tidak nol: {sum(1 for z in P_ if z[2] != 0)}. Isinya: neraca seimbang, kas metode tidak langsung sama dengan metode langsung, mutasi tiap persediaan, docking, kapal, tiket di muka, uang jaminan, provisi, dan piutang kompensasi menutup, pool kedua engine habis teralokasi ditambah beban menganggur, biaya bersama habis terbagi 30 : 70, akun neraca TB berjumlah nol, dan akun laba rugi TB tanpa IDLE (akun HPP berisi biaya makanan saja) sama dengan minus laba kumulatif.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L).replace('-0 ', '0 ') + '\n')
print('KUNCI.md', len(L), 'baris')
