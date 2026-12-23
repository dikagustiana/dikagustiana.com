"""Pemeriksa penulis kebijakan PRD-72 (tidak menjalankan mesin).
1. KEBIJAKAN.md: tanpa [SESUAIKAN], tanpa id registry selain id DAFTAR-INPUT/POS-RINCI/POS-SALDO, tanpa nama fungsi rumus.
2. MUTASI.csv: potongan 'lama' ada di rumus baris id-nya.
3. Hitung tangan engine E11 menurut kalimat KEBIJAKAN (B1-E1) dari masukan/, dibanding hasil mesin yang SUDAH ada
   (argumen 1, mis. /tmp/p72; boleh dilewati). Ini memeriksa bahwa kalimat kebijakan cukup dan tidak ambigu.
Pakai: python3 -I periksa_penulis.py [folder_hasil]"""
import csv, re, sys, os
BT = '/home/claude/backtest/PRD-72'
ok = True
# 1
teks = open(BT + '/KEBIJAKAN.md', encoding='utf-8').read()
boleh = set()
for f in ('DAFTAR-INPUT.csv', 'POS-RINCI.csv', 'POS-SALDO.csv'):
    boleh |= {r['id'] for r in csv.DictReader(open(BT + '/' + f, encoding='utf-8'))}
if '[SESUAIKAN]' in teks or '[BAGIAN' in teks: print('SISA PENANDA'); ok = False
ids = set(re.findall(r'\b(L[123]\.[A-Z0-9]+\.[A-Z0-9_]+|L2\.(?:IF|E\d+)\.[A-Z0-9_]+)', teks))
# singkatan "mengisi L2.E11.A, B, C" dibaca sebagai id lengkap
salah = sorted(i for i in ids if i not in boleh)
print('id di KEBIJAKAN:', len(ids), '| tidak dikenal:', salah or '-'); ok &= not salah
for fn in ('JUMLAH_', 'AWAL(', 'MAKS(', 'JIKA(', 'GARIS_LURUS', 'SUSUN_', 'PILIH_BASIS'):
    if fn in re.sub(r'\bL[123]\.[A-Z0-9.]+[A-Z0-9_]+', '', teks): print('FUNGSI RUMUS DI KEBIJAKAN:', fn); ok = False
# 2
reg = {}
for f in os.listdir(BT + '/paket'):
    if f.startswith('registry-'):
        for r in csv.DictReader(open(BT + '/paket/' + f, encoding='utf-8')): reg[r['id']] = r['rumus']
mp = BT + '/tertutup/MUTASI.csv'
if os.path.exists(mp):
    M = list(csv.DictReader(open(mp, encoding='utf-8')))
    for m in M:
        if m['id'] not in reg or m['lama'] not in reg[m['id']]:
            print('MUTASI TIDAK TERPASANG:', m['nama']); ok = False
        elif reg[m['id']].count(m['lama']) > 1: print('  catatan: lama muncul >1 kali, hanya pertama diganti:', m['nama'])
    print('mutasi:', len(M))
