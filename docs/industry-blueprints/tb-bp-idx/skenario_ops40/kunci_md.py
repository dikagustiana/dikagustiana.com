# Membangkitkan KUNCI.md OPS-40 dari hitung.py (hitung tangan penyusun): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops40/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"
    if '.' in s: s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def r0(x): return f(x, 0)
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def jml(vals, d=2): return ' + '.join(f(v_, d) for v_ in vals)

w('# KUNCI OPS-40: skenario rekaan gudang berpendingin (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-40, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'serta pola format dan pola hitung lapis umum dari contoh PRD-01 dan PRD-03. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. '
  'Semua angka adalah data rekaan; bisnisnya tidak nyata.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Hitungan pendamping: `/home/claude/skenario_ops40/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah gudang berpendingin rekaan menjual kapasitas simpan per **palet-hari**. Ada tiga tipe posisi: **posisi palet dingin** (1.200 posisi; pekerja harian dibayar per jam), '
  '**posisi palet beku** (800 posisi; pekerja borongan per palet-hari) dan **area dedicated** (400 posisi; pekerja bulanan). '
  'Tiga pelanggan: **pelanggan kontrak** (tarif kontrak dengan diskon, minimum charge di posisi beku, bayar 30 hari), **pelanggan spot** (tarif lebih tinggi, bayar 14 hari, komisi 2%, 90% penjualan kena PPN) '
  'dan **pelanggan dedicated** (menyewa tetap 300 posisi area dedicated dengan sewa area per posisi per bulan, bayar di muka). '
  'Selain simpan, gudang menjual empat layanan: handling masuk, handling keluar, blasting (pembekuan cepat per kg) dan jasa tambahan.')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Februari ramai: 40 posisi dingin tidak dapat dipakai karena mesin pendingin diperbaiki, permintaan posisi dingin melebihi kapasitas, '
  'sehingga dipenuhi pro rata dan sebagian ditolak. Januari dan Maret okupansi total di bawah okupansi normal 80%, sehingga timbul beban kapasitas menganggur. '
  'Maret: posisi beku tutup 2 hari dan area dedicated 1 hari; palet-hari pelanggan kontrak di posisi beku jatuh di bawah minimum charge. '
  'Upah naik 4% mulai Februari; inflasi 0,4%, 0,3%, 0,5%. Rak dan pendingin baru dibeli Januari dan Februari, siap pakai Februari. Forklift disewa mulai Februari (PSAK 116). '
  'Kendaraan operasional dijual Maret. THR dibayar Maret. Pelanggan dedicated membayar di muka Rp90 jt di Januari untuk 3 bulan; pelanggan kontrak Rp60 jt di Maret untuk 2 bulan. '
  'Uang jaminan: diterima dari pelanggan spot (Januari), dikembalikan ke pelanggan kontrak (Februari), dipotong dari pelanggan spot (Maret). '
  'Kas lebih di Januari melunasi rekening koran; dividen di Maret membuat rekening koran ditarik lagi. Semua input skenario (L1.17) kosong, tanpa valas, semua blok K-17 kosong.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[t, DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), n(IINF[t], 12), pc(NAIK_UPAH[i]), n(IUPAH[t])] for i, t in enumerate(T)])
w('### Tipe posisi (K-20, K-23, K-23a, K-24, K-28)')
tb(['Tipe', 'Posisi terpasang', 'Tidak dapat dipakai Jan/Feb/Mar', 'Hari tidak buka Jan/Feb/Mar', 'Luas per posisi (m²)', 'Lama simpan (hari)', 'Berat per palet (kg)',
    'Porsi blast', 'Jasa tambahan per palet-hari', 'Jam orang per palet handling', 'Jam kompresor per palet-hari', 'Refrigeran per palet-hari (kg)', 'kWh per palet-hari', 'Basis upah'],
   [[tp, POSISI[tp], ' / '.join(str(x_) for x_ in POSISI_TUTUP.get(tp, [0, 0, 0])), ' / '.join(str(x_) for x_ in HARI_TUTUP.get(tp, [0, 0, 0])),
     n(LUAS[tp]), LAMA[tp], KG_PALET[tp], pc(PORSI_BLAST.get(tp, 0)), n(JASA_POSISI[tp]), n(JAM_ORANG_PALET[tp]), n(JAM_KOMPRESOR[tp]),
     n(REFRIGERAN[tp]), n(KWH_POSISI[tp]), BASIS[tp]] for tp in TP])
w(f'Putaran jual = 1. Batch blast {r0(KG_BATCH)} kg dalam {JAM_BATCH} jam, jadi {n(KG_JAM)} kg per jam. Jam kerja per orang per hari {JAM_ORANG_HARI}; pekerja harian dan borongan {HC_HARIAN} orang (pembanding saja). '
  f'Okupansi normal {pc(OKUP_NORMAL)}. Porsi biaya bersama 100%.')
w()
w('### Permintaan, tarif, minimum, potongan, klaim (K-10..K-12, K-21, K-22)')
tb(['Tipe', 'Pelanggan', 'Palet-hari diminta Jan / Feb / Mar', 'Tarif per palet-hari', 'Sewa area per posisi per bulan', 'Minimum charge (palet-hari)', 'Posisi disewa tetap', 'Diskon kontrak', 'Klaim suhu', 'Klaim kehilangan'],
   [[tp, c, ' / '.join(r0(x_) for x_ in MINTA[(tp, c)]), r0(TARIF[(tp, c)]), r0(SEWA_AREA.get((tp, c), 0)), r0(MIN_CHARGE.get((tp, c), 0)),
     POSISI_TETAP.get((tp, c), 0), pc(DISKON.get((tp, c), 0)), pc(KLAIM_SUHU.get((tp, c), 0)), pc(KLAIM_HILANG.get((tp, c), 0))] for (tp, c) in MINTA])
