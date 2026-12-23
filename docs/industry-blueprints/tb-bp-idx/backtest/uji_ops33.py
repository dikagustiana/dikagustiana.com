"""Uji paket kerja keenam "OPS-33 bisa dihitung" (BP-SKEMA §16): peta bahan dapur -> produk gudang (L3.OPS33.PRODUK_ASAL), kiriman gudang
ke dapur, harga transfer, eliminasi penjualan antar-engine, dan pengaruhnya ke laba.

Harapan dihitung TANGAN di bagian "harapan" di bawah, dengan pecahan tepat, dari angka skenario REKAAN (skenario_ops33/tulis_masukan.py) yang
ditulis ulang di sini; tidak ada rumus registry yang disalin dan mesin belum dijalankan saat harapan dihitung. Aturan yang dipakai adalah
kebijakan bisnis paket (rata-rata bergerak gudang dan dapur, stok target hari ke depan, transfer sebesar biaya, eliminasi sekali), bukan
teks rumus. Angka skenario dicocokkan dulu dengan masukan/isian.csv supaya harapan tidak diam-diam berbeda dari data.

Varian (masukan disalin ke folder sementara; masukan asli tidak diubah):
  V0  dasar: peta protein <- daging dan ayam beku, sayur dan buah <- sayur dan buah segar, bahan kering dan bumbu <- bahan kering dan bumbu
  V1  harga beli daging dan ayam beku naik 10% di ketiga bulan                     -> harga transfer protein naik; laba turun sebesar hitungan tangan
  V2  peta sayur dan buah dikosongkan (bahan tetap INTERNAL)                       -> tanpa kiriman sayur, harga transfer nol, BUKAN galat;
                                                                                     cek bahan keluar-masuk menunjukkan selisihnya
  V3  sayur dan buah dipetakan ke bahan kering dan bumbu (dua bahan, satu produk)   -> kiriman produk itu = jumlah kedua bahan
  V4  skenario harga bahan +5% (L1.17.SKEN_BAHAN)                                   -> harga beli dapur tetap = biaya gudang (skenario netral)
  V5  skenario volume +10% (L1.17.SKEN_VOL)                                         -> kiriman gudang sesudah skenario = beli dapur (relasi)
Laba: selisih laba sebelum pajak (L1.15.LSP) varian terhadap V0 = -(selisih susut dan afkir gudang) - (selisih biaya bahan INTERNAL di beban
pokok dapur). Penjualan internal tidak mengubah laba (dieliminasi; harga transfer = biaya), jadi yang tersisa hanya jalur itu.
Pakai: python3 -I uji_ops33.py [--mutasi]"""
import csv, os, re, shutil, subprocess, sys, tempfile
from fractions import Fraction as F
from decimal import Decimal

MESIN = '/home/claude/mesin/hitung.py'
PAKET = '/home/claude/kerja/paket/OPS-33'
MASUK = '/home/claude/backtest/OPS-33/masukan'
BLN = ['2027-01', '2027-02', '2027-03']
HK = [31, 28, 31]                                                        # hari kalender
K3 = 'L3.OPS33.'

