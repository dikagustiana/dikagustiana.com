# Membangkitkan KUNCI.md OPS-27 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops27/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',')
def pc(x): return q(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def row3(label, f): return [label] + [f(t) for t in T]
H3 = ['Pos'] + [NB[t] for t in T]

w('# KUNCI OPS-27: distributor barang dagang tiga kanal (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-27 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops27/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah distributor rekaan membeli empat kelompok barang (barang cepat laku, menengah, lambat, dan proyek; satuan pak) dari dua prinsipal (utama dan pendukung), menyimpannya di satu gudang, lalu mengambil, mengemas, dan mengirimnya ke tiga kanal: toko dan pengecer (armada sendiri penuh), proyek dan kontraktor (80% armada sendiri), dan grosir (50% armada sendiri, berkomisi 1%). Sebagian pesanan tertahan karena batas kredit pelanggan dan hilang. Prinsipal memberi rabat atas pencapaian target, insentif per pak terjual, kompensasi turun harga (barang menengah, Februari), dan menerima klaim barang kurang atau rusak; sebagian klaim ditolak. Barang lambat dan barang proyek dibiayai sebagian oleh fasilitas pembiayaan persediaan.')
w()
w('Januari gudang sudah di atas kapasitas normal (faktor serap 1); Februari perusahaan menambah hari stok barang cepat laku (stok tambahan 5 hari) sehingga pembelian naik dan utilisasi gudang tetap di atas normal (faktor serap 1); Maret permintaan turun dan muncul beban kapasitas menganggur. Rak tambahan gudang dibelanjakan Januari dan Februari, siap Februari; gudang transit disewa mulai Februari; kendaraan operasional lama dilepas Maret; THR dan dividen dibayar Maret; rekening koran menjaga kas minimum 300 juta.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], DAYS[t] - HK[t], HK[t], pc(g('L1.1.INFLASI', '', t)), q(IINF[t], 8), pc(g('L1.1.NAIK_UPAH', '', t)), q(IUPAH[t])] for t in T])
w('Input skenario L1.17, valuta asing, blok K-17 (jasa, garansi, transfer internal, biaya proses), pengiriman dan komisi lapis umum: kosong (nol).')
w()
w('### Penjualan (K-10..K-14)')
tb(['Produk', 'Kanal', 'Dipesan Jan / Feb / Mar', 'Pemenuhan stok', 'Ditahan kredit', 'Harga daftar', 'Diskon', 'Promo', 'Retur (3 alasan)'],
   [[p, c, ' / '.join(n0(REV[t][(p, c)]['pesan']) for t in T), pc(g('L3.OPS27.PEMENUHAN_STOK', ix(p=p))),
     pc(g('L3.OPS27.PORSI_TAHAN_KREDIT', ix(c=c))), ' / '.join(n0(REV[t][(p, c)]['h']) for t in T) if len({REV[t][(p, c)]['h'] for t in T}) > 1 else n0(REV[T[0]][(p, c)]['h']),
     pc(REV[T[0]][(p, c)]['dpct']), pc(REV[T[0]][(p, c)]['ppct']), pc(REV[T[0]][(p, c)]['rpct'])] for p in P for c in C])
w('Porsi retur layak jual kembali: ' + ', '.join(f"{p} {pc(g('L3.OPS27.LAYAK_JUAL_PCT', ix(p=p)))}" for p in P) + '.')
w()
w('### Pengiriman (K-15a, K-15b)')
tb(['Kanal', 'Pesanan Jan / Feb / Mar', 'Porsi armada sendiri', 'Titik per rute', 'Km per rute', 'Liter per km', 'Perawatan per km', 'Tol per trip', 'Kapasitas kg', 'Tarif angkut per kg', 'Jam awak per trip'],
   [[c, ' / '.join(n0(SHIP[t][c]['pes']) for t in T), pc(SHIP[T[0]][c]['ps']), n0(SHIP[T[0]][c]['drop']), n0(g('L3.OPS27.KM_RUTE', ix(c=c))),
     q(g('L3.OPS27.BBM_KM', ix(c=c))), n0(g('L2.E1.PERAWATAN_KM', ix(c=c))), n0(g('L3.OPS27.TOL_PER_TRIP', ix(c=c))),
     n0(g('L3.OPS27.KAP_KG_ARMADA', ix(c=c))), n0(g('L3.OPS27.TARIF_KG_ANGKUT', ix(c=c))), n0(SHIP[T[0]][c]['jam_trip'])] for c in C])
w('Harga BBM Rp 10.000 per liter (harga Desember 2026, diindeks inflasi). Berat per pak: ' + ', '.join(f"{p} {n0(g('L3.OPS27.BERAT_UNIT', ix(p=p)))} kg" for p in P) + '.')
w()
w('### Gudang (K-20..K-23, K-29..K-31)')
tb(['Aktivitas', 'Basis upah', 'Shift', 'Jam/shift', 'Lini', 'Henti', 'Unit/jam/lini', 'Orang/lini', 'Bobot masuk', 'Bobot keluar', 'Bobot retur'],
   [[s, BASIS[s], n0(g('L2.E1.SHIFT', ix(s=s))), n0(g('L2.E1.JAM_SHIFT', ix(s=s))), n0(g('L2.E1.LINI', ix(s=s))), pc(g('L2.E1.HENTI_PCT', ix(s=s))),
     n0(g('L2.E1.KAP_JAM', ix(s=s))), n0(g('L2.E1.ORANG_PER_LINI', ix(s=s))), q(g('L2.E1.BOBOT_MASUK', ix(s=s))),
     q(g('L2.E1.BOBOT_KELUAR', ix(s=s))), q(g('L2.E1.BOBOT_RETUR', ix(s=s)))] for s in S])
w('Tarif borongan `terima` Rp 250 per unit ditangani, tarif jam harian Rp 18.000 (keduanya diindeks upah). Kapasitas ruang 900, kapasitas normal 85%. Pool dasar (harga Des 2026): listrik 12 jt, air 3 jt, pemeliharaan alat 5 jt, pemeliharaan bangunan 5 jt, keamanan 7 jt, mutu 3 jt, asuransi persediaan 3,5 jt; tarif per jam alat: listrik 8.000, air 1.500, pemeliharaan alat 5.000. Porsi variabel: SDM tidak langsung 20%, listrik 60%, air 50%, pemeliharaan alat 40%.')
w()
w('### Pembelian dan prinsipal (K-24..K-28d)')
tb(['Produk', 'Stok awal', 'Saldo awal Rp', 'Hari tunggu+siklus+pengaman Jan/Feb/Mar', 'Selisih terima', 'Opname', 'Hapus', 'Harga beli Jan/Feb/Mar', 'Ongkos masuk', 'Porsi utama/pendukung', 'Insentif/pak', 'Klaim rusak diterima', 'Umur lama × NRV', 'Dibiayai'],
   [[p, n0(sa('L2.E1.STOK_UNIT', ix(p=p))), n0(sa('L2.E1.SALDO_DAGANG', ix(p=p))), ' / '.join(n0(INV[t][p]['hari']) for t in T),
     pc(INV[T[0]][p]['sel_terima']), pc(g('L3.OPS27.SELISIH_OPNAME_PCT', ix(p=p))), pc(g('L2.E1.HAPUS_PCT', ix(p=p))),
     ' / '.join(n0(g('L2.E1.HARGA_LOKAL', ix(p=p), t)) for t in T), n0(g('L2.E1.ONGKOS_MASUK', ix(p=p))),
     ' / '.join(pc(PORSI_PR[(p, r)]) for r in RR), n0(g('L3.OPS27.INSENTIF_TARGET_UNIT', ix(p=p))),
     pc(g('L3.OPS27.KLAIM_RUSAK_DITERIMA', ix(p=p))), f"{pc(INV[T[0]][p]['umur_lama'])} × {pc(INV[T[0]][p]['nrv'])}",
     pc(g('L2.E1.PORSI_DIBIAYAI', ix(p=p)))] for p in P])
w('Persen rabat: ' + '; '.join(f"{r} {q(g('L3.OPS27.CAPAI_TARGET', ix(r=r)))} × {pc(g('L3.OPS27.TARIF_RABAT_TARGET', ix(r=r)))} = {pc(RABAT_R[r])}" for r in RR)
  + '. Klaim ditolak: utama 5%, pendukung 10%; hari tagih 45 dan 30. Uang muka prinsipal utama 40 / 50 / 30 jt. Bunga pembiayaan 11% setahun. Kompensasi turun harga barang menengah Februari Rp 1.000 per pak stok awal bulan.')
w()
w('Lapis umum (SDM, aset, sewa, prepaid, provisi, pendanaan, pajak, modal kerja) memakai isian `masukan/isian.csv` apa adanya; angka-angkanya muncul di langkah hitung di bawah.')
w()

# ------------------------------------------------------------------ langkah hitung engine
w('## 3. Langkah hitung engine per bulan')
for t in T:
    w(); w(f'### {NB[t]} ({t})'); w()
    w('**K-10..K-14 penjualan per produk × kanal**'); w()
    tb(['Produk', 'Kanal', 'Volume jual = dipesan × pemenuhan', 'Kotor', 'Potongan', 'Promo', 'Retur', 'Neto'],
       [[p, c, f"{n0(v['pesan'])} × {q(v['pem'])} = {q(v['v'], 4)}", n0(v['kot']), n0(v['pot']), n0(v['promo']), n0(v['ret']), n0(v['neto'])]
        for p in P for c in C for v in [REV[t][(p, c)]]])
    w('**K-15, K-15a, K-15b pengiriman per kanal**'); w()
    tb(['Kanal', 'Unit terkirim', 'Berat rata (kg)', 'Muat (unit)', 'Trip = max(titik, muatan)', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Biaya saluran'],
       [[c, q(s_['u'], 4), q(s_['berat'], 4), q(s_['muat'], 4), f"max({q(s_['trip_a'], 4)}; {q(s_['trip_b'], 4)}) = {q(s_['trip'], 4)}", q(s_['km'], 2),
         n0(s_['bbm']), n0(s_['rawat']), n0(s_['tol']), n0(s_['jasa']), n0(s_['kirim']), n0(s_['saluran'])] for c in C for s_ in [SHIP[t][c]]])
    w(f"Jam awak per unit = Σ(trip × jam per trip) {q(sum(SHIP[t][c]['jam_awak'] for c in C), 4)} ÷ Σ unit ditangani `muat dan kirim` {q(CAP[t]['ua_s']['muat dan kirim'], 4)} (= bobot × unit terkirim {q(sum(KIRIMU[t].values()), 4)}) = {q(AWAK[t], 8)}."); w()
    w('**K-24..K-28 persediaan per produk**'); w()
    tb(['Produk', 'Stok lalu', 'Terjual', 'Retur (layak)', 'Susut + hapus', 'Target = jual berikut × hari ÷ hari kal.', 'Beli = butuh ÷ faktor terima', 'Stok akhir', 'Harga perolehan', 'Pembelian Rp', 'Rabat', 'Klaim terima', 'Kompensasi', 'Biaya rata-rata', 'HPP barang', 'Saldo Rp', 'Penyisihan'],
       [[p, q(v['su'], 4), q(v['jual'], 4), f"{q(v['uret'], 4)} ({q(v['layak'], 4)})", q(v['susut'] + v['hapus'], 4),
         f"{q(v['jual_n'], 4)} × {n0(v['hari'])} ÷ {DAYS[t]} = {q(v['target'], 4)}", f"{q(v['butuh'], 4)} ÷ {q(v['ft'])} = {q(v['beli'], 4)}",
         q(v['akhir'], 4), n0(v['hp']), n0(v['beli_rp']), n0(v['rabat']), n0(v['klaim_rp']), n0(v['komp']), n2(v['avg']), n0(v['hpp']),
         n0(v['ev']), n0(v['pen'])] for p in P for v in [INV[t][p]]])
    tb(['Prinsipal', 'Bagian porsi (klaim, rusak, insentif, kompensasi)', 'Pembelian berporsi × rabat', 'Terhitung', 'Ditolak', 'Piutang akhir', 'Uang muka'],
       [[r, n0(d['bagi']), f"{n0(d['beli_r'])} × {pc(RABAT_R[r])} = {n0(d['rab'])}", n0(d['terhitung']), n0(d['tolak']), n0(d['piut']), n0(d['um'])]
        for r in RR for d in [PRN[t][r]]])
    w(f"K-28d: utang pembiayaan akhir = {n0(FIN[t]['saldo'])}; bunga = {n0(FIN[t]['awal'])} × 11% ÷ 12 = {n0(FIN[t]['bunga'])}."); w()
    cap = CAP[t]
    w('**K-20..K-23 kapasitas**'); w()
    tb(['Aktivitas', 'Unit ditangani', 'Jam tersedia', 'Jam alat', 'Jam orang', 'Jam orang tersedia', 'Rasio alat / unit / orang', 'Utilisasi'],
       [[s, q(cap['ua_s'][s], 4), q(cap['avail'][s], 2), q(cap['jm_s'][s], 4), q(cap['jo_s'][s], 4), n0(cap['jo_av'][s]),
         f"{q(cap['r1'][s], 4)} / {q(cap['r2'][s], 4)} / {q(cap['r3'][s], 4)}", q(cap['util'][s], 6)] for s in S])
    w(f"Utilisasi penentu {q(cap['umax'], 6)} (`{cap['s_max']}`); utilisasi ruang {q(cap['ruang'], 4)} ÷ 900 = {q(cap['util_ruang'], 6)}; faktor serap = min(1; {q(cap['acuan'], 6)} ÷ 0,85) = {q(cap['fs'], 6)}."); w()
    c_ = CO[t]['_']
    w('**K-29..K-34 pool dan alokasi**'); w()
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Mengikuti kegiatan'],
       [[g_, n0(c_['pool'][g_]), n0(c_['var'][g_]), n0(c_['tet'][g_]), n0(c_['serap'][g_]), n0(c_['gerak'].get(g_, 0))] for g_ in G])
    w(f"Beban kapasitas menganggur = {n0(c_['idle'])}."); w()
    tb(['Produk', 'Jam alat', 'Jam orang', 'Upah layan langsung', 'Alokasi pool', 'Mengikuti kegiatan', 'Biaya gudang'],
       [[p, q(cap['jm_p'][p], 4), q(cap['jo_p'][p], 4), n0(CO[t][p]['upah']), n0(CO[t][p]['ovh_alok']), n0(CO[t][p]['ovh_gerak']), n0(CO[t][p]['ovh'])] for p in P])
    Lg = SD[t]['LANGSUNG']
    w(f"K-52: upah harian = jam orang JAM {q(sum(cap['jo_s'][s] for s in S if BASIS[s] == 'JAM'), 4)} × 18.000 × {q(IUPAH[t])} = {n0(Lg['harian'])}; borongan = {q(cap['ua_s']['terima'], 4)} × 250 × {q(IUPAH[t])} = {n0(Lg['borong'])}."); w()

# ------------------------------------------------------------------ SDM, aset, sewa
w('## 4. Lapis umum: SDM, aset, sewa, biaya dibayar di muka')
w()
tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji (+lembur)', 'Upah harian+borongan', 'THR', 'Bonus', 'BPJS', 'Total per bulan'],
   [[k, n0(SD[T[0]][k]['hc']), n0(SD[T[0]][k]['dasar']), n0(SD[T[0]][k]['gaji']), ' / '.join(n0(SD[t][k]['upah_hb']) for t in T),
     n0(SD[T[0]][k]['thr']), n0(SD[T[0]][k]['bon']), n0(SD[T[0]][k]['bpjs']), ' / '.join(n0(SD[t][k]['tot']) for t in T)] for k in K])
w('THR dibayar Maret: saldo awal + akrual tiga bulan; bonus diakru (dibayar bulan 12). Utang gaji = (gaji + upah harian) × 5 ÷ hari kalender; utang BPJS = iuran × 10 ÷ hari kalender.')
w()
tb(['Aset', 'Tujuan'] + [f'Peny. {NB[t]}' for t in T] + ['Catatan'],
   [[a, AS[a]['tuj']] + [n0(FA[t][a]['peny']) for t in T] +
    ['; '.join(s for s in [f"capex {NB[t]} {n0(FA[t][a]['capex'])}" for t in T if FA[t][a]['capex']] +
               [f"lepas {NB[t]}: hasil {n0(FA[t][a]['hasil'])} − NBV {n0(FA[t][a]['lepas_h'] - FA[t][a]['lepas_ak'])} = laba {n0(FA[t][a]['laba'])}" for t in T if FA[t][a]['lepas_h']])]
    for a in A])
w(f"Sewa gudang transit (PABRIK): nilai kini = 15.000.000 × [1 − 1,01^−24] ÷ 0,01 × 1,01 = {n2(PV)}; penyusutan hak guna {n2(PV / SEWA_MASA)} per bulan masuk pool penyusutan.")
tb(H3, [row3('Bunga sewa', lambda t: n0(LS[t]['bunga'])), row3('Pembayaran', lambda t: n0(LS[t]['bayar'])),
        row3('Liabilitas akhir', lambda t: n0(LS[t]['liab'])), row3('Aset hak guna akhir', lambda t: n0(LS[t]['rou'])),
        row3('Amortisasi prepaid', lambda t: n0(PP[t]['amort'])), row3('Saldo prepaid', lambda t: n0(PP[t]['akhir']))])

# ------------------------------------------------------------------ laporan
w('## 5. Laba rugi')
w()
tb(H3, [
    row3('Pendapatan bersih (Σ neto)', lambda t: n0(R[t]['pend'])),
    row3('  HPP barang', lambda t: n0(R[t]['hpp_b'])), row3('  + biaya gudang dan layan', lambda t: n0(R[t]['layan'])),
    row3('  + kapasitas menganggur', lambda t: n0(R[t]['idle'])),
    row3('  + rusak retur + susut + hapus', lambda t: n0(R[t]['rusak'] + R[t]['susut'] + R[t]['hapus'])),
    row3('  + beban (pemulihan) NRV', lambda t: n0(R[t]['b_nrv'])), row3('  + klaim ditolak', lambda t: n0(R[t]['tolak'])),
    row3('  − insentif − klaim rusak', lambda t: n0(-(R[t]['insentif'] + R[t]['klaim_rusak']))),
    row3('Beban pokok penjualan', lambda t: n0(R[t]['hpp'])), row3('Laba kotor', lambda t: n0(R[t]['pend'] - R[t]['hpp'])),
    row3('  promosi (dasar × indeks)', lambda t: n0(R[t]['promosi'])), row3('  listing', lambda t: n0(R[t]['listing'])),
    row3('  SDM JUAL', lambda t: n0(SD[t]['JUAL']['tot'])), row3('  penyusutan JUAL', lambda t: n0(R[t]['peny_jual'])),
    row3('  beban kerugian piutang', lambda t: n0(R[t]['bck'])), row3('  biaya kirim engine', lambda t: n0(R[t]['kirim_e'])),
    row3('  biaya saluran', lambda t: n0(R[t]['saluran'])),
    row3('Beban penjualan', lambda t: n0(R[t]['bj'])),
    row3('  beban umum tunai (5 pos × indeks)', lambda t: n0(R[t]['ga_tot'])), row3('  SDM UMUM', lambda t: n0(SD[t]['UMUM']['tot'])),
    row3('  penyusutan UMUM', lambda t: n0(R[t]['peny_umum'])), row3('  imbalan kerja', lambda t: n0(R[t]['imbal'])),
    row3('  amortisasi prepaid', lambda t: n0(PP[t]['amort'])),
    row3('Beban umum', lambda t: n0(R[t]['bu'])),
    row3('Lain-lain (laba lepas + lain − provisi)', lambda t: f"{n0(R[t]['laba_lepas'])} + {n0(R[t]['lain_in'])} − {n0(R[t]['prov_b'])} = {n0(R[t]['lain'])}"),
    row3('Laba usaha', lambda t: n0(R[t]['ebit'])), row3('Penyusutan total', lambda t: n0(R[t]['peny_tot'])),
    row3('EBITDA', lambda t: n0(R[t]['ebitda'])),
    row3('Beban keuangan (KI + RK + sewa + stok − bunga)', lambda t: f"{n0(R[t]['bunga_ki'])} + {n0(R[t]['bunga_rk'])} + {n0(LS[t]['bunga'])} + {n0(R[t]['bunga_stok'])} − {n0(R[t]['pdpt_bunga'])} = {n0(R[t]['keu'])}"),
    row3('Laba sebelum pajak', lambda t: n0(R[t]['lsp'])),
    row3('PPh tahun berjalan = max(0; LSP kum. + koreksi kum.) × 22%', lambda t: f"{n0(R[t]['pkp'])} × 22% = {n0(R[t]['pph_ytd'])}"),
    row3('Beban pajak kini', lambda t: n0(R[t]['pph'])), row3('Beban pajak tangguhan (saldo lalu − saldo)', lambda t: f"{n0(R[t]['pt0'])} − {n0(R[t]['pt'])} = {n0(R[t]['b_pt'])}"),
    row3('Laba bersih', lambda t: n0(R[t]['lb'])), row3('OCI (− pengukuran kembali)', lambda t: n0(R[t]['oci'])),
    row3('Laba komprehensif', lambda t: n0(R[t]['lb'] + R[t]['oci']))])

w('## 6. Pajak, modal kerja, neraca, arus kas')
w()
tb(H3, [
    row3('PPN keluaran = Σ neto × 11%', lambda t: n0(R[t]['ppn_k'])),
    row3('Dasar pembelian non-bahan', lambda t: f"GA {n0(R[t]['ga_tot'])} + pool tunai {n0(R[t]['pool_tunai'])} + promosi {n0(R[t]['promosi'])} + listing {n0(R[t]['listing'])} + engine {n0(R[t]['jual_engine'])} = {n0(R[t]['dasar_lain'])}"),
    row3('PPN masukan = (beli + non-bahan + capex) × 11% × 90%', lambda t: f"({n0(R[t]['beli_b'])} + {n0(R[t]['dasar_lain'])} + {n0(R[t]['capex'])}) × 0,099 = {n0(R[t]['ppn_m'])}"),
    row3('Setoran (kurang bayar bulan lalu)', lambda t: n0(R[t]['setor'])), row3('Saldo PPN bertanda', lambda t: n0(R[t]['ppn_akhir'])),
    row3('Utang PPh = awal + kini − PPh 25', lambda t: f"{n0(R[t]['pph_awal'])} + {n0(R[t]['pph'])} − {n0(R[t]['pph25'])} = {n0(R[t]['pph_akhir'])}"),
    row3('Piutang usaha (neto × 1,11 × DSO ÷ hari)', lambda t: n0(sum(R[t]['piut'].values()))),
    row3('Cadangan kerugian', lambda t: n0(sum(R[t]['ckpn'].values()))),
    row3('Persediaan bruto − penyisihan', lambda t: f"{n0(R[t]['pers_bruto'])} − {n0(R[t]['pen_akhir'])} = {n0(R[t]['pers'])}"),
    row3('Piutang + uang muka prinsipal', lambda t: f"{n0(R[t]['piut_pr'])} + {n0(R[t]['um_pr'])}"),
    row3('Uang muka pemasok; prepaid', lambda t: f"{n0(R[t]['umpk'])}; {n0(R[t]['prepaid'])}"),
    row3('Aset modal kerja', lambda t: n0(R[t]['mka'])),
    row3('Utang usaha = beli × 1,099 × 20 ÷ hari', lambda t: n0(R[t]['ub'])),
    row3('Utang lain = non-bahan × 1,099 × 20 ÷ hari', lambda t: n0(R[t]['ul'])),
    row3('Akrual = (GA + pool tunai) × 5 ÷ hari', lambda t: n0(R[t]['akr'])),
    row3('Uang muka pelanggan', lambda t: n0(sum(R[t]['ump'].values()))),
    row3('Utang THR / gaji / BPJS / bonus', lambda t: f"{n0(R[t]['thr'])} / {n0(R[t]['ug'])} / {n0(R[t]['ubp'])} / {n0(R[t]['bon'])}"),
    row3('Liabilitas imbalan; provisi', lambda t: f"{n0(R[t]['imb'])}; {n0(R[t]['prov'])}"),
    row3('Utang pembiayaan persediaan', lambda t: n0(R[t]['pemb'])),
    row3('Liabilitas modal kerja (termasuk PPN dan PPh bertanda)', lambda t: n0(R[t]['mkl'])),
    row3('Aset tetap neto + AdP + hak guna', lambda t: f"{n0(R[t]['fa_h'] - R[t]['fa_ak'])} + {n0(R[t]['adp'])} + {n0(R[t]['rou'])}"),
    row3('Pajak tangguhan (bertanda)', lambda t: n0(R[t]['pt'])),
    row3('Jumlah aset', lambda t: n0(R[t]['aset'])),
    row3('Pinjaman KI + rekening koran; liabilitas sewa', lambda t: f"{n0(R[t]['ki'])} + {n0(R[t]['rk'])}; {n0(R[t]['liab_sewa'])}"),
    row3('Jumlah liabilitas', lambda t: n0(R[t]['liab'])),
    row3('Ekuitas = modal + saldo laba + OCI', lambda t: f"{n0(R[t]['modal'])} + {n0(R[t]['sl'])} + {n0(R[t]['akum_oci'])} = {n0(R[t]['ek'])}"),
    row3('Arus kas operasi', lambda t: f"LB {n0(R[t]['lb'])} + peny {n0(R[t]['peny_tot'])} + PT {n0(R[t]['b_pt'])} − lepas {n0(R[t]['laba_lepas'])} − ΔMKA {n0(R[t]['mka'] - R[t]['mka0'])} + ΔMKL {n0(R[t]['mkl'] - R[t]['mkl0'])} − ukur {n0(R[t]['ukur'])} = {n0(R[t]['op'])}"),
    row3('Arus kas investasi', lambda t: n0(R[t]['inv'])),
    row3('Pendanaan sebelum RK', lambda t: n0(R[t]['fin0'])),
    row3('Kas sebelum RK → tarik (lunasi) RK', lambda t: f"{n0(R[t]['kas_pre'])} → {n0(R[t]['rv'])}"),
    row3('Arus kas pendanaan', lambda t: n0(R[t]['fin'])),
    row3('Kas akhir = awal + bersih', lambda t: f"{n0(R[t]['kas0'])} + {n0(R[t]['op'] + R[t]['inv'] + R[t]['fin'])} = {n0(R[t]['kas'])}")])

w('## 7. Pemeriksaan sendiri')
w()
tb(H3, [row3('Jumlah aset', lambda t: n0(R[t]['aset'])), row3('Liabilitas + ekuitas', lambda t: n0(R[t]['liab'] + R[t]['ek'])),
        row3('Kas akhir (tidak langsung)', lambda t: n0(R[t]['kas'])), row3('Kas akhir (metode langsung)', lambda t: n0(R[t]['kas_langsung']))])
w(f"Neraca pembuka: aset {n0(OPEN['aset'])} = liabilitas {n0(OPEN['liab'])} + ekuitas {n0(OPEN['ek'])}; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`. ")
w(f"Identitas yang diuji skrip (semua selisih tepat nol dalam pecahan): {len(periksa())} butir, termasuk mutasi unit persediaan, saldo Rp = stok × biaya rata-rata, pool habis teralokasi + beban menganggur, upah langsung habis teralokasi, klaim terhitung = komponennya, jam orang `muat dan kirim` = jam awak semua trip, dan neraca saldo dari baris `AKUN:` berjumlah nol tiap bulan (tanpa `IDLE`).")
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
