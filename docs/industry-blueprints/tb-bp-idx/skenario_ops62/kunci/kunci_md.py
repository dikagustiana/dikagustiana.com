# Bangkitkan KUNCI.md OPS-62 dari hitung.py (angka sama dengan kunci.csv).
import sys
sys.path.insert(0, '/home/claude/skenario_ops62/kunci')
from hitung import *
BL = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def f(x, d=0):
    x = F(x); s_ = f"{rnd(x):,d}" if d == 0 else f"{float(x):,.{d}f}"
    return s_.replace(',', '_').replace('.', ',').replace('_', '.')
def q(x, d=4):
    s_ = f(x, d); return s_.rstrip('0').rstrip(',') if ',' in s_ else s_
L = []
def p(*a): L.extend(a); L.append('')
def tab(judul, baris):                                # baris: (nama, rumus, fungsi per bulan[, desimal])
    L.append(f'| {judul} | Hitungan | Januari | Februari | Maret |'); L.append('|---|---|---:|---:|---:|')
    for b in baris:
        d = b[3] if len(b) > 3 else 0
        L.append(f'| {b[0]} | {b[1]} | ' + ' | '.join(f(b[2](t), d) for t in T) + ' |')
    L.append('')
def rinc(judul, fn):                                  # aritmetika per bulan
    L.append(f'{judul}:'); L.append('')
    for t in T: L.append(f'- {BL[t]}: {fn(t)}')
    L.append('')
Z = lambda t: R[t]['z']; S = lambda t: R[t]['s0']

