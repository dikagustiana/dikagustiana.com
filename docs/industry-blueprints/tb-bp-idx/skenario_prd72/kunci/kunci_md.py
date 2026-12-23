# Membangkitkan KUNCI.md PRD-72 dari hitung.py (hitung tangan penyusun kunci): aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd72/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])


def f(x, d=2):
    s = f"{float(F(x)):,.{d}f}"
    return s.replace(',', '_').replace('.', ',').replace('_', '.')


def r0(x):
    return f(x, 0)


def n(x, d=6):
    s = f"{float(F(x)):.{d}f}"
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def pc(x):
    return n(F(x) * 100, 4) + '%'


NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []


def w(s=''):
    L.append(s)


def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |')
    w('|' + '---|' * len(head))
    for r_ in rows:
        w('| ' + ' | '.join(str(c) for c in r_) + ' |')
    w()


SY = {'rumah tapak subsidi': 'subsidi', 'rumah tapak komersial': 'komersial', 'unit apartemen': 'apartemen', 'ruko': 'ruko'}
SR = {R_[0]: 'tahap awal', R_[1]: 'tahap lanjutan', R_[2]: 'kawasan'}
NYATA = [ry for ry in RY if g('L3.PRD72.UNIT_PER_TIPE', '*', r=ry[0], y=ry[1])]


def lbl(ry):
    return f'{SR[ry[0]]} × {SY[ry[1]]}'


w('# KUNCI PRD-72: pengembang properti dan sewa ruang (REKAAN)')
w()
w('Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-72, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'masukan yang sudah ditetapkan di `masukan/` (tidak diubah), serta pola lapis umum hitung tangan OPS-40. Tidak ada registry, skrip mesin, isi paket, '
  'atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. '
  'Hitungan pendamping: `/home/claude/skenario_prd72/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pengembang properti rekaan menjalankan dua usaha. **Penjualan unit (E11)**: tiga proyek. *Kluster rumah tapak tahap awal* sedang serah terima '
  'rumah subsidi dan komersial (pendapatan diakui saat serah). *Kluster rumah tapak tahap lanjutan* baru diluncurkan: sudah ada pesanan dan PPJB, '
  'membeli tanah tambahan 20.000 m² di Februari (uang muka lahan dibayar Januari), memindahkan tanah cadangan ke pengembangan, dan belum ada serah. '
  '*Kawasan apartemen dan ruko* diakui sepanjang waktu (porsi 100%) menurut tagihan kontraktor terhadap nilai kontrak; 5% penjualan kelas apartemen dan ruko '
  'dibeli pihak internal grup dan dieliminasi. **Sewa ruang (E5)**: gedung ritel (14.000 m²) dan perkantoran (18.000 m²) disewakan per m²-hari, '
  'dengan service charge dan parkir, sewa di muka, uang jaminan, insentif fit-out, sewa garis lurus perkantoran, dan perolehan properti investasi setiap bulan. '
  'Biaya SDM pabrik dan penyusutan alat dibagi 65% ke proyek (dikapitalisasi) dan 35% ke gedung sewa.')
w()
w('Horizon Januari sampai Maret 2027, semua BP. Februari sepi: luas lokasi aktif turun ke 85.000 m² (normal 110.000) sehingga overhead proyek tidak terserap, '
  'dan okupansi sewa 75,2% di bawah normal 77% sehingga ada beban kapasitas menganggur E5. Upah naik 4% mulai Februari. THR dibayar Maret. '
  'Alat berat baru siap pakai Maret; kendaraan operasional dijual Maret; sewa kendaraan proyek mulai Februari. Kas turun di bawah kas minimum di Maret, '
  'sehingga rekening koran ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari', 'Libur', 'Inflasi', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[t, DAYS[t], g('L1.1.HARI_LIBUR', t), pc(g('L1.1.INFLASI', t)), n(IINF[t], 12), pc(g('L1.1.NAIK_UPAH', t)), n(IUPAH[t])] for t in T])
w('### E11: tipe unit (K-110, K-111, K-118, K-120, K-121, K-133..K-137)')
tb(['Tipe', 'Kelas', 'Luas bangunan (m²)', 'Luas tanah (m²)', 'Porsi KPR', 'Ditahan bank', 'Komisi', 'Hangus', 'PPh final', 'Garansi/unit', 'NRV/unit', 'Iuran/unit'],
   [[y, KELAS[y], n(LJUAL[y]), n(LTANAH[y]), pc(g('L3.PRD72.KPR_PORSI', y=y)), pc(g('L3.PRD72.TAHAN_BANK_PORSI', y=y)),
     pc(g('L3.PRD72.KOMISI_PCT_L3', y=y)), pc(g('L3.PRD72.PORSI_HANGUS', y=y)), pc(g('L3.PRD72.TARIF_FINAL_L3', y=y)),
     r0(g('L3.PRD72.GARANSI_PER_UNIT', y=y)), r0(g('L3.PRD72.NRV_PER_UNIT', y=y)), r0(g('L3.PRD72.IURAN_PER_UNIT', y=y))] for y in Y_])
w(f"Dana ditahan dilepas {pc(g('L3.PRD72.LEPAS_TAHAN_L3'))} per bulan; utang pengembalian dibayar {pc(g('L3.PRD72.BAYAR_REFUND_L3'))} per bulan; "
  f"provisi garansi dipakai {pc(g('L3.PRD72.PAKAI_GARANSI_L3'))} per bulan; retensi dibayar {pc(g('L3.PRD72.LEPAS_RETENSI_L3'))} per bulan; "
  f"suku diskonto akresi {pc(g('L3.PRD72.TARIF_DISKONTO_L3'))} per tahun; porsi internal kelas apartemen dan ruko {pc(g('L3.PRD72.PORSI_INTERNAL_E11', c=C11[1]))}; "
  f"porsi biaya bersama E11 {pc(PORSI_E11)}.")
