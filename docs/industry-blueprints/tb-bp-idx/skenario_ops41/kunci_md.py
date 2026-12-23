# Membangkitkan KUNCI.md OPS-41 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops41/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def q2(x): return q(x, 2)
def q4(x): return q(x, 4)
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def plus(terms, f=n0):
    terms = [t_ for t_ in terms]
    return ' + '.join(f(t_) for t_ in terms) if terms else '0'

w('# KUNCI OPS-41: skenario rekaan sewa kendaraan penumpang (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-41, tanpa melihat rumus registry atau hasil mesin. Angka di sini sudah mengikuti **revisi 10** kebijakan: unit kelolaan yang dilepas tidak disusutkan lagi sejak bulan lepas (K-28a, K-28b), dan uang jalan serta tol dibayar tunai lewat kasbon sehingga tidak masuk akrual, utang lain-lain, dan dasar PPN masukan (K-24, K-66, K-81, K-92). Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Unit armada, hari sewa, dan km boleh pecahan (K-01).')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah perusahaan sewa kendaraan penumpang rekaan mengoperasikan tiga kelas unit: **mobil penumpang** (120 unit), **minibus dan van** (60 unit), dan **bus pariwisata** (24 unit). Unit dijual ke empat jenis sewa: **kontrak korporat** (tarif bulanan, penyewa menanggung sebagian besar BBM), **sewa harian** lepas kunci (tarif harian, BBM ditanggung penyewa), **sewa dengan sopir** (tarif harian, BBM, tol, dan sopir ditanggung perusahaan), dan **shuttle karyawan** (tarif bulanan, sebagian dilayani armada pihak ketiga).')
w()
w('Januari: perusahaan membeli 12 mobil penumpang baru (beroperasi mulai Februari) dan melakukan perawatan besar; PPN masukan atas pembelian itu membuat saldo PPN lebih bayar, dan kas ditopang pencairan kredit investasi serta rekening koran yang mentok di plafon. Februari: bulan pendek dengan utilisasi di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; dua mobil kelolaan dijual rugi, sebuah bus rusak berat, bonus dibayar, pemegang saham menyetor modal, sewa lahan pool dimulai, peralatan bengkel baru siap pakai, dan bulan itu rugi sehingga beban pajak kini negatif. Maret: operasi kembali normal, THR dan dividen dibayar, kendaraan pemasaran lama dilepas, dan saldo pajak tangguhan berubah menjadi liabilitas (negatif).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 kosong.')
w()
w('### Armada (K-10, K-11)')
tb(['Kelas unit', 'Unit 31 Des 2026', 'Dibeli', 'Umur saat dilepas (bulan)', 'Km saat dilepas', 'Km odometer per bulan', 'Umur menurut km', 'Umur sampai dilepas', 'Hari servis', 'Hari libur tetap disewakan', 'Sopir per unit', 'Layanan per unit-hari siap', 'Kursi', 'Porsi cadangan'],
   [[v, UNIT0[v], ', '.join(f'{NB[t]} {x}' for (vv, t), x in BELI_UNIT.items() if vv == v) or '-', UMUR_LEPAS[v], n0(KM_LEPAS[v]), n0(KM_ODO[v]),
     q(F(KM_LEPAS[v], KM_ODO[v])), q(min(F(UMUR_LEPAS[v]), F(KM_LEPAS[v], KM_ODO[v]))) + (' (km)' if F(KM_LEPAS[v], KM_ODO[v]) < UMUR_LEPAS[v] else ' (umur)'),
     HARI_SERVIS[v], LIBUR_OPERASI[v], q(SOPIR[v]), LAYANAN_HARI[v], KURSI[v], pc(CADANGAN.get(v, 0))] for v in V])
w('### Jenis sewa (K-12, K-20, lapis umum)')
tb(['Jenis sewa', 'Durasi kontrak (bulan)', 'Hari menganggur antarsewa', 'Porsi km ditanggung', 'Hari piutang', 'Cadangan kerugian', 'Porsi kena PPN', 'Komisi', 'Ongkos kirim per hari sewa', 'Listing per bulan', 'Beban penjualan khusus Jan / Feb / Mar', 'Uang muka pelanggan Jan / Feb / Mar'],
   [[c, q(DURASI[c]), JEDA.get(c, 0), pc(PORSI_BBM.get(c, 0)), DSO[c], pc(CKPN_PCT.get(c, 0)), pc(PKENA[c]), pc(KOMISI_PCT.get(c, 0)),
     n0(KIRIM_UNIT.get(c, 0)), n0(LISTING.get(c, 0)), tri(BEBAN_JUAL_LAIN.get(c, [0, 0, 0])), tri(UM_PELANGGAN.get(c, [0, 0, 0]))] for c in C])