p('# KUNCI OPS-62: pengelolaan limbah terpadu, fasilitas olah dan armada angkut (REKAAN)',
  'Dihitung tangan dari `KEBIJAKAN.md` OPS-62 dan `masukan/` apa adanya, tanpa melihat registry, mesin, atau hasil mesin. Hitungan pendamping: `/home/claude/skenario_ops62/kunci/hitung.py`. Pecahan penuh dipakai di semua langkah; angka di sini dibulatkan hanya untuk ditampilkan. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
p('## 1. Cerita bisnis',
  'Sebuah usaha rekaan menerima limbah umum, limbah industri berbahaya, dan menjual material pulihan. Fasilitasnya punya dua jalur: penimbunan dan insinerasi (2 unit × 200 ton per hari) serta sortir dan daur ulang (1 × 150). Dua kelas truk mengangkut limbah ke fasilitas; truk tidak menagih siapa pun, jadi hanya menambah beban pokok.',
  'Januari normal. Februari sepi: ton umum di jalur timbun 5.940, di bawah minimum tagih 6.500; kedua engine bekerja di bawah utilisasi normal; ada sanksi lingkungan, perbaikan darurat satu truk, dan pembelian dua truk khusus sehingga PPN lebih bayar. Maret ramai: alat berat baru siap pakai, satu truk umum dan kendaraan operasional dilepas, docking truk khusus, pekerjaan penutupan sel, THR, PPh 29, dan dividen 2 miliar, sehingga rekening koran ditarik agar kas tetap 3 miliar.')
p('## 2. Masukan')
tab('Kalender dan indeks (K-05, K-07)', [('Hari kalender', 'periode.csv', lambda t: DAYS[t]), ('Hari kerja', 'kalender − libur', lambda t: HK[t]),
    ('Indeks inflasi', 'kumulatif', lambda t: IINF[t], 8), ('Indeks upah', 'kumulatif', lambda t: IUPAH[t], 2)])
L += ['| Jalur × kanal | Ton diterima J / F / M | Ditolak | Tarif per ton | Potongan | Sengketa |', '|---|---|---:|---:|---:|---:|']
for j in TJ:
    for c in C:
        if g(L3('TARIF_TON'), T[0], t=j, c=c):
            L.append(f'| {j}, {c} | ' + ' / '.join(f(g(L3('TON_DITERIMA'), t, t=j, c=c)) for t in T) + f" | {q(g(L3('TOLAK_PCT'), t=j, c=c)*100)}% | {f(g(L3('TARIF_TON'), t=j, c=c))} | {q(g(L3('POTONGAN_KHUSUS_PCT'), t=j, c=c)*100)}% | {q(g(L3('SENGKETA_PCT'), t=j, c=c)*100)}% |")
L.append('')
p('Masukan selengkapnya, dalam bentuk `id, indeks: nilai` menurut bulan (`semua` = sama di ketiga bulan), supaya setiap angka di bawah bisa dilacak:')
kel = {}
for (id_, ix_, per), v in ISI.items(): kel.setdefault((id_, ', '.join(b for _, b in sorted(ix_, reverse=True))), []).append((per, v))
for (id_, ix_), v in sorted(kel.items()):
    L.append(f"- `{id_}`{' ' + ix_ if ix_ else ''}: " + '; '.join(f"{'semua' if a_ == '*' else BL[a_]} {b}" for a_, b in v))
L.append('')

p('## 3. Kapasitas dan kegiatan')
tab('E5 (K-20 sampai K-23a)', [('Kapasitas jalur timbun', '2 × 200 × (hari − henti)', lambda t: V[t]['kap'][TIM]), ('Kapasitas jalur sortir', '1 × 150 × (hari − henti)', lambda t: V[t]['kap'][SOR])]
    + [(f'Ton terolah {j}, {c}', 'diterima × (1 − ditolak)', lambda t, k=(j, c): V[t]['olah'][k]) for j in TJ for c in C if V[T[0]]['olah'][(j, c)]]
    + [('Ton ditagih jalur timbun, umum', 'maks(terolah; 6.500)', lambda t: V[t]['tagih'][(TIM, UM)]), ('Okupansi total', 'ton terolah ÷ kapasitas', lambda t: V[t]['okup'], 6),
       ('Faktor serap E5', 'min(1; okupansi ÷ 0,75)', lambda t: V[t]['fs5'], 6), ('Jam orang timbun', 'ton × 0,08', lambda t: V[t]['jo'][TIM], 2), ('Jam orang sortir', 'ton × 0,25', lambda t: V[t]['jo'][SOR], 2),
       ('Jam alat timbun', 'ton × 0,01', lambda t: V[t]['ja'][TIM], 3), ('Jam alat sortir', 'ton × 0,006', lambda t: V[t]['ja'][SOR], 3)])
rinc('Okupansi', lambda t: f"({f(V[t]['olah_t'][TIM])} + {f(V[t]['olah_t'][SOR])}) ÷ ({f(V[t]['kap'][TIM])} + {f(V[t]['kap'][SOR])}) = {f(V[t]['okup'], 6)}")
tab('E6 (K-110 sampai K-113, K-150)', [('Trip umum, umum', '65% × ton ditagih umum ÷ 8', lambda t: V[t]['trip'][(TU, UM)], 4), ('Trip umum, material', '50% × ton material ÷ 10', lambda t: V[t]['trip'][(TU, MT)], 4),
    ('Trip khusus, berbahaya', '80% × ton berbahaya ÷ 6', lambda t: V[t]['trip'][(TK, BB)], 4), ('Trip pihak ketiga', '10% × trip umum, umum', lambda t: V[t]['pihak3'][(TU, UM)], 4),
    ('Truk umum tersedia', 'akhir bulan lalu', lambda t: V[t]['truk'][TU]), ('Truk khusus tersedia', 'akhir bulan lalu', lambda t: V[t]['truk'][TK]),
    ('Unit-hari siap umum', 'truk × (hari kerja + 4 − 2)', lambda t: V[t]['uhs'][TU]), ('Unit-hari siap khusus', 'truk × (hari kerja − 2)', lambda t: V[t]['uhs'][TK]),
    ('Orang-hari siap umum', 'truk × 2,5 × hari siap', lambda t: V[t]['ohs'][TU]), ('Orang-hari siap khusus', 'truk × 2 × hari siap', lambda t: V[t]['ohs'][TK]),
    ('Utilisasi armada', '(trip umum ÷ 2 + trip khusus ÷ 1,5) ÷ unit-hari siap', lambda t: V[t]['util'], 6), ('Faktor serap E6', 'min(1; utilisasi ÷ 0,8)', lambda t: V[t]['fs6'], 6),
    ('Km total umum', 'km bermuatan ÷ 0,55', lambda t: V[t]['km'][TU], 4), ('Km total khusus', 'km bermuatan ÷ 0,5', lambda t: V[t]['km'][TK], 4)])
rinc('Km truk umum', lambda t: f"({f(V[t]['sendiri'][(TU, UM)], 4)} × 45 + {f(V[t]['sendiri'][(TU, MT)], 4)} × 60) ÷ (1 − 0,45) = {f(V[t]['km'][TU], 4)}")

p('## 4. Pendapatan, uang muka, provisi')
tab('Pendapatan (K-10 sampai K-16)', [(f'Kotor {j}, {c}', 'ton ditagih × tarif', lambda t, k=(j, c): R[t]['kot'][k]) for j in TJ for c in C if R[T[0]]['kot'][(j, c)]]
    + [('Potongan', '5% × kotor timbun, berbahaya', lambda t: jml(R[t]['pot'])), ('Klaim', '(kotor − potongan) × 0,5% atau 1%', lambda t: jml(R[t]['kl']))]
    + [(f'{q_}, {c}', 'volume × tarif', lambda t, k=(q_, c): R[t]['lay'][k]) for q_ in Q for c in C if R[T[0]]['lay'][(q_, c)]]
    + [(f'Neto {c}', 'tonase neto + layanan', lambda t, c=c: R[t]['neto'][c]) for c in C] + [('**Pendapatan bersih**', 'jumlah', lambda t: R[t]['pend'])])
rinc('Neto kanal berbahaya', lambda t: f"{f(R[t]['kot'][(TIM, BB)])} × 0,95 × 0,99 + {f(V[t]['olah'][(TIM, BB)])} × 0,0015 × 15.000.000 + {f(V[t]['olah'][(TIM, BB)])} × 100.000 = {f(R[t]['neto'][BB])}")
tab('Uang muka, jaminan, titipan, aset kontrak (K-18 sampai K-19b)', [('Uang muka diterima', '20% × kotor berbahaya', lambda t: jml(R[t]['terima'])), ('Uang muka diperhitungkan', '⅓ tiap penerimaan sejak Januari', lambda t: jml(R[t]['diakui'])),
    ('Saldo uang muka', 'lalu + diterima − diperhitungkan', lambda t: jml(Z(t)['um'])), ('Saldo uang jaminan', 'lalu + terima − kembali − potong', lambda t: jml(Z(t)['dep'])),
    ('Pungutan = saldo titipan', '2% × (kotor − potongan) umum', lambda t: jml(R[t]['pungut'])), ('Aset kontrak umum', 'neto tonase × 5 ÷ hari', lambda t: Z(t)['akt'][UM]), ('Aset kontrak berbahaya', 'neto tonase × 7 ÷ hari', lambda t: Z(t)['akt'][BB])])
tab('Provisi penutupan dan sanksi (K-19c, K-19d)', [('Ton ditimbun', '60% timbun + 30% sortir', lambda t: V[t]['timbun'], 2), ('Volume (m³)', '÷ 0,9', lambda t: V[t]['m3'], 2), ('Penyisihan', '45 miliar × m³ ÷ 1.500.000', lambda t: V[t]['sisih']),
    ('Akresi', 'saldo lalu × 8% ÷ 12', lambda t: R[t]['akresi']), ('Pekerjaan dibayar', 'masukan', lambda t: R[t]['kerja']), ('Saldo provisi', 'lalu + penyisihan + akresi − dibayar', lambda t: jml(Z(t)['prv'])), ('Sanksi', '2 × 75 juta', lambda t: R[t]['sanksi'])])

p('## 5. Bahan dan energi')
for n, B in (('bahan olah', BH5), ('input armada', BH6)):
    for m in B:
        L.append(f'**{n}: {m}** (K-24 sampai K-27, K-117 sampai K-119)'); L.append('')
        for t in T:
            h = B[m][t]
            L.append(f"- {BL[t]}: pakai {f(h['use'], 3)}; target {f(h['target'], 3)}; beli {f(h['use'], 3)} + {f(h['target'], 3)} − {f(h['sq'], 3)} = {f(h['beli'], 3)} × {f(h['h'])} = {f(h['brp'])}; rata-rata ({f(h['sv'])} + {f(h['brp'])}) ÷ ({f(h['sq'], 3)} + {f(h['beli'], 3)}) = {f(h['avg'], 4)}; beban {f(h['urp'])}; saldo akhir {f(h['ev'])}")
        L.append('')
tab('Energi langsung (K-28)', [(j, f'ton terolah × {q(g(E5("ENERGI_UNIT"), t=j, j=EN[0]))} kWh × 1.500 × indeks', lambda t, j=j: CO[t]['en5'][j]) for j in TJ])

p('## 6. SDM (K-50 sampai K-58)')
tab('Upah harian (K-52)', [('E5', 'jam orang sortir × 25.000 × indeks upah', lambda t: UH[t]['e5'], 2), ('E6', '[trip umum × 65.000 + trip material × 40.000 + trip khusus × 120.000] × indeks upah', lambda t: UH[t]['e6'], 2)])
for t in T:
    L += [f'{BL[t]}:', '', '| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    L += [f'| {k} | ' + ' | '.join(f(SD[t][k][n]) for n in ('hc', 'dasar', 'gaji', 'uh', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub')) + ' |' for k in K] + ['']
