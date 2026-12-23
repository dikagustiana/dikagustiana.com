# Membangkitkan KUNCI.md OPS-29 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops29/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def per3(id_, idx=''): return ' / '.join(q(v(id_, idx, t)) for t in T)

w('# KUNCI OPS-29: distributor farmasi dan alat kesehatan (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip `skenario_ops29/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` OPS-29 dan `masukan/` apa adanya, tanpa melihat registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = ribuan.')
w()
w('## 1. Cerita bisnis')
w()
w('Distributor rekaan membeli empat kelompok barang (obat keras, obat bebas, alat kesehatan, produk rantai dingin) dari dua prinsipal (prinsipal obat, prinsipal alat kesehatan; produk rantai dingin 70/30) dan menjualnya ke tiga kanal: apotek, rumah sakit dan klinik, toko obat dan e-katalog. Sebagian pesanan tertahan batas kredit pelanggan dan hilang. Gudang (termasuk ruang pendingin) melayani lima aktivitas; armada sendiri mengantar ke apotek seluruhnya, ke rumah sakit 80%, ke toko obat 40%, sisanya pihak ketiga. Prinsipal memberi rabat atas pencapaian target, insentif per unit, kompensasi penurunan harga (obat bebas, Februari), dan menerima klaim barang kurang atau rusak; sebagian klaim ditolak. Alat kesehatan dan produk rantai dingin sebagian dibiayai fasilitas persediaan.')
w()
w('Januari dan Februari padat (ambil dan kemas di atas kapasitas normal), Maret turun tajam sehingga timbul beban kapasitas menganggur. Ruang pendingin tambahan dibangun Januari–Februari dan siap Februari; sewa gudang transit (PSAK 116, tujuan PABRIK) mulai Februari; kendaraan lama dilepas Maret; THR dan dividen dibayar Maret; rekening koran menjaga kas minimum 300 juta.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], q(v('L1.1.HARI_LIBUR', '', t)), q(HK[t]), pc(v('L1.1.INFLASI', '', t)), q(IINF[t]), pc(v('L1.1.NAIK_UPAH', '', t)), q(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong; tidak ada valuta asing.')
w()
w('### Penjualan (K-10..K-14)')
tb(['Produk', 'Kanal', 'Unit dipesan J/F/M', 'Pemenuhan stok', 'Ditahan kredit', 'Harga daftar J/F/M', 'Diskon', 'Promo', 'Retur (3 alasan)'],
   [[p, c, per3('L3.OPS29.UNIT_PESAN', ix(p=p, c=c)), pc(v('L3.OPS29.PEMENUHAN_STOK', ix(p=p))), pc(v('L3.OPS29.PORSI_TAHAN_KREDIT', ix(c=c))),
     per3('L3.OPS29.HARGA_DAFTAR', ix(p=p, c=c)), pc(v('L3.OPS29.DISKON_PELANGGAN', ix(p=p, c=c))), pc(v('L2.E1.PROMO_PCT', ix(p=p, c=c))),
     ' + '.join(pc(v('L3.OPS29.RETUR_ALASAN_%d' % k_, ix(p=p, c=c))) for k_ in (1, 2, 3))] for p in P for c in C])
w('Porsi retur layak jual: ' + '; '.join(f"{p} {pc(v('L3.OPS29.LAYAK_JUAL_PCT', ix(p=p)))}" for p in P) + '. Komisi saluran toko obat dan e-katalog 1,5% dari pendapatan neto kanal.')
w()
w('### Pengiriman dan jam awak (K-15a, K-15b)')
tb(['Kanal', 'Ukuran drop', 'Porsi armada sendiri', 'Titik per rute', 'Kapasitas muat', 'Km per rute', 'Liter per km', 'Perawatan per km', 'Tol per trip', 'Jasa angkut per unit', 'Jam awak per trip'],
   [[c, q(v('L2.E1.UKURAN_DROP', ix(c=c))), pc(v('L3.OPS29.PORSI_ARMADA_SENDIRI', ix(c=c))), q(v('L3.OPS29.DROP_RUTE', ix(c=c))),
     q(v('L2.E1.KAP_MUAT', ix(c=c))), q(v('L3.OPS29.KM_RUTE', ix(c=c))), q(v('L3.OPS29.BBM_KM', ix(c=c))), n0(v('L2.E1.PERAWATAN_KM', ix(c=c))),
     n0(v('L3.OPS29.TOL_PER_TRIP', ix(c=c))), n0(v('L2.E1.TARIF_ANGKUT', ix(c=c))), q(v('L3.OPS29.JAM_TRIP', ix(c=c)))] for c in C])
