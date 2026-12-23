# Membangkitkan KUNCI.md OPS-55 dari hitung.py: aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops55/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=8):
    s = f"{float(F(x)):.{d}f}"
    return (s.rstrip('0').rstrip('.') if '.' in s else s).replace('.', ',')
def r0(x): return f(x, 0)
def pc(x): return n(F(x) * 100, 4) + '%'
NB = dict(zip(T, ['Januari', 'Februari', 'Maret']))
L = []
def w(*s): L.extend(s or ['']); L.append('') if s else None
def tb(head, rows):
    L.append('| ' + ' | '.join(head) + ' |'); L.append('|' + '---|' * len(head))
    for r_ in rows: L.append('| ' + ' | '.join(str(c) for c in r_) + ' |')
    L.append('')
def tri(id_, **ix): return ' / '.join(n(I_(id_, t, **ix)) for t in T)
def tr0(id_, **ix): return ' / '.join(r0(I_(id_, t, **ix)) for t in T)
def tpc(id_, **ix): return ' / '.join(pc(I_(id_, t, **ix)) for t in T)
t0 = T[0]

w('# KUNCI OPS-55: taman rekreasi air dan wahana (REKAAN)')
w('Kunci dihitung tangan dari `KEBIJAKAN.md` OPS-55 dan `masukan/` apa adanya. Rumus registry, skrip mesin, dan keluaran mesin tidak dibaca. Semua data rekaan.')
w('Rupiah ditampilkan 2 desimal (titik ribuan, koma desimal), tetapi hitungannya memakai pecahan penuh (K-01). `kunci.csv` dibulatkan ke rupiah; `kunci_rinci.csv` 6 desimal. '
  'Skrip: `/home/claude/skenario_ops55/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`. Deret tiga angka berurutan Januari / Februari / Maret.')
w('## 1. Cerita bisnis')
w('Taman air rekaan menjual dua kapasitas: kuota 1.200 pengunjung per hari dan 3 slot venue acara per hari. Tiketnya lewat loket, online, dan agen; venue hanya lewat online dan agen. '
  'Pengunjung juga belanja makanan dan minuman, merchandise, dan wahana berbayar.')
w('Januari ramai: 40.000 pengunjung diminta, kuota hanya 37.200, jadi 2.800 ditolak. Februari sepi: taman tutup 3 hari, wahana berhenti 40 jam, dan okupansi jatuh di bawah okupansi normal sehingga muncul beban kapasitas menganggur. '
  'Maret pulih: wahana baru siap pakai, kendaraan operasional dilepas, THR dan dividen dibayar. Upah naik 4% mulai Februari, dan kereta wisata disewa mulai Februari.')
w('## 2. Angka masukan')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Inflasi', 'Indeks inflasi', 'Indeks upah'], [[t, DAYS[t], r0(I_('L1.1.HARI_LIBUR', t)), pc(I_('L1.1.INFLASI', t)), n(IINF[t], 12), n(IUPAH[t])] for t in T])
tb(['Per kanal'] + C, [[nm] + [fn(id_, c=c) for c in C] for nm, id_, fn in [
    ('Pengunjung diminta', L3 + 'PENGUNJUNG_DIMINTA', tr0), ('Slot venue diminta', L3 + 'SLOT_DIMINTA', tr0), ('Harga tiket dasar', L3 + 'HARGA_TIKET', tr0), ('Premi musim', L3 + 'PREMI_MUSIM', tpc),
    ('Diskon paket', L3 + 'DISKON_PAKET', tpc), ('Porsi tiket dikompensasi', L3 + 'KOMPENSASI_PCT', tpc), ('Tarif venue', L3 + 'TARIF_VENUE', tr0), ('Porsi dibayar di muka', L3 + 'PORSI_MUKA', tpc),
    ('Masa uang muka (bulan)', L3 + 'MASA_TIKET_MUKA', tr0), ('Tiket tidak dipakai', L3 + 'NOSHOW_PCT', tpc), ('Pajak hiburan', L5 + 'PUNGUT_PCT', tpc), ('Hari belum bernota', L5 + 'HARI_BELUM_TAGIH', tr0),
    ('Nilai transaksi makanan minuman', L3 + 'CHECK_FNB', tr0), ('Nilai transaksi merchandise', L3 + 'CHECK_MERCH', tr0), ('Tarif wahana berbayar', L3 + 'TARIF_WAHANA_TAMBAHAN', tr0),
    ('Komisi', 'L1.8.KOMISI_PCT', tpc), ('Hari piutang', 'L1.14.DSO', tr0), ('Cadangan kerugian', 'L1.14.CKPN_PCT', tpc), ('Beban penjualan khusus', L5 + 'BEBAN_JUAL_LAIN', tr0), ('Listing', 'L1.8.LISTING', tr0)]])
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'], [[k, r0(I_('L1.9.HC_DASAR', t0, k=k)), r0(I_('L1.9.GAJI_POKOK', t0, k=k)), r0(I_('L1.9.TUNJANGAN', t0, k=k)),
   pc(I_('L1.9.LEMBUR_PCT', t0, k=k)), n(I_('L1.9.FAKTOR_THR', t0, k=k)), n(I_('L1.9.FAKTOR_BONUS', t0, k=k))] for k in K])
