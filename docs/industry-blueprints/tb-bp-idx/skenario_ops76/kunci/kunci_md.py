# Membangkitkan KUNCI.md OPS-76 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops76/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"
    if '.' in s: s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',') if s not in ('', '-0') else '0'
def r0(x): return f(x, 0)
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def tri(fn): return ' / '.join(fn(t) for t in T)

w('# KUNCI OPS-76: operator telekomunikasi terpadu rekaan (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-76 (bagian A sampai P), `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, '
  '`AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (tidak diubah), serta pola hitung lapis umum OPS-40 yang sudah teruji. '
  'Tidak ada registry, rumus, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma). Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` dibulatkan ke rupiah '
  'dan `kunci_rinci.csv` ke 6 desimal. Skrip: `/home/claude/skenario_ops76/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. '
  'Tafsiran atas kalimat yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah operator telekomunikasi rekaan menjalankan dua usaha dalam satu entitas. **Engine grosir dan menara (E5)** menyewakan 400 jalur sewa kapasitas '
  'ke pelanggan grosir dan korporasi (tarif Rp9 jt per unit-bulan, minimum kontrak 280 unit-bulan) dan slot di 600 situs menara (3 slot per situs, '
  'Rp11 jt per slot-bulan dengan potongan penyewa jangkar 4%, klaim gangguan 0,3%, selisih sewa garis lurus Rp350 rb per slot, pungutan pihak ketiga 1%). '
  'E5 juga memegang hak penggunaan frekuensi (saldo Rp24 M, sisa masa 120 bulan, kewajiban baru Rp2,4 M di Januari dibayar Maret) dan menyetor '
  'pungutan regulator 1,75% atas pendapatan grosir. Tiga puluh persen jalur sewa grosir dipakai sendiri oleh jaringan ritel sebagai backhaul (penjualan internal).')
w()
w('**Engine pelanggan (E10)** melayani paket seluler prabayar lewat distributor (180.000 pelanggan, pulsa kedaluwarsa 2% per bulan), paket seluler pascabayar '
  '(25.000 pelanggan, handset bundel untuk 30% pelanggan baru), paket fixed broadband (30.000 pelanggan, seperempat dibayar di muka, modem: 20% dijual lewat bundel, '
  '80% dipasang dan tetap milik operator), dan 14 mitra interkoneksi dengan tarif menit masuk berjenjang. Biaya per pemakaian: interkoneksi menit keluar, '
  'hak frekuensi per lebar pita, sewa situs pihak lain, dan listrik situs.')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Februari: pesanan jalur sewa turun ke 250 di bawah minimum 280 (ditagih minimum), okupansi total E5 '
  'jatuh di bawah normal 61% sehingga ada beban kapasitas menganggur E5, kredit SLA fixed broadband, insentif penyewa menara Rp240 jt (24 bulan), '
  'uang jaminan dipotong, pesangon, provisi umum dan provisi kontrak merugi. Maret: situs menara bertambah 10 tetapi 30 slot tidak dapat dijual, '
  'kapasitas akses tetap dinaikkan sehingga segmen penentu E10 berganti ke akses seluler dan utilisasinya di bawah normal 72% (beban menganggur E10), '
  'THR dibayar, perangkat radio baru siap pakai, kendaraan dijual, dividen Rp8 M. Upah naik 4% mulai Februari; inflasi 0,4%, 0,3%, 0,5%. Lahan situs disewa '
  'mulai Februari (PSAK 116). Semua input skenario (L1.17) kosong.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah', 'Kurs'],
   [[t, DAYS[t], r0(g('L1.1.HARI_LIBUR', t)), pc(g('L1.1.INFLASI', t)), n(IINF[t], 12), pc(g('L1.1.NAIK_UPAH', t)), n(IUPAH[t]), r0(KURS[t])] for t in T])
