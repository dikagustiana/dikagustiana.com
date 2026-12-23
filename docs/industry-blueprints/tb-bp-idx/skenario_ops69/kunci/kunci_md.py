# Membangkitkan KUNCI.md OPS-69 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_ops69/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
f = fmt
def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"
    if '.' in s: s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',') if s else '0'
def r0(x): return f(x, 0)
def pc(x): return n(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)
def tb(head, rows):
    if L and L[-1] != '': w()
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r_ in rows: w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()
def j3(fn): return ' / '.join(fn(t) for t in T)

w('# KUNCI OPS-69: penyiaran dan TV berbayar terpadu, dua engine E5 + E10 (REKAAN)')
w()
w('Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-69, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan `masukan/*.csv` yang sudah ditetapkan penyusun workbook (tidak diubah). Pola lapis umum dari contoh OPS-40 yang sudah cocok penuh. '
  'Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka adalah data rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Hitungan pendamping: `/home/claude/skenario_ops69/kunci/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Satu entitas rekaan menjalankan dua usaha. **Stasiun (E5)** menjual detik slot iklan ke kanal agensi iklan dan sponsor (9.000 detik per hari, tarif neto Rp46.000 per detik, '
  'naik ke Rp48.000 di Maret, potongan agensi 15%, klaim spot tidak tayang 0,5%) dan paket lisensi hak siar ke kanal mitra lisensi (24 paket per bulan, Rp90 jt per paket, minimum kontrak 17 paket). '
  'Seperempat paket lisensi dipasok ke platform streaming sendiri dan dieliminasi. Stasiun memegang hak frekuensi (kewajiban konsesi baru Rp1,2 M di Januari, dibayar Maret), '
  'membayar royalti musik 1,75% dan bagi hasil pemilik hak 4% atas pendapatan neto, dan memegang pustaka konten (judul produksi sendiri dan judul lisensi pihak ketiga) yang diamortisasi menurut penayangan; '
  'judul lisensi diturunkan nilainya di Maret.')
w()
w('**Platform (E10)** menjual paket TV berbayar (62.000 pelanggan awal, ARPU Rp145.000 lalu Rp149.000 di Maret, film pay-per-view, dekoder bundel, biaya aktivasi, 35% prabayar) '
  'dan paket streaming (118.000 pelanggan awal, ARPU Rp49.000, 90% prabayar, kredit SLA di Februari). Platform menyewa 10 transponder (Rp420 jt per transponder per bulan), '
  'membeli dekoder impor dalam USD, memasang 60% dekoder di rumah pelanggan sebagai aset tetap, dan memikul 40% biaya bersama SDM dan penyusutan (stasiun 60%).')
w()
w('Februari: satu hari slot iklan tutup, pesanan iklan turun sehingga okupansi di bawah okupansi normal 70% dan timbul beban menganggur stasiun; paket lisensi ditagih minimum 17. '
  'Maret: dua paket lisensi tidak dapat dijual, kapasitas segmen platform naik sehingga utilisasi platform di bawah normal 80% dan timbul beban menganggur platform; THR dibayar; '
  'kendaraan dijual; peralatan siaran baru siap pakai; dividen Rp4 M. Gedung studio disewa mulai Februari (PSAK 116). Upah naik 4% di Februari. Tanpa skenario (L1.17 kosong). '
  'Kas tidak pernah di bawah kas minimum, jadi rekening koran tidak ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari libur', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[t, DAYS[t], r0(g('L1.1.HARI_LIBUR', t)), pc(g('L1.1.INFLASI', t)), n(IINF[t], 12), pc(g('L1.1.NAIK_UPAH', t)), n(IUPAH[t])] for t in T])