w('### Sel kelas unit × jenis sewa (K-12..K-15, K-20, K-24, K-25, K-52)')
tb(['Kelas', 'Jenis sewa', 'Porsi unit', 'Pihak ketiga', 'Tarif bulanan', 'Tarif harian', 'Tambahan per hari', 'Jam lewat × tarif', 'Potongan', 'Klaim', 'Km per hari', 'Tol dan uang jalan', 'Biaya rute', 'Penumpang', 'Biaya penanganan', 'Tarif pihak ketiga', 'Jam awak harian', 'Premi awak'],
   [[v, c, pc(PORSI_UNIT[(v, c)]), pc(SUBKON.get((v, c), 0)), n0(TARIF_BULAN[(v, c)]) if (v, c) in TARIF_BULAN else 'kosong',
     n0(TARIF_HARI[(v, c)]) if (v, c) in TARIF_HARI else 'kosong', n0(TAMBAHAN.get((v, c), 0)),
     f"{q(JAM_LEWAT.get((v, c), 0))} × {n0(TARIF_LEWAT.get((v, c), 0))}", pc(DISKON.get((v, c), 0)), pc(KLAIM.get((v, c), 0)),
     KM_HARI.get((v, c), 0), n0(UJ_HARI.get((v, c), 0)), n0(RUTE.get((v, c), 0)), PENUMPANG.get((v, c), 0), n0(TARIF_TANGANI.get((v, c), 0)),
     n0(TARIF_VENDOR.get((v, c), 0)), q(JAM_ORANG.get((v, c), 0)), n0(PREMI_AWAK.get((v, c), 0))] for (v, c) in VC if (v, c) in PORSI_UNIT])
w('Sel yang tidak tercantum (mobil penumpang × shuttle karyawan, bus pariwisata × kontrak korporat, bus pariwisata × sewa harian) kosong seluruhnya: porsi unit nol, tarif nol. Porsi unit berjumlah 90% (mobil penumpang), 100% (minibus dan van), 90% (bus pariwisata).')
w()
w('### Input operasi (K-21..K-23)')
tb(['Input', 'Kelompok', 'Standar per km: mobil / minibus / bus', 'Selisih pemakaian', 'Harga beli Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Biaya per satuan awal', 'Saldo awal Rp'],
   [[m, KELOMPOK[m], ' / '.join(q(LITER_KM[v] if m == BBM else STANDAR[(v, m)]) for v in V), pc(SELISIH.get(m, 0)),
     tri(HARGA_BBM if m == BBM else HARGA_LOKAL[m]), DIO[m], n0(O['stok'][m]), n0(O['hrg'][m]), n0(O['pers'][m])] for m in M])
w(f'Porsi km kosong: {", ".join(f"{v} {pc(KOSONG[v])}" for v in V)}. Hari kasbon {HARI_KASBON}; hari klaim sampai diterima {HARI_KLAIM}.')
w()
w('### Servis, kerusakan, asuransi (K-26, K-27, K-29)')
tb(['Kelas', 'Servis per km', 'Servis per unit per bulan', 'Kerusakan Jan / Feb / Mar', 'Porsi klaim pulih', 'Premi asuransi per unit per tahun'],
   [[v, n0(SERVIS_KM[v]), n0(SERVIS_UNIT[v]), tri([KERUSAKAN.get((v, t), 0) for t in T]), pc(KLAIM_PULIH[v]), n0(PREMI_UNIT[v])] for v in V])
w('### Aset kelolaan engine (K-28, K-28a, K-28b)')
tb(['Kelas', 'Saldo awal perawatan besar', 'Sisa umur saldo awal', 'Pengeluaran perawatan besar', 'Interval manfaat', 'Unit kelolaan awal', 'Nilai buku awal', 'Sisa umur saldo awal unit', 'Harga beli per unit', 'Umur ekonomis', 'Unit kelolaan dilepas (isian)', 'Harga jual lepas'],
   [[v, n0(DOCK0[v]), q(DOCK_SISA[v]) if v in DOCK_SISA else 'kosong',
     ', '.join(f'{NB[t]} {n0(x)}' for (vv, t), x in DOCK_BAYAR.items() if vv == v) or '-', DOCK_INTERVAL.get(v, 'kosong'),
     KELOLA0[v], n0(NB0[v]), UNIT_SISA_UMUR.get(v, 'kosong'), n0(HARGA_BELI_UNIT[v]) if v in HARGA_BELI_UNIT else 'kosong',
     UMUR_EKONOMIS.get(v, 'kosong'), ', '.join(f'{NB[t]} {x}' for (vv, t), x in LEPAS_KELOLA.items() if vv == v) or '-',
     n0(HARGA_JUAL_LEPAS[v]) if v in HARGA_JUAL_LEPAS else 'kosong'] for v in V])
w('### Pool biaya armada (K-29..K-31)')
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif per unit-hari siap Jan / Feb / Mar', 'Porsi variabel', 'Basis alokasi'],
   [[j + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g]) if g in POOL_TARIF else '-',
     pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong', 'orang-hari siap' if POOL_BASIS[g] == 'orang' else 'unit-hari siap'] for j, g in enumerate(G)])