w()
w('### E11: proyek × tipe (hanya pasangan nyata; enam pasangan lain semua input kosong)')
tb(['Pasangan', 'Rencana tapak', 'Harga/m² Jan/Feb/Mar', 'Dipesan', 'PPJB', 'Batal', 'Rencana serah', 'Mulai bangun', 'Selesai bangun', 'Tanda jadi', 'DP PPJB', 'Cicilan DP'],
   [[lbl(ry), r0(g('L3.PRD72.UNIT_PER_TIPE', r=ry[0], y=ry[1])), ' / '.join(r0(g('L3.PRD72.HARGA_M2', t, r=ry[0], y=ry[1])) for t in T)]
    + [' / '.join(r0(g(id_, t, r=ry[0], y=ry[1])) for t in T) for id_ in ['L3.PRD72.PESAN_TIPE', 'L3.PRD72.PPJB_TIPE', 'L3.PRD72.BATAL_TIPE',
                                                                           'L3.PRD72.SERAH_JADWAL', 'L3.PRD72.MULAI_BANGUN', 'L3.PRD72.SELESAI_BANGUN']]
    + [r0(g(id_, r=ry[0], y=ry[1])) for id_ in ['L3.PRD72.TANDA_JADI_L3', 'L3.PRD72.DP_PPJB', 'L3.PRD72.CICILAN_DP']] for ry in NYATA])
w('### E11: proyek (K-125..K-139)')
tb(['Proyek', 'Sepanjang waktu', 'Porsi UM jauh', 'Kontrak bangunan', 'Progres bangunan', 'Kontrak prasarana', 'Progres prasarana', 'Retensi', 'Potong UM', 'Hari utang',
    'Aktif', 'Sisa biaya Jan/Feb/Mar', 'Kawasan Jan/Feb/Mar', 'Jam tim', 'Jam alat', 'Luas lokasi'],
   [[SR[r], pc(g('L3.PRD72.SEPANJANG_L3', r=r)), pc(g('L3.PRD72.PORSI_UM_JAUH', r=r)), r0(g('L3.PRD72.NILAI_KONTRAK_BANGUN', r=r)),
     ' / '.join(pc(g('L3.PRD72.PROGRES_BANGUN', t, r=r)) for t in T), r0(g('L3.PRD72.NILAI_KONTRAK_INFRA', r=r)),
     ' / '.join(pc(g('L3.PRD72.PROGRES_INFRA', t, r=r)) for t in T), pc(g('L3.PRD72.RETENSI_KONTRAKTOR', r=r)),
     pc(g('L3.PRD72.POTONG_UM_KONTRAKTOR', r=r)), r0(g('L3.PRD72.HARI_BAYAR_KONTRAKTOR', r=r)),
     ' / '.join(pc(g('L3.PRD72.AKTIF_BANGUN', t, r=r)) for t in T), ' / '.join(r0(g('L3.PRD72.SISA_BIAYA_L3', t, r=r)) for t in T),
     ' / '.join(r0(g('L3.PRD72.BEBAN_KAWASAN_L3', t, r=r)) for t in T), ' / '.join(r0(g('L3.PRD72.JAM_TIM_PROYEK', t, r=r)) for t in T),
     ' / '.join(r0(g('L3.PRD72.JAM_ALAT_PROYEK', t, r=r)) for t in T), ' / '.join(r0(g('L3.PRD72.LUAS_LOKASI_AKTIF', t, r=r)) for t in T)]
    for r in R_])
w(f"Tahap lanjutan: uang muka lahan Rp5.000.000.000 (Jan); beli 20.000 m² × Rp900.000 (Feb), BPHTB {pc(g('L3.PRD72.TARIF_BPHTB'))}, izin Rp500.000.000 (Feb); "
  "pindah ke pengembangan 8.000 / 0 / 6.000 m²; uang muka kontraktor Rp3.000.000.000 (Jan). Luas lokasi normal 110.000 m². "
  "Pool E11 dasar (× indeks inflasi): perizinan 150 jt, keamanan 250 jt, asuransi 120 jt, pemeliharaan lokasi 100 jt; porsi variabel: SDM langsung 60%, perizinan 50%, keamanan 20%, pemeliharaan lokasi 30%.")
w()
w('### E5: zona dan kelas (K-10..K-33)')
tb(['Zona', 'Luas sewa', 'Tidak disewakan Jan/Feb/Mar', 'Hari tutup Jan/Feb/Mar', 'Terisi Jan/Feb/Mar (kelas sejenis)', 'Tarif/m²/bulan', 'Potongan',
    'Selisih garis lurus/m²-hari', 'Jam orang/m²-hari', 'Jam alat/m²-hari', 'Bahan/m²-hari', 'kWh/m²-hari'],
   [[z, r0(g('L3.PRD72.LUAS_SEWA', r=None) if False else g('L3.PRD72.LUAS_SEWA', t=z)), ' / '.join(r0(g('L3.PRD72.LUAS_TUTUP_SEWA', t_, t=z)) for t_ in T),
     ' / '.join(r0(g('L3.PRD72.HARI_TUTUP_SEWA', t_, t=z)) for t_ in T), ' / '.join(r0(g('L3.PRD72.LUAS_TERISI', t_, t=z, c=c)) for t_ in T),
     r0(g('L3.PRD72.TARIF_SEWA_M2', t=z, c=c)), pc(g('L3.PRD72.DISKON_SEWA', t=z, c=c)), r0(g('L2.E5.TARIF_SELISIH', t=z, c=c)),
     n(g('L2.E5.JAM_ORANG_UNIT', t=z)), n(g('L2.E5.JAM_ALAT_UNIT', t=z)), n(g('L2.E5.RESEP_UNIT', t=z, m=M[0])), n(g('L2.E5.ENERGI_UNIT', t=z, j=J[0]))]
    for z, c in zip(TZ, C5)])