tab('Saldo SDM', [('Utang THR', 'lalu + akrual; Maret dibayar habis', lambda t: Z(t)['thr']), ('Utang bonus', 'lalu + akrual', lambda t: Z(t)['bon']), ('Liabilitas imbalan', 'lalu + 25 juta − pesangon + ukur ulang', lambda t: Z(t)['imb'])])

p('## 7. Aset, sewa, dibayar di muka')
tab('Register (K-60 sampai K-63)', [(f'Penyusutan {a_}', '(harga − sisa) ÷ umur', lambda t, a_=a_: FA[t][a_]['peny']) for a_ in A] + [('Belanja modal', 'masukan', lambda t: R[t]['capex']), ('AdP', 'pindah ke harga di Maret', lambda t: Z(t)['adp']),
    ('Nilai buku register', 'harga − akumulasi', lambda t: Z(t)['fa']), ('Laba pelepasan kendaraan', '550.000.000 − 483.333.333', lambda t: R[t]['laba_reg'])])
tab(f'Sewa dan dibayar di muka (K-64, K-65); nilai kini = 45.000.000 × Σ 1,01^−n (n = 0..23) = {f(pv)}', [('Bunga sewa', 'liabilitas lalu × 1%', lambda t: LS[t]['bunga']), ('Penyusutan hak guna', 'nilai kini ÷ 24', lambda t: LS[t]['peny']), ('Liabilitas sewa', 'lalu + tambah + bunga − bayar', lambda t: LS[t]['liab']),
    ('Aset hak guna', 'lalu + tambah − penyusutan', lambda t: LS[t]['rou']), ('Amortisasi dibayar di muka', '120 juta ÷ 12 + 480 juta ÷ 12', lambda t: PP[t]['amort']), ('Saldo dibayar di muka', 'lalu + bayar − amortisasi', lambda t: PP[t]['akhir'])])
