# Membangkitkan KUNCI.md OPS-31 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops31/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n(x, d=2): return fmt(x, d)
def n0(x): return fmt(x, 0)
def n4(x): return fmt(x, 4)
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

w('# KUNCI OPS-31: skenario rekaan pedagang busana multikanal (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-31, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pedagang busana rekaan menjual dua kategori barang, **atasan** dan **bawahan**, lewat tiga kanal: **toko** sendiri, **konsinyasi** di department store (lima counter yang dijaga SPG, department store memotong margin dari harga jual), dan **online** lewat marketplace (kena komisi, subsidi ongkos kirim, dan retur). Barang dibeli dari dua prinsipal: **vendor utama** (rabat 3%) dan **maklon** (rabat 1%). Satu gudang melayani semua kanal dengan lima aktivitas: terima, simpan, ambil dan kemas, muat dan kirim, retur.')
w()
w('Januari adalah bulan normal dan stok dinaikkan untuk Februari yang ramai. Februari adalah puncak penjualan: aktivitas ambil dan kemas menjadi penentu utilisasi. Maret sepi: utilisasi turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur, dan ruang simpan menjadi utilisasi acuan. Perusahaan menyelesaikan perlengkapan toko baru (siap Februari), mulai menyewa ruang pamer di Februari, melepas kendaraan lama di Maret, membayar THR dan dividen di Maret, dan memakai rekening koran untuk menjaga kas minimum.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t]), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing.')
w()
w('### Penjualan (K-10..K-18)')
tb(['Produk', 'Kanal', 'Permintaan Jan / Feb / Mar (pcs)', 'Alokasi ukuran tepat', 'Harga daftar', 'Markdown', 'Margin DS', 'Potongan gabungan', 'Promo dan rafaksi', 'Retur'],
   [[p, c, ' / '.join(n0(v) for v in MINTA[(p, c)]), pc(TEPAT[(p, c)]), n0(HDAFTAR[(p, c)]), pc(MARKDOWN[(p, c)]),
     pc(MARGIN_DS.get(c, 0)), pc(MARKDOWN[(p, c)] + MARGIN_DS.get(c, 0)), pc(PROMO.get((p, c), 0)), pc(RETUR.get((p, c), 0))] for p in P for c in C])
w(f"Porsi retur layak jual kembali: atasan {pc(LAYAK['atasan'])}, bawahan {pc(LAYAK['bawahan'])}. Komisi marketplace dan biaya platform kanal online {pc(KOMISI_MP['online'])}; subsidi ongkos kirim dan kemasan online Rp {n0(SUBSIDI['online'])} per pcs terkirim. Konsinyasi: {COUNTER['konsinyasi']} counter × {q(SPG['konsinyasi'])} SPG per counter = {q(HC_KHUSUS['JUAL'])} orang (K-18).")
w()
w('### Pengiriman (K-15a)')
tb(['Kanal', 'Unit per titik antar', 'Porsi armada sendiri', 'Titik antar per trip', 'Kapasitas muat per trip', 'Km per trip', 'Liter per km', 'Perawatan per km', 'Biaya per trip', 'Tarif jasa angkut per unit'],
   [[c, UKURAN_DROP[c], pc(PORSI_SENDIRI.get(c, 0)), DROP_TRIP[c], KAP_MUAT[c], KM_TRIP.get(c, 0), q(LITER_KM.get(c, 0)),
     n0(PERAWATAN_KM.get(c, 0)), n0(TOL_TRIP.get(c, 0)), n0(TARIF_ANGKUT.get(c, 0))] for c in C])
w(f'Harga BBM Rp {n0(HARGA_BBM)} per liter (harga Desember 2026, diindeks inflasi). Perawatan per km diindeks inflasi; biaya per trip dan tarif jasa angkut tidak.')
w()
w('### Kapasitas aktivitas dan ruang (K-20..K-23)')
tb(['Aktivitas', 'Basis upah', 'Shift', 'Jam per shift', 'Lini', 'Henti', 'Kapasitas unit per jam per lini', 'Orang per lini', 'Bobot masuk', 'Bobot keluar', 'Bobot retur', 'Tarif borongan'],
   [[s, BASIS[s], SHIFT[s], JAMSHIFT[s], LINI[s], pc(HENTI.get(s, 0)), KAP_JAM[s], ORANG_LINI[s], q(BOBOT_MASUK.get(s, 0)),
     q(BOBOT_KELUAR.get(s, 0)), q(BOBOT_RETUR.get(s, 0)), n0(TARIF_BORONG.get(s, 0))] for s in S])
tb(['Produk', 'Aktivitas', 'Jam alat per unit', 'Jam orang per unit'], [[p, s, q(JM.get((p, s), 0)), q(JO.get((p, s), 0))] for p in P for s in S])
w(f"Ruang per unit: atasan {q(RUANG_UNIT['atasan'])}, bawahan {q(RUANG_UNIT['bawahan'])}; kapasitas ruang simpan {KAP_RUANG}. Utilisasi kapasitas normal {pc(KAPN)}. Tarif jam pekerja harian Rp {n0(TARIF_JAM)} (harga Desember 2026). Pekerja harian (memo) {HC_HARIAN} orang.")
w()
w('### Pembelian, prinsipal, persediaan (K-24..K-28d)')
tb(['Produk', 'Waktu tunggu', 'Siklus pesan', 'Pengaman dasar', 'Stok tambahan Jan / Feb / Mar', 'Rusak saat terima', 'Kurang saat terima', 'Selisih opname', 'Penghapusan', 'Harga beli vendor Jan / Feb / Mar', 'Ongkos kirim masuk', 'Porsi transfer × ongkos transfer'],
   [[p, LEAD[p][0], SIKLUS[p][0], PENGAMAN_DASAR[p][0], ' / '.join(str(v) for v in STOK_TAMBAH[p]), pc(RUSAK_TERIMA[p]), pc(KURANG_TERIMA[p]),
     pc(OPNAME[p]), pc(HAPUS[p]), ' / '.join(n0(v) for v in HBELI[p]), n0(ONGKOS_MASUK[p]),
     f'{pc(PORSI_TRANSFER[p])} × {n0(ONGKOS_TRANSFER[p])} = {n0(PORSI_TRANSFER[p] * ONGKOS_TRANSFER[p])}'] for p in P])
