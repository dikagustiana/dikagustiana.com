# Bangkitkan KUNCI.md PRD-71 dari hitung.py.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hitung import *

def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def r0(x): return f(x, 0)
def pc(x): return f"{float(F(x))*100:.4g}%".replace('.', ',')
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-71: pabrik farmasi rekaan (obat produksi sendiri, obat lisensi, jasa maklon)')
w()
w('Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-71 dan `masukan/*.csv` apa adanya (masukan tidak diubah). '
  'Tidak ada rumus registry, paket, skrip mesin, atau keluaran mesin yang dibaca. Hitungan: `/home/claude/skenario_prd71/kunci/hitung.py` '
  '(presisi pecahan penuh, K-01); `tulis.py` menulis `kunci.csv` dan `kunci_rinci.csv` (pembulatan hanya saat menulis); dokumen ini dibangkitkan `kunci_md.py`.')
w()
w('Angka di sini ditampilkan dengan 2 desimal (titik = ribuan, koma = desimal).')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik farmasi rekaan dengan tiga tahap produksi berurutan (granulasi dan pencampuran, kompresi dan pengisian, kemas), '
  'masing-masing dua lini dan dua shift 7,5 jam. Tiga produk: **obat produksi sendiri** (merek pabrik, bahan aktif impor), '
  '**obat lisensi prinsipal** (dibuat atas lisensi, royalti 6% dari pendapatan neto dengan minimum Rp450 jt per bulan), dan '
  '**jasa produksi maklon** (mengemas dan mencetak untuk pemberi maklon; bahan aktif dan eksipien milik pemberi maklon, pabrik hanya memasok kemasan, tarif Rp8.000/kotak). '
  'Obat dijual ke distributor, rumah sakit dan program jaminan, serta apotek dan klinik; sebagian rabat dan retur baru dikreditkan ke pembeli kemudian (liabilitas terutang). '
  'Barang retur dimusnahkan; sebagian kecil nilainya dicatat sebagai aset hak pengembalian. Ada cadangan usang bahan dan barang jadi, penghapusan barang kedaluwarsa di gudang, '
  'dan kapitalisasi 15% biaya SDM tidak langsung dan staf pabrik sebagai aset pengembangan (diamortisasi 60 bulan, saldo pembuka 40 bulan sisa).')
w()
w('Horizon Januari–Maret 2027, semua bulan BP. Kenaikan upah 6,5% di Januari; inflasi 0,3% per bulan. Kurs Rp16.200 / 16.350 / 16.300 per USD. '
  'Mesin kemas tambahan dibeli Januari (Rp2,5 M) dan Februari (Rp1,5 M), siap pakai Maret. Gudang karantina bahan disewa mulai Februari (PSAK 116). '
  'Kredit investasi cair Rp3 M di Januari; angsuran Rp500 jt per bulan. Prepaid Rp960 jt dibayar Januari (12 bulan). THR dibayar Maret. Dividen Rp5 M di Maret. '
  'Kas tidak pernah turun di bawah kas minimum Rp5 M, sehingga rekening koran tidak ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |')
w('|---|---|---|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {r0(DAYS[t]-HK[t])} | {r0(HK[t])} | {float(IINF[t]):.9f} | {float(IUPAH[t]):.4f} | {r0(KURS[t])} |')
w()
w('### Penjualan per produk × kanal')
w('| Produk | Kanal | Volume Jan / Feb / Mar (kotak) | Harga Jan / Feb / Mar | Rabat Jan / Feb / Mar | Retur |')
w('|---|---|---|---|---|---|')
for p in P:
    for c in C:
        rs = [REV[t][(p, c)] for t in T]
        if all(r['vol'] == 0 for r in rs): continue
        w(f"| {p} | {c} | {' / '.join(r0(r['vol']) for r in rs)} | {' / '.join(r0(r['hrg']) for r in rs)} | "
          f"{' / '.join(pc(v('L3.PRD71.RABAT_SALURAN', t, ix(p=p, c=c))) for t in T)} | {pc(rs[0]['rp'])} |")
