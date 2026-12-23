# Membangkitkan KUNCI.md OPS-67 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops67/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def kos(d, c, f=pc): return f(d[c]) if c in d else 'kosong'
AG = [c for c in C if agen(c)]; PR = [c for c in C if not agen(c)]

w('# KUNCI OPS-67: skenario rekaan agen dan biro perjalanan (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-67, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Unit, stok blok, dan jam boleh pecahan (K-01). NTB = nilai transaksi bruto.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah agen dan biro perjalanan rekaan menjual lewat enam kanal. Empat kanal berperan **agen**: tiket pesawat dan hotel dijual atas nama maskapai dan hotel (pendapatan hanya komisi, insentif volume, dan biaya layanan), visa dan dokumen dijual sebagai perantara, dan pelanggan korporat berkredit memesan tiket dan hotel dengan 70% nilainya ditagihkan bulanan. Dua kanal berperan **prinsipal**: paket tur grup dan perjalanan ibadah dijual sebagai paket milik sendiri; biro membeli blok kursi dan kamar dari pemasok, menanggung biaya tur (akomodasi darat, transportasi, makan, pemandu, transfer), dan mengakui penjualan paket secara bruto saat berangkat.')
w()
w('Uang pelanggan kanal agen yang dibayar tunai menjadi dana titipan; untuk tiket pesawat dan korporat berkredit dana itu disimpan di rekening penampung (kas dibatasi), sedangkan hotel dan visa memakai rekening biasa. Jamaah perjalanan ibadah menabung bertahap; tabungannya (juga di rekening penampung) dipakai untuk separuh harga paket saat berangkat. Biro memberi promo dan poin kepada pengguna akhir, insentif kepada hotel mitra dan korporat, memungut pajak tiket atas nama pihak lain, dan menyimpan saldo dompet pelanggan.')
w()
w('Januari: pembelian perangkat layanan baru (siap Februari), rekening koran dilunasi, dan utilisasi layanan di bawah normal sehingga ada beban kapasitas menganggur. Februari: bulan pendek; promo visa dinaikkan menjadi 6% sehingga melebihi pendapatan kanal visa (batas pengurang mengikat dan pendapatan neto visa nol); deposit pemasok paket tur habis terpakai; bonus dibayar; sewa kantor layanan dimulai; saldo PPN menjadi lebih bayar. Maret: keberangkatan ibadah dan tur memuncak, utilisasi penuh, THR dan dividen dibayar, kredit investasi dicairkan, kendaraan pemasaran dilepas, dan saldo pajak tangguhan menjadi liabilitas.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Porsi penjualan internal kosong. Uang muka pelanggan dan pemasok lapis umum kosong.')
w()
w('### Kanal, peran, volume, harga (K-10, K-11)')
tb(['Kanal', 'Peran', 'Pelanggan menurut kontrak', 'Unit terjual Jan / Feb / Mar', 'Nilai transaksi per unit Jan / Feb / Mar', 'Porsi kredit', 'Porsi penampung', 'Porsi kena PPN'],
   [[c, PERAN[c], PELANGGAN[c], tri(VOL[c]), tri(HARGA[c]), kos(PK, c), kos(PEN, c, q), pc(PKENA[c])] for c in C])
w('### Pendapatan, pembatalan, poin, promo (K-12..K-15a)')
tb(['Kanal', 'Tingkat komisi', 'Insentif volume', 'Biaya layanan per unit', 'Tingkat pembatalan', 'Porsi komisi dibalik', 'Poin terbit / ditebus / kedaluwarsa', 'Liabilitas poin awal', 'Promo Jan / Feb / Mar', 'Insentif mitra', 'Beban penjualan khusus Jan / Feb / Mar'],
   [[c, kos(TAKE, c), kos(INSV, c), kos(LAYANAN, c, n0), kos(BATAL, c), kos(BALIK, c),
     (f"{pc(POIN[c])} / {pc(TEBUS[c])} / {pc(HANGUS_POIN[c])}" if c in POIN else 'kosong'), n0(O['liab_poin'][c]),
     (tri(PROMO[c], pc) if c in PROMO else 'kosong'), kos(MITRA, c), tri(BEBAN_JUAL_LAIN.get(c, [0, 0, 0]))] for c in C])
w('Tingkat komisi paket tur grup (5%) sengaja diisi walau kanal itu prinsipal: menurut bagian B nilainya harus diabaikan (komisi nol).')
w()
w('### Dana pelanggan dan tagihan (K-20..K-27a)')
tb(['Kanal', 'Hari kredit refund', 'Hari dana titipan', 'Hari utang pemasok', 'Setoran jamaah Jan / Feb / Mar', 'Porsi dana jamaah', 'Hari bayar sebelum berangkat', 'Dompet: porsi / hari', 'Pungutan: persen / hari ditahan', 'Hari piutang', 'Cadangan kerugian'],
   [[c, kos(HARI_REFUND, c, q), kos(HARI_TITIP, c, q), kos(HARI_UP, c, q), tri(SETORAN_J.get(c, [0, 0, 0])), kos(PORSI_J, c),
     kos(HARI_MUKA, c, q), (f"{pc(DOMPET[c])} / {HARI_DOMPET[c]}" if c in DOMPET else 'kosong'),
     (f"{pc(PUNG[c])} / {HARI_PUNG[c]}" if c in PUNG else 'kosong'), kos(DSO, c, q), kos(CKPN_PCT, c)] for c in C])
