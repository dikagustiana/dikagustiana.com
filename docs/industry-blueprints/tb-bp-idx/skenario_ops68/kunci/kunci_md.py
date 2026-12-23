# Membangkitkan KUNCI.md OPS-68 dari hitungan pecahan yang sama dengan kunci.csv.
import runpy
g = runpy.run_path('/home/claude/skenario_ops68/kunci/hitung.py', run_name='hitung')
globals().update({k: v for k, v in g.items() if not k.startswith('__')})
B = []
def w(s=''): B.append(s)
def f(x, d=2):
    n = rnd(F(x) * 10**d); s = f'{abs(n):0{d + 1}d}'; a_, b_ = (s[:-d], s[-d:]) if d else (s, '')
    return ('−' if n < 0 else '') + f'{int(a_):,}'.replace(',', '.') + (',' + b_ if d else '')
def q(x, d=6):
    s = f(x, d); return s.rstrip('0').rstrip(',') if d and ',' in s else s
def pc(x): return q(F(x) * 100) + '%'
def tb(h, rows):
    w('| ' + ' | '.join(h) + ' |'); w('|' + '---|' * len(h))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(fn, ff=q): return ' / '.join(ff(fn(t)) for t in T)
NB = dict(zip(T, ['Januari', 'Februari', 'Maret']))
def vv(id_, **ix): return ' / '.join(q(V(id_, t, **ix)) for t in T)

w('# KUNCI OPS-68: agensi periklanan terpadu, dua engine (REKAAN)'); w()
w('Dihitung penyusun kunci dengan skrip aritmetika sendiri (`skenario_ops68/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa registry atau hasil mesin. Koma = desimal, titik = pemisah ribuan. Tiga angka berurutan berarti Januari / Februari / Maret. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Baris `AKUN:` debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari.'); w()
w('## 1. Cerita bisnis'); w()
w('Sebuah agensi periklanan rekaan menjalankan dua usaha. **Engine media** menjadi agen untuk televisi, digital, dan cetak (hanya menerima komisi, rebate, dan fee kinerja; uang pengiklan sebagian dititipkan) dan prinsipal untuk media luar ruang (membeli blok titik reklame lalu menjualnya). **Engine kreatif** menjual retainer bulanan dan proyek kampanye berbasis jam orang. Biaya SDM operasi dan penyusutan operasi dipakai bersama, 25% media dan 75% kreatif. Sebagian proyek (3%) dikerjakan untuk lini luar ruang sendiri dan dieliminasi.'); w()
w('Januari ramai: rekening koran 3 miliar dilunasi. Februari sepi: utilisasi kedua engine di bawah normal, timbul beban menganggur dan rugi, sehingga pajak tahun berjalan turun; bonus dan pesangon dibayar, sewa studio dimulai. Maret ramai lagi: THR, dividen, dan setoran kepada pemilik media menguras kas sampai di bawah kas minimum, sehingga rekening koran ditarik lagi; kendaraan pemasaran dijual.'); w()
w('## 2. Angka masukan'); w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'], [[NB[t], DAYS[t], q(HK[t]), q(IINF[t], 9), q(IUPAH[t])] for t in T])
w('### Kanal media')
tb(['Kanal', 'Peran', 'Unit', 'Nilai per unit', 'Komisi', 'Rebate', 'Fee per unit', 'Refund', 'Promo', 'Porsi kredit', 'Hari titip', 'Hari utang pemilik', 'Hari refund', 'Jam layanan/unit', 'Jam sistem/unit', 'Luas'],
   [[c, 'AGEN' if AGEN[c] else 'PRINSIPAL', tri(lambda t: MD[t][c]['vol']), tri(lambda t: MD[t][c]['harga'])] + [pc(E12(n_, T[0], c)) for n_ in ('TAKE_RATE', 'INSENTIF_PCT')]
    + [q(E12('LAYANAN_UNIT', T[0], c)), pc(E12('REFUND_PCT', T[0], c)), tri(lambda t: E12('PROMO_PCT', t, c), pc), pc(E12('PORSI_KREDIT', T[0], c))]
    + [q(E12(n_, T[0], c)) for n_ in ('HARI_TITIP', 'HARI_UTANG_PEMASOK', 'HARI_REFUND', 'JAM_LAYANAN_UNIT')] + [q(V('L2.E12.JAM_SISTEM_UNIT', c=c)), q(V('L2.E12.LUAS_KANAL', c=c))] for c in CM])
