# Membangkitkan KUNCI.md OPS-39 dari hitung.py.
import sys
sys.path.insert(0, '/home/claude/skenario_ops39/kunci')
from hitung import *

def n(v, d=0):
    x = rnd(v, d); s = f'{abs(x):0{d + 1}d}'; i, f = (s[:-d], s[-d:]) if d else (s, '')
    f = f.rstrip('0')
    return ('-' if x < 0 else '') + f'{int(i):,}'.replace(',', '.') + (',' + f if f else '')
def u(v): return n(v, 4)
def pc(v): return n(F(v) * 100, 4) + '%'
B = dict(zip(T, ('Januari', 'Februari', 'Maret')))
o = []
def w(s=''): o.append(s)
def tab(h, rows):
    w('| ' + ' | '.join(h) + ' |'); w('|' + '---|' * len(h))
    for r in rows: w('| ' + ' | '.join(str(x) for x in r) + ' |')
    w()
def tiga(f, id_, **kw):
    v = [f(g(id_, t, **kw)) for t in T]; return v[0] if len(set(v)) == 1 else ' / '.join(v)

w('# KUNCI OPS-39: freight forwarder lima moda dengan gudang konsolidasi (REKAAN)'); w()
w('Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-39 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Angka di langkah hitung ditampilkan terbulat; hitungannya tidak dibulatkan.'); w()
w('## 1. Cerita bisnis'); w()
w('Sebuah freight forwarder rekaan menjual jasa angkut lewat lima moda kepada pelanggan kontrak dan pelanggan spot. Empat moda sepenuhnya diangkut carrier; pickup lokal sebagian dilayani delapan unit milik sendiri dan sisanya vendor. Kargo laut LCL lewat gudang konsolidasi sendiri: diterima, disimpan, lalu dimuat. Barang itu milik pelanggan, jadi tidak ada penjualan atau persediaan barang. Ada tiga jasa pendukung: kepabeanan, agen tujuan, dan handling konsolidasi.'); w()
w('Februari sepi, sehingga kedua engine menanggung beban kapasitas menganggur. Pada bulan itu perusahaan juga membeli forklift, mulai menyewa perluasan gudang, menarik pinjaman, dan membayar bonus. Maret ramai: tarif beli laut FCL naik, THR dan dividen dibayar, dan kendaraan pemasaran dilepas. Karena hanya 10% pendapatan freight kena PPN sedangkan beban carrier membawa PPN masukan penuh, saldo PPN lebih bayar terus membesar.'); w()

