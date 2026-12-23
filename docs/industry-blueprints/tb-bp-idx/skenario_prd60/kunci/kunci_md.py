# Membangkitkan KUNCI.md PRD-60 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_prd60/kunci/hitung.py').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n0(x): return fmt(x, 0)
def q(x, d=6):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    s = f"{float(x):,.{d}f}".rstrip('0').rstrip('.')
    return s.replace(',', '_').replace('.', ',').replace('_', '.')
def pc(x): return q(F(x) * 100, 4) + '%'
NB = {T[0]: 'Januari', T[1]: 'Februari', T[2]: 'Maret'}
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def tri(vs, f=n0): return ' / '.join(f(v) for v in vs)
SR = {RR[0]: 'SER', RR[1]: 'HAN', RR[2]: 'PJ'}

w('# KUNCI PRD-60: dirgantara dan pertahanan, kontrak produksi serial, sistem pertahanan, purna jual (REKAAN)')
w()
w('Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-60 dan `masukan/` apa adanya, tanpa melihat rumus registry, paket, atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan kontrak: SER = kontrak produksi serial, HAN = kontrak sistem pertahanan, PJ = kontrak purna jual dan perawatan. Skrip: `/home/claude/skenario_prd60/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah produsen dirgantara dan pertahanan rekaan menjalankan tiga kontrak. **Produksi serial** (pelanggan komersial dan ekspor, ditandatangani Oktober 2025, harga Rp 52 miliar) sudah sekitar 43% selesai; sebagian produksi dan integrasi disubkontrakkan. **Sistem pertahanan** (pelanggan pemerintah, April 2025, harga nominal Rp 30 miliar) terlambat: perkiraan keterlambatan 30 hari di Januari dan 40 hari mulai Februari, sehingga denda (0,1% per hari, batas 5%) mengurangi harga kontrak menjadi Rp 29,1 miliar lalu Rp 28,8 miliar; penurunan harga atas pekerjaan masa lalu diakui sekaligus di bulan perubahan; ada overhead keterlambatan Februari dan Maret. **Purna jual dan perawatan** (pelanggan pemerintah, Rp 11 miliar) ditandatangani Januari 2027 dengan uang muka 20%, dimobilisasi Januari, dan diserahterimakan akhir Maret 2027 sehingga retensinya ditagih Maret.')
w()
w('Bahan elektronik dan avionik dibeli dalam dolar dengan kurs bulan itu; suku cadang punya cadangan usang 3%. Sebagian biaya SDM tidak langsung dan staf program (15%) dikapitalisasi sebagai aset pengembangan dan diamortisasi 60 bulan mulai bulan kapitalisasi. Januari utilisasi mesin di bawah kapasitas normal sehingga ada beban kapasitas menganggur; Februari dan Maret faktor serap 1. Bonus dibayar Februari, THR Maret; sel uji getaran baru siap pakai Februari, sewa hanggar dimulai Februari, kendaraan operasional pabrik dijual Maret; dividen Maret membuat kas turun ke kas minimum dan rekening koran ditarik.')
w()
w('## 2. Angka masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah', 'Kurs'],
   [[NB[t], DAYS[t], q(HK[t]), q(IINF[t], 9), q(IUPAH[t]), n0(g('L1.1.KURS', t))] for t in T])
tb(['Kontrak', 'Kelompok', 'TTD', 'Serah akhir', 'Harga nominal', 'Hari terlambat J/F/M', 'Denda per hari', 'Batas', 'Uang muka', 'Retensi', 'Garansi', 'Kelebihan biaya sisa', 'Termin J/F/M', 'Overhead anggaran', 'Luas'],
   [[SR[r], PEMILIK[r], s_('L3.PRD60.BULAN_TTD', r=r), s_('L3.PRD60.BULAN_SERAH', r=r), n0(g('L3.PRD60.HARGA_NOMINAL', r=r)),
     tri([DEN[t][r]['hari'] for t in T]), pc(g('L3.PRD60.TARIF_DENDA_HARI', r=r)), pc(g('L3.PRD60.BATAS_DENDA', r=r)),
     pc(g('L3.PRD60.UM_KONTRAK', r=r)), pc(g('L3.PRD60.RETENSI_KONTRAK', r=r)), pc(g('L3.PRD60.GARANSI_KONTRAK', r=r)),
     pc(g('L3.PRD60.OVERRUN_KONTRAK', r=r)), tri([g('L3.PRD60.TERMIN_KONTRAK', t, r=r) for t in T], pc),
     n0(g('L3.PRD60.OVERHEAD_ANGGARAN', r=r)), n0(g('L2.E7.LUAS_LOKASI', r=r))] for r in RR])
