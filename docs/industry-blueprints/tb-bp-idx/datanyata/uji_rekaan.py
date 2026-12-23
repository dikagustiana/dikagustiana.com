"""Bukti perangkat back test data nyata memakai data REKAAN PRD-03 (bukan data perusahaan). Menulis hanya ke /tmp.

Pakai: python3 -I /home/claude/datanyata/uji_rekaan.py
Langkah:
 A. Templat PRD-03, OPS-31, PRD-04 dibangkitkan ke /tmp/dn_uji/templat-<KODE>; diperiksa tidak memuat angka.
 B. Pulang-pergi: templat PRD-03 diisi dari masukan rekaan backtest/PRD-03/masukan, dirakit (rakit_masukan.py),
    dihitung mesin, lalu hasil.csv dan tb_akhir.csv dibandingkan dengan hitung langsung dari masukan rekaan.
 C. "Aktual" rekaan diturunkan dari tb_akhir mesin PRD-03 (/tmp/dn_prd03) dengan kode akun generik, beberapa akun
    sengaja digeser, satu akun dipecah dua kode, dua akun digabung grup, satu akun tanpa peta, satu akun aktual tanpa
    padanan. banding_aktual.py harus melaporkan selisih persis sebesar geseran dan nol di tempat lain."""
import csv, glob, os, shutil, subprocess, sys
from decimal import Decimal, InvalidOperation, getcontext
getcontext().prec = 60
H = '/home/claude'
DN = os.path.join(H, 'datanyata')
BT = os.path.join(H, 'backtest')
U = '/tmp/dn_uji'
PER = ['2027-01', '2027-02', '2027-03']
gagal = []


def jalan(*a):
    r = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, r.stderr)
        raise SystemExit(f'perintah gagal: {a}')
    return r.stdout


def baca(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def tulis(p, kol, rows):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=kol); w.writeheader(); w.writerows(rows)


def cek(syarat, pesan):
    print(('  OK    ' if syarat else '  GAGAL ') + pesan)
    if not syarat:
        gagal.append(pesan)


shutil.rmtree(U, ignore_errors=True)
os.makedirs(U)

# A. templat tanpa angka
print('A. Templat kosong')
for kode in ['PRD-03', 'OPS-31', 'PRD-04']:
    T = os.path.join(U, 'templat-' + kode)
    print(jalan(os.path.join(DN, 'buat_templat.py'), kode, T, '--periode', '2027-01..2027-03').rstrip())
    angka = []
    for f in glob.glob(os.path.join(T, '*.csv')):
        rows = baca(f)
        for n, r in enumerate(rows, 2):
            for k, v in r.items():
                if k in ('periode',) or not v:
                    continue
                if k in ('nilai', 'atribut', 'kode_akun_perusahaan', 'grup_banding', 'AWAL') or k in PER:
                    angka.append((os.path.basename(f), n, k, v)); continue
                try:
                    Decimal(v.strip()); angka.append((os.path.basename(f), n, k, v))
                except InvalidOperation:
                    pass
    cek(not angka, f'{kode}: tidak ada sel nilai terisi dan tidak ada sel berupa angka ({len(angka)} temuan) {angka[:3]}')
    cek(len(baca(os.path.join(T, 'tb-aktual.csv'))) == 0, f'{kode}: tb-aktual.csv hanya judul kolom')

# B. pulang-pergi templat -> masukan -> mesin
print('B. Pulang-pergi templat PRD-03 dengan isian rekaan')
REK = os.path.join(BT, 'PRD-03', 'masukan')
T = os.path.join(U, 'isi-PRD-03')
jalan(os.path.join(DN, 'buat_templat.py'), 'PRD-03', T, '--periode', '2027-01..2027-03', '--anggota', os.path.join(REK, 'anggota.csv'))
norm = lambda x: '|'.join(sorted(p.strip().lower() for p in x.split('|') if p.strip()))
nilai = {}
for r in baca(os.path.join(REK, 'isian.csv')):
    for p in (PER if r['periode'] == '*' else [r['periode']]):
        k = (r['id'], norm(r['indeks']), p)
        if r['periode'] != '*' or k not in nilai:
            nilai[k] = r['nilai']
rows = baca(os.path.join(T, 'isian-driver.csv'))
terisi = 0
for r in rows:
    k = (r['id'], norm(r['indeks']), r['periode'])
    if k in nilai:
        r['nilai'] = nilai.pop(k); terisi += 1
