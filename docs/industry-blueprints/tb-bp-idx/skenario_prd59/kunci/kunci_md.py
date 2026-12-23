# Membangkitkan KUNCI.md PRD-59 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd59/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def r0(x): return f(x, 0)

w('# KUNCI PRD-59: hutan tanaman industri dengan pembibitan dan pabrik chip (REKAAN)')
w()
w('Dihitung tangan dari `KEBIJAKAN.md` PRD-59 dan `masukan/` yang sudah ada (tidak diubah). Tidak ada registry, paket, mesin, atau keluaran mesin yang dibaca. '
  'Semua angka rekaan. Hitungan memakai pecahan penuh; hanya `kunci.csv` dibulatkan ke rupiah. Angka di sini ditampilkan dengan ribuan titik dan desimal koma. '
  'Skrip: `/home/claude/skenario_prd59/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). Tafsiran: `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Satu entitas hutan tanaman industri rekaan dengan dua engine. **Kebun (E4)** mengelola tiga kohort pohon: blok tanam muda (ditanami tiap bulan, dengan sulam 5% dan afkir bibit saat tanam 3%), '
  'blok tanam menengah (dijarangkan 1% di Februari; 60% kayu jarangan dijual), dan blok siap tebang (ditebang 4%, 3,2%, 5% dari sisa hidup). Biaya kohort dikapitalisasi penuh ke aset biologis; '
  'blok menengah dan siap tebang diukur pada nilai wajar. Kayu tebang (susut tebang 5%) masuk persediaan kayu dan dijual ke pabrik chip sendiri pada harga pokok per m3 dan ke pembeli log. '
  '**Pabrik (E3)** punya pembibitan (bibit hanya dijual ke kebun pada biaya per bibit bulan lalu) dan pengolahan log menjadi chip kayu, dengan produk ikutan kulit kayu; pabrik memikul pungutan hasil hutan atas m3 tebang '
  'dan mengelola jalan hutan. Biaya SDM langsung, tidak langsung, staf, dan penyusutan PABRIK dibagi 85% kebun dan 15% pabrik.')