w(f'Tarif utilitas pool dikosongkan di Maret. Utilisasi kapasitas normal {pc(KAPN)}. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp {n0(TARIF_JAM)} (harga Des 2026).')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon dibayar Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}. Saldo awal utang THR = orang × (gaji pokok + tunjangan) × faktor × 9/12; utang bonus = orang × (gaji pokok + tunjangan) × faktor × 10/12.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Hari akrual {HAKR}; hari utang input {DPO_B}; hari utang lain {DPO_L}. Uang muka pemasok akhir bulan {tri(UM_PEMASOK)}.')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])} masa manfaat {MASA_MANFAAT} bulan. Provisi: beban {tri([PROVISI_BEBAN.get(t, 0) for t in T])}; pemakaian Maret Rp {n0(PROVISI_PAKAI["2027-03"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"]["kredit investasi"])}, bunga {pc(BUNGA["kredit investasi"])}, pencairan Januari Rp {n0(CAIR["2027-01"])}, angsuran {tri([ANGSURAN[t] for t in T])}. Rekening koran: saldo awal Rp {n0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Setoran modal Februari Rp {n0(SETOR_MODAL["2027-02"])}; dividen Maret Rp {n0(DIVIDEN["2027-03"])}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal Rp {n0(KOREKSI)} per bulan; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 Rp {n0(PPH25)} per bulan; pelunasan PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
rows = [['Kas', n0(O['kas'])]] + [[f'Piutang usaha {c}', n0(O['piutang'][c])] for c in C] + [[f'Cadangan kerugian {c}', n0(-O['ckpn'][c])] for c in C if O['ckpn'][c]]
rows += [[f'Persediaan {m}', n0(O['pers'][m])] for m in M] + [['Kasbon sopir', n0(O['kasbon'])], ['Piutang klaim', n0(O['piut_klaim'])],
        ['Uang muka pemasok', n0(O['um_pemasok'])], ['Biaya dibayar di muka', n0(O['prepaid'])],
        ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Perawatan besar dikapitalisasi', n0(sum(DOCK0.values()))],
        ['Nilai buku unit baru kelolaan engine', n0(sum(NB0.values()))], ['Pajak tangguhan neto', n0(O['pt'])], ['**Jumlah aset**', n0(OPEN['aset'])],
        ['Utang usaha', n0(O['utang_bahan'])], ['Utang lain-lain', n0(O['utang_lain'])], ['Uang muka pelanggan', n0(sum(O['um_pelanggan'].values()))],
        ['Akrual', n0(O['akrual'])], ['Utang THR', n0(sum(O['thr'].values()))], ['Utang gaji', n0(sum(O['gaji'].values()))],
        ['Utang BPJS', n0(sum(O['bpjs'].values()))], ['Utang bonus', n0(sum(O['bonus'].values()))], ['Liabilitas imbalan kerja', n0(O['imbalan'])],
        ['Utang PPh badan', n0(O['pph'])], ['Saldo PPN (kurang bayar)', n0(O['ppn'])], ['Provisi', n0(O['provisi'])],
        ['Kredit investasi', n0(O['pinjaman']['kredit investasi'])], ['Rekening koran', n0(O['pinjaman']['rekening koran'])],
        ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()

for i, t in enumerate(T):
    s = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]
    w(f'## {s}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s}.1 Armada, hari siap, awak (K-10, K-11)')
    tb(['Kelas', 'Unit tersedia (akhir bulan lalu)', 'Dibeli', 'Unit keluar = tersedia ÷ umur', 'Unit akhir', 'Hari siap = hari kerja + libur disewakan − servis', 'Unit-hari siap', 'Kebutuhan awak', 'Orang-hari siap'],
       [[v, q(FL[t][v]['sedia']), q(FL[t][v]['beli']), f"{q(FL[t][v]['sedia'])} ÷ {q(FL[t][v]['umur'])} = {q(FL[t][v]['keluar'])}",
         f"{q(FL[t][v]['sedia'])} + {q(FL[t][v]['beli'])} − {q(FL[t][v]['keluar'])} = {q(FL[t][v]['akhir'])}",
         f"{hk} + {LIBUR_OPERASI[v]} − {HARI_SERVIS[v]} = {FL[t][v]['hs']}", f"{q(FL[t][v]['sedia'])} × {FL[t][v]['hs']} = {q(FL[t][v]['uhs'])}",
         f"{q(FL[t][v]['sedia'])} × {q(SOPIR[v])} = {q(FL[t][v]['awak'])}", q(FL[t][v]['ohs'])] for v in V])
    w(f"Jumlah unit-hari siap {q(c_['uhs_tot'])}; jumlah orang-hari siap {q(c_['ohs_tot'])}; jumlah kebutuhan awak {q(c_['awak_tot'])}.")
    w()
    w(f'### {s}.2 Volume hari sewa dan pendapatan (K-12..K-16)')
    w('Porsi hari tersewa per jenis sewa = 1 − hari menganggur ÷ (durasi × hari kalender): ' +
      '; '.join(f"{c} 1 − {JEDA.get(c, 0)} ÷ ({q(DURASI[c])} × {D}) = {q(REV[t][(MV, c)]['ph'])}" for c in C) + '.')
    w()
    tb(['Kelas', 'Jenis sewa', 'Unit tersewa = tersedia × (1 − cadangan) × porsi', 'Hari sewa = unit × hari kalender × porsi hari', 'Pihak ketiga', 'Armada sendiri', 'Tarif per hari'],
       [[v, c, f"{q(FL[t][v]['sedia'])} × {q(1 - CADANGAN.get(v, 0))} × {q(PORSI_UNIT[(v, c)])} = {q(r['usewa'])}",
         f"{q(r['usewa'])} × {D} × {q(r['ph'])} = {q(r['hsewa'])}", q(r['sub']), q(r['sendiri']),
         (n0(r['tarif']) if (v, c) in TARIF_HARI else f"{n0(TARIF_BULAN[(v, c)])} ÷ {D} = {q(r['tarif'])}")]
        for (v, c) in VC if (v, c) in PORSI_UNIT for r in [REV[t][(v, c)]]])
    tb(['Kelas', 'Jenis sewa', 'Tarif dasar = hari sewa × tarif', 'Tambahan', 'Waktu lewat', 'Potongan', 'Klaim', 'Pendapatan neto'],
       [[v, c, n2(r['kot']), (f"{q(r['vol'])} × {n0(TAMBAHAN[(v, c)])} = {n2(r['tamb'])}" if (v, c) in TAMBAHAN else '0'),
         (f"{q(r['vol'])} × {q(JAM_LEWAT[(v, c)])} × {n0(TARIF_LEWAT[(v, c)])} = {n2(r['lewat'])}" if (v, c) in JAM_LEWAT else '0'),
         (f"{pc(DISKON[(v, c)])} × tarif dasar = {n2(r['pot'])}" if (v, c) in DISKON else '0'),
         (f"{pc(KLAIM[(v, c)])} × tarif dasar = {n2(r['klaim'])}" if (v, c) in KLAIM else '0'), n2(r['neto'])]
        for (v, c) in VC if (v, c) in PORSI_UNIT for r in [REV[t][(v, c)]]])
    w('Pendapatan neto per jenis sewa: ' + '; '.join(f"{c} {n2(x['neto_c'][c])}" for c in C) + f". **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s}.3 Km dan pemakaian input (K-20, K-21)')
    tb(['Kelas', 'Km bermuatan = Σ hari sewa sendiri × km × porsi ditanggung', 'Km total = bermuatan ÷ (1 − kosong)', 'Bahan bakar (liter)', 'Ban', 'Pelumas (liter)'],
       [[v, ' + '.join(f"{q(REV[t][(v, c)]['sendiri'])} × {KM_HARI[(v, c)]} × {q(PORSI_BBM[c])}" for c in C if (v, c) in PORSI_UNIT and PORSI_BBM.get(c, 0)) + f" = {q(o['muat'])}",
         f"{q(o['muat'])} ÷ {q(1 - KOSONG[v])} = {q(o['total'])}",
         f"{q(o['total'])} × {q(o['std'][BBM])} × {q(1 + SELISIH.get(BBM, 0))} = {q(o['pakai'][BBM])}",
         f"{q(o['total'])} × {q(o['std'][BAN])} = {q(o['pakai'][BAN])}",
         f"{q(o['total'])} × {q(o['std'][OLI])} × {q(1 + SELISIH.get(OLI, 0))} = {q(o['pakai'][OLI])}"] for v in V for o in [OPS[t][v]]])
    w(f'### {s}.4 Pembelian dan persediaan input (K-22, K-23)')
    tb(['Input', 'Pemakaian', 'Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender', 'Dibeli = pemakaian + target − stok awal', 'Stok akhir', 'Nilai pembelian = dibeli × harga', 'Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli)', 'Nilai dipakai', 'Saldo akhir'],
       [[m, q(n['pakai']), f"{q(n['pakai_n'])} × {DIO[m]} ÷ {D} = {q(n['target'])}", f"{q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['beli'])}",
         q(n['akhir']), f"{q(n['beli'])} × {n0(n['harga'])} = {n2(n['beli_rp'])}",
         f"({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}",
         f"{q(n['pakai'])} × {q(n['avg'])} = {n2(n['nilai_pakai'])}", n2(n['ev'])] for m in M for n in [INV[t][m]]])
    w(f"Pembelian input operasi (dasar utang usaha dan PPN masukan) = {plus([INV[t][m]['beli_rp'] for m in M], n2)} = {n2(x['beli_b'])}. Persediaan akhir = {n2(x['pers'])}.")
    w()
    w(f'### {s}.5 Biaya operasi per kelas (K-23..K-27)')
    tb(['Kelas', 'Beban BBM = liter × harga rata-rata', 'Beban ban dan pelumas', 'Uang jalan dan tol (× indeks inflasi)', 'Biaya rute (× indeks)', 'Penanganan (× indeks)', 'Sewa pihak ketiga', 'Servis = (km × per km + unit × per unit) × indeks', 'Kerusakan', 'Klaim pulih'],
       [[v, f"{q(OPS[t][v]['pakai'][BBM])} × {q(INV[t][BBM]['avg'])} = {n2(b['bbm'])}",
         f"{n2(b['b_in'][BAN])} + {n2(b['b_in'][OLI])} = {n2(b['awat'])}",
         ('(' + ' + '.join(f"{q(REV[t][(v, c)]['sendiri'])} × {n0(UJ_HARI[(v, c)])}" for c in C if (v, c) in UJ_HARI) + f") × {q(I, 9)} = {n2(b['uj'])}") if b['uj'] else '0',
         ('(' + ' + '.join(f"{q(REV[t][(v, c)]['sendiri'])} × {n0(RUTE[(v, c)])}" for c in C if (v, c) in RUTE) + f") × {q(I, 9)} = {n2(b['rute'])}") if b['rute'] else '0',
         ('(' + ' + '.join(f"{q(REV[t][(v, c)]['sendiri'])} × min({PENUMPANG[(v, c)]}; {KURSI[v]}) × {n0(TARIF_TANGANI[(v, c)])}" for c in C if (v, c) in TARIF_TANGANI) + f") × {q(I, 9)} = {n2(b['tangani'])}") if b['tangani'] else '0',
         (' + '.join(f"{q(REV[t][(v, c)]['sub'])} × {n0(TARIF_VENDOR[(v, c)])}" for c in C if (v, c) in TARIF_VENDOR) + f" = {n2(b['vendor'])}") if b['vendor'] else '0',
         f"({q(OPS[t][v]['total'])} × {SERVIS_KM[v]} + {q(FL[t][v]['sedia'])} × {n0(SERVIS_UNIT[v])}) × {q(I, 9)} = {n2(b['servis'])}",
         n0(b['rusak']), (f"{n0(b['rusak'])} × {pc(KLAIM_PULIH[v])} = {n0(b['pulih'])}" if b['rusak'] else '0')] for v in V for b in [BO[t][v]]])
    w(f"Kasbon sopir = {n2(x['uj'])} × {HARI_KASBON} ÷ {D} = {n2(x['kasbon'])}. Piutang klaim = {n2(x['pulih'])} × {HARI_KLAIM} ÷ {D} = {n2(x['pklaim'])}.")
    w()
    w(f'### {s}.6 Aset kelolaan engine (K-28, K-28a, K-28b)')
    tb(['Kelas', 'Perawatan besar: saldo awal', 'Pengeluaran', 'Amortisasi pengeluaran baru', 'Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi)', 'Saldo akhir'],
       [[v, n2(e['d0']), n0(e['bayar']), (' + '.join(f"{n0(DOCK_BAYAR[(v, tb_)])} ÷ {DOCK_INTERVAL[v]}" for tb_, _ in e['cic_d']) + f" = {n2(e['am_baru'])}") if e['cic_d'] else '0',
         (f"min({n0(DOCK0[v])} ÷ {q(DOCK_SISA[v])}; {n2(e['dsisa0'])}) = {n2(e['am_buka'])}" if v in DOCK_SISA else '0'),
         f"{n2(e['d0'])} + {n0(e['bayar'])} − {n2(e['amort'])} = {n2(e['dsaldo'])}"] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Unit kelolaan awal', 'Dibeli × harga', 'Dilepas = min(isian; unit awal)', 'Nilai buku per unit', 'Nilai buku dilepas', 'Hasil kas', 'Laba (rugi) pelepasan'],
       [[v, q(e['uk0']), (f"{q(e['ubeli'])} × {n0(HARGA_BELI_UNIT[v])} = {n0(e['beli_rp'])}" if e['ubeli'] else '0'),
         f"min({q(e['isi'])}; {q(e['uk0'])}) = {q(e['lepas_u'])}",
         (f"{n2(e['nb0'])} ÷ {q(e['uk0'])} = {n2(e['nb_unit'])}" if e['uk0'] else '0 (unit awal nol)'), n2(e['nb_lepas']),
         (f"{q(e['lepas_u'])} × {n0(HARGA_JUAL_LEPAS[v])} = {n0(e['hasil'])}" if e['isi'] else '0'), n2(e['laba'])] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Porsi unit dilepas = dilepas ÷ unit awal', 'Dasar saldo pembuka = dasar lalu × (1 − porsi)', 'Sisa saldo pembuka = sisa lalu × (1 − porsi)', 'Harga perolehan pembelian: awal', 'Ikut dilepas = porsi × awal', 'Harga perolehan pembelian: akhir'],
       [[v, (f"{q(e['lepas_u'])} ÷ {q(e['uk0'])} = {q(e['porsi'], 9)}" if e['uk0'] else '0 (unit awal nol)'),
         f"{n2(e['dasar0'])} × (1 − {q(e['porsi'], 9)}) = {n2(e['dasar'])}", f"{n2(e['usisa0'])} × (1 − {q(e['porsi'], 9)}) = {n2(e['batas_a'])}",
         n2(e['bruto0']), n2(e['bruto_lepas']), f"{n2(e['bruto0'])} + {n0(e['beli_rp'])} − {n2(e['bruto_lepas'])} = {n2(e['bruto'])}"] for v in V for e in [EA[t][v]]])
    tb(['Kelas', 'Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas)', 'Penyusutan pembelian baru = min(Σ cicilan − cicilan yang ikut dilepas; batas), paling sedikit nol', 'Penyusutan unit baru', 'Nilai buku akhir = awal + beli − penyusutan − dilepas', 'Unit kelolaan akhir'],
       [[v, (f"min({n2(e['cicil_buka'])}; {n2(e['batas_a'])}; {n2(e['batas_b'])}) = {n2(e['p_buka'])}" if v in UNIT_SISA_UMUR else '0'),
         (f"min({' + '.join(f'{n0(FL[tb_][v]['beli'] * HARGA_BELI_UNIT[v])} ÷ {UMUR_EKONOMIS[v]}' for tb_, _ in e['cic_u'])}{''.join(f' − {n2(x_ * UMUR_EKONOMIS[v])} ÷ {UMUR_EKONOMIS[v]}' for _, x_ in e['cic_turun'])} = {n2(e['cicil_baru'])}; {n2(e['batas_baru'])}) = {n2(e['p_baru'])}" if e['cic_u'] else '0'),
         n2(e['peny']), f"{n2(e['nb0'])} + {n0(e['beli_rp'])} − {n2(e['peny'])} − {n2(e['nb_lepas'])} = {n2(e['nb'])}", q(e['uk'])] for v in V for e in [EA[t][v]]])
    w(f"Aset tetap kelolaan engine = perawatan besar {n2(x['dock_saldo'])} + unit baru {n2(x['nb_unit'])} = {n2(x['kelola'])}.")
    w()
    w(f'### {s}.7 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian dan premi awak (K-52): jam awak harian = " + ' + '.join(f"{q(REV[t][vc]['sendiri'])} × {q(JAM_ORANG[vc])}" for vc in VC if vc in JAM_ORANG) + f" = {q(Lg['jam'])} jam; upah harian = {q(Lg['jam'])} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}; premi = (" + ' + '.join(f"{q(REV[t][vc]['sendiri'])} × {n0(PREMI_AWAK[vc])}" for vc in VC if vc in PREMI_AWAK) + f") × {q(IUPAH[t])} = {n2(Lg['premi'])}; jumlah {n2(Lg['upah_hb'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian dan premi', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['upah_hb']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['upah_hb'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {s}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['lepas_h'])} / {n2(d['lepas_ak'])}" if d['lepas_h'] else '-'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs)})^−{SEWA_MASA}) ÷ {q(rs)} × (1 + {q(rs)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}. Porsi pokok {n2(ls['pokok'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok = {n0(SEWA_BAYAR)} − {n2(ls['bunga'])} = {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PP[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
    w()
    w(f"Penyusutan per tujuan: PABRIK {n2(peny_tuj(t, 'PABRIK'))} (ke pool 3), JUAL {n2(peny_tuj(t, 'JUAL'))}, UMUM {n2(peny_tuj(t, 'UMUM'))}.")
    w()
    w(f'### {s}.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)')
    w(f"Asuransi armada = (" + ' + '.join(f"{q(FL[t][v]['sedia'])} × {n0(PREMI_UNIT[v])}" for v in V) + f") ÷ 12 × {q(I, 9)} = {n2(c_['asuransi'])}.")
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{g_} {n0(POOL_TARIF[g_][i])} × {q(c_['uhs_tot'])} × {q(I, 9)} = {n2(c_['gerak'][g_])}" for g_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    w(f"Utilisasi armada (K-31) = unit-hari terpakai ({' + '.join(q(CO[t][v]['terpakai']) for v in V)} = {q(c_['terpakai_tot'])}) ÷ unit-hari siap {q(c_['uhs_tot'])} = {q(c_['util'], 9)}. Faktor serap = min(1; {q(c_['util'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + V,
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][v]['alok'][g_]) for v in V] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][v]['ovh_alok']) for v in V]])
    w(f"Alokasi memakai porsi orang-hari siap ({' / '.join(pc(FL[t][v]['ohs'] / c_['ohs_tot']) for v in V)}) untuk pool 1, 2, 9 dan porsi unit-hari siap ({' / '.join(pc(FL[t][v]['uhs'] / c_['uhs_tot']) for v in V)}) untuk pool 3–8. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    tb(['Kelas', 'Upah awak = SDM LANGSUNG × porsi kebutuhan awak', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Overhead per kelas', 'BBM', 'Ban dan pelumas', 'Servis', 'Kerusakan', 'Uang jalan + rute + penanganan', 'Pihak ketiga', 'Amortisasi perawatan besar', 'Penyusutan unit baru', 'Beban pokok per kelas'],
       [[v, f"{n2(Lg['tot'])} × {q(FL[t][v]['awak'])} ÷ {q(c_['awak_tot'])} = {n2(k_['upah'])}", n2(k_['ovh_alok']),
         f"{n2(c_['gerak_tot'])} × {q(FL[t][v]['uhs'])} ÷ {q(c_['uhs_tot'])} = {n2(k_['ovh_gerak'])}", n2(k_['ovh']), n2(b['bbm']), n2(b['awat']), n2(b['servis']),
         n0(b['rusak']), n2(b['uj'] + b['rute'] + b['tangani']), n2(b['vendor']), n2(e['amort']), n2(e['peny']), n2(k_['hpp'])]
        for v in V for k_, b, e in [(CO[t][v], BO[t][v], EA[t][v])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][v]['hpp'] for v in V], n2)} + menganggur {n2(c_['idle'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) = " + ' + '.join(f"{q(VOL_C[t][c])} × {n0(KIRIM_UNIT[c])}" for c in KIRIM_UNIT) + f" = {n2(x['kirim'])}; komisi (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w(f"- Cadangan kerugian piutang akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} + klaim pulih {n2(x['pulih'])} + laba (rugi) pelepasan unit kelolaan {n2(x['laba_lepas_unit'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + perawatan besar {n2(x['amort_dock'])} + unit baru {n2(x['peny_unit'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif {n2(x['lsp_ytd'])} + koreksi kumulatif {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini bulan ini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = saldo bulan lalu {n0(x['pt0'])} − saldo bulan ini {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(PKENA[c])}" for c in C) + f") × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif {n2(x['pool_tunai'])} + servis {n2(x['servis'])} + rute {n2(x['rute'])} + penanganan {n2(x['tangani'])} + pihak ketiga {n2(x['vendor'])} + kerusakan {n0(x['rusak'])} = {n2(x['ovh_tunai'])}. Uang jalan dan tol {n2(x['uj'])} tidak termasuk (tunai lewat kasbon, K-24).")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + overhead tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (input {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])} + perawatan besar {n0(x['dock_bayar'])} + pembelian unit {n0(x['beli_unit'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).' if x['ppn_akhir'] < 0 else ' (kurang bayar).'))
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84 dan K-96).' if x['pph_akhir'] < 0 else '.'))
    w()
    w(f'### {s}.12 Modal kerja (K-90..K-96)')
    w('- Piutang: ' + '; '.join(f"{c} {n2(x['neto_c'][c])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f"; jumlah {n2(sum(x['piut'].values()))}; cadangan {n2(sum(x['ckpn'].values()))}.")
    w(f"- Utang usaha = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {DPO_B} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + kasbon {n2(x['kasbon'])} + piutang klaim {n2(x['pklaim'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n2(x['ub'])} + utang lain {n2(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan register {n2(x['laba_lepas'])} − laba (rugi) pelepasan unit {n2(x['laba_lepas_unit'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan register {n0(x['hasil'])} + hasil pelepasan unit {n0(x['hasil_unit'])} − capex {n0(x['capex'])} − perawatan besar {n0(x['dock_bayar'])} − pembelian unit {n0(x['beli_unit'])} = **{n0(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: kekurangan {n2(KAS_MIN - x['kas_pre'])}, sisa plafon {n0(PLAFON)} − {n2(x['rk0'])} = {n2(x['sisa_plafon'])}; ditarik {n2(x['rv'])}" + (' (**mentok plafon**, kas akhir di bawah kas minimum)' if x['rv'] == x['sisa_plafon'] and x['rv'] < KAS_MIN - x['kas_pre'] else '')
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = 'tidak ada penarikan atau pelunasan'
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n0(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**. Uji kas metode langsung: penerimaan {n2(x['masuk'])} − pengeluaran {n2(x['keluar'])} memberi kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + aset kelolaan engine {n2(x['kelola'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + akumulasi OCI {n0(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
    w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
kc = list(csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')))
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in kc}
tb(['Pos', 'Label', 'Januari', 'Februari', 'Maret'], [[p, lab[p]] + [n0(kv[(p, t)]) for t in T] for p in lab])
w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
pr = periksa()
names = []
for t, nm, v in pr:
    if nm not in names: names.append(nm)
d_ = {(t, nm): v for t, nm, v in pr}
tb(['Identitas', 'Januari', 'Februari', 'Maret'], [[nm] + [q(d_[(t, nm)]) for t in T] for nm in names])
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('## 8. Bukti syarat skenario (bagian P)')
w()
x1, x2, x3 = R[T[0]], R[T[1]], R[T[2]]
bukti = [
 ('1', 'Tiga bulan BP; 3 kelas, 4 jenis sewa, 3 input, 9 pool; hari libur 5 / 4 / 5.'),
 ('2', f"Saldo awal unit 120 / 60 / 24. Pembelian: mobil penumpang 12 unit Januari, minibus dan van 2 unit Februari. Umur sampai dilepas: mobil penumpang ditentukan km (50 < 60); minibus dan van ditentukan umur (72 < 100); bus ditentukan umur (120 < 150)."),
 ('3', 'Hari servis 1 / 2 / 2; hari libur tetap disewakan 4 / 2 / 3; cadangan 5% / 10% / 0%. Sopir per unit 0,3 / 0,8 / 2.'),
 ('4', 'Porsi unit berbeda antarkelas, berjumlah 90% / 100% / 90%. Durasi dan hari menganggur tidak nol di kontrak korporat, sewa harian, sewa dengan sopir. Pihak ketiga 20% (minibus × shuttle, tarif 550.000) dan 10% (bus × sewa dengan sopir, tarif 2.800.000).'),
 ('5', 'Tarif bulanan di 4 sel (tarif harian kosong), tarif harian di 5 sel. Tambahan tarif di 3 sel; jam lewat di mobil × sewa harian dan bus × sewa dengan sopir (sel yang 10% dilayani pihak ketiga). Potongan 5% dan klaim 1% di sel yang sama (mobil × kontrak korporat); klaim 0,5% di minibus × shuttle.'),
 ('6', 'Porsi km ditanggung: kontrak korporat 30%, sewa harian 0 (satu-satunya nol), dua lainnya 100%. Porsi km kosong 5% / 8% / 12%.'),
 ('7', f"Standar tidak nol untuk tiga input; selisih pemakaian bahan bakar 3% dan pelumas 2%; hari stok 5 / 30 / 20. Harga beli berbeda dari biaya per satuan awal dan harga bahan bakar serta pelumas berubah antarbulan. Jumlah dibeli positif di semua input dan bulan (terkecil {q(min(INV[t][m]['beli'] for t in T for m in M))})."),
 ('8', 'Tidak ada shift (K-11a).'),
 ('9', 'Tarif pemeliharaan pool 5.000 di semua bulan; tarif utilitas pool 2.000 di Januari dan Februari, kosong di Maret. Porsi variabel diisi untuk pool 1, 6, 8 saja.'),
 ('10', f"Faktor serap {q(CO[T[0]]['_']['fs'])} / {q(CO[T[1]]['_']['fs'])} / {q(CO[T[2]]['_']['fs'])}; beban kapasitas menganggur Februari {n0(CO[T[1]]['_']['idle'])}."),
 ('11', 'Jam awak harian di bus × sewa dengan sopir (2 jam) dan bus × shuttle (1 jam); premi awak di 4 sel; tarif jam harian 20.000.'),
 ('12', 'Uang jalan, biaya rute, biaya penanganan, servis per km dan per unit, premi asuransi, hari kasbon tidak nol. Penumpang 16 di atas 14 kursi (minibus × shuttle) dan 32 serta 30 di bawah 40 kursi (bus), semuanya dengan biaya penanganan.'),
 ('13', 'Kerusakan di tiga bulan (mobil Januari dan Maret, bus Februari, minibus Maret), porsi klaim pulih 60% / 50% / 80%, hari klaim 20.'),
 ('14', 'Perawatan besar: saldo awal minibus 36 juta (sisa umur 2,5 bulan, sehingga Maret terpotong ke sisa saldo) dan bus 240 juta (sisa umur 16); pengeluaran baru mobil Januari 36 juta (interval 12) dan bus Februari 120 juta (interval 24).'),
 ('15', f"Unit kelolaan awal mobil penumpang 10 unit, nilai buku 2,4 miliar, sisa umur 48. Dilepas 2 unit di Februari (unit kelolaan bulan lalu 22), harga jual 200 juta lawan nilai buku per unit {n0(EA[T[1]][MP]['nb_unit'])}: rugi {n0(-EA[T[1]][MP]['laba'])}. Kelas itu membeli 12 unit di Januari, sehingga di Februari cicilan saldo pembuka turun dari {n0(EA[T[0]][MP]['p_buka'])} ke {n0(EA[T[1]][MP]['p_buka'])} dan cicilan pembelian dari {n0(EA[T[0]][MP]['p_baru'])} ke {n0(EA[T[1]][MP]['p_baru'])}. Bus pariwisata: isian dilepas 1 unit di Maret dengan harga jual 900 juta, unit kelolaan bulan lalu nol, hasilnya nol unit dan nol laba."),
 ('16', 'Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari.'),
 ('17', 'Porsi biaya bersama engine 1. Blok K-17 kosong. Pengiriman dan komisi lapis umum diisi (sewa harian; komisi juga sewa dengan sopir). Beban penjualan khusus engine di sewa harian dan sewa dengan sopir.'),
 ('18', 'Input L1.17 kosong. Neraca pembuka seimbang; biaya per satuan awal input 9.800 / 1.150.000 / 58.000. Unit lama di register bertujuan PABRIK; unit kelolaan engine tidak ada di register.'),
 ('19', f"Saldo PPN: {n0(x1['ppn_akhir'])} / {n0(x2['ppn_akhir'])} / {n0(x3['ppn_akhir'])} (Januari **lebih bayar** karena PPN masukan atas pembelian 12 unit). Utang PPh: {n0(x1['pph_akhir'])} / {n0(x2['pph_akhir'])} / {n0(x3['pph_akhir'])} (Februari dan Maret **lebih bayar**). Saldo pajak tangguhan Maret negatif ({n0(x3['pt'])}) dan mengurangi jumlah aset. Semuanya mengikuti K-82, K-84, K-85, K-95, K-96, K-102: saldo bertanda, tidak dipindah sisi."),
]
tb(['Syarat', 'Bukti'], bukti)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