tab('Docking dan truk (K-123 sampai K-126)', [('Amortisasi docking', '150 juta ÷ 15 + 180 juta ÷ 24', lambda t: jml(AR[t]['dock_am'])), ('Saldo docking', 'lalu + bayar − amortisasi', lambda t: jml(AR[t]['dock'])),
    ('Dasar penyusutan truk umum', '6.480 juta; Maret × (1 − 1 ÷ 18)', lambda t: AR[t]['dasar'][TU]), ('Penyusutan truk umum', 'dasar ÷ 72', lambda t: AR[t]['peny'][TU]), ('Penyusutan truk khusus', '4.200 juta ÷ 60 + 2.800 juta ÷ 96', lambda t: AR[t]['peny'][TK]), ('Nilai buku dilepas', '6.300 juta ÷ 18 × 1', lambda t: jml(AR[t]['lepas_nb'])),
    ('Laba (rugi) pelepasan truk', '150 juta − nilai buku', lambda t: R[t]['laba_truk']), ('Nilai buku truk umum', 'lalu − penyusutan − dilepas', lambda t: AR[t]['nb'][TU]), ('Nilai buku truk khusus', 'lalu + beli − penyusutan', lambda t: AR[t]['nb'][TK])])

p('## 8. Pool dan beban pokok')
for t in T:
    for nama, G, pool, al, grk, ov, ang_ in (('E5', G5, 'pool5', 'a5', 'grk5', 'ov5', TJ), ('E6', G6, 'pool6', 'a6', 'grk6', 'ov6', VV)):
        co = CO[t]; a_ = co[al]; fs = V[t]['fs5' if nama == 'E5' else 'fs6']
        L += [f'{BL[t]}, {nama} (faktor serap {f(fs, 6)}):', '', f'| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke {ang_[0]} | Ke {ang_[1]} | Bertarif |', '|---|---:|---:|---:|---:|---:|---:|---:|']
        L += [f'| {g_} | ' + ' | '.join(f(v) for v in (co[pool][g_], a_['var'][g_], a_['tet'][g_], a_['srp'][g_], a_['al'][(g_, ang_[0])], a_['al'][(g_, ang_[1])], co[grk].get(g_, 0))) + ' |' for g_ in G]
        L += ['', f"Kontrol: dasar {f(jml(co[pool]))} = dialokasikan {f(jml(a_['al']))} + menganggur {f(a_['idle'])}. Overhead per anggota: " + '; '.join(f'{z_} {f(co[ov][z_])}' for z_ in ang_) + '.', '']
