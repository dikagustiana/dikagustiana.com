# Membangkitkan KUNCI.md OPS-34 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops34/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def per3(fn): return ' / '.join(fn(t) for t in T)

w('# KUNCI OPS-34: diler mobil rekaan (unit baru, unit bekas, suku cadang, bengkel, refund leasing)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip pecahan penuh `skenario_ops34/kunci/hitung.py`) dari `KEBIJAKAN.md` OPS-34 dan `masukan/` yang sudah ada, tanpa melihat rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah diler mobil rekaan menjual **unit baru** dari prinsipal (ATPM utama, dibiayai wholesale financing 80%), **unit bekas** hasil tukar tambah (dinilai appraisal, direkondisi), dan **suku cadang** per butir (dari ATPM utama dan ATPM pendukung), lewat tiga kanal: **tunai**, **leasing**, dan **korporasi**. Volume jual berasal dari SPK yang dikonversi menjadi faktur lalu dipenuhi dari stok. Bengkel menjual jam **servis** ke pelanggan dan jam **garansi** ke prinsipal; diler juga menerima **refund** dari perusahaan leasing. Sepuluh mekanik adalah karyawan bulanan kelompok JUAL.')
w()
w('Januari normal. Februari harga faktur unit baru naik (prinsipal memberi kompensasi atas stok lama) dan diler menambah lima hari stok unit baru untuk mengejar target. Maret penjualan turun: utilisasi gudang turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. Peralatan bengkel baru siap Februari, sewa ruang pamer mulai Februari, kendaraan lama dilepas Maret, THR dan dividen dibayar Maret, rekening koran pembuka dilunasi Januari.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[NB[t], DAYS[t], q(HK[t]), q(IINF[t]), q(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong; tidak ada valuta asing.')
w()
w('### Penjualan (K-10..K-14)')
tb(['Produk', 'Kanal', 'SPK Jan/Feb/Mar', 'Konversi', 'Pemenuhan', 'Harga daftar Jan/Feb/Mar', 'Diskon', 'Promo', 'Retur'],
   [[p, c, per3(lambda t: q(REV[t][(p, c)]['spk'])), pc(REV[T[0]][(p, c)]['konv']), pc(REV[T[0]][(p, c)]['pemenuhan']),
     per3(lambda t: n0(REV[t][(p, c)]['h'])), pc(REV[T[0]][(p, c)]['dpct']), pc(REV[T[0]][(p, c)]['ppct']),
     pc(REV[T[0]][(p, c)]['rpct'])] for p in P for c in C])
w('Retur layak jual kembali suku cadang 60%. Komisi saluran: tunai 0,5%, leasing 1%, korporasi 0,5%. Garansi diler unit bekas 1% dari pendapatan neto.')
w()
w('### Jasa bengkel dan refund (K-17, K-18)')
tb(['Lini', 'Unit masuk per hari Jan/Feb/Mar', 'Jam per unit', 'Tarif', 'Bahan habis pakai per jam', 'Kapasitas jam'],
   [[v, per3(lambda t: q(JASA[t][v]['uph'])), q(JASA[T[0]][v]['jpe']), n0(JASA[T[0]][v]['tarif']), n0(JASA[T[0]][v]['bju']),
     n0(JASA[T[0]][v]['kap'])] for v in V])
w(f"Tarif refund = 170.000.000 × 2,5% = {n0(REFUND_UNIT[T[0]])} per unit. Mekanik = (1.400 + 350) ÷ 175 = {q(MEK[T[0]])} orang (kelompok JUAL).")
w()
w('### Pembelian dan persediaan (K-24..K-28d)')
tb(['Produk', 'Harga perolehan dasar Jan/Feb/Mar', 'Ongkos masuk', 'Biaya masuk (PDI+rekondisi+selisih BBN)', 'Harga beli Jan/Feb/Mar',
    'Tunggu+siklus+pengaman Jan/Feb/Mar', 'Selisih terima', 'Stok awal unit', 'Saldo awal Rp'],
   [[p, per3(lambda t: n0(INV[t][p]['hdasar'])), n0(INV[T[0]][p]['ongkos']), n0(INV[T[0]][p]['bm']), per3(lambda t: n0(INV[t][p]['hp'])),
     per3(lambda t: q(INV[t][p]['hari'])), pc(INV[T[0]][p]['sel_terima']), q(INV[T[0]][p]['su']), n0(INV[T[0]][p]['sv'])] for p in P])
