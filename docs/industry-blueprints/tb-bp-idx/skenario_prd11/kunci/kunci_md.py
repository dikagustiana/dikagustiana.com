# Membangkitkan KUNCI.md PRD-11 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd11/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
def tr(vals, d=0): return ' / '.join(f(x_, d) for x_ in vals)
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()

w('# KUNCI PRD-11: penggilingan padi dan gandum rekaan (beras sosoh kemasan dan tepung terigu kemasan)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-11, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan `masukan/` yang sudah ditetapkan (tidak diubah), dengan pola format dan pola hitung lapis umum dari PRD-01. '
  'Tidak ada rumus registry, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah '
  'dan `kunci_rinci.csv` ke 6 desimal. Hitungan pendamping: `/home/claude/skenario_prd11/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah penggilingan rekaan mengolah dua bahan: **gabah** menjadi **beras sosoh kemasan** (sak 5 kg) dan **gandum** menjadi **tepung terigu kemasan** (sak 25 kg). '
  'Keduanya melewati lima tahap berurutan: pembersihan dan pengeringan (pekerja harian per jam; pengering berbahan bakar untuk gabah), pecah kulit atau tempering '
  '(pekerja bulanan; sekam keluar dari gabah), penyosohan atau penggilingan roller (pekerja bulanan; menir dan dedak dari beras, bran dan pollard dari tepung), '
  'sortasi dan grading (pekerja harian per jam; beras patah keluar), dan pengemasan (borongan per kg keluar). Lima produk ikutan dijual tunai.')
w()
w('Tiga kanal: distributor dan grosir (komisi 1%, piutang 21 hari), industri pengguna (30 hari), dan ritel modern (potongan 8%, klaim 0,5%, retur 1%, listing, 45 hari). '
  'Hanya sebagian penjualan kena PPN (40%, 65%, 30%). Penjualan Februari turun, Maret naik tajam (panen). Pengering menjadi tahap penentu; di Maret jam mesinnya '
  'melampaui shift dasar sehingga satu shift tambahan dibuka. Januari berjalan di bawah kapasitas normal 80% sehingga timbul beban kapasitas menganggur. '
  'Maret: susut pengeringan gabah naik, refraksi gabah naik, harga gabah turun, harga menir, dedak, dan beras patah turun. Pengering gabah baru dibeli Januari '
  'dan Februari, siap pakai Februari; gudang gabah disewa mulai Februari; truk distribusi dijual Maret dengan rugi. THR dibayar Maret, dividen Rp300 jt Maret.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], n(v('L1.1.HARI_LIBUR', '', t)), n(CAP[t]['hk']), n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Inflasi 0,5% per bulan; kenaikan upah 5% diisi di Januari. Semua input skenario L1.17 kosong (faktor 1).')
w()
w('### Penjualan (K-10..K-16)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (kg)', 'Harga daftar', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, tr([VOLR[t][(p, c)] for t in T]), f(v('L2.E3.HARGA', ix(p=p, c=c)), 0), pc(v('L2.E3.DISKON_PCT', ix(p=p, c=c))),
     pc(v('L2.E3.KLAIM_PCT', ix(p=p, c=c))), pc(v('L2.E3.RETUR_PCT', ix(p=p, c=c)))] for p in P for c in C])
tb(['Kanal', 'Ongkos kirim per kg', 'Komisi', 'Listing per bulan', 'Porsi kena PPN', 'Hari piutang', 'Cadangan kerugian', 'Piutang awal', 'Cadangan awal'],
   [[c, f(v('L1.8.KIRIM_UNIT', ix(c=c)), 0), pc(v('L1.8.KOMISI_PCT', ix(c=c))), f(v('L1.8.LISTING', ix(c=c), T[0]), 0), pc(v('L1.13.PORSI_KENA_PPN', ix(c=c))),
     n(v('L1.14.DSO', ix(c=c))), pc(v('L1.14.CKPN_PCT', ix(c=c))), f(sa('L1.14.PIUTANG', ix(c=c)), 0), f(sa('L1.14.CKPN_SALDO', ix(c=c)), 0)] for c in C])
w('Promosi dasar Rp12 jt × indeks inflasi.')
w()
w('### Produk ikutan (K-15, K-23a, K-23b)')
tb(['Produk ikutan', 'Tahap asal', 'Porsi per kg masuk beras', 'Porsi per kg masuk tepung', 'Harga jual Jan / Feb / Mar', 'Biaya olah dan jual', 'Hari stok', 'Stok awal (kg)', 'Saldo awal'],
   [[b, TAHAP_IKUTAN[b], pc(koef(P_B, b)), pc(koef(P_T, b)), tr([IK[t][b]['harga'] for t in T]), pc(IK[T[0]][b]['olah_pct']), n(IK[T[0]][b]['dio']),
     f(sa('L2.E3.STOK_IKUTAN_UNIT', ix(b=b)), 0), f(sa('L2.E3.SALDO_IKUTAN', ix(b=b)), 0)] for b in B])
