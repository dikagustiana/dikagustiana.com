# Membangkitkan KUNCI.md PRD-65 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd65/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s not in ('', '-0') else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-65: pabrik minuman beralkohol rekaan (bir dan malt, anggur, spirit dan minuman campuran)')
w()
w('Disusun dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-65, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), dan pola hitung lapis umum PRD-01. '
  'Rumus registry, paket, mesin, dan berkas tertutup tidak dibaca. Data rekaan; bisnisnya tidak nyata.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Skrip: `/home/claude/skenario_prd65/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). '
  'Tafsiran atas kalimat yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik minuman beralkohol rekaan dengan tiga produk dalam botol: **bir dan malt** (0,62 l), **anggur** (0,75 l), dan **spirit dan minuman campuran** (0,7 l). '
  'Cairan dibuat di tiga stasiun berurutan: **fermentasi dan distilasi** (menghasilkan ampas dan ragi bekas serta karbon dioksida yang dijual), '
  '**pematangan** (ada susut penguapan), dan **pembotolan dan pita** (pekerja harian per jam; stasiun ini penentu kapasitas). '
  'Malt dan ragi diimpor dalam USD dengan bea dan angkut; molase, buah, serta tutup dan label dibeli lokal. '
  'Dua kanal berizin: **distributor berizin** (diskon 3%, komisi 1%, bayar 30 hari) dan **pengecer berizin** (diskon 1%, listing, bayar 21 hari).')
w()
w('Cukai per liter: bir dilunasi saat barang keluar pabrik (langsung beban, ditunda 30 hari dengan jaminan bank), sedangkan anggur dan spirit memakai pita '
  'yang ditebus di muka, melekat pada botol, dan baru menjadi beban saat botol dijual (80% ditunda 60 hari). Botol afkir bir dan anggur mendapat refund 50% cukai melekat. '
  'Botol, krat, dan keg beredar adalah aset dengan uang jaminan dari pembeli. Anggur dijual murah di Februari (cuci gudang) sehingga NRV Februari di bawah biaya plus cukai melekat '
  'dan timbul cadangan penurunan nilai, yang dibalik di Maret. Stok bir pembuka besar membuat produksi Januari rendah sehingga utilisasi pembotolan ±76% dan ada beban kapasitas menganggur. '
  'Lini pembotolan baru (capex Januari dan Februari) siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); truk distribusi dijual Maret; THR dibayar Maret; dividen Maret. '
  'Kas lebih di Januari melunasi seluruh rekening koran. Semua input skenario (L1.17) kosong.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('Hari kalender ' + ', '.join(f'{NB[t]} {DAYS[t]}' for t in T) + '; hari libur ' + ', '.join(f'{NB[t]} {n(v("L1.1.HARI_LIBUR", t))}' for t in T) +
  '. Inflasi 0,5% per bulan; kenaikan upah 5% di Januari. Indeks inflasi: ' + ', '.join(f'{NB[t]} {n(IINF[t], 9)}' for t in T) +
  '; indeks upah ' + n(IUPAH[T[0]]) + '. Kurs: ' + ', '.join(f'{NB[t]} {f(v("L1.1.KURS", t), 0)}' for t in T) + ' (pembuka 16.000).')
w()
rows = []
for p in P:
    for c in C:
        rows.append([p, c] + [f"{f(REV[t][(p, c)]['v'], 0)} × {f(REV[t][(p, c)]['h'], 0)}" for t in T] +
                    [pc(v('L3.PRD65.DISKON_KANAL', c=c)), pc(v('L3.PRD65.RETUR_BOTOL', p=p, c=c))])
tb(['Produk', 'Kanal'] + [f'{NB[t]} botol × harga' for t in T] + ['Diskon', 'Retur'], rows)
rows = []
for p in P:
    rows.append([p, n(v('L3.PRD65.ISI_LITER', p=p)), f(v('L3.PRD65.TARIF_LITER', p=p), 0), f(TARIF[p]), n(PORSI_KELUAR[p]),
                 pc(v('L3.PRD65.PITA_RUSAK', p=p)), n(v('L3.PRD65.HARI_PITA', p=p)), pc(v('L3.PRD65.TUNDA_PCT', p=p)),
                 n(v('L3.PRD65.HARI_TUNDA', p=p)), pc(v('L3.PRD65.REFUND_PCT', p=p)),
                 ' / '.join(f(v('L3.PRD65.NRV_BOTOL', t, p=p), 0) for t in T)])
