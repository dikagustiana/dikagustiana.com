# Membangkitkan KUNCI.md OPS-35 dari pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops35/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n(x, d=2): return fmt(x, d)
def n0(x): return fmt(x, 0)
def n4(x): return fmt(x, 4)
def n6(x): return fmt(x, 6)
def q(x):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    return f"{float(x):.8f}".rstrip('0').rstrip('.').replace('.', ',')
def pc(x): return q(F(x) * 100) + '%'
NB = dict(zip(T, ['Januari', 'Februari', 'Maret'])); J = T[0]
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tiga(f): return ' / '.join(f(t) for t in T)
def plus(xs): return ' + '.join(xs)

w('# KUNCI OPS-35: skenario rekaan distributor barang teknik industri (REKAAN)'); w()
w('Semua angka REKAAN. Dihitung dari `KEBIJAKAN.md` OPS-35 dan `masukan/` apa adanya dengan skrip aritmetika penyusun kunci (pecahan penuh), tanpa melihat registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan.'); w()
w('## 1. Cerita bisnis'); w()
w('Distributor rekaan membeli empat kelompok barang teknik dalam USD dari pemasok impor dan pemasok lokal, menyimpannya di satu gudang, lalu menjual ke pabrik, proyek, dan stockist. Harga jual disusun dari landed cost dengan kurs penawaran tetap 16.000, sedangkan pembelian memakai kurs aktual (16.000, 16.350, 16.200), sehingga kenaikan kurs masuk persediaan. Januari dan Februari ramai dan kapasitas ambil dan kemas penuh terserap; Maret sepi sehingga timbul beban kapasitas menganggur. Rekening koran 1 miliar dilunasi Januari; forklift dan rak baru siap Februari; kantor cabang disewa mulai Februari; kendaraan lama dilepas, THR dan dividen dibayar Maret.'); w()
w('## 2. Angka masukan dalam bahasa biasa'); w()
tb(['Bulan', 'Hari kalender', 'Libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Indeks upah', 'Kurs aktual'],
   [[NB[t], DAYS[t], q(LIBUR[t]), q(HK[t]), pc(g('L1.1.INFLASI', t)), q(IINF[t]), q(IUPAH[t]), n0(KURS[t])] for t in T])
tb(['Produk', 'USD', 'Bea', 'Freight', 'PPJK', 'Landed cost penawaran', 'Pemenuhan stok', 'Tunggu + siklus + pengaman (hari)', 'Selisih terima', 'Selisih opname', 'Hapus', 'Umur lama × NRV', 'Dibiayai', 'Layak retur', 'Stok awal', 'Saldo awal Rp'],
   [[p, q(v['usd']), pc(v['bea']), n0(v['frt']), n0(v['ppjk']), f"{q(v['usd'])} × {n0(KURS_PEN)} × {q(1 + v['bea'])} + {n0(v['frt'])} + {n0(v['ppjk'])} = **{n0(LANDED[J][p])}**", pc(REV[J][(p, C[0])]['pstok']),
     f"{q(v['lead'])} + {q(v['siklus'])} + {q(v['pdasar'])}", pc(v['sel_terima']), pc(v['opn']), pc(v['hps']), f"{pc(v['usang'])} × {pc(v['nrv'])}", pc(v['dib']), pc(v['lpct']), n0(v['su']), n0(v['sv'])] for p in P for v in [INV[J][p]]])
w('Valve dan kabel mendapat tambahan 10 hari stok di Februari.'); w()
tb(['Kanal', 'Hit rate', 'Ditahan kredit', 'Markup', 'Diskon PO', 'Komisi saluran', 'Hari piutang', 'Cadangan', 'Porsi armada', 'Unit per titik', 'Titik per rute', 'Kapasitas muat', 'Km', 'Liter/km', 'Tol', 'Jasa angkut', 'Jam per trip'],
   [[c, pc(v['hit']), pc(v['tahan']), pc(v['mk']), pc(v['dpct']), pc(s_['kom']), q(R[J]['dso'][c]), pc(R[J]['ckp'][c]), pc(s_['ps']), n0(s_['drop']), q(s_['dr']), n0(s_['kap']), q(s_['kmr']), q(s_['lkm']), n0(s_['tolr']), n0(s_['tarif']), q(s_['jtrip'])]
    for c in C for v, s_ in [(REV[J][(P[0], c)], SHIP[J][c])]])
