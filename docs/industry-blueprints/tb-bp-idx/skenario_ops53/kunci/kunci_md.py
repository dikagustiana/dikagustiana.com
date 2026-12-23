# Membangkitkan KUNCI.md OPS-53 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops53/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
SH = dict(zip(P, ['KB', 'KA', 'ME', 'TM', 'PC', 'PT'])); SC = dict(zip(C, ['gedung', 'pabrik', 'kawasan']))
w('# KUNCI OPS-53: jasa manajemen fasilitas terpadu (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-53 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan lingkup: ' + ', '.join(f'{SH[p]} = {p}' for p in P) + '. Singkatan lokasi: ' + ', '.join(f'{SC[c]} = {c}' for c in C) + '.')
w()
w('## 1. Cerita bisnis')
w()
w('Perusahaan jasa fasilitas rekaan melayani tiga lokasi pelanggan dengan lima lingkup kontrak bertarif per m² per bulan dan pekerjaan tambahan per order. Tim lokasi 150 orang ditambah 7 pekerja harian. Januari: upah naik 6%, kawasan komersial membayar uang muka 300 juta yang habis diakui bulan itu, rekening koran dilunasi. Februari: luas kawasan komersial turun separuh sementara jumlah orang tetap, sehingga beban tenaga menganggur melonjak dan muncul beban kapasitas menganggur; bulan ini rugi, bonus dibayar, sewa gudang dimulai, peralatan baru siap pakai, modal disetor. Maret: luas pulih, 10 order ditolak, 5 order dikerjakan tanpa tagihan, uang muka pabrik 150 juta diterima dan habis diakui, THR dan dividen dibayar, kendaraan pemasaran dilepas dengan laba.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], HK[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('### Peran (K-10)')
tb(['Peran', 'Orang bulanan', 'Harian', 'Jam per hari', 'Hari tidak hadir', 'Jam lembur Jan / Feb / Mar'],
   [[r, q(n['orang']), q(n['harian']), q(n['shift']), q(n['absen']), tri([TN[t][r]['lembur'] for t in T])] for r in RR for n in [TN[T0][r]]])
w('### Lingkup (K-20, K-22, K-23, K-26, K-27, K-29)')
tb(['Lingkup', 'Jam operasi per hari', 'Produktivitas m²', 'Jam per order', 'Ulang', 'Mutu', 'Tunggu', 'Jam alat per satuan', 'Bahan kimia per satuan', 'Suku cadang per satuan', 'Subkon per satuan', 'Dinas per satuan', 'Dinas ditagihkan', 'Luas fasilitas m²'],
   [[p, q(JOP[p]), ', '.join(f'{r} {n0(PROD[(p, r)])}' for r in RR if PROD[(p, r)]) or '-', ', '.join(f'{r} {q(JORD[(p, r)])}' for r in RR if JORD[(p, r)]) or '-',
     pc(ULANG[p]), pc(QCP[p]), pc(TUNGGUP[p]), q(ALAT_P[p])] + [q(MAT[(p, m)]) for m in M] + [n0(d['su']), n0(d['du'] * d['dt']), pc(d['tp']), q(LUAS[p])]
    for p in P for d in [DL[T0][p]]])
w('### Lokasi (K-18, K-19, K-90)')
tb(['Lokasi', 'Hari belum ditagih', 'Uang muka kontrak Jan / Feb / Mar', 'Aset kontrak awal', 'Liabilitas kontrak awal', 'Hari piutang', 'Cadangan', 'Kena PPN', 'Beban penjualan khusus', 'Piutang awal', 'Cadangan awal'],
   [[c, q(HARI_BELUM_TAGIH[c]), tri(UM_KONTRAK[c]), n0(O['aset_kontrak'][c]), n0(O['liab_kontrak'][c]), q(DSO[c]), pc(CKPN_PCT[c]), pc(PKENA[c]), tri(BEBAN_JUAL_LAIN[c]), n0(O['piutang'][c]), n0(O['ckpn'][c])] for c in C])
w('### Pool (K-29, K-29a, K-30)')
tb(['Pool', 'Dasar', 'Tarif Jan / Feb / Mar', 'Porsi variabel', 'Basis'],
   [[g_, n0(POOL_DASAR[g_]) if g_ in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g_]) if g_ in POOL_TARIF else '-', pc(POOL_VAR[g_]),
     {'orang': 'jam orang', 'alat': 'jam alat', 'unit': 'unit dikerjakan', 'luas': 'luas area'}[POOL_BASIS[g_]]] for g_ in G])
