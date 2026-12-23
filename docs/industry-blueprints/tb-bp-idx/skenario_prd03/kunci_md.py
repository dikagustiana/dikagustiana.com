exec(open('/home/claude/skenario_prd03/hitung.py').read())
f = fmt
def pc(x): return f"{float(F(x))*100:.4g}%"
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
L = []
def w(s=''): L.append(s)

w('# KUNCI PRD-03: skenario rekaan pabrik roti dan makanan ringan')
w()
w('Disusun buta: hanya dari `KONTRAK.md`, `KEBIJAKAN.md`, `ISIAN-MINIMUM.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `spec-PRD-03.json`. '
  'Kunci akun TB diambil dari daftar akun (`kunci,nama,lapis,jenis`, tanpa rumus). Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca.')
w()
w('Angka di dokumen ini ditampilkan dengan 2 desimal (pemisah ribuan titik, desimal koma); hitungan dilakukan dengan presisi pecahan penuh (K-01) '
  'dan hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_prd03/hitung.py` (versi penyusun, bukan mesin).')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah pabrik roti dan makanan ringan rekaan berskala kecil. Satu lini produksi dengan tiga stasiun berurutan: **campur** (pekerja bulanan), '
  '**oven** (oven untuk roti, penggorengan untuk makanan ringan; pekerja harian dibayar per jam), dan **kemas** (pekerja borongan dibayar per pak). '
  'Dua produk: **roti tawar** (dipanggang, 400 g per pak, tanpa minyak goreng) dan **makanan ringan goreng** (100 g per pak, digoreng). '
  'Dua kanal: **ritel modern** (potongan dagang 10%, bayar 45 hari, retur lebih tinggi, ada biaya listing) dan **pasar tradisional** '
  '(potongan 5%, bayar 15 hari, komisi agen 2%, hanya 80% penjualan kena PPN).')
w()
w('Horizon Januari sampai Maret 2027, semua bulan BP. Februari volume turun 10%, Maret naik 10% dari Januari. Harga tepung naik dari Rp10.000 ke Rp10.500/kg mulai Februari. '
  'Upah naik 5% mulai Januari; inflasi 0,5% per bulan. Mesin kemas baru dibeli Januari (Rp100 jt) dan Februari (Rp50 jt), siap pakai Februari. '
  'Gudang barang jadi disewa mulai Februari (PSAK 116). Kendaraan distribusi lama dijual Maret dengan laba. THR dibayar Maret. '
  'Kas lebih di Januari dipakai melunasi rekening koran; dividen besar di Maret membuat kas turun di bawah minimum sehingga rekening koran ditarik lagi. '
  'Skenario dasar: semua input skenario (SKEN_*) kosong, tanpa valas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05)')
w('| Bulan | Hari kalender | Hari libur (termasuk Minggu) | Hari kerja |')
w('|---|---|---|---|')
for t in T: w(f'| {t} | {DAYS[t]} | {LIBUR[t]} | {DAYS[t]-LIBUR[t]} |')
w()
w('Inflasi 0,5% tiap bulan; kenaikan upah 5% diisi di Januari (K-07). Indeks inflasi: ' +
  ', '.join(f'{t} = {float(IINF[t]):.9f}' for t in T) + '. Indeks upah = 1,05 di ketiga bulan.')
w()
w('### Penjualan (K-10..K-16)')
w('| Produk | Kanal | Volume Jan / Feb / Mar (pak) | Harga daftar | Potongan dagang | Klaim | Retur | Biaya tarik retur/pak |')
w('|---|---|---|---|---|---|---|---|')
for (p, c), vs in VOL.items():
    w(f'| {p} | {c} | {" / ".join(f(v,0) for v in vs)} | {f(HARGA[(p,c)],0)} | {pc(TS[c])} | {pc(KLAIM.get((p,c),0))} | {pc(RETUR[(p,c)])} | {f(BRETUR[c],0)} |')
w()
w('Produk KW: porsi reject yang dijual roti 50% @ Rp3.000, makanan ringan 40% @ Rp2.000 (tunai, kena PPN penuh). '
  'Ongkos kirim/pak: ritel 300, pasar 200. Komisi: pasar 2% dari pendapatan neto. Promosi dasar Rp15 jt × indeks inflasi. Listing ritel Rp5 jt/bulan. '
  'Porsi kena PPN: ritel 100%, pasar 80%. Hari piutang: ritel 45, pasar 15. Cadangan kerugian: ritel 2%, pasar 3%.')
w()
w('### Produksi, kapasitas, upah langsung (K-20..K-23, K-33, K-52)')
w('Semua stasiun: 1 lini, 2 shift, 8 jam/shift. Waktu henti hanya oven 10%. Kapasitas normal 90%. Basis upah: campur BULANAN, oven JAM, kemas BORONG. '
  'Tarif jam harian Rp20.000 (dasar Des 2026), tarif borongan kemas Rp150/pak keluar (dasar Des 2026); keduanya × indeks upah 1,05.')