w('### Stasiun E5')
tb(['Butir', 'Januari', 'Februari', 'Maret'], [
    ['Detik iklan tersedia per hari × hari jual', *[f"{r0(V5[t]['sedia'][DT])} × {V5[t]['hjual'][DT]}" for t in T]],
    ['Paket lisensi tersedia', *[r0(V5[t]['sedia'][PK]) for t in T]],
    ['Detik dipesan agensi', *[r0(V5[t]['minta'][(DT, AG)]) for t in T]],
    ['Paket dipesan mitra (minimum 17)', *[r0(V5[t]['minta'][(PK, ML)]) for t in T]],
    ['Tarif per detik / per paket', *[f"{r0(V5[t]['rev'][(DT, AG)]['tar'])} / {r0(V5[t]['rev'][(PK, ML)]['tar'])}" for t in T]],
    ['Pembayaran di muka agensi (masa 3 bulan)', *[r0(MK5[t]['terima'][AG]) for t in T]],
    ['Uang jaminan diterima / dikembalikan / dipotong', *[f"{r0(MK5[t]['dpt'][AG])} / {r0(MK5[t]['dpk'][AG])} / {r0(MK5[t]['dpp'][AG])}" for t in T]],
    ['Kapitalisasi konten produksi sendiri / lisensi', *[f"{r0(KN[t][JPS]['kap'])} / {r0(KN[t][JLP]['kap'])}" for t in T]],
    ['Penayangan ÷ sisa penayangan (produksi / lisensi)', *[f"{r0(KN[t][JPS]['tay'])}÷{KN[t][JPS]['sisa']} / {r0(KN[t][JLP]['tay'])}÷{KN[t][JLP]['sisa']}" for t in T]],
    ['Sisa masa izin frekuensi (bulan)', *[str(KS[t][HAK]['sisa']) for t in T]],
    ['Beban penjualan khusus agensi', *[r0(g('L2.E5.BEBAN_JUAL_LAIN', t, c=AG)) for t in T]]])
w('Lain-lain E5: jam orang 0,02 per detik dan 6 per paket; jam alat 0,004 per detik dan 2 per paket; listrik pemancar 0,3 kWh per detik × Rp1.450 × indeks; '
  'luas 0,2 per detik-harian dan 25 per paket; hari belum bernota agensi 6; porsi internal mitra lisensi 25%; akresi konsesi 8% setahun; nilai terpulihkan judul lisensi Maret Rp14,25 M. '
  'Pool tunai dasar (Rp jt): listrik 380, air 25, pemeliharaan alat 300, bangunan 110, kebersihan 85, mutu 70, asuransi 90; tarif pool: listrik Rp120.000 per jam alat, '
  'air Rp50 per unit terjual, pemeliharaan alat Rp60.000 per jam alat. Porsi variabel: upah tidak langsung 10%, listrik 30%, air 40%, pemeliharaan alat 30%.')
w()
w('### Platform E10')
tb(['Butir', 'Januari', 'Februari', 'Maret'], [
    ['Pelanggan baru TV / streaming', *[f"{r0(P10[t][(TVP, TVC)]['baru'])} / {r0(P10[t][(STP, STC)]['baru'])}" for t in T]],
    ['Churn TV / streaming', *[f"{pc(g('L3.OPS69.CHURN_PCT_E10', t, o=TVP))} / {pc(g('L3.OPS69.CHURN_PCT_E10', t, o=STP))}" for t in T]],
    ['ARPU TV / streaming', *[f"{r0(P10[t][(TVP, TVC)]['arpu'])} / {r0(P10[t][(STP, STC)]['arpu'])}" for t in T]],
    ['Diskon TV / streaming', *[f"{pc(g('L3.OPS69.DISKON_PCT_E10', t, o=TVP, c=TVC))} / {pc(g('L3.OPS69.DISKON_PCT_E10', t, o=STP, c=STC))}" for t in T]],
    ['Harga dekoder USD × kurs 16.200 + Rp40.000', *[r0(DV[t][DEV]['harga']) for t in T]],
    ['Kapasitas segmen', *[r0(g('L2.E10.KAP_JARINGAN', t, w=SG[0])) for t in T]],
    ['Jam server TV / streaming', *[f"{r0(CO10[t]['js'][TVP])} / {r0(CO10[t]['js'][STP])}" for t in T]],
    ['Volume paket lisensi dipasok', *[n(g('L2.E10.VOL_DISTRIBUSI', t)) for t in T]]])