w('### E5: kapasitas, permintaan, tarif')
tb(['Butir', 'Jan / Feb / Mar'], [
    ['Kapasitas jalur sewa terpasang', tri(lambda t: r0(V5[t]['fisik'][JALUR]))],
    ['Situs menara × slot per situs', tri(lambda t: f"{r0(g('L3.OPS76.SITUS_MENARA', t))} × {r0(g('L3.OPS76.SLOT_PER_SITUS', t))}")],
    ['Slot tidak dapat dijual', tri(lambda t: r0(g('L3.OPS76.UNIT_TUTUP_E5', t, t=SLOT)))],
    ['Hari tidak buka jalur sewa (hanya mengubah hari jual)', tri(lambda t: r0(g('L3.OPS76.HARI_TUTUP_E5', t, t=JALUR)))],
    ['Kapasitas jalur dipesan', tri(lambda t: r0(g('L3.OPS76.KAPASITAS_DIPESAN', t)))],
    ['Penyewa per situs', tri(lambda t: n(g('L3.OPS76.PENYEWA_PER_SITUS', t)))],
    ['Minimum ditagih jalur × grosir', '280 unit-bulan'],
    ['Tarif jalur / slot per unit-bulan', 'Rp9.000.000 / Rp11.000.000'],
    ['Potongan / klaim / selisih sewa GL / pungutan (slot × menara)', '4% / 0,3% / Rp350.000 per slot ditagih / 1% dari (kotor − potongan)'],
    ['Penerimaan di muka grosir (masa 36 bulan)', tri(lambda t: r0(g('L3.OPS76.TERIMA_MUKA_E5', t, c=GROSIR)))],
    ['Uang jaminan menara diterima / dikembalikan / dipotong', 'Rp300 jt Jan / Rp100 jt Mar / Rp20 jt Feb'],
    ['Hari layanan belum bernota grosir / menara', '5 / 10'],
    ['Insentif penyewa menara (masa 24 bulan)', 'Rp240 jt Feb'],
    ['Perolehan properti investasi', tri(lambda t: r0(g('L3.OPS76.CAPEX_PROPERTI_E5', t)))],
    ['Beban penjualan khusus grosir / menara', tri(lambda t: f"{r0(g('L3.OPS76.BEBAN_JUAL_LAIN_E5', t, c=GROSIR))} / {r0(g('L3.OPS76.BEBAN_JUAL_LAIN_E5', t, c=MENARA))}")],
    ['Jam orang / jam alat per unit-bulan (jalur; slot)', '1,5 / 0,5 ; 0,8 / 0,3'],
    ['Suku cadang per unit-bulan (jalur; slot); harga Rp + USD', '0,05 ; 0,1 ; Rp1.200.000 + USD 40/40/42; hari stok 60'],
    ['Energi per unit-bulan: listrik (jalur 120, slot 450) × Rp1.450; genset slot 15 × Rp6.800', 'diindeks inflasi'],
    ['Upah borongan slot menara', 'Rp150.000 per slot terjual × indeks upah'],
    ['Okupansi normal; porsi biaya bersama E5 / E10', '61%; 35% / 65%'],
    ['Porsi penjualan internal kanal grosir', '30%'],
    ['Hak frekuensi: saldo awal, sisa masa, kewajiban baru, bayar, akresi', 'Rp24 M; 120/119/118; Rp2,4 M Jan; Rp2,4 M Mar; 8% setahun'],
    ['Pungutan regulator grosir', '1,75% × pendapatan neto E5 semua kanal']])
w('### E10: paket')
tb(['Paket', 'Pelanggan awal', 'Baru Jan/Feb/Mar', 'Berhenti', 'Harga paket', 'Pemakaian / jenjang', 'Diskon', 'Porsi prabayar', 'Umur pelanggan'],
   [[PRA, '180.000', '14.000 / 12.000 / 15.000', '6%', '38.000 / 38.000 / 39.000', '12 GB; kuota 10; Rp4.000/GB di atas kuota', '8% (marjin distributor)', '1', 16],
    [PASCA, '25.000', '900 / 800 / 1.000', '1,5%', '145.000', '25 GB; kuota 20; Rp3.000/GB', '3%', 'kosong', 40],
    [FBB, '30.000', '1.200 / 1.000 / 1.400', '1,8% / 2% / 1,8%', '330.000', '-', '5% / 5% / 7%', '0,25', 48],
    [MITRA, '14', '-', '-', '15.000.000 (port)', '400rb/370rb/410rb menit; Rp110 s.d. 300rb, Rp90 di atasnya', '-', 'kosong', 60]])
