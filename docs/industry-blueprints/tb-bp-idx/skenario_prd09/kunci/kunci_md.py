# Membangkitkan KUNCI.md PRD-09 dari hitung.py: aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd09/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
import sys
FOLDER_TULIS = sys.argv[1] if len(sys.argv) > 1 else OUT
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s not in ('', '-0') else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def row3(label, fn, d=2): return [label] + [f(fn(t), d) for t in T]
H3 = ['Pos'] + [NB[t] for t in T]

w('# KUNCI PRD-09: kebun kelapa sawit dan PKS dalam satu entitas (REKAAN)')
w()
w('Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-09, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, '
  '`AKUN-TB.csv`, masukan yang sudah ada di `masukan/` (tidak diubah), dan pola lapis umum PRD-01. Tidak ada registry, rumus, mesin, '
  'keluaran mesin, atau isi `tertutup/` yang dibaca. Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma). Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` dibulatkan '
  'ke rupiah dan `kunci_rinci.csv` ke 6 desimal. Skrip: `/home/claude/skenario_prd09/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Satu entitas perkebunan sawit rekaan dengan kebun inti dan pabrik kelapa sawit (PKS) sendiri. **Kebun (E4)** punya empat blok: satu blok '
  'tanaman belum menghasilkan (TBM, 53.000 pokok, ditambah tanam 50 ha pada Februari) dan tiga blok tanaman menghasilkan (muda, prima, tua). '
  'TBS yang dipanen disimpan setengah hari di kebun, lalu dijual: hampir seluruhnya ke PKS sendiri pada harga sama dengan biaya rata-rata per kg, '
  'sisanya ke pabrik pihak ketiga. **PKS (E3)** mengolah TBS kebun sendiri, plasma, dan pihak ketiga dalam tiga tahap menjadi CPO, dengan tandan '
  'kosong, inti sawit, dan cangkang sebagai produk ikutan. CPO dijual ke kilang domestik dan pembeli ekspor. Februari musim trek: panen turun, '
  'pengapalan ekspor kecil, stok CPO naik, dan PKS berjalan di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. '
  'Biaya SDM pabrik (LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK) dan penyusutan PABRIK dipikul kebun 65% dan PKS 35%. '
  'Lapis umum: boiler dan turbin baru (belanja Januari dan Februari, siap Februari), tangki timbun sewaan mulai Februari, truk tangki CPO dijual Maret, '
  'THR dibayar Maret, dividen Rp12 miliar Maret yang membuat rekening koran ditarik lagi.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[NB[t], DAYS[t], DAYS[t] - HK[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong; tanpa valas. Porsi biaya bersama kebun 0,65 dan PKS 0,35. Tarif jam harian Rp18.000 (× indeks upah).')
w()
w('### Kebun (E4)')
tb(['Blok', 'Hamparan', 'Pokok awal', 'Pokok/ha', 'Luas ha (Jan/Feb/Mar)', 'Mortalitas/bln', 'Porsi TM', 'Kapitalisasi', 'HK/ha/thn',
    'Pupuk kg/pokok/thn', 'Herbisida l/pokok/thn', 'Janjang/pokok/hari', 'BJR kg', 'Umur awal', 'Aset bio awal'],
   [[h, HAMP[h], f(PO[T[0]][h]['awal'], 0), n(PO[T[0]][h]['ph_ha']), ' / '.join(f(E4[t]['blk'][h]['luas'], 0) for t in T),
     pc(PO[T[0]][h]['mort']), n(PO[T[0]][h]['ptm']), n(E4[T[0]]['blk'][h]['pk']), n(V('L3.PRD09.HK_HA_TAHUN', ix(h=h))),
     n(V('L3.PRD09.DOSIS_TAHUN', ix(h=h, m='pupuk'))), n(V('L3.PRD09.DOSIS_TAHUN', ix(h=h, m='herbisida dan pestisida'))),
     ' / '.join(n(V('L3.PRD09.JANJANG_POKOK_HARI', ix(h=h), t)) for t in T), n(V('L3.PRD09.BJR', ix(h=h))),
     f(PO[T[0]][h]['umur0'], 0), f(E4[T[0]]['blk'][h]['bio0'], 0)] for h in H])
w('Tanam Februari di blok TBM: 50 ha × 136 = 6.800 pokok, bibit Rp45.000/pokok, afkir bibit 3%, umur tanam 365 hari. Umur ekonomis 9.125 hari. '
  'Porsi bulan 0,5 untuk semua blok. Jam per HK 7.')
