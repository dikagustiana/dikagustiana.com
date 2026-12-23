# Membangkitkan KUNCI.md OPS-63 dari hitungan pecahan yang sama (hitung.py).
exec(open('/home/claude/skenario_ops63/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def q_(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.'); return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q_(F(x) * 100, 4) + '%'
NB = dict(zip(T, ['Januari', 'Februari', 'Maret'])); H3 = ['Januari', 'Februari', 'Maret']
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def br(label, f, fm=n0): return [label] + [fm(f(t)) for t in T]
def bt(label, f): return [label] + [f(t) for t in T]
s_ = lambda d: sum(d.values())
neg = lambda x: f'({n0(-x)})' if x < 0 else n0(x)

w('# KUNCI OPS-63: skenario rekaan perusahaan jasa TI, engine konsultasi (E8) dan proyek (E7)'); w()
w('Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-63 dan `masukan/` apa adanya, tanpa melihat registry, mesin, atau hasilnya. Koma adalah desimal, titik pemisah ribuan. Pembulatan hanya pada angka yang ditulis: `kunci.csv` rupiah penuh, `kunci_rinci.csv` enam desimal.'); w()
w('## 1. Cerita bisnis'); w()
w('Perusahaan rekaan menjual jam konsultan (T&M), menjual kembali perangkat keras dan lisensi (sebagian sebagai prinsipal, sebagian sebagai agen), mengerjakan satu proyek harga tetap per milestone yang sudah berjalan sejak Oktober 2026, dan memulai satu kontrak layanan terkelola 20 bulan pada Januari 2027. Sepuluh persen jam konsultan dijual ke proyek dan dieliminasi. Januari ramai dan kas masih tebal. Februari sepi: kapasitas kedua engine di bawah normal, bonus dibayar, termin proyek 15% ditagih, sewa ruang proyek dimulai, perangkat lab siap pakai, dan bulan itu rugi. Maret ramai lagi, ada pekerjaan tambah 60 hari orang (80% sah), THR dan dividen dibayar, kendaraan pemasaran dijual dengan laba, dan rekening koran ditarik supaya kas tepat Rp 2 miliar.'); w()

w('## 2. Angka masukan dalam bahasa biasa'); w()
w('Seluruh isian dibaca langsung dari `masukan/isian.csv`; yang utama diringkas di sini.'); w()
tb(['Kalender dan indeks (K-05, K-07)'] + H3, [br('Hari kalender', lambda t: DAYS[t]), br('Hari kerja', lambda t: HK[t]), br('Indeks inflasi', lambda t: IINF[t], lambda z: q_(z, 9)), br('Indeks upah', lambda t: IUP[t], q_)])
tb(['Kelompok SDM', 'Orang', 'Gaji + tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'], [[k, n0(g('L1.9.HC_DASAR', k=k)), n0(g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k)), q_(g('L1.9.FAKTOR_THR', k=k)), q_(g('L1.9.FAKTOR_BONUS', k=k))] for k in K])
tb(['Peran konsultan', 'Porsi orang', 'Tenaga lepas', 'Hari tidak hadir', 'Jam lembur', 'Jam per jam konsultasi', 'Jam per perangkat', 'Jam per lisensi'],
   [[r, pc(g(L3 + 'PORSI_PERAN_E8', r=r)), n0(g(L3 + 'HC_HARIAN_E8', r=r)), q_(g(L3 + 'HARI_ABSEN_E8', r=r)), n0(g(L3 + 'JAM_LEMBUR_E8', r=r))] + [q_(V8[T[0]]['ju'][(p, r)]) for p in P8] for r in R8])