w('Kombinasi tipe × pelanggan yang tidak tercantum tidak punya permintaan, tarif, atau minimum (kosong).')
w()
w('### Layanan dan pelanggan (K-15, K-18, K-19, K-19a, K-40, K-41, K-80, K-90)')
tb(['Pelanggan', 'Tarif handling masuk', 'Tarif handling keluar', 'Tarif blasting per kg', 'Tarif jasa tambahan', 'Ongkos kirim per palet-hari', 'Komisi', 'Porsi kena PPN', 'Hari piutang', 'Cadangan kerugian', 'Hari belum bernota', 'Beban penjualan khusus Jan / Feb / Mar'],
   [[c, r0(TARIF_Q[HM][c]), r0(TARIF_Q[HK][c]), r0(TARIF_Q[BL][c]), r0(TARIF_Q[JT][c]), KIRIM.get(c, 0), pc(KOMISI.get(c, 0)), pc(PKENA[c]), DSO[c], pc(CKPN_PCT[c]),
     HARI_BELUM_TAGIH.get(c, 0), ' / '.join(r0(x_) for x_ in BEBAN_JUAL_LAIN.get(c, [0, 0, 0]))] for c in C])
w('Pembayaran di muka: pelanggan dedicated Rp90.000.000 diterima Januari, masa 3 bulan; pelanggan kontrak Rp60.000.000 diterima Maret, masa 2 bulan. '
  'Uang jaminan: pelanggan spot menyetor Rp10.000.000 (Januari); Rp5.000.000 dikembalikan ke pelanggan kontrak (Februari); Rp3.000.000 dipotong dari pelanggan spot (Maret). '
  f'Promosi dasar Rp{r0(PROMOSI)} × indeks inflasi. Listing pelanggan kontrak Rp3.000.000 di Januari dan Maret.')
w()
w('### Bahan dan energi (K-24..K-28)')
tb(['Bahan', 'Pemakaian', 'Harga Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Harga rata-rata awal', 'Saldo awal'],
   [[PB, f'{n(PEMBUNGKUS)} rol per palet handling masuk', ' / '.join(r0(x_) for x_ in HARGA_LOKAL[PB]), DIOB[PB], r0(O['stok'][PB]), r0(O['hrg'][PB]), r0(O['bahan'][PB])],
    [RF, 'kg per palet-hari menurut tipe (tabel tipe)', ' / '.join(r0(x_) for x_ in HARGA_LOKAL[RF]), DIOB[RF], r0(O['stok'][RF]), r0(O['hrg'][RF]), r0(O['bahan'][RF])]])
w(f'Listrik: tarif Rp{r0(TARIF_LISTRIK)} per kWh (harga Des 2026, × indeks inflasi); ruang blast {n(KWH_KG_BLAST)} kWh per kg.')
w()
w('### Upah dan pool (K-29..K-33, K-52)')
w(f'Tarif jam harian Rp{r0(TARIF_JAM)}; tarif borongan posisi beku Rp{TARIF_BORONG[BK]} per palet-hari terjual; tarif borongan layanan: handling masuk Rp{r0(TARIF_BORONG_Q[HM])} per palet, blasting Rp{TARIF_BORONG_Q[BL]} per kg (semua dasar Des 2026, × indeks upah).')
w()
tb(['No', 'Pool', 'Dasar per bulan (harga awal)', 'Tarif per satuan basis', 'Porsi variabel', 'Basis alokasi'],
   [[i + 1, g_, r0(POOL_DASAR[g_]) if g_ in POOL_DASAR else 'dari SDM / penyusutan', r0(POOL_TARIF[g_]) if g_ in POOL_TARIF else 'kosong',
     pc(POOL_VAR.get(g_, 0)), {'jo': 'jam orang', 'ja': 'jam alat', 'ph': 'palet-hari terjual', 'luas': 'luas tersedia'}[POOL_BASIS[g_]]] for i, g_ in enumerate(G)])
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], r0(GP[k]), r0(TJ[k]), pc(LEMBUR.get(k, 0)), FTHR[k], FBON[k], r0(O['thr'][k]), r0(O['gaji'][k]), r0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. Utang THR awal = orang × (gaji pokok + tunjangan) × 9 ÷ 12 (akrual April sampai Desember 2026). '
  f'BPJS: Kesehatan {pc(TKES)} (batas {r0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {r0(BJP)}). '
  f'Hari gaji belum dibayar {HBG}; hari BPJS belum disetor {HBB}; hari akrual {HAKR}. Imbalan kerja Rp{r0(IMBAL)} per bulan; pesangon Rp6.000.000 di Februari; '
  'pengukuran kembali (rugi aktuaria) Rp5.000.000 di Maret.')