tb(['Hamparan', 'Ancak', 'Pokok/ancak', 'Orang/ancak', 'Jam/orang/hari', 'Borongan rawat/pokok-hari', 'Premi/janjang'],
   [[s, n(V('L3.PRD09.JML_ANCAK', ix(s=s))), n(V('L3.PRD09.POKOK_ANCAK', ix(s=s))), n(V('L3.PRD09.PEMANEN_ANCAK', ix(s=s))),
     n(V('L2.E4.JAM_ORANG_HARI', ix(s=s))), n(V('L3.PRD09.BORONG_RAWAT', ix(s=s))), n(V('L3.PRD09.PREMI_JANJANG', ix(s=s)))] for s in SH])
w('Pupuk Rp7.200/7.200/7.500 per kg (selisih pemakaian 2%, hari stok 20; awal 150.000 kg senilai Rp1,08 miliar); herbisida Rp85.000/l (hari stok 30; '
  'awal 3.000 l senilai Rp255 juta). Harga TBS ke pihak ketiga Rp2.620/2.580/2.680. Hari stok TBS kebun 0,5, susut persediaan 1%, susut pengolahan 1%. '
  'Stok TBS awal 80.000 kg senilai Rp92 juta. Utilisasi normal kebun 0,90.')
w('Pool kebun dasar per bulan (× indeks inflasi): listrik dan air 30 jt (tarif 0,02/pokok-hari), pemeliharaan jalan 180 jt, sanitasi 60 jt (tarif 1/pokok-hari), '
  'rumah tangga dan keamanan 120 jt, riset agronomi 25 jt, asuransi 40 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, sanitasi 50%.')
w()
w('### PKS (E3)')
tb(['Kanal', 'Volume Jan/Feb/Mar (kg)', 'Harga Jan/Feb/Mar', 'Potongan FFA', 'Klaim'],
   [[c, ' / '.join(f(VJ[t][c], 0) for t in T), ' / '.join(f(E3[t]['kan'][c]['hj'], 0) for t in T),
     pc(V('L3.PRD09.POTONGAN_FFA', ix(p=CPO, c=c))), pc(V('L2.E3.KLAIM_PCT', ix(p=CPO, c=c)))] for c in C3])
tb(['Tahap', 'Basis upah', 'Rendemen', 'Jam mesin/kg masuk', 'Jam orang/kg masuk', 'Jam tersedia/bln (hari kerja × 14 × (1−henti))'],
   [[s, BASIS[s], f'1 − Σkoef − loss = {n(REND[s])}', n(V('L3.PRD09.JAM_MESIN_KG', ix(p=CPO, s=s)), 12),
     n(V('L2.E3.JAM_ORANG_UNIT', ix(p=CPO, s=s))), ' / '.join(n(CAP[t]['avail'][s], 2) for t in T)] for s in S3])
w('Hari stok CPO 12, susut tangki 0,1%/bln, hari WIP 0,5, kapasitas normal 0,75, borongan klarifikasi Rp25/kg keluar. Stok CPO awal 600.000 kg senilai Rp4,56 miliar; WIP awal Rp190 juta.')
tb(['Produk ikutan', 'Tahap', 'Koefisien', 'Harga/kg', 'Biaya olah dan jual', 'NRV/kg', 'Hari stok', 'Stok awal', 'Saldo awal'],
   [[b, TAHAP_IK[b], n(KOEF[(b, TAHAP_IK[b])]), f(IK[T[0]][b]['harga'], 0), pc(IK[T[0]][b]['pct']), f(IK[T[0]][b]['nrv'], 2),
     n(V('L3.PRD09.DIO_IKUTAN_L3', ix(b=b))), f(IK[T[0]][b]['su'], 0), f(IK[T[0]][b]['sv'], 0)] for b in B])
tb(['Bahan', 'Porsi per kg TBS diolah (Jan/Feb/Mar)', 'Harga bersih Jan/Feb/Mar', 'Hari stok', 'Stok awal', 'Saldo awal'],
   [[m, ' / '.join(n(V('L3.PRD09.PORSI_BAHAN_MASUK', ix(p=CPO, m=m), t)) for t in T), ' / '.join(f(BH3[t][m]['h'], 4) for t in T),
     n(V('L3.PRD09.DIO_BAHAN_PKS', ix(m=m))), f(BH3[T[0]][m]['sq'], 0), f(BH3[T[0]][m]['sv'], 0)] for m in M3])