w('### SDM (K-50..K-55)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'], [[k, q(HC[k]), n0(GP[k]), n0(TJ[k]), pc(LEMBUR[k]), q(FTHR[k]), q(FBON[k])] for k in K])
w(f'Neraca pembuka 31 Des 2026: aset {n0(OPEN["aset"])} = liabilitas {n0(OPEN["liab"])} + modal {n0(O["modal"])} + saldo laba {n0(O["saldo_laba"])}. Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Masukan lain (beban umum, aset register, sewa, pendanaan, pajak) tertulis langsung di langkah hitung yang memakainya.')
w()

for i, t in enumerate(T):
    s_ = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = HK[t]; j = JM[t]
    w(f'## {s_}. Hitungan tangan {NB[t]} 2027 ({D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s_}.1 Tenaga dan alat (K-10, K-11)')
    tb(['Peran', 'Jam tersedia reguler = (orang + harian) × jam × hari hadir', 'Jam kapasitas = reguler + lembur', 'Jam pekerja harian'],
       [[r, f"({q(n['orang'])} + {q(n['harian'])}) × {q(n['shift'])} × ({hk} − {q(n['absen'])}) = {q(n['reg'])}", f"{q(n['reg'])} + {q(n['lembur'])} = {q(n['kap'])}", q(n['jh'])] for r in RR for n in [TN[t][r]]])
    w('Jam alat tersedia (memo): ' + '; '.join(f"{s} {q(AL[t][s])}" for s in S) + '.')
    w()
    w(f'### {s_}.2 Volume, tarif, pendapatan (K-12..K-16)')
    tb(['Lingkup', 'Lokasi', 'Volume layanan', 'Ditolak', 'Ditagih', 'Tanpa tagihan', 'Tarif = dasar × (1 + markup)', 'Pendapatan kotor', 'Potongan KPI = jam kosong × potongan', 'Persen potongan', 'Neto'],
       [[SH[p], SC[c], q(r_['minta']), q(r_['tolak']), q(r_['vols']), q(r_['vtt']), f"{n0(r_['dasar'])} × {q(1 + r_['mk'])} = {q(r_['harga'])}", n2(r_['kot']),
         f"{q(r_['jk'])} × {n0(r_['pj'])} = {n0(r_['sla'])}" if r_['sla'] else '0', pc(r_['pct']), n2(r_['neto'])] for p, c in PC for r_ in [REV[t][(p, c)]]])
    tb(['Lingkup', 'Ditagih', 'Tanpa tagihan', 'Dikerjakan', 'Biaya dinas', 'Penagihan ulang', 'Subkontraktor = unit × tarif × indeks', 'Biaya langsung lain'],
       [[SH[p], q(n['tag']), q(n['tt']), q(n['kerja']), f"{q(n['kerja'])} × {n0(d['du'] * d['dt'])} × {q(I, 9)} = {n2(d['dinas'])}" if d['dinas'] else '0',
         f"{n2(d['dinas'])} × {pc(d['tp'])} × {q(n['tag'])} ÷ {q(n['kerja'])} = {n2(d['tagih'])}" if d['tagih'] else '0', f"{q(n['kerja'])} × {n0(d['su'])} × {q(I, 9)} = {n2(d['sub'])}" if d['sub'] else '0', n0(d['lain'])]
        for p in P for n, d in [(VP[t][p], DL[t][p])]])
    w('Pendapatan neto per lokasi: ' + '; '.join(f"{SC[c]} {n2(x['neto_c'][c])}" for c in C) + f". Penagihan ulang dinas {n2(x['tagih_dinas'])}. **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s_}.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)')
    tb(['Lokasi', 'Aset kontrak = neto × hari ÷ hari kalender', 'Liabilitas awal + uang muka', 'Diakui = min(itu; neto)', 'Liabilitas akhir', 'Dasar tagihan = neto − kenaikan aset kontrak − diakui', 'Dasar PPN = dasar tagihan + uang muka diterima'],
       [[SC[c], f"{n2(k_['neto'])} × {q(HARI_BELUM_TAGIH[c])} ÷ {D} = {n2(k_['ak'])}", f"{n2(k_['lk0'])} + {n0(k_['um'])} = {n2(k_['tersedia'])}", n2(k_['diakui']), n2(k_['lk']),
         f"{n2(k_['neto'])} − ({n2(k_['ak'])} − {n2(k_['ak0'])}) − {n2(k_['diakui'])} = {n2(k_['tagihan'])}", f"{n2(k_['tagihan'])} + {n0(k_['um'])} = {n2(k_['dppn'])}"] for c in C for k_ in [KT[t][c]]])
    w(f'### {s_}.4 Jam orang dan jam alat (K-20..K-22)')
    w('Jam orang per satuan lingkup: ' + '; '.join(f"{SH[p]} × {r} " + (f"{q(JOP[p])} × {hk} ÷ {n0(PROD[(p, r)])} = {q(JU[t][(p, r)], 9)}" if PROD[(p, r)] else q(JU[t][(p, r)])) for p in P for r in RR if JU[t][(p, r)]) + '.')
    w()
    tb(['Peran', 'Tertagih', 'Tanpa tagihan', 'Ulang', 'Mutu', 'Tunggu', 'Jam dibutuhkan', 'Utilisasi = dibutuhkan ÷ reguler'],
       [[r, n2(e['tag']), n2(e['tt']), n2(e['rv']), n2(e['mt']), n2(e['tg']), n2(e['butuh']), f"{n2(e['butuh'])} ÷ {q(TN[t][r]['reg'])} = {q(e['util'])}"] for r in RR for e in [j['r'][r]]])
    w(f"Peran penentu: **{j['penentu']}**, utilisasi {q(j['upen'], 9)}. Porsi kapasitas orang terserap = min(1; {n2(j['butuh_tot'])} ÷ {q(j['kap_tot'])}) = {q(j['serap'], 9)}.")
    w()
    tb(['Lingkup', 'Jam orang = unit × jam per satuan × (1 + ulang + mutu + tunggu)', 'Jam alat = unit × jam alat per satuan × (1 + ulang)'],
       [[SH[p], f"{q(VP[t][p]['kerja'])} × {q(JU_P[t][p], 9)} × {q(1 + ULANG[p] + QCP[p] + TUNGGUP[p])} = {n2(j['jo'][p])}", f"{q(VP[t][p]['kerja'])} × {q(ALAT_P[p])} × {q(1 + ULANG[p])} = {n2(j['ja'][p])}"] for p in P])
    w(f"Jumlah jam orang {n2(j['jo_tot'])}; jumlah jam alat {n2(j['ja_tot'])}; jumlah unit dikerjakan {q(j['uk_tot'])}; jumlah luas fasilitas {q(j['luas_tot'])}.")
    w()
    w(f'### {s_}.5 Material (K-23..K-25)')
    for m in M:
        n = INV[t][m]
        w(f"- **{m}**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + {pc(SELISIH[m])}): " + '; '.join(f"{SH[p]} {q(VP[t][p]['kerja'])} × {q(MAT[(p, m)])} × {q(1 + ULANG[p])} × {q(1 + SELISIH[m])} = {q(PK[t][(p, m)])}" for p in P if MAT[(p, m)])
          + f"; jumlah {q(n['pakai'])}. Target stok = {q(n['pakai_n'])} × {q(DIO[m])} ÷ {D} = {q(n['target'])}. Dibeli = max(0; {q(n['pakai'])} + {q(n['target'])} − {q(n['su'])}) = {q(n['beli'])}; nilai pembelian × {n0(n['harga'])} = {n2(n['beli_rp'])}. Harga rata-rata = ({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}. Nilai dipakai {n2(n['nilai_pakai'])}; saldo akhir {n2(n['ev'])}.")
    w()
    w(f'### {s_}.6 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian (K-52) = jam pekerja harian {q(Lg['jam'])} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['harian']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['harian'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    dv = DV[t]
    w(f'### {s_}.7 Aset pengembangan (K-28)')
    w(f"Dikapitalisasi = (SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])} + STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])}) × 1 × {pc(dv['pk'])} = {n2(dv['kap'])}. Amortisasi = " +
      ' + '.join(f"{n2(DV[tb_]['kap'])} ÷ {MASA_AMORT}" for tb_, _ in dv['cic']) + f" = {n2(dv['amort'])} (saldo pembuka tidak diamortisasi). Saldo akhir = {n2(dv['s0'])} + {n2(dv['kap'])} − {n2(dv['amort'])} = {n2(dv['saldo'])}.")
    w()
    w(f'### {s_}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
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
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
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
    w(f"Porsi basis per lingkup (urutan KB / KA / ME / TM / PC / PT): jam orang {' / '.join(pc(j['jo'][p] / sb['orang']) for p in P)}; jam alat {' / '.join(pc(j['ja'][p] / sb['alat']) for p in P)}; unit dikerjakan {' / '.join(pc(VP[t][p]['kerja'] / sb['unit']) for p in P)}; luas {' / '.join(pc(F(LUAS[p]) / sb['luas']) for p in P)}. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    w(f"Upah langsung (K-33): SDM LANGSUNG {n2(c_['sdm_l'])} × terserap {q(j['serap'], 9)} = {n2(c_['upah_serap'])} dibagi menurut jam orang; **beban tenaga menganggur** = {n2(c_['sdm_l'])} × (1 − {q(j['serap'], 9)}) = **{n2(c_['bench'])}**.")
    w()
    tb(['Lingkup', 'Bahan', 'Upah langsung', 'Dinas', 'Subkon + lain', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Beban pokok per lingkup'],
       [[SH[p], n2(d['bahan']), n2(k_['upah']), n2(d['dinas']), n2(d['sub'] + d['lain']), n2(k_['ovh_alok']), n2(k_['ovh_gerak']), n2(k_['hpp'])]
        for p in P for k_, d in [(CO[t][p], DL[t][p])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][p]['hpp'] for p in P], n2)} + kapasitas menganggur {n2(c_['idle'])} + tenaga menganggur {n2(c_['bench'])} + amortisasi pengembangan {n2(dv['amort'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s_}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) = " + ' + '.join(f"{q(VOL_C[t][c])} × {n0(KIRIM_UNIT[c])}" for c in KIRIM_UNIT) + f" = {n2(x['kirim'])}; komisi (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w('- Piutang (K-90) per lokasi = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: ' + '; '.join(f"{c} {n2(KT[t][c]['tagihan'])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f". Cadangan akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban kerugian piutang {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + amortisasi pengembangan {n2(x['amort'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = {n2(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s_}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n2(KT[t][c]['dppn'])} × {pc(PKENA[c])}" for c in C) + f" + penagihan ulang dinas {n2(x['tagih_dinas'])}) × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif {n2(x['pool_tunai'])} + dinas {n2(x['dinas'])} + subkontraktor {n2(x['sub'])} + biaya lain {n0(x['blain'])} = {n2(x['ovh_tunai'])}.")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + overhead tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (bahan {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}. Kapitalisasi pengembangan tidak masuk dasar.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**.")
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**.")
    w()
    w(f'### {s_}.12 Modal kerja (K-90..K-96)')
    w(f"- Utang usaha bahan = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {DPO_B} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Uang muka dinas = {n2(x['dinas'])} × {HARI_UM_DINAS} ÷ {D} = {n2(x['umd'])}. Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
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
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`, `K8_BENCH`, dan `SALDO_LABA`) + saldo laba pembuka (kredit) − dividen kumulatif = nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('## 8. Rincian per lokasi (K-38, tidak memengaruhi laporan)')
w()
tb(['Bulan', 'Lokasi', 'Jam orang rencana', 'Biaya langsung', 'Pendapatan neto', 'Margin'],
   [[NB[t], SC[c], n2(l_['jam']), n2(l_['biaya']), n2(NETO_C[t][c]), n2(l_['margin'])] for t in T for c in C for l_ in [LK[t][c]]])
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