w()
w('### Beban umum, aset, sewa, pendanaan, pajak')
w('Beban umum dasar per bulan (departemen keuangan dan umum): ' + '; '.join(f'{k_.split(".")[-1]} {r0(v_)}' for k_, v_ in GA.items()) +
  f'. Biaya bersama grup Rp{r0(BIAYA_BERSAMA)} per bulan, porsi entitas {pc(PORSI_ENTITAS)}. Provisi: beban Rp6.000.000 di Januari, pemakaian Rp2.500.000 di Maret.')
w()
tb(['Aset', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga perolehan awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], r0(AS[a_][2]), AS[a_][3] or '-', r0(AS[a_][4]), r0(AS[a_][5]),
     'capex Jan 200.000.000, Feb 100.000.000; siap pakai Feb' if a_ in SIAP else ('dilepas Maret, hasil 150.000.000' if a_ in LEPAS else '')] for a_ in A])
w(f'Sewa forklift (tujuan PABRIK): mulai {SEWA_MULAI}, {SEWA_MASA} bulan, Rp{r0(SEWA_BAYAR)} per bulan dibayar di muka, diskonto {pc(SEWA_DISK)} per tahun. '
  f'Biaya dibayar di muka: saldo awal Rp{r0(O["prepaid"])}; pembayaran Rp24.000.000 di Januari; masa manfaat {MASA_MANFAAT} bulan. '
  f'Kredit investasi Rp{r0(O["pinjaman"]["kredit investasi"])} bunga {pc(BUNGA["kredit investasi"])}, angsuran Rp{r0(ANGSURAN)} per bulan. '
  f'Rekening koran saldo awal Rp{r0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp{r0(PLAFON)}; kas minimum Rp{r0(KAS_MIN)}. '
  f'PPN {pc(TPPN)}, porsi PPN masukan {pc(PMASUK)}. PPh badan {pc(TPPH)}, koreksi fiskal Rp{r0(KOREKSI)} per bulan, PPh 25 Rp{r0(PPH25)} per bulan, pelunasan PPh 29 Rp15.000.000 di Maret. '
  f'Saldo aset pajak tangguhan akhir bulan: {" / ".join(r0(x_) for x_ in DTA)} (awal {r0(O["dta"])}). Pendapatan bunga Rp{r0(PDPT_BUNGA)} per bulan; lain-lain Rp1.000.000 di Februari; dividen Rp300.000.000 di Maret. '
  f'Hari utang bahan {DPO_B}; hari utang lain-lain {DPO_L}.')
w()
w('### Neraca pembuka 31 Des 2026 (K-02)')
tb(['Pos', 'Nilai'], [
    ['Kas', f(O['kas'])], ['Piutang usaha (kontrak / spot / dedicated)', ' / '.join(r0(O['piutang'][c]) for c in C)],
    ['Cadangan kerugian piutang', ' / '.join(r0(O['ckpn'][c]) for c in C)],
    ['Persediaan bahan (pembungkus + refrigeran)', f'{r0(O["bahan"][PB])} + {r0(O["bahan"][RF])} = {r0(sum(O["bahan"].values()))}'],
    ['Aset kontrak (kontrak / spot / dedicated)', ' / '.join(r0(O['aset_kontrak'][c]) for c in C)],
    ['Biaya dibayar di muka', f(O['prepaid'])], ['Aset pajak tangguhan', f(O['dta'])],
    ['Aset tetap neto', f'{r0(sum(AS[a_][4] for a_ in A))} − {r0(sum(AS[a_][5] for a_ in A))} = {r0(OPEN["fa"])}'],
    ['**Jumlah aset**', f'**{f(OPEN["aset"])}**'],
    ['Utang usaha bahan / utang lain-lain / akrual', f'{r0(O["utang_bahan"])} / {r0(O["utang_lain"])} / {r0(O["akrual"])}'],
    ['Utang THR / gaji / BPJS / bonus', f'{r0(sum(O["thr"].values()))} / {r0(sum(O["gaji"].values()))} / {r0(sum(O["bpjs"].values()))} / 0'],
    ['Liabilitas imbalan kerja / provisi', f'{r0(O["imbalan"])} / {r0(O["provisi"])}'],
    ['Utang PPN / utang PPh', f'{r0(O["ppn"])} / {r0(O["pph"])}'],
    ['Pendapatan diterima di muka (dedicated)', r0(O['muka'][DC])],
    ['Uang jaminan (kontrak / spot / dedicated)', ' / '.join(r0(O['deposit'][c]) for c in C)],
    ['Liabilitas modal kerja', f(OPEN['mkl'])],
    ['Pinjaman (kredit investasi + rekening koran)', r0(sum(O['pinjaman'].values()))],
    ['**Jumlah liabilitas**', f'**{f(OPEN["liab"])}**'], ['Modal disetor', f(O['modal'])],
    ['Saldo laba (penyeimbang)', f'{f(OPEN["aset"])} − {f(OPEN["liab"])} − {f(O["modal"])} = **{f(O["saldo_laba"])}**']])

w('## 3. Besaran tetap per palet-hari (K-23, K-23a)')
w()
tb(['Tipe', 'Handling masuk = keluar (palet per palet-hari)', 'Blasting (kg per palet-hari)', 'Jasa tambahan', 'Jam orang per palet-hari', 'Jam ruang blast per palet-hari', 'Jam alat per palet-hari'],
   [[tp, f'1 ÷ {LAMA[tp]} = {n(INT[HM][tp])}', f'1 ÷ {LAMA[tp]} × {n(PORSI_BLAST.get(tp, 0))} × {KG_PALET[tp]} = {n(INT[BL][tp])}', n(INT[JT][tp]),
     f'{n(JAM_ORANG_PALET[tp])} × 2 ÷ {LAMA[tp]} = {n(JO_UNIT[tp])}', f'{n(INT[BL][tp])} ÷ {n(KG_JAM)} = {n(JA_BLAST[tp])}',
     f'{n(JAM_KOMPRESOR[tp])} + {n(JA_BLAST[tp])} = {n(JA_UNIT[tp])}'] for tp in TP])