w('Harga TBS plasma = harga × (1 − 2%) ÷ (1 − 3%); pihak ketiga = harga × (1 − 4%) ÷ (1 − 5%); TBS kebun sendiri = biaya rata-rata per kg TBS kebun bulan itu (K-25). '
  'Bahan kimia: selisih pemakaian 2%. Energi: listrik 0,004/0,008/0,006 kWh per kg masuk tiga tahap @Rp1.450; solar 0,0006 l/kg masuk sterilisasi @Rp13.500 (× indeks inflasi).')
w('Pool PKS dasar (× indeks inflasi): listrik 120 jt (tarif 150.000/jam mesin), air 60 jt (40.000), pemeliharaan mesin 250 jt (200.000), bangunan 40 jt, rumah tangga 50 jt, '
  'mutu 45 jt, asuransi 60 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan mesin 40%, mutu 30%.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Dasar upah (× 1,05)'],
   [[k, f(SD[T[0]][k]['hc'], 0), f(V('L1.9.GAJI_POKOK', ix(k=k)) + V('L1.9.TUNJANGAN', ix(k=k)), 0), pc(V('L1.9.LEMBUR_PCT', ix(k=k))),
     f(SD[T[0]][k]['dasar'], 0)] for k in K])
w('THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Hari gaji belum dibayar 5, BPJS 10, akrual 5, DPO bahan 7, DPO lain 15. Imbalan kerja 60 jt/bln, pesangon Februari 80 jt. '
  'Beban umum dasar: sewa kantor 40 jt, jasa profesional 75 jt, ATK 8 jt. Promosi 10 jt. Ongkos kirim/kg: domestik 120, ekspor 250, pabrik pihak ketiga 60. '
  'Komisi ekspor 0,5%. DSO 14/30/7 hari, cadangan 0,3%/0,2%/0,5%, porsi kena PPN 1/0/1 (domestik/ekspor/pihak ketiga). PPN 11%, porsi PPN masukan 0,6. '
  'PPh 22%, koreksi 40 jt/bln, PPh 25 900 jt/bln. Kredit investasi Rp25 miliar 10% (angsuran 400 jt/bln); rekening koran Rp5 miliar 12%, plafon 20 miliar, kas minimum 8 miliar.')
w()
tb(['Aset', 'Tujuan', 'Umur (bln)', 'Nilai sisa', 'Harga awal', 'Akum awal', 'Penyusutan Jan/Feb/Mar'],
   [[a, TUJ[a], AS[a]['umur'], f(AS[a]['sisa'], 0), f(AS[a]['h0'], 0), f(AS[a]['ak0'], 0), ' / '.join(f(FA[t][a]['peny'], 2) for t in T)] for a in A])
w(f'Sewa tangki: 24 × Rp150 jt di muka, 12%/thn. Nilai kini = 150.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(PV)}; penyusutan {f(PV / SW_MASA)}/bln. '
  f'Laba (rugi) pelepasan truk Maret = 1.300.000.000 − (2.400.000.000 − {f(FA["2027-03"]["truk tangki CPO"]["lepas_ak"])}) = {f(FA["2027-03"]["truk tangki CPO"]["laba"])}.')
w()

