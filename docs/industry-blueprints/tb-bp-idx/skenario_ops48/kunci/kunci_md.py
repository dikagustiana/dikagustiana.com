# Membangkitkan KUNCI.md OPS-48 dari hitung.py: masukan dan langkah hitung per pos per bulan.
exec(open('/home/claude/skenario_ops48/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []; P = L.append
def n(v, d=2):
    v = F(v); q = rnd(v * 10**d); s = '-' if q < 0 else ''; q = abs(q)
    s += f'{q // 10**d:,}'.replace(',', '.')
    f = str(q % 10**d).zfill(d).rstrip('0') if d else ''
    return s + (',' + f if f else '')
def pc(v): return n(F(v) * 100, 4) + '%'
def tab(h, rows):
    P('| ' + ' | '.join(h) + ' |'); P('|' + '---|' * len(h))
    for r_ in rows: P('| ' + ' | '.join(str(c) for c in r_) + ' |')
    P('')
def plus(xs): return ' + '.join(n(v) if v >= 0 else f'({n(v)})' for v in xs)
P('''# KUNCI OPS-48: skenario rekaan hotel (REKAAN)

Disusun dari `KEBIJAKAN.md` OPS-48 dan `masukan/` yang sudah ditetapkan, dengan pola lapis umum hitung tangan OPS-40. Tidak ada registry, mesin, atau keluaran mesin yang dibaca. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan sampai 2 desimal, `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` 6 desimal. Skrip: `/home/claude/skenario_ops48/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah hotel rekaan menjual 120 kamar per malam dan 4 ruang pertemuan per sesi (2 sesi per hari) lewat tiga kanal: langsung, OTA (komisi 15%), dan korporat. Tamu juga membeli makanan di restoran, paket banquet, serta minibar dan laundry. Sebagian kamar out of order tiap bulan. Tamu langsung dan korporat membayar sebagian di muka, semua kanal menaruh deposit jaminan, dan no-show ditagih dari deposit itu. Harga kamar dan ruang ditambah pajak daerah 10% dan service charge 5%, yang disetor bulan berikutnya.

Februari sepi: okupansi total di bawah okupansi normal 70%, jadi timbul beban kapasitas menganggur. Maret penuh: permintaan kamar 3.900 malam melebihi kapasitas 3.689, dipenuhi pro rata. Upah naik 4% mulai Februari. Kendaraan antar jemput disewa mulai Februari, renovasi kamar siap Maret, kendaraan operasional dilepas rugi di Maret, THR dibayar Maret, dan dividen Rp2 miliar di Maret membuat rekening koran ditarik lagi.

## 2. Angka masukan
''')
P('### Kalender dan indeks (K-05, K-07)\n')
tab(['Bulan', 'Hari kalender', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
    [[t, DAYS[t], pc(x_('L1.1.INFLASI', t)), n(IINF[t], 8), pc(x_('L1.1.NAIK_UPAH', t)), n(IUPAH[t], 4)] for t in T])
P('### Semua isian (`masukan/isian.csv`, apa adanya)\n')
NM = {r_['id']: r_['label_id'] for r_ in rd('DAFTAR-INPUT.csv')}
by = {}
for (i_, ix_, p_), v in ISI.items(): by.setdefault((i_, ix_), []).append((p_, v))
def nv(v):
    try: return n(F(v), 6)
    except ValueError: return v
tab(['Input', 'Arti', 'Untuk', 'Nilai'], [[i_, NM[i_], ix_.replace('|', ', ') or '-', '; '.join((nv(v) if p_ == '*' else f'{p_[-2:]}: {nv(v)}') for p_, v in w)] for (i_, ix_), w in by.items()])
P('### Saldo pembuka 31 Des 2026 (yang tidak nol)\n')
tab(['Pos', 'Untuk', 'Nilai'], [[a_, b_ or '-', n(v)] for (a_, b_), v in SAW.items() if v])
P(f'Aset {n(OPEN["aset"])} = liabilitas {n(OPEN["liab"])} + ekuitas {n(OPEN["ek"])}. Aset modal kerja {n(OPEN["mka"])}; liabilitas modal kerja {n(OPEN["mkl"])}.\n')
P(f'Sewa (K-64): nilai kini 24 pembayaran 18 juta di muka, 1% per bulan = {n(PV)}; penyusutan aset hak guna = {n(PV)} ÷ 24 = {n(PV / 24)} per bulan.\n')
P('## 3. Langkah hitung per bulan\n')
for i, t in enumerate(T):
    x, v, co, sd = R[t], V[t], CO[t], SD[t]; z, p = x['z'], x['p']; D = DAYS[t]; I = n(IINF[t], 8)
    P(f'### {t}\n'); P('**Kapasitas dan volume (K-20 sampai K-23a)**\n')
    for q in TP:
        P(f'- {q}: tidak tersedia {n(v["ooo"][q])} ÷ {D} = {n(v["tutup"][q])}; tersedia {n(v["fisik"][q])} − {n(v["tutup"][q])} = {n(v["sedia"][q])}; kapasitas {n(v["sedia"][q])} × {n(v["hjual"][q])} hari × {n(v["put"][q])} = {n(v["kap"][q])}; diminta {n(v["minta_t"][q])}; terjual {n(v["jt"][q])} (okupansi {pc(v["okt"][q])}); jam orang {n(v["jt"][q])} × {n(v["jo_u"][q], 6)} = {n(v["jo"][q])}; jam alat {n(v["jt"][q])} × {n(v["ja_u"][q])} = {n(v["ja"][q])}.')
    P(f'- Okupansi total {n(v["jtot"])} ÷ {n(S(v["kap"].values()))} = {pc(v["okup"])}; faktor serap min(1; {n(v["okup"], 6)} ÷ {n(v["onorm"])}) = {n(v["fs"], 6)}.\n')
    P('**Pendapatan kamar dan ruang (K-10 sampai K-14, K-21)**\n')
    tab(['Tipe', 'Kanal', 'Diminta', 'Terjual', 'Ditolak', 'Tarif', 'Kotor', 'Potongan', 'Neto'],
        [[a_, c, n(v['minta'][a_, c]), n(v['jual'][a_, c], 6), n(v['tolak'][a_, c], 6), n(x['trf'][a_, c]), n(x['kot'][a_, c]), f'{pc(x["dpc"][a_, c])} = {n(x["pot"][a_, c])}', n(x['net'][a_, c])] for a_ in TP for c in C])
    P('**Layanan (K-15, K-23)**\n')
    tab(['Lini', 'Kanal', 'Dasar × intensitas', 'Volume', 'Tarif', 'Pendapatan'],
        [[q, c, f'{n(v["jual"][RP if q == BQ else KM, c], 6)} × {n(v["ints"][q])}', n(v['vol'][q, c], 6), n(x['tl'][q, c]), n(x['lay'][q, c])] for q in Q for c in C])
    P('**Per kanal: pendapatan neto, uang muka, deposit, pungutan, aset kontrak, piutang (K-16 sampai K-19b, K-41, K-90)**\n')
    rows = [('Pendapatan neto kapasitas', lambda c: n(x['kap_c'][c])), ('Pendapatan neto kanal', lambda c: n(x['neto'][c])),
            ('Uang muka diterima', lambda c: f'{pc(x_("L3.OPS48.PORSI_MUKA", t, c=c))} × {n(x["kot"][KM, c] + x["kot"][RP, c])} = {n(x["trm"][c])}'),
            ('Uang muka diperhitungkan', lambda c: (plus([TERIMA[c, tj][0] / TERIMA[c, tj][1] for tj in T[:i + 1] if TERIMA[c, tj][0] and mi(t) < mi(tj) + TERIMA[c, tj][1]]) + ' = ' if x['hit'][c] else '') + n(x['hit'][c])),
            ('Saldo uang muka', lambda c: f'{n(p["muka"][c])} + {n(x["trm"][c])} − {n(x["hit"][c])} = {n(z["muka"][c])}'),
            ('Deposit diterima', lambda c: n(x['jam'][c])), ('No-show ditagih', lambda c: f'{pc(x["nsp"][c][0])} × {pc(x["nsp"][c][1])} × {n(x["kot"][KM, c])} = {n(x["ns"][c])}'),
            ('Deposit dikembalikan', lambda c: n(x['jkb'][c])), ('Saldo deposit', lambda c: n(z['dep'][c])),
            ('Pungutan = saldo utangnya', lambda c: f'{pc(x["pp"])} × {n(x["kap_c"][c])} = {n(x["pgt"][c])}'), ('Pungutan disetor', lambda c: n(x['stp'][c])),
            ('Aset kontrak', lambda c: f'{n(x["kap_c"][c])} × {n(x["hbt"][c])} ÷ {D} = {n(z["ak"][c])}'), ('Komisi', lambda c: n(x['kom'][c])),
            ('Piutang', lambda c: f'{n(x["tag"][c])} × {n(x["dso"][c])} ÷ {D} = {n(z["piut"][c])}'), ('Cadangan kerugian', lambda c: f'{pc(x["cpc"][c])} = {n(z["ckpn"][c])}')]
    tab(['Pos'] + C, [[a_] + [f(c) for c in C] for a_, f in rows])
    P(f'Pendapatan bersih = {plus(x["neto"].values())} = **{n(x["pend"])}**.\n')
    P('**Bahan (K-24, K-26, K-27)**\n')
    tab(['Bahan', 'Stok awal', 'Pakai', 'Target stok', 'Beli', 'Harga', 'Beli Rp', 'Harga rata-rata', 'Pakai Rp', 'Stok akhir', 'Saldo Rp'],
        [[m, n(b['sq']), n(b['use']), f'{n(b["use_n"])} × {n(b["dio"])} ÷ {D} = {n(b["target"])}', n(b['beli']), n(b['h']), n(b['rp']), f'({n(b["sv"])} + {n(b["rp"])}) ÷ ({n(b["sq"])} + {n(b["beli"])}) = {n(b["avg"], 4)}', n(b['urp']), n(b['eq']), n(b['ev'])] for m, b in BH[t].items()])
    P('**SDM (K-50 sampai K-58)**\n')
    tab(['Kelompok', 'Orang', 'Dasar upah', 'Gaji + lembur', 'Upah harian', 'THR', 'Bonus', 'BPJS (Kes; JHT; JKK; JKM; JP)', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
        [[k, n(s['hc']), n(s['ds']), n(s['gj']), n(s['har']), n(s['thr']), n(s['bon']), '; '.join(n(w) for w in s['bp'].values()) + f' = {n(s["ib"])}', n(s['tot']), n(s['ug']), n(s['ub']), n(s['th1']), n(s['bo1'])] for k, s in sd.items()])
    P(f'Upah harian = {n(v["jo"][KM])} jam × {n(x_("L1.9.TARIF_JAM_HARIAN", t))} × {n(IUPAH[t], 4)} = {n(sd["LANGSUNG"]["har"])}.\n')
    P('**Energi, pool, dan overhead (K-28 sampai K-32)**\n')
    P(f'- Energi per kamar = {" + ".join(f"{n(co["pk"][j])} × {n(co["hj"][j])}" for j in J)} = {n(co["eu"])}; energi kamar = {n(v["jt"][KM])} × {n(co["eu"])} × {I} = {n(co["en_t"][KM])}.')
    for q in (RS, BQ): P(f'- Gas {q} = {n(v["vq"][q])} × {n(co["gq"][q])} × {n(co["hj"]["gas"])} × {I} = {n(co["en_q"][q])}.')
    for g in G[3:6]: P(f'- {g}, bagian mengikuti kegiatan = {n(co["trf"][g])} × {n(S(v[BAS[g]].values()))} × {I} = {n(co["grk"][g])}.')
    P('')
    tab(['Pool (bagian dasar)', 'Nilai', 'Variabel', 'Tetap', 'Tetap menganggur', 'Ke ' + KM, 'Ke ' + RP],
        [[g, n(co['pool'][g]), n(co['var'][g]), n(co['tet'][g]), n(co['tet'][g] * (1 - v['fs'])), n(co['alok'][KM, g]), n(co['alok'][RP, g])] for g in G]
        + [['Jumlah', n(S(co['pool'].values())), n(S(co['var'].values())), n(S(co['tet'].values())), n(co['idle']), n(co['al_t'][KM]), n(co['al_t'][RP])]])
    P('**Beban pokok (K-33 sampai K-37)**\n')
    for q in TP: P(f'- {q}: bahan {n(co["bt"][q])} + upah langsung {n(co["upah"][q])} + energi {n(co["en_t"][q])} + overhead ({n(co["al_t"][q])} + {n(co["grk_t"][q])} = {n(co["ovh"][q])}) = {n(co["hpt"][q])}.')
    for q in Q: P(f'- {q}: bahan {n(co["bq"][q])} + gas {n(co["en_q"][q])} = {n(co["hpq"][q])}.')
    P(f'- Beban pokok penjualan = {plus(list(co["hpt"].values()) + list(co["hpq"].values()))} + menganggur {n(co["idle"])} = **{n(co["hpp"])}**.')
    P(f'- Biaya operasi tunai engine (K-38) = pool 4 sampai 10 dasar {n(S(co["pool"][g] for g in G[3:]))} + bagian mengikuti kegiatan {n(S(co["grk"].values()))} + energi langsung {n(co["en"])} = {n(co["tunai"])}.')
    P(f'- Memo: tarif bersih = ({n(S(x["net"][KM, c] for c in C))} − {n(x["komisi"])}) ÷ {n(v["jt"][KM])} = {n(x["adr"])}; biaya operasi per kamar tersedia = ({n(co["hpp"])} + {n(x["komisi"])}) ÷ {n(v["kap"][KM])} = {n(x["bok"])}.\n')
    P('**Aset tetap, sewa, dibayar di muka (K-60 sampai K-65)**\n')
    tab(['Aset', 'Harga awal', 'Akumulasi awal', 'Belanja modal', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba (rugi) lepas'],
        [[a_, n(d['h0']), n(d['ak0']), n(d['capex']), n(d['peny']), n(d['h']), n(d['ak']), n(d['adp']), n(d['laba'])] for a_, d in FA[t].items()])
    s = LS[t]; P(f'- Liabilitas sewa = {n(s["l0"])} + {n(s["tambah"])} + bunga {n(s["bunga"])} − {n(s["bayar"])} = {n(s["liab"])}; aset hak guna = {n(s["r0"])} + {n(s["tambah"])} − {n(s["peny"])} = {n(s["rou"])}.')
    s = PP[t]; P(f'- Dibayar di muka = {n(s["awal"])} + {n(s["bayar"])} − ({n(s["am0"])} + {n(s["am1"])}) = {n(s["akhir"])}.\n')
    P('**Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100)**\n')
    P(f'- Beban penjualan = komisi {n(x["komisi"])} + promosi {n(x["promosi"])} + listing {n(x["listing"])} + SDM {n(sd["JUAL"]["tot"])} + penyusutan {n(x["pj"])} + kerugian piutang ({n(S(z["ckpn"].values()))} − {n(S(p["ckpn"].values()))} = {n(x["bck"])}) + khusus {n(x["khusus"])} = **{n(x["bj"])}**.')
    P(f'- Beban umum = tunai {n(x["gat"] / IINF[t])} × {I} = {n(x["gat"])} + SDM {n(sd["UMUM"]["tot"])} + penyusutan {n(x["pu"])} + imbalan kerja {n(x["imbl"])} + amortisasi {n(PP[t]["amort"])} + biaya bersama {n(x["bersama"])} = **{n(x["bu"])}**.')
    P(f'- Lain-lain = pelepasan {n(x["lepas"])} + no-show {n(x["nst"])} + lain {n(x["ll"])} − provisi {n(x["pvb"])} = **{n(x["lain"])}**.')
    P(f'- Laba kotor = {n(x["pend"])} − {n(x["hpp"])} = {n(x["pend"] - x["hpp"])}; laba usaha = {n(x["pend"] - x["hpp"])} − {n(x["bj"])} − {n(x["bu"])} + ({n(x["lain"])}) = **{n(x["ebit"])}**.')
    P(f'- Penyusutan total = {n(x["pat"])} + {n(LS[t]["peny"])} = {n(x["pnt"])}; EBITDA = {n(x["ebit"] + x["pnt"])}.')
    P('- Beban keuangan = ' + ' + '.join(f'{n(p["pin"][f])} × {pc(x_("L1.12.BUNGA_PCT", t, f=f))} ÷ 12 = {n(x["bg"][f])}' for f in FAS) + f' + bunga sewa {n(LS[t]["bunga"])} − pendapatan bunga {n(x["pdb"])} = **{n(x["keu"])}**.')
    P(f'- Laba sebelum pajak = {n(x["ebit"])} − {n(x["keu"])} = **{n(x["lsp"])}**.')
    P(f'- PPh tahun berjalan = 22% × ({n(z["lsp_k"])} + {n(z["kor_k"])}) = {n(z["pph_k"])}; pajak kini = {n(z["pph_k"])} − {n(p["pph_k"])} = {n(x["pph"])}; pajak tangguhan = {n(p["dta"])} − {n(z["dta"])} = {n(x["tgh"])}.')
    P(f'- Laba bersih = {n(x["lsp"])} − {n(x["pph"])} − ({n(x["tgh"])}) = **{n(x["lb"])}**; penghasilan komprehensif lain {n(x["oci"])}; laba komprehensif {n(x["lb"] + x["oci"])}.\n')
    P('**Modal kerja (K-56, K-66, K-81 sampai K-96)**\n')
    P(f'- Pembelian bahan {n(x["beli"])}; utang usaha = {n(x["beli"])} × {n(x["dpob"])} ÷ {D} = {n(z["ub"])}.')
    P(f'- Dasar pembelian non-bahan = {n(x["gat"])} + {n(co["tunai"])} + {n(x["promosi"])} + {n(x["listing"])} + {n(x["khusus"])} = {n(x["dl"])}; utang lain-lain = × {n(x["dpol"])} ÷ {D} = {n(z["ul"])}.')
    P(f'- Akrual = ({n(x["gat"])} + {n(co["tunai"])}) × {n(x["hak"])} ÷ {D} = {n(z["akr"])}.')
    P(f'- Imbalan kerja = {n(p["imb"])} + {n(x["imbl"])} − {n(x["pes"])} + {n(x["uu"])} = {n(z["imb"])}; provisi = {n(p["prov"])} + {n(x["pvb"])} − {n(x["pvp"])} = {n(z["prov"])}.')
    P(f'- Utang PPh = {n(p["pph"])} + {n(x["pph"])} − {n(x["p25"])} − {n(x["p29"])} = {n(z["pph"])}. PPN keluaran, masukan, setoran, dan saldo = 0.')
    P(f'- Aset modal kerja = piutang {n(S(z["piut"].values()))} − cadangan {n(S(z["ckpn"].values()))} + persediaan {n(z["pers"])} + aset kontrak {n(S(z["ak"].values()))} + dibayar di muka {n(z["pre"])} = **{n(z["mka"])}**.')
    P(f'- Liabilitas modal kerja = utang usaha {n(z["ub"])} + lain-lain {n(z["ul"])} + akrual {n(z["akr"])} + THR {n(z["thr"])} + gaji {n(z["ug"])} + BPJS {n(z["ubp"])} + bonus {n(z["bon"])} + imbalan {n(z["imb"])} + PPh {n(z["pph"])} + provisi {n(z["prov"])} + uang muka {n(S(z["muka"].values()))} + deposit {n(S(z["dep"].values()))} + pungutan {n(S(z["pgt"].values()))} = **{n(z["mkl"])}**.\n')
    P('**Arus kas (K-71, K-103)**\n')
    P(f'- Operasi = {n(x["lb"])} + {n(x["pnt"])} + ({n(x["tgh"])}) − ({n(x["lepas"])}) − ({n(z["mka"])} − {n(p["mka"])}) + ({n(z["mkl"])} − {n(p["mkl"])}) − {n(x["uu"])} = **{n(x["op"])}**.')
    P(f'- Investasi = {n(x["hasil"])} − {n(x["capex"])} = **{n(x["inv"])}**.')
    P(f'- Pendanaan sebelum rekening koran = −{n(S(x["angs"].values()))} − {n(LS[t]["pokok"])} − {n(x["div"])} = **{n(x["fin0"])}**.')
    P(f'- Kas sebelum rekening koran = {n(p["kas"])} + ({n(x["op"])}) + ({n(x["inv"])}) + ({n(x["fin0"])}) = {n(x["pra"])}; kas minimum {n(x["km"])}; penarikan (pelunasan) {n(x["rv"])}; saldo rekening koran {n(z["pin"][RVK])}.')
    P(f'- Pendanaan {n(x["fin"])}; arus kas bersih {n(x["net_kas"])}; kas akhir **{n(z["kas"])}** (metode langsung: {n(x["kas_l"])}).\n')
    P('**Neraca (K-102)**\n')
    P(f'- Aset = kas {n(z["kas"])} + modal kerja {n(z["mka"])} + aset tetap ({n(x["h"])} − {n(x["akum"])}) + AdP {n(x["adp"])} + hak guna {n(z["rou"])} + pajak tangguhan {n(z["dta"])} = **{n(z["aset"])}**.')
    P(f'- Liabilitas = modal kerja {n(z["mkl"])} + pinjaman {n(S(z["pin"].values()))} + sewa {n(z["ls"])} = **{n(z["liab"])}**.')
    P(f'- Ekuitas = modal {n(z["modal"])} + saldo laba ({n(p["sl"])} + {n(x["lb"])} − {n(x["div"])} = {n(z["sl"])}) + OCI {n(z["oci"])} = **{n(z["ek"])}**. Selisih {n(z["aset"] - z["liab"] - z["ek"])}.\n')
pr = periksa()
P('## 4. Pemeriksaan sendiri\n')
P(f'{len(pr)} butir, {S(1 for q in pr if q[2] != 0)} yang tidak nol (pecahan eksak): neraca, kas tidak langsung lawan langsung, pool lawan alokasi dan menganggur, upah, bahan, beban pokok menurut sifat, permintaan, uang muka, deposit, pungutan. Jumlah akun neraca TB juga nol tiap bulan, dan jumlah akun laba rugi TB = −laba bersih kumulatif + saldo `IDLE`.\n')
P('## 5. Akun `HPP` di TB (O.2, revisi 11)\n')
P('Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).\n')
kum, bl, br = F(0), F(0), []
for t in T:
    bt, bq = S(CO[t]['bt'].values()), S(CO[t]['bq'].values()); kum += bt + bq; bl += R[t]['beli']; pa = R[t]['z']['pers']
    br.append([t, n(bt), n(bq), n(bt + bq), n(kum), f"{n(OPEN['pers'])} + {n(bl)} − {n(pa)} = {n(OPEN['pers'] + bl - pa)}"])
tab(['Bulan', 'Kamar (amenities, linen, suku cadang)', 'Restoran dan banquet (makanan dan minuman)', 'Dipakai bulan ini', 'Saldo `HPP`', 'Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN`'], br)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
