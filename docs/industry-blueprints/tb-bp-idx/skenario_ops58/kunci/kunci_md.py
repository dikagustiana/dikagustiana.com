# Membangkitkan KUNCI.md OPS-58 dari hitung.py: aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops58/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
def f(x, d=2): return f"{float(round(F(x), d)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.').replace('-', '−')
def r(x): return f(x, 0)
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"; s = s.rstrip('0').rstrip('.') if '.' in s else s; return s.replace('.', ',').replace('-', '−')
def pc(x): return n(F(x) * 100, 4) + '%'
def pl(xs, d=2): return ' + '.join(f(x, d) for x in xs)
L = []
def w(s=''): L.append(s)
def tb(h, rows):
    w('| ' + ' | '.join(h) + ' |'); w('|' + '---|' * len(h))
    for q_ in rows: w('| ' + ' | '.join(str(c_) for c_ in q_) + ' |')
    w()
NB = ['Januari', 'Februari', 'Maret']; T1 = T[0]; o_ = OPEN['st']
w('# KUNCI OPS-58: jasa pengeboran per hari rig (REKAAN)'); w()
w('Dihitung buta dari `KEBIJAKAN.md` OPS-58 dan `masukan/` apa adanya. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan 0 sampai 6 desimal, pembulatan ke rupiah hanya di `kunci.csv`. Skrip: `/home/claude/skenario_ops58/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.'); w()
w('## 1. Cerita bisnis'); w()
w('Kontraktor pengeboran rekaan menyewakan empat rig darat dan satu rig lepas pantai per hari rig. Operator ditagih dengan tarif operasi, siaga, atau pindah. Di atas tarif harian ada layanan crew dan katering, sub-kontrak yang diteruskan, dan mobilisasi per hari rig. Enam puluh persen tagihan hari pindah diterima di muka dan diperhitungkan selama tiga bulan. '
  'Januari rig hampir penuh. Februari sepi: satu rig darat masuk perawatan besar dan utilisasi 83 ÷ 112, jadi sebagian biaya tetap tidak terserap dan bulan itu rugi. Maret permintaan rig darat (129) melebihi kapasitas (124), dipenuhi pro rata. THR, dividen, dan PPh 29 dibayar Maret, sehingga rekening koran ditarik lagi.'); w()
