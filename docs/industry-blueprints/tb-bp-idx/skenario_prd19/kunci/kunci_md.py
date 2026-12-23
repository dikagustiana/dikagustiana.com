# Membangkitkan KUNCI.md PRD-19 dari hitung.py: cerita, masukan dalam bahasa biasa, dan langkah hitung per pos per bulan.
exec(open('/home/claude/skenario_prd19/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s and s != '-0' else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-19: pabrik kertas kemasan dari kertas bekas dengan unit converting karton gelombang (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-19, `KONTRAK.md`, daftar pos, dan `masukan/` yang sudah ditetapkan (tidak diubah). '
  'Tidak ada rumus registry, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. '
  'Skrip: `/home/claude/skenario_prd19/kunci/hitung.py` (pecahan penuh), `tulis.py`, `kunci_md.py`. '
  'Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hanya `kunci.csv` dibulatkan ke rupiah. Tafsiran: `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik rekaan membeli kertas bekas (OCC) basah dan kotor, menguraikannya di **pulping dan pembersihan stock** (rendemen = (1 − kadar air) × (1 − sampah)), '
  'membentuk lembaran di **mesin kertas** (kapasitas dari kecepatan × lebar × gramatur), lalu menggulung dan memotong di **rewinding dan potong**. '
  'Hasilnya **kertas kemasan** (dijual per ton ke pabrik karton dan konverter serta ke pabrik pengguna kemasan). '
  'Unit **converting karton gelombang** membeli kertas roll (tidak memakai produksi sendiri) dan menghasilkan **karton gelombang** yang hanya dijual ke pabrik pengguna kemasan. '
  'Trim rewinding dan corrugator menjadi **afal kertas dan trim** yang dijual. Uap boiler dihitung sebagai bahan bakar (bahan), bukan energi. '
  'Broke 3% kertas kemasan kembali ke pulper dan menghemat OCC. Volume naik di Maret sehingga converting membuka satu shift tambahan; '
  'Januari berjalan di bawah kapasitas normal (beban kapasitas menganggur). Corrugator baru dibeli Januari–Februari, gudang roll disewa mulai Februari, truk dijual Maret, THR dibayar Maret, dividen Maret.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], n(LIBUR[t]), n(HK[t]), n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Inflasi 0,5% per bulan; kenaikan upah 5% diisi Januari (berlaku penuh Januari, K-07†). Semua input skenario kosong.')
w()
w('### Penjualan dan harga daftar (K-10..K-16)')
tb(['Produk', 'Kanal', 'Volume Jan/Feb/Mar (ton)', 'Harga dasar', 'Harga daftar = dasar × (1 − (1 − porsi A) × potongan B)', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(f(x_, 0) for x_ in VOL[(p, c)]), f(v('L3.PRD19.HARGA_DASAR', p=p, c=c), 0),
     f'{f(v("L3.PRD19.HARGA_DASAR", p=p, c=c), 0)} × (1 − {n(1 - v("L3.PRD19.PORSI_GRADE_A", p=p))} × {n(v("L3.PRD19.DISKON_GRADE_B", p=p))}) = **{f(HDAFTAR[(p, c)], 2)}**',
     pc(v('L2.E3.DISKON_PCT', p=p, c=c)), pc(v('L2.E3.KLAIM_PCT', p=p, c=c)), pc(v('L2.E3.RETUR_PCT', p=p, c=c))] for p in P for c in C])
w('Kanal: ' + '; '.join(f'{c}: ongkos kirim {f(KIRIM[c],0)}/ton, komisi {pc(KOMISI[c])}, DSO {n(DSO[c])} hari, cadangan {pc(CKPN_PCT[c])}, kena PPN {pc(PKENA[c])}' for c in C) + '.')
w(f'Afal: harga {" / ".join(f(v("L3.PRD19.HARGA_IKUTAN_L3", t, b=BIK), 0) for t in T)} per ton; biaya olah dan jual {pc(OLAH)}; hari stok {n(DIO_IK)}; '
  f'trim rewinding {pc(TRIM[(P[0], S_REW)])} (kertas kemasan), trim corrugator {pc(TRIM[(P[1], S_CONV)])} (karton).')