cek(not nilai, f'semua {terisi} sel isian rekaan punya baris di templat (tersisa {len(nilai)})')
tulis(os.path.join(T, 'isian-driver.csv'), list(rows[0].keys()), rows)
sa = {(r['id'], norm(r['indeks'])): r['nilai'] for r in baca(os.path.join(REK, 'saldo_awal.csv'))}
rows = baca(os.path.join(T, 'saldo-awal.csv'))
for r in rows:
    r['nilai'] = sa.pop((r['id'], norm(r['indeks'])), '')
cek(not sa, f'semua baris saldo_awal rekaan punya baris di templat (tersisa {len(sa)})')
tulis(os.path.join(T, 'saldo-awal.csv'), list(rows[0].keys()), rows)
shutil.copy(os.path.join(REK, 'anggota.csv'), os.path.join(T, 'anggota.csv'))
shutil.copy(os.path.join(REK, 'periode.csv'), os.path.join(T, 'periode.csv'))
peta = baca(os.path.join(T, 'peta-akun.csv'))
kode_of = {}
for i, r in enumerate(peta, 1):
    kode_of[r['akun_usulan']] = r['kode_akun_perusahaan'] = f'K{i:03d}'
tulis(os.path.join(T, 'peta-akun.csv'), list(peta[0].keys()), peta)
tb0 = baca(os.path.join(REK, 'tb_awal.csv'))
tulis(os.path.join(T, 'tb-aktual.csv'), ['kode_akun', 'nama_akun', 'AWAL'] + PER,
      [dict(kode_akun=kode_of[r['akun']], nama_akun='Akun rekaan ' + kode_of[r['akun']], AWAL=r['nilai']) for r in tb0])
M = os.path.join(U, 'masukan-rakit')
print(jalan(os.path.join(DN, 'rakit_masukan.py'), T, M).rstrip())
tbr = {r['akun']: Decimal(r['nilai']) for r in baca(os.path.join(M, 'tb_awal.csv'))}
cek(tbr == {r['akun']: Decimal(r['nilai']) for r in tb0}, 'tb_awal hasil rakit (AWAL + peta) sama dengan tb_awal rekaan')
K1, K2 = os.path.join(U, 'keluaran-rakit'), os.path.join(U, 'keluaran-langsung')
jalan(os.path.join(H, 'mesin', 'hitung.py'), os.path.join(BT, 'PRD-03', 'paket'), M, K1)
jalan(os.path.join(H, 'mesin', 'hitung.py'), os.path.join(BT, 'PRD-03', 'paket'), REK, K2)
for f in ['hasil.csv', 'tb_akhir.csv']:
    a, b = open(os.path.join(K1, f), 'rb').read(), open(os.path.join(K2, f), 'rb').read()
    cek(a == b, f'{f} dari masukan hasil rakit identik dengan dari masukan rekaan ({len(a)} byte)')

# C. pembanding lawan aktual rekaan bergeser
print('C. banding_aktual.py lawan aktual rekaan yang digeser')
KM = '/tmp/dn_prd03'
if not os.path.exists(os.path.join(KM, 'tb_akhir.csv')):
    jalan(os.path.join(H, 'mesin', 'hitung.py'), os.path.join(BT, 'PRD-03', 'paket'), REK, KM)
tb = {}
for r in baca(os.path.join(KM, 'tb_akhir.csv')):
    tb.setdefault(r['akun'], {})[r['periode']] = Decimal(r['nilai'])
GESER = {('PIUTANG', '2027-02'): Decimal('1000000'), ('GA_SEWA_KANTOR', '2027-01'): Decimal('-12345.67'),
         ('KAS', '2027-03'): Decimal('0.01'), ('PENJUALAN', '2027-03'): Decimal('-250000000')}