w('Pelanggan baru ditagih setengah bulan. Handset bundel: 0,3 per pelanggan baru pascabayar, ditagih Rp1,5 jt, SSP Rp4 jt, SSP layanan dan imbalan komitmen Rp3,48 jt. '
  'Modem: 1 per pelanggan baru broadband, 20% dijual (ditagih Rp200 rb, SSP Rp600 rb, SSP layanan dan imbalan komitmen Rp3,96 jt), 80% dipasang (Rp520 rb per unit, sisa umur 48 bulan). '
  'Aktivasi Rp50 rb (pascabayar) dan Rp250 rb (broadband). Komisi per pelanggan baru Rp5 rb / Rp250 rb / Rp300 rb; komisi perpanjangan pascabayar 3% × Rp50 rb. '
  'Hari prabayar 25 (prabayar) dan 30 (broadband); hari belum ditagih 12 / 10 / 30 (pascabayar, broadband, mitra). Pungutan regulator 1,75% dari pendapatan kotor, disetor 30 hari. '
  'Biaya pemakaian: menit keluar 20 / 45 per pelanggan seluler dan 350.000 per mitra × Rp150; lebar pita 60 × porsi 60%/15% × Rp25 jt; 400 situs disewa × porsi 60%/20%/20% × Rp8 jt; '
  'kWh 1,5 jt / 1,38 jt / 1,52 jt × porsi situs × Rp1.450. Tiket dukungan 0,01 × Rp15 rb, 0,05 × Rp30 rb, 0,12 × Rp60 rb (diindeks). Biaya pasokan = volume distribusi 99 / 84 / 103,5 × Rp9 jt.')
w()
w('### Lapis umum')
w('Jumlah orang: LANGSUNG 180, TIDAK_LANGSUNG 60, STAF_PABRIK 40, JUAL 70, UMUM 60; gaji pokok + tunjangan Rp11 jt / 8,5 jt / 19 jt / 15 jt / 20 jt; lembur 10% dan 5%; '
  'THR Maret, bonus Desember (UMUM 2×). BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). '
  'Sepuluh pos beban umum dasar (sewa kantor 70 jt, listrik dan air 25 jt, profesional 180 jt, ATK 10 jt, TI 90 jt, telepon 20 jt, perjalanan 45 jt, izin 50 jt, '
  'asuransi 20 jt, bank 12 jt). Promosi dasar 1,5 M / 1,2 M / 1,7 M. Alokasi biaya bersama 400 jt × 25%. Imbalan kerja 70 jt per bulan; pesangon 90 jt Feb; pengukuran kembali 30 jt Mar. '
  'Kredit investasi Rp80 M (9,5%, angsuran 1,2 M); rekening koran plafon 25 M (11%), kas minimum 8 M. PPN 11%, porsi PPN masukan 90%, PPh 22%, PPh 25 Rp1,8 M per bulan, '
  'PPh 29 Rp1,5 M Maret. Lima aset register, sewa lahan situs Rp120 jt per bulan 60 bulan (diskonto 12%), biaya dibayar di muka Rp960 jt Januari (12 bulan).')
