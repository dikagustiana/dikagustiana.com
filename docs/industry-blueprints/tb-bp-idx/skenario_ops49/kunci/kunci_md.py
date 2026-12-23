# Membangkitkan KUNCI.md OPS-49 dari hitungan yang sama dengan kunci.csv.
import sys
sys.path.insert(0, '/home/claude/skenario_ops49/kunci')
from tulis import *
L = []
def w(s=''): L.append(s)
def f(x, d=2):
    s = des(x, d) if d else str(rnd(x)); neg = s.startswith('-'); s = s.lstrip('-'); a, _, b = s.partition('.')
    a = f'{int(a):,}'.replace(',', '.')
    return ('−' if neg else '') + a + (',' + b if b else '')
def r0(x): return f(x, 0)
def n(x, d=7):
    s = f(x, d)
    return s.rstrip('0').rstrip(',') if ',' in s else s
def pc(x): return n(F(x) * 100, 5) + '%'
def tb(kep, brs):
    w('| ' + ' | '.join(kep) + ' |'); w('|' + '---|' * len(kep))
    for b in brs: w('| ' + ' | '.join(str(z) for z in b) + ' |')
    w()
def jml(z, d=2): return ' + '.join(f(q, d) if q >= 0 else f'({f(q, d)})' for q in z)
NB = dict(zip(T, ['Januari', 'Februari', 'Maret']))
c0 = C[0]

w('# KUNCI OPS-49: rumah sakit umum rekaan (kamar rawat inap E5 + layanan jam tenaga E8)')
w()
w('Data REKAAN. Dihitung dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa membaca registry atau hasil mesin. Hitungan memakai pecahan penuh (K-01); angka di sini dibulatkan untuk dibaca. Skrip: `/home/claude/skenario_ops49/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran dan kejanggalan ada di `CATATAN-PENYUSUN.md`.')
w()
w('## 1. Cerita bisnis')
w()
w('Sebuah rumah sakit umum rekaan menjual hari rawat di empat tipe kamar (E5) serta lima lini layanan berbasis jam tenaga (E8) kepada empat penjamin. Biaya SDM operasi dan penyusutan operasi dihitung sekali, lalu dibagi 45% ke E5 dan 55% ke E8. Februari sepi: 8 tempat tidur kelas menengah ditutup, okupansi dan utilisasi dokter di bawah normal, dan bulan itu rugi. Maret ramai: permintaan ruang intensif melebihi kapasitas dan dipenuhi pro rata, sebagian operasi dan kunjungan BPJS ditolak, THR dan dividen dibayar, CT scan baru mulai dipakai, kendaraan dilepas, dan rekening koran ditarik sampai kas tepat di batas minimum.')
w()
w('## 2. Masukan dalam bahasa biasa')
w()
tb(['Bulan', 'Hari kalender', 'Hari kerja', 'Indeks inflasi', 'Indeks upah'], [[NB[t], DAYS[t], HK[t], n(IINF[t], 12), n(IUPAH[t])] for t in T])
tb(['Kamar', 'Tempat tidur', 'Lama rawat', 'Jam perawat per hari', 'Jam alat per hari', 'm² per tempat tidur', 'Admisi Jan / Feb / Mar (BPJS; asuransi; perusahaan; umum)'],
   [[k, r0(g(S3 + 'TEMPAT_TIDUR', t=k)), n(V[T[0]]['alos'][k]), n(g(S3 + 'JAM_PERAWAT_HARI', t=k)), n(g('L2.E5.JAM_ALAT_UNIT', t=k)), n(g('L2.E5.LUAS_UNIT', t=k)),
     '; '.join(' / '.join(r0(g(S3 + 'ADMISI', t, t=k, c=c)) for t in T) for c in C)] for k in TP])
