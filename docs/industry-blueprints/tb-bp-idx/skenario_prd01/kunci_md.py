# Membangkitkan KUNCI.md PRD-01 dari hitung.py (hitung tangan penyusun): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd01/hitung.py').read().split("if __name__ == '__main__':")[0])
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

w('# KUNCI PRD-01: skenario rekaan pabrik pati dan tepung (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-01, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'serta pola format dan pola hitung lapis umum dari contoh PRD-03. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. '
  'Semua angka adalah data rekaan; bisnisnya tidak nyata.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Hitungan pendamping: `/home/claude/skenario_prd01/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik pengolahan umbi rekaan berskala kecil. Umbi segar diterima per kiriman, dipotong refaksi mutu, lalu melewati empat tahap: '
  '**persiapan bahan** (kupas dan cuci; pekerja harian dibayar per jam; menghasilkan limbah persiapan yang laku dijual), '
  '**proses utama** (parut dan ekstraksi; pekerja bulanan; menghasilkan ampas dan bungkil), **pengeringan** (pengering berbahan bakar biomassa; pekerja harian per jam), '
  'dan **kemas** (pekerja borongan per kg keluar). Dua produk: **pati** dan **tepung**, masing-masing dijual dalam dua kelas mutu. '
  'Dua kanal: **industri pengguna** (bayar 30 hari, ada klaim mutu) dan **distributor** (potongan lebih besar, bayar 15 hari, komisi 2%, listing, hanya 80% penjualan kena PPN).')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Volume jual Februari naik, Maret turun. Akibatnya tahap proses utama kekurangan jam di Februari dan membuka satu shift tambahan, '
  'sedangkan Maret berjalan di bawah kapasitas normal dan menimbulkan beban kapasitas menganggur. Harga bahan baku utama naik mulai Februari; harga ampas naik di Maret. '
  'Upah naik 5% mulai Januari; inflasi 0,5% per bulan. Pengering baru dibeli Januari dan Februari, siap pakai Februari. Gudang barang jadi disewa mulai Februari (PSAK 116). '
  'Kendaraan distribusi dijual Maret. THR dibayar Maret. Kas lebih di Januari dan Februari melunasi rekening koran; dividen di Maret membuat rekening koran ditarik lagi. '
  'Semua input skenario (L1.17) kosong, tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Inflasi 0,5% per bulan; kenaikan upah 5% diisi di Januari.')
w()
w('### Penjualan (K-10..K-16)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (kg)', 'Harga kelas atas', 'Harga kelas bawah', 'Porsi kelas atas', 'Harga daftar (hasil)', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(f(v, 0) for v in VOL[(p, c)]), f(H_ATAS[(p, c)], 0), f(H_BAWAH[(p, c)], 0), pc(PORSI_ATAS[p]),
     f'{f(H_ATAS[(p,c)],0)} × {n(PORSI_ATAS[p])} + {f(H_BAWAH[(p,c)],0)} × {n(1-PORSI_ATAS[p])} = **{f(HDAFTAR[(p,c)],0)}**',
     pc(DISKON.get((p, c), 0)), pc(KLAIM.get((p, c), 0)), pc(RETUR.get((p, c), 0))] for p in P for c in C])
w('Ongkos kirim per kg: industri pengguna 150, distributor 250. Komisi: distributor 2% dari pendapatan neto. Promosi dasar Rp8 jt × indeks inflasi. Listing distributor Rp4 jt per bulan. '
  'Porsi kena PPN: industri pengguna 100%, distributor 80%. Hari piutang: 30 dan 15. Cadangan kerugian: 1% dan 3%.')
w()
w('### Produk ikutan (K-15, K-23a, K-23b)')
tb(['Produk ikutan', 'Terbentuk di tahap', 'Koefisien pati', 'Koefisien tepung', 'Harga jual Jan / Feb / Mar', 'Biaya olah dan jual', 'Hari stok', 'Stok awal (kg)', 'Nilai per kg awal', 'Saldo awal'],
   [[b, TAHAP_IKUTAN[b], pc((KOEF_AMPAS if b == B[0] else KOEF_LIMBAH)['pati']), pc((KOEF_AMPAS if b == B[0] else KOEF_LIMBAH)['tepung']),
     ' / '.join(f(v, 0) for v in H_IKUTAN[b]), pc(OLAH_IKUTAN[b]), DIO_IKUTAN[b], f(O['iku'][b], 0), f(O['ikc'][b], 0), f(O['ikv'][b], 0)] for b in B])
w('### Kapasitas dan shift (K-20, K-22, K-22a)')
tb(['Tahap', 'Lini', 'Shift dasar', 'Jam per shift', 'Henti', 'Shift cadangan', 'Biaya per shift tambahan (dasar)', 'Basis upah'],
   [[s, LINI[s], SHIFT[s], JAMSHIFT[s], pc(HENTI.get(s, 0)), SHIFT_CAD.get(s, 'kosong'),
     f(BIAYA_SHIFT_DASAR[s], 0) if s in BIAYA_SHIFT_DASAR else 'kosong', BASIS[s]] for s in S])