tb(['Produk', 'Liter/botol', 'Cukai/liter', 'Cukai/botol (rinci CUKAI_BOTOL)', 'Porsi lunas keluar', 'Pita rusak', 'Hari pita', 'Tunda', 'Hari tunda', 'Refund', 'NRV/botol J/F/M'], rows)
w(f'Persen jaminan penundaan cukai {pc(JAMINAN_PCT)} per tahun.')
w()
rows = []
for p in P:
    rows.append([p, n(REND[p][FERM]), n(REND[p][MATANG]), n(REND[p][BOTOL]), n(v('L3.PRD65.KOEF_AMPAS', p=p)), n(v('L3.PRD65.KOEF_CO2', p=p)),
                 n(v('L3.PRD65.HARI_JADI', p=p)), pc(v('L3.PRD65.AFKIR_PCT', p=p)), f"{n(CO[T[0]][p]['hari_wip'])}"])
tb(['Produk', 'Rendemen fermentasi', 'Rendemen pematangan (1 − susut)', 'Yield botol', 'Koef. ampas', 'Koef. CO2', 'Hari barang jadi', 'Afkir/bulan', 'Hari BDP total'], rows)
rows = []
for p in P:
    rows.append([p] + [n(resep(T[0], p, m)) for m in (MOL, MALT, BUAH, RAGI)] + [n(v('L3.PRD65.TUTUP_LABEL', p=p))] +
                [f"{n(JM[(p, s)], 9)} / {n(JO[(p, s)])}" for s in S])
tb(['Produk', 'Molase/unit masuk', 'Malt/unit masuk', 'Buah/unit masuk', 'Ragi/unit masuk', 'Tutup dan label/botol'] + [f'{s}: jam mesin / jam orang per unit masuk' for s in S], rows)
w('Kebutuhan per unit bahan cair = liter per botol × porsi bahan ÷ yield cairan per kg (K-24). Harga bahan (K-25):')
w()
rows = []
for m in M:
    rows.append([m] + [f(BH[t][m]['h']) for t in T] + [pc(v('L3.PRD65.SELISIH_BAHAN', m=m)), n(v('L3.PRD65.HARI_STOK_BAHAN', m=m)),
                 f"{f(o('L2.E3.STOK_UNIT', m=m), 0)} / {f(o('L2.E3.SALDO_BAHAN', m=m), 0)}"])
tb(['Bahan'] + [f'Harga {NB[t]}' for t in T] + ['Selisih pakai', 'Hari stok', 'Stok awal / saldo awal Rp'], rows)
w('Malt: 0,8 USD × kurs ÷ (1 − 10%); ragi: 9 USD × kurs ÷ (1 − 12%). Energi proses: uap Rp 450, listrik Rp 1.450 / 1.450 / 1.500 per satuan, × indeks inflasi.')
w()
w('Kapasitas (K-20): ' + '; '.join(f"{s}: {n(v('L3.PRD65.SHIFT_ST', s=s))} shift × {n(v('L3.PRD65.JAM_SHIFT_ST', s=s))} jam × {n(v('L3.PRD65.LINI_ST', s=s))} lini × (1 − {pc(v('L3.PRD65.HENTI_ST', s=s))})" for s in S) +
  f'. Kapasitas normal {pc(KAPN)}. Basis upah: ' + ', '.join(f'{s} {BASIS[s]}' for s in S) + '; tarif jam harian Rp 22.000 (dasar).')
w()
w('Pool overhead dasar per bulan (sebelum indeks): listrik 30 jt, air 15 jt, pemeliharaan mesin 45 jt, bangunan 8 jt, rumah tangga 6 jt, mutu 25 jt, asuransi 10 jt; '
  'tarif per jam mesin listrik 40.000, air 15.000, pemeliharaan mesin 25.000; porsi variabel SDM TL 20%, listrik 60%, air 50%, pemeliharaan mesin 40%, mutu 30%; '
  'luas bir 1.200, anggur 500, spirit 800.')