def cj(k, j): return lambda t: CO[t][k][j]
tab('Beban pokok E5 (K-33, K-34, K-37)', [(f'{n} {j}', r__, cj(k, j)) for j in TJ for n, k, r__ in (('Bahan', 'bh5', 'pakai × rata-rata'), ('Upah operator', 'up5', 'SDM LANGSUNG × 55% × porsi jam orang'), ('Energi', 'en5', 'bagian 5'), ('Overhead', 'ov5', 'tabel pool'), ('**Beban pokok**', 'hpp5', 'jumlah'))]
    + [('Menganggur', 'tetap × (1 − serap)', lambda t: CO[t]['a5']['idle']), ('Penyisihan penutupan', 'bagian 4', lambda t: V[t]['sisih']), ('**Beban pokok E5**', 'jumlah', lambda t: CO[t]['tot5']), ('Overhead tunai E5', 'pool 4 sampai 10 + energi', lambda t: CO[t]['tunai5'])])
def ca(k, v): return lambda t: AR[t][k][v]
b6 = []
for v in VV:
    b6 += [(f'Upah awak {v}', 'SDM LANGSUNG × 45% × porsi awak', cj('up6', v)), ('BBM', 'pakai × rata-rata', lambda t, v=v: CO[t]['bh6'][(v, BBM)]), ('Ban dan pelumas', 'pakai × rata-rata', lambda t, v=v: CO[t]['bh6'][(v, BAN)]),
           ('Servis', '(km × tarif + truk × tetap) × indeks', ca('servis', v)), ('Darurat', 'masukan', ca('darurat', v)), ('Uang jalan', 'trip sendiri × tarif × indeks', ca('uj', v)), ('Retribusi', 'trip sendiri × tarif × indeks', ca('rute', v)),
           ('Pihak ketiga', 'trip × 1.400.000', ca('vendor', v)), ('Docking', 'bagian 7', ca('dock_am', v)), ('Penyusutan truk', 'bagian 7', ca('peny', v)), ('Overhead', 'tabel pool', cj('ov6', v)), (f'**Beban pokok {v}**', 'jumlah', cj('hpp6', v))]
tab('Beban pokok E6 (K-137)', b6 + [('Menganggur', 'tetap × (1 − serap)', lambda t: CO[t]['a6']['idle']), ('**Beban pokok E6**', 'jumlah', lambda t: CO[t]['tot6']), ('Overhead tunai E6', 'pool 4 sampai 9 + servis + retribusi + pihak ketiga + darurat, tanpa uang jalan', lambda t: CO[t]['tunai6']),
    ('Beban pokok per ton jasa', '(E5 + E6) ÷ ton ditagih umum dan berbahaya', lambda t: R[t]['hpp_ton'], 4)])

