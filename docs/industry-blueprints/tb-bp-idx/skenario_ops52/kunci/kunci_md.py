# Membangkitkan KUNCI.md OPS-52 dari hitungan pecahan yang sama dengan kunci.csv.
exec(open('/home/claude/skenario_ops52/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s_=''): L.append(s_)
n0 = lambda x: fmt(x, 0)
n2 = lambda x: fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    return fmt(x, d).rstrip('0').rstrip(',')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
SH = dict(zip(P, ['SP', 'PK', 'PM', 'TA', 'TP', 'PR'])); CH = dict(zip(C, ['manufaktur', 'perkantoran', 'ritel', 'jasa keuangan']))
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c_) for c_ in r) + ' |')
    w()
def tri(f, g=n0): return ' / '.join(g(f(t)) for t in T)
def par(s_): w(s_); w()

w('# KUNCI OPS-52: tenaga alih daya, orang-bulan ditempatkan (REKAAN)'); w()
par('Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-52 revisi 10 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya saat menulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = ribuan. Singkatan lini: '
    + ', '.join(f'{SH[p]} = {p}' for p in P) + '.')
w('## 1. Cerita bisnis'); w()
par('Perusahaan rekaan menempatkan tenaga di empat jenis klien dan menagih per orang-bulan. Tarif berasal dari biaya per orang menurut kontrak, ditambah markup dan eskalasi yang mulai berlaku pada bulan berbeda per jenis klien. Tenaga tetap digaji bulanan; jam yang tidak mereka isi dipenuhi tenaga pengganti yang dibayar per jam.')
par('Januari: upah naik 6%, eskalasi berlaku untuk klien manufaktur dan jasa keuangan, rekening koran dilunasi sebagian. Februari: promotor ritel turun dari 40 ke 22 posisi sementara gaji tetap, jadi beban tenaga menganggur naik; bonus dan pesangon dibayar, modal disetor, sewa kantor cabang mulai, kendaraan patroli siap pakai. Maret: posisi satpam perkantoran bertambah, uang muka klien ritel diterima dan habis diakui, THR dan dividen dibayar sehingga rekening koran ditarik besar, kendaraan pemasaran dilepas dengan laba.')

w('## 2. Angka masukan'); w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'] + ['Indeks tarif ' + CH[c] for c in C],
   [[NB[t], DAYS[t], HK[t], q(IINF[t], 9), q(IUPAH[t])] + [q(IT[t][c]) for c in C] for t in T])
tb(['Lini', 'Klien', 'Posisi kontrak Jan / Feb / Mar', 'Orang-hari kosong', 'Biaya per orang', 'Markup', 'Potongan SLA'],
   [[SH[p], CH[c], tri(lambda t: OB[t][p, c]['pos']), tri(lambda t: OB[t][p, c]['kos']), n0(REV[T[0]][p, c]['by']), pc(REV[T[0]][p, c]['mk']),
     tri(lambda t: REV[t][p, c]['spct'], pc)] for p in P for c in C])
tb(['Lini', 'Jam per shift', 'Shift per bulan', 'Porsi pengganti', 'Jam alat per orang-bulan', 'Keluar', 'Penambahan', 'Set per orang baru', 'Kandidat', 'Biaya per kandidat', 'Luas'],
   [[SH[p], q(JU[T[0]][p]['js']), tri(lambda t: JU[t][p]['sb']), pc(JU[T[0]][p]['pg']), q(ALP[T[0]][p]), tri(lambda t: SG[t][p]['kel']), tri(lambda t: SG[t][p]['tam']),
     q(SG[T[0]][p]['set']), tri(lambda t: SG[t][p]['kd']), n0(SG[T[0]][p]['bk']), q(V('L2.E8.LUAS_JASA', T[0], p=p))] for p in P])
tb(['Kelompok', 'Orang', 'Dasar upah sesudah indeks', 'Lembur', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, tri(lambda t: HC[t][k]), n0(SD[T[0]][k]['dasar']), pc(SD[T[0]][k]['lem'])] + [n0(O(f'L1.9.UTANG_{u}', k=k)) for u in ('THR', 'BONUS', 'GAJI', 'BPJS')] for k in K])
par(f"Neraca pembuka: aset {n0(OPN['aset'])} = liabilitas {n0(OPN['liab'])} + ekuitas {n0(OPN['ek'])}. Aset modal kerja {n0(OPN['mka'])}; liabilitas modal kerja {n0(OPN['mkl'])}. Input lain disebut di langkah yang memakainya.")