w('## 2. Angka masukan'); w()
tb(['Bulan', 'Hari kalender', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah', 'Kurs USD'], [[t, D[t], pc(g('L1.1.INFLASI', t)), n(IINF[t], 9), pc(g('L1.1.NAIK_UPAH', t)), n(IUPAH[t]), r(g('L1.1.KURS', t))] for t in T])
tb(['Kelas × kode', 'Diminta Jan / Feb / Mar', 'Tarif harian', 'Sengketa'], [[f'{p} × {c}', ' / '.join(n(V[t]['minta'][(p, c)]) for t in T), r(P[T1]['tarif'][(p, c)]), pc(P[T1]['skt'][(p, c)])] for p in TP for c in C])
tb(['Kelas', 'Rig dimiliki', 'Perawatan besar', 'Hari henti inspeksi', 'Jam henti kontraktor', 'Jam orang per hari rig', 'Jam alat per hari rig'],
   [[p, n(V[T1]['milik'][p]), ' / '.join(n(V[t]['rawat'][p]) for t in T), ' / '.join(n(V[t]['henti'][p]) for t in T), ' / '.join(pc(P[t]['npt'][p]) for t in T), n(g(X + 'JAM_ORANG_RIG', T1, 't=' + p)), n(g(X + 'JAM_ALAT_RIG', T1, 't=' + p))] for p in TP])
tb(['Lini', 'Satuan per hari rig darat / lepas pantai', 'Tarif kontrak operasi / siaga / pindah', 'Ditolak'], [[q, ' / '.join(n(V[T1]['int'][(q, p)]) for p in TP), ' / '.join(r(P[T1]['tk'][(q, c)]) for c in C), pc(P[T1]['dtl'][q])] for q in Q])
tb(['Bahan', 'Pemakaian per hari rig darat / lepas pantai', 'Harga Jan / Feb / Mar (Rp)', 'Hari stok', 'Stok awal', 'Saldo awal'], [[m, ' / '.join(n(rtm(T1, p, m)) for p in TP) if m != JS else '1 per satuan sub-kontrak', ' / '.join(r(BH[t][m]['h']) for t in T), n(BH[T1][m]['dio']), n(BH[T1][m]['sq']), r(BH[T1][m]['sv'])] for m in M])
tb(['Kelompok', 'Orang', 'Dasar upah Jan', 'Lembur', 'Faktor THR / bonus', 'Utang THR awal', 'Utang gaji awal', 'Utang BPJS awal'], [[k, n(SD[T1][k]['hc']), r(SD[T1][k]['dasar']), pc(g('L1.9.LEMBUR_PCT', T1, 'k=' + k)), f"{n(g('L1.9.FAKTOR_THR', T1, 'k=' + k))} / {n(g('L1.9.FAKTOR_BONUS', T1, 'k=' + k))}", r(SD[T1][k]['th0']), r(s0('L1.9.UTANG_GAJI', 'k=' + k)), r(s0('L1.9.UTANG_BPJS', 'k=' + k))] for k in K])
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Harga awal', 'Akumulasi awal'], [[a_, TUJ[a_], n(g('L1.11.UMUR', '*', 'a=' + a_)), r(g('L1.11.NILAI_SISA', '*', 'a=' + a_)), r(FA[T1][a_]['h0']), r(FA[T1][a_]['ak0'])] for a_ in A])
w(f"Neraca pembuka: aset {r(OPEN['aset'])} (kas {r(o_['kas'])}; aset modal kerja {r(OPEN['mka'])}; aset tetap neto {r(OPEN['fa'])}; pajak tangguhan {r(o_['dta'])}); liabilitas {r(OPEN['liab'])} (modal kerja {r(OPEN['mkl'])}; pinjaman {r(o_['ki'] + o_['rk'])}); ekuitas {r(OPEN['ek'])}."); w()
w(f'Sewa kamp (K-64): nilai kini 24 pembayaran {r(BYR)} di muka, diskonto 1% per bulan = **{f(PV)}**; penyusutan ÷ 24 = {f(PV / MASA)} per bulan.'); w()
for i, t in enumerate(T):
    z, x, o, v = R[t], P[t], CO[t], V[t]; I, d, s = IINF[t], D[t], R[t]['st0']; sd = SD[t]
    w(f'## {i + 3}. {NB[i]} 2027 ({d} hari)'); w()
    w('### a. Kapasitas dan volume (K-20..K-23a)')
    tb(['Kelas', 'Kapasitas', 'Diminta', 'Terjual operasi / siaga / pindah', 'Terjual', 'Ditolak', 'Jam orang', 'Jam alat'],
       [[p, f"({n(v['milik'][p])} − {n(v['rawat'][p])}) × ({d} − {n(v['henti'][p])}) = {n(v['kap'][p])}", n(v['minta_t'][p]), ' / '.join(n(v['jual'][(p, c)]) for c in C), n(v['jual_t'][p]), n(v['minta_t'][p] - v['jual_t'][p]), n(v['jo'][p]), n(v['ja'][p])] for p in TP])
    if any(v['minta_t'][p] > v['kap'][p] for p in TP): w('Permintaan melebihi kapasitas: tiap kode tagih × kapasitas ÷ jumlah permintaan (124 ÷ 129).'); w()
    w(f"Utilisasi total = {n(v['hr'])} ÷ {n(S(v['kap']))} = {pc(v['util'])}; faktor serap = min(1; {n(v['util'])} ÷ {n(g(X + 'UTIL_NORMAL', t))}) = **{n(v['fs'], 9)}**."); w()
    w('### b. Pendapatan (K-10..K-16)')
    tb(['Kelas × kode', 'Kotor', 'Potongan henti', 'Disengketakan', 'Neto'], [[f'{p} × {c}', f"{n(v['jual'][(p, c)])} × {r(x['tarif'][(p, c)])} = {f(x['kot'][(p, c)])}", f(x['pot'][(p, c)]), f(x['kl'][(p, c)]), f(x['neto'][(p, c)])] for p in TP for c in C])
    tb(['Lini × kode', 'Volume', 'Tarif neto', 'Pendapatan'], [[f'{q} × {c}', n(v['vol'][(q, c)]), r(x['tn'][(q, c)]), f(x['lay'][(q, c)])] for q in Q for c in C])
    tb(['Kode tagih', 'Neto kapasitas', 'Layanan', 'Pendapatan neto', 'Aset kontrak (K-19a)'], [[c, f(x['kap_c'][c]), f(x['lay_c'][c]), f(x['neto_c'][c]), f"{f(x['kap_c'][c])} × {n(x['hbt'][c])} ÷ {d} = {f(x['ak'][c])}"] for c in C])
    w(f"**Pendapatan bersih = {f(x['pend'])}**"); w()
    w(f"Mobilisasi di muka (K-18): diterima 60% × {f(sum(x['kot'][(p, PD)] for p in TP))} = {f(x['terima'][PD])}; diperhitungkan ({pl([P[u]['terima'][PD] for u in T[:i + 1]])}) ÷ 3 = {f(x['akui'][PD])}; saldo {f(x['muka0'][PD])} + {f(x['terima'][PD])} − {f(x['akui'][PD])} = **{f(x['muka'][PD])}**."); w()
    w('### c. Bahan (K-24..K-27)')
    tb(['Bahan', 'Pakai', 'Target stok', 'Beli (satuan)', 'Beli (Rp)', 'Harga rata-rata', 'Pakai (Rp)', 'Saldo akhir (Rp)'],
       [[m, n(h['use']), f"{n(h['usen'])} × {n(h['dio'])} ÷ {d} = {n(h['target'])}", f"{n(h['use'])} + {n(h['target'])} − {n(h['sq'])} = {n(h['beli'])}", f"× {r(h['h'])} = {f(h['brp'])}", f(h['avg']), f(h['urp']), f(h['ev'])] for m in M for h in [BH[t][m]]])
    w('### d. SDM (K-50..K-58)')
    tb(['Kelompok', 'Dasar upah', 'Gaji + lembur', 'THR', 'Bonus', 'BPJS Kes / JHT / JKK / JKM / JP', 'Jumlah BPJS', 'Biaya SDM', 'Utang THR akhir', 'Utang gaji', 'Utang BPJS'],
       [[k, r(y['dasar']), f(y['gaji']), f(y['thr']), f(y['bon']), ' / '.join(r(y['bp'][q]) for q in PRG), f(y['bpjs']), f(y['tot']), f(y['tha']), f(y['ug']), f(y['ub'])] for k in K for y in [sd[k]]])
    w('### e. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba lepas'], [[a_, f(y['peny']), r(y['h']), f(y['ak']), r(y['adp']), f(y['laba'])] for a_ in A for y in [FA[t][a_]]])
    y = LS[t]; w(f"Sewa: liabilitas {f(y['li0'])} + tambahan {f(y['tambah'])} + bunga {f(y['bunga'])} − bayar {f(y['bayar'])} = {f(y['li'])}; hak guna akhir {f(y['ro'])}. Biaya dibayar di muka: {f(PP[t]['awal'])} + {f(PP[t]['bayar'])} − {f(PP[t]['amort'])} = {f(PP[t]['akhir'])}."); w()
    w('### f. Pool dan beban pokok (K-29..K-37)')
    tb(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke rig darat', 'Ke rig lepas pantai', 'Mengikuti kegiatan'],
       [[f'{j + 1} {g_}', f(o['pool'][g_]), f(o['var'][g_]), f(o['tet'][g_]), f(o['srp'][g_]), f(o['alok'][(g_, TP[0])]), f(o['alok'][(g_, TP[1])]), f(o['gerak'].get(g_, 0))] for j, g_ in enumerate(G)])
    w(f"Beban kapasitas menganggur = pool 7 {f(o['pool'][G7])} + pool 8 {f(o['pool'][G8])} + (1 − faktor serap) × tetap delapan pool lain {f(sum(o['tet'][g_] for g_ in G if g_ not in o['nol']))} = **{f(o['idle'])}**."); w()
    tb(['Kelas', 'Empat bahan', 'Upah langsung', 'Overhead (alokasi + kegiatan)', 'Beban pokok'], [[p, f(o['bt'][p]), f"{f(sd['LANGSUNG']['tot'])} × {n(v['jo'][p])} ÷ {n(S(v['jo']))} = {f(o['upah'][p])}", f"{f(o['al_t'][p])} + {f(o['gt'][p])} = {f(o['ovh'][p])}", f(o['hpp_t'][p])] for p in TP])
    w(f"**Beban pokok penjualan** = {pl(o['hpp_t'].values())} + sub-kontrak {f(o['hpp_q'][SK])} + menganggur {f(o['idle'])} = **{f(o['hpp'])}**. Biaya operasi tunai (K-38) = {f(o['tunai'])}."); w()
    w('### g. Piutang dan beban usaha (K-40..K-45, K-90)')
    tb(['Kode tagih', 'Piutang', 'Cadangan'], [[c, f"({f(x['neto_c'][c])} − {f(x['akui'][c])}) × 1,11 × {n(z['dso'][c])} ÷ {d} = {f(z['piut_c'][c])}", f"× {pc(z['ckp'][c])} = {f(z['ck_c'][c])}"] for c in C])
    w(f"Beban kerugian piutang = {f(z['ck'])} − {f(s['ck'])} = {f(z['bck'])}."); w()
    w(f"**Beban penjualan** = promosi {f(z['promosi'])} + listing {f(z['listing'])} + SDM JUAL {f(sd['JUAL']['tot'])} + penyusutan {f(z['pn']['JUAL'])} + kerugian piutang {f(z['bck'])} + beban khusus {f(z['khusus'])} = **{f(z['bj'])}**."); w()
    w(f"**Beban umum** = tunai 285.000.000 × {n(I, 9)} = {f(z['gat'])} + SDM UMUM {f(sd['UMUM']['tot'])} + penyusutan {f(z['pn']['UMUM'])} + imbalan kerja {f(z['imbal'])} + amortisasi {f(PP[t]['amort'])} + biaya bersama {f(z['bersama'])} = **{f(z['bu'])}**."); w()
    w('### h. Laba rugi dan pajak (K-83..K-87, K-100)')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Laba kotor', f"{f(x['pend'])} − {f(o['hpp'])}", f(x['pend'] - o['hpp'])], ['Lain-lain', f"laba lepas {f(z['laba_lepas'])} + input {f(z['lain_in'])} − provisi {f(z['pvb'])}", f(z['lain'])],
        ['Laba usaha', 'laba kotor − beban penjualan − beban umum + lain-lain', f(z['ebit'])], ['Penyusutan total', f"{pl(z['pn'].values())} + hak guna {f(LS[t]['peny'])}", f(z['peny'])], ['EBITDA', 'laba usaha + penyusutan', f(z['ebit'] + z['peny'])],
        ['Beban keuangan', f"{f(s['ki'])} × 9,5% ÷ 12 + {f(s['rk'])} × 12% ÷ 12 + bunga sewa {f(LS[t]['bunga'])} − pendapatan bunga {f(z['pbunga'])}", f(z['keu'])], ['Laba sebelum pajak', '', f(z['lsp'])],
        ['PPh tahun berjalan', f"max(0; {f(z['pkp'])}) × 22%", f(z['ytd'])], ['Pajak kini', f"{f(z['ytd'])} − {f(z['ytd'] - z['kini'])}", f(z['kini'])], ['Pajak tangguhan', f"{f(s['dta'])} − {f(z['dta'])}", f(z['tgh'])],
        ['**Laba bersih**', '', f"**{f(z['lb'])}**"], ['OCI / laba komprehensif', '', f"{f(z['oci_a'])} / {f(z['lk'])}"]])
    w('### i. PPN, PPh, dan modal kerja (K-80..K-96)')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['PPN keluaran', f"({pl(z['dk'].values())}) × 11%", f(z['ppnk'])], ['Dasar beli non-bahan', f"umum {f(z['gat'])} + operasi {f(o['tunai'])} + promosi {f(z['promosi'])} + listing {f(z['listing'])} + khusus {f(z['khusus'])}", f(z['dl'])],
        ['PPN masukan', f"(bahan {f(z['beli'])} + non-bahan {f(z['dl'])} + belanja modal {f(z['capex'])}) × 11% × 0,9", f(z['ppnm'])], ['Saldo PPN', f"{f(s['ppn'])} + {f(z['ppnk'])} − {f(z['ppnm'])} − setoran {f(z['setor'])}", f(z['ppn'])],
        ['Utang PPh', f"{f(s['pph'])} + {f(z['kini'])} − {f(z['p25'])} − {f(z['p29'])}", f(z['pph'])], ['Utang usaha', f"{f(z['beli'])} × 1,099 × 45 ÷ {d}", f(z['ub'])], ['Utang lain-lain', f"{f(z['dl'])} × 1,099 × 30 ÷ {d}", f(z['ul'])],
        ['Akrual', f"({f(z['gat'])} + {f(o['tunai'])}) × 6 ÷ {d}", f(z['akr'])], ['Imbalan kerja', f"{f(s['imb'])} + {f(z['imbal'])} − {f(z['pes'])} + {f(z['ukur'])}", f(z['imb'])], ['Provisi', f"{f(s['prov'])} + {f(z['pvb'])} − {f(z['pvp'])}", f(z['prov'])],
        ['Aset modal kerja', f"{f(z['piut'])} − {f(z['ck'])} + {f(z['pers'])} + {f(z['ak'])} + {f(z['pre'])}", f(z['mka'])],
        ['Liabilitas modal kerja', pl([z[q] for q in ('ub', 'ul', 'akr', 'thr', 'ug', 'ubp', 'bon', 'imb', 'pph', 'ppn', 'prov', 'muka')]), f(z['mkl'])]])
    w('Urutan liabilitas modal kerja: utang usaha, utang lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan kerja, PPh, PPN, provisi, mobilisasi di muka.'); w()
    w('### j. Arus kas dan neraca (K-71, K-102, K-103)')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Operasi', f"{f(z['lb'])} + {f(z['peny'])} + ({f(z['tgh'])}) − {f(z['laba_lepas'])} − ({f(z['mka'])} − {f(s['mka'])}) + ({f(z['mkl'])} − {f(s['mkl'])}) − {f(z['ukur'])}", f(z['op'])], ['Investasi', f"{f(z['hasil'])} − {f(z['capex'])}", f(z['inv'])],
        ['Pendanaan sebelum revolver', f"− angsuran {f(z['ang'])} − pokok sewa {f(LS[t]['pokok'])} − dividen {f(z['div'])}", f(z['fin0'])], ['Kas sebelum revolver', f"{f(s['kas'])} + ketiganya", f(z['kpre'])], ['Tarik (lunas) revolver', 'terhadap kas minimum 8.000.000.000', f(z['rv'])],
        ['**Kas akhir**', f"metode langsung: {f(s['kas'])} + {f(z['masuk'])} − {f(z['keluar'])} + ({f(z['rv'])})", f"**{f(z['kas'])}**"],
        ['Aset', f"{f(z['kas'])} + {f(z['mka'])} + {f(z['fa_h'] - z['fa_ak'])} + AdP {f(z['fa_adp'])} + hak guna {f(LS[t]['ro'])} + {f(z['dta'])}", f(z['aset'])], ['Liabilitas', f"{f(z['mkl'])} + {f(z['ki'])} + {f(z['rk'])} + {f(LS[t]['li'])}", f(z['liab'])],
        ['Ekuitas', f"{f(z['modal'])} + {f(z['sl'])} + ({f(z['oci'])})", f(z['ek'])], ['Aset − liabilitas − ekuitas', '', f(z['aset'] - z['liab'] - z['ek'])]])