t0 = T[0]
tb(['Kontrak', 'Item', 'Volume', 'Bahan anggaran/sat', 'Jam orang anggaran/sat', 'Alat anggaran/sat', 'Biaya langsung anggaran/sat', 'Anggaran BL', 'Kurva J/F/M', 'Subkon', 'Harga subkon'],
   [[SR[r], i, n0(g('L3.PRD60.VOL_ITEM', r=r, i=i)), n0(BAHAN_U[t0][i]), n0(g('L3.PRD60.JAM_ANGGARAN_UNIT', r=r, i=i)),
     n0(g('L3.PRD60.ALAT_ANGGARAN_UNIT', r=r, i=i)), n0(BL_U[t0][(r, i)]), n0(ANG_BL[t0][(r, i)]),
     tri([g('L3.PRD60.KURVA_PENYELESAIAN', t, r=r, i=i) for t in T], pc), pc(g('L3.PRD60.PORSI_SUBKON_RI', r=r, i=i)),
     n0(g('L3.PRD60.HARGA_SUBKON_RI', r=r, i=i))] for r in RR for i in II])
w('Biaya bahan anggaran per satuan produksi dan integrasi = ' + ' + '.join(
    f"{q(g('L3.PRD60.KOEF_BAHAN', i=II[1], m=m))} × {n0(g('L3.PRD60.HARGA_ANGGARAN_BAHAN', m=m))}" for m in M) + f' = {n0(BAHAN_U[t0][II[1]])}. Item lain tanpa bahan. Basis upah: ' + '; '.join(f'{i} {BASIS[i]}' for i in II) + '. Jam orang per satuan (jam): ' + '; '.join(f"{i} {q(g('L3.PRD60.JAM_ORANG_ITEM', i=i))}" for i in II) + f". Tarif jam harian Rp {n0(g('L1.9.TARIF_JAM_HARIAN'))}.")
w()
tb(['Bahan', 'Harga lokal J/F/M', 'Harga USD J/F/M', 'Selisih pakai', 'Hari persediaan', 'Stok awal', 'Saldo awal Rp', 'Porsi usang', 'Cadangan awal'],
   [[m, tri([g('L3.PRD60.HARGA_LOKAL_M', t, m=m) for t in T]), tri([g('L3.PRD60.HARGA_USD_M', t, m=m) for t in T]),
     pc(g('L3.PRD60.SELISIH_PAKAI_M', m=m)), n0(g('L3.PRD60.DIO_BAHAN_M', m=m)), n0(sa('L2.E7.STOK_UNIT', m=m)),
     n0(sa('L2.E7.SALDO_MATERIAL', m=m)), pc(g('L3.PRD60.USANG_BAHAN_M', m=m)), n0(sa('L2.E7.CAD_USANG_BAHAN', m=m))] for m in M])
w(f"Kurs pencatatan (memo) {n0(g('L3.PRD60.KURS_CATAT'))}.")
w()
tb(['Sumber daya', 'Unit', 'Shift', 'Jam/shift', 'Henti', 'Porsi sewa', 'Tarif sewa/jam', 'Jam per satuan item'],
   [[s, q(g('L3.PRD60.UNIT_ALAT', s=s)), q(g('L3.PRD60.SHIFT_ALAT', s=s)), q(g('L3.PRD60.JAM_SHIFT_ALAT', s=s)), pc(g('L3.PRD60.HENTI_ALAT', s=s)),
     pc(g('L3.PRD60.PORSI_SEWA_ALAT', s=s)), n0(g('L3.PRD60.TARIF_SEWA_ALAT', s=s)),
     '; '.join(f"{i} {q(g('L3.PRD60.JAM_ALAT_ITEM', i=i, s=s))}" for i in II if g('L3.PRD60.JAM_ALAT_ITEM', i=i, s=s))] for s in S])
