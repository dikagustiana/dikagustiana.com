# Membangkitkan KUNCI.md PRD-02 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd02/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def jt(x): return f(x, 0)

w('# KUNCI PRD-02: skenario rekaan pabrik makanan beku berbasis rendemen (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-02, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), serta pola hitung lapis umum PRD-01. '
  'Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan; bisnisnya tidak nyata.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Hitungan pendamping: `/home/claude/skenario_prd02/kunci/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik makanan beku rekaan mengolah protein beku (daging dan ikan) menjadi tiga produk: **daging olahan beku** (pak 500 g), **ikan olahan beku** (pak 400 g), '
  'dan **siap saji beku** (pak 1.000 g). Bahan beku dicairkan (**thawing**, ada drip loss), digiling (**penggilingan**, menghasilkan trimming dan potongan yang laku dijual), '
  'dibentuk (**pembentukan**, sebagian reject bentuk kembali ke adonan sebagai rework), dimasak (**pemasakan**, gas; siap saji juga uap), dibekukan (**pembekuan**, freezer listrik), '
  'lalu dikemas di ruang berpendingin (**pengemasan**; sebagian keluaran dijual sebagai produk turun kelas). Pekerja harian per jam di thawing, penggilingan, pembekuan; '
  'pekerja bulanan di pembentukan dan pemasakan; borongan per kg di pengemasan.')
w()
w('Empat kanal: **ritel modern** (potongan 8%, klaim 1%, retur 1,5%, bayar 45 hari, listing Rp18 jt per bulan), **horeka dan institusi** (potongan 3%, 30 hari), '
  '**distributor beku** (potongan 10%, komisi 2%, 21 hari; siap saji beku tidak dijual di kanal ini), dan **daring** (potongan 5%, retur 1%, komisi 6%, 7 hari). '
  'Volume Februari turun (bulan pendek), Maret naik tajam. Akibatnya Januari berjalan sedikit di bawah kapasitas normal (ada beban kapasitas menganggur), '
  'sedangkan Maret tahap pemasakan kekurangan jam dan membuka satu shift tambahan. Harga protein naik di Maret; harga trimming naik di Maret. '
  'Upah naik 5% di Januari; inflasi 0,5% per bulan. Freezer spiral baru dibeli Januari dan Februari, siap pakai Februari. Gudang beku disewa mulai Februari (PSAK 116). '
  'Kendaraan berpendingin dijual Maret dengan rugi. THR dibayar Maret, dividen Rp200 jt di Maret. Rekening koran lunas di Januari dan ditarik lagi di Maret. '
  'PPN Februari lebih bayar dan utang PPh Februari negatif (keduanya bertanda di liabilitas modal kerja).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], jt(LIBUR[t]), jt(DAYS[t] - LIBUR[t]), n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong; tanpa valas.')
w()
w('### Penjualan (K-10..K-16)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (kg)', 'Harga per kg', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(jt(v) for v in VOL[(p, c)]), jt(HARGA[(p, c)][T[0]]), pc(DISKON[(p, c)]), pc(KLAIM[(p, c)]), pc(RETUR[(p, c)])]
    for p in P for c in C if any(VOL[(p, c)])])
w('Ongkos kirim per kg: ' + ', '.join(f'{c} {jt(KIRIM[c])}' for c in C) + '. Komisi: ' + ', '.join(f'{c} {pc(KOMISI[c])}' for c in C if KOMISI[c]) +
  f'. Promosi dasar Rp{jt(PROMOSI)} × indeks inflasi. Listing ritel modern Rp18 jt per bulan. Porsi kena PPN 100% semua kanal. '
  'Hari piutang: ' + ', '.join(f'{c} {jt(DSO[c])}' for c in C) + '. Cadangan kerugian: ' + ', '.join(f'{c} {pc(CKPN_PCT[c])}' for c in C) + '.')
w()
w('### Produk ikutan (K-15, K-23a, K-23b)')
tb(['Produk ikutan', 'Tahap', 'Koefisien (porsi kg masuk tahap) ' + ' / '.join(P), 'Harga Jan / Feb / Mar', 'Biaya olah dan jual', 'Hari stok', 'Stok awal (kg)', 'Saldo awal'],
   [[b, TAHAP_IKUTAN[b], ' / '.join(pc(KOEF[(b, p)]) for p in P), ' / '.join(jt(H_IKUTAN[b][t]) for t in T), pc(OLAH_IKUTAN[b]), jt(DIO_IKUTAN[b]),
     jt(O['iku'][b]), jt(O['ikv'][b])] for b in B])