w('## 2. Angka masukan dalam bahasa biasa'); w()
w('### 2.1 Kalender dan indeks (K-05, K-07)'); w()
tab(['Bulan', 'Hari kalender', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Indeks upah'],
    [[B[t], DAYS[t], n(HK[t]), pc(g('L1.1.INFLASI', t)), n(IINF[t], 8), n(IUPAH[t], 4)] for t in T])
w('### 2.2 Freight per moda dan kanal (K-10 sampai K-15)'); w()
tab(['Moda', 'Kanal', 'Shipment Jan / Feb / Mar', 'Berat aktual', 'Volume m3', 'Kg per m3', 'Kapasitas', 'Porsi carrier', 'Sell rate', 'Buy rate', 'Biaya tambahan', 'Potongan', 'Klaim'],
    [[v, c, tiga(n, 'L3.OPS39.VOL_SHIPMENT', v=v, c=c), n(FR[T[0]][v, c]['akt']), n(FR[T[0]][v, c]['m3'], 2), n(g('L3.OPS39.FAKTOR_VOLUMETRIK', v=v)),
      n(g('L3.OPS39.KAP_RUANG', v=v)), pc(FR[T[0]][v, c]['pc']), tiga(n, 'L3.OPS39.TARIF_JUAL_KG', v=v, c=c), tiga(n, 'L3.OPS39.TARIF_BELI_KG', v=v, c=c),
      n(g('L3.OPS39.BIAYA_TAMBAHAN', v=v, c=c)), pc(g('L2.E6.DISKON_PCT', v=v, c=c)), pc(g('L2.E6.KLAIM_PCT', v=v, c=c))] for v in V6 for c in C])
w('Jam lewat hanya laut FCL spot: 1 jam × Rp 900.000 per shipment.'); w()
w('### 2.3 Semua baris masukan'); w()
w('Daftar lengkap isian, supaya setiap angka di langkah hitung bisa dilacak. Tanda * berarti semua bulan.'); w()
lab = {r['id']: r.get('label_id') or r.get('label') or '' for r in rd(OUT + '/DAFTAR-INPUT.csv')}
gab = {}
for (id_, idx, per), v in ISI.items():
    if not id_.startswith('L3.OPS39.') or 'v=' not in idx or id_ in ('L3.OPS39.TARIF_JASA', 'L3.OPS39.BIAYA_JASA'): gab.setdefault((id_, idx), []).append((per, v))
def nv(v):
    try: return n(F(v), 6)
    except ValueError: return v
tab(['Input', 'Arti', 'Untuk', 'Nilai'], [[f'`{k[0]}`', lab.get(k[0], ''), k[1].replace('|', ', ') or '-',
     '; '.join((f'{p[-2:]}: ' if p != '*' else '*: ') + nv(v) for p, v in q)] for k, q in gab.items()])
w('### 2.4 Neraca pembuka 31 Desember 2026'); w()
tab(['Akun', 'Debit (kredit)'], [[k, n(v)] for k, v in TB0.items()])
w(f'Jumlah {n(sum(TB0.values()))}. Aset {n(OPEN["aset"])} = liabilitas {n(OPEN["liab"])} + ekuitas {n(OPEN["ek"])}. Aset modal kerja pembuka {n(OPEN["mka"])}; liabilitas modal kerja pembuka {n(OPEN["mkl"])}.'); w()

for i, t in enumerate(T):
    s_ = 3 + i; x = R[t]; z = x['z']; D = DAYS[t]; c_ = CO[t]; e6, e1 = c_['e6'], c_['e1']; I = n(IINF[t], 8); ar = AR[t]['v'][PKP]; ba = BA[t]; ig = IG[t]; cg = CG[t]; gd = GD[t]
    w(f'## {s_}. Hitungan {B[t]} 2027 ({D} hari, {n(HK[t])} hari kerja, indeks inflasi {I}, indeks upah {n(IUPAH[t], 4)})'); w()
    w(f'### {s_}.1 Pendapatan freight (K-10 sampai K-16)'); w()
    tab(['Moda', 'Kanal', 'Berat ditagih = max(aktual; volumetrik)', 'Shipment × tarif per shipment = tarif dasar', 'Tambahan', 'Jam lewat', 'Potongan', 'Klaim', 'Neto'],
        [[v, c, f"max({n(q['akt'])}; {n(q['volu'], 2)}) = {n(q['cw'], 2)}", f"{n(q['n'])} × {n(q['hj'])} = {n(q['dasar'])}", n(q['tamb']), n(q['lewat']), n(q['pot']), n(q['klaim']), n(q['neto'])] for (v, c), q in FR[t].items()])
    w(f"Neto per kanal: kontrak {n(NETO_C[t][KTR])}; spot {n(NETO_C[t][SPT])}; jumlah **{n(x['fr'])}**."); w()
    w(f'### {s_}.2 Beban carrier dan vendor (K-12, K-25)'); w()
    tab(['Moda', 'Kanal', 'Shipment vendor × buy rate per shipment', 'Sendiri'], [[v, c, f"{n(q['nv'], 2)} × {n(q['hb'])} = {n(q['vendor'])}", n(q['ns'], 2)] for (v, c), q in FR[t].items()])
    w(f"Jumlah beban carrier dan vendor **{n(ba['vendor'])}**."); w()
    w(f'### {s_}.3 Armada pickup (K-18 sampai K-24, K-26, K-27)'); w()
    w(f"- Hari siap {n(ar['hs'], 2)}; unit-hari siap {n(ar['unit'])} × {n(ar['hs'], 2)} = {n(ar['uhs'], 2)}. Unit-hari terpakai {n(ar['ns'], 2)} ÷ 1,3 = {u(ar['uhp'])}. Utilisasi {u(AR[t]['util'])}; faktor serap min(1; {u(AR[t]['util'])} ÷ 0,80) = {u(AR[t]['fs'])}.")
    w(f"- Km bermuatan {n(ar['kmm'], 2)} ÷ (1 − 0,4) = km total {u(ar['km'])}.")
    for m in M:
        q = BH[t][m]
        w(f"- {m}: pakai {u(q['pk'])}; target {u(q['pkn'])} × {n(g('L2.E6.DIO_INPUT', t, m=m))} ÷ {D} = {u(q['target'])}; beli {u(q['pk'])} + {u(q['target'])} − {u(q['su'])} = {u(q['beli'])} × {n(q['h'])} = {n(q['rp'])}; rata-rata ({n(q['sv'])} + {n(q['rp'])}) ÷ ({u(q['su'])} + {u(q['beli'])}) = {u(q['avg'])}; beban {n(q['pk'] * q['avg'])}; saldo {n(q['ev'])}.")
    w(f"- Uang jalan {n(ba['uj'])}; biaya rute {n(ba['rute'])}; kasbon {n(ba['uj'])} × 3 ÷ {D} = {n(ba['kasbon'])}. Uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan.")
    w(f"- Servis ({u(ar['km'])} × 250 + 8 × 400.000) × {I} = {n(ba['servis'])}. Perbaikan darurat {n(ba['darurat'])}; klaim pulih {n(ba['pulih'])}; piutang klaim = klaim bulan ini min({n(ba['pulih'])}; {n(ba['pulih'])} × 45 ÷ {D}) = {n(ba['pk_ini'])} + sisa klaim bulan lalu min({n(BA[T[i - 1]]['pulih'] if i else 0)}; {n(BA[T[i - 1]]['pulih'] if i else 0)} × {n(max(0, 45 - D))} ÷ {n(DAYS[T[i - 1]]) if i else 'hari kalender'}) = {n(ba['pk_lalu'])}; jumlah {n(ba['pklaim'])}."); w()
    w(f'### {s_}.4 Gudang dan jasa (K-150, K-110, K-122, K-120, K-121, K-111, K-151)'); w()
    w(f"- M3 konsolidasi: kontrak {n(gd['m3k'][KTR], 2)}, spot {n(gd['m3k'][SPT], 2)}. M3 keluar × 95% dan 90%: {n(gd['kel'][KTR], 2)} + {n(gd['kel'][SPT], 2)} = {n(gd['keluar'], 2)}.")
    w(f"- Target isi {n(GD[T[nx(i)]]['keluar'], 2)} × 4 ÷ {D} = {u(ig['target'])}; kebutuhan {n(gd['keluar'], 2)} + {u(ig['target'])} − {u(ig['awal'])} = {u(ig['butuh'])}; diterima ÷ 0,998 = {u(ig['terima'])}; isi akhir {u(ig['akhir'])}."); w()
    tab(['Aktivitas', 'Jam tersedia', 'Kapasitas m3', 'M3 ditangani', 'Jam alat', 'Jam orang', 'Jam orang tersedia', 'Rasio alat / m3 / orang', 'Utilisasi'],
        [[s, n(q['av'], 2), n(q['kap'], 2), u(q['ua']), u(q['jm']), u(q['jo']), n(q['joav']), ' / '.join(u(q[k]) for k in ('r1', 'r2', 'r3')), u(q['util'])] for s, q in cg['s'].items()])
    w(f"Utilisasi penentu {u(cg['umax'])}; ruang {u(ig['akhir'])} × 1,25 ÷ 450 = {u(cg['ur'])}; faktor serap {u(cg['fs'])}. Jam alat {u(cg['jm'])}; jam orang {u(cg['jo'])}."); w()
    tab(['Jasa', 'Volume × tarif = pendapatan', 'Volume × biaya × indeks = beban pokok'],
        [[v, f"{n(gd['vj'][v], 3)} × {n(g('L3.OPS39.TARIF_JASA', t, v=v))} = {n(gd['pj'][v])}", f"{n(gd['vj'][v], 3)} × {n(g('L3.OPS39.BIAYA_JASA', t, v=v))} × {I} = {n(gd['hj'][v])}"] for v in V1])
    w(f"Jumlah pendapatan jasa **{n(x['jasa'])}**; beban pokok jasa {n(e1['hj'])}."); w()
    w(f'### {s_}.5 SDM (K-50 sampai K-58)'); w()
    uh = UH[t]
    w(f"Upah harian E6: ({n(uh['jam6'], 2)} jam × 25.000 + premi {n(uh['prem'])}) × 1,05 = {n(uh['e6'])}. Borongan E1: {n(cg['s'][S[2]]['ua'], 2)} × 9.000 × 1,05 = {n(uh['e1'])}."); w()
    tab(['Kelompok', 'Orang × dasar upah × (1 + lembur)', 'Upah harian', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
        [[k, f"{n(q['hc'])} × {n(q['dasar'])} × {n(1 + g('L1.9.LEMBUR_PCT', t, k=k), 2)} = {n(q['gaji'])}"] + [n(q[a_]) for a_ in ('uh', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k, q in SD[t].items()])
    w(f'### {s_}.6 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)'); w()
    tab(['Aset', 'Tujuan', 'Harga awal', 'Belanja', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'Laba pelepasan'], [[a_, q['tuj']] + [n(q[k]) for k in ('h0', 'capex', 'peny', 'h', 'ak', 'laba')] for a_, q in FA[t].items()])
    l_ = LS[t]; p_ = PP[t]
    w(f"- Sewa: tambah {n(l_['tambah'])} (36 pembayaran 40.000.000 di muka, 11% ÷ 12 per bulan); bunga {n(l_['bunga'])}; bayar {n(l_['bayar'])}; pokok {n(l_['pokok'])}; liabilitas {n(l_['liab'])}; penyusutan {n(l_['peny'])}; aset hak guna {n(l_['rou'])}.")
    w(f"- Dibayar di muka: {n(p_['awal'])} + {n(p_['bayar'])} − ({n(p_['am_l'])} + {n(p_['am_b'])}) = {n(p_['akhir'])}."); w()
    w(f'### {s_}.7 Pool dan beban pokok (K-29 sampai K-37, K-129 sampai K-137, K-152)'); w()
    b_ = c_['bers']
    w(f"Biaya bersama: LANGSUNG {n(b_['L'])}; TIDAK_LANGSUNG {n(b_['TL'])}; STAF_PABRIK {n(b_['SP'])}; penyusutan PABRIK {n(b_['PY'])}; jumlah {n(sum(b_.values()))}. E6 45%, E1 55%."); w()
    for nm, e, G in (('E6', e6, G6), ('E1', e1, G1)):
        tab([f'Pool {nm}', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian bertarif'], [[k] + [n(e[a_].get(k, 0)) for a_ in ('pool', 'var', 'tet', 'ser', 'ger')] for k in G]
            + [['**jumlah**'] + [n(sum(e[a_].values())) for a_ in ('pool', 'var', 'tet', 'ser', 'ger')]])
        w(f"Beban menganggur {nm} = tetap − terserap = {n(e['idle'])}."); w()
    h_ = e6['v'][PKP]; bp = ba['v'][PKP]
    w(f"- Beban pokok pickup = upah pengemudi {n(h_['upah'])} + solar {n(bp['bbm'])} + pelumas dan ban {n(bp['awat'])} + servis {n(bp['servis'])} + darurat {n(bp['darurat'])} + uang jalan {n(bp['uj'])} + rute {n(bp['rute'])} + vendor {n(bp['vendor'])} + overhead {n(h_['ovh'])} = {n(h_['hpp'])}.")
    w(f"- Beban pokok E6 = carrier empat moda {n(sum(e6['v'][v]['hpp'] for v in V6[:4]))} + pickup {n(h_['hpp'])} + menganggur {n(e6['idle'])} = **{n(e6['hpp'])}**.")
    w(f"- Beban pokok E1 = upah gudang {n(e1['upah'])} + biaya gudang {n(e1['gud'])} + menganggur {n(e1['idle'])} + jasa {n(e1['hj'])} = **{n(e1['hpp'])}**.")
    w(f"- Overhead tunai E6 = pool 4–9 {n(e6['ptunai'])} + servis + rute + carrier + darurat = {n(e6['tunai'])} (tanpa uang jalan, yang dibayar tunai lewat kasbon); E1 = pool 4–10 = {n(e1['tunai'])}.")
    w('- GP per kg: ' + '; '.join(f'{v} {u(GPKG[t][v])}' for v in V6) + '.'); w()
    w(f'### {s_}.8 Laba rugi (K-41 sampai K-45, K-100, K-83 sampai K-87)'); w()
    w(f"- Pendapatan {n(x['fr'])} + {n(x['jasa'])} = **{n(x['pend'])}**; beban pokok {n(e6['hpp'])} + {n(e1['hpp'])} = {n(x['hpp'])}; laba kotor {n(x['lk'])}.")
    w(f"- Beban penjualan = komisi {n(x['komisi'])} + promosi {n(x['promosi'])} + listing {n(x['listing'])} + SDM {n(SD[t]['JUAL']['tot'])} + penyusutan {n(x['peny_jual'])} + kerugian piutang {n(x['bck'])} + khusus engine {n(KHUSUS[t])} = {n(x['bj'])}.")
    w(f"- Beban umum = tunai 96.000.000 × {I} = {n(x['gat'])} + SDM {n(SD[t]['UMUM']['tot'])} + penyusutan {n(x['peny_umum'])} + imbalan kerja {n(x['imbal'])} + amortisasi {n(p_['amort'])} + alokasi entitas {n(x['alok'])} = {n(x['bu'])}.")
    w(f"- Lain-lain = pelepasan {n(x['lepas'])} + input {n(x['ll'])} − provisi {n(x['pb'])} + klaim pulih {n(ba['pulih'])} = {n(x['lain'])}. Laba usaha **{n(x['ebit'])}**; penyusutan {n(x['peny'])}; EBITDA {n(x['ebit'] + x['peny'])}.")
    w(f"- Beban keuangan = {n(z['ki'])} × 10% ÷ 12 = {n(x['b_ki'])} + revolver {n(x['b_rk'])} + bunga sewa {n(l_['bunga'])} − pendapatan bunga {n(x['pbunga'])} = {n(x['keu'])}. Laba sebelum pajak {n(x['lsp'])}.")
    w(f"- Penghasilan kena pajak kumulatif {n(z['pkp'])} + {n(x['lsp'])} + {n(x['kor'])} = {n(x['pkp'])}; × 22% = {n(x['pph_ytd'])}; pajak kini {n(x['pph_ytd'])} − {n(z['pph_ytd'])} = {n(x['pajak'])}; tangguhan {n(x['bpt'])}. Laba bersih **{n(x['lb'])}**; komprehensif {n(x['lb'] + x['ocib'])}."); w()
    w(f'### {s_}.9 PPN dan PPh (K-80 sampai K-84)'); w()
    w(f"- Keluaran = ({n(x['fr'])} × 10% + {n(x['jasa'])}) × 11% = {n(x['ppn_k'])}.")
    w(f"- Dasar non-bahan = umum {n(x['gat'])} + overhead tunai {n(x['tunai'])} + promosi {n(x['promosi'])} + listing {n(x['listing'])} + khusus {n(KHUSUS[t])} = {n(x['dl'])}. Masukan = ({n(x['beli'])} + {n(x['dl'])} + {n(x['capex'])}) × 11% × 90% = {n(x['ppn_m'])}.")
    w(f"- Saldo PPN = {n(z['ppn'])} + {n(x['ppn_k'])} − {n(x['ppn_m'])} − setoran {n(x['setor'])} = **{n(x['ppn'])}**.")
    w(f"- Utang PPh = {n(z['pph'])} + {n(x['pajak'])} − {n(x['p25'])} − {n(x['p29'])} = {n(x['pph'])}."); w()
    w(f'### {s_}.10 Modal kerja (K-90 sampai K-96)'); w()
    w('- Piutang: ' + '; '.join(f"{c} {n(NETO_C[t][c])} × 1,011 × {n(g('L1.14.DSO', t, c=c))} ÷ {D} = {n(x['piut_c'][c])}, cadangan {n(x['ckpn_c'][c])}" for c in C) + '.')
    w(f"- Talangan {n(g('L3.OPS39.TALANGAN_BULAN', t))} × 18 ÷ {D} = {n(x['tal'])}.")
    w(f"- Aset modal kerja = {n(x['piut'])} − {n(x['ckpn'])} + persediaan {n(x['pers'])} + kasbon {n(x['kasbon'])} + klaim {n(x['pklaim'])} + talangan {n(x['tal'])} + uang muka pemasok {n(x['umpk'])} + dibayar di muka {n(x['prepaid'])} = **{n(x['mka'])}**.")
    w(f"- Utang usaha {n(x['beli'])} × 1,099 × 14 ÷ {D} = {n(x['ub'])}; utang lain {n(x['dl'])} × 1,099 × 30 ÷ {D} = {n(x['ul'])}; akrual ({n(x['gat'])} + {n(x['tunai'])}) × 5 ÷ {D} = {n(x['akr'])}.")
    w(f"- Imbalan kerja {n(z['imb'])} + {n(x['imbal'])} − {n(x['pes'])} + {n(x['uk'])} = {n(x['imb'])}; provisi {n(z['prov'])} + {n(x['pb'])} − {n(x['pp'])} = {n(x['prov'])}.")
    w(f"- Liabilitas modal kerja = {n(x['ub'])} + {n(x['ul'])} + uang muka {n(x['ump'])} + {n(x['akr'])} + THR {n(x['thr'])} + gaji {n(x['ug'])} + BPJS {n(x['ubp'])} + bonus {n(x['bon'])} + {n(x['imb'])} + PPh {n(x['pph'])} + PPN {n(x['ppn'])} + {n(x['prov'])} = **{n(x['mkl'])}**."); w()
    w(f'### {s_}.11 Arus kas (K-103, K-71)'); w()
    w(f"- Operasi = {n(x['lb'])} + {n(x['peny'])} + {n(x['bpt'])} − {n(x['lepas'])} − ({n(x['mka'])} − {n(z['mka'])}) + ({n(x['mkl'])} − {n(z['mkl'])}) − {n(x['uk'])} = **{n(x['op'])}**.")
    w(f"- Investasi = {n(x['hasil'])} − {n(x['capex'])} = {n(x['inv'])}.")
    w(f"- Pendanaan = {n(x['cair'])} − {n(x['angs'])} − {n(l_['pokok'])} − {n(x['div'])} = {n(x['fin0'])}; revolver {n(x['rv'])} (kas {n(x['kas_pre'])} di atas kas minimum).")
    w(f"- Kas akhir = {n(z['kas'])} + {n(x['net'])} = **{n(x['kas'])}**. Metode langsung: {n(z['kas'])} + penerimaan {n(x['masuk'])} − pembayaran {n(x['keluar'])} = {n(x['kas_langsung'])}."); w()
    w(f'### {s_}.12 Neraca (K-102)'); w()
    w(f"- Aset = kas {n(x['kas'])} + modal kerja {n(x['mka'])} + aset tetap ({n(x['fa_h'])} − {n(x['fa_ak'])}) + hak guna {n(x['rou'])} + pajak tangguhan {n(x['pt'])} = **{n(x['aset'])}**.")
    w(f"- Liabilitas = {n(x['mkl'])} + pinjaman {n(x['ki'] + x['rk'])} + sewa {n(x['ls'])} = {n(x['liab'])}. Ekuitas = {n(x['modal'])} + saldo laba ({n(z['sl'])} + {n(x['lb'])} − {n(x['div'])}) + OCI {n(x['oci'])} = {n(x['ek'])}. Jumlah **{n(x['liab'] + x['ek'])}**."); w()

w('## 6. Ringkasan (sama dengan `kunci.csv`)'); w()
pos = {}
for r in rd(OUT + '/kunci.csv'): pos.setdefault(r['pos'], []).append(n(r['nilai']))
tab(['Pos atau akun'] + [B[t] for t in T], [[k] + v for k, v in pos.items()])
w('## 7. Pemeriksaan identitas'); w()
w('Selisih dihitung pada presisi penuh; semuanya nol.'); w()
tab(['Bulan', 'Pemeriksaan', 'Selisih'], [[a_, m_, n(v, 6)] for a_, m_, v in periksa()])
w('Kontrol TB (bagian O.2) diperiksa di `tulis.py`: jumlah akun neraca nol, dan jumlah akun laba rugi tanpa IDLE sama dengan minus laba bersih kumulatif, tiap bulan.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('KUNCI.md', len(o), 'baris')