tb(['No', 'Pool', 'Dasar (Des 2026)', 'Tarif J/F/M', 'Porsi variabel', 'Basis'],
   [[j + 1, g_, n0(g(POOL_DASAR_ID[g_])) if g_ in POOL_DASAR_ID else 'dihitung',
     tri([g(POOL_TARIF_ID[g_], t) for t in T], q) if g_ in POOL_TARIF_ID else '-', pc(g('L2.E7.POOL_VAR_PCT', g=g_)),
     {'jo': 'jam orang', 'jsd': 'jam sumber daya', 'ev': 'nilai terpasang', 'luas': 'luas'}[POOL_BASIS[g_]]] for j, g_ in enumerate(G)])
w(f"Utilisasi normal {pc(g('L3.PRD60.KAP_NORMAL_PABRIK'))}; porsi biaya bersama {q(PB[t0])}; porsi kapitalisasi pengembangan {pc(KAP[t0])}; masa amortisasi {q(MASA_AM[t0])} bulan.")
w()
tb(['Kelompok', 'Orang', 'Gaji pokok + tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus', 'Utang THR awal', 'Utang bonus awal', 'Utang gaji awal', 'Utang BPJS awal'],
   [[k, q(SD[t0][k]['hc']), n0(g('L1.9.GAJI_POKOK', k=k) + g('L1.9.TUNJANGAN', k=k)), pc(g('L1.9.LEMBUR_PCT', k=k)),
     q(g('L1.9.FAKTOR_THR', k=k)), q(g('L1.9.FAKTOR_BONUS', k=k)), n0(O['thr'][k]), n0(O['bonus'][k]), n0(O['gaji'][k]), n0(O['bpjs'][k])] for k in K])
w('Lapis umum lain (aset tetap, sewa, biaya dibayar di muka, pinjaman, pajak, modal kerja) persis seperti `masukan/isian.csv` dan `saldo_awal.csv`; nilainya muncul di langkah hitung di bawah.')
w()

