# Membangkitkan KUNCI.md OPS-54 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops54/hitung.py').read().split("if __name__ == '__main__':")[0])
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
def plus(terms, f=n0):
    terms = list(terms)
    return ' + '.join(f(t_) for t_ in terms) if terms else '0'
SH = {SK: 'SK', IT: 'IT', PT: 'PT', SS: 'SS'}

w('# KUNCI OPS-54: skenario rekaan jasa inspeksi, survei, pengujian, dan sertifikasi (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-54, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Orang, hari-inspektur, dan jam boleh pecahan (K-01). Singkatan lini jasa di tabel: SK = survei kargo, IT = inspeksi teknis dan riksa uji keselamatan kerja, PT = pengujian tanpa rusak, SS = sertifikasi sistem.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah perusahaan jasa inspeksi rekaan menjual hari-inspektur di empat lini jasa: **survei kargo** (tugas di pelabuhan atau gudang, sering menunggu; jam tunggu ditagih), **inspeksi teknis dan riksa uji keselamatan kerja** (penugasan satu hari, laporan tebal), **pengujian tanpa rusak** (memakai alat ultrasonik, kalibrator, bahan habis pakai, dan subkontraktor radiografi), dan **sertifikasi sistem** (audit beberapa hari, tanpa alat). Pelanggan masuk lewat dua jenis penugasan: **kontrak kerangka** (pelanggan besar, membayar uang muka kontrak, hari piutang 45) dan **penugasan sekali jalan** (sebagian pelanggan tidak kena PPN, ada komisi perantara, biaya tender, dan pengiriman laporan).')
w()
w('Tenaga langsung 60 orang (60% inspektur lapangan, 40% penyusun laporan dan reviewer) ditambah 2 pekerja harian pengganti inspektur. Sebagian biaya staf tidak langsung dan penyelia dikapitalisasi sebagai aset pengembangan (metode inspeksi baru). Januari: kenaikan upah 6% berlaku, pelanggan kontrak kerangka membayar uang muka besar sehingga seluruh pendapatan kontrak kerangka Januari diakui dari uang muka dan dasar tagihan tinggal penurunan aset kontrak; kas berlebih melunasi rekening koran; peralatan laboratorium baru mulai dibangun. Februari: bulan pendek, utilisasi inspektur di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; sisa uang muka habis diakui; peralatan laboratorium siap pakai, sewa gedung laboratorium dimulai, bonus dibayar, pemegang saham menyetor modal. Maret: uang muka kecil diterima dan habis diakui bulan itu, THR dan dividen dibayar, kendaraan pemasaran lama dilepas, tarif utilitas operasi tidak diisi, dan saldo pajak tangguhan menjadi liabilitas (negatif).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 (porsi internal, harga USD) kosong.')
w()
w('### Peran (K-10)')
tb(['Peran', 'Porsi orang LANGSUNG', 'Pekerja harian', 'Jam kerja per hari', 'Hari tidak hadir per orang', 'Jam lembur terencana'],
   [[r, pc(PORSI_PERAN[r]), HARIAN_R.get(r, 0), JAM_SHIFT[r], ABSEN[r], LEMBUR_JAM[r]] for r in RR])
w('### Peralatan uji (K-11)')
tb(['Peralatan', 'Unit', 'Jam operasi per unit per hari', 'Porsi waktu henti'], [[s, UNIT_ALAT[s], JAM_OP_ALAT[s], pc(HENTI[s])] for s in S])
w('### Lini jasa (K-12, K-15, K-20, K-22, K-26, K-27, K-29)')
tb(['Lini', 'Hari-inspektur per penugasan', 'Jam tunggu tertagih per hari', 'Jam revisi per laporan', 'Porsi hari perjalanan', 'Porsi tunggu tidak tertagih', 'Porsi mutu', 'Satuan dinas per hari', 'Biaya dinas per satuan', 'Porsi dinas ditagihkan', 'Subkon per hari', 'Biaya langsung lain', 'Luas m²'],
   [[p, HPP_[p], q(JAM_TUNGGU_TAGIH.get(p, 0)), JAM_REVISI.get(p, 0), pc(PORSI_JALAN.get(p, 0)), pc(TUNGGU_TT.get(p, 0)), pc(QC.get(p, 0)),
     q(DINAS_PER_HARI.get(p, 0)), n0(BIAYA_DINAS_HARI.get(p, 0)), pc(DINAS_TAGIH.get(p, 0)), n0(SUBKON_UNIT.get(p, 0)),
     ', '.join(f'{NB[t]} {n0(v)}' for (pp, t), v in BIAYA_LAIN.items() if pp == p) or '0', LUAS[p]] for p in P])
