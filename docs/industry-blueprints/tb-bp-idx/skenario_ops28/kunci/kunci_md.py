# Membangkitkan KUNCI.md OPS-28 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops28/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def per3(f, d=0): return ' / '.join(fmt(f(t), d) for t in T)

w('# KUNCI OPS-28: distributor barang konsumsi dengan salesman kanvas (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan oleh penyusun kunci (skrip aritmetika `skenario_ops28/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` OPS-28 dan `masukan/` apa adanya, tanpa melihat rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma desimal, titik pemisah ribuan.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah distributor rekaan membeli empat kelompok barang konsumsi (barang cepat laku, menengah, lambat, dan promo) dari dua prinsipal (utama dan pendukung), menyimpannya di satu gudang, lalu menjual lewat tiga kanal: toko tradisional (dikunjungi 6 salesman, dikirim armada sendiri), modern trade (2 salesman, 70% armada sendiri), dan grosir dan sub-distributor (2 salesman, 50% armada sendiri, komisi saluran 1%). Pesanan lahir dari kunjungan salesman: outlet dikunjungi × effective call × unit per kunjungan. Sebagian pesanan kembali tidak terkirim; sebagian yang terkirim diretur (salah kirim, rusak, kelebihan stok).')
w()
w('Januari gudang sudah di atas kapasitas normal (faktor serap 1), Februari stok barang cepat laku dinaikkan (hari stok tambahan 5) dan barang menengah mendapat kompensasi penurunan harga Rp 1.000 per unit stok; gudang paling sibuk (faktor serap dibatasi 1). Maret kunjungan turun tajam, harga barang cepat laku naik di toko tradisional, utilisasi turun sehingga timbul beban kapasitas menganggur, THR dan dividen dibayar, kendaraan operasional lama dilepas, dan rekening koran dilunasi sebagian. Rak tambahan gudang dibelanjakan Januari dan Februari, siap Februari; gudang transit disewa mulai Februari.')
w()
w('## 2. Angka masukan pokok')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[NB[t], DAYS[t], HK[t], q(IINF[t]), q(IUPAH[t])] for t in T])
tb(['Kanal', 'Outlet dikunjungi Jan/Feb/Mar', 'Outlet berbelanja Jan/Feb/Mar', 'Salesman', 'Porsi armada sendiri', 'Unit per titik antar', 'Titik per rute', 'Kapasitas kg', 'Km per rute', 'Jam awak per trip'],
   [[c, per3(lambda t: EC[t][c]['od']), per3(lambda t: EC[t][c]['ob']), q(g('L3.OPS28.JUMLAH_SALESMAN', c=c)),
     pc(g('L3.OPS28.PORSI_ARMADA_SENDIRI', c=c)), q(g('L2.E1.UKURAN_DROP', c=c)), q(g('L3.OPS28.DROP_RUTE', c=c)),
     q(g('L3.OPS28.KAP_KG_ARMADA', c=c)), q(g('L3.OPS28.KM_RUTE', c=c)), q(g('L3.OPS28.JAM_TRIP', c=c))] for c in C])
tb(['Produk', 'Kanal', 'Unit per kunjungan efektif', 'Tidak terkirim', 'Harga daftar Jan/Feb/Mar', 'Diskon', 'Promo', 'Retur (3 alasan)'],
   [[p, c, q(REV[T[0]][(p, c)]['kpc']), pc(REV[T[0]][(p, c)]['tt']), per3(lambda t: REV[t][(p, c)]['h']), pc(REV[T[0]][(p, c)]['dpct']),
     pc(REV[T[0]][(p, c)]['ppct']), f"{pc(REV[T[0]][(p, c)]['r1'])} + {pc(REV[T[0]][(p, c)]['r2'])} + {pc(REV[T[0]][(p, c)]['r3'])} = {pc(REV[T[0]][(p, c)]['rpct'])}"]
    for p in P for c in C])