PECAH, GRUP, TANPA = 'UTANG_USAHA', ('PERS_WIP', 'PERS_JADI'), 'AKRUAL'
peta2 = baca(os.path.join(U, 'templat-PRD-03', 'peta-akun.csv'))
akt = []
for i, r in enumerate(peta2, 1):
    a = r['akun_usulan']
    if a == TANPA:
        continue
    if a not in tb:                      # akun usulan yang tidak dihitung mesin paket ini: dipetakan, tanpa saldo aktual
        r['kode_akun_perusahaan'] = f'K{i:03d}'
        continue
    if a == PECAH:
        r['kode_akun_perusahaan'] = f'K{i:03d}A;K{i:03d}B'
        b1 = {p: (v * Decimal('0.6')).quantize(Decimal('0.01')) for p, v in tb[a].items()}
        akt.append(dict(kode_akun=f'K{i:03d}A', nama_akun='Akun rekaan pecahan A', **b1))
        akt.append(dict(kode_akun=f'K{i:03d}B', nama_akun='Akun rekaan pecahan B', **{p: tb[a][p] - b1[p] for p in tb[a]}))
        continue
    if a in GRUP:
        r['grup_banding'] = 'PERSEDIAAN_PROSES_JADI'
        r['kode_akun_perusahaan'] = 'KG01'
        continue
    r['kode_akun_perusahaan'] = f'K{i:03d}'
    akt.append(dict(kode_akun=f'K{i:03d}', nama_akun=f'Akun rekaan K{i:03d}',
                    **{p: v + GESER.get((a, p), 0) for p, v in tb[a].items()}))
akt.append(dict(kode_akun='KG01', nama_akun='Akun rekaan gabungan', **{p: tb[GRUP[0]][p] + tb[GRUP[1]][p] for p in PER}))
akt.append(dict(kode_akun='K999', nama_akun='Akun rekaan tanpa padanan', **{p: Decimal('5000') for p in PER}))
for r in akt:
    r['AWAL'] = ''
pa, ta, ka = os.path.join(U, 'peta-aktual.csv'), os.path.join(U, 'tb-aktual.csv'), os.path.join(U, 'banding.csv')
tulis(pa, list(peta2[0].keys()), peta2)
tulis(ta, ['kode_akun', 'nama_akun', 'AWAL'] + PER, akt)
print(jalan(os.path.join(DN, 'banding_aktual.py'), KM, ta, pa, ka, '--tb-awal', os.path.join(REK, 'tb_awal.csv')).rstrip())
hasil = baca(ka)
nol_salah = []
for r in hasil:
    if r['status'] != 'DIBANDINGKAN':
        continue
    a = r['akun_usulan']
    harap = -GESER.get((a, r['periode']), Decimal(0))
    if Decimal(r['selisih']) != harap:
        nol_salah.append((a, r['periode'], r['selisih'], harap))
cek(not nol_salah, f'semua baris DIBANDINGKAN: selisih = -(geseran) persis, nol di tempat lain ({len(nol_salah)} menyimpang) {nol_salah[:3]}')
for (a, p), g in GESER.items():
    r = next(x for x in hasil if x['akun_usulan'] == a and x['periode'] == p)
    print(f"     {a:<16} {p}  geser aktual {g:>14}  selisih model-aktual {r['selisih']:>14}  persen {r['selisih_persen'][:12]}")
r = next(x for x in hasil if x['akun_usulan'] == 'PIUTANG' and x['periode'] == '2027-03')
cek(Decimal(r['selisih_mutasi']) == Decimal('1000000'), f"mutasi PIUTANG Maret ikut berbalik +1000000 (didapat {r['selisih_mutasi']})")
st = {}
for x in hasil:
    st.setdefault(x['status'], set()).add(x['kunci_banding'])
cek(st.get('TANPA PETA') == {TANPA}, f"TANPA PETA hanya {TANPA}: {st.get('TANPA PETA')}")
cek(st.get('AKTUAL TANPA PADANAN') == {'AKTUAL:K999'}, f"AKTUAL TANPA PADANAN hanya K999: {st.get('AKTUAL TANPA PADANAN')}")
cek('GRUP:PERSEDIAAN_PROSES_JADI' in st.get('DIBANDINGKAN', set()), 'grup banding PERS_WIP+PERS_JADI dibandingkan sebagai satu kunci')
cek(any(x['akun_usulan'] == PECAH and x['kode_akun_perusahaan'].count(';') == 1 for x in hasil), 'akun dipecah dua kode dijumlah lagi')
n_tdm = len(st.get('TIDAK ADA DI MODEL', set()))
print(f'     catatan: {n_tdm} akun usulan dipetakan tetapi tidak dihitung mesin paket ini (status TIDAK ADA DI MODEL)')
print('HASIL:', 'SEMUA PEMERIKSAAN OK' if not gagal else f'{len(gagal)} GAGAL')
sys.exit(1 if gagal else 0)