tb(['Lini', 'Jam per layanan (dokter; perawat; analis)', 'Ulang; mutu; tunggu', 'Porsi jasa medis', 'Tarif (BPJS; asuransi; perusahaan; umum)', 'Luas m²'],
   [[p, '; '.join(n(W[T[0]]['ju'][p, r]) for r in RL), '; '.join(pc(W[T[0]][z][p]) for z in ('ul', 'qc', 'tg')), pc(g(S3 + 'RASIO_JASA_MEDIS', p=p)),
     '; '.join(r0(W[T[0]]['rev'][p, c]['tar']) for c in C), r0(g('L2.E8.LUAS_JASA', p=p))] for p in LN])
tb(['Kelompok', 'Orang', 'Gaji + tunjangan', 'Lembur', 'Faktor THR', 'Faktor bonus'],
   [[k, r0(SD[T[0]][k]['hc']), r0(SD[T[0]][k]['dasar']), pc(g('L1.9.LEMBUR_PCT', k=k)), n(g('L1.9.FAKTOR_THR', k=k)), n(g('L1.9.FAKTOR_BONUS', k=k))] for k in K])
w(f'Neraca pembuka: aset {r0(OPEN["aset"])} = liabilitas {r0(OPEN["liab"])} + ekuitas {r0(OPEN["ek"])}; aset modal kerja {r0(OPEN["mka"])}, liabilitas modal kerja {r0(OPEN["mkl"])}. Semua angka masukan lain dibaca langsung dari `masukan/isian.csv` dan muncul di langkah bulanannya.')
w()
w(f'Sewa (K-64): nilai kini 24 pembayaran 25.000.000 di muka, tarif 1% per bulan = 25.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = **{f(PV)}**; penyusutan = ÷ 24 = {f(PV / SMASA)} per bulan.')
w()
for i, t in enumerate(T):
    x, v, y, co = R[t], V[t], W[t], CO[t]; D, I, U = DAYS[t], IINF[t], IUPAH[t]; z0 = x['st0']; Is, Us = n(I, 12), n(U)
    w(f'## {3 + i}. {NB[t]} 2027 ({D} hari; indeks inflasi {Is}; indeks upah {Us})'); w()
    w('### a. Kamar: kapasitas, hari rawat, pendapatan (K-10 sampai K-21)')
    tb(['Kamar', 'Kapasitas', 'Diminta', 'Terisi', 'Jam orang', 'Jam alat', 'Luas'],
       [[k, f'{r0(v["sedia"][k])} × {D} = {r0(v["kap"][k])}', f(v['minta_t'][k]), f(v['jual_t'][k]), f(v['jo'][k]), f(v['ja'][k]), r0(v['luas'][k])] for k in TP])
    w(f'Okupansi total = {f(v["hari"])} ÷ {r0(SV(v["kap"]))} = **{n(v["okup"], 9)}**.'); w()
    tb(['Kamar', 'Penjamin', 'Hari terisi', 'Kotor = hari × tarif', 'Potongan', 'Selisih tarif', 'Selisih klaim = (kotor − potongan) × %', 'Neto'],
       [[k, c, n(v['jual'][k, c], 6), f'× {r0(q["tar"])} = {f(q["kot"])}', f(q['pot']), pc(q['gap']), f'× {pc(q["pct"])} = {f(q["kl"])}', f(q['neto'])]
        for (k, c), q in v['rev'].items() if q['tar']])
    tb(['Layanan harian'] + C + ['Volume', 'Jasa dokter per layanan (K-15a)'],
       [[q] + [f'{f(v["vol"][q, c])} → {f(v["lay"][q, c])}' for c in C] + [f(v['vol_q'][q]), f'{f(v["rata_q"][q])} × {pc(g(S3 + "RASIO_JASA_VISITE", t, q=q))} = {f(v["jasa_v"][q])}'] for q in Q])
    w('### b. Layanan: volume, jam, pendapatan (K-110 sampai K-122)')
    tb(['Lini', 'Ditagih', 'Dikerjakan', 'Jam orang', 'Jam alat', 'Jasa medis per layanan', 'Beban jasa medis = dikerjakan × jasa × indeks'],
       [[p, r0(y['tagih_p'][p]), r0(y['kerja'][p]), n(y['jo'][p], 4), n(y['ja'][p], 4), f(y['jm_unit'][p]), f(y['jm'][p])] for p in LN])
    tb(['Lini', 'Penjamin', 'Ditagih × tarif = kotor', 'Potongan', 'Selisih klaim', 'Neto'],
       [[p, c, f'{r0(y["tagih"][p, c])} × {r0(q["tar"])} = {r0(q["kot"])}', r0(q['pot']), f'× {pc(q["pct"])} = {f(q["kl"])}', f(q['neto'])] for (p, c), q in y['rev'].items()])
    tb(['Peran', 'Jam reguler', 'Jam kapasitas (+ lembur)', 'Jam dibutuhkan', 'Utilisasi'],
       [[r, f'({n(y["org"][r])} + {r0(y["hrn"][r])}) × jam × {n(y["hadir"][r])} = {f(y["reg"][r])}', f(y['kapj'][r]), n(y['jd'][r], 4), n(y['util'][r])] for r in RL])
    w(f'Utilisasi peran penentu = **{n(y["penentu"], 9)}**. Porsi terserap = {n(SV(y["jd"]), 4)} ÷ {f(SV(y["kapj"]))} = **{n(y["terserap"], 9)}**.'); w()
    w('### c. Pendapatan bersih, uang muka, deposit, aset kontrak, piutang')
    tb(['Penjamin', 'E5 = kamar + layanan harian', 'E8', 'Jumlah'], [[c, f'{f(v["kamar_c"][c])} + {f(v["lay_c"][c])} = {f(v["neto5"][c])}', f(y['neto8'][c]), f(x['neto_c'][c])] for c in C])
    w(f'**Pendapatan bersih = {f(x["pend"])}**.'); w()
    tb(['Penjamin', 'Uang muka E5', 'Deposit', 'Aset kontrak E5 (kamar × hari ÷ hari kalender)', 'Aset kontrak E8', 'Diakui dari uang muka E8', 'Dasar tagihan E8'],
       [[c, f'{r0(z0["muka"][c])} + {r0(x["terima"][c])} − {r0(x["hitung"][c])} = {r0(x["muka"][c])}', f'{r0(z0["dep"][c])} + {r0(x["dpt"][c])} − {r0(x["dpk"][c])} = {r0(x["dep"][c])}',
         f'× {r0(g("L2.E5.HARI_BELUM_TAGIH", t, c=c))} ÷ {D} = {f(x["ak5"][c])}', f'× {r0(g(S3 + "HARI_BELUM_KLAIM", t, c=c))} ÷ {D} = {f(x["ak8"][c])}',
         f'min({r0(z0["lk8"][c] + x["um8"][c])}; neto) = {r0(x["akui8"][c])}', f'{f(y["neto8"][c])} − ({f(x["ak8"][c])} − {f(z0["ak8"][c])}) − {r0(x["akui8"][c])} = {f(x["tag8"][c])}'] for c in C])
    tb(['Penjamin', 'Dasar piutang', 'Piutang', 'Cadangan'],
       [[c, f'{f(v["neto5"][c])} − {r0(x["hitung"][c])} + {f(x["tag8"][c])} = {f(x["dpi"][c])}', f'× {r0(g("L1.14.DSO", t, c=c))} ÷ {D} = {f(x["piut"][c])}', f'× {pc(g("L1.14.CKPN_PCT", t, c=c))} = {f(x["ckpn"][c])}'] for c in C])
    w('### d. Bahan dan energi (K-24 sampai K-28, K-123 sampai K-125)')
    br = []
    for B, MM_ in ((B5, M5), (B8, M8)):
        for m in MM_:
            h = B[t][m]
            br.append([m, n(h['use'], 4), f'{n(h["use_n"], 4)} × {r0(h["dio"])} ÷ {D} = {n(h["target"], 4)}', f'{n(h["use"], 4)} + {n(h["target"], 4)} − {n(h["sq"], 4)} = {n(h["beli"], 4)}',
                       f'× {r0(h["h"])} = {f(h["beli_rp"])}', f'({f(h["sv"])} + {f(h["beli_rp"])}) ÷ ({n(h["sq"], 4)} + {n(h["beli"], 4)}) = {f(h["avg"], 4)}', f(h['use_rp']), f(h['ev'])])
    tb(['Bahan', 'Pemakaian', 'Target stok', 'Dibeli', 'Pembelian Rp', 'Harga rata-rata', 'Beban Rp', 'Saldo Rp'], br)
    w('Energi langsung per kamar: ' + '; '.join(f'{k} {f(co["en_t"][k])}' for k in TP) + f'; tindakan keperawatan {f(co["en_q"][TIN])}. Jumlah {f(co["energi"])}.'); w()
    w('### e. SDM (K-50 sampai K-58)')
    w(f'Upah variabel E5 = ({f(v["jam_h"])} jam × 32.000 + {f(v["vol_q"][VIS])} × {f(v["jasa_v"][VIS])}) × {Us} = **{f(v["uv5"])}**. Upah harian E8 = {f(SV(y["jam_hr"]))} jam × 32.000 × {Us} = **{f(y["uv8"])}**.'); w()
    tb(['Kelompok', 'Gaji bulanan', 'Harian dan jasa visite', 'THR', 'Bonus', 'Iuran BPJS', 'Biaya SDM', 'Utang gaji (× 4 ÷ hari)', 'Utang BPJS (× 12 ÷ hari)', 'Utang THR', 'Utang bonus'],
       [[k] + [f(SD[t][k][q]) for q in ('gaji', 'uh', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k in K])
    if SV({k: SD[t][k]['thr_by'] for k in K}): w(f'THR dibayar bulan ini {f(SV({k: SD[t][k]["thr_by"] for k in K}))}.'); w()
    w('### f. Aset tetap, sewa, biaya dibayar di muka')
    tb(['Aset', 'Belanja modal', 'Pindah dari AdP', 'Penyusutan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir', 'Laba (rugi) pelepasan'],
       [[a_] + [f(FA[t][a_][q]) for q in ('capex', 'pindah', 'peny', 'h', 'ak', 'adp', 'laba')] for a_ in A])
    ls = LS[t]
    w(f'Sewa: liabilitas {f(ls["liab0"])} + {f(ls["tambah"])} + bunga {f(ls["bunga"])} − bayar {f(ls["bayar"])} = {f(ls["liab"])}; hak guna {f(ls["rou"])}, penyusutan {f(ls["peny"])}. Biaya dibayar di muka: {f(PP[t]["awal"])} + {f(PP[t]["bayar"])} − {f(PP[t]["amort"])} = {f(PP[t]["akhir"])}.'); w()
    w('### g. Beban pokok E5 dan E8 (K-29 sampai K-38, K-129 sampai K-138)')
    w('Biaya bersama: ' + f'LANGSUNG {f(co["bersama"]["LANGSUNG"])}; TIDAK_LANGSUNG {f(co["bersama"]["SDM_TL"])}; STAF_PABRIK {f(co["bersama"]["STAF"])}; penyusutan operasi {f(co["peny_p"])}; masing-masing × 45% dan × 55%.'); w()
    for e, G_, X, nm in (('e5', G5, TP, 'E5'), ('e8', G8, LN, 'E8')):
        q = co[e]; w(f'{nm}: faktor serap = min(1; {n(v["okup"], 9) + " ÷ 0,72" if e == "e5" else n(y["penentu"], 9) + " ÷ 0,80"}) = **{n(q["fs"], 9)}**.'); w()
        tb([f'Pool {nm}', 'Bagian dasar', 'Variabel', 'Tetap', 'Tetap terserap', 'Mengikuti kegiatan'], [[u, f(q['pool'][u]), f(q['var'][u]), f(q['tet'][u]), f(q['ser'][u]), f(q['gerak'].get(u, 0))] for u in G_])
    tb(['Kamar', 'Bahan', 'Upah langsung', 'Energi', 'Overhead', 'Beban pokok'], [[k, f(co['bh_t'][k]), f(co['upah_t'][k]), f(co['en_t'][k]), f(co['e5']['ovh'][k]), f(co['hpp_t'][k])] for k in TP])
    w(f'Beban pokok E5 = kamar {f(SV(co["hpp_t"]))} + tindakan ({f(co["bh_q"][TIN])} + {f(co["en_q"][TIN])}) + visite 0 + menganggur {f(co["e5"]["idle"])} = **{f(co["hpp5"])}**.'); w()
    tb(['Lini', 'Bahan', 'Upah terserap', 'Jasa medis', 'Biaya lain', 'Overhead', 'Beban pokok'], [[p, f(co['bh_p'][p]), f(co['upah_p'][p]), f(y['jm'][p]), f(y['lain'][p]), f(co['e8']['ovh'][p]), f(co['hpp_p'][p])] for p in LN])
    w(f'Beban tenaga menganggur = {f(co["up8"])} × (1 − {n(y["terserap"], 9)}) = {f(co["bench"])}. Beban pokok E8 = lini {f(SV(co["hpp_p"]))} + menganggur {f(co["e8"]["idle"])} + tenaga menganggur {f(co["bench"])} = **{f(co["hpp8"])}**.'); w()
    w(f'Overhead tunai: E5 {f(co["tunai5"])}; E8 {f(co["tunai8"])}.'); w()
    w('### h. Laba rugi')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Pendapatan bersih', 'tabel c', f(x['pend'])], ['Beban pokok penjualan', f'{f(co["hpp5"])} + {f(co["hpp8"])}', f(x['hpp'])], ['Laba kotor', 'pendapatan − beban pokok', f(x['pend'] - x['hpp'])],
        ['Beban penjualan', f'komisi {f(x["komisi"])} + promosi {f(x["promosi"])} + listing {f(x["listing"])} + SDM {f(SD[t]["JUAL"]["tot"])} + penyusutan {f(peny(t, "JUAL"))} + kerugian piutang ({f(x["bck"])}) + khusus {f(x["khusus"])}', f(x['bj'])],
        ['Beban umum', f'tunai {f(x["ga_tot"])} + SDM {f(SD[t]["UMUM"]["tot"])} + penyusutan {f(peny(t, "UMUM"))} + imbalan kerja {f(x["imbal"])} + amortisasi {f(PP[t]["amort"])} + alokasi entitas {f(x["alok_e"])}', f(x['bu'])],
        ['Lain-lain', f'pelepasan ({f(x["laba_lepas"])}) + input {f(x["ll"])} − provisi {f(x["pvb"])}', f(x['lain'])], ['Laba usaha', '', f(x['ebit'])],
        ['Penyusutan total; EBITDA', f'aset tetap {f(x["peny_at"])} + hak guna {f(ls["peny"])}', f'{f(x["peny_tot"])}; {f(x["ebitda"])}'],
        ['Beban keuangan bersih', f'{f(z0["ki"])} × 10% ÷ 12 + {f(z0["rk"])} × 12% ÷ 12 + sewa {f(ls["bunga"])} − bunga {f(x["pbunga"])}', f(x['keu'])], ['Laba sebelum pajak', '', f(x['lsp'])],
        ['Beban pajak kini', f'({f(x["lsp_y"])} + {f(x["kor_y"])}) × 22% = {f(x["pph_y"])}; dikurangi bulan lalu {f(z0["pph_y"])}', f(x['pph'])],
        ['Beban pajak tangguhan', f'{f(z0["dta"])} − {f(x["dta"])}', f(x['tangguh'])], ['**Laba bersih**', '', f'**{f(x["lb"])}**'], ['Penghasilan komprehensif lain; laba komprehensif', '', f'{f(x["oci"])}; {f(x["lb"] + x["oci"])}']])
    w('### i. Modal kerja, pajak, neraca')
    w('Dasar PPN keluaran E8 (tagihan + uang muka diterima): ' + '; '.join(f'{c} {f(x["tag8"][c])} + {r0(x["um8"][c])} = {f(x["dppn8"][c])}' for c in C) + '. Dikalikan porsi kena PPN nol.'); w()
    w(f'PPN keluaran, masukan, setoran, dan saldonya nol. Dasar pembelian non-bahan = {f(x["ga_tot"])} + {f(co["tunai5"])} + {f(co["tunai8"])} + {f(x["promosi"])} + {f(x["listing"])} + {f(x["khusus"])} = **{f(x["dasar"])}**.'); w()
    tb(['Aset modal kerja', 'Nilai'], [['Piutang bruto', f(SV(x['piut']))], ['Cadangan', f(-SV(x['ckpn']))], ['Persediaan E5; E8', f'{f(x["ps5"])}; {f(x["ps8"])}'], ['Aset kontrak E5; E8', f'{f(SV(x["ak5"]))}; {f(SV(x["ak8"]))}'],
                                      ['Biaya dibayar di muka', f(PP[t]['akhir'])], ['**Jumlah**', f'**{f(x["mka"])}**']])
    tb(['Liabilitas modal kerja', 'Hitungan', 'Nilai'], [
        ['Utang usaha', f'{f(x["beli_b"])} × 35 ÷ {D}', f(x['ub'])], ['Utang lain-lain', f'{f(x["dasar"])} × 25 ÷ {D}', f(x['ul'])], ['Akrual', f'({f(x["ga_tot"])} + {f(co["tunai5"])} + {f(co["tunai8"])}) × 6 ÷ {D}', f(x['akr'])],
        ['Utang THR; bonus', '', f'{f(x["thr"])}; {f(x["bon"])}'], ['Utang gaji (kelima kelompok)', '', f(SV(x["ug"]))], ['Utang BPJS', '', f(SV(x['ubp']))],
        ['Imbalan kerja', f'{f(z0["imb"])} + {f(x["imbal"])} − {f(x["pes"])} + {f(x["ukur"])}', f(x['imb'])], ['Utang PPh (bertanda)', f'{f(z0["pph"])} + ({f(x["pph"])}) − {f(x["p25"])} − {f(x["p29"])}', f(x['upph'])],
        ['Provisi', f'{f(z0["prov"])} + {f(x["pvb"])} − {f(x["pvp"])}', f(x['prov'])], ['Uang muka E5; deposit; liabilitas kontrak E8', '', f'{f(SV(x["muka"]))}; {f(SV(x["dep"]))}; {f(SV(x["lk8"]))}'], ['**Jumlah**', '', f'**{f(x["mkl"])}**']])
    tb(['Neraca', 'Hitungan', 'Nilai'], [
        ['Jumlah aset', f'kas {f(x["kas"])} + modal kerja {f(x["mka"])} + aset tetap ({f(x["fh"])} − {f(x["fk"])}) + AdP {f(x["adp"])} + hak guna {f(x["rou"])} + pajak tangguhan {f(x["dta"])}', f'**{f(x["aset"])}**'],
        ['Jumlah liabilitas', f'modal kerja {f(x["mkl"])} + pinjaman {f(x["ki"])} + rekening koran {f(x["rk"])} + sewa {f(x["lsewa"])}', f(x['liab'])],
        ['Ekuitas', f'modal {f(st["modal"])} + saldo laba ({f(x["sl0"])} + {f(x["lb"])} − {f(x["divd"])}) + akumulasi OCI {f(x["aoci"])}', f(x['ek'])], ['Liabilitas + ekuitas', '', f'**{f(x["liab"] + x["ek"])}**']])
    w('### j. Arus kas')
    tb(['Pos', 'Hitungan', 'Nilai'], [
        ['Operasi', f'laba {f(x["lb"])} + penyusutan {f(x["peny_tot"])} + pajak tangguhan ({f(x["tangguh"])}) − laba pelepasan ({f(x["laba_lepas"])}) − kenaikan aset MK ({f(x["dmka"])}) + kenaikan liabilitas MK ({f(x["dmkl"])}) − pengukuran kembali {f(x["ukur"])}', f(x['op'])],
        ['Investasi', f'{f(x["hasil"])} − {f(x["capex"])}', f(x['inv'])], ['Pendanaan sebelum rekening koran', f'−{f(x["angs"])} − pokok sewa {f(ls["pokok"])} − dividen {f(x["divd"])}', f(x['fin0'])],
        ['Rekening koran', f'kas sebelumnya {f(x["kp"])}; minimum 2.000.000.000', f(x['rv'])], ['Pendanaan', '', f(x['fin'])], ['Arus kas bersih', '', f(x['op'] + x['inv'] + x['fin'])], ['**Kas akhir**', f'{f(x["kas0"])} + arus kas bersih', f'**{f(x["kas"])}**']])