w()
rows = []
for q in Q:
    rows.append([q, n(v('L3.PRD65.KEMASAN_PER_BOTOL', q=q), 12), f(v('L3.PRD65.HARGA_KEMASAN_BEREDAR', q=q), 0), ' / '.join(n(v('L3.PRD65.BELI_KEMASAN', t, q=q)) for t in T),
                 pc(v('L3.PRD65.KEMBALI_PCT', q=q)), pc(v('L3.PRD65.HILANG_PCT', q=q)), n(v('L3.PRD65.PUTARAN', q=q)), f(v('L3.PRD65.JAMINAN_UNIT', q=q), 0),
                 f"{f(o('L2.E3.KEM_PASAR', q=q), 0)} / {f(o('L2.E3.KEM_MILIK', q=q), 0)} / {f(o('L2.E3.SALDO_KEMASAN', q=q), 0)} / {f(o('L2.E3.SALDO_JAMINAN', q=q), 0)}"])
tb(['Kemasan', 'Keluar per botol terjual', 'Harga', 'Dibeli J/F/M', 'Kembali', 'Hilang', 'Putaran', 'Jaminan/unit', 'Awal: di pasar / dimiliki / Rp / jaminan'], rows)
w('Lapis umum: SDM 5 kelompok (LANGSUNG 22 orang, TIDAK_LANGSUNG 8, STAF_PABRIK 6, JUAL 8, UMUM 7), BPJS (Kes 4% batas 12 jt, JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% batas 10 jt), '
  'THR bulan 3, bonus bulan 12, utang gaji 5 hari, BPJS 10 hari, akrual 5 hari, DPO bahan 30, DPO lain 20, PPN 11% (porsi masukan 95%), PPh 22% dengan koreksi 40 jt per bulan, '
  'PPh 25 150 jt per bulan, pinjaman berjangka 12% (angsuran 150 jt), rekening koran 15% (plafon 6 M, kas minimum 1,5 M), imbalan kerja 6 jt/bulan, pesangon Februari 8 jt, '
  'prepaid Januari 60 jt (12 bulan), sewa 40 jt/bulan di muka 24 bulan 12% mulai Februari, capex lini 600 jt + 400 jt, truk dijual Maret 600 jt, lain-lain Februari 3 jt, '
  'pendapatan bunga 1 jt/bulan, dividen Maret 1 M.')
w()
w(f"Neraca pembuka 31 Des 2026: aset {f(OPEN['aset'])} = liabilitas {f(OPEN['liab'])} + ekuitas {f(OPEN['ek'])}; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`.")
w()

