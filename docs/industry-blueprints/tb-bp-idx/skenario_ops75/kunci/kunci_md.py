# Membangkitkan KUNCI.md OPS-75 dari hitung.py: aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops75/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
NB = dict(zip(T, ['Januari', 'Februari', 'Maret'])); L = []
def w(s=''): L.append(s)
f = fmt
def n(x, d=8):
    s = f'{float(F(x)):.{d}f}'.rstrip('0').rstrip('.'); return s.replace('.', ',')
def r0(x): return f(x, 0)
def tb(h, rows):
    w('| ' + ' | '.join(h) + ' |'); w('|' + '---|' * len(h))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tj(xs): return ' + '.join(f(z) for z in xs)
def H(s): w('### ' + s)
def b(s): w('- ' + s)
w('# KUNCI OPS-75: skenario rekaan pemegang konsesi jalan tol, jalur rel, dan bandara (REKAAN)'); w()
w('Dihitung dari `KEBIJAKAN.md` OPS-75 dan `masukan/` apa adanya; tanpa rumus registry, skrip mesin, atau keluaran mesin. Semua data rekaan. '
  'Angka rupiah ditampilkan 2 desimal (titik ribuan, koma desimal), hitungan memakai pecahan penuh (K-01). Skrip pendamping: `/home/claude/skenario_ops75/kunci/hitung.py`. Tafsiran: `CATATAN-PENYUSUN.md`.'); w()
w('## 1. Cerita bisnis'); w()
w('Satu badan usaha rekaan memegang tiga konsesi. **Jalan tol** dibayar pengguna: haknya aset takberwujud dan diamortisasi menurut lalu lintas. **Jalur rel** dijamin penuh pemberi konsesi: konstruksinya menjadi piutang berbunga efektif. '
  '**Bandara** campuran: 40% nilai konstruksi dijamin, sisanya hak yang masih dibangun, dengan bunga dikapitalisasi. Kapasitas yang dijual ada tiga: lajur (per transaksi atau kereta-km), terminal dan landasan (per unit layanan), dan ruang komersial (per m²-hari, ditambah bagi hasil omzet penyewa).'); w()
w('Februari sepi: 12 lajur-km ditutup, utilisasi di bawah 80% sehingga ada beban kapasitas menganggur, minimum kontrak ruang komersial mengikat, pemeliharaan besar tol Rp6 miliar dibayar, denda 3 hari, kewajiban tetap bandara Rp10 miliar baru diakui, dan rekening koran mulai ditarik. '
  'Maret: tarif lajur naik ke 12.600, THR dan PPh 29 dibayar, pembayaran ketersediaan rel Rp5 miliar dan kompensasi Rp3 miliar diterima, kendaraan dilepas dengan laba, peralatan gerbang baru siap pakai.'); w()
w('## 2. Angka masukan'); w()
H('Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'], [[NB[t], DAYS[t], r0(V[t]['hk']), n(IINF[t], 12), n(IUPAH[t])] for t in T])
H('Seluruh isian dan saldo awal'); w('Persen ditulis sebagai pecahan; `*` berarti ketiga bulan.'); w()
def tampil(z):
    try: q = F(z)
    except ValueError: return z
    return n(q)
