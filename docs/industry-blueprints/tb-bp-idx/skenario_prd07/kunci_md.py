# Membangkitkan KUNCI.md PRD-07 dari hitung.py: cerita, masukan, dan aritmetika per pos per bulan. DATA REKAAN.
exec(open('/home/claude/skenario_prd07/hitung.py').read().split("if __name__ == '__main__':")[0])

def f(x, d=0):
    x = F(x); s = f"{abs(float(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
    return ('-' if x < 0 and float(x) != 0 else '') + s
def q(x, d=4):
    x = F(x)
    if x.denominator == 1: return f(x, 0)
    s = f"{float(x):.{d}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',')
def pc(x): return q(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari 2027', '2027-02': 'Februari 2027', '2027-03': 'Maret 2027'}
L = []
def w(s=''): L.append(s)
def tab(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()

w('# KUNCI PRD-07: peternakan ruminansia (REKAAN)')
w()
w('Semua angka di dokumen ini **REKAAN**, dibuat untuk back test. Tidak ada data perusahaan, orang, merek, atau kota nyata. '
  'Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` PRD-07 saja; pembulatan hanya saat menulis. '
  'Angka di bawah ditampilkan dibulatkan; `kunci.csv` dan `kunci_rinci.csv` ditulis dari pecahan yang sama.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah peternakan ruminansia rekaan menjalankan tiga kelompok ternak di tiga pen:')
w('- **kelompok penggemukan sapi**: sapi bakalan digemukkan lalu dijual hidup atau dipotong. Pada Februari masuk 100 ekor bakalan berat. '
  'Sebagian (40%) diukur dengan nilai wajar.')
w('- **kelompok induk perah**: induk laktasi penghasil susu; tidak ada ekor masuk; afkir kecil di Februari. Biaya pemeliharaan langsung menjadi biaya susu.')
w('- **kelompok kambing dan domba**: dikelola bersama peternak plasma (tarif kemitraan per kg hidup dipanen); sebagian induk diperah. '
  'Pada Maret kelompok ini dipindah ke pen penggemukan karena kandangnya diperbaiki.')
w()
w('Produk: ternak hidup, karkas dan daging (persentase karkas 50%), susu segar mutu baik dan mutu standar. Empat kanal: pedagang ternak dan jagal, '
  'rumah potong dan pengolah daging, pengolah susu dan koperasi, ritel dan horeka. Kejadian lapis umum: kenaikan upah 5% di Januari, mesin perah baru '
  '(belanja Januari dan Februari, siap pakai Februari), sewa lahan hijauan mulai Februari, setoran modal Februari, THR dibayar Maret, '
  'kendaraan lama dijual Maret, dividen Maret.')
w()
w('## 2. Masukan')
w()
w('### 2.1 Kalender dan indeks')
tab(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Naik upah', 'Indeks upah'],
    [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Indeks bulan t = hasil kali (1 + tarif) sampai dan termasuk bulan t (K-07).')
w()
w('### 2.2 Kelompok ternak')
tab(['Isian'] + H, [
    ['Populasi awal (ekor)'] + [O['pop'][h] for h in H],
    ['Umur awal (hari)'] + [O['umur'][h] for h in H],
    ['Bobot awal (kg/ekor)'] + [O['bobot'][h] for h in H],
    ['Saldo biaya akumulasi awal (Rp)'] + [f(O['bio'][h]) for h in H],
    ['Saldo penyesuaian nilai wajar awal (Rp)'] + [f(O['adj'][h]) for h in H],
    ['Ekor masuk Jan / Feb / Mar'] + [' / '.join(str(v) for v in MASUK.get(h, [0, 0, 0])) for h in H],
    ['Mati saat tiba'] + [pc(MATI_TIBA.get(h, 0)) for h in H],
    ['Mortalitas bulanan'] + [pc(MORT[h]) for h in H],
    ['Culling bulanan'] + [pc(CULL[h]) for h in H],
    ['Porsi dijual/dipotong Jan / Feb / Mar'] + [' / '.join(pc(v) for v in PORSI_JUAL[h]) for h in H],
    ['Porsi bulan Jan / Feb / Mar'] + [' / '.join(q(v) for v in PORSI_BULAN[h]) for h in H],
    ['Porsi ekor laktasi'] + [pc(PORSI_LAKTASI.get(h, 0)) if h in PORSI_LAKTASI else 'kosong' for h in H],
    ['Liter per ekor laktasi per hari'] + [q(LITER[h]) if h in LITER else 'kosong' for h in H],
    ['Berat per liter (kg)'] + [q(BERAT_LITER[h]) if h in BERAT_LITER else 'kosong' for h in H],
    ['Umur saat masuk (hari)'] + [UMUR_MASUK.get(h, 'kosong') for h in H],
    ['Bobot kirim (kg/ekor)'] + [BOBOT_KIRIM.get(h, 'kosong') for h in H],
    ['Susut perjalanan'] + [pc(SUSUT_JALAN[h]) if h in SUSUT_JALAN else 'kosong' for h in H],
    ['Harga bakalan (Rp/kg kirim)'] + [f(HARGA_BAKALAN[h]) if h in HARGA_BAKALAN else 'kosong' for h in H],
    ['Pertambahan bobot harian (kg)'] + [q(ADG[h]) for h in H],
    ['Jam orang per ekor-hari'] + [q(JO[h]) for h in H],
    ['Luas pen (m2)'] + [LUAS[h] for h in H],
    ['Pen Jan / Feb / Mar'] + [' / '.join(PEN[h]) for h in H],
    ['Bahan kering per ekor per hari (kg)'] + [q(BK[h]) for h in H],
    ['Porsi biaya dikapitalisasi'] + [pc(PORSI_KAPITAL[h]) if h in PORSI_KAPITAL else 'kosong' for h in H],
    ['Umur afkir (hari)'] + [UMUR_AFKIR.get(h, 'kosong') for h in H],
    ['Porsi nilai wajar'] + [pc(PORSI_NW[h]) if h in PORSI_NW else 'kosong' for h in H],
    ['Harga wajar (Rp/kg hidup)'] + [f(HARGA_WAJAR[h]) if h in HARGA_WAJAR else 'kosong' for h in H],
    ['Biaya untuk menjual'] + [pc(BIAYA_JUAL_NW[h]) if h in BIAYA_JUAL_NW else 'kosong' for h in H],
    ['Tarif kemitraan (Rp/kg hidup dipanen)'] + [f(TARIF_PLASMA[h]) if h in TARIF_PLASMA else 'kosong' for h in H],
    ['Porsi ekor culling dijual'] + [pc(PORSI_AFKIR_JUAL[h]) if h in PORSI_AFKIR_JUAL else 'kosong' for h in H],
    ['Harga afkir (Rp/kg hidup)'] + [f(HARGA_AFKIR[h]) if h in HARGA_AFKIR else 'kosong' for h in H],
    ['Bauran mutu susu (baik / standar)'] + [' / '.join(pc(BAURAN_MUTU.get((h, p), 0)) for p in (PB, PT_)) for h in H],
    ['Bauran jual (hidup / karkas)'] + [' / '.join(pc(BAURAN_JUAL.get((h, p), 0)) for p in (PH, PK)) for h in H]])
w(f'Bobot tiba penggemukan = 400 × (1 − 4%) = {q(F(400) * F("0.96"))} kg. Harga per ekor masuk = 50.000 × 400 = {f(HARGA_MASUK[PS])} (K-28, memakai bobot kirim). '
  f'Hari pembayaran plasma {HARI_PLASMA}; saldo awal utang plasma {f(O["plasma"])}. Saldo awal ekor masuk kumulatif (memo): '
  + ', '.join(f'{h} {O["masuk_kum"][h]}' for h in H) + '.')
w()
w('### 2.3 Pen')
tab(['Pen', 'Jumlah pen', 'Kapasitas ekor per pen', 'Hari kosong', 'Anak kandang per pen', 'Jam kerja per orang per hari', 'Upah borongan (Rp/ekor-hari)'],
    [[s, JML_PEN[s], KAP_PEN[s], HARI_KOSONG[s], q(ORANG_PEN[s]), JAM_ORANG_HARI[s], f(TARIF_BORONG[s]) if s in TARIF_BORONG else 'kosong'] for s in S])
w(f'Utilisasi kandang normal Jan / Feb / Mar: {" / ".join(pc(v) for v in KAPN)}. Tarif jam harian {f(TARIF_JAM)} (harga Des 2026). '
  f'Pekerja harian (memo) {HC_HARIAN} orang.')
w()
w('### 2.4 Bahan')
tab(['Bahan', 'Kg segar per kg BK', 'Selisih pakai', 'Harga Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Harga awal', 'Saldo awal Rp'],
    [[m, q(SEGAR[m]) if m in SEGAR else 'kosong', pc(SELISIH[m]) if m in SELISIH else 'kosong', ' / '.join(f(v) for v in HARGA_BAHAN[m]),
      DIO_BAHAN[m], f(O['stok_b'][m]), f(O['hrg_b'][m]), f(O['saldo_b'][m])] for m in M])
w('Porsi ransum bahan kering dan pemakaian lain per ekor-hari:')
tab(['Kelompok'] + M, [[h] + [(pc(RANSUM[(h, m)]) + ' ransum' if (h, m) in RANSUM else (q(OBAT[(h, m)]) + ' per ekor-hari' if (h, m) in OBAT else '-')) for m in M] for h in H])
w('Dosis karantina per ekor masuk (penggemukan): obat dan vitamin 2, vaksin 1.')
w('Pemakaian per ekor-hari (K-24) = bahan kering × porsi ransum × kg segar per kg BK + obat per ekor-hari:')
tab(['Kelompok'] + M, [[h] + [q(KONS[(h, m)], 6) for m in M] for h in H])
w('### 2.5 Pool overhead peternakan (harga Des 2026)')
tab(['Pool', 'Dasar per bulan', 'Porsi variabel', 'Basis'], [[g, f(POOL_DASAR[g]) if g in POOL_DASAR else 'dari lapis umum',
                                                             pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong', POOL_BASIS[g]] for g in G])
w(f'Tarif listrik dan air kandang per ekor-hari Jan / Feb / Mar: {" / ".join(f(v) for v in TARIF_LISTRIK)}. '
  f'Tarif sanitasi: {" / ".join(f(v) if v else "kosong" for v in TARIF_SANITASI)}. Porsi biaya bersama engine = 1.')
w()
w('### 2.6 Produk, kanal, harga')
tab(['Produk', 'Hari stok', 'Susut persediaan', 'Stok awal (kg)', 'Biaya per kg awal', 'Saldo awal Rp'],
    [[p, DIO_STOK[p], pc(SUSUT_STOK[p]) if p in SUSUT_STOK else 'kosong', f(O['stok_p'][p]), f(O['hrg_p'][p]), f(O['saldo_p'][p])] for p in P])
w(f'Persentase karkas {pc(PERSEN_KARKAS)}, jadi susut pengolahan karkas = 1 − 50% = 50%.')
rows = []
for (p, c), v in PORSI_KANAL.items():
    hk = F(HARGA_KG.get((p, c), 0)); hl = F(HARGA_LITER.get((p, c), 0))
    rows.append([p, c, pc(v), f(hk) if hk else '-', f(hl) if hl else '-', f(hk + hl / BERAT_LITER[IP], 4),
                 pc(DISKON.get((p, c), 0)), pc(KLAIM.get((p, c), 0)), pc(RETUR.get((p, c), 0))])
tab(['Produk', 'Kanal', 'Porsi kanal', 'Harga ternak Rp/kg', 'Harga susu Rp/liter', 'Harga daftar Rp/kg (K-11)', 'Potongan', 'Klaim', 'Retur'], rows)
w('Harga daftar susu per kg = harga per liter ÷ 1,03 (berat per liter kelompok induk perah).')
tab(['Kanal', 'Ongkos kirim Rp/kg', 'Komisi', 'Beban jual khusus Jan / Feb / Mar', 'Listing per bulan', 'Hari piutang', 'Cadangan kerugian', 'Porsi kena PPN', 'Piutang awal', 'Cadangan awal'],
    [[c, f(KIRIM_UNIT.get(c, 0)), pc(KOMISI.get(c, 0)), ' / '.join(f(v) for v in BEBAN_JUAL_LAIN.get(c, [0, 0, 0])), f(LISTING.get(c, 0)), DSO[c],
      pc(CKPN_PCT.get(c, 0)), pc(PKENA[c]), f(O['piutang'][c]), f(O['ckpn'][c])] for c in C])
w('### 2.7 Lapis umum')
tab(['Kelompok SDM', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang gaji awal', 'Utang BPJS awal', 'Utang THR awal'],
    [[k, HC[k], f(GP[k]), f(TJ[k]), pc(LEMBUR.get(k, 0)), f(O['gaji'][k]), f(O['bpjs'][k]), f(O['thr'][k])] for k in K])
w(f'THR 1× dibayar bulan {BULAN_THR}; bonus 1× dibayar bulan {BULAN_BONUS}; utang THR awal = orang × (gaji + tunjangan lama) × 9 ÷ 12. '
  f'BPJS: Kesehatan {pc(TKES)} (batas {f(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {f(BJP)}). '
  f'Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}, hari akrual {HAKR}. Imbalan kerja {f(IMBAL)} per bulan; pesangon Februari {f(6000000)}; '
  f'pengukuran kembali Maret {f(6000000)} (rugi).')
w()
w('Beban umum dasar per bulan (departemen keuangan dan umum): ' + '; '.join(f'{k_.split(".")[-1]} {f(v)}' for k_, v in GA.items())
  + f'. Biaya bersama grup {f(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar {f(PROMOSI)}.')
w()
tab(['Aset', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Perolehan', 'Harga awal', 'Akumulasi awal', 'Kejadian'],
    [[a_, AS[a_][0], AS[a_][1], f(AS[a_][2]), AS[a_][3] or '-', f(AS[a_][4]), f(AS[a_][5]),
      ('belanja Jan 150 juta dan Feb 250 juta, siap Feb' if a_ in SIAP else ('dijual Maret 150 juta' if a_ in LEPAS else '-'))] for a_ in A])
w(f'Sewa {SEWA} (tujuan {SEWA_TUJUAN}): mulai {SEWA_MULAI}, {SEWA_MASA} bulan, {f(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} setahun. '
  f'Biaya dibayar di muka: saldo awal {f(O["prepaid"])}, bayar Januari {f(12000000)}, masa manfaat {MASA_MANFAAT} bulan. '
  f'Provisi: beban {f(2000000)} per bulan, pakai Maret {f(3000000)}, saldo awal {f(O["provisi"])}.')
w()
w(f'Pinjaman: kredit investasi saldo awal {f(O["pinjaman"]["kredit investasi"])}, bunga 12%, angsuran {f(ANGSURAN)} per bulan; rekening koran saldo awal '
  f'{f(O["pinjaman"]["rekening koran"])}, bunga 15%, plafon {f(PLAFON)}; kas minimum {f(KAS_MIN)}. Setoran modal Februari {f(500000000)}; dividen Maret {f(100000000)}.')
w()
w(f'Pajak: PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}; PPh badan {pc(TPPH)}, koreksi fiskal {f(KOREKSI)} per bulan, PPh 25 {f(PPH25)} per bulan; '
  f'saldo pajak tangguhan akhir Jan / Feb / Mar {" / ".join(f(v) for v in PT_SALDO)} (awal {f(O["pt"])}). Hari utang bahan {DPO_B}, hari utang lain {DPO_L}. '
  f'Uang muka pelanggan (ritel dan horeka) {" / ".join(f(v) for v in UM_PELANGGAN[CH])} (awal {f(5000000)}); uang muka pemasok {" / ".join(f(v) for v in UM_PEMASOK)} (awal {f(O["um_pemasok"])}). '
  f'Lain-lain Februari {f(1000000)}; pendapatan bunga {f(PDPT_BUNGA)} per bulan.')
w()
w('### 2.8 Neraca pembuka 31 Des 2026')
tab(['Pos', 'Rp'], [
    ['Kas', f(O['kas'])], ['Piutang usaha', f(sum(O['piutang'].values()))], ['Cadangan kerugian piutang', f(-sum(O['ckpn'].values()))],
    ['Persediaan bahan', f(sum(O['saldo_b'].values()))], ['Persediaan hasil', f(sum(O['saldo_p'].values()))],
    ['Aset biologis, biaya akumulasi', f(sum(O['bio'].values()))], ['Aset biologis, penyesuaian nilai wajar', f(sum(O['adj'].values()))],
    ['Uang muka pemasok', f(O['um_pemasok'])], ['Biaya dibayar di muka', f(O['prepaid'])],
    ['Aset tetap neto', f(OPEN['fa'])], ['Aset pajak tangguhan', f(O['pt'])], ['**Jumlah aset**', f(OPEN['aset'])],
    ['Utang usaha', f(O['utang_bahan'])], ['Utang lain-lain', f(O['utang_lain'])], ['Uang muka pelanggan', f(sum(O['um_pelanggan'].values()))],
    ['Akrual', f(O['akrual'])], ['Utang THR', f(sum(O['thr'].values()))], ['Utang gaji', f(sum(O['gaji'].values()))],
    ['Utang BPJS', f(sum(O['bpjs'].values()))], ['Liabilitas imbalan kerja', f(O['imbalan'])], ['Utang PPN', f(O['ppn'])],
    ['Provisi', f(O['provisi'])], ['Utang plasma', f(O['plasma'])], ['Pinjaman bank', f(sum(O['pinjaman'].values()))],
    ['**Jumlah liabilitas**', f(OPEN['liab'])], ['Modal disetor', f(O['modal'])], ['Saldo laba (penyeimbang)', f(O['saldo_laba'])]])
w(f'Aset modal kerja pembuka {f(OPEN["mka"])}; liabilitas modal kerja pembuka {f(OPEN["mkl"])}.')
w()

# ---------------------------------------------------------------- hitungan per bulan
for i, t in enumerate(T):
    D = DAYS[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; I = IINF[t]
    w(f'## 3.{i + 1} Hitungan {NB[t]} ({D} hari)')
    w()
    w('### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), hasil (K-22)')
    for h in H:
        p_ = POPL[t][h]
        w(f'**{h}** (di {p_["pen"]})')
        w(f'- ekor masuk hidup = {q(p_["masuk"])} × (1 − {pc(p_["mt"])}) = {q(p_["masuk_hidup"])}; tersedia = {q(p_["pop0"])} + {q(p_["masuk_hidup"])} = {q(p_["tersedia"])}')
        w(f'- mati = {q(p_["masuk"])} × {pc(p_["mt"])} + {q(p_["tersedia"])} × {pc(MORT[h])} = {q(p_["mati"])}; culling = {q(p_["tersedia"])} × {pc(CULL[h])} = {q(p_["cull"])}')
        w(f'- hidup sebelum panen = {q(p_["tersedia"])} × (1 − {pc(MORT[h])} − {pc(CULL[h])}) = {q(p_["hidup"])}; dipanen = × {pc(p_["pj"])} = {q(p_["panen"], 6)}')
        w(f'- populasi akhir = {q(p_["pop0"])} + {q(p_["masuk"])} − {q(p_["mati"])} − {q(p_["cull"])} − {q(p_["panen"], 6)} = **{q(p_["pop"], 6)}**')
        w(f'- ekor-hari = [{q(p_["pop0"])} + ({q(p_["neto"], 6)}) × {q(p_["pb"])}] × {D} = **{q(p_["eh"], 6)}**; produktif = × {pc(p_["pl"])} = {q(p_["eh_prod"], 6)}')
        if p_['masuk'] == 0:
            w(f'- tanpa ekor masuk: umur = {q(p_["umur0"])} + {D} = **{q(p_["umur"])}**; bobot = {q(p_["bobot0"])} + {q(ADG[h])} × {D} = **{q(p_["bobot"])}** kg')
        else:
            w(f'- ada ekor masuk: umur = {UMUR_MASUK[h]} + {D} × {q(p_["pb"])} = **{q(p_["umur"])}**; bobot = {q(p_["bobot_tiba"])} + {q(ADG[h])} × {D} × {q(p_["pb"])} = **{q(p_["bobot"])}** kg (seluruh kelompok)')
        w(f'- bobot hidup populasi = {q(p_["pop"], 6)} × {q(p_["bobot"])} = {q(p_["kg_hidup"], 4)} kg; bobot hidup dipanen = {q(p_["panen"], 6)} × {q(p_["bobot"])} = **{q(p_["panen_kg"], 4)}** kg')
        w(f'- susu = {q(p_["eh_prod"], 6)} × {q(LITER.get(h, 0))} = {q(p_["liter"], 4)} liter × {q(BERAT_LITER.get(h, 0))} = **{q(p_["hasil_kg"], 4)}** kg; keluaran = {q(p_["keluaran"], 4)} kg; jam orang = {q(p_["eh"], 6)} × {q(JO[h])} = {q(p_["jo"], 4)}')
    w()
    w('### B. Pen: kapasitas, utilisasi, jam kurang (K-23, K-23a)')
    tab(['Pen', 'Kapasitas ekor-hari', 'Ekor-hari terisi', 'Jam orang dibutuhkan', 'Jam orang tersedia', 'Jam kurang'],
        [[s, f'{JML_PEN[s]} × {KAP_PEN[s]} × ({D} − {HARI_KOSONG[s]}) = {f(cap["kap"][s])}', q(cap['eh_s'][s], 4), q(cap['jo_s'][s], 4),
          f'{q(cap["orang"][s])} × {JAM_ORANG_HARI[s]} × {cap["hk"]} = {q(cap["jo_av"][s])}', q(cap['kurang'][s], 4)] for s in S])
    w(f'Utilisasi rata-rata = {q(cap["eh_tot"], 4)} ÷ {f(sum(cap["kap"].values()))} = **{q(cap["util"], 6)}**. '
      f'Faktor serap = min(1; {q(cap["util"], 6)} ÷ {q(cap["kapn"])}) = **{q(cap["fs"], 6)}** (K-31).')
    w()
    w('### C. Bahan (K-25..K-27)')
    tab(['Kelompok'] + M, [[h] + [q(USE[t][(h, m)]['ren'], 3) for m in M] for h in H])
    w('Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk × dosis) × (1 + selisih pakai).')
    w()
    tab(['Bahan', 'Pemakaian', 'Stok target = pakai bulan berikut × hari stok ÷ hari', 'Unit dibeli', 'Nilai beli', 'Harga rata-rata', 'Bahan dipakai Rp', 'Stok akhir', 'Saldo akhir Rp'],
        [[m, q(v['pakai'], 3), f'{q(v["pakai_n"], 3)} × {DIO_BAHAN[m]} ÷ {D} = {q(v["target"], 3)}',
          f'max(0; {q(v["pakai"], 3)} + {q(v["target"], 3)} − {q(v["su"], 3)}) = {q(v["beli"], 3)}', f'× {f(v["harga"])} = {f(v["beli_rp"])}',
          f'({f(v["sv"])} + {f(v["beli_rp"])}) ÷ ({q(v["su"], 3)} + {q(v["beli"], 3)}) = {q(v["avg"], 4)}', f(v['dipakai']), q(v['akhir'], 3), f(v['ev'])]
         for m in M for v in [BHN[t][m]]])
    w(f'Pembelian bahan {f(x["beli_bahan"])}; pembelian ternak (K-28) = ' + ' + '.join(f'{q(POPL[t][h]["masuk"])} × {f(HARGA_MASUK[h])}' for h in H if POPL[t][h]['masuk'])
      + (' = ' if x['beli_ternak'] else 'nol; jumlah ') + f'{f(x["beli_ternak"])}. Pembelian bahan dan ternak = **{f(x["beli_b"])}**.')
    w()
    w('### D. SDM (K-51..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian = jam kurang {q(sum(cap["kurang"].values()), 4)} × {f(TARIF_JAM)} × {q(IUPAH[t])} = {f(Lg["harian"])}. '
      'Upah borongan = (' + ' + '.join(f'{q(cap["eh_s"][s], 4)} × {TARIF_BORONG[s]}' for s in S if s in TARIF_BORONG)
      + f') × {q(IUPAH[t])} = {f(Lg["borong"])}. Upah harian dan borongan = **{f(Lg["upah_hb"])}**.')
    w()
    tab(['Kelompok', 'Dasar upah', 'Gaji (dengan lembur)', 'Harian+borongan', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'],
        [[k, f(v['dasar']), f(v['gaji']), f(v['upah_hb']), f(v['thr']), f(v['bon']), f(v['bpjs']), f(v['tot']), f(v['ug']), f(v['ub']), f(v['thr_ak']), f(v['bon_ak'])]
         for k in K for v in [SD[t][k]]])
    w(f'Dasar upah = (gaji pokok + tunjangan) × {q(IUPAH[t])}; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; '
      f'BPJS = orang × [min(dasar; batas) × tarif] lima program; utang gaji = (gaji + harian/borongan) × {HBG} ÷ {D}; utang BPJS = BPJS × {HBB} ÷ {D}.'
      + (f' THR dibayar bulan ini: {f(sum(SD[t][k]["thr_bayar"] for k in K))}.' if int(t[-2:]) == BULAN_THR else ''))
    w()
    w('### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tab(['Aset', 'Belanja modal', 'Penyusutan', 'Harga perolehan akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba pelepasan'],
        [[a_, f(v['capex']), f(v['peny']), f(v['h']), f(v['ak']), f(v['adp']), f(v['laba'])] for a_ in A for v in [FA[t][a_]]])
    v = LS[t]
    w(f'Sewa: nilai kini anuitas di muka = {f(PV, 2)}; bulan ini tambah {f(v["tambah"], 2)}, bunga {f(v["bunga"], 2)}, bayar {f(v["bayar"])}, '
      f'liabilitas akhir {f(v["liab"], 2)}; penyusutan hak guna {f(v["peny"], 2)}, aset hak guna akhir {f(v["rou"], 2)}. '
      f'Biaya dibayar di muka: {f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − amortisasi {f(PP[t]["amort"])} = {f(PP[t]["akhir"])}.')
    w(f'Penyusutan PABRIK {f(peny_tuj(t, "PABRIK"), 2)}; JUAL {f(peny_tuj(t, "JUAL"), 2)}; UMUM {f(peny_tuj(t, "UMUM"), 2)}; jumlah **{f(x["peny_tot"], 2)}**.')
    w()
    w('### F. Pool dan alokasi overhead (K-29..K-33)')
    tab(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
        [[g, f(c_['pool'][g]), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['gerak'].get(g, 0))] for g in G])
    w(f'Pool tunai dasar = dasar × {q(I, 9)}. Listrik bertarif = {TARIF_LISTRIK[i]} × {q(cap["eh_tot"], 4)} × {q(I, 9)} = {f(c_["gerak"]["listrik dan air kandang"])}; '
      f'sanitasi bertarif = {TARIF_SANITASI[i]} × {q(cap["eh_tot"], 4)} × {q(I, 9)} = {f(c_["gerak"]["sanitasi dan biosekuriti"])}. '
      f'Beban kapasitas menganggur = jumlah tetap {f(sum(c_["tet"].values()))} × (1 − {q(cap["fs"], 6)}) = **{f(c_["idle"])}**. '
      f'Overhead farm tunai (pool 4–9 + bertarif) = {f(x["pool_tunai"])}.')
    w()
    tab(['Kelompok', 'Jam orang', 'Ekor-hari', 'Luas', 'Keluaran kg', 'Overhead teralokasi', 'Overhead mengikuti kegiatan', 'Overhead', 'Upah langsung'],
        [[h, q(POPL[t][h]['jo'], 3), q(POPL[t][h]['eh'], 3), LUAS[h], q(POPL[t][h]['keluaran'], 3), f(c['ovh_alok']), f(c['ovh_gerak']), f(c['ovh']), f(c['upah'])]
         for h in H for c in [CO[t][h]]])
    w(f'Tiap pool: (variabel + tetap terserap) × basis kelompok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG {f(Lg["tot"])} × jam orang kelompok ÷ {q(cap["jo_tot"], 3)}.')
    w()
    w('### G. Biaya kelompok dan aset biologis (K-34, K-35, K-35a, K-35b)')
    for h in H:
        c = CO[t][h]; b_ = BIO[t][h]; p_ = POPL[t][h]
        w(f'**{h}**')
        w(f'- biaya kelompok = pakan dan obat {f(c["pakan"])} + upah {f(c["upah"])} + overhead {f(c["ovh"])} = {f(c["biaya"])}; dikapitalisasi × {pc(c["pk"])} = **{f(c["kapital"])}**; langsung jadi biaya hasil {f(c["langsung"])}')
        w(f'- biaya tersedia = {f(b_["bio0"])} + beli ternak {f(b_["beli"])} + {f(c["kapital"])} = {f(b_["tersedia"])}; per ekor = ÷ ({q(p_["pop0"], 6)} + {q(p_["masuk"])}) = **{f(b_["per_ekor"], 2)}**')
        w(f'- beban kematian dan culling = ({q(p_["mati"])} + {q(p_["cull"])}) × per ekor = **{f(b_["kematian"])}**; biaya ternak dipanen = {q(p_["panen"], 6)} × per ekor = **{f(b_["panen_rp"])}**')
        w(f'- sisa hari produksi = max({D}; {UMUR_AFKIR.get(h, 0)} − {q(p_["umur"])} + {D}) = {q(b_["sisa_hari"])}; porsi amortisasi = {pc(p_["pl"])} × {D} ÷ {q(b_["sisa_hari"])} = {q(b_["p_amort"], 8)}; amortisasi = **{f(b_["amort"])}**')
        w(f'- saldo biaya akumulasi akhir = {f(b_["tersedia"])} − {f(b_["kematian"])} − {f(b_["panen_rp"])} − {f(b_["amort"])} = **{f(b_["bio"])}**')
        if b_['pnw']:
            w(f'- nilai wajar dikurangi biaya menjual = {q(p_["kg_hidup"], 4)} × {f(b_["hw"])} × (1 − {pc(b_["bj"])}) = {f(b_["nw"])}; saldo penyesuaian = {pc(b_["pnw"])} × ({f(b_["nw"])} − {f(b_["bio"])}) = **{f(b_["adj"])}**')
            w(f'- dilepas saat panen = {pc(b_["pnw"])} × ({q(p_["panen_kg"], 4)} × {f(b_["hw"])} × (1 − {pc(b_["bj"])}) − {f(b_["panen_rp"])}) = {f(b_["lepas"])}; keuntungan (kerugian) nilai wajar = {f(b_["adj"])} − {f(b_["adj0"])} + {f(b_["lepas"])} = **{f(b_["ubah"])}**')
        if b_['plasma']:
            w(f'- biaya kemitraan = {q(p_["panen_kg"], 4)} × {f(TARIF_PLASMA[h])} = **{f(b_["plasma"])}**')
        w(f'- biaya hasil berulang = {f(c["langsung"])} + {f(b_["amort"])} = {f(b_["berulang"])}; biaya ternak dipanen pindah ke persediaan = {f(b_["panen_rp"])} + {f(b_["lepas"])} + {f(b_["plasma"])} = {f(b_["pindah"])}')
    w(f'Utang plasma = {f(PLS[t]["tot"])} × {HARI_PLASMA} ÷ {D} = **{f(PLS[t]["utang"])}** (awal {f(PLS[t]["awal"])}; dibayar tunai {f(PLS[t]["bayar"])}).')
    w()
    w('### H. Produk jadi dan persediaan hasil (K-36a, K-36b)')
    tab(['Kelompok → produk', 'Kg', 'Biaya masuk'], [[f'{h} → {p}', q(PRD[t][(h, p)]['kg'], 3), f(PRD[t][(h, p)]['rp'])] for h in H for p in P if PRD[t][(h, p)]['kg']])
    w('Kg = (susu kg × bauran mutu + bobot hidup dipanen × bauran jual) × (1 − susut pengolahan); biaya = biaya hasil berulang × bauran mutu + biaya ternak dipanen pindah × bauran jual.')
    w()
    tab(['Produk', 'Produk jadi kg', 'Stok target', 'Susut kg', 'Volume jual', 'Stok akhir', 'Biaya rata-rata per kg', 'Beban pokok terjual', 'Beban susut', 'Saldo akhir Rp'],
        [[p, q(v['prod'], 3), f'{q(v["prod"], 3)} × {DIO_STOK[p]} ÷ {D} = {q(v["target"], 3)}', q(v['susut'], 3),
          f'{q(v["sk"], 3)} + {q(v["prod"], 3)} − {q(v["target"], 3)} − {q(v["susut"], 3)} = {q(v["jual"], 3)}', q(v['akhir'], 3),
          f'({f(v["sv"])} + {f(v["masuk_rp"])}) ÷ ({q(v["sk"], 3)} + {q(v["prod"], 3)}) = {q(v["avg"], 4)}', f(v['hpp']), f(v['b_susut']), f(v['ev'])]
         for p in P for v in [HSL[t][p]]])
    w('### I. Penjualan (K-10..K-16)')
    tab(['Produk', 'Kanal', 'Volume kg', 'Harga', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'],
        [[p, c, q(v['v'], 3), f(v['h'], 4), f(v['kot']), f(v['pot']), f(v['kl']), f(v['ret']), f(v['neto'])] for p in P for c in C for v in [x['rev'][(p, c)]] if v['v']])
    w('Penjualan ekor culling: ' + '; '.join(f'{h}: {q(POPL[t][h]["cull"])} × {q(POPL[t][h]["bobot"])} × {pc(PORSI_AFKIR_JUAL[h])} × {f(HARGA_AFKIR[h])} = {f(AFK[t][h])}' for h in H if h in HARGA_AFKIR)
      + f'. Jumlah {f(x["afkir"])}.')
    w(f'Pendapatan neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + '.')
    w()
    w('### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)')
    w(f'- **Pendapatan bersih** = {f(sum(x["neto_c"].values()))} + {f(x["afkir"])} = **{f(x["pend"])}**')
    w(f'- **Beban pokok** = produk terjual {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} + kematian dan culling {f(x["kematian"])} + susut persediaan {f(x["susut"])} = **{f(x["hpp"])}**; laba kotor **{f(x["pend"] - x["hpp"])}**')
    w(f'- pengiriman = ' + ' + '.join(f'{q(VOL_C[t][c], 3)} × {KIRIM_UNIT[c]}' for c in C if c in KIRIM_UNIT) + f' = {f(x["kirim"])}; komisi = '
      + ' + '.join(f'{f(x["neto_c"][c])} × {pc(KOMISI[c])}' for c in KOMISI) + f' = {f(x["komisi"])}; promosi = {f(PROMOSI)} × {q(I, 9)} = {f(x["promosi"])}; listing {f(x["listing"])}; khusus engine {f(x["khusus"])}')
    w(f'- piutang per kanal = neto × (1 + porsi kena PPN × 11%) × hari piutang ÷ {D}: ' + '; '.join(f'{c} {f(x["piut"][c])}' for c in C)
      + f'; cadangan {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = beban kerugian piutang {f(x["bck"])}')
    w(f'- **Beban penjualan** = {f(x["kirim"])} + {f(x["komisi"])} + {f(x["promosi"])} + {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + {f(x["bck"])} + {f(x["khusus"])} = **{f(x["bj"])}**')
    w(f'- **Beban umum** = beban umum tunai {f(sum(GA.values()))} × {q(I, 9)} = {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan kerja {f(IMBAL)} + amortisasi dibayar di muka {f(PP[t]["amort"])} + biaya bersama {f(x["bersama"])} = **{f(x["bu"])}**')
    w(f'- **Lain-lain** = laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(LAIN_LAIN.get(t, 0))} − provisi {f(x["prov_b"])} + nilai wajar {f(x["ubah_nw"])} = **{f(x["lain"])}**')
    w(f'- **Laba usaha** = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**; EBITDA = + {f(x["peny_tot"])} = **{f(x["ebitda"])}**')
    w(f'- **Beban keuangan** = bunga kredit investasi {f(x["ki0"])} × 12% ÷ 12 = {f(x["bunga_ki"])} + bunga rekening koran {f(x["rk0"])} × 15% ÷ 12 = {f(x["bunga_rk"])} + bunga sewa {f(LS[t]["bunga"])} − pendapatan bunga {f(PDPT_BUNGA)} = **{f(x["keu"])}**')
    w(f'- **Laba sebelum pajak** = **{f(x["lsp"])}**; penghasilan kena pajak kumulatif (dengan koreksi) = {f(x["pkp"])}; PPh tahun berjalan = max(0; itu) × 22% = {f(x["pph_ytd"])}; beban pajak kini = {f(x["pph_ytd"])} − {f(x["pph_ytd"] - x["pph"])} = **{f(x["pph"])}**')
    w(f'- beban pajak tangguhan = {f(x["pt0"])} − {f(x["pt"])} = {f(x["b_pt"])}; **laba bersih** = {f(x["lsp"])} − {f(x["pph"])} − ({f(x["b_pt"])}) = **{f(x["lb"])}**; OCI = {f(x["oci"])}; laba komprehensif {f(x["lb"] + x["oci"])}')
    w()
    w('### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)')
    w(f'- PPN keluaran = (' + ' + '.join(f'{f(x["neto_c"][c])} × {pc(PKENA[c])}' for c in C) + f' + culling {f(x["afkir"])}) × 11% = **{f(x["ppn_k"])}**')
    w(f'- dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead farm tunai {f(x["pool_tunai"])} + pengiriman {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + khusus {f(x["khusus"])} = **{f(x["dasar_lain"])}**')
    w(f'- PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + belanja modal {f(x["capex"])}) × 11% × 80% = **{f(x["ppn_m"])}**; setoran = {f(x["setor"])}; saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − {f(PPH25)} = **{f(x["pph_akhir"])}**')
    w(f'- utang usaha = {f(x["beli_b"])} × (1 + 11% × 80%) × {DPO_B} ÷ {D} = {f(x["ub"])}; utang lain-lain = {f(x["dasar_lain"])} × 1,088 × {DPO_L} ÷ {D} = {f(x["ul"])}; akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])}) × {HAKR} ÷ {D} = {f(x["akr"])}')
    w(f'- liabilitas imbalan kerja = {f(x["imb0"])} + {f(IMBAL)} − {f(PESANGON.get(t, 0))} + {f(x["ukur"])} = {f(x["imb"])}; provisi = {f(x["prov0"])} + {f(x["prov_b"])} − {f(x["prov_p"])} = {f(x["prov"])}')
    w(f'- **Aset modal kerja** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan bahan {f(x["pers_bahan"])} + persediaan hasil {f(x["pers_hasil"])} + aset biologis ({f(x["bio_biaya"])} + {f(x["bio_adj"])}) + uang muka pemasok {f(x["umpk"])} + dibayar di muka {f(x["prepaid"])} + PPN lebih bayar {f(max(Z, -x["ppn_akhir"]))} + PPh lebih bayar {f(max(Z, -x["pph_akhir"]))} = **{f(x["mka"])}**')
    w(f'- **Liabilitas modal kerja** = {f(x["ub"])} + {f(x["ul"])} + uang muka pelanggan {f(sum(x["ump"].values()))} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh {f(max(Z, x["pph_akhir"]))} + PPN {f(max(Z, x["ppn_akhir"]))} + provisi {f(x["prov"])} + plasma {f(x["plasma"])} = **{f(x["mkl"])}**')
    w(f'- **Arus kas operasi** = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"])} + pajak tangguhan {f(x["b_pt"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset modal kerja ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas modal kerja ({f(x["mkl"])} − {f(x["mkl0"])}) − pengukuran kembali {f(x["ukur"])} = **{f(x["op"])}**')
    w(f'- **Investasi** = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**; **pendanaan sebelum rekening koran** = −{f(ANGSURAN)} − pokok sewa {f(LS[t]["pokok"])} + setoran {f(x["setor_modal"])} − dividen {f(x["dividen"])} = **{f(x["fin0"])}**')
    w(f'- kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(KAS_MIN)}; saldo rekening koran awal {f(x["rk0"])} → tarik (lunasi) = **{f(x["rv"])}**; pendanaan **{f(x["fin"])}**; arus kas bersih {f(x["op"] + x["inv"] + x["fin"])}; **kas akhir {f(x["kas"])}**')
    w(f'- uji kas metode langsung: {f(x["kas0"])} + masuk {f(x["masuk"])} − keluar {f(x["keluar"])} = {f(x["kas_langsung"])} (selisih {f(x["kas"] - x["kas_langsung"])})')
    w(f'- **Jumlah aset** = kas {f(x["kas"])} + {f(x["mka"])} + aset tetap neto ({f(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {f(x["adp"])} + hak guna {f(x["rou"])} + pajak tangguhan {f(max(Z, x["pt"]))} = **{f(x["aset"])}**')
    w(f'- **Jumlah liabilitas** = {f(x["mkl"])} + kredit investasi {f(x["ki"])} + rekening koran {f(x["rk"])} + liabilitas sewa {f(x["liab_sewa"])} = **{f(x["liab"])}**')
    w(f'- **Ekuitas** = modal {f(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["dividen"])} = {f(x["sl"])}) + akumulasi OCI {f(x["akum_oci"])} = **{f(x["ek"])}**; aset − liabilitas − ekuitas = {f(x["aset"] - x["liab"] - x["ek"])}')
    w()

w('## 4. Pemeriksaan identitas (semua harus nol, dihitung dengan pecahan penuh)')
chk = periksa()
w(f'{len(chk)} butir diperiksa; yang tidak nol: {sum(1 for _, _, v in chk if v != 0)}. Jenis butir per bulan: aset = liabilitas + ekuitas; kas tidak langsung = kas langsung; '
  'kas awal + arus kas bersih = kas akhir; mutasi ekor dan mutasi Rp aset biologis per kelompok; biaya per ekor × ekor keluar dan sisa = biaya tersedia; '
  'mutasi unit dan Rp tiap bahan; bahan dipakai = jumlah biaya bahan kelompok; mutasi kg dan Rp tiap produk; volume jual = jumlah kanal; '
  'pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; SDM langsung = upah kelompok; biaya masuk persediaan = biaya hasil berulang + biaya panen pindah; '
  'aset biologis + persediaan hasil menutup (awal + biaya kelompok + beli ternak + plasma + untung nilai wajar − kematian − beban pokok produk − susut = akhir).')
w()
w('## 5. Bukti syarat skenario bagian P')
x1, x2, x3 = R[T[0]], R[T[1]], R[T[2]]
bk = [
    '1. Tiga bulan BP; 3 kelompok, 3 pen, 4 produk, 4 kanal, 7 bahan, 9 pool.',
    '2. Semua kelompok punya populasi, umur, bobot, dan biaya akumulasi awal; mortalitas dan culling tidak nol di semua kelompok.',
    f'3. Penggemukan menerima 100 ekor hanya di Februari (mati tiba 1%, susut 4%, karantina, harga bakalan, ADG tidak nol; porsi bulan 0,4). Induk perah tanpa ekor masuk. Kedua keadaan K-21 terpakai.',
    '4. Porsi dijual < 1 dan berbeda antarbulan; induk perah tidak panen di Januari dan Maret, afkir 2% di Februari; ternak hidup dan karkas diproduksi tiap bulan; persentase karkas 50%.',
    f'5. Induk perah: laktasi 75%, 18 liter, 1,03 kg/liter, bauran 80/20, kapitalisasi kosong, sisa hari produksi Januari {q(BIO[T[0]][IP]["sisa_hari"])} > 31. Kambing dan domba: kapitalisasi 60%, laktasi 30%, 1,2 liter, bauran 50/50, afkir 1.500 hari. Penggemukan: kapitalisasi 100%, tanpa susu.',
    f'6. Penempatan diisi tiap bulan; kambing dan domba pindah ke pen penggemukan di Maret. Faktor serap {q(CAP[T[0]]["fs"], 4)} / {q(CAP[T[1]]["fs"], 4)} / {q(CAP[T[2]]["fs"], 4)} (Februari terpotong menjadi 1).',
    f'7. Hari libur 5/4/5; jam orang per ekor-hari berbeda; Januari jam kurang kandang induk perah {q(CAP[T[0]]["kurang"][SI], 2)} dan nol di dua pen lain; tarif jam 15.000; borongan 400 dan 150, kandang induk perah kosong.',
    '8. Tiap kelompok punya ransum (porsi berjumlah 1; faktor segar 5, 1,15, 3) dan obat per ekor-hari; selisih pakai di tiga bahan; hari stok tidak nol; pemakaian berbeda antarbulan; silase tidak dibeli di Januari, bahan lain dibeli tiap bulan.',
    '9. Semua dasar pool tidak nol; tarif listrik diisi tiga bulan; tarif sanitasi kosong di Februari; porsi variabel pool 1, 4, 6.',
    '10. Penggemukan: porsi nilai wajar 40%, harga wajar 56.000, biaya menjual 3%, saldo awal penyesuaian 240 juta; induk perah kosong.',
    '11. Tarif kemitraan 3.000 pada kambing dan domba (panen tiap bulan); hari bayar 10; utang plasma awal 2 juta.',
    '12. Hari stok semua produk tidak nol; susut persediaan karkas 1% dan susu mutu baik 0,5% (keduanya punya stok awal); stok dan saldo awal tidak nol di tiga produk; volume jual positif tiap produk tiap bulan.',
    '13. Porsi kanal berjumlah 1; potongan, klaim, retur ketiganya tidak nol di sel susu mutu baik × ritel dan horeka; culling dijual di penggemukan (80%) dan kambing dan domba (50%).',
    '14. Ongkos kirim di tiga kanal, komisi di dua kanal, beban penjualan khusus di dua kanal.',
    '15. Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari.',
    '16. Tidak ada shift.',
    '17. Porsi biaya bersama engine 1; blok K-17 kosong; L1.17 kosong; HC_KHUSUS kosong.',
    f'18. Neraca pembuka seimbang (aset {f(OPEN["aset"])}); saldo Rp dan unit persediaan konsisten.',
    f'Tambahan cabang yang ikut teruji: saldo PPN {f(x1["ppn_akhir"])} / {f(x2["ppn_akhir"])} / {f(x3["ppn_akhir"])} (kurang, lebih, kurang bayar); utang PPh {f(x1["pph_akhir"])} / {f(x2["pph_akhir"])} / {f(x3["pph_akhir"])}; '
    f'beban pajak kini Februari negatif ({f(x2["pph"])}) dan penghasilan kena pajak kumulatif Februari negatif (terpotong nol); rekening koran {f(x1["rv"])} / {f(x2["rv"])} / {f(x3["rv"])}.']
for b_ in bk: w('- ' + b_)
w()
w('## 6. Akun TB `BIAYA_DISERAP` (revisi 11, bagian O)')
w('Isi per bulan = jumlah atas semua kelompok dari upah langsung (K-33) + overhead (K-32, termasuk bagian mengikuti kegiatan); seluruhnya, tanpa porsi dikapitalisasi. Kredit, ditulis negatif, kumulatif.')
w()
w('| Bulan | Upah langsung | Overhead | Isi bulan itu | Uji: SDM LANGSUNG + pool − menganggur | Saldo `AKUN:BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    _u, _o = biaya_diserap(t); _kum += _u + _o
    w(f'| {t} | {f(_u, 2)} | {f(_o, 2)} | {f(_u + _o, 2)} | {f(biaya_diserap_uji(t), 2)} | **{f(-_kum)}** |')
w()
w('Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