w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]
    w(); w(f'### 3.{i + 1} {NB[t]} 2027 ({D} hari, indeks inflasi {n(I, 9)})'); w()
    w('**Penjualan (K-10..K-14).**'); w()
    rows = []
    for p in P:
        for c in C:
            r = x['rev'][(p, c)]
            rows.append([p, c, f"{f(r['v'], 0)} × {f(r['h'], 0)} = {f(r['kot'])}", f(r['pot']), f"{n(v('L3.PRD65.RETUR_BOTOL', p=p, c=c))} × ({f(r['kot'])} − {f(r['pot'])}) = {f(r['ret'])}", f(r['neto'])])
    tb(['Produk', 'Kanal', 'Kotor', 'Potongan', 'Retur', 'Neto (rinci PDPT_NETO)'], rows)
    w('**Rencana barang jadi dan alur unit (K-23, K-21).**'); w()
    rows = []
    for p in P:
        r = PR[t][p]
        rows.append([p, f(r['awal']), f(r['jual'], 0), f"{f(r['jual_n'], 0)} × {n(v('L3.PRD65.HARI_JADI', p=p))} ÷ {D} = {f(r['target'])}",
                     f(r['hapus']), f"{f(r['jual'], 0)} + {f(r['target'])} + {f(r['hapus'])} − {f(r['awal'])} = {f(r['prod'])}", f(r['akhir'])] +
                    [f(r['uin'][s]) for s in S])
    tb(['Produk', 'Stok awal', 'Jual', 'Target akhir', 'Dihapus', 'Produksi (VOL_PROD)', 'Stok akhir'] + [f'Masuk {s}' for s in S], rows)
    w('Unit masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir.'); w()
    w('**Jam dan utilitas (K-20, K-22, K-31).**'); w()
    rows = [[s, f"{n(cap['hk'])} hari → {f(cap['avail'][s])}", f(cap['jm_s'][s]), f(cap['jo_s'][s]), n(cap['util'][s])] for s in S]
    tb(['Tahap', 'Jam tersedia', 'Jam mesin', 'Jam orang', 'Utilisasi'], rows)
    w(f"Utilisasi penentu {n(cap['umax'])}; faktor serap = min(1; {n(cap['umax'])} ÷ 0,85) = {n(cap['fs'])}. "
      f"Jam orang per produk: " + ', '.join(f"{p} {f(cap['jo_p'][p])}" for p in P) + '; jam mesin per produk: ' + ', '.join(f"{p} {f(cap['jm_p'][p])}" for p in P) + '.')
    w()
    w('**Produk ikutan (K-23a, K-23b, K-15).**'); w()
    rows = []
    for b in B:
        k = IK[t][b]
        rows.append([b, f(k['bentuk']), f"{f(k['harga'])} × (1 − 10%) = {f(k['nrv'])}", f(k['masuk']), f"{f(k['bentuk_n'])} × 5 ÷ {D} = {f(k['target'])}",
                     f"{f(k['su'])} + {f(k['bentuk'])} − {f(k['target'])} = {f(k['ju'])}", f"({f(k['sv'])} + {f(k['masuk'])}) ÷ ({f(k['su'])} + {f(k['bentuk'])}) = {n(k['avg'])}",
                     f(k['hpp']), f(k['pdpt']), f(k['olah']), f(k['ev'])])
    tb(['Jenis', 'Terbentuk', 'NRV/unit', 'Nilai masuk', 'Target akhir', 'Terjual', 'Rata-rata', 'Beban pokok', 'Pendapatan', 'Biaya olah', 'Saldo akhir'], rows)
    w('Kredit produk ikutan per produk (KREDIT_IKUTAN): ' + ', '.join(f"{p} {f(KREDIT[t][p])}" for p in P) + '.'); w()
    w('**Bahan (K-24..K-27).**'); w()
    rows = []
    for m in M:
        h = BH[t][m]
        rows.append([m, f(h['use']), f"{f(h['use_n'])} × {n(v('L3.PRD65.HARI_STOK_BAHAN', m=m))} ÷ {D} = {f(h['target'])}",
                     f"{f(h['use'])} + {f(h['target'])} − {f(h['sq'])} = {f(h['beli'])}", f"× {f(h['h'])} = {f(h['beli_rp'])}",
                     f"({f(h['sv'])} + {f(h['beli_rp'])}) ÷ ({f(h['sq'])} + {f(h['beli'])}) = {n(h['avg'])}", f(h['use_rp']), f(h['ev'])])
    tb(['Bahan', 'Pakai (sesudah selisih)', 'Target akhir', 'Beli satuan', 'Beli Rp', 'Harga rata-rata', 'Pakai Rp', 'Saldo akhir'], rows)
    w('**SDM (K-51..K-58).**'); w()
    rows = []
    for k in K:
        s_ = SD[t][k]
        rows.append([k, f"{n(s_['hc'])} × {f(s_['dasar'])}", f(s_['gaji']), f(s_['harian']), f(s_['thr']), f(s_['bon']), f(s_['bpjs']), f(s_['tot']),
                     f(s_['thr_bayar']), f(s_['thr_ak']), f(s_['ug']), f(s_['ub'])])
    tb(['Kelompok', 'Orang × dasar upah', 'Gaji + lembur', 'Upah harian', 'THR akru', 'Bonus akru', 'BPJS', 'Biaya SDM', 'THR dibayar', 'Utang THR', 'Utang gaji', 'Utang BPJS'], rows)
    w(f"Upah harian engine (UPAH_VARIABEL) = jam orang pembotolan {f(cap['jo_s'][BOTOL])} × 22.000 × {n(IUPAH[t])} = {f(UPAH_VAR[t])}."); w()
    w('**Overhead pabrik (K-29..K-32).**'); w()
    rows = [[g, f(c_['pool'][g]), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['tet'][g] - c_['serap'][g])] + [f(CO[t][p]['alok'][g]) for p in P] for g in G]
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur'] + [f'Alokasi {p}' for p in P], rows)
    w(f"Penyusutan pabrik = tangki + lini + hak guna gudang = {f(c_['peny_pabrik'])}. Bagian mengikuti kegiatan = tarif × jam mesin {f(cap['jm_tot'])} × {n(I, 9)}: "
      + ', '.join(f"{g} {f(c_['gerak'][g])}" for g in c_['gerak']) + f"; jumlah {f(c_['gerak_tot'])}, dibagi menurut jam mesin: "
      + ', '.join(f"{p} {f(CO[t][p]['ovh_gerak'])}" for p in P) + f". Beban kapasitas menganggur (IDLE) = {f(c_['idle'])}.")
    w()
    w('**Biaya produksi, WIP, barang jadi (K-28, K-33..K-35).**'); w()
    rows = []
    for p in P:
        c = CO[t][p]
        rows.append([p, f(c['bahan']), f(c['upah']), f(c['en']['tot']), f(c['ovh']), f(c['kredit']), f(c['biaya']),
                     f"{f(c['biaya'])} × {n(c['hari_wip'])} ÷ {D} = {f(c['wip1'])}", f"{f(c['biaya'])} + {f(c['wip0'])} − {f(c['wip1'])} = {f(c['sel'])}",
                     f"({f(c['fg0'])} + {f(c['sel'])}) ÷ ({f(PR[t][p]['awal'])} + {f(PR[t][p]['prod'])}) = {n(c['cpp'])}", f(c['hpp']), f(c['afk']), f(c['fg1'])])
    tb(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead', 'Kredit ikutan', 'Biaya produksi', 'WIP akhir', 'Biaya selesai', 'Biaya/botol', 'Beban pokok', 'Afkir', 'Saldo jadi'], rows)
    w('**Pita, cukai melekat, utang cukai, NRV (K-18..K-19).**'); w()
    rows = []
    for p in P:
        k = CK[t][p]
        rows.append([p, f(k['pakai']), f"{f(k['pakai_n'])} × {n(v('L3.PRD65.HARI_PITA', p=p))} ÷ {D} = {f(k['target'])}",
                     f"{f(k['pakai'])} + {f(k['target'])} − {f(k['ps'])} = {f(k['tebus'])}", f(k['tebus_rp']), n(k['pavg']), f(k['pakai_rp']), f(k['pv1']),
                     f"({f(k['cj'])} + {f(k['pakai_rp'])}) ÷ ({f(PR[t][p]['awal'])} + {f(PR[t][p]['prod'])}) = {n(k['cavg'])}",
                     f(k['b_jual']), f(k['b_keluar']), f(k['b_hapus']), f(k['cj1'])])
    tb(['Produk', 'Pita terpakai', 'Target pita', 'Pita ditebus', 'Nilai tebus', 'Rata-rata pita', 'Nilai terpakai', 'Saldo pita', 'Cukai melekat/botol',
        'Beban cukai jual', 'Beban lunas keluar', 'Beban cukai musnah', 'Saldo cukai melekat'], rows)
    rows = []
    for p in P:
        k = CK[t][p]
        rows.append([p, f"({f(k['tebus'])} + {f(PR[t][p]['jual'], 0)} × {n(PORSI_KELUAR[p])}) × {f(TARIF[p])} = {f(k['timbul'])}",
                     f"× {n(v('L3.PRD65.TUNDA_PCT', p=p))} × {n(v('L3.PRD65.HARI_TUNDA', p=p))} ÷ {D} = {f(k['utang'])}",
                     f"{f(PR[t][p]['akhir'])} × max(0; {n(CO[t][p]['cpp'])} + {n(k['cavg'])} − {f(k['nrv_u'], 0)}) = {f(k['cad1'])}", f(k['b_nrv'])])
    tb(['Produk', 'Cukai timbul', 'Utang cukai akhir', 'Cadangan NRV', 'Beban NRV'], rows)
    w(f"Biaya jaminan penundaan = {f(x['u_cukai'])} × 1,2% ÷ 12 = {f(x['jam_cukai'])} (beban keuangan)."); w()
    w('**Kemasan beredar (K-19a).**'); w()
    rows = []
    for q in Q:
        k = KM[t][q]
        rows.append([q, f(k['keluar']), f(k['kembali']), f(k['hilang']), f(k['beli_rp']), f"{f(k['keluar'])} × {f(k['harga'], 0)} ÷ {n(k['put'])} = {f(k['peny'])}",
                     f"({f(k['saldo'])} + {f(k['beli_rp'])} − {f(k['peny'])}) ÷ ({f(k['milik'])} + {f(k['beli'])}) = {n(k['nbu'])}", f(k['hapus']), f(k['saldo1']),
                     f"{f(k['jam'])} + ({f(k['keluar'])} − {f(k['kembali'])} − {f(k['hilang'])}) × {f(k['unit_j'], 0)} = {f(k['jam1'])}", f(k['hangus'])])
    tb(['Kemasan', 'Keluar', 'Kembali', 'Hilang', 'Beli Rp', 'Penyusutan', 'Nilai buku/unit', 'Penghapusan', 'Saldo neto', 'Jaminan akhir', 'Hangus'], rows)
    w('**Laba rugi (K-37, K-44, K-45, K-100).**'); w()
    rows = [
        ['Pendapatan bersih', f"neto {f(sum(x['neto_c'].values()))} + produk ikutan {f(x['pd_ik'])}", f(x['pend'])],
        ['Beban pokok penjualan', f"produk {f(x['hpp_p'])} + menganggur {f(x['idle'])} + afkir {f(x['afk'])} + ikutan {f(x['hpp_ik'])} + cukai {f(x['ck_tot'])} "
         f"+ NRV {f(x['b_nrv'])} + penyusutan kemasan {f(x['kem_peny'])} + penghapusan kemasan {f(x['kem_hapus'])}", f(x['hpp'])],
        ['Laba kotor', '', f(x['pend'] - x['hpp'])],
        ['Beban penjualan', f"kirim {f(x['kirim'])} + komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + listing {f(x['listing'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} "
         f"+ penyusutan truk {f(x['peny_jual'])} + kerugian piutang {f(x['bck'])} + olah ikutan {f(x['olah_ik'])}", f(x['bj'])],
        ['Beban umum', f"beban tunai {f(x['ga_tot'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + penyusutan {f(x['peny_umum'])} + imbalan {f(x['imbal'])} + amortisasi {f(PP[t]['amort'])}", f(x['bu'])],
        ['Lain-lain', f"laba lepas {f(x['laba_lepas'])} + input {f(x['lain_in'])} + jaminan hangus {f(x['hangus'])}", f(x['lain'])],
        ['Laba usaha', '', f(x['ebit'])],
        ['Penyusutan total', f"aset tetap {f(x['peny_fa'])} + hak guna {f(LS[t]['peny'])} + kemasan {f(x['kem_peny'] + x['kem_hapus'])}", f(x['peny_tot'])],
        ['EBITDA', '', f(x['ebitda'])],
        ['Beban keuangan bersih', f"bunga berjangka {f(x['bunga_ki'])} + bunga RK {f(x['bunga_rk'])} + bunga sewa {f(LS[t]['bunga'])} + jaminan cukai {f(x['jam_cukai'])} − bunga {f(x['pdpt_bunga'])}", f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])],
        ['PPh tahun berjalan', f"max(0; {f(x['pkp'])}) × 22%", f(x['pph_ytd'])],
        ['Beban pajak kini', 'selisih PPh tahun berjalan', f(x['pph'])],
        ['Laba bersih = laba komprehensif', '', f(x['lb'])]]
    tb(['Pos', 'Rincian', 'Nilai'], rows)
    w('**Pajak dan modal kerja (K-80..K-96).**'); w()
    rows = [
        ['PPN keluaran', f"({f(sum(x['neto_c'].values()))} + {f(x['pd_ik'])}) × 11%", f(x['ppn_k'])],
        ['Dasar non-bahan', f"beban umum {f(x['ga_tot'])} + pool tunai {f(x['pool_tunai'])} + energi {f(x['energi'])} + kirim {f(x['kirim'])} + promosi {f(x['promosi'])} + listing {f(x['listing'])} + olah {f(x['olah_ik'])}", f(x['dasar_lain'])],
        ['PPN masukan', f"(bahan {f(x['beli_b'])} + non-bahan {f(x['dasar_lain'])} + capex {f(x['capex'])} + kemasan {f(x['kem_beli'])}) × 11% × 95%", f(x['ppn_m'])],
        ['Saldo PPN', f"{f(x['ppn_awal'])} + {f(x['ppn_k'])} − {f(x['ppn_m'])} − setor {f(x['setor'])}", f(x['ppn_akhir'])],
        ['Utang PPh', f"{f(x['pph_awal'])} + {f(x['pph'])} − {f(x['pph25'])}", f(x['pph_akhir'])],
        ['Piutang', ' + '.join(f"{f(x['neto_c'][c])} × 1,11 × {n(v('L1.14.DSO', c=c))} ÷ {D}" for c in C), f(sum(x['piut'].values()))],
        ['Cadangan kerugian piutang', '', f(sum(x['ckpn'].values()))],
        ['Persediaan', f"bahan {f(x['pers_b'])} + WIP {f(x['pers_w'])} + jadi {f(x['pers_fg'])} + ikutan {f(x['pers_i'])} + pita {f(x['pers_pita'])} + cukai melekat {f(x['pers_cj'])} − cadangan {f(x['cad'])}", f(x['pers'])],
        ['Biaya dibayar di muka', f"{f(PP[t]['awal'])} + {f(PP[t]['bayar'])} − {f(PP[t]['amort'])}", f(x['prepaid'])],
        ['Aset modal kerja', '', f(x['mka'])],
        ['Utang usaha bahan', f"{f(x['beli_b'])} × 1,1045 × 30 ÷ {D}", f(x['ub'])],
        ['Utang lain-lain', f"{f(x['dasar_lain'])} × 1,1045 × 20 ÷ {D}", f(x['ul'])],
        ['Akrual', f"({f(x['ga_tot'])} + {f(x['pool_tunai'])} + {f(x['energi'])}) × 5 ÷ {D}", f(x['akr'])],
        ['Utang THR / gaji / BPJS / bonus', f"{f(x['thr'])} / {f(x['ug'])} / {f(x['ubp'])} / {f(x['bon'])}", f(x['thr'] + x['ug'] + x['ubp'] + x['bon'])],
        ['Liabilitas imbalan', f"{f(x['imb0'])} + {f(x['imbal'])} − {f(x['pesangon'])}", f(x['imb'])],
        ['Utang cukai + jaminan kemasan', f"{f(x['u_cukai'])} + {f(x['jam_kem'])}", f(x['u_cukai'] + x['jam_kem'])],
        ['Liabilitas modal kerja', 'termasuk saldo PPN dan utang PPh bertanda', f(x['mkl'])]]
    tb(['Pos', 'Rincian', 'Nilai'], rows)
    w('**Arus kas dan neraca (K-71, K-102, K-103).**'); w()
    rows = [
        ['Arus kas operasi', f"{f(x['lb'])} + {f(x['peny_tot'])} − {f(x['laba_lepas'])} − ({f(x['mka'])} − {f(x['mka0'])}) + ({f(x['mkl'])} − {f(x['mkl0'])})", f(x['op'])],
        ['Arus kas investasi', f"hasil {f(x['hasil'])} − capex {f(x['capex'])} − kemasan {f(x['kem_beli'])}", f(x['inv'])],
        ['Pendanaan sebelum RK', f"− angsuran {f(x['angs'])} − pokok sewa {f(LS[t]['pokok'])} − dividen {f(x['dividen'])}", f(x['fin0'])],
        ['Kas sebelum RK', f"{f(x['kas0'])} + {f(x['op'])} + {f(x['inv'])} + {f(x['fin0'])}", f(x['kas_pre'])],
        ['Penarikan (pelunasan) RK', f"kas minimum 1,5 M; saldo RK awal {f(x['rk0'])}", f(x['rv'])],
        ['Arus kas pendanaan', '', f(x['fin'])],
        ['Arus kas bersih', '', f(x['op'] + x['inv'] + x['fin'])],
        ['Kas akhir', f"sama dengan kas metode langsung {f(x['kas_langsung'])}", f(x['kas'])],
        ['Aset tetap neto + AdP + hak guna + kemasan', f"{f(x['fa_h'])} − {f(x['fa_ak'])} + {f(x['adp'])} + {f(x['rou'])} + {f(x['kem'])}", f(x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'] + x['kem'])],
        ['Jumlah aset', '', f(x['aset'])],
        ['Jumlah liabilitas', f"MK {f(x['mkl'])} + berjangka {f(x['ki'])} + RK {f(x['rk'])} + sewa {f(x['liab_sewa'])}", f(x['liab'])],
        ['Ekuitas', f"modal {f(x['modal'])} + saldo laba {f(x['sl0'])} + {f(x['lb'])} − {f(x['dividen'])}", f(x['ek'])],
        ['Selisih aset − liabilitas − ekuitas', '', f(x['aset'] - x['liab'] - x['ek'])]]
    tb(['Pos', 'Rincian', 'Nilai'], rows)
    if t == T[1]:
        w(f"Sewa: nilai kini 40 jt × anuitas di muka 24 bulan 1% = {f(LS[t]['pv'])}; penyusutan hak guna {f(LS[t]['peny'])} per bulan; liabilitas akhir Februari {f(LS[t]['liab'])}.")
        w()
    if t == T[2]:
        d = FA[t][A[2]]
        w(f"Pelepasan truk: hasil {f(d['hasil'])} − (harga {f(d['lepas_h'])} − akumulasi {f(d['lepas_ak'])}) = {f(d['laba'])}.")
        w()

w('## 4. Ringkasan kunci (rupiah dibulatkan)')
w()
keys = ['L1.15.PENDAPATAN', 'L1.15.HPP', 'L1.15.LABA_KOTOR', 'L1.15.BEBAN_JUAL', 'L1.15.BEBAN_UMUM', 'L1.15.LAIN', 'L1.15.EBIT', 'L1.15.KEUANGAN',
        'L1.15.LSP', 'L1.13.PPH', 'L1.15.LABA_BERSIH', 'L1.15.KAS', 'L1.15.MK_ASET', 'L1.15.MK_LIAB', 'L1.15.TOTAL_ASET', 'L1.15.TOTAL_LIAB',
        'L1.15.EKUITAS', 'L1.15.AK_OPERASI', 'L1.15.AK_INVESTASI', 'L1.15.AK_PENDANAAN', 'L1.13.SALDO_PPN', 'L1.13.UTANG_PPH']
KUv = {(r['pos'], r['periode']): int(r['nilai']) for r in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
tb(['Pos'] + [NB[t] for t in T], [[k] + [f(KUv[(k, t)], 0) for t in T] for k in keys])
w('Daftar lengkap: `kunci.csv` (semua pos POS-LAPORAN dan akun TB) dan `kunci_rinci.csv` (semua pos POS-RINCI, 6 desimal).')
# revisi 11: akun BIAYA_DISERAP
KU11 = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
w('## 5. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)')
w()
w('Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk paket ini. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|---|')
for t in T:
    k11 = [sum(CO[t][p]['upah'] for p in P), sum(CO[t][p]['en']['tot'] for p in P), sum(CO[t][p]['ovh_alok'] for p in P), sum(CO[t][p]['ovh_gerak'] for p in P)]
    w('| ' + ' | '.join([t] + [f(v_) for v_ in k11] + [f(sum(k11)), f(KU11[('AKUN:BIAYA_DISERAP', t)], 0)]) + ' |')
w()
w('Pemeriksaan silang: biaya SDM kelompok LANGSUNG + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur.')
w()
w('| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |')
w('|---|---|---|---|---|---|---|')
for t in T:
    c11 = CO[t]['_']
    s11 = [SD[t]['LANGSUNG']['tot'] * v('L3.PRD65.PORSI_BERSAMA_PABRIK', t), sum(CO[t][p]['en']['tot'] for p in P), sum(c11['pool'].values()), c11['gerak_tot'], c11['idle']]
    w('| ' + ' | '.join([t] + [f(v_) for v_ in s11] + [f(sum(s11[:4]) - s11[4])]) + ' |')
w()
w('Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
