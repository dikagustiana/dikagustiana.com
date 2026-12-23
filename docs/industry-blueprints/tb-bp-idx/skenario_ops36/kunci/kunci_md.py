# Membangkitkan KUNCI.md OPS-36 dari hitungan pecahan yang sama dengan kunci.csv (hitung.py).
exec(open('/home/claude/skenario_ops36/kunci/hitung.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
L = []
def w(s=''): L.append(s)
def n(x, d=2): return fmt(x, d)
def n0(x): return fmt(x, 0)
def n4(x): return fmt(x, 4)
def n6(x): return fmt(x, 6)
def q(x):
    x = F(x)
    if x.denominator == 1: return fmt(x, 0)
    return f"{float(x):.8f}".rstrip('0').rstrip('.').replace('.', ',')
def pc(x): return q(F(x) * 100) + '%'
NB = dict(zip(T, ['Januari', 'Februari', 'Maret']))
def tb(head, rows):
    w('| ' + ' | '.join(head) + ' |'); w('|' + '---|' * len(head))
    for r in rows: w('| ' + ' | '.join(str(c) for c in r) + ' |')
    w()
def l3(id_, t, **kw): return val('L3.OPS36.' + id_, t, **kw)
def e1(id_, t, **kw): return val('L2.E1.' + id_, t, **kw)

w('# KUNCI OPS-36: skenario rekaan distributor perangkat TI dua tingkat (REKAAN)'); w()
w('Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-36 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan.'); w()
w('## 1. Cerita bisnis'); w()
w('Sebuah distributor rekaan mengimpor perangkat TI dalam USD dari dua prinsipal (**prinsipal perangkat** dan **prinsipal jaringan**), menyimpannya di satu gudang pusat, lalu menjualnya ke **reseller**, **proyek special bid**, dan **system integrator**. Empat produk: laptop dan desktop, server dan penyimpanan, komponen, perangkat jaringan. Sebagian pesanan tertahan karena batas kredit pelanggan. Prinsipal memberi rebate menurut pencapaian target sell-in, dana pengembangan pasar, backend special bid, dan perlindungan harga; sebagian klaim ditolak.'); w()
w('Januari ramai dan target sell-in terlampaui. Februari puncak penjualan: aktivitas ambil dan kemas menjadi penentu, prinsipal menurunkan harga laptop dan desktop, dan rekening koran ditarik sampai kas tepat di batas minimum. Maret sepi: utilisasi turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur, stok menyusut, dan kas yang lepas melunasi rekening koran.'); w()

w('## 2. Angka masukan'); w()
w('Dibaca dari `masukan/isian.csv` (tidak diubah). Isian per bulan ditulis Jan / Feb / Mar; `semua` berarti satu angka untuk ketiga bulan.'); w()
LABEL = {}
for r in rd(OUT + '/DAFTAR-INPUT.csv'): LABEL[r['id']] = next((r[k_] for k_ in ('label_id', 'label', 'nama') if r.get(k_)), '')
grup = {}
for (id_, idx, t_), v in ISI.items(): grup.setdefault((id_, idx), {})[t_] = v
def isi_txt(v):
    try: return q(F(v))
    except ValueError: return v
def lap(id_): return 'Lapis khusus OPS-36' if id_.startswith('L3') else 'Engine E1' if id_.startswith('L2') else 'Lapis umum'
for lp in ('Lapis khusus OPS-36', 'Engine E1', 'Lapis umum'):
    w('### ' + lp)
    rows = []
    for (id_, idx), d in grup.items():
        if lap(id_) != lp: continue
        if set(d) == {'*'}: s_ = isi_txt(d['*']) + ' (semua)'
        else: s_ = ' / '.join(isi_txt(d.get(t, d.get('*', '0'))) for t in T)
        rows.append([LABEL.get(id_, ''), ', '.join(z.split('=')[1] for z in idx.split('|')) if idx else '-', s_, '`' + id_ + '`'])
    tb(['Input', 'Untuk', 'Nilai', 'Id'], rows)
w('### Saldo pembuka 31 Des 2026')
tb(['Akun', 'Nilai (debit positif, kredit negatif)'], [[a, n0(v)] for a, v in TB0.items()] + [['**Jumlah**', n0(sum(TB0.values()))]])
tb(['Produk', 'Stok unit', 'Saldo Rp', 'Penyisihan'], [[p, n0(sa('L2.E1.STOK_UNIT', p=p)), n0(sa('L2.E1.SALDO_DAGANG', p=p)), n0(sa('L2.E1.PENYISIHAN_SALDO', p=p))] for p in P])
w(f"Aset pembuka {n0(BO['aset'])} = liabilitas {n0(BO['liab'])} + ekuitas {n0(BO['ek'])}. Aset modal kerja pembuka {n0(BO['mka'])}; liabilitas modal kerja pembuka {n0(BO['mkl'])}."); w()

def bulan(no, i, t):
    x = R[t]; cap = CAP[t]; c_ = CO[t]['_']; D = DAYS[t]; I = IINF[t]; U = IUPAH[t]
    w(f"## {no}. Hitungan {NB[t]} 2027 ({D} hari, hari kerja {cap['hk']}, indeks inflasi {q(I)}, indeks upah {q(U)}, kurs {n0(KURS[t])})"); w()
    w(f'### {no}.1 Penjualan (K-10 sampai K-14)')
    rows = []
    for p in P:
        for c in C:
            v = REV[t][(p, c)]
            if not v['pesan']: rows.append([p, c] + ['tidak dijual'] + ['0'] * 6); continue
            rows.append([p, c, f"{n0(v['pesan'])} × {q(l3('PEMENUHAN_STOK', t, p=p))} × (1 − {q(l3('PORSI_TAHAN_KREDIT', t, c=c))}) = **{n4(v['v'])}**",
                f"× {n0(v['h'])} = **{n(v['kot'])}**", f"× {q(l3('DISKON_PELANGGAN', t, p=p, c=c))} = {n(v['pot'])}",
                f"× {q(e1('PROMO_PCT', t, p=p, c=c))} = {n(v['promo'])}", f"× {q(v['rma'])} = {n(v['ret'])}", f"**{n(v['neto'])}**", n4(v['uret'])])
    tb(['Produk', 'Kanal', 'Volume = dipesan × pemenuhan stok × (1 − ditahan)', 'Pendapatan kotor', 'Potongan', 'Promo (dari kotor − potongan)', 'Retur (dari kotor − potongan − promo)', 'Pendapatan neto', 'Unit retur'], rows)
    w('- Unit terjual per produk: ' + '; '.join(f"{p} **{n4(JUAL[t][p])}** (retur {n4(URET[t][p])})" for p in P) + '.')
    w('- Pendapatan neto per kanal: ' + '; '.join(f"{c} **{n(NETO_C[t][c])}**" for c in C) + f". Pendapatan bersih (K-16) = **{n(x['pend'])}**."); w()
    w(f'### {no}.2 Pengiriman, biaya saluran, garansi, jam awak (K-15 sampai K-15c)')
    rows = []
    for c in C:
        s_ = SHIP[t][c]; km_ = l3('KM_RUTE', t, c=c)
        rows.append([c, f"{n4(s_['u'])} ÷ {q(s_['drop'])} = {n4(s_['titik'])}", f"× {q(s_['ps'])} ÷ {q(l3('DROP_RUTE', t, c=c))} = {n4(s_['trip_a'])}",
            f"{n4(s_['u'])} × {q(s_['ps'])} ÷ {q(e1('KAP_MUAT', t, c=c))} = {n4(s_['trip_b'])}", f"**{n4(s_['trip'])}**", f"× {q(km_)} = {n4(s_['km'])}",
            f"× {q(l3('BBM_KM', t, c=c))} × {n0(e1('HARGA_BBM', t))} × {q(I)} = {n(s_['bbm'])}", f"km × {n0(e1('PERAWATAN_KM', t, c=c))} × {q(I)} = {n(s_['rawat'])}",
            f"trip × {n0(l3('TOL_PER_TRIP', t, c=c))} = {n(s_['tol'])}", f"unit × {q(1 - s_['ps'])} × {n0(e1('TARIF_ANGKUT', t, c=c))} = {n(s_['jasa'])}", f"**{n(s_['kirim'])}**"])
    tb(['Kanal', 'Titik antar', 'Trip dari titik antar', 'Trip dari muatan', 'Trip (terbesar)', 'Km', 'BBM', 'Perawatan', 'Tol', 'Jasa angkut', 'Biaya pengiriman'], rows)
    w('- Biaya saluran: ' + '; '.join(f"{c} {n(NETO_C[t][c])} × {q(e1('KOMISI_SALURAN_PCT', t, c=c))} = **{n(SHIP[t][c]['saluran'])}**" for c in C) + '.')
    w('- Garansi: ' + '; '.join(f"{p} {n(NETO_P[t][p])} × {q(l3('GARANSI_PCT_SERVIS', t, p=p))} = **{n(GAR[t][p])}**" for p in P) + '.')
    w('- Jam awak per unit = (' + ' + '.join(f"{n4(SHIP[t][c]['trip'])} × {q(l3('JAM_TRIP', t, c=c))}" for c in C) + f") ÷ {n4(CAP[t]['ua_s']['muat dan kirim'])} unit ditangani `muat dan kirim` = **{fmt(JAWAK[t], 8)}** (K-15b; unit terkirim {n4(sum(KIRIMU[t].values()))}).")
    w(f"- Beban penjualan engine = pengiriman {n(x['kirim_e'])} + saluran {n(x['saluran'])} + garansi {n(x['garansi'])} + khusus 0 = **{n(x['jual_engine'])}**."); w()
    w(f'### {no}.3 Rencana pembelian dan stok unit (K-24, K-25)')
    for p in P:
        v = INV[t][p]
        w(f"- **{p}**: stok lalu {n4(v['su'])}; susut × {q(l3('SELISIH_OPNAME_PCT', t, p=p))} = {n4(v['susut'])}; dihapus × {q(e1('HAPUS_PCT', t, p=p))} = {n4(v['hapus'])}; retur layak {n4(v['uret'])} × {q(l3('LAYAK_RMA_PCT', t, p=p))} = {n4(v['layak'])}, rusak {n4(v['rusak'])}. "
          f"Hari = {q(l3('LEAD_TIME_PRINSIPAL', t, p=p))} + {q(l3('SIKLUS_PESAN_SKU', t, p=p))} + ({q(l3('HARI_PENGAMAN_DASAR', t, p=p))} + {q(l3('HARI_STOK_TAMBAH', t, p=p))}) = {q(v['hari'])}; target = {n4(v['jual_n'])} × {q(v['hari'])} ÷ {D} = **{n4(v['target'])}**. "
          f"Kebutuhan layak = {n4(v['jual'])} − {n4(v['layak'])} + {n4(v['hapus'])} + {n4(v['susut'])} + {n4(v['target'])} − {n4(v['su'])} = {n4(v['butuh'])}; dibeli = ÷ {q(v['ft'])} = **{n4(v['beli'])}** (diklaim saat terima {n4(v['klaim_u'])}). Stok akhir **{n4(v['akhir'])}**.")
    w()
    w(f'### {no}.4 Target sell-in dan persen rabat (K-27)')
    for r in RR:
        z = PRN[t][r]
        w(f"- **{r}**: (" + ' + '.join(f"{n4(INV[t][p]['beli'])} × {q(PORSI[(p, r)])}" for p in P) + f") ÷ {n0(l3('TARGET_SELLIN', t, r=r))} = **{n6(z['penc'])}**; persen rabat = × {q(l3('TARIF_REBATE_TARGET', t, r=r))} = **{fmt(z['rate'], 8)}**.")
    w()
    w(f'### {no}.5 Harga perolehan dan rata-rata tertimbang (K-26 sampai K-28b)')
    for p in P:
        v = INV[t][p]
        w(f"- **{p}**: harga perolehan = {q(l3('HARGA_USD_PO', t, p=p))} × {n0(KURS[t])} × (1 + {q(l3('BEA_IMPOR_PCT', t, p=p))}) + {n0(l3('ANGKUT_IMPOR_UNIT', t, p=p))} = **{n(v['hp'])}**; nilai pembelian = × {n4(v['beli'])} = **{n(v['beli_rp'])}**; rabat = × {fmt(v['rabat_pct'], 8)} = {n(v['rabat'])}; klaim saat terima = {n(v['klaim_rp'])}; kompensasi = {n4(v['su'])} × {n0(v['pp_unit'])} = {n(v['komp'])}. "
          f"Biaya rata-rata = ({n(v['sv'])} + {n(v['beli_rp'])} − {n(v['klaim_rp'])} − {n(v['rabat'])} − {n(v['komp'])}) ÷ ({n4(v['su'])} + {n4(v['masuk'])}) = **{n6(v['avg'])}**. "
          f"Beban pokok = ({n4(v['jual'])} − {n4(v['uret'])}) × rata-rata = **{n(v['hpp'])}**; rusak dari retur {n(v['b_rusak'])}; susut {n(v['b_susut'])}; penghapusan {n(v['b_hapus'])}. Saldo akhir **{n(v['ev'])}**. "
          f"Penyisihan = × {q(l3('PORSI_UMUR_LAMA', t, p=p))} × {q(l3('NRV_POTONGAN', t, p=p))} = **{n(v['pen'])}** (lalu {n(v['pen0'])}). Insentif = {n4(v['jual'])} × MDF {n0(v['mdf'])} + unit special bid {n4(v['u_bid'])} × backend {n0(v['bid'])} = **{n(v['insentif'])}** (rata-rata {n4(v['ins_unit'])} per unit); klaim barang rusak = × {q(l3('KLAIM_RUSAK_DITERIMA', t, p=p))} = {n(v['klaim_rusak'])}.")
    w(f"- Beban penurunan nilai = {n(x['pen_akhir'])} − {n(x['pen_awal'])} = **{n(x['b_nrv'])}**."); w()
    w(f'### {no}.6 Piutang prinsipal dan pembiayaan persediaan (K-28c, K-28d)')
    for r in RR:
        z = PRN[t][r]
        w(f"- **{r}**: bagian klaim, insentif, dan kompensasi {n(z['bagi'])} + rabat {n(z['beli_r'])} × {fmt(z['rate'], 8)} = {n(z['rab'])}; terhitung **{n(z['terhitung'])}**; ditolak × {q(l3('KLAIM_DITOLAK_PCT', t, r=r))} = {n(z['tolak'])}; piutang = sisanya × {q(l3('HARI_TAGIH', t, r=r))} ÷ {D} = **{n(z['piut'])}** (lalu {n(z['piut0'])}); uang muka {n0(z['um'])}.")
    w('- Pembiayaan = ' + ' + '.join(f"{n(INV[t][p]['ev'])} × {q(e1('PORSI_DIBIAYAI', t, p=p))}" for p in P) + f" = **{n(FIN[t]['saldo'])}**; bunga = {n(FIN[t]['awal'])} × {q(e1('BUNGA_STOK_PCT', t))} ÷ 12 = **{n(FIN[t]['bunga'])}**."); w()
    w(f'### {no}.7 Kapasitas (K-20 sampai K-23, K-31)')
    tb(['Unit ditangani'] + S, [[p] + [n4(cap['ua'][(p, s)]) for s in S] for p in P] + [['Jumlah'] + [n4(cap['ua_s'][s]) for s in S]])
    tb(['Aktivitas', 'Jam tersedia', 'Kapasitas unit', 'Jam orang tersedia', 'Jam alat', 'Jam orang', 'Rasio jam alat', 'Rasio unit', 'Rasio jam orang', 'Utilisasi'],
       [[s, n(cap['avail'][s]), n(cap['kapu'][s]), n(cap['jo_av'][s]), n4(cap['jm_s'][s]), n4(cap['jo_s'][s]), n6(cap['r1'][s]), n6(cap['r2'][s]), n6(cap['r3'][s]), f"**{n6(cap['util'][s])}**"] for s in S])
    w(f"Utilisasi penentu {n6(cap['umax'])}; ruang {n4(cap['ruang'])} ÷ {n0(e1('KAP_RUANG', t))} = {n6(cap['util_ruang'])}; faktor serap = min(1; {n6(cap['acuan'])} ÷ {q(e1('KAP_NORMAL', t))}) = **{n6(cap['fs'])}**. Jam alat per produk: " + '; '.join(f"{p} {n4(cap['jm_p'][p])}" for p in P) + '. Jam orang per produk: ' + '; '.join(f"{p} {n4(cap['jo_p'][p])}" for p in P) + '.'); w()
    w(f'### {no}.8 SDM (K-50 sampai K-58)')
    tb(['Kelompok', 'Orang', 'Dasar upah', 'Gaji', 'Harian dan borongan', 'THR', 'Bonus', 'BPJS', 'Biaya SDM', 'Utang gaji', 'Utang BPJS', 'Utang THR', 'Utang bonus'],
       [[k, n0(d['hc']), n0(d['dasar'])] + [n(d[z]) for z in ('gaji', 'upah_hb', 'thr', 'bon', 'bpjs', 'tot', 'ug', 'ub', 'thr_ak', 'bon_ak')] for k, d in SD[t].items()])
    Lg = SD[t]['LANGSUNG']
    w('- Upah harian = (' + ' + '.join(n4(cap['jo_s'][s]) for s in S if BASIS[s] == 'JAM') + f") × {n0(val('L1.9.TARIF_JAM_HARIAN', t))} × {q(U)} = {n(Lg['harian'])}; borongan = " + ' + '.join(f"{n4(cap['ua_s'][s])} × {n0(e1('TARIF_BORONG', t, s=s))}" for s in S if BASIS[s] == 'BORONG') + f" × {q(U)} = {n(Lg['borong'])}. THR dibayar {n(sum(SD[t][k]['thr_bayar'] for k in K))}."); w()
    w(f'### {no}.9 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)')
    tb(['Aset', 'Tujuan', 'Belanja modal', 'Dipindah dari AdP', 'Penyusutan', 'Laba pelepasan', 'Harga akhir', 'Akumulasi akhir', 'AdP akhir'],
       [[a, d['tuj']] + [n(d[z]) for z in ('capex', 'pindah', 'peny', 'laba', 'h', 'ak', 'adp')] for a, d in FA[t].items()])
    ls, pp = LS[t], PP[t]
    w(f"- Sewa: liabilitas {n(ls['liab_awal'])} + nilai kini {n(ls['tambah'])} + bunga {n(ls['bunga'])} − bayar {n(ls['bayar'])} = **{n(ls['liab'])}**; penyusutan hak guna {n(ls['peny'])}; aset hak guna **{n(ls['rou'])}**.")
    w(f"- Biaya dibayar di muka: {n(pp['awal'])} + {n(pp['bayar'])} − {n(pp['amort'])} = **{n(pp['akhir'])}**."); w()
    w(f'### {no}.10 Pool, alokasi, upah layan (K-29 sampai K-34)')
    tb(['Pool', 'Bagian dasar', 'Mengikuti kegiatan', 'Variabel', 'Tetap', 'Tetap terserap', 'Menganggur', 'Basis'] + ['Alokasi ' + p for p in P],
       [[g, n(c_['pool'][g]), n(c_['gerak'].get(g, 0)), n(c_['var'][g]), n(c_['tet'][g]), n(c_['serap'][g]), n(c_['tet'][g] - c_['serap'][g]), POOL_BASIS[g]] + [n(CO[t][p]['alok'][g]) for p in P] for g in G])
    for p in P:
        c = CO[t][p]
        w(f"- **{p}**: biaya gudang = {n(c['ovh_alok'])} + {n(c['ovh_gerak'])} = **{n(c['ovh'])}**; upah layan = {n(Lg['tot'])} × {n4(cap['jo_p'][p])} ÷ {n4(cap['jo_tot'])} = **{n(c['upah'])}**; jumlah **{n(c['layan'])}**.")
    w(f"- Beban kapasitas menganggur = **{n(c_['idle'])}**."); w()
    w(f'### {no}.11 Laba rugi (K-37, K-44, K-45, K-100, K-83)')
    w(f"- **Beban pokok** = {n(x['hpp_b'])} + layan {n(x['layan'])} + menganggur {n(x['idle'])} + rusak {n(x['rusak'])} + susut {n(x['susut'])} + penghapusan {n(x['hapus'])} + penurunan nilai {n(x['b_nrv'])} + klaim ditolak {n(x['tolak'])} − insentif {n(x['insentif'])} − klaim rusak {n(x['klaim_rusak'])} = **{n(x['hpp'])}**. Laba kotor **{n(x['pend'] - x['hpp'])}**.")
    w(f"- **Beban penjualan** = promosi {n(x['promosi'])} + listing {n(x['listing'])} + SDM JUAL {n(SD[t]['JUAL']['tot'])} + penyusutan JUAL {n(x['peny_jual'])} + kerugian piutang {n(x['bck'])} + engine {n(x['jual_engine'])} = **{n(x['bj'])}**.")
    w(f"- **Beban umum** = tunai {n(x['ga_tot'])} + SDM UMUM {n(SD[t]['UMUM']['tot'])} + penyusutan {n(x['peny_umum'])} + imbalan kerja {n(x['imbal'])} + amortisasi {n(pp['amort'])} = **{n(x['bu'])}**.")
    w(f"- **Lain-lain** = {n(x['laba_lepas'])} + {n(x['lain_in'])} − provisi {n(x['prov_b'])} = **{n(x['lain'])}**. **Laba usaha = {n(x['ebit'])}**; penyusutan {n(x['peny_tot'])}; EBITDA {n(x['ebitda'])}.")
    w(f"- **Beban keuangan** = kredit investasi {n(x['bunga_ki'])} + rekening koran {n(x['bunga_rk'])} + sewa {n(ls['bunga'])} + pembiayaan persediaan {n(x['bunga_stok'])} − pendapatan bunga {n(x['pdpt_bunga'])} = **{n(x['keu'])}**. Laba sebelum pajak **{n(x['lsp'])}**.")
    w(f"- **Pajak**: penghasilan kena pajak kumulatif {n(x['pkp'])}; PPh berjalan {n(x['pph_ytd'])}; beban kini **{n(x['pph'])}**; tangguhan {n(x['pt0'])} − {n(x['pt'])} = {n(x['b_pt'])}. **Laba bersih = {n(x['lb'])}**; OCI {n(x['oci'])}."); w()
    w(f'### {no}.12 PPN, modal kerja, neraca (K-80 sampai K-102)')
    tp = TPPN[t]; pm = val('L1.13.PORSI_PPN_MASUKAN', t)
    w(f"- PPN keluaran = {n(x['pend'])} × {q(tp)} = **{n(x['ppn_k'])}**. Dasar non-bahan = umum {n(x['ga_tot'])} + pool tunai {n(x['pool_tunai'])} + promosi {n(x['promosi'])} + listing {n(x['listing'])} + engine {n(x['jual_engine'])} = **{n(x['dasar_lain'])}**. PPN masukan = ({n(x['beli_b'])} + {n(x['dasar_lain'])} + {n(x['capex'])}) × {q(tp)} × {q(pm)} = **{n(x['ppn_m'])}**. Saldo = {n(x['ppn_awal'])} + keluaran − masukan − setoran {n(x['setor'])} = **{n(x['ppn_akhir'])}**.")
    w(f"- Utang PPh = {n(x['pph_awal'])} + {n(x['pph'])} − {n(x['pph25'])} = **{n(x['pph_akhir'])}**.")
    w('- Piutang: ' + '; '.join(f"{c} {n(NETO_C[t][c])} × {q(1 + val('L1.13.PORSI_KENA_PPN', t, c=c) * tp)} × {q(val('L1.14.DSO', t, c=c))} ÷ {D} = **{n(x['piut'][c])}**, cadangan {n(x['ckpn'][c])}" for c in C) + '.')
    w(f"- Utang usaha = {n(x['beli_b'])} × {q(1 + tp * pm)} × {q(val('L1.14.DPO_BAHAN', t))} ÷ {D} = **{n(x['ub'])}**; utang lain-lain = dasar non-bahan × {q(1 + tp * pm)} × {q(val('L1.14.DPO_LAIN', t))} ÷ {D} = **{n(x['ul'])}**; akrual = (umum + pool tunai) × {q(val('L1.12.HARI_AKRUAL', t))} ÷ {D} = **{n(x['akr'])}**.")
    w(f"- Aset modal kerja = piutang {n(sum(x['piut'].values()))} − cadangan {n(sum(x['ckpn'].values()))} + persediaan ({n(x['pers_bruto'])} − {n(x['pen_akhir'])}) + piutang prinsipal {n(x['piut_pr'])} + uang muka prinsipal {n(x['um_pr'])} + uang muka pemasok {n(x['umpk'])} + dibayar di muka {n(x['prepaid'])} = **{n(x['mka'])}**.")
    w(f"- Liabilitas modal kerja = utang usaha + lain-lain + uang muka pelanggan {n(sum(x['ump'].values()))} + akrual + THR {n(x['thr'])} + gaji {n(x['ug'])} + BPJS {n(x['ubp'])} + bonus {n(x['bon'])} + imbalan kerja {n(x['imb'])} + PPh + PPN + provisi {n(x['prov'])} + pembiayaan {n(x['pemb'])} = **{n(x['mkl'])}**.")
    w(f"- **Aset** = kas {n(x['kas'])} + modal kerja + aset tetap ({n(x['fa_h'])} − {n(x['fa_ak'])}) + AdP {n(x['adp'])} + hak guna {n(x['rou'])} + pajak tangguhan {n(x['pt'])} = **{n(x['aset'])}**. **Liabilitas** = modal kerja + pinjaman {n(x['ki'])} + rekening koran {n(x['rk'])} + sewa {n(x['liab_sewa'])} = **{n(x['liab'])}**. **Ekuitas** = {n(x['modal'])} + {n(x['sl'])} + {n(x['akum_oci'])} = **{n(x['ek'])}**."); w()
    w(f'### {no}.13 Arus kas (K-103, K-71)')
    w(f"- **Operasi** = {n(x['lb'])} + penyusutan {n(x['peny_tot'])} + pajak tangguhan {n(x['b_pt'])} − laba pelepasan {n(x['laba_lepas'])} − ({n(x['mka'])} − {n(x['mka0'])}) + ({n(x['mkl'])} − {n(x['mkl0'])}) − pengukuran kembali {n(x['ukur'])} = **{n(x['op'])}**.")
    w(f"- **Investasi** = {n(x['hasil'])} − {n(x['capex'])} = **{n(x['inv'])}**. **Pendanaan sebelum revolver** = − angsuran {n(x['angs'])} − pokok sewa {n(ls['pokok'])} − dividen {n(x['divi'])} = **{n(x['fin0'])}**.")
    w(f"- Kas sebelum revolver {n(x['kas_pre'])} lawan kas minimum {n0(x['kasmin'])}: revolver {n(x['rv'])}. Pendanaan **{n(x['fin'])}**. **Kas akhir** = {n(x['kas0'])} + {n(x['op'] + x['inv'] + x['fin'])} = **{n(x['kas'])}**."); w()
for i, t in enumerate(T): bulan(i + 3, i, t)
w('## 6. Pemeriksaan sendiri'); w()
tb(['Bulan', 'Aset', 'Liabilitas + ekuitas', 'Kas akhir', 'Kas menurut metode langsung', 'Pool dasar', 'Teralokasi + menganggur'],
   [[NB[t], n(R[t]['aset']), n(R[t]['liab'] + R[t]['ek']), n(R[t]['kas']), n(R[t]['kas_langsung']), n(sum(CO[t]['_']['pool'].values())),
     n(sum(CO[t][p]['ovh_alok'] for p in P) + CO[t]['_']['idle'])] for t in T])
cek = periksa(); assert all(v == 0 for _, _, v in cek)
w(f'{len(cek)} identitas diuji dengan pecahan penuh, semuanya bernilai nol: `tb_awal` lawan `saldo_awal` per akun, neraca, mutasi utang PPh, PPN, pinjaman, saldo laba, dan piutang prinsipal, jam awak lawan trip × jam per trip, insentif per kanal, kas tidak langsung lawan kas langsung, mutasi unit dan saldo Rp per produk, stok akhir sama dengan target, rabat per produk lawan per prinsipal, komponen klaim, pool, dan upah langsung. Akun neraca di baris `AKUN:` berjumlah nol tiap bulan, dan akun laba rugi menurut sifat (tanpa `IDLE`) sama dengan laba bersih kumulatif; keduanya diuji di `tulis.py`.')
open(OUT + '/KUNCI.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('KUNCI.md', len(L), 'baris')