w('Harga BBM 10.000 per liter (diindeks inflasi).')
w()
w('### Pembelian dan persediaan (K-24..K-28d)')
tb(['Produk', 'Tunggu + siklus + pengaman dasar', 'Stok tambahan J/F/M', 'Rusak + kurang terima', 'Opname', 'Kedaluwarsa', 'Harga faktur J/F/M', 'Diskon on-faktur', 'Angkut masuk', 'Insentif/unit', 'Klaim rusak diterima', 'Umur lama × NRV', 'Dibiayai'],
   [[p, f"{q(v('L3.OPS29.LEAD_TIME_PRINSIPAL', ix(p=p)))} + {q(v('L3.OPS29.SIKLUS_PESAN_SKU', ix(p=p)))} + {q(v('L3.OPS29.HARI_PENGAMAN_DASAR', ix(p=p)))}",
     per3('L3.OPS29.HARI_STOK_TAMBAH', ix(p=p)), f"{pc(v('L3.OPS29.RUSAK_TERIMA_PCT', ix(p=p)))} + {pc(v('L3.OPS29.KURANG_TERIMA_PCT', ix(p=p)))}",
     pc(v('L3.OPS29.SELISIH_OPNAME_PCT', ix(p=p))), pc(v('L3.OPS29.HAPUS_KADALUWARSA', ix(p=p))), per3('L3.OPS29.HARGA_FAKTUR', ix(p=p)),
     pc(v('L3.OPS29.DISKON_ONFAKTUR', ix(p=p))), n0(v('L3.OPS29.ANGKUT_MASUK_UNIT', ix(p=p))), n0(v('L3.OPS29.INSENTIF_TARGET_UNIT', ix(p=p))),
     pc(v('L3.OPS29.KLAIM_RUSAK_DITERIMA', ix(p=p))), f"{pc(v('L3.OPS29.PORSI_UMUR_LAMA', ix(p=p)))} × {pc(v('L3.OPS29.NRV_POTONGAN', ix(p=p)))}",
     pc(v('L2.E1.PORSI_DIBIAYAI', ix(p=p)))] for p in P])
tb(['Prinsipal', 'Capai target × tarif = rabat', 'Klaim ditolak', 'Hari tagih', 'Uang muka (saldo akhir) J/F/M'],
   [[r, f"{q(v('L3.OPS29.CAPAI_TARGET', ix(r=r)))} × {pc(v('L3.OPS29.TARIF_RABAT_TARGET', ix(r=r)))} = {pc(RABAT[r])}", pc(v('L2.E1.TOLAK_PCT', ix(r=r))),
     q(v('L3.OPS29.HARI_TAGIH', ix(r=r))), per3('L2.E1.UM_PRINSIPAL', ix(r=r))] for r in RR])
