# Membangkitkan KUNCI.md OPS-44 dari hitung.py
exec(open('/home/claude/skenario_ops44/kunci/hitung.py').read())
def n(x, d=0):
    x = F(x); q = rnd(x * 10**d); s = '-' if q < 0 else ''; q = abs(q); a_, b_ = divmod(q, 10**d)
    s += f'{a_:,}'.replace(',', '.'); return s + (',' + str(b_).zfill(d) if d else '')
def q(x):                                   # angka alami: buang nol di belakang
    s = n(x, 6); return s.rstrip('0').rstrip(',')
pc = lambda x: n(F(x) * 100, 4) + '%'
L = []; P = L.append
BL = dict(zip(T, ['Januari', 'Februari', 'Maret']))
def tab(h, rows):
    P('| ' + ' | '.join(h) + ' |'); P('|' + '---|' * len(h))
    for r in rows: P('| ' + ' | '.join(str(z) for z in r) + ' |')
    P('')
def per(label, f_): return [label] + [f_(t) for t in T]
H3 = ['Pos'] + [BL[t] for t in T]
P('# KUNCI OPS-44: skenario rekaan jasa pertambangan dengan armada alat sendiri (REKAAN)\n')
P('Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun kunci (pecahan penuh) dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. '
  '`kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = ribuan. Angka di tabel sudah dibulatkan; hitungannya tidak.\n')
P('## 1. Cerita bisnis\n')
P('Sebuah kontraktor tambang rekaan mengerjakan tiga kontrak dengan armada sendiri (6 excavator, 36 dump truck, 6 alat bantu): kontrak pengupasan dan penambangan yang sudah berjalan sejak April 2026, '
  'kontrak hauling yang baru ditandatangani Januari 2027 dengan uang muka 10%, dan kontrak sewa alat kecil yang selesai Maret 2027. Sebagian pekerjaan memakai alat sewa pihak ketiga.\n')
P('Januari: uang muka hauling 6,18 miliar masuk dan peralatan bengkel dibeli. Februari: bulan pendek, kedua engine di bawah kapasitas normal sehingga timbul beban menganggur; 4 dump truck baru dibeli 9,6 miliar, '
  'pinjaman 8 miliar cair, bonus dibayar, sewa base camp dimulai, ada pekerjaan tambah yang baru 70% disahkan, dan satu dump truck rusak. Maret: indeks harga solar naik ke 1,08 sehingga tarif naik untuk volume yang belum dikerjakan (volume yang sudah dikerjakan tetap pada nilai lamanya), '
  'kontrak sewa alat diserahterimakan dan retensinya ditagih, THR dan dividen dibayar, satu kendaraan sarana dijual.\n')
P('## 2. Angka masukan dalam bahasa biasa\n')
P('Tabel ini merangkum masukan yang paling menentukan; daftar lengkapnya `masukan/isian.csv` dan `masukan/saldo_awal.csv`.\n')
tab(['Lapis umum'] + H3[1:], [per('Hari kalender', lambda t: DAYS[t]), per('Hari kerja (K-05)', lambda t: q(HK[t])),
    per('Indeks inflasi (K-07)', lambda t: q(IINF[t]) if IINF[t].denominator < 10**7 else n(IINF[t], 8)), per('Indeks upah', lambda t: q(IUPAH[t])),
    per('Indeks harga solar kontrak', lambda t: q(g('L3.OPS44.INDEKS_SOLAR', t))), per('Harga solar per liter', lambda t: n(INV[t][SOLAR]['harga']))])
tab(['Kelas alat', 'Unit awal', 'Hari siap Jan/Feb/Mar', 'Jam per hari siap', 'Operator per unit', 'Solar/ban/pelumas per jam', 'Servis per jam', 'Premi asuransi per unit-tahun'],
    [[v, n(FL[T[0]][v]['awal']), ' / '.join(q(FL[t][v]['hs']) for t in T), q(FL[T[0]][v]['jh']), q(g('L3.OPS44.OPERATOR_UNIT', v=v)),
      ' / '.join(q(g(STD_ID[m], v=v)) for m in M), n(BO[T[0]][v]['sj']), n(g('L2.E6.PREMI_UNIT_TAHUN', v=v))] for v in V])
