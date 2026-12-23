# Membangkitkan KUNCI.md OPS-64 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops64/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def kosong(d, key, f=n0): return f(d[key]) if key in d else 'kosong'
def bul(d, bb, f=n0): return ', '.join(f'{NB[t]} {f(v)}' for (b_, t), v in d.items() if b_ == bb) or '-'

w('# KUNCI OPS-64: skenario rekaan induk usaha (holding) dengan investasi pada investee (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-64, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Lembar boleh pecahan (K-01).')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah induk usaha rekaan tidak berproduksi. Ia memungut **jasa manajemen** dari entitas anak (2,5% dari pendapatan entitas anak, kena PPN penuh) dan **jasa pendukung** dari pihak berelasi lain (5% dari biaya mereka, 60% kena PPN). Portofolionya tujuh investee: dua entitas anak (metode biaya), satu asosiasi dan satu ventura bersama (metode ekuitas), satu saham tercatat nilai wajar melalui laba rugi, satu saham tercatat nilai wajar melalui OCI, dan satu obligasi tercatat nilai wajar melalui OCI. Ia juga meminjamkan dana ke entitas anak (dua perjanjian) dan menampung titipan kas entitas anak.')
w()
w('Januari: membeli tambahan saham asosiasi (yang bulan itu juga mengumumkan dividen) dan saham NW-LR, sekaligus menjual sebagian saham NW-LR di bursa; entitas anak jasa mengumumkan dividen yang baru dibayar 45 hari kemudian; pinjaman investasi anak dicicil; titipan kas masuk. Februari: menyetor tambahan modal ke entitas anak operasi (dividen entitas anak itu diumumkan di bulan yang sama), membeli saham NW-OCI, menjual seperempat ventura bersama di luar bursa dengan laba, mencairkan pinjaman modal kerja ke anak dan kredit investasi bank; kas turun ke bawah kas minimum sehingga rekening koran ditarik; bonus dibayar. Maret: asosiasi rugi dan diuji penurunan nilai, sepertiga lebih saham NW-OCI dijual di bursa, kendaraan pemasaran dilepas, THR dan dividen dibayar, rekening koran dilunasi.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Porsi penjualan internal, upah harian, ongkos kirim per unit, dan jumlah orang khusus kosong (K-17, K-40, K-52).')
w()
w('### Kanal jasa (K-12, K-16, K-41, K-80, K-90)')
tb(['Kanal', 'Dasar jasa Jan / Feb / Mar', 'Persen jasa', 'Porsi kena PPN', 'Hari piutang', 'Cadangan kerugian', 'Komisi', 'Listing per bulan', 'Uang muka pelanggan Jan / Feb / Mar (awal)'],
   [[c, tri(DASAR_FEE[c]), pc(PERSEN_FEE[c]), pc(PKENA[c]), DSO[c], pc(CKPN_PCT.get(c, 0)), pc(KOMISI_PCT.get(c, 0)),
     n0(LISTING.get(c, 0)), tri(UM_PELANGGAN.get(c, [0, 0, 0])) + f" ({n0(O['um_pelanggan'][c])})"] for c in C])
w(f'Biaya jasa pendukung investasi (penilai, konsultan, kustodian) dasar Rp {n0(PENDUKUNG_DASAR)} per bulan pada harga Des 2026, diindeks inflasi (K-18).')
w()
w('### Investee (K-10, K-20..K-31)')
tb(['Investee', 'Metode', 'Lembar beredar', 'Lembar 31 Des', 'Penyertaan 31 Des', 'Nilai wajar 31 Des', 'Per lembar', 'Piutang dividen 31 Des'],
   [[bb, MET[bb], n0(BEREDAR[bb]), n0(LEMBAR0[bb]), n0(PNY0[bb]), n0(NW0[bb]), n0(F(PNY0[bb] + NW0[bb], LEMBAR0[bb])), n0(PIUT0[bb])] for bb in B])