# ------------------------------------------------------------------ langkah hitung
w('## 3. Kebun (E4) per bulan')
w()
for t in T:
    D = DAYS[t]; e4 = E4[t]; u4 = UPAH4[t]
    w(f'### {NB[t]} ({D} hari, {n(HK[t])} hari kerja)')
    rows = []
    for h in H:
        po = PO[t][h]
        rows.append([h, f'{f(po["awal"], 4)} + {f(po["masuk"], 0)} − {f(po["mati"], 4)} = **{f(po["akhir"], 4)}**',
                     f'[{f(po["awal"], 4)} + ({f(po["masuk"], 0)} − {f(po["mati"], 4)}) × 0,5] × {D} = **{f(po["ph"], 4)}**',
                     f'**{f(po["umur"], 0)}**', f'{f(po["php"], 2)} × {n(V("L3.PRD09.JANJANG_POKOK_HARI", ix(h=h), t))} = {f(po["jjg"], 4)} jjg × {n(V("L3.PRD09.BJR", ix(h=h)))} = **{f(po["kg"], 4)}**',
                     f'{f(po["ph"], 2)} × {n(po["jo_ph"], 10)} = **{f(po["jo"], 4)}**'])
    tb(['Blok', 'Pokok akhir (awal + masuk − mati) [POP]', 'Pokok-hari terisi [EKOR_HARI]', 'Umur [UMUR]', 'Kg TBS dipanen [HASIL_KG]', 'Jam orang [JAM_ORANG_H]'], rows)
    w('Pokok mati = masuk × afkir + (awal + masuk × (1 − afkir)) × mortalitas. Jam orang per pokok-hari = HK/ha/thn × 7 ÷ pokok/ha ÷ 12 ÷ hari kalender.')
    w()
    tb(['Hamparan', 'Kapasitas pokok-hari', 'Jam dibutuhkan', 'Jam tersedia (orang × 7 × hari kerja)', 'Jam kurang [JAM_KURANG]', 'Janjang rata-rata', 'Tarif borongan/pokok-hari'],
       [[s, f(HM[t][s]['kap'], 0), f(HM[t][s]['butuh'], 4), f'{f(HM[t][s]["orang"], 0)} × 7 × {n(HK[t])} = {f(HM[t][s]["sedia"], 0)}',
         f'**{f(HM[t][s]["kurang"], 4)}**', n(HM[t][s]['jrata'], 8), f(HM[t][s]['tarif'], 6)] for s in SH])
    w(f'Utilisasi rata-rata kebun [UTIL_RATA] = {f(u4["ph_tot"], 2)} ÷ {f(u4["kap_tot"], 0)} = **{n(u4["util"], 8)}**; faktor serap = min(1; {n(u4["util"], 6)} ÷ 0,9) = {n(u4["fs"])}.')
    w(f'Upah harian dan borongan kebun [E4.UPAH_VARIABEL] = ({f(sum(HM[t][s]["kurang"] for s in SH), 4)} × 18.000 + '
      + ' + '.join(f'{f(HM[t][s]["ph"], 2)} × {f(HM[t][s]["tarif"], 6)}' for s in SH) + f') × {n(IUPAH[t])} = **{f(u4["tot"])}**.')
    w()
    tb(['Bahan', 'Pemakaian [PAKAI_M]', 'Target stok', 'Stok awal', 'Pembelian', 'Harga', 'Pembelian Rp [BELI_RP]', 'Harga rata-rata', 'Saldo akhir'],
       [[m, f(BH4[t][m]['use'], 4), f(BH4[t][m]['target'], 4), f(BH4[t][m]['sq'], 4), f(BH4[t][m]['beli'], 4), f(BH4[t][m]['harga'], 0),
         f'**{f(BH4[t][m]["beli_rp"])}**', f(BH4[t][m]['avg'], 6), f(BH4[t][m]['ev'])] for m in M4])
    tb(['Pool kebun', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Bagian mengikuti kegiatan'],
       [[g, f(e4['pool'][g]), f(e4['var'][g]), f(e4['tet'][g]), f(e4['gerak'].get(g, 0))] for g in G4])
    w(f'Pool 1–2 = biaya SDM kelompok × 0,65; pool 3 = penyusutan PABRIK ({f(PENY_PABRIK[t])}) × 0,65. Beban kapasitas menganggur kebun = {f(e4["idle"])}. '
      f'Biaya SDM LANGSUNG × 0,65 = {f(SD[t]["LANGSUNG"]["tot"])} × 0,65 = {f(e4["Ltot"])} dibagi menurut jam orang blok.')
    w()
    rows = []
    for h in H:
        b_ = e4['blk'][h]
        rows.append([h, f(b_['bahan']), f'**{f(b_["upah"])}**', f'**{f(b_["ovh"])}**', f(b_['biaya']), f'**{f(b_["kapital"])}**',
                     f'{f(b_["bio0"])} + {f(b_["bibit"])} + {f(b_["kapital"])} = {f(b_["tersedia"])}',
                     f'{f(PO[t][h]["mati"], 4)} × {f(b_["bpp"], 4)} = **{f(b_["mati_rp"])}**',
                     f'× {n(b_["ptm"] if "ptm" in b_ else PO[t][h]["ptm"])} × {D} ÷ {f(b_["sisa"], 0)} = **{f(b_["amort"])}**', f'**{f(b_["bio1"])}**'])
    tb(['Blok', 'Pupuk + herbisida', 'Upah langsung [UPAH_H]', 'Overhead [OVH_H]', 'Biaya blok', 'Dikapitalisasi [KAPITAL]', 'Biaya tersedia (awal + bibit + kapital)',
        'Beban kematian [KEMATIAN_RP]', 'Amortisasi (tersedia − kematian) [AMORT]', 'Aset bio akhir [BIO_BIAYA]'], rows)
    w(f'Sisa hari produksi = 9.125 − umur akhir + {D}. TBS jadi = Σ kg × (1 − 1%) = {f(e4["jadi"], 4)} kg; biaya masuk = Σ (biaya blok TM + amortisasi) = {f(e4["masuk_rp"])}.')
    w(f'Persediaan TBS: target = {f(e4["jadi"], 4)} × 0,5 ÷ {D} = {f(e4["target"], 4)}; susut = {f(e4["tq0"], 4)} × 1% = {f(e4["susut"], 4)}; '
      f'volume jual [JUAL_P] = {f(e4["tq0"], 4)} + {f(e4["jadi"], 4)} − {f(e4["target"], 4)} − {f(e4["susut"], 4)} = **{f(e4["jual"], 4)}** kg.')
    w(f'Biaya rata-rata per kg TBS [HPP_KG] = ({f(e4["tv0"])} + {f(e4["masuk_rp"])}) ÷ ({f(e4["tq0"], 4)} + {f(e4["jadi"], 4)}) = **{f(e4["hppkg"], 6)}**. '
      f'Beban pokok TBS = {f(e4["hpp_tbs"])}; susut = {f(e4["susut_rp"])}; saldo akhir [SALDO_HASIL] = **{f(e4["tv1"])}**.')
    w(f'Kanal: PKS sendiri {f(e4["kan"][PKS_SENDIRI]["vol"], 4)} kg × {f(e4["hppkg"], 6)} = {f(e4["kan"][PKS_SENDIRI]["neto"])} (penjualan internal [PDPT_INTERNAL]); '
      f'pihak ketiga {f(e4["kan"][PIHAK3]["vol"], 4)} kg × {f(e4["kan"][PIHAK3]["hj"], 0)} = {f(e4["kan"][PIHAK3]["neto"])}.')
    w(f'Beban pokok kebun [E4.IF_HPP] = {f(e4["hpp_tbs"])} + {f(e4["idle"])} + {f(e4["mati_tot"])} + {f(e4["susut_rp"])} = **{f(e4["if_hpp"])}**.')
    w()

w('## 4. PKS (E3) per bulan')
w()
for i, t in enumerate(T):
    D = DAYS[t]; e3 = E3[t]; pr = PR[t]; cap = CAP[t]
    w(f'### {NB[t]}')
    w(f'Produksi CPO [VOL_PROD] = jual {f(pr["jual"], 0)} + target {f(JUAL3[nxt_t(i)], 0)} × 12 ÷ {D} = {f(pr["target"], 4)} + susut tangki {f(pr["awal"], 4)} × 0,1% = {f(pr["hapus"], 4)} '
      f'− stok awal {f(pr["awal"], 4)} = **{f(pr["prod"], 4)}** kg; stok akhir {f(pr["akhir"], 4)}.')
    w(f'TBS diolah [INPUT_UNIT] = {f(pr["prod"], 4)} ÷ (0,772 × 0,40 × 0,68) = **{f(pr["input"], 4)}** kg.')
    tb(['Tahap', 'Kg masuk', 'Kg keluar', 'Jam mesin', 'Jam tersedia', 'Utilisasi', 'Jam orang'],
       [[s, f(pr['uin'][s], 4), f(pr['uout'][s], 4), f(cap['jm'][s], 4), f(cap['avail'][s], 2), n(cap['util'][s], 8), f(cap['jo'][s], 4)] for s in S3])
    w(f'Utilisasi penentu [UTIL_PENENTU] = **{n(cap["umax"], 8)}** ({cap["penentu"]}); faktor serap [FAKTOR_SERAP] = min(1; {n(cap["umax"], 8)} ÷ 0,75) = **{n(cap["fs"], 8)}**.')
    w(f'Upah harian dan borongan PKS [E3.UPAH_VARIABEL] = ({f(cap["jo"][S3[1]], 4)} × 18.000 + {f(pr["uout"][S3[2]], 4)} × 25) × {n(IUPAH[t])} = **{f(UPAH3[t]["tot"])}**.')
    w()
    tb(['Produk ikutan', 'Terbentuk [VOL_IKUTAN]', 'Nilai masuk (× NRV)', 'Target stok', 'Terjual', 'Pendapatan [PDPT_IKUTAN]', 'Rata-rata/kg', 'Beban pokok', 'Saldo akhir [SALDO_IKUTAN]'],
       [[b, f(IK[t][b]['bentuk'], 4), f(IK[t][b]['masuk']), f(IK[t][b]['target'], 4), f(IK[t][b]['ju'], 4), f(IK[t][b]['pdpt']),
         f(IK[t][b]['avg'], 6), f(IK[t][b]['hpp']), f(IK[t][b]['ev'])] for b in B])
    w(f'Kredit produk ikutan [KREDIT_IKUTAN] = **{f(e3["kredit"])}**; beban olah dan jual = {f(e3["olah_ik"])}.')
    w()
    tb(['Bahan', 'Pemakaian [PAKAI_M]', 'Harga [HARGA_BAHAN]', 'Target stok', 'Pembelian kg', 'Pembelian Rp [BELI_RP]', 'Harga rata-rata', 'Nilai dipakai', 'Saldo akhir'],
       [[m, f(BH3[t][m]['use'], 4), f(BH3[t][m]['h'], 6), f(BH3[t][m]['target'], 4), f(BH3[t][m]['beli'], 4), f(BH3[t][m]['beli_rp']),
         f(BH3[t][m]['avg'], 6), f(BH3[t][m]['use_rp']), f(BH3[t][m]['ev'])] for m in M3])
    tb(['Pool PKS', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
       [[g, f(e3['pool'][g]), f(e3['var'][g]), f(e3['tet'][g]), f(e3['serap'][g]), f(e3['gerak'].get(g, 0))] for g in G3])
    w(f'Overhead CPO [OVH_PRODUK] = Σ (variabel + tetap terserap) {f(e3["ovh_alok"])} + bagian mengikuti kegiatan {f(e3["gerak_tot"])} = **{f(e3["ovh"])}**. '
      f'Beban kapasitas menganggur [E3.IDLE] = Σ tetap × (1 − {n(cap["fs"], 8)}) = **{f(e3["idle"])}**.')
    w(f'Energi = {f(e3["energi"])}; upah langsung = SDM LANGSUNG × 0,35 = {f(e3["upah"])}; bahan = {f(e3["bahan"])}.')
    w(f'Biaya produksi [BIAYA_PROD] = {f(e3["bahan"])} + {f(e3["upah"])} + {f(e3["energi"])} + {f(e3["ovh"])} − {f(e3["kredit"])} = **{f(e3["biaya"])}**. '
      f'WIP akhir = × 0,5 ÷ {D} = {f(e3["wip1"])}; biaya selesai = {f(e3["sel"])}.')
    w(f'Biaya per kg [HPP_UNIT] = ({f(e3["fg0"])} + {f(e3["sel"])}) ÷ ({f(pr["awal"], 4)} + {f(pr["prod"], 4)}) = **{f(e3["cpp"], 6)}**; '
      f'beban pokok CPO = {f(e3["hpp"])}; susut tangki = {f(e3["afk"])}; saldo jadi akhir = {f(e3["fg1"])}.')
    w(f'Beban pokok PKS [E3.IF_HPP] = {f(e3["hpp"])} + {f(e3["idle"])} + {f(e3["afk"])} + {f(e3["hpp_ik"])} = **{f(e3["if_hpp"])}**.')
    w()

w('## 5. SDM per bulan (K-50..K-58)')
w()
for t in T:
    w(f'### {NB[t]}')
    tb(['Kelompok', 'Gaji', 'Upah harian dan borongan', 'THR', 'Bonus', 'BPJS', 'Jumlah biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, f(SD[t][k]['gaji']), f(SD[t][k]['upah']), f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']), f(SD[t][k]['tot']),
         f(SD[t][k]['ug']), f(SD[t][k]['ub']), f(SD[t][k]['thr_ak'])] for k in K])
    w(f'Upah harian kelompok LANGSUNG [IF.UPAH_VARIABEL] = PKS {f(UPAH3[t]["tot"])} + kebun {f(UPAH4[t]["tot"])} = **{f(SD[t]["LANGSUNG"]["upah"])}**.')
    w()