w(f'Liabilitas sewa awal (K-64) = {r0(SEWA_BAYAR)} × (1 − (1 + {n(r)})^−{SEWA_MASA}) ÷ {n(r)} × (1 + {n(r)}) = **{f(PV)}**; penyusutan hak guna = {f(PV)} ÷ {SEWA_MASA} = {f(PV / SEWA_MASA)} per bulan.')
w()

for i, t in enumerate(T):
    x = R[t]; v = V[t]; co = CO[t]; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]
    w(f'## {4 + i}. {NB[t]} 2027 ({D} hari, indeks inflasi {n(I, 12)}, indeks upah {n(U)})')
    w()
    w('### a. Kapasitas, terjual, ditagih (K-20..K-22)')
    tb(['Tipe', 'Posisi tersedia', 'Hari jual', 'Kapasitas', 'Permintaan', 'Terjual', 'Ditolak', 'Okupansi', 'Luas tersedia'],
       [[tp, f'{POSISI[tp]} − {POSISI_TUTUP.get(tp, [0,0,0])[i]} = {v["sedia"][tp]}', f'{D} − {HARI_TUTUP.get(tp, [0,0,0])[i]} = {v["hjual"][tp]}',
         f'{v["sedia"][tp]} × {v["hjual"][tp]} = {r0(v["kap"][tp])}', r0(v['minta_t'][tp]), f(v['jual_t'][tp]), f(v['minta_t'][tp] - v['jual_t'][tp]),
         pc(v['okup_t'][tp]), f'{v["sedia"][tp]} × {n(LUAS[tp])} = {n(v["luas"][tp])}'] for tp in TP])
    w(f'Okupansi total = {f(v["ph_tot"])} ÷ {r0(sum(v["kap"].values()))} = **{n(v["okup"], 9)}**. Faktor serap (K-31) = min(1; {n(v["okup"], 9)} ÷ {n(OKUP_NORMAL)}) = **{n(v["fs"], 9)}**.')
    w()
    rows = []
    for (tp, c) in MINTA:
        m_ = v['minta'][(tp, c)]
        js = f(m_) if v['minta_t'][tp] <= v['kap'][tp] else f'{r0(m_)} × {r0(v["kap"][tp])} ÷ {r0(v["minta_t"][tp])} = {f(v["jual"][(tp, c)])}'
        ms = f'{r0(MIN_CHARGE.get((tp, c), 0))} + {POSISI_TETAP.get((tp, c), 0)} × {v["hjual"][tp]} = {r0(v["mint"][(tp, c)])}'
        rows.append([tp, c, r0(m_), js, ms, f'max = **{f(v["tagih"][(tp, c)])}**'])
    tb(['Tipe', 'Pelanggan', 'Diminta', 'Terjual', 'Minimum ditagih', 'Ditagih'], rows)
    w('### b. Pendapatan penyimpanan (K-10..K-14)')
    rows = []
    for (tp, c) in MINTA:
        r_ = x['rev'][(tp, c)]
        ts = f'{r0(TARIF[(tp, c)])} + {r0(SEWA_AREA.get((tp, c), 0))} ÷ {D} = {f(r_["tef"])}' if (tp, c) in SEWA_AREA else r0(r_['tef'])
        rows.append([tp, c, ts, f'{f(v["tagih"][(tp, c)])} × tarif = {f(r_["kot"])}', f'× {pc(DISKON.get((tp, c), 0))} = {f(r_["pot"])}',
                     f'({f(r_["kot"])} − {f(r_["pot"])}) × {pc(r_["kp"])} = {f(r_["kl"])}', f'**{f(r_["neto"])}**'])
    tb(['Tipe', 'Pelanggan', 'Tarif efektif', 'Pendapatan kotor', 'Potongan', 'Klaim', 'Neto'], rows)
    w('### c. Layanan tambahan (K-15, K-23)')
    rows = []
    for q in Q:
        for c in C:
            parts = [f'{f(v["jual"][(tp, c)])} × {n(INT[q][tp])}' for tp in TP if v['jual'][(tp, c)] and INT[q][tp]]
            if not parts: continue
            rows.append([q, c, ' + '.join(parts) + f' = {f(v["vol"][q][c])}', r0(TARIF_Q[q][c]), f(x['lay'][q][c])])
    tb(['Lini', 'Pelanggan', 'Volume (terjual × intensitas)', 'Tarif', 'Pendapatan'], rows)
    w('Volume per lini: ' + '; '.join(f'{q} {f(v["vol_q"][q])}' for q in Q) + '.')
    w()
    tb(['Pelanggan', 'Neto penyimpanan', 'Layanan', 'Pendapatan neto pelanggan (K-16)'],
       [[c, f(x['simpan_c'][c]), f(x['lay_c'][c]), f'**{f(x["neto_c"][c])}**'] for c in C])
    w(f'**Pendapatan bersih** = {jml(x["neto_c"].values())} = **{f(x["pend"])}**.')
    w()
    w('### d. Pembayaran di muka, uang jaminan, aset kontrak (K-18, K-19, K-19a)')
    tb(['Pelanggan', 'Diterima di muka: awal + terima − diperhitungkan = akhir', 'Uang jaminan: awal + terima − kembali − potong = akhir', 'Aset kontrak: neto penyimpanan × hari ÷ hari kalender'],
       [[c, f'{r0(x["muka0"][c])} + {r0(x["terima"][c])} − {r0(x["diakui"][c])} = **{r0(x["muka"][c])}**',
         f'{r0(x["dep0"][c])} + {r0(x["dpt"][c])} − {r0(x["dpk"][c])} − {r0(x["dpp"][c])} = **{r0(x["dep"][c])}**',
         f'{f(x["simpan_c"][c])} × {HARI_BELUM_TAGIH.get(c, 0)} ÷ {D} = **{f(x["ak"][c])}**'] for c in C])
    w('Yang diperhitungkan = jumlah (penerimaan ÷ masa) untuk penerimaan yang masanya masih berjalan: ' +
      '; '.join(f'{c}: ' + (' + '.join(f'{r0(val)} ÷ {MASA_MUKA[cc]}' for (cc, tj), val in TERIMA_MUKA.items() if cc == c and mi(tj) <= mi(t) < mi(tj) + MASA_MUKA[cc]) or '0') + f' = {r0(x["diakui"][c])}' for c in C) + '. Saldo pembuka tidak ikut diperhitungkan.')
    w()
    w('### e. Jam orang, jam alat, bahan, energi (K-23a..K-28)')
    tb(['Tipe', 'Jam orang', 'Jam alat', 'Refrigeran (kg)', 'Biaya refrigeran', 'Energi langsung'],
       [[tp, f'{f(v["jual_t"][tp])} × {n(JO_UNIT[tp])} = {f(v["jo"][tp])}', f'{f(v["jual_t"][tp])} × {n(JA_UNIT[tp])} = {f(v["ja"][tp])}',
         f'× {n(REFRIGERAN[tp])} = {n(USE_T[t][tp], 4)}', f(co['bahan_t'][tp]),
         f'{f(v["jual_t"][tp])} × {n(KWH_POSISI[tp])} × {r0(TARIF_LISTRIK)} × {n(I, 12)} = {f(co["en_t"][tp])}'] for tp in TP])
    w(f'Jumlah jam orang {f(v["jo_tot"])}; jumlah jam alat {f(v["ja_tot"])}; kebutuhan operator (memo) = {f(v["jo_tot"])} ÷ ({JAM_ORANG_HARI} × {v["hk"]}) = {n(v["hc_butuh"], 2)} orang. '
      f'Energi blasting = {f(v["vol_q"][BL])} kg × {n(KWH_KG_BLAST)} × {r0(TARIF_LISTRIK)} × {n(I, 12)} = {f(co["en_q"][BL])}. '
      f'Pembungkus = {f(v["vol_q"][HM])} palet × {n(PEMBUNGKUS)} = {n(USE_Q[t], 4)} rol.')
    w()
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, n(h['sq'], 4), n(h['use'], 4), f'{n(h["use_n"], 4)} × {DIOB[m]} ÷ {D} = {n(h["target"], 4)}',
                     f'max(0; {n(h["use"], 4)} + {n(h["target"], 4)} − {n(h["sq"], 4)}) = {n(h["beli"], 4)}', f'× {r0(h["h"])} = {f(h["beli_rp"])}',
                     f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({n(h["sq"], 4)} + {n(h["beli"], 4)}) = {f(h["avg"], 4)}', f(h['use_rp']),
                     f'{n(h["eq"], 4)} / **{f(h["ev"])}**'])
    tb(['Bahan', 'Stok awal', 'Pemakaian', 'Target stok akhir', 'Pembelian (satuan)', 'Pembelian (Rp)', 'Harga rata-rata', 'Pemakaian (Rp)', 'Stok akhir / saldo akhir'], rows)
    w('### f. SDM (K-50..K-58)')
    lg = SD[t]['LANGSUNG']
    w(f'Upah harian = jam orang tipe JAM {f(v["jo"][DG])} × {r0(TARIF_JAM)} × {n(U)} = {f(lg["harian"])}. '
      f'Borongan tipe = {f(v["jual_t"][BK])} × {TARIF_BORONG[BK]} × {n(U)} = {f(lg["borong"])}. '
      f'Borongan layanan = ({f(v["vol_q"][HM])} × {r0(TARIF_BORONG_Q[HM])} + {f(v["vol_q"][BL])} × {TARIF_BORONG_Q[BL]}) × {n(U)} = {f(lg["borong_q"])}. '
      f'**Upah harian dan borongan** = **{f(lg["upah_hb"])}**.')
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji bulanan', 'Harian/borongan', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'],
       [[k, f(SD[t][k]['dasar'], 0), f'{HC[k]} × dasar × {n(1 + LEMBUR.get(k, 0))} = {f(SD[t][k]["gaji"])}', f(SD[t][k]['upah_hb']), f(SD[t][k]['thr']), f(SD[t][k]['bon']),
         f(SD[t][k]['bpjs']), f'**{f(SD[t][k]["tot"])}**', f'× {HBG} ÷ {D} = {f(SD[t][k]["ug"])}', f'× {HBB} ÷ {D} = {f(SD[t][k]["ub"])}',
         f(SD[t][k]['thr_ak']), f(SD[t][k]['bon_ak'])] for k in K])
    w('THR = orang × dasar × faktor ÷ 12; bonus sama dengan faktor bonus; BPJS = orang × (min(dasar; batas Kes) × 4% + dasar × (JHT + JKK + JKM) + min(dasar; batas JP) × 2%). '
      + (f'THR dibayar bulan ini: {f(sum(SD[t][k]["thr_bayar"] for k in K))} (saldo awal + akrual).' if int(t[-2:]) == BULAN_THR else ''))
    w()
    w('### g. Pool, faktor serap, beban pokok (K-29..K-37)')
    rows = []
    for g_ in G:
        asal = (f'{r0(POOL_DASAR[g_])} × {n(I, 12)}' if g_ in POOL_DASAR else ('biaya SDM' if g_ in G[:2] else f'penyusutan aset PABRIK {f(co["peny_pabrik"] - LS[t]["peny"])} + hak guna {f(LS[t]["peny"])}'))
        rows.append([g_, f'{asal} = {f(co["pool"][g_])}', f'× {pc(POOL_VAR.get(g_, 0))} = {f(co["var"][g_])}', f(co['tet'][g_]), f(co['serap'][g_]), f(co['tet'][g_] - co['serap'][g_])] +
                    [f(co['alok'][tp][g_]) for tp in TP])
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap terserap (× faktor serap)', 'Menganggur'] + [f'Alokasi {tp}' for tp in TP], rows)
    w(f'**Beban kapasitas menganggur** = **{f(co["idle"])}**. Bagian mengikuti kegiatan (K-29a): listrik fasilitas {r0(POOL_TARIF["listrik fasilitas"])} × {f(v["ja_tot"])} × {n(I, 12)} = {f(co["gerak"]["listrik fasilitas"])}; '
      f'air dan utilitas {POOL_TARIF["air dan utilitas"]} × {f(v["ph_tot"])} × {n(I, 12)} = {f(co["gerak"]["air dan utilitas"])}; pemeliharaan peralatan 0.')
    w()
    tb(['Tipe', 'Bahan', 'Upah langsung (SDM LANGSUNG × porsi jam orang)', 'Energi', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Overhead tipe', 'Beban pokok tipe'],
       [[tp, f(co['bahan_t'][tp]), f'{f(lg["tot"])} × {f(v["jo"][tp])} ÷ {f(v["jo_tot"])} = {f(co["upah"][tp])}', f(co['en_t'][tp]), f(co['ovh_alok'][tp]),
         f(co['ovh_gerak'][tp]), f(co['ovh'][tp]), f'**{f(co["hpp_t"][tp])}**'] for tp in TP])
    tb(['Lini layanan', 'Bahan', 'Energi', 'Beban pokok layanan'], [[q, f(co['bahan_q'][q]), f(co['en_q'][q]), f'**{f(co["hpp_q"][q])}**'] for q in Q])
    w(f'**Beban pokok penjualan** = {f(sum(co["hpp_t"].values()))} + {f(sum(co["hpp_q"].values()))} + {f(co["idle"])} = **{f(co["hpp"])}**. **Laba kotor** = **{f(x["pend"] - x["hpp"])}**.')
    w()
    w('### h. Beban penjualan, beban umum, lain-lain, keuangan (K-40..K-45, K-100)')
    w('Pengiriman = ' + ' + '.join(f'{f(v["jual_c"][c])} × {KIRIM[c]}' for c in KIRIM) + f' = {f(x["kirim"])}. Komisi = {f(x["neto_c"][SP])} × 2% = {f(x["komisi"])}. '
      f'Promosi = {r0(PROMOSI)} × {n(I, 12)} = {f(x["promosi"])}. Listing {f(x["listing"])}. Beban penjualan khusus {f(x["jual_khusus"])}. SDM JUAL {f(SD[t]["JUAL"]["tot"])}. Penyusutan JUAL {f(x["peny_jual"])}.')
    w()
    tb(['Pelanggan', 'Dasar tagihan (neto − diperhitungkan)', 'Piutang (K-90)', 'Cadangan'],
       [[c, f'{f(x["neto_c"][c])} − {r0(x["diakui"][c])} = {f(x["tagihan"][c])}', f'× (1 + {n(PKENA[c])} × {n(TPPN)}) × {DSO[c]} ÷ {D} = {f(x["piut"][c])}',
         f'× {pc(CKPN_PCT[c])} = {f(x["ckpn"][c])}'] for c in C])
    w(f'Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = {f(x["bck"])}. **Beban penjualan** = **{f(x["bj"])}**.')
    w()
    w(f'Beban umum tunai = ({jml(GA.values(), 0)}) × {n(I, 12)} = {f(x["ga_tot"])}. SDM UMUM {f(SD[t]["UMUM"]["tot"])}. Penyusutan UMUM {f(x["peny_umum"])}. Imbalan kerja {r0(IMBAL)}. '
      f'Amortisasi biaya dibayar di muka {f(PP[t]["amort"])} (saldo {f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − {f(PP[t]["amort"])} = {f(PP[t]["akhir"])}). '
      f'Alokasi biaya bersama = {r0(BIAYA_BERSAMA)} × {n(PORSI_ENTITAS)} = {f(x["bersama"])}. **Beban umum** = **{f(x["bu"])}**.')
    w()
    w(f'Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {r0(LAIN_LAIN.get(t, 0))} + uang jaminan dipotong {r0(x["dep_potong"])} − beban provisi {r0(x["prov_beban"])} = **{f(x["lain"])}**. '
      f'**Laba usaha** = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**.')
    w()
    rows = []
    for a_ in A:
        d = FA[t][a_]
        rows.append([a_, f(d['h_awal'], 0), f(d['capex'], 0), f(d['pindah'], 0), f(d['peny']), f(d['h'], 0), f(d['ak']), f(d['adp'], 0),
                     f'hasil {r0(d["hasil"])} − ({r0(d["lepas_h"])} − {f(d["lepas_ak"])}) = {f(d["laba"])}' if d['lepas_h'] else ''])
    tb(['Aset', 'Harga awal', 'Capex', 'Pindah dari AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Pelepasan'], rows)
    ls = LS[t]
    w(f'Sewa: liabilitas awal {f(ls["liab_awal"])} + penambahan {f(ls["tambah"])} + bunga {f(ls["bunga"])} − bayar {f(ls["bayar"])} = {f(ls["liab"])}; hak guna akhir {f(ls["rou"])} (penyusutan {f(ls["peny"])}). '
      f'**Penyusutan total** = **{f(x["peny_tot"])}**; **EBITDA** = **{f(x["ebitda"])}**.')
    w()
    w(f'Bunga kredit investasi = {f(x["ki0"])} × {n(BUNGA["kredit investasi"])} ÷ 12 = {f(x["bunga_ki"])}; bunga rekening koran = {f(x["rk0"])} × {n(BUNGA["rekening koran"])} ÷ 12 = {f(x["bunga_rk"])}; '
      f'bunga sewa {f(ls["bunga"])}; pendapatan bunga {r0(PDPT_BUNGA)}. **Beban keuangan bersih** = **{f(x["keu"])}**. **Laba sebelum pajak** = **{f(x["lsp"])}**.')
    w()
    w('### i. Pajak (K-80..K-87)')
    w(f'Penghasilan kena pajak kumulatif = {f(x["pkp"])} (laba sebelum pajak kumulatif + koreksi {r0(KOREKSI)} × {i + 1}). PPh tahun berjalan = × {n(TPPH)} = **{f(x["pph_ytd"])}**; '
      f'beban pajak kini bulan ini = **{f(x["pph"])}**. Beban pajak tangguhan = {r0(x["dta0"])} − {r0(x["dta"])} = **{f(x["b_tangguh"])}**. '
      f'**Laba bersih** = {f(x["lsp"])} − {f(x["pph"])} − ({f(x["b_tangguh"])}) = **{f(x["lb"])}**. OCI = −{r0(x["ukur"])} = {f(x["oci"])}; **laba komprehensif** = **{f(x["lk"])}**.')
    w()
    w('PPN keluaran: dasar = ' + ' + '.join(f'({f(x["neto_c"][c])} − {r0(x["diakui"][c])} + {r0(x["terima"][c])}) × {n(PKENA[c])}' for c in C) +
      f' = {f(sum(x["dasar_k"].values()))}; × {n(TPPN)} = **{f(x["ppn_k"])}**.')
    w()
    w(f'Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + pool 4–10 tunai {f(x["pool_tunai"])} + energi langsung {f(x["energi"])} + pengiriman {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + beban penjualan khusus {f(x["jual_khusus"])} = **{f(x["dasar_lain"])}**. '
      f'PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + {f(x["capex"])}) × {n(TPPN)} × {n(PMASUK)} = **{f(x["ppn_m"])}**. '
      f'Setoran = {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**. '
      f'Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {r0(PPH25)} − {r0(x["pph29"])} = **{f(x["pph_akhir"])}**.')
    w()
    w('### j. Modal kerja, arus kas, neraca (K-90..K-103)')
    w(f'Utang usaha bahan = {f(x["beli_b"])} × (1 + {n(TPPN)} × {n(PMASUK)}) × {DPO_B} ÷ {D} = {f(x["ub"])}. Utang lain-lain = {f(x["dasar_lain"])} × {n(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {f(x["ul"])}. '
      f'Akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × {HAKR} ÷ {D} = {f(x["akr"])}. '
      f'Liabilitas imbalan kerja = {f(x["imb0"])} + {r0(IMBAL)} − {r0(PESANGON.get(t, 0))} + {r0(x["ukur"])} = {f(x["imb"])}. Provisi = {f(x["prov0"])} + {r0(x["prov_beban"])} − {r0(x["prov_pakai"])} = {f(x["prov"])}.')
    w()
    w(f'**Aset modal kerja** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers_b"])} + aset kontrak {f(sum(x["ak"].values()))} + biaya dibayar di muka {f(x["prepaid"])} '
      f'+ PPN lebih bayar {f(max(F(0), -x["ppn_akhir"]))} + PPh lebih bayar {f(max(F(0), -x["pph_akhir"]))} = **{f(x["mka"])}**.')
    w()
    w(f'**Liabilitas modal kerja** = utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan kerja {f(x["imb"])} '
      f'+ utang PPh {f(max(F(0), x["pph_akhir"]))} + utang PPN {f(max(F(0), x["ppn_akhir"]))} + provisi {f(x["prov"])} + diterima di muka {f(sum(x["muka"].values()))} + uang jaminan {f(sum(x["dep"].values()))} = **{f(x["mkl"])}**.')
    w()
    w(f'**Arus kas operasi** = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} + beban pajak tangguhan ({f(x["b_tangguh"])}) − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset modal kerja ({f(x["mka"])} − {f(x["mka0"])}) '
      f'+ kenaikan liabilitas modal kerja ({f(x["mkl"])} − {f(x["mkl0"])}) − pengukuran kembali {r0(x["ukur"])} = **{f(x["op"])}**.')
    w()
    w(f'**Investasi** = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**. **Pendanaan sebelum rekening koran** = −angsuran {r0(ANGSURAN)} − pokok sewa {f(ls["pokok"])} − dividen {r0(DIVIDEN.get(t, 0))} = **{f(x["fin0"])}**. '
      f'Kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {r0(KAS_MIN)}; saldo rekening koran awal {f(x["rk0"])}; '
      f'penarikan (pelunasan) = **{f(x["rv"])}**. **Pendanaan** = **{f(x["fin"])}**; **arus kas bersih** = **{f(x["op"] + x["inv"] + x["fin"])}**; **kas akhir** = **{f(x["kas"])}**.')
    w()
    w(f'**Jumlah aset** = kas {f(x["kas"])} + aset modal kerja {f(x["mka"])} + aset tetap neto ({f(x["fa_h"], 0)} − {f(x["fa_ak"])}) + AdP {f(x["adp"], 0)} + hak guna {f(x["rou"])} + aset pajak tangguhan {r0(x["dta"])} = **{f(x["aset"])}**. '
      f'**Jumlah liabilitas** = {f(x["mkl"])} + kredit investasi {f(x["ki"])} + rekening koran {f(x["rk"])} + liabilitas sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**. '
      f'**Ekuitas** = modal {r0(O["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {r0(DIVIDEN.get(t, 0))} = {f(x["sl"])}) + akumulasi OCI {f(x["akum_oci"])} = **{f(x["ek"])}**. '
      f'Selisih aset − liabilitas − ekuitas = {f(x["aset"] - x["liab"] - x["ek"])}.')
    w()

w('## 7. Pemeriksaan silang')
w()
w('Semua identitas di bawah bernilai tepat nol pada pecahan penuh (dijalankan oleh `periksa()` di `hitung.py`): ')
w()
seen = []
for t_, nm, val in periksa():
    base = nm
    if base not in seen: seen.append(base)
for nm in seen:
    vals = [val for t_, n_, val in periksa() if n_ == nm]
    w(f'- {nm}: {len(vals)} butir, selisih terbesar {f(max(abs(v_) for v_ in vals))}')
w()
w('Kas metode langsung (pemeriksaan kedua atas kas akhir):')
tb(['Bulan', 'Kas awal', 'Penerimaan', 'Pengeluaran', 'Kas akhir langsung', 'Kas akhir tidak langsung'],
   [[t, f(R[t]['kas0']), f(R[t]['masuk']), f(R[t]['keluar']), f(R[t]['kas_langsung']), f(R[t]['kas'])] for t in T])
w('## 8. Ringkasan kunci')
w()
POS = [('Pendapatan bersih', 'pend'), ('Beban pokok penjualan', 'hpp'), ('Beban penjualan', 'bj'), ('Beban umum', 'bu'), ('Lain-lain', 'lain'), ('Laba usaha', 'ebit'),
       ('Beban keuangan bersih', 'keu'), ('Laba sebelum pajak', 'lsp'), ('Laba bersih', 'lb'), ('Kas', 'kas'), ('Aset modal kerja', 'mka'), ('Liabilitas modal kerja', 'mkl'),
       ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'liab'), ('Ekuitas', 'ek'), ('Arus kas operasi', 'op'), ('Arus kas investasi', 'inv'), ('Arus kas pendanaan', 'fin'),
       ('Saldo PPN', 'ppn_akhir'), ('Utang PPh', 'pph_akhir')]