w()
w('| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk |')
w('|---|---|---|---|')
for (p, s), v in JM.items(): w(f'| {p} | {s} | {float(v)} | {float(JO[(p,s)])} |')
w()
w('| Produk | Reject oven | Reject kemas | Hari stok jadi | Kedaluwarsa gudang | Hari WIP | Luas (m²) |')
w('|---|---|---|---|---|---|---|')
for p in P: w(f'| {p} | {pc(REJ_OVEN[p])} | {pc(REJ_KEMAS[p])} | {DIOJ[p]} | {pc(KEDAL[p])} | {HARI_WIP[p]} | {LUAS[p]} |')
w()
w('### Resep dan bahan (K-24..K-27)')
for p in P:
    _, ppb = per_unit_adonan(p, 'tepung terigu')
    w(f'- **{p}**: adonan {BAB[p]} kg/batch, susut masak {pc(SUSUT[p])}, berat {BERAT[p]} g/pak, kelebihan berat {pc(OW[p])} '
      f'→ pak per batch = {BAB[p]} × (1 − {float(SUSUT[p])}) × 1.000 ÷ ({BERAT[p]} × {float(1+OW[p])}) = **{f(ppb)}**. '
      f'Takaran per batch: tepung {float(TAKAR[(p,"tepung terigu")])} kg, gula {float(TAKAR[(p,"gula")])} kg '
      f'→ per unit masuk tepung {float(per_unit_adonan(p,"tepung terigu")[0])} kg, gula {float(per_unit_adonan(p,"gula")[0])} kg. '
      f'Trim {pc(TRIM[p])} + rework kemas {pc(RWK[p])} = porsi rework {pc(TRIM[p]+RWK[p])}. '
      f'Kemasan primer {float(KEMPAK[p])} lembar/pak bagus; karton {float(KARTON[p])}/pak bagus.'
      + (f' Minyak {float(OIL[p])} kg per kg hasil → {float(OIL[p]*BERAT[p]/1000)} kg per pak keluar penggorengan.' if p in OIL else ' Tanpa minyak.')
      + f' Gas {float(GAS[p])} m³/kg, listrik {float(LIS[p])} kWh/kg hasil.')
w()
w('| Bahan | Kelompok | Harga Jan / Feb / Mar | Hari stok | Selisih pakai | Stok awal | Harga Des | Nilai awal |')
w('|---|---|---|---|---|---|---|---|')
for m in M:
    w(f'| {m} | {KEL[m]} | {" / ".join(f(v,0) for v in HBAHAN[m])} | {DIOB[m]} | {pc(SELISIH.get(m,0))} | {f(O["stok"][m],0)} | {f(O["hrg"][m],0)} | {f(O["bahan"][m],0)} |')
w()
w('Harga energi dasar Des 2026: gas Rp5.000/m³, listrik Rp1.500/kWh (× indeks inflasi).')
w()
w('### Overhead pabrik (K-29..K-32)')
w('| Pool | Dasar/bulan | Porsi variabel | Basis |')
w('|---|---|---|---|')
bas = {'SDM tidak langsung': 'jam orang', 'staf pabrik': 'jam orang', 'penyusutan pabrik': 'jam mesin', 'listrik pabrik': 'jam mesin',
       'air dan utilitas': 'jam mesin', 'pemeliharaan mesin': 'jam mesin', 'pemeliharaan bangunan': 'luas', 'rumah tangga pabrik': 'jam orang',
       'mutu dan sanitasi': 'pak bagus', 'asuransi pabrik': 'jam mesin'}
for g in G:
    d = f(POOL_DASAR[g], 0) + ' × indeks inflasi' if g in POOL_DASAR else ('biaya SDM kelompok ' + ('TIDAK_LANGSUNG' if g == 'SDM tidak langsung' else 'STAF_PABRIK') if 'SDM' in g or 'staf' in g else 'penyusutan PABRIK + aset hak guna')
    w(f'| {g} | {d} | {pc(POOL_VAR.get(g,0))} | {bas[g]} |')
w()
w('### SDM (K-50..K-58)')
w('| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |')
w('|---|---|---|---|---|---|---|')
for k in K: w(f'| {k} | {HC[k]} | {f(GP[k],0)} | {f(TJ[k],0)} | {pc(LEMBUR.get(k,0))} | {FTHR[k]} | {FBON[k]} |')
w()
w('THR dibayar bulan 3 (Maret); bonus dibayar bulan 12 (di luar horizon, jadi hanya diakru). BPJS perusahaan: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, '
  'JP 2% (batas Rp10 jt); batas JHT/JKK/JKM kosong (tanpa batas). Gaji dan upah belum dibayar 5 hari; BPJS belum disetor 10 hari. '
  'Beban imbalan kerja Rp3 jt/bulan; pesangon Rp5 jt dibayar Februari.')
w()
w('### Beban umum, aset, sewa, prepaid, pendanaan, pajak')
w('- Beban umum dasar (departemen "keuangan dan umum"): sewa kantor jangka pendek Rp6 jt, jasa profesional Rp10 jt, ATK Rp1 jt (× indeks inflasi). Hari akrual 5; hari utang lain-lain 20; hari utang bahan 30.')
w('- Aset tetap:')
for a_ in A:
    tuj, umur, sisa, tgl, h0, ak0 = AS[a_]
    w(f'  - {a_}: tujuan {tuj}, umur {umur} bulan, nilai sisa {f(sisa,0)}' + (f', diperoleh {tgl}, harga {f(h0,0)}, akumulasi awal {f(ak0,0)}' if tgl else ', capex Jan Rp100 jt + Feb Rp50 jt, siap pakai 2027-02') +
      (', dilepas 2027-03 dengan hasil Rp150 jt' if a_ in LEPAS else '') + '.')