w('### Jam per lini × peran (K-20) dan jam alat per hari-inspektur (K-22)')
tb(['Lini', 'Peran', 'Jam lapangan per hari-inspektur', 'Jam penyusunan per penugasan', 'Jam review per penugasan'],
   [[SH[p], r, JAM_LAP.get((p, r), 0), JAM_SUS.get((p, r), 0), JAM_REV.get((p, r), 0)] for p in P for r in RR])
tb(['Lini'] + S + ['Bahan per hari-inspektur'], [[SH[p]] + [q(HARI_ALAT.get((p, s), 0)) for s in S] + [q(BAHAN_HARI.get((p, BH), 0))] for p in P])
w('### Penugasan, tarif, potongan (K-12..K-14)')
tb(['Lini', 'Jenis penugasan', 'Penugasan diterima Jan / Feb / Mar', 'Ditolak', 'Tanpa tagihan (hari-inspektur)', 'Tarif per hari-inspektur', 'Tarif tunggu per jam', 'Diskon kontrak', 'Potongan keterlambatan'],
   [[SH[p], c, tri(PENUGASAN[(p, c)]), tri(TOLAK.get((p, c), [0, 0, 0])), tri(VTT.get((p, c), [0, 0, 0])), n0(TARIF_HARI[(p, c)]),
     n0(TARIF_TUNGGU.get((p, c), 0)), pc(DISKON.get((p, c), 0)), pc(SLA.get((p, c), 0))] for p in P for c in C])
w('### Jenis penugasan (K-18, K-19, lapis umum)')
tb(['Jenis', 'Hari belum ditagih', 'Uang muka kontrak diterima Jan / Feb / Mar', 'Aset kontrak awal', 'Liabilitas kontrak awal', 'Hari piutang', 'Cadangan', 'Porsi kena PPN', 'Komisi', 'Kirim per hari-inspektur', 'Listing per bulan', 'Beban penjualan khusus'],
   [[c, HARI_BELUM_TAGIH[c], tri(UM_KONTRAK.get(c, [0, 0, 0])), n0(O['aset_kontrak'][c]), n0(O['liab_kontrak'][c]), DSO[c], pc(CKPN_PCT.get(c, 0)),
     pc(PKENA[c]), pc(KOMISI_PCT.get(c, 0)), n0(KIRIM_UNIT.get(c, 0)), n0(LISTING.get(c, 0)), tri(BEBAN_JUAL_LAIN.get(c, [0, 0, 0]))] for c in C])
w(f'Bahan `{BH}`: selisih pemakaian {pc(SELISIH[BH])}, hari stok {DIO[BH]}, harga beli {tri(HARGA_LOKAL[BH])} (tidak diindeks), stok awal {O["stok"][BH]} satuan × {n0(O["hrg"][BH])} = {n0(O["pers"][BH])}. Hari uang muka dinas {HARI_UM_DINAS} (saldo awal {n0(O["um_dinas"])}). Sisa masa amortisasi saldo pembuka aset pengembangan kosong. Porsi dikapitalisasi {tri(PORSI_KAPITAL, pc)}, masa amortisasi {MASA_AMORT} bulan, saldo awal aset pengembangan {n0(O["pengembangan"])} (tidak diamortisasi).')
w()
w('### Pool biaya layanan (K-29..K-31)')
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif Jan / Feb / Mar', 'Basis tarif', 'Porsi variabel', 'Basis alokasi'],
   [[jj + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g]) if g in POOL_TARIF else '-',
     ('jam ' + TARIF_BASIS[g]) if g in TARIF_BASIS else '-', pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong',
     {'orang': 'jam orang', 'alat': 'jam alat', 'unit': 'unit dikerjakan', 'luas': 'luas area'}[POOL_BASIS[g]]] for jj, g in enumerate(G)])