tb(['Id', 'Anggota', 'Periode', 'Nilai'], [[k[0], k[1].replace('|', '; ') or '-', k[2], tampil(z)] for k, z in IS.items()])
tb(['Saldo awal 31 Des 2026', 'Anggota', 'Nilai'], [[k[0], k[1] or '-', r0(z)] for k, z in SA.items() if z])
w('Saldo awal yang tidak tercantum bernilai nol. Neraca pembuka: aset ' + f(BUKA['aset']) + ' = liabilitas ' + f(BUKA['liab']) + ' + ekuitas ' + f(BUKA['ek']) + '.'); w()
w('## 3. Langkah hitung per bulan'); w()
for t in T:
    v, x, co, D, I = V[t], R[t], CO[t], DAYS[t], IINF[t]; p = x['p']; B = BH[t]
    w(f'## {NB[t]} 2027'); w()
    H('Kapasitas dan volume (K-20 sampai K-23a)')
    tb(['Tipe', 'Unit tersedia', 'Kapasitas = unit × hari × maksimum per hari', 'Terjual', 'Ditagih', 'Jam orang', 'Jam alat', 'Luas (m²)'],
       [[q, r0(v['sedia'][q]), f"{r0(v['sedia'][q])} × {D} × {r0(g(L3+'PUTARAN_HARI',t,t=q))} = {r0(v['kap'][q])}", r0(v['jt'][q]), r0(sum(v['tagih'][q, c] for c in C)),
         f(v['jo'][q]), f(v['ja'][q]), r0(v['luas'][q])] for q in TP])
    b(f"Utilisasi total = {r0(sm(v['jt']))} ÷ {r0(sm(v['kap']))} = {n(v['okup'])}; faktor serap = min(1; {n(v['okup'])} ÷ {n(v['un'])}) = {n(v['fs'])}.")
    b(f"Lalu lintas total = {r0(v['jt'][LJ])} + {r0(v['jt'][TM])} = {r0(v['lalin'])}. Omzet penyewa = {r0(v['jual'][RK, PK])} × 30.000 = {r0(v['omzet'][PK])}."); w()
    H('Pendapatan (K-10 sampai K-16)')
    tb(['Tipe × kanal', 'Kotor = ditagih × tarif', 'Potongan', 'Tak terbayar', 'Neto'],
       [[f'{q} × {c}', f"{r0(v['tagih'][q, c])} × {r0(z['tr'])} = {f(z['kot'])}", f(z['pot']), f(z['kl']), f(z['neto'])] for (q, c), z in x['rev'].items() if z['kot']])
    b(f"Bagi hasil omzet = {r0(v['omzet'][PK])} × 7% = {f(x['lay'][PK])}.")
    tb(['Kanal', 'Neto kapasitas', 'Neto kanal', 'Bersih kanal'], [[c, f(x['kapn'][c]), f(x['neto'][c]), f(x['bersih'][c])] for c in C])
    b(f"Pendapatan bersih = neto {f(x['NT'])} + konstruksi {f(sm(x['pk']))} + kompensasi {f(sm(x['kk']))} = **{f(x['pend'])}**."); w()
    H('Penerimaan di muka, jaminan, aset kontrak (K-18 sampai K-19a)')
    for c in C:
        if p['muka'][c] or x['trm'][c] or x['dia'][c]: b(f"Di muka {c}: {f(p['muka'][c])} + {f(x['trm'][c])} − {f(x['dia'][c])} = {f(x['muka'][c])}.")
    b(f"Uang jaminan: {f(p['dep'][PK])} + {f(x['jt_'][PK])} − {f(x['jk_'][PK])} = {f(x['dep'][PK])}.")
    b(f"Aset kontrak: maskapai dan operator kereta {f(x['kapn'][MO])} × 10/{D} = {f(x['ak'][MO])}; penyewa komersial {f(x['kapn'][PK])} × 5/{D} = {f(x['ak'][PK])}."); w()
    H('Bahan dan energi (K-24 sampai K-28)')
    b(f"Pemakaian {f(B['use'])}; target stok {f(B['nxt'])} × 20/{D} = {f(B['target'])}; dibeli {f(B['use'])} + {f(B['target'])} − {f(B['q0'])} = {f(B['beli'])}; × {r0(B['h'])} = {f(B['brp'])}.")
    b(f"Harga rata-rata = ({f(B['r0'])} + {f(B['brp'])}) ÷ ({f(B['q0'])} + {f(B['beli'])}) = {n(B['avg'])}; dipakai {f(B['urp'])}; saldo {f(B['r1'])}.")
    b('Energi langsung (terjual × energi per unit × 1.500 × indeks): ' + '; '.join(f"{q} {f(co['en'][q])}" for q in TP) + f"; jumlah {f(sm(co['en']))}."); w()
    H('SDM (K-50 sampai K-58)')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Harian', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS'],
       [[k, f(z['du']), f(z['gaji']), f(z['har']), f(z['thr']), f(z['bon']), f(z['bpjs']), f(z['tot']), f(z['ug']), f(z['ub'])] for k, z in SD[t].items()])
    b(f"Utang THR: {f(p['thr'])} + {f(sum(z['thr'] for z in SD[t].values()))} − dibayar {f(sum(z['thrb'] for z in SD[t].values()))} = {f(x['thr'])}. Utang bonus: {f(p['bon'])} + {f(sum(z['bon'] for z in SD[t].values()))} = {f(x['bon'])}."); w()
    H('Aset, sewa, dibayar di muka (K-60 sampai K-65)')
    tb(['Aset', 'Harga akhir', 'Penyusutan', 'Akumulasi akhir', 'AdP', 'Laba pelepasan'], [[a_, f(z['h']), f(z['peny']), f(z['ak']), f(z['adp']), f(z['laba'])] for a_, z in FA[t].items()])
    s = LS[t]
    b(f"Sewa: liabilitas {f(s['l0'])} + baru {f(s['tambah'])} + bunga {f(s['bunga'])} − bayar {f(s['bayar'])} = {f(s['liab'])}; penyusutan {f(s['peny'])}; aset hak guna {f(s['rou'])}.")
    b(f"Dibayar di muka: {f(PP[t]['awal'])} + {f(PP[t]['bayar'])} − {f(PP[t]['amort'])} = {f(PP[t]['akhir'])}."); w()
    H('Pool overhead dan beban pokok per tipe (K-29 sampai K-34)')
    tb(['Pool', 'Bagian dasar', 'Mengikuti kegiatan', 'Variabel', 'Tetap terserap', *[f'ke {q}' for q in TP]],
       [[q, f(co['pool'][q]), f(co['gerak'].get(q, 0)), f(co['var'][q]), f(co['serap'][q]), *[f(co['alok'][z][q]) for z in TP]] for q in G])
    b(f"Beban menganggur = {f(sm(co['tet']))} × (1 − {n(v['fs'])}) = {f(co['idle'])}. Kolom \"ke\" hanya alokasi bagian dasar; bagian mengikuti kegiatan ditambahkan di tabel berikut.")
    tb(['Tipe', 'Material', 'Upah langsung', 'Energi', 'Overhead (dasar + kegiatan)', 'Beban pokok tipe'],
       [[q, f(B['tipe'][q]), f(co['upah'][q]), f(co['en'][q]), f"{f(sm(co['alok'][q]))} + {f(co['og'][q])} = {f(co['ovh'][q])}", f(co['hpt'][q])] for q in TP])
    H('Konsesi (K-35a sampai K-35l)')
    tb(['Pos', *O], [[nm, *[f(z[o]) for o in O]] for nm, z in [
        ('Biaya konstruksi', x['bk']), ('Pendapatan konstruksi', x['pk']), ('Bagian dijamin', x['jamin']), (f'Utang kontraktor menurut hari = biaya × 1,11 × 45/{D}', x['ukh']), ('Batas utang kontraktor = saldo lalu + biaya × 1,11', x['ukb']),
        ('**Utang kontraktor** (yang lebih kecil)', x['uk']),
        ('Bunga dikapitalisasi = hak lalu × tingkat ÷ 12', x['bkap']), ('Kewajiban tetap baru', x['kwj']), ('Penambahan hak', x['th']),
        ('Lalu lintas perjanjian', x['ll']), ('Amortisasi hak', x['am']), ('**Saldo hak**', x['HAK']), ('Bunga efektif', x['be']), ('Pembayaran ketersediaan', x['ks']),
        ('**Saldo piutang konsesi**', x['PIUT_KONS']), ('Bagi hasil (= utang akhir)', x['bh']), ('Disetor (= utang lalu)', x['setb']), ('Akresi liabilitas', x['akl']),
        ('Pembayaran tetap', x['bt']), ('**Saldo liabilitas konsesi**', x['LIAB_KONS']), ('Tambahan provisi', x['tp']), ('Akresi provisi', x['akp']), ('Pekerjaan besar dibayar', x['pb']),
        ('**Saldo provisi**', x['PROVISI']), ('Kompensasi diakui', x['kk']), ('Kompensasi diterima', x['tk']), ('**Saldo piutang kompensasi**', x['PIUT_KOMP'])]])
    b(f"Amortisasi tol = ({f(p['HAK'][TOL])} + {f(x['th'][TOL])}) × {r0(x['ll'][TOL])} ÷ {r0(F(x['sisa'][TOL]))} = {f(x['am'][TOL])}.")
    b(f"Bagi hasil: tol {f(x['NT'])} × 0,8 × 1% = {f(x['bh'][TOL])}; bandara {f(x['NT'])} × 0,15 × 5% = {f(x['bh'][BDR])}.")
    b(f"Biaya layanan pembayaran = {f(x['kapn'][UE])} × 1% = {f(sm(x['blb']))}. Denda = {f(x['denda'])}."); w()
    H('Laba rugi (K-37, K-44, K-45, K-100)')
    b(f"Beban pokok = tipe {f(x['hpp_ops'])} + menganggur {f(co['idle'])} + konstruksi {f(sm(x['bk']))} + amortisasi {f(sm(x['am']))} + bagi hasil {f(sm(x['bh']))} + provisi {f(sm(x['tp']))} + layanan pembayaran {f(sm(x['blb']))} = **{f(x['hpp'])}**.")
    b(f"Beban penjualan = komisi {f(x['kom'])} + promosi {f(x['pro'])} + SDM {f(SD[t]['JUAL']['tot'])} + penyusutan {f(x['pj_']['JUAL'])} + kerugian piutang {f(x['bck'])} = **{f(x['bj'])}**.")
    b(f"Beban umum = tunai 835.000.000 × {n(I, 12)} = {f(x['gat'])} + SDM {f(SD[t]['UMUM']['tot'])} + penyusutan {f(x['pj_']['UMUM'])} + imbalan kerja {f(x['imbb'])} + amortisasi {f(PP[t]['amort'])} + biaya bersama {f(x['bsm'])} = **{f(x['bu'])}**.")
    b(f"Lain-lain = laba pelepasan {f(x['llep'])} + bunga efektif {f(sm(x['be']))} − denda {f(x['denda'])} + lain {f(x['inl'])} − provisi umum {f(x['pvb'])} = **{f(x['lain'])}**.")
    b(f"Laba usaha = {f(x['pend'])} − {f(x['hpp'])} − {f(x['bj'])} − {f(x['bu'])} + {f(x['lain'])} = **{f(x['ebit'])}**.")
    b(f"Beban keuangan = bunga pinjaman {f(x['b_ki'])} + rekening koran {f(x['b_rk'])} + sewa {f(s['bunga'])} + akresi liabilitas {f(sm(x['akl']))} + akresi provisi {f(sm(x['akp']))} − dikapitalisasi {f(sm(x['bkap']))} − pendapatan bunga {f(x['pdb'])} = **{f(x['keu'])}**.")
    b(f"Laba sebelum pajak = **{f(x['lsp'])}**. PPh berjalan = ({f(x['lsp_y'])} + {f(x['kor_y'])}) × 22% = {f(x['pph_y'])}; beban kini {f(x['pphb'])}; tangguhan {f(p['dta'])} − {f(x['dta'])} = {f(x['bt_'])}. Laba bersih = **{f(x['lb'])}**.")
    b(f"Penyusutan total = aset tetap {f(x['peny_at'])} + hak guna {f(s['peny'])} + amortisasi hak {f(sm(x['am']))} = {f(x['peny'])}; EBITDA {f(x['ebit'] + x['peny'])}."); w()
    H('Pajak dan modal kerja (K-66, K-80 sampai K-96)')
    b(f"PPN keluaran = ({f(x['NT'])} − {f(sm(x['dia']))} + {f(sm(x['trm']))}) × 11% = {f(x['ppk'])}.")
    b(f"Biaya operasi tunai = pool 4–10 {f(sm(co['tunai']))} + energi {f(sm(co['en']))} + layanan pembayaran {f(sm(x['blb']))} = {f(x['tunai'])}; pembelian non-bahan = {f(x['gat'])} + {f(x['tunai'])} + {f(x['pro'])} = {f(x['dl'])}.")
    b(f"PPN masukan = (bahan {f(B['brp'])} + non-bahan {f(x['dl'])} + belanja modal {f(x['capex'])} + konsesi {f(x['dk'])}) × 11% = {f(x['ppm'])}.")
    b(f"Saldo PPN = {f(p['ppn'])} + {f(x['ppk'])} − {f(x['ppm'])} − setoran {f(x['setor'])} = {f(x['ppn'])}.")
    b(f"Utang PPh = {f(p['pph'])} + {f(x['pphb'])} − {f(x['p25'])} − {f(x['p29'])} = {f(x['pph'])}.")
    tb(['Kanal', 'Piutang = (neto − diperhitungkan) × 1,11 × DSO ÷ hari', 'Cadangan'],
       [[c, f"({f(x['neto'][c])} − {f(x['dia'][c])}) × 1,11 × {r0(g('L1.14.DSO', t, c=c))}/{D} = {f(x['piut'][c])}", f(x['ckpn'][c])] for c in C if x['piut'][c]])
    b(f"Utang usaha = {f(B['brp'])} × 1,11 × 30/{D} = {f(x['ub'])}; utang lain-lain = {f(x['dl'])} × 1,11 × 30/{D} = {f(x['ul'])}; akrual = ({f(x['gat'])} + {f(x['tunai'])}) × 6/{D} = {f(x['akr'])}.")
    b(f"Imbalan kerja = {f(p['imb'])} + {f(x['imbb'])} − {f(x['pes'])} + {f(x['uu'])} = {f(x['imb'])}; provisi umum = {f(p['prov'])} + {f(x['pvb'])} − {f(x['pvp'])} = {f(x['prov'])}.")
    b(f"Aset modal kerja = {f(sm(x['piut']))} − {f(sm(x['ckpn']))} + {f(x['pers'])} + {f(sm(x['ak']))} + {f(sm(x['PIUT_KONS']))} + {f(sm(x['PIUT_KOMP']))} + {f(x['prepaid'])} = **{f(x['mka'])}**.")
    b('Liabilitas modal kerja (utang usaha, lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan, PPh, PPN, provisi umum, di muka, jaminan, kontraktor, bagi hasil, liabilitas konsesi, provisi besar) = '
      + tj([x[k] for k in 'ub ul akr thr ug ubp bon imb pph ppn prov'.split()] + [sm(x[k]) for k in ['muka', 'dep', 'uk', 'UTANG_BAGI', 'LIAB_KONS', 'PROVISI']]).replace('+ -', '− ') + f" = **{f(x['mkl'])}**."); w()
    H('Arus kas dan neraca (K-71, K-102, K-103)')
    b(f"Operasi = laba bersih {f(x['lb'])} + penyusutan {f(x['peny'])} + tangguhan ({f(x['bt_'])}) − laba pelepasan {f(x['llep'])} − ({f(x['mka'])} − {f(p['mka'])}) + ({f(x['mkl'])} − {f(p['mkl'])}) − {f(x['uu'])} = **{f(x['op'])}**.")
    b(f"Investasi = {f(x['hsl'])} − {f(x['capex'])} − {f(sm(x['th']))} = **{f(x['inv'])}**. Pendanaan sebelum rekening koran = −{f(x['ang'])} − pokok sewa {f(s['pokok'])} = **{f(x['fin0'])}**.")
    b(f"Kas sebelum rekening koran = {f(p['kas'])} + {f(x['op'])} + ({f(x['inv'])}) + ({f(x['fin0'])}) = {f(x['kp'])}; penarikan {f(x['rv'])}; kas akhir **{f(x['kas'])}**.")
    b(f"Aset = kas {f(x['kas'])} + modal kerja {f(x['mka'])} + aset tetap {f(x['fa_h'] - x['fa_ak'])} + AdP {f(x['adp'])} + hak guna {f(x['rou'])} + hak konsesi {f(sm(x['HAK']))} + pajak tangguhan {f(x['dta'])} = **{f(x['aset'])}**.")
    b(f"Liabilitas = {f(x['mkl'])} + pinjaman {f(x['ki'] + x['rk'])} + sewa {f(x['liab_sewa'])} = **{f(x['liab'])}**; ekuitas = {f(x['modal'])} + {f(x['sl'])} + ({f(x['oci'])}) = **{f(x['ek'])}**.")
    b(f"Selisih aset − liabilitas − ekuitas = {r0(x['aset'] - x['liab'] - x['ek'])}; kas metode langsung = {f(x['kasl'])}."); w()
    H('Pos memo per unit (O.1)')
    b(f"Yield = ({f(x['NT'])} + {f(sm(x['kk']))} + {f(sm(x['be']))}) ÷ {r0(v['lalin'])} = {f(x['yield'], 6)}; biaya = ({f(x['hpp'])} − {f(sm(x['bk']))}) ÷ {r0(v['lalin'])} = {f(x['biaya'], 6)}.")
    b(f"Pemeliharaan rutin per lajur-km = ({f(B['tipe'][LJ])} + {f(co['pool'][G[6]])} + {f(co['tunai'][G[5]])}) ÷ {r0(v['sedia'][LJ])} = {f(x['pml'], 6)}; aset konsesi dalam pengerjaan = {f(x['fadp'])}."); w()