w('## 3. Langkah hitung per bulan')
for ti, t in enumerate(T):
    x = R[t]; c_ = CO[t]['_']; kt = KT[t]; kd = KAPDEV[t]
    w(); w(f'### {NB[t]} {t}'); w()
    w('**Denda dan nilai kontrak (K-11).** ' + '; '.join(
        f"{SR[r]}: min({pc(DEN[t][r]['batas'])}; {q(DEN[t][r]['hari'])} × {pc(DEN[t][r]['tarif'])}) = {pc(DEN[t][r]['pct'])} × {n0(DEN[t][r]['nom'])} = denda {n0(DEN[t][r]['denda'])}; nilai kontrak {n0(NK[t][r])}" for r in RR) + '.')
    w()
    w('**Volume, progres (K-13).**')
    tb(['Kontrak', 'Volume terpasang per item', 'Nilai terpasang', 'Kumulatif', 'Anggaran BL', 'Progres'],
       [[SR[r], '; '.join(f'{i} {q(VOL[t][(r, i)])}' for i in II), n0(PR[t][r]['ev']), f"{n0(PR[t][r]['ev0'])} + {n0(PR[t][r]['ev'])} = {n0(PR[t][r]['ev_kum'])}",
         n0(PR[t][r]['ang_vo']), q(PR[t][r]['progres'], 8)] for r in RR])
    w('**Bahan (K-20..K-23).**')
    tb(['Bahan', 'Pemakaian rencana', 'Target stok', 'Diterima', 'Harga beli', 'Harga rata-rata', 'Saldo Rp', 'Cadangan', 'Efek kurs memo'],
       [[m, q(n['pakai']), f"{q(n['pakai_n'])} × {q(n['dio'])} ÷ {DAYS[t]} = {q(n['target'])}", f"max(0; {q(n['pakai'])} + {q(n['target'])} − {q(n['su'])}) = {q(n['beli'])}",
         f"{n0(n['lok'])} + {n0(n['usd'])} × {n0(n['kurs'])} = {n0(n['harga'])}", f"({n0(n['sv'])} + {n0(n['beli_rp'])}) ÷ ({q(n['su'])} + {q(n['beli'])}) = {q(n['avg'], 2)}",
         n0(n['ev']), n0(n['cad']), n0(n['kurs_memo'])] for m in M for n in [INV[t][m]]])
    w('**Sumber daya (K-25).** ' + '; '.join(
        f"{s}: tersedia {q(SDR[t][s]['tersedia'])} jam, dibutuhkan {q(SDR[t][s]['butuh'])}, milik sendiri {q(SDR[t][s]['sendiri'])}, utilisasi {q(SDR[t][s]['util'], 8)}" for s in S)
      + f". Faktor serap = min(1; {q(c_['util_max'], 8)} ÷ {q(g('L3.PRD60.KAP_NORMAL_PABRIK', t))}) = {q(c_['fs'], 8)}.")
    w()
    Lg = SD[t]['LANGSUNG']
    w('**SDM (K-51..K-58).**')
    tb(['Kelompok', 'Dasar upah', 'Gaji', 'Upah harian', 'THR', 'Bonus', 'BPJS', 'Jumlah'],
       [[k, n0(SD[t][k]['dasar']), n0(SD[t][k]['gaji']), n0(SD[t][k]['upah_hb']), n0(SD[t][k]['thr']), n0(SD[t][k]['bon']),
         n0(SD[t][k]['bpjs']), n0(SD[t][k]['tot'])] for k in K])
    w(f"Upah harian = jam orang item JAM {q(Lg['jo_jam'])} × {n0(g('L1.9.TARIF_JAM_HARIAN', t))} × {q(IUPAH[t])} = {n0(Lg['harian'])}. "
      f"Kapitalisasi pengembangan (K-29b) = tenaga tidak langsung {n0(kd['sdm_tl'])} × {pc(KAP[t])} = {n0(kd['kap_tl'])} + staf {n0(kd['sdm_sp'])} × {pc(KAP[t])} = {n0(kd['kap_sp'])}, jumlah {n0(kd['kap'])}; amortisasi = kapitalisasi s.d. bulan ini ÷ {q(MASA_AM[t])} = {n0(kd['amort'])}; saldo {n0(kd['saldo0'])} + {n0(kd['kap'])} − {n0(kd['amort'])} = {n0(kd['saldo'])}.")
    w()
    w('**Pool (K-29..K-32).**')
    tb(['Pool', 'Nilai (dasar)', 'Bertarif', 'Variabel', 'Tetap', 'Tetap terserap', 'Basis total'],
       [[g_, n0(c_['pool'][g_]), n0(c_['gerak'].get(g_, 0)), n0(c_['var'][g_]), n0(c_['tet'][g_]), n0(c_['serap'][g_]),
         q(c_['tot_b'][POOL_BASIS[g_]])] for g_ in G])
    w(f"Beban kapasitas menganggur = {n0(sum(c_['tet'].values()))} − {n0(sum(c_['serap'].values()))} = {n0(c_['idle'])}.")
    w()
    w('**Biaya kontrak, EAC, pendapatan (K-14, K-15, K-34).**')
    tb(['Kontrak', 'Bahan', 'Upah langsung', 'Subkon + sewa', 'Overhead kontrak', 'Tunda + mobilisasi', 'Biaya kontrak', 'Biaya kum', 'Sisa BL', 'Sisa overhead', 'EAC', 'POC', 'Pendapatan kum', 'Pendapatan bulan'],
       [[SR[r], n0(DC[t][r]['bahan']), n0(CO[t][r]['upah']), n0(DC[t][r]['ss']), n0(CO[t][r]['ovh']), n0(DC[t][r]['tunda'] + DC[t][r]['mobil']),
         n0(k_['biaya']), n0(k_['biaya_kum']), n0(k_['sisa_bl']), n0(k_['sisa_ovh']), n0(k_['eac']), q(k_['poc'], 8),
         f"{n0(PR[t][r]['efektif'])} × POC = {n0(k_['pdpt_kum'])}", f"{n0(k_['pdpt_kum'])} − {n0(k_['pdpt_kum0'])} = {n0(k_['pdpt'])}"] for r in RR for k_ in [kt[r]]])
    w('**Termin, uang muka, retensi, posisi kontrak (K-19, K-19a..c).**')
    tb(['Kontrak', 'Termin bruto', 'UM diterima', 'Pelunasan UM', 'Saldo UM', 'Retensi ditahan', 'Retensi ditagih', 'Saldo retensi', 'Dasar piutang', 'Dasar PPN', 'Posisi neto', 'Beban garansi', 'Perbaikan', 'Provisi garansi'],
       [[SR[r], n0(k_['bruto']), n0(k_['um_terima']), f"min({n0(k_['um0'] + k_['um_terima'])}; {n0(k_['batas_um'])}) = {n0(k_['pot_um'])}", n0(k_['um']),
         n0(k_['ret_tahan']), n0(k_['ret_tagih']), n0(k_['ret']), n0(k_['tagih']), n0(k_['dasar_ppn']),
         f"{n0(k_['neto0'])} + {n0(k_['pdpt'])} − {n0(k_['bruto'])} = {n0(k_['neto'])}", n0(k_['b_peml']), n0(k_['perbaikan']), n0(k_['peml'])] for r in RR for k_ in [kt[r]]])
    w('**Laba rugi (K-100).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Pendapatan bersih', ' + '.join(n0(kt[r]['pdpt']) for r in RR), n0(x['pend'])],
        ['Beban pokok', f"biaya kontrak {n0(x['biaya_kontrak'])} + garansi {n0(x['b_peml'])} + rugi kontrak {n0(x['b_rugi'])} + menganggur {n0(x['idle'])} + usang {n0(x['b_usang'])}", n0(x['hpp'])],
        ['Beban penjualan', f"komisi {n0(x['komisi'])} + promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + SDM JUAL {n0(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n0(x['peny_jual'])} + kerugian piutang {n0(x['bck'])} + tender {n0(x['tender'])}", n0(x['bj'])],
        ['Beban umum', f"14 pos {n0(x['ga_tot'])} + SDM UMUM {n0(SD[t]['UMUM']['tot'])} + penyusutan UMUM {n0(x['peny_umum'])} + imbalan {n0(x['imbal'])} + amortisasi prepaid {n0(PPD[t]['amort'])} + biaya bersama {n0(x['bersama'])}", n0(x['bu'])],
        ['Lain-lain', f"laba pelepasan {n0(x['laba_lepas'])} + input {n0(x['lain_in'])} − provisi {n0(x['prov_b'])} − amortisasi pengembangan {n0(x['amort_peng'])}", n0(x['lain'])],
        ['Laba usaha', '', n0(x['ebit'])],
        ['Penyusutan total', f"register {n0(x['peny_reg'])} + hak guna {n0(LS[t]['peny'])} + amortisasi pengembangan {n0(x['amort_peng'])}", n0(x['peny_tot'])],
        ['EBITDA', '', n0(x['ebitda'])],
        ['Beban keuangan', f"bunga KI {n0(x['bunga_ki'])} + rekening koran {n0(x['bunga_rk'])} + bunga sewa {n0(LS[t]['bunga'])} − pendapatan bunga {n0(x['pdpt_bunga'])}", n0(x['keu'])],
        ['Laba sebelum pajak', '', n0(x['lsp'])],
        ['PPh tahun berjalan', f"max(0; {n0(x['lsp_ytd'])} + koreksi {n0(x['kor_ytd'])}) × 22%", n0(x['pph_ytd'])],
        ['Beban pajak kini', f"{n0(x['pph_ytd'])} − {n0(x['pph_ytd0'])}", n0(x['pph'])],
        ['Beban pajak tangguhan', f"{n0(x['pt0'])} − {n0(x['pt'])}", n0(x['b_pt'])],
        ['Laba bersih', '', n0(x['lb'])],
        ['OCI', 'negatif pengukuran kembali', n0(x['oci'])]])
    w('**Pajak tidak langsung dan modal kerja (K-80..K-96).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['PPN keluaran', ' + '.join(f"{n0(x['dasar_ppn_c'][c])} × {q(x['PKENA'][c])}" for c in C) + ' × 11%', n0(x['ppn_k'])],
        ['Dasar non-bahan', f"14 pos {n0(x['ga_tot'])} + pool 4–10 {n0(x['pool_tunai'])} + promosi {n0(x['promosi'])} + listing {n0(x['listing'])} + tender {n0(x['tender'])}", n0(x['dasar_lain'])],
        ['PPN masukan', f"(bahan {n0(x['beli_mat'])} + subkon/sewa {n0(x['ss_tot'])} + non-bahan {n0(x['dasar_lain'])} + capex {n0(x['capex'])}) × 11% × 85%", n0(x['ppn_m'])],
        ['Saldo PPN', f"{n0(x['ppn_awal'])} + {n0(x['ppn_k'])} − {n0(x['ppn_m'])} − setoran {n0(x['setor'])}", n0(x['ppn_akhir'])],
        ['Utang PPh', f"{n0(x['pph_awal'])} + {n0(x['pph'])} − PPh 25 {n0(x['pph25'])} − PPh 29 {n0(x['pph29'])}", n0(x['pph_akhir'])],
        ['Piutang usaha', ' + '.join(f"{n0(x['tagih_c'][c])} × (1 + {q(x['PKENA'][c])} × 11%) × {n0(g('L1.14.DSO', t, c=c))} ÷ {DAYS[t]}" for c in C), n0(sum(x['piut'].values()))],
        ['Cadangan piutang', ' + '.join(n0(x['ckpn'][c]) for c in C), n0(sum(x['ckpn'].values()))],
        ['Persediaan', f"{n0(x['pers_m'])} − cadangan {n0(x['cad'])}", n0(x['pers'])],
        ['Utang usaha', f"{n0(x['beli_engine'])} × 1,0935 × 30 ÷ {DAYS[t]}", n0(x['ub'])],
        ['Utang lain-lain', f"{n0(x['dasar_lain'])} × 1,0935 × 25 ÷ {DAYS[t]}", n0(x['ul'])],
        ['Akrual', f"({n0(x['ga_tot'])} + {n0(x['pool_tunai'])}) × 6 ÷ {DAYS[t]}", n0(x['akr'])],
        ['Aset modal kerja', f"piutang {n0(sum(x['piut'].values()))} − cadangan {n0(sum(x['ckpn'].values()))} + persediaan {n0(x['pers'])} + aset kontrak {n0(x['aset_k'])} + retensi {n0(x['ret'])} + UM pemasok {n0(x['umpk'])} + prepaid {n0(x['prepaid'])}", n0(x['mka'])],
        ['Liabilitas modal kerja', f"utang usaha {n0(x['ub'])} + lain {n0(x['ul'])} + akrual {n0(x['akr'])} + THR {n0(x['thr'])} + gaji {n0(x['ug'])} + BPJS {n0(x['ubp'])} + bonus {n0(x['bon'])} + imbalan {n0(x['imb'])} + PPh {n0(x['pph_akhir'])} + PPN {n0(x['ppn_akhir'])} + provisi {n0(x['prov'])} + liab kontrak {n0(x['liab_k'])} + UM kontrak {n0(x['umk'])} + provisi garansi {n0(x['peml'])} + provisi rugi {n0(x['rugi'])}", n0(x['mkl'])]])
    w('**Arus kas dan neraca (K-102, K-103).**')
    tb(['Pos', 'Hitung', 'Nilai'], [
        ['Operasi', f"laba {n0(x['lb'])} + penyusutan {n0(x['peny_tot'])} + pajak tangguhan {n0(x['b_pt'])} − laba pelepasan {n0(x['laba_lepas'])} − Δ aset MK ({n0(x['mka'])} − {n0(x['mka0'])}) + Δ liab MK ({n0(x['mkl'])} − {n0(x['mkl0'])}) − pengukuran kembali {n0(x['ukur'])}", n0(x['op'])],
        ['Investasi', f"hasil pelepasan {n0(x['hasil'])} − capex {n0(x['capex'])} − kapitalisasi {n0(x['kap'])}", n0(x['inv'])],
        ['Pendanaan sebelum revolver', f"cair {n0(x['cair'])} − angsuran {n0(x['angs'])} − pokok sewa {n0(LS[t]['pokok'])} + setoran modal {n0(x['setor_modal'])} − dividen {n0(x['div'])}", n0(x['fin0'])],
        ['Revolver', f"kas sebelum revolver {n0(x['kas_pre'])} lawan kas minimum {n0(x['kas_min'])}, saldo lalu {n0(x['rk0'])}", n0(x['rv'])],
        ['Kas akhir', f"{n0(x['kas0'])} + {n0(x['op'])} + {n0(x['inv'])} + {n0(x['fin'])}", n0(x['kas'])],
        ['Jumlah aset', f"kas {n0(x['kas'])} + MK {n0(x['mka'])} + aset tetap neto {n0(x['fa_h'] - x['fa_ak'])} + AdP {n0(x['adp'])} + hak guna {n0(x['rou'])} + pengembangan {n0(x['peng'])} + pajak tangguhan {n0(x['pt'])}", n0(x['aset'])],
        ['Jumlah liabilitas', f"MK {n0(x['mkl'])} + KI {n0(x['ki'])} + rekening koran {n0(x['rk'])} + sewa {n0(x['liab_sewa'])}", n0(x['liab'])],
        ['Ekuitas', f"modal {n0(x['modal'])} + saldo laba ({n0(x['sl0'])} + {n0(x['lb'])} − {n0(x['div'])}) + OCI {n0(x['akum_oci'])}", n0(x['ek'])],
        ['Cek', 'aset − liabilitas − ekuitas', n0(x['aset'] - x['liab'] - x['ek'])]])
