# Membangkitkan KUNCI.md OPS-78 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops78/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])

out = []
def L(s=''): out.append(s)
def f0(x): return fmt(x, 0)
def f2(x): return fmt(x, 2)
def f4(x): return fmt(x, 4)
def f6(x): return fmt(x, 6)
def pct(x): return fmt(F(x) * 100, 2) + '%'
BLN = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}

L('# KUNCI OPS-78: utilitas gas dan air terpadu, instalasi (E3) dan jaringan ritel (E10) (REKAAN)')
L()
L('Dihitung tangan dari `KEBIJAKAN.md` OPS-78, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, '
  '`AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola lapis umum dari PRD-01. '
  'Tidak ada rumus registry, skrip mesin, berkas `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.')
L()
L('Rupiah ditampilkan dengan pemisah ribuan titik dan desimal koma; hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` '
  'yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_ops78/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. '
  'Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.')
L()
L('## 1. Cerita bisnis')
L()
L('Satu entitas utilitas rekaan mengelola dua usaha. **Instalasi (E3)** menerima gas dari pemasok (harga USD, refaksi 0,5%) dan air baku '
  '(dikenai retribusi pengambilan per m3), mengolahnya lewat empat tahap (penerimaan, pengolahan, transmisi, terminal), lalu menyerahkan '
  'seluruh gas dan air olahan ke jaringan ritel sendiri dengan harga sama dengan biaya. Instalasi juga menjual jasa transmisi gas (per volume '
  'dan kapasitas dipesan) dan jasa terminal (sewa tangki dan lewat terminal) ke pihak ketiga, kena PPN penuh. Pekerja terminal dibayar per jam; '
  'tahap lain bergaji bulanan. Instalasi mengelola pipa intake (aset kelolaan) dan provisi pembongkaran pipa. '
  '**Jaringan ritel (E10)** melayani empat golongan pelanggan: rumah tangga gas dan komersial-industri gas (kanal ritel gas), rumah tangga air '
  'dan niaga-industri air (kanal ritel air), dengan abonemen bulanan dan tarif blok progresif. Rumah tangga air sebagian prabayar (25%) dan '
  'menerima kompensasi tarif dari pemerintah per m3. Setiap sambungan baru memakai satu meter (milik perusahaan) dan satu pipa sambung '
  '(40% dibeli pelanggan dalam bundel kontrak). Gas dan air ritel tidak kena PPN; iuran badan pengatur 0,3% atas pendapatan kotor ritel gas.')
L()
L('Horizon Januari sampai Maret 2027, semua BP. Volume transmisi turun tajam di Februari sehingga utilisasi penentu instalasi jatuh di bawah '
  'kapasitas normal dan timbul beban kapasitas menganggur E3 di Februari. Kapasitas jaringan diperbesar di Maret sehingga utilisasi jaringan '
  'turun dan timbul beban kapasitas menganggur E10 di Maret. Upah naik 4% di Februari. Perluasan jaringan pipa dibangun Januari dan Februari, '
  'siap pakai Maret. Tangki terminal disewa mulai Februari. Kendaraan dijual Maret. THR dibayar Maret, bersama PPh 29 dan dividen.')
L()

# ---------------------------------------------------------------- masukan
L('## 2. Angka masukan dalam bahasa biasa')
L()
L('### Kalender dan indeks (K-05, K-07)')
L('| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |')
L('|---|---|---|---|---|---|---|---|')
for t in T:
    L(f"| {t} | {DAYS[t]} | {f0(val('L1.1.HARI_LIBUR','',t))} | {f0(HK[t])} | {pct(val('L1.1.INFLASI','',t))} | {f6(IINF[t])} | "
      f"{pct(val('L1.1.NAIK_UPAH','',t))} | {f4(IUPAH[t])} |")
L('Semua input skenario (L1.17) kosong. Kurs Rp ' + f0(KURS[T[0]]) + ' per USD.')
L()
L('### E3: volume, harga, potongan (K-10..K-14)')
L('| Produk | Kanal | Volume Jan / Feb / Mar (m3) | Harga | Potongan / klaim / retur |')
L('|---|---|---|---|---|')
for p in P:
    c = KANAL_P[p]
    h = 'harga transfer = biaya rata-rata per unit (K-16)' if p in (GAS, AIR) else f0(E3[T[0]]['rev'][(p, c)]['h']) + ' per m3'
    L(f"| {p} | {c} | {' / '.join(f0(VJ[t][p]) for t in T)} | {h} | "
      f"{pct(val('L3.OPS78.DISKON_PCT_E3', ix(p=p, c=c)))} / {pct(val('L3.OPS78.KLAIM_PCT_E3', ix(p=p, c=c)))} / {pct(val('L3.OPS78.RETUR_PCT_E3', ix(p=p, c=c)))} |")
L()
L('### E3: tahap, rute, rendemen, jam per unit (K-20..K-22)')
L('| Tahap | Lini | Shift | Jam/shift | Henti | Basis upah | Shift cadangan |')
L('|---|---|---|---|---|---|---|')
for s in S:
    L(f"| {s} | {f0(val('L3.OPS78.LINI_E3', ix(s=s)))} | {f0(val('L3.OPS78.SHIFT_E3', ix(s=s)))} | {f0(val('L3.OPS78.JAM_SHIFT_E3', ix(s=s)))} | "
      f"{pct(val('L3.OPS78.HENTI_PCT_E3', ix(s=s)))} | {BASIS[s]} | {f0(val('L2.E3.SHIFT_CADANGAN', ix(s=s)))} |")