p('## 9. Laba rugi')
tab('Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100)', [('Pendapatan bersih', 'bagian 4', lambda t: R[t]['pend']), ('Beban pokok', 'E5 + E6', lambda t: R[t]['hpp']), ('**Laba kotor**', '', lambda t: R[t]['pend'] - R[t]['hpp']),
    ('Komisi', '2% × neto material', lambda t: R[t]['komisi']), ('Promosi', 'dasar × indeks', lambda t: R[t]['promosi']), ('SDM JUAL', 'bagian 6', lambda t: SD[t]['JUAL']['tot']), ('Penyusutan JUAL', 'bagian 7', lambda t: peny(t, 'JUAL')), ('Kerugian piutang', 'cadangan akhir − lalu', lambda t: R[t]['bck']), ('Penjualan khusus', 'masukan', lambda t: R[t]['khusus']), ('**Beban penjualan**', 'jumlah', lambda t: R[t]['bj']),
    ('Beban umum tunai', '214 juta × indeks', lambda t: R[t]['gat']), ('SDM UMUM', 'bagian 6', lambda t: SD[t]['UMUM']['tot']), ('Penyusutan UMUM', 'bagian 7', lambda t: peny(t, 'UMUM')), ('Imbalan kerja', 'masukan', lambda t: R[t]['imbal']), ('Amortisasi dibayar di muka', 'bagian 7', lambda t: PP[t]['amort']), ('Biaya bersama', '200 juta × 25%', lambda t: R[t]['bersama']), ('**Beban umum**', 'jumlah', lambda t: R[t]['bu']),
    ('Lain-lain', 'lihat aritmetika di bawah', lambda t: R[t]['lain']), ('**Laba usaha**', '', lambda t: R[t]['ebit']), ('Penyusutan total', 'register + hak guna + docking + truk', lambda t: R[t]['peny']), ('EBITDA', 'laba usaha + penyusutan', lambda t: R[t]['ebit'] + R[t]['peny']),
    ('Bunga kredit investasi', 'saldo lalu × 9,5% ÷ 12', lambda t: R[t]['bunga'][KI]), ('Beban keuangan bersih', 'bunga + bunga sewa + akresi − 9 juta', lambda t: R[t]['keu']), ('**Laba sebelum pajak**', '', lambda t: R[t]['lsp']),
    ('Penghasilan kena pajak kumulatif', 'laba kumulatif + koreksi kumulatif', lambda t: R[t]['lspk'] + R[t]['kork']), ('PPh tahun berjalan', '× 22%', lambda t: R[t]['pph_ytd']), ('Pajak kini', 'tahun berjalan − bulan lalu', lambda t: R[t]['pph']), ('Pajak tangguhan', 'saldo lalu − saldo kini', lambda t: R[t]['tangguh']),
    ('**Laba bersih**', '', lambda t: R[t]['lb']), ('OCI', '− pengukuran kembali', lambda t: R[t]['oci']), ('**Laba komprehensif**', '', lambda t: R[t]['lb'] + R[t]['oci'])])
rinc('Lain-lain', lambda t: f"{f(R[t]['laba_reg'])} (register) + {f(R[t]['laba_truk'])} (truk) + {f(jml(R[t]['dp']))} (jaminan) + {f(AR[t]['klaim'])} (klaim) + {f(R[t]['lainin'])} (input) − {f(R[t]['pvb'])} (provisi) − {f(R[t]['sanksi'])} (sanksi) = {f(R[t]['lain'])}")

p('## 10. PPN, PPh, modal kerja')
tab('PPN dan PPh (K-80 sampai K-84)', [('PPN keluaran', '(neto − diperhitungkan + diterima) × 11%', lambda t: R[t]['ppn_k']), ('Pembelian bahan dan input', 'bagian 5', lambda t: R[t]['beli']), ('Pembelian non-bahan', 'umum + tunai E5 + tunai E6 + promosi + khusus', lambda t: R[t]['nonbahan']),
    ('Belanja modal + penutupan + docking + truk', 'masukan', lambda t: R[t]['capex'] + R[t]['kerja'] + R[t]['dockbeli']), ('PPN masukan', 'jumlah dasar × 11% × 90%', lambda t: R[t]['ppn_m']), ('Setoran', 'saldo positif bulan lalu', lambda t: R[t]['setor']), ('**Saldo PPN**', 'lalu + keluaran − masukan − setoran', lambda t: Z(t)['ppn']), ('**Utang PPh**', 'lalu + pajak kini − PPh 25 − PPh 29', lambda t: Z(t)['pph'])])
