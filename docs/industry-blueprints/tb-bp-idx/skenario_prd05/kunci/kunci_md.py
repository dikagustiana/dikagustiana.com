# Membangkitkan KUNCI.md PRD-05 dari hitung.py (hitung tangan penyusun kunci): aritmetika ditulis di samping angkanya.
exec(open('/home/claude/skenario_prd05/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s and s != '-0' else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-05: pabrik pakan ternak rekaan (unggas, ruminansia, akuakultur)')
w()
w('Disusun dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-05, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola hitung lapis umum disalin dari hitung tangan PRD-01; '
  'butir bertanda † dibaca ulang. Tidak ada rumus registry, skrip mesin, berkas paket, atau keluaran mesin yang dibaca.')
w()
w('Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd05/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Pabrik pakan ternak rekaan berskala menengah. Jagung basah dibeli dari petani dengan potongan refaksi, dikeringkan di pengering (bahan bakar pengering masuk harga), '
  'lalu bersama bungkil dan premix melewati empat tahap: **penggilingan** (hammer mill; pekerja harian per jam; menghasilkan debu dan sisa giling yang laku dijual), '
  '**pencampuran** dan **pelet dan pendinginan** (pekerja bulanan; pellet mill adalah tahap penentu kapasitas), serta **pengemasan** (pekerja borongan per ton keluar). '
  'Tiga produk: pakan unggas, pakan ruminansia, pakan akuakultur. Tiga kanal: peternak mitra (30 hari), distributor dan toko pakan (21 hari, komisi 1%, retur), peternak mandiri (3 hari).')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Volume turun di Februari dan naik di Maret. Utilisasi pellet mill naik dari ±83% ke ±91%; '
  'Januari sedikit di bawah kapasitas normal 85% sehingga ada beban kapasitas menganggur kecil. Harga jagung basah naik di Februari lalu turun di Maret, '
  'sementara kadar air dan biaya pengering naik di Maret. Pengering jagung baru dibeli Januari dan Februari dan siap pakai Februari; gudang bahan disewa mulai Februari (PSAK 116); '
  'truk pengiriman dijual Maret; THR dibayar Maret; dividen Maret. Kas Januari melunasi seluruh rekening koran. Semua input skenario (L1.17) dan valas kosong.')
w()

w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], LIBUR[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('### Penjualan (K-10..K-16, K-40..K-43)')
tb(['Produk', 'Kanal', 'Volume Jan / Feb / Mar (ton)', 'Harga daftar per ton', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(n(VOL[(p, c, t)]) for t in T), f(g('L2.E3.HARGA', p=p, c=c), 0), pc(g('L2.E3.DISKON_PCT', p=p, c=c)),
     pc(g('L2.E3.KLAIM_PCT', p=p, c=c)), pc(g('L2.E3.RETUR_PCT', p=p, c=c))] for p in P for c in C if any(VOL[(p, c, t)] for t in T)])
w('Pakan ruminansia tidak dijual ke peternak mitra (volume dan harga kosong).')
tb(['Kanal', 'Ongkos kirim per ton', 'Komisi', 'Hari piutang', 'Cadangan kerugian', 'Porsi kena PPN', 'Piutang awal', 'Cadangan awal'],
   [[c, f(g('L1.8.KIRIM_UNIT', c=c), 0), pc(g('L1.8.KOMISI_PCT', c=c)), n(g('L1.14.DSO', c=c)), pc(g('L1.14.CKPN_PCT', c=c)), pc(PKENA[c]),
     f(O['piut'][c], 0), f(O['ckpn'][c], 0)] for c in C])
w(f'Promosi dasar Rp{f(g("L1.8.PROMOSI_DASAR"),0)} × indeks inflasi; listing kosong.')
w()
w('### Rendemen, kapasitas, jam (K-20..K-22a)')
tb(['Produk', 'Loss giling', 'Debu', 'Rendemen giling', 'Rendemen campur', 'Shrink', 'Rendemen pelet', 'Reject karung', 'Kelebihan berat', 'Rendemen kemas'],
   [[p, pc(g('L3.PRD05.LOSS_GILING', p=p)), pc(KOEF_DEBU[p]), n(REND[p][GIL]), n(REND[p][CAM]), pc(g('L3.PRD05.SHRINK', p=p)), n(REND[p][PEL]),
     pc(g('L3.PRD05.REJECT_KARUNG', p=p)), pc(g('L3.PRD05.OVERWEIGHT', p=p)),
     f'(1 − {n(g("L3.PRD05.REJECT_KARUNG", p=p))}) ÷ (1 + {n(g("L3.PRD05.OVERWEIGHT", p=p))}) = {n(REND_KEMAS[p], 9)}'] for p in P])