L()
L('| Produk | Tahap dilalui (rendemen efektif) | Jam mesin per unit masuk | Jam orang per unit masuk |')
L('|---|---|---|---|')
for p in P:
    lw = ', '.join(f"{s} ({fmt(rend(p, s), 3)})" for s in S if lewat(p, s)) or 'tidak ada (tanpa arus fisik)'
    jm = ', '.join(f"{s} {fmt(val('L3.OPS78.JAM_MESIN_UNIT_E3', ix(p=p, s=s)), 6)}" for s in S if val('L3.OPS78.JAM_MESIN_UNIT_E3', ix(p=p, s=s)))
    jo = ', '.join(f"{s} {fmt(val('L3.OPS78.JAM_ORANG_UNIT_E3', ix(p=p, s=s)), 6)}" for s in S if val('L3.OPS78.JAM_ORANG_UNIT_E3', ix(p=p, s=s)))
    L(f"| {p} | {lw} | {jm or '-'} | {jo or '-'} |")
L('Utilisasi kapasitas normal E3 ' + pct(val('L3.OPS78.KAP_NORMAL_E3')) + '; tarif jam harian Rp ' + f0(val('L1.9.TARIF_JAM_HARIAN')) +
  ' (harga Desember 2026); biaya per shift tambahan terminal Rp ' + f0(val('L2.E3.BIAYA_SHIFT_DASAR', ix(s='terminal'))) + '.')
L()
L('### E3: bahan, energi, persediaan (K-23..K-28)')
L('- Gas dari pemasok: 1 m3 per m3 input gas; harga USD 0,24 × kurs ÷ (1 − 0,5% refaksi) = Rp ' + f6(BH[T[0]]['gas dari pemasok']['h']) + ' per m3; tidak disimpan.')
L('- Air baku: 1 m3 per m3 input air × (1 − 3% proses ulang air); Rp 150 per m3; retribusi Rp ' + f0(val('L3.OPS78.TARIF_RETRIBUSI')) +
  ' per m3 dipakai, disetor 30 hari kemudian.')
L('- Bahan kimia olah: 0,032 kg per m3 input air × (1 − 3%) + 0,0004 kg per m3 gas jadi, lalu × (1 + 2% selisih pemakaian); Rp 9.500 per kg; '
  'hari stok 20. Stok awal 70.000 kg senilai Rp 665.000.000.')
L('- Material pipa dan meter: tidak dipakai; stok 900 unit senilai Rp 378.000.000 tetap.')
L('- Energi proses per m3 masuk tahap (listrik Rp 1.450/kWh, bahan bakar kompresor Rp 12.500/satuan, × indeks inflasi): '
  + '; '.join(f"{p} {s} {j} {fmt(val('L3.OPS78.ENERGI_UNIT_E3', ix(p=p, s=s, j=j)), 4)}" for p in P for s in S for j in J if val('L3.OPS78.ENERGI_UNIT_E3', ix(p=p, s=s, j=j))) + '.')
L('- Hari stok barang jadi 0 semua produk; hari barang dalam proses gas 0,2 dan air 0,5. Saldo WIP awal gas Rp 85.000.000, air Rp 95.000.000.')
L()
L('### E3: pool overhead (K-29..K-32)')
L('| No | Pool | Dasar per bulan (Des 2026) | Tarif per jam mesin | Porsi variabel | Basis |')
L('|---|---|---|---|---|---|')
BAS3 = {G3[0]: 'jam orang', G3[1]: 'jam orang', G3[2]: 'jam mesin', 'listrik instalasi': 'jam mesin', 'air instalasi': 'jam mesin',
        'pemeliharaan mesin instalasi': 'jam mesin', 'pemeliharaan bangunan instalasi': 'luas', 'rumah tangga instalasi': 'jam orang',
        'mutu dan laboratorium': 'volume produksi', 'asuransi instalasi': 'jam mesin'}
TR3 = {'listrik instalasi': 'L2.E3.POOL_LISTRIK_TARIF', 'air instalasi': 'L2.E3.POOL_AIR_TARIF', 'pemeliharaan mesin instalasi': 'L2.E3.POOL_PEML_MESIN_TARIF'}
for n, g in enumerate(G3, 1):
    d = {G3[0]: 'SDM TIDAK_LANGSUNG × 55%', G3[1]: 'SDM STAF_PABRIK × 55%', G3[2]: 'penyusutan PABRIK × 55%'}.get(g) or f0(val(f'L3.OPS78.{POOL3_ID[g]}_DASAR_E3'))
    L(f"| {n} | {g} | {d} | {f0(val(TR3[g])) if g in TR3 else '-'} | {pct(val('L3.OPS78.POOL_VAR_PCT_E3', ix(g=g)))} | {BAS3[g]} |")
L('Luas per produk (m2): ' + ', '.join(f"{p} {f0(val('L3.OPS78.LUAS_PRODUK_E3', ix(p=p)))}" for p in P) + '.')
L()
L('### E3: aset kelolaan, provisi pembongkaran (K-17a)')
L('Saldo aset kelolaan awal Rp 36.000.000.000; pengeluaran Februari Rp 2.500.000.000; deplesi Rp 150.000.000 per bulan. Provisi awal Rp 6.000.000.000; '
  'penambahan Februari Rp 400.000.000; akresi Rp 45.000.000 per bulan; realisasi Maret Rp 300.000.000. Utang retribusi awal Rp 380.000.000.')