w()
w('Hari rabat terutang 60, hari retur terutang 45 (kedua obat). Porsi dipulihkan hak pengembalian 20% (sendiri), 25% (lisensi). '
  'Ongkos kirim per kotak: distributor 300, rumah sakit 450, apotek 600, pemberi maklon 0. Komisi 1% rumah sakit. Promosi dasar Rp2,2 M × indeks inflasi. '
  'Listing apotek Rp60 jt / 60 jt / 90 jt. DSO 45 / 90 / 30 / 30 hari; cadangan piutang 0,5% / 2% / 1% / 0,5%. Semua kanal kena PPN 11% penuh.')
w()
w('### Produksi')
w('Jam mesin per unit masuk 0,0004 / 0,0005 / 0,0006 dan jam orang 0,0016 / 0,0015 / 0,0048 di tiga tahap, sama untuk ketiga produk. '
  'Henti 15% / 12% / 10%. Reject obat 1% / 1,5% / 0,5%, maklon 0,5% / 0,75% / 0,25%. Kapasitas normal 80%. '
  'Hari stok barang jadi 35 / 45 / 6; kedaluwarsa 0,2% / 0,3% / 0 dari stok awal; hari WIP 4 / 4 / 3. Luas 2.400 / 1.400 / 1.200. '
  'Energi 0,08 / 0,06 / 0,03 satuan per unit keluar tahap, Rp1.600 × indeks inflasi.')
w()
w('Resep per kotak: bahan aktif 0,0031 kg (sendiri), 0,009 kg (lisensi); eksipien 0,006 / 0,008 kg; kemasan 1 / 1 / 0,25 set. Rework 0,5% / 0,4% / 0. '
  'Selisih pakai 0,5% / 1% / 1,5%. Harga bahan aktif 80 USD × 1,05 bea masuk = 84 USD/kg × kurs; eksipien Rp90.000/kg; kemasan Rp2.200 (Jan–Feb), Rp2.300 (Mar). '
  'Hari stok bahan 75 / 30 / 30. Usang bahan 1% / 0,5% / 2%; usang barang jadi 1% / 1,5% / 0.')
w()
w('Pool dasar per bulan (harga Des 2026): listrik 450 jt, air 70 jt, pemeliharaan mesin 220 jt, pemeliharaan bangunan 60 jt, rumah tangga 90 jt, mutu dan laboratorium 650 jt, '
  'asuransi 90 jt. Tarif kegiatan per jam mesin: listrik 120.000, air 25.000, pemeliharaan mesin 60.000. Porsi variabel 40% / 30% / 30% (pool 4–6).')
w()
w('### SDM, beban umum, aset, pendanaan, pajak')
w('| Kelompok | Orang | Gaji pokok + tunjangan | Lembur |')
w('|---|---|---|---|')
for k in K: w(f"| {k} | {r0(SD[T[0]][k]['hc'])} | {r0(SD[T[0]][k]['dasar'] / IUPAH[T[0]])} | {pc(v('L1.9.LEMBUR_PCT', '*', ix(k=k)))} |")
w()
w('THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). '
  'Hari bayar gaji 5, BPJS 10, akrual 5. Imbalan kerja Rp45 jt/bulan. Beban umum: sewa kantor 70 jt, jasa profesional 110 jt, ATK 15 jt, perizinan 60 jt (× indeks inflasi). '
  'DPO bahan 60, DPO lain 30; porsi PPN masukan dapat dikreditkan 95%. PPh 22%, koreksi fiskal Rp30 jt/bulan, PPh 25 Rp450 jt/bulan. Pendapatan bunga Rp12 jt/bulan. '
  'Bunga kredit investasi 9,5%, rekening koran 11,5% (plafon Rp20 M). Sewa gudang Rp85 jt/bulan di muka, 36 bulan, diskonto 11%.')
w()
w('Saldo pembuka 31 Des 2026 diambil dari `saldo_awal.csv` dan `tb_awal.csv` (jumlah tb_awal = 0; neraca pembuka seimbang: aset '
  f"{r0(OPEN['aset'])} = liabilitas {r0(OPEN['liab'])} + ekuitas {r0(OPEN['ek'])}).")
