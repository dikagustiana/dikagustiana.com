# Membangkitkan KUNCI.md OPS-32 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops32/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):.{d}f}".rstrip('0').rstrip('.')
    a, _, b = s.partition('.')
    a = fmt(int(a), 0) if a not in ('-0', '') else a
    return a + (',' + b if b else '')
def pc(x): return q(F(x) * 100, 4) + '%'
NB = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def per3(f): return [f(t) for t in T]
def row(label, f, conv=n0): return [label] + [conv(f(t)) for t in T]
HB = ['Pos'] + [NB[t] for t in T]

w('# KUNCI OPS-32: jaringan toko elektronik dan gadget dengan gudang pusat (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-32 dan `masukan/` apa adanya, tanpa membaca rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops32/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Jaringan toko rekaan menjual empat kelompok barang (ponsel; televisi dan audio; peralatan rumah tangga; komputer dan aksesoris) lewat tiga cara bayar: tunai dan kartu, cicilan lewat perusahaan pembiayaan, dan cicilan kartu bank. Toko bertambah dari 8 menjadi 9 di Februari; penjualan per toko turun di Maret. Barang dibeli dari distributor utama dan distributor pendukung, disimpan di satu gudang pusat (lima aktivitas: terima, simpan, ambil dan kemas, muat dan kirim, retur), lalu dikirim ke toko dengan armada sendiri dan jasa angkut. Toko juga menjual servis berbayar, garansi tambahan, dan pemasangan; teknisinya dihitung sebagai orang kelompok JUAL. Harga ponsel turun di Februari (sebagian ditutup price protection distributor) dan televisi turun di Maret (ditutup penuh), sehingga timbul penyisihan model lama.')
w()
w('Februari adalah puncak (toko ke-9 dan stok tambahan): aktivitas ambil dan kemas hampir penuh. Maret sepi: faktor serap di bawah 1 dan timbul beban kapasitas menganggur. Perlengkapan toko baru siap Februari, sewa toko baru mulai Februari, kendaraan lama dilepas Maret, THR dan dividen dibayar Maret, rekening koran 100 juta dilunasi Januari.')
w()
w('## 2. Angka masukan pokok')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah', 'Jumlah toko'],
   [[NB[t], DAYS[t], HK[t], q(IINF[t], 8), q(IUPAH[t]), n0(REV[t][(P[0], C[0])]['toko'])] for t in T])
w('Skenario (L1.17) kosong; tidak ada valuta asing. Semua isian lain persis seperti `masukan/isian.csv`; tabel di bawah menampilkan hasil antara.')
w()

w('## 3. Penjualan (K-10..K-14)')
w()
w('Volume jual = unit per toko × jumlah toko × pemenuhan. Pendapatan kotor = volume × harga daftar. Diskon = kotor × % diskon; promo = (kotor − diskon) × % promo; retur = (kotor − diskon − promo) × % retur; neto = kotor − diskon − promo − retur.')
w()
for t in T:
    w(f'### {NB[t]}')
    tb(['Produk', 'Kanal', 'Unit/toko × toko', 'Pemenuhan', 'Volume', 'Harga daftar', 'Kotor', 'Diskon', 'Promo', 'Retur', 'Neto'],
       [[p, c, f"{n0(r_['upt'])} × {n0(r_['toko'])} = {n0(r_['minta'])}", q(r_['pem']), q(r_['v']), n0(r_['h']), n0(r_['kot']),
         n0(r_['pot']), n0(r_['promo']), n0(r_['ret']), n0(r_['neto'])] for (p, c), r_ in REV[t].items()])
tb(HB, [row('Unit terjual ' + p, lambda t, p=p: JUAL[t][p], q) for p in P] + [row('Unit dikirim ' + c, lambda t, c=c: KIRIMU[t][c], q) for c in C]
       + [row('Unit retur ' + p, lambda t, p=p: URET[t][p], q) for p in P] + [row('Neto barang kanal ' + c, lambda t, c=c: NETO_C[t][c]) for c in C]
       + [row('Unit terjual semua', lambda t: JUAL_TOT[t], q)])

w('## 4. Jasa pendukung, teknisi, garansi (K-14a, K-14b, K-18)')
w()
for t in T:
    w(f'- {NB[t]}: ' + '; '.join(f"{x}: volume {q(JS[t][x]['vol'])} = attach × {q(JUAL_TOT[t])}, pendapatan {n0(JS[t][x]['pdpt'])}, beban pokok {n0(JS[t][x]['hpp'])} (× indeks {q(IINF[t], 8)}), jam teknisi {q(JS[t][x]['jam'])}" for x in V)
      + f". Teknisi = {q(sum(JS[t][x]['jam'] for x in V))} ÷ 173 = {q(HC_TEK[t])} orang.")
