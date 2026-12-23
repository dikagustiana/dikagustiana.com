# Membangkitkan KUNCI.md PRD-12 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd12/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
BAS = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'kg barang jadi', 'asuransi pabrik': 'jam mesin'}

w('# KUNCI PRD-12: pengolahan hasil tani, empat produk dari satu bahan segar (REKAAN)')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-12 dan `masukan/` yang sudah ditetapkan (tidak diubah), dengan `KONTRAK.md`, `DAFTAR-INPUT.csv`, '
  '`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta pola PRD-01. Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. '
  'Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd12/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik pengolahan hasil tani rekaan menerima satu bahan segar (dibayar per kg dengan potongan rafaksi 4%) dan mengolahnya menjadi empat produk: '
  '**produk pati**, **produk minyak kasar**, **produk jagung olahan**, dan **produk kacang olahan**. Empat tahap berurutan: persiapan bahan (pekerja harian per jam; '
  'menghasilkan kulit dan kotoran), ekstraksi atau pengepresan (pekerja bulanan; menghasilkan ampas dan onggok, dan bungkil untuk minyak kasar), pengeringan '
  '(pengering berbahan bakar; pekerja harian per jam; minyak kasar tidak melewatinya), serta sortasi dan kemas (borongan per kg; menghasilkan grade bawah). '
  'Tiga kanal: pabrik pengguna (DSO 45 hari), distributor (DSO 30, komisi 1,5%, listing), dan ekspor (DSO 60, komisi 2%, tanpa PPN). '
  'Volume jual turun di Februari dan naik di Maret, sehingga Januari di bawah kapasitas normal (beban menganggur) dan Maret tahap ekstraksi kekurangan jam dan membuka satu shift tambahan. '
  'Pengering baru dibeli Januari dan Februari, siap pakai Februari; gudang barang jadi disewa mulai Februari; kendaraan distribusi dijual Maret; THR dibayar Maret; dividen Maret.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], LIBUR[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Inflasi 0,5% per bulan; kenaikan upah 5% di Januari. Semua input skenario (L1.17) kosong; tanpa valas.')
w()
w('### Penjualan (K-10..K-16)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (kg)', 'Harga daftar', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(f(v, 0) for v in VOL[(p, c)]), f(HARGA[(p, c)], 0), pc(DISKON[(p, c)]), pc(KLAIM[(p, c)]), pc(RETUR[(p, c)])]
    for p in P for c in C if any(VOL[(p, c)])])
tb(['Kanal', 'Ongkos kirim per kg', 'Komisi', 'Listing per bulan', 'Porsi kena PPN', 'DSO', 'Cadangan kerugian'],
   [[c, f(KIRIM[c], 0), pc(KOMISI[c]), f(gg('L1.8.LISTING', ix(c=c), T[0]), 0), pc(PKENA[c]), f(DSO[c], 0), pc(CKPN_PCT[c])] for c in C])
w('### Rute, rendemen, produk ikutan (K-21, K-23a)')
tb(['Produk', 'Persiapan', 'Ekstraksi = kadar − sisa zat × porsi ampas', 'Pengeringan = 1 − susut air', 'Sortasi (grade utama)', 'Kulit', 'Ampas', 'Bungkil', 'Grade bawah'],
   [[p, n(REND[p][S_PERS]), f'{n(gg("L3.PRD12.KADAR_UTAMA", ix(p=p)))} − {n(gg("L3.PRD12.SISA_AMPAS", ix(p=p)))} × {n(KOEF[(p, "ampas dan onggok")])} = {n(REND[p][S_EKS])}',
     (n(REND[p][S_KER]) if LEWAT[(p, S_KER)] else 'tidak lewat (1)'), n(REND[p][S_KEM]),
     n(KOEF[(p, 'kulit dan kotoran')]), n(KOEF[(p, 'ampas dan onggok')]), n(KOEF[(p, 'bungkil')]), n(KOEF[(p, 'grade bawah')])] for p in P])
