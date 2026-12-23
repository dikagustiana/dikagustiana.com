# Membangkitkan KUNCI.md PRD-06 dari hitung.py: cerita, masukan, dan aritmetika per pos per bulan. DATA REKAAN.
import sys
sys.path.insert(0, '/home/claude/skenario_prd06/kunci')
from hitung import *          # noqa: F401,F403

def f(x, d=0):
    x = F(x); s = f"{abs(float(x)):,.{d}f}".replace(',', '_').replace('.', ',').replace('_', '.')
    return ('-' if x < 0 and round(abs(float(x)), d) != 0 else '') + s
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
def per3(id_, idx=''): return ' / '.join(q(v(id_, idx, t)) for t in T)

w('# KUNCI PRD-06: peternakan ayam terpadu (REKAAN)')
w()
w('Semua angka di dokumen ini **REKAAN** untuk back test. Tidak ada data perusahaan, orang, merek, atau kota nyata. '
  'Masukan (`masukan/*.csv`) sudah ditetapkan penyusun workbook dan dipakai apa adanya; kunci dihitung tangan (skrip aritmetika penyusun kunci, '
  'pecahan penuh) dari `KEBIJAKAN.md` PRD-06 saja. Angka di bawah ditampilkan dibulatkan; `kunci.csv` dan `kunci_rinci.csv` ditulis dari pecahan yang sama.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah peternakan ayam terpadu rekaan menjalankan empat flok di tiga jenis kandang:')
w('- **flok layer berjalan** (kandang layer): sekitar 30.000 ayam petelur dewasa berumur 450 hari; biaya pemeliharaan langsung menjadi biaya telur, '
  'aset biologisnya diamortisasi menuju umur afkir 640 hari, dan sebagian diafkir tiap bulan (2%, 2%, lalu 15% di Maret) menjadi produk `ayam afkir layer`.')
w('- **flok layer pengganti**: 6.500 pullet berumur 84 hari di kandang pullet; Februari dibeli 1.500 pullet siap bertelur (umur 129 hari, 1.450 g); '
  'mulai bertelur di Februari (10% flok) dan Maret (40%); Maret pindah ke kandang layer sehingga kandang pullet kosong. Biaya dikapitalisasi 100% / 90% / 60%.')