w('## 6. Laporan per bulan')
w()
def rows(items): return [[lab] + [f(fn(t)) for t in T] for lab, fn in items]
tb(H3, rows([
    ('Pendapatan neto kanal (Σ 4 kanal)', lambda t: sum(R[t]['neto_c'].values())),
    ('+ Penjualan produk ikutan', lambda t: R[t]['pd_ik']),
    ('− Penjualan internal', lambda t: R[t]['internal']),
    ('**Pendapatan bersih**', lambda t: R[t]['pend']),
    ('Beban pokok PKS', lambda t: E3[t]['if_hpp']), ('+ Beban pokok kebun', lambda t: E4[t]['if_hpp']),
    ('− Penjualan internal', lambda t: R[t]['internal']), ('**Beban pokok penjualan**', lambda t: R[t]['hpp']),
    ('**Laba kotor**', lambda t: R[t]['pend'] - R[t]['hpp']),
    ('Pengiriman', lambda t: R[t]['kirim']), ('Komisi', lambda t: R[t]['komisi']), ('Promosi', lambda t: R[t]['promosi']),
    ('SDM JUAL', lambda t: SD[t]['JUAL']['tot']), ('Penyusutan JUAL', lambda t: R[t]['peny_jual']),
    ('Beban kerugian piutang', lambda t: R[t]['bck']), ('Beban olah dan jual produk ikutan', lambda t: R[t]['olah_ik']),
    ('**Beban penjualan**', lambda t: R[t]['bj']),
    ('Beban umum tunai', lambda t: R[t]['ga_tot']), ('SDM UMUM', lambda t: SD[t]['UMUM']['tot']), ('Penyusutan UMUM', lambda t: R[t]['peny_umum']),
    ('Imbalan kerja', lambda t: R[t]['imbal']), ('Amortisasi dibayar di muka', lambda t: PP[t]['amort']),
    ('**Beban umum**', lambda t: R[t]['bu']),
    ('Laba pelepasan aset', lambda t: R[t]['laba_lepas']), ('Lain-lain', lambda t: R[t]['lain_in']), ('**Lain-lain bersih**', lambda t: R[t]['lain']),
    ('**Laba usaha**', lambda t: R[t]['ebit']), ('Penyusutan total', lambda t: R[t]['peny_tot']), ('**EBITDA**', lambda t: R[t]['ebitda']),
    ('Bunga kredit investasi (saldo awal × 10% ÷ 12)', lambda t: R[t]['bunga_ki']), ('Bunga rekening koran (× 12% ÷ 12)', lambda t: R[t]['bunga_rk']),
    ('Bunga sewa', lambda t: LSW[t]['bunga']), ('− Pendapatan bunga', lambda t: R[t]['pdpt_bunga']), ('**Beban keuangan bersih**', lambda t: R[t]['keu']),
    ('**Laba sebelum pajak**', lambda t: R[t]['lsp']), ('PPh tahun berjalan (max(0; LSP kum + koreksi kum) × 22%)', lambda t: R[t]['pph_ytd']),
    ('**Beban pajak kini**', lambda t: R[t]['pph']), ('**Laba bersih**', lambda t: R[t]['lb'])]))