w(f'Tarif utilitas operasi dikosongkan di Maret. Utilisasi kapasitas normal {pc(KAPN)}. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp {n0(TARIF_JAM)} (harga Des 2026).')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}. Saldo awal utang THR = orang × (gaji pokok + tunjangan) × faktor × 9/12; utang bonus = × faktor × 10/12.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}. Hari akrual {HAKR}; hari utang bahan {DPO_B}; hari utang lain {DPO_L}. Uang muka pemasok akhir bulan {tri(UM_PEMASOK)}. Uang muka pelanggan lapis umum kosong (K-93).')
w()
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])}, masa manfaat {MASA_MANFAAT} bulan. Provisi: beban {tri([PROVISI_BEBAN.get(t, 0) for t in T])}; pemakaian Februari Rp {n0(PROVISI_PAKAI["2027-02"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"]["kredit investasi"])}, bunga {pc(BUNGA["kredit investasi"])}, angsuran {tri([ANGSURAN[t] for t in T])}, tanpa pencairan. Rekening koran: saldo awal Rp {n0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Setoran modal Februari Rp {n0(SETOR_MODAL["2027-02"])}; dividen Maret Rp {n0(DIVIDEN["2027-03"])}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal Rp {n0(KOREKSI)} per bulan; rugi fiskal awal Rp {n0(RUGI_FISKAL_AWAL)}; PPh 25 Rp {n0(PPH25)} per bulan; PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka 31 Des 2026')
rows = [['Kas', n0(O['kas'])]] + [[f'Piutang usaha {c}', n0(O['piutang'][c])] for c in C] + [[f'Cadangan kerugian {c}', n0(-O['ckpn'][c])] for c in C]
rows += [['Persediaan bahan habis pakai', n0(O['pers'][BH])]] + [[f'Aset kontrak {c}', n0(O['aset_kontrak'][c])] for c in C]
rows += [['Uang muka dinas', n0(O['um_dinas'])], ['Uang muka pemasok', n0(O['um_pemasok'])], ['Biaya dibayar di muka', n0(O['prepaid'])],
         ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Aset pengembangan', n0(O['pengembangan'])],
         ['Pajak tangguhan neto', n0(O['pt'])], ['**Jumlah aset**', n0(OPEN['aset'])],
         ['Utang usaha bahan', n0(O['utang_bahan'])], ['Utang lain-lain', n0(O['utang_lain'])], ['Akrual', n0(O['akrual'])],
         ['Utang THR', n0(sum(O['thr'].values()))], ['Utang gaji', n0(sum(O['gaji'].values()))], ['Utang BPJS', n0(sum(O['bpjs'].values()))],
         ['Utang bonus', n0(sum(O['bonus'].values()))], ['Liabilitas imbalan kerja', n0(O['imbalan'])], ['Utang PPh badan', n0(O['pph'])],
         ['Saldo PPN (kurang bayar)', n0(O['ppn'])], ['Provisi', n0(O['provisi'])], ['Liabilitas kontrak kontrak kerangka', n0(O['liab_kontrak'][KR])],
         ['Kredit investasi', n0(O['pinjaman']['kredit investasi'])], ['Rekening koran', n0(O['pinjaman']['rekening koran'])],
         ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()
w('### Parameter jam tetap (K-20)')
tb(['Lini', 'Jam orang per hari-inspektur: inspektur lapangan', 'penyusun laporan dan reviewer', 'Porsi revisi = jam revisi ÷ Σ(penyusunan + review)', 'Porsi tunggu dan perjalanan', 'Porsi mutu', 'Jam alat per hari-inspektur'],
   [[SH[p]] + [f"{JAM_LAP.get((p, r), 0)} + ({JAM_SUS.get((p, r), 0)} + {JAM_REV.get((p, r), 0)}) ÷ {HPP_[p]} = {q(JU[(p, r)])}" for r in RR]
    + [f"{JAM_REVISI.get(p, 0)} ÷ {q(SUSREV[p])} = {q(REVP[p])}", f"{pc(PORSI_JALAN.get(p, 0))} + {pc(TUNGGU_TT.get(p, 0))} = {pc(TUNGGUP[p])}",
       pc(QCP[p]), q(ALAT_P[p])] for p in P])

for i, t in enumerate(T):
    s_ = i + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]; j = JM[t]
    w(f'## {s_}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s_}.1 Tenaga dan alat (K-10, K-11)')
    tb(['Peran', 'Orang bulanan = 60 × porsi', 'Harian', 'Hari hadir', 'Jam tersedia reguler = (orang + harian) × jam × hadir', 'Jam kapasitas = reguler + lembur', 'Jam pekerja harian'],
       [[r, q(n['orang']), q(n['harian']), f"{hk} − {ABSEN[r]} = {n['hadir']}", f"({q(n['orang'])} + {q(n['harian'])}) × {JAM_SHIFT[r]} × {n['hadir']} = {q(n['reg'])}",
         f"{q(n['reg'])} + {LEMBUR_JAM[r]} = {q(n['kap'])}", q(n['jh'])] for r in RR for n in [TN[t][r]]])
    w('Jam alat tersedia (memo, K-11): ' + '; '.join(f"{s} {UNIT_ALAT[s]} × {JAM_OP_ALAT[s]} × {hk} × {q(1 - HENTI[s])} = {q(AL[t][s])}" for s in S) + '.')
    w()
    w(f'### {s_}.2 Volume, tarif, pendapatan (K-12..K-16)')
    tb(['Lini', 'Jenis', 'Permintaan = penugasan × hari per penugasan', 'Ditolak', 'Volume ditagih', 'Tanpa tagihan', 'Harga = tarif + jam tunggu × tarif tunggu', 'Pendapatan kotor', 'Diskon', 'Potongan keterlambatan = (kotor − diskon) × %', 'Neto'],
       [[SH[p], c, f"{q(r_['pen'])} × {HPP_[p]} = {q(r_['minta'])}", f"{q(r_['tolak_pen'])} × {HPP_[p]} = {q(r_['tolak'])}", q(r_['vols']), q(r_['vtt']),
         f"{n0(TARIF_HARI[(p, c)])} + {q(JAM_TUNGGU_TAGIH.get(p, 0))} × {n0(TARIF_TUNGGU.get((p, c), 0))} = {n0(r_['harga'])}",
         f"{q(r_['vols'])} × {n0(r_['hs'])} = {n2(r_['kot'])}", n2(r_['disk']),
         (f"({n2(r_['kot'])} − {n2(r_['disk'])}) × {pc(SLA[(p, c)])} = {n2(r_['sla'])}" if (p, c) in SLA else '0'), n2(r_['neto'])]
        for p in P for c in C for r_ in [REV[t][(p, c)]]])
    tb(['Lini', 'Unit ditagih', 'Unit tanpa tagihan', 'Unit dikerjakan', 'Biaya dinas = unit dikerjakan × satuan × biaya × indeks', 'Penagihan ulang dinas = biaya dinas × porsi ditagihkan × (unit ditagih ÷ unit dikerjakan)', 'Subkontraktor = unit × tarif × indeks', 'Biaya lain'],
       [[SH[p], q(VP[t][p]['tag']), q(VP[t][p]['tt']), q(VP[t][p]['kerja']),
         f"{q(VP[t][p]['kerja'])} × {q(DINAS_PER_HARI.get(p, 0))} × {n0(BIAYA_DINAS_HARI.get(p, 0))} × {q(I, 9)} = {n2(d['dinas'])}",
         f"{n2(d['dinas'])} × {pc(DINAS_TAGIH.get(p, 0))} × ({q(VP[t][p]['tag'])} ÷ {q(VP[t][p]['kerja'])}) = {n2(d['tagih'])}",
         f"{q(VP[t][p]['kerja'])} × {n0(SUBKON_UNIT.get(p, 0))} × {q(I, 9)} = {n2(d['sub'])}", n0(d['lain'])] for p in P for d in [DL[t][p]]])
    w('Pendapatan neto per jenis penugasan: ' + '; '.join(f"{c} {n2(x['neto_c'][c])}" for c in C) + f". Penagihan ulang dinas {n2(x['tagih_dinas'])}. **Pendapatan bersih = {n2(x['pend'])}**.")
    w()
    w(f'### {s_}.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)')
    tb(['Jenis', 'Aset kontrak = neto × hari belum ditagih ÷ hari kalender', 'Liabilitas awal + uang muka diterima', 'Diakui dari uang muka = min(itu; neto)', 'Liabilitas akhir', 'Dasar tagihan = neto − kenaikan aset kontrak − diakui', 'Dasar PPN keluaran = dasar tagihan + uang muka diterima'],
       [[c, f"{n2(k_['neto'])} × {HARI_BELUM_TAGIH[c]} ÷ {D} = {n2(k_['ak'])}", f"{n2(k_['lk0'])} + {n0(k_['um'])} = {n2(k_['tersedia'])}",
         f"min({n2(k_['tersedia'])}; {n2(k_['neto'])}) = {n2(k_['diakui'])}", n2(k_['lk']),
         f"{n2(k_['neto'])} − ({n2(k_['ak'])} − {n2(k_['ak0'])}) − {n2(k_['diakui'])} = {n2(k_['tagihan'])}",
         f"{n2(k_['tagihan'])} + {n0(k_['um'])} = {n2(k_['dasar_ppn'])}"] for c in C for k_ in [KT[t][c]]])
    w(f'### {s_}.4 Jam dibutuhkan, utilisasi, jam orang dan jam alat per lini (K-21, K-22)')
    tb(['Peran', 'Jam tertagih', 'Tanpa tagihan', 'Revisi', 'Mutu', 'Tunggu dan perjalanan', 'Jam dibutuhkan', 'Utilisasi total = dibutuhkan ÷ reguler'],
       [[r, n2(e['tag']), n2(e['tt']), n2(e['rv']), n2(e['mt']), n2(e['tg']), n2(e['butuh']), f"{n2(e['butuh'])} ÷ {q(TN[t][r]['reg'])} = {q(e['util'])}"]
        for r in RR for e in [j['r'][r]]])
    w(f"Peran penentu: **{j['penentu']}**, utilisasi {q(j['upen'], 9)}. Porsi kapasitas orang terserap = min(1; {n2(j['butuh_tot'])} ÷ {q(j['kap_tot'])}) = {q(j['serap'], 9)}.")
    w()
    tb(['Lini', 'Jam orang = unit dikerjakan × Σ jam per hari × (1 + revisi + mutu + tunggu)', 'Jam alat = unit dikerjakan × Σ jam alat × (1 + revisi)'],
       [[SH[p], f"{q(VP[t][p]['kerja'])} × {q(JU_P[p])} × {q(1 + REVP[p] + QCP[p] + TUNGGUP[p])} = {n2(j['jo'][p])}",
         f"{q(VP[t][p]['kerja'])} × {q(ALAT_P[p])} × {q(1 + REVP[p])} = {n2(j['ja'][p])}"] for p in P])
    w(f"Jumlah jam orang {n2(j['jo_tot'])} (sama dengan jumlah jam dibutuhkan); jumlah jam alat {n2(j['ja_tot'])}; jumlah unit dikerjakan {q(j['uk_tot'])}; jumlah luas {j['luas_tot']}.")
    w()
    w(f'### {s_}.5 Bahan (K-23..K-25)')
    n = INV[t][BH]
    w('Pemakaian rencana per lini = unit dikerjakan × bahan per hari × (1 + revisi) × (1 + selisih): ' +
      '; '.join(f"{SH[p]} {q(VP[t][p]['kerja'])} × {q(BAHAN_HARI[(p, BH)])} × {q(1 + REVP[p])} × {q(1 + SELISIH[BH])} = {q(PK[t][(p, BH)])}" for p in P if (p, BH) in BAHAN_HARI) + '.')
    w()
    w(f"Target stok = {q(n['pakai_n'])} × {DIO[BH]} ÷ {D} = {q(n['target'])}. Dibeli = {q(n['pakai'])} + {q(n['target'])} − {q(n['su'])} = {q(n['beli'])}. Stok akhir {q(n['akhir'])}. Nilai pembelian = {q(n['beli'])} × {n0(n['harga'])} = {n2(n['beli_rp'])}. Harga rata-rata = ({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'])}. Nilai dipakai = {q(n['pakai'])} × {q(n['avg'])} = {n2(n['nilai_pakai'])}; saldo akhir {n2(n['ev'])}. Biaya bahan per lini: " +
      '; '.join(f"{SH[p]} {n2(BB[t][(p, BH)])}" for p in P) + '.')
    w()
    w(f'### {s_}.6 SDM per kelompok (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian (K-52) = jam pekerja harian {q(Lg['jam'])} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}.")
    w()
    tb(['Kelompok', 'Dasar upah = (pokok + tunjangan) × indeks upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian', 'THR = orang × dasar × faktor ÷ 12', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji = (gaji + harian) × hari ÷ hari kalender', 'Utang BPJS'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['harian']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['harian'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}"] for k in K for d in [SD[t][k]]])
    tb(['Kelompok', 'Utang THR awal', 'Akrual', 'Dibayar', 'Utang THR akhir', 'Utang bonus awal', 'Akrual', 'Dibayar', 'Utang bonus akhir'],
       [[k, n2(d['thr_aw']), n2(d['thr']), n2(d['thr_bayar']), n2(d['thr_ak']), n2(d['bon_aw']), n2(d['bon']), n2(d['bon_bayar']), n2(d['bon_ak'])] for k in K for d in [SD[t][k]]])
    w()
    dv = DV[t]
    w(f'### {s_}.7 Aset pengembangan (K-28)')
    w(f"Dikapitalisasi = (SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])} + STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])}) × 1 × {pc(dv['pk'])} = {n2(dv['kap'])}. Amortisasi = " +
      ' + '.join(f"{n2(DV[tb_]['kap'])} ÷ {MASA_AMORT}" for tb_, _ in dv['cic']) + f" = {n2(dv['amort'])} (bagian saldo pembuka {n0(dv['am_awal'])}, sisa masanya kosong). Saldo akhir = {n2(dv['s0'])} + {n2(dv['kap'])} − {n2(dv['amort'])} = {n2(dv['saldo'])}.")
    w()
    w(f'### {s_}.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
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
    w(f'### {s_}.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)')
    w(f"Pool 1 = SDM TIDAK_LANGSUNG {n2(SD[t]['TIDAK_LANGSUNG']['tot'])} × (1 − {pc(dv['pk'])}) = {n2(c_['pool'][G1])}; pool 2 = SDM STAF_PABRIK {n2(SD[t]['STAF_PABRIK']['tot'])} × (1 − {pc(dv['pk'])}) = {n2(c_['pool'][G2])}; pool 3 = penyusutan PABRIK {n2(c_['pool'][G3])}; pool 4–10 = dasar × {q(I, 9)}.")
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{g_} {n0(POOL_TARIF[g_][i])} × {n2(j['jo_tot'] if TARIF_BASIS[g_] == 'orang' else j['ja_tot'])} × {q(I, 9)} = {n2(c_['gerak'][g_])}" for g_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    w(f"Faktor serap (K-31) = min(1; {q(j['upen'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + [SH[p] for p in P],
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][p]['alok'][g_]) for p in P] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][p]['ovh_alok']) for p in P]])
    sb = c_['sb']
    w(f"Porsi basis per lini (SK / IT / PT / SS): jam orang {' / '.join(pc(j['jo'][p] / sb['orang']) for p in P)}; jam alat {' / '.join(pc(j['ja'][p] / sb['alat']) for p in P)}; unit dikerjakan {' / '.join(pc(VP[t][p]['kerja'] / sb['unit']) for p in P)}; luas {' / '.join(pc(F(LUAS[p]) / sb['luas']) for p in P)}. **Beban kapasitas menganggur = {n2(c_['idle'])}**.")
    w()
    w(f"Upah langsung (K-33): SDM LANGSUNG {n2(c_['sdm_l'])} × terserap {q(j['serap'], 9)} = {n2(c_['upah_serap'])} dibagi menurut jam orang; **beban tenaga menganggur** = {n2(c_['sdm_l'])} × (1 − {q(j['serap'], 9)}) = **{n2(c_['bench'])}**.")
    w()
    tb(['Lini', 'Bahan', 'Upah langsung', 'Dinas', 'Subkon + lain', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Beban pokok per lini'],
       [[SH[p], n2(d['bahan']), n2(k_['upah']), n2(d['dinas']), n2(d['sub'] + d['lain']), n2(k_['ovh_alok']), n2(k_['ovh_gerak']), n2(k_['hpp'])]
        for p in P for k_, d in [(CO[t][p], DL[t][p])]])
    w(f"**Beban pokok penjualan = {plus([CO[t][p]['hpp'] for p in P], n2)} + kapasitas menganggur {n2(c_['idle'])} + tenaga menganggur {n2(c_['bench'])} + amortisasi pengembangan {n2(dv['amort'])} = {n2(x['hpp'])}**.")
    w()
    w(f'### {s_}.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)')
    w(f"- Pengiriman (K-40) = " + ' + '.join(f"{q(VOL_C[t][c])} × {n0(KIRIM_UNIT[c])}" for c in KIRIM_UNIT) + f" = {n2(x['kirim'])}; komisi (K-41) = " + ' + '.join(f"{n2(x['neto_c'][c])} × {pc(KOMISI_PCT[c])}" for c in KOMISI_PCT) + f" = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; beban penjualan khusus engine {n0(x['jual_khusus'])}.")
    w('- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: ' + '; '.join(f"{c} {n2(KT[t][c]['tagihan'])} × (1 + {pc(PKENA[c])} × {pc(TPPN)}) × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f". Cadangan akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = beban kerugian piutang {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['kirim'])} + {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + kerugian piutang {n2(x['bck'])} + khusus engine {n0(x['jual_khusus'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = jumlah dasar {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan kerja {n0(IMBAL)} + amortisasi dibayar di muka {n0(PP[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan register {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**.")
    w(f"- Penyusutan total (K-101) = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} + amortisasi pengembangan {n2(x['amort'])} = {n2(x['peny_tot'])}; EBITDA = {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = bunga kredit investasi {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + bunga rekening koran {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**.")
    w(f"- **Laba sebelum pajak** = {n2(x['ebit'])} − {n2(x['keu'])} = **{n2(x['lsp'])}**.")
    w(f"- PPh (K-83): penghasilan kena pajak kumulatif = {n2(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])} − rugi fiskal awal {n0(RUGI_FISKAL_AWAL)} = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**.")
    w(f"- Pajak tangguhan (K-85): beban = {n0(x['pt0'])} − {n0(x['pt'])} = {n0(x['b_pt'])}.")
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. Penghasilan komprehensif lain {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s_}.11 PPN (K-80..K-82) dan utang PPh (K-84)')
    w(f"- PPN keluaran = (" + ' + '.join(f"dasar PPN {c} {n2(KT[t][c]['dasar_ppn'])} × {pc(PKENA[c])}" for c in C) + f" + penagihan ulang dinas {n2(x['tagih_dinas'])}) × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif {n2(x['pool_tunai'])} + dinas {n2(x['dinas'])} + subkontraktor {n2(x['sub'])} + biaya lain {n0(x['blain'])} = {n2(x['ovh_tunai'])}.")
    w(f"- Dasar pembelian non-bahan = beban umum tunai {n2(x['ga_tot'])} + overhead tunai engine {n2(x['ovh_tunai'])} + pengiriman {n2(x['kirim'])} + promosi {n2(x['promosi'])} + listing {n0(x['listing'])} + khusus engine {n0(x['jual_khusus'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = (bahan {n2(x['beli_b'])} + non-bahan {n2(x['dasar_lain'])} + capex register {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}. Kapitalisasi pengembangan tidak masuk dasar.")
    w(f"- Setoran = saldo kurang bayar bulan lalu = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**.")
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − PPh 25 {n0(PPH25)} − PPh 29 {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**.")
    w()
    w(f'### {s_}.12 Modal kerja (K-90..K-96)')
    w(f"- Utang usaha bahan = {n2(x['beli_b'])} × (1 + {pc(TPPN)} × {pc(PMASUK)}) × {DPO_B} ÷ {D} = {n2(x['ub'])}. Utang lain-lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['ovh_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}.")
    w(f"- Uang muka dinas = {n2(x['dinas'])} × {HARI_UM_DINAS} ÷ {D} = {n2(x['umd'])}. Liabilitas imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + aset kontrak {n2(x['ak_tot'])} + uang muka dinas {n2(x['umd'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang bahan {n2(x['ub'])} + utang lain {n2(x['ul'])} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan kerja {n0(x['imb'])} + utang PPh {n2(x['pph_akhir'])} + saldo PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} + liabilitas kontrak {n2(x['lk_tot'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s_}.13 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = laba bersih {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + beban pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n2(x['laba_lepas'])} − kenaikan aset modal kerja ({n2(x['mka'])} − {n2(x['mka0'])}) + kenaikan liabilitas modal kerja ({n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali nonkas {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} − kapitalisasi pengembangan {n2(x['kapital'])} = **{n2(x['inv'])}**.")
    w(f"- **Pendanaan sebelum rekening koran** = pencairan {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0:
        ket = f"di bawah kas minimum {n0(KAS_MIN)}: ditarik {n2(x['rv'])} (sisa plafon {n2(x['sisa_plafon'])})"
    elif x['rv'] < 0:
        ket = f"di atas kas minimum {n0(KAS_MIN)}: kelebihan {n2(x['kas_pre'] - KAS_MIN)}, saldo rekening koran {n2(x['rk0'])}; dilunasi {n2(-x['rv'])}"
    else:
        ket = f"di atas kas minimum, saldo rekening koran {n2(x['rk0'])}: tidak ada penarikan atau pelunasan"
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n2(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. Saldo rekening koran akhir {n2(x['rk'])}.")
    w(f"- **Pendanaan** = {n2(x['fin'])}; arus kas bersih = {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir = {n2(x['kas'])}**. Uji kas metode langsung: penerimaan {n2(x['masuk'])} − pengeluaran {n2(x['keluar'])} memberi kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s_}.14 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset modal kerja {n2(x['mka'])} + aset tetap register ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + aset pengembangan {n2(x['pengembangan'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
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
w(f'{len(pr)} butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah akun neraca (termasuk `SALDO_LABA` akhir) = nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.')
w()
w('## 8. Bukti syarat skenario (bagian P)')
w()
x1, x2, x3 = R[T[0]], R[T[1]], R[T[2]]
j1, j2, j3 = JM[T[0]], JM[T[1]], JM[T[2]]
bukti = [
 ('1', 'Tiga bulan BP; 4 lini jasa, 2 jenis penugasan, 2 peran, 3 peralatan, 1 bahan, 10 pool berurutan; hari libur 5 / 4 / 5.'),
 ('2', f"Porsi peran 60% / 40% (jumlah 1). Pekerja harian 2 orang di inspektur lapangan. Hari tidak hadir 2 / 1. Peran penentu tiap bulan inspektur lapangan (utilisasi {q(j1['upen'], 4)} / {q(j2['upen'], 4)} / {q(j3['upen'], 4)}) dengan lembur 120 jam; penyusun laporan 40 jam."),
 ('3', 'Penugasan diterima tidak nol di 8 sel tiap bulan. Hari per penugasan 2 / 1 / 3 / 4 (bukan 1 di tiga lini). Ditolak di SK × sekali jalan dan PT × sekali jalan (PT Februari nol). Tanpa tagihan 6 / 4 / 6 hari-inspektur di PT × kontrak kerangka (PT memakai bahan dan dinas).'),
 ('4', 'Jam tunggu tertagih 1,5 jam di SK dengan tarif tunggu 150.000 / 200.000. Diskon 5% dan potongan keterlambatan 2% di sel yang sama (IT × kontrak kerangka); diskon 3% di SS × kontrak kerangka, potongan 1,5% di PT × sekali jalan.'),
 ('5', f"Hari belum ditagih 10 / 5; saldo awal aset kontrak {n0(O['aset_kontrak'][KR])} / {n0(O['aset_kontrak'][SJ])}; neto kontrak kerangka {tri([NETO_C[t][KR] for t in T])}; kenaikan aset kontrak kontrak kerangka {tri([KT[t][KR]['ak'] - KT[t][KR]['ak0'] for t in T])}."),
 ('6', f"Uang muka hanya kontrak kerangka: saldo awal {n0(O['liab_kontrak'][KR])}; diterima Januari dan Maret. Januari saldo + diterima {n0(KT[T[0]][KR]['tersedia'])} > neto {n0(KT[T[0]][KR]['neto'])} (diakui = neto, sisa {n0(KT[T[0]][KR]['lk'])}); Februari {n0(KT[T[1]][KR]['tersedia'])} dan Maret {n0(KT[T[2]][KR]['tersedia'])} < neto (habis diakui). Sekali jalan tanpa uang muka; uang muka pelanggan lapis umum kosong."),
 ('7', 'Jam lapangan hanya inspektur lapangan. Penyusunan dan review tidak nol di tiap lini (jumlah 7 / 11 / 16 / 20). Jam revisi di IT, PT (memakai alat dan bahan), SS. Porsi perjalanan di 4 lini, tunggu tidak tertagih di SK, mutu di IT, PT, SS.'),
 ('8', 'Tidak ada shift (K-11a).'),
 ('9', 'Tarif pemeliharaan alat 8.000 dan kendaraan 5.000 di semua bulan; tarif utilitas 3.000 di Januari dan Februari, kosong di Maret. Porsi variabel hanya pool 1, 4, 5, 7.'),
 ('10', f"Jam alat per hari-inspektur tidak nol di SK, IT, PT; nol di SS. Luas 50 / 150 / 400 / 100: porsi luas {' / '.join(pc(F(LUAS[p]) / 700) for p in P)} berbeda dari porsi jam orang Januari {' / '.join(pc(j1['jo'][p] / j1['jo_tot']) for p in P)}. Unit, jam operasi, henti diisi untuk ketiga alat."),
 ('11', f"Faktor serap {tri([CO[t]['_']['fs'] for t in T], lambda v: q(v, 6))}: Februari di bawah 1, beban kapasitas menganggur {n0(CO[T[1]]['_']['idle'])}. Jam dibutuhkan di bawah jam kapasitas tiap bulan; beban tenaga menganggur {tri([CO[t]['_']['bench'] for t in T])}. Utilisasi kedua peran berbeda (mis. Januari {q(j1['r'][IL]['util'], 4)} lawan {q(j1['r'][PL]['util'], 4)})."),
 ('12', f"Bahan per hari di IT dan PT; selisih 5%, hari stok 15. Harga beli 150.000 / 150.000 / 155.000 lawan biaya per satuan awal 140.000. Dibeli {tri([INV[t][BH]['beli'] for t in T], lambda v: q(v, 2))} (positif)."),
 ('13', 'Dinas di 4 lini; porsi ditagihkan 60% (SK) dan 50% (PT), nol di IT dan SS; hari uang muka dinas 7, saldo awal 35 juta. Subkontraktor di PT; biaya langsung lain SS Februari 15 juta.'),
 ('14', f"Porsi dikapitalisasi 20% / 25% / 20%; masa 36 bulan; saldo awal 180 juta tidak diamortisasi karena sisa masanya kosong. Orang TIDAK_LANGSUNG 8, STAF_PABRIK 6."),
 ('15', 'Hari gaji belum dibayar lapis umum 5; saldo awal utang gaji kelima kelompok tidak nol (jumlah 128 juta). Engine tidak punya utang gaji sendiri.'),
 ('16', 'Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 6% di Januari.'),
 ('17', 'Porsi kena PPN penugasan sekali jalan 90%. Komisi 2,5% di penugasan sekali jalan.'),
 ('18', 'Porsi biaya bersama engine 1. Blok K-17 kosong. Pengiriman 25.000 per hari-inspektur ditagih (sekali jalan). Beban penjualan khusus engine di sekali jalan 8 / 6 / 9 juta.'),
 ('19', 'Input L1.17 kosong.'),
]
tb(['Syarat', 'Bukti'], bukti)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