tb(['Tahap', 'Lini', 'Shift', 'Jam/shift', 'Henti', 'Basis upah', 'Shift cadangan'],
   [[s, n(g('L2.E3.LINI', s=s)), n(g('L2.E3.SHIFT', s=s)), n(g('L2.E3.JAM_SHIFT', s=s)), pc(g('L3.PRD05.HENTI_TAHAP', s=s)), BASIS[s],
     n(g('L2.E3.SHIFT_CADANGAN', s=s))] for s in S])
tb(['Produk', 'Tahap', 'Jam mesin per ton masuk', 'Jam orang per ton masuk'],
   [[p, s, n(jm_unit(p, s), 12), n(jo_unit(p, s))] for p in P for s in S])
w(f'Kapasitas normal {pc(KAPN)}. Biaya shift tambahan pelet dan pendinginan Rp{f(g("L2.E3.BIAYA_SHIFT_DASAR", s=PEL),0)} per shift (dasar). '
  f'Tarif jam harian Rp{f(TARIF_JAM,0)}, tarif borongan pengemasan Rp{f(g("L2.E3.TARIF_BORONG", s=KEM),0)} per ton keluar (× indeks upah).')
w()
w('### Barang jadi dan produk ikutan (K-23, K-23a, K-23b)')
tb(['Produk', 'Hari stok jadi', 'Penghapusan', 'Hari WIP', 'Luas', 'Stok jadi awal (ton)', 'Saldo jadi awal', 'WIP awal'],
   [[p, n(g('L3.PRD05.HARI_STOK_JADI', p=p)), pc(g('L2.E3.PENGHAPUSAN_PCT', p=p)), n(HARI_WIP[p]), n(LUAS[p]),
     n(sa('L2.E3.STOK_JADI_UNIT', p=p)), f(O['fg'][p], 0), f(O['wip'][p], 0)] for p in P])
w(f'Debu dan sisa giling: harga jual Jan / Feb / Mar {" / ".join(f(g("L3.PRD05.HARGA_DEBU", t, b=DEBU), 0) for t in T)} per ton; biaya olah dan jual {pc(OLAH)}; '
  f'hari stok {n(DIOI)}; stok awal {n(sa("L2.E3.STOK_IKUTAN_UNIT", b=DEBU))} ton senilai {f(O["ikv"], 0)}.')
w()
w('### Bahan dan energi (K-24..K-28)')
tb(['Produk', 'Jagung', 'Bungkil', 'Premix', 'Fines kembali', 'Karung per ton jadi'],
   [[p] + [n(g('L3.PRD05.PORSI_FORMULA', p=p, m=m)) for m in FORMULA] + [pc(g('L3.PRD05.FINES', p=p)), n(g('L3.PRD05.KARUNG_TON', p=p), 12)] for p in P])
tb(['Bulan', 'Jagung basah', 'Refaksi Rp', 'BBM pengering (satuan/ton × harga)', 'Harga dasar (all-in)', 'Kadar air', 'Harga per ton bersih'],
   [[t, f(g('L3.PRD05.HARGA_JAGUNG', t), 0), f(g('L3.PRD05.REFAKSI_RP', t), 0),
     f'{n(g("L3.PRD05.BBM_DRYER", t))} × {f(g("L3.PRD05.HARGA_BBM_DRYER", t),0)}', f(jagung_all_in(t), 0), pc(g('L3.PRD05.KA_BAHAN', t)),
     f'{f(jagung_all_in(t),0)} ÷ (1 − {n(g("L3.PRD05.KA_BAHAN", t))}) = {f(harga_bahan(JAGUNG, t), 4)}'] for t in T])