# 3 hitung tangan E11
if len(sys.argv) > 1:
    P = ['2027-01', '2027-02', '2027-03']; HK = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
    I = {}
    for r in csv.DictReader(open(BT + '/masukan/isian.csv', encoding='utf-8')):
        I.setdefault(r['id'], []).append((r['indeks'], r['periode'], r['nilai']))
    def v(i, p, **ix):
        kunci = '|'.join(sorted(f'{k}={x}' for k, x in ix.items()))
        for ind, per, nil in I.get(i, []):
            if '|'.join(sorted(ind.split('|'))) == kunci and per in ('*', p):
                try: return float(nil)
                except ValueError: return nil
        return 0.0
    S = {}
    for r in csv.DictReader(open(BT + '/masukan/saldo_awal.csv', encoding='utf-8')):
        S[(r['id'], '|'.join(sorted(r['indeks'].split('|'))))] = float(r['nilai'])
    def s0(i, **ix): return S.get((i, '|'.join(sorted(f'{k}={x}' for k, x in ix.items()))), 0.0)
    R = ['kluster rumah tapak tahap awal', 'kluster rumah tapak tahap lanjutan', 'kawasan apartemen dan ruko']
    Y = ['rumah tapak subsidi', 'rumah tapak komersial', 'unit apartemen', 'ruko']
    L = 'L3.PRD72.'
    H = {}
    for r in csv.DictReader(open(sys.argv[1] + '/hasil.csv', encoding='utf-8')):
        try: H[(r['id'], r['indeks'], r['periode'])] = float(r['nilai'])
        except ValueError: pass
    # pinjaman dan bunga dari hasil lapis umum (bukan bagian E11)
    st = {}  # keadaan per sel
    def g(n, *k): return st.get((n,) + k, None)
    for r in R:
        for y in Y:
            for n in ('STOK_TERJUAL', 'STOK_PPJB', 'STOK_SELESAI', 'KUM_JUAL', 'KUM_SERAH', 'UM_KUM', 'AKRESI_KUM', 'KUM_PDPT_WAKTU',
                      'KUM_HPP_WAKTU', 'NETO_KONTRAK', 'TAGIHAN_SISA', 'KPR_TAHAN_SALDO', 'ASET_KOMISI', 'CAD_NRV', 'UTANG_REFUND'):
                st[(n, r, y)] = s0('L2.E11.' + n, r=r, y=y)
        for n in ('BANK_M2', 'BANK_RP', 'KEMBANG_M2', 'KEMBANG_RP', 'RE_NETO', 'RE_RP', 'UM_LAHAN', 'KUM_TAGIH_K', 'KUM_BIAYA', 'UTANG_RETENSI', 'UM_KONTR', 'PROVISI_GARANSI'):
            st[(n, r)] = s0('L2.E11.' + n, r=r)
    beda = 0
    def cek(id_, ind, p, nilai):
        global beda
        m = H.get((id_, ind, p))
        if m is None or abs(m - nilai) > max(0.5, 1e-9 * abs(nilai)):
            beda += 1; print('  BEDA', id_, ind, p, 'tangan', round(nilai, 2), 'mesin', m)
    for p in P:
        hk = HK[p]; ppn = v('L1.13.TARIF_PPN', p); pm = v('L1.13.PORSI_PPN_MASUKAN', p)
        idx = 1.0
        for q in P[:P.index(p) + 1]: idx *= 1 + v('L1.1.INFLASI', q)
        sep = {r: v(L + 'SEPANJANG_L3', p, r=r) for r in R}
        # unit dan uang muka
        new = {}
        for r in R:
            for y in Y:
                harga = v(L + 'HARGA_M2', p, r=r, y=y) * v(L + 'LUAS_BANGUNAN_TIPE', p, y=y)
                pesan = v(L + 'PESAN_TIPE', p, r=r, y=y); ppjb = v(L + 'PPJB_TIPE', p, r=r, y=y); batal = v(L + 'BATAL_TIPE', p, r=r, y=y)
                s0t = g('STOK_TERJUAL', r, y) + pesan; s0p = g('STOK_PPJB', r, y) + ppjb
                js = g('STOK_SELESAI', r, y) + v(L + 'SELESAI_BANGUN', p, r=r, y=y)
                serah = min(v(L + 'SERAH_JADWAL', p, r=r, y=y), s0t - batal, max(0, s0p - batal), js)
                rs = serah / s0t if s0t else 0; rb = batal / s0t if s0t else 0
                pen = pesan * v(L + 'TANDA_JADI_L3', p, r=r, y=y) + ppjb * v(L + 'DP_PPJB', p, r=r, y=y) + g('STOK_PPJB', r, y) * v(L + 'CICILAN_DP', p, r=r, y=y)
                umb = g('UM_KUM', r, y) + pen
                akr = g('UM_KUM', r, y) * v(L + 'PORSI_UM_JAUH', p, r=r) * v(L + 'TARIF_DISKONTO_L3', p) / 12
                akb = g('AKRESI_KUM', r, y) + akr
                kumj = g('KUM_JUAL', r, y) + pesan - batal
                new[(r, y)] = dict(harga=harga, pesan=pesan, ppjb=ppjb, batal=batal, s0t=s0t, s0p=s0p, js=js, serah=serah, rs=rs, rb=rb, pen=pen,
                                   uls=umb * rs, ulb=umb * rb, akr=akr, als=akb * rs, alb=akb * rb, kumj=kumj)
        # tanah, kontraktor
        T = {}
        for r in R:
            nt = v(L + 'LUAS_LAHAN_BELI', p, r=r) * v(L + 'HARGA_LAHAN_M2', p, r=r)
            per = nt + nt * v(L + 'TARIF_BPHTB', p) + v(L + 'BIAYA_IZIN', p, r=r)
            beli = v(L + 'LUAS_LAHAN_BELI', p, r=r); kk = v(L + 'LAHAN_KE_KEMBANG', p, r=r)
            pen_b = g('BANK_M2', r) + beli
            rata = (g('BANK_RP', r) + per) / pen_b if pen_b else 0
            kkr = kk * rata
            ke_re_m2 = sum(v(L + 'MULAI_BANGUN', p, r=r, y=y) * v(L + 'LUAS_TANAH_TIPE', p, y=y) for y in Y)
            tb = v(L + 'NILAI_KONTRAK_BANGUN', p, r=r) * v(L + 'PROGRES_BANGUN', p, r=r)
            tp = v(L + 'NILAI_KONTRAK_INFRA', p, r=r) * v(L + 'PROGRES_INFRA', p, r=r)
            pk = g('KEMBANG_M2', r) + kk
            kere = ke_re_m2 * ((g('KEMBANG_RP', r) + kkr + tp) / pk if pk else 0)
            ktk = g('KUM_TAGIH_K', r) + tb + tp
            nk = v(L + 'NILAI_KONTRAK_BANGUN', p, r=r) + v(L + 'NILAI_KONTRAK_INFRA', p, r=r)
            pct = min(1, ktk / nk) if nk else 0
            T[r] = dict(per=per, kkr=kkr, kere=kere, tb=tb, tp=tp, pct=pct, ktk=ktk, nt=nt, beli=beli, kk=kk, ke_re_m2=ke_re_m2)
        # bunga
        bunga = sum(H.get(('L1.12.BUNGA', 'f=' + f, p), 0) for f in ('kredit investasi', 'rekening koran'))
        pin0 = sum((H.get(('L1.12.PINJAMAN', 'f=' + f, P[P.index(p) - 1]), 0) if p != P[0] else s0('L1.12.PINJAMAN', f=f)) for f in ('kredit investasi', 'rekening koran'))
        tef = bunga / pin0 if pin0 else 0
        pot = {}
        for r in R:
            ur = sum(v(L + 'UNIT_PER_TIPE', p, r=r, y=y) for y in Y)
            pt = sum(new[(r, y)]['kumj'] for y in Y) / ur if ur else 0
            pot[r] = (g('KEMBANG_RP', r) + g('RE_RP', r)) * v(L + 'AKTIF_BANGUN', p, r=r) * (1 - sep[r] * pt) * tef
        btot = min(sum(pot.values()), bunga); bkr = {r: btot * pot[r] / sum(pot.values()) if sum(pot.values()) else 0 for r in R}
        cek('L2.E11.BUNGA_KAP_TOTAL', '', p, btot)
        # overhead
        porsi = v(L + 'PORSI_E11', p)
        sdm = {k: H[('L1.9.BIAYA_SDM', 'k=' + k, p)] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK')}
        peny = H[('L1.11.PENY_TUJUAN', 'u=PABRIK', p)] + H.get(('L1.12.PENY_ROU_TUJUAN', 'u=PABRIK', p), 0)
        pools = [('SDM langsung proyek', sdm['LANGSUNG'] * porsi, 'jo'), ('SDM tidak langsung proyek', sdm['TIDAK_LANGSUNG'] * porsi, 'jo'),
                 ('staf proyek', sdm['STAF_PABRIK'] * porsi, 'jo'), ('penyusutan alat dan fasilitas proyek', peny * porsi, 'jm'),
                 ('perizinan dan legalitas', v(L + 'BIAYA_PERIZINAN_DASAR', p) * idx, 'vol'), ('keamanan dan kebersihan lokasi', v(L + 'BIAYA_KEAMANAN_DASAR', p) * idx, 'luas'),
                 ('asuransi pekerjaan konstruksi', v(L + 'BIAYA_ASURANSI_CAR_DASAR', p) * idx, 'luas'), ('pemeliharaan lokasi dan fasilitas sementara', v(L + 'BIAYA_PEML_LOKASI_DASAR', p) * idx, 'luas')]
        bas = {r: dict(jo=v(L + 'JAM_TIM_PROYEK', p, r=r), jm=v(L + 'JAM_ALAT_PROYEK', p, r=r), luas=v(L + 'LUAS_LOKASI_AKTIF', p, r=r),
                       vol=sum(v(L + 'MULAI_BANGUN', p, r=r, y=y) + v(L + 'SELESAI_BANGUN', p, r=r, y=y) for y in Y)) for r in R}
        fs = min(1, sum(bas[r]['luas'] for r in R) / v(L + 'LUAS_LOKASI_NORMAL', p))
        idle = 0; ovh = {r: 0 for r in R}
        for nama, nil, b in pools:
            var = nil * v('L2.E11.POOL_VAR_PCT', p, g=nama); tet = nil - var; dis = tet * fs; idle += tet - dis
            tb_ = sum(bas[r][b] for r in R)
            if tb_:
                for r in R: ovh[r] += (var + dis) * bas[r][b] / tb_
            else: idle += var + dis
        cek('L2.E11.IDLE', '', p, idle)
        # biaya, HPP
        pdpt_kls = {}; hpp_tot = 0; nrv_tot = 0; gar_tot = 0
        for r in R:
            terjadi = T[r]['kkr'] + T[r]['tb'] + T[r]['tp'] + bkr[r] + ovh[r]
            kumb = g('KUM_BIAYA', r) + terjadi; est = kumb + v(L + 'SISA_BIAYA_L3', p, r=r)
            njr = {y: v(L + 'UNIT_PER_TIPE', p, r=r, y=y) * new[(r, y)]['harga'] for y in Y}; snj = sum(njr.values())
            hpp_r = 0
            for y in Y:
                n = new[(r, y)]; ur = v(L + 'UNIT_PER_TIPE', p, r=r, y=y); lj = v(L + 'LUAS_BANGUNAN_TIPE', p, y=y)
                alok = est * njr[y] / snj
                bu = (alok / (ur * lj) if ur * lj else 0) * lj
                hpp_t = (1 - sep[r]) * n['serah'] * bu
                khw = sep[r] * T[r]['pct'] * n['kumj'] * bu
                hpp = hpp_t + khw - g('KUM_HPP_WAKTU', r, y); hpp_r += hpp
                ptitik = (1 - sep[r]) * n['serah'] * n['harga']
                kpw = sep[r] * T[r]['pct'] * n['kumj'] * n['harga']
                pdpt = ptitik + kpw - g('KUM_PDPT_WAKTU', r, y) + n['als']
                cek('L2.E11.PDPT_PROPERTI', f'r={r}|y={y}', p, pdpt)
                cek('L2.E11.HPP_PROPERTI', f'r={r}|y={y}', p, hpp)
                kls = v(L + 'KELAS_TIPE', p, y=y); pdpt_kls[kls] = pdpt_kls.get(kls, 0) + pdpt
                stok_sel = n['js'] - n['serah']; stok_t = n['s0t'] - n['serah'] - n['batal']
                cad = max(0, stok_sel - stok_t) * max(0, bu - v(L + 'NRV_PER_UNIT', p, y=y))
                nrv_tot += cad - g('CAD_NRV', r, y); gar_tot += n['serah'] * v(L + 'GARANSI_PER_UNIT', p, y=y)
                st[('CAD_NRV', r, y)] = cad; st[('KUM_HPP_WAKTU', r, y)] = khw; st[('KUM_PDPT_WAKTU', r, y)] = kpw
                st[('STOK_TERJUAL', r, y)] = stok_t; st[('STOK_SELESAI', r, y)] = stok_sel
                st[('STOK_PPJB', r, y)] = max(0, n['s0p'] - n['serah'] - n['batal']); st[('KUM_JUAL', r, y)] = n['kumj']
                st[('UM_KUM', r, y)] = g('UM_KUM', r, y) + n['pen'] - n['uls'] - n['ulb']
                st[('AKRESI_KUM', r, y)] = g('AKRESI_KUM', r, y) + n['akr'] - n['als'] - n['alb']
            neto = g('RE_NETO', r) + T[r]['kere'] + T[r]['tb'] + bkr[r] + ovh[r] - hpp_r
            cek('L2.E11.RE_RP', f'r={r}', p, max(0, neto)); hpp_tot += hpp_r
            st[('RE_NETO', r)] = neto; st[('RE_RP', r)] = max(0, neto); st[('KUM_BIAYA', r)] = kumb; st[('KUM_TAGIH_K', r)] = T[r]['ktk']
            st[('BANK_M2', r)] = g('BANK_M2', r) + T[r]['beli'] - T[r]['kk']; st[('BANK_RP', r)] = g('BANK_RP', r) + T[r]['per'] - T[r]['kkr']
            st[('KEMBANG_M2', r)] = g('KEMBANG_M2', r) + T[r]['kk'] - T[r]['ke_re_m2']
            st[('KEMBANG_RP', r)] = g('KEMBANG_RP', r) + T[r]['kkr'] + T[r]['tp'] - T[r]['kere']
            cek('L2.E11.KEMBANG_RP', f'r={r}', p, st[('KEMBANG_RP', r)]); cek('L2.E11.BANK_RP', f'r={r}', p, st[('BANK_RP', r)])
        for kls, x in pdpt_kls.items(): cek('L2.E11.IF_PDPT_NETO', f'c={kls}', p, x)
        hpp_if = hpp_tot + gar_tot + nrv_tot + idle + sum(v(L + 'BEBAN_KAWASAN_L3', p, r=r) for r in R)
        cek('L2.E11.IF_HPP', '', p, hpp_if)
    print('hitung tangan E11 lawan mesin: beda', beda); ok &= beda == 0

# 4 komposisi lapis umum menurut kalimat K-80, K-81, K-90, K-91, K-100, K-103 dari nilai engine di hasil mesin
if len(sys.argv) > 1:
    def h(i, ind='', p=None): return H.get((i, ind, p), 0.0)
    K = ['penjualan rumah tapak', 'penjualan apartemen dan ruko', 'sewa ritel', 'sewa perkantoran']
    b2 = 0
    def c2(nama, p, tangan, mesin):
        global b2
        if abs(tangan - mesin) > max(0.5, 1e-9 * abs(mesin)): b2 += 1; print('  BEDA', nama, p, round(tangan, 2), round(mesin, 2))
    for p in P:
        hk = HK[p]; ppn = 0.11; pm = 0.8
        porsi_int = {'penjualan apartemen dan ruko': 0.05}
        kena = {'penjualan rumah tapak': 0.6}
        dpp = 0; piut = 0
        for c in K:
            if c.startswith('penjualan'):
                kas = sum(h('L2.E11.KAS_DITERIMA', f'r={r}|y={y}', p) for r in R for y in Y if v(L + 'KELAS_TIPE', p, y=y) == c)
                ts = sum(h('L2.E11.TAGIHAN_SISA', f'r={r}|y={y}', p) for r in R for y in Y if v(L + 'KELAS_TIPE', p, y=y) == c)
                d = kas * (1 - porsi_int.get(c, 0)); dt = ts * (1 - porsi_int.get(c, 0))
            else:
                n = h('L2.E5.PDPT_NETO_KANAL', 'c=' + c, p); dm = h('L2.E5.DIAKUI_MUKA', 'c=' + c, p); sl = h('L2.E5.SELISIH_SEWA', 'c=' + c, p)
                tm = v(L + 'SEWA_DITERIMA_MUKA', p, c=c)
                d = n - dm - sl + tm; dt = n - dm - sl
            dpp += d * kena.get(c, 1)
            pi = dt * (1 + kena.get(c, 1) * ppn) * v('L1.14.DSO', p, c=c) / hk; piut += pi
            c2('piutang ' + c, p, pi, h('L1.14.PIUTANG', 'c=' + c, p))
        iuran = sum(h('L2.E11.PDPT_IURAN', f'r={r}|y={y}', p) for r in R for y in Y)
        c2('PPN keluaran', p, (dpp + iuran) * ppn, h('L1.13.PPN_KELUARAN', '', p))
        pint = sum(h('L2.E11.IF_PDPT_NETO', 'c=' + c, p) * porsi_int.get(c, 0) for c in K)
        c2('pendapatan internal', p, pint, h('L2.IF.PDPT_INTERNAL', '', p))
        beli = h('L2.E5.BELI_RP', 'm=bahan pemeliharaan gedung', p)
        tagk = sum(v(L + 'NILAI_KONTRAK_BANGUN', p, r=r) * v(L + 'PROGRES_BANGUN', p, r=r) + v(L + 'NILAI_KONTRAK_INFRA', p, r=r) * v(L + 'PROGRES_INFRA', p, r=r) for r in R)
        capex = v('L1.11.CAPEX', p, a='alat berat baru'); prop = v(L + 'PEROLEHAN_PROPERTI_SEWA', p)
        dbl = h('L1.13.DASAR_BELI_LAIN', '', p)
        ovh = h('L2.E11.IF_OVH_TUNAI', '', p) + h('L2.E5.IF_OVH_TUNAI', '', p)
        c2('dasar beli lain', p, h('L1.10.TOTAL_TUNAI', '', p) + ovh + h('L1.8.PROMOSI', '', p) + v('L1.8.LISTING', p, c='sewa ritel') + v('L2.E5.BEBAN_JUAL_LAIN', p, c='sewa ritel'), dbl)
        c2('PPN masukan', p, (beli - pint + dbl + capex + tagk + prop) * ppn * pm, h('L1.13.PPN_MASUKAN', '', p))
        c2('utang bahan', p, (beli - pint) * (1 + ppn * pm) * 30 / hk, h('L1.14.UTANG_BAHAN', '', p))
        pend = sum(h('L2.E11.IF_PDPT_NETO', 'c=' + c, p) + h('L2.E5.PDPT_NETO_KANAL', 'c=' + c, p) for c in K) + iuran - pint
        c2('pendapatan', p, pend, h('L1.15.PENDAPATAN', '', p))
        c2('HPP', p, h('L2.E11.IF_HPP', '', p) + h('L2.E5.IF_HPP', '', p) - pint, h('L1.15.HPP', '', p))
        c2('komisi ritel', p, (h('L2.E5.PDPT_NETO_KANAL', 'c=sewa ritel', p)) * 0.01, h('L1.8.KOMISI', 'c=sewa ritel', p))
        c2('investasi', p, v('L1.11.HASIL_JUAL', p, a='kendaraan operasional') - capex - prop, h('L1.15.AK_INVESTASI', '', p))
    print('komposisi lapis umum: beda', b2)
    ok &= b2 == 0
print('PERIKSA', 'LULUS' if ok else 'GAGAL')