pr = periksa(); w('## 6. Pemeriksaan sendiri'); w()
w(f'{len(pr)} identitas diperiksa dengan pecahan penuh; yang selisihnya bukan nol: {sum(1 for q in pr if q[2])}.'); w()
tb(['Identitas', 'Selisih Jan / Feb / Mar'], [[nm, ' / '.join(n(next(c_ for a_, b_, c_ in pr if a_ == t and b_ == nm)) for t in T)] for nm in dict.fromkeys(q[1] for q in pr)])
w('## 7. Akun TB'); w()
w('Baris `AKUN:` di `kunci.csv` memakai debit positif dan kredit negatif, dengan isi menurut KEBIJAKAN O.2. Tiap bulan jumlah semua akun neraca tepat nol, dan jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE. '
  'Akun `HPP` hanya berisi nilai kelima bahan yang dipakai, termasuk jasa sub-kontrak (K-24, K-27), kumulatif; ini bukan beban pokok penjualan laporan. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris.'); w()
tb(['Bahan dipakai (Rp)'] + T, [[m] + [f(BH[t][m]['urp']) for t in T] for m in M] + [['Jumlah bulan itu'] + [f(sum(BH[t][m]['urp'] for m in M)) for t in T]]
   + [['**Saldo akun HPP**'] + [f"**{f(sum(BH[y][m]['urp'] for y in T[:i + 1] for m in M))}**" for i in range(len(T))]]
   + [['Pembanding: saldo awal + pembelian kumulatif − saldo akhir'] + [f"{f(sum(BH[T[0]][m]['sv'] for m in M))} + {f(sum(BH[y][m]['brp'] for y in T[:i + 1] for m in M))} − {f(sum(BH[t][m]['ev'] for m in M))}" for i, t in enumerate(T)]])
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n'); print(len(L), 'baris')