w('### Kapasitas dan shift (K-20, K-22, K-22a)')
tb(['Tahap', 'Lini', 'Shift dasar', 'Jam per shift', 'Henti', 'Shift cadangan', 'Biaya per shift tambahan (dasar)', 'Basis upah'],
   [[s, n(v('L2.E3.LINI', ix(s=s))), n(v('L2.E3.SHIFT', ix(s=s))), n(v('L2.E3.JAM_SHIFT', ix(s=s))), pc(v('L3.PRD11.HENTI_TAHAP', ix(s=s))),
     n(v('L2.E3.SHIFT_CADANGAN', ix(s=s))) or 'kosong', f(v('L2.E3.BIAYA_SHIFT_DASAR', ix(s=s)), 0), BASIS[s]] for s in S])
w(f'Kapasitas normal {pc(KAPN)}. Tarif jam harian Rp{f(v("L1.9.TARIF_JAM_HARIAN"),0)}, tarif borongan pengemasan Rp{f(v("L2.E3.TARIF_BORONG", ix(s=S_KEM)),0)} per kg keluar (dasar Des 2026, × indeks upah).')
w()
rows = []
for p in P:
    for s in S:
        rows.append([p, s, ' / '.join(n(REND[t][p][s]) for t in T), ' / '.join(n(jm_unit(t, p, s)) for t in T), n(jo_unit(T[0], p, s)),
                     ' ; '.join(f'{j} {n(en_unit(T[0], p, s, j))}' for j in J if en_unit(T[0], p, s, j))])
tb(['Produk', 'Tahap', 'Rendemen Jan / Feb / Mar', 'Jam mesin per kg masuk Jan / Feb / Mar', 'Jam orang per kg masuk', 'Energi per kg masuk'], rows)
for p in P:
    w(f'- {p}: rendemen pengeringan = 1 − susut ({" / ".join(pc(v("L3.PRD11.SUSUT_KERING", ix(p=p), t)) for t in T)}); '
      f'rendemen kemas = (1 − reject {pc(v("L3.PRD11.REJECT_KEMAS", ix(p=p)))}) ÷ (1 + kelebihan isi {pc(v("L3.PRD11.SELISIH_ISI", ix(p=p)))}) = {n(REND[T[0]][p][S_KEM], 9)}.')
w()
tb(['Produk', 'Hari stok jadi', 'Susut opname', 'Hari WIP', 'Luas (m²)', 'Isi per sak (kg)', 'Sak rusak', 'Sak per kg', 'Stok jadi awal (kg)', 'Saldo jadi awal', 'WIP awal'],
   [[p, n(v('L3.PRD11.HARI_STOK_JADI', ix(p=p))), pc(v('L3.PRD11.SUSUT_OPNAME', ix(p=p))), n(v('L2.E3.HARI_WIP', ix(p=p))), n(v('L2.E3.LUAS_PRODUK', ix(p=p))),
     n(ISI_SAK[p]), pc(v('L3.PRD11.SAK_RUSAK', ix(p=p))), n(kemasan_kg(T[0], p), 9), f(sa('L2.E3.STOK_JADI_UNIT', ix(p=p)), 0),
     f(sa('L2.E3.SALDO_JADI', ix(p=p)), 0), f(sa('L2.E3.SALDO_WIP', ix(p=p)), 0)] for p in P])
w('### Bahan dan energi (K-24..K-28)')
tb(['Bahan', 'Harga bayar Jan / Feb / Mar', 'Refraksi Jan / Feb / Mar', 'Harga bersih Jan / Feb / Mar', 'Hari stok Jan / Feb / Mar', 'Stok awal', 'Saldo awal'],
   [[m, tr([v({'gabah': 'L3.PRD11.HARGA_GABAH', 'gandum': 'L3.PRD11.HARGA_GANDUM', 'kemasan': 'L3.PRD11.HARGA_KARUNG'}[m], '', t) for t in T]),
     (' / '.join(pc(v('L3.PRD11.REFRAKSI_' + m.upper(), '', t)) for t in T) if m != 'kemasan' else 'tanpa'),
     tr([BH[t][m]['h'] for t in T], 4), ' / '.join(n(BH[t][m]['dio']) for t in T), f(sa('L2.E3.STOK_UNIT', ix(m=m)), 0), f(sa('L2.E3.SALDO_BAHAN', ix(m=m)), 0)] for m in M])