w(f'Luar ruang: tarif beli blok 38.000.000, hari stok 10, hangus 3%, porsi deposit 25%, deposit dibayar Februari 300.000.000, hari utang biaya 30, uang muka pengiklan 15 hari, biaya pemasangan 2.500.000 + 1.500.000 per unit (harga dasar). Selisih tagihan televisi 0,1%, cetak 0,2%.'); w()
w('### Engine kreatif')
tb(['Lini', 'Permintaan', 'Ditolak', 'Tanpa tagihan', 'Tarif', 'Diskon', 'Potongan KPI', 'Jam per unit (strategi / kreator / akun)', 'Ulang / mutu / tunggu', 'Jam alat per unit', 'Bahan per unit', 'Dinas per unit × biaya', 'Subkon per unit'],
   [[p, tri(lambda t: KR[t][(p, c)]['minta']), tri(lambda t: KR[t][(p, c)]['tolak']), tri(lambda t: KR[t][(p, c)]['tt']), tri(lambda t: KR[t][(p, c)]['harga']), pc(E8('DISKON_PCT', T[0], p=p, c=c)),
     pc(E8('POTONGAN_SLA_PCT', T[0], p=p, c=c)), ' / '.join(q(JU[(p, r)]) for r in RR), f'{pc(UL[p])} / {pc(QC[p])} / {pc(TG[p])}', q(JAU[p]), q(V('L2.E8.RESEP', p=p, m=BH)),
     f"{q(V('L2.E8.DINAS_UNIT', p=p))} × {q(V('L2.E8.TARIF_DINAS', p=p))}", q(E8('SUBKON_UNIT', p=p))] for p, c in zip(P, CK)])
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Faktor THR / bonus'], [[k, tri(lambda t: SD[t][k]['hc']), f(V('L1.9.GAJI_POKOK', k=k) + V('L1.9.TUNJANGAN', k=k), 0), pc(V('L1.9.LEMBUR_PCT', k=k)), f"{q(V('L1.9.FAKTOR_THR', k=k))} / {q(V('L1.9.FAKTOR_BONUS', k=k))}"] for k in K])
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Harga awal', 'Akumulasi awal'], [[a_, TUJ[a_], q(FA[T[0]][a_]['umur']), f(FA[T[0]][a_]['sisa'], 0), f(FA[T[0]][a_]['h0'], 0), f(FA[T[0]][a_]['ak0'], 0)] for a_ in A])
w(f"Neraca pembuka: aset {f(O['aset'], 0)} = liabilitas {f(O['liab'], 0)} + ekuitas {f(O['ek'], 0)}. Aset modal kerja {f(O['mka'], 0)}; liabilitas modal kerja {f(O['mkl'], 0)}. Isian lain seperti tertulis di `masukan/isian.csv`."); w()

