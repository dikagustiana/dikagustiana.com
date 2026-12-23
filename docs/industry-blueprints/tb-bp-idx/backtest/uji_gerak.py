"""Uji overhead yang mengikuti kegiatan (blok tarif pool E2) pada PRD-03 dengan masukan back test 3 bulan.
Angka harapan dihitung di sini dengan aritmetika biasa dari besaran yang TIDAK disentuh blok (unit masuk tiap stasiun,
jam mesin per unit dari isian, inflasi dari isian, hari kalender, tarif pajak dan hari utang dari isian), lalu
dibandingkan dengan keluaran mesin. Tidak ada rumus blok yang disalin. Harapan ditulis sebelum blok dipasang.

Skenario (tarif rekaan, Rp per jam mesin, pada harga awal):
  G1  listrik 12.000, air 3.000, pemeliharaan mesin 5.000; volume dasar
  G2  tarif sama, volume +10%             -> bagian yang mengikuti kegiatan naik sebanding jam mesin
  N   tanpa isian blok                     -> hasil sama persis dengan keluaran sebelum blok ada (netral)
Pakai: python3 -I uji_gerak.py [folder paket] [--mutasi]"""
import csv, os, shutil, subprocess, sys, tempfile
BT = '/home/claude/backtest/PRD-03'; MESIN = '/home/claude/mesin/hitung.py'
PAKET = next((a for a in sys.argv[1:] if not a.startswith('--')), '/home/claude/kerja/paket/PRD-03')
BLN = ['2027-01', '2027-02', '2027-03']
HKAL = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
INFLASI = 0.005                                   # per bulan (isian)
IDX = [(1 + INFLASI) ** k for k in (1, 2, 3)]     # indeks harga termasuk bulan berjalan
TARIF = {'LISTRIK': 12_000, 'AIR': 3_000, 'PEML_MESIN': 5_000}
AKUN = {'LISTRIK': 'OVH_LISTRIK', 'AIR': 'OVH_AIR', 'PEML_MESIN': 'OVH_PEML_MESIN'}
TANPA_TARIF = ('PEML_BANG', 'RT_PABRIK', 'MUTU', 'ASURANSI_PABRIK')
JM_UNIT = {'roti tawar': {'campur': 0.0007, 'oven': 0.005, 'kemas': 0.0007},          # jam mesin per unit masuk (isian)
           'makanan ringan goreng': {'campur': 0.0004, 'oven': 0.006, 'kemas': 0.0007}}
PPN, PORSI_PPN, DPO_LAIN, HARI_AKRUAL, TARIF_PPH = 0.11, 0.9, 20, 5, 0.22
POOL_G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin',
          'pemeliharaan bangunan', 'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
GAGAL = []
E = 'L2.E2.'


def jalan(paket, tambah):
    d = tempfile.mkdtemp(prefix='gerak_'); m = os.path.join(d, 'm'); shutil.copytree(BT + '/masukan', m)
    with open(m + '/isian.csv', 'a', encoding='utf-8') as h:
        for i, x, v in tambah: h.write(f'{i},{x},*,{v}\n')
    r = subprocess.run(['python3', '-I', MESIN, paket, m, d + '/k'], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
    H = {}
    for q in csv.DictReader(open(d + '/k/hasil.csv', encoding='utf-8')):
        H.setdefault((q['id'], q['indeks']), {})[q['periode']] = q['nilai']
    for q in csv.DictReader(open(d + '/k/tb_akhir.csv', encoding='utf-8')):
        H.setdefault(('AKUN:' + q['akun'], ''), {})[q['periode']] = q['nilai']
    shutil.rmtree(d)
    return H


def f(H, i, x=''):
    if (i, x) not in H: raise KeyError(f'{i}[{x}] tidak ada di keluaran mesin')
    return [float(H[(i, x)][b] or 0) for b in BLN]


def cek(nama, dapat, harap, tol=1e-6):
    ok = len(dapat) == len(harap) and all(abs(a - b) <= tol * max(1, abs(b)) for a, b in zip(dapat, harap))
    if not ok: GAGAL.append(nama)
    print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'\n      dapat {dapat}\n      harap {harap}'))