w(f'- Sewa gudang barang jadi (PABRIK): mulai 2027-02, 24 bulan, bayar Rp10 jt di muka tiap awal bulan, diskonto 12%/tahun (1%/bulan).')
w('- Biaya dibayar di muka: saldo awal Rp6 jt; bayar Rp12 jt di Januari; masa manfaat 12 bulan (`*`).')
w('- Kredit investasi (BERJANGKA): saldo awal Rp500 jt, bunga 12%/tahun, angsuran Rp10 jt/bulan. Rekening koran (REVOLVER): saldo awal Rp50 jt, plafon Rp200 jt, bunga 15%/tahun. Kas minimum Rp150 jt.')
w('- PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%, koreksi fiskal positif Rp2 jt/bulan, PPh 25 Rp5 jt/bulan, rugi fiskal awal kosong.')
w('- Lain-lain Februari +Rp1 jt (pendapatan). Pendapatan bunga Rp200 rb/bulan. Dividen Maret Rp250 jt.')
w()
w('### Saldo pembuka 31 Des 2026 (neraca seimbang)')
w('| Akun TB | Nilai (debit +, kredit −) | Keterangan |')
w('|---|---|---|')
TBK = [('KAS', O['kas'], 'kas dan bank'), ('PIUTANG', sum(O['piutang'].values()), 'ritel 450 jt + pasar 160 jt (termasuk PPN)'),
       ('CKPN', -sum(O['ckpn'].values()), 'ritel 9 jt + pasar 4,8 jt'), ('PREPAID', O['prepaid'], ''),
       ('PERS_BAHAN', sum(O['bahan'].values()), 'stok × harga Des, lihat tabel bahan'), ('PERS_WIP', sum(O['wip'].values()), 'roti 6 jt + makanan ringan 5 jt'),
       ('PERS_JADI', sum(O['fg'].values()), 'roti 3.000 pak × 6.500 + makanan ringan 8.000 pak × 3.500'),
       ('ASET_TETAP', sum(AS[a_][4] for a_ in A), 'oven 600 jt + kendaraan 240 jt + peralatan kantor 36 jt'),
       ('AKUM', -sum(AS[a_][5] for a_ in A), '300 jt + 96 jt + 18 jt'), ('UTANG_USAHA', -O['utang_bahan'], 'utang bahan termasuk PPN'),
       ('UTANG_LAIN', -O['utang_lain'], ''), ('AKRUAL', -O['akrual'], ''),
       ('UTANG_THR', -sum(O['thr'].values()), 'THR terakru Apr–Des 2026 = orang × (gaji pokok + tunjangan, upah lama) × 9/12, per kelompok: ' + ', '.join(f'{k} {f(O["thr"][k],0)}' for k in K)),
       ('UTANG_GAJI', -sum(O['gaji'].values()), ', '.join(f'{k} {f(O["gaji"][k],0)}' for k in K)),
       ('UTANG_BPJS', -sum(O['bpjs'].values()), ', '.join(f'{k} {f(O["bpjs"][k],0)}' for k in K)),
       ('LIAB_IMBALAN', -O['imbalan'], ''), ('UTANG_PPN', -O['ppn'], 'PPN kurang bayar Desember, disetor Januari'),
       ('UTANG_BANK', -sum(O['pinjaman'].values()), 'kredit investasi 500 jt + rekening koran 50 jt'), ('MODAL', -O['modal'], ''),
       ('SALDO_LABA', -O['saldo_laba'], 'penyeimbang')]
for a, v, kt in TBK: w(f'| {a} | {f(v,0)} | {kt} |')
w(f'| **Jumlah** | {f(sum(F(v) for _, v, _ in TBK),0)} | |')
w()
w('Utang bonus, utang PPh, provisi, aset hak guna, liabilitas sewa, AdP, pajak tangguhan, OCI: nol.')
w()