for i, t in enumerate(T):
    n = i + 3; x = R[t]; D = DAYS[t]; em, ek, j = EM[t], EK[t], JM[t]; I = q(IINF[t], 9); M = MD[t]
    w(f'## {n}. {NB[t]} 2027 ({D} hari kalender, {q(HK[t])} hari kerja, indeks inflasi {I})'); w()
    w(f'### {n}.1 Pendapatan engine media (K-11 sampai K-16, K-20)')
    tb(['Kanal', 'NTB = unit × nilai', 'Komisi', 'Rebate', 'Fee kinerja', 'Refund', 'Komisi batal', 'Komisi neto', 'Pengurang promo', 'Pendapatan neto', 'Tagihan kredit = (NTB − refund + fee) × porsi'],
       [[c, f"{q(m['vol'])} × {q(m['harga'])} = {f(m['ntb'])}", f(m['kom']), f(m['reb']), f(m['fee']), f(m['refund']), f(m['kbatal']), f(m['kneto']), f(m['kurang']), f(m['neto']),
         f"{f(m['tagih'])} × {pc(m['pk'])} = {f(m['tk'])}"] for c in CM for m in [M[c]]])
    w(f'### {n}.2 Dana titipan, refund, dan utang pemilik media (K-21 sampai K-23)')
    tb(['Kanal agen', 'Refund dibayar', 'Piutang refund = dibayar × hari ÷ hari kalender', 'Refund dikonfirmasi', 'Dana diterima', 'Komisi dipotong', 'Setoran = awal + diterima − dikonfirmasi − komisi − target', 'Saldo titipan', 'Kewajiban kredit baru', 'Saldo utang pemilik media'],
       [[c, f(m['rb']), f"{f(m['rb'])} × {q(E12('HARI_REFUND', t, c))} ÷ {D} = {f(m['pr'])}", f"{f(m['pr0'])} + {f(m['rb'])} − {f(m['pr'])} = {f(m['rk'])}", f(m['dterima']), f(m['kpot']),
         f"{f(m['dt0'])} + {f(m['dterima'])} − {f(m['rk'])} − {f(m['kpot'])} − {f(m['target'])} = {f(m['setor'])}", f(m['dt']), f"({f(m['ntb_a'])} − {f(m['ref_a'])} − {f(m['kneto'])}) × {pc(m['pk'])} = {f(m['kb'])}",
         f"× {q(E12('HARI_UTANG_PEMASOK', t, c))} ÷ {D} = {f(m['up'])}"] for c in CM if AGEN[c] for m in [M[c]]])
    m = M[LR]
    w(f'### {n}.3 Blok titik reklame dan biaya langsung media (K-26, K-28 sampai K-29c)')
    w(f"- Unit dipakai {q(m['vol'])} × (1 − 1%) = {q(m['pakai'])}; hangus {q(m['su'])} × 3% = {q(m['hangus'])}; target stok {q(m['tstok'])}; dibeli {q(m['pakai'])} + {q(m['hangus'])} + {q(m['tstok'])} − {q(m['su'])} = {q(m['beli'])}; stok akhir {q(m['sak'])}.")
    w(f"- Nilai pembelian {f(m['beli_rp'])}; harga rata-rata ({f(m['sv'])} + {f(m['beli_rp'])}) ÷ ({q(m['su'])} + {q(m['beli'])}) = {f(m['avg'])}; blok terjual {f(m['hpp_blok'])}; hangus {f(m['hpp_hangus'])}; saldo blok {f(m['ev'])}.")
    w(f"- Deposit {f(m['dp0'])} + {f(m['dbayar'])} − dipakai min(tersedia; 25% pembelian {f(m['beli_rp'] / 4)}) = {f(m['dpakai'])}, saldo {f(m['dp'])}. Biaya pemasangan {q(m['biaya_u'])} × {q(m['pakai'])} × {I} = {f(m['tur'])}.")
    w(f"- Utang biaya langsung ({f(m['beli_rp'])} − {f(m['dpakai'])} + {f(m['tur'])}) × {q(FPPNM)} × 30 ÷ {D} = {f(m['ubi'])}. Uang muka pengiklan = NTB prinsipal bulan berikut yang tidak dijual kredit = {f(m['um_ntb'])} × (1 − {pc(m['um_pk'])}) = {f(m['um_dasar'])}; × 15 ÷ {D} = {f(m['um'])}. Selisih tagihan: " + '; '.join(f"{c} {f(M[c]['selisih'])}" for c in CM if M[c]['selisih']) + '.'); w()
    w(f'### {n}.4 Engine kreatif: volume, pendapatan, tagihan (K-112 sampai K-119)')
    tb(['Lini', 'Ditagih', 'Dikerjakan', 'Kotor', 'Diskon', 'Potongan KPI', 'Neto', 'Biaya dinas', 'Ditagih ulang = dinas × porsi × ditagih ÷ dikerjakan', 'Subkon', 'Biaya lain', 'Bahan'],
       [[p, q(VP[t][p]['tag']), q(VP[t][p]['kerja']), f(r_['kot']), f(r_['disk']), f(r_['sla']), f(r_['neto']), f(d['dinas']), f(d['tagih']), f(d['sub']), f(d['lain']), f(d['bahan'])] for p, c in zip(P, CK) for r_, d in [(KR[t][(p, c)], DL[t][p])]])
    tb(['Kanal', 'Aset kontrak akhir', 'Diakui dari uang muka', 'Liabilitas kontrak akhir', 'Dasar tagihan', 'Dasar piutang = dasar tagihan × (1 − internal)', 'Dasar PPN = (dasar tagihan + uang muka diterima) × (1 − internal)'],
       [[c, f"{f(k_['neto'])} × {q(E8('HARI_BELUM_TAGIH', t, c=c))} ÷ {D} = {f(k_['ak'])}", f"min({f(k_['lk0'])} + {f(k_['um'])}; {f(k_['neto'])}) = {f(k_['diakui'])}", f(k_['lk']),
         f"{f(k_['neto'])} − ({f(k_['ak'])} − {f(k_['ak0'])}) − {f(k_['diakui'])} = {f(k_['tagihan'])}", f(k_['dasar']), f(k_['dppn'])] for c in CK for k_ in [KT[t][c]]])
    w(f'### {n}.5 Jam, utilisasi, bahan (K-110, K-120 sampai K-125)')
    tb(['Peran', 'Jam reguler = (orang + harian) × jam × hadir', 'Jam kapasitas', 'Jam dibutuhkan', 'Utilisasi'],
       [[r, f"({q(u['orang'])} + {q(u['harian'])}) × {q(u['js'])} × {q(u['hadir'])} = {q(u['reg'])}", q(u['kap']), q(j['r'][r]['butuh']), q(j['r'][r]['util'])] for r in RR for u in [TN[t][r]]])
    w(f"- Peran penentu {j['pen']} {q(j['upen'], 9)}. Terserap = min(1; {q(j['bt'])} ÷ {q(j['kp'])}) = {q(j['serap'], 9)}. Jam orang " + ' / '.join(q(j['jo'][p]) for p in P) + '; jam alat ' + ' / '.join(q(j['ja'][p]) for p in P) + '.')
    v = INV[t]
    w(f"- Bahan: pakai {q(v['pakai'])}, target stok {q(v['target'])}, dibeli {q(v['beli'])} × {q(v['harga'])} = {f(v['beli_rp'])}; harga rata-rata ({f(v['sv'])} + {f(v['beli_rp'])}) ÷ ({q(v['su'])} + {q(v['beli'])}) = {f(v['avg'], 6)}; saldo akhir {q(v['sak'])} satuan, {f(v['ev'])}."); w()
    w(f'### {n}.6 SDM, aset, sewa (H, I, J)')
    tb(['Kelompok', 'Orang', 'Gaji bulanan', 'Upah harian', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
       [[k, q(d['hc'])] + [f(d[z]) for z in ('gaji', 'har', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr1', 'bon1')] for k in K for d in [SD[t][k]]])
    w(f"- Upah harian: media {q(UH[t]['jm'])} jam × {q(UH[t]['tj'])} = {f(UH[t]['media'])}; kreatif {q(UH[t]['jk'])} jam × {q(UH[t]['tj'])} = {f(UH[t]['krea'])}. Orang pitch {q(PITCH[t])}.")
    w('- Penyusutan: ' + '; '.join(f"{a_} {f(FA[t][a_]['peny'])}" for a_ in A) + f"; hak guna {f(x['prou'])}. Menurut tujuan: PABRIK {f(peny_tuj(t, 'PABRIK'))}, JUAL {f(peny_tuj(t, 'JUAL'))}, UMUM {f(peny_tuj(t, 'UMUM'))}.")
    sw = LS[t][L[0]]
    w(f"- Sewa: awal {f(sw['li0'])} + tambahan {f(sw['tambah'])} + bunga {f(sw['bunga'])} − bayar {f(sw['bayar'])} = {f(sw['li'])}; hak guna {f(sw['ro'])}. Dibayar di muka: {f(PP[t]['awal'])} + {f(PP[t]['bayar'])} − {f(PP[t]['amort'])} = {f(PP[t]['akhir'])}."); w()
    for nm, e, GG, bs, ax, key in (('media (K-30 sampai K-37)', em, GM, BM, CM, 'c'), ('kreatif (K-129 sampai K-137)', ek, GK, BK, P, 'p')):
        w(f"### {n}.{7 if key == 'c' else 8} Pool dan beban pokok engine {nm}")
        if key == 'c': w(f"Jam layanan {q(em['jlt'])} ÷ jam tersedia {q(em['jt'])} = utilisasi {q(em['ut'], 9)}."); w()
        w(f"Faktor serap {q(e['fs'], 9)}."); w()
        tb(['Pool', 'Isi dasar', 'Variabel', 'Tetap', 'Bertarif', 'Basis'] + [f'Alokasi {a_}' for a_ in ax],
           [[g_, f(e['pool'][g_]), f(e['var'][g_]), f(e['tet'][g_]), f(e['ger'].get(g_, 0)), bs[g_]] + [f(e['al'][a_][g_]) for a_ in ax] for g_ in GG])
        tb(['Anggota', 'Upah langsung', 'Alokasi pool', 'Bagian bertarif', 'Overhead', 'Beban pokok langsung'], [[a_, f(d['upah']), f(d['oa']), f(d['og']), f(d['ovh']), f(d['bl' if key == 'c' else 'hpp'])] for a_ in ax for d in [e[key][a_]]])
        w(f"Beban menganggur {f(e['idle'])}" + ('' if key == 'c' else f"; tenaga menganggur {f(e['sdm'])} × (1 − {q(j['serap'], 9)}) = {f(e['bench'])}") + f". **Beban pokok engine = {f(e['hpp'])}**."); w()
    w(f'### {n}.9 Laba rugi (K-142, F, G, K-100)')
    w(f"- **Pendapatan bersih** = pendapatan neto enam kanal {f(sum(x['neto'].values()))} + tagihan ulang dinas {f(x['tagih'])} − internal {f(x['internal'])} = **{f(x['pend'])}**.")
    w(f"- **Beban pokok** = {f(em['hpp'])} + {f(ek['hpp'])} − {f(x['internal'])} = **{f(x['hpp'])}**; laba kotor {f(x['pend'] - x['hpp'])}.")
    w(f"- **Beban penjualan** = komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} + penyusutan JUAL {f(peny_tuj(t, 'JUAL'))} + kerugian piutang {f(x['bck'])} + khusus engine {f(x['khusus'])} = **{f(x['bj'])}**.")
    w(f"- **Beban umum** = tunai {f(x['gat'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + penyusutan UMUM {f(peny_tuj(t, 'UMUM'))} + imbalan kerja {f(x['imbal'])} + amortisasi dibayar di muka {f(PP[t]['amort'])} + biaya bersama {f(x['bersama'])} = **{f(x['bu'])}**.")
    w(f"- Lain-lain = {f(x['lepas'])} + {f(x['ll'])} − {f(x['pb'])} = {f(x['lain'])}. **Laba usaha {f(x['ebit'])}**; penyusutan {f(x['ptot'])}; EBITDA {f(x['ebit'] + x['ptot'])}.")
    w(f"- Beban keuangan = {f(x['bki'])} + {f(x['brk'])} + {f(x['bsw'])} − {f(x['pbg'])} = {f(x['keu'])}. **Laba sebelum pajak {f(x['lsp'])}**.")
    w(f"- PPh: ({f(x['lspy'])} + {f(x['kory'])} − 50.000.000) = {f(x['pkp'])}, × 22% = {f(x['pphy'])}; beban kini {f(x['pphy'])} − {f(x['pphy0'])} = {f(x['pph'])}; tangguhan {f(x['bpt'])}. **Laba bersih {f(x['lb'])}**; OCI {f(x['oci'])}."); w()
    w(f'### {n}.10 Pajak dan modal kerja (L, M)')
    tb(['Kanal', 'Dasar piutang tanpa PPN', 'PPN di dalam piutang', 'Hari', 'Piutang = (dasar + PPN) × hari ÷ hari kalender', 'Cadangan', 'Dasar PPN keluaran'], [[c, f(x['dpiut'][c]), f(x['ppnp'][c]), q(x['dso'][c]), f(x['piut'][c]), f(x['ck'][c]), f(x['dppn'][c])] for c in C])
    w(f"- PPN keluaran = ({f(sum(x['dppn'].values()))} + {f(x['tagih'])}) × 11% = {f(x['ppnk'])}.")
    w(f"- Overhead tunai = media {f(em['tunai'])} + kreatif {f(ek['tunai'])} = {f(x['ovt'])}. Dasar non-bahan = {f(x['gat'])} + {f(x['ovt'])} + {f(x['promosi'])} + {f(x['khusus'])} = {f(x['dbl'])}.")
    w(f"- PPN masukan = (bahan bersih {f(INV[t]['beli_rp'])} − {f(x['internal'])} = {f(x['beli_b'])}; + {f(x['dbl'])} + capex {f(x['capex'])} + blok dan pemasangan {f(x['dmed'])}) × 11% × 90% = {f(x['ppnm'])}.")
    w(f"- **Saldo PPN** = {f(x['ppn0'])} + {f(x['ppnk'])} − {f(x['ppnm'])} − setoran {f(x['setor'])} = **{f(x['ppn'])}**. **Utang PPh** = {f(x['uph0'])} + {f(x['pph'])} − {f(x['p25'])} − {f(x['p29'])} = **{f(x['uph'])}**.")
    w(f"- Utang bahan {f(x['ub'])}; utang lain-lain {f(x['ul'])}; akrual ({f(x['gat'])} + {f(x['ovt'])}) × 5 ÷ {D} = {f(x['akr'])}; imbalan kerja {f(x['imb'])}; provisi {f(x['prov'])}.")
    sm = x['sm']
    w(f"- **Aset modal kerja** = {f(sum(x['piut'].values()))} − {f(sum(x['ck'].values()))} + persediaan {f(x['pers'])} + piutang refund {f(sm['pr'])} + deposit {f(sm['dp'])} + aset kontrak {f(x['akt'])} + uang muka dinas {f(ek['umd'])} + uang muka pemasok {f(x['ump'])} + dibayar di muka {f(PP[t]['akhir'])} = **{f(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = {f(x['ub'])} + {f(x['ul'])} + {f(x['akr'])} + THR {f(x['thr'])} + gaji {f(x['ug'])} + BPJS {f(x['ubp'])} + bonus {f(x['bon'])} + {f(x['imb'])} + PPh {f(x['uph'])} + PPN {f(x['ppn'])} + {f(x['prov'])} + titipan {f(sm['dt'])} + pemilik media {f(sm['up'])} + uang muka pengiklan {f(sm['um'])} + utang biaya {f(sm['ubi'])} + liabilitas kontrak {f(x['lkt'])} = **{f(x['mkl'])}**."); w()
    w(f'### {n}.11 Arus kas dan neraca (K-71, K-102, K-103)')
    w(f"- **Operasi** = {f(x['lb'])} + {f(x['ptot'])} + ({f(x['bpt'])}) − {f(x['lepas'])} − ({f(x['mka'])} − {f(x['mka0'])}) + ({f(x['mkl'])} − {f(x['mkl0'])}) − {f(x['ukur'])} = **{f(x['op'])}**.")
    w(f"- **Investasi** = {f(x['hasil'])} − {f(x['capex'])} = **{f(x['inv'])}**. **Pendanaan sebelum rekening koran** = {f(x['cair'])} − {f(x['angs'])} − {f(x['pokok'])} + {f(x['setor_modal'])} − {f(x['div'])} = **{f(x['fin0'])}**.")
    w(f"- Kas sebelum rekening koran {f(x['kas0'])} + {f(x['op'])} + ({f(x['inv'])}) + ({f(x['fin0'])}) = {f(x['pre'])}; penarikan (pelunasan) {f(x['rv'])}; **kas akhir {f(x['kas'])}**; saldo rekening koran {f(x['rk'])}.")
    w(f"- **Aset** = {f(x['kas'])} + {f(x['mka'])} + ({f(x['fh'])} − {f(x['fk'])}) + AdP {f(x['adp'])} + hak guna {f(x['rou'])} + pajak tangguhan {f(x['pt'])} = **{f(x['aset'])}**.")
    w(f"- **Liabilitas** = {f(x['mkl'])} + {f(x['ki'])} + {f(x['rk'])} + {f(x['lsw'])} = **{f(x['liab'])}**. **Ekuitas** = {f(x['modal'])} + {f(x['sl'])} + ({f(x['ao'])}) = **{f(x['ek'])}**. Selisih {q(x['aset'] - x['liab'] - x['ek'])}."); w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`)'); w()
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in rd(OUT + '/kunci.csv')}
tb(['Pos', 'Label'] + list(NB.values()), [[r['id'], r['label_id']] + [f(kv[(r['id'], t)], 0) for t in T] for r in rd(OUT + '/POS-LAPORAN.csv')])
w('## 7. Pemeriksaan sendiri'); w()
pr = periksa(); nm = list(dict.fromkeys(b_ for _, b_, _ in pr)); dd = {(a_, b_): v for a_, b_, v in pr}
tb(['Identitas'] + list(NB.values()), [[z] + [q(dd[(t, z)]) for t in T] for z in nm])
w('Di `tulis.py` juga diuji: jumlah semua akun neraca TB nol tiap bulan; jumlah akun laba rugi menurut sifat (tanpa `IDLE` dan `K8_BENCH`) sama dengan minus laba bersih kumulatif; id dan jumlah anggota cocok dengan POS-LAPORAN, POS-RINCI, dan AKUN-TB.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(B) + '\n'); print('KUNCI.md', len(B), 'baris')
