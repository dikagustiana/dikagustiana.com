# Membangkitkan KUNCI.md OPS-56 dari hitung.py
exec(open('/home/claude/skenario_ops56/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
B = []
def w(s=''): B.append(s)
def n(x, d=2):
    s = f'{abs(rnd(F(x) * 10**d)):0{d + 1}d}'; u, k = (s[:-d], s[-d:]) if d else (s, '')
    u = f'{int(u):,}'.replace(',', '.'); k = k.rstrip('0') if d > 2 else k
    if d == 2 and k == '00': k = ''
    return ('-' if rnd(F(x) * 10**d) < 0 else '') + u + (',' + k if k else '')
def tab(judul, kol, brs):
    w(f'**{judul}**'); w(); w('| ' + ' | '.join(kol) + ' |'); w('|' + '---|' * len(kol))
    for b_ in brs: w('| ' + ' | '.join(str(q_) for q_ in b_) + ' |')
    w()
def jml(*suku):                     # tulis penjumlahan bertanda dengan label
    return ' '.join((('− ' if F(v) < 0 else '+ ') if i else ('−' if F(v) < 0 else '')) + f'{lab} {n(abs(F(v)))}' for i, (lab, v) in enumerate(suku))
j = lambda d: sum(d.values())
HID = [(RT, C[0]), (RT, C[1]), (KN, C[2])]

w('# KUNCI OPS-56: skenario rekaan pusat belanja dengan menara kantor (REKAAN)'); w()
w('Dihitung dari `KEBIJAKAN.md` OPS-56 dan `masukan/` apa adanya, tanpa membaca registry, mesin, atau hasilnya. Skrip: `/home/claude/skenario_ops56/kunci/`. '
  'Hitungan memakai pecahan penuh; angka di sini ditampilkan 2 desimal (ribuan titik, desimal koma), dan `kunci.csv` dibulatkan ke rupiah. Tafsiran ada di `CATATAN-PENYUSUN.md`.'); w()
w('## 1. Cerita bisnis'); w()
w('Pengelola rekaan menyewakan 20.000 m² ruang ritel (penyewa anchor dan penyewa lini) dan 8.000 m² ruang kantor. Selain sewa pokok ada service charge, pemulihan listrik, bagi hasil omzet, parkir, dan area promosi. '
  'Januari ritel penuh sehingga sebagian permintaan ditolak. Februari sepi: banyak luas habis sewa, okupansi di bawah normal, dan sebagian biaya tetap menjadi beban kapasitas menganggur. '
  'Maret ada perjanjian baru di ketiga kategori, chiller baru siap pakai, kendaraan dilepas dengan rugi kecil, properti ditambah Rp2,5 miliar, THR dibayar, dan dividen Rp2,5 miliar dibagikan.'); w()
w('## 2. Masukan dalam bahasa biasa'); w()
tab('Kalender dan indeks (K-05, K-07)', ['Bulan', 'Hari', 'Indeks inflasi', 'Indeks upah'], [[t, DAYS[t], n(IINF[t], 8), n(IUPAH[t], 4)] for t in T])
bl = lambda id_, i: ' / '.join(n(g(S3 + id_, i, t), 4) for t in T)
tab('Luas dan tarif, Jan / Feb / Mar', ['Zona, kategori', 'Diminta', 'Baru dan perpanjangan', 'Habis', 'Diperpanjang', 'Tarif lama', 'Tarif baru', 'Porsi baru', 'Porsi bebas berjalan', 'Potongan'],
    [[f'{z}, {c}'] + [bl(i, zc(z, c)) for i in ('M2_DIMINTA', 'M2_BARU', 'M2_HABIS', 'M2_DIPERPANJANG', 'TARIF_LAMA', 'TARIF_BARU', 'PORSI_BARU', 'PORSI_BEBAS_BERJALAN', 'DISKON_SEWA')] for z, c in HID])
kc = ['MASA_SEWA', 'BULAN_BEBAS', 'HARI_TERLAMBAT', 'HARI_KOSONG', 'FITOUT_PER_M2', 'DEPOSIT_BULAN', 'POTONG_PCT', 'PORSI_MUKA', 'BULAN_MUKA', 'KOMISI_PCT', 'TARIF_SC', 'TARIF_PEMULIHAN', 'OMZET_M2', 'PERSEN_OMZET', 'TARIF_PARKIR', 'TARIF_ATRIUM']
nm = ['Masa sewa (bulan)', 'Bulan bebas sewa', 'Hari serah terima terlambat', 'Hari kosong', 'Kontribusi fit-out per m²', 'Uang jaminan (bulan sewa)', 'Porsi jaminan dipotong', 'Porsi sewa di muka', 'Bulan dibayar di muka',
      'Komisi agen', 'Service charge per m²', 'Pemulihan listrik per kWh', 'Omzet per m²', 'Persen bagi hasil', 'Parkir per kendaraan', 'Area promosi per hari']
tab('Syarat per kategori penyewa', ['Syarat'] + C, [[b_] + [n(g(S3 + i, 'c=' + c), 4) for c in C] for i, b_ in zip(kc, nm)])
kt = [('NLA', 'Luas sewa bersih'), ('PORSI_SC', 'Porsi kena service charge'), ('PEMAKAIAN_LISTRIK', 'Listrik penyewa kWh per m²'), ('PEMAKAIAN_AIR', 'Air penyewa m³ per m²'), ('KENDARAAN_M2', 'Kendaraan per m²'), ('PERAWATAN_PER_M2', 'Bahan perawatan per m²')]
tab('Syarat per zona', ['Syarat'] + Z, [[b_] + [n(g(S3 + i, 't=' + z), 4) for z in Z] for i, b_ in kt] + [['Jam orang per m²'] + [n(g('L2.E5.JAM_ORANG_UNIT', 't=' + z), 4) for z in Z], ['Jam alat per m²'] + [n(g('L2.E5.JAM_ALAT_UNIT', 't=' + z), 4) for z in Z]])
w('Ritel 500 m² tidak dapat disewakan di Februari dan Maret. Hari atrium terjual 24, 18, 26. Porsi luas berbagi hasil 0,5. Harga listrik pemasok 1.450 per kWh dan air 12.000 per m³. Harga bahan 150.000, 150.000, 155.000; stok 30 hari. Upah jam 25.000 (zona ritel), juru parkir 250 per kendaraan. '
  'Semua masukan lain (SDM, aset, pendanaan, pajak, hari modal kerja) dibaca dari `masukan/isian.csv` dan muncul di langkah hitung di bawah.'); w()
o0 = OPEN0
w(f'Neraca pembuka: aset {n(OPEN["aset"])} = liabilitas {n(OPEN["liab"])} + ekuitas {n(OPEN["ek"])}. Aset modal kerja {n(OPEN["mka"])}; liabilitas modal kerja {n(OPEN["mkl"])}.'); w()
w('## 3. Langkah hitung per bulan'); w()
for t in T:
    D = DAYS[t]; I = IINF[t]; v = V[t]; x = P[t]; r = R[t]; co = CO[t]; s = SD[t]; bh = BH[t]; s0 = r['st0']
    tppn = g('L1.13.TARIF_PPN', '', t); pm = g('L1.13.PORSI_PPN_MASUKAN', '', t); fm = 1 + tppn * pm
    w(f'### {t} ({D} hari)'); w()
    tab('Tarif (K-10a, K-10b): berlaku; efektif = berlaku × (masa − bebas) ÷ masa; tagih = berlaku × (1 − porsi bebas)', ['Zona, kategori', 'Berlaku', 'Sewa efektif', 'Tarif tagih'],
        [[f'{z}, {c}', n(v['berlaku'][z, c]), f'× {n(MASA[c] - BEBAS[c])} ÷ {n(MASA[c])} = {n(v["efektif"][z, c])}', f'× {n(1 - g(S3 + "PORSI_BEBAS_BERJALAN", zc(z, c), t), 4)} = {n(v["tagih"][z, c])}'] for z, c in HID])
    tab('Luas (K-21a, K-21)', ['Zona, kategori', 'Permintaan = diminta − tertunda − kosong', 'Disewa', 'Ditolak'],
        [[f'{z}, {c}', f'{n(v["diminta"][z, c])} − {n(v["tunda"][z, c])} − {n(v["kosong"][z, c])} = {n(v["minta"][z, c])}', n(v['sewa'][z, c]), n(v['tolak'][z, c])] for z, c in HID])
    w(f'Kapasitas {n(v["kap"][RT])} ritel dan {n(v["kap"][KN])} kantor; permintaan ritel {n(v["minta_z"][RT])}. Okupansi total = {n(v["m2"])} ÷ {n(j(v["kap"]))} = {n(v["okup"], 6)}; faktor serap = min(1; ÷ 0,9) = {n(v["fs"], 6)}.'); w()
    tab('Sewa (K-10, K-11, K-14) dan selisih garis lurus (K-10b)', ['Zona, kategori', 'Kotor = disewa × efektif', 'Potongan', 'Neto', 'Selisih = disewa × (efektif − tagih)'],
        [[f'{z}, {c}', n(x['kotor'][z, c]), n(x['pot'][z, c]), n(x['neto'][z, c]), n(x['selisih'][c])] for z, c in HID])
    tab('Pendapatan pendukung (K-15, K-23): volume × tarif', ['Lini'] + C, [[q] + [f'{n(v["vol"][q, c])} × {n(v["tarif_q"][q, c])} = {n(x["lay"][q, c])}' for c in C] for q in Q])
    tab('Pendapatan neto dan saldo per kategori (K-13, K-16 sampai K-19a)', ['Pos'] + C, [
        ['Pendapatan neto = sewa + pendukung − amortisasi'] + [f'{n(x["neto_sewa"][c])} + {n(x["lay_c"][c])} − {n(x["amort"][c])} = {n(x["neto_c"][c])}' for c in C],
        ['Aset sewa garis lurus'] + [f'{n(x["gl0"][c])} + ({n(x["selisih"][c])}) = {n(x["gl"][c])}' for c in C],
        ['Insentif = lalu + dibayar − amortisasi'] + [f'{n(x["in0"][c])} + {n(x["in_bayar"][c])} − {n(x["amort"][c])} = {n(x["ins"][c])}' for c in C],
        ['Sewa di muka = lalu + diterima − diperhitungkan'] + [f'{n(x["mk0"][c])} + {n(x["terima"][c])} − {n(x["diakui"][c])} = {n(x["mk"][c])}' for c in C],
        ['Uang jaminan = lalu + diterima − keluar (dipotong)'] + [f'{n(x["dp0"][c])} + {n(x["d_in"][c])} − {n(x["d_out"][c])} (dipotong {n(x["d_pot"][c])}) = {n(x["dp"][c])}' for c in C],
        ['Aset kontrak'] + [n(x['ak'][c]) for c in C],
        ['Komisi agen = % × masa × luas baru × efektif'] + [n(x['komisi'][c]) for c in C]])
    w(f'- **Pendapatan bersih** = {" + ".join(n(x["neto_c"][c]) for c in C)} = **{n(x["pend"])}**')
    w(f'- Bahan (K-26, K-27): pakai {n(bh["use"])}; target {n(bh["use_n"])} × 30 ÷ {D} = {n(bh["target"])}; beli {n(bh["use"])} + {n(bh["target"])} − {n(bh["sq"])} = {n(bh["beli"])} × {n(bh["h"])} = {n(bh["beli_rp"])}; '
      f'rata-rata ({n(bh["sv"])} + {n(bh["beli_rp"])}) ÷ {n(bh["sq"] + bh["beli"])} = {n(bh["avg"])}; pemakaian {n(bh["use_rp"])}; saldo {n(bh["ev"])}')
    w(f'- Energi penyewa (K-28, × indeks {n(I, 6)}): ritel {n(co["en"][RT])}; kantor {n(co["en"][KN])}')
    w(f'- Upah variabel (K-52) = ({n(s["_"]["harian"])} + {n(s["_"]["kend"])} kendaraan × 250) × {n(IUPAH[t], 4)} = {n(s["LANGSUNG"]["uv"])}'); w()
    tab('SDM per kelompok (K-51 sampai K-58)', ['Kelompok', 'Orang × dasar upah', 'Gaji (dengan lembur)', 'Upah variabel', 'THR', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Jumlah', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
        [[k, f'{n(d["hc"])} × {n(d["dasar"])}', n(d['gaji']), n(d['uv']), n(d['thr']), n(d['bon']), ' + '.join(n(d['bp'][p]) for p in PROG) + f' = {n(d["bpjs"])}', n(d['tot']), n(d['ug']), n(d['ub']), n(d['thr1']), n(d['bon1'])] for k in K for d in [s[k]]])
    tab('Aset tetap (K-60 sampai K-63)', ['Aset', 'Belanja', 'Penyusutan', 'Harga perolehan', 'Akumulasi', 'AdP', 'Laba (rugi) lepas'],
        [[a_, n(d['capex']), n(d['peny']), n(d['h']), n(d['ak']), n(d['adp']), n(d['laba'])] for a_ in A for d in [FA[t][a_]]])
    l_ = LS[t]
    w(f'- Genset sewa (K-64): liabilitas {n(l_["liab0"])} + {n(l_["tambah"])} + bunga {n(l_["bunga"])} − bayar {n(l_["bayar"])} = {n(l_["liab"])}; penyusutan hak guna {n(l_["peny"])}; aset hak guna {n(l_["rou"])}')
    w(f'- Biaya dibayar di muka (K-65): {n(PP[t]["awal"])} + {n(PP[t]["bayar"])} − ({n(PP[t]["am_awal"])} + {n(PP[t]["am_baru"])}) = {n(PP[t]["akhir"])}'); w()
    tab('Pool overhead (K-29 sampai K-32)', ['Pool', 'Nilai dasar', 'Variabel', 'Tetap', 'Mengikuti kegiatan', 'Alokasi ritel', 'Alokasi kantor'],
        [[p, n(co['pool'][p]), n(co['var'][p]), n(co['tet'][p]), n(co['gerak'].get(p, 0)), n(co['alok'][p, RT]), n(co['alok'][p, KN])] for p in G])
    w(f'Beban kapasitas menganggur = {n(j(co["tet"]))} × (1 − {n(v["fs"], 6)}) = {n(co["idle"])}.'); w()
    tab('Beban pokok per zona (K-34)', ['Zona', 'Bahan', 'Upah langsung', 'Energi', 'Overhead (alokasi + kegiatan)', 'Beban pokok'],
        [[z, n(co['bahan'][z]), n(co['upah'][z]), n(co['en'][z]), f'{n(co["ovh_a"][z])} + {n(co["ovh_g"][z])}', n(co['hpp_z'][z])] for z in Z])
    w(f'- **Beban pokok penjualan** = {n(co["hpp_z"][RT])} + {n(co["hpp_z"][KN])} + {n(co["idle"])} = **{n(co["hpp"])}**; laba kotor {n(x["pend"] - co["hpp"])}')
    w(f'- Memo: biaya operasi gedung {n(co["gedung"])}; NOI {n(co["noi"])}')
    w(f'- Dasar tagihan (K-90) = neto − diperhitungkan − selisih: ' + '; '.join(f'{c} {n(r["tagihan"][c])}' for c in C))
    w(f'- Piutang = dasar × {n(1 + tppn, 4)} × hari ÷ {D}: ' + '; '.join(f'{c} {n(r["piut"][c])} (cadangan {n(r["ckpn"][c])})' for c in C) + f'. Beban kerugian = {n(j(r["ckpn"]))} − {n(j(s0["ckpn"]))} = {n(r["bck"])}')
    w(f'- **Beban penjualan** = {jml(("promosi", r["promosi"]), ("listing", r["listing"]), ("SDM", s["JUAL"]["tot"]), ("penyusutan", r["pj"]["JUAL"]), ("kerugian piutang", r["bck"]), ("komisi agen", r["komisi"]))} = **{n(r["bj"])}**')
    w(f'- **Beban umum** = {jml(("tunai", r["ga_tot"]), ("SDM", s["UMUM"]["tot"]), ("penyusutan", r["pj"]["UMUM"]), ("imbalan kerja", r["imbal"]), ("amortisasi", PP[t]["amort"]), ("biaya bersama", r["bersama"]))} = **{n(r["bu"])}**')
    w(f'- **Lain-lain** = {jml(("pelepasan aset", r["lepas"]), ("jaminan dipotong", r["dpot"]), ("lain", r["ll"]), ("provisi", -r["prb"]))} = **{n(r["lain"])}**')
    w(f'- **Laba usaha** = {n(x["pend"])} − {n(co["hpp"])} − {n(r["bj"])} − {n(r["bu"])} + ({n(r["lain"])}) = **{n(r["ebit"])}**; penyusutan {n(r["peny"])}; EBITDA {n(r["ebit"] + r["peny"])}')
    w(f'- **Beban keuangan** = {n(s0["ki"])} × 10,5% ÷ 12 = {n(r["b_ki"])}; revolver {n(r["b_rk"])}; sewa {n(l_["bunga"])}; − pendapatan bunga {n(r["pbunga"])} → **{n(r["keu"])}**. Laba sebelum pajak **{n(r["lsp"])}**')
    w(f'- **Pajak** (K-83, K-85): kena pajak kumulatif {n(r["pkp"])} × 22% = {n(r["pph_ytd"])}; bulan ini {n(r["pphb"])}; tangguhan {n(r["btg"])}. **Laba bersih {n(r["lb"])}**; komprehensif {n(r["lb"] + r["ocib"])}')
    w(f'- **PPN**: keluaran = 11% × ({" + ".join(n(r["dasar_k"][c]) for c in C)}) = {n(r["ppn_k"])}; dasar non-bahan {jml(("beban umum", r["ga_tot"]), ("biaya operasi tunai", co["tunai"]), ("promosi", r["promosi"]), ("listing", r["listing"]), ("komisi agen", r["komisi"]))} = {n(r["dasar_lain"])}; '
      f'masukan = ({n(bh["beli_rp"])} + {n(r["dasar_lain"])} + {n(r["capex"])} + {n(x["capex_prop"])}) × 11% × 0,95 = {n(r["ppn_m"])}; setoran {n(r["setor"])}; saldo {n(s0["ppn"])} + {n(r["ppn_k"])} − {n(r["ppn_m"])} − {n(r["setor"])} = **{n(r["ppn"])}**')
    w(f'- **Utang PPh** = {n(s0["pph"])} + {n(r["pphb"])} − {n(r["pph25"])} − {n(r["pph29"])} = **{n(r["upph"])}**')
    w(f'- Utang usaha {n(bh["beli_rp"])} × {n(fm, 4)} × 30 ÷ {D} = {n(r["ub"])}; utang lain {n(r["dasar_lain"])} × {n(fm, 4)} × 30 ÷ {D} = {n(r["ul"])}; akrual ({n(r["ga_tot"])} + {n(co["tunai"])}) × 6 ÷ {D} = {n(r["akr"])}; imbalan kerja {n(r["imb"])}; provisi {n(r["prov"])}')
    w(f'- **Aset modal kerja** = {jml(("piutang", j(r["piut"])), ("cadangan", -j(r["ckpn"])), ("bahan", bh["ev"]), ("aset kontrak", j(x["ak"])), ("insentif", j(x["ins"])), ("sewa garis lurus", j(x["gl"])), ("dibayar di muka", PP[t]["akhir"]))} = **{n(r["mka"])}**')
    w(f'- **Liabilitas modal kerja** = {jml(("utang usaha", r["ub"]), ("utang lain", r["ul"]), ("akrual", r["akr"]), ("THR", r["thr"]), ("gaji", r["ug"]), ("BPJS", r["ubp"]), ("bonus", r["bon"]), ("imbalan", r["imb"]), ("PPh", r["upph"]), ("PPN", r["ppn"]), ("provisi", r["prov"]), ("sewa di muka", j(x["mk"])), ("jaminan", j(x["dp"])))} = **{n(r["mkl"])}**')
    w(f'- **Arus kas operasi** = {jml(("laba bersih", r["lb"]), ("penyusutan", r["peny"]), ("tangguhan", r["btg"]), ("pelepasan", -r["lepas"]), ("aset modal kerja", -(r["mka"] - s0["mka"])), ("liabilitas modal kerja", r["mkl"] - s0["mkl"]), ("pengukuran kembali", -r["ukur"]))} = **{n(r["op"])}**')
    w(f'- **Investasi** = {n(r["hasil"])} − {n(r["capex"])} − {n(x["capex_prop"])} = **{n(r["inv"])}**; **pendanaan** = −{n(r["angs"])} − pokok sewa {n(l_["pokok"])} − dividen {n(r["div"])} + revolver {n(r["rv"])} = **{n(r["fin"])}**')
    w(f'- **Kas akhir** = {n(s0["kas"])} + ({n(r["op"])}) + ({n(r["inv"])}) + ({n(r["fin"])}) = **{n(r["kas"])}** (di atas kas minimum 5 miliar)')
    w(f'- **Neraca**: aset = {jml(("kas", r["kas"]), ("modal kerja", r["mka"]), ("nilai buku", r["fh"] - r["fk"]), ("AdP", r["adp"]), ("hak guna", l_["rou"]), ("properti investasi", x["pr"]), ("pajak tangguhan", r["dta"]))} = **{n(r["aset"])}**; '
      f'liabilitas = {jml(("modal kerja", r["mkl"]), ("pinjaman", r["ki"] + r["rk"]), ("sewa", l_["liab"]))} = **{n(r["liab"])}**; ekuitas = {jml(("modal", r["modal"]), ("saldo laba", r["sl"]), ("OCI", r["aoci"]))} = **{n(r["ek"])}**; selisih {n(r["aset"] - r["liab"] - r["ek"])}'); w()
w('## 4. Akun TB'); w()
w('Baris `AKUN:` memakai debit positif dan kredit negatif. Akun neraca adalah saldo akhir dan akun laba rugi kumulatif sejak Januari, dengan isi menurut KEBIJAKAN O.2. '
  'Tiap bulan jumlah semua akun neraca tepat nol. Jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE, yang dicatat dobel.'); w()
w('Akun `HPP` hanya berisi nilai bahan perawatan gedung yang dipakai kedua zona (K-24, K-27), kumulatif; ini bukan beban pokok penjualan laporan. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris.'); w()
tab('Akun HPP', ['Bulan', 'Pemakaian Rp bulan itu', 'Saldo akun', 'Pembanding: saldo awal + pembelian kumulatif − saldo akhir'],
    [[t, ' + '.join(n(CO[t]['bahan'][z]) for z in Z) + f' = {n(BH[t]["use_rp"])}', n(sum(BH[y]['use_rp'] for y in T[:i + 1])),
      f'{n(BH[T[0]]["sv"])} + {n(sum(BH[y]["beli_rp"] for y in T[:i + 1]))} − {n(BH[t]["ev"])} = {n(BH[T[0]]["sv"] + sum(BH[y]["beli_rp"] for y in T[:i + 1]) - BH[t]["ev"])}'] for i, t in enumerate(T)])
w('## 5. Pemeriksaan sendiri'); w()
pr = periksa(); assert all(y == 0 for *_, y in pr)
w(f'{len(pr)} identitas dihitung dengan pecahan penuh dan semuanya tepat nol:'); w()
for nama in dict.fromkeys(q_[1] for q_ in pr): w(f'- {nama}')
w()
tab('Angka penutup', ['Bulan', 'Jumlah aset', 'Liabilitas + ekuitas', 'Kas akhir'], [[t, n(R[t]['aset']), n(R[t]['liab'] + R[t]['ek']), n(R[t]['kas'])] for t in T])
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(B).rstrip() + '\n')
print('KUNCI.md', len(B), 'baris')