w('## 4. Akun TB (`AKUN:` di kunci.csv)'); w()
w('Isi tiap akun mengikuti O.2, debit positif dan kredit negatif; akun laba rugi kumulatif sejak Januari. '
  'HPP = material yang dipakai; KAPITALISASI_BUNGA = −bunga dikapitalisasi, sedangkan BUNGA_BANK penuh. Jumlah akun laba rugi = −laba bersih kumulatif + saldo IDLE. '
  'UTANG_PPN = −(saldo PPN + PPN_MASUK kumulatif); UTANG_PPH = −(utang PPh + PPH25 kumulatif). Angkanya:'); w()
ku = {(r['pos'], r['periode']): r['nilai'] for r in rd(OUT + '/kunci.csv')}
tb(['Akun', *NB.values()], [[k[5:], *[r0(ku[k, t]) for t in T]] for k in dict.fromkeys(a_ for a_, _ in ku) if k.startswith('AKUN:')])
z = periksa(); w('## 5. Pemeriksaan'); w()
w(f'{len(z)} butir (neraca pembuka, neraca tiap bulan, kas langsung lawan tidak langsung, mutasi saldo, pool habis, angka contoh KEBIJAKAN); selisih tidak nol: {sum(1 for q in z if q[2])}.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print(len(L), 'baris; selisih', [q for q in z if q[2]])
