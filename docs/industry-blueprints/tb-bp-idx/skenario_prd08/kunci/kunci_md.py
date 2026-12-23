# Membangkitkan KUNCI.md PRD-08 dari hitung.py (hitung tangan penyusun kunci): rumus aritmetika di samping angkanya.
exec(open('/home/claude/skenario_prd08/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def tri(fn, d=0): return ' / '.join(f(fn(t), d) for t in T)

w('# KUNCI PRD-08: tambak udang dan ikan terpadu dengan pabrik pembekuan (REKAAN)')
w()
w('Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-08, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, '
  'dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan pola lapis umum dari contoh PRD-01. '
  'Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. Semua angka rekaan.')
w()
w('Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` yang dibulatkan ke rupiah, dan `kunci_rinci.csv` ditulis 6 desimal. '
  'Angka di dokumen ini ditampilkan dengan pemisah ribuan titik dan desimal koma. Skrip: `/home/claude/skenario_prd08/kunci/hitung.py` '
  '(hitung), `tulis.py` (kunci.csv dan kunci_rinci.csv), `kunci_md.py` (dokumen ini). Tafsiran ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah entitas rekaan memiliki tambak dan pabrik pembekuan dalam satu badan usaha. **Tambak (E4)** memelihara tiga kohort: '
  'udang intensif (dipanen habis Januari, ditebar ulang Februari di 3 ha dengan 120 ekor/m²), udang tradisional (ditebar Januari di 15 ha '
  'dengan 12 ekor/m², dipanen 15% Maret), dan ikan (dipanen 40% Januari, habis Februari, ditebar ulang Maret di 2 ha). Hasil panen segar '
  'dijual ke pasar segar dan pengepul atau diserahkan ke pabrik sendiri pada biaya rata-rata per kg. **Pabrik (E3)** mengolah udang dan ikan '
  'segar dari tambak sendiri dan pemasok lewat empat tahap (cuci dan potong kepala atau kupas, sortir ukuran, pembekuan, glazing dan kemas) '
  'menjadi empat produk beku untuk pembeli ekspor dan distributor dalam negeri, dengan produk ikutan kepala dan kulit udang serta tulang dan kepala ikan.')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Upah naik 5% di Januari; inflasi 0,5% per bulan. Volume beku Februari menekan tahap pembekuan '
  'di atas kapasitas shift dasar sehingga satu shift tambahan dibuka (Rp30 jt × indeks upah). Januari berjalan di bawah kapasitas normal di kedua engine '
  '(beban kapasitas menganggur). Kincir dan pompa tambak baru dibangun Januari dan Februari, siap pakai Februari; cold storage disewa mulai Februari; '
  'truk berpendingin dijual Maret; THR dibayar Maret; dividen Rp1 miliar Maret. Biaya SDM langsung, tidak langsung, staf, dan penyusutan PABRIK dibagi '
  '25% ke tambak dan 75% ke pabrik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender dan indeks (K-05, K-07)')
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'], [[t, DAYS[t], HK[t], n(IINF[t], 9), n(IUPAH[t])] for t in T])
w('Semua input skenario (L1.17) kosong, tanpa valas. Porsi biaya bersama E4 = ' + n(PB4) + ', E3 = ' + n(PB3) + '.')
w()
w('### E4: kohort, kelas kolam, bahan')
rows = []
for h in H:
    rows.append([h, KOLAM[h], ' / '.join(f(V('L3.PRD08.LUAS_KOLAM', t, h=h), 0) for t in T), n(V('L3.PRD08.KEPADATAN', h=h)),
                 pc(V('L3.PRD08.BENUR_DITOLAK_PCT', h=h)), ' / '.join(pc(V('L3.PRD08.MORT_BULANAN', t, h=h)) for t in T),
                 ' / '.join(pc(V('L3.PRD08.CULL_PANEN_DINI', t, h=h)) for t in T), ' / '.join(n(V('L3.PRD08.PORSI_PANEN_KOLAM', t, h=h)) for t in T),
                 ' / '.join(n(V('L3.PRD08.ADG_G', t, h=h)) for t in T), ' / '.join(n(V('L3.PRD08.FCR_RENCANA', t, h=h)) for t in T),
                 n(V('L3.PRD08.ABW_BENUR_G', h=h)), n(V('L3.PRD08.UMUR_PL', h=h)), f(V('L3.PRD08.HARGA_BENUR', h=h), 0)])
tb(['Kohort', 'Kelas kolam', 'Luas tebar Jan/Feb/Mar (m²)', 'Kepadatan', 'Ditolak tiba', 'Mortalitas', 'Dibuang', 'Porsi panen', 'ADG g/hari', 'FCR', 'Benur g', 'Umur tebar', 'Harga benur'], rows)
tb(['Kohort', 'Populasi awal', 'Umur awal', 'Bobot awal (kg)', 'Aset biologis awal', 'Obat kg/ekor-hari', 'Jam orang/ekor-hari', 'Kapur kg/m²', 'Porsi bulan'],
   [[h, f(S0('L2.E4.POP', h=h), 0), n(S0('L2.E4.UMUR', h=h)), n(S0('L2.E4.BOBOT', h=h)), f(S0('L2.E4.BIO_BIAYA', h=h), 0),
     n(V('L3.PRD08.OBAT_EKOR_HARI', h=h), 8), n(V('L3.PRD08.JAM_ORANG_KOLAM', h=h), 8),
     n(V('L3.PRD08.PERSIAPAN_M2', h=h, m='kapur dan probiotik persiapan')), n(V('L2.E4.PORSI_BULAN', h=h))] for h in H])
tb(['Kelas kolam', 'Jumlah kolam', 'Kapasitas ekor/kolam', 'Hari kosong Jan/Feb/Mar', 'Teknisi per kolam', 'Jam per orang per hari'],
   [[s, n(V('L3.PRD08.JML_KOLAM', s=s)), f(V('L3.PRD08.KAP_EKOR_KOLAM', s=s), 0), ' / '.join(n(V('L3.PRD08.KOSONG_KOLAM', t, s=s)) for t in T),
     n(V('L3.PRD08.ORANG_PER_KOLAM', s=s)), n(V('L2.E4.JAM_ORANG_HARI', s=s))] for s in S4])
tb(['Bahan tambak', 'Harga Jan/Feb/Mar', 'Hari stok', 'Selisih pakai', 'Stok awal', 'Saldo awal'],
   [[m, ' / '.join(f(V(HARGA4_ID[m], t), 0) for t in T), n(V('L3.PRD08.DIO_BAHAN_TAMBAK', m=m)), pc(V('L2.E4.SELISIH_PAKAI', m=m)),
     f(S0('L2.E4.STOK_UNIT', m=m), 0), f(S0('L2.E4.SALDO_BAHAN', m=m), 0)] for m in M4])
tb(['Hasil panen', 'Harga pasar Jan/Feb/Mar', 'Susut pengolahan', 'Hari stok', 'Susut stok', 'Stok awal kg', 'Saldo awal'],
   [[p, ' / '.join(f(V('L3.PRD08.HARGA_PASAR_SEGAR', t, p=p), 0) for t in T), pc(V('L2.E4.SUSUT_PROSES', p=p)), n(V('L3.PRD08.DIO_HASIL_SEGAR', p=p)),
     pc(V('L3.PRD08.SUSUT_HASIL_SEGAR', p=p)), f(S0('L2.E4.STOK_KG', p=p), 0), f(S0('L2.E4.SALDO_HASIL', p=p), 0)] for p in P4])
w('Porsi kanal panen ke `pabrik pengolahan sendiri` (dipakai apa adanya, 34 angka desimal di masukan): ' +
  '; '.join(f'{p}: ' + ' / '.join(n(V('L3.PRD08.PORSI_KANAL_PANEN', t, p=p, c=CINT), 12) for t in T) for p in P4) +
  '. Potongan kanal pasar 1%. Ekor dibuang kohort intensif: 80% dijual pada Rp38.000/kg. '
  f'Pool E4: aerator 48 unit × 0,75 kW × 620 jam × Rp1.450 = {f(E4[T[0]]["listrik_dasar0"], 0)} (dasar listrik dan aerasi); '
  'pemeliharaan kolam 15 jt, sanitasi 8 jt, rumah tangga 6 jt, laboratorium 5 jt, asuransi 3 jt; tarif kegiatan listrik 0,06 dan sanitasi 0,03 per ekor-hari; '
  'porsi variabel SDM TL 20%, listrik 60%, sanitasi 40%; utilisasi normal 65%.')
w()
w('### E3: produk, tahap, bahan')
tb(['Produk', 'Kanal', 'Volume Jan/Feb/Mar (kg)', 'Harga', 'Potongan', 'Klaim', 'Retur'],
   [[p, c, ' / '.join(f(VOL3[t][(p, c)], 0) for t in T), f(V('L3.PRD08.HARGA_JUAL_BEKU', p=p, c=c), 0), pc(V('L3.PRD08.POTONGAN_MUTU', p=p, c=c)),
     pc(V('L2.E3.KLAIM_PCT', p=p, c=c)), pc(V('L2.E3.RETUR_PCT', p=p, c=c))] for p in P3 for c in C3])
tb(['Produk', 'Rendemen cuci / sortir / beku / glazing', 'Hari stok jadi', 'Susut cold', 'Glazing', 'Karton/kg', 'Luas', 'Koef. ikutan', 'Stok jadi awal', 'Saldo jadi awal', 'WIP awal'],
   [[p, ' / '.join(n(REND[(p, s)]) for s in S3), n(V('L3.PRD08.DIO_JADI_L3', p=p)), pc(V('L3.PRD08.SUSUT_COLD', p=p)), pc(V('L3.PRD08.GLAZING_PCT', p=p)),
     n(V('L3.PRD08.KARTON_PER_KG', p=p)), n(V('L2.E3.LUAS_PRODUK', p=p)), n(sum(V('L3.PRD08.KOEF_IKUTAN_TAHAP', p=p, b=b, s=CUCI) for b in B3)),
     f(S0('L2.E3.STOK_JADI_UNIT', p=p), 0), f(S0('L2.E3.SALDO_JADI', p=p), 0), f(S0('L2.E3.SALDO_WIP', p=p), 0)] for p in P3])
tb(['Tahap', 'Lini', 'Shift', 'Jam/shift', 'Henti', 'Basis upah', 'Tarif borongan', 'Shift cadangan'],
   [[s, n(V('L3.PRD08.LINI_TAHAP', s=s)), n(V('L3.PRD08.SHIFT_TAHAP', s=s)), n(V('L3.PRD08.JAM_SHIFT_TAHAP', s=s)), pc(V('L3.PRD08.HENTI_TAHAP', s=s)),
     BASIS[s], f(V('L3.PRD08.TARIF_BORONG_TAHAP', s=s), 0), n(V('L2.E3.SHIFT_CADANGAN', s=s))] for s in S3])
tb(['Bahan pabrik', 'Hari stok', 'Selisih pakai', 'Stok awal', 'Saldo awal', 'Harga Jan/Feb/Mar (hasil K-25)'],
   [[m, n(V('L3.PRD08.DIO_BAHAN_PABRIK', m=m)), pc(V('L2.E3.SELISIH_PAKAI', m=m)), f(S0('L2.E3.STOK_UNIT', m=m), 0), f(S0('L2.E3.SALDO_BAHAN', m=m), 0),
     ' / '.join(f(BH3[t][m]['h'], 4) for t in T)] for m in M3])
w('Harga pemasok udang 78.000 / 78.000 / 80.000 ÷ (1 − 2%); ikan 23.000 ÷ (1 − 3%); karton 12.000; es 400; bahan tambak sendiri = biaya rata-rata per kg E4 bulan itu. '
  'Energi: listrik Rp1.450/kWh dan genset Rp4.800 × indeks inflasi. Pool E3 dasar: listrik 35 jt, air 12 jt, pemeliharaan mesin 15 jt, bangunan 5 jt, '
  'rumah tangga 6 jt, mutu 18 jt, asuransi 4 jt; tarif per jam mesin listrik 40.000, air 10.000, pemeliharaan mesin 15.000; kapasitas normal 85%.')
w()
w('### Lapis umum')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'THR awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, n(SD[T[0]][k]['hc']), f(V('L1.9.GAJI_POKOK', k=k), 0), f(V('L1.9.TUNJANGAN', k=k), 0), pc(V('L1.9.LEMBUR_PCT', k=k)),
     f(S0('L1.9.UTANG_THR', k=k), 0), f(S0('L1.9.UTANG_GAJI', k=k), 0), f(S0('L1.9.UTANG_BPJS', k=k), 0)] for k in K])