w('Resep: gabah 1 kg per kg masuk pengeringan (beras), gandum 1 kg per kg masuk pembersihan (tepung). Harga energi dasar: listrik Rp1.450/kWh, bahan bakar pengering Rp2.500/satuan (× indeks inflasi).')
w()
w('### Overhead pabrik (K-29..K-32)')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'kg barang jadi', 'asuransi pabrik': 'jam mesin'}
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[g, f(v(POOL_ID[g]), 0) if g in POOL_ID else 'dihitung', f(v(TARIF_ID[g]), 0) if g in TARIF_ID else '-',
     pc(v('L2.E3.POOL_VAR_PCT', ix(g=g))), bas[g]] for g in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR / bonus', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(SD[T[0]][k]['hc']), f(v('L1.9.GAJI_POKOK', ix(k=k)), 0), f(v('L1.9.TUNJANGAN', ix(k=k)), 0), pc(v('L1.9.LEMBUR_PCT', ix(k=k))),
     f'{n(v("L1.9.FAKTOR_THR", ix(k=k)))} / {n(v("L1.9.FAKTOR_BONUS", ix(k=k)))}', f(sa('L1.9.UTANG_THR', ix(k=k)), 0),
     f(sa('L1.9.UTANG_GAJI', ix(k=k)), 0), f(sa('L1.9.UTANG_BPJS', ix(k=k)), 0)] for k in K])
w('THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). '
  'Hari gaji belum dibayar 5, BPJS 10, akrual 5. Imbalan kerja Rp5 jt per bulan; pesangon Rp6 jt Februari.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar (keuangan dan umum): sewa kantor Rp7 jt, jasa profesional Rp12 jt, ATK Rp1,5 jt (× indeks inflasi).')
for a in A:
    d = AS[a]
    w(f'- Aset **{a}**: tujuan {d["tuj"]}, umur {d["umur"]} bulan, nilai sisa {f(d["sisa"],0)}'
      + (f', perolehan {d["tgl"]}, harga {f(sa("L1.11.HARGA", ix(a=a)),0)}, akumulasi {f(sa("L1.11.AKUM", ix(a=a)),0)}' if d['tgl'] else
         f', capex {" / ".join(f(v("L1.11.CAPEX", ix(a=a), t),0) for t in T)}, siap pakai {d["siap"]}')
      + (f'; dilepas {d["lepas"]} dengan hasil {f(v("L1.11.HASIL_JUAL", ix(a=a), d["lepas"]),0)}' if d['lepas'] else '') + '.')
for l in LSW:
    d = LS[T[-1]][l]
    w(f'- Sewa {l}: tujuan {d["tuj"]}, mulai {raw("L1.12.MULAI_SEWA", ix(l=l))}, {d["masa"]} bulan, Rp{f(v("L1.12.BAYAR_SEWA", ix(l=l), T[-1]),0)} per bulan di muka, diskonto {pc(v("L1.12.DISKONTO", ix(l=l)))} per tahun.')
w(f'- Biaya dibayar di muka: saldo awal {f(sa("L1.12.PREPAID_SALDO"),0)} (cicilan ÷ 12), pembayaran Rp24 jt Januari, masa manfaat 12 bulan.')
w(f'- Kredit investasi: saldo awal {f(sa("L1.12.PINJAMAN", ix(f="kredit investasi")),0)}, bunga 12%, angsuran Rp40 jt per bulan. Rekening koran: saldo awal '
  f'{f(sa("L1.12.PINJAMAN", ix(f="rekening koran")),0)}, bunga 15%, plafon Rp2 M. Kas minimum Rp600 jt.')
w('- PPN 11%; porsi PPN masukan dapat dikreditkan 45%. PPh 22%; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp40 jt per bulan. Pendapatan bunga Rp500 rb per bulan; '
  'pendapatan lain-lain Rp2 jt Februari. Hari utang bahan dan utang lain 20.')
w()
w('### Saldo pembuka 31 Des 2026')
tb(['Akun', 'Nilai (debit +, kredit −)'], [[k_, f(v_, 0)] for k_, v_ in TB0.items()] + [['**Jumlah**', f(sum(TB0.values()), 0)]])
w(f'Aset modal kerja pembuka {f(OPEN["mka"],0)}; liabilitas modal kerja pembuka {f(OPEN["mkl"],0)}; jumlah aset {f(OPEN["aset"],0)} = liabilitas {f(OPEN["liab"],0)} + ekuitas {f(OPEN["ek"],0)}.')
w()