L()
L('### E10: pelanggan dan tarif (K-210..K-216)')
L('| Golongan | Kanal | Pelanggan awal | Baru Jan / Feb / Mar | Berhenti / bulan | Abonemen | Pemakaian m3/pel Jan / Feb / Mar | Blok (batas, tarif) | Umur pel (bln) |')
L('|---|---|---|---|---|---|---|---|---|')
for (o, c) in OC:
    bl = '; '.join(f"{tb} {f0(val('L3.OPS78.BATAS_BAWAH_E10', ix(o=o, t=tb)))}–{f0(val('L3.OPS78.BATAS_ATAS_E10', ix(o=o, t=tb))) if ada('L3.OPS78.BATAS_ATAS_E10', ix(o=o, t=tb)) else '∞'} @ {f0(val('L3.OPS78.TARIF_JENJANG_E10', ix(o=o, t=tb)))}" for tb in TB_)
    L(f"| {o} | {c} | {f0(sa('L2.E10.PEL_AKHIR', ix(o=o, c=c)))} | {' / '.join(f0(oc_val('L3.OPS78.PEL_BARU_E10', o, c, t)) for t in T)} | "
      f"{pct(val('L3.OPS78.CHURN_PCT_E10', ix(o=o)))} | {' / '.join(f0(oc_val('L3.OPS78.ARPU_E10', o, c, t)) for t in T)} | "
      f"{' / '.join(fmt(oc_val('L3.OPS78.VOL_PEL_E10', o, c, t), 1) for t in T)} | {bl} | {f0(val('L3.OPS78.UMUR_PELANGGAN_E10', ix(o=o)))} |")
L('Pelanggan baru ditagih setengah bulan (porsi 0,5). Diskon 1,5% hanya komersial-industri gas; kredit SLA komersial-industri gas Februari: '
  '(300 − 120) menit × Rp 1.500 per pelanggan. Kompensasi rumah tangga air Rp 450 per m3. Prabayar rumah tangga air 25%, hari cakupan 20, kedaluwarsa 0,2% '
  'per bulan, saldo awal Rp 380.000.000. Hari belum ditagih 15 untuk semua golongan.')
L()
L('| Golongan | Biaya sambung | Komisi sambungan | Pipa ditagih | Harga berdiri sendiri layanan | Imbalan komitmen | Tiket/pel × biaya | Garansi |')
L('|---|---|---|---|---|---|---|---|')
for (o, c) in OC:
    L(f"| {o} | {f0(oc_val('L3.OPS78.BIAYA_AKTIVASI_E10', o, c))} | {f0(oc_val('L2.E10.KOMISI_UNIT', o, c))} | "
      f"{f0(val('L2.E10.BAYAR_PERANGKAT', ix(o=o, v='pipa sambung pelanggan')))} | {f0(val('L2.E10.SSP_BERULANG', ix(o=o)))} | "
      f"{f0(val('L2.E10.KOMITMEN_KONTRAK', ix(o=o)))} | {fmt(val('L2.E10.TIKET_PER_PEL', ix(o=o)), 2)} × {f0(val('L2.E10.BIAYA_TIKET', ix(o=o)))} | "
      f"{pct(val('L2.E10.GARANSI_PCT', ix(o=o)))} |")
L('Harga berdiri sendiri: meter Rp 950.000, pipa sambung Rp 1.700.000. Meter dibeli USD 42 × kurs = Rp ' + f0(INV10[T[0]]['meter pelanggan']['h']) +
  ' (hari stok 30), pipa sambung Rp 380.000 / 380.000 / 395.000 (hari stok 45). Biaya pasang meter Rp 950.000 dan pipa Rp 1.650.000; sisa umur 120 dan 240 bulan. '
  'Biaya per pemakaian: pemeliharaan jaringan Rp 95 per m3 (m3 per pelanggan = pemakaian golongan), baca meter Rp 4.500 per pelanggan.')
L()
L('### E10: kapasitas dan pool (K-230..K-235)')
L('Kapasitas jaringan gas 3.500.000 / 3.500.000 / 4.400.000 dan air 2.900.000 / 2.900.000 / 3.600.000 satuan beban; beban per pelanggan = muatan '
  'golongan (15, 4.000, 18, 60). Utilisasi normal ' + pct(val('L3.OPS78.KAP_NORMAL_E10')) + '.')
L('| No | Pool | Isi | Tarif | Porsi variabel | Basis |')
L('|---|---|---|---|---|---|')
BAS10 = {G10[0]: 'jam tenaga layanan', G10[1]: 'jam tenaga layanan', G10[2]: 'jam tenaga layanan', G10[3]: 'jam sistem',
         'pusat data tagihan': 'jam sistem', 'keamanan jaringan': 'jam tenaga layanan', 'pemeliharaan jaringan distribusi umum': 'pelanggan ditagih',
         'asuransi jaringan': 'jam sistem'}
ISI10 = {G10[0]: 'SDM LANGSUNG × 45%', G10[1]: 'SDM TIDAK_LANGSUNG × 45%', G10[2]: 'SDM STAF_PABRIK × 45%', G10[3]: 'penyusutan PABRIK × 45%'}
TR10 = {'pusat data tagihan': '25.000 per jam sistem', 'pemeliharaan jaringan distribusi umum': '900 per pelanggan ditagih'}
for n, g in enumerate(G10, 1):
    L(f"| {n} | {g} | {ISI10.get(g) or f0(val(POOL10_DASAR[g]))} | {TR10.get(g, '-')} | {pct(val('L3.OPS78.POOL_VAR_PCT_E10', ix(g=g)))} | {BAS10[g]} |")
L('Jam tenaga layanan per golongan: ' + ', '.join(f"{o} {f0(val('L3.OPS78.JAM_ORANG_PLAN_E10', ix(o=o)))}" for o in O_) +
  '; jam sistem: ' + ', '.join(f"{o} {f0(val('L3.OPS78.JAM_MESIN_PLAN_E10', ix(o=o)))}" for o in O_) + '. Jam operasi layanan 17.500.')
L()
L('### Lapis umum')
L('- SDM: ' + '; '.join(f"{k} {f0(val('L1.9.HC_DASAR', ix(k=k)))} orang, gaji {f0(val('L1.9.GAJI_POKOK', ix(k=k)))} + tunjangan {f0(val('L1.9.TUNJANGAN', ix(k=k)))}, lembur {pct(val('L1.9.LEMBUR_PCT', ix(k=k)))}, bonus × {f0(val('L1.9.FAKTOR_BONUS', ix(k=k)))}" for k in K) +
  '. THR faktor 1 dibayar Maret; bonus Desember. BPJS: kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 juta). '
  'Hari gaji belum dibayar 4, hari BPJS 12. Imbalan kerja Rp 55 juta per bulan, pesangon Februari Rp 80 juta, pengukuran kembali Maret Rp 30 juta (rugi).')