w('Tarif jam harian Rp22.000; BPJS Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt); hari bayar gaji 5, BPJS 10; THR bulan 3, bonus bulan 12. '
  'Imbalan kerja 12 jt per bulan; pesangon 15 jt Februari. Beban umum dasar: sewa kantor 15 jt, jasa profesional 25 jt, ATK 3 jt; promosi 20 jt; listing distributor 15 jt. '
  'Ongkos kirim per kg: ekspor 1.800, distributor 900, pasar 250; komisi ekspor 1%; hari piutang 45 / 21 / 0 / 3; cadangan 0,5% / 1% / 0 / 0,5%; '
  'kena PPN hanya distributor. PPN 11%, porsi PPN masukan 15%, PPh 22%, koreksi 5 jt/bulan, PPh 25 Rp60 jt/bulan. Hari utang bahan 7, utang lain 20, akrual 5. '
  'Kredit investasi Rp6 miliar 11% angsuran 100 jt/bulan; rekening koran Rp1,5 miliar 13%, plafon 6 miliar, kas minimum 2,5 miliar. '
  'Pendapatan bunga 1,5 jt/bulan; lain-lain 3 jt Februari; dividen 1 miliar Maret; biaya dibayar di muka 60 jt Januari, masa 12 bulan (saldo awal 30 jt juga ÷ 12).')