w('Porsi pelanggan baru ditagih 50%; prabayar TV 35% (cakupan 30 hari, kedaluwarsa 1% saldo), streaming 90% (cakupan 20 hari); hari belum ditagih TV 10; '
  'pemakaian film 0,25 per pelanggan TV × Rp30.000; kredit SLA streaming Rp5 per menit di atas 45 menit (Februari 180 menit); dekoder 1 per pelanggan baru TV, 40% dijual bundel '
  '(bayar Rp300.000, komitmen Rp1.690.000, SSP dekoder Rp850.000, SSP layanan TV Rp1.740.000), 60% dipasang (Rp620.000, umur 60 bulan); hari stok dekoder 45; '
  'aktivasi Rp150.000; komisi Rp120.000 (TV) dan Rp15.000 (streaming); umur pelanggan 48 dan 20 bulan; komisi perpanjangan 2% × Rp40.000 (TV); pungutan 0,5% pendapatan kotor kanal TV, '
  'disetor 30 hari; garansi 2% pendapatan dekoder, 15% saldo diselesaikan per bulan; provisi kontrak merugi Rp120 jt (Februari), dipakai Rp40 jt (Maret); '
  'transponder 85% TV, 15% streaming; tiket 0,06 × Rp35.000 (TV) dan 0,02 × Rp20.000 (streaming); beban kapasitas 1 dan 2,5 per pelanggan; jam tenaga layanan 2.200 dan 1.800; '
  'jam operasi 4.000; pool dasar (Rp jt): pusat data 420, keamanan 150, pemeliharaan 200, asuransi 60; tarif pusat data Rp9.000 per jam server, pemeliharaan Rp800 per pelanggan; '
  'porsi variabel pusat data 40%, pemeliharaan 30%, upah tidak langsung 10%; perangkat lunak siap pakai Rp3,6 M diamortisasi 36 bulan dari saldo.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Faktor THR / bonus', 'Utang THR awal'],
   [[k, r0(SD[T[0]][k]['hc']), r0(g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k)),
     f"{r0(g('L1.9.FAKTOR_THR', k=k))} / {r0(g('L1.9.FAKTOR_BONUS', k=k))}", r0(SD[T[0]][k]['thr_aw'])] for k in K])
w('THR dibayar Maret; bonus Desember. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 4, BPJS 12, akrual 6. '
  'Imbalan kerja Rp40 jt per bulan, pesangon Rp60 jt (Februari), pengukuran kembali Rp20 jt (Maret). Beban umum dasar per bulan (Rp jt): sewa kantor 45, listrik dan air 18, '
  'profesional 120, ATK 8, TI 60, komunikasi 25, perjalanan 30, izin 35, asuransi 12, bank 6; biaya bersama grup Rp300 jt × 25%. Promosi dasar Rp1,1 M / 0,9 M / 1,3 M. '
  'Provisi umum dibentuk Rp150 jt (Februari), dipakai Rp50 jt (Maret). Lain-lain Rp25 jt (Maret). Pendapatan bunga Rp15 jt per bulan.')
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Perolehan', 'Harga awal', 'Akum awal', 'Peristiwa'],
   [[a, TUJUAN[a], r0(g('L1.11.UMUR', a=a)), r0(g('L1.11.NILAI_SISA', a=a)), raw('L1.11.TGL', a=a) or '-', r0(s0('L1.11.HARGA', a=a)),
     r0(s0('L1.11.AKUM', a=a)),
     ('capex 1.800 jt Jan + 900 jt Feb, siap Maret' if raw('L1.11.BULAN_SIAP', a=a) else ('dijual Maret Rp700 jt' if raw('L1.11.BULAN_LEPAS', a=a) else '-'))]
    for a in A])