L('- Porsi biaya bersama E3 55%, E10 45%.')
L('- Beban umum dasar per bulan (× indeks inflasi): sewa kantor 60 juta, listrik kantor 25 juta, telepon 30 juta, ATK 10 juta, perjalanan 40 juta, '
  'profesional 150 juta, perizinan 75 juta, asuransi 20 juta, TI 90 juta, bank 8 juta. Alokasi biaya bersama entitas 350 juta × 25%. Promosi dasar 300 / 250 / 350 juta.')
L('- Aset register: instalasi (PABRIK, 240 bln, sisa 12 miliar), pipa transmisi (PABRIK, 360 bln, sisa 20 miliar), perluasan jaringan (PABRIK, belanja '
  'Jan 6 miliar dan Feb 4 miliar, siap Maret, 360 bln, sisa 1 miliar), kendaraan (JUAL, 96 bln, sisa 300 juta, dijual Maret Rp 1,5 miliar), peralatan kantor (UMUM, 48 bln).')
L('- Sewa tangki terminal (PABRIK): mulai Februari, 60 bulan, Rp 250 juta per bulan di muka, diskonto 12% setahun. Nilai kini = ' + f2(PV) + '.')
L('- Biaya dibayar di muka: saldo awal 400 juta ÷ 12; pembayaran Januari 1,8 miliar ÷ 12.')
L('- Kredit investasi 180 miliar, bunga 9,5%, angsuran 2 miliar per bulan. Rekening koran plafon 30 miliar, bunga 11%, kas minimum 10 miliar.')
L('- PPN 11%, porsi masukan dapat dikreditkan 20%; kanal ritel tidak kena PPN, kanal transmisi dan terminal kena penuh. PPh 22%, koreksi fiskal 120 juta per bulan, '
  'PPh 25 1,9 miliar per bulan, PPh 29 Maret 3 miliar. Pajak tangguhan saldo 1,30 / 1,34 / 1,38 miliar (awal 1,25 miliar). Dividen Maret 15 miliar.')
L('- Hari piutang ritel gas 25, ritel air 30, jasa pihak ketiga 30; cadangan 1,5% / 3% / 0,5% / 0,5%. Hari utang bahan dan utang lain 30; hari akrual 6.')
L('- Provisi umum: beban Februari 200 juta, pemakaian Maret 60 juta. Lain-lain Maret +30 juta. Pendapatan bunga 40 juta per bulan.')
L()
L('### Saldo pembuka 31 Des 2026')
L('Neraca pembuka dari `saldo_awal.csv` (selaras dengan `tb_awal.csv`, jumlah nol): jumlah aset ' + f2(OPEN['aset']) + ' = liabilitas ' + f2(OPEN['liab']) +
  ' + ekuitas ' + f2(OPEN['ek']) + '. Aset modal kerja ' + f2(OPEN['mka']) + '; liabilitas modal kerja ' + f2(OPEN['mkl']) + '.')
L()