w('### Pajak dan modal kerja')
tb(H3, rows([
    ('PPN keluaran ((dasar domestik + pihak ketiga + produk ikutan) × 11%)', lambda t: R[t]['ppn_k']),
    ('Pembelian bersih (bahan PKS + pupuk/herbisida + bibit − internal)', lambda t: R[t]['beli_bersih']),
    ('Dasar pembelian non-bahan', lambda t: R[t]['dasar_lain']), ('Belanja modal', lambda t: R[t]['capex']),
    ('PPN masukan ((beli + non-bahan + capex) × 11% × 0,6)', lambda t: R[t]['ppn_m']), ('Setoran PPN', lambda t: R[t]['setor']),
    ('**Saldo PPN** (awal + keluaran − masukan − setoran)', lambda t: R[t]['ppn_akhir']),
    ('**Utang PPh** (awal + beban − PPh 25)', lambda t: R[t]['pph_akhir']),
    ('Piutang (Σ dasar × (1 + kena × 11%) × DSO ÷ hari)', lambda t: sum(R[t]['piut'].values())),
    ('Cadangan kerugian', lambda t: sum(R[t]['ckpn'].values())),
    ('Persediaan (PKS + kebun)', lambda t: R[t]['pers']), ('Aset biologis', lambda t: E4[t]['bio']), ('Biaya dibayar di muka', lambda t: R[t]['prepaid']),
    ('**Aset modal kerja**', lambda t: R[t]['mka']),
    ('Utang usaha bahan (beli bersih × 1,066 × 7 ÷ hari)', lambda t: R[t]['ub']), ('Utang lain (non-bahan × 1,066 × 15 ÷ hari)', lambda t: R[t]['ul']),
    ('Akrual ((umum tunai + overhead tunai) × 5 ÷ hari)', lambda t: R[t]['akr']), ('Utang THR', lambda t: R[t]['thr']), ('Utang gaji', lambda t: R[t]['ug']),
    ('Utang BPJS', lambda t: R[t]['ubp']), ('Utang bonus', lambda t: R[t]['bon']), ('Liabilitas imbalan', lambda t: R[t]['imb']),
    ('**Liabilitas modal kerja** (termasuk saldo PPN dan utang PPh bertanda)', lambda t: R[t]['mkl'])]))