tb(['Produk', 'Porsi vendor utama', 'Porsi maklon', 'Kompensasi penurunan harga per unit stok Jan / Feb / Mar', 'Insentif per unit terjual', 'Porsi barang rusak dapat diklaim', 'Porsi stok usang', 'Selisih ke NRV', 'Porsi dibiayai', 'Luas (m²)'],
   [[p, pc(PORSI_PR[(p, 'vendor utama')]), pc(PORSI_PR[(p, 'maklon')]), ' / '.join(n0(v) for v in PP_UNIT[p]), n0(INSENTIF[p]),
     pc(KLAIM_RUSAK[p]), pc(USANG[p]), pc(NRV[p]), pc(DIBIAYAI[p]), LUAS[p]] for p in P])
tb(['Prinsipal', 'Rabat', 'Klaim ditolak', 'Hari tagih klaim', 'Uang muka vendor (saldo akhir) Jan / Feb / Mar'],
   [[r, pc(RABAT[r]), pc(TOLAK[r]), HARI_KLAIM[r], ' / '.join(n0(v) for v in UM_VENDOR[r])] for r in RR])
w(f'Bunga pembiayaan persediaan {pc(BUNGA_STOK)} per tahun.')
w()
w('### Pool biaya gudang dan toko (K-29..K-32)')
tb(['Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif per jam alat', 'Porsi variabel', 'Basis alokasi'],
   [[g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung (SDM atau penyusutan)', n0(POOL_TARIF[g]) if g in POOL_TARIF else 'kosong',
     pc(POOL_VAR.get(g, 0)), POOL_BASIS[g]] for g in G])
w('Porsi biaya bersama engine = 1.')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang dasar', 'Orang khusus', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'],
   [[k, HC_DASAR[k], q(HC_KHUSUS.get(k, 0)), n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), FTHR[k], FBON[k]] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Beban imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon dibayar Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}.')