w('### Kapasitas dan shift (K-20, K-22, K-22a)')
tb(['Tahap', 'Lini', 'Shift dasar', 'Jam per shift', 'Henti', 'Shift cadangan', 'Biaya per shift tambahan (dasar)', 'Basis upah', 'Tarif borongan'],
   [[s, jt(LINI[s]), jt(SHIFT[s]), jt(JAMSHIFT[s]), pc(HENTI[s]), jt(SHIFT_CAD[s]) if SHIFT_CAD[s] else 'kosong',
     jt(BIAYA_SHIFT_DASAR[s]) if BIAYA_SHIFT_DASAR[s] else 'kosong', BASIS[s], jt(TARIF_BORONG[s]) if TARIF_BORONG[s] else '-'] for s in S])
w(f'Kapasitas normal {pc(KAPN)}. Tarif jam harian Rp{jt(TARIF_JAM)} per jam orang (dasar Des 2026, × indeks upah).')
w()
RLAB = {'thawing': lambda p: f'1 − drip {n(1-REND[p]["thawing"])}', 'penggilingan': lambda p: 'rendemen giling', 'pembentukan': lambda p: 'rendemen bentuk',
        'pemasakan': lambda p: f'1 − susut masak {n(1-REND[p]["pemasakan"])}', 'pembekuan': lambda p: 'rendemen beku',
        'pengemasan': lambda p: f'1 − reject {n(1-REND[p]["pengemasan"])}'}
tb(['Produk', 'Tahap', 'Rendemen tahap', 'Jam mesin per kg masuk', 'Jam orang per kg masuk'],
   [[p, s, f'{RLAB[s](p)} = {n(REND[p][s])}', n(JM[(p, s)]), n(JO[(p, s)])] for p in P for s in S])
tb(['Produk', 'Hari stok jadi', 'Kedaluwarsa', 'Hari WIP', 'Luas (m²)', 'Berat per pak (g)', 'Stok jadi awal (kg)', 'Saldo jadi awal', 'WIP awal'],
   [[p, jt(DIOJ[p]), pc(HAPUS_PCT[p]), jt(HARI_WIP[p]), jt(LUAS[p]), jt(BERAT[p]), jt(O['fgu'][p]), jt(O['fg'][p]), jt(O['wip'][p])] for p in P])
w('### Bahan dan energi (K-24..K-28)')
tb(['Produk', 'Protein per kg masuk thawing', 'Rework bentuk', 'Pengisi dan bumbu per kg jadi', 'Minyak per kg jadi', 'Kemasan primer per kg jadi', 'Karton per kg jadi'],
   [[p, n(RESEP_PROTEIN[p]), pc(REWORK[p]), n(RESEP_KELUAR[(p, M[1])]), n(RESEP_KELUAR[(p, M[2])]),
     f'{n(g("L3.PRD02.KEMASAN_PAK", p=p))} ÷ ({jt(BERAT[p])} ÷ 1.000) = {n(RESEP_KELUAR[(p, M[3])])}',
     f'{n(g("L3.PRD02.KARTON_PAK", p=p), 12)} ÷ ({jt(BERAT[p])} ÷ 1.000) = {n(RESEP_KELUAR[(p, M[4])], 12)}'] for p in P])
tb(['Bahan', 'Harga Jan / Feb / Mar (setelah glazing)', 'Penyimpangan takaran', 'Hari stok', 'Stok awal', 'Saldo awal'],
   [[m, ' / '.join(f(harga_bahan(m, t), 4) for t in T), pc(SELISIH[m]), jt(DIOB[m]), jt(O['stok'][m]), jt(O['bahan'][m])] for m in M])
w(f'Harga protein per kg netto: ' + ' / '.join(jt(g('L3.PRD02.HARGA_PROTEIN', t)) for t in T) + f'; glazing {pc(GLAZING)}; harga per kg protein bersih = harga netto ÷ (1 − {n(GLAZING)}).')
w()
tb(['Produk', 'Tahap', 'Energi', 'Pemakaian per kg masuk'], [[p, s, j, n(q)] for (p, s, j), q in EN_UNIT.items()])
w('Harga energi dasar Des 2026 (× indeks inflasi): ' + ', '.join(f'{j} Rp{jt(HENERGI[j])}' for j in J) + '.')
w()
w('### Overhead pabrik (K-29..K-32)')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'kg barang jadi', 'asuransi pabrik': 'jam mesin'}
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[gg, jt(POOL_DASAR[gg]) if gg in POOL_DASAR else 'dihitung', jt(POOL_TARIF[gg]) if gg in POOL_TARIF else '-',
     pc(POOL_VAR[gg]) if POOL_VAR[gg] else 'kosong', bas[gg]] for gg in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, jt(HC[k]), jt(GP[k]), jt(TJ[k]), pc(LEMBUR[k]), jt(O['thr'][k]), jt(O['gaji'][k]), jt(O['bpjs'][k])] for k in K])