def skenario(paket, vol, nama):
    dasar = [('L1.17.SKEN_VOL', '', vol)] if vol else []
    blok = dasar + [(E + f'POOL_{x}_TARIF', '', t) for x, t in TARIF.items()]
    A0, A1 = jalan(paket, dasar), jalan(paket, blok)
    d = lambda i, x='': [a - b for a, b in zip(f(A1, i, x), f(A0, i, x))]
    prod = list(JM_UNIT)
    # jam mesin per produk: unit masuk tiap stasiun x jam mesin per unit, dijumlah atas stasiun (dari besaran di luar blok)
    jam = {p: [sum(f(A0, E + 'INPUT_STASIUN', f'p={p}|s={s}')[t] * u for s, u in JM_UNIT[p].items()) for t in range(3)] for p in prod}
    jam_tot = [sum(jam[p][t] for p in prod) for t in range(3)]
    gerak = {x: [TARIF[x] * jam_tot[t] * IDX[t] for t in range(3)] for x in TARIF}
    gerak_p = {p: [sum(TARIF.values()) * jam[p][t] * IDX[t] for t in range(3)] for p in prod}
    tot = [sum(gerak[x][t] for x in TARIF) for t in range(3)]
    print(f'   {nama}: jam mesin {[round(x, 2) for x in jam_tot]}, indeks {[round(x, 6) for x in IDX]}, bagian mengikuti kegiatan {[round(x) for x in tot]}')
    for x in TARIF:
        cek(f'{nama} {x}: bagian mengikuti kegiatan = tarif x jam mesin x indeks', f(A1, E + f'POOL_{x}_GERAK'), gerak[x])
        cek(f'{nama} {x}: bagian dasar tidak berubah', f(A1, E + f'POOL_{x}_POKOK'), f(A0, E + f'POOL_{x}'), 1e-12)
        cek(f'{nama} {x}: jumlah pool naik sebesar bagian mengikuti kegiatan', d(E + f'POOL_{x}'), gerak[x], 1e-9)
        kum = [sum(gerak[x][:t + 1]) for t in range(3)]
        cek(f'{nama} {x}: saldo akun TB naik kumulatif', d('AKUN:' + AKUN[x]), kum, 1e-9)
    for x in TANPA_TARIF: cek(f'{nama} {x}: pool tanpa tarif tidak berubah', f(A1, E + f'POOL_{x}'), f(A0, E + f'POOL_{x}'), 1e-12)
    cek(f'{nama} pool tunai naik sebesar jumlah bagian mengikuti kegiatan', d(E + 'POOL_TUNAI'), tot, 1e-9)
    # bagian dasar: porsi variabel, bagian tetap, serap, dan menganggur tidak tersentuh
    for g in POOL_G:
        for i in ('POOL_NILAI', 'POOL_VAR', 'POOL_TETAP', 'TETAP_DISERAP'):
            cek(f'{nama} {i} {g} tidak berubah', f(A1, E + i, 'g=' + g), f(A0, E + i, 'g=' + g), 1e-12)
    cek(f'{nama} faktor serap tidak berubah', f(A1, E + 'FAKTOR_SERAP'), f(A0, E + 'FAKTOR_SERAP'), 1e-12)
    cek(f'{nama} kapasitas menganggur tidak berubah', f(A1, E + 'IDLE'), f(A0, E + 'IDLE'), 1e-12)
    for p in prod:
        cek(f'{nama} ke {p}: tarif x jam mesin produk x indeks', f(A1, E + 'OVH_GERAK', 'p=' + p), gerak_p[p])
        for i in ('OVH_PRODUK', 'OVH_VAR_PRODUK', 'BIAYA_PROD'):
            cek(f'{nama} kenaikan {i} {p}', d(E + i, 'p=' + p), gerak_p[p], 1e-9)
        cek(f'{nama} produksi {p} tidak berubah', f(A1, E + 'VOL_PROD', 'p=' + p), f(A0, E + 'VOL_PROD', 'p=' + p), 1e-12)
        cek(f'{nama} upah {p} tidak berubah', f(A1, E + 'UPAH_PRODUK', 'p=' + p), f(A0, E + 'UPAH_PRODUK', 'p=' + p), 1e-12)
    cek(f'{nama} pendapatan tidak berubah', f(A1, 'L1.15.PENDAPATAN'), f(A0, 'L1.15.PENDAPATAN'), 1e-12)
    # kekekalan biaya: seluruh bagian mengikuti kegiatan ada di beban pokok (jual + afkir) atau masih di persediaan akhir
    keluar = sum(sum(d(E + i, 'p=' + p)) for p in prod for i in ('HPP', 'AFKIR'))
    sisa = sum(d(E + i, 'p=' + p)[-1] for p in prod for i in ('SALDO_WIP', 'SALDO_JADI'))
    cek(f'{nama} kekekalan: jumlah = beban pokok + persediaan akhir', [keluar + sisa], [sum(tot)], 1e-9)
    cek(f'{nama} beban pokok laba rugi naik sebesar yang keluar dari persediaan', [sum(d('L1.15.HPP'))], [keluar], 1e-9)
    dlsp = sum(d('L1.15.LSP'))
    cek(f'{nama} laba sebelum pajak', [dlsp], [-keluar - sum(d('L1.15.KEUANGAN'))], 1e-9)
    cek(f'{nama} PPh badan 22% dari selisih laba', [sum(d('L1.13.PPH'))], [TARIF_PPH * dlsp], 1e-9)
    cek(f'{nama} laba bersih', [sum(d('L1.15.LABA_BERSIH'))], [dlsp * (1 - TARIF_PPH)], 1e-9)
    # sisi kas dan pajak: dibeli tunai dari pemasok, kena PPN masukan, terutang menurut hari utang lain dan hari akrual
    cek(f'{nama} dasar pembelian lain naik', d('L1.13.DASAR_BELI_LAIN'), tot, 1e-9)
    cek(f'{nama} PPN masukan naik 11% x 90%', d('L1.13.PPN_MASUKAN'), [x * PPN * PORSI_PPN for x in tot], 1e-9)
    ul = [x * (1 + PPN * PORSI_PPN) * DPO_LAIN / HKAL[b] for x, b in zip(tot, BLN)]
    ak = [x * HARI_AKRUAL / HKAL[b] for x, b in zip(tot, BLN)]
    cek(f'{nama} utang usaha lain naik (20 hari)', d('L1.14.UTANG_LAIN'), ul, 1e-9)
    cek(f'{nama} beban akrual naik (5 hari)', d('L1.12.AKRUAL'), ak, 1e-9)
    kasneto = d('L1.15.KAS')[-1] - d('L1.12.PINJAMAN', 'f=rekening koran')[-1] - d('L1.12.PINJAMAN', 'f=kredit investasi')[-1]
    harap = -sum(tot) - sum(d('L1.15.KEUANGAN')) - sum(d('L1.13.PPH')) + ul[-1] + ak[-1] + d('L1.13.SALDO_PPN')[-1] + d('L1.13.UTANG_PPH')[-1]
    cek(f'{nama} kas neto utang bank', [kasneto], [harap], 1e-9)
    cek(f'{nama} cek alokasi habis', f(A1, E + 'CEK_ALOKASI'), [0, 0, 0], 1e-3)
    cek(f'{nama} neraca seimbang', f(A1, 'L1.15.CEK_NERACA'), [0, 0, 0], 1e-3)
    return jam_tot, tot, sum(f(A1, E + f'POOL_{x}_GERAK')[0] for x in TARIF)