# ===================================================================== angka skenario (ditulis ulang dari skenario REKAAN)
DAG, SAY, KER = 'daging dan ayam beku', 'sayur dan buah segar', 'bahan kering dan bumbu'
MKN, MIN, CAM = 'menu makanan utama', 'menu minuman', 'camilan dan dessert'
DIN, TAW, DLV = 'dine-in', 'take-away', 'delivery online'
PRO, SBU, BKB, SUS, KMS = 'protein', 'sayur dan buah', 'bahan kering dan bumbu', 'susu dan minuman dasar', 'kemasan'
UTM, TRS = 'area duduk utama', 'teras dan area luar'
INTERNAL = [PRO, SBU, BKB]
PETA0 = {PRO: DAG, SBU: SAY, BKB: KER}
TX_DINE = {UTM: [3600, 3150, 3900], TRS: [1100, 1000, 1300]}; COVER_TX = {UTM: F(5, 2), TRS: 2}
KURSI = {UTM: [100, 100, 100], TRS: [40, 30, 40]}; HARI_TUTUP = [0, 0, 1]; JAM_BUKA = {UTM: 12, TRS: 10}; JAM_DUDUK = {UTM: F(3, 2), TRS: F(5, 4)}
LAYANAN = {UTM: 5000, TRS: 3000}                                         # biaya layanan per cover
PORSI_COVER = {MKN: F(9, 10), MIN: F(11, 10), CAM: F(2, 5)}
TX_TA, TX_DLV = [2400, 2100, 2600], [3000, 2700, 3300]
PORSI_TA = {MKN: F(6, 5), MIN: F(4, 5), CAM: F(3, 10)}; PORSI_DLV = {MKN: F(3, 2), MIN: 1, CAM: F(2, 5)}
HARGA_MENU = {MKN: [45000, 45000, 50000], MIN: [20000, 20000, 23000], CAM: [25000, 25000, 28000]}   # dine-in, take-away, delivery
DISKON_DLV, VOID_DIN = F(1, 10), F(1, 200)
GRAM = {(MKN, PRO): F(3, 20), (MKN, SBU): F(2, 25), (MKN, BKB): F(3, 100), (MKN, KMS): F(1, 2), (MIN, SUS): F(3, 25), (MIN, BKB): F(1, 50),
        (MIN, KMS): F(2, 5), (CAM, BKB): F(3, 50), (CAM, SUS): F(3, 100), (CAM, SBU): F(1, 20), (CAM, KMS): F(1, 2)}
LOSS = {MKN: F(1, 20), MIN: 0, CAM: F(1, 50)}                           # susut di stasiun pertama (persiapan); stasiun lain tanpa reject
OVER = {PRO: F(1, 50), SBU: F(1, 25)}
DIO2 = {PRO: 2, SBU: 1, BKB: 4, SUS: 3, KMS: 10}
STOK2 = {PRO: (90, 84000), SBU: (30, 17500), BKB: (60, 31000), SUS: (110, 22000), KMS: (9000, 1500)}
HB = {DAG: [85000, 85000, 88000], SAY: [18000, 20000, 18000], KER: [32000, 32000, 32000]}
# lead time, siklus pesan, hari par level, waste (dari stok awal bulan), hapus umur (dari stok awal), tolak saat terima
POL = {DAG: (3, 4, 2, F(1, 100), 0, F(1, 200)), SAY: (1, 2, 1, F(1, 20), F(1, 50), F(1, 50)), KER: (5, 7, 3, F(1, 200), 0, 0)}
STOK1 = {DAG: (380, 84000), SAY: (120, 17500), KER: (900, 31000)}