w('### Arus kas dan neraca')
tb(H3, rows([
    ('Laba bersih', lambda t: R[t]['lb']), ('+ Penyusutan total', lambda t: R[t]['peny_tot']), ('− Laba pelepasan', lambda t: R[t]['laba_lepas']),
    ('− Kenaikan aset modal kerja', lambda t: R[t]['mka'] - R[t]['mka0']), ('+ Kenaikan liabilitas modal kerja', lambda t: R[t]['mkl'] - R[t]['mkl0']),
    ('**Arus kas operasi**', lambda t: R[t]['op']), ('**Arus kas investasi** (hasil jual − capex)', lambda t: R[t]['inv']),
    ('**Pendanaan sebelum rekening koran** (− angsuran − pokok sewa − dividen)', lambda t: R[t]['fin0']),
    ('Kas sebelum rekening koran', lambda t: R[t]['kas_pre']), ('Penarikan (pelunasan) rekening koran', lambda t: R[t]['rv']),
    ('**Arus kas pendanaan**', lambda t: R[t]['fin']), ('**Arus kas bersih**', lambda t: R[t]['op'] + R[t]['inv'] + R[t]['fin']),
    ('**Kas akhir**', lambda t: R[t]['kas']), ('Kas metode langsung (cek)', lambda t: R[t]['kas_langsung']),
    ('Aset tetap neto + AdP + hak guna', lambda t: R[t]['fa_h'] - R[t]['fa_ak'] + R[t]['adp'] + R[t]['rou']),
    ('**Jumlah aset**', lambda t: R[t]['aset']), ('Pinjaman (kredit investasi + rekening koran)', lambda t: R[t]['ki'] + R[t]['rk']),
    ('Liabilitas sewa', lambda t: R[t]['liab_sewa']), ('**Jumlah liabilitas**', lambda t: R[t]['liab']),
    ('Saldo laba (awal + laba − dividen)', lambda t: R[t]['sl']), ('**Ekuitas**', lambda t: R[t]['ek']),
    ('Aset − liabilitas − ekuitas', lambda t: R[t]['aset'] - R[t]['liab'] - R[t]['ek'])]))