w()
w('Horizon Januari–Maret 2027, semua BP. Februari musim hujan: volume chip turun, faktor serap pabrik di bawah 1. Maret volume chip naik, jam mesin pengolahan log melebihi jam shift dasar, satu shift tambahan dibuka. '
  'Alat berat kebun baru dibangun Januari–Februari, siap Februari. Lapangan penimbunan disewa mulai Februari. Truk pengangkut chip dijual Maret. THR dibayar Maret; dividen Maret. Skenario (L1.17) kosong.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'],
   [[t, DAYS[t], DAYS[t] - HK[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('### Kebun (E4)')
tb(['Kohort', 'Hamparan', 'Pop. awal', 'Umur/volume awal', 'Riap m3/pohon/hari', 'Mati bulanan', 'Harga wajar; biaya jual; porsi NW', 'Biaya akumulasi awal', 'Penyesuaian NW awal'],
   [[h, HAMP[h], r0(sa('L2.E4.POP', h=h)), f"{n(sa('L2.E4.UMUR', h=h))} hari / {n(sa('L2.E4.BOBOT', h=h))}", n(v('L3.PRD59.RIAP_POHON', '*', h=h), 6),
     ' / '.join(pc(KQ[t][h]['mort']) for t in T), f"{r0(v('L3.PRD59.HARGA_WAJAR', '*', h=h))}; {pc(v('L3.PRD59.BIAYA_JUAL_NW', '*', h=h))}; {n(v('L3.PRD59.PORSI_NW', '*', h=h))}",
     r0(sa('L2.E4.BIO_BIAYA', h=h)), r0(sa('L2.E4.ADJ_NW', h=h))] for h in H])
w('Blok muda: luas tanam 60 / 45 / 70 ha × 1.111 pohon/ha × 1,05 (sulam); umur saat tanam 120 hari, volume saat tanam 0,0003 m3; dosis tanam pupuk 0,15 dan herbisida 0,005 per pohon. '
  'Dosis per pohon per tahun: muda pupuk 0,25 herbisida 0,02; menengah 0,1 / 0,01; siap tebang herbisida 0,003. Selisih pemakaian pupuk 2%. Harga pupuk 6.500 / 6.500 / 6.800, herbisida 85.000; hari stok 20 / 30. '
  'Porsi bulan 0,5 untuk semua kohort. HK per ha per tahun 60 / 20 / 8, 7 jam per HK. Hamparan tanam: 10 × 350.000 pohon, 22 pekerja, tarif borongan 0,4 per pohon-hari; hamparan tebang: 4 × 380.000, 10 pekerja, '
  'tarif 14 per pohon-hari, hari kosong Feb 2. Persediaan kayu awal 2.000 m3 senilai 600.000.000; hari stok 5, susut 1% per bulan. Harga log luar 620.000 / 620.000 / 640.000, potongan 2%, retur 0,5%. '
  'Pool kebun: listrik dasar 10 jt + 0,05/pohon-hari; pemeliharaan jalan 80 jt; perlindungan hutan 120 jt + 0,3/pohon-hari; kamp 90 jt; plot ukur 25 jt; asuransi 30 jt (× indeks inflasi). Porsi variabel: SDM TL 0,2; pemeliharaan jalan 0,3; perlindungan 0,2. Utilisasi normal 0,85.')
w()
w('### Pabrik (E3)')
w('Volume chip 4.200 / 2.600 / 4.600 ton, harga 1.550.000 / 1.550.000 / 1.600.000, potongan 1,5%, retur 0,3%. Rendemen bibit 0,85, chip 0,88; kulit 0,08 ton per ton masuk, harga 150.000, biaya jual 10%, hari stok 5. '
  'Jam mesin per satuan masuk: bibit 0,0004, chip 0,07; jam orang 0,005 dan 0,6. Pembibitan 1 lini × 1 shift × 7 jam, henti 5%; pengolahan log 1 lini × 2 shift × 7,5 jam, henti 10%, cadangan 1 shift @ 45 jt. '
  'Bahan: media 1 per bibit jadi @380 (selisih 2%, hari stok 30); kayu bulat 2 m3 per ton masuk @ harga pokok kebun (refaksi 2% dinetralkan, hari stok 3); jasa angkut 2 m3 @80.000 (hari stok 0); penolong 1 per ton chip jadi @12.000 (selisih 1%, hari stok 20). '
  'Energi 45 kWh/ton masuk @1.600 × indeks. Pool pabrik: listrik 60 jt + 50.000/jam mesin; air 8 jt + 5.000; pemeliharaan alat 70 jt + 60.000; bangunan 10 jt; izin+keamanan 120 jt; mutu 8 jt; asuransi 12 jt. '
  'Hari stok jadi bibit 30, chip 7; afkir bibit di pembibitan 3% stok awal; hari WIP 20 dan 1. Pungutan 12.000/m3 tebang, hari bayar 30. Jalan: belanja 300 / 150 / 400 jt, sisa umur 90 / 89 / 88 bulan (termasuk bulan berjalan), saldo awal 9 M.')
w()
w('## 3. Langkah hitung per bulan')
for i, t in enumerate(T):
    D = DAYS[t]; kb = KB[t]; pb = PB[t]; cap = CAP[t]; x = R[t]
    w(); w(f'### {NB[t]} 2027 ({D} hari, hari kerja {HK[t]})'); w()
    w('**Kebun: populasi (K-118a..K-121)**'); w()
    tb(['Kohort', 'Masuk (luas×pohon/ha×(1+sulam))', 'Tersedia', 'Mati', 'Jarang', 'Tebang', 'Pop. akhir', 'Pohon-hari', 'Vol/pohon', 'Vol tegakan', 'M3 tebang'],
       [[h, f"{n(q['luas_t'])}×{n(q['pha'])}×{n(1+q['sul'])} = {f(q['masuk'],2)}", f(q['tersedia'], 2),
         f"{f(q['bmati'],2)} + {f(q['tersedia'],2)}×{n(q['mort'])} = {f(q['mati'],2)}", f(q['jarang'], 2),
         f"{f(q['sisa'],2)}×{n(q['porsi_tb'])} = {f(q['tebang'],2)}", f(q['pop1'], 2),
         f"({f(q['pop0'],2)} + ({f(q['masuk']-q['mati']-q['jarang']-q['tebang'],2)})×{n(q['pbul'])})×{D} = {f(q['eh'],2)}",
         n(q['bobot'], 6), f(q['kg_hidup'], 2), f(q['m3_tebang'], 4)] for h in H for q in [KQ[t][h]]])
    w(f"Utilisasi hamparan = Σ pohon-hari {f(sum(KH[t][s]['eh'] for s in S4),0)} ÷ Σ kapasitas {f(sum(KH[t][s]['cap'] for s in S4),0)} = {n(UTIL4[t],6)}; faktor serap kebun {n(FS4[t])}. "
      + '; '.join(f"{s}: jam dibutuhkan {f(KH[t][s]['jo_butuh'],2)}, tersedia {f(KH[t][s]['jo_sedia'],0)}, kurang {f(KH[t][s]['kurang'],2)}" for s in S4) + '.')
    w()
    w(f"Upah harian dan borongan kebun = ({f(sum(KH[t][s]['kurang'] for s in S4),2)}×{r0(TARIF_JAM[t])} + "
      + ' + '.join(f"{f(KH[t][s]['eh'],2)}×{n(KH[t][s]['tarif'])}" for s in S4) + f") × {n(IUPAH[t])} = **{f(UPAH4[t])}**")
    w()
    w('**Pabrik: kuantitas (K-10, K-20..K-23b)**'); w()
    tb(['Produk', 'Jual', 'Target stok (jual bln berikut×hari÷D)', 'Afkir', 'Stok awal', 'Produksi', 'Stok akhir', 'Satuan masuk', 'Jam mesin', 'Jam orang'],
       [[p, f(r_['jual'], 2), f"{f(r_['nxt'],2)}×{n(v('L3.PRD59.DIO_PRODUK_E3', t, p=p))}÷{D} = {f(r_['target'],2)}", f(r_['afkir'], 2),
         f(r_['awal'], 2), f(r_['prod'], 2), f(r_['akhir'], 2), f(sum(r_['uin'].values()), 2), f(cap['jm_p'][p], 2), f(cap['jo_p'][p], 2)]
        for p in P3 for r_ in [PR[t][p]]])
    w('; '.join(f"{s}: jam tersedia {f(cap['avail'][s],2)}, jam mesin {f(cap['jm_s'][s],2)}, utilisasi {n(cap['util'][s])}, shift dibuka {int(cap['shift'][s])}, biaya shift {f(cap['biaya_shift'][s])}" for s in S3)
      + f". Faktor serap = min(1; {n(cap['umax'])} ÷ 0,85) = {n(cap['fs'])}. Upah harian pabrik = {f(cap['jo_s'][TB_CHIP],2)} jam × {r0(TARIF_JAM[t])} × {n(IUPAH[t])} = **{f(cap['upah_harian'])}**.")
    w()
    w('**Biaya SDM (K-51..K-58)**'); w()
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji (×(1+lembur))', 'Upah harian+borongan+shift', 'THR', 'Bonus', 'BPJS', 'Jumlah'],
       [[k, n(s['hc']), f(s['dasar']), f(s['gaji']), f(s['upah_hb']), f(s['thr']), f(s['bon']), f(s['bpjs']), f(s['tot'])] for k in K for s in [SD[t][k]]])
    w(f"SDM LANGSUNG {f(SD[t]['LANGSUNG']['tot'])}: ×0,85 ke kohort = {f(kb['lang'])}; ×0,15 ke produk = {f(pb['lang'])}. "
      f"Penyusutan PABRIK (register + hak guna) {f(PENY_PABRIK[t])}.")
    w()
    w('**Kebun: bahan, pool, kohort, aset biologis, nilai wajar (K-124..K-135a)**'); w()
    tb(['Bahan', 'Pakai', 'Target', 'Stok awal', 'Beli', 'Harga', 'Beli Rp', 'Harga rata-rata', 'Saldo akhir'],
       [[m, f(b['use'], 4), f(b['target'], 4), f(b['sq'], 4), f(b['beli'], 4), r0(b['h']), f(b['beli_rp']), f(b['avg'], 4), f(b['ev'])] for m in M4 for b in [kb['BH'][m]]])
    tb(['Pool kebun', 'Nilai (dasar)', 'Variabel', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
       [[g, f(kb['pool'][g]), f(kb['var'][g]), f(kb['serap'][g]), f(kb['gerak'].get(g, 0))] for g in G4])
    tb(['Kohort', 'Bahan', 'Upah langsung', 'Overhead', 'Bibit (masuk×harga)', 'Biaya tersedia', 'Biaya/pohon', 'Kematian+jarang', 'Biaya tebang', 'Saldo biaya', 'NW terukur', 'Adj. dilepas', 'Untung NW', 'Saldo adj.'],
       [[h, f(ko['bahan']), f(ko['upah']), f(ko['ovh']), f"{f(KQ[t][h]['masuk'],2)}×{f(kb['harga_bibit'],4)} = {f(ko['bibit'])}",
         f(ko['tersedia']), f(ko['bpp'], 4), f(ko['kemat']), f(ko['b_teb']), f(ko['bio1']), f(ko['nw']), f(ko['lepas']), f(ko['untung']), f(ko['adj1'])]
        for h in H for ko in [kb['KO'][h]]])
    ky = kb['KY']
    w(f"Persediaan kayu: m3 masuk {f(ky['m3_in'],4)} (tebang × 0,95), biaya masuk {f(ky['b_in'])}; target {f(ky['target'],4)}; susut {f(ky['q0'],4)}×1% = {f(ky['susut'],4)}; "
      f"jual = {f(ky['q0'],4)} + {f(ky['m3_in'],4)} − {f(ky['target'],4)} − {f(ky['susut'],4)} = {f(ky['jual'],4)} m3. "
      f"Harga pokok per m3 = ({f(ky['v0'])} + {f(ky['b_in'])}) ÷ ({f(ky['q0'],4)} + {f(ky['m3_in'],4)}) = **{f(ky['hpp_m3'],4)}**. "
      f"Beban pokok kayu {f(ky['hpp'])}; susut {f(ky['susut_rp'])}; saldo akhir {f(ky['v1'])} ({f(ky['q1'],4)} m3).")
    w()
    tb(['Kanal kebun', 'Porsi', 'Volume m3', 'Harga', 'Kotor', 'Potongan', 'Retur', 'Neto'],
       [[c, n(r_['porsi'], 8), f(r_['v'], 4), f(r_['h'], 4), f(r_['kot']), f(r_['pot']), f(r_['ret']), f(r_['neto'])] for c in C4 for r_ in [kb['rev'][c]]])
    w(f"Kayu jarangan dijual {f(kb['jarang'])}. Beban pokok kebun = {f(ky['hpp'])} + menganggur {f(kb['idle'])} + kematian {f(kb['kemat'])} + susut {f(ky['susut_rp'])} = **{f(kb['hpp'])}**.")
    w()
    w('**Pabrik: biaya dan beban pokok (K-17a..K-37)**'); w()
    w(f"Pungutan = 12.000 × {f(pb['m3_teb'],4)} m3 = {f(pb['pungut'])}; utang akhir = ×30÷{D} = {f(pb['royal1'])}. "
      f"Deplesi jalan = ({f(pb['jalan0'])} + {f(pb['jcap'])}) ÷ {n(v('L3.PRD59.SISA_UMUR_JALAN', t))} = {f(pb['depl'])}; saldo jalan {f(pb['jalan1'])}.")
    ik = pb['IK']
    w(f"Kulit kayu: terbentuk {f(ik['bentuk'],4)} ton × NRV {r0(ik['nrv'])} = kredit {f(ik['masuk'])}; terjual {f(ik['ju'],4)} ton; pendapatan {f(ik['pdpt'])}; beban pokok {f(ik['hpp'])}; biaya jual {f(ik['olah'])}.")
    w()
    tb(['Bahan pabrik', 'Pakai', 'Target', 'Stok awal', 'Beli', 'Harga', 'Beli Rp', 'Harga rata-rata', 'Saldo akhir'],
       [[m, f(b['use'], 4), f(b['target'], 4), f(b['sq'], 4), f(b['beli'], 4), f(b['h'], 4), f(b['beli_rp']), f(b['avg'], 4), f(b['ev'])] for m in M3 for b in [pb['BH'][m]]])
    tb(['Pool pabrik', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
       [[g, f(pb['pool'][g]), f(pb['var'][g]), f(pb['tet'][g]), f(pb['serap'][g]), f(pb['gerak'].get(g, 0))] for g in G3])
    w(f"Beban kapasitas menganggur pabrik = Σ tetap × (1 − {n(cap['fs'])}) = **{f(pb['idle'])}**.")
    w()
    tb(['Produk', 'Bahan', 'Upah langsung', 'Energi', 'Overhead', 'Kredit ikutan', 'Biaya produksi', 'WIP awal → akhir', 'Biaya/satuan', 'Beban pokok', 'Afkir', 'Saldo jadi'],
       [[p, f(c['bahan']), f(c['upah']), f(c['en']), f(c['ovh']), f(c['kredit']), f(c['biaya']), f"{f(c['wip0'])} → {f(c['wip1'])}",
         f(c['cpp'], 4), f(c['hpp']), f(c['afk']), f(c['fg1'])] for p in P3 for c in [pb['CO'][p]]])
    w(f"Beban pokok pabrik = produk {f(sum(pb['CO'][p]['hpp'] for p in P3))} + afkir {f(sum(pb['CO'][p]['afk'] for p in P3))} + menganggur {f(pb['idle'])} + ikutan {f(ik['hpp'])} + deplesi {f(pb['depl'])} + pungutan {f(pb['pungut'])} = **{f(pb['hpp'])}**.")
    w()
    w('**Lapis umum (K-40..K-103)**'); w()
    rows = [
        ('Pendapatan bersih', f"neto kanal {f(sum(x['neto_c'].values()))} + sampingan {f(x['samping'])} − internal {f(x['internal'])}", x['pend']),
        ('Beban pokok', f"pabrik {f(pb['hpp'])} + kebun {f(kb['hpp'])} − internal {f(x['internal'])}", x['hpp']),
        ('Beban penjualan', f"kirim {f(x['kirim'])} + komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} + peny. JUAL {f(PENY_JUAL[t])} + CKPN {f(x['bck'])} + ikutan {f(x['jual_engine'])}", x['bj']),
        ('Beban umum', f"GA {f(x['ga_tot'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + peny. UMUM {f(PENY_UMUM[t])} + imbalan {f(x['imbal'])} + amortisasi {f(PP[t]['amort'])}", x['bu']),
        ('Lain-lain', f"laba lepas {f(x['laba_lepas'])} + input {f(x['lain_in'])} + untung NW {f(kb['untung'])}", x['lain']),
        ('Laba usaha', '', x['ebit']),
        ('Penyusutan total', f"register {f(x['peny_reg'])} + hak guna {f(LS[t]['peny'])} + deplesi jalan {f(pb['depl'])}", x['peny_tot']),
        ('Beban keuangan', ' + '.join(f"bunga {k} {f(b)}" for k, b in x['bunga'].items()) + f" + bunga sewa {f(LS[t]['bunga'])} − pdpt bunga {f(x['pdpt_bunga'])}", x['keu']),
        ('Laba sebelum pajak', '', x['lsp']),
        ('PPh tahun berjalan', f"max(0; LSP kum. + koreksi kum. = {f(x['pkp'])}) × 22%", x['pph_ytd']),
        ('Beban PPh bulan ini', '', x['pph']), ('Laba bersih', '', x['lb']),
        ('PPN keluaran', f"(dasar kanal kena PPN {f(sum(x['dasar_c'].values()))} + sampingan {f(x['samping'])}) × 11%", x['ppn_k']),
        ('Dasar pembelian non-bahan', f"GA {f(x['ga_tot'])} + overhead tunai {f(x['ovh_tunai'])} + kirim + promosi + listing + ikutan", x['dasar_lain']),
        ('PPN masukan', f"(beli bersih {f(x['beli_bersih'])} + non-bahan {f(x['dasar_lain'])} + capex {f(x['capex'])} + jalan {f(pb['jcap'])}) × 11% × 60%", x['ppn_m']),
        ('Setoran PPN', 'saldo PPN bulan lalu bila positif', x['setor']),
        ('Saldo PPN', f"{f(x['ppn_awal'])} + keluaran − masukan − setoran", x['ppn_akhir']),
        ('Utang PPh', f"{f(x['pph_awal'])} + beban − PPh 25 {f(x['pph25'])}", x['pph_akhir']),
        ('Aset modal kerja', f"piutang neto {f(sum(x['piut'].values()) - sum(x['ckpn'].values()))} + persediaan {f(x['pers'])} + aset biologis {f(x['bio'])} + prepaid {f(PP[t]['akhir'])}", x['mka']),
        ('Liabilitas modal kerja', f"utang bahan {f(x['ub'])} + lain {f(x['ul'])} + akrual {f(x['akr'])} + THR {f(x['thr'])} + gaji {f(x['ug'])} + BPJS {f(x['ubp'])} + bonus {f(x['bon'])} + imbalan {f(x['imb'])} + PPh {f(x['pph_akhir'])} + PPN {f(x['ppn_akhir'])} + pungutan {f(pb['royal1'])}", x['mkl']),
        ('Arus kas operasi', f"laba bersih + penyusutan − laba lepas − Δaset MK ({f(x['mka'] - x['mka0'])}) + Δliab MK ({f(x['mkl'] - x['mkl0'])})", x['op']),
        ('Arus kas investasi', f"hasil lepas {f(x['hasil'])} − capex {f(x['capex'])} − jalan {f(pb['jcap'])}", x['inv']),
        ('Pendanaan sebelum revolver', f"− angsuran {f(x['angs'])} − pokok sewa {f(LS[t]['pokok'])} − dividen {f(x['div'])}", x['fin0']),
        ('Revolver', f"kas sebelum revolver {f(x['kas_pre'])} vs kas minimum {f(x['kmin'])}", x['rv']),
        ('Kas akhir', f"{f(x['kas0'])} + op + inv + pendanaan; metode langsung = {f(x['kas_langsung'])}", x['kas']),
        ('Jumlah aset', f"kas + MK + aset tetap neto {f(x['fa_h'] - x['fa_ak'])} + AdP {f(x['adp'])} + hak guna {f(LS[t]['rou'])} + jalan {f(pb['jalan1'])}", x['aset']),
        ('Jumlah liabilitas', f"MK + pinjaman {f(sum(x['loan'].values()))} + liabilitas sewa {f(LS[t]['liab'])}", x['liab']),
        ('Ekuitas', f"modal + saldo laba {f(x['sl'])}", x['ek'])]
    tb(['Pos', 'Aritmetika', 'Nilai'], [[a, b, f(c)] for a, b, c in rows])
w('## 4. Pemeriksaan sendiri')
w()
w('Untuk tiap bulan: aset − (liabilitas + ekuitas) = 0; kas metode tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; pool dasar = alokasi + beban menganggur dan '
  'bagian mengikuti kegiatan habis teralokasi (kedua engine); SDM LANGSUNG = upah produk + upah kohort; mutasi populasi, biaya akumulasi, penyesuaian NW, kayu (m3 dan Rp), bahan, barang jadi, ikutan, jalan menutup; '
  'cek transfer bibit nol. Semua selisih tepat nol dalam pecahan (`periksa()` di hitung.py). Cek transfer kayu (kuantitas dan nilai) di bawah 1e-17 karena porsi kanal 34 digit.')
w()
tb(['Bulan', 'Jumlah aset', 'Liabilitas + ekuitas', 'Kas akhir'], [[t, f(R[t]['aset']), f(R[t]['liab'] + R[t]['ek']), f(R[t]['kas'])] for t in T])
# revisi 11: akun TB baru atau berganti isi (dibaca dari kunci.csv tulisan tulis.py; jalankan tulis.py dulu)
w(); w('## 5. Akun TB yang ditambah atau berubah di revisi 11 (saldo kumulatif, debit positif)'); w()
_ku = {(r['pos'], r['periode']): r['nilai'] for r in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
w('| Akun | Isi | Januari | Februari | Maret |'); w('|---|---|---|---|---|')
for _a, _i in {'BIAYA_DISERAP': 'minus (upah langsung, energi, dan overhead produk pabrik; upah langsung dan overhead kohort kebun)', 'K3_DEPLESI': 'deplesi jalan hutan, sisa umur 90 / 89 / 88', 'K3_ASET_ENGINE': 'saldo jalan hutan', 'PAJAK_KINI': 'beban PPh kumulatif', 'UTANG_PPH': 'saldo awal + beban PPh kumulatif, bruto', 'SALDO_LABA': 'saldo laba akhir termasuk laba berjalan', 'IDLE': 'beban kapasitas menganggur, tidak berubah'}.items(): w(f'| {_a} | {_i} | ' + ' | '.join(f(F(_ku[('AKUN:' + _a, t)]), 0) for t in T) + ' |')
w()
w('Kontrol di tulis.py, presisi penuh: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. '
  'Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN bernilai nol dan tidak ditulis di kunci.csv.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