tb(['Investee', 'Anggaran (bulan)', 'Harga beli', 'Biaya transaksi', 'Lembar dilepas', 'Harga jual', 'Porsi bursa', 'Laba investee Jan / Feb / Mar', 'Rasio pembayaran', 'Hari tanggal hak ke kas', 'Harga pasar Jan / Feb / Mar', 'Kupon', 'Jumlah terpulihkan'],
   [[bb, bul(ANGGARAN, bb), bul(HARGA_BELI, bb), pc(TRANS_PCT[bb]) if bb in TRANS_PCT else 'kosong', bul(LEMBAR_JUAL, bb),
     bul(HARGA_JUAL, bb), pc(PORSI_BURSA[bb]) if bb in PORSI_BURSA else 'kosong', tri(LABA_INV[bb]) if bb in LABA_INV else 'kosong',
     bul(PAYOUT, bb, pc), HARI_KAS.get(bb, 'kosong'), tri(HARGA_AKHIR[bb]) if bb in HARGA_AKHIR else 'kosong',
     pc(KUPON[bb]) if bb in KUPON else 'kosong', bul(TERPULIHKAN, bb)] for bb in B])
w('Bulan dan sel yang tidak disebut kosong (bukan nol). Harga beli hanya diisi di bulan akuisisi.')
w()
w('### Pinjaman ke entitas anak (K-32) dan titipan (K-33)')
tb(['Pinjaman', 'Pokok 31 Des', 'Cadangan 31 Des', 'Pokok × tingkat', 'Pencairan', 'Pelunasan', 'Acuan', 'Margin', 'Suku efektif', 'Tingkat kerugian kredit'],
   [[qq, n0(POKOK0[qq]), n0(CKPN0_Q[qq]), n0(POKOK0[qq] * CKPN_Q_PCT[qq]), ', '.join(f'{NB[t]} {n0(v)}' for (a_, t), v in CAIR_Q.items() if a_ == qq) or '-',
     ', '.join(f'{NB[t]} {n0(v)}' for (a_, t), v in LUNAS_Q.items() if a_ == qq) or '-', pc(ACUAN[qq]), pc(MARGIN[qq]),
     pc(ACUAN[qq] + MARGIN[qq]), pc(CKPN_Q_PCT[qq])] for qq in Q])