w('### Blok kuota, deposit, biaya langsung (K-28..K-29c)')
tb(['Kanal', 'Stok blok awal (unit)', 'Saldo Rp blok awal', 'Biaya per unit awal', 'Tarif net blok', 'Hari stok blok', 'Porsi hangus', 'Kuota (memo)', 'Deposit awal / dibayar', 'Porsi dilunasi deposit', 'Hari kasbon', 'Hari utang biaya'],
   [[c, n0(O['stok'][c]), n0(O['blok'][c]), n0(O['blok'][c] / O['stok'][c]), kos(TARIF_NET, c, n0), kos(HARI_STOK, c, q), kos(HANGUS_BLOK, c),
     kos(KUOTA, c, q), f"{n0(O['dep'][c])} / " + (', '.join(f'{NB[t]} {n0(v)}' for (cc, t), v in DEP_BAYAR.items() if cc == c) or '0'),
     kos(PORSI_DEP, c), kos(HARI_KASBON, c, q), kos(HARI_UB, c, q)] for c in C])
tb(['Kanal'] + M + ['Jumlah biaya tur per unit', 'Pihak ketiga per unit', 'Biaya kartu', 'Kompensasi', 'Selisih tarif', 'Penipuan'],
   [[c] + [n0(BIAYA_TUR[(c, m)]) if (c, m) in BIAYA_TUR else '-' for m in M] +
    [n0(sum(BIAYA_TUR.get((c, m), 0) for m in M)), kos(P3, c, n0), kos(KARTU, c), kos(KOMP, c), kos(SELISIH, c), kos(FRAUD, c)] for c in C])
w('Biaya tur dan pihak ketiga per unit pada harga Desember 2026 (diindeks inflasi). Biaya akomodasi 50.000 per unit di kanal hotel (agen) sengaja diisi: biaya tur kanal agen harus nol karena unit blok dipakai nol (K-29).')
w()
w('### Layanan staf dan pool (K-30..K-35)')
tb(['Kanal', 'Jam staf per unit', 'Jam sistem per unit', 'Luas ruang (m²)', 'Ongkos kirim per unit', 'Komisi dibayar (lapis umum)', 'Listing per bulan'],
   [[c, q(JAM_LAYANAN[c]), q(JAM_SISTEM[c]), LUAS[c], kos(KIRIM_UNIT, c, n0), kos(KOMISI_PCT, c), kos(LISTING, c, n0)] for c in C])
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif kegiatan Jan / Feb / Mar', 'Porsi variabel', 'Basis alokasi'],
   [[j + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung',
     (tri(TARIF_SIS) + ' per unit' if g == G_SIS else tri(TARIF_PUS) + ' per jam' if g == G_PUS else '-'),
     kos(POOL_VAR, g), {'jam': 'jam layanan', 'unit': 'unit terjual', 'sistem': 'jam sistem', 'luas': 'luas ruang'}[POOL_BASIS[g]]] for j, g in enumerate(G)])