w()
w('## 3. Langkah hitung per bulan')
for t in T:
    i = ti(t); D = DAYS[t]; v5 = V5[t]; x5 = R5[t]; c5 = CO5[t]; b = BH[t]; v10 = V10[t]; x10 = R10[t]; c10 = CO10[t]; x = R[t]; I = IINF[t]
    w(f'### {NB[t]} 2027 ({D} hari)')
    w()
    w('**E5 kapasitas dan volume (K-20..K-23a).**')
    w(f'- Kapasitas jalur = {r0(v5["sedia"][JALUR])} × {r0(v5["hjual"][JALUR])} × (1 ÷ {r0(v5["hjual"][JALUR])}) = {r0(v5["kap"][JALUR])}; '
      f'slot = ({r0(v5["fisik"][SLOT])} − {r0(v5["fisik"][SLOT] - v5["sedia"][SLOT])}) = {r0(v5["kap"][SLOT])}.')
    w(f'- Terjual jalur = {n(v5["jual_t"][JALUR])}; slot = {r0(g("L3.OPS76.SITUS_MENARA", t))} × {n(g("L3.OPS76.PENYEWA_PER_SITUS", t))} = {n(v5["jual_t"][SLOT])}. '
      f'Ditagih jalur = max({n(v5["jual_t"][JALUR])}; 280) = {n(v5["tagih"][(JALUR, GROSIR)])}.')
    w(f'- Okupansi total = {n(v5["ut_tot"])} ÷ {n(sum(v5["kap"].values()))} = {n(v5["okup"], 8)}; faktor serap = min(1; okupansi ÷ 0,61) = {n(v5["fs"], 8)}.')
    w(f'- Jam orang = {n(v5["jo"][JALUR])} + {n(v5["jo"][SLOT])} = {n(v5["jo_tot"])}; jam alat = {n(v5["ja"][JALUR])} + {n(v5["ja"][SLOT])} = {n(v5["ja_tot"])}.')
    w()
    w('**E5 pendapatan dan saldo (K-10..K-19a, K-25..K-25b, K-242).**')
    rj, rs = x5['rev'][(JALUR, GROSIR)], x5['rev'][(SLOT, MENARA)]
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Kotor jalur × grosir', f'{n(v5["tagih"][(JALUR, GROSIR)])} × {r0(rj["tar"])}', f(rj['kot'])],
        ['Kotor slot × menara', f'{n(v5["tagih"][(SLOT, MENARA)])} × {r0(rs["tar"])}', f(rs['kot'])],
        ['Potongan slot', f'{f(rs["kot"])} × 4%', f(rs['pot'])],
        ['Klaim slot', f'({f(rs["kot"])} − {f(rs["pot"])}) × 0,3%', f(rs['kl'])],
        ['Neto slot (PDPT_NETO)', 'kotor − potongan − klaim', f(rs['neto'])],
        ['Amortisasi insentif menara', 'Rp240 jt ÷ 24 sejak Februari', f(x5['amort_ins'][MENARA])],
        ['Neto kanal grosir / menara (K-16)', f'{f(rj["neto"])} ; {f(rs["neto"])} − {f(x5["amort_ins"][MENARA])}',
         f'{f(x5["neto_c"][GROSIR])} / {f(x5["neto_c"][MENARA])}'],
        ['Selisih sewa garis lurus menara', f'{n(v5["tagih"][(SLOT, MENARA)])} × 350.000', f(x5['selisih'][MENARA])],
        ['Aset sewa GL menara', f'{f(x5["sewagl0"][MENARA])} + {f(x5["selisih"][MENARA])}', f(x5['sewagl'][MENARA])],
        ['Insentif ditangguhkan', f'{f(x5["ins0"][MENARA])} + {f(x5["bayar_ins"][MENARA])} − {f(x5["amort_ins"][MENARA])}', f(x5['ins'][MENARA])],
        ['Pungutan pihak ketiga (saldo)', f'({f(rs["kot"])} − {f(rs["pot"])}) × 1%; setoran = saldo lalu', f(x5['pung_s'][MENARA])],
        ['Di muka diperhitungkan grosir', 'jumlah penerimaan sejak Jan ÷ 36 (termasuk bulan terima)', f(x5['diakui'][GROSIR])],
        ['Saldo di muka grosir', f'{f(x5["muka0"][GROSIR])} + {f(x5["terima"][GROSIR])} − {f(x5["diakui"][GROSIR])}', f(x5['muka'][GROSIR])],
        ['Uang jaminan menara', f'{f(x5["dep0"][MENARA])} + {f(x5["dpt"][MENARA])} − {f(x5["dpk"][MENARA])} − {f(x5["dpp"][MENARA])}', f(x5['dep'][MENARA])],
        ['Aset kontrak grosir / menara', f'{f(x5["neto_tc"][GROSIR])} × 5 ÷ {D} ; {f(x5["neto_tc"][MENARA])} × 10 ÷ {D}',
         f'{f(x5["ak"][GROSIR])} / {f(x5["ak"][MENARA])}'],
        ['Properti investasi', f'{f(x5["prop0"])} + {f(x5["capex_prop"])}', f(x5['prop'])],
        ['Amortisasi hak frekuensi', f'({f(x5["hak0"][HAK])} + {f(x5["tambah"][HAK])}) ÷ {r0(g("L3.OPS76.SISA_MASA_HAK", t))}', f(x5['amort_hak'][HAK])],
        ['Saldo hak', 'awal + tambah − amortisasi', f(x5['hak'][HAK])],
        ['Akresi; liabilitas konsesi', f'{f(x5["lk0"][HAK])} × 8% ÷ 12; awal + {f(x5["kew"][HAK])} + akresi − {f(x5["bayar_kons"][HAK])}',
         f'{f(x5["akresi"][HAK])}; {f(x5["lk"][HAK])}'],
        ['Pungutan regulator grosir (bagi hasil)', f'{f(x5["neto5"])} × 1 × 1,75%', f(x5['bagi'][PUNGREG])],
        ['Penjualan internal', f'{f(x5["neto_c"][GROSIR])} × 30%', f(x5['internal'])],
        ['Dasar tagihan grosir (K-90)', f'({f(x5["neto_c"][GROSIR])} − {f(x5["diakui"][GROSIR])}) × 70%', f(x5['dasar_tagih'][GROSIR])],
        ['Dasar tagihan menara', f'{f(x5["neto_c"][MENARA])} − {f(x5["selisih"][MENARA])}', f(x5['dasar_tagih'][MENARA])],
        ['Dasar PPN grosir (K-80)', f'({f(x5["neto_c"][GROSIR])} − {f(x5["diakui"][GROSIR])} + {f(x5["terima"][GROSIR])}) × 70%', f(x5['dasar_ppn'][GROSIR])]])
    w('**E5 suku cadang (K-24..K-27).**')
    w(f'Pemakaian = {n(v5["jual_t"][JALUR])} × 0,05 + {n(v5["jual_t"][SLOT])} × 0,1 = {n(b["use"])}; target = {n(b["use_n"])} × 60 ÷ {D} = {n(b["target"])}; '
      f'beli = max(0; {n(b["use"])} + {n(b["target"])} − {n(b["sq"])}) = {n(b["beli"])} × {f(b["h"])} = {f(b["beli_rp"])}; '
      f'harga rata-rata = ({f(b["sv"])} + {f(b["beli_rp"])}) ÷ ({n(b["sq"])} + {n(b["beli"])}) = {f(b["avg"], 4)}; saldo akhir {n(b["eq"])} satuan, {f(b["ev"])}.')
    w()
    w('**SDM (K-51..K-58).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Borongan', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, f(SD[t][k]['dasar']), f(SD[t][k]['gaji']), f(SD[t][k]['borong']), f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']),
         f(SD[t][k]['tot']), f(SD[t][k]['ug']), f(SD[t][k]['ub']), f(SD[t][k]['thr_ak'])] for k in K])
    w(f'Borongan = {n(v5["jual_t"][SLOT])} × 150.000 × {n(IUPAH[t])}. THR {"dibayar bulan ini (saldo awal + akrual)" if int(t[-2:]) == 3 else "diakru"}.')
    w()
    w('**E5 pool, upah langsung, beban pokok (K-28..K-37).**')
    tb(['Pool', 'Nilai pool (dasar)', 'Bagian ikut kegiatan', 'Variabel', 'Tetap', 'Tetap diserap'],
       [[g_, f(c5['pool'][g_]), f(c5['gerak'].get(g_, 0)), f(c5['var'][g_]), f(c5['tet'][g_]), f(c5['serap'][g_])] for g_ in G5])
    tb(['Tipe', 'Bahan', 'Upah langsung', 'Energi langsung', 'Overhead', 'Beban pokok tipe'],
       [[tp, f(b['bahan_t'][tp]), f(c5['upah'][tp]), f(c5['en_t'][tp]), f(c5['ovh'][tp]), f(c5['hpp_t'][tp])] for tp in TP])
    w(f'Upah langsung = SDM LANGSUNG {f(SD[t]["LANGSUNG"]["tot"])} × 35% × porsi jam orang. Beban menganggur E5 = {f(c5["idle"])}. '
      f'Beban pokok E5 = {f(sum(c5["hpp_t"].values()))} + {f(c5["idle"])} + {f(x5["amort_hak"][HAK])} + {f(x5["bagi"][PUNGREG])} = **{f(c5["hpp"])}**.')
    w()
    w('**E10 pelanggan, pendapatan, saldo kontrak (K-211..K-224).**')
    rows = []
    for o in PK:
        k_ = (o, PAIR[o])
        rows.append([o, n(v10['pel_awal'][k_]), n(v10['henti'][k_]), n(v10['baru'][k_]), n(v10['pel_akhir'][k_]), n(v10['tagih_pel'][k_]),
                     f(x10['tetap'][k_]), f(x10['pakai'][k_]), f(x10['diskon'][k_]), f(x10['sla'][k_]), f(x10['real'][k_]), f(x10['pdpt_dev'][k_]),
                     f(x10['akt_pdpt'][k_]), f(x10['kdl'][k_]), f(x10['neto'][k_])])
    tb(['Paket', 'Awal', 'Berhenti', 'Baru', 'Akhir', 'Ditagih', 'Paket tetap', 'Pemakaian', 'Diskon', 'Kredit SLA', 'Realisasi bundel', 'Perangkat', 'Aktivasi', 'Kedaluwarsa', 'Neto'], rows)
    rows = []
    for o in PK:
        k_ = (o, PAIR[o])
        rows.append([o, f(x10['berulang'][k_]), f(x10['diakui'][k_]), f(x10['target'][k_]), f(x10['kas_muka'][k_]), f(x10['muka'][k_]), f(x10['blm'][k_]),
                     f(x10['bundel'][k_]), f(x10['aktv'][k_]), f(x10['tagih'][k_]), f(x10['kom'][k_]), f(x10['pung'][k_])])
    tb(['Paket', 'Berulang', 'Diakui dari prabayar', 'Target prabayar', 'Kas prabayar', 'Saldo prabayar', 'Belum ditagih', 'Aset bundel', 'Aktivasi ditangguhkan', 'Tagihan terbit', 'Aset komisi', 'Pungutan'], rows)
    w('Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan aktivasi − kenaikan aset bundel (K-222, butir daftar). '
      f'Harga perangkat hasil alokasi: handset ({r0(1500000)} + {r0(3480000)}) × 4.000.000 ÷ 7.480.000 = {f(alokasi_hrg(t, PASCA, HS))}; '
      f'modem (200.000 + 3.960.000) × 600.000 ÷ 4.560.000 = {f(alokasi_hrg(t, FBB, MODEM))}. Utang pungutan = {f(sum(x10["pung"].values()))} × 30 ÷ {D} = {f(x10["upung"])}.')
    w()
    w('**E10 perangkat (K-228).**')
    tb(['Jenis', 'Dijual', 'Dipasang', 'Target stok', 'Beli unit', 'Harga beli', 'Harga rata-rata', 'Beban pokok', 'Stok akhir', 'Pengadaan dipasang', 'Penyusutan', 'Nilai buku'],
       [[vv, n(DV[t][vv]['jual']), n(DV[t][vv]['pasang']), n(DV[t][vv]['target']), n(DV[t][vv]['beli']), f(DV[t][vv]['h']), f(DV[t][vv]['avg'], 4),
         f(DV[t][vv]['hpp']), n(DV[t][vv]['eq']), f(DV[t][vv]['pengadaan']), f(DV[t][vv]['peny']), f(DV[t][vv]['nb'])] for vv in DEV])
    w('**E10 biaya, pool, beban pokok (K-229..K-237).**')
    tb(['Paket', 'Menit keluar', 'Frekuensi', 'Sewa situs', 'Listrik', 'Dukungan', 'Overhead', 'Pungutan', 'Garansi', 'Beban pokok langsung'],
       [[o, f(c10['biaya'][o][YI]), f(c10['biaya'][o][YF]), f(c10['biaya'][o][YS]), f(c10['biaya'][o][YL]), f(c10['dukung'][o]), f(c10['ovh'][o]),
         f(c10['pung_o'][o]), f(c10['gar_beban'][o]), f(c10['hpp_o'][o])] for o in PK])
    tb(['Pool', 'Nilai pool (dasar)', 'Bagian ikut kegiatan', 'Variabel', 'Tetap', 'Tetap diserap'],
       [[g_, f(c10['pool'][g_]), f(c10['gerak'].get(g_, 0)), f(c10['var'][g_]), f(c10['tet'][g_]), f(c10['serap'][g_])] for g_ in G10])
    w(f'Utilisasi: seluler {n(c10["beban_seg"][SEG[0]])} ÷ 160.000 = {n(c10["util"][SEG[0]], 8)}; tetap {n(c10["beban_seg"][SEG[1]])} ÷ '
      f'{r0(g("L3.OPS76.KAP_JARINGAN_E10", t, w=SEG[1]))} = {n(c10["util"][SEG[1]], 8)}; faktor serap = min(1; {n(c10["upen"], 8)} ÷ 0,72) = {n(c10["fs"], 8)}. '
      f'Pool 1 = SDM LANGSUNG × 65% = {f(c10["sdm_tek"])} (tanpa fase). Amortisasi PL = {f(c10["pl_siap0"])} ÷ 36 = {f(c10["am_pl"])}. '
      f'Garansi: saldo {f(c10["gar0"])} + {f(sum(c10["gar_beban"].values()))} − {f(c10["gar_klaim"])} = {f(c10["gar"])}. Provisi rugi kontrak {f(c10["prug"])}.')
    w(f'Beban pokok E10 = {f(sum(c10["hpp_o"].values()))} + perangkat {f(c10["hpp_dev"])} + pasokan {f(c10["pasokan"])} + amortisasi PL {f(c10["am_pl"])} '
      f'+ penyusutan perangkat {f(c10["peny_dev"])} + menganggur {f(c10["idle"])} + provisi rugi {f(c10["rug_tambah"])} = **{f(c10["hpp"])}**.')
    w()
    w('**Laba rugi (K-100..K-101, K-242).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Pendapatan bersih', f'E5 {f(sum(x5["neto_c"].values()))} + E10 {f(sum(x10["neto_c"].values()))} − internal {f(x["internal"])}', f(x['pend'])],
        ['Beban pokok', f'{f(c5["hpp"])} + {f(c10["hpp"])} − {f(x["internal"])}', f(x['hpp'])],
        ['Beban penjualan', f'promosi {f(x["promosi"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + peny JUAL {f(x["peny_jual"])} + CKPN {f(x["bck"])} '
                            f'+ khusus E5 {f(x["jual_khusus"])} + komisi E10 {f(c10["kom_am"])} + perpanjangan {f(c10["kom_perp"])}', f(x['bj'])],
        ['Beban umum', f'GA {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + peny {f(x["peny_umum"])} + imbalan {f(x["imbal"])} '
                       f'+ prepaid {f(PP[t]["amort"])} + bersama {f(x["bersama"])}', f(x['bu'])],
        ['Lain-lain', f'laba lepas {f(x["laba_lepas"])} + input {f(x["lain_in"])} + jaminan dipotong {f(x["dep_potong"])} − provisi {f(x["prov_beban"])}', f(x['lain'])],
        ['Laba usaha', 'pendapatan − pokok − jual − umum + lain', f(x['ebit'])],
        ['Penyusutan total', f'register {f(x["peny_reg"])} + ROU {f(LS[t]["peny"])} + hak {f(x5["amort_hak"][HAK])} + PL {f(c10["am_pl"])} + perangkat {f(c10["peny_dev"])}', f(x['peny_tot'])],
        ['Beban keuangan', f'bunga KI {f(x["bunga_ki"])} + RK {f(x["bunga_rk"])} + sewa {f(LS[t]["bunga"])} + akresi {f(x["akresi"])} − {f(x["pdpt_bunga"])}', f(x['keu'])],
        ['Laba sebelum pajak', '', f(x['lsp'])],
        ['PPh tahun berjalan', f'max(0; {f(x["pkp"])}) × 22%', f(x['pph_ytd'])],
        ['Beban pajak kini', 'YTD − YTD bulan lalu', f(x['pph'])],
        ['Pajak tangguhan', f'{f(x["dta0"])} − {f(x["dta"])}', f(x['b_tangguh'])],
        ['Laba bersih', '', f(x['lb'])], ['OCI', f'−{f(x["ukur"])}', f(x['oci'])]])
    w('**Pajak dan modal kerja (K-80..K-96).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['PPN keluaran', f'jumlah dasar PPN kanal {f(sum(x["dasar_ppn"].values()))} × 11%', f(x['ppn_k'])],
        ['Dasar non-bahan', f'GA {f(x["ga_tot"])} + overhead tunai {f(x["ovh_tunai"])} + promosi + khusus E5 + perpanjangan', f(x['dasar_lain'])],
        ['PPN masukan', f'(beli bersih {f(x["beli_bersih"])} + {f(x["dasar_lain"])} + capex {f(x["capex"])} + engine {f(x["ppn_eng"])}) × 11% × 90%', f(x['ppn_m'])],
        ['Saldo PPN', f'{f(x["ppn0"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − setor {f(x["setor"])}', f(x['ppn_akhir'])],
        ['Utang PPh', f'{f(x["pph0"])} + {f(x["pph"])} − {f(x["pph25"])} − {f(x["pph29"])}', f(x['pph_akhir'])],
        ['Piutang (6 kanal)', 'dasar tagihan × 1,11 × DSO ÷ hari', ' / '.join(f(x['piut'][c]) for c in C)],
        ['Cadangan kerugian', 'piutang × persen', f(sum(x['ckpn'].values()))],
        ['Utang usaha bahan', f'{f(x["beli_bersih"])} × 1,099 × 30 ÷ {D}', f(x['ub'])],
        ['Utang lain-lain', f'{f(x["dasar_lain"])} × 1,099 × 30 ÷ {D}', f(x['ul'])],
        ['Akrual', f'({f(x["ga_tot"])} + {f(x["ovh_tunai"])}) × 6 ÷ {D}', f(x['akr'])],
        ['Aset modal kerja', f'piutang neto + persediaan {f(x["pers"])} + aset operasi E5 {f(x["op5"])} + E10 {f(x["op10"])} + prepaid {f(x["prepaid"])}', f(x['mka'])],
        ['Liabilitas modal kerja', f'... + liabilitas operasi E5 {f(x["lop5"])} + E10 {f(x["lop10"])}', f(x['mkl'])]])
    w('**Arus kas dan neraca (K-102, K-103).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Arus kas operasi', f'{f(x["lb"])} + {f(x["peny_tot"])} + {f(x["b_tangguh"])} − {f(x["laba_lepas"])} − ({f(x["mka"])} − {f(x["mka0"])}) '
                             f'+ ({f(x["mkl"])} − {f(x["mkl0"])}) − {f(x["ukur"])}', f(x['op'])],
        ['Arus kas investasi', f'{f(x["hasil"])} − capex {f(x["capex"])} − properti {f(x5["capex_prop"])} − hak {f(x["tambah_hak"])} − perangkat dipasang {f(x["pengadaan"])}', f(x['inv'])],
        ['Pendanaan sebelum RK', f'− angsuran {f(x["angs"])} − pokok sewa {f(LS[t]["pokok"])} − dividen {f(x["div"])}', f(x['fin0'])],
        ['Rekening koran', f'kas sebelum RK {f(x["kas_pre"])} lawan minimum 8 M; saldo RK lalu {f(x["rk0"])}', f(x['rv'])],
        ['Kas akhir', f'{f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin"])}', f(x['kas'])],
        ['Jumlah aset', f'kas + MK aset + register {f(x["fa_h"] - x["fa_ak"])} + AdP {f(x["adp"])} + ROU {f(x["rou"])} + engine {f(x["eng"])} + pajak tangguhan {f(x["dta"])}', f(x['aset'])],
        ['Jumlah liabilitas', f'MK liab + pinjaman {f(x["ki"] + x["rk"])} + sewa {f(x["liab_sewa"])}', f(x['liab'])],
        ['Ekuitas', f'modal {f(x["modal"])} + saldo laba {f(x["sl"])} + OCI {f(x["akum_oci"])}', f(x['ek'])],
        ['Cek', 'aset − liabilitas − ekuitas', f(x['aset'] - x['liab'] - x['ek'])]])