tb(['Volume konsultasi'] + H3, [br('Ditagih ' + p, lambda t: V8[t]['tagih_p'][p]) for p in P8] + [br('Tanpa tagihan ' + JK, lambda t: V8[t]['tak_p'][JK])])
tb(['Kontrak proyek', 'Nilai kontrak', 'Overhead anggaran', 'Uang muka', 'Retensi', 'Garansi', 'Kelebihan biaya sisa', 'Termin Jan / Feb / Mar'],
   [[r, n0(E7[T[0]]['nk'][r]), n0(E7[T[0]]['ovh'][r]), pc(g(L3 + 'UM_E7', r=r)), pc(g(L3 + 'RETENSI_E7', r=r)), pc(g(L3 + 'GARANSI_E7', r=r)), pc(g(L3 + 'OVERRUN_E7', r=r)), ' / '.join(pc(X7[t]['k'][r]['tpct']) for t in T)] for r in R7])
e0 = E7[T[0]]
tb(['Kontrak × item (K-110)', 'Volume anggaran', 'Biaya langsung anggaran per hari orang', 'Anggaran biaya langsung', 'Porsi selesai Jan / Feb / Mar'],
   [[f'{r}: {i}', n0(e0['vrap'][(r, i)]), n0(e0['blu'][(r, i)]), n0(e0['ang_ri'][(r, i)]), ' / '.join(pc(E7[t]['kurva'][(r, i)]) for t in T)] for r in R7 for i in I7 if e0['vrap'][(r, i)]])
w('RAP: ' + '; '.join(f"{r} {n0(e0['ang'][r])} + {n0(e0['ovh'][r])} = {n0(e0['rap'][r])}" for r in R7) + '.'); w()
tb(['Aset (register)', 'Harga', 'Akumulasi', 'Umur', 'Nilai sisa', 'Penyusutan Jan / Feb / Mar'], [[a_, n0(FA[T[0]][a_]['h0']), n0(FA[T[0]][a_]['ak0']), n0(FA[T[0]][a_]['umur']), n0(FA[T[0]][a_]['sisa']), ' / '.join(n0(FA[t][a_]['peny']) for t in T)] for a_ in A])
w(f"Neraca pembuka: aset {n0(OP['aset'])} = liabilitas {n0(OP['liab'])} + ekuitas {n0(OP['ek'])}."); w()