w(f'Tarif pusat layanan dikosongkan di Maret. Utilisasi kapasitas normal {pc(KAPN)}. Porsi biaya bersama {PB}. Jam kerja per orang per hari {JAM_KERJA}; pemandu dan tenaga lepas harian {PEMANDU} orang; tarif jam harian Rp {n0(TARIF_JAM)} (harga Des 2026, diindeks upah).')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}. Saldo awal utang THR = orang × (pokok + tunjangan) × faktor × 9/12; utang bonus = orang × (pokok + tunjangan) × faktor × 10/12.')
w()
w('### Beban umum, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Hari akrual {HAKR}; hari utang bahan {DPO_B} (tidak berpengaruh, pembelian bahan nol); hari utang lain {DPO_L}.')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}, penyusutannya ke pool 3): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])} masa manfaat {MASA_MANFAAT} bulan. Provisi: beban {tri([PROVISI_BEBAN.get(t, 0) for t in T])}; pemakaian Maret Rp {n0(PROVISI_PAKAI["2027-03"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"]["kredit investasi"])}, bunga {pc(BUNGA["kredit investasi"])}, pencairan Maret Rp {n0(CAIR["2027-03"])}, angsuran {tri([ANGSURAN[t] for t in T])}. Rekening koran: saldo awal Rp {n0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Dividen Maret Rp {n0(DIVIDEN["2027-03"])}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal Rp {n0(KOREKSI)} per bulan; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 Rp {n0(PPH25)} per bulan; pelunasan PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
ENGA = [('Persediaan blok kuota', 'blok'), ('Deposit kepada pemasok', 'dep'), ('Piutang refund dari pemasok', 'piut_ref'), ('Kasbon pemandu', 'kasbon')]
ENGL = [('Dana titipan pelanggan', 'titip'), ('Utang pemasok atas penjualan kredit', 'up'), ('Utang biaya langsung (termasuk PPN)', 'ub'),
        ('Uang muka pelanggan engine', 'um'), ('Dana jamaah', 'jamaah'), ('Utang pungutan', 'pung'), ('Liabilitas poin', 'liab_poin'),
        ('Saldo dompet', 'dompet')]
tb(['Saldo engine per kanal'] + C, [[nm] + [n0(O[k_][c]) for c in C] for nm, k_ in ENGA + ENGL] +
   [['Kas dibatasi = porsi penampung × (titipan − piutang refund + jamaah)'] + [n0(O['kasdib'][c]) for c in C]])
rows = [['Kas', n0(O['kas'])], ['Piutang usaha (korporat berkredit)', n0(sum(O['piutang'].values()))], ['Cadangan kerugian', n0(-sum(O['ckpn'].values()))]]
rows += [[nm, n0(sum(O[k_].values()))] for nm, k_ in ENGA] + [['Biaya dibayar di muka', n0(O['prepaid'])],
        ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Kas dibatasi di rekening penampung', n0(OPEN['kd'])],
        ['Pajak tangguhan neto', n0(O['pt'])], ['**Jumlah aset**', n0(OPEN['aset'])],
        ['Utang lain-lain', n0(O['utang_lain'])], ['Akrual', n0(O['akrual'])], ['Utang THR', n0(sum(O['thr'].values()))],
        ['Utang gaji', n0(sum(O['gaji'].values()))], ['Utang BPJS', n0(sum(O['bpjs'].values()))], ['Utang bonus', n0(sum(O['bonus'].values()))],
        ['Liabilitas imbalan kerja', n0(O['imbalan'])], ['Utang PPh badan', n0(O['pph'])], ['Saldo PPN (kurang bayar)', n0(O['ppn'])],
        ['Provisi', n0(O['provisi'])]] + [[nm, n0(sum(O[k_].values()))] for nm, k_ in ENGL] + [
        ['Kredit investasi', n0(O['pinjaman']['kredit investasi'])], ['Rekening koran', n0(O['pinjaman']['rekening koran'])],
        ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()

for i, t in enumerate(T):
    s = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; en = EN[t]; hk = c_['hk']
    w(f'## {s}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s}.1 Unit, NTB, pendapatan peran agen dan prinsipal, pembatalan (K-11..K-14)')
    tb(['Kanal', 'NTB = unit × nilai per unit', 'Komisi = NTB agen × tingkat', 'Insentif volume', 'Biaya layanan = unit agen × tarif', 'Nilai refund = NTB × pembatalan', 'Komisi batal = refund agen × tingkat × porsi dibalik', 'Komisi neto', 'Penjualan paket', 'Refund paket prinsipal'],
       [[c, f"{q(e['unit'])} × {n0(e['harga'])} = {n0(e['ntb'])}",
         (f"{n0(e['ntb_a'])} × {pc(TAKE[c])} = {n2(e['komisi'])}" if e['komisi'] else '0'),
         (f"{n0(e['ntb_a'])} × {pc(INSV[c])} = {n2(e['ins'])}" if e['ins'] else '0'),
         (f"{q(e['unit_a'])} × {n0(LAYANAN[c])} = {n0(e['lay'])}" if e['lay'] else '0'),
         (f"{n0(e['ntb'])} × {pc(BATAL[c])} = {n2(e['refund'])}" if e['refund'] else '0'),
         (f"{n2(e['ref_a'])} × {pc(TAKE[c])} × {pc(BALIK[c])} = {n2(e['kbatal'])}" if e['kbatal'] else '0'),
         n2(e['kneto']), n0(e['paket']), n2(e['ref_p'])] for c in C for e in [en[c]]])
    w(f'### {s}.2 Poin, promo, insentif mitra, pengurang pendapatan, pendapatan neto (K-15, K-15a, K-16)')
    tb(['Kanal', 'Poin: awal + terbit − ditebus − kedaluwarsa = akhir', 'Promo', 'Insentif mitra', 'Imbalan ke pengguna akhir = promo + poin terbit', 'Imbalan ke pelanggan kontrak', 'Pendapatan sebelum imbalan', 'Pengurang = min(imbalan kontrak; max(0; sebelum))', 'Beban promo = imbalan pengguna + mitra − pengurang', 'Pendapatan neto'],
       [[c, f"{n2(e['poin0'])} + {n2(e['terbit'])} − {n2(e['tebus'])} − {n2(e['hangus_poin'])} = {n2(e['poin'])}" if (e['poin0'] or e['terbit']) else '0',
         (f"{n0(e['ntb'])} × {pc(PROMO[c][i])} = {n2(e['promo'])}" if e['promo'] else '0'),
         (f"{n0(e['ntb'])} × {pc(MITRA[c])} = {n2(e['mitra'])}" if e['mitra'] else '0'),
         n2(e['imb_user']), f"{PELANGGAN[c]}: {n2(e['imb_k'])}",
         f"{n2(e['komisi'])} + {n2(e['ins'])} + {n0(e['lay'])} + {n0(e['paket'])} + {n2(e['hangus_poin'])} − {n2(e['kbatal'])} − {n2(e['ref_p'])} = {n2(e['pend_seb'])}",
         f"min({n2(e['imb_k'])}; {n2(max(F(0), e['pend_seb']))}) = {n2(e['pengurang'])}" + (' **(mengikat)**' if e['imb_k'] > e['pend_seb'] else ''),
         f"{n2(e['imb_user'])} + {n2(e['mitra'])} − {n2(e['pengurang'])} = {n2(e['beban_promo'])}", n2(e['neto'])] for c in C for e in [en[c]]])
    w(f"**Pendapatan bersih** = Σ pendapatan neto = {' + '.join(n2(x['neto_c'][c]) for c in C)} = **{n2(x['pend'])}**. Beban promo engine = {n2(x['beban_promo'])}.")
    w()
    w(f'### {s}.3 Tagihan, refund, dana titipan, utang pemasok, kas dibatasi (K-20..K-24)')
    tb(['Kanal', 'Nilai ditagih = NTB − refund + layanan', 'Tagihan kredit = ditagih × porsi kredit', 'Penerimaan tunai = (NTB + layanan) × (1 − porsi kredit)', 'Refund dibayar = refund agen × (1 − porsi kredit)', 'Piutang refund = dibayar × hari ÷ hari kalender', 'Refund dikonfirmasi = awal + dibayar − akhir'],
       [[c, n2(e['ditagih']), n2(e['tagih']), n2(e['terima']), n2(e['bayar_ref']),
         (f"{n2(e['bayar_ref'])} × {HARI_REFUND[c]} ÷ {D} = {n2(e['piut_ref'])}" if agen(c) else '0'),
         f"{n2(e['pr0'])} + {n2(e['bayar_ref'])} − {n2(e['piut_ref'])} = {n2(e['konf'])}"] for c in C for e in [en[c]]])
    tb(['Kanal agen', 'Dana diterima = NTB agen × (1 − porsi kredit)', 'Komisi dipotong = komisi neto × (1 − porsi kredit)', 'Target = (diterima − dipotong) × hari ÷ hari kalender', 'Setoran = awal + diterima − dikonfirmasi − dipotong − target', 'Dana titipan akhir', 'Utang pemasok: awal + baru − setoran = akhir'],
       [[c, n2(e['diterima']), n2(e['dipotong']), f"{n2(e['diterima'] - e['dipotong'])} × {HARI_TITIP[c]} ÷ {D} = {n2(e['target_t'])}",
         f"{n2(e['ti0'])} + {n2(e['diterima'])} − {n2(e['konf'])} − {n2(e['dipotong'])} − {n2(e['target_t'])} = {n2(e['setor_t'])}", n2(e['titip']),
         (f"baru ({n0(e['ntb_a'])} − {n2(e['ref_a'])} − {n2(e['kneto'])}) × {pc(PK[c])} = {n2(e['baru'])}; setoran {n2(e['up0'])} + {n2(e['baru'])} − {n2(e['baru'])} × {HARI_UP[c]} ÷ {D} = {n2(e['setor_p'])}; akhir {n2(e['up'])}" if c in PK else f"{n2(e['up0'])} + 0 − {n2(e['setor_p'])} = {n2(e['up'])}")]
        for c in AG for e in [en[c]]])
    tb(['Kanal', 'Kas dibatasi: awal + porsi × (diterima − setoran − dipotong − refund dibayar + setoran jamaah − jamaah dipakai) = akhir'],
       [[c, f"{n2(e['kd0'])} + {q(PEN[c])} × ({n2(e['diterima'])} − {n2(e['setor_t'])} − {n2(e['dipotong'])} − {n2(e['bayar_ref'])} + {n0(e['setor_j'])} − {n2(e['pakai_j'])}) = {n2(e['kasdib'])}"]
        for c in C if c in PEN for e in [en[c]]])
    w(f"Kas dibatasi semua kanal = {n2(x['kd'])} (kanal tanpa porsi penampung nol).")
    w()
    w(f'### {s}.4 Dana jamaah, uang muka pelanggan engine, dompet, pungutan (K-25..K-27a)')
    e = en[PI]
    w(f"- Dana jamaah ({PI}): dipakai = min({n2(e['j0'])} + {n0(e['setor_j'])}; {n0(e['ntb_p'])} × {pc(PORSI_J[PI])} = {n2(e['butuh_j'])}) = {n2(e['pakai_j'])}; saldo akhir = {n2(e['j0'])} + {n0(e['setor_j'])} − {n2(e['pakai_j'])} = {n2(e['jamaah'])}.")
    w('- Uang muka pelanggan engine = NTB prinsipal bulan berikut × hari ÷ hari kalender bulan ini: ' + '; '.join(
        f"{c} {n0(en[c]['ntb_p_next'])} × {HARI_MUKA[c]} ÷ {D} = {n2(en[c]['um'])}" for c in PR) + ('. (Maret memakai NTB Maret, K-03.)' if i == 2 else '.'))
    w('- Saldo dompet = NTB × porsi × hari ÷ hari kalender: ' + '; '.join(
        f"{c} {n0(en[c]['ntb'])} × {pc(DOMPET[c])} × {HARI_DOMPET[c]} ÷ {D} = {n2(en[c]['dompet'])}" for c in C if c in DOMPET) + '.')
    e = en[TP]
    w(f"- Pungutan ({TP}): dipungut = {n0(e['ntb'])} × {pc(PUNG[TP])} = {n2(e['pung_in'])}; setoran = {n2(e['pg0'])} + {n2(e['pung_in'])} − {n2(e['pung_in'])} × {HARI_PUNG[TP]} ÷ {D} = {n2(e['setor_pg'])}; utang akhir {n2(e['pung'])}.")
    w()
    w(f'### {s}.5 Blok kuota, harga rata-rata, deposit (K-28, K-28a, K-28b)')
    tb(['Kanal', 'Dipakai = unit prinsipal × (1 − pembatalan)', 'Hangus = stok awal × porsi', 'Target = dipakai bulan berikut × hari ÷ hari kalender', 'Beli = max(0; dipakai + hangus + target − stok awal)', 'Stok akhir', 'Harga rata-rata = (saldo awal + beli × tarif net) ÷ (stok awal + beli)', 'Beban pokok blok', 'Rugi hangus', 'Saldo Rp akhir'],
       [[c, (f"{q(e['unit_p'])} × {q(1 - BATAL.get(c, 0))} = {q(e['dipakai'])}" if not agen(c) else '0'), f"{q(e['st0'])} × {kos(HANGUS_BLOK, c)} = {q(e['hangus_u'])}",
         (f"{q(e['dipakai_next'])} × {HARI_STOK[c]} ÷ {D} = {q(e['target_b'])}" if not agen(c) else '0'),
         f"max(0; {q(e['dipakai'])} + {q(e['hangus_u'])} + {q(e['target_b'])} − {q(e['st0'])}) = {q(e['beli'])}", q(e['stok']),
         f"({n2(e['bl0'])} + {q(e['beli'])} × {n0(e['hb'])}) ÷ ({q(e['st0'])} + {q(e['beli'])}) = {q(e['avg'], 4)}",
         n2(e['hpp_blok']), n2(e['rugi_hangus']), f"{n2(e['bl0'])} + {n2(e['nbeli'])} − {n2(e['hpp_blok'])} − {n2(e['rugi_hangus'])} = {n2(e['blok'])}"]
        for c in C for e in [en[c]]])
    e = en[PT]
    w(f"Deposit ({PT}): dipakai = min({n2(e['dp0'])} + {n0(e['dep_bayar'])}; {n2(e['nbeli'])} × {pc(PORSI_DEP[PT])}) = {n2(e['dep_pakai'])}; saldo akhir {n2(e['dep'])}. Persediaan blok (K-94) = {n2(x['pers'])}.")
    w()
    w(f'### {s}.6 Biaya tur, pihak ketiga, biaya pembayaran, kasbon, utang biaya langsung (K-29..K-29c)')
    tb(['Kanal', 'Biaya tur = biaya per unit × dipakai × indeks', 'Pihak ketiga = unit × per unit × indeks', 'Biaya kartu = penerimaan tunai × persen', 'Kompensasi', 'Selisih tarif', 'Penipuan', 'Kasbon = tur × hari ÷ hari kalender', 'Utang biaya = (beli Rp − deposit dipakai + tur + pihak ketiga) × (1 + PPN × porsi) × hari ÷ hari kalender'],
       [[c, (f"{n0(e['tur_unit'])} × {q(e['dipakai'])} × {q(I, 9)} = {n2(e['tur'])}" if e['tur_unit'] else '0') + (' (agen: dipakai nol)' if agen(c) and e['tur_unit'] else ''),
         (f"{q(e['unit'])} × {n0(P3[c])} × {q(I, 9)} = {n2(e['p3'])}" if e['p3'] else '0'),
         (f"{n2(e['terima'])} × {pc(KARTU[c])} = {n2(e['kartu'])}" if e['kartu'] else '0'), n2(e['komp']), n2(e['selisih']), n2(e['fraud']),
         (f"{n2(e['tur'])} × {HARI_KASBON[c]} ÷ {D} = {n2(e['kasbon'])}" if c in HARI_KASBON else '0'),
         (f"({n2(e['nbeli'])} − {n2(e['dep_pakai'])} + {n2(e['tur'])} + {n2(e['p3'])}) × {q(1 + TPPN * PMASUK)} × {HARI_UB[c]} ÷ {D} = {n2(e['ub'])}" if c in HARI_UB else '0 (hari kosong)')]
        for c in C for e in [en[c]]])
    w(f"Dasar PPN masukan engine = Σ (beli Rp + tur + pihak ketiga) = {n2(x['dasar_e'])}.")
    w()
    w(f'### {s}.7 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah pemandu harian (K-52) = {PEMANDU} × {JAM_KERJA} × {hk} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['harian']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['harian'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {s}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['lepas_h'])} / {n2(d['lepas_ak'])}" if d['lepas_h'] else '-'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs)})^−{SEWA_MASA}) ÷ {q(rs)} × (1 + {q(rs)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}. Porsi pokok {n2(ls['pokok'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok = {n0(SEWA_BAYAR)} − {n2(ls['bunga'])} = {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PP[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
    w()
    w(f"Penyusutan per tujuan: PABRIK {n2(peny_tuj(t, 'PABRIK'))} (ke pool 3), JUAL {n2(peny_tuj(t, 'JUAL'))}, UMUM {n2(peny_tuj(t, 'UMUM'))}.")
    w()
    w(f'### {s}.9 Jam layanan, pool, faktor serap, alokasi, biaya langsung (K-30..K-37)')
    w('Jam layanan = unit × jam per unit: ' + '; '.join(f"{c} {q(en[c]['unit'])} × {q(JAM_LAYANAN[c])} = {q(en[c]['jam'])}" for c in C) + f"; jumlah {q(c_['jam_tot'])}. Jam sistem: " + '; '.join(f"{c} {q(en[c]['jam_sis'])}" for c in C) + f"; jumlah {q(c_['sis_tot'])}. Unit terjual jumlah {q(c_['unit_tot'])}; luas jumlah {q(c_['luas_tot'])}.")
    w()
    w(f"Jam tersedia = ({HC['LANGSUNG']} × {PB} + {PEMANDU}) × {JAM_KERJA} × {hk} = {q(c_['tersedia'])}. Utilisasi = {q(c_['jam_tot'])} ÷ {q(c_['tersedia'])} = {q(c_['util'], 9)}. Faktor serap = min(1; {q(c_['util'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}. Kebutuhan staf (memo) = {q(c_['jam_tot'])} ÷ ({JAM_KERJA} × {hk}) = {q(c_['staf'], 4)} orang.")
    w()
    w(f"Bagian mengikuti kegiatan (K-32a): sistem reservasi {n0(TARIF_SIS[i])} × {q(c_['unit_tot'])} × {q(I, 9)} = {n2(c_['gerak'][G_SIS])}; pusat layanan {n0(TARIF_PUS[i])} × {q(c_['jam_tot'])} × {q(I, 9)} = {n2(c_['gerak'][G_PUS])}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + C,
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][c]['alok'][g_]) for c in C] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][c]['ovh_alok']) for c in C]])
    w(f"Pool 1 = biaya SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])}; pool 2 = SDM STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])}; pool 3 = penyusutan PABRIK {n2(peny_tuj(t, 'PABRIK'))}; pool 4–9 = dasar × {q(I, 9)}. Alokasi = (variabel + tetap diserap) × basis kanal ÷ jumlah basis. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    tb(['Kanal', 'Upah layanan = SDM LANGSUNG × jam kanal ÷ jumlah jam', 'Overhead alokasi', 'Bagian kegiatan', 'Overhead kanal', 'Blok + hangus', 'Tur + pihak ketiga', 'Kartu + kompensasi + selisih + penipuan', 'Biaya langsung', 'Laba kotor kanal (memo)'],
       [[c, f"{n2(SD[t]['LANGSUNG']['tot'])} × {q(en[c]['jam'])} ÷ {q(c_['jam_tot'])} = {n2(co['upah'])}", n2(co['ovh_alok']), n2(co['ovh_gerak']), n2(co['ovh']),
         n2(en[c]['hpp_blok'] + en[c]['rugi_hangus']), n2(en[c]['tur'] + en[c]['p3']),
         n2(en[c]['kartu'] + en[c]['komp'] + en[c]['selisih'] + en[c]['fraud']), n2(co['bl']), n2(co['lk'])] for c in C for co in [CO[t][c]]])
    w(f"**Beban pokok penjualan** = Σ biaya langsung {n2(x['bl_tot'])} + menganggur {n2(c_['idle'])} = **{n2(x['hpp'])}**.")
    w()
    w(f'### {s}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) = " + ' + '.join(f"{q(en[c]['unit'])} × {n0(KIRIM_UNIT[c])}" for c in KIRIM_UNIT) + f" = {n2(x['kirim'])}; komisi dibayar (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}; beban promo engine {n2(x['beban_promo'])}.")
    w(f"- Piutang korporat berkredit = (tagihan kredit {n2(en[KB]['tagih'])} + PPN di dalamnya {n2(en[KB]['ppn_tagih'])}) × {DSO[KB]} ÷ {D} = {n2(x['piut'][KB])}; PPN di dalam tagihan kredit (K-20) = (komisi neto {n2(en[KB]['kneto'])} + biaya layanan {n2(en[KB]['lay'])}) × porsi kredit {pc(PK[KB])} × porsi kena PPN {pc(PKENA[KB])} × {pc(TPPN)}; cadangan {pc(CKPN_PCT[KB])} = {n2(x['ckpn'][KB])}; beban kerugian piutang = {n2(sum(x['ckpn'].values()))} − {n2(x['ckpn0'])} = {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + beban promo {n2(x['beban_promo'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba kotor** = {n2(x['pend'])} − {n2(x['hpp'])} = {n2(x['pend'] - x['hpp'])}. **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = {n2(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = {pc(TPPH)} × itu = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = saldo bulan lalu {n0(x['pt0'])} − saldo bulan ini {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w('- Dasar PPN keluaran per kanal (agen: komisi neto + layanan; prinsipal: NTB − refund) × porsi kena PPN: ' + '; '.join(
        f"{c} {n2(en[c]['dasar_ppn_k'])} × {pc(PKENA[c])}" for c in C) + f". PPN keluaran = jumlah × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Pool tunai engine (K-66) = pool 4–9 bagian dasar {n2(sum(c_['pool'][g_] for g_ in G[3:]))} + bagian kegiatan {n2(c_['gerak_tot'])} = {n2(x['pool_tunai'])}.")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + pool tunai {n2(x['pool_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (engine {n2(x['dasar_e'])} + non-bahan {n2(x['dasar_lain'])} + capex {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}.")
    w(f"- Setoran = saldo kurang bayar bulan lalu bila positif = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96; tidak disetor bulan berikut).' if x['ppn_akhir'] < 0 else ' (kurang bayar).'))
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**.")
    w()
    w(f'### {s}.12 Modal kerja (K-90..K-96)')
    w(f"- Utang usaha bahan = 0 (pembelian bahan lapis umum nol). Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['pool_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan blok {n2(x['pers'])} + deposit {n2(x['eng_a']['dep'])} + piutang refund {n2(x['eng_a']['piut_ref'])} + kasbon {n2(x['eng_a']['kasbon'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    el = x['eng_l']
    w(f"- Liabilitas operasi lain engine = titipan {n2(el['titip'])} + utang pemasok {n2(el['up'])} + utang biaya {n2(el['ub'])} + uang muka engine {n2(el['um'])} + jamaah {n2(el['jamaah'])} + pungutan {n2(el['pung'])} + poin {n2(el['poin'])} + dompet {n2(el['dompet'])} = {n2(x['lain_l'])}.")
    w(f"- **Liabilitas modal kerja** = utang lain {n2(x['ul'])} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} + engine {n2(x['lain_l'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n2(x['laba_lepas'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) − kenaikan kas dibatasi ({n2(x['kd'])} − {n2(x['kd0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} = **{n0(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: ditarik {n2(x['rv'])}"
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = f"di atas kas minimum dan saldo rekening koran nol: tidak ada penarikan atau pelunasan"
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n0(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**.")
    w()
    w(f'### {s}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + kas dibatasi {n2(x['kd'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + akumulasi OCI {n0(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
    w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
kc = list(csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')))
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in kc}
tb(['Pos', 'Label', 'Januari', 'Februari', 'Maret'], [[p, lab[p]] + [n0(kv[(p, t)]) for t in T] for p in lab])
w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
pr = periksa()
names = []
for t, nm, v in pr:
    if nm not in names: names.append(nm)
d_ = {(t, nm): v for t, nm, v in pr}
tb(['Identitas', 'Januari', 'Februari', 'Maret'], [[nm] + [q(d_[(t, nm)]) for t in T] for nm in names])
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; jumlah akun laba rugi = −laba bersih kumulatif; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('## 8. Bukti syarat skenario (bagian P)')
w()
x1, x2, x3 = R[T[0]], R[T[1]], R[T[2]]
E1 = EN[T[0]]; E2 = EN[T[1]]
mins = lambda key, cs: min(EN[t][c][key] for t in T for c in cs)
bukti = [
 ('1', 'Tiga bulan BP; 6 kanal, 2 peran, 5 komponen, 9 pool berurutan seperti tabel K-32; hari libur 5 / 4 / 5.'),
 ('2', f"Peran dan pelanggan menurut kontrak persis tabel bagian P (isian `L3.OPS67.PERAN_KANAL` dan `PELANGGAN_KONTRAK_KANAL`, periode `*`). Unit dan nilai per unit tidak nol di semua sel. NTB prinsipal: paket tur {tri([EN[t][PT]['ntb'] for t in T])}; ibadah {tri([EN[t][PI]['ntb'] for t in T])}."),
 ('3', 'Komisi tidak nol di keempat kanal agen; insentif volume di tiket pesawat, hotel, korporat; biaya layanan di tiket pesawat dan korporat. Pembatalan di tiga kanal agen (tiket 4%, hotel 5%, korporat 3%) dengan porsi komisi dibalik 50% / 80% / 60%.'),
 ('4', 'Pembatalan paket tur 3%, ibadah 2%.'),
 ('5', f"Poin terbit, ditebus, kedaluwarsa tidak nol di tiket pesawat (agen; saldo awal {n0(O['liab_poin'][TP])}) dan paket tur (prinsipal; saldo awal {n0(O['liab_poin'][PT])})."),
 ('6', f"Promo di tiket pesawat, visa, paket tur (PENGGUNA) dan hotel (MERCHANT). Insentif mitra di hotel dan korporat (MERCHANT) dan paket tur (PENGGUNA). Batas mengikat: visa Februari, imbalan {n2(E2[VD]['imb_k'])} > pendapatan sebelum imbalan {n2(E2[VD]['pend_seb'])}. Hotel: pendapatan sebelum imbalan {tri([EN[t][HT]['pend_seb'] for t in T])} > insentif mitra {tri([EN[t][HT]['mitra'] for t in T])}. Pengurang prinsipal tidak nol: paket tur {tri([EN[t][PT]['pengurang'] for t in T])}."),
 ('7', 'Porsi kredit 70% hanya di korporat berkredit (kanal lain kosong). Hari piutang 30 di korporat. Porsi kena PPN tidak nol di semua kanal (ibadah 50%). Biaya kartu di korporat, tiket pesawat, hotel.'),
 ('8', f"Hari titipan, hari kredit refund, hari utang pemasok tidak nol di keempat kanal agen. Porsi penampung 1 di tiket pesawat dan korporat (keduanya berpembatalan) dan ibadah; kosong di hotel dan visa. Setoran dana titipan terkecil {n0(mins('setor_t', AG))}; setoran utang pemasok korporat {tri([EN[t][KB]['setor_p'] for t in T])}; setoran pungutan {tri([EN[t][TP]['setor_pg'] for t in T])}: semuanya positif, batas nol tidak terpicu."),
 ('9', f"Dana jamaah: saldo awal {n0(O['jamaah'][PI])}, porsi 50%. Januari setoran {n0(E1[PI]['setor_j'])} < kebutuhan {n0(E1[PI]['butuh_j'])} < saldo awal + setoran {n0(E1[PI]['j0'] + E1[PI]['setor_j'])} (juga Februari dan Maret)."),
 ('10', 'Hari bayar sebelum berangkat 20 (paket tur) dan 45 (ibadah). Dompet di tiket pesawat dan hotel. Pungutan 10% dan 15 hari di tiket pesawat.'),
 ('11', f"Blok prinsipal: tarif net 3.000.000 dan 12.000.000 (biaya per unit awal 2.900.000 dan 11.500.000); hari stok 15 dan 30; porsi hangus 2% dan 1%. Pembelian blok terkecil {q(mins('beli', PR), 4)} unit. Unit dipakai paket tur {tri([EN[t][PT]['dipakai'] for t in T], q)}; ibadah {tri([EN[t][PI]['dipakai'] for t in T], q)}. Stok blok pembuka agen 50 / 30 / 10 / 20; porsi hangus 10% (tiket) dan 5% (korporat). Kuota diisi untuk kanal prinsipal (memo)."),
 ('12', f"Deposit paket tur: saldo awal {n0(O['dep'][PT])}, porsi 30%, dibayar Februari 200.000.000. Februari deposit dipakai dibatasi saldo ({n2(E2[PT]['dep_pakai'])} < {n2(E2[PT]['nbeli'] * PORSI_DEP[PT])})."),
 ('13', 'Biaya per unit 5 komponen di paket tur dan 4 di ibadah. Pihak ketiga di visa (agen), ibadah, dan paket tur. Kompensasi di paket tur dan hotel; selisih tarif di tiket pesawat (agen); penipuan di tiket pesawat dan korporat. Hari kasbon 5 dan hari utang biaya 20 / 25 di kedua kanal prinsipal.'),
 ('14', 'Orang LANGSUNG 20, gaji 5.500.000 + 500.000, jam kerja 8, pemandu harian 6, tarif jam 25.000. Jam staf per unit 0,25 / 0,3 / 3 / 1 / 4 / 0,5. Porsi biaya bersama 1.'),
 ('15', 'Enam dasar pool tunai tidak nol. SDM TIDAK_LANGSUNG dan STAF_PABRIK tidak nol; renovasi ruang layanan dan perangkat layanan baru bertujuan PABRIK, sewa kantor layanan PABRIK. Jam sistem per unit 0,02 / 0,03 / 0,10 / 0,05 / 0,20 / 0,04 (rasio terhadap jam staf berbeda-beda). Luas diisi enam kanal. Porsi variabel hanya pool 1, 4, 5.'),
 ('16', 'Tarif sistem reservasi 3.000 di semua bulan; tarif pusat layanan 8.000 Januari dan Februari, kosong Maret.'),
 ('17', f"Faktor serap {tri([CO[t]['_']['fs'] for t in T], lambda v: q(v, 6))}; beban kapasitas menganggur {tri([CO[t]['_']['idle'] for t in T], n2)}."),
 ('18', 'Tidak ada shift.'),
 ('19', 'Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari.'),
 ('20', 'Beban penjualan khusus engine di hotel dan tiket pesawat. Porsi internal kosong. Uang muka lapis umum kosong. Pengiriman (visa) dan komisi dibayar (paket tur, ibadah) diisi.'),
 ('21', f"Input L1.17 kosong. Neraca pembuka seimbang termasuk semua saldo engine; kas dibatasi pembuka = porsi × (titipan − piutang refund + jamaah): tiket {n0(O['kasdib'][TP])}, ibadah {n0(O['kasdib'][PI])}, korporat {n0(O['kasdib'][KB])}."),
 ('22', f"Saldo PPN {tri([x1['ppn_akhir'], x2['ppn_akhir'], x3['ppn_akhir']])}: Februari **lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif; Maret tidak ada setoran. Utang PPh {tri([x1['pph_akhir'], x2['pph_akhir'], x3['pph_akhir']])}. Saldo pajak tangguhan Maret {n0(x3['pt'])} mengurangi jumlah aset."),
]
tb(['Syarat', 'Bukti'], bukti)
w('Pembagi wajib tidak nol (diuji `assert` di `hitung.py`): stok blok awal + pembelian di setiap kanal dan bulan; jam tersedia; jumlah jam layanan, unit terjual, jam sistem, luas; utilisasi normal; NTB dan unit setiap kanal; NTB setiap peran; jumlah unit blok dipakai; laba kotor setiap kanal.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