tab(['Kontrak', 'Item', 'Volume kontrak', 'Tarif dasar', 'Biaya anggaran per satuan (termasuk alat sewa)', 'Porsi volume Jan/Feb/Mar', 'Porsi alat sewa', 'Tarif sewa per satuan'],
    [[r, i, n(KT[T[0]][r]['vk'][i]), n(g('L3.OPS44.TARIF_DASAR', r=r, i=i)), n(KT[T[0]][r]['cu'][i]),
      ' / '.join(pc(g('L3.OPS44.PORSI_VOL_BULAN', t, r=r, i=i)) for t in T), pc(KT[T[0]][r]['psub'][i]), n(g('L3.OPS44.TARIF_SEWA_PER_SATUAN', r=r, i=i))]
     for r in RK for i in IT if KT[T[0]][r]['vk'][i]])
tab(['Kontrak', 'Anggaran overhead', 'Mobilisasi', 'Uang muka', 'Retensi', 'Termin Jan/Feb/Mar', 'Pemilik'],
    [[r, n(KT[T[0]][r]['ovh_rap']), n(g('L3.OPS44.BIAYA_MOBILISASI', r=r)), pc(g('L2.E7.UM_PCT', r=r)), pc(g('L3.OPS44.PORSI_RETENSI', r=r)),
      ' / '.join(pc(g('L3.OPS44.PORSI_TERMIN', t, r=r)) for t in T), KO[T[0]]['r'][r]['milik']] for r in RK])
tab(['Kelompok SDM', 'Orang', 'Gaji + tunjangan (Des 2026)', 'Lembur', 'Faktor THR', 'Faktor bonus'],
    [[k, n(SD[T[0]][k]['hc']), n(g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k)), q(g('L1.9.FAKTOR_THR', k=k)), q(g('L1.9.FAKTOR_BONUS', k=k))] for k in K])
P(f'Neraca pembuka: aset {n(OPEN["aset"])} = liabilitas {n(OPEN["liab"])} + ekuitas {n(OPEN["ek"])}; neraca saldo pembuka berjumlah nol.\n')