w(f'Kapasitas normal {pc(KAPN)}. Tarif jam harian Rp{f(TARIF_JAM,0)} dan tarif borongan kemas Rp{TARIF_BORONG["kemas"]} per kg keluar (dasar Des 2026, × indeks upah).')
w()
tb(['Produk', 'Tahap', 'Rendemen tahap', 'Jam mesin per kg masuk', 'Jam orang per kg masuk'],
   [[p, s, {'persiapan bahan': f'{n(REND[p][s])} (diisi)', 'proses utama': f'{n(KADAR_ZAT[p])} × (1 − {n(LOSS_STANDAR[p])}) = {n(REND[p][s])}',
             'pengeringan': f'1 − {n(SUSUT_KERING[p])} = {n(REND[p][s])}', 'kemas': f'{n(REND[p][s])} (diisi)'}[s], n(JM[(p, s)]), n(JO[(p, s)])] for p in P for s in S])
tb(['Produk', 'Hari stok jadi', 'Penghapusan', 'Hari WIP', 'Luas (m²)', 'Stok jadi awal (kg)', 'Biaya per kg awal', 'Saldo jadi awal', 'WIP awal'],
   [[p, DIOJ[p], pc(HAPUS_PCT[p]), HARI_WIP[p], LUAS[p], f(O['fgu'][p], 0), f(O['fgc'][p], 0), f(O['fg'][p], 0), f(O['wip'][p], 0)] for p in P])
w('### Bahan dan energi (K-24..K-28)')
tb(['Produk', 'Bahan baku utama per kg masuk', 'Bahan penolong per kg masuk', 'Kemasan per kg barang jadi', 'Proses ulang'],
   [[p, n(RESEP_UTAMA[p]), n(RESEP_PENOLONG[p]), n(KEMASAN_KG[p]), pc(PROSES_ULANG[p])] for p in P])
tb(['Bahan', 'Harga Jan / Feb / Mar', 'Refaksi', 'Harga efektif Jan / Feb / Mar', 'Hari stok', 'Selisih pakai', 'Stok awal', 'Harga awal', 'Saldo awal'],
   [[m, ' / '.join(f(v, 0) for v in (HARGA_KIRIMAN if m == M[0] else HARGA_LOKAL[m])), pc(REFAKSI) if m == M[0] else 'kosong',
     ' / '.join(f(harga_bahan(m, i), 4) for i in range(3)), DIOB[m], pc(SELISIH.get(m, 0)), f(O['stok'][m], 0), f(O['hrg'][m], 0), f(O['bahan'][m], 0)] for m in M])
w(f'Harga efektif bahan baku utama = harga per kg bayar ÷ (1 − {n(REFAKSI)}).')
w()
tb(['Produk', 'Listrik proses utama (kWh/kg masuk)', 'Gas proses utama (m³/kg masuk)', 'Biomassa pengeringan (kg/kg masuk)', 'Listrik kemas (kWh/kg masuk, sel lain)'],
   [[p, n(LISTRIK_KG[p]), n(GAS_KG[p]), n(BIOMASSA_KG[p]), n(LISTRIK_KEMAS[p])] for p in P])