rinc('Saldo PPN', lambda t: f"{f(S(t)['ppn'])} + {f(R[t]['ppn_k'])} − {f(R[t]['ppn_m'])} − {f(R[t]['setor'])} = {f(Z(t)['ppn'])}")
rinc('Utang PPh', lambda t: f"{f(S(t)['pph'])} + {f(R[t]['pph'])} − {f(R[t]['p25'])} − {f(R[t]['p29'])} = {f(Z(t)['pph'])}")
tab('Aset modal kerja (K-90, K-94, K-95)', [(f'Piutang {c}', f"(neto − diperhitungkan) × 1,11 × {f(g('L1.14.DSO', c=c))} ÷ hari", lambda t, c=c: Z(t)['piut'][c]) for c in C] + [('Pendapatan jasa dan material kotor', 'kotor tonase + layanan', lambda t: R[t]['pdpt_kotor']), ('Hari piutang gabungan', 'jumlah piutang × hari ÷ pendapatan kotor', lambda t: R[t]['hari_piut'], 4), ('Cadangan kerugian', '2%; 1%; 0,5%', lambda t: -jml(Z(t)['ckpn'])), ('Persediaan', 'bagian 5', lambda t: Z(t)['pers']), ('Aset kontrak', 'bagian 4', lambda t: jml(Z(t)['akt'])),
    ('Kasbon', 'uang jalan × 3 ÷ hari', lambda t: Z(t)['kasbon']), ('Piutang klaim, klaim bulan itu', 'klaim × min(1; 30 ÷ hari)', lambda t: AR[t]['pk_ini']), ('Piutang klaim, sisa klaim bulan lalu', 'klaim lalu × min(1; maks(0; 30 − hari) ÷ hari bulan lalu)', lambda t: AR[t]['pk_lalu']), ('Dibayar di muka', 'bagian 7', lambda t: Z(t)['pre']), ('**Aset modal kerja**', 'jumlah', lambda t: R[t]['mka'])])
tab('Liabilitas modal kerja (K-91, K-92, K-96)', [('Utang usaha', 'beli × 1,099 × 30 ÷ hari', lambda t: Z(t)['ub']), ('Utang lain-lain', 'non-bahan × 1,099 × 25 ÷ hari', lambda t: Z(t)['ul']), ('Akrual', '(umum + tunai E5 + tunai E6) × 6 ÷ hari', lambda t: Z(t)['akr'])]
    + [(n, 'bagian 6', lambda t, k=k: Z(t)[k]) for n, k in (('Utang THR', 'thr'), ('Utang gaji', 'ug'), ('Utang BPJS', 'ubp'), ('Utang bonus', 'bon'), ('Liabilitas imbalan', 'imb'))] + [('Utang PPh', 'bertanda', lambda t: Z(t)['pph']), ('Saldo PPN', 'bertanda', lambda t: Z(t)['ppn']), ('Provisi umum', 'lalu + beban − pakai', lambda t: Z(t)['prov']),
    ('Uang muka pelanggan', 'bagian 4', lambda t: jml(Z(t)['um'])), ('Uang jaminan', 'bagian 4', lambda t: jml(Z(t)['dep'])), ('Pungutan titipan', 'bagian 4', lambda t: jml(Z(t)['pung'])), ('Provisi penutupan', 'bagian 4', lambda t: jml(Z(t)['prv'])), ('**Liabilitas modal kerja**', 'jumlah', lambda t: R[t]['mkl'])])