# ---------------------------------------------------------------- per bulan
for n, t in enumerate(T, 3):
    i = ti(t); D = DAYS[t]; I = IINF[t]; cap = CAP[t]; c3 = CO[t]['_']; e = E10[t]; x = R[t]; k17 = K17[t]; e3 = E3[t]
    L(f'## {n}. Hitungan tangan {BLN[t]} 2027 ({t}, {D} hari, {f0(HK[t])} hari kerja)')
    L()
    L(f'### {n}.1 E3 volume produksi dan unit masuk (K-23, K-21)')
    L('Hari stok barang jadi 0, jadi volume produksi = volume jual.')
    L('| Produk | Produksi | Input produksi (tahap pertama) | Unit masuk penerimaan / pengolahan / transmisi / terminal |')
    L('|---|---|---|---|')
    for p in P:
        r = PR[t][p]
        L(f"| {p} | {f2(r['prod'])} | {f2(r['input'])} | {' / '.join(f2(r['uin'][s]) for s in S)} |")
    r = PR[t][GAS]
    L(f"Contoh gas: input = {f0(r['prod'])} ÷ ({fmt(rend(GAS,'penerimaan'),3)} × {fmt(rend(GAS,'pengolahan'),3)} × {fmt(rend(GAS,'transmisi'),3)}) = {f2(r['input'])}.")
    L()
    L(f'### {n}.2 E3 jam, utilisasi, faktor serap (K-20, K-22, K-22a, K-31)')
    L('| Tahap | Jam tersedia (shift dasar) | Jam mesin | Jam orang | Utilisasi | Kekurangan | Shift tambahan |')
    L('|---|---|---|---|---|---|---|')
    for s in S:
        L(f"| {s} | {f2(cap['avail'][s])} | {f4(cap['jm_s'][s])} | {f4(cap['jo_s'][s])} | {f6(cap['util'][s])} | {f2(cap['kurang'][s])} | {cap['shift'][s]} |")
    L(f"Utilisasi penentu = {f6(cap['umax'])} ({cap['penentu']}); faktor serap = min(1; {f6(cap['umax'])} ÷ 0,8) = **{f6(cap['fs'])}**. "
      f"Jam mesin semua produk {f4(cap['jm_tot'])}; jam orang semua produk {f4(cap['jo_tot'])}.")
    L()
    L(f'### {n}.3 E3 bahan (K-24..K-27) dan retribusi (K-17b)')
    L('| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir Rp |')
    L('|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        h = BH[t][m]
        L(f"| {m} | {f2(h['sq'])} | {f4(h['use'])} | {f4(h['target'])} | {f4(h['beli'])} | {f4(h['h'])} | {f2(h['beli_rp'])} | {f6(h['avg'])} | {f2(h['use_rp'])} | {f2(h['ev'])} |")
    L(f"Retribusi = air baku {f4(k17['air_baku'])} × 110 = **{f2(k17['retr'])}**; utang retribusi = {f2(k17['retr'])} × 30 ÷ {D} = {f2(k17['ut1'])}.")
    L()
    L(f'### {n}.4 SDM (K-51..K-58), indeks upah {f4(IUPAH[t])}')
    L('| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |')
    L('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        d = SD[t][k]
        L(f"| {k} | {f2(d['dasar'])} | {f2(d['gaji'])} | {f2(d['upah'])} | {f2(d['thr'])} | {f2(d['bon'])} | {f2(d['bpjs'])} | {f2(d['tot'])} | {f2(d['ug'])} | {f2(d['ub'])} | {f2(d['thr_bayar'])} |")
    d = SD[t]['LANGSUNG']
    L(f"Upah harian = jam orang terminal {f4(cap['jo_s']['terminal'])} × 28.000 × {f4(IUPAH[t])} = {f2(d['harian'])}; biaya shift 0 (tidak ada shift dibuka).")
    L()
    L(f'### {n}.5 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    for a in A:
        f = FA[t][a]
        L(f"- {a} ({f['tuj']}): penyusutan {f2(f['peny'])}; harga akhir {f2(f['h'])}; akumulasi {f2(f['ak'])}; AdP {f2(f['adp'])}"
          + (f"; dilepas: hasil {f2(f['hasil'])} − (harga {f2(f['lepas_h'])} − akum {f2(f['lepas_ak'])}) = laba {f2(f['laba'])}" if f['lepas_h'] else '') + '.')
    ls = LS[t]
    L(f"- Sewa: tambah {f2(ls['tambah'])}, bunga {f2(ls['bunga'])}, bayar {f2(ls['bayar'])}, liabilitas akhir {f2(ls['liab'])}; aset hak guna akhir {f2(ls['rou'])}, penyusutan {f2(ls['peny'])}.")
    L(f"- Dibayar di muka: amortisasi {f2(PP[t]['amort'])} (saldo awal {f2(PP[t]['amort_awal'])} + pembayaran baru); saldo akhir {f2(PP[t]['akhir'])}.")
    L(f"- Penyusutan PABRIK (register + hak guna) = {f2(PENY_PABRIK[t])}; bagian E3 55% = {f2(PENY_PABRIK[t] * PB3)}; bagian E10 45% = {f2(PENY_PABRIK[t] * PB10)}.")
    L()
    L(f'### {n}.6 E3 pool, alokasi, beban menganggur (K-29..K-32), indeks inflasi {f6(I)}')
    L('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |')
    L('|---|---|---|---|---|')
    for g in G3:
        L(f"| {g} | {f2(c3['pool'][g])} | {f2(c3['var'][g])} | {f2(c3['tet'][g])} | {f2(c3['serap'][g])} |")
    L(f"Bagian mengikuti kegiatan: listrik 60.000 × {f4(cap['jm_tot'])} × {f6(I)} = {f2(c3['gerak']['listrik instalasi'])}; air 8.000 × … = {f2(c3['gerak']['air instalasi'])}; "
      f"pemeliharaan mesin 45.000 × … = {f2(c3['gerak']['pemeliharaan mesin instalasi'])}; jumlah **{f2(c3['gerak_tot'])}**. "
      f"Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **{f2(c3['idle'])}**.")
    L()
    L(f'### {n}.7 E3 biaya produksi dan beban pokok (K-28, K-33..K-37)')
    L(f"Upah langsung E3 = SDM LANGSUNG {f2(SD[t]['LANGSUNG']['tot'])} × 55% = {f2(c3['Lg3'])}, dibagi menurut jam orang.")
    L('| Produk | Bahan | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit | Beban pokok |')
    L('|---|---|---|---|---|---|---|---|---|---|')
    for p in P:
        c = CO[t][p]
        L(f"| {p} | {f2(c['bahan'])} | {f2(c['upah'])} | {f2(c['en']['tot'])} | {f2(c['ovh'])} | {f2(c['biaya'])} | {f2(c['wip1'])} | {f2(c['sel'])} | {f6(c['cpp'])} | {f2(c['hpp'])} |")
    L(f"Beban pokok E3 (K-37) = beban pokok produk {f2(e3['hpp_p'])} + menganggur {f2(c3['idle'])} + deplesi {f2(k17['depl'])} + penambahan provisi {f2(k17['bprov'])} "
      f"+ retribusi {f2(k17['retr'])} = **{f2(e3['hpp'])}**.")
    L()
    L(f'### {n}.8 E3 pendapatan (K-10..K-16)')
    L('| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |')
    L('|---|---|---|---|---|---|---|---|---|')
    for (p, c), r in e3['rev'].items():
        L(f"| {p} | {c} | {f2(r['v'])} | {f6(r['h'])} | {f2(r['kot'])} | {f2(r['pot'])} | {f2(r['kl'])} | {f2(r['ret'])} | {f2(r['neto'])} |")
    L(f"Penjualan internal (kanal distribusi ritel sendiri, porsi 1) = **{f2(e3['internal'])}** = beban pokok gas + air.")
    L()
    L(f'### {n}.9 E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-224)')
    L('| Golongan | Awal | Baru | Berhenti | Akhir | Ditagih | Abonemen | Tagihan pakai/pel | Pemakaian | Diskon | SLA | Kompensasi |')
    L('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for oc in OC:
        pl = PEL[t][oc]; r = RV[t][oc]
        L(f"| {oc[0]} | {f2(pl['awal'])} | {f2(pl['baru'])} | {f2(pl['stop'])} | {f2(pl['akhir'])} | {f2(pl['tagih'])} | {f2(r['abon'])} | {f2(r['bill'])} | {f2(r['pakai'])} | {f2(r['disk'])} | {f2(r['sla'])} | {f2(r['komp'])} |")
    L()
    L('| Golongan | Pipa bundel (unit) | Harga alokasi | Pdpt perangkat | Ditagih | Realisasi bundel | Aset bundel akhir | Biaya sambung ditagih | Pdpt biaya sambung | Saldo tangguhan akhir |')
    L('|---|---|---|---|---|---|---|---|---|---|')
    for oc in OC:
        r = RV[t][oc]; dv = r['dev']['pipa sambung pelanggan']
        L(f"| {oc[0]} | {f2(dv['unit'])} | {f2(dv['halok'])} | {f2(r['pdpt_dev'])} | {f2(r['ditagih_dev'])} | {f2(r['real'])} | {f2(r['bundel1'])} | {f2(r['aktiv_tagih'])} | {f2(r['aktiv_pdpt'])} | {f2(r['aktiv1'])} |")
    L()
    L('| Golongan | Berulang | Diakui dari prabayar | Kedaluwarsa | Kas prabayar | Saldo prabayar akhir | Kotor | Neto | Pascabayar | Belum ditagih akhir | Tagihan terbit | Iuran |')
    L('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for oc in OC:
        r = RV[t][oc]
        L(f"| {oc[0]} | {f2(r['berulang'])} | {f2(r['diakui'])} | {f2(r['kedal'])} | {f2(r['kas_muka'])} | {f2(r['muka1'])} | {f2(r['kotor'])} | {f2(r['neto'])} | {f2(r['pasca'])} | {f2(r['belum1'])} | {f2(r['tagih_rp'])} | {f2(r['iuran'])} |")
    L('Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan biaya sambung ditangguhkan − kenaikan aset bundel.')
    L()
    L('| Golongan | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir |')
    L('|---|---|---|---|')
    for oc in OC:
        r = RV[t][oc]
        L(f"| {oc[0]} | {f2(r['kom_kap'])} | {f2(r['kom_amort'])} | {f2(r['komisi1'])} |")
    L(f"Utang iuran = {f2(e['iur_tot'])} × 30 ÷ {D} = {f2(e['ut_iur1'])}.")
    L()
    L(f'### {n}.10 E10 perangkat, biaya langsung, pool, beban pokok (K-228..K-237)')
    for v in V:
        d = INV10[t][v]
        L(f"- {v}: kebutuhan {f2(DEV[t][v]['keb'])}, dijual {f2(d['jual'])}, dipasang {f2(DEV[t][v]['pasang'])}. Persediaan: stok awal {f2(d['sq'])}, target {f4(d['target'])}, "
          f"beli {f4(d['beli'])} × {f2(d['h'])} = {f2(d['beli_rp'])}, rata-rata {f6(d['avg'])}, beban pokok {f2(d['hpp'])}, saldo akhir {f2(d['ev'])}. "
          f"Pengadaan dipasang {f2(d['pengadaan'])}; penyusutan {f2(d['nb0'])} ÷ umur = {f2(d['peny'])}; nilai buku akhir {f2(d['nb1'])}.")
    L(f"- Perangkat lunak: amortisasi {f2(e['siap0'])} ÷ 60 = {f2(e['amort_pl'])}; saldo akhir {f2(e['siap1'])}.")
    L(f"- Garansi: beban {', '.join(o + ' ' + f2(v) for o, v in e['gar_o'].items() if v)}; klaim {f2(e['gar0'])} × 20% = {f2(e['klaim'])}; saldo akhir {f2(e['gar1'])}.")
    L(f"- Biaya pasokan = volume masuk jaringan {f0(e['volnet'])} × ({f2(e3['internal'])} ÷ {f0(e['volnet'])}) = **{f2(e['pasokan'])}** (= penjualan internal). Susut jaringan (memo) {f2(e['susut'])}.")
    L(f"- Utilisasi segmen: " + '; '.join(f"{w} {f2(e['beban_w'][w])} ÷ {f0(e['kapw'][w])} = {f6(e['utilw'][w])}" for w in W_) +
      f". Faktor serap E10 = min(1; {f6(e['umax'])} ÷ 0,8) = **{f6(e['fs'])}**.")
    L('| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |')
    L('|---|---|---|---|---|---|')
    for g in G10:
        L(f"| {g} | {f2(e['pool'][g])} | {f2(e['var'][g])} | {f2(e['tet'][g])} | {f2(e['serap'][g])} | {f2(e['gerak'].get(g, 0))} |")
    L(f"Beban kapasitas menganggur E10 = **{f2(e['idle'])}**.")
    L('| Golongan | Ditagih | Biaya per pemakaian | Dukungan | Overhead | Iuran | Garansi | Beban pokok langsung |')
    L('|---|---|---|---|---|---|---|---|')
    for o in O_:
        L(f"| {o} | {f2(TAGIH_O[t][o])} | {f2(e['perpakai'][o])} | {f2(e['dukung'][o])} | {f2(e['ovh_o'][o])} | {f2(e['iur_o'][o])} | {f2(e['gar_o'][o])} | {f2(e['hpp_lgs'][o])} |")
    L(f"Beban pokok E10 = langsung {f2(sum(e['hpp_lgs'].values()))} + perangkat bundel {f2(e['hpp_dev'])} + pasokan {f2(e['pasokan'])} + amortisasi PL {f2(e['amort_pl'])} "
      f"+ penyusutan perangkat {f2(e['peny_dev'])} + menganggur {f2(e['idle'])} = **{f2(e['hpp'])}**.")
    L()
    L(f'### {n}.11 Laba rugi (K-100, K-242)')
    L(f"- Pendapatan bersih = neto per kanal ({', '.join(c + ' ' + f2(x['neto_c'][c]) for c in C)}) − penjualan internal {f2(x['internal'])} = **{f2(x['pend'])}**.")
    L(f"- Beban pokok = E3 {f2(e3['hpp'])} + E10 {f2(e['hpp'])} − internal {f2(x['internal'])} = **{f2(x['hpp'])}**; laba kotor {f2(x['pend'] - x['hpp'])}.")
    L(f"- Beban penjualan = promosi {f2(x['promosi'])} + SDM JUAL {f2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {f2(x['peny_jual'])} + kerugian piutang {f2(x['bck'])} "
      f"(cadangan akhir {f2(sum(x['ckpn'].values()))} − awal {f2(x['ckpn0'])}) + amortisasi komisi {f2(x['jual_eng'])} = **{f2(x['bj'])}**.")
    L(f"- Beban umum = pos tunai {f2(x['ga_tot'])} + SDM UMUM {f2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {f2(x['peny_umum'])} + imbalan kerja {f2(x['imbal'])} "
      f"+ amortisasi dibayar di muka {f2(PP[t]['amort'])} + alokasi entitas {f2(x['alokasi'])} = **{f2(x['bu'])}**.")
    L(f"- Lain-lain = laba pelepasan {f2(x['laba_lepas'])} + input lain-lain {f2(x['lain_in'])} − beban provisi {f2(x['prov_beban'])} = **{f2(x['lain'])}**; laba usaha **{f2(x['ebit'])}**.")
    L(f"- Penyusutan total = register {f2(x['peny_reg'])} + hak guna {f2(LS[t]['peny'])} + deplesi {f2(k17['depl'])} + amortisasi PL {f2(e['amort_pl'])} "
      f"+ perangkat dipasang {f2(e['peny_dev'])} = **{f2(x['peny_tot'])}**; EBITDA **{f2(x['ebitda'])}**.")
    L(f"- Keuangan = bunga kredit {f2(x['ki0'])} × 9,5% ÷ 12 = {f2(x['bunga_ki'])} + bunga rekening koran {f2(x['bunga_rk'])} + bunga sewa {f2(LS[t]['bunga'])} "
      f"+ akresi {f2(k17['akr'])} − pendapatan bunga {f2(x['pdpt_bunga'])} = **{f2(x['keu'])}**; laba sebelum pajak **{f2(x['lsp'])}**.")
    L(f"- PPh: PKP kumulatif {f2(x['pkp'])} × 22% = {f2(x['pph_ytd'])}; beban bulan ini **{f2(x['pph'])}**. Pajak tangguhan = {f2(x['ptg0'])} − {f2(x['ptg1'])} = **{f2(x['btg'])}**.")
    L(f"- Laba bersih **{f2(x['lb'])}**; OCI {f2(x['oci'])}; laba komprehensif {f2(x['lb'] + x['oci'])}.")
    L()
    L(f'### {n}.12 PPN dan PPh (K-80..K-84)')
    L(f"- PPN keluaran = (dasar transmisi {f2(x['dppn_c'][C_TRANS])} + terminal {f2(x['dppn_c'][C_TERM])}) × 11% = **{f2(x['ppn_k'])}** (ritel porsi kena PPN 0, internal berdasar 0).")
    L(f"- Dasar non-bahan = pos umum tunai {f2(x['ga_tot'])} + overhead tunai E3 {f2(CO[t]['_']['ovh_tunai'])} + overhead tunai E10 {f2(e['ovh_tunai'])} + promosi {f2(x['promosi'])} = **{f2(x['dasar_lain'])}**.")
    L(f"- PPN masukan = (pembelian bersih {f2(x['beli_bersih'])} + non-bahan {f2(x['dasar_lain'])} + belanja modal {f2(x['capex'])} + aset kelolaan dan perangkat dipasang {f2(x['tanpa_utang'])}) "
      f"× 11% × 20% = **{f2(x['ppn_m'])}**.")
    L(f"- Saldo PPN = {f2(x['ppn_awal'])} + {f2(x['ppn_k'])} − {f2(x['ppn_m'])} − setoran {f2(x['setor'])} = **{f2(x['ppn_akhir'])}**.")
    L(f"- Utang PPh = {f2(x['pph_awal'])} + {f2(x['pph'])} − PPh 25 {f2(x['pph25'])} − PPh 29 {f2(x['pph29'])} = **{f2(x['pph_akhir'])}** (bertanda).")
    L()
    L(f'### {n}.13 Modal kerja (K-90..K-96)')
    L('- Piutang: ' + '; '.join(f"{c} {f2(x['dasar_piut'][c])} × {fmt(1 + val('L1.13.PORSI_KENA_PPN', ix(c=c)) * TPPN, 2)} × {f0(val('L1.14.DSO', ix(c=c)))} ÷ {D} = {f2(x['piut'][c])}" for c in C if x['dasar_piut'][c]) + '.')
    L(f"- Utang usaha = {f2(x['beli_bersih'])} × 1,022 × 30 ÷ {D} = {f2(x['ub'])}; utang lain = {f2(x['dasar_lain'])} × 1,022 × 30 ÷ {D} = {f2(x['ul'])}; "
      f"akrual = ({f2(x['ga_tot'])} + {f2(x['ovh_tunai'])}) × 6 ÷ {D} = {f2(x['akr'])}.")
    L(f"- Persediaan = bahan {f2(x['pers_b'])} + WIP {f2(x['pers_w'])} + barang jadi {f2(x['pers_j'])} + perangkat {f2(e['pers'])} = {f2(x['pers'])}.")
    L(f"- Aset operasi lain E10 = belum ditagih {f2(e['belum'])} + bundel {f2(e['bundel'])} + komisi {f2(e['komisi'])} = {f2(x['aset_lain'])}.")
    L(f"- Liabilitas operasi lain = provisi pembongkaran {f2(k17['prov1'])} + utang retribusi {f2(k17['ut1'])} + prabayar {f2(e['muka'])} + biaya sambung {f2(e['aktiv'])} "
      f"+ utang iuran {f2(e['ut_iur1'])} + garansi {f2(e['gar1'])} = {f2(x['liab_lain'])}.")
    L(f"- Aset modal kerja **{f2(x['mka'])}** (awal {f2(x['mka0'])}); liabilitas modal kerja **{f2(x['mkl'])}** (awal {f2(x['mkl0'])}): utang usaha {f2(x['ub'])}, utang lain {f2(x['ul'])}, "
      f"akrual {f2(x['akr'])}, THR {f2(x['thr'])}, gaji {f2(x['ug'])}, BPJS {f2(x['ubp'])}, bonus {f2(x['bon'])}, imbalan {f2(x['imb'])}, PPh {f2(x['pph_akhir'])}, PPN {f2(x['ppn_akhir'])}, "
      f"provisi {f2(x['prov'])}, operasi lain {f2(x['liab_lain'])}.")
    L()
    L(f'### {n}.14 Arus kas dan rekening koran (K-103, K-71)')
    L(f"- Operasi = laba bersih {f2(x['lb'])} + penyusutan {f2(x['peny_tot'])} + pajak tangguhan {f2(x['btg'])} − laba pelepasan {f2(x['laba_lepas'])} "
      f"− kenaikan aset MK {f2(x['mka'] - x['mka0'])} + kenaikan liabilitas MK {f2(x['mkl'] - x['mkl0'])} − pengukuran kembali {f2(x['ukur'])} = **{f2(x['op'])}**.")
    L(f"- Investasi = hasil pelepasan {f2(x['hasil'])} − belanja modal {f2(x['capex'])} − aset kelolaan {f2(k17['capx'])} − perangkat dipasang {f2(e['pengadaan'])} = **{f2(x['inv'])}**.")
    L(f"- Pendanaan sebelum rekening koran = − angsuran {f2(x['angs'])} − pokok sewa {f2(LS[t]['pokok'])} − dividen {f2(x['div'])} = **{f2(x['fin0'])}**.")
    L(f"- Kas sebelum rekening koran {f2(x['kas_pre'])} vs kas minimum 10.000.000.000: penarikan (pelunasan) {f2(x['rv'])}; pendanaan **{f2(x['fin'])}**.")
    L(f"- Arus kas bersih {f2(x['op'] + x['inv'] + x['fin'])}; kas akhir = {f2(x['kas0'])} + arus = **{f2(x['kas'])}** (kas metode langsung {f2(x['kas_langsung'])}).")
    L()
    L(f'### {n}.15 Neraca (K-102)')
    L(f"Aset = kas {f2(x['kas'])} + aset MK {f2(x['mka'])} + aset tetap neto {f2(x['fa_h'] - x['fa_ak'])} + AdP {f2(x['adp'])} + hak guna {f2(x['rou'])} "
      f"+ aset engine {f2(x['aset_eng'])} + pajak tangguhan {f2(x['ptg1'])} = **{f2(x['aset'])}**.")
    L(f"Liabilitas = MK {f2(x['mkl'])} + kredit investasi {f2(x['ki'])} + rekening koran {f2(x['rk'])} + sewa {f2(x['liab_sewa'])} = **{f2(x['liab'])}**.")
    L(f"Ekuitas = modal {f2(x['modal'])} + saldo laba ({f2(x['sl0'])} + {f2(x['lb'])} − {f2(x['div'])} = {f2(x['sl'])}) + OCI {f2(x['akum_oci'])} = **{f2(x['ek'])}**. "
      f"Selisih aset − (liabilitas + ekuitas) = {f2(x['aset'] - x['liab'] - x['ek'])}.")
    L()

n = len(T) + 3
L(f'## {n}. Pemeriksaan identitas')
L()
L('Butir berikut dihitung ulang di skrip dengan pecahan penuh dan semuanya tepat nol: neraca pembuka dan neraca tiap bulan seimbang; kas metode tidak langsung '
  '= kas metode langsung; kas awal + arus kas bersih = kas akhir; pool E3 dan E10 habis teralokasi ditambah beban menganggur; bagian mengikuti kegiatan E3 habis '
  'teralokasi; upah langsung E3 habis teralokasi; porsi bersama E3 + E10 = 1; penjualan internal = beban pokok gas + air = biaya pasokan E10; neraca massa per '
  'produk dan tahap; mutasi bahan, perangkat, aset kelolaan, provisi pembongkaran, prabayar, dan aset bundel menutup.')
L()
L('`KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetika, bukan hitungan kedua yang terpisah.')
# revisi 11: akun BIAYA_DISERAP
KU11 = {(r_['pos'], r_['periode']): int(r_['nilai']) for r_ in csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8'))}
L(f'## {n + 1}. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)')
L()
L('Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk E3, termasuk produk jasa. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.')
L()
L('| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |')
L('|---|---|---|---|---|---|---|')
for t in T:
    k11 = [sum(CO[t][p]['upah'] for p in P), sum(CO[t][p]['en']['tot'] for p in P), sum(CO[t][p]['ovh_alok'] for p in P), sum(CO[t][p]['ovh_gerak'] for p in P)]
    L('| ' + ' | '.join([t] + [fmt(v_) for v_ in k11] + [fmt(sum(k11)), fmt(KU11[('AKUN:BIAYA_DISERAP', t)], 0)]) + ' |')
L()
L('Pemeriksaan silang: biaya SDM kelompok LANGSUNG × porsi biaya bersama E3 + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur (engine E3 saja).')
L()
L('| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |')
L('|---|---|---|---|---|---|---|')
for t in T:
    c11 = CO[t]['_']
    s11 = [CO[t]['_']['Lg3'], sum(CO[t][p]['en']['tot'] for p in P), sum(c11['pool'].values()), c11['gerak_tot'], c11['idle']]
    L('| ' + ' | '.join([t] + [fmt(v_) for v_ in s11] + [fmt(sum(s11[:4]) - s11[4])]) + ' |')
L()
L('Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.')
L()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('KUNCI.md', len(out), 'baris')