P('## 3. Armada (E6)\n')
for i, t in enumerate(T):
    x, c6 = R[t], CO[t]['_']; Ls = SD[t]['LANGSUNG']; D = DAYS[t]
    P(f'### {BL[t]}\n')
    P('**Unit, jam, dan pemakaian (K-10 sampai K-12, K-21, K-31).**\n')
    for v in V:
        f = FL[t][v]
        P(f'- {v}: unit tersedia {n(f["sedia"])} × {q(f["hs"])} hari = {q(f["uhs"])} unit-hari siap; jam operasi '
          + ' + '.join(f'{n(g("L3.OPS44.VOL_BCM", t, v=v, c=c))} ÷ {q(g("L3.OPS44.PRODUKTIVITAS", t, v=v, c=c))}' for c in JK if f['plan'][c])
          + f' = {n(f["jv"], 4)}; ÷ {q(f["jh"])} jam = {n(f["hj"], 4)} unit-hari terpakai. Unit akhir {n(f["akhir"])}.')
    P(f'- Utilisasi = {n(c6["jml"]["hj"], 4)} ÷ {q(c6["jml"]["uhs"])} = {pc(c6["util"])}; faktor serap = min(1; ÷ 0,78) = {n(c6["fs"], 6)}.\n')
    P('**Input (K-22, K-23).** Harga rata-rata = (saldo lalu + pembelian) ÷ (stok lalu + dibeli).\n')
    tab(['Input', 'Stok lalu', 'Saldo lalu', 'Pemakaian', 'Target akhir', 'Dibeli', 'Harga beli', 'Pembelian', 'Harga rata-rata', 'Saldo akhir'],
        [[m, n(z['su'], 2), n(z['sv']), n(z['pakai'], 4), n(z['target'], 4), n(z['beli'], 4), n(z['harga']), n(z['rp']), n(z['avg'], 4), n(z['ev'])] for m, z in INV[t].items()])
    P(f'**Upah harian dan premi (K-33a).** ({n(Ls["jam"], 4)} jam × {n(g("L1.9.TARIF_JAM_HARIAN", t))} + premi {n(Ls["premi0"])}) × {q(IUPAH[t])} = {n(Ls["uhb"])}.\n')
    P(f'**Pool (K-29 sampai K-32).** Bagian mengikuti kegiatan = (pemeliharaan {n(c6["gerak"][G6[5]])} + utilitas {n(c6["gerak"][G6[7]])}) = {n(c6["gt"])}. '
      f'Menganggur = {n(sm(c6["tet"].values()))} × (1 − {n(c6["fs"], 6)}) = {n(c6["idle"])}.\n')
    tab(['Pool', 'Jumlah dasar', 'Variabel', 'Tetap'] + V, [[p, n(c6['pool'][p]), n(c6['var'][p]), n(c6['tet'][p])] + [n(CO[t][v]['alok'][p]) for v in V] for p in G6]
        + [['mengikuti kegiatan', n(c6['gt']), '', ''] + [n(CO[t][v]['og']) for v in V]] + [['**overhead per kelas**', '', '', ''] + [n(CO[t][v]['ovh']) for v in V]])
    P(f'**Beban pokok per kelas (K-37).** Upah = biaya SDM LANGSUNG {n(Ls["tot"])} × 0,85 × porsi operator ({" : ".join(q(FL[t][v]["op"]) for v in V)}).\n')
    tab(['Unsur'] + V + ['Jumlah'], [[nm] + [n(f_(v)) for v in V] + [n(sm(f_(v) for v in V))] for nm, f_ in (
        ('upah operator', lambda v: CO[t][v]['upah']), ('solar', lambda v: BO[t][v]['bbm']), ('ban dan pelumas', lambda v: BO[t][v]['awat']),
        ('servis (jam × tarif × indeks)', lambda v: BO[t][v]['servis']), ('perbaikan kerusakan', lambda v: BO[t][v]['rusak']),
        ('penyusutan unit baru', lambda v: BO[t][v]['pu']), ('overhead', lambda v: CO[t][v]['ovh']), ('**beban pokok kelas**', lambda v: CO[t][v]['hpp']))])
    P(f'Beban pokok armada = {n(c6["kelas"])} + menganggur {n(c6["idle"])} = **{n(c6["hpp"])}**. Overhead tunai (K-38) = {n(c6["tunai"])}. '
      f'Klaim pulih {n(x["pulih"])}; piutang klaim (K-27) = {n(KLAIM[t]["kl"])} × {q(KLAIM[t]["p1"])} + klaim bulan lalu {n(KLAIM[t]["kl0"])} × {q(KLAIM[t]["p0"])} = {n(x["pklaim"])}; cek hari klaim (memo) {n(KLAIM[t]["cek"])} hari. Unit baru: beli {n(x["beli_unit"])}, susut {n(x["peny_unit"])}, nilai buku {n(x["nb"])}.\n')