def cocokkan_skenario():
    """Angka di atas harus sama dengan masukan/isian.csv (bukan rumus, hanya data)."""
    isi = {}
    for r in csv.DictReader(open(MASUK + '/isian.csv', encoding='utf-8')):
        isi[(r['id'], r['indeks'], r['periode'])] = F(r['nilai']) if re.fullmatch(r'-?[\d.]+', r['nilai']) else r['nilai']
    def v(i, x, t):
        return isi.get((i, x, t), isi.get((i, x, '*')))
    salah = []
    def harus(i, x, t, w):
        if v(i, x, t) != w: salah.append((i, x, t, v(i, x, t), w))
    for k, t in enumerate(BLN):
        for z in (UTM, TRS): harus(K3 + 'TRANSAKSI_DINE_IN', f't={z}', t, TX_DINE[z][k])
        harus(K3 + 'TRANSAKSI_TAKE_AWAY', '', t, TX_TA[k]); harus(K3 + 'TRANSAKSI_DELIVERY', '', t, TX_DLV[k])
        for p in HB: harus(K3 + 'HARGA_BELI_KG', f'p={p}', t, HB[p][k])
        for p, c in ((MKN, DIN), (MIN, TAW), (CAM, DLV)): harus(K3 + 'HARGA_MENU', f'p={p}|c={c}', t, HARGA_MENU[p][[DIN, TAW, DLV].index(c)])
    for z in (UTM, TRS):
        harus(K3 + 'COVER_PER_TX', f't={z}', '*', COVER_TX[z]); harus(K3 + 'KURSI', f't={z}', '*', KURSI[z][0])
        harus(K3 + 'JAM_BUKA', f't={z}', '*', JAM_BUKA[z]); harus(K3 + 'JAM_DUDUK', f't={z}', '*', JAM_DUDUK[z])
        harus(K3 + 'BIAYA_LAYANAN_COVER', f't={z}', '*', LAYANAN[z])
    harus(K3 + 'KURSI_TUTUP', f't={TRS}', '2027-02', 10)
    for p in PORSI_COVER:
        harus(K3 + 'PORSI_PER_COVER', f'p={p}', '*', PORSI_COVER[p]); harus(K3 + 'PORSI_TX_TA', f'p={p}', '*', PORSI_TA[p])
        harus(K3 + 'PORSI_TX_DLV', f'p={p}', '*', PORSI_DLV[p])
        harus(K3 + 'DISKON_PROMO_PCT', f'p={p}|c={DLV}', '*', DISKON_DLV); harus(K3 + 'VOID_PCT', f'p={p}|c={DIN}', '*', VOID_DIN)
        harus(K3 + 'LOSS_PREP_PCT', f'p={p}', '*', LOSS[p] or None)
    for (p, m), g in GRAM.items(): harus(K3 + 'GRAMASI', f'p={p}|m={m}', '*', g)
    for m in DIO2: harus('L2.E2.DIO_BAHAN', f'm={m}', '*', DIO2[m]); harus(K3 + 'OVERPORSI_PCT', f'm={m}', '*', OVER.get(m))
    for m, p in PETA0.items(): harus(K3 + 'PRODUK_ASAL', f'm={m}', '*', p)
    for p, (lt, sk, pg, su, ha, tt) in POL.items():
        harus(K3 + 'LEAD_TIME_BAHAN', f'p={p}', '*', lt); harus(K3 + 'SIKLUS_PESAN_BAHAN', f'p={p}', '*', sk)
        harus(K3 + 'HARI_PAR_LEVEL', f'p={p}', '*', pg); harus(K3 + 'WASTE_PCT', f'p={p}', '*', su)
        harus(K3 + 'HAPUS_UMUR_PCT', f'p={p}', '*', ha or None); harus(K3 + 'TOLAK_TERIMA_PCT', f'p={p}', '*', tt or None)
        harus(K3 + 'PEMENUHAN_DAPUR', f'p={p}', '*', 1)
    harus(K3 + 'PORSI_TRANSFER_DAPUR', '', '*', 1)
    sa = {(r['id'], r['indeks']): F(r['nilai']) for r in csv.DictReader(open(MASUK + '/saldo_awal.csv', encoding='utf-8'))}
    for m, (u, h) in STOK2.items():
        if sa.get(('L2.E2.STOK_UNIT', f'm={m}')) != u or sa.get(('L2.E2.SALDO_BAHAN', f'm={m}')) != u * h: salah.append(('stok dapur', m))
    for p, (u, h) in STOK1.items():
        if sa.get(('L2.E1.STOK_UNIT', f'p={p}')) != u or sa.get(('L2.E1.SALDO_DAGANG', f'p={p}')) != u * h: salah.append(('stok gudang', p))
    if salah: raise SystemExit(f'angka skenario di uji beda dengan masukan: {salah[:5]}')