w()
w('### Beban, aset, sewa, pendanaan, pajak')
w('- Beban umum dasar per bulan (departemen keuangan dan umum): ' + '; '.join(f'{k_.split(".")[-1]} {n0(v)}' for k_, v in GA.items()) + f'. Promosi dasar {n0(PROMOSI)}. Listing konsinyasi {n0(LISTING["konsinyasi"])} per bulan. Ongkos kirim per unit dan komisi lapis umum kosong.')
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    w(f'- Aset **{a_}**: tujuan {tuj}, umur {umur} bulan, nilai sisa {n0(sisa)}, ' + (f'perolehan {tgl}, harga {n0(h0)}, akumulasi {n0(ak0)}' if tgl else 'aset baru: belanja modal ' + ', '.join(f'{NB[t]} {n0(v)}' for (aa, t), v in CAPEX.items() if aa == a_) + f', siap pakai {NB[SIAP[a_]]}') + (f'; dilepas {NB[LEPAS[a_]]} dengan hasil {n0(HASIL[(a_, LEPAS[a_])])}' if a_ in LEPAS else '') + '.')
w(f'- Sewa **{SEWA}**: tujuan {SEWA_TUJUAN}, mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, bayar di muka {n0(SEWA_BAYAR)} per bulan, diskonto {pc(SEWA_DISK)} per tahun.')
w(f'- Biaya dibayar di muka: bayar Januari {n0(PREPAID_BAYAR["2027-01"])}, masa manfaat {MASA_MANFAAT} bulan. Provisi: beban {n0(2000000)} per bulan, pemakaian Maret {n0(PROVISI_PAKAI["2027-03"])}.')
w(f'- Kredit investasi bunga {pc(BUNGA["kredit investasi"])}, angsuran {n0(ANGSURAN)} per bulan. Rekening koran bunga {pc(BUNGA["rekening koran"])}, plafon {n0(PLAFON)}. Kas minimum {n0(KAS_MIN)}. Dividen Maret {n0(DIVIDEN["2027-03"])}.')
w(f'- PPN {pc(TPPN)}; porsi penjualan kena PPN: ' + ', '.join(f'{c} {pc(PKENA[c])}' for c in C) + f'; porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}, koreksi fiskal {n0(KOREKSI)} per bulan, PPh 25 {n0(PPH25)} per bulan. Saldo aset pajak tangguhan akhir bulan: ' + ' / '.join(n0(v) for v in PT_SALDO) + '.')
w(f'- Hari piutang: ' + ', '.join(f'{c} {DSO[c]}' for c in C) + '; cadangan kerugian: ' + ', '.join(f'{c} {pc(CKPN_PCT.get(c, 0))}' for c in C) + f'. Hari utang barang dagang {DPO_B}, hari utang lain-lain {DPO_L}, hari akrual {HAKR}. Uang muka pelanggan toko (saldo akhir): ' + ' / '.join(n0(v) for v in UM_PELANGGAN['toko']) + '. Uang muka pemasok (saldo akhir): ' + ' / '.join(n0(v) for v in UM_PEMASOK) + f'. Pendapatan bunga {n0(PDPT_BUNGA)} per bulan; pendapatan lain-lain Februari {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
rows = [['Kas', n0(O['kas'])], ['Piutang usaha (toko / konsinyasi / online)', ' / '.join(n0(O['piutang'][c]) for c in C)],
        ['Cadangan kerugian piutang', ' / '.join(n0(O['ckpn'][c]) for c in C)]]
for p in P: rows.append([f'Persediaan {p}', f"{n0(O['stok'][p])} pcs × {n0(O['hrg'][p])} = {n0(O['dagang'][p])}; penyisihan {n0(O['penyisihan'][p])}"])
rows += [['Piutang klaim dan rabat prinsipal (vendor utama / maklon)', ' / '.join(n0(O['piut_pr'][r]) for r in RR)],
         ['Uang muka vendor (vendor utama / maklon)', ' / '.join(n0(O['um_pr'][r]) for r in RR)],
         ['Uang muka pemasok; biaya dibayar di muka; aset pajak tangguhan', f"{n0(O['um_pemasok'])}; {n0(O['prepaid'])}; {n0(O['pt'])}"],
         ['Aset tetap (harga − akumulasi)', f"{n0(sum(AS[a_][4] for a_ in A))} − {n0(sum(AS[a_][5] for a_ in A))} = {n0(OPEN['fa'])}"],
         ['Utang usaha; utang lain-lain; akrual', f"{n0(O['utang_bahan'])}; {n0(O['utang_lain'])}; {n0(O['akrual'])}"],
         ['Uang muka pelanggan toko; provisi; utang PPN', f"{n0(O['um_pelanggan']['toko'])}; {n0(O['provisi'])}; {n0(O['ppn'])}"],
         ['Utang THR per kelompok (orang × dasar upah lama × 9 ÷ 12)', '; '.join(f'{k} {n0(O["thr"][k])}' for k in K)],
         ['Utang gaji per kelompok', '; '.join(f'{k} {n0(O["gaji"][k])}' for k in K)],
         ['Utang BPJS per kelompok', '; '.join(f'{k} {n0(O["bpjs"][k])}' for k in K)],
         ['Liabilitas imbalan kerja; utang pembiayaan persediaan', f"{n0(O['imbalan'])}; {n0(O['pembiayaan'])}"],
         ['Pinjaman (kredit investasi / rekening koran)', ' / '.join(n0(O['pinjaman'][f_]) for f_ in FAS)],
         ['Modal disetor; saldo laba (penyeimbang)', f"{n0(O['modal'])}; {n0(O['saldo_laba'])}"],
         ['Jumlah aset = liabilitas + ekuitas', f"{n0(OPEN['aset'])} = {n0(OPEN['liab'])} + {n0(O['modal'] + O['saldo_laba'])}"],
         ['Aset modal kerja pembuka; liabilitas modal kerja pembuka', f"{n0(OPEN['mka'])}; {n0(OPEN['mkl'])}"]]
tb(['Pos', 'Nilai'], rows)

def bulan(no, i, t):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]
    w(f'## {no}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {cap["hk"]}, indeks inflasi {q(I)}, indeks upah {q(U)})')
    w()
    w(f'### {no}.1 Penjualan (K-10..K-14)')
    rows = []
    for p in P:
        for c in C:
            v = x['rev'][(p, c)]
            rows.append([p, c, f"{n0(v['minta'])} × {q(TEPAT[(p, c)])} = **{n(v['v'])}**", f"× {n0(v['h'])} = **{n0(v['kot'])}**",
                         f"× {q(v['dpct'])} = **{n(v['pot'])}**", f"({n0(v['kot'])} − {n(v['pot'])}) × {q(PROMO.get((p, c), 0))} = {n(v['promo'])}",
                         f"× {q(RETUR.get((p, c), 0))} = **{n(v['ret'])}**", f"**{n(v['neto'])}**", n4(v['uret'])])
    tb(['Produk', 'Kanal', 'Volume jual = permintaan × alokasi tepat', 'Pendapatan kotor', 'Potongan (markdown + margin DS)', 'Promo dan rafaksi', 'Retur = (kotor − potongan − promo) × %', 'Pendapatan neto', 'Unit retur = volume × %'], rows)
    w('- Unit terjual per produk: ' + '; '.join(f"{p} {' + '.join(n(x['rev'][(p, c)]['v']) for c in C)} = **{n(JUAL[t][p])}**" for p in P) + '.')
    w('- Unit terkirim per kanal: ' + '; '.join(f"{c} **{n(KIRIMU[t][c])}**" for c in C) + '. Unit retur per produk: ' + '; '.join(f"{p} **{n4(URET[t][p])}**" for p in P) + '.')
    w('- Pendapatan neto per kanal: ' + '; '.join(f"{c} **{n(x['neto_c'][c])}**" for c in C) + f". **Pendapatan bersih (K-16) = {n(x['pend'])}**.")
    w()
    w(f'### {no}.2 Biaya saluran, subsidi ongkos kirim, pengiriman (K-15, K-15a)')
    rows = []
    for c in C:
        s_ = SHIP[t][c]
        rows.append([c, f"{n(s_['u'])} ÷ {UKURAN_DROP[c]} = {n4(s_['titik'])}", f"{n4(s_['titik'])} × {q(s_['ps'])} ÷ {DROP_TRIP[c]} = {n4(s_['trip_a'])}",
                     f"{n(s_['u'])} × {q(s_['ps'])} ÷ {KAP_MUAT[c]} = {n4(s_['trip_b'])}", f"**{n4(s_['trip'])}**", f"× {KM_TRIP.get(c, 0)} = {n4(s_['km'])}",
                     f"{n4(s_['km'])} × {q(LITER_KM.get(c, 0))} × {n0(HARGA_BBM)} × {q(I)} = {n(s_['bbm'])}",
                     f"{n4(s_['km'])} × {n0(PERAWATAN_KM.get(c, 0))} × {q(I)} = {n(s_['rawat'])}", f"{n4(s_['trip'])} × {n0(TOL_TRIP.get(c, 0))} = {n(s_['tol'])}",
                     f"{n(s_['u'])} × {q(1 - s_['ps'])} × {n0(TARIF_ANGKUT.get(c, 0))} = {n(s_['jasa'])}", f"**{n(s_['kirim'])}**"])
    tb(['Kanal', 'Titik antar', 'Trip menurut titik antar', 'Trip menurut muatan', 'Trip (terbesar)', 'Km', 'BBM', 'Perawatan', 'Biaya trip lain', 'Jasa angkut', 'Biaya pengiriman'], rows)
    w('- Biaya saluran: ' + '; '.join(f"{c} {n(x['neto_c'][c])} × {q(KOMISI_MP.get(c, 0))} = **{n(SHIP[t][c]['saluran'])}**" for c in C) + '.')
    w('- Beban penjualan khusus (subsidi): ' + '; '.join(f"{c} {n(KIRIMU[t][c])} × {n0(SUBSIDI.get(c, 0))} = **{n(SHIP[t][c]['khusus'])}**" for c in C) + '.')
    w(f"- Beban penjualan engine = pengiriman {n(x['kirim_e'])} + saluran {n(x['saluran'])} + khusus {n(x['khusus'])} = **{n(x['jual_engine'])}**.")
    w()
    w(f'### {no}.3 Rencana pembelian dan stok unit (K-24, K-25)')
    for p in P:
        v = INV[t][p]
        w(f"- **{p}**: stok awal {n4(v['su'])}. Susut = × {q(OPNAME[p])} = {n4(v['susut'])}; dihapus = × {q(HAPUS[p])} = {n4(v['hapus'])}. Retur {n4(v['uret'])}: layak × {q(LAYAK[p])} = {n4(v['layak'])}, rusak {n4(v['rusak'])}. "
          f"Hari stok = {LEAD[p][i]} + {SIKLUS[p][i]} + ({PENGAMAN_DASAR[p][i]} + {STOK_TAMBAH[p][i]}) = {v['hari']}; target = terjual bulan berikut {n(v['jual_n'])} × {v['hari']} ÷ {D} = **{n4(v['target'])}**. "
          f"Kebutuhan layak = {n(v['jual'])} − {n4(v['layak'])} + {n4(v['hapus'])} + {n4(v['susut'])} + {n4(v['target'])} − {n4(v['su'])} = {n4(v['butuh'])}. "
          f"Selisih terima = {q(RUSAK_TERIMA[p])} + {q(KURANG_TERIMA[p])} = {q(v['sel_terima'])}; faktor terima {q(v['ft'])}. Unit dibeli = {n4(v['butuh'])} ÷ {q(v['ft'])} = **{n4(v['beli'])}**; layak masuk {n4(v['masuk'])}; diklaim saat terima {n4(v['klaim_u'])}. "
          f"Stok akhir = {n4(v['su'])} + {n4(v['masuk'])} − {n(v['jual'])} + {n4(v['layak'])} − {n4(v['susut'])} − {n4(v['hapus'])} = **{n4(v['akhir'])}**.")
    w()
    w(f'### {no}.4 Harga perolehan, pengurang prinsipal, rata-rata tertimbang (K-26..K-28b)')
    for p in P:
        v = INV[t][p]
        w(f"- **{p}**: harga perolehan = {n0(HBELI[p][i])} + {n0(ONGKOS_MASUK[p])} + {n0(v['transfer'])} = **{n0(v['hp'])}**; nilai pembelian = {n4(v['beli'])} × {n0(v['hp'])} = **{n(v['beli_rp'])}**. "
          f"Rabat = × ({q(PORSI_PR[(p, 'vendor utama')])} × {q(RABAT['vendor utama'])} + {q(PORSI_PR[(p, 'maklon')])} × {q(RABAT['maklon'])} = {q(v['rabat_pct'])}) = **{n(v['rabat'])}**; klaim saat terima = {n4(v['klaim_u'])} × {n0(v['hp'])} = {n(v['klaim_rp'])}; kompensasi = {n4(v['su'])} × {n0(PP_UNIT[p][i])} = {n(v['komp'])}. "
          f"Biaya rata-rata = ({n(v['sv'])} + {n(v['beli_rp'])} − {n(v['klaim_rp'])} − {n(v['rabat'])} − {n(v['komp'])}) ÷ ({n4(v['su'])} + {n4(v['masuk'])}) = **{fmt(v['avg'], 6)}**. "
          f"Beban pokok barang = ({n(v['jual'])} − {n4(v['uret'])}) × rata-rata = **{n(v['hpp'])}**; rusak dari retur = {n4(v['rusak'])} × rata-rata = {n(v['b_rusak'])}; susut = {n(v['b_susut'])}; penghapusan = {n(v['b_hapus'])}. "
          f"Saldo akhir = **{n(v['ev'])}** (= stok akhir × rata-rata). Penyisihan = × {q(USANG[p])} × {q(NRV[p])} = **{n(v['pen'])}** (bulan lalu {n(v['pen0'])}). "
          f"Insentif = {n(v['jual'])} × {n0(INSENTIF[p])} = {n(v['insentif'])}; klaim barang rusak = {n(v['b_rusak'])} × {q(KLAIM_RUSAK[p])} = {n(v['klaim_rusak'])}.")
    w(f"- Beban penurunan nilai = {n(x['pen_akhir'])} − {n(x['pen_awal'])} = **{n(x['b_nrv'])}**.")
    w()
    w(f'### {no}.5 Klaim per prinsipal, piutang prinsipal, pembiayaan persediaan (K-28c, K-28d)')
    for r in RR:
        z = PRN[t][r]
        w(f"- **{r}**: pos dibagi menurut porsi = " + ' + '.join(f"({n(INV[t][p]['klaim_rp'])} + {n(INV[t][p]['klaim_rusak'])} + {n(INV[t][p]['insentif'])} + {n(INV[t][p]['komp'])}) × {q(PORSI_PR[(p, r)])}" for p in P) + f" = {n(z['bagi'])}; "
          f"rabat = (" + ' + '.join(f"{n(INV[t][p]['beli_rp'])} × {q(PORSI_PR[(p, r)])}" for p in P) + f") × {q(RABAT[r])} = {n(z['rab'])}; klaim terhitung = **{n(z['terhitung'])}**; ditolak × {q(TOLAK[r])} = {n(z['tolak'])}; "
          f"piutang = ({n(z['terhitung'])} − {n(z['tolak'])}) × {HARI_KLAIM[r]} ÷ {D} = **{n(z['piut'])}** (bulan lalu {n(z['piut0'])}); uang muka vendor {n0(z['um'])} (bulan lalu {n0(z['um0'])}).")
    w(f"- Saldo pembiayaan = " + ' + '.join(f"{n(INV[t][p]['ev'])} × {q(DIBIAYAI[p])}" for p in P) + f" = **{n(FIN[t]['saldo'])}**; bunga = saldo bulan lalu {n(FIN[t]['awal'])} × {q(BUNGA_STOK)} ÷ 12 = **{n(FIN[t]['bunga'])}**.")
    w()
    w(f'### {no}.6 Unit ditangani, jam, utilisasi, ruang (K-20..K-23, K-31)')
    tb(['Produk'] + S, [[p] + [n4(cap['ua'][(p, s)]) for s in S] for p in P] + [['Jumlah'] + [n4(cap['ua_s'][s]) for s in S]])
    w('Unit ditangani = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur.')
    w()
    rows = []
    for s in S:
        rows.append([s, f"{cap['hk']} × {SHIFT[s]} × {JAMSHIFT[s]} × {LINI[s]} × {q(1 - HENTI.get(s, 0))} = **{n(cap['avail'][s])}**", f"× {KAP_JAM[s]} = {n(cap['kapu'][s])}",
                     f"{ORANG_LINI[s]} × {LINI[s]} × {SHIFT[s]} × {JAMSHIFT[s]} × {cap['hk']} = {n(cap['jo_av'][s])}", f"**{n4(cap['jm_s'][s])}**", n4(cap['jo_s'][s]),
                     fmt(cap['r1'][s], 6), fmt(cap['r2'][s], 6), fmt(cap['r3'][s], 6), f"**{fmt(cap['util'][s], 6)}**"])
    tb(['Aktivitas', 'Jam tersedia', 'Kapasitas unit', 'Jam orang tersedia', 'Jam alat', 'Jam orang', 'Rasio jam alat', 'Rasio unit', 'Rasio jam orang', 'Utilisasi (terbesar)'], rows)
    tb(['Produk', 'Jam alat (semua aktivitas)', 'Jam orang (semua aktivitas)', 'Ruang terpakai = stok akhir × ruang per unit'],
       [[p, n4(cap['jm_p'][p]), n4(cap['jo_p'][p]), f"{n4(INV[t][p]['akhir'])} × {q(RUANG_UNIT[p])} = {n4(INV[t][p]['ruang'])}"] for p in P]
       + [['Jumlah', n4(cap['jm_tot']), n4(cap['jo_tot']), n4(cap['ruang'])]])
    w(f"Utilisasi penentu aktivitas = **{fmt(cap['umax'], 6)}**; utilisasi ruang = {n4(cap['ruang'])} ÷ {KAP_RUANG} = **{fmt(cap['util_ruang'], 6)}**; utilisasi acuan = {fmt(cap['acuan'], 6)}; faktor serap = min(1; {fmt(cap['acuan'], 6)} ÷ {q(KAPN)}) = **{fmt(cap['fs'], 6)}**.")
    w()
    w(f'### {no}.7 SDM per kelompok (K-50..K-58)')
    rows = []
    for k in K:
        d = SD[t][k]
        rows.append([k, q(d['hc']), f"({n0(GP[k])} + {n0(TJ[k])}) × {q(U)} = {n0(d['dasar'])}", f"× {q(1 + LEMBUR.get(k, 0))} = {n(d['gaji'])}", n(d['upah_hb']),
                     n(d['thr']), n(d['bon']), n(d['kes']), n(d['jht']), n(d['jkk']), n(d['jkm']), n(d['jp']), f"**{n(d['tot'])}**",
                     n(d['ug']), n(d['ub']), n(d['thr_ak']), n(d['bon_ak'])])
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji = orang × dasar × (1 + lembur)', 'Harian dan borongan', 'THR (÷ 12)', 'Bonus (÷ 12)', 'Kes', 'JHT', 'JKK', 'JKM', 'JP', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'], rows)
    Lg = SD[t]['LANGSUNG']
    w(f"- Upah harian (aktivitas JAM) = (" + ' + '.join(n4(cap['jo_s'][s]) for s in S if BASIS[s] == 'JAM') + f") × {n0(TARIF_JAM)} × {q(U)} = {n(Lg['harian'])}; borongan (aktivitas BORONG) = " + ' + '.join(f"{n4(cap['ua_s'][s])} × {n0(TARIF_BORONG[s])}" for s in S if BASIS[s] == 'BORONG') + f" × {q(U)} = {n(Lg['borong'])}; jumlah (K-52) = **{n(Lg['upah_hb'])}**.")
    w(f"- Utang gaji = (gaji + harian dan borongan) × {HBG} ÷ {D}; utang BPJS = iuran × {HBB} ÷ {D}. THR dibayar bulan ini: {n(sum(SD[t][k]['thr_bayar'] for k in K))}; bonus dibayar: {n(sum(SD[t][k]['bon_bayar'] for k in K))}.")
    w()
    w(f'### {no}.8 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    rows = []
    for a_ in A:
        d = FA[t][a_]
        rows.append([a_, d['tuj'], n0(d['h_awal']), n0(d['capex']), n0(d['pindah']), n(d['peny']), n0(d['lepas_h']), n(d['laba']), n0(d['h']), n(d['ak']), n0(d['adp'])])
    tb(['Aset', 'Tujuan', 'Harga awal', 'Belanja modal', 'Dipindah dari AdP', 'Penyusutan', 'Harga dilepas', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'], rows)
    ls = LS[t]
    w(f"- Sewa: liabilitas awal {n(ls['liab_awal'])}; penambahan (nilai kini anuitas di muka) {n(ls['tambah'])}; bunga {n(ls['bunga'])}; bayar {n0(ls['bayar'])}; liabilitas akhir **{n(ls['liab'])}**; porsi pokok {n(ls['pokok'])}; penyusutan hak guna {n(ls['peny'])}; aset hak guna akhir **{n(ls['rou'])}**.")
    pp = PP[t]
    w(f"- Biaya dibayar di muka: {n(pp['awal'])} + {n0(pp['bayar'])} − amortisasi {n(pp['amort'])} = **{n(pp['akhir'])}**.")
    w(f"- Penyusutan per tujuan: PABRIK {n(peny_tuj(t, 'PABRIK'))}; JUAL {n(peny_tuj(t, 'JUAL'))}; UMUM {n(peny_tuj(t, 'UMUM'))}; **total {n(x['peny_tot'])}**.")
    w()
    w(f'### {no}.9 Pool, tarif pool, faktor serap, alokasi, upah layan (K-29..K-34)')
    rows = []
    for g in G:
        rows.append([g, (f"{n0(POOL_DASAR[g])} × {q(I)} = " if g in POOL_DASAR else '') + n(c_['pool'][g]), (f"{n0(POOL_TARIF[g])} × {n4(cap['jm_tot'])} × {q(I)} = **{n(c_['gerak'][g])}**" if g in POOL_TARIF else '0'),
                     f"× {q(POOL_VAR.get(g, 0))} = {n(c_['var'][g])}", n(c_['tet'][g]), n(c_['serap'][g]), n(c_['tet'][g] - c_['serap'][g]), POOL_BASIS[g]] + [n(CO[t][p]['alok'][g]) for p in P])
    tb(['Pool', 'Bagian dasar', 'Bagian mengikuti kegiatan', 'Variabel', 'Tetap', 'Tetap terserap (× faktor serap)', 'Menganggur', 'Basis'] + [f'Alokasi {p}' for p in P], rows)
    w(f"- **Beban kapasitas menganggur = {n(c_['idle'])}**. Bagian mengikuti kegiatan total {n(c_['gerak_tot'])}, dibagi menurut jam alat: " + '; '.join(f"{p} {n(CO[t][p]['ovh_gerak'])}" for p in P) + '.')
    for p in P:
        c = CO[t][p]
        w(f"- **{p}**: biaya gudang = alokasi {n(c['ovh_alok'])} + mengikuti kegiatan {n(c['ovh_gerak'])} = **{n(c['ovh'])}**; upah layan langsung = {n(Lg['tot'])} × {n4(cap['jo_p'][p])} ÷ {n4(cap['jo_tot'])} = **{n(c['upah'])}**; biaya gudang dan layan = **{n(c['layan'])}**.")
    w()
    w(f'### {no}.10 Laba rugi (K-37, K-44, K-45, K-100, K-83..K-87)')
    w(f"- **Beban pokok penjualan** = barang {n(x['hpp_b'])} + gudang dan layan {n(x['layan'])} + menganggur {n(x['idle'])} + rusak dari retur {n(x['rusak'])} + susut {n(x['susut'])} + penghapusan {n(x['hapus'])} + penurunan nilai {n(x['b_nrv'])} + klaim ditolak {n(x['tolak'])} − insentif {n(x['insentif'])} − klaim barang rusak {n(x['klaim_rusak'])} = **{n(x['hpp'])}**. Laba kotor = **{n(x['pend'] - x['hpp'])}**.")
    w(f"- Piutang usaha per kanal = neto × (1 + porsi kena PPN × {q(TPPN)}) × hari ÷ {D}: " + '; '.join(f"{c} {n(x['neto_c'][c])} × {q(1 + PKENA[c] * TPPN)} × {DSO[c]} ÷ {D} = {n(x['piut'][c])}" for c in C) + f". Cadangan: " + '; '.join(f"{c} {n(x['ckpn'][c])}" for c in C) + f". Beban kerugian piutang = {n(sum(x['ckpn'].values()))} − {n(x['ckpn0'])} = {n(x['bck'])}.")
    w(f"- **Beban penjualan** = promosi {n0(PROMOSI)} × {q(I)} = {n(x['promosi'])} + listing {n(x['listing'])} + SDM JUAL {n(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n(x['peny_jual'])} + kerugian piutang {n(x['bck'])} + beban penjualan engine {n(x['jual_engine'])} = **{n(x['bj'])}**.")
    w(f"- **Beban umum** = beban umum tunai {n0(sum(GA.values()))} × {q(I)} = {n(x['ga_tot'])} + SDM UMUM {n(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n(PP[t]['amort'])} = **{n(x['bu'])}**.")
    w(f"- Lain-lain = laba pelepasan {n(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − beban provisi {n0(x['prov_b'])} = **{n(x['lain'])}**. **Laba usaha = {n(x['ebit'])}**; EBITDA = + penyusutan {n(x['peny_tot'])} = **{n(x['ebitda'])}**.")
    w(f"- Beban keuangan = bunga kredit investasi {n(x['ki0'])} × 0,12 ÷ 12 = {n(x['bunga_ki'])} + bunga rekening koran {n(x['rk0'])} × 0,15 ÷ 12 = {n(x['bunga_rk'])} + bunga sewa {n(LS[t]['bunga'])} + bunga pembiayaan persediaan {n(x['bunga_stok'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n(x['keu'])}**. **Laba sebelum pajak = {n(x['lsp'])}**.")
    w(f"- PPh: penghasilan kena pajak kumulatif = {n(x['pkp'])} (laba sebelum pajak kumulatif + koreksi {n0(KOREKSI)} per bulan); PPh tahun berjalan × {q(TPPH)} = **{n(x['pph_ytd'])}**; beban pajak kini bulan ini = **{n(x['pph'])}**. Beban pajak tangguhan = {n0(x['pt0'])} − {n0(x['pt'])} = **{n0(x['b_pt'])}**. **Laba bersih = {n(x['lb'])}**. OCI pengukuran kembali = **{n0(x['oci'])}**; laba komprehensif = **{n(x['lb'] + x['oci'])}**.")
    w()
    w(f'### {no}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n(x['neto_c'][c])} × {q(PKENA[c])}" for c in C) + f") × {q(TPPN)} = **{n(x['ppn_k'])}**.")
    w(f"- Pembelian barang dagang bruto = **{n(x['beli_b'])}**. Pool gudang tunai (pool 4–10, dasar + bertarif) = {n(x['pool_tunai'])}. Dasar pembelian non-bahan = beban umum tunai {n(x['ga_tot'])} + pool gudang tunai {n(x['pool_tunai'])} + promosi {n(x['promosi'])} + listing {n(x['listing'])} + beban penjualan engine {n(x['jual_engine'])} = **{n(x['dasar_lain'])}**. Belanja modal {n0(x['capex'])}.")
    w(f"- PPN masukan = ({n(x['beli_b'])} + {n(x['dasar_lain'])} + {n0(x['capex'])}) × {q(TPPN)} × {q(PMASUK)} = **{n(x['ppn_m'])}**. Setoran = saldo kurang bayar bulan lalu = **{n(x['setor'])}**. Saldo PPN = {n(x['ppn_awal'])} + {n(x['ppn_k'])} − {n(x['ppn_m'])} − {n(x['setor'])} = **{n(x['ppn_akhir'])}**.")
    w(f"- Utang PPh = {n(x['pph_awal'])} + {n(x['pph'])} − {n0(PPH25)} = **{n(x['pph_akhir'])}**.")
    w()
    w(f'### {no}.12 Modal kerja (K-90..K-96)')
    f_ = 1 + TPPN * PMASUK
    w(f"- Utang usaha = {n(x['beli_b'])} × {q(f_)} × {DPO_B} ÷ {D} = **{n(x['ub'])}**. Utang lain-lain = {n(x['dasar_lain'])} × {q(f_)} × {DPO_L} ÷ {D} = **{n(x['ul'])}**. Akrual = ({n(x['ga_tot'])} + {n(x['pool_tunai'])}) × {HAKR} ÷ {D} = **{n(x['akr'])}**.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = **{n0(x['imb'])}**. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = **{n0(x['prov'])}**.")
    w(f"- Persediaan neraca = saldo {n(x['pers_bruto'])} − penyisihan {n(x['pen_akhir'])} = **{n(x['pers'])}**.")
    w(f"- **Aset modal kerja** = piutang {n(sum(x['piut'].values()))} − cadangan {n(sum(x['ckpn'].values()))} + persediaan {n(x['pers'])} + piutang prinsipal {n(x['piut_pr'])} + uang muka vendor {n0(x['um_pr'])} + uang muka pemasok {n0(x['umpk'])} + biaya dibayar di muka {n(x['prepaid'])} + PPN lebih bayar {n(max(F(0), -x['ppn_akhir']))} + PPh lebih bayar {n(max(F(0), -x['pph_akhir']))} = **{n(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n(x['ub'])} + utang lain-lain {n(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n(x['akr'])} + utang THR {n(x['thr'])} + utang gaji {n(x['ug'])} + utang BPJS {n(x['ubp'])} + utang bonus {n(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n(max(F(0), x['pph_akhir']))} + utang PPN {n(max(F(0), x['ppn_akhir']))} + provisi {n0(x['prov'])} + pembiayaan persediaan {n(x['pemb'])} = **{n(x['mkl'])}**.")
    w()
    w(f'### {no}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n(x['lb'])} + penyusutan {n(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n(x['laba_lepas'])} − kenaikan aset modal kerja ({n(x['mka'])} − {n(x['mka0'])}) + kenaikan liabilitas modal kerja ({n(x['mkl'])} − {n(x['mkl0'])}) − pengukuran kembali imbalan kerja {n0(x['ukur'])} = **{n(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan {n0(x['hasil'])} − belanja modal {n0(x['capex'])} = **{n(x['inv'])}**. **Pendanaan sebelum rekening koran** = − angsuran {n0(ANGSURAN)} − pokok sewa {n(LS[t]['pokok'])} − dividen {n0(DIVIDEN.get(t, 0))} = **{n(x['fin0'])}**.")
    arah = 'ditarik' if x['rv'] > 0 else ('dilunasi' if x['rv'] < 0 else 'tidak bergerak')
    w(f"- Kas sebelum rekening koran = {n(x['kas0'])} + {n(x['op'])} + {n(x['inv'])} + {n(x['fin0'])} = {n(x['kas_pre'])}; kas minimum {n0(KAS_MIN)}; saldo rekening koran bulan lalu {n(x['rk0'])}, sisa plafon {n(PLAFON - x['rk0'])}. Rekening koran {arah} **{n(abs(x['rv']))}**; saldo akhir {n(x['rk'])}. **Pendanaan = {n(x['fin'])}**; arus kas bersih = **{n(x['op'] + x['inv'] + x['fin'])}**; **kas akhir = {n(x['kas'])}**.")
    w(f"- Uji silang metode langsung: kas awal {n(x['kas0'])} + penerimaan {n(x['masuk'])} − pengeluaran {n(x['keluar'])} = {n(x['kas_langsung'])} (selisih terhadap kas akhir: {n(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {no}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n(x['kas'])} + aset modal kerja {n(x['mka'])} + aset tetap ({n0(x['fa_h'])} − {n(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n(x['rou'])} + aset pajak tangguhan {n0(max(F(0), x['pt']))} = **{n(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n(x['rk'])} + liabilitas sewa {n(x['liab_sewa'])} = **{n(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(O['modal'])} + saldo laba ({n(x['sl0'])} + {n(x['lb'])} − {n0(DIVIDEN.get(t, 0))} = {n(x['sl'])}) + akumulasi OCI {n0(x['akum_oci'])} = **{n(x['ek'])}**. Aset − liabilitas − ekuitas = {n(x['aset'] - x['liab'] - x['ek'])}.")
    w()

for j, t in enumerate(T): bulan(3 + j, j, t)

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
keys = [('Pendapatan bersih', 'pend'), ('Beban pokok penjualan', 'hpp'), ('Beban penjualan', 'bj'), ('Beban umum', 'bu'), ('Lain-lain', 'lain'), ('Laba usaha', 'ebit'),
        ('Beban keuangan bersih', 'keu'), ('Laba sebelum pajak', 'lsp'), ('Laba bersih', 'lb'), ('Kas', 'kas'), ('Aset modal kerja', 'mka'), ('Liabilitas modal kerja', 'mkl'),
        ('Jumlah aset', 'aset'), ('Jumlah liabilitas', 'liab'), ('Ekuitas', 'ek'), ('Arus kas operasi', 'op'), ('Arus kas investasi', 'inv'), ('Arus kas pendanaan', 'fin'),
        ('Saldo PPN', 'ppn_akhir'), ('Utang PPh', 'pph_akhir')]
tb(['Pos'] + [NB[t] for t in T], [[nm] + [n0(R[t][k_]) for t in T] for nm, k_ in keys])

w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
tb(['Bulan', 'Identitas', 'Selisih'], [[NB[t], nm, n(v, 6)] for t, nm, v in periksa()])
w('Baris `AKUN:` laba rugi di `kunci.csv` adalah mutasi kumulatif sejak Januari; baris `AKUN:` neraca adalah saldo akhir; debit positif, kredit negatif. Jumlah semua baris `AKUN:` (tanpa `AKUN:IDLE`) ditambah saldo laba pembuka dan dikurangi dividen kumulatif = nol di setiap bulan (diuji di `tulis.py`).')
w()
w('## 8. Bukti syarat skenario (bagian P)')
w()
B = []
B.append(['1', 'Tiga bulan BP; 2 produk, 3 kanal, 2 prinsipal, 5 aktivitas, 10 pool', f'{len(T)} bulan; {len(P)} produk; {len(C)} kanal; {len(RR)} prinsipal; {len(S)} aktivitas; {len(G)} pool'])
B.append(['2', 'Permintaan berbeda antarbulan; pemenuhan < 1', f"unit terjual atasan {' / '.join(n0(JUAL[t]['atasan']) for t in T)}; alokasi tepat atasan toko {q(TEPAT[('atasan','toko')])}, bawahan konsinyasi {q(TEPAT[('bawahan','konsinyasi')])}"])
B.append(['3', 'Markdown, margin DS, promo, retur, porsi layak tidak nol', f"markdown 5–12%; margin DS 25%; promo 2–3%; retur online 8% dan 6%, toko atasan 1%; layak 70% dan 60%"])
B.append(['4', 'Parameter stok dan terima tidak nol; kebutuhan beli positif', 'unit dibeli: ' + '; '.join(f"{NB[t]} " + ' / '.join(n(INV[t][p]['beli']) for p in P) for t in T)])
B.append(['5', 'Rabat berbeda; porsi berjumlah 1 dan berbeda antarproduk; tolak, hari tagih, insentif, klaim rusak, uang muka tidak nol; kompensasi di ≥ 1 bulan', f"rabat 3% dan 1%; porsi atasan 70/30, bawahan 40/60; kompensasi: atasan Februari {n(INV['2027-02']['atasan']['komp'])}, bawahan Maret {n(INV['2027-03']['bawahan']['komp'])}"])
B.append(['6', 'Usang dan NRV tidak nol; saldo awal penyisihan tidak nol', f"penyisihan awal {n0(sum(O['penyisihan'].values()))}; beban penurunan nilai " + ' / '.join(n(R[t]['b_nrv']) for t in T)])
B.append(['7', 'Porsi dibiayai dan bunga tidak nol; saldo awal pembiayaan tidak nol', f"saldo awal {n0(O['pembiayaan'])}; bunga " + ' / '.join(n(FIN[t]['bunga']) for t in T)])
B.append(['8', 'Tidak ada syarat shift', 'tidak ada input shift tambahan'])
B.append(['9', 'Tarif pool listrik dan pemeliharaan alat diisi, air kosong; jam alat tidak nol di ≥ 2 aktivitas dan berbeda antarproduk', f"bagian bertarif listrik " + ' / '.join(n(CO[t]['_']['gerak']['listrik']) for t in T) + '; jam alat diisi di 4 aktivitas'])
B.append(['10', 'Faktor serap < 1 di ≥ 1 bulan; utilisasi ruang > utilisasi aktivitas di ≥ 1 bulan', '; '.join(f"{NB[t]}: aktivitas {fmt(CAP[t]['umax'], 4)}, ruang {fmt(CAP[t]['util_ruang'], 4)}, serap {fmt(CAP[t]['fs'], 4)}, menganggur {n0(CO[t]['_']['idle'])}" for t in T)])
B.append(['11', 'Basis upah JAM, BORONG, BULANAN; tarif tidak nol', '; '.join(f'{s} {BASIS[s]}' for s in S) + '; upah harian dan borongan ' + ' / '.join(n0(SD[t]['LANGSUNG']['upah_hb']) for t in T)])
B.append(['12', 'Porsi armada sendiri di antara 0 dan 1; dua hitungan trip berbeda', f"konsinyasi porsi 60%: Januari trip menurut titik {n4(SHIP['2027-01']['konsinyasi']['trip_a'])}, menurut muatan {n4(SHIP['2027-01']['konsinyasi']['trip_b'])}; toko: {n4(SHIP['2027-01']['toko']['trip_a'])} lawan {n4(SHIP['2027-01']['toko']['trip_b'])}"])
B.append(['13', 'Inflasi dan kenaikan upah tidak nol', f"inflasi 0,4% / 0,6% / 0,5%; upah naik 5% di Januari"])
B.append(['14', 'Porsi bersama 1; ongkos kirim dan komisi lapis umum kosong; blok K-17 kosong', 'diisi 1; tidak ada isian L1.8.KIRIM_UNIT, L1.8.KOMISI_PCT, maupun blok K-17'])
B.append(['15', 'L1.17 kosong; neraca pembuka seimbang; biaya per unit awal wajar', f"aset {n0(OPEN['aset'])} = liabilitas {n0(OPEN['liab'])} + ekuitas {n0(O['modal'] + O['saldo_laba'])}; biaya per unit awal {n0(O['hrg']['atasan'])} dan {n0(O['hrg']['bawahan'])} lawan harga perolehan Januari {n0(INV['2027-01']['atasan']['hp'])} dan {n0(INV['2027-01']['bawahan']['hp'])}"])
tb(['No', 'Syarat', 'Bukti'], B)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