w('## 4. Ringkasan kunci (dibulatkan)')
w()
POS = [('L1.15.PENDAPATAN', 'pend'), ('L1.15.HPP', 'hpp'), ('L1.15.BEBAN_JUAL', 'bj'), ('L1.15.BEBAN_UMUM', 'bu'), ('L1.15.LAIN', 'lain'),
       ('L1.15.EBIT', 'ebit'), ('L1.15.PENY_TOTAL', 'peny_tot'), ('L1.15.KEUANGAN', 'keu'), ('L1.15.LSP', 'lsp'), ('L1.13.PPH', 'pph'),
       ('L1.15.LABA_BERSIH', 'lb'), ('L1.15.KAS', 'kas'), ('L1.15.MK_ASET', 'mka'), ('L1.15.MK_LIAB', 'mkl'), ('L1.15.TOTAL_ASET', 'aset'),
       ('L1.15.TOTAL_LIAB', 'liab'), ('L1.15.EKUITAS', 'ek'), ('L1.15.AK_OPERASI', 'op'), ('L1.15.AK_INVESTASI', 'inv'),
       ('L1.15.AK_PENDANAAN', 'fin'), ('L1.13.SALDO_PPN', 'ppn_akhir'), ('L1.13.UTANG_PPH', 'pph_akhir')]