# ===================================================================== harapan (hitung tangan, sebelum mesin)
def harapan(peta=PETA0, harga=HB, sken_bahan=0):
    """Satu varian: kuantitas dan rupiah aliran gudang -> dapur per bulan, pecahan tepat."""
    H = {'kirim': {}, 'ht': {}, 'hpp1': {}, 'beli2': {}, 'beli2_rp': {}, 'internal': [], 'susut_rp': [], 'bahan_int': [], 'pdpt': [], 'keluar_masuk': []}
    # ruang makan: cover = transaksi x cover per transaksi; kapasitas kursi x hari buka x (jam buka / jam duduk) tidak terlampaui
    cover = []
    for k in range(3):
        n = 0
        for z in (UTM, TRS):
            d = TX_DINE[z][k] * COVER_TX[z]
            assert d <= KURSI[z][k] * (HK[k] - HARI_TUTUP[k]) * JAM_BUKA[z] / JAM_DUDUK[z], (z, k)
            n += d
        cover.append(n)
    # dapur: porsi terjual per kanal; tanpa stok menu, produksi = terjual; masuk stasiun pertama = produksi / (1 - susut persiapan)
    vol = {(p, c): [] for p in PORSI_COVER for c in (DIN, TAW, DLV)}
    for k in range(3):
        for p in PORSI_COVER:
            vol[p, DIN].append(cover[k] * PORSI_COVER[p]); vol[p, TAW].append(TX_TA[k] * PORSI_TA[p]); vol[p, DLV].append(TX_DLV[k] * PORSI_DLV[p])
    masuk = {p: [sum(vol[p, c][k] for c in (DIN, TAW, DLV)) / (1 - LOSS[p]) for k in range(3)] for p in PORSI_COVER}
    pakai = {m: [sum(g * masuk[p][k] * (1 + OVER.get(m, 0)) for (p, mm), g in GRAM.items() if mm == m) for k in range(3)] for m in DIO2}
    # pendapatan konsolidasi: menu (diskon delivery, void dine-in) + biaya layanan cover; penjualan gudang ke dapur tidak ada di luar
    for k in range(3):
        s = 0
        for p in PORSI_COVER:
            for ci, c in enumerate((DIN, TAW, DLV)):
                kot = vol[p, c][k] * HARGA_MENU[p][ci]
                dis = kot * DISKON_DLV if c == DLV else 0
                s += (kot - dis) * (1 - (VOID_DIN if c == DIN else 0))
        s += sum(TX_DINE[z][k] * COVER_TX[z] * LAYANAN[z] for z in (UTM, TRS))
        H['pdpt'].append(s)
    # beli dapur: pakai + stok target (hari ke depan dari pakai bulan berikut; bulan terakhir memakai bulan itu) - stok awal
    beli2, st2 = {}, {m: F(STOK2[m][0]) for m in DIO2}
    for k in range(3):
        for m in DIO2:
            nxt = pakai[m][min(k + 1, 2)]
            b = max(F(0), pakai[m][k] + nxt * DIO2[m] / HK[k] - st2[m])
            beli2.setdefault(m, []).append(b); st2[m] += b - pakai[m][k]
    H['beli2'] = beli2
    # gudang: kiriman per produk = beli dapur bahan yang produk asalnya produk itu; rata-rata bergerak
    kirim = {p: [sum(beli2[m][k] for m, q in peta.items() if q == p) for k in range(3)] for p in POL}
    H['kirim'] = kirim
    s1 = {p: F(STOK1[p][0]) for p in POL}; v1 = {p: F(STOK1[p][0] * STOK1[p][1]) for p in POL}
    for k in range(3):
        sus = 0
        for p, (lt, sk, pg, su, ha, tt) in POL.items():
            vj = kirim[p][k]
            u_sus, u_hap = s1[p] * su, s1[p] * ha
            target = kirim[p][min(k + 1, 2)] * (lt + sk + pg) / HK[k]
            keb = max(F(0), vj + u_hap + u_sus + target - s1[p])
            beli = keb / (1 - tt)
            h = harga[p][k] * (1 + sken_bahan)
            nilai_masuk = beli * h - beli * tt * h                       # klaim barang ditolak saat terima mengurangi biaya
            hpp = (v1[p] + nilai_masuk) / (s1[p] + keb) if s1[p] + keb else F(0)
            H['hpp1'].setdefault(p, []).append(hpp)
            sus += (u_sus + u_hap) * hpp
            s1[p] += keb - vj - u_sus - u_hap
            v1[p] += nilai_masuk - (vj + u_sus + u_hap) * hpp
        H['susut_rp'].append(sus)
        H['internal'].append(sum(kirim[p][k] * H['hpp1'][p][k] for p in POL))   # harga jual transfer = biaya per unit gudang
    # harga transfer bahan dapur (dasar, sebelum faktor skenario bahan di dapur) dan beli dapur rupiah
    for m in INTERNAL:
        H['ht'][m] = [H['hpp1'][peta[m]][k] / (1 + sken_bahan) if m in peta else F(0) for k in range(3)]
        H['beli2_rp'][m] = [beli2[m][k] * H['ht'][m][k] * (1 + sken_bahan) for k in range(3)]
    # biaya bahan INTERNAL di beban pokok dapur: pakai x rata-rata bergerak bahan dapur (tanpa stok menu dan barang dalam proses)
    st2 = {m: F(STOK2[m][0]) for m in INTERNAL}; v2 = {m: F(STOK2[m][0] * STOK2[m][1]) for m in INTERNAL}
    for k in range(3):
        b = 0
        for m in INTERNAL:
            rata = (v2[m] + H['beli2_rp'][m][k]) / (st2[m] + beli2[m][k])
            b += pakai[m][k] * rata
            st2[m] += beli2[m][k] - pakai[m][k]; v2[m] += H['beli2_rp'][m][k] - pakai[m][k] * rata
        H['bahan_int'].append(b)
    H['keluar_masuk'] = [sum(kirim[p][k] for p in POL) - sum(beli2[m][k] for m in INTERNAL) for k in range(3)]
    return H