w('- **flok broiler mandiri** (kandang broiler sendiri): DOC masuk tiap bulan, dipanen sebagai `ayam hidup broiler`; 50% flok diukur pada nilai wajar.')
w('- **flok broiler kemitraan**: dipelihara di kandang plasma (tanpa penempatan kandang); perusahaan menanggung DOC, pakan, dan OVK, dan membayar biaya kemitraan 1.800 per kg hidup dipanen.')
w()
w('Produk (kg): telur grade besar, sedang, kecil, telur retak dan reject, ayam hidup broiler, ayam afkir layer. Kanal: agen dan pedagang telur, ritel modern, '
  'industri dan horeka, pengepul dan rumah potong ayam. Semua kanal dibebaskan PPN (porsi kena PPN nol) dan PPN masukan tidak dapat dikreditkan (porsi nol); '
  'PPN keluaran hanya timbul dari penjualan ekor culling. Kejadian lapis umum: kenaikan upah 5% di Januari, mesin grading telur baru (belanja Januari 150 juta dan '
  'Februari 250 juta, siap pakai Februari), sewa lahan kandang mulai Februari, setoran modal Februari, THR dibayar Maret, kendaraan lama dijual Maret, dividen Maret.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
w('### 2.1 Kalender dan indeks')
tab(['Bulan', 'Hari kalender', 'Hari libur', 'Hari kerja', 'Inflasi', 'Indeks inflasi', 'Naik upah', 'Indeks upah'],
    [[NB[t], DAYS[t], q(LIBUR[t]), q(DAYS[t] - LIBUR[t]), pc(v('L1.1.INFLASI', '', t)), q(IINF[t], 9), pc(v('L1.1.NAIK_UPAH', '', t)), q(IUPAH[t])] for t in T])
w('Indeks bulan t = hasil kali (1 + tarif) sampai dan termasuk bulan t (K-07). Input skenario L1.17 kosong (faktor 1).')
w()
w('### 2.2 Flok')
def ph(id_, h, fn=q):
    vals = [v(id_, ix(h=h), t) for t in T]
    if all(x == 0 for x in vals): return 'kosong'
    if len(set(vals)) == 1: return fn(vals[0])
    return ' / '.join(fn(x) for x in vals)
rows = [['Populasi awal (ekor)'] + [q(O_POP[h]) for h in H], ['Umur awal (hari)'] + [q(O_UMUR[h]) for h in H],
        ['Bobot awal (kg/ekor)'] + [q(O_BOBOT[h]) for h in H], ['Biaya akumulasi awal (Rp)'] + [f(O_BIO[h]) for h in H],
        ['Penyesuaian nilai wajar awal (Rp)'] + [f(O_ADJ[h]) for h in H]]
for lab, id_, fn in [('Ekor diterima', 'L3.PRD06.EKOR_DITERIMA', q), ('Mati saat tiba', 'L3.PRD06.MATI_TIBA', pc),
                     ('Mortalitas bulanan', 'L3.PRD06.MORT_BULANAN', pc), ('Culling bulanan', 'L3.PRD06.CULL_BULANAN', pc),
                     ('Porsi panen/afkir', 'L3.PRD06.PORSI_PANEN_AFKIR', pc), ('Porsi bulan', 'L2.E4.PORSI_BULAN', q),
                     ('Fase produksi', 'L3.PRD06.FASE_PRODUKSI', pc), ('HDP (butir/ekor produktif/hari)', 'L3.PRD06.HDP', q),
                     ('Berat telur (g/butir)', 'L3.PRD06.BERAT_TELUR_G', q), ('Umur masuk (hari)', 'L3.PRD06.UMUR_MASUK_HARI', q),
                     ('Bobot DOC/pullet (g)', 'L3.PRD06.BOBOT_DOC_G', q), ('Harga DOC/pullet (Rp/ekor)', 'L3.PRD06.HARGA_DOC', f),
                     ('Pertambahan bobot (g/hari)', 'L3.PRD06.ADG_G', q), ('Jam orang per ekor-hari', 'L3.PRD06.JAM_ORANG_EKOR_HARI_L3', q),
                     ('Luas kandang (m2)', 'L3.PRD06.LUAS_KANDANG_FLOK', q), ('Porsi dikapitalisasi', 'L3.PRD06.PORSI_KAPITAL_FASE', pc),
                     ('Umur afkir (hari)', 'L3.PRD06.UMUR_AFKIR_HARI', q), ('Porsi nilai wajar', 'L2.E4.PORSI_NW', pc),
                     ('Harga wajar (Rp/kg hidup)', 'L2.E4.HARGA_WAJAR', f), ('Biaya menjual', 'L2.E4.BIAYA_JUAL_NW', pc),
                     ('Tarif kemitraan (Rp/kg)', 'L3.PRD06.TARIF_PLASMA_KG', f), ('Porsi culling dijual', 'L2.E4.PORSI_AFKIR_JUAL', pc),
                     ('Harga afkir (Rp/kg hidup)', 'L2.E4.HARGA_AFKIR', f)]:
    rows.append([lab] + [ph(id_, h, fn) for h in H])
rows.append(['Kandang Jan / Feb / Mar'] + [' / '.join(POPL[t][h]['kdg'] or '(tanpa)' for t in T) for h in H])
tab(['Isian'] + H, rows)
w('Bauran grade telur: ' + '; '.join(f'{h}: ' + ', '.join(f'{p} {pc(v("L3.PRD06.BAURAN_GRADE", ix(h=h, p=p)))}' for p in P if v('L3.PRD06.BAURAN_GRADE', ix(h=h, p=p)))
                                    for h in H if any(v('L3.PRD06.BAURAN_GRADE', ix(h=h, p=p)) for p in P)) + '. '
  'Bauran panen: layer berjalan 100% ayam afkir layer; kedua flok broiler 100% ayam hidup broiler. '
  f'Hari bayar plasma {q(v("L3.PRD06.HARI_BAYAR_PLASMA"))}; utang plasma awal {f(PLS[T[0]]["awal"])}.')
w()
w('### 2.3 Kandang')
tab(['Kandang', 'Jumlah', 'Kapasitas ekor/kandang', 'Hari kosong', 'Anak kandang/kandang', 'Jam/orang/hari', 'Upah borongan Rp/ekor-hari'],
    [[s, q(CAP[T[0]]['jml'][s]), q(CAP[T[0]]['kapx'][s]), q(CAP[T[0]]['hks'][s]), q(v('L2.E4.ORANG_PER_KANDANG', ix(s=s))),
      q(CAP[T[0]]['jam_hari'][s]), q(v('L3.PRD06.UPAH_EKOR_HARI_TARIF', ix(s=s))) or 'kosong'] for s in S])
w(f'Utilisasi normal {pc(v("L2.E4.KAP_NORMAL"))}; tarif jam harian {f(v("L1.9.TARIF_JAM_HARIAN"))} (harga Des 2026); pekerja harian (memo) {q(v("L2.E4.HC_HARIAN"))}.')
w()
w('### 2.4 Bahan')
tab(['Bahan', 'Selisih pakai', 'Harga Jan / Feb / Mar', 'Hari stok', 'Stok awal', 'Saldo awal Rp'],
    [[m, pc(v('L2.E4.SELISIH_PAKAI', ix(m=m))), ' / '.join(f(v('L2.E4.HARGA_LOKAL', ix(m=m), t)) for t in T), q(v('L2.E4.DIO_BAHAN', ix(m=m))),
      f(O_STOK_B[m]), f(O_SALDO_B[m])] for m in M])
w('Pemakaian per ekor-hari (K-24) = pakan g ÷ 1.000 + OVK per ekor-hari; dosis per ekor masuk terpisah:')
tab(['Flok / bulan'] + M, [[f'{h} {t[-2:]}'] + [q(USE[t][(h, m)]['kons'], 6) + (f' (+{q(USE[t][(h, m)]["dosis"])}/ekor masuk)' if USE[t][(h, m)]['dosis'] else '')
                                                 for m in M] for h in H for t in T])
w('### 2.5 Pool overhead peternakan (harga Des 2026)')
tab(['Pool', 'Dasar per bulan', 'Porsi variabel', 'Basis'],
    [[g, f(v(POOL_DASAR_ID[g])) if g in POOL_DASAR_ID else 'dari lapis umum', pc(v('L2.E4.POOL_VAR_PCT', ix(g=g))), POOL_BASIS[g]] for g in G])
w(f'Tarif listrik per ekor-hari Jan / Feb / Mar: {per3("L2.E4.POOL_LISTRIK_TARIF")}; tarif sanitasi: {per3("L2.E4.POOL_SANITASI_TARIF")} (Februari kosong). Porsi biaya bersama engine = 1.')
w()
w('### 2.6 Produk, kanal, harga')
tab(['Produk', 'Hari stok', 'Susut persediaan', 'Stok awal kg', 'Saldo awal Rp'],
    [[p, q(v('L3.PRD06.UMUR_STOK_HARI', ix(p=p))), pc(v('L3.PRD06.SUSUT_STOK_PCT', ix(p=p))), f(O_STOK_P[p]), f(O_SALDO_P[p])] for p in P])
rows = []
for p in P:
    for c in C:
        r0 = REV[T[0]][(p, c)]
        if r0['porsi']:
            kpc = ix(p=p, c=c)
            rows.append([p, c, pc(r0['porsi']), ' / '.join(f(v('L3.PRD06.HARGA_GRADE', kpc, t)) for t in T), pc(v('L2.E4.DISKON_PCT', kpc)),
                         pc(v('L2.E4.KLAIM_PCT', kpc)), pc(v('L2.E4.RETUR_PCT', kpc))])
tab(['Produk', 'Kanal', 'Porsi kanal', 'Harga Rp/kg Jan / Feb / Mar', 'Potongan', 'Klaim', 'Retur'], rows)
tab(['Kanal', 'Kirim Rp/kg', 'Komisi', 'Listing/bulan', 'Beban jual khusus/bulan', 'Hari piutang', 'Cadangan', 'Porsi kena PPN', 'Piutang awal', 'Cadangan awal', 'UM pelanggan Jan/Feb/Mar (awal)'],
    [[c, f(v('L1.8.KIRIM_UNIT', ix(c=c))), pc(v('L1.8.KOMISI_PCT', ix(c=c))), f(v('L1.8.LISTING', ix(c=c))), f(v('L2.E4.BEBAN_JUAL_LAIN', ix(c=c))),
      q(v('L1.14.DSO', ix(c=c))), pc(v('L1.14.CKPN_PCT', ix(c=c))), pc(v('L1.13.PORSI_KENA_PPN', ix(c=c))), f(O['piutang'][c]), f(O['ckpn'][c]),
      ' / '.join(f(v('L1.14.UM_PELANGGAN', ix(c=c), t)) for t in T) + f' ({f(O["um_pelanggan"][c])})'] for c in C])
w('### 2.7 Lapis umum')
tab(['Kelompok SDM', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Utang gaji awal', 'Utang BPJS awal', 'Utang THR awal'],
    [[k, q(SD[T[0]][k]['hc']), f(v('L1.9.GAJI_POKOK', ix(k=k))), f(v('L1.9.TUNJANGAN', ix(k=k))), pc(v('L1.9.LEMBUR_PCT', ix(k=k))),
      f(O['gaji'][k]), f(O['bpjs'][k]), f(O['thr'][k])] for k in K])
w(f'THR dan bonus masing-masing 1× gaji; THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, '
  'JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, BPJS belum disetor 10, hari akrual 5. Imbalan kerja 4.000.000 per bulan; pesangon Februari 6.000.000; '
  'pengukuran kembali Maret 6.000.000 (liabilitas naik).')
w()
w('Beban umum dasar per bulan (departemen keuangan dan umum): ' + '; '.join(f'{id_.split(".")[-1]} {f(v(id_, ix(d=DEPTS[0])))}' for id_ in GA_ID if v(id_, ix(d=DEPTS[0])))
  + f'. Biaya bersama grup {f(v("L1.18.BIAYA_BERSAMA", "", T[0]))} × porsi entitas {pc(v("L1.18.PORSI_ENTITAS"))}. Promosi dasar {f(v("L1.8.PROMOSI_DASAR"))}.')
w()
tab(['Aset', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Perolehan', 'Harga awal', 'Akumulasi awal', 'Kejadian'],
    [[a, AS[a]['tuj'], q(AS[a]['umur']), f(AS[a]['sisa']), AS[a]['tgl'] or '-', f(AS[a]['h0']), f(AS[a]['ak0']),
      (f'belanja {" / ".join(f(FA[t][a]["capex"]) for t in T)}, siap {AS[a]["siap"]}' if AS[a]['siap'] else
       (f'dijual {AS[a]["lepas"]} seharga {f(sum(FA[t][a]["hasil"] for t in T))}' if AS[a]['lepas'] else '-'))] for a in A])
for l in SEWA_L:
    s_ = SW[l]
    w(f'Sewa {l} (tujuan {s_["tuj"]}): mulai {s_["mulai"]}, {s_["masa"]} bulan, {f(s_["bayar"])} per bulan dibayar di muka, diskonto {pc(s_["disk"])} setahun.')
w(f'Biaya dibayar di muka: saldo awal {f(O_PREPAID)}, bayar Januari {f(PP[T[0]]["bayar"])}, masa manfaat {MASA_MANFAAT} bulan. '
  f'Provisi: beban 2.000.000 per bulan, pemakaian Maret 3.000.000, saldo awal {f(O["provisi"])}.')
w(f'Pinjaman: kredit investasi awal {f(O["pinjaman"]["kredit investasi"])}, bunga 12%, angsuran 20.000.000 per bulan; rekening koran awal {f(O["pinjaman"][RK])}, '
  f'bunga 15%, plafon {f(v("L1.12.PLAFON", ix(f=RK)))}; kas minimum {f(v("L1.12.KAS_MIN"))}. Setoran modal Februari 500.000.000; dividen Maret 100.000.000.')
w(f'Pajak: PPN 11%, porsi PPN masukan dapat dikreditkan {pc(v("L1.13.PORSI_PPN_MASUKAN"))}; PPh badan 22%, koreksi fiskal 2.000.000 per bulan, PPh 25 5.000.000 per bulan; '
  f'saldo pajak tangguhan akhir {per3("L1.13.PAJAK_TANGGUHAN_SALDO")} (awal {f(O["pt"])}). Hari utang bahan 20, hari utang lain 20. Uang muka pemasok '
  f'{per3("L1.14.UM_PEMASOK")} (awal {f(O["um_pemasok"])}). Lain-lain Februari 1.000.000; pendapatan bunga 300.000 per bulan.')
w()
w('### 2.8 Neraca pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)')
tab(['Pos', 'Rp'], [['Kas', f(O['kas'])], ['Piutang neto', f(sum(O['piutang'].values()) - sum(O['ckpn'].values()))],
                    ['Persediaan bahan + hasil', f(OPEN['pers'])], ['Aset biologis', f(OPEN['bio'])], ['Uang muka pemasok', f(O['um_pemasok'])],
                    ['Dibayar di muka', f(O['prepaid'])], ['Aset tetap neto', f(OPEN['fa'])], ['Pajak tangguhan', f(O['pt'])],
                    ['**Jumlah aset**', f(OPEN['aset'])], ['Liabilitas modal kerja', f(OPEN['mkl'])], ['Pinjaman', f(sum(O['pinjaman'].values()))],
                    ['**Jumlah liabilitas**', f(OPEN['liab'])], ['Modal disetor', f(O['modal'])], ['Saldo laba', f(O['saldo_laba'])]])
w(f'Aset modal kerja pembuka {f(OPEN["mka"])}; liabilitas modal kerja pembuka {f(OPEN["mkl"])} (saldo PPN {f(O["ppn"])} kurang bayar masuk bertanda).')
w()

# ---------------------------------------------------------------- hitungan per bulan
for i, t in enumerate(T):
    D = DAYS[t]; x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; I = IINF[t]
    w(f'## 3.{i + 1} Hitungan {NB[t]} ({D} hari)')
    w()
    w('### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), telur (K-22)')
    for h in H:
        p_ = POPL[t][h]
        w(f'**{h}** (kandang: {p_["kdg"] or "tanpa penempatan"})')
        w(f'- ekor masuk hidup = {q(p_["masuk"])} × (1 − {pc(p_["mt"])}) = {q(p_["masuk_hidup"])}; tersedia = {q(p_["pop0"], 6)} + {q(p_["masuk_hidup"])} = {q(p_["tersedia"], 6)}')
        w(f'- mati = {q(p_["masuk"])} × {pc(p_["mt"])} + {q(p_["tersedia"], 6)} × {pc(p_["mort"])} = {q(p_["mati"], 6)}; culling = × {pc(p_["cullp"])} = {q(p_["cull"], 6)}')
        w(f'- hidup sebelum panen = {q(p_["tersedia"], 6)} × (1 − {pc(p_["mort"])} − {pc(p_["cullp"])}) = {q(p_["hidup"], 6)}; dipanen/diafkir = × {pc(p_["pj"])} = **{q(p_["panen"], 6)}**')
        w(f'- populasi akhir = {q(p_["pop0"], 6)} + {q(p_["masuk"])} − {q(p_["mati"], 6)} − {q(p_["cull"], 6)} − {q(p_["panen"], 6)} = **{q(p_["pop"], 6)}**')
        w(f'- ekor-hari = [{q(p_["pop0"], 6)} + ({q(p_["neto"], 6)}) × {q(p_["pb"])}] × {D} = **{q(p_["eh"], 6)}**; produktif = × {pc(p_["pl"])} = {q(p_["eh_prod"], 6)}')
        if p_['masuk'] == 0:
            w(f'- tanpa ekor masuk: umur = {q(p_["umur0"])} + {D} = **{q(p_["umur"])}**; bobot = {q(p_["bobot0"], 6)} + {q(p_["adg"])} × {D} = **{q(p_["bobot"], 6)}** kg')
        else:
            w(f'- ada ekor masuk: umur = {q(p_["umur_masuk"])} + {D} × {q(p_["pb"])} = **{q(p_["umur"])}**; bobot = {q(p_["bobot_masuk"])} + {q(p_["adg"])} × {D} × {q(p_["pb"])} = **{q(p_["bobot"], 6)}** kg (seluruh flok)')
        w(f'- bobot hidup populasi = {q(p_["kg_hidup"], 4)} kg; bobot hidup dipanen = {q(p_["panen"], 6)} × {q(p_["bobot"], 6)} = **{q(p_["panen_kg"], 4)}** kg')
        w(f'- telur = {q(p_["eh_prod"], 6)} × {q(p_["hdp"])} = {q(p_["butir"], 4)} butir × {q(p_["berat_g"])} g ÷ 1.000 = **{q(p_["telur_kg"], 4)}** kg; keluaran = {q(p_["keluaran"], 4)} kg; jam orang = {q(p_["eh"], 6)} × {q(p_["jo_rate"])} = {q(p_["jo"], 4)}')
    w()
    w('### B. Kandang: kapasitas, utilisasi, jam kurang (K-23, K-23a)')
    tab(['Kandang', 'Kapasitas ekor-hari', 'Ekor-hari terisi', 'Jam orang dibutuhkan', 'Jam orang tersedia', 'Jam kurang'],
        [[s, f'{q(cap["jml"][s])} × {q(cap["kapx"][s])} × ({D} − {q(cap["hks"][s])}) = {f(cap["kap"][s])}', q(cap['eh_s'][s], 4), q(cap['jo_s'][s], 4),
          f'{q(cap["orang"][s])} × {q(cap["jam_hari"][s])} × {q(cap["hk"])} = {q(cap["jo_av"][s])}', q(cap['kurang'][s], 4)] for s in S])
    w(f'Utilisasi rata-rata = {q(sum(cap["eh_s"].values()), 4)} ÷ {f(sum(cap["kap"].values()))} = **{q(cap["util"], 6)}** (flok kemitraan tidak masuk pembilang). '
      f'Faktor serap = min(1; {q(cap["util"], 6)} ÷ {q(cap["kapn"])}) = **{q(cap["fs"], 6)}** (K-31). Ekor-hari semua flok {q(cap["eh_tot"], 4)}; jam orang semua flok {q(cap["jo_tot"], 4)}.')
    w()
    w('### C. Bahan (K-25..K-27) dan DOC/pullet (K-28)')
    tab(['Flok'] + M, [[h] + [q(USE[t][(h, m)]['ren'], 3) for m in M] for h in H])
    w('Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk bruto × dosis) × (1 + selisih pakai).')
    w()
    tab(['Bahan', 'Pemakaian', 'Stok target', 'Unit dibeli', 'Nilai beli', 'Harga rata-rata', 'Dipakai Rp', 'Stok akhir', 'Saldo akhir Rp'],
        [[m, q(b['pakai'], 3), f'{q(b["pakai_n"], 3)} × {q(b["dio"])} ÷ {D} = {q(b["target"], 3)}',
          f'max(0; {q(b["pakai"], 3)} + {q(b["target"], 3)} − {q(b["su"], 3)}) = {q(b["beli"], 3)}', f'× {f(b["harga"])} = {f(b["beli_rp"])}',
          f'({f(b["sv"])} + {f(b["beli_rp"])}) ÷ ({q(b["su"], 3)} + {q(b["beli"], 3)}) = {q(b["avg"], 4)}', f(b['dipakai']), q(b['akhir'], 3), f(b['ev'])]
         for m in M for b in [BHN[t][m]]])
    w(f'Pembelian bahan {f(x["beli_bahan"])}; pembelian DOC/pullet = ' + (' + '.join(f'{q(POPL[t][h]["masuk"])} × {f(HARGA_MASUK[t][h])}' for h in H if POPL[t][h]['masuk']) or 'nol')
      + f' = {f(x["beli_ternak"])}. Pembelian bahan dan ternak = **{f(x["beli_b"])}**.')
    w()
    w('### D. SDM (K-51..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f'Upah harian = jam kurang {q(sum(cap["kurang"].values()), 4)} × {f(v("L1.9.TARIF_JAM_HARIAN", "", t))} × {q(IUPAH[t])} = {f(Lg["harian"])}. Upah borongan = ('
      + ' + '.join(f'{q(cap["eh_s"][s], 4)} × {q(v("L3.PRD06.UPAH_EKOR_HARI_TARIF", ix(s=s), t))}' for s in S if v('L3.PRD06.UPAH_EKOR_HARI_TARIF', ix(s=s), t))
      + f') × {q(IUPAH[t])} = {f(Lg["borong"])}. Upah harian dan borongan = **{f(Lg["upah_hb"])}**.')
    w()
    tab(['Kelompok', 'Dasar upah', 'Gaji (lembur)', 'Harian+borongan', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR akhir', 'Utang bonus akhir'],
        [[k, f(s_['dasar']), f(s_['gaji']), f(s_['upah_hb']), f(s_['thr']), f(s_['bon']), f(s_['bpjs']), f(s_['tot']), f(s_['ug']), f(s_['ub']), f(s_['thr_ak']), f(s_['bon_ak'])]
         for k in K for s_ in [SD[t][k]]])
    w(f'Dasar upah = (gaji pokok + tunjangan) × {q(IUPAH[t])}; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × min(dasar; batas) × tarif, '
      f'lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ {D}; utang BPJS = BPJS × 10 ÷ {D}.'
      + (f' THR dibayar bulan ini: {f(sum(SD[t][k]["thr_bayar"] for k in K))}.' if int(t[-2:]) == BULAN_THR else ''))
    w()
    w('### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)')
    tab(['Aset', 'Belanja modal', 'Penyusutan', 'Harga perolehan akhir', 'Akumulasi akhir', 'AdP akhir', 'Hasil jual', 'Laba pelepasan'],
        [[a, f(d['capex']), f(d['peny'], 2), f(d['h']), f(d['ak'], 2), f(d['adp']), f(d['hasil']), f(d['laba'])] for a in A for d in [FA[t][a]]])
    for l in SEWA_L:
        d = LS[t][l]
        w(f'Sewa {l}: nilai kini anuitas di muka = {f(SW[l]["PV"], 2)}; bulan ini tambah {f(d["tambah"], 2)}, bunga {f(d["bunga"], 2)}, bayar {f(d["bayar"])}, '
          f'liabilitas akhir {f(d["liab"], 2)}; penyusutan hak guna {f(d["peny"], 2)}, aset hak guna akhir {f(d["rou"], 2)}.')
    w(f'Biaya dibayar di muka: {f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − amortisasi {f(PP[t]["amort"])} = {f(PP[t]["akhir"])}. '
      f'Penyusutan PABRIK {f(peny_tuj(t, "PABRIK"), 2)}; JUAL {f(peny_tuj(t, "JUAL"), 2)}; UMUM {f(peny_tuj(t, "UMUM"), 2)}; jumlah **{f(x["peny_tot"], 2)}**.')
    w()
    w('### F. Pool dan alokasi overhead (K-29..K-33)')
    tab(['Pool', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Bagian mengikuti kegiatan'],
        [[g, f(c_['pool'][g]), f(c_['var'][g]), f(c_['tet'][g]), f(c_['serap'][g]), f(c_['gerak'].get(g, 0))] for g in G])
    w(f'Pool tunai dasar = dasar × {q(I, 9)}. Listrik bertarif = {q(v("L2.E4.POOL_LISTRIK_TARIF", "", t))} × {q(cap["eh_tot"], 4)} × {q(I, 9)} = {f(c_["gerak"]["listrik dan air kandang"])}; '
      f'sanitasi bertarif = {q(v("L2.E4.POOL_SANITASI_TARIF", "", t))} × {q(cap["eh_tot"], 4)} × {q(I, 9)} = {f(c_["gerak"]["sanitasi dan biosekuriti"])}. '
      f'Beban kapasitas menganggur = jumlah tetap {f(sum(c_["tet"].values()))} × (1 − {q(cap["fs"], 6)}) = **{f(c_["idle"])}**. '
      f'Overhead farm tunai (pool 4–9 + bertarif) = {f(x["pool_tunai"])}.')
    w()
    tab(['Flok', 'Jam orang', 'Ekor-hari', 'Luas', 'Keluaran kg', 'Overhead teralokasi', 'Overhead mengikuti kegiatan', 'Overhead', 'Upah langsung'],
        [[h, q(POPL[t][h]['jo'], 3), q(POPL[t][h]['eh'], 3), q(c_['luas'][h]), q(POPL[t][h]['keluaran'], 3), f(c['ovh_alok']), f(c['ovh_gerak']), f(c['ovh']), f(c['upah'])]
         for h in H for c in [CO[t][h]]])
    w(f'Tiap pool: (variabel + tetap terserap) × basis flok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG {f(Lg["tot"])} × jam orang flok ÷ {q(cap["jo_tot"], 3)}.')
    w()
    w('### G. Biaya flok dan aset biologis (K-34, K-35, K-35a, K-35b)')
    for h in H:
        c = CO[t][h]; b = BIO[t][h]; p_ = POPL[t][h]
        w(f'**{h}**')
        w(f'- biaya flok = pakan dan OVK {f(c["pakan"])} + upah {f(c["upah"])} + overhead {f(c["ovh"])} = {f(c["biaya"])}; dikapitalisasi × {pc(c["pk"])} = **{f(c["kapital"])}**; langsung jadi biaya telur {f(c["langsung"])}')
        w(f'- biaya tersedia = {f(b["bio0"])} + DOC/pullet {f(b["beli"])} + {f(c["kapital"])} = {f(b["tersedia"])}; per ekor = ÷ ({q(p_["pop0"], 6)} + {q(p_["masuk"])}) = **{f(b["per_ekor"], 4)}**')
        w(f'- beban kematian dan culling = ({q(p_["mati"], 6)} + {q(p_["cull"], 6)}) × per ekor = **{f(b["kematian"])}**; biaya ayam dipanen = {q(p_["panen"], 6)} × per ekor = **{f(b["panen_rp"])}**')
        w(f'- sisa hari produksi = max({D}; {q(b["umur_afkir"])} − {q(p_["umur"])} + {D}) = {q(b["sisa_hari"])}; porsi amortisasi = {pc(p_["pl"])} × {D} ÷ {q(b["sisa_hari"])} = {q(b["p_amort"], 8)}; amortisasi = **{f(b["amort"])}**')
        w(f'- saldo biaya akumulasi akhir = {f(b["tersedia"])} − {f(b["kematian"])} − {f(b["panen_rp"])} − {f(b["amort"])} = **{f(b["bio"])}**')
        if b['pnw']:
            w(f'- nilai wajar − biaya menjual = {q(p_["kg_hidup"], 4)} × {f(b["hw"])} × (1 − {pc(b["bj"])}) = {f(b["nw"])}; saldo penyesuaian = {pc(b["pnw"])} × ({f(b["nw"])} − {f(b["bio"])}) = **{f(b["adj"])}**')
            w(f'- dilepas saat panen = {pc(b["pnw"])} × ({q(p_["panen_kg"], 4)} × {f(b["hw"])} × (1 − {pc(b["bj"])}) − {f(b["panen_rp"])}) = {f(b["lepas"])}; keuntungan (kerugian) nilai wajar = {f(b["adj"])} − {f(b["adj0"])} + {f(b["lepas"])} = **{f(b["ubah"])}**')
        if b['plasma']:
            w(f'- biaya kemitraan = {q(p_["panen_kg"], 4)} × {f(b["tarif_plasma"])} = **{f(b["plasma"])}**')
        w(f'- biaya telur = {f(c["langsung"])} + {f(b["amort"])} = {f(b["telur_rp"])}; biaya ayam dipanen pindah ke persediaan = {f(b["panen_rp"])} + {f(b["lepas"])} + {f(b["plasma"])} = {f(b["pindah"])}')
    w(f'Utang plasma = {f(PLS[t]["tot"])} × {q(PLS[t]["hbp"])} ÷ {D} = **{f(PLS[t]["utang"])}** (awal {f(PLS[t]["awal"])}; dibayar tunai {f(PLS[t]["bayar"])}).')
    w()
    w('### H. Produk jadi dan persediaan hasil (K-36a, K-36b)')
    tab(['Flok → produk', 'Kg', 'Biaya masuk'], [[f'{h} → {p}', q(PRD[t][(h, p)]['kg'], 3), f(PRD[t][(h, p)]['rp'])] for h in H for p in P if PRD[t][(h, p)]['kg'] or PRD[t][(h, p)]['rp']])
    w('Kg = telur kg × bauran grade + bobot hidup dipanen × bauran panen (susut pengolahan nol); biaya = biaya telur × bauran grade + biaya ayam dipanen pindah × bauran panen.')
    w()
    tab(['Produk', 'Produk jadi kg', 'Stok target', 'Susut kg', 'Volume jual', 'Stok akhir', 'Biaya per kg', 'Beban pokok terjual', 'Beban susut', 'Saldo akhir Rp'],
        [[p, q(s_['prod'], 3), f'{q(s_["prod"], 3)} × {q(s_["dio"])} ÷ {D} = {q(s_["target"], 3)}', f'{q(s_["sk"], 3)} × {pc(s_["sp"])} = {q(s_["susut"], 3)}',
          f'{q(s_["sk"], 3)} + {q(s_["prod"], 3)} − {q(s_["target"], 3)} − {q(s_["susut"], 3)} = {q(s_["jual"], 3)}', q(s_['akhir'], 3),
          f'({f(s_["sv"])} + {f(s_["masuk_rp"])}) ÷ ({q(s_["sk"], 3)} + {q(s_["prod"], 3)}) = {q(s_["avg"], 4)}', f(s_['hpp']), f(s_['b_susut']), f(s_['ev'])]
         for p in P for s_ in [HSL[t][p]]])
    w('### I. Penjualan (K-10..K-16)')
    tab(['Produk', 'Kanal', 'Volume kg', 'Harga', 'Kotor', 'Potongan', 'Klaim', 'Retur', 'Neto'],
        [[p, c, q(r['v'], 3), f(r['h']), f(r['kot']), f(r['pot']), f(r['kl']), f(r['ret']), f(r['neto'])] for p in P for c in C for r in [x['rev'][(p, c)]] if r['v']])
    w('Penjualan ekor culling (K-14): ' + '; '.join(f'{h}: {q(POPL[t][h]["cull"], 4)} × {q(POPL[t][h]["bobot"], 6)} × {pc(v("L2.E4.PORSI_AFKIR_JUAL", ix(h=h), t))} × {f(v("L2.E4.HARGA_AFKIR", ix(h=h), t))} = {f(AFK[t][h])}' for h in H)
      + f'. Jumlah {f(x["afkir"])}.')
    w('Pendapatan neto per kanal: ' + '; '.join(f'{c} {f(x["neto_c"][c])}' for c in C) + '.')
    w()
    w('### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)')
    w(f'- **Pendapatan bersih** = {f(sum(x["neto_c"].values()))} + culling {f(x["afkir"])} = **{f(x["pend"])}**')
    w(f'- **Beban pokok** = produk terjual {f(x["hpp_p"])} + kapasitas menganggur {f(x["idle"])} + kematian dan culling {f(x["kematian"])} + susut persediaan {f(x["susut"])} = **{f(x["hpp"])}**; laba kotor **{f(x["pend"] - x["hpp"])}**')
    w(f'- pengiriman = ' + ' + '.join(f'{q(VOL_C[t][c], 3)} × {q(v("L1.8.KIRIM_UNIT", ix(c=c), t))}' for c in C if v('L1.8.KIRIM_UNIT', ix(c=c), t)) + f' = {f(x["kirim"])}; komisi = '
      + ' + '.join(f'{f(x["neto_c"][c])} × {pc(v("L1.8.KOMISI_PCT", ix(c=c), t))}' for c in C if v('L1.8.KOMISI_PCT', ix(c=c), t))
      + f' = {f(x["komisi"])}; promosi = 3.000.000 × {q(I, 9)} = {f(x["promosi"])}; listing {f(x["listing"])}; khusus engine {f(x["khusus"])}')
    w(f'- piutang = neto × (1 + 0 × 11%) × hari piutang ÷ {D}: ' + '; '.join(f'{c} {f(x["piut"][c])}' for c in C)
      + f'; cadangan {f(sum(x["ckpn"].values()))} − {f(x["ckpn0"])} = beban kerugian piutang {f(x["bck"])}')
    w(f'- **Beban penjualan** = {f(x["kirim"])} + {f(x["komisi"])} + {f(x["promosi"])} + {f(x["listing"])} + SDM JUAL {f(SD[t]["JUAL"]["tot"])} + penyusutan JUAL {f(x["peny_jual"])} + {f(x["bck"])} + {f(x["khusus"])} = **{f(x["bj"])}**')
    w(f'- **Beban umum** = beban umum tunai {f(x["ga_tot"])} + SDM UMUM {f(SD[t]["UMUM"]["tot"])} + penyusutan UMUM {f(x["peny_umum"])} + imbalan kerja {f(x["imbal"])} + amortisasi dibayar di muka {f(PP[t]["amort"])} + biaya bersama {f(x["bersama"])} = **{f(x["bu"])}**')
    w(f'- **Lain-lain** = laba pelepasan {f(x["laba_lepas"])} + lain-lain {f(x["lain_in"])} − provisi {f(x["prov_b"])} + nilai wajar {f(x["ubah_nw"])} = **{f(x["lain"])}**')
    w(f'- **Laba usaha** = {f(x["pend"])} − {f(x["hpp"])} − {f(x["bj"])} − {f(x["bu"])} + {f(x["lain"])} = **{f(x["ebit"])}**; EBITDA = + {f(x["peny_tot"], 2)} = **{f(x["ebitda"])}**')
    w(f'- **Beban keuangan** = ' + ' + '.join(f'bunga {f_} {f(x["pin0"][f_])} × {pc(v("L1.12.BUNGA_PCT", ix(f=f_), t))} ÷ 12 = {f(x["bunga_f"][f_])}' for f_ in FAS)
      + f' + bunga sewa {f(x["bunga_sewa"], 2)} − pendapatan bunga {f(x["pdpt_bunga"])} = **{f(x["keu"])}**')
    w(f'- **Laba sebelum pajak** = **{f(x["lsp"])}**; penghasilan kena pajak kumulatif = {f(x["pkp"])}; PPh tahun berjalan = 22% × {f(max(Z, x["pkp"]))} = {f(x["pph_ytd"])}; beban pajak kini = {f(x["pph_ytd"])} − {f(x["pph_ytd"] - x["pph"])} = **{f(x["pph"])}**')
    w(f'- beban pajak tangguhan = {f(x["pt0"])} − {f(x["pt"])} = {f(x["b_pt"])}; **laba bersih** = {f(x["lsp"])} − {f(x["pph"])} − ({f(x["b_pt"])}) = **{f(x["lb"])}**; OCI = {f(x["oci"])}; laba komprehensif **{f(x["lb"] + x["oci"])}**')
    w()
    w('### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)')
    w(f'- PPN keluaran = (neto kanal × porsi kena PPN 0 + culling {f(x["afkir"])}) × 11% = **{f(x["ppn_k"])}**')
    w(f'- dasar pembelian non-bahan = beban umum tunai {f(x["ga_tot"])} + overhead farm tunai {f(x["pool_tunai"])} + pengiriman {f(x["kirim"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + khusus {f(x["khusus"])} = **{f(x["dasar_lain"])}**')
    w(f'- PPN masukan = ({f(x["beli_b"])} + {f(x["dasar_lain"])} + belanja modal {f(x["capex"])}) × 11% × {pc(x["PMASUK"])} = **{f(x["ppn_m"])}**; setoran = saldo kurang bayar bulan lalu = {f(x["setor"])}; saldo PPN = {f(x["ppn_awal"])} + {f(x["ppn_k"])} − {f(x["ppn_m"])} − {f(x["setor"])} = **{f(x["ppn_akhir"])}**')
    w(f'- utang PPh = {f(x["pph_awal"])} + {f(x["pph"])} − PPh 25 {f(x["pph25"])} = **{f(x["pph_akhir"])}**')
    w(f'- utang usaha = {f(x["beli_b"])} × (1 + 11% × 0) × 20 ÷ {D} = {f(x["ub"])}; utang lain-lain = {f(x["dasar_lain"])} × 20 ÷ {D} = {f(x["ul"])}; akrual = ({f(x["ga_tot"])} + {f(x["pool_tunai"])}) × 5 ÷ {D} = {f(x["akr"])}')
    w(f'- liabilitas imbalan kerja = {f(x["imb0"])} + {f(x["imbal"])} − {f(x["pesangon"])} + {f(x["ukur"])} = {f(x["imb"])}; provisi = {f(x["prov0"])} + {f(x["prov_b"])} − {f(x["prov_p"])} = {f(x["prov"])}')
    w(f'- **Aset modal kerja** = piutang {f(sum(x["piut"].values()))} − cadangan {f(sum(x["ckpn"].values()))} + persediaan bahan {f(x["pers_bahan"])} + persediaan hasil {f(x["pers_hasil"])} + aset biologis ({f(x["bio_biaya"])} + {f(x["bio_adj"])}) + uang muka pemasok {f(x["umpk"])} + dibayar di muka {f(x["prepaid"])} = **{f(x["mka"])}**')
    w(f'- **Liabilitas modal kerja** = {f(x["ub"])} + {f(x["ul"])} + uang muka pelanggan {f(sum(x["ump"].values()))} + akrual {f(x["akr"])} + THR {f(x["thr"])} + gaji {f(x["ug"])} + BPJS {f(x["ubp"])} + bonus {f(x["bon"])} + imbalan {f(x["imb"])} + PPh (bertanda) {f(x["pph_akhir"])} + PPN (bertanda) {f(x["ppn_akhir"])} + provisi {f(x["prov"])} + plasma {f(x["plasma"])} = **{f(x["mkl"])}**')
    w(f'- **Arus kas operasi** = laba bersih {f(x["lb"])} + penyusutan {f(x["peny_tot"], 2)} + pajak tangguhan {f(x["b_pt"])} − laba pelepasan {f(x["laba_lepas"])} − kenaikan aset modal kerja ({f(x["mka"])} − {f(x["mka0"])}) + kenaikan liabilitas modal kerja ({f(x["mkl"])} − {f(x["mkl0"])}) − pengukuran kembali {f(x["ukur"])} = **{f(x["op"])}**')
    w(f'- **Investasi** = {f(x["hasil"])} − {f(x["capex"])} = **{f(x["inv"])}**; **pendanaan sebelum rekening koran** = pencairan {f(x["cair"])} − angsuran {f(x["angs"])} − pokok sewa {f(x["pokok_sewa"], 2)} + setoran {f(x["setor_modal"])} − dividen {f(x["dividen"])} = **{f(x["fin0"])}**')
    w(f'- kas sebelum rekening koran = {f(x["kas0"])} + {f(x["op"])} + {f(x["inv"])} + {f(x["fin0"])} = {f(x["kas_pre"])}; kas minimum {f(x["kas_min"])}; saldo rekening koran awal {f(x["pin0"][RK])} → tarik (lunasi) = **{f(x["rv"])}**; pendanaan **{f(x["fin"])}**; arus kas bersih **{f(x["op"] + x["inv"] + x["fin"])}**; **kas akhir {f(x["kas"])}**')
    w(f'- uji kas metode langsung: {f(x["kas0"])} + masuk {f(x["masuk"])} − keluar {f(x["keluar"])} = {f(x["kas_langsung"])} (selisih {f(x["kas"] - x["kas_langsung"])})')
    w(f'- **Jumlah aset** = kas {f(x["kas"])} + {f(x["mka"])} + aset tetap neto ({f(x["fa_h"])} − {f(x["fa_ak"])}) + AdP {f(x["adp"])} + hak guna {f(x["rou"], 2)} + pajak tangguhan (bertanda) {f(x["pt"])} = **{f(x["aset"])}**')
    w(f'- **Jumlah liabilitas** = {f(x["mkl"])} + ' + ' + '.join(f'{f_} {f(x["pin"][f_])}' for f_ in FAS) + f' + liabilitas sewa {f(x["liab_sewa"], 2)} = **{f(x["liab"])}**')
    w(f'- **Ekuitas** = modal {f(x["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["dividen"])} = {f(x["sl"])}) + akumulasi OCI {f(x["akum_oci"])} = **{f(x["ek"])}**; aset − liabilitas − ekuitas = {f(x["aset"] - x["liab"] - x["ek"])}')
    w()

w('## 4. Pemeriksaan identitas (semua harus nol, pecahan penuh)')
chk = periksa()
w(f'{len(chk)} butir diperiksa; yang tidak nol: {sum(1 for _, _, x_ in chk if x_ != 0)}. Jenis butir: neraca pembuka seimbang dan tb_awal nol; per bulan aset = liabilitas + ekuitas; '
  'kas tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; mutasi ekor dan mutasi Rp aset biologis per flok; biaya per ekor × ekor keluar dan sisa = biaya tersedia; '
  'bauran grade dan bauran panen berjumlah 1; mutasi unit dan Rp tiap bahan; bahan dipakai = jumlah biaya bahan flok; mutasi kg dan Rp tiap produk; volume jual = jumlah kanal; '
  'pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; SDM langsung = upah flok; biaya masuk persediaan = biaya telur + biaya panen pindah; mutasi utang plasma; '
  'aset biologis + persediaan hasil menutup; biaya farm menurut sifat = biaya flok + menganggur; semua pembagi bagian P(b) tidak nol. '
  'Selain itu `tulis.py` menguji neraca saldo menurut fungsi (akun neraca + laba rugi kumulatif − saldo laba awal + dividen = 0) tiap bulan.')
w()
w('## 5. Akun TB `BIAYA_DISERAP` (revisi 11, bagian O)')
w('Isi per bulan = jumlah atas semua flok dari upah langsung (K-33) + overhead (K-32, termasuk bagian mengikuti kegiatan); seluruhnya, tanpa porsi dikapitalisasi. Kredit, ditulis negatif, kumulatif.')
w()
w('| Bulan | Upah langsung | Overhead | Isi bulan itu | Uji: SDM LANGSUNG + pool − menganggur | Saldo `AKUN:BIAYA_DISERAP` |')
w('|---|---|---|---|---|---|')
_kum = F(0)
for t in T:
    _u, _o = biaya_diserap(t); _kum += _u + _o
    w(f'| {t} | {f(_u, 2)} | {f(_o, 2)} | {f(_u + _o, 2)} | {f(biaya_diserap_uji(t), 2)} | **{f(-_kum)}** |')
w()
w('Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.')
with open(OUT + '/KUNCI.md', 'w', encoding='utf-8') as f_:
    f_.write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
