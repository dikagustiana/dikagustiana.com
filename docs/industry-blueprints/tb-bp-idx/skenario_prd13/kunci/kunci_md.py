# Membangkitkan KUNCI.md PRD-13 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_prd13/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):.6f}".rstrip('0').rstrip('.')
    return s.replace('.', ',')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-13: skenario rekaan pengolah benih (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-13 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Skrip: `/home/claude/skenario_prd13/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pengolah benih rekaan membeli calon benih basah dari **penangkar kontrak** (harga kontrak, sebanyak kg calon benih dari luas yang lolos sertifikasi) dan dari **petani dan pengepul** (harga harian per kg basah, dipakai apa adanya). Calon benih dikeringkan, disortasi, diberi perlakuan, dikemas, disimpan, lalu dijual dalam empat produk: **benih padi dan jagung**, **benih kedelai dan hortikultura**, **komoditas kering asalan** (hasil sortasi yang dijual ke pabrik pakan), dan **produk kemasan eceran** (dibeli jadi, tanpa susut proses). Kanal: kios tani, distributor cabang (komisi 2%), pabrik pakan dan industri (jasa angkut pihak ketiga penuh).')
w()
w('Januari dan Februari ramai musim tanam: utilisasi gudang di atas kapasitas normal 85%, jadi faktor serap 1. Maret sepi untuk benih: utilisasi penentu turun ke sekitar 75%, faktor serap di bawah 1, timbul beban kapasitas menganggur. Mesin pengering baru dibelanjakan Januari dan Februari dan siap pakai Februari; sewa gudang cabang mulai Februari; kendaraan lama dilepas Maret dengan laba; THR dan dividen dibayar Maret. Saldo rekening koran pembuka dilunasi Januari. Saldo PPN bertanda akhir bulan: ' + '; '.join(f"{NB[t]} {n0(R[t]['ppn_akhir'])}" for t in T) + ' (positif kurang bayar, disetor bulan berikutnya).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], q(LIBUR[t]), q(HK[t]), pc(g('L1.1.INFLASI', t)), q(IINF[t]), pc(g('L1.1.NAIK_UPAH', t)), q(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong; tidak ada valuta asing.')
w()
w('### Penjualan (K-10..K-14)')
tb(['Produk', 'Kanal', 'Permintaan Jan / Feb / Mar (kg)', 'Pemenuhan', 'Harga daftar Jan / Feb / Mar', 'Diskon', 'Retur'],
   [[p, c, ' / '.join(n0(REV[t][(p, c)]['minta']) for t in T), pc(REV[T[0]][(p, c)]['pen']),
     ' / '.join(n0(REV[t][(p, c)]['h']) for t in T), pc(REV[T[0]][(p, c)]['dpct']), pc(REV[T[0]][(p, c)]['rpct'])]
    for p in P for c in C if any(REV[t][(p, c)]['minta'] for t in T)])
w('Porsi retur lolos uji daya kecambah (kembali ke stok): ' + '; '.join(f"{p} {pc(g('L3.PRD13.DAYA_KECAMBAH_RETUR', p=p))}" for p in P) + '. Promo kosong.')
w()
w('### Pengiriman (K-15a)')
tb(['Kanal', 'Kg per titik antar', 'Porsi armada sendiri', 'Titik antar per trip', 'Kapasitas muat', 'Km per trip', 'Liter per km', 'Perawatan per km', 'Tol per trip', 'Tarif jasa angkut per kg', 'Komisi saluran'],
   [[c, n0(g('L2.E1.UKURAN_DROP', c=c)), pc(g('L2.E1.PORSI_SENDIRI', c=c)), q(g('L2.E1.DROP_TRIP', c=c)), n0(g('L2.E1.KAP_MUAT', c=c)),
     q(g('L2.E1.KM_TRIP', c=c)), q(g('L2.E1.LITER_KM', c=c)), n0(g('L2.E1.PERAWATAN_KM', c=c)), n0(g('L2.E1.TOL_TRIP', c=c)),
     n0(g('L2.E1.TARIF_ANGKUT', c=c)), pc(g('L2.E1.KOMISI_SALURAN_PCT', c=c))] for c in C])
w(f"Harga BBM Rp {n0(g('L2.E1.HARGA_BBM'))} per liter (diindeks inflasi, seperti perawatan per km).")
w()
w('### Kapasitas (K-20..K-22)')
tb(['Aktivitas', 'Basis upah', 'Shift', 'Jam/shift', 'Lini', 'Henti', 'Kap. kg/jam/lini', 'Orang/lini', 'Bobot masuk / keluar / retur', 'Tarif borongan'],
   [[s, BASIS[s], q(g('L2.E1.SHIFT', s=s)), q(g('L2.E1.JAM_SHIFT', s=s)), q(g('L2.E1.LINI', s=s)), pc(g('L2.E1.HENTI_PCT', s=s)),
     q(g('L2.E1.KAP_JAM', s=s)), q(g('L2.E1.ORANG_PER_LINI', s=s)),
     f"{q(g('L2.E1.BOBOT_MASUK', s=s))} / {q(g('L2.E1.BOBOT_KELUAR', s=s))} / {q(g('L2.E1.BOBOT_RETUR', s=s))}",
     n0(g('L2.E1.TARIF_BORONG', s=s))] for s in S])
tb(['Produk'] + [f'{s}: jam alat / jam orang per kg' for s in S],
   [[p] + [f"{q(g('L2.E1.JAM_MESIN_UNIT', p=p, s=s))} / {q(g('L2.E1.JAM_ORANG_UNIT', p=p, s=s))}" for s in S] for p in P])
w(f"Kapasitas normal {pc(g('L2.E1.KAP_NORMAL'))}. Ruang simpan kosong (utilisasi ruang nol). Tarif jam harian Rp {n0(g('L1.9.TARIF_JAM_HARIAN'))}.")
w()
w('### Pembelian, proses, persediaan (K-24..K-28c)')
tb(['Produk', 'Tunggu + siklus + pengaman dasar', 'Stok tambahan J/F/M', 'Rusak + kurang terima', 'Kadar air awal → akhir', 'Rendemen sortasi', 'Opname', 'Hapus', 'Kemasan + angkut pindah', 'Energi + perlakuan'],
   [[p, f"{q(INV[T[0]][p]['lead'])} + {q(INV[T[0]][p]['siklus'])} + {q(g('L3.PRD13.HARI_PENGAMAN_DASAR', p=p))}",
     ' / '.join(q(g('L3.PRD13.HARI_STOK_TAMBAH', t, p=p)) for t in T),
     f"{pc(g('L3.PRD13.RUSAK_TERIMA_PCT', p=p))} + {pc(g('L3.PRD13.KURANG_TERIMA_PCT', p=p))}",
     f"{pc(g('L3.PRD13.KADAR_AIR_AWAL', p=p))} → {pc(g('L3.PRD13.KADAR_AIR_AKHIR', p=p))}", pc(g('L3.PRD13.RENDEMEN_SORTASI', p=p)),
     pc(g('L3.PRD13.SELISIH_OPNAME_PCT', p=p)), pc(g('L3.PRD13.HAPUS_KADALUWARSA', p=p)),
     f"{n0(g('L3.PRD13.KEMASAN_KG', p=p))} + {n0(g('L3.PRD13.ANGKUT_PINDAH_KG', p=p))}",
     f"{n0(g('L3.PRD13.ENERGI_KG', p=p))} + {n0(g('L3.PRD13.PERLAKUAN_KG', p=p))}"] for p in P])
tb(['Produk', 'Luas kontrak J/F/M (ha)', 'Luas lolos J/F/M', 'Hasil/ha', 'Harga kontrak', 'Harga harian J/F/M', 'Kadar air terima / standar'],
   [[p, ' / '.join(q(g('L3.PRD13.LUAS_KONTRAK', t, p=p)) for t in T), ' / '.join(q(g('L3.PRD13.LUAS_LOLOS', t, p=p)) for t in T),
     n0(g('L3.PRD13.YIELD_RENCANA', p=p)), n0(g('L3.PRD13.HARGA_KONTRAK_KG', p=p)),
     ' / '.join(n0(g('L3.PRD13.HARGA_HARIAN_KG', t, p=p)) for t in T),
     f"{pc(g('L3.PRD13.KADAR_AIR_TERIMA', p=p))} / {pc(g('L3.PRD13.KADAR_AIR_STANDAR', p=p))}"] for p in P])
tb(['Produk', 'Lewat umur', 'Daya kecambah uji / minimum', 'Potongan NRV', 'Stok awal (kg)', 'Saldo awal Rp', 'Penyisihan awal'],
   [[p, pc(g('L3.PRD13.PORSI_LEWAT_UMUR', p=p)), f"{pc(g('L3.PRD13.DAYA_KECAMBAH_PCT', p=p))} / {pc(g('L3.PRD13.DAYA_MINIMUM_PCT', p=p))}",
     pc(g('L3.PRD13.NRV_POTONGAN', p=p)), n0(sa('L2.E1.STOK_UNIT', p=p)), n0(sa('L2.E1.SALDO_DAGANG', p=p)), n0(sa('L2.E1.PENYISIHAN_SALDO', p=p))] for p in P])
w('Uang muka penangkar kontrak (saldo akhir): uang muka kontrak 250 / 300 / 150 juta + benih sumber 2.000 / 2.500 / 1.000 kg × Rp 12.000; petani dan pengepul 20 juta tiap bulan. Saldo awal 200 juta dan 15 juta. Rabat, kompensasi, insentif, klaim rusak, persen ditolak, hari tagih klaim, dan pembiayaan persediaan kosong.')
w()
w('### Pool gudang (K-29..K-32)')
tb(['Pool', 'Dasar (harga Des 2026)', 'Tarif per jam alat', 'Porsi variabel', 'Basis'],
   [[g_, n0(g(POOL_ID[g_])) if g_ in POOL_ID else 'dihitung', n0(g(POOL_TARIF_ID[g_])) if g_ in POOL_TARIF_ID else '-',
     pc(g('L2.E1.POOL_VAR_PCT', g=g_)), POOL_BASIS[g_]] for g_ in G])
w('Luas per produk: ' + '; '.join(f"{p} {n0(g('L2.E1.LUAS_PRODUK', p=p))}" for p in P) + '. Porsi biaya bersama 1.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur'],
   [[k, q(HC[k]), n0(g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k))] for k in K])
w('THR bulan 3, bonus bulan 12, faktor 1. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, DSO kios 21 / distributor 30 / pabrik pakan 14, DPO bahan 14, DPO lain 20. PPN 11%, porsi PPN masukan 30%, porsi kena PPN kios 10% / distributor 10% / pabrik pakan 50%. PPh 22%, koreksi fiskal 2 juta per bulan, PPh 25 Rp 30 juta per bulan. Pajak tangguhan saldo 10 / 12 / 9 juta (awal 10 juta).')
w('Beban umum dasar per bulan: sewa kantor 12 jt, telepon dan internet 2 jt, ATK 1,5 jt, jasa profesional 10 jt, TI 4 jt; promosi 20 jt. Aset: rak dan alat angkut (720 jt, akum 360 jt, 120 bln), mesin pengering baru (capex 150 jt Jan + 350 jt Feb, siap Feb, 60 bln, sisa 30 jt), kendaraan lama (240 jt, akum 96 jt, 96 bln, sisa 48 jt, dilepas Mar Rp 150 jt), peralatan kantor (36 jt, akum 18 jt, 36 bln). Sewa gudang cabang 12 jt/bln di muka mulai Feb, 24 bln, 12%. Prepaid awal 6 jt (÷ 12), bayar 12 jt Jan (12 bln). Provisi beban 2 jt/bln, pakai 3 jt Mar. Kredit investasi 300 jt (12%, angsuran 10 jt/bln); rekening koran 100 jt (15%, plafon 1,5 M, kas minimum 400 jt). Imbalan kerja 4 jt/bln, pesangon 6 jt Feb, pengukuran kembali 6 jt Mar. Pendapatan bunga 0,3 jt/bln, lain-lain 1 jt Feb, dividen 150 jt Mar.')
w()

w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]
    w(f'### {NB[t]} 2027 (hari kalender {D}, hari kerja {q(HK[t])}, indeks inflasi {q(I)}, indeks upah {q(IUPAH[t])})')
    w()
    w('**Penjualan (K-10..K-14).**')
    tb(['Produk × kanal', 'Volume = minta × pemenuhan', 'Kotor = vol × harga', 'Potongan', 'Retur', 'Neto', 'Kg retur'],
       [[f'{p} × {c}', f"{n0(v['minta'])} × {q(v['pen'])} = {q(v['v'])}", f"{q(v['v'])} × {n0(v['h'])} = {n0(v['kot'])}",
         f"{n0(v['kot'])} × {pc(v['dpct'])} = {n0(v['pot'])}", f"({n0(v['kot'])} − {n0(v['pot'])}) × {pc(v['rpct'])} = {n0(v['ret'])}",
         n0(v['neto']), q(v['uret'])] for (p, c), v in x['rev'].items() if v['minta']])
    w('Pendapatan neto per kanal: ' + '; '.join(f'{c} {n0(x["neto_c"][c])}' for c in C) + f'. **Pendapatan bersih (K-16) = {n0(x["pend"])}.**')
    w()
    w('**Pengiriman dan biaya saluran (K-15, K-15a).**')
    tb(['Kanal', 'Kg terkirim', 'Trip = max(titik×porsi÷titik/trip; kg×porsi÷muat)', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Biaya saluran'],
       [[c, q(s_['u']), f"max({q(s_['trip_a'])}; {q(s_['trip_b'])}) = {q(s_['trip'])}", q(s_['km']), n2(s_['bbm']), n2(s_['rawat']),
         n0(s_['tol']), n0(s_['jasa']), n2(s_['kirim']), n2(s_['saluran'])] for c, s_ in SHIP[t].items()])
    w('**Susut proses, harga beli, pembelian, dan persediaan (K-24..K-28a).**')
    tb(['Produk', 'Kg terjual / retur / retur layak', 'Susut opname / hapus', 'Target = jual berikut × hari ÷ D', 'Kebutuhan layak', 'Faktor terima = (1−selisih)(1−susut proses)', 'Kg dibeli', 'Stok akhir'],
       [[p, f"{q(v['jual'])} / {q(v['uret'])} / {q(v['layak'])}", f"{q(v['susut'])} / {q(v['hapus'])}",
         f"{q(v['jual_n'])} × {q(v['hari'])} ÷ {D} = {q(v['target'])}", q(v['butuh']),
         f"(1 − {q(v['sel_terima'])}) × (1 − {q(v['sp'])}) = {q(v['ft'])}", q(v['beli']), q(v['akhir'])] for p, v in INV[t].items()])
    tb(['Produk', 'Kg calon benih = luas lolos × hasil/ha', 'Porsi kontrak = min(1; calon ÷ dibeli)', 'Harga beli per kg basah = pk × kontrak + (1−pk) × harian', 'Harga perolehan (+ masuk + proses)', 'Nilai pembelian', 'Biaya proses', 'Klaim saat terima (kg diklaim × harga perolehan tanpa biaya proses)'],
       [[p, q(v['kg_calon']), q(v['pk']), f"{q(v['pk'])} × {n0(v['hk'])} + {q(1 - v['pk'])} × {n0(v['hh'])} = {n2(v['hbb'])}",
         f"{n2(v['hbb'])} + {n0(v['bmasuk'])} + {n0(v['bproses'])} = {n2(v['hp'])}", n2(v['beli_rp']), n2(v['proses']),
         f"{q(v['klaim_u'])} × {n2(v['hp'] - v['bproses'])} = {n2(v['klaim_rp'])}"] for p, v in INV[t].items()])
    tb(['Produk (tampilan dan cek saja, tidak masuk rupiah)', 'Faktor setara kering', 'Harga per kg setara kering', 'Cek kadar air jual'],
       [[p, q(v['fk']), n2(v['hsk']), q(v['cek_ka'])] for p, v in INV[t].items()])
    tb(['Produk', 'Biaya rata-rata = (saldo lalu + beli + proses − klaim) ÷ (stok lalu + layak)', 'HPP barang = (jual − retur) × rata', 'Rusak retur', 'Susut', 'Hapus', 'Saldo akhir', 'Porsi berisiko', 'Penyisihan = saldo × berisiko × NRV'],
       [[p, f"({n0(v['sv'])} + {n0(v['beli_rp'])} + {n0(v['proses'])} − {n0(v['klaim_rp'])}) ÷ ({q(v['su'])} + {q(v['masuk'])}) = {n2(v['avg'])}",
         n0(v['hpp']), n0(v['b_rusak']), n0(v['b_susut']), n0(v['b_hapus']), n0(v['ev']), q(v['berisiko']),
         f"{n0(v['ev'])} × {q(v['berisiko'])} × {pc(v['nrv'])} = {n0(v['pen'])}"] for p, v in INV[t].items()])
    w(f"Beban penurunan nilai = {n0(x['pen_akhir'])} − {n0(x['pen_awal'])} = {n0(x['b_nrv'])}. Persediaan bersih = {n0(x['pers_bruto'])} − {n0(x['pen_akhir'])} = {n0(x['pers'])}. Uang muka penangkar: " +
      '; '.join(f"{r} {n0(PRN[t][r]['umk'])} + {q(PRN[t][r]['bs'])} × {n0(PRN[t][r]['hbs'])} = {n0(PRN[t][r]['um'])}" for r in RR) + '.')
    w()
    w('**Kapasitas (K-20..K-22, K-31).**')
    tb(['Aktivitas', 'Kg ditangani', 'Jam tersedia', 'Jam alat', 'Jam orang', 'Rasio jam alat / kg / jam orang', 'Utilisasi'],
       [[s, q(cap['ua_s'][s]), q(cap['avail'][s]), q(cap['jm_s'][s]), q(cap['jo_s'][s]),
         f"{q(cap['r1'][s])} / {q(cap['r2'][s])} / {q(cap['r3'][s])}", q(cap['util'][s])] for s in S])
    w(f"Utilisasi penentu {q(cap['umax'])}; faktor serap = min(1; {q(cap['umax'])} ÷ {q(cap['kapn'])}) = {q(cap['fs'])}. Jam alat total {q(cap['jm_tot'])}, jam orang total {q(cap['jo_tot'])}.")
    w()
    w('**SDM (K-50..K-58).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Upah harian + borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, n0(d['dasar']), n0(d['gaji']), n0(d['upah_hb']), n0(d['thr']), n0(d['bon']), n2(d['bpjs']), n2(d['tot']), n2(d['ug']), n2(d['ub']),
         n0(d['thr_ak'])] for k, d in SD[t].items()])
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian = jam orang aktivitas JAM {q(sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM'))} × {n0(TJAM[t])} × {q(IUPAH[t])} = {n2(Lg['harian'])}; borongan = kg terima {q(cap['ua_s']['terima'])} × 15 × {q(IUPAH[t])} = {n2(Lg['borong'])}.")
    w()
    w('**Pool, alokasi, upah layan (K-29..K-34).**')
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian bertarif'],
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['gerak'].get(g_, 0))] for g_ in G])
    w(f"Beban kapasitas menganggur = {n2(c_['idle'])}. Bagian bertarif total {n2(c_['gerak_tot'])} dibagi menurut jam alat produk.")
    tb(['Produk', 'Alokasi pool', 'Bagian bertarif', 'Biaya gudang', 'Upah layan', 'Biaya layan'],
       [[p, n2(CO[t][p]['ovh_alok']), n2(CO[t][p]['ovh_gerak']), n2(CO[t][p]['ovh']), n2(CO[t][p]['upah']), n2(CO[t][p]['layan'])] for p in P])
    w('**Laba rugi (K-37, K-44, K-45, K-100).**')
    w(f"- Beban pokok = HPP barang {n0(x['hpp_b'])} + layan {n0(x['layan'])} + menganggur {n0(x['idle'])} + rusak retur {n0(x['rusak'])} + susut {n0(x['susut'])} + hapus {n0(x['hapus'])} + NRV {n0(x['b_nrv'])} = **{n0(x['hpp'])}**; laba kotor {n0(x['pend'] - x['hpp'])}.")
    w(f"- Beban penjualan = promosi {n0(g('L1.8.PROMOSI_DASAR'))} × {q(I)} = {n0(x['promosi'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n0(x['peny_jual'])} + kerugian piutang {n0(x['bck'])} + biaya kirim {n0(x['kirim_e'])} + biaya saluran {n0(x['saluran'])} = **{n0(x['bj'])}**.")
    w(f"- Beban umum = beban tunai {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n0(x['peny_umum'])} + imbalan {n0(x['imbal'])} + amortisasi {n0(PP[t]['amort'])} = **{n0(x['bu'])}**.")
    w(f"- Lain-lain = laba lepas {n0(x['laba_lepas'])} + lain {n0(x['lain_in'])} − provisi {n0(x['prov_b'])} = {n0(x['lain'])}. Laba usaha **{n0(x['ebit'])}**; penyusutan total {n0(x['peny_tot'])}; EBITDA {n0(x['ebitda'])}.")
    w(f"- Keuangan = bunga KI {n0(x['ki0'])} × 1% = {n0(x['bunga_ki'])} + bunga RK {n0(x['rk0'])} × 1,25% = {n0(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(x['pdpt_bunga'])} = {n2(x['keu'])}. Laba sebelum pajak **{n0(x['lsp'])}**.")
    w(f"- PPh: PKP kumulatif {n0(x['pkp'])} × 22% = {n0(x['pph_ytd'])}; beban bulan ini {n0(x['pph'])}. Pajak tangguhan {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}. **Laba bersih {n0(x['lb'])}**; OCI {n0(x['oci'])}; laba komprehensif {n0(x['lb'] + x['oci'])}.")
    w()
    w('**PPN dan modal kerja (K-80..K-96).**')
    w(f"- PPN keluaran {n0(x['ppn_k'])}. Pembelian barang dagang (nilai beli + proses) {n0(x['beli_b'])}; dasar non-bahan = beban umum tunai {n0(x['ga_tot'])} + pool tunai {n0(x['pool_tunai'])} + promosi {n0(x['promosi'])} + beban jual engine {n0(x['jual_engine'])} = {n0(x['dasar_lain'])}; capex {n0(x['capex'])}. PPN masukan = ({n0(x['beli_b'])} + {n0(x['dasar_lain'])} + {n0(x['capex'])}) × 11% × 30% = {n0(x['ppn_m'])}. Setoran {n0(x['setor'])}. Saldo PPN {n0(x['ppn_awal'])} + {n0(x['ppn_k'])} − {n0(x['ppn_m'])} − {n0(x['setor'])} = **{n0(x['ppn_akhir'])}**.")
    w(f"- Utang PPh {n0(x['pph_awal'])} + {n0(x['pph'])} − {n0(x['pph25'])} = **{n0(x['pph_akhir'])}**.")
    w(f"- Piutang " + '; '.join(f"{c} {n0(x['piut'][c])}" for c in C) + f"; cadangan {n0(sum(x['ckpn'].values()))}. Utang usaha = {n0(x['beli_b'])} × 1,033 × 14 ÷ {D} = {n0(x['ub'])}. Utang lain = {n0(x['dasar_lain'])} × 1,033 × 20 ÷ {D} = {n0(x['ul'])}. Akrual = ({n0(x['ga_tot'])} + {n0(x['pool_tunai'])}) × 5 ÷ {D} = {n0(x['akr'])}.")
    w(f"- Aset modal kerja {n0(x['mka'])} (piutang − cadangan + persediaan bersih + uang muka penangkar {n0(x['um_pr'])} + uang muka pemasok {n0(x['umpk'])} + prepaid {n0(x['prepaid'])}). Liabilitas modal kerja {n0(x['mkl'])} (termasuk PPN dan PPh bertanda, THR {n0(x['thr'])}, bonus {n0(x['bon'])}, imbalan {n0(x['imb'])}, provisi {n0(x['prov'])}, uang muka pelanggan {n0(sum(x['ump'].values()))}).")
    w()
    w('**Arus kas dan neraca (K-102, K-103).**')
    w(f"- Operasi = laba bersih {n0(x['lb'])} + penyusutan {n0(x['peny_tot'])} + pajak tangguhan {n0(x['b_pt'])} − laba lepas {n0(x['laba_lepas'])} − Δaset MK {n0(x['mka'] - x['mka0'])} + Δliab MK {n0(x['mkl'] - x['mkl0'])} − ukur ulang {n0(x['ukur'])} = **{n0(x['op'])}**.")
    w(f"- Investasi = {n0(x['hasil'])} − {n0(x['capex'])} = **{n0(x['inv'])}**. Pendanaan sebelum RK = −angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} − dividen {n0(x['div'])} = {n0(x['fin0'])}.")
    w(f"- Kas sebelum RK {n0(x['kas_pre'])} vs minimum {n0(x['kas_min'])}: RK {n0(x['rv'])}; pendanaan **{n0(x['fin'])}**. Kas akhir {n0(x['kas0'])} + {n0(x['op'] + x['inv'] + x['fin'])} = **{n0(x['kas'])}** (sama dengan kas metode langsung {n0(x['kas_langsung'])}).")
    w(f"- Aset tetap {n0(x['fa_h'])} − akum {n0(x['fa_ak'])}, AdP {n0(x['adp'])}, aset hak guna {n2(x['rou'])}, pajak tangguhan {n0(x['pt'])}. **Jumlah aset {n0(x['aset'])}**; liabilitas {n0(x['liab'])} (MK + KI {n0(x['ki'])} + RK {n0(x['rk'])} + sewa {n2(x['liab_sewa'])}); ekuitas {n0(x['ek'])} (modal {n0(x['modal'])} + saldo laba {n0(x['sl'])} + OCI {n0(x['akum_oci'])}). Liabilitas + ekuitas = {n0(x['liab'] + x['ek'])}.")
    w()
w('## 4. Pemeriksaan sendiri')
w()
w('Neraca pembuka: aset ' + n0(OPEN['aset']) + ' = liabilitas ' + n0(OPEN['liab']) + ' + ekuitas ' + n0(OPEN['ek']) + '; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`.')
tb(['Bulan', 'Jumlah aset', 'Liabilitas + ekuitas', 'Kas awal + arus kas bersih', 'Kas akhir'],
   [[NB[t], n0(R[t]['aset']), n0(R[t]['liab'] + R[t]['ek']), n0(R[t]['kas0'] + R[t]['op'] + R[t]['inv'] + R[t]['fin']), n0(R[t]['kas'])] for t in T])
w(f'Semua {len(periksa())} identitas di `hitung.py` (neraca, kas tidak langsung = kas langsung, mutasi unit dan Rp tiap produk, kg dibeli = layak + diklaim + susut proses, pool = alokasi + menganggur, bagian bertarif teralokasi habis, SDM langsung = upah produk) bernilai nol pada pecahan penuh. Neraca saldo akhir dari baris `AKUN:` (tanpa SALDO_LABA dan tanpa IDLE, yang merupakan reklasifikasi) + saldo laba awal − dividen berjumlah nol tiap bulan. Kontrol O.2: jumlah akun neraca termasuk `SALDO_LABA` nol tiap bulan; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