def netral(paket):
    N = jalan(paket, [])
    lama = {}
    for q in csv.DictReader(open(BT + '/keluaran-sebelum-gerak/hasil.csv', encoding='utf-8')):
        lama[(q['id'], q['indeks'], q['periode'])] = q['nilai']
    beda = [k for k, v in lama.items() if N.get((k[0], k[1]), {}).get(k[2]) != v]
    cek(f'N netral: {len(lama)} sel lama sama persis tanpa isian blok', [len(beda)], [0])
    if beda: print('     ', beda[:5])
    tb = [(q['akun'], q['periode'], q['nilai']) for q in csv.DictReader(open(BT + '/keluaran-sebelum-gerak/tb_akhir.csv', encoding='utf-8'))]
    bedatb = [k for k in tb if N.get(('AKUN:' + k[0], ''), {}).get(k[1]) != k[2]]
    cek(f'N netral: {len(tb)} saldo akun TB sama persis', [len(bedatb)], [0])
    for x in TARIF: cek(f'N {x}: bagian mengikuti kegiatan nol', f(N, E + f'POOL_{x}_GERAK'), [0, 0, 0])


def semua(paket):
    netral(paket)
    j1, t1, f_g1 = skenario(paket, 0, 'G1')
    # hitungan tangan Januari, volume dasar: roti tawar 31.795,18 x 0,0007 + 31.795,18 x 0,005 + 30.523,37 x 0,0007 = 202,60 jam;
    # makanan ringan goreng 177,32 jam; jumlah 379,9157 jam x Rp20.000 = Rp7.598.314,9; x 1,005 = Rp7.636.306 (dibulatkan)
    cek('G1 Januari, hitungan tangan: Rp7.636.306', [round(f_g1)], [7_636_306], 1e-12)
    j2, t2, _ = skenario(paket, 0.10, 'G2')
    cek('G2 lawan G1: bagian mengikuti kegiatan naik sebanding jam mesin', [b / a for a, b in zip(t1, t2)], [b / a for a, b in zip(j1, j2)], 1e-9)
    cek('G2 lawan G1: jam mesin memang naik', [all(b > a * 1.05 for a, b in zip(j1, j2))], [True])