P('## 4. Kontrak (E7)\n')
for t in T:
    k7, D = KO[t], DAYS[t]
    P(f'### {BL[t]}\n')
    for r in RK:
        d, k_ = k7['r'][r], KT[t][r]; it = [i for i in IT if k_['vk'][i]]
        P(f'**{r}**\n')
        if d['nk_lalu'] is None:
            P('- Nilai kontrak awal (K-111, seluruh volume) = ' + ' + '.join(f'{n(k_["vk"][i])} × {q(d["tarif"][i])}' for i in it) + f' = {n(d["nk0"])}.')
        else:
            P(f'- Nilai kontrak awal (K-111) = nilai bulan lalu {n(d["nk_lalu"])} + ' + ' + '.join(f'{n(k_["vk"][i])} × (1 − {q(d["kum0"][i])}) × ({q(d["tarif"][i])} − {q(d["tarif_lalu"][i])})' for i in it) + f' = {n(d["nk0"])}.')
        if d['vo']: P('- VO sah (K-112) = ' + ' + '.join(f'{n(k_["vo"][i])} × tarif efektif {q(d["tarif"][i])}' for i in it if k_['vo'][i]) + f' × 0,7 = {n(d["vo"])}.')
        P(f'- Nilai kontrak efektif = {n(d["nk0"])} + {n(d["vo_kum"])} = {n(d["nk"])}.')
        P('- Nilai terpasang (K-113) = ' + ' + '.join(f'{n(k_["vt"][i])} × {n(k_["cu"][i])}' for i in it) + f' = {n(k_["ev"])}; kumulatif {n(k_["ev0"])} + {n(k_["ev"])} = {n(k_["ev_kum"])}; ÷ {n(k_["bac"])} = progres fisik {pc(k_["prog"])}.')
        P(f'- Biaya kontrak (K-134) = upah {n(d["upah"])} (jam orang {n(k_["jo"], 2)} dari {n(k7["jml"]["jo"], 2)}) + alat sewa {n(d["sub"])} + overhead {n(d["ovh"])} + mobilisasi {n(d["mob"])} = {n(d["biaya"])}.')
        P(f'- Biaya armada dibagikan (K-142) = {n(CO[t]["_"]["kelas"])} × {n(k_["ev"])} ÷ {n(k7["jml"]["ev"])} = {n(d["arm"])}.')
        P(f'- Biaya kumulatif = {n(d["bk0"])} + {n(d["biaya"])} + {n(d["arm"])} = {n(d["bk"])}; EAC (K-114) = {n(d["bk"])} + sisa langsung {n(d["sisa"])} + sisa overhead {n(d["sisa_ovh"])} = {n(d["eac"])}; penyelesaian {pc(d["poc"])}.')
        P(f'- Pendapatan (K-115) = {n(d["nk"])} × {pc(d["poc"])} − {n(d["pk0"])} = **{n(d["pdpt"])}**.')
        P(f'- Termin (K-119) = {n(d["nk"])} × {pc(g("L3.OPS44.PORSI_TERMIN", t, r=r))} = {n(d["termin"])}; uang muka diterima {n(d["um_in"])}, dilunasi {n(d["pot"])}, saldo {n(d["um"])}; retensi ditahan {n(d["tahan"])}, ditagih {n(d["cair"])}, saldo {n(d["ret"])}.')
        P(f'- Dasar piutang = {n(d["termin"])} − {n(d["pot"])} − {n(d["tahan"])} + {n(d["cair"])} = {n(d["dp"])}; dasar PPN = {n(d["um_in"])} + {n(d["termin"])} − {n(d["pot"])} = {n(d["dppn"])}.')
        P(f'- Posisi neto (K-119a) = {n(d["neto0"])} + {n(d["pdpt"])} − {n(d["termin"])} = {n(d["neto"])}: aset kontrak {n(d["ak"])}, liabilitas kontrak {n(d["lk"])}. Beban pemeliharaan {n(d["b_peml"])}; kerugian kontrak {n(d["b_rugi"])}.\n')
    P('Regu (K-125): ' + '; '.join(f'{s} {n(SDY[t][s]["butuh"], 2)} ÷ {n(SDY[t][s]["ada"])} jam = {pc(SDY[t][s]["util"])}' for s in S)
      + f'. Faktor serap = min(1; {pc(k7["util"])} ÷ 0,7) = {n(k7["fs"], 6)}; menganggur = {n(sm(k7["tet"].values()))} × (1 − {n(k7["fs"], 6)}) + tenaga langsung tanpa jam orang {n(k7["idle_tk"])} = {n(k7["idle"])}.\n')
    tab(['Pool lapangan (K-129)', 'Jumlah dasar', 'Variabel', 'Tetap'] + RK, [[p, n(k7['pool'][p]), n(k7['var'][p]), n(k7['tet'][p])] + [n(k7['r'][r]['alok'][p]) for r in RK] for p in G7 if k7['pool'][p]]
        + [['mengikuti kegiatan', n(k7['gt']), '', ''] + [n(k7['r'][r]['og']) for r in RK]] + [['**overhead kontrak**', '', '', ''] + [n(k7['r'][r]['ovh']) for r in RK]])
    P(f'Beban pokok kontrak (K-137) = biaya kontrak {n(jr(t, "biaya"))} + pemeliharaan {n(jr(t, "b_peml"))} + kerugian {n(jr(t, "b_rugi"))} + menganggur {n(k7["idle"])} = **{n(k7["hpp"])}**.\n')