w()
w('## 3. Hitungan per bulan')
for i, t in enumerate(T):
    x = R[t]; cap = CAP[t]; _ = CO[t]['_']; D = DAYS[t]
    w()
    w(f'### {NB[t]} 2027 ({t}, {D} hari, {r0(HK[t])} hari kerja)')
    w()
    w('**Rencana barang jadi dan alur unit (K-23, K-21a).** Target = jual bulan berikut × hari stok ÷ hari kalender; hapus = stok awal × % kedaluwarsa; '
      'produksi = jual + target + hapus − stok awal; input = produksi ÷ Π(1 − reject).')
    w('| Produk | Stok awal | Jual | Jual bln berikut | Target | Hapus | Produksi | Stok akhir | Input produksi |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P:
        r_ = PR[t][p]
        w(f"| {p} | {f(r_['awal'])} | {r0(r_['jual'])} | {r0(r_['jn'])} | {r0(r_['jn'])}×{r0(r_['dio'])}÷{D} = {f(r_['target'])} | {f(r_['hapus'])} | "
          f"{f(r_['prod'])} | {f(r_['akhir'])} | {f(r_['inp'])} |")
    w()
    w('**Jam dan utilisasi (K-20, K-22, K-31).** ' + '; '.join(
        f"{s}: tersedia {r0(HK[t])}×2×7,5×2×(1−henti) = {f(cap['avail'][s])} jam, jam mesin {f(cap['jm_s'][s])}, utilisasi {pc(cap['util'][s])}" for s in S) +
      f". Utilisasi penentu {pc(cap['umax'])}; faktor serap = min(1; {f(cap['umax'],6)} ÷ 0,8) = {f(cap['fs'],6)}. "
      f"Jam mesin total {f(cap['jm_tot'])}, jam orang total {f(cap['jo_tot'])}.")
    w()
    w('**Bahan (K-25..K-27a).**')
    w('| Bahan | Stok awal | Pakai | Target (pakai bln berikut × hari ÷ hari kalender) | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp | Cadangan usang |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b_ = BH[t][m]
        w(f"| {m} | {f(b_['sq'])} | {f(b_['use'])} | {f(b_['use_n'])}×{r0(b_['dio'])}÷{D} = {f(b_['target'])} | {f(b_['beli'])} | {f(b_['h'])} | "
          f"{f(b_['beli_rp'])} | ({f(b_['sv'])}+{f(b_['beli_rp'])})÷({f(b_['sq'])}+{f(b_['beli'])}) = {f(b_['avg'])} | {f(b_['use_rp'])} | {f(b_['ev'])} | {f(b_['cad'])} |")
    w()
    w('**SDM (K-51..K-58).**')
    w('| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Bayar THR | Utang THR akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f"| {k} | {f(s_['dasar'])} | {f(s_['gaji'])} | {f(s_['thr'])} | {f(s_['bon'])} | {f(s_['bpjs'])} | {f(s_['tot'])} | {f(s_['ug'])} | {f(s_['ub'])} | {f(s_['thr_bayar'])} | {f(s_['thr_ak'])} |")
    w()
    w(f"**Pengembangan (K-29b).** Kapitalisasi = ({f(SD[t]['TIDAK_LANGSUNG']['tot'])} + {f(SD[t]['STAF_PABRIK']['tot'])}) × 1 × 15% = {f(PG[t]['kap'])}. "
      f"Amortisasi = kapitalisasi baru {f(PG[t]['am_new'])} + cicilan saldo pembuka 6.000.000.000 ÷ 40 = {f(PG[t]['am_old'])} → {f(PG[t]['am'])}. "
      f"Saldo {f(PG[t]['awal'])} + {f(PG[t]['kap'])} − {f(PG[t]['am'])} = {f(PG[t]['akhir'])}.")
    w()
    w(f"**Aset tetap, sewa, prepaid (K-61..K-65).** Penyusutan aset tetap: " +
      '; '.join(f"{a_} {f(FA[t][a_]['peny'])}" for a_ in A) +
      f". Belanja modal {f(x['capex'])}. Sewa: nilai kini 85.000.000 × (1 − (1+0,11/12)^−36) ÷ (0,11/12) × (1+0,11/12) = {f(PV)}; "
      f"bunga {f(LS[t]['bunga'])}, bayar {f(LS[t]['bayar'])}, liabilitas akhir {f(LS[t]['liab'])}, penyusutan hak guna {f(LS[t]['peny'])}, aset hak guna {f(LS[t]['rou'])}. "
      f"Prepaid: amortisasi {f(PP[t]['amort'])} (saldo pembuka 300.000.000 ÷ 12 = {f(PP[t]['amort0'])} + bayar Januari 960.000.000 ÷ 12), saldo {f(PP[t]['akhir'])}.")
    w()
    w('**Pool overhead (K-29..K-32).**')
    w('| Pool | Nilai (K-32 butir 1) | Bagian kegiatan | Variabel | Tetap | Tetap terserap |')
    w('|---|---|---|---|---|---|')
    for g_ in G:
        w(f"| {g_} | {f(_['pool'][g_])} | {f(_['keg'][g_])} | {f(_['var'][g_])} | {f(_['tet'][g_])} | {f(_['serap'][g_])} |")
    w()
    w(f"Pool 1 = biaya SDM TIDAK_LANGSUNG × 85%; pool 2 = STAF_PABRIK × 85%; pool 3 = penyusutan aset PABRIK {f(_['peny_pabrik_fa'])} + hak guna {f(_['peny_pabrik_rou'])}. "
      f"Bagian kegiatan = tarif × jam mesin {f(cap['jm_tot'])} × indeks inflasi. Beban kapasitas menganggur = Σ(tetap − terserap) = {f(_['idle'])}.")
    w()
    w('**Biaya produk dan barang jadi (K-28, K-33..K-35a, K-13b).**')
    w('| Produk | Bahan | Upah langsung (porsi jam orang) | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/kotak | Beban pokok | Afkir | Saldo jadi | Cad. usang jadi | Aset hak | Beban hak |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c_ = CO[t][p]
        w(f"| {p} | {f(c_['bahan'])} | {f(c_['upah'])} | {f(c_['en'])} | {f(sum(c_['alok'].values()))} + {f(c_['kegp'])} | {f(c_['biaya'])} | "
          f"{f(c_['biaya'])}×{r0(c_['hw'])}÷{D} = {f(c_['wip1'])} | {f(c_['sel'])} | ({f(c_['fg0'])}+{f(c_['sel'])})÷({f(PR[t][p]['awal'])}+{f(PR[t][p]['prod'])}) = {f(c_['cpp'])} | "
          f"{f(c_['hpp'])} | {f(c_['afk'])} | {f(c_['fg1'])} | {f(c_['cadj'])} | {f(c_['uret'])}×{f(c_['cpp'])}×porsi×45÷{D} = {f(c_['hak'])} | {f(c_['bhak'])} |")
    w()
    w('**Pendapatan, rabat dan retur terutang, royalti (K-10..K-16a).**')
    w('| Produk | Kotor | Rabat | Retur | Neto | Liab. rabat (×60÷hari) | Liab. retur (×45÷hari) | Royalti | Utang royalti (×45÷hari) |')
    w('|---|---|---|---|---|---|---|---|---|')
    for p in P:
        rr = RR[t][p]; kot = sum(REV[t][(p, c)]['kot'] for c in C)
        w(f"| {p} | {f(kot)} | {f(rr['rab'])} | {f(rr['ret'])} | {f(rr['neto'])} | {f(rr['ld'])} | {f(rr['lr'])} | {f(rr['roy'])} | {f(rr['uroy'])} |")
    rl = RR[t][PL]
    w()
    w(f"Royalti lisensi = max(450.000.000; {f(rl['neto'])} × 6% = {f(rl['neto'] * F(6, 100))}) = {f(rl['roy'])}. Pendapatan bersih = Σ neto = {f(x['pend'])}.")
    w()
    w(f"**Beban pokok (K-37)** = beban pokok produk {f(x['hpp_p'])} + menganggur {f(x['idle'])} + afkir {f(x['afk'])} + amortisasi pengembangan {f(x['am_peng'])} "
      f"+ royalti {f(x['roy'])} + hak pengembalian {f(x['bhak'])} + usang {f(x['busang'])} = **{f(x['hpp'])}**. Laba kotor = {f(x['pend'] - x['hpp'])}.")
    w()
    w(f"**Beban penjualan (K-44)** = kirim {f(x['kirim'])} + komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + listing {f(x['listing'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} "
      f"+ penyusutan JUAL {f(x['peny_jual'])} + kerugian piutang {f(x['bck'])} = **{f(x['bj'])}**.")
    w()
    w(f"**Beban umum (K-45)** = beban umum tunai {f(x['ga_tot'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + penyusutan UMUM {f(x['peny_umum'])} + imbalan {f(x['imbal'])} "
      f"+ amortisasi prepaid {f(PP[t]['amort'])} = **{f(x['bu'])}**.")
    w()
    bf = x['bunga_f']
    w(f"**Laba usaha** = {f(x['ebit'])}; penyusutan total = aset tetap {f(x['peny_fa'])} + hak guna {f(LS[t]['peny'])} + pengembangan {f(x['am_peng'])} = {f(x['peny_tot'])}; EBITDA {f(x['ebitda'])}. "
      f"Beban keuangan = bunga kredit investasi {f(bf[FKI[0]])} + rekening koran {f(bf[FRK])} + bunga sewa {f(LS[t]['bunga'])} − pendapatan bunga {f(x['pdpt_bunga'])} = {f(x['keu'])}. "
      f"Laba sebelum pajak {f(x['lsp'])}. PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) {f(x['pkp'])} × 22% = {f(x['pph_ytd'])}; beban bulan ini {f(x['pph'])}. "
      f"**Laba bersih {f(x['lb'])}**.")
    w()
    w(f"**PPN (K-80..K-82).** Keluaran = {f(x['pend'])} × 11% = {f(x['ppn_k'])}. Dasar non-bahan = beban umum tunai {f(x['ga_tot'])} + overhead tunai pool 4–10 {f(x['ovh_tunai_pool'])} "
      f"+ energi {f(x['energi'])} + kirim + promosi + listing = {f(x['dasar_lain'])}. Masukan = (beli bahan {f(x['beli_b'])} + {f(x['dasar_lain'])} + capex {f(x['capex'])}) × 11% × 95% = {f(x['ppn_m'])}. "
      f"Setoran {f(x['setor'])}. Saldo {f(x['ppn_awal'])} + {f(x['ppn_k'])} − {f(x['ppn_m'])} − {f(x['setor'])} = {f(x['ppn_akhir'])}. "
      f"Utang PPh {f(x['pph_awal'])} + {f(x['pph'])} − {f(x['pph25'])} = {f(x['pph_akhir'])}.")
    w()
    w(f"**Modal kerja (K-90..K-96).** Piutang " + ', '.join(f"{c} {f(x['piut'][c])}" for c in C) + f"; cadangan {f(sum(x['ckpn'].values()))}. "
      f"Persediaan = bahan {f(x['pers_b'])} + WIP {f(x['pers_w'])} + jadi {f(x['pers_j'])} − cadangan bahan {f(x['cad_b'])} − cadangan jadi {f(x['cad_j'])} = {f(x['pers'])}. "
      f"Tagihan bruto {f(x['pbruto'])}, aset hak {f(x['hak'])}, prepaid {f(x['prepaid'])} → **aset modal kerja {f(x['mka'])}**. "
      f"Utang bahan {f(x['ub'])}, utang lain {f(x['ul'])}, akrual {f(x['akr'])}, THR {f(x['thr'])}, gaji {f(x['ug'])}, BPJS {f(x['ubp'])}, bonus {f(x['bon'])}, imbalan {f(x['imb'])}, "
      f"PPh {f(x['pph_akhir'])}, PPN {f(x['ppn_akhir'])}, utang royalti {f(x['uroy'])}, liab. rabat {f(x['ld'])}, liab. retur {f(x['lr'])} → **liabilitas modal kerja {f(x['mkl'])}**.")
    w()
    w(f"**Arus kas (K-103, K-71).** Operasi = laba bersih {f(x['lb'])} + penyusutan {f(x['peny_tot'])} − kenaikan aset MK ({f(x['mka'])} − {f(x['mka0'])}) + kenaikan liabilitas MK "
      f"({f(x['mkl'])} − {f(x['mkl0'])}) = {f(x['op'])}. Investasi = −capex {f(x['capex'])} − kapitalisasi {f(x['kap'])} = {f(x['inv'])}. "
      f"Pendanaan sebelum rekening koran = cair {f(x['cair'])} − angsuran {f(x['angs'])} − pokok sewa {f(LS[t]['pokok'])} − dividen {f(x['div'])} = {f(x['fin0'])}. "
      f"Kas sebelum rekening koran {f(x['kas_pre'])} vs minimum {f(x['KMIN'])} → rekening koran {f(x['rv'])}. Kas akhir {f(x['kas0'])} + {f(x['op'] + x['inv'] + x['fin'])} = **{f(x['kas'])}** "
      f"(cek metode langsung: {f(x['kas_langsung'])}).")
    w()
    w(f"**Neraca (K-102).** Aset = kas {f(x['kas'])} + MK {f(x['mka'])} + nilai buku aset tetap {f(x['fa_h'] - x['fa_ak'])} + AdP {f(x['adp'])} + hak guna {f(x['rou'])} "
      f"+ pengembangan {f(x['peng'])} = **{f(x['aset'])}**. Liabilitas = MK {f(x['mkl'])} + pinjaman {f(sum(x['pinj'].values()))} + sewa {f(x['liab_sewa'])} = **{f(x['liab'])}**. "
      f"Ekuitas = modal {f(O['modal'])} + saldo laba ({f(x['sl0'])} + {f(x['lb'])} − {f(x['div'])}) = **{f(x['ek'])}**. Selisih = {f(x['aset'] - x['liab'] - x['ek'])}.")
w()
w('## 4. Ringkasan pos laporan (dibulatkan)')
w()
w('| Pos | ' + ' | '.join(T) + ' |')
w('|---|---|---|---|')
ku = list(csv.DictReader(open(OUT + '/kunci.csv')))
for pid in [r['id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv'))]:
    vals = {r['periode']: r['nilai'] for r in ku if r['pos'] == pid}
    w(f"| {pid} | " + ' | '.join(r0(int(vals[t])) for t in T) + ' |')
w()
w('Tafsiran yang dipakai dan bagian yang tidak teruji dicatat di `CATATAN-PENYUSUN.md`.')
w('## 5. Akun TB revisi 11')
w()
w('BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.2). Tanpa bahan dan tanpa beban kapasitas menganggur.')
w()
w('| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |')
w('|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    a_ = sum(CO[t][p]['upah'] for p in P); b_ = sum(CO[t][p]['en'] for p in P); d_ = sum(CO[t][p]['ovh'] for p in P)
    _kum -= a_ + b_ + d_
    w(f'| {t} | {f(a_)} | {f(b_)} | {f(d_)} | {f(a_ + b_ + d_)} | {f(_kum)} |')
w()
w('KAPITALISASI_BIAYA = minus kapitalisasi pengembangan (K-29b) = (SDM TIDAK_LANGSUNG + SDM STAF_PABRIK) × porsi biaya bersama × porsi dikapitalisasi, dijumlah sejak Januari.')
w()
w('| Bulan | SDM TIDAK_LANGSUNG | SDM STAF_PABRIK | Kapitalisasi bulan itu | AKUN:KAPITALISASI_BIAYA (kumulatif) |')
w('|---|---|---|---|---|')
_kum = F(0)
for t in T:
    _kum -= PG[t]['kap']
    w(f"| {t} | {f(SD[t]['TIDAK_LANGSUNG']['tot'])} | {f(SD[t]['STAF_PABRIK']['tot'])} | {f(PG[t]['kap'])} | {f(_kum)} |")
w()
w('Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