MUTASI = [  # (nama, id, teks lama, teks baru)
 ('M1 tidak masuk overhead per produk', 'L2.E2.OVH_PRODUK', ' + L2.E2.OVH_GERAK[p]', ''),
 ('M2 tidak masuk kas (jumlah pool tanpa bagian mengikuti kegiatan)', 'L2.E2.POOL_LISTRIK', ' + L2.E2.POOL_LISTRIK_GERAK', ''),
 ('M3 tanpa indeks harga', 'L2.E2.POOL_LISTRIK_GERAK', ' * L1.1.IDX_INFL', ''),
 ('M4 basis jam orang, bukan jam mesin', 'L2.E2.POOL_AIR_GERAK', 'L2.E2.JAM_MESIN_P[p]', 'L2.E2.JAM_ORANG_P[p]'),
 ('M5 ditelusuri ke produk menurut volume', 'L2.E2.OVH_GERAK', 'L2.E2.POOL_PEML_MESIN_GERAK * L2.E2.JAM_MESIN_P[p] / JUMLAH_p(L2.E2.JAM_MESIN_P[p])', 'L2.E2.POOL_PEML_MESIN_GERAK * L2.E2.VOL_PROD[p] / JUMLAH_p(L2.E2.VOL_PROD[p])'),
 ('M6 ikut masuk nilai pool (terhitung ganda dan ikut faktor serap)', 'L2.E2.POOL_NILAI', 'L2.E2.POOL_LISTRIK_POKOK', 'L2.E2.POOL_LISTRIK'),
 ('M7 tidak masuk overhead variabel', 'L2.E2.OVH_VAR_PRODUK', ' + L2.E2.OVH_GERAK[p]', ''),
 ('M8 memakai tarif pool lain', 'L2.E2.POOL_AIR_GERAK', 'L2.E2.POOL_AIR_TARIF', 'L2.E2.POOL_LISTRIK_TARIF'),
 ('M9 cek alokasi mengabaikan bagian mengikuti kegiatan', 'L2.E2.CEK_ALOKASI', ' + L2.E2.POOL_GERAK_TOTAL', ''),
 ('M10 bagian dasar ikut naik dengan jam mesin', 'L2.E2.POOL_PEML_MESIN_POKOK', 'L2.E2.POOL_PEML_MESIN_DASAR', '(L2.E2.POOL_PEML_MESIN_DASAR + L2.E2.POOL_PEML_MESIN_TARIF * JUMLAH_p(L2.E2.JAM_MESIN_P[p]))'),
]


def mutasi():
    global GAGAL
    hasil = []
    for nama, i, lama, baru in MUTASI:
        d = tempfile.mkdtemp(prefix='mut_'); p = os.path.join(d, 'p'); shutil.copytree(PAKET, p); kena = False
        for b in os.listdir(p):
            if not b.startswith('registry-'): continue
            rd = csv.DictReader(open(os.path.join(p, b), encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
            for r in rows:
                if r['id'] == i and lama in r['rumus']: r['rumus'] = r['rumus'].replace(lama, baru, 1); kena = True
            with open(os.path.join(p, b), 'w', newline='', encoding='utf-8') as fh:
                w = csv.DictWriter(fh, kol); w.writeheader(); w.writerows(rows)
        if not kena: hasil.append((nama, 'TIDAK TERPASANG', '')); continue
        GAGAL = []; so = sys.stdout; sys.stdout = open(os.devnull, 'w')
        try:
            semua(p); st = 'TERTANGKAP' if GAGAL else 'LOLOS'
        except (SystemExit, KeyError, ValueError, ZeroDivisionError) as e:
            st = 'TERTANGKAP (mesin GALAT)'; GAGAL.append(repr(e)[:80])
        finally: sys.stdout = so
        hasil.append((nama, st + (f' oleh {len(GAGAL)} pemeriksaan' if GAGAL else ''), GAGAL[-1] if 'GALAT' in st else '')); shutil.rmtree(d)
    for n, s, g in hasil: print(f'{s:<34} {n} {g}')
    print(f'MUTASI: {sum(1 for _, s, _ in hasil if s.startswith("TERTANGKAP"))} tertangkap dari {len(hasil)}')
    sys.exit(0 if all(s.startswith('TERTANGKAP') for _, s, _ in hasil) else 1)


if __name__ == '__main__':
    if '--mutasi' in sys.argv: mutasi()
    try: semua(PAKET)
    except KeyError as e: print('GAGAL', e); GAGAL.append(str(e))
    print(f'UJI GERAK: {len(GAGAL)} gagal')
    sys.exit(1 if GAGAL else 0)