w(f"Rabat: ATPM utama 1,05 × 1,5% = {pc(RABAT_R[T[0]]['ATPM utama'])}; ATPM pendukung 0,9 × 1% = {pc(RABAT_R[T[0]]['ATPM pendukung'])}. Porsi: unit baru 100% ATPM utama; suku cadang 70/30. Insentif unit baru Rp 2.500.000 per unit terjual. Kompensasi penurunan harga unit baru Februari Rp 1.500.000 per unit stok awal. Klaim ditolak 2% / 5%; hari tagih 30 / 45. Selisih opname suku cadang 0,3%, penghapusan 0,2%. Penyisihan: umur lama 5% / 15% / 8% × NRV 5% / 10% / 30%. Wholesale financing 80% saldo unit baru, bunga 9% setahun.")
w()

for t in T:
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; I = IINF[t]; D = DAYS[t]
    w(f'## {NB[t]} 2027')
    w()
    w('### Penjualan per produk × kanal (K-10..K-14)')
    tb(['Produk', 'Kanal', 'Volume = SPK × konversi × pemenuhan', 'Kotor', 'Potongan', 'Promo', 'Retur', 'Neto'],
       [[p, c, f"{q(v['spk'])} × {q(v['konv'])} × {q(v['pemenuhan'])} = {q(v['v'])}", n0(v['kot']), n0(v['pot']), n0(v['promo']),
         n0(v['ret']), n0(v['neto'])] for (p, c), v in x['rev'].items() if v['v'] != 0])
    w(f"Unit terjual: " + ', '.join(f"{p} {q(JUAL[t][p])}" for p in P) + '. Unit retur suku cadang ' + q(URET[t]['part']) + '.')
    w()
    w('### Biaya saluran, pengiriman, garansi (K-15, K-15a, K-15c)')
    tb(['Kanal', 'Unit terkirim', 'Trip = max(titik, muatan)', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'Saluran = neto × komisi'],
       [[c, q(s['u']), f"max({q(s['trip_a'])}; {q(s['trip_b'])}) = {q(s['trip'])}", n0(s['bbm']), n0(s['rawat']), n0(s['tol']),
         n0(s['jasa']), n0(s['kirim']), f"{n0(x['neto_c'][c])} × komisi = {n0(s['saluran'])}"] for c, s in SHIP[t].items()])
    w(f"Garansi unit bekas = {n0(NETO_P[t]['bekas'])} × 1% = {n0(GAR[t]['bekas'])}. Beban penjualan engine = kirim {n0(x['kirim_e'])} + saluran {n0(x['saluran'])} + garansi {n0(x['garansi'])} = {n0(x['jual_engine'])}.")
    w()
    w('### Jasa bengkel dan refund (K-17)')
    tb(['Lini', 'Volume = unit/hari × hari × jam', 'Pendapatan = volume × tarif', 'Beban pokok = volume × bahan × indeks'],
       [[v, f"{q(j['uph'])} × {D} × {q(j['jpe'])} = {q(j['vol'])}", f"{q(j['vol'])} × {n0(j['tarif'])} = {n0(j['pdpt'])}",
         f"{q(j['vol'])} × {n0(j['bju'])} × {q(I)} = {n0(j['hpp'])}"] for v, j in JASA[t].items()])
    w('### Pembelian dan persediaan (K-24..K-28d)')
    tb(['Produk', 'Target = jual bln berikut × hari ÷ hari kal.', 'Kebutuhan layak', 'Unit dibeli', 'Stok akhir', 'Nilai beli', 'Rabat', 'Klaim terima', 'Kompensasi', 'Biaya rata-rata', 'HPP barang', 'Saldo Rp', 'Penyisihan'],
       [[p, f"{q(v['jual_n'])} × {q(v['hari'])} ÷ {D} = {q(v['target'])}", q(v['butuh']), q(v['beli']), q(v['akhir']), n0(v['beli_rp']),
         n0(v['rabat']), n0(v['klaim_rp']), n0(v['komp']), n2(v['avg']), n0(v['hpp']), n0(v['ev']), n0(v['pen'])] for p, v in INV[t].items()])
    w(f"Biaya rata-rata = (saldo lalu + nilai beli − klaim − rabat − kompensasi) ÷ (stok lalu + unit layak). Beban rusak retur {n0(x['rusak'])}, susut {n0(x['susut'])}, penghapusan {n0(x['hapus'])}. Beban NRV = {n0(x['pen_akhir'])} − {n0(x['pen_awal'])} = {n0(x['b_nrv'])}. Insentif {n0(x['insentif'])}, klaim barang rusak {n0(x['klaim_rusak'])}.")
    w()
    tb(['Prinsipal', 'Bagian porsi (klaim+rusak+insentif+kompensasi)', 'Rabat = beli berporsi × %', 'Terhitung', 'Ditolak', 'Piutang = (terhitung − tolak) × hari ÷ hari kal.', 'Uang muka'],
       [[r, n0(d['bagi']), f"{n0(d['beli_r'])} × {pc(RABAT_R[t][r])} = {n0(d['rab'])}", n0(d['terhitung']), n0(d['tolak']),
         f"{n0(d['terhitung'] - d['tolak'])} × {q(d['hari'])} ÷ {D} = {n0(d['piut'])}", n0(d['um'])] for r, d in PRN[t].items()])
    w(f"Wholesale financing: saldo = {n0(INV[t]['baru']['ev'])} × 80% = {n0(FIN[t]['saldo'])}; bunga = {n0(FIN[t]['awal'])} × 9% ÷ 12 = {n0(FIN[t]['bunga'])}.")
    w()
    w('### Kapasitas, pool, biaya layan (K-20..K-34)')
    tb(['Aktivitas', 'Unit ditangani', 'Jam alat', 'Jam orang', 'Jam tersedia', 'Jam orang tersedia', 'Utilisasi'],
       [[s, q(cap['ua_s'][s]), q(cap['jm_s'][s]), q(cap['jo_s'][s]), q(cap['avail'][s]), q(cap['jo_av'][s]), q(cap['util'][s])] for s in S])
    w(f"Utilisasi penentu {q(cap['umax'])}; utilisasi ruang {q(cap['ruang'])} ÷ 1.600 = {q(cap['util_ruang'])}; faktor serap = min(1; {q(cap['acuan'])} ÷ 0,85) = {q(cap['fs'])}.")
    w()
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Basis'],
       [[g_, n0(c_['pool'][g_]), n0(c_['var'][g_]), n0(c_['tet'][g_]), n0(c_['serap'][g_]), POOL_BASIS[g_]] for g_ in G])
    w(f"Bagian mengikuti kegiatan = (1.500 + 300 + 1.000) × {q(cap['jm_tot'])} jam alat × {q(I)} = {n0(c_['gerak_tot'])}. Beban kapasitas menganggur = {n0(c_['idle'])}.")
    tb(['Produk', 'Upah layan (SDM LANGSUNG × porsi jam orang)', 'Biaya gudang', 'Biaya layan'],
       [[p, n0(CO[t][p]['upah']), n0(CO[t][p]['ovh']), n0(CO[t][p]['layan'])] for p in P])
    w('### SDM (K-50..K-58)')
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji', 'Upah harian+borongan', 'THR', 'Bonus', 'BPJS', 'Total'],
       [[k, q(d['hc']), n0(d['dasar']), n0(d['gaji']), n0(d['upah_hb']), n0(d['thr']), n0(d['bon']), n0(d['bpjs']), n0(d['tot'])]
        for k, d in SD[t].items()])
    w('### Laba rugi (K-100)')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Pendapatan', f"neto barang {n0(sum(x['neto_c'].values()))} + jasa {n0(x['pdpt_jasa'])}", n0(x['pend'])],
        ['Beban pokok', f"barang {n0(x['hpp_b'])} + layan {n0(x['layan'])} + menganggur {n0(x['idle'])} + rusak {n0(x['rusak'])} + susut {n0(x['susut'])} + hapus {n0(x['hapus'])} + NRV {n0(x['b_nrv'])} + ditolak {n0(x['tolak'])} − insentif {n0(x['insentif'])} − klaim rusak {n0(x['klaim_rusak'])} + jasa {n0(x['hpp_jasa'])}", n0(x['hpp'])],
        ['Laba kotor', '', n0(x['pend'] - x['hpp'])],
        ['Beban penjualan', f"promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n0(x['peny_jual'])} + CKPN {n0(x['bck'])} + engine {n0(x['jual_engine'])}", n0(x['bj'])],
        ['Beban umum', f"GA {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n0(x['peny_umum'])} + imbalan {n0(x['imbal'])} + amortisasi {n0(PP[t]['amort'])}", n0(x['bu'])],
        ['Lain-lain', f"laba lepas {n0(x['laba_lepas'])} + lain {n0(x['lain_in'])} − provisi {n0(x['prov_b'])}", n0(x['lain'])],
        ['Laba usaha', '', n0(x['ebit'])],
        ['Penyusutan / EBITDA', f"penyusutan {n0(x['peny_tot'])}", n0(x['ebitda'])],
        ['Beban keuangan', f"bunga bank {n0(sum(x['bunga_f'].values()))} + sewa {n0(LS[t]['bunga'])} + wholesale {n0(x['bunga_stok'])} − pdpt bunga {n0(x['pbunga'])}", n0(x['keu'])],
        ['Laba sebelum pajak', '', n0(x['lsp'])],
        ['PPh kini', f"PPh YTD max(0; {n0(x['pkp'])}) × 22% = {n0(x['pph_ytd'])} − YTD lalu", n0(x['pph'])],
        ['Pajak tangguhan', f"{n0(x['pt0'])} − {n0(x['pt'])}", n0(x['b_pt'])],
        ['Laba bersih', '', n0(x['lb'])],
        ['OCI', '− pengukuran kembali', n0(x['oci'])]])
    w('### Pajak tidak langsung (K-80..K-84)')
    w(f"PPN keluaran = (neto {n0(sum(x['neto_c'].values()))} + jasa {n0(x['pdpt_jasa'])}) × 11% = {n0(x['ppn_k'])}. PPN masukan = (beli {n0(x['beli_b'])} + non-bahan {n0(x['dasar_lain'])} + capex {n0(x['capex'])}) × 11% × 90% = {n0(x['ppn_m'])}. Setoran {n0(x['setor'])}. Saldo PPN = {n0(x['ppn_awal'])} + {n0(x['ppn_k'])} − {n0(x['ppn_m'])} − {n0(x['setor'])} = {n0(x['ppn_akhir'])}. Utang PPh = {n0(x['pph_awal'])} + {n0(x['pph'])} − {n0(x['pph25'])} = {n0(x['pph_akhir'])}.")
    w()
    w('### Neraca (K-94..K-96, K-102)')
    tb(['Pos', 'Nilai'], [
        ['Kas', n0(x['kas'])], ['Piutang usaha', n0(sum(x['piut'].values()))], ['Cadangan kerugian', n0(sum(x['ckpn'].values()))],
        ['Persediaan bruto − penyisihan', f"{n0(x['pers_bruto'])} − {n0(x['pen_akhir'])} = {n0(x['pers'])}"],
        ['Piutang prinsipal + uang muka prinsipal', f"{n0(x['piut_pr'])} + {n0(x['um_pr'])}"],
        ['Uang muka pemasok, biaya dibayar di muka', f"{n0(x['umpk'])}, {n0(x['prepaid'])}"],
        ['Aset modal kerja', n0(x['mka'])],
        ['Aset tetap neto + AdP + hak guna + pajak tangguhan', f"{n0(x['fa_h'] - x['fa_ak'])} + {n0(x['adp'])} + {n0(x['rou'])} + {n0(x['pt'])}"],
        ['Jumlah aset', n0(x['aset'])],
        ['Utang usaha (beli × 1,099 × 7 ÷ hari)', n0(x['ub'])], ['Utang lain (non-bahan × 1,099 × 20 ÷ hari)', n0(x['ul'])],
        ['Akrual ((GA + pool tunai) × 5 ÷ hari)', n0(x['akr'])], ['Uang muka pelanggan', n0(sum(x['ump'].values()))],
        ['Utang THR / gaji / BPJS / bonus', f"{n0(x['thr'])} / {n0(x['ug'])} / {n0(x['ubp'])} / {n0(x['bon'])}"],
        ['Liabilitas imbalan, provisi', f"{n0(x['imb'])}, {n0(x['prov'])}"],
        ['Saldo PPN, utang PPh (bertanda)', f"{n0(x['ppn_akhir'])}, {n0(x['pph_akhir'])}"],
        ['Utang wholesale financing', n0(x['pemb'])],
        ['Liabilitas modal kerja', n0(x['mkl'])],
        ['Pinjaman (berjangka + revolver), liabilitas sewa', f"{n0(sum(x['loan'].values()))}, {n0(x['liab_sewa'])}"],
        ['Jumlah liabilitas', n0(x['liab'])],
        ['Ekuitas = modal + saldo laba + OCI', f"{n0(x['modal'])} + {n0(x['sl'])} + {n0(x['akum_oci'])} = {n0(x['ek'])}"],
        ['Aset − liabilitas − ekuitas', n0(x['aset'] - x['liab'] - x['ek'])]])
    w('### Arus kas (K-103)')
    w(f"Operasi = laba {n0(x['lb'])} + penyusutan {n0(x['peny_tot'])} + pajak tangguhan {n0(x['b_pt'])} − laba lepas {n0(x['laba_lepas'])} − Δaset MK ({n0(x['mka'])} − {n0(x['mka0'])}) + Δliab MK ({n0(x['mkl'])} − {n0(x['mkl0'])}) − ukur ulang {n0(x['ukur'])} = {n0(x['op'])}. "
      f"Investasi = hasil {n0(x['hasil'])} − capex {n0(x['capex'])} = {n0(x['inv'])}. "
      f"Pendanaan sebelum revolver = − angsuran {n0(x['angs'])} − pokok sewa {n0(LS[t]['pokok'])} − dividen {n0(x['dividen'])} = {n0(x['fin0'])}; revolver {n0(x['rv'])}; pendanaan {n0(x['fin'])}. "
      f"Kas akhir = {n0(x['kas0'])} + {n0(x['op'] + x['inv'] + x['fin'])} = {n0(x['kas'])} (cek kas metode langsung: {n0(x['kas_langsung'])}).")
    w()
w('## Pemeriksaan sendiri')
w()
bad = [(t, n, v) for t, n, v in periksa() if v != 0]
w(f"{len(periksa())} identitas diperiksa (neraca seimbang, kas langsung = tidak langsung, kas akhir = kas awal + arus bersih, mutasi unit dan Rp persediaan, rabat dan klaim, pool habis teralokasi + menganggur, upah langsung habis teralokasi, mutasi THR, mutasi sewa). Selisih tidak nol: {len(bad)}. Neraca saldo dari baris `AKUN:` berjumlah nol tiap bulan (tanpa IDLE yang merupakan reklasifikasi).")
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