tb(['Pos'] + T, [[p_] + [r0(R[t][k_]) for t in T] for p_, k_ in POS])
w('## 5. Akun TB HPP')
w()
w('Akun `HPP` hanya berisi nilai suku cadang situs E5 yang dipakai kedua tipe (K-24, K-27), kumulatif, debit; ini bukan beban pokok laporan dan tidak memuat perangkat E10. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris. '
  'Tiap bulan jumlah semua akun neraca (termasuk saldo laba) tepat nol, dan jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE (O.3).')
w()
tb(['Bulan', 'Pemakaian Rp bulan itu', 'Saldo akun HPP', 'Pembanding: saldo awal + pembelian kumulatif − saldo akhir'],
   [[t, ' + '.join(f(BH[t]['bahan_t'][tp]) for tp in TP) + f' = {f(BH[t]["use_rp"])}', f(sum(BH[y]['use_rp'] for y in T[:i + 1])),
     f'{f(BH[T[0]]["sv"])} + {f(sum(BH[y]["beli_rp"] for y in T[:i + 1]))} − {f(BH[t]["ev"])}'] for i, t in enumerate(T)])
w('Daftar lengkap ada di `kunci.csv` (semua pos POS-LAPORAN dan akun TB) dan `kunci_rinci.csv` (semua pos POS-RINCI per anggota).')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