for i, t in enumerate(T):
    S_ = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; co = CO[t]; j = JM[t]; a0 = x['awal']; n = INV[t]; Lg = SD[t]['LANGSUNG']; dv = DV[t]; ls = LS[t]; pp = PP[t]
    w(f'## {S_}. {NB[t]} 2027 ({D} hari kalender, {q(HK[t])} hari kerja)'); w()
    w(f'### {S_}.1 Orang-bulan, tarif, pendapatan (K-12 sampai K-16)'); w()
    tb(['Lini', 'Klien', 'Orang-bulan = posisi − kosong ÷ hari kalender', 'Tarif = biaya × (1 + markup) × indeks', 'Pendapatan kotor', 'Potongan SLA', 'Neto'],
       [[SH[p], CH[c], f"{q(o_['pos'])} − {q(o_['kos'])} ÷ {D} = {q(o_['ob'])}", f"{n0(r_['by'])} × {q(1 + r_['mk'])} × {q(IT[t][c])} = {n2(r_['tarif'])}", n2(r_['kot']),
         f"{pc(r_['spct'])} = {n2(r_['sla'])}" if r_['spct'] else '0', n2(r_['neto'])] for p in P for c in C for o_, r_ in [(OB[t][p, c], REV[t][p, c])]])
    par(f"**Pendapatan bersih** = kotor {n2(x['kot'])} − potongan SLA {n2(x['sla'])} = **{n2(x['pend'])}**.")
    w(f'### {S_}.2 Aset kontrak, uang muka, dasar tagihan, piutang (K-19, K-90)'); w()
    tb(['Klien', 'Aset kontrak = neto × hari ÷ hari kalender', 'Diakui dari uang muka = min(saldo + diterima; neto)', 'Dasar tagihan = neto − kenaikan aset kontrak − diakui', 'Piutang = tagihan × 1,11 × DSO ÷ hari kalender', 'Cadangan'],
       [[CH[c], f"{n2(k_['neto'])} × {q(k_['h'])} ÷ {D} = {n2(k_['ak'])}", f"min({n0(k_['lk0'])} + {n0(k_['um'])}; {n2(k_['neto'])}) = {n2(k_['diakui'])}",
         f"{n2(k_['neto'])} − ({n2(k_['ak'])} − {n2(k_['ak0'])}) − {n2(k_['diakui'])} = {n2(k_['tagihan'])}",
         f"× {q(x['dso'][c])} ÷ {D} = {n2(x['piut_c'][c])}", n2(x['ck_c'][c])] for c in C for k_ in [KT[t][c]]])
    par(f"Aset kontrak {n2(x['ak'])}; liabilitas kontrak akhir {n2(x['lk'])}; piutang {n2(x['piut'])}; cadangan {n2(x['ck'])}; beban kerugian piutang = {n2(x['ck'])} − {n2(a0['ck'])} = {n2(x['bck'])}.")
    w(f'### {S_}.3 Jam, tenaga pengganti, utilisasi (K-10, K-20 sampai K-22)'); w()
    tb(['Lini', 'Unit dikerjakan', 'Jam per orang-bulan (tetap + pengganti)', 'Jam orang lini', 'Jam alat lini'],
       [[SH[p], f"{q(v['tag'])} + {q(v['tt'])} = {q(v['kerja'])}", f"{q(u_[TETAP])} + {q(u_[GANTI])} = {q(u_['jam'])}", n2(j['jo'][p]), n2(j['ja'][p])] for p in P for v, u_ in [(VP[t][p], JU[t][p])]])
    e_ = TN[t][TETAP]; g_ = TN[t][GANTI]
    par(f"Tenaga tetap: jam dibutuhkan {n2(e_['butuh'])} (tanpa tagihan {n2(e_['tt'])}); tersedia {q(e_['orang'])} × {q(e_['jh'])} × {q(e_['hadir'])} = {n2(e_['reg'])}; utilisasi {q(e_['util'])}; kapasitas + lembur {q(e_['lem'])} = {n2(e_['kap'])}.")
    par(f"Tenaga pengganti: jam dibutuhkan {n2(g_['butuh'])} (tanpa tagihan {n2(g_['tt'])}); orang = {n2(g_['butuh'])} ÷ ({q(g_['jh'])} × {q(g_['hadir'])}) = {q(g_['gz'])}; jam tersedia sama dengan jam dibutuhkan, utilisasi 1.")
    par(f"Porsi kapasitas terserap = min(1; {n2(j['butuh_tot'])} ÷ {n2(j['kap_tot'])}) = {q(j['serap'], 9)}. Faktor serap = min(1; {q(j['upen'])} ÷ 0,9) = {q(co['fs'])}.")
    w(f'### {S_}.4 Seragam dan rekrutmen (K-23 sampai K-27)'); w()
    tb(['Lini', 'Diterima', 'Seragam per orang-bulan', 'Pemakaian = diterima × set × 1,02', 'Biaya seragam', 'Rekrutmen = kandidat × biaya'],
       [[SH[p], q(v['dit']), q(v['unit']), f"{q(v['dit'])} × {q(v['set'])} × 1,02 = {q(v['pakai'])}", n2(v['biaya']), f"{q(v['kd'])} × {n0(v['bk'])} = {n0(v['rek'])}"] for p in P for v in [SG[t][p]]])
    par(f"Target stok = {q(n['pn'])} × {q(n['dio'])} ÷ {D} = {q(n['target'])} set. Dibeli = {q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['beli'])} set × {n0(n['harga'])} = {n2(n['beli_rp'])}. Harga rata-rata = ({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}. Dipakai {n2(n['nil'])}; saldo akhir {n2(n['ev'])} ({q(n['akhir'])} set). Rekrutmen {n0(x['rek'])}.")
    w(f'### {S_}.5 Biaya SDM (K-50 sampai K-58)'); w()
    par(f"Upah harian = {n2(Lg['jam'])} jam × {n0(V('L1.9.TARIF_JAM_HARIAN', t))} × {q(IUPAH[t])} = {n2(Lg['har'])}.")
    tb(['Kelompok', 'Gaji = orang × dasar × (1 + lembur)', 'THR', 'Bonus', 'BPJS Kes / JHT / JKK / JKM / JP', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'],
       [[k, f"{q(d['n'])} × {n0(d['dasar'])} × {q(1 + d['lem'])} = {n2(d['gaji'])}", n2(d['thr']), n2(d['bon']), ' / '.join(n2(v) for v in d['bp'].values()), n2(d['tot']), n2(d['ug']), n2(d['ub']),
         f"{n2(d['thr0'])} + {n2(d['thr'])} − {n2(d['thr_byr'])} = {n2(d['thr1'])}", f"{n2(d['bon0'])} + {n2(d['bon'])} − {n2(d['bon_byr'])} = {n2(d['bon1'])}"] for k in K for d in [SD[t][k]]])
    par(f"Utang gaji semua kelompok = {n2(x['ug'])} (satu-satunya utang gaji, K-56). Utang gaji + utang BPJS LANGSUNG = {n2(Lg['ug'])} + {n2(Lg['ub'])} = {n2(Lg['ug'] + Lg['ub'])}.")
    w(f'### {S_}.6 Aset pengembangan, aset tetap, sewa, dibayar di muka (K-28, K-60 sampai K-65)'); w()
    par(f"Dikapitalisasi = {n2(dv['ds'])} × {pc(dv['pk'])} = {n2(dv['kap'])}. Amortisasi = (" + ' + '.join(n2(DV[u]['kap']) for u in T[:i + 1]) + f") ÷ 36 = {n2(dv['amort'])}. Saldo = {n2(dv['s0'])} + {n2(dv['kap'])} − {n2(dv['amort'])} = {n2(dv['s1'])}.")
    tb(['Aset', 'Tujuan', 'Belanja', 'Harga akhir', 'Penyusutan', 'Akumulasi akhir', 'Dalam penyelesaian', 'Laba pelepasan'],
       [[a_, TUJ[a_], n0(d['capex']), n0(d['h']), f"({n0(d['h'])} − {n0(d['sisa'])}) ÷ {q(d['umur'])} = {n2(d['peny'])}" if d['peny'] else '0', n2(d['ak']), n0(d['adp']),
         f"{n0(d['hasil'])} − ({n0(d['h0'])} − {n0(d['ak0'])}) = {n0(d['laba'])}" if d['lepas'] else '0'] for a_ in A for d in [FA[t][a_]]])
    if ls['tambah']: w(f"Sewa: nilai kini 36 pembayaran 30.000.000 di muka pada 1% per bulan = {n2(PV)}.")
    par(f"Sewa: liabilitas {n2(ls['li0'])} + {n2(ls['tambah'])} + bunga {n2(ls['bunga'])} − bayar {n0(ls['bayar'])} = {n2(ls['li'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna {n2(ls['ro'])}; porsi pokok {n2(ls['pokok'])}. Dibayar di muka: {n0(pp['awal'])} + {n0(pp['bayar'])} − ({n0(pp['am0'])} + {n0(pp['am1'])}) = {n0(pp['akhir'])}.")
    w(f'### {S_}.7 Pool, upah langsung, beban pokok (K-29 sampai K-37)'); w()
    tb(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Bagian bertarif'] + [SH[p] for p in P],
       [[g, n2(co['pool'][g]), n2(co['var'][g]), n2(co['tet'][g]), (f"{q(co['trf'][g])} × {n2(co['sb'][BAS[g]])} × {q(I, 9)} = {n2(co['gerak'][g])}" if g in co['gerak'] else '-')] + [n2(co['L'][p]['alok'][g]) for p in P] for g in G]
       + [['**Jumlah**', n2(sum(co['pool'].values())), n2(sum(co['var'].values())), n2(sum(co['tet'].values())), n2(sum(co['gerak'].values()))] + [n2(sum(co['L'][p]['alok'].values())) for p in P]])
    tb(['Lini', 'Seragam', 'Upah langsung', 'Rekrutmen', 'Overhead alokasi', 'Overhead bertarif', 'Beban pokok lini'],
       [[SH[p], n2(SG[t][p]['biaya']), n2(l_['upah']), n0(SG[t][p]['rek']), n2(l_['ovh'] - l_['og']), n2(l_['og']), n2(l_['hpp'])] for p in P for l_ in [co['L'][p]]])
    par(f"Beban tenaga menganggur = {n2(co['sdm'])} × (1 − {q(j['serap'], 9)}) = {n2(co['bench'])}. **Beban pokok penjualan** = lini {n2(x['hpp_l'])} + kapasitas menganggur {n2(co['idle'])} + tenaga menganggur {n2(co['bench'])} + amortisasi {n2(dv['amort'])} = **{n2(x['hpp'])}**.")
    w(f'### {S_}.8 Laba rugi dan pajak (K-40 sampai K-45, K-83 sampai K-87, K-100)'); w()
    w(f"- Beban penjualan = komisi {n2(x['komisi'])} + promosi {n2(x['promosi'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan {n2(x['py_j'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum = tunai {n2(x['gat'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan {n2(x['py_u'])} + imbalan kerja {n0(x['imbal'])} + amortisasi dibayar di muka {n0(pp['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- Lain-lain = laba pelepasan {n0(x['laba_lepas'])} + lain-lain {n0(x['ll'])} − provisi {n0(x['pb'])} = **{n0(x['lain'])}**.")
    w(f"- Laba usaha = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + ({n2(x['lain'])}) = **{n2(x['ebit'])}**. Penyusutan total {n2(x['py'])}; EBITDA {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = kredit investasi {n0(a0['ki'])} × 10% ÷ 12 = {n2(x['b_ki'])} + rekening koran {n2(a0['rk'])} × 12% ÷ 12 = {n2(x['b_rk'])} + bunga sewa {n2(ls['bunga'])} − pendapatan bunga {n0(x['pbg'])} = **{n2(x['keu'])}**. Laba sebelum pajak **{n2(x['lsp'])}**.")
    w(f"- PPh: ({n2(x['lsp_y'])} + {n0(x['kor_y'])} − 50.000.000) × 22% = {n2(x['pph_y'])} kumulatif; bulan ini {n2(x['pph_b'])}. Pajak tangguhan = {n0(a0['pt'])} − ({n0(x['pt'])}) = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih {n2(x['lb'])}**; penghasilan komprehensif lain {n0(x['oci_b'])}.")
    w()
    w(f'### {S_}.9 PPN dan modal kerja (K-80 sampai K-96)'); w()
    w(f"- PPN keluaran (K-80) = (dasar tagihan {n2(sum(KT[t][c]['tagihan'] for c in C))} + uang muka kontrak diterima {n0(sum(KT[t][c]['um'] for c in C))}) × 11% = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine = pool 4 sampai 10 {n2(x['pool_t'])} + rekrutmen {n0(x['rek'])} = {n2(x['ovt'])}. Dasar pembelian non-bahan = {n2(x['gat'])} + {n2(x['ovt'])} + promosi {n2(x['promosi'])} + khusus {n0(x['khusus'])} = {n2(x['dbl'])}.")
    w(f"- PPN masukan = ({n2(x['beli'])} + {n2(x['dbl'])} + {n0(x['capex'])}) × 11% × 90% = {n2(x['ppn_m'])}. Saldo PPN = {n2(a0['ppn'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − setoran {n2(x['setor'])} = **{n2(x['ppn'])}**.")
    w(f"- Utang PPh = {n2(a0['pph'])} + {n2(x['pph_b'])} − {n0(x['p25'])} − {n0(x['p29'])} = **{n2(x['pph'])}**.")
    w(f"- Utang bahan = {n2(x['beli'])} × 1,099 × 30 ÷ {D} = {n2(x['ub'])}. Utang lain = {n2(x['dbl'])} × 1,099 × 20 ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['gat'])} + {n2(x['ovt'])}) × 5 ÷ {D} = {n2(x['akr'])}.")
    w(f"- Imbalan kerja = {n0(a0['imb'])} + {n0(x['imbal'])} − {n0(x['pes'])} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(a0['prov'])} + {n0(x['pb'])} − {n0(x['pp'])} = {n0(x['prov'])}.")
    w(f"- Aset modal kerja = {n2(x['piut'])} − {n2(x['ck'])} + seragam {n2(x['pers'])} + aset kontrak {n2(x['ak'])} + uang muka pemasok {n0(x['ump'])} + dibayar di muka {n0(x['pre'])} = **{n2(x['mka'])}**.")
    w(f"- Liabilitas modal kerja = {n2(x['ub'])} + {n2(x['ul'])} + {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan {n0(x['imb'])} + PPh ({n2(x['pph'])}) + PPN {n2(x['ppn'])} + provisi {n0(x['prov'])} + liabilitas kontrak {n0(x['lk'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {S_}.10 Arus kas dan neraca (K-71, K-102, K-103)'); w()
    w(f"- Operasi = laba bersih {n2(x['lb'])} + penyusutan {n2(x['py'])} + pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n0(x['laba_lepas'])} − kenaikan aset modal kerja ({n2(x['mka'] - a0['mka'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'] - a0['mkl'])}) − pengukuran kembali {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- Investasi = {n0(x['hasil'])} − {n0(x['capex'])} − {n2(dv['kap'])} = **{n2(x['inv'])}**. Pendanaan sebelum rekening koran = −{n0(x['angs'])} − pokok sewa {n2(ls['pokok'])} + setoran {n0(x['modal_b'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    w(f"- Kas sebelum rekening koran = {n2(a0['kas'])} + {n2(x['op'])} + ({n2(x['inv'])}) + ({n2(x['fin0'])}) = {n2(x['kpre'])}; rekening koran {'ditarik' if x['rv'] > 0 else 'dilunasi'} {n2(abs(x['rv']))}; saldo {n2(x['rk'])} (plafon {n0(x['plaf'])}). **Kas akhir {n2(x['kas'])}**.")
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + modal kerja {n2(x['mka'])} + aset tetap {n2(x['fah'] - x['faa'])} + dalam penyelesaian {n0(x['adp'])} + hak guna {n2(ls['ro'])} + pengembangan {n2(dv['s1'])} + pajak tangguhan ({n0(x['pt'])}) = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + sewa {n2(ls['li'])} = **{n2(x['liab'])}**. **Ekuitas** = {n0(x['modal'])} + saldo laba {n2(x['sl'])} + ({n0(x['oci'])}) = **{n2(x['ek'])}**. Liabilitas + ekuitas = {n2(x['liab'] + x['ek'])}.")
    w()
w('## 6. Ringkasan'); w()
tb(['Pos'] + [NB[t] for t in T], [[nm] + [n0(R[t][kk]) for t in T] for nm, kk in (('Pendapatan bersih', 'pend'), ('Beban pokok penjualan', 'hpp'), ('Beban penjualan', 'bj'),
   ('Beban umum', 'bu'), ('Lain-lain', 'lain'), ('Laba usaha', 'ebit'), ('Beban keuangan bersih', 'keu'), ('Laba sebelum pajak', 'lsp'), ('Laba bersih', 'lb'), ('Arus kas operasi', 'op'),
   ('Arus kas investasi', 'inv'), ('Arus kas pendanaan', 'fin'), ('Kas akhir', 'kas'), ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'liab'), ('Ekuitas', 'ek'))])
w('## 7. Pemeriksaan sendiri'); w()
Z = periksa(); assert not [z for z in Z if z[2]]
par(f'{len(Z)} identitas dihitung dalam pecahan penuh dan semuanya tepat nol, termasuk kas metode langsung (dihitung terpisah dari laba).')
for nm in dict.fromkeys(z[1] for z in Z): w(f'- {nm}')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