tb(['Produk ikutan', 'Tahap', 'Harga jual Jan / Feb / Mar', 'Biaya olah dan jual', 'Hari stok', 'Stok awal (kg)', 'Saldo awal'],
   [[b, TAHAP_IK[b], ' / '.join(f(v, 0) for v in H_IK[b]), pc(OLAH[b]), f(DIO_IK[b], 0), f(sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), 0), f(O['ikv'][b], 0)] for b in B])
w('### Kapasitas dan jam (K-20, K-22, K-22a)')
tb(['Tahap', 'Lini', 'Shift dasar', 'Jam per shift', 'Henti', 'Shift cadangan', 'Biaya per shift (dasar)', 'Basis upah', 'Tarif borongan'],
   [[s, f(LINI[s], 0), f(SHIFT[s], 0), f(JAMSHIFT[s], 0), pc(HENTI[s]), f(SHIFT_CAD[s], 0), f(BIAYA_SHIFT_DASAR[s], 0), BASIS[s], f(TARIF_BORONG[s], 0)] for s in S])
tb(['Produk'] + [f'Jam mesin/kg masuk {s}' for s in S] + [f'Jam orang/kg masuk {s}' for s in S],
   [[p] + [n(JM[(p, s)]) for s in S] + [n(JO[(p, s)]) for s in S] for p in P])
w(f'Kapasitas normal {pc(KAPN)}. Tarif jam harian Rp{f(TARIF_JAM,0)} (× indeks upah).')
w()
w('### Barang jadi, bahan, energi (K-23..K-28)')
tb(['Produk', 'Hari stok jadi', 'Susut opname', 'Hari WIP', 'Luas', 'Stok jadi awal (kg)', 'Saldo jadi awal', 'WIP awal', 'Bahan segar/kg masuk', 'Kemasan/kg = (1 + rusak) ÷ isi'],
   [[p, f(DIOJ[p], 0), pc(HAPUS_PCT[p]), f(HARI_WIP[p], 0), f(LUAS[p], 0), f(FGU0[p], 0), f(O['fg'][p], 0), f(O['wip'][p], 0), n(RESEP[p]),
     f'(1 + {n(SAK_RUSAK[p])}) ÷ {n(ISI_SAK[p])} = {n(KEM_KG[p], 8)}'] for p in P])
tb(['Bahan', 'Harga Jan / Feb / Mar', 'Harga efektif', 'Hari stok', 'Selisih pakai', 'Stok awal', 'Saldo awal'],
   [[m, ' / '.join(f(gg('L3.PRD12.HARGA_BAHAN_L3' if m == MB else 'L3.PRD12.HARGA_KEMASAN', '', t), 0) for t in T),
     ' / '.join(f(harga_bahan(m, t), 4) for t in T), f(DIOB[m], 0), pc(SELISIH[m]), f(sa('L2.E3.STOK_UNIT', ix(m=m)), 0), f(O['bahan'][m], 0)] for m in M])
w(f'Harga efektif bahan segar = harga per kg bayar ÷ (1 − {n(RAFAKSI)}). Harga energi dasar: ' + '; '.join(f'{j} Rp{f(HENERGI[j],0)}' for j in J) + ' (× indeks inflasi).')
w()
tb(['Produk', 'Tahap', 'Energi', 'Pemakaian per kg masuk'], [[p, s, j, n(q)] for (p, s, j), q in EN_UNIT.items()])
w('### Overhead pabrik (K-29..K-32)')
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[gp, f(POOL_DASAR[gp], 0) if gp in POOL_DASAR else 'dihitung', f(POOL_TARIF[gp], 0) if gp in POOL_TARIF else '-', pc(POOL_VAR[gp]), BAS[gp]] for gp in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, f(HC[k], 0), f(GP[k], 0), f(TJ[k], 0), pc(LEMBUR[k]), f(O['thr'][k], 0), f(O['gaji'][k], 0), f(O['bpjs'][k], 0)] for k in K])
w(f'Faktor THR dan bonus 1; THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: ' + '; '.join(f'{nm} {pc(tr)}' + (f' (batas {f(bt,0)})' if bt else '') for nm, (tr, bt) in PROG.items())
  + f'. Hari gaji belum dibayar {n(HBG)}, BPJS {n(HBB)}, akrual {n(HAKR)}. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt Februari.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar (keuangan dan umum): ' + '; '.join(f'{k_.split(".")[-1]} {f(gg(k_, ix(d=DEPT)),0)}' for k_ in GA_IDS if gg(k_, ix(d=DEPT))) + ' (× indeks inflasi). Promosi dasar Rp12 jt × indeks inflasi.')