tb(['Produk', 'Kanal', 'Unit RFQ Jan / Feb / Mar', 'Promo', 'Retur'], [[p, c, tiga(lambda t: n0(REV[t][(p, c)]['rfq'])), pc(REV[J][(p, c)]['ppct']), pc(REV[J][(p, c)]['rpct'])] for p in P for c in C])
tb(['Pemasok', 'Rabat', 'Ditolak', 'Hari tagih'] + [f'Porsi {p}' for p in P] + ['Uang muka Jan / Feb / Mar'], [[r, pc(PRN[J][r]['rpct']), pc(PRN[J][r]['tpct']), q(PRN[J][r]['hari'])] + [pc(PRN[J][r]['porsi'][p]) for p in P] + [tiga(lambda t: n0(PRN[t][r]['um']))] for r in RR])

def bulan(no, t):
    x = R[t]; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]; cap = CAP[t]; c_ = CO[t]['_']; Lg = SD[t]['LANGSUNG']
    w(f'## {no}. {NB[t]} 2027'); w()
    w(f'### {no}.1 Penjualan (K-10..K-14)')
    tb(['Produk', 'Kanal', 'Dipesan = RFQ × hit rate', 'Pemenuhan', 'Terjual', 'Harga jual = landed × (1 + markup)', 'Kotor', 'Potongan', 'Promo', 'Retur', 'Neto', 'Unit retur'],
       [[p, c, f"{n0(v['rfq'])} × {q(v['hit'])} = {n(v['pesan'])}", f"{q(v['pstok'])} × (1 − {q(v['tahan'])}) = {q(v['pem'])}", f"**{n4(v['v'])}**", f"{n0(LANDED[t][p])} × {q(1 + v['mk'])} = {n(v['h'])}", f"**{n(v['kot'])}**",
         f"× {q(v['dpct'])} = {n(v['pot'])}", n(v['promo']), f"× {q(v['rpct'])} = {n(v['ret'])}", f"**{n(v['neto'])}**", n4(v['uret'])] for p in P for c in C for v in [REV[t][(p, c)]]])
    w('- Terjual per produk: ' + '; '.join(f"{p} **{n4(JUAL[t][p])}**" for p in P) + '. Terkirim per kanal: ' + '; '.join(f"{c} **{n4(KIRIMU[t][c])}**" for c in C) + '.')
    w('- Neto per kanal: ' + '; '.join(f"{c} {n(NETO_C[t][c])}" for c in C) + f". **Pendapatan bersih = {n(x['pend'])}**."); w()
    w(f'### {no}.2 Pengiriman, saluran, jam awak (K-15..K-15b)')
    tb(['Kanal', 'Titik antar', 'Trip menurut titik', 'Trip menurut muatan', 'Trip', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Jam awak'],
       [[c, f"{n(s_['u'])} ÷ {n0(s_['drop'])} = {n4(s_['titik'])}", f"× {q(s_['ps'])} ÷ {q(s_['dr'])} = {n4(s_['trip_a'])}", f"{n(s_['u'])} × {q(s_['ps'])} ÷ {n0(s_['kap'])} = {n4(s_['trip_b'])}", f"**{n4(s_['trip'])}**", f"× {q(s_['kmr'])} = {n(s_['km'])}",
         f"× {q(s_['lkm'])} × {n0(s_['hbbm'])} × {q(I)} = {n(s_['bbm'])}", f"km × {n0(s_['prw'])} × {q(I)} = {n(s_['rawat'])}", f"trip × {n0(s_['tolr'])} = {n(s_['tol'])}", f"unit × {q(1 - s_['ps'])} × {n0(s_['tarif'])} = {n(s_['jasa'])}", f"**{n(s_['kirim'])}**", f"trip × {q(s_['jtrip'])} = {n4(s_['jam'])}"]
        for c in C for s_ in [SHIP[t][c]]])
    w(f"- Jam awak per unit = {n4(sum(SHIP[t][c]['jam'] for c in C))} ÷ {n(sum(KIRIMU[t].values()))} = **{fmt(JAWAK[t], 8)}**.")
    w(f"- Beban penjualan engine = kirim {n(x['kirim_e'])} + saluran proyek {n(NETO_C[t]['proyek'])} × {q(SHIP[t]['proyek']['kom'])} = {n(x['saluran'])} + khusus proyek {n0(x['khusus'])} = **{n(x['jual_engine'])}**."); w()
    w(f'### {no}.3 Pembelian dan persediaan (K-24..K-28b)')
    for p in P:
        v = INV[t][p]
        w(f"- **{p}**, unit: stok awal {n4(v['su'])}; susut {n4(v['susut'])}; dihapus {n4(v['hapus'])}; retur {n4(v['uret'])} (layak {n4(v['layak'])}, rusak {n4(v['rusak'])}). Target = {n4(v['jual_n'])} × ({q(v['lead'])} + {q(v['siklus'])} + {q(v['pengaman'])}) ÷ {D} = **{n4(v['target'])}**. "
          f"Kebutuhan = {n4(v['jual'])} − {n4(v['layak'])} + {n4(v['hapus'])} + {n4(v['susut'])} + {n4(v['target'])} − {n4(v['su'])} = {n4(v['butuh'])}; dibeli ÷ {q(v['ft'])} = **{n4(v['beli'])}**; diklaim {n4(v['klaim_u'])}; stok akhir **{n4(v['akhir'])}**.")
        w(f"  Rupiah: harga beli = {q(v['usd'])} × {n0(KURS[t])} × {q(1 + v['bea'])} + {n0(v['frt'])} + {n0(v['ppjk'])} = **{n(v['hp'])}**; pembelian **{n(v['beli_rp'])}**; rabat × {q(v['rabat_pct'])} = {n(v['rabat'])}; klaim terima {n(v['klaim_rp'])}; kompensasi {n4(v['su'])} × {n0(v['ppu'])} = {n(v['komp'])}. "
          f"Rata-rata = ({n(v['sv'])} + {n(v['beli_rp'])} − {n(v['klaim_rp'])} − {n(v['rabat'])} − {n(v['komp'])}) ÷ ({n4(v['su'])} + {n4(v['masuk'])}) = **{n6(v['avg'])}**. Beban pokok barang = ({n4(v['jual'])} − {n4(v['uret'])}) × rata-rata = **{n(v['hpp'])}**; rusak {n(v['b_rusak'])}; susut {n(v['b_susut'])}; hapus {n(v['b_hapus'])}. "
          f"Saldo akhir **{n(v['ev'])}**; penyisihan × {q(v['usang'])} × {q(v['nrv'])} = **{n(v['pen'])}** (lalu {n(v['pen0'])}). Insentif {n(v['jual'])} × {n0(v['ins_u'])} = {n(v['insentif'])}; klaim rusak × {q(v['krp'])} = {n(v['klaim_rusak'])}.")
    w(f"- Beban penurunan nilai = {n(x['pen_akhir'])} − {n(x['pen_awal'])} = **{n(x['b_nrv'])}**."); w()
    w(f'### {no}.4 Pemasok dan pinjaman modal kerja stok (K-28c, K-28d)')
    for r in RR:
        z = PRN[t][r]
        w(f"- **{r}**: pos menurut porsi {n(z['bagi'])} + rabat {n(z['beli_r'])} × {q(z['rpct'])} = {n(z['rab'])}; terhitung **{n(z['terhitung'])}**; ditolak × {q(z['tpct'])} = {n(z['tolak'])}; piutang = sisa × {q(z['hari'])} ÷ {D} = **{n(z['piut'])}** (lalu {n(z['piut0'])}); uang muka {n0(z['um'])} (lalu {n0(z['um0'])}).")
    w('- Pinjaman stok = ' + plus(f"{n(INV[t][p]['ev'])} × {q(INV[t][p]['dib'])}" for p in P if INV[t][p]['dib']) + f" = **{n(FIN[t]['saldo'])}**; bunga = {n(FIN[t]['awal'])} × {q(FIN[t]['bpct'])} ÷ 12 = **{n(FIN[t]['bunga'])}**."); w()
    w(f'### {no}.5 Unit ditangani, jam, utilisasi (K-20..K-23, K-31)')
    tb(['Produk'] + S + ['Jam alat', 'Jam orang', 'Ruang'], [[p] + [n4(cap['ua'][(p, s)]) for s in S] + [n4(cap['jm_p'][p]), n4(cap['jo_p'][p]), n4(INV[t][p]['ruang'])] for p in P] + [['Jumlah'] + [n4(cap['ua_s'][s]) for s in S] + [n4(cap['jm_tot']), n4(cap['jo_tot']), n4(cap['ruang'])]])
    tb(['Aktivitas', 'Jam tersedia', 'Kapasitas unit', 'Jam orang tersedia', 'Jam alat', 'Jam orang', 'Rasio jam alat', 'Rasio unit', 'Rasio jam orang', 'Utilisasi'],
       [[s, f"{q(cap['hk'])} × {q(cap['sh'][s])} × {q(cap['js'][s])} × {q(cap['ln'][s])} × {q(1 - cap['ht'][s])} = {n(cap['avail'][s])}", f"× {q(cap['kj'][s])} = {n(cap['kapu'][s])}", n(cap['jo_av'][s]), n4(cap['jm_s'][s]), n4(cap['jo_s'][s]), n6(cap['r1'][s]), n6(cap['r2'][s]), n6(cap['r3'][s]), f"**{n6(cap['util'][s])}**"] for s in S])
    w(f"- Utilisasi ruang = {n4(cap['ruang'])} ÷ {n0(cap['kap_ruang'])} = {n6(cap['util_ruang'])}; acuan {n6(cap['acuan'])}; faktor serap = min(1; {n6(cap['acuan'])} ÷ {q(cap['kapn'])}) = **{n6(cap['fs'])}**."); w()
    w(f'### {no}.6 SDM (K-50..K-58)')
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji', 'Harian dan borongan', 'THR', 'Bonus', 'Kes', 'JHT', 'JKK', 'JKM', 'JP', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
       [[k, q(d['hc']), f"({n0(d['gp'])} + {n0(d['tj'])}) × {q(U)} = {n0(d['dasar'])}", f"× {q(1 + d['lem'])} = {n(d['gaji'])}", n(d['upah_hb'])] + [n(d[z]) for z in ('thr', 'bon', 'kes', 'jht', 'jkk', 'jkm', 'jp')] + [f"**{n(d['tot'])}**"] + [n(d[z]) for z in ('ug', 'ub', 'thr_ak', 'bon_ak')] for k in K for d in [SD[t][k]]])
    w('- Harian = (' + plus(n4(cap['jo_s'][s]) for s in S if BASIS[s] == 'JAM') + f") × {n0(g('L1.9.TARIF_JAM_HARIAN', t))} × {q(U)} = {n(Lg['harian'])}; borongan = {n4(cap['ua_s']['terima'])} × {n0(g('L2.E1.TARIF_BORONG', t, s='terima'))} × {q(U)} = {n(Lg['borong'])}. THR dibayar {n(sum(SD[t][k]['thr_bayar'] for k in K))}."); w()
    w(f'### {no}.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Tujuan', 'Harga awal', 'Belanja', 'Dipindah dari AdP', 'Penyusutan', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'], [[a, d['tuj'], n0(d['h_awal']), n0(d['capex']), n0(d['pindah']), n(d['peny']), n(d['laba']), n0(d['h']), n(d['ak']), n0(d['adp'])] for a in A for d in [FA[t][a]]])
    ls, pp = LS[t], PP[t]
    w(f"- Sewa: awal {n(ls['liab_awal'])} + nilai kini {n(ls['tambah'])} + bunga {n(ls['bunga'])} − bayar {n0(ls['bayar'])} = **{n(ls['liab'])}**; penyusutan hak guna {n(ls['peny'])}; hak guna akhir **{n(ls['rou'])}**. Dibayar di muka: {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = **{n0(pp['akhir'])}**. Penyusutan total **{n(x['peny_tot'])}**."); w()
    w(f'### {no}.8 Pool, alokasi, upah layan (K-29..K-34)')
    tb(['Pool', 'Bagian dasar', 'Mengikuti kegiatan', 'Variabel', 'Tetap', 'Terserap', 'Menganggur', 'Basis'] + [f'Alokasi {p}' for p in P],
       [[g_, n(c_['pool'][g_]), n(c_['gerak'].get(g_, 0)), n(c_['var'][g_]), n(c_['tet'][g_]), n(c_['serap'][g_]), n(c_['tet'][g_] - c_['serap'][g_]), POOL_BASIS[g_]] + [n(CO[t][p]['alok'][g_]) for p in P] for g_ in G])
    w(f"- **Beban kapasitas menganggur = {n(c_['idle'])}**.")
    for p in P:
        c = CO[t][p]
        w(f"- **{p}**: biaya gudang = {n(c['ovh_alok'])} + {n(c['ovh_gerak'])} = **{n(c['ovh'])}**; upah layan = {n(Lg['tot'])} × {n4(cap['jo_p'][p])} ÷ {n4(cap['jo_tot'])} = **{n(c['upah'])}**.")
    w()
    w(f'### {no}.9 Laba rugi (K-37, K-44, K-45, K-83..K-87, K-100)')
    w(f"- **Beban pokok** = barang {n(x['hpp_b'])} + gudang dan layan {n(x['layan'])} + menganggur {n(x['idle'])} + rusak {n(x['rusak'])} + susut {n(x['susut'])} + hapus {n(x['hapus'])} + penurunan nilai {n(x['b_nrv'])} + klaim ditolak {n(x['tolak'])} − insentif {n(x['insentif'])} − klaim rusak {n(x['klaim_rusak'])} = **{n(x['hpp'])}**. Laba kotor **{n(x['pend'] - x['hpp'])}**.")
    w('- Piutang: ' + '; '.join(f"{c} {n(NETO_C[t][c])} × {q(1 + PKENA[c] * TPPN)} × {q(x['dso'][c])} ÷ {D} = {n(x['piut'][c])}, cadangan {n(x['ckpn'][c])}" for c in C) + f". Beban kerugian piutang {n(x['bck'])}.")
    w(f"- **Beban penjualan** = promosi {n(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n(x['peny_jual'])} + kerugian piutang {n(x['bck'])} + engine {n(x['jual_engine'])} = **{n(x['bj'])}**.")
    w(f"- **Beban umum** = tunai {n(x['ga_tot'])} + SDM UMUM {n(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n(x['peny_umum'])} + imbalan kerja {n0(x['imbal'])} + amortisasi {n0(pp['amort'])} = **{n(x['bu'])}**.")
    w(f"- Lain-lain = {n0(x['laba_lepas'])} + {n0(x['lainlain'])} − {n0(x['prov_b'])} = {n0(x['lain'])}. **Laba usaha {n(x['ebit'])}**; EBITDA {n(x['ebitda'])}.")
    w(f"- Beban keuangan = {n0(x['ki0'])} × {q(x['bki'])} ÷ 12 = {n(x['bunga_ki'])} + {n0(x['rk0'])} × {q(x['brk'])} ÷ 12 = {n(x['bunga_rk'])} + sewa {n(ls['bunga'])} + stok {n(x['bunga_stok'])} − pendapatan bunga {n0(x['pdpt_bunga'])} = **{n(x['keu'])}**. **Laba sebelum pajak {n(x['lsp'])}**.")
    w(f"- PPh kumulatif = {n(x['pkp'])} × {q(TPPH)} = {n(x['pph_ytd'])}; beban kini {n(x['pph'])}; tangguhan {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}. **Laba bersih {n(x['lb'])}**; OCI {n0(x['oci'])}."); w()
    w(f'### {no}.10 Pajak dan modal kerja (K-80..K-96)')
    w(f"- PPN keluaran = {n(x['pend'])} × {q(TPPN)} = **{n(x['ppn_k'])}**. Dasar non-bahan = umum {n(x['ga_tot'])} + pool tunai {n(x['pool_tunai'])} + promosi {n(x['promosi'])} + listing {n0(x['listing'])} + engine {n(x['jual_engine'])} = **{n(x['dasar_lain'])}**. PPN masukan = ({n(x['beli_b'])} + {n(x['dasar_lain'])} + {n0(x['capex'])}) × {q(TPPN)} × {q(PMASUK)} = **{n(x['ppn_m'])}**. Saldo = {n(x['ppn_awal'])} + keluaran − masukan − setoran {n(x['setor'])} = **{n(x['ppn_akhir'])}**.")
    w(f"- Utang PPh = {n(x['pph_awal'])} + {n(x['pph'])} − {n0(x['pph25'])} = **{n(x['pph_akhir'])}** (bertanda, tetap di liabilitas).")
    w(f"- Utang usaha = {n(x['beli_b'])} × {q(x['f_'])} × {q(g('L1.14.DPO_BAHAN', t))} ÷ {D} = **{n(x['ub'])}**; utang lain-lain = {n(x['dasar_lain'])} × {q(x['f_'])} × {q(g('L1.14.DPO_LAIN', t))} ÷ {D} = **{n(x['ul'])}**; akrual = ({n(x['ga_tot'])} + {n(x['pool_tunai'])}) × {q(g('L1.12.HARI_AKRUAL', t))} ÷ {D} = **{n(x['akr'])}**. Imbalan kerja {n0(x['imb'])}; provisi {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n(sum(x['piut'].values()))} − cadangan {n(sum(x['ckpn'].values()))} + persediaan ({n(x['pers_bruto'])} − {n(x['pen_akhir'])}) + piutang pemasok {n(x['piut_pr'])} + uang muka pemasok engine {n0(x['um_pr'])} + uang muka pemasok umum {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = {n(x['ub'])} + {n(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n(x['akr'])} + THR {n(x['thr'])} + gaji {n(x['ug'])} + BPJS {n(x['ubp'])} + bonus {n(x['bon'])} + imbalan {n0(x['imb'])} + PPh {n(x['pph_akhir'])} + PPN {n(x['ppn_akhir'])} + provisi {n0(x['prov'])} + pinjaman stok {n(x['pemb'])} = **{n(x['mkl'])}**."); w()
    w(f'### {no}.11 Arus kas dan neraca (K-71, K-102, K-103)')
    w(f"- **Operasi** = {n(x['lb'])} + penyusutan {n(x['peny_tot'])} + tangguhan {n0(x['b_pt'])} − laba pelepasan {n0(x['laba_lepas'])} − ({n(x['mka'])} − {n(x['mka0'])}) + ({n(x['mkl'])} − {n(x['mkl0'])}) − pengukuran kembali {n0(x['ukur'])} = **{n(x['op'])}**. **Investasi** = {n0(x['hasil'])} − {n0(x['capex'])} = **{n0(x['inv'])}**. **Pendanaan sebelum revolver** = − {n0(x['angs'])} − pokok sewa {n(ls['pokok'])} − dividen {n0(x['dividen'])} = **{n(x['fin0'])}**.")
    w(f"- Kas sebelum revolver {n(x['kas_pre'])}, minimum {n0(x['KAS_MIN'])}; mutasi revolver {n(x['rv'])}. **Kas akhir = {n(x['kas'])}**; metode langsung {n(x['kas_langsung'])}.")
    w(f"- **Aset** = kas + modal kerja + aset tetap ({n0(x['fa_h'])} − {n(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n(x['rou'])} + tangguhan {n0(x['pt'])} = **{n(x['aset'])}**. **Liabilitas** = modal kerja + pinjaman {n0(x['ki'])} + revolver {n0(x['rk'])} + sewa {n(x['liab_sewa'])} = **{n(x['liab'])}**. **Ekuitas** = {n0(O['modal'])} + {n(x['sl'])} + {n0(x['akum_oci'])} = **{n(x['ek'])}**."); w()
for j, t in enumerate(T): bulan(3 + j, t)

w('## 6. Ringkasan'); w()
KEY = [('Pendapatan bersih', 'pend'), ('Beban pokok penjualan', 'hpp'), ('Beban penjualan', 'bj'), ('Beban umum', 'bu'), ('Laba usaha', 'ebit'), ('Beban keuangan bersih', 'keu'), ('Laba sebelum pajak', 'lsp'), ('Laba bersih', 'lb'),
       ('Kas', 'kas'), ('Aset modal kerja', 'mka'), ('Liabilitas modal kerja', 'mkl'), ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'liab'), ('Ekuitas', 'ek'), ('Arus kas operasi', 'op'), ('Arus kas investasi', 'inv'), ('Arus kas pendanaan', 'fin'), ('Saldo PPN', 'ppn_akhir'), ('Utang PPh', 'pph_akhir')]
tb(['Pos'] + [NB[t] for t in T], [[nm] + [n0(R[t][k_]) for t in T] for nm, k_ in KEY])
w('## 7. Pemeriksaan identitas (semua harus nol)'); w()
tb(['Bulan', 'Identitas', 'Selisih'], [[NB.get(t, t), nm, n6(v)] for t, nm, v in periksa()])
w('Baris `AKUN:`: debit positif, kredit negatif; akun neraca saldo akhir (berjumlah nol, `SALDO_LABA` sudah memuat laba berjalan), akun laba rugi kumulatif sejak Januari (tanpa `IDLE`, jumlahnya = − laba bersih kumulatif). Keduanya diuji di `tulis.py`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