# ----------------------------------------------------------------- tafsiran
w('## 3. Tafsiran (bila KEBIJAKAN ambigu)')
w()
taf = [
 'T-01 Tanda di `kunci.csv`: pos laba rugi disajikan sebagai besaran positif menurut labelnya (pendapatan, beban pokok, beban penjualan, beban umum, beban keuangan bersih, beban pajak positif = beban); `L1.15.LAIN` positif = pendapatan; laba-laba bisa negatif. Arus kas bertanda (+ masuk, − keluar). Pos neraca positif. `L1.13.SALDO_PPN` dan `L1.13.UTANG_PPH` bertanda sesuai K-104 (positif = kurang bayar/utang).',
 'T-02 Baris `AKUN:` memakai konvensi TB (debit +, kredit −) dan saldo kumulatif sejak 31 Des 2026. PPN dipisah sesuai nama akun TB: `AKUN:UTANG_PPN` = −(saldo awal + Σ PPN keluaran − Σ setoran) dan `AKUN:PPN_MASUK` = Σ PPN masukan; jumlah keduanya = −saldo PPN K-82. PPh juga dipisah: `AKUN:UTANG_PPH` = −(awal + Σ beban pajak kini), `AKUN:PPH25` = Σ angsuran PPh 25; jumlahnya = −utang PPh K-84. Bila TB mesin menyimpan PPN/PPh secara neto di satu akun, bandingkan pos `L1.13.SALDO_PPN`/`L1.13.UTANG_PPH`, bukan baris AKUN ini. `AKUN:SALDO_LABA` sengaja tidak diberikan (TB tanpa tutup buku bulanan).',
 'T-03 Biaya dibayar di muka: pengguna meminta saldo awal ≠ 0 (ISIAN-MINIMUM menyarankan 0). Sesuai K-65, saldo awal Rp6 jt diamortisasi rata selama MASA_MANFAAT (12 bulan) mulai Januari = Rp500 rb/bulan; pembayaran Januari Rp12 jt diamortisasi Rp1 jt/bulan mulai Januari.',
 'T-04 Koreksi fiskal (L1.13.KOREKSI) diisi per bulan Rp2 jt dan dijumlah kumulatif sejak Januari (K-83 "koreksi fiskal kumulatif").',
 'T-05 Karton diisi di `L2.E2.RESEP[p, m=karton]` dan, sesuai K-25, dibaca sebagai pemakaian per **pak bagus** (bukan per unit masuk seperti label baris RESEP). Selisih pemakaian karton dan kemasan primer nol, sehingga hanya pengalinya yang diuji.',
 'T-06 Stasiun campur tanpa reject (`L2.E2.REJECT_PCT` tidak diisi). Unit masuk campur = unit masuk oven. Unit reject total = unit masuk campur − pak bagus (K-15).',
 'T-07 Upah langsung BULANAN di K-33: seluruh biaya SDM LANGSUNG dikurangi upah harian dan borongan (yaitu gaji+lembur, THR, bonus, BPJS kelompok LANGSUNG) dialokasikan menurut jam orang semua stasiun.',
 'T-08 Beban kerugian piutang Januari = cadangan akhir Januari − cadangan pembuka 31 Des 2026 (K-90 + K-02).',
 'T-09 Akrual (K-66) dan utang lain-lain (K-92) dihitung terpisah atas dasar yang tumpang-tindih (beban umum tunai, overhead tunai pool 4–10, energi) sesuai kebijakan "dua periode berurutan"; keduanya dijumlah di liabilitas modal kerja.',
 'T-10 PPN masukan yang tidak dapat dikreditkan (10% porsi) tidak dimodelkan sebagai biaya; utang usaha/lain dan kas memakai faktor (1 + 11% × 90%) = 1,099, konsisten dengan K-81, K-91, K-92.',
 'T-11 Kas minimum dan rekening koran (K-71): Januari kas sebelum revolver di atas minimum → saldo revolver Rp50 jt dilunasi penuh; Maret kas sebelum revolver di bawah minimum → ditarik sebesar kekurangan (di bawah sisa plafon). Bunga rekening koran dari saldo akhir bulan lalu.',
 'T-12 Penyusutan aset hak guna gudang (PABRIK) masuk pool penyusutan pabrik (K-64, K-62, K-29). Pada Februari aset hak guna dan liabilitas sewa diakui sebesar PV anuitas di muka, pembayaran pertama mengurangi liabilitas, bunga Februari nol.',
 'T-13 Kedaluwarsa gudang memakai stok barang jadi awal bulan (unit) × persen (K-23); afkir dinilai dengan biaya per pak rata-rata bulan itu (K-35).',
 'T-14 `L1.15.PENY_TOTAL` mencakup penyusutan aset tetap + aset hak guna bulan itu (seluruhnya, termasuk yang melekat di persediaan, K-101); amortisasi biaya dibayar di muka tidak termasuk.',
 'T-15 Kunci akun TB diambil dari daftar akun TB (berkas daftar akun tanpa rumus) karena `tb_awal.csv` wajib memakai kunci akun itu (KONTRAK butir 4).',
]
for s in taf: w('- ' + s)
w()