w(f"Sewa gedung studio mulai Februari 36 bulan, Rp90 jt di muka per bulan, diskonto 12%: nilai kini = {f(PV)}. Biaya dibayar di muka: saldo awal Rp150 jt ÷ 12 dan "
  "pembayaran Rp600 jt (Januari) ÷ 12. Kredit investasi Rp30 M, 9,5%, angsuran Rp500 jt; rekening koran plafon Rp15 M, 11%; kas minimum Rp4 M. PPN 11%, kena PPN 100% semua kanal, "
  "PPN masukan dapat dikreditkan 90%; PPh 22%, koreksi Rp40 jt per bulan, PPh 25 Rp900 jt per bulan, PPh 29 Rp900 jt (Maret); saldo pajak tangguhan 420 / 440 / 455 jt. "
  "DSO: agensi 60, mitra 45, TV 20, streaming 7; cadangan 2%, 1%, 3%, 0,5%; DPO bahan dan lain 30.")
w()

# ------------------------------------------------------------------ 3. langkah hitung
w('## 3. Langkah hitung per bulan')
w()
for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; v5 = V5[t]; m5 = MK5[t]; c5 = CO5[t]; c10 = CO10[t]; x = R[t]; r10 = P10[t]
    w(f'### {NB[t]} {t[:4]} (hari {D}, indeks inflasi {n(I, 9)}, indeks upah {n(IUPAH[t])})')
    w()
    w('**E5 kapasitas dan pendapatan (K-20..K-22, K-10..K-16)**')
    w(f"- Kapasitas detik = {r0(v5['sedia'][DT])} × {v5['hjual'][DT]} × 1 = {r0(v5['kap'][DT])}; paket = {r0(v5['sedia'][PK])} × {v5['hjual'][PK]} × 1/{v5['hjual'][PK]} = {r0(v5['kap'][PK])}.")
    w(f"- Terjual detik {r0(v5['jual_t'][DT])}, paket {r0(v5['jual_t'][PK])} (permintaan ≤ kapasitas). Ditagih paket = max({r0(v5['jual_t'][PK])}; 17) = {r0(v5['tagih'][(PK, ML)])}.")
    w(f"- Okupansi total = ({r0(v5['jual_t'][DT])} + {r0(v5['jual_t'][PK])}) ÷ ({r0(v5['kap'][DT])} + {r0(v5['kap'][PK])}) = {n(v5['okup'], 8)}; faktor serap = min(1; ÷ 0,7) = {n(v5['fs'], 8)}.")
    rd_ = v5['rev'][(DT, AG)]; rp_ = v5['rev'][(PK, ML)]
    w(f"- Detik: kotor {r0(v5['tagih'][(DT, AG)])} × {r0(rd_['tar'])} = {f(rd_['kot'])}; potongan 15% = {f(rd_['pot'])}; klaim 0,5% × ({f(rd_['kot'] - rd_['pot'])}) = {f(rd_['kl'])}; neto = **{f(rd_['neto'])}**.")
    w(f"- Paket: {r0(v5['tagih'][(PK, ML)])} × {r0(rp_['tar'])} = neto **{f(rp_['neto'])}**; penjualan internal = 25% × {f(rp_['neto'])} = **{f(x['internal'])}** = biaya pasokan E10 {n(g('L2.E10.VOL_DISTRIBUSI', t))} × 90.000.000.")
    w(f"- Di muka agensi: terima {f(m5['terima'][AG])}, diperhitungkan {f(m5['diakui'][AG])}, saldo {f(m5['muka0'][AG])} + {f(m5['terima'][AG])} − {f(m5['diakui'][AG])} = **{f(m5['muka'][AG])}**. "
      f"Uang jaminan saldo **{f(m5['dep'][AG])}**. Aset kontrak = {f(v5['neto_c'][AG])} × 6 ÷ {D} = **{f(m5['ak'][AG])}**.")
    w()
    w('**E5 hak, konsesi, bagi hasil, konten (K-25..K-28b)**')
    kh = KS[t][HAK]
    w(f"- Hak frekuensi: amortisasi = ({f(kh['hak0'])} + {f(kh['tambah'])}) ÷ {kh['sisa']} = **{f(kh['amort'])}**; saldo **{f(kh['hak'])}**.")
    w(f"- Liabilitas konsesi: {f(kh['liab0'])} + {f(kh['tambah'])} + akresi {f(kh['akresi'])} − bayar {f(kh['bayar'])} = **{f(kh['liab'])}**.")
    w(f"- Bagi hasil: dasar {f(v5['pend'])}; royalti 1,75% = **{f(KS[t][ROY]['bagi'])}**, pemilik hak 4% = **{f(KS[t][BGH]['bagi'])}** (setoran = saldo bulan lalu {f(KS[t][ROY]['setor'] + KS[t][BGH]['setor'])}).")
    for wj in WJ:
        k_ = KN[t][wj]
        tail = f"; penurunan = max(0; {f(k_['awal'] + k_['kap'] - k_['amort'])} − {f(F(k_['pulih']))}) = **{f(k_['turun'])}**" if k_['pulih'] not in (None, '') else ''
        w(f"- Konten {wj}: amortisasi = ({f(k_['awal'])} + {f(k_['kap'])}) × min(1; {r0(k_['tay'])} ÷ {k_['sisa']}) = **{f(k_['amort'])}**{tail}; saldo **{f(k_['akhir'])}**.")
    w()
    w('**E5 pool dan beban pokok (K-28..K-37)**')
    w(f"- Jam orang: detik {n(v5['jo'][DT])}, paket {n(v5['jo'][PK])}; jam alat: detik {n(v5['ja'][DT])}, paket {n(v5['ja'][PK])}. Energi langsung detik = {r0(v5['jual_t'][DT])} × 0,3 × 1.450 × indeks = **{f(c5['energi'])}**.")
    tb(['Pool E5', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke detik', 'Ke paket'],
       [[g_, f(c5['pool'][g_]), f(c5['var'][g_]), f(c5['tet'][g_]), f(c5['serap'][g_]), f(c5['alok'][DT][g_]), f(c5['alok'][PK][g_])] for g_ in G5])
    w(f"Bagian mengikuti kegiatan: listrik {f(c5['gerak'][G5[3]])}, air {f(c5['gerak'][G5[4]])}, pemeliharaan alat {f(c5['gerak'][G5[5]])}; ke detik {f(c5['ovh_gerak'][DT])}, ke paket {f(c5['ovh_gerak'][PK])}. "
      f"Beban menganggur E5 = **{f(c5['idle'])}**. Upah langsung = SDM LANGSUNG {f(SD[t]['LANGSUNG']['tot'])} × 60% menurut jam orang: detik {f(c5['upah'][DT])}, paket {f(c5['upah'][PK])}.")
    w(f"- Overhead tipe: detik **{f(c5['ovh'][DT])}**, paket **{f(c5['ovh'][PK])}**. Beban pokok tipe: detik {f(c5['upah'][DT])} + {f(c5['en_t'][DT])} + {f(c5['ovh'][DT])} = **{f(c5['hpp_t'][DT])}**; paket **{f(c5['hpp_t'][PK])}**.")
    w(f"- Beban pokok E5 = {f(sum(c5['hpp_t'].values()))} + menganggur {f(c5['idle'])} + amortisasi hak {f(c5['amort_hak'])} + bagi hasil {f(c5['bagi'])} + konten {f(c5['amort_kon'])} + penurunan {f(c5['turun_kon'])} = **{f(c5['hpp'])}**.")
    w()
    w('**E10 pelanggan dan pendapatan (K-211..K-224)**')
    for (o, c) in [(TVP, TVC), (STP, STC)]:
        y = r10[(o, c)]
        w(f"- {o}: berhenti {n(y['pel0'])} × churn = {n(y['henti'])}; akhir {n(y['pel'])}; ditagih {n(y['pel0'])} − {n(y['henti'])} + {n(y['baru'])} × 0,5 = **{n(y['tagih_pel'])}**. "
          f"Tetap {f(y['tetap'])}; pemakaian {f(y['pakai'])}; diskon {f(y['diskon'])}; SLA {f(y['sla'])}; realisasi bundel {f(y['realisasi'])}; berulang **{f(y['berulang'])}**.")
        w(f"  Perangkat {f(y['pdpt_dev'])} ({n(y['dev_serah'])} dekoder × {f(y['alok'][DEV])}); aktivasi {f(y['pdpt_akt'])}; kedaluwarsa {f(y['kedal'])}; neto **{f(y['neto'])}**. "
          f"Prabayar: diakui {f(y['diakui'])}, target {f(y['target'])}, kas diterima **{f(y['kas_muka'])}**, saldo **{f(y['pm'])}**. "
          f"Pascabayar {f(y['pasca'])}; belum ditagih **{f(y['bt'])}**; tagihan terbit = {f(y['neto'])} − {f(y['diakui'])} − {f(y['kedal'])} − ({f(y['bt'] - y['bt0'])}) + ({f(y['aktv'] - y['aktv0'])}) − ({f(y['bund'] - y['bund0'])}) = **{f(y['tagih'])}**.")
        w(f"  Aset bundel **{f(y['bund'])}**; aktivasi ditangguhkan **{f(y['aktv'])}**; komisi dikapitalisasi {f(y['kom_kap'])}, amortisasi {f(y['kom_amort'])}, aset **{f(y['akom'])}**; perpanjangan {f(y['kom_perp'])}; pungutan **{f(y['pungut'])}**.")
    w(f"- Utang pungutan = {f(UP10[t]['pungut'])} × 30 ÷ {D} = **{f(UP10[t]['akhir'])}**. Garansi: beban {f(GR[t]['beban'])}, klaim {f(GR[t]['klaim'])}, saldo **{f(GR[t]['g'])}**; provisi kontrak merugi {f(GR[t]['r'])}.")
    d = DV[t][DEV]
    w(f"- Dekoder: kebutuhan {n(d['butuh'])}, dijual {n(d['jual'])}, dipasang {n(d['pasang'])}; target = {n(d['jual_n'])} × 45 ÷ {D} = {n(d['target'])}; beli = {n(d['jual'])} + {n(d['target'])} − {n(d['stok0'])} = {n(d['beli'])} × {r0(d['harga'])} = {f(d['beli_rp'])}; "
      f"rata-rata ({f(d['srp0'])} + {f(d['beli_rp'])}) ÷ ({n(d['stok0'])} + {n(d['beli'])}) = {f(d['avg'])}; beban pokok **{f(d['hpp'])}**; persediaan **{f(d['srp'])}**. "
      f"Pengadaan dipasang {f(d['pengadaan'])}; penyusutan {f(d['nb0'])} ÷ 60 = {f(d['peny'])}; nilai buku **{f(d['nb'])}**.")
    w()
    w('**E10 biaya, pool, beban pokok (K-229..K-237)**')
    w(f"- Sewa transponder: TV {f(c10['pakai'][TVP])}, streaming {f(c10['pakai'][STP])}; dukungan TV {f(c10['dukung'][TVP])}, streaming {f(c10['dukung'][STP])}. "
      f"Beban segmen {n(c10['beban_seg'][SG[0]])} ÷ {r0(g('L2.E10.KAP_JARINGAN', t, w=SG[0]))} = {n(c10['util_max'], 8)}; faktor serap = min(1; ÷ 0,8) = **{n(c10['fs'], 8)}**.")
    tb(['Pool E10', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke TV', 'Ke streaming'],
       [[g_, f(c10['pool'][g_]), f(c10['var'][g_]), f(c10['tet'][g_]), f(c10['serap'][g_]), f(c10['alok'][TVP][g_]), f(c10['alok'][STP][g_])] for g_ in G10])
    w(f"Bagian mengikuti kegiatan: pusat data {f(c10['gerak'][G10[4]])}, pemeliharaan {f(c10['gerak'][G10[6]])}; ke TV {f(c10['ovh_gerak'][TVP])}, ke streaming {f(c10['ovh_gerak'][STP])}. "
      f"Overhead TV **{f(c10['ovh'][TVP])}**, streaming **{f(c10['ovh'][STP])}**; menganggur E10 **{f(c10['idle'])}**.")
    w(f"- Beban pokok langsung: TV **{f(c10['hpp_o'][TVP])}**, streaming **{f(c10['hpp_o'][STP])}**. Beban pokok E10 = {f(sum(c10['hpp_o'].values()))} + dekoder {f(c10['hpp_dev'])} + pasokan {f(c10['pasok'])} "
      f"+ amortisasi PL {f(PLS[t]['amort'])} + penyusutan dekoder {f(c10['peny_dev'])} + menganggur {f(c10['idle'])} + kontrak merugi {f(GR[t]['tambah'])} = **{f(c10['hpp'])}**.")
    w()
    w('**Laba rugi (K-100, K-242)**')
    w(f"- Pendapatan bersih = E5 {f(sum(x['neto5'].values()))} + E10 {f(sum(x['neto10'].values()))} − internal {f(x['internal'])} = **{f(x['pend'])}**.")
    w(f"- Beban pokok = {f(c5['hpp'])} + {f(c10['hpp'])} − {f(x['internal'])} = **{f(x['hpp'])}**; laba kotor **{f(x['pend'] - x['hpp'])}**.")
    w(f"- Beban penjualan = promosi {f(x['promosi'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} + penyusutan JUAL {f(x['peny_jual'])} + kerugian piutang {f(x['bck'])} + penjualan khusus {f(x['jual_khusus'])} "
      f"+ amortisasi komisi {f(x['kom_amort'])} + komisi perpanjangan {f(x['kom_perp'])} = **{f(x['bj'])}**.")
    w(f"- Beban umum = beban tunai {f(x['ga_tot'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + penyusutan UMUM {f(x['peny_umum'])} + imbalan {f(x['imbal'])} + amortisasi dibayar di muka {f(PP[t]['amort'])} "
      f"+ biaya bersama {f(x['bersama'])} = **{f(x['bu'])}**.")
    w(f"- Lain-lain = laba pelepasan {f(x['laba_lepas'])} + input {f(x['lain_in'])} + jaminan dipotong {f(x['dep_potong'])} − provisi {f(x['prov_beban'])} = **{f(x['lain'])}**. Laba usaha **{f(x['ebit'])}**.")
    w(f"- Penyusutan total = register {f(x['peny_reg'])} + hak guna {f(LS[t]['peny'])} + hak frekuensi {f(c5['amort_hak'])} + PL {f(PLS[t]['amort'])} + dekoder {f(c10['peny_dev'])} = **{f(x['peny_tot'])}**; EBITDA **{f(x['ebitda'])}**.")
    w(f"- Keuangan = bunga KI {f(x['bunga_ki'])} + RK {f(x['bunga_rk'])} + sewa {f(LS[t]['bunga'])} + akresi {f(x['akresi'])} − bunga {f(x['pdpt_bunga'])} = **{f(x['keu'])}**; laba sebelum pajak **{f(x['lsp'])}**.")
    w(f"- PPh tahun berjalan = ({f(x['lsp_ytd'])} + {f(x['kor_ytd'])}) × 22% = {f(x['pph_ytd'])}; beban bulan ini **{f(x['pph'])}**; tangguhan {f(x['dta0'])} − {f(x['dta'])} = {f(x['b_tangguh'])}; "
      f"laba bersih **{f(x['lb'])}**; OCI {f(x['oci'])}.")
    w()
    w('**Pajak dan modal kerja (K-80..K-96)**')
    w(f"- Dasar PPN keluaran per kanal: " + '; '.join(f"{c} {f(x['dppn'][c])}" for c in C) + f"; PPN keluaran **{f(x['ppn_k'])}**.")
    w(f"- PPN masukan = (pembelian dekoder {f(x['beli_net'])} + non-bahan {f(x['dasar_lain'])} + capex {f(x['capex'])} + konten dan dekoder dipasang {f(x['dasar_eng'])}) × 11% × 90% = **{f(x['ppn_m'])}**; "
      f"setoran {f(x['setor'])}; saldo PPN {f(x['ppn_awal'])} + {f(x['ppn_k'])} − {f(x['ppn_m'])} − {f(x['setor'])} = **{f(x['ppn_akhir'])}**. Utang PPh {f(x['pph_awal'])} + {f(x['pph'])} − {f(x['pph25'])} − {f(x['pph29'])} = **{f(x['pph_akhir'])}**.")
    w(f"- Piutang (dasar × 1,11 × DSO ÷ {D}): " + '; '.join(f"{c} {f(x['dtag'][c])} → {f(x['piut'][c])}" for c in C) + '.')
    w(f"- Utang bahan {f(x['ub'])}; utang lain {f(x['ul'])}; akrual = ({f(x['ga_tot'])} + {f(x['ovh_tunai'])}) × 6 ÷ {D} = {f(x['akr'])}; utang gaji {f(x['ug'])}; BPJS {f(x['ubp'])}; THR {f(x['thr'])}; imbalan {f(x['imb'])}; provisi {f(x['prov'])}.")
    e = x['e']
    w(f"- Aset modal kerja = piutang − cadangan {f(sum(x['piut'].values()) - sum(x['ckpn'].values()))} + persediaan {f(e['pers'])} + aset operasi E5 {f(e['a5'])} + E10 {f(e['a10'])} + dibayar di muka {f(x['prepaid'])} = **{f(x['mka'])}**.")
    w(f"- Liabilitas modal kerja = lapis umum {f(x['mkl'] - e['l5'] - e['l10'])} + liabilitas operasi E5 {f(e['l5'])} + E10 {f(e['l10'])} = **{f(x['mkl'])}**.")
    w()
    w('**Arus kas dan neraca (K-102, K-103)**')
    w(f"- Operasi = {f(x['lb'])} + {f(x['peny_tot'])} + {f(x['b_tangguh'])} − {f(x['laba_lepas'])} − ({f(x['mka'])} − {f(x['mka0'])}) + ({f(x['mkl'])} − {f(x['mkl0'])}) − {f(x['ukur'])} = **{f(x['op'])}**.")
    w(f"- Investasi = {f(x['hasil'])} − capex {f(x['capex'])} − hak {f(x['tambah_hak'])} − dekoder dipasang {f(x['pengadaan'])} = **{f(x['inv'])}**. Pendanaan = −{f(x['angs'])} − pokok sewa {f(LS[t]['pokok'])} − dividen {f(x['dividen'])} = **{f(x['fin'])}** (rekening koran {f(x['rv'])}).")
    w(f"- Kas = {f(x['kas0'])} + {f(x['op'] + x['inv'] + x['fin'])} = **{f(x['kas'])}** (silang metode langsung: {f(x['kas_langsung'])}).")
    w(f"- Aset **{f(x['aset'])}** = liabilitas **{f(x['liab'])}** + ekuitas **{f(x['ek'])}** (saldo laba {f(x['sl'])}).")
    w()

w('## 4. Ringkasan kunci (dibulatkan)')
w()
rows = []
for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')):
    if not r_['pos'].startswith('AKUN:'): rows.append(r_)
pos_ids = list(dict.fromkeys(r_['pos'] for r_ in rows))
val = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in rows}
tb(['Pos', *T], [[p, *[r0(val[(p, t)]) for t in T]] for p in pos_ids])
w('Baris `AKUN:` dan `kunci_rinci.csv` dibangkitkan dari skrip yang sama (`tulis.py`).')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