w(f'Faktor THR dan bonus 1 untuk semua kelompok; THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). '
  f'Hari gaji belum dibayar {jt(HBG)}, hari BPJS belum disetor {jt(HBB)}, hari akrual {jt(HAKR)}. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt dibayar Februari.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar (departemen keuangan dan umum): ' + ', '.join(f'{k_.lower()} Rp{jt(v)}' for k_, v in GA.items() if v) + ' (× indeks inflasi).')
for a in A:
    d0 = AS[a]
    w(f'- Aset **{a}**: tujuan {d0["tuj"]}, umur {jt(d0["umur"])} bulan, nilai sisa {jt(d0["sisa"])}' +
      (f', perolehan {d0["tgl"]}, harga {jt(d0["h0"])}, akumulasi {jt(d0["ak0"])}' if d0['tgl'] else
       ', capex ' + ', '.join(f'{t} {jt(v)}' for t, v in d0['capex'].items() if v) + f', siap pakai {d0["siap"]}') +
      (f'. Dilepas {d0["lepas"]} dengan hasil {jt(sum(d0["hasil"].values()))}' if d0['lepas'] else '') + '.')
w(f'- Sewa {SEWA}: tujuan {SEWA_TUJ}, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp{jt(SEWA_BAYAR_TETAP)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun.')
w(f'- Biaya dibayar di muka: saldo awal {jt(O["prepaid"])} (sisa masa kosong, jadi {SISA_MASA_AWAL} bulan), pembayaran Rp24 jt di Januari, masa manfaat {MASA_MANFAAT} bulan.')
w(f'- {KI} (berjangka): saldo awal {jt(O["pinjaman"][KI])}, bunga {pc(BUNGA[KI])}, angsuran Rp25 jt per bulan. {RK} (revolver): saldo awal {jt(O["pinjaman"][RK])}, '
  f'bunga {pc(BUNGA[RK])}, plafon {jt(PLAFON)}. Kas minimum {jt(KAS_MIN)}.')
w('- PPN 11%; porsi PPN masukan 90%. PPh 22%; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp30 jt per bulan. Pendapatan bunga Rp500 rb per bulan; pendapatan lain-lain Rp2 jt di Februari. Dividen Rp200 jt di Maret.')
w()
w('### Saldo pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)')
tb(['Pos', 'Nilai'], [
    ['Kas', jt(O['kas'])], ['Piutang usaha', jt(sum(O['piutang'].values()))], ['Cadangan kerugian piutang', '(' + jt(sum(O['ckpn'].values())) + ')'],
    ['Persediaan bahan', jt(sum(O['bahan'].values()))], ['Barang dalam proses', jt(sum(O['wip'].values()))], ['Barang jadi', jt(sum(O['fg'].values()))],
    ['Persediaan produk ikutan', jt(sum(O['ikv'].values()))], ['Biaya dibayar di muka', jt(O['prepaid'])],
    ['Aset tetap neto', jt(OPEN['fa'])], ['**Jumlah aset**', '**' + jt(OPEN['aset']) + '**'],
    ['Utang usaha bahan', jt(O['utang_bahan'])], ['Utang lain-lain', jt(O['utang_lain'])], ['Akrual', jt(O['akrual'])],
    ['Utang THR', jt(sum(O['thr'].values()))], ['Utang gaji', jt(sum(O['gaji'].values()))], ['Utang BPJS', jt(sum(O['bpjs'].values()))],
    ['Liabilitas imbalan kerja', jt(O['imbalan'])], ['Saldo PPN kurang bayar', jt(O['ppn'])], ['Pinjaman bank', jt(sum(O['pinjaman'].values()))],
    ['**Jumlah liabilitas**', '**' + jt(OPEN['liab']) + '**'], ['Modal disetor', jt(O['modal'])], ['Saldo laba', jt(O['saldo_laba'])]])
w(f'Aset modal kerja pembuka {jt(OPEN["mka"])}; liabilitas modal kerja pembuka {jt(OPEN["mkl"])}. Aset − liabilitas − ekuitas = {jt(OPEN["aset"]-OPEN["liab"]-OPEN["ek"])}.')
w()