tb(['Produk', 'Stok awal (unit)', 'Saldo awal Rp', 'Harga beli prinsipal Jan/Feb/Mar', 'Ongkos masuk', 'Tunggu+siklus+pengaman Jan/Feb/Mar', 'Selisih terima', 'Opname', 'Hapus', 'Layak jual retur', 'Insentif/unit'],
   [[p, n0(sa('L2.E1.STOK_UNIT', p=p)), n0(sa('L2.E1.SALDO_DAGANG', p=p)), per3(lambda t: INV[t][p]['hb']), n0(INV[T[0]][p]['om']),
     per3(lambda t: INV[t][p]['hari']), pc(INV[T[0]][p]['sel_terima']), pc(g('L3.OPS28.SELISIH_OPNAME_PCT', p=p)),
     pc(g('L3.OPS28.HAPUS_KADALUWARSA', p=p)), pc(INV[T[0]][p]['lpct']), n0(g('L3.OPS28.INSENTIF_TARGET_UNIT', p=p))] for p in P])
w('Rabat prinsipal (K-27): ' + '; '.join(f"{r} {q(g('L3.OPS28.CAPAI_TARGET', r=r))} × {pc(g('L3.OPS28.TARIF_RABAT_TARGET', r=r))} = {pc(RABAT_R[r])}" for r in RR) + '.')
w()
w('Lapis umum: lihat `masukan/isian.csv`; ringkasnya gaji 5 kelompok (JUAL = 2 penyelia + 10 salesman), kenaikan upah 5% Januari, THR bulan 3, PPN 11% (porsi masukan 90%), PPh 22%, PPh 25 Rp 15 juta per bulan, kas minimum Rp 300 juta, plafon rekening koran Rp 500 juta, dividen Rp 100 juta di Maret.')
w()