# ----------------------------------------------------------------- per bulan
for i, t in enumerate(T):
    x = R[t]; D = DAYS[t]; I = IINF[t]; cap = CAP[t]; c_ = CO[t]['_']
    w(f'## {4+i}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari)')
    w()
    w(f'Indeks inflasi = {float(I):.9f} (K-07); indeks upah = {float(IUPAH[t])}.')
    w()
    w(f'### {4+i}.1 Rencana barang jadi dan alur unit (K-23, K-21)')
    for p in P:
        r_ = PR[t][p]
        w(f'- **{p}**: jual = {f(r_["jual"])}; target stok akhir = jual bulan berikut {f(r_["nxt"],0)} × {DIOJ[p]} ÷ {D} = {f(r_["target"])}; '
          f'dihapus = stok awal {f(r_["awal"])} × {pc(KEDAL[p])} = {f(r_["hapus"])}; '
          f'produksi = {f(r_["jual"])} + {f(r_["target"])} + {f(r_["hapus"])} − {f(r_["awal"])} = **{f(r_["prod"])}** pak bagus; '
          f'stok akhir = {f(r_["akhir"])}.')
        w(f'  - unit masuk kemas = {f(r_["prod"])} ÷ (1 − {float(REJ_KEMAS[p])}) = {f(r_["uin"]["kemas"])} (= keluar oven); '
          f'unit masuk oven = {f(r_["uin"]["kemas"])} ÷ (1 − {float(REJ_OVEN[p])}) = {f(r_["uin"]["oven"])} (= masuk campur); '
          f'reject total = {f(r_["uin"]["campur"])} − {f(r_["prod"])} = {f(r_["reject"])}.')
    w()
    w(f'### {4+i}.2 Jam, utilisasi, faktor serap (K-20, K-22, K-31)')
    w(f'Hari kerja = {D} − {LIBUR[t]} = {cap["hk"]}. Jam tersedia: ' + '; '.join(
        f'{s} = {cap["hk"]} × 2 × 8 × 1 × (1 − {float(HENTI.get(s,0))}) = {f(cap["avail"][s])}' for s in S) + '.')
    for s in S:
        w(f'- {s}: jam mesin = ' + ' + '.join(f'{f(PR[t][p]["uin"][s])} × {float(JM[(p,s)])}' for p in P) +
          f' = {f(cap["jm_s"][s])}; utilisasi = {f(cap["jm_s"][s])} ÷ {f(cap["avail"][s])} = {pc(cap["util"][s])}')
    w(f'- Utilisasi penentu = {pc(cap["umax"])}; faktor serap = min(1; {pc(cap["umax"])} ÷ 90%) = **{float(cap["fs"]):.10f}**.')
    w('- Jam mesin per produk: ' + '; '.join(f'{p} {f(cap["jm_p"][p])}' for p in P) + '. Jam orang per produk (semua stasiun): ' +
      '; '.join(f'{p} = ' + ' + '.join(f'{f(PR[t][p]["uin"][s])}×{float(JO[(p,s)])}' for s in S) + f' = {f(cap["jo_p"][p])}' for p in P) +
      '. Jam orang oven (basis JAM): ' + '; '.join(f'{p} {f(cap["jo_oven"][p])}' for p in P) + '.')
    w()
    w(f'### {4+i}.3 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)')
    for p in P:
        r_ = PR[t][p]
        parts = []
        for m in M:
            q = USE[t][(p, m)]
            if q == 0: continue
            if KEL[m] == 'ADONAN':
                pu, _ = per_unit_adonan(p, m)
                parts.append(f'{m} = {f(r_["uin"]["campur"])} × {float(pu)} × (1 − {float(TRIM[p]+RWK[p])}) × {float(1+SELISIH.get(m,0))} = {f(q,4)}')
            elif KEL[m] == 'MINYAK':
                parts.append(f'{m} = {f(r_["uout"]["oven"])} × {float(OIL[p])} × {BERAT[p]}/1000 × {float(1+SELISIH.get(m,0))} = {f(q,4)}')
            else:
                u = KEMPAK[p] if m == 'kemasan primer' else KARTON[p]
                parts.append(f'{m} = {f(r_["prod"])} × {float(u)} = {f(q,4)}')
        w(f'- **{p}**: ' + '; '.join(parts) + '.')
    w()
    w('| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target akhir | Beli (satuan) | Harga | Beli (Rp) | Harga rata | Pakai (Rp) | Stok akhir | Nilai akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for m in M:
        b = BH[t][m]
        w(f'| {m} | {f(b["sq"],4)} | {f(b["sv"])} | {f(b["use"],4)} | {f(b["use_n"],4)} | {f(b["target"],4)} | {f(b["beli"],4)} | {f(b["h"],0)} | {f(b["beli_rp"])} | {f(b["avg"],4)} | {f(b["use_rp"])} | {f(b["eq"],4)} | {f(b["ev"])} |')
    w(f'Rumus: target = pakai bulan berikut × hari stok ÷ {D}; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). '
      f'Pembelian bahan total = **{f(x["beli_b"])}**; persediaan bahan akhir = **{f(x["pers_b"])}**.')
    w()
    w(f'### {4+i}.4 Energi proses (K-28)')
    for p in P:
        e = CO[t][p]['en']; out = PR[t][p]['uout']['oven']
        w(f'- {p}: gas = {f(out)} × {float(GAS[p])} × {BERAT[p]}/1000 × 5.000 × {float(I):.9f} = {f(e["gas"])}; '
          f'listrik = {f(out)} × {float(LIS[p])} × {BERAT[p]}/1000 × 1.500 × {float(I):.9f} = {f(e["lis"])}; jumlah {f(e["tot"])}.')
    w(f'- Energi total = {f(x["energi"])}.')
    w()
    w(f'### {4+i}.5 SDM per kelompok (K-51..K-58)')
    w('| Kelompok | Dasar upah | Gaji+lembur | Upah harian | Borongan | THR akru | Bonus akru | BPJS (Kes/JHT/JKK/JKM/JP) | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir | Utang bonus akhir |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in K:
        s_ = SD[t][k]
        w(f'| {k} | {f(s_["dasar"])} | {f(s_["gaji"])} | {f(s_["harian"])} | {f(s_["borong"])} | {f(s_["thr"])} | {f(s_["bon"])} | '
          f'{f(s_["kes"])}/{f(s_["jht"])}/{f(s_["jkk"])}/{f(s_["jkm"])}/{f(s_["jp"])} = {f(s_["bpjs"])} | {f(s_["tot"])} | {f(s_["ug"])} | {f(s_["ub"])} | {f(s_["thr_bayar"])} | {f(s_["thr_ak"])} | {f(s_["bon_ak"])} |')
    L_ = SD[t]['LANGSUNG']
    w(f'Dasar upah = (gaji pokok + tunjangan) × {float(IUPAH[t])}; gaji = orang × dasar × (1 + lembur); THR/bonus akru = orang × dasar ÷ 12; '
      f'BPJS Kesehatan dan JP memakai min(dasar; batas) (UMUM: dasar {f(SD[t]["UMUM"]["dasar"])} > batas JP 10.000.000). '
      f'Upah harian LANGSUNG = jam orang oven {f(sum(cap["jo_oven"].values()))} × 20.000 × 1,05 = {f(L_["harian"])}; '
      f'borongan = pak keluar kemas {f(sum(PR[t][p]["prod"] for p in P))} × 150 × 1,05 = {f(L_["borong"])}. '
      f'Utang gaji = (gaji + harian + borongan) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.' +
      (' **Maret = bulan THR:** THR dibayar = utang THR awal bulan + akru bulan ini; utang THR akhir 0 (K-53).' if t == '2027-03' else ''))
    w()
    w(f'### {4+i}.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    for a_ in A:
        d = FA[t][a_]
        w(f'- {a_} ({AS[a_][0]}): harga awal {f(d["h_awal"])}, akum awal {f(d["ak_awal"])}, AdP awal {f(d["adp_awal"])}, capex {f(d["capex"])}, '
          f'pindah dari AdP {f(d["pindah"])}, penyusutan {f(d["peny"])}' +
          (f', **dilepas**: harga {f(d["lepas_h"])} − akum per akhir bulan lalu {f(d["lepas_ak"])} = nilai buku {f(d["lepas_h"]-d["lepas_ak"])}; laba = {f(d["hasil"])} − {f(d["lepas_h"]-d["lepas_ak"])} = {f(d["laba"])}' if d['lepas_h'] else '') +
          f' → harga akhir {f(d["h"])}, akum akhir {f(d["ak"])}, AdP akhir {f(d["adp"])}.')
    ls = LS[t]
    if t == SEWA_MULAI:
        w(f'- Sewa: PV = 10.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = {f(PV)}; aset hak guna dan liabilitas naik {f(PV)}; bunga 0; bayar 10.000.000 → liabilitas akhir {f(ls["liab"])}; '
          f'penyusutan hak guna = {f(PV)} ÷ 24 = {f(ls["peny"])}; aset hak guna akhir {f(ls["rou"])}; porsi pokok (pendanaan) = {f(ls["pokok"])}.')
    elif ls['bayar']:
        w(f'- Sewa: bunga = {f(ls["liab_awal"])} × 1% = {f(ls["bunga"])}; liabilitas akhir = {f(ls["liab_awal"])} + {f(ls["bunga"])} − 10.000.000 = {f(ls["liab"])}; '
          f'penyusutan hak guna {f(ls["peny"])}; aset hak guna akhir {f(ls["rou"])}; porsi pokok = 10.000.000 − {f(ls["bunga"])} = {f(ls["pokok"])}.')
    else:
        w('- Sewa belum mulai (nol).')
    pp = PP[t]
    w(f'- Biaya dibayar di muka: awal {f(pp["awal"])} + bayar {f(pp["bayar"])} − amortisasi {f(pp["amort"])} (= 6.000.000/12 + 12.000.000/12) = {f(pp["akhir"])}.')
    w(f'- Penyusutan pabrik (pool 3) = oven + mesin kemas + hak guna = {f(c_["peny_pabrik"])}; penyusutan JUAL {f(x["peny_jual"])}; UMUM {f(x["peny_umum"])}; '
      f'**penyusutan total = {f(x["peny_tot"])}** (K-101).')
    w()
    w(f'### {4+i}.7 Pool overhead, faktor serap, alokasi (K-29..K-32)')
    w('| Pool | Nilai | Variabel | Tetap | Tetap terserap | Tidak terserap | Basis roti | Basis makanan ringan | Ke roti | Ke makanan ringan |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for g in G:
        bs = c_['basis'][g]
        w(f'| {g} | {f(c_["pool"][g])} | {f(c_["var"][g])} | {f(c_["tet"][g])} | {f(c_["serap"][g])} | {f(c_["tet"][g]-c_["serap"][g])} | '
          f'{f(bs[P[0]],4)} | {f(bs[P[1]],4)} | {f(CO[t][P[0]]["alok"][g])} | {f(CO[t][P[1]]["alok"][g])} |')
    w(f'Pool tunai: listrik/air/pemeliharaan/RT/mutu/asuransi = dasar × {float(I):.9f}. Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **{f(c_["idle"])}**. '
      f'Alokasi = (variabel + tetap terserap) × basis produk ÷ jumlah basis.')
    w()
    w(f'### {4+i}.8 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)')
    w(f'Bagian bulanan LANGSUNG = biaya SDM LANGSUNG {f(L_["tot"])} − harian {f(L_["harian"])} − borongan {f(L_["borong"])} = {f(c_["bulanan_L"])}, dibagi jam orang (total {f(c_["jo_tot"])}).')
    for p in P:
        co = CO[t][p]; u = co['upah']; r_ = PR[t][p]
        w(f'- **{p}**: upah borongan {f(r_["prod"])} × 150 × 1,05 = {f(u["bor"])}; harian {f(cap["jo_oven"][p])} × 20.000 × 1,05 = {f(u["har"])}; '
          f'bulanan {f(c_["bulanan_L"])} × {f(cap["jo_p"][p])} ÷ {f(c_["jo_tot"])} = {f(u["bul"])}; upah langsung = {f(u["tot"])}.')
        w(f'  - biaya produksi = bahan {f(co["bahan"])} + upah {f(u["tot"])} + energi {f(co["en"]["tot"])} + overhead {f(co["ovh"])} = **{f(co["biaya"])}**.')
        w(f'  - WIP akhir = {f(co["biaya"])} × {HARI_WIP[p]} ÷ {D} = {f(co["wip1"])}; biaya selesai = {f(co["biaya"])} + {f(co["wip0"])} − {f(co["wip1"])} = {f(co["sel"])}.')
        w(f'  - biaya per pak = ({f(co["fg0"])} + {f(co["sel"])}) ÷ ({f(r_["awal"])} + {f(r_["prod"])}) = {f(co["cpp"],4)}; '
          f'beban pokok = {f(r_["jual"])} × {f(co["cpp"],4)} = {f(co["hpp"])}; afkir = {f(r_["hapus"])} × {f(co["cpp"],4)} = {f(co["afk"])}; '
          f'barang jadi akhir = {f(co["fg0"])} + {f(co["sel"])} − {f(co["hpp"])} − {f(co["afk"])} = {f(co["fg1"])}.')
    w(f'- **Beban pokok penjualan** = {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} + afkir {f(x["afk"])} + varians 0 = **{f(x["hpp"])}** (K-37).')
    w(f'- Persediaan = bahan {f(x["pers_b"])} + WIP {f(x["pers_w"])} + barang jadi {f(x["pers_j"])} = {f(x["pers_b"]+x["pers_w"]+x["pers_j"])} (K-94).')
    w()
    w(f'### {4+i}.9 Pendapatan (K-10..K-16)')
    w('| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |')
    w('|---|---|---|---|---|---|---|')
    for (p, c), rv in x['rev'].items():
        w(f'| {p} | {c} | {f(rv["v"],0)} × {f(HARGA[(p,c)],0)} = {f(rv["kot"])} | {f(rv["pot"])} | {f(rv["kl"])} | {f(rv["ret"])} | {f(rv["neto"])} |')
    w(f'Produk KW: ' + '; '.join(f'{p} {f(PR[t][p]["reject"])} × {float(GRADE2[p])} × {NRV2[p]} = {f(x["kw"][p])}' for p in P) +
      f'. **Pendapatan bersih** = neto ritel {f(x["neto_c"][C[0]])} + neto pasar {f(x["neto_c"][C[1]])} + KW {f(sum(x["kw"].values()))} = **{f(x["pend"])}**.')
    w()
    w(f'### {4+i}.10 Beban penjualan (K-40..K-44, K-90, K-13)')
    w(f'- Pengiriman = ritel {f(x["vol_c"][C[0]],0)} × 300 + pasar {f(x["vol_c"][C[1]],0)} × 200 = {f(x["kirim"])}.')
    w(f'- Komisi = neto pasar {f(x["neto_c"][C[1]])} × 2% = {f(x["komisi"])}.')
    w(f'- Promosi = 15.000.000 × {float(I):.9f} = {f(x["promosi"])}; listing = {f(x["listing"])}.')
    w(f'- Biaya tarik dan musnah retur = Σ volume × % retur × biaya/pak = ' + ' + '.join(
        f'{VOL[(p,c)][i]}×{float(RETUR[(p,c)])}×{BRETUR[c]}' for p in P for c in C) + f' = {f(x["bretur"])}.')
    w(f'- Piutang: ' + '; '.join(f'{c} = {f(x["neto_c"][c])} × (1 + {float(PKENA[c])} × 0,11) × {DSO[c]} ÷ {D} = {f(x["piut"][c])}, cadangan × {pc(CKPN_PCT[c])} = {f(x["ckpn"][c])}' for c in C) +
      f'. Beban kerugian piutang = {f(sum(x["ckpn"].values()))} − {f(sum(R[T[i-1]]["ckpn"].values()) if i else sum(O["ckpn"].values()))} = {f(x["bck"])}.')
    w(f'- SDM JUAL {f(SD[t]["JUAL"]["tot"])}; penyusutan JUAL {f(x["peny_jual"])}.')
    w(f'- **Beban penjualan** = {f(x["kirim"])} + {f(x["komisi"])} + {f(x["promosi"])} + {f(x["listing"])} + {f(SD[t]["JUAL"]["tot"])} + {f(x["peny_jual"])} + {f(x["bck"])} + {f(x["bretur"])} = **{f(x["bj"])}**.')
    w()
    w(f'### {4+i}.11 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-63, K-65, K-70, K-83..K-87)')
    w(f'- Beban umum tunai = (6.000.000 + 10.000.000 + 1.000.000) × {float(I):.9f} = {f(x["ga_tot"])}; SDM UMUM {f(SD[t]["UMUM"]["tot"])}; penyusutan UMUM {f(x["peny_umum"])}; '
      f'imbalan kerja 3.000.000; amortisasi prepaid {f(PP[t]["amort"])}. **Beban umum = {f(x["bu"])}**.')
    w(f'- Lain-lain = laba pelepasan {f(x["laba_lepas"])} + input lain-lain {f(LAIN_LAIN.get(t,0))} − provisi 0 = **{f(x["lain"])}**.')
    w(f'- Laba usaha = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**; EBITDA = {f(x["ebit"])} + {f(x["peny_tot"])} = {f(x["ebitda"])}.')
    w(f'- Bunga kredit investasi = {f(x["ki0"])} × 12% ÷ 12 = {f(x["bunga_ki"])}; bunga rekening koran = {f(x["rk0"])} × 15% ÷ 12 = {f(x["bunga_rk"])}; bunga sewa {f(LS[t]["bunga"])}; '
      f'pendapatan bunga 200.000. **Beban keuangan bersih = {f(x["keu"])}**.')
    w(f'- Laba sebelum pajak = {f(x["ebit"])} − {f(x["keu"])} = **{f(x["lsp"])}**.')
    w(f'- PPh: penghasilan kena pajak kumulatif = LSP kumulatif + koreksi kumulatif {f(KOREKSI*(i+1),0)} = {f(x["pkp"])}; PPh tahun berjalan = {f(x["pkp"])} × 22% = {f(x["pph_ytd"])}; '
      f'beban pajak kini = {f(x["pph_ytd"])} − {f(R[T[i-1]]["pph_ytd"]) if i else "0"} = **{f(x["pph"])}**; pajak tangguhan 0.')
    w(f'- **Laba bersih = {f(x["lb"])}**; OCI 0; laba komprehensif = {f(x["lb"])}.')
    w(f'- Utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 5.000.000 = **{f(x["pph_akhir"])}** (K-84).')
    w()
    w(f'### {4+i}.12 PPN (K-80..K-82)')
    w(f'- PPN keluaran = (neto ritel {f(x["neto_c"][C[0]])} × 1 + neto pasar {f(x["neto_c"][C[1]])} × 0,8 + KW {f(sum(x["kw"].values()))}) × 11% = {f(x["ppn_k"])}.')
    w(f'- Dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + pool 4–10 {f(x["pool_tunai"])} + energi {f(x["energi"])} + kirim {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + retur {f(x["bretur"])} = **{f(x["dasar_lain"])}**.')
    w(f'- PPN masukan = (bahan {f(x["beli_b"])} + non-bahan {f(x["dasar_lain"])} + capex {f(x["capex"])}) × 11% × 90% = {f(x["ppn_m"])}.')
    w(f'- Setoran = saldo kurang bayar awal {f(x["setor"])}. Saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}** (kurang bayar bila positif).')
    w()
    w(f'### {4+i}.13 Modal kerja (K-90..K-96)')
    w(f'- Utang usaha bahan = {f(x["beli_b"])} × 1,099 × 30 ÷ {D} = {f(x["ub"])}.')
    w(f'- Utang lain-lain = {f(x["dasar_lain"])} × 1,099 × 20 ÷ {D} = {f(x["ul"])}.')
    w(f'- Akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])} + {f(x["energi"])}) × 5 ÷ {D} = {f(x["akr"])}.')
    w(f'- Liabilitas imbalan = {f(R[T[i-1]]["imb"] if i else O["imbalan"])} + 3.000.000 − pesangon {f(PESANGON.get(t,0))} = {f(x["imb"])}.')
    w(f'- **Aset modal kerja** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan {f(x["pers_b"]+x["pers_w"]+x["pers_j"])} + prepaid {f(x["prepaid"])} + PPN lebih bayar {f(max(0,-x["ppn_akhir"]))} + PPh lebih bayar {f(max(0,-x["pph_akhir"]))} = **{f(x["mka"])}**.')
    w(f'- **Liabilitas modal kerja** = utang bahan {f(x["ub"])} + utang lain {f(x["ul"])} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"])} + utang PPh {f(max(0,x["pph_akhir"]))} + utang PPN {f(max(0,x["ppn_akhir"]))} = **{f(x["mkl"])}**.')
    w()
    w(f'### {4+i}.14 Arus kas dan rekening koran (K-103, K-71)')
    w(f'- Operasi = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset MK ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas MK ({f(x["mkl"])} − {f(x["mkl0"])}) = **{f(x["op"])}**.')
    w(f'- Investasi = hasil pelepasan {f(x["hasil"])} − capex {f(x["capex"])} = **{f(x["inv"])}**.')
    w(f'- Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa {f(LS[t]["pokok"])} − dividen {f(DIVIDEN.get(t,0))} = **{f(x["fin0"])}**.')
    w(f'- Kas sebelum revolver = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum 150.000.000; saldo revolver awal {f(x["rk0"])}; plafon 200.000.000 → '
      + (f'kelebihan {f(x["kas_pre"]-KAS_MIN)} melunasi revolver sebesar min(kelebihan; saldo) = {f(-x["rv"])}' if x['rv'] < 0 else
         (f'kekurangan {f(KAS_MIN-x["kas_pre"])} ditarik sebesar min(kekurangan; sisa plafon {f(PLAFON-x["rk0"])}) = {f(x["rv"])}' if x['rv'] > 0 else 'kelebihan, tetapi saldo revolver 0, tidak ada pelunasan')) + '.')
    w(f'- Pendanaan = {f(x["fin0"])} + {f(x["rv"])} = **{f(x["fin"])}**; arus kas bersih = {f(x["op"]+x["inv"]+x["fin"])}; **kas akhir = {f(x["kas"])}**; saldo rekening koran akhir {f(x["rk"])}; kredit investasi akhir {f(x["ki"])}.')
    w(f'- Pemeriksaan metode langsung: kas awal {f(x["kas0"])} + penerimaan {f(x["masuk"])} − pengeluaran {f(x["keluar"])} = {f(x["kas_langsung"])} (selisih {f(x["kas"]-x["kas_langsung"])}).')
    w()
    w(f'### {4+i}.15 Neraca (K-102)')
    w(f'- Jumlah aset = kas {f(x["kas"])} + aset MK {f(x["mka"])} + nilai buku aset tetap ({f(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {f(x["adp"])} + hak guna {f(x["rou"])} = **{f(x["aset"])}**.')
    w(f'- Jumlah liabilitas = liabilitas MK {f(x["mkl"])} + kredit investasi {f(x["ki"])} + rekening koran {f(x["rk"])} + liabilitas sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**.')
    w(f'- Ekuitas = modal 300.000.000 + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − dividen {f(DIVIDEN.get(t,0))} = {f(x["sl"])}) + OCI 0 = **{f(x["ek"])}**.')
    w(f'- Aset − (liabilitas + ekuitas) = {f(x["aset"]-x["liab"]-x["ek"])}.')
    w()

# ----------------------------------------------------------------- ringkasan
w('## 7. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)')
w()
rows = list(csv.reader(open(OUT + '/kunci.csv')))[1:]
tab = {}
for pos, t, v in rows: tab.setdefault(pos, {})[t] = int(v)
w('| Pos | ' + ' | '.join(T) + ' |'); w('|---|---:|---:|---:|')
for pos, d in tab.items(): w(f'| {pos} | ' + ' | '.join(f(d[t], 0) for t in T) + ' |')
w()
w('## 8. Pemeriksaan sendiri')
w()
w('| Bulan | Aset − (Liabilitas + Ekuitas) | Kas tidak langsung − kas langsung | Kas awal + arus bersih − kas akhir |')
w('|---|---|---|---|')
for t, a, b, c in CHECK: w(f'| {t} | {a:.6f} | {b:.6f} | {c:.6f} |')
w()
w(f'Neraca pembuka: aset {f(OPEN["aset"],0)} = liabilitas {f(OPEN["liab"],0)} + ekuitas {f(O["modal"]+O["saldo_laba"],0)}; jumlah tb_awal = 0; saldo_awal.csv per akun = tb_awal.csv (diperiksa di tulis.py).')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(L), 'baris')