w()
w('### Tahap, rute, rendemen, jam (K-17, K-20..K-22a)')
tb(['Tahap', 'Lini × shift × jam', 'Henti', 'Basis upah', 'Shift cadangan / biaya dasar', 'Dilalui'],
   [[s, f'{n(LINI[s])} × {n(SHIFT[s])} × {n(JAMSHIFT[s])}', pc(HENTI[s]), BASIS[s],
     f'{n(SHIFT_CAD[s])} / {f(BIAYA_SHIFT_DASAR[s], 0)}' if SHIFT_CAD[s] else 'kosong',
     ', '.join(p for p in P if LEWAT[(p, s)])] for s in S])
tb(['Produk', 'Tahap', 'Rendemen', 'Jam mesin per ton masuk', 'Jam orang per ton masuk', 'kWh per ton masuk'],
   [[p, s, n(REND[(p, s)]), n(JM[(p, s)], 9), n(JO[(p, s)]), n(EN_UNIT[(p, s)])] for p in P for s in S if LEWAT[(p, s)]])
w(f'Rendemen stock kertas kemasan = (1 − {n(v("L3.PRD19.KADAR_AIR", p=P[0]))}) × (1 − {n(v("L3.PRD19.SAMPAH_PCT", p=P[0]))}) = {n(REND_STOCK[P[0]])}; '
  f'karton = {n(REND_STOCK[P[1]])}. Kapasitas mesin kertas = {n(v("L3.PRD19.KECEPATAN", p=P[0]))} × {n(v("L3.PRD19.LEBAR", p=P[0]))} × {n(v("L3.PRD19.GSM", p=P[0]))} × '
  f'{n(v("L3.PRD19.FAKTOR_KAP", p=P[0]))} = {n(kap_mesin(P[0]))} ton/jam, jam per ton = {n(JMK[P[0]], 9)}. '
  f'Kapasitas normal {pc(KAPN)}; tarif jam harian {f(TARIF_JAM, 0)} (× indeks upah). Tarif listrik {f(HLISTRIK, 0)}/kWh (× indeks inflasi).')
w()
w('### Bahan (K-24..K-27)')
w(f'Resep: OCC {n(RESEP_MASUK[(P[0], M_OCC)])} ton per ton input produksi kertas kemasan × (1 − broke {pc(BROKE[P[0]])}); kertas roll karton = '
  f'{n(v("L3.PRD19.M2_PCS", p=P[1]))} × {n(v("L3.PRD19.GSM_LAPIS", p=P[1]))} × {n(v("L3.PRD19.TAKE_UP", p=P[1]))} ÷ 1.000 × {n(v("L3.PRD19.PCS_PER_UNIT", p=P[1]))} ÷ {n(v("L3.PRD19.KG_PER_UNIT"))} = {n(RESEP_KERTAS[P[1]])}; '
  f'per ton jadi kertas kemasan: pulp {n(RESEP_KELUAR[(P[0], M_PULP)])}, kimia {n(RESEP_KELUAR[(P[0], M_KIMIA)])}, bahan bakar {n(v("L3.PRD19.UAP_TON", p=P[0]))} ÷ ({n(v("L3.PRD19.RASIO_UAP"))} × (1 − {n(v("L3.PRD19.SUSUT_UAP"))})) = {n(BBM_TON[P[0]], 9)}, '
  f'lem {n(RESEP_KELUAR[(P[0], M_LEM)])}; karton: lem {n(RESEP_KELUAR[(P[1], M_LEM)])}.')
w()
tb(['Bahan', 'Harga Jan/Feb/Mar (sesudah potongan lot)', 'Hari stok Jan/Feb/Mar', 'Stok awal (ton)', 'Saldo awal'],
   [[m, ' / '.join(f(BH[t][m]['h'], 2) for t in T), ' / '.join(n(BH[t][m]['dio']) for t in T), n(sa('L2.E3.STOK_UNIT', m=m)),
     f(sa('L2.E3.SALDO_BAHAN', m=m), 0)] for m in M])