tb(['Bahan', 'Harga', 'Selisih dosing', 'Hari stok', 'Stok awal', 'Saldo awal'],
   [[m, 'lihat atas' if m == JAGUNG else f(harga_bahan(m, T[0]), 0), pc(g('L3.PRD05.SELISIH_DOSING', m=m)), n(g('L3.PRD05.HARI_STOK_BAHAN', m=m)),
     n(sa('L2.E3.STOK_UNIT', m=m)), f(O['bahan'][m], 0)] for m in M])
tb(['Produk', 'Listrik giling kWh/ton', 'Listrik pelet kWh/ton', 'Uap per ton'],
   [[p, n(EN_UNIT[(p, GIL, 'listrik')]), n(EN_UNIT[(p, PEL, 'listrik')]), n(EN_UNIT[(p, PEL, 'uap')])] for p in P])
w(f'Harga energi dasar: listrik Rp{f(HENERGI["listrik"],0)}/kWh, uap Rp{f(HENERGI["uap"],0)} per satuan (× indeks inflasi).')
w()
w('### Overhead pabrik (K-29..K-32)')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'ton jadi', 'asuransi pabrik': 'jam mesin'}
tb(['Pool', 'Dasar', 'Tarif per jam mesin', 'Porsi variabel', 'Basis'],
   [[gg, f(g(POOL_ID[gg]), 0) if gg in POOL_ID else 'dihitung', f(g(POOL_TARIF_ID[gg]), 0) if gg in POOL_TARIF_ID else '-',
     pc(POOL_VAR[gg]), bas[gg]] for gg in G])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(SD[T[0]][k]['hc']), f(g('L1.9.GAJI_POKOK', k=k), 0), f(g('L1.9.TUNJANGAN', k=k), 0), pc(g('L1.9.LEMBUR_PCT', k=k)),
     f(O['thr'][k], 0), f(O['gaji'][k], 0), f(O['bpjs'][k], 0)] for k in K])
w(f'Faktor THR dan bonus 1; THR bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kes {pc(BPJS_T["KES"])} (batas {f(BPJS_B["KES"],0)}), JHT {pc(BPJS_T["JHT"])}, '
  f'JKK {pc(BPJS_T["JKK"])}, JKM {pc(BPJS_T["JKM"])}, JP {pc(BPJS_T["JP"])} (batas {f(BPJS_B["JP"],0)}). Hari gaji {n(HBG)}, BPJS {n(HBB)}, akrual {n(HAKR)}. '
  f'Imbalan kerja Rp7 jt per bulan, pesangon Rp10 jt di Februari.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar (keuangan dan umum): sewa kantor Rp10 jt, jasa profesional Rp20 jt, ATK Rp2,5 jt (× indeks inflasi).')
for a in A:
    d = AS[a]
    w(f'- Aset **{a}**: {d["tuj"]}, umur {d["umur"]} bulan, nilai sisa {f(d["sisa"],0)}, harga awal {f(d["h0"],0)}, akumulasi awal {f(d["ak0"],0)}'
      + (f', perolehan {d["tgl"]}' if d['tgl'] else '') + (f', siap pakai {d["siap"]}' if d['siap'] else '') + (f', dilepas {d["lepas"]}' if d['lepas'] else '') + '.')
w(f'- Capex pengering: Rp400 jt (Jan), Rp200 jt (Feb). Hasil jual truk Rp540 jt (Mar).')
w(f'- Sewa {SEWA}: {SEWA_TUJ}, mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp40 jt per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun.')
w(f'- Biaya dibayar di muka: saldo awal {f(PRE0,0)} (cicilan {f(cic_awal,0)} per bulan), pembayaran Rp36 jt Januari, masa manfaat {MASA_MANFAAT} bulan.')
w(f'- Kredit investasi: saldo awal {f(O["pinj"][KI],0)}, bunga {pc(BUNGA[KI])}, angsuran Rp50 jt per bulan. Rekening koran: saldo awal {f(O["pinj"][RK],0)}, '
  f'bunga {pc(BUNGA[RK])}, plafon {f(PLAFON,0)}. Kas minimum {f(KAS_MIN,0)}.')
w(f'- PPN {pc(TPPN)}, porsi PPN masukan {pc(PMASUK)}; PPh {pc(TPPH)}, koreksi fiskal Rp5 jt per bulan, PPh 25 Rp60 jt per bulan. '
  'Pendapatan bunga Rp0,8 jt per bulan; lain-lain Rp3 jt Februari; dividen Rp500 jt Maret.')