w(f'Titipan kas entitas anak: saldo 31 Des Rp {n0(TITIPAN0)}; diterima Januari Rp {n0(TITIPAN_TERIMA["2027-01"])}; dikembalikan Februari Rp {n0(TITIPAN_KEMBALI["2027-02"])} dan Maret Rp {n0(TITIPAN_KEMBALI["2027-03"])}.')
w()
w(f'PPh final: tarif bunga obligasi {pc(TARIF_FINAL_BUNGA)}, tarif penjualan saham di bursa {pc(TARIF_FINAL_SAHAM)}. **Saldo PPh final pembuka Rp {n0(SALDO_PPHF0)} (dibayar di muka) dan saldonya tetap sepanjang horizon** karena PPh final disetor sebesar bebannya setiap bulan (K-34, K-86); saldo negatif itu masuk aset modal kerja (K-95). Porsi pendapatan investasi sebagai usaha pokok: {tri(POSISI, pc)}. Porsi biaya bersama engine 100%.')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}. Saldo awal utang THR = orang × (pokok + tunjangan) × faktor × 9/12 dan utang bonus × 10/12, dibulatkan ke rupiah.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Hari akrual {HAKR}; hari utang bahan {DPO_B} (tidak berpengaruh, K-91; utang usaha pembuka Rp {n0(O["utang_bahan"])} lunas Januari); hari utang lain {DPO_L}. Uang muka pemasok akhir bulan {tri(UM_PEMASOK)} (awal {n0(O["um_pemasok"])}).')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])} masa manfaat {MASA_MANFAAT} bulan. Provisi awal Rp {n0(O["provisi"])}: beban {tri([PROVISI_BEBAN.get(t, 0) for t in T])}; pemakaian Februari Rp {n0(PROVISI_PAKAI["2027-02"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"]["kredit investasi"])}, bunga {pc(BUNGA["kredit investasi"])}, pencairan Februari Rp {n0(CAIR["2027-02"])}, angsuran {tri([ANGSURAN[t] for t in T])}. Rekening koran: saldo awal Rp {n0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Dividen dibayar Maret Rp {n0(DIVIDEN["2027-03"])}; tidak ada setoran modal.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal input Rp {n0(KOREKSI)} per bulan; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 Rp {n0(PPH25)} per bulan; pelunasan PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga bank Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
rows = [['Kas', n0(O['kas'])]] + [[f'Piutang usaha {c}', n0(O['piutang'][c])] for c in C] + [[f'Cadangan kerugian {c}', n0(-O['ckpn'][c])] for c in C]
rows += [['Uang muka pemasok', n0(O['um_pemasok'])], ['Biaya dibayar di muka', n0(O['prepaid'])], ['PPh final dibayar di muka', n0(-O['pphf'])],
         ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Pajak tangguhan neto', n0(O['pt'])],
         ['Penyertaan (BIAYA dan EKUITAS)', n0(sum(PNY0.values()))], ['Investasi nilai wajar', n0(sum(NW0.values()))],
         ['Pinjaman ke entitas anak − cadangan', f"{n0(sum(POKOK0.values()))} − {n0(sum(CKPN0_Q.values()))}"], ['Piutang dividen', n0(sum(PIUT0.values()))],
         ['**Jumlah aset**', n0(OPEN['aset'])],
         ['Utang usaha', n0(O['utang_bahan'])], ['Utang lain-lain', n0(O['utang_lain'])], ['Uang muka pelanggan', n0(sum(O['um_pelanggan'].values()))],
         ['Akrual', n0(O['akrual'])], ['Utang THR', n0(sum(O['thr'].values()))], ['Utang gaji', n0(sum(O['gaji'].values()))],
         ['Utang BPJS', n0(sum(O['bpjs'].values()))], ['Utang bonus', n0(sum(O['bonus'].values()))], ['Liabilitas imbalan kerja', n0(O['imbalan'])],
         ['Utang PPh badan', n0(O['pph'])], ['Saldo PPN (kurang bayar)', n0(O['ppn'])], ['Provisi', n0(O['provisi'])], ['Titipan kas entitas anak', n0(TITIPAN0)],
         ['Kredit investasi', n0(O['pinjaman']['kredit investasi'])], ['Rekening koran', n0(O['pinjaman']['rekening koran'])],
         ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}; saldo investasi pembuka {n0(OPEN["inv"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()

for i, t in enumerate(T):
    s = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; e = EN[t]
    w(f'## {s}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s}.1 Jasa manajemen dan pendukung (K-12, K-16, K-18)')
    w('- ' + '; '.join(f"{c}: {n0(DASAR_FEE[c][i])} × {pc(PERSEN_FEE[c])} = {n2(x['js'][c])}" for c in C) + f". **Pendapatan bersih = {n2(x['pend'])}**.")
    w(f"- Biaya jasa pendukung = {n0(PENDUKUNG_DASAR)} × {q(I, 9)} = {n2(e['pendukung'])}.")
    w()
    w(f'### {s}.2 Lembar, akuisisi, pelepasan (K-20..K-22)')
    tb(['Investee', 'Lembar awal', 'Lembar dibeli = anggaran ÷ harga', 'Harga akuisisi', 'Biaya transaksi = anggaran × %', 'Dikapitalisasi (kas akuisisi)', 'Beban transaksi NW_LR', 'Lembar dilepas', 'Porsi dilepas = dilepas ÷ awal', 'Lembar akhir', 'Persentase = akhir ÷ beredar'],
       [[bb, n0(d['lem0']), (f"{n0(d['ang'])} ÷ {n0(d['hb'])} = {n0(d['lbeli'])}" if d['hb'] else '0'), n0(d['akuis']),
         (f"{n0(d['ang'])} × {pc(TRANS_PCT[bb])} = {n0(d['trans'])}" if d['ang'] else '0'), n0(d['kap']), n0(d['btrans']), n0(d['lj']),
         (f"{n0(d['lj'])} ÷ {n0(d['lem0'])} = {q(d['porsi'])}" if d['lj'] else '0'), n0(d['lem']),
         f"{n0(d['lem'])} ÷ {n0(BEREDAR[bb])} = {q(d['persen'])}"] for bb in B for d in [IV[t][bb]]])
    w(f'### {s}.3 Dividen, piutang dividen, bagian laba (K-24..K-27)')
    tb(['Investee', 'Dividen per lembar = laba × rasio ÷ beredar', 'Dividen = per lembar × lembar awal', 'Pendapatan / pengurang nilai', 'Piutang akhir = min(awal + dividen; dividen × hari ÷ hari kalender)', 'Kas dividen = awal + dividen − akhir', 'Bagian laba = laba × persentase'],
       [[bb, (f"{n0(d['laba'])} × {pc(d['po'])} ÷ {n0(BEREDAR[bb])} = {q(d['dps'])}" if d['po'] else '0'),
         (f"{q(d['dps'])} × {n0(d['lem0'])} = {n2(d['div'])}" if d['div'] else '0'),
         ('pendapatan' if d['div_pdpt'] else ('pengurang nilai' if d['div_pot'] else '-')),
         f"min({n2(d['piut0'])} + {n2(d['div'])}; {n2(d['div'])} × {d['hk']} ÷ {D} = {n2(d['piut_b'])}) = {n2(d['piut'])}",
         f"{n2(d['piut0'])} + {n2(d['div'])} − {n2(d['piut'])} = {n2(d['kas_div'])}",
         (f"{n0(d['laba'])} × {q(d['persen'])} = {n2(d['bagian'])}" if MET[bb] == 'EKUITAS' else '-')] for bb in B for d in [IV[t][bb]]])
    w(f'### {s}.4 Nilai tercatat penyertaan dan penurunan nilai (K-22, K-30, K-31)')
    tb(['Investee', 'Nilai awal', '+ kapitalisasi', '− nilai dilepas = awal × porsi', '+ bagian laba', '− dividen EKUITAS', '= sebelum penurunan', 'Terpulihkan', 'Penurunan = max(0; sebelum − terpulihkan)', 'Nilai akhir', 'Hasil pelepasan', 'Laba (rugi) pelepasan'],
       [[bb, n2(d['pny0']), n0(d['kap']), n2(d['dilepas']), n2(d['bagian']), n2(d['div_pot']), n2(d['sebelum']),
         n0(d['tp']) if d['tp'] is not None else 'kosong', n2(d['penurunan']), n2(d['pny']),
         (f"{n0(d['lj'])} × {n0(d['hj'])} = {n0(d['hasil'])}" if d['lj'] else '0'),
         (f"{n0(d['hasil'])} − {n2(d['dilepas'])} = {n2(d['laba_lepas'])}" if d['lj'] else '0')]
        for bb in B if MET[bb] in ('BIAYA', 'EKUITAS') for d in [IV[t][bb]]])
    w(f'### {s}.5 Nilai wajar, bunga obligasi (K-22, K-28, K-29)')
    tb(['Investee', 'Nilai awal', '+ kapitalisasi', '− nilai dilepas', 'Nilai akhir = lembar × harga pasar', 'Perubahan nilai wajar', 'Hasil pelepasan', 'Laba pelepasan ke LR', 'OCI = perubahan + hasil − dilepas', 'Bunga = nilai awal × kupon ÷ 12'],
       [[bb, n2(d['nw0']), n0(d['kap']), n2(d['dilepas']), f"{n0(d['lem'])} × {n0(HARGA_AKHIR[bb][i])} = {n0(d['nw'])}",
         f"{n0(d['nw'])} − ({n2(d['nw0'])} + {n0(d['kap'])} − {n2(d['dilepas'])}) = {n2(d['ubah'])}",
         (f"{n0(d['lj'])} × {n0(d['hj'])} = {n0(d['hasil'])}" if d['lj'] else '0'), n2(d['laba_lepas']),
         (n2(d['oci_nw']) if MET[bb] == 'NW_OCI' else '-'),
         (f"{n2(d['nw0'])} × {pc(KUPON[bb])} ÷ 12 = {n2(d['bunga'])}" if bb in KUPON else '0')]
        for bb in B if MET[bb] in ('NW_LR', 'NW_OCI') for d in [IV[t][bb]]])
    w(f'### {s}.6 Pinjaman ke entitas anak dan titipan (K-32, K-33)')
    tb(['Pinjaman', 'Pokok awal', 'Pencairan', 'Pelunasan', 'Pokok akhir', 'Bunga = pokok awal × suku ÷ 12', 'Cadangan akhir = pokok akhir × tingkat', 'Beban kerugian kredit = akhir − awal'],
       [[qq, n0(p['pk0']), n0(p['cair']), n0(p['lunas']), n0(p['pk']), f"{n0(p['pk0'])} × {pc(p['suku'])} ÷ 12 = {n2(p['bunga'])}",
         f"{n0(p['pk'])} × {pc(CKPN_Q_PCT[qq])} = {n2(p['ck'])}", f"{n2(p['ck'])} − {n2(p['ck0'])} = {n2(p['beban'])}"] for qq in Q for p in [PJ[t][qq]]])
    w(f"Titipan kas = {n0(TT[t]['s0'])} + {n0(TT[t]['terima'])} − {n0(TT[t]['kembali'])} = {n0(TT[t]['s'])}.")
    w()
    w(f'### {s}.7 Rekap engine (K-34..K-38)')
    w(f"- Pendapatan dividen {n2(e['div_pdpt'])} + bagian laba {n2(e['bagian'])} + nilai wajar NW_LR {n2(e['ubah_lr'])} + laba pelepasan {n2(e['laba_lepas'])} + bunga pinjaman anak {n2(e['bunga_anak'])} + bunga obligasi {n2(e['bunga_surat'])} − penurunan nilai {n2(e['penurunan'])} − kerugian kredit {n2(e['beban_ckpn'])} − biaya transaksi NW_LR {n2(e['btrans'])} − jasa pendukung {n2(e['pendukung'])} = **pendapatan investasi neto {n2(e['pdpt_inv'])}**.")
    w(f"- Porsi usaha pokok {pc(e['posisi'])}: di atas laba usaha {n2(e['inv_atas'])}; di bawah beban keuangan {n2(e['inv_bawah'])}.")
    w(f"- Kas diterima dari investasi = kas dividen {n2(e['kas_div'])} + bunga anak {n2(e['bunga_anak'])} + bunga obligasi {n2(e['bunga_surat'])} − biaya transaksi NW_LR {n2(e['btrans'])} − pendukung {n2(e['pendukung'])} = {n2(e['kas_terima'])}; bagian nonkas = {n2(e['pdpt_inv'] - e['kas_terima'])}.")
    w(f"- Arus kas investasi engine = hasil pelepasan {n0(e['hasil'])} − kas akuisisi dikapitalisasi {n0(e['kap'])} − pencairan pinjaman anak {n0(e['cair'])} + pelunasan {n0(e['lunas'])} = {n0(e['arus_inv'])}.")
    w(f"- PPh final = bunga obligasi {n2(e['bunga_surat'])} × {pc(TARIF_FINAL_BUNGA)} + hasil melalui bursa {n0(e['bursa'])} × {pc(TARIF_FINAL_SAHAM)} = {n2(e['pphf'])}; disetor tunai bulan ini; saldo PPh final tetap {n0(x['pphf_akhir'])}.")
    w(f"- Koreksi fiskal investasi = penurunan nilai {n2(e['penurunan'])} + kerugian kredit {n2(e['beban_ckpn'])} − dividen {n2(e['div_pdpt'])} − bagian laba {n2(e['bagian'])} − nilai wajar NW_LR {n2(e['ubah_lr'])} − bunga obligasi {n2(e['bunga_surat'])} − laba pelepasan × porsi bursa {n2(e['koreksi_lepas'])} = {n2(e['koreksi'])}.")
    w(f"- OCI investasi = {n2(e['oci_nw'])}. Saldo investasi = penyertaan {n2(e['pny'])} + nilai wajar {n2(e['nw'])} + pokok {n0(e['pokok'])} − cadangan {n2(e['ckpn'])} + piutang dividen {n2(e['piut'])} = **{n2(e['inv_total'])}**.")
    w()
    w(f'### {s}.8 SDM per kelompok (K-50..K-58)')
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = gaji × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w(f'### {s}.9 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan = (harga − nilai sisa) ÷ umur', 'Dilepas (harga / akumulasi)', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['lepas_h'])} / {n2(d['lepas_ak'])}" if d['lepas_h'] else '-'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs, 9)})^−{SEWA_MASA}) ÷ {q(rs, 9)} × (1 + {q(rs, 9)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}. Porsi pokok {n2(ls['pokok'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs, 9)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok = {n0(SEWA_BAYAR)} − {n2(ls['bunga'])} = {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PP[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; amortisasi pembayaran baru = {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}.")
    w()
    w(f'### {s}.10 Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)')
    w(f"- **Beban pokok penjualan** (K-37) = 1 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK {n2(x['sdm_pabrik'])} + penyusutan register PABRIK {n2(x['peny_pabrik_reg'])} + penyusutan hak guna PABRIK {n2(x['peny_pabrik_rou'])}) = **{n2(x['hpp'])}**.")
    w(f"- Pengiriman 0 (K-40); komisi = " + ' + '.join(f"{n2(x['js'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}. Cadangan kerugian piutang akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}** (pendapatan investasi neto tidak di pos ini).")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} + investasi bagian usaha {n2(e['inv_atas'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} + investasi di bawah beban keuangan {n2(e['inv_bawah'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif {n2(x['lsp_ytd'])} + koreksi input kumulatif {n0(x['kor_ytd'])} + koreksi investasi kumulatif {n2(x['kinv_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}. PPh final {n2(x['pphf'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} − {n2(x['pphf'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain = pengukuran kembali {n0(x['oci_uk'])} + nilai wajar investasi {n2(e['oci_nw'])} = {n2(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"{n2(x['js'][c])} × {pc(PKENA[c])}" for c in C) + f") × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + pengiriman 0 + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} = {n2(x['dasar_lain'])}. PPN masukan = ({n2(x['dasar_lain'])} + capex {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}.")
    w(f"- Setoran = kurang bayar bulan lalu {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**.")
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif).' if x['pph_akhir'] < 0 else '.'))
    w()
    w(f'### {s}.12 Modal kerja (K-90..K-96)')
    w('- Piutang: ' + '; '.join(f"{c} {n2(x['js'][c])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f"; jumlah {n2(sum(x['piut'].values()))}; cadangan {n2(sum(x['ckpn'].values()))}.")
    w(f"- Utang usaha bahan = 0 (awal {n0(x['ub0'])}). Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = {n2(x['ga_tot'])} × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} + PPh final dibayar di muka {n0(pos_(-x['pphf_akhir']))} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n0(x['ub'])} + utang lain {n2(x['ul'])} + uang muka pelanggan {n0(sum(x['ump'].values()))} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} + titipan {n0(x['tit'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + pajak tangguhan {n0(x['b_pt'])} − laba pelepasan register {n2(x['laba_lepas'])} − nonkas investasi {n2(x['nonkas_inv'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan register {n0(x['hasil'])} − capex {n0(x['capex'])} + arus investasi engine {n0(e['arus_inv'])} = **{n0(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: kekurangan {n2(KAS_MIN - x['kas_pre'])}, sisa plafon {n0(PLAFON)} − {n2(x['rk0'])} = {n2(x['sisa_plafon'])}; ditarik {n2(x['rv'])}"
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = 'tidak ada penarikan atau pelunasan'
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n0(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**. Uji kas metode langsung: penerimaan {n2(x['masuk'])} − pengeluaran {n2(x['keluar'])} memberi kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + pajak tangguhan {n0(x['pt'])} + saldo investasi {n2(e['inv_total'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas modal kerja {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + akumulasi OCI {n2(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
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
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh. Engine ini tidak punya pool, jadi uji "pool habis teralokasi" tidak berlaku.')
w()
w('## 8. Bukti syarat skenario (bagian P)')
w()
x1, x2, x3 = R[T[0]], R[T[1]], R[T[2]]
iv = lambda t, bb: IV[t][bb]
bukti = [
 ('1', f"Tiga bulan BP; 7 investee, 2 pinjaman, 2 kanal; hari libur {tri([LIBUR[t] for t in T])}."),
 ('2', f"Semua investee berlembar dan bernilai pembuka > 0. Per lembar pembuka lawan harga beli/jual: entitas anak operasi 1.500 lawan beli 2.000; asosiasi 2.500 lawan beli 3.000; ventura bersama 1.500 (awal Februari 1.550) lawan jual 1.800; NW-LR 5.000 lawan beli 5.200 dan jual 5.300; NW-OCI 3.000 lawan beli 3.100 (awal Maret 3.150 lawan jual 3.250). Piutang dividen pembuka 300 juta di entitas anak operasi, nol di yang lain."),
 ('3', f"Dasar jasa berubah tiap bulan di kedua kanal; persen 2,5% dan 5%; porsi kena PPN 100% dan 60%; hari piutang 30 dan 20."),
 ('4', f"Jasa pendukung {tri([EN[t]['pendukung'] for t in T], n2)}; inflasi tiga bulan tidak nol; kenaikan upah 5% Januari."),
 ('5', f"Akuisisi: asosiasi (EKUITAS) dan NW-LR Januari; entitas anak operasi (BIAYA) dan NW-OCI Februari; semuanya dengan anggaran, harga beli, dan persen biaya transaksi. Biaya transaksi NW-LR {n0(iv(T[0], SLR)['trans'])} (Januari) dan NW-OCI {n0(iv(T[1], SOCI)['trans'])} (Februari) berbeda. Harga beli kosong di bulan lain."),
 ('6', f"Pelepasan sebagian: NW-LR Januari porsi {q(iv(T[0], SLR)['porsi'])} melalui bursa (bulan yang sama dengan akuisisinya); ventura bersama (EKUITAS) Februari porsi {q(iv(T[1], VB)['porsi'])} di luar bursa, laba {n0(iv(T[1], VB)['laba_lepas'])}; NW-OCI Maret porsi {q(iv(T[2], SOCI)['porsi'])} melalui bursa."),
 ('7', "Dividen: entitas anak operasi Februari (bulan akuisisi), entitas anak jasa Januari dan Maret, asosiasi Januari (bulan akuisisi), ventura bersama Maret, NW-LR Maret, NW-OCI saham Februari (bulan akuisisi). Rasio di antara 0 dan 1. Obligasi tanpa laba dan rasio. Laba negatif hanya asosiasi Maret, saat rasionya kosong."),
 ('8', f"Hari ke kas 10, 15, 20, 12, 7 (< hari kalender) dan 45 (> hari kalender) di entitas anak jasa: Januari piutang bulan lalu nol, butir (a) mengikat, kas dividen nol, piutang {n0(iv(T[0], EAJ)['piut'])}; Maret juga. Entitas anak operasi Januari berpiutang 300 juta tanpa dividen: seluruhnya diterima."),
 ('9', f"Laba investee kedua EKUITAS tidak nol tiap bulan; asosiasi Maret rugi (bagian rugi {n0(iv(T[2], ASO)['bagian'])}). Lembar beredar berbeda di ketujuh investee."),
 ('10', "Harga pasar NW-LR 5.400 / 5.100 / 5.250, NW-OCI 2.950 / 3.150 / 3.050, obligasi 1.015 / 1.005 / 1.012 (naik dan turun). Kupon obligasi 8%; saham kosong. Harga pasar kosong untuk BIAYA dan EKUITAS."),
 ('11', f"Asosiasi Maret: sebelum penurunan {n0(iv(T[2], ASO)['sebelum'])} (berbeda dari akhir Februari {n0(iv(T[1], ASO)['pny'])} karena bagian rugi), terpulihkan 8.300.000.000, penurunan {n0(iv(T[2], ASO)['penurunan'])}. Entitas anak operasi Februari: terpulihkan 20.000.000.000 di atas sebelum penurunan {n0(iv(T[1], EAO)['sebelum'])}, penurunan nol. Lain kosong."),
 ('12', "Pokok awal 3 miliar dan 6 miliar; pencairan pinjaman modal kerja Februari 1 miliar; pelunasan pinjaman investasi Januari dan Maret 500 juta; acuan 6%, margin 3% dan 4%; tingkat kerugian 2% dan 1,5%; cadangan awal pinjaman modal kerja 50 juta ≠ 3 miliar × 2% = 60 juta."),
 ('13', "Titipan: saldo awal 400 juta, diterima Januari 250 juta, dikembalikan Februari 300 juta dan Maret 100 juta."),
 ('14', f"Tarif final bunga 10%, saham 0,1%. Saldo PPh final pembuka {n0(SALDO_PPHF0)} (dibayar di muka) **tetap** {tri([R[t]['pphf_akhir'] for t in T])}."),
 ('15', f"Tarif PPh 22%; penghasilan kena pajak tahun berjalan {tri([R[t]['pkp'] for t in T], n2)} (positif tiap bulan)."),
 ('16', "Porsi usaha pokok 100% (Januari), 60% (Februari), 75% (Maret)."),
 ('17', "Orang di lima kelompok 6 / 2 / 3 / 2 / 5. Aset register dan sewa bertujuan PABRIK, dua aset UMUM, satu JUAL. Porsi biaya bersama 1. Upah harian, ongkos kirim per unit, porsi internal kosong."),
 ('18', "Input L1.17 kosong. Neraca pembuka seimbang (bagian 2)."),
 ('19', "Lembar dilepas, pelunasan, dan pengembalian titipan tidak melebihi saldo (diuji `assert`)."),
 ('20', f"Saldo PPN {tri([R[t]['ppn_akhir'] for t in T])} dan utang PPh {tri([R[t]['pph_akhir'] for t in T])}: tidak ada yang lebih bayar di skenario ini."),
]
tb(['Syarat', 'Bukti'], bukti)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