w(f'Harga OCC = harga landed ÷ (1 − {n(LOT[M_OCC])}).')
w()
w('### Overhead, SDM, lapis umum')
tb(['Pool', 'Dasar', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[g, f(POOL_DASAR[g], 0) if g in POOL_DASAR else 'dihitung', f(POOL_TARIF[g], 0) if g in POOL_TARIF else '-', pc(POOL_VAR[g]), BASIS_POOL[g]] for g in G])
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(HC[k]), f(GP[k] + TJ[k], 0), pc(LEMBUR[k]), f(O['thr'][k], 0), f(O['gaji'][k], 0), f(O['bpjs'][k], 0)] for k in K])
w(f'THR bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}, faktor 1. BPJS: ' + ', '.join(f'{g} {pc(TARIF_BPJS[g])}' + (f' (batas {f(BATAS_BPJS[g],0)})' if BATAS_BPJS[g] else '') for g in BPJS_PROG)
  + f'. Hari gaji {n(HBG)}, BPJS {n(HBB)}, akrual {n(HAKR)}, DPO bahan {n(DPO_B)}, DPO lain {n(DPO_L)}.')
w()
for x_ in A:
    d0 = AS[x_]
    w(f'- Aset **{x_}**: {d0["tuj"]}, umur {n(d0["umur"])} bulan, sisa {f(d0["sisa"],0)}, harga awal {f(d0["h0"],0)}, akumulasi awal {f(d0["ak0"],0)}'
      + (f', perolehan {d0["tgl"]}' if d0['tgl'] else '') + (f', siap pakai {d0["siap"]}' if d0['siap'] else '') + (f', dilepas {d0["lepas"]}' if d0['lepas'] else '') + '.')
w(f'- Sewa {SEWA}: {SEWA_TUJ}, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, bayar di muka {f(v("L1.12.BAYAR_SEWA", T[1], l=SEWA),0)}/bulan, diskonto {pc(SEWA_DISK)}.')
w(f'- Biaya dibayar di muka: saldo awal {f(PRE0,0)} (÷ {MASA_MANFAAT}), bayar {f(PREPAID_BAYAR[T[0]],0)} Januari, masa {MASA_MANFAAT} bulan.')
w(f'- {F_KI}: awal {f(O["ki"],0)}, bunga {pc(BUNGA[F_KI])}, angsuran {f(v("L1.12.ANGSURAN", T[0], f=F_KI),0)}/bulan. {F_RK}: awal {f(O["rk"],0)}, bunga {pc(BUNGA[F_RK])}, plafon {f(PLAFON,0)}; kas minimum {f(KAS_MIN,0)}.')
w(f'- PPN {pc(TPPN)}, porsi PPN masukan {pc(PMASUK)}; PPh {pc(TPPH)}, koreksi fiskal {f(v("L1.13.KOREKSI", T[0]),0)}/bulan, PPh 25 {f(v("L1.13.PPH25", T[0]),0)}/bulan.')
w()
w('### Neraca pembuka 31 Des 2026')
w(f'Aset modal kerja {f(OPEN["mka"])}; liabilitas modal kerja {f(OPEN["mkl"])}; aset tetap neto {f(OPEN["fa"])}; jumlah aset {f(OPEN["aset"])} = '
  f'liabilitas {f(OPEN["liab"])} + ekuitas {f(OPEN["ek"])}. `tb_awal.csv` berjumlah {f(sum(TB0.values()),0)}.')