for a in A:
    d0 = AS[a]
    w(f'- Aset **{a}**: tujuan {d0["tuj"]}, umur {d0["umur"]} bulan, nilai sisa {f(d0["sisa"],0)}, harga awal {f(d0["h0"],0)}, akumulasi awal {f(d0["ak0"],0)}'
      + (f', perolehan {d0["tgl"]}' if d0['tgl'] else '') + (f', siap pakai {d0["siap"]}' if d0['siap'] else '') + (f', dilepas {d0["lepas"]}' if d0['lepas'] else '') + '.')
w(f'- Capex pengering: Rp300 jt Januari, Rp200 jt Februari. Hasil jual kendaraan Rp260 jt Maret.')
w(f'- Sewa {SEWA}: tujuan {SEWA_TUJ}, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp{f(B0,0)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun.')
w(f'- Biaya dibayar di muka: saldo awal {f(PRE0,0)} (sisa masa = masa manfaat {SISA_MASA_AWAL} bulan karena kosong), pembayaran Rp24 jt Januari, masa manfaat {MASA_MANFAAT} bulan.')
w(f'- {KI} (berjangka): saldo awal {f(O["pinjaman"][KI],0)}, bunga {pc(BUNGA[KI])}, angsuran Rp30 jt per bulan. {RK} (revolver): saldo awal {f(O["pinjaman"][RK],0)}, '
  f'bunga {pc(BUNGA[RK])}, plafon {f(PLAFON,0)}. Kas minimum {f(KAS_MIN,0)}.')
w(f'- PPN {pc(TPPN)}; porsi PPN masukan {pc(PMASUK)}. PPh {pc(TPPH)}; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp25 jt per bulan. Pendapatan bunga Rp500 rb per bulan; lain-lain Rp2 jt Februari; dividen Rp150 jt Maret.')
w()
w('### Saldo pembuka 31 Des 2026')
tb(['Pos', 'Nilai'], [
    ['Kas', f(O['kas'], 0)], ['Piutang usaha', f(sum(O['piutang'].values()), 0)], ['Cadangan kerugian piutang', '(' + f(sum(O['ckpn'].values()), 0) + ')'],
    ['Persediaan (bahan, WIP, jadi, ikutan)', f(OPEN['pers'], 0)], ['Biaya dibayar di muka', f(O['prepaid'], 0)], ['Aset tetap neto', f(OPEN['fa'], 0)],
    ['**Jumlah aset**', '**' + f(OPEN['aset'], 0) + '**'], ['Liabilitas modal kerja', f(OPEN['mkl'], 0)],
    ['Pinjaman bank', f(sum(O['pinjaman'].values()), 0)], ['**Jumlah liabilitas**', '**' + f(OPEN['liab'], 0) + '**'],
    ['Modal disetor', f(O['modal'], 0)], ['Saldo laba', f(O['saldo_laba'], 0)]])