w()
tb(['Produk'] + [f'Garansi {NB[t]} (Rp; % neto)' for t in T],
   [[p] + [f"{n0(GAR[t][p]['rp'])}; {pc(GAR[t][p]['pct'])}" for t in T] for p in P])

w('## 5. Pengiriman, MDR, subsidi cicilan (K-15, K-15a)')
w()
for t in T:
    tb(['Kanal ' + NB[t], 'Unit dikirim', 'Titik antar', 'Trip (titik) / (muat)', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya kirim', 'MDR', 'Subsidi'],
       [[c, q(s_['u']), q(s_['titik']), f"{q(s_['trip_a'])} / {q(s_['trip_b'])}", q(s_['km']), n0(s_['bbm']), n0(s_['rawat']),
         n0(s_['tol']), n0(s_['jasa']), n0(s_['kirim']), n0(s_['saluran']), n0(s_['khusus'])] for c, s_ in SHIP[t].items()])

w('## 6. Pembelian dan persediaan (K-24..K-28d)')
w()
w('Target = unit terjual bulan berikut × hari (tunggu + siklus + pengaman + tambahan) ÷ hari kalender (Maret memakai Maret). Kebutuhan layak = terjual − retur layak + dihapus + susut + target − stok lalu. Dibeli = kebutuhan ÷ (1 − selisih terima). Biaya rata-rata = (saldo lalu + beli − klaim terima − rabat − price protection) ÷ (stok lalu + unit layak).')
w()
for t in T:
    tb(['Produk ' + NB[t], 'Stok lalu', 'Terjual', 'Retur layak / rusak', 'Susut / dihapus', 'Hari', 'Target', 'Dibeli', 'Stok akhir',
        'Harga perolehan', 'Nilai beli', 'Klaim terima', 'Rabat', 'Price protection', 'Biaya rata-rata', 'HPP barang', 'Saldo akhir',
        'NRV % = max(0; turun − PP kumulatif) ÷ rata-rata', 'Penyisihan'],
       [[p, q(z['su']), q(z['jual']), f"{q(z['layak'])} / {q(z['rusak'])}", f"{q(z['susut'])} / {q(z['hapus'])}", q(z['hari']),
         q(z['target']), q(z['beli']), q(z['akhir']), n0(z['hp']), n0(z['beli_rp']), n0(z['klaim_rp']), n0(z['rabat']), n0(z['komp']),
         n2(z['avg']), n0(z['hpp']), n0(z['ev']), f"max(0; {n0(z['turun'])} − {n0(z['ppk'])}) ÷ {n2(z['avg'])} = {pc(z['nrv'])}", n0(z['pen'])] for p, z in INV[t].items()])
w('Persen rabat: ' + '; '.join(f'{r} {pc(RAB_PCT[r])}' for r in RR) + '.')
w()
for t in T:
    w(f'- {NB[t]}: ' + '; '.join(f"{r}: terhitung {n0(PRN[t][r]['terhitung'])} (rabat {n0(PRN[t][r]['rab'])}), ditolak {n0(PRN[t][r]['tolak'])}, piutang {n0(PRN[t][r]['piut'])}, uang muka {n0(PRN[t][r]['um'])}" for r in RR)
      + f". Pembiayaan persediaan: saldo {n0(FIN[t]['saldo'])}, bunga {n0(FIN[t]['awal'])} × 10% ÷ 12 = {n0(FIN[t]['bunga'])}.")
w()

w('## 7. Kapasitas gudang, pool, dan biaya layan (K-20..K-34)')
w()
for t in T:
    cap = CAP[t]; c_ = CO[t]['_']
    tb(['Aktivitas ' + NB[t], 'Jam tersedia', 'Unit ditangani', 'Jam alat', 'Jam orang', 'Rasio alat', 'Rasio unit', 'Rasio orang', 'Utilisasi'],
       [[s, q(cap['avail'][s]), q(cap['ua_s'][s]), q(cap['jm_s'][s]), q(cap['jo_s'][s]), q(cap['r1'][s]), q(cap['r2'][s]), q(cap['r3'][s]),
         q(cap['util'][s])] for s in S])
    w(f"Utilisasi penentu {q(cap['umax'])}, ruang {q(cap['util_ruang'])}, faktor serap = min(1; {q(cap['acuan'])} ÷ 0,85) = {q(cap['fs'])}.")
    w()
    tb(['Pool ' + NB[t], 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian bertarif'],
       [[g, n0(c_['pool'][g]), n0(c_['var'][g]), n0(c_['tet'][g]), n0(c_['serap'][g]), n0(c_['gerak'].get(g, 0))] for g in G])
    w(f"Beban kapasitas menganggur {n0(c_['idle'])}. Biaya layan per produk (upah langsung + alokasi pool + bertarif): "
      + '; '.join(f"{p} {n0(CO[t][p]['upah'])} + {n0(CO[t][p]['ovh_alok'])} + {n0(CO[t][p]['ovh_gerak'])} = {n0(CO[t][p]['layan'])}" for p in P) + '.')
    w()

w('## 8. SDM (K-50..K-58)')
w()
for t in T:
    tb(['Kelompok ' + NB[t], 'Orang', 'Dasar upah', 'Gaji', 'Upah harian+borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah'],
       [[k, q(SD[t][k]['hc']), n0(SD[t][k]['dasar']), n0(SD[t][k]['gaji']), n0(SD[t][k]['upah_hb']), n0(SD[t][k]['thr']),
         n0(SD[t][k]['bon']), n0(SD[t][k]['bpjs']), n0(SD[t][k]['tot'])] for k in K])

w('## 9. Laporan per bulan')
w()
X = lambda key: (lambda t: R[t][key])
tb(HB, [
    row('Pendapatan neto barang', lambda t: sum(NETO_C[t].values())), row('Pendapatan jasa', lambda t: JASA_P[t]),
    row('**Pendapatan bersih**', X('pend')),
    row('HPP barang', X('hpp_b')), row('Biaya gudang dan layan', X('layan')), row('Menganggur', X('idle')),
    row('Barang rusak retur', X('rusak')), row('Susut', X('susut')), row('Penghapusan', X('hapus')), row('Beban NRV', X('b_nrv')),
    row('Klaim ditolak', X('tolak')), row('− Insentif', X('insentif')), row('− Klaim barang rusak', X('klaim_rusak')),
    row('Beban pokok jasa', X('hpp_jasa')), row('**Beban pokok penjualan**', X('hpp')),
    row('Laba kotor', lambda t: R[t]['pend'] - R[t]['hpp']),
    row('Promosi', X('promosi')), row('SDM JUAL', lambda t: SD[t]['JUAL']['tot']), row('Penyusutan JUAL', X('peny_jual')),
    row('Beban kerugian piutang', X('bck')), row('Biaya kirim engine', X('kirim_e')), row('MDR', X('saluran')),
    row('Subsidi cicilan', X('khusus')), row('Garansi', X('garansi')), row('**Beban penjualan**', X('bj')),
    row('Beban umum tunai', X('ga_tot')), row('SDM UMUM', lambda t: SD[t]['UMUM']['tot']), row('Penyusutan UMUM', X('peny_umum')),
    row('Imbalan kerja', X('imbal')), row('Amortisasi prepaid', lambda t: PP[t]['amort']), row('**Beban umum**', X('bu')),
    row('Laba pelepasan', X('laba_lepas')), row('Lain-lain input', X('lain_in')), row('− Provisi', X('prov_b')), row('**Lain-lain**', X('lain')),
    row('**Laba usaha**', X('ebit')), row('Penyusutan total', X('peny_tot')), row('EBITDA', X('ebitda')),
    row('Bunga kredit investasi', X('bunga_ki')), row('Bunga rekening koran', X('bunga_rk')),
    row('Bunga sewa', lambda t: LS[t]['bunga']), row('Bunga pembiayaan stok', X('bunga_stok')), row('− Pendapatan bunga', X('pbunga')),
    row('**Beban keuangan**', X('keu')), row('**Laba sebelum pajak**', X('lsp')),
    row('PKP kumulatif', X('pkp')), row('PPh tahun berjalan', X('pph_ytd')), row('Beban pajak kini', X('pph')),
    row('Beban pajak tangguhan', X('b_pt')), row('**Laba bersih**', X('lb')), row('OCI', X('oci')),
    row('PPN keluaran', X('ppn_k')), row('Dasar non-bahan', X('dasar_lain')), row('Pembelian barang', X('beli_b')),
    row('Belanja modal', X('capex')), row('PPN masukan', X('ppn_m')), row('Setoran PPN', X('setor')), row('Saldo PPN', X('ppn_akhir')),
    row('Utang PPh', X('pph_akhir')),
])
tb(HB, [
    row('Piutang usaha', lambda t: sum(R[t]['piut'].values())), row('− CKPN', lambda t: sum(R[t]['ckpn'].values())),
    row('Persediaan bruto', X('pers_bruto')), row('− Penyisihan', X('pen_akhir')), row('Piutang distributor', X('piut_pr')),
    row('Uang muka distributor', X('um_pr')), row('Uang muka pemasok', X('umpk')), row('Prepaid', X('prepaid')),
    row('**Aset modal kerja**', X('mka')),
    row('Utang usaha', X('ub')), row('Utang lain-lain', X('ul')), row('Uang muka pelanggan', lambda t: sum(R[t]['ump'].values())),
    row('Akrual', X('akr')), row('Utang THR', X('thr')), row('Utang gaji', X('ug')), row('Utang BPJS', X('ubp')), row('Utang bonus', X('bon')),
    row('Liabilitas imbalan', X('imb')), row('Utang PPh', X('pph_akhir')), row('Saldo PPN', X('ppn_akhir')), row('Provisi', X('prov')),
    row('Utang pembiayaan', X('pemb')), row('**Liabilitas modal kerja**', X('mkl')),
    row('Kas', X('kas')), row('Nilai buku aset tetap', lambda t: R[t]['fa_h'] - R[t]['fa_ak']), row('AdP', X('adp')), row('Aset hak guna', X('rou')),
    row('Pajak tangguhan', X('pt')), row('**Jumlah aset**', X('aset')),
    row('Kredit investasi', X('ki')), row('Rekening koran', X('rk')), row('Liabilitas sewa', X('liab_sewa')), row('**Jumlah liabilitas**', X('liab')),
    row('Modal', X('modal')), row('Saldo laba', X('sl')), row('Akumulasi OCI', X('akum_oci')), row('**Ekuitas**', X('ek')),
    row('Aset − liabilitas − ekuitas', lambda t: R[t]['aset'] - R[t]['liab'] - R[t]['ek']),
])
tb(HB, [
    row('Laba bersih', X('lb')), row('+ Penyusutan', X('peny_tot')), row('+ Pajak tangguhan', X('b_pt')), row('− Laba pelepasan', X('laba_lepas')),
    row('− Kenaikan aset MK', lambda t: R[t]['mka'] - R[t]['mka0']), row('+ Kenaikan liabilitas MK', lambda t: R[t]['mkl'] - R[t]['mkl0']),
    row('− Pengukuran kembali', X('ukur')), row('**Arus kas operasi**', X('op')),
    row('Hasil pelepasan', X('hasil')), row('− Belanja modal', X('capex')), row('**Arus kas investasi**', X('inv')),
    row('− Angsuran', X('angs')), row('− Pokok sewa', lambda t: LS[t]['pokok']), row('− Dividen', X('div')),
    row('**Pendanaan sebelum revolver**', X('fin0')), row('Kas sebelum revolver', X('kas_pre')), row('Revolver (tarik + / lunas −)', X('rv')),
    row('**Arus kas pendanaan**', X('fin')), row('Kas awal', X('kas0')), row('**Kas akhir**', X('kas')),
    row('Kas metode langsung (pemeriksaan)', X('kas_langsung')),
])
w(f'Sewa toko baru: nilai kini awal = 25.000.000 × anuitas di muka 24 bulan pada 1% = {n0(PV)}; penyusutan hak guna {n0(PV / 24)} per bulan.')
w()
w('## 10. Pemeriksaan sendiri')
w()
for t, nm, val in periksa(): pass
w('Semua butir pemeriksaan di `hitung.py` (neraca pembuka seimbang, tb_awal nol, aset = liabilitas + ekuitas, kas tidak langsung = kas langsung, kas awal + arus kas bersih = kas akhir, mutasi unit, saldo Rp = stok × biaya rata-rata, target stok tercapai, garansi = unit servis × biaya kirim, rabat dan klaim per distributor, pool = alokasi + menganggur, alokasi bertarif, upah langsung, mutasi aset tetap) bernilai nol persis dalam pecahan. Neraca saldo dari baris `AKUN:` (tanpa `SALDO_LABA` dan `IDLE`) + saldo laba pembuka − dividen = nol tiap bulan. Kontrol O.2: jumlah akun neraca termasuk `SALDO_LABA` nol tiap bulan; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