for num_, t in enumerate(T):
    i = num_; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = num_ + 3
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari)')
    w()
    w(f'### {sec}.1 Rencana barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual {f(r_["jual"],0)}; target stok = jual bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(r_["nxt"],0)} × {n(r_["hs"])} ÷ {D} = {f(r_["target"],4)}; '
          f'dihapus = {f(r_["awal"],4)} × {n(v("L3.PRD11.SUSUT_OPNAME", ix(p=p)))} = {f(r_["hapus"],4)}; '
          f'produksi = {f(r_["jual"],0)} + {f(r_["target"],4)} + {f(r_["hapus"],4)} − {f(r_["awal"],4)} = **{f(r_["prod"],4)}**; stok akhir = {f(r_["akhir"],4)}.')
    w()
    rows = []
    for p in P:
        r_ = PR[t][p]
        for s in S:
            ik = sum(r_['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
            rows.append([p, s, f'{f(r_["uout"][s],4)} ÷ {n(REND[t][p][s], 9)} = **{f(r_["uin"][s],4)}**', f(r_['uout'][s], 4), f(ik, 4), f(r_['susut'][s], 4)])
    tb(['Produk', 'Tahap', 'Kg masuk = keluar ÷ rendemen', 'Keluar bagus', 'Produk ikutan', 'Susut tak terpakai'], rows)
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    rows = []
    for s in S:
        rows.append([s, f'{n(cap["hk"])} × {n(v("L2.E3.JAM_SHIFT", ix(s=s)))} × {n(v("L2.E3.LINI", ix(s=s)))} × {n(1 - v("L3.PRD11.HENTI_TAHAP", ix(s=s)))} = {f(cap["jps"][s],2)}',
                     f'{n(v("L2.E3.SHIFT", ix(s=s)))} × {f(cap["jps"][s],2)} = {f(cap["avail"][s],2)}',
                     ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(jm_unit(t,p,s))}' for p in P) + f' = **{f(cap["jm_s"][s],4)}**',
                     n(cap['util'][s]), f(cap['kurang'][s], 4),
                     (f'min({n(cap["cad"][s])}; bulat ke atas {n(cap["kurang"][s]/cap["jps"][s])}) = **{cap["shift"][s]}**' if cap['cad'][s] else '0 (cadangan kosong)'),
                     (f'{cap["shift"][s]} × {f(v("L2.E3.BIAYA_SHIFT_DASAR", ix(s=s)),0)} × {n(U)} = {f(cap["biaya_shift"][s])}' if cap['cad'][s] else '0')])
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin dibutuhkan', 'Utilisasi', 'Kekurangan jam', 'Shift dibuka', 'Biaya shift'], rows)
    w(f'Utilisasi penentu = **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**.')
    w()
    tb(['Produk', 'Jam mesin (5 tahap)', 'Jam orang (5 tahap)'],
       [[p, ' + '.join(f(cap['jm_ps'][(p, s)], 4) for s in S) + f' = **{f(cap["jm_p"][p],4)}**',
         ' + '.join(f(cap['jo_ps'][(p, s)], 4) for s in S) + f' = **{f(cap["jo_p"][p],4)}**'] for p in P]
       + [['Jumlah', f(cap['jm_tot'], 4), f(cap['jo_tot'], 4)]])
    w('Jam orang per tahap: ' + '; '.join(f'{s} {f(cap["jo_s"][s],4)}' for s in S) + '.')
    w()
    w(f'### {sec}.3 Produk ikutan (K-23a, K-23b, K-15)')
    for b in B:
        k = IK[t][b]; sb = TAHAP_IKUTAN[b]
        w(f'- **{b}** (tahap {sb}): terbentuk = ' + ' + '.join(f'{f(PR[t][p]["uin"][sb],2)} × {n(koef(p,b))}' for p in P if koef(p, b)) + f' = **{f(k["bentuk"],4)}** kg; '
          f'NRV = {f(k["harga"],0)} × (1 − {n(k["olah_pct"])}) = {f(k["nrv"],2)}; nilai masuk = {f(k["masuk"])}. '
          f'Target stok = terbentuk bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(k["bentuk_n"],4)} × {n(k["dio"])} ÷ {D} = {f(k["target"],4)}; '
          f'terjual = {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)} = **{f(k["ju"],4)}** kg; '
          f'rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],6)}; '
          f'beban pokok = **{f(k["hpp"])}**; saldo akhir {f(k["eu"],4)} kg, **{f(k["ev"])}**. '
          f'Penjualan = {f(k["ju"],4)} × {f(k["harga"],0)} = **{f(k["pdpt"])}**; beban olah dan jual = × {n(k["olah_pct"])} = {f(k["olah"])}.')
    for p in P:
        w(f'- Kredit produk ikutan **{p}** = ' + ' + '.join(f'{f(PR[t][p]["ik"][b],4)} × {f(IK[t][b]["nrv"],2)}' for b in B if PR[t][p]['ik'][b]) + f' = **{f(KREDIT[t][p])}**.')
    w()
    w(f'### {sec}.4 Bahan (K-24..K-27)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: ' + '; '.join(f'{m} = {f(USE[t][(p,m)],4)}' for m in M if USE[t][(p, m)])
          + f' (kemasan = {f(r_["prod"],4)} × {n(kemasan_kg(t,p),9)} sak per kg).')
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, f(h['use'], 4), f'{f(h["use_n"],4)} × {n(h["dio"])} ÷ {D} = {f(h["target"],4)}', f(h['sq'], 4),
                     f'{f(h["use"],4)} + {f(h["target"],4)} − {f(h["sq"],4)} = {f(h["beli"],4)}', f(h['h'], 4), f'**{f(h["beli_rp"])}**',
                     f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({f(h["sq"],4)} + {f(h["beli"],4)}) = {f(h["avg"],6)}', f(h['use_rp']), f'**{f(h["ev"])}**'])
    tb(['Bahan', 'Pemakaian', 'Target stok akhir', 'Stok awal', 'Pembelian (satuan)', 'Harga bersih', 'Pembelian (Rp)', 'Rata-rata', 'Pemakaian (Rp)', 'Saldo akhir'], rows)
    w(f'### {sec}.5 Energi proses (K-28), indeks inflasi {n(I,9)}')
    for p in P:
        e = CO[t][p]['en']
        w(f'- **{p}**: ' + ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(en_unit(t,p,s,j))} × {f(c_["hen"][j],0)} × {n(I,9)} [{j}, {s}] = {f(val)}' for (s, j), val in e['rinci'].items())
          + f'; jumlah **{f(e["tot"])}**.')
    w()
    w(f'### {sec}.6 SDM (K-51..K-58), indeks upah {n(U)}')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian = jam orang tahap JAM ({" + ".join(f(cap["jo_s"][s],4) for s in S if BASIS[s]=="JAM")}) × {f(v("L1.9.TARIF_JAM_HARIAN"),0)} × {n(U)} = {f(Lg["harian"])}; '
      f'borongan = kg keluar pengemasan {f(sum(PR[t][p]["uout"][S_KEM] for p in P),4)} × {f(v("L2.E3.TARIF_BORONG", ix(s=S_KEM)),0)} × {n(U)} = {f(Lg["borong"])}; '
      f'upah variabel engine (tanpa shift) = **{f(UPAH_VAR[t])}**; ditambah biaya shift tambahan {f(Lg["shiftb"])} = upah harian dan borongan lapis umum **{f(Lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah per orang', 'Gaji bulanan', 'Upah harian, borongan, shift', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'THR dibayar', 'Utang bonus akhir'],
       [[k, f(SD[t][k]['dasar'], 0), f'{n(SD[t][k]["hc"])} × {f(SD[t][k]["dasar"],0)} × {n(1+v("L1.9.LEMBUR_PCT", ix(k=k)))} = {f(SD[t][k]["gaji"],0)}', f(SD[t][k]['upah_hb']),
         f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']), f'**{f(SD[t][k]["tot"])}**', f(SD[t][k]['ug']), f(SD[t][k]['ub']),
         f(SD[t][k]['thr_ak']), f(SD[t][k]['thr_bayar']), f(SD[t][k]['bon_ak'])] for k in K])
    w(f'BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji + upah harian, borongan, shift) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.')
    w()
    w(f'### {sec}.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah dari AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a, f(FA[t][a]['h_awal'], 0), f(FA[t][a]['capex'], 0), f(FA[t][a]['pindah'], 0), f(FA[t][a]['peny']), f(FA[t][a]['h'], 0), f(FA[t][a]['ak']),
         f(FA[t][a]['adp'], 0), f(FA[t][a]['laba'])] for a in A])
    for a in A:
        if FA[t][a]['lepas_h']:
            w(f'Pelepasan {a}: laba = {f(FA[t][a]["hasil"],0)} − ({f(FA[t][a]["lepas_h"],0)} − {f(FA[t][a]["lepas_ak"])}) = {f(FA[t][a]["laba"])}.')
    for l in LSW:
        ls = LS[t][l]
        w(f'Sewa {l}: liabilitas awal {f(ls["liab_awal"])}; penambahan {f(ls["tambah"])}' + (f' (nilai kini anuitas di muka {ls["masa"]} × {f(ls["bayar"],0)}, {n(ls["r"]*100)}% per bulan)' if ls['tambah'] else '')
          + f'; bunga {f(ls["bunga"])}; bayar {f(ls["bayar"],0)}; liabilitas akhir **{f(ls["liab"])}**; penyusutan hak guna {f(ls["peny"])}; aset hak guna **{f(ls["rou"])}**; porsi pokok {f(ls["pokok"])}.')
    pp = PP[t]
    w(f'Dibayar di muka: {f(pp["awal"])} + {f(pp["bayar"],0)} − amortisasi {f(pp["amort"])} (saldo pembuka {f(pp["amort_awal"])}) = **{f(pp["akhir"])}**.')
    w()
    w(f'### {sec}.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)')
    rows = []
    for g in G:
        rows.append([g, f(c_['pool'][g]), pc(v('L2.E3.POOL_VAR_PCT', ix(g=g))), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['tet'][g] - c_['serap'][g])]
                    + [f(CO[t][p]['alok'][g]) for p in P])
    rows.append(['**Jumlah**', f(sum(c_['pool'].values())), '', f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
                + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P])
    tb(['Pool (bagian dasar)', 'Nilai', 'Porsi variabel', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f'Penyusutan pabrik = aset PABRIK {f(sum(FA[t][a]["peny"] for a in A if AS[a]["tuj"]=="PABRIK"))} + hak guna {f(ls_sum(t,"peny","PABRIK"))}. '
      'Basis: ' + '; '.join(f'{nm} ' + ' / '.join(f(c_['basis'][g][p], 4) for p in P) for nm, g in [('jam orang', 'staf pabrik'), ('jam mesin', 'listrik pabrik'), ('luas', 'pemeliharaan bangunan'), ('kg jadi', 'mutu dan sanitasi')]) + ' (beras / tepung).')
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f'{g} = {f(v(TARIF_ID[g]),0)} × {f(cap["jm_tot"],4)} × {n(I,9)} = **{f(c_["gerak"][g])}**' for g in TARIF_ID)
      + f'; jumlah {f(c_["gerak_tot"])}. Per produk: ' + '; '.join(f'{p} = × {f(cap["jm_p"][p],4)} ÷ {f(cap["jm_tot"],4)} = **{f(CO[t][p]["ovh_gerak"])}**' for p in P) + '.')
    w(f'Overhead pabrik tunai (pool 4–10, dasar + mengikuti kegiatan) = **{f(x["pool_tunai"])}**.')
    w()
    w(f'### {sec}.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r_ = PR[t][p]
        w(f'- **{p}**: bahan = ' + ' + '.join(f'{f(USE[t][(p,m)],4)} × {f(BH[t][m]["avg"],6)}' for m in M if USE[t][(p, m)]) + f' = {f(c["bahan"])}; '
          f'upah langsung = {f(Lg["tot"])} × {f(cap["jo_p"][p],4)} ÷ {f(cap["jo_tot"],4)} = {f(c["upah"])}; energi {f(c["en"]["tot"])}; '
          f'overhead = {f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}; kredit ikutan ({f(c["kredit"])}). Biaya produksi = **{f(c["biaya"])}**. '
          f'WIP akhir = × {n(c["hw"])} ÷ {D} = **{f(c["wip1"])}**; selesai = {f(c["biaya"])} + {f(c["wip0"])} − {f(c["wip1"])} = {f(c["sel"])}; '
          f'biaya per kg = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(r_["awal"],4)} + {f(r_["prod"],4)}) = **{f(c["cpp"],6)}**; '
          f'beban pokok = {f(r_["jual"],0)} × biaya per kg = **{f(c["hpp"])}**; susut opname = {f(r_["hapus"],4)} × biaya per kg = **{f(c["afk"])}**; saldo jadi **{f(c["fg1"])}**.')
    w(f'- Beban pokok penjualan = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + susut opname {f(x["afk"])} + produk ikutan {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.10 Pendapatan (K-10..K-16)')
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Klaim', 'Retur = % × (kotor − potongan)', 'Neto'],
       [[p, c, f'{f(r_["v"],0)} × {f(r_["h"],0)} = {f(r_["kot"],0)}', f(r_['pot']), f(r_['kl']), f(r_['ret']), f'**{f(r_["neto"])}**'] for (p, c), r_ in x['rev'].items()])
    w('Neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + f'. Penjualan produk ikutan {f(x["pd_ik"])}. **Pendapatan bersih = {f(x["pend"])}**.')
    w()
    w(f'### {sec}.11 Beban penjualan (K-40..K-44, K-90)')
    w('- Pengiriman = ' + ' + '.join(f'{f(x["vol_c"][c],0)} × {f(v("L1.8.KIRIM_UNIT", ix(c=c)),0)}' for c in C) + f' = {f(x["kirim"])}. Komisi = {f(x["komisi"])}. '
      f'Promosi = 12.000.000 × {n(I,9)} = {f(x["promosi"])}. Listing {f(x["listing"],0)}.')
    w('- Piutang: ' + '; '.join(f'{c} = {f(x["neto_c"][c])} × (1 + {n(x["pk"][c])} × 0,11) × {n(v("L1.14.DSO", ix(c=c)))} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}.')
    w(f'- SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; olah dan jual produk ikutan {f(x["olah_ik"])}. **Beban penjualan = {f(x["bj"])}**.')
    w()
    w(f'### {sec}.12 Beban umum, lain-lain, keuangan, pajak')
    w(f'- Beban umum tunai = 20.500.000 × {n(I,9)} = {f(x["ga_tot"])}; SDM UMUM {f(SD[t]["UMUM"]["tot"])}; penyusutan UMUM {f(x["peny_umum"])}; imbalan {f(x["imbal"],0)}; '
      f'amortisasi dibayar di muka {f(PP[t]["amort"])}. **Beban umum = {f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input {f(x["lain_in"],0)} = **{f(x["lain"])}**. Laba usaha = **{f(x["ebit"])}**; penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**.')
    w('- Bunga: ' + '; '.join(f'{f_} {f(x["pin0"][f_])} × {pc(v("L1.12.BUNGA_PCT", ix(f=f_)))} ÷ 12 = {f(x["bunga"][f_])}' for f_ in FAS)
      + f'; bunga sewa {f(x["bunga_sewa"])}; pendapatan bunga {f(x["pdpt_bunga"],0)}. Beban keuangan bersih = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak = **{f(x["lsp"])}**. PKP kumulatif = {f(x["pkp"])}; PPh tahun berjalan = × 22% = **{f(x["pph_ytd"])}**; beban pajak kini = **{f(x["pph"])}**. '
      f'Laba bersih = **{f(x["lb"])}**. Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(x["pph25"],0)} = **{f(x["pph_akhir"])}**.')
    w()
    w(f'### {sec}.13 PPN (K-80..K-82)')
    w(f'- PPN keluaran = (' + ' + '.join(f'{f(x["neto_c"][c])} × {n(x["pk"][c])}' for c in C) + f' + {f(x["pd_ik"])}) × 0,11 = **{f(x["ppn_k"])}**.')
    w(f'- Dasar non-bahan = umum {f(x["ga_tot"])} + overhead {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"],0)} + olah ikutan {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**.')
    w(f'- PPN masukan = (bahan {f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"],0)}) × 0,11 × 0,45 = **{f(x["ppn_m"])}**. '
      f'Setoran = {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {sec}.14 Modal kerja (K-90..K-96)')
    w(f'- Utang bahan = {f(x["beli_b"])} × 1,0495 × 20 ÷ {D} = {f(x["ub"])}. Utang lain = {f(x["dasar_lain"])} × 1,0495 × 20 ÷ {D} = {f(x["ul"])}. '
      f'Akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}. Imbalan = {f(x["imb0"],0)} + {f(x["imbal"],0)} − {f(x["pesangon"],0)} = {f(x["imb"],0)}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])} = {f(x["pers"])}.')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan + dibayar di muka {f(x["prepaid"])} = **{f(x["mka"])}**.')
    w(f'- Liabilitas modal kerja = {f(x["ub"])} + {f(x["ul"])} + {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"],0)} '
      f'+ PPh (bertanda) {f(x["pph_akhir"])} + PPN (bertanda) {f(x["ppn_akhir"])} = **{f(x["mkl"])}**.')
    w()
    w(f'### {sec}.15 Arus kas dan rekening koran (K-103, K-71)')
    w(f'- Operasi = {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) + ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = {f(x["hasil"],0)} − {f(x["capex"],0)} = **{f(x["inv"])}**. Pendanaan sebelum rekening koran = − angsuran {f(x["angs"],0)} − pokok sewa {f(x["pokok_sewa"])} − dividen {f(x["dividen"],0)} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kasmin"],0)}; '
      + (f'tarik {f(x["rv"])}' if x['rv'] > 0 else f'lunasi {f(-x["rv"])} (saldo bulan lalu {f(x["pin0"]["rekening koran"])})')
      + f'. Pendanaan = **{f(x["fin"])}**; arus kas bersih **{f(x["op"]+x["inv"]+x["fin"])}**; kas akhir **{f(x["kas"])}**. '
      f'Metode langsung: {f(x["kas_langsung"])} (selisih {f(x["kas"]-x["kas_langsung"])}).')
    w()
    w(f'### {sec}.16 Neraca (K-102)')
    w(f'- Aset = kas {f(x["kas"])} + modal kerja {f(x["mka"])} + aset tetap neto ({f(x["fa_h"],0)} − {f(x["fa_ak"])}) + AdP {f(x["adp"],0)} + hak guna {f(x["rou"])} = **{f(x["aset"])}**.')
    w(f'- Liabilitas = modal kerja {f(x["mkl"])} + pinjaman {f(sum(x["pin"].values()))} + sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal {f(x["modal"],0)} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["dividen"],0)} = {f(x["sl"])}) = **{f(x["ek"])}**. Selisih = {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

w('## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
ku = {}
for r_ in csv.DictReader(open(OUT + '/kunci.csv')): ku.setdefault(r_['pos'], {})[r_['periode']] = r_['nilai']
lab = {r_['id']: r_['label_id'] for r_ in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))}
tb(['Pos', 'Label'] + T, [[k_, lab.get(k_, 'saldo akun TB')] + [f(int(val[t]), 0) for t in T] for k_, val in ku.items()])
w('## 7. Pemeriksaan sendiri')
w()
pr = periksa()
w(f'- {len(pr)} identitas diperiksa dengan pecahan penuh; yang tidak nol: {sum(1 for _,_,val in pr if val != 0)}.')
w('- Pembuka: `tb_awal.csv` berjumlah nol, tiap akunnya sama dengan jumlah baris `saldo_awal.csv` yang bersesuaian, neraca pembuka seimbang.')
w('- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = metode langsung; mutasi bahan, barang jadi (kg dan Rp), produk ikutan, dan liabilitas sewa menutup.')
w('- Neraca massa tiap produk dan tahap (masuk = keluar bagus + produk ikutan + susut, susut tidak negatif); keluar tahap = masuk tahap berikut.')
w('- Kredit produk ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan biaya SDM langsung habis teralokasi.')
w('- Shift tambahan: ' + '; '.join(f'{t} {CAP[t]["shift"][S_KER]}' for t in T) + ' (tahap pembersihan dan pengeringan). Faktor serap: ' + '; '.join(f'{t} {n(CAP[t]["fs"])}' for t in T) + '.')
w()
w('## 8. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)')
w()
w('BIAYA_DISERAP = − (upah langsung K-33 + energi proses K-28 + overhead per produk K-32 dan K-29a), semua produk, dasar produksi bulan itu, kumulatif sejak Januari tanpa saldo pembuka. '
  'Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, dan saldo barang dalam proses.')
w()
for t in T:
    k_t = {q: sum(KONV[t][p][q] for p in P) for q in ('upah', 'energi', 'alok', 'gerak')}
    w(f'**{t}**')
    w()
    tb(['Produk', 'Upah langsung', 'Energi proses', 'Alokasi pool', 'Mengikuti kegiatan', 'Biaya konversi'],
       [[p] + [f(KONV[t][p][q]) for q in ('upah', 'energi', 'alok', 'gerak')] + [f(sum(KONV[t][p].values()))] for p in P]
       + [['Jumlah'] + [f(k_t[q]) for q in ('upah', 'energi', 'alok', 'gerak')] + [f(sum(k_t.values()))]])
    c_ = CO[t]['_']
    w(f'Pemeriksaan silang: SDM LANGSUNG {f(SD[t]["LANGSUNG"]["tot"])} + sepuluh pool bagian dasar {f(sum(c_["pool"].values()))} + bagian mengikuti kegiatan {f(c_["gerak_tot"])} '
      f'+ energi {f(R[t]["energi"])} − kapasitas menganggur {f(c_["idle"])} = {f(sum(k_t.values()))}. Saldo kumulatif BIAYA_DISERAP = **{f(DISERAP[t])}**.')
    w()
w('Hubungan kontrol TB (pecahan penuh, tepat nol): (1) jumlah semua akun neraca termasuk SALDO_LABA = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif + saldo IDLE.')
w()
tb(['Bulan', 'Jumlah akun laba rugi', '− laba bersih kumulatif', 'Saldo IDLE', 'Selisih'],
   [[t, f(s_), f(-LRK[t]['_lb_kum']), f(LRK[t]['IDLE']), f(s_ + LRK[t]['_lb_kum'] - LRK[t]['IDLE'])]
    for t in T for s_ in [sum(v_ for k_, v_ in LRK[t].items() if k_ != '_lb_kum')]])
w('Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