w('Harga energi dasar Des 2026: listrik Rp1.500/kWh, gas Rp6.000/m³, biomassa Rp800/kg (× indeks inflasi).')
w()
w('### Overhead pabrik (K-29..K-32)')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'kg barang jadi', 'asuransi pabrik': 'jam mesin'}
tb(['Pool', 'Dasar per bulan', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[g, f(POOL_DASAR[g], 0) if g in POOL_DASAR else 'dihitung', f(POOL_TARIF[g], 0) if g in POOL_TARIF else ('kosong' if g in ('air dan utilitas',) else '-'),
     pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong', bas[g]] for g in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], f(GP[k], 0), f(TJ[k], 0), pc(LEMBUR.get(k, 0)), FTHR[k], FBON[k], f(O['thr'][k], 0), f(O['gaji'][k], 0), f(O['bpjs'][k], 0)] for k in K])
w('THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas upah Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). '
  'Hari gaji belum dibayar 5, hari BPJS belum disetor 10, hari akrual 5. Imbalan kerja Rp3 jt per bulan; pesangon Rp5 jt dibayar Februari. '
  'Utang THR awal = orang × (gaji pokok + tunjangan) × 9 ÷ 12 (akrual April sampai Desember 2026 pada upah lama).')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar (departemen keuangan dan umum): sewa kantor Rp6 jt, jasa profesional Rp10 jt, ATK Rp1 jt (× indeks inflasi).')
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    w(f'- Aset **{a_}**: tujuan {tuj}, umur {umur} bulan, nilai sisa {f(sisa,0)}' + (f', perolehan {tgl}, harga {f(h0,0)}, akumulasi {f(ak0,0)}.' if tgl else
      ', capex Rp100 jt (Jan) dan Rp50 jt (Feb), siap pakai 2027-02.') + (' Dilepas 2027-03 dengan hasil Rp150 jt.' if a_ in LEPAS else ''))
w(f'- Sewa {SEWA}: tujuan PABRIK, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp{f(SEWA_BAYAR,0)} per bulan di muka, diskonto 12% per tahun.')
w('- Biaya dibayar di muka: saldo awal Rp6 jt, pembayaran Rp12 jt di Januari, masa manfaat 12 bulan.')
w(f'- Kredit investasi (berjangka): saldo awal {f(O["pinjaman"]["kredit investasi"],0)}, bunga 12%, angsuran Rp10 jt per bulan. Rekening koran (revolver): saldo awal {f(O["pinjaman"]["rekening koran"],0)}, '
  f'bunga 15%, plafon {f(PLAFON,0)}. Kas minimum {f(KAS_MIN,0)}.')
w('- PPN 11%; porsi PPN masukan dapat dikreditkan 90%. PPh 22%; koreksi fiskal Rp2 jt per bulan; PPh 25 Rp5 jt per bulan. Pendapatan bunga Rp200 rb per bulan; pendapatan lain-lain Rp1 jt di Februari. Dividen Rp400 jt di Maret.')
w()
w('### Saldo pembuka 31 Des 2026')
tb(['Pos', 'Nilai'], [
    ['Kas', f(O['kas'], 0)], ['Piutang usaha (industri pengguna + distributor)', f(sum(O['piutang'].values()), 0)],
    ['Cadangan kerugian piutang', '(' + f(sum(O['ckpn'].values()), 0) + ')'], ['Persediaan bahan', f(sum(O['bahan'].values()), 0)],
    ['Barang dalam proses', f(sum(O['wip'].values()), 0)], ['Barang jadi', f(sum(O['fg'].values()), 0)],
    ['Persediaan produk ikutan', f(sum(O['ikv'].values()), 0)], ['Biaya dibayar di muka', f(O['prepaid'], 0)],
    ['Aset tetap neto', f(OPEN['fa'], 0)], ['**Jumlah aset**', '**' + f(OPEN['aset'], 0) + '**'],
    ['Utang usaha bahan', f(O['utang_bahan'], 0)], ['Utang lain-lain', f(O['utang_lain'], 0)], ['Akrual', f(O['akrual'], 0)],
    ['Utang THR', f(sum(O['thr'].values()), 0)], ['Utang gaji', f(sum(O['gaji'].values()), 0)], ['Utang BPJS', f(sum(O['bpjs'].values()), 0)],
    ['Liabilitas imbalan kerja', f(O['imbalan'], 0)], ['Utang PPN', f(O['ppn'], 0)], ['Pinjaman bank', f(sum(O['pinjaman'].values()), 0)],
    ['**Jumlah liabilitas**', '**' + f(OPEN['liab'], 0) + '**'], ['Modal disetor', f(O['modal'], 0)],
    ['Saldo laba (penyeimbang)', f(O['saldo_laba'], 0)]])
w(f'Aset modal kerja pembuka {f(OPEN["mka"],0)}; liabilitas modal kerja pembuka {f(OPEN["mkl"],0)}.')
w()

for num_, t in enumerate(T):
    i = num_; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; sec = num_ + 3
    tn = nxt_t(i)
    w(f'## {sec}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari)')
    w()
    w(f'### {sec}.1 Rencana barang jadi dan alur massa (K-23, K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual {f(r_["jual"],0)}; target stok = jual bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(r_["nxt"],0)} × {DIOJ[p]} ÷ {D} = {f(r_["target"],4)}; '
          f'dihapus = {f(r_["awal"],4)} × {n(HAPUS_PCT[p])} = {f(r_["hapus"],4)}; '
          f'produksi = {f(r_["jual"],0)} + {f(r_["target"],4)} + {f(r_["hapus"],4)} − {f(r_["awal"],4)} = **{f(r_["prod"],4)}**; stok akhir = {f(r_["akhir"],4)}.')
    w()
    rows = []
    for p in P:
        r_ = PR[t][p]
        for s in S:
            ik = sum(r_['ik'][b] for b in B if TAHAP_IKUTAN[b] == s)
            rows.append([p, s, f'{f(r_["uout"][s],4)} ÷ {n(REND[p][s])} = **{f(r_["uin"][s],4)}**', f(r_['uout'][s], 4), f(ik, 4), f(r_['susut'][s], 4)])
    tb(['Produk', 'Tahap', 'Unit masuk = keluar ÷ rendemen', 'Keluar bagus', 'Produk ikutan', 'Susut (sisa)'], rows)
    w(f'### {sec}.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)')
    rows = []
    for s in S:
        rows.append([s, f'{cap["hk"]} × {JAMSHIFT[s]} × {LINI[s]} × {n(1-HENTI.get(s,0))} = {f(cap["jps"][s],2)}',
                     f'{SHIFT[s]} × {f(cap["jps"][s],2)} = {f(cap["avail"][s],2)}',
                     ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(JM[(p,s)])}' for p in P) + f' = **{f(cap["jm_s"][s],4)}**',
                     n(cap['util'][s]), f(cap['kurang'][s], 4),
                     (f'min({SHIFT_CAD[s]}; bulat ke atas {n(cap["kurang"][s]/cap["jps"][s])}) = **{cap["shift"][s]}**' if s in SHIFT_CAD else '0 (cadangan kosong)'),
                     (f'{cap["shift"][s]} × {f(BIAYA_SHIFT_DASAR[s],0)} × {n(U)} = {f(cap["biaya_shift"][s])}' if s in SHIFT_CAD else '0')])
    tb(['Tahap', 'Jam per shift', 'Jam tersedia shift dasar', 'Jam mesin dibutuhkan', 'Utilisasi', 'Kekurangan jam', 'Shift dibuka', 'Biaya shift'], rows)
    w(f'Utilisasi penentu = **{n(cap["umax"])}**; faktor serap = min(1; {n(cap["umax"])} ÷ {n(KAPN)}) = **{n(cap["fs"])}**.')
    w()
    tb(['Produk', 'Jam mesin (semua tahap)', 'Jam orang (semua tahap)'],
       [[p, ' + '.join(f(PR[t][p]['uin'][s] * JM[(p, s)], 4) for s in S) + f' = **{f(cap["jm_p"][p],4)}**',
         ' + '.join(f(PR[t][p]['uin'][s] * JO[(p, s)], 4) for s in S) + f' = **{f(cap["jo_p"][p],4)}**'] for p in P]
       + [['Jumlah', f(cap['jm_tot'], 4), f(cap['jo_tot'], 4)]])
    w('Jam orang per tahap: ' + '; '.join(f'{s} {f(cap["jo_s"][s],4)}' for s in S) + '.')
    w()
    w(f'### {sec}.3 Produk ikutan (K-23a, K-23b, K-15)')
    for b in B:
        k = IK[t][b]; sb = TAHAP_IKUTAN[b]; ko = KOEF_AMPAS if b == B[0] else KOEF_LIMBAH
        w(f'- **{b}** (tahap {sb}): terbentuk = ' + ' + '.join(f'{f(PR[t][p]["uin"][sb],2)} × {n(ko[p])}' for p in P) + f' = **{f(k["bentuk"],4)}** kg; '
          f'NRV = {f(k["harga"],0)} × (1 − {n(OLAH_IKUTAN[b])}) = {f(k["nrv"],2)}; nilai masuk = {f(k["bentuk"],4)} × {f(k["nrv"],2)} = {f(k["masuk"])}. '
          f'Target stok = terbentuk bulan {"itu sendiri (K-03)" if i == 2 else "berikut"} {f(k["bentuk_n"],4)} × {DIO_IKUTAN[b]} ÷ {D} = {f(k["target"],4)}; '
          f'terjual = {f(k["su"],4)} + {f(k["bentuk"],4)} − {f(k["target"],4)} = **{f(k["ju"],4)}** kg; '
          f'rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({f(k["su"],4)} + {f(k["bentuk"],4)}) = {f(k["avg"],6)}; '
          f'beban pokok ikutan = {f(k["ju"],4)} × {f(k["avg"],6)} = **{f(k["hpp"])}**; saldo akhir = {f(k["eu"],4)} kg, **{f(k["ev"])}**. '
          f'Penjualan = {f(k["ju"],4)} × {f(k["harga"],0)} = **{f(k["pdpt"])}**; beban olah dan jual = × {n(OLAH_IKUTAN[b])} = {f(k["olah"])}.')
    for p in P:
        w(f'- Kredit produk ikutan **{p}** = ' + ' + '.join(f'{f(PR[t][p]["ik"][b],4)} × {f(IK[t][b]["nrv"],2)}' for b in B) + f' = **{f(KREDIT[t][p])}**.')
    w(f'- Jumlah kredit {f(sum(KREDIT[t].values()))} = jumlah nilai masuk persediaan ikutan {f(sum(IK[t][b]["masuk"] for b in B))}.')
    w()
    w(f'### {sec}.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)')
    for p in P:
        r_ = PR[t][p]; m0 = r_['uin'][S[0]]
        w(f'- Pemakaian **{p}**: bahan baku utama = {f(m0,2)} × {n(RESEP_UTAMA[p])} × (1 − {n(PROSES_ULANG[p])}) × {n(1+SELISIH.get(M[0],0))} = {f(USE[t][(p,M[0])],4)}; '
          f'bahan penolong = {f(m0,2)} × {n(RESEP_PENOLONG[p])} × (1 − {n(PROSES_ULANG[p])}) × {n(1+SELISIH.get(M[1],0))} = {f(USE[t][(p,M[1])],4)}; '
          f'kemasan = {f(r_["prod"],2)} × {n(KEMASAN_KG[p])} × {n(1+SELISIH.get(M[2],0))} = {f(USE[t][(p,M[2])],4)}.')
    w()
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, f(h['use'], 4), f'{f(h["use_n"],4)} × {DIOB[m]} ÷ {D} = {f(h["target"],4)}', f(h['sq'], 4),
                     f'{f(h["use"],4)} + {f(h["target"],4)} − {f(h["sq"],4)} = {f(h["beli"],4)}', f(h['h'], 4), f'**{f(h["beli_rp"])}**',
                     f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({f(h["sq"],4)} + {f(h["beli"],4)}) = {f(h["avg"],6)}', f(h['use_rp']), f'**{f(h["ev"])}**'])
    tb(['Bahan', 'Pemakaian', 'Target stok akhir (pakai bulan berikut × hari ÷ hari kalender)', 'Stok awal', 'Pembelian (satuan)', 'Harga', 'Pembelian (Rp)', 'Rata-rata', 'Pemakaian (Rp)', 'Saldo akhir'], rows)
    w(f'Jumlah pembelian bahan = **{f(x["beli_b"])}**.')
    w()
    w(f'### {sec}.5 Energi proses (K-28), indeks inflasi {n(I,9)}')
    for p in P:
        e = CO[t][p]['en']
        w(f'- **{p}**: ' + ' + '.join(f'{f(PR[t][p]["uin"][s],2)} × {n(EN_UNIT[(p,s,j)])} × {HENERGI[j]} × {n(I,9)} [{j}, {s}] = {f(v)}' for (s, j), v in e['rinci'].items())
          + f'; jumlah **{f(e["tot"])}**.')
    w(f'- Jumlah energi proses = {f(x["energi"])}.')
    w()
    w(f'### {sec}.6 SDM per kelompok (K-51..K-58), indeks upah {n(U)}')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM ({" + ".join(f(cap["jo_s"][s],4) for s in S if BASIS[s]=="JAM")}) × {f(TARIF_JAM,0)} × {n(U)} = {f(Lg["harian"])}; '
      f'borongan = kg keluar kemas {f(sum(PR[t][p]["uout"]["kemas"] for p in P),4)} × {TARIF_BORONG["kemas"]} × {n(U)} = {f(Lg["borong"])}; '
      f'biaya shift tambahan = {f(Lg["shiftb"])}; jumlah **{f(Lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah per orang', 'Gaji bulanan', 'Upah harian, borongan, shift', 'THR', 'Bonus', 'BPJS (5 program)', 'Biaya SDM', 'Utang gaji akhir', 'Utang BPJS akhir', 'Utang THR akhir', 'THR dibayar', 'Utang bonus akhir'],
       [[k, f(SD[t][k]['dasar'], 0), f'{HC[k]} × {f(SD[t][k]["dasar"],0)} × {n(1+LEMBUR.get(k,0))} = {f(SD[t][k]["gaji"],0)}', f(SD[t][k]['upah_hb']),
         f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']), f'**{f(SD[t][k]["tot"])}**', f(SD[t][k]['ug']), f(SD[t][k]['ub']),
         f(SD[t][k]['thr_ak']), f(SD[t][k]['thr_bayar']), f(SD[t][k]['bon_ak'])] for k in K])
    w(f'THR dan bonus bulanan = orang × dasar upah × faktor ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). '
      f'Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.')
    w()
    w(f'### {sec}.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah dari AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
       [[a_, f(FA[t][a_]['h_awal'], 0), f(FA[t][a_]['capex'], 0), f(FA[t][a_]['pindah'], 0), f(FA[t][a_]['peny']), f(FA[t][a_]['h'], 0), f(FA[t][a_]['ak']),
         f(FA[t][a_]['adp'], 0), f(FA[t][a_]['laba'])] for a_ in A])
    w('Penyusutan = (harga − nilai sisa) ÷ umur. ' + (f'Kendaraan distribusi dilepas: laba = {f(FA[t]["kendaraan distribusi"]["hasil"],0)} − ({f(FA[t]["kendaraan distribusi"]["lepas_h"],0)} − {f(FA[t]["kendaraan distribusi"]["lepas_ak"],0)}) = {f(FA[t]["kendaraan distribusi"]["laba"])}. ' if t in LEPAS.values() else ''))
    ls = LS[t]
    w(f'Sewa: liabilitas awal {f(ls["liab_awal"])}; penambahan {f(ls["tambah"])}' + (f' (nilai kini anuitas di muka {SEWA_MASA} × {f(SEWA_BAYAR,0)}, 1% per bulan)' if ls['tambah'] else '')
      + f'; bunga {f(ls["bunga"])}; pembayaran {f(ls["bayar"],0)}; liabilitas akhir **{f(ls["liab"])}**; penyusutan hak guna {f(ls["peny"])}; aset hak guna akhir **{f(ls["rou"])}**; porsi pokok {f(ls["pokok"])}.')
    pp = PP[t]
    w(f'Biaya dibayar di muka: awal {f(pp["awal"])} + bayar {f(pp["bayar"],0)} − amortisasi {f(pp["amort"])} = **{f(pp["akhir"])}**.')
    w()
    w(f'### {sec}.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)')
    rows = []
    for g in G:
        rows.append([g, f(c_['pool'][g]), pc(POOL_VAR.get(g, 0)), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['tet'][g] - c_['serap'][g])]
                    + [f'{f(CO[t][p]["alok"][g])}' for p in P])
    rows.append(['**Jumlah**', f(sum(c_['pool'].values())), '', f(sum(c_['var'].values())), f(sum(c_['tet'].values())), f(sum(c_['serap'].values())), f'**{f(c_["idle"])}**']
                + [f'**{f(CO[t][p]["ovh_alok"])}**' for p in P])
    tb(['Pool (bagian dasar)', 'Nilai', 'Porsi variabel', 'Variabel', 'Tetap', 'Tetap terserap (× faktor serap)', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f'Penyusutan pabrik = aset tetap PABRIK {f(sum(FA[t][a_]["peny"] for a_ in A if AS[a_][0]=="PABRIK"))} + hak guna {f(LS[t]["peny"])}. Pool 4 sampai 10 = dasar × {n(I,9)}. '
      'Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.')
    w('Basis: ' + '; '.join(f'{nm} ' + ' / '.join(f(c_['basis'][g][p], 4) for p in P) for nm, g in [('jam orang', 'staf pabrik'), ('jam mesin', 'listrik pabrik'), ('luas', 'pemeliharaan bangunan'), ('kg barang jadi', 'mutu dan sanitasi')]) + ' (pati / tepung).')
    w()
    w(f'Bagian mengikuti kegiatan (K-29a): listrik = {f(POOL_TARIF["listrik pabrik"],0)} × {f(cap["jm_tot"],4)} × {n(I,9)} = **{f(c_["gerak"]["listrik pabrik"])}**; '
      f'air = 0 (tarif kosong); pemeliharaan mesin = {f(POOL_TARIF["pemeliharaan mesin"],0)} × {f(cap["jm_tot"],4)} × {n(I,9)} = **{f(c_["gerak"]["pemeliharaan mesin"])}**; jumlah {f(c_["gerak_tot"])}. '
      'Per produk menurut jam mesin: ' + '; '.join(f'{p} = {f(c_["gerak_tot"])} × {f(cap["jm_p"][p],4)} ÷ {f(cap["jm_tot"],4)} = **{f(CO[t][p]["ovh_gerak"])}**' for p in P) + '.')
    w(f'Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **{f(x["pool_tunai"])}**.')
    w()
    w(f'### {sec}.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    for p in P:
        c = CO[t][p]; r_ = PR[t][p]
        w(f'- **{p}**: bahan = ' + ' + '.join(f'{f(USE[t][(p,m)],4)} × {f(BH[t][m]["avg"],6)}' for m in M) + f' = {f(c["bahan"])}; '
          f'upah langsung = {f(Lg["tot"])} × {f(cap["jo_p"][p],4)} ÷ {f(cap["jo_tot"],4)} = {f(c["upah"])}; energi {f(c["en"]["tot"])}; '
          f'overhead = alokasi {f(c["ovh_alok"])} + mengikuti kegiatan {f(c["ovh_gerak"])} = {f(c["ovh"])}; kredit produk ikutan ({f(c["kredit"])}). '
          f'Biaya produksi = **{f(c["biaya"])}**. WIP akhir = {f(c["biaya"])} × {HARI_WIP[p]} ÷ {D} = **{f(c["wip1"])}**; '
          f'biaya selesai = {f(c["biaya"])} + {f(c["wip0"])} − {f(c["wip1"])} = {f(c["sel"])}; '
          f'biaya per kg = ({f(c["fg0"])} + {f(c["sel"])}) ÷ ({f(r_["awal"],4)} + {f(r_["prod"],4)}) = {f(c["cpp"],6)}; '
          f'beban pokok = {f(r_["jual"],0)} × {f(c["cpp"],6)} = **{f(c["hpp"])}**; penghapusan = {f(r_["hapus"],4)} × {f(c["cpp"],6)} = **{f(c["afk"])}**; '
          f'saldo barang jadi akhir = **{f(c["fg1"])}**.')
    w(f'- Beban pokok penjualan (K-37) = produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + penghapusan {f(x["afk"])} + produk ikutan {f(x["hpp_ik"])} = **{f(x["hpp"])}**.')
    w()
    w(f'### {sec}.10 Pendapatan (K-10..K-16)')
    tb(['Produk', 'Kanal', 'Kotor = volume × harga daftar', 'Potongan', 'Klaim', 'Retur = % × (kotor − potongan)', 'Neto'],
       [[p, c, f'{f(v["v"],0)} × {f(v["h"],0)} = {f(v["kot"],0)}', f(v['pot']), f(v['kl']), f(v['ret']), f'**{f(v["neto"])}**'] for (p, c), v in x['rev'].items()])
    w('Neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + f'. Penjualan produk ikutan {f(x["pd_ik"])}. **Pendapatan bersih = {f(x["pend"])}**.')
    w()
    w(f'### {sec}.11 Beban penjualan (K-40..K-44, K-90, K-15)')
    w(f'- Pengiriman = ' + ' + '.join(f'{f(x["vol_c"][c],0)} × {KIRIM[c]}' for c in C) + f' = {f(x["kirim"])}.')
    w(f'- Komisi = {f(x["neto_c"]["distributor"])} × 0,02 = {f(x["komisi"])}. Promosi = {f(PROMOSI,0)} × {n(I,9)} = {f(x["promosi"])}. Listing = {f(x["listing"],0)}.')
    w('- Piutang akhir: ' + '; '.join(f'{c} = {f(x["neto_c"][c])} × (1 + {n(PKENA[c])} × 0,11) × {DSO[c]} ÷ {D} = {f(x["piut"][c])}' for c in C)
      + '. Cadangan: ' + '; '.join(f'{c} × {n(CKPN_PCT[c])} = {f(x["ckpn"][c])}' for c in C)
      + f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}.')
    w(f'- Biaya SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}; beban olah dan jual produk ikutan {f(x["olah_ik"])}.')
    w(f'- **Beban penjualan = {f(x["bj"])}**.')
    w()
    w(f'### {sec}.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)')
    w(f'- Beban umum tunai = 17.000.000 × {n(I,9)} = {f(x["ga_tot"])}; SDM UMUM {f(SD[t]["UMUM"]["tot"])}; penyusutan UMUM {f(x["peny_umum"])}; imbalan kerja {f(IMBAL,0)}; amortisasi dibayar di muka {f(PP[t]["amort"])}. **Beban umum = {f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {f(LAIN_LAIN.get(t,0),0)} = **{f(x["lain"])}**.')
    w(f'- Laba usaha = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**. Penyusutan total {f(x["peny_tot"])}; EBITDA **{f(x["ebitda"])}**.')
    w(f'- Bunga kredit investasi = {f(x["ki0"],0)} × 12% ÷ 12 = {f(x["bunga_ki"])}; bunga rekening koran = {f(x["rk0"])} × 15% ÷ 12 = {f(x["bunga_rk"])}; bunga sewa {f(LS[t]["bunga"])}; pendapatan bunga {f(PDPT_BUNGA,0)}. Beban keuangan bersih = **{f(x["keu"])}**.')
    w(f'- Laba sebelum pajak = **{f(x["lsp"])}**. Penghasilan kena pajak kumulatif (laba sebelum pajak kumulatif + koreksi kumulatif) = {f(x["pkp"])}; PPh tahun berjalan = × 22% = **{f(x["pph_ytd"])}**; beban pajak kini bulan ini = **{f(x["pph"])}**.')
    w(f'- Laba bersih = {f(x["lsp"])} − {f(x["pph"])} = **{f(x["lb"])}**. Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(PPH25,0)} = **{f(x["pph_akhir"])}**.')
    w()
    w(f'### {sec}.13 PPN (K-80..K-82)')
    w(f'- PPN keluaran = (' + ' + '.join(f'{f(x["neto_c"][c])} × {n(PKENA[c])}' for c in C) + f' + {f(x["pd_ik"])}) × 0,11 = **{f(x["ppn_k"])}**.')
    w(f'- Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} + pengiriman {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"],0)} + olah ikutan {f(x["olah_ik"])} = **{f(x["dasar_lain"])}**.')
    w(f'- PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + capex {f(x["capex"],0)}) × 0,11 × 0,9 = **{f(x["ppn_m"])}**.')
    w(f'- Setoran = saldo kurang bayar bulan lalu = {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**.')
    w()
    w(f'### {sec}.14 Modal kerja (K-90..K-96)')
    w(f'- Utang usaha bahan = {f(x["beli_b"])} × 1,099 × {DPO_B} ÷ {D} = {f(x["ub"])}. Utang lain-lain = {f(x["dasar_lain"])} × 1,099 × {DPO_L} ÷ {D} = {f(x["ul"])}.')
    w(f'- Akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {HAKR} ÷ {D} = {f(x["akr"])}. Liabilitas imbalan kerja = {f(x["imb0"],0)} + {f(IMBAL,0)} − {f(PESANGON.get(t,0),0)} = {f(x["imb"],0)}.')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + barang jadi {f(x["pers_j"])} + produk ikutan {f(x["pers_i"])} = {f(x["pers_b"]+x["pers_w"]+x["pers_j"]+x["pers_i"])}.')
    w(f'- Aset modal kerja = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan + dibayar di muka {f(x["prepaid"])} + pajak dibayar di muka {f(max(F(0),-x["ppn_akhir"])+max(F(0),-x["pph_akhir"]))} = **{f(x["mka"])}**.')
    w(f'- Liabilitas modal kerja = {f(x["ub"])} + {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"],0)} + PPh {f(max(F(0),x["pph_akhir"]))} + PPN {f(max(F(0),x["ppn_akhir"]))} = **{f(x["mkl"])}**.')
    w()
    w(f'### {sec}.15 Arus kas dan rekening koran (K-103, K-71)')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset modal kerja ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas modal kerja ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = hasil pelepasan {f(x["hasil"],0)} − capex {f(x["capex"],0)} = **{f(x["inv"])}**.')
    w(f'- Pendanaan sebelum rekening koran = − angsuran {f(ANGSURAN,0)} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(DIVIDEN.get(t,0),0)} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(KAS_MIN,0)}; '
      + (f'kekurangan ditarik {f(x["rv"])} (sisa plafon {f(PLAFON - x["rk0"])})' if x['rv'] > 0 else f'kelebihan melunasi rekening koran {f(-x["rv"])} (saldo bulan lalu {f(x["rk0"])})')
      + f'. Pendanaan = **{f(x["fin"])}**. Arus kas bersih = **{f(x["op"]+x["inv"]+x["fin"])}**. Kas akhir = **{f(x["kas"])}**.')
    w(f'- Pemeriksaan metode langsung: kas masuk {f(x["masuk"])} − kas keluar {f(x["keluar"])} + kas awal = {f(x["kas_langsung"])} (selisih {f(x["kas"]-x["kas_langsung"])}).')
    w()
    w(f'### {sec}.16 Neraca (K-102)')
    w(f'- Jumlah aset = kas {f(x["kas"])} + aset modal kerja {f(x["mka"])} + aset tetap neto ({f(x["fa_h"],0)} − {f(x["fa_ak"])}) + AdP {f(x["adp"],0)} + hak guna {f(x["rou"])} = **{f(x["aset"])}**.')
    w(f'- Jumlah liabilitas = liabilitas modal kerja {f(x["mkl"])} + kredit investasi {f(x["ki"],0)} + rekening koran {f(x["rk"])} + liabilitas sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal {f(O["modal"],0)} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − dividen {f(DIVIDEN.get(t,0),0)} = {f(x["sl"])}) = **{f(x["ek"])}**. Selisih aset − liabilitas − ekuitas = {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

w('## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
ku = {}
for r_ in csv.DictReader(open(OUT + '/kunci.csv')): ku.setdefault(r_['pos'], {})[r_['periode']] = r_['nilai']
lab = {r_['id']: r_['label_id'] for r_ in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))}
tb(['Pos', 'Label'] + T, [[k_, lab.get(k_, 'saldo akun TB')] + [f(int(v[t]), 0) for t in T] for k_, v in ku.items()])
w('## 7. Pemeriksaan sendiri')
w()
pr = periksa()
w(f'- {len(pr)} identitas diperiksa dengan pecahan penuh; yang tidak nol: {sum(1 for _,_,v in pr if v != 0)}.')
w('- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung.')
w('- Neraca massa tiap produk dan tahap: masuk = keluar bagus + produk ikutan + susut, susut tidak negatif.')
w('- Jumlah kredit produk ikutan = nilai masuk persediaan produk ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan habis teralokasi; biaya SDM langsung habis teralokasi.')
w('- Shift tambahan: ' + '; '.join(f'{t} ' + ', '.join(f'{s} {CAP[t]["shift"][s]}' for s in SHIFT_CAD) for t in T) + '.')
w('- Faktor serap dan beban menganggur: ' + '; '.join(f'{t} {n(CAP[t]["fs"])} / {f(CO[t]["_"]["idle"])}' for t in T) + '.')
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