cocokkan_skenario()
V0 = harapan()
V1 = harapan(harga={**HB, DAG: [x * F(11, 10) for x in HB[DAG]]})
V2 = harapan(peta={PRO: DAG, BKB: KER})
V3 = harapan(peta={PRO: DAG, SBU: KER, BKB: KER})
V4 = harapan(sken_bahan=F(1, 20))
D_LABA = {n: [-(V['susut_rp'][k] - V0['susut_rp'][k]) - (V['bahan_int'][k] - V0['bahan_int'][k]) for k in range(3)]
          for n, V in (('V1', V1), ('V2', V2), ('V3', V3))}
print('harapan V0 kiriman daging', [f'{float(x):.6f}' for x in V0['kirim'][DAG]], '| harga transfer protein',
      [f'{float(x):.4f}' for x in V0['ht'][PRO]], '| penjualan internal', [f'{float(x):.2f}' for x in V0['internal']])
print('harapan selisih laba sebelum pajak V1', [f'{float(x):.2f}' for x in D_LABA['V1']], 'V2', [f'{float(x):.2f}' for x in D_LABA['V2']],
      'V3', [f'{float(x):.2f}' for x in D_LABA['V3']])


# ===================================================================== mesin
def jalan(paket, ubah=None, tambah=()):
    d = tempfile.mkdtemp(prefix='ops33_'); m = os.path.join(d, 'm'); shutil.copytree(MASUK, m)
    rows = list(csv.reader(open(m + '/isian.csv', encoding='utf-8')))
    if ubah: rows = [rows[0]] + [r for r in (ubah(r) for r in rows[1:]) if r]
    rows += [list(x) for x in tambah]
    with open(m + '/isian.csv', 'w', encoding='utf-8', newline='') as h: csv.writer(h, lineterminator='\n').writerows(rows)
    r = subprocess.run(['python3', '-I', MESIN, paket, m, d + '/k'], capture_output=True, text=True)
    if r.returncode: shutil.rmtree(d); return None, ['mesin gagal: ' + r.stderr[-300:]]
    H = {}
    for q in csv.DictReader(open(d + '/k/hasil.csv', encoding='utf-8')):
        H.setdefault((q['id'], q['indeks']), {})[q['periode']] = q['nilai']
    gal = [q for q in csv.DictReader(open(d + '/k/galat.csv', encoding='utf-8')) if q['jenis'] != 'peringatan']
    shutil.rmtree(d)
    return H, gal


def nilai(H, i, x=''):
    out = []
    for t in BLN:
        v = H.get((i, x), {}).get(t)
        out.append(None if v in (None, 'GALAT') else F(Decimal(v)) if v != '' else F(0))
    return out