w()
tb(['Aset', 'Tujuan', 'Umur', 'Nilai sisa', 'Mulai', 'Harga awal', 'Akum awal', 'Catatan'],
   [[a, AS[a]['tuj'], AS[a]['umur'], f(AS[a]['sisa'], 0), AS[a]['tgl'] or AS[a]['siap'], f(S0('L1.11.HARGA', a=a), 0), f(S0('L1.11.AKUM', a=a), 0),
     ('capex 300 jt Jan + 200 jt Feb, siap Feb' if AS[a]['siap'] else ('dilepas Maret, hasil 480 jt' if AS[a]['lepas'] else ''))] for a in A])

# ---------------------------------------------------------------- 3. E4
w('## 3. Engine tambak (E4) per bulan')
w()
for t in T:
    D = DAYS[t]; k4 = KAP4[t]; e4 = E4[t]
    w(f'### {NB[t]} 2027 (E4)')
    w()
    w('**Populasi (K-119, K-120, K-121).**')
    rows = []
    for h in H:
        x = POP[t][h]
        rows.append([h, f(x['pop0'], 2), f'{f(x["luas"],0)} × {n(x["kep"])} = {f(x["masuk"],0)}', f(x['tersedia'], 2),
                     f'{f(x["masuk"],0)}×{n(x["tolak"])} + {f(x["tersedia"],2)}×{n(x["mort"])} = {f(x["mati"],2)}', f(x['buang'], 2), f(x['panen'], 2),
                     f(x['pop1'], 2), f'[{f(x["pop0"],2)} + ({f(x["masuk"],0)} − {f(x["mati"],2)} − {f(x["buang"],2)} − {f(x["panen"],2)}) × {n(x["pb"])}] × {D} = {f(x["eh"],2)}',
                     n(x['bobot'], 8), f'{f(x["panen"],2)} × {n(x["bobot"],8)} = {f(x["panen_kg"],4)}'])
    tb(['Kohort', 'Populasi awal', 'Ekor masuk', 'Tersedia', 'Mati', 'Dibuang', 'Dipanen', 'Populasi akhir', 'Ekor-hari', 'Bobot akhir (kg)', 'Panen kg'], rows)
    w(f'Kapasitas ekor-hari: ' + '; '.join(f'{s} {f(k4["kap"][s],0)}' for s in S4) + f'. Utilisasi = {f(k4["eh_tot"],2)} ÷ {f(sum(k4["kap"].values()),0)} = **{n(k4["util"],6)}**; '
      f'faktor serap = min(1; {n(k4["util"],6)} ÷ 0,65) = **{n(k4["fs"],6)}**.')
    w()
    w('Jam orang (K-123a): ' + '; '.join(f'{s}: butuh {f(k4["butuh"][s],2)}, tersedia {f(k4["sedia"][s],2)}, kurang **{f(k4["kurang"][s],4)}**' for s in S4) +
      f'. Upah harian E4 = {f(sum(k4["kurang"].values()),4)} × 22.000 × {n(IUPAH[t])} = **{f(k4["upah"],2)}**.')
    w()
    w('**Bahan tambak (K-124..K-127).**')
    tb(['Bahan', 'Pakai per kohort (int / trad / ikan)', 'Pakai total', 'Target', 'Dibeli', 'Harga', 'Pembelian Rp', 'Harga rata-rata', 'Stok akhir', 'Saldo akhir'],
       [[m, ' / '.join(f(USE4[t][(h, m)], 3) for h in H), f(BH4[t][m]['use'], 3), f'{f(BH4[t][m]["use_n"],3)} × {n(V("L3.PRD08.DIO_BAHAN_TAMBAK", m=m))} ÷ {D} = {f(BH4[t][m]["target"],3)}',
         f(BH4[t][m]['beli'], 3), f(BH4[t][m]['h'], 0), f(BH4[t][m]['beli_rp'], 2), f'({f(BH4[t][m]["sv"],0)} + {f(BH4[t][m]["beli_rp"],2)}) ÷ ({f(BH4[t][m]["sq"],3)} + {f(BH4[t][m]["beli"],3)}) = {f(BH4[t][m]["avg"],4)}',
         f(BH4[t][m]['eq'], 3), f(BH4[t][m]['ev'], 2)] for m in M4])
    w('Pakan per ekor-hari = FCR × ADG ÷ 1.000, × 1,03; obat = isian per ekor-hari; kapur = luas-dosis ÷ kepadatan per ekor masuk bruto.')
    w()
    w('**Pool overhead E4 (K-129..K-132).**')
    tb(['Pool', 'Nilai pool', 'Variabel', 'Tetap', 'Tetap terserap', 'Basis'],
       [[g, f(e4['pool'][g], 2), f(e4['var'][g], 2), f(e4['tet'][g], 2), f(e4['serap'][g], 2),
         {'SDM tidak langsung': 'jam orang', 'staf tambak': 'jam orang', 'penyusutan tambak': 'luas tebar', 'listrik dan aerasi': 'ekor-hari',
          'pemeliharaan kolam': 'luas tebar', 'sanitasi dan biosekuriti': 'ekor-hari', 'rumah tangga tambak': 'jam orang',
          'laboratorium kualitas air': 'panen kg', 'asuransi tambak': 'ekor-hari'}[g]] for g in G4])
    w(f'Pool 1 = SDM TIDAK_LANGSUNG {f(SD[t]["TIDAK_LANGSUNG"]["tot"],2)} × 0,25; pool 2 = SDM STAF_PABRIK {f(SD[t]["STAF_PABRIK"]["tot"],2)} × 0,25; '
      f'pool 3 = penyusutan PABRIK {f(PENY_PABRIK[t],2)} × 0,25; pool 4 = {f(e4["listrik_dasar0"],0)} × {n(IINF[t],9)}. '
      f'Bagian mengikuti kegiatan: listrik 0,06 × {f(k4["eh_tot"],2)} × {n(IINF[t],9)} = {f(e4["gerak"]["listrik dan aerasi"],2)}; '
      f'sanitasi 0,03 × ... = {f(e4["gerak"]["sanitasi dan biosekuriti"],2)}. Beban kapasitas menganggur E4 = Σ tetap × (1 − faktor serap) = **{f(e4["idle"],2)}**.')
    w()
    w(f'**Biaya kohort dan aset biologis (K-133..K-135).** Upah langsung E4 = SDM LANGSUNG {f(SD[t]["LANGSUNG"]["tot"],2)} × 0,25 = {f(e4["upah_tot"],2)}, dibagi menurut jam orang.')
    rows = []
    for h in H:
        c = e4['co'][h]; x = POP[t][h]
        rows.append([h, f(c['bahan'], 2), f(c['upah'], 2), f'{f(c["ovh_alok"],2)} + {f(c["ovh_gerak"],2)} = {f(c["ovh"],2)}', f(c['biaya'], 2), f(c['benur'], 2),
                     f'{f(c["bio0"],2)} + {f(c["benur"],2)} + {f(c["kapital"],2)} = {f(c["tersedia"],2)}',
                     f'÷ ({f(x["pop0"],2)} + {f(x["masuk"],0)}) = {n(c["cpe"],6)}', f(c['mati_rp'], 2), f(c['panen_rp'], 2), f(c['bio1'], 2), f(c['afkir'], 2)])
    tb(['Kohort', 'Bahan', 'Upah langsung', 'Overhead', 'Biaya kohort', 'Benur', 'Biaya tersedia', 'Biaya per ekor', 'Beban kematian', 'Biaya dipanen', 'Aset biologis akhir', 'Jual ekor dibuang'], rows)
    w('**Persediaan hasil panen dan pendapatan (K-136a, K-136b, K-110..K-113).**')
    rows = []
    for p in P4:
        hp = e4['hp'][p]
        rows.append([p, f(hp['q0'], 3), f(hp['kgm'], 3), f(hp['target'], 3), f(hp['susut'], 3),
                     f'{f(hp["q0"],3)} + {f(hp["kgm"],3)} − {f(hp["target"],3)} − {f(hp["susut"],3)} = {f(hp["jual"],3)}',
                     f'({f(hp["v0"],2)} + {f(hp["rpm"],2)}) ÷ ({f(hp["q0"],3)} + {f(hp["kgm"],3)}) = {f(hp["avg"],4)}', f(hp['hpp'], 2), f(hp['susut_rp'], 2), f(hp['v1'], 2)])
    tb(['Produk', 'Stok awal', 'Kg masuk', 'Target', 'Susut', 'Volume jual', 'Biaya rata-rata (= harga transfer)', 'Beban pokok', 'Beban susut', 'Saldo akhir'], rows)
    rows = []
    for p in P4:
        for c in C4:
            k_ = e4['hp'][p]['kanal'][c]
            rows.append([p, c, f(k_['vol'], 4), f(k_['h'], 4), f(k_['kot'], 2), f(k_['pot'], 2), f(k_['neto'], 2)])
    tb(['Produk', 'Kanal', 'Kg', 'Harga', 'Kotor', 'Potongan', 'Neto'], rows)
    w(f'Penjualan internal = **{f(e4["internal"],2)}**. Beban pokok E4 = hasil {f(e4["hpp_hasil"],2)} + menganggur {f(e4["idle"],2)} + kematian {f(e4["mati"],2)} '
      f'+ susut {f(e4["susut"],2)} = **{f(e4["hpp"],2)}**. Pembelian E4 = bahan {f(e4["beli_bahan"],2)} + benur {f(e4["benur"],2)}. '
      f'Overhead tunai E4 (pool 4–9 + kegiatan) = {f(e4["pool_tunai"],2)}.')
    w()