w(f'Aset modal kerja pembuka {f(OPEN["mka"],0)}; liabilitas modal kerja pembuka {f(OPEN["mkl"],0)} (termasuk saldo PPN kurang bayar {f(O["ppn"],0)}). Jumlah `tb_awal.csv` = {f(sum(TB0.values()),0)}.')
w()

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = i + 3; Lg = SD[t]['LANGSUNG']
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, {cap["hk"]} hari kerja)')
    w()
    w(f'### {sec}.1 Rencana barang jadi (K-23) dan alur massa (K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual {f(r_["jual"],0)}; target stok = jual {"bulan itu sendiri (K-03)" if i == len(T) - 1 else "bulan berikut"} {f(r_["nxt"],0)} × {n(DIOJ[p])} ÷ {D} = {f(r_["target"],4)}; '
          f'dihapus = {f(r_["awal"],4)} × {n(HAPUS_PCT[p])} = {f(r_["hapus"],4)}; produksi = {f(r_["jual"],0)} + {f(r_["target"],4)} + {f(r_["hapus"],4)} − {f(r_["awal"],4)} = **{f(r_["prod"],4)}**; '
          f'stok akhir {f(r_["akhir"],4)}; input produksi = **{f(r_["input"],4)}**.')
    w()
    rows = []
    for p in P:
        r_ = PR[t][p]
        for s in S:
            ik = sum(r_['ik'][b] for b in B if TAHAP_IK[b] == s)
            rows.append([p, s, (f'{f(r_["chain"][s]*REND[p][s],4)} ÷ {n(REND[p][s])} = **{f(r_["uin"][s],4)}**' if LEWAT[(p, s)] else '0 (tidak lewat)'),
                         f(r_['uout'][s], 4), f(ik, 4), f(r_['susut'][s], 4)])
    tb(['Produk', 'Tahap', 'Kg masuk = keluar rantai ÷ rendemen', 'Keluar bagus', 'Produk ikutan', 'Susut'], rows)
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    rows = []
    for s in S:
        rows.append([s, f'{cap["hk"]} × {n(JAMSHIFT[s])} × {n(LINI[s])} × {n(1-HENTI[s])} = {f(cap["jps"][s],2)}', f'{n(SHIFT[s])} × {f(cap["jps"][s],2)} = {f(cap["avail"][s],2)}',
                     ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(JM[(p,s)])}' for p in P if LEWAT[(p, s)]) + f' = **{f(cap["jm_s"][s],4)}**', n(cap['util'][s]),
                     f(cap['kurang'][s], 4), (f'min({n(SHIFT_CAD[s])}; ⌈{n(cap["kurang"][s]/cap["jps"][s])}⌉) = **{cap["shift"][s]}**' if SHIFT_CAD[s] else '0'),
                     (f'{cap["shift"][s]} × {f(BIAYA_SHIFT_DASAR[s],0)} × {n(U)} = {f(cap["biaya_shift"][s])}' if SHIFT_CAD[s] else '0')])
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin dibutuhkan', 'Utilisasi', 'Kekurangan', 'Shift dibuka', 'Biaya shift'], rows)
    w(f'Utilisasi penentu = **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**.')
    w()
    tb(['Produk', 'Jam mesin', 'Jam orang'], [[p, f(cap['jm_p'][p], 4), f(cap['jo_p'][p], 4)] for p in P] + [['Jumlah', f(cap['jm_tot'], 4), f(cap['jo_tot'], 4)]])
    w('Jam orang per tahap: ' + '; '.join(f'{s} {f(cap["jo_s"][s],4)}' for s in S) + '.')
    w()
    w(f'### {sec}.3 Produk ikutan (K-23a, K-23b, K-15)')
    for b in B:
        k = IK[t][b]; sb = TAHAP_IK[b]
        w(f'- **{b}** ({sb}): terbentuk = ' + ' + '.join(f'{f(PR[t][p]["uin"][sb],2)} × {n(KOEF[(p,b)])}' for p in P if KOEF[(p, b)]) + f' = **{f(k["bentuk"],4)}** kg; '
          f'NRV = {f(k["harga"],0)} × (1 − {n(OLAH[b])}) = {f(k["nrv"],2)}; nilai masuk {f(k["masuk"])}. Target stok = {f(k["bentuk_n"],4)} × {n(DIO_IK[b])} ÷ {D} = {f(k["target"],4)}; '
          f'terjual = {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)} = **{f(k["ju"],4)}**; rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],6)}; '
          f'beban pokok **{f(k["hpp"])}**; saldo akhir {f(k["eu"],4)} kg, **{f(k["ev"])}**; penjualan = {f(k["ju"],4)} × {f(k["harga"],0)} = **{f(k["pdpt"])}**; olah dan jual = × {n(OLAH[b])} = {f(k["olah"])}.')
    for p in P:
        w(f'- Kredit ikutan **{p}** = ' + ' + '.join(f'{f(PR[t][p]["ik"][b],4)} × {f(IK[t][b]["nrv"],2)}' for b in B if PR[t][p]['ik'][b]) + f' = **{f(KREDIT[t][p])}**.')
    w()
    w(f'### {sec}.4 Bahan (K-24..K-27)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: bahan segar = {f(r_["input"],4)} × {n(RESEP[p])} × {n(1+SELISIH[MB])} = {f(USE[t][(p,MB)],4)}; kemasan = {f(r_["prod"],4)} × {n(KEM_KG[p],8)} × {n(1+SELISIH[MK])} = {f(USE[t][(p,MK)],4)}.')
    w()
    tb(['Bahan', 'Pemakaian', 'Target stok', 'Stok awal', 'Pembelian', 'Harga', 'Pembelian Rp', 'Rata-rata', 'Pemakaian Rp', 'Saldo akhir'],
       [[m, f(h['use'], 4), f'{f(h["use_n"],4)} × {n(DIOB[m])} ÷ {D} = {f(h["target"],4)}', f(h['sq'], 4), f(h['beli'], 4), f(h['h'], 4), f'**{f(h["beli_rp"])}**',
         f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({f(h["sq"],4)} + {f(h["beli"],4)}) = {f(h["avg"],6)}', f(h['use_rp']), f'**{f(h["ev"])}**'] for m in M for h in [BH[t][m]]])
    w(f'### {sec}.5 Energi proses (K-28), indeks inflasi {n(I,9)}')
    for p in P:
        e = CO[t][p]['en']
        w(f'- **{p}**: ' + ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(EN_UNIT[(p,s,j)])} × {f(HENERGI[j],0)} × I [{j}, {s}] = {f(v)}' for (s, j), v in e['rinci'].items()) + f' = **{f(e["tot"])}**.')
    w()
    w(f'### {sec}.6 SDM (K-51..K-58), indeks upah {n(U)}')
    w(f'Upah harian = jam orang tahap JAM ({" + ".join(f(cap["jo_s"][s],4) for s in S if BASIS[s]=="JAM")}) × {f(TARIF_JAM,0)} × {n(U)} = {f(Lg["harian"])}; '
      f'borongan = kg keluar sortasi {f(sum(PR[t][p]["uout"][S_KEM] for p in P),4)} × {f(TARIF_BORONG[S_KEM],0)} × {n(U)} = {f(Lg["borong"])}; shift tambahan {f(Lg["shiftb"])}; '
      f'**upah harian dan borongan = {f(Lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji bulanan', 'Upah harian/borongan/shift', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'THR dibayar', 'Utang bonus'],
       [[k, f(d['dasar'], 0), f'{n(HC[k])} × {f(d["dasar"],0)} × {n(1+LEMBUR[k])} = {f(d["gaji"])}', f(d['upah_hb']), f(d['thr']), f(d['bon']), f(d['bpjs']),
         f'**{f(d["tot"])}**', f(d['ug']), f(d['ub']), f(d['thr_ak']), f(d['thr_bayar']), f(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {sec}.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a, f(d['h_awal'], 0), f(d['capex'], 0), f(d['pindah'], 0), f(d['peny']), f(d['h'], 0), f(d['ak']), f(d['adp'], 0), f(d['laba'])] for a in A for d in [FA[t][a]]])
    ls = LS[t]; pp = PP[t]
    w(f'Sewa: liabilitas awal {f(ls["liab_awal"])}; tambah {f(ls["tambah"])}' + (f' (anuitas di muka {SEWA_MASA} × {f(B0,0)}, {n(rr*100)}% per bulan)' if ls['tambah'] else '')
      + f'; bunga {f(ls["bunga"])}; bayar {f(ls["bayar"],0)}; liabilitas akhir **{f(ls["liab"])}**; penyusutan hak guna {f(ls["peny"])}; hak guna akhir **{f(ls["rou"])}**; pokok {f(ls["pokok"])}.')
    w(f'Biaya dibayar di muka: {f(pp["awal"])} + {f(pp["bayar"],0)} − amortisasi ({f(pp["amort_awal"])} saldo pembuka + {f(pp["amort"]-pp["amort_awal"])} pembayaran) = **{f(pp["akhir"])}**.')
    w()
    w(f'### {sec}.8 Pool overhead (K-29..K-32)')
    rows = [[gp, f(c_['pool'][gp]), pc(POOL_VAR[gp]), f(c_['var'][gp]), f(c_['tet'][gp]), f(c_['serap'][gp]), f(c_['tet'][gp] - c_['serap'][gp])] + [f(CO[t][p]['alok'][gp]) for p in P] for gp in G]
    rows.append(['**Jumlah**', f(sum(c_['pool'].values())), '', f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
                + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P])
    tb(['Pool (bagian dasar)', 'Nilai', 'Porsi variabel', 'Variabel', 'Tetap', 'Terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f'Penyusutan pabrik = aset PABRIK {f(sum(FA[t][a]["peny"] for a in A if AS[a]["tuj"]=="PABRIK"))} + hak guna {f(LS[t]["peny"])}.')
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f'{gp} = {f(POOL_TARIF[gp],0)} × {f(cap["jm_tot"],4)} × {n(I,9)} = {f(c_["gerak"][gp])}' for gp in POOL_TARIF)
      + f'; jumlah {f(c_["gerak_tot"])}, dibagi menurut jam mesin: ' + '; '.join(f'{p} {f(CO[t][p]["ovh_gerak"])}' for p in P) + '.')
    w(f'Overhead pabrik tunai pool 4–10 (dasar + kegiatan) = **{f(x["pool_tunai"])}**.')
    w()
    w(f'### {sec}.9 Biaya produksi, WIP, barang jadi (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r_ = PR[t][p]
        w(f'- **{p}**: bahan {f(c["bahan"])} (segar {f(c["bahan_m"][MB])}, kemasan {f(c["bahan_m"][MK])}); upah langsung = {f(Lg["tot"])} × {f(cap["jo_p"][p],4)} ÷ {f(cap["jo_tot"],4)} = {f(c["upah"])}; '
          f'energi {f(c["en"]["tot"])}; overhead {f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}; kredit ikutan ({f(c["kredit"])}); **biaya produksi {f(c["biaya"])}**. '
          f'WIP akhir = × {n(HARI_WIP[p])} ÷ {D} = **{f(c["wip1"])}**; selesai = {f(c["biaya"])} + {f(c["wip0"])} − {f(c["wip1"])} = {f(c["sel"])}; '
          f'biaya per kg = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(r_["awal"],4)} + {f(r_["prod"],4)}) = {f(c["cpp"],6)}; beban pokok = {f(r_["jual"],0)} × = **{f(c["hpp"])}**; '
          f'susut opname = {f(r_["hapus"],4)} × = **{f(c["afk"])}**; barang jadi akhir **{f(c["fg1"])}**.')
    w(f'- Beban pokok penjualan = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + susut opname {f(x["afk"])} + produk ikutan {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.10 Pendapatan (K-10..K-16)')
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'],
       [[p, c, f'{f(v["v"],0)} × {f(v["h"],0)} = {f(v["kot"],0)}', f(v['pot']), f(v['kl']), f(v['ret']), f'**{f(v["neto"])}**'] for (p, c), v in x['rev'].items() if v['v']])
    w('Neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + f'. Produk ikutan {f(x["pd_ik"])}. **Pendapatan bersih = {f(x["pend"])}**.')
    w()
    w(f'### {sec}.11 Beban penjualan dan umum (K-40..K-45, K-90)')
    w(f'- Pengiriman = ' + ' + '.join(f'{f(x["vol_c"][c],0)} × {f(KIRIM[c],0)}' for c in C) + f' = {f(x["kirim"])}. Komisi = ' + ' + '.join(f'{f(x["neto_c"][c])} × {n(KOMISI[c])}' for c in C if KOMISI[c]) + f' = {f(x["komisi"])}. '
      f'Promosi {f(x["promosi"])}. Listing {f(x["listing"],0)}.')
    w('- Piutang: ' + '; '.join(f'{c} = {f(x["neto_c"][c])} × (1 + {n(PKENA[c])} × {n(TPPN)}) × {n(DSO[c])} ÷ {D} = {f(x["piut"][c])}, cadangan {f(x["ckpn"][c])}' for c in C)
      + f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}.')
    w(f'- SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; olah dan jual ikutan {f(x["olah_ik"])}. **Beban penjualan = {f(x["bj"])}**.')
    w(f'- Beban umum = tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"],0)} + amortisasi {f(PP[t]["amort"])} = **{f(x["bu"])}**.')
    w()
    w(f'### {sec}.12 Lain-lain, keuangan, pajak (K-63, K-70, K-83..K-87)')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"],0)} = **{f(x["lain"])}**. Laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**.')
    w(f'- Bunga {KI} = {f(x["ki0"],0)} × {n(BUNGA[KI])} ÷ 12 = {f(x["bunga_ki"])}; bunga {RK} = {f(x["rk0"])} × {n(BUNGA[RK])} ÷ 12 = {f(x["bunga_rk"])}; bunga sewa {f(LS[t]["bunga"])}; pendapatan bunga {f(x["pdpt_bunga"],0)}; **beban keuangan bersih {f(x["keu"])}**.')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])}; PPh tahun berjalan = × {n(TPPH)} = **{f(x["pph_ytd"])}**; beban pajak kini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**.')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"],0)} = **{f(x["pph_akhir"])}** (bertanda, di liabilitas modal kerja).')
    w()
    w(f'### {sec}.13 PPN (K-80..K-82)')
    w(f'- Keluaran = (' + ' + '.join(f'{f(x["neto_c"][c])} × {n(PKENA[c])}' for c in C) + f' + ikutan {f(x["pd_ik"])}) × {n(TPPN)} = **{f(x["ppn_k"])}**.')
    w(f'- Dasar non-bahan = umum {f(x["ga_tot"])} + overhead tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"],0)} + olah ikutan {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**.')
    w(f'- Masukan = (bahan {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"],0)}) × {n(TPPN)} × {n(PMASUK)} = **{f(x["ppn_m"])}**. Setoran = {f(x["setor"])}. '
      f'Saldo = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {sec}.14 Modal kerja (K-90..K-96)')
    fk = 1 + TPPN * PMASUK
    w(f'- Utang bahan = {f(x["beli_b"])} × {n(fk)} × {n(DPO_B)} ÷ {D} = {f(x["ub"])}; utang lain = {f(x["dasar_lain"])} × {n(fk)} × {n(DPO_L)} ÷ {D} = {f(x["ul"])}; '
      f'akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {n(HAKR)} ÷ {D} = {f(x["akr"])}; imbalan = {f(x["imb0"],0)} + {f(x["imbal"],0)} − {f(x["pesangon"],0)} = {f(x["imb"],0)}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])}.')
    w(f'- **Aset modal kerja = {f(x["mka"])}** (piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan + dibayar di muka {f(x["prepaid"])}).')
    w(f'- **Liabilitas modal kerja = {f(x["mkl"])}** (utang bahan, utang lain, akrual, THR {f(x["thr"])}, gaji {f(x["ug"])}, BPJS {f(x["ubp"])}, bonus {f(x["bon"])}, imbalan, PPh {f(x["pph_akhir"])}, PPN {f(x["ppn_akhir"])}).')
    w()
    w(f'### {sec}.15 Arus kas (K-103, K-71)')
    w(f'- Operasi = {f(x["lb"])} + {f(x["peny_tot"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = {f(x["hasil"],0)} − {f(x["capex"],0)} = **{f(x["inv"])}**. Pendanaan sebelum revolver = − angsuran {f(x["angs"],0)} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"],0)} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(KAS_MIN,0)}; '
      + (f'tarik {f(x["rv"])}' if x['rv'] > 0 else f'lunasi {f(-x["rv"])} (saldo revolver bulan lalu {f(x["rk0"])})')
      + f'. Pendanaan **{f(x["fin"])}**; arus kas bersih **{f(x["op"]+x["inv"]+x["fin"])}**; kas akhir **{f(x["kas"])}**.')
    w(f'- Pemeriksaan metode langsung: {f(x["kas0"])} + masuk {f(x["masuk"])} − keluar {f(x["keluar"])} = {f(x["kas_langsung"])} (selisih {f(x["kas"]-x["kas_langsung"])}).')
    w()
    w(f'### {sec}.16 Neraca (K-102)')
    w(f'- Aset = kas {f(x["kas"])} + MK {f(x["mka"])} + aset tetap neto ({f(x["fa_h"],0)} − {f(x["fa_ak"])}) + AdP {f(x["adp"],0)} + hak guna {f(x["rou"])} = **{f(x["aset"])}**.')
    w(f'- Liabilitas = MK {f(x["mkl"])} + {KI} {f(x["ki"],0)} + {RK} {f(x["rk"])} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal {f(x["modal"],0)} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["div"],0)} = {f(x["sl"])}) = **{f(x["ek"])}**. Selisih = {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

sec = len(T) + 3
w(f'## {sec}. Ringkasan pos laporan (dibulatkan, sama dengan `kunci.csv`)')
ku = rd(OUT + '/kunci.csv')
rows = {}
for r_ in ku:
    if not r_['pos'].startswith('AKUN:'): rows.setdefault(r_['pos'], {})[r_['periode']] = int(r_['nilai'])
tb(['Pos'] + T, [[k_] + [f(v[t], 0) for t in T] for k_, v in rows.items()])
w(f'## {sec+1}. Pemeriksaan identitas')
bad = [(t, nm, v) for t, nm, v in periksa() if v != 0]
w(f'{len(periksa())} butir diperiksa (neraca pembuka dan bulanan, kas tidak langsung lawan langsung, kas awal + arus = kas akhir, neraca massa per produk dan tahap, susut tidak negatif, '
  f'kredit ikutan lawan nilai masuk persediaan ikutan, saldo Rp = kg × rata-rata untuk bahan, barang jadi, dan ikutan, alokasi pool habis, upah langsung habis, saldo laba). '
  f'Butir tidak nol: {len(bad)}.')
w()
w(f'## {sec+2}. Akun TB BIAYA_DISERAP (revisi 11; bagian O, "Isi akun TB laba rugi", K-34)')
w()
w('Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). '
  'Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.')
w()
r0 = lambda x_: f(F(rnd(x_)), 0)
kum_ = lambda fn: [sum(fn(t_) for t_ in T[:i_ + 1]) for i_ in range(len(T))]
bar = lambda nm, v_: [nm] + [r0(x_) for x_ in v_]
tb(['Rp'] + T, [
    bar('Upah langsung ke produk', [DISERAP[t]['upah'] for t in T]), bar('Energi proses', [DISERAP[t]['energi'] for t in T]),
    bar('Overhead: alokasi sepuluh pool', [DISERAP[t]['ovh_alok'] for t in T]), bar('Overhead: bagian mengikuti kegiatan', [DISERAP[t]['ovh_gerak'] for t in T]),
    bar('Biaya konversi bulan itu', [DISERAP[t]['tot'] for t in T]),
    bar('**AKUN:BIAYA_DISERAP (kumulatif)**', [-x_ for x_ in kum_(lambda t: DISERAP[t]['tot'])]),
    bar('Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur', [SD[t]['LANGSUNG']['tot'] + R[t]['energi'] + sum(CO[t]['_']['pool'].values()) + CO[t]['_']['gerak_tot'] - CO[t]['_']['idle'] for t in T]),
    bar('HPP + AFKIR + HPP_IKUTAN kumulatif', kum_(lambda t: R[t]['hpp_p'] + R[t]['afk'] + R[t]['hpp_ik'])),
    bar('Pemakaian bahan kumulatif', kum_(lambda t: sum(CO[t][p]['bahan'] for p in P))),
    bar('Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka', [R[t]['pers_w'] + R[t]['pers_j'] + R[t]['pers_i'] - sum(TB0.get(a_, F(0)) for a_ in ('PERS_WIP', 'PERS_JADI', 'PERS_IKUTAN')) for t in T]),
    bar('Akun laba rugi selain IDLE = − laba bersih kumulatif', [-x_ for x_ in kum_(lambda t: R[t]['lb'])])])
w('Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; '
  'HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