w()

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = i + 3; k = IK[t]
    w(f'## {sec}. {NB[t]} 2027 ({t}, {D} hari, hari kerja {n(HK[t])})')
    w()
    w(f'### {sec}.1 Barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r = PR[t][p]
        w(f'- **{p}**: target stok = jual {"bulan itu (K-03)" if i == 2 else "bulan berikut"} {f(r["nxt"],0)} × {n(DIOJ[p])} ÷ {D} = {f(r["target"],4)}; dihapus = {f(r["awal"],4)} × {n(HAPUS_PCT[p])} = {f(r["hapus"],4)}; '
          f'produksi = {f(r["jual"],0)} + {f(r["target"],4)} + {f(r["hapus"],4)} − {f(r["awal"],4)} = **{f(r["prod"],4)}** ton; stok akhir {f(r["akhir"],4)}.')
    rows = []
    for p in P:
        r = PR[t][p]
        for s in S:
            rows.append([p, s, f'{f(r["prod"],4)} ÷ hasil kali rendemen hilir = {f(r["chain"][s],4)}', f'**{f(r["uin"][s],4)}**' if LEWAT[(p, s)] else '0 (tidak lewat)',
                         f(r['uout'][s], 4), f(r['afal'][s], 4), f(r['susut'][s], 4)])
    tb(['Produk', 'Tahap', 'Ton masuk rantai', 'Ton masuk tahap', 'Keluar', 'Afal', 'Susut (memo)'], rows)
    w(f'Input produksi: ' + '; '.join(f'{p} {f(PR[t][p]["inprod"],4)}' for p in P) + '.')
    w()
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin', 'Utilisasi', 'Shift dibuka', 'Biaya shift'],
       [[s, f'{n(cap["hk"])} × {n(JAMSHIFT[s])} × {n(LINI[s])} × {n(1-HENTI[s])} = {f(cap["jps"][s],2)}', f(cap['avail'][s], 2),
         ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(JM[(p,s)],6)}' for p in P if LEWAT[(p, s)]) + f' = **{f(cap["jm_s"][s],4)}**',
         n(cap['util'][s]), (f'min({n(SHIFT_CAD[s])}; ⌈{f(cap["kurang"][s],4)} ÷ {f(cap["jps"][s],2)}⌉) = **{cap["shift"][s]}**' if SHIFT_CAD[s] else '0'),
         f'{cap["shift"][s]} × {f(BIAYA_SHIFT_DASAR[s],0)} × {n(U)} = {f(cap["biaya_shift"][s])}' if SHIFT_CAD[s] else '0'] for s in S])
    w(f'Utilisasi penentu = **{n(cap["umax"])}** ({cap["pen"]}); faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**. '
      f'Jam mesin per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p],4)}' for p in P) + f' (jumlah {f(cap["jm_tot"],4)}). '
      f'Jam orang per produk: ' + '; '.join(f'{p} {f(cap["jo_p"][p],4)}' for p in P) + f' (jumlah {f(cap["jo_tot"],4)}).')
    w()
    w(f'### {sec}.3 Afal (K-23a, K-23b, K-15)')
    w(f'Terbentuk = {f(PR[t][P[0]]["uin"][S_REW],4)} × {n(TRIM[(P[0], S_REW)])} + {f(PR[t][P[1]]["uin"][S_CONV],4)} × {n(TRIM[(P[1], S_CONV)])} = **{f(k["bentuk"],4)}** ton; '
      f'NRV = {f(k["harga"],0)} × (1 − {n(OLAH)}) = {f(k["nrv"])}; nilai masuk = {f(k["masuk"])}. Kredit: ' + '; '.join(f'{p} {f(PR[t][p]["afal_tot"],4)} × {f(k["nrv"])} = {f(KREDIT[t][p])}' for p in P) + '. '
      f'Target stok = {f(k["bentuk_n"],4)} × {n(DIO_IK)} ÷ {D} = {f(k["target"],4)}; terjual = {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)} = **{f(k["ju"],4)}**; '
      f'rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],4)}; beban pokok afal = **{f(k["hpp"])}**; saldo akhir {f(k["eu"],4)} ton, **{f(k["ev"])}**. '
      f'Penjualan afal = {f(k["ju"],4)} × {f(k["harga"],0)} = **{f(k["pdpt"])}**; beban olah dan jual = {f(k["olah"])}.')
    w()
    w(f'### {sec}.4 Bahan (K-24..K-27)')
    tb(['Bahan', 'Pemakaian (ton)', 'Target stok', 'Stok awal', 'Beli (ton)', 'Beli (Rp)', 'Rata-rata', 'Pemakaian (Rp)', 'Saldo akhir'],
       [[m, ' + '.join(f(USE[t][(p, m)], 4) for p in P) + f' = {f(BH[t][m]["use"],4)}', f'{f(BH[t][m]["use_n"],4)} × {n(BH[t][m]["dio"])} ÷ {D} = {f(BH[t][m]["target"],4)}',
         f(BH[t][m]['sq'], 4), f(BH[t][m]['beli'], 4), f'{f(BH[t][m]["beli"],4)} × {f(BH[t][m]["h"])} = **{f(BH[t][m]["beli_rp"])}**',
         f'({f(BH[t][m]["sv"])} + {f(BH[t][m]["beli_rp"])}) ÷ ({f(BH[t][m]["sq"],4)} + {f(BH[t][m]["beli"],4)}) = {f(BH[t][m]["avg"],4)}',
         f(BH[t][m]['use_rp']), f'**{f(BH[t][m]["ev"])}**'] for m in M])
    w(f'OCC kertas kemasan = input produksi {f(PR[t][P[0]]["inprod"],4)} × {n(RESEP_MASUK[(P[0], M_OCC)])} × (1 − {n(BROKE[P[0]])}); roll karton = {f(PR[t][P[1]]["inprod"],4)} × {n(RESEP_KERTAS[P[1]])}. Jumlah pembelian {f(x["beli_b"])}.')
    w()
    w(f'### {sec}.5 Energi proses (K-28)')
    for p in P:
        e = CO[t][p]['en']
        w(f'- {p}: ' + ' + '.join(f'{f(PR[t][p]["uin"][s],4)} × {n(EN_UNIT[(p,s)])} × {f(HLISTRIK,0)} × {n(I,9)} = {f(val)}' for s, val in e['rinci'].items() if val) + f' → **{f(e["tot"])}**')
    w()
    w(f'### {sec}.6 SDM (K-51..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian engine (L2.E3.UPAH_VARIABEL) = jam orang tahap JAM ({" + ".join(f(cap["jo_s"][s],4) for s in S if BASIS[s]=="JAM")}) × {f(TARIF_JAM,0)} × {n(U)} = **{f(Lg["harian"])}**; '
      f'ditambah biaya shift {f(Lg["shiftb"])} → upah harian dan borongan LANGSUNG {f(Lg["upah_hb"])}.')
    tb(['Kelompok', 'Dasar upah', 'Gaji (× (1 + lembur))', 'Upah harian + shift', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'THR dibayar', 'Utang THR akhir'],
       [[kk, f(SD[t][kk]['dasar']), f(SD[t][kk]['gaji']), f(SD[t][kk]['upah_hb']), f(SD[t][kk]['thr']), f(SD[t][kk]['bon']), f(SD[t][kk]['bpjs']),
         f'**{f(SD[t][kk]["tot"])}**', f(SD[t][kk]['ug']), f(SD[t][kk]['ub']), f(SD[t][kk]['thr_bayar']), f(SD[t][kk]['thr_ak'])] for kk in K])
    w(f'### {sec}.7 Overhead dan biaya produk (K-29..K-35)')
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Alokasi ' + P[0], 'Alokasi ' + P[1]],
       [[g, f(c_['pool'][g]), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(CO[t][P[0]]['alok'][g]), f(CO[t][P[1]]['alok'][g])] for g in G])
    w(f'Penyusutan pabrik = {f(c_["peny_pabrik"])}. Bagian mengikuti kegiatan = (' + ' + '.join(f'{f(POOL_TARIF[g],0)}' for g in POOL_TARIF) +
      f') × {f(cap["jm_tot"],4)} × {n(I,9)} = {f(c_["gerak_tot"])} (listrik {f(c_["gerak"]["listrik pabrik"])}, air {f(c_["gerak"]["air dan utilitas"])}, pemeliharaan mesin {f(c_["gerak"]["pemeliharaan mesin"])}). '
      f'Beban kapasitas menganggur = jumlah (tetap − terserap) = **{f(c_["idle"])}**.')
    w()
    tb(['Produk', 'Bahan', 'Upah langsung (jam orang)', 'Energi', 'Overhead (alokasi + gerak)', 'Kredit afal', 'Biaya produksi', 'WIP akhir', 'Biaya per ton', 'Beban pokok', 'Susut opname', 'Saldo jadi'],
       [[p, f(CO[t][p]['bahan']), f(CO[t][p]['upah']), f(CO[t][p]['en']['tot']), f'{f(CO[t][p]["ovh_alok"])} + {f(CO[t][p]["ovh_gerak"])}', f(CO[t][p]['kredit']),
         f'**{f(CO[t][p]["biaya"])}**', f'{f(CO[t][p]["biaya"])} × {n(HARI_WIP[p])} ÷ {D} = {f(CO[t][p]["wip1"])}',
         f'({f(CO[t][p]["fg0"])} + {f(CO[t][p]["sel"])}) ÷ ({f(PR[t][p]["awal"],4)} + {f(PR[t][p]["prod"],4)}) = {f(CO[t][p]["cpp"])}',
         f'{f(PR[t][p]["jual"],0)} × = **{f(CO[t][p]["hpp"])}**', f(CO[t][p]['afk']), f(CO[t][p]['fg1'])] for p in P])
    w(f'### {sec}.8 Laba rugi (K-10..K-16, K-37, K-40..K-45, K-83..K-87)')
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'],
       [[p, c, f(x['rev'][(p, c)]['kot']), f(x['rev'][(p, c)]['pot']), f(x['rev'][(p, c)]['kl']), f(x['rev'][(p, c)]['ret']), f(x['rev'][(p, c)]['neto'])]
        for p in P for c in C if x['rev'][(p, c)]['v']])
    w(f'- Pendapatan bersih = neto {f(sum(x["neto_c"].values()))} + afal {f(x["pd_ik"])} = **{f(x["pend"])}**')
    w(f'- Beban pokok = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + susut opname {f(x["afk"])} + afal {f(x["hpp_ik"])} = **{f(x["hpp"])}**; laba kotor {f(x["pend"]-x["hpp"])}')
    w(f'- Beban penjualan = kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} '
      f'+ kerugian piutang ({f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])}) {f(x["bck"])} + olah afal {f(x["olah_ik"])} = **{f(x["bj"])}**')
    w(f'- Beban umum = beban tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + amortisasi {f(PP[t]["amort"])} = **{f(x["bu"])}**')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"])} = **{f(x["lain"])}**; laba usaha **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA {f(x["ebitda"])}')
    w(f'- Keuangan = bunga KI {f(x["ki0"])} × {n(BUNGA[F_KI])} ÷ 12 = {f(x["bunga_ki"])} + bunga RK {f(x["rk0"])} × {n(BUNGA[F_RK])} ÷ 12 = {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- Laba sebelum pajak **{f(x["lsp"])}**; PKP kumulatif {f(x["pkp"])}; PPh tahun berjalan {f(x["pph_ytd"])}; beban pajak kini **{f(x["pph"])}**; laba bersih **{f(x["lb"])}**')
    w()
    w(f'### {sec}.9 Pajak, modal kerja, neraca, arus kas (K-80..K-103)')
    w(f'- PPN keluaran = neto {f(sum(x["neto_c"].values()))} × {n(TPPN)} + afal {f(x["pd_ik"])} × {n(TPPN)} = {f(x["ppn_k"])}; dasar non-bahan {f(x["dasar_lain"])}; '
      f'PPN masukan = (bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × {n(TPPN)} × {n(PMASUK)} = {f(x["ppn_m"])}; setoran {f(x["setor"])}; '
      f'saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}** (bertanda, di liabilitas)')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w(f'- Piutang: ' + '; '.join(f'{c} {f(x["neto_c"][c])} × {n(1+PKENA[c]*TPPN)} × {n(DSO[c])} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + f'. Utang bahan {f(x["ub"])}; utang lain {f(x["ul"])}; akrual {f(x["akr"])}; imbalan {f(x["imb"])}.')
    w(f'- Aset modal kerja **{f(x["mka"])}**; liabilitas modal kerja **{f(x["mkl"])}**')
    w(f'- Kas: operasi = laba {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba lepas {f(x["laba_lepas"])} − (ΔMK aset {f(x["mka"]-x["mka0"])}) + ΔMK liab {f(x["mkl"]-x["mkl0"])} = **{f(x["op"])}**; '
      f'investasi = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**; pendanaan dasar = −angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])} = {f(x["fin0"])}; '
      f'kas sebelum revolver {f(x["kas_pre"])}; revolver {f(x["rv"])}; pendanaan **{f(x["fin"])}**; kas akhir **{f(x["kas"])}** (metode langsung {f(x["kas_langsung"])}).')
    w(f'- Neraca: aset tetap neto {f(x["fa_h"]-x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])}; jumlah aset **{f(x["aset"])}** = liabilitas **{f(x["liab"])}** '
      f'(pinjaman {f(x["ki"]+x["rk"])}, sewa {f(x["liab_sewa"])}) + ekuitas **{f(x["ek"])}** (saldo laba {f(x["sl"])}).')
    w()

w('## 6. Ringkasan kunci (rupiah dibulatkan)')
pl = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
ku = {(r['pos'], r['periode']): r['nilai'] for r in rd(OUT + '/kunci.csv')}
tb(['Pos'] + T, [[p_] + [f(F(ku[(p_, t)]), 0) for t in T] for p_ in pl])
w()
w(f'## 7. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)')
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