w('## 7. Pemeriksaan sendiri')
w()
w('Semua butir berikut bernilai tepat nol (pecahan): ' + '; '.join(sorted({nm for _, nm, _ in periksa()})) + '.')
w()
w('Cek transfer TBS (kg ke PKS sendiri − kg TBS kebun sendiri dibeli PKS; Rp penjualan internal − pembelian): ' +
  '; '.join(f'{NB[t]} {float(cek_transfer(t)[0]):.2e} kg / {float(cek_transfer(t)[1]):.2e} Rp' for t in T) +
  ' (sisa dari porsi kanal 34 digit; ikut menjadi pembelian bersih menurut K-142).')
if L[-1] != '': w()
w('## 8. Akun TB BIAYA_DISERAP (O.2, revisi 11)')
w()
w('Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. '
  'Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.')
w()
DSR = {t: {'E3 upah langsung (K-33)': E3[t]['upah'], 'E3 energi proses (K-28)': E3[t]['energi'], 'E3 overhead per produk (K-32)': E3[t]['ovh'],
            'E4 upah langsung (K-133)': sum(E4[t]['blk'][h]['upah'] for h in H), 'E4 overhead per blok (K-132)': sum(E4[t]['blk'][h]['ovh'] for h in H)} for t in T}
IDL = {t: E3[t]['idle'] + E4[t]['idle'] for t in T}
def kum(fn, t): return sum(fn(u) for u in T if u <= t)
tb(['Komponen'] + [NB[t] for t in T],
   [[nm] + [f(DSR[t][nm], 2) for t in T] for nm in DSR[T[0]]]
   + [['Jumlah bulan itu'] + [f(sum(DSR[t].values()), 2) for t in T],
      ['**AKUN:BIAYA_DISERAP** (− kumulatif)'] + [f(-kum(lambda u: sum(DSR[u].values()), t), 2) for t in T],
      ['AKUN:IDLE (kumulatif)'] + [f(kum(lambda u: IDL[u], t), 2) for t in T],
      ['Laba bersih kumulatif'] + [f(kum(lambda u: R[u]['lb'], t), 2) for t in T],
      ['Jumlah akun laba rugi = − laba bersih kumulatif + IDLE'] + [f(kum(lambda u: IDL[u] - R[u]['lb'], t), 2) for t in T]])
w('Kontrol di `tulis.py` atas semua akun yang ditulis (presisi penuh, ditambah saldo laba dan OCI yang tidak ditulis sebagai baris `AKUN:`): jumlah akun neraca nol dan '
  'jumlah akun laba rugi sama dengan baris terakhir tabel, tiap bulan.')
w()
open(FOLDER_TULIS + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