p('## 11. Arus kas dan neraca')
tab('Arus kas (K-71, K-103)', [('Laba bersih', '', lambda t: R[t]['lb']), ('Penyusutan total', '+', lambda t: R[t]['peny']), ('Pajak tangguhan', '+', lambda t: R[t]['tangguh']), ('Laba pelepasan', '− (register + truk)', lambda t: -R[t]['laba_reg'] - R[t]['laba_truk']), ('Kenaikan aset modal kerja', '−', lambda t: R[t]['mka0'] - R[t]['mka']), ('Kenaikan liabilitas modal kerja', '+', lambda t: R[t]['mkl'] - R[t]['mkl0']), ('Pengukuran kembali', '−', lambda t: -R[t]['ukur']), ('**Operasi**', 'jumlah', lambda t: R[t]['op']),
    ('Hasil pelepasan', '+', lambda t: R[t]['hasil']), ('Belanja modal', '−', lambda t: -R[t]['capex']), ('Docking dan truk', '−', lambda t: -R[t]['dockbeli']), ('Kenaikan kas dibatasi', '−', lambda t: S(t)['kd'] - Z(t)['kd']), ('**Investasi**', 'jumlah', lambda t: R[t]['inv']),
    ('Angsuran', '−', lambda t: -R[t]['angs']), ('Pokok sewa', '−', lambda t: -LS[t]['pokok']), ('Dividen', '−', lambda t: -R[t]['div']), ('**Pendanaan sebelum revolver**', 'jumlah', lambda t: R[t]['fin0']), ('Kas sebelum revolver', 'kas lalu + tiga arus', lambda t: R[t]['pra']), ('Penarikan revolver', '3 miliar − kas sebelum revolver', lambda t: R[t]['rv']), ('**Pendanaan**', '', lambda t: R[t]['fin']), ('**Arus kas bersih**', '', lambda t: R[t]['bersih'])])
rinc('Kas akhir', lambda t: f"{f(S(t)['kas'])} + {f(R[t]['op'])} + {f(R[t]['inv'])} + {f(R[t]['fin'])} = {f(Z(t)['kas'])}")
tab('Neraca (K-102)', [('Kas', '', lambda t: Z(t)['kas']), ('Aset modal kerja', 'bagian 10', lambda t: R[t]['mka']), ('Aset register', 'bagian 7', lambda t: Z(t)['fa']), ('AdP', '', lambda t: Z(t)['adp']), ('Aset hak guna', '', lambda t: Z(t)['rou']), ('Aset kelolaan engine', 'docking + truk', lambda t: Z(t)['kelola']), ('Pajak tangguhan', '', lambda t: Z(t)['dta']), ('Kas dibatasi', '', lambda t: Z(t)['kd']), ('**Jumlah aset**', '', lambda t: R[t]['aset']),
    ('Liabilitas modal kerja', 'bagian 10', lambda t: R[t]['mkl']), ('Pinjaman', 'berjangka + revolver', lambda t: jml(Z(t)['pj'])), ('Liabilitas sewa', '', lambda t: Z(t)['lsewa']), ('**Jumlah liabilitas**', '', lambda t: R[t]['liab']), ('Modal disetor', '', lambda t: Z(t)['modal']), ('Saldo laba', 'lalu + laba bersih − dividen', lambda t: Z(t)['sl']), ('Akumulasi OCI', '', lambda t: Z(t)['oci']), ('**Ekuitas**', '', lambda t: R[t]['ek']), ('Selisih', 'aset − liabilitas − ekuitas', lambda t: R[t]['aset'] - R[t]['liab'] - R[t]['ek'])])
o = periksa(); assert all(v == 0 for _, _, v in o)
p('## 12. Akun TB dan pemeriksaan', 'Baris `AKUN:` di `kunci.csv` mengikuti bagian O.2 KEBIJAKAN: debit positif, kredit negatif; akun neraca saldo akhir, akun laba rugi kumulatif sejak Januari. Jumlah akun neraca nol setiap bulan; jumlah akun laba rugi tanpa IDLE sama dengan minus laba bersih kumulatif. Akun HPP berisi pemakaian bahan olah saja (kumulatif ' + '; '.join(f(sum(jml(CO[u]['bh5']) for u in T[:n + 1])) for n in range(3)) + '). KAPITALISASI_BUNGA dan K17_UTANG_KONTRAKTOR nol.',
  f'{len(o)} pemeriksaan di `hitung.py` bernilai tepat nol, termasuk neraca, mutasi saldo, pool habis teralokasi, dan kas metode langsung yang dihitung terpisah dari penerimaan dan pembayaran per pos.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n'); print('KUNCI.md', len(L), 'baris')