# ---------------------------------------------------------------- 4. E3
w('## 4. Engine pabrik (E3) per bulan')
w()
for i, t in enumerate(T):
    D = DAYS[t]; c3 = CAP3[t]; e3 = E3[t]
    w(f'### {NB[t]} 2027 (E3)')
    w()
    w('**Rencana barang jadi dan alur massa (K-23, K-21).**')
    rows = []
    for p in P3:
        r_ = PR[t][p]
        rows.append([p, f(r_['awal'], 3), f(r_['jual'], 0), f'{f(r_["jual_n"],0)} × {n(V("L3.PRD08.DIO_JADI_L3", p=p))} ÷ {D} = {f(r_["target"],3)}', f(r_['hapus'], 3),
                     f'{f(r_["jual"],0)} + {f(r_["target"],3)} + {f(r_["hapus"],3)} − {f(r_["awal"],3)} = {f(r_["prod"],3)}', f(r_['akhir'], 3),
                     ' / '.join(f(r_['uin'][s], 3) for s in S3)])
    tb(['Produk', 'Stok awal', 'Jual', 'Target', 'Dihapus', 'Produksi', 'Stok akhir', 'Kg masuk cuci / sortir / beku / glazing'], rows)
    w('**Jam dan shift (K-20, K-22, K-22a, K-31).**')
    tb(['Tahap', 'Jam tersedia shift dasar', 'Jam mesin', 'Utilisasi', 'Jam orang', 'Shift dibuka', 'Biaya shift'],
       [[s, f(c3['avail'][s], 2), f(c3['jm_s'][s], 4), n(c3['util'][s], 6), f(c3['jo_s'][s], 4), int(c3['buka'][s]), f(c3['biaya_shift'][s], 2)] for s in S3])
    w(f'Utilisasi penentu {n(c3["umax"],6)}; faktor serap = min(1; {n(c3["umax"],6)} ÷ 0,85) = **{n(c3["fs"],6)}**. '
      f'Upah harian dan borongan E3 = (jam orang sortir {f(c3["up_jam"]/TARIF_JAM,4)} × 22.000 + borongan {f(c3["up_bor"],2)}) × {n(IUPAH[t])} = **{f(c3["upvar"],2)}**.')
    w()
    w('**Produk ikutan (K-23a, K-23b, K-15).**')
    tb(['Jenis', 'Stok awal', 'Terbentuk', 'Target', 'Terjual', 'NRV/kg', 'Rata-rata/kg', 'Beban pokok', 'Pendapatan', 'Beban olah', 'Saldo akhir'],
       [[b, f(IK[t][b]['su'], 3), f(IK[t][b]['bentuk'], 3), f(IK[t][b]['target'], 3), f(IK[t][b]['ju'], 3), f(IK[t][b]['nrv'], 0), f(IK[t][b]['avg'], 4),
         f(IK[t][b]['hpp'], 2), f(IK[t][b]['pdpt'], 2), f(IK[t][b]['olah'], 2), f(IK[t][b]['ev'], 2)] for b in B3])
    w('**Bahan pabrik (K-24..K-27).**')
    tb(['Bahan', 'Pakai', 'Target', 'Dibeli', 'Harga', 'Pembelian Rp', 'Harga rata-rata', 'Stok akhir', 'Saldo akhir'],
       [[m, f(BH3[t][m]['use'], 4), f(BH3[t][m]['target'], 4), f(BH3[t][m]['beli'], 4), f(BH3[t][m]['h'], 4), f(BH3[t][m]['beli_rp'], 2),
         f(BH3[t][m]['avg'], 4), f(BH3[t][m]['eq'], 4), f(BH3[t][m]['ev'], 2)] for m in M3])
    w('**Pool overhead E3 (K-29..K-32).**')
    tb(['Pool', 'Nilai pool', 'Variabel', 'Tetap', 'Tetap terserap'],
       [[g, f(e3['pool'][g], 2), f(e3['var'][g], 2), f(e3['tet'][g], 2), f(e3['serap'][g], 2)] for g in G3])
    w(f'Bagian mengikuti kegiatan: ' + '; '.join(f'{g} {f(e3["gerak"][g],2)}' for g in E3POOL_TARIF) + f' (tarif × jam mesin {f(c3["jm_tot"],4)} × {n(IINF[t],9)}). '
      f'Beban kapasitas menganggur E3 = **{f(e3["idle"],2)}**. Upah langsung E3 = SDM LANGSUNG × 0,75 = {f(e3["upah_tot"],2)}.')
    w()
    w('**Biaya produksi, barang jadi, beban pokok (K-33..K-37).**')
    rows = []
    for p in P3:
        c = e3['co'][p]; r_ = PR[t][p]
        rows.append([p, f(c['bahan'], 2), f(c['upah'], 2), f(c['en']['tot'], 2), f(c['ovh'], 2), f(c['kredit'], 2), f(c['biaya'], 2),
                     f'{f(c["biaya"],2)} + {f(c["wip0"],2)} − {f(c["wip1"],2)} = {f(c["sel"],2)}',
                     f'({f(c["fg0"],2)} + {f(c["sel"],2)}) ÷ ({f(r_["awal"],3)} + {f(r_["prod"],3)}) = {f(c["cpp"],4)}', f(c['hpp'], 2), f(c['afk'], 2), f(c['fg1'], 2)])
    tb(['Produk', 'Bahan', 'Upah', 'Energi', 'Overhead', 'Kredit ikutan', 'Biaya produksi', 'Biaya selesai', 'Biaya per kg', 'Beban pokok', 'Susut cold', 'Saldo jadi akhir'], rows)
    rows = [[p, c, f(e3['rev'][(p, c)]['v'], 0), f(e3['rev'][(p, c)]['kot'], 2), f(e3['rev'][(p, c)]['pot'], 2), f(e3['rev'][(p, c)]['kl'], 2),
             f(e3['rev'][(p, c)]['ret'], 2), f(e3['rev'][(p, c)]['neto'], 2)] for p in P3 for c in C3]
    tb(['Produk', 'Kanal', 'Kg', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'], rows)
    w(f'Beban pokok E3 = produk {f(e3["hpp_p"],2)} + menganggur {f(e3["idle"],2)} + susut cold {f(e3["afk"],2)} + ikutan {f(e3["hpp_ik"],2)} = **{f(e3["hpp"],2)}**. '
      f'Overhead tunai E3 = pool 4–10 + kegiatan {f(e3["pool_tunai"],2)} + energi {f(e3["energi"],2)}.')
    w()

# ---------------------------------------------------------------- 5. lapis umum
w('## 5. Lapis umum per bulan')
w()
for t in T:
    x = R[t]; D = DAYS[t]
    w(f'### {NB[t]} 2027')
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji (× (1+lembur))', 'Upah harian', 'THR', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'THR akhir'],
       [[k, f(SD[t][k]['dasar'], 0), f(SD[t][k]['gaji'], 2), f(SD[t][k]['harian'], 2), f(SD[t][k]['thr'], 2), f(SD[t][k]['bpjs'], 2), f(SD[t][k]['tot'], 2),
         f(SD[t][k]['ug'], 2), f(SD[t][k]['ub'], 2), f(SD[t][k]['thr_ak'], 2)] for k in K])
    L_ = SD[t]['LANGSUNG']
    w(f'Upah harian LANGSUNG = E3 {f(L_["e3v"],2)} + shift {f(L_["e3s"],2)} + E4 {f(L_["e4v"],2)} = {f(L_["harian"],2)}.')
    w()
    w('| Langkah | Hitungan | Nilai |')
    w('|---|---|---|')
    def row(a, b, c): w(f'| {a} | {b} | {f(c, 2)} |')
    e3 = E3[t]; e4 = E4[t]
    row('Pendapatan bersih', f'neto kanal {f(sum(x["neto_c"].values()),2)} + ikutan {f(e3["pd_ik"],2)} + ekor dibuang {f(e4["afkir"],2)} − internal {f(x["internal"],2)}', x['pend'])
    row('Beban pokok', f'E3 {f(e3["hpp"],2)} + E4 {f(e4["hpp"],2)} − internal {f(x["internal"],2)}', x['hpp'])
    row('Laba kotor', 'pendapatan − beban pokok', x['pend'] - x['hpp'])
    row('Beban penjualan', f'kirim {f(x["kirim"],2)} + komisi {f(x["komisi"],2)} + promosi {f(x["promosi"],2)} + listing {f(x["listing"],2)} + SDM JUAL {f(SD[t]["JUAL"]["tot"],2)} '
        f'+ penyusutan JUAL {f(x["peny_jual"],2)} + kerugian piutang {f(x["bck"],2)} + olah ikutan {f(x["jual_engine"],2)}', x['bj'])
    row('Beban umum', f'beban umum tunai {f(x["ga_tot"],2)} + SDM UMUM {f(SD[t]["UMUM"]["tot"],2)} + penyusutan UMUM {f(x["peny_umum"],2)} + imbalan {f(x["imbal"],2)} + amortisasi {f(PP[t]["amort"],2)}', x['bu'])
    row('Lain-lain', f'laba pelepasan {f(x["laba_lepas"],2)} + input {f(x["lain_in"],2)}', x['lain'])
    row('Laba usaha', 'laba kotor − beban penjualan − beban umum + lain-lain', x['ebit'])
    row('Penyusutan total', f'register {f(x["peny_reg"],2)} + hak guna {f(LS[t]["peny"],2)}', x['peny_tot'])
    row('EBITDA', 'laba usaha + penyusutan total', x['ebitda'])
    row('Beban keuangan', f'bunga KI {f(x["bunga"][KI],2)} + bunga RK {f(x["bunga"][RK],2)} + bunga sewa {f(LS[t]["bunga"],2)} − pendapatan bunga {f(x["pdpt_bunga"],2)}', x['keu'])
    row('Laba sebelum pajak', 'laba usaha − beban keuangan', x['lsp'])
    row('PPh tahun berjalan', f'max(0; {f(x["pkp"],2)}) × 22%', x['pph_ytd'])
    row('Beban PPh bulan ini', 'PPh tahun berjalan − bulan lalu', x['pph'])
    row('Laba bersih', 'laba sebelum pajak − pajak', x['lb'])
    row('PPN keluaran', f'(distributor {f(x["dasar_c"]["distributor dalam negeri"],2)} + sampingan {f(x["pd_samp"],2)}) × 11%', x['ppn_k'])
    row('Dasar pembelian non-bahan', f'beban umum tunai {f(x["ga_tot"],2)} + overhead tunai {f(x["ovh_tunai"],2)} + kirim + promosi + listing + olah ikutan', x['dasar_lain'])
    row('PPN masukan', f'(pembelian bersih {f(x["beli_bersih"],2)} + non-bahan {f(x["dasar_lain"],2)} + capex {f(x["capex"],2)}) × 11% × 15%', x['ppn_m'])
    row('Setoran PPN', 'saldo kurang bayar bulan lalu', x['setor'])
    row('Saldo PPN', f'{f(x["ppn_awal"],2)} + keluaran − masukan − setoran', x['ppn_akhir'])
    row('Utang PPh', f'{f(x["pph_awal"],2)} + beban − PPh 25 {f(x["pph25"],2)}', x['pph_akhir'])
    row('Piutang usaha', ' + '.join(f'{c} {f(x["piut"][c],2)}' for c in C), sum(x['piut'].values()))
    row('Cadangan kerugian', f'akhir {f(sum(x["ckpn"].values()),2)} (awal {f(x["ckpn0"],2)})', sum(x['ckpn'].values()))
    row('Persediaan', f'E3 {f(e3["pers"],2)} + bahan tambak {f(e4["pers_b"],2)} + hasil panen {f(e4["pers_h"],2)}', x['pers'])
    row('Aset biologis', 'jumlah saldo kohort', e4['bio'])
    row('Biaya dibayar di muka', f'{f(PP[t]["awal"],2)} + {f(PP[t]["bayar"],2)} − {f(PP[t]["amort"],2)}', x['prepaid'])
    row('Aset modal kerja', 'piutang − cadangan + persediaan + aset biologis + dibayar di muka', x['mka'])
    row('Utang usaha bahan', f'{f(x["beli_bersih"],2)} × 1,0165 × 7 ÷ {D}', x['ub'])
    row('Utang lain-lain', f'{f(x["dasar_lain"],2)} × 1,0165 × 20 ÷ {D}', x['ul'])
    row('Akrual', f'({f(x["ga_tot"],2)} + {f(x["ovh_tunai"],2)}) × 5 ÷ {D}', x['akr'])
    row('Liabilitas imbalan', f'{f(x["imb0"],2)} + {f(x["imbal"],2)} − {f(x["pesangon"],2)}', x['imb'])
    row('Liabilitas modal kerja', 'utang bahan + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh (bertanda) + PPN (bertanda)', x['mkl'])
    row('Arus kas operasi', f'laba bersih + penyusutan {f(x["peny_tot"],2)} − laba pelepasan − Δ aset MK ({f(x["mka"]-x["mka0"],2)}) + Δ liab MK ({f(x["mkl"]-x["mkl0"],2)})', x['op'])
    row('Arus kas investasi', f'hasil pelepasan {f(x["hasil"],2)} − capex {f(x["capex"],2)}', x['inv'])
    row('Pendanaan sebelum rekening koran', f'− angsuran − pokok sewa {f(LS[t]["pokok"],2)} − dividen {f(x["dividen"],2)}', x['fin0'])
    row('Rekening koran (tarik + / lunas −)', f'kas sebelum revolver {f(x["kas_pre"],2)} vs kas minimum 2.500.000.000', x['rv'])
    row('Arus kas pendanaan', 'sebelum revolver + revolver', x['fin'])
    row('Kas akhir', f'{f(x["kas0"],2)} + operasi + investasi + pendanaan', x['kas'])
    row('Aset tetap neto + AdP + hak guna', f'harga {f(x["fa_h"],2)} − akum {f(x["fa_ak"],2)} + AdP {f(x["adp"],2)} + hak guna {f(x["rou"],2)}', x['fa_h'] - x['fa_ak'] + x['adp'] + x['rou'])
    row('Jumlah aset', 'kas + aset MK + aset tetap', x['aset'])
    row('Jumlah liabilitas', f'liab MK + KI {f(x["pin"][KI],2)} + RK {f(x["pin"][RK],2)} + liabilitas sewa {f(x["liab_sewa"],2)}', x['liab'])
    row('Ekuitas', f'modal {f(x["modal"],2)} + saldo laba {f(x["sl"],2)}', x['ek'])
    w()
    w(f'Pemeriksaan: aset − liabilitas − ekuitas = {n(x["aset"] - x["liab"] - x["ek"])}; kas metode langsung − kas = {n(x["kas_langsung"] - x["kas"])}.')
    w()

w('## 6. Aset tetap, sewa, biaya dibayar di muka')
w()
tb(['Bulan', 'Aset', 'Penyusutan', 'Harga akhir', 'Akum akhir', 'AdP akhir', 'Laba pelepasan'],
   [[t, a, f(FA[t][a]['peny'], 2), f(FA[t][a]['h'], 0), f(FA[t][a]['ak'], 2), f(FA[t][a]['adp'], 0), f(FA[t][a]['laba'], 2)] for t in T for a in A])
w(f'Sewa: nilai kini = 60.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(LS["2027-02"]["pv"],2)}; penyusutan hak guna = ÷ 24 = {f(LS["2027-02"]["peny"],2)} per bulan mulai Februari; '
  f'bunga Maret = {f(LS["2027-02"]["liab"],2)} × 1% = {f(LS["2027-03"]["bunga"],2)}.')
w()
w('## 7. Pemeriksaan sendiri')
w()
bad = [(t, nm, v) for t, nm, v in periksa() if abs(v) > F(1, 10**6)]
w(f'{len(periksa())} identitas diperiksa (neraca seimbang tiap bulan, kas tidak langsung = kas langsung, kas akhir = kas awal + arus kas bersih, '
  'pool habis teralokasi + beban menganggur di kedua engine, mutasi bahan, barang jadi, aset biologis, dan persediaan hasil menutup, porsi kanal menutup, '
  'transfer kg dan Rp E4 = E3); yang selisihnya di atas 10⁻⁶: ' + (str(bad) if bad else 'tidak ada') + '. '
  'Selisih transfer antar-engine hanya berorde 10⁻¹⁹ rupiah (akibat porsi kanal 34 desimal).')
w()
if L[-1] != '': w()
w('## 8. Akun TB BIAYA_DISERAP (O.2, revisi 11)')
w()
w('Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. '
  'Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.')
w()
DSR = {t: {'E3 upah langsung (K-33)': sum(E3[t]['co'][p]['upah'] for p in P3), 'E3 energi proses (K-28)': sum(E3[t]['co'][p]['en']['tot'] for p in P3),
            'E3 overhead per produk (K-32)': sum(E3[t]['co'][p]['ovh'] for p in P3),
            'E4 upah langsung (K-133)': sum(E4[t]['co'][h]['upah'] for h in H), 'E4 overhead per kohort (K-132)': sum(E4[t]['co'][h]['ovh'] for h in H)} for t in T}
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