w('## 3. Langkah hitung per bulan')
for t in T:
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']
    w(); w(f'### {NB[t]} {t[:4]}'); w()
    w('**Penjualan (K-10..K-14).**')
    tb(['Produk', 'Kanal', 'Pesanan = od × EC × u', 'Volume jual', 'Kotor', 'Potongan', 'Promo', 'Retur', 'Neto'],
       [[p, c, f"{n0(v['od'])} × {q(v['ec'])} × {q(v['kpc'])} = {n2(v['pesan'])}", f"× {q(v['pem'])} = {n2(v['v'])}",
         n0(v['kot']), n0(v['pot']), n0(v['promo']), n0(v['ret']), n0(v['neto'])] for (p, c), v in x['rev'].items()])
    w(f"Pendapatan bersih = {n0(x['pend'])}.")
    w()
    w('**Pengiriman (K-15, K-15a, K-15b).**')
    tb(['Kanal', 'Unit terkirim', 'Berat rata (kg)', 'Muat/trip (unit)', 'Trip a (titik)', 'Trip b (muatan)', 'Trip', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Biaya saluran'],
       [[c, n2(s['u']), q(s['berat']), n2(s['muat']), n2(s['trip_a']), n2(s['trip_b']), n2(s['trip']), n0(s['bbm']), n0(s['rawat']),
         n0(s['tol']), n0(s['jasa']), n0(s['kirim']), n0(s['saluran'])] for c, s in SHIP[t].items()])
    w(f"Jam awak per unit ditangani = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` = {n2(sum(SHIP[t][c]['jam'] for c in C))} ÷ {n2(CAP[t]['ua_s'][MUAT])} (= bobot × unit terkirim {n2(sum(KIRIMU[t].values()))}) = {q(JAU[t])}.")
    w()
    w('**Pembelian dan persediaan (K-24..K-28b).**')
    tb(['Produk', 'Terjual', 'Retur (layak)', 'Susut', 'Hapus', 'Target', 'Butuh layak', 'Dibeli', 'Harga perolehan', 'Rabat', 'Klaim terima', 'Kompensasi', 'Biaya rata-rata', 'Beban pokok barang', 'Stok akhir', 'Saldo Rp', 'Penyisihan'],
       [[p, n2(v['jual']), f"{n2(v['uret'])} ({n2(v['layak'])})", n2(v['susut']), n2(v['hapus']), n2(v['target']), n2(v['butuh']),
         n2(v['beli']), n0(v['hp']), n0(v['rabat']), n0(v['klaim_rp']), n0(v['komp']), n2(v['avg']), n0(v['hpp']), n2(v['akhir']),
         n0(v['ev']), n0(v['pen'])] for p, v in INV[t].items()])
    tb(['Prinsipal', 'Klaim terhitung', 'Ditolak', 'Piutang klaim', 'Uang muka'],
       [[r, n0(v['terhitung']), n0(v['tolak']), n0(v['piut']), n0(v['um'])] for r, v in PRN[t].items()])
    w(f"Utang pembiayaan persediaan = {n0(FIN[t]['saldo'])}; bunga = {n0(FIN[t]['awal'])} × 11% ÷ 12 = {n0(FIN[t]['bunga'])}.")
    w()
    w('**Kapasitas (K-20..K-23, K-31).**')
    tb(['Aktivitas', 'Unit ditangani', 'Jam alat', 'Jam orang', 'Jam tersedia', 'Kapasitas unit', 'Jam orang tersedia', 'Utilisasi'],
       [[s, n2(cap['ua_s'][s]), n2(cap['jm_s'][s]), n2(cap['jo_s'][s]), n2(cap['avail'][s]), n2(cap['kapu'][s]), n2(cap['jo_av'][s]),
         q(cap['util'][s])] for s in S])
    w(f"Utilisasi ruang = {n2(cap['ruang'])} ÷ {n0(g('L2.E1.KAP_RUANG'))} = {q(cap['util_ruang'])}. Faktor serap = min(1; {q(cap['acuan'])} ÷ 0,85) = {q(cap['fs'])}.")
    w()
    w('**SDM (K-50..K-58).**')
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji', 'Upah harian+borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah'],
       [[k, q(v['hc']), n0(v['dasar']), n0(v['gaji']), n0(v['upah_hb']), n0(v['thr']), n0(v['bon']), n0(v['bpjs']), n0(v['tot'])]
        for k, v in SD[t].items()])
    w('**Pool dan biaya layan (K-29..K-34).**')
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian ikut kegiatan'],
       [[g_, n0(c_['pool'][g_]), n0(c_['var'][g_]), n0(c_['tet'][g_]), n0(c_['serap'][g_]), n0(c_['gerak'].get(g_, 0))] for g_ in G])
    tb(['Produk', 'Upah layan', 'Biaya gudang', 'Biaya layan'],
       [[p, n0(CO[t][p]['upah']), n0(CO[t][p]['ovh']), n0(CO[t][p]['layan'])] for p in P])
    w(f"Beban kapasitas menganggur = {n0(c_['idle'])}.")
    w()
    w('**Laba rugi (K-37, K-44, K-45, K-100).**')
    w(f"- Beban pokok = barang {n0(x['hpp_b'])} + layan {n0(x['layan'])} + menganggur {n0(x['idle'])} + rusak retur {n0(x['rusak'])} + susut {n0(x['susut'])} + hapus {n0(x['hapus'])} + NRV {n0(x['b_nrv'])} + ditolak {n0(x['tolak'])} − insentif {n0(x['insentif'])} − klaim rusak {n0(x['klaim_rusak'])} = **{n0(x['hpp'])}**")
    w(f"- Beban penjualan = promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n0(x['peny_jual'])} + kerugian piutang {n0(x['bck'])} + kirim engine {n0(x['kirim_e'])} + saluran {n0(x['saluran'])} = **{n0(x['bj'])}**")
    w(f"- Beban umum = GA tunai {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n0(x['peny_umum'])} + imbalan {n0(x['imbal'])} + amortisasi {n0(PP[t]['amort'])} = **{n0(x['bu'])}**")
    w(f"- Lain-lain = laba lepas {n0(x['laba_lepas'])} + lain {n0(x['lain_in'])} − provisi {n0(x['prov_b'])} = {n0(x['lain'])}; laba usaha {n0(x['ebit'])}; penyusutan {n0(x['peny_tot'])}; EBITDA {n0(x['ebitda'])}")
    w(f"- Keuangan = bunga bank {n0(sum(x['bunga_f'].values()))} + bunga sewa {n0(LS[t]['bunga'])} + bunga stok {n0(x['bunga_stok'])} − pendapatan bunga {n0(x['pdpt_bunga'])} = {n0(x['keu'])}; LSP {n0(x['lsp'])}")
    w(f"- PPh tahun berjalan = max(0; {n0(x['pkp'])}) × 22% = {n0(x['pph_ytd'])}; beban kini {n0(x['pph'])}; tangguhan {n0(x['b_pt'])}; laba bersih **{n0(x['lb'])}**; OCI {n0(x['oci'])}")
    w()
    w('**Pajak, modal kerja, kas, neraca.**')
    w(f"- PPN: awal {n0(x['ppn_awal'])} + keluaran {n0(x['ppn_k'])} − masukan ({n0(x['beli_b'])} + {n0(x['dasar_lain'])} + capex {n0(x['capex'])}) × 11% × 90% = {n0(x['ppn_m'])} − setor {n0(x['setor'])} = **{n0(x['ppn_akhir'])}**")
    w(f"- Utang PPh: {n0(x['pph_awal'])} + {n0(x['pph'])} − PPh 25 {n0(x['pph25'])} = **{n0(x['pph_akhir'])}**")
    w(f"- Aset modal kerja {n0(x['mka'])} (piutang {n0(sum(x['piut'].values()))} − CKPN {n0(sum(x['ckpn'].values()))} + persediaan neto {n0(x['pers'])} + piutang prinsipal {n0(x['piut_pr'])} + UM prinsipal {n0(x['um_pr'])} + UM pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])})")
    w(f"- Liabilitas modal kerja {n0(x['mkl'])} (utang usaha {n0(x['ub'])}, utang lain {n0(x['ul'])}, UM pelanggan {n0(sum(x['ump'].values()))}, akrual {n0(x['akr'])}, THR {n0(x['thr'])}, gaji {n0(x['ug'])}, BPJS {n0(x['ubp'])}, bonus {n0(x['bon'])}, imbalan {n0(x['imb'])}, PPh {n0(x['pph_akhir'])}, PPN {n0(x['ppn_akhir'])}, provisi {n0(x['prov'])}, pembiayaan {n0(x['pemb'])})")
    w(f"- Arus kas operasi {n0(x['op'])}; investasi {n0(x['inv'])}; pendanaan sebelum revolver {n0(x['fin0'])}; kas sebelum revolver {n0(x['kas_pre'])}; revolver {n0(x['rv'])}; pendanaan {n0(x['fin'])}; kas akhir **{n0(x['kas'])}** (= {n0(x['kas0'])} + {n0(x['op'] + x['inv'] + x['fin'])})")
    w(f"- Neraca: aset **{n0(x['aset'])}** = liabilitas {n0(x['liab'])} + ekuitas {n0(x['ek'])} (modal {n0(x['modal'])}, saldo laba {n0(x['sl'])}, OCI {n0(x['akum_oci'])})")
w()
w('## 4. Pemeriksaan identitas')
w()
w('Semua butir berikut bernilai nol persis (pecahan) di ketiga bulan: neraca pembuka seimbang dan tb_awal berjumlah nol; aset − liabilitas − ekuitas; kas awal + arus kas bersih − kas akhir; kas metode tidak langsung − kas metode langsung; mutasi unit dan Rp tiap produk; unit dibeli = layak + diklaim; saldo Rp = stok × biaya rata-rata; target stok tercapai; rabat per produk = per prinsipal; klaim terhitung = komponen; pool = alokasi + menganggur; bagian ikut kegiatan habis teralokasi; SDM LANGSUNG = upah layan; jam orang `muat dan kirim` = jam awak semua trip; neraca saldo dari baris `AKUN:` (tanpa IDLE) + saldo laba awal − dividen = nol.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