P('## 5. Lapis umum\n'); P('### SDM (K-50 sampai K-58)\n')
for t in T:
    tab([BL[t], 'Dasar upah per orang', 'Gaji', 'Upah harian + premi', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
        [[k] + [n(SD[t][k][z]) for z in ('dasar', 'gaji', 'uhb', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k in K])
P('### Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)\n')
for t in T:
    tab([BL[t], 'Harga awal', 'Akumulasi awal', 'Belanja', 'Penyusutan', 'Laba lepas', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
        [[a_] + [n(FA[t][a_][z]) for z in ('h0', 'ak0', 'capex', 'peny', 'laba', 'h', 'ak', 'adp')] for a_ in A])
P(f'Sewa: nilai kini 24 × 60.000.000 di muka pada 1% per bulan = {n(PV)}.\n')
tab(H3, [per('Bunga sewa', lambda t: n(LS[t]['bunga'])), per('Penyusutan hak guna', lambda t: n(LS[t]['peny'])), per('Liabilitas sewa', lambda t: n(LS[t]['liab'])),
         per('Aset hak guna', lambda t: n(LS[t]['rou'])), per('Amortisasi dibayar di muka', lambda t: n(PP[t]['amort'])), per('Saldo dibayar di muka', lambda t: n(PP[t]['akhir']))])
def lap(judul, ps):
    P(f'### {judul}\n'); tab(H3, [per(l_a, (lambda f_: lambda t: n(f_(t) if callable(f_) else R[t][f_]))(f_)) for l_a, f_ in ps])
lap('Laba rugi (K-40 sampai K-45, K-100, K-101)', [('Pendapatan bersih', 'pend'), ('Beban pokok armada', 'hpp6'), ('Beban pokok kontrak', 'hpp7'), ('Laba kotor', 'lk_kotor'),
    ('Promosi (10 juta × indeks)', 'promosi'), ('SDM JUAL', 'sdm_jual'), ('Penyusutan JUAL', 'peny_jual'), ('Kerugian piutang (cadangan akhir − lalu)', 'bck'), ('Tender dan jaminan (K-118)', 'tender'), ('**Beban penjualan**', 'bj'),
    ('Beban umum tunai (146 juta × indeks)', 'ga_tot'), ('SDM UMUM', 'sdm_umum'), ('Penyusutan UMUM', 'peny_umum'), ('Imbalan kerja', 'imbal'), ('Amortisasi dibayar di muka', 'amort'), ('Biaya bersama 80 juta × 25%', 'bersama'), ('**Beban umum**', 'bu'),
    ('Laba pelepasan aset', 'laba_lepas'), ('Input lain-lain', 'll'), ('Beban provisi', 'prov_b'), ('Klaim yang pulih', 'pulih'), ('**Pendapatan (beban) lain-lain**', 'lain'), ('**Laba usaha**', 'ebit'),
    ('Penyusutan total', 'peny'), ('EBITDA', 'ebitda'), ('Bunga pinjaman (saldo lalu × 10% ÷ 12)', 'bunga_bank'), ('Beban keuangan bersih', 'keu'), ('**Laba sebelum pajak**', 'lsp'),
    ('PPh tahun berjalan = (LSP kumulatif + koreksi) × 22%', 'pph_ytd'), ('Beban pajak kini', 'pph_b'), ('Beban pajak tangguhan', 'b_pt'), ('**Laba bersih**', 'lb'), ('Penghasilan komprehensif lain', 'oci_b')])
lap('PPN dan PPh (K-80 sampai K-84)', [('PPN keluaran = dasar × 11%', 'ppn_k'), ('Pembelian armada', 'beli6'), ('Alat sewa pihak ketiga', 'beli7'), ('Overhead tunai kedua engine', 'ovt'), ('Dasar pembelian non-bahan', 'dbl'),
    ('Belanja modal register', 'capex'), ('Pembelian unit armada', 'beli_unit'), ('PPN masukan = jumlah dasar × 11% × 0,9', 'ppn_m'), ('Setoran PPN (kurang bayar lalu)', 'setor'), ('Saldo PPN (bertanda)', 'ppn'),
    ('PPh 25', 'pph25'), ('PPh 29', 'pph29'), ('Utang PPh (bertanda)', 'pph')])
lap('Modal kerja (K-90 sampai K-96)', [('Piutang ' + c, (lambda c: lambda t: R[t]['piut_c'][c])(c)) for c in C] + [('Cadangan kerugian', 'ckpn'), ('Persediaan input', 'pers'), ('Piutang klaim', 'pklaim'), ('Aset kontrak', 'ak'),
    ('Piutang retensi', 'ret'), ('Uang muka pemasok', 'umpk'), ('Dibayar di muka', 'prepaid'), ('**Aset modal kerja**', 'mka'), ('Utang usaha', 'ub'), ('Utang lain-lain', 'ul'), ('Akrual', 'akr'), ('Utang THR', 'thr'), ('Utang bonus', 'bon'),
    ('Utang gaji', 'ug'), ('Utang BPJS', 'ubp'), ('Imbalan kerja', 'imb'), ('Utang PPh', 'pph'), ('Saldo PPN', 'ppn'), ('Provisi umum', 'prov'), ('Liabilitas kontrak', 'lk'), ('Uang muka kontrak', 'um'), ('Provisi pemeliharaan', 'peml'),
    ('**Liabilitas modal kerja**', 'mkl')])
lap('Arus kas (K-103, K-71)', [('Laba bersih', 'lb'), ('+ Penyusutan total', 'peny'), ('+ Pajak tangguhan', 'b_pt'), ('− Laba pelepasan', 'laba_lepas'), ('− Kenaikan aset modal kerja', lambda t: R[t]['mka'] - R[t]['o']['mka']),
    ('+ Kenaikan liabilitas modal kerja', lambda t: R[t]['mkl'] - R[t]['o']['mkl']), ('− Pengukuran kembali imbalan', 'ukur'), ('**Operasi**', 'op'), ('**Investasi**', 'inv'), ('Pencairan', 'cairk'), ('Angsuran', 'angs'),
    ('Pokok sewa', lambda t: LS[t]['pokok']), ('Dividen', 'div'), ('**Pendanaan sebelum revolver**', 'fin0'), ('Revolver', 'rv'), ('Arus kas bersih', 'akb'), ('Kas awal', lambda t: R[t]['o']['kas']), ('**Kas akhir**', 'kas')])
lap('Neraca (K-102)', [('Kas', 'kas'), ('Aset modal kerja', 'mka'), ('Aset tetap register neto', lambda t: R[t]['fa_h'] - R[t]['fa_ak']), ('Aset dalam penyelesaian', 'adp'), ('Aset hak guna', 'rou'), ('Unit armada baru', 'nb'), ('Pajak tangguhan', 'pt'),
    ('**Jumlah aset**', 'aset'), ('Liabilitas modal kerja', 'mkl'), ('Pinjaman', lambda t: R[t]['ki'] + R[t]['rk']), ('Liabilitas sewa', 'ls'), ('**Jumlah liabilitas**', 'liab'), ('Modal', 'modal'), ('Saldo laba', 'sl'), ('Akumulasi OCI', 'oci'), ('**Ekuitas**', 'ek')])
P('## 6. Pemeriksaan sendiri\n')
ck = periksa(); assert not [1 for z in ck if z[2] != 0]
P(f'{len(ck)} identitas bernilai nol persis (pecahan penuh): ' + '; '.join(sorted({b_ for _, b_, _ in ck})) + '. Kas dihitung ulang dengan metode langsung dan sama. '
  'Baris `AKUN:` neraca berjumlah nol tiap bulan; akun laba rugi tanpa `IDLE` berjumlah minus laba bersih kumulatif.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(L), 'baris')