w()
w('Nilai kontrak ketiga kontrak diisi langsung, jadi mengikuti isian tiap bulan dan tidak terkunci (K-11).')
w()
w('**Akun TB yang diperbarui di revisi 10 (O.2), kredit negatif.**')
kk = [sum(KAPDEV[u]['kap'] for u in T[:j + 1]) for j in range(len(T))]
tb(['Akun', 'Isi', 'Januari', 'Februari', 'Maret'], [
    ['KAPITALISASI_BIAYA', 'kapitalisasi pengembangan kumulatif, sebelum amortisasi'] + [n0(-v) for v in kk],
    ['PROVISI_PEMELIHARAAN', 'saldo provisi garansi, sudah dikurangi biaya perbaikan'] + [n0(-R[t]['peml']) for t in T],
    ['SALDO_LABA', 'saldo laba laporan, sudah memuat laba berjalan'] + [n0(-R[t]['sl']) for t in T]])
w('Jumlah akun neraca TB nol setiap bulan; jumlah akun laba rugi berbeda dari laba bersih kumulatif hanya sebesar saldo IDLE.')
w()
w('## 4. Pemeriksaan sendiri')
w()
bad = [(t, n, v) for t, n, v in periksa() if v != 0]
w(f'{len(periksa())} identitas diperiksa dalam pecahan penuh (neraca seimbang, kas tidak langsung = kas langsung, mutasi setiap saldo engine, pool habis teralokasi + menganggur, upah langsung = SDM LANGSUNG, kapitalisasi + pool 1–2 = SDM TL + staf); selisih tidak nol: {len(bad)}.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