for num_, t in enumerate(T):
    i = num_; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = num_ + 3
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari)')
    w()
    w(f'### {sec}.1 Rencana barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r = PR[t][p]
        w(f'- **{p}**: jual {jt(r["jual"])}; target stok = jual bulan {"itu sendiri (K-03)" if i == len(T)-1 else "berikut"} {jt(r["nxt"])} × {jt(DIOJ[p])} ÷ {D} = {f(r["target"],4)}; '
          f'dihapus = {f(r["awal"],4)} × {n(HAPUS_PCT[p])} = {f(r["hapus"],4)}; '
          f'produksi = {jt(r["jual"])} + {f(r["target"],4)} + {f(r["hapus"],4)} − {f(r["awal"],4)} = **{f(r["prod"],4)}**; stok akhir = **{f(r["akhir"],4)}**.')
    w()
    rows = []
    for p in P:
        r = PR[t][p]
        for s in S:
            ik = sum(r['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
            rows.append([p, s, f'{f(r["uout"][s],4)} ÷ {n(REND[p][s])} = **{f(r["uin"][s],4)}**', f(r['uout'][s], 4), f(ik, 4), f(r['susut'][s], 4)])
    tb(['Produk', 'Tahap', 'Kg masuk = keluar ÷ rendemen', 'Keluar bagus', 'Produk ikutan', 'Susut tak terpakai'], rows)
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    rows = []
    for s in S:
        rows.append([s, f'{jt(cap["hk"])} × {jt(JAMSHIFT[s])} × {jt(LINI[s])} × {n(1-HENTI[s])} = {f(cap["jps"][s],2)}',
                     f'{jt(SHIFT[s])} × {f(cap["jps"][s],2)} = {f(cap["avail"][s],2)}',
                     ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(JM[(p,s)])}' for p in P) + f' = **{f(cap["jm_s"][s],4)}**',
                     n(cap['util'][s]), f(cap['kurang'][s], 4),
                     (f'min({jt(SHIFT_CAD[s])}; bulat ke atas {n(cap["kurang"][s]/cap["jps"][s])}) = **{cap["shift"][s]}**' if SHIFT_CAD[s] else '0 (cadangan kosong)'),
                     (f'{cap["shift"][s]} × {jt(BIAYA_SHIFT_DASAR[s])} × {n(U)} = {f(cap["biaya_shift"][s])}' if SHIFT_CAD[s] else '0')])
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin dibutuhkan', 'Utilisasi', 'Kekurangan jam', 'Shift dibuka', 'Biaya shift'], rows)
    w(f'Utilisasi penentu = **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**.')
    w()
    tb(['Produk', 'Jam mesin (enam tahap)', 'Jam orang (enam tahap)'],
       [[p, ' + '.join(f(PR[t][p]['uin'][s] * JM[(p, s)], 4) for s in S) + f' = **{f(cap["jm_p"][p],4)}**',
         ' + '.join(f(PR[t][p]['uin'][s] * JO[(p, s)], 4) for s in S) + f' = **{f(cap["jo_p"][p],4)}**'] for p in P]
       + [['Jumlah', f(cap['jm_tot'], 4), f(cap['jo_tot'], 4)]])
    w('Jam orang per tahap: ' + '; '.join(f'{s} {f(cap["jo_s"][s],4)}' for s in S) + '.')
    w()
    w(f'### {sec}.3 Produk ikutan (K-23a, K-23b, K-15)')
    for b in B:
        k = IK[t][b]; sb = TAHAP_IKUTAN[b]
        w(f'- **{b}** (kg masuk {sb}): terbentuk = ' + ' + '.join(f'{f(PR[t][p]["uin"][sb],2)} × {n(KOEF[(b,p)])}' for p in P) + f' = **{f(k["bentuk"],4)}** kg; '
          f'NRV = {jt(k["harga"])} × (1 − {n(OLAH_IKUTAN[b])}) = {f(k["nrv"],2)}; nilai masuk = {f(k["bentuk"],4)} × {f(k["nrv"],2)} = {f(k["masuk"])}. '
          f'Target stok = terbentuk bulan {"itu sendiri (K-03)" if i == len(T)-1 else "berikut"} {f(k["bentuk_n"],4)} × {jt(DIO_IKUTAN[b])} ÷ {D} = {f(k["target"],4)}; '
          f'terjual = max(0; {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)}) = **{f(k["ju"],4)}** kg; '
          f'rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],6)}; '
          f'beban pokok ikutan = **{f(k["hpp"])}**; saldo akhir = {f(k["eu"],4)} kg, **{f(k["ev"])}**. '
          f'Penjualan = {f(k["ju"],4)} × {jt(k["harga"])} = **{f(k["pdpt"])}**; beban olah dan jual = × {n(OLAH_IKUTAN[b])} = **{f(k["olah"])}**.')
    for p in P:
        w(f'- Kredit produk ikutan **{p}** = ' + ' + '.join(f'{f(PR[t][p]["ik"][b],4)} × {f(IK[t][b]["nrv"],2)}' for b in B) + f' = **{f(KREDIT[t][p])}**.')
    w(f'- Jumlah kredit {f(sum(KREDIT[t].values()))} = jumlah nilai masuk persediaan ikutan {f(sum(IK[t][b]["masuk"] for b in B))}.')
    w()
    w(f'### {sec}.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)')
    for p in P:
        r = PR[t][p]; m0 = r['uin'][S[0]]
        w(f'- Pemakaian **{p}**: protein = {f(m0,2)} × {n(RESEP_PROTEIN[p])} × (1 − {n(REWORK[p])}) × {n(1+SELISIH[M[0]])} = {f(USE[t][(p,M[0])],4)}; '
          + '; '.join(f'{m} = {f(r["prod"],2)} × {n(RESEP_KELUAR[(p,m)], 9)} × {n(1+SELISIH[m])} = {f(USE[t][(p,m)],4)}' for m in M[1:]) + '.')
    w()
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, f(h['use'], 4), f'{f(h["use_n"],4)} × {jt(DIOB[m])} ÷ {D} = {f(h["target"],4)}', f(h['sq'], 4),
                     f'{f(h["use"],4)} + {f(h["target"],4)} − {f(h["sq"],4)} = {f(h["beli"],4)}', f(h['h'], 4), f'**{f(h["beli_rp"])}**',
                     f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({f(h["sq"],4)} + {f(h["beli"],4)}) = {f(h["avg"],6)}', f(h['use_rp']), f'**{f(h["ev"])}**'])
    tb(['Bahan', 'Pemakaian', 'Target stok akhir', 'Stok awal', 'Pembelian (satuan)', 'Harga', 'Pembelian (Rp)', 'Rata-rata', 'Pemakaian (Rp)', 'Saldo akhir'], rows)
    w(f'Jumlah pembelian bahan = **{f(x["beli_b"])}**.')
    w()
    w(f'### {sec}.5 Energi proses (K-28), indeks inflasi {n(I,9)}')
    for p in P:
        e = CO[t][p]['en']
        w(f'- **{p}**: ' + ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(EN_UNIT[(p,s,j)])} × {jt(HENERGI[j])} × {n(I,9)} [{j}, {s}] = {f(v)}' for (s, j), v in e['rinci'].items())
          + f'; jumlah **{f(e["tot"])}**.')
    w(f'- Jumlah energi proses = {f(x["energi"])}.')
    w()
    w(f'### {sec}.6 SDM per kelompok (K-51..K-58), indeks upah {n(U)}')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM ({" + ".join(f(cap["jo_s"][s],4) for s in S if BASIS[s]=="JAM")}) × {jt(TARIF_JAM)} × {n(U)} = {f(Lg["harian"])}; '
      f'borongan = kg keluar pengemasan {f(sum(PR[t][p]["uout"]["pengemasan"] for p in P),4)} × {jt(TARIF_BORONG["pengemasan"])} × {n(U)} = {f(Lg["borong"])}; '
      f'biaya shift tambahan = {f(Lg["shiftb"])}; jumlah **{f(Lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah per orang', 'Gaji bulanan', 'Upah harian, borongan, shift', 'THR', 'Bonus', 'BPJS (5 program)', 'Biaya SDM', 'Utang gaji akhir', 'Utang BPJS akhir', 'Utang THR akhir', 'THR dibayar', 'Utang bonus akhir'],
       [[k, jt(SD[t][k]['dasar']), f'{jt(HC[k])} × {jt(SD[t][k]["dasar"])} × {n(1+LEMBUR[k])} = {jt(SD[t][k]["gaji"])}', f(SD[t][k]['upah_hb']),
         f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']), f'**{f(SD[t][k]["tot"])}**', f(SD[t][k]['ug']), f(SD[t][k]['ub']),
         f(SD[t][k]['thr_ak']), f(SD[t][k]['thr_bayar']), f(SD[t][k]['bon_ak'])] for k in K])
    w(f'THR dan bonus bulanan = orang × dasar upah ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). '
      f'Utang gaji = (gaji bulanan + upah harian, borongan, shift) × {jt(HBG)} ÷ {D}; utang BPJS = BPJS × {jt(HBB)} ÷ {D}.')
    w()
    w(f'### {sec}.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah dari AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a, jt(FA[t][a]['h_awal']), jt(FA[t][a]['capex']), jt(FA[t][a]['pindah']), f(FA[t][a]['peny']), jt(FA[t][a]['h']), f(FA[t][a]['ak']),
         jt(FA[t][a]['adp']), f(FA[t][a]['laba'])] for a in A])
    w('Penyusutan = (harga − nilai sisa) ÷ umur. ' + ''.join(f'{a} dilepas: laba = {jt(FA[t][a]["hasil"])} − ({jt(FA[t][a]["lepas_h"])} − {f(FA[t][a]["lepas_ak"])}) = {f(FA[t][a]["laba"])}. ' for a in A if AS[a]['lepas'] == t))
    ls = LS[t]
    w(f'Sewa: liabilitas awal {f(ls["liab_awal"])}; penambahan {f(ls["tambah"])}' + (f' (nilai kini anuitas di muka {SEWA_MASA} × {jt(SEWA_BAYAR_TETAP)}, 1% per bulan)' if ls['tambah'] else '')
      + f'; bunga {f(ls["bunga"])}; pembayaran {jt(ls["bayar"])}; liabilitas akhir **{f(ls["liab"])}**; penyusutan hak guna {f(ls["peny"])}; aset hak guna akhir **{f(ls["rou"])}**; porsi pokok {f(ls["pokok"])}.')
    pp = PP[t]
    w(f'Biaya dibayar di muka: awal {f(pp["awal"])} + bayar {jt(pp["bayar"])} − amortisasi ({f(pp["am_awal"])} saldo pembuka + {f(pp["amort"]-pp["am_awal"])} pembayaran 2027) = **{f(pp["akhir"])}**.')
    w()
    w(f'### {sec}.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)')
    rows = []
    for gg in G:
        rows.append([gg, f(c_['pool'][gg]), pc(POOL_VAR[gg]), f(c_['var'][gg]), f(c_['tet'][gg]), f(c_['serap'][gg]), f(c_['tet'][gg] - c_['serap'][gg])]
                    + [f(CO[t][p]['alok'][gg]) for p in P])
    rows.append(['**Jumlah**', f(sum(c_['pool'].values())), '', f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
                + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P])
    tb(['Pool (bagian dasar)', 'Nilai', 'Porsi variabel', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f'Penyusutan pabrik = aset tetap PABRIK {f(sum(FA[t][a]["peny"] for a in A if AS[a]["tuj"]=="PABRIK"))} + hak guna {f(LS[t]["peny"])}. Pool 4 sampai 10 = dasar × {n(I,9)}. '
      'Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.')
    w('Basis: ' + '; '.join(f'{nm} ' + ' / '.join(f(c_['basis'][gg][p], 4) for p in P) for nm, gg in [('jam orang', 'staf pabrik'), ('jam mesin', 'listrik pabrik'), ('luas', 'pemeliharaan bangunan'), ('kg barang jadi', 'mutu dan sanitasi')]) + f' ({" / ".join(P)}).')
    w()
    w(f'Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f'{gg} = {jt(POOL_TARIF[gg])} × {f(cap["jm_tot"],4)} × {n(I,9)} = **{f(c_["gerak"][gg])}**' for gg in POOL_TARIF)
      + f'; jumlah {f(c_["gerak_tot"])}. Per produk menurut jam mesin: ' + '; '.join(f'{p} = **{f(CO[t][p]["ovh_gerak"])}**' for p in P) + '.')
    w(f'Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **{f(x["pool_tunai"])}**.')
    w()
    w(f'### {sec}.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r = PR[t][p]
        w(f'- **{p}**: bahan = ' + ' + '.join(f'{f(USE[t][(p,m)],4)} × {f(BH[t][m]["avg"],6)}' for m in M) + f' = {f(c["bahan"])}; '
          f'upah langsung = {f(Lg["tot"])} × {f(cap["jo_p"][p],4)} ÷ {f(cap["jo_tot"],4)} = {f(c["upah"])}; energi {f(c["en"]["tot"])}; '
          f'overhead = alokasi {f(c["ovh_alok"])} + mengikuti kegiatan {f(c["ovh_gerak"])} = {f(c["ovh"])}; kredit produk ikutan ({f(c["kredit"])}). '
          f'Biaya produksi = **{f(c["biaya"])}**. WIP akhir = {f(c["biaya"])} × {jt(HARI_WIP[p])} ÷ {D} = **{f(c["wip1"])}**; '
          f'biaya selesai = {f(c["biaya"])} + {f(c["wip0"])} − {f(c["wip1"])} = {f(c["sel"])}; '
          f'biaya per kg = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(r["awal"],4)} + {f(r["prod"],4)}) = {f(c["cpp"],6)}; '
          f'beban pokok = {jt(r["jual"])} × {f(c["cpp"],6)} = **{f(c["hpp"])}**; penghapusan = {f(r["hapus"],4)} × {f(c["cpp"],6)} = **{f(c["afk"])}**; '
          f'saldo barang jadi akhir = **{f(c["fg1"])}**. Biaya per pak = {f(c["cpp"],6)} × {jt(BERAT[p])} ÷ 1.000 = {f(c["cpp"]*BERAT[p]/1000,4)}.')
    w(f'- Beban pokok penjualan (K-37) = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + penghapusan {f(x["afk"])} + produk ikutan {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.10 Pendapatan (K-10..K-16)')
    tb(['Produk', 'Kanal', 'Kotor = volume × harga', 'Potongan', 'Klaim', 'Retur = % × (kotor − potongan)', 'Neto'],
       [[p, c, f'{jt(v["v"])} × {jt(v["h"])} = {jt(v["kot"])}', f(v['pot']), f(v['kl']), f(v['ret']), f'**{f(v["neto"])}**'] for (p, c), v in x['rev'].items() if v['v']])
    w('Neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + f'. Penjualan produk ikutan {f(x["pd_ik"])}. **Pendapatan bersih = {f(x["pend"])}**.')
    w('Harga bersih per pak (memo K-111) = neto produk ÷ volume jual × berat ÷ 1.000: ' + '; '.join(f'{p} {f(x["hbersih"][p],4)} × {jt(BERAT[p])} ÷ 1.000 = {f(x["hbersih"][p]*BERAT[p]/1000,4)}' for p in P) + '.')
    w()
    w(f'### {sec}.11 Beban penjualan (K-40..K-44, K-90, K-15)')
    w(f'- Pengiriman = ' + ' + '.join(f'{jt(x["vol_c"][c])} × {jt(KIRIM[c])}' for c in C) + f' = {f(x["kirim"])}.')
    w(f'- Komisi = ' + ' + '.join(f'{f(x["neto_c"][c])} × {n(KOMISI[c])}' for c in C if KOMISI[c]) + f' = {f(x["komisi"])}. Promosi = {jt(PROMOSI)} × {n(I,9)} = {f(x["promosi"])}. Listing = {jt(x["listing"])}.')
    w('- Piutang akhir: ' + '; '.join(f'{c} = {f(x["neto_c"][c])} × 1,11 × {jt(DSO[c])} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + '. Cadangan: ' + '; '.join(f'{c} × {n(CKPN_PCT[c])} = {f(x["ckpn"][c])}' for c in C)
      + f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}.')
    w(f'- Biaya SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; beban olah dan jual produk ikutan {f(x["olah_ik"])}.')
    w(f'- **Beban penjualan = {f(x["bj"])}**.')
    w()
    w(f'### {sec}.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)')
    w(f'- Beban umum tunai = {jt(sum(GA.values()))} × {n(I,9)} = {f(x["ga_tot"])}; SDM UMUM {f(SD[t]["UMUM"]["tot"])}; penyusutan UMUM {f(x["peny_umum"])}; imbalan kerja {jt(IMBAL[t])}; amortisasi dibayar di muka {f(PP[t]["amort"])}. **Beban umum = {f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {jt(LAIN_LAIN[t])} = **{f(x["lain"])}**.')
    w(f'- Laba usaha = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**. Penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**.')
    w(f'- Bunga {KI} = {jt(x["ki0"])} × 12% ÷ 12 = {f(x["bunga_ki"])}; bunga {RK} = {f(x["rk0"])} × 15% ÷ 12 = {f(x["bunga_rk"])}; bunga sewa {f(LS[t]["bunga"])}; pendapatan bunga {jt(PDPT_BUNGA[t])}. Beban keuangan bersih = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak = **{f(x["lsp"])}**. Penghasilan kena pajak kumulatif = {f(x["pkp"])}; PPh tahun berjalan = max(0; ·) × 22% = **{f(x["pph_ytd"])}**; beban pajak kini bulan ini = **{f(x["pph"])}**. Pajak tangguhan 0.')
    w(f'- Laba bersih = {f(x["lsp"])} − {f(x["pph"])} = **{f(x["lb"])}**. Utang PPh (bertanda) = {f(x["pph_awal"])} + {f(x["pph"])} − {jt(PPH25[t])} = **{f(x["pph_akhir"])}**.')
    w()
    w(f'### {sec}.13 PPN (K-80..K-82)')
    w(f'- PPN keluaran = ({f(sum(x["neto_c"].values()))} + {f(x["pd_ik"])}) × 0,11 = **{f(x["ppn_k"])}**.')
    w(f'- Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} + pengiriman {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {jt(x["listing"])} + olah ikutan {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**.')
    w(f'- PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {jt(x["capex"])}) × 0,11 × 0,9 = **{f(x["ppn_m"])}**.')
    w(f'- Setoran = saldo kurang bayar bulan lalu (bila positif) = {f(x["setor"])}. Saldo PPN (bertanda) = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {sec}.14 Modal kerja (K-90..K-96)')
    w(f'- Utang usaha bahan = {f(x["beli_b"])} × 1,099 × {jt(DPO_B)} ÷ {D} = {f(x["ub"])}. Utang lain-lain = {f(x["dasar_lain"])} × 1,099 × {jt(DPO_L)} ÷ {D} = {f(x["ul"])}.')
    w(f'- Akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {jt(HAKR)} ÷ {D} = {f(x["akr"])}. Liabilitas imbalan kerja = {jt(x["imb0"])} + {jt(IMBAL[t])} − {jt(PESANGON[t])} = {jt(x["imb"])}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + barang jadi {f(x["pers_j"])} + produk ikutan {f(x["pers_i"])} = {f(x["pers_b"]+x["pers_w"]+x["pers_j"]+x["pers_i"])}.')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan + dibayar di muka {f(x["prepaid"])} = **{f(x["mka"])}** (PPN dan PPh lebih bayar tidak di sini).')
    w(f'- Liabilitas modal kerja = {f(x["ub"])} + {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {jt(x["imb"])} + PPh bertanda {f(x["pph_akhir"])} + PPN bertanda {f(x["ppn_akhir"])} = **{f(x["mkl"])}**.')
    w()
    w(f'### {sec}.15 Arus kas dan rekening koran (K-103, K-71)')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset modal kerja ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas modal kerja ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = hasil pelepasan {jt(x["hasil"])} − capex {jt(x["capex"])} = **{f(x["inv"])}**.')
    w(f'- Pendanaan sebelum rekening koran = − angsuran {jt(ANGSURAN[t])} − pokok sewa {f(LS[t]["pokok"])} − dividen {jt(DIVIDEN[t])} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {jt(KAS_MIN)}; '
      + (f'kekurangan ditarik {f(x["rv"])} (sisa plafon {f(PLAFON - x["rk0"])})' if x['rv'] > 0 else f'kelebihan melunasi rekening koran {f(-x["rv"])} (saldo bulan lalu {f(x["rk0"])})')
      + f'. Pendanaan = **{f(x["fin"])}**. Arus kas bersih = **{f(x["op"]+x["inv"]+x["fin"])}**. Kas akhir = **{f(x["kas"])}**.')
    w(f'- Pemeriksaan metode langsung: kas awal + kas masuk {f(x["masuk"])} − kas keluar {f(x["keluar"])} = {f(x["kas_langsung"])} (selisih {f(x["kas"]-x["kas_langsung"])}).')
    w()
    w(f'### {sec}.16 Neraca (K-102)')
    w(f'- Jumlah aset = kas {f(x["kas"])} + aset modal kerja {f(x["mka"])} + aset tetap neto ({jt(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {jt(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**.')
    w(f'- Jumlah liabilitas = liabilitas modal kerja {f(x["mkl"])} + {KI} {jt(x["ki"])} + {RK} {f(x["rk"])} + liabilitas sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal {jt(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − dividen {jt(DIVIDEN[t])} = {f(x["sl"])}) = **{f(x["ek"])}**. Selisih aset − liabilitas − ekuitas = {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

sec = len(T) + 3
w(f'## {sec}. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
ku = {}
for r in csv.DictReader(open(OUT + '/kunci.csv')): ku.setdefault(r['pos'], {})[r['periode']] = r['nilai']
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))}
tb(['Pos', 'Label'] + T, [[k_, lab.get(k_, 'saldo akun TB')] + [jt(int(v[t])) for t in T] for k_, v in ku.items()])
w(f'## {sec+1}. Pemeriksaan sendiri')
w()
pr = periksa()
w(f'- {len(pr)} identitas diperiksa dengan pecahan penuh; yang tidak nol: {sum(1 for _,_,v in pr if v != 0)}.')
w('- `tb_awal.csv` berjumlah nol dan selaras pos per pos dengan `saldo_awal.csv`; neraca pembuka seimbang.')
w('- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung.')
w('- Neraca massa tiap produk dan tahap (masuk = keluar bagus + produk ikutan + susut, susut tidak negatif); mutasi kg dan Rp barang jadi, bahan, dan produk ikutan menutup.')
w('- Jumlah kredit produk ikutan = nilai masuk persediaan produk ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan habis teralokasi; biaya SDM langsung habis teralokasi.')
w('- Shift tambahan: ' + '; '.join(f'{t} ' + ', '.join(f'{s} {CAP[t]["shift"][s]}' for s in S if SHIFT_CAD[s]) for t in T) + '.')
w('- Faktor serap dan beban menganggur: ' + '; '.join(f'{t} {n(CAP[t]["fs"])} / {f(CO[t]["_"]["idle"])}' for t in T) + '.')
w()
w(f'## {len(T) + 5}. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)')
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