w('Saldo pembuka: ' + '; '.join(f"{p} {n0(sa('L2.E1.STOK_UNIT', ix(p=p)))} unit / Rp {n0(sa('L2.E1.SALDO_DAGANG', ix(p=p)))} / penyisihan {n0(sa('L2.E1.PENYISIHAN_SALDO', ix(p=p)))}" for p in P) + f". Utang pembiayaan persediaan {n0(sa('L2.E1.SALDO_PEMBIAYAAN'))}, bunga 11% setahun.")
w()
w('### Lapis umum')
w('SDM: ' + '; '.join(f"{k} {q(v('L1.9.HC_DASAR', ix(k=k)))} orang × ({n0(v('L1.9.GAJI_POKOK', ix(k=k)))} + {n0(v('L1.9.TUNJANGAN', ix(k=k)))}), lembur {pc(v('L1.9.LEMBUR_PCT', ix(k=k)))}" for k in K) + '. THR bulan 3, bonus bulan 12 (faktor 1). BPJS Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Tarif jam harian 18.000; borongan terima 250 per unit.')
w('Beban umum dasar: sewa kantor 12 jt, telepon 2 jt, ATK 1,5 jt, profesional 10 jt, TI 4 jt; promosi 25 jt (diindeks); listing apotek 2 jt (tidak diindeks). Pool: listrik ruang pendingin 15 jt + 9.000/jam alat; air 3 jt + 1.500/jam alat; pemeliharaan alat pendingin 6 jt + 4.000/jam alat; pemeliharaan bangunan 5 jt; keamanan 7 jt; mutu 5 jt; asuransi persediaan 4 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan alat 40%. Kapasitas normal 0,85; kapasitas ruang 600.')
w('Aset: rak (PABRIK) 720 jt/akum 360 jt, 120 bln; ruang pendingin tambahan (PABRIK) capex 100 jt Jan + 250 jt Feb, siap Feb, 60 bln, sisa 30 jt; kendaraan lama (JUAL) 240 jt/akum 96 jt, 96 bln, sisa 48 jt, dilepas Mar 150 jt; peralatan kantor (UMUM) 36 jt/akum 18 jt, 36 bln. Sewa gudang transit 15 jt/bln di muka, 24 bln, 12%, mulai Feb. Kredit investasi 300 jt 12%, angsuran 10 jt/bln; rekening koran 100 jt 15%, plafon 1,5 M, kas minimum 300 jt. PPN 11%, porsi PPN masukan 90%; PPh 22%, koreksi 2 jt/bln, PPh 25 12 jt/bln; pajak tangguhan saldo 10/12/9 jt. DSO 30/60/40, DPO bahan 45, DPO lain 20, hari akrual 5, hari gaji 5, hari BPJS 10. Dividen Maret 80 jt.')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']
    w(); w(f'### {NB[t]} 2027'); w()
    w('**Penjualan (K-10..K-14).** volume = dipesan × pemenuhan stok × (1 − ditahan); kotor = volume × harga; potongan = kotor × diskon; promo = (kotor − potongan) × promo; retur = (kotor − potongan − promo) × retur.')
    tb(['Produk × kanal', 'Volume', 'Kotor', 'Potongan', 'Promo', 'Retur', 'Neto'],
       [[f'{p} × {c}', f"{q(x['rev'][(p, c)]['pesan'])} × {q(x['rev'][(p, c)]['pem'])} = {n2(x['rev'][(p, c)]['v'])}", n0(x['rev'][(p, c)]['kot']),
         n0(x['rev'][(p, c)]['pot']), n0(x['rev'][(p, c)]['promo']), n0(x['rev'][(p, c)]['ret']), n0(x['rev'][(p, c)]['neto'])] for p in P for c in C])
    w(f"Pendapatan bersih = {' + '.join(n0(x['neto_c'][c]) for c in C)} = **{n0(x['pend'])}**.")
    w()
    w('**Pengiriman (K-15a) dan jam awak (K-15b).**')
    tb(['Kanal', 'Unit terkirim', 'Titik antar', 'Trip (titik / muatan)', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Saluran'],
       [[c, n2(s2['u']), n2(s2['titik']), f"{q(s2['trip_a'])} / {q(s2['trip_b'])}", n2(s2['km']), n0(s2['bbm']), n0(s2['rawat']), n0(s2['tol']),
         n0(s2['jasa']), n0(s2['kirim']), n0(s2['saluran'])] for c, s2 in SHIP[t].items()])
    w(f"Jam awak per unit = Σ(trip × jam per trip) {n2(sum(SHIP[t][c]['jam'] for c in C))} ÷ {n2(CAP[t]['ua_s'][MK])} unit ditangani `muat dan kirim` (= bobot × unit terkirim {n2(sum(KIRIMU[t].values()))}) = {q(AWAK[t])}.")
    w()
    w('**Pembelian dan persediaan (K-24..K-28b).** target = jual bulan berikut × hari ÷ hari kalender; kebutuhan = jual − retur layak + hapus + susut + target − stok lalu; beli = kebutuhan ÷ (1 − selisih terima); biaya rata-rata = (saldo lalu + beli Rp − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).')
    tb(['Produk', 'Jual', 'Retur (layak)', 'Susut / hapus', 'Target', 'Beli unit', 'Harga perolehan', 'Beli Rp', 'Rabat', 'Klaim terima', 'Kompensasi', 'Biaya rata-rata', 'HPP barang', 'Saldo akhir Rp', 'Penyisihan'],
       [[p, n2(i_['jual']), f"{n2(i_['uret'])} ({n2(i_['layak'])})", f"{n2(i_['susut'])} / {n2(i_['hapus'])}", n2(i_['target']), n2(i_['beli']),
         n2(i_['hp']), n0(i_['beli_rp']), n0(i_['rabat']), n0(i_['klaim_rp']), n0(i_['komp']), n2(i_['avg']), n0(i_['hpp']), n0(i_['ev']), n0(i_['pen'])]
        for p, i_ in INV[t].items()])
    tb(['Prinsipal', 'Bagian porsi (klaim+rusak+insentif+komp)', 'Rabat', 'Terhitung', 'Ditolak', 'Piutang akhir', 'Uang muka'],
       [[r, n0(q_['bagi']), n0(q_['rab']), n0(q_['terhitung']), n0(q_['tolak']), n0(q_['piut']), n0(q_['um'])] for r, q_ in PRN[t].items()])
    w(f"Pembiayaan persediaan: saldo akhir {n0(FIN[t]['saldo'])}; bunga = {n0(FIN[t]['awal'])} × 11% ÷ 12 = {n0(FIN[t]['bunga'])}.")
    w()
    w('**Kapasitas (K-20..K-23, K-31).**')
    tb(['Aktivitas', 'Unit ditangani', 'Jam alat / tersedia', 'Unit / kapasitas', 'Jam orang / tersedia', 'Utilisasi'],
       [[s, n2(cap['ua_s'][s]), f"{n2(cap['jm_s'][s])} / {n2(cap['avail'][s])}", f"{n2(cap['ua_s'][s])} / {n2(cap['kapu'][s])}",
         f"{n2(cap['jo_s'][s])} / {n2(cap['jo_av'][s])}", q(cap['util'][s])] for s in S])
    w(f"Utilisasi penentu {q(cap['umax'])}, ruang {q(cap['util_ruang'])}; faktor serap = min(1; {q(cap['acuan'])} ÷ 0,85) = {q(cap['fs'])}.")
    w()
    w('**SDM (K-51..K-58).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Upah harian + borongan', 'THR', 'Bonus', 'BPJS', 'Total'],
       [[k, n0(d['dasar']), n0(d['gaji']), n0(d['upah_hb']), n0(d['thr']), n0(d['bon']), n0(d['bpjs']), n0(d['tot'])] for k, d in SD[t].items()])
    L_ = SD[t]['LANGSUNG']
    w(f"Upah harian = jam orang JAM {n2(sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM'))} × 18.000 × {q(IUPAH[t])} = {n0(L_['harian'])}; borongan = {n2(cap['ua_s']['terima'])} × 250 × {q(IUPAH[t])} = {n0(L_['borong'])}.")
    w()
    w('**Pool dan alokasi (K-29..K-34).**')
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Mengikuti kegiatan'],
       [[g, n0(c_['pool'][g]), n0(c_['var'][g]), n0(c_['tet'][g]), n0(c_['serap'][g]), n0(c_['gerak'].get(g, 0))] for g in G])
    tb(['Produk', 'Jam alat', 'Jam orang', 'Alokasi pool', 'Mengikuti kegiatan', 'Biaya gudang', 'Upah layan'],
       [[p, n2(cap['jm_p'][p]), n2(cap['jo_p'][p]), n0(CO[t][p]['ovh_alok']), n0(CO[t][p]['ovh_gerak']), n0(CO[t][p]['ovh']), n0(CO[t][p]['upah'])] for p in P])
    w(f"Beban kapasitas menganggur = {n0(c_['idle'])}.")
    w()
    w('**Laba rugi (K-37, K-44, K-45, K-100).**')
    w(f"- Beban pokok = barang {n0(x['hpp_b'])} + layan {n0(x['layan'])} + menganggur {n0(x['idle'])} + rusak {n0(x['rusak'])} + susut {n0(x['susut'])} + hapus {n0(x['hapus'])} + NRV {n0(x['b_nrv'])} + ditolak {n0(x['tolak'])} − insentif {n0(x['insentif'])} − klaim rusak {n0(x['klaim_rusak'])} = **{n0(x['hpp'])}**")
    w(f"- Beban penjualan = promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n0(x['peny_jual'])} + CKPN {n0(x['bck'])} + kirim {n0(x['kirim_e'])} + saluran {n0(x['saluran'])} = **{n0(x['bj'])}**")
    w(f"- Beban umum = GA {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n0(x['peny_umum'])} + imbalan {n0(x['imbal'])} + amortisasi {n0(PP[t]['amort'])} = **{n0(x['bu'])}**")
    w(f"- Lain-lain = laba lepas {n0(x['laba_lepas'])} + lain {n0(x['lain_in'])} − provisi {n0(x['prov_b'])} = {n0(x['lain'])}; laba usaha **{n0(x['ebit'])}**; penyusutan total {n0(x['peny_tot'])}; EBITDA {n0(x['ebitda'])}")
    w(f"- Keuangan = KI {n0(x['bunga_ki'])} + RK {n0(x['bunga_rk'])} + sewa {n0(LS[t]['bunga'])} + stok {n0(x['bunga_stok'])} − pendapatan bunga {n0(x['pdpt_bunga'])} = {n0(x['keu'])}; LSP **{n0(x['lsp'])}**")
    w(f"- PPh tahun berjalan = ({n0(x['pkp'])}) × 22% = {n0(x['pph_ytd'])}; beban kini {n0(x['pph'])}; tangguhan {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}; laba bersih **{n0(x['lb'])}**; OCI {n0(x['oci'])}")
    w()
    w('**Pajak dan modal kerja (K-80..K-96).**')
    w(f"- PPN keluaran {n0(x['ppn_k'])}; PPN masukan = (beli {n0(x['beli_b'])} + non-bahan {n0(x['dasar_lain'])} + capex {n0(x['capex'])}) × 11% × 90% = {n0(x['ppn_m'])}; setor {n0(x['setor'])}; saldo PPN {n0(x['ppn_awal'])} → **{n0(x['ppn_akhir'])}**")
    w(f"- Utang PPh {n0(x['pph_awal'])} + {n0(x['pph'])} − {n0(x['pph25'])} = **{n0(x['pph_akhir'])}**")
    w(f"- Piutang {n0(sum(x['piut'].values()))}, cadangan {n0(sum(x['ckpn'].values()))}; persediaan {n0(x['pers_bruto'])} − {n0(x['pen_akhir'])}; piutang prinsipal {n0(x['piut_pr'])}; UM prinsipal {n0(x['um_pr'])}; UM pemasok {n0(x['umpk'])}; prepaid {n0(x['prepaid'])} → aset modal kerja **{n0(x['mka'])}**")
    w(f"- Utang usaha {n0(x['ub'])}; utang lain {n0(x['ul'])}; UM pelanggan {n0(sum(x['ump'].values()))}; akrual {n0(x['akr'])}; THR {n0(x['thr'])}; gaji {n0(x['ug'])}; BPJS {n0(x['ubp'])}; bonus {n0(x['bon'])}; imbalan {n0(x['imb'])}; PPh {n0(x['pph_akhir'])}; PPN {n0(x['ppn_akhir'])}; provisi {n0(x['prov'])}; pembiayaan {n0(x['pemb'])} → liabilitas modal kerja **{n0(x['mkl'])}**")
    w()
    w('**Arus kas dan neraca (K-102, K-103).**')
    w(f"- Operasi = {n0(x['lb'])} + {n0(x['peny_tot'])} + {n0(x['b_pt'])} − {n0(x['laba_lepas'])} − ({n0(x['mka'])} − {n0(x['mka0'])}) + ({n0(x['mkl'])} − {n0(x['mkl0'])}) − {n0(x['ukur'])} = **{n0(x['op'])}**")
    w(f"- Investasi = {n0(x['hasil'])} − {n0(x['capex'])} = **{n0(x['inv'])}**; pendanaan dasar = −{n0(x['angs'])} − pokok sewa {n0(LS[t]['pokok'])} − dividen {n0(x['divd'])} = {n0(x['fin0'])}")
    w(f"- Kas sebelum revolver {n0(x['kas_pre'])}; revolver {n0(x['rv'])} (saldo {n0(x['rk'])}); pendanaan **{n0(x['fin'])}**; kas akhir {n0(x['kas0'])} + {n0(x['op'] + x['inv'] + x['fin'])} = **{n0(x['kas'])}**")
    w(f"- Aset = kas {n0(x['kas'])} + MK {n0(x['mka'])} + aset tetap neto {n0(x['fa_h'] - x['fa_ak'])} + AdP {n0(x['adp'])} + ROU {n0(x['rou'])} + pajak tangguhan {n0(x['pt'])} = **{n0(x['aset'])}**")
    w(f"- Liabilitas = MK {n0(x['mkl'])} + KI {n0(x['ki'])} + RK {n0(x['rk'])} + sewa {n0(x['liab_sewa'])} = **{n0(x['liab'])}**; ekuitas = {n0(x['modal'])} + {n0(x['sl'])} + {n0(x['akum_oci'])} = **{n0(x['ek'])}**; selisih {n0(x['aset'] - x['liab'] - x['ek'])}")
w()
w('## 4. Pemeriksaan sendiri')
w()
w(f"{len(periksa())} identitas (neraca seimbang, kas langsung = kas tidak langsung, mutasi unit dan Rp persediaan, target stok, rabat dan klaim, pool habis teralokasi + menganggur, upah layan, jam orang `muat dan kirim` = jam awak semua trip, kas = kas minimum) semuanya nol dalam pecahan penuh. Neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan.")
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