def uji(paket, cetak=True):
    gagal = []
    def cek(nama, dapat, harap):
        ok = all(a is not None and abs(a - b) <= F(1, 10 ** 18) * max(1, abs(b)) for a, b in zip(dapat, harap))
        if not ok: gagal.append(nama)
        if cetak: print(('ok    ' if ok else 'GAGAL ') + nama + ('' if ok else f'  dapat {[None if a is None else float(a) for a in dapat]} harap {[float(b) for b in harap]}'))
    hasil = {}
    for n, kw in (('V0', {}), ('V1', dict(ubah=lambda r: r[:3] + [str(F(r[3]) * F(11, 10))] if r[0] == K3 + 'HARGA_BELI_KG' and r[1] == f'p={DAG}' else r)),
                  ('V2', dict(ubah=lambda r: None if r[0] == K3 + 'PRODUK_ASAL' and r[1] == f'm={SBU}' else r)),
                  ('V3', dict(ubah=lambda r: r[:3] + [KER] if r[0] == K3 + 'PRODUK_ASAL' and r[1] == f'm={SBU}' else r)),
                  ('V4', dict(tambah=[('L1.17.SKEN_BAHAN', '', '*', '0.05')])), ('V5', dict(tambah=[('L1.17.SKEN_VOL', '', '*', '0.1')]))):
        H, gal = jalan(paket, **kw)
        if H is None: gagal.append(f'{n} mesin gagal'); print('GAGAL', n, gal); continue
        hasil[n] = H
        cek(f'{n} tanpa galat ({len(gal)} galat)', [F(len(gal))] * 3, [F(0)] * 3)
    if 'V0' not in hasil: return gagal + ['V0 tidak jalan']
    for n, V in (('V0', V0), ('V1', V1), ('V2', V2), ('V3', V3), ('V4', V4)):
        H = hasil.get(n)
        if H is None: continue
        for p in POL: cek(f'{n} kiriman gudang {p}', nilai(H, K3 + 'KIRIM_KE_DAPUR', f'p={p}'), V['kirim'][p])
        for m in INTERNAL: cek(f'{n} harga transfer {m}', nilai(H, K3 + 'HARGA_TRANSFER', f'm={m}'), V['ht'][m])
        for m in (SUS, KMS): cek(f'{n} harga transfer {m} (bahan BELI, tanpa peta) nol', nilai(H, K3 + 'HARGA_TRANSFER', f'm={m}'), [F(0)] * 3)
        for m in INTERNAL: cek(f'{n} beli dapur rupiah {m}', nilai(H, 'L2.E2.BELI_RP', f'm={m}'), V['beli2_rp'][m])
        cek(f'{n} penjualan gudang ke dapur (dieliminasi)', nilai(H, 'L2.IF.PDPT_INTERNAL'), V['internal'])
        cek(f'{n} pendapatan konsolidasi = menu + layanan kursi (tanpa penjualan internal)', nilai(H, 'L1.15.PENDAPATAN'),
            V['pdpt'] if n != 'V4' else V0['pdpt'])
        hpp = [a - b if a is not None and b is not None else None for a, b in zip(nilai(H, 'L2.IF.HPP'), V['internal'])]
        cek(f'{n} beban pokok konsolidasi = beban pokok engine - penjualan internal hitung tangan', nilai(H, 'L1.15.HPP'), hpp)
        cek(f'{n} cek transfer rupiah', nilai(H, K3 + 'CEK_TRANSFER_RP'), [F(0)] * 3)
        cek(f'{n} cek bahan keluar-masuk', nilai(H, K3 + 'CEK_BAHAN_KELUAR_MASUK'), V['keluar_masuk'])
        cek(f'{n} neraca seimbang', [None if x is None else F(0) if abs(x) < F(1, 10 ** 9) else x for x in nilai(H, 'L1.15.CEK_NERACA')], [F(0)] * 3)
        if n in D_LABA:
            l0, l1 = nilai(hasil['V0'], 'L1.15.LSP'), nilai(H, 'L1.15.LSP')
            cek(f'{n} selisih laba sebelum pajak terhadap V0', [b - a if a is not None and b is not None else None for a, b in zip(l0, l1)], D_LABA[n])
    H = hasil.get('V5')
    if H is not None:                                                    # relasi: kiriman sesudah skenario volume = beli dapur bahan INTERNAL
        for p, m in ((DAG, PRO), (SAY, SBU), (KER, BKB)):
            cek(f'V5 kiriman gudang {p} sesudah skenario volume = beli dapur {m}', nilai(H, 'L2.E1.VOL_JUAL_P', f'p={p}'), nilai(H, 'L2.E2.BELI_UNIT', f'm={m}'))
        cek('V5 cek bahan keluar-masuk', nilai(H, K3 + 'CEK_BAHAN_KELUAR_MASUK'), [F(0)] * 3)
    return gagal