tb(['Aset', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Perolehan', 'Harga awal', 'Akumulasi awal'], [[a_, AS[a_]['tuj'], r0(AS[a_]['umur']), r0(AS[a_]['sisa']), AS[a_]['tgl'] or f'siap {AS[a_]["siap"]}', r0(AS[a_]['h0']), r0(AS[a_]['ak0'])] for a_ in A])
w(f'Neraca pembuka: aset {r0(OPEN["aset"])} = liabilitas {r0(OPEN["liab"])} + ekuitas {r0(OPEN["ek"])}. `tb_awal.csv` berjumlah nol.')
w(f'Liabilitas sewa awal (K-64) = jumlah {r0(SEWA_BAYAR)} ÷ (1 + {n(r)})^n untuk n = 0 sampai {SEWA_MASA - 1} = **{f(PV)}**; penyusutan hak guna {f(PV / SEWA_MASA)} per bulan.')

for i, t in enumerate(T):
    x, v, p, co = R[t], V[t], P[t], CO[t]; D = DAYS[t]; I = IINF[t]; aw = x['awal']; h_ = lambda id_, **k: r0(I_(id_, t, **k))
    w(f'## {3 + i}. {NB[t]} 2027 ({D} hari; indeks inflasi {n(I, 12)}; indeks upah {n(IUPAH[t])})')
    w('### a. Kapasitas dan volume (K-20 sampai K-23a)')
    tb(['Tipe', 'Kapasitas', 'Diminta', 'Terjual', 'Okupansi', 'Jam orang', 'Jam alat', 'Luas'], [[tp, f'{r0(v["sedia"][tp])} × {r0(v["hjual"][tp])} hari = {r0(v["kap"][tp])}', r0(v['minta_t'][tp]), r0(v['jual_t'][tp]),
        pc(v['okup_t'][tp]), f'× {n(v["jo_u"][tp])} = {f(v["jo"][tp])}', f'× {n(v["ja_u"][tp])} = {f(v["ja"][tp])}', r0(v['luas'][tp])] for tp in TP])
    tb(['Tipe', 'Kanal', 'Terjual', 'Ditolak'], [[tp, c, (f'{r0(v["minta"][(tp, c)])} × {r0(v["kap"][tp])} ÷ {r0(v["minta_t"][tp])} = ' if v['minta_t'][tp] > v['kap'][tp] else '') + f(v['jual'][(tp, c)]), f(v['tolak'][(tp, c)])] for tp in TP for c in C])
    w(f'Okupansi total = {r0(v["unit_tot"])} ÷ {r0(sum(v["kap"].values()))} = **{n(v["okup"], 10)}**. Faktor serap = min(1; okupansi ÷ {n(I_(L5 + "OKUPANSI_NORMAL", t))}) = **{n(v["fs"], 10)}**.')
    w('### b. Pendapatan (K-10 sampai K-16)')
    w(f'Porsi jam henti = {h_(L3 + "JAM_HENTI_WAHANA")} ÷ ({h_(L3 + "JAM_OPERASI_WAHANA")} × {r0(v["hjual"][KP])}) = {n(p["porsi_henti"], 10)}.')
    tb(['Kanal', 'Harga efektif', 'Tiket kotor', 'Potongan', 'Persen kompensasi', 'Kompensasi', 'Tiket neto', 'Venue'], [[c, r0(p['hef'][c]), f(p['rev'][(KP, c)]['kot']), f(p['rev'][(KP, c)]['pot']), n(p['klp'][c], 10),
        f(p['rev'][(KP, c)]['kl']), f(p['rev'][(KP, c)]['neto']), f'{r0(v["jual"][(SV, c)])} × {r0(p["rev"][(SV, c)]["trf"])} = {r0(p["rev"][(SV, c)]["kot"])}'] for c in C])
    tb(['Lini', 'Kanal', 'Transaksi × nilai'], [[q, c, f'{r0(v["jual"][(KP, c)])} × {n(v["inten"][q])} × {r0(p["trq"][q][c])} = {f(p["lay"][q][c])}'] for q in Q for c in C])
    tb(['Kanal', 'Neto kapasitas', 'Belanja', 'Pendapatan neto kanal'], [[c, f(p['kaps_c'][c]), f(p['lay_c'][c]), f'**{f(p["neto_c"][c])}**'] for c in C])
    w(f'**Pendapatan bersih** = **{f(p["pend"])}**.')
    w('### c. Uang muka, tiket hangus, pungutan, aset kontrak (K-18 sampai K-19b)')
    tb(['Kanal', 'Uang muka: lalu + diterima − diperhitungkan', 'Tiket hangus', 'Pajak hiburan = saldo akhir', 'Disetor', 'Aset kontrak'], [[c,
        f'{f(p["muka0"][c])} + {f(p["terima"][c])} − {f(p["diakui"][c])} = **{f(p["muka"][c])}**', f(p['hangus'][c]), f(p['pungut'][c]), f(p['setor_pungut'][c]), f(p['kontrak'][c])] for c in C])
    w('Diperhitungkan: ' + '; '.join(f'{c} = ' + ' + '.join(f'{f(P[tj]["terima"][c])} ÷ {r0(I_(L3 + "MASA_TIKET_MUKA", tj, c=c))}' for tj in T if mi(tj) <= mi(t) < mi(tj) + I_(L3 + 'MASA_TIKET_MUKA', tj, c=c)) for c in (ON, AG)) + '.')
    w('### d. Bahan dan energi (K-24 sampai K-28)')
    tb(['Bahan', 'Stok lalu', 'Pemakaian', 'Target akhir', 'Dibeli', 'Pembelian Rp', 'Harga rata-rata', 'Pemakaian Rp', 'Saldo Rp'], [[m, n(h['sq'], 4), n(h['use'], 4), f'{n(h["use_n"], 4)} × {r0(h["dio"])} ÷ {D} = {n(h["target"], 4)}',
        n(h['beli'], 4), f'× {r0(h["h"])} = {f(h["beli_rp"])}', f(h['avg'], 4), f(h['use_rp']), f'**{f(h["ev"])}**'] for m in M for h in [BH[t][m]]])
    w('Energi langsung: ' + '; '.join(f'{tp} {r0(v["jual_t"][tp])} × {r0(co["en_u"][tp])} × indeks = {f(co["en_t"][tp])}' for tp in TP) + f'. Jumlah **{f(co["energi"])}**.')
    w('### e. SDM (K-50 sampai K-58)')
    lg = SD[t]['LANGSUNG']
    w(f'Upah harian = {f(v["jo"][KP])} jam × {h_("L1.9.TARIF_JAM_HARIAN")} × {n(IUPAH[t])} = **{f(lg["harian"])}**.')
    tb(['Kelompok', 'Dasar upah', 'Gaji bulanan', 'Harian', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
       [[k, r0(s['dasar'])] + [f(s[z]) for z in ('gaji', 'harian', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k in K for s in [SD[t][k]]])
    if any(SD[t][k]['thr_bayar'] for k in K): w(f'THR dibayar: {f(sum(SD[t][k]["thr_bayar"] for k in K))}.')
    w('### f. Aset dan sewa (K-60 sampai K-64)')
    tb(['Aset', 'Harga akhir', 'Penyusutan', 'Akumulasi akhir', 'Belanja modal', 'AdP akhir', 'Laba pelepasan'], [[a_] + [f(FA[t][a_][z]) for z in ('h', 'peny', 'ak', 'capex', 'adp', 'laba')] for a_ in A])
    ls = LS[t]
    w(f'Sewa: {f(ls["liab_awal"])} + {f(ls["tambah"])} + bunga {f(ls["bunga"])} − bayar {f(ls["bayar"])} = {f(ls["liab"])}; aset hak guna {f(ls["rou"])}. **Penyusutan total** = {f(x["peny_at"])} + {f(ls["peny"])} = **{f(x["peny_tot"])}**.')
    w('### g. Pool dan beban pokok (K-29 sampai K-37)')
    tb(['Pool', 'Nilai dasar', 'Variabel', 'Tetap', 'Terserap'] + ['Ke ' + tp for tp in TP] + ['Mengikuti kegiatan'], [[g, f(co['pool'][g]), f(co['var'][g]), f(co['tet'][g]), f(co['serap'][g])] + [f(co['alok'][tp][g]) for tp in TP] + [f(co['gerak'].get(g, 0))] for g in G])
    w(f'**Beban kapasitas menganggur** = {f(sum(co["tet"].values()))} × (1 − {n(v["fs"], 10)}) = **{f(co["idle"])}**.')
    tb(['Tipe', 'Bahan', 'Upah langsung', 'Energi', 'Alokasi pool', 'Mengikuti kegiatan', 'Beban pokok'], [[tp] + [f(co[z][tp]) for z in ('bahan_t', 'upah', 'en_t', 'ovh_alok', 'gerak_t')] + [f'**{f(co["hpp_t"][tp])}**'] for tp in TP])
    w(f'Beban pokok belanja: ' + '; '.join(f'{q} {f(co["hpp_q"][q])}' for q in Q) + f'. **Beban pokok penjualan** = {f(sum(co["hpp_t"].values()))} + {f(sum(co["hpp_q"].values()))} + {f(co["idle"])} = **{f(co["hpp"])}**.')
    w('### h. Beban, lain-lain, laba (K-40 sampai K-45, K-100)')
    tb(['Kanal', 'Dasar tagihan', 'Piutang', 'Cadangan'], [[c, f'{f(p["neto_c"][c])} − {f(p["diakui"][c])} = {f(x["tagihan"][c])}', f'× {h_("L1.14.DSO", c=c)} ÷ {D} = {f(x["piut"][c])}', f(x['ckpn'][c])] for c in C])
    w(f'**Beban penjualan** = komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM {f(SD[t]["JUAL"]["tot"])} + penyusutan {f(peny_tuj(t, "JUAL"))} + kerugian piutang ({f(x["bck"])}) + khusus {f(x["khusus"])} = **{f(x["bj"])}**.')
    w(f'**Beban umum** = tunai {f(x["ga_tot"])} + SDM {f(SD[t]["UMUM"]["tot"])} + penyusutan {f(peny_tuj(t, "UMUM"))} + imbalan kerja {f(x["imbal"])} + amortisasi {f(PP[t]["amort"])} + biaya bersama {f(x["bersama"])} = **{f(x["bu"])}**.')
    w(f'**Lain-lain** = pelepasan {f(x["laba_lepas"])} + tiket hangus {f(x["hangus"])} + input {f(x["lain_in"])} − provisi {f(x["pr_b"])} = **{f(x["lain"])}**.')
    w(f'**Laba usaha** = {f(p["pend"])} − {f(co["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**. EBITDA **{f(x["ebitda"])}**.')
    w(f'**Beban keuangan** = {f(x["b_ki"])} + {f(x["b_rk"])} + sewa {f(ls["bunga"])} − pendapatan bunga {f(x["p_bunga"])} = **{f(x["keu"])}**. **Laba sebelum pajak** = **{f(x["lsp"])}**.')
    w('### i. Pajak (K-80 sampai K-87)')
    w(f'PPh tahun berjalan = ({f(x["lsp_ytd"])} + koreksi {f(x["kor_ytd"])}) × {pc(I_("L1.13.TARIF_PPH", t))} = {f(x["pph_ytd"])}; beban kini **{f(x["pph"])}**; tangguhan **{f(x["tangguh"])}**. '
      f'**Laba bersih** = **{f(x["lb"])}**; OCI {f(x["oci"])}. Utang PPh = {f(aw["pph"])} + {f(x["pph"])} − {f(x["pph25"])} − {f(x["pph29"])} = **{f(x["ut_pph"])}**. Semua pos PPN nol.')
    w(f'Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + biaya operasi tunai {f(co["tunai"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + khusus {f(x["khusus"])} = **{f(x["dasar_lain"])}**.')
    w('### j. Modal kerja, arus kas, neraca (K-90 sampai K-103)')
    w(f'**Aset modal kerja** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers"])} + aset kontrak {f(sum(p["kontrak"].values()))} + dibayar di muka {f(PP[t]["akhir"])} = **{f(x["mka"])}**.')
    w(f'**Liabilitas modal kerja** = utang usaha {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan kerja {f(x["imb"])} + PPh {f(x["ut_pph"])} '
      f'+ provisi {f(x["prov"])} + uang muka {f(sum(p["muka"].values()))} + pungutan {f(sum(p["s_pungut"].values()))} = **{f(x["mkl"])}**.')
    w(f'**Operasi** = {f(x["lb"])} + {f(x["peny_tot"])} + ({f(x["tangguh"])}) − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(aw["mka"])}) + ({f(x["mkl"])} − {f(aw["mkl"])}) − {f(x["ukur"])} = **{f(x["op"])}**.')
    w(f'**Investasi** = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**. **Pendanaan sebelum revolver** = −{f(x["angs"])} − {f(ls["pokok"])} − {f(x["dividen"])} = **{f(x["fin0"])}**; revolver **{f(x["rv"])}** (kas sebelum revolver {f(x["kas_pre"])}).')
    w(f'**Kas akhir** = {f(aw["kas"])} + {f(x["op"])} + ({f(x["inv"])}) + ({f(x["fin"])}) = **{f(x["kas"])}**. Metode langsung: + {f(x["masuk"])} − {f(x["keluar"])} + revolver ({f(x["rv"])}) = {f(x["kas_l"])}.')
    w(f'**Aset** = kas {f(x["kas"])} + modal kerja {f(x["mka"])} + aset tetap ({f(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {f(x["adp"])} + hak guna {f(ls["rou"])} + pajak tangguhan {f(x["dta"])} = **{f(x["aset"])}**.')
    w(f'**Liabilitas** = {f(x["mkl"])} + {f(x["ki"])} + {f(x["rk"])} + {f(ls["liab"])} = **{f(x["tliab"])}**. **Ekuitas** = {f(x["modal"])} + {f(x["sl"])} + ({f(x["aoci"])}) = **{f(x["ek"])}**. Selisih {f(x["aset"] - x["tliab"] - x["ek"])}.')
    w('### k. Pos memo (O.1)')
    w(f'Tiket neto = (tiket neto − komisi) ÷ pengunjung = {f(x["tiket_neto"])}. Biaya tetap per hari = {f(sum(co["tet"].values()))} ÷ {r0(v["hjual"][KP])} = {f(x["tetap_hari"])}. '
      f'Margin per pengunjung = ({f(p["pend"])} − {f(x["var_hpp"])}) ÷ {r0(v["jual_t"][KP])} = {f(x["margin"])}. Pengunjung impas per hari = {f(x["impas"])}.')
w('## 6. Pemeriksaan')
nm = list(dict.fromkeys(b_ for _, b_, _ in periksa()))
for b_ in nm: L.append(f'- {b_}: selisih terbesar {f(max(abs(c_) for _, z, c_ in periksa() if z == b_))}')
L.append('')
w('## 7. Ringkasan')
tb(['Pos'] + [NB[t] for t in T], [[nm_] + [f(fn(t)) for t in T] for nm_, fn in [('Pendapatan bersih', lambda t: P[t]['pend']), ('Beban pokok penjualan', lambda t: CO[t]['hpp'])] +
    [(a_, (lambda z: lambda t: R[t][z])(z)) for a_, z in [('Beban penjualan', 'bj'), ('Beban umum', 'bu'), ('Lain-lain', 'lain'), ('Laba usaha', 'ebit'), ('Beban keuangan', 'keu'), ('Laba bersih', 'lb'),
     ('Arus kas operasi', 'op'), ('Kas akhir', 'kas'), ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'tliab'), ('Ekuitas', 'ek')]]])
w('## 8. Akun `HPP` (O.2)')
w('Hanya pemakaian bahan dalam rupiah (K-24, K-27), debit dan kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.')
tb(['Bulan', 'Pemakaian bulan itu', 'Pemeriksaan silang', '`HPP` kumulatif'], [[NB[t], ' + '.join(f(BH[t][m]['use_rp']) for m in M),
    f'{f(TB0["PERS_BAHAN"])} + {f(sum(BH[z][m]["beli_rp"] for z in T if z <= t for m in M))} − {f(R[t]["pers"])}',
    f(sum(BH[z][m]['use_rp'] for z in T if z <= t for m in M))] for t in T])
w('Kontrol TB, tepat nol di ketiga bulan: jumlah akun neraca; dan jumlah akun laba rugi + laba bersih kumulatif − `IDLE`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n')
print('KUNCI.md', len(L), 'baris')