w('Layanan: intensitas service charge 1 per m²-hari kedua zona; parkir 0,03 (ritel) dan 0,015 (perkantoran). Tarif service charge Rp3.000 (ritel) dan Rp2.700 (perkantoran); '
  'parkir Rp5.000. Sewa di muka: ritel Rp6 M (Jan, 6 bulan), perkantoran Rp3 M (Mar, 3 bulan). Uang jaminan ritel terima 300/150/450 jt, kembali 100/200/0 jt, '
  'dipotong 40 jt (Feb); perkantoran terima 200/0/250 jt, kembali 0/150/0 jt. Insentif fit-out ritel Rp1,2 M (Feb, 36 bulan). Hari belum bernota ritel 3. '
  'Properti investasi diperoleh 800/600/900 jt. Bahan pemeliharaan: harga 250.000/250.000/260.000, hari stok 20. Listrik Rp1.600/kWh. '
  'Pool E5 dasar (× indeks inflasi): listrik 900 jt, air 150 jt, pemeliharaan alat 250 jt, bangunan 200 jt, kebersihan 450 jt, mutu 60 jt, asuransi 120 jt; '
  'tarif pool: listrik Rp20.000/jam alat, air Rp50/m²-hari, pemeliharaan alat Rp5.000/jam alat. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 40%, '
  'pemeliharaan alat 30%, kebersihan 10%. Okupansi normal 77%. Beban penjualan khusus ritel 40/35/60 jt.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'],
   [[k, r0(g('L1.9.HC_DASAR', k=k)), r0(g('L1.9.GAJI_POKOK', k=k)), r0(g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k)),
     n(g('L1.9.FAKTOR_THR', k=k)), n(g('L1.9.FAKTOR_BONUS', k=k))] for k in K])
w('THR bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji 4, BPJS 12, akrual 6. '
  'Imbalan kerja 30 jt per bulan; pesangon 20 jt (Feb); rugi aktuaria 5 jt (Mar). Beban umum dasar (× indeks): listrik kantor 40 jt, jasa profesional 150 jt, ATK 15 jt, '
  'TI 60 jt, telepon 15 jt, perjalanan 20 jt, perizinan 30 jt. Biaya bersama 100 jt × 25%. Provisi: beban 120 jt (Feb), pakai 40 jt (Mar). Lain-lain 25 jt (Mar). '
  'Pendapatan bunga 30 jt per bulan. Komisi sewa ritel 1%. Promosi 300 jt × indeks. Listing sewa ritel 150 jt (Mar). DSO: rumah tapak 30, apartemen 30, ritel 20, '
  'perkantoran 25; cadangan 0,2% / 0,2% / 1% / 1%; porsi kena PPN 60% / 100% / 100% / 100%. PPN 11%, porsi PPN masukan 80%. Hari utang bahan dan lain-lain 30. '
  'PPh 22%, koreksi 40 jt per bulan, PPh 25 150 jt per bulan, PPh 29 250 jt (Mar). Saldo pajak tangguhan 60/62/61 jt. '
  'Kredit investasi 150 M bunga 10%, angsuran 2 M per bulan; rekening koran bunga 12%, plafon 20 M; kas minimum 10 M.')
w()
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Tanggal', 'Harga awal', 'Akumulasi awal', 'Penyusutan per bulan'],
   [[a, FA[T[0]][a]['tuj'], r0(g('L1.11.UMUR', a=a)), r0(g('L1.11.NILAI_SISA', a=a)), g('L1.11.TGL', a=a) or '-', r0(s0('L1.11.HARGA', a=a)),
     r0(s0('L1.11.AKUM', a=a)), ' / '.join(r0(FA[t][a]['peny']) for t in T)] for a in A])
w('Alat berat baru: belanja 2,5 M (Jan) dan 1,5 M (Feb), siap Maret. Kendaraan operasional dijual Maret Rp700 jt. '
  f"Sewa kendaraan proyek (PABRIK): mulai Feb, 24 bulan, 30 jt di muka, diskonto 12%; nilai kini = 30.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(LS[T[1]][SEWA[0]]['pv'])}. "
  'Biaya dibayar di muka: saldo awal 120 jt dan bayar 600 jt (Jan), masa 12 bulan.')
w()
w('### Neraca pembuka (K-02)')
w(f"Jumlah aset {f(OPEN['aset'])} = liabilitas {f(OPEN['liab'])} + ekuitas {f(OPEN['ek'])}. Aset modal kerja {f(OPEN['mka'])}; liabilitas modal kerja {f(OPEN['mkl'])}. "
  'Saldo per akun ada di `masukan/tb_awal.csv` (berjumlah nol, selaras dengan `saldo_awal.csv`).')
w()