# ===================================================================== mutasi registry (salinan paket di folder sementara)
MUTASI = [
 ('KIRIM tanpa JUMLAH, saringan lama ASAL_BAHAN (galat indeks)', 'L3.OPS33.KIRIM_KE_DAPUR',
  'JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.PRODUK_ASAL=p])', 'L2.E2.BELI_UNIT[m: L3.OPS33.ASAL_BAHAN=INTERNAL]'),
 ('KIRIM menjumlah semua bahan INTERNAL ke tiap produk', 'L3.OPS33.KIRIM_KE_DAPUR',
  'JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.PRODUK_ASAL=p])', 'JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.ASAL_BAHAN=INTERNAL])'),
 ('KIRIM peta dibandingkan dengan huruf bahan', 'L3.OPS33.KIRIM_KE_DAPUR', 'PRODUK_ASAL=p]', 'PRODUK_ASAL=m]'),
 ('KIRIM tanpa pembagi skenario volume', 'L3.OPS33.KIRIM_KE_DAPUR',
  'JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.PRODUK_ASAL=p]) / (L1.0.SATU + L1.17.SKEN_VOL)', 'JUMLAH_m(L2.E2.BELI_UNIT[m: L3.OPS33.PRODUK_ASAL=p])'),
 ('HARGA_TRANSFER menjumlah biaya semua produk gudang', 'L3.OPS33.HARGA_TRANSFER',
  'JUMLAH_p(L2.E1.HPP_UNIT[p: L3.OPS33.PRODUK_ASAL=p])', 'JUMLAH_p(L2.E1.HPP_UNIT[p])'),
 ('HARGA_TRANSFER memakai produk gudang pertama', 'L3.OPS33.HARGA_TRANSFER',
  'JUMLAH_p(L2.E1.HPP_UNIT[p: L3.OPS33.PRODUK_ASAL=p])', 'PERTAMA_p(L2.E1.HPP_UNIT[p])'),
 ('HARGA_TRANSFER tanpa pembagi skenario bahan', 'L3.OPS33.HARGA_TRANSFER',
  'JUMLAH_p(L2.E1.HPP_UNIT[p: L3.OPS33.PRODUK_ASAL=p]) / (L1.0.SATU + L1.17.SKEN_BAHAN)', 'JUMLAH_p(L2.E1.HPP_UNIT[p: L3.OPS33.PRODUK_ASAL=p])'),
 ('penjualan gudang ke dapur tidak ditandai internal (tanpa eliminasi)', 'L3.OPS33.PORSI_TRANSFER_DAPUR', None, None),
]


def mutasi():
    tertangkap = 0
    for nama, rid, lama, baru in MUTASI:
        d = tempfile.mkdtemp(prefix='ops33m_'); p = os.path.join(d, 'paket'); shutil.copytree(PAKET, p)
        f = p + '/registry-L3-OPS-33.csv'
        rows = list(csv.DictReader(open(f, encoding='utf-8'))); kol = list(rows[0].keys())
        for r in rows:
            if r['id'] == rid:
                if lama is None: assert r['masuk_ke']; r['masuk_ke'] = ''
                else: assert lama in r['rumus'], (rid, lama); r['rumus'] = r['rumus'].replace(lama, baru)
        with open(f, 'w', encoding='utf-8', newline='') as h:
            w = csv.DictWriter(h, fieldnames=kol); w.writeheader(); w.writerows(rows)
        g = uji(p, cetak=False); shutil.rmtree(d)
        tertangkap += bool(g)
        print(('tertangkap ' if g else 'LOLOS      ') + nama + (f'  ({len(g)} pemeriksaan gagal, mis. {g[0]})' if g else ''))
    print(f'mutasi: {tertangkap} dari {len(MUTASI)} tertangkap')
    return tertangkap == len(MUTASI)


if '--mutasi' in sys.argv:
    sys.exit(0 if mutasi() else 1)
g = uji(PAKET)
print(f'uji_ops33: {"0 gagal" if not g else f"{len(g)} GAGAL"}')
sys.exit(1 if g else 0)