w('## 3. Biaya SDM dan penyusutan (K-50 sampai K-65)'); w()
for t in T:
    w(f'**{NB[t]}**'); w()
    tb(['Kelompok', 'Dasar upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji (5 hari)', 'Utang BPJS (10 hari)', 'Utang THR akhir', 'Utang bonus akhir'],
       [[k] + [n0(SD[t][k][f]) for f in ('dasar', 'gaji', 'harian', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k in K])
w(f"Upah harian = jam tenaga lepas × 120.000 × 1,07: " + '; '.join(f"{NB[t]} {n0(V8[t]['jam_lepas'])} × 128.400 = {n0(SD[t]['LANGSUNG']['harian'])}" for t in T) + '.'); w()
w(f"Sewa (K-64): nilai kini 24 × 45.000.000 di muka, tarif 11% ÷ 12 = {fmt(PV)}; penyusutan {fmt(PV / masa)} per bulan mulai Februari; bunga Maret {fmt(SEWA[T[1]]['liab'])} × 11% ÷ 12 = {fmt(SEWA[T[2]]['bunga'])}."); w()
tb(['Pos'] + H3, [br('Penyusutan PABRIK (aset + hak guna)', lambda t: peny_tuj(t, 'PABRIK')), br('Penyusutan JUAL', lambda t: peny_tuj(t, 'JUAL')), br('Penyusutan UMUM', lambda t: peny_tuj(t, 'UMUM')), br('Aset hak guna akhir', lambda t: SEWA[t]['rou']), br('Liabilitas sewa akhir', lambda t: SEWA[t]['liab']),
   br('Amortisasi dibayar di muka', lambda t: PPD[t]['amort']), br('Saldo dibayar di muka', lambda t: PPD[t]['akhir'])])

w('## 4. Konsultasi (E8)'); w()
for t in T:
    x, v, D = X8[t], V8[t], DAYS[t]; w(f'### {NB[t]}'); w()
    w('Kapasitas dan jam (K-10, K-21):'); w()
    tb(['Peran', 'Jam tersedia = (bulanan + lepas) × 8 × hadir', 'Jam kapasitas', 'Jam dibutuhkan', 'Utilisasi'],
       [[r, f"({q_(v['orang'][r])} + {n0(v['lepas'][r])}) × 8 × {q_(v['hadir'][r])} = {q_(v['sedia'][r])}", q_(v['kap'][r]), q_(v['butuh'][r]), q_(v['util'][r])] for r in R8])
    w(f"Terserap = min(1; {q_(s_(v['butuh']))} ÷ {q_(s_(v['kap']))}) = {q_(v['terserap'])}. Faktor serap = min(1; {q_(v['util_max'])} ÷ 0,75) = {q_(x['fs'])}."); w()
    w(f"Harga pengakuan (K-13): perangkat {n0(x['h_hw'])}; lisensi {n0(x['h_ls'])}; jam {n0(g(L3 + 'TARIF_JAM_E8', t))}. Pendapatan neto (K-14, K-16):"); w()
    ub = {(JK, JO): '', (HW, HWL): '', (LS_, HWL): ''}
    tb(['Lini', 'Ditagih', 'Kotor', 'Diskon', 'Potongan layanan', 'Neto'], [[p, n0(v['jual'][(p, c)])] + [n0(x[f][(p, c)]) for f in ('kotor', 'diskon', 'sla', 'neto')] for p, c in ub])
    w('Aset kontrak dan tagihan (K-19):'); w()
    for c in (JO, HWL):
        w(f"- {c}: belum ditagih {n0(x['neto_c'][c])} × {n0(g(L3 + 'HARI_WIP_E8', t, c=c))} ÷ {D} = {n0(x['wip'][c])}; dari uang muka min({n0(x['muka0'][c])} + {n0(x['um_in'][c])}; {n0(x['neto_c'][c])}) = {n0(x['diakui'][c])}; tagihan {n0(x['neto_c'][c])} − ({n0(x['wip'][c])} − {n0(x['wip0'][c])}) − {n0(x['diakui'][c])} = {n0(x['tagihan'][c])}; dasar piutang dan PPN × (1 − {pc(x['pint'][c])}) = {n0(x['dasar'][c])}.")
    w(); w(f"Penjualan internal = {n0(x['neto_c'][JO])} × 10% = {n0(x['internal'])}."); w()
    w('Barang dijual kembali (K-23 sampai K-25):'); w()
    tb(['Barang', 'Stok awal', 'Dipakai', 'Target akhir', 'Dibeli', 'Harga beli', 'Nilai beli', 'Rata-rata', 'Nilai dipakai', 'Saldo akhir Rp'],
       [[m] + [q_(IV8[m][t][f], 4) for f in ('q0', 'pakai', 'target', 'beli')] + [n0(IV8[m][t][f]) for f in ('harga', 'rp', 'avg', 'nilai', 'v')] for m in M8])
    w(f"Kapitalisasi (K-28) = ({n0(SD[t]['TIDAK_LANGSUNG']['tot'])} + {n0(SD[t]['STAF_PABRIK']['tot'])}) × 65% × 15% = {n0(x['kapital'])}; amortisasi {n0(x['amort'])}; saldo {n0(x['dev0'])} + {n0(x['kapital'])} − {n0(x['amort'])} = {n0(x['dev'])}."); w()
    tb(['Pool (K-29 sampai K-32)', 'Bagian dasar', 'Variabel', 'Tetap', 'Mengikuti kegiatan', 'Basis'], [[z, n0(x['pool'][z]), n0(x['var'][z]), n0(x['tet'][z]), n0(x['gerak'].get(z, 0)), {'jo': 'jam orang', 'jl': 'jam lingkungan', 'unit': 'unit dikerjakan', 'luas': 'luas'}[x['basis'][z]]] for z in G8])
    w(f"Beban kapasitas menganggur = tetap {n0(s_(x['tet']))} × (1 − {q_(x['fs'])}) = {n0(x['idle'])}. SDM LANGSUNG {n0(SD[t]['LANGSUNG']['tot'])} × 65% = {n0(x['sdm'])}; menganggur × (1 − {q_(v['terserap'])}) = {n0(x['bench'])}."); w()
    tb(['Beban pokok per lini (K-37)'] + ['Jam orang', 'Barang', 'Upah langsung', 'Perjalanan', 'Subkon', 'Lain', 'Overhead', 'Jumlah'],
       [[p, q_(v['jo'][p], 4)] + [n0(x[f][p]) for f in ('barang', 'upah', 'dinas', 'subkon', 'lain', 'ovh', 'hpp_p')] for p in P8])
    w(f"Beban pokok konsultasi = {n0(s_(x['hpp_p']))} + {n0(x['idle'])} + {n0(x['bench'])} + {n0(x['amort'])} = {n0(x['hpp'])}. Overhead tunai (K-38) = {n0(x['tunai'])}. Utang gaji jasa (K-34) = ({n0(SD[t]['LANGSUNG']['gaji'])} + {n0(SD[t]['LANGSUNG']['harian'])}) × 3 ÷ {D} = {n0(x['ug'])}. Penagihan ulang perjalanan (K-15) = {n0(x['dinas'][JK])} × 70% = {n0(s_(x['ulang_tagih']))}."); w()

w('## 5. Proyek (E7)'); w()
for t in T:
    y, e, D, n = X7[t], E7[t], DAYS[t], IV7[t]; w(f'### {NB[t]}'); w()
    w('Volume terpasang (K-113): ' + '; '.join(f"{r}, {i}: {q_(e['vol'][(r, i)])}" for r in R7 for i in I7 if e['vol'][(r, i)]) + ' hari orang.'); w()
    w(f"Lisensi dan cloud: dipakai {q_(n['pakai'])}, target {q_(n['target'], 4)}, diterima {q_(n['beli'], 4)} × {n0(n['harga'])} = {n0(n['rp'])}; rata-rata {fmt(n['avg'])}; saldo {n0(n['v'])}; cadangan 1% {n0(y['cad'])}, beban {n0(y['b_usang'])}."); w()
    w(f"Subkontraktor {q_(e['vol'][(PR, I7[1])])} × {pc(e['ps'][(PR, I7[1])])} × {n0(e['hs'][(PR, I7[1])])} = {n0(e['subkon'][PR])}. Jam lingkungan {q_(s_(e['jl']))} × (1 − {pc(e['psewa'])}) ÷ {q_(e['sedia'])} = utilisasi {q_(e['util'])}; faktor serap {q_(y['fs'])}; menganggur {n0(s_(y['tet']))} × (1 − faktor) = {n0(y['idle'])}."); w()
    tb(['Pool (K-129)', 'Bagian dasar', 'Variabel', 'Tetap', 'Mengikuti kegiatan', 'Basis'], [[z, n0(y['pool'][z]), n0(y['var'][z]), n0(y['tet'][z]), n0(y['gerak'].get(z, 0)), {'jo': 'jam orang', 'jl': 'jam lingkungan', 'ev': 'nilai terpasang', 'luas': 'luas'}[y['basis'][z]]] for z in G7])
    def rk(lbl, f, fm=n0): return [lbl] + [fm(f(r)) for r in R7]
    k = y['k']
    tb(['Per kontrak'] + R7, [
        rk('Jam orang', lambda r: e['jo'][r], q_), rk('Jam lingkungan', lambda r: e['jl'][r], q_), rk('Bahan', lambda r: y['bahan'][r]), rk('Upah langsung (35% SDM LANGSUNG)', lambda r: y['upah'][r]),
        rk('Subkontraktor', lambda r: e['subkon'][r]), rk('Sewa kapasitas', lambda r: e['sewa'][r]), rk('Overhead', lambda r: y['ovh'][r]), rk('Overhead keterlambatan', lambda r: y['tunda'][r]), rk('Biaya transisi', lambda r: y['mobil'][r]),
        rk('**Biaya kontrak bulan ini**', lambda r: k[r]['biaya']), rk('Biaya kumulatif', lambda r: k[r]['biaya_kum']), rk('Nilai terpasang bulan ini', lambda r: e['ev'][r]), rk('Nilai terpasang kumulatif', lambda r: e['ev_kum'][r]),
        rk('Anggaran biaya langsung termasuk VO', lambda r: e['ang_vo'][r]), rk('Progres fisik', lambda r: e['prog'][r], q_), rk('Sisa biaya langsung', lambda r: k[r]['sisa_bl']), rk('Sisa overhead', lambda r: k[r]['sisa_ovh']),
        rk('EAC', lambda r: k[r]['eac']), rk('Persentase penyelesaian', lambda r: k[r]['poc'], q_), rk('Nilai kontrak efektif', lambda r: e['eff'][r]), rk('Pendapatan kumulatif', lambda r: k[r]['pdpt_kum']), rk('**Pendapatan bulan ini**', lambda r: k[r]['pdpt']),
        rk('Termin bruto', lambda r: k[r]['bruto']), rk('Uang muka diterima', lambda r: k[r]['um_in']), rk('Pelunasan uang muka', lambda r: k[r]['um_out']), rk('Saldo uang muka', lambda r: k[r]['um']), rk('Retensi ditahan', lambda r: k[r]['ret_in']), rk('Saldo retensi', lambda r: k[r]['ret']),
        rk('Dasar piutang', lambda r: k[r]['tagih']), rk('Dasar PPN keluaran', lambda r: k[r]['ppn']), rk('Posisi neto kontrak (aset)', lambda r: k[r]['neto']), rk('Beban garansi', lambda r: k[r]['garansi']), rk('Biaya perbaikan', lambda r: k[r]['perbaikan']), rk('Provisi garansi akhir', lambda r: k[r]['peml'])])
    kk = k.values()
    w(f"Beban pokok proyek = {n0(sum(z['biaya'] for z in kk))} + garansi {n0(sum(z['garansi'] for z in kk))} + menganggur {n0(y['idle'])} + lisensi tidak terpakai {n0(y['b_usang'])} = {n0(y['hpp'])}. Pembelian proyek = {n0(n['rp'])} + {n0(s_(e['ss']))} = {n0(y['beli'])}. Pool tunai {n0(y['tunai'])}. Beban tender {n0(y['tender'])}."); w()

w('## 6. Laba rugi (K-100, K-142)'); w()
Q = lambda f: (lambda t: R[t][f])
tb(['Pos'] + H3, [br('Pendapatan neto ' + c, lambda t: R[t]['neto_c'][c]) for c in C] + [br('+ Penagihan ulang perjalanan', Q('samping')), br('− Penjualan internal', Q('internal')), br('**Pendapatan bersih**', Q('pend')),
   br('Beban pokok konsultasi', lambda t: X8[t]['hpp']), br('Beban pokok proyek', lambda t: X7[t]['hpp']), br('**Beban pokok penjualan** (sesudah eliminasi)', Q('hpp')), br('**Laba kotor**', Q('lk')),
   br('Pengiriman', Q('kirim')), br('Komisi', Q('komisi')), br('Promosi', Q('promosi')), br('Listing', Q('listing')), br('SDM JUAL', lambda t: SD[t]['JUAL']['tot']), br('Penyusutan JUAL', Q('peny_jual')), br('Kerugian piutang', Q('bck'), neg), br('Beban penjualan engine', Q('khusus')), br('**Beban penjualan**', Q('bj')),
   br('Beban umum tunai (173 juta × indeks)', Q('ga_tot')), br('SDM UMUM', lambda t: SD[t]['UMUM']['tot']), br('Penyusutan UMUM', Q('peny_umum')), br('Imbalan kerja', Q('imbal')), br('Amortisasi dibayar di muka', lambda t: PPD[t]['amort']), br('Biaya bersama entitas', Q('bersama')), br('**Beban umum**', Q('bu')),
   br('Lain-lain', Q('lain'), neg), br('**Laba usaha**', Q('ebit'), neg), br('Penyusutan total', Q('peny')), br('EBITDA', Q('ebitda'), neg), br('Beban keuangan bersih', Q('keu')), br('**Laba sebelum pajak**', Q('lsp'), neg)])
w('Pajak (K-83, K-84):'); w()
for t in T:
    q = R[t]; w(f"- {NB[t]}: ({n0(q['lsp_kum'])} + {n0(q['kor_kum'])}) × 22% = {n0(q['ytd'])}; dikurangi {n0(q['awal']['ytd'])} = beban kini {neg(q['pph'])}. Utang PPh {n0(q['awal']['pph'])} + {neg(q['pph'])} − {n0(q['p25'])} − {n0(q['p29'])} = {neg(q['upph'])}. Tangguhan {n0(q['awal']['pt'])} − {n0(q['pt'])} = {neg(q['b_pt'])}. Laba bersih {neg(q['lb'])}.")
w()
w('## 7. PPN dan modal kerja (K-80 sampai K-96)'); w()
for t in T:
    q, D = R[t], DAYS[t]
    w(f"**{NB[t]}.** PPN keluaran = ({n0(s_(q['dasar_ppn']))} + {n0(q['samping'])}) × 11% = {n0(q['ppn_k'])}. Pembelian bersih = {n0(X8[t]['beli'])} + {n0(X7[t]['beli'])} − {n0(q['internal'])} = {n0(q['beli'])}. Dasar non-bahan = {n0(q['ga_tot'])} + {n0(q['tunai'])} + {n0(q['kirim'])} + {n0(q['promosi'])} + {n0(q['listing'])} + {n0(q['khusus'])} = {n0(q['dasar_lain'])}. PPN masukan = ({n0(q['beli'])} + {n0(q['dasar_lain'])} + {n0(q['capex'])}) × 9,9% = {n0(q['ppn_m'])}. Saldo PPN = {n0(q['awal']['ppn'])} + {n0(q['ppn_k'])} − {n0(q['ppn_m'])} − {n0(q['setor'])} = {n0(q['ppn'])}."); w()
    w('Piutang: ' + '; '.join(f"{c} {n0(q['dasar_piut'][c])} × 1,11 × {n0(g('L1.14.DSO', t, c=c))} ÷ {D} = {n0(q['piut'][c])} (cadangan {n0(q['ckpn'][c])})" for c in C) + f". Utang usaha {n0(q['beli'])} × 1,099 × 30 ÷ {D} = {n0(q['ub'])}. Utang lain {n0(q['dasar_lain'])} × 1,099 × 20 ÷ {D} = {n0(q['ul'])}. Akrual ({n0(q['ga_tot'])} + {n0(q['tunai'])}) × 5 ÷ {D} = {n0(q['akr'])}."); w()
tb(['Aset modal kerja'] + H3, [br('Piutang bruto', lambda t: s_(R[t]['piut'])), br('− Cadangan', lambda t: s_(R[t]['ckpn'])), br('Persediaan (K-94)', Q('pers')), br('Pekerjaan belum ditagih', lambda t: s_(X8[t]['wip'])), br('Uang muka perjalanan', lambda t: X8[t]['umd']), br('Aset kontrak proyek', lambda t: R[t]['k7']['aset']), br('Piutang retensi', lambda t: R[t]['k7']['ret']), br('Uang muka pemasok', Q('ump')), br('Dibayar di muka', lambda t: PPD[t]['akhir']), br('**Jumlah**', Q('mka'))])
tb(['Liabilitas modal kerja'] + H3, [br('Utang usaha', Q('ub')), br('Utang lain-lain', Q('ul')), br('Akrual', Q('akr')), br('Utang THR', Q('thr')), br('Utang gaji', Q('ug')), br('Utang BPJS', Q('ubp')), br('Utang bonus', Q('bon')), br('Imbalan kerja', Q('imb')), br('Utang PPh (bertanda)', Q('upph'), neg), br('Saldo PPN (bertanda)', Q('ppn'), neg), br('Provisi umum', Q('prov')),
   br('Liabilitas kontrak konsultasi', lambda t: s_(X8[t]['muka'])), br('Utang gaji jasa engine', lambda t: X8[t]['ug']), br('Liabilitas kontrak proyek', lambda t: R[t]['k7']['liab']), br('Uang muka proyek', lambda t: R[t]['k7']['um']), br('Provisi garansi', lambda t: R[t]['k7']['peml']), br('**Jumlah**', Q('mkl'))])
w('## 8. Arus kas dan neraca (K-71, K-102, K-103)'); w()
tb(['Arus kas'] + H3, [br('Laba bersih', Q('lb'), neg), br('+ Penyusutan total', Q('peny')), br('+ Beban pajak tangguhan', Q('b_pt'), neg), br('− Laba pelepasan', Q('laba_lepas')), br('− Kenaikan aset modal kerja', lambda t: R[t]['mka'] - R[t]['awal']['mka'], neg), br('+ Kenaikan liabilitas modal kerja', lambda t: R[t]['mkl'] - R[t]['awal']['mkl'], neg), br('− Pengukuran kembali', Q('ukur')), br('**Operasi**', Q('op'), neg),
   br('Hasil pelepasan', Q('hasil')), br('− Belanja modal', Q('capex')), br('− Pengembangan dikapitalisasi', lambda t: X8[t]['kapital']), br('**Investasi**', Q('inv'), neg), br('− Angsuran', Q('angs')), br('− Pokok sewa', lambda t: SEWA[t]['pokok']), br('− Dividen', Q('div')), br('**Pendanaan sebelum revolver**', Q('fin0'), neg),
   br('Kas awal', lambda t: R[t]['awal']['kas']), br('Kas sebelum revolver', Q('pra')), br('Penarikan revolver', Q('rv')), br('**Kas akhir**', Q('kas'))])
tb(['Neraca'] + H3, [br('Kas', Q('kas')), br('Aset modal kerja', Q('mka')), br('Aset tetap neto', lambda t: R[t]['fa_h'] - R[t]['fa_ak']), br('Aset dalam penyelesaian', Q('adp')), br('Aset hak guna', lambda t: SEWA[t]['rou']), br('Aset pengembangan', lambda t: X8[t]['dev']), br('Pajak tangguhan', Q('pt')), br('**Jumlah aset**', Q('aset')),
   br('Liabilitas modal kerja', Q('mkl')), br('Pinjaman', lambda t: R[t]['ki'] + R[t]['rk']), br('Liabilitas sewa', lambda t: SEWA[t]['liab']), br('**Jumlah liabilitas**', Q('liab')), br('Modal', Q('modal')), br('Saldo laba', Q('sl')), br('Akumulasi OCI', Q('akum_oci'), neg), br('**Ekuitas**', Q('ek')), br('Aset − liabilitas − ekuitas', lambda t: R[t]['aset'] - R[t]['liab'] - R[t]['ek'])])
P_ = periksa(); w('## 9. Pemeriksaan sendiri'); w()
w(f"{len(P_)} butir identitas dihitung dalam pecahan penuh; {sum(1 for z in P_ if z[2] == 0)} bernilai tepat nol. Termasuk: neraca, kas awal + arus bersih, mutasi stok, uang muka, provisi, aset pengembangan, pool habis teralokasi ditambah menganggur, dan subkontraktor internal sama dengan penjualan internal. Kas metode langsung cocok hanya setelah memperhitungkan celah eliminasi yang dijelaskan di `CATATAN-PENYUSUN.md` ({'; '.join(NB[t] + ' ' + neg(R[t]['celah']) for t in T)}).")
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('KUNCI.md', len(L), 'baris')