tb(['Pos'] + [NB[t] for t in T], [[nm] + [f(R[t][k_], 0) for t in T] for nm, k_ in POS])
w('## 9. Akun `HPP` di TB (O.2, revisi 11)')
w()
w('Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).')
w()
kum, bl, br = F(0), F(0), []
for t in T:
    bt, bq = sum(CO[t]['bahan_t'].values()), sum(CO[t]['bahan_q'].values()); kum += bt + bq; bl += R[t]['beli_b']
    br.append([NB[t], f(bt), f(bq), f(bt + bq), f(kum), f"{f(sum(O['bahan'].values()))} + {f(bl)} − {f(R[t]['pers_b'])} = {f(sum(O['bahan'].values()) + bl - R[t]['pers_b'])}"])
tb(['Bulan', 'Refrigeran, semua tipe', 'Bahan pembungkus, handling masuk', 'Dipakai bulan ini', 'Saldo `HPP`', 'Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN`'], br)
w('Kontrol TB di `tulis.py`: jumlah akun neraca nol; jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`. Keduanya tepat pada pecahan penuh tiap bulan.')
w()
w('Tanda di `kunci.csv`: pos laba rugi positif menurut labelnya (beban positif = beban; `L1.15.LAIN` positif = pendapatan); arus kas bertanda; saldo PPN dan utang PPh positif = kurang bayar. '
  'Baris `AKUN:` memakai debit positif dan kredit negatif seperti `tb_awal.csv`; akun laba rugi kumulatif sejak Januari.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