for i, t in enumerate(T):
    D = DAYS[t]; I = IINF[t]; x = R[t]; e = E11[t]; v = V5[t]; co = CO5[t]; rv = RV5[t]; u = e['u']
    w(f'## {3 + i}. {NB[t]} 2027 (hari {D}, indeks inflasi {n(I, 9)}, indeks upah {n(IUPAH[t])})')
    w()
    # ---------------- SDM
    w('### SDM (K-51..K-58)')
    tb(['Kelompok', 'Dasar upah', 'Gaji (× (1+lembur))', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir'],
       [[k, r0(SD[t][k]['dasar']), f(SD[t][k]['gaji']), f(SD[t][k]['thr']), f(SD[t][k]['bon']), f(SD[t][k]['bpjs']), f(SD[t][k]['tot']),
         f(SD[t][k]['ug']), f(SD[t][k]['ub']), f(SD[t][k]['thr_ak'])] for k in K])
    w(f"Penyusutan PABRIK (aset + hak guna) = {f(peny_tuj(t, 'PABRIK'))}; dibagi E11 {pc(PORSI_E11)} dan E5 {pc(PORSI_E5)} (K-142).")
    w()
    # ---------------- E5
    w('### E5: volume, pendapatan, saldo per kelas')
    tb(['Zona', 'Kapasitas = luas tersedia × hari jual', 'Terjual = terisi × hari kalender', 'Jam orang', 'Jam alat'],
       [[z, f"{r0(v['sedia'][z])} × {r0(v['hjual'][z])} = {r0(v['kap'][z])}", r0(v['jual_t'][z]), f(v['jo'][z]), f(v['ja'][z])] for z in TZ])
    w(f"Okupansi total = {r0(v['ph_tot'])} ÷ {r0(sum(v['kap'].values()))} = {pc(v['okup'])}; faktor serap = min(1; okupansi ÷ 77%) = {n(v['fs'], 8)}.")
    w()
    rows = []
    for z, c in zip(TZ, C5):
        r_ = rv['rev'][(z, c)]
        rows.append([c, f"{r0(v['tagih'][(z, c)])} × {f(r_['tarif_hari'], 4)} = {f(r_['kot'])}", f(r_['pot']),
                     ' + '.join(f(rv['lay'][q][c]) for q in Q), f(rv['ins_amort'][c]), f(rv['neto_c'][c]), f(rv['selisih'][c]), f(rv['diakui'][c]),
                     f(rv['terima'][c]), f(rv['tagihan'][c]), f(rv['dasar_ppn'][c]), f(rv['ak'][c])])
    tb(['Kelas', 'Sewa kotor = m²-hari × tarif/hari', 'Potongan', 'Layanan (SC + parkir)', 'Amortisasi insentif', 'Pendapatan neto', 'Selisih garis lurus',
        'Sewa di muka diperhitungkan', 'Sewa di muka diterima', 'Dasar tagihan = neto − diperhitungkan − selisih', 'Dasar PPN = dasar tagihan + diterima', 'Aset kontrak sewa'], rows)
    tb(['Kelas', 'Sewa di muka awal → akhir', 'Uang jaminan awal → akhir', 'Insentif awal → akhir', 'Aset garis lurus awal → akhir'],
       [[c, f"{f(rv['muka0'][c])} → {f(rv['muka'][c])}", f"{f(rv['dep0'][c])} → {f(rv['dep'][c])}", f"{f(rv['ins0'][c])} → {f(rv['ins'][c])}",
         f"{f(rv['gl0'][c])} → {f(rv['gl'][c])}"] for c in C5])
    w(f"Properti investasi: {f(rv['prop0'])} + {f(rv['perolehan'])} = {f(rv['prop'])}.")
    w()
    h = BH[t][M[0]]
    w(f"Bahan (K-24..K-27): pakai {n(h['use'], 4)}; target = pakai bulan berikut {n(h['use_n'], 4)} × 20 ÷ {D} = {n(h['target'], 4)}; "
      f"beli = {n(h['use'], 4)} + {n(h['target'], 4)} − {n(h['sq'], 4)} = {n(h['beli'], 4)} × {r0(h['h'])} = {f(h['beli_rp'])}; "
      f"rata-rata = ({f(h['sv'])} + {f(h['beli_rp'])}) ÷ ({n(h['sq'], 4)} + {n(h['beli'], 4)}) = {f(h['avg'])}; pakai Rp {f(h['use_rp'])}; saldo {f(h['ev'])}.")
    w()
    w('### E5: pool, upah langsung, beban pokok (K-28..K-37)')
    tb(['Pool', 'Nilai (dasar)', 'Variabel', 'Tetap', 'Tetap terserap', 'Ke zona ritel', 'Ke zona perkantoran'],
       [[gg, f(co['pool'][gg]), f(co['var'][gg]), f(co['tet'][gg]), f(co['serap'][gg])] + [f(co['alok'][z][gg]) for z in TZ] for gg in G5])
    w(f"Bagian mengikuti kegiatan: listrik {f(co['gerak']['listrik fasilitas'])}, air {f(co['gerak']['air dan utilitas'])}, "
      f"pemeliharaan alat {f(co['gerak']['pemeliharaan peralatan'])}. Beban kapasitas menganggur = Σ(tetap − terserap) = {f(co['idle'])}.")
    w()
    tb(['Zona', 'Bahan', 'Upah langsung = LANGSUNG × 35% × porsi jam orang', 'Energi', 'Overhead alokasi', 'Overhead kegiatan', 'Beban pokok zona'],
       [[z, f(co['bahan_z'][z]), f(co['upah'][z]), f(co['en_z'][z]), f(co['ovh_alok'][z]), f(co['ovh_gerak'][z]), f(co['hpp_z'][z])] for z in TZ])
    w(f"Beban pokok E5 = {' + '.join(f(co['hpp_z'][z]) for z in TZ)} + {f(co['idle'])} = {f(co['hpp'])}. Overhead tunai E5 (pool 4–10 + kegiatan + energi) = {f(co['tunai'])}.")
    w()
    # ---------------- E11
    w('### E11: arus unit, uang muka, akresi (K-111..K-114)')
    tb(['Pasangan', 'Harga unit', 'Terjual pra-serah', 'PPJB pra-serah', 'Siap serah', 'Serah = min(...)', 'Batal', 'Stok terjual akhir', 'Kum. terjual',
        'UM diterima', 'UM dilepas serah / batal', 'UM akhir', 'Akresi', 'Akresi dilepas serah / batal'],
       [[lbl(ry), r0(u[ry]['harga']), n(u[ry]['tj_pre']), n(u[ry]['pp_pre']), n(u[ry]['siap']),
         f"min({n(u[ry]['rencana'])}; {n(u[ry]['tj_pre'] - u[ry]['batal'])}; {n(max(F(0), u[ry]['pp_pre'] - u[ry]['batal']))}; {n(u[ry]['siap'])}) = {n(u[ry]['serah'])}",
         n(u[ry]['batal']), n(u[ry]['stj']), n(u[ry]['kjual']), f(u[ry]['terima']), f"{f(u[ry]['um_serah'])} / {f(u[ry]['um_batal'])}", f(u[ry]['um']),
         f(u[ry]['akresi']), f"{f(u[ry]['akr_serah'])} / {f(u[ry]['akr_batal'])}"] for ry in NYATA])
    w('Porsi serah = serah ÷ terjual pra-serah; porsi batal = batal ÷ terjual pra-serah. UM diterima = dipesan × tanda jadi + PPJB × DP + stok PPJB awal × cicilan. '
      'Akresi = UM awal × porsi UM jauh × 8% ÷ 12.')
    w()
    w('### E11: tanah, kontraktor, pengembangan (K-125..K-127)')
    tb(['Proyek', 'Tanah cadangan: awal + perolehan − pindah', 'Biaya rata-rata/m²', 'UM lahan akhir', 'Tagihan bangunan', 'Tagihan prasarana',
        'Retensi: awal + tahan − bayar', 'UM kontraktor dipotong / akhir', 'Utang kontraktor', 'Pengembangan: awal + masuk + prasarana − ke RE', 'Luas ke RE (m²)'],
       [[SR[r], f"{f(e['ln'][r]['bank0'])} + {f(e['ln'][r]['perolehan'])} − {f(e['ln'][r]['nilai_kem'])} = {f(e['ln'][r]['bank'])}", f(e['ln'][r]['avg']),
         f(e['ln'][r]['um_lahan']), f(e['kt'][r]['tb_b']), f(e['kt'][r]['tb_p']),
         f"{f(e['kt'][r]['retensi0'])} + {f(e['kt'][r]['ret_tahan'])} − {f(e['kt'][r]['ret_bayar'])} = {f(e['kt'][r]['retensi'])}",
         f"{f(e['kt'][r]['umk_potong'])} / {f(e['kt'][r]['um_kontr'])}", f(e['kt'][r]['ukontr']),
         f"{f(e['km'][r]['kem0'])} + {f(e['ln'][r]['nilai_kem'])} + {f(e['kt'][r]['tb_p'])} − {f(e['km'][r]['nilai_re'])} = {f(e['km'][r]['kem'])}",
         n(e['km'][r]['ke_re_m2'])] for r in R_])
    w('Utang kontraktor = ((bangunan + prasarana) × (1 + 11% × 80%) − retensi ditahan − UM dipotong) × hari utang ÷ hari kalender. '
      'Nilai ke RE = luas ke RE × (saldo awal + masuk + prasarana) ÷ (luas awal + luas masuk).')
    w()
    w('### E11: overhead proyek (K-138, K-139)')
    tb(['Pool', 'Nilai', 'Variabel', 'Tetap', 'Terserap'] + [SR[r] for r in R_],
       [[gg, f(e['pool'][gg]), f(e['var'][gg]), f(e['tet'][gg]), f(e['serap'][gg])] + [f(e['alok'][r][gg]) for r in R_] for gg in G11])
    w(f"Faktor serap = min(1; {r0(sum(e['basis']['luas'].values()))} ÷ 110.000) = {n(e['fs'], 8)}; overhead tidak terserap = {f(e['idle'])}. "
      f"Overhead dikapitalisasi: " + '; '.join(f"{SR[r]} {f(e['ovh_kap'][r])}" for r in R_) + '.')
    w()
    w('### E11: kapitalisasi bunga (K-132)')
    w(f"Bunga pinjaman = {' + '.join(f(e['bunga'][fa]) for fa in FAS)} = {f(e['bunga_tot'])}; saldo pinjaman awal {f(sum(R[t]['pinj0'].values()))}; "
      f"suku efektif = {n(e['suku'], 10)}.")
    w()
    tb(['Proyek', '(Pengembangan awal + RE awal)', 'Aktif', '1 − sepanjang × porsi terjual', 'Dasar', 'Bunga potensial', 'Dikapitalisasi'],
       [[SR[r], f"{f(e['bk'][r]['kem0'])} + {f(e['bk'][r]['re0'])}", pc(e['bk'][r]['aktif']), n(1 - e['sep'][r] * e['bk'][r]['p_terjual'], 8),
         f(e['bk'][r]['dasar']), f(e['bk'][r]['potensial']), f(e['bk'][r]['kap'])] for r in R_])
    w(f"Dikapitalisasi total = min({f(e['pot_tot'])}; {f(e['bunga_tot'])}) = {f(e['bkap_tot'])}.")
    w()
    w('### E11: biaya per unit (K-130)')
    tb(['Proyek', 'Biaya dikapitalisasi bulan ini', 'Terkumpul akhir', 'Sisa biaya', 'Estimasi total', 'Nilai jual rencana', 'Biaya per unit'],
       [[SR[r], f(e['bp'][r]['kap_bln']), f(e['bp'][r]['kbiaya']), f(e['bp'][r]['sisa']), f(e['bp'][r]['est']), f(e['bp'][r]['njr_tot']),
         '; '.join(f"{SY[y]} {f(e['bp'][r]['y'][y]['biaya_unit'])}" for y in Y_ if e['bp'][r]['y'][y]['biaya_unit'])] for r in R_])
    w('Biaya per unit = estimasi total × (unit rencana × harga unit) ÷ Σ nilai jual rencana ÷ unit rencana. Biaya dikapitalisasi = tanah masuk pengembangan + bangunan + prasarana + bunga + overhead.')
    w()
    w('### E11: pendapatan, beban pokok, KPR, posisi kontrak (K-115..K-121, K-131, K-133..K-137)')
    tb(['Pasangan', 'Pendapatan saat serah', 'Sepanjang waktu (kum. akhir − awal)', 'Pendapatan properti', 'Beban pokok', 'Plafon KPR', 'Tagihan sisa', 'Kas diterima',
        'Posisi kontrak awal → akhir', 'Refund akhir', 'Uang hangus', 'Iuran', 'Cadangan NRV', 'Garansi', 'Komisi timbul / amortisasi', 'PPh final beban / setor'],
       [[lbl(ry), f(u[ry]['pdpt_serah']), f"{f(u[ry]['kpw'])} − {f(u[ry]['kpw0'])} = {f(u[ry]['pdpt_waktu'])}", f(u[ry]['pdpt']), f(u[ry]['hpp']),
         f(u[ry]['plafon']), f(u[ry]['sisa']), f(u[ry]['kas']), f"{f(u[ry]['neto0'])} → {f(u[ry]['neto'])}", f(u[ry]['refund']), f(u[ry]['hangus']),
         f(u[ry]['iuran']), f(u[ry]['nrv']), f(u[ry]['b_garansi']), f"{f(u[ry]['kom_timbul'])} / {f(u[ry]['kom_amort'])}",
         f"{f(u[ry]['final_beban'])} / {f(u[ry]['final_setor'])}"] for ry in NYATA])
    w('Pendapatan sepanjang waktu kumulatif = porsi × % selesai × kum. terjual × harga unit bulan ini; % selesai: '
      + '; '.join(f"{SR[r]} {f(e['kt'][r]['ktagih'])} ÷ {f(e['kt'][r]['nkb'] + e['kt'][r]['nkp'])} = {pc(e['kt'][r]['pct'])}" for r in R_) + '. '
      'Tagihan sisa = serah × harga − UM dilepas serah − plafon; kas diterima = UM diterima + KPR cair + dana ditahan dilepas + tagihan sisa bulan lalu. '
      'Posisi kontrak akhir = awal + pendapatan − UM diterima − akresi − plafon − tagihan sisa + UM batal + akresi batal.')
    w()
    tb(['Proyek', 'RE neto: awal + tanah ke RE + bangunan + bunga + overhead − beban pokok', 'Persediaan RE', 'Taksiran biaya', 'Provisi garansi'],
       [[SR[r], f"{f(e['re'][r]['neto0'])} + {f(e['km'][r]['nilai_re'])} + {f(e['kt'][r]['tb_b'])} + {f(e['bk'][r]['kap'])} + {f(e['ovh_kap'][r])} − {f(e['re'][r]['hpp_r'])} = {f(e['re'][r]['neto'])}",
         f(e['re'][r]['re_rp']), f(e['re'][r]['taksiran']), f(e['re'][r]['garansi'])] for r in R_])
    tb(['Kelas', 'Pendapatan', 'Dasar tagihan', 'Dasar PPN keluaran', 'Unit diserahkan', 'Pendapatan internal'],
       [[c, f(e['kel'][c]['pdpt']), f(e['kel'][c]['tagih']), f(e['kel'][c]['dasar_ppn']), n(e['kel'][c]['unit']), f(e['kel'][c]['internal'])] for c in C11])
    hp = sum(u[ry]['hpp'] for ry in RY); gr = sum(u[ry]['b_garansi'] for ry in RY); nv = sum(u[ry]['b_nrv'] for ry in RY)
    w(f"Beban pokok E11 (K-140) = properti {f(hp)} + garansi {f(gr)} + NRV {f(nv)} + tidak terserap {f(e['idle'])} + kawasan {f(e['kawasan'])} = {f(e['hpp'])}. "
      f"Koreksi fiskal (K-137) = {f(e['korfis'])}. Akresi {f(e['akresi'])}; amortisasi komisi {f(e['kom_amort'])}; uang hangus {f(e['hangus'])}; iuran {f(e['iuran'])}.")
    w()
    # ---------------- lapis umum
    w('### Laba rugi (K-100)')
    w(f"- Pendapatan = E11 {f(sum(e['kel'][c]['pdpt'] for c in C11))} + E5 {f(sum(rv['neto_c'].values()))} + iuran {f(e['iuran'])} − internal {f(e['internal'])} = **{f(x['pend'])}**")
    w(f"- Beban pokok = E11 {f(e['hpp'])} + E5 {f(co['hpp'])} − internal {f(e['internal'])} = **{f(x['hpp'])}**; laba kotor {f(x['pend'] - x['hpp'])}")
    w(f"- Beban penjualan = komisi {f(x['komisi'])} + promosi {f(x['promosi'])} + listing {f(x['listing'])} + SDM JUAL {f(SD[t]['JUAL']['tot'])} + penyusutan JUAL {f(x['peny_jual'])} "
      f"+ kerugian piutang ({f(sum(x['ckpn'].values()))} − {f(sum(x['ckpn0'].values()))}) {f(x['bck'])} + amortisasi komisi E11 {f(e['kom_amort'])} + khusus E5 {f(rv['beban_jual'])} = **{f(x['bj'])}**")
    w(f"- Beban umum = beban tunai {f(x['ga_tot'])} + SDM UMUM {f(SD[t]['UMUM']['tot'])} + penyusutan UMUM {f(x['peny_umum'])} + imbalan {f(x['imbal'])} "
      f"+ amortisasi dibayar di muka {f(PP[t]['amort'])} + biaya bersama {f(x['bersama'])} = **{f(x['bu'])}**")
    w(f"- Lain-lain = laba pelepasan {f(x['laba_lepas'])} + input {f(x['lain_in'])} − provisi {f(x['prov_beban'])} + uang hangus {f(e['hangus'])} + jaminan dipotong {f(x['dep_potong'])} = **{f(x['lain'])}**")
    w(f"- Laba usaha **{f(x['ebit'])}**; penyusutan total {f(x['peny_tot'])}; EBITDA {f(x['ebitda'])}")
    w(f"- Beban keuangan = bunga pinjaman {f(e['bunga_tot'])} + bunga sewa {f(x['bunga_sewa'])} + akresi {f(e['akresi'])} − bunga dikapitalisasi {f(e['bkap_tot'])} − pendapatan bunga {f(x['pdpt_bunga'])} = **{f(x['keu'])}**")
    w(f"- Laba sebelum pajak **{f(x['lsp'])}**")
    w(f"- PPh tahun berjalan = max(0; LSP kum + koreksi kum + koreksi fiskal E11 kum = {f(x['pkp'])}) × 22% = {f(x['pph_ytd'])}; beban bulan ini {f(x['pph'])}; "
      f"tangguhan = {f(x['dta0'])} − {f(x['dta'])} = {f(x['b_tangguh'])}; PPh final {f(x['final_beban'])}")
    w(f"- Laba bersih **{f(x['lb'])}**; OCI {f(x['oci'])}; laba komprehensif {f(x['lk'])}")
    w()
    w('### Pajak tidak langsung dan saldo pajak (K-80..K-86)')
    w(f"- PPN keluaran = (Σ dasar kelas × porsi kena [{'; '.join(f'{c} {f(x['dasar_k'][c])}' for c in C)}] + iuran {f(e['iuran'])}) × 11% = {f(x['ppn_k'])}")
    w(f"- Dasar non-bahan = beban umum tunai {f(x['ga_tot'])} + overhead tunai E5 {f(co['tunai'])} + overhead tunai E11 {f(e['ovh_tunai'])} + promosi {f(x['promosi'])} "
      f"+ listing {f(x['listing'])} + khusus E5 {f(rv['beban_jual'])} = {f(x['dasar_lain'])}")
    w(f"- PPN masukan = (bahan {f(x['beli_b'])} − internal {f(e['internal'])} + non-bahan {f(x['dasar_lain'])} + belanja modal {f(x['capex'])} "
      f"+ tagihan kontraktor {f(e['tagih_kontr'])} + properti investasi {f(rv['perolehan'])}) × 11% × 80% = {f(x['ppn_m'])}")
    w(f"- Saldo PPN = {f(x['ppn_awal'])} + {f(x['ppn_k'])} − {f(x['ppn_m'])} − setor {f(x['setor'])} = {f(x['ppn_akhir'])}")
    w(f"- Utang PPh = {f(x['pph_awal'])} + {f(x['pph'])} − PPh 25 {f(x['pph25'])} − PPh 29 {f(x['pph29'])} = {f(x['pph_akhir'])}")
    w(f"- Saldo PPh final = {f(x['fin_awal'])} + {f(x['final_beban'])} − setor {f(e['final_setor'])} = {f(x['fin_akhir'])}")
    w()
    w('### Modal kerja (K-90..K-96)')
    tb(['Kelas', 'Dasar tagihan', 'Piutang = dasar × (1 + porsi kena × 11%) × DSO ÷ hari', 'Cadangan'],
       [[c, f(x['tagihan'][c]), f(x['piut'][c]), f(x['ckpn'][c])] for c in C])
    w(f"Utang bahan = ({f(x['beli_b'])} − {f(e['internal'])}) × 1,088 × 30 ÷ {D} = {f(x['ub'])}; utang lain = {f(x['dasar_lain'])} × 1,088 × 30 ÷ {D} = {f(x['ul'])}; "
      f"akrual = ({f(x['ga_tot'])} + {f(x['ovh_tunai'])}) × 6 ÷ {D} = {f(x['akr'])}; imbalan kerja {f(x['imb'])}; provisi {f(x['prov'])}.")
    w()
    w(f"Persediaan = bahan {f(x['pers_b'])} + E11 (tanah cadangan + pengembangan + RE − NRV) {f(x['pers11'])} = {f(x['pers'])}. "
      f"Aset operasi lain E11 {f(x['oa11'])}; E5 {f(x['oa5'])}. Liabilitas operasi lain E11 {f(x['ol11'])}; E5 {f(x['ol5'])}.")
    w(f"**Aset modal kerja {f(x['mka'])}**; **liabilitas modal kerja {f(x['mkl'])}** (utang PPh dan saldo PPN bertanda di dalamnya).")
    w()
    w('### Arus kas dan neraca (K-102, K-103)')
    w(f"- Operasi = laba bersih {f(x['lb'])} + penyusutan {f(x['peny_tot'])} + tangguhan {f(x['b_tangguh'])} − laba pelepasan {f(x['laba_lepas'])} "
      f"− kenaikan aset MK ({f(x['mka'])} − {f(x['mka0'])}) + kenaikan liabilitas MK ({f(x['mkl'])} − {f(x['mkl0'])}) − pengukuran kembali {f(x['ukur'])} = **{f(x['op'])}**")
    w(f"- Investasi = hasil jual {f(x['hasil'])} − belanja modal {f(x['capex'])} − properti investasi {f(rv['perolehan'])} = **{f(x['inv'])}**")
    w(f"- Pendanaan sebelum rekening koran = − angsuran {f(x['angs'])} − pokok sewa {f(x['pokok_sewa'])} = **{f(x['fin0'])}**; kas sebelum rekening koran {f(x['kas_pre'])} "
      f"(minimum {f(x['kas_min'])}) → rekening koran {f(x['rv'])}; pendanaan **{f(x['fin'])}**")
    w(f"- Kas akhir = {f(x['kas0'])} + {f(x['op'] + x['inv'] + x['fin'])} = **{f(x['kas'])}**")
    w(f"- Jumlah aset = kas + aset MK + aset tetap neto {f(x['fa_h'] - x['fa_ak'])} + AdP {f(x['adp'])} + hak guna {f(x['rou'])} + properti investasi {f(rv['prop'])} "
      f"+ pajak tangguhan {f(x['dta'])} = **{f(x['aset'])}**")
    w(f"- Jumlah liabilitas = liabilitas MK + pinjaman {f(sum(x['pinj'].values()))} + liabilitas sewa {f(x['liab_sewa'])} = **{f(x['liab'])}**")
    w(f"- Ekuitas = modal {f(x['modal'])} + saldo laba {f(x['sl'])} + OCI {f(x['akum_oci'])} = **{f(x['ek'])}**; selisih aset − liabilitas − ekuitas = {f(x['aset'] - x['liab'] - x['ek'])}")
    w()

w(f'## {3 + len(T)}. Pemeriksaan identitas')
w()
chk = periksa()
w(f'{len(chk)} identitas diperiksa (neraca seimbang tiap bulan dan pembuka, kas awal + arus kas bersih = kas akhir, mutasi semua saldo engine menutup, '
  'pool E5 dan E11 habis teralokasi ditambah beban menganggur/tidak terserap, biaya bersama terserap 100%, biaya proyek teralokasi habis ke tipe, '
  'bunga dikapitalisasi terbagi habis); semua bernilai nol.')
w()
w(f'## {4 + len(T)}. Akun TB (`AKUN:` di kunci.csv)')
w()
w('Debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari. Isi akun yang didefinisikan O.1: HPP = bahan pemeliharaan gedung yang dipakai E5; '
  'KAPITALISASI_BIAYA = minus overhead proyek E11 yang dikapitalisasi; KAPITALISASI_BUNGA = minus bunga dikapitalisasi; BUNGA_BANK dan K15_OVH_* penuh; '
  'K15_HPP_OVH_IDLE dan IDLE mencatat ulang biaya yang sudah ada menurut sifat.')
w()
for t in T:
    e = E11[t]
    w(f"- {t}, arus bulan itu: bahan dipakai {' + '.join(f(CO5[t]['bahan_z'][z]) for z in TZ)}; overhead dikapitalisasi {' + '.join(f(e['ovh_kap'][r]) for r in R_)}; "
      f"bunga pinjaman {f(e['bunga_tot'])}, dikapitalisasi {f(e['bkap_tot'])}; pool 5 sampai 8 E11 {' + '.join(f(e['pool'][gg]) for gg in G11[4:])}.")
w()
ku_ = {(r['pos'], r['periode']): int(r['nilai']) for r in rd(OUT + '/kunci.csv')}
w('| Akun | ' + ' | '.join(T) + ' |')
w('|---|' + '---|' * len(T))
for k_ in dict.fromkeys(q for q, _ in ku_):
    if k_.startswith('AKUN:'):
        w(f"| {k_[5:]} | " + ' | '.join(f'{ku_[k_, t]:,}'.replace(',', '.') for t in T) + ' |')
w()
w('Kontrol O.1 (pecahan penuh, di `tulis.py`): jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE + saldo K15_HPP_OVH_IDLE. Keduanya lulus tiap bulan. '
  'Biaya SDM, penyusutan, pool dan energi E5, dan amortisasi insentif penyewa ikut dihitung di kontrol, tetapi akunnya tidak ditulis di kunci.')
w()
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
