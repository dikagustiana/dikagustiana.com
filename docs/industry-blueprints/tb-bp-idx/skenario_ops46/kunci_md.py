# Membangkitkan KUNCI.md OPS-46 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops46/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def n2(x): return fmt(x, 2)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100, 4) + '%'
NB = {'2027-01': 'Januari', '2027-02': 'Februari', '2027-03': 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
def plus(terms, f=n0):
    terms = list(terms)
    return ' + '.join(f(t_) for t_ in terms) if terms else '0'
SR = {GD: 'GD', SJ: 'SJ', MEP: 'MEP', DB: 'DB'}

w('# KUNCI OPS-46: skenario rekaan kontraktor bangunan dan sipil (REKAAN)')
w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-46, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Singkatan proyek di tabel: GD = gedung dan perumahan, SJ = sipil jalan dan jembatan, MEP = MEP dan interior, DB = design and build.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah kontraktor rekaan mengerjakan empat proyek. **Gedung dan perumahan** (pemilik: pengembang properti) ditandatangani Maret 2026, kira-kira setengah jalan, dan **merugi**: estimasi biaya sisa naik 25% di atas anggaran sehingga EAC melampaui nilai kontrak dan provisi kerugian kontrak sudah dibentuk; uang muka tinggal sedikit sehingga pelunasan uang muka dari termin Januari terbatas oleh saldo. Ada pekerjaan tambah (VO) di Januari dan Februari, sebagian belum sah tertulis, dan pekerjaan kurang di Februari; proyek ini terlambat dua minggu di Februari dan seminggu di Maret. **Sipil jalan dan jembatan** (pemilik: pemerintah, kontrak harga langsung) hampir selesai: pekerjaan sisa habis Februari, Maret tanpa volume tetapi lokasi masih dijaga, alat didemobilisasi, cacat daftar serah terima diperbaiki dari provisi pemeliharaan, dan serah terima akhir Maret mencairkan seluruh retensi bersama termin terakhir sehingga posisinya berbalik menjadi liabilitas kontrak. **MEP dan interior** (pemilik: kontraktor utama pemberi subkon) ditandatangani Januari dengan uang muka 20%, memakai RAB, sebagian pekerjaan disubkonkan, dan ada VO berharga baru di Maret. **Design and build** (pemilik swasta, lump sum) ditandatangani Februari, dimobilisasi Februari, dan mulai bekerja di lokasi Februari.')
w()
w('Januari adalah bulan sepi: utilisasi perancah (sumber daya penentu) di bawah kapasitas normal sehingga ada beban kapasitas menganggur; kas berlebih melunasi rekening koran. Februari bonus dibayar dan sewa gudang dan base camp dimulai, alat angkat baru siap pakai. Maret THR dan dividen dibayar, kendaraan operasional lapangan yang sudah habis disusutkan dijual, piutang pemerintah (hari piutang 60) melonjak karena termin terakhir dan retensi, sehingga rekening koran ditarik lagi. PPh badan lebih bayar sejak Februari dan saldo pajak tangguhan Maret menjadi liabilitas (negatif).')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
w('### Kalender (K-05) dan indeks (K-07)')
tb(['Bulan', 'Hari kalender', 'Libur dan hari tidak bekerja', 'Hari kerja', 'Inflasi bulan itu', 'Indeks inflasi', 'Kenaikan upah', 'Indeks upah'],
   [[NB[t], DAYS[t], LIBUR[t], DAYS[t] - LIBUR[t], pc(INFL[i]), q(IINF[t], 9), pc(NAIK_UPAH[i]), q(IUPAH[t])] for i, t in enumerate(T)])
w('Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 kosong. Ongkos kirim (K-40) dan uang muka pelanggan lapis umum (K-93) kosong.')
w()
w('### Material: koefisien analisa harga satuan, harga, stok (K-10, K-20..K-23)')
tb(['Material', 'Harga acuan', 'Harga beli Jan / Feb / Mar', 'Waste', 'Hari stok', 'Stok awal', 'Biaya per satuan awal', 'Saldo awal Rp', 'Porsi usang', 'Cadangan usang awal'],
   [[m, n0(HARGA_ACUAN[m]), tri(HARGA_BELI[m]), pc(WASTE.get(m, 0)), HARI_STOK[m], n0(STOK0[m]), n0(HRG0[m]), n0(O['pers'][m]),
     pc(USANG.get(m, 0)), n0(CAD0.get(m, 0))] for m in M])
tb(['Item', 'Basis upah', 'Koefisien bahan per satuan item', 'Biaya bahan anggaran per satuan', 'Hari orang per satuan', 'Jam orang per satuan (× 8)', 'Tarif borongan'],
   [[i, BASIS[i], '; '.join(f'{m} {q(KOEF[(i, m)])}' for m in M if (i, m) in KOEF),
     f"{' + '.join(f'{q(KOEF[(i, m)])} × {n0(HARGA_ACUAN[m])}' for m in M if (i, m) in KOEF)} = {n0(BAHAN_U[i])}",
     q(HARI_ORANG[i]), q(HARI_ORANG[i] * JAM_HARI_ORANG), n0(TARIF_BORONG.get(i, 0))] for i in II])
w('### Proyek: anggaran dan kontrak (K-10..K-12), sama untuk ketiga bulan')
tb(['Proyek', 'Kelas pemilik', 'Tanda kontrak', 'Serah terima akhir', 'Markup', 'Potongan negosiasi', 'Nilai kontrak langsung', 'Anggaran overhead lapangan', 'Uang muka', 'Retensi', 'Pemeliharaan', 'Kenaikan biaya sisa', 'Termin Jan / Feb / Mar'],
   [[r, PEMILIK[r], BULAN_KONTRAK[r], BULAN_FHO.get(r, 'kosong'), pc(MARKUP[r]), pc(NEGO[r]) if r in NEGO else 'kosong',
     n0(NK_LANGSUNG[r]) if r in NK_LANGSUNG else 'kosong', n0(RAP_OVH[r]), pc(UM_PCT[r]), pc(RET_PCT[r]), pc(GARANSI.get(r, 0)),
     pc(OVERRUN.get(r, 0)), tri(TERMIN[r], pc)] for r in RR])
tb(['Proyek', 'Item', 'Volume take-off', 'Harga upah', 'Harga alat', 'Biaya langsung anggaran per satuan', 'Anggaran biaya langsung', 'Kurva S Jan / Feb / Mar', 'Porsi subkon', 'Harga opname'],
   [[SR[r], i, n0(VOL_RAP[r][i]), n0(upah_u(r, i)), n0(alat_u(r, i)), f"{n0(BAHAN_U[i])} + {n0(upah_u(r, i))} + {n0(alat_u(r, i))} = {n0(BL_U[(r, i)])}",
     n0(ANG_BL[(r, i)]), tri(KURVA[r][i], pc), pc(SUBKON.get((r, i), 0)), n0(OPNAME.get((r, i), 0))] for (r, i) in RI])
w('VO (K-12): ' + '; '.join(f"{SR[r]} {i} {NB[t]} {n0(v)} satuan" for (r, i, t), v in VOL_VO.items()) + '. Harga VO baru hanya MEP × mekanikal dan elektrikal Rp 150.000 (sel lain kosong, memakai harga kontrak). Porsi VO sah: ' + '; '.join(f"{SR[r]} {NB[t]} {pc(v)}" for (r, t), v in VO_SAH.items()) + '.')
w()
w('Keterlambatan (K-26): gedung Februari 2 minggu dan Maret 1 minggu × Rp 45.000.000 per minggu. Mobilisasi dan demobilisasi: design and build Februari Rp 350.000.000; sipil jalan Maret Rp 150.000.000. Cacat serah terima sipil jalan: Februari 12, Maret 8, × Rp 2.500.000.')
w()
w('Luas area kerja (m²) Jan / Feb / Mar: ' + '; '.join(f"{SR[r]} {tri(LUAS[r])}" for r in RR) + '.')
w()
w('### Tender (K-18)')
tb(['Kelas', 'Penawaran dikirim Jan / Feb / Mar', 'Tender dilewati', 'Tingkat menang', 'Tarif telaah', 'Tarif jaminan dan mobilisasi awal'],
   [[c, tri(DITAWAR[c]), tri(DILEWATI[c]), pc(WIN[c]), pc(TELAAH[c]), pc(TAWAL[c])] for c in DITAWAR])
w('### Sumber daya (K-25)')
tb(['Sumber daya', 'Unit milik sendiri', 'Shift', 'Jam per shift', 'Waktu henti', 'Porsi disewa', 'Tarif sewa per jam', 'Jam per satuan item'],
   [[s, UNIT_SD[s], SHIFT[s], JAM_SHIFT[s], pc(HENTI.get(s, 0)), pc(PORSI_SEWA.get(s, 0)), n0(TARIF_SEWA.get(s, 0)),
     '; '.join(f'{i} {q(JAM_SD[(i, s)])}' for i in II if (i, s) in JAM_SD)] for s in S])
w('### Pool biaya lapangan (K-29..K-31)')
tb(['No', 'Pool', 'Dasar per bulan (harga Des 2026)', 'Tarif Jan / Feb / Mar', 'Porsi variabel', 'Basis alokasi'],
   [[j + 1, g, n0(POOL_DASAR[g]) if g in POOL_DASAR else 'dihitung', tri(POOL_TARIF[g], q) if g in POOL_TARIF else '-',
     pc(POOL_VAR[g]) if g in POOL_VAR else 'kosong', {'jo': 'jam orang', 'jsd': 'jam sumber daya', 'ev': 'nilai terpasang', 'luas': 'luas area kerja'}[POOL_BASIS[g]]] for j, g in enumerate(G)])
w(f'Tarif pemeliharaan alat dikosongkan di Maret; tarif uji mutu kosong di Januari (Rp per rupiah nilai terpasang). Utilisasi kapasitas normal {pc(KAPN)}. Porsi biaya bersama engine 100%. Tarif jam harian Rp {n0(TARIF_JAM)}; jam efektif per orang per hari {JAM_HARI_ORANG}.')
w()
w('### SDM (K-50..K-58)')
tb(['Kelompok', 'Orang', 'Gaji pokok', 'Tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, HC[k], n0(GP[k]), n0(TJ[k]), pc(LEMBUR.get(k, 0)), q(FTHR[k]), q(FBON[k]), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w(f'THR dibayar bulan {BULAN_THR}, bonus bulan {BULAN_BONUS}. BPJS: Kesehatan {pc(TKES)} (batas {n0(BKES)}), JHT {pc(TJHT)}, JKK {pc(TJKK)}, JKM {pc(TJKM)}, JP {pc(TJP)} (batas {n0(BJP)}). Hari gaji belum dibayar {HBG}, hari BPJS belum disetor {HBB}. Imbalan kerja Rp {n0(IMBAL)} per bulan; pesangon Februari Rp {n0(PESANGON["2027-02"])}; kerugian pengukuran kembali Maret Rp {n0(UKUR_ULANG["2027-03"])}.')
w()
w('### Beban, aset register, sewa, pendanaan, pajak')
tb(['Beban umum (dasar, harga Des 2026)', 'Departemen', 'Rp per bulan'], [[id_, d, n0(v)] for (id_, d), v in GA.items()])
w(f'Biaya bersama grup Rp {n0(BIAYA_BERSAMA)} × porsi entitas {pc(PORSI_ENTITAS)}. Promosi dasar Rp {n0(PROMOSI)}; listing pemilik swasta Rp {n0(LISTING[SW])} per bulan; komisi pengembang properti {pc(KOMISI_PCT[PP_])}. Hari akrual {HAKR}; hari utang usaha {DPO_B}; hari utang lain {DPO_L}. Uang muka pemasok akhir bulan {tri(UM_PEMASOK)}.')
w()
tb(['Kelas pemilik', 'Hari piutang', 'Cadangan kerugian', 'Porsi kena PPN'], [[c, DSO[c], pc(CKPN_PCT.get(c, 0)), pc(PKENA[c])] for c in C])
tb(['Aset register', 'Tujuan', 'Umur (bulan)', 'Nilai sisa', 'Tanggal perolehan', 'Harga awal', 'Akumulasi awal', 'Catatan'],
   [[a_, AS[a_][0], AS[a_][1], n0(AS[a_][2]), AS[a_][3] or '-', n0(AS[a_][4]), n0(AS[a_][5]),
     '; '.join([f'capex {NB[t]} {n0(x)}' for (aa, t), x in CAPEX.items() if aa == a_] + ([f'siap {NB[SIAP[a_]]}'] if a_ in SIAP else [])
               + ([f'dilepas {NB[LEPAS[a_]]} seharga {n0(HASIL[(a_, LEPAS[a_])])}'] if a_ in LEPAS else [])) or '-'] for a_ in A])
w(f'Sewa `{SEWA}` (tujuan {SEWA_TUJUAN}): mulai {NB[SEWA_MULAI]}, {SEWA_MASA} bulan, Rp {n0(SEWA_BAYAR)} per bulan di muka, diskonto {pc(SEWA_DISK)} per tahun. Biaya dibayar di muka: saldo awal Rp {n0(O["prepaid"])} dengan sisa masa {SISA_MASA_AWAL} bulan; pembayaran Januari Rp {n0(PREPAID_BAYAR["2027-01"])} masa manfaat {MASA_MANFAAT} bulan. Provisi umum: beban Januari Rp {n0(PROVISI_BEBAN["2027-01"])}; pemakaian Maret Rp {n0(PROVISI_PAKAI["2027-03"])}.')
w()
w(f'Kredit investasi: saldo awal Rp {n0(O["pinjaman"]["kredit investasi"])}, bunga {pc(BUNGA["kredit investasi"])}, pencairan Januari Rp {n0(CAIR["2027-01"])}, angsuran {tri([ANGSURAN[t] for t in T])}. Rekening koran: saldo awal Rp {n0(O["pinjaman"]["rekening koran"])}, bunga {pc(BUNGA["rekening koran"])}, plafon Rp {n0(PLAFON)}; kas minimum Rp {n0(KAS_MIN)}. Dividen Maret Rp {n0(DIVIDEN["2027-03"])}.')
w()
w(f'PPN {pc(TPPN)}, porsi PPN masukan dapat dikreditkan {pc(PMASUK)}. PPh badan {pc(TPPH)}; koreksi fiskal Rp {n0(KOREKSI)} per bulan; rugi fiskal awal kosong; PPh 25 Rp {n0(PPH25)} per bulan; pelunasan PPh 29 Maret Rp {n0(BAYAR_PPH29["2027-03"])}. Saldo pajak tangguhan neto akhir bulan {tri(PT_SALDO)} (pembuka {n0(O["pt"])}). Pendapatan bunga Rp {n0(PDPT_BUNGA)} per bulan; lain-lain Februari Rp {n0(LAIN_LAIN["2027-02"])}.')
w()
w('### Saldo pembuka engine 31 Des 2026 (K-12..K-19c)')
w('Pendapatan kumulatif dan provisi kerugian pembuka diturunkan penyusun dari estimasi 31 Des 2026 dengan rumus K-14, K-15, K-19c, lalu dibulatkan ke juta (angka masukan, bukan hasil mesin):')
w()
rows = []
for r in RR:
    e = E0[r]; oe = OPEN_EST[r]
    est = (f"anggaran termasuk VO {n0(oe['ang0'])}; progres {q(oe['prog0'])}; EAC = {n0(e['biaya'])} + ({n0(oe['ang0'])} − {n0(e['ev'])}) × {q(1 + OVERRUN.get(r, 0))} + {n0(RAP_OVH[r])} × (1 − {q(oe['prog0'])}) = {n0(oe['eac0'])}; POC {q(oe['poc0'])}" if oe else 'proyek baru, semua nol')
    rows.append([SR[r], n0(e['vo_sah']), n0(e['ev']), n0(e['biaya']), n0(e['pdpt']), n0(e['termin']), n0(e['neto']), n0(e['um']), n0(e['ret']), n0(e['peml']), n0(e['rugi']), est])
tb(['Proyek', 'VO sah kum', 'Nilai terpasang kum', 'Biaya kontrak kum', 'Pendapatan kum', 'Termin kum', 'Posisi neto', 'Uang muka', 'Retensi', 'Provisi pemeliharaan', 'Provisi kerugian', 'Estimasi pembuka'], rows)
w('Volume VO kumulatif pembuka: gedung × pondasi dan struktur 60. Aset kontrak pembuka = posisi neto positif (gedung, sipil jalan); liabilitas kontrak pembuka nol.')
w()
w('### Saldo pembuka neraca 31 Des 2026')
rows = [['Kas', n0(O['kas'])]] + [[f'Piutang usaha {c}', n0(O['piutang'][c])] for c in C if O['piutang'][c]] + [[f'Cadangan kerugian {c}', n0(-O['ckpn'][c])] for c in C if O['ckpn'][c]]
rows += [['Persediaan material', n0(OPEN_K['pers'])], ['Cadangan material usang', n0(-OPEN_K['cad'])], ['Aset kontrak', n0(OPEN_K['aset_k'])],
         ['Piutang retensi', n0(OPEN_K['ret'])], ['Uang muka pemasok', n0(O['um_pemasok'])], ['Biaya dibayar di muka', n0(O['prepaid'])],
         ['Aset tetap register (harga − akumulasi)', n0(OPEN['fa'])], ['Pajak tangguhan neto', n0(O['pt'])], ['**Jumlah aset**', n0(OPEN['aset'])],
         ['Utang usaha', n0(O['utang_bahan'])], ['Utang lain-lain', n0(O['utang_lain'])], ['Akrual', n0(O['akrual'])],
         ['Utang THR', n0(sum(O['thr'].values()))], ['Utang gaji', n0(sum(O['gaji'].values()))], ['Utang BPJS', n0(sum(O['bpjs'].values()))],
         ['Utang bonus', n0(sum(O['bonus'].values()))], ['Liabilitas imbalan kerja', n0(O['imbalan'])], ['Utang PPh badan', n0(O['pph'])],
         ['Saldo PPN (kurang bayar)', n0(O['ppn'])], ['Provisi umum', n0(O['provisi'])], ['Uang muka kontrak', n0(OPEN_K['um'])],
         ['Provisi pemeliharaan', n0(OPEN_K['peml'])], ['Provisi kerugian kontrak', n0(OPEN_K['rugi'])],
         ['Kredit investasi', n0(O['pinjaman']['kredit investasi'])], ['Rekening koran', n0(O['pinjaman']['rekening koran'])],
         ['**Jumlah liabilitas**', n0(OPEN['liab'])], ['Modal disetor', n0(O['modal'])], ['Saldo laba (penyeimbang)', n0(O['saldo_laba'])]]
tb(['Pos', 'Rp'], rows)
w(f'Aset modal kerja pembuka {n0(OPEN["mka"])}; liabilitas modal kerja pembuka {n0(OPEN["mkl"])}. Neraca pembuka seimbang: {n0(OPEN["aset"])} = {n0(OPEN["liab"])} + {n0(O["modal"])} + {n0(O["saldo_laba"])}.')
w()
w('### Hitungan tetap (K-10..K-12, tidak berubah antarbulan)')
tb(['Proyek', 'Anggaran biaya langsung', 'RAP = + overhead', 'RAB = RAP ÷ (1 − markup)', 'Nilai kontrak awal'],
   [[SR[r], n0(ANG_BL_R[r]), f"{n0(ANG_BL_R[r])} + {n0(RAP_OVH[r])} = {n0(RAP[r])}", f"{n0(RAP[r])} ÷ {q(1 - MARKUP[r])} = {n2(RAB[r])}",
     (f"langsung {n0(NK_AWAL[r])}" if r in NK_LANGSUNG else f"{n2(RAB[r])} × {q(1 - NEGO[r])} = {n2(NK_AWAL[r])}")] for r in RR])
tb(['Proyek'] + II, [[SR[r]] + [f"{n2(NK_AWAL[r])} × {n0(BL_U[(r, i)])} ÷ {n0(ANG_BL_R[r])} = {q(HK[(r, i)], 4)}" for i in II] for r in RR])
w('Tabel di atas: harga kontrak per satuan item (K-12). Σ volume take-off × harga kontrak = nilai kontrak awal untuk setiap proyek (diuji).')
w()

for ti, t in enumerate(T):
    s_ = ti + 3; x = R[t]; D = DAYS[t]; I = IINF[t]; c_ = CO[t]['_']; hk = D - LIBUR[t]; kt = KT[t]
    w(f'## {s_}. Hitungan tangan {NB[t]} 2027 ({t}, {D} hari, hari kerja {hk}, indeks inflasi {q(I, 9)}, indeks upah {q(IUPAH[t])})')
    w()
    w(f'### {s_}.1 Volume terpasang, VO, nilai terpasang, progres (K-12, K-13)')
    tb(['Proyek', 'Item', 'Volume = take-off × kurva S + VO', 'VO kumulatif'],
       [[SR[r], i, f"{n0(VOL_RAP[r][i])} × {q(v['kurva'])} + {q(v['vvo'])} = {q(v['vol'])}", q(v['vo_kum'])]
        for (r, i) in RI for v in [VOL[t][(r, i)]] if v['vol'] or v['vo_kum']])
    tb(['Proyek', 'VO dikerjakan (Rp)', 'VO sah = × porsi sah', 'VO sah kumulatif', 'Nilai kontrak efektif', 'Nilai terpasang bulan ini', 'Nilai terpasang kum', 'Anggaran BL termasuk VO', 'Progres fisik'],
       [[SR[r], n2(p['vo_dik']), f"{n2(p['vo_dik'])} × {pc(VO_SAH.get((r, t), 0))} = {n2(p['vo_sah'])}", n2(p['vo_sah_kum']),
         f"{n2(NK_AWAL[r])} + {n2(p['vo_sah_kum'])} = {n2(p['efektif'])}", n2(p['ev']), f"{n0(p['ev0'])} + {n0(p['ev'])} = {n0(p['ev_kum'])}",
         n0(p['ang_vo']), q(p['progres'])] for r in RR for p in [PR[t][r]]])
    w(f'### {s_}.2 Material (K-20..K-23)')
    tb(['Material', 'Pemakaian rencana (Σ volume × koefisien × (1 + waste))', 'Target = pemakaian bulan berikut × hari stok ÷ hari kalender', 'Diterima = max(0; pakai + target − stok awal)', 'Stok akhir', 'Nilai diterima', 'Harga rata-rata = (saldo awal + diterima Rp) ÷ (stok awal + diterima)', 'Nilai terpasang', 'Saldo akhir Rp', 'Cadangan usang = saldo × porsi', 'Beban usang'],
       [[m, q(n['pakai'], 4), f"{q(n['pakai_n'], 4)} × {HARI_STOK[m]} ÷ {D} = {q(n['target'], 4)}",
         f"max(0; {q(n['pakai'], 4)} + {q(n['target'], 4)} − {q(n['su'], 4)}) = {q(n['beli'], 4)}", q(n['akhir'], 4),
         f"{q(n['beli'], 4)} × {n0(n['harga'])} = {n2(n['beli_rp'])}", f"({n2(n['sv'])} + {n2(n['beli_rp'])}) ÷ ({q(n['su'], 4)} + {q(n['beli'], 4)}) = {q(n['avg'], 4)}",
         n2(n['nilai_pakai']), n2(n['ev']), f"{n2(n['ev'])} × {pc(USANG.get(m, 0))} = {n2(n['cad'])}", f"{n2(n['cad'])} − {n2(n['cad0'])} = {n2(n['b_usang'])}"]
        for m in M for n in [INV[t][m]]])
    w(f"Nilai material diterima = {n2(x['beli_mat'])}. Beban penurunan nilai persediaan = {n2(x['b_usang'])}. Persediaan neraca = {n2(x['pers_m'])} − {n2(x['cad'])} = {n2(x['pers'])}.")
    w()
    w(f'### {s_}.3 Subkon, sumber daya, sewa alat, jam orang (K-24, K-25, K-27)')
    tb(['Proyek', 'Biaya material terpasang (Σ pemakaian rencana × harga rata-rata)', 'Subkon (volume × porsi × opname)', 'Sewa alat (Σ volume × jam × porsi sewa × tarif)', 'Jam sumber daya proyek', 'Jam orang proyek', 'Overhead tunda', 'Mobilisasi'],
       [[SR[r], n2(d['bahan']), ' + '.join(f"{q(VOL[t][(r, i)]['vol'])} × {q(SUBKON[(r, i)])} × {n0(OPNAME[(r, i)])}" for i in II if (r, i) in SUBKON and VOL[t][(r, i)]['vol']) + f" = {n2(d['subkon'])}",
         n2(d['sewa']), q(d['jsd'], 4), q(d['jo'], 4), (f"{MINGGU_TUNDA[(r, t)]} × {n0(BIAYA_MINGGU[r])} = {n0(d['tunda'])}" if d['tunda'] else '0'), n0(d['mobil'])]
        for r in RR for d in [DC[t][r]]])
    tb(['Sumber daya', 'Jam tersedia = hari kerja × shift × jam × unit × (1 − henti)', 'Jam dibutuhkan', 'Jam milik sendiri = × (1 − porsi sewa)', 'Utilisasi'],
       [[s, f"{hk} × {SHIFT[s]} × {JAM_SHIFT[s]} × {UNIT_SD[s]} × {q(1 - HENTI.get(s, 0))} = {q(v['tersedia'])}", q(v['butuh'], 4),
         q(v['sendiri'], 4), q(v['util'], 9)] for s in S for v in [SDR[t][s]]])
    w(f"Utilisasi penentu = {q(c_['util_max'], 9)} ({c_['s_max']}). **Faktor serap = min(1; {q(c_['util_max'], 9)} ÷ {q(KAPN)}) = {q(c_['fs'], 9)}**.")
    w()
    w(f'### {s_}.4 SDM dan upah harian/borongan (K-50..K-58)')
    Lg = SD[t]['LANGSUNG']
    w(f"Upah harian = jam orang item berbasis JAM {q(Lg['jo_jam'], 4)} × {n0(TARIF_JAM)} × {q(IUPAH[t])} = {n2(Lg['harian'])}; borongan = (" + ' + '.join(f"{q(v, 4)} × {n0(TARIF_BORONG[i])}" for i, v in Lg['vol_borong'].items()) + f") × {q(IUPAH[t])} = {n2(Lg['borong'])}; jumlah {n2(Lg['upah_hb'])}.")
    w()
    tb(['Kelompok', 'Dasar upah', 'Gaji = orang × dasar × (1 + lembur)', 'Upah harian dan borongan', 'THR', 'Bonus', 'BPJS (Kes + JHT + JKK + JKM + JP)', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'THR akhir', 'Bonus akhir'],
       [[k, n0(d['dasar']), f"{HC[k]} × {n0(d['dasar'])} × {q(1 + LEMBUR.get(k, 0))} = {n0(d['gaji'])}", n2(d['upah_hb']), n2(d['thr']), n2(d['bon']),
         f"{n0(d['kes'])} + {n0(d['jht'])} + {n0(d['jkk'])} + {n0(d['jkm'])} + {n0(d['jp'])} = {n0(d['bpjs'])}", n2(d['tot']),
         f"{n2(d['gaji'] + d['upah_hb'])} × {HBG} ÷ {D} = {n2(d['ug'])}", f"{n0(d['bpjs'])} × {HBB} ÷ {D} = {n2(d['ub'])}",
         f"{n2(d['thr_aw'])} + {n2(d['thr'])} − {n2(d['thr_bayar'])} = {n2(d['thr_ak'])}", f"{n2(d['bon_aw'])} + {n2(d['bon'])} − {n2(d['bon_bayar'])} = {n2(d['bon_ak'])}"]
        for k in K for d in [SD[t][k]]])
    w(f'### {s_}.5 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)')
    tb(['Aset', 'Harga awal', 'Akumulasi awal', 'Capex ke AdP', 'Pindah dari AdP', 'Penyusutan', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a_, n0(d['h_awal']), n2(d['ak_awal']), n0(d['capex']), n0(d['pindah']),
         (f"({n0(d['h'])} − {n0(AS[a_][2])}) ÷ {AS[a_][1]} = {n2(d['peny'])}" if d['peny'] else '0'),
         (f"{n0(d['hasil'])} − ({n0(d['lepas_h'])} − {n2(d['lepas_ak'])}) = {n2(d['laba'])}" if d['lepas_h'] else '0'),
         n0(d['h']), n2(d['ak']), n0(d['adp'])] for a_ in A for d in [FA[t][a_]]])
    ls = LS[t]
    if ls['tambah']:
        w(f"Sewa mulai bulan ini: nilai kini anuitas di muka = {n0(SEWA_BAYAR)} × (1 − (1 + {q(rs)})^−{SEWA_MASA}) ÷ {q(rs)} × (1 + {q(rs)}) = {n2(PV)}. Liabilitas akhir = {n2(PV)} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; bunga 0. Penyusutan hak guna = {n2(PV)} ÷ {SEWA_MASA} = {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}.")
    elif ls['bayar']:
        w(f"Sewa: bunga = {n2(ls['liab_awal'])} × {q(rs)} = {n2(ls['bunga'])}; liabilitas akhir = {n2(ls['liab_awal'])} + {n2(ls['bunga'])} − {n0(SEWA_BAYAR)} = {n2(ls['liab'])}; penyusutan hak guna {n2(ls['peny'])}; aset hak guna akhir {n2(ls['rou'])}; porsi pokok {n2(ls['pokok'])}.")
    else:
        w('Sewa belum mulai: aset hak guna dan liabilitas sewa nol.')
    w()
    pp = PPD[t]
    w(f"Biaya dibayar di muka: amortisasi saldo pembuka = min({n0(O['prepaid'])} ÷ {SISA_MASA_AWAL}; sisa {n0(pp['sisa0'])}) = {n0(pp['am_awal'])}; pembayaran baru {n0(pp['am_baru'])}; saldo akhir = {n0(pp['awal'])} + {n0(pp['bayar'])} − {n0(pp['amort'])} = {n0(pp['akhir'])}. Penyusutan per tujuan: PABRIK {n2(peny_tuj(t, 'PABRIK'))} (ke pool 3), JUAL {n2(peny_tuj(t, 'JUAL'))}, UMUM {n2(peny_tuj(t, 'UMUM'))}.")
    w()
    w(f'### {s_}.6 Pool, alokasi, upah langsung, biaya kontrak (K-29..K-34)')
    bn = {'jo': 'jam orang', 'jsd': 'jam sumber daya', 'ev': 'nilai terpasang', 'luas': 'luas'}
    w('Basis per proyek (' + ' / '.join(SR[r] for r in RR) + '): ' + '; '.join(f"{bn[k_]} {' / '.join(q(c_['bas'][k_][r], 2) for r in RR)} (jumlah {q(c_['tot_b'][k_], 2)})" for k_ in bn) + '.')
    w()
    w('Bagian mengikuti kegiatan (K-29a): ' + '; '.join(f"{g_} {q(POOL_TARIF[g_][ti])} × {q(c_['tot_b'][GERAK_BASIS[g_]], 2)} × {q(I, 9)} = {n2(c_['gerak'][g_])}" for g_ in POOL_TARIF) + f"; jumlah {n2(c_['gerak_tot'])}.")
    w()
    tb(['Pool', 'Nilai (bagian dasar)', 'Variabel', 'Tetap', 'Tetap diserap', 'Tidak terserap'] + [SR[r] for r in RR],
       [[g_, n2(c_['pool'][g_]), n2(c_['var'][g_]), n2(c_['tet'][g_]), n2(c_['serap'][g_]), n2(c_['tet'][g_] - c_['serap'][g_])] + [n2(CO[t][r]['alok'][g_]) for r in RR] for g_ in G]
       + [['**Jumlah**', n2(sum(c_['pool'].values())), n2(sum(c_['var'].values())), n2(sum(c_['tet'].values())), n2(sum(c_['serap'].values())), n2(c_['idle'])] + [n2(CO[t][r]['ovh_alok']) for r in RR]])
    w(f"**Beban kapasitas menganggur = {n2(c_['idle'])}**. Pool 1 = biaya SDM TIDAK_LANGSUNG, pool 2 = STAF_PABRIK, pool 3 = penyusutan PABRIK (register + hak guna); pool 4–10 = dasar × indeks inflasi.")
    w()
    tb(['Proyek', 'Material', 'Upah langsung = SDM LANGSUNG × jam orang ÷ jumlah jam orang', 'Subkon + sewa alat', 'Overhead alokasi', 'Overhead mengikuti kegiatan', 'Tunda + mobilisasi', 'Biaya kontrak'],
       [[SR[r], n2(d['bahan']), f"{n2(Lg['tot'])} × {q(d['jo'], 4)} ÷ {q(c_['jo_tot'], 4)} = {n2(co['upah'])}", n2(d['ss']), n2(co['ovh_alok']),
         n2(co['ovh_gerak']), n0(d['tunda'] + d['mobil']), n2(co['biaya'])] for r in RR for d, co in [(DC[t][r], CO[t][r])]])
    w(f'### {s_}.7 EAC, persentase penyelesaian, pendapatan, kerugian, pemeliharaan (K-14, K-15, K-19b, K-19c)')
    tb(['Proyek', 'Biaya kontrak kum', 'Sisa BL = (anggaran VO − terpasang kum) × (1 + kenaikan)', 'Sisa overhead = anggaran overhead × (1 − progres)', 'EAC', 'POC = min(1; biaya kum ÷ EAC)', 'Pendapatan kum = efektif × POC', 'Pendapatan bulan ini'],
       [[SR[r], f"{n0(k_['biaya_kum0'])} + {n2(k_['biaya'])} = {n2(k_['biaya_kum'])}",
         f"({n0(PR[t][r]['ang_vo'])} − {n0(PR[t][r]['ev_kum'])}) × {q(1 + OVERRUN.get(r, 0))} = {n2(k_['sisa_bl'])}",
         f"{n0(RAP_OVH[r])} × (1 − {q(PR[t][r]['progres'])}) = {n2(k_['sisa_ovh'])}", n2(k_['eac']), q(k_['poc'], 9),
         f"{n2(PR[t][r]['efektif'])} × {q(k_['poc'], 9)} = {n2(k_['pdpt_kum'])}", f"{n2(k_['pdpt_kum'])} − {n2(k_['pdpt_kum0'])} = {n2(k_['pdpt'])}"]
        for r in RR for k_ in [kt[r]]])
    tb(['Proyek', 'Kerugian belum terealisasi = max(0; EAC − efektif) × (1 − POC)', 'Beban kerugian = − saldo lalu', 'Beban pemeliharaan = pendapatan × porsi', 'Perbaikan cacat', 'Provisi pemeliharaan akhir'],
       [[SR[r], f"max(0; {n2(k_['eac'])} − {n2(PR[t][r]['efektif'])}) × (1 − {q(k_['poc'], 9)}) = {n2(k_['rugi'])}", f"{n2(k_['rugi'])} − {n2(k_['rugi0'])} = {n2(k_['b_rugi'])}",
         f"{n2(k_['pdpt'])} × {pc(GARANSI.get(r, 0))} = {n2(k_['b_peml'])}", n0(k_['perbaikan']), f"{n2(k_['peml0'])} + {n2(k_['b_peml'])} − {n0(k_['perbaikan'])} = {n2(k_['peml'])}"]
        for r in RR for k_ in [kt[r]]])
    w(f'### {s_}.8 Termin, uang muka, retensi, aset dan liabilitas kontrak (K-19, K-19a)')
    tb(['Proyek', 'Termin bruto = efektif × porsi', 'Uang muka diterima', 'Pelunasan UM = min(saldo + diterima; bruto × porsi UM)', 'Saldo UM', 'Retensi ditahan', 'Retensi ditagih', 'Saldo retensi', 'Dasar piutang = bruto − pelunasan − ditahan + ditagih', 'Dasar PPN = UM + bruto − pelunasan', 'Posisi neto = lalu + pendapatan − bruto', 'Aset / liabilitas kontrak'],
       [[SR[r], f"{n2(PR[t][r]['efektif'])} × {pc(TERMIN[r][ti])} = {n2(k_['bruto'])}", n2(k_['um_terima']),
         f"min({n2(k_['um0'] + k_['um_terima'])}; {n2(k_['batas_um'])}) = {n2(k_['pot_um'])}" + (' (mengikat)' if k_['mengikat'] else ''), n2(k_['um']),
         n2(k_['ret_tahan']), n2(k_['ret_tagih']), n2(k_['ret']), n2(k_['tagih']), n2(k_['dasar_ppn']),
         f"{n2(k_['neto0'])} + {n2(k_['pdpt'])} − {n2(k_['bruto'])} = {n2(k_['neto'])}", f"{n2(k_['aset_k'])} / {n2(k_['liab_k'])}"]
        for r in RR for k_ in [kt[r]]])
    w(f'### {s_}.9 Laba rugi (K-16, K-18, K-37, K-40..K-45, K-100, K-83..K-87)')
    w('- Pendapatan per kelas pemilik: ' + '; '.join(f"{c} {n2(x['pdpt_c'][c])}" for c in C) + f". **Pendapatan bersih = {n2(x['pend'])}**.")
    w(f"- **Beban pokok penjualan** = biaya kontrak {n2(x['biaya_kontrak'])} + pemeliharaan {n2(x['b_peml'])} + kerugian kontrak {n2(x['b_rugi'])} + menganggur {n2(x['idle'])} + varians 0 + penurunan nilai persediaan {n2(x['b_usang'])} = **{n2(x['hpp'])}**.")
    w('- Beban tender dan jaminan (K-18) = ' + '; '.join(f"{c} ({n0(DITAWAR[c][ti])} + {n0(DILEWATI[c][ti])}) × {pc(TELAAH[c])} + {n0(DITAWAR[c][ti])} × {pc(WIN[c])} × {pc(TAWAL[c])} = {n2(x['tender_c'][c])}" for c in DITAWAR) + f"; jumlah {n2(x['tender'])}.")
    w(f"- Komisi = {n2(x['pdpt_c'][PP_])} × {pc(KOMISI_PCT[PP_])} = {n2(x['komisi'])}; promosi = {n0(PROMOSI)} × {q(I, 9)} = {n2(x['promosi'])}; listing {n0(x['listing'])}; pengiriman 0 (K-40); cadangan kerugian piutang akhir {n2(sum(x['ckpn'].values()))} − awal {n2(x['ckpn0'])} = {n2(x['bck'])}.")
    w(f"- **Beban penjualan** = {n2(x['komisi'])} + {n2(x['promosi'])} + {n0(x['listing'])} + SDM JUAL {n2(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n2(x['peny_jual'])} + {n2(x['bck'])} + tender {n2(x['tender'])} = **{n2(x['bj'])}**.")
    w(f"- Beban umum tunai = {n0(sum(GA.values()))} × {q(I, 9)} = {n2(x['ga_tot'])}. **Beban umum** = {n2(x['ga_tot'])} + SDM UMUM {n2(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n2(x['peny_umum'])} + imbalan {n0(IMBAL)} + amortisasi dibayar di muka {n0(PPD[t]['amort'])} + biaya bersama {n0(x['bersama'])} = **{n2(x['bu'])}**.")
    w(f"- **Lain-lain** = laba pelepasan {n2(x['laba_lepas'])} + lain-lain {n0(LAIN_LAIN.get(t, 0))} − provisi {n0(x['prov_b'])} = **{n2(x['lain'])}**.")
    w(f"- **Laba usaha** = {n2(x['pend'])} − {n2(x['hpp'])} − {n2(x['bj'])} − {n2(x['bu'])} + {n2(x['lain'])} = **{n2(x['ebit'])}**. Penyusutan total = register {n2(x['peny_reg'])} + hak guna {n2(LS[t]['peny'])} = {n2(x['peny_tot'])}; EBITDA {n2(x['ebitda'])}.")
    w(f"- Beban keuangan = {n0(x['ki0'])} × {pc(BUNGA['kredit investasi'])} ÷ 12 = {n2(x['bunga_ki'])} + {n2(x['rk0'])} × {pc(BUNGA['rekening koran'])} ÷ 12 = {n2(x['bunga_rk'])} + bunga sewa {n2(LS[t]['bunga'])} − pendapatan bunga {n0(PDPT_BUNGA)} = **{n2(x['keu'])}**. **Laba sebelum pajak = {n2(x['lsp'])}**.")
    w(f"- PPh: dasar kumulatif {n2(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])} − rugi fiskal 0 = {n2(x['pkp'])}; PPh tahun berjalan = max(0; itu) × {pc(TPPH)} = {n2(x['pph_ytd'])}; beban pajak kini = {n2(x['pph_ytd'])} − {n2(x['pph_ytd0'])} = **{n2(x['pph'])}**. Pajak tangguhan = {n0(x['pt0'])} − ({n0(x['pt'])}) = {n0(x['b_pt'])}" + (' (saldo negatif mengurangi jumlah aset, K-85).' if x['pt'] < 0 else '.'))
    w(f"- **Laba bersih** = {n2(x['lsp'])} − {n2(x['pph'])} − {n0(x['b_pt'])} = **{n2(x['lb'])}**. OCI {n0(x['oci'])}; laba komprehensif {n2(x['lb'] + x['oci'])}.")
    w()
    w(f'### {s_}.10 PPN, PPh, modal kerja (K-80..K-96)')
    w('- PPN keluaran = (' + ' + '.join(f"{n2(x['dasar_ppn_c'][c])} × {pc(PKENA[c])}" for c in C) + f") × {pc(TPPN)} = {n2(x['ppn_k'])}.")
    w(f"- Pembelian engine = material diterima {n2(x['beli_mat'])} + subkon dan sewa alat {n2(x['ss_tot'])} = {n2(x['beli_engine'])}. Overhead tunai engine (pool 4–10 + bertarif) = {n2(x['pool_tunai'])}. Dasar non-bahan = {n2(x['ga_tot'])} + {n2(x['pool_tunai'])} + 0 + {n2(x['promosi'])} + {n0(x['listing'])} + {n2(x['tender'])} = {n2(x['dasar_lain'])}.")
    w(f"- PPN masukan = ({n2(x['beli_engine'])} + {n2(x['dasar_lain'])} + capex {n0(x['capex'])}) × {pc(TPPN)} × {pc(PMASUK)} = {n2(x['ppn_m'])}. Setoran = {n2(x['setor'])}. **Saldo PPN** = {n2(x['ppn_awal'])} + {n2(x['ppn_k'])} − {n2(x['ppn_m'])} − {n2(x['setor'])} = **{n2(x['ppn_akhir'])}**.")
    w(f"- **Utang PPh** = {n2(x['pph_awal'])} + {n2(x['pph'])} − {n0(PPH25)} − {n0(x['pph29'])} = **{n2(x['pph_akhir'])}**" + (' (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84, K-96).' if x['pph_akhir'] < 0 else '.'))
    w('- Piutang = dasar piutang × (1 + porsi kena PPN × PPN) × hari ÷ hari kalender: ' + '; '.join(f"{c} {n2(x['tagih_c'][c])} × {q(1 + PKENA[c] * TPPN)} × {DSO[c]} ÷ {D} = {n2(x['piut'][c])}" for c in C) + f"; cadangan {n2(sum(x['ckpn'].values()))}.")
    w(f"- Utang usaha = {n2(x['beli_engine'])} × {q(1 + TPPN * PMASUK)} × {DPO_B} ÷ {D} = {n2(x['ub'])}. Utang lain = {n2(x['dasar_lain'])} × {q(1 + TPPN * PMASUK)} × {DPO_L} ÷ {D} = {n2(x['ul'])}. Akrual = ({n2(x['ga_tot'])} + {n2(x['pool_tunai'])}) × {HAKR} ÷ {D} = {n2(x['akr'])}. Imbalan kerja = {n0(x['imb0'])} + {n0(IMBAL)} − {n0(PESANGON.get(t, 0))} + {n0(x['ukur'])} = {n0(x['imb'])}. Provisi umum = {n0(x['prov0'])} + {n0(x['prov_b'])} − {n0(x['prov_p'])} = {n0(x['prov'])}.")
    w(f"- **Aset modal kerja** = piutang {n2(sum(x['piut'].values()))} − cadangan {n2(sum(x['ckpn'].values()))} + persediaan {n2(x['pers'])} + aset kontrak {n2(x['aset_k'])} + retensi {n2(x['ret'])} + uang muka pemasok {n0(x['umpk'])} + dibayar di muka {n0(x['prepaid'])} = **{n2(x['mka'])}**.")
    w(f"- **Liabilitas modal kerja** = utang usaha {n2(x['ub'])} + utang lain {n2(x['ul'])} + akrual {n2(x['akr'])} + THR {n2(x['thr'])} + gaji {n2(x['ug'])} + BPJS {n2(x['ubp'])} + bonus {n2(x['bon'])} + imbalan {n0(x['imb'])} + PPh {n2(x['pph_akhir'])} + PPN {n2(x['ppn_akhir'])} + provisi {n0(x['prov'])} + liabilitas kontrak {n2(x['liab_k'])} + uang muka kontrak {n2(x['umk'])} + provisi pemeliharaan {n2(x['peml'])} + provisi kerugian {n2(x['rugi'])} = **{n2(x['mkl'])}**.")
    w()
    w(f'### {s_}.11 Arus kas dan rekening koran (K-103, K-71)')
    w(f"- **Operasi** = {n2(x['lb'])} + penyusutan {n2(x['peny_tot'])} + pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n2(x['laba_lepas'])} − (aset MK {n2(x['mka'])} − {n2(x['mka0'])}) + (liabilitas MK {n2(x['mkl'])} − {n2(x['mkl0'])}) − pengukuran kembali {n0(x['ukur'])} = **{n2(x['op'])}**.")
    w(f"- **Investasi** = hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} = **{n0(x['inv'])}**. **Pendanaan sebelum rekening koran** = {n0(x['cair'])} − {n0(x['angs'])} − pokok sewa {n2(LS[t]['pokok'])} − dividen {n0(x['div'])} = **{n2(x['fin0'])}**.")
    if x['rv'] > 0: ket = f"di bawah kas minimum {n0(KAS_MIN)}: ditarik min({n2(KAS_MIN - x['kas_pre'])}; sisa plafon {n2(x['sisa_plafon'])}) = {n2(x['rv'])}"
    elif x['rv'] < 0: ket = f"di atas kas minimum: dilunasi min({n2(x['kas_pre'] - KAS_MIN)}; saldo {n2(x['rk0'])}) = {n2(-x['rv'])}"
    else: ket = 'tidak ada penarikan atau pelunasan (saldo rekening koran nol dan kas di atas minimum)'
    w(f"- Kas sebelum rekening koran = {n2(x['kas0'])} + {n2(x['op'])} + {n0(x['inv'])} + {n2(x['fin0'])} = {n2(x['kas_pre'])}; {ket}. **Pendanaan** = {n2(x['fin'])}; arus kas bersih {n2(x['op'] + x['inv'] + x['fin'])}; **kas akhir {n2(x['kas'])}**. Uji kas metode langsung: kas akhir {n2(x['kas_langsung'])} (selisih {n2(x['kas'] - x['kas_langsung'])}).")
    w()
    w(f'### {s_}.12 Neraca (K-102)')
    w(f"- **Jumlah aset** = kas {n2(x['kas'])} + aset MK {n2(x['mka'])} + aset tetap ({n0(x['fa_h'])} − {n2(x['fa_ak'])}) + AdP {n0(x['adp'])} + hak guna {n2(x['rou'])} + pajak tangguhan {n0(x['pt'])} = **{n2(x['aset'])}**.")
    w(f"- **Jumlah liabilitas** = liabilitas MK {n2(x['mkl'])} + kredit investasi {n0(x['ki'])} + rekening koran {n2(x['rk'])} + liabilitas sewa {n2(x['liab_sewa'])} = **{n2(x['liab'])}**.")
    w(f"- **Ekuitas** = modal {n0(x['modal'])} + saldo laba ({n2(x['sl0'])} + {n2(x['lb'])} − {n0(x['div'])} = {n2(x['sl'])}) + OCI {n0(x['akum_oci'])} = **{n2(x['ek'])}**. Aset − liabilitas − ekuitas = {n2(x['aset'] - x['liab'] - x['ek'])}.")
    w()

w('## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)')
w()
kc = list(csv.DictReader(open(OUT + '/kunci.csv', encoding='utf-8')))
lab = {r['id']: r['label_id'] for r in csv.DictReader(open(OUT + '/POS-LAPORAN.csv', encoding='utf-8'))}
kv = {(r['pos'], r['periode']): int(r['nilai']) for r in kc}
tb(['Pos', 'Label', 'Januari', 'Februari', 'Maret'], [[p, lab[p]] + [n0(kv[(p, t)]) for t in T] for p in lab])
w('Baris `AKUN:` di `kunci.csv`: akun neraca = saldo akhir, akun laba rugi = kumulatif sejak Januari; debit positif, kredit negatif. Jumlah semua baris `AKUN:` (tanpa `IDLE`, yang merupakan reklasifikasi) − saldo laba pembuka + dividen kumulatif = 0 tiap bulan (diuji).')
w()
w('## 7. Pemeriksaan identitas (semua harus nol)')
w()
pr = periksa()
names = []
for t, nm, v in pr:
    if nm not in names: names.append(nm)
d_ = {(t, nm): v for t, nm, v in pr}
tb(['Identitas', 'Januari', 'Februari', 'Maret'], [[nm] + [q(d_[(t, nm)]) for t in T] for nm in names])
w('## 8. Bukti syarat skenario bagian P')
w()
k1, k2, k3 = (KT[t] for t in T)
ev = [
 ('1', f"3 bulan BP; 4 proyek, 5 item, 4 kelas, 8 material, 4 sumber daya, 10 pool; libur {tri([LIBUR[t] for t in T])}; hari piutang {', '.join(f'{c} {DSO[c]}' for c in C)}."),
 ('2a', f"Gedung dan sipil jalan berjalan dengan saldo awal kumulatif tidak nol (tabel saldo pembuka engine)."),
 ('2b', 'MEP ditandatangani 2027-01 (uang muka 20%), design and build 2027-02 (uang muka 15%); saldo awal keduanya nol.'),
 ('2c', 'Nilai kontrak langsung: sipil jalan, design and build. RAB dengan markup dan potongan: gedung (12%, 3%), MEP (18%, 2%).'),
 ('2d', f"Sipil jalan: serah terima akhir 2027-03, retensi awal {n0(E0[SJ]['ret'])}, termin Maret {pc(TERMIN[SJ][2])}; retensi ditagih Maret {n2(k3[SJ]['ret_tagih'])}."),
 ('3', 'Anggaran overhead tidak nol di semua proyek; harga upah/alat berbeda (sipil jalan: persiapan alat 70.000, pekerjaan luar upah 28.000 alat 70.000; MEP: pondasi upah 700.000, mekanikal upah 45.000 alat 12.000). Semua isian K-10/K-11 periode `*`.'),
 ('4', f"VO gedung Januari dan Februari; harga VO kosong di gedung (memakai harga kontrak); MEP × mekanikal 150.000 lawan harga kontrak {q(HK[(MEP, ME)], 2)}; porsi sah 50% (gedung Januari) dan 80% (MEP Maret); saldo awal VO sah 300.000.000 dan volume VO kumulatif 60."),
 ('5', f"Kurva S berbeda antarbulan dan antaritem; sipil jalan Maret tanpa volume, luas 3.000; kenaikan biaya sisa gedung {pc(OVERRUN[GD])}."),
 ('6', f"Gedung: EAC − efektif = {' / '.join(n2(KT[t][GD]['eac'] - PR[t][GD]['efektif']) for t in T)} dengan POC < 1; beban kerugian {' / '.join(n2(KT[t][GD]['b_rugi']) for t in T)}; saldo awal provisi {n0(E0[GD]['rugi'])}. Proyek lain EAC di bawah efektif."),
 ('7', f"Termin tidak nol di 4 proyek; nol di sipil jalan Februari, MEP Januari, design and build Januari–Februari. Akhir Maret aset kontrak: gedung {n2(k3[GD]['aset_k'])}, MEP {n2(k3[MEP]['aset_k'])}, design and build {n2(k3[DB]['aset_k'])}; liabilitas kontrak sipil jalan {n2(k3[SJ]['liab_k'])} (berpindah tanda dari aset di Februari)."),
 ('8', f"Gedung Januari: saldo + diterima {n0(k1[GD]['um0'])} < bruto × porsi {n2(k1[GD]['batas_um'])} (mengikat); MEP Februari tidak mengikat ({n2(k2[MEP]['um0'])} > {n2(k2[MEP]['batas_um'])})."),
 ('9', 'Retensi 5% di semua proyek.'),
 ('10', 'Porsi pemeliharaan tidak nol di gedung, sipil jalan, MEP; cacat sipil jalan Februari dan Maret; provisi awal sipil jalan 450.000.000.'),
 ('11', f"Semua material berkoefisien; pemakaian berbeda antarbulan; waste nol di kayu dan cat; aspal diterima nol di Januari dan Februari (stok awal {n0(STOK0[ASP])} > pemakaian + target)."),
 ('12', f"Kayu dan bekisting: porsi usang 5%, cadangan awal 4.000.000 ≠ {n0(O['pers'][KAY])} × 5%; cat: 2%, cadangan awal 300.000."),
 ('13', 'Subkon gedung × arsitektur (BORONG) 40%, MEP × arsitektur (BORONG) 30%, sipil jalan × pondasi (JAM) 25%, dengan harga opname.'),
 ('14', f"Setiap sumber daya punya jam per satuan pada item bervolume; waktu henti alat gali 10%, alat angkat 5%; sewa di alat gali, alat angkat, perancah; sumber daya penentu Januari dan Februari = perancah (disewa 20%); shift 2 di alat gali."),
 ('15', f"Faktor serap {' / '.join(q(CO[t]['_']['fs'], 6) for t in T)}; beban menganggur {' / '.join(n2(CO[t]['_']['idle']) for t in T)}."),
 ('16', 'JAM: pondasi, pekerjaan luar; BORONG: persiapan, arsitektur; BULANAN: mekanikal — semua dengan jam orang tidak nol; tarif jam dan borongan tidak nol; orang LANGSUNG/TIDAK_LANGSUNG/STAF_PABRIK 60/24/18.'),
 ('17', 'Tarif utilitas lapangan di tiga bulan; pemeliharaan alat Januari–Februari, kosong Maret; uji mutu Februari–Maret. Dasar tujuh pool tunai tidak nol; porsi variabel hanya pool 1, 5, 6, 10.'),
 ('18', 'Luas tidak nol di 4 proyek (design and build mulai Februari); porsi basis berbeda (lihat baris basis per bulan).'),
 ('19', 'Keterlambatan gedung Februari–Maret; mobilisasi design and build Februari, demobilisasi sipil jalan Maret.'),
 ('20', 'Tender pemilik swasta dan pemerintah: semua isian tidak nol (pemerintah Februari penawaran 0, Maret dilewati 0).'),
 ('21', 'Inflasi tiap bulan; kenaikan upah 6% Januari.'),
 ('22', 'Porsi bersama 1; K-17 kosong; ongkos kirim dan uang muka pelanggan kosong; komisi pengembang properti 1%.'),
 ('23', 'L1.17 kosong; neraca pembuka seimbang (§2); aset/liabilitas kontrak pembuka selaras; alat milik sendiri di register bertujuan PABRIK.'),
 ('24', f"Utang PPh lebih bayar Februari {n2(R['2027-02']['pph_akhir'])} dan Maret {n2(R['2027-03']['pph_akhir'])}, tetap di liabilitas modal kerja. Saldo PPN selalu kurang bayar. Pajak tangguhan Maret −4.000.000 mengurangi jumlah aset."),
]
tb(['Syarat', 'Bukti'], ev)
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