w('## 6. Ringkasan `kunci.csv` per pos'); w()
PLN = {r['id']: r['label_id'] for r in rd(OUT + '/POS-LAPORAN.csv')}; P3 = {t: pos(t) for t in T}
tb(['Pos', 'Nama'] + [NB[t] for t in T], [[f'`{k}`', PLN[k]] + [r0(P3[t][k]) for t in T] for k in PLN])
w('## 7. Saldo akun TB (`AKUN:`; debit positif, kredit negatif; akun laba rugi kumulatif)'); w()
tb(['Akun'] + [NB[t] for t in T], [[f'`{a_}`'] + [r0(AK[t][a_]) for t in T] for a_ in JENIS if a_ in AK[T[0]] and any(AK[t][a_] for t in T)])
w('`HPP` hanya berisi pemakaian bahan bangsal (O.2, K-27), kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.'); w()
tb(['Bulan', 'Pemakaian bulan itu', 'Pemeriksaan silang', '`HPP` kumulatif'], [[NB[t], f'kamar {f(SV(CO[t]["bh_t"]))} + tindakan {f(SV(CO[t]["bh_q"]))}',
    f'{f(TB0["PERS_BAHAN"])} + {f(sum(B5[z][m]["beli_rp"] for z in T if z <= t for m in M5))} − {f(R[t]["ps5"])}', f(AK[t]['HPP'])] for t in T])
w('Jumlah semua akun laba rugi = − laba bersih kumulatif + `IDLE` + `K8_BENCH`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.'); w()
w('Akun lain yang nol di ketiga bulan ditulis di `kunci.csv` tetapi tidak ditampilkan di sini.'); w()
w('## 8. Pemeriksaan sendiri'); w()
w(f'{len(periksa())} identitas persis nol dalam pecahan penuh: neraca, kas metode langsung lawan tidak langsung, mutasi rupiah tiap bahan, pool ditambah bagian mengikuti kegiatan = overhead + menganggur, SDM LANGSUNG habis terbagi, jam lini = jam peran, dan beban pokok = jumlah biaya menurut sifat. Kontrol TB (O.2) nol di ketiga bulan. {len(penanda())} angka penanda yang tertulis di KEBIJAKAN dibandingkan sesudah hitungan jadi; yang berbeda: {len(beda_penanda())}.')
if __name__ == '__main__':
    open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('KUNCI.md', len(L), 'baris')