w()
w('### Neraca pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)')
tb(['Pos', 'Nilai'], [['Kas', f(O['kas'], 0)], ['Aset modal kerja', f(OPEN['mka'], 0)], ['Aset tetap neto', f(OPEN['fa'], 0)],
                      ['**Jumlah aset**', f(OPEN['aset'], 0)], ['Liabilitas modal kerja', f(OPEN['mkl'], 0)],
                      ['Pinjaman', f(sum(O['pinj'].values()), 0)], ['**Jumlah liabilitas**', f(OPEN['liab'], 0)],
                      ['Ekuitas (modal + saldo laba)', f(OPEN['ek'], 0)], ['Jumlah tb_awal', f(sum(TB0.values()), 0)]])

w('## 3. Langkah hitung per bulan')
w()
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; k = IK[t]; I = IINF[t]
    w(f'### {NB[t]} 2027 ({t})')
    w()
    w('**Rencana produksi dan alur massa (K-23, K-21).**')
    rows = []
    for p in P:
        r = PR[t][p]
        rows.append([p, n(r['awal'], 4), n(r['jual']), f'{n(r["nxt"])} × {n(g("L3.PRD05.HARI_STOK_JADI", p=p))} ÷ {DAYS[t]} = {n(r["target"], 4)}',
                     f'{n(r["awal"],4)} × {n(g("L2.E3.PENGHAPUSAN_PCT", p=p))} = {n(r["hapus"],4)}',
                     f'{n(r["jual"])} + {n(r["target"],4)} + {n(r["hapus"],4)} − {n(r["awal"],4)} = **{n(r["prod"],6)}**', n(r['akhir'], 4)])
    tb(['Produk', 'Stok awal', 'Jual', 'Target stok', 'Dihapus', 'Produksi', 'Stok akhir'], rows)
    tb(['Produk'] + [f'Masuk {s}' for s in S] + ['Debu terbentuk'],
       [[p] + [n(PR[t][p]['uin'][s], 6) for s in S] + [f'{n(PR[t][p]["uin"][GIL],4)} × {n(KOEF_DEBU[p])} = {n(PR[t][p]["debu"],6)}'] for p in P])
    w('Masuk tahap s = produksi ÷ hasil kali rendemen tahap s sampai pengemasan.')
    w()
    w('**Kapasitas (K-20, K-22, K-22a, K-31).**')
    tb(['Tahap', 'Jam tersedia', 'Jam mesin', 'Utilisasi', 'Jam orang', 'Shift dibuka'],
       [[s, f'{cap["hk"]} × {n(g("L2.E3.SHIFT", s=s))} × {n(g("L2.E3.JAM_SHIFT", s=s))} × {n(g("L2.E3.LINI", s=s))} × (1 − {n(g("L3.PRD05.HENTI_TAHAP", s=s))}) = {n(cap["avail"][s],4)}',
         n(cap['jm_s'][s], 6), n(cap['util'][s], 8), n(cap['jo_s'][s], 6), cap['shift'][s]] for s in S])
    w(f'Utilisasi penentu = {n(cap["umax"],8)} ({cap["penentu"]}); faktor serap = min(1; {n(cap["umax"],8)} ÷ {n(KAPN)}) = **{n(cap["fs"],8)}**. '
      f'Jam mesin per produk: ' + '; '.join(f'{p} {n(cap["jm_p"][p],6)}' for p in P) + f' (jumlah {n(cap["jm_tot"],6)}). '
      f'Jam orang per produk: ' + '; '.join(f'{p} {n(cap["jo_p"][p],6)}' for p in P) + f' (jumlah {n(cap["jo_tot"],6)}).')
    w()
    w('**Produk ikutan (K-23a, K-23b, K-15).**')
    w(f'NRV = {f(k["harga"],0)} × (1 − {n(OLAH)}) = {f(k["nrv"],2)}. Terbentuk {n(k["bentuk"],6)} ton; nilai masuk = {n(k["bentuk"],6)} × {f(k["nrv"],2)} = {f(k["masuk"])}. '
      f'Target stok = {n(k["bentuk_n"],6)} × {n(DIOI)} ÷ {DAYS[t]} = {n(k["target"],6)}; terjual = {n(k["su"],6)} + {n(k["bentuk"],6)} − {n(k["target"],6)} = {n(k["ju"],6)} ton. '
      f'Rata-rata = ({f(k["sv"])} + {f(k["masuk"])}) ÷ ({n(k["su"],6)} + {n(k["bentuk"],6)}) = {f(k["avg"])}; beban pokok = {f(k["hpp"])}; '
      f'pendapatan = {n(k["ju"],6)} × {f(k["harga"],0)} = {f(k["pdpt"])}; biaya olah dan jual = {f(k["olah"])}; saldo akhir {f(k["ev"])}. '
      'Kredit per produk: ' + '; '.join(f'{p} {f(KREDIT[t][p])}' for p in P) + '.')
    w()
    w('**Bahan (K-24..K-27).**')
    tb(['Bahan', 'Pakai', 'Target stok', 'Beli (satuan)', 'Harga', 'Beli Rp', 'Rata-rata', 'Pakai Rp', 'Saldo akhir'],
       [[m, n(h['use'], 6), f'{n(h["use_n"],4)} × {n(g("L3.PRD05.HARI_STOK_BAHAN", m=m))} ÷ {DAYS[t]} = {n(h["target"],4)}', n(h['beli'], 6), f(h['h'], 4),
         f(h['beli_rp']), f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({n(h["sq"],4)} + {n(h["beli"],4)}) = {f(h["avg"],4)}', f(h['use_rp']), f(h['ev'])]
        for m in M for h in [BH[t][m]]])
    w('Pakai formula = masuk penggilingan × porsi × (1 − fines) × (1 + dosing); pakai karung = produksi × karung per ton × (1 + dosing).')
    w()
    w('**SDM (K-51..K-56).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Upah harian + borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'THR dibayar'],
       [[kk, f(s_['dasar']), f(s_['gaji']), f(s_['upah_hb']), f(s_['thr']), f(s_['bon']), f(s_['bpjs']), f(s_['tot']), f(s_['ug']), f(s_['ub']), f(s_['thr_bayar'])]
        for kk in K for s_ in [SD[t][kk]]])
    L_ = SD[t]['LANGSUNG']
    w(f'Upah harian = jam orang penggilingan {n(cap["jo_s"][GIL],6)} × {f(TARIF_JAM,0)} × {n(IUPAH[t])} = {f(L_["harian"])}; '
      f'borongan = ton keluar pengemasan {n(sum(PR[t][p]["prod"] for p in P),6)} × {f(g("L2.E3.TARIF_BORONG", s=KEM),0)} × {n(IUPAH[t])} = {f(L_["borong"])}; shift tambahan {f(L_["shiftb"])}.')
    w()
    w('**Overhead (K-29..K-32) dan energi (K-28).**')
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'],
       [[gg, f(c_['pool'][gg]), f(c_['var'][gg]), f(c_['tet'][gg]), f(c_['serap'][gg]), f(c_['tet'][gg] - c_['serap'][gg])] for gg in G])
    w(f'Penyusutan pabrik = mesin + pengering + hak guna gudang = {f(c_["peny_pabrik"])}. Beban kapasitas menganggur = **{f(c_["idle"])}**. '
      'Bagian mengikuti kegiatan: ' + '; '.join(f'{gg} {f(g(POOL_TARIF_ID[gg]),0)} × {n(cap["jm_tot"],6)} × {n(I,9)} = {f(c_["gerak"][gg])}' for gg in POOL_TARIF_ID)
      + f' (jumlah {f(c_["gerak_tot"])}).')
    w()
    w('**Biaya produk, WIP, barang jadi (K-33..K-35).**')
    tb(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead (alokasi + gerak)', 'Kredit ikutan', 'Biaya produksi', 'WIP akhir', 'Biaya selesai', 'Biaya per ton', 'Beban pokok', 'Afkir', 'Saldo jadi'],
       [[p, f(c['bahan']), f(c['upah']), f(c['en']['tot']), f'{f(c["ovh_alok"])} + {f(c["ovh_gerak"])} = {f(c["ovh"])}', f(c['kredit']), f(c['biaya']),
         f'{f(c["biaya"])} × {n(HARI_WIP[p])} ÷ {DAYS[t]} = {f(c["wip1"])}', f(c['sel']),
         f'({f(c["fg0"])} + {f(c["sel"])}) ÷ ({n(PR[t][p]["awal"],4)} + {n(PR[t][p]["prod"],4)}) = {f(c["cpp"])}',
         f'{n(PR[t][p]["jual"])} × {f(c["cpp"])} = {f(c["hpp"])}', f(c['afk']), f(c['fg1'])] for p in P for c in [CO[t][p]]])
    w('**Laba rugi (K-100).**')
    rv_rows = [[p, c, f'{n(r["v"])} × {f(r["h"],0)} = {f(r["kot"])}', f(r['pot']), f(r['kl']), f(r['ret']), f(r['neto'])]
               for (p, c), r in x['rev'].items() if r['v']]
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'], rv_rows)
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Pendapatan bersih', f'neto produk {f(x["pend"] - x["pd_ik"])} + produk ikutan {f(x["pd_ik"])}', f(x['pend'])],
        ['Beban pokok penjualan', f'produk {f(x["hpp_p"])} + menganggur {f(x["idle"])} + afkir {f(x["afk"])} + ikutan {f(x["hpp_ik"])}', f(x['hpp'])],
        ['Laba kotor', '', f(x['pend'] - x['hpp'])],
        ['Beban penjualan', f'kirim {f(x["kirim"])} + komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + '
         f'penyusutan JUAL {f(x["peny_jual"])} + kerugian piutang ({f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])}) {f(x["bck"])} + olah ikutan {f(x["olah_ik"])}', f(x['bj'])],
        ['Beban umum', f'beban umum tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan {f(x["imbal"])} + '
         f'amortisasi dibayar di muka {f(PP[t]["amort"])}', f(x['bu'])],
        ['Lain-lain', f'laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(x["lain_in"])}', f(x['lain'])],
        ['Laba usaha', '', f(x['ebit'])], ['Penyusutan total', 'aset tetap + hak guna', f(x['peny_tot'])], ['EBITDA', '', f(x['ebitda'])],
        ['Beban keuangan bersih', f'bunga KI {f(x["ki0"])} × {n(BUNGA[KI])} ÷ 12 = {f(x["bunga_ki"])} + bunga RK {f(x["rk0"])} × {n(BUNGA[RK])} ÷ 12 = {f(x["bunga_rk"])} + '
         f'bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(x["pdpt_bunga"])}', f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])],
        ['PPh tahun berjalan', f'max(0; LSP kumulatif + koreksi kumulatif = {f(x["pkp"])}) × {n(TPPH)}', f(x['pph_ytd'])],
        ['Beban pajak kini', 'PPh tahun berjalan − bulan lalu', f(x['pph'])],
        ['Laba bersih = laba komprehensif', '', f(x['lb'])]])
    w('**Pajak dan modal kerja (K-80..K-96).**')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['PPN keluaran', f'(neto kanal {f(sum(x["neto_c"].values()))} + ikutan {f(x["pd_ik"])}) × {n(TPPN)}', f(x['ppn_k'])],
        ['Dasar pembelian non-bahan', f'beban umum {f(x["ga_tot"])} + overhead tunai {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + olah ikutan {f(x["olah_ik"])}', f(x['dasar_lain'])],
        ['PPN masukan', f'(bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × {n(TPPN)} × {n(PMASUK)}', f(x['ppn_m'])],
        ['Setoran PPN', f'kurang bayar bulan lalu max(0; {f(x["ppn_awal"])})', f(x['setor'])],
        ['Saldo PPN (bertanda)', f'{f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])}', f(x['ppn_akhir'])],
        ['Utang PPh (bertanda)', f'{f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])}', f(x['pph_akhir'])],
        ['Piutang', ' + '.join(f'{f(x["neto_c"][c])} × (1 + {n(PKENA[c])} × {n(TPPN)}) × {n(g("L1.14.DSO", c=c))} ÷ {DAYS[t]}' for c in C), f(sum(x['piut'].values()))],
        ['Cadangan kerugian', '', f(sum(x['ckpn'].values()))],
        ['Persediaan', f'bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + jadi {f(x["pers_j"])} + ikutan {f(x["pers_i"])}', f(x['pers_b'] + x['pers_w'] + x['pers_j'] + x['pers_i'])],
        ['Biaya dibayar di muka', f'{f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − {f(PP[t]["amort"])}', f(x['prepaid'])],
        ['Aset modal kerja', 'piutang − cadangan + persediaan + dibayar di muka', f(x['mka'])],
        ['Utang usaha bahan', f'{f(x["beli_b"])} × (1 + {n(TPPN)} × {n(PMASUK)}) × 20 ÷ {DAYS[t]}', f(x['ub'])],
        ['Utang lain-lain', f'{f(x["dasar_lain"])} × (1 + {n(TPPN)} × {n(PMASUK)}) × 20 ÷ {DAYS[t]}', f(x['ul'])],
        ['Akrual', f'({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {n(HAKR)} ÷ {DAYS[t]}', f(x['akr'])],
        ['Utang THR / gaji / BPJS / bonus', f'{f(x["thr"])} / {f(x["ug"])} / {f(x["ubp"])} / {f(x["bon"])}', f(x['thr'] + x['ug'] + x['ubp'] + x['bon'])],
        ['Liabilitas imbalan kerja', f'{f(x["imb0"])} + {f(x["imbal"])} − pesangon {f(x["pesangon"])}', f(x['imb'])],
        ['Liabilitas modal kerja', 'termasuk saldo PPN dan utang PPh bertanda', f(x['mkl'])]])
    w('**Aset tetap, sewa, arus kas, neraca (K-60..K-72, K-102, K-103).**')
    tb(['Aset', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Penyusutan', 'Capex', 'Laba lepas'],
       [[a, f(d['h']), f(d['ak']), f(d['adp']), f(d['peny']), f(d['capex']), f(d['laba'])] for a in A for d in [FA[t][a]]])
    ls = LS[t]
    w(f'Sewa: nilai kini = {f(ls["pv"])} (anuitas di muka); tambah {f(ls["tambah"])}, bunga {f(ls["bunga"])}, bayar {f(ls["bayar"])}, liabilitas akhir {f(ls["liab"])}, '
      f'penyusutan hak guna {f(ls["peny"])}, aset hak guna akhir {f(ls["rou"])}.')
    w()
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Arus kas operasi', f'laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba lepas {f(x["laba_lepas"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas MK ({f(x["mkl"])} − {f(x["mkl0"])})', f(x['op'])],
        ['Arus kas investasi', f'hasil lepas {f(x["hasil"])} − capex {f(x["capex"])}', f(x['inv'])],
        ['Pendanaan sebelum revolver', f'− angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["dividen"])}', f(x['fin0'])],
        ['Kas sebelum revolver', f'{f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])}', f(x['kas_pre'])],
        ['Penarikan (pelunasan) revolver', f'kas minimum {f(KAS_MIN,0)}, saldo RK awal {f(x["rk0"])}', f(x['rv'])],
        ['Arus kas pendanaan', '', f(x['fin'])], ['Arus kas bersih', '', f(x['op'] + x['inv'] + x['fin'])],
        ['Kas akhir', f'(cek metode langsung: {f(x["kas_langsung"])})', f(x['kas'])],
        ['Jumlah aset', f'kas + MK {f(x["mka"])} + aset tetap neto {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + hak guna {f(x["rou"])}', f(x['aset'])],
        ['Jumlah liabilitas', f'MK {f(x["mkl"])} + KI {f(x["ki"])} + RK {f(x["rk"])} + sewa {f(x["liab_sewa"])}', f(x['liab'])],
        ['Ekuitas', f'modal {f(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["dividen"])}) {f(x["sl"])}', f(x['ek'])],
        ['Aset − liabilitas − ekuitas', '', f(x['aset'] - x['liab'] - x['ek'])]])

w('## 4. Ringkasan kunci (dibulatkan, `kunci.csv`)')
w()
ids = [r['id'] for r in rd(OUT + '/POS-LAPORAN.csv')]
ku = {(r['pos'], r['periode']): r['nilai'] for r in rd(OUT + '/kunci.csv')}
tb(['Pos'] + T, [[id_] + [f(int(ku[(id_, t)]), 0) for t in T] for id_ in ids])
w('## 5. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)')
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
